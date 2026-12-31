import numpy as np, soundfile as sf
from scipy import signal
SR = 44100; D = 21.4; N = int(D * SR); rng = np.random.default_rng(4); t = np.arange(N) / SR; m = np.zeros(N); fx = np.zeros(N)
hz = lambda k: 440 * 2 ** ((k - 69) / 12)
def put(b, x, at, g): i = int(at * SR); n = min(len(x), N - i); b[i:i + n] += x[:n] * g
def filt(x, f, k='low'): return signal.sosfilt(signal.butter(2, f, k, fs=SR, output='sos'), x)
def piano(k, d=3.2): n = int(d * SR); q = np.arange(n) / SR; f = hz(k); x = sum(a * np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * q) * np.exp(-q * (1.0 + h * .75)) for h, a in [(1, 1), (2, .42), (3, .18), (4, .1), (5, .04)]); return filt(x * np.minimum(1, q / .006), 2600)
def pad(ks, d): n = int(d * SR); q = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * hz(k) * c * q + p) * a for k in ks for c, a, p in [(1, .5, 0), (1.003, .5, 1), (.997, .5, 2), (2.002, .12, 0)]); e = np.minimum(1, q / 1.4) * np.minimum(1, (d - q) / 1.6); return filt(x * e, 1500) / len(ks)
for a, d, k in [(0, 5.4, (45, 52, 57, 60)), (3.9, 5.4, (41, 48, 57, 60)), (8, 5.8, (48, 55, 60, 64)), (12.6, 5, (41, 53, 60, 64)), (16.2, 5.2, (45, 52, 59, 60))]: put(m, pad(k, d), a, .3)
for a, k, g in [(.3, 69, .5), (1.2, 72, .4), (2.8, 76, .45), (4.1, 72, .5), (5.2, 69, .4), (6.6, 65, .45), (8.3, 67, .5), (9.0, 72, .5), (9.7, 76, .5), (10.4, 79, .55), (11.2, 84, .5), (13.2, 77, .5), (14.2, 76, .4), (15.4, 72, .45), (16.6, 57, .9), (16.6, 45, .8), (17.8, 71, .5), (18.8, 72, .5), (19.8, 64, .45)]: put(m, piano(k), a, g * .34)
w = filt(rng.standard_normal(N), 420) * (.6 + .4 * np.sin(2 * np.pi * .13 * t)); fx += w * np.interp(t, [0, 1, 11.8, 12.6, 14, 21], [0, .5, .5, .1, .3, .3])
for a in np.arange(.4, 7.8, .74): q = np.arange(int(.26 * SR)) / SR; put(fx, np.sin(2 * np.pi * 4300 * q) * (np.sin(2 * np.pi * 26 * q) > .2) * np.hanning(len(q)), a, .012)
q = np.arange(int(4.9 * SR)) / SR; h = sum(np.sin(2 * np.pi * f * q + 2 * np.sin(2 * np.pi * r * q)) for f, r in [(220, .3), (330.5, .5), (441, .7), (662, .9)]) / 4; put(fx, h * np.interp(q, [0, 1.6, 4.2, 4.9], [0, .5, 1, 0]), 8.0, .17)
x = filt(rng.standard_normal(int(1.6 * SR)), [500, 5000], 'band') * np.linspace(0, 1, int(1.6 * SR)) ** 3; put(fx, x, 11.6, .55); put(fx, x[::-1] ** 1, 13.15, .14)
for a in np.arange(11.45, 12.9, .49): y = filt(rng.standard_normal(int(.14 * SR)), 1200); put(fx, y * np.hanning(len(y)), a, .5)
q = np.arange(int(3 * SR)) / SR; put(fx, np.sin(2 * np.pi * (46 - 6 * q) * q) * np.exp(-q * 1.5), 16.6, .55)
ir = rng.standard_normal(int(2.4 * SR)) * np.exp(-np.arange(int(2.4 * SR)) / SR * 2.6); ir /= np.sqrt((ir ** 2).sum()); rev = lambda x: signal.fftconvolve(x, ir)[:N]
v, sr = sf.read('audio/vo.wav'); v = signal.resample_poly(v, SR, sr); vo = np.zeros(N); put(vo, v, .6, 1.0)
env = filt(np.abs(vo), 5); duck = 1 - .42 * np.clip(env / .06, 0, 1)
out = np.stack([vo * .95 + rev(vo) * .07 + (m + rev(m) * .8) * duck * s1 + (fx + rev(fx) * .35) * (1 - (1 - duck) * .6) for s1 in (.92, .86)], 1)
out *= np.minimum(1, (D - t) / 1.0)[:, None]; sf.write('audio/mix.wav', out / np.abs(out).max() * .8, SR)
