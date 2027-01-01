# The sound of the fight clip, like the fight recording the owner sent: nearly silent before a hit, then a dry hard body hit, a low thud and stone that breaks and falls. No whooshes, no cartoon noises, no music (D-046, D-065).
# Reads cues.json, the same times as the picture. Voices from voice.py, laughing and calling people from ../opening/audio.   kit python sound.py -> audio/mix.wav
import os, json, numpy as np, soundfile as sf, scipy.signal as sg
H0 = os.path.dirname(os.path.realpath(__file__)); H = H0 + '/audio/'; OP = os.path.realpath(H0 + '/../opening') + '/audio/'; SR = 48000; C = json.load(open(H0 + '/cues.json')); CUT = C['CUT']; END = C['END']; N = int(END * SR); tt = np.arange(N) / SR; T_ = lambda d: np.arange(int(d * SR)) / SR; r = np.random.default_rng(4)
filt = lambda x, k, f, o=2: sg.sosfilt(sg.butter(o, f, k, fs=SR, output='sos'), x, axis=0); rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
def rd(p): x, s = sf.read(p); x = x if x.ndim == 1 else x.mean(1); return x if s == SR else sg.resample_poly(x, SR, s)
def put(bus, x, at, g=1, pan=0):
    i = int(at * SR); x = np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.414 if x.ndim == 1 else x
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: bus[i:i + n] += x[:n] * g
def hall(x, sec, bright, pre=.018): n = int(sec * SR * 1.5); ir = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / sec)[:, None]; ir[:int(pre * SR)] = 0; ir = filt(filt(ir, 'lp', bright), 'hp', 160); ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([sg.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
def env(*p): return np.interp(tt, [q[0] for q in p], [q[1] for q in p])[:, None]
pitch = lambda x, st: np.interp(np.arange(0, len(x) - 1, 2 ** (st / 12)), np.arange(len(x)), x)
NAMES = ('will', 'charlie', 'chris', 'liam', 'sarah', 'laura', 'jessica')
def crowd(a, b, copies, seed, shift=0, dull=(1500, 5200), kind='l_'):
    q = np.random.default_rng(seed); bus = np.zeros((N, 2))
    for n in NAMES:
        x = rd(OP + kind + n + '.wav'); e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(2400) / 2400, 'same').clip(0)); x = x[np.argmax(e > .1 * e.max()):]; x = x / rms(x)
        for c in range(copies):
            y = filt(pitch(x, q.uniform(-2.5, 2.5) + shift), 'lp', q.uniform(*dull)); f = int(.08 * SR); t = a + q.uniform(-1, .2)
            while t < b: s = y[int(q.uniform(0, .5) * len(y)):].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); put(bus, s, t, q.uniform(.5, 1), q.uniform(-.85, .85)); t += len(s) / SR * .9
    return bus
level = lambda x, a, b: x / rms(x[int(a * SR):int(b * SR)])
# ---- a fist on a body. Parts by their share in the recording: skin and cloth (a dry slap), flesh (short, 80-500 Hz), weight (40-80 Hz), all pressed hard together
def blow(big, seed, slap=1., low=1.):
    q = np.random.default_rng(seed); t = T_(.7); nz = lambda lo, hi, k, a=.0008: (lambda y: y / np.abs(y).max())(filt(q.standard_normal(len(t)), 'bp', [lo, hi])) * np.exp(-t * k) * np.minimum(1, t / a)
    f0 = 112 - 34 * big; body = np.sin(2 * np.pi * (f0 * t + 1.5 * (1 - np.exp(-t * 34)))) * np.exp(-t * (19 - 7 * big)) * np.minimum(1, t / .0015)
    x = 1.5 * slap * nz(1300, 5600, 58) + .7 * slap * nz(2500, 9000, 170, .0003) + 1.9 * nz(420, 1500, 38) + 1.5 * nz(170, 520, 30) + (.20 + .12 * big) * low * body
    if big > .5: x[int(.011 * SR):] += .55 * nz(300, 2600, 70)[:-int(.011 * SR)]   # the cloth behind it, a moment later
    x = np.tanh(1.7 * x); x[-2400:] *= np.linspace(1, 0, 2400); return x / np.abs(x).max()
