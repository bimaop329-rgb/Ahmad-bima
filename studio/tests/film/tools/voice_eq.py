# eq.py in.wav out.wav : our own voice, tone curve brought near the measured close microphone sound (1/3 octave, smoothed, at most +11 dB), loudness -18 LUFS-ish
import sys,numpy as np,soundfile as sf,scipy.signal as sg
def spec(x,sr):
    f,P=sg.welch(x,sr,nperseg=4096); c=60*2**(np.arange(0,26)/3); c=c[c<11000]; return c,np.array([10*np.log10(P[(f>=a/2**(1/6))&(f<a*2**(1/6))].mean()+1e-14) for a in c])
REF=sys.argv[3] if len(sys.argv)>3 else None
x,sr=sf.read(sys.argv[1]); x=x if x.ndim==1 else x.mean(1)
r,s2=sf.read(REF); r=r if r.ndim==1 else r.mean(1)
c,a=spec(x,sr); c2,b=spec(r,s2); n=min(len(a),len(b)); d=(b-a)[:n]; d-=np.mean(d[(c[:n]>200)&(c[:n]<1000)]); d=np.convolve(np.pad(d,1,'edge'),[.25,.5,.25],'valid')*.8; d=np.clip(d,-7,11); print([f"{int(q)}:{v:+.0f}" for q,v in zip(c[:n],d)])
fr=np.fft.rfftfreq(2048,1/sr); g=10**(np.interp(np.log(np.maximum(fr,40)),np.log(c[:n]),d)/20); h=np.fft.fftshift(np.fft.irfft(g))*np.hanning(2048); y=sg.fftconvolve(x,h,'same'); y*=.1/np.sqrt(np.mean(y[np.abs(y)>np.abs(y).max()*.05]**2)); y=np.tanh(y*1.1)/1.1; sf.write(sys.argv[2],y,sr)
