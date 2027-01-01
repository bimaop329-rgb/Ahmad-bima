# ENV_YARD_v01: the brothers' home in Laughed At, late afternoon. Old wooden house with a porch, a big tree with a swing, a stone path, a real black barbell in the grass.
#   python yard.py <out folder> <scale 0..1> <samples> <camera>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
OUT, SC, SPP = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); s = reset(); L = leafmat('leaf'); LG = leafmat('grassm', .25); LF = leafmat('flower', .3)
wallp = painted('wall', '#f2d083', '#a8764a', 0, .5); trim = painted('trim', '#fbf1dc', '#b98d62', 0, .3); trimV = painted('trimV', '#fbf1dc', '#b98d62', 2, .3); floor = wood('floor', '#7a4a2c', '#b87843', '#d99a5c', 1); post = wood('post', '#6d3f25', '#a5653a', '#cf8a52', 2); doorm = painted('door', '#2f6f9f', '#8a5a38', 2, .4); shut = painted('shut', '#3a7fa8', '#8a5a38', 2, .5); shing = stone('shing', '#6e3f4c', '#95565a', '#b8746a', .22); fst = stone('fst', '#a48d78', '#cbb497', '#e6d3b4', .2); path = stone('path', '#b09a82', '#d6c0a0', '#efdcbc', .13); soil = stone('soil', '#7d5a40', '#9a7252', '#b78c66', 0); iron = plain('iron', '#34323f', .4); terra = plain('terra', '#d9693a', .7); bark = wood('bark', '#3f2c28', '#7a5846', '#a98465', 2, 0, 1.3); glassm = plain('glass', '#26324a', .12); curt = plain('curt', '#fff3e0', .9); warm = glow('warm', '#ffc773', 2.2); lampg = glow('lamp', '#ffe2a0', 7); hedge = plain('hedge', '#1d4a26', .9); pick = painted('pick', '#fff6e6', '#b98d62', 2, .6)
# ---- ground
gm = Mat('lawn', .95); v = gm.coord(rnd=False); n = gm.noise(v, .55, 5); c = gm.ramp(n, [(.36, '#4f8f2c'), (.52, '#76b43a'), (.68, '#a3cc4d')]); n2 = gm.noise(v, 24, 5); lawn = gm.out(gm.mix(.5, c, gm.ramp(n2, [(.4, '#6c9c55'), (.6, '#ffffff')]), 'MULTIPLY'))
hill = lambda x, y: .05 * math.sin(x * .7 + 1) * math.cos(y * .5) + max(0, y - 9) * .035
nx, ny = 90, 90; X = np.linspace(-40, 40, nx); Y = np.linspace(-9, 60, ny); mesh([(x, y, hill(x, y) - .03) for y in Y for x in X], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], lawn, True)
# ---- path: big flat stones from the camera to the steps
pc = lambda y: -1.9 + 1.55 * (1 - sm_((y + 7) / 6.2)) * 1.35 if False else np.interp(y, [-8, -4, -2, -.6], [1.4, .35, -1.0, -2.6])
base = [(pc(y) + sd * (1.0 + .12 * math.sin(y * 3 + sd)), y, .008) for y in np.linspace(-8, -.75, 30) for sd in (-1, 1)]; mesh(base, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], soil)
y = -7.6; row = 0
while y < -.95:
    h = R.uniform(.5, .68); x0 = pc(y + h / 2) - .92; xs = [0, R.uniform(.5, .75), R.uniform(1.1, 1.4), 1.84] if row % 2 else [0, R.uniform(.8, 1.1), 1.84]
    for a, b in zip(xs, xs[1:]):
        g = .035; w = b - a - g; k = [(-w / 2, -h / 2 + .06 * R.random()), (-w / 2 + .1 * R.random() + .06, -h / 2), (w / 2 - .06 - .1 * R.random(), -h / 2), (w / 2, -h / 2 + .06), (w / 2, h / 2 - .1 * R.random() - .05), (w / 2 - .08, h / 2), (-w / 2 + .07 + .1 * R.random(), h / 2), (-w / 2, h / 2 - .08)]; H = .045 + R.uniform(0, .02); o = mesh([(*p, 0) for p in k] + [(*p, H) for p in k], [tuple(range(8, 16)), *[(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)]], path); o.location = (x0 + (a + b) / 2, y + h / 2, 0); o.rotation_euler = (R.uniform(-.012, .012), R.uniform(-.012, .012), R.uniform(-.03, .03)); bev(o, .022, 3)
    y += h + .035; row += 1
