import json,sys
d=json.load(open('/home/user/Ahmad-bima/studio/tests/film/timeline.json')); import re
out=[]
for s in d['shots']:
    n=s['n']
    if not n or s['e']-s['s']<=3.3: continue
    f=open(f'/home/user/Ahmad-bima/studio/tests/film/s{n//100:02d}.js').read(); 
    try: g=open(f'/home/user/Ahmad-bima/studio/tests/film/s{n//100:02d}b.js').read()
    except: g=''
    t=f+'\n'+g; m=re.search(r'\n\s*%d: (.*)'%n,t); b=m[1] if m else ''
    if 'A_(' in b: continue
    out.append(round(10000+s['s']+(s['e']-s['s'])*.8,2))
print(','.join(map(str,out)))
