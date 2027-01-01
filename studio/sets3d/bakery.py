# ENV_BAKERY_v01: the bakery in Laughed At. Counter with a glass case, shelves full of bread, warm light, black and white tiles, window to the street on the left.
#   python bakery.py <out folder> <scale 0..1> <samples> <in>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; s = reset()
CAMS = {'in': ((-.35, -3.9, 1.40), (.05, 1.5, 1.08), 42)}; X, Y1, Y0, H = 3.0, 2.3, -4.2, 2.9
wall = plain('wall', '#f6dcae', .85, .03, .05); low = plain('low', '#3f8f86', .6, .03, .05); white = plain('white', '#fbf6ea', .45, .03, .03); ink = plain('ink', '#3a3152', .6); red = plain('red', '#d9452f', .45); oak = wood('oak', '#8a5530', '#ab7242', '#c9925c', 0, .08); oakv = wood('oakv', '#8a5530', '#ab7242', '#c9925c', 2, .08); gls = plain('gls', '#cfe8ee', .08); fa, fb = plain('fa', '#f6ecd8', .5, .03, .03), plain('fb', '#5a4b62', .5, .03, .03); brass = plain('brass', '#e0a848', .3)
for i in range(20):
    for j in range(20): box(-3.1 + i * .33, -4.1 + j * .33, -.01, .32, .32, .02, fa if (i + j) % 2 else fb, .003)
box(0, Y1 + .06, H / 2, 2 * X, .12, H, wall, 0); box(X + .05, -.9, H / 2, .1, 6.6, H, wall, 0); box(0, -.9, H + .05, 2 * X, 6.8, .1, white, 0); box(X - .01, -.9, .5, .03, 6.6, 1.0, low, 0)
# left wall with a big shop window, its letters seen from behind are left out
for z0, z1, y0, y1 in ((0, .7, Y0, Y1), (2.45, H, Y0, Y1), (.7, 2.45, Y0, -2.6), (.7, 2.45, 1.2, Y1)): box(-X - .05, (y0 + y1) / 2, (z0 + z1) / 2, .1, y1 - y0, z1 - z0, wall, 0)
[box(-X + .0, y, 1.57, .1, .08, 1.8, white, .01) for y in (-2.6, -.7, 1.2)]; [box(-X, -.7, z, .12, 3.9, .08, white, .01) for z in (.7, 2.45)]; box(-X + .2, -.7, .66, .4, 3.8, .06, oak, .01)
# shelves on the back wall with bread
B = [plain('br%d' % i, c, .8, .15, .15) for i, c in enumerate(('#c98a45', '#b8712f', '#dba35a', '#a8622c'))]
def loaf(x, y, z, L, r, m, rot=0): o = lathe([(0, -L / 2), (r * .6, -L * .46), (r, -L * .3), (r * 1.02, 0), (r, L * .3), (r * .6, L * .46), (0, L / 2)], m, (x, y, z + r * .75), 18, (0, math.pi / 2, rot)); o.scale = (.8, 1, 1); return o
for k, z in enumerate((1.25, 1.72, 2.19)):
    box(.55, Y1 - .20, z, 4.2, .40, .05, oak, .01); x = -1.45
    while x < 2.5:
        t = (k + int(x * 3)) % 3
        if t == 0: [loaf(x + .1, Y1 - .2 + d, z + .02, .34, .085, B[R.randrange(4)], .1) for d in (-.06, .08)]; x += .40
        elif t == 1: [lathe([(0, 0), (.11, .0), (.14, .05), (.10, .11), (0, .13)], B[R.randrange(4)], (x + .09 + q * .02, Y1 - .2, z + .02 + q * .0), 20) for q in (0,)]; x += .31
        else: [tube([(x + .05 + i * .07, Y1 - .12, z + .03), (x + .03 + i * .075, Y1 - .25, z + .40)], .032, B[R.randrange(4)], 10) for i in range(3)]; x += .29
