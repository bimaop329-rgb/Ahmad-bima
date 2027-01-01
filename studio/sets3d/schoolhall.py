# ENV_SCHOOLHALL_v02 (ENV_SCHOOLHALL_v01 = state whole): the sports hall of Tobi's school, morning sun through high windows. Our own room, mood of the owner's picture 3C.
#   python schoolhall.py <out folder> <scale 0..1> <samples> <camera> [whole | crack1 | crack2 | hole]      cameras: front (to the door wall) back (over his shoulder to the school) down (from above) feet (his shoes) under (from below the floor, up through the hole)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; STATE = sys.argv[5] if len(sys.argv) > 5 else 'whole'; ROOF = STATE == 'roof'; NEW = ROOF or STATE == 'new'; STATE = 'whole' if NEW else STATE; s = reset(); import kit, floorbreak; X, Y0, Y1, H = 9.0, -9.5, 11.5, 7.2  # half width, near wall, far wall, height
CAMS = dict(front=((.5, -5.4, 1.42), (-.1, 1, 1.22), 38), back=((1.3, 3.6, 2.15), (-.25, -6, .75), 42), down=((.0, -3.0, 5.6), (0, .35, 0), 40), feet=((.35, -1.9, .42), (0, .2, .22), 34), up=((.9, -3.3, .75), (-.05, .62, 3.75), 72), under=((.12, -.35, -4.4), (0, .5, 0), 46)); AT, LK, FOV = CAMS[CAM]
floor = wood('fl', '#c9935a', '#dbaa70', '#e8c08a', 1, .09, .8); wall = plain('wall', '#f6ead2', .85, .03, .04); low = plain('low', '#4aa3a0', .55, .05, .06); white = plain('white', '#f7f3ea', .5, .03, .04); blue = plain('blue', '#3f6fb8', .5); red = plain('red', '#dd4f3e', .5); lines = plain('li', '#fdf8ec', .5, .02, .02); yl = plain('yl', '#f4bd3b', .5); dk = plain('dk', '#4a4560', .5); bar = wood('bar', '#b87a3c', '#d09550', '#e2b06c', 2, .1); mat_ = plain('mat', '#3b78c9', .8); roof = plain('roof', '#dfe6ea', .7, .04, .05); steel = plain('st', '#6f8fae', .5); glass = glow('glass', '#eaf6ff', 1.5); lampm = glow('lp', '#fff6df', 7); rope = plain('rope', '#c9a877', .9)
# floor boards, laid lengthwise
newer = wood('nw', '#e6bd7c', '#f2d097', '#fbe2b4', 1, .07, .8)
torn = wood('torn', '#c98f4e', '#e6bd80', '#f6dcaa', 1, .12, .5); joist = wood('joist', '#6b4426', '#8a5c34', '#a8794a', 0, .12)
if STATE != 'whole': floorbreak.below(STATE, kit, joist, torn, plain('pit', '#050409', 1, 0, 0))
w = .24
for i in range(int(2 * X / w) + 1):
    y = Y0 - R.random() * 2
    while NEW and y < Y1:  # clue: inside the red circle the boards are newer, somebody has closed a hole here before
        L = R.uniform(1.6, 2.6); x = -X + (i + .5) * w; h = math.sqrt(max(0, 1.84 ** 2 - x * x)); P = sorted({y, y + L, *[q for q in (.9 - h, .9 + h) if h and y < q < y + L]})
        for a, b in zip(P, P[1:]): box(x, (a + b) / 2, -.02, w - .004, b - a - .004, .04, newer if h and abs((a + b) / 2 - .9) < h else floor, .004)
        y += L
    while y < Y1: L = R.uniform(1.6, 2.6); STATE != 'whole' and floorbreak.broken(STATE, -X + (i + .5) * w, y, L, floor, torn, kit) or box(-X + (i + .5) * w, y + L / 2, -.02, w - .004, L - .004, .04, floor, .004); y += L
