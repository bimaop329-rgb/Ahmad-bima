# ENV_FINAL_v02: the dark hall in the other world. A round stone floor, 28 rows of seats, a steel ring of lamps (14 m wide) high above the fight, a gate with a tunnel
# for the fighters, a screen on top of it and bowls for fire. The seats are EMPTY: the engine puts 2000 living people on them (engine/stadium.js; plate.json has their places).
#   python arena.py <out folder> <scale 0..1> <samples> <camera> [lit | dark | fire | broken]        broken = the fires, and the floor is smashed where Grave put his foot down (stonebreak.py)
#   cameras: edge (along the wall: the bench at the side, ring and gate behind) high (all of it) gate (from the floor: gate and screen) walk (low, close to the gate) host (the man with the microphone) crowd side (the fight) fans (the faces in front) tiers (from the ring up into the seats) sky (from high above, state drop: only one lamp on the stone)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; STATE = sys.argv[5] if len(sys.argv) > 5 else 'lit'; BROKEN = STATE == 'broken'; STATE = 'fire' if BROKEN else STATE; LIT, FIRE, DROP = STATE == 'lit', STATE == 'fire', STATE == 'drop'; s = reset(); cos, sin = math.cos, math.sin; BEAM = 9.7  # height of the ring of light
CAMS = dict(ring=((.55, 2.1, 1.16), (-.35, -9, 2.55), 42), high=((3.6, -15.8, 7.3), (0, 4, 3.7), 50), gate=((1.35, -7.4, 1.15), (-.15, 6.5, 4.35), 56), walk=((.95, -3.4, .62), (-.05, 8, 2.75), 47), host=((.6, -1.2, 1.40), (-4.6, 1.0, 1.66), 36), crowd=((.5, -6.9, 1.25), (-.3, -16, 4.1), 44), foot=((2.55, .50, .34), (-1.6, .02, .50), 32), side=((5.3, .62, 1.30), (-4, .78, 1.98), 38), fans=((-3.9, -5.0, 1.45), (-6.9, -10.9, 2.95), 38), sky=((.6, -3.2, 31), (0, .2, 0), 50), tiers=((1.2, 2.4, 1.1), (-9.5, -9.5, 5.6), 62), edge=((-4.7, -2.2, 1.2), (-4.45, 8, 2.15), 42))   # ring: down on the floor, for the hero's face; the crowd is far behind him, never beside him (the owner, 1 Jan 2027)
AT, LK, FOV = CAMS[CAM]; GW = 2.35  # half the width of the gate
stepm = stone('step', '#3c3a63', '#4b4878', '#5d5990', .10); riser = stone('riser', '#2c2a4e', '#37345e', '#45416f', .08); floor = stone('tile', '#57506f', '#6e6685', '#877d99', .13); steel = Mat('steel', .38); steel.b.inputs['Metallic'].default_value = .65; v = steel.coord(); steel = steel.out(steel.tone(steel.ramp(steel.noise(v, 5, 6), [(.3, '#565a78'), (.6, '#8287a5'), (.8, '#a6abc6')]), .12)); dark = plain('dark', '#23213c', .5); yellow = plain('yellow', '#e0a52c', .5); gold = glow('lamp', '#ffd58a', 26 if LIT else .02); strip = glow('strip', '#ff8d3a', 1.1 if LIT else .05); rim = glow('rim', '#ffa444', 2.6 if LIT else .03); chainm = plain('chain', '#4a4d68', .4); cloth = [plain('cl%d' % i, c, .9) for i, c in enumerate(('#5b3a86', '#3b4b8f', '#8a4a4f'))]
from stonebreak import smash, rubble
# ---- floor: rings of stone tiles, each a little different
def sector(r0, r1, a0, a1, z, h, m, b=.02, n=4):
    A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]; V = [(r * cos(a), r * sin(a), zz) for zz in (z - h, z) for r in (r0, r1) for a in A]; k = n + 1; q = lambda l, e, i: (l * 2 + e) * k + i; F = []
    for i in range(n): F += [(q(1, 0, i), q(1, 1, i), q(1, 1, i + 1), q(1, 0, i + 1)), (q(0, 1, i), q(0, 1, i + 1), q(1, 1, i + 1), q(1, 1, i)), (q(0, 0, i + 1), q(0, 0, i), q(1, 0, i), q(1, 0, i + 1))]
    F += [(q(0, 0, 0), q(0, 1, 0), q(1, 1, 0), q(1, 0, 0)), (q(0, 1, n), q(0, 0, n), q(1, 0, n), q(1, 1, n))]; o = mesh(V, F, m); return bev(o, b, 1)
