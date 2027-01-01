"""How the floor of the school breaks: one plan (tests/opening/floor.json), used by Blender (the broken edge, the beams below) and by the film (the pieces that fall), so that both fit.
   python3 floorbreak.py   writes the plan.   In a set file: broken(state, mats) builds the boards instead of whole ones. States: crack1 crack2 hole"""
import json, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = os.path.join(HERE, '../tests/opening/floor.json'); W, C, RAD = .24, (0, .5), 1.24
def plan(seed=7):
    q = random.Random(seed); out = []
    def cut(y, a):  # a torn edge: wood breaks in long fibres, a few of them much longer than the others
        n = 11; base = (q.random() - .5) * a * 1.4; e = []
        for i in range(n + 1): u = i / n - .5; f = q.random(); e.append([round(u * (W - .004), 4), round(y + base * u * 2 + a * ((f - .5) * .55 + (q.choice((-1, 1)) * q.uniform(.5, 1.3) if q.random() < .28 else 0)), 4)])
        return e
    for i in range(-5, 6):
        x = i * W; h = math.sqrt(max(.03, RAD ** 2 - x * x)) * .97; y0 = C[1] - h * q.uniform(.84, 1.14); y1 = C[1] + h * q.uniform(.84, 1.14); n = 4 if y1 - y0 > 1.9 else 3 if y1 - y0 > 1.2 else 2
        ys = [y0] + [y0 + (y1 - y0) * k / n + (q.random() - .5) * .26 for k in range(1, n)] + [y1]; out.append(dict(x=round(x, 3), cuts=[cut(y, .085 if k % n else .11) for k, y in enumerate(ys)], tilt=[[round(q.uniform(-1, 1), 3), round(q.uniform(-1, 1), 3)] for _ in range(n + 2)]))
    return out
def half(y): return max(abs(b['x']) for b in json.load(open(FILE)) if b['cuts'][0][5][1] < y < b['cuts'][-1][5][1]) + W / 2  # how far the hole reaches to the side at y
if __name__ == '__main__': json.dump(plan(), open(FILE, 'w')); print(len(plan()), 'boards')
def broken(state, x, y, L, mat, torn, kit):  # one whole board of the floor (y .. y + L): returns False if the break does not touch it
    b = next((b for b in json.load(open(FILE)) if abs(b['x'] - x) < .02), None)
    if not b or y > b['cuts'][-1][0][1] + .4 or y + L < b['cuts'][0][0][1] - .4: return False
    cuts = b['cuts']; n = len(cuts) - 1; w = W - .004; line = lambda Y: [[w * (i / 11 - .5), Y] for i in range(12)]; V, F, q = [], [], random.Random(int(x * 1000) + int(y * 977)); cy = y + L / 2; k_ = dict(crack1=.35, crack2=1, hole=1)[state]
    def piece(a, c, T):  # between two edges; T moves a point of the board
        m = len(V); P = a + c[::-1]; N = len(P); V.extend([T(px, py, -.0) for px, py in P] + [T(px, py, -.04) for px, py in P]); F.append(tuple(range(m, m + N))); F.append(tuple(range(m + 2 * N - 1, m + N - 1, -1))); F.extend([(m + (i + 1) % N, m + i, m + N + i, m + N + (i + 1) % N) for i in range(N)])
    def clip(a, lo): return [[p[0], max(p[1], lo)] for p in a]
    def top(a, hi): return [[p[0], min(p[1], hi)] for p in a]
    Y0, Y1 = y + .002, y + L - .002
    def put(a, c, T):
        mid = lambda e: sum(p[1] for p in e) / 12
        if mid(c) < Y0 + .01 or mid(a) > Y1 - .01: return
        piece(top(clip(a, Y0), Y1), top(clip(c, Y0), Y1), T)
    flat = lambda px, py, z: (px, py - cy, z)
    def bend(h, s, ang): return lambda px, py, z: (px, (h + s * (math.cos(ang) * max(0, s * (py - h)) + math.sin(ang) * z)) - cy, z * math.cos(ang) - math.sin(ang) * max(0, s * (py - h)))
    for side, e in ((1, cuts[0]), (-1, cuts[-1])):  # what stays: flat, and its last hand's breadth hangs down
        m = sum(p[1] for p in e) / 12; hg = m - side * q.uniform(.16, .30); ang = (q.uniform(.10, .42) if state == 'hole' else q.uniform(-.07, .03) * k_)
        if side > 0: put(line(-99), line(hg), flat); put(line(hg), e, bend(hg, 1, ang))
        else: put(line(hg), line(99), flat); put(e, line(hg), bend(hg, -1, ang))
    if state != 'hole':
        for k in range(n):
            a, c = cuts[k], cuts[k + 1]; m0 = (sum(p[1] for p in a) + sum(p[1] for p in c)) / 24; d = math.hypot(x - C[0], m0 - C[1]); sag = k_ * .075 * math.exp(-(d / .62) ** 2); tx, tz = b['tilt'][k]; tx *= .15 * k_ * (1 - .5 * d); tz *= .07 * k_; put(a, c, lambda px, py, z, m0=m0, sag=sag, tx=tx, tz=tz: (px * .985, py - cy, z - sag + (py - m0) * tx + px * tz * 2))
    if V: o = kit.mesh(V, F, mat); o.location = (x, cy, 0)
    for k, e in enumerate(cuts):  # splinters that stand up out of the torn edge
        if state == 'hole' and 0 < k < n: continue
        if not (Y0 < e[5][1] < Y1): continue
        d = math.hypot(x, e[5][1] - C[1]); s = -1 if k == n else 1
        for _ in range(int((9 if state == 'hole' else 7 * k_) * (1.2 - .5 * min(1, d)))):
            p = e[q.randrange(12)]; l = q.uniform(.04, .15) * (.6 + .4 * k_); u = q.uniform(-.5, .5); up = q.uniform(-.1, .55) if state != 'hole' else q.uniform(-.7, .25); s_ = s if state == 'hole' else q.choice((-1, 1)); r = q.uniform(.0025, .006); z0 = -.02 if state != 'hole' else -.05
            A = (x + p[0], p[1] - s_ * .03, z0); B = (A[0] + math.sin(u) * l, A[1] + s_ * math.cos(u) * math.cos(up) * l, z0 + math.sin(up) * l + (.02 if state != 'hole' else 0)); kit.mesh([(A[0] - r * 1.8, A[1], A[2]), (A[0] + r * 1.8, A[1], A[2]), (A[0], A[1], A[2] + r * 1.6), B], [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)], torn)
    return True
