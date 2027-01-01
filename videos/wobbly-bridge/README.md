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
