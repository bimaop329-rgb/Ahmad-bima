# Sound of the first twenty seconds of the second story: voice in front, a twangy guitar far behind, one real sound for every clear action. Run from videos/one-bullet with the kit's python
import sys, json, subprocess, numpy as np; sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, boom, Mix
from scipy import signal
W = json.load(open('film/words.json')); W_END = W[-1]['e'] + 1.0
D = float(sys.argv[1]) if len(sys.argv) > 1 else W_END; n = lambda d: _r.standard_normal(int(d * SR))
def real(f, a=0, b=None): x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'../../studio/sounds/real/{f}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float); x = x[int(a * SR):int(b * SR) if b else None]; return x / (np.abs(x).max() + 1e-9)
def fade(x, a=.02, b=.1): q = np.arange(len(x)) / SR; return x * np.clip(q / a, 0, 1) * np.clip((len(x) / SR - q) / b, 0, 1)
def pluck(k, d=2.6, bright=.55):        # a plucked steel string
    N = int(d * SR); p = int(SR / hz(k)); b = filt(_r.uniform(-1, 1, p), 2500 + 6000 * bright); y = np.zeros(N); y[:p] = b; y = signal.lfilter([1], np.r_[1, np.zeros(p - 1), -.498, -.498], y); q = tt(d)[:N]; y *= np.exp(-q * .7); return fade(y / np.abs(y).max() * (1 + .25 * np.sin(2 * np.pi * 5.2 * q)), .001, .3)
def click(f=2600, d=.06): q = tt(d); return (np.sin(2 * np.pi * f * q) * .5 + np.sin(2 * np.pi * f * 1.7 * q) * .4 + n(d)[:len(q)] * .5) * np.exp(-q * 110)
def ting(f=2900, d=1.1): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, 1, 5), (2.32, .5, 8), (4.2, .25, 14)])
def drip(f=900, d=.16): q = tt(d); return fade(np.sin(2 * np.pi * (f * q + 2600 * q * q)) * np.exp(-q * 26), .002, .03)
key = lambda s: ''.join(c for c in s.lower() if c.isalpha() or c == "'")
def w(x, k=0): return [a['s'] for a in W if key(a['w']) == x][k]
B0 = .07; T1 = w('with') - .55; T2 = w('and') - .08; T3 = w('you') - .1; T4 = w('against') - .06; T5 = w('and', 1) - .05; T6 = w('so') - .08; T7 = w('he', 2) - .08; T8 = w('lollipop') + .70; T9 = w('your') - .05; PING = w('hat') + .28
def bang():                                # powder, crack, and the echo between the houses
    q = tt(2.2); x = n(2.2)[:len(q)]; y = filt(x, 5200) * np.exp(-q * 38) * 1.0 + filt(x, 900) * np.exp(-q * 11) * 1.5 + np.sin(2 * np.pi * (62 * q + 30 * np.exp(-q * 30) / 30)) * np.exp(-q * 8) * .9; z = y.copy()
    for d, g in ((.19, .30), (.37, .20), (.62, .13), (.95, .07)): k = int(d * SR); z[k:] += filt(y, 1300)[:-k] * g
    return np.tanh(z * 1.6) / 1.2
def buzz(d, f0, f1):                       # a bullet passing: thin tearing air that falls in pitch
    q = tt(d); f = f0 + (f1 - f0) * (1 / (1 + np.exp(-(q / d - .5) * 14))); ph = 2 * np.pi * np.cumsum(f) / SR; e = np.exp(-((q / d - .5) / .2) ** 2); return (np.sin(ph) * .35 + filt(n(d)[:len(q)], [1800, 7000], 'band') * 1.2) * e
