# work.sh <worker>: takes the next piece nobody has taken (jobs.txt: name folder start end), draws it, goes on until none is left. Remove ren/<name>.lock to draw a piece again
S=/tmp/claude-0/s/738666624199/scratchpad; cd /home/user/Ahmad-bima; export JOBS=1 NODE_PATH=$PWD/animation-skills/kit/node_modules HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader
while true; do got=; while read -r n d a b; do [ -f $S/ren/$n.mp4 ] && continue; mkdir $S/ren/$n.lock 2>/dev/null || continue; got=1
  if node studio/engine/render.js $d clip $S/ren/tmp_$n.mp4 $a $b > $S/ren/$n.log 2>&1 < /dev/null; then mv $S/ren/tmp_$n.mp4 $S/ren/$n.mp4; echo "ok $n $(date +%T)"; else echo "FAILED $n $(date +%T)"; fi; break; done < $S/jobs.txt; [ -z "$got" ] && break; done; echo "worker $1 done"
