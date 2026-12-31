#!/usr/bin/env python3
"""Builds the human characters from CC0 MakeHuman data (npm package ara3d-data, data files only, no code from it is run).

  python3 build.py <ara3d-data/package/assets> <out folder> [NAME ...]     reads people.json next to this file

One <NAME>.bin.gz per person: u32 json length, json header, then little-endian arrays (each 4-byte aligned).
Parts: skin, eyes, teeth, brows, lashes, hair, outfit, shoes. Every part shares one skeleton and one set of face morphs."""
import gzip, json, os, struct, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def pack(path):
    b = gzip.decompress(open(path, 'rb').read()); n = struct.unpack('<I', b[4:8])[0]; h = json.loads(b[8:8 + n].decode()); o = 8 + n
    T = dict(Uint32Array='<u4', Uint8Array='u1', Float32Array='<f4', Uint16Array='<u2', Int16Array='<i2')
    return h['meta'], {a['name']: np.frombuffer(b, T[a['type']], a['length'], o + a['offset']) for a in h['arrays']}
class Data:
    def __init__(s, root):
        s.root = root; s.bm, s.b = pack(root + '/base.pack'); s.tm, s.t = pack(root + '/targets.pack'); s.cat = json.load(open(root + '/catalog.json')); s.base = s.b['positions'].reshape(-1, 3).astype('f8')
    def target(s, name):
        o, n, q = s.tm['targets'][name]; d = np.stack([np.cumsum((s.t[a + 'lo'][o:o + n].astype('u4') | s.t[a + 'hi'][o:o + n].astype('u4') << 8)).astype('u2').astype('i2') for a in 'xyz'], 1) * q
        return np.cumsum(s.t['idx'][o:o + n].astype('i8')) % 65536, d
    def item(s, kind, id): return next(x for x in s.cat[kind] if x['id'] == id)
def whole(w):  # weights as bytes that add up to exactly 255. One step off moves a vertex by 6 mm
    q = np.round(w * 255).astype(int); q[:, 0] += 255 - q.sum(1); return q.astype('u1')
def macro(D, p):
    """MakeHuman's macro mixing. All values 0..1 (age: 0 baby, .19 child, .5 young, 1 old)."""
    g = p.get('gender', 1); gen = dict(male=g, female=1 - g); a = p.get('age', .5)
    age = dict(baby=max(0, 1 - a / .1875), child=max(0, min(a / .1875, (.5 - a) / .3125)), young=max(0, min((a - .1875) / .3125, 2 - a * 2)), old=max(0, a * 2 - 1))
    three = lambda v, lo, mid, hi: {lo: max(0, 1 - 2 * v), mid: 1 - abs(2 * v - 1), hi: max(0, 2 * v - 1)}
    mus = three(p.get('muscle', .5), 'minmuscle', 'averagemuscle', 'maxmuscle'); wei = three(p.get('weight', .5), 'minweight', 'averageweight', 'maxweight')
    hv = p.get('height', .5); hei = dict(minheight=max(0, 1 - 2 * hv), maxheight=max(0, 2 * hv - 1)); pv = p.get('ideal', .7); pro = dict(uncommonproportions=max(0, 1 - 2 * pv), idealproportions=max(0, 2 * pv - 1))
    race = p.get('race', dict(caucasian=1)); out = {}; names = D.tm['targets']
    def put(n, w):
        if w > 1e-4 and n in names: out[n] = out.get(n, 0) + w
    for G, wg in gen.items():
        for A, wa in age.items():
            for r, wr in race.items(): put(f'macrodetails/{r}-{G}-{A}', wg * wa * wr)
            for M, wm in mus.items():
                for W, ww in wei.items():
                    w = wg * wa * wm * ww; put(f'macrodetails/universal-{G}-{A}-{M}-{W}', w)
                    for H, wh in hei.items(): put(f'macrodetails/height/{G}-{A}-{M}-{W}-{H}', w * wh)
                    for P, wp in pro.items(): put(f'macrodetails/proportions/{G}-{A}-{M}-{W}-{P}', w * wp)
    return out
