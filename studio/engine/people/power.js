// THE POWER FACE of the hero (the owner, 2 Jan 2027: "exactly like their angry look", "just a flash of it, like lights blinking"; "when he gets stronger, when they laugh at him, this face should come out";
// "in the arena let's change his face expression like that"; "when they clap for him, it now disappears"). Dark upper face and sharp glowing eyes as Grave and his mother have them, in her violet.
export const RAGE = { glare: 1, ice: 1, angry: 1, brow: -1, wide: 0, sad: 0, lid: 0, round: 0, sweat: 0, blink: 0, pain: 0, peek: 0, tear: 0, squeeze: 0, ring: 0, happy: 0, puff: 0, red: 0 };
// a lamp that blinks. flash: on, off, on, off, on a little longer, off. comes: the same, and it stays on. goes: it blinks and stays off
export const flash = t => +[[0, .10], [.17, .25], [.36, .78]].some(([a, b]) => t >= a && t < b), comes = t => t < 0 ? 0 : t < .36 ? flash(t) : 1, goes = t => 1 - comes(t);
// whoever is hit still looks hurt: while it really hurts (pain, pressed eyes, dizzy) the lamp is out, and then it is back
const hurts = f => (f.pain > .5 && !(f.peek > .5)) || f.squeeze > .5 || f.dizzy > .5;
export const rage = (f = {}, on = 1) => !on || (on < 2 && hurts(f)) ? f : { ...f, ...RAGE, frown: f.grit > .2 || f.open > .2 || f.smile > .15 ? 0 : .6 };
// a person whose face follows his power: when() = 0, 1, or 2 (also while it hurts), asked every time he is posed
export const empower = (w, when) => { const pose = w.pose; w.pose = p => pose(p?.face || when() ? { ...p, face: rage(p?.face, when()) } : p); return w; };
