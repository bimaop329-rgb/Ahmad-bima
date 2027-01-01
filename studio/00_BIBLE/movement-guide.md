# Animation movement guide

Instructions for Claude Code. Read this whole file before you touch any animation.

**Goal:** make my cartoon story videos feel alive. Characters act, the camera tells the story, and the world keeps moving.

The numbers come from studying two 2D "What If" cartoons from the TOI channel, frame by frame (about 9.5 minutes, 25 fps). Learn the movement only. Design my own characters, faces, clothes, logos and places. Never copy theirs.

## Do this first

1. Look at my project. Find the animation tool, the frame rate, the scene files and the render command. Keep the tool I already use.
2. Render the current video, or a 20 second part. Save one frame every half second and look at them.
3. List the 10 weakest moments with times. For each, name the rule below that it breaks.
4. Fix **one 15 second scene** first. Render it, check it with the checklist, and show me before and after.
5. Wait for my OK, then fix the rest scene by scene.

Don't change the story, the voice or the timing of the words unless I ask.

## What good looks like (measured)

| Thing | Target |
|---|---|
| Typical shot length | 1.3 to 1.5 seconds |
| Normal range | 0.6 to 2.8 seconds |
| Shots over 3 seconds | Rare. Save them for a big moment |
| Camera locked still | About 6 shots in 10 |
| Slow push in | About 3 shots in 10 |
| Pan, tilt or pull out | About 1 shot in 10 |
| Normal push in speed | 7 to 10% bigger per second |
| Strong push in | 17% per second or more |
| Frozen picture | Almost never. Something always moves |

The main lesson: **the camera is often still, but the picture is not.** Don't add zoom to every shot to hide stiff characters. Fix the characters.

## Rule 1: Every shot has one clear action

Write one line for each shot before you animate it: *who does what, and what changes by the end.*

- Weak: "He stands in the kitchen."
- Good: "He lifts the spoon, stops, and looks at the camera."

Start the action in the first 0.2 seconds. Cut while something is still moving or just after it lands. Don't wait for everything to stop.

When the shot changes, also change the size (wide, medium, close) or the angle. Don't use two nearly identical shots in a row, except for a joke.

## Rule 2: Characters move in poses, not in slides

Never move a whole character like a sticker. A pose change has four parts:

1. **Dip:** a small move the wrong way, 2 frames
2. **Move:** fast, 4 to 7 frames
3. **Overshoot:** goes a little too far, 5 to 10%
4. **Settle:** comes back, 2 to 4 frames

Timing at 25 fps (for 30 fps, multiply by 1.2):

| Action | Frames |
|---|---|
| Face change (sleepy to shocked) | 3, with one in-between face |
| Arm or hand gesture | 6 to 7 |
| Opening an object, such as an umbrella | 8 to 9 |
| Crouching or sitting | About 14 |
| Super fast arrival | 2 to 3 |
| Blink | About 5 |

More rules for bodies:

- **Order:** eyes first, then head, then body, then arms. Start each one 1 to 3 frames after the last.
- **Late parts:** hair, hoods, straps, sleeves and held items follow 2 to 3 frames behind.
- **Curves:** hands and heads travel in curves, not straight lines.
- **Feet:** a planted foot must not slide.
- **Weight:** heavy things start slowly and stop hard. Light things start fast and float.
- **Turn:** pass through a front or three-quarter view. Don't just flip the drawing.

## Rule 3: Faces do the acting

- Change the eyebrows, eyelids, pupils and mouth together. One alone looks dead.
- Build at least 8 faces per main character: neutral, bored, happy, laughing, shocked, sad, angry, thinking.
- The listener reacts too. Give them a blink, a look or an eyebrow.
- When talking, change the mouth every 2 to 4 frames. Use at least 4 mouth shapes. Close the mouth in pauses.
- Use real word timings from the voice if the project has them. Use random mouths only as a backup.
- Add a small head nod or eyebrow lift on the most important word.
- For a joke, hold the serious face 0.4 to 0.8 seconds. Keep only the blink and breathing.

## Rule 4: The world moves by itself

Each shot needs movement on **at least three levels**:

| Level | Examples |
|---|---|
| Far | Clouds, a distant train, birds, lights turning on |
| Middle | People walking, cars, leaves, a flag, steam, a clock |
| Near | Dust, rain, a passing shoulder, a leaf, falling paper |

