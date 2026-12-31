# Production notes for this repository

The owner wrote `SKILL.md`. This file maps it to what exists here. Newer messages from the owner win over both.

## Owner decisions so far
- Colours soft, dark and calm, pale faces, warm light, blurred backgrounds. Never loud.
- Not childish (rejected: a giant number 7 chasing the boy). Not like the Rick and Morty story.
- He is on his own planet first, then a portal opens to another planet with people.
- Stories may be funny, dark or absurd (rulebook section 3); the look and the respect for the audience stay the same.

## Tools
- Look (chosen 31 Dec 2026): flat 2D characters like the YouTube references (`videos/portal-test/rig2d.js`) on soft, blurred 3D sets (`scene.js`: sets, light, blur, film finish). `scene3d_v1.js` with 3D people was replaced.
- Render: `node render.js clip out.mp4 start end`, four time ranges in parallel, about 0.65 s a frame each. `node render.js stills -1` draws Tobi's character sheet.
- Voice: Kokoro, narrator `am_fenrir` (`voice.py`). Never clone a real person's voice.
- Sound: `audio.py`, everything generated in code. Final sound rules are in the root `CLAUDE.md`.
- Blender (`bpy`) only for sets that three.js cannot do well.
- These tools really render video here, so finished clips can be delivered. Still say plainly what is a draft.

## Where things live
- `universe/continuity.md`: permanent facts, and which videos are alternate realities
- `universe/characters/<name>/`: identity file and sheet, one version ID per age
- `videos/<name>/`: direction, script, storyboard and source of each video

## Approval points
Stop for the owner after: story direction, full script, storyboard with first stills. Decide small things alone.
