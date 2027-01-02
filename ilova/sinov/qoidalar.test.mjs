// Ilova qoidalari (TZ 9): yosh hisobi (Y1–Y3, F3), kunlik karta (B1), oʻyin navbati (OY)
// va «Oʻsish» natijasi (O4–O6). Haqiqiy kontent bilan, Vite orqali yuklanadi.
// Ishga tushirish: npm run sinov:server

import { after, before, test } from 'node:test'
import assert from 'node:assert/strict'
import { createServer } from 'vite'
import { fileURLToPath } from 'node:url'
import { oyinPaketi, yoshPaketi } from '../../skriptlar/yigish.mjs'

let vite, yosh, tanlash, qoida, kontent
before(async () => {
  vite = await createServer({
    root: fileURLToPath(new URL('..', import.meta.url)),
    server: { middlewareMode: true, hmr: false, ws: false, watch: null },
    optimizeDeps: { noDiscovery: true },
    appType: 'custom',
    logLevel: 'error',
  })
  ;[yosh, tanlash, qoida, kontent] = await Promise.all(
    ['yosh', 'tanlash', 'osish-qoida', 'kontent'].map((n) => vite.ssrLoadModule(`/src/${n}.ts`)),
  )
})
after(() => vite.close())

const sana = (matn) => {
  const [y, m, d] = matn.split('-').map(Number)
  return { y, m, d }
}
const kunQosh = (s, n) => {
  const t = new Date(Date.UTC(s.y, s.m - 1, s.d + n))
  return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate() }
}

// ---------- Yosh ----------

test('Y2: toʻliq oylar, oy oxiri va kabisa yili', () => {
  const hol = [
    ['2026-01-31', '2026-02-27', 0], ['2026-01-31', '2026-02-28', 1], ['2026-01-31', '2026-03-30', 1], ['2026-01-31', '2026-03-31', 2],
    ['2024-02-29', '2025-02-27', 11], ['2024-02-29', '2025-02-28', 12], ['2024-02-29', '2028-02-28', 47], ['2024-02-29', '2028-02-29', 48],
    ['2025-12-24', '2026-12-23', 11], ['2025-12-24', '2026-12-24', 12], ['2026-12-24', '2026-12-24', 0], ['2025-08-31', '2025-09-30', 1],
  ]
  for (const [t, b, kutilgan] of hol) assert.equal(yosh.toliqOylar(sana(t), sana(b)), kutilgan, `${t} → ${b}`)
})

test('Y2: har kuni yosh kamaymaydi va birdan ortiq sakramaydi', () => {
  for (const t of ['2020-02-29', '2023-01-31', '2024-08-30', '2025-12-01']) {
    let oldingi = 0
    for (let k = 0; k <= 2300; k++) {
      const o = yosh.toliqOylar(sana(t), kunQosh(sana(t), k))
      assert.ok(o === oldingi || o === oldingi + 1, `${t} + ${k} kun: ${oldingi} → ${o}`)
      oldingi = o
    }
    assert.equal(oldingi, 75)
  }
})

test('Y1: bugungi sana Toshkent vaqti bilan', () => {
  assert.deepEqual(yosh.bugunToshkent(new Date('2026-12-24T18:59:59Z')), sana('2026-12-24'))
  assert.deepEqual(yosh.bugunToshkent(new Date('2026-12-24T19:00:00Z')), sana('2026-12-25'))
  assert.deepEqual(yosh.bugunToshkent(new Date('2026-12-31T19:00:00Z')), sana('2027-01-01'))
})

test('Y3: yosh nuqtasi bola yoshidan katta boʻlmaydi', () => {
  const N = kontent.YOSH_NUQTALARI
  for (let oy = 0; oy <= 107; oy++) {
    const n = yosh.yoshNuqtasi(oy, N)
    assert.ok(n <= oy && N.includes(n))
    assert.ok(!N.some((x) => x > n && x <= oy), `${oy} oy → ${n}`)
  }
})

test('F3: kelajak, 6 yosh va mavjud boʻlmagan sana qabul qilinmaydi', () => {
  const bugun = sana('2026-12-24')
  const hol = [
    ['2026-12-24', null], ['2026-12-25', 'kelajak'], ['2020-12-25', null], ['2020-12-24', 'katta'], ['2015-01-01', 'katta'],
    ['2026-02-29', 'sana'], ['2024-02-29', null], ['2026-13-01', 'sana'], ['2026-04-31', 'sana'],
  ]
  for (const [t, kutilgan] of hol) assert.equal(yosh.tugilganSanaXatosi(sana(t), bugun), kutilgan, t)
})

