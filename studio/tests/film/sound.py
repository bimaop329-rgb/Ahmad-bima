# The sound of the whole film: voices in front, real recorded people and things, quiet places, a little music only where the story is quiet (D-046). No whooshes, no cartoon noises.
# Reads timeline.json (times), audio/ (voices), ../../sounds/real (CC0 recordings), ../opening and ../fight audio/mix.wav.   kit python sound.py [from to] -> audio/film.wav
import os, sys, json, math, re, numpy as np, soundfile as sf, scipy.signal as sg, functools, subprocess
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.realpath(H + '../../sounds/real') + '/'; SR = 48000; sys.path.insert(0, os.path.realpath(H + '../../sounds')); import punch as PU, laughs as LA; D = json.load(open(H + 'timeline.json')); END = D['end'] + .6; N = int(END * SR)
F4 = np.float32; rng = np.random.default_rng(7); T_ = lambda d: np.arange(int(d * SR)) / SR
filt = lambda x, k, f, o=2: sg.sosfilt(sg.butter(o, f, k, fs=SR, output='sos'), x, axis=0)
rms = lambda x: float(np.sqrt(np.mean(np.square(x)))) + 1e-9; dB = lambda v: 10 ** (v / 20)
def loud(x): m = np.abs(x).max(); y = x[np.abs(x).max(1) > .06 * m] if x.ndim == 2 else x[np.abs(x) > .06 * m]; return rms(y)   # level of the parts that sound
voice, people, things, beds, tune = (np.zeros((N, 2), F4) for _ in range(5))
def put(bus, x, at, g=1, pan=0):
    i = int(at * SR); x = x if x.ndim == 2 else np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.414
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: bus[i:i + n] += (x[:n] * g).astype(F4)
# single laughs: clean recordings in place of the old ones, which had no high tones (the owner heard a radio). Max = m1 m2 m7, mom = w2 w4 w5
AS = dict(m7=('teen_b6', 0, -1.5), m1=('teen_b6', 3.0, -1.5), m2=('teen_b2', 0, -1), m3=('teen_b7', 0, 0), w2=('teen_g8', 0, -2), w4=('teen_g9', 0, -2), w5=('teen_g13', 0, -2))
@functools.lru_cache(None)
def real(n):
    n, cut, st = AS.get(n, (n, 0, 0)); p = subprocess.run(['ffmpeg', '-v', 'error', '-i', R + n + ('.mp3' if os.path.exists(R + n + '.mp3') else '.ogg'), '-f', 'f32le', '-ar', '48000', '-ac', '2', '-'], capture_output=True, check=True).stdout; x = np.frombuffer(p, F4).reshape(-1, 2).astype(float)[int(cut * SR):]; x = pitch(x, st) if st else x; return x / loud(x)
@functools.lru_cache(None)
def ir(sec, bright): n = int(sec * SR * 1.3); q = np.random.default_rng(3); h = q.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / sec)[:, None]; h[:int(.014 * SR)] = 0; h = filt(filt(h, 'lp', bright), 'hp', 180); return h / np.sqrt((h ** 2).sum(0))
def hall(x, sec, bright, wet):
    x = x if x.ndim == 2 else np.stack([x, x], 1); h = ir(sec, bright); y = np.concatenate([x, np.zeros((len(h), 2))]); return y + wet * np.stack([sg.fftconvolve(np.append(x[:, c], 0), h[:, c])[:len(y)] for c in (0, 1)], 1)
pitch = lambda x, st: np.stack([np.interp(np.arange(0, len(x) - 1, 2 ** (st / 12)), np.arange(len(x)), x[:, c]) for c in range(x.shape[1])], 1)
def fade(x, a=.01, b=.05): x = x.copy(); i, j = max(1, int(a * SR)), max(1, int(b * SR)); i, j = min(i, len(x)), min(j, len(x)); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-j:] *= np.linspace(1, 0, j)[:, None]; return x
# places: reverb time, brightness, how much
ROOM = dict(dry=None, room=(.35, 5200, .10), hallway=(.8, 4200, .22), hall=(1.3, 4600, .30), tent=(1.1, 3600, .24), arena=(1.9, 3600, .34), out=None, bus=(.25, 3600, .08), far=(1.6, 2200, .8))
# ---- where are we: shot numbers -> place
SHOT = {}; [SHOT.setdefault(s['n'], s) for s in D['shots'] if s['n']]
def s_(n): return SHOT[n]['s']
def e_(n): return SHOT[n]['e']
ALLW = [(w['s'], re.sub(r'[^a-z0-9]', '', w['w'].lower())) for l in D['lines'] for w in l['words']]
def w_(n, word, k=1):   # when this word is spoken inside shot n
    q = [t for t, w in ALLW if s_(n) - .1 <= t < e_(n) + .1 and w == word.lower()]; assert len(q) >= k, (n, word); return q[k - 1]
def place(n):
    for a, b, p in ((201, 203, 'room'), (204, 212, 'out'), (301, 309, 'room'), (310, 311, 'bus'), (312, 313, 'out'), (314, 314, 'hall'), (315, 316, 'hallway'), (317, 317, 'bus'), (401, 402, 'hallway'), (403, 405, 'room'), (416, 416, 'room'), (406, 419, 'hall'), (501, 510, 'room'), (601, 605, 'out'), (606, 606, 'room'), (607, 615, 'tent'), (701, 701, 'out'), (702, 703, 'room'), (704, 704, 'bus'), (705, 710, 'tent'), (716, 716, 'tent'), (711, 711, 'room'), (801, 816, 'room'), (901, 901, 'room'), (902, 902, 'out'), (903, 907, 'out'), (908, 908, 'hallway'), (1001, 1009, 'hall'), (1101, 1806, 'arena'), (1807, 1816, 'room'), (1817, 1818, 'arena'), (1901, 2031, 'room')):
        if a <= n <= b: return p
    return 'dry'
def at_shot(t): return next((s for s in D['shots'] if s['s'] <= t < s['e']), D['shots'][-1])
VO = .17   # level of a voice
def snd(at, name, db, a=0, d=None, st=0, pan=0, lp=None, hp=None, fin=.005, fout=.12, where=None, bus=None):   # one real recording: db against the voice, a = begin inside it, d = length, st = half tones
    x = real(name)[int(a * SR):int((a + d) * SR) if d else None]; x = pitch(x, st) if st else x; x = filt(x, 'lp', lp) if lp else x; x = filt(x, 'hp', hp) if hp else x; x = fade(x, fin, fout); q = ROOM[where or (place(at_shot(at)['n']) if at_shot(at)['n'] else 'dry')]; x = hall(x, *q) if q else x
    if pan: x = x * np.array([np.sqrt((1 - pan)), np.sqrt((1 + pan))])
    put(things if bus is None else bus, x, at, VO * dB(db))
KIND = dict(kids=(['kids1', 'kids2', 'kids3', 'aud6', 'small_laugh'], (0, 3)), laugh=(['aud5', 'aud6', 'aud7', 'aud8', 'aud9', 'aud10'], (-1.5, 1.5)), bus=(['kids2', 'small_laugh', 'aud8'], (0, 3)), few=(['m1', 'm3', 'm7', 'w3', 'small_laugh'], (-1, 1)), clap=([], (0, 0)), clapkids=([], (0, 0)), fewclap=([], (0, 0)), cheer=(['cheer1', 'cheer2', 'cheer3', 'cheer6', 'cheer7'], (-1.5, 1.5)), awe=(['gasp2', 'gasp3'], (-2, 1)), murmur=(['murmur', 'murmur2'], (-2, 1)))
CLAP = dict(clap=(320, .09, 1.), clapkids=(46, .3, 1.08), fewclap=(7, .6, .95)); import claps as CL
FOLK = dict(kids=(22, 0, .5), laugh=(38, -.6, .5), bus=(9, .4, .5), few=(4, -4, 0))   # laughing: how many people, half tones, how many girls
# the owner, 2 Jan 2027: "I don't want to hear any background noise while they are fighting [...] The crowd should not shout. They should just be in awe": from the first blow of scene 13 to his fall, and in the last round, only fists, feet, stone, breath and voices
def crowd(kind, a, b, db, up=.25, down=.45, copies=3, where=None, seed=0, swell=1, lp=None):   # many people out of several recordings, each at another place and height; from a to b
    a, b = float(a), float(b)
    if quiet(a): return
    q = np.random.default_rng(int(a * 10) + seed); files, (lo, hi) = KIND[kind]; n = int((b - a) * SR); x = np.zeros((n, 2))
    if kind in FOLK: m, deep, girls = FOLK[kind]; x = LA.group(max(2, round(m * min(1, .3 + .25 * copies))), b - a + .02, int(a * 10) + seed, start=min(1.6, up * 2), near=.75 if kind in ('bus', 'few') else .4, deep=deep, girls=girls)[:n]; files = []
    if kind in CLAP: m, near, k = CLAP[kind]; files = []; x = CL.group(round(m * (.5 + copies / 6)), b - a, int(a * 10) + seed, build=max(.15, up * 1.6), near=near, slow=k)[:n]   # every person claps with his own hands, see sounds/claps.py
    for f in files:
        for c in range(copies):
            y = pitch(real(f), q.uniform(lo, hi)); y = filt(y, 'lp', q.uniform(3800, 11000)); y = y[:, ::-1] if q.random() < .5 else y; t = -int(q.uniform(0, .5) * min(len(y), SR * 3)); pan = q.uniform(-.6, .6); y = fade(y * np.array([1 - max(0, pan), 1 + min(0, pan)]), .12, .2)
            while t < n: i = max(0, t); j = min(n, t + len(y)); x[i:j] += y[i - t:j - t] * q.uniform(.5, 1); t += int(len(y) * .88)
    t = np.arange(n) / SR; L = b - a; v = np.interp(t, [0, up, max(up, L * .5), L - min(down, L * .9), L], [0, 1, swell, swell, 0]); w = ROOM[where or place(at_shot(a + .05)['n'])]; x = x / rms(x); x = filt(x, 'lp', lp) if lp else x; x = x * v[:, None]; x = hall(x, *w) if w else x; put(people, x, a, VO * dB(db))
