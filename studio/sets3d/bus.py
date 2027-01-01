# ENV_BUS_v01: inside the school bus that Max drives in Laughed At. Seen from the windscreen: Max at the wheel on the right, behind him the rows full of kids, morning sun from the side.
#   python bus.py <out folder> <scale 0..1> <samples> <front>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'front'; s = reset()
CAMS = dict(front=((-.10, -1.55, 1.62), (.06, 2.2, 1.22), 46))
X, H, L = 1.28, 2.12, 7.6; yel = plain('yel', '#f4b52e', .5, .03, .05); cream = plain('cream', '#f6ead0', .55, .03, .05); seatm = plain('seat', '#3f8f86', .45, .05, .08); seatd = plain('seatd', '#2f726b', .5); dk = plain('dk', '#3d3852', .5); fl = plain('fl', '#6a6480', .7, .05, .1); steel = plain('steel', '#c3c8d2', .25); red = plain('red', '#d9452f', .45); tree = ['#4f9a3e', '#77bb50', '#3b7f35']
box(0, L / 2 - 1, -.03, 2 * X, L + 2, .06, fl, 0); [box(0, y, .003, .50, .03, .006, dk, 0) for y in np.arange(.9, L, .22)]
# sides: panel, windows with posts, a rail over them; the roof is a soft arch
Y0 = -.45; W0, W1 = .98, 1.72
for q in (-1, 1):
    box(q * X, (L + Y0) / 2, W0 / 2, .07, L - Y0, W0, yel, .01); box(q * (X - .03), (L + Y0) / 2, W0, .10, L - Y0, .05, cream, .015); box(q * X, (L + Y0) / 2, W1 + .10, .07, L - Y0, .20, cream, .01)
    for i in range(10): box(q * X, Y0 + .05 + i * .86, (W0 + W1) / 2, .07, .10, W1 - W0, cream, .02)
    for i in range(9): box(q * X, Y0 + .48 + i * .86, W0 + (W1 - W0) * .55, .03, .78, .03, steel, .004)
n = 18; A = [(X * math.cos(math.pi * i / n) ** 1 * 1.0, W1 + .19 + .36 * math.sin(math.pi * i / n) ** .8) for i in range(n + 1)]; mesh([(x, y, z) for x, z in A for y in (Y0, L)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], cream, True)
for y in np.arange(.4, L, 1.5): box(0, y, 2.255, .5, .34, .03, glow('lamp%d' % int(y * 10), '#fff0cc', 1.3), .01)
for q in (-1, 1): tube([(q * .52, y, 1.98) for y in np.linspace(-1.9, L - .3, 12)], .016, yel, 10)
# back: wall, door with a window, a red exit sign
box(0, L, .5, 2 * X, .07, 1.0, yel, 0); [box(q * .86, L, 1.45, .84, .07, 1.3, cream, .01) for q in (-1, 1)]; box(0, L, 1.98, .95, .07, .45, cream, 0); box(0, L - .05, .52, .80, .05, .95, yel, .02); box(0, L - .06, 1.90, .46, .03, .15, red, .01); text('EXIT', .11, plain('wh', '#fffaf0', .6), (0, L - .08, 1.90))
# benches, six rows each side. Their backs are high, the kids look over them
for r in range(6):
    y = 1.75 + r * .92
    for q in (-1, 1): box(q * .80, y, .40, .84, .44, .16, seatm, .05); box(q * .80, y + .27, .80, .84, .10, .74, seatm, .05); box(q * .80, y + .215, .86, .70, .02, .46, seatd, .02); box(q * .80, y, .17, .70, .30, .32, dk, .01)
    tube([(q_ * .40, y + .27, 1.10) for q_ in (1,)] + [(.40, y + .27, 2.02)], .015, yel, 10) if r % 2 == 0 else None
# the driver's place (right in the picture): chair, a low wall behind it, steering wheel, dashboard in front, the big mirror above
box(.66, .42, .46, .50, .48, .14, dk, .05); box(.66, .70, .90, .50, .12, .84, dk, .06); box(.66, 1.02, .55, .98, .05, 1.08, yel, .02); tube([(.17, 1.02, 0), (.17, 1.02, 2.05)], .018, steel, 10)
box(.0, -.52, .66, 2 * X, .36, .34, dk, .06); box(.66, -.34, .84, .62, .14, .10, dk, .03)
# daylight outside: hedges and trees going by, a soft sky
sky('#8fc4f2', '#cfe6fb', '#fff1dc', '#fffaf0', .9, 2.0, .5, 3.)
box(0, 8, -.9, 60, 60, .1, plain('grassy', '#86c060', .8), 0); lf = leafmat('lf')
for i in range(14): lathe([(0, 5.5), (4, 5.0), (8, 3.2), (11, 1.2), (13, 0)], plain('hill%d' % i, ['#9cc86e', '#86b860'][i % 2], .8), (((-1) ** i) * R.uniform(20, 26), -4 + i * 3.4, -1.2), 32)
for i in range(16):
    for q in (-1, 1): bush([((q * R.uniform(4.0, 6.5), -1 + i * 1.25, R.uniform(.9, 1.5)), R.uniform(.8, 1.2))], .15, 2600, tree, lf)
SD = Vector((.80, -.22, .50)).normalized(); sn = sun(tuple(SD), '#ffe0aa', 6.0, 1.3)
lamp((0, -1.0, 2.1), (.1, 3, .8), '#fff0da', 34, 1.2); lamp((0, 3.2, 2.2), (0, 3.2, 0), '#ffeed2', 26, 1.8); lamp((0, 6, 2.2), (0, 6, 0), '#ffeed2', 24, 1.8)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.08, exposure=1.15)
