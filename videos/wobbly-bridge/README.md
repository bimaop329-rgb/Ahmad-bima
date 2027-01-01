# They Built a Footbridge That Couldn't Handle Feet (Short, 50 s) - script approved 1 Jan 2027, first 15 s made
`voice.py audio/vo.wav` makes the voice and prints the start time of every line; `script.json` is the text.

## Look and movement (measured on the owner's reference, a paper-armour Short)
- One camera that flies through one place; whip pans with blur join the places, hardly any cuts. Something new every 1 to 2 s.
- Flat people with round white heads and thick outlines in a richly painted 3D place: strong blue sky, big clouds, crisp long shadows, dark corners, leaves drifting past.
- Hold a pose, then one fast change on the word. Faces change completely: smug, wide eyes, eyes pressed shut.
- New objects drop in from above and land with dust; big machines fly together from parts. Hits break the floor, throw stones and dust.
- Huge crowd in rows behind. One close-up inside the material for the explanation. Captions 1 or 2 words, white with black outline, at about 70% of the height.
- Our own people, place and story; only the way of moving and lighting is taken over.

## Facts
- 10 June 2000: opened, swayed, closed later that day. 11 June: fewer people allowed, the shaking came back. Closed on 12 June. Reopened February 2002.
- Crowds walked on it in tests in 2000 (100, later up to 275 people). 37 viscous dampers against the sideways sway. About 2,000 people tested it in January 2002.
- Cause: people placing their feet to keep their balance, no marching in step needed (University of Bristol, 2008 and 2021). The first explanation was people falling into step.
- Invented: the one engineer (he stands for the whole team), his soup, what he thinks. Say so in the description.

## Files
- `film/core.js`: renderer with drawn ink lines (found in the depth picture), paint, flat people (`Fig`), crowd, captions. `film/world.js`: the bridge that really bends (`setBridge`, `F(x, y, z)` = a point on the swinging deck), Thames, London, sky. `film/scene.js`: how the bridge swings, acting, camera; list `SHOTS` at the end.
- Render: `cd film && NODE_PATH=../../../animation-skills/kit/node_modules node ../../../studio/engine/render.js . clip out.mp4 0 15.1` (about 0.45 s a frame). `film/words.json` is a copy of the word times from `words.py`.
- Sound: `sound.py [seconds]` from this folder; final chain as in `videos/elevator-rope/README.md`.

## The full Short, new look (53 s)
- Picture: `film2/` with the shared people and paint in `studio/engine/short`. `scene.js` holds all 20 shots; word times in `film2/words.json` (copy of `audio/vo.words.json`).
- Voice: the channel's current narrator (`voice.py`). "Left. Right. Left. Right." is slow on purpose, with a pause after each word: the owner asked for it.
- Sound: `sound.py 53.0` writes `audio/mix.wav`. Nothing but the voice sounds between 48.3 and 50.4. (`film/sound.py` belongs to the old look.)
- Render in parts: `node ../../studio/engine/render.js film2 clip out.mp4 <start> <end>`; cut on whole frames (n / 30).
- True: opened June 2000, closed after two days, the nickname, the sideways push of walking people, dampers, a test with 2,000 people. Made up: the one engineer (he stands for a team), his soup, the penguin, the banner.

## New narrator (2027-01-01)
The owner chose the voice "energetic" (see `channel/voices/README.md`). `join_voice.py` builds `audio/vo.wav` from the takes, `warp.py` makes `film2/warp.json`, which moves the pictures and all sounds to the new recording without touching the scene. `audio/vo-old-voice.words.json` holds the old word times the pictures were made for. No arrows and no extra items: the owner's wish.

## Laughs
The owner heard the computer-made laugh as "playing from a radio". Use real recordings for human sounds. `audio/laughs/` holds three, all CC0 (public domain) from Freesound through the FSD50K set: `group` (403058, wrc4all), `man` (119459, Eneasz), `woman` (235103, Reitanna). They sit about 12 dB under the voice.

## Clear voice
The owner heard the voice as "like a radio". The voice tool stops at 12 kHz, the old speed-up smeared it and it was squeezed too hard. `join_voice.py` now builds the missing air, speeds up with `rubberband-r3` and squeezes lightly. Do not cut the finished sound at 15 kHz. Final video: `bridge-full-clear-voice.mp4`.
