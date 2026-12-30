// ---------- cartoon characters lit to sit inside the 3D plates ----------
const CREAM = '#fff0df', CREAM_SH = '#e9c9ab';
const LAY = document.createElement('canvas'); LAY.width = W; LAY.height = H; const lx = LAY.getContext('2d');
// thick outlined limb: list of points
function limb(c, pts, w, col, lw) { c.lineCap = 'round'; c.lineJoin = 'round'; for (const [a, b] of [[w + lw * 2, INK], [w, col]]) { path(c, pts, false); c.lineWidth = a; c.strokeStyle = b; c.stroke(); } }
// o: x, y (feet), s (height), who, pose{arms,legs}, face, hands 'open'|'fist'|'point', wr, lean, tilt, squash, rot, flip, talk
function toonBody(c, o) {
  const s = o.s, k = o.who, lw = .0125, wob = o.t ? Math.sin(o.t * 5 + (o.ph || 0)) * .004 : 0;
  c.save(); c.translate(o.x, o.y); if (o.rot) { c.translate(0, -s * .5); c.rotate(o.rot); c.translate(0, s * .5); }
  const q = (o.squash || 1) + wob; c.scale(s * (o.flip || 1) / Math.sqrt(q), s * q); c.rotate(o.lean || 0);
  const legs = o.legs || { L: [.1, -.04], R: [.1, -.04] }, arms = o.arms || { L: [.4, -.25], R: [.4, -.25] }, hipY = -.29, shY = -.525, tw = k.tw || .26;
  if (k.backHair) k.backHair(c, lw);
  if (o.cape) { c.beginPath(); c.moveTo(-.1, -.56); c.quadraticCurveTo(-.32, -.4, -.36 + Math.sin(o.t * 7) * .03, -.16); c.quadraticCurveTo(-.1, -.1, .16, -.18 + Math.sin(o.t * 7 + 1) * .02); c.lineTo(.1, -.56); c.closePath(); fillStroke(c, o.cape, lw); }
  for (const [n, sd] of [['L', -1], ['R', 1]]) {
    const p = limbPts(sd * .06, hipY, sd, legs[n][0], legs[n][1], .135, .13); limb(c, [p[0], p[1], p[2]], .042, k.legCol || CREAM, lw);
    c.save(); c.translate(p[2][0], p[2][1]); c.rotate(-sd * p[3] * .8); c.beginPath(); c.ellipse(sd * .026, .012, .062, .028, 0, Math.PI, 0); c.lineTo(sd * .026 + .062, .024); c.lineTo(sd * .026 - .062, .024); c.closePath(); fillStroke(c, k.shoe, lw); line(c, sd * .026 - .058, .026, sd * .026 + .058, .026, .012, k.sole || '#fff'); c.restore();
    if (k.short) limb(c, [p[0], [lerp(p[0][0], p[1][0], .85), lerp(p[0][1], p[1][1], .85)]], .075, k.short, lw);
  }
  // torso
  const body = () => { c.beginPath(); c.moveTo(-tw * .36, -.6); c.quadraticCurveTo(-tw * .52, -.58, -tw * .53, -.45); c.lineTo(-tw * (k.flare || .55), k.hem || -.25); c.quadraticCurveTo(0, (k.hem || -.25) + .035, tw * (k.flare || .55), k.hem || -.25); c.lineTo(tw * .53, -.45); c.quadraticCurveTo(tw * .52, -.58, tw * .36, -.6); c.closePath(); };
  body(); c.fillStyle = k.top; c.fill(); c.save(); body(); c.clip(); if (k.detail) k.detail(c, lw, tw);
  const g = c.createLinearGradient(-tw / 2, 0, tw / 2, 0); g.addColorStop(0, 'rgba(255,255,255,.16)'); g.addColorStop(.45, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(20,0,40,.3)'); c.fillStyle = g; c.fillRect(-.4, -.7, .8, .7); c.fillStyle = 'rgba(20,0,40,.28)'; c.beginPath(); c.ellipse(0, -.6, .15, .05, 0, 0, TAU); c.fill(); c.restore(); body(); fillStroke(c, null, lw);
  // head
  const head = () => {
    const hr = .19, hy = -.765; c.save(); c.translate(0, -.6); c.rotate(o.tilt || 0); c.translate(0, .6 + (o.nod || 0));
    circle(c, 0, hy, hr); const hg = c.createRadialGradient(-.07, hy - .08, .02, -.02, hy - .02, .25); hg.addColorStop(0, '#fffaf2'); hg.addColorStop(.55, o.skin || CREAM); hg.addColorStop(1, o.skin ? mix(o.skin, '#50101c', .3) : CREAM_SH); c.fillStyle = hg; c.fill(); fillStroke(c, null, lw);
    for (const sd of [-1, 1]) { ellipse(c, sd * .115, hy + .055, .032, .02); c.fillStyle = 'rgba(245,110,100,.32)'; c.fill(); }
    let f = Object.assign({ eyeR: .044 }, o.face || {}); if (o.talk) { const m = Math.floor(o.t * 11) % 4; f = Object.assign({}, f, { mouth: ['grin', 'o', 'grin', 'flat'][m] }); }
    if (o.t && !f.eyes?.match(/happy|x|squint|spiral/)) { const b = (o.t + (o.ph || 0)) % 2.7; if (b < .1) f.blink = 1; }
    if (k.under) k.under(c, 0, hy, hr, lw); drawFace(c, 0, hy, hr, f, { t: o.t }); if (k.hair) k.hair(c, 0, hy, hr, lw, o); c.restore();
  };
  if (!o.armsFront) { arm('L'); arm('R'); head(); } else { head(); arm('L'); arm('R'); }
  function arm(n) {
    const sd = n === 'L' ? -1 : 1, al = o.armLen || 1.1, a = arms[n]; let a1, a2; if (a.ik) [a1, a2] = ik(sd, sd * tw * .42, shY, a.ik[0], a.ik[1], .14 * al, .13 * al, a.bend || 1); else [a1, a2] = a;
    const p = limbPts(sd * tw * .42, shY, sd, a1, a2, .14 * al, .13 * al), dir = Math.atan2(p[2][0] - p[1][0], -(p[2][1] - p[1][1])), hd = (o.hands && (o.hands[n] || (typeof o.hands === 'string' && o.hands))) || 'fist';
    limb(c, [p[0], p[1], p[2]], .038, k.armCol || CREAM, lw); limb(c, k.long ? [p[0], p[1], [lerp(p[1][0], p[2][0], .8), lerp(p[1][1], p[2][1], .8)]] : [p[0], [lerp(p[0][0], p[1][0], .7), lerp(p[0][1], p[1][1], .7)]], .062, k.sleeve || k.top, lw);
    if (hd === 'open') drawHand(c, p[2][0], p[2][1], o.handS || .24, { col: CREAM, wr: o.wr || 0, rot: a.rot ?? dir, flip: -sd, lw: .05 });
    else if (hd === 'point') { limb(c, [p[2], [p[2][0] + Math.sin(dir) * .085, p[2][1] - Math.cos(dir) * .085]], .024, CREAM, lw); circle(c, p[2][0], p[2][1], .038); fillStroke(c, CREAM, lw); }
    else { circle(c, p[2][0], p[2][1], .04); fillStroke(c, CREAM, lw); for (const j of [-.012, .008]) line(c, p[2][0] + j, p[2][1] - .008, p[2][0] + j, p[2][1] + .018, .006); }
    if (o.prop) o.prop(c, n, p[2], dir, sd, lw);
  }
  c.restore();
}
// light: 'sun' (warm from upper left, green bounce), 'room', 'dark'
const LIGHT = { sun: ['rgba(255,226,160,.30)', 'rgba(18,30,60,.22)', 'rgba(90,150,30,.13)'], room: ['rgba(255,220,160,.25)', 'rgba(20,40,50,.26)', 'rgba(40,60,50,.12)'], lab: ['rgba(255,235,205,.2)', 'rgba(20,45,90,.28)', 'rgba(120,70,30,.18)'] };
function toon(ctx, o, light = 'sun') {
  if (o.shadow !== false) { ctx.save(); ctx.translate(o.x, o.sy ?? o.y); const k = o.sk ?? 1; for (const [a, b, d] of [[.26, .035, .2], [.19, .024, .28]]) { ellipse(ctx, o.s * .05, 6, o.s * a * k, o.s * b * k); ctx.fillStyle = `rgba(4,14,6,${d * k})`; ctx.fill(); } ctx.restore(); }
  lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'source-over'; lx.globalAlpha = 1; lx.clearRect(0, 0, W, H); lx.setTransform(ctx.getTransform()); toonBody(lx, o);
  const [a, b, d] = LIGHT[light], cx = o.x, cy = o.y - o.s * .55, r = o.s * .62; lx.globalCompositeOperation = 'source-atop';
  const g = lx.createLinearGradient(cx - r * .7, cy - r * .8, cx + r * .6, cy + r * .7); g.addColorStop(0, a); g.addColorStop(.42, 'rgba(255,240,210,0)'); g.addColorStop(1, b); lx.fillStyle = g; lx.fillRect(o.x - o.s * 1.4, o.y - o.s * 1.8, o.s * 2.8, o.s * 2.4);
  const h = lx.createLinearGradient(0, o.y - o.s * .35, 0, o.y); h.addColorStop(0, 'rgba(0,0,0,0)'); h.addColorStop(1, d); lx.fillStyle = h; lx.fillRect(o.x - o.s, o.y - o.s * .35, o.s * 2, o.s * .5); lx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); if (o.alpha != null) ctx.globalAlpha = o.alpha; ctx.drawImage(LAY, 0, 0); ctx.restore();
}
// ---------- the cast ----------
const spikes = (c, hx, hy, hr, lw, col, n, len, a0, a1, low) => { c.beginPath(); for (let i = 0; i <= n * 2; i++) { const a = lerp(a0, a1, i / (n * 2)), r = hr * (i % 2 ? 1 + len : 1.02); c[i ? 'lineTo' : 'moveTo'](hx + Math.cos(a) * r, hy + Math.sin(a) * r); } for (let i = n; i >= 0; i--) { const u = i / n, x = lerp(Math.cos(a0), Math.cos(a1), u) * hr; c.lineTo(hx + x, hy - hr * (low + (i % 2 ? .22 : 0) - .2 * Math.pow(2 * u - 1, 2))); } c.closePath(); fillStroke(c, col, lw); };
const BOY = { top: '#ff8a1f', short: '#3d5a99', shoe: '#e23b3b', detail: (c, lw, tw) => { c.fillStyle = '#fff3df'; c.fillRect(-tw, -.49, tw * 2, .045); c.fillRect(-tw, -.4, tw * 2, .02); }, hair: (c, x, y, r, lw, o) => { spikes(c, x, y, r, lw, '#2c2030', 8, .24 + (o.fright || 0), Math.PI + .12, TAU - .12, .52); line(c, x - r * .55, y - r * .82, x - r * .25, y - r * .95, .012, 'rgba(255,255,255,.35)'); } };
const GRAN = { top: '#8c4fc7', tw: .29, flare: .74, hem: -.13, long: true, shoe: '#f07aa0', sole: '#ffd3e0', detail: (c, lw, tw) => { rrect(c, -.085, -.46, .17, .4, .03); fillStroke(c, '#fff4e4', lw * .8); rrect(c, -.05, -.32, .1, .07, .012); fillStroke(c, '#ffd3e0', lw * .7); c.fillStyle = 'rgba(255,255,255,.4)'; for (const [a, b] of [[-.14, -.4], [.14, -.36], [-.15, -.27], [.16, -.22], [-.18, -.18], [.13, -.5]]) { circle(c, a, b, .011); c.fill(); } },
  backHair: (c, lw) => { circle(c, 0, -1.0, .085); fillStroke(c, '#c9ccd8', lw); },
  hair: (c, x, y, r, lw) => { c.beginPath(); c.arc(x, y, r * 1.05, Math.PI - .1, TAU + .1); c.quadraticCurveTo(x + r * .9, y - r * .62, x + r * .1, y - r * .72); c.quadraticCurveTo(x - r * .8, y - r * .66, x - r * 1.04, y + r * .1); c.closePath(); fillStroke(c, '#d8dbe6', lw); for (const k of [-.45, 0, .45]) { c.beginPath(); c.moveTo(x + k * r, y - r * .74); c.quadraticCurveTo(x + k * r * .7, y - r * .95, x + k * r * .25, y - r * 1.03); c.lineWidth = .008; c.strokeStyle = '#9a9db0'; c.stroke(); }
    for (const sd of [-1, 1]) { circle(c, x + sd * .074, y - .004, .063); c.lineWidth = .014; c.strokeStyle = '#d23b5a'; c.stroke(); } line(c, x - .012, y - .006, x + .012, y - .006, .012, '#d23b5a'); for (const sd of [-1, 1]) line(c, x + sd * .137, y - .01, x + sd * .185, y - .03, .012, '#d23b5a'); } };
