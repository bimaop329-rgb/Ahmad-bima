#!/usr/bin/env python3
"""finish.py <raw folder> <plate folder> [look]: grade a rendered place and write the pictures the engine reads.
Light and colour as the owner asked on 1 Jan 2027 ("the lighting, the shadows, the colours, improve everything"): soft shadow behind and under everything (from the depth), warm light against violet-blue shade, deeper contrast, clear detail, glow round lamps and windows, sun that falls in through windows as a soft beam."""
import sys, json, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates, minimum_filter
a, b = sys.argv[1:3]; os.makedirs(b, exist_ok=True); q = np.load(a + '/raw.npz'); F = q['full'].astype(np.float32)[::-1]; S = q['sun'].astype(np.float32)[::-1]; z = q['z'][::-1]; I = json.load(open(a + '/plate.json')); ex = I.get('exposure', 1.); H, W = z.shape; G = lambda x, r: gaussian_filter(x, r, truncate=2.5)
LOOK = dict(ao=1., contrast=.12, warm=1., clear=.14, bloom=1., beam=0., gain=1., vib=.16); N = os.path.basename(b.rstrip('/'))
# beam: how much sun falls in from the windows, to the right (+) or left (-)
for k, v in {'kit_': dict(beam=.5), 'bed_': dict(beam=.45), 'bus': dict(beam=.5, contrast=.20, gain=.92, vib=.30, warm=.3), 'hall_': dict(beam=.5), 'ward': dict(beam=.45, contrast=.14, gain=.9), 'nursery': dict(beam=.45), 'bakery': dict(beam=.5), 'doctor': dict(beam=.4), 'stairs': dict(beam=.4), 'street': dict(contrast=.14), 'tent_': dict(bloom=1.5)}.items():
    if N.startswith(k): LOOK.update(v)
