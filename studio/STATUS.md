# Where we are (long videos). Read this first in a new chat, keep it current

**Shared system for both chats since 1 Jan 2027: start at `system/README.md`** (rules, pipeline, nine specialists, quality sheet, board). This file stays the newest state of the long videos.

**NEWEST (2 Jan 2027, 07:00 UTC): SECOND ROUND of "Laughed At".** The owner loves the story and wants one more round before posting (wishes 80 to 95). Built and looked at in pictures: real laughing (`engine/laugh.js`), seven builders, whole bodies turn, longer shots, fainting and waking through his eyes (new place `bed_eyes_evening`), the fight with a flying camera (`engine/live.js`, `F_()` in `tests/film/arena.js`), a new last round where Grave is really beaten (1601 to 1613), new punches and laughs (`sounds/punch.py`, `laughs.py`), a dark theme for the ending. **Sent on 2 Jan, 08:00 UTC:** four narrator voices (`channel/voices/long-1` to `long-4`, made after his recording, measured in `00_BIBLE/study-sound.md`; 1 is closest) and the whole new fight (1:42, scenes 13 and 16, `tests/film/tools/fightclip.sh`, still the old narrator). **Next:** the owner says a number and a word about the fight; the voice goes through `speak.py`, lowered about 3 half tones for voice 1 (it reads 136 to 149 Hz, wanted 115); then `voice.py` for all N lines, `timeline.py`, draw everything ONCE, `glitch.py`, `sound.py`, `join.py` (CRF about 23.5, under 400 MB), send; then title, description, thumbnail.

**BEFORE (2 Jan 2027, 03:55 UTC): THE WHOLE FILM "LAUGHED AT" IS DRAWN AND JOINED: 15:41, 1920x1080, 30 pictures a second, own sound.** All pieces were looked at; faults found in the moving film and repaired: second camera of long sentences aimed wrongly (plain green pictures), cameras past the edge of the painted room, a body that sprang back for one frame when a holding person changed pose (`engine/acting.js`, `pin`), his hair missing in the two-laughs shot, lamp on his head, Mom and Max inside the table at night. Waiting for the owner's word on the film. To change one shot: edit `tests/film/sNN.js`, `tools/patch.py name_p0:shot`, `tools/work.sh`, then `join.py` (only the changed shot is drawn again). The drawn pieces live only in the container of the chat; when they are gone the film has to be drawn again (about 2.5 hours).

**BEFORE (2 Jan 2027, 00:45 UTC): the owner asked to cross-check everything and THEN START THE VIDEO. Checked and told to the owner; the video is being made.** Order: changed lines spoken (`voice.py`), `timeline.py`, all scenes drawn as pieces (`tests/film/tools/rs2.sh`, times from `seg.py`; every piece that exists is skipped), opening and fight clips drawn again (`guard` fists), `tests/film/sound.py` (new: long fight, five fighters, ending), join, `engine/qc.py`, send as mp4. About 15:45.

**BEFORE (1 Jan 2027, midnight): new ending with Mom in the arena, calm, with her aura, Spark training behind her on a bench at the side (`tests/film/s20b.js`, D-074, D-075, wishes 71 to 78), sent to the owner as pictures. Still WAITING for the go-ahead for the video.**

**BEFORE (1 Jan 2027, night): all points of the owner's big picture feedback are built (wishes 43 to 70 in `05_SCRIPTS/laughed-at/wishes.md`):** longer fight (`tests/film/s13.js` 1318 to 1328), the five fighters enter with their powers and he blocks Mammoth (`s17.js` 1712 to 1720), realistic elephant, things really held (`grip()`, `palm()`), legs on both crowds, water instead of paint. script.txt and `film.txt` are up to date (929.6 s). Next: new picture book to the owner, then WAIT for the go-ahead.

**NOW (1 Jan 2027, 22:45 UTC): the owner is looking at the pictures of the whole film. Do NOT render the video until the owner gives the go-ahead** ("I'm still looking at the images, bro, till I give you the go ahead to start the video"). Ready for that moment: pictures and movement in `tests/film/s*.js`, times in `timeline.json`, voices (`voice.py`, a few changed lines still to be spoken again, then `timeline.py`), sound of the whole film `tests/film/sound.py`, `clipvoice.py` then `tests/opening/sound.py` and `tests/fight/sound.py`. Places are still being rendered sharp.
Updated 1 Jan 2027.

**Now:** "What If You Got STRONGER Every Time Someone LAUGHED at You?" The ONE script is `05_SCRIPTS/laughed-at/script.txt` (20 scenes, about 12 min). **Before any scene read `05_SCRIPTS/laughed-at/checklist.md`**: every wish of the owner with its scene, the rules of his power, the open questions, the clues, the state of each place.