# ---- house
HX0, HX1, FY, BY, EZ, RZ = -8.2, -1.7, 2.0, 7.2, 3.45, 5.7; PF = .46
def boards(x0, x1, y, z0, z1, m, hole=(), side=None):
    z = z0; i = 0
    while z < z1 - .02:
        segs = [(x0, x1)]
        if side: hw = (x1 - x0) / 2 * (1 - max(0, z + .09 - EZ) / (RZ - EZ)); mid = (x0 + x1) / 2; segs = [(mid - hw, mid + hw)]
        for a, b, c, d in hole: segs = [q for p in segs for q in ([p] if z + .17 < c or z > d or b < p[0] or a > p[1] else [(p[0], a), (b, p[1])]) if q[1] - q[0] > .03]
        for p, q in segs:
            cut = [p, q] if q - p < 2.6 or (i % 3 == 0) else [p, p + (q - p) * R.uniform(.35, .65), q]
            for a, b in zip(cut, cut[1:]):
                if side: o = box(y, (a + b) / 2, z + .09, .035, b - a - .006, .19, m, .008); o.rotation_euler = (0, .09, 0)
                else: o = box((a + b) / 2, y, z + .09, b - a - .006, .035, .19, m, .008); o.rotation_euler = (.09, 0, 0)
        z += .172; i += 1
WIN = [(-7.2, -5.7, 1.35, 2.75)]; DOOR = (-3.75, -2.7, .4, 2.72); boards(HX0, HX1, FY, PF, EZ + .1, wallp, [*WIN, DOOR]); wallside = painted('walls', '#f2d083', '#a8764a', 1, .5); boards(FY, BY, HX1, PF, RZ, wallside, [(3.7, 5.1, 1.35, 2.75), (4.15, 5.05, 3.75, 4.6)], side=1)
for x in np.arange(HX0, HX1, .55): box(x + .27, FY + .02, .22, .53, .16, .24, fst, .03); box(x + .27, FY + .02, -.0, .5, .18, .2, fst, .03)
for yy in np.arange(FY, BY, .55): box(HX1 - .02, yy + .27, .22, .16, .53, .24, fst, .03); box(HX1 - .02, yy + .3, -.0, .18, .5, .2, fst, .03)
for yy in (FY, BY): box(HX1 + .02, yy, (PF + EZ) / 2 + .05, .13, .15, EZ - PF + .1, trimV)
box(HX0 + .5, 4.6, 2, .2, 5, 3.4, wallp)
def window(cx, cz, w, h, wall, front=True, shutters=True, flowerbox=True):
    P = (lambda x, d, z: (cx + x, wall - d, cz + z)) if front else (lambda x, d, z: (wall + d, cx + x, cz + z)); B = lambda x, d, z, a, t, c, m, bv=.01: box(*P(x, d, z), *((a, t, c) if front else (t, a, c)), m, bv)
    B(0, -.09, 0, w, .02, h, glassm, 0)
    for sd in (-1, 1): v = [P(sd * (w / 2 - .02 - (.42 * w * (1 - .75 * k / 8) if e else 0)) , -.05 + .02 * math.sin(k * 2 + e * 3), h / 2 - h * k / 8) for k in range(9) for e in (0, 1)]; mesh(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], curt, True)
    for x in (-w / 2, w / 2): B(x, .03, 0, .1, .09, h + .16, trimV)
    for z in (-h / 2, h / 2): B(0, .03 + .02 * (z < 0), z, w + .24, .1 + .08 * (z < 0), .1, trim)
    B(0, -.01, 0, .05, .05, h, trimV); B(0, -.01, .08, w, .05, .045, trim)
    if shutters:
        for sd in (-1, 1):
            X = sd * (w / 2 + .36)
            for k in range(4): B(X + (k - 1.5) * .145, .05, 0, .138, .035, h + .1, shut)
            for z in (-.42, .42): B(X, .08, z * h, .58, .03, .1, shut)
            o = B(X, .08, 0, .09, .03, h * .92, shut); o.rotation_euler = (0, sd * -.5, 0) if front else (sd * .5, 0, 0)
    if flowerbox:
        B(0, .2, -h / 2 - .17, w * .95, .24, .2, terra, .02); n = 420; q = np.stack([G.uniform(-w * .47, w * .47, n), G.uniform(.08, .36, n), G.uniform(-.06, .2, n) - h / 2 - .02], 1); PP = np.array([P(*r) for r in q]); N = np.tile([0, -1, .6] if front else [1, 0, .6], (n, 1)).astype(float); leaves(PP, N, .085, ['#3f8d34', '#59ab3c', '#2f7030'], L); flowers(PP[:90] + N[:90] * .06, N[:90] + G.normal(size=(90, 3)) * .3, .042, ['#ff6fae', '#ffd1e6', '#ff4f8f'], LF)
