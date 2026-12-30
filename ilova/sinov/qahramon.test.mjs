// Oʻyin rasmlaridagi qahramonlar: koʻrinishni tanlash va rasmga qoʻyish. Haqiqiy rasmlar bilan.
// Ishga tushirish: npm run sinov:server

import { after, before, test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { createServer } from 'vite'
import { fileURLToPath } from 'node:url'

let vite, q
before(async () => {
  vite = await createServer({
    root: fileURLToPath(new URL('..', import.meta.url)),
    server: { middlewareMode: true, hmr: false, ws: false, watch: null },
    optimizeDeps: { noDiscovery: true },
    appType: 'custom',
    logLevel: 'error',
  })
  q = await vite.ssrLoadModule('/src/qahramon.ts')
})
after(() => vite.close())

const boshRasm = (nom) => readFileSync(new URL(`../../dizayn/rasmlar/${nom}.svg`, import.meta.url), 'utf8')
const rasm = (nom) => readFileSync(new URL(`../../dizayn/oyinlar/${nom}.svg`, import.meta.url), 'utf8')

test('Tanlanmagan yoki notanish qiymat oʻrnida asosiy koʻrinish', () => {
  assert.equal(q.tanlangan(undefined, 'soch'), 'turmak')
  assert.equal(q.tanlangan({ koylak: 'yoʻq' }, 'koylak'), 'nastarin')
  assert.equal(q.tanlangan({ koylak: 'toString' }, 'koylak'), 'nastarin')
  assert.equal(q.tanlangan({ kiyim: 'osmon' }, 'kiyim'), 'osmon')
  assert.deepEqual(q.VARIANTLAR.soch, ['turmak', 'uzun', 'romol'])
})

test('Asosiy koʻrinish kunduzi rasmga tegmaydi, tunda faqat fonni xiralashtiradi', () => {
  assert.equal(q.korinishCss(undefined, undefined, false), '')
  assert.equal(q.korinishCss({ soch: 'turmak' }, 'ogil', false), '')
  const tun = q.korinishCss(undefined, undefined, true)
  assert.match(tun, /--fo:0\.1/)
  assert.match(tun, /\.s-uzun,\.s-romol,\.d-soqol,\.d-doppi,\.p-orim,\.p-kalta,\.j-qiz\{display:none\}/)
})

test('Har tanlov: bitta soch va bitta jins koʻrinadi, ranglar tanlangan libosniki', () => {
  for (const soch of q.VARIANTLAR.soch)
    for (const koylak of q.VARIANTLAR.koylak)
      for (const kiyim of q.VARIANTLAR.kiyim)
        for (const jins of ['qiz', 'ogil']) {
          const css = q.korinishCss({ soch, koylak, kiyim }, jins, false)
          if (!css) continue
          const yashirin = css.match(/\}([^{}]*)\{display:none\}$/)[1].split(',')
          assert.equal(yashirin.length, 7)
          assert.ok(!yashirin.includes(`.s-${soch}`) && !yashirin.includes(`.j-${jins}`))
          assert.ok(css.includes(`--ol:${q.ranglari('koylak', koylak)['--ol']};`))
          assert.ok(css.includes(`--bl:${q.ranglari('kiyim', kiyim)['--bl']};`))
          assert.doesNotMatch(css, /[<>]|undefined/)
        }
})

test('Ota, buvi va opa: har tanlov oʻz rangi va qatlami bilan, opa qiz boladan farq qiladi', () => {
  for (const bezak of ['ota_koylak', 'buvi_romol', 'buvi_koylak', 'opa_koylak'])
    for (const nom of q.VARIANTLAR[bezak].slice(1)) {
      const css = q.korinishCss({ [bezak]: nom }, 'ogil', false)
      for (const [k, v] of Object.entries(q.ranglari(bezak, nom))) assert.ok(css.includes(`${k}:${v}`), `${bezak} ${nom} ${k}`)
    }
  for (const [bezak, harf] of [['ota_soch', 'd'], ['opa_soch', 'p']])
    for (const nom of q.VARIANTLAR[bezak].slice(1)) {
      const css = q.korinishCss({ [bezak]: nom }, 'ogil', false)
      assert.ok(!css.includes(`.${harf}-${nom}`) && css.includes(`.${harf}-${q.VARIANTLAR[bezak][0]}`))
    }
  assert.equal(q.tanlangan(undefined, 'opa_soch', 'ogil'), 'kokil')
  assert.equal(q.tanlangan(undefined, 'opa_soch', 'qiz'), 'orim')
  assert.equal(q.tanlangan({ opa_soch: 'kokil' }, 'opa_soch', 'qiz'), 'kokil')
  // Opaning koʻylagi bola kiyimi rangida emas
  const rang = (b, k) => q.VARIANTLAR[b].map((x) => q.ranglari(b, x)[k])
  assert.ok(rang('opa_koylak', '--pl').every((x) => !rang('kiyim', '--bl').includes(x)))
  // Tanlangan qatlam va rang rasmda haqiqatan bor
  for (const [nom, sinflar] of [['t_arqon-2', ['d-soch', 'd-soqol', 'd-doppi', 'dl']], ['j_buvim-2', ['br', 'vl']], ['a_uchdi-2', ['p-kokil', 'p-orim', 'p-kalta', 'pl']], ['j_ism3-2', ['d-doppi', 'br']]])
    for (const s of sinflar) assert.match(rasm(nom), new RegExp(`class="(?:[^"]* )?${s}"`), `${nom} ${s}`)
})

