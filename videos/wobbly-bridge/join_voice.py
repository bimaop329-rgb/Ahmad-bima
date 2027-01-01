# Puts the takes of the narrator together: pace, pauses, even loudness, warm and clear sound.   join_voice.py audio/vo.wav
import json, sys, subprocess, numpy as np, soundfile as sf
T = [('a0', 1.30, .20), ('b2', 1.19, .24), ('c2', 1.08, .22), ('d2', 1.13, .26), ('e2', 1.17, .85), ('f2', 1.03, 0)]   # take, pace, pause after
SR = 48000; out = []
for n, sp, gap in T:
    x, sr = sf.read(f'audio/takes/{n}.wav'); w = json.load(open(f'audio/takes/{n}.words.json'))
    h = int(.01 * sr); e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)]); q = e < .018 * np.abs(x).max()
    beat = [a['s'] for a in w if a['w'].lower().strip('.,') in ('left', 'right')]; cut = []; i = 0
    while i < len(q):                                # quiet places
        j = i
        while j < len(q) and q[j]: j += 1
        if j > i: cut.append((i * h, j * h))
        i = j + 1
    o = []; p = cut[0][1] - int(.02 * sr) if cut and cut[0][0] == 0 else 0; end = len(x)
    if cut and cut[-1][1] >= len(x) - 3 * h: end = cut[-1][0] + int(.05 * sr); cut = cut[:-1]
    for a, b in cut:
        if a < p: continue
        d = (b - a) / sr / sp; near = [k for k in beat if -.12 < k - b / sr < .12]
        want = d
        if near: want = max(d, .54 if near[0] != beat[0] else .36)                       # left ... right ... slow and easy
        elif beat and 0 < a / sr - beat[-1] < .7 and d > .1: want = max(d, .42)
        elif d > .34: want = .34 + (d - .34) * .35                                      # no dead air
        m = (a + b) // 2; c = int(abs(want - d) * sp * sr / 2)
        if want >= d: o += [x[p:m], np.zeros(2 * c)]; p = m
        else: o.append(x[p:m - c]); p = m + c
    o.append(x[p:end]); y = np.concatenate(o); f = int(.008 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    y *= .1 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)); sf.write('audio/t.wav', y, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'audio/t.wav', '-af', f'rubberband=tempo={sp}:formant=preserved:pitchq=quality,aresample={SR}', '-ac', '1', 'audio/t2.wav'], check=True)
    y, _ = sf.read('audio/t2.wav'); out += [y, np.zeros(int(gap * SR))]; print(n, round(len(y) / SR, 2))
sf.write('audio/t.wav', np.concatenate(out) * .8, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'audio/t.wav', '-af', 'highpass=f=70,equalizer=f=190:t=q:w=.8:g=2.5,equalizer=f=420:t=q:w=1:g=-1.5,equalizer=f=3000:t=q:w=1.2:g=1,deesser=i=.25,acompressor=threshold=-22dB:ratio=3:attack=6:release=110:makeup=3,dynaudnorm=f=400:g=15:m=4:p=.85,alimiter=limit=.85:level=false', '-ac', '1', sys.argv[1]], check=True)
