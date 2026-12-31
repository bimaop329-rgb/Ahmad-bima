# Sound of the undo story, built like the reference channels (00_BIBLE/study-sound.md): a clear narrator, one long low chord under every scene,
# few but full effects, everything in one room. All times below are story time (cues.json); K turns them into film time.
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
ease = lambda x, a, b: x * (np.minimum(1, np.minimum(T(len(x) / SR)[:len(x)] / a, (len(x) / SR - np.arange(len(x)) / SR) / b)) ** 1.5).reshape(-1, *[1] * (x.ndim - 1))
def room(x, sec, bright, g): n = int(sec * SR * 1.6); ir = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / sec)[:, None]; ir[:int(.012 * SR)] *= .15; ir = filt(filt(ir, 'lp', bright, 1), 'hp', 180, 1); ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([sg.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1) * g
# ---- music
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
# hook: cold and close
chord(-.4, 3.25, (35, 42, 47, 54), .62, 700, (.6, 1.25), .3, .12); chord(1.2, 3.25, (59, 62, 66), .5, 1500, (.1, 1.2), .6, .1); sub(-.1, 3.3, 35, .05)
# breakfast: warm D, a small question on the piano
chord(3.75, 10.4, (38, 45, 50, 54), .5, 900); chord(10.2, 16.2, (35, 42, 47, 50), .5, 850)
for m, a in ((74, 3.95), (69, 4.55), (66, 5.05), (78, 5.7), (76, 7.05), (69, 7.9), (73, 9.1), (74, 10.15), (71, 12.0), (66, 12.9), (69, 13.6), (66, 15.5)): piano(m, a, .05)
# the bus stop and the class: lighter, a little shy
chord(16.2, 21.0, (43, 50, 55, 59), .46, 1000)
for m, a in ((74, 16.4), (71, 17.1), (67, 17.8), (74, 18.5), (79, 19.0)): piano(m, a, .045)
chord(20.9, 23.35, (40, 47, 52, 55), .46, 850); chord(23.2, 25.35, (39, 45, 51, 54), .5, 1000, (.7, 1.2), .3, .15); chord(25.4, 28.4, (38, 45, 50, 57), .46, 900)
for m, a in ((67, 21.1), (64, 21.8), (66, 25.5), (69, 26.1), (74, 26.7), (78, 27.45)): piano(m, a, .05)
# getting careless: a walking pulse in the low strings
chord(28.3, 32.45, (43, 50, 55, 59), .44, 1000); chord(32.4, 36.55, (40, 47, 52, 59), .48, 1000)
def pizz(m, at, g): t = T(.45); f = hz(m); x = sum(np.sin(tau * f * n * t) * np.exp(-t * (9 + 5 * n)) / n for n in range(1, 7)); put(mus, x * np.minimum(1, t / .003), at, g, .15); put(wet, x, at, g * .5)
for i in range(18): pizz((43, 50, 47, 50)[i % 4] if i < 8 else (40, 47, 43, 47)[i % 4], 28.35 + i * .46, .055)
# the empty morning, then the road: one chord that keeps climbing and is cut
chord(36.5, 41.4, (35, 42, 47, 53), .5, 800); [piano(m, a, .045) for m, a in ((71, 36.7), (65, 38.1 + 1.1), (66, 40.1), (59, 41.0))]
chord(41.3, 45.95, (37, 44, 49, 56), .62, 800, (.5, 1.5), .5, .02); chord(43.0, 45.95, (61, 64, 68), .6, 2200, (.1, 1.6), .8, .02); sub(41.4, 45.95, 37, .06)
for i, a in enumerate(np.arange(43.1, 45.9, .43)): t = T(.3); put(mus, np.sin(tau * (46 * t + 1.6 * (1 - np.exp(-t * 26)))) * np.exp(-t * 14), a, .16 + .02 * i)   # his heart
# the second try and the truth: strings open up, the piano tells it
chord(46.75, 47.9, (37, 44), .4, 600, (.3, 1.2), .6, .1); chord(49.2, 53.3, (33, 45, 52, 57), .42, 800, None, 1.2); chord(53.1, 56.4, (35, 42, 50, 54), .5, 900); chord(56.2, 58.95, (38, 45, 54, 57, 62), .52, 1300, (.75, 1.1)); chord(58.7, 61.3, (43, 50, 55, 59, 66), .56, 1500, (.8, 1.15)); chord(61.1, 62.7, (45, 52, 57, 61, 64), .52, 1400)
for m, a in ((69, 50.2), (72, 51.0), (66, 53.2), (71, 54.1), (69, 55.3), (74, 56.35), (78, 56.95), (81, 57.35), (78, 58.1), (74, 58.7), (71, 59.15), (74, 59.6), (79, 60.1), (83, 60.5), (81, 61.35), (76, 61.9), (73, 62.25)): piano(m, a, .075, 3.6)
# the next day: home again
chord(62.55, 65.7, (38, 45, 50, 57), .48, 1000); chord(65.5, 68.2, (43, 50, 55, 59), .48, 1000); chord(68.0, 71, (38, 45, 50, 54, 62), .52, 1300)
for m, a in ((74, 62.6), (69, 63.3), (66, 63.9), (71, 65.7), (74, 66.5), (76, 67.5), (78, 68.85), (81, 69.2), (86, 69.6), (62, 69.6)): piano(m, a, .065, 3.4)
# ---- effects: each one has a click, a body and a tail
def boom(at, g, f=48): t = T(1.5); x = np.sin(tau * (f * t + 2.2 * (1 - np.exp(-t * 16)))) * np.exp(-t * 3.6) + .25 * filt(r.standard_normal(len(t)) * np.exp(-t * 30), 'lp', 900); put(fx, x * np.minimum(1, t / .002), at, g); put(wet, x, at, g * .35)
def snap(at, lo, hi, k, g, pan=0, tail=.3): t = T(.35); x = filt(r.standard_normal(len(t)) * np.exp(-t * k), 'bp', [lo, hi]); x /= np.abs(x).max(); put(fx, x, at, g, pan); put(wet, x, at, g * tail, pan)
def body(at, f, k, g, pan=0): t = T(.6); x = (np.sin(tau * f * t + 1.1 * (1 - np.exp(-t * 60)) * tau) + .4 * np.sin(tau * f * 2.3 * t)) * np.exp(-t * k) * np.minimum(1, t / .0015); put(fx, x, at, g, pan)
def button(at, g=1, real=True): snap(at, 1500, 7000, 130, .17 * g); body(at, 170, 34, .2 * g); snap(at + .11, 2200, 8000, 220, .07 * g); real and boom(at + .01, .3 * g, 44)
def whoosh(at, d, g, lo=350, hi=4200, peak=.6): x = noise(d, lo, hi); t = np.linspace(0, 1, len(x)); e = np.where(t < peak, (t / peak) ** 2.4, ((1 - t) / (1 - peak)) ** 1.7); put(fx, x * e[:, None], at, g); put(wet, x * e[:, None], at, g * .25)
def rewind(a, b, g=.34):  # the last seconds pulled backwards: rising air and a rising note, cut off dead
    d = (b - a) / K; t = T(d); u = t / d; x = noise(d, 300, 6000) * (u ** 2.6)[:, None]; put(fx, x, a, g); w = np.sin(tau * np.cumsum(120 * 2 ** (3.2 * u ** 1.4)) / SR) * u ** 2; put(fx, w, a, g * .42); put(fx, w * np.sign(np.sin(tau * 21 * t)), a, g * .12)
def step(at, g, pan=0, hard=1): body(at, 92, 40, .11 * g, pan); snap(at, 500, 3200, 95, .055 * g * hard, pan, .15)
def cup(at, g, f=1900): t = T(.7); x = sum(np.sin(tau * f * m * t) * np.exp(-t * (9 + 6 * i)) / (i + 1.3) for i, m in enumerate((1, 1.47, 2.09, 2.9))); put(fx, x * np.minimum(1, t / .001), at, g); put(wet, x, at, g * .4)
def air(a, b, lo, hi, g): put(fx, ease(noise((b - a) / K, lo, hi, .9), .25, .25), a, g)
def bird(at, g=.03, f=3300): 
    p = r.uniform(-.7, .7)
    for i in range(3): t = T(.09); x = np.sin(tau * np.cumsum((f + 260 * i) * (1 + .16 * np.sin(np.pi * t / .09))) / SR) * np.hanning(len(t)); put(fx, x, at + i * .13, g, p); put(wet, x, at + i * .13, g, p)
def horn(at, d, g):
    t = T(d); x = sum(sg.sawtooth(tau * f * t) for f in (185, 233, 277)); x = filt(x, 'lp', 1500) + filt(x, 'bp', [500, 1100]) * .6; x = ease(x / np.abs(x).max(), .03, .09); put(fx, x, at, g); put(wet, x, at, g * .5)
def engine(a, b, g0, g1, f=33):
    d = (b - a) / K; t = T(d); u = t / d; p = np.cumsum(f * (1 + .35 * u)) / SR; x = filt(sg.sawtooth(tau * p) + .7 * sg.sawtooth(tau * p * 1.5), 'lp', 260) ; y = noise(d, 60, 700); put(fx, (x[:, None] * .35 + y * .6) * (g0 + (g1 - g0) * u[:, None] ** 1.6), a)
def laugh(at, n, f, g, pan):  # children, a few metres away
    for i in range(n): t = T(.12); p = f * (1.12 - .03 * i) * (1 - .12 * t / .12); x = sg.sawtooth(tau * np.cumsum(p) / SR) * np.hanning(len(t)); x = filt(x, 'bp', [650, 1250]) + .7 * filt(x, 'bp', [2300, 3100]) + .12 * filt(r.standard_normal(len(t)) * np.hanning(len(t)), 'bp', [1500, 5000]); put(fx, x, at + i * .175, g * (1 - .06 * i), pan); put(wet, x, at + i * .175, g * .6, pan)
air(-.2, 3.35, 80, 900, .05); air(3.7, 16.3, 120, 1400, .016); air(16.3, 21, 150, 2400, .030); air(20.9, 28.35, 150, 1500, .018); air(28.3, 36.55, 150, 2400, .030); air(36.5, 41.35, 120, 1400, .016); air(41.3, 45.95, 100, 1800, .034); air(46.6, 56.35, 130, 2200, .026); air(56.3, 57.3, 120, 1400, .016); air(57.2, 62.55, 130, 2200, .024); air(62.5, 71, 120, 1400, .016); air(58.0, 58.98, 1500, 9000, .07)
[bird(a) for a in (16.9, 18.0, 28.9, 33.0, 41.8, 57.5, 59.8, 61.9)]
engine(-.1, 3.32, .10, .34); horn(2.45, .75, .15); [button(x, .75, False) for x in (1.6, 1.95, 2.25)]; rewind(3.3, 3.72); boom(3.72, .26)
body(Q['give'], 240, 30, .13); cup(Q['give'], .02, 2600); cup(Q['spill'] + .16, .06); whoosh(8.72, .35, .10); rewind(9.15, 9.55, .2)
whoosh(13.1, .45, .06); cup(Q['kettle'], .045, 780); body(Q['kettle'], 260, 26, .12); body(Q['elbow'], 130, 24, .26); snap(Q['elbow'], 300, 2200, 60, .09)
[step(a, .8, -.3 + .3 * i) for i, a in enumerate(np.arange(16.6, 18.2, .55))]; whoosh(18.5, .28, .04)
laugh(19.42, 5, 330, .10, -.5); laugh(19.55, 4, 255, .09, .1); laugh(19.75, 4, 380, .07, .6); laugh(23.32, 5, 330, .10, -.5); laugh(23.42, 4, 255, .08, .55); laugh(23.55, 4, 380, .07, .1)
for k, a, b in (('undo1', 25.0, 25.42), ('undo2', 32.05, 32.52), ('undo3', 38.6, 39.02)): button(Q[k]); rewind(a, b); body(b, 110, 20, .12)
body(Q['bump'], 105, 18, .3); snap(Q['bump'], 300, 2500, 50, .12); [(body(Q['bump'] + .64 + i * .075, 150 + i * 22, 36, .12, .1 * i), snap(Q['bump'] + .64 + i * .075, 500, 3500, 80, .06, .1 * i)) for i in range(4)]
whoosh(Q['juice'] - .06, .3, .09, 700, 6000, .3); snap(Q['juice'], 400, 2600, 40, .07)
[step(a, .9) for a in np.arange(41.7, 42.95, .52)]; engine(42.9, 45.95, .10, .5); horn(43.15, .8, .18); [button(x, .9, False) for x in (Q['clickB'], 44.72, 44.95)]; horn(45.3, .55, .2)
for a in (46.75, 47.2): step(a, .9)
whoosh(Q['grab'] - .12, .3, .22); body(Q['grab'], 95, 14, .34); snap(Q['grab'], 250, 2600, 45, .16)
d = 2.0; x = noise(d, 45, 1500); e = np.exp(-((T(d) - .85) / .30) ** 2); put(fx, x * e[:, None], (Q['truck'] / K - .67) , .95, film=True); put(wet, x * e[:, None], (Q['truck'] / K - .67), .2, film=True); boom(Q['truck'] - .05, .4, 40); horn(Q['truck'] - .1, .35, .09)
body(Q['open'], 300, 30, .05); cup(56.5, .03, 780); body(56.5, 260, 26, .08); cup(Q['kettle2'], .045, 780); body(Q['kettle2'], 260, 26, .12); body(Q['elbow2'], 130, 24, .26); snap(Q['elbow2'], 300, 2200, 60, .09); laugh(69.15, 3, 150, .035, .3)
# ---- voice in the room, everything else steps back a little while someone speaks
for k, a in Q['say'].items(): x, sr = sf.read(f'{D}{k}.wav'); assert sr == SR; put(voice, x, a); put(vroom, x, a)
mono = voice[:, 0]; env = np.sqrt(np.convolve(mono ** 2, np.ones(4800) / 4800, 'same')); env = sg.filtfilt(*sg.butter(1, 4 / (SR / 2)), np.clip(env * 14, 0, 1)); rest = (mus * .44 + fx * .8 + room(wet, 1.7, 5200, .34)) * (1 - .34 * env)[:, None]; small = room(vroom, .45, 6000, .055)
n0, n1 = int(Q['black'] / K * SR), int(46.6 / K * SR); rest[n0:n1] = 0; small[n0:n1] = 0; f = int(.003 * SR); rest[n0 - f:n0] *= np.linspace(1, 0, f)[:, None]          # nothing at all
t = np.arange(N) / SR; fade = np.clip((DUR - .03 - t) / .9, 0, 1)[:, None]; x = (np.tanh(rest * 1.1) / 1.1 + voice * 1.0 + small) * fade; sf.write(D + 'mix.wav', x / np.abs(x).max() * .92, SR)
db = lambda v: round(float(20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9)), 1); on = env > .4; print('film', round(DUR, 2), 's | voice', db(mono[on]), 'dB | rest while they speak', db(rest[on].mean(1)), '| music alone', db((mus * .44)[on].mean(1)), '| rest in the gaps', db(rest[~on].mean(1)))
