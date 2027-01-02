# face.py name n n n: sheet 4 wide with the spoken line under each picture
import json,sys,subprocess
S='/tmp/claude-0/s/738666624199/scratchpad/'; L=json.load(open('/home/user/Ahmad-bima/studio/tests/film/lines.json'))
def cap(n):
    v=L.get(str(n),'') if isinstance(L,dict) else ''
    v=v if isinstance(v,str) else ' '.join(map(str,v)) if isinstance(v,list) else str(v)
    return (n+' '+v)[:80].replace('%','').replace('@','')
a=['montage']
for n in sys.argv[2:]: a+=['-label',cap(n),f'{S}all/s_{n}.jpg']
subprocess.run(a+['-tile','4x','-geometry','640x360+2+2','-pointsize','13','-quality','87',S+sys.argv[1]+'.jpg'],check=True)
