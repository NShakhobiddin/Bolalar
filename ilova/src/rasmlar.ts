// Varaq rasmlari dizayn/belgilar dagi SVG qismlardan yigʻiladi:
// polapon, bitta narsa, bir-ikki uchqun, ostida soya (docs/dizayn.md).
// Koordinatalar 330 x 290 maydonda, dizayn/namuna-html/bugun.html bilan bir xil.
//
// Qaysi varaqqa qaysi narsa chizilishi hozircha shu yerda belgilanadi.
// 80 karta uchun usul hali hal qilinmagan: docs/ochiq-savollar.md, 5-savol.

import polapon from '../../dizayn/belgilar/polapon-vaqtinchalik.svg'
import ayiqcha from '../../dizayn/belgilar/ayiqcha.svg'
import bulutJahl from '../../dizayn/belgilar/bulut-jahl.svg'
import topcha from '../../dizayn/belgilar/qahramon-topcha-tana.svg'
import kubik from '../../dizayn/belgilar/qahramon-kubik-aql.svg'
import yurakcha from '../../dizayn/belgilar/qahramon-yurakcha-qalb.svg'
import egizaklar from '../../dizayn/belgilar/qahramon-egizaklar-jamiyat.svg'
import uycha from '../../dizayn/belgilar/qahramon-uycha-muhit.svg'
import type { Soha, VaraqTuri } from './kontent'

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

const QAHRAMONLAR: Record<Soha, string> = {
  tana: topcha,
  aql: kubik,
  qalb: yurakcha,
  jamiyat: egizaklar,
  muhit: uycha,
}

/** Polapon chapda, yonida soha qahramoni. «Nima boʻlyapti» varagʻi uchun. */
function polaponVaQahramon(soha: Soha): Sahna {
  return {
    soya: { rx: 120, ry: 19 },
    belgilar: [
      { src: polapon, x: 20, y: 78, w: 180, h: 180 },
      { src: QAHRAMONLAR[soha], x: 196, y: 120, w: 120, h: 120 },
    ],
    uchqunlar: [
      { x: 214, y: 84, kattalik: 1.4 },
      { x: 292, y: 104, kattalik: 1 },
      { x: 36, y: 70, kattalik: 1 },
    ],
  }
}

/** Polapon yolgʻiz, oʻrtada. Maxsus rasm belgilanmagan varaqlar uchun. */
function yolgizPolapon(): Sahna {
  return {
    soya: { rx: 100, ry: 16 },
    belgilar: [{ src: polapon, x: 75, y: 84, w: 180, h: 180 }],
    uchqunlar: [
      { x: 60, y: 86, kattalik: 1.1 },
      { x: 268, y: 70, kattalik: 1.2 },
    ],
  }
}

/** Karta va varaq turi boʻyicha tanlangan rasmlar. */
const MAXSUS: Record<string, Partial<Record<VaraqTuri, Sahna>>> = {
  '24oy_qalb': {
    // «Ayiqcha yiqilsa, birga silab qoʻying» mashgʻuloti.
    sinab_koring: {
      soya: { rx: 120, ry: 19 },
      belgilar: [
        { src: polapon, x: 14, y: 78, w: 180, h: 180 },
        { src: ayiqcha, x: 196, y: 124, w: 116, h: 145 },
      ],
      uchqunlar: [
        { x: 182, y: 96, kattalik: 1.2 },
        { x: 300, y: 140, kattalik: 1 },
      ],
    },
    // «Jahl qilishi yomon tarbiya emas» afsonasi.
    xavotir_olmang: {
      soya: { rx: 100, ry: 16 },
      belgilar: [
        { src: polapon, x: 75, y: 84, w: 180, h: 180 },
        { src: bulutJahl, x: 196, y: 10, w: 100, h: 95 },
      ],
      uchqunlar: [{ x: 60, y: 86, kattalik: 1.1 }],
    },
  },
}

export function sahnaniTop(kartaId: string, soha: Soha, tur: VaraqTuri): Sahna {
  const maxsus = MAXSUS[kartaId]?.[tur]
  if (maxsus) return maxsus
  return tur === 'nima_bolyapti' ? polaponVaQahramon(soha) : yolgizPolapon()
}
