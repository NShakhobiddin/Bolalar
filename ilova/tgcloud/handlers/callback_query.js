// Inline tugmalar: eslatma «Ha / Kerak emas» va til tanlash.

import { api } from 'sdk'
import { m, YOQILGAN_TILLAR } from '../lib/matnlar.js'
import { obunachiniOl, eslatmaniQoy, tilniQoy } from '../lib/obunachi.js'
import { menyuTili } from '../lib/sozlama.js'

export default async function (sorov) {
  const tgId = sorov.from.id
  const [tur, qiymat] = String(sorov.data ?? '').split(':')
  const qator = await obunachiniOl(tgId)
  let til = qator?.til ?? 'uz'
  let javob

  if (tur === 'eslatma' && (qiymat === 'ha' || qiymat === 'yoq')) {
    const yoq = qiymat === 'ha'
    await eslatmaniQoy(tgId, yoq)
    javob = m(til, yoq ? 'eslatma_yoqildi' : 'eslatma_ochirildi')
  } else if (tur === 'til' && YOQILGAN_TILLAR.includes(qiymat)) {
    til = await tilniQoy(tgId, qiymat)
    await menyuTili(tgId, til)
    javob = m(til, 'til_tanlandi')
  }

  await api.answerCallbackQuery({ callback_query_id: sorov.id })
  if (!javob || !sorov.message) return

  // Savol xabari natija bilan almashadi, tugmalar yoʻqoladi: ikki marta bosilmaydi.
  try {
    await api.editMessageText({
      chat_id: sorov.message.chat.id,
      message_id: sorov.message.message_id,
      text: javob,
    })
  } catch (xato) {
    if (xato?.code !== 400) throw xato // 400: xabar eskirgan yoki matn oʻzgarmagan
  }
}
