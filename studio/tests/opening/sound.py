# The sound of the opening scene, minimal and real (D-046): voices in front, real people laughing, cheering and shouting one name, wood, stone, iron, fire. No whooshes, no cartoon noises, no music.
# Reads cues.json, the same times as the picture. Needs audio/ from voice.py (and l_*.wav, laughing, from ../laughed-01/fx.py).  kit python sound.py -> audio/mix.wav
import os, json, glob, numpy as np, soundfile as sf, scipy.signal as sg
H0 = os.path.dirname(os.path.realpath(__file__)); H = H0 + '/audio/'; SR = 48000; r = np.random.default_rng(4); C = json.load(open(H0 + '/cues.json')); CUT = C['CUT']; END = C['END']; N = int(END * SR); T_ = lambda d: np.arange(int(d * SR)) / SR; tt = np.arange(N) / SR
filt = lambda x, k, f, o=2: sg.sosfilt(sg.butter(o, f, k, fs=SR, output='sos'), x, axis=0)
def rd(n): x, s = sf.read(H + n + '.wav'); x = x if x.ndim == 1 else x.mean(1); return x if s == SR else sg.resample_poly(x, SR, s)
def put(bus, x, at, g=1, pan=0):
    i = int(at * SR); x = x if x.ndim == 2 else np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.414
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: bus[i:i + n] += x[:n] * g
def hall(x, sec, bright, pre=.018): n = int(sec * SR * 1.5); ir = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / sec)[:, None]; ir[:int(pre * SR)] = 0; ir = filt(filt(ir, 'lp', bright), 'hp', 160); ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([sg.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
def env(pts): return np.interp(tt, [p[0] for p in pts], [p[1] for p in pts])[:, None]
rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
def pitch(x, st): k = 2 ** (st / 12); return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)
NAMES = ('will', 'charlie', 'chris', 'liam', 'sarah', 'laura', 'jessica', 'brian')
# ---- a hall full of people out of eight voices: every voice many times, a little higher or lower, somewhere else
def crowd(kind, a, b, copies, seed, young=0, dull=(1500, 5200)):
    q = np.random.default_rng(seed); bus = np.zeros((N, 2)); src = [rd(f) for f in [kind + n for n in NAMES] if os.path.exists(H + f + '.wav')]
    for x in src:
        e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(2400) / 2400, 'same').clip(0)); x = x[e > .10 * e.max()] if kind == 'w_' else x[np.argmax(e > .1 * e.max()):]; x = x / rms(x)
        for c in range(copies):
            y = pitch(x, q.uniform(-2.5, 2.5) + young); y = filt(y, 'lp', q.uniform(*dull)); f = int(.08 * SR); n = len(y); t = a + q.uniform(-1, .2)
            while t < b: s = y[int(q.uniform(0, .5) * n):].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); put(bus, s, t, q.uniform(.5, 1), q.uniform(-.85, .85)); t += len(s) / SR * .9
    return bus
