# 3D sets for the video, rendered with Blender's Cycles (pip install bpy==5.2.6).
#   python sets.py <out dir> <scale 0..1> <samples> <plate> [plate ...]
import bpy, math, random, sys, time, numpy as np
from mathutils import Vector
OUT, SC, SPP, PL = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
R = random.Random(5)
def reset():
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
    S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SPP; c.use_denoising = True; c.max_bounces = 6; c.transparent_max_bounces = 6; c.use_adaptive_sampling = True
    S.render.use_persistent_data = True; S.view_settings.view_transform = 'AgX'
    try: S.view_settings.look = 'AgX - Punchy'
    except Exception: pass
    S.view_settings.exposure = .35
def mat(name, col, rough=.7, metal=0, bump=0, bscale=20, var=0, sss=0, trans=0, coat=0, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.25, .08, .04); b.inputs['Subsurface Scale'].default_value = .3
    if trans: b.inputs['Transmission Weight'].default_value = trans
    if coat: b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if bump or var:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bscale; t.inputs['Detail'].default_value = 8; tc = n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'], t.inputs['Vector'])
        if bump: bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .03; l.new(t.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
        if var:
            r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
            r.color_ramp.elements[0].color = (*[x * (1 - var) for x in col], 1); r.color_ramp.elements[1].color = (*[min(1, x * (1 + var)) for x in col], 1); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
    return m
def wood(name, col, sc=(1, 1, 12)):
    m = mat(name, col, .55); n = m.node_tree.nodes; l = m.node_tree.links; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED')
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc; t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 5; t.inputs['Detail'].default_value = 9; t.inputs['Distortion'].default_value = 1.2
    l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], t.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .68
    r.color_ramp.elements[0].color = (*[x * .35 for x in col], 1); r.color_ramp.elements[1].color = (*[x * 1.25 for x in col], 1); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .4; bp.inputs['Distance'].default_value = .02; l.new(t.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal']); return m
def bricks(name, c1, c2, mortar, scale, w=.5, h=.25, axis='XZ', bump=.6, rough=.8):
    m = mat(name, c1, rough); n = m.node_tree.nodes; l = m.node_tree.links; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); cb = n.new('ShaderNodeCombineXYZ')
    l.new(tc.outputs['Object'], sp.inputs[0]); ad = n.new('ShaderNodeMath'); l.new(sp.outputs['X'], ad.inputs[0]); l.new(sp.outputs['Y'], ad.inputs[1]); l.new(ad.outputs[0] if axis == 'XZ' else sp.outputs[axis[0]], cb.inputs[0]); l.new(sp.outputs[axis[1]], cb.inputs[1]); t = n.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value = scale; t.inputs['Brick Width'].default_value = w; t.inputs['Row Height'].default_value = h; t.inputs['Mortar Size'].default_value = .018; t.inputs['Mortar Smooth'].default_value = .4
    t.inputs['Color1'].default_value = (*c1, 1); t.inputs['Color2'].default_value = (*c2, 1); t.inputs['Mortar'].default_value = (*mortar, 1); l.new(cb.outputs[0], t.inputs['Vector']); l.new(t.outputs['Color'], b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .03; l.new(t.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal']); return m
def mesh(name, v, f, m=None, smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return o
def box(x, y, z, sx, sy, sz, m, bev=.02, rot=(0, 0, 0)):
    a, b, c = sx / 2, sy / 2, sz / 2; o = mesh('box', [(i, j, k) for i in (-a, a) for j in (-b, b) for k in (-c, c)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m); o.location = (x, y, z); o.rotation_euler = rot
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 3
    return o
def lathe(prof, m, loc=(0, 0, 0), n=64):
    v = [(r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), z) for r, z in prof for i in range(n)]; f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    o = mesh('lathe', v, f, m, True); o.location = loc; return o
def ball(x, y, z, r, m, seg=24):
    if ('b', seg) not in CA:
        n = seg; v = [(math.sin(math.pi * j / n) * math.cos(TAU * i / n), math.sin(math.pi * j / n) * math.sin(TAU * i / n), math.cos(math.pi * j / n)) for j in range(n + 1) for i in range(n)]
        CA[('b', seg)] = (v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(n) for i in range(n)])
    k = ('b', seg, m.name)
    if k not in CA: o = mesh('ball', *CA[('b', seg)], m, True); CA[k] = o.data
    else: o = bpy.data.objects.new('ball', CA[k]); S.collection.objects.link(o)
    o.location = (x, y, z); o.scale = (r, r, r); return o
CA = {}; TAU = math.tau
def tube(pts, r, m):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new('t', c); c.materials.append(m); S.collection.objects.link(o); return o
def sun(rot, e, col=(1, .93, .8), ang=.01):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = e; l.color = col; l.angle = ang; o = bpy.data.objects.new('sun', l); o.rotation_euler = rot; S.collection.objects.link(o)
def area(loc, look, size, e, col=(1, 1, 1)):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = size; l.color = col; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o)
def world(col=None, e=1, sky=False):
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = next(x for x in n if x.type == 'BACKGROUND'); bg.inputs[1].default_value = e
    if not sky: bg.inputs[0].default_value = (*col, 1); return
    tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sp.inputs[0]); g = n.new('ShaderNodeValToRGB'); g.color_ramp.elements[0].color = (.45, .72, .95, 1); g.color_ramp.elements[1].color = (.05, .22, .68, 1); g.color_ramp.elements[1].position = .55; l.new(sp.outputs[2], g.inputs[0])
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.6); l.new(tc.outputs['Generated'], mp.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 2.6; t.inputs['Detail'].default_value = 7; t.inputs['Roughness'].default_value = .48; l.new(mp.outputs[0], t.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .53; r.color_ramp.elements[1].position = .62; l.new(t.outputs[0], r.inputs[0]); mx = n.new('ShaderNodeMixRGB'); mx.inputs[2].default_value = (1.15, 1.13, 1.1, 1); l.new(r.outputs[0], mx.inputs[0]); l.new(g.outputs[0], mx.inputs[1]); l.new(mx.outputs[0], bg.inputs[0])
def shoot(name, loc, look, fov, dof=None, fstop=2, alpha=False, w=1188, h=2112, sc=None):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.sensor_fit = 'VERTICAL'; c.angle = math.radians(fov); c.clip_end = 500
    if dof: c.dof.use_dof = True; c.dof.focus_distance = dof; c.dof.aperture_fstop = fstop
    S.camera = o; r = S.render; r.resolution_x = int(w * (sc or 1) * SC); r.resolution_y = int(h * (sc or 1) * SC); r.film_transparent = alpha
    if alpha: r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; ext = '.png'
    else: r.image_settings.color_mode = 'RGB'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 94; ext = '.jpg'
    r.filepath = f'{OUT}/{name}{ext}'; t = time.time(); bpy.ops.render.render(write_still=True); print(f'PLATE {name} {time.time() - t:.0f}s', flush=True)

# ---------- plants ----------
def foliage(name, a, b):
    m = mat(name, a, .55); n = m.node_tree.nodes; l = m.node_tree.links; p = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); g = n.new('ShaderNodeNewGeometry'); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*a, 1); r.color_ramp.elements[1].color = (*b, 1); l.new(g.outputs['Random Per Island'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    tr = n.new('ShaderNodeBsdfTranslucent'); l.new(r.outputs[0], tr.inputs[0]); mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .4; l.new(p.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], next(x for x in n if x.type == 'OUTPUT_MATERIAL').inputs[0]); return m
def tufts(m, n=6, blades=46, hgt=.17):
    out = []
    for _ in range(n):
        v, f = [], []
        for _ in range(blades):
            a, d = R.random() * TAU, R.random() ** .5 * .14; x, y = d * math.cos(a), d * math.sin(a); h = hgt * (.5 + R.random() * .7); b = R.random() * TAU; bd = h * (.2 + R.random() * .6); w = .0042 + R.random() * .003; px, py = -math.sin(b) * w, math.cos(b) * w; i = len(v)
            for k in range(4): u = k / 3; q = bd * u * u; t = 1 - u * .95; v += [(x + math.cos(b) * q + px * t, y + math.sin(b) * q + py * t, h * u), (x + math.cos(b) * q - px * t, y + math.sin(b) * q - py * t, h * u)]
            f += [(i + 2 * k, i + 2 * k + 1, i + 2 * k + 3, i + 2 * k + 2) for k in range(3)]
        me = bpy.data.meshes.new('tuft'); me.from_pydata(v, [], f); me.materials.append(m); me.shade_smooth(); out.append(me)
    return out
def put(me, x, y, z, s, rz): o = bpy.data.objects.new('i', me); o.location = (x, y, z); o.scale = (s, s, s); o.rotation_euler = (0, 0, rz); S.collection.objects.link(o); return o
def tree(m, bark, leaves=9000, n=3):
    out = []
    for _ in range(n):
        v, f = [], []; bl = [(0, 0, 2.6, 1.25)] + [(R.uniform(-1.1, 1.1), R.uniform(-1.1, 1.1), R.uniform(1.8, 3.6), R.uniform(.6, 1)) for _ in range(8)]
        for _ in range(leaves):
            cx, cy, cz, r = R.choice(bl); d = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); p = Vector((cx, cy, cz)) + d * r * (.8 + R.random() * .25); u = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).cross(d).normalized(); w = (d + Vector((R.gauss(0, .5), R.gauss(0, .5), R.gauss(0, .5)))).cross(u).normalized(); s = .05 + R.random() * .05; i = len(v)
            v += [tuple(p - u * s), tuple(p + w * s * .6), tuple(p + u * s), tuple(p - w * s * .6)]; f.append((i, i + 1, i + 2, i + 3))
        me = bpy.data.meshes.new('tree'); me.from_pydata(v, [], f); me.materials.append(m); out.append(me)
    return out
