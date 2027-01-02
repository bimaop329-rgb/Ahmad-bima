# finds a repeat: left against right, and the sound against itself later
import sys,numpy as np,soundfile as sf
for f in sys.argv[1:]:
    x,sr=sf.read(f); x=x if x.ndim==2 else x[:,None]; n=min(len(x),30*sr); x=x[:n]
    def cc(a,b):
        N=2*len(a); r=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N)),N)/np.sqrt((a**2).sum()*(b**2).sum()+1e-9); return r
    o=f.split('/')[-1]+f': {x.shape[1]} ch'
    if x.shape[1]==2: r=cc(x[:,0],x[:,1]); k=int(np.abs(r).argmax()); k=k if k<n else k-2*n; o+=f' | left/right best match {np.abs(r).max():.2f} at {1000*k/sr:.0f} ms'
    m=x.mean(1); r=np.abs(cc(m,m)); a=int(.03*sr); b=int(1.5*sr); k=a+int(r[a:b].argmax()); o+=f' | repeat of itself {r[k]:.2f} at {1000*k/sr:.0f} ms'; print(o)
