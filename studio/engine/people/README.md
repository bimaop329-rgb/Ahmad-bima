# The 3D people
`people.json` describes each person (sex, age, build, origin, face shapes, clothes, hair, drawn face). `cast/` holds the finished files, so a film needs nothing else.

Add or change someone:
1. `npm pack ara3d-data@1.4.0` in a scratch folder and unpack it. Only its data files are used, none of its code.
2. `python3 build.py <package/assets> cast CHAR_NAME_v01` and `python3 textures.py <package/assets> cast` (needs numpy and Pillow).
3. Never change an approved person: add a `_v02`.

Clothes, hair and shape names are in `<package/assets>/catalog.json` and in the errors `build.py` prints for a wrong name.

Poses use the joint names of the `zach-d-films` skill: `{ lSh: [x, y, z], ... }`, plus targets that are easier to direct: `lHand`/`rHand`, `lFoot`/`rFoot` (metres, x = the person's own left), `drop`, `look`, `face`, `lFingers: 'point' | 'fist' | 'open' | 'hold'`.

Touching: `const s = person.spot([x, y, z])` finds a place on the skin of the resting body. Pose that person first, then give the other one `lTouch: person.touch(s)`. `person.dent(centre, push, radius)` presses soft skin in.

**Source and licence:** body, clothes, hair and textures come from MakeHuman and its community, released as CC0 (public domain), via the npm package `ara3d-data`. Makers of some hair and clothes: Margaret Toigo, Elvaerwyn, culturalibre, RehmanPolanski.

A new look on the same body needs no downloads: add the person to `people.json` and run `python3 relook.py CHAR_NEW CHAR_OLD`. `look.toon.fine: 1` draws folds, stitches and pockets (`toonbody.js`, `cloth()`) and the finer face.

More options in `look` (used by the family of Laughed At, `tests/family/`): `size` (.66 = a six-year-old; hands and feet of a pose are still written for a grown body), `marks` (`tired`, `freckles`, `plaster`, `lash`), and in `toon`: `jacket: [opening at hem, at chest, 1 lapels | 2 cardigan]` with `under` (shirt below), `book` (notebook in the side pocket), `dots` (stars on the cloth), `head` (bigger for children).

Newest clothes and hair (1 Jan 2027, `tests/cast2/`): `toon.v2: 1` switches on soft shine on cloth, thicker lids and brows, and hair drawn in strands. Then `hoodie`, `jeans`, `sneaker` (with `sole`), `knit` (V-neck jumper over a shirt), `stripes` (pyjamas), `tee`, `muscle` (1 = none, 1.15 = a bit), `belly`, `wide`. Hair `style`: `quiff`, `short` (small curls), `dad`, `bald`; no style = the hero's strands. `marks`: `beard`, `moustache`, `grey`, `brow` (thickness). After every change in `people.json` run `relook.py` again. Older people are drawn as before.