def fit(meta, arr, V):
    r = arr['refs'].reshape(-1, 3); w = arr['weights'].reshape(-1, 3); o = arr['offsets'].reshape(-1, 3); k = np.ones(3)
    for i, q in enumerate(meta['scale']):
        if q: k[i] = abs(V[q[0], i] - V[q[1], i]) / q[2]
    return (V[r] * w[..., None]).sum(1) + o * k
def tris(sizes, verts, uv=None):
    s = np.cumsum(np.r_[0, sizes[:-1].astype(int)]); q = sizes == 4; a = np.stack([s, s + 1, s + 2], 1); b = np.stack([s[q], s[q] + 2, s[q] + 3], 1); c = np.concatenate([a, b]); return verts[c], (uv[c] if uv is not None else None)
def soft(N, F, n, amount=.75):  # smooths the shading (not the shape), so faces get clean two-tone planes
    A = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); A = np.concatenate([A, A[:, ::-1]]); M = N.copy()
    for _ in range(n): S = M.copy(); np.add.at(S, A[:, 0], M[A[:, 1]]); M = S / np.maximum(np.linalg.norm(S, axis=1, keepdims=True), 1e-9)
    M = N * (1 - amount) + M * amount; return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)
def normals(P, F):
    n = np.zeros_like(P); f = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    for i in range(3): np.add.at(n, F[:, i], f)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
# fixed points on the base mesh, so a drawn face lands in the right place on every head
MARK = dict(nose=297, base=316, mouth=523, corner=10381, inner=7847, outer=7859, chin=5296, hairline=5554)
def headN(V, N, m, reg):
    c = np.array([0, m['eye'][1] - .1, m['eye'][2] - 1.05]); e = (V - c) / np.array([.8, 1.35, 1.15]) ** 2; e /= np.linalg.norm(e, axis=1, keepdims=True); nz = m['nose']; d = np.sqrt((V[:, 0] / .19) ** 2 + ((V[:, 1] - nz[1] - .12) / .34) ** 2); k = .72 * np.clip((d - .7) / .5, 0, 1) * (reg == 0) * np.clip((V[:, 1] - m['chin'][1] - .02) / .12, 0, 1) * np.clip(1 - (np.abs(V[:, 0]) - .66) / .1, 0, 1); M = N * (1 - k[:, None]) + e * k[:, None]; return M / np.linalg.norm(M, axis=1, keepdims=True)
def zmap(V, F, x0, y0, n, step):  # front-most depth of the face, seen from the front
    Z = np.full((n, n), -9.)
    for t in F:
        w = V[t]; p = (w[:, :2] - [x0, y0]) / step; a, b = np.floor(p.min(0)).astype(int), np.ceil(p.max(0)).astype(int) + 1
        if b.min() < 0 or a.max() >= n: continue
        a = np.maximum(a, 0); b = np.minimum(b, n); gx, gy = np.meshgrid(np.arange(a[0], b[0]), np.arange(a[1], b[1])); d = (p[1, 0] - p[0, 0]) * (p[2, 1] - p[0, 1]) - (p[2, 0] - p[0, 0]) * (p[1, 1] - p[0, 1])
        if abs(d) < 1e-9 or not gx.size: continue
        u = ((gx - p[0, 0]) * (p[2, 1] - p[0, 1]) - (p[2, 0] - p[0, 0]) * (gy - p[0, 1])) / d; v = ((p[1, 0] - p[0, 0]) * (gy - p[0, 1]) - (gx - p[0, 0]) * (p[1, 1] - p[0, 1])) / d; m = (u > -.02) & (v > -.02) & (u + v < 1.02); z = w[0, 2] + u * (w[1, 2] - w[0, 2]) + v * (w[2, 2] - w[0, 2]); q = Z[gy[m], gx[m]]; Z[gy[m], gx[m]] = np.maximum(q, z[m])
    return Z
