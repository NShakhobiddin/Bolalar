// Oʻzbek lotin yozuvi qoidalari (CLAUDE.md):
// oʻ va gʻ uchun ʻ (U+02BB), tutuq belgisi uchun ʼ (U+02BC), qoʻshtirnoq « ».
// Bilim bazasida oddiy apostrof (') va aralash qoʻshtirnoqlar ishlatilgan,
// ekranga chiqarishdan oldin shu funksiya bilan toʻgʻrilanadi (TZ 6.4).

const OKINA = 'ʻ'
const TUTUQ = 'ʼ'
const APOSTROFLAR = /['’‘`ʻʼ]/g

/** Bazadagi matnni ekran yozuviga keltiradi. Maʼno va raqamlarga tegmaydi. */
export function lotin(matn) {
  if (typeof matn !== 'string') return matn
  let s = matn.replace(APOSTROFLAR, (belgi, i, butun) => {
    const oldin = butun[i - 1] ?? ''
    const keyin = butun[i + 1] ?? ''
    if (!/\p{L}/u.test(oldin)) return belgi === "'" ? "'" : belgi
    if (/[oOgG]/.test(oldin)) return OKINA
    // Soʻz ichida yoki oxirida (qoʻshimcha oldidan): tutuq belgisi.
    if (/\p{L}/u.test(keyin) || keyin === '' || /[\s.,;:!?)»-]/.test(keyin)) return TUTUQ
    return belgi
  })
  // “ ” va „ “ juftlari.
  s = s.replace(/[“„]/g, '«').replace(/”/g, '»')
  // Toʻgʻri qoʻshtirnoq juftlari: birinchisi ochadi, ikkinchisi yopadi.
  let ochiq = false
  s = s.replace(/"/g, () => {
    ochiq = !ochiq
    return ochiq ? '«' : '»'
  })
  return s
}

/** Matn ichidagi barcha satrlarni (obyekt va roʻyxatlar ichida ham) oʻgiradi. */
export function lotinChuqur(qiymat, tegilmaydigan = new Set(['url', 'id', 'asl_matn'])) {
  if (typeof qiymat === 'string') return lotin(qiymat)
  if (Array.isArray(qiymat)) return qiymat.map((x) => lotinChuqur(x, tegilmaydigan))
  if (qiymat && typeof qiymat === 'object') {
    const natija = {}
    for (const [k, v] of Object.entries(qiymat)) {
      natija[k] = tegilmaydigan.has(k) ? v : lotinChuqur(v, tegilmaydigan)
    }
    return natija
  }
  return qiymat
}

/** Soʻzlar soni: tinish belgilari va tire soʻz emas. */
export function sozlarSoni(jumla) {
  return jumla.split(/\s+/).filter((s) => /[\p{L}\p{N}]/u.test(s)).length
}

/** Ekran matnida boʻlmasligi kerak boʻlgan belgilar. Topilganlar roʻyxati qaytadi. */
export function yozuvXatolari(matn, til) {
  const xatolar = []
  if (/['’‘`]/.test(matn)) xatolar.push('oddiy apostrof (ʻ yoki ʼ kerak)')
  if (/["“”„]/.test(matn)) xatolar.push('notoʻgʻri qoʻshtirnoq (« » kerak)')
  if (/\p{Extended_Pictographic}/u.test(matn)) xatolar.push('emoji')
  if (til === 'uz' && /[Ѐ-ӿ]/.test(matn)) xatolar.push('kirill harfi')
  if (til === 'uz' && /[oOgG]ʼ/.test(matn)) xatolar.push('oʻ yoki gʻ da ʼ turibdi (ʻ kerak)')
  if (til === 'uz' && /[^oOgG\s]ʻ/.test(matn)) xatolar.push('ʻ faqat o va g dan keyin keladi')
  if (/\s{2,}/.test(matn) || matn !== matn.trim()) xatolar.push('ortiqcha boʻshliq')
  return xatolar
}

/** Matndagi raqamlar: «2–15» → ['2', '15'], «1,5» → ['1,5'], «38°C» → ['38']. */
export function raqamlar(matn) {
  return (matn.match(/\d+(?:[.,]\d+)?/g) ?? []).map((r) => r.replace('.', ','))
}