def flat(P, m, z=.003): mesh([(x, y, z) for x, y in P], [tuple(range(len(P)))], m)
def strip(x0, y0, x1, y1, m, w=.055): a = math.atan2(y1 - y0, x1 - x0); u, v = -math.sin(a) * w / 2, math.cos(a) * w / 2; flat([(x0 - u, y0 - v), (x1 - u, y1 - v), (x1 + u, y1 + v), (x0 + u, y0 + v)], m)
def ring(cx, cy, r, m, a0=0, a1=TAU, w=.055, n=72, z=.0035): [flat([((r + d) * math.cos(a) + cx, (r + d) * math.sin(a) + cy) for a, d in ((A, -w / 2), (B, -w / 2), (B, w / 2), (A, w / 2))], m, z) for A, B in ((a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n) for i in range(n))]
for a in ((-7.2, -8.6, 7.2, -8.6), (-7.2, 10.4, 7.2, 10.4), (-7.2, -8.6, -7.2, 10.4), (7.2, -8.6, 7.2, 10.4), *(((-7.2, .9, 7.2, .9),) if STATE != 'hole' else ((-7.2, .9, -floorbreak.half(.9), .9), (floorbreak.half(.9), .9, 7.2, .9)))): strip(*a, lines)
ring(0, .9, 1.9, red, w=.07); ring(0, 10.4, 5.2, yl, math.pi, TAU); ring(0, 6.2, 1.5, lines)
# walls: green-blue boards below, cream above; far wall with doors, hoop, clock, climbing frames
for x in (-X, X): box(x * 1.011, 1, H / 2, .2, 21.4, H, wall, 0); box(x * .998, 1, .85, .05, 21.2, 1.7, low, 0); box(x * .995, 1, 1.72, .09, 21.2, .07, bar); box(x * .995, 1, .08, .08, 21.2, .16, dk)
for y, s_ in ((Y1, 1), (Y0, -1)): box(0, y + .1 * s_, H / 2, 18.4, .2, H, wall, 0); box(0, y - .02 * s_, .85, 18, .05, 1.7, low, 0); box(0, y - .05 * s_, 1.72, 18, .09, .07, bar); box(0, y - .05 * s_, .08, 18, .08, .16, dk)
for x in (-.62, .62): box(x, Y1 - .08, 1.12, 1.2, .09, 2.24, blue, .02); box(x, Y1 - .14, 1.62, .62, .02, .7, glass, .01); box(x * .25, Y1 - .16, 1.05, .05, .07, .34, white)
for x in (-1.32, 1.32): box(x, Y1 - .09, 1.18, .14, .14, 2.36, white)
box(0, Y1 - .09, 2.33, 2.78, .14, .14, white); box(0, Y1 - .8, 3.62, 1.9, .06, 1.15, white, .03); ring_ = [(.0 + .24 * math.cos(TAU * i / 30), Y1 - 1.1 + .24 * math.sin(TAU * i / 30), 3.22) for i in range(31)]; tube(ring_, .022, red); [beam((x, Y1, 3.9), (x * .7, Y1 - .8, 3.6), .06, .06, steel) for x in (-.6, .6)]
for z in (3.08, 4.16): box(0, Y1 - .84, z, 1.9, .02, .05, red, 0)
for x in (-.93, .93): box(x, Y1 - .84, 3.62, .05, .02, 1.12, red, 0)
for a in ((-.3, 3.3, -.3, 3.72), (.3, 3.3, .3, 3.72), (-.3, 3.72, .3, 3.72), (-.3, 3.3, .3, 3.3)): beam((a[0], Y1 - .845, a[1]), (a[2], Y1 - .845, a[3]), .045, .015, red, 0)
for i in range(16): a, b = TAU * i / 16, TAU * (i + .5) / 16; tube([(.23 * math.cos(a), Y1 - 1.1 + .23 * math.sin(a), 3.2), (.13 * math.cos(b), Y1 - 1.1 + .13 * math.sin(b), 2.78)], .007, white, 5); b = TAU * (i - .5) / 16; tube([(.23 * math.cos(a), Y1 - 1.1 + .23 * math.sin(a), 3.2), (.13 * math.cos(b), Y1 - 1.1 + .13 * math.sin(b), 2.78)], .007, white, 5)
lathe([(0, .05), (.34, .05), (.38, .0), (.34, -.03)], white, (4.0, Y1 - .05, 4.3), 40, (math.pi / 2, 0, 0)); ring2 = [(4.0 + .36 * math.cos(TAU * i / 40), Y1 - .1, 4.3 + .36 * math.sin(TAU * i / 40)) for i in range(41)]; tube(ring2, .03, dk); beam((4.0, Y1 - .12, 4.3), (4.1, Y1 - .12, 4.5), .03, .01, dk, 0); beam((4.0, Y1 - .12, 4.3), (3.78, Y1 - .12, 4.38), .025, .01, dk, 0)
for x in (-7.3, -6.1, -4.9, 5.5, 6.7):  # climbing frames
    for d in (-.55, .55): box(x + d, Y1 - .16, 1.5, .07, .14, 3.0, bar)
    for k in range(14): tube([(x - .55, Y1 - .2, .22 + k * .2), (x + .55, Y1 - .2, .22 + k * .2)], .022, bar, 8)
