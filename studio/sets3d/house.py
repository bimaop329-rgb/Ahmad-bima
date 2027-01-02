# ENV_HOUSE_v01: inside the brothers' home in Laughed At (outside: yard.py). Tobi's bedroom and the family kitchen. Our own rooms; mood of the owner's picture 3A: warm yellow wall, green cupboards, window over the sink with hills, red-brown tiles.
#   python house.py <out folder> <scale 0..1> <samples> <room_camera> [morning | evening | night]
#   kit_book (the notebook on the table) kit_photos (birthday pictures) kit_bin (the letter)
#   bed_wide (whole room) bed_bed (the bed from its foot) bed_door (the door to the hall) | kit_front (sink, window, fridge) kit_table (low, two people in profile) kit_stove (Mom's place) kit_door (who comes in)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
OUT, SC, SPP, WHAT = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; DAY = sys.argv[5] if len(sys.argv) > 5 else 'morning'; ROOM, CAM = WHAT.split('_'); s = reset()
CAMS = dict(bed_wide=((1.55, -2.75, 1.5), (-.28, 1.2, .88), 44), bed_bed=((.62, -1.55, 1.42), (-.18, 1.55, .98), 36), bed_door=((-1.35, -1.9, 1.35), (1.75, 1.25, 1.02), 40), bed_eyes=((-.10, 1.66, 1.04), (-.95, .62, 1.42), 62),
  kit_front=((.45, -3.0, 1.42), (-.05, 1.6, 1.10), 44), kit_table=((.1, -2.75, 1.05), (0, .6, 1.0), 38), kit_stove=((.95, -1.05, 1.45), (-1.35, 2.3, 1.18), 38), kit_book=((.62, -1.95, 1.78), (-1.0, -.05, .92), 34), kit_photos=((-1.55, 1.05, 1.45), (-3.0, 1.72, 1.37), 34), kit_bin=((1.30, .15, 1.02), (1.72, 1.45, .50), 32), kit_floor=((.55, -3.05, 1.0), (1.05, 1.6, .74), 46), kit_door=((-1.0, -1.7, 1.4), (2.7, 1.0, 1.08), 40)); AT, LK, FOV = CAMS[WHAT]
white = plain('white', '#f8f2e4', .55, .03, .04); dk = plain('dk', '#453f5c', .5); brass = plain('brass', '#d9a24e', .35); glassy = plain('glassy', '#dfeef5', .15); red = plain('red', '#d9452f', .5); yl = plain('yl', '#f2b93a', .55); blue = plain('blue', '#3f74b5', .6); steel = plain('steel', '#b9c0cc', .3); paper = plain('paper', '#fffaf0', .8, .03, .03); ink = plain('ink', '#3a3152', .6)
oak = wood('oak', '#a9703c', '#c98d52', '#e0ae74', 0, .08, .7); oakv = wood('oakv', '#a9703c', '#c98d52', '#e0ae74', 2, .08, .7); dark = wood('dark', '#6b3f24', '#8c5632', '#ab7345', 0, .1); darkv = wood('darkv', '#6b3f24', '#8c5632', '#ab7345', 2, .1)
def pic(x, y, z, w, h, c, wall='far'): # a small thing flat on the far wall
    box(x, y, z, w, .02, h, c, .004)
def photo(i, x, y, z, w):  # a birthday picture on the left wall (tex/birthdays.py draws them)
    o = mesh([(x, y - w / 2, z - w / 2), (x, y + w / 2, z - w / 2), (x, y + w / 2, z + w / 2), (x, y - w / 2, z + w / 2)], [(0, 1, 2, 3)]); m = bpy.data.materials.new('photo%d' % i); m.use_nodes = True; N = m.node_tree; t = N.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex', 'birthday%d.png' % i)); b = next(n for n in N.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .5; N.links.new(t.outputs[0], b.inputs['Base Color']); uv = o.data.uv_layers.new(); [setattr(uv.data[k], 'uv', p) for k, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; o.data.materials.clear(); o.data.materials.append(m)
def window(cx, y, cz, w, h, axis='far'):  # frame, cross and sill. axis far: in the far wall, left: in the left wall
    def b(a, z, sa, sz, d=.10, o=0): box(cx + a, y - .02 + o, cz + z, sa, d, sz, white, .01) if axis == 'far' else box(y + .02 - o, cx + a, cz + z, d, sa, sz, white, .01)
    for q in (-1, 1): b(q * (w / 2 + .03), 0, .09, h + .15); b(0, q * (h / 2 + .03), w + .17, .092, .12)
    b(0, 0, .045, h, .05); b(0, h * .12, w, .045, .06); b(0, -h / 2 - .09, w + .26, .05, .22, -.05)
