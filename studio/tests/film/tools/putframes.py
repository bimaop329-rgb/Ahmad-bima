import json,subprocess,os,sys   # putframes.py: single frames redrawn -> tiny patches z_p*.mp4, first in the job list
S='/tmp/claude-0/s/738666624199/scratchpad/'; tag=sys.argv[1]; fr=S+sys.argv[2]; runs=json.load(open(S+sys.argv[3])); new=''
for k,(a,b) in enumerate(runs):
    n=f'{tag}_p{k}'; L=''.join(f"file '{fr}/f_{i}.jpg'\nduration {1/30}\n" for i in range(a,b+1)); 
    subprocess.run(['ffmpeg','-v','error','-y','-f','image2','-r','30','-start_number',str(a),'-i',f'{fr}/f_%d.jpg','-frames:v',str(b-a+1),'-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f'{S}ren/{n}.mp4'],check=True)
    new+=f'{n} studio/tests/film {10000+a/30} {10000+(b+1)/30}\n'
t=''.join(l for l in open(S+'jobs.txt') if not l.startswith(tag+'_p')); open(S+'jobs.txt','w').write(new+t)
