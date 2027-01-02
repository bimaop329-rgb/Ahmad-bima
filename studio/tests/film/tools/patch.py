import json,sys   # patch.py name:shot ... : draw this shot again as a patch, first in the queue
S='/tmp/claude-0/s/738666624199/scratchpad/'
g={q['n']:q for q in json.load(open('/home/user/Ahmad-bima/studio/tests/film/timeline.json'))['shots']}
new=''.join(f"{x.split(':')[0]} studio/tests/film {10000+g[int(x.split(':')[1])]['s']} {10000+g[int(x.split(':')[1])]['e']}\n" for x in sys.argv[1:])
t=open(S+'jobs.txt').read(); open(S+'jobs.txt','w').write(new+t); print(new)
