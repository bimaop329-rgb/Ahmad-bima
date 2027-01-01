# ENV_DOCTOR_v01: the doctor's room in Laughed At. Mint wall, couch with paper, eye chart, heart poster, glass cabinet, window with blinds.
#   python doctor.py <out folder> <scale 0..1> <samples> <wide>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'wide'; s = reset()
CAMS = dict(wide=((-.2, -3.3, 1.45), (0, 1.5, 1.08), 42)); X, Y1, Y0, H = 2.7, 2.0, -3.6, 2.7
wall = plain('wall', '#cfe6dc', .85, .03, .05); low = plain('low', '#8ccab6', .6, .03, .05); white = plain('white', '#fbf8ee', .45, .03, .03); ink = plain('ink', '#3a3152', .6); red = plain('red', '#d9452f', .45); steel = plain('steel', '#c9ced8', .2); blue = plain('blue', '#4a7fc0', .55); paper = plain('paper', '#fffdf6', .7); oak = wood('oak', '#a9703c', '#c98d52', '#e0ae74', 0, .08, .7); fa, fb = plain('fa', '#efe4cf', .35, .04, .05), plain('fb', '#d8c6ac', .35, .04, .05); pad = plain('pad', '#2f7f86', .45, .05, .08); glass = plain('glass', '#cfe6ee', .1); yl = plain('yl', '#f2b93a', .5); flesh = plain('fl', '#f2a58f', .5)
for i in range(18):
    for j in range(18): box(-2.7 + i * .32, -3.5 + j * .32, -.01, .31, .31, .02, fa if (i + j) % 2 else fb, .003)
