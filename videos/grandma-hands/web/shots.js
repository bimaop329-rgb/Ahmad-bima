// ---------- "His hands turned into his grandma's" ----------
const C = (b, e) => Object.assign({}, b, e), SHOTS = [], shot = (start, end, tr, draw) => SHOTS['push']({ start, end, tr, draw });
const at = (t, a, d = .3) => clamp((t - a) / d), popIn = (t, a, d = .26) => t < a ? 0 : backOut(at(t, a, d));
const hit = (t, a, amp, d = .4) => t < a ? [0, 0] : shake(t * 3, amp * Math.max(0, 1 - (t - a) / d), 3);
// camera: keyframes [[t, x, y, zoom], ...] plus a little handheld drift
function camK(t, keys, a = 5) { const v = kf(t, keys.map(k => [k[0], [k[1], k[2], k[3]], k[4] || ease])), h = shake(t * .35, a, 1, 2); return { x: v[0] + h[0], y: v[1] + h[1], z: v[2], r: Math.sin(t * .6) * .006 }; }
const plate = (ctx, id, cam, d = .85) => { applyCam(ctx, cam, d); ctx.drawImage(document.getElementById(id), -54, -96, 1188, 2112); applyCam(ctx, cam, 1); };
const seq = (ctx, id, n, u, cam) => { const f = clamp(u) * (n - 1), i = Math.floor(f), p = k => id + '_' + String(k).padStart(2, '0'); plate(ctx, p(i), cam, 1); if (f > i) { ctx.save(); ctx.globalAlpha = f - i; ctx.drawImage(document.getElementById(p(i + 1)), -54, -96, 1188, 2112); ctx.restore(); } };
const UP = (o = 0) => ({ L: { ik: [-.27, -.62 + o], bend: -1, rot: -.15 }, R: { ik: [.27, -.62 + o], bend: -1, rot: .15 } });

