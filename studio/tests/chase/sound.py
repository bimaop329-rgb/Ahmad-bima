# Sound of the movement test, all made in code. python sound.py -> audio/mix.wav
import json, os, numpy as np, soundfile as sf
D = os.path.dirname(os.path.realpath(__file__)) + '/audio/'; SR = 48000; DUR = 14.6; N = int(DUR * SR); t = np.arange(N) / SR; r = np.random.default_rng(8); v, _ = sf.read(D + 'voice.wav'); v = np.interp(t, np.arange(len(v)) / 24000, v); out = np.zeros((N, 2)); T = lambda d: np.arange(int(d * SR)) / SR
def band(d, lo, hi): n = int(d * SR); X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 4) * (f / lo) ** 2 / (1 + (f / lo) ** 2); x = np.fft.irfft(X, n); return x / np.abs(x).max()
def put(x, at, g=1, pan=0):
    i = int(at * SR); n = min(len(x), N - i)
    if n > 0: out[i:i + n, 0] += x[:n] * g * (1 - pan * .5); out[i:i + n, 1] += x[:n] * g * (1 + pan * .5)
env = lambda *p: np.interp(t, *zip(*p)); boom = lambda f=50, d=1.4, k=3.2: np.sin(2 * np.pi * (f * T(d) + 16 * (1 - np.exp(-T(d) * 10)))) * np.exp(-T(d) * k)
put(band(DUR, 30, 170) * env((0, .2), (11.1, .2), (11.2, .1), (13.9, .14), (14.0, 0), (15, 0)), 0)
step = lambda f=90: (np.sin(2 * np.pi * f * T(.12)) + .6 * band(.12, 150, 1500)) * np.exp(-T(.12) * 38)
for a, b, n in ((0, 1.72, 2), (1.72, 2.82, 3), (2.82, 4.18, 2), (4.18, 6.5, 2), (6.5, 8.1, 6)):
    for k in range(n):
        x = a + k * .11
        while x < b:
            if not (2.82 + .42 < x < 2.82 + .95 and k == 0): put(step(80 + 14 * k), x, .3 if k == 0 else .13, (-1) ** k * .5)
            x += .297 + r.uniform(-.012, .012)
x = 11.2
while x < 12.8: put(step(70), x, .34); put(band(.05, 1800, 5000) * np.hanning(int(.05 * SR)), x + .04, .05); x += .548
lamp = lambda: band(.05, 2000, 8000) * np.exp(-T(.05) * 60)  # each lamp dying: click and low thud
for a in (.35, .95, 1.5, 2.1, 2.7, 4.5, 5.1, 5.75, 6.4, 7.0, 7.6, 11.2, 11.62, 12.04, 12.46): put(lamp(), a, .22, r.uniform(-.6, .6)); put(boom(62, .5, 9), a, .22)
def crash(a, g): put(boom(58, 1.0, 5), a, .7 * g); put(band(.5, 200, 3500) * np.exp(-T(.5) * 11), a, .5 * g); [put(band(.06, 500, 3000) * np.exp(-T(.06) * 50), a + .12 + r.uniform(0, .5), .12 * g, r.uniform(-.8, .8)) for _ in range(9)]
crash(.78, .8); crash(7.25, .8); put(step(70), 3.77, .7); crash(8.42, 1.15)
whoosh = lambda d: band(d, 300, 2600) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 2
for a, d, g in ((1.6, .28, .2), (2.7, .26, .2), (3.2, .5, .16), (4.06, .28, .2), (5.3, .28, .2), (5.58, .24, .2), (6.38, .28, .22), (7.92, .3, .2), (9.45, .28, .18), (9.62, .22, .14), (10.18, .22, .12)): put(whoosh(d), a, g)
for i in range(7): put(band(.05, 700, 3200) * np.exp(-T(.05) * 55), 8.92 + i * .092, .24, .2)  # the handle
# music: a chase pulse that stops dead when Victor appears
hz = lambda n: 110 * 2 ** (n / 12); pluck = lambda f, d=.22: np.tanh(2.2 * sum(np.sin(2 * np.pi * f * q * T(d)) / q for q in (1, 2, 3))) * np.exp(-T(d) * 15)
line = [0, 0, 12, 0, 3, 0, 10, 0, 0, 0, 12, 0, 7, 6, 3, 1]; b = 60 / 152 / 2; i = 0; x = .05
while x < 9.5:
    put(pluck(hz(line[i % 16] + (0 if x < 4.2 else 3 if x < 6.5 else 5))), x, .075, (-1) ** i * .25)
    if i % 4 == 0: put(boom(54, .35, 11), x, .42)
    if i % 8 == 4: put(band(.16, 900, 5000) * np.exp(-T(.16) * 24), x, .11)
    if i % 2: put(band(.03, 6000, 11000) * np.exp(-T(.03) * 90), x, .035, .4)
    x += b; i += 1
pad = lambda ns, d: sum(np.sin(2 * np.pi * hz(n) * q * T(d) + n) for n in ns for q in (1, 1.004, 2)) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** .5
put(pad([0, 3, 7], 4.2), 0, .014); put(pad([3, 7, 10], 2.4), 4.1, .016); put(pad([5, 8, 12], 3.2), 6.4, .018); put(boom(44, 2.2, 2), 11.12, .55); put(pad([0, 1, 7], 3), 11.1, .024)
rise = lambda d: np.sin(2 * np.pi * np.cumsum(np.linspace(190, 760, int(d * SR))) / SR) * np.linspace(0, 1, int(d * SR)) ** 2; put(rise(1.1), 12.9, .06); put(band(1.1, 800, 5000) * np.linspace(0, 1, int(1.1 * SR)) ** 3, 12.9, .12)
for i, a in enumerate(np.arange(12.95, 13.95, .2)): put(boom(58, .2, 18), a, .3)
put(boom(40, .6, 4), 14.0, .8); duck = 1 - .5 * np.clip(np.convolve(np.abs(v), np.ones(4800) / 4800, 'same') * 12, 0, 1); x = out * duck[:, None] + v[:, None] * 1.0; sf.write(D + 'mix.wav', x / np.abs(x).max() * .9, SR)
