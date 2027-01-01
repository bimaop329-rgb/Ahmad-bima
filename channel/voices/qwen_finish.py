import json,numpy as np,soundfile as sf,subprocess
def pit(x,sr):
    N=int(.05*sr);F=[]
    for i in range(0,len(x)-N,N//2):
        s=x[i:i+N]*np.hanning(N)
        if np.sqrt((s**2).mean())<.02: continue
        c=np.fft.irfft(abs(np.fft.rfft(s,4*N))**2)[:N]; w=np.fft.irfft(abs(np.fft.rfft(np.hanning(N),4*N))**2)[:N]; c=c/c[0]/(w/w[0]+1e-3)
        lo,hi=int(sr/400),int(sr/65); j=lo+c[lo:hi].argmax()
        if c[j]>.75: 
            k=[q for q in range(lo,hi) if c[q]>.9*c[j] and c[q]>=c[q-1] and c[q]>=c[q+1]]; F.append(sr/(k[0] if k else j))
    return np.percentile(F,[10,50,90]).round()
for n,sp,o in [('energy',1.27,'energy-f'),('deep',1.15,'deep-f'),('ryan',1.27,'ryan-f'),('aiden',1.36,'aiden-f'),('low',None,'low-f'),('low2',None,'low2-f')]:
    x,sr=sf.read(n+'.wav'); w=json.load(open(n+'.words.json')); out=[];p=0; sp=sp or max(1.,(len(x)/sr)/19.); B=[k for k,a in enumerate(w) if a['w'].lower().strip('.,') in('left','right')]+[0]; B=B[:4]+[B[3]+1]; assert w[B[4]]['w'].startswith('People')
    for i,a in enumerate(w):   # the four beat words: about .95 s apart at the end
        if i in B[1:]:
            d=a['s']-w[i-1]['s']; add=max(0,(.95 if i<B[4] else 1.05)*sp-d); c=int((a['s']+.05)*sr)
            q=max(p,c-int(.3*sr)); r=np.array([np.abs(x[k:k+240]).mean() for k in range(q,c,120)]); c=q+120*int(np.where(r<max(r.min()*1.6,.05*r.max()))[0].max())
            out+=[x[p:c],np.zeros(int(add*sr))]; p=c
    x2=np.concatenate(out+[x[p:]]); sf.write('t.wav',x2,sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',f'rubberband=tempo={sp}:formant=preserved:pitchq=quality,highpass=f=65,equalizer=f=180:t=q:w=.9:g=1.5,equalizer=f=4000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=6,aresample=48000','-ac','1',o+'.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.wav','-b:a','192k',o+'.mp3'],check=True)
    y,s=sf.read(o+'.wav'); print(o,round(sp,2),round(len(y)/s,1),'s pitch 10/50/90',pit(y,s))
for f in ['../../vc/taylor.wav','../../vc/ours.wav']: y,s=sf.read(f); print(f,pit(y,s))
