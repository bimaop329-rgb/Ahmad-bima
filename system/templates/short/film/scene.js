// TITLE. A working start: change the place, the people and the shots. Times come from words.json (made from the finished voice).
import { S, add, box, mat, tex, blocks, Fig, crowd, dustIn, hash, at } from '/engine/short/core.js';
import { KING, CHEF, PIRATE, CAVEMAN, SCIENTIST, VIKING, PHARAOH, GRANDMA, GIRL } from '/engine/short/cast2.js';
import { light, sky, ground, shot, pose, fade, breath, film } from '/engine/short/stage.js';
light('day'); sky('day'); ground();
// ---- the place (three layers of depth: near, action, far)
const stone = mat({ map: tex(1024, 512, (c, w, h) => blocks(c, w, h, 9, 5, ['#c9b48c', '#b39a70', '#dcc9a2', '#a08a64'], { crack: 9, hatch: 40 })) });
add(S, box(30, 7, 1), stone, [0, 3.5, -9]); for (const x of [-4.2, 4.2]) add(S, box(1.2, 4.6, 1.2), stone, [x, 2.3, -4]);
// ---- the people
const hero = new Fig(S, VIKING, 1.9), dust = dustIn(S, 16), WHO = [KING, CHEF, PIRATE, CAVEMAN, SCIENTIST, PHARAOH, GRANDMA, GIRL];
const fans = crowd(8, [n => ({ arms: { L: [-.14, -.45, 1], R: [.14, -.45, -1] }, face: { eyes: 'open', mouth: 'smile', up: .4 } }), n => ({ arms: { L: [-.27, -.9, 1], R: [.25, -.95, -1] }, hands: 'open', face: { eyes: 'wide', mouth: n % 2 ? 'shout' : 'o', up: 1.1 } })], 1.78, n => WHO[n]);
const ROW = [...Array(22)].map((_, i) => [(i % 11 - 5) * 1.05 + hash(i) * .3, 0, -6 - Math.floor(i / 11) * 1.1, i * 5 % 8]), HIT = 2.3;
const people = t => fans(ROW.map(([x, , z, n], i) => ({ p: [x, Math.abs(Math.sin(t * 7 + i)) * .07 * at(t, HIT, .2), z], n, k: t > HIT + .05 + hash(i) * .25 ? 1 : 0, r: breath(t, i) * 3 })));
// ---- the shots: one action each. act(t) sets everybody for this moment
const calm = t => { people(t); dust(-1); hero.set([0, 0, 0], { hip: [0, breath(t)], arms: { L: [-.16, -.44, 1], R: [.16, -.44, -1] }, face: { eyes: t > 1.2 ? 'squint' : 'open', mouth: 'smile', up: .5 } }); };
const jump = t => { people(t); const k = pose(t, HIT), h = fade(t, HIT + .2); dust(t - HIT - .1, 0, 0, .3, .5); hero.set([0, 0, 0], { hip: [0, .05 * h + breath(t)], lean: .05 * k, tilt: -.06 * k, arms: { L: [lerp(-.16, -.3, k), lerp(-.44, -.95, k), 1], R: [lerp(.16, .3, k), lerp(-.44, -.95, k), -1] }, hands: k > .5 ? 'open' : 'grip', face: k > .4 ? { eyes: 'wide', mouth: 'shout', up: 1.3 } : { eyes: 'open', mouth: 'smile', up: .5 } }); };
await film([
  { s: 0, act: calm, cam: shot(0, 2, [.3, 1.5, 5.2], [0, 1.15, 0], { from: null }) },
  { s: 2, act: jump, cam: shot(2, 4, [-.8, 1.0, 6.4], [0, 1.25, 0], { to: null }), sh: t => fade(t, HIT + .15) * .08 } ]);