window(-6.45, 2.05, 1.4, 1.3, FY); window(4.4, 2.05, 1.3, 1.3, HX1, False); window(4.6, 4.18, .8, .75, HX1, False, False, False)
# door, half open, warm room behind it
dx0, dx1 = -3.65, -2.75; inw = painted('inw', '#e9b878', '#a8764a', 2, .2); box((HX0 + HX1) / 2, FY + 2.6, 1.8, HX1 - HX0 - .3, .06, 3, inw, 0); box((HX0 + HX1) / 2, (FY + BY) / 2, 3.2, HX1 - HX0 - .2, BY - FY - .1, .06, trim, 0)
for k in range(3): box(-3.0 + (k % 2) * .5, FY + 2.54, 1.5 + k * .42, .34, .04, .3, [shut, floor, doorm][k], .01)
box(-3.5, FY + 2.35, .95, .9, .4, 1.0, floor, .02); box((dx0 + dx1) / 2, FY + .9, PF, 1.2, 1.8, .04, floor)
for x in (dx0 - .05, dx1 + .05): box(x, FY - .02, 1.58, .12, .14, 2.26, trimV)
box((dx0 + dx1) / 2, FY - .03, 2.74, 1.2, .18, .14, trim); lt = bpy.data.lights.new('in', 'POINT'); lt.energy = 55; lt.color = srgb('#ffc070'); lt.shadow_soft_size = .3; o = bpy.data.objects.new('in', lt); s.collection.objects.link(o); o.location = (-3.2, FY + .9, 2.1)
hinge = Matrix.Translation((dx0, FY, 0)) @ Matrix.Rotation(1.15, 4, 'Z')
for k in range(5): o = box(0, 0, 0, .172, .05, 2.16, doorm); o.matrix_world = hinge @ Matrix.Translation((.09 + k * .178, 0, 1.56))
for z in (.85, 2.3): o = box(0, 0, 0, .86, .03, .12, doorm); o.matrix_world = hinge @ Matrix.Translation((.45, -.035, z))
o = lathe([(0, 0), (.035, .01), (.035, .05), (0, .06)], plain('brass', '#e0a63a', .3)); o.matrix_world = hinge @ Matrix.Translation((.8, -.03, 1.5)) @ Matrix.Rotation(1.57, 4, 'X')
# porch
box(HX1 + .06, (FY + BY) / 2, PF - .04, .1, BY - FY + .1, .2, trim); box(HX1 + .1, 1.05, PF - .12, .06, 2.05, .2, trim); [box(HX1 + .06, yy + .3, .14, .2, .6, .3, fst, .035) for yy in np.arange(.05, 1.9, .62)]
for x in np.arange(HX0, HX1 + .1, .172): box(x, 1.05, PF - .02, .165, 2.0, .05, floor, .008)
box((HX0 + HX1) / 2, .06, PF - .12, HX1 - HX0 + .2, .06, .2, trim)
for x in np.arange(HX0, HX1, .62): box(x + .3, .12, .14, .6, .2, .3, fst, .035)
SX = -3.2
for i in range(3): box(SX, -.12 - i * .3, PF - .15 * (i + 1) + .02, 1.7, .36, .05, floor); box(SX, .0 - i * .3, PF - .15 * (i + 1) - .06, 1.6, .05, .14, trim)
for sd in (-1, 1): beam((SX + sd * .84, .02, PF - .06), (SX + sd * .84, -.98, .0), .05, .22, trim)
PX = [-8.0, -5.9, -4.2, -2.2, HX1 + .05][1:]
for x in PX:
    box(x, .16, 1.62, .15, .15, 2.36, post); box(x, .16, .62, .23, .23, .3, post); box(x, .16, 2.72, .24, .24, .12, post)
    for sd in (-1, 1): beam((x + sd * .06, .16, 2.25), (x + sd * .42, .16, 2.72), .07, .07, post)
box((HX0 + HX1) / 2, .16, 2.86, HX1 - HX0 + .3, .16, .16, post)
def rail(a, b): 
    for z in (.72, 1.32): box((a + b) / 2, .16, z, b - a, .07, .07, trim)
    for x in np.arange(a + .12, b - .05, .15): box(x, .16, 1.02, .05, .05, .56, trimV)
rail(-8.1, -5.98); rail(-5.82, -4.28); rail(-2.12, HX1 - .03)
def roof(x0, x1, a, b, rows, wd=.34):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L_ = np.linalg.norm(d); ang = math.atan2(d[1], d[0]); box((x0 + x1) / 2, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .05, x1 - x0 - .06, L_, .06, post, .01, (ang, 0, 0))
    for r in range(rows):
        p = a + d * ((r + .5) / rows); off = (r % 2) * wd / 2
        for x in np.arange(x0 - off, x1 - .05, wd):
            l, h_ = max(x, x0), min(x + wd, x1)
            if h_ - l > .05: box((l + h_) / 2, p[0], p[1] + .035, h_ - l - .012, L_ / rows * 1.28, .035, shing, .014, (ang - .07 + R.uniform(-.012, .012), 0, R.uniform(-.012, .012)))