# ---- stone: the crack of the slab (dry, several breaks in 60 ms), the boom below it, then blocks that land and roll
def block(q, size): t = T_(.16); f = q.uniform(520, 900) / size; x = sum(filt(q.standard_normal(len(t)) * np.exp(-t * q.uniform(70, 150)), 'bp', [f * m * .86, min(f * m * 1.16, 11000)]) * a for m, a in ((1, 1), (1.73, .7), (2.6, .5), (4.1, .25))); return x / np.abs(x).max()
def stone(bus, at, g, n, seed, last=1.1, boom=1.):
    q = np.random.default_rng(seed)
    for d in (0, .012, .027, .058): t = T_(.14); x = filt(q.standard_normal(len(t)), 'bp', [380, 6500]) * np.exp(-t * q.uniform(55, 110)) * np.minimum(1, t / .0004); put(bus, x / np.abs(x).max(), at + d, g * .85 * q.uniform(.5, 1), q.uniform(-.25, .25))
    t = T_(1.0); put(bus, np.sin(2 * np.pi * (40 * t + 1.3 * (1 - np.exp(-t * 22)))) * np.exp(-t * 6.5) * np.minimum(1, t / .003), at, g * .42 * boom); y = filt(q.standard_normal(len(t)), 'bp', [45, 210]) * np.exp(-t * 7); put(bus, y / np.abs(y).max(), at, g * .34 * boom)
    for i in range(n): u = .30 + (last - .30) * q.random() ** 1.2; s = q.uniform(.45, 1.9); v = g * .30 * q.uniform(.25, 1) * (1.25 - .75 * u / last) * min(1.4, s); put(bus, block(q, s), at + u, v, q.uniform(-.7, .7)); q.random() < .6 and put(bus, block(q, s), at + u + q.uniform(.07, .16), v * .38, q.uniform(-.7, .7))
    t = T_(last + .5); y = filt(q.standard_normal(len(t)), 'bp', [700, 5200]) * np.minimum(1, t / .12) * np.exp(-t * 3.0) * (.5 + .5 * np.abs(filt(q.standard_normal(len(t)), 'lp', 26) * 30).clip(0, 1)); put(bus, y / np.abs(y).max(), at + .05, g * .10)   # grit that runs down
IN = C['HIT1']; hit = np.zeros((N, 2)); big = np.zeros((N, 2)); S_, H1, H2, A, B, K = (C[k] for k in ('STOMP', 'RET', 'HIT2', 'A', 'B', 'K'))
stone(big, S_, .62, 26, 1); tick = blow(.1, 31, 1.3, .3)[:int(.06 * SR)]; tick *= np.linspace(1, 0, len(tick)) ** .6; put(hit, tick, IN, .42); put(hit, blow(1, 3), H1, 1.0); stone(big, H1 + .03, .30, 20, 5, 1.2, .8)
at4 = CUT[4]; t = T_(.35); y = filt(r.standard_normal(len(t)), 'bp', [260, 1900]) * np.minimum(1, t / .05) * np.exp(-t * 9); put(hit, y / np.abs(y).max(), C['REL'], .10)   # his shoes leave the floor
q = np.random.default_rng(9); put(hit, blow(.5, 11, .5, 1.1), CUT[4] - .10, .30); [put(big, block(q, 1.1), CUT[4] + d, .07, p) for d, p in ((.05, -.3), (.17, .2), (.31, -.1))]
stone(big, H2, .46, 24, 7, 1.0)   # the miss: only the floor
put(hit, blow(.15, 21, 1.1, .8), A, .50, .05); put(hit, blow(.35, 22, 1.1, .9), B, .64, -.05); put(hit, blow(.95, 23, 1.05, 1.05), K, 1.0); stone(big, K + .03, .30, 20, 9, 1.0, .7)
t = T_(.5); y = filt(r.standard_normal(len(t)), 'bp', [180, 1300]) * np.minimum(1, t / .03) * np.exp(-t * 6); put(big, y / np.abs(y).max(), K + .05, .13, .2)   # he is pushed back over the stone
# the after effect: the fist lands with a dry slap, then not a sound while the picture is black and white, and the whole blow comes with the colour (so it is in the recording)
mute = env((0, 1), (IN + .055, 1), (IN + .075, 0), (H1 - .004, 0), (H1, 1), (END, 1))
# ---- the hall: nobody breathes before the blow and after it. He lifts his fist: they shout his name on the beat, three shouts and a rest, feet on every beat. Then one man, then everybody laughs
CH, BT, LAST, FALL, EAR = C['CH'], C['BT'], C['LASTSHOUT'], C['FALL'], C['EAR']; words = []
for n in NAMES:
    x = rd(OP + 's_' + n + 't.wav'); e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(1200) / 1200, 'same').clip(0)); on = e > .16 * e.max(); d = np.diff(np.concatenate([[0], on.astype(int), [0]])); seg = []
    for i, j in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
        if seg and i - seg[-1][1] < .07 * SR: seg[-1][1] = j
        else: seg.append([i, j])
    for i, j in seg:
        if .22 * SR < j - i < .9 * SR: w = x[max(0, i - 400):j + 1500].copy(); w[-1500:] *= np.linspace(1, 0, min(1500, len(w))); words.append(w / rms(w))
