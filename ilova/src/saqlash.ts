// Bola maʼlumoti va javoblar Telegram CloudStorage da saqlanadi (TZ 7.2): bizning serverga bormaydi.
// Qurilma xotirasi (localStorage) nusxa sifatida ishlatiladi: ilova darhol ochiladi,
// CloudStorage boʻlmasa (brauzer, eski Telegram) esa yagona joy boʻlib qoladi.

import type { Jins, Rang, Til } from './kontent'
import type { OsishJavoblari } from './osish-qoida'
import type { Korinish } from './qahramon'
import { telegram } from './telegram'

export interface Profil {
  v: 1
  /** Ixtiyoriy, 30 belgigacha. */
  ism: string
  /** YYYY-MM-DD */
  tugilgan: string
  /** Ixtiyoriy: oʻlchamlar jadvali va oʻyin rasmlaridagi bola uchun. */
  jins?: Jins
  /** Ixtiyoriy: oʻyin rasmlaridagi qahramonlar koʻrinishi. */
  korinish?: Korinish
  til: Til
  /** Ogohlantirish koʻrilgan (F2). */
  ogoh: boolean
  /** Oxirgi oʻzgarish vaqti (ISO): ikki qurilmadan yangirogʻi olinadi. */
  yangilangan: string
}

export interface OsishYozuvi extends OsishJavoblari {
  v: 1
  yangilangan: string
  /** Oxirgi natija va sanasi (O8). */
  natija?: { rang: Rang; sana: string }
}

const OLD = 'polapon:'
const KUTISH_MS = 4000

const xotira = new Map<string, string>()

function mahalliyOqi(kalit: string): string | null {
  try {
    return window.localStorage.getItem(OLD + kalit)
  } catch {
    return xotira.get(kalit) ?? null
  }
}

function mahalliyYoz(kalit: string, qiymat: string | null): void {
  try {
    if (qiymat === null) window.localStorage.removeItem(OLD + kalit)
    else window.localStorage.setItem(OLD + kalit, qiymat)
  } catch {
    if (qiymat === null) xotira.delete(kalit)
    else xotira.set(kalit, qiymat)
  }
}

function mahalliyKalitlar(): string[] {
  try {
    return Object.keys(window.localStorage).filter((k) => k.startsWith(OLD)).map((k) => k.slice(OLD.length))
  } catch {
    return [...xotira.keys()]
  }
}

function vaqtBilan<T>(ish: (hal: (q: T) => void, rad: (x: unknown) => void) => void): Promise<T> {
  return new Promise<T>((hal, rad) => {
    const taymer = window.setTimeout(() => rad(new Error('CloudStorage javob bermadi')), KUTISH_MS)
    const tugat = <A>(f: (a: A) => void) => (a: A) => {
      window.clearTimeout(taymer)
      f(a)
    }
    try {
      ish(tugat(hal), tugat(rad))
    } catch (xato) {
      tugat(rad)(xato)
    }
  })
}

function bulutdanOqi(kalit: string): Promise<string | null> {
  const bulut = telegram.bulut()
  if (!bulut) return Promise.resolve(null)
  return vaqtBilan<string | null>((hal, rad) =>
    bulut.getItem(kalit, (xato, qiymat) => (xato ? rad(xato) : hal(qiymat ? qiymat : null))),
  )
}

function bulutgaYoz(kalit: string, qiymat: string): Promise<void> {
  const bulut = telegram.bulut()
  if (!bulut) return Promise.resolve()
  return vaqtBilan<void>((hal, rad) => bulut.setItem(kalit, qiymat, (xato) => (xato ? rad(xato) : hal())))
}

function jsonOqi<T extends { v: number }>(matn: string | null): T | null {
  if (!matn) return null
  try {
    const q = JSON.parse(matn) as T
    return q && typeof q === 'object' && q.v === 1 ? q : null
  } catch {
    return null
  }
}

