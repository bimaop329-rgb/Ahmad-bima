# World and environment library
Sets live in `studio/engine/sets.js`. Every set works with every camera and has several moods.

## Ready (PROPOSED)
### ENV_HOME_FIELD_v01, the field at home
- **Layout:** Tobi stands at the centre (0, 0, 0). House 17 units behind, to the left. Trees behind on both sides.
- **Look:** long dark grass, small plum house, two lit windows, round trees
- **Moods:** `night` (default), `dusk`, `grey`
- **Good cameras:** wide `at [1, 1.55, 9.4] look [-.6, 2, 0] fov 30`; close `at [.5, 1.95, 4] look [.2, 1.76, 0] fov 26`
- **Keep the same:** the windows are always warm. Dark windows mean something is wrong.
- **Sheet:** `ENV_HOME_FIELD_v01.jpg`

### ENV_LAMP_CITY_v01, the city of lamps
- **Layout:** open dusty square, round towers from 24 units back, one huge moon and one small one on the right
- **Look:** pale stone, small warm windows, low mist
- **Moods:** `dusk` (default), `night`
- **People:** `CHAR_LAMPFOLK_A`, `B`, `C` and `CHILD`, in hooded robes, some with lamps
- **Good cameras:** wide `at [0, 2, 8.6] look [0, 2.3, -8] fov 32`; low `at [0, .5, 6] look [0, 4.4, -8] fov 40`
- **Sheet:** `ENV_LAMP_CITY_v01.jpg`

## Planned (build only when an approved story needs it)
| ID | Place | World |
|---|---|---|
| ENV_HOME_KITCHEN_v01 | kitchen with one lamp | home |
| ENV_HOME_BEDROOM_v01 | his bedroom, window to the field | home |
| ENV_HOME_WORKSHOP_v01 | shed where he builds things | home |
| ENV_SCHOOL_CLASS_v01 | classroom | home |
| ENV_LAMP_TOWER_ROOM_v01 | room at the top of the tower | lamp city |
| ENV_SHIP_CABIN_v01 | small worn spaceship | space |
| ENV_ICE_PLANET_v01 | frozen sea under two suns | space |

## Adding a place
Copy `templates/environment.md`, build it in `sets.js` with a new ID, add it to `assets.csv`, draw a sheet with 4 views, and look at it in every mood.
