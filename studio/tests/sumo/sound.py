# Sound of the sumo fight, all made in code. python sound.py -> audio/mix.wav      Every hit sits on a time from cues.json
import json, os, numpy as np, soundfile as sf
H = os.path.dirname(os.path.realpath(__file__)); D = H + '/audio/'; Q = json.load(open(H + '/cues.json')); SR = 48000; DUR = Q['dur']; N = int(DUR * SR); t = np.arange(N) / SR; r = np.random.default_rng(5); out = np.zeros((N, 2)); voice = np.zeros(N); T = lambda d: np.arange(int(d * SR)) / SR
for k, a in Q['say'].items():
    x, sr = sf.read(f'{D}{k}.wav'); x = np.interp(np.arange(int(len(x) / sr * SR)) / SR, np.arange(len(x)) / sr, x); i = int(a * SR); n = min(len(x), N - i); voice[i:i + n] += x[:n] * (1.1 if k == 'move' else 1)
def band(d, lo, hi): n = int(d * SR); X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 4) * (f / lo) ** 2 / (1 + (f / lo) ** 2); x = np.fft.irfft(X, n); return x / np.abs(x).max()
def put(x, at, g=1, pan=0):
    i = int(at * SR); x = x[max(0, -i):]; i = max(0, i); n = min(len(x), N - i)
    if n > 0: out[i:i + n, 0] += x[:n] * g * (1 - pan * .5); out[i:i + n, 1] += x[:n] * g * (1 + pan * .5)
