# The elephant of Laughed At, sculpted from soft shapes (the owner, 1 Jan 2027: "Make it more real, more realistic. It's too cartoony"). Needs numpy + scikit-image.
#   python elephant.py <out.bin>      -> positions, normals, bone weights, shade in the folds; read by tests/film/beasts.js. Metres, looks to +z, 2.55 m at the shoulder
import sys, json, struct, numpy as np
from skimage import measure
A = lambda *v: np.array(v, float)
def ell(p, c, r): q = (p - A(*c)) / A(*r); k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / A(*r), axis=-1); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def cone(p, a, b, r0, r1): a, b = A(*a), A(*b); d = b - a; h = np.clip(((p - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(p - a - h[..., None] * d, axis=-1) - (r0 + (r1 - r0) * h)
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * h * k / 6
def chain(p, P, k=.05):
    d = None
    for (a, r0), (b, r1) in zip(P, P[1:]): e = cone(p, a, b, r0, r1); d = e if d is None else smin(d, e, k)
    return d
TR = [((0, 1.98, 1.50), .255), ((0, 1.74, 1.74), .215), ((0, 1.47, 1.86), .178), ((0, 1.20, 1.91), .152), ((0, .95, 1.92), .131), ((0, .72, 1.91), .113), ((0, .51, 1.89), .098), ((0, .33, 1.87), .086), ((0, .19, 1.87), .078)]
NECK = (0, 2.0, .92)
def body(p):
    d = ell(p, (0, 1.72, .42), (.64, .74, .72)); d = smin(d, ell(p, (0, 1.56, -.18), (.70, .74, .85)), .30); d = smin(d, ell(p, (0, 1.68, -.74), (.60, .74, .58)), .30)
    d = smin(d, chain(p, [((0, 2.18, .55), .26), ((0, 2.22, .05), .22), ((0, 2.20, -.55), .24), ((0, 1.95, -1.10), .20)]), .22); return smin(d, cone(p, (0, 1.92, .75), (0, 2.02, 1.10), .50, .42), .24)
def leg(p, s, i):
    if i == 0: d = smin(ell(p, (s * .42, 1.45, .58), (.26, .48, .33)), chain(p, [((s * .42, 1.30, .58), .23), ((s * .42, .78, .60), .190), ((s * .42, .55, .57), .176), ((s * .42, .20, .58), .165)]), .12); f = (s * .42, .09, .62)
    else: d = smin(ell(p, (s * .38, 1.42, -.72), (.29, .52, .40)), chain(p, [((s * .40, 1.15, -.68), .25), ((s * .41, .76, -.58), .190), ((s * .41, .40, -.74), .145), ((s * .41, .20, -.74), .155)]), .12); f = (s * .41, .09, -.68)
    d = smin(d, ell(p, f, (.205, .13, .225)), .10); return np.maximum(d, -p[..., 1])
def head(p):
    d = ell(p, (0, 2.20, 1.18), (.40, .44, .40))
    for s in (-1, 1): d = smin(d, ell(p, (s * .135, 2.47, 1.13), (.22, .21, .26)), .14); d = smin(d, ell(p, (s * .24, 1.90, 1.24), (.19, .27, .26)), .16); d = smin(d, ell(p, (s * .255, 2.19, 1.42), (.10, .060, .13)), .10); d = smin(d, chain(p, [((s * .17, 1.86, 1.42), .115), ((s * .205, 1.66, 1.62), .088)]), .10)
    d = smin(d, chain(p, [((0, 1.66, 1.16), .17), ((0, 1.50, 1.46), .085), ((0, 1.47, 1.56), .05)]), .12)
    for s in (-1, 1): d = -smin(-d, ell(p, (s * .44, 2.34, 1.30), (.10, .13, .15)), .10)   # the hollow over the eye
    for s in (-1, 1): d = -smin(-d, ell(p, (s * .345, 2.085, 1.425), (.052, .050, .062)), .03)   # the place of the eye
    return d
def trunk(p):
    d = chain(p, TR, .06); y = p[..., 1]; u = np.clip((1.95 - y) / 1.7, 0, 1); ring = np.abs(np.sin(y * (62 + 20 * u))) ** .6   # folds all the way down
    d = d + .008 * (1 - ring) * np.clip((p[..., 2] - 1.6) * 6, 0, 1) * (y < 1.9); tip = ell(p, (0, .12, 1.93), (.045, .05, .05)); d = smin(d, tip, .04)
    for s in (-1, 1): d = np.maximum(d, -(np.linalg.norm(p - A(s * .030, .10, 1.875), axis=-1) - .024))
    return d
PARTS = [body, lambda p: leg(p, 1, 0), lambda p: leg(p, -1, 0), lambda p: leg(p, 1, 1), lambda p: leg(p, -1, 1), head, trunk]
def all_(p):
    d = [f(p) for f in PARTS]; b = d[0]
    for i in range(1, 5): b = smin(b, d[i], .13)
    h = smin(d[5], d[6], .13); return smin(b, h, .10)
H = .024; lo, hi = A(-.92, -.03, -1.5), A(.92, 2.85, 2.16); ax = [np.arange(lo[i], hi[i], H) for i in range(3)]; V = np.zeros([len(a) for a in ax], 'f4')
for i, x in enumerate(ax[0]): Y, Z = np.meshgrid(ax[1], ax[2], indexing='ij'); V[i] = all_(np.stack([np.full_like(Y, x), Y, Z], -1))
v, f, _, _ = measure.marching_cubes(V, 0, spacing=(H,) * 3); v += lo; f = f[:, ::-1]
grad = lambda p, e=.006: np.stack([all_(p + A(*(e if k == j else 0 for k in range(3)))) - all_(p - A(*(e if k == j else 0 for k in range(3)))) for j in range(3)], -1)
for _ in range(2): g = grad(v) / .012; l = np.maximum(np.linalg.norm(g, axis=-1), .3); v -= (all_(v) / l)[:, None] * g / l[:, None]
g = grad(v, .010); n = g / np.maximum(np.linalg.norm(g, axis=-1), 1e-9)[:, None]
if np.mean(np.einsum('ij,ij->i', np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), n[f[:, 0]])) < 0: f = f[:, ::-1]
ao = np.ones(len(v))
for h, w in ((.05, .9), (.12, .8), (.28, .65), (.55, .4)): ao *= 1 - w * np.clip(1 - all_(v + n * h) / h, 0, 1) * .55
ao *= .80 + .20 * np.clip(n[:, 1] * .5 + .75, 0, 1)
# bones: 0 body, 1 head, 2..9 trunk, 10..13 upper legs, 14..17 lower legs
d = np.stack([q(v) for q in PARTS], 1); W = np.zeros((len(v), 18)); sg = .045; k = np.exp(-np.clip(d - d.min(1, keepdims=True), 0, 9) / sg); k /= k.sum(1, keepdims=True); W[:, 0] = k[:, 0]; z = v[:, 2]; W[:, 1] = k[:, 5]
nk = np.clip((z - .72) / .42, 0, 1); nk = nk * nk * (3 - 2 * nk); m = k[:, 0] * (v[:, 1] > 1.25); W[:, 0] -= m * nk; W[:, 1] += m * nk
for i in range(4): y = v[:, 1]; lw = np.clip((.95 - y) / .30, 0, 1); lw = lw * lw * (3 - 2 * lw); up = np.clip((1.75 - y) / .55, 0, 1); up = up * up * (3 - 2 * up); W[:, 10 + i] = k[:, 1 + i] * up * (1 - lw); W[:, 14 + i] = k[:, 1 + i] * lw; W[:, 0] += k[:, 1 + i] * (1 - up)
J = np.array([q for q, _ in TR]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(J, axis=0), axis=1))]); s = np.zeros(len(v)); best = np.full(len(v), 9.)
for i in range(8): a, b = J[i], J[i + 1]; e = b - a; h = np.clip((v - a) @ e / (e @ e), 0, 1); q = np.linalg.norm(v - a - h[:, None] * e, axis=1); m = q < best; best[m] = q[m]; s[m] = (i + h[m])
on = np.clip(s / .9, 0, 1); W[:, 1] += k[:, 6] * (1 - on); i0 = np.clip(np.floor(s - .5).astype(int), 0, 7); fr = np.clip(s - .5 - i0, 0, 1); i1 = np.minimum(i0 + 1, 7); r = np.arange(len(v)); W[r, 2 + i0] += k[:, 6] * on * (1 - fr); W[r, 2 + i1] += k[:, 6] * on * fr
W = np.maximum(W, 0); o = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, o, 1); w /= w.sum(1, keepdims=True); w8 = np.round(w * 255).astype('u1')
# the cloth on his back: lies on the body, 2.5 cm above it
C0, n1, n2 = A(0, 1.62, 0), 56, 30; cv = []
for i in range(n1 + 1):
    th = (i / n1 * 2 - 1) * 1.72
    for j in range(n2 + 1):
        zz = .42 - 1.02 * j / n2; u = A(np.sin(th), np.cos(th), 0); t = .3
        for _ in range(40): t += float(body((C0 + u * t + A(0, 0, zz))[None])[0]) * .8
        cv.append(C0 + u * (t + .028) + A(0, 0, zz))
cv = np.array(cv); assert len(v) < 65536, len(v)
bufs = [('pos', np.round(v / 3 * 32767).astype('i2')), ('nor', np.round(n * 127).astype('i1')), ('ao', np.round(np.clip(ao, 0, 1) * 255).astype('u1')), ('bi', o.astype('u1')), ('bw', w8), ('idx', f.astype('u2')), ('cloth', cv.astype('f4'))]; head_, blob, off = {}, b'', 0
for k_, a in bufs: b = a.tobytes(); b += b'\0' * (-len(b) % 4); head_[k_] = [off, int(a.size)]; blob += b; off += len(b)
head_.update(trunk=J.tolist(), neck=NECK, cloth_n=[n1, n2]); h = json.dumps(head_).encode(); h += b' ' * (-len(h) % 4); open(sys.argv[1], 'wb').write(struct.pack('<I', len(h)) + h + blob); print(len(v), 'points', len(f), 'faces', round((4 + len(h) + len(blob)) / 1e6, 2), 'MB')
