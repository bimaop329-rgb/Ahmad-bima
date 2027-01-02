# What we learned (newest at the bottom; add rows, never delete)
Read the last rows before starting. Columns: where it happened, what was weak and who saw it, what fixed it, what we do from now on.

| Date | Video | Weak | Fix | From now on |
|---|---|---|---|---|
| 31 Dec | style test (long) | too colourful, childish (owner) | new look after the references | A13 |
| 31 Dec | sumo (long) | too many sounds and effects at once (owner) | calmer mix | A42, effects only on the biggest hits |
| 31 Dec | One Undo a Day | "as if it was filmed with a old camera", floating movement (owner) | no grain, pose and hold | A11, A30 |
| 31 Dec | elevator Short | flat, movement and quality not liked (owner) | new people with cloth, painted 3D world, `engine/short/` | S4 |
| 1 Jan | opening (long) | still crowd, cartoon portal, fighters like normal people (owner) | `stadium.js`, black space, costumes | A17, D-051, L5 |
| 1 Jan | fight | thin lines and stars, bent wrist, surprised face, too fast (owner) | white effects, `land()`, pain, holds | L7, A31, A33 |
| 1 Jan | bridge Short | arrows and extra items (owner) | taken out | A14 |
| 1 Jan | bridge Short | "left, right" too fast (owner) | 0.95 s apart | S5, `beats` in the voice plan |
| 1 Jan | bridge Short | the voice is the problem (owner and a viewer) | new made-up narrator | S6 |
| 1 Jan | bridge Short | the laugh sounds like a radio (owner) | real CC0 recordings | A41 |
| 1 Jan | bridge Short | the voice sounds like a radio (owner) | missing highs built, no smear, light squeeze | A40, `join.py`, highs test in `check_short.py` |
| 1 Jan | bridge thumbnail | too crowded (owner) | one giant face, four words | S7 |
| 1 Jan | banner | built on one video, one niche, weak quality (owner) | ten characters of every kind, painted at double size | A50 |
| 1 Jan | Laughed At pictures | red plates came back after a correction (owner) | one list of all wishes, `wishes.md` | A8, L9 |
| 1 Jan | Laughed At pictures | floating bowl, banana, microphone; people inside chair, table, floor; no legs; face black; pink hero; cartoony elephant (owner) | `grip()` and `palm()` in `studio/tests/film/kit.js`, legs on crowds, a real elephant mesh, water instead of paint | A15, A16, section 2 and 3 of `QUALITY.md` |
| 1 Jan | Laughed At | video render started before the owner had finished looking (owner stopped it) | render stopped | L8, GATE "pictures" in `studio.py` |
| 1 Jan | check_short.py | the first limit let the old radio voice pass (own test) | limit set between the good (-18 dB) and the bad voice (-41 dB) | test a check with a known bad video, too |
| 2 Jan | Laughed At pictures | sad and worried people looked calm or angry (owner: "make sure that your face expressions are accurate") | sad eyes, brows and mouths drawn again in `hero.js` | Put the spoken line beside each picture and name the feeling |
| 2 Jan | Laughed At pictures | the fist that wins the fight stopped short of the body; fists hung like paws (own check) | target taken from the posed body, `guard` turns fists like a boxer | Look at each blow at the moment of contact, not at the picture after it |
| 2 Jan | Laughed At pictures | the watch said 312 while 40,000 people laughed (own check) | numbers follow the rule "one person, one kilo" | Numbers stand in `checklist.md` of the film |
| 2 Jan | Laughed At video | one frame took 1.5 to 7 seconds: the film would have taken a day (own check) | background looked up once and kept while the camera stands (`plate.js`), only people in view drawn, light at the mesh points, inside picture 1.25x instead of 1.5x: about 0.3 s a frame with four browsers (`tests/film/tools/work.sh`) | Measure each drawing pass (`gl.finish` + `readPixels`) before a long render |


