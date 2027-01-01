# Sound of the barbell scene (00_BIBLE/study-sound.md): clear narrator, music under every beat, few but full effects, and one school hall that laughs, claps and falls silent.
import json, os, numpy as np, soundfile as sf
from scipy import signal as sg
H = os.path.dirname(os.path.realpath(__file__)); D = H + '/audio/'; Q = json.load(open(H + '/cues.json')); K = Q['speed']; SR = 48000; DUR = Q['dur'] / K; N = int(DUR * SR); r = np.random.default_rng(7); T = lambda d: np.arange(int(d * SR)) / SR; tau = 2 * np.pi
mus, wet, fx, voice, vroom = (np.zeros((N, 2)) for _ in range(5)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(bus, x, at, g=1, pan=0, film=False):
    if x.ndim == 1: x = np.stack([x * min(1, 1 - pan), x * min(1, 1 + pan)], 1)
    i = int((at if film else at / K) * SR); j = max(0, -i); i = max(0, i); n = min(len(x) - j, N - i)
    if n > 0: bus[i:i + n] += x[j:j + n] * g
filt = lambda x, kind, f, o=2: sg.sosfilt(sg.butter(o, f, kind, fs=SR, output='sos'), x, axis=0)
def noise(d, lo, hi, w=.6): n = int(d * SR); a, b = r.standard_normal((2, n)); x = filt(np.stack([a, a * (1 - w) + b * w], 1), 'bp', [lo, hi]); return x / np.abs(x).max()
ease = lambda x, a, b: x * (np.minimum(1, np.minimum(np.arange(len(x)) / SR / a, (len(x) - np.arange(len(x))) / SR / b)) ** 1.5).reshape(-1, *[1] * (x.ndim - 1))
def room(x, sec, bright, g): n = int(sec * SR * 1.6); ir = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / sec)[:, None]; ir[:int(.012 * SR)] *= .15; ir = filt(filt(ir, 'lp', bright, 1), 'hp', 180, 1); ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([sg.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1) * g
def strings(m, d, bright=900, seed=0):  # one bowed note, seven players a little apart
    t = T(d); out = np.zeros((len(t), 2)); f = hz(m)
    for i in range(7):
        det = (i - 3) * .0016; ph = r.uniform(0, tau); vib = .0022 * np.sin(tau * (4.6 + i * .17) * t + ph) * np.minimum(1, t / 1.2); p = np.cumsum(f * (1 + det + vib)) / SR + r.uniform(); saw = 2 * (p % 1) - 1; a = .5 + .5 * (i - 3) / 3 * .8; out += np.stack([saw * (1 - a), saw * a], 1)
    x = filt(out, 'lp', min(9000, max(bright, f * 2.2)), 2); return x / np.sqrt(np.mean(x ** 2)) * .1
def chord(a, b, notes, g, bright=900, rise=None, up=.9, down=1.1):
    d = (b - a) / K + down; 
    for q, m in enumerate(notes): x = strings(m, d, bright * (1 if m < 60 else 1.5)); x *= (1 + .16 * np.sin(tau * .21 * T(d) + q * 1.7))[:, None]; x = ease(x, up, down); x = x * np.linspace(*rise, len(x))[:, None] if rise else x; put(mus, x, a, g * (1 if m < 48 else .62 if m < 60 else .4))
def sub(a, b, m, g): x = np.sin(tau * hz(m) * T((b - a) / K)) + .3 * np.sin(tau * 2 * hz(m) * T((b - a) / K)); put(mus, ease(x, .5, .6), a, g)
def piano(m, at, g=.1, d=3.2, pan=None):  # felt piano: soft hammer, high partials die first
    t = T(d); f = hz(m); x = sum(np.sin(tau * f * n * np.sqrt(1 + .0004 * n * n) * t + n) * np.exp(-t * (1.0 + .55 * n) * (f / 260) ** .4) / n ** 1.55 for n in range(1, 9)); x *= np.minimum(1, t / .006); h = filt(r.standard_normal(len(t)) * np.exp(-t * 90), 'bp', [200, 1500]); x = x / np.abs(x).max() + h * .06; x = ease(x, .004, .5); p = (m - 66) / 60 if pan is None else pan; put(mus, x, at, g, p); put(wet, x, at, g * .8, p)
def pizz(m, at, g): t = T(.45); f = hz(m); x = sum(np.sin(tau * f * n * t) * np.exp(-t * (9 + 5 * n)) / n for n in range(1, 7)); put(mus, x * np.minimum(1, t / .003), at, g, .15); put(wet, x, at, g * .5)
def boom(at, g, f=48): t = T(1.5); x = np.sin(tau * (f * t + 2.2 * (1 - np.exp(-t * 16)))) * np.exp(-t * 3.6) + .25 * filt(r.standard_normal(len(t)) * np.exp(-t * 30), 'lp', 900); put(fx, x * np.minimum(1, t / .002), at, g); put(wet, x, at, g * .35)
def snap(at, lo, hi, k, g, pan=0, tail=.3): t = T(.35); x = filt(r.standard_normal(len(t)) * np.exp(-t * k), 'bp', [lo, hi]); x /= np.abs(x).max(); put(fx, x, at, g, pan); put(wet, x, at, g * tail, pan)
def body(at, f, k, g, pan=0): t = T(.6); x = (np.sin(tau * f * t + 1.1 * (1 - np.exp(-t * 60)) * tau) + .4 * np.sin(tau * f * 2.3 * t)) * np.exp(-t * k) * np.minimum(1, t / .0015); put(fx, x, at, g, pan)
def whoosh(at, d, g, lo=350, hi=4200, peak=.6): x = noise(d, lo, hi); t = np.linspace(0, 1, len(x)); e = np.where(t < peak, (t / peak) ** 2.4, ((1 - t) / (1 - peak)) ** 1.7); put(fx, x * e[:, None], at, g); put(wet, x * e[:, None], at, g * .25)
def step(at, g, pan=0, hard=1): body(at, 92, 40, .11 * g, pan); snap(at, 500, 3200, 95, .055 * g * hard, pan, .15)
def air(a, b, lo, hi, g): put(fx, ease(noise((b - a) / K, lo, hi, .9), .25, .25), a, g)
# ---- the crowd, person by person
def ha(p, hard):  # one "ha": a throat, two resonances, a little breath
    n = int(r.uniform(.10, .15) * SR); t = np.arange(n) / SR; f = p * (1.1 - .9 * t) ; x = sg.sawtooth(tau * np.cumsum(f) / SR); F = r.uniform(.9, 1.12)
    x = filt(x, 'bp', [620 * F, 1050 * F]) + .7 * filt(x, 'bp', [1150 * F, 1700 * F]) + .25 * filt(x, 'bp', [2500, 3400]); return (x + .10 * hard * filt(r.standard_normal(n), 'bp', [900, 5000])) * np.hanning(n) ** .7
def crowd_laugh(a, b, people, g, swell=None):
    for _ in range(people):
        p = r.choice([r.uniform(230, 420), r.uniform(230, 420), r.uniform(120, 200)]); at = a + abs(r.normal(0, .14)); pan = r.uniform(-.85, .85); far = r.uniform(.35, 1)
        while at < b:
            m = r.integers(3, 9); step_ = r.uniform(.15, .21); pk = p * r.uniform(.95, 1.25)
            for i in range(m):
                if at > b: break
                x = ha(pk * (1 - .025 * i), 1); e = g * far * (1 - .5 * i / m) * (swell(at) if swell else 1); put(fx, x, at, e * .55, pan); put(wet, x, at, e * .8, pan); at += step_
            at += r.uniform(.12, .5)
def clapper(a, b, rate, g, pan=0, near=1):
    at = a; f = r.uniform(900, 1700)
    while at < b: n = int(.05 * SR); x = r.standard_normal(n) * np.exp(-np.arange(n) / SR * 160); x = filt(x, 'bp', [f * .7, f * 2.4]); x /= np.abs(x).max() + 1e-9; q = g * r.uniform(.6, 1); put(fx, x, at, q * near, pan); put(wet, x, at, q * .8, pan); at += rate * r.uniform(.88, 1.13)
def murmur(a, b, g): x = noise(b - a, 180, 900, .9); e = 1 + .35 * np.sin(tau * 2.7 * T(b - a)[:len(x)] + 1) * np.sin(tau * 1.13 * T(b - a)[:len(x)]); put(fx, ease(x * e[:, None], .15, .12), a, g)
def horns(notes, at, d, g):  # short brass stab, soft edge
    for m in notes: t = T(d); x = filt(sg.sawtooth(tau * hz(m) * t) + sg.sawtooth(tau * hz(m) * 1.004 * t), 'lp', min(4200, hz(m) * 5)); x = ease(x / np.abs(x).max(), .02, d * .45); put(mus, x, at, g, (m - 62) / 50); put(wet, x, at, g * .4)
def creak(a, d, g, f0=90, f1=190): t = T(d); f = f0 + (f1 - f0) * (t / d) ** 1.5; x = sg.square(tau * np.cumsum(f * (1 + .06 * r.standard_normal(len(t)).cumsum() / 400)) / SR, .1); x = filt(x, 'bp', [350, 1500]); put(fx, ease(x / np.abs(x).max(), .05, .06), a, g); put(wet, ease(x / np.abs(x).max(), .05, .06), a, g * .3)
def steel(at, g, f=540): t = T(1.1); x = sum(np.sin(tau * f * m * t + m) * np.exp(-t * (5 + 3 * i)) / (i + 1.2) for i, m in enumerate((1, 2.32, 3.87, 5.6, 7.9))); put(fx, x * np.minimum(1, t / .0008), at, g); put(wet, x, at, g * .5)
# ---- music
def walk(a, b, line, g=.06, st=.30):
    for i in range(int((b - a) / st)): pizz(line[i % len(line)], a + i * st, g); i % 2 and snap(a + i * st, 5000, 11000, 90, .010)
chord(-.2, 4.4, (43, 50, 55, 59), .34, 1000, None, .2); walk(0, 4.4, (43, 50, 47, 50, 45, 52, 48, 52)); horns((55, 59, 62), .24, .3, .035); horns((57, 62, 66), 1.98, .22, .04); murmur(-.1, 7.6, .030)
chord(4.4, 7.7, (40, 47, 52, 55), .42, 900); walk(4.5, 7.6, (40, 47, 43, 47), .05); boom(4.72, .26); steel(4.72, .03)
[whoosh(a - .1, .32, .10) for a in (6.55, 7.03)]
chord(7.6, 10.0, (38, 45, 50, 53), .42, 800, (.7, 1.2)); chord(9.95, 13.0, (37, 44, 49, 56), .55, 900, (.5, 1.6), .4, .02); chord(11.4, 13.0, (61, 64, 68), .5, 2200, (.1, 1.6), .5, .02); sub(10, 13, 37, .05)
[boom(a, .12 + .03 * i, 60) for i, a in enumerate((10.32, 10.86, 11.4))]; [body(a, 85, 20, .16) for a in (7.98, 10.32, 10.86, 11.4)]; creak(7.98, .8, .035); creak(10.3, .3, .03); creak(10.85, .35, .035, 100, 220); creak(11.4, 1.55, .045, 100, 330)
whoosh(9.0, .25, .05, 200, 1800); step(8.93, .8)
# rrrip: threads that give way faster and faster, then nothing at all
for i, a in enumerate(Q['rip'] - .02 + .34 * np.linspace(0, 1, 34) ** .8): snap(a, 900, 7000, 150, .10 + .10 * (i % 3 == 0), .1 * np.sin(i), .25)
body(Q['rip'], 190, 24, .18); snap(Q['rip'] + .33, 600, 6000, 45, .16)
put(fx, sum(np.sin(tau * f * T(.03)) * np.exp(-T(.03) * 160) for f in (2100, 3300)), 14.7, .02); [step(a, .35) for a in (13.93, 13.98)]
# somebody snorts, the hall breaks
x = noise(.2, 700, 4200) * np.hanning(int(.2 * SR))[:, None] * (.6 + .4 * np.sign(np.sin(tau * 38 * T(.2))))[:, None]; put(fx, x, Q['snort'] + .06, .13, -.4); put(wet, x, Q['snort'] + .06, .1)
crowd_laugh(Q['burst'], 20.06, 58, .13); air(Q['burst'], 20.02, 300, 2400, .05)
chord(15.7, 19.0, (36, 43, 48, 51), .5, 900, None, .1); chord(17.0, 19.0, (60, 63, 67), .34, 1600); [piano(m, a, .05) for m, a in ((72, 17.3), (71, 17.7), (67, 18.1), (63, 18.5))]
chord(18.95, Q['launch'], (38, 45, 50, 57), .5, 1000, (.4, 1.5), .3, .01)
whoosh(19.62, .3, .16, 300, 5200, .75); boom(Q['launch'], .5, 44); steel(Q['launch'] + .02, .07); snap(Q['launch'], 200, 2400, 30, .2); whoosh(Q['launch'] + .02, .5, .24, 500, 7000, .15); horns((50, 57, 62, 66, 69), Q['launch'], .55, .06)
boom(Q['roof'], .38, 52); snap(Q['roof'], 150, 3500, 14, .26, 0, .5); [snap(Q['roof'] + d, 300, 3500, 40, .06, p) for d, p in ((.12, -.3), (.2, .3), (.33, 0))]; steel(Q['roof'], .05, 420)
for i in range(11): a = 21.0 + .06 * i + r.uniform(0, .08); body(a, r.uniform(150, 320), 34, .05, r.uniform(-.5, .5)); snap(a, 700, 4000, 80, .035, r.uniform(-.5, .5))
body(Q['bonk'], 420, 26, .16); snap(Q['bonk'], 600, 3000, 90, .08); body(22.0, 230, 34, .06, -.2)
chord(20.3, 23.3, (47, 54, 59, 66), .3, 1500, (1.1, .6), .3); piano(78, 22.05, .05); piano(83, 22.25, .04)
# one pair of hands, then all of them: the best sound he knows
for i in range(4): clapper(Q['clap1'] + .02 + i * .235, Q['clap1'] + .05 + i * .235, .3, .17, .1)
for i in range(130): clapper(Q['clapAll'] + abs(r.normal(.15, .28)), 30.2 if i % 3 else Q['freeze'], r.uniform(.17, .27), .055 * r.uniform(.4, 1), r.uniform(-.9, .9), .7)
air(Q['clapAll'], 30.2, 900, 6500, .11); air(Q['clapAll'] + .3, 30.2, 350, 1300, .035)
chord(24.6, 28.7, (43, 50, 55, 59, 62), .55, 1500, (.6, 1.25), .5); chord(26.0, 28.7, (67, 71, 74), .5, 2600, (.5, 1.2)); horns((55, 62, 67, 71), 26.95, 1.5, .035); [piano(m, a, .07) for m, a in ((67, 25.2), (71, 25.5), (74, 25.8), (79, 26.1), (78, 27.0), (83, 27.25), (86, 27.75))]
chord(28.5, 30.2, (42, 49, 54, 57), .5, 900, (1, .7), .3, .02); [boom(a, g, 50) for a, g in ((28.6, .2), (29.1, .17), (29.6, .12))]; whoosh(29.7, .5, .09, 150, 1500, .8)
body(Q['thud'], 72, 11, .45); snap(Q['thud'], 150, 1500, 40, .16); boom(Q['thud'], .28, 42)
# he comes back: a ringing ear, the hall through cotton wool, then full
t = T(2.4); put(fx, np.sin(tau * 3150 * t) * np.exp(-t * 1.7) * np.minimum(1, t / .2), Q['open'] - .25, .022)
air(Q['open'], 33.1, 150, 520, .10); chord(30.9, 35.9, (40, 47, 52, 55), .46, 800, (.6, 1.4)); [boom(a, .11, 54) for a in np.arange(31.0, 35.6, .52)]; air(33.1, Q['freeze'], 700, 5500, .055)
[whoosh(a - .16, .26, .06) for a in (33.62, 34.22, 34.86)]; [step(a, 1.0, -.2) for a in (33.6, 34.2, 34.85)]; horns((52, 59, 64), 36.05, .3, .04); boom(37.08, .22)
fxcut = int(Q['freeze'] * SR)
[clapper(37.45 + i * .3, 37.47 + i * .3, .3, .09, .5) for i in range(2)]   # the last one who did not get it
[piano(m, a, .06, 3.4) for m, a in ((62, 38.05), (69, 38.45), (65, 39.05), (57, 40.35), (50, 40.4))]; chord(37.9, 41, (38, 45, 50, 53), .34, 800)
# ---- voice in the room, everything else steps back a little while someone speaks
# the weight bar at the side (engine/counter.js): plates land, plates are knocked off
def clank(at, g, f=330, pan=.55): t = T(.45); x = sum(np.sin(tau * f * m * t + m) * np.exp(-t * (14 + 5 * i)) / (i + 1) for i, m in enumerate((1, 1.51, 2.74, 4.1))) * np.minimum(1, t / .0006); put(fx, x, at, g, pan); put(wet, x, at, g * .3, pan); snap(at, 500, 3200, 60, g * .9, pan, .2)
clank(Q['snort'] + .58, .09); [clank(Q['burst'] + .75 + i / 7, .045 + .02 * (i % 3 == 0), 300 + 14 * i) for i in range(16)]; clank(Q['clap1'] + .02, .07, 250); [clank(Q['clapAll'] + .1 + i * .3, .035, 420 - 14 * i) for i in range(15)]
for k, a in Q['say'].items(): x, sr = sf.read(f'{D}{k}.wav'); assert sr == SR; put(voice, x, a); put(vroom, x, a * 1.0, 1.0 + 1.2 * (k in ('ladies', 'brother')))
mono = voice[:, 0]; env = np.sqrt(np.convolve(mono ** 2, np.ones(4800) / 4800, 'same')); env = sg.filtfilt(*sg.butter(1, 4 / (SR / 2)), np.clip(env * 14, 0, 1))
f = int(.02 * SR); fx[fxcut + int(.12 * SR):fxcut + int(.3 * SR)] *= 0
rest = (mus * .44 + fx * .8 + room(wet, 1.9, 5200, .30)) * (1 - .42 * env)[:, None]; small = room(vroom, .6, 6000, .055)
for a, b in ((Q['rip'] + .72, 13.52), (Q['black'] + .02, Q['open'] - .3)): i, j = int(a * SR), int(b * SR); rest[i:j] *= .12
t = np.arange(N) / SR; fade = np.clip((DUR - .03 - t) / .5, 0, 1)[:, None]; x = (np.tanh(rest * 1.1) / 1.1 + voice * 1.0 + small) * fade; sf.write(D + 'mix.wav', x / np.abs(x).max() * .92, SR)
db = lambda v: round(float(20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9)), 1); on = env > .4; print('film', round(DUR, 2), 's | voice', db(mono[on]), 'dB | rest while they speak', db(rest[on].mean(1)), '| rest in the gaps', db(rest[~on].mean(1)))
for a in range(0, 41, 2): i = slice(a * SR, (a + 2) * SR); print(a, 'rest', db(rest[i].mean(1)), 'voice', db(voice[i].mean(1)), end=' | ')
