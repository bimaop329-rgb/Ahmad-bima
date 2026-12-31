# Sound of the station test, all made in code. python sound.py -> audio/mix.wav
# Every hit sits on a time from cues.json, every footstep on a foot landing in the recorded movement (marks.json, made by: node ../../engine/render.js . bake marks)
import json, os, numpy as np, soundfile as sf
H = os.path.dirname(os.path.realpath(__file__)); D = H + '/audio/'; Q = json.load(open(H + '/cues.json')); K = json.load(open(H + '/marks.json')); SR = 48000; DUR = Q['dur']; N = int(DUR * SR); t = np.arange(N) / SR; r = np.random.default_rng(8); out = np.zeros((N, 2)); voice = np.zeros(N); T = lambda d: np.arange(int(d * SR)) / SR
for k, a in Q['say'].items():
    x, sr = sf.read(f'{D}{k}.wav'); x = np.interp(np.arange(int(len(x) / sr * SR)) / SR, np.arange(len(x)) / sr, x)
    if k == 'welcome': e = np.zeros(len(x) + SR // 2); e[:len(x)] += x; [e.__setitem__(slice(int(d * SR), int(d * SR) + len(x)), e[int(d * SR):int(d * SR) + len(x)] + g * x) for d, g in ((.09, .22), (.19, .14), (.31, .08))]; x = e
    i = int(a * SR); n = min(len(x), N - i); voice[i:i + n] += x[:n]
def band(d, lo, hi): n = int(d * SR); X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 4) * (f / lo) ** 2 / (1 + (f / lo) ** 2); x = np.fft.irfft(X, n); return x / np.abs(x).max()
def put(x, at, g=1, pan=0):
    i = int(at * SR); x = x[max(0, -i):]; i = max(0, i); n = min(len(x), N - i)
    if n > 0: out[i:i + n, 0] += x[:n] * g * (1 - pan * .5); out[i:i + n, 1] += x[:n] * g * (1 + pan * .5)
