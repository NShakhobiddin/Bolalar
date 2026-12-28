// Ilovada tanlangan til botga ham yetadi: eslatma va menyu tugmasi shu tilda boʻladi (TZ F1, T4).
// Kirish: { til: 'uz' | 'ru' }. Javob: { bor } — odam bot roʻyxatida bormi. Yoʻq boʻlsa hech narsa yozilmaydi.

import { EndpointError } from 'sdk'
import { YOQILGAN_TILLAR } from '../lib/matnlar.js'
import { obunachiniOl, tilniQoy } from '../lib/obunachi.js'
import { menyuTili } from '../lib/sozlama.js'

export default async function (kirish, ctx) {
  if (!YOQILGAN_TILLAR.includes(kirish.til)) {
    throw new EndpointError('Notanish til', { code: 'NOTOGRI_KIRISH' })
  }
  const tgId = ctx.initData.user.id
  const qator = await obunachiniOl(tgId)
  if (!qator) return { bor: false }
  if (qator.til !== kirish.til) {
    await tilniQoy(tgId, kirish.til)
    await menyuTili(tgId, kirish.til)
  }
  return { bor: true }
}