[box(x, Y1 - .2, 1.55, .06, .40, 1.9, oakv, .01) for x in (-1.58, 2.68)]; box(.55, Y1 - .05, 2.66, 1.9, .05, .32, plain('sg', '#5a3a4a', .6), .02); text('BAKERY', .24, plain('sgt', '#ffe3a8', .6), (.55, Y1 - .09, 2.66))
# counter with the glass case: top at .98
box(.75, 1.05, .46, 3.7, .62, .92, low, .03); [box(-.85 + i * .64, .73, .46, .54, .02, .70, plain('pn', '#57a89c', .6), .015) for i in range(6)]; box(.75, 1.03, .95, 3.85, .74, .06, oak, .015); box(1.55, 1.08, 1.03, 1.9, .5, .03, white, .005); box(1.55, 1.08, 1.33, 1.95, .55, .03, oak, .01); [box(1.55 + q * .95, 1.08, 1.18, .03, .52, .32, brass, .005) for q in (-1, 1)]; box(1.55, .83, 1.18, 1.86, .01, .28, gls, 0)
for i in range(9): x = .74 + i * .20; lathe([(0, 0), (.05, 0), (.065, .05), (0, .05)], (red, B[0], white)[i % 3], (x, 1.0, 1.05), 16); lathe([(0, .05), (.06, .05), (.045, .10), (0, .115)], (plain('pk', '#ffb3c4', .6), plain('ch', '#6a3a2a', .5), plain('cr', '#fff4dc', .6))[i % 3], (x, 1.0, 1.05), 16)
lathe([(0, 0), (.13, 0), (.14, .02), (0, .02)], brass, (-.35, 1.0, .98), 24); box(-.35, 1.06, 1.12, .30, .24, .24, plain('till', '#c93f4a', .4), .03); box(-.35, .96, 1.20, .24, .10, .02, white, .005, (.5, 0, 0))
# a basket of baguettes on the floor, a small table, hanging lamps
lathe([(0, 0), (.20, 0), (.26, .42), (.24, .42), (.19, .03)], oakv, (-1.75, 1.55, 0), 26); [tube([(-1.75 + .1 * math.cos(a), 1.55 + .1 * math.sin(a), .05), (-1.75 + .24 * math.cos(a), 1.55 + .2 * math.sin(a), .92)], .035, B[i % 4], 10) for i, a in enumerate(np.linspace(0, 6, 9))]
for x in (-1.55, -.55, 1.75): tube([(x, .5, H), (x, .5, 2.42)], .01, ink, 6); lathe([(.03, .22), (.05, .18), (.20, .0), (.185, .0), (.04, .16)], red, (x, .5, 2.22), 28); lathe([(0, -.04), (.05, 0), (.03, .06)], glow('bu', '#ffe2a0', 6), (x, .5, 2.24), 16); bulb((x, .5, 2.15), '#ffd08a', 24, .1)
sky('#3f8fe6', '#93c8f6', '#ffe9c8', '#fffaf0', 1., 2.1, .5, 3.); lf = leafmat('lf'); [bush([((-9, b, .6), 1.5)], .2, 1500, ['#4f9a3e', '#77bb50', '#3b7f35'], lf) for b in (-3.5, .6, 4)]; box(-10, 0, -.1, 14, 30, .1, plain('pv', '#d9c8ac', .9), 0)
SD = Vector((-.72, -.30, .62)).normalized(); sn = sun(tuple(SD), '#ffe3b0', 5.5, 1.2); lamp((-X + .1, -.7, 1.6), (.5, .2, .6), '#fff3dc', 60, 1.6); lamp((-.3, -3.8, 2.6), (0, 1, .9), '#ffeccc', 120, 2.6); lamp((.5, .2, 2.8), (.5, 1.2, 0), '#ffe2b0', 40, 1.5)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.08, exposure=1.1)
