// THE YARD: proof of the new look (00_BIBLE/visual-spec.md). Our drawn hero inside a place that was really built, lit and rendered in Blender (sets3d/yard.py). No words, 14 s.
import { T, S, shot, scr, loadPerson, sm, cl, LOOK } from '/engine/stage3.js'; import { actor, gait, camera, flow, cling } from '/engine/acting.js'; import { plate, touch } from '/engine/plate.js'; import { weight } from '/engine/counter.js';
LOOK.clean = 1; const P = Object.fromEntries(await Promise.all(['wide', 'porch', 'low', 'high'].map(async n => [n, await plate('/plates/' + n, { mood: 'yard_' + n })])));
const [B, X] = await Promise.all(['CHAR_TOBI_v10', 'CHAR_MAX_v05'].map(n => loadPerson(n))), sin = Math.sin, PI = Math.PI;
const BAR = [1.75, .31, -.35], gx = z => { const a = [[8, 1.4], [4, .35], [2, -1.0], [.6, -2.6]]; for (let i = 0; i < 3; i++) if (z >= a[i + 1][0]) { const [p, q] = [a[i + 1], a[i]]; return p[1] + (q[1] - p[1]) * (z - p[0]) / (q[0] - p[0]); } return -2.6; };
const W8 = weight([{ t: 7.0, n: 1, from: () => scr(-2.95, 1.98, -.5) }]); // the first laugh of the day
const film = (t, p, cam, folk, o = {}) => { folk.forEach(([w, f]) => { w.pose(f); cling(w, f); }); shot(t, { set: P[p], cam: P[p].cam(cam), people: folk, focus: o.focus || [0, .8, 0], shadowSize: o.shadow || 5, contact: touch(...folk.map(f => f[0])), ...o }); W8(t); };
const HAPPY = { happy: 1, open: .7, smile: 1, brow: .5, lid: 0 }, GRIT = { grit: .9, lid: .15, brow: -.6, angry: .6, red: .5 }, onBar = s => () => [BAR[0] + s * .24, BAR[1] + .046, BAR[2] + .022];
// 1 · wide, the place: he marches down the path, proud of himself
const walk = t => { const g = gait(t, { from: [-1.75, .04, 1.25], to: [-.35, .05, 3.05], t0: 0, t1: 2.9, L: .52, style: 'walk' }); return flow(t => ({ ...gait(t, { from: [-1.75, .04, 1.25], to: [-.35, .05, 3.05], t0: 0, t1: 2.9, L: .52, style: 'walk' }), face: { smile: 1, brow: .6, lid: .25 }, gaze: [1.6, 1.4, 6], gazeK: .7, chest: g.chest }), t); };
// 2 · low: a real black barbell in the grass. He grabs it, pulls, nothing moves
const lift = actor({ at: [1.75, .02, -.95], ry: 0, L: [.3, 1.0, .12], R: [-.3, 1.0, .12], face: { smile: .7, lid: .3, brow: .4 }, gaze: BAR, LF: [.2, 0, .1], RF: [-.2, 0, .1] }, [
  [3.45, { L: [.22, 1.12, .34], R: [-.22, 1.12, .34], lf: 'open', rf: 'open', ch: [-.08, 0, 0], sq: 1.02, face: { smile: .8, lid: .4, brow: .2 } }, { d: .14, a: .1 }],
  [4.05, { hip: [0, -.40, -.16], pel: [.5, 0, 0], sp: [.32, 0, 0], ch: [.25, 0, 0], L: onBar(1), R: onBar(-1), Lw: 1, Rw: 1, lf: 'hold', rf: 'hold', face: { lid: .35, brow: -.4 } }, { d: .18, a: .12 }],
  [4.75, { hip: [0, -.29, -.27], pel: [.45, 0, 0], sp: [.16, 0, 0], ch: [.1, 0, 0], face: GRIT, tremble: 1, gk: 0, sq: 1.05 }, { d: .12, a: .16, k: .2 }],
  [5.7, { hip: [.05, -.27, -.31], ch: [.02, .1, .12], hd: [-.2, 0, .12], face: { ...GRIT, squeeze: 1 }, tremble: 1.6, sq: 1.08 }, { d: .12, a: .1 }]], { seed: 3 });