const DOCT = { top: '#f4f6f8', tw: .28, flare: .62, hem: -.17, long: true, legCol: '#4a4d63', shoe: '#3a2a25', sole: '#1c1412', detail: (c, lw) => { path(c, [[-.05, -.61], [.05, -.61], [0, -.45]]); fillStroke(c, '#6fb3d9', lw * .7); path(c, [[-.014, -.58], [.014, -.58], [.02, -.47], [0, -.44], [-.02, -.47]]); fillStroke(c, '#b3202a', lw * .6); line(c, 0, -.44, 0, -.1, .008); rrect(c, .045, -.42, .06, .06, .008); fillStroke(c, '#fff', lw * .6); },
  hair: (c, x, y, r, lw) => { for (const sd of [-1, 1]) { ellipse(c, x + sd * r * .98, y - .01, .035, .07); fillStroke(c, '#8a8f9c', lw); } line(c, x - r * .93, y - r * .5, x + r * .93, y - r * .5, .034, INK); line(c, x - r * .93, y - r * .5, x + r * .93, y - r * .5, .016, '#555'); circle(c, x + .03, y - r * .62, .055); fillStroke(c, '#e8f1f8', lw); circle(c, x + .03, y - r * .62, .015); c.fillStyle = INK; c.fill(); },
  under: (c, x, y, r, lw) => { c.beginPath(); c.moveTo(x, y + .05); c.quadraticCurveTo(x + .06, y + .03, x + .11, y + .075); c.quadraticCurveTo(x + .05, y + .085, x, y + .068); c.quadraticCurveTo(x - .05, y + .085, x - .11, y + .075); c.quadraticCurveTo(x - .06, y + .03, x, y + .05); fillStroke(c, '#8a8f9c', lw * .8); } };
