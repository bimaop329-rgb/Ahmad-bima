# final plates, one after another: final.sh <list file>; lines: script camera time target-folder. Lines may be added while it runs
S=/tmp/claude-0/s/738666624199/scratchpad; D=/home/user/Ahmad-bima/studio; L=$S/final.list; n=0
while pgrep -f "bash .*fr2.sh" >/dev/null; do sleep 2; done
while true; do n=$((n+1)); l=$(sed -n ${n}p $L); [ -z "$l" ] && { n=$((n-1)); sleep 3; continue; }; [ "$l" = end ] && break; set -- $l; r=$S/fin/$(basename $4)
$S/bl/v/bin/python $D/sets3d/$1 $r 1 ${5:-40} $2 $([ $3 != - ] && echo $3) > $r.log 2>&1 && $S/bl/v/bin/python $D/sets3d/finish.py $r $D/$4 >> $r.log 2>&1 && echo "ok $4 $(date +%T)" || echo "FAILED $4"; rm -f $r/*.exr; done
