#!/usr/bin/env bash
# Start a video folder from the template.   studio/new_video.sh VID_001 light-in-the-field
set -euo pipefail; HERE="$(cd "$(dirname "$0")" && pwd)"; [[ "${1:-}" =~ ^VID_[0-9]{3}$ && "${2:-}" =~ ^[a-z0-9-]+$ ]] || { echo "usage: new_video.sh VID_001 short-name"; exit 1; }
D="$HERE/../videos/$1_$2"; compgen -G "$HERE/../videos/$1_*" >/dev/null && { echo "$1 already exists"; exit 1; }
cp -r "$HERE/templates/video" "$D"; sed -i "s/VID_000/$1/g" "$D"/*.md "$D"/*.csv; echo "made videos/$1_$2"
