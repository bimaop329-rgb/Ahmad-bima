# ft.py 1301:2.9 1302:.8 ... -> film times for pb.sh
import json,sys
d=json.load(open('/home/user/Ahmad-bima/studio/tests/film/timeline.json')); t={s['n']:s for s in d['shots']}
print(','.join(f"{10000+t[int(a.split(':')[0])]['s']+float(a.split(':')[1]):.2f}" for a in sys.argv[1:]))
