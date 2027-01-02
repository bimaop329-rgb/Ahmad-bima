# until.sh <n> : waits until n pieces are ready, a piece failed or all workers stopped
S=/tmp/claude-0/s/738666624199/scratchpad; while true; do k=$(ls $S/ren | grep -v tmp | grep -c mp4); [ $k -ge $1 ] && break; grep -q FAILED $S/work?.log && break; [ -z "$(pgrep -f 'work.sh')" ] && break; sleep 10; done; date; echo $k pieces; cat $S/work?.log
