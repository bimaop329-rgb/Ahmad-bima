// Oopsbolt banner (2560 x 1440, painted at double size) and logo. Stills 0, 1, 2 are three parts of the banner, 3 is the logo.
// On computers only the strip y 508 to 932 is seen, on phones only its middle 1546: faces and name stay inside. No place or line from one single video.
import { out, hash, strokes, clouds, crown } from '/engine/short/core.js';
import { KING, CHEF, PIRATE, CAVEMAN, SCIENTIST, VIKING, PHARAOH, ASTRO, GRANDMA, GIRL } from '/engine/short/cast2.js';
import { person, HEAD, hand } from '/engine/short/hero.js';
const W = 2560, H = 1440, SS = 2, I = '#140e14'; await document.fonts.load('700 200px Poppins');
const EYE = HEAD.y + .004, sheet = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
const [C, c] = sheet(W * SS, H * SS); c.scale(SS, SS);
const lg = (g, x0, y0, x1, y1, l) => { const q = g.createLinearGradient(x0, y0, x1, y1); l.forEach(([p, k]) => q.addColorStop(p, k)); return q; }, rg = (g, x, y, r, l, r0 = 0) => { const q = g.createRadialGradient(x, y, r0, x, y, r); l.forEach(([p, k]) => q.addColorStop(p, k)); return q; };
// ---- sky
c.fillStyle = lg(c, 0, 0, 0, 1080, [[0, '#07215c'], [.35, '#0f55b5'], [.62, '#2f96e4'], [.86, '#9fdcf6'], [1, '#ffe9b8']]); c.fillRect(0, 0, W, H);
for (let i = 0; i < 90; i++) { c.globalAlpha = .3 + hash(i) * .6; c.fillStyle = '#fff'; c.beginPath(); c.arc(hash(i + 3) * W, hash(i + 40) * 330, 1 + hash(i + 70) * 2.6, 0, 7); c.fill(); } c.globalAlpha = 1;
strokes(c, W, 1000, ['#bfe6ff', '#0b3f90'], 700, 130, 5, .07);
const COL = { cols: [[74, 120, 190], [186, 218, 244], [255, 252, 242]] };
clouds(c, W, H, [[1290, 960, 175], [860, 1010, 190], [1730, 1000, 190], [330, 1000, 235], [2230, 1010, 225], [-20, 930, 210], [2590, 920, 215]], COL); clouds(c, W, H, [[420, 330, 120], [2060, 290, 130], [1270, 250, 90]], { ...COL, seed: 5 });
// light behind the name
c.fillStyle = rg(c, 1280, 700, 900, [[0, 'rgba(255,255,255,.35)'], [1, 'rgba(255,255,255,0)']]); c.fillRect(0, 0, W, H);
// ---- planet
{ c.save(); c.translate(2300, 850); c.scale(1.05, 1.05); c.rotate(-.32); const r = 92, ring = (a, b) => { for (const [w, k] of [[46, I], [30, '#f3c98a'], [12, '#fff0cf'], [4, '#b9793f']]) { c.lineWidth = w; c.strokeStyle = k; c.beginPath(); c.ellipse(0, 0, 158, 40, 0, a, b); c.stroke(); } };
  c.shadowColor = 'rgba(255,170,80,.9)'; c.shadowBlur = 110; c.fillStyle = '#ff8a3c'; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); c.shadowBlur = 0; c.shadowColor = 'transparent'; ring(Math.PI, TAU); c.beginPath(); c.arc(0, 0, r, 0, 7); c.fillStyle = '#ff9a48'; c.fill(); c.save(); c.clip(); for (const [y, h, k] of [[-80, 22, '#ffc27a'], [-46, 26, '#e8662a'], [-8, 16, '#ffbf70'], [22, 30, '#d9531f'], [62, 20, '#ffad5c']]) { c.fillStyle = k; c.beginPath(); c.ellipse(0, y + h / 2, 110, h * .62, 0, 0, 7); c.fill(); } c.translate(-r, -r); strokes(c, 2 * r, 2 * r, ['#fff0c8', '#a83c12'], 260, 46, 4, .35); c.translate(r, r); c.fillStyle = rg(c, -40, -30, 170, [[0, 'rgba(255,250,220,.55)'], [.35, 'rgba(255,250,220,0)'], [.6, 'rgba(70,10,50,.1)'], [1, 'rgba(50,5,50,.85)']]); c.fillRect(-r, -r, 2 * r, 2 * r); c.restore(); c.lineWidth = 8; c.strokeStyle = I; c.beginPath(); c.arc(0, 0, r, 0, 7); c.stroke(); ring(0, Math.PI); c.restore(); }
