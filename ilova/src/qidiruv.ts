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
export function yoshdaKorinishi(t: Tashvish, oy: number, kun = 0): Tashvish {
  const oxirgi = (r: Tashvish['yosh_boyicha'], n: number) => r?.filter((b) => b.dan <= n).at(-1)
  const mos = (oy <= t.yosh[1] && oxirgi(t.kun_boyicha, kun)) || oxirgi(t.yosh_boyicha, oy)
  if (!mos) return t
  return { ...t, rang: mos.rang, holat_matni: mos.holat_matni, javob: mos.javob ?? t.javob }
}

/** Yoshga mos tashvishlar: yosh oraligʻi bola yosh nuqtasini qamraydi (S2). */
export function yoshgaMos(tashvishlar: Tashvish[], oy: number): Tashvish[] {
  return tashvishlar.filter((t) => t.yosh[0] <= oy && oy <= t.yosh[1])
}

/** «Odatiy» javob faqat oʻz yoshida toʻgʻri: 2 yoshli bola onasi chaqaloq kartasidan yashil olmasin. */
export function boshqaYosh(t: Tashvish, oy: number): boolean {
  return yoshdaKorinishi(t, oy).rang === 'yashil' && (oy < t.yosh[0] || oy > t.yosh[1])
}

/** «a; b; c» — ona oʻqiydigan qisqa satrlar. */
export function satrlar(matn: string): string[] {
  return matn.split(/;\s*/).map((s) => s[0].toUpperCase() + s.slice(1))
}

/**
 * Qidiruv natijasida bola yoshiga mos tashvishlar oldinda, har guruh ichida tartib oʻzgarmaydi.
 * «Isitma» deb yozgan chaqaloq onasi avval qizil «3 oygacha isitma»ni koʻrsin (S5).
 */
export function yoshiOldin(topilgan: Tashvish[], oy: number): Tashvish[] {
  const mos = yoshgaMos(topilgan, oy)
  return [...mos, ...topilgan.filter((t) => !mos.includes(t))]
}

/** Ruscha soʻz oxirlari, uzunidan qisqasiga. */
const RUS_OXIRLARI = [
  'иями', 'ями', 'ами', 'ого', 'его', 'ому', 'ему', 'ыми', 'ими', 'ешь', 'ишь', 'ет', 'ит', 'ут', 'ют', 'ат', 'ят',
  'ая', 'яя', 'ое', 'ее', 'ые', 'ие', 'ый', 'ий', 'ой', 'ей', 'ом', 'ем', 'ах', 'ях', 'ов', 'ев',
  'ь', 'а', 'я', 'о', 'е', 'ы', 'и', 'у', 'ю', 'й',
]

/**
 * Ruscha soʻrov soʻzining oʻzagi: «температуры» → «температур», «просыпается» → «просыпа».
 * Sinonimlarda soʻz boshqa qoʻshimcha bilan yozilgan boʻlsa ham topilsin. Faqat kirill soʻzga,
 * oʻzak kamida 4 harf qoladi. Oʻzbekcha soʻz oʻzgarmaydi.
 */
export function ruschaOzak(soz: string): string {
  if (!/^[а-я]+$/.test(soz) || soz.length < 5) return soz
  let ozak = soz.replace(/(ся|сь)$/, '')
  const oxir = RUS_OXIRLARI.find((o) => ozak.endsWith(o) && ozak.length - o.length >= 4)
  if (oxir) ozak = ozak.slice(0, -oxir.length)
  return ozak
}

/** Qidiruvda topiladigan yozuv: tashvish yoki metod. */
interface Qidiriladigan {
  yorliq: string
  nomi: string
  sinonimlar: string[]
  tartib: number
}

/**
 * Soʻrov soʻzlarining har biri yorliq, sinonim yoki bazadagi nomda uchrasa, yozuv topiladi.
 * Yorliqdagi moslik oldinda turadi. `sozBoshidan`: faqat soʻz boshidan solishtiriladi; metodlar
 * uchun, chunki «очки» soʻrovi «карточки» orqali metodga emas, faqat tashvishga olib borsin.
 */
export function qidir<T extends Qidiriladigan>(yozuvlar: T[], sorov: string, sozBoshidan = false): T[] {
  const sozlar = tenglashtir(sorov).split(' ').filter(Boolean).map(ruschaOzak)
  if (sozlar.length === 0) return []
  const bor = (matn: string, soz: string) => {
    // «не говорит» soʻrovi «говорит неправду» ga tushmasin: «не» faqat alohida soʻz.
    if (soz === 'не') return ` ${matn} `.includes(' не ')
    return sozBoshidan ? ` ${matn}`.includes(` ${soz}`) : matn.includes(soz)
  }
  const butun = tenglashtir(sorov)
  const natija: { t: T; ball: number }[] = []
  for (const t of yozuvlar) {
    const yorliq = tenglashtir(t.yorliq)
    const qolgan = tenglashtir([t.nomi, ...t.sinonimlar].join(' '))
    let ball = 0
    let hammasi = true
    for (const soz of sozlar) {
      if (bor(yorliq, soz)) ball += 2
      else if (bor(qolgan, soz)) ball += 1
      else {
        hammasi = false
        break
      }
    }
    // Soʻrov yorliq yoki sinonimning oʻzi boʻlsa, oldinga: «упал» avval yiqilish, keyin «Упало настроение».
    if ([t.yorliq, ...t.sinonimlar].some((x) => tenglashtir(x) === butun)) ball += 2
    if (hammasi) natija.push({ t, ball })
  }
  return natija.sort((a, b) => b.ball - a.ball || a.t.tartib - b.t.tartib).map((n) => n.t)
}