# ---- made sounds: only weight, stone and blows (the same recipe as in tests/fight, liked by the owner) and hearts
def blow(at, big, db, seed=1, slap=1., low=1., pan=0):   # sounds/punch.py: cloth, a real boxing recording, a real slap, a falling boom
    put(things, PU.punch(min(1, big), seed, slap), at - PU.LEAD, dB(db - .5))
def guard(at, db, seed=1, big=.6): put(things, PU.block(seed, big), at - PU.LEAD, dB(db))   # a blow into arms
def swing(at, db, seed=1): x = PU.air(seed, .26, 220, 1500); put(things, hall(x, 1.2, 2600, .12), at - .24, dB(db))   # a fist that hits nothing
def block(q, size): t = T_(.16); f = q.uniform(520, 900) / size; x = sum(filt(q.standard_normal(len(t)) * np.exp(-t * q.uniform(70, 150)), 'bp', [f * m * .86, min(f * m * 1.16, 11000)]) * a for m, a in ((1, 1), (1.73, .7), (2.6, .5), (4.1, .25))); return x / np.abs(x).max()
def stone(at, db, n=18, seed=1, last=1.1, boom=1., tail=1.):
    q = np.random.default_rng(seed); bus = np.zeros((int((last + 2.6) * SR), 2)); g = 1
    def p(x, t, v, pan=0): i = int(t * SR); m = min(len(x), len(bus) - i); bus[i:i + m] += np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1)[:m] * 1.414 * v
    for d in (0, .012, .027, .058): t = T_(.14); x = filt(q.standard_normal(len(t)), 'bp', [380, 6500]) * np.exp(-t * q.uniform(55, 110)) * np.minimum(1, t / .0004); p(x / np.abs(x).max(), d, .8 * q.uniform(.5, 1), q.uniform(-.25, .25))
    t = T_(1.0); p(np.sin(2 * np.pi * (40 * t + 1.3 * (1 - np.exp(-t * 22)))) * np.exp(-t * 6.5) * np.minimum(1, t / .003), 0, .42 * boom); y = filt(q.standard_normal(len(t)), 'bp', [45, 210]) * np.exp(-t * 7); p(y / np.abs(y).max(), 0, .34 * boom)
    for i in range(n): u = .30 + (last - .30) * q.random() ** 1.2; s = q.uniform(.45, 1.9); v = .30 * tail * q.uniform(.25, 1) * (1.25 - .75 * u / last) * min(1.4, s); p(block(q, s), u, v, q.uniform(-.7, .7)); q.random() < .6 and p(block(q, s), u + q.uniform(.07, .16), v * .38, q.uniform(-.7, .7))
    put(things, hall(bus, 1.7, 2600, .2), at, dB(db)); tail > .5 and snd(at + .05, 'rubble', db + 8, a=.9, d=1.6, lp=5000, fin=.15, fout=1.0, where='arena')
def thud(at, db, f=66, k=12, slap=.4, hi=2400): t = T_(.6); x = np.sin(2 * np.pi * (f * t + .5 * (1 - np.exp(-t * 50)))) * np.exp(-t * k) * np.minimum(1, t / .002); y = filt(rng.standard_normal(len(t)) * np.exp(-t * 75), 'bp', [200, hi]); x = x + slap * y / np.abs(y).max(); q = ROOM[place(at_shot(at)['n'])]; put(things, hall(x, *q) if q else x, at, dB(db))
def lub(at, db, f=52):   # one heartbeat, felt more than heard
    for d, g in ((0, 1), (.20, .7)): t = T_(.22); x = np.sin(2 * np.pi * (f * t + .4 * (1 - np.exp(-t * 40)))) * np.exp(-t * 19) * np.minimum(1, t / .006); x = x + .25 * np.sin(2 * np.pi * 2.1 * f * t) * np.exp(-t * 30); put(things, x, at + d, g * dB(db))
def hearts(a, b, bpm, db, rough=0, f=52):
    if any(x <= a < y for x, y in HUSH): return
    q = np.random.default_rng(int(a)); t = a
    while t < b - .25: lub(t, db, f); t += 60 / bpm * (1 + rough * q.uniform(-.45, .7))
def beep(at, db=-26, f=880): t = T_(.11); put(things, hall(np.sin(2 * np.pi * f * t) * np.minimum(1, t / .006) * np.minimum(1, (.11 - t) / .03), .4, 4200, .12), at, dB(db))
def clink(at, db, f=2300): t = T_(.35); put(things, hall(sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) * a for m, k, a in ((1, 26, 1), (2.32, 38, .5), (3.9, 60, .3))), .35, 5200, .1), at, dB(db))
def zap(at, db, d=.35, seed=1, far=0):   # lightning: small dry cracks close together, no electric toy
    q = np.random.default_rng(seed); t = T_(d + .1); x = np.zeros(len(t)); n = int(70 * d)
    for _ in range(n): i = int(q.random() ** 1.3 * d * SR); m = int(q.uniform(.0008, .006) * SR); m = min(m, len(x) - i); x[i:i + m] += q.standard_normal(m) * np.exp(-np.arange(m) / m * 4) * q.uniform(.2, 1)
    x = filt(x, 'bp', [700, 9500 - 5000 * far]) + .25 * filt(x, 'bp', [180, 700]); put(things, hall(x / np.abs(x).max(), 1.5, 4200 - 1800 * far, .16 + .3 * far), at, dB(db))
def hum(a, b, db): n = int((b - a) * SR); t = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f * t + p) * (1 + .35 * np.sin(2 * np.pi * w * t + p)) for f, w, p in ((55, .31, 0), (82.6, .23, 1), (110.4, .41, 2), (165, .37, 3))); x = np.stack([x, np.roll(x, 260)], 1); put(beds, fade(x / rms(x), 1.2, .15), a, VO * dB(db))
def steps(a, b, gap, db, name='steps_wood', st=0, heavy=0):
    t, i = a, 0; x = real(name); m = np.abs(x).max(1); m = sg.fftconvolve(m, np.ones(960) / 960, 'same'); pk, _ = sg.find_peaks(m, height=m.max() * .35, distance=int(.25 * SR))
    while t < b: p = pk[i % len(pk)]; y = fade(pitch(x[max(0, p - 2400):p + 9000], st), .004, .08); q = ROOM[place(at_shot(t)['n'])]; put(things, hall(y, *q) if q else y, t - .05, VO * dB(db)); heavy and thud(t, heavy, 52, 11, .2, 900); i += 1; t += gap
# ---- a quiet place under everything
def bed(a, b, lo, hi, db, seed=1): n = int((b - a) * SR); q = np.random.default_rng(seed); x = filt(q.standard_normal((n, 2)), 'bp', [lo, hi], 1); put(beds, fade(x / rms(x), .08, .12), a, VO * dB(db))
def loop(a, b, name, db, lp=None, hp=None, fin=.15, fout=.3, st=0):
    x = real(name); x = pitch(x, st) if st else x; x = filt(x, 'lp', lp) if lp else x; x = filt(x, 'hp', hp) if hp else x; n = int((b - a) * SR); c = int(.4 * SR); y = np.zeros((n + len(x), 2)); i = 0; p = fade(x, .4, .4)
    while i < n: y[i:i + len(p)] += p; i += len(p) - c
    put(beds, fade(y[:n], fin, fout), a, VO * dB(db))
for s in D['shots']:
    if not s['n']: continue
    p = place(s['n']); a, b = s['s'] - .04, s['e'] + .04
    if p in ('room', 'hallway'): bed(a, b, 60, 520, -37, s['n'])
    if p == 'hall': bed(a, b, 60, 700, -34, s['n'])
    if p == 'tent': bed(a, b, 60, 600, -34, s['n'])
    if p == 'arena': bed(a, b, 50, 380, -31, s['n'])
def scene(n, bus=beds): k = D['scenes']; return k[str(n)], k.get(str(n + 1), D['end'])
def span(a, b): return s_(a), e_(b)
# birds and wind where we are outside; the engine in the bus
for a, b in ((204, 211), (601, 605), (902, 902), (903, 907)): x, y = span(a, b); loop(x, y, 'birds', -25, hp=1400); bed(x, y, 120, 900, -38, a)
for a, b in ((301, 309), (801, 806), (901, 901)): x, y = span(a, b); loop(x, y, 'birds', -37, lp=3200, hp=1200)
for a, b in ((317, 311), (704, 704)): x, y = span(a, b); loop(x, y, 'bus2', -22, lp=900)
loop(*span(312, 313), 'murmur', -27, lp=3000)
for a, b in ((1402, 1710), (1101, 1101), (1103, 1327), (1801, 1806)): x, y = span(a, b); loop(x, y, 'fire', -33, lp=5000)
# ---------------------------------------------------------------- what happens, shot by shot
FAST = {int(k): (v if isinstance(v, list) else [v, 0]) for k, v in json.load(open(H + 'speed.json')).items()}
class Sh(float):   # the begin of a shot that runs faster than it was built (speed.json): + seconds of the built shot gives the film time
    def __add__(s, x): v, o = FAST.get(s.n, (1, 0)); return float(s) + (x - o) / v
