// Rasmlar dizayn/ papkasidan olinadi, nusxalanmaydi: oʻyin qadamlari (dizayn/oyinlar), katta
// rasmlar (dizayn/rasmlar) va narsalar (dizayn/belgilar). Narsali sahna shu yerda yigʻiladi:
// polapon, bitta narsa, bir-ikki uchqun, ostida soya (docs/dizayn.md).
// Narsa kalitlari: kontent/belgilar.json. Fayl nomi: narsa-<kalit>.svg yoki <kalit>.svg.

const fayllar = import.meta.glob(['../../dizayn/belgilar/*.svg', '!../../dizayn/belgilar/savol-*.svg'], {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

function fayl(nom: string): string | undefined {
  return fayllar[`../../dizayn/belgilar/${nom}.svg`]
}

// Katta rasmlar va polapon holatlari: `python3 -m skriptlar.bosh_rasm` yasaydi (dizayn/rasmlar).
const boshFayllari = import.meta.glob('../../dizayn/rasmlar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

function boshFayli(nom: string): string {
  const url = boshFayllari[`../../dizayn/rasmlar/${nom}.svg`]
  if (!url) throw new Error(`dizayn/rasmlar/${nom}.svg topilmadi`)
  return url
}

/** Polapon — vaqtinchalik oʻrinbosar, rasmiy maskot emas (CLAUDE.md). */
export const POLAPON = boshFayli('polapon')
export const POLAPON_YURAK = boshFayli('polapon-quchoq')
export const TUXUM = boshFayli('polapon-tuxum')
export const BOLA = boshFayli('bola')
export const QUCHOQ = 'bosh:quchoq'
export const BAGRIDA = 'bosh:bagrida'

export function narsaRasmi(kalit: string | undefined): string | undefined {
  return kalit ? (fayl(`narsa-${kalit}`) ?? fayl(kalit)) : undefined
}

// Oʻyin qadamlarining harakatli rasmlari: dizayn/oyinlar/<oʻyin>-<qadam>.svg.
// `python3 -m skriptlar.oyin_rasm` yasaydi; toʻliqligini skriptlar/tekshir.mjs royxat.json boʻyicha tekshiradi.
const oyinFayllari = import.meta.glob('../../dizayn/oyinlar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

/** Oʻyin qadamining rasm kaliti (n — 0 dan): «a_burun-2». Qadam rasmi yoʻq kundalik ishda undefined. */
export function qadamKaliti(oyin: string, n: number): string | undefined {
  const nom = `${oyin}-${n + 1}`
  return `../../dizayn/oyinlar/${nom}.svg` in oyinFayllari ? nom : undefined
}

/** Oʻyin qadamining rasmi; qadam rasmi yoʻq boʻlsa polapon va oʻyinning narsasi. */
export function qadamRasmi(oyin: { id: string; rasm?: string }, n: number): string | undefined {
  return qadamKaliti(oyin.id, n) ?? (oyin.rasm ? `narsa:${oyin.rasm}` : undefined)
}

/** odamli: rasmda ona yoki bola bor, ular profilda tanlangan koʻrinishda chiqadi (qahramon.ts). */
export type KattaRasmTuri = { tur: 'bosh' | 'qadam'; nom: string; src: string; odamli: boolean } | { tur: 'sahna'; sahna: Sahna }

/** kontent/bosh-rasmlar.json kaliti → rasm. Kalit yoʻq yoki topilmasa polapon yolgʻiz chiqadi. */
export function kattaRasm(kalit: string | undefined): KattaRasmTuri {
  const [, tur, nom] = kalit?.match(/^(?:(bosh|narsa):)?(.+)$/) ?? []
  if (nom && tur === 'bosh') return { tur: 'bosh', nom, src: boshFayli(nom), odamli: !nom.startsWith('polapon') }
  const src = nom && !tur ? oyinFayllari[`../../dizayn/oyinlar/${nom}.svg`] : undefined
  if (nom && src) return { tur: 'qadam', nom, src, odamli: true }
  return { tur: 'sahna', sahna: narsaliSahna(tur === 'narsa' ? nom : undefined) }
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

/** Polapon yolgʻiz: kirish ekrani va narsasiz varaqlar. */
function yolgizPolapon(): Sahna {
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