def ping(d=1.6): q = tt(d); g = 1 - .22 * (q / d); return (sum(a * np.sin(2 * np.pi * f * q * g) * np.exp(-q * z) for f, a, z in ((1870, 1, 3.4), (2790, .6, 5), (4120, .4, 8), (5900, .2, 12))) + filt(n(d)[:len(q)], 3000) * np.exp(-q * 60) * 1.2)
def creak(d=1.15):                         # old wood: small sticks and slips that get slower, through the body of a beam
    N = int(d * SR); y = np.zeros(N); t = 0
    while t < d: i = int(t * SR); u = t / d; y[i:i + 60] += (_r.uniform(.6, 1.) * np.hanning(60))[:max(0, N - i)]; t += 1 / (46 + 70 * np.sin(np.pi * u) ** 1.5 + _r.uniform(-5, 5))
    o = sum(signal.sosfilt(signal.butter(2, [f * .93, f * 1.07], 'band', fs=SR, output='sos'), y) * g for f, g in ((310, 1), (620, .9), (1040, .8), (1630, .5), (2450, .25))); o /= np.abs(o).max(); return fade(o * (.35 + .65 * np.sin(np.pi * np.arange(N) / N) ** .7), .03, .15)
m = Mix(D); m.vo('audio/vo.wav'); A = lambda t, x, g: m.fx(x, t, g)
A(0, fade(wind(D - .1), .05, .8), .13); A(B0 - .02, bang(), .62); A(.14, fade(real('gasp_m'), .01, .1), .16)
# with the bullet: a tearing hum, then past the hat
q = tt(T2 - T1 + .1); A(T1, fade(filt(n(len(q) / SR)[:len(q)], [500, 2600], 'band') * (.5 + .5 * np.sin(2 * np.pi * 23 * q)) * (.4 + .6 * q / q[-1]), .15, .05), .20); A(T2 - .10, buzz(.42, 3300, 1500), .34); A(T2 + .05, fade(whoosh(.3), .02, .1), .26); A(T2 + .49, real('wood1', 0, .3), .14)
for i, (t, k) in enumerate(((B0 + 1.0, 40), (T2, 52), (w('missed') + .1, 40), (w('missed') + .28, 47))): m.music(pluck(k), t, .17)
# the four, one heavy stamp each
for i in range(4): A(T3 + .10 + i * .33, real('thud1'), .20); A(T3 + .12 + i * .33, click(2100, .1), .05); m.music(pluck((40, 43, 45, 46)[i]), T3 + .10 + i * .33, .22)
m.music(pluck(64, 1.4), w('little') + .02, .16); m.music(pluck(67, 1.4), w('boy') + .05, .13)
# down the street and PING, far away
q = tt(PING - T5); A(T5, fade(filt(n(len(q) / SR)[:len(q)], [700, 3200], 'band') * (.5 + .5 * np.sin(2 * np.pi * 21 * q)) * np.linspace(1, .35, len(q)), .12, .08), .17); A(PING, ping(), .17); A(PING + .02, fade(real('wood1', 0, .5), .005, .2), .12)
# the cylinder, empty, and the moth
st = w('empty') - .06
for i in range(1, 15): u = 1 - (1 - i / 14) ** (1 / 3); A(T6 + .08 + (st - T6 - .1) * u, click(2300 + 60 * (i % 2)), .16)
A(st, click(1500, .09), .34); A(st, filt(n(.08), 500), .5); q = tt(.62); A(st + .16, fade(filt(n(.62)[:len(q)], [500, 2600], 'band') * np.clip(np.sin(2 * np.pi * 17 * q), 0, 1) ** 2, .05, .3), .17); m.music(pluck(39, 1.6), st + .05, .2)
# pocket, lollipop
A(w('pocket') - .2, fade(real('rustle', .5, 1.5), .03, .3), .24); L = w('lollipop'); A(L - .05, fade(whoosh(.22), .03, .08), .14); A(L + .06, ting(2637, 1.2), .07); A(L + .14, ting(3520, 1.2), .05)
for i, k in enumerate((64, 68, 71)): m.music(pluck(k, 1.5), L + .06 + i * .07, .12)
# creeeak, and nobody breathes
A(T8 + .08, creak(.85), .40); A(T8 + .5, boom(1.0), .08); m.music(pluck(41, 2.2), T8 + .30, .16); k = w('knees'); A(k + .02, creak(.3), .10)
bb = w('boss') + .3; A(bb + .12, fade(real('chuckle', 0, 1.0), .05, .3), .14); m.music(pluck(40, 1.6), bb + .05, .18); m.music(pluck(46, 1.6), bb + .25, .12)

