# applause out of single hands: real claps are cut out of our close recordings (real/app_light, app_small, app_mid), then every person in the hall claps on his own, in his own rhythm.
# Recordings of big halls sound like rain or a radio, because no single hand is left in them.   group(people, seconds, seed, build=seconds until all clap, near=how many sit close)
import os, numpy as np, scipy.signal as sg, subprocess
H = os.path.dirname(os.path.abspath(__file__)) + '/real/'; SR = 48000; _C = None
def rd(n): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', H + n + '.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def cuts():   # single claps: a sharp start after a quieter moment, cut before the next one
    global _C
    if _C: return _C
    out = []
    for n in ('app_light', 'app_small', 'app_mid'):
        x = sg.sosfiltfilt(sg.butter(2, 180, 'hp', fs=SR, output='sos'), rd(n)); h = 96; e = np.sqrt(np.add.reduceat(x[:len(x) // h * h] ** 2, np.arange(0, len(x) // h * h, h)) / h)
        for i in range(20, len(e) - 60):
            b = np.median(e[i - 14:i - 2]); 
            if e[i] > 4.5 * b and e[i] == e[i - 6:i + 12].max() and e[i] > .25 * np.percentile(e, 99):
                j = next((k for k in range(i + 14, i + 60) if e[k] > .55 * e[i]), i + 60); y = x[(i - 2) * h:j * h].copy(); L = len(y)
                if L < .04 * SR: continue
                t = np.arange(L) / SR; y *= np.minimum(1, t / .0008) * np.exp(-np.maximum(0, t - .012) * 30) * np.minimum(1, (L / SR - t) / .01); out.append((e[i] / (b + 1e-6), y / np.abs(y).max()))
    out.sort(key=lambda c: -c[0]); _C = [c for _, c in out[:60]]; return _C
def group(people=260, L=4., seed=1, build=1.2, near=.10, slow=1.):
    q = np.random.default_rng(seed); C = cuts(); n = int((L + .3) * SR); o = np.zeros((n, 2)); far = np.zeros((n, 2)); V = []
    for c in C[:40]:
        for st in (-3, -1.5, 0, 1.5): k = 2 ** (st / 12); V.append(np.interp(np.arange(0, len(c) - 1, k), np.arange(len(c)), c))
    dull = [sg.sosfilt(sg.butter(1, 7000, 'lp', fs=SR, output='sos'), v) for v in V]
    for i in range(people):
        close = i < people * near; hand = int(q.integers(len(V))); rate = q.normal(3.9, .45) * slow; t = (0 if i < 2 else build * q.random() ** .55) + q.uniform(0, .25); pan = q.uniform(-.95, .95); g = (q.uniform(.5, 1.) if close else q.uniform(.10, .34)) ; bus = o if close else far; src = V if close else dull
        while t < L:
            y = src[(hand + int(q.integers(-1, 2))) % len(src)]; a = int(t * SR); m = min(len(y), n - a); v = g * q.uniform(.7, 1.1); bus[a:a + m, 0] += y[:m] * v * np.sqrt((1 - pan) / 2); bus[a:a + m, 1] += y[:m] * v * np.sqrt((1 + pan) / 2); t += max(.14, 1 / rate * q.normal(1, .07))
    x = o + far; return x + .6 * sg.sosfilt(sg.butter(1, 3500, 'hp', fs=SR, output='sos'), x, axis=0)   # a little clearer, as in the close recordings
if __name__ == '__main__':
    import soundfile as sf, sys; print(len(cuts()), 'claps', [round(len(c) / SR * 1000) for c in cuts()[:20]]); x = group(); sf.write(sys.argv[1], x / np.abs(x).max() * .8, SR)
