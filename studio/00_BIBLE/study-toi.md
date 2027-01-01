# TOI: how the movement works and why the videos are clicked (1 Jan 2027)
Sources: the owner's recording of the speed video (283 s, 25 frames a second, every frame measured, 16 strips of frames looked at) and the public channel page with its thumbnails. Not seen: his other videos. YouTube asks this cloud computer to prove it is no robot, and we do not go around that; the pictures in the owner's other chat cannot be opened from here either. Files the owner sends can be studied fully.
Learn the method, never copy his character, drawings, jokes, titles or stories.

## Movement: he moves less than we did, and better
1. **The cut changes the pose.** A shot opens with the person already in the pose. He does not act his way into it. Middle shot length 1.46 s, most between 0.8 and 2.4 s.
2. **The body holds.** In about 6 of 10 shots less than 3 % of the picture changes from frame to frame. Only head, face or one arm acts, for one reason.
3. **Two faces carry the film.** Half-closed eyes with one raised brow (cool), and tall open eyes with a tiny mouth (surprised). The swap takes 1 or 2 frames, with no drifting in between.
4. **Eyes, then head.** A head turn takes 2 to 4 frames. The body stays.
5. **Talking is the mouth only.** Three or four clear mouth shapes, each 2 to 4 frames. No nodding, no waving.
6. **An arm moves once.** Pointing at 4:28: eyes change, then the arm rises in 5 to 7 frames, goes a little too high, comes back and stays there.
7. **A run is a clean loop.** About 12 frames for two steps, body upright, fists close, head nearly level, clear gap between the legs. Speed is shown by three or four thick lines in his own colours behind him.
8. **A stop is one funny pose.** Arms wide, one foot up, puffs at the feet, new face in the same frame.
9. **The camera is an actor.** Mostly still. Then it jumps closer in 1 to 3 frames, or flies back in about 10 frames and shows the joke that was hidden outside the picture.
10. **Somebody reacts by doing nothing.** One acts, the other one only moves the eyes.
11. **The world never stops.** Trees pass the train window, balls keep falling, a tap drips, dust hangs. One such thing in nearly every shot, so a still person never looks frozen.
12. **Numbers ease.** The stopwatch goes from 8 to 52 in 18 frames, slow, fast, slow, and then rests.

What this changes for us: `study-movement.md` rule 2 ("the whole body acts") is only for big moments now. In all other shots: one pose, one change. In code: `actor(start, keys, { calm: 1 })` and `mouth(spans)` in `engine/acting.js`. Example: `tests/moves/`.

## Second look: every shot of the speed video, in order (180 shots, 8 frames each)
Also looked at: 52 of 130 shots of the Goku video, 52 of 119 of the Strength recording, 26 of 168 of the Impostor video. Not looked at: the other shots, and anything else on YouTube.
Shot tricks worth learning (the method, never his jokes or drawings):
1. **Empty picture first.** The place stands still for 3 to 10 frames, then somebody shoots in, or out. The waiting makes it fast.
2. **Gone.** He leaves in 1 or 2 frames. Dust and paper keep moving for a second. What is left behind tells the speed.
3. **Big face, then small world.** A still face fills the picture, the camera flies back, and the trouble stands beside him.
4. **Small action, own picture.** A hand, a shoe, a button fills the screen for 1 to 1.5 s. One finger action, then the cut.
5. **Same picture again.** The same camera comes back three times with one thing changed (bus stop 1, 2, 3). The third time is the joke.
6. **Over the shoulder.** One back in front, the other person acts small behind it.
7. **He looks at us.** After something mad: body still, half-closed eyes into the camera.
8. **Ask, wait, answer.** Face shot (eyes go wide), what he sees, face again with the other face.
9. **People who stand and talk** change at most one hand in a shot. The sister puts her hands together once and keeps them there.
10. **Fight and weight (Strength video) is different:** longer shots, the camera travels and turns inside the shot, a flat two-colour picture for one or two frames on a hit, and the others move much more than the hero. Use this only for the big moments.

| Video | Middle shot length | Shots that are almost still |
|---|---|---|
| Goku (stick man) | 1.96 s | 63 % |
| Impostor (humans and hero) | 1.60 s | 20 % |
| Strength (screen recording) | 1.60 s | 15 % |
| TOI speed | 1.46 s | about 57 %, measured in another way |

Stick-man videos stand still and let the cut do the work. Videos with human bodies keep moving. Exercise with these tricks, eleven shots without words: `tests/moves2/`. Two people's hands that meet: set the hands with `lTouch` / `rTouch` (a plane between the palms), as in its clap; plain hand targets make a knot.

## Why the videos are clicked (channel page, 30 newest videos, read on 1 Jan 2027)
| Kind of story | Views |
|---|---|
| Somebody in the family makes you strong in secret (grandma, mom, shoes) | 47, 14, 11 million |
| You are secretly the strongest or the boss, and nobody knows | 19, 16 million |
| You choose a power each day, with a number (speed, jump) | 28, 9.2 million |
| You understand what others cannot (languages, animals, babies) | 15, 10, 7.8 million |
| A city where something normal is forbidden (eat, sleep, drink, walk) | 5.7 to 8.9 million |
| Older French stories without a number or a secret (lift, boss of the company) | 0.4 to 0.6 million |

- He uploads almost every day, lately 20 to 23 minutes long. We cannot match that number. We can match the idea and the thumbnail.
- **Titles:** "What if YOU", one simple change, one number, one or two words in capitals. A child understands it in two seconds.
- **Thumbnails:** one big face and one impossible thing; the secret is drawn open (weights inside a water bottle, in a shoe, in a rubbish bag) and an arrow points at it; a number with a unit (1000 KG, 300 km/h); somebody who knows the secret or is shocked; hero calm while the world goes mad; bright sky, warm colours, at most five words.
- These numbers show what goes together, they do not prove a cause. The size of the channel helps every video.

## For "Laughed At"
The story belongs to his two strongest kinds at once: a family secret and a hidden strength, with a number that grows. That was our own story before this study. Title to test: "What If Every LAUGH Made You 1 KILO Stronger?" Thumbnail to test: a small calm Tobi holds an elephant on one hand, the crowd laughs, only Mom lifts her hands to clap. Big words: +1 KG.