chant = np.zeros((N, 2)); stamp = np.zeros((N, 2)); k = 0
while CH + k * BT < LAST + .05:
    at = CH + k * BT; q = np.random.default_rng(300 + k); g = min(1, .45 + .14 * k) * (1.25 if EAR + BT < at < EAR + 3 * BT else 1) * (.6 if at > LAST - 1 else 1)
    if k % 4 != 3:
        for j in range(70): w = pitch(words[q.integers(len(words))], q.uniform(-4, 2)); w = w[:int(.60 * SR)].copy(); w[-3000:] *= np.linspace(1, 0, 3000); put(chant, filt(w, 'lp', q.uniform(1600, 4600)), at + q.normal(.02, .020), q.uniform(.5, 1) * g / np.sqrt(40), q.uniform(-.9, .9))
    for i in range(46): t = T_(.16); f = q.uniform(58, 120); put(stamp, np.sin(2 * np.pi * f * t) * np.exp(-t * q.uniform(18, 34)), at + q.normal(0, .012), g * .05 * q.uniform(.5, 1), q.uniform(-.9, .9)); y = filt(r.standard_normal(len(t)) * np.exp(-t * 48), 'bp', [180, q.uniform(600, 1700)]); put(stamp, y / np.abs(y).max(), at + q.normal(0, .014), g * .022, q.uniform(-.9, .9))
    k += 1
