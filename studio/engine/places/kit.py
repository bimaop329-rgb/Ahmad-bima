"""Places with real light: built in Blender (bpy). Cycles paints every camera view once in full quality (plates), place.js lays those pictures back onto the same 3D shape, so the camera can move.
All sizes are metres in the axes of three.js: x right, y up, z towards the camera. Used by saloon.py, street.py."""
import bpy, bmesh, math, os, random, sys, time, numpy as np
from mathutils import Matrix, Vector, Euler
PBR = os.environ.get('PBR', 'pbr'); OUT = os.environ.get('OUT', 'out'); Q = float(os.environ.get('Q', 1)); R = random.Random(7)
B = lambda x, y, z: Vector((x, -z, y))                     # three.js place -> Blender place
AX = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))            # the same as a matrix
MAT = {}                                                    # name -> (texture, tint, metres a tile, grain runs along 'u' or 'v')
parts = {}                                                  # name -> list of (corners, uvs, tint)
SHINE = {}
def material(name, tex, tint=(1, 1, 1), tile=2., grain='v', shine=0, bump=1.): MAT[name] = (tex, tint, tile, grain); SHINE[name] = (shine, bump); parts[name] = []
def plain(name, col, rough=.3, metal=0, glass=0, glow=0): MAT[name] = (None, col, 1., 'v'); SHINE[name] = (rough, metal, glass, glow); parts[name] = []
def quad(name, P, UV, tint=1.): parts[name].append(([Vector(p) for p in P], UV, tint))
def box(name, size, at, rot=(0, 0, 0), tint=None, skip='', bev=0):
    """a board, beam or block. The grain of the wood runs along its longest side; every piece gets its own part of the picture and its own brightness"""
    tex, _, tile, grain = MAT[name]; M = Euler(rot, 'XYZ').to_matrix(); s = [v / 2 for v in size]; at = Vector(at); k = tint or R.uniform(.72, 1.18); ou, ov = R.random(), R.random(); long = max(range(3), key=lambda i: size[i])
    for ax, nm in ((0, 'x'), (1, 'y'), (2, 'z')):
        for sg in (1, -1):
            if (('+' if sg > 0 else '-') + nm) in skip: continue
            a, b = [(1, 2), (2, 0), (0, 1)][ax]; c = []
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)) if sg > 0 else ((-1, 1), (1, 1), (1, -1), (-1, -1)):
                p = [0, 0, 0]; p[ax] = sg * s[ax]; p[a] = u * s[a]; p[b] = v * s[b]; c.append(p)
            g, w = (a, b) if size[a] >= size[b] and ax != long or ax == long and size[a] > size[b] else (b, a)      # g: side along the grain
            uv = [((q[w] / tile + ou, q[g] / tile + ov) if grain == 'v' else (q[g] / tile + ou, q[w] / tile + ov)) for q in c]
            quad(name, [M @ Vector(q) + at for q in c], uv, k)
def lathe(name, prof, at, n=20, tint=None, rot=(0, 0, 0)):
    """turned things: prof = [(radius, height), ...]"""
    tile = MAT[name][2]; M = Euler(rot, 'XYZ').to_matrix(); at = Vector(at); k = tint or R.uniform(.8, 1.15); L = [0]
    for (r0, y0), (r1, y1) in zip(prof, prof[1:]): L.append(L[-1] + math.hypot(r1 - r0, y1 - y0))
    for i in range(n):
        a, b = [2 * math.pi * (i + j) / n for j in (0, 1)]
        for j, ((r0, y0), (r1, y1)) in enumerate(zip(prof, prof[1:])):
            rm = max(r0, r1, .02); P = [(math.sin(t) * r, y, math.cos(t) * r) for t, r, y in ((a, r0, y0), (b, r0, y0), (b, r1, y1), (a, r1, y1))]; U = [(t * rm / tile, l / tile) for t, l in ((a, L[j]), (b, L[j]), (b, L[j + 1]), (a, L[j + 1]))]; quad(name, [M @ Vector(p) + at for p in P], U, k)
