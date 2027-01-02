import sys,json,numpy as np,librosa
def sents(w):
    out=[[]]
    for q in w:
        out[-1].append(q)
        if q['w'][-1] in '.?!': out.append([])
    return [s for s in out if s]
def go(f,lines=True,only=None):
    y,sr=librosa.load(f,sr=16000); yy,s2=librosa.load(f,sr=48000); W=json.load(open(f.replace('.wav','.words.json')))
    f0,v,p=librosa.pyin(y,fmin=60,fmax=420,sr=sr,frame_length=1024,hop_length=160); t=np.arange(len(f0))*.01; S=[]
    for s in sents(W):
        a,b=s[0]['s'],s[-1]['e']+.1; m=(t>=a)&(t<b)&v; q=f0[m]; q=q[~np.isnan(q)]
        if len(q)<5: continue
        k=len(q)//4; n=len(s); S.append((a,b,n,np.median(q),np.percentile(q,10),np.percentile(q,90),12*np.log2(np.median(q[-max(3,k):])/np.median(q[:max(3,k)])),12*np.std(np.log2(q)),60*n/(b-a),' '.join(x['w'] for x in s)))
    if lines:
        for s in S: print(f"{s[0]:5.1f} {s[3]:4.0f} Hz ({s[4]:.0f}-{s[5]:.0f}) end {s[6]:+.1f} st, moves {s[7]:.1f} st, {s[8]:.0f} wpm | {s[9][:70]}")
    N=[s for s in S if only is None or only(s)]; A=np.concatenate([yy[int(s[0]*s2):int(s[1]*s2)] for s in N]); P=np.abs(np.fft.rfft(A))**2; fr=np.fft.rfftfreq(len(A),1/s2); e=lambda a,b:10*np.log10(P[(fr>=a)&(fr<b)].sum()/P[fr>60].sum())
    gaps=[S[i+1][0]-S[i][1]+.1 for i in range(len(S)-1)]
    r=np.sqrt(np.convolve(A**2,np.ones(1440)/1440,'same')[::480]); r=r[r>r.max()*.03]
    flat=np.median(librosa.feature.spectral_flatness(y=A,n_fft=2048)[0])
    print(f"{f.split('/')[-1]}: pitch {np.median([s[3] for s in N]):.0f} ({np.median([s[4] for s in N]):.0f}-{np.median([s[5] for s in N]):.0f}), moves {np.median([s[7] for s in N]):.1f} st, end {np.median([s[6] for s in N]):+.1f}, pace {np.median([s[8] for s in N]):.0f} wpm, pause median {np.median(gaps):.2f} s, words/sentence {np.mean([s[2] for s in N]):.1f}; bands 60-250 {e(60,250):.1f} 250-500 {e(250,500):.1f} .5-2k {e(500,2000):.1f} 2-5k {e(2000,5000):.1f} 5k+ {e(5000,16000):.1f}; loudness moves {20*np.log10(np.percentile(r,95)/np.percentile(r,30)):.1f} dB, air {flat:.4f}")
if __name__=='__main__':
    go(sys.argv[1],len(sys.argv)>2)