# ================================================================ second half: the times are the same as in scene.js
walk, nose, why, fall = w('walks') - .40, w('nose'), w('why') - .28, w('falls') - .30
CRK, POP, LAND, LOCK = w('back', 1) + .42, w('tower') + .30, w('falls') + .62, w('locks') + .05; PASS, KEY = LOCK + .55, w('throws') + .22; WH = [w('outlaws', 1) + .62, w('three') + .48, w('two') + .42]; OOPS = w('oops'); SPL = OOPS - .80; jail = w('runs') - .22
def band(d, a, b): return filt(n(d)[:int(d * SR)], [a, b], 'band')
def rumble(d, rate=3.4):                    # a house full of wood and water that rolls: deep, with a knock every turn of a plank
    q = tt(d); y = filt(n(d)[:len(q)], 130) * 5 + band(d, 130, 620)[:len(q)] * .8 * (.55 + .45 * np.sin(2 * np.pi * rate * q)) ; x = np.zeros(len(q)); t = 0.
    while t < d: i = int(t * SR); u = tt(.16); e = (np.sin(2 * np.pi * (74 + 20 * _r.random()) * u) + filt(n(.16)[:len(u)], 900) * 1.1) * np.exp(-u * 26); x[i:i + len(e)] += e[:len(x) - i] * _r.uniform(.5, 1); t += 1 / (rate * 2.6) * _r.uniform(.8, 1.2)
    return np.tanh((y + x * .9) * .8)
def wham(k=1.):                             # fist of wood: deep hit, boards, and air
    q = tt(1.1); return np.tanh((np.sin(2 * np.pi * (52 * q + 46 * (1 - np.exp(-q * 22)) / 22)) * np.exp(-q * 6.5) * 1.5 + filt(n(1.1)[:len(q)], 2600) * np.exp(-q * 24) * 1.4 + band(1.1, 250, 1100)[:len(q)] * np.exp(-q * 11) * .9) * 1.3 * k)
def spin(d, f): q = tt(d); return band(d, 900, 5200)[:len(q)] * (.5 + .5 * np.sin(2 * np.pi * f * q)) * np.sin(np.pi * q / d)
def lick(): q = tt(.13); return band(.13, 700, 3200)[:len(q)] * np.sin(np.pi * q / .13) ** 2
# he walks up, nice and slow
for i in range(6):
    t = walk + (i + .9) * np.pi / 4.4
    if t < w('puts') + .1: A(t, real('thud1'), .30); A(t + .02, ting(3100, .25), .035); m.music(pluck((40, 40, 41, 40, 43, 40)[i], 1.4), t, .17)
A(w('puts'), fade(whoosh(.24), .03, .08), .14); A(nose + .02, real('thud1'), .16); A(w('any') - .22, click(1700, .07), .34); A(w('any') - .14, click(2500, .05), .26); m.music(pluck(39, 2.2), w('any') - .1, .2)
m.music(pluck(52, 1.6), w('yeah'), .13); m.music(pluck(51, 2.0), w('back') + .25, .15)
# step, back, CRACK
for k, t in enumerate((w('step', 1), w('back', 1))):
    for i in range(4): A(t + .20 + i * .017, real('thud1'), .17)
    m.music(pluck(40 + k * 3), t + .2, .2)
