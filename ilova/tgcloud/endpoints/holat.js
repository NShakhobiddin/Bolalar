// Profil oynasi: eslatma yoqilganmi.

import { obunachiniOl } from '../lib/obunachi.js'

export default async function (_kirish, ctx) {
  const qator = await obunachiniOl(ctx.initData.user.id)
  return { eslatma: Boolean(qator?.eslatma) }
}