chant = chant * .6 + hall(chant, 1.8, 3800, .03) * .8; stamp = stamp + hall(stamp, 1.7, 900, .02) * .8
woo = crowd(C['UP'] + .3, FALL - .6, 3, 8, -1, kind='w_'); woo = level(woo * .3 + hall(woo, 2.1, 4200, .03), 12, 16) * env((0, 0), (C['UP'] + .1, 0), (CH + .1, 1), (13, .55), (LAST - .6, .55), (FALL - .35, 0), (END, 0))
L0 = C['B1'] + 2.62; lau = crowd(L0 + .2, H2 + .6, 5, 2, 0); lau = level(lau * .45 + hall(lau, 1.6, 4200) * .9, 25, 28) * env((0, 0), (L0, 0), (L0 + .9, 1), (C['F5'] - .05, 1), (C['F5'] + .3, .50), (CUT[11] + 3, .46), (CUT[12], .40), (CUT[13], .30), (C['DROP'], .26), (H2 - .5, .26), (H2 - .06, .30), (H2 + .10, .06), (H2 + .4, 0), (END, 0))
put(hit, blow(.45, 41, .5, 1.0), FALL, .34)   # he sits down hard
hit = hit + hall(hit, 1.2, 3000, .012) * .16; big = big + hall(big, 1.7, 2600, .02) * .26
def breath(at, g, up, seed): q = np.random.default_rng(seed); t = T_(1.1); b = np.zeros((N, 2)); [put(b, filt(q.standard_normal(len(t)), 'bp', [f, f * 2.3]) * np.minimum(1, t / up) * np.exp(-t * q.uniform(3.4, 5)), at + q.uniform(0, .10), 1, q.uniform(-.9, .9)) for f in q.uniform(380, 950, 24)]; b += hall(b, 1.5, 2600) * .6; return b / rms(b[int(at * SR):int((at + .8) * SR)]) * g
def tone(lo, hi, g): x = filt(r.standard_normal((N, 2)), 'bp', [lo, hi], 1); return x / rms(x) * g
q = np.random.default_rng(6); fire = tone(70, 340, .0060)
for i in range(120): t = T_(.03); f = q.uniform(700, 2600); x = filt(r.standard_normal(len(t)) * np.exp(-t * q.uniform(150, 400)), 'bp', [f * .7, f * 1.6]); put(fire, x / np.abs(x).max(), q.random() * END, .018 * q.random() ** 2, q.uniform(-.8, .8))
V = np.zeros((N, 2)); tobi = np.zeros((N, 2)); nv = lambda x: x / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
for n, k in (('f5t', 'F5'), ('f1t', 'F1'), ('f2t', 'F2'), ('f4t', 'F4')): put(V, filt(nv(rd(H + n + '.wav')), 'hp', 75), C[k], .17)
put(tobi, filt(nv(rd(H + 'f3t.wav')), 'hp', 90), C['F3'], .165); tobi += hall(tobi, 1.4, 3600, .03) * .22; man = np.zeros((N, 2)); put(man, filt(nv(rd(H + 'b1t.wav')), 'hp', 110), C['B1'], .175, -.08); m2 = rd(OP + 'l_chris.wav'); e = np.abs(m2); m2 = m2[np.argmax(e > .1 * e.max()):][:int(2.2 * SR)].copy(); m2 = pitch(m2 / rms(m2), 0); m2[-12000:] *= np.linspace(1, 0, 12000); put(man, m2, L0 - .02, .095, -.08); man += hall(man, 1.5, 3800, .03) * .30
duck = 1 - .0 * tt[:, None]
for h, g in ((S_, .6), (H1, 1), (H2, .6), (K, 1)): duck = duck * (1 - g * .75 * np.clip(1 - np.abs((tt - h - .03) / .10), 0, 1)[:, None])   # everything else makes room for a hit
bed = (lau * .031 + chant * .052 + stamp * .55 + woo * .011 + fire + tone(60, 420, .0035)) * duck + breath(H2 + .10, .020, .09, 1) + breath(K + .16, .024, .12, 2); mix = V + tobi + man + hit * .60 + big * .52 + bed; mix *= mute * np.clip((END - tt) / .05, 0, 1)[:, None]; mix /= np.abs(mix).max() / .84; sf.write(H + 'mix.wav', mix.astype(np.float32), SR)
db = lambda x: round(float(20 * np.log10(rms(x))), 1); part = lambda x, a, b: db(x[int(a * SR):int(b * SR)])
def share(a, b): x = mix[int(a * SR):int(b * SR)].mean(1); F = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); return [round(100 * F[(f >= l) & (f < h)].sum() / F.sum()) for l, h in ((20, 80), (80, 200), (200, 500), (500, 1500), (1500, 5000), (5000, 16000))]
print('share 20-80 | -200 | -500 | -1500 | -5k | up:  stomp', share(S_, S_ + .4), ' hit', share(H1, H1 + .25), ' A', share(A, A + .2), ' K', share(K, K + .25))
F2 = C['F2']
for n, a, b in (('before hit 1', IN - .2, IN - .03), ('hit 1', H1, H1 + .1), ('after it', 8, 10), ('chant', 12, 16), ('chant ear', EAR + .8, EAR + 1.5), ('man', C['B1'], C['B1'] + 2.5), ('laughing', CUT[10], C['F5']), ('voice 5', C['F5'], C['F5'] + 4.5), ('voice 2', F2, F2 + 3.1), ('hit B', B, B + .1), ('hit K', K, K + .1), ('after K', K + 1.2, K + 2), ('whole', 0, END)): print(f'{n:14}{part(mix, a, b)}')
