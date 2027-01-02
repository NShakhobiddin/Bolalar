// Bot va server kodining mantiqiy sinovlari (soxta SDK bilan). Ishga tushirish: npm run sinov:server

import { test, beforeEach } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { holat, kv, BotApiError, EndpointError } from 'sdk'
import { ombor } from 'sdk/db'

import xabar from '../tgcloud/handlers/message.js'
import tugma from '../tgcloud/handlers/callback_query.js'
import azolik from '../tgcloud/handlers/my_chat_member.js'
import holatEp from '../tgcloud/endpoints/holat.js'
import eslatmaEp from '../tgcloud/endpoints/eslatma.js'
import xatoEp from '../tgcloud/endpoints/xato.js'
import ochirishEp from '../tgcloud/endpoints/ochirish.js'
import tilEp from '../tgcloud/endpoints/til.js'
import eslatmaVazifa from '../tgcloud/tasks/eslatma.js'
import { obunachiniOl } from '../tgcloud/lib/obunachi.js'
import { ALOQA } from '../tgcloud/lib/matnlar.js'
import { PROFIL } from '../tgcloud/lib/profil.js'
import { toshkentSanasi } from '../tgcloud/lib/sozlama.js'
import { obunachilar } from '../tgcloud/schema.js'
import { db } from 'sdk'

beforeEach(() => {
  holat.tozala()
  ombor.tozala()
})

const shaxsiy = (id, text, qoshimcha = {}) => ({
  message_id: 1,
  chat: { id, type: 'private' },
  from: { id, is_bot: false, language_code: 'uz', ...qoshimcha },
  text,
})
const ctx = (id) => ({ initData: { user: { id, language_code: 'uz' } } })
const oxirgiMatn = () => holat.yuborilgan().at(-1)?.text

async function rad(vada, kod) {
  await assert.rejects(vada, (x) => x instanceof EndpointError && x.parameters.code === kod)
}

test('/start: qator yaratadi, salom + ochish tugmasi + eslatma savoli', async () => {
  await xabar(shaxsiy(10, '/start'))
  const q = await obunachiniOl(10)
  assert.equal(q.til, 'uz')
  assert.equal(q.eslatma, false)
  const [salom, savol] = holat.yuborilgan()
  assert.match(salom.text, /Polaponim/)
  assert.equal(salom.reply_markup.inline_keyboard[0][0].url, 'https://t.me/polaponim_bot?startapp')
  assert.deepEqual(
    savol.reply_markup.inline_keyboard[0].map((t) => t.callback_data),
    ['eslatma:ha', 'eslatma:yoq'],
  )
  assert.ok(!('parse_mode' in salom))
})

test('/start ruscha Telegramda: til ruscha, salom ruscha', async () => {
  await xabar(shaxsiy(11, '/start', { language_code: 'ru' }))
  assert.equal((await obunachiniOl(11)).til, 'ru')
  assert.match(holat.yuborilgan()[0].text, /Здравствуйте/)
})

test('notanish Telegram tili oʻzbekchaga tushadi', async () => {
  await xabar(shaxsiy(14, '/start', { language_code: 'en' }))
  assert.equal((await obunachiniOl(14)).til, 'uz')
})

test('«Ha» tugmasi eslatmani yoqadi, savol xabari natija bilan almashadi', async () => {
  await xabar(shaxsiy(10, '/start'))
  await tugma({ id: 'cb1', from: { id: 10 }, data: 'eslatma:ha', message: { chat: { id: 10 }, message_id: 5 } })
  assert.equal((await obunachiniOl(10)).eslatma, true)
  const usullar = holat.chaqiruvlar.map((c) => c.usul)
  assert.ok(usullar.includes('answerCallbackQuery'))
  const tahrir = holat.chaqiruvlar.find((c) => c.usul === 'editMessageText')
  assert.match(tahrir.params.text, /9:00/)
  assert.ok(!tahrir.params.reply_markup)
})

test('eski xabarni tahrirlab boʻlmasa (400) jim oʻtadi', async () => {
  holat.xatolar = (u) => (u === 'editMessageText' ? new BotApiError(400, 'message is not modified') : undefined)
  await tugma({ id: 'cb', from: { id: 12 }, data: 'eslatma:yoq', message: { chat: { id: 12 }, message_id: 5 } })
  assert.equal((await obunachiniOl(12)).eslatma, false)
})

