// The shared stage for every Short: light, sky, ground, camera moves, pose timing and the film loop. A new Short writes only its place, its people and its story.
//   light('day')            one of LIGHT below, sun and shade and air together
//   sky('day')              painted sky with clouds that fits the light
//   ground(cols, tile)      painted floor, 160 x 160 m
//   shot(s, e, pos, look, o)   camera keys for one shot: arrives with a fast swing, creeps in, leaves with a fast swing
//   film(SHOTS, o)          plays the shots: { s, act(t), cam, sh(t), z }, blurred swings, captions, soft edge
import { T, S, R, cam, sun, hemi, out, VW, VH, shoot, add, mat, tex, strokes, clouds, io, sine, at, path3, caption } from '/engine/short/core.js';
export const LIGHT = {          // sun colour, strength, direction | sky light, ground light, strength | air colour, near, far | sky top, sky low
  day:    { sun: ['#ffdca0', 3.9, [-34, 33, 22]], hemi: ['#a9c8f5', '#7d5a48', 1.15], fog: ['#a9c4d8', 80, 420], sky: ['#1f5fb8', '#bfe0ef'] },
  golden: { sun: ['#ffb45e', 4.2, [-40, 15, 18]], hemi: ['#b9a8e0', '#8a5638', 1.05], fog: ['#e8b98a', 60, 340], sky: ['#3d5aa8', '#ffcf8f'] },
  grey:   { sun: ['#dfe6f2', 2.2, [-18, 40, 20]], hemi: ['#b8c6da', '#6a645e', 1.7], fog: ['#b4bfcb', 50, 260], sky: ['#6f86a3', '#cdd6de'] },
  night:  { sun: ['#9db8ff', 1.9, [26, 34, 16]], hemi: ['#4a5fae', '#2b2540', 1.05], fog: ['#1d2750', 40, 240], sky: ['#0b1234', '#38508f'] },
  lamp:   { sun: ['#ffc46a', 3.4, [-10, 22, 16]], hemi: ['#5a4f86', '#5a3424', .95], fog: ['#2a1c2c', 30, 160], sky: ['#171028', '#4a2c34'] } };
let NOW = LIGHT.day;
export const light = name => { const q = NOW = typeof name === 'string' ? LIGHT[name] : name; sun.color.set(q.sun[0]); sun.intensity = q.sun[1]; hemi.color.set(q.hemi[0]); hemi.groundColor.set(q.hemi[1]); hemi.intensity = q.hemi[2]; S.fog = new T.Fog(...q.fog); return q; };
export const sky = (name = 'day', o = {}) => { const q = LIGHT[name] || name, dark = name === 'night' || name === 'lamp', r = rng(o.seed || 5), W = 4096, H = 2048, L = []; for (let i = 0; i < 6; i++) r();
  const n = o.n ?? 26; for (let i = 0; i < n; i++) { const s = 16 + r() * 26; L.push([120 + (i + r() * .6) / n * (W - 240), H * (.475 - r() * .13) , s]); }      // small and many: the camera sees only a slice of the sky
  const m = new T.Mesh(new T.SphereGeometry(500, 48, 28), new T.MeshBasicMaterial({ side: T.BackSide, fog: false, map: tex(W, H, (c, w, h) => { const g = c.createLinearGradient(0, h * .28, 0, h * .51); g.addColorStop(0, q.sky[0]); g.addColorStop(1, q.sky[1]); c.fillStyle = g; c.fillRect(0, 0, w, h); clouds(c, w, h, L, { seed: o.seed || 9, ...(dark ? { cols: [[22, 28, 66], [52, 66, 120], [110, 128, 190]] } : {}) }); }) })); m.rotation.y = Math.PI / 2; S.add(m); return m; };
