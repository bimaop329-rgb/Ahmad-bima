// Scenes from the first wrinkly-fingers video; shots.js re-times them.
// ---------- "Why do your fingers wrinkle in water?" ----------
const C = (base, extra) => Object.assign({}, base, extra);
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const HERO = { cols: PAL.blue, hat: showerCap, belt: false };
const DOC = { cols: ['#ffffff', '#ffffff'], hat: docHat, belt: false };
const GAL = { cols: PAL.green, hat: curls, belt: false };
const mkCam = (t, lt, d, z0, z1, a = 4) => { const h = handheld(t, a); return { x: 540 + h[0], y: 960 + h[1], z: lerp(z0, z1, clamp(lt / d)), r: Math.sin(t * .6) * .008 }; };
const at = (t, a, d = .3) => clamp((t - a) / d);          // 0..1 starting at absolute time a
const popIn = (t, a, d = .28) => t < a ? 0 : backOut(at(t, a, d));
const SCENES = {}; let _n = 0;
const SC = { push: o => { SCENES['ABCDEFGHIJKLMN'[_n++]] = o; } };

// A hook: bath, wrinkly hands, superpower
SC.push({ start: 0, end: 3.0, tr: 'whip', draw(ctx, lt, t) {
  const pw = at(t, 2.16, .2), sh = t > 2.16 ? shake(t * 3, 22 * Math.max(0, 1 - (t - 2.16) * 3), 3) : [0, 0];
  const cam = mkCam(t, lt, 3, 1.0, 1.1); cam.x += sh[0]; cam.y += sh[1]; applyCam(ctx, cam);
  drawBathroom(ctx, t); sunRays(ctx, 540, 760, t, pw);
  const up = kf(t, [[0, .85], [.35, 1, backOut]]), wig = Math.sin(t * 9) * .05, y = 1560;
  const hy = lerp(-.45, -.5, up) - pw * .06;
  drawStick(ctx, C(HERO, { x: 540, y, s: 1050, shadow: false, armLen: 1.12, arms: { L: { ik: [-.3, hy + .02], bend: -1 }, R: { ik: [.3, hy], bend: -1 } }, prop: handProp(.36, 1, .12 + wig),
    face: t > 2.1 ? { eyes: 'wide', mouth: 'grin', browUp: 1 } : { eyes: 'normal', look: [Math.sin(t * 5) > 0 ? 1 : -1, -.1], mouth: 'o', browUp: .6 }, headTilt: Math.sin(t * 2) * .04 }));
  foam(ctx, 1170, t); duck(ctx, 880, 1140, .95, t); drawTub(ctx, 1200);
  if (pw > 0) for (const [x, y2, d] of [[150, 690, 0], [330, 560, .1], [760, 560, .15], [940, 700, .05]]) sparkle(ctx, x, y2, 75 * (.6 + .4 * Math.sin(t * 12 + d * 40)), at(t, 2.2 + d));
} });
// B the sponge myth
SC.push({ start: 3.0, end: 6.6, tr: 'whip', draw(ctx, lt, t) {
  bg2(ctx, '#58c4ea', '#1c7fc0'); applyCam(ctx, mkCam(t, lt, 3.6, 1, 1.08));
  const R = rng(4); for (let i = 0; i < 22; i++) { const by = 1900 - ((R() * 1900 + t * (90 + R() * 120)) % 2000); circle(ctx, R() * 1080, by, 10 + R() * 26); ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(255,255,255,.45)'; ctx.stroke(); }
  const sp = at(t, 5.5, .4), sw = ease(clamp((t - 4.4) / 1.6)), S = 820 + sw * 150 + Math.sin(t * 8) * 10 * sw, y = 1240;
  drawHand(ctx, 540, y, S, { col: mix(SKIN, '#ffd84a', sp), pores: sp, arm: 2, lw: .014 });
  ctx.save(); ctx.translate(540, y - S * .3); ctx.scale(S * .95, S * .95); drawFace(ctx, 0, 0, .19, { eyes: sw > .6 ? 'wide' : 'normal', look: [0, -.3], mouth: sw > .6 ? 'o' : 'smile', browUp: sw }, {}); ctx.restore();
  for (let i = 0; i < 14; i++) { const k = ((t * 1.1 + i / 14) % 1), sd = i % 2 ? 1 : -1, y0 = 420 + (i * 137) % 760; if (t > 3.5) drop(ctx, 540 + sd * lerp(560, S * .27, easeIn(k)), y0, 46 * (1 - k * .4), -sd * 1.57, Math.sin(Math.PI * k)); }
  crossOut(ctx, 540, 850, 260, at(t, 6.22, .2));
} });
// C doctors notice
SC.push({ start: 6.6, end: 8.6, tr: 'cut', draw(ctx, lt, t) {
  bg2(ctx, '#d9f0e4', '#9fd3c0'); applyCam(ctx, mkCam(t, lt, 2, 1.0, 1.12));
  for (let i = 0; i < 9; i++) line(ctx, i * 140 - 30, -300, i * 140 - 30, 1450, 5, 'rgba(70,140,120,.2)');
  ctx.fillStyle = '#6fa894'; ctx.fillRect(-500, 1450, 2100, 1000); line(ctx, -500, 1450, 1600, 1450, 10);
  rrect(ctx, 90, 300, 250, 320, 14); fillStroke(ctx, '#fff', 10); [70, 54, 40, 28].forEach((z, i) => text(ctx, ['E', 'F P', 'T O Z', 'L P E D'][i], 215, 365 + i * 68, z, INK));
  drawHand(ctx, 800, 1190, 560, { wr: 0, rot: .06, arm: 2, lw: .017 });
  const mv = kf(t, [[6.6, 0], [7.2, 1], [7.7, .6], [8.1, .85]]);
  drawStick(ctx, C(DOC, { x: 370, y: 1660, s: 1000, lean: .03, armLen: 1.25, arms: { L: [.5, -.6], R: { ik: [lerp(.2, .33, mv), -.68], bend: 1 } }, face: { eyes: t > 7.8 ? 'wide' : 'normal', look: [1, -.1], mouth: t > 7.8 ? 'o' : 'flat', browOne: 1, browUp: t > 7.8 ? 1 : 0 },
    prop: (c, k, h) => { if (k !== 'R') return; c.save(); c.translate(h[0], h[1]); c.rotate(.35); line(c, 0, 0, 0, -.12, .04, INK); line(c, 0, 0, 0, -.12, .02, '#c0392b'); circle(c, 0, -.225, .115); c.fillStyle = 'rgba(190,235,255,.55)'; c.fill(); fillStroke(c, null, .028); circle(c, 0, -.225, .115); fillStroke(c, null, .01, '#e8c04a'); line(c, -.05, -.26, -.01, -.29, .016, '#fff'); c.restore(); } }));
  const q = popIn(t, 8.05); if (q > 0) { ctx.save(); ctx.translate(600, 420); ctx.scale(q, q); ctx.rotate(Math.sin(t * 10) * .1); text(ctx, '?', 0, 0, 260, '#ffe14d', INK, 30); ctx.restore(); }
} });
// D nerve damage: one hand wrinkles, the other does not
SC.push({ start: 8.6, end: 12.6, tr: 'whip', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#35b0c9'; ctx.fillRect(0, 0, 540, H); ctx.fillStyle = '#f0785a'; ctx.fillRect(540, 0, 540, H); line(ctx, 540, -10, 540, H + 10, 14);
  applyCam(ctx, mkCam(t, lt, 4, 1.0, 1.05, 3));
  const cut = t > 10.24, wr = ease(clamp((t - 9.4) / 1.8)), sk = cut ? Math.max(0, 1 - (t - 10.24) * 4) * 16 : 0, dx = Math.sin(t * 60) * sk;
  drawHand(ctx, 285, 1130, 560, { wr, flip: -1, nerve: .95, arm: 2, lw: .017 }); drawHand(ctx, 795 + dx, 1130, 560, { wr: 0, nerve: .95, nerveCol: cut ? '#8d8a92' : undefined, arm: 2, lw: .017 });
  line(ctx, 285, 1130, 285, 2100, 12, NERVE); if (cut) ctx.setLineDash([17, 24]); line(ctx, 795 + dx, 1130, 795 + dx, 2100, 12, cut ? '#8d8a92' : NERVE); ctx.setLineDash([]);
  for (let i = 0; i < 3; i++) { const k = (t * .9 + i / 3) % 1; circle(ctx, 285, lerp(1900, 1000, k), 17); ctx.fillStyle = '#fff'; ctx.fill(); }
  if (cut) { const k = t - 10.24; ctx.save(); ctx.translate(795, 1180); const z = k < .4 ? backOut(at(t, 10.24, .12)) * (1 - at(t, 10.5, .15)) : 0; if (z > 0) { ctx.scale(z, z); burst(ctx, 0, 0, 130, 11); } ctx.restore(); }
  label(ctx, 'WORKING', 285, 400, 58, '#fff', INK, -.03, popIn(t, 9.04)); label(ctx, 'DAMAGED', 795, 400, 58, '#ffe14d', INK, .03, popIn(t, 10.08));
  label(ctx, 'NO WRINKLES', 795, 520, 50, '#fff', INK, -.03, popIn(t, 11.6));
} });
// E the nervous system lights up
SC.push({ start: 12.6, end: 15.65, tr: 'whip', draw(ctx, lt, t) {
  const on = ease(at(t, 14.3, .45)); bg2(ctx, mix('#6f8fe6', '#1b1f4e', on), mix('#4a5cc0', '#0a0b22', on)); applyCam(ctx, mkCam(t, lt, 3, 1.0, 1.13));
  const S = 1150, X = 540, Y = 1690, A = [1.15, 1.25];
  if (on > 0) { const g = ctx.createRadialGradient(X, 800, 40, X, 800, 700); g.addColorStop(0, `rgba(110,120,255,${.5 * on})`); g.addColorStop(1, 'rgba(110,120,255,0)'); ctx.fillStyle = g; ctx.fillRect(-300, -100, 1700, 1800); }
  if (on < 1) drawStick(ctx, C(HERO, { x: X, y: Y, s: S, shadow: false, arms: { L: A, R: A }, prop: handProp(.26, 1, .1), face: { eyes: 'normal', look: [Math.sin(t * 6), 0], mouth: 'flat', browOne: 1 } }));
  if (on > 0) {
    ctx.save(); ctx.globalAlpha = on; drawStick(ctx, { x: X, y: Y, s: S, sil: '#39448f', arms: { L: A, R: A }, hat: 'none', shadow: false });
    ctx.translate(X, Y); ctx.scale(S, S); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const sd of [-1, 1]) {
      const p = limbPts(sd * .1, -.535, sd, A[0], A[1], .14, .13), P = [[0, -.72], [0, -.57], p[0], p[1], p[2]];
      drawHand(ctx, p[2][0], p[2][1] + .01, .26, { rot: sd * .1, flip: -sd, lw: .001, col: '#39448f', nerve: 1 });
      const L = [[0, -.72], [0, -.31], [sd * .055, -.29], [sd * .075, -.15], [sd * .085, 0]];
      for (const Q of [P, L]) { for (const [w, c] of [[.026, 'rgba(255,210,31,.3)'], [.011, NERVE]]) { path(ctx, Q, false); ctx.lineWidth = w; ctx.strokeStyle = c; ctx.stroke(); }
        for (let i = 0; i < 2; i++) { const k = ((t * 1.3 + i / 2) % 1) * (Q.length - 1), j = Math.floor(k), f = k - j; circle(ctx, lerp(Q[j][0], Q[j + 1][0], f), lerp(Q[j][1], Q[j + 1][1], f), .016); ctx.fillStyle = '#fff'; ctx.fill(); } }
    }
    // brain
    const b = 1 + .05 * Math.sin(t * 12); ctx.translate(0, -.785); ctx.scale(b, b);
    const B = [[-.07, -.02, .055], [-.03, -.06, .055], [.03, -.06, .055], [.07, -.02, .055], [-.05, .03, .05], [.05, .03, .05], [0, 0, .07]];
    ctx.fillStyle = INK; B.forEach(q => { circle(ctx, q[0], q[1], q[2] + .009); ctx.fill(); }); ctx.fillStyle = '#ff9db5'; B.forEach(q => { circle(ctx, ...q); ctx.fill(); });
    ctx.lineWidth = .009; ctx.strokeStyle = '#c65d7c'; for (const sd of [-1, 1]) { ctx.beginPath(); ctx.arc(sd * .055, -.03, .03, .5, 3.8); ctx.stroke(); ctx.beginPath(); ctx.arc(sd * .05, .035, .025, 3.4, 6.2); ctx.stroke(); } line(ctx, 0, -.1, 0, .06, .009, '#c65d7c');
    ctx.restore();
  }
} });
// F hand in warm water, clock, signal
SC.push({ start: 15.65, end: 19.25, tr: 'cut', draw(ctx, lt, t) {
  bg2(ctx, '#ffe3a8', '#ffb978'); applyCam(ctx, mkCam(t, lt, 3.6, 1.0, 1.1));
  ctx.fillStyle = '#c98a4b'; ctx.fillRect(-500, 1200, 2100, 1400); line(ctx, -500, 1200, 1600, 1200, 12);
  const bx = 640, bw = 640, sig = t > 17.75;
  ctx.save(); rrect(ctx, bx - bw / 2, 700, bw, 560, [30, 30, 150, 150]); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill(); ctx.clip(); ctx.fillStyle = '#6fd0ee'; ctx.fillRect(bx - bw / 2, 800, bw, 500); ctx.restore();
  const dip = kf(t, [[15.65, -260], [16.2, 0, backOut]]), wr = ease(clamp((t - 18.3) / .8));
  drawHand(ctx, bx, 700 + dip, 500, { rot: Math.PI, arm: 3, wr, nerve: sig ? at(t, 17.75, .2) : 0, lw: .018 });
  if (sig) { line(ctx, bx, -400, bx, 700 + dip, 12, NERVE); for (let i = 0; i < 4; i++) { const k = (t * 1.5 + i / 4) % 1, y = lerp(-100, 860, k); circle(ctx, bx, y, 34); ctx.fillStyle = 'rgba(255,240,140,.5)'; ctx.fill(); circle(ctx, bx, y, 18); ctx.fillStyle = '#fff'; ctx.fill(); } }
  ctx.save(); rrect(ctx, bx - bw / 2, 700, bw, 560, [30, 30, 150, 150]); ctx.clip(); ctx.fillStyle = 'rgba(70,180,230,.16)'; ctx.beginPath(); ctx.moveTo(0, 1400); for (let x = 200; x <= 1080; x += 20) ctx.lineTo(x, 800 + Math.sin(x * .03 + t * 5) * 9); ctx.lineTo(1080, 1400); ctx.fill(); ctx.restore();
  rrect(ctx, bx - bw / 2, 700, bw, 560, [30, 30, 150, 150]); fillStroke(ctx, null, 13); line(ctx, bx - bw / 2 + 45, 850, bx - bw / 2 + 45, 1060, 16, 'rgba(255,255,255,.8)');
  for (let i = 0; i < 3; i++) { const k = (t * .5 + i / 3) % 1, x = [390, 850, 925][i]; ctx.save(); ctx.globalAlpha = Math.sin(Math.PI * k) * .8; ctx.beginPath(); const y = 680 - k * 180; ctx.moveTo(x, y); ctx.bezierCurveTo(x + 40, y - 40, x - 40, y - 80, x, y - 120); ctx.lineWidth = 16; ctx.strokeStyle = '#fff'; ctx.lineCap = 'round'; ctx.stroke(); ctx.restore(); }
  const k = popIn(t, 15.95); if (k > 0) { ctx.save(); ctx.translate(235, 470); ctx.scale(k, k); circle(ctx, 0, 0, 145); fillStroke(ctx, '#ff6b5e', 12); circle(ctx, 0, 0, 114); fillStroke(ctx, '#fff', 8); const m = ease(clamp((t - 16) / 1.5)) * .5; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 104, -Math.PI / 2, -Math.PI / 2 + m); ctx.closePath(); ctx.fillStyle = 'rgba(255,170,40,.6)'; ctx.fill();
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; line(ctx, Math.sin(a) * 90, Math.cos(a) * 90, Math.sin(a) * 102, Math.cos(a) * 102, 7); } line(ctx, 0, 0, Math.sin(m) * 86, -Math.cos(m) * 86, 11); line(ctx, 0, 0, 50, 30, 13); ctx.restore(); }
} });
// G inside the fingertip: vessels squeeze
SC.push({ start: 19.25, end: 22.05, tr: 'cut', draw(ctx, lt, t) {
  bg2(ctx, '#41256b', '#1c1038'); applyCam(ctx, mkCam(t, lt, 2.8, 1.0, 1.1));
  for (const sd of [-1, 1]) drawTip(ctx, 540 + sd * 640, sd < 0 ? 620 : 520, 520, 2100, { col: '#d9a58c' });
  const sq = kf(t, [[21.3, 0], [21.75, 1, backOut]]), w = 720;
  drawTip(ctx, 540, 330, w, 2200, { inside: () => {
    path(ctx, tipPath(540, 385, w - 110, 2200, 0)); fillStroke(ctx, '#ff9c94', 7, '#d9655f');
    const V = [[[540, 2300], [540, 1500], [540, 1050], [540, 520]], [[540, 1500], [400, 1300], [350, 1050], [345, 760]], [[540, 1500], [680, 1300], [730, 1050], [735, 760]], [[540, 1150], [450, 960], [430, 800], [440, 620]], [[540, 1150], [630, 960], [650, 800], [640, 620]]];
    const W0 = [62, 46, 46, 38, 38].map(v => v * lerp(1 + .08 * Math.sin(t * 9), .3, sq)); const cv = p => { ctx.beginPath(); ctx.moveTo(...p[0]); ctx.bezierCurveTo(...p[1], ...p[2], ...p[3]); };
    for (const [e, c] of [[14, INK], [0, '#e02f3a']]) V.forEach((p, i) => { cv(p); ctx.lineWidth = W0[i] + e; ctx.strokeStyle = c; ctx.lineCap = 'round'; ctx.stroke(); });
    V.forEach((p, i) => { for (let j = 0; j < 5; j++) { const u = (t * lerp(.55, .12, sq) + j / 5 + i * .13) % 1, q = 1 - u, B = d => q * q * q * p[0][d] + 3 * q * q * u * p[1][d] + 3 * q * u * u * p[2][d] + u * u * u * p[3][d]; ellipse(ctx, B(0), B(1), W0[i] * .3, W0[i] * .2, .6); ctx.fillStyle = '#ff9aa0'; ctx.fill(); } });
  } });
  if (sq > 0) for (const sd of [-1, 1]) for (const y of [700, 1000]) { const x = 540 + sd * lerp(520, 330, clamp(sq)) ; ctx.save(); ctx.translate(x, y); ctx.scale(-sd, 1); path(ctx, [[-90, -26], [0, -26], [0, -62], [90, 0], [0, 62], [0, 26], [-90, 26]]); fillStroke(ctx, NERVE, 10); ctx.restore(); }
} });
// H shrink and fold
SC.push({ start: 22.05, end: 25.1, tr: 'whip', draw(ctx, lt, t) {
  bg2(ctx, '#7fdcd2', '#2ea7a5'); applyCam(ctx, mkCam(t, lt, 3, 1.0, 1.1));
  const s = kf(t, [[22.75, 0], [23.25, 1, backOut]]), wr = ease(clamp((t - 23.5) / 1.1)), w = lerp(640, 500, s), y = lerp(400, 480, s);
  if (s > 0) { ctx.save(); ctx.globalAlpha = clamp(s); ctx.setLineDash([34, 26]); path(ctx, tipPath(540, 400, 640, 2100, 0), false); fillStroke(ctx, 'rgba(255,255,255,.22)', 9, '#fff'); ctx.restore(); }
  for (const sd of [-1, 1]) drawTip(ctx, 540 + sd * lerp(560, 490, s), (sd < 0 ? 600 : 530) + s * 50, lerp(480, 390, s), 2100, { wr });
  drawTip(ctx, 540, y, w, 2100, { wr });
  ctx.save(); ctx.translate(540, y + 700); ctx.scale(1000, 1000); ctx.restore();
  if (t > 22.8 && t < 23.6) for (const sd of [-1, 1]) { const a = 1 - at(t, 23.35, .25); ctx.save(); ctx.globalAlpha = a; ctx.translate(540 + sd * (w / 2 + 110 - s * 20), 830); ctx.scale(-sd, 1); path(ctx, [[-70, -22], [0, -22], [0, -54], [76, 0], [0, 54], [0, 22], [-70, 22]]); fillStroke(ctx, '#ffe14d', 9); ctx.restore(); }
  if (t > 24.4) for (const [x, yy, d] of [[250, 520, 0], [850, 600, .1], [820, 1010, .2]]) sparkle(ctx, x, yy, 65, at(t, 24.45 + d, .15));
} });
// I but why?
SC.push({ start: 25.1, end: 26.0, tr: 'cut', draw(ctx, lt, t) {
  applyCam(ctx, mkCam(t, lt, .9, 1.05, 1.18)); sunRays(ctx, 540, 800, t, 1, '#8b6fe0', '#7658d0');
  const u = popIn(t, 25.2);
  drawStick(ctx, C(HERO, { x: 540, y: 1700, s: 1150, shadow: false, headTilt: .12 * u, arms: { L: [1.1, .9 * u], R: [1.1, .9 * u] }, prop: handProp(.25, 1, .5), face: { eyes: 'wide', mouth: 'flat', browOne: 1, look: [0, -.4] } }));
  [[190, 430, -.2], [540, 330, 0], [890, 430, .2]].forEach(([x, y, r], i) => { const k = popIn(t, 25.35 + i * .07, .2); ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.scale(k, k); text(ctx, '?', 0, 0, 210, '#ffe14d', INK, 28); ctx.restore(); });
} });
// J tire treads
SC.push({ start: 26.0, end: 30.4, tr: 'whip', draw(ctx, lt, t) {
  bg2(ctx, '#c7d6e8', '#8fa9c6'); applyCam(ctx, mkCam(t, lt, 4.4, 1.0, 1.08));
  ctx.fillStyle = '#59606e'; ctx.fillRect(-500, 1130, 2100, 1500); line(ctx, -500, 1130, 1600, 1130, 12);
  const dn = kf(t, [[26, -700], [26.5, 0, easeIn]]), dn2 = kf(t, [[26.9, -900], [27.3, 0, easeIn]]), go = t > 29.15, g = at(t, 29.15, .2);
  const pud = lerp(1, .0, g);
  // wet surface under both
  for (const x of [285, 795]) { ellipse(ctx, x, 1170, lerp(245, 300, g), 60); fillStroke(ctx, '#5cc4ec', 9); ellipse(ctx, x - 60, 1150, 70, 12); ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fill(); }
  // left: fingertip pressing down; right: tire
  ctx.save(); ctx.translate(285, 1160 + dn); drawHand(ctx, 0, -640, 660, { rot: Math.PI, wr: 1, arm: 2, lw: .016 }); ctx.restore();
  drawTire(ctx, 795, 480 + dn2, 330, 680, go ? (t - 29.15) * 500 : 0);
  if (go) for (const x of [285, 795]) for (let i = 0; i < 14; i++) { const sd = i % 2 ? 1 : -1, k = (t * 1.9 + i / 14) % 1, v = 130 + (i * 47) % 130; drop(ctx, x + sd * (130 + k * v), 1140 - Math.sin(k * Math.PI) * (90 + (i * 31) % 130), 30 * (1 - k * .5), sd * .7, g * (1 - k * .6)); }
  if (go) for (let i = -1; i <= 1; i++) { const k = (t * 2 + i * .33 + 1) % 1; for (const x of [285, 795]) drop(ctx, x + i * 80, lerp(1100, 840, k), 22, Math.PI, Math.sin(Math.PI * k)); }
  const e = popIn(t, 28.0); if (e > 0) { ctx.save(); ctx.translate(540, 700); ctx.scale(e, e); circle(ctx, 0, 0, 84); fillStroke(ctx, '#ffe14d', 11); line(ctx, -36, -18, 36, -18, 17); line(ctx, -36, 20, 36, 20, 17); ctx.restore(); }
} });
// K the marble study
SC.push({ start: 30.4, end: 34.65, tr: 'whip', draw(ctx, lt, t) {
  bg2(ctx, '#cfe6ff', '#9cc4f0'); applyCam(ctx, mkCam(t, lt, 4.2, 1.0, 1.06));
  for (let i = 0; i < 6; i++) { rrect(ctx, i * 230 - 100, 250, 180, 150, 12); fillStroke(ctx, 'rgba(255,255,255,.5)', 6, 'rgba(60,100,160,.35)'); }
  const T0 = 31.0, T1 = 34.05, done = t > T1, p1 = clamp((t - T0) / (T1 - T0)), p2 = Math.min(1, clamp((t - T0) / (T1 - T0)) * .89 + (done ? Math.min(.05, (t - T1) * .2) : 0));
  const who = [[280, HERO, p1, 1, '#35c46a'], [800, GAL, p2, 0, '#ff9f2e']];
  for (const [x, ch, p, wr] of who) { const f = 2.1 * (wr ? 1 : .89), ph = t > T0 && p < 1 && !(done && wr) ? Math.sin((t - T0) * f * TAU) : 0; const win = done && wr;
    drawStick(ctx, C(ch, { x, y: 1560, s: 850, shadow: false, lean: ph * .03, armLen: 1.15, arms: win ? { L: [2.5, .3], R: [2.5, .3] } : { L: { ik: [-.17 + ph * .06, -.44] }, R: { ik: [.17 + ph * .06, -.44] } }, prop: win ? handProp(.22, 1, .1) : undefined,
      face: win ? { eyes: 'happy', mouth: 'grin' } : done ? { eyes: 'normal', look: [-1, 0], mouth: 'frown', browAng: -.3 } : { eyes: 'normal', look: [ph, 1], mouth: wr ? 'smirk' : 'teeth', browAng: .25 } })); }
  rrect(ctx, -300, 1190, 1700, 60, 12); fillStroke(ctx, '#e0a868', 12); ctx.fillStyle = '#b87c42'; ctx.fillRect(-300, 1250, 1700, 1300);
  const mc = ['#ff5a5a', '#4a90ff', '#ffd23a', '#4fce7a', '#b06cff'];
  for (const [x, ch, p, wr] of who) {
    const n = 15, d = Math.floor(p * n), fr = p * n - d; const heap = (cx, m) => { for (let i = 0; i < m; i++) { const r = i < 6 ? 0 : i < 11 ? 1 : 2, c = i - [0, 6, 11][r]; circle(ctx, cx - 62 + r * 13 + c * 25, 1100 - r * 23, 14); fillStroke(ctx, mc[i % 5], 5); } };
    for (const sd of [-1, 1]) { heap(x + sd * 125, sd < 0 ? n - d - (p < 1 && t > T0 ? 1 : 0) : d); rrect(ctx, x + sd * 125 - 98, 1085, 196, 110, [10, 10, 55, 55]); fillStroke(ctx, 'rgba(120,200,240,.6)', 9); }
    if (p < 1 && t > T0) { circle(ctx, x - 125 + 250 * fr, 1070 - Math.sin(fr * Math.PI) * 90, 19); fillStroke(ctx, mc[d % 5], 6); drop(ctx, x - 125 + 250 * fr, 1110 - Math.sin(fr * Math.PI) * 90, 14); }
  }
  for (const [x, , p, wr, col] of who) { label(ctx, wr ? 'WRINKLED' : 'SMOOTH', x, 480, 52, '#fff', INK, wr ? -.03 : .03, popIn(t, 31.5 + (wr ? 0 : .15)));
    rrect(ctx, x - 190, 560, 380, 54, 27); fillStroke(ctx, '#fff', 9); if (p > .02) { ctx.save(); rrect(ctx, x - 186, 564, 372, 46, 23); ctx.clip(); ctx.fillStyle = col; ctx.fillRect(x - 186, 564, 372 * p, 46); ctx.restore(); } rrect(ctx, x - 190, 560, 380, 54, 27); fillStroke(ctx, null, 9); }
  label(ctx, '12% FASTER', 540, 320, 84, '#ffe14d', INK, -.03, popIn(t, 34.05));
} });
// L the other study
SC.push({ start: 34.65, end: 38.1, tr: 'cut', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#6cc7a4'; ctx.fillRect(0, 0, W, H); path(ctx, [[600, 0], [W, 0], [W, H], [480, H]]); ctx.fillStyle = '#f59a6b'; ctx.fill(); line(ctx, 600, -10, 480, H + 10, 14);
  applyCam(ctx, mkCam(t, lt, 3.4, 1.0, 1.08));
  const arg = t > 36.5, j = arg ? Math.abs(Math.sin(t * 9)) : 0;
  const sign = (txt, yr, col, sd) => (c, k, h) => { if ((k === 'R') !== (sd < 0)) return; };
  for (const [x, sd, txt, yr, a, hat] of [[270, 1, 'IT HELPS', '2013', 34.75, docHat], [810, -1, 'NO EFFECT', '2014', 35.55, curls]]) {
    const k = popIn(t, a), y = 640 + (arg ? Math.sin(t * 9 + sd) * 14 : 0);
    line(ctx, x, y, x + sd * 100, 1180, 24); line(ctx, x, y, x + sd * 100, 1180, 11, '#c98a4b');
    drawStick(ctx, C(DOC, { hat, x, y: 1690, s: 800, flip: sd, lean: arg ? .05 + j * .03 : 0, arms: { L: arg ? [1.3 + j * .6, .4] : [.4, -.3], R: { ik: [.125, -.62], bend: 1 } }, face: { eyes: 'normal', look: [1, 0], browAng: arg ? .4 : 0, mouth: arg ? (j > .5 ? 'grin' : 'teeth') : 'smile' } }));
    if (k > 0) { ctx.save(); ctx.translate(x, y - 90); ctx.rotate(-sd * .04); ctx.scale(k, k); rrect(ctx, -215, -140, 430, 280, 26); fillStroke(ctx, '#fff', 12); text(ctx, txt, 0, -42, 68, sd > 0 ? '#1d8a55' : '#cc3b2a'); text(ctx, `${yr} study`, 0, 58, 50, INK); ctx.restore(); }
  }
  const v = popIn(t, 36.85); if (v > 0) { ctx.save(); ctx.translate(540, 300); ctx.scale(v, v); burst(ctx, 0, 0, 130, 12); text(ctx, 'VS', 0, 4, 104, '#fff', INK, 18); ctx.restore(); }
} });
// M not a prune
SC.push({ start: 38.1, end: 40.25, tr: 'whip', draw(ctx, lt, t) {
  applyCam(ctx, mkCam(t, lt, 2.1, 1.0, 1.1)); sunRays(ctx, 540, 820, t, 1, '#ffd0e0', '#ffb8d0');
  const pr = t > 39.4, k = pr ? popIn(t, 39.4, .22) : 0, sh = Math.sin(t * 50) * (t > 39.0 && !pr ? 10 : 0);
  if (!pr) drawStick(ctx, C(HERO, { x: 540 + sh, y: 1690, s: 1130, shadow: false, arms: { L: [1.0, 1.4], R: [1.0, 1.4] }, prop: handProp(.27, 1, .1), face: { eyes: 'wide', look: [Math.sin(t * 7), .1], mouth: 'teeth', browAng: -.35 } }));
  else { drawPrune(ctx, 540, 800, 330 * k, t); for (let i = 0; i < 5; i++) puff(ctx, 540 + Math.cos(i * 1.256) * 380, 820 + Math.sin(i * 1.256) * 330, 80, t, '#fff', 3 + i, 1 - at(t, 39.45, .35)); }
  crossOut(ctx, 540, 800, 270, at(t, 39.84, .18));
} });
// N rain tires
SC.push({ start: 40.25, end: 42.8, tr: 'cut', draw(ctx, lt, t) {
  bg2(ctx, '#5b7fb5', '#a9c4de'); const cam = mkCam(t, lt, 2.5, 1.0, 1.09, 9); applyCam(ctx, cam, .4);
  for (let i = 0; i < 6; i++) { const x = ((i * 330 - t * 420) % 1980 + 1980) % 1980 - 300; rrect(ctx, x, 640 + (i * 97) % 200, 220, 700, 10); fillStroke(ctx, i % 2 ? '#7d9cc6' : '#6f8fbd', 0); }
  for (let i = 0; i < 4; i++) drawCloud(ctx, ((i * 400 - t * 130) % 1600 + 1600) % 1600 - 200, 250 + (i % 2) * 110, 120, i + 1);
  applyCam(ctx, cam); ctx.fillStyle = '#474c5a'; ctx.fillRect(-500, 1130, 2100, 1500); line(ctx, -500, 1130, 1600, 1130, 12);
  for (let i = 0; i < 6; i++) { const x = ((i * 380 - t * 1700) % 2280 + 2280) % 2280 - 500; rrect(ctx, x, 1500, 210, 34, 10); fillStroke(ctx, '#ffe9a8', 0); }
  const x = kf(t, [[40.25, -300], [40.8, 560, easeOut], [42.8, 520]], e => e), b = Math.sin(t * 26) * 5, y = 1130 + b;
  ctx.save(); ctx.beginPath(); ctx.rect(-900, -900, 3000, 900 + y - 40); ctx.clip();
  drawStick(ctx, C(HERO, { x: x + 10, y: y + 220, s: 780, shadow: false, lean: -.04, armLen: 1.1, arms: { L: { ik: [-.33, -.6], bend: -1 }, R: { ik: [.33, -.6], bend: -1 } }, prop: handProp(.3, 1, .15 + Math.sin(t * 12) * .1), face: { eyes: 'happy', mouth: 'grin' } })); ctx.restore();
  ctx.beginPath(); ctx.moveTo(x - 380, y); ctx.lineTo(x - 390, y - 150); ctx.quadraticCurveTo(x - 380, y - 225, x - 250, y - 220); ctx.lineTo(x + 190, y - 220); ctx.quadraticCurveTo(x + 390, y - 190, x + 400, y - 80); ctx.lineTo(x + 400, y); ctx.closePath(); fillStroke(ctx, '#e8372c', 13);
  ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(80,0,20,.22)'; ctx.fillRect(x - 500, y - 70, 1000, 90); ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.fillRect(x - 60, y - 230, 40, 250); ctx.fillRect(x, y - 230, 40, 250); ctx.restore();
  circle(ctx, x + 365, y - 120, 30); fillStroke(ctx, '#fff3a6', 9);
  for (const wx of [x - 235, x + 235]) { const r = 108, cy = 1095; ctx.save(); ctx.translate(wx, cy); ctx.rotate(t * 16); for (let i = 0; i < 14; i++) { ctx.rotate(TAU / 14); rrect(ctx, -15, -r - 15, 30, 34, 6); fillStroke(ctx, '#2a2830', 6); } circle(ctx, 0, 0, r); fillStroke(ctx, '#2a2830', 8); circle(ctx, 0, 0, 56); fillStroke(ctx, '#e6eaf0', 9); for (let i = 0; i < 5; i++) { ctx.rotate(TAU / 5); line(ctx, 0, 0, 0, -46, 11); } ctx.restore();
    for (let i = 0; i < 10; i++) { const k = (t * 2.4 + i / 10) % 1; drop(ctx, wx - 90 - k * 240, 1165 - Math.sin(k * 2.6) * (80 + (i * 37) % 120), 34 * (1 - k * .6), -.9, 1 - k * .5); } }
  ctx.setTransform(1, 0, 0, 1, 0, 0); const R = rng(77); for (let i = 0; i < 60; i++) { const px = R() * 1300 - 60, py = (R() * 2100 + t * (1900 + R() * 500)) % 2100 - 100; line(ctx, px, py, px - 22, py + 66, 5, 'rgba(225,242,255,.6)'); }
  if (t > 41.7) for (const [px, py, d] of [[230, 560, 0], [850, 540, .1], [540, 420, .2]]) sparkle(ctx, px, py, 75, at(t, 41.75 + d, .15));
} });