def hill(x, y):
    d = max(0, y - 9); return .045 * math.sin(x * 1.3) * math.sin(y * 1.1) + (d ** 1.25) * .16 * (1 + .35 * math.sin(x * .22 + 1) + .15 * math.sin(x * .6))
def tee(x, y, z, s, m, seed):
    pts = [(-.2, 0), (-.42, -.14), (-.33, -.32), (-.21, -.25), (-.21, -.72), (.21, -.72), (.21, -.25), (.33, -.32), (.42, -.14), (.2, 0), (.08, -.05), (-.08, -.05)]
    o = mesh('tee', [(a * s, 0, b * s) for a, b in pts], [tuple(range(12))], m); o.location = (x, y, z)
    for t, kw in (('SOLIDIFY', dict(thickness=.012)), ('REMESH', dict(mode='VOXEL', voxel_size=.012)), ('SMOOTH', dict(factor=.5, iterations=4))):
        q = o.modifiers.new(t, t); [setattr(q, k, w) for k, w in kw.items()]
    tx = bpy.data.textures.new(f'c{seed}', 'CLOUDS'); tx.noise_scale = .22; q = o.modifiers.new('d', 'DISPLACE'); q.texture = tx; q.direction = 'Y'; q.strength = .12; q.texture_coords = 'GLOBAL'; q.mid_level = .5
