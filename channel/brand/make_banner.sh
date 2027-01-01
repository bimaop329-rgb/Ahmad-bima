#!/bin/bash
# bash make_banner.sh -> banner.jpg (2560 x 1440) and a picture with the phone part marked
cd "$(dirname "$0")"; T=$(mktemp -d); export NODE_PATH=$PWD/../../animation-skills/kit/node_modules
node ../../studio/engine/render.js "$PWD/banner" stills 0,1,2,3 "$T" | tail -2; cd "$T"; ls
ffmpeg -v error -y -i s_0.jpg -i s_1.jpg -i s_2.jpg -filter_complex "[0]crop=1000:1440:0:0[a];[1]crop=1000:1440:0:0[b];[2]crop=560:1440:0:0[c];[a][b][c]hstack=3" -q:v 2 "$OLDPWD/banner.jpg"
ffmpeg -v error -y -i s_3.jpg -vf crop=1080:1080:0:0 "$OLDPWD/logo.png"