def S(n): q = Sh(s_(n)); q.n = n; return q
QUIET = [(S(1301) - .2, S(1501)), (S(1601) - .02, S(1701) - .05)]; HUSH = [(S(1201), S(1501)), (S(1601) - .02, S(1607) + 1.2)]; quiet = lambda t: any(x <= float(t) < y for x, y in QUIET)
E, W = e_, w_
# 2 the garden
snd(S(201) + .25, 'exhale', -17, a=1.2, lp=5000); snd(S(202) + .5, 'rustle', -20, d=.8, lp=3600, fout=.3); snd(S(203) + 1.05, 'door_open', -18, a=.75, d=.9); steps(S(203) + .1, S(203) + .9, .46, -20)
steps(S(204) + .3, S(204) + 2.6, .52, -17, 'grass_walk'); clink(S(205) + .35, -27, 1500); clink(S(206) + .2, -29, 1480); snd(S(206) + .5, 'gasp_m', -24, d=.35, st=2, lp=3500)
snd(W(207, 'ha') - .10, 'm7', -7, d=1.1, fout=.4); snd(S(212) + .1, 'm7', -12, a=.9, d=2.0, fout=.6)
clink(S(209) + .55, -25, 1380); thud(S(210) + .45, -15, 54, 10, .5, 1500); clink(S(210) + .47, -19, 1200); clink(S(210) + .62, -25, 1650); snd(S(210) + .75, 'fall', -14); snd(S(210) + .75, 'grass_walk', -15, a=5.2, d=.5)
# 3 the brother who laughs
steps(S(301) + .5, S(301) + 3.3, .62, -19); clink(S(302) + .5, -27, 2700); snd(W(302, 'laughs') - .2, 'm2', -7); snd(S(303) + 1.15, 'm1', -9, d=.9, fout=.3); clink(S(305) + .6, -30, 1900)
snd(S(306) + .35, 'chuckle', -19, st=4, lp=2400, d=1.6); steps(W(307, 'leaves') - .2, E(307) - .3, .40, -18); snd(E(307) - .45, 'door_shut', -14)
crowd('bus', E(310) - .55, E(311), -11, up=.2, down=.5); crowd('bus', W(317, 'bus'), E(317), -24, up=.6, down=.6)
crowd('laugh', W(312, 'chicken') + .35, E(313), -11, up=.5, down=.3, where='out'); snd(S(313) + .2, 'chuckle', -13, st=-3)
crowd('clapkids', W(314, 'clap') - .15, E(314) + .1, -15, up=.25, down=.6, where='far'); steps(S(315) + .2, S(315) + 1.6, .55, -22); snd(S(316) + .12, 'door', -9)
# 4 the barbell
steps(S(401) + .2, E(401) - 2.0, .85, -18, 'steps_stair'); snd(E(401) - 1.6, 'exhale', -12, a=1.3, st=2); snd(S(402) + .5, 'exhale', -14, a=1.3, st=2)
hearts(W(403, 'listens'), W(403, 'listens') + 2.4, 84, -22, .5); snd(W(416, 'lollipop') + .25, 'm3', -12, d=2.2, fout=.5); crowd('few', E(416) - .35, E(404), -11, up=.15, down=.5, copies=1); hearts(W(405, 'second') + .1, W(405, 'fine') + .9, 78, -21)
crowd('murmur', S(406), E(407), -25, up=.2, down=.5, lp=3500); clink(W(407, 'pull', 1) + .15, -24, 1380); snd(W(407, 'harder') - .05, 'gasp_m', -22, d=.3, st=3, lp=4000); snd(W(408, 'rip') - .12, 'rip', -3, a=.95, d=.75, fout=.1)
crowd('kids', E(408) - .28, E(417) + .25, -8, up=.10, down=.35, copies=3); [clink(W(417, 'bar') + d, -20, f) for d, f in ((0, 1180), (.06, 1620))]; snd(E(417) - .35, 'wood4', -3, d=1.0); thud(E(417) - .32, -10, 58, 9, .5, 2600)
snd(E(417) - .1, 'wood2', -6, a=1.8, d=1.6); [snd(S(410) + .35 + .33 * i, 'wood1', -17, a=.75, d=.3, st=-2 - i, pan=(-.5, .4, -.1, .6)[i]) for i in range(4)]; crowd('awe', S(410) + .1, E(410) + .5, -15, up=.05, down=.6, copies=1)
snd(W(413, 'claps') - .1, 'app_light', -12, a=.5, d=1.4, fout=.5); crowd('clapkids', W(413, 'then', 2), E(414) + .1, -10, up=1.3, down=.15); crowd('cheer', W(413, 'then', 2) + .6, E(414), -19, up=1.2, down=.3, lp=4500)
hearts(S(414) + .2, E(414) + .4, 70, -12, .9); snd(E(414) - .35, 'fall', -6); crowd('clapkids', S(418), W(415, 'stop', 2) + .5, -19, up=.8, down=1.0, lp=2200)
# 5 the rules
snd(S(501) + .5, 'rustle', -13, d=.9, st=-7, lp=2500); snd(W(502, 'laughs') - .15, 'm7', -9, d=1.4, fout=.4); clink(S(510) + .8, -34, 900); snd(S(505) + .55, 'app_light', -18, a=.55, d=.32, lp=3600, fout=.1); thud(S(505) + 1.25, -18, 96, 22, .5, 1500); snd(S(505) + 1.35, 'gasp_m', -14, d=.5, st=3)
snd(W(506, 'laugh') - .1, 'm1', -12, d=1.5, fout=.4); clink(W(507, 'pickles') - .5, -28, 3100); crowd('laugh', W(507, 'video'), W(507, 'views') + .4, -25, up=.3, down=.5, lp=2200); clink(E(509) - 1.0, -32, 700)
# 6 the human disaster
crowd('murmur', S(601), S(603) + 1.0, -24, up=.3, down=.3, where='out'); snd(S(602) + .9, 'moo', -12); thud(S(603) + 1.45, -13, 62, 12, .5, 1600); crowd('laugh', S(603) + 1.5, E(605) + .2, -9, up=.15, down=.9, where='out'); snd(S(604) + .7, 'moo', -13, st=1.5); snd(S(606) + .7, 'moo', -14, lp=2200)
crowd('murmur', S(608), S(609) + .6, -24, where='tent'); snd(W(608, 'elephant') + .15, 'elephant', -11, a=.1, d=1.5); thud(S(609) + .55, -5, 42, 6, .5, 900); crowd('laugh', S(609) + .75, E(610) - .3, -8, up=.2, down=1.3, copies=4); thud(S(610) + .5, -18, 38, 4, .2, 500); snd(S(611) + .35, 'elephant', -14, st=3, a=.15, d=.8, lp=3600); crowd('awe', S(610) + .7, E(611), -17, up=.3, copies=1)
thud(W(612, 'fall') + .1, -12, 64, 12, .5, 1600); crowd('laugh', W(612, 'laugh') - .05, E(612), -11, up=.1, down=.5); steps(W(613, 'run') - .5, E(613) - .1, .25, -14, 'run_wood'); crowd('clap', W(613, 'clap') - .35, E(614), -16, up=.5, down=.5, lp=1500, where='far'); steps(S(614) + .1, E(614) - .8, .27, -15, 'grass_walk')
crowd('clap', S(615), E(615) + .15, -13, up=.1, down=.5, copies=3); crowd('cheer', S(615), E(615), -20, up=.1, down=.5)
# 7 people like you
snd(S(702) + .35, 'bikebell', -19, a=1.75, d=1.0, st=3); crowd('fewclap', W(702, 'clap') - .15, E(703), -11, up=.25, down=.5); thud(W(703, "cant") + .25, -14, 74, 14, .5, 1500); snd(W(703, "cant") + .25, 'fall', -10)
crowd('cheer', W(704, 'cheer') - .25, E(704), -15, up=.2, down=.5, copies=2, where='bus'); crowd('clapkids', W(704, 'cheer') - .25, E(704), -14, up=.2, down=.5)
thud(W(705, 'fell') + .18, -12, 62, 12, .5, 1500); crowd('laugh', W(705, 'fell') + .25, E(705) + .2, -12, up=.15, down=.6, copies=4); crowd('laugh', W(706, 'tenth'), W(706, 'twentieth'), -18, up=.3, down=.9, copies=1); snd(W(706, 'twentieth') + .6, 'awkward', -19, d=1.4, fout=.5)
crowd('cheer', W(716, 'love') + .4, E(708), -19, up=.5, down=.3); snd(S(708) + .2, 'elephant', -17, st=-3, a=.1, d=1.0, lp=2000); thud(S(709) + .24, -2, 38, 5, .6, 1400); snd(S(709) + .25, 'wood2', -8, a=1.9, d=1.2); crowd('clap', S(709) + .7, E(709) + .1, -11, up=.35, down=.2); crowd('cheer', S(709) + .8, E(709), -18, up=.4, down=.2)
crowd('fewclap', S(710) + .2, E(710), -25, up=.3, down=.8); snd(W(711, 'max') - 1.3, 'm1', -10, d=3.0, fout=.7)
# 8 what if they like you
snd(W(801, 'letter') + .1, 'rustle', -17, d=.6, st=3, fout=.2); snd(S(803) + .25, 'rustle', -15, a=1, d=.8, st=3, fout=.3); snd(S(807) - .55, 'chair', -12, a=1.7, d=1.2) if 0 else None; thud(W(806, 'like') + .5, -24, 110, 26, .5, 1300); snd(S(807) + .48, 'wood1', -13, a=.75, d=.3, st=-5)
snd(W(812, 'phone') + .2, 'rustle', -15, d=.9, lp=4500, fout=.3); steps(W(812, 'walks') - .1, E(812) + .1, .55, -14); snd(S(816) + .15, 'door_shut', -7, a=.2); snd(S(816) + 1.1, 'moo', -19, lp=1600, st=-1)
# 9 bad luck
clink(S(901) + .6, -26, 2600); clink(S(901) + 2.5, -28, 2750); steps(S(902) + .1, E(902), .48, -17); steps(S(908) + .2, S(908) + 1.9, .8, -17, 'steps_stair'); snd(S(908) + 2.3, 'exhale', -12, a=1.3, st=2)
snd(W(903, 'falls') + .05, 'splash2', -3, st=-4); clink(W(903, 'falls') + .25, -14, 520); crowd('few', W(903, 'falls') + .55, E(904) + .1, -9, up=.2, down=.5, copies=1, where='out')
snd(W(905, 'goat') - .25, 'goat', -12, d=1.4, fout=.4); snd(S(905) + .5, 'bikebell', -17, a=1.75, d=.8); snd(W(906, 'glued') + .1, 'rip', -17, a=1, d=.5, st=-5, lp=3000); crowd('few', W(906, 'glued') + .6, E(906), -12, up=.2, down=.4, copies=1, where='out', seed=2); crowd('few', W(907, 'laugh') - .7, E(907) - .5, -13, up=.3, down=.9, copies=1, where='out', seed=5)
# 10 the jump
crowd('murmur', S(1001), E(1002), -23, up=.3, down=.3, where='hall', lp=3600); steps(S(1001) + .1, S(1002) + 1.0, .5, -16); thud(S(1003) + .16, -9, 72, 13, .6, 1800); snd(S(1003) + .14, 'fall', -7); crowd('kids', S(1003) + .42, W(1005, 'jump') + .2, -7, up=.12, down=.5, copies=3)
thud(W(1005, 'jump') + .05, -12, 60, 10, .5, 1500); crowd('awe', W(1005, 'jump') + .2, E(1006), -15, up=.1, down=1.0, copies=1); bed(S(1006), W(1007, 'problem'), 200, 1200, -27, 77); thud(S(1008) + .55, -6, 56, 9, .6, 2200); snd(S(1008) + .58, 'wood2', -4, a=1.9, d=.7); snd(S(1009) + .0, 'wood4', -9, d=1.6, where='far')
import aura as _AU; x = _AU.aura(.42, .9, 4); x = x / np.abs(x).max(); put(things, x, S(1010) + .48 + .36 - _AU.LEAD, dB(-9)); snd(S(1010) + .1, 'wood2', -14, a=1.9, d=.5, lp=3000)   # his power wakes up: a small one of the sound his mother gets at the end, and it blinks with his face (RAGE, blink in s10.js)
def _spark(at, d, db): q = x[int((_AU.LEAD + .01) * SR):][:int(d * SR)] * np.interp(np.arange(int(d * SR)) / SR, [0, .004, d - .02, d], [0, 1, 1, 0])[:, None]; put(things, q, at, dB(db))
for a_, d_ in ((0, .10), (.17, .08), (.36, .62)): _spark(S(1104) + 1.05 + a_, d_, -17)   # the power comes out while they laugh
for a_, d_ in ((0, .10), (.17, .08)): _spark(S(1010) + .48 + a_, d_, -13)
for a_, d_ in ((0, .10), (.17, .08), (.36, .30)): _spark(W(1009, 'wakes') + a_, d_, -21)
# 11 and 12: they laugh, he counts
snd(E(1101) - 2.0, 'rubble', -22, a=3.6, d=1.6, lp=3000, fin=.3, fout=.8); crowd('laugh', S(1103) + .15, E(1105), -8, up=1.6, down=.8, copies=4, swell=.7); snd(S(1104) + 1.05, 'rubble', -12, a=4.0, d=1.1, fout=.5)
K12 = W(1201, 'knocks') + .12, W(1203, 'knocks') + .12, S(1204) + .52
for i, k in enumerate(K12): blow(k, (1, .9, .7)[i], (-3, -4, -5)[i], 50 + i); stone(k + .06, (-13, -15, -17)[i], 12, 60 + i, .9, .7)
snd(K12[0] + .45, 'fall', -6); snd(K12[1] + .4, 'fall', -9); snd(K12[2] + .08, 'rubble', -13, a=1.6, d=.9, lp=3600, fout=.4)
crowd('laugh', K12[0] + .55, K12[1] - .12, -9, up=.4, down=.5, copies=4); crowd('laugh', K12[1] + .5, K12[2] - .1, -9, up=.3, down=.4, copies=4, seed=3); crowd('laugh', K12[2] + .5, E(1205), -10, up=.3, down=.9, copies=4, seed=6); crowd('laugh', S(1206), E(1207), -21, up=.2, down=.9, copies=2, lp=1800); steps(S(1206) + 1.3, S(1206) + 1.9, .45, -18, heavy=-16)
# 13 his left shoulder, and the fight
# the exchanges: brawl.json is the beat sheet for the picture and for the sound
for n_, P_ in json.load(open(H + 'brawl.json')).items():
    n_ = int(n_); at_ = next(c['s'] for c in D['clips'] if c['a'] == 40.2) if n_ == 1309 else s_(n_)
    for i_, e_v in enumerate(P_['ev']):
        t_ = W(n_, e_v['w'], e_v.get('k', 1)) + e_v.get('o', 0) if 'w' in e_v else at_ + e_v['t']; talk = n_ == 1309 and e_v['t'] < 3.3 or any(l['who'] == 'N' and l['s'] - .1 < t_ < l['e'] + .1 for l in D['lines']); q_ = -3.5 if talk else 0; z_ = n_ * 7 + i_
        if e_v.get('has'): continue   # the finished piece brings this blow itself
        if e_v['by'] == 'G': swing(t_, -12 + q_, z_); (guard(t_, -2 + q_, z_, .95), snd(t_ + .05, 'rubble', -19 + q_, a=1.6, d=.5, lp=3400, fout=.3)) if e_v['as'] == 'block' else None
        elif e_v['by'] == 'B': (guard(t_, -6 + q_, z_, .55) if e_v['at'] == 'guard' else blow(t_, .45 if e_v['at'] == 'body' else .8, (-5 if e_v['at'] == 'body' else -2.5) + q_, z_, 1.15, .9)); snd(t_ + .06, 'm4', -19 + q_, d=.35, st=-5, where='arena', fout=.15) if e_v['at'] != 'guard' and i_ % 2 else None
        else: guard(t_, -1, z_, 1); blow(t_, 1, 0, z_, .9, 1.3); stone(t_ + .04, -5, 26, z_, 1.2); snd(t_ + .06, 'rubble', -9, a=1.6, d=1.0, lp=4200, fout=.5); crowd('awe', t_ + .25, E(n_) + .3, -13, up=.1, copies=2, seed=9)