| Done | State |
|---|---|
| Style of the yard test, Tobi v09 | approved (D-030, D-031) |
| Script with Mom's secret, baby scene only in scene 13 | written, the owner: "keep it like that" |
| Reference pictures | all 31 codes of the old script sent, 57 pictures, new codes in `05_SCRIPTS/laughed-at/pictures.txt` (not in the repository, other people's work: for mood, light and camera only) |
| New characters (D-034 to D-036): Tobi v10 in a black hoodie, Max, Mom, Dad with a mustache; real black barbell in the yard | made and sent, see `tests/cast2/`, `tests/maxpick/`, `tests/yard/` |
| ElevenLabs | key saved in the environment `ahmad-bima`, speech works |

**PAUSED by the owner on 1 Jan 2027 ("i will let you know when to continue"; the usage was nearly gone, so work sparingly).** When the owner says continue: 1. wishes 39 to 42 in `05_SCRIPTS/laughed-at/wishes.md` (watch, camera on the hero, friends at school, better seated people), into script.txt and the pictures; 2. render the places still missing sharply: list and runner in `tests/film/tools/` (finished ones are in `tests/film/plates/` and `tests/yard/plates/`); 3. picture book of scenes 2 to 5 with `tests/film/book.js`, send it, ask, then scene 6.

**NEWEST (D-069, D-070): PICTURES OF THE WHOLE FILM, before anything more is animated.** One finished picture for every shot, scene by scene, in `tests/film/` (picture number = scene * 100 + shot: `node studio/engine/render.js studio/tests/film stills 201,202 <out>`; files `s02.js`, `s03.js`, tools `kit.js`). Scene 1 is the short teaser (18 s, sent, cut from `tests/opening/`: it stops in the arena). Made: scenes 2 and 3. Next: 4 to 20. Places: `sets3d/house.py` (bedroom, kitchen), `bus.py`, `market.py`, `bath.py`, helpers `rooms.py`. Check every picture against `05_SCRIPTS/laughed-at/wishes.md`: all wishes of the owner from the whole chat in one list. The script as a PDF: `05_SCRIPTS/laughed-at/script-pdf.js`. The fight clip (48.8 s, D-068) is sent and waits for the owner's word.

**Before that (D-065 to D-068): the fight.** `tests/fight/`, second version of 48.8 s from scenes 11 and 13 (D-068: slower, Grave shows off, the hall shouts his name, "He's too weak!", everybody laughs; superfan `CHAR_HECKLER_v01`): white effects after the owner's recording, real contact, pain in the faces, one black and white after effect on Grave's first blow. Waits for the owner's word. It replaces the thin lines, star and floating stones of older tests. Still to do after a yes: the last strike of scene 1 (`tests/opening/`, last shot) has the old effects; then the upright Short of scene 1.

**Before that (D-061, D-062):** the owner likes scene 1. Second version: crowd celebrates 3 s before the announcer talks and again when the fires catch, lips follow the words (`lips()`), hoodie of the owner's outfit guide (`CHAR_TOBI_v12`, D-063, shown in `tests/sheet` page 5 and `tests/hoodie`, approved D-064), floor really breaks (Blender, `sets3d/floorbreak.py`), he falls out of the black into the arena seen from above (no glowing ring). Upright version for a Short: render with `TALL=1` (`cropAt` at the end of `tests/opening/scene.js`).

**Newest (D-050 to D-054):** we make the film scene by scene: a scene is rendered, the owner likes it, then the next, at the end all are joined. **Scene 1, the opening (47 s), is `tests/opening/`**, text `05_SCRIPTS/laughed-at/script.txt`: school laughs, floor breaks, black space (no portal), arena with a living crowd, board with six fighters, "I choose Grave", grand entrance, one strike, black. Waits for the owner's word (P-030). Each fighter has an own look (`engine/people/gear.js`). The voices of narrator and host are stand-ins (Liam, Brian), no power counter in it yet (P-026).

**Next after a yes:** scene 2, he trains in the garden and Max laughs at him (place `sets3d/yard.py`, movement from `tests/yard/`). Then scene by scene to the end (D-057). `06_STORYBOARDS/laughed-at/scene-01.md` belongs to the old script.

**Waiting for the owner:** how the power is shown (P-026: six ideas in `06_STORYBOARDS/laughed-at/counter/`; refused so far: weight plates, notebook page, growing arm), the calmer movement (P-028: `tests/moves/` and the newer `tests/moves2/`, rules in `00_BIBLE/study-toi.md`), the narrator, the finished looks (P-025). Dad stays out of the script (D-039).

**Left half done on purpose:** `tests/yard/` has the new black barbell only in the low camera; the wide and high plates still show the old paint tins (`sets3d/yard.py` is ready). `tests/barbell/` and `tests/yard/` still draw the refused weight bar.

**What the pictures say:**
- Kitchen: warm yellow wall, green cupboards, white tiles, window over the sink with hills, big fridge with a week plan, wooden table in front, red-brown floor tiles. Table talk: two people in profile, red checked cloth, low camera.
- School hall: low wide camera, steel roof beams, light strips, big windows with sun patches on a wooden floor, stone wall over a green band, rows of children in front.
- Stadium: dark blue-violet, one pool of light, rows of pale heads that fade out. The ring: bright gold edge that lights everything near it.
- Town: cream houses, coloured shutters, orange roofs, round trees, low sun. Hospital: warm wall lamp, night window.
- New on 1 Jan (`reference_sheet_9.jpeg`), ours to rebuild, not to copy:
  - 9B opera: gold frame around the stage, heavy dark-teal curtain with a gold fringe, purple walls with panels and pillars, painted cloud and moon hanging on strings; audience from behind, low, in a dark hall.
  - 9A docks: night waterfront from above, pier and small boats, snow mountains, violet sky; a huge rusty ship bow from below with a thick anchor chain.
  - 11A roof of lights: steel frame with lamps right above the crowd, chandelier, press wall on stage; afterwards empty green seats and the bent steel arm in a beam of light.
  - 5B circus: round arena in rings with flags (add a tent roof), giant elephant seen from below, very low camera.
- Still no picture, so follow the script: 3A school stairs, 9A dock workers, 9B piano, 12A Max on the steps, 16B lecture hall.
- Do not copy their people, signs or logos: no blue hoodie, no wrist counter, no duck pyjamas.
