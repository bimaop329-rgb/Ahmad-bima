import numpy as np, soundfile as sf, json
from scipy import signal
SR = 44100
import json as _j, os as _os
WARP = None
def toNew(x):
    if not WARP: return x
    A = WARP['anchors']
    if x <= A[0][0]: return x - A[0][0] + A[0][1]
    for i in range(len(A) - 1):
        if x <= A[i + 1][0]: k = (x - A[i][0]) / (A[i + 1][0] - A[i][0]); return A[i][1] + k * (A[i + 1][1] - A[i][1])
    return x - A[-1][0] + A[-1][1]
DUR = 55.9
N = int(DUR * SR)
rng = np.random.default_rng(3)
def T(n): return np.arange(n) / SR
def env(n, a=.005, d=.2, curve=4):
    t = T(n); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d, 1e-4)); return e
def place(buf, x, at, g=1.0):
    i = int(toNew(at) * SR); j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf): return
    buf[i:j] += x[:j - i] * g
def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), .99)], 'band'); return signal.lfilter(b, a, x)
def lp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)

# ---------------- SFX ----------------
def whoosh(dur=.35, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); t = T(n)
    lo, hi = bp(x, 250, 1200), bp(x, 1500, 6000); k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (lo * (1 - k) + hi * k) * e * 1.6
def thud(f0=70, dur=.35, g=1):
    n = int(dur * SR); t = T(n); f = f0 * (1 + 1.5 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)
    x += lp(rng.standard_normal(n), 900) * np.exp(-t * 40) * .6
    return x * g
def clang(f0=520, dur=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for k, (r, a, d) in enumerate([(1, 1, 5), (2.76, .6, 7), (5.4, .4, 10), (8.9, .25, 14), (1.5, .5, 6)]):
        x += a * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t * d)
    x += hp(rng.standard_normal(n), 2000) * np.exp(-t * 60) * .8
    return x * .5 + thud(90, dur, .7)[:n]
def pluck(f, dur=.5, bright=.5):
    n = int(dur * SR); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = bright * buf[i % p] + (1 - bright) * .5 * (buf[i % p] + buf[(i + 1) % p]) * .996 if False else .5 * (buf[i % p] + buf[(i + 1) % p]) * .995
    return out
def chime(f=1760, dur=.8):
    n = int(dur * SR); t = T(n)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.01 * t) + .3 * np.sin(2 * np.pi * f * 3 * t)) * np.exp(-t * 6) * np.minimum(1, t / .003) * .5
def sparkle_sfx():
    out = np.zeros(int(.7 * SR))
    for i, f in enumerate([2093, 2637, 3136, 4186]): place(out, chime(f, .5) * .5, i * .05)
    return out
def tick(): n = int(.04 * SR); t = T(n); return hp(rng.standard_normal(n), 3000) * np.exp(-t * 200) * .8 + np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 150) * .4
def pop(f=600):
    n = int(.12 * SR); t = T(n); fr = f * (1 + 2 * t * 10); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 40)
def boing(f=220, dur=.5):
    n = int(dur * SR); t = T(n); fr = f * (1 + .35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)) * (1 + t)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 5) * .6
def tweet():
    out = np.zeros(int(1.2 * SR))
    for i in range(4):
        n = int(.1 * SR); t = T(n); fr = 3200 + 900 * np.sin(2 * np.pi * 30 * t)
        place(out, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / .1) * .25, i * .25)
    return out
def scribble(dur=.18):
    n = int(dur * SR); t = T(n); return bp(rng.standard_normal(n), 1500, 6000) * (0.5 + .5 * np.sin(2 * np.pi * 30 * t)) * np.sin(np.pi * t / dur) * .5
def riser(dur=2.8):
    n = int(dur * SR); t = T(n); f = 200 * (2 ** (t / dur * 2.5))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 + bp(rng.standard_normal(n), 800, 5000) * .3 * (t / dur)
    return x * (t / dur) ** 2