## Goals for the next videos
- Next Short: a place the camera really flies through from outside to inside, and better hands on things (A15).
- Next long film: see `OPEN.md`, "Laughed At".
| 2 Jan | Laughed At video | faults that no still shows: plain green second cameras, smeared room edges, a body that jumps for one single frame (own check) | `render.js cams` (all cameras without drawing, one minute), `tests/film/tools/glitch.py` (whole film: plain pictures, single odd frames), only the faulty frames drawn again (`render.js frames`) | Run both over every film before sending; look at contact sheets of the moving pieces, not only at stills |
| 2 Jan | bridge Short, 9 hours after posting | 33.6% swiped away at the start; those who stayed watched about 0:38 of 0:57 (owner's numbers) | our reading, not proven: the swing only comes at second 5 | the strange thing is already happening in the first picture, before the first word ends; change only this and compare |
| 2 Jan | Laughed At, the owner's words on the whole film | laughing people shook like dummies, laughs "from a radio" (old recordings with nothing above 6 kHz), punches that click (nothing below 300 Hz), a "cardboard" fight (a still camera in front of a flat picture), a beaten man who just disappears | own laughing movement, teenager and boxing recordings, a hall the camera flies through, a last round that ends with a real defeat | measure a sound beside the reference BEFORE it goes in; a fight is planned with the camera path; every fight ends with the loser's face |
| 2 Jan | Laughed At, own check | the arena's fires stood in the school hall: things shown only as far background were never hidden again | `stage3.js` hides them now | look at pictures of different places made in ONE run, not only one place |
| 2 Jan | skyscraper Short | the look was rebuilt with round 3D people after "improve my animation and quality like their own" (owner stopped it: "you're basically changing the style") | 3D people taken out, drawn people back | style is fixed (S4); show the script and get a yes before making anything |
| 2 Jan | four narrator samples, long videos | the owner: "they are echoing so bad" (ffmpeg `adelay=900` delays only the left side, so left and right were 0.9 s apart) | `adelay=900:all=1`; sent again | run `studio/tests/film/tools/echo.py` on every sound file before sending |
| 2 Jan | fight clip 1:42, long video | the owner: too slow, somebody laughed, fans clapped, cuts to the hero's thinking face stop the fight | `brawl.js`: one beat sheet (`brawl.json`) moves both fighters, the camera and the sounds | thoughts run over fighting, never over a still face; read `studio/00_BIBLE/fight-guide.md` before every fight |
| 2 Jan | narrator, long videos | the owner: "it echoes too much like a radio", although left and right were right. Measured: the speaking program Chatterbox leaves about 10 dB more dirt between the tones than Qwen; on top came stretching, made-up air above 12 kHz and lifted word ends | `tests/film/narrator.py`: clean program, nothing stretched or pressed, real height from LavaSR | do as little as possible to a voice after it is spoken; compare it with its own raw version |
| 2 Jan | fight clip 1:31, long video | the owner liked the action but heard the crowd and the hall during the fight, missed the black-and-white picture, and thought the script was changed, because the clip began after scene 11 and left out scene 15 | silence under the fight, clip complete and in order | a fight has only fists, feet, stone, breath and voices; the crowd is shocked and silent, laughs only when the story makes it laugh, claps only after the win; a preview never skips a scene |
| 2 Jan | applause, all videos | recordings of big halls sound like rain: no single hand can be heard (above 11 kHz nothing, gaps only 12 dB) | `studio/sounds/claps.py` builds a hall out of single real claps | use `claps.group(people, seconds, seed)` for every applause |
| 2 Jan | One Bullet, first 16 s, before sending | the owner: "those other videos that I sent to you, their quality is far better than ours": empty sky, pale even floor, few things in the street, blurred background | painted cloud sky, low sun, long shadows, lit windows, a full street, film colours, sun on the edges of the people | put pictures of the reference and ours side by side at full size BEFORE showing; see `studio/engine/places/README.md`, "The film look" |
| 2 Jan | One Bullet, end of script 2 | the owner: "It doesn't really make sense": two endings (jail, then a saloon joke about water) that needed an explanation | one ending; the owner wrote it himself: the boss locks himself into the jail, gets the glass of water in the face, "Oops." | a story has ONE ending that is understood without sound; if a joke must be explained, take it out |
