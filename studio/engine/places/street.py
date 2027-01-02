"""The street of the same town, with the saloon, the jail and the water tower. See kit.py"""
import sys; from kit import *
from mathutils import noise
s = fresh(96)
material('sand', 'th_red_laterite_soil_stones', (1.30, 1.34, 1.02), 2.4, bump=.75); material('rock', 'th_red_laterite_soil_stones', (2.1, 2.3, 2.1), 26, bump=2)
for k, tex, tint, t in (('grey', 'th_brown_planks_003', (1.5, 1.28, 1.05), 2.2), ('brown', 'th_weathered_planks', (2.0, 1.55, 1.15), 2.2), ('tan', 'th_brown_planks_009', (1.05, .9, .72), 2.2), ('dirt', 'th_wood_planks_dirt', (1.25, 1.1, .95), 2.2)): material(k, tex, tint, t)
material('green', 'th_green_rough_planks', (1.2, 1.25, 1.0), 1.7, 'u'); material('beam', 'th_rough_wood', (1.1, .85, .64), 1.3); material('deck', 'th_weathered_brown_planks', (1.35, 1.2, 1.0), 2.6, 'u'); material('iron', 'acg_rust_002', (.9, .8, .75), 1.); plain('glass', (.10, .11, .12), .08, .2); plain('hole', (.012, .01, .01), .9); plain('dark', (.03, .03, .035), .4, .8); material('grass', 'th_weathered_planks', (1.9, 1.5, .7), .5); material('stone', 'th_red_laterite_soil_stones', (2.2, 2.6, 2.4), .8, bump=2); material('hay', 'th_weathered_planks', (2.6, 1.9, .7), .35, bump=2); material('cactus', 'th_green_rough_planks', (.55, .95, .5), .8); plain('warm', (1, .36, .07), .5, glow=1.1); plain('flame', (1, .42, .10), .5, glow=7); plain('bar', (.30, .27, .25), .35, .9); plain('black', (.02, .018, .018), .5, .5); plain('paper', (.75, .68, .52), .8)
hgt = lambda x, z: (.10 * noise.noise(Vector((x * .5, z * .5, 1))) + .035 * noise.noise(Vector((x * 2.2, z * 1.3, 5))) - .07 * sum(math.exp(-((x - q - .15 * math.sin(z * .25)) / .11) ** 2) for q in (-1.5, -.1, 1.15, 2.4)) + .03 * sum(math.exp(-((abs(x - q - .15 * math.sin(z * .25)) - .2) / .09) ** 2) for q in (-1.5, 2.4))) * (1 if abs(x) < 4 else .3)
land('sand', -5, 5, -34, 12, (150, 460), hgt); land('sand', -400, 400, -420, -34, (40, 40), lambda x, z: -.1, .95); land('sand', -60, 60, 12, 90, (10, 10), lambda x, z: -.08, .95); land('sand', -400, 400, 90, 420, (30, 20), lambda x, z: -.1, .95)
for sd in (-1, 1): land('sand', sd * 32.5 - 27.5, sd * 32.5 + 27.5, -34, 12, (6, 6), lambda x, z: -.05, .95)
def house(side, z, w, h, mat, kind=0, roof=True, name=None):
    """a house with a false front; side -1 left, 1 right; z its middle, w its width along the street"""
    X = side * 5.9; t = lambda u, y, v: (X + side * u, y, z + v); a = -w / 2; holes = [(0, 1.25, 0, 2.35)] + [(v, *((1.4, .95, 2.62) if name == 'JAIL' and CELL else (1.0, .95, 2.2))) for v in (-w * .32, w * .32)] + ([(v, .85, 3.55, 4.7) for v in (-w * .3, 0, w * .3)] if h > 5 else [])
    while a < w / 2:
        b = R.uniform(.2, .3); m = a + b / 2; hs = sorted([q for q in holes if abs(m - q[0]) < q[1] / 2 + b * .25], key=lambda q: q[2]); y0 = .3
        for q in hs + [(0, 0, h + R.uniform(-.03, .03), 0)]:
            if q[2] - y0 > .05: box(mat, (.06, q[2] - y0, b), t(0 + R.uniform(-.01, .01), (y0 + q[2]) / 2, m))
            y0 = q[3]
        a += b + .006
    for v, ww, lo, hi in holes:
        box(('warm' if (int(abs(z) * 10 + v * 3) % 3 != 1) else 'glass') if lo else 'hole', (.03, hi - lo, ww), t(2.9 if lo and CELL else .1, (lo + hi) / 2, v)) if not (lo and CELL) else None; [box('beam', (.13, hi - lo + .24, .12), t(-.03, (lo + hi) / 2, v + q * (ww / 2 + .04))) for q in (-1, 1)]; box('beam', (.16, .13, ww + .36), t(-.04, hi + .05, v))
        if lo: box('beam', (.2, .07, ww + .36), t(-.06, lo - .03, v)); CELL or box('beam', (.07, hi - lo, .05), t(.06, (lo + hi) / 2, v)); CELL or box('beam', (.07, .05, ww), t(.06, (lo + hi) / 2 + .1, v))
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
SIGNS = []; CELL = 0
def jail(*a, **k):
    """the same house with big open windows; the dice are put back, so the rest of the town stays as it was"""
    global CELL; n = {m: len(L) for m, L in parts.items()}; st, ns = R.getstate(), len(SIGNS); house(*a, **k); end = R.getstate(); [L.__delitem__(slice(n[m], None)) for m, L in parts.items()]; del SIGNS[ns:]; R.setstate(st); CELL = 1; house(*a, **k); CELL = 0; R.setstate(end)