def level(x, a, b): return x / rms(x[int(a * SR):int(b * SR)])
OPEN, LAND, HUSH, FIRE, BEAT, STEP, HIT = (C[k] for k in ('OPEN', 'LAND', 'HUSH', 'FIRE', 'BEAT', 'STEP', 'HIT')); SIL = C['T1'] + 1.42
import sys; sys.path.insert(0, os.path.realpath(H + '/../../../sounds')); import laughs as LA; school = np.zeros((N, 2)); _g = LA.group(18, OPEN + .5, 21, .05, .5, 0, .5)[:N]; school[:len(_g)] = _g;  # young teenagers, clean recordings
school = level(school * .5 + hall(school, 1.1, 5200) * .9, .6, 4) * env([(0, .7), (.1, 1), (.3, 1), (.55, .6), (C['N2'], .6), (C['N2'] + .9, .34), (C['N2'] + 1.7, .5), (OPEN - .04, .42), (OPEN + .14, 0), (END, 0)])
roar = crowd('w_', CUT[8] - .2, HUSH + .2, 5, 3, -1); roar = level(roar * .30 + hall(roar, 2.3, 4200, .03), CUT[8] + 1, CUT[9])
roar *= env([(0, 0), (CUT[8] - .02, 0), (CUT[8] + .12, .8), (CUT[8] + .5, 1), (CUT[9] - .25, 1.08), (CUT[9] + .15, .58), (C['H1'] + 1.5, .55), (C['H1'] + 2.0, 1.0), (CUT[11] - .1, .75), (CUT[11] + .2, .22), (C['H2'] + 1.05, .25), (C['BOARD'] + .15, .95), (CUT[13], .62), (CUT[15] - .2, .46), (CUT[15] + .2, .16), (C['T1'] - .2, .12), (SIL - .1, .13), (SIL + .12, 0), (FIRE - .06, 0), (FIRE + .10, 1.15), (CUT[26], 1.25), (HUSH, 1.2), (HUSH + .12, .10), (HUSH + .5, 0), (END, 0)])
gasp = crowd('l_', C['N5'] + .2, C['N5'] + 1.5, 2, 8, -3, (500, 1100)); gasp = level(hall(gasp, 1.8, 1800), C['N5'] + .4, C['N5'] + 1.3) * env([(0, 0), (C['N5'] + .45, 0), (C['N5'] + .65, 1), (C['N5'] + 1.3, .25), (C['N5'] + 2, 0), (END, 0)])
# ---- the rooms: almost nothing. In the black space there is really nothing
def tone(lo, hi, g): x = filt(r.standard_normal((N, 2)), 'bp', [lo, hi], 1); return x / rms(x) * g
air = tone(90, 700, .0022) * env([(0, 1), (OPEN, 1), (OPEN + .15, 0), (END, 0)]) + tone(60, 420, .0050) * env([(0, 0), (LAND - .01, 0), (LAND + .05, 1), (CUT[31] - .03, 1), (CUT[31], 0), (END, 0)]) + tone(35, 90, .0075) * env([(0, 0), (CUT[5], 0), (CUT[5] + .4, 1), (CUT[6], .7), (CUT[6] + .8, .25), (CUT[7] - .05, .5), (CUT[7], 0), (END, 0)])
fx = np.zeros((N, 2)); big = np.zeros((N, 2))
def crack(at, d, n, g, seed):
    q = np.random.default_rng(seed)
    for i in range(n): u = q.random() ** 1.6; t = T_(.09); f = q.uniform(500, 1900); x = filt(r.standard_normal(len(t)) * np.exp(-t * q.uniform(70, 190)), 'bp', [f * .6, min(f * 2.4, 9000)]); put(fx, x / np.abs(x).max(), at + u * d, g * q.uniform(.25, 1) * (1 - .5 * u), q.uniform(-.3, .3))
    t = T_(.25); put(fx, np.sin(2 * np.pi * 120 * t) * np.exp(-t * 26), at, g * .8)
def thud(bus, at, f, k, g, slap, hi, pan=0): t = T_(.6); x = np.sin(2 * np.pi * (f * t + .5 * (1 - np.exp(-t * 50)))) * np.exp(-t * k) * np.minimum(1, t / .002); put(bus, x, at, g, pan); y = filt(r.standard_normal(len(t)) * np.exp(-t * 75), 'bp', [300, hi]); put(bus, y / np.abs(y).max(), at, slap, pan)
N2 = C['N2']; crack(N2 + .62, .14, 7, .13, 1); crack(N2 + 1.04, .2, 11, .17, 2); crack(OPEN, .50, 40, .26, 3)
q = np.random.default_rng(12)
for i in range(9): t = T_(.18); f = q.uniform(210, 420); put(fx, np.sin(2 * np.pi * f * t) * np.exp(-t * 30) + .3 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 60), OPEN + .55 + q.random() * 1.2, .05 * q.uniform(.4, 1), q.uniform(-.8, .8))   # boards that knock together while they fall
thud(big, LAND, 66, 12, .34, .14, 2400)
def clunk(at, g): # a big lamp switch: relay, iron, room
    thud(big, at, 84, 20, .20 * g, .16 * g, 3200)
    for f, k in ((410, 16), (653, 22), (1180, 34)): t = T_(.4); put(big, np.sin(2 * np.pi * f * t) * np.exp(-t * k), at, .030 * g)