- Each item gets its own speed and start time. Never move them all together.
- People in the back have small jobs: talk, turn, point, drink. Give each a different seed.
- Keep them quieter than the main action. If my eye goes to the background, calm it down.
- When the hero does something big, **the world answers**: papers fly, hair blows, people turn, lamps swing, dust jumps.
- The answer comes 1 to 4 frames after the cause and fades over 0.5 to 1.5 seconds.

## Rule 5: The scene has depth

- Flat characters with clean dark outlines on a softly lit, painted or 3D-looking place. This contrast makes the hero easy to see.
- Use at least 4 layers: sky, far, character, near. Near layers move more than far layers.
- Blur the background a little in close-ups.
- Every character has a soft shadow touching the ground. It moves with the feet and shrinks in a jump.
- Match the light to the place: warm lamp, blue night, orange evening. Tint the characters too.
- Let characters walk toward the camera and grow, or pass behind objects.

## Rule 6: The camera has a reason

| Move | Use it for |
|---|---|
| Locked | Acting, jokes, clear action |
| Slow push in | A thought, a secret, rising worry |
| Fast push in | Shock. Make it 0.2 to 0.4 seconds, then hold |
| Pull out | Show how big, how alone, or a surprise |
| Pan or follow | Someone moving, or a new thing to see |
| Shake | A real hit only. 0.2 to 0.4 seconds, fading |

Ease the start and the end. Use one main move per shot. Never cut off a face or important text.

## Rule 7: Speed and impact

For super speed or a strong hit:

1. Hold still for 6 to 10 frames, with a small lean back.
2. Leave or arrive in 2 to 3 frames.
3. Draw 3 to 6 speed streaks in the character's own colors. Fade them in about 4 frames.
4. Leave something behind: dust, a spinning leaf, a falling crumb.
5. Show someone reacting.

For a big hit, freeze the hit for 2 to 3 frames, then add the shake, dust and sound.

## Rule 8: Movement and sound agree

- Put the key frame of an action on the important word, within 2 frames.
- Every clear action gets a sound: step, cloth, whoosh, click, thud.
- Each place has a quiet background sound.
- Use silence just before the biggest moment.

## The motion toolkit

If the project uses JavaScript or TypeScript (canvas, SVG, Remotion, Three.js), save this as `motion.js` and use it. For another tool, write the same functions in that language. These are starting values, so adjust them by eye.

