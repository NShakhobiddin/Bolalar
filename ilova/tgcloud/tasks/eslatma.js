// Kunlik eslatma (jadval: tgcloud.jsonc, har kuni 04:00 UTC = 09:00 Toshkent).
// Bir ishga tushishda 25 kishiga yuboradi, davomini oʻzi navbatga qoʻyadi.
// Kirish: { dan?: oxirgi tg_id, sana?: 'YYYY-MM-DD', majburiy?: true }.

import { db, kv, tasks } from 'sdk'
import { and, asc, eq, gt } from 'sdk/db'
import { obunachilar } from '../schema.js'
import { m } from '../lib/matnlar.js'
import { obunachiniOchir } from '../lib/obunachi.js'
import { ochishTugmasi, toshkentSanasi, yuborildiHisobi } from '../lib/sozlama.js'
import { yubor, yozibBolmaydi } from '../lib/yuborish.js'

const TOPLAM = 25

export default async function (kirish, ctx) {
  const nom = ctx.task?.name || 'eslatma'
  const sana = typeof kirish.sana === 'string' ? kirish.sana : toshkentSanasi()
  const davom = Number.isSafeInteger(kirish.dan)
  const dan = davom ? kirish.dan : 0

  // Bir kunda ikki marta boshlanmasin (qoʻlda ishga tushirilsa ham).
  if (!davom && !kirish.majburiy) {
    const birinchi = await kv.add(`eslatma:boshlandi:${sana}`, 1, { ttl: 2 * 86400 })
    if (!birinchi) return
  }

  const qatorlar = await db
    .select({ tgId: obunachilar.tgId, til: obunachilar.til })
    .from(obunachilar)
    .where(and(eq(obunachilar.eslatma, true), gt(obunachilar.tgId, dan)))
    .orderBy(asc(obunachilar.tgId))
    .limit(TOPLAM)
    .all()

  const tugmalar = {}
  let soni = 0
  let oxirgi = dan
  for (const q of qatorlar) {
    tugmalar[q.til] ??= await ochishTugmasi(q.til)
    try {
      await yubor(q.tgId, m(q.til, 'eslatma_matn'), [[tugmalar[q.til]]])
      soni++
    } catch (xato) {
      if (xato?.code === 429) {
        // Telegram sekinlashtirishni soʻradi: shu odamdan keyinroq davom etamiz.
        await yuborildiHisobi(sana, soni)
        const kutish = Math.max(1, Math.ceil(Number(xato.parameters?.retry_after) || 5))
        await tasks.enqueue(nom, { dan: oxirgi, sana }, { delay: kutish })
        return
      }
      if (yozibBolmaydi(xato) || chatYoq(xato)) await obunachiniOchir(q.tgId)
      else console.warn('eslatma yuborilmadi', q.tgId, xato?.code, xato?.description)
    }
    oxirgi = q.tgId
  }

  await yuborildiHisobi(sana, soni)
  if (qatorlar.length === TOPLAM) await tasks.enqueue(nom, { dan: oxirgi, sana }, { delay: 1 })
}

/** 400: chat topilmadi yoki akkaunt oʻchirilgan — bu odamga endi yozib boʻlmaydi. */
function chatYoq(xato) {
  return xato?.code === 400 && /chat not found|user is deactivated/i.test(String(xato.description))
}
