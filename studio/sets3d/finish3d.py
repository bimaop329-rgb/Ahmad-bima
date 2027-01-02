#!/usr/bin/env python3
"""finish3d.py <raw folder of arena3d.py> <plate folder> <an old plate of the same place, e.g. tests/film/plates/side_broken>: gives the pictures of the flying place the same light and colour as the plates, so that both cut together."""
import sys, json, os, shutil, glob, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
a, b, ref = sys.argv[1:4]; os.makedirs(b, exist_ok=True); I = json.load(open(a + '/place.json')); rows = [np.load(f'{a}/pano{k}.npy').astype(np.float32)[::-1] for k in range(6)]; P = np.concatenate(rows, 1); H, W, _ = P.shape; lat = np.radians(I['lat'])
def enc(x): x = np.clip(x, 0, None); return np.where(x <= .0031308, x * 12.92, 1.055 * np.maximum(x, 1e-7) ** (1 / 2.4) - .055)
# what the old plate shows, looked up in the new picture: far things only, they lie in nearly the same direction
R = np.asarray(Image.open(ref + '/light.jpg').convert('RGB'), np.float32) / 255; J = json.load(open(ref + '/plate.json')); h, w, _ = R.shape; D = np.asarray(Image.open(ref + '/depth.png').resize((w, h)), np.float64); D = .2 * 2 ** ((D[..., 0] * 65536 + D[..., 1] * 256) / 16777215 * 11)
at, lk = np.array(J['at'], float), np.array(J['look'], float); f = lk - at; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); t = np.tan(np.radians(J['plate'] / 2)); yy, xx = np.mgrid[0:h:3, 0:w:3]; d = f + r * ((xx / w * 2 - 1) * t * w / h)[..., None] + u * ((1 - yy / h * 2) * t)[..., None]; q = at + d * D[yy, xx][..., None] - np.array(I['c0']); l = np.linalg.norm(q, axis=-1)
U = ((np.arctan2(q[..., 0], -q[..., 2]) / (2 * np.pi) + .5) * W).astype(int) % W; V = ((1 - (np.arcsin(q[..., 1] / l) - lat[0]) / (lat[1] - lat[0])) * H).astype(int); ok = (V > 3) & (V < H - 3) & (D[yy, xx] < 60); S = gaussian_filter(enc(P), (2, 2, 0))[np.clip(V, 0, H - 1), U][ok]; G = R[yy, xx][ok]; print('match', ok.mean().round(2), 'before', S.mean(0).round(3), 'plate', G.mean(0).round(3))
# colour: the plate as a smooth function of the raw picture (curve for the brightness by equal shares, then the colour by least squares)
L = lambda x: x @ np.array([.2126, .7152, .0722], np.float32); k = np.linspace(0, 1, 65); A, B = np.quantile(L(S), k), np.quantile(L(G), k); A = np.maximum.accumulate(A + np.arange(65) * 1e-5); A, B = np.r_[0, A, 1.5], np.r_[max(0, B[0] * .6), B, 1.0]
def base(x): l = np.maximum(L(x), 1e-3); return x * (np.interp(l, A, B) / l)[..., None]
def feat(x): l = L(x)[..., None]; return np.concatenate([x, l, l * x, l * l, np.ones_like(l)], -1)
X = feat(base(S)); C = np.linalg.solve(X.T @ X + np.eye(X.shape[1]) * len(X) * 2e-3, X.T @ G); grade = lambda x: np.clip(feat(base(np.minimum(enc(x), 1.4)).astype(np.float32)) @ C, 0, 1); print('after', grade_mean := np.clip(X @ C, 0, 1).mean(0).round(3), 'error', np.abs(np.clip(X @ C, 0, 1) - G).mean().round(3))
def save(x, n, q=92): Image.fromarray((np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{b}/{n}.jpg', quality=q, subsampling=0); print(n, x.shape)
hot = np.clip(P - .78, 0, 1.6); s = H / 1560; halo = sum(np.stack([gaussian_filter(np.pad(hot[::4, ::4, c], ((0, 0), (80, 80)), 'wrap'), g_ * s)[:, 80:-80] for c in range(3)], -1) * m for g_, m in ((5, .15), (20, .09))); halo = np.repeat(np.repeat(halo, 4, 0), 4, 1)[:H, :W]; halo = gaussian_filter(halo, (2, 2, 0)); save(grade(P + halo), 'round')
for n, o in (('near', 'near'), ('far', 'wide')):
    z = np.load(f'{a}/floor_{n}.npz'); F = z['full'].astype(np.float32)[::-1]; g = grade(F); l_ = L(g); g = g + .30 * np.clip(l_ - gaussian_filter(l_, 24), -.14, .14)[..., None]; save(g, o, 91); I[o] = float(z['size'])
json.dump(I, open(b + '/place.json', 'w')); [shutil.copy(f'{a}/{n}', b) for n in ('shape.v', 'shape.i')]; print(round(sum(os.path.getsize(f) for f in glob.glob(b + '/*')) / 1e6, 1), 'MB')