test('Rasm: faqat koʻrinish boʻlagi almashadi; tinch rejimda harakat olinadi, koʻrinish qoladi', () => {
  const svg = rasm('t_raqs-1')
  const css = q.korinishCss({ soch: 'romol', koylak: 'atlas' }, 'qiz', false)
  const yangi = q.rasmniMosla(svg, css, false)
  assert.ok(yangi.includes(`/*k*/${css}/**/`))
  assert.equal(yangi.replace(`/*k*/${css}/**/`, ''), svg.replace(/\/\*k\*\/.*?\/\*\*\//s, ''))
  assert.equal(q.rasmniMosla(svg, '', false), svg)
  const tinch = q.rasmniMosla(svg, css, true)
  assert.doesNotMatch(tinch, /@keyframes/)
  assert.ok(tinch.includes(`/*k*/${css}/**/`))
})

test('Yaqin koʻrinish («Bugun»): fon yashirinadi, rasm qirqiladi, asosiy koʻrinish qatlamlari saqlanadi', () => {
  const svg = rasm('t_raqs-1')
  const joy = svg.match(/data-yaqin="([^"]+)"/)[1]
  const yaqin = q.rasmniMosla(svg, '', false, true)
  assert.ok(svg.includes('class="fon"'))
  assert.ok(yaqin.includes(`viewBox="${joy}"`) && !yaqin.includes('viewBox="0 0 330 290"'))
  assert.equal(yaqin.split('.fon{display:none}</style>').length, 2)
  // Koʻrinish tanlanmagan boʻlsa ham boshqa soch va roʻmollar yashirin qoladi
  assert.equal(yaqin.match(/\/\*k\*\/.*?\/\*\*\//s)[0], svg.match(/\/\*k\*\/.*?\/\*\*\//s)[0])
  const css = q.korinishCss({ soch: 'romol' }, 'qiz', true)
  const tinch = q.rasmniMosla(svg, css, true, true)
  assert.ok(tinch.includes(css) && tinch.includes('.fon{display:none}') && tinch.includes(`viewBox="${joy}"`))
  assert.doesNotMatch(tinch, /@keyframes/)
})

test('Bosh rasmlar: ona va bola tanlangan koʻrinishda, polapon rasmi oʻzgarmaydi', () => {
  const css = q.korinishCss({ soch: 'romol', koylak: 'atlas', kiyim: 'osmon' }, 'qiz', false)
  for (const nom of ['quchoq', 'bagrida', 'bola', 'uyqu']) {
    const yangi = q.rasmniMosla(boshRasm(nom), css, true)
    assert.equal(yangi.split(`/*k*/${css}/**/`).length, 2, nom)
    assert.doesNotMatch(yangi, /@keyframes/)
  }
  for (const soch of q.VARIANTLAR.soch) assert.ok(boshRasm('quchoq').includes(`class="s-${soch}"`), soch)
  // Uxlayotgan chaqaloqda bant yoʻq: beshikda ortiqcha narsa boʻlmaydi
  assert.ok(!boshRasm('uyqu').includes('class="j-qiz"'))
  assert.equal(q.rasmniMosla(boshRasm('polapon'), css, true), boshRasm('polapon'))
})

test('«Savol» yuzlari: tanlangan koʻrinish, tinch rejimda harakatsiz; sargʻaygan teri rangi saqlanadi', () => {
  const yuz = (nom) => readFileSync(new URL(`../../dizayn/yuzlar/${nom}.svg`, import.meta.url), 'utf8')
  const css = q.korinishCss({ soch: 'romol', kiyim: 'osmon' }, 'qiz', true)
  for (const nom of ['p_ona', 'p_sariq', 'p_tantrum']) {
    const s = q.rasmniMosla(yuz(nom), css, true)
    assert.ok(s.includes(css), nom)
    assert.doesNotMatch(s, /@keyframes/, nom)
    assert.match(q.rasmniMosla(yuz(nom), css, false), /@keyframes/, nom)
  }
  const teri = (svg) => [...svg.matchAll(/--t:(#\w+)/g)].at(-1)[1]
  assert.equal(teri(q.rasmniMosla(yuz('p_sariq'), css, false)), teri(yuz('p_sariq')))
  assert.notEqual(teri(yuz('p_sariq')), teri(yuz('p_tantrum')))
})
