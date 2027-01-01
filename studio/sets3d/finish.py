#!/usr/bin/env python3
"""finish.py <raw folder> <plate folder>: grade a rendered place and write the pictures the engine reads. Colours: richer, warm light, violet-blue shade, a soft glow on the brightest parts."""
import sys, json, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
a, b = sys.argv[1:3]; import os; os.makedirs(b, exist_ok=True); q = np.load(a + '/raw.npz'); F = q['full'].astype(np.float32)[::-1]; S = q['sun'].astype(np.float32)[::-1]; z = q['z'][::-1]; I = json.load(open(a + '/plate.json')); ex = I.get('exposure', 1.)
def grade(x):
    x = np.clip(x * ex, 0, None); l = (x @ np.array([.2126, .7152, .0722], np.float32))[..., None]; x = l + (x - l) * I.get('sat', 1.12); x = np.clip(x, 0, None); x = np.where(x < .7, x, .7 + .3 * (1 - np.exp(-(x - .7) / .3)))  # soft shoulder: no hard white
    s = np.where(x <= .0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-6), 1 / 2.4) - .055); return np.clip(s, 0, 1)
SH = np.maximum(F - S, F * .16)
if 'haze' in I:  # air between us and far things (a hall at night): [colour, metres until half of it, most]
    c, far, top = I['haze']; c = np.array([((int(c[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (1, 3, 5)], np.float32); k = (top * (1 - 2 ** (-np.where(z <= 0, 400, z) / far)))[..., None]; F = F * (1 - k) + c * k; SH = SH * (1 - k) + c * k
glow = np.stack([gaussian_filter(np.clip(F[..., c] * ex - .75, 0, 1.5), F.shape[0] / 60) for c in range(3)], -1) * .16 / ex
for n, x in (('light', F + glow), ('shade', SH + glow)): Image.fromarray((grade(x) * 255 + .5).astype(np.uint8)).save(f'{b}/{n}.jpg', quality=93, subsampling=0)
lit = np.clip((S.sum(-1) / np.maximum(F.sum(-1), 1e-3)) * 1.6, 0, 1); zz = np.where((z <= 0) | (z > 400), 400, z); d = np.clip(np.log2(zz / .2) / 11, 0, 1); k = (d * (2 ** 24 - 1)).astype(np.uint32); # 16 bits are enough (0.01% of the distance) and make a file four times smaller
Image.fromarray(np.stack([k >> 16, k >> 8 & 255, k * 0], -1).astype(np.uint8)).save(b + '/depth.png')
Image.fromarray((lit * 255).astype(np.uint8)).resize((480, 270)).save(b + '/lit.png'); json.dump(I, open(b + '/plate.json', 'w')); print('plate', b, F.shape)