q = tt(.5); A(CRK, np.tanh(filt(n(.5)[:len(q)], [500, 6500], 'band') * np.exp(-q * 30) * 2.2), .50); A(CRK, real('wood1'), .5); A(CRK + .05, real('wood2'), .32); A(CRK + .18, creak(min(1.0, why - CRK - .1)), .34); A(CRK, boom(1.0), .15)
# the lollipop
t = why + .3
while t < w('lollipop', 1) + .4: A(t, lick(), .07); t += .604
for i, k in enumerate((64, 62, 59, 57)): m.music(pluck(k, 1.3), why + .2 + i * .6, .10)
# time stands still, then one rusty bolt
p0 = w('aimed') - .55; A(p0 - .05, fade(whoosh(.5), .2, .2), .22); A(p0, fade(boom(1.6), .01, .6), .14); A(w('aimed', 1) - .44, buzz(.34, 1500, 3200), .24); H = w('bolt') + .10; A(H, ping(), .30); A(H, real('wood1'), .2)
t = w('that', 1)
while t < POP - .05: A(t, click(1300 + 500 * _r.random(), .06), .13); A(t, fade(creak(.16), .01, .05), .07); t += .15
A(POP, ting(1900, .5), .16); A(POP, real('wood2'), .3); A(POP + .05, creak(.5), .36)
# it falls, it rolls
A(fall, creak(LAND - fall), .42); A(LAND - .45, fade(whoosh(.5), .3, .05), .38); A(LAND, wham(1.3), .58); A(LAND, real('splash2'), .42); A(LAND + .02, real('wood1'), .45); A(LAND + .12, real('wood2'), .35); A(w('falls') + .05, real('gasp_m'), .22)
d = PASS - LAND - .25; g = np.interp(tt(d) / d, [0, .06, .35, .8, 1], [.3, .8, 1., .7, .35]); r_ = rumble(d); A(LAND + .1, fade(r_ * g[:len(r_)], .15, .35), .30)
t = w('comes') - .3; i = 0
while t < jail + .9: (abs(t - np.array(WH)).min() > .12) and A(t, real('thud1'), .07 + .03 * (i % 2)); t += .085 if t < WH[1] else .12; i += 1
for i, h in enumerate(WH): A(h - .16, fade(whoosh(.2), .1, .02), .20); A(h, wham(), .54); A(h, real('wood1' if i % 2 else 'wood2'), .30); A(h + .10, spin(.75, 9), .15); m.music(pluck((40, 41, 43)[i], 1.0), h, .24)
# the jail: steps on wood, door, lock, the tank goes past, the key
for i in range(5): A(jail + .55 + i * .10, real('wood2', 0, .15), .12)
A(LOCK, real('punchdoor'), .55); A(LOCK + .18, click(1100, .09), .40); A(LOCK + .30, click(1900, .07), .32); A(PASS - .55, fade(rumble(1.3, 5) * np.hanning(int(1.3 * SR))[:int(1.3 * SR)], .1, .2), .28); A(PASS + .95, real('wood1'), .12); A(PASS + .95, boom(1.2), .10)
A(KEY, spin(.62, 15), .12); A(KEY + .62, ting(3300, .7), .15); A(KEY + .80, ting(3900, .5), .09); A(KEY + .93, ting(3600, .4), .05); A(w('ha') - .05, fade(real('chuckle', 0, .8), .03, .2), .10)
# he looks up
m.music(pluck(52, 1.5), w('looks') + .1, .13); m.music(pluck(56, 1.5), w('looks') + .35, .11); J = w('jail') - .02; A(J, boom(1.3), .24); A(J, real('thud1'), .25); [m.music(pluck(k, 2.2), J + i * .03, .16) for i, k in enumerate((40, 47, 52, 56))]
# water into the glass, little steps
a, b = w('fills') - .3, w('goes') - .2; A(a, fade(real('pour', 0, max(.6, b - a)), .08, .15), .42)
for i in range(5): A(b + .25 + i * np.pi / 8, real('thud1', 0, .15), .09)
m.music(pluck(45, 2.), w('but'), .14); m.music(pluck(44, 2.), w('but', 1), .14); A(w('did') - .36, lick(), .08); m.music(pluck(52, 1.8), w('did'), .14)
# SPLASH. Oops.
A(SPL - .2, fade(whoosh(.24), .1, .04), .30); A(SPL, fade(real('splash2', 0, .80), .002, .45), .62); A(SPL, wham(.5), .22)
for i in range(3): A(OOPS + .62 + i * .17, ting(1500 + 250 * i, .12), .03)
[m.music(pluck(k, 1.6), OOPS + .50 + i * .09, .13) for i, k in enumerate((52, 56, 59, 64))]; A(OOPS + .72, fade(real('small_laugh', 0, .6), .03, .25), .09)
m.save('audio/mix.wav', room=0)
