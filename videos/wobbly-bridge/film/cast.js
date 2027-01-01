const SKIN = '#ffd9b8', SKIN_SH = '#eeb48e', FOLD = '#a8603f', NERVE = '#ffd21f';
// ---------- environment & props ----------
function hex2rgb(h) { const n = parseInt(h.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function mix(a, b, t) { const A = hex2rgb(a), B = hex2rgb(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], t))).join(',')})`; }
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
// the rival boss. RIVAL.bare: no moustache, RIVAL.hurt: bandage in place of the hat
// ---------- the cast of the bridge story ----------
const hardHat = (c, x, y, r, lw, col = '#fdfdf8') => { c.beginPath(); c.moveTo(x - r * 1.04, y - r * .42); c.bezierCurveTo(x - r * 1.12, y - r * 1.75, x + r * 1.12, y - r * 1.75, x + r * 1.04, y - r * .42); c.closePath(); fillStroke(c, col, lw); c.save(); c.clip(); c.fillStyle = 'rgba(40,60,110,.2)'; c.fillRect(x + r * .42, y - r * 2, r, r * 2); c.restore(); c.beginPath(); c.moveTo(x - .03, y - r * .5); c.quadraticCurveTo(x - .035, y - r * 1.3, x - .025, y - r * 1.42); c.lineTo(x + .025, y - r * 1.42); c.quadraticCurveTo(x + .035, y - r * 1.3, x + .03, y - r * .5); c.closePath(); fillStroke(c, col, lw * .8); rrect(c, x - r * 1.28, y - r * .56, r * 2.56, .05, .025); fillStroke(c, col, lw); };
const ENGINEER = { top: '#ff7a1a', tw: .31, flare: .6, hem: -.2, long: true, sleeve: '#24406e', legCol: '#24406e', shoe: '#3a241b', sole: '#1a100c',
  detail: (c, lw, tw) => { path(c, [[-.07, -.62], [.07, -.62], [.045, -.18], [-.045, -.18]]); fillStroke(c, '#fff', lw * .8); path(c, [[-.016, -.59], [.016, -.59], [.026, -.34], [0, -.3], [-.026, -.34]]); fillStroke(c, '#1f7a5a', lw * .7); for (const y of [-.46, -.32]) for (const s of [-1, 1]) { c.fillStyle = '#eaffb0'; c.fillRect(s > 0 ? .055 : -.25, y, .195, .04); } for (const s of [-1, 1]) line(c, s * .055, -.62, s * .05, -.18, lw * .9); },
  hair: (c, x, y, r, lw, o) => { for (const s of [-1, 1]) { path(c, [[x + s * r * .8, y - .09], [x + s * r * 1.14, y - .07], [x + s * r * 1.03, y - .035], [x + s * r * 1.16, y], [x + s * r * .93, y + .035]]); fillStroke(c, '#b5531f', lw * .8); } c.save(); c.translate(x, y - r * .5 - (o.hat || 0)); c.rotate((o.hatRot || 0)); c.translate(-x, -(y - r * .5)); hardHat(c, x, y, r, lw); c.restore();
    if (o.splash) { const k = o.splash; c.save(); circle(c, x, y, r * 1.02); c.clip(); c.beginPath(); c.moveTo(x - r * 1.1, y - r * .6); c.lineTo(x + r * 1.1, y - r * .6); c.lineTo(x + r * 1.1, y + .05 * k); for (let i = 0; i <= 8; i++) { const u = x + r * (1 - i / 4), d = [.05, .13, .07, .16, .09, .18, .06, .12, .04][i] * k; c.quadraticCurveTo(u + .02, y + d + .03, u - .02, y + d * .5); } c.closePath(); fillStroke(c, '#8fc93a', lw); c.restore(); circle(c, x, y, r); c.lineWidth = lw; c.strokeStyle = INK; c.stroke(); for (const s of [-1, 1]) { circle(c, x + s * .072, y - .005, .047); fillStroke(c, '#fff', .013); if (o.blinkS) line(c, x + s * .072 - .04, y, x + s * .072 + .04, y, .014); else { circle(c, x + s * .072, y, .016); c.fillStyle = INK; c.fill(); } } line(c, x - .05, y + .105, x + .05, y + .105, .014); circle(c, x + .03, y - .07, .026); fillStroke(c, '#ff9b3d', lw * .7); } } };
// the bowl of soup: held in front with both hands. a: tilt of the soup, sp: how hard it splashes
const bowl = (c, x, y, a, sp, t, lw = .0125, w = .17) => { c.save(); c.translate(x, y); c.rotate(a * .35);
  c.beginPath(); c.moveTo(-w, 0); c.bezierCurveTo(-w * .95, w * .95, w * .95, w * .95, w, 0); c.closePath(); fillStroke(c, '#f7f3ea', lw); c.save(); c.clip(); c.fillStyle = '#2d63b8'; c.fillRect(-w, .03, w * 2, .022); c.fillStyle = 'rgba(40,40,90,.18)'; c.fillRect(w * .35, 0, w, w); c.restore(); rrect(c, -w * .42, w * .68, w * .84, .024, .01); fillStroke(c, '#f7f3ea', lw);
  const h = .055 * a; c.beginPath(); c.moveTo(-w * .97, 0); c.bezierCurveTo(-w, -.03 - h * 1.5, -w * .3, -.035 - h, 0, -.03); c.bezierCurveTo(w * .3, -.035 + h, w, -.03 + h * 1.5, w * .97, 0); c.quadraticCurveTo(0, .035, -w * .97, 0); c.closePath(); fillStroke(c, '#8fc93a', lw * .9); for (const k of [-.45, .1, .5]) { circle(c, k * w, -.022 - h * -k * .9, .014); fillStroke(c, '#ff9b3d', lw * .5); }
  if (sp > .05) for (let i = 0; i < 7; i++) { const u = (t * 1.7 + i * .29) % 1, s = a > 0 ? -1 : 1, q = .012 + .012 * ((i * 7) % 3); circle(c, s * (w * .7 + u * (.1 + .05 * i) * sp), -.05 - Math.sin(u * 3.1) * .16 * sp + u * u * .2, q * (1 - u * .5)); fillStroke(c, '#8fc93a', lw * .7); } c.restore(); };
// people of London, summer of 2000
const TOPS = ['#e8433f', '#2f7fd6', '#f5b82e', '#3fae6a', '#8a55c9', '#ef7fa8', '#22a7a4', '#f4f1ea', '#d9642a', '#34487a'], HAIRC = ['#2f241f', '#6d4023', '#d9a548', '#a8a29c', '#b5531f', '#1f1a22'];
const PERSON = n => { const k = n % 6, top = TOPS[(n * 7 + 3) % 10], hc = HAIRC[(n * 5 + 1) % 6], lady = k === 1 || k === 4; return { top, tw: lady ? .27 : .3, flare: lady && k === 4 ? .9 : .56, hem: k === 4 ? -.1 : -.24, short: k % 3 === 0 ? '#3d5a99' : null, legCol: k === 4 || k % 3 === 0 ? CREAM : ['#33466e', '#6b5a45', '#2e2a36'][n % 3], shoe: ['#fff', '#3a2a25', '#e23b3b'][n % 3], sole: '#ddd',
  detail: (c, lw, tw) => { const m = n % 4; c.fillStyle = 'rgba(255,255,255,.85)'; if (m === 0) for (let i = 0; i < 4; i++) c.fillRect(-tw, -.56 + i * .08, tw * 2, .032); else if (m === 1) star5(c, 0, -.43, .055, 0, '#ffe14d'); else if (m === 2) { for (const s of [-1, 1]) line(c, s * .085, -.62, s * .085, -.36, .032, '#6b3d22'); } else { path(c, [[-.05, -.61], [.05, -.61], [0, -.53]]); fillStroke(c, '#fff', lw * .6); } },
  backHair: lady ? c => { ellipse(c, 0, -.71, .225, .22); fillStroke(c, hc, .0125); } : null,
  hair: (c, x, y, r, lw, o) => { if (k === 2) { c.beginPath(); c.arc(x, y, r * 1.05, Math.PI + .2, TAU - .2); c.closePath(); fillStroke(c, TOPS[(n * 3) % 10], lw); rrect(c, x - .02, y - r * .42, r * 1.35, .034, .015); fillStroke(c, TOPS[(n * 3) % 10], lw); } else if (k === 5) spikes(c, x, y, r, lw, hc, 8, .22 + (o.fright || 0), Math.PI + .12, TAU - .12, .52); else if (k === 3) { for (const s of [-1, 1]) { ellipse(c, x + s * r * .98, y - .02, .034, .06); fillStroke(c, hc, lw * .8); } } else { c.beginPath(); c.arc(x, y, r * 1.07, Math.PI - .02, TAU + .02); c.quadraticCurveTo(x + r * .8, y - r * .66, x - r * .1, y - r * .72); c.quadraticCurveTo(x - r * .8, y - r * .5, x - r * 1.05, y); c.closePath(); fillStroke(c, hc, lw); } } }; };
// a penguin who waddles the same way
function penguin(c, x, y, s, o = {}) { c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s, s); const L = .03;
  for (const d of [-1, 1]) { c.save(); c.translate(d * .15, -.02 - Math.max(0, d * (o.step || 0)) * .1); ellipse(c, d * .03, 0, .13, .05); fillStroke(c, '#ff9b2e', L); c.restore(); }
  for (const d of [-1, 1]) { c.save(); c.translate(d * .29, -.62); c.rotate(-d * (.45 + (o.flap || 0))); ellipse(c, d * .02, .2, .075, .24); fillStroke(c, '#26304a', L); c.restore(); }
  c.beginPath(); c.moveTo(0, -1.12); c.bezierCurveTo(.42, -1.12, .3, -.72, .37, -.42); c.bezierCurveTo(.42, -.02, .16, -.02, 0, -.02); c.bezierCurveTo(-.16, -.02, -.42, -.02, -.37, -.42); c.bezierCurveTo(-.3, -.72, -.42, -1.12, 0, -1.12); fillStroke(c, '#26304a', L);
  c.beginPath(); c.moveTo(0, -.72); c.bezierCurveTo(.26, -.78, .3, -.1, 0, -.08); c.bezierCurveTo(-.3, -.1, -.26, -.78, 0, -.72); c.fillStyle = '#fffaf0'; c.fill(); for (const d of [-1, 1]) { ellipse(c, d * .1, -.87, .12, .13); c.fillStyle = '#fffaf0'; c.fill(); }
  for (const d of [-1, 1]) { circle(c, d * .1, -.9, .062); fillStroke(c, '#fff', .02); if (o.blink) line(c, d * .1 - .05, -.9, d * .1 + .05, -.9, .02); else { circle(c, d * .1 + (o.look || 0) * .025, -.9, .026); c.fillStyle = INK; c.fill(); } } path(c, [[-.075, -.83], [.075, -.83], [0, -.72]]); fillStroke(c, '#ff9b2e', L * .8); c.restore(); }
