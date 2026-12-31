"""Blender kit for rendered places (00_BIBLE/visual-spec.md). Used by the set files next to it. World: x right, y away from the camera, z up, metres.
A set is rendered once per camera into a plate: light.jpg (with sun), shade.jpg (the same place without direct sun), depth.png. The engine (engine/plate.js) puts people inside."""
import bpy, math, random, sys, time, os, json, numpy as np
from mathutils import Vector, Matrix, Euler
TAU = math.tau; R = random.Random(5); G = np.random.default_rng(5); CA = {}
srgb = lambda h: tuple(((c / 255) / 12.92 if c / 255 <= .04045 else ((c / 255 + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) for i in (1, 3, 5)))
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.use_denoising = True; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    c.max_bounces = 5; c.diffuse_bounces = 3; c.transparent_max_bounces = 8; c.sample_clamp_indirect = 4; s.render.use_persistent_data = True; s.view_settings.view_transform = 'Standard'; return s
class Mat:
    """small helper to write node trees"""
    def __init__(m, name, rough=.75): m.m = bpy.data.materials.new(name); m.m.use_nodes = True; m.t = m.m.node_tree; m.b = next(x for x in m.t.nodes if x.type == 'BSDF_PRINCIPLED'); m.b.inputs['Roughness'].default_value = rough; m.b.inputs['Specular IOR Level'].default_value = .25
    def n(m, k, **kw):
        q = m.t.nodes.new('ShaderNode' + k)
        for a, v in kw.items():
            if hasattr(q, a) and a not in ('Scale',): setattr(q, a, v)
        return q
    def link(m, a, b): m.t.links.new(a, b)
    def coord(m, sc=(1, 1, 1), kind='Object', rnd=True):
        tc = m.n('TexCoord'); mp = m.n('Mapping'); mp.inputs['Scale'].default_value = sc; m.link(tc.outputs[kind], mp.inputs[0])
        if rnd: oi = m.n('ObjectInfo'); mul = m.n('Math'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 37; m.link(oi.outputs['Random'], mul.inputs[0]); m.link(mul.outputs[0], mp.inputs['Location'])
        return mp.outputs[0]
    def noise(m, v, scale, detail=6, dist=0, rough=.55): t = m.n('TexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail; t.inputs['Distortion'].default_value = dist; t.inputs['Roughness'].default_value = rough; m.link(v, t.inputs['Vector']); return t.outputs[0]
    def ramp(m, f, stops, mode='EASE'):
        r = m.n('ValToRGB'); r.color_ramp.interpolation = mode; e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = (*(srgb(c) if isinstance(c, str) else c), 1)
        m.link(f, r.inputs[0]); return r.outputs[0]
    def mix(m, f, a, b, how='MIX'):
        q = m.n('Mix'); q.data_type = 'RGBA'; q.blend_type = how; I = [x for x in q.inputs if x.type == 'RGBA']
        if isinstance(f, float): q.inputs[0].default_value = f
        else: m.link(f, q.inputs[0])
        for s, v in zip(I, (a, b)):
            if isinstance(v, str): s.default_value = (*srgb(v), 1)
            else: m.link(v, s)
        return next(x for x in q.outputs if x.type == 'RGBA')
    def tone(m, c, amt=.18):  # every plank, stone or shingle a little different
        oi = m.n('ObjectInfo'); r = m.ramp(oi.outputs['Random'], [(0, (1 - amt,) * 3), (1, (1 + amt,) * 3)], 'LINEAR'); return m.mix(1., c, r, 'MULTIPLY')
    def bump(m, h, s=.4, d=.02): b = m.n('Bump'); b.inputs['Strength'].default_value = s; b.inputs['Distance'].default_value = d; m.link(h, b.inputs['Height']); m.link(b.outputs[0], m.b.inputs['Normal'])
    def out(m, c): m.link(c, m.b.inputs['Base Color']) if not isinstance(c, str) else setattr(m.b.inputs['Base Color'], 'default_value', (*srgb(c), 1)); return m.m
def wood(name, dark, mid, light, axis=0, amt=.16, grain=1.):
    m = Mat(name, .6); sc = [9, 9, 9]; sc[axis] = .7; v = m.coord(sc); a = m.noise(v, 2.2, 8, 1.6); c = m.ramp(a, [(.30, dark), (.46, mid), (.70, light)]); v2 = m.coord([x * 5 for x in sc]); f = m.noise(v2, 1.6, 3); c = m.mix(.35 * grain, c, m.ramp(f, [(.42, '#6b4a35'), (.55, '#ffffff')]), 'MULTIPLY'); m.bump(a, .35, .012); return m.out(m.tone(c, amt))
def painted(name, col, under, axis=0, chips=.5, amt=.07):  # paint on boards: soft streaks, a few chips at the bare wood
    m = Mat(name, .65); sc = [5, 5, 5]; sc[axis] = .5; v = m.coord(sc); a = m.noise(v, 2.5, 6, .8); k = srgb(col); c = m.ramp(a, [(.3, tuple(x * .74 for x in k)), (.52, k), (.75, tuple(min(1, x * 1.12) for x in k))]); w = m.coord((3, 3, 3)); ch = m.noise(w, 2.6, 9, .4, .7); c = m.mix(m.ramp(ch, [(.66 - .06 * chips, (0, 0, 0)), (.675 - .06 * chips, (1, 1, 1))], 'LINEAR'), c, under); m.bump(a, .25, .01); return m.out(m.tone(c, amt))
def stone(name, a, b, c, amt=.2):
    m = Mat(name, .85); v = m.coord(); n1 = m.noise(v, 3.2, 8, .3, .62); col = m.ramp(n1, [(.3, a), (.5, b), (.72, c)]); n2 = m.noise(v, 30, 4); col = m.mix(.25, col, m.ramp(n2, [(.4, '#8a7a68'), (.58, '#ffffff')]), 'MULTIPLY'); m.bump(n1, .5, .03); return m.out(m.tone(col, amt))
def plain(name, col, rough=.6, amt=.06, var=.14):
    m = Mat(name, rough); k = srgb(col); a = m.noise(m.coord(), 4, 4); return m.out(m.tone(m.ramp(a, [(.3, tuple(x * (1 - var) for x in k)), (.7, tuple(min(1, x * (1 + var)) for x in k))]), amt))
def glow(name, col, s): m = Mat(name); m.b.inputs['Emission Color'].default_value = (*srgb(col), 1); m.b.inputs['Emission Strength'].default_value = s; return m.out(col)
def leafmat(name, soft=.35):  # colour comes from the mesh; light shines through a little
    m = Mat(name, .55); a = m.n('Attribute'); a.attribute_name = 'Col'; m.link(a.outputs[0], m.b.inputs['Base Color']); tr = m.n('BsdfTranslucent'); m.link(m.mix(1., a.outputs[0], '#f4ff9a', 'MULTIPLY'), tr.inputs[0]); mx = m.n('MixShader'); mx.inputs[0].default_value = soft; o = next(x for x in m.t.nodes if x.type == 'OUTPUT_MATERIAL'); m.link(m.b.outputs[0], mx.inputs[1]); m.link(tr.outputs[0], mx.inputs[2]); m.link(mx.outputs[0], o.inputs[0]); return m.m
def mesh(v, f, m=None, smooth=False, name='m'):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v], [], f); me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); m and me.materials.append(m); smooth and me.shade_smooth(); return o
def big(V, F, C, m, smooth=False, name='big'):  # many small faces at once: V (n,3), F (k, 3 or 4), C (n,3) linear colour
    me = bpy.data.meshes.new(name); n, k = len(V), F.shape[1]; me.vertices.add(n); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); me.update(calc_edges=True)
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([C, np.ones((n, 1))], 1).astype(np.float32).ravel()); me.materials.append(m); smooth and me.shade_smooth(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def bev(o, w=.012, seg=2): q = o.modifiers.new('b', 'BEVEL'); q.width = w; q.segments = seg; q.limit_method = 'ANGLE'; return o
BF = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
def box(x, y, z, sx, sy, sz, m, b=.012, rot=(0, 0, 0)): o = mesh([(i, j, k) for i in (-sx / 2, sx / 2) for j in (-sy / 2, sy / 2) for k in (-sz / 2, sz / 2)], BF, m); o.location = (x, y, z); o.rotation_euler = rot; b and bev(o, min(b, sx * .4, sy * .4, sz * .4)); return o
def beam(a, b, w, d, m, bv=.012): a, b = Vector(a), Vector(b); o = box(*((a + b) / 2), w, d, (b - a).length, m, bv); o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); return o
def tube(P, r, m, n=10, name='tube'):
    P = [Vector(p) for p in P]; r = r if isinstance(r, (list, tuple, np.ndarray)) else [r] * len(P); v = []; up = Vector((.3, .2, 1)).normalized()
    for i, p in enumerate(P): d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = d.cross(up if abs(d.dot(up)) < .95 else Vector((1, 0, 0))).normalized(); b = d.cross(a); v += [p + (a * math.cos(TAU * k / n) + b * math.sin(TAU * k / n)) * r[i] for k in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(P) - 1) * n, len(P) * n))]; return mesh(v, f, m, True, name)
