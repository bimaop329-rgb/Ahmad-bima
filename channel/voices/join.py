#!/usr/bin/env python3
"""Puts the takes of the narrator together: pace, pauses, even loudness, clear and full sound. For every video, Short or long.
    join.py <plan.json> <out.wav>      run in the folder that holds audio/takes/ (apt install rubberband-cli)
plan.json: {"takes": [["a0", 1.30, 0.20], ...], "beats": ["left", "right"]}
  takes  name in audio/takes/, pace (1.2 = 20 % faster), pause after it in seconds
  beats  single words that are said slowly and easily, about 0.95 s apart (the owner's rule)
  highs  optional dB change above 8.5 kHz, normally 0
Each take needs <name>.wav and <name>.words.json (animation-skills/kit/words.py). Never cut the result at 15 kHz: then it sounds like a radio."""
import json, os, subprocess, sys, tempfile, numpy as np, soundfile as sf
from scipy import signal
P = json.load(open(sys.argv[1])); B = [b.lower() for b in P.get('beats', [])]; SR = 48000; out = []; D = tempfile.mkdtemp(); A, A2 = D + '/a.wav', D + '/b.wav'
def air(y):      # the voice tool stops at 12 kHz: build the air above 11 kHz from the voice's own 5.5 to 11 kHz
    lo = signal.sosfiltfilt(signal.butter(8, 11400, fs=SR, output='sos'), y); b = signal.sosfiltfilt(signal.butter(6, [5600, 11000], 'band', fs=SR, output='sos'), y)
    up = np.real(signal.hilbert(b) * np.exp(2j * np.pi * 5200 * np.arange(len(y)) / SR)); up = signal.sosfiltfilt(signal.butter(6, 10900, 'high', fs=SR, output='sos'), up)
    return lo + signal.sosfilt(signal.butter(1, 13000, fs=SR, output='sos'), up) * .6
for n, sp, gap in P['takes']:
    x, sr = sf.read(f'audio/takes/{n}.wav'); w = json.load(open(f'audio/takes/{n}.words.json'))
    h = int(.01 * sr); e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)]); q = e < .018 * np.abs(x).max()
    beat = [a['s'] for a in w if a['w'].lower().strip('.,!?') in B]; cut = []; i = 0
    while i < len(q):                                # quiet places
        j = i
        while j < len(q) and q[j]: j += 1
        if j > i: cut.append((i * h, j * h))
        i = j + 1
    o = []; p = cut[0][1] - int(.02 * sr) if cut and cut[0][0] == 0 else 0; p = max(p, 0); end = len(x)
    if cut and cut[-1][1] >= len(x) - 3 * h: end = cut[-1][0] + int(.05 * sr); cut = cut[:-1]
    for a, b in cut:
        if a < p: continue
        d = (b - a) / sr / sp; near = [k for k in beat if -.12 < k - b / sr < .12]; want = d
        if near: want = max(d, .54 if near[0] != beat[0] else .36)                       # one beat word ... and the next one: slow and easy
        elif beat and 0 < a / sr - beat[-1] < .7 and d > .1: want = max(d, .42)
        elif d > .34: want = .34 + (d - .34) * .35                                      # no dead air
        m = (a + b) // 2; c = int(abs(want - d) * sp * sr / 2)
        if want >= d: o += [x[p:m], np.zeros(2 * c)]; p = m
        else: o.append(x[p:m - c]); p = m + c
    o.append(x[p:end]); y = np.concatenate(o); f = int(.008 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    y *= .1 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)); sf.write(A, air(signal.resample_poly(y, SR, sr)), SR, subtype='FLOAT')
    subprocess.run(['rubberband-r3', '-q', '--formant', '--tempo', str(sp), A, A2], check=True)     # the fine engine: no smear
    y, _ = sf.read(A2); out += [y, np.zeros(int(gap * SR))]; print(n, round(len(y) / SR, 2), 's')
sf.write(A, np.concatenate(out) * .8, SR, subtype='FLOAT')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', A, '-af', f"highpass=f=65,equalizer=f=170:t=q:w=.9:g=3,equalizer=f=900:t=q:w=.9:g=-3,equalizer=f=3000:t=q:w=1.2:g=-.5,equalizer=f=5200:t=q:w=1:g=2,highshelf=f=8500:g={3 + P.get('highs', 0)},deesser=i=.1,acompressor=threshold=-18dB:ratio=2:attack=15:release=160:makeup=1.5,alimiter=limit=.85:level=false", '-ac', '1', sys.argv[2]], check=True)
print('wrote', sys.argv[2], round(sf.info(sys.argv[2]).duration, 2), 's')
