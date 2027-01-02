"""A punch that is a punch, not a click (the owner, 2 Jan 2027; measured at their two videos: 00_BIBLE/study-punches.md).
punch(big, seed, slap) -> stereo 48 kHz, the hit lies at LEAD seconds. Layers: a short rush of cloth and air, a real boxing recording for the body, a real slap of a fist, and a boom that drops from about 160 to 55 Hz.
big 0 = a light blow, 1 = the heaviest. slam(seed) -> a giant body hits a stone floor. block(seed) -> arm against arm: no boom, dull."""
import os, numpy as np, subprocess
from scipy.signal import butter, sosfiltfilt, resample
SR = 48000; LEAD = .20; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'real'); _c = {}
def rec(n):
    if n not in _c: x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{n}.ogg', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], capture_output=True).stdout, np.float32).astype(float); _c[n] = x / np.abs(x).max()
    return _c[n]
flt = lambda x, k, f, o=3: sosfiltfilt(butter(o, f, k, fs=SR, output='sos'), x); T = lambda d: np.arange(int(d * SR)) / SR
def hit_of(n, d=.5, st=0., before=.012):   # the strongest blow in a recording, a little higher or lower
    x = rec(n); e = np.convolve(x ** 2, np.ones(240) / 240, 'same'); p = int(e.argmax()); e0 = e[max(0, p - 2400):p]; i = p - len(e0) + (int(np.where(e0 < e[p] * .02)[0][-1]) if (e0 < e[p] * .02).any() else 0); y = x[max(0, i - int(before * SR)):i + int(d * SR)].copy(); y[:48] *= np.linspace(0, 1, 48); n_ = min(2400, len(y)); y[-n_:] *= np.linspace(1, 0, n_); y = resample(y, int(len(y) / 2 ** (st / 12))); return y / np.abs(y).max()
def boom(f0=165, f1=55, d=.5, k=8.5, drop=30, over=.45): t = T(d); ph = 2 * np.pi * (f1 * t + (f0 - f1) / drop * (1 - np.exp(-t * drop))); x = np.sin(ph) + over * np.sin(2 * ph) * np.exp(-t * 16) + .22 * np.sin(3 * ph) * np.exp(-t * 26); return np.tanh(1.5 * x) * np.exp(-t * k) * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .05)
def room(x, wet=.10, s=1.1, seed=1):   # a big stone hall, far behind the blow
    q = np.random.default_rng(seed); t = T(s); h = np.stack([flt(q.standard_normal(len(t)), 'bp', [160, 2600]) * np.exp(-t * 5.2) for _ in (0, 1)], 1); h[:int(.018 * SR)] = 0; h /= np.sqrt((h ** 2).sum(0)); m = x.mean(1); n = 1 << int(np.ceil(np.log2(len(m) + len(t)))); w = np.stack([np.fft.irfft(np.fft.rfft(m, n) * np.fft.rfft(h[:, c], n), n)[:len(m) + len(t)] for c in (0, 1)], 1); w[:len(x)] += x / wet; return w * wet
def mixdown(L, d, wet=.10, seed=1, drive=1.35):
    b = np.zeros(int((LEAD + d) * SR))
    for x, g, at in L: i = int((LEAD + at) * SR); m = min(len(x), len(b) - i); b[i:i + m] += g * x[:m]
    b = np.tanh(drive * b / np.abs(b).max()); y = room(np.stack([b, b], 1), wet, 1.1, seed); return y / np.abs(y).max()
def air(seed, d=.17, lo=300, hi=2100):   # a sleeve that is pulled through the air; stops where the fist lands
    q = np.random.default_rng(seed); t = T(d); u = t / d; a = flt(q.standard_normal(len(t)), 'bp', [lo, hi * .55]); b = flt(q.standard_normal(len(t)), 'bp', [hi * .4, hi]); x = a * (1 - u) + b * u; return x / np.abs(x).max() * u ** 2.2 * np.minimum(1, (1 - u) / .06)
def punch(big=.6, seed=1, slap=1.):
    q = np.random.default_rng(seed); st = 1.5 - 4.5 * big + q.uniform(-.8, .8); S_ = ('punch_slap1', 'punch_slap2', 'punch_slap3')[seed % 3]
    return mixdown([(air(seed), .13, -.17), (hit_of('punch_box1', .45, st), .95, -.010), (flt(hit_of(S_, .25, st * .5 + q.uniform(-1, 1)), 'lp', 6500), .50 * slap, -.006), (flt(hit_of(('thump1', 'thump2')[seed % 2], .2, -1), 'bp', [90, 420]), .55, -.004), (boom(150 + 30 * q.random(), 62 - 12 * big, .34 + .30 * big, 11 - 5 * big), .62 + .30 * big, 0)], .9 + .5 * big, .06 + .05 * big, seed)
def block(seed=1, big=.6): q = np.random.default_rng(seed); return mixdown([(air(seed, .14), .12, -.14), (flt(hit_of(('fall1', 'fall2')[seed % 2], .3, 2), 'bp', [70, 2600]), .9, -.006), (flt(hit_of('punch_slap%d' % (1 + seed % 3), .2, -4), 'bp', [200, 3200]), .55, -.004), (boom(140, 75, .25, 15), .35 + .2 * big, 0)], .8, .07, seed)
def slam(seed=1): return mixdown([(flt(hit_of('punch_box1', .6, -7), 'lp', 3500), .8, -.01), (hit_of('fall1', .5, -5), .9, 0), (hit_of('fall2', .5, -3), .5, .055), (boom(150, 40, 1.0, 4.2, 20), 1.1, 0), (boom(90, 46, .6, 8), .45, .13)], 1.7, .16, seed, 1.7)
if __name__ == '__main__':
    import sys, soundfile as sf; o = np.zeros((int(9.5 * SR), 2))
    for i, x in enumerate([punch(.1, 1), punch(.4, 2), punch(.7, 3), punch(1, 4), block(1), block(2), slam(1)]): a = int((.4 + 1.2 * i) * SR); o[a:a + len(x)] += x[:len(o) - a]
    sf.write(sys.argv[1], o * .7, SR)
    for n, x in (('light', punch(.1, 1)), ('mid', punch(.6, 3)), ('big', punch(1, 4)), ('block', block(1)), ('slam', slam(1))):
        y = x.mean(1)[int((LEAD - .02) * SR):int((LEAD + .08) * SR)]; b = [np.sqrt((flt(y, 'bp', f) ** 2).mean()) for f in ((30, 80), (80, 160), (160, 320), (320, 640), (640, 1250), (1250, 2500), (2500, 5000), (5000, 10000))]; print(n.rjust(6), ' '.join(f'{20 * np.log10(v / max(b)):4.0f}' for v in b), 's', round(len(x) / SR, 2))