house(-1, 1.5, 8.5, 6.6, 'brown', 1, name='SALOON'); house(-1, -6.9, 6.8, 5.0, 'tan', name='GENERAL STORE'); house(-1, -14.4, 6.5, 6.3, 'grey', name='HOTEL'); house(-1, -22., 7, 4.6, 'dirt', name='BARBER'); house(1, 2.2, 7, 5.0, 'grey', name='BANK'); house(1, -5.4, 7, 6.4, 'green', 1, name='DOCTOR'); jail(1, -12.9, 6.6, 4.7, 'brown', name='JAIL'); house(1, -20.6, 7.5, 6.0, 'tan', name='STABLES'); house(-1, 9.6, 6.5, 4.8, 'grey'); house(1, 9.6, 6.5, 6.2, 'tan')
# ---- the water tower at the end of the street (TOWN=1: the same town after it fell)
before_ = {m: len(L) for m, L in parts.items()}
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
if os.environ.get('TOWN'): [L.__delitem__(slice(before_[m], None)) for m, L in parts.items()]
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
# ---- what makes a street lived in: lanterns, poles with wires, hay, posters, fences, cactus, stones, dry grass
def lantern(x, y, z, lit=1): lathe('black', [(0, .0), (.075, .0), (.075, .03), (.05, .05)], (x, y, z), 12, 1); lathe('flame' if lit else 'glass', [(.045, .05), (.06, .12), (.045, .2)], (x, y, z), 12, 1); lathe('black', [(.075, .2), (.08, .215), (.03, .29), (0, .29)], (x, y, z), 12, 1); [box('black', (.008, .17, .008), (x + math.sin(i * 1.571) * .066, y + .12, z + math.cos(i * 1.571) * .066)) for i in range(4)]; box('black', (.01, .2, .01), (x, y + .38, z)); lit and lamp((x + (.14 if x < 0 else -.14), y + .1, z), (1, .52, .2), 22, .05)
for x, z in ((-4.1, 2.9), (-4.1, -.4), (4.1, .2), (-4.1, -5.8), (4.1, -4.1), (4.1, -11.6), (-4.1, -13.)): lantern(x, 2.28, z)
def pole(x, z, h): box('beam', (.17, h, .17), (x, h / 2, z), (0, .2, .012)); [(box('beam', (1.5, .1, .1), (x, h - q, z)), [lathe('glass', [(.035, 0), (.05, .05), (.03, .12), (0, .12)], (x + v, h - q + .05, z), 8, 1) for v in (-.65, -.3, .3, .65)]) for q in (.35, .85)]
PO = [(3.05, 14, 7.4), (3.05, 1.3, 7.4), (3.05, -10.9, 7.2), (3.05, -24, 7.4), (4.4, -40, 7.4), (6.5, -60, 7.4)]; [pole(*q) for q in PO]; PO2 = [(-3.6, 17, 7), (-4.4, 32, 7), (-5.6, 50, 7), (-7.5, 75, 7)]; [pole(*q) for q in PO2]
for L in (PO, PO2):
    for (x0, z0, h0), (x1, z1, h1) in zip(L, L[1:]):
        for v, q in ((-.65, .35), (.65, .35), (-.3, .85), (.3, .85)):
            P_ = [Vector((x0 + (x1 - x0) * i / 10 + v, h0 + (h1 - h0) * i / 10 - q + .17 - 2.2 * (i / 10) * (1 - i / 10), z0 + (z1 - z0) * i / 10)) for i in range(11)]
            for a, b in zip(P_, P_[1:]): d = b - a; box('black', (.018, .018, d.length + .01), (a + b) / 2, (-math.atan2(d.y, math.hypot(d.x, d.z)) * (1 if d.z > 0 else -1), math.atan2(d.x, d.z) if d.z > 0 else math.atan2(-d.x, -d.z), 0))
