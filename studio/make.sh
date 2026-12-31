#!/usr/bin/env bash
# One command from script to finished file.   studio/make.sh <video folder> [voice|stills 1,2|render|sound|qc|all]
# <video folder> is made with: studio/new_video.sh VID_001 short-name
set -euo pipefail; HERE="$(cd "$(dirname "$0")" && pwd)"; V="$(realpath "$1")"; DO="${2:-all}"; KIT="$HERE/../animation-skills/kit"; PY="$KIT/.venv/bin/python"; O="$V/export"; mkdir -p "$O"
[ -x "$PY" ] || { echo "Run ./setup-cloud.sh first"; exit 1; }; export NODE_PATH="$KIT/node_modules" PYTHONPATH="$HERE/engine"
want() { [ "$DO" = "$1" ] || [ "$DO" = all ]; }
if want voice; then "$PY" "$HERE/engine/voice.py" "$V"; fi
if [ "$DO" = stills ]; then node "$HERE/engine/render.js" "$V" stills "$3" "$O/stills"; fi
LEN() { "$PY" -c "import json,sys;print(json.load(open(sys.argv[1]))['duration']+1)" "$V/audio/timings.json"; }
if want sound; then (cd "$V" && "$PY" audio/mix.py); fi
if want render; then node "$HERE/engine/render.js" "$V" clip "$O/silent.mp4" "${3:-0}" "${4:-$(LEN)}"; fi
if want sound || want render; then [ -f "$O/silent.mp4" ] && "$PY" "$HERE/engine/master.py" "$O/silent.mp4" "$V/audio/mix.wav" "$O/final.mp4"; fi
if want qc; then "$PY" "$HERE/engine/qc.py" "$O/final.mp4" "$V/audio/timings.json" "$O/contact.jpg"; fi