def waves(dur):
    n = int(dur * SR); t = T(n); x = lp(rng.standard_normal(n), 700, 2)
    return x * (0.5 + .5 * np.sin(2 * np.pi * t / 4.5) ** 2) * .5
def heartbeat():
    out = np.zeros(int(.8 * SR)); place(out, thud(55, .3, .8), 0); place(out, thud(50, .3, .6), .22); return out

sfx = np.zeros(N)
def cluck(f=520, n=3):
    out = np.zeros(int(.8 * SR))
    for i in range(n):
        d = .09 if i < n - 1 else .22; m = int(d * SR); t = T(m); fr = f * (1 + .5 * np.sin(np.pi * t / d)) * (1.5 if i == n - 1 else 1); ph = np.cumsum(fr) / SR
        place(out, bp(2 * (ph % 1) - 1, 500, 3500) * np.sin(np.pi * t / d) * .7, i * .13)
    return out
def splash(dur=.5): n = int(dur * SR); t = T(n); return bp(rng.standard_normal(n), 700, 7000) * np.exp(-t * 8) * np.minimum(1, t / .01) * .9
def zap(): n = int(.35 * SR); t = T(n); return bp(np.sign(np.sin(2 * np.pi * 95 * t)) * rng.uniform(.3, 1, n), 600, 6000) * np.exp(-t * 9)
def slide(f0, f1, dur): n = int(dur * SR); t = T(n); f = f0 * (f1 / f0) ** (t / dur); return np.sin(2 * np.pi * np.cumsum(f * (1 + .01 * np.sin(40 * t))) / SR) * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** .5 * .4
def squish(): return bp(rng.standard_normal(int(.25 * SR)), 300, 2200) * np.sin(np.pi * T(int(.25 * SR)) / .25) ** 2 + slide(300, 700, .25)
def birds(dur): 
    out = np.zeros(int(dur * SR)); q = .4
    while q < dur - 1.3: place(out, tweet(), q); q += 2.3 + rng.random() * 2
    return out
def scrub(): return scribble(.2) + bp(rng.standard_normal(int(.2 * SR)), 300, 1500) * .15
S_ = lambda x, at, g: place(sfx, x, at, g)
def crunch(d=.34):
    n = int(d * SR); out = np.zeros(n + 400)
    for i in range(26): m = int((.006 + rng.random() * .016) * SR); place(out, hp(rng.standard_normal(m), 1200) * np.exp(-T(m) * 220) * (1 - i / 34), (i / 26) ** 1.3 * (d - .03), 1.1)
    return out + np.pad(thud(130, .12, .6), (0, max(0, n + 400 - int(.12 * SR))))[:n + 400]
