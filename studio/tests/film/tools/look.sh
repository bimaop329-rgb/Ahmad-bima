# look.sh name n n n ...: 4 wide, big enough to see hands
S=/tmp/claude-0/s/738666624199/scratchpad; o=$1; shift; f=""; for n in "$@"; do [ -f $S/all/s_$n.jpg ] && f="$f -label $n $S/all/s_$n.jpg"; done
montage $f -tile 4x -geometry 636x358+2+2 -pointsize 14 -quality 86 $S/$o.jpg