def wall_hole(x0, x1, z1, y, t, holes, m, axis='far'):  # a wall with rectangular holes: [(a0, a1, z0, z1)]
    A = sorted({x0, x1, *(h for q in holes for h in q[:2])}); Z = sorted({0, z1, *(h for q in holes for h in q[2:])})
    for a, b in zip(A, A[1:]):
        for c, d in zip(Z, Z[1:]):
            if any(q[0] <= (a + b) / 2 <= q[1] and q[2] <= (c + d) / 2 <= q[3] for q in holes): continue
            box((a + b) / 2, y + t / 2, (c + d) / 2, b - a, t, d - c, m, 0) if axis == 'far' else box(y - t / 2, (a + b) / 2, (c + d) / 2, t, b - a, d - c, m, 0)
def boards(x0, x1, y0, y1, m, w=.16):
    for i in range(int((x1 - x0) / w) + 1):
        y = y0 - R.random()
        while y < y1: L = R.uniform(.9, 1.7); box(x0 + (i + .5) * w, y + L / 2, -.02, w - .004, L - .004, .04, m, .003); y += L
def rod(a, b, r, m): tube([a, b], r, m, 12)
def cushion(x, y, z, sx, sy, sz, m, rot=(0, 0, 0), sub=3):  # soft: a box that is blown round
    o = mesh([(i * sx / 2, j * sy / 2, k * sz / 2) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], BF, m, True); q = o.modifiers.new('b', 'BEVEL'); q.width = min(sx, sy, sz) * .42; q.segments = 4; q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = sub - 1; o.location = (x, y, z); o.rotation_euler = rot; return o
def cloth(f, x0, x1, y0, y1, m, nx=70, ny=90, th=.03):  # a blanket: height f(x, y)
    X, Y = np.linspace(x0, x1, nx), np.linspace(y0, y1, ny); o = mesh([(x, y, f(x, y)) for y in Y for x in X], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], m, True); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = th; q.offset = 1; return o
def lamp(loc, to, col, e, size): l = bpy.data.lights.new('l', 'AREA'); l.color = srgb(col); l.energy = e; l.size = size; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
def bulb(loc, col, e, r=.06): l = bpy.data.lights.new('p', 'POINT'); l.color = srgb(col); l.energy = e; l.shadow_soft_size = r; o = bpy.data.objects.new('p', l); s.collection.objects.link(o); o.location = loc
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
def hills(y, zf, night):  # what one sees through the window over the sink: meadow, round hills, trees
    g = Mat('hill', 1); v = g.coord(rnd=False); n = g.noise(v, .25, 5); grs = g.out(g.ramp(n, [(.35, '#5f9a3e'), (.55, '#86bd4c'), (.7, '#b2d463')] if not night else [(.35, '#1f2f52'), (.7, '#2d4268')]))
    for k, (d, h, c) in enumerate(((9, .2, 1), (20, 2.2, 2), (38, 5, 3))): mesh([(x, y + d + 4 * j, zf - 1.5 + j * (h + h * .4 * math.sin(x * .16 + k * 2) + h * .3 * math.sin(x * .07 + k))) for j in (0, 1) for x in np.linspace(-60, 60, 90)], [(i, i + 1, 90 + i + 1, 90 + i) for i in range(89)], grs, True)
    L = leafmat('lf'); [bush([((x, y + d, zf - .2 + r), r)], .28, 420, ['#3f7f35', '#5ba044', '#7cbb52'] if not night else ['#16264a', '#1d3258'], L) for x, d, r in ((-4.6, 12, 1.3), (-2.0, 17, 1.5), (3.4, 11, 1.25), (6.6, 18, 1.9), (.9, 24, 1.8))]
