# ENV_FINAL_v01: the hall of the final in Laughed At, night. A round stone floor, 28 rows of people, and a steel ring of lamps (14 m wide) hanging over the fight.
#   python arena.py <out folder> <scale 0..1> <samples> <camera>      cameras: high (all of it) host (the man with the microphone) giant (past Tobi, up at the big man) crowd side (the punch)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; s = reset(); cos, sin = math.cos, math.sin; BEAM = 5.4  # height of the ring of light
CAMS = dict(high=((5.0, -19.0, 9.6), (0, .5, 2.9), 38), host=((.5, -1.6, 1.45), (-2.1, 3.4, 1.62), 36), giant=((1.35, -3.7, .95), (-.25, 2.4, 1.95), 46), crowd=((.5, -7.75, 1.25), (-.2, -16, 3.9), 43), side=((5.3, .62, 1.30), (-4, .78, 1.98), 38))
AT, LK, FOV = CAMS[CAM]; LIVE = dict(crowd=(7, .66)).get(CAM, (0, 0))  # rows drawn live by the engine, and how far to each side (radians)
stepm = stone('step', '#3c3a63', '#4b4878', '#5d5990', .10); riser = stone('riser', '#2c2a4e', '#37345e', '#45416f', .08); floor = stone('tile', '#57506f', '#6e6685', '#877d99', .13); steel = Mat('steel', .38); steel.b.inputs['Metallic'].default_value = .65; v = steel.coord(); steel = steel.out(steel.tone(steel.ramp(steel.noise(v, 5, 6), [(.3, '#565a78'), (.6, '#8287a5'), (.8, '#a6abc6')]), .12)); dark = plain('dark', '#23213c', .5); yellow = plain('yellow', '#e0a52c', .5); gold = glow('lamp', '#ffd58a', 26); strip = glow('strip', '#ff8d3a', 1.1); rim = glow('rim', '#ffa444', 2.6); chainm = plain('chain', '#4a4d68', .4); cloth = [plain('cl%d' % i, c, .9) for i, c in enumerate(('#5b3a86', '#3b4b8f', '#8a4a4f'))]
# ---- floor: rings of stone tiles, each a little different
def sector(r0, r1, a0, a1, z, h, m, b=.02, n=4):
    A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]; V = [(r * cos(a), r * sin(a), zz) for zz in (z - h, z) for r in (r0, r1) for a in A]; k = n + 1; q = lambda l, e, i: (l * 2 + e) * k + i; F = []
    for i in range(n): F += [(q(1, 0, i), q(1, 1, i), q(1, 1, i + 1), q(1, 0, i + 1)), (q(0, 1, i), q(0, 1, i + 1), q(1, 1, i + 1), q(1, 1, i)), (q(0, 0, i + 1), q(0, 0, i), q(1, 0, i), q(1, 0, i + 1))]
    F += [(q(0, 0, 0), q(0, 1, 0), q(1, 1, 0), q(1, 0, 0)), (q(0, 1, n), q(0, 0, n), q(1, 0, n), q(1, 1, n))]; o = mesh(V, F, m); return bev(o, b, 1)
g = .012
for i in range(7):
    r0 = .0 + i * 1.18 + .02; n = max(6, int(TAU * (r0 + .6) / 1.5)); ph = R.random()
    for j in range(n): da = g / max(r0, .5); sector(max(.01, r0), r0 + 1.18 - g * 2, TAU * (j + ph) / n + da, TAU * (j + 1 + ph) / n - da, R.uniform(-.006, .006), .12, floor)
lathe([(0, -.03), (9, -.03)], dark)
# ---- the stands: two blocks of rows, stairs, a wall with a line of light
ROWS = [(8.9 + i * .95, .45 + i * .48) for i in range(12)] + [(22.4 + i * .95, 7.4 + i * 1.0) for i in range(16)]; STAIR = 12
for i, (r, z) in enumerate(ROWS):
    for j in range(STAIR * 2):
        a0, a1 = TAU * (j + .25) / STAIR / 2 - .001, TAU * (j + 1.25) / STAIR / 2 + .001; sector(r - .42, r + .55, a0, a1, z, .5 if i != 12 else 2.6, stepm if (i + j) % 2 else riser, .03, 4)
    for j in range(STAIR): a = TAU * (j + .25) / STAIR; [box(cos(a) * (r - .42 + k * .32), sin(a) * (r - .42 + k * .32), z + .10 + .15 * k, .34, 1.0, .18, floor, .02, (0, 0, a)) for k in (0, 1)]
