# rs2.sh <jobs> <scene...> : renders the film's own pictures of these scenes in pieces -> ren/<scene>_<piece>.mp4. Times are read new before every piece. A piece that exists is skipped
S=/tmp/claude-0/s/738666624199/scratchpad; J=$1; shift; cd /home/user/Ahmad-bima; export JOBS=$J NODE_PATH=$PWD/animation-skills/kit/node_modules HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader; mkdir -p $S/ren
for sc in $@; do i=0; while true; do read -r n a b < <(python3 $S/seg.py $sc $i); [ -z "$n" ] && break; i=$((i+1)); [ -f $S/ren/$n.mp4 ] && continue
node studio/engine/render.js studio/tests/film clip $S/ren/tmp_$n.mp4 $a $b > $S/ren/$n.log 2>&1 < /dev/null && mv $S/ren/tmp_$n.mp4 $S/ren/$n.mp4 && echo "ok $n $a $b $(date +%T)" || echo "FAILED $n"; done; done
