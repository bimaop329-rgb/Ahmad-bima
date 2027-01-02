S=/tmp/claude-0/s/738666624199/scratchpad; cd /home/user/Ahmad-bima; export NODE_PATH=$PWD/animation-skills/kit/node_modules HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader; D=$S/all; mkdir -p $D
L=$(python3 -c "
import json;d=json.load(open('studio/tests/film/timeline.json'));n=[a['n'] for a in d['shots'] if a['n']]
print('\n'.join(','.join(map(str,n[i:i+12])) for i in range(0,len(n),12)))")
echo "$L" | xargs -P 4 -I{} sh -c "node studio/engine/render.js studio/tests/film stills {} $D > /dev/null 2>$S/all_err.log; echo {}"
