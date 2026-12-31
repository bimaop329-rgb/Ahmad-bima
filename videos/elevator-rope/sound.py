# Sound of the whole Short: voice in front, one sound per event, quiet places behind. Run with the kit's python from this folder.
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
m = Mix(D); m.vo('audio/vo.wav')
m.fx(fade(murmur(CUT), .02, .12), 0, .10); m.fx(fade(whoosh(.8), .05, .25), 1.2, .10); m.fx(fade(whoosh(.7), .05, .25), 2.62, .10); m.fx(creak(.55), 3.5, .10)
m.fx(fade(whoosh(.3), .02, .1), CUT - .24, .12); m.fx(fade(wind(10.5 - CUT), .1, .1), CUT, .10); m.fx(bell(), CUT + .15, .05)
for i in range(4): m.fx(squeak(.2, 820 + 60 * (i % 2)), 6.25 + i * .46, .025)
m.fx(cluck(), 7.36, .10); m.fx(cluck(640), 7.55, .07)
for i in range(8): m.fx(pop(700 + i * 70), SNAP - .72 + i * .085, .07 + .008 * i)
m.fx(crack(), SNAP, .3); m.fx(fade(whoosh(HIT - SNAP), .1, .03), SNAP + .02, .2)
q = tt(.9); m.fx(np.sin(2 * np.pi * (62 - 20 * q) * q) * np.exp(-q * 6) + filt(n(.9), 1500)[:len(q)] * np.exp(-q * 9) * .7, HIT, .55)
for i, (a, f) in enumerate([(.03, 210), (.12, 330), (.26, 260), (.42, 380), (.55, 300)]): m.fx(wood(f), HIT + a, .22 - .035 * i)
for i in range(3): m.fx(cluck(800 + 90 * i, .12), HIT + .3 + i * .15, .06)