def basin(foam=True, y=0, parent=None):
    metal = mat('zinc', (.52, .58, .64), .32, .95, .25, 9, .25); o = []
    P = [(.0, .02), (.62, .02), (.66, .05), (.8, .5), (.83, .52), (.845, .56), (.83, .59), (.8, .57), (.785, .52), (.65, .08), (0, .06)]; o.append(lathe(P, metal, (0, y, 0), 96)); o.append(lathe([(r * 1.01 + .006, z) for r, z in [(.715, .24), (.735, .26), (.735, .28), (.728, .3)]], metal, (0, y, 0), 96))
    wt = mat('water', (.55, .8, .9), .04, 0, .15, 5, trans=.6); o.append(lathe([(0, .5), (.785, .5)], wt, (0, y, 0)))
    if foam:
        fm = mat('foam', (.95, .97, 1), .15, 0, sss=.3, coat=.6)
        for _ in range(900): a, d = R.random() * TAU, R.random() ** .5 * .71; r = R.uniform(.012, .06) * (1.1 - d * .3); o.append(ball(d * math.cos(a), y + d * math.sin(a), .5 + R.random() * .1 * (1.2 - d), r, fm, 12))
    return o
def yard(grass=True):
    reset(); CA.clear(); R.seed(5); world(sky=True, e=.9); sun((math.radians(52), math.radians(8), math.radians(-48)), 5.2)
    N = 90; xs = np.linspace(-26, 26, N); ys = np.linspace(-6, 46, N); v = [(x, y, hill(x, y)) for y in ys for x in xs]; f = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)]
    mesh('ground', v, f, mat('soil', (.07, .15, .025), .9, 0, .5, 3, .5), True)
    gm = foliage('grass', (.09, .24, .02), (.32, .52, .06)); T = tufts(gm); path = lambda x, y: abs(x - .9 - .5 * math.sin(y * .5)) < .42 and y > 1.4
    if grass:
        for i in range(15000):
            y = -5 + R.random() ** 1.7 * 22; x = R.uniform(-1, 1) * (2.6 + (y + 5) * .5)
            if not path(x, y) and not (x < -1.0 and 4.1 < y < 8): put(R.choice(T), x, y, hill(x, y) - .01, .7 + R.random() * .7 + max(0, y - 5) * .06, R.random() * TAU)
        fl = [mat('f1', (1, .75, .1), .5), mat('f2', (.95, .95, .95), .5), mat('f3', (.9, .25, .4), .5)]
        for i in range(260):
            y = R.uniform(-3, 9); x = R.uniform(-4, 4.5)
            if not path(x, y): m = R.choice(fl); [ball(x + .022 * math.cos(a), y + .022 * math.sin(a), hill(x, y) + .17, .016, m, 8) for a in (0, 1.26, 2.5, 3.77, 5)]
    st = [mat(f's{i}', c, .85, 0, .6, 6, .3) for i, c in enumerate([(.36, .34, .3), (.42, .38, .33), (.3, .3, .29)])]
    for i in range(24): y = 1.5 + i * .42; x = .9 + .5 * math.sin(y * .5) + R.uniform(-.13, .13); o = ball(x, y, hill(x, y) - .02, 1, R.choice(st), 16); o.scale = (.24 + R.random() * .12, .16 + R.random() * .05, .06)
    # cottage
    wl = bricks('stone', (.55, .5, .42), (.4, .37, .32), (.62, .58, .5), 2.4, .5, .26); box(-3.1, 6.2, 1.25, 4.2, 3.2, 2.7, wl, .03); wd = wood('beam', (.34, .17, .07)); wv = wood('plank', (.45, .24, .1), (12, 12, 1))
    rf = bricks('tiles', (.62, .16, .07), (.5, .1, .05), (.2, .05, .03), 4, .3, .26, 'XY', 1)
    for sg in (-1, 1): box(-3.1, 6.2 + sg * 1.05, 3.12, 4.9, 2.55, .14, rf, .02, (sg * -.66, 0, 0))
    for z in (.06, 2.55): box(-3.1, 4.57, z, 4.3, .12, .14, wd)
    box(-1.75, 4.56, 1.0, .85, .1, 1.95, wv); [box(-1.75 + s * .48, 4.54, 1.02, .1, .14, 2.05, wd) for s in (-1, 1)]; box(-1.75, 4.54, 2.05, 1.08, .14, .12, wd); ball(-1.45, 4.48, 1.0, .035, mat('brass', (.9, .6, .15), .25, 1))
    gl = mat('glow', (1, .72, .3), .2, emit=1.1); box(-3.2, 4.57, 1.5, .95, .06, .95, gl, 0)
    for s in (-1, 0, 1): box(-3.2 + s * .48, 4.52, 1.5, .07, .1, 1.05, wd)
    for s in (-1, 0, 1): box(-3.2, 4.52, 1.5 + s * .48, 1.05, .1, .07, wd)
    box(-3.2, 4.42, .9, 1.1, .3, .2, wd); [ball(-3.7 + i * .1, 4.38 + R.uniform(-.05, .05), 1.03 + R.random() * .08, .055, R.choice([mat('g1', (.9, .2, .3), .5), mat('g2', (1, .7, .2), .5), mat('g3', (.95, .5, .7), .5)]), 10) for i in range(11)]
    # trees, bushes, fence
    lm = foliage('leaf', (.05, .16, .015), (.2, .38, .04)); lm2 = foliage('leaf2', (.12, .22, .02), (.42, .48, .06)); bk = wood('bark', (.2, .12, .07)); TR = tree(lm, bk) + tree(lm2, bk, 9000, 2)
    for x, y, s in [(4.6, 8.5, 1.15), (-6.3, 9.5, 1.5), (2.6, 13, 1.3), (6.8, 12, 1.5), (-1, 14, 1.2)]: put(R.choice(TR), x, y, hill(x, y), s, R.random() * 6); tube([(x, y, hill(x, y) - .2), (x + .08, y, hill(x, y) + 1.2 * s), (x, y, hill(x, y) + 2.6 * s)], .13 * s, bk)
    for i in range(70): y = 15 + R.random() * 28; x = R.uniform(-1, 1) * (5 + y * .5); put(R.choice(TR), x, y, hill(x, y) - .4, R.uniform(1, 1.7), R.random() * 6)
    for x, y, s in [(3.4, 6.2, .34), (4.2, 5.8, .42), (-.7, 5.0, .26), (-5, 4.6, .4), (3, 9.4, .4)]: put(R.choice(TR), x, y, -.45 * s / .4, s, R.random() * 6)
    fw = wood('fence', (.5, .33, .17))
    for i in range(9): x = 1.9 + i * .55; box(x, 7.4, hill(x, 7.4) + .42, .1, .07, .95 + R.random() * .1, fw, .015, (0, R.uniform(-.05, .05), 0))
    for z in (.3, .68): box(4.1, 7.36, z, 4.9, .05, .1, fw, .01)
    # clothesline
    ps = wood('post', (.42, .25, .12)); LY = 2.6
    for x in (-1.55, 2.0): tube([(x, LY, -.2), (x, LY, 1.2), (x, LY, 2.32)], .055, ps); box(x, LY, 2.22, .5, .07, .07, ps)
    ln = mat('rope', (.75, .68, .5), .9); tube([(-1.55, LY, 2.24), (-.5, LY, 2.1), (.9, LY, 2.1), (2.0, LY, 2.24)], .012, ln)
    pg = mat('peg', (.85, .6, .3), .6)
    for x, c, s, sd in [(-1.0, (.95, .55, .05), .78, 1), (1.42, (.75, .06, .06), .78, 3)] : tee(x, LY, 2.13, s, mat(f'c{sd}', c, .85, 0, .3, 120), sd); [box(x + d, LY, 2.14, .025, .05, .11, pg, .004) for d in (-.13, .13)]

