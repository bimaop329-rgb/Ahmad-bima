# Knowledge base
What exists and where. Look here before you build or study anything. Statuses: **APPROVED** by the owner, **DEVELOPING**, **IDEA** (not chosen), **REPLACED**.

## The channel
Oopsbolt. Line: "Everything has a strange story". Logo, banner, About text: `channel/brand/` (the owner loves them, 1 Jan 2027). Shorts: true strange stories told as cartoons. Long videos: "What if" stories with one hero.

## Ideas for Shorts
| Idea | Object, failures, hidden answer, kitchen picture | Status |
|---|---|---|
| The First Zipper Kept Opening by Itself | zipper; little hooks jam; the one called "security" pops open and comes off before washing; teeth with tiny cups; a stack of spoons | DEVELOPING: 11 s made, `videos/zipper/`. Check facts (Sundback, Judson) before the script |
| Heat Melted Everything He Made. Then Heat Saved It | lump of rubber; goods melt in summer; mailbags melt too and he goes to prison for debts; rubber with sulfur on a hot stove; raw egg gets firm | IDEA |
| This Train Was So Fast, Tunnels Went BOOM | nose of a Japanese bullet train; the arm on the roof screams; tunnels still boom; a kingfisher's beak; cork into a bottle | IDEA |
| They Invented the Can and Forgot the Opener | tin can; hammer and chisel, bayonets; an opener so dangerous that the shop opens it; a small wheel that rolls round the edge; pizza cutter | IDEA |
| They Built a Footbridge That Couldn't Handle Feet | bridge; soup | POSTED 1 Jan, 1,360 views after 9 hours |
| This Skyscraper Kept Dropping Its Windows | one window of the John Hancock Tower, Boston, 1970s; windows fall, plywood goes in, then more trouble; the edge of the double glass was joined too stiffly | IDEA, offered 2 Jan. Check every fact before the script |
| Scene 1 of "Laughed At" as an upright Short | the owner's wish (D-062) | waits for the film; `TALL=1` |
| Six true stories: lost suitcase, the 7-day week, airplane food, London's smell, lifts, the object nobody invented | `channel/long-form-plan.md` (on hold as long videos, so their stories are free) | IDEA, ask the owner |

## Ideas for long videos
All in `studio/04_STORY_IDEAS/ideas.md` (IDEA_001 to IDEA_016). DEVELOPING: IDEA_012 "Laughed At". Short tests made: IDEA_010 sumo, IDEA_011 One Undo a Day, IDEA_007 night train. The others are IDEA. What gets clicked at the reference channel (`study-toi.md`): a family secret that makes you strong, secretly the strongest, choosing a power with a number, understanding what others cannot, a city where something normal is forbidden.

## Scripts
| Script | Where | Status |
|---|---|---|
| Laughed At (20 scenes, about 15.5 min) | `studio/05_SCRIPTS/laughed-at/script.txt` with `wishes.md` | APPROVED, later wishes built in, pictures wait for the owner |
| Night train, sumo, One Undo a Day | `studio/04_STORY_IDEAS/IDEA_*.md` | tests |
| Bridge, elevator rope, fries, wrinkly fingers, washing clothes | `videos/<name>/script.json` | made |
| Why He Cut the Rope, 15 parts | `videos/cut-the-rope/script.md` | REPLACED by `videos/elevator-rope/` |

## People
| Who | Where | Use |
|---|---|---|
| Hero Tobi `CHAR_TOBI_v12` | `studio/engine/people/`, sheets in `01_CHARACTERS/CHAR_TOBI/` | long, APPROVED |
| Max, Mom, Dad, the six fighters, host, friends, crowds | `people.json`, `gear.js` (costumes), register `studio/assets.csv` | long |
| King, chef, pirate, caveman, scientist, viking, pharaoh, astronaut, grandma, girl | `studio/engine/short/cast2.js` | Shorts and brand, loved by the owner |
| Engineer, 12 Londoners, Otis, axe man, Victorians, penguin, hen | `studio/engine/short/cast.js` | Shorts |
| How to draw a new one | `studio/engine/short/hero.js`: coat, sleeve, leg, boot, hat, beard, cloth painters `wool denim linen knit plaid stripe leather brocade` | Shorts |