const DOC2 = { top: '#f4f6f8', tw: .27, flare: .6, hem: -.17, long: true, legCol: '#7a3d55', shoe: '#2c2c3a', detail: (c, lw) => { path(c, [[-.05, -.61], [.05, -.61], [0, -.45]]); fillStroke(c, '#ff9db5', lw * .7); line(c, 0, -.44, 0, -.1, .008); }, backHair: (c, lw) => { ellipse(c, 0, -.7, .235, .2); fillStroke(c, '#b5482a', lw); }, hair: (c, x, y, r, lw) => { c.beginPath(); c.arc(x, y, r * 1.06, Math.PI + .02, TAU - .02); c.quadraticCurveTo(x + r * .8, y - r * .75, x - r * .1, y - r * .82); c.quadraticCurveTo(x - r * .7, y - r * .5, x - r * 1.05, y); c.closePath(); fillStroke(c, '#c9552f', lw); } };
const PATIENT = { top: '#a9d4e6', tw: .27, flare: .66, hem: -.16, legCol: CREAM, shoe: '#d9c7a5', detail: (c) => { c.fillStyle = 'rgba(255,255,255,.55)'; for (let i = -5; i < 6; i++) c.fillRect(i * .05, -.7, .014, .7); }, hair: (c, x, y, r, lw) => { c.beginPath(); c.arc(x, y, r * 1.05, Math.PI + .1, TAU - .1); c.quadraticCurveTo(x + r * .3, y - r * .55, x - r * .35, y - r * .62); c.quadraticCurveTo(x - r * .8, y - r * .5, x - r * 1.03, y - r * .05); c.closePath(); fillStroke(c, '#7a4a28', lw); } };

