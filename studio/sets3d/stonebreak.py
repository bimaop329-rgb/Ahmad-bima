# A stone floor that broke under a foot: every tile near the blow is cut along real cracks (cells of a random pattern, small in the middle, long rays outside),
# the pieces in the middle sink and tilt, some edges stand up, loose stones lie around. Used by arena.py, state broken. K = the middle (Blender: x, y), RAD = how far the cracks go.
import bpy, math, random
from mathutils import Vector, Euler
from kit import mesh, bev, plain, rock
K = (.02, .02); RAD = 1.75; q = random.Random(21); TAU = math.tau
# cells: rings of points round the blow, closer together in the middle; outside only a few, so that long cracks run out between them
PTS = [(K[0] + .05, K[1] - .04)]
for r, n in ((.17, 6), (.36, 9), (.62, 11), (1.0, 10), (1.55, 9), (2.6, 9)): PTS += [(K[0] + r * q.uniform(.84, 1.16) * math.cos(a), K[1] + r * q.uniform(.84, 1.16) * math.sin(a)) for a in [TAU * (i + q.uniform(-.28, .28)) / n + r * 3 for i in range(n)]]
def half(P, a, b):  # the part of polygon P that is nearer to point a than to b
    nx, ny = b[0] - a[0], b[1] - a[1]; c = (nx * (a[0] + b[0]) + ny * (a[1] + b[1])) / 2; f = [p[0] * nx + p[1] * ny - c for p in P]; O = []
    for i in range(len(P)):
        j = (i + 1) % len(P)
        if f[i] <= 0: O.append(P[i])
        if f[i] * f[j] < 0: t = f[i] / (f[i] - f[j]); O.append((P[i][0] + (P[j][0] - P[i][0]) * t, P[i][1] + (P[j][1] - P[i][1]) * t))
    return O
def rough(P, seed):  # broken edges are never straight: every long edge gets small corners
    w = random.Random(seed); O = []
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; l = math.dist(a, b); n = int(l / .11); O.append(a)
        for k in range(1, n): t = k / n; d = w.uniform(-.013, .013); O.append((a[0] + (b[0] - a[0]) * t - (b[1] - a[1]) / l * d, a[1] + (b[1] - a[1]) * t + (b[0] - a[0]) / l * d))
    return O
def slab(P, z, h, m, rot, gap):
    cx, cy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P); L = [(p[0] - cx, p[1] - cy) for p in P]; r = max(math.hypot(*p) for p in L); k = max(.5, 1 - gap / max(r, .01)); n = len(L)
    V = [(x * k, y * k, zz) for zz in (-h, 0) for x, y in L]; F = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    o = mesh(V, F, m); o.location = (cx, cy, z); o.rotation_euler = rot; return bev(o, .006, 1)
def smash(T, m):
    r0, r1, a0, a1, z = T; n = 8; A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]; P = [(r1 * math.cos(a), r1 * math.sin(a)) for a in A] + [(r0 * math.cos(a), r0 * math.sin(a)) for a in reversed(A)]
    if min(math.dist(p, K) for p in P + [((r0 + r1) / 2 * math.cos((a0 + a1) / 2), (r0 + r1) / 2 * math.sin((a0 + a1) / 2))]) > RAD: return False
    for i, c in enumerate(PTS):
        C = P
        for j, b in enumerate(PTS):
            if j != i and len(C) > 2: C = half(C, c, b)
        if len(C) < 3: continue
        area = abs(sum(C[k][0] * C[(k + 1) % len(C)][1] - C[(k + 1) % len(C)][0] * C[k][1] for k in range(len(C)))) / 2
        if area < .0006: continue
        cx, cy = sum(p[0] for p in C) / len(C), sum(p[1] for p in C) / len(C); d = math.dist((cx, cy), K); u = max(0, 1 - d / 1.25); ux, uy = (cx - K[0]) / max(d, .05), (cy - K[1]) / max(d, .05)
        t = (.34 * u ** 1.3) * q.uniform(.3, 1.25); lift = .045 * math.exp(-((d - .72) / .22) ** 2) * q.uniform(.1, 1.5); slab(rough(C, i * 31 + int(z * 1e5)), z - .15 * u ** 1.6 * q.uniform(.7, 1.2) + lift, .12, m, (uy * t + q.uniform(-.05, .05) * u, -ux * t + q.uniform(-.05, .05) * u, q.uniform(-.06, .06) * u), .004 + .012 * u)
    return True
def rubble(m):
    for i in range(120):  # sharp broken blocks and crumbs
        a = q.uniform(0, TAU); r = .15 + 1.35 * q.random() ** 1.3; s = .018 + .075 * q.random() ** 3.2; x, y = K[0] + r * math.cos(a), K[1] + r * math.sin(a); u = max(0, 1 - r / 1.25)
        V = [(sx * s * q.uniform(.5, 1), sy * s * q.uniform(.4, .9), sz * s * q.uniform(.35, .7)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]; o = mesh(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m); o.location = (x, y, s * .4 - .13 * u ** 1.6); o.rotation_euler = (q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, TAU)); bev(o, .003, 1)