## Places
Long, in Blender (`studio/sets3d/`, read its README): house (bedroom, kitchen), yard, school hall, stairs, street, bus, market, bath, bakery, doctor, fair, circus tent, nursery, hospital ward, arena; breaking floors `floorbreak.py`, `stonebreak.py`; tools `kit.py`, `rooms.py`, light `finish.py`, `calm.py`. Older live sets: `studio/02_ENVIRONMENTS/library.md`.
Shorts: painters in `short/core.js` (`blocks` stone, `boards` wood, `age` cracks, `clouds`, `crown` trees), ready sky, ground and five lights in `short/stage.js` (`day golden grey night lamp`), the bridge and London in `videos/wobbly-bridge/film2/world.js`, lift shaft in `videos/elevator-rope/film/`.

## Voices and sound
Narrator `6-new-energetic`: `channel/voices/` (`say.py` reads any text, `join.py` joins and clears; the sound of the bridge Short comes out the same, sample for sample). All old voices stay saved there.
Real sounds, CC0, with sources: `studio/sounds/real/` (90 files: crowds, cheers, gasps, laughs, doors, steps, water, animals, hits) and `videos/wobbly-bridge/audio/laughs/`. Made sounds and light music: `studio/engine/soundkit.py`. Whole mix of a film: `studio/tests/film/sound.py`.

## Movement, effects, camera
| Need | Use |
|---|---|
| pose and change, lips, eyes | long `studio/engine/acting.js` (`actor`, `lips`, `mouth`), Shorts `pose()` in `stage.js` |
| real human movement | `studio/engine/mocap/` |
| living crowds | `stadium.js`, `audience.js`, `fans.js`; Shorts `crowd()` in `core.js` |
| hits, spikes, dust, stones | `impact.js`, `smoke.js`; Shorts `dustIn()` |
| people inside Blender places | `plate.js` |
| camera of a Short | `shot()` and `film()` in `stage.js`: swing in, creep, swing out, blur |
| the power watch | `watch.js` |
| things held in a fist or on an open hand (long) | `grip()`, `palm()` in `studio/tests/film/kit.js` |
| a realistic elephant | `studio/sets3d/elephant.py`, `studio/tests/film/beasts.js` |

## References (method only, never their people, drawings, jokes or scripts)
| Reference | Teaches | Our study |
|---|---|---|
| TOI, speed video and others | pose, hold, one change a shot; camera still; titles and thumbnails | `study-toi.md` |
| Miko / Mikoif: impostor, curse, strength | human movement, crowds, rich places, humans with a stick-man hero | `study-movement.md`, `visual-style.md` |
| Two stick-man videos (Goku, choose your speed) | stories with a rule, a counter and a limit | `study-stickman.md` |
| The owner's fight recording | white effects, real contact, breaking floor | `study-movement.md`, rules 8 to 16 |
| Eight pictures with the "visual quality upgrade" | light, surfaces, depth, measured | `visual-spec.md` |
| HazesClips, airport roof Short | story with a rival, growing danger, one flying camera | below |
| Paper-armour Short | flat people in a painted 3D place, whip pans, parts that fly together | `videos/wobbly-bridge/README.md` |
| Fly Clips, nine Shorts | the six story rules | `channel/shorts-guide.md` |

**What the roof Short does** (studied 31 Dec 2026): a strange first line; a proud rival while everybody laughs at the hero; you see the danger grow step by step; one simple picture for the science; the camera flies from a face to the whole city; the first insult comes back as the last line. Mechanical stories with a person got millions of views, plain "how it works" videos 1,000 to 2,000. Voice measured: 204 words a minute, 194 Hz.

## Best examples of our own work
Shorts: `videos/wobbly-bridge/` (everything), brand pictures `channel/brand/banner/`. Long: `studio/tests/film/` (pictures), `studio/tests/opening/` (film scene with sound), `studio/tests/fight/` (fight). **Do not build on** `videos/portal-test/`, `videos/style-test/`, `videos/wobbly-bridge/film/` (old look).