WX, WZ, WW, WH = 1.35, 1.62, 1.1, 1.15
def wb(x0, x1, z0, z1): box((x0 + x1) / 2, Y1 + .06, (z0 + z1) / 2, x1 - x0, .12, z1 - z0, wall, 0)
wb(-X, WX - WW / 2, 0, H); wb(WX + WW / 2, X, 0, H); wb(WX - WW / 2, WX + WW / 2, 0, WZ - WH / 2); wb(WX - WW / 2, WX + WW / 2, WZ + WH / 2, H)
for q in (-1, 1): box(q * (X + .05), -.8, H / 2, .1, 5.7, H, wall, 0); box(q * (X - .005), -.8, .45, .02, 5.7, .9, low, 0); box(q * (X - .02), -.8, .91, .04, 5.7, .035, white, .004)
box(0, Y1 - .006, .45, 2 * X, .02, .9, low, 0); box(0, Y1 - .02, .91, 2 * X, .04, .035, white, .004); box(0, Y1 - .02, .05, 2 * X, .04, .1, white, .004); box(0, -.8, H + .05, 2 * X, 5.8, .1, white, 0)
for q in (-1, 1): box(WX + q * WW / 2, Y1 - .01, WZ, .08, .14, WH + .1, white, .01); box(WX, Y1 - .01, WZ + q * WH / 2, WW + .1, .12, .08, white, .01)
[box(WX, Y1 + .03, WZ + .50 - i * .055, WW - .06, .05, .006, white, .001, (.55, 0, 0)) for i in range(11)]
# couch with a raised head end and a strip of paper
cx, cy = -.55, .95; box(cx, cy, .62, 1.75, .68, .13, pad, .05); box(cx - .98, cy, .80, .55, .68, .13, pad, .05, (0, .62, 0)); box(cx, cy, .692, 1.70, .46, .008, paper, .003); box(cx, cy, .36, 1.5, .50, .34, white, .02); [box(cx - .36 + .74 * k, cy - .26, .36, .68, .02, .28, plain('dr%d' % k, '#e6efe8', .5), .01) for k in range(2)]; [box(cx - .36 + .74 * k, cy - .28, .42, .16, .02, .02, steel, .005) for k in range(2)]; [lathe([(0, 0), (.03, 0), (.03, .2), (0, .2)], steel, (cx + a, cy + b, 0), 14) for a in (-.65, .65) for b in (-.18, .18)]
# eye chart, poster with a heart, certificate
box(-.30, Y1 - .02, 1.80, .52, .02, .84, paper, .004); [text(t, z, ink, (-.30, Y1 - .035, y), ex=.001) for t, z, y in (('E', .22, 2.08), ('F P', .15, 1.90), ('T O Z', .105, 1.77), ('L P E D', .075, 1.665), ('P E C F D', .052, 1.58), ('E D F C Z P', .036, 1.515))]
box(-1.38, Y1 - .02, 1.78, .66, .02, .84, plain('ps', '#ffe9c9', .8), .004); C = [(.16 * math.sin(t) ** 3 * 1.05, .145 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in np.linspace(0, TAU, 60)[:-1]]; mesh([(-1.38 + a * 1.25, Y1 - .034, 1.84 + b * 1.25) for a, b in C], [tuple(range(len(C)))], red); mesh([(-1.38 - .07 + a * .28, Y1 - .037, 1.90 + b * .28) for a, b in C], [tuple(range(len(C)))], flesh)
L = [(-.28, 0), (-.16, 0), (-.12, .03), (-.08, 0), (-.05, 0), (-.02, .13), (.02, -.10), (.05, .02), (.09, 0), (.28, 0)]; [beam((-1.38 + a[0], Y1 - .036, 1.50 + a[1]), (-1.38 + b[0], Y1 - .036, 1.50 + b[1]), .012, .006, ink, 0) for a, b in zip(L, L[1:])]
# cabinet with glass doors and bottles, scale for babies, wash basin, rolling stool, lamp, bin, plant
kx = 2.28; box(kx, .55, .95, .62, 1.15, 1.9, white, .02); box(kx - .30, .55, 1.28, .03, 1.02, 1.05, ink, 0)
for k in range(3): box(kx - .315, .55, .84 + k * .33, .02, 1.0, .02, white, .002); [lathe([(0, 0), (.035, 0), (.035, .12), (.014, .15), (.014, .18), (0, .18)], (red, blue, yl, glass)[(i + k) % 4], (kx - .345, .17 + i * .155, .85 + k * .33), 14) for i in range(6)]
[box(kx - .345, .55 + q * .5, 1.28, .03, .05, 1.08, white, .005) for q in (-1, 0, 1)]; [box(kx - .32, .55 + q * .26, .40, .02, .46, .62, plain('cd', '#e6efe8', .5), .01) for q in (-1, 1)]
lathe([(0, 0), (.20, 0), (.20, .02), (.03, .05), (.03, .42), (0, .42)], steel, (.95, .15, .03), 32); lathe([(0, .46), (.17, .46), (.18, .50), (.17, .54), (0, .545)], pad, (.95, .15, 0), 36)
tube([(-2.25, 1.55, .04), (-2.25, 1.55, 1.55), (-2.15, 1.45, 1.85), (-1.9, 1.25, 1.90)], .016, steel, 10); lathe([(.03, .10), (.10, .05), (.13, -.03), (.12, -.03), (.09, .04)], white, (-1.86, 1.22, 1.87), 28, (.35, -.3, 0)); lathe([(0, 0), (.22, 0), (.22, .03), (0, .04)], steel, (-2.25, 1.55, 0), 32)
lathe([(0, 0), (.13, 0), (.15, .36), (.14, .36), (.12, .02)], steel, (.62, 1.72, 0), 32); lathe([(0, 0), (.13, 0), (.17, .26), (.15, .26), (.12, .02)], red, (2.35, 1.72, 0), 32); bush([((2.35, 1.72, .62), .30)], .11, 1800, ['#4f9a3e', '#77bb50', '#3b7f35'], leafmat('pl'))
lathe([(0, .0), (.28, 0), (.30, -.05), (0, -.06)], glow('cl', '#fff3da', 2.2), (0, .1, H), 40)
sky('#7fb9f2', '#c6e4fb', '#fff2dd', '#fffaf0', 1.0, 2., .5, 3.); lf = leafmat('lf'); [bush([((WX + a, 6.5, b), 1.2)], .2, 1600, ['#4f9a3e', '#77bb50', '#3b7f35'], lf) for a, b in ((-1.3, .6), (.9, .9), (3, .7))]
SD = Vector((.22, .78, .58)).normalized(); sn = sun(tuple(SD), '#ffe8bd', 5.5, 1.2); lamp((WX, Y1 - .1, WZ), (.3, -1, .6), '#fff3dc', 46, 1.1); lamp((-.3, -3.0, 2.5), (0, 1, .9), '#fff2e0', 95, 2.6); lamp((0, .1, 2.6), (0, .1, 0), '#fff3dc', 40, 1.0)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.08, exposure=1.15)
