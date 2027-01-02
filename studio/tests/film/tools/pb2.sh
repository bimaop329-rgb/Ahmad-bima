# like pb.sh, own folder, one process (while another job draws)
S=/tmp/claude-0/s/738666624199/scratchpad; cd /home/user/Ahmad-bima; export NODE_PATH=$PWD/animation-skills/kit/node_modules HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader; D=$S/pb2; mkdir -p $D; rm -f $D/*; IFS=, read -ra T <<< "$1"
node studio/engine/render.js studio/tests/film stills $1 $D 2>&1 | grep -v "frames in\|^ \|^$"; montage $(for t in ${T[@]}; do [ -f $D/s_$t.jpg ] && echo "-label $t $D/s_$t.jpg"; done) -tile $3x -geometry $2x+4+2 $D/sx.jpg
