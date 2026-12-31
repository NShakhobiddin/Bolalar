// Eski telefonlar (docs/dizayn.md, «Eski telefonlar»): ular tushunmaydigan uslub va kod ilovaga qaytib kirmasin.
// color-mix() bor qatorda fon butunlay yoʻqoladi, yangi JS usuli esa butun ekranni oq qiladi.

import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readdirSync, readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const oqi = (yol) => readFileSync(new URL(yol, import.meta.url), 'utf8')
const izohsiz = (css) => css.replace(/\/\*[\s\S]*?\*\//g, '')

test('uslubda eski WebView tushunmaydigan ranglar yoʻq', () => {
  for (const yol of ['../src/uslub.css', '../../dizayn/tokens.css'])
    assert.doesNotMatch(izohsiz(oqi(yol)), /color-mix\(|light-dark\(|oklch\(|oklab\(|\brgb\(from /, yol)
})

test('dvh faqat @supports ichidagi oʻzgaruvchida', () => {
  const css = izohsiz(oqi('../src/uslub.css'))
  assert.equal(css.match(/dvh/g).length, 2)
  assert.match(css, /--ekran-boyi: 100vh;[\s\S]*@supports \(height: 100dvh\) \{\s*:root \{\s*--ekran-boyi: 100dvh;/)
})

test('kodda Chrome 80 va iOS 14 da yoʻq usullar ishlatilmaydi', () => {
  const src = fileURLToPath(new URL('../src/', import.meta.url))
  const yangi = /\.at\(|\.replaceAll\(|structuredClone|\.findLast|\.toSorted\(|\.toReversed\(|Object\.(hasOwn|groupBy)|crypto\.randomUUID|\(\?<[=!]/
  for (const f of readdirSync(src, { recursive: true }).filter((f) => /\.tsx?$/.test(f)))
    assert.doesNotMatch(readFileSync(src + f, 'utf8'), yangi, f)
})