for x, c in ((-3.2, red), (-2.5, yl), (2.5, blue)): box(x, Y1 - .05, 3.2, .5, .02, 1.3, c, .01); mesh([(x - .25, Y1 - .07, 2.57), (x + .25, Y1 - .07, 2.57), (x, Y1 - .07, 2.32)], [(0, 1, 2)], c)
# windows high on both sides; the sun comes through the left ones
for x in (-X, X):
    for i in range(6):
        y = -7.4 + i * 3.2; box(x * .992, y, 4.55, .07, 2.5, 2.9, glass, 0) if x > 0 else None
        for d in (-1.3, 0, 1.3): box(x * .985, y + d, 4.55, .16, .10 if d else .06, 3.0, white)
        for z in (3.08, 4.55, 6.02): box(x * .985, y, z, .16, 2.7, .10 if z != 4.55 else .06, white)
# left wall gets real holes: cut by boolean
cut = [box(-X - .05, -7.4 + i * 3.2, 4.55, 1.2, 2.5, 2.9, white, 0) for i in range(6)]
for o in list(bpy.context.scene.objects):
    if o.type == 'MESH' and abs(o.location.x + X * 1.011) < .01 and abs(o.location.z - H / 2) < .01:
        for c in cut: q = o.modifiers.new('c', 'BOOLEAN'); q.object = c; q.solver = 'EXACT'
for c in cut: c.hide_render = True
mesh([(-16, -14, 9), (-16, 16, 9), (-16, 16, 0), (-16, -14, 0)], [(0, 1, 2, 3)], glow('out', '#bfe4ff', 1.1)).visible_shadow = False
# roof: panels, beams, lamps, two ropes
top = box(0, 1, H + .1, 18.6, 21.6, .2, roof, 0)
if ROOF:  # the barbell went through: a ragged hole, boards bent up and out, a few hanging, daylight falls in
    HX, HY = -.1, -.5; rr = [(1.0 + .16 * R.random()) * (1.10 if i % 5 == 0 else 1) for i in range(20)]; PT = [(HX + r * 1.15 * math.cos(TAU * i / 20), HY + r * math.sin(TAU * i / 20)) for i, r in enumerate(rr)]
    hole = mesh([(x, y, z) for z in (H - .5, H + .9) for x, y in PT], [tuple(range(19, -1, -1)), tuple(range(20, 40)), *[(i, (i + 1) % 20, 20 + (i + 1) % 20, 20 + i) for i in range(20)]], white); hole.hide_render = True; q = top.modifiers.new('c', 'BOOLEAN'); q.object = hole; q.solver = 'EXACT'
    under = wood('under', '#c98f4e', '#e6bd80', '#f6dcaa', 1, .12, .5)
    for i in range(20):
        a = TAU * i / 20; x, y = PT[i]; L = R.uniform(.45, .95); ca, sa = math.cos(a), math.sin(a)
        if i % 3: beam((x + .12 * ca, y + .12 * sa, H - .03), (x - L * .45 * ca, y - L * .45 * sa, H - L * R.uniform(.45, .9)), .20, .03, under if i % 2 else roof, .004)  # torn boards hanging into the room
        else: beam((x + .1 * ca, y + .1 * sa, H + .1), (x + .2 * ca, y + .2 * sa, H + .1 + L), .18, .035, under, .004)
    ql = bpy.data.lights.new('sh', 'SPOT'); ql.color = srgb('#fff0cc'); ql.energy = 2600; ql.spot_size = .42; ql.spot_blend = .35; ql.shadow_soft_size = .25; qo = bpy.data.objects.new('sh', ql); s.collection.objects.link(qo); qo.location = (HX + .5, HY - .5, H + 3.2); qo.rotation_euler = (Vector((0, .75, 0)) - qo.location).to_track_quat('-Z', 'Y').to_euler()