def patch(V, F, c, rx, ry, lift):  # a smooth skin over the mouth or an eye socket, so ink drawn there stays clean
    st = .02; n = int(2.6 * max(rx, ry) / st); x0, y0 = c[0] - n * st / 2, c[1] - n * st / 2; near = F[(np.abs(V[F].mean(1)[:, :2] - c[:2]) < n * st * .6 + .1).all(1) & (V[F].mean(1)[:, 2] > c[2] - .6)]; Z = zmap(V, near, x0, y0, n, st); g = np.arange(n) * st; X, Y = np.meshgrid(g + x0, g + y0); r = np.sqrt(((X - c[0]) / rx) ** 2 + ((Y - c[1]) / ry) ** 2); inn = r < 1; Z[Z < -5] = Z[(Z > -5) & inn].mean(); H = np.where(inn, Z[(r > 1) & (r < 1.15)].mean(), Z)
    for _ in range(500): A = (np.roll(H, 1, 0) + np.roll(H, -1, 0) + np.roll(H, 1, 1) + np.roll(H, -1, 1)) / 4; H = np.where(inn, A, H)
    H = H + lift * np.clip(1 - r ** 2, 0, 1); use = r < 1.12; H = np.where(inn, H, H - .012 * (r - 1) / .12 + .006); I = -np.ones((n, n), int); I[use] = np.arange(use.sum()); q = use[:-1, :-1] & use[1:, :-1] & use[:-1, 1:] & use[1:, 1:]; j, i = np.where(q); a, b, c2, d = I[j, i], I[j, i + 1], I[j + 1, i + 1], I[j + 1, i]; return np.stack([X[use], Y[use], H[use]], 1), np.concatenate([np.stack([a, b, c2], 1), np.stack([a, c2, d], 1)])
def finer(q, V=None):  # splits every triangle in four, bulging along the normals, so outlines are round
    P, F, U, uv, W, N = q['P'], q['F'], q['U'], q['uv'], q['W'], q['N']
    def split(F, n): e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, i = np.unique(e, axis=0, return_inverse=True); i = i.ravel().reshape(3, -1) + n; return u, np.concatenate([np.stack([F[:, 0], i[0], i[2]], 1), np.stack([F[:, 1], i[1], i[0]], 1), np.stack([F[:, 2], i[2], i[1]], 1), np.stack([i[0], i[1], i[2]], 1)])
    e, F2 = split(F, len(P)); a, b = e.T; d = P[b] - P[a]; bulge = ((d * N[b]).sum(1)[:, None] * N[b] - (d * N[a]).sum(1)[:, None] * N[a]) / 8; m = (P[a] + P[b]) / 2 + bulge * (np.linalg.norm(bulge, axis=1, keepdims=True) < .06); nm = N[a] + N[b]; nm /= np.maximum(np.linalg.norm(nm, axis=1, keepdims=True), 1e-9); eu, U2 = split(U, len(uv)); q.update(P=np.r_[P, m], F=F2, U=U2, uv=np.r_[uv, (uv[eu[:, 0]] + uv[eu[:, 1]]) / 2], W=np.r_[W, (W[a] + W[b]) / 2], N=np.r_[N, nm]); return q
def relax(P, F, n):
    A = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); A = np.concatenate([A, A[:, ::-1]]); c = np.bincount(A[:, 0], minlength=len(P))[:, None] + 1e-9
    for _ in range(n): S = np.zeros_like(P); np.add.at(S, A[:, 0], P[A[:, 1]]); P = P * .4 + S / c * .6
    return P
