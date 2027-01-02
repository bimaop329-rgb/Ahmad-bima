# Sound of the first twenty seconds of the second story: voice in front, a twangy guitar far behind, one real sound for every clear action. Run from videos/one-bullet with the kit's python
import sys, json, subprocess, numpy as np; sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, boom, Mix
from scipy import signal
D = float(sys.argv[1]) if len(sys.argv) > 1 else 17.7; n = lambda d: _r.standard_normal(int(d * SR))
def real(f, a=0, b=None): x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'../../studio/sounds/real/{f}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float); x = x[int(a * SR):int(b * SR) if b else None]; return x / (np.abs(x).max() + 1e-9)
def fade(x, a=.02, b=.1): q = np.arange(len(x)) / SR; return x * np.clip(q / a, 0, 1) * np.clip((len(x) / SR - q) / b, 0, 1)
def pluck(k, d=2.6, bright=.55):        # a plucked steel string
    N = int(d * SR); p = int(SR / hz(k)); b = filt(_r.uniform(-1, 1, p), 2500 + 6000 * bright); y = np.zeros(N); y[:p] = b; y = signal.lfilter([1], np.r_[1, np.zeros(p - 1), -.498, -.498], y); q = tt(d)[:N]; y *= np.exp(-q * .7); return fade(y / np.abs(y).max() * (1 + .25 * np.sin(2 * np.pi * 5.2 * q)), .001, .3)
def click(f=2600, d=.06): q = tt(d); return (np.sin(2 * np.pi * f * q) * .5 + np.sin(2 * np.pi * f * 1.7 * q) * .4 + n(d)[:len(q)] * .5) * np.exp(-q * 110)
def ting(f=2900, d=1.1): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, 1, 5), (2.32, .5, 8), (4.2, .25, 14)])
def drip(f=900, d=.16): q = tt(d); return fade(np.sin(2 * np.pi * (f * q + 2600 * q * q)) * np.exp(-q * 26), .002, .03)
W = json.load(open('film/words.json')); key = lambda s: ''.join(c for c in s.lower() if c.isalpha() or c == "'")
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
m = Mix(D); m.vo('audio/vo20.wav'); A = lambda t, x, g: m.fx(x, t, g)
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
m.save('audio/mix20.wav')
