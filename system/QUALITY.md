# How good is good enough
Every video goes through this before the owner sees it. First the machine, then eyes. `quality-control` fills the sheet; whoever made the picture does not judge it alone.

## 1. The machine
Short: `system/check_short.py`. Long: `studio/engine/qc.py`. It finds wrong size, loudness, black or frozen pictures, a radio voice and missing words. **It does not see if something is ugly, so passing it is only the entrance ticket.**

## 2. Look properly
- Two pictures a second for the first 15 s, one a second after that. Twelve in a row around every big action.
- Each picture large, never only on a sheet with forty small ones. On 1 Jan 2027, 248 pictures were looked at on sheets and passed; the owner then found a bowl that floats, a hand behind a table and a hero inside the floor.
- Put ours beside the reference at the same size. Name what is better there.
- You cannot hear. Say so. Measure the sound and let the word reader listen; ask the owner to listen once with headphones.

## 3. The picture, eight questions
1. Does the hand really hold the thing? Does the punch touch? Do two hands that meet move together?
2. Is anybody inside a chair, a table, a wall, the floor or another person? Has everybody legs? Any arm that looks broken?
3. Can a stranger say what each object is?
4. Is the hero the first thing you see? Is his face clear, not black under a hood?
5. Is the feeling right? Hurt, proud, tired: not "surprised" for everything.
6. Near, action, far: three layers? Shadows on the same side? Feet on the ground?
7. Does it make sense in real life?
8. Did the owner already correct this once? (wish list, `LESSONS.md`)

## 4. Score
0 = a fault the owner would name, 1 = okay, 2 = as good as the reference beside it. **Show it when no line is 0 and the sum is 18 or more of 24.** Below that: fix the three weakest first.
| Part | 2 looks like |
|---|---|
| Hook | the first second makes you ask a question |
| Story | every line is the next thing that happens; the answer is hidden long enough |
| Body movement | dip, fast move, settle; weight; feet planted |
| Faces | clear feeling, changes on the word, mouths move when they talk |
| Contact | things are held, hits touch |
| Camera and framing | hero clear, one reason for each move, no two same shots in a row |
| Light and shadow | one main light, warm and cold, nobody glued on |
| Places and materials | grain, cracks, leaves, things that tell who lives there; no empty walls (under 30 % empty surface) |
| Effects | only where needed, real weight, never over a face |
| Pace and cuts | quick where exciting, time to understand, no dead air |
| Sound | voice clear on a phone, real sounds, quiet before the big moment |
| Newness | better than the last video in one thing you can name |

## 5. The review sheet
`system/templates/review.md`. Each fault: time or shot, what is wrong, which step fixes it. Then fix, render that part again, look again.

## 6. Getting better after each video
1. Three weakest things and three best things into `LESSONS.md`, with the time in the video.
2. One of the weak ones becomes the goal of the next video, written in its `handover.md`.
3. A fault that came twice becomes a rule in `RULES.md` or, better, a check in code.
4. Anything built that could be used again moves to the shared library (`studio/engine/`, `studio/sets3d/`, `short/`) and gets a line in `KNOWLEDGE.md`.
5. Two days after posting, the owner's numbers go into the log. People leave between second 5 and 15: the story stopped. They leave after the answer: it came too early. After 10 Shorts compare the best three with the worst three.

## What the references measure (do not measure again)
| | TOI | Miko | Roof Short |
|---|---|---|---|
| Middle shot length | 1.3 to 1.5 s | 1.3 to 1.6 s | one flying camera |
| Shots nearly still | about 57 % | 12 to 20 % | none |
| Loudness | about -14 LUFS | about -14 LUFS | not written down |
| Words a minute | about 200 | about 200 | 204 |