T1 = W(1301, 'fast') - .10; blow(T1, 1, -2, 70); stone(T1 + .05, -13, 12, 71, .9, .7); snd(T1 + .5, 'fall', -6); crowd('laugh', T1 + .7, E(1304) + .4, -13, up=.4, down=.8, copies=3, swell=.45); hearts(S(1306) + .1, E(1306), 126, -17)
crowd('murmur', s_(1308) - 5.0, S(1318) + .6, -20, up=.4, down=.5, lp=2600, seed=12); crowd('awe', S(1310) + 1.55, E(1310), -17, up=.1, copies=1); stone(S(1310) + 1.42, -21, 4, 81, .6, .5, .3)
stone(S(1312) + 1.45, -5, 26, 83, 1.2); crowd('awe', S(1312) + 1.7, E(1312) + .5, -16, up=.1, copies=1, seed=5)
swing(S(1310) + 1.35, -17, 1); swing(S(1312) + 1.4, -15, 3); guard(S(1314) + 1.3, -1, 84, 1); stone(S(1314) + 1.36, -15, 10, 85, .8, .6); snd(S(1314) + 1.4, 'rubble', -13, a=1.6, d=1.0, lp=3600, fout=.5); blow(S(1316) + .75, .25, -9, 86, 1.1, .8); blow(S(1316) + 1.30, .35, -8, 87, 1.1, .8, .1); blow(S(1316) + 2.15, 1, -1, 88); stone(S(1316) + 2.2, -12, 14, 89, 1.0, .7); crowd('awe', S(1316) + 2.5, E(1317), -14, up=.1, copies=2)
# the long fight: he is lifted up, thrown, lands; runs, slides, kicks; catches the fist; throws Grave on his back
crowd('murmur', S(1318), S(1325) + 1.2, -23, up=.4, down=.3, lp=2600); [snd(S(1322) + d, 'rustle', -15, d=.3, st=-3, lp=3600, fout=.15) for d in (.1, .6)]
blow(S(1318) + .85, .3, -12, 101, .8, .8); snd(S(1318) + .88, 'rustle', -7, d=.45, st=-3, lp=4200, fout=.2); snd(S(1318) + 1.3, 'gasp_m', -11, d=.45, st=3, where='arena'); crowd('awe', S(1318) + 1.1, E(1318), -16, up=.2, copies=1)
snd(S(1319) + .5, 'rustle', -12, d=.5, st=-4, lp=3000, fout=.3); stone(S(1319) + 1.07, -12, 9, 102, .8, .7); thud(S(1319) + 1.07, -7, 64, 12, .6, 2000); snd(S(1319) + 1.15, 'rubble', -11, a=1.6, d=1.1, lp=4200, fout=.6); crowd('awe', S(1319) + 1.25, E(1319), -14, up=.1, copies=2, seed=4)
steps(S(1321) + 0, S(1321) + .8, .16, -11, 'run_wood'); steps(S(1321) + 0, S(1321) + .8, .23, -18, heavy=-13); snd(S(1321) + .80, 'rubble', -9, a=3.6, d=1.0, lp=4600, fout=.5); snd(S(1321) + .98, 'rustle', -15, d=.3, st=-6, lp=2400, fout=.15)
blow(S(1322) + .80, .45, -5, 103, 1.1, .9); thud(S(1322) + 1.12, -4, 46, 7, .5, 1100); stone(S(1322) + 1.14, -14, 10, 104, .8, .7); snd(S(1322) + .86, 'm4', -14, d=.5, st=-4, where='arena', fout=.2); crowd('awe', S(1322) + 1.0, E(1322) + .2, -15, up=.15, down=.3, copies=2, seed=6)
blow(S(1323) + .95, .8, -2, 105, 1.2, 1); stone(S(1323) + 1.0, -11, 14, 106, 1.0, .8); snd(S(1323) + 1.0, 'rubble', -8, a=1.6, d=1.4, lp=4200, fout=.5); crowd('awe', S(1323) + 1.2, E(1324), -15, up=.1, copies=2, seed=7); snd(S(1324) + .05, 'rubble', -9, a=3.4, d=1.0, lp=3800, fout=.4)
snd(S(1325) + .30, 'rustle', -11, d=.5, st=-2, lp=4200, fout=.2); snd(S(1325) + .72, 'gasp_m', -9, d=.5, st=1, where='arena'); blow(S(1325) + 1.32, 1, 1, 107, .9, 1.3); stone(S(1325) + 1.34, -3, 34, 108, 1.4)
crowd('awe', S(1325) + 1.5, E(1326), -8, up=.12, down=.6, copies=4, seed=8); crowd('murmur', E(1326) - .4, E(1327), -23, up=.4, down=.4, lp=2600); snd(S(1328) + .5, 'rubble', -12, a=3.6, d=1.2, lp=3400, fout=.5); crowd('awe', S(1328) + 1.0, E(1328), -17, up=.3, copies=1); steps(S(1328) + 1.3, S(1328) + 2.3, .6, -18, heavy=-14)
# 14 the problem
blow(W(1402, 'hit') + .10, .8, -4, 90); stone(W(1402, 'hit') + .15, -20, 5, 91, .6, .5, .3); crowd('murmur', S(1403), E(1405), -25, up=.5, down=.5, lp=2400); crowd('few', S(1403), W(1403, 'half') + .9, -18, up=.1, down=.5, copies=1); snd(S(1404) + .7, 'yawn', -11, a=4.3 - 4.3 + 2.2 * 2, d=.9, st=-4) if 0 else snd(S(1404) + .6, 'yawn', -12, a=2.2, d=1.4, st=-4)
snd(S(1407) + .12, 'exhale', -14, a=1.2, d=.45, st=3, where='arena'); steps(S(1407) + .58, S(1407) + 1.36, .156, -13, 'run_wood'); snd(S(1407) + 1.39, 'rustle', -11, d=.35, st=-2, lp=4200, fout=.15); snd(S(1407) + 1.50, 'gasp_m', -9, d=.4, st=3, where='arena'); thud(S(1407) + 1.80, -2, 56, 11, .6, 2200); snd(S(1407) + 1.81, 'fall', -4); [thud(S(1407) + 1.80 + d, -12 - i * 3, 74, 16, .5, 2600) for i, d in enumerate((.11, .46))]; snd(S(1407) + 1.88, 'rubble', -12, a=3.7, d=.7, lp=4200, fout=.4)
# 15 the face
snd(S(1501) + .45, 'rustle', -14, d=.5, st=-2, lp=3800, fout=.2); thud(S(1501) + 1.12, -10, 66, 12, .5, 1800); crowd('laugh', S(1501) + .25, E(1502), -7, up=.5, down=.5, copies=4); blow(S(1502) + .55, .1, -14, 92, 1.2, .5); blow(S(1502) + 1.1, .1, -14, 93, 1.2, .5); crowd('laugh', S(1503), E(1504), -12, up=.1, down=.6, copies=4); crowd('laugh', S(1505), W(1505, 'practiced'), -20, up=.2, down=1.6, copies=2)
hearts(E(1505) - 1.3, E(1506) - .9, 96, -17); crowd('laugh', S(1508) + .06, E(1508) + .25, -4, up=.10, down=.35, copies=5); snd(S(1508) + .5, 'child2', -12, d=2, fout=.5)
snd(W(1509, 'ha') - .03, 'm5', -6, d=.5, st=-2, fout=.12); snd(S(1510) + 1.05, 'knock', -5, a=.95, d=.5, st=-5); [snd(S(1510) + 1.05 + d, 'knock', -5 - 5 * (i + 1), a=.95, d=.4, st=-4) for i, d in enumerate((.28, .44))]
snd(W(1512, 'ha') - .05, 'm6', -5, d=E(1513) - W(1512, 'ha') - 1.2, fout=1.2, where='arena')
# 16 one thousand wins
import re as _re; HITF = float(_re.search(r'HITF = ([\d.]+)', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's16.js')).read())[1])
# 16 the last round: from below into the body; a wall of arms, and another one; under his arm; hook; uppercut; up over his head, and down
hearts(S(1601) + .1, S(1601) + 1.0, 60, -16); steps(S(1601) + .82, S(1601) + 1.5, .2, -14, 'run_wood'); blow(S(1601) + 1.55, 1, 0, 95, 1.0); stone(S(1601) + 1.58, -14, 10, 96, .8, .6); snd(S(1601) + 1.62, 'm4', -11, d=.5, st=-5, where='arena', fout=.2); bed(S(1602), E(1602), 60, 260, -25, 16)
guard(S(1608) + .85, -1, 141, .9); snd(S(1608) + .9, 'rubble', -15, a=1.6, d=.6, lp=3600, fout=.3); swing(S(1608) + 1.70, -16, 4); guard(S(1608) + 1.73, -1, 142, 1); crowd('awe', S(1608) + 1.0, E(1608), -17, up=.1, copies=1)
swing(S(1609) + .80, -11, 5); snd(S(1609) + .7, 'rustle', -15, d=.3, st=-3, lp=3600, fout=.15); blow(S(1609) + 1.26, .75, -1, 143, 1.2); crowd('awe', S(1609) + 1.4, E(1609), -15, up=.1, copies=2, seed=3)
swing(S(1610) + .58, -14, 6); blow(S(1610) + .62, 1, 1, 144, 1.1); snd(S(1610) + .7, 'm4', -12, a=.6, d=.4, st=-5, where='arena', fout=.2)
snd(S(1611) + .15, 'rustle', -12, d=.6, st=-3, lp=4000, fout=.25); snd(S(1611) + .35, 'gasp_m', -9, d=.5, st=1, where='arena'); crowd('awe', S(1611) + .5, S(1611) + 2.0, -13, up=.4, down=.1, copies=2, seed=5); hearts(S(1611) + 1.0, S(1611) + 1.9, 80, -13)
put(things, PU.slam(145), S(1611) + 2.05 - PU.LEAD, dB(2.5)); stone(S(1611) + 2.08, -3, 38, 146, 1.6); snd(S(1611) + 2.1, 'rubble', -7, a=1.6, d=1.7, lp=4600, fout=.8); snd(S(1612) + .1, 'rubble', -16, a=3.6, d=1.6, lp=3200, fout=.9); snd(S(1612) + .9, 'exhale', -11, a=1.2, d=.6, st=2, where='arena')
# he wants to get up; the arm gives way; he hits the floor with his fist: he has lost, and he hates it
snd(S(1613) + .15, 'rubble', -15, a=2.2, d=.9, lp=3600, fout=.3); snd(S(1613) + .35, 'm4', -11, a=.1, d=.6, st=-6, where='arena', fout=.25); thud(S(1613) + 1.32, -7, 70, 14, .7, 2600); put(things, PU.block(151, .9), S(1613) + HITF - PU.LEAD, dB(-1)); stone(S(1613) + HITF + .03, -15, 8, 152, .7, .5); snd(S(1613) + HITF + .25, 'exhale', -12, a=1.0, d=.8, st=-5, where='arena', fout=.3); crowd('awe', S(1613) + .2, E(1613), -19, up=.3, copies=1, seed=7)
thud(S(1604) + .62, -9, 84, 20, .6, 3200); thud(S(1604) + 1.1, -7, 84, 20, .6, 3200); crowd('murmur', S(1605), E(1606), -24, lp=2500); x = CL.group(1, 1.55, 5, 0, 1., .62); put(people, hall(x / rms(x), *ROOM['arena']), S(1607) + .75, VO * dB(-13)); x = CL.group(9, .95, 8, .8, .5, .85); put(people, hall(x / rms(x), *ROOM['arena']), S(1607) + 1.5, VO * dB(-12)); snd(S(1607) + .05, 'exhale', -15, a=1.2, d=.6, st=2, where='arena'); hearts(S(1607) + 1.5, E(1607), 90, -15)
# 17 the best sound in the world: it gets dull and far, only his heart stays near
crowd('clap', S(1701) - .04, S(1704), -2, up=.9, down=.5, copies=3); crowd('cheer', S(1701) + .4, S(1704), -9, up=1.0, down=.5, copies=3); crowd('clap', S(1704) - .3, E(1706), -12, up=.4, down=.7, copies=3, lp=420); crowd('cheer', S(1704) - .3, E(1706), -12, up=.4, down=.7, copies=2, lp=380); crowd('cheer', E(1706) - .6, E(1708), -13, up=.5, down=.4, copies=2, lp=2400); crowd('cheer', E(1708) - .3, S(1716) + .6, -16, up=.4, down=.9, copies=2, seed=5)
hearts(S(1704), E(1706), 64, -8, .8); hearts(S(1719), E(1710) - .2, 54, -10, .9); thud(S(1706) + .5, -14, 66, 14, .4, 1500); steps(S(1707) + .1, E(1707), .31, -14, heavy=-13); crowd('awe', S(1710) + .2, E(1710) - .1, -17, up=.3, copies=1); snd(E(1710) - .10, 'temple', -4, a=.35, d=1.3, st=-3, fout=.9); blow(E(1710) - .10, .6, -9, 98, .6)
# the five come in, each with the sound of his own power
blow(S(1712) + .62, .7, -4, 110, .4, 1.3); stone(S(1712) + .64, -5, 26, 111, 1.2, 1.2)
snd(S(1713) + .05, 'rubble', -15, a=3.6, d=.55, st=5, lp=6000, fout=.2); [snd(S(1713) + d, 'rip', -11 - 2 * i, a=1.0, d=.28, st=6, hp=900, where='arena', fout=.12) for i, d in enumerate((.63, .80))]; stone(S(1713) + .66, -16, 7, 112, .6, .4)
[zap(S(1714) + .17 * i, -5 - (i == 0) * 2, .26, 113 + i, .15) for i in range(4)]; zap(S(1714) + .72, -12, 1.1, 118, .2)
thud(S(1715) + .84, -2, 40, 5, .6, 1400); blow(S(1715) + .84, 1, -4, 119, .5, 1.3); stone(S(1715) + .88, -3, 34, 120, 1.5); snd(S(1715) + .84, 'temple', -14, a=.35, d=.7, st=4, fout=.5)
[(thud(S(1716) + t, -6 + i, 36, 6, .4, 900), stone(S(1716) + t + .02, -17 + i, 5, 121 + i, .6, .6)) for i, t in enumerate((.02, 1.36, 1.66, 1.92, 2.16))]
[thud(S(1717) + t, -5, 38, 7, .4, 900) for t in (.02, .26, .50)]; blow(S(1717) + .95, 1, 0, 130, 1, 1.3); stone(S(1717) + 1.0, -6, 26, 131, 1.2); snd(S(1717) + 1.0, 'rubble', -8, a=1.6, d=1.5, lp=4200, fout=.6); crowd('awe', S(1717) + 1.2, E(1717), -13, up=.1, copies=2)
snd(S(1718) + .1, 'exhale', -13, a=1.2, d=.6, st=2, where='arena'); crowd('clap', S(1718) + .5, W(1720, 'cant') + .3, -9, up=.7, down=1.4, copies=3, lp=1500); crowd('cheer', S(1718) + .6, E(1719), -14, up=.7, down=.9, copies=2, lp=900)
# 18 mom
bed(S(1801), E(1806), 50, 300, -29, 5); snd(S(1802) + .3, 'rustle', -23, d=1.5, st=-5, lp=1800, fout=.6); snd(S(1803) + .2, 'gasp_f', -24, a=.2, d=.8, lp=3000); snd(S(1804) + .9, 'rubble', -20, a=3.6, d=.9, lp=2600, fout=.4)
snd(W(1809, 'playing') + .2, 'baby2', -14, a=.5, d=1.5, fout=.2); snd(W(1810, 'laughed') - .15, 'w3', -8, fout=.3); snd(W(1811, 'hand') + .2, 'baby1', -16, d=1.0, fout=.2); clink(W(1811, 'bent') - .05, -24, 1750); snd(S(1812) + .3, 'baby1', -13, a=1.5, d=.9); snd(S(1812) + .75, 'wood4', -10, d=.7, st=2); snd(W(1813, 'hugs') - .8, 'gasp_f', -20, a=.3, d=.9)
for a, db in ((W(1814, 'clapped') - .1, -13), (W(1815, 'clapped', 1) + .1, -16), (W(1815, 'clapped', 2) + .1, -17), (S(1816) + 1.0, -19)): snd(a, 'app_light', db, a=.5, d=1.15, lp=3400, fout=.35)
hearts(S(1816) + .8, E(1818) - 1.3, 52, -13, .8); snd(S(1818) + .55, 'fall', -11, lp=2500); snd(S(1818) + .7, 'gasp_f', -15, a=1.6, d=.8)
# 19 home
snd(S(1920) + .9, 'exhale', -15, a=1.2, lp=4000); snd(S(1921) + .8, 'rustle', -21, d=.9, lp=3000, fout=.3); snd(S(1903) + .45, 'rustle', -24, d=1.7, st=7, hp=3000, fout=.5); snd(S(1907) + .55, 'w5', -18, lp=2200, d=.5, fout=.15)
snd(S(1908) + .25, 'w2', -5); snd(S(1908) + 1.75, 'w3', -7, st=-.6); snd(S(1909) + .6, 'w4', -13); snd(W(1909, 'exactly') + .1, 'm7', -15, d=1.5, fout=.5, lp=3500); steps(S(1911) + .7, E(1911) - .2, .38, -18); snd(E(1911) - .1, 'door_shut', -14, a=.2)
# 20 what the watch saw
hearts(S(2001) + 1.6, E(2001), 74, -20); [beep(W(2002, 'day') + .4 + d, -32, 880) for d in (0, .8, 1.9, 2.3, 3.6, 4.1)]; crowd('kids', W(2003, 'room') - .1, E(2003) + .1, -13, up=.3, down=.6, copies=1, where='room'); clink(W(2003, 'bedpan') + .75, -16, 840)
[beep(S(2004) + d, -28, 880) for d in (.2, 1.3, 1.6, 2.8)]; crowd('kids', S(2005) + .1, E(2006) - 1, -19, up=.3, down=1.2, copies=1, where='room'); [beep(S(2005) + .1 + .72 * i, -27, 880) for i in range(6)]; [beep(W(2007, 'beats') - .1 + .7 * i, -32, 880) for i in range(4)]
clink(W(2008, 'soup') + .15, -25, 2500); snd(W(2008, 'clapped') - .05, 'app_light', -14, a=.5, d=1.0, lp=3600, fout=.3); [beep(W(2008, 'broke') - .2 + d, -27, 880) for d in (0, .25, 1.3)]
crowd('bus', W(2011, 'bus') + .2, W(2011, 'classroom'), -19, up=.1, down=.3, copies=1); crowd('kids', W(2011, 'classroom') + .2, E(2011) - .4, -19, up=.1, down=.4, copies=1, where='hallway'); crowd('laugh', W(2012, 'chicken') + .2, E(2012) - .5, -19, up=.1, down=.5, copies=1, where='out'); snd(W(2013, 'laughs') - .1, 'm3', -19, d=1.3, fout=.4); snd(W(2014, 'bucket') + .25, 'splash2', -13, st=-4); crowd('few', W(2014, 'bucket') + .5, E(2014) + .1, -17, up=.1, copies=1, where='out'); snd(W(2015, 'goat') - .1, 'goat', -16, d=1.0, fout=.3)
snd(W(2016, 'letter') - .1, 'rustle', -18, d=.8, st=3, fout=.3)
clink(W(2022, 'take') + .5, -25, 2400); POUR = W(2022, 'put') + .95; snd(POUR, 'pour', -7, a=.4, d=2.0, st=-2, fout=.8); [clink(POUR + .2 + .11 * i + .05 * rng.random(), -31 - i, 3200 + 300 * rng.random()) for i in range(7)]; thud(POUR + .1, -22, 150, 30, .6, 2600); [snd(S(2023) + .35 + .55 * i, 'splash2', -27, d=.12, st=6) for i in range(3)]
snd(W(2024, 'ha') - .05, 'm2', -6); snd(S(2025) + .1, 'm7', -12, d=1.7, fout=.6); hearts(S(2027) + .2, E(2027), 72, -19)
# the last picture: the empty arena at night. Fire, a deep quiet hum round her, his feet and his lightning that come past, a breath, and her eyes
bed(S(2028), S(2035) + 1.4, 45, 300, -24, 9); loop(S(2028), S(2035) + 1.4, 'fire', -25, lp=4200); hum(S(2028) + .2, S(2035) + 1.4, -27)
for a, b, x0 in ((S(2028), E(2028), 1.2), (S(2032), E(2032), 2.2)):   # one round a second: loudest when he is near (the angle of s20b.js)
    for k in range(9):
        t = a + ((math.pi / 2 - x0) / (2 * math.pi) + k)
        if a + .1 < t < b: zap(t - .12, -7 if a > S(2028) else -10, .34, k + int(a), .4); steps(t - .2, t + .2, .12, -13, 'run_wood')
