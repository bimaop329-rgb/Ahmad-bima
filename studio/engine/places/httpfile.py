import requests, io, time
B='https://huggingface.co/datasets/gvecchio/MatSynth/resolve/main/'; s=requests.Session(); s.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=40,max_retries=3))
class RF(io.RawIOBase):
    def __init__(f,u,bs=1<<18):
        f.p=0; f.c={}; f.bs=bs; r=s.get(u,headers={'Range':'bytes=0-0'},timeout=40); r.raise_for_status(); f.u=r.url; f.n=int(r.headers['Content-Range'].split('/')[1])
    def readable(f): return True
    def seekable(f): return True
    def tell(f): return f.p
    def seek(f,o,w=0): f.p=o if w==0 else f.p+o if w==1 else f.n+o; return f.p
    def read(f,n=-1):
        if n<0: n=f.n-f.p
        if n<=0: return b''
        a=f.p; b=min(f.n,a+n)
        for x,d in f.c.items():
            if x<=a and b<=x+len(d): f.p=b; return d[a-x:b-x]
        e=min(f.n,max(b,a+f.bs)); d=s.get(f.u,headers={'Range':f'bytes={a}-{e-1}'},timeout=120).content; 
        if len(d)<20e6: f.c[a]=d
        f.p=b; return d[:b-a]
    def readinto(f,b): d=f.read(len(b)); b[:len(d)]=d; return len(d)