export const ground = (cols = ['#b59a72', '#8f7652', '#d4bb8e'], tile = 14, size = 160) => { const m = add(S, new T.PlaneGeometry(size, size), mat({ map: tex(1024, 1024, (c, w, h) => { c.fillStyle = cols[0]; c.fillRect(0, 0, w, h); strokes(c, w, h, cols.slice(1), 1500, 46, 4, .3, .2); strokes(c, w, h, ['#3a2a22'], 90, 30, 2, .3, 1.1, 5); }, tile) }), [0, 0, 0], [-Math.PI / 2, 0, 0]); m.castShadow = false; return m; };
// ---- timing. ONE way to change a pose: small dip the wrong way, fast move, a little too far, settle
export const pose = (t, a, d = .26) => { const u = (t - a) / d; return u <= 0 ? 0 : u < .25 ? -.09 * Math.sin(u * 2 * Math.PI) : u < 1 ? lerp(-.09, 1, backOut((u - .25) / .75)) : 1; };
export const fade = (t, a, k = 9) => t > a ? Math.exp(-(t - a) * k) : 0;          // 1 at the hit, then gone: for shakes, squashes, dust
export const breath = (t, n = 0) => .006 * Math.sin(t * 2.2 + n * 1.7);           // nobody is ever frozen
// ---- camera. side: where the swing comes from and goes to ('l', 'r', 'u', 'd' or null for a plain cut). creep: how much closer it gets during the shot
const SW = { l: [-3, 0], r: [3, 0], u: [0, 3], d: [0, -2.5] };
export const shot = (s, e, pos, look, o = {}) => { const { fov = 50, creep = .07, from = 'l', to = 'l', end = pos } = o, k = [], go = (p, v, f) => v ? [p[0] + SW[v][0] * f, p[1] + SW[v][1] * f, p[2]] : p, F = p => [...p, fov], near = end.map((v, i) => lerp(v, look[i], creep));
  const A = from && e - s > .7 ? .22 : 0, B = to && e - s > .7 ? .16 : 0; if (A) k.push([s, F(go(pos, from, .6)), go(look, from, 1)], [s + A, F(pos), look, easeOut]); else k.push([s, F(pos), look]);
  k.push([e - B, F(near), look, sine]); if (B) k.push([e, F(go(near, to, -.6)), go(look, to, -1), easeIn]); return k; };
// ---- the loop
export const film = async (SHOTS, { before = () => { }, edge = .5, captions = true } = {}) => {
  const warpT = await fetch('/warp.json').then(r => r.ok ? r.json() : null).catch(() => null), warp = t => { if (!warpT) return t; const i = Math.min(warpT.length - 2, Math.floor(t * 50)); return lerp(warpT[i], warpT[i + 1], t * 50 - i); };   // pictures moved to a newer recording
  const P3 = (h, t) => typeof h.cam === 'function' ? h.cam(t) : path3(h.cam, t);      // cam may also be a function of time: [x, y, z, fov, look x, y, z]
  const now = t => SHOTS.findLast(s => t >= s.s - .001) || SHOTS[0];
  const aim = (t, h) => { const p = P3(h, t), j = shake(t * 3.2, h.sh ? h.sh(t) : 0, 3), d = shake(t * .35, .02, 1, 2), ro = h.roll ? h.roll(t) : 0; cam.fov = p[3]; cam.position.set(p[0] + j[0] + d[0], p[1] + j[1] + d[1], p[2]); cam.up.set(Math.sin(ro), Math.cos(ro), 0); cam.lookAt(p[4] + j[0], p[5] + j[1], p[6]); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); };
  const draw = (t, h) => { before(t, h); aim(t, h); const z = h.z || 14, L = NOW.sun[2], q = P3(h, t), c = sun.shadow.camera; sun.position.set(q[4] + L[0], L[1], q[6] + L[2]); sun.target.position.set(q[4], 0, q[6]); sun.target.updateMatrixWorld(); c.left = c.bottom = -z; c.right = c.top = z; c.near = 1; c.far = 140; c.updateProjectionMatrix(); h.act(t, h); shoot(); };
  const speed = (t, h) => { const g = u => { aim(u, h); return [cam.position.clone(), cam.getWorldDirection(new T.Vector3()).clone()]; }, a = g(t), b = g(t + 1 / 60); return a[1].angleTo(b[1]) * 56 + a[0].distanceTo(b[0]) * 2.4; };
  window.renderAt = T0 => { const t = warp(T0), h = now(t), m = speed(t, h), n = window.FAST ? 1 : m > 3 ? 9 : m > 1.1 ? 5 : 1; out.setTransform(1, 0, 0, 1, 0, 0); for (let i = 0; i < n; i++) { draw(t + (n > 1 ? i / n * .5 / 30 : 0), h); out.globalAlpha = 1 / (i + 1); out.drawImage(R.domElement, 0, 0, VW, VH); } out.globalAlpha = 1;
    if (edge) { const g = out.createRadialGradient(540, 880, 560, 540, 960, 1220); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(14,6,18,${edge})`); out.fillStyle = g; out.fillRect(0, 0, VW, VH); } if (captions) caption(T0); }; };
