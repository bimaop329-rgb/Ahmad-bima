# Light sound for movement exercise 2. Instruments come from tests/barbell/sound.py.
import os, json; H0 = os.path.dirname(os.path.realpath(__file__)); src = open(H0 + '/../barbell/sound.py').read().split('# ---- music')[0].replace("os.path.dirname(os.path.realpath(__file__))", repr(H0 + '/../barbell')).replace("DUR = Q['dur'] / K", 'DUR = 14.6'); exec(src)
air(-.2, 15, 300, 1400, .018)
[step(.35 + i * .15, .9, -.7 + i * .15) for i in range(5)]; whoosh(1.0, .6, .13, 300, 4200); body(1.02, 95, 16, .18); snap(1.03, 300, 2400, 20, .08); whoosh(1.58, .14, .05, 600, 4200)
whoosh(2.38, .1, .035, 900, 5200); steel(3.2, .045, 640); steel(3.4, .05, 600); creak(3.68, .25, .03, 110, 200); creak(3.95, .6, .045, 90, 170); [steel(3.95 + i * .11, .016, 700 + 40 * (i % 2)) for i in range(5)]
def laugh(at, n, v=.15, p=-.1):
    for i in range(n): x = ha(215 * (1.1 - .025 * i), 1); put(fx, x, at, v * (1 - .3 * i / n), p); put(wet, x, at, .05); at += .155
laugh(5.8, 2, .05, .4); laugh(6.72, 3); whoosh(7.28, .22, .14, 300, 5200); steel(7.34, .075, 560); snap(7.34, 300, 2600, 26, .10); laugh(7.5, 7, .06, .5); laugh(8.77, 2)
whoosh(9.4, .08, .03, 900, 5000)
snap(10.2, 700, 5200, 30, .34); snap(10.2, 250, 1400, 22, .2)
whoosh(10.84, .16, .12, 300, 3600); body(10.84, 62, 9, .42); body(10.84, 95, 14, .3); steel(10.84, .1, 430); snap(10.84, 200, 2200, 14, .2); steel(11.02, .05, 480)
q = np.arange(int(.62 * SR)) / SR; f0 = np.where(q < .3, 1180 + 160 * q / .3, 1340 - 420 * (q - .3) / .32); w = np.sin(2 * np.pi * np.cumsum(f0) / SR) * np.clip(q / .04, 0, 1) * np.clip((.62 - q) / .1, 0, 1); put(fx, w, 12.35, .05, .3); put(wet, w, 12.35, .03)
whoosh(13.3, .2, .12, 400, 5200); [step(13.3 + i * .11, .9, .3 + i * .1) for i in range(6)]
rest = fx + room(wet, .9, 5200, .2); t = np.arange(N) / SR; x = np.tanh(rest * 1.1) * np.clip((DUR - .03 - t) / .3, 0, 1)[:, None]; os.makedirs(H0 + '/audio', exist_ok=True); sf.write(H0 + '/audio/mix.wav', x / np.abs(x).max() * .7, SR); print('ok', DUR)
