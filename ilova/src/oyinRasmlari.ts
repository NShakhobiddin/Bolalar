// Oʻyin qadamlarining harakatli rasmlari: dizayn/oyinlar/<oʻyin>-<qadam>.svg.
// `python3 -m skriptlar.oyin_rasm` yasaydi; toʻliqligini skriptlar/tekshir.mjs royxat.json boʻyicha tekshiradi.
// Alohida boʻlak: 500 dan ortiq manzil asosiy yigʻmani 6 KB ogʻirlashtirardi, kontent bilan birga yuklanadi.

export const oyinFayllari = import.meta.glob('../../dizayn/oyinlar/*.svg', {
  eager: true,
  query: '?url',
  import: 'default',
}) as Record<string, string>
