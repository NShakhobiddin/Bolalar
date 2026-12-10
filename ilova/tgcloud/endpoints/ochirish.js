// «Maʼlumotlarimni oʻchirish»: bazadagi qator oʻchadi (TZ F5).
// CloudStorage ni ilovaning oʻzi tozalaydi.

import { obunachiniOchir } from '../lib/obunachi.js'

export default async function (_kirish, ctx) {
  await obunachiniOchir(ctx.initData.user.id)
  return { ochirildi: true }
}
