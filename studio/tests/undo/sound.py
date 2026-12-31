# Sound of the undo story. Rule from the owner: calm. The voice, a very soft bed per place, one sound per moment that matters, and real silence.
import json, os, numpy as np, soundfile as sf
H = os.path.dirname(os.path.realpath(__file__)); D = H + '/audio/'; Q = json.load(open(H + '/cues.json')); SR = 48000; DUR = Q['dur']; N = int(DUR * SR); t = np.arange(N) / SR; r = np.random.default_rng(7); out = np.zeros((N, 2)); voice = np.zeros(N); T = lambda d: np.arange(int(d * SR)) / SR
for k, a in Q['say'].items():
    x, sr = sf.read(f'{D}{k}.wav'); x = np.interp(np.arange(int(len(x) / sr * SR)) / SR, np.arange(len(x)) / sr, x); i = int(a * SR); n = min(len(x), N - i); voice[i:i + n] += x[:n]
def band(d, lo, hi): n = int(d * SR); X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 4) * (f / lo) ** 2 / (1 + (f / lo) ** 2); x = np.fft.irfft(X, n); return x / np.abs(x).max()
def put(x, at, g=1, pan=0):
    i = int(at * SR); n = min(len(x), N - i)
    if n > 0: out[i:i + n, 0] += x[:n] * g * (1 - pan * .5); out[i:i + n, 1] += x[:n] * g * (1 + pan * .5)
ex = lambda d, k: np.exp(-T(d) * k) * np.minimum(1, T(d) / .003)
soft = lambda d, lo, hi: band(d, lo, hi) * np.hanning(int(d * SR))
thud = lambda f, d, k: np.sin(2 * np.pi * (f * T(d) + 1.2 * (1 - np.exp(-T(d) * 14)))) * ex(d, k)
def click(at, g=.3): put(band(.03, 900, 4200) * ex(.03, 160), at, g); put(thud(210, .07, 55), at, g * .9); put(band(.02, 1500, 5000) * ex(.02, 200), at + .1, g * .4)
def tone(f, d, k, g, at, pan=0): put((np.sin(2 * np.pi * f * T(d)) + .25 * np.sin(4 * np.pi * f * T(d)) * ex(d, k)) * ex(d, k) * np.minimum(1, T(d) / .012), at, g, pan)
def clink(at, g, f=2100): [tone(f * m, .4, 11 + i * 5, g / (i + 1.4), at) for i, m in enumerate((1, 1.51, 2.32))]
def rewind(a, b, g=.12):  # the picture runs back: one soft swell of air that is cut off
    d = b - a; x = band(d, 500, 2600) * (T(d) / d) ** 2.2; put(x, a, g); w = np.sin(2 * np.pi * np.cumsum(240 + 700 * (T(d) / d) ** 2) / SR) * (T(d) / d) ** 2; put(w, a, g * .35)
# the air of each place, very low
def bed(a, b, lo, hi, g): x = band(b - a, lo, hi); f = np.minimum(1, np.minimum(T(b - a), (b - a) - T(b - a)) / .25); put(x * f, a, g)
bed(0, 3.4, 90, 420, .035); bed(3.7, 16.3, 200, 700, .010); bed(16.3, 21, 150, 900, .018); bed(21, 28.3, 200, 800, .012); bed(28.3, 36.5, 150, 900, .018); bed(36.5, 41.3, 200, 700, .010); bed(41.3, 45.9, 150, 900, .02); bed(46.7, 56.3, 150, 900, .014); bed(58.05, 58.95, 1200, 6000, .05); bed(58.95, 62.5, 150, 900, .012); bed(62.5, 70.4, 200, 700, .010)
for a in (17.0, 17.22, 17.9, 29.0, 29.16, 41.6, 41.82, 59.6, 62.0, 62.16): put(np.sin(2 * np.pi * np.cumsum(3100 + 700 * np.sin(np.linspace(0, 5, int(.09 * SR)))) / SR) * np.hanning(int(.09 * SR)), a, .018, r.uniform(-.8, .8))  # a bird or two
# a small tune: four notes when he gets the button, slower when we understand
def pluck(m, at, g=.09, d=1.6): f = 440 * 2 ** ((m - 69) / 12); tone(f, d, 3.4, g, at, r.uniform(-.25, .25)); tone(f * 2, d * .6, 7, g * .22, at)
for i, m in enumerate((60, 64, 67, 71)): pluck(m, 4.0 + i * .42, .05)
for i, m in enumerate((67, 64)): pluck(m, 26.4 + i * .3, .045)
for i, (m, a) in enumerate(((57, 56.35), (64, 57.3), (60, 58.1), (65, 58.95), (69, 59.6), (72, 60.4), (71, 61.4), (67, 62.0))): pluck(m, a, .065, 2.4)
for i, (m, a) in enumerate(((60, 65.7), (64, 66.4), (67, 67.2), (72, 68.75), (76, 69.1), (79, 69.5))): pluck(m, a, .06, 2.2)
def horn(at, d, g):  # a truck, two notes, not harsh
    x = sum(np.sign(np.sin(2 * np.pi * f * T(d))) * .35 + np.sin(2 * np.pi * f * T(d)) for f in (233, 294)); k = np.ones(48) / 48; x = np.convolve(x, k, 'same') * np.minimum(1, np.minimum(T(d) / .03, (d - T(d)) / .06)); put(x / np.abs(x).max(), at, g)
