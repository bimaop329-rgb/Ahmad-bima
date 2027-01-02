# Sound of the first ten seconds: voice in front, a twangy guitar far behind, one real sound for every clear action. Run from videos/one-bullet with the kit's python
import sys, subprocess, numpy as np; sys.path.insert(0, '../../studio/engine')
from soundkit import SR, filt, tt, hz, _r, wind, whoosh, boom, Mix
from scipy import signal
D = float(sys.argv[1]) if len(sys.argv) > 1 else 10.4; n = lambda d: _r.standard_normal(int(d * SR))
def real(f, a=0, b=None): x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'../../studio/sounds/real/{f}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float); x = x[int(a * SR):int(b * SR) if b else None]; return x / (np.abs(x).max() + 1e-9)
def fade(x, a=.02, b=.1): q = np.arange(len(x)) / SR; return x * np.clip(q / a, 0, 1) * np.clip((len(x) / SR - q) / b, 0, 1)
def pluck(k, d=2.6, bright=.55):        # a plucked steel string
    N = int(d * SR); p = int(SR / hz(k)); b = filt(_r.uniform(-1, 1, p), 2500 + 6000 * bright); y = np.zeros(N); y[:p] = b; y = signal.lfilter([1], np.r_[1, np.zeros(p - 1), -.498, -.498], y); q = tt(d)[:N]; y *= np.exp(-q * .7); return fade(y / np.abs(y).max() * (1 + .25 * np.sin(2 * np.pi * 5.2 * q)), .001, .3)
def click(f=2600, d=.06): q = tt(d); return (np.sin(2 * np.pi * f * q) * .5 + np.sin(2 * np.pi * f * 1.7 * q) * .4 + n(d)[:len(q)] * .5) * np.exp(-q * 110)
def ting(f=2900, d=1.1): q = tt(d); return sum(a * np.sin(2 * np.pi * f * k * q) * np.exp(-q * z) for k, a, z in [(1, 1, 5), (2.32, .5, 8), (4.2, .25, 14)])
def drip(f=900, d=.16): q = tt(d); return fade(np.sin(2 * np.pi * (f * q + 2600 * q * q)) * np.exp(-q * 26), .002, .03)
m = Mix(D); m.vo('audio/vo10.wav'); A = lambda t, x, g: m.fx(x, t, g)
A(0, fade(wind(3.8), .05, .4), .22); A(0, boom(2.2), .30); A(.34, fade(real('rustle', 0, .5)), .10)
for t, k, g in ((0, 40, .30), (.02, 52, .16), (.55, 47, .15), (.98, 43, .15), (1.42, 45, .16), (2.16, 40, .24), (2.18, 47, .12), (3.12, 52, .14)): m.music(pluck(k), t, g)
A(1.22, fade(whoosh(.4), .05, .1), .18); A(1.52, fade(real('rustle', .6, 1.0)), .09)
# the cylinder: 18 clicks that get slower, then the lock and a shine
for i in range(1, 19): u = 1 - (1 - i / 18) ** (1 / 3); A(2.2 + .9 * u, click(2300 + 60 * (i % 2)), .16 + .004 * i)
A(3.1, click(1500, .09), .34); A(3.1, filt(n(.08), 500), .5); A(3.16, ting(3300), .05)
# doors, steps, the room
A(3.70, real('punchdoor', 0, 1.2), .42); A(3.74, boom(.8), .22); A(3.95, fade(real('gate', .5, 2.3), .1, .6), .05); A(3.74, fade(real('murmur', 0, 3.25), .25, .05), .10)
for i in range(4): A(3.92 + i * .305, fade(real('steps_wood', .0 + i * .5, .28 + i * .5), .004, .08), .20)
m.music(pluck(40), 3.74, .2)
# the glass slides along the bar, stops, the water wobbles
q = tt(.9); A(5.32, fade(filt(filt(n(.9), [900, 3800], 'band'), 3000)[:len(q)] * (1 - q / .9) ** .6 * (1 + .3 * np.sin(2 * np.pi * 34 * q)), .03, .15), .22); A(6.20, ting(2100, .7), .07); A(6.22, fade(filt(n(.5), [400, 1500], 'band') * (1 + .8 * np.sin(2 * np.pi * 7 * tt(.5))), .05, .3), .07)
# WATER?!  the fist on the table, chairs, cards, then silence
A(6.98, real('thud1'), .55); A(6.99, real('wood1', 0, .9), .30); A(7.02, boom(1.0), .32); A(7.06, fade(real('rustle', 1, 2.2), .01, .4), .16); A(7.10, real('gasp1', 0, 1.1), .12)
# the boss grabs the glass
A(7.90, fade(whoosh(.2), .03, .08), .14); A(8.05, click(1900, .08), .10); A(8.06, ting(2100, .5), .07)
# the throw in slow motion, the splash, the drops
A(8.34, fade(whoosh(.32), .04, .1), .24); A(8.50, fade(real('pour', 1, 1.5), .03, .2), .16); A(8.80, real('splash2'), .62); A(8.80, fade(filt(n(.5), 1800) * np.exp(-tt(.5) * 9), .002, .1), .30); A(8.86, fade(real('pour', 3, 4.1), .05, .7), .12)
for t, f in ((9.34, 820), (9.66, 980), (9.93, 760), (10.12, 1060)): A(t, drip(f), .20)
m.music(pluck(40, 1.6), 9.62, .22); m.music(pluck(41, 1.6), 9.62, .10)
m.save('audio/mix10.wav')