def sizzle(d, hot=1.0): n = int(d * SR); x = hp(rng.standard_normal(n), 3500) * .25; k = (rng.random(n) > 1 - .0009 * hot) * rng.uniform(.5, 1, n); x += signal.fftconvolve(k, hp(rng.standard_normal(500), 1500) * np.exp(-T(500) * 500))[:n] * 1.6; return x * np.minimum(1, T(n) / .06) * np.minimum(1, (d - T(n)) / .12)
def fanfare(g=1):
    out = np.zeros(int(1.3 * SR))
    for q, ms, d in [(0, (67,), .12), (.14, (67,), .12), (.28, (67, 72, 76), .75)]:
        for m in ms: n = int(d * SR); t = T(n); ph = np.cumsum(midi(m) * (1 + .004 * np.sin(33 * t))) / SR; place(out, lp(2 * (ph % 1) - 1, 2600) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .06) * .3 * g, q)
    return out
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def bell(): return chime(1320, .5) + chime(1980, .5) * .6
for w in [2.35, 3.0, 6.5, 9.1, 13.2, 16.45, 21.1, 24.6, 28.2, 30.6, 33.0, 36.8, 40.15, 43.9, 45.9, 49.6, 52.6]: S_(whoosh(.36), w - .2, .4)
S_(sparkle_sfx(), .1, .4); S_(sizzle(1.2, .4), 0, .16); S_(squish(), 1.3, .6); S_(slide(700, 260, .6), 1.6, .35); S_(boing(170, .6), 2.42, .5)
S_(crunch(.22), 4.27, 1.1); S_(thud(60, .4), 4.0, .4); S_(sparkle_sfx(), 3.2, .4)
S_(boing(300, .4), 4.5, .35); S_(pop(700), 4.6, .3); S_(pop(620), 5.95, .45); S_(tick(), 6.1, .5); S_(tick(), 6.25, .5)
S_(fanfare(), 6.7, .4); S_(bell(), 8.24, .35); [S_(tick(), 8.3 + k * .1, .6) for k in range(8)]
S_(thud(80, .3), 9.25, .5); S_(sizzle(4.2, .6), 9.15, .3); S_(sizzle(2.0, 1), 11.3, .3)
[S_(thud(110, .12), 13.02 + k * .1, .4) for k in range(4)]; S_(slide(500, 1400, .25), 14.38, .45)
S_(splash(.4), 15.05, .5); S_(pop(500), 15.76, .4); [S_(pop(900 - k * 70), 15.6 + k * .14, .16) for k in range(5)]
S_(chime(2093, 1.0), 16.5, .25); S_(chime(1568, 1.0), 16.8, .22); S_(slide(900, 200, .6), 17.52, .55)
S_(riser(.95), 18.2, .5); S_(clang(150, 1.0), 19.18, .55); S_(thud(42, .7), 19.18, 1.1); S_(fanfare(1.2), 19.25, .35)
S_(thud(50, .4), 20.24, .6); S_(slide(130, 85, .5), 20.85, .5)
[S_(tick(), 21.15 + k * .1, .7) for k in range(15)]; S_(bell(), 21.35, .3)
S_(whoosh(.35), 23.45, .6); [S_(pop(500 + k * 50), 24.05 + k * .05, .3) for k in range(8)]; S_(sizzle(.7, 2), 24.0, .6)
S_(sizzle(2.0, 3), 24.62, .7); S_(riser(1.1), 25.2, .5); S_(slide(220, 900, .5), 26.45, .4)
S_(pop(380), 27.03, .9); S_(thud(55, .5), 27.04, .9); S_(chime(1568, .7), 27.2, .4); S_(sparkle_sfx(), 27.6, .6)
S_(crunch(), 29.13, 1.0); S_(crunch(.2), 29.4, .5); S_(thud(48, .6), 29.84, 1.0); S_(clang(210, .6), 29.86, .4); S_(sparkle_sfx(), 29.95, .4)
S_(scribble(.3), 31.1, .3); S_(thud(65, .35), 31.92, .9); S_(boing(150, .4), 31.94, .3); S_(thud(65, .35), 34.3, .8); S_(sparkle_sfx(), 34.35, .5)
S_(waves(1.4), 35.25, .6); [S_(pop(420 + k * 60), 35.35 + k * .12, .25) for k in range(9)]; S_(chime(1046, .6), 36.36, .35)
[S_(pop(800 - k * 35), 37.8 + k * .13, .2) for k in range(10)]; S_(squish(), 39.88, .8); S_(slide(500, 160, .5), 39.85, .4)
S_(sizzle(2.8, .5), 40.15, .32); S_(pop(560), 40.55, .4); S_(pop(660), 41.3, .35); S_(chime(1760, .9), 43.0, .3); S_(waves(.8), 43.0, .2)
S_(sizzle(2.1, 3), 43.9, .6); S_(thud(65, .3), 44.3, .6); S_(riser(.9), 44.5, .45); S_(thud(50, .5), 45.36, .9)
[S_(whoosh(.3), 46.0 + k * .16, .3) for k in range(6)]; S_(hp(rng.standard_normal(int(1.3 * SR)), 2500) * np.exp(-T(int(1.3 * SR)) * 2.4), 46.08, .3)
S_(chime(1318, .6), 47.95, .3); S_(crunch(), 48.72, 1.3); S_(thud(60, .4), 48.72, .7)
for q, f in [(50.44, 500), (50.78, 620), (51.1, 760)]: S_(pop(f), q, .7); S_(thud(80, .25), q, .5)
S_(sizzle(.3, 1), 50.46, .4); S_(sizzle(.6, 3), 51.12, .5); S_(crunch(), 51.93, 1.4); S_(crunch(.2), 52.25, .6)
[S_(crunch(.14), 52.75 + k * .27, .3) for k in range(3)]; S_(slide(160, 420, .55), 53.15, .35)
S_(thud(46, .7), 54.0, 1.1); S_(clang(210, .6), 54.02, .4); S_(boing(260, .5), 54.05, .4); S_(fanfare(1.1), 54.3, .4)