// ---- hills and trees
const hill = (f, cols, line) => { c.save(); c.beginPath(); c.moveTo(0, H); for (let x = 0; x <= W; x += 10) c.lineTo(x, f(x)); c.lineTo(W, H); c.closePath(); c.fillStyle = lg(c, 0, 960, 0, H, cols); c.fill(); c.lineWidth = line; c.strokeStyle = I; c.stroke(); c.clip(); c.translate(0, 940); strokes(c, W, 500, ['#173d1a', '#d4e860', '#8fce3c', '#245c22'], 5200, 26, 4, .5, -1.5, 3); c.restore(); };
hill(x => 1000 + 34 * Math.sin(x / 330 + 1), [[0, '#7fbf4a'], [1, '#2b6b2a']], 6);
const TR = [0, 1, 2].map(v => crown(900, 1060, [['#1f4d22', '#3f8a2c', '#86bd35', '#e0ea62'], ['#5a2a12', '#b5561c', '#ec9a2c', '#ffdb6a'], ['#17502f', '#2f8a46', '#6cc04e', '#cdea6a']][v], v + 3)); [[30, 1120, 330, 0], [2560, 1120, 330, 1]].forEach(([x, y, w, v]) => c.drawImage(TR[v], x - w / 2, y - w * 1.18, w, w * 1.18));
hill(x => 1140 - 46 * Math.cos((x - 1280) / 620) * Math.exp(-(((x - 1280) / 1500) ** 2)), [[0, '#9bd64a'], [.5, '#4f9a33'], [1, '#1d4f22']], 9);
// ---- one figure, held at one point of the body (ax, ay): own light and a soft shadow behind it
const fig = (x, y, k, who, o, r = 0, ax = 0, ay = 0) => { const w = Math.ceil(k * 2.9), [A, a] = sheet(w * SS, w * SS); a.scale(SS, SS); a.translate(w / 2, w / 2); a.rotate(r); a.scale(k, k); a.translate(-ax, -ay); person(a, who, o); a.setTransform(SS, 0, 0, SS, 0, 0); a.globalCompositeOperation = 'source-atop'; a.fillStyle = lg(a, w * .3, w * .2, w * .75, w * .8, [[0, 'rgba(255,236,170,.2)'], [.4, 'rgba(255,236,170,0)'], [.6, 'rgba(20,20,90,0)'], [1, 'rgba(20,20,90,.22)']]); a.fillRect(0, 0, w, w);
  c.save(); c.shadowColor = 'rgba(5,20,60,.6)'; c.shadowBlur = 22 * SS; c.shadowOffsetX = 7 * SS; c.shadowOffsetY = 9 * SS; c.filter = 'brightness(1.13) saturate(1.1)'; c.drawImage(A, x - w / 2, y - w / 2, w, w); c.restore(); };
