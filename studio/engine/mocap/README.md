# Recorded human movement
`clips.bin` holds 37 short pieces of real motion capture: running, leaping, ducking, dive roll, skid, walking, talking, looking around. The list with a description of each is `clips.json`.

- Use: `mo('leap', seconds, { at, ry })` gives a pose for any person. `aim` puts the hips over a spot at a chosen second, `warp` makes slow motion, `steps` gives foot landings for the sound. See `studio/tests/station/scene.js`.
- `stand` gives a still pose that really faces `ry` (people in recordings seldom stand square).
- For fights: `shove`, `jabs`, `lowGuard`, `lowBurst`, `lowRun`, `spin`, `tumble`, `backUp`, `sideUp`, `squatJump`, `cower`. See `studio/tests/sumo/scene.js`.
- `gaze: [x, y, z]` turns head and neck to look at a point, on top of the recording.
- Some clips open or idle with the head down (`lookAround`): add a gaze.
- To add a clip: put it in `clips.json` as `["subject_trial", from, to, "what happens"]` and run `build.py cmu.h5` (needs h5py and numpy, about 1 minute). The source file is 477 MB and stays out of the repo: https://storage.googleapis.com/dm_control/cmu_2020_dfe3e9e0.h5

Source: Carnegie Mellon University Motion Capture Database, mocap.cs.cmu.edu, created with funding from NSF EIA-0196217. Free to copy, change and redistribute. Fitted to a body model by Google DeepMind (dm_control, Apache 2.0).
