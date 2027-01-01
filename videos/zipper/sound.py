# Sound of the Short: voice in front, a quiet ballroom behind, one sound for every clear action. Run with the kit's python from this folder.
import json, sys, numpy as np
sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, piano, Mix
from scipy import signal
D = float(sys.argv[1]) if len(sys.argv) > 1 else 11.1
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
def zipr(d, up=1): q = tt(d); r = np.cumsum(np.linspace(38, 95, len(q))[::up]) / SR; return fade(filt(n(d), [1200, 5200], 'band')[:len(q)] * (.25 + (r % 1 < .35)) * np.linspace(.6, 1, len(q)), .02, .03)
def pop(f=520, d=.22): q = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (.45 + 1.1 * np.minimum(1, q / .05))) / SR) * np.exp(-q * 24) + filt(n(d), 2600)[:len(q)] * np.exp(-q * 90) * .9
def ting(f=2300, d=.5): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, .7, 14), (1.48, .4, 20), (2.3, .2, 30)])
def gasp(d=.45): q = tt(d); return fade(filt(n(d), [600, 2400], 'band')[:len(q)], .3, .08)
m = Mix(D + .3); m.vo('audio/vo.wav'); A = lambda t, x, g: m.fx(x, t, g)
A(0, fade(murmur(4.2), .03, .15), .06); A(7.85, fade(murmur(3.2), .1, .2), .05)
# the zip opens by itself, the pants land, the room gasps
A(.34, zipr(.26), .2); [A(t, ting(f), .035) for t, f in ((.4, 2300), (.5, 2700), (1.0, 2100))]; A(.98, gasp(), .07); A(1.26, thud(80, .35), .22)
A(2.14, fade(whoosh(.3), .05, .05), .1); A(2.42, zipr(.3), .2); A(2.74, ting(1900, .25), .05); A(3.25, creak(.55, 180), .09); A(3.8, creak(.34, 260), .1)
# pop one: everything bursts
A(4.1, fade(whoosh(.3), .1, .02), .08); A(4.41, pop(420, .3), .5); A(4.41, thud(62), .3); [A(4.55 + i * .09, ting(1900 + 260 * ((i * 5) % 4), .35), .05) for i in range(6)]
# the workshop: one click for every piece, zip, name plate
A(5.05, fade(whoosh(.3), .05, .08), .1); [A(5.56 + i * .042, wood(900 + 60 * (i % 3), .07), .05 + .002 * i) for i in range(15)]; A(6.08, clank(900, .25), .09); A(6.22, zipr(.46), .2); A(6.98, clank(520, .6), .26); A(6.98, thud(70), .34)
A(7.5, fade(whoosh(.36), .05, .1), .1); A(8.36, wood(190, .2), .12); A(8.05, ting(1500, .5), .03)
# dinner: pop, pop, POP
A(9.1, pop(560), .42); A(9.28, ting(2600, .4), .07); A(9.48, clank(1500, .3), .07); A(9.8, pop(660), .45); A(10.0, wood(420, .15), .1)
A(10.5, pop(380, .3), .55); A(10.5, thud(58), .42); [A(10.56 + i * .035, ting(1700 + 220 * ((i * 7) % 6), .35), .045) for i in range(12)]; A(10.62, clank(1300, .4), .09); A(10.66, gasp(.35), .07); A(10.95, splat(.25), .08)
def pluck(k, d=.7): q = tt(d); return filt(signal.sawtooth(2 * np.pi * hz(k) * q, .5) * np.exp(-q * 8) * np.minimum(1, q / .004), 1500)
def tune(a, b, ch, beat=.36, g=.065):
    i = 0
    while a + i * beat < b - .15:
        c = ch[(i // 4) % len(ch)]; m.music(pluck([c[0] - 12, c[1], c[2], c[1]][i % 4]), a + i * beat, g * (1.25 if i % 4 == 0 else .8)); i += 1
C, F, G, Am = (60, 64, 67), (53, 60, 65), (55, 59, 62), (57, 60, 64)
tune(.05, 4.1, [C, Am, F, G], .32, .06); tune(5.25, 6.9, [Am, F], .3, .06); tune(7.75, 9.0, [C, G], .32, .06)     # it stops before every pop
m.save('audio/mix.wav')
