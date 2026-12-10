// Profil oynasi: eslatmani yoqish yoki oʻchirish, tilni saqlash.
// Kirish: { yoq: boolean, til?: 'uz' | 'ru' }. Javob: { eslatma: boolean }.

import { cache, EndpointError } from 'sdk'
import { m, tilniTanla } from '../lib/matnlar.js'
import { eslatmaniQoy } from '../lib/obunachi.js'
import { yubor, yozibBolmaydi } from '../lib/yuborish.js'

export default async function (kirish, ctx) {
  if (typeof kirish.yoq !== 'boolean') {
    throw new EndpointError('yoq: true yoki false boʻlishi kerak', { code: 'NOTOGRI_KIRISH' })
  }
  const tgId = ctx.initData.user.id
  const tilKodi = typeof kirish.til === 'string' ? kirish.til : ctx.initData.user.language_code
  await eslatmaniQoy(tgId, kirish.yoq, tilKodi)

  // Yoqilganda chatga tasdiq boradi: bot yoza olishini shu yerda bilamiz.
  // Bir soatda bir martadan koʻp emas, tez-tez bosilsa chat toʻlib ketmasin.
  const kalit = `eslatma:tasdiq:${tgId}`
  if (kirish.yoq && (await cache.add(kalit, 1, { ttl: 3600 }))) {
    try {
      await yubor(tgId, m(tilniTanla(tilKodi), 'eslatma_yoqildi'))
    } catch (xato) {
      if (!yozibBolmaydi(xato)) throw xato
      await eslatmaniQoy(tgId, false)
      await cache.delete(kalit)
      throw new EndpointError('Bot sizga yoza olmaydi', { code: 'YOZIB_BOLMAYDI' })
    }
  }
  return { eslatma: kirish.yoq }
}
