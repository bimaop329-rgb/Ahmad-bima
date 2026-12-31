#!/usr/bin/env python3
"""Real human movement for our characters, cut from the Carnegie Mellon motion capture database (free to use, change and share).

  python3 build.py <cmu_2020_dfe3e9e0.h5> [clips.json]     -> clips.bin   (needs h5py, numpy)

The h5 file (477 MB, not in the repo) comes from https://storage.googleapis.com/dm_control/cmu_2020_dfe3e9e0.h5
clips.json: { name: [recording, start s, end s, note] }. Every clip is turned so it starts at 0,0 and travels (or looks) toward +z."""
import json, os, struct, sys, numpy as np, h5py
HERE = os.path.dirname(os.path.abspath(__file__)); DT = .03
B = 'root lfemur ltibia lfoot ltoes rhipjoint rfemur rtibia rfoot rtoes lowerback upperback thorax lowerneck upperneck head face lclavicle lhumerus lradius lwrist lhand lfingers lthumb rclavicle rhumerus rradius rwrist rhand rfingers rthumb'.split(); I = {b: i for i, b in enumerate(B)}
def mul(a, b):  # wxyz
    a, b = np.broadcast_arrays(a, b); w, x, y, z = np.moveaxis(a, -1, 0); W, X, Y, Z = np.moveaxis(b, -1, 0)
    return np.stack([w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W], -1)
rot = lambda ax, deg: np.array([np.cos(np.radians(deg) / 2), *(np.sin(np.radians(deg) / 2) * np.array(ax, float))])
UP = np.array([.5, -.5, -.5, -.5])  # turns their world (z up) into ours (y up): x y z -> y z x
# our joint: (their body, fixed turn between their bone frame and our "hangs straight down" frame)
MAP = [('pelvis', 'root', None), ('spine', 'lowerback', None), ('chest', 'thorax', None), ('neck', 'lowerneck', None), ('head', 'head', None)]
for s, S in (('l', 1), ('r', -1)): MAP += [(s+'Sh', s+'humerus', rot([0, 1, 0], 180)), (s+'El', s+'radius', rot([0, 1, 0], 180)), (s+'Wr', s+'hand', rot([0, 1, 0], -90 * S))]
for s in 'lr': MAP += [(s+'Hip', s+'femur', None), (s+'Kn', s+'tibia', None), (s+'An', s+'foot', rot([1, 0, 0], 90))]
def clip(f, rec, a, b):
    q = f['CMU_' + rec]['walkers/walker_0']; P = q['body_positions'][:].T.reshape(-1, 31, 3); Q = q['body_quaternions'][:].T.reshape(-1, 31, 4); n = len(P); i0, i1 = max(0, round(a / DT)), min(n, round(b / DT) + 1); P, Q = P[i0:i1, :, [1, 2, 0]], mul(UP, Q[i0:i1])
    d = P[-1, 0] - P[0, 0]; h = P[0, I['lfemur']] - P[0, I['rfemur']]; face = np.array([-h[2], 0, h[0]]); d = d if np.hypot(d[0], d[2]) > 1 else face; an = np.arctan2(d[0], d[2]); R = rot([0, 1, 0], -np.degrees(an)); c, s = np.cos(-an), np.sin(-an)
    P = P - [P[0, 0, 0], 0, P[0, 0, 2]]; P = np.stack([P[..., 0] * c + P[..., 2] * s, P[..., 1], -P[..., 0] * s + P[..., 2] * c], -1); Q = mul(R, Q); out = []
    for _, body, fix in MAP:
        k = Q[:, I[body]]; k = k if fix is None else mul(k, fix); k = k / np.linalg.norm(k, axis=1, keepdims=True)
        for i in range(1, len(k)):
            if (k[i] * k[i - 1]).sum() < 0: k[i:] *= -1
        out.append(k)
    foot = []
    for s in 'lr':  # is this foot on the ground? low and nearly still
        t = P[:, I[s + 'toes']]; v = np.linalg.norm(np.gradient(t, DT, axis=0), axis=1); low = np.percentile(t[:, 1], 4); g = (v < .75) & (t[:, 1] < low + .07); g = np.convolve(np.r_[0, g, 0], [1, 1, 1])[1:-1][1:-1] >= 2; foot.append(g)
    return P[:, 0], np.stack(out, 1)[..., [1, 2, 3, 0]], np.stack(foot, 1)
if __name__ == '__main__':
    f = h5py.File(sys.argv[1], 'r'); spec = json.load(open(sys.argv[2] if len(sys.argv) > 2 else HERE + '/clips.json')); head, blob = {}, bytearray()
    for name, (rec, a, b, *note) in spec.items():
        P, Q, G = clip(f, rec, a, b); head[name] = dict(n=len(P), o=len(blob), rec=rec); blob += P.astype('<f4').tobytes() + np.round(Q * 32767).astype('<i2').tobytes() + G.astype('u1').tobytes(); blob += b'\0' * (-len(blob) % 4); print(f'{name:14s} {rec} {len(P) * DT:5.2f} s  travels {np.hypot(*(P[-1] - P[0])[[0, 2]]):.1f} m')
    js = json.dumps(dict(dt=DT, joints=[m[0] for m in MAP], clips=head)).encode(); js += b' ' * (-len(js) % 4); open(HERE + '/clips.bin', 'wb').write(struct.pack('<I', len(js)) + js + bytes(blob)); print(len(blob) // 1000, 'KB')
