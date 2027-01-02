# Places with real light

A place is built once in Blender (free, as a Python package), painted by Cycles from every camera view of the film, and laid back onto the same 3D shape by `studio/engine/short/place.js`. So the wood, the sun and the mirrors look real, the camera can still move, and one picture of the film takes only seconds.

1. Once a container: `uv venv --python 3.13 <x>/bl && uv pip install --python <x>/bl/bin/python bpy pyarrow requests pillow numpy`.
2. Materials: `materials_index.py` makes `idx.json` (list of MatSynth on huggingface.co), then `materials.py 2048 pbr basecolor,normal,roughness <names>`. Use only names whose licence in `idx.json` is CC0 (Poly Haven `th_`, ambientCG `acg_`, cgbookcase `cgbc_`).
3. `PBR=<pbr> OUT=<folder> Q=.18 python saloon.py bar face` paints quick looks (under a minute each); `Q=1` the real ones (1 to 2 minutes each). `env` paints the light for shiny 3D things.
4. Views are in `VIEWS` at the end of a place: camera, point it looks at, upright angle. Film with an angle 6 to 10 degrees smaller, and move less than half a metre away from the painted camera.
5. Copy `<place>.glb`, `<place>.json`, `<place>_<view>.jpg`, `<place>_env.hdr` into `film/place/` of the video. Example: `videos/one-bullet/film/scene.js`.

`kit.py` holds the tools (boxes, turned things, glass, sky, sun, lamps). `saloon.py` and `street.py` belong to one town. Sign letters: Rye (SIL Open Font License).

`LOOK` in place.js colours a shot: `place` only the place, `tint` only the people, `top` and `low` only the sky.
