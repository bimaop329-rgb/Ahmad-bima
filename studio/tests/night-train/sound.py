# All sound made in code. python sound.py -> audio/mix.wav (voice, train, tunnel, lights, music)
import json, os, numpy as np, soundfile as sf
D = os.path.dirname(os.path.realpath(__file__)) + '/audio/'; SR = 48000; J = json.load(open(D + 'lines.json')); N = int(J['total'] * SR); t = np.arange(N) / SR; r = np.random.default_rng(4); v, _ = sf.read(D + 'voice.wav'); v = np.interp(t, np.arange(len(v)) / 24000, v)
def band(n, lo, hi):
    X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X *= 1 / (1 + (f / hi) ** 4) * (f / lo) ** 2 / (1 + (f / lo) ** 2); x = np.fft.irfft(X, n); return x / np.abs(x).max()
env = lambda pts: np.interp(t, *zip(*pts)); out = np.zeros((N, 2))
def put(x, at, g=1, pan=0): i = int(at * SR); n = min(len(x), N - i); out[i:i + n, 0] += x[:n] * g * (1 - pan * .5); out[i:i + n, 1] += x[:n] * g * (1 + pan * .5)
# train: rumble and the two-beat rail click. louder and hollow inside the tunnel
tun = env([(0, 0), (8.5, 0), (8.9, 1), (13.8, 1), (14.1, 0), (25.9, 0), (26.1, 1), (30, 1)]); ext = env([(0, 0), (5.2, 0), (5.3, 1), (8.55, 1), (8.65, 0), (30, 0)]); end = env([(0, 0), (.4, 1), (26.5, 1), (26.6, 0), (30, 0)])
put(band(N, 30, 170) * (.17 + .22 * tun + .12 * ext) * end, 0); put(band(N, 300, 1600) * (.015 + .1 * tun + .05 * ext) * end, 0)
def click(f): n = int(.09 * SR); k = np.arange(n) / SR; return np.exp(-k * 55) * (np.sin(2 * np.pi * f * k) + .5 * band(n, 200, 2500))
T = .3
while T < 26.4:
    for d, f in ((0, 120), (.13, 105)): put(click(f), T + d, .1 + .12 * float(np.interp(T, t, tun)) + .06 * float(np.interp(T, t, ext)), .3)
    T += .62
def tone(f, d, a=.01, rel=6, h=(1, .4, .2)): k = np.arange(int(d * SR)) / SR; return np.minimum(k / a, 1) * np.exp(-k * rel) * sum(g * np.sin(2 * np.pi * f * (i + 1) * k) for i, g in enumerate(h))
wh = lambda d: sum(np.sin(2 * np.pi * f * np.arange(int(d * SR)) / SR) for f in (311, 370, 466)) * np.interp(np.arange(int(d * SR)) / SR, [0, .08, d - .25, d], [0, 1, .8, 0]); put(wh(1.1), 5.35, .035); put(band(int(1.4 * SR), 80, 900) * np.linspace(0, 1, int(1.4 * SR)) ** 2, 7.2, .3)
# lights: buzz, then the cut
for a, b, g in ((9.15, 9.75, .06), (14.08, 14.35, .07), (26.0, 26.5, .07)): n = int((b - a) * SR); k = np.arange(n) / SR; put(np.sign(np.sin(2 * np.pi * 100 * k)) * (np.sin(2 * np.pi * 13 * k) > -.2) * .6 + band(n, 1500, 6000) * .4, a, g)
boom = lambda: (lambda k: np.sin(2 * np.pi * (52 * k + 14 * (1 - np.exp(-k * 9)))) * np.exp(-k * 2.6))(np.arange(int(1.8 * SR)) / SR)
for a, g in ((9.73, .75), (14.3, .3), (26.52, .8)): put(boom(), a, g)
for a in (9.9, 10.52, 11.14): put(band(int(.62 * SR), 200, 1300) * np.sin(np.linspace(0, np.pi, int(.62 * SR))) ** 2, a, .17)
for i in range(7): put(tone(55, .3, .004, 14, (1, .3)), 11.2 + i * .42, .32); put(tone(50, .3, .004, 14, (1, .3)), 11.33 + i * .42, .2)
# pen on the ticket
for i in range(11): put(band(int(.07 * SR), 2500, 7000) * np.hanning(int(.07 * SR)), 22.62 + i * .125, .07, .2)
# music: slow minor pulse, held strings, a rising line at the end
f0 = 440 * 2 ** (np.array([-24, -21, -17, -12, -9]) / 12); pad = lambda fs, d: sum(np.sin(2 * np.pi * f * q * (k := np.arange(int(d * SR)) / SR) + i) * g for i, f in enumerate(fs) for q, g in ((1, 1), (1.004, .8), (2, .25))) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** .6
for a, d, sh, g in ((.2, 5.4, 0, .02), (5.2, 4.6, -4, .02), (14.2, 5.4, -2, .022), (19.3, 5.6, -4, .022), (24.4, 2.2, -5, .026)): put(pad(f0 * 2 ** (sh / 12), d), a, g)
notes = [0, 3, 7, 12, 10, 7, 3, 7]
for i, a in enumerate(np.arange(.6, 9.3, .31)): put(tone(220 * 2 ** ((notes[i % 8]) / 12), .8, .004, 7), a, .028, (-1) ** i * .5)
for i, a in enumerate(np.arange(15.2, 25.9, .31)): put(tone(220 * 2 ** ((notes[i % 8] - 2) / 12), .8, .004, 7), a, .028, (-1) ** i * .5)
put(pad(np.array([233, 247, 262, 277]), 1.6), 10.9, .035); duck = 1 - .45 * np.clip(np.convolve(np.abs(v), np.ones(4800) / 4800, 'same') * 14, 0, 1); x = out * duck[:, None] + v[:, None] * .95; sf.write(D + 'mix.wav', x / np.abs(x).max() * .92, SR)