// 3 · the brother on the porch
const max = actor({ at: [-3.18, .47, -.8], ry: .3, L: [.2, 1.12, .22], R: [-.16, 1.1, .24], re: [-.8, -.6, .1], gaze: [1.5, 1, 1.2], face: { lid: .5, smirk: .6, brow: .3 } }, [
  [7.0, { hip: [0, -.03, -.06], sp: [-.12, 0, 0], ch: [-.2, .1, .06], hd: [-.16, 0, .08], L: [.5, 1.32, .5], lf: 'point', R: [-.02, 1.02, .22], rf: 'flat', face: HAPPY, sq: 1.03 }, { d: .12, a: .12, k: .18 }],
  [7.45, { hip: [0, -.1, .04], sp: [.2, 0, 0], ch: [.22, .1, .02], hd: [.06, 0, -.06], L: [.1, 1.0, .24], lf: 'flat', sq: .96, face: { ...HAPPY, open: 1 } }, { d: .14, a: .06 }],
  [7.85, { hip: [0, -.03, -.05], sp: [-.1, 0, 0], ch: [-.16, .1, -.05], sq: 1.03, face: HAPPY }, { d: .14, a: .06 }]], { seed: 9 });
// 4 · high: he lets go and falls over backwards into the grass
const drop = actor({ at: [1.75, .02, -.95], ry: 0, hip: [.05, -.27, -.33], pel: [.45, 0, 0], sp: [.1, 0, 0], ch: [.05, 0, .1], L: onBar(1), R: onBar(-1), Lw: 1, Rw: 1, lf: 'hold', rf: 'hold', LF: [.2, 0, .1], RF: [-.2, 0, .1], face: { ...GRIT, squeeze: 1 }, tremble: 1.5, gk: 0 }, [
  [9.35, { tremble: 0, hip: [0, -.3, -.42], pel: [-.3, 0, 0], sp: [-.1, 0, 0], ch: [-.1, 0, 0], Lw: 0, Rw: 0, L: [.62, 1.5, .3], R: [-.62, 1.5, .3], lf: 'open', rf: 'open', face: { ring: 1, wide: .8, brow: 1, lid: 0, open: .8, round: 1 }, LF: [.24, .25, .5], RF: [-.2, .4, .5] }, { d: .16, a: 0 }],
  [9.62, { hip: [0, -.68, -.6], pel: [-.15, 0, 0], sp: [.15, 0, 0], ch: [.05, 0, 0], L: [.42, .06, -.55], R: [-.42, .06, -.55], lf: 'flat', rf: 'flat', LF: [.26, .03, .32], RF: [-.24, .03, .36], sq: .9, face: { ring: 1, wide: .5, brow: .6, lid: 0 } }, { d: .16, a: 0, z: .4 }],
  [10.7, { hd: [.25, 0, .1], sp: [.3, 0, 0], sq: 1, gaze: BAR, gk: .6, face: { lid: .55, brow: -.5, sad: .7, frown: .4 } }, { d: .25, a: 0 }]], { seed: 5 });
window.renderAt = t => {
  if (t < 3) return film(t, 'wide', { zoom: 1 + .012 * t }, [[B, walk(t)]], { focus: [-1, .6, 2.2] });
  if (t < 6.4) { const k = sm((t - 4.6) / .16); return film(t, 'low', { zoom: 1 + .1 * k + .01 * (t - 3), pan: [.0, .02 * k], roll: 0 }, [[B, flow(lift, t)]], { focus: BAR, focal: 3.4, soft: .25 }); }
  if (t < 8.6) return film(t, 'porch', { zoom: 1.02 + .01 * (t - 6.4) }, [[X, flow(max, t)]], { focus: [-3.2, 1.2, -.8], focal: 4.6, soft: .3, who3: 1 });
  const d = t - 9.6, k = d > 0 && d < .5 ? .012 * Math.exp(-d * 10) * sin(d * 80) : 0; return film(t, 'high', { zoom: 1.0 + .012 * (t - 8.6), pan: [.0, k] }, [[B, flow(drop, t)], [X, flow(t => max(7.45 + ((t * 1.0) % .8) * .55), t)]], { focus: [0, .5, 0], shadow: 6 });
};
