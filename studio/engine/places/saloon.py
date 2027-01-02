"""The saloon: run with Blender's python. PBR=<folder with the wood pictures> OUT=<folder> Q=.2 (quick) python saloon.py [look]"""
import sys; from kit import *
s = fresh(96)
material('wall', 'th_rough_wood', (1.0, .78, .6), 1.5); material('beam', 'th_rough_wood', (.62, .45, .33), 1.3); material('floor', 'th_weathered_brown_planks', (.95, .8, .68), 2.6, 'u', shine=.3); material('green', 'th_green_rough_planks', (.75, .82, .68), 1.5, 'u'); material('bar', 'th_wood_table_001', (1.9, 1.5, 1.25), 1.6, shine=.75, bump=.5); material('worn', 'th_wood_table_worn', (1.05, .9, .8), 1.4, shine=.45, bump=.6); material('roof', 'th_brown_planks_003', (.72, .58, .48), 2.2); material('plank', 'th_wood_planks_dirt', (.85, .75, .68), 2.); material('iron', 'acg_rust_002', (.28, .27, .28), 1.)
plain('dark', (.03, .03, .035), .4, .8); plain('flame', (1, .55, .18), .5, glow=26); plain('clear', (.92, .97, .95), .03, glass=1); plain('brass', (.75, .5, .2), .25, 1); plain('paper', (.75, .68, .52), .8); plain('mirror', (.75, .78, .76), .06, 1)
GL = {'g1': (.05, .22, .06), 'g2': (.45, .14, .02), 'g3': (.55, .38, .1), 'g4': (.05, .12, .3), 'g5': (.4, .03, .03)}; [plain(k, tuple(v ** .5 for v in c), .06, glass=.9) for k, c in GL.items()]
W, Z0, Z1, H = 6., -8., 7., 3.9                                     # half the width, back, front, height of the walls
WIN = [(-4.6, 1.15, 1.05, 2.6), (-.9, 1.15, 1.05, 2.6), (3.2, 1.15, 1.05, 2.6)]                                 # windows of the right wall: middle z, width, foot, top
quad('floor', [(-W, 0, Z1 + .2), (W, 0, Z1 + .2), (W, 0, Z0), (-W, 0, Z0)], [(a / 2.6, b / 2.6) for a, b in ((Z1, -W), (Z1, W), (Z0, W), (Z0, -W))], 1.)
# ---- walls: one board next to the other, never quite straight, with cracks for the sun
def wall(x0, x1, put, holes=(), top=lambda a: H, crack=.10):
    a = x0
    while a < x1:
        w = R.uniform(.19, .30); g = R.choice([.004, .006, .008, .012]) if R.random() > crack else R.uniform(.02, .034); m = a + w / 2; lo, hi = R.uniform(0, .02), top(m) + R.uniform(-.02, .1); hs = [h for h in holes if h[0] - h[1] / 2 - w * .3 < m < h[0] + h[1] / 2 + w * .3]; segs = [(lo, hi)] if not hs else [(lo, hs[0][2]), (hs[0][3], hi)]
        for p, q in segs:
            if q - p > .05: put(m, w, (p + q) / 2, q - p, R.uniform(-.012, .012))
        a += w + g
gable = lambda half: (lambda a: H + .08 + max(0, half - abs(a)) * .62)
wall(Z0, Z1, lambda m, w, y, h, d: box('wall', (.05, h, w), (W + d, y, m), (R.uniform(-.004, .004), 0, 0)), WIN)
wall(Z0, Z1, lambda m, w, y, h, d: box('wall', (.05, h, w), (-W + d, y, m), (R.uniform(-.004, .004), 0, 0)), crack=.03)
wall(-W, W, lambda m, w, y, h, d: box('wall', (w, h, .05), (m, y, Z0 + d), (0, 0, R.uniform(-.004, .004))), [(0, 1.0, 3.1, 4.5)], gable(W), .05)
DOOR = (.0, 2.1, -1, 2.75); wall(-W, W, lambda m, w, y, h, d: box('wall', (w, h, .05), (m, y, Z1 + d), (0, 0, R.uniform(-.004, .004))), [DOOR, (-3.6, 1.9, .95, 2.5), (3.6, 1.9, .95, 2.5)], gable(W))
# frames, window bars, skirting of green boards
def frame(at, w, lo, hi, ax, bars=True):
    def b(s, p): box('beam', s if ax == 'x' else s[::-1], p if ax == 'x' else p, tint=.9)
    x, z = at; t = .13; mk = lambda along, y, la, ly: box('beam', (la, ly, .14) if ax == 'x' else (.14, ly, la), (x + along, y, z) if ax == 'x' else (x, y, z + along), tint=.95)
    for q in (-1, 1): mk(q * (w / 2 + t / 2), (lo + hi) / 2, t, hi - lo + .26)
    mk(0, hi + t / 2, w + .1, t)
    if lo > .3: mk(0, lo - t / 2, w + .45, t)
    if bars: mk(0, (lo + hi) / 2, .05, hi - lo); mk(0, lo + (hi - lo) * .52, w, .05)