roof(HX0 - .3, HX1 + .35, (-.22, 2.86), (2.1, 3.62), 9); roof(HX0 - .3, HX1 + .42, (1.6, EZ + .02), ((FY + BY) / 2, RZ + .22), 13)
box((HX0 + HX1) / 2 + .06, (BY + .4 + (FY + BY) / 2) / 2, (EZ + RZ + .24) / 2, HX1 - HX0 + .72, math.hypot(BY + .4 - (FY + BY) / 2, RZ + .2 - EZ), .09, shing, .01, (-math.atan2(RZ + .2 - EZ, BY + .4 - (FY + BY) / 2), 0, 0))
for y0 in (FY, BY): beam((HX1 + .05, y0 + (.0 if y0 == FY else .0), EZ - .0), (HX1 + .05, (FY + BY) / 2, RZ + .0), .3, .05, trimV)
for z0, y0, sgn in ((EZ - .02, 1.6, 1), (EZ - .02, BY + .4, -1)): beam((HX1 + .4, y0, z0), (HX1 + .4, (FY + BY) / 2, RZ + .16), .05, .22, trim)
box((HX0 + HX1) / 2, (FY + BY) / 2, RZ + .28, HX1 - HX0 + .75, .22, .09, shing, .04)
box(-5.2, 5.2, 5.9, .8, .7, 2.2, stone('chim', '#8e5b4c', '#b57560', '#d49a7d', .1), .02); box(-5.2, 5.2, 7.0, 1.0, .9, .14, fst, .03)
for i in range(6): box(-5.2, 4.84, 5.2 + i * .33, .82, .03, .02, fst, 0)
# lantern by the door, mat, boots, pots, chair
lathe([(0, 0), (.07, 0), (.09, .2), (0, .2)], lampg, (-3.95, 1.8, 2.15)); lathe([(.12, 0), (.03, .11), (0, .12)], iron, (-3.95, 1.8, 2.35)); beam((-3.95, 1.98, 2.52), (-3.95, 1.8, 2.47), .02, .02, iron); box(SX, 1.55, PF + .015, .95, .5, .025, plain('mat', '#b5524a', .95))
def pot(x, y, z, r, h, blobs, cols, fl, nfl=120): lathe([(0, 0), (r * .68, 0), (r * .95, h * .82), (r * 1.08, h * .82), (r * 1.08, h), (r * .9, h), (r * .86, h * .9), (0, h * .9)], terra, (x, y, z)); P, N = zip(*[shell((x + a, y + b, z + h + c), q, int(1500 * q), .9) for a, b, c, q in blobs]); P, N = np.concatenate(P), np.concatenate(N); leaves(P, N, .1, cols, L); i = G.permutation(len(P))[:nfl]; i = i[N[i, 2] > -.3]; flowers(P[i] + N[i] * .04, N[i] + [0, -.4, .2], .048, fl, LF)
VIO = ['#b48cf0', '#9a6be0', '#d6b8ff']; GR1 = ['#6fbf4a', '#4f9f3f', '#8fd45c']; pot(-4.62, 1.25, PF, .2, .34, [(0, 0, .2, .27), (.1, .02, .38, .18)], GR1, VIO); pot(-1.98, .62, PF, .17, .3, [(0, 0, .18, .22)], GR1, ['#ffb03a', '#ffd76a']); pot(-4.35, -.55, 0, .24, .4, [(0, 0, .22, .32), (-.12, 0, .42, .2)], GR1, VIO, 170); pot(-2.02, -.42, 0, .22, .36, [(0, 0, .2, .3)], GR1, ['#ff7fb2', '#ffd1e6'], 150)
# ---- plants along the walls and a climbing rose on the corner post
FG = ['#2f7d34', '#46993a', '#66b445']; bush([((-5.4, -.42, .28), .42), ((-6.2, -.35, .3), .48), ((-7.1, -.4, .3), .5)], .11, 2300, FG, L, core=hedge); bush([((-1.15, 2.6, .35), .5), ((-1.1, 3.6, .3), .45), ((-1.2, 5.9, .45), .6)], .11, 2200, FG, L, core=hedge)
for (cx, cy, cz, r) in ((-5.4, -.42, .28, .42), (-6.2, -.35, .3, .48), (-1.15, 2.6, .35, .5), (-1.1, 3.6, .3, .45)): p, d = shell((cx, cy, cz), r * 1.04, 420); k = (d[:, 2] > -.1); flowers(p[k][:110], d[k][:110], .05, ['#fff4fb', '#ffc4dd', '#ff86b7'] if cx < -3 else VIO, LF)
t = np.linspace(0, 1, 60); vine = np.stack([HX1 + .08 + .1 * np.sin(t * 9), .1 + .06 * np.cos(t * 11), .1 + 2.75 * t], 1); tube(vine, .022, bark, 7); pv = np.repeat(vine, 26, 0) + G.normal(size=(1560, 3)) * [.13, .11, .06]; nv = pv - np.repeat(vine, 26, 0) + [0, -.05, 0]; leaves(pv, nv, .085, FG, L); flowers(pv[::7] + nv[::7] * .3, nv[::7] + [0, -.08, 0], .055, ['#ff5f9e', '#ff9cc4', '#ffe0ee'], LF); pr = np.stack([G.uniform(HX1 - 2.4, HX1 + .3, 900), G.normal(0, .08, 900) - .02, 2.86 + G.normal(0, .09, 900)], 1); nr = np.tile([0, -1., .3], (900, 1)); leaves(pr, nr, .085, FG, L); flowers(pr[::6] + [0, -.08, 0], nr[::6] + G.normal(size=(150, 3)) * .3, .055, ['#ff5f9e', '#ff9cc4', '#ffe0ee'], LF)
# ---- the flower bed he falls into, behind the barbell
BED = (1.85, 1.62, .78, .40); soil = plain('soil', '#6b4128', .95, .1, .2); _ring = [(BED[0] + BED[2] * 1.06 * math.cos(TAU * i / 40), BED[1] + BED[3] * 1.10 * math.sin(TAU * i / 40)) for i in range(40)]
mesh([(x, y, .035) for x, y in _ring] + [(BED[0], BED[1], .09)], [(i, (i + 1) % 40, 40) for i in range(40)], soil, True)
for i in range(22): a = TAU * i / 22; rock(BED[0] + BED[2] * 1.14 * math.cos(a), BED[1] + BED[3] * 1.22 * math.sin(a), .03, .062, fst, i + 60, .7)
_q = G.random((150, 2)); _r = np.sqrt(_q[:, 0]) * .96; _P = np.stack([BED[0] + BED[2] * _r * np.cos(TAU * _q[:, 1]), BED[1] + BED[3] * _r * np.sin(TAU * _q[:, 1]), np.full(150, .08)], 1)
_L = np.repeat(_P, 14, 0) + G.normal(size=(2100, 3)) * [.05, .05, .045] + [0, 0, .05]; leaves(_L, np.tile([0, -.3, 1.], (2100, 1)) + G.normal(size=(2100, 3)) * .5, .075, FG, L)
_H = _P + np.stack([np.zeros(150), np.zeros(150), .12 + .12 * G.random(150)], 1)
for k, c in enumerate((VIO, ['#ff5f9e', '#ff9cc4', '#ffe0ee'], ['#ffb03a', '#ffd76a'], ['#ffffff', '#fff4fb'])): flowers(_H[k::4], np.tile([0, -.55, .8], (len(_H[k::4]), 1)) + G.normal(size=(len(_H[k::4]), 3)) * .3, .062, c, LF)
# ---- the big tree, with a swing
TX, TY = 4.3, 2.4; tips = []
def branch(p, d, l, r, k):
    P = [Vector(p)]; q = Vector(d).normalized()
    for i in range(6): q = (q + Vector((R.uniform(-.16, .16), R.uniform(-.16, .16), R.uniform(-.04, .12)))).normalized(); P.append(P[-1] + q * l / 6)
    tube(P, [r * (1 - .4 * i / 6) for i in range(7)], bark, 14 if k == 0 else 9)
    if k >= 2: tips.append((tuple(P[-1]), .72)); tips.append((tuple(P[3]), .5)); return
    for j in range(4 if k == 0 else 3): a = TAU * j / (4 if k == 0 else 3) + R.uniform(-.4, .4) + k; nd = (q * .75 + Vector((math.cos(a), math.sin(a), .35)) * .85); branch(P[-1 if j else -2], nd, l * R.uniform(.62, .78), r * .56, k + 1)
