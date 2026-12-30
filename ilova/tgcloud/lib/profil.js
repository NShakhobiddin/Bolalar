// Bot profili: buyruqlar roʻyxati, tavsif va qisqa tavsif. Matnlar docs/bot-profil.md dagi bilan
// bir xil (sinov tekshiradi). Chegaralar: tavsif 0–512, qisqa tavsif 0–120 belgi (Bot API).

import { api } from 'sdk'
import { ASOSIY_TIL } from './matnlar.js'

export const PROFIL = {
  uz: {
    qisqa: '0–6 yoshli bola rivoji: har kuni bitta karta va bitta oʻyin. Onalar uchun, oʻzbek va rus tilida.',
    tavsif:
      'Polaponim — 0–6 yoshli bola rivoji boʻyicha onalar uchun kunlik yordamchi.\n\nHar kuni bolangiz yoshiga mos:\n— bitta karta: bugun nima boʻlyapti, nima sinab koʻrish mumkin;\n— bitta oʻyin: bola bilan birga, qadamma-qadam;\n— savol: tashvishingizni tanlang, qisqa javob oling;\n— oʻsish: rivojlanish bosqichlarini kuzating.\n\nXohlasangiz, har kuni soat 9:00 da eslatma yuboramiz.\n\nMatnlar dalilga asoslangan bilim bazasidan olingan, mutaxassislar hali tekshirmagan. Ilova shifokor oʻrnini bosmaydi.',
    buyruqlar: { start: 'Boshlash', stop: 'Eslatmani oʻchirish', til: 'Tilni tanlash' },
  },
  ru: {
    qisqa: 'Развитие ребёнка 0–6 лет: каждый день одна карточка и одна игра. Для мам, на узбекском и русском.',
    tavsif:
      'Polaponim — ежедневный помощник для мам о развитии ребёнка от 0 до 6 лет.\n\nКаждый день по возрасту вашего ребёнка:\n— одна карточка: что сейчас происходит и что можно попробовать;\n— одна игра: вместе с ребёнком, шаг за шагом;\n— вопрос: выберите, что беспокоит, и получите короткий ответ;\n— рост: следите за этапами развития.\n\nПо желанию напомним каждый день в 9:00.\n\nТексты взяты из базы знаний, основанной на доказательствах. Специалисты их ещё не проверили. Приложение не заменяет врача.',
    buyruqlar: { start: 'Начать', stop: 'Отключить напоминание', til: 'Выбрать язык' },
  },
}

/** Asosiy til hammaga (til kodisiz), qolganlari oʻz tilidagi Telegramga qoʻyiladi. */
export async function profilniQoy() {
  for (const [til, p] of Object.entries(PROFIL)) {
    const kod = til === ASOSIY_TIL ? {} : { language_code: til }
    await api.setMyCommands({
      commands: Object.entries(p.buyruqlar).map(([command, description]) => ({ command, description })),
      ...kod,
    })
    await api.setMyShortDescription({ short_description: p.qisqa, ...kod })
    await api.setMyDescription({ description: p.tavsif, ...kod })
  }
}
