# The protagonist: design system

**Newest: `CHAR_TOBI_v12`, the black hoodie of the owner's outfit guide (D-063), approved (D-064): `look.toon.v3` in `engine/people/toonbody.js`. Cloth `#2c2f3c`, folds lighter than the cloth, outline of the hoodie `#08080d`, cords `#e9e6dc` with tips `#b9b4a6`. Jeans and red trainers as before. Cords and hood swing by themselves when the pose goes through `flow()`.** Before that `CHAR_TOBI_v11`, v10 with a shorter hoodie (D-062). **Before that: `CHAR_TOBI_v10` (clothes asked for by the owner, D-034; the finished look waits for a yes, P-025).** Head, hair and face of v09 with a black hoodie (white strings, front pocket, hood at the back), dark blue jeans with side seams and red trainers. No star, no wristband, no torn trousers, no bare feet. Sheet: `01_CHARACTERS/CHAR_TOBI/CHAR_TOBI_v10.jpg`.

**Before that: `CHAR_TOBI_v09` (APPROVED, D-031).** Same boy as v08 with drawn clothes (folds, stitches, pockets, worn knees, an orange patch on the right knee), brows that taper, violet light in the eyes and a hint of colour on the cheeks. Sheets: `01_CHARACTERS/CHAR_TOBI/CHAR_TOBI_v09_sides.jpg`, `_faces`, `_poses`, `_close`.
Status: **PROPOSED** (P-001, P-003, P-009), except that he is a boy who grows, fails and becomes great (D-002), drawn in the style of the references in the look of D-011.

## Identity
- **Name:** Tobi. **Main version:** `CHAR_TOBI_12_v03`, age 12 (hair choice open, P-009).
- **Home:** a small house beside a long field, with his mother.
- **Wants:** to be someone people can count on.
- **Weakness:** he acts first, and hides his mistakes until they hurt someone.
- **Strength:** he does not stop. He is not clever or special at the start.
- **Under pressure:** goes quiet, looks at his hands, then does something brave and badly planned.

## The stick-man hero now: `CHAR_TOBI_v08` (D-024, P-020)
Use this version in every new long video. It replaces the spiky hair and the navy clothes described further down.
1. **Hair** (`style: strands`): three dark strands from one spot on top of a bald round head, fanned out, thinner towards a hooked end. Medium length: the middle one stands about three quarters of the head's radius high, the side ones about half. They bounce, and like a drawing they always show their shape to the camera. Twice that long was "too long".
   **As a baby** (`style: babycurls`): three short tight loops. The owner about those: "he looks like a baby this can be his baby hairr instead". Picture: `01_CHARACTERS/CHAR_TOBI/CHAR_TOBI_baby-hair.jpg`.
2. **Shirt:** black T-shirt `#35313f` with a small gold star on his left chest.
3. **Trousers:** blue `#4a6fb5`, torn off halfway down the shin. Bare feet.
4. **Red wristband** `#ff4a3d` on his left wrist.

He must not become a copy of the reference: always three strands, never one curl, never a yellow shirt, no star bracelet, no gold lines on the arms.
Picture: `01_CHARACTERS/CHAR_TOBI/CHAR_TOBI_v08.jpg`. Leave space above his head in close-ups, or the hair is cut off.

## Older versions: how to recognise him at any age
1. Dark spiky hair that sweeps to one side
2. Perfectly round, pale head
3. Navy as his colour
4. The gold star on his left chest

If a version loses two of these, it is not him.

## Build of version 12_v03
| Part | Value |
|---|---|
| Proportion | about 3 heads tall at 12, 3.2 at 16, 3.4 at 25 |
| Head | perfectly round, `#e9e6f2`, hard violet shadow on the side away from the light, no nose, no ears |
| Eyes | black ovals, white glint, flat lid line when angry, tired or determined |
| Mouth | one short line; opens dark red |
| Hair | A: `#241c30`, three swept spikes. B: `#3b2c38`, full hair with a side parting |
| Body | neck with collarbones, shaped arms, hands with four fingers and a thumb |
| Clothes | navy T-shirt `#3f5580` with star `#e8bd5f`, rolled trousers `#776e66`, pale lace shoes `#ddd8d2` |
| Outline | `#171327`, 0.03 units each side |

Values: `studio/engine/cast.js`. Drawing: `studio/engine/body.js`. Body sizes: `BUILD.boy`, `teen`, `adult`, `big`.

## Reference sheets (`01_CHARACTERS/CHAR_TOBI/`)
`CHAR_TOBI_12_v03_sheet.jpg` and `CHAR_TOBI_v03_ages.jpg`. Redraw: `node studio/engine/render.js studio/engine/sheets stills 8,9,13 <folder>`.
Motion test: `01_CHARACTERS/motion-test/scene.js`. The v02 sheets are in `archive/`.

## Movement
- Unsure: small steps, hands together, head turns before the body.
- Decided: the whole body leans into it.
- Blinks every 2 to 4 seconds. Always breathing. Never a frozen pose.

## Versions through his life
| ID | Age | Changes | Status |
|---|---|---|---|
| `CHAR_TOBI_09_v01` | 9 | shorter legs, bigger eyes, jacket too large | PLANNED |
| `CHAR_TOBI_12_v02` | 12 | first flat design | REPLACED |
| `CHAR_TOBI_12_v03` | 12 | the main version | PROPOSED |
| `CHAR_TOBI_16_v01` | 16 | taller body, same clothes for now | PROPOSED |
| `CHAR_TOBI_25_v01` | 25 | adult build, sleeveless navy shirt for now | PROPOSED |
| `CHAR_TOBI_45_v01` | 45 | grey in the tufts, tired eyes, the old star repaired | PLANNED |

Only make a version when a story needs it.

## Rules
- Never edit an approved version. Copy it, give it a new number, and log why.
- He must stay clearly different from the reference channels: no single curl on a bald head, no yellow tank top, no yellow hoodie, no curly hair with a red jacket, no flame hair with a scarf.
- Close-ups: the star should be visible at least once in each story.
