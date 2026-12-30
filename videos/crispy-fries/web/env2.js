// ---------- props for the wrinkly-fingers reel ----------
const SKIN = '#ffd9b8', SKIN_SH = '#eeb48e', FOLD = '#a8603f', NERVE = '#ffd21f';
// open hand, palm to camera, wrist at (x, y), fingers up; s = wrist to longest tip. o: {wr 0..1, rot, flip, nerve 0..1}
function drawHand(ctx, x, y, s, o = {}) {
  const F = [[-.17, -.4, -.215, -.8], [-.055, -.42, -.065, -.93], [.06, -.42, .075, -.9], [.17, -.4, .215, -.77], [.15, -.17, .37, -.45]];
  const lw = o.lw || 7 / s;
  ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot || 0); ctx.scale(s * (o.flip || 1), s); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const pass = (c, g) => {
    ctx.strokeStyle = c; ctx.fillStyle = c;
    for (const [a, b, d, e] of F) { ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(d, e); ctx.lineWidth = .105 + g * 2; ctx.stroke(); }
    ctx.beginPath(); ctx.roundRect(-.225 - g, -.5 - g, .45 + g * 2, .43 + g * 2, .1); ctx.fill();
    ctx.beginPath(); ctx.roundRect(-.13 - g, -.2, .26 + g * 2, .2 + (o.arm || 0), .02); ctx.fill();
  };
  pass(INK, lw); pass(o.col || SKIN, 0);
  ctx.strokeStyle = SKIN_SH; ctx.lineWidth = .014;
  ctx.beginPath(); ctx.moveTo(-.16, -.33); ctx.quadraticCurveTo(0, -.24, .17, -.36); ctx.moveTo(.1, -.13); ctx.quadraticCurveTo(-.02, -.22, .06, -.33); ctx.stroke();
  if (o.pores) { const Q = rng(12); ctx.fillStyle = `rgba(180,110,10,${.6 * o.pores})`; for (let i = 0; i < 26; i++) { ellipse(ctx, (Q() - .5) * .38, -.47 + Q() * .37, .006 + Q() * .014, .005 + Q() * .011); ctx.fill(); } for (const [a, b, d, e] of F) for (let i = 0; i < 6; i++) { const k = i / 5; ellipse(ctx, lerp(a, d, k) + (Q() - .5) * .07, lerp(b, e, k), .006 + Q() * .01, .006 + Q() * .008); ctx.fill(); } }
  const wr = o.wr || 0;
  if (wr > 0) {
    ctx.strokeStyle = '#9c4f33'; ctx.lineWidth = .0135;
    for (const [a, b, d, e] of F) {
      const an = Math.atan2(d - a, -(e - b)); ctx.save(); ctx.translate(d, e); ctx.rotate(an);
      for (let i = -1; i <= 1; i++) { const L = (.21 - Math.abs(i) * .04) * wr; ctx.beginPath(); ctx.moveTo(i * .027, -.028 + Math.abs(i) * .014); ctx.bezierCurveTo(i * .027 + .014, L * .3, i * .027 - .014, L * .6, i * .027 + .004, L); ctx.stroke(); }
      ctx.lineWidth = .011; for (const q of [.25, .285]) { ctx.beginPath(); ctx.moveTo(-.035 * wr, q); ctx.quadraticCurveTo(0, q + .014, .035 * wr, q); ctx.stroke(); } ctx.restore();
    }
    ctx.globalAlpha = wr * .8; for (const [x, y, w] of [[-.12, -.42, .09], [.02, -.43, .08], [-.1, -.17, .12], [.06, -.12, .08], [-.04, -.28, .1]]) { ctx.beginPath(); ctx.moveTo(x - w / 2, y); ctx.quadraticCurveTo(x, y + .022, x + w / 2, y - .008); ctx.stroke(); } ctx.globalAlpha = 1;
  }
  if (o.nerve) {
    ctx.save(); ctx.globalAlpha = o.nerve; ctx.strokeStyle = o.nerveCol || NERVE; ctx.lineWidth = .02; if (o.nerveCol) ctx.setLineDash([.03, .04]);
    for (const [a, b, d, e] of F) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(a * .3, b * .6, a, b); ctx.lineTo(lerp(a, d, .9), lerp(b, e, .9)); ctx.stroke(); }
    ctx.restore();
  }
  ctx.restore();
}
// hand as a stick-figure prop: grows out of the wrist
const handProp = (sz, wr, open = .25) => (c, k, h, a, side) => drawHand(c, h[0], h[1] + .01, sz, { wr, rot: side * open, flip: -side, lw: .012 });

