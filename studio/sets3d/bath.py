# ENV_BATH_v01: the small bathroom at home at night in Laughed At, seen from the dark hall through the open door; and the hall with the door shut.
#   python bath.py <out folder> <scale 0..1> <samples> <open | shut>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rooms import *
OUT, SC, SPP, CAM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else 'open'; s = reset()
CAMS = dict(open=((.55, -3.15, 1.38), (.0, 1.2, 1.18), 36), shut=((.55, -3.15, 1.38), (.12, 1.2, 1.14), 40))
white = painted('white', '#f6eddc', '#b98d62', 2, .1); tile = plain('tile', '#8fd0cc', .2, .05, .04); tile2 = plain('tile2', '#f2f6ee', .2, .03, .03); por = plain('por', '#fbfaf4', .15); brass = plain('brass', '#d9a24e', .25); yl = plain('yl', '#f2b93a', .7); red = plain('red', '#d9452f', .5); blue = plain('blue', '#3f74b5', .5); dk = plain('dk', '#453f5c', .5); wallp = plain('wallp', '#9a86b4', .85, .04, .06); boards = wood('boards', '#6b3f24', '#8c5632', '#ab7345', 1, .1); steel = plain('steel', '#c3c8d2', .2); fug = plain('fug', '#5f9a98', .8)
Y1 = 1.75; X = 1.45; H = 2.6; D0, D1, DH = -.52, .52, 2.08   # the door opening in the wall y = 0
# hall: wallpaper, boards, skirting, a narrow rug, two pictures
for a, b in ((-3, D0), (D1, 3)): box((a + b) / 2, .0, H / 2, b - a, .12, H, wallp, 0); box((a + b) / 2, -.07, .09, b - a, .03, .18, white, .01)
box(0, 0, (DH + H) / 2, D1 - D0, .12, H - DH, wallp, 0); [box(x, -.07, H / 2, .035, .006, H, plain('strp', '#a694c2', .85), 0) for x in np.arange(-2.95, 3, .26) if not D0 - .1 < x < D1 + .1]
for q in (D0 - .04, D1 + .04): box(q, -.02, DH / 2, .11, .20, DH, white, .012)
box(0, -.02, DH + .05, D1 - D0 + .2, .20, .11, white, .012); [box(-2.9 + i * .145, -2, -.02, .14, 4, .04, boards, .004) for i in range(41)]; box(.1, -1.0, .008, 2.6, .85, .016, plain('rug', '#b5455a', .9), .006); box(.1, -1.0, .012, 2.4, .68, .016, plain('rug2', '#e0a25a', .9), .006)
for x, z, c in ((1.15, 1.62, '#f2c98a'), (1.62, 1.50, '#9fd0e8')): box(x, -.075, z, .36, .03, .44, dk, .01); box(x, -.092, z, .29, .01, .37, plain('p%f' % x, c, .7), 0)
if CAM == 'shut': box(0, .0, DH / 2 + .01, D1 - D0, .05, DH - .03, white, .01); [box(a, -.03, z, .36, .02, h, plain('pan', '#e6dac2', .6), .012) for a in (-.24, .24) for z, h in ((.55, .78), (1.48, .88))]; lathe([(0, .07), (.032, .065), (.04, .04), (.014, .02), (.02, 0)], brass, (D1 - .09, -.03, 1.02), 24, (math.pi / 2, 0, 0)); box(0, .02, .006, D1 - D0, .3, .012, glow('slit', '#ffd88a', 6), 0)
else: box(D0 - .02, .50, DH / 2, .05, .96, DH - .04, white, .01)
# the bathroom: floor in a checker, tiles to the shoulder, basin, round mirror with a lamp, shelf, towel, tub with a curtain
for i in range(12):
    for j in range(8): box(-X + .12 + i * .243, .10 + j * .243, -.01, .235, .235, .02, tile2 if (i + j) % 2 else tile, .004)
box(0, Y1 + .05, H / 2, 2 * X, .1, H, plain('bw', '#f4dcb0', .8, .03, .04), 0); [box(q * (X + .05), .9, H / 2, .1, 1.9, H, plain('bw2', '#f4dcb0', .8, .03, .04), 0) for q in (-1, 1)]; box(0, .9, H + .05, 2 * X, 1.9, .1, white, 0)
for i in range(19):
    for j in range(9): box(-X + .08 + i * .153, Y1 - .006, .08 + j * .153, .147, .02, .147, tile, .006)
