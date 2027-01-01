# ENV_SCHOOLSTREET_v01: the way to school. One pavement along x; walk = the whole street with the school, wall = new house with a scaffold (the bucket), hedge = the goat, stop = the bus stop
#   python street.py <out folder> <scale 0..1> <samples> <walk | wall | hedge | stop>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; s = reset()
CAMS = dict(walk=((-2.6, -3.6, 1.5), (3.2, 3.4, 1.45), 46), wall=((-9.0, -4.6, 1.45), (-9.0, 2, 1.55), 44), hedge=((0, -4.6, 1.35), (0, 2, 1.18), 42), stop=((9.0, -4.6, 1.35), (9.0, 2, 1.25), 42))
white = plain('white', '#f8f2e4', .6, .03, .05); ink = plain('ink', '#4a3a50', .6); oak = wood('oak', '#9a6236', '#bd8048', '#d9a468', 0, .1); oakv = wood('oakv', '#9a6236', '#bd8048', '#d9a468', 2, .1); steel = plain('steel', '#aeb6c4', .3); red = plain('red', '#d9402f', .5); yl = plain('yl', '#f2b632', .6); blue = plain('blue', '#3f74b5', .55); LF = leafmat('lf'); GC = ['#4f8f2f', '#6fae3c', '#8fc64a']
box(0, -9.3, -.14, 60, 14, .1, plain('road', '#7d7a8c', .9, .06, .06), 0); [box(x, -5.9, -.085, 1.5, .14, .01, white, 0) for x in np.arange(-20, 24, 3.)]; box(0, -2.25, -.04, 60, .22, .16, plain('curb', '#cfc4b4', .8), .02)
st = [plain('pv%d' % i, c, .85, .05, .06) for i, c in enumerate(('#d9c8ac', '#cdbb9f', '#e2d3ba'))]
for i in range(66):
    for j in range(6): box(-16.5 + i * .5, -1.88 + j * .5, -.02, .485, .485, .04, st[R.randrange(3)], .012)
box(0, 12, -.06, 70, 22, .1, plain('gr', '#6fa23c', .95, .12, .1), 0)
X, Y = G.uniform(-15, 15, 110000), G.uniform(1.15, 9, 110000); k = ~((X > -12.3) & (X < -5.7)); grass(X[k], Y[k], np.zeros(k.sum()), .10, GC, LF, .009)
def brick(x0, x1, y, h, cols, t=.22, bh=.13, bw=.42, holes=()):
    ms = [plain('bk%s%d' % (cols[0], i), c, .85, .06, .08) for i, c in enumerate(cols)]; box((x0 + x1) / 2, y, h / 2, x1 - x0, t - .03, h, plain('mort' + cols[0], '#d8cbb8', .9), 0)
    for r in range(int(h / bh)):
        x = x0 - (r % 2) * bw / 2
        while x < x1:
            a, b = max(x, x0), min(x + bw, x1); x += bw
            if b - a < .05 or any(q[0] < (a + b) / 2 < q[1] and q[2] < (r + .5) * bh < q[3] for q in holes): continue
            box((a + b) / 2, y, (r + .5) * bh, b - a - .012, t, bh - .012, ms[R.randrange(len(ms))], .008)
