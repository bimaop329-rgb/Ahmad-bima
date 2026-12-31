import { BUILD } from './body.js';
// Canonical character definitions. One entry per version ID; never edit an approved entry, add a new version.
export const CAST = {
  CHAR_TOBI_12_v02: { skin: '#eeedf3', cloth: '#41557a', pants: '#453f4e', boot: '#2c2732', hair: '#4b3a3f' } };
const SKIN = '#c6d3cb', robe = (cloth, o = {}) => ({ robe: 1, hood: 1, cloth, skin: SKIN, hx: .9, hy: 1.06, k: 1.25, ...o });
Object.assign(CAST, { CHAR_LAMPFOLK_A_v01: robe('#6b7674', { lamp: 1, ph: 1 }), CHAR_LAMPFOLK_B_v01: robe('#7a7d74', { k: 1.32, ph: 2.7 }), CHAR_LAMPFOLK_C_v01: robe('#5f6c72', { lamp: 1, k: 1.18, ph: 4.4 }), CHAR_LAMPFOLK_CHILD_v01: robe('#747068', { k: .8, ph: 6 }) });
// ---- body v2 (body.js): the look the owner chose on 31 Dec 2026
const TOBI = { skin: '#e9e6f2', cloth: '#3f5580', pants: '#776e66', shoe: '#ddd8d2', sole: '#a39b98', star: '#e8bd5f' };
Object.assign(CAST, { CHAR_TOBI_12_v03: { ...TOBI, build: BUILD.boy, k: .93, hair: { type: 'tufts', col: '#241c30' } }, CHAR_TOBI_12_v03b: { ...TOBI, build: BUILD.boy, k: .93, hair: { col: '#3b2c38', front: .62, part: 1, vol: 1.09, high: .08 } },
  CHAR_TOBI_16_v01: { ...TOBI, build: BUILD.teen, hair: { type: 'tufts', col: '#241c30' } }, CHAR_TOBI_25_v01: { ...TOBI, build: BUILD.adult, k: 1.07, sleeve: 0, hair: { type: 'tufts', col: '#241c30' } },
  CHAR_KEEPER_v01: { build: BUILD.adult, k: 1.05, skin: '#c99c78', cloth: '#5a6b5f', pants: '#463f4c', shoe: '#5b4438', sleeve: .96, belt: '#8a5a3a', ear: 1, brow: .1, beard: '#d9d5d6', hair: { col: '#d9d5d6', front: .8, vol: 1.05 } },
  CHAR_MOTHER_v01: { build: { ...BUILD.adult, sh: .31, tw: .22, ww: .19, aw: .12, lw: .17, nk: .09, mus: .2 }, k: 1.02, skin: '#ecd3c4', cloth: '#7b5a78', pants: '#3d4660', shoe: '#6b4a44', sleeve: .7, ear: 0, hair: { col: '#4a2f34', front: .6, part: 1, vol: 1.12, back: -1.1, long: 1.35 } } });
const FOLK = { skin: '#c3d3cc', sleeve: .96, long: .42, shoe: '#4b4650' };
Object.assign(CAST, { CHAR_LAMPFOLK_A_v02: { ...FOLK, build: BUILD.adult, cloth: '#5f7276', hood: '#5f7276', pants: '#3d444e', belt: '#a98a5a' }, CHAR_LAMPFOLK_B_v02: { ...FOLK, build: BUILD.teen, k: 1.02, cloth: '#7d6a64', pants: '#3f3a44', long: .3, hair: { col: '#e4dcc8', front: .6, part: 1, vol: 1.1, back: -1.1, long: 1.5 } }, CHAR_LAMPFOLK_C_v02: { ...FOLK, build: BUILD.big, k: 1.04, cloth: '#6a6f52', pants: '#3c3f42', belt: '#4d3b33', ear: 1, brow: .1, hair: { col: '#3c4650', front: .72, vol: 1.06 } }, CHAR_LAMPFOLK_CHILD_v02: { ...FOLK, build: { ...BUILD.boy, hy: 1.62, sy: 1.16, hip: .56, al: .52 }, k: .86, cloth: '#9a7f62', hood: '#9a7f62', pants: '#443d46', long: .22 } });
// ---- the stick-man hero for the "What if" videos (31 Dec 2026): flat among 3D people. Own hair, own clothes
CAST.CHAR_TOBI_WHATIF_v04 = { skin: '#d6d4ee', cloth: '#c4453f', pants: '#3b4675', shoe: '#ece7ee', sole: '#a39bb0', k: .67, sleeve: 0, neckline: .1, build: { ...BUILD.adult, R: .41, hy: 2.2, sy: 1.66, hip: .98, sh: .32, tw: .22, ww: .18, aw: .125, lw: .16, nk: .095, mus: .3, al: .76 }, hair: { type: 'tufts', col: '#241c30' } };
