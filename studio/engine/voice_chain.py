# makes a computer voice sound like a finished YouTube narration: clear, close, even, bright
import numpy as np
from scipy import signal as sg
def bi(x,sr,f,g,q=.8,kind='peak'):
    A=10**(g/40);w=2*np.pi*f/sr;c=np.cos(w);al=np.sin(w)/(2*q)
    if kind=='peak': b=[1+al*A,-2*c,1-al*A];a=[1+al/A,-2*c,1-al/A]
    else:
        s=2*np.sqrt(A)*al; b=[A*((A+1)+(A-1)*c+s),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-s)];a=[(A+1)-(A-1)*c+s,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-s]
    return sg.lfilter(np.array(b)/a[0],np.array(a)/a[0],x)
def comp(x,sr,th,ratio,at=.004,re=.09,look=.003):
    e=np.abs(x);ca,cr=np.exp(-1/(at*sr)),np.exp(-1/(re*sr)); n=int(sr*.001); p=np.maximum.reduceat(e,np.arange(0,len(e),n)); ca,cr=ca**n,cr**n; o=np.zeros(len(p));v=0
    for i,q in enumerate(p): v=ca*v+(1-ca)*q if q>v else cr*v+(1-cr)*q; o[i]=v
    d=20*np.log10(o+1e-6); g=-np.maximum(0,d-th)*(1-1/ratio); g=np.interp(np.arange(len(x))+look*sr,np.arange(len(p))*n,g); return x*10**(g/20)
def polish(x,sr,pres=5.5,air=5,body=1.5):
    x=sg.resample_poly(x,48000,sr); sr=48000; x=x/np.sqrt(np.mean(x**2))*.1
    x=sg.sosfilt(sg.butter(3,78,'hp',fs=sr,output='sos'),x); x=bi(x,sr,160,body); x=bi(x,sr,380,-2.5,1); x=comp(x,sr,-22,3)
    x=bi(x,sr,3300,pres,.6); x=bi(x,sr,7000,air,.7,'shelf')
    h=sg.sosfilt(sg.butter(4,[3800,8500],'bp',fs=sr,output='sos'),x); h=sg.sosfilt(sg.butter(4,[8500,15500],'bp',fs=sr,output='sos'),np.tanh(h*14)*.05*np.minimum(1,np.abs(h)*40)); x=x+h*.8     # the top octaves the model cannot make
    s=sg.sosfilt(sg.butter(4,[5200,10500],'bp',fs=sr,output='sos'),x); e=np.sqrt(np.convolve(s**2,np.ones(480)/480,'same')); r=np.sqrt(np.convolve(x**2,np.ones(9600)/9600,'same')); g=np.minimum(1,.42*r/(e+1e-6)); x=x-s*(1-g)   # sharp s sounds held down
    x=comp(x,sr,-16,2.5,.002,.05); return x/np.sqrt(np.mean(x**2))*.11,sr
