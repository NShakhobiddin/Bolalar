// Ilova matnlari faqat ../kontent dagi JSON fayllardan olinadi.
// Bu fayl ularni yuklaydi va shaklini tekshiradi: xato kontent jim oʻtib ketmasin.

import yoshlarJson from '../../kontent/yoshlar.json'
import namunaBugun from '../../kontent/namuna_bugun_24oy_qalb.json'

export const SOHALAR = ['tana', 'aql', 'qalb', 'jamiyat', 'muhit'] as const
export type Soha = (typeof SOHALAR)[number]

/** «Bugun» kartasidagi varaqlar, ekranda shu tartibda chiqadi. */
export const VARAQ_TARTIBI = ['nima_bolyapti', 'sinab_koring', 'xavotir_olmang'] as const
export type VaraqTuri = (typeof VARAQ_TARTIBI)[number]

export type Holat = 'qoralama' | 'tekshirilgan'

export interface Varaq {
  tur: VaraqTuri
  yorliq: string
  matn: string
  izoh: string
  /** Matn bilim bazasining qaysi maydonidan olingani. */
  manba_maydon: string
}

export interface BugunKartasi {
  id: string
  yosh_oy: number
  qita: Soha
  holat: Holat
  varaqlar: Varaq[]
}

export interface Yosh {
  oy: number
  nom: string
}

/** Asosiy jumla uchun chegara (CLAUDE.md: ekranda 15 soʻzgacha). */
const ENG_KOP_SOZ = 15

class KontentXatosi extends Error {
  constructor(joy: string, sabab: string) {
    super(`Kontent xatosi (${joy}): ${sabab}`)
    this.name = 'KontentXatosi'
  }
}

function obyekt(x: unknown, joy: string): Record<string, unknown> {
  if (typeof x !== 'object' || x === null || Array.isArray(x)) {
    throw new KontentXatosi(joy, 'obyekt kutilgan')
  }
  return x as Record<string, unknown>
}

function matn(x: unknown, joy: string): string {
  if (typeof x !== 'string' || x.trim() === '') {
    throw new KontentXatosi(joy, 'boʻsh boʻlmagan matn kutilgan')
  }
  return x
}

function son(x: unknown, joy: string): number {
  if (typeof x !== 'number' || !Number.isFinite(x)) {
    throw new KontentXatosi(joy, 'son kutilgan')
  }
  return x
}

function tanlov<T extends string>(x: unknown, variantlar: readonly T[], joy: string): T {
  if (typeof x !== 'string' || !variantlar.includes(x as T)) {
    throw new KontentXatosi(joy, `${variantlar.join(', ')} dan biri kutilgan`)
  }
  return x as T
}

export function sozlarSoni(jumla: string): number {
  return jumla.split(/\s+/).filter(Boolean).length
}

/**
 * Oddiy apostrof (') ekranga chiqmasligi kerak: oʻ, gʻ uchun ʻ (U+02BB),
 * tutuq uchun ʼ (U+02BC) ishlatiladi.
 */
export function oddiyApostrofBormi(jumla: string): boolean {
  return /['`’‘]/.test(jumla)
}

/** Ishlab chiqishda ogohlantiradi, ilovani toʻxtatmaydi. */
function sifatniTekshir(v: Varaq, joy: string): void {
  if (!import.meta.env.DEV) return
  const soz = sozlarSoni(v.matn)
  if (soz > ENG_KOP_SOZ) {
    console.warn(`${joy}: asosiy jumla ${soz} soʻz, chegara ${ENG_KOP_SOZ}.`)
  }
  for (const [nom, qiymat] of [['yorliq', v.yorliq], ['matn', v.matn], ['izoh', v.izoh]] as const) {
    if (oddiyApostrofBormi(qiymat)) {
      console.warn(`${joy}.${nom}: oddiy apostrof bor, ʻ yoki ʼ boʻlishi kerak.`)
    }
  }
}

export function bugunKartasiniTekshir(x: unknown): BugunKartasi {
  const k = obyekt(x, 'karta')
  const id = matn(k.id, 'karta.id')
  const varaqlarXom = k.varaqlar
  if (!Array.isArray(varaqlarXom) || varaqlarXom.length !== VARAQ_TARTIBI.length) {
    throw new KontentXatosi(`${id}.varaqlar`, `${VARAQ_TARTIBI.length} ta varaq kutilgan`)
  }
  const varaqlar = varaqlarXom.map((xom, i): Varaq => {
    const joy = `${id}.varaqlar[${i}]`
    const v = obyekt(xom, joy)
    const tur = tanlov(v.tur, VARAQ_TARTIBI, `${joy}.tur`)
    if (tur !== VARAQ_TARTIBI[i]) {
      throw new KontentXatosi(`${joy}.tur`, `bu oʻrinda «${VARAQ_TARTIBI[i]}» kutilgan`)
    }
    const varaq: Varaq = {
      tur,
      yorliq: matn(v.yorliq, `${joy}.yorliq`),
      matn: matn(v.matn, `${joy}.matn`),
      izoh: matn(v.izoh, `${joy}.izoh`),
      manba_maydon: matn(v.manba_maydon, `${joy}.manba_maydon`),
    }
    sifatniTekshir(varaq, joy)
    return varaq
  })
  return {
    id,
    yosh_oy: son(k.yosh_oy, `${id}.yosh_oy`),
    qita: tanlov(k.qita, SOHALAR, `${id}.qita`),
    holat: tanlov(k.holat, ['qoralama', 'tekshirilgan'] as const, `${id}.holat`),
    varaqlar,
  }
}

export function yoshlarniTekshir(x: unknown): Yosh[] {
  if (!Array.isArray(x) || x.length === 0) {
    throw new KontentXatosi('yoshlar', 'boʻsh boʻlmagan roʻyxat kutilgan')
  }
  return x.map((xom, i) => {
    const y = obyekt(xom, `yoshlar[${i}]`)
    return { oy: son(y.oy, `yoshlar[${i}].oy`), nom: matn(y.nom, `yoshlar[${i}].nom`) }
  })
}

export const YOSHLAR: Yosh[] = yoshlarniTekshir(yoshlarJson)

export function yoshNomi(oy: number): string {
  const yosh = YOSHLAR.find((y) => y.oy === oy)
  if (!yosh) throw new KontentXatosi('yoshlar', `${oy} oy uchun nom yoʻq`)
  return yosh.nom
}

/**
 * Bugungi karta. 1-bosqichda faqat bitta namuna bor (2 yosh, qalb).
 * Keyin: bola yoshi va kunga qarab tanlanadi.
 */
export function bugungiKarta(): BugunKartasi {
  return bugunKartasiniTekshir(namunaBugun)
}