// close-up of one fingertip pointing up; tip at (x, y)
function tipPath(x, y, w, h, wr, t = 0) {
  const pts = [], r = w / 2, ry = w * .62; let d = 0; const push = (px, py, nx, ny, k) => { const b = wr * w * .017 * Math.sin(k); pts.push([px + nx * b, py + ny * b]); };
  for (let i = 0; i <= 40; i++) push(x - r, y + h - (h - ry) * i / 40, -1, 0, i * 1.1);
  for (let i = 1; i < 60; i++) { const a = Math.PI + Math.PI * i / 60; push(x + Math.cos(a) * r, y + ry + Math.sin(a) * ry, Math.cos(a), Math.sin(a), 44 + i * 1.05); }
  for (let i = 0; i <= 40; i++) push(x + r, y + ry + (h - ry) * i / 40, 1, 0, 107 + i * 1.1);
  return pts;
}
function drawTip(ctx, x, y, w, h, o = {}) {
  const wr = o.wr || 0, pts = tipPath(x, y, w, h, wr);
  path(ctx, pts); ctx.fillStyle = o.col || SKIN; ctx.fill();
  ctx.save(); path(ctx, pts); ctx.clip();
  ctx.fillStyle = 'rgba(190,90,60,.2)'; ctx.fillRect(x + w * .3, y, w, h);
  ellipse(ctx, x - w * .26, y + w * .3, w * .06, w * .14, .5); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill();
  if (o.inside) o.inside();
  else {
    ctx.strokeStyle = SKIN_SH; ctx.lineWidth = w * .016; ctx.lineCap = 'round';
    for (const cy of [1.42, 1.48]) { ctx.beginPath(); ctx.moveTo(x - w * .42, y + w * cy); ctx.quadraticCurveTo(x, y + w * (cy + .07), x + w * .42, y + w * cy); ctx.stroke(); }
    ctx.save(); ctx.globalAlpha *= 1 - wr; for (let i = 1; i <= 5; i++) { ctx.beginPath(); ctx.ellipse(x, y + w * .72, w * .065 * i, w * .09 * i, 0, Math.PI * .95, Math.PI * 2.05); ctx.stroke(); } ctx.restore();
  }
  if (wr > 0) for (let i = -3; i <= 3; i++) {
    const fx = x + i * w * .125, top = y + w * (.1 + Math.abs(i) * .045), L = w * (1.05 - Math.abs(i) * .11) * wr, b = w * .035;
    for (const [dx, c, lw] of [[w * .014, 'rgba(255,255,255,.5)', w * .012], [0, FOLD, w * .02]]) {
      ctx.beginPath(); ctx.moveTo(fx + dx, top); ctx.bezierCurveTo(fx + b + dx, top + L * .3, fx - b + dx, top + L * .62, fx + b * .4 + dx, top + L); ctx.lineWidth = lw; ctx.strokeStyle = c; ctx.lineCap = 'round'; ctx.stroke();
    }
  }
  ctx.restore(); path(ctx, pts); fillStroke(ctx, null, o.lw || 12);
}
function drop(ctx, x, y, s, rot = 0, a = 1) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); sweat(ctx, 0, 0, s, a); ctx.restore(); }
function crossOut(ctx, x, y, s, k) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); const z = 1.8 - .8 * backOut(clamp(k)); ctx.scale(z, z); for (const [w, c] of [[s * .3, INK], [s * .2, '#e8372c']]) { line(ctx, -s, -s, s, s, w, c); line(ctx, s, -s, -s, s, w, c); } ctx.restore(); }
function sunRays(ctx, x, y, t, a, c1 = '#ffd23a', c2 = '#ff9f2e') {
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = c1; ctx.fillRect(-500, -500, 2100, 3000); ctx.translate(x, y); ctx.rotate(t * .25); ctx.fillStyle = c2;
  for (let i = 0; i < 14; i++) { ctx.rotate(TAU / 14); path(ctx, [[0, 0], [-240, 1900], [240, 1900]]); ctx.fill(); } ctx.restore();
}
function label(ctx, str, x, y, size, bg = '#fff', fg = INK, rot = 0, k = 1) {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k); ctx.font = `700 ${size}px Poppins`; const w = ctx.measureText(str).width + size * .8;
  rrect(ctx, -w / 2, -size * .72, w, size * 1.4, size * .3); fillStroke(ctx, bg, 8); text(ctx, str, 0, size * .06, size, fg); ctx.restore();
}
const bg2 = (ctx, a, b) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, a); g.addColorStop(1, b); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); };

