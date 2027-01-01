# ENV_MARKET_v01: the market square in the town of Laughed At, Sunday morning. Cream houses with coloured shutters and orange roofs (the owner's town picture), stalls with striped awnings, cobbles, a fountain of sun in the middle.
#   python market.py <out folder> <scale 0..1> <samples> <wide | low>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'wide'; s = reset()
CAMS = dict(wide=((.3, -6.4, 2.35), (0, 2.5, 1.25), 42), low=((.9, -3.3, 1.15), (-.1, 2.0, 1.25), 38))
white = plain('white', '#f8f2e4', .6, .03, .05); ink = plain('ink', '#4a3a50', .6); oak = wood('oak', '#9a6236', '#bd8048', '#d9a468', 0, .1); oakv = wood('oakv', '#9a6236', '#bd8048', '#d9a468', 2, .1)
st = [stone('st%d' % i, *c) for i, c in enumerate((('#cbb79a', '#b9a284', '#ddccb0'), ('#c2ab8c', '#ae977a', '#d4c1a4'), ('#d6c4a6', '#c4af90', '#e4d6bc')))]
box(0, 4, -.08, 40, 30, .1, plain('fug', '#9a866c', .9), 0)
for i in range(46):
    for j in range(44):
        x, y = -7 + i * .31 + (j % 2) * .15, -5.6 + j * .31
        if abs(x) < 3.2 + (y + 6.4) * .62: box(x, y, -.035 + R.uniform(-.006, .008), .285, .285, .06, st[R.randrange(3)], .035, (0, 0, R.uniform(-.05, .05)))
# the houses at the back
ROOF = ['#e07a3c', '#d9683a', '#e58c4a']; hx = -11.5
for i, (w, h, c, sh) in enumerate(((4.2, 5.0, '#f6dca8', '#3f8f86'), (3.6, 5.9, '#f4c9a4', '#4a74b5'), (4.4, 4.7, '#f8ecd0', '#c4502f'), (3.8, 5.6, '#f2d27c', '#5d8a4a'), (4.3, 5.0, '#f6d9c0', '#7a5a9a'))):
    x = hx + w / 2; hx += w + .06; wl = painted('wl%d' % i, c, '#b98d62', 2, .1, .06); sm_ = painted('sh%d' % i, sh, '#6a4a30', 2, .15); gl = plain('gl%d' % i, '#46527a', .15); y = 9.0
    box(x, y + 2, h / 2, w, 4, h, wl, .02); box(x, y - .02, .25, w, .06, .5, st[1], .01); rf = plain('rf%d' % i, ROOF[i % 3], .7, .1, .2)
    for k in range(7): box(x, y - .35 + k * .33, h + .02 + k * .24, w + .3, .40, .09, rf, .03, (.62, 0, 0))
    for a in range(int(w / 1.25)):
        xx = x - w / 2 + (a + .5) * w / int(w / 1.25)
        for fl_ in range(int(h / 1.75)):
            z = 1.35 + fl_ * 1.75
            if fl_ == 0 and a == i % 3: box(xx, y - .03, 1.05, .95, .10, 2.1, sm_, .02); box(xx, y - .05, 2.22, 1.2, .2, .1, white, .02); continue
            box(xx, y - .01, z, .62, .06, .95, gl, 0); [box(xx + q * .34, y - .05, z, .07, .08, 1.04, white, .01) for q in (-1, 1)]; [box(xx, y - .05, z + q * .5, .75, .1, .07, white, .01) for q in (-1, 1)]; box(xx, y - .05, z, .04, .05, .95, white, 0); [box(xx + q * .55, y - .05, z, .32, .05, 1.04, sm_, .01) for q in (-1, 1)]
            if fl_: box(xx, y - .2, z - .58, .8, .24, .16, oak, .02); n = 60; flowers(np.stack([G.uniform(xx - .36, xx + .36, n), G.uniform(y - .33, y - .1, n), G.uniform(z - .46, z - .30, n)], 1), np.tile([0, -.6, 1.], (n, 1)), .07, ['#e8506a', '#ff8fb0', '#ffd05a'], leafmat('fw%d%d%d' % (i, a, fl_)))
