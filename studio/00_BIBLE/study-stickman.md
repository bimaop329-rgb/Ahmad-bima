# Study: two stick-man videos the owner sent (31 Dec 2026)
The owner: "some videos will have animated humans and some will have just animated stick man like in this one".
Watched: the first 4.5 minutes of each. We learn the craft. We never copy their characters, stories, art or famous characters from other shows.

| | A: a year of training with a teacher | B: a watch that sets your speed each morning (French) |
|---|---|---|
| A new picture | every 1.9 s on average | every 1.5 s on average, never longer than 3.6 s |
| Words a minute | about 165 | roughly the same (French, measured with an English tool) |
| Colour | dusky, soft, a little dark | bright, clean, sunny |
| Mood | big adventure, dry jokes | warm family story, small jokes |

## What both do
1. **Everyone is a stick man.** Same round white head, but hair, beard, glasses, hat and one strong clothes colour make each person clear at once.
2. **Flat people on deep 3D places.** Thick dark outline on people, thinner or no lines on the place. The eye always finds the person first.
3. **Faces do the acting.** Half-closed eyes, one raised eyebrow, a side look, and only rarely big round eyes. Because it is rare, it works.
4. **Bodies are calm.** One clear pose, one clear move, then stillness. Fast moves are nearly invisible: a blue streak, some paper blown up, then he is already there.
5. **The result is funnier than the action.** We see the empty place, the door handle in his hand, the late sound. Not every step of the run.
6. **One object carries the story.** The bag of 30 beans; the watch. It gets its own big, simple close-up again and again.
7. **A counter on screen.** "Day 1, beans 30" in the corner, or the weekday. We always know how far we are and what is running out.
8. **Drawings that explain.** White glowing lines over the real picture (A) or a clean card with watch, lock and clock (B). Used for one idea, then gone.
9. **A real person to care about.** B is about a little sister who wants to learn to ride a bike, not about speed.

## How the stories are built
- **Start in the middle of the best moment**, then go back and show how it began. A opens on the stone flying at your head, B on the race.
- **The rule is told in seconds** and has a limit: one year, 30 beans, the speed is locked until midnight.
- **The rule bites back.** Every use of the power makes a new problem, and each problem starts the next scene.
- **Things come back.** The stone that nearly kills him on day 1 is easy on day 30. The photo from the speed camera ends up on the fridge.
- **Real facts make it feel true** (speed of sound, reaction time). Check every fact before we use it.

## Where our sumo test is still behind
| Point | Now | Next |
|---|---|---|
| Hero's face | round eyes most of the time | calm half-closed eyes as his normal face, big eyes only for real shocks |
| Joints and hands | soft body, small hands | bigger, clearer hands that hold and use things |
| Clothes | one red shirt | hoodie, pyjamas, work clothes: folds, pocket, strings drawn as lines |
| People against the place | same line weight everywhere | thicker outline on people, calmer and softer background |
| Busy crowd | 24 looks, a lot of detail at once | fewer people, simpler, quieter colours behind the hero |
| Story objects | none | one hero object with its own close-up |
| Places | one hall | 6 to 10 small places per video, used again and again |

## Our two kinds of long video
- **Kind H, humans:** cel-shaded 3D people and the stick-man hero. For big, dangerous, serious stories. Best example: `tests/sumo/`.
- **Kind S, stick men only:** every person is a stick man. For everyday stories with one strange rule, and for funny ones. Best example: `tests/undo/`.
- Same hero, same narrator, same sound rules in both (`study-sound.md`). Choose the kind when the idea is chosen.

## What kind S is built from
- People: `people.json` entries with `toon` (top, trousers, shoe, hood, open, stripe, hem, tee, torn, band, star), `style` (hair: strands, babycurls, old, bob, flat, curl, bun, tail), `glasses`, `hands`. The cartoon body is built in code around the skeleton; a new person needs only `python3 studio/engine/people/toon_cast.py OLD NEW` (4 KB, no mesh).
- Movement: scenes give plain poses, `livePeople()` in `engine/life.js` adds overshoot and follow-through. A hand with the pose `hold` is left alone, so it stays on its object. Hands near the big head are pushed to its side.
- Normal face: `lid .4, brow -.7`. Round white eyes (`ring`) only for real shocks.
- Places and props: `engine/places.js` (kitchen, classroom, street; kettle, mug, glass, button, truck). `keep` holds furniture people stand behind, or they are drawn on top of it in blurred shots.
- `person.grip('R')` gives the palm, so a thing lies in an open hand.
- Time running back: play the same moments in reverse (`REW` in `tests/undo/scene.js`).
- Still missing: child and old-age body shapes, more places, patterned clothes.