# ---------------- music (procedural sea-shanty jig, D minor, 6/8) ----------------
BPM = 132  # dotted-quarter = beat; eighth = 60/BPM/... use eighth duration
E8 = 60 / BPM / 2 * 1.0  # eighth note seconds (6/8 feel)
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def saw_pad(f, dur, g=.2):
    n = int(dur * SR); t = T(n); vib = 1 + .004 * np.sin(2 * np.pi * 5.5 * t)
    ph = np.cumsum(f * vib) / SR; x = 2 * (ph % 1) - 1 + .6 * (2 * ((ph * 1.005) % 1) - 1)
    x = lp(x, 1400); e = np.minimum(1, t / .06) * np.minimum(1, (dur - t) / .08)
    return x * e * g
mel = [62, 65, 69, 67, 65, 64, 62, 64, 65, 64, 62, 61, 62, 65, 69, 72, 70, 69, 67, 65, 64, 62, 61, 62]  # 24 eighths = 4 bars of 6/8
chords = [(50, 57, 62, 65), (48, 55, 60, 64), (46, 53, 58, 62), (45, 52, 57, 61)]
plk_cache = {}
def plk(m, dur):
    k = (m, round(dur, 2))
    if k not in plk_cache: plk_cache[k] = pluck(midi(m), dur)
    return plk_cache[k]
music = np.zeros(N)
def jig(t0, t1, g=1.0, mel_on=True, bass_on=True, pad_on=True, drum=True, mel_g=.55):
    t = t0; i = 0
    while t < t1:
        bar = (i // 6) % 4; ch = chords[bar]
        if bass_on and i % 6 == 0: place(music, plk(ch[0] - 12, E8 * 6) * .7, t, g)
        if pad_on and i % 6 == 0:
            for m in ch[1:]: place(music, saw_pad(midi(m), min(E8 * 6, t1 - t)), t, g * .25)
        if mel_on and i % 3 == 0: place(music, plk(mel[i % 24], E8 * 3) * .8, t, g * mel_g)
        # light percussion: frame drum on 1 and 4
        if drum and i % 6 == 0: place(music, thud(100, .12, .15), t, g)
        t += E8; i += 1
def drone(t0, t1, g=1.0):
    n = int((t1 - t0) * SR); t = T(n)
    x = (np.sin(2 * np.pi * 73.4 * t) + .5 * np.sin(2 * np.pi * 110 * t + 1) + .3 * np.sin(2 * np.pi * 146.8 * t * 1.003)) * (0.7 + .3 * np.sin(2 * np.pi * .3 * t))
    x *= np.minimum(1, t / .4) * np.minimum(1, (t1 - t0 - t) / .4)
    place(music, x * .25, t0, g)
# ---- whimsical comedic underscore (replaces jig) ----
music = np.zeros(N)
BEAT = 60 / 104
def pizz(m, dur=.45, g=1.0):
    k = ('pz', m, round(dur, 2))
    if k not in plk_cache:
        x = pluck(midi(m), dur); n = len(x); t = T(n)
        x = bp(x, 180, 3500) * np.exp(-t * 7) + bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t * 300) * .15
        plk_cache[k] = x / (np.max(np.abs(x)) + 1e-9)
    return plk_cache[k] * g