# stalls left and right
def stall(x, y, rot, c1, goods):
    c_, s_ = math.cos(rot), math.sin(rot); P = lambda u, v: (x + u * c_ - v * s_, y + u * s_ + v * c_); ca, cb = plain('aw' + c1, c1, .7), white; W = 2.3
    box(*P(0, 0), .42, W, .9, .84, oak, .02, (0, 0, rot)); box(*P(0, -.06), .86, W + .12, 1.06, .05, oak, .015, (0, 0, rot)); [box(*P(q * (W / 2), v), 1.15, .07, .07, 2.3, oakv, .01, (0, 0, rot)) for q in (-1, 1) for v in (-.45, .45)]
    for k in range(10):
        u = -W / 2 + (k + .5) * W / 10; m = ca if k % 2 else cb; a, b, d, e = P(u - W / 20, -.85), P(u + W / 20, -.85), P(u + W / 20, .6), P(u - W / 20, .6); o = mesh([(*a, 1.98), (*b, 1.98), (*d, 2.52), (*e, 2.52)], [(0, 1, 2, 3)], m); a2, b2 = P(u - W / 20, -.86), P(u + W / 20, -.86); mesh([(*a2, 1.99), (*b2, 1.99), (*b2, 1.80), (*P(u, -.86), 1.75), (*a2, 1.80)], [(0, 1, 2, 3, 4)], m)
    for g, (col, r) in enumerate(goods):
        m = plain('g%s%d' % (col, int(r * 1000)), col, .45, .08, .12); u0 = -W / 2 + (g + .5) * W / len(goods); box(*P(u0, -.12), .90, W / len(goods) - .06, .78, .06, oak, .01, (.0, 0, rot))
        for k in range(34): a, b = G.uniform(-1, 1) * (W / len(goods) / 2 - .11), G.uniform(-.44, .22); q = P(u0 + a, b); cushion_(q[0], q[1], .93 + r * .8 + .05 * (k % 3), r, m)
def cushion_(x, y, z, r, m): lathe([(0, -r), (r * .6, -r * .8), (r, 0), (r * .6, r * .8), (0, r)], m, (x, y, z), 12)
AP, OR, LE, TO, GR, CA, BR, AU = ('#d8402f', .062), ('#f08a2a', .062), ('#f6cf3a', .055), ('#e5533a', .05), ('#7fb23c', .07), ('#f2e8cf', .085), ('#c98544', .09), ('#6a3f7e', .07)
stall(-4.0, .9, .62, '#d9452f', (AP, LE, GR)); stall(-4.6, 4.6, .35, '#3f8f86', (BR, CA, OR)); stall(4.1, 1.1, -.62, '#3f74b5', (TO, AU, LE)); stall(4.8, 4.8, -.35, '#f2a92e', (GR, AP, CA)); stall(.2, 7.4, 0, '#7fae4a', (OR, BR, AP, LE))
for x, y, c in ((-2.75, 1.9, AP), (2.95, 2.2, OR)): lathe([(0, 0), (.25, 0), (.31, .42), (.28, .42), (.24, .05)], oakv, (x, y, 0), 20); [cushion_(x + G.uniform(-.18, .18), y + G.uniform(-.18, .18), .42 + G.uniform(0, .05), c[1], plain('b' + c[0], c[0], .45)) for _ in range(22)]
# little flags across the square
for k, (z, y) in enumerate(((4.2, 6.5), (4.6, 3.2))):
    P = [(-9 + 18 * t, y, z + 1.3 * (2 * t - 1) ** 2) for t in np.linspace(0, 1, 40)]; tube(P, .012, ink, 6)
    for i in range(1, 39): a, b = P[i], P[i - 1]; m = plain('fl%d' % (i % 4), ('#d9452f', '#f2b93a', '#3f74b5', '#f8f2e4')[i % 4], .7); mesh([(b[0] + .05, y, b[2]), (a[0] - .05, y, a[2]), ((a[0] + b[0]) / 2, y + .03, a[2] - .42)], [(0, 1, 2)], m)
sky('#4a97e6', '#9dcdf6', '#ffeacb', '#fffaf0', 1., 2.2, .55, 4.); SD = Vector((.62, -.66, .60)).normalized(); sn = sun(tuple(SD), '#ffdca4', 5.8, 1.3)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, exposure=1.0)