// 1 the hook
/* SHOTS.push */ shot(0, 3.9, 'whip', (ctx, lt, t) => {
  const up = kf(t, [[1.95, 0], [2.2, 1, backOut]]), ph = Math.sin(t * 15) * (1 - up), s = hit(t, 2.9, 16);
  const cam = camK(t, [[0, 540, 900, 1.12], [1.9, 540, 930, 1.2], [2.25, 540, 930, 1.12], [2.75, 540, 930, 1.12], [2.95, 520, 860, 1.38, easeOut], [3.9, 520, 860, 1.44]]); cam.x += s[0]; cam.y += s[1];
  plate(ctx, 'wash', cam);
  const gx = kf(t, [[2.95, 1500], [3.25, 815, backOut]]);
  if (t > 2.9) toon(ctx, { x: gx, y: 1790, s: 1010, who: GRAN, t, ph: 1, tilt: -.1, arms: { L: { ik: [-.25, -.66], bend: -1, rot: -.1 }, R: [.5, -.3] }, hands: { L: 'open' }, handS: .27, wr: 1, face: { eyes: 'happy', mouth: 'grin' }, shadow: false });
  const bx = kf(t, [[2.95, 540], [3.25, 330]]);
  toon(ctx, { x: bx, y: 1800, s: 1050, who: BOY, t, shadow: false, lean: ph * .04, nod: Math.abs(ph) * .008, tilt: ph * .04, arms: up > .1 ? UP(lerp(.2, 0, up)) : { L: { ik: [-.14 + ph * .05, -.36] }, R: { ik: [.14 + ph * .05, -.36] } }, hands: up > .1 ? 'open' : 'fist', handS: .3, wr: 1, fright: up > .5 ? .25 : 0,
    face: up > .5 ? { eyes: 'wide', look: [Math.sin(t * 8) > 0 ? 1 : -1, .1], mouth: t > 2.8 ? 'teeth' : 'o', browUp: 1.2, browAng: -.25 } : { eyes: 'normal', look: [ph * .5, .9], mouth: 'smirk', browAng: .2 } });
  if (up < .4) { ctx.save(); ctx.translate(bx + ph * 55, 1400); ctx.rotate(ph * .15); tee(ctx, 0, -150, 1.15, '#2f7fe0', ph * .3); ctx.restore(); }
  ctx.drawImage(document.getElementById('wash_fg'), -54, -96, 1188, 2112);
  bubbles(ctx, bx, 1450, t, up < .5 ? 18 : 8, .9); if (up < .5) for (let i = 0; i < 9; i++) { const k = (t * 1.9 + i / 9) % 1, sd = i % 2 ? 1 : -1; drop(ctx, 540 + sd * (90 + k * (190 + i * 20)), 1400 - Math.sin(k * 2.7) * (170 + (i * 47) % 150), 26 * (1 - k * .5), sd * k * 2, 1 - k * .4); }
  if (t > 2.9) speed(ctx, 1 - at(t, 2.95, .5));
});
// 2 welcome to the club
/* SHOTS.push */ shot(3.9, 7.0, 'whip', (ctx, lt, t) => {
  const hug = kf(t, [[5.7, 0], [5.95, 1, backOut]]), s = hit(t, 5.85, 14), cam = camK(t, [[3.9, 540, 960, 1.0], [5.6, 560, 960, 1.06], [5.9, 540, 940, 1.16], [7, 540, 940, 1.2]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'yard', cam);
  const lk = t > 5.0 ? -1 : .6;
  toon(ctx, { x: lerp(300, 345, hug), y: 1690, s: 940, who: BOY, t, tilt: hug * .16, squash: 1 - hug * .06 * Math.max(0, 1 - (t - 5.9) * 3), arms: UP(), hands: 'open', wr: 1, handS: .25, face: { eyes: 'wide', look: [t > 5.0 ? .9 : 1, .1], mouth: hug > .5 ? 'teeth' : 'o', browAng: -.3, browUp: .8 } });
  toon(ctx, { x: lerp(780, 690, hug), y: 1710, s: 900, who: GRAN, t, ph: 1.3, tilt: hug > .5 ? -.14 : lk * .08, talk: t > 5.8 && t < 6.85, arms: hug > .5 ? { L: { ik: [-.3, -.5], bend: 1 }, R: { ik: [.24, -.72], bend: -1, rot: .2 + Math.sin(t * 13) * .25 } } : { L: { ik: [-.13, -.57], bend: -1, rot: -.1 }, R: [.5, -.3] }, hands: hug > .5 ? { R: 'open' } : { L: 'open' }, wr: 1, handS: .25, face: { eyes: hug > .5 ? 'happy' : 'normal', look: t > 5.0 ? [-1, 0] : [-.4, .9], mouth: 'smile', browOne: hug < .5 ? 1 : 0 } });
  hen(ctx, 925, 1800, .95, t, { flip: -1, look: -.1, wide: hug > .5 });
  confetti(ctx, t, 5.85);
});
// 3 hung out to dry
/* SHOTS.push */ shot(7.0, 10.2, 'cut', (ctx, lt, t) => {
  const still = t > 9.55, sw = still ? 0 : Math.sin(t * 5) * .1, cam = camK(t, [[7.0, 540, 1010, 1.22], [7.9, 540, 960, 1.0, easeOut], [9.5, 540, 960, 1.04], [9.7, 540, 1010, 1.42, easeOut], [10.2, 540, 1010, 1.45]]); plate(ctx, 'line', cam);
  const LY = 795, X = 540;
  for (const [x, c] of [[95, '#ffcf3f'], [985, '#4fb6e8']]) { tee(ctx, x, LY + 4, 1.2, c, Math.sin(t * 2.4 + x) * .1); for (const d of [-45, 45]) { rrect(ctx, x + d - 8, LY - 22, 16, 50, 5); fillStroke(ctx, '#d9a45a', 6); } }
  ctx.save(); ctx.translate(X, LY); ctx.rotate(sw); ctx.translate(-X, -LY);
  toon(ctx, { x: X, y: LY + 860, s: 900, who: BOY, t: still ? 9.6 : t, shadow: false, arms: { L: { ik: [-.27, -.78], bend: -1, rot: -.1 }, R: { ik: [.27, -.78], bend: -1, rot: .1 } }, armLen: 1.35, hands: 'open', wr: 1, handS: .24, legs: { L: [.12 + sw * 2, -.1], R: [.12 - sw * 2, -.1] }, face: still ? { eyes: 'half', mouth: 'flat', look: [0, 0] } : { eyes: 'normal', look: [Math.sin(t * 4), -.8], mouth: 'smirk', browUp: .5 } });
  for (const sd of [-1, 1]) for (const d of [-32, 32]) { rrect(ctx, X + sd * 240 + d - 9, LY - 34, 18, 62, 5); fillStroke(ctx, '#d9a45a', 6); }
  ctx.restore(); for (let i = 0; i < 4; i++) { const k = (t * 1.3 + i / 4) % 1; drop(ctx, X + (i % 2 ? 240 : -240) + (i - 2) * 14, LY + 40 + k * k * 900, 18, 0, 1 - k); }
  hen(ctx, 870, 1660, 1.0, t, { flip: -1, look: -.35 });
});
// 4 grandma's theory, 5 wrong
/* SHOTS.push */ shot(10.2, 12.5, 'whip', (ctx, lt, t) => {
  const cam = camK(t, [[10.2, 540, 960, 1.02], [12.5, 520, 930, 1.12]]); plate(ctx, 'low', cam); const w = Math.sin(t * 12) * .2;
  toon(ctx, { x: 250, y: 1680, s: 800, who: BOY, t, ph: .7, tilt: .08, arms: UP(.03), hands: 'open', wr: 1, handS: .24, face: { eyes: 'normal', look: [1, -.2], mouth: 'flat', browAng: -.3, browOne: 1 } });
  toon(ctx, { x: 690, y: 1730, s: 1020, who: GRAN, t, talk: true, tilt: Math.sin(t * 6) * .05, arms: { L: [.6, -1.9], R: { ik: [.3, -.62], bend: -1, rot: .2 + w } }, hands: { R: 'open' }, wr: 0, handS: .25, face: { eyes: Math.sin(t * 3) > .2 ? 'happy' : 'smug', look: [-.8, 0], mouth: 'smile' } });
  const k = popIn(t, 11.3); if (k > 0) { ctx.save(); ctx.translate(290, 500); ctx.scale(k, k); for (const [x, y, r] of [[230, 250, 18], [170, 205, 28]]) { circle(ctx, x, y, r); fillStroke(ctx, '#fff', 8); } ellipse(ctx, 0, 0, 220, 165); fillStroke(ctx, '#fff', 10); drawHand(ctx, 0, 135, 260, { col: mix(CREAM, '#ffd23a', at(t, 11.7, .5)), pores: at(t, 11.7, .5), lw: .03 }); for (let i = 0; i < 6; i++) { const q = (t * 1.6 + i / 6) % 1, sd = i % 2 ? 1 : -1; drop(ctx, sd * lerp(185, 60, q), -50 + (i * 53) % 130, 19, -sd * 1.57, Math.sin(Math.PI * q)); } ctx.restore(); }
});
/* SHOTS.push */ shot(12.5, 13.8, 'whip', (ctx, lt, t) => {
  const s = hit(t, 13.3, 26), cam = camK(t, [[12.5, 560, 900, 1.15], [13.25, 600, 860, 1.25], [13.42, 640, 800, 1.6, easeOut], [13.8, 640, 800, 1.66]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'low', cam); const w = t > 13.3;
  toon(ctx, { x: 660, y: 1740, s: 1060, who: GRAN, t, tilt: w ? -.12 : 0, arms: w ? { L: [1.2, .9], R: [1.2, .9] } : { L: [.8, -2.1], R: [.8, -2.1] }, hands: w ? 'open' : 'fist', handS: .24, face: w ? { eyes: 'wide', mouth: 'o', browUp: 1.5 } : { eyes: 'smug', mouth: 'smirk', look: [-1, 0] } });
  if (w) { speed(ctx, .9 * (1 - at(t, 13.5, .3))); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const k = backOut(at(t, 13.32, .16)); ctx.translate(540, 440); ctx.rotate(-.1); ctx.scale(2 - k, 2 - k); ctx.globalAlpha = at(t, 13.3, .06); text(ctx, 'WRONG', 0, 0, 210, '#ff3b30', '#fff', 44); text(ctx, 'WRONG', 0, 0, 210, '#ff3b30', INK, 14); ctx.restore(); }
});
// 6 the 1930s clue
const lens = (c, n, h, dir, sd, lw) => { if (n !== 'R') return; c.save(); c.translate(h[0], h[1]); c.rotate(.5); limb(c, [[0, .02], [0, -.1]], .022, '#7a3b1e', lw); circle(c, 0, -.2, .1); c.fillStyle = 'rgba(200,238,255,.5)'; c.fill(); fillStroke(c, null, .032); circle(c, 0, -.2, .1); fillStroke(c, null, .013, '#e8c04a'); line(c, -.045, -.235, -.01, -.262, .014, '#fff'); c.restore(); };
/* SHOTS.push */ shot(13.8, 17.0, 'cut', (ctx, lt, t) => {
  const cam = camK(t, [[13.8, 540, 960, 1.0], [16.2, 560, 960, 1.07], [16.5, 520, 880, 1.3, easeOut], [17, 520, 880, 1.34]]); plate(ctx, 'clinic', cam); const w = t > 16.3;
  toon(ctx, { x: 745, y: 1690, s: 880, who: PATIENT, t, ph: 1.7, arms: { R: { ik: [.25, -.68], bend: -1, rot: .1 }, L: [.35, -.2] }, hands: { R: 'open' }, wr: 0, handS: .27, tilt: .06, face: { eyes: w ? 'wide' : 'normal', look: [-1, .1], mouth: w ? 'flat' : 'smile', browAng: -.25 } }, 'room');
  toon(ctx, { x: 285, y: 1720, s: 960, who: DOCT, t, lean: .05, arms: { L: [.6, -1.9], R: { ik: [lerp(.18, .25, at(t, 14.8, .6)), -.5], bend: 1 } }, prop: lens, tilt: w ? .1 : .02, face: { eyes: w ? 'wide' : 'normal', look: [1, .1], mouth: 'flat', browOne: 1, browUp: w ? 1.2 : 0 } }, 'room');
  hen(ctx, 560, 1830, .85, t, { look: .1 });
  const k = popIn(t, 14.5); if (k > 0) { ctx.save(); ctx.translate(540, 380); ctx.rotate(-.05); ctx.scale(k, k); rrect(ctx, -190, -85, 380, 170, 14); fillStroke(ctx, '#f3e3bd', 11); rrect(ctx, -170, -65, 340, 130, 8); ctx.lineWidth = 5; ctx.strokeStyle = '#a0703a'; ctx.stroke(); text(ctx, '1930s', 0, 8, 100, '#7a3b1e', INK, 0, 'Lora', 700); ctx.restore(); }
  const q = popIn(t, 16.35); if (q > 0) { ctx.save(); ctx.translate(480, 640); ctx.scale(q * .8, q * .8); ctx.rotate(Math.sin(t * 11) * .12); text(ctx, '?', 0, 0, 220, '#ffd23a', INK, 28); ctx.restore(); }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = 'rgba(210,150,70,.45)'; ctx.fillRect(0, 0, W, H); ctx.restore();
});
// 7 the soak test
/* SHOTS.push */ shot(17.0, 21.4, 'whip', (ctx, lt, t) => {
  const cam = camK(t, [[17, 540, 960, 1.55], [21.4, 540, 960, 1.62]]); plate(ctx, 'clinic', cam, 1); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = 'rgba(12,30,30,.35)'; ctx.fillRect(0, 0, W, H); applyCam(ctx, camK(t, [[17, 540, 960, 1.0], [20.2, 540, 960, 1.04], [20.6, 560, 900, 1.05, easeOut], [21.4, 560, 900, 1.07]]), 1);
  const zap = t > 18.1, dip = kf(t, [[18.75, 0], [19.1, 1], [19.9, 1], [20.15, 0, backOut]]), wr = at(t, 19.2, .6), sk = zap ? Math.sin(t * 60) * 14 * Math.max(0, 1 - (t - 18.1) * 3) : 0;
  for (const [x, bad] of [[285, 0], [800, 1]]) {
    const y = 1010 + dip * 130 + (bad ? 0 : 0), X = x + (bad ? sk : 0); ctx.save(); ctx.translate(X, y); ctx.scale(1, 1);
    drawHand(ctx, 0, -330, 560, { rot: Math.PI, flip: bad ? 1 : -1, col: CREAM, wr: bad ? 0 : wr, arm: 2, lw: .018, nerve: .95, nerveCol: bad && zap ? '#8d8a92' : undefined }); ctx.restore();
    if (!bad || !zap) for (let i = 0; i < 3; i++) { const k = (t * 1.2 + i / 3) % 1; circle(ctx, X, lerp(100, y - 330, k), 15); ctx.fillStyle = '#fff'; ctx.fill(); }
    line(ctx, X, -100, X, y - 330, 12, bad && zap ? '#8d8a92' : NERVE);
    // glass bowl
    const by = 1130, g = () => { ctx.beginPath(); ctx.moveTo(x - 225, by); ctx.lineTo(x - 185, by + 300); ctx.quadraticCurveTo(x, by + 350, x + 185, by + 300); ctx.lineTo(x + 225, by); ctx.closePath(); };
    ctx.save(); g(); ctx.clip(); const gr = ctx.createLinearGradient(0, by, 0, by + 340); gr.addColorStop(0, 'rgba(120,220,250,.62)'); gr.addColorStop(1, 'rgba(20,110,190,.8)'); ctx.fillStyle = gr; ctx.beginPath(); ctx.moveTo(x - 260, by + 400); for (let q = -260; q <= 260; q += 20) ctx.lineTo(x + q, by + 55 + Math.sin(q * .03 + t * 5) * 8); ctx.lineTo(x + 260, by + 400); ctx.fill(); ctx.restore(); g(); fillStroke(ctx, 'rgba(255,255,255,.12)', 12); line(ctx, x - 190, by + 45, x - 162, by + 240, 14, 'rgba(255,255,255,.75)'); }
  if (zap && t < 18.6) { const z = backOut(at(t, 18.1, .12)) * (1 - at(t, 18.4, .15)); ctx.save(); ctx.translate(800, 640); ctx.scale(z, z); burst(ctx, 0, 0, 170, 12); ctx.restore(); }
  label(ctx, 'HEALTHY', 285, 330, 58, '#fff', INK, -.03, popIn(t, 17.35)); label(ctx, 'DAMAGED', 800, 330, 58, '#ffd23a', INK, .03, popIn(t, 18.12)); if (t > 20.4) for (const [x, y, d] of [[640, 830, 0], [965, 800, .1], [800, 1130, .2]]) sparkle(ctx, x, y, 75, at(t, 20.45 + d, .15));
});
// 8 it's him
/* SHOTS.push */ shot(21.4, 23.5, 'cut', (ctx, lt, t) => {
  const p = t > 22.95, s = hit(t, 22.95, 20), cam = camK(t, [[21.4, 540, 960, 1.0], [22.85, 540, 950, 1.05], [23.05, 540, 900, 1.28, easeOut], [23.5, 540, 900, 1.32]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'low', cam);
  const ptL = { L: [.4, -.3], R: { ik: [.29, -.6], bend: 1 } }, ptR = { R: [.4, -.3], L: { ik: [-.29, -.6], bend: 1 } };
  toon(ctx, { x: 190, y: 1640, s: 800, who: DOCT, t, arms: p ? ptL : { L: [.4, -.3], R: [.4, -.3] }, hands: p ? { R: 'point' } : 'fist', face: { eyes: p ? 'wide' : 'normal', look: [1, 0], mouth: p ? 'o' : 'flat', browAng: p ? .3 : 0 } });
  toon(ctx, { x: 890, y: 1640, s: 780, who: GRAN, t, ph: 1.2, arms: p ? ptR : { L: [.4, -.3], R: [.4, -.3] }, hands: p ? { L: 'point' } : 'fist', face: { eyes: p ? 'wide' : 'normal', look: [-1, 0], mouth: p ? 'o' : 'flat', browAng: p ? .3 : 0 } });
  toon(ctx, { x: 540, y: 1730, s: 900, who: BOY, t, ph: .4, fright: p ? .3 : 0, squash: p ? 1 + .1 * Math.max(0, 1 - (t - 22.95) * 4) : 1, arms: p ? { L: { ik: [-.05, -.45], bend: 1 }, R: { ik: [.05, -.45], bend: 1 } } : { L: [1.0, .9], R: [1.0, .9] }, hands: p ? 'point' : 'open', wr: 1, handS: .22, face: { eyes: 'wide', look: p ? [0, 0] : [Math.sin(t * 7), 0], mouth: p ? 'teeth' : 'flat', browUp: 1, browAng: p ? -.35 : 0 } });
  if (p) speed(ctx, 1 - at(t, 23.0, .4));
});
// 9 nerves
/* SHOTS.push */ shot(23.5, 25.1, 'cut', (ctx, lt, t) => {
  const cam = camK(t, [[23.5, 540, 930, 1.1], [24.3, 540, 900, 1.2], [25.1, 430, 800, 1.75, easeIn]]); plate(ctx, 'low', cam); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(6,8,38,${.86 * at(t, 23.5, .2)})`; ctx.fillRect(0, 0, W, H); ctx.restore();
  const S = 1080, X = 540, Y = 1740, A = [1.15, 1.25]; const g = ctx.createRadialGradient(X, 850, 30, X, 850, 720); g.addColorStop(0, 'rgba(80,130,255,.6)'); g.addColorStop(1, 'rgba(60,90,255,0)'); ctx.fillStyle = g; ctx.fillRect(-300, 0, 1700, 1800);
  toon(ctx, { x: X, y: Y, s: S, who: BOY, t, shadow: false, alpha: .3, arms: { L: A, R: A }, face: { eyes: 'wide', look: [0, .4], mouth: 'o' } });
  ctx.save(); ctx.translate(X, Y); ctx.scale(S, S); ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowColor = '#ffb300'; ctx.shadowBlur = 26;
  for (const sd of [-1, 1]) { const p = limbPts(sd * .11, -.525, sd, A[0], A[1], .154, .143); drawHand(ctx, p[2][0], p[2][1], .26, { rot: sd * .1, flip: -sd, lw: .001, col: 'rgba(90,130,255,.35)', nerve: 1 }); const P = [[0, -.72], [0, -.55], p[0], p[1], p[2]], L = [[0, -.72], [0, -.29], [sd * .07, -.26], [sd * .08, -.13], [sd * .09, 0]];
    for (const Q of [P, L]) { path(ctx, Q, false); ctx.lineWidth = .013; ctx.strokeStyle = NERVE; ctx.stroke(); for (let i = 0; i < 3; i++) { const k = ((t * 1.5 + i / 3) % 1) * (Q.length - 1), j = Math.floor(k), f = k - j; circle(ctx, lerp(Q[j][0], Q[j + 1][0], f), lerp(Q[j][1], Q[j + 1][1], f), .017); ctx.fillStyle = '#fff'; ctx.fill(); } } }
  ctx.shadowBlur = 0; const b = 1 + .06 * Math.sin(t * 14); ctx.translate(0, -.785); ctx.scale(b, b); const B = [[-.07, -.02, .055], [-.03, -.06, .055], [.03, -.06, .055], [.07, -.02, .055], [-.05, .03, .05], [.05, .03, .05], [0, 0, .07]]; ctx.fillStyle = INK; B.forEach(q => { circle(ctx, q[0], q[1], q[2] + .01); ctx.fill(); }); B.forEach(q => { const h = ctx.createRadialGradient(q[0] - .02, q[1] - .02, .005, q[0], q[1], q[2]); h.addColorStop(0, '#ffd0dc'); h.addColorStop(1, '#ff8fab'); circle(ctx, ...q); ctx.fillStyle = h; ctx.fill(); }); for (const sd of [-1, 1]) { ctx.lineWidth = .009; ctx.strokeStyle = '#c65d7c'; ctx.beginPath(); ctx.arc(sd * .055, -.03, .03, .5, 3.8); ctx.stroke(); } line(ctx, 0, -.1, 0, .06, .009, '#c65d7c'); ctx.restore();
});
// 10 inside the vessel, 11 the fold
/* SHOTS.push */ shot(25.1, 27.0, 'cut', (ctx, lt, t) => { const s = t > 26.3 ? shake(t * 3, 9 * (1 - at(t, 26.9, .2)), 3) : [0, 0], cam = camK(t, [[25.1, 540, 960, 1.0], [27, 540, 960, 1.12]]); cam.x += s[0]; cam.y += s[1]; seq(ctx, 'vessel', 28, kf(t, [[25.1, 0], [26.25, .37], [26.85, .9], [27, 1]], x => x), cam); });
/* SHOTS.push */ shot(27.0, 30.7, 'whip', (ctx, lt, t) => {
  seq(ctx, 'finger', 30, kf(t, [[27.6, 0], [28.05, .3], [28.5, .34], [30.35, 1]], x => x), camK(t, [[27, 540, 960, 1.0], [28.6, 540, 950, 1.04], [30.1, 540, 860, 1.12], [30.7, 540, 860, 1.14]]));
  const a = at(t, 27.55, .15) * (1 - at(t, 28.3, .2)); if (a > 0) for (const sd of [-1, 1]) { ctx.save(); ctx.globalAlpha = a; ctx.translate(540 + sd * (450 - at(t, 27.6, .5) * 45), 900); ctx.scale(-sd, 1); path(ctx, [[-90, -28], [0, -28], [0, -70], [92, 0], [0, 70], [0, 28], [-90, 28]]); fillStroke(ctx, '#ffd23a', 11); ctx.restore(); }
});
// 12 but why
/* SHOTS.push */ shot(30.7, 32.75, 'whip', (ctx, lt, t) => {
  const cam = camK(t, [[30.7, 540, 900, 1.25], [32.75, 540, 880, 1.42]]); plate(ctx, 'yard', cam); const u = popIn(t, 31.1);
  toon(ctx, { x: 500, y: 1760, s: 1080, who: BOY, t, tilt: .1 * u, arms: { L: [1.0, .95 * u], R: [1.0, .95 * u] }, hands: 'open', wr: 1, handS: .24, face: { eyes: 'normal', look: [Math.sin(t * 3) * .8, -.8], mouth: 'flat', browOne: 1, browUp: .5 } });
  hen(ctx, 850, 1500, 1.0, t, { flip: -1, look: Math.sin(t * 5) * .3, flap: t > 31.5 && t < 31.9 });
  [[225, 600, -.2], [880, 560, .2]].forEach(([x, y, r], i) => { const k = popIn(t, 31.4 + i * .12, .2); ctx.save(); ctx.translate(x, y); ctx.rotate(r + Math.sin(t * 6 + i) * .08); ctx.scale(k * .75, k * .75); text(ctx, '?', 0, 0, 230, '#ffd23a', INK, 30); ctx.restore(); });
});
// 13 the soap war
/* SHOTS.push */ shot(32.75, 36.9, 'cut', (ctx, lt, t) => {
  const g1 = t > 33.5 && t < 34.45, f1 = t >= 34.45 && t < 35.3, g2 = t >= 35.3 && t < 36.15, f2 = t >= 36.15, sq = (g1 ? at(t, 34.1, .35) : g2 ? at(t, 35.8, .35) : 0), s = hit(t, f2 ? 36.15 : 34.45, 18), cam = camK(t, [[32.75, 540, 960, 1.0], [34.3, 520, 930, 1.1], [34.5, 540, 960, 1.0, easeOut], [35.3, 540, 960, 1.02], [36.1, 520, 930, 1.12], [36.25, 540, 900, 1.0, easeOut], [36.9, 540, 900, 1.02]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'yard', cam);
  toon(ctx, { x: 860, y: 1640, s: 780, who: BOY, t, ph: .8, arms: { L: [.7, -1.9], R: [.4, -.3] }, face: { eyes: f1 || f2 ? 'wide' : 'normal', look: [-1, f2 ? -.9 : 0], mouth: f1 || f2 ? 'o' : 'smirk' } });
  const GX = 400 + Math.sin(t * 50) * 4 * sq, hold = g1 || g2, lift = f1 || f2;
  const arms = lift ? { L: { ik: [-.27, -.72], bend: -1, rot: -.2 }, R: { ik: [.27, -.72], bend: -1, rot: .2 } } : { L: { ik: [-.05, -.48], bend: 1 }, R: { ik: [.07, -.48], bend: 1 } };
  toon(ctx, { x: GX, y: 1720, s: 980, who: GRAN, t, tilt: hold ? Math.sin(t * 40) * .02 * sq : -.05, squash: 1 - sq * .07, arms, hands: lift ? 'open' : 'fist', wr: 0, handS: .24, face: hold ? { eyes: 'normal', look: [.2, .9], mouth: 'teeth', browAng: .45 } : lift ? { eyes: 'wide', look: [.3, -1], mouth: 'o', browUp: 1.4 } : { eyes: 'normal', look: [0, .8], mouth: 'smile' } });
  let sx = GX + 10, sy = 1720 - .5 * 980, r = 0; if (f1) { const k = t - 34.45; sx += k * 820 * (k < .35 ? 1 : .55 / (k + .2)); sy += -1500 * k + 2050 * k * k; r = k * 14; } else if (f2) { const k = t - 36.15; sx += k * 250; sy -= k * 2600; r = k * 20; } else if (t < 33.5) { sx = lerp(GX - 420, sx, at(t, 33.1, .4)); sy = lerp(1500, sy, at(t, 33.1, .4)); }
  if (sy > -200) { soap(ctx, sx, sy, 1.2 - sq * .15, r); if (lift) for (let i = 1; i < 6; i++) drop(ctx, sx - i * 26, sy + i * 40, 22 - i * 2, .4, 1 - i * .15); }
  hen(ctx, 640, 1830, 1.0, t, { wide: lift, open: lift, look: f2 ? -.5 : 0, flap: lift });
});
// 14 first try
/* SHOTS.push */ shot(36.9, 38.6, 'whip', (ctx, lt, t) => {
  const c = t > 37.36, s = hit(t, 37.36, 18), cam = camK(t, [[36.9, 540, 940, 1.05], [37.4, 540, 900, 1.12], [38.6, 540, 880, 1.24]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'yard', cam); if (c) { ctx.save(); ctx.globalAlpha = .5 * at(t, 37.4, .15); ctx.translate(620, 750); ctx.rotate(t * .5); for (let i = 0; i < 14; i++) { ctx.rotate(TAU / 14); path(ctx, [[0, 0], [-90, 1500], [90, 1500]]); ctx.fillStyle = 'rgba(255,225,110,.7)'; ctx.fill(); } ctx.restore(); }
  toon(ctx, { x: 210, y: 1660, s: 820, who: GRAN, t, arms: { L: [.4, -.2], R: [.4, -.2] }, face: { eyes: 'wide', look: [1, -.4], mouth: 'o', browUp: 1.3 } });
  const hx = .25, hy = -.76, X = 600, S = 1000, Y = 1740;
  toon(ctx, { x: X, y: Y, s: S, who: BOY, t, ph: .5, armLen: 1.3, squash: c ? 1 - .1 * Math.max(0, 1 - (t - 37.36) * 5) : 1.03, arms: { L: [.8, -2.2], R: { ik: [hx, hy], bend: -1, rot: .1 } }, hands: { R: c ? 'fist' : 'open' }, wr: 1, handS: .24, face: c ? { eyes: 'happy', mouth: 'grin', browUp: .5 } : { eyes: 'normal', look: [.6, -1], mouth: 'smirk' } });
  const k = at(t, 36.9, .46), px = X + hx * S, py = Y + hy * S - 25; soap(ctx, lerp(px - 60, px, k), lerp(-250, py, k * k), 1.25, c ? .1 : t * 14); if (c) { circle(ctx, px - 6, py + 42, 34); fillStroke(ctx, CREAM, 11); for (const j of [-34, -8, 18]) { limb(ctx, [[px + j, py + 34], [px + j + 4, py - 2]], 21, CREAM, 8); } for (const [a, b, d] of [[-120, -70, 0], [110, -100, .1], [130, 60, .2]]) sparkle(ctx, px + a, py + b, 70, at(t, 37.42 + d, .15)); }
});
// 15 tire treads
/* SHOTS.push */ shot(38.6, 44.2, 'whip', (ctx, lt, t) => {
  const go = at(t, 42.2, .25), cam = camK(t, [[38.6, 540, 800, 1.15], [40.0, 540, 860, 1.12], [40.6, 390, 1080, 1.35], [41.0, 390, 1080, 1.35], [41.35, 720, 1050, 1.35], [42.0, 720, 1050, 1.37], [42.35, 540, 1000, 1.08, easeOut], [44.2, 540, 1000, 1.16]]);
  const id = 'tire_' + Math.floor((t * 18) % 6); plate(ctx, id, cam, 1);
  // his hand, fingers down in the puddle, next to the tire
  const dip = go * (18 * Math.sin(t * 9) * Math.max(0, 1 - at(t, 42.2, 1))) + kf(t, [[41.9, 0], [42.15, -70], [42.3, 0]]);
  lx.setTransform(1, 0, 0, 1, 0, 0); lx.clearRect(0, 0, W, H); lx.setTransform(ctx.getTransform()); drawHand(lx, 285, 830 + dip, 800, { rot: Math.PI, flip: -1, col: CREAM, wr: 1, arm: 2, lw: .016 });
  lx.globalCompositeOperation = 'source-atop'; const hg = lx.createLinearGradient(60, 700, 560, 1000); hg.addColorStop(0, 'rgba(255,226,160,.28)'); hg.addColorStop(.5, 'rgba(255,240,210,0)'); hg.addColorStop(1, 'rgba(18,30,60,.26)'); lx.fillStyle = hg; lx.fillRect(-300, -300, 1500, 2300); lx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LAY, 0, 0); ctx.restore();
  hen(ctx, 860, 560, .95, t, { shadow: false, flap: true, wide: true, open: true });
  for (const [x, wd] of [[285, 190], [830, 170]]) for (let i = 0; i < 26; i++) { const sd = i % 2 ? 1 : -1, k = (t * 1.8 + i * .618) % 1, a = go * (1 - k * .5); if (a > .02) drop(ctx, x + sd * (wd + k * (120 + (i * 47) % 200)), 1500 - Math.sin(k * 2.8) * (130 + (i * 61) % 260), 34 * (1 - k * .5) * (.6 + (i % 3) * .3), sd * (.5 + k), a); }
  if (go > 0) for (const [x, sd] of [[285, -1], [830, 1]]) { const k = (t * 1.6) % 1; ctx.save(); ctx.globalAlpha = go * (1 - k) * .8; ctx.beginPath(); ctx.ellipse(x, 1520, 60 + k * 170, 14 + k * 34, 0, 0, TAU); ctx.lineWidth = 7; ctx.strokeStyle = '#e4f6ff'; ctx.stroke(); ctx.restore(); }
});
// 16 the marble test
const LAB = (ctx, cam) => plate(ctx, 'lab', cam, .9), labFg = ctx => ctx.drawImage(document.getElementById('lab_fg'), -54, -96, 1188, 2112);
/* SHOTS.push */ shot(44.2, 48.2, 'whip', (ctx, lt, t) => {
  const T0 = 44.9, T1 = 47.0, done = t > T1, cam = camK(t, [[44.2, 540, 980, 1.0], [46.8, 540, 980, 1.08], [47.05, 540, 940, 1.16, easeOut], [48.2, 540, 940, 1.2]]); LAB(ctx, cam); const p1 = clamp((t - T0) / (T1 - T0)), p2 = Math.min(1, p1 * .89 + (done ? Math.min(.04, (t - T1) * .1) : 0));
  const M = []; for (const [x, who, p, w] of [[285, BOY, p1, 1], [795, GRAN, p2, 0]]) { const win = done && w, run = t > T0 && !(win), ph = run ? (t - T0) * (w ? 3.6 : 3.2) % 1 : 0, u = ph < .6 ? ease(ph / .6) : 1 - ease((ph - .6) / .4), hx = lerp(-.14, .14, u), hy = -.42 - Math.sin(u * Math.PI) * .07;
    toon(ctx, { x, y: 1560, s: 900, who, t, ph: x, shadow: false, tilt: run ? (u - .5) * .12 : 0, arms: win ? UP(-.06) : { L: [.3, -.2], R: { ik: [hx, hy], bend: 1 } }, hands: win ? 'open' : 'fist', wr: w, handS: .24, armsFront: true, face: win ? { eyes: 'happy', mouth: 'grin' } : done ? { eyes: 'normal', look: [-1, -.2], mouth: 'frown', browAng: .4 } : { eyes: 'normal', look: [u * 2 - 1, .9], mouth: w ? 'smirk' : 'teeth', browAng: .25 } }, 'lab'); if (run && ph < .6) M.push([x + hx * 900, 1560 + hy * 900 + 30, ['#ff3b3b', '#2f7fff', '#ffcf2f', '#2fc46a'][Math.floor((t - T0) * 3) % 4]]); }
  labFg(ctx); for (const [x, y, c] of M) { circle(ctx, x, y, 21); const g = ctx.createRadialGradient(x - 7, y - 8, 2, x, y, 22); g.addColorStop(0, '#fff'); g.addColorStop(.35, c); g.addColorStop(1, mix(c, '#000000', .4)); fillStroke(ctx, g, 6); drop(ctx, x, y + 42, 13); }
  for (const [x, p, w, col] of [[285, p1, 1, '#2fc46a'], [795, p2, 0, '#ff9f2e']]) { label(ctx, w ? 'WRINKLED' : 'SMOOTH', x, 520, 50, '#fff', INK, w ? -.03 : .03, popIn(t, 45.05 + (w ? 0 : .12))); rrect(ctx, x - 180, 585, 360, 50, 25); fillStroke(ctx, '#fff', 9); if (p > .03) { ctx.save(); rrect(ctx, x - 176, 589, 352, 42, 21); ctx.clip(); ctx.fillStyle = col; ctx.fillRect(x - 176, 589, 352 * p, 42); ctx.fillStyle = 'rgba(255,255,255,.35)'; ctx.fillRect(x - 176, 593, 352 * p, 12); ctx.restore(); } }
  label(ctx, '12% FASTER', 540, 385, 92, '#ffd23a', INK, -.04, popIn(t, 47.0)); confetti(ctx, t, 47.05);
});
// 17 still arguing
/* SHOTS.push */ shot(48.2, 51.2, 'whip', (ctx, lt, t) => {
  const arg = t > 50.0, j = Math.sin(t * 10), cam = camK(t, [[48.2, 540, 980, 1.0], [49.9, 540, 980, 1.05], [50.1, 540, 950, 1.16, easeOut], [51.2, 540, 950, 1.2]], arg ? 12 : 5); LAB(ctx, cam);
  for (const [x, who, sd, ph] of [[270, DOCT, 1, 0], [810, DOC2, -1, 1]]) { const up = arg && (ph ? j > 0 : j < 0); toon(ctx, { x: x + (arg ? sd * 34 : 0), y: 1560, s: 900, who, t, ph, flip: sd, shadow: false, lean: arg ? .06 + (up ? .04 : 0) : 0, talk: up, skin: arg ? '#ffb39f' : undefined, arms: { L: [.5, -.3], R: { ik: [arg ? .27 : .12, arg ? -.62 + (up ? -.05 : 0) : -.5], bend: arg ? 1 : 1 } }, hands: { R: 'point' }, face: { eyes: 'normal', look: [1, 0], mouth: 'teeth', browAng: arg ? .5 : 0 } }, 'lab'); }
  labFg(ctx); hen(ctx, 545, 1245, .85, t, { look: j * .25, wide: arg, flip: j > 0 ? 1 : -1 });
  label(ctx, 'IT HELPS!', 290, 530, 62, '#fff', '#1d8a55', -.04 + (arg ? j * .02 : 0), popIn(t, 48.35)); label(ctx, 'NO DIFFERENCE!', 740, 400, 58, '#fff', '#d2322a', .04 - (arg ? j * .02 : 0), popIn(t, 49.2));
});
// 18 super grip
/* SHOTS.push */ shot(51.2, 53.5, 'cut', (ctx, lt, t) => {
  const p = t > 52.25, s = hit(t, 52.25, 16), cam = camK(t, [[51.2, 540, 960, 1.05], [52.15, 540, 940, 1.12], [52.35, 540, 860, 1.32, easeOut], [53.5, 540, 850, 1.4]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'low', cam); if (p) speed(ctx, .7 * (1 - at(t, 52.4, .4)));
  const X = 560, Y = 1730, S = 1000, sl = at(t, 53.2, .3); toon(ctx, { x: X, y: Y, s: S, who: BOY, t, ph: .6, armLen: 1.25, cape: '#e23b3b', talk: p && t < 53.25, arms: p ? { L: [.85, -2.2], R: { ik: [.24, -.74], bend: -1 } } : { L: [.85, -2.2], R: [.85, -2.2] }, tilt: p ? -.06 : 0, face: { eyes: p ? 'normal' : 'smug', look: [.2, p ? -.4 : 0], mouth: 'smirk', browAng: .4 }, legs: { L: [.22, -.08], R: [.22, -.08] } });
  if (p) soap(ctx, X + .24 * S, Y - .765 * S - 45 + sl * sl * 900, 1.15, .1 + sl * 5);
  hen(ctx, 200, 1700, 1.0, t, { look: -.3 });
});
// 19 his feet do not
/* SHOTS.push */ shot(53.5, 56.05, 'whip', (ctx, lt, t) => {
  const slip = 55.32, k = t - slip, f = k > 0, s = hit(t, slip, 30), cam = camK(t, [[53.5, 540, 930, 1.12], [54.3, 540, 940, 1.14], [54.55, 470, 1390, 1.75, easeOut], [55.3, 470, 1390, 1.82], [55.46, 540, 940, 1.0, easeOut], [56.05, 540, 930, 1.0]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'low', cam);
  const X = 540, Y = 1690, S = 960, st = kf(t, [[54.7, 0], [55.25, 1]]);
  toon(ctx, { x: 905, y: 1640, s: 760, who: GRAN, t, arms: f ? { L: [1.3, 1.2], R: [1.3, 1.2] } : { L: [.8, -2.1], R: [.8, -2.1] }, hands: f ? 'open' : 'fist', face: { eyes: f ? 'wide' : 'smug', look: [-1, f ? -1 : .2], mouth: f ? 'o' : 'smirk', browUp: f ? 1.4 : 0 } });
  if (!f) { soap(ctx, X - 95, Y - 8, .95, 0); toon(ctx, { x: X, y: Y, s: S, who: BOY, t, cape: '#e23b3b', arms: UP(-.04), hands: 'open', wr: 1, handS: .25, legs: { L: [.12 + st * .16, -.05 - Math.sin(st * Math.PI) * .9], R: [.12, -.04] }, face: { eyes: 'happy', mouth: 'grin' } }); }
  else { const yy = Y - 2350 * k + 380 * k * k; toon(ctx, { x: X - 130 * k, y: yy, s: S * (1 - k * .25), sy: Y, sk: Math.max(0, 1 - k * 1.4), who: BOY, t, cape: '#e23b3b', rot: -k * 9, fright: .4, arms: { L: [2.2 + Math.sin(t * 40) * .4, .2], R: [2.2 - Math.sin(t * 40) * .4, .2] }, hands: 'open', wr: 1, handS: .25, legs: { L: [1.1, -.5], R: [.8, -.9] }, face: { eyes: 'wide', mouth: 'o', browUp: 1.5 } }); soap(ctx, X - 95 - k * 1500, Y - 20 - k * 320, .95, -k * 12); for (let i = 0; i < 3; i++) puff(ctx, X - 120 + i * 110, Y - 10 - k * 60, 80 + k * 90, t, '#f4f8ef', 4 + i, 1 - at(t, slip + .1, .5)); if (k < .3) speed(ctx, 1 - k / .3); }
  hen(ctx, 200, 1720, 1.0, t, { wide: f, open: f, flap: f, look: f ? -.6 : .35 });
});
// 20 but his fingers hold
/* SHOTS.push */ shot(56.05, 57.7, 'cut', (ctx, lt, t) => {
  const g = 56.35, s = hit(t, g, 24), k = Math.max(0, t - g), sw = t > g ? Math.sin(k * 9) * .22 * Math.exp(-k * 1.6) : 0, cam = camK(t, [[56.05, 540, 960, 1.0], [57.7, 540, 980, 1.14]]); cam.x += s[0]; cam.y += s[1]; plate(ctx, 'line', cam); const LY = 795, dy = kf(t, [[56.05, -1500], [g, 0, x => x]]);
  for (const [x, c] of [[95, '#ffcf3f'], [985, '#4fb6e8']]) tee(ctx, x, LY + 4, 1.2, c, Math.sin(t * 2.4 + x) * .1 + sw);
  ctx.save(); ctx.translate(540, LY + dy); ctx.rotate(sw); ctx.translate(-540, -LY);
  toon(ctx, { x: 540, y: LY + 788, s: 900, who: BOY, t, shadow: false, cape: '#e23b3b', fright: .2, armLen: 1.5, armsFront: true, arms: { L: { ik: [-.215, -.87], bend: -1 }, R: { ik: [.215, -.87], bend: -1 } }, legs: { L: [.15 + sw * 2, -.1], R: [.15 - sw * 2, -.1] }, face: k > .45 ? { eyes: 'happy', mouth: 'grin' } : { eyes: 'wide', mouth: 'teeth', browUp: 1 } }); ctx.restore();
  hen(ctx, 830, 1640, 1.0, t, { flip: -1, look: -.4, wide: true }); if (k > .5) for (const [x, y, d] of [[210, 640, 0], [860, 620, .1]]) sparkle(ctx, x, y, 80, at(t, g + .55 + d, .15));
});
