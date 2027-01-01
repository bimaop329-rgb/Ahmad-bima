// The channel banner, 2560 x 1440, drawn in three tiles (still 0, 1, 2). On phones only the middle 1546 x 423 is seen: name and heroes stay inside it.
import { T, out, hash, strokes } from '/engine/short/core.js';
import { ENGINEER, LONDONER, soup, penguin } from '/engine/short/cast.js';
import { person } from '/engine/short/hero.js';
const W = 2560, H = 1440, C = document.createElement('canvas'); C.width = W; C.height = H; const c = C.getContext('2d'), I = '#140e14', DECK = 905;
await document.fonts.load('700 200px Poppins');
const sticker = (w, f) => { const a = document.createElement('canvas'); a.width = W; a.height = H; f(a.getContext('2d')); const b = document.createElement('canvas'); b.width = W; b.height = H; const y = b.getContext('2d'); for (let i = 0; i < 32; i++) y.drawImage(a, Math.cos(i / 32 * TAU) * w, Math.sin(i / 32 * TAU) * w); y.globalCompositeOperation = 'source-in'; y.fillStyle = '#fff'; y.fillRect(0, 0, W, H); c.drawImage(b, 0, 0); c.drawImage(a, 0, 0); };
c.fillStyle = '#1389d8'; c.fillRect(0, 0, W, H); c.fillStyle = '#2a9be6'; for (let i = 0; i < 14; i++) { const a = i * TAU / 14; c.beginPath(); c.moveTo(1280, 720); c.lineTo(1280 + 1700 * Math.cos(a), 720 + 1700 * Math.sin(a)); c.lineTo(1280 + 1700 * Math.cos(a + .224), 720 + 1700 * Math.sin(a + .224)); c.fill(); }
// the deck they stand on, bending a little
const y0 = x => DECK + 16 * Math.sin((x - 300) / 2560 * TAU * 1.5), tilt = x => Math.atan((y0(x + 5) - y0(x - 5)) / 10);
const band = (a, b, col) => { c.beginPath(); for (let x = -20; x <= W + 20; x += 20) c.lineTo(x, y0(x) + a); for (let x = W + 20; x >= -20; x -= 20) c.lineTo(x, y0(x) + b); c.closePath(); c.fillStyle = col; c.fill(); c.lineWidth = 9; c.strokeStyle = I; c.stroke(); };
c.fillStyle = '#0d5f9e'; c.fillRect(0, 1180, W, 260); c.fillStyle = '#3aa4dd'; for (let i = 0; i < 46; i++) { c.beginPath(); c.roundRect(hash(i) * W, 1200 + hash(i + 50) * 225, 60 + hash(i + 9) * 130, 9, 5); c.fill(); }
for (const x of [330, 2230]) { c.fillStyle = '#c8b38a'; c.strokeStyle = I; c.lineWidth = 10; c.beginPath(); c.moveTo(x - 75, 950); c.lineTo(x + 75, 950); c.lineTo(x + 105, 1470); c.lineTo(x - 105, 1470); c.closePath(); c.fill(); c.stroke(); c.lineWidth = 5; for (let y = 1020; y < 1440; y += 62) { c.beginPath(); c.moveTo(x - 82, y); c.lineTo(x + 82, y); c.stroke(); } }
band(0, 62, '#b07a45'); c.lineWidth = 5; for (let x = 20; x < W; x += 74) { c.beginPath(); c.moveTo(x, y0(x) + 4); c.lineTo(x, y0(x) + 58); c.stroke(); } band(62, 92, '#8fa3b8');
const put = (who, x, k, o, s = 7, r = 0) => sticker(s, g => { g.translate(x, y0(x) + 4); g.rotate(tilt(x) + r); g.scale(k, k); person(g, who, o); });
// people only seen on computers and TV
[[75, 0, 'shout', 'open', -.08], [335, 1, 'teeth', 'squint', .05], [2215, 4, 'grin', 'happy', -.05], [2455, 8, 'shout', 'wide', .08]].forEach(([x, n, mouth, eyes, r], i) => put(LONDONER(n), x, 335, { hip: [0, .03], lean: r, tilt: -r, feet: { L: [-.16, 0, 0], R: [.16, i % 2 ? -.07 : 0, 0] }, arms: { L: [-.29, -.84, 1], R: [.29, -.86, -1] }, hands: 'open', face: { eyes, mouth, up: 1 } }, 6, r * .6));
// heroes, inside the phone part
put(ENGINEER, 625, 385, { hip: [0, .035], lean: -.06, tilt: .07, feet: { L: [-.16, 0, 0], R: [.16, 0, 0] }, arms: { L: [-.125, -.475, 1], R: [.125, -.475, -1] }, hands: 'grip', prop: q => soup(q, 0, -.49, .35, .7, .4), hat: .03, hatRot: .06, face: { eyes: 'wide', look: [.8, 0], mouth: 'teeth', up: 1.2 } });
sticker(7, g => { const x = 1948; g.translate(x, y0(x) + 4); g.rotate(-.07); g.scale(225, 225); penguin(g, { step: .6, flap: .2, look: -1 }); });
// the name: the last letter has come loose
const L = [...'OOPSBOLT'], Z = 200; c.font = `700 ${Z}px Poppins`; c.textAlign = 'center'; c.lineJoin = 'round'; const ws = L.map(l => c.measureText(l).width - 2), sum = ws.reduce((a, b) => a + b); let x = 1293 - sum / 2; const P = L.map((l, i) => { const p = { l, x: x + ws[i] / 2 + (i === 7 ? 6 : 0), y: 745 + [0, -8, 4, -4, 2, -6, 2, 24][i], r: [-.05, .04, -.03, .04, -.03, .05, -.03, .2][i] }; x += ws[i]; return p; });
for (const [w, col, dy] of [[62, '#fff', 0], [40, I, 0], [40, I, 9], [0, '', 0]]) P.forEach((p, i) => { c.save(); c.translate(p.x, p.y + dy); c.rotate(p.r); if (w) { c.lineWidth = w; c.strokeStyle = col; c.strokeText(p.l, 0, 0); } else { c.fillStyle = i < 4 ? '#fff' : '#ffd21f'; c.fillText(p.l, 0, 0); } c.restore(); });
c.font = '700 54px Poppins'; c.lineWidth = 18; c.strokeStyle = I; c.strokeText('Why things go wrong', 1290, 850); c.fillStyle = '#fff'; c.fillText('Why things go wrong', 1290, 850);
window.renderAt = t => { out.setTransform(1, 0, 0, 1, 0, 0); out.fillStyle = '#000'; out.fillRect(0, 0, 1080, 1920); out.drawImage(C, -Math.round(t) * 1000, 0); };