lathe([(8.42, -.1), (8.42, .62), (8.5, .7), (8.6, .7), (8.66, .62), (8.66, .2)], riser, n=120); lathe([(8.405, .34), (8.40, .36), (8.40, .42), (8.405, .44)], strip, n=120)
lathe([(20.2, 5.0), (20.2, 7.5), (20.4, 7.7), (21.6, 7.7), (21.7, 7)], riser, n=120); lathe([(20.18, 7.20), (20.14, 7.22), (20.14, 7.32), (20.18, 7.34)], strip, n=120); lathe([(38.0, 20), (38.6, 34), (20, 44), (0, 46)], dark, n=90); lathe([(8.5, .1), (20, 5.4), (21.9, 6.6), (38, 21)], riser, n=120)
for j in range(24):  # cloth between the two blocks
    a = TAU * (j + .5) / 24; w = .9; V = [(20.05 * cos(a) - sin(a) * x, 20.05 * sin(a) + cos(a) * x, 7.1 - 1.2 * y + (abs(x) < .3) * (-.35) * (y == 1)) for y in (0, .5, 1) for x in (-w, -.3, .3, w)]; mesh(V, [(r_ * 4 + i, r_ * 4 + i + 1, r_ * 4 + i + 5, r_ * 4 + i + 4) for r_ in range(2) for i in range(3)], cloth[j % 3])
# ---- roof: steel far up, a few cold lamps
for j in range(12): a = TAU * j / 12; beam((37 * cos(a), 37 * sin(a), 27), (4 * cos(a), 4 * sin(a), 31), .5, .8, dark)
for r in (10, 20, 30): tube([(r * cos(TAU * i / 48), r * sin(TAU * i / 48), 30.4 - r * .1) for i in range(49)], .22, dark, 6)
cold = glow('cold', '#9db4ff', 9)
for j in range(30): a = TAU * j / 30; lathe([(0, 0), (.30, 0), (.30, .1)], cold, (26 * cos(a), 26 * sin(a), 26.6), 12)
# ---- the ring: two hoops joined by a zigzag, six arms to the middle, lamps and speakers below
def hoop(r, z, w=.16): tube([(r * cos(TAU * i / 96), r * sin(TAU * i / 96), z) for i in range(97)], w / 1.6, steel, 8)
RR = 7.0; lo, hi = BEAM + .22, BEAM + 1.12
for r in (RR, RR - .85):
    for z in (lo, hi): hoop(r, z)
for r, z in ((RR + .11, hi + .02), (RR + .11, lo - .02), (RR - .96, lo - .02)): tube([(r * cos(TAU * i / 144), r * sin(TAU * i / 144), z) for i in range(145)], .035, rim, 6)  # lines of light on the edge
P = lambda r, a, z: (r * cos(a), r * sin(a), z); N = 48
for i in range(N):
    a, b = TAU * i / N, TAU * (i + 1) / N; u = i % 2
    for r in (RR, RR - .85): beam(P(r, a, lo if u else hi), P(r, b, hi if u else lo), .07, .07, steel, .01); beam(P(r, a, lo), P(r, a, hi), .07, .07, steel, .01)
    beam(P(RR, a, lo), P(RR - .85, b, lo), .07, .07, steel, .01); beam(P(RR, a, hi), P(RR - .85, a, hi), .07, .07, steel, .01)
def can(r, a, z, tilt): R_ = Euler((0, tilt, a)).to_matrix(); f = lambda o: (setattr(o, 'rotation_euler', Euler((0, tilt, a))), o)[1]; f(lathe([(.20, 0), (.235, .0), (.235, .05), (.2, .09), (.18, .42), (.10, .5), (0, .5)], dark, P(r, a, z), 20)); f(lathe([(0, .03), (.205, .03)], gold, P(r, a, z), 20))
for i in range(24): can(RR - .42, TAU * (i + .5) / 24, lo - .42, (.34 if i % 2 else -.10) * -1)
for k in range(6): a = TAU * (k + .5) / 6; [box(*P(RR + .42, a + d, lo + .1 - j * .42), .55, .62, .40, dark, .04, (0, .12 * j, a + d)) for d in (-.05, .05) for j in (0, 1)]
# four chains hold it, one pair of links a step, up to the roof
for k in range(4):
    a = TAU * (k + .5) / 4 + .1; q = P(RR - .4, a, hi)
    for i in range(86): t_ = lathe([(.10 + .034 * cos(x), .034 * sin(x)) for x in [TAU * j / 6 for j in range(7)]], chainm, (q[0], q[1], q[2] + .1 + i * .25), 10, (1.57, 0, 1.57 * (i % 2))); t_.scale = (1, 1.6, 1)
