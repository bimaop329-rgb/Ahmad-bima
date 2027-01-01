# pb.sh 201,202 width cols : pictures of the film as one sheet sx.jpg
S=/tmp/claude-0/s/738666624199/scratchpad; cd /home/user/Ahmad-bima; export NODE_PATH=$PWD/animation-skills/kit/node_modules; D=$S/pbo; mkdir -p $D; rm -f $D/*; IFS=, read -ra T <<< "$1"; n=${#T[@]}; J=3; [ $n -lt 3 ] && J=$n
for ((j=0;j<J;j++)); do l=""; for ((i=j;i<n;i+=J)); do l="$l,${T[i]}"; done; node studio/engine/render.js studio/tests/film stills ${l:1} $D 2>&1 | grep -v "frames in\|^ \|^$" & done; wait
montage $(for t in ${T[@]}; do [ -f $D/s_$t.jpg ] && echo "-label $t $D/s_$t.jpg"; done) -tile $3x -geometry $2x+4+2 $D/sx.jpg