clunk(CUT[8], 1.1); [clunk(C['OFF'] + d, 1 - .1 * i) for i, d in enumerate((0, .34, .68))]; thud(big, C['EYES'], 44, 5, .36, .0, 900)
# ---- thousands of feet on one beat; from the second bar on they shout his name
stamp = np.zeros((N, 2)); k = 0; beats = []
while BEAT + k * STEP < HUSH - .1:
    at = BEAT + k * STEP; g = .42 + .58 * min(1, k / 7); beats.append(at); q = np.random.default_rng(100 + k)
    for i in range(46): t = T_(.16); f = q.uniform(58, 120); put(stamp, np.sin(2 * np.pi * f * t) * np.exp(-t * q.uniform(18, 34)), at + q.normal(0, .012), g * .05 * q.uniform(.5, 1), q.uniform(-.9, .9)); y = filt(r.standard_normal(len(t)) * np.exp(-t * 48), 'bp', [180, q.uniform(600, 1700)]); put(stamp, y / np.abs(y).max(), at + q.normal(0, .014), g * .022, q.uniform(-.9, .9))
    k += 1
words = []
for n in NAMES:
    x = rd('s_' + n + 't'); e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(1200) / 1200, 'same').clip(0)); on = e > .16 * e.max(); d = np.diff(np.concatenate([[0], on.astype(int), [0]])); a, b = np.where(d == 1)[0], np.where(d == -1)[0]; seg = []
    for i, j in zip(a, b):
        if seg and i - seg[-1][1] < .07 * SR: seg[-1][1] = j
        else: seg.append([i, j])
    for i, j in seg:
        if .22 * SR < j - i < .9 * SR: w = x[max(0, i - 400):j + 1500].copy(); w[-1500:] *= np.linspace(1, 0, min(1500, len(w))); words.append(w / rms(w))
print('shouts of the name:', len(words)); chant = np.zeros((N, 2))
for i, at in enumerate(beats):
    if i % 2 == 0 or at > FIRE - .1: continue
    q = np.random.default_rng(300 + i); n = int(26 + 9 * i)
    for j in range(n): w = pitch(words[q.integers(len(words))], q.uniform(-4, 2)); put(chant, filt(w, 'lp', q.uniform(1400, 4200)), at + q.normal(.02, .022), q.uniform(.5, 1) * (.35 + .65 * min(1, i / 7)) / np.sqrt(40), q.uniform(-.9, .9))
chant = chant * .55 + hall(chant, 2.1, 3600, .03) * .9; stamp = stamp + hall(stamp, 1.9, 900, .02) * .8
# his own steps, iron and heavy, when we see him; chains and the gate; fire
for at in beats[5:]: thud(big, at, 50, 9, .16 + .05 * (at > FIRE - .01), .03, 900)
q = np.random.default_rng(5); g0 = C['GATE']
for i in range(34):
    u = i / 34 * 1.1 + q.uniform(-.008, .008); t = T_(.22); f = q.uniform(900, 1500); x = sum(np.sin(2 * np.pi * f * m * t + q.random() * 6) * np.exp(-t * d) * a for m, d, a in ((1, 34, 1), (1.53, 46, .7), (2.31, 60, .5), (3.17, 80, .3))); put(big, filt(x, 'lp', 4200), g0 + u, .020 * q.uniform(.5, 1), q.uniform(-.2, .2))