// bigger, living eyes: dark pupil with two lights
const pupils = (lx, ly, one) => a => { for (const e of one ? [-.056] : [-.056, .056]) { const x = e + lx * .014, y = EYE + ly * .014; a.fillStyle = '#fff'; a.beginPath(); a.ellipse(e, EYE, .034, .036, 0, 0, 7); a.fill(); a.fillStyle = 'rgba(40,40,90,.14)'; a.beginPath(); a.ellipse(e, EYE - .004, .034, .032, 0, Math.PI, 0); a.fill(); a.fillStyle = I; a.beginPath(); a.arc(x, y, .0195, 0, 7); a.fill(); a.fillStyle = '#fff'; a.beginPath(); a.arc(x - .007, y - .007, .0068, 0, 7); a.arc(x + .008, y + .008, .0032, 0, 7); a.fill(); } };
const feet = { L: [-.11, 0, 0], R: [.11, 0, 0] };
// ---- the name in thick letters
{ const L = [...'OOPSBOLT'], Z = 218; c.font = `700 ${Z}px Poppins`; c.textAlign = 'center'; c.lineJoin = 'round'; const ws = L.map(l => c.measureText(l).width + 3), sum = ws.reduce((a, b) => a + b); let x = 1262 - sum / 2; const P = L.map((l, i) => { const p = { l, x: x + ws[i] / 2, y: 876 + [4, -5, 3, -4, 3, -5, 3, -3][i], r: [-.04, .03, -.03, .03, -.03, .04, -.03, .04][i] }; x += ws[i]; return p; });
  const each = (dy, f) => P.forEach((p, i) => { c.save(); c.translate(p.x, p.y + dy); c.rotate(p.r); f(p.l, i); c.restore(); });
  c.save(); c.shadowColor = 'rgba(4,14,50,.75)'; c.shadowBlur = 60 * SS; c.shadowOffsetY = 26 * SS; each(20, l => { c.lineWidth = 46; c.strokeStyle = I; c.strokeText(l, 0, 0); }); c.restore();
  for (let d = 30; d >= 0; d -= 2) each(d, l => { if (l === 'O') { c.fillStyle = I; c.beginPath(); c.ellipse(0, -78, 37, 45, 0, 0, 7); c.fill(); } c.lineWidth = 44; c.strokeStyle = I; c.strokeText(l, 0, 0); });
  for (let d = 20; d >= 2; d -= 1) each(d, (l, i) => { c.lineWidth = 14; c.strokeStyle = c.fillStyle = i < 4 ? (d > 11 ? '#3c6fb4' : '#6f9fd8') : (d > 11 ? '#a84a06' : '#d9720c'); c.strokeText(l, 0, 0); c.fillText(l, 0, 0); });
  each(0, (l, i) => { c.lineWidth = 14; c.strokeStyle = c.fillStyle = i < 4 ? lg(c, 0, -180, 0, 8, [[0, '#ffffff'], [.5, '#f4faff'], [1, '#b9dcff']]) : lg(c, 0, -180, 0, 8, [[0, '#fff58a'], [.45, '#ffd91f'], [1, '#ff9d0a']]); c.strokeText(l, 0, 0); c.fillText(l, 0, 0); });
  each(0, (l, i) => { const [A, a] = sheet(300 * SS, 300 * SS); a.scale(SS, SS); a.translate(150, 250); a.font = c.font; a.textAlign = 'center'; a.lineJoin = 'round'; a.lineWidth = 14; a.strokeStyle = a.fillStyle = '#fff'; a.strokeText(l, 0, 0); a.fillText(l, 0, 0); a.globalCompositeOperation = 'destination-out'; a.translate(3, 6); a.strokeText(l, 0, 0); a.fillText(l, 0, 0); c.globalAlpha = .9; c.drawImage(A, -150, -250, 300, 300); });
  // ---- the cast, all over the name
  const top = i => P[i].y - 172, wide = (lx, ly, mouth, up = 1) => ({ face: { eyes: 'wide', mouth, up } , faceOver: pupils(lx, ly) });
  const seat = (i, dx, k, who, o, r = 0, dy = 0) => fig(P[i].x + dx, top(i) + dy, k, who, { hip: [0, .0], hem: 0, feet: { L: [-.11, -.13, .15], R: [.11, -.16, .1] }, ...o }, r, 0, -.35);
  seat(0, 20, 218, CHEF, { ...wide(.8, .2, 'grin'), arms: { L: [-.17, -.4, -1], R: [.3, -.74, -1] }, hands: 'open', tilt: -.08 }, -.05);
  seat(1, 18, 218, GRANDMA, { face: { eyes: 'happy', mouth: 'smile', up: .5 }, arms: { L: [-.16, -.39, -1], R: [.16, -.39, 1] }, tilt: .08, feet: { L: [-.09, -.12, .1], R: [.1, -.15, .1] } }, .03, 4);
  seat(2, 10, 218, KING, { ...wide(-.6, .5, 'o'), arms: { L: [-.17, -.4, -1], R: [.17, -.4, 1] }, hands: 'open' }, 0, 2);
  seat(4, -14, 218, SCIENTIST, { ...wide(.3, -.8, 'shout', 1.4), arms: { L: [-.17, -.4, -1], R: [.27, -.86, -1] }, hands: { L: 'flat', R: 'point' }, tilt: .05 }, -.03, 2);
  seat(5, 20, 218, PIRATE, { face: { eyes: 'wide', mouth: 'grin', up: .8 }, faceOver: pupils(.8, .3, 1), arms: { L: [-.17, -.4, -1], R: [.17, -.4, 1] }, hands: 'flat', tilt: .1 }, .05, 4);
  // one holds on with one hand, one slides off
  fig(P[7].x + 71, top(7) + 14, 242, CAVEMAN, { ...wide(-.5, .9, 'shout', 1.5), hip: [.02, 0], feet: { L: [-.16, -.03, .4], R: [.2, -.1, .5] }, arms: { L: [-.17, -1.0, -1], R: [.31, -.72, 1] }, hands: { L: 'fist', R: 'open' }, tilt: .1, fright: .6 }, -.2, -.17, -.99);
  fig(P[0].x - 78, P[0].y - 112, 236, GIRL, { ...wide(.7, -.3, 'shout', 1.5), feet: { L: [-.13, -.04, .4], R: [.16, -.12, .4] }, arms: { L: [-.1, -1.0, -1], R: [.15, -1.0, 1] }, hands: 'fist', tilt: .05, fright: .5 }, .62, .03, -1.0); }