def vis(objs, cam): [setattr(o, 'visible_camera', cam) for o in objs]
if any(p in PL for p in ('wash', 'line', 'yard', 'low', 'fg')):
    yard()
    if 'yard' in PL: shoot('yard', (.35, -3.6, 1.05), (.25, 3, 1.12), 50, 3.6, 2.2)
    if 'line' in PL: shoot('line', (.25, .55, 1.65), (.25, 3, 2.0), 52, 2.05, 2)
    if 'low' in PL: shoot('low', (1.7, -2.6, .32), (.7, 3, 1.35), 58, 3, 2)
    if 'wash' in PL:
        shoot('wash', (0, -3.15, 1.38), (.1, 3, 1.02), 46, 3.6, 1.6)
        b = basin(); [setattr(o, 'visible_camera', False) for o in S.objects if o not in b]; shoot('wash_fg', (0, -3.15, 1.38), (.1, 3, 1.02), 46, 2.6, 4, True)
if any(p in PL for p in ('finger', 'finger1', 'tire', 'tire1')):
    def finger(wr, sk, n=520, m=420, lo=-3.2):
        # pad towards -Y, tip up (+Z); radius ~ .5
        a = np.linspace(0, TAU, n, endpoint=False); z = np.linspace(lo, 1, m); zz = z.copy(); r = np.where(z < .35, .5, .5 * np.sqrt(np.clip(1 - ((z - .35) / .65) ** 2, 0, 1))); r = r * (1 - .1 * sk) * (1 + .05 * np.exp(-((z - .1) / .5) ** 2)) * (1 - .06 * np.exp(-((z + 1.15) / .06) ** 2) - .045 * np.exp(-((z + 1.3) / .05) ** 2))
        A, Z = np.meshgrid(a, z); Rr = np.repeat(r[:, None], n, 1); X = np.cos(A); Y = np.sin(A); px = X * Rr
        mask = np.clip(-Y * 1.6, 0, 1) * np.clip((Z + 1.0) / .5, 0, 1) * np.clip((1.02 - Z) / .12, 0, 1)
        q = px * 5.6 + .5 * np.sin(Z * 3.1 + 1) + .25 * np.sin(Z * 7.3 + px * 5) + .12 * np.sin(Z * 15); s = np.abs(np.sin(q * math.pi)); fold = (1 - s) ** 2.2 - .35
        q2 = px * 11 + .6 * np.sin(Z * 5) + 2; fold2 = (1 - np.abs(np.sin(q2 * math.pi))) ** 3 - .2
        ridge = np.sin(np.sqrt((px * 1.25) ** 2 + ((Z - .12) * .85) ** 2) * 150)
        D = -mask * wr * (.075 * fold + .02 * fold2) + mask * .0016 * ridge * (1 - .4 * wr); D += .012 * wr * np.sin(A * 9 + Z * 4) * np.clip(1 - mask, 0, 1) * np.clip((Z + 1.3), 0, 1)
        Rr = Rr + D * np.clip(Rr / .12, 0, 1); v = np.stack([X * Rr, Y * Rr * .92, Z], -1).reshape(-1, 3); f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
        return v.tolist(), f
    def skin():
        m = mat('skin', (.86, .5, .34), .42, 0, .12, 30, .08, sss=.35, coat=.25); return m
    def drops(k=26):
        w = mat('drop', (.9, .97, 1), .02, trans=1); o = []
        for _ in range(k): a = R.uniform(-2.6, -.5); z = R.uniform(-1.7, .55); s = R.uniform(.014, .036); b = ball(.5 * math.cos(a), .47 * math.sin(a), z, s, w, 16); b.visible_shadow = False; o.append(b)
        return o
