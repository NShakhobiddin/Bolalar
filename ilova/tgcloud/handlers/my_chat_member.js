// Foydalanuvchi botni bloklasa, u roʻyxatdan chiqariladi (TZ K4).

import { obunachiniOchir } from '../lib/obunachi.js'

export default async function (yangilanish) {
  if (yangilanish.chat?.type !== 'private') return
  if (yangilanish.new_chat_member?.status === 'kicked') {
    await obunachiniOchir(yangilanish.from.id)
  }
}
