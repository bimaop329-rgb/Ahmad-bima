# Light sound for the movement test: soft steps, one hit for each big move, quiet air. Instruments come from tests/barbell/sound.py.
import os, json; H0 = os.path.dirname(os.path.realpath(__file__)); src = open(H0 + '/../barbell/sound.py').read().split('# ---- music')[0].replace("os.path.dirname(os.path.realpath(__file__))", repr(H0 + '/../barbell')).replace("DUR = Q['dur'] / K", 'DUR = 17.8'); exec(src)
air(-.2, 18, 300, 1400, .018)
whoosh(3.1, .16, .07, 700, 5200); snap(5.2, 900, 4200, 70, .05); whoosh(5.38, .34, .13, 300, 4200); steel(5.5, .05, 620)
[step(6.78 + i * .183, .95, -.3 + i * .05) for i in range(9)]; whoosh(8.28, .3, .12, 300, 3600); snap(8.36, 300, 2400, 18, .10)
whoosh(10.16, .22, .10, 500, 5000); body(10.63, 90, 15, .26); snap(10.63, 300, 2600, 26, .09)
creak(12.15, .55, .036, 90, 160); steel(12.76, .05, 560); creak(12.8, .4, .03, 110, 210); whoosh(13.72, .3, .09, 260, 2600); steel(13.98, .06, 620); body(13.98, 80, 14, .22)
at = 15.25
for n in (6, 5, 3):
    for i in range(n): x = ha(205 * (1.12 - .03 * i), 1); put(fx, x, at, .13 * (1 - .4 * i / n), -.2); put(wet, x, at, .05); at += .165
    at += .2
rest = fx + room(wet, .9, 5200, .2); t = np.arange(N) / SR; x = np.tanh(rest * 1.1) * np.clip((DUR - .03 - t) / .3, 0, 1)[:, None]; os.makedirs(H0 + '/audio', exist_ok=True); sf.write(H0 + '/audio/mix.wav', x / np.abs(x).max() * .7, SR); print('ok', DUR)