# a wrestler's belt, made for his own body: a tight band round the hips, the strap between the legs, a front panel with a fringe. Heights in decimetres above the hip joint
def grid(P, nu, nv, loop=0): i = np.arange((nv - 1) * (nu if loop else nu - 1)); r, c = i // (nu if loop else nu - 1), i % (nu if loop else nu - 1); a = r * nu + c; b_ = r * nu + (c + 1) % nu; return np.concatenate([np.stack([a, b_, b_ + nu], 1), np.stack([a, b_ + nu, a + nu], 1)])
def solid(kind, P, F, W, **k): return dict(kind=kind, P=P, F=F, U=np.zeros_like(F), uv=np.zeros((1, 2)), W=W, M={}, N=normals(P, F), belt=1, **k)
def join(kind, L):
    n = 0; Fs = []
    for P, F, W in L: Fs.append(F + n); n += len(P)
    return solid(kind, np.concatenate([q[0] for q in L]), np.concatenate(Fs), np.concatenate([q[2] for q in L]))
def belt(V, F, WM, J, bi, o):
    y0 = J['upperleg01.L____head'][1]; c = V[F].mean(1); FN = normals(V, F); arms = WM[:, [i for n, i in bi.items() if any(s in n for s in ('arm', 'wrist', 'finger', 'metacarpal', 'shoulder'))]].sum(1) > .2; B = np.where(~arms & (np.abs(V[:, 1] - y0) < 4))[0]; cz = J['spine05____head'][2] - .1
    h = o.get('h', 1.5); nu, nv = 72, 7; th = np.arange(nu) / nu * 2 * np.pi; base = -.15 - (np.cos(th) * .5 + .5) ** 1.5 * o.get('dip', 1.1); ax, az, ay = V[B, 0], V[B, 2] - cz, V[B, 1] - y0; vt, vr = np.arctan2(ax, az), np.hypot(ax, az); P = []; W = []
    for v in range(nv):
        y = base + h * v / (nv - 1); R = np.array([vr[(np.abs(np.angle(np.exp(1j * (vt - a)))) < .14) & (np.abs(ay - yy) < .3)].max() for a, yy in zip(th, y)])
        for _ in range(4): R = np.maximum(R, (np.roll(R, 3) + np.roll(R, -3)) / 2); R = (np.roll(R, 1) + R * 2 + np.roll(R, -1)) / 4
        P.append(np.stack([np.sin(th) * R, y0 + y, cz + np.cos(th) * R], 1))
    P = np.stack(P); mid = P[2:5].mean(0)
    for v in range(nv): P[v, :, [0, 2]] = P[v, :, [0, 2]] * .55 + mid[:, [0, 2]].T * .45
    n = np.stack([np.sin(th), 0 * th, np.cos(th)], 1); P = P + n * .16; ins = P - n * .3; full = np.concatenate([ins[:1], P, ins[-1:]]).reshape(-1, 3); near = np.array([B[np.argmin(((V[B] - p) ** 2).sum(1))] for p in full]); Wr = WM[near] * .45; Wr[:, bi['root']] += .55; band = (full, grid(full, nu, nv + 2, 1), Wr)
    f = F[(np.abs(c[:, 0]) < .42) & (c[:, 1] - y0 < .5) & (c[:, 1] - y0 > -1.25) & (c[:, 2] < cz + .8)]; u, inv = np.unique(f, return_inverse=True); f = inv.reshape(-1, 3); strap = (relax(V[u], f, 5) + FN[u] * .17, f, WM[u])
    root = np.zeros(len(bi), 'f4'); root[bi['root']] = 1; zf = P[3, 0, 2]; yt = y0 + base[0] + h * .75; L = o.get('panel', 2.5); X, Y = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(0, 1, 9)); pan = np.stack([X * (1.0 + .12 * Y), yt - Y * L, zf + .2 - Y ** 1.5 * .75 + np.cos(X * 9) * .05 * Y - .16 * X ** 2], 2).reshape(-1, 3); bk = pan - [0, 0, .12]; g = grid(pan, 9, 9); panel = (np.concatenate([pan, bk]), np.concatenate([g[:, ::-1], g + 81]), np.repeat(root[None], 162, 0))
    knot = []; 
    def bar(p, q, r0, k=8): d = q - p; d = d / np.linalg.norm(d); s = np.cross(d, [0, .3, 1]); s /= np.linalg.norm(s); e = np.cross(d, s); a = np.arange(k) / k * 2 * np.pi; ring = np.cos(a)[:, None] * s + np.sin(a)[:, None] * e; T_ = np.array([0, .12, .5, .88, 1]); rr = np.array([.05, .8, 1, .8, .05]) * r0; pts = np.concatenate([p + (q - p) * t0 + ring * r1 for t0, r1 in zip(T_, rr)]); return pts, grid(pts, k, 5, 1), np.repeat(root[None], len(pts), 0)
    end = pan[-9:]; gold = [bar(p - [0, -.1, 0], p + [0, -.62, -.06], .085) for p in np.concatenate([end, (end[1:] + end[:-1]) / 2])]; gold += [bar(np.array([-1.12, yt - L, pan[-9, 2] + .06]), np.array([1.12, yt - L, pan[-1, 2] + .06]), .13), bar(np.array([-1.05, yt + .1, zf + .12]), np.array([1.05, yt + .1, zf + .12]), .3)]
    return [join('outfit', [band, strap, panel]), join('shoes', gold)]