t = T_(1.15); y = filt(r.standard_normal(len(t)), 'bp', [70, 260]) * np.minimum(1, t / .06) * np.minimum(1, (1.15 - t) / .05); put(big, y / rms(y), g0, .030); clunk(g0, .7); clunk(g0 + 1.12, .9)
for i, d in enumerate((0, .16, .32)): t = T_(.7); y = filt(r.standard_normal(len(t)), 'lp', 420) * np.minimum(1, t / .03) * np.exp(-t * 6); put(big, y / np.abs(y).max(), FIRE + d, .17 - .03 * i, (-.3, .3, 0)[i])
fire = np.zeros((N, 2)); q = np.random.default_rng(6)
for i in range(150): t = T_(.03); f = q.uniform(700, 2600); x = filt(r.standard_normal(len(t)) * np.exp(-t * q.uniform(150, 400)), 'bp', [f * .7, f * 1.6]); put(fire, x / np.abs(x).max(), FIRE + .3 + q.random() * (CUT[31] - FIRE - .4), .022 * q.random() ** 2, q.uniform(-.8, .8))
fire += tone(70, 340, .0075) * env([(0, 0), (FIRE, 0), (FIRE + .3, 1), (CUT[31] - .03, 1), (CUT[31], 0), (END, 0)])
# the strike: a push of air and broken stone
thud(big, HIT, 50, 6, .62, .24, 2400); q = np.random.default_rng(8)
for i in range(18): u = q.random() ** 1.4; t = T_(.05); f = q.uniform(900, 2600); x = filt(r.standard_normal(len(t)) * np.exp(-t * q.uniform(120, 240)), 'bp', [f * .7, f * 1.8]); put(big, x / np.abs(x).max(), HIT + .1 + u * .6, .05 * (1 - u) * q.uniform(.4, 1), q.uniform(-.7, .7))
fx = fx + hall(fx, 1.0, 3600) * .25; big = big + hall(big, 1.8, 2600, .02) * .42
# ---- voices: the narrator dry and close, Tobi dry in the room, the host through the loudspeakers of the hall
V = np.zeros((N, 2)); host = np.zeros((N, 2)); tobi = np.zeros((N, 2)); nv = lambda x: x / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
for n, k in (('n1t', 'N1'), ('n2t', 'N2'), ('n3t', 'N3'), ('n4t', 'N4'), ('n5t', 'N5'), ('n6t', 'N6'), ('n7t', 'N7')): put(V, filt(nv(rd(n)), 'hp', 75), C[k], .17)
put(tobi, filt(nv(rd('t1t')), 'hp', 90), C['T1'], .165); tobi += hall(tobi, 1.4, 3600, .03) * .22
for n, k, g in (('h1t', 'H1', .165), ('h2t', 'H2', .18), ('h3t', 'H3', .165), ('h4t', 'H4', .15)): put(host, filt(nv(rd(n)), 'hp', 150), C[k], g)
host += hall(host, 1.9, 3200, .07) * .36
bed = school * .028 + roar * .050 + gasp * .016 + chant * .060 + stamp * .85; mix = V + tobi + host + fx + big + bed + air + fire; mix *= np.clip((CUT[31] + .04 - tt) / .05, 0, 1)[:, None]; mix /= np.abs(mix).max() / .84; sf.write(H + 'mix.wav', mix.astype(np.float32), SR)
db = lambda x: round(float(20 * np.log10(rms(x))), 1); part = lambda x, a, b: db(x[int(a * SR):int(b * SR)]); talk = V + tobi + host
print('voice | what is under it');
for n, a, b in (('school', .4, 4.8), ('everybody cheers', CUT[8] + .5, CUT[9] - .2), ('host 1', C['H1'], C['H1'] + 2.1), ('names', C['H3'], C['H3'] + 3.4), ('five of them', C['N4'], C['N4'] + 3.2), ('I choose', C['T1'], C['T1'] + 1.6), ('the fires', FIRE, HUSH), ('never laughs', C['N6'], C['N6'] + 2.1)): print(f'{n:14} {part(talk, a, b)} | {part(mix * 0 + bed + fx + big + fire, a, b)}')
print('stamping', part(bed + big, BEAT + 4, FIRE - .1), '| roar', part(bed + big, FIRE, HUSH), '| whole', db(mix))
