# ENV_TENT_v01: the circus tent of The Human Disaster. ring = the ring and the seats behind it, row = the first row from the ring, front = outside in the evening with his name on it, back = the back door at night
#   python tent.py <out folder> <scale 0..1> <samples> <ring | row | front | back>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; s = reset()
CAMS = dict(ring=((0, -7.2, 1.75), (0, 2, 2.05), 46), row=((.3, 1.1, 1.75), (0, 6.6, 1.72), 42), front=((-.6, -8.6, 1.35), (0, 2, 3.25), 52), back=((-1.5, -5.4, 1.15), (.35, 1.2, 1.55), 46))
white = plain('white', '#f8efdc', .7, .03, .05); red = plain('red', '#c93428', .7, .05, .06); ink = plain('ink', '#3a2c48', .6); oak = wood('oak', '#8a5530', '#ab7242', '#c9925c', 0, .1); gold = plain('gold', '#f0b53a', .4); sand = plain('sand', '#c9a070', .95, .15, .12); blue = plain('blue', '#39508f', .7); bl = glow('bl', '#ffe2a0', 7.)
def canvas(r0, z0, r1, z1, n=40, a0=0, a1=TAU, c=(0, 0), ms=None, sag=.0):
    ms = ms or (red, white)
    for i in range(n):
        a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; K = 8; V = []
        for k in range(K + 1): t = k / K; r = r0 + (r1 - r0) * t; z = z0 + (z1 - z0) * t - sag * math.sin(math.pi * t); V += [(c[0] + r * math.cos(a), c[1] + r * math.sin(a), z), (c[0] + r * math.cos(b), c[1] + r * math.sin(b), z)]
        mesh(V, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(K)], ms[i % 2], True)
if CAM in ('ring', 'row'):
    lathe([(0, 0), (4.3, 0)], sand, (0, 0, 0), 64); lathe([(4.3, 0), (20, 0)], plain('ground', '#8a5a3a', .95, .1, .1), (0, 0, -.01), 64); n = 48
    for i in range(n): a = TAU * (i + .5) / n; box(4.45 * math.cos(a), 4.45 * math.sin(a), .19, .34, TAU * 4.45 / n - .01, .38, (red, white)[i % 2], .03, (0, 0, a))
    for k in range(8):   # the seats: steps all around, higher to the back
        R, z = 5.6 + k * .85, .32 + k * .42; lathe([(R, z - .42), (R, z), (R + .85, z)], oak, (0, 0, 0), 72)
        if k: lathe([(R - .03, z - .05), (R - .03, z + .01), (R + .05, z + .01)], gold, (0, 0, 0), 72)
    canvas(12.6, 3.0, 12.6, 5.2, 48); canvas(12.6, 5.2, .5, 10.5, 48, sag=.9)
    for q in (-1, 1): lathe([(.13, 0), (.13, 9.5)], (gold), (q * 5.1, 3.9 - .0, 0), 20); [lathe([(.135, z), (.135, z + .3)], red, (q * 5.1, 3.9, 0), 20) for z in np.arange(.2, 9, .8)]
    for a0 in range(10):   # strings of bulbs from the middle to the edge
        a = TAU * a0 / 10 + .16; P = [((.6 + 11.4 * t) * math.cos(a), (.6 + 11.4 * t) * math.sin(a), 9.6 - 4.9 * t - 1.6 * math.sin(math.pi * t) * .6) for t in np.linspace(0, 1, 15)]; tube(P, .012, ink, 6); [lathe([(0, -.13), (.06, -.10), (.075, -.04), (.03, .02), (0, .02)], bl, p, 12) for p in P[1:]]
    # the opening for the artists, far left of the ring: a curtain with a golden frame
    world('#3a2a66', .5); SD = Vector((-.35, -.55, .75)).normalized(); sn = sun(tuple(SD), '#ffe7c0', .8, 2); lamp((0, -2.5, 8.2), (0, .4, 0), '#fff0d8', 620, 1.6); lamp((-4, -6, 6), (0, 6, 2), '#ffd0a8', 260, 3); lamp((4.5, -5, 6), (0, 6, 2), '#e8a0c8', 220, 3); lamp((0, 3, 9), (0, 9, 2), '#c89ae8', 300, 4)
    finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.1, exposure=1.1)
