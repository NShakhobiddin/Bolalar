// Bot xabarlari uchun umumiy yordamchilar.

import { api } from 'sdk'

/** Xabar yuboradi. Tugmalar qatorma-qator: [[{ text, ... }], ...]. */
export async function yubor(chatId, matn, tugmalar) {
  const xabar = { chat_id: chatId, text: matn, link_preview_options: { is_disabled: true } }
  if (tugmalar) xabar.reply_markup = { inline_keyboard: tugmalar }
  return api.sendMessage(xabar)
}

/** Bot foydalanuvchiga yoza olmaydi: bloklagan yoki hech qachon boshlamagan (403). */
export function yozibBolmaydi(xato) {
  return xato?.code === 403
}

/** Matnni Telegram chegarasiga sigʻdiradi (4096 belgi). */
export function qisqart(matn, uzunlik = 4000) {
  const s = String(matn ?? '')
  return s.length > uzunlik ? s.slice(0, uzunlik - 1) + '…' : s
}