if 'finger' in PL or 'finger1' in PL:
    NF = 30; ks = range(NF) if 'finger' in PL else [0, NF - 1]
    for k in ks:
        reset(); CA.clear(); R.seed(3); u = k / (NF - 1); wr = max(0, (u - .25) / .75); wr = wr * wr * (3 - 2 * wr); sk = min(1, u / .35); world((.16, .5, .5), .55); m = skin(); v, f = finger(wr, sk); d = v
        o = mesh('f', v, f, m, True)
        v2, f2 = finger(wr, sk, 200, 160)
        for x, y, z, s in ((-.98, .4, -.3, .96), (.99, .35, -.15, .95), (2.0, 1.5, -.75, .82)): q = mesh('f2', v2, f2, m, True); q.location = (x, y, z); q.scale = (s, s, s)
        drops(); area((-2.6, -3, 2.6), (0, 0, -.2), 1.4, 210, (1, .92, .8)); area((3.2, -1.2, .4), (0, 0, -.4), 1.6, 70, (.6, .85, 1)); area((0, 3.2, 2.4), (0, 0, 0), 2.5, 220, (.7, 1, 1))
        shoot(f'finger_{k:02d}', (0, -4.6, -.35), (0, 0, -.38), 34, 4.15, 1.4, sc=.62)