g = .012
for i in range(7):
    r0 = .0 + i * 1.18 + .02; n = max(6, int(TAU * (r0 + .6) / 1.5)); ph = R.random()
    for j in range(n):
        da = g / max(r0, .5); T_ = (max(.01, r0), r0 + 1.18 - g * 2, TAU * (j + ph) / n + da, TAU * (j + 1 + ph) / n - da, R.uniform(-.006, .006))
        if not (BROKEN and smash(T_, floor)): sector(*T_, .12, floor)
lathe([(0, -.03 - .4 * BROKEN), (9, -.03 - .4 * BROKEN)], dark)
if BROKEN: rubble(floor)
# ---- the stands: two blocks of rows, stairs, a wall with a line of light
ROWS = [(8.9 + i * .95, .45 + i * .48) for i in range(12)] + [(22.4 + i * .95, 7.4 + i * 1.0) for i in range(16)]; STAIR = 12
for i, (r, z) in enumerate(ROWS):
    for j in range(STAIR * 2):
        a0, a1 = TAU * (j + .25) / STAIR / 2 - .001, TAU * (j + 1.25) / STAIR / 2 + .001; g_ = math.asin((GW + .7) / r) if i < 9 else -1; lo_, hi_ = TAU / 4 - g_, TAU / 4 + g_
        for b0, b1 in ([(a0, a1)] if g_ < 0 or a1 < lo_ or a0 > hi_ else [q for q in ((a0, min(a1, lo_)), (max(a0, hi_), a1)) if q[1] - q[0] > .004]): sector(r - .42, r + .55, b0, b1, z, .5 if i != 12 else 2.6, stepm if (i + j) % 2 else riser, .03, 4)
    for j in range(STAIR): a = TAU * (j + .25) / STAIR; [box(cos(a) * (r - .42 + k * .32), sin(a) * (r - .42 + k * .32), z + .10 + .15 * k, .34, 1.0, .18, floor, .02, (0, 0, a)) for k in (0, 1) if not (i < 9 and sin(a) > 0 and abs(cos(a) * r) < GW + 1.2)]
def arc(prof, m, n=120):  # like lathe, but open at the gate
    h = math.asin((GW + .7) / prof[0][0]); A = [TAU / 4 + h + (TAU - 2 * h) * k / n for k in range(n + 1)]; k_ = len(prof); mesh([(r * cos(a), r * sin(a), z) for a in A for r, z in prof], [(u * k_ + v, (u + 1) * k_ + v, (u + 1) * k_ + v + 1, u * k_ + v + 1) for u in range(n) for v in range(k_ - 1)], m)
arc([(8.42, -.1), (8.42, .62), (8.5, .7), (8.6, .7), (8.66, .62), (8.66, .2)], riser); arc([(8.405, .34), (8.40, .36), (8.40, .42), (8.405, .44)], strip)
lathe([(20.2, 5.0), (20.2, 7.5), (20.4, 7.7), (21.6, 7.7), (21.7, 7)], riser, n=120); lathe([(20.18, 7.20), (20.14, 7.22), (20.14, 7.32), (20.18, 7.34)], strip, n=120); lathe([(38.0, 20), (38.6, 34), (20, 44), (0, 46)], dark, n=90); arc([(8.6, .1), (17.2, 4.3)], riser); lathe([(17.3, 4.3), (20, 5.4), (21.9, 6.6), (38, 21)], riser, n=120)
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
# ---- the gate: two stone towers, a lintel with iron spikes, a tunnel with a light at its end, a roof that carries the screen
old = stone('old', '#4a4566', '#5f597d', '#77708f', .16); iron = Mat('iron', .45); iron.b.inputs['Metallic'].default_value = .5; v = iron.coord(); iron = iron.out(iron.tone(iron.ramp(iron.noise(v, 6, 6), [(.3, '#2b2942'), (.6, '#3d3b58'), (.8, '#57546f')]), .14))
for sx in (-1, 1):
    for k in range(7): box(sx * (GW + .62 + .02 * (k % 2)), 8.55, .36 + k * .74, 1.22 + .05 * (k % 2), 1.5, .71, old, .05)   # big blocks, a little uneven
    box(sx * (GW + .62), 8.5, 5.40, 1.55, 1.8, .30, old, .05); box(sx * (GW + .62), 8.55, .12, 1.5, 1.75, .26, old, .05); box(sx * (GW + .50), 13.4, 2.6, .9, 8.4, 5.2, riser, .03)
    for k in range(5): box(sx * (GW + .06), 10.2 + k * 1.6, 2.5, .22, .34, 5.0, old, .03)
    for k in range(4): lathe([(0, .0), (.13, .0), (.10, .25), (0, .78)], iron, (sx * (GW + .62) + (-.48 + .32 * k), 8.0, 5.52), 8)