function hen(ctx, x, y, s, t, o = {}) {
  ctx.save(); ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); ctx.scale(s * (o.flip || 1), s); const L = 8, pk = o.peck ? Math.max(0, Math.sin(t * 7)) * .5 : 0, bob = Math.sin(t * 6) * 3;
  if (o.shadow !== false) { ellipse(ctx, 5, 2, 75, 14); ctx.fillStyle = 'rgba(4,14,6,.4)'; ctx.fill(); }
  for (const a of [-14, 16]) { line(ctx, a, -40, a, -4, 9, INK); line(ctx, a, -40, a, -4, 4, '#ffa42e'); line(ctx, a, -3, a + 16, 0, 7, INK); }
  ctx.translate(0, bob * .5); path(ctx, [[-60, -85], [-112, -135], [-96, -92], [-118, -96], [-70, -52]]); fillStroke(ctx, '#e8d9c4', L); ctx.beginPath(); ctx.ellipse(-5, -75, 70, 48, -.1, 0, TAU); const g = ctx.createRadialGradient(-30, -100, 5, 0, -70, 90); g.addColorStop(0, '#fff'); g.addColorStop(1, '#e2cfb8'); fillStroke(ctx, g, L);
  ctx.save(); ctx.translate(48, -100); ctx.rotate(pk + (o.look || 0)); for (const a of [-12, 4, 18]) { circle(ctx, a + 4, -66, 12); fillStroke(ctx, '#e5322f', L * .8); } ellipse(ctx, 6, -28, 31, 40); fillStroke(ctx, '#fffaf0', L); path(ctx, [[32, -40], [66, -28], [32, -18]]); fillStroke(ctx, '#ffa42e', L * .8); if (o.open) line(ctx, 34, -29, 58, -28, 5); ellipse(ctx, 34, -6, 8, 14); fillStroke(ctx, '#e5322f', L * .7);
  circle(ctx, 14, -42, o.wide ? 13 : 9); fillStroke(ctx, '#fff', 5); circle(ctx, 16, -42, o.wide ? 4 : 6); ctx.fillStyle = INK; ctx.fill(); ctx.restore();
  ctx.save(); ctx.translate(-14, -82); ctx.rotate(o.flap ? Math.sin(t * 32) * .7 - .5 : 0); ellipse(ctx, -14, 8, 38, 24, .15); fillStroke(ctx, '#efe0cb', L); ctx.restore(); ctx.restore();
}
function soap(ctx, x, y, s, r) { ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.scale(s, s); rrect(ctx, -52, -30, 104, 60, 22); const g = ctx.createLinearGradient(0, -30, 0, 30); g.addColorStop(0, '#ffb3d1'); g.addColorStop(1, '#f0609a'); fillStroke(ctx, g, 9); rrect(ctx, -30, -14, 60, 26, 10); ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(180,30,90,.55)'; ctx.stroke(); ellipse(ctx, -24, -20, 16, 5, -.1); ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.fill(); for (const [a, b, c] of [[44, -30, 15], [58, -12, 10], [-50, 18, 12]]) { circle(ctx, a, b, c); fillStroke(ctx, 'rgba(255,255,255,.8)', 4, '#7ab8d8'); } ctx.restore(); }
function bubbles(ctx, x, y, t, n, a = 1, sp = 1) { for (let i = 0; i < n; i++) { const k = (t * .7 * sp + i * .618) % 1, r = 8 + (i * 13) % 24; ctx.save(); ctx.globalAlpha = a * Math.sin(Math.PI * k); const bx = x + ((i * 97) % 500 - 250) * (.5 + k * .6), by = y - k * 420; const g = ctx.createRadialGradient(bx - r * .4, by - r * .4, 1, bx, by, r); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(.5, 'rgba(200,235,255,.18)'); g.addColorStop(1, 'rgba(170,215,255,.75)'); circle(ctx, bx, by, r); ctx.fillStyle = g; ctx.fill(); ctx.lineWidth = 2.5; ctx.strokeStyle = 'rgba(255,255,255,.9)'; ctx.stroke(); ctx.restore(); } }
function confetti(ctx, t, t0) { const k = t - t0; if (k < 0 || k > 2) return; const Q = rng(31); for (let i = 0; i < 70; i++) { const a = Q() * TAU, v = 300 + Q() * 900; ctx.save(); ctx.translate(540 + Math.cos(a) * v * k * .7, 760 + Math.sin(a) * v * k * .6 - 500 * k + 1000 * k * k); ctx.rotate(t * 9 + i); ctx.fillStyle = ['#ff5a5a', '#ffd23a', '#4fce7a', '#4a90ff', '#ff8ad0'][i % 5]; ctx.fillRect(-12, -6, 24, 13 * Math.abs(Math.sin(t * 8 + i)) + 2); ctx.restore(); } }
function speed(ctx, a, col = 'rgba(255,255,255,.75)') { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 540, 820); const Q = rng(3); for (let i = 0; i < 46; i++) { const an = i / 46 * TAU + Q() * .1, r0 = 560 + Q() * 260; path(ctx, [[Math.cos(an) * r0, Math.sin(an) * r0 * 1.35], [Math.cos(an + .012) * 1500, Math.sin(an + .012) * 1500], [Math.cos(an - .012) * 1500, Math.sin(an - .012) * 1500]]); ctx.globalAlpha = a; ctx.fillStyle = col; ctx.fill(); } ctx.restore(); }
function tee(ctx, x, y, s, col, sway = 0) {
  ctx.save(); ctx.translate(x, y); ctx.transform(1, 0, sway, 1, 0, 0); ctx.scale(s, s);
  path(ctx, [[-60, 0], [-125, 45], [-95, 95], [-62, 75], [-62, 200], [62, 200], [62, 75], [95, 95], [125, 45], [60, 0], [25, 18], [-25, 18]]); fillStroke(ctx, col, 9); ctx.fillStyle = 'rgba(30,10,40,.14)'; ctx.fillRect(22, 30, 38, 165); ctx.restore();
}
