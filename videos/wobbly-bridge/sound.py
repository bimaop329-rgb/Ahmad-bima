# Sound of the Short: voice in front, a quiet river behind, one sound for every clear action. Run with the kit's python from this folder.
import json, sys, numpy as np
sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, piano, Mix
from scipy import signal
D = float(sys.argv[1]) if len(sys.argv) > 1 else 56.85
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
def laugh(f, a, b, hp=90):        # real people (CC0 recordings, see README): one piece of a recording, all at one loudness
    import subprocess; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'audio/laughs/{f}.mp3', '-af', f'highpass=f={hp},equalizer=f=220:t=q:w=.8:g=3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)[int(a * SR):int(b * SR)]
    return fade(x / np.sqrt(np.mean(x ** 2)) * .1, .04, .35)
def spring(d=.9): q = tt(d); return np.sin(2 * np.pi * np.cumsum(190 + 70 * np.sin(2 * np.pi * 13 * q) * np.exp(-q * 4)) / SR) * np.exp(-q * 5)
def ding(f=1560, d=1.1): q = tt(d); return sum(a * np.sin(2 * np.pi * f * h * q) * np.exp(-q * z) for h, a, z in [(1, .8, 5), (2.01, .25, 9), (3.02, .1, 14)])
def steps(t0, t1, g, r=8.5):
    t = t0
    while t < t1: A(t, wood(210 + 90 * _r.random(), .09), g * (.6 + .6 * _r.random())); t += (.7 + .6 * _r.random()) / r
