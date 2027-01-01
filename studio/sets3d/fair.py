# ENV_FAIR_v01: the town fair in Laughed At, LIFT THE COW, KEEP THE COW. A wooden stage open at the back, striped tents, a big wheel, bunting, hay.
#   python fair.py <out folder> <scale 0..1> <samples> <stage | lift>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; s = reset()
CAMS = dict(stage=((0, -5.4, 1.75), (0, 1.5, 1.72), 42), lift=((1.1, -3.9, .80), (-.05, 1.2, 1.95), 46))
white = plain('white', '#f8f2e4', .6, .03, .05); ink = plain('ink', '#4a3a50', .6); oak = wood('oak', '#9a6236', '#bd8048', '#d9a468', 0, .1); oakv = wood('oakv', '#9a6236', '#bd8048', '#d9a468', 2, .1); red = plain('red', '#d9402f', .6); yl = plain('yl', '#f2b632', .6); blue = plain('blue', '#3f74b5', .6); hay = plain('hay', '#e6bd55', .9, .2, .2)
LF = leafmat('lf'); GC = ['#4f8f2f', '#6fae3c', '#8fc64a']; box(0, 20, -.06, 120, 70, .1, plain('gr', '#6fa23c', .95, .12, .1), 0); X, Y = G.uniform(-9, 9, 120000), G.uniform(-5.2, 9, 120000); k = ~((abs(X) < 2.75) & (Y > -.45) & (Y < 3.1)); grass(X[k], Y[k], np.zeros(k.sum()), .08, GC, LF, .009)
# stage: floor .62 high, a skirt of boards, steps in front, two posts that carry the sign
for i in range(17): box(-2.56 + i * .32, 1.3, .59, .312, 3.3, .06, oakv if i % 2 else oak, .006)
for i in range(34): box(-2.64 + i * .16, -.37, .28, .150, .04, .56, (red, white)[i // 2 % 2], .006)
box(0, -.40, .585, 5.5, .09, .09, oak, .02); [box(x, -.8 + .0, .15, 1.0, .5, .30, oak, .02) for x in (-1.9,)]; [box(q * 2.55, 2.75, 1.85, .14, .14, 3.7, oakv, .02) for q in (-1, 1)]
box(0, 2.72, 3.30, 4.9, .08, 1.02, oak, .03); box(0, 2.66, 3.30, 4.68, .05, .84, plain('sg', '#fff3cf', .7), .02); text('LIFT THE COW', .46, red, (0, 2.62, 3.47)); text('KEEP THE COW', .34, ink, (0, 2.62, 3.07))
for q in (-1, 1): [lathe([(0, 0), (.05, .02), (.062, .06), (.04, .11), (0, .12)], glow('bb', '#ffe7a8', 2.5), (q * 2.48, 2.64, 2.85 + i * .22), 12) for i in range(5)]
# hay, a trough, a bucket
def bale(x, y, z, r=0): box(x, y, z + .19, .82, .44, .38, hay, .05, (0, 0, r)); [box(x + .22 * q * math.cos(r), y + .22 * q * math.sin(r), z + .19, .02, .452, .392, ink, .004, (0, 0, r)) for q in (-1, 1)]
bale(-2.1, 2.2, .62, .1); bale(-2.05, 2.25, 1.0, -.2); bale(2.15, 2.3, .62, -.1); bale(3.5, -.6, 0, .5); bale(-3.9, -.3, 0, -.3); bale(-3.8, -.28, .38, .15)
# striped tents
def tent(x, y, w, h, c1, top):
    m = (plain('t' + c1, c1, .8), white); n = 20
    for i in range(n): a, b = TAU * i / n, TAU * (i + 1) / n; A, B = (x + w * math.cos(a), y + w * math.sin(a)), (x + w * math.cos(b), y + w * math.sin(b)); mesh([(*A, 0), (*B, 0), (*B, h), (*A, h)], [(0, 1, 2, 3)], m[i % 2]); mesh([(x + 1.12 * w * math.cos(a), y + 1.12 * w * math.sin(a), h - .1), (x + 1.12 * w * math.cos(b), y + 1.12 * w * math.sin(b), h - .1), (x, y, top)], [(0, 1, 2)], m[(i + 1) % 2])
    tube([(x, y, top - .1), (x, y, top + .7)], .03, oakv); mesh([(x, y, top + .7), (x, y, top + .35), (x + .6, y, top + .52)], [(0, 1, 2)], yl)
tent(-6.6, 9.5, 2.3, 2.1, '#3f8f86', 4.2); tent(7.0, 10.5, 2.5, 2.2, '#d9452f', 4.5); tent(-12.5, 15, 3, 2.5, '#d9452f', 5.5); tent(13.5, 17, 3, 2.5, '#f2a92e', 5.5)
# the big wheel far behind
wx, wy, wr = 2.9, 24, 6.2; wc = 7.4; P = [(wx + wr * math.cos(TAU * i / 48), wy, wc + wr * math.sin(TAU * i / 48)) for i in range(49)]; tube(P, .10, white, 8); tube([(wx + (a - wx) * .86, b, wc + (c - wc) * .86) for a, b, c in P], .05, white, 8)
for i in range(12): a = TAU * i / 12; e = (wx + wr * math.cos(a), wy, wc + wr * math.sin(a)); tube([(wx, wy, wc), e], .05, white, 6); c = plain('gc%d' % (i % 4), ('#d9452f', '#f2b93a', '#3f74b5', '#5d9a4a')[i % 4], .5); lathe([(0, -.95), (.5, -.85), (.55, -.45), (.45, -.45), (.45, -.1), (.62, 0), (0, .12)], c, (e[0], wy - .1, e[2] - .1), 14)
[tube([(wx + q * 3.2, wy, 0), (wx, wy, wc)], .13, blue, 8) for q in (-1, 1)]
# bunting over the stage and to the tents
for (a, b) in (((-2.55, 2.7, 3.7), (-8, 7.5, 4.2)), ((2.55, 2.7, 3.7), (8.2, 8.5, 4.4)), ((-2.55, 2.7, 2.72), (2.55, 2.7, 2.72))):
    n = 26; P = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t - .7 * 4 * t * (1 - t) * (.35 if abs(a[2] - b[2]) < .01 else 1)) for t in np.linspace(0, 1, n)]; tube(P, .01, ink, 6)
    for i in range(1, n): p, q = P[i - 1], P[i]; mesh([(p[0], p[1] - .02, p[2]), (q[0], q[1] - .02, q[2]), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - .02, (p[2] + q[2]) / 2 - .24)], [(0, 1, 2)], (red, yl, blue, white)[i % 4])
[bush([((x, y, r * .7), r)], .22, 1500, ['#3f7f35', '#5ba044', '#7cbb52'], LF) for x, y, r in ((-10, 13, 2.2), (10.5, 14, 2.4), (-3.2, 16, 1.9), (4.5, 15, 1.6), (0, 19, 2.2), (-17, 20, 3), (18, 22, 3.2), (-6, 21, 2.5))]
sky('#3f8fe6', '#93c8f6', '#ffe9c8', '#fffaf0', 1., 2.1, .55, 6.); SD = Vector((-.55, -.62, .62)).normalized(); sn = sun(tuple(SD), '#ffe0aa', 5.8, 1.3)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, exposure=1.0)
