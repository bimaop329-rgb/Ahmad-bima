# Oopsbolt: cartoon Shorts and long "What if" films

**Every chat starts with `system/README.md`** (one page: how we work, who does what, where everything is). Then `python3 system/studio.py status`.

| You make | Read next |
|---|---|
| A long video | `studio/STATUS.md` (newest state, what the owner decided, what is next), the film's `wishes.md` and `checklist.md` beside its script, `studio/README.md` |
| A Short | `channel/shorts-guide.md` step by step, `channel/story-director.md` (kind 1: one strange rule), `channel/stickman-scripts.md` (kind 2: they laughed, he was right), `channel/shorts-ideas.md`, `channel/shorts-log.csv`, `system/PIPELINE.md` ("A Short, step by step") |
| Both | `system/RULES.md`, last rows of `system/LESSONS.md`; before showing anything `system/QUALITY.md` |

## The ten rules that must never break
1. Only the owner's own words approve. Gates: idea, script, first 15 s (Short) or pictures of the whole film (long). **No film is rendered before the owner says to start the video.**
2. Do not ask the owner for what stands in these files. Change in a script only what the owner says.
3. A wish the owner said once is written down the same hour: `wishes.md` of the film, or `system/RULES.md` when it counts for everything.
4. Approved and old things are kept: never delete an idea, a voice or a decision. Conflicts go to `system/OPEN.md`, never chosen silently.
5. Look at pictures large before sending. Hands hold, nobody inside furniture, everybody has legs, the hero is clear.
6. The voice is clear and full, people's sounds are real recordings, the rest is quiet.
7. No arrows, nothing unnecessary, not over-animated. Own characters and stories only.
8. Free tools only. Nothing that needs a computer: the owner works on an iPad. Simple, short English.
9. Reuse first (`system/KNOWLEDGE.md`). Do not analyse a reference again that a study already measured.
10. This repository is public: no keys, no private things, no other people's pictures.

## Specialists
Nine in `.claude/agents/`: creative-director, scriptwriter, storyboard-artist, animator-3d, vfx-artist, cinematographer, sound-designer, quality-control, production-manager. Normally the chat itself reads the file and works as that specialist. Start one as a separate helper only for work that stands on its own (quality-control is the best case); every helper costs the owner's usage.

## Container
- Once: `./setup-cloud.sh`. Before rendering: `export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader NODE_PATH=$PWD/animation-skills/kit/node_modules`
- mp4 and wav are not in the repository: send them to the owner. More technique: `system/RULES.md` part T.
- Before every commit: `python3 studio/check.py` and `python3 system/studio.py check`. Both chats push to the same branch: fetch, rebase, push, never by force.

## Long videos: newest technical state
Places are rendered in Blender (`studio/sets3d/`), flat outlined people are drawn live inside them (`studio/engine/plate.js`). Pictures of the film: `studio/tests/film/`. Best film scene with sound: `studio/tests/opening/`. Fights: `studio/tests/fight/`, `engine/impact.js`. Movement: `studio/00_BIBLE/movement-guide.md`, `study-toi.md`, `engine/acting.js` (`{ calm: 1 }`, `lips()`). Hero `CHAR_TOBI_v12`. Real human movement: `studio/engine/mocap/`. Crowds: `engine/stadium.js`, `engine/audience.js`. Costumes: `engine/people/gear.js`. Never build on `videos/portal-test/` or `videos/style-test/`. The longer old version of this file with its history: `system/archive/CLAUDE-before-2027-01-01.md`.
