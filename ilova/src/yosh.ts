// Yosh hisoblash (TZ 5.2). Sof funksiyalar: test qilish oson boʻlsin.

import type { Tarjima } from './til'

export interface Sana {
  y: number
  /** 1–12 */
  m: number
  d: number
}

const TOSHKENT_SILJISHI_MS = 5 * 60 * 60 * 1000
const KUN_MS = 24 * 60 * 60 * 1000

/**
 * Ilova 0–6 yosh uchun (47-qaror): yangi bola 6 yoshga toʻlmagan boʻlishi kerak (F3).
 * Ilovada oʻsib 6 yoshdan oshgan bola chiqarib yuborilmaydi, 72–96 oylik kontent bazada bor.
 */
export const ENG_KATTA_OY = 71

/** Y1: bugungi sana Toshkent vaqti (UTC+5) bilan. */
export function bugunToshkent(hozir: Date = new Date()): Sana {
  const t = new Date(hozir.getTime() + TOSHKENT_SILJISHI_MS)
  return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate() }
}

export function oydagiKunlar(y: number, m: number): number {
  return new Date(Date.UTC(y, m, 0)).getUTCDate()
}

export function sanaBormi(s: Sana): boolean {
  return (
    Number.isInteger(s.y) && Number.isInteger(s.m) && Number.isInteger(s.d) &&
    s.m >= 1 && s.m <= 12 && s.d >= 1 && s.d <= oydagiKunlar(s.y, s.m)
  )
}

export function sanaMatni(s: Sana): string {
  return `${s.y}-${String(s.m).padStart(2, '0')}-${String(s.d).padStart(2, '0')}`
}

export function sanaOqi(matn: string): Sana | null {
  const mos = /^(\d{4})-(\d{2})-(\d{2})$/.exec(matn)
  if (!mos) return null
  const s = { y: Number(mos[1]), m: Number(mos[2]), d: Number(mos[3]) }
  return sanaBormi(s) ? s : null
}

function kunRaqami(s: Sana): number {
  return Math.round(Date.UTC(s.y, s.m - 1, s.d) / KUN_MS)
}

/** Tugʻilgandan beri oʻtgan kunlar (kunlik karta tanlash uchun, B1). */
export function otganKunlar(tugilgan: Sana, bugun: Sana): number {
  return kunRaqami(bugun) - kunRaqami(tugilgan)
}

/**
 * Y2: toʻliq oylar soni. Tugʻilgan kun shu oyda boʻlmasa (masalan 31-sana),
 * oyning oxirgi kuni olinadi.
 */
export function toliqOylar(tugilgan: Sana, bugun: Sana): number {
  let oylar = (bugun.y - tugilgan.y) * 12 + (bugun.m - tugilgan.m)
  const tugilganKun = Math.min(tugilgan.d, oydagiKunlar(bugun.y, bugun.m))
  if (bugun.d < tugilganKun) oylar -= 1
  return oylar
}

/** Tugʻilgan sanadan `n` oy keyingi kun; bunday sana boʻlmasa, oyning oxirgi kuni (Y2 bilan bir xil). */
function oyQosh(s: Sana, n: number): Sana {
  const jami = s.y * 12 + (s.m - 1) + n
  const y = Math.floor(jami / 12)
  const m = (jami % 12) + 1
  return { y, m, d: Math.min(s.d, oydagiKunlar(y, m)) }
}

/** Bola `n` oylik boʻladigan kun: tugʻilgandan beri oʻtgan kunlarda (Y2 bilan bir xil). */
export function oyBoshi(tugilgan: Sana, n: number): number {
  return otganKunlar(tugilgan, oyQosh(tugilgan, n))
}

export interface Marra {
  /** Navbatdagi marra, oyda: 2 yoshgacha har oy, keyin har tugʻilgan kun. */
  oy: number
  /** Marragacha qolgan kunlar. */
  qoldi: number
  /** Oldingi marradan beri oʻtgan ulush, 0–1. */
  ulush: number
}

