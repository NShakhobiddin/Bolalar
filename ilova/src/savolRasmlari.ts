// «Savol» rasmlari: tashvish yuzlari (dizayn/yuzlar, `python3 -m skriptlar.bosh_rasm` yasaydi).
// Alohida boʻlak: faqat «Savol» ochilganda yuklanadi.

const yuzlar = import.meta.glob('../../dizayn/yuzlar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>

/** Tashvish yuzi, kaliti tashvish id si. Hammasida bor: skriptlar/tekshir.mjs tekshiradi. */
export function tashvishYuzi(id: string): string | undefined {
  return yuzlar[`../../dizayn/yuzlar/${id}.svg`]
}
