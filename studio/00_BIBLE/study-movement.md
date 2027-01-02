# How the reference channels move (31 Dec 2026)
Measured on the owner's own recordings: Toi's speed video, Miko's "PURE STRENGTH" and "CURSE". Compared with our film `tests/undo/`. Engine for the new way: `engine/acting.js`. First scene made with it: `tests/barbell/`.

| Measured | Toi | Miko (strength) | Miko (curse) | Ours, `tests/undo/` |
|---|---|---|---|---|
| Part of the picture that moves, middle value | 0.9 % | 5.0 % | 5.1 % | 7.7 % |
| The same in the busiest tenth of the frames | 10 % | 23.6 % | 20.8 % | 13.4 % |
| Frames inside a shot that stand nearly still | 44 % | 12 % | not measured | 2 % |
| Bursts of movement per second inside a shot | 0.49 | 0.82 | not measured | 0.07 |
| Middle shot length | 1.34 s | 1.27 s | not measured | 1.10 s |

**What this means:** ours floated gently all the time. Theirs hold a clear pose, then move fast. The holding makes the move look strong.

## The rules
1. **Pose, hold, snap.** A person holds one clear pose with only breath and blinks. On the word the whole body goes to the next pose in 3 to 5 frames: small wind-up, snap, a little too far, settle.
2. **The whole body acts.** Hips, back, chest, feet, arms, head tilt and face all change. A pose change of only the arms is not a pose change.
3. **Feet are planted or they step.** Never a slide.
4. **The camera stands still.** It creeps in by about 1 % a second, and jumps closer or turns in about 0.2 s, on a word. No drifting round people.
5. **A big moment has five parts:** squash and wind-up, launch in 2 frames, one or two frames of pure shape (`flashFrame` in the barbell scene), the wide result, then stillness.
6. **Eyes first.** Eyes jump to the new thing before the head turns, and a turn has a blink in it.
7. **Hands have a shape:** fist, open, point, hold. Hands that hold something stay on it (`cling`).
8. **A face never hides.** No head tipped back until only the chin shows; no action lines, hands or light over the face.
9. **Crowds act as one, person by person:** same feeling, everybody a few frames apart, with a clear change on the word (`engine/audience.js`).

## How to use it
```
const max = actor({ at: [0, 0, 1], ry: 0 }, [
  [2.0, { hip: [.1, -.04, .05], ch: [.1, .3, .12], L: [.42, 1.36, .62], lf: 'point', face: { smile: 1 } }, { d: .13, a: .13 }] ]);
max(t)      // the pose at time t, for shot(); time in the list = when the new pose has arrived
```
`d` = how long the move takes, `a` = wind-up, `k` = size of the wind-up, `z` = bounce. Run `cling(person, pose)` after posing when hands hold something heavy. `camera(start, moves)` is the locked camera. `gait()` is a walk or run whose feet stay where they land.


## Fights (the owner's recording of 1 Jan 2027, 97 s, 1 to 2 frames looked at a second; example: the last shot of `tests/laughed-01/`)
1. The dangerous one does nothing. He stands, heavy and quiet, for 1.5 to 2 s before every strike.
2. The strike itself takes 3 to 4 frames over the whole width of the picture. No wind-up in the air, he is suddenly there.
3. Flat speed lines lie behind him, where he came from, for 4 to 5 frames. Never in front.
4. The floor shows the weight: dust in a low roll, broken slabs at the feet, small stones that rise fast and then nearly stop in the air.
5. Then the picture holds for 2 to 3 s. Only stones, dust and a small tremble move. Closer pictures of the same held pose (face, feet, fist) follow.
6. One strike, one answer. No exchange of fast punches.
7. (Out since D-065: the star of light. The stones of rule 4 fall like stones, they do not float.)

### Newer, and it wins (D-065 to D-067; example: `tests/fight/`)
8. **Name the emotion first.** Before a shot is built, write down what each person in it feels and what the watcher should feel. Face, body and camera follow. Hit = pain: eyes pressed shut with creases, teeth or a cry, body folded (`face: { pain: 1 }`, one eye open again: `peek: 1`).
9. **Contact is measured, not guessed.** `land(who, pose, side, point, ..)` in `tests/fight/scene.js` puts the knuckles exactly on a point of the other body, with a straight arm, by moving the whole body. The fist stays there about a second before the hit one flies off.
10. **Fist in line with the forearm.** `toonbody.js` does it for every closed fist; `p.lRoll` / `p.rRoll` turn it so that the camera sees the fingers.
11. **White effects** from `engine/impact.js`: `needles` at the contact, `spikes` and `arcs` out of the far side of the body, `swoosh` behind a fist or foot, `ring` on the floor, `stones` that fly, fall, bounce once and lie. Dust: `smoke.js`, colour `ice`.
12. **The after effect, measured in the recording at 94.6 s** and used only on Grave's first blow: 2 frames of contact in colour, 2 frames white with black people, 10 frames black with white people while the burst grows in steps of 3 to 4 frames, closer camera, no shake; then colour again, wide, burst at its biggest, camera shakes. `flash(1)`, `flash(0)`.
13. **Its sound:** a dry slap at the contact, then not a sound while the picture is ink, and the whole blow (body, low thud, stone) on the first frame in colour.
14. **The floor breaks in Blender** (`sets3d/stonebreak.py`, state `broken` of `arena.py`), at the stomp, and stays broken in every later shot.
15. **Not too fast (D-068).** In the first version a picture stood for 0.6 to 1.1 s and the owner found it too fast. Now: the two stand still for about 2 s before a strike, a fist that has landed stays for 1.5 to 2 s, a face gets 2 to 4 s, and after a big blow comes a whole moment of fun (the winner shows off, the hall answers, a joke) before the next strike. The strikes themselves stay as quick as they are.
16. **A fist held up** needs `p.rRoll = -1.7` (left: 1.7), otherwise the wrist looks bent.
17. **The long fight (shots 1318 to 1328, D-072, `tests/film/s13.js`)** is a chain, and each link answers the one before: he is grabbed and lifted, thrown, gets up and wipes his mouth; both run, he slides under the arm, kicks the knee; now he CATCHES the fist that hit him in the beginning; uses the giant's own weight and throws him over the shoulder; the hall goes mad; the giant gets up again. Wide picture for the whole body, near picture only for the consequence (shoes in the stone, the face). One action a shot, contact at .8 to 1.3 s, the rest of the shot is the hold.
18. **Blocks and dodges before hits.** Block (arm shakes, feet slide), slip (the fist passes the ear by a hand's width), duck, then the answer to the body. A viewer believes the win only when he has seen him learn.