# ---- people: white heads, dark eyes, coloured clothes. Those close to the camera are drawn live instead
def person(hair, top, seed):
    V, F, C = [], [], []; q = np.random.default_rng(seed)
    def ball(c, r, col, n=16, m=10, cut=None, sc=(1, 1, 1)):
        b = len(V)
        for i in range(m + 1):
            for j in range(n): e, a = math.pi * i / m - math.pi / 2, TAU * j / n; e = max(e, cut(a)) if cut else e; V.append((c[0] + r * sc[0] * cos(e) * cos(a), c[1] + r * sc[1] * cos(e) * sin(a), c[2] + r * sc[2] * sin(e))); C.append(srgb(col))
        F.extend((b + i * n + j, b + i * n + (j + 1) % n, b + (i + 1) * n + (j + 1) % n, b + (i + 1) * n + j) for i in range(m) for j in range(n))
    ball((0, 0, .73), .235, '#f4f0ff'); k = q.random(); ball((0, 0, .735), .252, hair, cut=(lambda a: .62 - 1.3 * max(0, min(1, (abs((a + 1.571 + math.pi) % TAU - math.pi) - .8) / .5))) if k < .6 else (lambda a: .7)); ball((0, 0, .27), .17, top, sc=(1.1, .8, 1.6))
    for x in (-1, 1): ball((x * .085, -.222, .735), .026, '#1c1147', 8, 6, sc=(.8, .5, 1.3)); ball((x * .17, -.14, .27), .06, '#f4f0ff', 8, 6)
    me = big(np.array(V, float), np.array(F), np.array(C), ppl, True).data; return me
ppl = Mat('ppl', .8); at_ = ppl.n('Attribute'); at_.attribute_name = 'Col'; ppl.link(at_.outputs[0], ppl.b.inputs['Base Color']); ppl = ppl.m; HA = ['#231338', '#6b3516', '#b04a1e', '#e0a53a', '#3a2418', '#8a5a34']; TP = ['#e2574b', '#2f7be0', '#ffc02e', '#8a4fd0', '#2f9a6b', '#ff8a3c', '#3aa9c9', '#d9598c', '#5b6478', '#f2ede4']
kids = [person(HA[i % 6], TP[(i * 3) % 10], i) for i in range(20)]; [bpy.data.objects.remove(o) for o in list(s.objects) if o.name.startswith('big')]
f = (Vector(LK) - Vector(AT)).normalized(); seats = []; cnt = 0; lim = cos(math.radians(FOV) * .5 * 1.15 * 1.9 + .06)
for i, (r, z) in enumerate(ROWS):
    n = int(TAU * r / .64)
    for j in range(n):
        a = TAU * (j + R.random() * .24) / n; sec = (a / TAU * STAIR - .25) % 1; w = .62 / (TAU * r / STAIR)
        if sec < w or sec > 1 - w or R.random() < .03: continue
        x, y, zz = r * cos(a), r * sin(a), z + .30; d = Vector((x, y, zz + .6)) - Vector(AT)
        if d.length < 1.1 or d.normalized().dot(f) < lim: continue
        ry = math.atan2(-y, -x) + math.pi / 2; off = abs((a + math.pi / 2 + math.pi) % TAU - math.pi)
        if i < LIVE[0] and off < LIVE[1]: seats.append([round(x, 3), round(zz, 3), round(-y, 3), round(ry, 3), i]); continue
        if CAM == 'seat' and i <= 3 and abs(x + 1.35) < .5: continue
        o = bpy.data.objects.new('p', kids[R.randrange(20)]); s.collection.objects.link(o); k = R.uniform(.92, 1.08); o.location = (x, y, zz); o.rotation_euler = (R.uniform(-.1, .04), 0, ry + R.uniform(-.15, .15)); o.scale = (k, k, k); cnt += 1
# ---- light: gold from the ring, one white beam from the stands on him, everything else blue night
def lamp(kind, loc, to, col, e, size=.3, spot=1.2, blend=.6): l = bpy.data.lights.new('l', kind); l.color = srgb(col); l.energy = e; (setattr(l, 'spot_size', spot), setattr(l, 'spot_blend', blend), setattr(l, 'shadow_soft_size', size)) if kind == 'SPOT' else (setattr(l, 'size', size) if kind == 'AREA' else setattr(l, 'shadow_soft_size', size)); o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
for i in range(12): a = TAU * (i + .5) / 12; lamp('SPOT', P(RR - .42, a, lo - .5), P(RR + .6, a, 0), '#ffc46b', 1100, .25, 2.5, .8)
for k in range(6): a = TAU * k / 6; lamp('SPOT', P(RR - .5, a, lo - .4), (0, 0, 0), '#ffe3b4', 700, .2, .8, .6)
lamp('AREA', (0, 0, 24), (0, 0, 0), '#7f88ff', 9500, 26); lamp('POINT', (0, 0, BEAM + 3.2), (0, 0, 0), '#ffb765', 900, 1.0)
SD = Vector((.52, -.62, .50)).normalized(); key = lamp('SPOT', SD * 17, (0, 0, 1), '#fff0d2', 9000, .25, .38, .35)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*srgb('#3b3a86'), 1); bg.inputs[1].default_value = .22
wide = math.degrees(2 * math.atan(math.tan(math.radians(FOV / 2)) * 1.15)); camera(AT, LK, wide, 2208, 1242, SC); print('people', cnt, 'live', len(seats), 'objects', len(s.objects), flush=True)
plates(OUT, SPP, dict(at=[AT[0], AT[2], -AT[1]], look=[LK[0], LK[2], -LK[1]], fov=FOV, plate=wide, sun=[SD[0], SD[2], -SD[1]], exposure=1.0, sat=1.15, haze=['#3a3878', 46, .55], seats=seats), key)