def build(name):
    """everything so far becomes one object with the picture-uv, a light-uv and a brightness for every piece"""
    V, F, U, C, MI, mats = [], [], [], [], [], []
    for mi, (m, L) in enumerate((m, L) for m, L in parts.items() if L):
        tex, tint, tile, grain = MAT[m]; mt = bpy.data.materials.new(m); mt.use_nodes = True; nt = mt.node_tree; N, K = nt.nodes, nt.links.new; bs = N['Principled BSDF']; mats.append(mt); at = N.new('ShaderNodeVertexColor'); at.layer_name = 'Col'; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1
        if tex:
            def pic(kind, data): n = N.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(os.path.abspath(f'{PBR}/{tex}.{kind}.jpg'), check_existing=True); n.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return n
            a, r, n = pic('basecolor', 0), pic('roughness', 1), pic('normal', 1); m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.blend_type = 'MULTIPLY'; m2.inputs['Factor'].default_value = 1; K(a.outputs[0], m2.inputs['A']); m2.inputs['B'].default_value = (*tint, 1); K(m2.outputs['Result'], mx.inputs['A']); K(at.outputs[0], mx.inputs['B']); K(mx.outputs['Result'], bs.inputs['Base Color']); nm = N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value = SHINE[m][1]; K(n.outputs[0], nm.inputs[1]); K(nm.outputs[0], bs.inputs['Normal']); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 1 - SHINE[m][0]; K(r.outputs[0], mu.inputs[0]); K(mu.outputs[0], bs.inputs['Roughness'])
            if SHINE[m][0]: bs.inputs['Coat Weight'].default_value = SHINE[m][0]; bs.inputs['Coat Roughness'].default_value = .12
        else:
            ro, me_, gl, gw = SHINE[m]; bs.inputs['Base Color'].default_value = (*tint, 1); bs.inputs['Roughness'].default_value = ro; bs.inputs['Metallic'].default_value = me_; bs.inputs['Transmission Weight'].default_value = gl
            if gw: bs.inputs['Emission Color'].default_value = (*tint, 1); bs.inputs['Emission Strength'].default_value = gw
        for P, uv, k in L:
            n = len(V); V += [B(*p) for p in P]; F.append([n + i for i in range(len(P))]); U += uv; C += [k] * len(P); MI.append(mi)
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(U, 'f').ravel()); col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); c = np.ones((len(C), 4), 'f'); c[:, :3] = np.array(C)[:, None]; col.data.foreach_set('color', c.ravel())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', MI); me.update(); ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); print(name, len(F), 'faces', flush=True)
    for m in parts: parts[m] = []
    return ob
def fresh(samples=64):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = max(4, int(samples * Q)); c.use_denoising = True; c.max_bounces = 6; c.diffuse_bounces = 5; c.sample_clamp_indirect = 8; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; s.render.use_persistent_data = True; s.view_settings.exposure = 1.0; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; return s
def sky(low, high, glow, sun3, power=1., clouds=.5):
    """a hot sky: warm near the ground, blue above, a glow round the sun, thin drawn-out clouds"""
    w = bpy.context.scene.world.node_tree; N, K = w.nodes, w.links.new; bg = N['Background']; g = N.new('ShaderNodeNewGeometry'); d = N.new('ShaderNodeVectorMath'); d.operation = 'SCALE'; d.inputs[3].default_value = -1; K(g.outputs['Incoming'], d.inputs[0]); x = N.new('ShaderNodeSeparateXYZ'); K(d.outputs[0], x.inputs[0])
    def ramp(v, pts): r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; [e.new(.5) for _ in range(len(pts) - 2)]; [(setattr(q, 'position', p), setattr(q, 'color', (*c, 1))) for q, (p, c) in zip(e, pts)]; K(v, r.inputs[0]); return r.outputs[0]
    def math_(op, a, b): m = N.new('ShaderNodeMath'); m.operation = op; [K(v, m.inputs[i]) if hasattr(v, 'links') else setattr(m.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]; return m.outputs[0]
    def mix(f, a, b, op='MIX'): m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = op; K(f, m.inputs['Factor']) if hasattr(f, 'links') else setattr(m.inputs['Factor'], 'default_value', f); K(a, m.inputs['A']); K(b, m.inputs['B']) if hasattr(b, 'links') else setattr(m.inputs['B'], 'default_value', (*b, 1)); return m.outputs['Result']
    base = ramp(x.outputs[2], [(0, low), (.16, tuple((a * .55 + b * .45) for a, b in zip(low, high))), (.62, high)]); dot = N.new('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'; K(d.outputs[0], dot.inputs[0]); dot.inputs[1].default_value = B(*sun3).normalized(); c = math_('POWER', math_('MAXIMUM', dot.outputs['Value'], 0.), 14.); col = mix(c, base, glow)
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, 7.5); K(d.outputs[0], mp.inputs[0]); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.7; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .62; K(mp.outputs[0], no.inputs[0]); cl = ramp(no.outputs[0], [(.5, (0, 0, 0)), (.72, (1, 1, 1))]); col = mix(math_('MULTIPLY', cl, clouds), col, (1.25, 1.08, .88)); K(col, bg.inputs[0]); bg.inputs[1].default_value = power
def skypic(path, power=1.): w = bpy.context.scene.world.node_tree; e = w.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.abspath(path)); w.links.new(e.outputs[0], w.nodes['Background'].inputs[0]); w.nodes['Background'].inputs[1].default_value = power       # a painted sky, see skypaint.py
def tuft(name, x, z, h=.3, n=14, y=0., wide=.10):
    """dry grass: thin bent blades out of one spot"""
    for _ in range(n):
        a, k, b = R.uniform(0, 6.28), R.uniform(.55, 1.1) * h, R.uniform(.15, .75) * h; w = .006 + h * .012; cx, cz = x + R.gauss(0, wide * .5), z + R.gauss(0, wide * .5); s, c = math.sin(a), math.cos(a); L = [(0, 0, w), (b * .28, k * .5, w * .8), (b, k, w * .1)]; u = R.random(); t = R.uniform(.6, 1.3)
        for (d0, y0, w0), (d1, y1, w1) in zip(L, L[1:]): quad(name, [(cx + s * d0 - c * w0, y + y0, cz + c * d0 + s * w0), (cx + s * d0 + c * w0, y + y0, cz + c * d0 - s * w0), (cx + s * d1 + c * w1, y + y1, cz + c * d1 - s * w1), (cx + s * d1 - c * w1, y + y1, cz + c * d1 + s * w1)], [(u, y0), (u + .02, y0), (u + .02, y1), (u, y1)], t)