def below(state, kit, beam_, torn, black):  # what is under a floor: beams from wall to wall, then nothing
    q = random.Random(3); kit.mesh([(-9.6, -11, -7), (9.6, -11, -7), (9.6, 12.5, -7), (-9.6, 12.5, -7), (-9.6, -11, -.3), (9.6, -11, -.3), (9.6, 12.5, -.3), (-9.6, 12.5, -.3)], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], black)
    for k in range(-12, 13):
        y = C[1] + .24 + k * .52; d = abs(y - C[1]); kit.box(0, y, -.135, 19, .075, .17, beam_, .006) if state != 'hole' or d > RAD - .12 else None
        if state == 'hole' and d <= RAD - .12:
            for s in (-1, 1):
                g = math.sqrt(RAD ** 2 - d * d) * q.uniform(.45, .9); h = g + q.uniform(.4, .7); a = q.uniform(.10, .5); kit.box(s * (h + 9.5) / 2, y, -.135, 9.5 - h, .075, .17, beam_, .006); l = (h - g) * 1.15; kit.box(s * (h - math.cos(a) * l / 2), y, -.135 - math.sin(a) * l / 2, l, .072, .165, beam_, .006, (0, -s * a * -1, 0))
                ex, ez = h - math.cos(a) * l, -.135 - math.sin(a) * l
                for _ in range(9): u, v = q.uniform(-.03, .03), q.uniform(-.07, .07); L = q.uniform(.05, .2); r = q.uniform(.006, .014); kit.mesh([(s * (ex + .03), y + u - r, ez + v), (s * (ex + .03), y + u + r, ez + v), (s * (ex + .03), y + u, ez + v + r * 1.6), (s * (ex - L * math.cos(a)), y + u * 1.3, ez + v - L * math.sin(a))], [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)], torn)