zap(S(2034), -14, .3, 31, .2); snd(S(2034) + .05, 'rubble', -19, a=1.6, d=.5, lp=3400, fout=.3); [snd(S(2034) + d, 'exhale', -7, a=1.2, d=.55, st=3, where='arena', fout=.2) for d in (.45, 1.15, 1.85)]; snd(S(2034) + 2.25, 'rustle', -19, d=.5, lp=3600, fout=.25)
zap(S(2034) + 2.85, -4, .5, 32, .1); steps(S(2034) + 2.9, S(2034) + 3.6, .12, -16, 'run_wood'); zap(S(2034) + 3.75, -12, .3, 33, .4); 0
# ---------------------------------------------------------------- music: soft low strings that stay on one note, a few piano notes. Only where the story is quiet
NOTE = lambda s: 440 * 2 ** (({'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}[s[0]] + s.count('#') - s.count('b') + 12 * (int(s[-1]) - 4)) / 12)
def strings(a, b, notes, db, up=1.6, down=1.8, bright=900):
    n = int((b - a) * SR); t = np.arange(n) / SR; q = np.random.default_rng(int(a)); x = np.zeros((n, 2))
    for k in notes.split():
        for c in range(4): f = NOTE(k) * 2 ** (q.uniform(-7, 7) / 1200); ph = 2 * np.pi * (f * t + .0022 * f / 5 * np.sin(2 * np.pi * (4.6 + .5 * q.random()) * t + q.random() * 6)) + q.random() * 6; y = sum(np.sin(h * ph) / h ** 1.25 for h in range(1, 9) if h * f < 7000); p = q.uniform(-.7, .7); x += np.stack([y * np.sqrt((1 - p) / 2), y * np.sqrt((1 + p) / 2)], 1)
    x = filt(x, 'lp', bright); x = x / rms(x) * np.interp(t, [0, min(up, (b - a) / 2), max((b - a) - down, (b - a) / 2), b - a], [0, 1, 1, 0])[:, None] * (1 + .12 * np.sin(2 * np.pi * .13 * t))[:, None]; put(tune, hall(x, 2.2, 2600, .5), a, VO * dB(db))
def piano(at, note, db, hold=2.6):
    f = NOTE(note); t = T_(hold + 1.2); q = np.random.default_rng(int(at * 50)); x = sum(np.sin(2 * np.pi * f * h * np.sqrt(1 + .0004 * h * h) * t + q.random() * 6) * np.exp(-t * (.9 + .55 * h) * (f / 260) ** .4) / h ** 1.5 for h in range(1, 10) if f * h < 9000); k = filt(q.standard_normal(len(t)), 'bp', [180, 900]) * np.exp(-t * 60) * .10; x = (x + k) * np.minimum(1, t / .006) * np.interp(t, [0, hold, hold + 1.2], [1, 1, 0]); x = filt(x, 'lp', 3000); put(tune, hall(x / np.abs(x).max(), 2.0, 3200, .35), at, VO * dB(db) * 2.0, q.uniform(-.15, .15))
def phrase(at, notes, gap, db):   # notes one after another, '-' = rest, 'A3+E4' together
    for i, n in enumerate(notes.split()):
        for m in n.split('+'):
            if m != '-': piano(at + i * gap + .012 * rng.random(), m, db - (1.5 if i % 2 else 0))
strings(S(314), E(314) + .8, 'F3 C4 A4', -21); strings(S(418), E(419) + .6, 'D3 A3', -19); strings(S(614), E(615) + .4, 'D3 A3 F4', -19); strings(S(710), E(711), 'A2 E3', -22)
strings(S(806), E(809), 'D2 A2 D3', -19); strings(S(810) - .5, E(812), 'Bb2 F3 D4', -18); strings(S(812) + 3, E(816) + .4, 'D3 A3 F4', -18, 2, 2.4); phrase(W(814, 'thats'), 'A4 - F4 - D4 - E4 - -  D4', .62, -17)
strings(S(1004), W(1007, 'problem') + .3, 'F3 C4 A4 E5', -16, .8, .35, 1500)
strings(S(1101), E(1101), 'D2 A2', -20); strings(S(1105) - 1, E(1105) + .3, 'D2 D3', -18); strings(S(1205), E(1207) + .2, 'D2 D3 A3', -17); strings(S(1306), E(1305), 'D2 A2 D3', -18, 1, .3); strings(S(1308), S(1310) + 1.2, 'D2 D3 F3', -18); strings(S(1314), S(1316) + .5, 'D2 D3 G3', -18, .6, .5); strings(S(1403), E(1406) - 1.2, 'C2 C3 G3', -20, 2, 2); strings(S(1505), E(1505), 'D2 A2', -20)
strings(S(1702) + .5, E(1706), 'F2 C3 A3', -14, 2, 1.5, 700); strings(S(1709), E(1710) - .12, 'D2 D3 Eb3', -16, 2, .05); strings(S(1801) + .4, E(1804), 'D3 A3', -20); strings(S(1805), E(1808), 'F2 C3 F3 A3', -17, 2, 2.5)
phrase(S(1807) + .3, 'F4 - A4 - C5 - A4 - -', .55, -15); phrase(S(1809) + .2, 'F3+C5 - A4 - Bb4 - G4 - E3+G4 - C5 - A4 - F4 - -', .56, -15); strings(S(1813), E(1816) + .5, 'D3 A3 F4', -18, 2.5, 2); phrase(S(1813) + .5, 'D3+A4 - F4 - G4 - - - Bb2+F4 - D4 - E4 - - -  F3+A4 - C5 - A4 - - - C3+G4 - E4 - D4 - - -', .60, -16); strings(S(1817) - .3, E(1818), 'D2 A2 D3', -15, .8, .7)
strings(S(1920) + .4, E(1902) + .5, 'F3 C4', -21, 2.5, 2); phrase(S(1920) + 1.0, 'F4 - C5 - A4 - - - G4 - Bb4 - A4', .62, -18); phrase(S(1908) + .9, 'F3+A4 - C5 - F5 - C5 - Bb2+D5 - C5 - A4 - - -', .55, -15); strings(S(1908) + .5, E(1912) + .6, 'F3 A3 C4', -18, 2, 2.2)
def doom(a, hit_, end, db):   # the mother in the arena: slow, heavy and dark. One deep blow a bar, a growling bass that bends down, men who sing one note, a cold bell. Ours, no borrowed tune
    BAR = 2.0; d = end - a; n = int((d + 2) * SR); t = np.arange(n) / SR; x = np.zeros((n, 2)); q = np.random.default_rng(66)
    def add(y, at, g, pan=0): i = int(at * SR); m = min(len(y), n - i); m > 0 and x.__setitem__(slice(i, i + m), x[i:i + m] + (y if y.ndim == 2 else np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1))[:m] * g)
    def bass(f, L, g, f2=None):   # an 808 that is driven hard: the low tone for big speakers, its edge for the small ones of a tablet
        u = T_(L); fr = np.full(len(u), f) if f2 is None else f * (f2 / f) ** np.clip((u - L * .45) / (L * .25), 0, 1); ph = 2 * np.pi * np.cumsum(fr + 60 * np.exp(-u * 38)) / SR; y = np.tanh(3.2 * np.sin(ph) * np.exp(-u * 1.1)) * np.minimum(1, u / .004) * np.minimum(1, (L - u) / .08); return (y + .35 * filt(np.tanh(6 * y), 'bp', [180, 900])) * g
    def choir(notes, L, g, dark=1.):   # "ooh": many voices, each a little beside the other
        u = T_(L); y = np.zeros((len(u), 2))
        for nn in notes.split():
            for c in range(7): f = NOTE(nn) * 2 ** (q.uniform(-14, 14) / 1200); ph = 2 * np.pi * (f * u + .004 * f / 5 * np.sin(2 * np.pi * (4.4 + q.random()) * u + 6 * q.random())) + 6 * q.random(); v = sum(np.sin(h * ph) / h * (np.exp(-((h * f - 330) / 150) ** 2) + .55 * np.exp(-((h * f - 760 * dark) / 170) ** 2) + .10 * np.exp(-((h * f - 2500) / 400) ** 2) + .05) for h in range(1, 20) if h * f < 5000); pn = q.uniform(-.8, .8); y += np.stack([v * np.sqrt((1 - pn) / 2), v * np.sqrt((1 + pn) / 2)], 1)
        return y / np.abs(y).max() * np.interp(u, [0, min(.5, L * .3), L - min(.9, L * .4), L], [0, 1, 1, 0])[:, None] * g
    H_ = hit_ - a; bars = int(np.ceil(H_ / BAR)); first = H_ - bars * BAR; line = [('D1', None), ('D1', None), ('F1', 'Eb1'), ('D1', None)]; song = ['D3 A3', 'D3 A3', 'D3 F3 A3', 'D3 F3 Bb3']
    for k in range(bars):
        at = first + k * BAR; lift = .55 + .45 * k / max(1, bars - 1)
        if at < 0: continue
        add(PU.boom(120, 38, 1.5, 3.0, 22), at, .95 * lift); add(filt(PU.hit_of('thump1', .3, -5), 'lp', 1800), at, .5 * lift); b0, b1 = line[k % 4]; add(bass(NOTE(b0), 1.5, 1, b1 and NOTE(b1)), at, .40 * lift); k > 1 and add(PU.boom(110, 42, .7, 6, 24), at + 1.5, .5 * lift); k > 1 and add(bass(NOTE(b0), .45, 1), at + 1.5, .28 * lift)
        add(choir(song[k % 4], BAR + .7, 1), at, .34 * lift); u = T_(2.2); bell = sum(np.sin(2 * np.pi * NOTE(('D5', 'A4', 'F5', 'Eb5')[k % 4]) * m * u) * np.exp(-u * kk) * g for m, kk, g in ((1, 1.8, 1), (2.01, 3, .5), (2.97, 4.5, .35), (4.2, 7, .2))); add(bell, at + 1.0, .045 * lift, (-.4, .4)[k % 2])
    # her eyes light up: no music any more, the air is sucked in and then the aura itself (sounds/aura.py)
    x = hall(x, 2.6, 2400, .38)[:n]; x = np.tanh(x * 1.1); x *= np.interp(t, [0, .05, d - .35, d], [0, 1, 1, 0])[:, None]; put(tune, x[:int(d * SR)], a, dB(db))
def theme(at, db, n=99):
    seq = ('F3+A4 - C5 - A4 - G4 - Bb2+F4 - D4 - F4 - G4 - D3+A4 - - - F4 - E4 - C3+G4 - - - - - - -').split(); phrase(at, ' '.join(seq[:n]), .60, db)
strings(S(2001) + .5, E(2003), 'F3 C4', -21, 2.5, 2); theme(S(2002) + .6, -19, 16); strings(S(2004), E(2006) + .3, 'D3 A3 F4', -18); strings(S(2007), E(2009), 'Bb2 F3 D4', -20, 2, 2); strings(S(2010) - .3, E(2010) + .5, 'D3 A3 F4', -17); theme(S(2010), -17, 12); strings(S(2011), E(2015), 'F3 C4 A4', -21, 1.5, 1.5); phrase(S(2011) + .3, 'F4 - C5 - A4 - C5 - ' * 3, .55, -20)
strings(S(2016), E(2016) + .3, 'Bb2 F3', -20, 2, 2); strings(S(2017), E(2018) + .6, 'F2 C3 A3 F4', -15, 2, 2.5); theme(S(2017) + .1, -14, 17); strings(S(2020), E(2021) + .8, 'D3 A3 F4', -17, 2, 2.5); phrase(S(2020) + .5, 'D3+A4 - - - F4 - - - Bb2+G4 - - - A4 - - - F3+C5', .60, -16); strings(S(2026), E(2027) + .5, 'F3 C4 A4', -18, 1.2, 1.5); phrase(S(2026) + .2, 'F3+A4 - C5 - F5 - - - C5', .58, -15); doom(S(2028), S(2035) + 1.5, S(2035) + .9, -7); import aura as AU; put(tune, AU.aura(E(2035) - S(2035) - 1.5, 2.3), S(2035) + 1.5 - AU.LEAD, dB(-1.5))
# ---------------------------------------------------------------- voices
# every voice clear (the owner, 2 Jan 2027: "the narrator and the characters should be very clear"): less mud at 300 Hz, more of what makes words easy to hear (2 to 5 kHz), a little air, and quiet word ends lifted towards the loud ones
def clear(x, hp):
    x = filt(x, 'hp', hp); x = x - .22 * filt(x, 'bp', [210, 400], 1) + .42 * filt(x, 'bp', [2100, 5200], 1) + .28 * filt(x, 'hp', 7500, 1)
    e = np.sqrt(sg.fftconvolve(x ** 2, np.hanning(2400) / 1200, 'same').clip(1e-9)); top = np.percentile(e, 92); gain = np.clip((top / np.maximum(e, top * .12)) ** .35, 1, 1.9) * np.clip((e / (top * .06)) ** 1.0, 0, 1); x = x * np.convolve(gain, np.ones(480) / 480, 'same'); return nv(x)
nv = lambda x: x / np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max() * 2] ** 2)); missing = []
WHO = dict(N=(1.0, 0, 70, None), Y=(.97, .6, 90, None), M=(.97, .7, 85, None), A=(.95, .7, 100, None), H=(.98, 1, 140, 'arena'), B=(1.0, 1, 110, 'arena'), F=(1, 1, 130, 'hall'), G=(1.05, 1, 55, 'arena'), C=(.9, 1, 150, 'arena'), L=(.95, 1, 140, 'tent'))
for l in D['lines']:
    f = f"{H}audio/{l['id']}.wav"
    if not os.path.exists(f): missing.append(l['id']); continue
    x, s = sf.read(f[:-4] + '.n.wav' if os.path.exists(f[:-4] + '.n.wav') else f); x = x if x.ndim == 1 else x.mean(1); x = x if s == SR else sg.resample_poly(x, SR, s); g, wet, hp, w = WHO[l['who']]; own = os.path.exists(f[:-4] + '.n.wav'); x = nv(x) if own else clear(nv(x), hp); q = ROOM[w or place(at_shot(l['s'])['n'])] if l['who'] != 'N' else None; y = hall(x, q[0], q[1], q[2] * wet * .6) if q and wet else x; put(voice, y, l['t0'], VO * g)
