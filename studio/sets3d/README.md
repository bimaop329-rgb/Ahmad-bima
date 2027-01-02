# Rendered places
Rules: `00_BIBLE/visual-spec.md`. `kit.py` = tools (wood, paint, stone, leaves, flowers, grass, firs, mountains, sky, sun, plates). One file a place.

1. Blender as a Python package, outside the repository: `python3 -m venv <scratch>/v && <scratch>/v/bin/pip install bpy==5.2.6 pillow scipy`.
2. Preview: `<scratch>/v/bin/python yard.py <out> .22 10 wide` (20 s). Full: `... 1 40 wide` (4 to 5 min on four cores). Never two full renders at once.
3. `<scratch>/v/bin/python finish.py <out> tests/<name>/plates/<camera>` grades it and writes `light.jpg`, `shade.jpg`, `depth.png`, `plate.json`.
4. In a scene: `const p = await plate('/plates/wide')`, then `shot(t, { set: p, cam: p.cam({ zoom: 1.05 }), people })`.

Blender counts x right, y away, z up. The engine counts x right, y up, z toward us: engine = [x, z, -y].
Things people touch may be part of the plate as long as they do not move.

## A place the camera can fly through (the arena, 2 Jan 2027)
`arena3d.py` renders a 360 degree picture and two floor pictures, `finish3d.py <out> <target folder> <graded picture to match>` joins them, `engine/live.js` puts them on the real shapes of the hall. The camera may go anywhere within 6.9 m of the middle. Used by the fights: `F_()` in `tests/film/arena.js`.