```js
// motion.js: every function depends only on time t (seconds), so any frame renders the same every time.
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, p) => a + (b - a) * p;
export const prog = (t, start, dur) => clamp((t - start) / dur);
export const easeOut = p => 1 - Math.pow(1 - p, 3);
export const easeIn = p => p * p * p;
export const easeInOut = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
// Goes past 1, then settles. s = how far it overshoots.
export const overshoot = (p, s = 1.7) => 1 + (s + 1) * Math.pow(p - 1, 3) + s * Math.pow(p - 1, 2);

// Same seed, same number. Never use Math.random() while drawing.
export const rand = seed => { const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// Pose change: small dip the wrong way, fast move, overshoot, settle.
export function pose(t, start, from, to, { anti = .08, move = .24, dip = .08, s = 1.7 } = {}) {
  const back = from - (to - from) * dip;
  if (t < start) return from;
  if (t < start + anti) return lerp(from, back, easeOut(prog(t, start, anti)));
  return lerp(back, to, overshoot(prog(t, start + anti, move), s));
}

// Breathing and weight shift, different for each character (seed).
export function idle(t, seed = 1) {
  const r = rand(seed), w = 2 * Math.PI;
  const breath = Math.sin(t * w * (.28 + r * .08) + r * 9);
  return { scaleY: 1 + breath * .012, scaleX: 1 - breath * .008,
    headY: breath * -2.5, headRot: Math.sin(t * w * .13 + r * 20) * 1.6, sway: Math.sin(t * w * .09 + r * 5) * 3 };
}

// Blink: 1 = open, 0 = closed. One blink every ~2 to 4 seconds, lasting about 5 frames.
export function blink(t, seed = 1) {
  const slot = 3, n = Math.floor(t / slot), at = n * slot + .5 + rand(seed * 31 + n) * 2, d = t - at;
  return d < 0 || d > .2 ? 1 : Math.abs(d - .1) / .1;
}

// Mouth shape index. Changes every ~3 frames while talking, closed (0) otherwise.
export function mouth(t, talking, shapes = 4, seed = 1) {
  return talking ? Math.floor(rand(Math.floor(t / .12) * 7 + seed) * shapes) : 0;
}

// Hair, hoods, straps, held items: same motion as the body but late.
export const follow = (fn, t, delay = .08) => fn(t - delay);

// Camera. moves: [{start, dur, x, y, zoom, ease}], shakes: [{at, amp, dur}]
export function camera(t, moves, shakes = []) {
  let c = { x: moves[0].x ?? 0, y: moves[0].y ?? 0, zoom: moves[0].zoom ?? 1, rot: 0 };
  for (const m of moves) {
    if (t < m.start) break;
    const p = m.dur ? (m.ease || easeInOut)(prog(t, m.start, m.dur)) : 1;
    for (const k of ['x', 'y', 'zoom']) if (m[k] !== undefined) c[k] = lerp(c[k], m[k], p);
  }
  for (const s of shakes) {
    const d = t - s.at, len = s.dur ?? .3; if (d < 0 || d > len) continue;
    const a = s.amp * Math.pow(1 - d / len, 2);
    c.x += Math.sin(d * 95) * a; c.y += Math.cos(d * 80) * a; c.rot += Math.sin(d * 70) * a * .03;
  }
  return c;
}

// Depth: 0 = sky (barely moves), 1 = the character's layer, 1.5 = foreground.
export function layer(cam, depth) {
  return { x: -cam.x * depth, y: -cam.y * depth, scale: 1 + (cam.zoom - 1) * depth };
}
```

How to use it in a scene:

```js
import { pose, idle, blink, mouth, follow, camera, layer } from './motion.js';

const t = frame / fps;
const cam = camera(t, [
  { start: 0, x: 0, y: 0, zoom: 1 },
  { start: 0.2, dur: 1.4, zoom: 1.12 },
], [{ at: 1.1, amp: 8 }]);

const body = idle(t, 7);                         // 7 = this character's seed
const armAt = time => pose(time, 0.4, -10, 65);  // arm angle in degrees
const arm = armAt(t);
const sleeve = follow(armAt, t);                 // same move, a little late
const eyesOpen = blink(t, 7);
const mouthShape = mouth(t, isTalking, 4, 7);    // isTalking comes from the voice timing
const sky = layer(cam, 0.1);
const hero = layer(cam, 1);
const nearLeaves = layer(cam, 1.4);
```

Each character part needs the right turning point: the arm turns at the shoulder, the head at the neck. Fix those points before you tune the timing.

## Plan each shot like this

```
Shot 12 | 1.4 s | medium
Words: "And then he lifts it."
Action: Hero grips the bar, leans back, lifts
Face: unsure -> shocked at 0.9 s
Camera: locked, shake at 1.0 s
World: far = clouds | middle = crowd turns | near = dust jumps
Sound: grip, creak, crowd gasp
Cut on: the bar going out of the picture
```

## Check before you show me

Render it and look at real frames. Don't judge from the code. Look at 12 frames in a row around each big action.

- [ ] I understand each shot with the sound off
- [ ] No character slides, floats or freezes
- [ ] Every pose change has a dip, an overshoot and a settle
- [ ] Faces change when feelings change, and listeners react
- [ ] At least three levels of the world move, at different speeds
- [ ] Nothing in the background steals attention
- [ ] Feet stay planted and shadows touch the ground
- [ ] The camera is still in more than half of the shots
- [ ] Most shots are under 3 seconds, unless there is a reason
- [ ] Big actions land on the right word
- [ ] No jumps, flicker, missing parts or cut-off faces
- [ ] The same frame looks the same each time you render it

If anything fails, fix it and render again. Then tell me what you changed, in a short list with times.

## Common mistakes

- Zooming on every shot
- Everything bouncing all the time. Big moves need quiet moments around them
- The same speed for every movement
- All background people moving in time with each other
- `Math.random()` while drawing. It makes the picture flicker
- Copying the look of TOI, Miko or any other channel