missing and print('not spoken yet:', missing)
# what lies under a voice goes a little down while it speaks
e = np.abs(voice).max(1); n = int(.02 * SR); e = np.maximum.reduceat(e, np.arange(0, N, n)); e = sg.lfilter([.18], [1, -.82], np.minimum(1, e / .12)); e = np.maximum(e, np.concatenate([e[4:], np.zeros(4)])); duck = np.interp(np.arange(N), np.arange(len(e)) * n, e).astype(F4)[:, None]
# things people touch are easier to hear in the quiet scenes ("give me good sound effects", 2 Jan 2027). The fight scenes are loud enough, and words still come first
_g = np.full(N, 1.6, F4)
for _k in (1, 12, 13, 16, 17): _a, _b = scene(_k); _g[int(_a * SR):int(_b * SR)] = 1.
things *= sg.fftconvolve(_g, np.ones(9600, F4) / 9600, 'same')[:, None]
_t = np.arange(N) / SR
for x, y in HUSH: k = (1 - np.clip(np.minimum(_t - x, y - _t) / .25, 0, 1))[:, None].astype(F4); beds *= k; tune *= k   # no fire, no hall tone, no music under the fight
mix = voice + people * (1 - .62 * duck) + things * (1 - .40 * duck) + beds * (1 - .30 * duck) + tune * (1 - .42 * duck)
_sos = sg.butter(2, [500, 5000], 'bp', fs=SR, output='sos'); WANT = 13.; rest = mix - voice; down = np.zeros(N, F4); _bad = []
# every line has to be easy to understand: voice against all the rest, 500 to 5000 Hz. Where it is less than WANT dB the rest goes down further for that line, softly
def _over(l): i, j = int(l['s'] * SR), int(l['e'] * SR); return 20 * np.log10(rms(sg.sosfilt(_sos, voice[i:j].mean(1))) / max(rms(sg.sosfilt(_sos, rest[i:j].mean(1))), 1e-7))
for l in D['lines']:
    d = WANT - _over(l)
    if d > 0: i, j = int((l['s'] - .05) * SR), int((l['e'] + .05) * SR); down[i:j] = np.maximum(down[i:j], d)