test('notanish tugma maʼlumoti hech narsani oʻzgartirmaydi', async () => {
  await tugma({ id: 'cb', from: { id: 13 }, data: 'til:xx', message: { chat: { id: 13 }, message_id: 5 } })
  assert.equal(await obunachiniOl(13), null)
  assert.ok(!holat.chaqiruvlar.some((c) => c.usul === 'editMessageText'))
})

test('/start yoqilgan eslatma bilan: savol oʻrniga holat', async () => {
  await xabar(shaxsiy(10, '/start'))
  await tugma({ id: 'cb', from: { id: 10 }, data: 'eslatma:ha', message: { chat: { id: 10 }, message_id: 5 } })
  holat.chaqiruvlar = []
  await xabar(shaxsiy(10, '/start'))
  assert.match(oxirgiMatn(), /yoqilgan/)
})

test('/stop eslatmani oʻchiradi', async () => {
  await xabar(shaxsiy(10, '/start'))
  await tugma({ id: 'cb', from: { id: 10 }, data: 'eslatma:ha', message: { chat: { id: 10 }, message_id: 5 } })
  await xabar(shaxsiy(10, '/stop'))
  assert.equal((await obunachiniOl(10)).eslatma, false)
  assert.match(oxirgiMatn(), /oʻchirildi/)
})

test('/til: ikki til tugmasi, «Русский» tilni almashtiradi', async () => {
  await xabar(shaxsiy(10, '/start'))
  await xabar(shaxsiy(10, '/til'))
  const savol = holat.yuborilgan().at(-1)
  assert.deepEqual(
    savol.reply_markup.inline_keyboard[0].map((t) => t.callback_data),
    ['til:uz', 'til:ru'],
  )
  await tugma({ id: 'cb', from: { id: 10 }, data: 'til:ru', message: { chat: { id: 10 }, message_id: 7 } })
  assert.equal((await obunachiniOl(10)).til, 'ru')
  const tahrir = holat.chaqiruvlar.filter((c) => c.usul === 'editMessageText').at(-1)
  assert.match(tahrir.params.text, /русский/)
})

test('guruhdagi xabar va botlar eʼtiborsiz', async () => {
  await xabar({ chat: { id: -5, type: 'group' }, from: { id: 10 }, text: '/start' })
  await xabar({ chat: { id: 7, type: 'private' }, from: { id: 7, is_bot: true }, text: '/start' })
  assert.equal(holat.chaqiruvlar.length, 0)
})

