# stick-figure-bm

Skill Bahasa Melayu untuk menghasilkan reel explainer animasi stick-figure menggunakan Claude Animation Skills.

## Kandungan

- `SKILL.md` — aliran kerja VO Melayu, penyelarasan masa dengan faster-whisper bahasa `ms`, binaan reel dan lembaran kenalan.
- `support/kit/bm.sh` dan `support/kit/ms/sherpa_onnx.py` — pembungkus dan adapter untuk menggantikan penyelarasan Parakeet dengan faster-whisper bahasa Melayu.

## Sediakan enjin dan penyelarasan BM

Klon enjin ke lokasi yang digunakan oleh skill:

```bash
git clone https://github.com/artemnovitckii/claude-animation-skills.git ~/claude-animation-skills
bash ~/claude-animation-skills/kit/setup.sh --voice
~/claude-animation-skills/kit/.venv/bin/python -m pip install faster-whisper
```

Dari direktori repo ini, pasang fail sokongan BM ke dalam checkout enjin:

```bash
mkdir -p ~/claude-animation-skills/kit/ms
cp support/kit/bm.sh ~/claude-animation-skills/kit/bm.sh
cp support/kit/ms/sherpa_onnx.py ~/claude-animation-skills/kit/ms/sherpa_onnx.py
```

## Pasang skill

Untuk Codex:

```bash
mkdir -p ~/.codex/skills/stick-figure-bm
cp SKILL.md ~/.codex/skills/stick-figure-bm/SKILL.md
```

Untuk Claude Code:

```bash
mkdir -p ~/.claude/skills/stick-figure-bm
cp SKILL.md ~/.claude/skills/stick-figure-bm/SKILL.md
```

Kemudian panggil `$stick-figure-bm` dalam Codex atau `/stick-figure-bm` dalam Claude Code.
