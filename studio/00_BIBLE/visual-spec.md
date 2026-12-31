# Visual specification: drawn people in rendered places
Status: **APPROVED** (D-030). Asked for by the owner in the document "Visual quality upgrade" with eight reference pictures (D-029). It wins over the "clean look" in `00_BIBLE/visual-style.md` for places, light and shadows. Movement stays as in `00_BIBLE/study-movement.md`.

## 1. What the references do
| Picture | What makes it good |
|---|---|
| The well (two shots) | Big stones with soft round edges in front, the hero in the middle, 25 different clothes on the line, trees, mountains: four layers of depth. One warm sun, blue shade. No ink lines on the place |
| Grandma at the door | Every stone and plank is a little different. One hard diagonal patch of sun: she stands half in light. Few but well-drawn lines on her clothes |
| The terrace from above | High camera with two heads in front (over the shoulder). You can tell who lives here: café table, flower boxes, watering can |
| The cable car, the tug of war | Huge scale. The hero stays readable because he is plain white and strong blue against a detailed background |
| The explosion, the fire at night | The light tells the feeling: all orange, or one warm fire in a blue forest. Far trees fade into the air |

## 2. What was wrong with ours (measured on real frames)
Empty surface = part of the picture without any detail, in windows of 9 x 9 pixels at 1280 x 720.
| | Empty surface | Warm minus blue in the light |
|---|---|---|
| Cottage references (3) | 17 to 22% | 25 to 34 |
| All eight references | 5 to 48% | 15 to 46 |
| Our classroom, street, kitchen (One Undo a Day) | 49, 56 and 72% | 8 to 14 |
| Our sports hall | 38% (the crowd fills it) | 0 |
| **The new yard** (four cameras, full quality) | 1, 9, 10, 20% | 12 to 44 |

1. **Surfaces**: one flat colour a wall. No grain, no worn paint, no separate boards or stones.
2. **Shapes**: razor-sharp box edges. Real things have round edges that catch light.
3. **Plants**: none. The references have thousands of leaves.
4. **Things that tell a story**: a wall with two posters, not a home.
5. **Light**: lamp and shadow only. No light bouncing from grass and walls, no sky light, no warm against cold.
6. **Belonging**: people had a shadow on the floor, but nothing went over their feet, and their light did not come from the place.
7. **Depth**: most shots had two layers. Rule now: at least three, with something close to the camera.
8. **Hero**: line and head were right. Clothes were empty bags of colour, brows were plain strokes, eyes were flat black.
9. **Camera**: too often straight ahead at chest height.

## 3. The method, and why
| Way | Verdict |
|---|---|
| Better drawing in our live engine only | Cannot do bounced light and thousands of leaves. This was the ceiling we hit |
| Everything in Blender, people too | Right for a studio with graphics cards. Here one full picture takes 4 to 5 minutes; 11 minutes of film are 20,000 pictures |
| Pictures from an image generator | People and rooms change from shot to shot, nothing can be animated properly. Not used |
| **Chosen: place in Blender, people in our engine** | The place is built and rendered once per camera, with a distance for every pixel. The people are drawn live in it at half a second a frame |

How they become one picture (`engine/plate.js`): each place is rendered twice, with sun and without. Where the hero's shadow falls, the engine shows the picture without sun, so his shadow bends over steps, stones and grass by itself. The distance map lets him go behind a post or a flower. Feet darken the ground. Leaves and grass move a little in the wind. His light side, shade and the green glow from the grass come from the same sun as the place.

**Limits, honestly**: the camera can turn, zoom and shake, but not fly far through a place; a flight needs its own render. Things that move (a door, a ball, a broken wall) have to be made apart from the place. A new big place is a day's work of building, not a minute's.

## 4. Rules for places
- Built in Blender by code in `sets3d/` (`kit.py` tools, one file a place). Real sizes in metres.
- Every edge rounded. Every board, stone, tile its own object with its own shade (plus or minus 7 to 20%).
- Wood has grain, paint has chips, stone has bumps. Empty surface in the finished frame: under 30%, unless the shot is about emptiness.
- Three layers of depth at least: something near, the action, something far. Far things paler and bluer.
- Ten or more objects that say who lives there. In the yard: a home-made barbell of paint tins, a swing, a lantern left on, logs, flower pots.
- No ink lines on places. Lines belong to people only.
- Our own design every time. Never rebuild a house, well or village from a reference.

## 5. Rules for light
- One main light with a direction, warm; sky light cool. Sun of the yard: from the right, 29 degrees high, `#ffd49a`.
- Sun and shade both visible in every wide shot. The hero stands in the light or half in it.
- Shade is violet-blue, never grey or black. Bounced light on, five bounces.
- A mood per scene: warm afternoon, cold morning, night with one warm lamp. Night follows the campfire reference: one source, blue everywhere else.
- Colour finish in `sets3d/finish.py`: a little richer (1.12), soft shoulder in the whites, a small glow. No grain, no dark corners, no haze over everything.

## 6. Rules for the hero (CHAR_TOBI_v09, proposed)
- Kept: white round head, three strands, black T-shirt with star, torn jeans, red wristband, bare feet.
- New: folds and stitches on the shirt, pockets, seams, worn knees and one orange patch on the right knee, brows that get thicker towards the middle, violet light in the eyes, a hint of colour on the cheeks, slightly thicker outer line.
- Model sheet in `01_CHARACTERS/CHAR_TOBI/`: all sides, 12 faces, 6 poses, close-ups. The sheet is drawn by the same code as the films, so he cannot change between shots.

## 7. Rules for the camera
- Every scene opens wide enough to understand the place, then medium and close on the action.
- In every ten shots: at least one low, one high, one over a shoulder or past something near.
- The camera stands still while people act. It moves only on a reason: push in on a thought, shake on a hit, turn with a run.

## 8. Check before anything is sent
1. Is the empty surface under 30%?  2. Three layers of depth?  3. Does the hero's shadow lie the same way as the shadows of the place?  4. Is something in front of him, or his feet in something?  5. Would the frame hold beside the references at the same size?

## 9. Plan
| Step | What | Gate |
|---|---|---|
| 1 | This audit and specification | approved, D-030 |
| 2 | Hero v09 and his model sheet | approved, D-031 |
| 3 | The yard: four cameras, twelve seconds of real movement | style approved, D-030 |
| 4 | Max and three more people in the same standard; one night place and one indoor place (the sports hall again, now rendered) | the owner's yes |
| 5 | Storyboard of Laughed At, frame by frame, with these assets | the owner's yes |
| 6 | The film, scene by scene | |

Time for one 11-minute film (estimate): 8 to 10 places, 100 to 150 cameras at about 5 minutes = 8 to 13 hours of rendering in the background, plus about 9 to 10 hours for the people and the film itself (measured: 1.75 s a frame, 19,800 frames). Together about 18 to 23 hours, over several sessions.
