// Obunachilar jadvali bilan ishlash: faqat tg_id, til va eslatma.

import { db } from 'sdk'
import { eq } from 'sdk/db'
import { obunachilar } from '../schema.js'
import { tilniTanla } from './matnlar.js'

export async function obunachiniOl(tgId) {
  return db.select().from(obunachilar).where(eq(obunachilar.tgId, tgId)).get()
}

/** Yangi obunachini qoʻshadi; bor boʻlsa oʻzgartirmaydi. Qaytaradi: qator. */
export async function obunachiniQosh(tgId, tilKodi) {
  await db
    .insert(obunachilar)
    .values({ tgId, til: tilniTanla(tilKodi), eslatma: false })
    .onConflictDoNothing({ target: obunachilar.tgId })
  return obunachiniOl(tgId)
}

/** Eslatmani yoqadi yoki oʻchiradi; qator yoʻq boʻlsa yaratadi. */
export async function eslatmaniQoy(tgId, yoq, tilKodi) {
  const qator = { tgId, til: tilniTanla(tilKodi), eslatma: Boolean(yoq) }
  const ozgarish = { eslatma: Boolean(yoq) }
  if (tilKodi) ozgarish.til = qator.til
  await db
    .insert(obunachilar)
    .values(qator)
    .onConflictDoUpdate({ target: obunachilar.tgId, set: ozgarish })
  return Boolean(yoq)
}

export async function tilniQoy(tgId, tilKodi) {
  const til = tilniTanla(tilKodi)
  await db
    .insert(obunachilar)
    .values({ tgId, til, eslatma: false })
    .onConflictDoUpdate({ target: obunachilar.tgId, set: { til } })
  return til
}

/** Foydalanuvchini roʻyxatdan butunlay chiqaradi (botni bloklaganda, «Maʼlumotlarimni oʻchirish»). */
export async function obunachiniOchir(tgId) {
  await db.delete(obunachilar).where(eq(obunachilar.tgId, tgId))
}