tube([(TX, TY, -.1), (TX - .01, TY, .2), (TX, TY, .5)], [.52, .36, .2], bark, 24)
for a in np.arange(0, TAU, TAU / 6): tube([(TX + math.cos(a) * .22, TY + math.sin(a) * .22, .28), (TX + math.cos(a) * .5, TY + math.sin(a) * .5, .07), (TX + math.cos(a) * .95, TY + math.sin(a) * .95, -.05)], [.13, .1, .04], bark, 8)
branch((TX, TY, .1), (-.04, 0, 1), 2.8, .36, 0); TREE = ['#3f8f2f', '#5fb038', '#86cc48', '#2f7430']; bush([((x, y, z + .1), r * 1.05) for (x, y, z), r in tips], .17, 1250, TREE, L); [lathe([(math.sin(math.pi * j / 8) * r * .7, -math.cos(math.pi * j / 8) * r * .6) for j in range(9)], hedge, (x, y, z + .1), 12) for (x, y, z), r in tips]
tube([(TX + .15, TY, 2.75), (TX - .3, TY - .15, 3.12), (TX - 1.0, TY - .5, 3.35), (TX - 1.9, TY - .8, 3.45)], [.2, .15, .1, .07], bark, 10); rope = plain('rope', '#d9b06a', .9)
for x in (-1.72, -1.28): tube([(TX + x, TY - .73, 3.42), (TX + x + .03, TY - .75, 2), (TX + x + .02, TY - .76, .62)], .017, rope, 6)
box(TX - 1.48, TY - .76, .6, .62, .24, .045, floor)
# ---- a real barbell lying in the grass (the owner, 1 Jan 2027: real weight, black): steel bar 2.2 m, per side two big black plates, one smaller, a collar
BX, BY_, BH = 1.75, .35, .31; NOBAR = 'nobar' in sys.argv[5:]   # nobar: the grass alone, when the bar moves and the scene draws it itself
iron, steel, paint_ = plain('iron', '#1d1d24', .36, .03, .1), plain('steel', '#c9ccd6', .2), plain('plate_text', '#d9d9de', .5)
for m_, v_ in ((iron, .35), (steel, 1)): next(n for n in m_.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Metallic'].default_value = v_
if not NOBAR: lathe([(0, -.6), (.0165, -.6), (.0165, .6), (0, .6)], steel, (BX, BY_, BH), 20, (0, math.pi / 2, 0))
def disc(x, sd, R, t): a, b = .8 * R, .87 * R; lathe([(.028, 0), (.066, 0), (.074, .016), (a, .016), (b, 0), (R - .012, 0), (R, .012), (R, t - .012), (R - .012, t), (b, t), (a, t - .016), (.074, t - .016), (.066, t), (.028, t)], iron, (BX + sd * x, BY_, BH), 64, (0, sd * math.pi / 2, 0))
for sd in () if NOBAR else (-1, 1):
    lathe([(0, 0), (.046, 0), (.046, .03), (.026, .03), (.026, .5), (.022, .505), (0, .505)], steel, (BX + sd * .6, BY_, BH), 28, (0, sd * math.pi / 2, 0)); disc(.632, sd, .31, .08); disc(.714, sd, .31, .08); disc(.796, sd, .215, .06); lathe([(.027, 0), (.05, 0), (.05, .035), (.027, .035)], steel, (BX + sd * .857, BY_, BH), 28, (0, sd * math.pi / 2, 0))
    for txt, dz, sz, X in (('20', .108, .085, .843), ('KG', -.108, .06, .843)): c = bpy.data.curves.new('t', 'FONT'); c.body, c.size, c.extrude, c.align_x, c.align_y = txt, sz, .002, 'CENTER', 'CENTER'; c.materials.append(paint_); o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); o.location = (BX + sd * X, BY_, BH + dz); o.rotation_euler = (math.pi / 2, 0, sd * math.pi / 2)
