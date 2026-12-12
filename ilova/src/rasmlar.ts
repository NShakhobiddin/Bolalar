// Rasmlar dizayn/belgilar dagi SVG qismlardan yigʻiladi: polapon, bitta narsa,
// bir-ikki uchqun, ostida soya (docs/dizayn.md). Fayllar nusxalanmaydi.
// Narsa kalitlari: kontent/belgilar.json. Fayl nomi: narsa-<kalit>.svg yoki <kalit>.svg.

import type { Soha } from './kontent'

const fayllar = import.meta.glob('../../dizayn/belgilar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

function fayl(nom: string): string | undefined {
  return fayllar[`../../dizayn/belgilar/${nom}.svg`]
}

function kerakli(nom: string): string {
  const url = fayl(nom)
  if (!url) throw new Error(`dizayn/belgilar/${nom}.svg topilmadi`)
  return url
}

/** Vaqtinchalik maskot: rasmiy fayl kelguncha (CLAUDE.md). */
export const POLAPON = kerakli('polapon-vaqtinchalik')
export const TUXUM = kerakli('tuxum')

export const QAHRAMONLAR: Record<Soha, string> = {
  tana: kerakli('qahramon-topcha-tana'),
  aql: kerakli('qahramon-kubik-aql'),
  qalb: kerakli('qahramon-yurakcha-qalb'),
  jamiyat: kerakli('qahramon-egizaklar-jamiyat'),
  muhit: kerakli('qahramon-uycha-muhit'),
}

export function narsaRasmi(kalit: string | undefined): string | undefined {
  return kalit ? (fayl(`narsa-${kalit}`) ?? fayl(kalit)) : undefined
}

// Oʻyin qadamlarining harakatli rasmlari: dizayn/oyinlar/<oʻyin>-<qadam>.svg.
// `python3 -m skriptlar.oyin_rasm` yasaydi; royxat.json qaysi qadamga qaysi fayl tushishini aytadi.
const oyinFayllari = import.meta.glob('../../dizayn/oyinlar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

const oyinRoyxati = import.meta.glob('../../dizayn/oyinlar/royxat.json', { eager: true, import: 'default' }) as Record<
  string,
  Record<string, (string | null)[]>
>
const ROYXAT = Object.values(oyinRoyxati)[0] ?? {}

/** Oʻyin qadamining rasmi (n — 0 dan). Hali chizilmagan boʻlsa undefined: oddiy sahna chiziladi. */
export function oyinQadamRasmi(oyin: string, n: number): string | undefined {
  const nom = ROYXAT[oyin]?.[n]
  return nom ? oyinFayllari[`../../dizayn/oyinlar/${nom}.svg`] : undefined
}

/** «Savol» ekrani belgisi (24 x 24 chiziqli). Topilmasa umumiy belgi chiziladi. */
export function savolBelgisi(kalit: string): string | undefined {
  return fayl(`savol-${kalit}`)
}

export const RASM_ENI = 330
export const RASM_BOYI = 290

export interface Joy {
  src: string
  x: number
  y: number
  w: number
  h: number
}

export interface Uchqun {
  x: number
  y: number
  kattalik: number
}

export interface Sahna {
  soya: { rx: number; ry: number }
  belgilar: Joy[]
  uchqunlar: Uchqun[]
}

/** Polapon chapda, yonida soha qahramoni: «Nima boʻlyapti» varagʻi. */
export function qahramonliSahna(soha: Soha): Sahna {
  return {
    soya: { rx: 120, ry: 19 },
    belgilar: [
      { src: POLAPON, x: 20, y: 78, w: 180, h: 180 },
      { src: QAHRAMONLAR[soha], x: 196, y: 120, w: 120, h: 120 },
    ],
    uchqunlar: [
      { x: 214, y: 84, kattalik: 1.4 },
      { x: 292, y: 104, kattalik: 1 },
      { x: 36, y: 70, kattalik: 1 },
    ],
  }
}

/** Polapon yolgʻiz: kirish ekrani va narsasiz varaqlar. */
export function yolgizPolapon(): Sahna {
  return {
    soya: { rx: 100, ry: 16 },
    belgilar: [{ src: POLAPON, x: 75, y: 84, w: 180, h: 180 }],
    uchqunlar: [
      { x: 60, y: 86, kattalik: 1.1 },
      { x: 268, y: 70, kattalik: 1.2 },
    ],
  }
}

/** Yerda turmaydigan narsalar polapon tepasida, oʻngda «suzadi». */
const SUZUVCHI = new Set(['bulut-jahl', 'oy', 'musiqa', 'pufak', 'yurak'])

/** Polapon va bitta narsa. Narsa rasmi boʻlmasa polapon yolgʻiz turadi. */
export function narsaliSahna(kalit: string | undefined): Sahna {
  const src = narsaRasmi(kalit)
  if (!src || !kalit) return yolgizPolapon()
  if (SUZUVCHI.has(kalit)) {
    return {
      soya: { rx: 100, ry: 16 },
      belgilar: [
        { src: POLAPON, x: 62, y: 84, w: 180, h: 180 },
        { src, x: 204, y: 8, w: 104, h: 104 },
      ],
      uchqunlar: [{ x: 52, y: 84, kattalik: 1.1 }],
    }
  }
  return {
    soya: { rx: 120, ry: 19 },
    belgilar: [
      { src: POLAPON, x: 14, y: 78, w: 180, h: 180 },
      { src, x: 190, y: 126, w: 132, h: 132 },
    ],
    uchqunlar: [
      { x: 186, y: 98, kattalik: 1.2 },
      { x: 304, y: 112, kattalik: 1 },
    ],
  }
}
