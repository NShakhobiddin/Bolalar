// «Savol» rasmlari: tashvish yuzlari (dizayn/yuzlar, `python3 -m skriptlar.bosh_rasm` yasaydi) va
// roʻyxat belgilari (dizayn/belgilar/savol-*). Alohida boʻlak: faqat «Savol» ochilganda yuklanadi.

const yuzlar = import.meta.glob('../../dizayn/yuzlar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

const belgilar = import.meta.glob('../../dizayn/belgilar/savol-*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

/** Tashvish yuzi, kaliti tashvish id si. Bosh roʻyxatga chiqadigan tashvishlarda bor. */
export function tashvishYuzi(id: string): string | undefined {
  return yuzlar[`../../dizayn/yuzlar/${id}.svg`]
}

/** «Hammasi» va qidiruvdagi belgi (24 x 24 chiziqli). Topilmasa umumiy belgi chiziladi. */
export function savolBelgisi(kalit: string): string | undefined {
  return belgilar[`../../dizayn/belgilar/savol-${kalit}.svg`]
}