/** Bosh ekrandagi «16 oylik boʻlishiga 18 kun qoldi». */
export function keyingiMarra(tugilgan: Sana, bugun: Sana): Marra {
  const oylar = Math.max(0, toliqOylar(tugilgan, bugun))
  const qadam = oylar < 24 ? 1 : 12
  const oldingi = Math.floor(oylar / qadam) * qadam
  const boshi = kunRaqami(oyQosh(tugilgan, oldingi))
  const oxiri = kunRaqami(oyQosh(tugilgan, oldingi + qadam))
  const hozir = kunRaqami(bugun)
  return { oy: oldingi + qadam, qoldi: oxiri - hozir, ulush: (hozir - boshi) / (oxiri - boshi) }
}

/** Kun qismi Toshkent vaqti bilan: salomlashish uchun. */
export function kunQismi(hozir: Date = new Date()): 'tong' | 'kun' | 'kech' {
  const soat = new Date(hozir.getTime() + TOSHKENT_SILJISHI_MS).getUTCHours()
  if (soat >= 5 && soat < 11) return 'tong'
  return soat >= 11 && soat < 18 ? 'kun' : 'kech'
}

/** Y3: bola yoshidan kichik yoki teng eng katta yosh nuqtasi. */
export function yoshNuqtasi(oylar: number, nuqtalar: readonly number[]): number {
  let tanlangan = nuqtalar[0]
  for (const n of nuqtalar) if (n <= oylar) tanlangan = n
  return tanlangan
}

export type SanaXatosi = 'sana' | 'kelajak' | 'katta'

/** F3: sana mavjud, kelajakda emas va bola 6 yoshga toʻlmagan. */
export function tugilganSanaXatosi(s: Sana, bugun: Sana): SanaXatosi | null {
  if (!sanaBormi(s)) return 'sana'
  if (otganKunlar(s, bugun) < 0) return 'kelajak'
  if (toliqOylar(s, bugun) > ENG_KATTA_OY) return 'katta'
  return null
}

/** Bosh ekrandagi yosh: 1 oygacha «12 kunlik», 2 yoshgacha «15 oy 12 kunlik», keyin Y4 boʻyicha. */
export function yoshToliq(tugilgan: Sana, bugun: Sana, t: Tarjima): string {
  const o = Math.max(0, toliqOylar(tugilgan, bugun))
  if (o >= 24) return yoshYozuvi(o, t)
  const k = kunRaqami(bugun) - kunRaqami(oyQosh(tugilgan, o))
  if (o === 0) return k > 0 ? t('yosh.kunlik', { n: k }) : t('yosh.yangi')
  return k > 0 ? t('yosh.oy_kun', { o, k }) : t('yosh.oylik', { n: o })
}

/** Y4: qisqa yosh. 1 yoshgacha «N oy», 1–3 yosh «N yosh M oy», 3 yoshdan «N yosh». */
export function yoshYozuvi(oylar: number, t: Tarjima): string {
  if (oylar < 1) return t('yosh.yangi')
  if (oylar < 12) return t('yosh.oy', { n: oylar })
  const y = Math.floor(oylar / 12)
  const o = oylar % 12
  if (oylar < 36 && o > 0) return t('yosh.yosh_oy', { y, o })
  return t('yosh.yosh', { n: y })
}

/** Dastlabki 3 oyda vazn va boʻy tez oʻzgaradi: JSST jadvali bu davrda hafta boʻyicha olinadi. */
const HAFTALIK_OYLAR = 3
const OXIRGI_HAFTA = 13

/** Oʻlchamlar uchun toʻliq haftalar soni; 3 oydan katta bolada null (oylik jadval). */
export function olchamHaftasi(oylar: number, kun: number): number | null {
  return oylar < HAFTALIK_OYLAR ? Math.min(OXIRGI_HAFTA, Math.floor(kun / 7)) : null
}
