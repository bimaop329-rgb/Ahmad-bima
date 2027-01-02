# again.sh <piece...> : draw these pieces again (a free worker takes them next)
S=/tmp/claude-0/s/738666624199/scratchpad; for n in "$@"; do rm -f "$S/ren/${n:?}.mp4"; rmdir "$S/ren/${n:?}.lock" 2>/dev/null; done
