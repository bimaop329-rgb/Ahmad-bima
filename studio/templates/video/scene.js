// The picture. One entry in SHOTS per row of storyboard.csv; times come from the real voice (audio/timings.json).
import { shot, mix3, during, mix, blinkAt } from '/engine/film.js'; import { HOME_FIELD, LAMP_CITY, door } from '/engine/sets.js'; import { CAST } from '/engine/cast.js'; import { FACE, HANDS, walk, talk } from '/engine/poses.js';
const V = await (await fetch('/audio/timings.json')).json(), line = id => V.lines.find(l => l.id === id), TOBI = CAST.CHAR_TOBI_12_v03;
const SHOTS = [
  { id: 'VID_000_SHOT_001', from: 0, draw: (t, k) => shot(t, { set: HOME_FIELD, cam: { fov: 30, at: mix3([1.2, 1.5, 10], [.8, 1.6, 8.8], k), look: [-.5, 2, 0] }, par: k * 14, fade: 1 - t / .6, cast: [{ who: TOBI, at: [0, 0, 0], ...FACE.calm, ...talk(line('L001'), t) /* only when this person is the one speaking */, blink: blinkAt(t, 1.4) }] }) },
  { id: 'VID_000_SHOT_002', from: line('L002').start - .2, draw: (t, k, q) => shot(t, { set: LAMP_CITY, cam: { fov: 27, at: mix3([0, 2, 5.4], [0, 2, 4.6], k), look: [.1, 1.8, -2] }, blur: 2.4, softGround: true, cast: [{ who: TOBI, at: [0, 0, -.6], ...FACE.hopeful, ...HANDS.together }] }) } ];
window.renderAt = t => { const i = SHOTS.findLastIndex(s => t >= s.from), s = SHOTS[i], end = SHOTS[i + 1]?.from ?? V.duration + 1; s.draw(t, (t - s.from) / (end - s.from), t - s.from); };
