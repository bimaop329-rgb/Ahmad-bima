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