for z, w, lo, hi in WIN: frame((W - .03, z), w, lo, hi, 'z')
for x in (-3.6, 3.6): frame((x, Z1 - .03), 1.9, .95, 2.5, 'x')
frame((0, Z1 - .03), 2.1, 0, 2.75, 'x', False); frame((0, Z0 + .05), 1.0, 3.1, 4.5, 'x')
for side in (-1, 1): box('green', (.03, 1.0, Z1 - Z0), (side * (W - .045), .5, (Z0 + Z1) / 2), tint=1); box('beam', (.09, .09, Z1 - Z0), (side * (W - .07), 1.03, (Z0 + Z1) / 2), tint=1.1)
box('green', (2 * W, 1.0, .03), (0, .5, Z0 + .045), tint=1); box('beam', (2 * W, .09, .09), (0, 1.03, Z0 + .07), tint=1.1)
for s1 in (-1, 1): box('green', (W - 1.25, 1.0, .03), (s1 * (W + 1.2) / 2, .5, Z1 - .045), tint=1); box('beam', (W - 1.25, .09, .09), (s1 * (W + 1.2) / 2, 1.03, Z1 - .07), tint=1.1)
# ---- roof: beams, trusses, boards with cracks
SL = math.atan(.62); LEN = W / math.cos(SL) + .35
for side in (-1, 1):
    y = -.15
    while y < LEN:
        w = R.uniform(.2, .3); d = y + w / 2; x = side * (W + .2 - d * math.cos(SL)); box('roof', (w, .03, Z1 - Z0 + .5), (x, H + .0 + d * math.sin(SL), (Z0 + Z1) / 2), (0, 0, -side * SL * 1)); y += w + (R.uniform(.018, .03) if R.random() < .22 else .004)
for z in [Z0 + .25 + i * 2.05 for i in range(8)]:
    if z > Z1: break
    box('beam', (2 * W, .22, .18), (0, H - .05, z)); box('beam', (.17, W * .62 - .2, .17), (0, H + W * .31, z))
    for side in (-1, 1): box('beam', (LEN, .19, .15), (side * W / 2, H + W * .31 - .1, z), (0, 0, -side * SL)); box('beam', (2.3, .13, .12), (side * 1.25, H + .95, z), (0, 0, side * .85)); box('beam', (.2, H, .2), (side * (W - .12), H / 2, z)); box('beam', (1.2, .13, .13), (side * (W - .55), H - .5, z), (0, 0, side * .8))
# ---- gallery at the back with railing, posts and stairs
GY, GZ = 2.75, -5.1; box('plank', (2 * W, .1, GZ - Z0), (0, GY, (GZ + Z0) / 2), tint=1); box('beam', (2 * W, .26, .16), (0, GY - .14, GZ))
for x in (-5.7, -3, 0, 3, 5.0): box('beam', (.18, GY, .18), (x, GY / 2, GZ)); [box('beam', (.9, .1, .1), (x + q * .33, GY - .48, GZ), (0, 0, q * .85)) for q in (-1, 1)]
box('bar', (2 * W - 1.1, .08, .13), (-.5, GY + .98, GZ), tint=1); x = -W + .1
while x < W - 1.1: lathe('bar', [(.022, 0), (.035, .1), (.02, .2), (.036, .42), (.02, .7), (.03, .84), (.02, .95)], (x, GY + .04, GZ), 8); x += .21
for i in range(13): y = GY * (i + 1) / 14; z = -1.3 - i * .29; box('plank', (1.15, .05, .33), (5.35, y, z)); box('green', (1.1, .19, .025), (5.35, y - .11, z + .15), tint=.9)
box('beam', (.07, .26, 4.7), (4.78, GY / 2 - .02, -3.15), (math.atan2(GY, 4.06), 0, 0))
for i in range(0, 13, 1): lathe('bar', [(.02, 0), (.033, .2), (.018, .45), (.02, .88)], (4.8, GY * (i + 1) / 14, -1.3 - i * .29), 8)
box('bar', (.1, .08, 4.9), (4.8, GY / 2 + .98, -3.1), (math.atan2(GY, 4.06), 0, 0), tint=1)
# ---- the bar along the left wall, shelves behind it
BX, BZ0, BZ1 = -3.5, -4.2, 3.4; L = BZ1 - BZ0; zc = (BZ0 + BZ1) / 2
box('bar', (.95, .075, L + .2), (BX - .1, 1.13, zc), tint=1.15); box('bar', (.06, .1, L + .24), (BX + .36, 1.1, zc), tint=1.0); box('green', (.05, .98, L), (BX + .2, .55, zc), tint=.95); box('bar', (.1, .14, L + .05), (BX + .24, .07, zc), tint=.8); box('bar', (.1, .1, L + .05), (BX + .24, 1.02, zc), tint=.9)
for i in range(9): z = BZ0 + .1 + i * (L - .2) / 8; box('bar', (.1, .95, .12), (BX + .25, .56, z), tint=1); box('bar', (.07, .16, .2), (BX + .28, .95, z), tint=1.1)
for z in (BZ0, BZ1): box('green', (.75, .98, .05), (BX - .15, .55, z), tint=.95)
for y in (.35, .72): box('worn', (.5, .03, L), (BX - .2, y, zc))
SX = -W + .22
for y in (1.25, 1.72, 2.2, 2.68): box('bar', (.34, .045, 6.4), (SX, y, -.4), tint=.9)
for z in (-3.6, -2.0, 1.2, 2.8): box('bar', (.38, 1.75, .09), (SX, 1.98, z), tint=.95)
box('bar', (.44, .14, 6.7), (SX, 2.9, -.4), tint=1); box('worn', (.42, 1.2, 6.5), (SX, .6, -.4), tint=.85)
for z in (-2.9, .4, 3.0, 4.6):       # barrels
    if z in (-2.9,): continue