for k in range(5): box((k - 2) * .98, 8.55, 4.98, .95, 1.35, .84, old, .05)
for k in range(9): o = lathe([(0, 0), (.09, 0), (.07, .2), (0, .62)], iron, ((k - 4) * .5, 7.86, 4.62), 8, (3.1416, 0, 0))
box(0, 13.0, 5.28, 2 * GW + 2.7, 8.6, .36, old, .04); box(0, 13.4, -.02, 2 * GW, 9.6, .06, floor, .01); box(0, 17.7, 2.5, 2 * GW + 1, .2, 5.2, dark)
o = lathe([(.62, -.07), (.80, -.07), (.80, .07), (.62, .07), (.62, -.07)], iron, (0, 7.84, 5.0), 40, (1.5708, 0, 0))
# the screen: 9.6 x 5.4 m, leaning a little forward
SCR = dict(at=[0, 10.6, 8.55], w=9.6, h=5.4, tilt=.07)
def onscr(x, y, d=0): c, t = cos(SCR['tilt']), sin(SCR['tilt']); return (x, SCR['at'][1] - y * t - d * c, SCR['at'][2] + y * c - d * t)
q = [onscr(*p) for p in ((-4.8, -2.7), (4.8, -2.7), (4.8, 2.7), (-4.8, 2.7))]; mesh(q, [(0, 1, 2, 3)], dark)
for a, b in ((-4.95, -2.85), (4.95, -2.85)): beam(onscr(a, -2.95, .03), onscr(a, 2.95, .03), .34, .30, iron, .03)
for y in (-2.85, 2.85): beam(onscr(-5.1, y, .03), onscr(5.1, y, .03), .34, .30, iron, .03)
for x in (-3.9, -1.3, 1.3, 3.9): beam((x, 12.6, 5.4), onscr(x, 1.6, -.2), .16, .16, steel, .02); beam((x, 11.0, 5.4), onscr(x, -2.6, -.2), .18, .18, steel, .02)
if CAM == 'edge':  # a bench of stone at the wall, at the foot of the stairs: the place of the one who trains the fighters (Laughed At, last scene)
    a_ = math.atan2(3.35, -7.0); box(-7.0, 3.35, .205, .64, 1.30, .41, floor, .03, (0, 0, a_)); box(-7.0, 3.35, .44, .74, 1.44, .09, stepm, .03, (0, 0, a_))
# bowls for fire: four on stands beside his way, two on the towers
BOWL = [(sx * 3.05, y, 1.02) for y in (6.9, 4.3) for sx in (-1, 1)] + [(sx * (GW + .62), 8.9, 5.62) for sx in (-1, 1)]
for x, y, z in BOWL:
    lathe([(0, .0), (.20, .03), (.40, .18), (.46, .34), (.43, .36), (.36, .22), (0, .14)], iron, (x, y, z - .1), 28)
    if z < 3: [beam((x + .34 * cos(a), y + .34 * sin(a), 0), (x + .10 * cos(a + 2.6), y + .10 * sin(a + 2.6), z), .05, .05, iron, .01) for a in (0, TAU / 3, 2 * TAU / 3)]
# ---- the places of the people
f = (Vector(LK) - Vector(AT)).normalized(); seats = []; lim = cos(math.radians(FOV) * .5 * 1.15 * 1.9 + .06)
for i, (r, z) in enumerate(ROWS):
    n = int(TAU * r / .64)
    for j in range(n):
        a = TAU * (j + R.random() * .24) / n; sec = (a / TAU * STAIR - .25) % 1; w = .62 / (TAU * r / STAIR); skip = R.random() < .025
        if sec < w or sec > 1 - w or skip: continue
        x, y, zz = r * cos(a), r * sin(a), z + .30; d = Vector((x, y, zz + .6)) - Vector(AT)
        if (i < 10 and y > 0 and abs(x) < GW + 1.35) or d.length < 1.6 or d.normalized().dot(f) < lim: continue
        seats.append([round(x, 2), round(zz, 2), round(-y, 2), round(math.atan2(-y, -x) + math.pi / 2, 3), i])
