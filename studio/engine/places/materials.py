import json,sys,os,struct,zlib,io; import pyarrow.parquet as pq, pyarrow as pa; from httpfile import *; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
Image.MAX_IMAGE_PIXELS=None; R={r[2]:r for r in json.load(open('idx.json'))}
def hdr(b):      # thrift compact struct: returns {id:value}, length
    p=0
    def var():
        nonlocal p; v=s=0
        while 1:
            c=b[p]; p+=1; v|=(c&127)<<s; s+=7
            if c<128: return v
    def z(): v=var(); return (v>>1)^-(v&1)
    def val(t):
        nonlocal p
        if t in(1,2): return t==1
        if t==3: p+=1; return b[p-1]
        if t in(4,5,6): return z()
        if t==7: p+=8; return 0
        if t==8: n=var(); p+=n; return b[p-n:p]
        if t in(9,10):
            c=b[p]; p+=1; n=c>>4; n=var() if n==15 else n; return [val(c&15) for _ in range(n)]
        if t==12: return st()
        raise ValueError(t)
    def st():
        nonlocal p; o={}; i=0
        while 1:
            c=b[p]; p+=1
            if c==0: return o
            d=c>>4; i=i+d if d else z(); o[i]=val(c&15)
    return st(),p
def rows(f,col,want):
    h=RF(B+f); h.seek(max(0,h.n-(1<<18))); h.read(1<<18); m=pq.ParquetFile(h).metadata.row_group(0); c=next(m.column(i) for i in range(m.num_columns) if m.column(i).path_in_schema==col+'.bytes'); codec=c.compression
    o=c.dictionary_page_offset or c.data_page_offset; end=(c.dictionary_page_offset or c.data_page_offset)+c.total_compressed_size; out={}; dic=None; n=0
    while o<end and len(out)<len(want):
        b=s.get(h.u,headers={'Range':f'bytes={o}-{o+2047}'},timeout=60).content; 
        H,l=hdr(b); cs=H[3]; us=H[2]
        if H[1]==2: nv=H[7][1]; isd=True
        else: nv=(H.get(5) or H.get(8))[1]; isd=False
        need=isd or any(n<=w<n+nv for w in want)
        if need:
            d=s.get(h.u,headers={'Range':f'bytes={o+l}-{o+l+cs-1}'},timeout=300).content; d=pa.decompress(d,us,codec.lower()).to_pybytes() if codec!='UNCOMPRESSED' else d
            if isd:
                dic=[]; q=0
                while q<len(d): k=struct.unpack('<I',d[q:q+4])[0]; dic.append(d[q+4:q+4+k]); q+=4+k
                for w in want:
                    if w<len(dic): out[w]=dic[w]      # every picture differs, so the dictionary is in row order
            else:
                i=d.find(b'\x89PNG'); i=i if i>=0 else d.find(b'\xff\xd8\xff'); q=i-4; w=n
                while q<len(d)-4: k=struct.unpack('<I',d[q:q+4])[0]; out[w]=d[q+4:q+4+k]; q+=4+k; w+=1
        if not isd: n+=nv
        o+=l+cs
    return out
def get(name,maps,size,outd):
    f,i=R[name][:2]
    for m in maps:
        p=f'{outd}/{name}.{m}.jpg'
        if os.path.exists(p): continue
        try: im=Image.open(io.BytesIO(rows(f,m,[i])[i])); im.load()
        except Exception as e: print('ERR',name,m,repr(e)[:100]); continue
        if im.mode.startswith('I') or im.mode=='F': import numpy as np; a=np.asarray(im).astype(float); im=Image.fromarray((a/max(1,65535 if a.max()>255 else 255)*255).astype('uint8'))
        im.convert('RGB').resize((size,size),Image.LANCZOS).save(p,quality=92)
if __name__=='__main__':
    size=int(sys.argv[1]); outd=sys.argv[2]; maps=sys.argv[3].split(','); os.makedirs(outd,exist_ok=True)
    with ThreadPoolExecutor(8) as ex: list(ex.map(lambda n:get(n,maps,size,outd),sys.argv[4:]))
