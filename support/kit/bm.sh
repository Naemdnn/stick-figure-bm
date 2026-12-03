#!/usr/bin/env bash
# Run any kit command with Malay word timings (faster-whisper, language ms) in place of Parakeet.
#   bash kit/bm.sh "$PY" "$KIT/words.py" audio/vo.wav script.json      # /zach-d-films
#   bash kit/bm.sh bash "$ENGINE/make.sh" <reel> path/to/vo.mp3          # /stick-figure
# Untracked addition (not upstream); see kit/ms/sherpa_onnx.py.
set -euo pipefail
KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="$KIT/ms${PYTHONPATH:+:$PYTHONPATH}"
exec "$@"
