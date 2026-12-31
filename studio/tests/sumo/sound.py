# Sound of the sumo fight, version 2. The owner: "the sounds and effects are too much". So: the voice, a soft hall, one sound for each moment that matters, and silence.
import json, os, numpy as np, soundfile as sf
H = os.path.dirname(os.path.realpath(__file__)); D = H + '/audio/'; Q = json.load(open(H + '/cues.json')); SR = 48000; DUR = Q['dur']; N = int(DUR * SR); t = np.arange(N) / SR; r = np.random.default_rng(5); out = np.zeros((N, 2)); voice = np.zeros(N); T = lambda d: np.arange(int(d * SR)) / SR
for k, a in Q['say'].items():
    x, sr = sf.read(f'{D}{k}.wav'); x = np.interp(np.arange(int(len(x) / sr * SR)) / SR, np.arange(len(x)) / sr, x); i = int(a * SR); n = min(len(x), N - i); voice[i:i + n] += x[:n]
def band(d, lo, hi): n = int(d * SR); X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 4) * (f / lo) ** 2 / (1 + (f / lo) ** 2); x = np.fft.irfft(X, n); return x / np.abs(x).max()
def put(x, at, g=1, pan=0):
    i = int(at * SR); n = min(len(x), N - i)
    if n > 0: out[i:i + n, 0] += x[:n] * g * (1 - pan * .5); out[i:i + n, 1] += x[:n] * g * (1 + pan * .5)
ex = lambda d, k: np.exp(-T(d) * k) * np.minimum(1, T(d) / .004)
thud = lambda f, d, k: np.sin(2 * np.pi * (f * T(d) + 1.2 * (1 - np.exp(-T(d) * 14)))) * ex(d, k)
soft = lambda d, lo, hi: band(d, lo, hi) * np.hanning(int(d * SR))  # air moving, cloth, sliding
# the hall: one calm bed that swells three times (the push, the charge, the win) and goes away for the quiet part and the champion
lev = np.interp(t, [0, 1.6, 2.2, 4.2, 4.5, 5.4, 6.0, 7.0, 8.4, 9.4, 9.8, 12.3, 12.8, 13.3, 14.3, 15.0, 16.0, 16.5, DUR], [.4, .3, .45, .45, .2, .2, .55, .25, .3, .6, .03, .03, 1, 1.7, .9, .35, .25, 0, 0])
for s_ in (0, 1): out[:, s_] += sum(band(DUR, lo, hi) * g for lo, hi, g in ((240, 650, 1), (600, 1300, .45))) * lev * .1
def hit(at, g, f=52): put(thud(f, .7, 6) + .4 * thud(f * 2.6, .7, 13), at, g); put(band(.18, 160, 1500) * ex(.18, 26), at, g * .4)
def clap(at, g): put(band(.09, 500, 2600) * ex(.09, 48), at, g); put(thud(120, .12, 28), at, g * .8)
hit(Q['stomp'], .5); put(thud(90, .16, 20), 2.44, .16)                      # his foot. Our hero lands
for x in (3.08, 3.24): put(thud(84, .1, 34), x, .14)                         # two quick steps
clap(Q['ram'], .22); hit(Q['palm'], .6); clap(Q['palm'], .3)                 # you push, then he pushes
put(soft(.75, 350, 1900) , Q['heel'] - .05, .13)                             # the slide
for x in (7.25, 7.95): put(thud(52, .2, 15), x, .22); put(thud(46, .2, 16), x + .14, .14)  # heartbeat
for i, x in enumerate(Q['steps']): put(thud(50, .4, 9), x, .2 + i * .06)     # he comes
put(soft(.5, 500, 1700), 9.8, .035)                                          # one breath
put(soft(1.0, 110, 520), 10.75, .16); clap(Q['tap'], .09)                    # time slows, a hand on his back
hit(Q['crash'], .55, 47)                                                     # he lands
for a in np.arange(12.95, 14.6, .05): put(band(.03, 700, 2600) * ex(.03, 110), a + r.uniform(0, .05), .022 * r.uniform(.4, 1) * np.sin((a - 12.8) / 1.95 * np.pi), r.uniform(-1, 1))  # soft clapping
put(sum(np.sin(2 * np.pi * f * T(.2)) * ex(.2, 26 + i * 12) / (i + 1) for i, f in enumerate((880, 1460))), Q['tilt'] + .2, .06)  # one wooden knock: there she is
hit(Q['boom'], .55, 44)
n0 = int(Q['cut'] * SR); out[n0:] *= np.exp(-np.arange(N - n0) / SR * 9)[:, None]
env = np.convolve(np.abs(voice), np.ones(4800) / 4800, 'same'); duck = 1 - .4 * np.clip(env * 12, 0, 1)
x = np.tanh(out * duck[:, None]) + voice[:, None] * 1.25; sf.write(D + 'mix.wav', x / np.abs(x).max() * .9, SR)
db = lambda v: round(20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9), 1); on = env > .02; print('voice', db(voice[on] * 1.25), 'dB | everything else while he speaks', db((out * duck[:, None])[on]), 'dB')