def bale(x, y, z, a): box('hay', (.95, .46, .5), (x, y + .23, z), (0, a, 0)); [box('brown', (.03, .475, .515), (x + math.cos(a) * q, y + .23, z - math.sin(a) * q), (0, a, 0)) for q in (-.25, .25)]; [tuft('hay', x + R.uniform(-.5, .5), z + R.uniform(-.35, .35), .1, 5, y) for _ in range(6)]
for q in ((3.45, 0, 3.3, .2), (3.5, .46, 3.25, .5), (3.4, 0, -18.6, .3), (-3.5, 0, -12.4, 1.2), (-3.55, .46, -12.5, .9), (-3.5, 0, 7.6, .4)): bale(*q)
for side, z, y, w in ((-1, 3.9, 1.75, .38), (-1, -4.6, 1.8, .34), (-1, -8.9, 1.7, .4), (1, .6, 1.8, .36), (1, -3.1, 1.7, .4), (1, -11.72, 1.8, .36), (1, -14.0, 1.75, .4)): box('paper', (.012, w * 1.35, w), (side * 5.83, y, z), (R.uniform(-.06, .06), 0, 0), 1); box('black', (.014, w * .09, w * .75), (side * 5.826, y + w * .52, z), tint=1); box('black', (.014, w * .5, w * .45), (side * 5.826, y + w * .08, z), tint=1); box('black', (.014, w * .07, w * .6), (side * 5.826, y - w * .42, z), tint=1)
def fence(x0, z0, x1, z1):
    n = max(1, round(math.hypot(x1 - x0, z1 - z0) / 2)); a = math.atan2(x1 - x0, z1 - z0)
    for i in range(n + 1): box('beam', (.14, 1.35, .14), (x0 + (x1 - x0) * i / n, .6, z0 + (z1 - z0) * i / n), (R.uniform(-.06, .06), .3, R.uniform(-.06, .06)))
    for i in range(n): [box('grey', (.05, .13, math.hypot(x1 - x0, z1 - z0) / n + .1), (x0 + (x1 - x0) * (i + .5) / n, y + R.uniform(-.03, .03), z0 + (z1 - z0) * (i + .5) / n), (R.uniform(-.04, .04), a, 0)) for y in (.55, 1.05)]
fence(-3.2, 13.6, -6.5, 30); fence(2.9, 16, 5.6, 36); fence(3.3, -27, 4.6, -37); fence(-3.4, -27, -5.5, -38)
def cactus(x, z, h, k=1):
    def tube(P, r): [lathe('cactus', [(r, 0), (r, (Vector(b) - Vector(a)).length)], a, 12, 1, tuple((Matrix(((1, 0, 0), (0, 1, 0), (0, 0, 1))) @ Vector((0, 1, 0)).rotation_difference(Vector(b) - Vector(a)).to_matrix()).to_euler('XYZ'))) for a, b in zip(P, P[1:])]
    r = .17 * k; lathe('cactus', [(r * .85, 0), (r, h * .3), (r, h * .9), (r * .7, h * .97), (0, h)], (x, -.1, z), 14, 1)
    for s_, y, l, u in ((-1, h * .42, .42, h * .32), (1, h * .55, .38, h * .25)): box('cactus', (l * k, r * 1.3, r * 1.3), (x + s_ * l * k * .5, y, z), tint=1); lathe('cactus', [(r * .7, -.06), (r * .72, u * .85), (r * .5, u * .96), (0, u)], (x + s_ * l * k, y, z), 12, 1)
for q in ((-2.9, 21, 3.4), (3.7, 26, 2.8), (-7, 44, 4.2, 1.3), (8, 52, 4, 1.3), (1.8, 62, 3.6, 1.2), (-4.2, -31, 3.2), (6.2, -34, 3.6)): cactus(*q)
inside_ = lambda x, z: -24.5 < z < 13 and abs(x) > 4.0
for _ in range(420):
    x = R.choice((-1, 1)) * R.triangular(.9, 4.2, 3.6); z = R.uniform(-33, 12)
    if inside_(x, z) or (abs(x) < 2.3 and R.random() < .75): continue
    tuft('grass', x, z, R.uniform(.07, .17) if abs(x) < 2.4 else R.uniform(.14, .42), R.randint(9, 20), hgt(x, z) - .01)
