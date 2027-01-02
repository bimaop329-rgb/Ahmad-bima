# redo.sh 212,310 417 ... : draws these again into all/, one process for each argument
S=/tmp/claude-0/s/738666624199/scratchpad; cd /home/user/Ahmad-bima; export NODE_PATH=$PWD/animation-skills/kit/node_modules HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader
for a in "$@"; do node studio/engine/render.js studio/tests/film stills $a $S/all >/dev/null 2>>$S/redo_err.log & done; wait; echo done