# slicked-back hair with a topknot, lifted off the skull
def topknot(V, F, WM, J, bi, reg, m):
    c = V[F].mean(1); ey, ez = m['eye'][1], m['eye'][2]; back = ez - c[:, 2]; line = ey + np.interp(back, [-.3, .25, .55, .95, 1.25, 1.6, 2.2], [1.05, .92, .55, .3, .05, -.7, -1.0]); f = F[(reg[F[:, 0]] == 0) & (c[:, 1] > line) & (c[:, 1] > m['chin'][1])]; u, inv = np.unique(f, return_inverse=True); f = inv.reshape(-1, 3); P = relax(V[u], f, 2); FN = normals(V, F); P = P + FN[u] * .11; head = np.zeros(len(bi), 'f4'); head[bi['head']] = 1; top = P[:, 1].max(); zc = P[:, 2].mean()
    path = np.array([[0, top - .25, zc - .55], [0, top + .1, zc - .75], [0, top + .38, zc - .6], [0, top + .4, zc - .2], [0, top + .3, zc + .25], [0, top + .22, zc + .55]]); w = np.array([.16, .13, .2, .27, .36, .3]); th_ = np.array([.16, .13, .13, .12, .1, .04]); k = 10; a = np.arange(k) / k * 2 * np.pi; pts = []
    for i, p in enumerate(path): d = path[min(i + 1, 5)] - path[max(i - 1, 0)]; d /= np.linalg.norm(d); e = np.cross(d, [1, 0, 0]); pts.append(p + np.cos(a)[:, None] * [w[i], 0, 0] + np.sin(a)[:, None] * e * th_[i])
    pts = np.concatenate(pts + [path[-1:] + np.zeros((k, 3))]); W = np.repeat(head[None], len(pts), 0); return join('hair', [(P, f, WM[u]), (pts, grid(pts, k, 7, 1), W)])
