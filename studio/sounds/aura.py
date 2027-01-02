# the last sound of the film: her eyes light up. Ours, made from nothing but tones and noise.
# aura(L, tail): .9 s of air that is sucked in, a tenth of a second of nothing, THE BLOW (time 0 = LEAD), L seconds of a power that burns and grows, then a last deep blow that rings out over the black
import numpy as np, scipy.signal as sg
SR = 48000; LEAD = 1.0
def bp(x, lo, hi, n=2): return sg.sosfilt(sg.butter(n, [lo, hi], 'bp', fs=SR, output='sos'), x, axis=0)
def lp(x, f, n=2): return sg.sosfilt(sg.butter(n, f, 'lp', fs=SR, output='sos'), x, axis=0)
def T(s): return np.arange(int(s * SR)) / SR
def boom(f0, f1, s, k, drive=2.2): t = T(s); return np.tanh(drive * np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 16)) / SR) * np.exp(-t * k)) * np.minimum(1, t / .002)
def aura(L=3.0, tail=2.2, seed=9):
    q = np.random.default_rng(seed); n = int((LEAD + L + tail) * SR); o = np.zeros((n, 2))
    def add(x, at, g, pan=0.):
        x = x if x.ndim == 2 else np.stack([x * np.sqrt((1 - pan) / 2) * 1.414, x * np.sqrt((1 + pan) / 2) * 1.414], 1); i = int(at * SR); m = min(len(x), n - i); o[i:i + m] += x[:m] * g
    # in: air runs towards her, lower part first, and stops dead
    t = T(.9); u = t / .9; x = q.standard_normal((len(t), 2)); add((bp(x, 120, 700) * u[:, None] ** 2.2 * 1.2 + bp(x, 700, 3800) * u[:, None] ** 4.5 * .8) * np.minimum(1, (.9 - t) / .012)[:, None], LEAD - 1.0, .42)
    # the blow: three deep ones in one, and the crack on top that a tablet can play
    add(boom(210, 36, 2.4, 1.7, 3.0), LEAD, .95); add(boom(420, 74, .9, 5, 2.6), LEAD, .45); t = T(.5); x = q.standard_normal((len(t), 2)); add(bp(x, 300, 2600) * np.exp(-t * 13)[:, None], LEAD, .75); add(lp(x, 700) * np.exp(-t * 6)[:, None], LEAD, .8)
    # the power: thick low tones a little beside each other, driven hard, that open up like a mouth and tremble faster and faster
    t = T(L + .05); u = t / L; env = np.interp(t, [0, .03, .5, L - .02, L + .05], [0, .9, .7, 1.15, 0]); y = np.zeros((len(t), 2))
    for f, g in ((36.7, 1), (55., .8), (73.4, .9), (110., .55), (155.6, .35)):
        for c in range(3): a = f * 2 ** (q.uniform(-16, 16) / 1200) * (1 + .03 * u ** 3); ph = np.cumsum(np.full(len(t), a) if np.isscalar(a) else a) / SR + q.random(); s = 2 * (ph % 1) - 1; p = q.uniform(-.8, .8); y += np.stack([s * np.sqrt((1 - p) / 2), s * np.sqrt((1 + p) / 2)], 1) * g
    y = np.tanh(y * .9); lo = lp(y, 260, 3); mi = bp(y, 260, 900); hi = bp(y, 900, 3200); tr = 1 + .38 * np.sin(2 * np.pi * np.cumsum(7 + 11 * u ** 1.5) / SR); w = np.clip(u * 1.25, 0, 1)
    add((lo * .8 + mi * (.35 + .75 * w)[:, None] + hi * (.06 + .5 * w ** 2)[:, None]) * (env * tr)[:, None], LEAD, .62)
    # the fire of it: torn air that flares in uneven gusts on both sides
    x = q.standard_normal((len(t), 2)); gust = np.stack([np.interp(t, np.arange(0, L + .3, .07), .35 + q.random(len(np.arange(0, L + .3, .07))) ** 1.6) for _ in (0, 1)], 1); add((bp(x, 90, 420) * 1.5 + bp(x, 420, 1500) * .8 + bp(x, 1500, 5200) * (.18 + .35 * u)[:, None]) * gust * env[:, None], LEAD, .55)
    # many voices that sing one dark chord and rise with it
    y = np.zeros((len(t), 2))
    for f in (73.4, 146.8, 220., 311.1, 440.):
        for c in range(6): a = f * 2 ** (q.uniform(-15, 15) / 1200); ph = 2 * np.pi * (a * t + .005 * a / 5 * np.sin(2 * np.pi * (4.5 + q.random()) * t + 6 * q.random())) + 6 * q.random(); v = sum(np.sin(h * ph) / h * (np.exp(-((h * a - 620) / 190) ** 2) + .8 * np.exp(-((h * a - 1080) / 220) ** 2) + .16 * np.exp(-((h * a - 2700) / 420) ** 2) + .04) for h in range(1, 24) if h * a < 5200); p = q.uniform(-.9, .9); y += np.stack([v * np.sqrt((1 - p) / 2), v * np.sqrt((1 + p) / 2)], 1)
    add(y / np.abs(y).max() * np.interp(t, [0, .25, L - .02, L + .05], [0, .6, 1.1, 0])[:, None], LEAD, .55)
    # sparks inside it
    at = .15
    while at < L - .1: d = T(.05); add(bp(q.standard_normal(len(d)), 1400, 6500) * np.exp(-d * 110), LEAD + at, .35 * q.uniform(.4, 1), q.uniform(-.8, .8)); at += q.exponential(.11)
    # black: one last blow, and the hall answers
    add(boom(150, 31, tail, 1.5, 2.4), LEAD + L, .9); t = T(.35); add(lp(q.standard_normal((len(t), 2)), 900) * np.exp(-t * 11)[:, None], LEAD + L, .6)
    r = q.standard_normal((int(3.2 * SR), 2)) * np.exp(-T(3.2) * 2.3)[:, None]; r = lp(r, 2200); r /= np.sqrt((r ** 2).sum(0)); wet = np.stack([sg.fftconvolve(o[:, c], r[:, c])[:n] for c in (0, 1)], 1); i = int((LEAD - .1) * SR); wet[i - 960:i] *= np.linspace(1, 0, 960)[:, None]; wet[i:int(LEAD * SR)] = 0
    o = o + .30 * wet; o = o - .42 * lp(o, 95) + .9 * bp(o, 260, 4200, 1)   # a tablet plays nothing under 150 Hz: the body of the sound sits above it
    o = np.tanh(o * 1.0); o[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None] ** 2; return o
if __name__ == '__main__':
    import soundfile as sf, sys; x = aura(); sf.write(sys.argv[1], x / np.abs(x).max() * .9, SR)