else:
    box(0, 10, -.06, 80, 60, .1, plain('gr', '#4f6f3a', .95, .15, .1), 0); LF = leafmat('lf'); X, Y = G.uniform(-9, 9, 90000), G.uniform(-8, 9, 90000); k = (abs(X) > 1.5) | (Y > 1.0); k &= X ** 2 + (Y - 9) ** 2 > 64; grass(X[k], Y[k], np.zeros(k.sum()), .09, ['#2f5a34', '#467a3c', '#5f9144'], LF, .009); box(0, -3, -.005, 2.6, 12, .02, sand, .0)
    canvas(8, 0, 8, 3.1, 56, c=(0, 9)); canvas(8.5, 3.0, .3, 9.2, 56, c=(0, 9), sag=.8)
    for i in range(56): a = TAU * (i + .5) / 56; mesh([(8.5 * math.cos(a - .05), 9 + 8.5 * math.sin(a - .05), 3.05), (8.5 * math.cos(a + .05), 9 + 8.5 * math.sin(a + .05), 3.05), (8.52 * math.cos(a), 9 + 8.52 * math.sin(a), 2.55)], [(0, 1, 2)], gold)
    tube([(0, 9, 9), (0, 9, 11.2)], .05, oak); mesh([(0, 9, 11.2), (0, 9, 10.3), (1.9, 9, 10.75)], [(0, 1, 2)], gold)
    warm = glow('warm', '#ffc46a', 3.2)
    if CAM == 'front':
        box(0, .95, 1.25, 2.3, .25, 2.5, warm, 0); [box(q * 1.3, .72, 1.35, .32, .5, 2.7, red, .04) for q in (-1, 1)]; box(0, .55, 3.72, 6.6, .28, 1.95, red, .06); box(0, .38, 3.72, 6.3, .06, 1.66, plain('sg', '#2c2350', .6), .04); text('THE HUMAN', .62, gold, (0, .33, 4.12), ex=.02); text('DISASTER', .84, white, (0, .33, 3.38), ex=.02)
        for i in range(34): u = i / 34 * 2 * (6.44 + 1.8); p = (u - 3.22, 4.62) if u < 6.44 else (3.22, 4.62 - (u - 6.44)) if u < 8.24 else (3.22 - (u - 8.24), 2.82) if u < 14.68 else (-3.22, 2.82 + (u - 14.68)); lathe([(0, 0), (.06, .02), (.07, .07), (0, .12)], bl, (p[0], .36, p[1]), 12, (math.pi / 2, 0, 0))
        for x in (-3.6, 3.6): tube([(x, -1.5, 0), (x, -1.5, 3.4)], .06, oak); lathe([(0, 0), (.16, .05), (.19, .2), (.1, .36), (0, .38)], bl, (x, -1.5, 3.4), 20); bulb((x, -1.7, 3.3), '#ffcf80', 60, .2)
        lamp((0, -1, 2.0), (0, .4, 3.8), '#ffd48a', 90, 1.5)
    else:
        box(.6, 1.12, 1.15, 1.5, .25, 2.3, warm, 0); [mesh([(.6 + q * .05, .98, 2.5), (.6 + q * .95, .98, 2.5), (.6 + q * 1.15, .85, 0), (.6 + q * .72, .75, 0)], [(0, 1, 2, 3)], red, False) for q in (-1, 1)]; bulb((.6, .5, 1.5), '#ffbe6a', 160, .3)
        for x, y, c in ((-2.4, .2, blue), (-3.1, .5, red), (3.0, -.1, blue)): box(x, y, .42, .8, .7, .84, c, .03); box(x, y - .36, .42, .66, .02, .08, gold, .01)
        box(3.05, -.1, 1.02, .5, .45, .36, oak, .03); box(-.55, .72, 2.72, 0, 0, 0, ink, 0) if 0 else None; box(.6, -.02, 2.60, 1.6, .06, .40, ink, .03); [tube([(.6 + q * .7, -.02, 2.78), (.6 + q * .7, .8, 3.2)], .012, ink, 6) for q in (-1, 1)]; text('BACK DOOR', .23, gold, (.6, -.06, 2.60))
    [bush([((x, y, r * .7), r)], .24, 1500, ['#1f3f4a', '#2c5550', '#3d6c50'], LF) for x, y, r in ((-11, 8, 2.4), (11.5, 7, 2.6), (-14, 15, 3.2), (14, 16, 3.4))]
    sky('#1b1f5c', '#4a4192', '#f08a5e' if CAM == 'front' else '#5a5aa8', '#8a6ab0' if CAM == 'front' else '#4a4a90', .7, 2.0, .6, 8., '#8a86c8'); SD = Vector((.4, -.8, .5)).normalized(); sn = sun(tuple(SD), '#9fa8ff', .9, 2); finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.1, exposure=1.15)
