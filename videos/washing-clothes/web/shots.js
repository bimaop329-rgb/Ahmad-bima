// ---------- "Ever washed clothes by hand?" ----------
const SHOTS = [];
// play an old scene on the new clock: map = [[new time, old time], ...]
const re = (start, end, tr, key, map, over) => SHOTS['push']({ start, end, tr, draw(ctx, lt, t) { const o = kf(t, map, x => x); SCENES[key].draw(ctx, o - SCENES[key].start, o); if (over) over(ctx, t); } });

function tee(ctx, x, y, s, col, sway = 0) {
  ctx.save(); ctx.translate(x, y); ctx.transform(1, 0, sway, 1, 0, 0); ctx.scale(s, s);
  path(ctx, [[-60, 0], [-125, 45], [-95, 95], [-62, 75], [-62, 200], [62, 200], [62, 75], [95, 95], [125, 45], [60, 0], [25, 18], [-25, 18]]); fillStroke(ctx, col, 9); ctx.fillStyle = 'rgba(30,10,40,.14)'; ctx.fillRect(22, 30, 38, 165); ctx.restore();
}
function drawYard(ctx, cam, t) {
  applyCam(ctx, cam, .2); drawSky(ctx, '#45b0ee', '#d6f1fb'); drawCloud(ctx, 250 + t * 8, 230, 100, 1); drawCloud(ctx, 880 + t * 6, 330, 80, 3);
  applyCam(ctx, cam, .5); ellipse(ctx, 180, 1250, 700, 420); fillStroke(ctx, '#8ed06a', 10); ellipse(ctx, 950, 1290, 650, 380); fillStroke(ctx, '#7cc45c', 10);
  applyCam(ctx, cam, 1); ctx.fillStyle = '#66b04a'; ctx.fillRect(-700, 1120, 2500, 1600); line(ctx, -700, 1120, 1800, 1120, 10);
  for (const x of [-20, 1100]) line(ctx, x, 420, x, 1130, 30, INK), line(ctx, x, 420, x, 1130, 16, '#a8703c');
  ctx.beginPath(); ctx.moveTo(-20, 450); ctx.quadraticCurveTo(540, 560, 1100, 450); ctx.lineWidth = 8; ctx.strokeStyle = INK; ctx.stroke();
  const w = Math.sin(t * 2.2) * .09; tee(ctx, 180, 490, 1.05, '#ffcf3f', w); tee(ctx, 905, 488, 1.05, '#ff7a8a', w * .8);
}
function drawBasin(ctx, t) {
  foam(ctx, 1165, t);
  const p = () => { path(ctx, [[60, 1190], [1020, 1190], [930, 1560], [150, 1560]]); };
  p(); ctx.fillStyle = '#9fb4c8'; ctx.fill(); ctx.save(); p(); ctx.clip(); ctx.fillStyle = 'rgba(30,40,80,.2)'; ctx.fillRect(760, 1100, 400, 600); for (let y = 1290; y < 1560; y += 95) line(ctx, 0, y, 1080, y, 9, 'rgba(40,60,90,.35)'); ctx.restore(); p(); fillStroke(ctx, null, 13);
  rrect(ctx, 25, 1160, 1030, 60, 30); fillStroke(ctx, '#c4d4e2', 12);
}
const suds = (ctx, t, a) => { for (let i = 0; i < 12; i++) { const k = (t * 1.1 + i / 12) % 1, sd = i % 2 ? 1 : -1; ctx.save(); ctx.globalAlpha = a * (1 - k); circle(ctx, 540 + sd * (60 + k * (150 + i * 28)), 1100 - Math.sin(k * 2.5) * (150 + (i * 53) % 190), 12 + (i * 7) % 22); fillStroke(ctx, 'rgba(255,255,255,.85)', 5, '#5aa9d0'); ctx.restore(); } };
// hero washing; up = 0 scrubbing .. 1 hands out of the water
function washing(ctx, t, up, face) {
  const ph = Math.sin(t * 14) * (1 - up), wig = Math.sin(t * 9) * .05;
  const L = [lerp(-.17 + ph * .06, -.3, up), lerp(-.41, -.5, up)], R = [lerp(.17 + ph * .06, .3, up), lerp(-.41, -.5, up)];
  ctx.save(); ctx.beginPath(); ctx.rect(-900, -900, 3000, 2350); ctx.clip();
  drawStick(ctx, C(HERO, { x: 540, y: 1560 - Math.abs(ph) * 12, s: 1050, shadow: false, lean: ph * .03, armLen: 1.12, arms: { L: { ik: L, bend: -1 }, R: { ik: R, bend: -1 } }, prop: up > .3 ? handProp(.36 * clamp(up), 1, .12 + wig) : undefined, face, headTilt: ph * .04 })); ctx.restore();
  if (up < .5) { tee(ctx, 540 + ph * 65, 1035, 1.0, '#e8372c', ph * .25); suds(ctx, t, 1); }
  drawBasin(ctx, t);
}
// 1 hook
SHOTS.push({ start: 0, end: 3.2, tr: 'whip', draw(ctx, lt, t) {
  const up = kf(t, [[1.88, 0], [2.2, 1, backOut]]), z = kf(t, [[2.62, 0], [2.84, 1, easeOut]]), cam = mkCam(t, lt, 3.2, 1.0, 1.08); cam.x = lerp(cam.x, 800, z); cam.y = lerp(cam.y, 905, z); cam.z += z * .95;
  const sh = t > 2.84 ? shake(t * 3, 16 * Math.max(0, 1 - (t - 2.84) * 4), 3) : [0, 0]; cam.x += sh[0]; cam.y += sh[1];
  drawYard(ctx, cam, t); applyCam(ctx, cam); washing(ctx, t, up, up > .5 ? { eyes: 'wide', look: [1, 0], mouth: 'o', browUp: 1 } : { eyes: 'normal', look: [Math.sin(t * 14) * .5, .8], mouth: 'smirk', browAng: .2 });
} });
// 2 three to five minutes
SHOTS.push({ start: 3.2, end: 6.0, tr: 'whip', draw(ctx, lt, t) {
  const o = kf(t, [[3.2, 15.65], [5.4, 17.7]], x => x); SCENES.F.draw(ctx, o - 15.65, o);
  const k = popIn(t, 5.0); applyCam(ctx, mkCam(t, lt, 2.8, 1, 1.05)); label(ctx, '3-5 MIN', 270, 760, 80, '#ffe14d', INK, -.05, k);
} });
// 3 not a sponge
re(6.0, 8.45, 'whip', 'B', [[6.0, 4.2], [8.0, 6.2], [8.45, 6.6]]); // counted by make.sh: SHOTS.push
// 4 way weirder
SHOTS.push({ start: 8.45, end: 10.25, tr: 'cut', draw(ctx, lt, t) {
  bg2(ctx, '#2b1747', '#0c0618'); const z = kf(t, [[8.45, 1], [9.3, 1.12], [9.5, 1.55, easeOut], [10.25, 1.62]]), cam = mkCam(t, lt, 2, 1, 1, 5); cam.z = z; cam.y = lerp(960, 850, inv(1.1, 1.55, z)); applyCam(ctx, cam);
  const g = ctx.createRadialGradient(540, 800, 80, 540, 800, 640); g.addColorStop(0, 'rgba(190,130,255,.75)'); g.addColorStop(1, 'rgba(120,60,220,0)'); ctx.fillStyle = g; ctx.fillRect(-300, 0, 1700, 1700);
  const w = t > 9.36; drawStick(ctx, C(HERO, { x: 540, y: 1680, s: 1150, shadow: false, headTilt: w ? Math.sin(t * 30) * .015 : -.08, arms: { L: [.5, 2.0], R: [.5, 2.0] }, prop: handProp(.24, 1, .1), face: { eyes: w ? 'wide' : 'half', look: w ? [0, 0] : [-1, 0], mouth: w ? 'grin' : 'smirk', browAng: .35, browOne: w ? 0 : 1 } }));
  ctx.setTransform(1, 0, 0, 1, 0, 0); const v = ctx.createRadialGradient(540, 860, 420, 540, 860, 1150); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.75)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
} });
// 5 the doctors' clue
re(10.25, 11.35, 'whip', 'C', [[10.25, 7.1], [10.8, 7.9], [11.35, 8.45]]); // counted by make.sh: SHOTS.push
re(11.35, 15.0, 'cut', 'D', [[11.35, 8.75], [12.0, 9.5], [12.56, 10.24], [14.2, 11.6], [15.0, 12.4]]); // counted by make.sh: SHOTS.push
// 6 who is doing this? a puppeteer
SHOTS.push({ start: 15.0, end: 16.75, tr: 'whip', draw(ctx, lt, t) {
  const cam = mkCam(t, lt, 1.7, 1.12, 1.0); applyCam(ctx, cam); sunRays(ctx, 540, 700, t, 1, '#c93a4b', '#ad2c40');
  const d = kf(t, [[15.55, 0], [15.85, 1, backOut]]), jig = Math.sin(t * 16) * .05 * d, S = 850, Y = 1690, hy = -.62, hx = .33;
  // shadow puppeteer
  ctx.save(); ctx.translate(0, lerp(-700, 0, d)); drawHand(ctx, 540, -120, 520, { rot: Math.PI + Math.sin(t * 5) * .06, arm: 2, col: '#1a1020', lw: .014 });
  line(ctx, 200, 420, 880, 420 + jig * 300, 40, INK); line(ctx, 200, 420, 880, 420 + jig * 300, 22, '#8a5a34'); ctx.restore();
  if (d > .05) for (const sd of [-1, 1]) line(ctx, 540 + sd * 335, lerp(-280, 420, d), 540 + sd * hx * S, Y + (hy + sd * jig - .16) * S, 7, '#fff');
  drawStick(ctx, C(HERO, { x: 540, y: Y, s: S, armLen: 1.12, arms: { L: { ik: [-hx, hy - jig], bend: -1 }, R: { ik: [hx, hy + jig], bend: -1 } }, prop: handProp(.3, 1, .05), headTilt: jig, face: { eyes: 'wide', mouth: t < 15.8 ? 'o' : 'teeth', look: [0, t > 15.8 ? -1 : 0], browUp: 1, browAng: -.3 }, legs: { L: [.15 + jig * 3, -.1], R: [.15 - jig * 3, -.1] } }));
  for (const [x, y, a] of [[130, 700, 15.9], [950, 700, 16.05]]) { const k = popIn(t, a); if (k > 0) { ctx.save(); ctx.translate(x, y); ctx.scale(k, k); text(ctx, '?', 0, 0, 190, '#ffe14d', INK, 26); ctx.restore(); } }
} });
// 7 mechanism
re(16.75, 18.25, 'cut', 'E', [[16.75, 14.05], [17.1, 14.5], [18.25, 15.65]]); // counted by make.sh: SHOTS.push
re(18.25, 19.1, 'cut', 'F', [[18.25, 17.6], [19.1, 18.9]]); // counted by make.sh: SHOTS.push
re(19.1, 21.5, 'cut', 'G', [[19.1, 19.6], [20.8, 21.3], [21.5, 22.0]]); // counted by make.sh: SHOTS.push
re(21.5, 24.1, 'whip', 'H', [[21.5, 22.1], [22.16, 22.75], [22.8, 23.5], [23.7, 24.6], [24.1, 25.0]]); // counted by make.sh: SHOTS.push
re(24.1, 26.0, 'whip', 'I', [[24.1, 25.1], [24.7, 25.6], [26.0, 25.98]]); // counted by make.sh: SHOTS.push
// 8 tire, then the fingers
SHOTS.push({ start: 26.0, end: 31.2, tr: 'whip', draw(ctx, lt, t) {
  const hit = t > 26.55 ? Math.max(0, 1 - (t - 26.55) * 4) : 0, sh = shake(t * 3, 26 * hit, 3), cam = mkCam(t, lt, 5, 1.0, 1.07); cam.x += sh[0]; cam.y += sh[1];
  bg2(ctx, '#c7d6e8', '#8fa9c6'); applyCam(ctx, cam); ctx.fillStyle = '#59606e'; ctx.fillRect(-500, 1130, 2100, 1500); line(ctx, -500, 1130, 1600, 1130, 12);
  const mv = kf(t, [[28.6, 0], [29.0, 1]]), dn = kf(t, [[26.1, -1200], [26.55, 0, easeIn]]), x = lerp(540, 800, mv), sz = lerp(1.35, 1, mv), hd = kf(t, [[29.3, -1200], [29.75, 0, easeIn]]);
  ellipse(ctx, x, 1170, 280 * sz, 62); fillStroke(ctx, '#5cc4ec', 9); if (mv > .5) { ellipse(ctx, 285, 1170, 250, 60); fillStroke(ctx, '#5cc4ec', 9); }
  const spray = (sx, k0, wd) => { for (let i = 0; i < 16; i++) { const sd = i % 2 ? 1 : -1, k = (t * 1.9 + i / 16) % 1; drop(ctx, sx + sd * (wd + k * (130 + (i * 47) % 150)), 1140 - Math.sin(k * Math.PI) * (110 + (i * 31) % 170), 44 * (1 - k * .5), sd * .7, k0 * (1 - k * .6)); } };
  const roll = t > 27.2 ? (t - 27.2) * 420 : 0; drawTire(ctx, x, 1165 - 700 * sz + dn, 350 * sz, 700 * sz, roll);
  // water running through the grooves
  const g = at(t, 27.35, .2); if (g > 0) { for (let i = 0; i < 10; i++) { const k = (t * 1.6 + i / 10) % 1, sd = i % 2 ? 1 : -1; drop(ctx, x + sd * lerp(20, 165 * sz, k), 1165 - 640 * sz + ((i * 137) % 560) * sz - k * 40, 34, sd * 1.9, g * Math.sin(Math.PI * k)); } spray(x, g, 170 * sz); }
  if (t > 29.2) { ctx.save(); ctx.translate(285, 1160 + hd); drawHand(ctx, 0, -640, 660, { rot: Math.PI, wr: 1, arm: 2, lw: .016 }); ctx.restore(); if (t > 29.8) spray(285, at(t, 29.8, .2), 130); }
  const e = popIn(t, 30.6); if (e > 0) { ctx.save(); ctx.translate(555, 640); ctx.scale(e, e); circle(ctx, 0, 0, 88); fillStroke(ctx, '#ffe14d', 11); line(ctx, -38, -18, 38, -18, 18); line(ctx, -38, 22, 38, 22, 18); ctx.restore(); }
} });
// 9 the test, then the twist
re(31.2, 35.75, 'whip', 'K', [[31.2, 30.5], [32.1, 31.0], [34.3, 34.05], [35.75, 34.64]]); // counted by make.sh: SHOTS.push
re(35.75, 39.3, 'cut', 'L', [[35.75, 34.66], [36.4, 35.2], [37.95, 35.5], [38.5, 36.1], [39.3, 36.45]]); // counted by make.sh: SHOTS.push
// 10 who is right?
SHOTS.push({ start: 39.3, end: 41.7, tr: 'whip', draw(ctx, lt, t) {
  applyCam(ctx, mkCam(t, lt, 2.4, 1.0, 1.12)); sunRays(ctx, 540, 800, t, 1, '#38b6a6', '#2b9f92');
  const L = kf(t, [[39.4, -1], [39.75, -1], [39.9, 1], [40.35, 1], [40.5, -1], [40.9, -1], [41.0, 0]]);
  const k1 = popIn(t, 39.42), k2 = popIn(t, 39.7), big = s => 1 + .12 * clamp(s * L);
  ctx.save(); ctx.translate(265, 430); ctx.scale(big(-1), big(-1)); label(ctx, 'IT HELPS', 0, 0, 54, '#fff', '#1d8a55', -.06, k1); ctx.restore();
  ctx.save(); ctx.translate(790, 430); ctx.scale(big(1), big(1)); label(ctx, 'NO EFFECT', 0, 0, 54, '#fff', '#cc3b2a', .06, k2); ctx.restore();
  const sr = kf(t, [[40.95, 0], [41.2, 1, backOut]]);
  drawStick(ctx, C(HERO, { x: 540, y: 1690, s: 1130, shadow: false, headTilt: L * .1, arms: { L: [lerp(.9, 1.1, sr), lerp(1.6, .9, sr)], R: [lerp(.9, 1.1, sr), lerp(1.6, .9, sr)] }, prop: handProp(.26, 1, .1 + sr * .4), face: { eyes: 'wide', look: [L, -.5], mouth: sr > .5 ? 'smirk' : 'o', browOne: sr > .5 ? 1 : 0, browUp: .5 } }));
} });
// 11 back to the laundry
SHOTS.push({ start: 41.7, end: 44.55, tr: 'whip', draw(ctx, lt, t) {
  const up = kf(t, [[43.4, 0], [43.75, 1, backOut]]), cam = mkCam(t, lt, 2.8, 1.0, 1.12); drawYard(ctx, cam, t); applyCam(ctx, cam);
  washing(ctx, t, up, up > .5 ? { eyes: 'normal', look: [Math.sin(t * 6) > 0 ? 1 : -1, -.1], mouth: 'grin', browUp: .7 } : { eyes: 'happy', mouth: 'smile' });
  if (t > 43.85) for (const [x, y, d] of [[170, 700, 0], [905, 700, .1], [760, 560, .2]]) sparkle(ctx, x, y, 70, at(t, 43.85 + d, .15));
} });
// 12 rain tires
re(44.55, 46.72, 'cut', 'N', [[44.55, 40.35], [46.72, 42.52]]); // counted by make.sh: SHOTS.push