box(0, Y1 - .01, 1.44, 2 * X, .05, .045, tile2, .01)
lathe([(0, 0), (.10, 0), (.07, .1), (.055, .5), (.09, .68), (0, .68)], por, (0, Y1 - .26, 0), 32); o = lathe([(0, .02), (.10, .03), (.24, .12), (.30, .20), (.315, .20), (.27, .09), (.12, -.01), (0, -.02)], por, (0, Y1 - .28, .66), 48); tube([(0, Y1 - .05, .86), (0, Y1 - .05, 1.0), (0, Y1 - .12, 1.05), (0, Y1 - .20, 1.02), (0, Y1 - .205, .97)], .016, brass, 12); [lathe([(0, 0), (.03, 0), (.026, .04), (0, .04)], brass, (q * .10, Y1 - .06, .87), 16) for q in (-1, 1)]
mir = bpy.data.materials.new('mir'); mir.use_nodes = True; b_ = next(n for n in mir.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b_.inputs['Base Color'].default_value = (.60, .74, .80, 1); b_.inputs['Metallic'].default_value = 1; b_.inputs['Roughness'].default_value = .22
lathe([(0, .0), (.30, .0)], mir, (0, Y1 - .045, 1.62), 64, (math.pi / 2, 0, 0)); lathe([(.295, 0), (.30, .03), (.34, .03), (.345, 0)], brass, (0, Y1 - .03, 1.62), 64, (math.pi / 2, 0, 0))
g = glow('bulb', '#ffe2a6', 9); [(lathe([(0, .07), (.05, .05), (.062, 0), (.04, -.05), (0, -.06)], g, (q * .46, Y1 - .12, 1.72), 24), box(q * .46, Y1 - .05, 1.63, .05, .08, .05, brass, .01)) for q in (-1, 1)]
box(0, Y1 - .09, 1.20, .62, .14, .02, boards, .005); lathe([(0, 0), (.035, 0), (.04, .1), (.034, .1), (.03, .01)], blue, (.2, Y1 - .09, 1.21), 20); [rod_ for rod_ in (tube([(.2 + a * .2, Y1 - .09, 1.24), (.2 + a, Y1 - .09, 1.38)], .006, m, 8) for a, m in ((.03, red), (-.025, yl)))]; lathe([(0, 0), (.03, 0), (.03, .09), (.012, .11), (.012, .14), (0, .14)], red, (-.2, Y1 - .09, 1.21), 18)
lathe([(.07, 0), (.085, .008), (.10, 0), (.085, -.008), (.07, 0)], brass, (.86, Y1 - .05, 1.34), 28, (math.pi / 2, 0, 0)); box(.86, Y1 - .07, 1.02, .30, .05, .56, yl, .02); box(.86, Y1 - .098, .86, .30, .01, .04, red, .003)
box(-1.02, .95, .28, .74, 1.55, .56, por, .09); box(-1.02, .95, .575, .78, 1.60, .05, por, .025)
for k in range(13): box(-.66 + .018 * math.sin(k * 1.9), .22 + k * .052, 1.32, .035, .060, 1.42, plain('cur%d' % (k % 2), ('#e8735a', '#f5b49a')[k % 2], .7), .016)
tube([(-.66, .1, 2.05), (-.66, Y1, 2.05)], .012, brass, 8)
world('#2a2f66', .30); SD = Vector((.3, -.8, .6)).normalized(); sn = sun(tuple(SD), '#8fa0ff', .25, 1.3)
if CAM == 'open': bulb((-.46, Y1 - .28, 1.74), '#ffd694', 15); bulb((.46, Y1 - .28, 1.74), '#ffd694', 15); lamp((0, .9, 2.5), (0, .9, 0), '#ffdba0', 26, .9); lamp((.4, .25, 1.3), (.5, -3, .4), '#ffce86', 26, .8)
lamp((-1.8, -2.6, 2.4), (0, 0, 1), '#a9a4ee', 30, 1.5); bulb((1.9, -1.3, 2.2), '#ffc27a', 16 if CAM == 'shut' else 8, .15)
finish(OUT, SC, SPP, CAMS[CAM], SD, sn, sat=1.08, exposure=1.25)