for (x, z, k) in ((-5.3, 5.3, 1), (-4.5, 5.95, .92), (5.35, 5.9, 1), (5.3, .9, .95), (2.9, 6.3, .9)): lathe('worn', [(.0, 0), (.27 * k, 0), (.335 * k, .2), (.355 * k, .44), (.335 * k, .7), (.28 * k, .9), (.25 * k, .9), (.25 * k, .86), (0, .86)], (x, 0, z), 22); [lathe('iron', [(r * k, y), (r * k + .008, y), (r * k + .008, y + .05), (r * k, y + .05)], (x, 0, z), 22, 1) for r, y in ((.318, .12), (.356, .36), (.35, .52), (.305, .76))]
# ---- tables and chairs
def table(x, z, r=.72): lathe('worn', [(0, .76), (r, .76), (r, .71), (r * .9, .69), (0, .69)], (x, 0, z), 64, 1.15); lathe('bar', [(.0, .02), (.3, .02), (.3, .06), (.08, .12), (.06, .3), (.1, .42), (.06, .55), (.13, .69)], (x, 0, z), 28, .9)
def chair(x, z, a, fall=0):
    C, N = math.cos(a), math.sin(a); E = Euler((0, a, 0)).to_matrix() @ Euler((fall, 0, 0)).to_matrix(); eu = E.to_euler('XYZ'); up = .22 if fall else 0; k = R.uniform(.75, 1.05)
    def p(sz, at): box('plank', sz, E @ Vector(at) + Vector((x, up, z)), eu, tint=k)
    p((.42, .04, .42), (0, .46, 0)); [p((.045, .46, .045), (q * .18, .23, .18)) for q in (-1, 1)]; [p((.045, 1.0, .045), (q * .18, .5, -.19)) for q in (-1, 1)]; [p((.4, .07, .025), (0, y, -.19)) for y in (.95, .78, .62)]; p((.36, .03, .03), (0, .2, .18)); p((.03, .03, .36), (.18, .26, 0)); p((.03, .03, .36), (-.18, .26, 0))