function yangirogi<T extends { yangilangan: string }>(a: T | null, b: T | null): T | null {
  if (!a) return b
  if (!b) return a
  return b.yangilangan > a.yangilangan ? b : a
}

async function oqi<T extends { v: number; yangilangan: string }>(kalit: string): Promise<T | null> {
  const mahalliy = jsonOqi<T>(mahalliyOqi(kalit))
  try {
    const bulut = jsonOqi<T>(await bulutdanOqi(kalit))
    const tanlangan = yangirogi(mahalliy, bulut)
    if (tanlangan && tanlangan !== mahalliy) mahalliyYoz(kalit, JSON.stringify(tanlangan))
    return tanlangan
  } catch {
    return mahalliy
  }
}

async function yoz(kalit: string, qiymat: object): Promise<void> {
  const matn = JSON.stringify(qiymat)
  mahalliyYoz(kalit, matn)
  try {
    await bulutgaYoz(kalit, matn)
  } catch (xato) {
    // Qurilmadagi nusxa saqlangan; bulutga keyingi yozishda qayta urinadi.
    if (import.meta.env.DEV) console.warn('CloudStorage:', xato)
  }
}

const osishKaliti = (oy: number) => `osish_${oy}`

export const saqlash = {
  /** Maʼlumot Telegram bulutida saqlanadimi (aks holda faqat shu qurilmada). */
  bulutda: (): boolean => telegram.bulut() !== null,

  /** Qurilmadagi nusxa: kutmasdan, birinchi chizish uchun. */
  profilTez: (): Profil | null => jsonOqi<Profil>(mahalliyOqi('profil')),
  profil: (): Promise<Profil | null> => oqi<Profil>('profil'),
  profilniYoz: (p: Omit<Profil, 'v' | 'yangilangan'>): Promise<Profil> => {
    const toliq: Profil = { ...p, v: 1, yangilangan: new Date().toISOString() }
    return yoz('profil', toliq).then(() => toliq)
  },

  /**
   * Bot tili (eslatma, menyu tugmasi) ilovada tanlangani bilan bir xil boʻlsin. Aytilgan til eslab
   * qolinadi: keyin botda /til bilan boshqasi tanlansa, ilova uni bosib ketmaydi.
   */
  async botgaTil(til: Til): Promise<void> {
    if (!telegram.serverBor() || mahalliyOqi('bot_til') === til) return
    try {
      const { bor } = await telegram.server<{ bor: boolean }>('til', { til })
      if (bor) mahalliyYoz('bot_til', til)
    } catch {
      // Keyingi ochilishda qayta aytiladi.
    }
  },

  osishTez: (oy: number): OsishYozuvi | null => jsonOqi<OsishYozuvi>(mahalliyOqi(osishKaliti(oy))),
  osish: (oy: number): Promise<OsishYozuvi | null> => oqi<OsishYozuvi>(osishKaliti(oy)),
  osishniYoz: (oy: number, y: Omit<OsishYozuvi, 'v' | 'yangilangan'>): Promise<void> =>
    yoz(osishKaliti(oy), { ...y, v: 1, yangilangan: new Date().toISOString() }),

  /**
   * F5: profil va barcha javoblar oʻchadi. Avval bulutdan: u yerda qolsa, keyingi ochilishda
   * maʼlumot qaytib kelardi. Bulut javob bermasa xato qaytadi va qurilmadagi nusxa ham joyida turadi.
   */
  async hammasiniOchir(): Promise<void> {
    const bulut = telegram.bulut()
    if (bulut) {
      const kalitlar = await vaqtBilan<string[]>((hal, rad) =>
        bulut.getKeys((xato, royxat) => (xato ? rad(xato) : hal(royxat ?? []))),
      )
      if (kalitlar.length > 0) {
        await vaqtBilan<void>((hal, rad) => bulut.removeItems(kalitlar, (xato) => (xato ? rad(xato) : hal())))
      }
    }
    for (const k of mahalliyKalitlar()) mahalliyYoz(k, null)
  },
}