# ---- fence, lane, neighbours, hills
for x in np.arange(-1.0, 15, .19):
    y0 = 7.6 + .02 * x; o = mesh([(-.065, -.015, 0), (.065, -.015, 0), (.065, -.015, .85), (0, -.015, .98), (-.065, -.015, .85), (-.065, .015, 0), (.065, .015, 0), (.065, .015, .85), (0, .015, .98), (-.065, .015, .85)], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), *[(i, 5 + i, 5 + (i + 1) % 5, (i + 1) % 5) for i in range(5)]], pick); o.location = (x, y0, .06); o.rotation_euler = (0, R.uniform(-.02, .02), 0)
for z in (.32, .74): box(7, 7.68, z, 16, .04, .08, trim)
lane = [(-3 + i * .9 * 1.2, 10.2 + math.sin(i * .5) * .3, hill(-3 + i * 1.08, 10.2) + .0) for i in range(30)]; mesh([(x, y + sd * 1.1, z + .03) for x, y, z in lane for sd in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], soil)
hw = [plain('hw' + c, c, .8) for c in ('#f3e2c4', '#e8c9a8', '#d8e2e0')]; hr = [plain('hr' + c, c, .8) for c in ('#b4553f', '#8f4a4f', '#5f6f8f')]
door_ = plain('door_', '#8a3f34'); warm2 = glow('warm2', '#e8a95a', .5)
def cottage(x, y, w, d, h, k):
    z = hill(x, y); box(x, y, z + h / 2, w, d, h, hw[k % 3]); v = [(-w / 2 - .25, -d / 2 - .3, h - .1), (w / 2 + .25, -d / 2 - .3, h - .1), (w / 2 + .25, d / 2 + .3, h - .1), (-w / 2 - .25, d / 2 + .3, h - .1), (-w / 2 - .25, 0, h + d * .42), (w / 2 + .25, 0, h + d * .42)]; o = mesh(v, [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)], hr[k % 3]); o.location = (x, y, z)
    for sd in (-1, 1):
        A, B = Vector((0, sd * (d / 2 + .34), h - .1)), Vector((0, 0, h + d * .42 + .04)); al = math.atan2(B.z - A.z, B.y - A.y)
        for r_ in range(9): p = A.lerp(B, (r_ + .5) / 9); box(x, y + p.y, z + p.z + .03, w + .6, (B - A).length / 9 * 1.25, .05, hr[k % 3], .02, (al - .1 * sd, 0, 0))
    for i in range(int(h / .3)): box(x, y - d / 2 - .012, z + .15 + i * .3, w, .03, .28, hw[k % 3], .012)
    box(x, y - d / 2 - .1, z + .2, w + .1, .2, .4, fst, .03); bush([((x + (i - 1.5) * w * .26, y - d / 2 - .5, z + .3), .42) for i in range(4)], .13, 500, ['#3d8a3a', '#5aa742'], L, core=hedge); box(x + w * .43, y - d / 2 - .04, z + 1.0, .8, .06, 1.9, [door_, shut, post][k % 3], .01)
    for i in range(3): X = x + (i - 1) * w * .3 - .12; box(X, y - d / 2 - .02, z + h * .55, .62, .05, .8, trim, .01); box(X, y - d / 2 - .05, z + h * .55, .48, .03, .66, warm2 if (i + k) % 3 == 0 else glassm, 0)
    box(x + w * .28, y, z + h + d * .4, .5, .5, 1.1, hr[0])