# wall: a house that is being built. Brick wall, scaffold with a board 2.6 high, ladder, cement, a low wall on the right where somebody can hide
brick(-12.2, -6.9, 2.3, 4.0, ('#c9694a', '#d67a55', '#bb5a40'), holes=((-11.3, -10.1, 1.3, 2.75), (-8.5, -7.6, 1.3, 2.75))); [box(x, 2.28, 2.0, w, .1, 1.45, plain('gl', '#46527a', .2), 0) for x, w in ((-10.7, 1.2), (-8.05, .9))]
brick(-6.85, -5.75, 1.35, 1.18, ('#c9694a', '#d67a55', '#bb5a40')); box(-6.3, 1.35, 1.22, 1.2, .32, .08, st[1], .02)
for x in (-11.6, -9.3, -7.1): [tube([(x, y, 0), (x, y, 4.2)], .035, steel, 10) for y in (1.25, 2.0)]; tube([(x, 1.25, 2.55), (x, 2.0, 2.55)], .03, steel, 8)
[tube([(-11.9, 1.25, z), (-6.8, 1.25, z)], .03, steel, 8) for z in (2.55, 3.45)]; [box(-9.35, 1.38 + i * .24, 2.62, 5.2, .22, .05, oak, .01) for i in range(3)]
[tube([(-11.0 + q * .2, .95 + 0, 0), (-11.0 + q * .2, 1.22, 2.9)], .025, yl, 8) for q in (-1, 1)]; [tube([(-11.2, .95 + .27 * z / 2.9, z), (-10.8, .95 + .27 * z / 2.9, z)], .018, yl, 8) for z in np.arange(.3, 2.8, .3)]
box(-7.5, .95, .14, .7, .4, .28, white, .06); box(-7.45, .98, .36, .66, .38, .16, white, .06); lathe([(0, 0), (.13, 0), (.16, .3), (.145, .3), (.12, .02)], blue, (-10.1, .85, 0), 24)
# hedge 1.35 high with a gap, a bike stand in front
for x0, x1 in ((-5.2, -.9), (.9, 5.2)): bush([((x, 2.35, .62), .62) for x in np.arange(x0 + .5, x1, .55)] + [((x, 2.35, .95), .42) for x in np.arange(x0 + .4, x1, .4)], .10, 2600, ['#3f8a35', '#5bab44', '#7cc452'], LF)
[tube([(x, 1.32, 0), (x, 1.32, 1.15)], .05, oakv, 8) for x in (-.85, .85)]; n = 400; flowers(np.stack([G.uniform(-5, 5, n), G.uniform(1.35, 1.75, n), G.uniform(.08, .2, n)], 1), np.tile([0, -.5, 1.], (n, 1)), .07, ['#ff8fb0', '#ffd05a', '#ffffff'], LF)
# bus stop: shelter, bench, sign
gls = plain('gls', '#bfe0ea', .12); [box(9.0 + q * 1.5, 1.35, 1.2, .07, 1.1, 2.4, blue, .02) for q in (-1, 1)]; box(9, 1.3, 2.45, 3.4, 1.5, .10, blue, .03); box(9, 1.86, 1.25, 2.95, .03, 1.9, gls, 0); [box(9 + d, 1.84, 1.25, .05, .05, 1.95, blue, .01) for d in (-.5, .5)]
[box(9, 1.25 + i * .13, .47, 2.1, .11, .05, oak, .015) for i in range(3)]; [box(9 + d, 1.38, .23, .06, .36, .46, ink, .01) for d in (-.85, .85)]; tube([(11.0, .9, 0), (11.0, .9, 2.5)], .035, steel, 10); lathe([(0, 0), (.30, 0), (.30, .04), (0, .04)], yl, (11.0, .88, 2.62), 36, (math.pi / 2, 0, 0)); text('BUS', .22, ink, (11.0, .82, 2.62)); box(7.9, 1.82, 1.45, .62, .02, .9, plain('ps', '#ffd05a', .7), .005)
# the school on the right at the end, houses, trees
sc = painted('sc', '#f6dca8', '#b98d62', 2, .1, .06); rf = plain('rf', '#d9683a', .7, .1, .2); gl = plain('gl2', '#46527a', .2); box(5, 15.5, 2.6, 13, 5, 5.2, sc, .03); [box(5, 13.2 + k * .45, 5.3 + k * .32, 13.6, .55, .12, rf, .03, (.62, 0, 0)) for k in range(7)]
for i in range(8):
    for f in range(2): x = -.6 + i * 1.6; (box(x, 12.97, 1.5 + f * 2.1, .9, .08, 1.3, gl, 0), box(x, 12.93, 1.5 + f * 2.1, .06, .08, 1.3, white, 0), box(x, 12.93, .82 + f * 2.1, 1.1, .2, .1, white, .01)) if not (f == 0 and i in (3, 4)) else None
box(5, 12.95, 1.2, 2.0, .1, 2.4, red, .02); box(5, 12.85, 2.75, 3.6, .1, .62, white, .03); text('SCHOOL', .5, blue, (5, 12.78, 2.75))
for i, (x, w, h, c) in enumerate(((-18, 5, 5, '#f4c9a4'), (-12.4, 5, 4.4, '#f8ecd0'), (-6.2, 5.4, 5.3, '#f2d27c'), (15.5, 5, 4.9, '#f6d9c0'), (21, 5, 5.5, '#cfe0d0'))):
    box(x, 15, h / 2, w, 4, h, painted('hw%d' % i, c, '#b98d62', 2, .1, .06), .02); [box(x, 13 + k * .4, h + .05 + k * .3, w + .4, .5, .1, rf, .03, (.62, 0, 0)) for k in range(6)]; [(box(x + a, 12.97, z, .8, .08, 1.1, gl, 0), box(x + a, 12.93, z, .05, .08, 1.1, white, 0)) for a in (-1.3, 1.3) for z in (1.4, 3.3)]
def tree(x, y, h, r): tube([(x, y, 0), (x + .05, y, h)], .14, oakv, 12); bush([((x, y, h + r * .6), r), ((x - r * .6, y + .1, h + r * .2), r * .7), ((x + r * .65, y, h + r * .25), r * .7)], .17, 2200, ['#3f8a35', '#5bab44', '#8acb52'], LF)
[tree(*q) for q in ((-4.0, 5.2, 2.0, 1.3), (6.9, 6.0, 2.1, 1.3), (12.6, 4.8, 2.0, 1.3), (-14.0, 5.5, 2.1, 1.5), (10.4, 8.4, 1.9, 1.2), (-9.5, 8.5, 3.2, 1.6))]
sky('#3f8fe6', '#93c8f6', '#ffe9c8', '#fffaf0', 1., 2.1, .55, 9.); SD = Vector((.58, -.62, .60)).normalized(); sn = sun(tuple(SD), '#ffe0aa', 5.8, 1.3)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, exposure=1.0)