info = {}
if ROOM == 'bed':
    X, Y0, Y1, H = 2.35, -3.3, 2.1, 2.6; wallc = plain('wall', '#86b3c9' , .85, .02, .05); fl = wood('fl', '#a86f42', '#c58b57', '#dba873', 1, .1, .8); boards(-X, X, Y0, Y1, fl); box(0, -.6, -.08, 2 * X, 5.6, .06, dark, 0)
    wall_hole(-X - .1, X + .1, H, Y1, .12, [], wallc); wall_hole(Y0, Y1, H, -X, .12, [(-.35, 1.05, .95, 2.15)], wallc, 'left'); wall_hole(Y0, Y1, H, X + .12, .12, [(.35, 1.25, 0, 2.08)], wallc, 'left'); box(0, Y0 - .06, H / 2, 2 * X, .12, H, wallc, 0); box(0, -.6, H + .05, 2 * X + .3, 6, .1, white, 0)
    for a in ((0, Y1 - .02, 2 * X, .04),): box(a[0], a[1], .07, a[2], a[3], .14, white, .01)
    for x in (-X + .02, X - .02): box(x, -.6 if x < 0 else -1.5, .07, .04, 5.3 if x < 0 else 3.5, .14, white, .01)
    window(.35, -X, 1.55, 1.4, 1.2, 'left')
    for d, k in ((-.62, 1), (.98 + .36, -1)):  # curtains
        cu = plain('cu', '#f0a24a', .9, .04, .06); n = 26; yy = [(-.35 if k > 0 else 1.05) - .22 * k + k * .40 * i / n for i in range(n + 1)]; P = [(-X + .13 + .035 * math.sin(i * 1.5), y, z) for z in (.72, 2.32) for i, y in enumerate(yy)]; o = mesh(P, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], cu, True); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .015
    rod((-X + .13, -.75, 2.34), (-X + .13, 1.45, 2.34), .016, brass)
    # bed: head at the far wall, its foot toward us
    bx = -.18; sheet = plain('sheet', '#fbf6ea', .9, .02, .03); frame = oak
    box(bx, Y1 - .05, .62, 1.22, .07, 1.0, oak, .03); [box(bx + d, Y1 - .05, .6, .09, .11, 1.12, oakv, .03) for d in (-.6, .6)]; [box(bx + d, 1.0, .30, .05, 2.05, .2, darkv, .015) for d in (-.56, .56)]; box(bx, -.03, .33, 1.2, .06, .42, oak, .025); [box(bx + d, -.03, .3, .09, .09, .6, oakv, .03) for d in (-.58, .58)]
    box(bx, 1.0, .42, 1.06, 2.0, .2, sheet, .06); cushion(bx, 1.76, .63, .74, .46, .20, plain('pil', '#fdfaf2', .9, .02, .03), (.22, 0, 0))
    bl = Mat('blanket', .95); v = bl.coord((1, 1, 1), rnd=False); tx = bl.n('TexChecker'); tx.inputs['Scale'].default_value = 7.5; tx.inputs[1].default_value = (*srgb('#3b5fa8'), 1); tx.inputs[2].default_value = (*srgb('#4f78c4'), 1); bl.link(v, tx.inputs[0]); blm = bl.out(tx.outputs[0]); lining = plain('lin', '#f3c04a', .9, .03, .04)
    def top(x, y):  # two legs under it, edges hanging down
        u = (x - bx); leg = max(math.exp(-((u - .12) / .10) ** 2), math.exp(-((u + .12) / .10) ** 2)); body = math.exp(-(u / .25) ** 4); up = ss(1.32, .95, y); z = .555 + .13 * body * up * (1 - .35 * ss(.9, .1, y)) + .05 * leg * ss(1.0, .6, y) + .07 * leg * math.exp(-((y - .16) / .10) ** 2) + .010 * math.sin(x * 11 + y * 5) * math.sin(y * 8) + .004 * math.sin(x * 23 - y * 12); e = max(0, abs(u) - .50); return z - ss(0, .13, e) * .30 - .25 * e
    def topf(x, y): return top(x, y) - ss(.07, -.02, y) * .10
    cloth(topf, bx - .665, bx + .665, .02, 1.28, blm, 90, 100); cloth(lambda x, y: top(x, 1.18) + .030 + .02 * math.sin((y - 1.10) * 16), bx - .62, bx + .62, 1.10, 1.30, lining, 70, 12, .03)
    # night table with alarm clock, lamp and a glass of water; chair with the school bag
    tx_ = bx + .98; box(tx_, 1.78, .27, .46, .42, .50, oak, .02); box(tx_, 1.565, .36, .38, .02, .17, oakv, .01); box(tx_, 1.55, .36, .07, .03, .03, brass, .008); box(tx_, 1.565, .15, .38, .02, .17, oakv, .01); box(tx_, 1.55, .15, .07, .03, .03, brass, .008)
    lathe([(0, .0), (.085, 0), (.085, .03), (.02, .05), (.02, .20), (0, .20)], red, (tx_ + .10, 1.85, .52)); shade = glow('shade', '#ffdf9a', 3.2 if DAY != 'morning' else .25); lathe([(.14, .17), (.085, .36)], shade, (tx_ + .10, 1.85, .52), 32)
    lathe([(0, 0), (.065, .0), (.07, .012), (.07, .045), (.06, .05), (0, .05)], yl, (tx_ - .09, 1.66, .60), 32, (math.pi / 2, 0, 0)); lathe([(0, .0), (.054, 0)], paper, (tx_ - .09, 1.608, .60), 32, (math.pi / 2, 0, 0)); box(tx_ - .09, 1.604, .618, .008, .004, .04, ink, 0); box(tx_ - .075, 1.604, .597, .032, .004, .008, ink, 0); [lathe([(0, .03), (.02, .022), (.03, 0), (0, 0)], yl, (tx_ - .09 + d, 1.64, .665), 16, (0, d * 9, 0)) for d in (-.04, .04)]; [box(tx_ - .09 + d, 1.64, .532, .014, .014, .03, yl, .003) for d in (-.04, .04)]
    # the big strong man he wants to be: a poster, drawn in flat shapes; a small paper beside it with a bar and dates
    px, pz = .98, 1.72; pic(px, Y1 - .012, pz, .62, .86, plain('po', '#f2693c', .8, .02, .03)); pic(px, Y1 - .024, pz, .56, .80, plain('po2', '#ffd05a', .8, .02, .03))
    def flat(P, m, d=.038): mesh([(px + x, Y1 - d, pz + z) for x, z in P], [tuple(range(len(P)))], m)
    arc = lambda cx, cz, r, n=24, sx=1: [(cx + r * sx * math.cos(TAU * i / n), cz + r * math.sin(TAU * i / n)) for i in range(n)]
    sil = ink; flat(arc(0, .10, .055), sil); flat([(-.13, .04), (.13, .04), (.075, -.17), (-.075, -.17)], sil); flat([(-.075, -.16), (.075, -.16), (.10, -.34), (.02, -.34), (0, -.22), (-.02, -.34), (-.10, -.34)], sil)
    for q in (-1, 1): flat(arc(q * .165, .055, .05), sil, .040); flat([(q * .13, .05), (q * .20, .03), (q * .225, .20), (q * .175, .20)], sil, .041); flat(arc(q * .20, .215, .03), sil, .042)
    flat([(-.25, .225), (.25, .225), (.25, .245), (-.25, .245)], sil, .044); [flat(arc(q * .235, .235, .06, sx=.42), sil, .046) for q in (-1, 1)]
    for i, (x, z, w, h, c) in enumerate(((-1.20, 1.85, .30, .22, paper), (-1.28, 1.52, .22, .28, yl), (-.98, 1.60, .2, .2, plain('pk', '#f5a3a0', .8)))): pic(x, Y1 - .012, z, w, h, c); [pic(x - .02 + .01 * k, Y1 - .024, z + h * .22 - k * h * .2, w * (.6 - .1 * (k % 2)), .008, ink) for k in range(3)]
    # desk under the window with books, pencils, a globe; a small black hand weight on the floor
    box(-X + .33, .35, .72, .58, 1.5, .045, oak, .012); [box(-X + .33 + a, .35 + b, .35, .05, .05, .70, oakv, .01) for a in (-.24, .24) for b in (-.70, .70)]
    for i, (c, h, w) in enumerate(((red, .24, .04), (blue, .21, .05), (yl, .25, .035), (white, .2, .05), (dk, .23, .04))): box(-X + .24, .86 + i * .052, .745 + h / 2, .17, w, h, c, .004, (.0, 0, 0))
    lathe([(0, 0), (.04, 0), (.045, .1), (.038, .1), (.036, .01)], blue, (-X + .42, .55, .745), 24); [rod((-X + .42 + .012 * k, .55, .76), (-X + .42 + .03 * k, .55 + .02 * k, .92), .005, (red, yl, dk)[k % 3]) for k in (-1, 0, 1)]; box(-X + .36, .05, .755, .30, .22, .012, paper, .002, (0, 0, .2)); box(-X + .36, .05, .763, .26, .004, .003, ink, 0, (0, 0, .2))
    pink = plain('pink', '#1d1d24', .36); [cushion(x, .62 if 0 else -.42, .065, .11, .12, .12, pink) for x in (-1.05, -.79)]; rod((-1.05, -.42, .065), (-.79, -.42, .065), .018, steel)
    # rug, chair with bag, door, shelf with cups nobody won
    lathe([(0, .012), (.92, .012), (.94, .006), (.94, 0)], plain('rug', '#e9d3a0', .95, .02, .08), (.55, -.95, .0), 60); lathe([(.60, .016), (.78, .016)], plain('rug2', '#d86a4a', .95), (.55, -.95, .0), 60); lathe([(0, .016), (.30, .016)], plain('rug3', '#5b8fb0', .95), (.55, -.95, .0), 60)
    cx, cy = 1.55, 1.50; box(cx, cy, .44, .42, .42, .04, dark, .015); [box(cx + a, cy + b, .22, .04, .04, .44, darkv, .01) for a in (-.18, .18) for b in (-.18, .18)]; [box(cx + a, cy + .19, .68, .04, .04, .5, darkv, .01) for a in (-.18, .18)]; [box(cx, cy + .19, z, .38, .025, .06, dark, .01) for z in (.72, .88)]
    doorm = painted('door', '#f4ead2', '#b98d62', 2, .15); box(X + .02, .80, 1.03, .05, .86, 2.05, doorm, .01); [box(X - .012, .80 + a, z, .02, .30, h, plain('pan', '#e9dcc0', .6), .012) for a in (-.19, .19) for z, h in ((.55, .7), (1.45, .8))]; [box(X, .80 + q * .48, 1.05, .09, .08, 2.14, white, .01) for q in (-1, 1)]; box(X, .80, 2.12, .09, 1.06, .09, white, .01); lathe([(0, .05), (.03, .045), (.035, .02), (.012, 0)], brass, (X - .02, .46, 1.0), 20, (0, -math.pi / 2, 0))
    box(X - .12, -.75, 1.55, .20, 1.1, .03, oak, .008); [box(X - .12, -1.15 + i * .07, 1.565 + h / 2, .15, .05, h, c, .004) for i, (h, c) in enumerate(((.2, blue), (.23, red), (.19, yl), (.22, dk), (.2, white)))]
    info = dict(sat=1.10, exposure=1.18)
