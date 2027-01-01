# ENV_STAIRS_v01: the stairs of the school in Laughed At. One long flight going up to the right, old stone steps, green band on the wall, a big window on the landing with a view.
#   python stairs.py <out folder> <scale 0..1> <samples> <side>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'side'; s = reset()
CAMS = dict(side=((-.35, -4.4, 1.75), (.25, .4, 1.72), 42)); N, DX, DZ, X0 = 12, .31, .165, -1.75   # step i: top at z = (i + 1) * DZ, from x = X0 + i * DX
wall = plain('wall', '#f2e2bf', .85, .04, .06); band = plain('band', '#4f9a86', .6, .04, .05); line = plain('line', '#2f6f66', .5); stp = stone('stp', '#b9aea0', '#a3988a', '#cdc3b5'); edge = plain('edge', '#8a7f74', .7, .1, .1); fl = stone('fl', '#c9b99e', '#b5a58a', '#d9cbb1'); brass = plain('brass', '#d9a24e', .3); white = painted('white', '#f8f2e4', '#b98d62', 2, .1); dk = plain('dk', '#3d3852', .5); red = plain('red', '#d9452f', .5); wd = wood('wd', '#8c5632', '#a96c42', '#c58a58', 0, .1)
TOP = N * DZ; XT = X0 + N * DX; Y1 = 1.0; Y0 = -.75
for i in range(N): box(X0 + (i + .5) * DX, Y0 - .03, ((i + 1) * DZ - .045) / 2, DX + .002, .06, (i + 1) * DZ - .045, wall, 0); box(X0 + (i + .5) * DX, Y0 - .035, .09, DX + .002, .07, .18, band, 0); box(X0 + (i + .5) * DX + .6 * 0, (Y0 + Y1) / 2, (i + 1) * DZ / 2, DX + .015, Y1 - Y0, (i + 1) * DZ, stp, .012); box(X0 + i * DX - .012, (Y0 + Y1) / 2, (i + 1) * DZ - .018, .05, Y1 - Y0 + .02, .04, edge, .012)
box(XT + 2, (Y0 + Y1) / 2, TOP / 2, 4, Y1 - Y0, TOP, stp, .01); box(XT + 2, Y0 - .03, TOP / 2 - .05, 4, .06, TOP, wall, 0); box(XT + 2, Y0 - .035, .09, 4, .07, .18, band, 0); box(XT + 2, (Y0 + Y1) / 2, TOP + .01, 4.04, Y1 - Y0 + .12, .03, edge, .01)
for i in range(18):
    for j in range(10): box(-7.5 + i * .62, -4.8 + j * .62 + .0, -.03, .605, .605, .05, fl, .01)
