# Production pipeline: from idea to YouTube

## Part 1. Software (checked on 31 Dec 2026)
| Job | Tool | Notes |
|---|---|---|
| People | `engine/rig2d.js`, `cast.js`, `poses.js` | our own 2D rig, drawn at any angle |
| Sets, camera, light, blur, grain | three.js 0.169 through `engine/film.js`, `sets.js` | MIT licence |
| Turning code into frames | Chromium with Playwright, `engine/render.js` | 1920x1080, 30 frames a second, 4 at once |
| Voice | Kokoro, `engine/voice.py`, `voices.json`, `engine/voice_chain.py` | stock voices only, see `study-sound.md` |
| Music and effects | `engine/soundkit.py` | made in code, so no music licence is needed |
| Final sound and export | ffmpeg 6.1, `engine/master.py` | about -14 LUFS, H.264 and AAC |
| Checks | `engine/qc.py`, with Parakeet speech recognition | |
| Bigger 3D sets, if ever needed | Blender through Python | slow here: 0.5 to 5 minutes a picture |
| Version control | git, on GitHub | videos are not stored there, only their source |

**Machine:** a cloud computer with 4 processor cores, 15 GB memory and no graphics card. It is temporary, so anything not pushed to GitHub is lost.
**Speed (measured on the starter test):** 0.10 s a frame with 4 at once. An 8-minute video has 14,400 frames, so about 25 minutes. Busy scenes are slower.
**Not available:** image generators, After Effects, hand-drawn animation, singing or acted voices.

## Part 2. The steps
"Owner" means we stop and wait for a yes.

| Stage | What is made | Command or file | Owner? |
|---|---|---|---|
| A. Concept | six answers, score, variety check | `brief.md` | |
| B. Story | beats, question chain, twist, ending | `brief.md` | **yes** |
| C. Script | full narration and dialogue | `script.md` | **yes** |
| D. Voice | lines, voice, real timings | `audio/lines.json`, `make.sh ... voice` | |
| E. Missing assets | new people, places, props, each with an ID | `assets.csv`, sheets | **yes** for main characters |
| F. Storyboard | one row per shot, timed to the voice, and one still each | `storyboard.csv`, `make.sh ... stills` | **yes** |
| G. Animation | one entry in `SHOTS` per row | `scene.js`, `make.sh ... render` | |
| H. Sound and edit | music, effects, master | `audio/mix.py`, `make.sh ... sound` | |
| I. Quality check | automatic checks, then watch it all | `make.sh ... qc`, `qc.md` | |
| J. Publish pack | title, thumbnail, description, chapters | `publish.md` | **yes** |
| K. Upload | the owner uploads it | YouTube Studio | owner does it |
| L. Learn | click rate, watch time, where people leave | `publish.md`, results part | |

Rules: do not animate before the script is approved. Do not guess shot times: use `audio/timings.json`. Render a few stills before any full render.

## Part 3. Making a shot
```js
shot(t, { set: HOME_FIELD, mood: 'dusk', cam: { fov: 28, at: [0, 1.8, 6], look: [0, 1.6, 0] }, blur: 2.4,
          cast: [{ who: CAST.CHAR_TOBI_12_v03, at: [0, 0, 0], ry: .4, ...FACE.sad, ...HANDS.together }] })
```
All options are explained above `shot()` in `engine/film.js`. Use `...talk(line, t)` for lip movement when a person on screen speaks. The storyteller's voice never moves his lips.

## Part 4. Before upload
- The video, pictures, music and voice are ours or freely licensed.
- The voice is computer-made. Check YouTube's current rule on labelling altered or synthetic content at upload time.
- Check YouTube's current rules on mass-produced content against the variety check. Rules change, so read them again, do not trust this file.