def lathe(prof, m, loc=(0, 0, 0), n=40, rot=(0, 0, 0)): v = [(r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), z) for r, z in prof for i in range(n)]; o = mesh(v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, True); o.data.set_sharp_from_angle(angle=.8); o.location = loc; o.rotation_euler = rot; return o
def rock(x, y, z, s, m, seed=0, flat=.6):
    q = np.random.default_rng(seed); a = q.normal(size=(26, 3)); a /= np.linalg.norm(a, axis=1)[:, None]; import bmesh; b = bmesh.new(); [b.verts.new(p * (1, 1, flat) * s * q.uniform(.85, 1.1)) for p in a]; h = bmesh.ops.convex_hull(b, input=b.verts); me = bpy.data.meshes.new('rock'); b.to_mesh(me); b.free(); me.materials.append(m); o = bpy.data.objects.new('rock', me); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z); return bev(o, s * .12, 3)
def leaves(P, N, size, cols, m, flat=.5, jit=.2):  # P points, N outward directions; each leaf two bent quads
    n = len(P); nr = N + G.normal(size=(n, 3)) * flat; nr /= np.linalg.norm(nr, axis=1)[:, None]; t = np.cross(nr, G.normal(size=(n, 3))); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(nr, t); s = (size * G.uniform(.65, 1.3, n))[:, None]
    k = nr * s; V = np.stack([P - t * s * .6, P - t * s * .18 - b * s * .3 + k * .1, P + t * s * .3 - b * s * .22 + k * .04, P + t * s * .72 - k * .16, P + t * s * .3 + b * s * .22 + k * .04, P - t * s * .18 + b * s * .3 + k * .1], 1).reshape(-1, 3); C = np.array([srgb(c) for c in cols])[G.integers(0, len(cols), n)] * G.uniform(1 - jit, 1 + jit, (n, 1)); i = np.arange(n)[:, None] * 6; return big(V, np.concatenate([i + [0, 1, 2, 3], i + [0, 3, 4, 5]]), np.repeat(np.clip(C, 0, 1), 6, 0), m, name='leaves')