# ---- 10.5 s to the end
def thud(f=70, d=.6): q = tt(d); return np.sin(2 * np.pi * (f - f * .5 * q) * q) * np.exp(-q * 10) + filt(n(d), 700)[:len(q)] * np.exp(-q * 16) * .8
def clank(f=1100, d=.5): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, .6, 16), (1.52, .5, 20), (2.67, .3, 28), (.31, .9, 22)])
def boing(d=.6): q = tt(d); return np.sin(2 * np.pi * (150 * q + 5 * np.sin(2 * np.pi * 17 * q) * np.exp(-q * 6))) * np.exp(-q * 7)
def squeal(d): q = tt(d); return fade((np.sin(2 * np.pi * (2300 * q - 500 * q * q)) * .4 + filt(n(d), [1800, 4200], 'band')[:len(q)]) * (.7 + .3 * np.sin(2 * np.pi * 31 * q)), .03, .3)
def room(d, f=300): return fade(filt(n(d), f), .25, .25)
def pianos(ks, g=.3): L = max(len(piano(k, 1.6)) for k in ks); return sum(piano(k, 1.6)[:L] for k in ks) * g
from soundkit import piano
A = lambda t, x, g: m.fx(x, t, g)
A(10.5, room(4.3), .05); A(12.1, fade(whoosh(.3), .05, .04), .16); A(12.4, thud(62), .42); A(13.25, creak(.35, 260), .06)
A(14.75, room(3.7, 400), .04); A(17.86, pop(600), .16)
A(18.4, room(11.5, 400), .04); A(19.62, boing(.5), .16); A(19.66, fade(whoosh(.45), .05, .05), .10); A(20.12, clank(700), .22); A(20.5, clank(1500, .25), .07); A(20.72, clank(1650, .25), .07); A(22.05, creak(.5, 240), .07); A(22.5, thud(95, .3), .10)
A(24.35, creak(.5, 170), .10); A(25.0, wood(420, .2), .10); A(26.96, crack(), .34); A(27.86, boing(.7), .24); A(28.32, fade(whoosh(.5), .1, .05), .09); A(28.98, clank(640, .7), .27); A(28.98, thud(75), .3)
A(32.56, cluck(1900, .07), .06); A(32.7, cluck(2100, .06), .05)
A(33.5, fade(murmur(1.8), .15, .2), .05); A(34.95, cluck(), .09); A(35.25, fade(murmur(2.5), .2, .2), .09); A(36.2, fade(whoosh(.9), .1, .3), .07); A(37.0, bell(), .035)
A(37.75, room(10.4), .05); A(40.78, wood(230), .18); [A(41.2 + i * .075, wood(240 + 25 * (i % 4), .2), .11) for i in range(1, 10)]; A(41.95, fade(whoosh(.4), .05, .04), .10); A(42.36, thud(60), .32); A(42.38, pianos([41, 47, 53, 54, 60]), .2); A(42.5, creak(.6, 150), .13)
[A(t, pop(600 + 40 * i), g) for i, (t, g) in enumerate([(43.36, .2), (43.95, .2), (44.3, .07), (44.42, .09), (44.5, .1), (44.56, .11)])]; A(44.7, crack(), .26)
A(44.7, fade(whoosh(2.2), .2, .06), .13); [A(45.86 + i * .11, piano(k, 1), .05) for i, k in enumerate([76, 71, 67, 62, 58, 53, 49, 44])]; A(46.12, pop(1300), .09); q = tt(1.2); A(46.98, np.sin(2 * np.pi * (58 - 18 * q) * q) * np.exp(-q * 5) + filt(n(1.2), 1500)[:len(q)] * np.exp(-q * 8) * .7, .38); A(47.0, pianos([36, 37, 42, 48, 55, 61]), .22); [A(47.05 + a, wood(f), .15 - a * .15) for a, f in [(.06, 210), (.17, 330), (.32, 260), (.5, 380)]]
A(48.13, fade(murmur(4.9), .1, .5), .09); A(51.0, creak(.6, 200), .06); A(52.0, creak(.5, 180), .06)     # then it goes quiet
A(54.18, fade(whoosh(.25), .03, .02), .16); A(54.42, wood(180, .3), .3); A(54.42, crack(), .3); A(55.12, fade(whoosh(.38), .1, .03), .14); A(55.5, clank(600, .8), .42); A(55.5, thud(66), .34); A(57.13, thud(120, .2), .10)
def cheer(d): q = tt(d); return fade(filt(n(d), [500, 2600], 'band')[:len(q)] * (.7 + .3 * np.sin(q * 5)), .35, .9)
A(59.05, cheer(2.0), .10); A(59.05, fade(murmur(1.9), .1, .7), .14); [A(59.15 + t, filt(n(.03), [900, 4000], 'band') * np.hanning(len(n(.03))), .05) for t in np.sort(_r.random(70) * 1.5)]
A(60.15, fade(murmur(4.2), .3, .2), .06); A(61.6, bell(), .05); [A(62.2 + i * .5, squeak(.2, 820), .012) for i in range(4)]; A(64.1, bell(), .04)
hum = tt(4.4); A(64.4, fade(np.sin(2 * np.pi * 98 * hum) + .4 * np.sin(2 * np.pi * 196 * hum), .1, .2), .025); A(65.78, fade(whoosh(1.3), .1, .1), .13); A(67.05, clank(520, .4), .3); A(67.2, squeal(.8), .085); A(68.0, thud(70), .34); A(68.45, bell(), .03)
[A(68.95 + i / 2.05, thud(110, .16), .11) for i in range(5)]; [A(69.3 + i * .5, squeak(.18, 860), .012) for i in range(4)]; A(70.95, cluck(), .11); A(71.12, cluck(640), .08)
# quiet plucked music: only where the story is light, none before the rope is cut
def pluck(k, d=.7): q = tt(d); return filt(signal.sawtooth(2 * np.pi * hz(k) * q, .5) * np.exp(-q * 8) * np.minimum(1, q / .004), 1500)
def tune(a, b, chords, up=0, beat=.42, g=.075):
    i = 0
    while a + i * beat < b - .2:
        c = chords[(i // 4) % len(chords)]; k = [c[0] - 12, c[1], c[2], c[1]][i % 4]; m.music(pluck(k + up), a + i * beat, g * (1.25 if i % 4 == 0 else .8)); 
        if i % 8 == 6: m.music(pluck(c[2] + 5 + up), a + (i + .5) * beat, g * .6)
        i += 1
Am, Dm, E7, F, C, G = (57, 60, 64), (62, 65, 69), (52, 59, 62), (53, 60, 65), (60, 64, 67), (55, 59, 62)
tune(10.7, 17.7, [Am, Dm, Am, E7]); tune(18.4, 26.8, [C, F, G, C]); tune(29.9, 33.4, [Am, E7]); tune(33.6, 42.9, [Am, Dm, F, G]); tune(60.15, 65.7, [C, F, G, C], beat=.36); tune(68.95, 70.7, [C, G], beat=.36)
for k in (48, 55, 60, 64): m.music(piano(k, 2), 71.2, .05)
m.save('audio/mix.wav')
