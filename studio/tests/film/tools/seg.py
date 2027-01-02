import json,sys
d=json.load(open('/home/user/Ahmad-bima/studio/tests/film/timeline.json')); k=sys.argv[1]; a=d['scenes'][k]; b=d['scenes'].get(str(int(k)+1),d['end']); seg=[]
for s in d['shots']:
    if s['s']<a-1e-3 or s['s']>=b-1e-3: continue
    if s.get('clip') or not s['n']: seg.append(None); continue
    if seg and seg[-1] and abs(seg[-1][1]-s['s'])<.02 and seg[-1][1]-seg[-1][0]<14: seg[-1][1]=s['e']
    else: seg.append([s['s'],s['e']])
q=[x for x in seg if x]
if len(sys.argv)<3: print(k,[(round(x,2),round(y,2)) for x,y in q])
elif int(sys.argv[2])<len(q): x=q[int(sys.argv[2])]; print(f"{int(k):02d}_{int(sys.argv[2]):02d}", round(10000+x[0],4), round(10000+x[1],4))
