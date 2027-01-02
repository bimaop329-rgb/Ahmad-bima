"""Instruments and effects made in code, so nothing needs a music licence.
m = Mix(seconds); m.vo('audio/vo.wav'); m.music(piano(69), at, gain); m.fx(boom(), at, gain); m.save('audio/mix.wav')"""
import numpy as np, soundfile as sf
from scipy import signal
SR = 44100; _r = np.random.default_rng(4); hz = lambda k: 440 * 2 ** ((k - 69) / 12); tt = lambda d: np.arange(int(d * SR)) / SR
def filt(x, f, k='low'): return signal.sosfilt(signal.butter(2, f, k, fs=SR, output='sos'), x)
def piano(k, d=3.2): q = tt(d); x = sum(a * np.sin(2 * np.pi * hz(k) * h * (1 + .0004 * h * h) * q) * np.exp(-q * (1 + h * .75)) for h, a in [(1, 1), (2, .42), (3, .18), (4, .1), (5, .04)]); return filt(x * np.minimum(1, q / .006), 2600)
def pad(notes, d): q = tt(d); x = sum(np.sin(2 * np.pi * hz(k) * c * q + p) * a for k in notes for c, a, p in [(1, .5, 0), (1.003, .5, 1), (.997, .5, 2), (2.002, .12, 0)]); return filt(x * np.minimum(1, q / 1.4) * np.minimum(1, (d - q) / 1.6), 1500) / len(notes)
def wind(d): q = tt(d); return filt(_r.standard_normal(len(q)), 420) * (.6 + .4 * np.sin(2 * np.pi * .13 * q)) * np.minimum(1, q) * np.minimum(1, d - q)
def step(): y = filt(_r.standard_normal(int(.14 * SR)), 1200); return y * np.hanning(len(y))
def whoosh(d=1.6): n = int(d * SR); return filt(_r.standard_normal(n), [500, 5000], 'band') * np.linspace(0, 1, n) ** 3
def boom(d=3): q = tt(d); return np.sin(2 * np.pi * (46 - 6 * q) * q) * np.exp(-q * 1.5)
def shimmer(d): q = tt(d); return sum(np.sin(2 * np.pi * f * q + 2 * np.sin(2 * np.pi * r * q)) for f, r in [(220, .3), (330.5, .5), (441, .7), (662, .9)]) / 4 * np.interp(q, [0, d * .33, d * .85, d], [0, .5, 1, 0])
class Mix:
    def __init__(s, d): s.D = d; s.N = int(d * SR); s.v, s.m, s.f = np.zeros(s.N), np.zeros(s.N), np.zeros(s.N)
    def _p(s, b, x, at, g): i = int(at * SR); n = min(len(x), s.N - i); b[i:i + n] += x[:n] * g
    def vo(s, path): x, r = sf.read(path); s._p(s.v, signal.resample_poly(x, SR, r), 0, 1)
    def music(s, x, at, g=.17): s._p(s.m, x, at, g)
    def fx(s, x, at, g=.4): s._p(s.f, x, at, g)
    def save(s, path, room=.07):                     # room = echo on the voice; 0 for a clear narrator (the owner, 2 Jan 2027)
        q = tt(2.4); ir = _r.standard_normal(len(q)) * np.exp(-q * 2.6); ir /= np.sqrt((ir ** 2).sum()); rev = lambda x: signal.fftconvolve(x, ir)[:s.N]
        duck = 1 - .42 * np.clip(filt(np.abs(s.v), 5) / .06, 0, 1); t = np.arange(s.N) / SR   # music steps back under speech
        o = np.stack([s.v * .95 + rev(s.v) * room + (s.m + rev(s.m) * .8) * duck * g + (s.f + rev(s.f) * .35) * (1 - (1 - duck) * .6) for g in (.92, .86)], 1)
        o *= np.clip(s.D - t, 0, 1)[:, None]; sf.write(path, o / np.abs(o).max() * .8, SR)
