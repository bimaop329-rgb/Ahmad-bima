// LAUGHED AT, THE WHOLE FILM IN PICTURES (D-070): one finished picture for every shot, scene by scene, for the owner to look at before anything moves.
//   node studio/engine/render.js studio/tests/film stills 201,202 <out>      number = scene * 100 + shot. Each scene is a file s02.js, s03.js .. with  export default { 201: async k => ..., }
// The poses are key poses of the shots: the animation later starts from them. Places: sets3d/*.py, plates/<place>_<camera>[_<time of day>]
import * as kit from '/kit.js'; const MAP = {};
window.renderAt = async n => { const s = Math.floor(n / 100), m = MAP[s] ||= (await import(`/s${String(s).padStart(2, '0')}.js`)).default; if (!m[n]) throw new Error('no picture ' + n); kit.reset(); await m[n](); };
