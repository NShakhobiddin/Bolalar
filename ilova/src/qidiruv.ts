// «Savol» qidiruvi (TZ 5.4, S5): qurilmaning oʻzida, AI siz.

import type { Tashvish } from './kontent'

/** Apostrof turlari (oʻ, o', o‘) va harf katta-kichikligi farq qilmasin. */
export function tenglashtir(matn: string): string {
  return matn
    .toLowerCase()
    .replace(/['’‘`ʻʼ´]/g, '')
    .replace(/ё/g, 'е')
    .replace(/[^\p{L}\p{N}]+/gu, ' ')
    .trim()
}

/**
 * Tashvish shu yoshdagi bola uchun qanday koʻrinadi: `yosh_boyicha` dagi oxirgi mos
 * yozuv rang, holat va javobni almashtiradi (masalan, 12 oyda odatiy, 15 oyda shifokorga).
 */
export function yoshdaKorinishi(t: Tashvish, oy: number): Tashvish {
  const mos = (t.yosh_boyicha ?? []).filter((b) => b.dan <= oy).at(-1)
  if (!mos) return t
  return { ...t, rang: mos.rang, holat_matni: mos.holat_matni, javob: mos.javob ?? t.javob }
}

/** Yoshga mos tashvishlar: yosh oraligʻi bola yosh nuqtasini qamraydi (S2). */
export function yoshgaMos(tashvishlar: Tashvish[], oy: number): Tashvish[] {
  return tashvishlar.filter((t) => t.yosh[0] <= oy && oy <= t.yosh[1])
}

/**
 * Soʻrov soʻzlarining har biri yorliq, sinonim yoki bazadagi nomda uchrasa, tashvish topiladi.
 * Yorliqdagi moslik oldinda turadi.
 */
export function qidir(tashvishlar: Tashvish[], sorov: string): Tashvish[] {
  const sozlar = tenglashtir(sorov).split(' ').filter(Boolean)
  if (sozlar.length === 0) return []
  const natija: { t: Tashvish; ball: number }[] = []
  for (const t of tashvishlar) {
    const yorliq = tenglashtir(t.yorliq)
    const qolgan = tenglashtir([t.nomi, ...t.sinonimlar].join(' '))
    let ball = 0
    let hammasi = true
    for (const soz of sozlar) {
      if (yorliq.includes(soz)) ball += 2
      else if (qolgan.includes(soz)) ball += 1
      else {
        hammasi = false
        break
      }
    }
    if (hammasi) natija.push({ t, ball })
  }
  return natija.sort((a, b) => b.ball - a.ball || a.t.tartib - b.t.tartib).map((n) => n.t)
}