if 'vessel' in PL or 'vessel1' in PL:
    NF = 28; ks = range(NF) if 'vessel' in PL else [0, NF - 1]
    for k in ks:
        reset(); CA.clear(); R.seed(8); u = k / (NF - 1); sq = max(0, min(1, (u - .35) / .5)); sq = sq * sq * (3 - 2 * sq); world((.25, .02, .02), .3)
        n, M = 160, 260; v = []
        for j in range(M):
            y = -2 + 16 * j / (M - 1); cx, cz = .35 * math.sin(y * .32), .3 * math.sin(y * .25 + 1) - .25
            for i in range(n): a = TAU * i / n; r = 1.25 * (1 - .56 * sq * min(1, max(0, (y + .5) / 3))) + .05 * math.sin(y * 5.2) * (1 + sq) + .03 * math.sin(a * 7 + y * 2) + .05 * sq * math.sin(a * 9); v.append((cx + r * math.cos(a), y, cz + r * math.sin(a)))
        mesh('v', v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(M - 1) for i in range(n)], mat('wall', (.75, .1, .09), .28, 0, .5, 5, .3, sss=.3, coat=.7), True)
        P = [(0, .12), (.25, .14), (.55, .24), (.8, .27), (.96, .16), (1, 0), (.96, -.16), (.8, -.27), (.55, -.24), (.25, -.14), (0, -.12)]; rb = mat('rbc', (.85, .035, .03), .25, 0, sss=.25, coat=.6)
        for i in range(70):
            y = (R.random() * 13 + u * 3.2 * (1 - .6 * sq)) % 13 - .3; a = R.random() * TAU; d = R.random() ** .5 * .82 * (1 - .56 * sq * min(1, max(0, (y + .5) / 3))); o = lathe(P, rb, (.35 * math.sin(y * .32) + d * math.cos(a), y, .3 * math.sin(y * .25 + 1) - .25 + d * math.sin(a)), 28); s = R.uniform(.13, .2); o.scale = (s, s, s); o.rotation_euler = (R.random() * 6 + u * 1.5, R.random() * 6 + u, 0)
            if y < 1.1: o.hide_render = True
        for y, e in ((-.6, 45), (4, 60), (9, 160)): l = bpy.data.lights.new('p', 'POINT'); l.energy = e; l.color = (1, .75, .6); l.shadow_soft_size = .3; o = bpy.data.objects.new('p', l); o.location = (.35 * math.sin(y * .32), y, .3 * math.sin(y * .25 + 1) + .1); S.collection.objects.link(o)
        shoot(f'vessel_{k:02d}', (0, -1.1, 0), (.3, 4, -.05), 62, 3, 2.8, sc=.55)
if 'tire' in PL or 'tire1' in PL:
    if 'tire' not in PL: PL.append('tire')
