# The arena as a place the camera can FLY through (the owner, 2 Jan 2027: "the camera movement should be good [...] see how they do it in anime, see how they do it in films").
# It renders the finished arena.py (fires burning, floor broken) once all round from the middle and once from straight above, and writes the real shapes. engine/live.js puts the pictures back on the shapes.
#   python arena3d.py <out> pano <k 0..5> <scale> <samples>    one sixth of the look all round      python arena3d.py <out> floor <near|far> <scale> <samples>      python arena3d.py <out> shape
import sys, os, json, math, time, numpy as np; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
OUT, WHAT, WHICH, SC, SPP = (sys.argv[1:] + ['0', '1', '32'])[:5] if len(sys.argv) < 6 else sys.argv[1:6]; SC, SPP = float(SC), int(SPP); C0 = (0., 0., 1.6); os.makedirs(OUT, exist_ok=True)
import bpy, kit; from mathutils import Vector
def go(out, spp, info, key):
    G = sys._getframe(1).f_globals; s = bpy.context.scene; BOWL = G['BOWL']; low = [(x, y) for x, y, z in BOWL if z < 3]; bpy.context.view_layer.update()
    def box_(o): P = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]
    for o in list(s.objects):   # the four bowls beside the way are drawn live, because the camera goes past them
        if o.type == 'MESH':
            a, b = box_(o); c = [(a[i] + b[i]) / 2 for i in range(2)]
            if b[2] < 1.7 and b[0] - a[0] < 1.2 and any(math.dist(c, q) < .75 for q in low): o['bowl'] = 1; o.hide_render = True
    def render(n):
        r = s.render; s.cycles.samples = n; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '32'; r.filepath = f'{OUT}/t_{WHAT}{WHICH}.exr'; t = time.time(); bpy.ops.render.render(write_still=True); im = bpy.data.images.load(r.filepath, check_existing=False); im.colorspace_settings.name = 'Non-Color'; W, H = im.size; a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); os.remove(r.filepath); print(WHAT, WHICH, W, H, round(time.time() - t), 's', flush=True); return a.reshape(H, W, 4)[..., :3]
    cam = s.camera; c = cam.data; r = s.render; r.resolution_percentage = int(100 * SC)
    if WHAT == 'pano':   # six pictures of 60 degrees, from -24 to +56 degrees high: one strip 360 degrees wide (an equal-angle picture)
        c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; k = int(WHICH); c.latitude_min, c.latitude_max = math.radians(-24), math.radians(56); c.longitude_min, c.longitude_max = math.radians(-180 + 60 * k), math.radians(-180 + 60 * (k + 1)); cam.location = C0; cam.rotation_euler = (math.pi / 2, 0, 0); r.resolution_x, r.resolution_y = 1560, 2080; np.save(f'{OUT}/pano{k}.npy', render(SPP).astype(np.float16))
    elif WHAT == 'floor':
        size = 6.4 if WHICH == 'near' else 17.2; c.type = 'ORTHO'; c.ortho_scale = size; cam.location = (0, 0, 3.0); cam.rotation_euler = (0, 0, 0); c.clip_start = .1; r.resolution_x = r.resolution_y = 3200
        for o in s.objects:   # nothing above the floor may hide it
            if o.type == 'MESH' and not o.hide_render: a, b = box_(o); o.visible_camera = a[2] < 2.0 and math.hypot((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) < 9.5 or b[2] < 1
        full = render(SPP); cy = s.cycles; bg = next(x for x in s.world.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[1].default_value = 0; cy.max_bounces = cy.diffuse_bounces = 0
        for o in s.objects:
            if o.type == 'LIGHT' and o is not key: o.hide_render = True
        for m in bpy.data.materials:
            if m.use_nodes:
                for n in m.node_tree.nodes:
                    if n.type == 'BSDF_PRINCIPLED': n.inputs['Emission Strength'].default_value = 0
        sun = render(max(8, SPP // 3)); z = np.zeros((1, 1), np.float32)
        if WHICH == 'near':   # how high every stone lies: the distance to the camera as a colour
            m = kit.Mat('depth').m; N = m.node_tree.nodes; e = N.new('ShaderNodeEmission'); cd = N.new('ShaderNodeCameraData'); L = m.node_tree.links; L.new(cd.outputs['View Z Depth'], e.inputs[0]); L.new(e.outputs[0], next(x for x in N if x.type == 'OUTPUT_MATERIAL').inputs[0]); s.view_layers[0].material_override = m; cy.use_denoising = False; cy.sample_clamp_indirect = 0; cy.filter_width = .01; r.resolution_x = r.resolution_y = 800; r.resolution_percentage = 100; z = 3.0 - render(1)[..., 0].astype(np.float32)
        np.savez(f'{OUT}/floor_{WHICH}.npz', full=full.astype(np.float16), sun=sun.astype(np.float16), z=z, size=size)
    else:   # the shapes: everything that is not floor, bowls or chains
        dg = bpy.context.evaluated_depsgraph_get(); V, F, n = [], [], 0
        for o in s.objects:
            if o.type != 'MESH' or o.hide_render or o.get('bowl'): continue
            a, b = box_(o); far = math.hypot(max(abs(a[0]), abs(b[0])), max(abs(a[1]), abs(b[1])))
            if b[2] < .25 and far < 8.45 or o.scale[1] > 1.5 or a[2] < -.2 and b[2] < .05: continue
            m = o.data; m.calc_loop_triangles(); v = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', v); v = np.c_[v.reshape(-1, 3), np.ones(len(m.vertices))] @ np.array(o.matrix_world).T; f = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('vertices', f); V.append(v[:, :3]); F.append(f + n); n += len(v)
        V = np.concatenate(V); F = np.concatenate(F); E = np.stack([V[:, 0], V[:, 2], -V[:, 1]], 1).astype('<f4'); E.tofile(f'{OUT}/shape.v'); F.astype('<u4').tofile(f'{OUT}/shape.i'); seats = []; R = G['R']; STAIR, GW = G['STAIR'], G['GW']
        for i, (ra, z) in enumerate(G['ROWS']):
            m = int(math.tau * ra / .64)
            for j in range(m):
                a = math.tau * (j + R.random() * .24) / m; sec = (a / math.tau * STAIR - .25) % 1; w = .62 / (math.tau * ra / STAIR)
                if sec < w or sec > 1 - w or R.random() < .025: continue
                x, y = ra * math.cos(a), ra * math.sin(a)
                if i < 10 and y > 0 and abs(x) < GW + 1.35: continue
                seats.append([round(x, 2), round(z + .30, 2), round(-y, 2), round(math.atan2(-y, -x) + math.pi / 2, 3), i])
        info = {**info, 'seats': seats, 'c0': [C0[0], C0[2], -C0[1]], 'lat': [-24, 56], 'tris': len(F) // 3}; json.dump(info, open(f'{OUT}/place.json', 'w')); print('shape', len(V), 'points', len(F) // 3, 'triangles', len(seats), 'seats')
kit.plates = go; sys.argv = ['arena.py', OUT, '1', '8', 'side', 'broken']; exec(compile(open(D + '/arena.py').read(), D + '/arena.py', 'exec'), {'__name__': '__main__', '__file__': D + '/arena.py'})
