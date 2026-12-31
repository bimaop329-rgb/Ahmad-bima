# IDEA_010: The Sumo Fight
Status: **PROPOSED** (P-016). A short test fight, made to raise the quality of movement and contact. Written with the owner's skill `original-animated-universe-studio`.

## 1. Titles
- **What If You Had to FIGHT a Sumo Wrestler?** (working title)
- You vs. 200 Kilos of Sumo
- The Smallest Fighter in the Ring

## 2. Premise
You cannot push a giant, so you win by getting out of his way, and then you meet the real champion.

## 3. Synopsis
You try strength first, and nothing happens. He tries strength, and you nearly leave the ring. When he charges to finish it, you stop fighting his weight and let it carry him out. He is a good loser. He points at the champion, a tiny old lady, and one stomp of her foot ends the video.

## 4. Length
18.9 seconds, measured. The fight itself runs from 3.0 to 13.0 seconds. 36 spoken words, 19 pictures, about one cut every second.

## 5. People and place
| Who | Look | Character |
|---|---|---|
| You (`CHAR_TOBI_WHATIF_v05`) | the stick man in the red shirt | scared, tries anyway, thinks fast |
| Goro (`CHAR_GORO_v01`) | huge, purple belt with gold fringe, topknot | calm, strong, a good loser |
| Oki (`CHAR_OKI_v01`) | tiny, silver hair, pale pink kimono | says nothing, the strongest person here |

Place: a wooden sumo hall with a clay ring, a straw rope, banners and a full audience (`ENV_ARENA_v01`).

## 6. Script
**NARRATOR:** What if you had to fight a sumo wrestler?
*(He stamps. The whole ring jumps, and so do you.)*
**NARRATOR:** You push!
*(Your hands sink into his belly. Your feet run on the spot.)*
**NARRATOR:** Nothing.
*(He lifts one eyebrow.)*
**NARRATOR:** Then he pushes.
*(You fly across the ring and stop with your heel on the rope.)*
**NARRATOR:** One more step, and you lose.
**NARRATOR:** Here he comes!
*(He charges at us. Every step shakes the picture.)*
*(Everything goes quiet.)*
**NARRATOR:** So don't push back.
**NARRATOR:** Move.
*(Slow motion. You turn around him, one hand on his back. He trips over the rope and lands in the front row.)*
**NARRATOR:** You win!
*(Cushions rain down.)*
**GORO:** Good. Now, fight the champion.
*(You turn around. Nobody there. You look down.)*
*(A tiny old lady lifts one foot. Stomp. Black.)*

## 7. Shots
Times are measured from the finished voice. All shots are in `studio/tests/sumo/scene.js`. SHOT_019 was added in version 2, so it keeps the next free number.

| Shot | Time | Picture and camera | Action and face | Sound |
|---|---|---|---|---|
| VID_T04_SHOT_001 | 0.0 | over the giant's shoulder, slow push in | you look up at him, sweating | soft crowd |
| VID_T04_SHOT_002 | 1.0 | low, close to his foot | his leg goes up and comes down | silence, then a huge stomp at 1.92 |
| VID_T04_SHOT_003 | 2.1 | close on you, whips left at the end | thrown in the air, land, swallow | a soft landing |
| VID_T04_SHOT_004 | 3.0 | side view, wide | you run and ram him with both hands | two steps, slap at 3.44 |
| VID_T04_SHOT_005 | 3.6 | side view, closer | hands sink in, feet slip, eyes squeezed shut | only the voice |
| VID_T04_SHOT_006 | 4.3 | low, close on him | does not move, one eyebrow goes up | crowd goes quiet |
| VID_T04_SHOT_007 | 5.0 | side view | he winds up and hits with both palms | slap and boom at 5.58, impact flash |
| VID_T04_SHOT_008 | 5.7 | fast sideways follow | you fly, land, slide on one hand | one long slide |
| VID_T04_SHOT_009 | 7.0 | on the clay, at your heel | the heel slips onto the rope, crumbs fall | heartbeat |
| VID_T04_SHOT_010 | 7.8 | close on you, whips to him | you look at your foot, then up | heartbeat |
| VID_T04_SHOT_011 | 8.4 | low, in front of him, pulling back | he runs straight at us | five steps, each a little louder |
| VID_T04_SHOT_012 | 9.6 | very slow push in on your face | the fear goes, your eyes narrow, small smile | silence, one breath |
| VID_T04_SHOT_013 | 10.6 | moving around you both, slow motion | you turn past him, hand on his back at 11.56 | slow air, a very soft touch |
| VID_T04_SHOT_014 | 12.0 | along the edge of the ring | he trips, flies off, lands in the front row | one heavy landing at 12.5 |
| VID_T04_SHOT_015 | 12.9 | low, in front of you | you jump, cushions rain | crowd cheers, soft clapping |
| VID_T04_SHOT_016 | 14.2 | close on him, sitting in the dust | he laughs, nods and points | crowd settles |
| VID_T04_SHOT_019 | 15.6 | close on you | your smile drops, hand on your chest: me? | only his voice |
| VID_T04_SHOT_017 | 16.6 | behind your shoulder, tilts down | nobody there, then a tiny old lady | silence, one wooden knock |
| VID_T04_SHOT_018 | 17.4 | low and wide | she lifts one foot and stomps, everything flies | the biggest hit, then black |

## 8. Why the ending works
- **Setup:** he stamps in the first two seconds and it throws you in the air. She does the same move at the end, so we know what is coming before you do.
- **Rule:** in sumo you lose when you step out of the ring or touch the ground with anything but your feet. That is why the heel on the rope matters.
- **Simplified:** you put a hand on the clay while sliding (7.0). In a real match that would already be a loss.
- **Payoff:** size did not decide the first fight, and it does not decide the second.