def shell(c, r, n, sq=.85, fill=.25): d = G.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; k = 1 - fill * G.random(n) ** 2; return np.array(c) + d * np.array([1, 1, sq]) * (r * k)[:, None], d
def bush(blobs, size, per, cols, m, dark='#1f5a26', core=None):
    P, N = zip(*[shell(c, r, int(per * r * r), .85) for c, r in blobs]); leaves(np.concatenate(P), np.concatenate(N), size, cols, m)
    if core:
        for c, r in blobs: o = lathe([(math.sin(math.pi * j / 10) * r * .84, -math.cos(math.pi * j / 10) * r * .7) for j in range(11)], core, c, 16)
def pines(P, h, cols, m, n=9):  # many small fir trees far away: four stacked cones each
    V, F, C = [], [], []; a = np.arange(n) * TAU / n; c0 = np.array([srgb(c) for c in cols])
    for q, hh in zip(P, h):
        c = c0[R.randrange(len(cols))] * R.uniform(.8, 1.2)
        for k in range(4): z0 = hh * (.12 + .2 * k); r = hh * (.25 - .05 * k); b = len(V); V += [(q[0] + math.cos(x + k) * r * R.uniform(.85, 1.1), q[1] + math.sin(x + k) * r, q[2] + z0) for x in a] + [(q[0], q[1], q[2] + z0 + hh * .36)]; C += [c * .7] * n + [c * 1.25]; F += [(b + i, b + (i + 1) % n, b + n) for i in range(n)]
    big(np.array(V), np.array(F), np.clip(np.array(C), 0, 1), m, name='pines')
