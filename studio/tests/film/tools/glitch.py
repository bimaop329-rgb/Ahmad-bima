# looks for faults over the whole film: pictures of one flat colour, single odd frames, hard jumps that are not a cut of the plan
import subprocess,json,numpy as np,sys
W,H=96,54; p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}:flags=area','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
F=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    F.append(np.frombuffer(b,np.uint8).reshape(H,W).astype(np.int16))
F=np.array(F); n=len(F); print(n,'frames')
sd=F.reshape(n,-1).std(1); flat=np.where(sd<4)[0]
def runs(a):
    o=[]
    for i in a:
        if o and i-o[-1][1]<=1: o[-1][1]=i
        else: o.append([i,i])
    return [(round(x/30,2),round(y/30,2)) for x,y in o]
print('flat',runs(flat))
d1=np.abs(F[1:]-F[:-1]).reshape(n-1,-1).mean(1); d2=np.abs(F[2:]-F[:-2]).reshape(n-2,-1).mean(1)
odd=[i+1 for i in range(n-2) if d1[i]>3 and d1[i+1]>3 and d2[i]<.35*min(d1[i],d1[i+1])]; print('single odd frames',[round(i/30,2) for i in odd])
cuts={round(s['s']*30) for s in json.load(open('/home/user/Ahmad-bima/studio/tests/film/timeline.json'))['shots']}
j=[i+1 for i in range(n-1) if d1[i]>14 and not any(abs(i+1-c)<=1 for c in cuts)]; print('jumps not at a shot start',len(j),[round(i/30,2) for i in j])
fz=runs(np.where(d1<.004)[0]); print('still longer than 1.5 s',[x for x in fz if x[1]-x[0]>1.5])
