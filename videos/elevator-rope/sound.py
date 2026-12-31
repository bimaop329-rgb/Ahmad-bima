# Sound of the first 10 seconds: voice in front, one sound per event, quiet places behind. Run with the kit's python from this folder.
import json, os, sys, numpy as np, soundfile as sf
sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, Mix
from scipy import signal
Q = json.load(open('film/cues.json')); D, CUT, SNAP, HIT = Q['dur'], Q['cut'], Q['snap'], Q['crash']
n = lambda d: _r.standard_normal(int(d * SR))
def fade(x, a=.15, b=.15): q = np.arange(len(x)) / SR; return x * np.clip(q / a, 0, 1) * np.clip((len(x) / SR - q) / b, 0, 1)
def murmur(d):  # many quiet voices
    q = tt(d); o = np.zeros(len(q))
    for i in range(26):
        f = 105 + _r.random() * 150; syl = np.clip(np.sin(2 * np.pi * (2.2 + _r.random() * 2.4) * q + _r.random() * 6) + .2, 0, 1) * np.clip(np.sin(2 * np.pi * (.2 + _r.random() * .4) * q + _r.random() * 6) + .5, 0, 1)
        o += signal.sawtooth(2 * np.pi * f * q * (1 + .01 * np.sin(q * 3 + i))) * syl
    return filt(filt(o, [300, 1100], 'band'), 1400) / 9 + filt(n(d), [300, 900], 'band')[:len(q)] * .12
def creak(d=.5, f=230): q = tt(d); ph = np.cumsum(f * (1 + .25 * np.sin(q * 9)) / 14) / SR; g = (np.diff(np.floor(ph * 2), prepend=0) > 0).astype(float); return fade(signal.fftconvolve(g, np.exp(-tt(.03) * 140) * np.sin(2 * np.pi * 620 * tt(.03)))[:len(q)], .08, .2)
def squeak(d=.22, f=900): q = tt(d); return fade(np.sin(2 * np.pi * np.cumsum(f * (1 + .22 * np.sin(np.pi * q / d))) / SR), .04, .12) * .5
def pop(f=900): q = tt(.09); return filt(n(.09), [500, 5000], 'band')[:len(q)] * np.exp(-q * 70) + .5 * np.sin(2 * np.pi * f * q) * np.exp(-q * 60)
def crack(): q = tt(.5); return filt(n(.5), 6500)[:len(q)] * np.exp(-q * 38) * 1.2 + np.sin(2 * np.pi * 190 * np.exp(-q * 5) * q) * np.exp(-q * 14)
def wood(f, d=.3): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, 1, 18), (2.4, .5, 30), (4.1, .3, 45)]) + filt(n(d), 2500)[:len(q)] * np.exp(-q * 60) * .6
def cluck(f=720, d=.13): q = tt(d); return fade(signal.sawtooth(2 * np.pi * np.cumsum(f * (1 + .5 * np.sin(np.pi * q / d))) / SR), .015, .07) * .4
def bell(): q = tt(2.2); return sum(a * np.sin(2 * np.pi * 880 * k * q) * np.exp(-q * z) for k, a, z in [(1, 1, 2.4), (2.01, .5, 4), (2.76, .35, 6), (5.4, .12, 9)]) / 2
vo, r = sf.read('audio/vo.wav'); sf.write('audio/vo10.wav', vo[:int(10.45 * r)], r)
m = Mix(D); m.vo('audio/vo10.wav')
m.fx(fade(murmur(CUT), .02, .12), 0, .10); m.fx(fade(whoosh(.8), .05, .25), 1.2, .10); m.fx(fade(whoosh(.7), .05, .25), 2.62, .10); m.fx(creak(.55), 3.5, .10)
m.fx(fade(whoosh(.3), .02, .1), CUT - .24, .12); m.fx(fade(wind(D - CUT + .01), .1, .1), CUT, .10); m.fx(bell(), CUT + .15, .05)
for i in range(4): m.fx(squeak(.2, 820 + 60 * (i % 2)), 6.25 + i * .46, .025)
m.fx(cluck(), 7.36, .10); m.fx(cluck(640), 7.55, .07)
for i in range(8): m.fx(pop(700 + i * 70), SNAP - .72 + i * .085, .07 + .008 * i)
m.fx(crack(), SNAP, .5); m.fx(fade(whoosh(HIT - SNAP), .1, .03), SNAP + .02, .2)
q = tt(.9); m.fx(np.sin(2 * np.pi * (62 - 20 * q) * q) * np.exp(-q * 6) + filt(n(.9), 1500)[:len(q)] * np.exp(-q * 9) * .7, HIT, .55)
for i, (a, f) in enumerate([(.03, 210), (.12, 330), (.26, 260), (.42, 380), (.55, 300)]): m.fx(wood(f), HIT + a, .22 - .035 * i)
for i in range(3): m.fx(cluck(800 + 90 * i, .12), HIT + .3 + i * .15, .06)
m.save('audio/mix10.wav')