function drawBathroom(ctx, t) {
  ctx.fillStyle = '#8fd6dc'; ctx.fillRect(-600, -600, 2300, 3200);
  const R = rng(9); for (let i = -4; i < 12; i++) for (let j = -4; j < 13; j++) { if (R() < .16) { ctx.fillStyle = '#a9e3e6'; ctx.fillRect(i * 150, j * 150, 150, 150); } }
  for (let i = -4; i < 13; i++) line(ctx, i * 150, -600, i * 150, 2400, 6, '#6fbcc6'); for (let j = -4; j < 14; j++) line(ctx, -600, j * 150, 1700, j * 150, 6, '#6fbcc6');
  // round window
  circle(ctx, 190, 420, 150); fillStroke(ctx, '#fff', 12); circle(ctx, 190, 420, 118); fillStroke(ctx, '#4aaeea', 9);
  ctx.save(); circle(ctx, 190, 420, 114); ctx.clip(); drawCloud(ctx, 190 + Math.sin(t * .5) * 30, 450, 60, 2); ctx.restore();
  line(ctx, 190, 302, 190, 538, 12, '#fff'); line(ctx, 72, 420, 308, 420, 12, '#fff');
  // shelf with bottles
  rrect(ctx, 760, 520, 320, 28, 8); fillStroke(ctx, '#c98a4b', 8);
  rrect(ctx, 800, 390, 70, 130, 16); fillStroke(ctx, '#ff7a8a', 8); rrect(ctx, 818, 360, 34, 32, 6); fillStroke(ctx, '#fff', 7);
  rrect(ctx, 900, 420, 80, 100, 14); fillStroke(ctx, '#8b6fe0', 8);
}
function foam(ctx, y, t) {
  const R = rng(21), b = []; for (let i = 0; i < 26; i++) b.push([-160 + i * 56, y + (R() - .5) * 46 + Math.sin(t * 2 + i) * 5, 42 + R() * 38]);
  for (const c of b) { circle(ctx, c[0], c[1], c[2] + 7); ctx.fillStyle = INK; ctx.fill(); }
  for (const c of b) { circle(ctx, ...c); ctx.fillStyle = '#fff'; ctx.fill(); }
  for (const c of b) { circle(ctx, c[0] - c[2] * .3, c[1] - c[2] * .3, c[2] * .22); ctx.fillStyle = '#c5e8f7'; ctx.fill(); }
}
function drawTub(ctx, y) {
  rrect(ctx, -130, y, 1340, 700, [30, 30, 260, 260]); fillStroke(ctx, '#fbfaf6', 12);
  ctx.save(); rrect(ctx, -130, y, 1340, 700, [30, 30, 260, 260]); ctx.clip(); ctx.fillStyle = 'rgba(70,90,140,.13)'; ctx.fillRect(-200, y + 420, 1500, 400); ctx.fillRect(-200, y, 1500, 90); ctx.restore();
  rrect(ctx, -170, y - 26, 1420, 74, 36); fillStroke(ctx, '#fff', 12);
}
function duck(ctx, x, y, s, t) {
  ctx.save(); ctx.translate(x, y + Math.sin(t * 3) * 6); ctx.rotate(Math.sin(t * 2.4) * .07); ctx.scale(s, s);
  ellipse(ctx, 0, 0, 90, 55); fillStroke(ctx, '#ffd23a', 9); circle(ctx, 55, -70, 46); fillStroke(ctx, '#ffd23a', 9);
  ellipse(ctx, 108, -62, 26, 13); fillStroke(ctx, '#ff8a2a', 7); circle(ctx, 66, -80, 8); ctx.fillStyle = INK; ctx.fill(); ellipse(ctx, -18, -4, 40, 24, -.2); fillStroke(ctx, '#f2b52a', 7); ctx.restore();
}
// hats
const showerCap = (ctx, hx, hy, hr, lw) => {
  const p = () => { ctx.beginPath(); ctx.moveTo(hx - hr * .98, hy - hr * .35); ctx.bezierCurveTo(hx - hr * 1.5, hy - hr * 1.7, hx + hr * 1.5, hy - hr * 1.7, hx + hr * .98, hy - hr * .35); ctx.closePath(); };
  p(); ctx.fillStyle = '#ff7fa3'; ctx.fill(); ctx.save(); p(); ctx.clip(); ctx.fillStyle = '#fff'; for (const [a, b] of [[-.6, -.7], [0, -1.05], [.6, -.7], [-.2, -.6], [.35, -1.1], [-.55, -1.1], [.2, -.55]]) { circle(ctx, hx + a * hr, hy + b * hr, .016); ctx.fill(); } ctx.fillStyle = 'rgba(90,0,60,.15)'; ctx.fillRect(hx + hr * .4, hy - hr * 2, hr, hr * 2); ctx.restore(); p(); fillStroke(ctx, null, lw);
  for (let i = -4; i <= 4; i++) { circle(ctx, hx + i * hr * .235, hy - hr * .36 - (1 - (i / 4) ** 2) * .012, .029); fillStroke(ctx, '#ffc1d3', lw * .75); }
};
const docHat = (ctx, hx, hy, hr, lw) => {
  ctx.beginPath(); ctx.arc(hx, hy, hr + .004, Math.PI + .55, -.55); ctx.quadraticCurveTo(hx, hy - hr * .95, hx - hr * .85, hy - hr * .52); ctx.closePath(); fillStroke(ctx, '#6b4a35', lw);
  line(ctx, hx - hr * .9, hy - hr * .5, hx + hr * .9, hy - hr * .5, .03, INK); circle(ctx, hx, hy - hr * .58, .05); fillStroke(ctx, '#e6eef5', lw * .8); circle(ctx, hx, hy - hr * .58, .014); ctx.fillStyle = INK; ctx.fill();
};
const curls = (ctx, hx, hy, hr, lw) => { for (let i = 0; i <= 8; i++) { const a = Math.PI + .25 + i / 8 * (Math.PI - .5); circle(ctx, hx + Math.cos(a) * hr * .98, hy + Math.sin(a) * hr * .98, .055); fillStroke(ctx, '#e08a3c', lw * .8); } };

