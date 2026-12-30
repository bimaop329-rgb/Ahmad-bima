# 3D sets and food for this video (same helpers as videos/grandma-hands/sets3d/sets.py).
#   python sets.py <out dir> <scale 0..1> <samples> <plate> [plate ...]
import os
_h = open(os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../grandma-hands/sets3d/sets.py')).read()
exec(_h[:_h.index("def yard(")])
def only(objs): [setattr(o, 'visible_camera', False) for o in S.objects if o not in objs and o.type != 'CAMERA']
def start(seed): reset(); CA.clear(); R.seed(seed)
# ---------- food ----------
def fry(L, w, bend, m, puff=0, seg=26, n=20, seed=0):
    q = random.Random(seed); v = []; f = []; tw = q.uniform(-.25, .25); ph = q.uniform(0, 6)
    for j in range(seg + 1):
        u = j / seg; x = (u - .5) * L; z = -bend * (2 * u - 1) ** 2 * L; e = min(1, min(u, 1 - u) * L / (w * .32) + .55) if puff == 0 else math.sin(math.pi * min(max(u, .06), .94)) ** .45
        hw = w * .5 * e * (1 + .05 * math.sin(u * 9 + ph)); hz = hw * (1 if puff == 0 else puff); a0 = tw * u
        for i in range(n):
            a = TAU * i / n; c, s = math.cos(a), math.sin(a); k = .16 if puff == 0 else .75; y = hw * math.copysign(abs(c) ** k, c); zz = hz * math.copysign(abs(s) ** k, s); r = 1 + .02 * math.sin(a * 5 + u * 23 + ph)
            v.append((x, (y * math.cos(a0) - zz * math.sin(a0)) * r, z + (y * math.sin(a0) + zz * math.cos(a0)) * r))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(seg) for i in range(n)]; f += [tuple(range(n - 1, -1, -1)), tuple(seg * n + i for i in range(n))]
    return mesh('fry', v, f, m, True)
def fmat(name, a, b, rough=.45, bump=.5, coat=.15, sss=.25):
    m = mat(name, a, rough, 0, bump, 26, 0, sss=sss, coat=coat); n = m.node_tree.nodes; l = m.node_tree.links; p = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); tc = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 4.5; t.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], t.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .38; r.color_ramp.elements[1].position = .66; r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); return m
GOLD = lambda: [fmat('g1', (.95, .55, .08), (.72, .27, .025), .4, .9), fmat('g2', (1, .63, .13), (.8, .36, .04), .4, .9), fmat('g3', (.9, .46, .05), (.55, .17, .015), .4, .9)]
PALE = lambda: [fmat('p1', (.95, .72, .22), (.85, .56, .1), .22, .2, .6), fmat('p2', (.97, .77, .28), (.88, .6, .14), .22, .2, .6)]
def pile(ms, n, rad, h, z0, L, w, bend, puff=0, cx=0, cy=0, tilt=.35):
    out = []
    for i in range(n):
        u = i / n; r = rad * (1 - u) ** .6 * R.random() ** .5; a = R.random() * TAU; o = fry(L * R.uniform(.8, 1.15), w * R.uniform(.9, 1.1), bend * R.uniform(.5, 1.4), R.choice(ms), puff, seed=i)
        o.location = (cx + r * math.cos(a), cy + r * math.sin(a), z0 + h * u + w * .5); o.rotation_euler = (R.uniform(-.4, .4), R.uniform(-tilt, tilt), R.random() * TAU); out.append(o)
    return out
def salt(rad, h, z0, n=260, cx=0, cy=0):
    m = mat('salt', (.98, .98, .98), .2, coat=.5)
    for _ in range(n): a = R.random() * TAU; r = R.random() ** .5 * rad; box(cx + r * math.cos(a), cy + r * math.sin(a), z0 + h * (1 - r / rad) + .05, .016, .016, .016, m, 0, (R.random() * 3, R.random() * 3, 0))