# back wall with a green band that climbs with the steps, a window on the landing, pictures, a handrail
WX = (XT + .30, XT + 1.95); WZ = (TOP + .75, TOP + 2.15)
def wallbox(x0, x1, z0, z1): box((x0 + x1) / 2, Y1 + .06, (z0 + z1) / 2, x1 - x0, .12, z1 - z0, wall, 0)
wallbox(-6, WX[0], -.1, 5); wallbox(WX[1], XT + 4, -.1, 5); wallbox(WX[0], WX[1], -.1, WZ[0]); wallbox(WX[0], WX[1], WZ[1], 5)
mesh([(-6, Y1 - .004, 0), (X0 - .15, Y1 - .004, 0), (XT, Y1 - .004, TOP), (XT + 4, Y1 - .004, TOP), (XT + 4, Y1 - .004, TOP + .62), (XT - .1, Y1 - .004, TOP + 1.12 - .5), (X0 - .25, Y1 - .004, 1.12), (-6, Y1 - .004, 1.12)], [(0, 1, 6, 7), (1, 2, 5, 6), (2, 3, 4, 5)], band)
P = [(-6, Y1 - .02, 1.12), (X0 - .25, Y1 - .02, 1.12), (XT - .1, Y1 - .02, TOP + .62), (XT + 4, Y1 - .02, TOP + .62)]; [beam(P[i], P[i + 1], .03, .035, line, .004) for i in range(3)]
H = [(X0 - .5, Y1 - .10, .98), (X0 - .1, Y1 - .10, 1.0), (XT, Y1 - .10, TOP + .90), (XT + .25, Y1 - .10, TOP + .92)]; tube([tuple(np.array(H[1]) + (np.array(H[2]) - np.array(H[1])) * t) for t in np.linspace(-.08, 1.05, 20)], .024, wd, 12); [beam(tuple(np.array(H[1]) + (np.array(H[2]) - np.array(H[1])) * t), tuple(np.array(H[1]) + (np.array(H[2]) - np.array(H[1])) * t + np.array([0, .1, -.05])), .02, .02, brass, .004) for t in (.05, .35, .65, .95)]
cx, cz, w, h = (WX[0] + WX[1]) / 2, (WZ[0] + WZ[1]) / 2, WX[1] - WX[0], WZ[1] - WZ[0]
for q in (-1, 1): box(cx + q * (w / 2), Y1, cz, .09, .16, h + .1, white, .01); box(cx, Y1, cz + q * (h / 2), w + .12, .14, .09, white, .01)
box(cx, Y1 + .02, cz, .05, .05, h, white, .004); box(cx, Y1 + .02, cz + .15, w, .05, .05, white, .004); box(cx, Y1 - .07, cz - h / 2 - .06, w + .25, .24, .05, white, .01)
# the view he pretends to enjoy: hills, two houses with orange roofs
for a, b, r, c in ((XT + .2, 16, 7, '#8fc46a'), (XT + 7, 19, 9, '#7ab35c'), (XT - 6, 22, 10, '#9ccc78')): lathe([(0, .55 * r), (r * .4, .48 * r), (r * .75, .25 * r), (r, 0)], plain('h%f' % a, c, .8), (a, b, -2.0), 40)
for a, c in ((XT + 1.5, '#f6dca8'), (XT + 3.6, '#f4c9a4')): box(a, 9, 1.6, 1.5, 1.2, 1.6, plain('hs%f' % a, c, .8), 0); [box(a, 9 + q * .36, 2.66, 1.7, .95, .08, plain('rf%f' % (a + q), '#e07a3c', .7), .02, (-q * .72, 0, 0)) for q in (-1, 1)]
# notices and team pictures on the wall, a clock, a fire bucket at the bottom
for x, z, c, a in ((-2.45, 1.72, '#3f74b5', .0), (-1.20, 2.12, '#f2b93a', .05), (-.30, 2.62, '#d9452f', -.03), (.62, 3.02, '#6ba36a', .03)): box(x, Y1 - .02, z, .44, .03, .56, white, .008, (0, a, 0)); box(x, Y1 - .038, z + .04, .36, .012, .38, plain('no%f' % x, c, .7), .002, (0, a, 0)); box(x, Y1 - .04, z - .20, .28, .01, .025, dk, .001, (0, a, 0))
lathe([(0, .03), (.20, .03), (.22, 0)], white, (-3.3, Y1 - .0, 2.45), 48, (math.pi / 2, 0, 0)); box(-3.3, Y1 - .04, 2.50, .014, .01, .11, dk, 0); box(-3.265, Y1 - .04, 2.45, .08, .01, .014, dk, 0); lathe([(0, 0), (.11, 0), (.15, .28), (.14, .28), (.10, .01)], red, (-2.95, .70, 0), 32)
box(0, -5.2, 2.2, 14, .1, 5, wall, 0); box(0, -2, 4.6, 14, 8, .1, white, 0)
sky('#69aef0', '#b6dcf9', '#fff0d8', '#fffaf0', 1.0, 2.0, .5, 3.); SD = Vector((.55, .62, .50)).normalized(); sn = sun(tuple(SD), '#ffe0aa', 6.5, 1.2)
lamp((cx, Y1 - .1, cz), (0, -1, .6), '#fff3dc', 60, 1.3); lamp((-.5, -3.9, 3.6), (0, .6, 1.3), '#ffeeda', 150, 2.6); lamp((-4.2, -1.5, 3.2), (-1, .5, 1), '#dfe6ff', 50, 1.5)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.06, exposure=1.15)
