# Faceless YouTube channel

Videos are made with the skills in `animation-skills/` (third-party, MIT), linked into `.claude/skills/`.

## Cloud sessions
- Run `./setup-cloud.sh` once per new container, not `animation-skills/kit/setup.sh` (its download hosts are blocked).
- Before rendering: `export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader`
- Put each video in `videos/<name>/`. Commit its source; rendered mp4s are gitignored, so send them to the user.
- Never set `ctx.filter = 'blur(..)'` around a whole scene in stick-figure shots: there is no GPU, and it takes 12 s a frame. Use `blurLayer(ctx, px, c => {...})` from `web/lib.js` (our addition to the kit).
- `make.sh` counts scenes by lines containing `SHOTS.push` in `web/shots.js`. Scenes added through a helper need that text in a comment on their line, or they are silently not rendered. Check that `seg/` holds every shot.
- `videos/grandma-hands` is the quality bar for new videos: cartoon cast (`web/toon.js`) on real 3D sets rendered once in Blender (`sets3d/sets.py`, plates in `web/plates/`, no need to re-render unless a set changes).
- Blender for sets: `python3 -m venv <scratch>/bl && <scratch>/bl/bin/pip install bpy==5.2.6` (about 400 MB, keep it out of the repo). CPU only: 0.5 to 5 min a plate, so preview at scale 0.3 first.
- Never show a single bare 3D finger on its own: show neighbouring fingers or a whole hand.
- Final sound: use `alimiter` at 192 kHz plus `lowpass=f=15000` (see `videos/crispy-fries/youtube.md`). A plain limiter leaves crunch sounds peaking above 0 dBFS after AAC, which distorts.
- Long-form story videos live in `studio/`: read `studio/README.md` and `studio/00_BIBLE/decisions.md` first. Build on `studio/engine/`, never on the old tests `videos/portal-test/` and `videos/style-test/` (the second was rejected as too colourful and childish).
- Long-form videos are "What if" videos in the look of `studio/tests/night-train/` (the owner: "this is the exact animation i want"): `studio/engine/stage3.js` + `people/` for cel-shaded 3D humans, a flat stick-man hero, ink lines. `film.js` is the older, softer look. New people: see `studio/engine/people/README.md`.
- Two kinds of long video (the owner, 31 Dec 2026): humans plus the stick-man hero, or stick men only. For the second kind read `studio/00_BIBLE/study-stickman.md` first; best example `studio/tests/undo/`. Look (the owner: everything like the reference channels, never "filmed with a old camera"): `LOOK.clean = 1`, hero `CHAR_TOBI_v08` (three hair strands, black T-shirt; see `00_BIBLE/protagonist.md`), cartoon bodies `people/toonbody.js`, movement `engine/life.js`; rules at the top of `00_BIBLE/visual-style.md`. Sound in both: `studio/00_BIBLE/study-sound.md` (the owner rejected the old, nearly empty sound; stock voices only).
- Movement comes from real recordings in `studio/engine/mocap/` (read its README) for everybody, the hero too; `moves.js` only adds smoke, hits and gestures. Newest and best example: `studio/tests/sumo/` (hands that touch, faces, whip pans, `smoke.js`, audience `fans.js`, one `cues.json` for picture and sound); outdoors: `studio/tests/station/`. A cut every 1 to 2 s, every action on its word. Thumbnails: `studio/tests/thumb/`. The owner works on an iPad.
- For any long-form story work use the skill `original-animated-universe-studio` (the owner's rulebook). Only the owner's own words make something APPROVED. Run `python3 studio/check.py` before committing changes in `studio/`.
- Newest movement rule (the owner, 31 Dec 2026: "drastically improve movement"): read `studio/00_BIBLE/study-movement.md`. Hold a pose, snap the whole body to the next on the word (`engine/acting.js`), camera still. Best example: `studio/tests/barbell/` (crowd: `engine/audience.js`). This wins over the older movement lines above for stick-men videos.
