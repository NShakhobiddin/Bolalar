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
  assert.match(tun, /\.s-uzun,\.s-romol,\.j-qiz\{display:none\}/)
})

test('Har tanlov: bitta soch va bitta jins koʻrinadi, ranglar tanlangan libosniki', () => {
  for (const soch of q.VARIANTLAR.soch)
    for (const koylak of q.VARIANTLAR.koylak)
      for (const kiyim of q.VARIANTLAR.kiyim)
        for (const jins of ['qiz', 'ogil']) {
          const css = q.korinishCss({ soch, koylak, kiyim }, jins, false)
          if (!css) continue
          const yashirin = css.match(/\}([^{}]*)\{display:none\}$/)[1].split(',')
          assert.equal(yashirin.length, 3)
          assert.ok(!yashirin.includes(`.s-${soch}`) && !yashirin.includes(`.j-${jins}`))
          assert.ok(css.includes(`--ol:${q.ranglari('koylak', koylak)['--ol']};`))
          assert.ok(css.includes(`--bl:${q.ranglari('kiyim', kiyim)['--bl']};`))
          assert.doesNotMatch(css, /[<>]|undefined/)
        }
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
  // Bosh rasmda belgi yoʻq: faqat harakat olinadi
  const bosh = readFileSync(new URL('../../dizayn/rasmlar/uyqu.svg', import.meta.url), 'utf8')
  assert.doesNotMatch(q.rasmniMosla(bosh, '', true), /@keyframes/)
})