function drawTire(ctx, x, y, w, h, spin = 0) {
  const p = () => rrect(ctx, x - w / 2, y, w, h, w * .22); p(); ctx.fillStyle = '#3c3a44'; ctx.fill(); ctx.save(); p(); ctx.clip();
  ctx.fillStyle = 'rgba(255,255,255,.08)'; ctx.fillRect(x - w * .36, y, w * .1, h);
  for (let i = -2; i < h / 80 + 2; i++) { const yy = y + i * 80 + (spin % 80); for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(x + sd * w * .06, yy); ctx.lineTo(x + sd * w * .5, yy - 60); ctx.lineWidth = 20; ctx.strokeStyle = '#17151b'; ctx.lineCap = 'round'; ctx.stroke(); } }
  line(ctx, x, y, x, y + h, 20, '#17151b'); ctx.restore(); p(); fillStroke(ctx, null, 12);
}
function drawPrune(ctx, x, y, s, t, face = true) {
  const pts = []; for (let i = 0; i < 90; i++) { const a = i / 90 * TAU, r = s * (1 + .035 * Math.sin(a * 13) + .03 * Math.sin(a * 5 + 1)); pts.push([x + Math.cos(a) * r, y + Math.sin(a) * r * .9]); }
  path(ctx, pts); ctx.fillStyle = '#6a3d7c'; ctx.fill(); ctx.save(); path(ctx, pts); ctx.clip(); ctx.fillStyle = 'rgba(20,0,40,.25)'; ctx.fillRect(x + s * .35, y - s, s, s * 2);
  for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.moveTo(x + i * s * .22, y - s); ctx.bezierCurveTo(x + i * s * .3 + 26, y - s * .4, x + i * s * .3 - 26, y + s * .3, x + i * s * .2, y + s); ctx.lineWidth = s * .035; ctx.strokeStyle = '#472455'; ctx.stroke(); } ctx.restore(); path(ctx, pts); fillStroke(ctx, null, 12);
  if (face) { ctx.save(); ctx.translate(x, y); ctx.scale(s * 4.2, s * 4.2); drawFace(ctx, 0, 0, .19, { eyes: 'half', mouth: 'frown', browAng: -.3 }, {}); ctx.restore(); }
}