test('Marra: qolgan kun doim musbat, keyingi marraga aniq kunida oʻtadi', () => {
  for (const t of ['2024-02-29', '2023-01-31', '2025-06-15']) {
    for (let k = 0; k <= 2300; k++) {
      const b = kunQosh(sana(t), k)
      const m = yosh.keyingiMarra(sana(t), b)
      assert.ok(m.qoldi >= 1 && m.ulush >= 0 && m.ulush < 1, `${t} + ${k}`)
      assert.equal(yosh.toliqOylar(sana(t), kunQosh(b, m.qoldi)), m.oy)
      assert.equal(yosh.toliqOylar(sana(t), kunQosh(b, m.qoldi - 1)), m.oy - 1)
    }
  }
})

// ---------- Kunlik karta va oʻyin ----------

/** Roʻyxatda bir xil band orasidagi eng qisqa masofa (kunlarda). */
function engQisqa(royxat) {
  const oxirgi = new Map()
  let eng = Infinity
  royxat.forEach((x, i) => {
    if (oxirgi.has(x)) eng = Math.min(eng, i - oxirgi.get(x))
    oxirgi.set(x, i)
  })
  return eng
}

test('B1, B2: har yosh va kunda karta bor; uch varaq ham tez takrorlanmaydi', () => {
  for (const oy of kontent.YOSH_NUQTALARI) {
    const [p, ru] = ['uz', 'ru'].map((til) => yoshPaketi(til, oy))
    const bor = ['tana', 'aql', 'qalb', 'jamiyat', 'muhit'].filter((s) => p.sohalar[s].konikmalar.length > 0)
    const kunlar = Array.from({ length: 150 }, (_, i) => tanlash.bugungiTanlov(p, 1000 + i))
    for (const [i, t] of kunlar.entries()) {
      const s = p.sohalar[t.soha]
      assert.ok(s.konikmalar[t.konikma].matn && s.mashgulotlar.includes(t.mashgulot) && p.afsonalar[t.afsona]?.matn, `${oy} oy, ${i}-kun`)
    }
    assert.deepEqual(tanlash.bugungiTanlov(ru, 1007), kunlar[7], 'ikki tilda bir xil karta')
    assert.deepEqual(tanlash.bugungiTanlov(p, 1007.9), kunlar[7], 'kun ichida oʻzgarmaydi')
    assert.deepEqual(new Set(kunlar.map((t) => t.soha)), new Set(bor), `${oy} oy: hamma soha chiqadi`)
    const jami = bor.reduce((n, s) => n + p.sohalar[s].konikmalar.length, 0)
    assert.equal(new Set(kunlar.map((t) => t.soha + t.konikma)).size, jami, `${oy} oy: hamma koʻnikma chiqadi`)
    assert.ok(engQisqa(kunlar.map((t) => t.soha + t.konikma)) >= 10, `${oy} oy: koʻnikma`)
    assert.ok(engQisqa(kunlar.map((t) => t.mashgulot)) >= 7, `${oy} oy: mashgʻulot`)
    assert.ok(engQisqa(kunlar.map((t) => t.afsona)) >= 7, `${oy} oy: afsona ${engQisqa(kunlar.map((t) => t.afsona))}`)
  }
})

test('Oʻyin: yoshga mos, takrorsiz; «Bugun»da chiqqani oxirida; hammasi navbati bilan keladi', () => {
  const p = oyinPaketi('uz')
  for (const t of ['2020-06-15', '2024-02-29', '2025-01-31']) {
    const tugilgan = sana(t)
    const birinchilar = []
    for (let d = 0; d < yosh.oyBoshi(tugilgan, 72); d += 1) {
      const oy = yosh.toliqOylar(tugilgan, kunQosh(tugilgan, d))
      const r = tanlash.kunlikOyinlar(p, tugilgan, d)
      birinchilar.push(r[0].id)
      if (d % 9) continue
      assert.ok(r.length >= 5, `${oy} oy: ${r.length} oʻyin`)
      assert.ok(r.every((o) => o.yosh[0] <= oy && oy <= o.yosh[1]), `${t}, ${d}-kun`)
      assert.equal(r.length, p.oyinlar.filter((o) => o.yosh[0] <= oy && oy <= o.yosh[1]).length)
      assert.equal(new Set(r.map((o) => o.id)).size, r.length)
      const boshqa = tanlash.kunlikOyinlar(p, tugilgan, d, r[0].id)
      assert.equal(boshqa.at(-1).id, r[0].id)
      assert.notEqual(boshqa[0].id, tanlash.kunlikOyinlar(p, tugilgan, d + 1)[0].id, `${t}, ${d}-kun: ertaga ham shu oʻyin`)
      assert.equal(new Set(boshqa.map((o) => o.id)).size, r.length)
    }
    assert.ok(engQisqa(birinchilar) >= 5, `${t}: ${engQisqa(birinchilar)}`)
    const bir_yil = new Set(birinchilar.slice(yosh.oyBoshi(tugilgan, 48), yosh.oyBoshi(tugilgan, 60)))
    for (const o of p.oyinlar) if (o.yosh[0] <= 48 && o.yosh[1] >= 59) assert.ok(bir_yil.has(o.id), `${o.id} bir yilda chiqmadi`)
  }
  assert.ok(tanlash.kunlikOyinlar(p, sana('2017-01-10'), 3650).length >= 5, '6 yoshdan oshgan bola')
})