## Skills
`original-animated-universe-studio`: the owner's rulebook for long stories. The other 15 in `.claude/skills/` are styles of a free kit (MIT); use one only when the owner asks for that style.

## Two Shorts the owner sent for the next Short (2 Jan 2027)
Owner: "let's do something similar an an oops moment should be in the video". Seen only as public pictures, numbers and the opening words; the films themselves could not be opened.
| Short | Numbers on 2 Jan | What to learn (never copy story, people or lines) |
|---|---|---|
| The Army in Backwards Armor (n3dsaoyNhUc) | 1.2 million views in 4 days | the first line holds something impossible: men are hit by arrows and smile; the key shouted word is bigger, yellow and a little tilted |
| Why a glass skyscraper made the doormats smoke (_X74E9l4F5c) | 2.66 million views in 11 days | huge building against a tiny everyday thing; a proud builder opens it, then it goes wrong; bright, clean street |

## Invented ideas offered on 2 Jan 2027 (the owner wants made-up stories; the older true ones stay here only as a store)
| Idea | Story | Oops |
|---|---|---|
| This Castle Had No Door | a king builds a castle nobody can get into | he stands outside himself; he pays his enemy to break in; the enemy is inside, the wall is closed, and the king wins |
| This Elevator Only Went Up | guests get stuck on the roof; the boss sends more help up | the help is stuck too; a huge lunch makes them heavy and the lift goes down |
| This Army Fought With Pillows | the general orders 10,000 pillows by mistake | the enemy laughs, arrows stick in the pillows, the tired enemy falls asleep on them |
| They Built a Ship Out of Ice | cannonballs slide off, pirates give up | the captain sails to a hot island |
| They Built This Tower Upside Down | small at the bottom, huge at the top | the builder held the plan the wrong way round |

## "How a Mirror Rigged a Horse Race" (Rick's Clips, sent by the owner as a recording, 2 Jan 2027: "just what I need, simple something")
Seen in the recording: 159 thousand likes, 433 comments. Learn from it, never copy its story, people or lines.
- **Story:** a calm man does something that looks stupid, with one silly object. Everybody laughs at him. The narrator asks the viewer's own question ("Wait, what's a mirror going to do?"). The laughing gets worse. Then the trick works, and only after that it is explained in two short sentences. The last sentence seems to run into the first one (the recording ends just before it).
- **Words:** short, spoken like to a friend, a joke nearly every sentence ("lost a race to the milk cart, and it was pulling the milk cart").
- **Picture:** plain clothes in one clear colour with one pattern piece (bow tie, waistcoat), smooth face, calm half closed eyes, one or two people big, lots of empty sky. People and objects sharp, far things soft.
- **Movement:** the first second has one big event (a piggy bank is smashed) that shows the words. People hold still and only blink or lift a brow; one thing moves at a time. The camera glides from the man to the next thing in one piece; places change by a fast glide or a quarter second of melting, seldom by a hard cut.
- **Light:** every place has its own colour (blue day, red room with sun on the floor, violet evening).
Our drawn people stay our own (rule S4); we take the calm, the clean picture, the light and the glide.

## The Rivet: "They Counted to Six", "He Stole Every Sword in Japan", "A Dentist, a Cannon and a Cow" (three recordings from the owner, 2 Jan 2027)
- **First sentence:** somebody does something impossible or is in danger right now ("He shot four outlaws after he ran out of bullets"). Then "You see, ..." and the rules of the game in one breath (four guns, one grandpa, six shots).
- **A game the viewer plays along:** counting, a limit, a clock. The rule is broken (seven!), then broken the other way, so the enemy learns the wrong lesson.
- **Question at two thirds** ("Now, why would a dead man smile?"), then one small real thing nobody noticed explains it. Every clue was seen before.
- **The last line is the first line again.**
- **People talk** in very short lines, joking even in danger. Shouted word in capitals.
- **Picture:** one place for nearly the whole film, strong light, things break and fly, camera flies with a bullet or through a gun. Far views soft, people sharp with thick black lines, thin black arms and legs.
- Looked at on 2 Jan: the goose script was refused ("this doesn't make sense, give me something people will actually want to watch").
