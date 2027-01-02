#!/usr/bin/env python3
"""Cleans a take and changes as little as possible: long pauses shorter, a little clearness, same loudness. Nothing is stretched, no echo, no made-up air (the owner, 2 Jan 2027: the old chain sounded dull).
    clean.py <in.wav> <out.wav> [longest pause in s, 0.28] [half tones up or down, 0]      only for characters, never for the narrator"""
import subprocess, sys, tempfile, numpy as np, soundfile as sf
from scipy import signal
def clean(x, sr, gap=.28, semi=0):
    SR = 48000; x = signal.resample_poly(x, SR, sr) if sr != SR else x
    if semi:
        d = tempfile.mkdtemp(); sf.write(d + '/a.wav', x, SR, subtype='FLOAT'); subprocess.run(['rubberband-r3', '-q', '--pitch', str(semi), d + '/a.wav', d + '/b.wav'], check=True); x, _ = sf.read(d + '/b.wav')
    h = SR // 100; e = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)]); q = e < .012 * np.abs(x).max(); o, p, i = [], 0, 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i > 3:
            a, b = i * h, j * h; keep = 0 if i == 0 else int(min((b - a) / SR, gap) * SR); m = keep // 2; seg = x[p:a + m].copy(); f = min(len(seg), 240)
            if f: seg[-f:] *= np.linspace(1, 0, f)
            o.append(seg); p = max(b - (keep - m), a + m) if i else max(b - 480, 0)
        i = j + 1
    o.append(x[p:]); y = np.concatenate(o); y[:240] *= np.linspace(0, 1, 240); y[-480:] *= np.linspace(1, 0, 480)
    y = signal.sosfiltfilt(signal.butter(2, 65, 'high', fs=SR, output='sos'), y); y = y + .30 * signal.sosfiltfilt(signal.butter(1, 3200, 'high', fs=SR, output='sos'), y)
    y *= .125 / np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)); return y, SR
def level(y): k = np.abs(y); return np.where(k > .7, np.sign(y) * (.7 + .22 * np.tanh((k - .7) / .22)), y)      # only the very tops are rounded
if __name__ == '__main__':
    a = sys.argv; x, sr = sf.read(a[1]); y, SR = clean(x, sr, float(a[3]) if len(a) > 3 else .28, float(a[4]) if len(a) > 4 else 0); sf.write(a[2], level(y), SR, subtype='PCM_24')