def plate_(m, z=0, r=1, cx=0, cy=0): return lathe([(0, .05), (.62 * r, .05), (.72 * r, .08), (1.0 * r, .17), (1.03 * r, .16), (.74 * r, .03), (.5 * r, 0), (0, 0)], m, (cx, cy, z), 96)
def light3(k=1): area((-3, -2.4, 3.6), (0, 0, .4), 1.6, 260 * k, (1, .9, .74)); area((3.4, .6, 2.6), (0, 0, .4), 1.4, 150 * k, (1, .82, .6)); area((0, 3.4, 2.4), (0, 0, .5), 2, 210 * k, (1, .95, .88))
def table_top(col=(.5, .27, .11)): return box(0, 0, -.06, 12, 9, .12, wood('tt', col, (1, 9, 9)), 0)
# ---------- close-ups ----------
if 'good' in PL or 'puff' in PL or 'bad' in PL or 'cold' in PL:
    for p in ('good', 'bad', 'puff', 'cold'):
        if p not in PL: continue
        start(3); world((.5, .4, .3), .35); light3()
        if p == 'good':
            box(0, 5, 1, 14, .1, 12, mat('bk', (.75, .1, .06), .9), 0); table_top((.55, .3, .13)); ca = mat('ca', (.85, .03, .02), .35, coat=.4); wh = mat('wh', (.97, .95, .9), .4, coat=.3)
            # striped takeaway box: tapered, with a scooped front
            def wall(y0, y1, top, n=14):
                for i in range(n):
                    a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; f = lambda t: top - .2 * (1 - t * t) if y0 < 0 else top; mesh('w', [(a * .42, y0, 0), (b * .42, y0, 0), (b * .6, y1, f(b)), (a * .6, y1, f(a))], [(0, 1, 2, 3)], ca if i % 2 else wh).modifiers.new('s', 'SOLIDIFY').thickness = .015
            wall(-.26, -.38, .92); wall(.26, .38, 1.08)
            for sd in (-1, 1): mesh('w', [(sd * .42, -.26, 0), (sd * .42, .26, 0), (sd * .6, .38, 1.08), (sd * .6, -.38, .92)], [(0, 1, 2, 3)], ca)
            ms = GOLD()
            for i in range(125):
                x, y = R.uniform(-1, 1), R.uniform(-1, 1); o = fry(R.uniform(.85, 1.15), .1, R.uniform(-.02, .03), R.choice(ms), seed=i); o.rotation_euler = (0, math.radians(-90) + x * .34 + R.uniform(-.12, .12), 0); o.rotation_euler.rotate_axis('Z', R.uniform(-.25, .25)); o.location = (x * .47, .04 + y * .2, 1.08 + .15 * (1 - x * x) + R.uniform(-.1, .14) + y * .06)
            for i in range(9): o = fry(R.uniform(.8, 1), .1, .01, R.choice(ms), seed=200 + i); o.location = (R.choice((-1, 1)) * R.uniform(.55, 1.0), R.uniform(-.75, -.3), .07 + .1 * (i % 2)); o.rotation_euler = (0, 0, R.uniform(-1.2, 1.2))
            sm = mat('salt', (1, 1, 1), .2, coat=.5); [box(R.uniform(-1, 1), R.uniform(-.9, -.35), .012, .018, .018, .018, sm, 0, (R.random(), R.random(), 0)) for _ in range(120)]
        if p == 'bad':
            box(0, 5, 1, 14, .1, 12, mat('bk', (.1, .3, .32), .9), 0); table_top((.38, .3, .24)); plate_(mat('pl', (.93, .95, .97), .1, coat=1)); pile(PALE(), 90, .52, .32, .13, 1.0, .12, .2, tilt=.12)
        if p == 'cold':
            box(0, 5, 1, 14, .1, 12, mat('bk', (.1, .16, .3), .9), 0); table_top((.3, .2, .13)); plate_(mat('pw', (.42, .44, .5), .3, .9)); pile(PALE(), 70, .5, .26, .12, .85, .13, .22, tilt=.1)
        if p == 'puff':
            box(0, 5, 1, 14, .1, 12, mat('bk', (.2, .03, .08), .9), 0); table_top((.35, .16, .07)); plate_(mat('gd', (.95, .68, .2), .18, 1), r=1.05); pile(GOLD(), 110, .74, .8, .0, .6, .33, .02, .72)
        shoot(p, (0, -4.3 if p == 'good' else -3.7, 1.9), (0, 0, .72 if p == 'good' else .52), 40, 3.95 if p == 'good' else 3.6, 2.2)
