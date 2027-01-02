"""People who laugh together and do not sound like an old TV (the owner, 2 Jan 2027: "like it is coming from a radio", "how young teenagers sound, like 14, 15").
group(people, seconds, seed) -> stereo 48 kHz: every person is one clean recording of one laugh, full from 100 Hz to the top, with an own place left or right, an own distance, an own moment to begin, and breaths between two laughs."""
import os, json, subprocess, functools, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'real'); B = json.load(open(D + '/teens.json')); WHO = {}
for k, v in B.items(): WHO.setdefault(v['who'], []).append(k)
@functools.lru_cache(None)
def rec(n): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/teen_{n}.ogg', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def voice(n, st=0): x = rec(n); k = 2 ** ((B[n]['st'] + st) / 12); return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)
def group(people, d, seed=1, start=.5, near=.5, deep=0, girls=.5):   # start: how long until everybody laughs; near: 1 = all close, 0 = all far; deep: half tones (grown ups: -3)
    q = np.random.default_rng(seed); n = int(d * SR); dry = np.zeros((n + SR, 2)); wet = np.zeros(n + SR); G = sorted(k for k in WHO if k[0] == 'g'); Y = sorted(k for k in WHO if k[0] == 'b'); q.shuffle(G); q.shuffle(Y)
    for i in range(people):
        girl = (i * girls) % 1 < girls - 1e-9 if girls in (0, 1) else (i % 2 == 0) == (girls >= .5) if i < 2 else q.random() < girls; L = G if girl else Y; w = L[(i // 2) % len(L)]; st = q.uniform(-.7, .7) + deep + (0 if i // 2 < len(L) else q.choice([-1.5, 1.5])); far = q.random() ** (.5 + 2 * near); g = 10 ** (-(far * 13 + q.uniform(0, 3)) / 20); pan = q.uniform(-.8, .8) * (.4 + .6 * far); cl = WHO[w][:]; q.shuffle(cl)
        t = (0 if i == 0 else q.random() ** 1.3 * start); j = 0
        while t < d - .15:
            x = voice(cl[j % len(cl)], st); j += 1
            if far > .5: x = sosfilt(butter(1, 9000 - 4500 * far, 'lp', fs=SR, output='sos'), x)
            a = int(t * SR); m = min(len(x), len(dry) - a); dry[a:a + m] += np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1)[:m] * g * 1.41; wet[a:a + m] += x[:m] * g * (.12 + .3 * far); t += len(x) / SR + q.uniform(.05, .9)
    h = q.standard_normal((int(.35 * SR), 2)) * np.exp(-np.arange(int(.35 * SR)) / SR * 15)[:, None]; h[:400] = 0; h /= np.sqrt((h ** 2).sum(0)); y = dry + np.stack([fftconvolve(wet, h[:, c])[:len(dry)] for c in (0, 1)], 1); return y[:n]
if __name__ == '__main__':
    import sys, soundfile as sf; o = []
    for p, d, s in ((1, 2.5, 2), (4, 4, 3), (12, 5, 4), (40, 6, 5)): x = group(p, d, s); m = np.sqrt((x ** 2).mean()); o += [x / m * .08, np.zeros((SR // 2, 2))]; print(p, 'people', round(20 * np.log10(np.abs(x).max() / m), 1), 'dB crest')
    sf.write(sys.argv[1], np.tanh(np.concatenate(o)), SR)