# ---- light: gold from the ring, one white beam from the stands on him, everything else blue night
def lamp(kind, loc, to, col, e, size=.3, spot=1.2, blend=.6): l = bpy.data.lights.new('l', kind); l.color = srgb(col); l.energy = e; (setattr(l, 'spot_size', spot), setattr(l, 'spot_blend', blend), setattr(l, 'shadow_soft_size', size)) if kind == 'SPOT' else (setattr(l, 'size', size) if kind == 'AREA' else setattr(l, 'shadow_soft_size', size)); o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
SD = Vector((.52, -.62, .50)).normalized()
if LIT:
    for i in range(12): a = TAU * (i + .5) / 12; lamp('SPOT', P(RR - .42, a, lo - .5), P(RR + 1.6, a, 0), '#ffc46b', 2300, .25, 2.5, .8)
    for k in range(6): a = TAU * k / 6; lamp('SPOT', P(RR - .5, a, lo - .4), (0, 0, 0), '#ffe3b4', 1500, .2, .8, .6)
    lamp('AREA', (0, 0, 24), (0, 0, 0), '#7f88ff', 9500, 26); lamp('POINT', (0, 0, BEAM + 3.2), (0, 0, 0), '#ffb765', 900, 1.0); lamp('SPOT', (0, 15, 3.4), (0, 4, 0), '#8fa4ff', 500, .6, 1.2, .8)
    key = lamp('SPOT', SD * 17, (0, 0, 1), '#fff0d2', 9000, .25, .38, .35)
elif DROP: lamp('AREA', (0, 0, 24), (0, 0, 0), '#5a62e0', 1500, 26); lamp('POINT', (0, 0, BEAM - 1.5), (0, 0, 0), '#ffb765', 260, .8); SD = Vector((.10, -.10, 1)).normalized(); key = lamp('SPOT', SD * 17, (0, 0, 0), '#ffe2b0', 16000, .25, .46, .30)
else:
    lamp('AREA', (0, 0, 24), (0, 0, 0), '#4a55d8', 2600, 26); lamp('AREA', (0, 17.3, 2.6), (0, 0, .6), '#c4d4ff', 2600, 3.6); lamp('SPOT', (0, 17.2, 3.9), (0, 0, 0), '#dfe8ff', 9000, .35, .62, .5)   # the light at the end of the tunnel
    bulb = glow('end', '#dfe9ff', 9); box(0, 17.5, 2.45, 2 * GW - .5, .05, 4.4, bulb)
    if FIRE: [lamp('POINT', (x, y, z + .75), (0, 0, 0), '#ff8a35', 620 if z < 3 else 900, .28) for x, y, z in BOWL]; lamp('SPOT', (0, -2, 14), (0, .6, 0), '#ffd9a8', 2600, .3, .5, .6); [lamp('POINT', (sx * 5.4, y, 1.7), (0, 0, 0), '#ff8a35', 480, .3) for sx in (-1, 1) for y in (-4.6, 0)]
    key = lamp('SPOT', Vector((-.35, .80, .48)).normalized() * 15, (0, 1, 1), '#dfe8ff', 5200 if FIRE else 2400, .3, .40, .5); SD = Vector((-.35, .80, .48)).normalized()
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*srgb('#3b3a86'), 1); bg.inputs[1].default_value = .22 if LIT else .06
wide = math.degrees(2 * math.atan(math.tan(math.radians(FOV / 2)) * 1.15)); camera(AT, LK, wide, 2208, 1242, SC); print('people', len(seats), 'objects', len(s.objects), flush=True)
plates(OUT, SPP, dict(at=[AT[0], AT[2], -AT[1]], look=[LK[0], LK[2], -LK[1]], fov=FOV, plate=wide, sun=[SD[0], SD[2], -SD[1]], exposure=1.0, sat=1.15, haze=['#3a3878', 46, .55] if LIT else ['#12123a', 40, .28] if DROP else ['#1a1a48', 40, .5], seats=seats, screen=dict(at=[SCR['at'][0], SCR['at'][2], -SCR['at'][1]], w=SCR['w'], h=SCR['h'], tilt=SCR['tilt']), bowls=[[x, z, -y] for x, y, z in BOWL], gate=GW), key)
