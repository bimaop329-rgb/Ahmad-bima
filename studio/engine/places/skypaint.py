"""A painted sunset sky with real lit clouds, as a light picture (HDR) for Blender: python skypaint.py out.hdr  (needs bpy only for saving).
Clouds lie on a flat layer high over the town, so they get smaller towards the horizon like real ones; each is bright on the side of the sun and purple in its own shadow."""
import sys, numpy as np
def paint(path, sun=(.17, .215, -1), W=6144, cover=.50, seed=5):
    """sun: direction to the sun in the axes of three.js"""
    import bpy
    H = W // 2; h = H // 2; r = np.random.default_rng(seed); n = 1024
    def tile(b): f = np.fft.fftfreq(n) * n; k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1; a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * k ** -b * (k > 3)).real; return ((a - a.mean()) / a.std()).astype('f')
    N1, N2, N3 = tile(1.75), tile(1.55), tile(1.6); 
    def get(N, x, y): X, Y = (x % 1) * n, (y % 1) * n; i, j = X.astype('i4'), Y.astype('i4'); a, b = X - i, Y - j; i %= n; j %= n; i1, j1 = (i + 1) % n, (j + 1) % n; return (N[j, i] * (1 - a) + N[j, i1] * a) * (1 - b) + (N[j1, i] * (1 - a) + N[j1, i1] * a) * b
    u = (np.arange(W) + .5) / W; v = (np.arange(h) + .5) / h; az = (.5 - u) * 2 * np.pi; el = (1 - v) * np.pi / 2                 # first row = straight up
    az, el = np.meshgrid(az.astype('f'), el.astype('f')); dx, dy, dz = np.cos(az) * np.cos(el), np.sin(az) * np.cos(el), np.sin(el)   # Blender axes
    S = np.array([sun[0], -sun[2], sun[1]]); S = S / np.linalg.norm(S); c = np.clip(dx * S[0] + dy * S[1] + dz * S[2], -1, 1); ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1)); C = lambda *a: np.array(a, 'f')
    def ramp(x, P): k = [p for p, _ in P]; return np.stack([np.interp(x, k, [q[i] for _, q in P]) for i in range(3)], -1).astype('f')
    near = (c * .5 + .5) ** 3; A = ramp(dz, [(0, (1.9, .44, .07)), (.10, (1.5, .30, .10)), (.24, (.80, .17, .20)), (.45, (.26, .11, .32)), (.8, (.06, .07, .23)), (1, (.035, .05, .18))]); Bk = ramp(dz, [(0, (.70, .26, .18)), (.10, (.58, .22, .27)), (.28, (.24, .17, .31)), (.55, (.09, .10, .26)), (1, (.035, .05, .18))]); col = A * near[..., None] + Bk * (1 - near[..., None])
    col += np.exp(-(1 - c) * 26)[..., None] * C(2.3, .62, .08) + np.exp(-(1 - c) * 260)[..., None] * C(7, 3.4, 1.0)
    def layer(sc, stretch, lo, hi, a, x0=0.):
        nonlocal col
        q = 1 / (dz + .045); cs, sn = np.cos(a), np.sin(a); px, py = dx * q, dy * q; x = (px * cs + py * sn) * sc * stretch + x0; y = (-px * sn + py * cs) * sc
        wx, wy = get(N3, x * .9, y * .9) * .012, get(N3, x * .9 + .5, y * .9 + .3) * .012
        def dens(ox=0, oy=0): X, Y = x + wx + ox, y + wy + oy; return get(N1, X, Y) * .72 + get(N2, X * 3.1 + .2, Y * 3.1) * .30 + get(N2, X * 9.3, Y * 9.3 + .4) * .13
        d = dens(); m = ss(lo, hi, d); sx, sy = S[0], S[1]; l = np.hypot(sx, sy); ox, oy = (sx * cs + sy * sn) / l * sc * stretch, (-sx * sn + sy * cs) / l * sc
        th = sum(np.clip(dens(ox * k, oy * k) - lo, 0, 3) for k in (.10, .24, .45)) / 3; lit = np.exp(-th * 2.1) * (.45 + .55 * np.exp(-np.clip(d - lo, 0, 3) * .8)); warm = C(1.15, .32, .22) * (1 - near[..., None]) + C(3.3, .80, .22) * near[..., None]; dark = C(.16, .085, .17) * (1 - near[..., None]) + C(.34, .07, .12) * near[..., None]
        k = dark + warm * lit[..., None]; f = (m * ss(.015, .10, dz) * .96)[..., None]; rim = (m * (1 - m) * 4)[..., None] * np.exp(-(1 - c) * 9)[..., None] * C(4., 1.5, .5); col = col * (1 - f) + k * f + rim * .5
    layer(.075, .34, .55, 1.5, .5, .3); layer(.13, .62, cover, cover + .95, .15)
    g = col @ C(.3, .6, .1); col = np.maximum(g[..., None] + (col - g[..., None]) * 1.2, .004); col *= np.linspace(.62, 1, h)[:, None, None]; low = np.repeat(col[-1:], H - h, 0) * .25; full = np.concatenate([col, low])[::-1]; im = bpy.data.images.new('sky', W, H, float_buffer=True); px = np.ones((H, W, 4), 'f'); px[..., :3] = full; im.pixels.foreach_set(px.ravel()); im.filepath_raw = path; im.file_format = 'HDR'; im.save(); return full[::-1]
if __name__ == '__main__':
    from PIL import Image; a = paint(sys.argv[1]); b = a[:a.shape[0] // 2 + 60:3, ::3]; b = b * 1.1; b = np.clip(b * (2.51 * b + .03) / (b * (2.43 * b + .59) + .14), 0, 1) ** (1 / 2.2); Image.fromarray((b * 255).astype('uint8')).save(sys.argv[1] + '.png')