for p, hot in (('pot_a', 0), ('pot_b', 1)):
    if p not in PL: continue
    start(9); world((.5, .4, .3), .3); light3(.9); cu = mat('cu', (.95, .45, .22), .2, 1, .1, 20); box(0, 0, -.3, 12, 9, .2, mat('stove', (.03, .03, .035), .25, .4, coat=.5), 0); box(0, 6, 1, 16, .1, 14, bricks('wt', (.75, .3, .16) if hot else (.35, .55, .5), (.6, .2, .1) if hot else (.3, .48, .45), (.85, .8, .7), 1.1, .5, .25), 0)
    lathe([(0, -.1), (1.15, -.1), (1.2, -.02), (1.2, .82), (1.25, .86), (1.2, .9), (1.14, .86), (1.13, 0), (0, 0)], cu, n=96); oil = mat('oil', (1, .62, .08), .03, 0, .25 if hot else .1, 5, trans=.75, coat=1); lathe([(0, .62), (1.13, .62)], oil, n=96); lathe([(0, .1), (1.13, .1)], mat('btm', (.5, .25, .06), .5), n=48)
    ms = GOLD() if hot else PALE(); bm = mat('bub', (1, .85, .45), .05, trans=.6, coat=1)
    for i in range(34): a = R.random() * TAU; r = R.random() ** .5 * .72; o = fry(R.uniform(.7, .95), .15, .015, R.choice(ms), seed=i); o.location = (r * math.cos(a), r * math.sin(a), .6 + R.random() * .12); o.rotation_euler = (R.uniform(-.3, .3), R.uniform(-.18, .18), R.random() * TAU)
    for _ in range(900 if hot else 190): a = R.random() * TAU; r = R.random() ** .5 * 1.1; ball(r * math.cos(a), r * math.sin(a), .625, R.uniform(.012, .055 if hot else .035), bm, 12)
    if hot:
        fl = mat('fl', (1, .35, .05), emit=9)
        for i in range(40): a = TAU * i / 40; b = lathe([(0, 0), (.05, .06), (.035, .16), (0, .3)], fl, (1.12 * math.cos(a), 1.12 * math.sin(a), -.24), 10)
    shoot(p, (0, -3.3, 3.1), (0, 0, .5), 42, 4.0, 2.4)
# ---------- cut-open fry: wet crust, dry crust ----------
for p, dry in (('cut_wet', 0), ('cut_dry', 1)):
    if p not in PL: continue
    start(4); world((.5, .45, .38), .5); light3(1.2); area((-1.5, -4, 1.5), (0, 0, 0), 2, 90, (1, .92, .8)); box(0, 5, 0, 20, .1, 20, mat('bk', (.05, .25, .32) if not dry else (.6, .16, .04), .9), 0)
    crust = fmat('cr', (.93, .74, .34), (.84, .6, .2), .16, .25, .8) if not dry else fmat('cr', (.95, .5, .07), (.6, .2, .02), .5, 1.6, .05)
    inn = mat('in', (1, .84, .42), .75, 0, 1.0, 14, .1, sss=.2)
    W2, H2 = .95, .95
    def slab(w, h, y0, y1, m, rr=.16, am=0):
        v = []; n = 160
        for y in (y0, y1):
            for i in range(n):
                a = TAU * i / n; c, s = math.cos(a), math.sin(a); k = .3; rr2 = 1 + am * (math.sin(a * 17) * .5 + math.sin(a * 31 + 2) * .5); v.append((w * math.copysign(abs(c) ** k, c) * rr2, y, h * math.copysign(abs(s) ** k, s) * rr2))
        return mesh('sl', v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))], m)
    slab(W2, H2, 0, 4.5, crust, am=.014 if dry else .006); slab(W2 * .84, H2 * .84, -.012, .2, inn, am=.008)
    w = mat('wd', (.25, .62, 1), .03, trans=.5, coat=1)
    for i in range(78 if not dry else 30):
        if not dry and i > 22: s_ = R.choice((0, 1, 2, 3)); t = R.uniform(-.85, .85); e = R.uniform(.84, .97); a, b = ((t, e), (t, -e), (e, t), (-e, t))[s_]
        else: a, b = R.uniform(-.68, .68), R.uniform(-.68, .68)
        d = ball(a, -.04, b, R.uniform(.03, .07), w, 16); d.scale.y *= .6
    shoot(p, (-1.9, -4.6, 1.7), (.1, .5, -.05), 38, 4.9, 2.6)