else:
    X, Y0, Y1, H = 3.0, -3.3, 2.6, 2.65; night = DAY == 'night'; wallc = plain('wall', '#fbe09a', .85, .02, .05); tile = plain('tile', '#f4f6f0', .25, .035, .03); green = painted('green', '#5d9a78', '#9a6a42', 2, .12, .03); green2 = plain('green2', '#4b8467', .6); top = wood('top', '#a9703c', '#c98d52', '#e0ae74', 0, .06, .7)
    tf = [plain('t%d' % i, c, .55, .05, .08) for i, c in enumerate(('#b5573c', '#a84c36', '#c0654a'))]; box(0, -.3, -.045, 6.4, 6.4, .05, plain('fug', '#8a5a48', .9), 0)
    for i in range(20):
        for j in range(20): box(-X + .15 + i * .31, Y0 + .15 + j * .31, -.01, .298, .298, .022, tf[R.randrange(3)], .006)
    wx, wz, ww, wh = -.15, 1.62, 1.5, 1.05; wall_hole(-X - .1, X + .1, H, Y1, .12, [(wx - ww / 2, wx + ww / 2, wz - wh / 2, wz + wh / 2)], wallc); wall_hole(Y0, Y1, H, -X, .12, [], wallc, 'left'); wall_hole(Y0, Y1, H, X + .12, .12, [(.25, 1.25, 0, 2.1)], wallc, 'left'); box(0, Y0 - .06, H / 2, 2 * X, .12, H, wallc, 0); box(0, -.35, H + .05, 2 * X + .3, 6.3, .1, white, 0)
    window(wx, Y1, wz, ww, wh); hills(Y1, 0, night)
    # tiles behind the worktop
    for i in range(33):
        for j in range(4):
            x = -X + .09 + i * .152; z = .99 + j * .152
            if x > 1.72 or (abs(x - wx) < ww / 2 + .14 and z > wz - wh / 2 - .20): continue
            box(x, Y1 - .012, z, .147, .02, .147, tile, .006)
    # lower cupboards with worktop, sink, stove; upper cupboards left and right of the window
    def front(x, z, w, h, y): box(x, y, z, w - .02, .025, h - .02, green, .008); box(x, y - .016, z, w - .13, .012, h - .13, green2, .006); lathe([(0, .03), (.014, .026), (.008, 0)], brass, (x + (w / 2 - .06), y - .02, z + h / 2 - .1 if h > .3 else z), 14, (math.pi / 2, 0, 0))
    box(-.64, Y1 - .30, .46, 4.70, .58, .84, green2, .01); box(-.64, Y1 - .31, .90, 4.74, .64, .045, top, .012); box(-.64, Y1 - .27, .03, 4.66, .5, .08, dk, 0)
    for x, w in ((-2.72, .52), (-1.13, .5), (-.60, .5), (-.10, .5), (.42, .5), (.94, .5), (1.46, .5)): front(x, .36, w, .58, Y1 - .60); front(x, .765, w, .21, Y1 - .60)
    def upper(x, w): box(x, Y1 - .17, 1.95, w, .32, .78, green2, .01); front(x - w / 4, 1.95, w / 2, .78, Y1 - .335); front(x + w / 4, 1.95, w / 2, .78, Y1 - .335)
    upper(-2.62, .72); upper(1.24, .9); box(-1.26, Y1 - .14, 1.66, .50, .24, .03, oak, .008)
    for i, (r, h, c) in enumerate(((.05, .13, red), (.045, .1, white), (.05, .15, yl))): lathe([(0, 0), (r, 0), (r, h), (r * .8, h + .012), (0, h + .012)], c, (-1.42 + i * .15, Y1 - .15, 1.675), 24)
    lathe([(.22, .0), (.20, -.13), (0, -.14)], steel, (wx, Y1 - .33, .925), 40); lathe([(.20, .0), (.235, .004), (.235, -.004)], steel, (wx, Y1 - .33, .928), 40); tube([(wx, Y1 - .07, .92), (wx, Y1 - .07, 1.14), (wx, Y1 - .10, 1.21), (wx, Y1 - .17, 1.23), (wx, Y1 - .23, 1.19), (wx, Y1 - .235, 1.15)], .014, steel, 12)
    sx = -1.90; box(sx, Y1 - .32, .46, 1.0, .64, .90, white, .02); box(sx, Y1 - .32, .925, 1.0, .64, .02, dk, .006); box(sx, Y1 - .645, .40, .82, .02, .46, dk, .02); rod((sx - .36, Y1 - .69, .68), (sx + .36, Y1 - .69, .68), .012, steel); [lathe([(0, .03), (.025, .028), (.028, 0)], red, (sx - .33 + .22 * k, Y1 - .645, .80), 18, (math.pi / 2, 0, 0)) for k in range(4)]
    lathe([(0, 0), (.13, 0), (.15, .035), (.155, .035), (.135, -.006), (0, -.006)], dk, (sx + .22, Y1 - .46, .945), 32); rod((sx + .33, Y1 - .55, .97), (sx + .52, Y1 - .72, .985), .012, dk); lathe([(0, 0), (.12, 0), (.125, .16), (.115, .16), (.11, .01), (0, .01)], red, (sx - .22, Y1 - .24, .94), 32); lathe([(0, .03), (.02, .025), (.03, .012), (.125, 0)], red, (sx - .22, Y1 - .24, 1.10), 32)
    box(sx, Y1 - .20, 2.02, .9, .38, .14, steel, .02); mesh([(sx - .45, Y1 - .39, 2.09), (sx + .45, Y1 - .39, 2.09), (sx + .2, Y1 - .25, 2.4), (sx - .2, Y1 - .25, 2.4), (sx - .45, Y1, 2.09), (sx + .45, Y1, 2.09), (sx + .2, Y1, 2.4), (sx - .2, Y1, 2.4)], [(0, 1, 2, 3), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7)], steel)
    # fridge with the week plan and a child's drawing
    fx = 2.24; fr = plain('fr', '#f2e6cc', .3, .02, .03); box(fx, Y1 - .36, .96, .84, .70, 1.88, fr, .06); box(fx, Y1 - .72, .58, .82, .03, 1.08, fr, .03); box(fx, Y1 - .72, 1.52, .82, .03, .74, fr, .03); [rod((fx - .34, Y1 - .775, a), (fx - .34, Y1 - .775, b), .014, steel) for a, b in ((.72, 1.06), (1.22, 1.50))]
    fy = Y1 - .742; box(fx + .08, fy, 1.58, .38, .008, .44, paper, .002); box(fx + .08, fy - .006, 1.77, .36, .006, .05, red, 0); [box(fx - .09 + .057 * k, fy - .006, 1.56, .004, .005, .36, ink, 0) for k in range(7)]; [box(fx + .08, fy - .006, 1.42 + .065 * k, .36, .005, .004, ink, 0) for k in range(6)]; [box(fx - .06 + .057 * k, fy - .008, 1.46 + .065 * (k * 3 % 5), .035, .004, .03, (red, blue, yl, green2)[k % 4], 0) for k in range(6)]; [lathe([(0, .012), (.016, .01), (.016, 0)], c, (fx + a, fy - .006, z), 16, (math.pi / 2, 0, 0)) for a, z, c in ((-.10, 1.79, blue), (.26, 1.79, yl), (.1, .98, red))]; box(fx + .1, fy, .86, .28, .008, .2, yl, .002, (0, .06, 0))
    # table with five chairs of four different families, bowls, milk
    ty = -.15; box(0, ty, .735, 1.75, .92, .045, oak, .015); box(0, ty, .67, 1.55, .74, .09, dark, .01); [box(a, ty + b, .34, .075, .075, .68, darkv, .012) for a in (-.76, .76) for b in (-.36, .36)]
    def chair(x, y, a, m, mv):
        c_, s_ = math.cos(a), math.sin(a); P = lambda u, v: (x + u * c_ - v * s_, y + u * s_ + v * c_)
        box(*P(0, 0), .45, .42, .42, .04, m, .015, (0, 0, a)); [box(*P(u, v), .22, .04, .04, .45, mv, .01, (0, 0, a)) for u in (-.18, .18) for v in (-.18, .18)]; [box(*P(u, .19), .72, .04, .035, .55, mv, .01, (0, 0, a)) for u in (-.18, .18)]; [box(*P(0, .19), z, .36, .022, .07, m, .01, (0, 0, a)) for z in (.70, .84, .96)]
    if CAM == 'table': chair(-1.28, ty, math.pi / 2, oak, oakv); chair(1.28, ty, -math.pi / 2, oak, oakv); chair(.0, ty + .72, 0, dark, darkv)
    elif CAM == 'door': chair(-.45, ty + .74, 0, dark, darkv); chair(.45, ty + .74, 0, dark, darkv)
    elif CAM == 'floor': chair(-.45, ty + .74, 0, dark, darkv); chair(.45, ty + .74, 0, dark, darkv)
    else: chair(-.45, ty + .74, 0, dark, darkv); chair(1.25, ty + .05, -math.pi / 2 - .1, oak, oakv); chair(.45, ty + .74, 0, dark, darkv)
    def bowl(x, y, c): lathe([(0, .0), (.045, 0), (.05, .012), (.095, .06), (.088, .06), (.045, .018), (0, .018)], c, (x, y, .758), 32); lathe([(0, .048), (.078, .048)], paper, (x, y, .758), 32)
    bowl(.62, ty + .02, red); bowl(-.45, ty + .2, blue); box(.10, ty + .12, .758 + .11, .085, .085, .22, paper, .006); box(.10, ty + .075, .84, .087, .006, .07, blue, 0); box(-.02, ty + .28, .758 + .15, .2, .065, .30, yl, .004); box(-.02, ty + .245, .93, .15, .004, .12, red, 0); lathe([(0, 0), (.032, 0), (.036, .1), (.032, .1), (.028, .01)], glassy, (-.72, ty + .05, .758), 20)
    # bin, door to the hall, lamp over the table, birthday pictures, plant, towel
    lathe([(0, 0), (.16, 0), (.18, .46), (.17, .46), (.15, .02)], steel, (1.75, Y1 - 1.15, .0), 36); lx, ly = 1.75, Y1 - 1.15; [box(lx + a, ly + b, .36 + .02 * k, .13, .012, .17, paper, .002, (r1, r2, r3)) for k, (a, b, r1, r2, r3) in enumerate(((-.07, .05, .3, .7, .2), (.08, .06, -.4, -.5, 1.), (.0, .08, .9, .2, .5)))]
    box(lx, ly - .035, .47, .24, .004, .30, paper, .001, (-.42, .16, .05)); q_ = bpy.data.objects.new('letter', None); s.collection.objects.link(q_); q_.location = (lx, ly - .035, .47); q_.rotation_euler = (-.42, .16, .05)
    def on(o): o.parent = q_; return o
    on(box(0, -.0035, .115, .20, .002, .035, blue, 0)); on(box(.078, -.0035, -.10, .045, .002, .045, red, .001)); [on(box(-.005 - .02 * (k == 4), -.0035, .068 - .028 * k, .18 - .04 * (k == 4), .002, .006, ink, 0)) for k in range(5)]
    c = bpy.data.curves.new('uni', 'FONT'); c.body, c.size, c.extrude, c.align_x, c.align_y = 'UNIVERSITY', .027, .001, 'CENTER', 'CENTER'; c.materials.append(paper); o = bpy.data.objects.new('uni', c); s.collection.objects.link(o); o.location = (0, -.0055, .115); o.rotation_euler = (math.pi / 2, 0, 0); on(o); bulb((X + .9, .9, 2.3), '#ffd9a0', 30 if not night else 12)
    hw = plain('hallw', '#e9c98c', .9); box(X + 1.5, .2, 1.3, .05, 5, 2.8, hw, 0); box(X + .8, -2.2, 1.3, 1.6, .05, 2.8, hw, 0); box(X + .8, 2.62, 1.3, 1.6, .05, 2.8, hw, 0); box(X + .8, .2, 2.7, 1.6, 5, .05, white, 0); box(X + .8, .2, -.03, 1.6, 5, .05, dark, 0); [box(X, .75 + q * .55, 1.06, .18, .10, 2.16, white, .01) for q in (-1, 1)]; box(X, .75, 2.16, .18, 1.2, .1, white, .01)
    shade = glow('shade', '#ffe3a2', 5 if night else .8); lathe([(.05, .22), (.10, .20), (.24, .0), (.235, 0), (.09, .19)], red, (0, ty, 1.95), 40); lathe([(0, .03), (.06, .05), (0, .1)], shade, (0, ty, 1.95), 20); rod((0, ty, 2.15), (0, ty, H), .008, dk)
    for i, (y, z, c) in enumerate(((1.9, 1.62, '#9fd0e8'), (1.55, 1.50, '#f5c6a0'), (1.9, 1.24, '#cfe6a8'), (1.52, 1.12, '#f0b0b8'))): box(-X + .015, y, z, .03, .30, .30, oakv, .006); photo(i, -X + .034, y, z, .25)
    lathe([(0, 0), (.06, 0), (.085, .12), (.07, .12), (.05, .02)], red, (wx + .52, Y1 - .07, 1.045), 24); bush([((wx + .52, Y1 - .09, 1.26), .11)], .05, 9000, ['#4f9a3e', '#77bb50', '#3b7f35'], leafmat('pl')); box(-1.2, Y1 - .63, .62, .2, .02, .36, yl, .01)
    for z in (.07,): box(-X + .02, -.9, z, .04, 4.4, .14, white, .01); box(X - .02, -1.5, z, .04, 3.4, .14, white, .01)
    info = dict(sat=1.08, exposure=1.3 if not night else 1.1)
