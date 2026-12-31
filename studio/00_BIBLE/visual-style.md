# Visual identity and animation style
**For "What if" videos (D-012 to D-015) this first part is the rule. The rest describes the earlier soft look, kept for reference.**

**Newest (D-029, proposed): places are rendered in Blender and people drawn inside them. Read `00_BIBLE/visual-spec.md` first; it wins for places, light and shadow.**

## The clean look (D-022), used for stick-men films. It wins over anything below
- Switch: `LOOK.clean = 1` (`engine/stage3.js`). No grain, no dark corners, no blur, no ink on rooms. Everything sharp.
- People (`engine/people/toonbody.js`, `look.toon` in `people.json`): pure white head, a quarter of the height or more, one soft lavender shadow at the far edge, indigo line around every single part (arm, cuff, finger), fat round limbs, three fingers and a thumb. Their light is turned toward the camera, so no shadow of the room falls on a face.
- Rooms: smooth light, soft dark corners where things meet, rounded edges (`box` in `places.js`), warm lamps, rich but not neon colours, small things that tell who lives there.
- Movement (D-027): follow `00_BIBLE/study-movement.md`. Hold a clear pose, snap the whole body to the next one on the word (`engine/acting.js`), and keep the camera still. The older rule that the camera never stands still is dropped.
- Before sending anything, put our frames next to frames of the reference videos.

## The What-if look (engine: `engine/stage3.js`, `engine/people/`, `engine/ink.js`)
- **People** are 3D bodies with two flat tones, one hard violet shadow, a thin pale edge light and a thin ink line. Faces are drawn in ink on the head (`engine/people/face.js`), never left as realistic 3D.
- **The hero** is flat, with a thicker line, a round pale head and simple oval eyes. He always reads first. Red is his colour: no other person or big object wears it.
- **Sets** are drawn with wood grain, seams, rivets and clutter, warm lamps against blue night.
- **Backgrounds** are sharp in wide shots and blurred in close-ups (blur 3 to 5).
- **Cuts**: a new picture about every 2 seconds. Mix wide, over-the-table, close, insert (ticket, lamp, hand).
- **Acting**: everyone blinks, breathes and looks somewhere on purpose. Brows and eyes before arms.

### Movement (D-016), measured on the owner's 3 min 40 s recording
| | Reference | Our first test | Rule |
|---|---|---|---|
| Average time between cuts | 1.6 s (140 cuts) | 1.8 s, longest over 3.8 s | 1.0 to 2.7 s, never two long ones in a row |
| Frames where nothing moves | 3% | 3% | always a moving camera, body or light |
| What moves | whole bodies: running, dragging, pointing, arms thrown up | faces and camera | at least one full-body action in every scene |

- The camera runs with people, from the front, above and low behind. It jolts on every impact.
- Gestures snap: small wind-up, fast move, overshoot, settle. Use `act()` in `engine/moves.js`; `run3`, `walk3`, `heroRun` for legs.
- Every crash gets white impact lines, round inked smoke and flying bits (`fx`).
- Hero's eyes change shape: ovals, half lids, ringed white eyes for shock (`ring: 1`).
- Light tells the story: lamps die along the train with `darkZ`.

### Thumbnails (D-017)
- Hero fills almost half the picture, face readable at phone size. One glossy highlight, one warm and one cold edge.
- One question in one look. Sign of three words at most. Nothing important bottom right (YouTube puts the length there).
- Use our own idea and layout every time, never a remake of one of theirs.

- Learn the craft of the reference; never copy its people, names, ship, script or hero (D-008).

Status: colour mood and character style **APPROVED** (D-004, D-007, D-011). The exact recipe below is **PROPOSED** (P-004).

## The idea
Simple, pale, thick-lined people in a soft, dark, blurred world. The eye always goes to the face, then to the one warm light.

## What was studied
The owner's recording (a boy whose father is an astronaut), and still images from Mikoif and DoppelYou. Taken from them: simple round heads, thick outlines, slim limbs, blurred backgrounds, muted colour. Not taken: any character, costume, hair sign, script or title.

