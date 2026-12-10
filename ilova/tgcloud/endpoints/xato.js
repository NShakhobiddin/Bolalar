// «Xato haqida xabar»: ona yozgan matn egasining admin chatiga boradi (TZ K5).
// Kirish: { matn, joy, til }. Kim yozgani yuborilmaydi; xabar bazada saqlanmaydi.

import { cache, EndpointError } from 'sdk'
import { m } from '../lib/matnlar.js'
import { adminniOl } from '../lib/sozlama.js'
import { yubor, qisqart } from '../lib/yuborish.js'

const MATN_UZUNLIGI = 500
const JOY_UZUNLIGI = 120
const SOATIGA = 5

export default async function (kirish, ctx) {
  const matn = String(kirish.matn ?? '').trim().slice(0, MATN_UZUNLIGI)
  if (!matn) throw new EndpointError('Matn boʻsh', { code: 'BOSH' })
  const joy = String(kirish.joy ?? '').trim().slice(0, JOY_UZUNLIGI) || '—'
  const til = String(kirish.til ?? '').trim().slice(0, 5) || '—'

  const admin = await adminniOl()
  if (!admin) throw new EndpointError('Admin belgilanmagan', { code: 'ADMIN_YOQ' })

  const soni = await cache.incr(`xato:soni:${ctx.initData.user.id}`, 1, { ttl: 3600 })
  if (soni > SOATIGA) throw new EndpointError('Juda koʻp xabar', { code: 'KOP' })

  // Oddiy matn (parse_mode yoʻq): ona yozgani belgi sifatida chiqadi, HTML sifatida emas.
  const xabar = [
    m('uz', 'xato_sarlavha'),
    `${m('uz', 'xato_joy')}: ${joy}`,
    `${m('uz', 'xato_til')}: ${til}`,
    '',
    matn,
  ].join('\n')
  await yubor(admin.chatId, qisqart(xabar))
  return { yuborildi: true }
}
