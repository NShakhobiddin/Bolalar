// Doimiy sozlamalar (kv): admin, ilova manzili, kunlik hisoblagich.

import { api, cache, kv } from 'sdk'
import { ASOSIY_TIL, m } from './matnlar.js'

const ADMIN = 'sozlama:admin'
const ILOVA_URL = 'sozlama:ilova_url'
const BOT_NOMI = 'bot:username'

export async function adminniOl() {
  return kv.get(ADMIN)
}

/** Birinchi soʻragan admin boʻladi (TZ 7.3). Qaytaradi: true — hozir admin boʻldi. */
export async function adminBolish(tgId) {
  return kv.add(ADMIN, { tgId, chatId: tgId })
}

export async function adminmi(tgId) {
  const admin = await adminniOl()
  return Boolean(admin && admin.tgId === tgId)
}

export async function ilovaManzili() {
  return kv.get(ILOVA_URL)
}

export async function ilovaManziliniQoy(url) {
  await kv.set(ILOVA_URL, url)
}

/**
 * Chatdagi menyu tugmasi. Umumiysi oʻzbekcha (`chatId` berilmaydi). Boshqa tildagi odamning chatiga
 * alohida qoʻyiladi, oʻzbekchaga qaytsa yana umumiysi chiqadi. Tugma qoʻyilmasa ham bot ishlayveradi.
 */
export async function menyuTili(chatId, til = ASOSIY_TIL) {
  const url = await ilovaManzili()
  if (!url) return
  const umumiy = chatId === undefined
  const tugma =
    umumiy || til !== ASOSIY_TIL
      ? { type: 'web_app', text: m(til, 'ochish'), web_app: { url } }
      : { type: 'default' }
  try {
    await api.setChatMenuButton(umumiy ? { menu_button: tugma } : { chat_id: chatId, menu_button: tugma })
  } catch (xato) {
    console.warn('setChatMenuButton', xato?.description ?? xato)
  }
}

/** Toshkent sanasi (UTC+5, yozgi vaqt yoʻq): «2026-12-10». */
export function toshkentSanasi(soniya = Math.floor(Date.now() / 1000)) {
  return new Date((soniya + 5 * 3600) * 1000).toISOString().slice(0, 10)
}

/** Hisoblagich 30 kun turadi (kv ttl chegarasi). */
const HISOB_MUDDATI = 30 * 24 * 3600

export async function yuborildiHisobi(sana, n) {
  if (n > 0) await kv.incr(`hisob:yuborildi:${sana}`, n, { ttl: HISOB_MUDDATI })
}

export async function yuborildi(sana) {
  return (await kv.get(`hisob:yuborildi:${sana}`)) ?? 0
}

/**
 * «Ilovani ochish» tugmasi. Ilova manzili saqlangan boʻlsa — Mini App tugmasi,
 * boʻlmasa botning asosiy Mini App havolasi (t.me/<bot>?startapp).
 */
export async function ochishTugmasi(til) {
  const matn = m(til, 'ochish')
  const url = await ilovaManzili()
  if (url) return { text: matn, web_app: { url } }
  let nom = await cache.get(BOT_NOMI)
  if (!nom) {
    nom = (await api.getMe()).username
    await cache.set(BOT_NOMI, nom, { ttl: 86400 })
  }
  return { text: matn, url: `https://t.me/${nom}?startapp` }
}