for (x, z, r) in ((2.35, -2.5, .85), (2.9, 1.9, .7), (-.4, -4.0, .65), (2.6, 4.9, .62)): table(x, z, r)
for (x, z, a) in ((2.2, 2.35, 2.4), (3.6, 1.5, -1.1), (2.9, 2.85, 3.1), (-1.0, -3.5, 1.9), (-.3, -4.9, .1), (.4, -3.7, -2.0), (2.1, 5.5, 2.5), (3.4, 4.7, -1.7), (1.2, -3.5, .9), (3.75, -2.9, -1.3)): chair(x, z, a)
chair(.9, 1.1, .8, 1.52)
# ---- lamps: a wagon wheel on chains, oil lamps on the posts
WH = (.4, 2.95, .2)
for i in range(24): a = i * math.pi / 12; box('worn', (.07, .1, .19), (WH[0] + math.sin(a) * .7, WH[1], WH[2] + math.cos(a) * .7), (0, a + math.pi / 2, 0), tint=.8)
for i in range(4): box('worn', (1.36, .05, .05), (WH[0], WH[1], WH[2]), (0, i * math.pi / 4, 0), tint=.85)
lathe('iron', [(.0, -.1), (.1, -.1), (.1, .1), (0, .1)], WH, 14, 1); box('iron', (.03, 1.6, .03), (WH[0], WH[1] + .9, WH[2]), tint=1)
LAMPS = [(WH[0] + math.sin(a) * .7, WH[1] + .14, WH[2] + math.cos(a) * .7) for a in (.4, 1.66, 2.9, 4.17, 5.43)]; [lathe('iron', [(.045, -.08), (.05, -.05), (.02, -.04), (.02, 0)], p, 10, 1) for p in LAMPS]
WL = [(-W + .55, 2.35, 3.7), (-3.0, 2.15, GZ + .22), (3.0, 2.15, GZ + .22), (W - .3, 2.2, 1.2)]; [lathe('iron', [(.06, -.16), (.075, -.12), (.07, -.02), (.03, 0)], p, 12, 1) for p in WL]
# ---- upright piano under the gallery
box('plank', (1.5, 1.3, .55), (-2.6, .65, -7.3), tint=.5); box('bar', (1.5, .08, .3), (-2.6, .74, -6.95), tint=.7); box('worn', (1.4, .02, .2), (-2.6, .79, -6.95), tint=1.6)
# ---- bottles, glasses, mirror, flames, pictures
box('mirror', (.03, 1.25, 1.35), (-W + .07, 2.05, -.4), tint=1); box('bar', (.07, 1.4, .1), (-W + .1, 2.05, -1.12)); box('bar', (.07, 1.4, .1), (-W + .1, 2.05, .32))
for y in (1.275, 1.745, 2.225):
    z = -3.45
    while z < 2.7:
        if abs(z + .4) < .78 and y < 2.2 or min(abs(z - q) for q in (-3.6, -2.0, 1.2, 2.8)) < .11: z += .07; continue
        g = R.choice(list(GL)); r = R.uniform(.032, .046); h = R.uniform(.24, .33); lathe(g, [(0, 0), (r, 0), (r, h * .58), (r * .34, h * .75), (r * .34, h * .97), (r * .42, h), (0, h)], (SX + R.uniform(-.05, .06), y, z), 14, 1)
        if R.random() < .7: lathe('paper', [(r * 1.02, h * .16), (r * 1.02, h * .42)], (SX, y, z), 14, 1) if False else None
        z += r * 2 + R.uniform(.012, .09)
for (x, z) in ((-3.75, -2.6), (-3.55, -2.3), (-3.72, -1.9), (-3.85, 2.9), (-3.7, 3.05)): lathe('clear', [(0, .005), (.033, .005), (.04, .12), (.037, .12), (.03, .015), (0, .015)], (x, 1.168, z), 16, 1)
for (x, z, g) in ((-3.8, -3.3, 'g2'), (-3.9, -1.2, 'g1'), (2.1, -2.75, 'g2'), (2.75, -2.1, 'g1'), (3.1, 1.75, 'g3')): y = 1.168 if x < 0 else .76; lathe(g, [(0, 0), (.043, 0), (.043, .17), (.015, .22), (.015, .29), (.02, .3), (0, .3)], (x, y, z), 16, 1)
for p in LAMPS + WL: lathe('flame', [(0, 0), (.016, .02), (.02, .045), (.011, .08), (0, .115)], (p[0], p[1] + .005, p[2]), 8, 1)
for p in WL: lathe('clear', [(.05, 0), (.062, .07), (.035, .17), (.032, .22)], p, 14, 1)
for (z, y, w, h) in ((-5.8, 1.9, .5, .7), (-.1 + 4.2, 1.9, .55, .4)): box('bar', (.05, h, w), (W - .05, y, z)); box('paper', (.055, h - .1, w - .1), (W - .052, y, z))
ob = build('saloon')
air((.72, .82, 1.0), 1.7); sun((.62, .66, .50), (1, .76, .46), 46, .55)
for z, w, lo, hi in WIN: area((W + .12, (lo + hi) / 2, z), (0, .9, z), (w, hi - lo), (.9, .92, 1.0), 120)
area((0, 1.5, Z1 + .25), (0, 1.0, 0), (2.0, 2.6), (1, .82, .56), 110)
for p in LAMPS: lamp((p[0], p[1] + .06, p[2]), (1, .56, .22), 48)
for p in WL: lamp((p[0], p[1] + .1, p[2]), (1, .56, .22), 90)
VIEWS = dict(door=((.35, 1.0, 1.9), (-.05, 1.75, 7), 62), bar=((-3.0, 1.6, 3.2), (-3.3, 1.35, -1.2), 62), table=((.75, 1.35, .55), (2.45, 1.45, -3), 56), face=((-.95, 1.6, .15), (-5.9, 1.72, .75), 50))
save([ob], 'saloon'); plates('saloon', VIEWS)
if 'env' in sys.argv: look(f'{OUT}/saloon_env.hdr', (-2.2, 1.5, 1.0), 0, size=(512, 256), samples=64, pano=True)