// sides, seen on computers and TV
fig(118, 1170, 590, PHARAOH, { face: { eyes: 'wide', mouth: 'smirk', up: 1 }, faceOver: pupils(.9, -.1), feet, arms: { L: [-.19, -.43, -1], R: [.19, -.43, 1] }, hands: 'open', tilt: .05 });
fig(352, 1150, 520, VIKING, { face: { eyes: 'wide', mouth: 'shout', up: 1 }, faceOver: pupils(.9, -.2), feet, arms: { L: [-.19, -.43, -1], R: [.2, -.45, 1] }, hands: 'fist', tilt: -.05 });
fig(2310, 770, 330, ASTRO, { face: { eyes: 'wide', mouth: 'grin', up: 1 }, faceOver: pupils(-.8, .1), feet: { L: [-.11, -.13, .15], R: [.11, -.16, .1] }, arms: { L: [-.33, -.84, 1], R: [.18, -.4, 1] }, hands: 'open', tilt: -.08 }, .06, 0, -.35);
c.fillStyle = rg(c, 1280, 720, 1640, [[0, 'rgba(10,6,40,0)'], [1, 'rgba(10,6,40,.3)']], 900); c.fillRect(0, 0, W, H);
// ---- the logo
const N = 2160, [G, g] = sheet(N, N); { g.fillStyle = rg(g, N / 2, N * .48, N * .72, [[0, '#8fe0ff'], [.35, '#2f9df0'], [.75, '#0d4fb0'], [1, '#082c70']]); g.fillRect(0, 0, N, N); g.save(); g.globalAlpha = .13; g.fillStyle = '#fff'; for (let i = 0; i < 14; i++) { const a = i * TAU / 14; g.beginPath(); g.moveTo(N / 2, N / 2); g.lineTo(N / 2 + 2000 * Math.cos(a), N / 2 + 2000 * Math.sin(a)); g.lineTo(N / 2 + 2000 * Math.cos(a + .22), N / 2 + 2000 * Math.sin(a + .22)); g.fill(); } g.restore();
  // a thick letter O with somebody looking out of it
  const cx = N / 2, cy = N / 2 + 10, O = (dy, ro, ri, f) => { g.beginPath(); g.ellipse(cx, cy + dy, ro, ro * 1.0, 0, 0, TAU); g.ellipse(cx, cy + dy, ri, ri * 1.02, 0, 0, TAU, true); g.fillStyle = f; g.fill('evenodd'); };
  g.save(); g.shadowColor = 'rgba(2,10,40,.8)'; g.shadowBlur = 120; g.shadowOffsetY = 50; g.fillStyle = I; g.beginPath(); g.arc(cx, cy + 40, 930, 0, 7); g.fill(); g.restore();
  g.save(); g.beginPath(); g.arc(cx, cy + 20, 640, 0, 7); g.clip(); g.fillStyle = rg(g, cx, cy, 660, [[0, '#2f9df0'], [.6, '#0d4fb0'], [1, '#041a4c']]); g.fillRect(0, 0, N, N);
  const face = (o, hands) => { const [A, a] = sheet(N, N), K = 3150; a.setTransform(K, 0, 0, K, cx, cy + .835 * K); person(a, CAVEMAN, o); a.setTransform(1, 0, 0, 1, 0, 0); g.save(); g.filter = 'brightness(1.1) saturate(1.1)'; g.shadowColor = 'rgba(2,10,40,.7)'; g.shadowBlur = 60; g.drawImage(A, 0, 0); g.restore(); };
  face({ tilt: .05, feet, arms: { L: [-.13, -.4, 1], R: [.13, -.4, -1] }, face: { eyes: 'wide', mouth: 'shout', up: 1.4 }, faceOver: pupils(0, 0) }); g.restore();
  for (let d = 70; d >= 0; d -= 4) O(d, 900, 560, I); for (let d = 52; d >= 4; d -= 2) O(d, 850, 612, d > 28 ? '#a84a06' : '#d9720c'); O(0, 850, 612, lg(g, 0, cy - 850, 0, cy + 850, [[0, '#fff58a'], [.45, '#ffd91f'], [1, '#ff9d0a']]));
  g.lineCap = 'round'; g.strokeStyle = 'rgba(255,255,255,.9)'; g.lineWidth = 34; g.beginPath(); g.arc(cx, cy, 800, 3.5, 4.35); g.stroke(); g.beginPath(); g.arc(cx, cy, 800, 4.5, 4.58); g.stroke();
  // his hands hold the edge
  for (const e of [-1, 1]) { g.save(); g.translate(cx + e * 395, cy + 395); g.rotate(-e * .72); g.scale(2900, 2900); g.shadowColor = 'rgba(60,20,0,.55)'; g.shadowBlur = 40; hand(g, 0, 0, Math.PI / 2, 'flat', -e, '#f7f1e6', 1); g.restore(); } }
window.renderAt = t => { out.setTransform(1, 0, 0, 1, 0, 0); out.imageSmoothingQuality = 'high'; out.fillStyle = '#000'; out.fillRect(0, 0, 1080, 1920); if (t > 2.5) out.drawImage(G, 0, 0, 1080, 1080); else out.drawImage(C, -Math.round(t) * 1000, 0, W, H); };