for a in ((2.2, 17, 4.6, 3.6, 2.7, 0), (8.5, 20, 5.2, 4, 3, 1), (15.5, 18, 5, 3.6, 2.8, 2), (-1.5, 26, 5, 4, 3, 2), (22, 27, 6, 4, 3, 0), (12.5, 30, 5.5, 4, 3.2, 1)): cottage(*a)
def tree(x, y, h, cols, r=1.): z = hill(x, y); tube([(x, y, z - .1), (x + .05, y, z + h * .55)], [.16 * r, .1 * r], bark, 8); b = [((x + R.uniform(-.7, .7) * r, y + R.uniform(-.5, .5) * r, z + h * .62 + R.uniform(-.3, .8) * r), R.uniform(.7, 1.0) * r) for _ in range(5)]; bush(b, .24 * r, 330 / r, cols, L); [lathe([(math.sin(math.pi * j / 8) * q * .8, -math.cos(math.pi * j / 8) * q * .68) for j in range(9)], hedge, c, 12) for c, q in b]
for a in ((-.2, 12.6, 3.4, .95), (5.2, 13.5, 3.6, 1.05), (11.5, 14, 4.2, 1.3), (6.6, 25, 5, 1.5), (18.5, 15, 4.4, 1.3), (1.5, 31, 5, 1.7), (17.5, 33, 6, 1.9), (26, 24, 5.4, 1.7), (-4.5, 21, 5.6, 1.8)): tree(a[0], a[1], a[2], [TREE, ['#2f7d4a', '#4a9c52', '#74b85a'], ['#6aa83a', '#94c447', '#4f8f33']][int(a[0] * 7) % 3], a[3])
bush([((x, 8.6 + .3 * math.sin(x * 3), .45), .55 + .12 * math.sin(x * 5)) for x in np.arange(-.6, 14, .85)], .15, 700, ['#3d8a3a', '#5aa742', '#2c6e35'], L, core=hedge)
for x in (-.5, 9.5, 19.5): z = hill(x, 12); tube([(x, 11.8, z), (x, 11.8, z + 6.2)], [.1, .07], bark, 8); box(x, 11.8, z + 5.7, 1.5, .09, .1, post)
for dy in (-.6, .6):
    for a in (-10.5, -.5, 9.5, 19.5): tube([(a + dy + 10 * u, 11.8, 5.8 + hill(a, 12) - 1.6 * u * (1 - u) * 2) for u in np.linspace(0, 1, 14)], .012, iron, 5)
