# Why He Cut His Own Elevator Rope (Short, 72 s)
- `voice.py` makes `audio/vo.wav` and the word times; `script.json` is the script. `sound.py` makes `audio/mix.wav`.
- `film/`: flat cartoon people (`toon.js`, `cast.js`) in real 3D places (three.js). `scene.js` has the tools and the first 10 s, `act2.js` the other shots: its list at the end gives start time, place, camera and acting for each. `film/cues.json` holds the word times.
- Render parts of 18 s: `NODE_PATH=../../animation-skills/kit/node_modules node ../../studio/engine/render.js film clip out.mp4 0 18`.
- Sound chain: `volume=6dB,lowpass=f=15000,aresample=192000,alimiter=limit=0.8:level=false,aresample=48000`.
- `youtube.md`: upload text and facts. The rival boss, his piano and the hen are invented.