# ---------- rooms ----------
if 'home' in PL:
    start(6); world((.55, .7, .9), .5); ti = bricks('ti', (.93, .93, .9), (.88, .89, .87), (.6, .62, .62), 2.6, .5, .25, 'XZ', .3, .2); wl = mat('wl', (.95, .62, .32), .8); box(0, 4, 1.4, 10, .2, 1.5, ti, 0); box(0, 4, 3.4, 10, .2, 2.6, wl, 0); cb = mat('cb', (.1, .32, .4), .45); ct = wood('ct', (.62, .38, .18), (1, 12, 12))
    box(0, 3.5, .35, 10, .8, .75, cb); box(0, 3.45, .77, 10, .95, .07, ct, .01); [box(-3 + i * 1, 3.08, .35, .9, .04, .62, mat('dr', (.12, .38, .46), .4), .02) for i in range(7)]; [box(-3 + i * 1, 3.04, .58, .3, .04, .03, mat('hd', (.9, .7, .3), .25, 1), .01) for i in range(7)]
    # window with garden light, curtain, shelf, hob, fridge
    box(-1.05, 3.92, 2.2, 1.35, .06, 1.5, mat('sky', (.45, .75, 1), emit=1.6), 0); lm = foliage('lf', (.05, .2, .02), (.25, .45, .05)); t = put(tree(lm, None, 5000, 1)[0], -1.4, 3.88, .9, .42, 0); t.scale = (.42, .04, .42); wf = mat('wf', (.95, .95, .95), .4)
    for x in (-1.75, -1.05, -.35): box(x, 3.85, 2.2, .07, .1, 1.6, wf)
    for z in (1.42, 2.2, 2.98): box(-1.05, 3.85, z, 1.5, .1, .07, wf)
    cr = mat('cu', (.95, .78, .2), .9)
    for x0 in (-2.0, -.12): mesh('c', [(x0 - .24 + .48 * i / 40, 3.72 + .05 * math.sin(i * .9), z) for z in (1.2, 3.1) for i in range(41)], [(i, i + 1, 42 + i, 41 + i) for i in range(40)], cr, True)
    box(1.35, 3.72, 2.35, 1.9, .4, .06, ct, .01)
    for i in range(6): lathe([(0, 0), (.09, 0), (.095, .02), (.095, .2), (.07, .24), (.07, .27), (0, .27)], mat('j', R.choice([(.85, .15, .1), (.95, .7, .1), (.2, .5, .2), (.9, .9, .85), (.45, .2, .08)]), .15, coat=1), (.65 + i * .28, 3.68, 2.38), 32)
    pot_ = mat('po', (.8, .35, .2), .6); lathe([(0, 0), (.12, 0), (.16, .24), (0, .24)], pot_, (.35, 3.4, .8), 32); q = put(tree(lm, None, 1400, 1)[0], .35, 3.4, .82, .12, 1)
    box(1.6, 3.4, .84, 1.0, .6, .05, mat('hob', (.03, .03, .03), .15, coat=1)); lathe([(0, 0), (.24, 0), (.25, .28), (.26, .29), (.24, .28), (.23, .02), (0, .02)], mat('st', (.75, .77, .8), .2, 1), (1.45, 3.35, .87), 48)
    sun((math.radians(58), 0, math.radians(-40)), 1.6, (1, .9, .72)); area((-2.6, -1.5, 3.8), (0, 2, 1), 2, 260, (1, .93, .82)); area((3.2, 0, 3), (0, 2, 1), 2, 130, (1, .86, .7)); area((0, 2, 4), (0, 4, 1.5), 1.5, 60)
    shoot('home', (0, -3.3, 1.45), (0, 3, 1.3), 46, 4.4, 1.8)
    tb = [box(0, .55, .84, 5, .95, .09, ct, .015), box(0, .2, -.1, 5, .06, 1.8, cb, .01)] + [box(-2 + i * 1, .15, .4, .9, .04, .66, mat('dr2', (.12, .38, .46), .4), .02) for i in range(5)] + [box(-2 + i * 1, .11, .62, .3, .04, .03, mat('hd2', (.9, .7, .3), .25, 1), .01) for i in range(5)]
    k0 = len(S.objects); only(tb); shoot('home_fg', (0, -3.3, 1.45), (0, 3, 1.3), 46, 3.7, 5, True)