## People
- Flat colour with one hard violet shadow on the side away from the light. Never a soft gradient on skin or cloth.
- Thin light line outside the outline on the lit side; long cast shadow on the ground.
- Outline always `#171327`, same thickness for everyone in a shot.
- Supporting people are more human than Tobi: skin tones, hair, ears, beards, different builds. Few details, all on purpose.
- People of other worlds: same head and eyes, so we feel with them. Change skin tone, head shape and clothes.

## Colour (sheet: `02_ENVIRONMENTS/colour-and-light.jpg`)
| Mood | Sky, top to bottom | Use |
|---|---|---|
| Night | `#161a2c` `#2b2f48` `#57506a` `#a5817c` | waiting, secrets |
| Dusk | `#3c4058` `#6e6378` `#b48c80` `#dfb48d` | goodbye, hope |
| Grey | `#6b757f` `#98a0a4` `#bcbfba` | loss, failure |
| Other planet | `#3a4a58` `#6d7d82` `#b3a996` `#dcc3a2` | wonder, doubt |

- One strong colour per person at most. Tobi's is the gold star.
- Warm yellow `#ffd08a` belongs to light only: windows, lamps, the door.
- Plan the colour of the whole video: start cold, warm up toward the ending, or the reverse for a sad one.

## Light and background
- Distance is always soft: blur 1.5 in wide shots, 2.4 in medium, 3.5 in close-ups.
- Dark corners, slow dust, very light grain, on every shot. `film.js` does this by itself.

## Camera
| Use | Lens (fov) | Move |
|---|---|---|
| Where are we | 30 to 40 | slow drift, 1 to 2 units in 4 s |
| Talking, thinking | 26 to 28 | slow push in |
| Shock or big feeling | 20 to 24 | hold still, let the face act |
| Showing size | 32 to 40, low | pull back |

- Something always moves: camera, face or light.
- Change the picture every 2 to 6 seconds. Hold longer only for a strong feeling, on purpose.
- Two shots in a row never use the same size and angle.
- When people move left to right, keep it that way until a cut shows the change.

## Text on screen
Poppins Bold, off-white, small, only for a time or place the story needs.

## Known limits today
- The look and movement now come from `engine/stage3.js`, `engine/people/` and `engine/mocap/`. The older tables above were written for the softer `film.js` look.
- Hands touch and push, but fingers do not close around another person yet.
- Two people fighting are two separate recordings placed together. Keep holds short and cut on contact.
- In a full side view the hero's face is hard to read: turn him a little to the camera with `gaze`.

## Measured from the owner's reference (2026-12-31, 262 s of "Pure STRENGTH") and now the rule
- 149 cuts, one every 1.8 s on average, half of them under 1.3 s. Almost no still frame.
- Every body moves like a real one: weight, wind-up, follow-through, planted feet. Use `engine/mocap/` for everybody, never a hopping puppet.
- Action, word and sound share one time. Put it in `cues.json`; the picture and `sound.py` both read it, and footsteps come from the recording (`bake marks`).
- Head turns first, shoulders 0.1 s later. People in the background react.
- Slow motion at the top of a jump (`warp`), a two-frame impact drawing on the biggest hits, directional blur from the camera's own speed (`shutter`, `smear`).
- Places are big, bright and busy: long shadows, a crowd, signs, one clear path for the hero.

## Contact, faces, camera, smoke, audience (from the sumo test)
- **Contact:** `person.spot` and `person.touch` find a place on the skin, `lTouch`/`rTouch` lay a flat hand on it, `person.dent` lets a soft body give way.
- **Faces:** change at least once in every close-up. Hero: `squeeze`, `grit`, `puff`, `smirk`, single brows.
- **Whip pan:** `whip()` joins two shots on the same movement. Do not use it on every cut.
- **Smoke:** `engine/smoke.js`, drawn puffs with a light and a dark side. Keep it behind or below faces.
- **Audience:** `engine/fans.js`, 24 people in 12 poses. They watch, tense up, gasp and go wild on cue.
- **Quiet before the big hit:** take the sound and the colour away for about a second first.
- **Less is more** (the owner on sumo version 1: "the sounds and effects are too much"): impact drawings only on the one or two biggest hits of a scene, no speed lines, small smoke, light shaking.
- **Sound:** read `study-sound.md` (D-023). Clear lively voice on top, music under every scene 8 to 10 dB lower, one full sound for each moment that matters, -14 LUFS, and real silence only for the biggest moment.