def stone(name, x, z, r, y=0.):
    g = lambda i, j: (lambda a, b, k: (x + math.cos(a) * math.cos(b) * r * k * 1.25, y + math.sin(b) * r * k * .7, z + math.sin(a) * math.cos(b) * r * k))(i * math.pi / 4, (j - 1) * .52, .78 + .3 * ((math.sin(i % 8 * 12.9 + j * 78.2 + x * 31 + z * 17) * 43758.5) % 1) if j < 4 else .9); t = R.uniform(.7, 1.2)
    for i in range(8):
        for j in range(4): c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; quad(name, [g(*q) for q in c], [(q[0] * .1 + x, q[1] * .1 + z) for q in c], t)
def air(col, power): bg = bpy.context.scene.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = power
def sun(dir3, col, power, soft=.6): L = bpy.data.lights.new('sun', 'SUN'); L.color = col; L.energy = power; L.angle = math.radians(soft); o = bpy.data.objects.new('sun', L); o.rotation_euler = B(*[-v for v in dir3]).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)        # dir3: from the ground to the sun
def land(name, x0, x1, z0, z1, n, f, tint=1.):
    """a piece of ground: f(x, z) gives its height"""
    tile = MAT[name][2]; nx, nz = n; X = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; Z = [z0 + (z1 - z0) * i / nz for i in range(nz + 1)]; Y = [[f(x, z) for x in X] for z in Z]
    for j in range(nz):
        for i in range(nx): c = [(i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j)]; quad(name, [(X[a], Y[b][a], Z[b]) for a, b in c], [(X[a] / tile, Z[b] / tile) for a, b in c], tint)
def lamp(at, col, power, r=.06): L = bpy.data.lights.new('lamp', 'POINT'); L.color = col; L.energy = power; L.shadow_soft_size = r; o = bpy.data.objects.new('lamp', L); o.location = B(*at); bpy.context.collection.objects.link(o)
def area(at, to, size, col, power): L = bpy.data.lights.new('area', 'AREA'); L.shape = 'RECTANGLE'; L.size, L.size_y = size; L.color = col; L.energy = power; o = bpy.data.objects.new('area', L); o.location = B(*at); o.rotation_euler = (B(*to) - B(*at)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
def save(obs, name): [o.select_set(o in obs) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb', use_selection=True, export_materials='PLACEHOLDER', export_normals=False, export_texcoords=False, export_vertex_color='NONE', export_yup=True, export_image_format='NONE')
def look(path, at, to, fov=60, size=(1080, 1920), samples=20, pano=False):
    """one picture from a camera; fov is the upright angle"""
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = B(*at); s.camera = o; s.render.resolution_x, s.render.resolution_y = [int(v * (min(1, Q) ** .5)) for v in size]; s.cycles.samples = max(6, int(samples * min(1, Q * 2.5))); t = time.time(); im = s.render.image_settings
    if pano: c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; o.rotation_euler = (math.pi / 2, 0, 0); im.file_format = 'HDR'
    else: o.rotation_euler = (B(*to) - B(*at)).to_track_quat('-Z', 'Y').to_euler(); c.sensor_fit = 'VERTICAL'; c.angle = math.radians(fov); im.file_format = 'JPEG'; im.quality = 94
    s.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True); print(os.path.basename(path), round(time.time() - t), 's', flush=True)
def plates(name, V, **fine):
    """V = {view: (camera, looks at, fov)}; also a json for place.js. Words on the command line choose some views"""
    import json; json.dump({k: dict(at=a, to=b, fov=f) for k, (a, b, f) in V.items()}, open(f'{OUT}/{name}.json', 'w')); ask = [v for v in sys.argv[1:] if v in V or v == 'env']
    for k, (a, b, f) in V.items():
        if not ask or k in ask: look(f'{OUT}/{name}_{k}.jpg', a, b, f, **fine)