if 'palace' in PL:
    start(7); world((.3, .22, .16), .35); st = bricks('st', (.5, .42, .33), (.38, .31, .25), (.25, .21, .17), 1.5, .55, .28, 'XZ', .9); wd = wood('w', (.36, .19, .08)); wt = wood('wt', (.45, .25, .11), (1, 12, 12)); box(0, 4, 2, 12, .3, 6, st, 0); box(0, 1, -.05, 12, 9, .1, bricks('fl', (.42, .3, .2), (.33, .23, .15), (.15, .1, .07), 1.6, .5, .5, 'XY', .5), 0)
    [box(x, 1, 3.75, .22, 9, .28, wd) for x in (-2.2, -.75, .75, 2.2)]
    # hearth
    dk = mat('soot', (.02, .015, .012), .95); box(-.95, 3.8, .95, 1.7, .3, 1.5, dk, 0); [box(-.95 + s * 1.0, 3.62, .95, .32, .6, 1.95, st) for s in (-1, 1)]; box(-.95, 3.6, 1.95, 2.6, .7, .26, wd); [tube([(-1.4 + i * .3, 3.6, .1), (-1.2 + i * .25, 3.5, .22)], .07, wd) for i in range(4)]
    fm = [mat('f1', (1, .3, .03), emit=14), mat('f2', (1, .62, .1), emit=18)]
    for i in range(34): a = R.uniform(-.55, .55); h = R.uniform(.25, .75) * (1 - abs(a)); o = lathe([(0, 0), (.07, .12), (.05, .4), (0, 1)], R.choice(fm), (-.95 + a, 3.55 + R.uniform(-.1, .1), .2), 12); o.scale = (1, 1, h); o.rotation_euler = (0, R.uniform(-.2, .2), 0)
    l = bpy.data.lights.new('p', 'POINT'); l.energy = 160; l.color = (1, .45, .15); l.shadow_soft_size = .3; o = bpy.data.objects.new('p', l); o.location = (-.95, 3.0, .8); S.collection.objects.link(o)
    cu = mat('cu', (.95, .42, .2), .18, 1); lathe([(0, 0), (.3, 0), (.36, .15), (.34, .36), (.3, .4), (.28, .38)], mat('irn', (.05, .05, .055), .5, .7), (-.95, 3.45, .72), 48); tube([(-1.27, 3.45, 1.08), (-.95, 3.45, 1.45), (-.63, 3.45, 1.08)], .02, dk)
    tube([(.35, 3.45, 2.75), (1.2, 3.45, 2.75), (2.6, 3.45, 2.75)], .025, dk)
    for i in range(6): x = .5 + i * .37; r = .17 - .013 * i; o = lathe([(0, 0), (r, 0), (r * 1.05, .12), (r, .13)], cu, (x, 3.42, 2.3), 40); o.rotation_euler = (math.radians(80), 0, 0); tube([(x, 3.4, 2.32 + r), (x, 3.42, 2.76)], .016, dk)
    box(1.55, 3.5, 1.5, 2.1, .5, .08, wd); [lathe([(0, 0), (.13, 0), (.17, .14), (.11, .3), (.09, .34), (0, .34)], mat('cl', R.choice([(.6, .32, .17), (.8, .72, .55), (.35, .4, .42)]), .4, coat=.3), (.75 + i * .4, 3.48, 1.54), 40) for i in range(5)]
    box(1.55, 3.55, .5, 2.0, .7, .95, wd); po = fmat('pot', (.55, .36, .16), (.4, .24, .1), .8, .6, 0, .1); [setattr(ball(1.55 + R.uniform(-.8, .8), 3.4 + R.uniform(-.2, .2), 1.03 + R.random() * .12, .1, po, 16), 'scale', (.13, .1, .09)) for _ in range(26)]
    area((-2.8, -1.8, 3.4), (0, 2, 1), 1.6, 190, (1, .8, .55)); area((3, 0, 3), (0, 2, 1.2), 1.4, 120, (1, .75, .5)); area((0, -3, 2.5), (0, 3, 1.3), 2, 60, (1, .9, .8))
    shoot('palace', (0, -3.3, 1.45), (0, 3, 1.3), 46, 4.4, 2)
    tb = [box(0, .55, .84, 5, .95, .11, wt, .02), box(0, .2, .0, 5, .06, 1.6, wd, .01)]; only(tb); shoot('palace_fg', (0, -3.3, 1.45), (0, 3, 1.3), 46, 3.7, 5, True)