if 'night' in N: LOOK.update(beam=.0, bloom=1.4)
if len(sys.argv) > 3: LOOK.update(json.loads(sys.argv[3]))
L = LOOK; lum = lambda x: (x @ np.array([.2126, .7152, .0722], np.float32))[..., None]
# ---- soft shadow where something stands in front of something else: the nearer neighbourhood takes light away
zz0 = np.where((z <= 0) | (z > 400), 400, z); lz = np.log2(zz0).astype(np.float32); ao = np.zeros((H, W), np.float32)
for r, w in ((H / 190, .45), (H / 70, .55), (H / 26, .45)): d = lz - G(lz, r); ao += w * np.clip(d * 3.2, 0, .55) * (zz0 < 60) * np.clip(1.9 - (lz - G(minimum_filter(lz, int(r * 2.2) | 1), r / 2)), 0, 1)   # a landscape behind a window gets none
AO = (1 - L['ao'] * np.clip(G(ao, H / 500), 0, .62))[..., None]; AO = np.concatenate([AO ** 1.05, AO ** 1.10, AO ** .80], -1)   # the shade is not grey but violet
SH = np.maximum(F - S, F * .16); F = F * (1 - (1 - AO) * .85); SH = SH * AO
if 'haze' in I:  # air between us and far things (a hall at night): [colour, metres until half of it, most]
    c, far, top = I['haze']; c = np.array([((int(c[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (1, 3, 5)], np.float32); k = (top * (1 - 2 ** (-np.where(z <= 0, 400, z) / far)))[..., None]; F = F * (1 - k) + c * k; SH = SH * (1 - k) + c * k
def small(x, n=4): return x[:H // n * n, :W // n * n].reshape(H // n, n, W // n, n, -1).mean((1, 3))
def big(x): yy, xx = np.meshgrid(np.linspace(0, x.shape[0] - 1, H), np.linspace(0, x.shape[1] - 1, W), indexing='ij'); return np.stack([map_coordinates(x[..., c], [yy, xx], order=1) for c in range(3)], -1)
hot = small(np.clip(F * ex - .78, 0, 1.6)); h4 = hot.shape[0]; halo = np.stack([gaussian_filter(hot[..., c], h4 / 60) * .15 + gaussian_filter(hot[..., c], h4 / 14) * .09 for c in range(3)], -1) * L['bloom']
if L['beam']:   # the bright windows, drawn out long and slanting, weaker with every step
    far = np.clip(small(zz0[..., None])[..., 0] / 7 - .6, 0, 1); src = small(np.clip(lum(F) * ex - .62, 0, 1.0))[..., 0] * far; src[:int(h4 * .05)] = 0; o = np.zeros_like(src); M = 56; s = np.sign(L['beam'])
    for i in range(M): dy, dx = int(i * h4 * .0125), int(i * h4 * .0085 * s); m = np.roll(src, (dy, dx), (0, 1)); m[:dy] = 0; o += m * (1 - i / M) ** 1.3
    halo += gaussian_filter(o / M, h4 / 110)[..., None] * np.array([1., .86, .58], np.float32) * abs(L['beam']) * 2.6
glow = big(halo) / ex
def grade(x):
    x = np.clip(x * ex * L['gain'], 0, None); l = lum(x); x = l + (x - l) * I.get('sat', 1.12); x = np.clip(x, 0, None)
    mx, mn = x.max(-1, keepdims=True), x.min(-1, keepdims=True); st = (mx - mn) / (mx + 1e-4); l = lum(x); x = np.clip(l + (x - l) * (1 + L['vib'] * (1 - st)), 0, None)          # pale colours get more, strong ones stay
    x = np.where(x < .72, x, .72 + .28 * (1 - np.exp(-(x - .72) / .28)))  # soft shoulder: no hard white
    s = np.where(x <= .0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-6), 1 / 2.4) - .055); l = lum(s)
    d = l[..., 0] - G(l[..., 0], H / 45); s = s + (L['clear'] * np.clip(d, -.16, .16))[..., None]                                                                         # clear detail, no halos
    c = L['contrast']; t = np.clip(s, 0, 1); s = t + c * (t * t * (3 - 2 * t) - t); l = lum(s); w = L['warm']
    s = s + w * ((1 - l) ** 2 * l * 1.6) * np.array([-.004, -.022, .050], np.float32) + w * np.clip(l - .5, 0, .5) * (1 - l) * 1.5 * np.array([.050, .018, -.060], np.float32)            # violet shade, warm light
    return np.clip(s, 0, 1)
# ---- calmer than the people (measured beside TOI's pictures, 1 Jan 2027): his places keep to the middle tones (the brightest quarter begins at .63, ours at .79) and have a quarter less colour, so that white faces stand out
A = grade(F + glow); sm_ = A[::6, ::6]; l7 = np.percentile(lum(sm_), 75); ch = (sm_.max(-1) - sm_.min(-1)).mean(); day = 'night' not in N and 'tent' not in N and 'bath' not in N and L.get('calm', 1)
CH = float(np.clip(.285 / max(ch, .05), .74, 1)) if day else 1.
pc = np.percentile(lum(sm_), [0, 2, 25, 50, 75, 97, 100]); pc = np.maximum.accumulate(pc + np.arange(7) * 2e-3); want = np.array([.06, .15, .41, .56, .69, .94, 1.]); k_ = .72 if day else 0; to = np.maximum.accumulate(pc + (want - pc) * k_ + np.arange(7) * 1e-4)   # soft shadows that stay light, no glaring walls
for i in range(5, 0, -1): to[i - 1] = max(to[i - 1], to[i] - 1.12 * (pc[i] - pc[i - 1]))   # never pull a plain wall apart into stains
from scipy.interpolate import PchipInterpolator
TAB = PchipInterpolator(np.concatenate([[min(0, pc[0] - 1e-3)], pc, [max(1.01, pc[-1] + 1e-2)]]), np.concatenate([[to[0] * .8], to, [1.]]))(np.linspace(0, 1, 1025))
def calm(s): l = lum(s); m = np.interp(l, np.linspace(0, 1, 1025), TAB).astype(np.float32); s = s * np.minimum(m / np.maximum(l, 1e-3), 1.6) ; l2 = lum(s); return np.clip(m + (s - l2) * CH, 0, 1)
for n, x in (('light', A), ('shade', grade(SH + glow))): Image.fromarray((calm(x) * 255 + .5).astype(np.uint8)).save(f'{b}/{n}.jpg', quality=93, subsampling=0)
lit = np.clip((S.sum(-1) / np.maximum(F.sum(-1), 1e-3)) * 1.6, 0, 1); d = np.clip(np.log2(zz0 / .2) / 11, 0, 1); k = (d * (2 ** 24 - 1)).astype(np.uint32); # 16 bits are enough (0.01% of the distance) and make a file four times smaller
Image.fromarray(np.stack([k >> 16, k >> 8 & 255, k * 0], -1).astype(np.uint8)).save(b + '/depth.png')
Image.fromarray((lit * 255).astype(np.uint8)).resize((480, 270)).save(b + '/lit.png'); json.dump(I, open(b + '/plate.json', 'w')); print('plate', b, F.shape)