env = lambda *p: np.interp(t, *zip(*p)); ex = lambda d, k: np.exp(-T(d) * k); boom = lambda f=50, d=1.4, k=3.2: np.sin(2 * np.pi * (f * T(d) + 16 * (1 - np.exp(-T(d) * 10)))) * ex(d, k); hz = lambda n: 110 * 2 ** (n / 12); sine = lambda f, d, k: np.sin(2 * np.pi * f * T(d)) * ex(d, k)
whoosh = lambda d, lo=300, hi=2600: band(d, lo, hi) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 2
A, L, S, F, C, X = Q['takeoff'], Q['land'], Q['slam'], Q['floor'], Q['clunk'], Q['cut']
# the hall: a wash of people and steam, muffled when he is inside, gone after the lock
put(band(DUR, 180, 900) * env((0, .16), (4.8, .16), (4.95, .05), (5.4, .05), (5.6, .16), (8.2, .16), (8.35, .05), (F, .02), (DUR, 0)) * (1 + .35 * np.interp(t, np.arange(0, DUR + 1, .16), r.random(int(DUR / .16) + 7)[:len(np.arange(0, DUR + 1, .16))])), 0)
put(band(DUR, 28, 150) * env((0, .05), (F, .05), (F + .1, .2), (11.9, .24), (C + .1, .34), (X - .05, .4), (X, 0), (DUR, 0)), 0)
for a in (.05, .67, 1.28): put(band(.03, 1800, 6000) * ex(.03, 130), a, .34, -.2); put(sine(1900, .05, 90), a, .1)  # the clock
put(sine(392, 1.6, 2.4) + .5 * sine(784, 1.6, 3.5), .02, .05); put(whoosh(.3), .82, .16); put(boom(60, .5, 9), 1.45, .3)
def step(x, g, f=82): put((np.sin(2 * np.pi * f * T(.11)) * .9 + .75 * band(.11, 250, 2600)) * ex(.11, 42), x, g, r.uniform(-.25, .25))
for i, x in enumerate(K['steps']): step(x, .62 if x < F else .34, 82 + 9 * (i % 2))
put(whoosh(.34), Q['go'] - .1, .34); put(boom(66, .4, 11), Q['go'], .5)
for c in K['cuts'][3:9]: put(whoosh(.24, 500, 4000), c - .13, .17, r.uniform(-.5, .5))
# jump: push-off, everything sucked quiet with one heartbeat at the top, then the landing
put(whoosh(.5, 200, 1800), A - .05, .38); step(A, .7, 70); put(np.cumsum(band(.6, 60, 500))[:int(.6 * SR)] * 0, A); put(boom(48, .4, 9), 4.98, .5); put(boom(44, .4, 9), 5.2, .36); put(whoosh(.24, 300, 3000), 5.42, .3)
put(boom(58, .7, 7), L, .95); put(band(.3, 200, 3000) * ex(.3, 15), L, .5)
# gate: motor and beeps going down, then the slam
for x in (6.1, 6.34, 6.58, 6.82): put(np.sign(np.sin(2 * np.pi * 880 * T(.09))) * np.hanning(int(.09 * SR)), x, .06, .3)
put(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(np.linspace(130, 78, int(.8 * SR))) / SR)) * np.hanning(int(.8 * SR)), 6.1, .06); put(whoosh(.3, 200, 1800), 6.52, .3)
def metal(x, g, fs=(311, 523, 787, 1190, 1733)): put(sum(sine(f, .9, 6 + i * 3) / (i + 1) for i, f in enumerate(fs)), x, .26 * g); put(boom(60, .6, 8), x, .9 * g); put(band(.22, 400, 6000) * ex(.22, 24), x, .55 * g)
metal(S, 1)
# doors: hiss, then the dive, held breath, the crash and the bang behind him
put(band(1.35, 2500, 9000) * np.linspace(.3, 1, int(1.35 * SR)) ** 2, 7.42, .1); [put(sine(660 if i % 2 else 880, .16, 14), 7.42 + i * .17, .06) for i in range(3)]
put(whoosh(.55, 200, 2000), Q['launch'] - .06, .42); step(Q['launch'], .8, 68); put(boom(46, .4, 9), 8.44, .5); put(boom(43, .4, 9), 8.66, .38)
put(boom(52, 1.1, 5), F, 1.25); put(band(.5, 160, 3600) * ex(.5, 12), F, .8); [put(band(.05, 400, 2600) * ex(.05, 55), F + .1 + r.uniform(0, .45), .2, r.uniform(-.6, .6)) for _ in range(7)]; metal(Q['shut'] + .12, .75, (196, 294, 440, 830)); put(whoosh(.4, 200, 1400), F + .25, .2)
for x, g in ((10.5, .13), (10.98, .1)): put(band(.35, 500, 2600) * np.hanning(int(.35 * SR)), x, g)  # he breathes out
# the lock
metal(C, 1.15, (147, 233, 392, 622)); put(band(.05, 1500, 6000) * ex(.05, 80), C - .09, .4); put(boom(38, 2.6, 1.5), C, 1.0); [put(band(.03, 3000, 9000) * ex(.03, 100), C + .07 * i + .05, .14) for i in range(5)]
# music: a chase pulse on 160 beats, resolves on "made it", then cold strings
pluck = lambda f, d=.2: np.tanh(2.2 * sum(np.sin(2 * np.pi * f * q * T(d)) / q for q in (1, 2, 3))) * ex(d, 15); line = [0, 0, 12, 0, 3, 0, 10, 0, 0, 0, 12, 0, 7, 6, 3, 1]; b = 60 / 160 / 2; i = 0; x = Q['go']
while x < F - .1:
    q = .3 if 4.86 < x < 5.5 or 8.3 < x < F else 1; put(pluck(hz(line[i % 16] + (0 if x < 6 else 3))), x, .085 * q, (-1) ** i * .25)
    if i % 4 == 0 and q == 1: put(boom(54, .35, 11), x, .4)
    if i % 8 == 4 and q == 1: put(band(.16, 900, 5000) * ex(.16, 24), x, .13)
    if i % 2: put(band(.03, 6000, 11000) * ex(.03, 90), x, .035 * q, .4)
    x += b; i += 1
pad = lambda ns, d, up=1.004: sum(np.sin(2 * np.pi * hz(n) * q * T(d) + n) for n in ns for q in (1, up, 2)) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** .5
put(pad([0, 3, 7], 2.4), 0, .016); put(pad([0, 4, 7, 12], 2.0), 10.3, .02); [put(sine(hz(n + 24), 1.1, 4), 10.52 + k * .08, .045, k * .3 - .3) for k, n in enumerate((0, 4, 7))]
put(pad([0, 1, 7], 3.4, 1.012), C + .1, .026); put(pad([12, 13, 18], 2.3, 1.015), X - 2.25, .02); put(boom(42, 1.6, 3), Q['say']['welcome'] - .12, .5); put(boom(50, .7, 6), Q['turn'] + .2, .6); put(band(.14, 900, 4000) * np.hanning(int(.14 * SR)), Q['turn'] + .22, .3)
up = np.linspace(0, 1, int(1.2 * SR)); put(np.sin(2 * np.pi * np.cumsum(180 + 640 * up ** 2) / SR) * up ** 2, X - 1.2, .07); put(band(1.2, 700, 5000) * up ** 3, X - 1.2, .16); n0 = int(X * SR); out[n0:] = 0; put(boom(40, .65, 5), X, 1.1)
duck = 1 - .45 * np.clip(np.convolve(np.abs(voice), np.ones(3600) / 3600, 'same') * 12, 0, 1); x = np.tanh(out * duck[:, None] * .95) + voice[:, None] * 1.15; sf.write(D + 'mix.wav', x / np.abs(x).max() * .9, SR); print('ok', DUR)
