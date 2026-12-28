// Saqlash (TZ 5.1 F5, 7.2) va ilovaga qaytish: soxta Telegram bilan. Oʻchirish chala qolmasin,
// ikki qurilmadan yangiroq nusxa olinsin, kun almashganda ilova xabar topsin.
// Ishga tushirish: npm run sinov:server

import { after, before, beforeEach, test } from 'node:test'
import assert from 'node:assert/strict'
import { createServer } from 'vite'
import { fileURLToPath } from 'node:url'

const bulut = new Map()
const qurilma = new Map()
const hodisalar = new EventTarget()
const tgHodisa = new Map()
let uzuq = false
let vite, saqlash, telegram

const javob = (f, natija) => (uzuq ? f('uzildi') : f(null, natija))
const WebApp = {
  initData: 'soxta', initDataUnsafe: {}, version: '9.0', platform: 'ios', colorScheme: 'light',
  isVersionAtLeast: () => true,
  onEvent: (n, f) => tgHodisa.set(n, f),
  offEvent: (n) => tgHodisa.delete(n),
  CloudStorage: {
    setItem: (k, v, f) => { if (!uzuq) bulut.set(k, v); javob(f, true) },
    getItem: (k, f) => javob(f, bulut.get(k) ?? ''),
    getKeys: (f) => javob(f, [...bulut.keys()]),
    removeItems: (kk, f) => { if (!uzuq) for (const k of kk) bulut.delete(k); javob(f, true) },
  },
}
// Object.keys(localStorage) saqlangan kalitlarni beradi: haqiqiysi ham shunday.
const localStorage = new Proxy(
  { getItem: (k) => qurilma.get(k) ?? null, setItem: (k, v) => qurilma.set(k, v), removeItem: (k) => qurilma.delete(k) },
  {
    ownKeys: () => [...qurilma.keys()],
    getOwnPropertyDescriptor: (_, k) => (qurilma.has(k) ? { enumerable: true, configurable: true, value: qurilma.get(k) } : undefined),
  },
)

before(async () => {
  const quloq = { addEventListener: hodisalar.addEventListener.bind(hodisalar), removeEventListener: hodisalar.removeEventListener.bind(hodisalar) }
  globalThis.window = { Telegram: { WebApp }, localStorage, setTimeout, clearTimeout, ...quloq }
  globalThis.document = { visibilityState: 'visible', ...quloq }
  vite = await createServer({
    root: fileURLToPath(new URL('..', import.meta.url)),
    server: { middlewareMode: true, hmr: false, ws: false, watch: null },
    optimizeDeps: { noDiscovery: true },
    appType: 'custom',
    logLevel: 'error',
  })
  ;({ saqlash } = await vite.ssrLoadModule('/src/saqlash.ts'))
  ;({ telegram } = await vite.ssrLoadModule('/src/telegram.ts'))
})
after(() => vite.close())
beforeEach(() => {
  bulut.clear()
  qurilma.clear()
  uzuq = false
})

const BOLA = { ism: 'Ali', tugilgan: '2025-01-05', til: 'uz', ogoh: true }

test('F5: maʼlumot bulutdan ham, qurilmadan ham oʻchadi', async () => {
  await saqlash.profilniYoz(BOLA)
  await saqlash.osishniYoz(12, { joriy: {}, oldingi: {}, belgi: null })
  assert.deepEqual([...bulut.keys()].sort(), ['osish_12', 'profil'])
  await saqlash.hammasiniOchir()
  assert.equal(bulut.size, 0)
  assert.equal(qurilma.size, 0)
})

test('F5: aloqa uzilsa oʻchirish xato qaytaradi, maʼlumot chala oʻchmaydi', async () => {
  await saqlash.profilniYoz(BOLA)
  uzuq = true
  await assert.rejects(saqlash.hammasiniOchir())
  assert.equal(bulut.size, 1)
  assert.equal(saqlash.profilTez().ism, 'Ali')
})

test('Ikki qurilma: yangiroq nusxa olinadi, aloqa boʻlmasa qurilmadagisi', async () => {
  await saqlash.profilniYoz(BOLA)
  bulut.set('profil', JSON.stringify({ ...BOLA, v: 1, ism: 'Vali', yangilangan: '2999-01-01T00:00:00Z' }))
  uzuq = true
  assert.equal((await saqlash.profil()).ism, 'Ali')
  uzuq = false
  assert.equal((await saqlash.profil()).ism, 'Vali')
  assert.equal(saqlash.profilTez().ism, 'Vali')
})

test('Bot tili: bir marta aytiladi, roʻyxatda yoʻq boʻlsa yoki aloqa uzilsa keyingi ochilishda qayta', async () => {
  const chaqiruv = []
  let bor = false
  WebApp.Serverless = { call: (nom, kirish, f) => { chaqiruv.push([nom, kirish.til]); javob(f, { bor }) } }
  await saqlash.botgaTil('uz')
  uzuq = true
  await saqlash.botgaTil('uz')
  uzuq = false
  bor = true
  await saqlash.botgaTil('uz')
  await saqlash.botgaTil('uz')
  assert.equal(chaqiruv.length, 3)
  await saqlash.botgaTil('ru')
  assert.deepEqual(chaqiruv.at(-1), ['til', 'ru'])
  assert.equal(chaqiruv.length, 4)
  delete WebApp.Serverless
  await saqlash.botgaTil('uz')
  assert.equal(chaqiruv.length, 4)
})

test('Ilovaga qaytganda xabar keladi: telefon ekrani yonganda va Telegramda qayta ochilganda', () => {
  let soni = 0
  const toxtat = telegram.qaytganda(() => soni++)
  document.visibilityState = 'hidden'
  hodisalar.dispatchEvent(new Event('visibilitychange'))
  assert.equal(soni, 0)
  document.visibilityState = 'visible'
  hodisalar.dispatchEvent(new Event('visibilitychange'))
  tgHodisa.get('activated')()
  assert.equal(soni, 2)
  toxtat()
  hodisalar.dispatchEvent(new Event('visibilitychange'))
  assert.equal(soni, 2)
  assert.equal(tgHodisa.has('activated'), false)
})