down = sg.fftconvolve(down, np.hanning(int(.3 * SR)) / np.hanning(int(.3 * SR)).sum(), 'same'); rest *= (10 ** (-down / 20))[:, None].astype(F4); mix = voice + rest
print('voice over the rest, the ten worst lines now (dB):', sorted((round(float(_over(l)), 1), l['id'], l['who']) for l in D['lines'])[:10])
for c in D['clips']:   # the finished pieces bring their own sound
    f = f"{H}../{c['clip']}/audio/mix.wav"; x, s = sf.read(f, start=int(c['a'] * SR), stop=int(c['b'] * SR)); i = int(c['s'] * SR); k = {'opening': 1.0, 'fight': 1.0}[c['clip']]; x = fade(x, .01, .02); mix[i:i + len(x)] = mix[i:i + len(x)] * (1 if c['a'] == 40.2 else 0) + x * k if c['a'] == 40.2 else mix[i:i + len(x)] * np.minimum(1, np.linspace(1, 0, len(x)) * 12 - 11).clip(0, 1)[:, None] + x * k
mix *= np.interp(np.arange(N) / SR, [0, D['end'] - .5, D['end']], [1, 1, 0])[:, None]
a, b = (float(v) for v in sys.argv[1:3]) if len(sys.argv) > 2 else (0, D['end']); out = mix[int(a * SR):int(b * SR)]; print('peak', round(float(np.abs(out).max()), 2)); sf.write(H + 'audio/film.wav', out / 2, SR, subtype='FLOAT')   # half level: room for the peaks
db = lambda x: round(float(20 * np.log10(rms(x))), 1); print('scene: all | voice | people | things | music')
for k, v in D['scenes'].items(): x, y = scene(int(k)); i, j = int(x * SR), int(y * SR); print(k, db(mix[i:j]), db(voice[i:j]), db(people[i:j]), db(things[i:j]), db(tune[i:j]))