for _ in range(900): z = R.choice((R.uniform(12.5, 60), R.uniform(-90, -28))); x = R.uniform(-1, 1) * (4 + abs(z) * .32); (abs(x) > 1.9) and tuft('grass', x, z, R.uniform(.2, .6), R.randint(8, 14), -.1, .22)
for _ in range(520): x, z = R.gauss(0, 2.3), R.uniform(-32, 11); inside_(x, z) or stone('stone', x, z, R.choice((.014, .02, .03, .045, .07 if abs(x) > 1.5 else .02)) * R.uniform(.7, 1.3), hgt(x, z))
for _ in range(170): z = R.choice((R.uniform(12.5, 60), R.uniform(-90, -28))); x = R.uniform(-1, 1) * (4 + abs(z) * .32); stone('stone', x, z, R.uniform(.06, .42) if abs(x) > 2 else .05, -.1)
for _ in range(46): x, z = R.choice((-1, 1)) * R.uniform(1.4, 3.9), R.uniform(-22, 10); box('dirt', (R.uniform(.05, .11), .02, R.uniform(.2, .7)), (x, hgt(x, z) + .02, z), (R.uniform(-.1, .1), R.uniform(0, 3), 0))
for v in (-2.112, 2.112): [box('bar', (.045, 1.72, .045), (5.93, 1.78, -12.9 + v - .56 + i * .224), tint=1) for i in range(6)]; [box('bar', (.03, .06, 1.42), (5.93, y, -12.9 + v), tint=1) for y in (1.05, 2.5)]
box('brown', (.08, 3.7, 6.5), (8.6, 1.9, -12.9), tint=.9); box('deck', (2.8, .05, 6.5), (7.3, .28, -12.9), tint=.8); box('beam', (2.8, .05, 6.5), (7.3, 3.75, -12.9), tint=.6); [box('grey', (.03, .18, 6.4), (8.54, y, -12.9), tint=1.1) for y in (1.1, 2.5)]; lantern(7.9, 2.75, -11.75); lantern(7.9, 2.75, -14.1)
ob = build('street'); extra = []
for name, p, at, side, L in SIGNS:                                        # painted signs, each its own picture
    me = bpy.data.meshes.new('sign'); x, y, z = at; e = L / 2; hh = e * .25; c = [(x, y - hh, z - e * side * -1), (x, y - hh, z + e * side * -1), (x, y + hh, z + e * side * -1), (x, y + hh, z - e * side * -1)]; me.from_pydata([B(*q) for q in c], [], [(0, 1, 2, 3)]); me.uv_layers.new(name='UVMap').data.foreach_set('uv', [1, 0, 0, 0, 0, 1, 1, 1]); mt = bpy.data.materials.new('sign'); mt.use_nodes = True; im = mt.node_tree.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath(p)); mt.node_tree.links.new(im.outputs[0], mt.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(mt); o = bpy.data.objects.new('sign', me); bpy.context.collection.objects.link(o); extra.append(o)
SUN = (.17, .215, -1)
if not os.path.exists(os.environ.get('SKY', f'{OUT}/sky.hdr')): from skypaint import paint; paint(f'{OUT}/sky.hdr', SUN)
skypic(os.environ.get('SKY', f'{OUT}/sky.hdr'), .50); sun(SUN, (1, .50, .20), 6.5, .9); sun((.8, .45, .4), (1, .62, .38), 1.1, 25); bpy.context.scene.view_settings.exposure = .55; bpy.context.scene.view_settings.look = 'AgX - Punchy'
VIEWS = dict(duel=((.1, .42, 2.3), (.2, 2.55, -14), 62), hero=((1.8, 1.25, -3.6), (-3.6, 2.7, 1.2), 56), gang=((-.02, 1.3, .2), (.05, 1.65, -14), 60), row=((-.1, .42, .5), (-.05, 1.75, -2.7), 74), base=((.2, .95, -17), (.6, 2.6, -25.5), 62), bolt=((1.0, 4.5, -20.2), (-.7, 5.4, -24), 48), jail=((-2.6, 1.5, -14.6), (5.9, 1.6, -12.6), 60), sign=((-2.6, 2.5, -12.9), (5.9, 3.8, -12.9), 27), cell=((4.25, 1.55, -10.45), (5.9, 1.72, -10.8), 62), fly=((.2, 1.95, -4.2), (.55, 3.3, -25.5), 62), kid=((-.55, 1.55, -5.2), (.1, 1.5, 3), 60))
if {'jail', 'sign', 'cell'} & set(sys.argv): area((-1.5, 4.2, -9.5), (5.9, 1.6, -12.9), (3, 3), (1, .60, .34), 520); lamp((7.2, 2.9, -12.4), (1, .55, .24), 130, .2)        # these three are painted on their own: the house stands in the shadow
if os.environ.get('TOWN'): VIEWS['base'] = ((.2, .95, -17), (.6, 1.9, -25.5), 64)      # nothing high is left to see
NAME = 'town' if os.environ.get('TOWN') else 'street'; save([ob] + extra, NAME); plates(NAME, VIEWS, size=(1440, 2560), samples=26)
if 'env' in sys.argv: look(f'{OUT}/street_env.hdr', (0, 1.5, 0), 0, size=(512, 256), samples=48, pano=True)
