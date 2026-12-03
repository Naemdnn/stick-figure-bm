"""Stand-in for sherpa_onnx so words.py and align.py time a Malay voiceover with faster-whisper.

The kit's aligners call Parakeet (English only) through sherpa_onnx. With this folder first on
PYTHONPATH (kit/bm.sh does that), the same calls go to faster-whisper with language='ms', and the
aligners' own script matching, gap filling and output stay unchanged. Not part of the upstream repo:
it is untracked, so `git pull && ./install.sh` leaves it alone.

Settings (env): BM_WHISPER_MODEL (default 'medium'), BM_WHISPER_LANG (default 'ms').
"""
import os
import re
import sys

try:
    import faster_whisper  # noqa: F401
except ImportError:
    sys.exit('[bm] faster-whisper is missing from kit/.venv: run  kit/.venv/bin/python -m pip install faster-whisper')

MODEL = os.environ.get('BM_WHISPER_MODEL', 'medium')
LANG = os.environ.get('BM_WHISPER_LANG', 'ms')
print(f'[bm] word timings from faster-whisper {MODEL}, language={LANG} (not Parakeet)', file=sys.stderr)


class _Result:
    def __init__(self, tokens, timestamps):
        self.tokens = tokens
        self.timestamps = timestamps


class _Stream:
    def __init__(self):
        self.sr = None
        self.audio = None
        self.result = _Result([], [])

    def accept_waveform(self, sr, a):
        self.sr = sr
        self.audio = a


class OfflineRecognizer:
    def __init__(self):
        self._model = None

    @classmethod
    def from_transducer(cls, **_kw):
        return cls()

    def create_stream(self):
        return _Stream()

    def decode_stream(self, s):
        import numpy as np
        from faster_whisper import WhisperModel
        a = np.asarray(s.audio, dtype=np.float32)
        if a.ndim > 1:
            a = a.mean(1)
        if s.sr != 16000:  # faster-whisper takes a raw array only at 16 kHz
            n = int(len(a) * 16000 / s.sr)
            a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
        if self._model is None:
            self._model = WhisperModel(MODEL, device='cpu', compute_type='int8')
        segs, _ = self._model.transcribe(a, language=LANG, word_timestamps=True, vad_filter=False, beam_size=5)
        tokens, times = [], []
        for seg in segs:
            for w in seg.words or []:
                word = w.word.strip()
                if re.sub(r'\W', '', word):  # skip punctuation-only words like '—'
                    tokens.append(' ' + word)  # one token per word, marked as a word start
                    times.append(float(w.start))
        s.result = _Result(tokens, times)
        print(f'[bm] heard {len(tokens)} words', file=sys.stderr)
