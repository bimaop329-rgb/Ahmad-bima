# Sound of the Short: voice in front, a quiet river behind, one sound for every clear action. Run with the kit's python from this folder.
import json, sys, numpy as np
sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, piano, Mix
from scipy import signal
D = float(sys.argv[1]) if len(sys.argv) > 1 else 50.1
n = lambda d: _r.standard_normal(int(d * SR))
def fade(x, a=.15, b=.15): q = np.arange(len(x)) / SR; return x * np.clip(q / a, 0, 1) * np.clip((len(x) / SR - q) / b, 0, 1)
def murmur(d):
    q = tt(d); o = np.zeros(len(q))
    for i in range(26):
        f = 105 + _r.random() * 150; syl = np.clip(np.sin(2 * np.pi * (2.2 + _r.random() * 2.4) * q + _r.random() * 6) + .2, 0, 1) * np.clip(np.sin(2 * np.pi * (.2 + _r.random() * .4) * q + _r.random() * 6) + .5, 0, 1)
        o += signal.sawtooth(2 * np.pi * f * q * (1 + .01 * np.sin(q * 3 + i))) * syl
    return filt(filt(o, [300, 1100], 'band'), 1400) / 9 + filt(n(d), [300, 900], 'band')[:len(q)] * .12
def creak(d=.5, f=230): q = tt(d); ph = np.cumsum(f * (1 + .25 * np.sin(q * 9)) / 14) / SR; g = (np.diff(np.floor(ph * 2), prepend=0) > 0).astype(float); return fade(signal.fftconvolve(g, np.exp(-tt(.03) * 140) * np.sin(2 * np.pi * 620 * tt(.03)))[:len(q)], .08, .2)
def thud(f=70, d=.6): q = tt(d); return np.sin(2 * np.pi * (f - f * .5 * q) * q) * np.exp(-q * 10) + filt(n(d), 700)[:len(q)] * np.exp(-q * 16) * .8
def clank(f=1100, d=.5): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, .6, 16), (1.52, .5, 20), (2.67, .3, 28), (.31, .9, 22)])
def wood(f, d=.3): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, 1, 18), (2.4, .5, 30), (4.1, .3, 45)]) + filt(n(d), 2500)[:len(q)] * np.exp(-q * 60) * .6
def splat(d=.45): q = tt(d); return filt(n(d), 1300)[:len(q)] * np.exp(-q * 13) * (1 + .6 * np.sin(2 * np.pi * (38 - 40 * q) * q)) + np.sin(2 * np.pi * (240 - 300 * q) * q) * np.exp(-q * 18) * .6
def slosh(d=.4): q = tt(d); return fade(filt(n(d), [350, 1500], 'band')[:len(q)] * (1 + .8 * np.sin(2 * np.pi * (9 + 12 * q) * q)), .08, .2)
def squawk(d=.2): q = tt(d); return fade(signal.sawtooth(2 * np.pi * np.cumsum(430 + 190 * np.sin(np.pi * q / d)) / SR) * (.6 + .4 * np.sin(2 * np.pi * 60 * q)), .02, .08) * .4
def gull(d=.5): q = tt(d); return fade(np.sin(2 * np.pi * np.cumsum(1500 - 700 * q / d + 200 * np.sin(2 * np.pi * 7 * q)) / SR), .06, .25)
m = Mix(D); m.vo('audio/vo.wav'); A = lambda t, x, g: m.fx(x, t, g)
A(0, fade(filt(n(min(D, 15.5)), 500), .05, .3), .045)
# hook and the first swing: steel groans with the bridge
A(0, fade(murmur(5.7), .03, .2), .10)
for t in (.3, .92, 1.55): A(t, creak(.55, 120), .09); A(t + .05, slosh(), .07)
A(2.1, fade(whoosh(.55), .05, .1), .13)
for i, t in enumerate((3.95, 4.5, 5.05, 5.55)): A(t, creak(.5, 105), .05 + .018 * i)
for i, t in enumerate((5.84, 6.16, 6.40, 6.64)): A(t, thud(62 if i % 2 else 74, .4), .24); A(t, fade(whoosh(.22), .03, .06), .07)
A(7.1, fade(murmur(2.4), .1, .3), .07)
for t, f in ((7.58, 880), (7.68, 980), (7.82, 760)): A(t, clank(f, .4), .10)
for i in range(4): A(8.45 + i * .34, wood(300 + 50 * (i % 2), .12), .05)
A(9.1, squawk(), .11); A(9.68, fade(whoosh(.25), .05, .05), .08)
A(11.25, fade(whoosh(.35), .05, .1), .09); A(11.5, fade(whoosh(.24), .1, .02), .08); A(11.74, thud(66), .36); A(11.74, wood(210), .2); A(12.5, gull(), .022); A(12.95, gull(.4), .016)
A(13.8, creak(.9, 110), .13); A(13.86, slosh(.45), .12); A(14.3, splat(), .34)
def pluck(k, d=.7): q = tt(d); return filt(signal.sawtooth(2 * np.pi * hz(k) * q, .5) * np.exp(-q * 8) * np.minimum(1, q / .004), 1500)
def tune(a, b, ch, beat=.36, g=.065):
    i = 0
    while a + i * beat < b - .15:
        c = ch[(i // 4) % len(ch)]; m.music(pluck([c[0] - 12, c[1], c[2], c[1]][i % 4]), a + i * beat, g * (1.25 if i % 4 == 0 else .8)); i += 1
C, F, G, Am = (60, 64, 67), (53, 60, 65), (55, 59, 62), (57, 60, 64)
tune(.1, 5.7, [Am, F, C, G]); tune(7.2, 9.6, [C, G]); tune(9.75, 13.7, [C, F, G])     # it stops when the bridge swings again
m.save(f'audio/mix{"" if D > 20 else "15"}.wav')