for i in range(7): y = -8 + i * 3; box(0, y, H - .14, 18, .22, .26, steel, .02); box(0, y, H - .78, 18, .14, .14, steel, .02); [beam((-X + k * 1.5, y, H - .78 if k % 2 else H - .2), (-X + (k + 1) * 1.5, y, H - .2 if k % 2 else H - .78), .07, .07, steel, .01) for k in range(12)]
for x in (-4.4, 0, 4.4):
    for i in range(6): ROOF and x == 0 and i == 2 or (box(x, -6.6 + i * 3, H - .95, .34, 1.7, .10, white), box(x, -6.6 + i * 3, H - 1.01, .24, 1.6, .02, lampm, 0))
for x in (-7.6, -6.9): tube([(x, 7.6 + .02 * math.sin(k), H - .3 - k * .62) for k in range(10)], .03, rope)
# things along the walls
for x, y, sz in ((8.0, 8.8, .0), (8.0, 8.8, .24), (8.0, 8.8, .48)): box(x, y, sz + .12, 1.5, 2.4, .22, mat_, .05)
for y in (3.2, 6.0): box(8.35, y, .40, .32, 2.3, .06, bar); [box(8.35, y + d, .19, .28, .06, .38, bar) for d in (-.9, .9)]
def ball(x, y, r, c): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, r), segments=32, ring_count=18); o = bpy.context.object; o.data.materials.append(c); bpy.ops.object.shade_smooth()
ball(7.6, 1.6, .15, red); ball(-7.9, 8.9, .15, yl); ball(-8.2, 8.5, .15, blue)
def lamp(loc, to, col, e, size): l = bpy.data.lights.new('l', 'AREA'); l.color = srgb(col); l.energy = e; l.size = size; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
lamp((0, -2, H - 1.1), (0, -2, 0), '#fff1da', 420, 9); lamp((0, 7, H - 1.1), (0, 7, 0), '#fff1da', 330, 8); lamp((3, Y0 + .6, 3), (0, 3, 1), '#ffe9cf', 200, 5)
SD = Vector((-.74, -.30, .62)).normalized(); sn = sun(tuple(SD), '#ffe7bd', 5.2, 1.2)
wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; bg = next(x for x in wd.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*srgb('#cfe6ff'), 1); bg.inputs[1].default_value = .9
wide = math.degrees(2 * math.atan(math.tan(math.radians(FOV / 2)) * 1.15)); camera(AT, LK, wide, 2208, 1242, SC)
plates(OUT, SPP, dict(at=[AT[0], AT[2], -AT[1]], look=[LK[0], LK[2], -LK[1]], fov=FOV, plate=wide, sun=[SD[0], SD[2], -SD[1]], exposure=1.0, sat=1.02), sn)
