"""The street of the same town, with the saloon, the jail and the water tower. See kit.py"""
import sys; from kit import *
from mathutils import noise
s = fresh(96)
material('sand', 'th_red_laterite_soil_stones', (2.9, 4.5, 4.0), 2.4, bump=1.3); material('rock', 'th_red_laterite_soil_stones', (3.1, 4.0, 4.0), 26, bump=2)
for k, tex, tint, t in (('grey', 'th_brown_planks_003', (1.5, 1.28, 1.05), 2.2), ('brown', 'th_weathered_planks', (2.0, 1.55, 1.15), 2.2), ('tan', 'th_brown_planks_009', (1.05, .9, .72), 2.2), ('dirt', 'th_wood_planks_dirt', (1.25, 1.1, .95), 2.2)): material(k, tex, tint, t)
material('green', 'th_green_rough_planks', (1.2, 1.25, 1.0), 1.7, 'u'); material('beam', 'th_rough_wood', (1.1, .85, .64), 1.3); material('deck', 'th_weathered_brown_planks', (1.35, 1.2, 1.0), 2.6, 'u'); material('iron', 'acg_rust_002', (.9, .8, .75), 1.); plain('glass', (.10, .11, .12), .08, .2); plain('hole', (.012, .01, .01), .9); plain('dark', (.03, .03, .035), .4, .8); plain('paper', (.75, .68, .52), .8)
hgt = lambda x, z: (.10 * noise.noise(Vector((x * .5, z * .5, 1))) + .035 * noise.noise(Vector((x * 2.2, z * 1.3, 5))) - .07 * sum(math.exp(-((x - q - .15 * math.sin(z * .25)) / .11) ** 2) for q in (-1.5, -.1, 1.15, 2.4)) + .03 * sum(math.exp(-((abs(x - q - .15 * math.sin(z * .25)) - .2) / .09) ** 2) for q in (-1.5, 2.4))) * (1 if abs(x) < 4 else .3)
land('sand', -5, 5, -34, 12, (150, 460), hgt); land('sand', -400, 400, -420, -34, (40, 40), lambda x, z: -.1, .95); land('sand', -60, 60, 12, 90, (10, 10), lambda x, z: -.08, .95)
for sd in (-1, 1): land('sand', sd * 32.5 - 27.5, sd * 32.5 + 27.5, -34, 12, (6, 6), lambda x, z: -.05, .95)
def house(side, z, w, h, mat, kind=0, roof=True, name=None):
    """a house with a false front; side -1 left, 1 right; z its middle, w its width along the street"""
    X = side * 5.9; t = lambda u, y, v: (X + side * u, y, z + v); a = -w / 2; holes = [(0, 1.25, 0, 2.35)] + [(v, 1.0, .95, 2.2) for v in (-w * .32, w * .32)] + ([(v, .85, 3.55, 4.7) for v in (-w * .3, 0, w * .3)] if h > 5 else [])
    while a < w / 2:
        b = R.uniform(.2, .3); m = a + b / 2; hs = sorted([q for q in holes if abs(m - q[0]) < q[1] / 2 + b * .25], key=lambda q: q[2]); y0 = .3
        for q in hs + [(0, 0, h + R.uniform(-.03, .03), 0)]:
            if q[2] - y0 > .05: box(mat, (.06, q[2] - y0, b), t(0 + R.uniform(-.01, .01), (y0 + q[2]) / 2, m))
            y0 = q[3]
        a += b + .006
    for v, ww, lo, hi in holes:
        box('glass' if lo else 'hole', (.03, hi - lo, ww), t(.1, (lo + hi) / 2, v)); [box('beam', (.13, hi - lo + .24, .12), t(-.03, (lo + hi) / 2, v + q * (ww / 2 + .04))) for q in (-1, 1)]; box('beam', (.16, .13, ww + .36), t(-.04, hi + .05, v))
        if lo: box('beam', (.2, .07, ww + .36), t(-.06, lo - .03, v)); box('beam', (.07, hi - lo, .05), t(.06, (lo + hi) / 2, v)); box('beam', (.07, .05, ww), t(.06, (lo + hi) / 2 + .1, v))
    box(mat, (7, h - 1.3, .06), t(3.6, (h - 1.3) / 2 + .1, -w / 2 + .05)); box(mat, (7, h - 1.3, .06), t(3.6, (h - 1.3) / 2 + .1, w / 2 - .05)); box('grey', (7.2, .08, w), t(3.7, h - .9, 0), (0, 0, side * -.08))
    box('beam', (.3, .16, w + .2), t(-.06, h + .05, 0)); box('beam', (.2, .1, w + .1), t(-.04, h - .22, 0)); [box('beam', (.22, .26, .1), t(-.08, h - .1, v * w / 2)) for v in (-.94, -.56, -.19, .19, .56, .94)]; [box('beam', (.12, h - .3, .18), t(-.03, h / 2 + .15, v * (w / 2 - .06))) for v in (-1, 1)]
    a = -w / 2                                                             # boardwalk with steps and a roof on posts
    while a < w / 2: b = R.uniform(.17, .24); box('deck', (1.75, .06, b - .01), t(-.92, .3 + R.uniform(-.006, .006), a + b / 2)); a += b
    box('beam', (.08, .26, w), t(-1.76, .14, 0)); box('deck', (.4, .05, 1.8), t(-1.98, .15, 0))
    if roof:
        y = 2.95; a = -w / 2
        while a < w / 2: b = R.uniform(.2, .3); box(R.choice(['grey', 'brown']), (1.95, .035, b - .008), t(-.95, y, a + b / 2), (0, 0, side * .13)); a += b
        box('beam', (.13, .15, w), t(-1.72, y - .2, 0)); n = max(2, round(w / 2.3))
        for i in range(n + 1): v = -w / 2 + .1 + (w - .2) * i / n; box('beam', (.13, 2.5, .13), t(-1.72, 1.55, v)); [box('beam', (.06, .55, .06), t(-1.72, 2.5, v + q * .2), (q * .8, 0, 0)) for q in (-1, 1) if abs(v + q * .2) < w / 2]
        if kind: [box('beam', (.07, .07, (w - 2.2) / 2), t(-1.72, 1.2, q * (w + 2.0) / 4)) for q in (-1, 1)]
    if name:
        import PIL.Image, PIL.ImageDraw, PIL.ImageFont; L = max(1.9, len(name) * .52); p = f'{OUT}/sign_{name}.png'; im = PIL.Image.new('RGB', (1024, 256), (214, 190, 140)); d = PIL.ImageDraw.Draw(im); f = PIL.ImageFont.truetype(os.environ.get('SIGN', 'sign.ttf'), 210); bb = d.textbbox((0, 0), name, font=f); d.rectangle((14, 14, 1009, 241), outline=(70, 30, 20), width=9); tw = bb[2] - bb[0]; t1 = PIL.Image.new('L', (tw + 8, 256), 0); PIL.ImageDraw.Draw(t1).text((4 - bb[0], 128 - (bb[1] + bb[3]) / 2), name, font=f, fill=255); t1 = t1.resize((min(900, tw + 8), 256)); im.paste((80, 24, 18), ((1024 - t1.width) // 2, 0), t1); g = np.asarray(PIL.Image.open(f'{PBR}/th_brown_planks_009.basecolor.jpg').convert('L').rotate(90).crop((0, 0, 1024, 256)), 'f'); im = PIL.Image.fromarray((np.asarray(im, 'f') * np.clip(.35 + .65 * (g / g.mean())[..., None], .3, 1.25)).clip(0, 255).astype('uint8')); im.save(p); SIGNS.append((name, p, t(-.16, h - .95, 0), side, L))
SIGNS = []
house(-1, 1.5, 8.5, 6.6, 'brown', 1, name='SALOON'); house(-1, -6.9, 6.8, 5.0, 'tan', name='GENERAL STORE'); house(-1, -14.4, 6.5, 6.3, 'grey', name='HOTEL'); house(-1, -22., 7, 4.6, 'dirt', name='BARBER'); house(1, 2.2, 7, 5.0, 'grey', name='BANK'); house(1, -5.4, 7, 6.4, 'green', 1, name='DOCTOR'); house(1, -12.9, 6.6, 4.7, 'brown', name='JAIL'); house(1, -20.6, 7.5, 6.0, 'tan', name='STABLES'); house(-1, 9.6, 6.5, 4.8, 'grey'); house(1, 9.6, 6.5, 6.2, 'tan')
# ---- the water tower at the end of the street
TX, TZ, TY = .6, -25.5, 6.6
for a in range(4): an = math.pi / 4 + a * math.pi / 2; x, z = math.sin(an), math.cos(an); box('beam', (.24, TY + .1, .24), (TX + x * 2.0, TY / 2, TZ + z * 2.0), (-z * .045, 0, x * .045))
for y in (.9, 3.4, 5.9):
    for q in (-1, 1): box('beam', (2.9, .16, .14), (TX, y, TZ + q * 1.4)); box('beam', (.14, .16, 2.9), (TX + q * 1.4, y, TZ))
for y in (2.15, 4.65):
    for q in (-1, 1): [(box('beam', (3.75, .09, .07), (TX, y, TZ + q * 1.42 + r * .05), (0, 0, r * .72)), box('beam', (.07, .09, 3.75), (TX + q * 1.42 + r * .05, y, TZ), (r * .72, 0, 0))) for r in (-1, 1)]
for i in range(18): box('deck', (.27, .09, 4.9), (TX - 2.4 + i * .283, TY + .1, TZ))
n = 40
for i in range(n): a = i * 2 * math.pi / n; box('dirt', (2.05 * 2 * math.pi / n - .012, 3.0, .07), (TX + math.sin(a) * 2.05, TY + 1.65, TZ + math.cos(a) * 2.05), (0, a, 0))
for y in (.35, 1.1, 1.9, 2.8): lathe('iron', [(2.1, y), (2.125, y), (2.125, y + .09), (2.1, y + .09)], (TX, TY + .15, TZ), 48, 1)
lathe('grey', [(2.45, 3.1), (2.5, 3.16), (.06, 4.5), (0, 4.5)], (TX, TY + .15, TZ), 32, 1); lathe('iron', [(.13, -.9), (.13, .1)], (TX + .5, TY, TZ + 1.1), 14, 1); box('iron', (.35, .35, .12), (TX + .5, TY + .55, TZ + 2.1), tint=1)
for i in range(18): box('beam', (.5, .05, .05), (TX - 1.6, .4 + i * .36, TZ + 2.15)) if i else None
for q in (-1, 1): box('beam', (.06, TY + .3, .06), (TX - 1.6 + q * .25, TY / 2 + .15, TZ + 2.15))
# ---- barrels, crates, trough, wagon, posts for horses, cactus-free desert with far table mountains
def barrel(x, z, k=1, y=0): lathe('dirt', [(0, 0), (.27 * k, 0), (.335 * k, .2), (.355 * k, .44), (.335 * k, .7), (.28 * k, .9), (.25 * k, .9), (.25 * k, .84), (0, .84)], (x, y, z), 24, 1); [lathe('iron', [(r * k, q), (r * k + .008, q), (r * k + .008, q + .05), (r * k, q + .05)], (x, y, z), 24, .6) for r, q in ((.318, .12), (.356, .36), (.35, .52), (.305, .76))]
for a in ((-3.7, -2.9), (-3.45, -3.5, .9), (-3.65, 5.3), (3.7, -1.6), (3.5, -9.2), (3.75, -8.6, .92), (-3.7, -10.6), (-5.0, -5.0, .9, .33), (5.1, -4.4, .9, .33), (3.6, 5.6)): barrel(*a)
def crate(x, y, z, w, a): box('dirt', (w, w, w), (x, y + w / 2, z), (0, a, 0)); [box('beam', (w + .03, .08, .04), (x + math.sin(a) * (w / 2), y + q * w, z + math.cos(a) * (w / 2)), (0, a, 0)) for q in (.08, .92)]
for a in ((-3.55, 0, -4.5, .62, .2), (-3.6, .62, -4.5, .45, .5), (3.6, 0, -2.6, .7, -.2), (3.7, 0, -15.9, .7, .3), (-3.6, 0, -18.1, .6, .1)): crate(*a)
for x, z in ((-3.35, -7.6), (3.4, -6.1), (-3.4, 3.2)): [box('beam', (.13, 1.1, .13), (x, .5, z + q * .95)) for q in (-1, 1)]; box('beam', (.09, .09, 2.4), (x, 1.0, z))
def wheel(x, y, z, r, a=0, lean=0): M = Euler((0, a, lean)).to_matrix(); [box('beam', (.07, .09, 2 * math.pi * r / 20 + .01), M @ Vector((0, math.cos(i * math.pi / 10) * r, math.sin(i * math.pi / 10) * r)) + Vector((x, y, z)), (M @ Euler((i * math.pi / 10, 0, 0)).to_matrix()).to_euler('XYZ')) for i in range(20)]; [box('beam', (.045, 2 * r, .05), (x, y, z), (M @ Euler((i * math.pi / 5, 0, 0)).to_matrix()).to_euler('XYZ')) for i in range(5)]
WX, WZ = 2.95, -16.6; box('brown', (1.35, .12, 2.9), (WX, .95, WZ)); [box('brown', (.06, .5, 2.9), (WX + q * .68, 1.22, WZ)) for q in (-1, 1)]; box('brown', (1.35, .5, .06), (WX, 1.22, WZ + 1.45)); [wheel(WX + q * .82, .62, WZ + v, .6) for q in (-1, 1) for v in (-.95, .95)]; wheel(-3.55, .58, .2, .58, .1, -.24)
for cx, cz, w, h, sd in ((-78, -350, 80, 34, 1), (62, -395, 105, 46, 2), (4, -415, 50, 21, 3), (-190, -400, 120, 45, 4), (190, -390, 110, 40, 5), (-120, 330, 110, 44, 6), (60, 380, 120, 40, 7)):
    N = 72; prof = [(1.0, 0), (.86, .22), (.76, .42), (.72, .5), (.70, .78), (.64, .82), (.62, 1.0), (0, 1.0)]
    def P(i, j): r, y = prof[j]; a = 2 * math.pi * i / N; k = 1 + .22 * noise.noise(Vector((math.sin(a) * 1.7, math.cos(a) * 1.7, sd * 9))) + .10 * noise.noise(Vector((math.sin(a) * 7, math.cos(a) * 7, sd * 9 + y))); return (cx + math.sin(a) * r * w * .5 * k, y * h * (1 + .06 * noise.noise(Vector((math.sin(a) * 2, sd, 1)))) - 1, cz + math.cos(a) * r * w * .4 * k), (i * w * 3 / N / 26, y * h / 26)
    for i in range(N):
        for j in range(len(prof) - 1): c = [P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)]; quad('rock', [q[0] for q in c], [q[1] for q in c], 1)
ob = build('street'); extra = []
for name, p, at, side, L in SIGNS:                                        # painted signs, each its own picture
    me = bpy.data.meshes.new('sign'); x, y, z = at; e = L / 2; hh = e * .25; c = [(x, y - hh, z - e * side * -1), (x, y - hh, z + e * side * -1), (x, y + hh, z + e * side * -1), (x, y + hh, z - e * side * -1)]; me.from_pydata([B(*q) for q in c], [], [(0, 1, 2, 3)]); me.uv_layers.new(name='UVMap').data.foreach_set('uv', [1, 0, 0, 0, 0, 1, 1, 1]); mt = bpy.data.materials.new('sign'); mt.use_nodes = True; im = mt.node_tree.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath(p)); mt.node_tree.links.new(im.outputs[0], mt.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(mt); o = bpy.data.objects.new('sign', me); bpy.context.collection.objects.link(o); extra.append(o)
SUN = (.30, .62, -.70); sky((1.15, .66, .30), (.07, .25, .72), (2.3, 1.45, .62), SUN, 1.0, .6); sun(SUN, (1, .78, .5), 6.2, .6); bpy.context.scene.view_settings.exposure = .25
VIEWS = dict(duel=((.1, .42, 2.3), (.2, 2.55, -14), 62), hero=((1.8, 1.25, -3.6), (-3.6, 2.7, 1.2), 56))
save([ob] + extra, 'street'); plates('street', VIEWS)
if 'env' in sys.argv: look(f'{OUT}/street_env.hdr', (0, 1.5, 0), 0, size=(512, 256), samples=48, pano=True)