def make(D, name, p):
    V = D.base.copy(); mix = macro(D, p)
    for k, w in p.get('shape', {}).items():
        names = [k] if k in D.tm['targets'] else [k.replace('/', f'/{s}-', 1) for s in 'lr']
        for n in names:
            if n not in D.tm['targets']: raise SystemExit(f'{name}: no shape {n}')
            mix[n] = mix.get(n, 0) + w
    for n, w in mix.items(): i, d = D.target(n); V[i] += d * w
    mor = {}
    bones = D.bm['bones']; bi = {b['name']: i for i, b in enumerate(bones)}; J = {k: V[v].mean(0) for k, v in D.bm['joints'].items()}
    WM = np.zeros((len(V), len(bones)), 'f4'); wo, wb, wv = D.b['wOff'], D.b['wBone'], D.b['wVal']; np.add.at(WM, (np.repeat(np.arange(len(V)), np.diff(wo)), wb), wv)
    kids = {i for i, b in enumerate(bones) if b['name'] == 'head'}
    for i, b in enumerate(bones):
        if b['parent'] in {bones[j]['name'] for j in kids}: kids.add(i)
    hw = np.clip(WM[:, list(kids)].sum(1), 0, 1)[:, None]; hs = np.array(p.get('head', [1.07, 1.1, 1.07])) - 1; c = J['head____head'].copy(); V = V + (V - c) * hs * hw; J = {k: V[v].mean(0) for k, v in D.bm['joints'].items()}
    parts = []; hide = np.zeros(len(V), bool); sel = p.get('wear', {})
    def proxy(kind, file):
        m, a = pack(f'{D.root}/{file}'); P = fit(m, a, V); R = a['refs'].reshape(-1, 3); w = a['weights'].reshape(-1, 3)
        F, U = tris(a['faceSizes'], a['faceVerts'], a['faceUVs']); W = (WM[R] * w[..., None]).sum(1); W = np.maximum(W, 0); md = {k: (d[R] * w[..., None]).sum(1) for k, d in mor.items()}
        return dict(kind=kind, P=P, F=F, U=U, uv=a['uvs'].reshape(-1, 2), W=W, M=md), a
    for kind, cat in (('outfit', 'outfits'), ('shoes', 'shoes')):
        if sel.get(kind):
            q, a = proxy(kind, D.item(cat, sel[kind])['file']); parts.append(q)
            if 'deleteVerts' in a: hide[a['deleteVerts']] = 1
    mark = {k: V[i].copy() for k, i in MARK.items()}; mark['eye'] = J['eye.L____head']; mark['waist'] = (J['spine05____head'] + J['spine04____head']) / 2; mark['chest'] = J['spine01____head']; mark['neck'] = J['neck01____head']; mark['brow'] = np.array([mark['eye'][0], mark['eye'][1] + .27, mark['eye'][2]])
    if sel.get('hair'): parts.append(proxy('hair', D.item('hair', sel['hair'])['file'])[0])
    fv = D.b['faceVerts']; fu = D.b['faceUVs']; F, U = tris(np.full(len(fv) // 4, 4, 'u1'), fv, fu); FN = normals(V, F); ok = ~hide[F].all(1); reg = D.b['regions']
    SV = V.copy(); edge = np.zeros(len(V), bool); near = hide.copy()
    for _ in range(2): near[np.unique(F[near[F].any(1)])] = 1
    SV[near] -= FN[near] * .09  # skin next to clothes sits a little lower, so it never pokes through
    m = mark; P3 = [(np.array([0, m['mouth'][1] - .02, m['mouth'][2]]), abs(m['corner'][0]) + .15, .235, .05)] + [(np.array([s * (m['inner'][0] + m['outer'][0]) / 2, m['eye'][1] + .01, m['eye'][2]]), .235, .15, .03) for s in (1, -1)]; W1 = np.zeros((1, len(bones)), 'f4'); W1[0, bi['head']] = 1; cp = V[F].mean(1); fr = cp[:, 2] > m['eye'][2] - .22; aP, aF, aN = [SV], [F], [headN(V, soft(FN, F, p.get('smooth', 9)), mark, reg)]; n0 = len(V); W = [WM]
    head = (reg[F[:, 0]] == 0) & (cp[:, 1] > m['chin'][1] + .05) & (cp[:, 2] > m['eye'][2] - 1.2)
    for c, rx, ry, lift in P3:
        q, f = patch(V, F, c, rx, ry, lift); r = np.sqrt(((V[:, 0] - c[0]) / rx) ** 2 + ((V[:, 1] - c[1]) / ry) ** 2); cut = (r[F] < .97).all(1) & head; ok &= ~cut; n = normals(q, f); aN.append(headN(q, n, mark, np.zeros(len(q)))); aP.append(q); aF.append(f + n0); W.append(np.repeat(W1, len(q), 0)); n0 += len(q)
    F0 = np.concatenate([F[ok]] + aF[1:]); P = np.concatenate(aP); parts.insert(0, dict(kind='skin', P=P, F=F0, U=np.zeros_like(F0), uv=np.zeros((1, 2)), W=np.concatenate(W), M={}, N=np.concatenate(aN)))
    for q in parts:
        if q.get('belt'): continue
        if q['kind'] in ('outfit', 'shoes'):
            if q['kind'] == 'shoes': q['N'] = soft(normals(q['P'], q['F']), q['F'], 3); continue
            P0 = q['P']; q['P'] = relax(P0, q['F'], p.get('iron', 1)); q['N'] = soft(normals(q['P'], q['F']), q['F'], 2, .9); q['P'] = q['P'] + q['N'] * .06; Rr = relax(P0, q['F'], 16); W2 = q['W']; q['W'] = np.hstack([W2, Rr]); len(q['P']) < 9000 and finer(q); q['R'] = q['W'][:, -3:].astype('f8'); q['W'] = q['W'][:, :-3]
    if sel.get('belt'): parts += belt(V, F, WM, J, bi, sel['belt']) + [topknot(V, F, WM, J, bi, reg, mark)]
    low = min(q['P'][:, 1].min() for q in parts); k = k0 = .1; head = dict(name=name, normal=os.path.exists(f"{HERE}/cast/{sel.get('outfit')}_n.jpg"), spec=p, bones=[dict(n=b['name'], p=bi.get(b['parent'], -1), h=[round(float(x), 5) for x in (J[b['head']] - [0, low, 0]) * k], t=[round(float(x), 5) for x in (J[b['tail']] - [0, low, 0]) * k]) for b in bones], parts=[], mark={k: [round(float(x), 5) for x in (v - [0, low, 0]) * k0] for k, v in mark.items()}); blob = bytearray()
    def add(a): o = len(blob); blob.extend(a.tobytes()); blob.extend(b'\0' * (-len(blob) % 4)); return o
    for q in parts:
        N = q.get('N', None); N = normals(q['P'], q['F']) if N is None else N; key = q['F'].astype('i8') * (len(q['uv']) + 1) + q['U']; u, inv = np.unique(key.ravel(), return_inverse=True); vi = (u // (len(q['uv']) + 1)).astype(int); ui = (u % (len(q['uv']) + 1)).astype(int)
        W = q['W'][vi]; top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw = tw / np.maximum(tw.sum(1, keepdims=True), 1e-6); P = (q['P'][vi] - [0, low, 0]) * k; h = dict(kind=q['kind'], n=len(vi), t=inv.size, pos=add(P.astype('<f4')), nor=add(N[vi].astype('<f4')), uv=add(q['uv'][ui].astype('<f4')), si=add(top.astype('u1')), sw=add(whole(tw)), **({'rp': add(((q['R'][vi] - [0, low, 0]) * k).astype('<f4'))} if 'R' in q else {}), idx=add(inv.astype('<u4')), m={})
        for m, d in q['M'].items():
            x = d[vi] * k; nz = np.where(np.abs(x).max(1) > 2e-5)[0]
            if len(nz): h['m'][m] = [len(nz), add(nz.astype('<u4')), add(x[nz].astype('<f4'))]
        head['parts'].append(h)
    head['height'] = round(float(max(q['P'][:, 1].max() for q in parts) - low) * k, 3); js = json.dumps(head, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); return struct.pack('<I', len(js)) + js + bytes(blob), head
if __name__ == '__main__':
    root, out = sys.argv[1:3]; D = Data(root); specs = json.load(open(HERE + '/people.json')); os.makedirs(out, exist_ok=True)
    for n in sys.argv[3:] or specs:
        b, h = make(D, n, specs[n]); open(f'{out}/{n}.bin.gz', 'wb').write(gzip.compress(b, 9, mtime=0)); print(n, h['height'], 'm', len(b) // 1000, 'KB', {q['kind']: q['n'] for q in h['parts']})