if 'tire' in PL:
    NF = 6
    for k in (range(NF) if 'tire1' not in PL else [0]):
        reset(); CA.clear(); R.seed(4); world((.45, .66, .95), 1.0); sun((math.radians(48), 0, math.radians(-40)), 5); NT = 40; rot = TAU / NT * k / NF
        as_ = mat('asphalt', (.05, .055, .065), .3, 0, .7, 60, .4, coat=.5); mesh('g', [(-30, -10, 0), (30, -10, 0), (30, 60, 0), (-30, 60, 0)], [(0, 1, 2, 3)], as_)
        rub = mat('rubber', (.022, .022, .025), .5, 0, .3, 40); pv = bpy.data.objects.new('pv', None); S.collection.objects.link(pv)
        core = lathe([(.55, -.4), (.86, -.42), (.93, -.36), (.945, 0), (.93, .36), (.86, .42), (.55, .4)], rub, n=128); hub = lathe([(0, -.2), (.3, -.24), (.5, -.36), (.56, -.4)], mat('rim', (.75, .78, .82), .25, 1), n=64); parts = [core, hub]
        for i in range(NT):
            a = TAU * i / NT
            for x, sh, wd in ((-.33, -.35, .17), (-.12, .3, .16), (.12, -.3, .16), (.33, .35, .17)):
                b = box(0, 0, 0, .105, .1, wd, rub, .012); aa = a + sh * .22; b.location = (.965 * math.cos(aa), .965 * math.sin(aa), x); b.rotation_euler = (0, 0, aa); b.rotation_euler.rotate_axis('X', sh); parts.append(b)
        for p in parts: p.parent = pv
        pv.rotation_euler = (0, math.radians(90), 0); pv.rotation_mode = 'XYZ'; pv.location = (.56, 0, .99); pv.scale = (.78, .78, .78); pv.location.z = .79
        for p in parts: p.matrix_parent_inverse.identity()
        q = bpy.data.objects.new('pp', None); S.collection.objects.link(q)
        for p in parts: p.location = Vector((p.location.x * math.cos(rot) - p.location.y * math.sin(rot), p.location.x * math.sin(rot) + p.location.y * math.cos(rot), p.location.z)); p.rotation_euler.z += rot
        pd = mat('puddle', (.1, .16, .2), .01, 0, .08, 3, coat=1)
        c = lathe([(0, .006), (1.1, .006), (1.16, .001)], pd, (0, -.12, 0), 64); c.scale = (.95, .5, 1)
        gm = foliage('grass', (.09, .24, .02), (.32, .52, .06)); T = tufts(gm, 4, 40, .3)
        for _ in range(2200): y = R.uniform(7, 20); sd = R.choice((-1, 1)); put(R.choice(T), sd * R.uniform(1.6, 6), y, 0, 1.4, R.random() * 6)
        TR = tree(foliage('leaf', (.05, .16, .015), (.2, .38, .04)), None, 6000, 2); [put(R.choice(TR), R.uniform(-9, 9), R.uniform(13, 34), -.6, R.uniform(1, 1.8), R.random() * 6) for _ in range(34)]
        shoot(f'tire_{k}', (0, -4.4, 1.05), (0, 0, .88), 38, 4.0, 1.8, sc=.8)
if 'clinic' in PL:
    reset(); CA.clear(); R.seed(2); world((.5, .6, .75), .25); tl = bricks('tile', (.78, .88, .82), (.72, .84, .78), (.55, .62, .58), 3.2, .5, .5, 'XZ', .3, .25); gr = bricks('dado', (.2, .42, .36), (.17, .38, .33), (.1, .2, .17), 3.2, .5, .5, 'XZ', .3, .25)
    box(0, 4, 2.4, 9, .2, 3.6, tl, 0); box(0, 3.95, .55, 9, .2, 1.1, gr, 0); wd = wood('w', (.4, .2, .09)); box(0, 3.82, 1.14, 9, .08, .1, wd)
    fl = bricks('floor', (.55, .5, .42), (.12, .11, .1), (.1, .1, .1), 2, .5, .5, 'XY', .1, .18); box(0, 1, -.05, 9, 9, .1, fl, 0); box(0, 1, 3.6, 9, 9, .1, mat('ceil', (.8, .78, .7)), 0); wl = mat('pl', (.75, .8, .74), .8); box(3.1, 1, 1.8, .2, 9, 3.8, wl, 0)
    for z in (0,): [box(-2.6, y, 1.8, .15, .25 if i % 2 else .1, 3.6, wl, 0) for i, y in enumerate((-2, .4, 1.5, 2.6, 3.7))]; box(-2.6, 1, .5, .15, 9, 1, wl, 0); box(-2.6, 1, 3.3, .15, 9, .7, wl, 0)
    [box(-2.58, y, 1.9, .06, .05, 2.2, wd, 0) for y in np.arange(-2, 4, .55)]; [box(-2.58, 1, z, .06, 7, .05, wd, 0) for z in (1.0, 1.55, 2.1, 2.65)]
    sun((math.radians(62), 0, math.radians(-68)), 9, (1, .85, .6), .02); area((0, -3, 3.2), (0, 2, 1), 3, 120, (1, .95, .85)); area((0, .8, 3.4), (0, 1, 0), 1.2, 60, (1, .85, .6))
    # cabinet, bottles, chart, lamp, bed
    box(1.75, 3.55, 1.0, 1.5, .55, 2.0, wd); [box(1.75, 3.3, z, 1.36, .12, .04, wood('s', (.6, .36, .18)), .005) for z in (.5, .95, 1.4, 1.85)]; box(1.75, 3.28, 1.2, 1.36, .02, 1.5, mat('dark', (.12, .06, .03)), 0)
    gc = [(.5, .2, .05), (.1, .4, .25), (.75, .8, .85), (.1, .2, .5)]
    for z in (.52, .97, 1.42): [lathe([(0, 0), (.05, 0), (.052, .16), (.02, .2), (.02, .25), (.03, .26), (0, .27)], mat('btl', R.choice(gc), .06, coat=1), (1.2 + i * .155, 3.18, z), 24) for i in range(8)]
    box(-.75, 3.86, 2.15, .75, .03, 1.0, mat('paper', (.92, .88, .76), .8)); box(-.75, 3.87, 2.15, .83, .03, 1.08, wd)
    tube([(.6, 2, 3.6), (.6, 2, 3.0), (.6, 2, 2.72)], .015, mat('cord', (.05, .05, .05))); lathe([(.03, .22), (.1, .2), (.3, .04), (.32, 0)], mat('shade', (.1, .35, .28), .25, .3), (.6, 2, 2.55)); ball(.6, 2, 2.6, .07, mat('bulb', (1, .8, .5), emit=14))
    shoot('clinic', (.1, -3.4, 1.2), (.05, 3, 1.28), 50, 4.6, 2.4)
