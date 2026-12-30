// Oʻyin rasmlarida odamlar va narsalar egallagan joyni oʻlchaydi: dizayn/oyinlar/qirqim.json.
// «Bugun» bosh ekrani rasmni xona fonisiz va shu joygacha yaqinlashtirib koʻrsatadi (HarakatliRasm.tsx).
// Harakatning toʻliq sikli tezlashtirilib, LAHZA marta oʻlchanadi: koʻtarilgan qoʻl yoki koptok kesilmaydi.
//
//     python3 -m skriptlar.oyin_rasm       avval rasmlar
//     node skriptlar/qirqim.mjs            keyin oʻlchov: hammasi (yarim daqiqacha)
//     node skriptlar/qirqim.mjs j_kuku     faqat shu oʻyin(lar)
//
// Oʻlchov rasmning oʻziga ham yoziladi (data-yaqin); generator keyingi safar uni qirqim.json dan oladi.
//
// Playwright va Chromium kerak (bulut sessiyasida oʻrnatilgan).
import { createRequire } from 'node:module'
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const { chromium } = createRequire(import.meta.url)('playwright')
const PAPKA = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'dizayn', 'oyinlar')
const NATIJA = path.join(PAPKA, 'qirqim.json')
const [ENI, BOYI] = [330, 290]
const HOSHIYA = 6 // tanlanadigan soch va roʻmollar asosiysidan biroz kengroq
const TEPA = 30 // baland soch turmagi rasm chetidan chiqib turadi: tepada shuncha joy ham koʻriladi
const KAMIDA = 200 // bitta kichik odam haddan tashqari kattalashib ketmasin
const [PARALLEL, TOPLAM, LAHZA, ORALIQ] = [4, 34, 22, 260]

const faqat = process.argv.slice(2)
const nomlar = readdirSync(PAPKA)
  .filter((f) => f.endsWith('.svg'))
  .map((f) => f.slice(0, -4))
  .filter((nom) => !faqat.length || faqat.includes(nom.replace(/-\d+$/, '')))
  .sort()

/** Rasm fonsiz, tepasi ochiq; eng uzun harakat sikli LAHZA * ORALIQ ga sigʻadi. */
function tezlat(svg) {
  const HARAKAT = /(animation:\w+ )([\d.]+)s([^;"]*?)(-?[\d.]+)s/g
  const nisbat = (LAHZA * ORALIQ) / 1000 / Math.max(1, ...[...svg.matchAll(HARAKAT)].map((m) => +m[2]))
  return svg
    .replace(/viewBox="[^"]+"/, `viewBox="0 ${-TEPA} ${ENI} ${BOYI + TEPA}"`)
    .replace('</style>', '.fon{display:none}</style>')
    .replace(HARAKAT, (_, bosh, davr, orta, kechikish) => `${bosh}${davr * nisbat}s${orta}${kechikish * nisbat}s`)
}

async function olcha(sahifa, toplam) {
  const rasmlar = toplam.map((nom) => tezlat(readFileSync(path.join(PAPKA, `${nom}.svg`), 'utf8')))
  return sahifa.evaluate(
    async ([matnlar, w, h, lahza, oraliq]) => {
      const bolalar = await Promise.all(
        matnlar.map(async (m) => {
          const i = new Image(w, h)
          i.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(m)
          await i.decode()
          return i
        }),
      )
      document.body.replaceChildren(...bolalar)
      const x = new OffscreenCanvas(w, h).getContext('2d', { willReadFrequently: true })
      const joy = matnlar.map(() => [w, h, 0, 0])
      for (let t = 0; t < lahza; t++) {
        await new Promise((ok) => setTimeout(ok, oraliq))
        bolalar.forEach((i, k) => {
          x.clearRect(0, 0, w, h)
          x.drawImage(i, 0, 0, w, h)
          const d = x.getImageData(0, 0, w, h).data
          const j = joy[k]
          for (let n = 3, p = 0; n < d.length; n += 4, p++) {
            if (d[n] <= 40) continue
            const [px, py] = [p % w, (p / w) | 0]
            if (px < j[0]) j[0] = px
            if (px > j[2]) j[2] = px
            if (py < j[1]) j[1] = py
            if (py > j[3]) j[3] = py
          }
        })
      }
      return joy
    },
    [rasmlar, ENI / 2, (BOYI + TEPA) / 2, LAHZA, ORALIQ],
  )
}

/** Topilgan chetlar → «x y eni boʻyi»: hoshiya bilan, yon va pastdan rasmdan chiqmasdan, kamida KAMIDA. */
function qirqim([x1, y1, x2, y2]) {
  const oraliq = (a, b, chegara) => {
    let [p, q] = [Math.max(0, a * 2 - HOSHIYA), Math.min(chegara, b * 2 + 2 + HOSHIYA)]
    const kam = KAMIDA - (q - p)
    if (kam > 0) {
      p = Math.max(0, Math.min(chegara - KAMIDA, p - kam / 2))
      q = p + KAMIDA
    }
    return [Math.floor(p), Math.ceil(q - Math.floor(p))]
  }
  const [x, w] = oraliq(x1, x2, ENI)
  // Oyoq osti chizigʻi bir xil qolsin: kam joy tepadan toʻldiriladi.
  const pasti = Math.min(BOYI, y2 * 2 + 2 + HOSHIYA - TEPA)
  const y = Math.max(-TEPA, Math.min(y1 * 2 - HOSHIYA - TEPA, pasti - KAMIDA))
  return [x, y, w, pasti - y].join(' ')
}

const brauzer = await chromium.launch()
const natija = faqat.length && existsSync(NATIJA) ? JSON.parse(readFileSync(NATIJA, 'utf8')) : {}
const navbat = Array.from({ length: Math.ceil(nomlar.length / TOPLAM) }, (_, i) => nomlar.slice(i * TOPLAM, (i + 1) * TOPLAM))
await Promise.all(
  Array.from({ length: PARALLEL }, async () => {
    const kontekst = await brauzer.newContext()
    const sahifa = await kontekst.newPage()
    for (let toplam; (toplam = navbat.shift()); ) {
      const joylar = await olcha(sahifa, toplam)
      toplam.forEach((nom, i) => (natija[nom] = qirqim(joylar[i])))
    }
    await kontekst.close()
  }),
)
await brauzer.close()
writeFileSync(NATIJA, JSON.stringify(Object.fromEntries(Object.entries(natija).sort(([a], [b]) => (a < b ? -1 : 1))), null, 1) + '\n')
for (const nom of nomlar) {
  const fayl = path.join(PAPKA, `${nom}.svg`)
  writeFileSync(fayl, readFileSync(fayl, 'utf8').replace(/^<svg (data-yaqin="[^"]*" )?/, `<svg data-yaqin="${natija[nom]}" `))
}
console.log(`${nomlar.length} ta rasm oʻlchandi: dizayn/oyinlar/qirqim.json`)