def flowers(P, N, size, cols, m, petals=5):
    for i in range(petals + 1):
        a = TAU * i / petals; n = len(P); nr = N / np.linalg.norm(N, axis=1)[:, None]; t = np.cross(nr, [.31, .17, .93]); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(nr, t); d = t * math.cos(a) + b * math.sin(a); e = np.cross(nr, d); s = size
        if i == petals: V = np.stack([P - t * s * .2 + nr * .012, P - b * s * .2 + nr * .012, P + t * s * .2 + nr * .012, P + b * s * .2 + nr * .012], 1); C = np.tile(srgb('#ffd34d'), (n * 4, 1))
        else: V = np.stack([P, P + d * s * .5 - e * s * .28 + nr * s * .12, P + d * s, P + d * s * .5 + e * s * .28 + nr * s * .12], 1); pick = np.random.default_rng(3).integers(0, len(cols), n); C = np.repeat(np.array([srgb(c) for c in cols])[pick], 4, 0)
        big(V.reshape(-1, 3), np.arange(n * 4).reshape(-1, 4), C, m, name='flowers')
def grass(X, Y, Z, h, cols, m, w=.012, lean=.35):
    n = len(X); a = G.uniform(0, TAU, n); h = h * G.uniform(.5, 1.25, n); d = np.stack([np.cos(a), np.sin(a), 0 * a], 1); l = G.uniform(.1, 1, n)[:, None] * lean * h[:, None]; dl = np.stack([np.cos(a + 1.2), np.sin(a + 1.2), 0 * a], 1); p = np.stack([X, Y, Z], 1); u = np.array([0, 0, 1.]); H = h[:, None]; W = d * w
    V = np.stack([p - W, p + W, p + W * .7 + dl * l * .35 + u * H * .55, p - W * .7 + dl * l * .35 + u * H * .55, p + dl * l + u * H, p + dl * l + u * H], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 6; F = np.concatenate([i + [0, 1, 2, 3], i + [3, 2, 4, 5]]); c = np.array([srgb(q) for q in cols])[G.integers(0, len(cols), n)] * G.uniform(.8, 1.2, (n, 1)); C = np.repeat(c, 6, 0) * np.tile([.55, .55, .9, .9, 1.25, 1.25], n)[:, None]; return big(V, F, np.clip(C, 0, 1), m, name='grass')
def mountains(x0, x1, y0, y1, h, m, air, haze, seed=1, peaks=(), snow=.62, nx=300, ny=90):  # a range with ridges and gullies: forest below, rock, snow on top; `haze` = how much air is in front of it
    q = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny)); Z = np.zeros_like(X); W = x1 - x0
    for px, py, r, k in peaks: d = np.hypot((X - px) / r, (Y - py) / r * 1.1); a = np.arctan2(Y - py, X - px); Z = np.maximum(Z, k * h * np.clip(1 - d * (1 + .16 * np.abs(np.sin(a * 3.5 + px)) + .07 * np.abs(np.sin(a * 9 + py))), 0, 1) ** 1.12)
    n = np.zeros_like(X); f = 9 / W
    for o in range(6): t, a, b = q.uniform(0, 6.3), q.uniform(0, 6.3), q.uniform(0, 6.3); c, s_ = math.cos(t), math.sin(t); U, V_ = X * c - Y * s_, X * s_ + Y * c; n += (1 - np.abs(np.sin(U * f * 3 + a + 1.3 * np.sin(V_ * f * 2 + b))) - .5) * .5 ** o * (np.sin(V_ * f * 2.3 + a) * .3 + .8); f *= 1.9
    Z += n * h * .13 * np.clip(Z / h * 2.4, 0, 1); gy, gx = np.gradient(Z, (y1 - y0) / ny, W / nx); sl = np.hypot(gx, gy); k = Z / h + q.normal(size=X.shape) * .02 + n * .05; A = lambda c: np.array(srgb(c)); mixc = lambda a, b, w: a * (1 - w[..., None]) + b * w[..., None]; st = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1)
    C = mixc(np.broadcast_to(A('#4f8a4c'), X.shape + (3,)), A('#8b84a0'), st(.24, .36, k + sl * .05)); C = mixc(C, A('#b9a9a4'), st(.0, .5, n) * .5 * st(.3, .4, k)); C = mixc(C, A('#ffffff'), st(snow - .05, snow + .05, k + .10 * (1 - np.clip(sl, 0, 1.6)))); C = C * (1 - haze) + 0 * C
    F = np.array([(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]); big(np.stack([X, Y, Z - 1], -1).reshape(-1, 3), F, C.reshape(-1, 3), m, name='mountains'); m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*srgb(air), 1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = haze * .8
def rockmat(name): m = Mat(name, 1); a = m.n('Attribute'); a.attribute_name = 'Col'; m.link(a.outputs[0], m.b.inputs['Base Color']); return m.m
def camera(at, look, fov, w, h, scale=1.):  # fov = vertical, degrees, as in three.js
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o; o.location = at; o.rotation_euler = (Vector(look) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); c.sensor_fit = 'VERTICAL'; c.angle = math.radians(fov); c.clip_end = 900; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, int(100 * scale); return o
def sun(to, col, power, angle=2.2): l = bpy.data.lights.new('sun', 'SUN'); l.color = srgb(col); l.energy = power; l.angle = math.radians(angle); o = bpy.data.objects.new('sun', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector(to).to_track_quat('Z', 'Y').to_euler(); return o
def sky(top, mid, low, cloud='#ffffff', strength=1., cscale=2.2, cover=.56, seed=3., amb='#c9c9e6'):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; N = t.nodes; L = t.links; bg = next(x for x in N if x.type == 'BACKGROUND'); m = Mat.__new__(Mat); m.t = t; tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); g = m.ramp(sp.outputs['Z'], [(0, low), (.16, mid), (.55, top)])
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 3.1); mp.inputs['Location'].default_value = (seed, 1.3, .4); L.new(tc.outputs['Generated'], mp.inputs[0]); n = m.noise(mp.outputs[0], cscale, 5, .35, .48); k = m.ramp(n, [(cover, (0, 0, 0)), (cover + .035, (1, 1, 1))]); sh = m.ramp(n, [(cover, '#c9d6f2'), (cover + .12, cloud)]); col = m.mix(k, g, sh); lp = N.new('ShaderNodeLightPath'); dim = m.mix(1., col, amb, 'MULTIPLY'); L.new(m.mix(lp.outputs['Is Camera Ray'], dim, col), bg.inputs[0]); bg.inputs[1].default_value = strength
def plates(out, spp, info, sun_ob):
    """light.png = everything, shade.png = the same without direct sun, depth.png = distance in 24 bits. Direct sun is rendered alone (quick and clean) and taken away again."""
    s = bpy.context.scene; os.makedirs(out, exist_ok=True); vl = s.view_layers[0]; r = s.render; pc = r.resolution_percentage / 100; W, H = int(r.resolution_x * pc), int(r.resolution_y * pc); t0 = time.time(); r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '32'
    def go(n):
        s.cycles.samples = n; r.filepath = f'{out}/tmp.exr'; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(r.filepath, check_existing=False); im.colorspace_settings.name = 'Non-Color'; a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); os.remove(r.filepath); print(round(time.time() - t0, 1), 's', flush=True); return a.reshape(H, W, 4)[..., :3]
    full = go(spp); bg = next(x for x in s.world.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[1].default_value = 0; c = s.cycles; c.max_bounces = 0; c.diffuse_bounces = 0
    for o in s.objects:
        if o.type == 'LIGHT' and o is not sun_ob: o.hide_render = True
    for m in bpy.data.materials:
        b = next((x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'), None) if m.node_tree else None
        if b: b.inputs['Emission Strength'].default_value = 0
    sunny = go(24); m = Mat('depth').m; N = m.node_tree.nodes; e = N.new('ShaderNodeEmission'); cd = N.new('ShaderNodeCameraData'); L = m.node_tree.links; L.new(cd.outputs['View Z Depth'], e.inputs[0]); L.new(e.outputs[0], next(x for x in N if x.type == 'OUTPUT_MATERIAL').inputs[0]); vl.material_override = m; c.use_denoising = False; c.sample_clamp_indirect = 0; c.filter_width = .01; z = go(1)[..., 0]
    np.savez(f'{out}/raw.npz', full=full.astype(np.float16), sun=sunny.astype(np.float16), z=z.astype(np.float32)); json.dump({**info, 'w': W, 'h': H}, open(f'{out}/plate.json', 'w'))