if 'hall' in PL:
    start(8); world((.35, .28, .22), .4); rd = mat('dam', (.42, .025, .05), .75, 0, .1, 60); go = mat('go', (1, .7, .22), .22, 1, .15, 30); cr = mat('cream', (.88, .82, .7), .6); box(0, 4, 2.6, 12, .2, 7, rd, 0); box(0, 3.92, .5, 12, .15, 1.0, cr); box(0, 3.85, 1.03, 12, .12, .09, go); mb = bricks('mb', (.85, .8, .72), (.16, .12, .12), (.5, .45, .4), .9, .5, .5, 'XY', .02, .06); mb2 = box(0, 1, -.05, 12, 9, .1, mb, 0); box(0, 1, .012, 1.7, 9, .02, mat('cp', (.6, .03, .05), .95, 0, .4, 90), 0); [box(s * .82, 1, .018, .07, 9, .02, go, 0) for s in (-1, 1)]
    for x in (-1.65, 1.65): lathe([(.3, 0), (.3, .12), (.22, .2), (.2, .3), (.18, 3.1), (.24, 3.2), (.3, 3.3), (.3, 3.5)], cr, (x, 3.6, 0), 48); [lathe([(.31, 0), (.33, .03), (.31, .06)], go, (x, 3.6, z), 48) for z in (.1, 3.25)]
    box(0, 3.85, 1.55, 1.75, .1, 3.0, go); [box(s * .41, 3.8, 1.5, .78, .08, 2.8, mat('dw', (.9, .86, .76), .4)) for s in (-1, 1)]; [box(s * .41, 3.74, z, .55, .04, h, go, .02) for s in (-1, 1) for z, h in ((.75, .9), (2.05, 1.3))]; [box(s * .41, 3.72, z, .47, .04, h, mat('dw2', (.92, .88, .8), .4), .02) for s in (-1, 1) for z, h in ((.75, .82), (2.05, 1.22))]; [ball(s * .08, 3.7, 1.4, .05, go, 16) for s in (-1, 1)]
    for x in (-2.55, 2.55): box(x, 3.88, 2.35, .95, .08, 1.35, go); box(x, 3.83, 2.35, .78, .06, 1.18, wood('pt', (.2, .25, .2)))
    cd = mat('cd', (.95, .9, .8), .5); fl = mat('fl', (1, .75, .35), emit=30); tube([(0, 2, 5), (0, 2, 4), (0, 2, 3.3)], .02, go); lathe([(0, 0), (.12, .05), (.08, .3), (.04, .5)], go, (0, 2, 3.05), 32)
    for i in range(10): a = TAU * i / 10; x, y = .75 * math.cos(a), 2 + .55 * math.sin(a); tube([(0, 2, 3.2), (x * .6, 2 + (y - 2) * .6, 2.95), (x, y, 3.12)], .016, go); lathe([(.02, 0), (.05, .02), (.02, .04)], go, (x, y, 3.12), 16); box(x, y, 3.2, .03, .03, .15, cd, 0); b = ball(x, y, 3.31, .022, fl, 10); b.scale.z *= 1.9
    area((-2.6, -1.6, 3.8), (0, 2, 1), 1.8, 230, (1, .86, .62)); area((3, -.5, 3.4), (0, 2, 1.2), 1.6, 160, (1, .82, .6)); area((0, 1.6, 3.6), (0, 3, .5), 1, 80, (1, .8, .5))
    shoot('hall', (0, -3.6, 1.25), (0, 3, 1.5), 50, 4.8, 2.4)
    cl = mat('cloth', (.94, .92, .88), .85, 0, .15, 30); tb = [box(0, .55, .82, 5, 1.0, .1, cl, .03), box(0, .06, -.1, 5, .04, 1.8, cl, .02), box(0, .03, .74, 5, .04, .05, go, .01)]; only(tb); shoot('hall_fg', (0, -3.6, 1.25), (0, 3, 1.5), 50, 3.9, 5, True)
