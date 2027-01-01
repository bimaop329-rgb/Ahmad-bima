# From idea to finished video
Twelve steps, the same for both formats. A step is done when its result lies in the video's folder and `handover.md` has its lines. **GATE** = stop and wait for the owner. Everything that does not depend on the answer goes on meanwhile.

| # | Step | Who | Result | Short | Long |
|---|---|---|---|---|---|
| 1 | idea | creative-director | the fight or "what if", the hero's wish, the cost, why people click | 5 ideas, one named. **GATE** | `brief.md` with score. **GATE** |
| 2 | script | scriptwriter | final words, facts with sources, then the real voice and its word times | `script.json`, the six-rule check. **GATE** | `script.md` or `script.txt`, `wishes.md`, `checklist.md`. **GATE** |
| 3 | storyboard | storyboard-artist, cinematographer | one row a shot, timed to the real voice | `shots.csv` | `storyboard.csv` |
| 4 | breakdown | storyboard-artist, production-manager | list of people, places, props, effects and sounds: HAVE or MAKE | part of `shots.csv` | `assets.csv` rows as PLANNED |
| 5 | assets | animator-3d | people and props, each looked at from all sides | new ones in `engine/short/cast*.js` | model sheet. Main characters: the owner's yes |
| 6 | places | animator-3d, cinematographer | places with light | three depth layers, one `LIGHT` preset | Blender plates (`sets3d/`). Then a finished picture of every shot. **GATE "pictures"** |
| 7 | animation | animator-3d, cinematographer | people act, camera moves | first 15 s. **GATE** | one scene after another |
| 8 | effects | vfx-artist | only what the story needs | dust, splash, parts | white hits, breaking floor |
| 9 | sound | sound-designer | voice, room, real sounds, mix | `sound.py` | `sound.py` a film |
| 10 | render | production-manager | silent picture and sound joined | in parts of 15 to 20 s | in the background, in pieces |
| 11 | qc | quality-control | automatic check and review sheet, faults with exact times | `check_short.py` | `studio/engine/qc.py` |
| 12 | final | production-manager | video, title, description, thumbnail, log | **the owner posts** | **the owner posts** |

Faults found in step 11 go back to the step that made them, not to the end of the line. After step 12: `LESSONS.md` gets its rows, reusable parts move to the shared library, `KNOWLEDGE.md` gets a line.

## Commands
```
python3 system/studio.py status                              where everything stands, and what waits for the owner
python3 system/studio.py new short first-zipper "The First Zipper Kept Opening by Itself"
python3 system/studio.py new long VID_002 shadow "What If Your Shadow Lived 10 Seconds Ahead?"
python3 system/studio.py approve first-zipper idea "I want number 1"       only with the owner's own words
python3 system/studio.py move first-zipper script "write the lines"        refuses to pass a gate without a yes
python3 system/studio.py dashboard out.html                  one page for the iPad
python3 system/studio.py check                               is the system in order?
```

## A Short, step by step
1. `studio.py new short ...` makes the folder from `system/templates/short/` with a scene that already runs.
2. Voice: `channel/voices/say.py parts.json` (takes), then `join.py voice-plan.json audio/vo.wav` (pace, pauses, clear sound), then `words.py audio/vo.wav script.json` and copy the word times to `film/words.json`.
3. Picture: change place, people and `SHOTS` in `film/scene.js`; camera, light, pose timing and captions come from `studio/engine/short/stage.js`. Look: `node studio/engine/render.js videos/<name>/film stills 1,2.5 <scratch>`.
4. Render: `node studio/engine/render.js videos/<name>/film clip out.mp4 0 15`, in parts, joined at the end.
5. Sound: `sound.py` with `studio/engine/soundkit.py` and real recordings from `studio/sounds/real/` and `videos/wobbly-bridge/audio/laughs/`.
6. Check: `animation-skills/kit/.venv/bin/python system/check_short.py final.mp4 film/words.json sheet.jpg`, then the review sheet by eye.
7. Later recording of the same words? Do not touch the scene: `videos/wobbly-bridge/warp.py` moves the pictures to the new voice.

## A long video
`studio/00_BIBLE/production-pipeline.md` has the commands, `studio/STATUS.md` the newest way of working. Steps and gates are the ones above.

## Work that can run side by side
Fact check beside the picture plan. Places rendering beside the sound. Quality control of finished scenes beside the next scene. Never two heavy renders at once: 4 cores.