ex = lambda d, k: np.exp(-T(d) * k); boom = lambda f=50, d=1.4, k=3.2: np.sin(2 * np.pi * (f * T(d) + 16 * (1 - np.exp(-T(d) * 10)))) * ex(d, k); sine = lambda f, d, k: np.sin(2 * np.pi * f * T(d)) * ex(d, k)
whoosh = lambda d, lo=300, hi=2600: band(d, lo, hi) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 2
slap = lambda g=1: (band(.16, 700, 5200) * ex(.16, 38) + .8 * sine(170, .16, 26)) * g
def taiko(at, g=1, f=72, pan=0): put(np.tanh(1.6 * boom(f, .7, 7)) + .35 * band(.7, 150, 1400) * ex(.7, 45), at, .5 * g, pan)
def clack(at, g=1): put(sum(sine(f, .16, 30 + i * 12) / (i + 1) for i, f in enumerate((1180, 1960, 3150))), at, .16 * g)
# the hall: hundreds of voices. level follows the picture
lev = np.interp(t, [0, .9, 1.7, 1.95, 2.4, 3.0, 3.5, 4.3, 4.45, 5.5, 5.65, 6.4, 7.0, 8.4, 9.5, 9.7, 10.6, 11.4, 11.5, 12.0, 12.62, 12.9, 13.2, 14.4, 14.7, 16.6, 16.9, 17.1, 18.2, 18.3, DUR], [.7, .55, .3, .9, .5, .5, .8, .5, .22, .3, .95, .6, .32, .6, 1, .12, .06, .06, .3, .75, .9, 1.35, 1.6, 1.25, .6, .5, .12, .04, .04, .9, .9])
roar = sum(band(DUR, lo, hi) * (.75 + .25 * np.interp(t, np.arange(0, DUR + .2, .09), r.random(int(DUR / .09) + 3)[:len(np.arange(0, DUR + .2, .09))])) * g for lo, hi, g in ((260, 700, 1), (600, 1500, .7), (1400, 3200, .32)))
for s_ in (0, 1): out[:, s_] += np.roll(roar, s_ * 3100) * lev * .15
def shout(at, f, d=.45, g=.03, pan=0): p = f * (1 + .25 * np.sin(np.linspace(0, np.pi, int(d * SR)))) ; ph = 2 * np.pi * np.cumsum(p) / SR; x = sum(np.sin(ph * q) / q ** .7 * np.exp(-((q * f - 900) / 900) ** 2) for q in range(1, 12)); put(x * np.sin(np.linspace(0, np.pi, int(d * SR))) ** .7, at, g, pan)
for a, b, n in ((1.95, 2.5, 9), (3.45, 4.2, 6), (5.6, 6.6, 12), (8.5, 9.5, 14), (12.6, 14.4, 46), (18.22, 18.4, 10)): [shout(r.uniform(a, b), r.choice([220, 262, 330, 392, 494]) * r.uniform(.9, 1.1), r.uniform(.3, .7), .022, r.uniform(-1, 1)) for _ in range(n)]
for a in np.arange(12.95, 14.5, .021): put(band(.02, 900, 4800) * ex(.02, 160), a + r.uniform(0, .02), .07 * r.uniform(.3, 1), r.uniform(-1, 1))  # clapping
# opening: wooden clappers, then the leg goes up and the ring shakes
clack(.02); clack(.5, .8); clack(.82, .8); put(whoosh(.7, 150, 1100), 1.05, .2); put(whoosh(.16, 400, 3600), Q['stomp'] - .14, .4)
def quake(at, g=1): put(boom(44, 1.6, 3), at, 1.25 * g); put(band(.6, 90, 1500) * ex(.6, 9), at, .8 * g); put(slap(), at, .45 * g); [put(band(.04, 500, 3000) * ex(.04, 70), at + .1 + r.uniform(0, .5), .12 * g, r.uniform(-.6, .6)) for _ in range(9)]
quake(Q['stomp']); up = np.linspace(0, 1, int(.3 * SR)); put(np.sin(2 * np.pi * np.cumsum(280 + 520 * up) / SR) * np.sin(up * np.pi), Q['hop'] + .02, .07); put(boom(80, .3, 12), 2.44, .5); put(slap(.5), 2.44, .4)
put(np.sin(2 * np.pi * np.cumsum(np.linspace(330, 190, int(.16 * SR))) / SR) * np.hanning(int(.16 * SR)), 2.66, .09)  # he swallows
# you push: three quick steps, the soft wall, feet that slip
for i, x in enumerate((3.06, 3.2, 3.33)): put(boom(84, .14, 26), x, .6); put(band(.08, 300, 2600) * ex(.08, 50), x, .3)
put(whoosh(.3), 3.1, .3); put(slap(), Q['ram'], .55); put(boom(62, .5, 9), Q['ram'], .8); w = T(.7); put(np.sin(2 * np.pi * (95 * w + 5 * np.sin(2 * np.pi * 7 * w) * np.exp(-w * 5))) * np.exp(-w * 6), Q['ram'] + .02, .4)
for x in np.arange(3.62, 4.26, .11): put(band(.07, 900, 3800) * np.hanning(int(.07 * SR)), x, .15, r.uniform(-.3, .3)); put(np.sin(2 * np.pi * np.cumsum(np.linspace(1500, 1050, int(.06 * SR))) / SR) * np.hanning(int(.06 * SR)), x + .02, .035)
put(np.sin(2 * np.pi * np.cumsum(np.linspace(150, 260, int(.55 * SR)) * (1 + .03 * np.sin(np.arange(int(.55 * SR)) / SR * 150))) / SR) * np.sin(np.linspace(0, np.pi, int(.55 * SR))), 3.66, .05)
put(sine(620, .12, 24), 4.5, .1); put(sine(830, .2, 16), 4.57, .1)  # the eyebrow
# then he pushes
put(whoosh(.4, 150, 900), 5.02, .3); put(whoosh(.18, 400, 3800), Q['palm'] - .16, .5); put(slap(1.2), Q['palm'], 1.0); put(boom(50, 1.1, 4), Q['palm'], 1.35); put(band(.4, 160, 3000) * ex(.4, 11), Q['palm'], .7); put(whoosh(.62, 400, 3800), Q['palm'] + .06, .5, .5)
d = Q['rope'] - Q['heel']; put(boom(66, .5, 9), Q['heel'], .8); put(band(d + .1, 350, 3400) * np.linspace(1, .15, int((d + .1) * SR)) ** 1.2 * (.7 + .3 * np.sin(np.arange(int((d + .1) * SR)) / SR * 190)), Q['heel'], .5); put(boom(74, .3, 13), Q['rope'], .5)
for x in list(r.uniform(7.02, 7.3, 6)) + list(r.uniform(7.4, 7.75, 8)): put(band(.03, 900, 5000) * ex(.03, 90), x, .17, r.uniform(-.3, .3))
put(band(.35, 200, 900) * np.hanning(int(.35 * SR)), 7.08, .2); put(np.sin(2 * np.pi * np.cumsum(np.linspace(90, 78, int(.5 * SR)) * (1 + .1 * r.standard_normal(int(.5 * SR)).cumsum() * .001)) / SR) * np.hanning(int(.5 * SR)), 7.3, .12)
for x in (7.12, 7.42, 7.72, 8.0, 8.25): put(boom(52, .22, 15), x, .5); put(boom(46, .22, 16), x + .13, .34)  # heart
put(whoosh(.3, 500, 4000), 8.3, .32); put(whoosh(.3, 500, 4000), 2.87, .32)
# here he comes
for i, x in enumerate(Q['steps']): put(boom(46, .55, 7), x, .7 + i * .16); put(band(.2, 120, 1600) * ex(.2, 18), x, .4 + i * .08)
g_ = np.linspace(0, 1, int(1.1 * SR)); put(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(82 + 40 * g_ + 5 * np.sin(g_ * 300)) / SR)) * g_ * (1 - g_ ** 14), 8.5, .1)
# quiet: air sucked out, one breath, the world slowed down
put((band(.4, 300, 3500) * np.linspace(0, 1, int(.4 * SR)) ** 3), 9.24, .3); put(band(.62, 500, 2400) * np.sin(np.linspace(0, np.pi, int(.62 * SR))) ** 2, 9.76, .1); put(sine(1760, 1.2, 4), 10.24, .05); put(sine(2640, 1.0, 5), 10.24, .025)
put(boom(38, 1.6, 1.8), 10.78, .8); put(whoosh(.95, 90, 700), 10.8, .5); [put(boom(40, .4, 9), x, .5) for x in (11.02, 11.3)]; put(slap(.8), Q['tap'], .4); put(boom(70, .4, 10), Q['tap'], .5); put(whoosh(.4, 250, 2600), 11.62, .45)
# he trips, flies, lands
put(band(.14, 500, 3800) * ex(.14, 26), Q['trip'], .5); put(boom(70, .3, 12), Q['trip'], .6); f_ = np.linspace(0, 1, int(.5 * SR)); put(np.sin(2 * np.pi * np.cumsum(620 - 330 * f_) / SR) * np.sin(f_ * np.pi), 12.1, .05); put(whoosh(.45, 200, 1800), 12.14, .4); quake(Q['crash'], 1.15); [put(band(.12, 200, 1500) * ex(.12, 30), Q['crash'] + .15 + r.uniform(0, .5), .25, r.uniform(-.5, .5)) for _ in range(5)]
put(whoosh(.2, 400, 2600), Q['jump'] - .06, .2); put(boom(80, .25, 13), 13.72, .4)
for i in range(16): put(whoosh(.22, 250, 1600), r.uniform(12.9, 14.6), .07, r.uniform(-1, 1)); put(boom(95, .12, 30) * .6 + band(.12, 150, 900) * ex(.12, 40), r.uniform(13.4, 15.9), .12, r.uniform(-1, 1))
# the champion: silence, a tilt, a little clack, and the biggest hit of all
put(band(.3, 200, 1200) * np.hanning(int(.3 * SR)), 16.58, .12); put(whoosh(.3, 400, 3000), Q['tilt'] - .06, .24); clack(Q['tilt'] + .22, .9); put(sine(196, 1.0, 3) + .5 * sine(208, 1.0, 3), Q['tilt'] + .2, .09); [put(band(.02, 1500, 6000) * ex(.02, 150), 17.24 + i * .045, .22) for i in range(4)]; put(whoosh(.5, 150, 1300), 17.5, .22); put(whoosh(.14, 500, 4000), Q['boom'] - .13, .45)
quake(Q['boom'], 1.7)
# drums: they drive the fight and stop when it gets quiet
b = 60 / 148 / 2; pat = [1, 0, .5, .5, 1, 0, .6, 0, 1, .4, .5, .4, 1, 0, .8, .7]
def drums(a, z, g=1, f=72):
    x, i = a, 0
    while x < z - .02:
        v = pat[i % 16]
        if v: taiko(x, g * v, f * (1 if v > .7 else 1.35), (-1) ** i * .3)
        x += b; i += 1
