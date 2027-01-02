// Shaxsiy chatdagi xabarlar: /start, /stop, /til, /stat, /admin, /url, /profil.
// Guruhlarda bot jim turadi.

import { db } from 'sdk'
import { eq } from 'sdk/db'
import { obunachilar } from '../schema.js'
import { ALOQA, ASOSIY_TIL, m, tilniTanla, YOQILGAN_TILLAR, TIL_NOMLARI } from '../lib/matnlar.js'
import { obunachiniOl, obunachiniQosh, eslatmaniQoy } from '../lib/obunachi.js'
import { profilniQoy } from '../lib/profil.js'
import {
  adminBolish,
  adminmi,
  ilovaManziliniQoy,
  menyuTili,
  ochishTugmasi,
  toshkentSanasi,
  yuborildi,
} from '../lib/sozlama.js'
import { yubor } from '../lib/yuborish.js'

export default async function (xabar) {
  if (xabar.chat?.type !== 'private' || !xabar.from || xabar.from.is_bot) return
  const tgId = xabar.from.id
  const [bosh = '', ...qolgan] = String(xabar.text ?? '').trim().split(/\s+/)
  const buyruq = bosh.toLowerCase().replace(/@\w+$/, '')
  const qator = await obunachiniOl(tgId)
  const til = qator?.til ?? tilniTanla(xabar.from.language_code)

  switch (buyruq) {
    case '/start':
      return boshlash(tgId, xabar.from.language_code)
    case '/stop':
      await eslatmaniQoy(tgId, false)
      return yubor(tgId, m(til, 'eslatma_ochirildi'))
    case '/til':
      return tilSavoli(tgId, til)
    case '/admin':
      return admin(tgId, til)
    case '/stat':
      if (!(await adminmi(tgId))) return yordam(tgId, til)
      return statistika(tgId, til)
    case '/url':
      if (!(await adminmi(tgId))) return yordam(tgId, til)
      return manzil(tgId, til, qolgan[0])
    case '/profil':
      if (!(await adminmi(tgId))) return yordam(tgId, til)
      return profil(tgId, til)
    default:
      return yordam(tgId, til)
  }
}

async function boshlash(tgId, tilKodi) {
  const qator = await obunachiniQosh(tgId, tilKodi)
  const til = qator?.til ?? tilniTanla(tilKodi)
  if (til !== ASOSIY_TIL) await menyuTili(tgId, til)
  await yubor(tgId, m(til, 'salom'), [[await ochishTugmasi(til)]])
  if (qator?.eslatma) return yubor(tgId, m(til, 'eslatma_holat_yoqiq'))
  return yubor(tgId, m(til, 'eslatma_savol'), [
    [
      { text: m(til, 'eslatma_ha'), callback_data: 'eslatma:ha' },
      { text: m(til, 'eslatma_yoq'), callback_data: 'eslatma:yoq' },
    ],
  ])
}

async function tilSavoli(tgId, til) {
  if (YOQILGAN_TILLAR.length < 2) return yubor(tgId, m(til, 'til_bitta'))
  return yubor(
    tgId,
    m(til, 'til_savol'),
    [YOQILGAN_TILLAR.map((kod) => ({ text: TIL_NOMLARI[kod], callback_data: `til:${kod}` }))],
  )
}

async function yordam(tgId, til) {
  const matn = m(til, 'yordam') + (ALOQA ? `\n\n${m(til, 'yordam_aloqa', { akkaunt: ALOQA })}` : '')
  return yubor(tgId, matn, [[await ochishTugmasi(til)]])
}

async function admin(tgId, til) {
  if (await adminBolish(tgId)) return yubor(tgId, m(til, 'admin_boldi'))
  if (await adminmi(tgId)) return yubor(tgId, m(til, 'admin_siz'))
  return yubor(tgId, m(til, 'admin_bor'))
}

async function statistika(tgId, til) {
  const bugun = Math.floor(Date.now() / 1000)
  const [jami, yoqilgan, bugunSoni, kechaSoni] = await Promise.all([
    db.$count(obunachilar),
    db.$count(obunachilar, eq(obunachilar.eslatma, true)),
    yuborildi(toshkentSanasi(bugun)),
    yuborildi(toshkentSanasi(bugun - 86400)),
  ])
  return yubor(tgId, m(til, 'stat', { jami, yoqilgan, bugun: bugunSoni, kecha: kechaSoni }))
}

/** /profil — bot tavsifi, qisqa tavsifi va buyruqlar roʻyxati (uz, ru) Telegramga qoʻyiladi. */
async function profil(tgId, til) {
  try {
    await profilniQoy()
  } catch (xato) {
    console.warn('profil', xato?.description ?? xato)
    return yubor(tgId, m(til, 'profil_xato', { sabab: xato?.description ?? '' }))
  }
  return yubor(tgId, m(til, 'profil_qoyildi'))
}

/** /url https://app123.tgcloud.ai/ — Mini App manzili; menyu tugmasi ham shu manzilni ochadi. */
async function manzil(tgId, til, url) {
  let toza
  try {
    toza = new URL(String(url ?? ''))
  } catch {
    return yubor(tgId, m(til, 'url_xato'))
  }
  if (toza.protocol !== 'https:') return yubor(tgId, m(til, 'url_xato'))
  await ilovaManziliniQoy(toza.href)
  await menyuTili()
  if (til !== ASOSIY_TIL) await menyuTili(tgId, til)
  return yubor(tgId, m(til, 'url_saqlandi', { url: toza.href }))
}