# ---- light
morning = DAY == 'morning'; W = bpy.data.worlds.new('w'); s.world = W; W.use_nodes = True; bg = next(x for x in W.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*srgb(dict(morning='#cfe8ff', evening='#ffc890', night='#2a3a78')[DAY]), 1); bg.inputs[1].default_value = dict(morning=1.15, evening=.8, night=.45)[DAY]
if ROOM == 'bed': SD = Vector((-.80, -.44, .42)).normalized() if morning else Vector((-.90, -.05, .24)).normalized()
else: SD = Vector((-.28, .80, .46)).normalized() if morning else Vector((-.3, .8, .4)).normalized()
sn = sun(tuple(SD), dict(morning='#ffe2b0', evening='#ff9a4a', night='#8fa6ff')[DAY], dict(morning=7.5, evening=6, night=.5)[DAY], 1.3)
if ROOM == 'bed':
    lamp((-X + .2, .35, 1.6), (1, .3, .6), dict(morning='#fff0d8', evening='#ffb070', night='#7f95f0')[DAY], dict(morning=60, evening=40, night=16)[DAY], 1.3); lamp((.3, -2.6, 2.3), (-.1, 1.2, .6), dict(morning='#ffeedd', evening='#d9b0c8', night='#6f80d8')[DAY], dict(morning=62, evening=34, night=12)[DAY], 2.2)
    if not morning: bulb((tx_ + .10, 1.80, .80), '#ffc873', 16)
else:
    lamp((wx, Y1 - .1, wz), (0, -1, .6), dict(morning='#fff3dc', evening='#ffb070', night='#7f95f0')[DAY], dict(morning=70, evening=40, night=10)[DAY], 1.3); lamp((.3, -2.7, 2.4), (0, 1, .9), dict(morning='#ffe9cf', evening='#e0b0a8', night='#8a86d8')[DAY], dict(morning=105, evening=40, night=14)[DAY], 2.6)
    if night: bulb((0, ty, 1.93), '#ffcf86', 60, .1)
wide = math.degrees(2 * math.atan(math.tan(math.radians(FOV / 2)) * 1.15)); camera(AT, LK, wide, 2208, 1242, SC)
plates(OUT, SPP, dict(at=[AT[0], AT[2], -AT[1]], look=[LK[0], LK[2], -LK[1]], fov=FOV, plate=wide, sun=[SD[0], SD[2], -SD[1]], **info), sn)