if 'lab' in PL:
    reset(); CA.clear(); R.seed(6); world((.55, .7, .9), .5); wl = mat('wall', (.35, .58, .72), .7, 0, .1, 40); box(0, 4, 2, 10, .2, 5, wl, 0); wd = wood('w', (.55, .32, .15), (1, 12, 12)); sh = wood('s', (.62, .4, .2), (1, 12, 12))
    area((-3.4, -1, 4), (0, 2, 1), 2, 330, (1, .93, .82)); area((3.5, 0, 3), (0, 2, 1), 2, 120, (.7, .85, 1)); area((0, 3, 4.4), (0, 4, 1.5), 2, 90)
    for z in (2.2, 2.85): box(0, 3.7, z, 5, .45, .06, sh, .01)
    gl = lambda c: mat('gl', c, .03, trans=.75, coat=1)
    for z in (2.23, 2.88):
        for i in range(11): c = R.choice([(.2, .8, .4), (.95, .4, .1), (.3, .5, 1), (.9, .2, .5), (1, .85, .2)]); x = -2.1 + i * .42; P = R.choice([[(0, 0), (.11, 0), (.12, .03), (.04, .2), (.04, .32), (.05, .33)], [(0, 0), (.06, 0), (.06, .3), (.068, .31)], [(0, 0), (.09, .02), (.13, .11), (.09, .2), (.035, .24), (.035, .34)]]); lathe(P, gl(c), (x, 3.66, z), 32)
    box(1.35, 3.88, 1.55, .9, .03, .75, mat('board', (.04, .16, .1), .8)); box(1.35, 3.89, 1.55, 1.0, .03, .85, wd)
    shoot('lab', (0, -3.3, 1.45), (0, 3, 1.3), 46, 4.4, 1.8)
    tb = [box(0, .55, .84, 5, .95, .09, wd, .015), box(0, .2, .4, 5, .06, .8, wood('w2', (.4, .22, .1), (1, 12, 12)), .01)]; cols = [(.9, .08, .08), (.05, .25, .85), (1, .7, .05), (.08, .6, .2), (.55, .15, .8), (.9, .9, .95)]; mm = [mat(f'm{i}', c, .04, 0, coat=1) for i, c in enumerate(cols)]; bw = mat('bowl', (.85, .95, 1), .03, trans=.92, coat=1)
    for sx, cnt in ((-.74, 9), (-.27, 42), (.27, 14), (.74, 36)):
        tb.append(lathe([(0, .885), (.1, .885), (.19, .96), (.225, 1.07), (.232, 1.07), (.2, .95), (.11, .875), (0, .872)], bw, (sx, .36, .012), 48))
        for i in range(cnt): a, d = R.random() * TAU, R.random() ** .5 * .15; z = .925 + (i / 42) * .14; tb.append(ball(sx + d * math.cos(a), .36 + d * math.sin(a), z, .03, R.choice(mm), 20))
    [setattr(o, 'visible_camera', False) for o in S.objects if o not in tb]; shoot('lab_fg', (0, -3.3, 1.45), (0, 3, 1.3), 46, 3.7, 5, True)
