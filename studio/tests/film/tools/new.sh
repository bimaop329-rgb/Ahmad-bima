# new.sh <fps> <cols> <width>: sheet of all pieces finished since the last look
S=/tmp/claude-0/s/738666624199/scratchpad; touch $S/seen.txt; N=$(ls $S/ren | grep -v tmp | grep mp4 | sed 's/.mp4//' | grep -vxFf $S/seen.txt | tr '\n' ' '); echo $N; echo $N | tr ' ' '\n' >> $S/seen.txt; bash $S/strip.sh $1 $2 $3 $N