def glock(m, dur=1.2, g=1.0):
    n = int(dur * SR); t = T(n); f = midi(m)
    x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12))
    return x * np.exp(-t * 3.5) * np.minimum(1, t / .002) * .5 * g
def reed(m, dur=.22, g=1.0):
    n = int(dur * SR); t = T(n); f = midi(m); ph = (f * t) % 1
    x = lp(np.sign(np.sin(2 * np.pi * ph)) * .6 + (2 * ph - 1) * .4, 900)
    return x * np.minimum(1, t / .015) * np.exp(-t * 6) * np.minimum(1, (dur - t) / .03) * .5 * g
def strings(ms, dur, g=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for m in ms:
        for d in (-.004, 0, .005):
            ph = np.cumsum(midi(m) * (1 + d) * (1 + .003 * np.sin(2 * np.pi * 5 * t))) / SR; x += 2 * (ph % 1) - 1
    x = lp(x / (len(ms) * 3), 1100); e = np.minimum(1, t / .5) * np.minimum(1, (dur - t) / .5)
    return x * e * g
# progressions (root, chord tones) in midi
DM = [(38, (62, 65, 69)), (43, (62, 67, 71)), (38, (62, 65, 69)), (45, (61, 64, 67))]   # Dm G Dm A7
DMAJ = [(38, (62, 66, 69)), (43, (62, 67, 71)), (45, (61, 64, 69)), (38, (62, 66, 69))]  # D G A D
motif = [(0, 74), (.5, 77), (1, 81), (2, 79), (2.5, 77), (3, 76)]  # glock line over 1 bar
def playful(t0, t1, prog, g=1.0, glock_on=True, stabs=True):
    t = t0; bar = 0
    while t < t1 - .05:
        root, ch = prog[bar % 4]
        place(music, pizz(root, .5, .9), t, g); place(music, pizz(root + 7, .5, .7), t + 2 * BEAT, g)
        if stabs:
            for bt in (1, 3): 
                for m in ch: place(music, pizz(m - 12, .3, .28), t + bt * BEAT, g)
        if glock_on and bar % 2 == 0:
            for (bt, m) in motif:
                mm = m if prog is DM else m + (1 if m % 12 in (5,) else 0)
                if t + bt * BEAT < t1: place(music, glock(mm, 1.0, .35), t + bt * BEAT, g)
        t += 4 * BEAT; bar += 1
def sneak(t0, t1, g=1.0):
    steps = [38, 38, 41, 40, 39, 38, 36, 37]
    t = t0; i = 0
    while t < t1 - .05:
        place(music, reed(steps[i % 8] + 12, .2, .8), t, g); place(music, pizz(steps[i % 8], .35, .6), t, g)
        t += BEAT * (1 if i % 2 == 0 else 1); i += 1
def harpsi(m, dur=.4, g=1.0):
    k = ('hp', m, round(dur, 2))
    if k not in plk_cache: x = pluck(midi(m), dur) + .5 * pluck(midi(m + 12), dur); x = hp(x, 250) * np.exp(-T(len(x)) * 5); plk_cache[k] = x / np.abs(x).max()
    return plk_cache[k] * g
SX = 60 / 126 / 4                                                            # sixteenth at 126 bpm
COURT = [((60, 64, 67, 72), 48), ((59, 62, 67, 71), 43), ((57, 60, 64, 69), 45), ((57, 60, 65, 69), 41), ((60, 64, 67, 72), 48), ((57, 62, 65, 69), 50), ((59, 62, 65, 67), 43), ((60, 64, 67, 72), 48)]
MINOR = [((60, 63, 67, 72), 48), ((60, 63, 68, 72), 44), ((59, 62, 65, 68), 43), ((59, 62, 67, 71), 43)]
def court(t0, t1, prog, g=1.0, dense=True):                                  # busy little royal harpsichord
    t = t0; i = 0; pat = [0, 2, 1, 3, 2, 1, 3, 2]
    while t < t1 - .03:
        ch, b = prog[(i // 8) % len(prog)]
        if dense or i % 2 == 0: place(music, harpsi(ch[pat[i % 8]] + 12, .3, .34 if i % 4 else .46), t, g)
        if i % 4 == 0: place(music, harpsi(b if i % 8 == 0 else b + 7, .5, .6), t, g); place(music, pizz(b - 12 if i % 8 == 0 else b - 5, .4, .5), t, g)
        t += SX; i += 1
BT = 60 / 112
def kitchen(t0, t1, g=1.0):                                                  # bouncy modern groove: bass, clicks, claps
    t = t0; i = 0; bass = [36, 0, 48, 0, 43, 0, 46, 48, 41, 0, 53, 0, 43, 46, 47, 0]; top = [72, 0, 0, 76, 0, 79, 0, 0, 77, 0, 0, 74, 0, 71, 0, 0]
    while t < t1 - .03:
        if bass[i % 16]: place(music, pizz(bass[i % 16], .35, 1.0), t, g)
        if top[i % 16]: place(music, glock(top[i % 16], .5, .22), t, g)
        if i % 4 == 0: place(music, thud(62, .18, .4), t, g)
        if i % 4 == 2: place(music, bp(rng.standard_normal(2600), 900, 4500) * np.exp(-T(2600) * 55) * .5, t, g)
        place(music, hp(rng.standard_normal(700), 6000) * np.exp(-T(700) * 260) * .16, t + BT / 4, g)
        t += BT / 2; i += 1
kitchen(0, 6.45, .95); court(6.55, 13.2, COURT, .9); court(14.75, 18.1, MINOR, .75, False)
court(19.9, 26.4, MINOR, 1.0)                                                # panic
court(27.04, 29.6, COURT, 1.0); court(30.6, 32.9, COURT, .7, False)
kitchen(33.0, 39.4, .9); kitchen(40.15, 45.3, .85); kitchen(45.95, 48.6, 1.0); kitchen(49.6, 51.85, 1.0); court(52.6, 53.95, COURT, .7, False); court(54.3, 55.45, COURT, 1.0)
for m in (60, 64, 67, 72): place(music, harpsi(m, .9, .5), 55.45)
music = lp(music, 6000)

# ---------------- VO + mix ----------------
vo, vsr = sf.read('audio/vo.wav')
if vo.ndim > 1: vo = vo.mean(1)
vo = signal.resample_poly(vo, SR, vsr)
vo = hp(vo, 90)
# gentle compression
envv = np.abs(signal.hilbert(vo)); envv = lp(envv, 20)
gain = np.where(envv > .15, (.15 / np.maximum(envv, 1e-6)) ** .4, 1.0); vo = vo * gain
vo = vo / np.max(np.abs(vo)) * .9
VO = np.zeros(N); VO[:min(N, len(vo))] = vo[:N]
# duck music under VO
venv = lp(np.abs(VO), 6); vtrack = np.clip(venv / .05, 0, 1)
duck = 1 - .55 * vtrack
mixL = VO * 1.0 + music * .22 * duck + sfx * .7
mixR = mixL.copy()
out = np.stack([mixL, mixR], 1)
fade = np.ones(N); fl = int(.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); out *= fade[:, None]
pk = np.max(np.abs(out)); out = out / pk * .89
sf.write('audio/mix.wav', out, SR)
print('done', out.shape, 'rms dB', 20 * np.log10(np.sqrt(np.mean(out ** 2))))