drums(.06, 1.75, .55); drums(3.02, 4.2, .6); drums(5.72, 6.9, .7); drums(8.48, 9.6, .95, 66); drums(12.98, 14.4, .75, 80)
# a low plucked line under it, and bright notes when he wins
hz = lambda n: 110 * 2 ** (n / 12); pluck = lambda f, d=.35: np.tanh(2 * sum(np.sin(2 * np.pi * f * q * T(d)) / q ** 1.2 for q in (1, 2, 3, 4))) * ex(d, 11)
for a, z, L_ in ((.06, 1.75, (0, 0, 5, 0, 7, 0, 10, 7)), (5.72, 6.9, (0, 1, 0, 5, 0, 1, 0, 7)), (8.48, 9.6, (0, 0, 1, 0, 5, 5, 6, 7))):
    for i, x in enumerate(np.arange(a, z, b)): put(pluck(hz(L_[i % 8])), x, .075, .25 * (-1) ** i)
for i, n in enumerate((12, 17, 19, 22, 24, 22, 24, 29)): put(pluck(hz(n), .5), 13.0 + i * b, .09, .3 * (-1) ** i)
for i, n in enumerate((12, 17, 19)): put(sine(hz(n), 2.2, 1.6), 14.6 + i * .07, .035)
n0 = int(Q['cut'] * SR); fd = int(.02 * SR); keep = out.copy(); out[n0:] *= 0; tail = np.arange(N - n0) / SR; out[n0:] += (np.sin(2 * np.pi * 41 * tail) * np.exp(-tail * 9) * .7)[:, None]
duck = 1 - .45 * np.clip(np.convolve(np.abs(voice), np.ones(3600) / 3600, 'same') * 12, 0, 1); x = np.tanh(out * duck[:, None] * .85) + voice[:, None] * 1.2; sf.write(D + 'mix.wav', x / np.abs(x).max() * .9, SR); print('ok', DUR)
