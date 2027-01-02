// LAUGHED AT, THE WHOLE FILM: every shot is a function in s02.js, s03.js .. ( export default { 201: async () => .. } , number = scene * 100 + shot). film.txt is the order, voice.py the voices, timeline.py -> timeline.json the times.
//   node studio/engine/render.js studio/tests/film stills 201,202 <out>      a still of a shot (number)
//   node studio/engine/render.js studio/tests/film clip out.mp4 10012 10020   the film from second 12 to 20 (10000 + seconds)
import * as kit from '/kit.js'; const MAP = {}, K = kit.K, TL = await fetch('/timeline.json').then(r => r.ok ? r.json() : { shots: [], lines: [] }), FAST = await fetch('/speed.json').then(r => r.ok ? r.json() : {}); let last = null;   // speed.json: shots that run faster than they were built: speed, or [speed, second where it begins]
const words = (a, b, s) => TL.lines.filter(l => l.who === 'N').flatMap(l => l.words).filter(w => w.s >= a - .12 && w.s < b).map(w => ({ w: w.w, s: w.s - a, e: w.e - a }));
window.renderAt = async t => { const film = t >= 10000, T = Math.round((t - 10000) * 30 + .02) / 30 + 1e-4, q = film ? TL.shots.find(s => T >= s.s && T < s.e) || TL.shots[TL.shots.length - 1] : null, n = film ? q.n || (q.clip === 'fight' && q.a === 40.2 ? 1309 : 0) : t, i = TL.shots.find(s => s.n === n), s = Math.floor(n / 100), m = MAP[s] ||= (await import(`/s${String(s).padStart(2, '0')}.js`)).default;
  if (film && !m[n]) { kit.out.fillStyle = '#888'; kit.out.fillRect(0, 0, 1920, 1080); return; } if (!m[n]) throw new Error('no picture ' + n);
  const sp = [FAST[n] || 1, 0].flat().slice(0, 2);   // [how fast, where it begins]
  if (film) Object.assign(K, { still: 0, n, t: T, u: (T - q.s) * sp[0] + sp[1], d: (q.e - q.s) * sp[0] + sp[1], words: words(q.s, q.e), lines: TL.lines }); else { const d = i ? (i.e - i.s) * sp[0] + sp[1] : 1.3; Object.assign(K, { still: 1, n, t: (i?.s || 0) + d * .7, u: d * .7, d, words: i ? words(i.s, i.e) : [], lines: TL.lines }); }
  kit.reset(); await m[n](); };