// ---------- «Oʻsish» natijasi ----------

const SHIFOKOR = { uz: /shifokor|pediatr|koʻrik/i, ru: /врач|педиатр/i }
const holatlar = () => ['uz', 'ru'].flatMap((til) => kontent.YOSH_NUQTALARI.map((oy) => [til, oy, yoshPaketi(til, oy)]))

/** Hamma savolga «Ha», keyin berilgan kalitlarga «Hali yoʻq». Oldingi nuqta savollariga `oldingi(savol)`. */
function javobBer(p, yoq, oldingi = () => 1, belgi = 0) {
  let j = qoida.BOSH_JAVOBLAR
  for (const s of qoida.joriySavollar(p)) j = qoida.javobniQoy(p, j, 'joriy', s.kalit, yoq.includes(s.kalit) ? 0 : 1)
  for (const s of qoida.oldingiSavollar(p, j)) j = qoida.javobniQoy(p, j, 'oldingi', s.kalit, oldingi(s))
  return { ...j, belgi }
}

test('O5: hammasi «Ha» — yashil, bitta «Hali yoʻq» — sariq va shifokor aytiladi', () => {
  for (const [til, oy, p] of holatlar()) {
    const nom = `${til} ${oy} oy`
    const savollar = qoida.joriySavollar(p)
    assert.ok(savollar.length > 0, nom)
    assert.equal(qoida.osishHolati(p, javobBer(p, [])).rang, 'yashil', nom)
    for (const s of savollar) {
      const h = qoida.osishHolati(p, javobBer(p, [s.kalit]))
      assert.equal(h.rang, 'sariq', `${nom}, ${s.kalit}`)
      assert.deepEqual(h.haliYoq.map((x) => x.kalit), [s.kalit])
      assert.match(h.matnlar.join(' '), SHIFOKOR[til], `${nom}, ${s.kalit}: ${h.matnlar}`)
    }
  }
})

test('O5: orqaga ketish yoki qizil belgi — hammasi «Ha» boʻlsa ham qizil, shifokor aytiladi', () => {
  for (const [til, oy, p] of holatlar()) {
    const { orqaga, belgilar } = qoida.qizilBelgilar(p)
    assert.ok(orqaga || belgilar.length > 0, `${til} ${oy} oy: qizil savol yoʻq`)
    const h = qoida.osishHolati(p, javobBer(p, [], undefined, 1))
    assert.equal(h.rang, 'qizil')
    assert.match(h.matnlar.join(' '), SHIFOKOR[til], `${til} ${oy} oy: ${h.matnlar}`)
  }
})

test('O5: shu sohada oldingi nuqta koʻnikmasi ham yoʻq — qizil', () => {
  let tekshirildi = 0
  for (const [til, oy, p] of holatlar()) {
    for (const s of qoida.joriySavollar(p)) {
      const oldingi = qoida.oldingiSavollar(p, javobBer(p, [s.kalit]))
      assert.ok(oldingi.every((x) => x.soha === s.soha))
      for (const eski of oldingi) {
        const h = qoida.osishHolati(p, javobBer(p, [s.kalit], (x) => (x.kalit === eski.kalit ? 0 : 1)))
        assert.equal(h.rang, 'qizil', `${til} ${oy} oy, ${s.kalit} + ${eski.kalit}`)
        tekshirildi++
      }
    }
  }
  assert.ok(tekshirildi > 500, `${tekshirildi}`)
})

test('O4: bitta savol javobsiz qolsa ham natija chiqmaydi', () => {
  for (const [til, oy, p] of holatlar()) {
    const birinchi = qoida.joriySavollar(p)[0].kalit
    const toliq = javobBer(p, [birinchi], () => 0, 1)
    assert.equal(qoida.osishHolati(p, toliq).rang, 'qizil')
    const kamaytirilgan = [
      { ...toliq, belgi: null },
      ...['joriy', 'oldingi'].flatMap((q) =>
        Object.keys(toliq[q]).map((k) => ({ ...toliq, [q]: Object.fromEntries(Object.entries(toliq[q]).filter(([x]) => x !== k)) })),
      ),
    ]
    for (const j of kamaytirilgan) {
      const h = qoida.osishHolati(p, j)
      assert.ok(!h.tayyor && h.rang === null && h.matnlar.length === 0, `${til} ${oy} oy`)
    }
  }
})

test('Javob «Ha» ga oʻzgartirilsa, keraksiz oldingi nuqta javoblari natijani buzmaydi', () => {
  for (const [, oy, p] of holatlar()) {
    const birinchi = qoida.joriySavollar(p)[0].kalit
    const j = qoida.javobniQoy(p, javobBer(p, [birinchi], () => 0), 'joriy', birinchi, 1)
    assert.deepEqual(j.oldingi, {}, `${oy} oy`)
    assert.equal(qoida.osishHolati(p, j).rang, 'yashil')
  }
})
