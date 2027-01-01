# Minimal sound (the owner, 1 Jan 2027: "the background sound is too much and its like a cartoon bro make it minimal"): the voice in front, real people laughing quietly in a real room,
# and only the sounds the story needs: wood that cracks, one landing, one strike that stops in the air. No whooshes, no creaks, no music.
import os, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.realpath(__file__)) + '/audio/'; SR = 48000; r = np.random.default_rng(4)
N1, N2, C1, N3, N4, HIT, END = .30, 1.98, 6.30, 8.74, 10.22, 12.92, 14.0; OPEN = N2 + 3.12; N = int(END * SR); T_ = lambda d: np.arange(int(d * SR)) / SR
filt = lambda x, k, f, o=2: sg.sosfilt(sg.butter(o, f, k, fs=SR, output='sos'), x, axis=0)
def rd(n): x, s = sf.read(H + n + '.wav'); return x if x.ndim == 1 else x.mean(1)
def put(bus, x, at, g=1, pan=0):
    i = int(at * SR); x = x if x.ndim == 2 else np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.414
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i); n > 0 and np.add.at(bus, slice(i, i + n), x[:n] * g)
def hall(x, sec, bright, pre=.018): n = int(sec * SR * 1.5); ir = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / sec)[:, None]; ir[:int(pre * SR)] = 0; ir = filt(filt(ir, 'lp', bright), 'hp', 160); ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([sg.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
def env(pts): t = np.arange(N) / SR; return np.interp(t, [p[0] for p in pts], [p[1] for p in pts])[:, None]
# the people: seven voices, each used several times a little higher or lower, at different moments and places
L = {}
for n in ('will', 'charlie', 'chris', 'liam', 'sarah', 'laura', 'jessica'):
    x = rd('l_' + n); e = np.sqrt(sg.fftconvolve(x ** 2, np.ones(2400) / 2400, 'same').clip(0)); x = x[np.argmax(e > .1 * e.max()):]; L[n] = x / np.sqrt(np.mean(x[:int(3 * SR)] ** 2))
def people(at, copies, spread, seed, young=0):
    q = np.random.default_rng(seed); b = np.zeros((N, 2))
    for c in range(copies):
        for x in L.values():
            k = 2 ** ((q.uniform(-2, 2) + young) / 12); y = np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x); y = np.roll(y, -int(q.uniform(0, .35) * len(y))) if c else y; f = int(.05 * SR); y[:f] *= np.linspace(0, 1, f); put(b, filt(y, 'lp', q.uniform(2200, 6000)), at + q.uniform(0, spread), q.uniform(.5, 1), q.uniform(-.8, .8))
    return b / np.sqrt(np.mean(b[int(max(.2, at + .6) * SR):int((at + 2.4) * SR)] ** 2))
school = people(-.8, 4, .5, 1, 2); school = school * .5 + hall(school, 1.1, 5200) * .9; school *= env([(0, .7), (.1, 1), (N1, 1), (N1 + .25, .55), (N2, .55), (N2 + .9, .32), (N2 + 1.7, .5), (OPEN - .04, .42), (OPEN + .12, 0), (END, 0)])
SH = N3 + .98  # the shadow falls: everybody is silent from here on
arena = people(C1 + .25, 5, .45, 2, -1); arena = arena * .25 + hall(arena, 2.2, 3800, .03) * 1.0; arena *= env([(0, 0), (C1 + .2, 0), (C1 + .7, .55), (C1 + 2.3, .6), (N3 + .3, .75), (SH - .1, .7), (SH + .2, .06), (SH + .6, 0), (END, 0)])
# the rooms themselves: almost nothing, so that it is never dead
def tone(lo, hi, g): x = filt(r.standard_normal((N, 2)), 'bp', [lo, hi], 1); return x / np.sqrt(np.mean(x ** 2)) * g
air = tone(90, 700, .0022) * env([(0, 1), (OPEN, 1), (OPEN + .15, 0), (END, 0)]) + tone(60, 500, .0045) * env([(0, 0), (C1 - .3, 0), (C1 - .1, 1), (END - .36, 1), (END - .33, 0), (END, 0)])
# wood: many tiny breaks close together. Landing and fist: a dull body and a short slap
fx = np.zeros((N, 2))
def crack(at, d, n, g, seed):
    q = np.random.default_rng(seed)
    for i in range(n): u = q.random() ** 1.6; t = T_(.09); f = q.uniform(500, 1900); x = filt(r.standard_normal(len(t)) * np.exp(-t * q.uniform(70, 190)), 'bp', [f * .6, min(f * 2.4, 9000)]); put(fx, x / np.abs(x).max(), at + u * d, g * q.uniform(.25, 1) * (1 - .5 * u), q.uniform(-.3, .3))
    t = T_(.25); put(fx, np.sin(2 * np.pi * 120 * t) * np.exp(-t * 26), at, g * .8)
crack(N2 + .62, .14, 7, .13, 1); crack(N2 + 1.04, .2, 11, .17, 2); crack(OPEN, .34, 26, .24, 3)
def thud(at, f, k, g, slap, hi): t = T_(.5); x = np.sin(2 * np.pi * (f * t + .5 * (1 - np.exp(-t * 50)))) * np.exp(-t * k) * np.minimum(1, t / .002); put(fx, x, at, g); y = filt(r.standard_normal(len(t)) * np.exp(-t * 75), 'bp', [300, hi]); put(fx, y / np.abs(y).max(), at, slap)
thud(C1 + .02, 72, 15, .24, .10, 2600); thud(N4 - .2, 58, 10, .30, .06, 1400); thud(HIT, 52, 7, .55, .22, 2400)  # his feet on the floor; the strike, a push of air and broken stone
q = np.random.default_rng(8)
for i in range(16): u = q.random() ** 1.4; t = T_(.05); f = q.uniform(900, 2600); x = filt(r.standard_normal(len(t)) * np.exp(-t * q.uniform(120, 240)), 'bp', [f * .7, f * 1.8]); put(fx, x / np.abs(x).max(), HIT + .1 + u * .75, .05 * (1 - u) * q.uniform(.4, 1), q.uniform(-.7, .7))
fx = fx + hall(fx, 1.0, 3600) * np.where(np.arange(N) / SR < C1 - .3, .25, .5)[:, None]
# voices: the narrator dry and close, the host through the loudspeakers of the hall
V = np.zeros((N, 2)); host = np.zeros((N, 2)); nv = lambda x: x / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2))
for n, at in (('n1t', N1), ('n2t', N2), ('n3t', N3), ('n4t', N4)): put(V, filt(nv(rd(n)), 'hp', 75), at, .17)
h = filt(nv(rd('c1t')), 'hp', 170); put(host, h, C1, .135); host += hall(host, 1.9, 3200, .07) * .42
bed = school * .028 + arena * .026; mix = V + host + fx + bed + air; t = np.arange(N) / SR; mix *= np.clip((END - .30 - t) / .05, 0, 1)[:, None]; mix /= np.abs(mix).max() / .8; sf.write(H + 'mix.wav', mix, SR)
on = (t > N1) & (t < N2 + 3.4); db = lambda x: round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)), 1); print('voice', db(V[on]), '| laughing under it', db((school * .028)[on]), 'dB')
