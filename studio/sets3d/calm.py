# The calmer light of finish.py for a place whose raw picture is gone:  python calm.py <old plate folder> <new plate folder>   (light.jpg and shade.jpg; the other files are copied)
import sys, os, shutil, numpy as np
from PIL import Image
a, b = sys.argv[1:3]; os.makedirs(b, exist_ok=True); rd = lambda n: np.asarray(Image.open(f'{a}/{n}.jpg').convert('RGB'), np.float32) / 255; lum = lambda x: (x @ np.array([.2126, .7152, .0722], np.float32))[..., None]
A, B = rd('light'), rd('shade'); sm = A[::6, ::6]; ch = (sm.max(-1) - sm.min(-1)).mean(); CH = float(np.clip(.285 / max(ch, .05), .74, 1))
pc = np.percentile(lum(sm), [0, 2, 25, 50, 75, 97, 100]); pc = np.maximum.accumulate(pc + np.arange(7) * 2e-3); want = np.array([.06, .15, .41, .56, .69, .94, 1.]); to = np.maximum.accumulate(pc + (want - pc) * .72 + np.arange(7) * 1e-4)
for i in range(5, 0, -1): to[i - 1] = max(to[i - 1], to[i] - 1.12 * (pc[i] - pc[i - 1]))
xs, ys = np.concatenate([[min(0, pc[0] - 1e-3)], pc, [max(1.01, pc[-1] + 1e-2)]]), np.concatenate([[to[0] * .8], to, [1.]])
def calm(s): l = lum(s); m = np.interp(l, xs, ys).astype(np.float32); s = s * np.minimum(m / np.maximum(l, 1e-3), 1.6); return np.clip(m + (s - lum(s)) * CH, 0, 1)
for n in ('depth.png', 'lit.png', 'plate.json'): os.path.exists(f'{a}/{n}') and shutil.copy(f'{a}/{n}', f'{b}/{n}')
for n, x in (('light', A), ('shade', B)): Image.fromarray((calm(x) * 255 + .5).astype(np.uint8)).save(f'{b}/{n}.jpg', quality=93, subsampling=0)
