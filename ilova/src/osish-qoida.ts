// «Oʻsish» natija qoidasi (TZ 5.5: O4, O5, O6). Bazadagi `svetofor` shartlaridan olingan,
// mutaxassis tasdiqlashi kerak. Sof funksiyalar.
//
// - qizil: «Shulardan biri bormi?» savoliga «Ha» (orqaga ketish yoki bazadagi qizil belgilar),
//   yoki «Hali yoʻq» boʻlgan sohada oldingi nuqta koʻnikmalaridan ham «Hali yoʻq» bor;
// - sariq: kamida bitta «Hali yoʻq»;
// - yashil: hammasi «Ha».
// Natija faqat hamma savolga javob berilgach chiqadi. Tashxis qoʻyilmaydi.

import { SAVOL_SOHALARI, type Rang, type SavolSohasi, type YoshPaketi } from './kontent'

/** 1: «Ha», 0: «Hali yoʻq». */
export type Javob = 0 | 1

export interface OsishJavoblari {
  /** Hozirgi nuqta: «<soha>.<tartib>» → javob. */
  joriy: Record<string, Javob>
  /** Oldingi nuqta savollari (faqat kerak boʻlganda soʻraladi). */
  oldingi: Record<string, Javob>
  /** «Shulardan biri bormi?»: 1 bor, 0 yoʻq, null javob berilmagan. */
  belgi: Javob | null
}

export const BOSH_JAVOBLAR: OsishJavoblari = { joriy: {}, oldingi: {}, belgi: null }

export interface OsishSavoli {
  kalit: string
  soha: SavolSohasi
  matn: string
}

export function joriySavollar(paket: YoshPaketi): OsishSavoli[] {
  return SAVOL_SOHALARI.flatMap((soha) =>
    paket.sohalar[soha].konikmalar.flatMap((k, i) =>
      k.savol ? [{ kalit: `${soha}.${i}`, soha, matn: k.savol }] : [],
    ),
  )
}

/** Hozirgi nuqtada «Hali yoʻq» belgilangan sohalar. */
function haliYoqSohalar(paket: YoshPaketi, javoblar: OsishJavoblari): SavolSohasi[] {
  return SAVOL_SOHALARI.filter((soha) =>
    paket.sohalar[soha].konikmalar.some((_, i) => javoblar.joriy[`${soha}.${i}`] === 0),
  )
}

/**
 * Oldingi nuqta savollari: faqat «Hali yoʻq» bor sohalar uchun va bazadagi qizil shart
 * «oldingi yosh koʻnikmalari ham yoʻq» degan boʻlsa (2–60 oy).
 */
export function oldingiSavollar(paket: YoshPaketi, javoblar: OsishJavoblari): OsishSavoli[] {
  const oldingi = paket.oldingi
  if (!oldingi) return []
  return haliYoqSohalar(paket, javoblar)
    .filter((soha) => paket.sohalar[soha].qizil.standart)
    .flatMap((soha) =>
      (oldingi.savollar[soha] ?? []).map((matn, i) => ({ kalit: `${soha}.${i}`, soha, matn })),
    )
}

/** «Shulardan biri bormi?» roʻyxati: orqaga ketish va bazadagi qizil belgilar (takrorsiz). */
export function qizilBelgilar(paket: YoshPaketi): { orqaga: boolean; belgilar: string[] } {
  const belgilar: string[] = []
  let orqaga = false
  for (const soha of SAVOL_SOHALARI) {
    const q = paket.sohalar[soha].qizil
    if (q.standart) orqaga = true
    for (const b of q.belgilar) if (!belgilar.includes(b)) belgilar.push(b)
  }
  return { orqaga, belgilar }
}

export interface OsishHolati {
  jami: number
  javobBerilgan: number
  /** Hamma savolga javob berilgan: natija koʻrsatiladi (O4). */
  tayyor: boolean
  rang: Rang | null
  /** Natija matnlari (takrorsiz), bazadagi `svetofor.<rang>.harakat` dan qisqartirilgan. */
  matnlar: string[]
  /** «Hali yoʻq» deb belgilangan koʻnikmalar. */
  haliYoq: OsishSavoli[]
}

function takrorsiz(royxat: string[]): string[] {
  return [...new Set(royxat)]
}

export function osishHolati(paket: YoshPaketi, javoblar: OsishJavoblari): OsishHolati {
  const joriy = joriySavollar(paket)
  const oldingi = oldingiSavollar(paket, javoblar)
  const jami = joriy.length + oldingi.length + 1
  const javobBerilgan =
    joriy.filter((s) => javoblar.joriy[s.kalit] != null).length +
    oldingi.filter((s) => javoblar.oldingi[s.kalit] != null).length +
    (javoblar.belgi != null ? 1 : 0)
  const haliYoq = joriy.filter((s) => javoblar.joriy[s.kalit] === 0)
  const tayyor = javobBerilgan === jami
  if (!tayyor) return { jami, javobBerilgan, tayyor, rang: null, matnlar: [], haliYoq }

  const sohaliMatnlar = (rang: Rang, sohalar: readonly SavolSohasi[]) =>
    takrorsiz(sohalar.map((s) => paket.sohalar[s].natija[rang]))
  const konikmali = SAVOL_SOHALARI.filter((s) => paket.sohalar[s].konikmalar.length > 0)

  const oldingidaYoq = takrorsiz(oldingi.filter((s) => javoblar.oldingi[s.kalit] === 0).map((s) => s.soha)) as SavolSohasi[]
  if (javoblar.belgi === 1 || oldingidaYoq.length > 0) {
    const sohalar = javoblar.belgi === 1 ? konikmali : oldingidaYoq
    return { jami, javobBerilgan, tayyor, rang: 'qizil', matnlar: sohaliMatnlar('qizil', sohalar), haliYoq }
  }
  if (haliYoq.length > 0) {
    const sohalar = takrorsiz(haliYoq.map((s) => s.soha)) as SavolSohasi[]
    return { jami, javobBerilgan, tayyor, rang: 'sariq', matnlar: sohaliMatnlar('sariq', sohalar), haliYoq }
  }
  return { jami, javobBerilgan, tayyor, rang: 'yashil', matnlar: sohaliMatnlar('yashil', konikmali), haliYoq }
}

/** Javob oʻzgarganda: endi soʻralmaydigan oldingi nuqta javoblari tozalanadi. */
export function javobniQoy(
  paket: YoshPaketi,
  javoblar: OsishJavoblari,
  qism: 'joriy' | 'oldingi',
  kalit: string,
  javob: Javob,
): OsishJavoblari {
  const yangi: OsishJavoblari = { ...javoblar, [qism]: { ...javoblar[qism], [kalit]: javob } }
  const kerakli = new Set(oldingiSavollar(paket, yangi).map((s) => s.kalit))
  yangi.oldingi = Object.fromEntries(Object.entries(yangi.oldingi).filter(([k]) => kerakli.has(k)))
  return yangi
}
