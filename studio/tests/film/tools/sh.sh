# sh.sh <out> <n>...  : a sheet of finished pictures, large
S=/tmp/claude-0/s/738666624199/scratchpad; o=$1; shift; a=(); for n in "$@"; do [ -f $S/all/s_$n.jpg ] && a+=(-label $n $S/all/s_$n.jpg); done; montage "${a[@]}" -tile 4x -geometry 640x+4+4 $S/$o.jpg