for y0, h, col, sd in ((62, 9, '#5d9a5f', 1), (92, 13, '#6f9fa0', 2)):
    X = np.linspace(-y0 * 1.3, y0 * 1.3, 120); q = np.random.default_rng(sd); ph = q.uniform(0, 6, 5); Z = sum(np.sin(X / y0 * f + p) * a for f, a, p in zip((2.3, 4.1, 7.7, 15, 33), (.42, .3, .16, .07 * (sd > 2) + .03, .03 * (sd > 2)), ph)); Z = h * (.62 + .5 * Z); hm = Mat('far' + str(sd), 1); hm.b.inputs['Emission Color'].default_value = (*srgb(col), 1); hm.b.inputs['Emission Strength'].default_value = [.12, .3, .55, .8][sd - 1]; hm.out(col); mesh([(x, y0 + (0 if k else -h * 1.6), z if k else -2) for x, z in zip(X, Z) for k in (0, 1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(119)], hm.m, True)
# left side: hedge, trees, a neighbour, the end of the fence, a wheelbarrow of logs
bush([((x, 6.4 + .25 * math.sin(x * 2), .7), .8 + .14 * math.sin(x * 4)) for x in np.arange(-19, -8.6, 1.05)], .17, 420, ['#3d8a3a', '#5aa742', '#2c6e35'], L, core=hedge)
for a in ((-10.6, 8.6, 4.2, 1.3), (-14.5, 9.5, 5, 1.6), (-19, 11, 5.4, 1.8), (-12, 15, 5.4, 1.7), (-24, 14, 6, 2)): tree(a[0], a[1], a[2], [TREE, ['#2f7d4a', '#4a9c52', '#74b85a'], ['#6aa83a', '#94c447', '#4f8f33']][int(-a[0]) % 3], a[3])
cottage(-17, 19, 6, 4, 3.1, 0); cottage(-27, 24, 6, 4, 3.1, 1)
for r_ in range(3):
    for k in range(5 - r_): beam((-9.1 + k * .27 + r_ * .135, 1.7, .14 + r_ * .23), (-9.1 + k * .27 + r_ * .135, 2.7, .14 + r_ * .23), .23, .23, bark, .07)
q = np.random.default_rng(8); PN = []
for y0, h_, n_ in ((40, 0, 26), (56, 4.5, 60), (62, 7, 120), (90, 12, 150)):
    for i in range(n_): PN.append((q.uniform(-y0 * 1.1, y0 * 1.1), y0 + q.uniform(-3, 1) - (1.2 if y0 > 60 else 0), hill(0, y0) * (y0 < 60) + q.uniform(0, 1) * h_ * .75 - .4))
PN = [p for p in PN if not (-9 < p[0] < 1 and p[1] < 50)]; pines(PN, [q.uniform(3.2, 6.5) * (1 if p[1] < 70 else 1.2) for p in PN], ['#2f6b46', '#3f8050', '#4f9460', '#5f9f70'], L)
mountains(-260, 300, 130, 330, 88, rockmat('mt'), '#8fb8ea', .42, 4, [(38, 205, 74, .86), (104, 225, 88, 1.0), (170, 205, 70, .8), (-30, 240, 80, .84), (-100, 215, 82, .95), (-180, 230, 90, .9), (235, 235, 84, .92), (72, 172, 40, .44), (-62, 175, 44, .46), (140, 165, 40, .42)])
# ---- grass: thick near the camera, tufts and daisies, nothing on the path or in the house
def free(X, Y): px = np.interp(Y, [-8, -4, -2, -.6], [1.4, .35, -1.0, -2.6]); on = (np.abs(X - px) < 1.02) & (Y < -.7); ho = (X < HX1 + .12) & (Y > -.05); st = (np.abs(X - SX) < .95) & (Y > -1.05) & (Y < .1); return ~(on | ho | st)
GC = ['#5fa032', '#7dbb3c', '#9ed04c', '#4c8a2b']
for n, rx, ry, h in ((90000, (-7, 7.5), (-6.6, -2), .085), (140000, (-13, 9), (-2, 7.4), .075), (24000, (-2, 16), (7.8, 16), .13)): X, Y = G.uniform(*rx, n), G.uniform(*ry, n); k = free(X, Y) & (Y < 9.0) | (Y > 11.4) & (Y < 16); X, Y = X[k], Y[k]; grass(X, Y, np.array([hill(a, b) - .03 for a, b in zip(X, Y)]), h, GC, LG, .008)
C = np.stack([G.uniform(-7, 8, 150), G.uniform(-6.2, 7, 150)], 1); C = C[free(C[:, 0], C[:, 1])]; tx = np.repeat(C, 46, 0) + G.normal(size=(len(C) * 46, 2)) * .07; k = free(tx[:, 0], tx[:, 1]); tx = tx[k]; grass(tx[:, 0], tx[:, 1], np.zeros(len(tx)), .19, ['#6cae38', '#97cf4a', '#c2e06a'], LG, .008, .5); f = np.repeat(C, 5, 0) + G.normal(size=(len(C) * 5, 2)) * .12; f = f[free(f[:, 0], f[:, 1])]; fz = G.uniform(.14, .24, len(f)); flowers(np.stack([f[:, 0], f[:, 1], fz], 1), np.tile([0, -.55, 1.], (len(f), 1)) + G.normal(size=(len(f), 3)) * .25, .036, ['#ffffff', '#fff6d8', '#ffc93c', '#ffffff'], LF, 7)
ed = np.stack([np.concatenate([np.interp(np.linspace(-7, -.9, 700), [-8, -4, -2, -.6], [1.4, .35, -1.0, -2.6]) + sd * 1.04 + G.normal(0, .05, 700) for sd in (-1, 1)]), np.tile(np.linspace(-7, -.9, 700), 2)], 1); ed = np.repeat(ed, 5, 0) + G.normal(size=(7000, 2)) * .03; grass(ed[:, 0], ed[:, 1], np.zeros(7000), .12, GC, LG, .008)
for i in range(26): a = C[i * 3 % len(C)]; rock(a[0] + .2, a[1], .02, R.uniform(.04, .11), fst, i)
sky('#2f7be0', '#7fbcf4', '#ffe6c4', '#fffaf0', 1., 2.0, .55, 5.2); sn = sun((.78, -.62, .55), '#ffd49a', 6.2, 1.4)
# cameras: place, look, lens of the film picture. The plate is rendered 15% wider so that the film camera can drift, push and shake inside it
CAMS = dict(wide=((1.0, -7.3, 1.5), (-.55, 0, 1.62), 38), low=((3.1, -2.9, .5), (1.25, .75, 1.12), 40), porch=((-1.55, -3.55, 1.5), (-3.05, 1.2, 1.5), 40), high=((4.9, -4.3, 4.0), (.75, 1.1, .45), 40))
CAM = sys.argv[4] if len(sys.argv) > 4 else 'wide'; AT, LK, FOV = CAMS[CAM]; wide = math.degrees(2 * math.atan(math.tan(math.radians(FOV / 2)) * 1.15)); camera(AT, LK, wide, 2208, 1242, SC); print('objects', len(s.objects), flush=True)
plates(OUT, SPP, dict(at=[AT[0], AT[2], -AT[1]], look=[LK[0], LK[2], -LK[1]], fov=FOV, plate=wide, sun=[.78, .55, .62], exposure=1.0), sn)
