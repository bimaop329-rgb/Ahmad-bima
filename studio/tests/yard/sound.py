# Sound of the yard proof: a warm afternoon, light music, few effects. Uses the instruments of tests/barbell/sound.py (everything above its music).
import os, json; H0 = os.path.dirname(os.path.realpath(__file__)); src = open(H0 + '/../barbell/sound.py').read().split('# ---- music')[0].replace("os.path.dirname(os.path.realpath(__file__))", repr(H0 + '/../barbell')).replace("DUR = Q['dur'] / K", 'DUR = 12.2'); exec(src)
def walkb(a, b, line, g=.06, st=.30): [pizz(line[i % len(line)], a + i * st, g) for i in range(int((b - a) / st))]
def bird(at, f, g, pan):
    for k in range(r.integers(2, 5)): t = T(.09); x = np.sin(tau * np.cumsum(f * (1 + .16 * np.sin(t / .09 * 3.1 + k))) / SR) * np.hanning(len(t)); put(fx, x, at + k * .13, g, pan); put(wet, x, at + k * .13, g * .6, pan)
air(-.2, 12.4, 300, 1400, .022); [bird(a, r.uniform(2600, 4300), r.uniform(.010, .022), r.uniform(-.8, .8)) for a in (.3, 1.1, 2.2, 3.3, 5.0, 6.6, 8.8, 10.2, 11.2)]
chord(-.2, 3.0, (43, 50, 55, 59), .4, 1200, None, .2); chord(3.0, 5.6, (48, 52, 55, 60), .36, 1100); walkb(0, 4.4, (67, 62, 71, 62, 69, 62, 74, 66), .075); [step(.66 * i + .06, .8, -.2) for i in range(5)]
[step(a, .5, .2) for a in (3.45,)]; steel(4.03, .05, 620); snap(4.03, 700, 3500, 90, .06); creak(4.75, .85, .032, 90, 150); creak(5.7, .6, .036, 110, 230); chord(4.7, 6.5, (38, 45, 50, 53), .42, 900, (.4, 1.4), .3, .02)
at = 6.98
for n in (6, 5, 4):  # the brother laughs
    for i in range(n): x = ha(205 * (1.12 - .03 * i), 1); put(fx, x, at, .17 * (1 - .4 * i / n), -.1); put(wet, x, at, .06); at += .165
    at += .22
walkb(6.5, 8.5, (55, 62, 59, 62), .06, .25); whoosh(9.18, .32, .12, 300, 4200); body(9.62, 95, 14, .34); snap(9.62, 300, 2600, 26, .15); boom(9.62, .16, 50); [snap(9.7 + i * .05, 1500, 6000, 60, .03) for i in range(4)]
[piano(m, a, .08, 3) for m, a in ((67, 10.35), (64, 10.7), (62, 11.05), (55, 11.45))]; chord(10.2, 12.2, (43, 50, 55), .3, 900)
clank_ = lambda at, g, f=330, pan=.55: [(put(b, sum(np.sin(tau * f * m * T(.45) + m) * np.exp(-T(.45) * (14 + 5 * i)) / (i + 1) for i, m in enumerate((1, 1.51, 2.74, 4.1))), at, k, pan)) for b, k in ((fx, g), (wet, g * .3))]; clank_(7.5, .10); snap(7.5, 500, 3200, 60, .09, .55)  # the plate lands on the weight bar
rest = mus * .55 + fx + room(wet, .9, 5200, .2); t = np.arange(N) / SR; x = np.tanh(rest * 1.1) * np.clip((DUR - .03 - t) / .6, 0, 1)[:, None]; os.makedirs(H0 + '/audio', exist_ok=True); sf.write(H0 + '/audio/mix.wav', x / np.abs(x).max() * .92, SR); print('ok', DUR)