test('/admin: birinchi yuborgan admin, keyingisi emas; /stat va /url faqat adminga', async () => {
  await xabar(shaxsiy(1, '/admin'))
  assert.match(oxirgiMatn(), /admin boʻldingiz/)
  await xabar(shaxsiy(2, '/admin'))
  assert.match(oxirgiMatn(), /allaqachon/)
  await xabar(shaxsiy(1, '/admin'))
  assert.match(oxirgiMatn(), /Siz adminsiz/)

  await xabar(shaxsiy(2, '/stat'))
  assert.doesNotMatch(oxirgiMatn(), /Obunachilar/)
  await xabar(shaxsiy(2, '/url https://boshqa.example/'))
  assert.equal(await kv.get('sozlama:ilova_url'), null)

  await xabar(shaxsiy(1, '/url http://app1.tgcloud.ai/'))
  assert.match(oxirgiMatn(), /https:\/\//)
  await xabar(shaxsiy(1, '/url https://app1.tgcloud.ai/'))
  assert.equal(await kv.get('sozlama:ilova_url'), 'https://app1.tgcloud.ai/')
  const menyu = holat.chaqiruvlar.find((c) => c.usul === 'setChatMenuButton')
  assert.equal(menyu.params.menu_button.web_app.url, 'https://app1.tgcloud.ai/')

  // Manzil saqlangach «Ilovani ochish» Mini App tugmasi boʻladi.
  await xabar(shaxsiy(3, 'salom'))
  const t = holat.yuborilgan().at(-1).reply_markup.inline_keyboard[0][0]
  assert.deepEqual(t.web_app, { url: 'https://app1.tgcloud.ai/' })

  await kv.incr(`hisob:yuborildi:${toshkentSanasi()}`, 4)
  await xabar(shaxsiy(1, '/stat'))
  assert.match(oxirgiMatn(), /Obunachilar: \d+\nEslatma yoqilgan: 0\nBugun yuborilgan: 4\nKecha yuborilgan: 0/)
})

test('/profil: faqat admin, tavsif va buyruqlar ikki tilda; matnlar docs/bot-profil.md bilan bir xil', async () => {
  const profilChaqiruvlari = () => holat.chaqiruvlar.filter((c) => c.usul.startsWith('setMy'))
  await xabar(shaxsiy(1, '/admin'))
  await xabar(shaxsiy(2, '/profil'))
  assert.equal(profilChaqiruvlari().length, 0)

  await xabar(shaxsiy(1, '/profil'))
  assert.match(oxirgiMatn(), /yangilandi/)
  assert.deepEqual(
    profilChaqiruvlari().map((c) => [c.usul, c.params.language_code]),
    ['setMyCommands', 'setMyShortDescription', 'setMyDescription'].map((u) => [u, undefined])
      .concat(['setMyCommands', 'setMyShortDescription', 'setMyDescription'].map((u) => [u, 'ru'])),
  )
  assert.deepEqual(profilChaqiruvlari()[0].params.commands.map((b) => b.command), ['start', 'stop', 'til'])

  const hujjat = readFileSync(new URL('../../docs/bot-profil.md', import.meta.url), 'utf8')
  for (const p of Object.values(PROFIL)) {
    assert.ok(p.qisqa.length <= 120 && p.tavsif.length <= 512)
    assert.ok(hujjat.includes(p.qisqa) && hujjat.includes(p.tavsif))
  }
})

test('botni bloklagan foydalanuvchi roʻyxatdan chiqadi', async () => {
  await xabar(shaxsiy(10, '/start'))
  await azolik({ chat: { id: 10, type: 'private' }, from: { id: 10 }, new_chat_member: { status: 'kicked' } })
  assert.equal(await obunachiniOl(10), null)
})

test('endpoint holat va eslatma: yoqish, tasdiq bir marta, oʻchirish', async () => {
  assert.deepEqual(await holatEp({}, ctx(20)), { eslatma: false })
  await rad(eslatmaEp({ yoq: 'ha' }, ctx(20)), 'NOTOGRI_KIRISH')

  assert.deepEqual(await eslatmaEp({ yoq: true, til: 'uz' }, ctx(20)), { eslatma: true })
  assert.deepEqual(await holatEp({}, ctx(20)), { eslatma: true })
  assert.equal(holat.yuborilgan().length, 1)
  await eslatmaEp({ yoq: false }, ctx(20))
  await eslatmaEp({ yoq: true }, ctx(20))
  assert.equal(holat.yuborilgan().length, 1, 'bir soat ichida tasdiq qayta yuborilmaydi')
  await eslatmaEp({ yoq: false }, ctx(20))
  assert.deepEqual(await holatEp({}, ctx(20)), { eslatma: false })
})

const menyular = () => holat.chaqiruvlar.filter((c) => c.usul === 'setChatMenuButton').map((c) => c.params)
const rusTugma = { type: 'web_app', text: 'Открыть приложение', web_app: { url: 'https://app1.tgcloud.ai/' } }

test('endpoint til: ilovadagi til eslatma va menyu tugmasiga oʻtadi; roʻyxatda yoʻq odam yozilmaydi', async () => {
  await kv.set('sozlama:ilova_url', 'https://app1.tgcloud.ai/')
  await rad(tilEp({ til: 'en' }, ctx(23)), 'NOTOGRI_KIRISH')
  assert.deepEqual(await tilEp({ til: 'ru' }, ctx(23)), { bor: false })
  assert.equal(await obunachiniOl(23), null)

  // Telegrami ruscha ona: bot ruscha boshlaydi, ilovada oʻzbekcha tanlangach bot ham oʻzbekcha.
  await xabar(shaxsiy(23, '/start', { language_code: 'ru' }))
  assert.deepEqual(menyular(), [{ chat_id: 23, menu_button: rusTugma }])
  await tugma({ id: 'cb', from: { id: 23 }, data: 'eslatma:ha', message: { chat: { id: 23 }, message_id: 5 } })
  assert.deepEqual(await tilEp({ til: 'uz' }, ctx(23)), { bor: true })
  assert.deepEqual(menyular().at(-1), { chat_id: 23, menu_button: { type: 'default' } })
  assert.equal((await obunachiniOl(23)).eslatma, true, 'eslatma yoqilganicha qoladi')
  await eslatmaVazifa({}, { task: { name: 'eslatma' } })
  assert.equal(oxirgiMatn(), 'Bugungi karta tayyor.')

  const soni = holat.chaqiruvlar.length
  await tilEp({ til: 'uz' }, ctx(23))
  assert.equal(holat.chaqiruvlar.length, soni, 'til oʻzgarmasa Telegramga murojaat yoʻq')
})

test('menyu tugmasi: umumiysi oʻzbekcha, ruschani tanlagan chatda ruscha; xato botni toʻxtatmaydi', async () => {
  await xabar(shaxsiy(1, '/admin', { language_code: 'ru' }))
  await xabar(shaxsiy(1, '/url https://app1.tgcloud.ai/', { language_code: 'ru' }))
  assert.deepEqual(menyular(), [
    { menu_button: { ...rusTugma, text: 'Ilovani ochish' } },
    { chat_id: 1, menu_button: rusTugma },
  ])
  await tugma({ id: 'cb', from: { id: 24 }, data: 'til:ru', message: { chat: { id: 24 }, message_id: 5 } })
  assert.deepEqual(menyular().at(-1), { chat_id: 24, menu_button: rusTugma })
  await eslatmaEp({ yoq: false, til: 'ru' }, ctx(25))
  assert.deepEqual(menyular().at(-1), { chat_id: 25, menu_button: rusTugma })

  holat.xatolar = (u) => (u === 'setChatMenuButton' ? new BotApiError(400, 'chat not found') : undefined)
  await xabar(shaxsiy(26, '/start', { language_code: 'ru' }))
  assert.match(holat.yuborilgan().at(-1).text, /9:00/)
})

test('endpoint eslatma: bot yoza olmasa yoqilmaydi', async () => {
  holat.xatolar = (u) => (u === 'sendMessage' ? new BotApiError(403, 'Forbidden: bot was blocked by the user') : undefined)
  await rad(eslatmaEp({ yoq: true }, ctx(21)), 'YOZIB_BOLMAYDI')
  assert.deepEqual(await holatEp({}, ctx(21)), { eslatma: false })
})

test('endpoint ochirish qatorni oʻchiradi', async () => {
  await eslatmaEp({ yoq: true }, ctx(22))
  assert.deepEqual(await ochirishEp({}, ctx(22)), { ochirildi: true })
  assert.equal(await obunachiniOl(22), null)
})

test('endpoint xato: admin chatiga oddiy matn, ism-familiyasiz; chegaralar', async () => {
  await rad(xatoEp({ matn: 'x', joy: 'profil' }, ctx(30)), 'ADMIN_YOQ')
  await xabar(shaxsiy(1, '/admin'))
  holat.chaqiruvlar = []
  await rad(xatoEp({ matn: '   ', joy: 'profil' }, ctx(30)), 'BOSH')

  await xatoEp({ matn: '<b>' + 'a'.repeat(600), joy: '6oy_tana.normal_holat[0]', til: 'uz' }, ctx(30))
  const [x] = holat.yuborilgan()
  assert.equal(x.chat_id, 1)
  assert.ok(!('parse_mode' in x))
  assert.match(x.text, /Joy: 6oy_tana\.normal_holat\[0\]\nTil: uz\n\n<b>a+$/)
  assert.equal(x.text.split('\n\n')[1].length, 500)
  assert.doesNotMatch(x.text, /30/)

  for (let i = 0; i < 4; i++) await xatoEp({ matn: 'y', joy: 'profil' }, ctx(30))
  await rad(xatoEp({ matn: 'z', joy: 'profil' }, ctx(30)), 'KOP')
})

async function obunachilarQosh(soni, eslatma = true, boshi = 100) {
  for (let i = 0; i < soni; i++) {
    await db.insert(obunachilar).values({ tgId: boshi + i, til: 'uz', eslatma })
  }
}

const vazifaCtx = { task: { name: 'eslatma' } }

test('kunlik eslatma: 25 tadan, davomini navbatga qoʻyadi, hisoblaydi', async () => {
  await obunachilarQosh(60)
  await obunachilarQosh(5, false, 1000)
  await eslatmaVazifa({}, vazifaCtx)
  assert.equal(holat.yuborilgan().length, 25)
  assert.equal(holat.yuborilgan()[0].text, 'Bugungi karta tayyor.')
  let [keyingi] = holat.navbat
  assert.equal(keyingi.kirish.dan, 124)
  assert.deepEqual(keyingi.sozlama, { delay: 1 })

  holat.navbat = []
  await eslatmaVazifa(keyingi.kirish, vazifaCtx)
  ;[keyingi] = holat.navbat
  holat.navbat = []
  await eslatmaVazifa(keyingi.kirish, vazifaCtx)
  assert.equal(holat.navbat.length, 0)
  const qabul = holat.yuborilgan().map((x) => x.chat_id)
  assert.equal(qabul.length, 60)
  assert.equal(new Set(qabul).size, 60)
  assert.ok(qabul.every((id) => id < 1000), 'eslatmani yoqmaganlarga bormaydi')
  assert.equal(await kv.get(`hisob:yuborildi:${keyingi.kirish.sana}`), 60)
})

test('kunlik eslatma: bir kunda ikki marta boshlanmaydi', async () => {
  await obunachilarQosh(3)
  await eslatmaVazifa({}, vazifaCtx)
  await eslatmaVazifa({}, vazifaCtx)
  assert.equal(holat.yuborilgan().length, 3)
})

test('kunlik eslatma: 403 — roʻyxatdan chiqadi; 429 — kutib davom etadi', async () => {
  await obunachilarQosh(5)
  holat.xatolar = (u, p) => {
    if (u !== 'sendMessage') return
    if (p.chat_id === 101) return new BotApiError(403, 'Forbidden: bot was blocked by the user')
    if (p.chat_id === 103) return new BotApiError(429, 'Too Many Requests', { retry_after: 7 })
  }
  await eslatmaVazifa({}, vazifaCtx)
  assert.equal(await obunachiniOl(101), null)
  assert.deepEqual(holat.yuborilgan().map((x) => x.chat_id), [100, 102])
  const [keyingi] = holat.navbat
  assert.equal(keyingi.kirish.dan, 102)
  assert.deepEqual(keyingi.sozlama, { delay: 7 })

  holat.xatolar = null
  holat.navbat = []
  await eslatmaVazifa(keyingi.kirish, vazifaCtx)
  assert.deepEqual(holat.yuborilgan().map((x) => x.chat_id), [100, 102, 103, 104])
  assert.equal(await kv.get(`hisob:yuborildi:${keyingi.kirish.sana}`), 4)
})

test('Toshkent sanasi UTC+5 boʻyicha', () => {
  // 2026-12-09 20:00 UTC = 2026-12-10 01:00 Toshkent
  assert.equal(toshkentSanasi(Date.UTC(2026, 11, 9, 20) / 1000), '2026-12-10')
  assert.equal(toshkentSanasi(Date.UTC(2026, 11, 9, 18, 59) / 1000), '2026-12-09')
})

test('aloqa akkaunti ilova va botda bir xil, ishlab chiquvchi nomi bilan birga', () => {
  const { akkaunt, dasturchi } = JSON.parse(readFileSync(new URL('../../kontent/aloqa.json', import.meta.url), 'utf8'))
  assert.equal(ALOQA, akkaunt)
  assert.match(akkaunt, /^$|^[A-Za-z][A-Za-z0-9_]{4,31}$/, '@ siz yoziladi')
  assert.equal(Boolean(akkaunt), Boolean(dasturchi), 'ikkalasi birga toʻldiriladi')
})
