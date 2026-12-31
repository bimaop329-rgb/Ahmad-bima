const SKIN = '#ffd9b8', SKIN_SH = '#eeb48e', FOLD = '#a8603f', NERVE = '#ffd21f';
// ---------- environment & props ----------
function hex2rgb(h) { const n = parseInt(h.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function mix(a, b, t) { const A = hex2rgb(a), B = hex2rgb(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], t))).join(',')})`; }
// ---------- the cast of the elevator story ----------
const topHat = (c, x, y, r, lw, col = '#2b2733', band = '#8a2f2f', h = .25) => { path(c, [[x - .115, y - r * .74], [x - .135, y - r * .74 - h], [x + .135, y - r * .74 - h], [x + .115, y - r * .74]]); fillStroke(c, col, lw); c.fillStyle = 'rgba(255,255,255,.13)'; c.fillRect(x - .09, y - r * .74 - h + .02, .03, h - .06); c.fillStyle = band; c.fillRect(x - .114, y - r * .74 - .06, .228, .045); ellipse(c, x, y - r * .74, .2, .03); fillStroke(c, col, lw); };
const beard = (c, x, y, r, lw, col, len = .11) => { c.beginPath(); c.moveTo(x - r * 1.0, y - .02); c.quadraticCurveTo(x - r * .98, y + r * .8, x - .07, y + r + len * .7); c.quadraticCurveTo(x, y + r + len, x + .07, y + r + len * .7); c.quadraticCurveTo(x + r * .98, y + r * .8, x + r * 1.0, y - .02); c.lineTo(x + r * .84, y - .02); c.quadraticCurveTo(x + r * .72, y + .125, x, y + .128); c.quadraticCurveTo(x - r * .72, y + .125, x - r * .84, y - .02); c.lineTo(x - r * 1.0, y - .02); c.closePath(); fillStroke(c, col, lw); };
const coat = (vest, tie) => (c, lw, tw) => { path(c, [[-.075, -.61], [.075, -.61], [.05, -.2], [-.05, -.2]]); fillStroke(c, vest, lw * .8); path(c, [[-.05, -.61], [.05, -.61], [0, -.5]]); fillStroke(c, '#fffaf0', lw * .6); path(c, [[-.045, -.6], [-.04, -.55], [0, -.572], [.04, -.55], [.045, -.6], [0, -.582]]); fillStroke(c, tie, lw * .6); for (let i = 0; i < 3; i++) { circle(c, 0, -.45 + i * .07, .009); c.fillStyle = INK; c.fill(); } for (const s of [-1, 1]) { path(c, [[s * .075, -.61], [s * .13, -.5], [s * .06, -.4]], false); c.lineWidth = lw * .8; c.strokeStyle = INK; c.stroke(); } };
const OTIS = { top: '#27566b', tw: .3, flare: .66, hem: -.13, long: true, legCol: '#3a3440', shoe: '#2a2226', sole: '#120d10', detail: coat('#d9a02c', '#a3262e'), under: (c, x, y, r, lw) => beard(c, x, y, r, lw, '#6d4023'),
  hair: (c, x, y, r, lw, o) => { for (const s of [-1, 1]) { ellipse(c, x + s * r * .95, y - .05, .035, .06); fillStroke(c, '#6d4023', lw * .8); } c.save(); c.translate(0, -(o.hat || 0)); topHat(c, x, y, r, lw, '#23303b', '#d9a02c', .24); c.restore(); } };
const AXEMAN = { top: '#e9dcc0', tw: .36, flare: .56, legCol: '#4d4438', shoe: '#33261f', long: true, sleeve: '#e9dcc0', detail: (c, lw, tw) => { for (const s of [-1, 1]) line(c, s * .085, -.62, s * .1, -.24, .03, '#8c3b22'); c.fillStyle = '#4d4438'; c.fillRect(-tw, -.32, tw * 2, .2); line(c, -tw, -.32, tw, -.32, lw); for (const s of [-1, 1]) { circle(c, s * .098, -.315, .014); fillStroke(c, '#e0b040', lw * .5); } line(c, 0, -.6, 0, -.33, lw * .5, 'rgba(60,40,30,.6)'); },
  under: (c, x, y, r, lw) => beard(c, x, y, r, lw, '#c8572a', .07),
  hair: (c, x, y, r, lw) => { for (const s of [-1, 1]) { ellipse(c, x + s * r * .96, y - .04, .035, .065); fillStroke(c, '#c8572a', lw * .8); } c.beginPath(); c.moveTo(x - r * 1.02, y - r * .5); c.quadraticCurveTo(x - r * 1.15, y - r * 1.35, x + .02, y - r * 1.32); c.quadraticCurveTo(x + r * 1.15, y - r * 1.25, x + r * 1.0, y - r * .5); c.closePath(); fillStroke(c, '#5c6b57', lw); c.beginPath(); c.moveTo(x - r * 1.0, y - r * .52); c.quadraticCurveTo(x - r * .4, y - r * .36, x + r * .35, y - r * .5); c.quadraticCurveTo(x - r * .4, y - r * .78, x - r * 1.0, y - r * .52); fillStroke(c, '#465342', lw); } };
const DOCKER = { top: '#b5472f', tw: .3, flare: .55, legCol: '#46536b', shoe: '#33261f', detail: (c, lw, tw) => { c.fillStyle = 'rgba(255,240,220,.85)'; for (let i = 0; i < 5; i++) c.fillRect(-tw, -.57 + i * .065, tw * 2, .02); path(c, [[-.1, -.45], [.1, -.45], [.13, -.2], [-.13, -.2]]); fillStroke(c, '#46536b', lw * .8); for (const s of [-1, 1]) line(c, s * .08, -.45, s * .1, -.61, .022, '#46536b'); },
  under: (c, x, y, r, lw) => { c.beginPath(); c.moveTo(x, y + .04); for (const s of [1, -1]) c.quadraticCurveTo(x + s * .1, y + .02, x + s * .11, y + .085); c.quadraticCurveTo(x - .05, y + .09, x, y + .06); fillStroke(c, '#3b2a22', lw * .6); },
  hair: (c, x, y, r, lw, o) => { c.save(); c.translate(x, y - r * .6 - (o.hat || 0)); c.rotate((o.hat || 0) * 2); c.beginPath(); c.moveTo(-.19, .03); c.quadraticCurveTo(-.2, -.13, 0, -.14); c.quadraticCurveTo(.2, -.13, .19, .03); c.closePath(); fillStroke(c, '#3f4c66', lw); line(c, -.19, .035, .19, .035, .034, INK); c.restore(); } };
// people of the crowd: n picks the look
const CROWD = n => { const Q = rng(n * 77 + 5); for (let i = 0; i < 5; i++) Q(); const tops = ['#4a4452', '#5d4a3b', '#2f4a4f', '#6b3036', '#3e4a35', '#7a6248', '#39405e', '#8a7a62'], lady = n % 3 === 0, top = lady ? ['#8f5a78', '#5f7d8a', '#b98a55', '#7a8a5a', '#a35b4e'][n % 5] : tops[n % 8], hc = ['#2f241f', '#6d4023', '#b98a4a', '#8d8a88', '#4a2f22'][Math.floor(Q() * 5)], cap = !lady && n % 4 === 1;
  return lady ? { top, tw: .28, flare: .95, hem: -.03, long: true, shoe: '#33261f', detail: (c, lw) => { line(c, -.12, -.3, .12, -.3, .025, 'rgba(30,15,30,.4)'); path(c, [[-.05, -.61], [.05, -.61], [0, -.53]]); fillStroke(c, '#fff', lw * .6); }, backHair: c => { circle(c, 0, -.76, .215); fillStroke(c, top, .0125); }, hair: (c, x, y, r, lw) => { c.beginPath(); c.arc(x, y, r * 1.12, Math.PI - .1, TAU + .1); c.quadraticCurveTo(x + r * .7, y - r * .75, x, y - r * .78); c.quadraticCurveTo(x - r * .7, y - r * .75, x - r * 1.1, y + .02); c.closePath(); fillStroke(c, mix(top, '#fff3df', .45), lw); } }
    : { top, tw: .3, flare: .6, hem: -.16, long: true, legCol: '#3a3440', shoe: '#241d20', detail: coat(['#c9b48a', '#8a4b3c', '#56707a'][n % 3], '#fff4e0'), under: n % 2 ? (c, x, y, r, lw) => beard(c, x, y, r, lw, hc, .05) : null, hair: (c, x, y, r, lw) => { for (const s of [-1, 1]) { ellipse(c, x + s * r * .95, y - .04, .035, .06); fillStroke(c, hc, lw * .8); } if (cap) AXEMAN.hair(c, x, y, r, lw); else topHat(c, x, y, r, lw, ['#2b2733', '#4b3a30', '#59545c'][n % 3], ['#8a2f2f', '#c9b48a', '#2b2733'][n % 3], .16 + Q() * .1); } }; };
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