def engine(a, b, g0, g1): d = b - a; x = band(d, 45, 190); put(x * np.linspace(g0, g1, len(x)) ** 1.3, a, 1)
engine(0, 3.32, .12, .34); horn(2.5, .75, .10); [click(x, .2) for x in (1.6, 1.95, 2.25)]
rewind(3.3, 3.7); clink(4.4, .02, 1700); click(Q['give'], .22); tone(1320, .5, 8, .03, Q['give'] + .02)
clink(Q['spill'] + .16, .06); put(soft(.4, 500, 2400), 8.72, .05); rewind(9.15, 9.5, .07)
put(soft(.9, 260, 1100), 13.1, .03); clink(Q['kettle'], .05, 760); put(thud(120, .12, 30), Q['elbow'], .16)
for i, a in enumerate(np.arange(16.6, 18.2, .55)): put(thud(95, .07, 45), a, .05)
def ha(at, n, g, f, pan):  # soft laughing, far away
    for i in range(n): d = .1; x = (np.sin(2 * np.pi * f * (1 - .02 * i) * T(d)) + .5 * np.sin(4 * np.pi * f * T(d)) + .25 * np.sin(6 * np.pi * f * T(d)) + .5 * band(d, 600, 1800)) * np.hanning(int(d * SR)); put(x, at + i * .165, g * (1 - .07 * i), pan)
ha(19.45, 5, .035, 330, -.6); ha(19.6, 4, .03, 250, .5); ha(23.35, 5, .035, 330, -.6); ha(23.45, 4, .03, 250, .6); ha(23.5, 5, .025, 290, 0)
click(Q['undo1'], .28); rewind(25.0, 25.4); click(Q['undo2'], .28); rewind(32.05, 32.5); click(Q['undo3'], .28); rewind(38.6, 39.0)
put(thud(88, .15, 24), Q['bump'], .24); [put(thud(130 + i * 14, .07, 45), Q['bump'] + .62 + i * .07, .1) for i in range(4)]
put(soft(.25, 700, 2800), Q['juice'] - .05, .06)
for a in np.arange(41.7, 42.95, .52): put(thud(95, .07, 45), a, .06)
engine(43.0, 45.9, .10, .42); horn(43.15, .8, .13); [click(x, .24) for x in (Q['clickB'], 44.72, 44.95)]; horn(45.35, .55, .10)
n0, n1 = int(Q['black'] * SR), int(46.6 * SR); out[n0:n1] = 0        # nothing at all
for a in (46.75, 47.2): put(thud(95, .07, 45), a, .06)
put(soft(.16, 500, 2200), Q['grab'] - .06, .16); put(thud(100, .12, 26), Q['grab'], .2)
d = 1.5; x = band(d, 60, 420); e = np.exp(-((T(d) - .62) / .27) ** 2); put(x * e, Q['truck'] - .5, .5); put(band(d, 400, 1800) * e, Q['truck'] - .4, .07)
put(soft(.5, 500, 1600), 49.9, .02); tone(1320, .4, 9, .016, Q['open'] + .1)
clink(56.5, .025, 760); clink(Q['kettle2'], .05, 760); put(thud(120, .12, 30), Q['elbow2'], .16)
env = np.convolve(np.abs(voice), np.ones(4800) / 4800, 'same'); duck = 1 - .4 * np.clip(env * 12, 0, 1); fade = np.clip((DUR - .05 - t) / .6, 0, 1)
x = (np.tanh(out * duck[:, None]) + voice[:, None] * 1.25) * fade[:, None]; sf.write(D + 'mix.wav', x / np.abs(x).max() * .9, SR)
db = lambda v: round(20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9), 1); on = env > .02; print('voice', db(voice[on] * 1.25), 'dB | everything else while they speak', db((out * duck[:, None])[on]), 'dB | loudest other 0.1 s', round(max(db(out[i:i + 4800]) for i in range(0, N - 4800, 4800)), 1))