LG = .4
# times below are picture times; I() gives the moment in the new recording (see warp.py)
WT = np.array(json.load(open('film2/warp.json'))); I = lambda t: float(np.interp(t, WT, np.arange(len(WT)) / 50)); L = lambda a, d: I(a + d) - I(a)
m = Mix(D); m.vo('audio/vo.wav'); A = lambda t, x, g: m.fx(x, I(t), g); W = lambda t, d=.32, g=.09: A(t, fade(whoosh(d), .05, .08), g)
A(0, fade(filt(n(I(48.3)), 500), .05, .5), .04); A(50.4, fade(filt(n(2.5), 500), .4, .3), .03)          # the river, silent at "Nothing"
# the swing in the first line, then the whole bridge
A(0, fade(murmur(L(0, 5.8)), .03, .2), .10)
for t in (.3, .92, 1.55): A(t, creak(.55, 120), .09); A(t + .05, slosh(), .07)
W(2.1, .55, .12)
for i, t in enumerate((3.95, 4.5, 5.05, 5.55)): A(t, creak(.5, 105), .05 + .018 * i)
# left ... right ... left ... right: a slow groan, then everybody lands on the rail
for i, t in enumerate((5.9, 6.85, 7.77, 8.73)): A(t, creak(.42, 95), .09); W(t, .34, .06); A(t + .3, thud(62 if i % 2 else 74, .45), .26); A(t + .33, wood(180, .2), .1); A(t + .2, slosh(.35), .06)
A(9.7, fade(murmur(L(9.7, 2.4)), .1, .3), .06); W(9.5)
for t, f in ((10.18, 880), (10.28, 980), (10.42, 760)): A(t, clank(f, .4), .10)
steps(11.0, 12.1, .07, 5); A(11.75, squawk(), .11)
W(12.2); A(12.6, ding(980, .5), .05); W(13.8)
steps(14.1, 16.2, .035, 5)
for i in range(4): A(14.95 + i * .28, ding(1250 + 90 * i, .25), .035)
# it swings again, soup in the face
A(16.32, creak(.9, 100), .15); A(16.55, slosh(.4), .12); A(16.85, splat(.5), .4); A(16.95, gull(.35), .014)
W(17.3); steps(17.5, 18.7, .09, 16); A(17.5, fade(murmur(L(17.5, 1.2)), .05, .2), .1); A(18.5, fade(whoosh(.26), .1, .02), .16); A(18.78, thud(48, .9), .55); A(18.78, clank(300, .9), .3); A(19.3, clank(620, .5), .24); A(19.3, thud(90, .3), .2)
W(19.78)
ld = L(19.95, 2.45); A(19.95, laugh('group', .3, .3 + ld), LG); A(20.35, laugh('man', .3, 2.45), LG * .55); A(21.15, laugh('woman', .05, 1.9), LG * .45)     # the whole crowd, one man and one woman nearer
A(21.52, fade(whoosh(.2), .05, .03), .1); A(21.68, wood(150, .25), .16)
# he checks everything
W(22.56); A(22.95, clank(820, .5), .13); A(23.2, clank(900, .5), .1); W(23.38); A(23.62, creak(.6, 170), .1); A(23.9, creak(.4, 210), .07); W(24.5)
for i, t in enumerate((24.82, 25.05, 25.3)): A(t, ding(1320 + 160 * i, .35), .07)
A(25.5, spring(.5), .05); W(26.0); A(26.0, fade(murmur(L(26.0, 7.1)), .5, .3), .06); steps(26.3, 33.0, .055, 12); W(27.75, .3, .06)
for t, g in ((31.6, .05), (32.25, .08), (32.9, .08)): A(t, creak(.5, 105), g)
A(33.48, ding(1760, .9), .1)
# the answer: a tip, one big step, and everybody pushes
A(34.5, creak(1.1, 80), .17); A(36.84, thud(70, .5), .36); A(36.84, wood(170, .3), .2); A(36.9, wood(230, .2), .1); W(38.05, .35, .1)
for i, t in enumerate((38.3, 38.85, 39.4, 39.9)): A(t, creak(.5, 95), .08 + .03 * i); A(t, thud(60, .4), .14 + .05 * i)
W(40.0)
for i, t in enumerate((40.45, 40.92, 41.4, 41.88, 42.35, 42.8, 43.28, 43.75)): A(t, slosh(.38), .05 + .016 * i)
A(42.85, splat(.25), .09); A(43.5, splat(.3), .11); W(44.0)
# the shock absorbers put themselves together
for i in range(7): A(44.45 + i * .115, clank(420 + 70 * (i % 3), .3), .10); A(44.4 + i * .115, wood(300, .08), .08)
for i in range(7): A(45.1 + i * .045, clank(560, .15), .05)
A(45.42, thud(55, .7), .42); A(45.45, spring(), .15); W(46.1)
A(46.2, fade(murmur(L(46.2, 2.1)), .3, .1), .11); steps(46.4, 48.3, .08, 18); W(47.85, .3, .07)
# 48.3 to 50.4: no sound at all but his voice
A(50.45, fade(murmur(L(50.45, 2.5)), .3, .3), .08); A(50.5, ding(1560, 1.2), .05); A(51.2, squawk(), .08); steps(50.6, 52.6, .04, 6)
def pluck(k, d=.7): q = tt(d); return filt(signal.sawtooth(2 * np.pi * hz(k) * q, .5) * np.exp(-q * 8) * np.minimum(1, q / .004), 1500)
def tune(a, b, ch, beat=.36, g=.065):
    i = 0; a, b = I(a), I(b)
    while a + i * beat < b - .15:
        c = ch[(i // 4) % len(ch)]; m.music(pluck([c[0] - 12, c[1], c[2], c[1]][i % 4]), a + i * beat, g * (1.25 if i % 4 == 0 else .8)); i += 1
C, F, G, Am = (60, 64, 67), (53, 60, 65), (55, 59, 62), (57, 60, 64)
tune(.1, 5.7, [Am, F, C, G]); tune(9.8, 12.2, [C, G]); tune(12.35, 16.2, [C, F, G])     # it stops when the bridge swings again
tune(19.95, 22.5, [C, F], .32); tune(22.7, 25.4, [Am, F, Am], .36); tune(26.15, 33.0, [Am, F, C, G], .36, .055); tune(40.3, 43.9, [Am, F], .36, .05); tune(46.2, 47.9, [F, G], .3); tune(50.45, 52.9, [C, F, C], .32, .075)
m.save('audio/mix.wav')
