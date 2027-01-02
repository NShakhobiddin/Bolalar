// Bot matnlari. Ilova matnlari kontent/<til>/interfeys.json da; bot ularni oʻqiy olmaydi
// (tgcloud/ dan tashqaridagi fayl serverga bormaydi), shuning uchun shu yerda turadi.
// Ruscha matnni rusiyzabon mutaxassis tekshirishi kerak (CLAUDE.md).

/** Ishlayotgan tillar. Rus kontenti tayyor boʻlganda 'ru' qoʻshiladi (TZ T4). */
export const YOQILGAN_TILLAR = ['uz', 'ru']

/** Til aniqlanmaganda va botning umumiy menyu tugmasida. */
export const ASOSIY_TIL = 'uz'

/** Onalar yozadigan akkaunt, @ siz. Ilovadagisi bilan bir xil: kontent/aloqa.json. */
export const ALOQA = ''

const MATNLAR = {
  uz: {
    salom:
      'Assalomu alaykum! Polaponim har kuni bolangiz yoshiga mos bitta karta koʻrsatadi: bugun nima boʻlyapti va bola bilan nima qilish mumkin.\n\nIlova shifokor oʻrnini bosmaydi. Matnlarni mutaxassis hali tekshirmagan.',
    ochish: 'Ilovani ochish',
    eslatma_savol: 'Har kuni soat 9:00 da (Toshkent vaqti) eslatma yuborilsinmi?',
    eslatma_ha: 'Ha, yuborilsin',
    eslatma_yoq: 'Kerak emas',
    eslatma_yoqildi: 'Yaxshi, har kuni soat 9:00 da eslataman. Oʻchirish: /stop',
    eslatma_ochirildi: 'Eslatma oʻchirildi. Qayta yoqish: /start',
    eslatma_holat_yoqiq: 'Eslatma yoqilgan: har kuni soat 9:00 da. Oʻchirish: /stop',
    eslatma_matn: 'Bugungi karta tayyor.',
    til_savol: 'Tilni tanlang:',
    til_tanlandi: 'Til: oʻzbekcha.',
    til_bitta: 'Hozircha faqat oʻzbek tili bor. Rus tili tayyorlanmoqda.',
    yordam:
      'Ilovani ochish uchun tugmani bosing.\n\n/start — boshlash\n/stop — eslatmani oʻchirish\n/til — tilni tanlash',
    yordam_aloqa: 'Savol yoki taklif boʻlsa, yozing: @{akkaunt}',
    admin_boldi: 'Siz admin boʻldingiz. Ilovadagi xato xabarlari shu chatga keladi.',
    admin_bor: 'Admin allaqachon belgilangan.',
    admin_siz: 'Siz adminsiz.',
    url_saqlandi: 'Ilova manzili saqlandi: {url}',
    url_xato: 'Manzil https:// bilan boshlanishi kerak. Masalan: /url https://app123.tgcloud.ai/',
    profil_qoyildi: 'Bot tavsifi va buyruqlar yangilandi (oʻzbekcha va ruscha).',
    profil_xato: 'Bot tavsifini yangilab boʻlmadi. {sabab}',
    stat: 'Obunachilar: {jami}\nEslatma yoqilgan: {yoqilgan}\nBugun yuborilgan: {bugun}\nKecha yuborilgan: {kecha}',
    xato_sarlavha: 'Xato haqida xabar',
    xato_joy: 'Joy',
    xato_til: 'Til',
  },
  ru: {
    salom:
      'Здравствуйте! Polaponim каждый день показывает одну карточку по возрасту вашего ребёнка: что сейчас происходит и чем можно заняться вместе.\n\nПриложение не заменяет врача. Тексты ещё не проверены специалистами.',
    ochish: 'Открыть приложение',
    eslatma_savol: 'Присылать напоминание каждый день в 9:00 (по Ташкенту)?',
    eslatma_ha: 'Да, присылать',
    eslatma_yoq: 'Не нужно',
    eslatma_yoqildi: 'Хорошо, буду напоминать каждый день в 9:00. Отключить: /stop',
    eslatma_ochirildi: 'Напоминание отключено. Включить снова: /start',
    eslatma_holat_yoqiq: 'Напоминание включено: каждый день в 9:00. Отключить: /stop',
    eslatma_matn: 'Карточка на сегодня готова.',
    til_savol: 'Выберите язык:',
    til_tanlandi: 'Язык: русский.',
    til_bitta: 'Пока доступен только узбекский язык. Русский готовится.',
    yordam:
      'Чтобы открыть приложение, нажмите кнопку.\n\n/start — начать\n/stop — отключить напоминание\n/til — выбрать язык',
    yordam_aloqa: 'Вопросы и предложения: @{akkaunt}',
    admin_boldi: 'Вы администратор. Сообщения об ошибках из приложения будут приходить в этот чат.',
    admin_bor: 'Администратор уже назначен.',
    admin_siz: 'Вы администратор.',
    url_saqlandi: 'Адрес приложения сохранён: {url}',
    url_xato: 'Адрес должен начинаться с https://. Например: /url https://app123.tgcloud.ai/',
    profil_qoyildi: 'Описание бота и команды обновлены (на узбекском и русском).',
    profil_xato: 'Не удалось обновить описание бота. {sabab}',
    stat: 'Подписчики: {jami}\nНапоминание включено: {yoqilgan}\nОтправлено сегодня: {bugun}\nОтправлено вчера: {kecha}',
    xato_sarlavha: 'Сообщение об ошибке',
    xato_joy: 'Место',
    xato_til: 'Язык',
  },
}

/** Til tugmalaridagi nomlar: har til oʻz nomi bilan. */
export const TIL_NOMLARI = { uz: 'Oʻzbekcha', ru: 'Русский' }

/** Ishlayotgan tilni qaytaradi; notanish yoki oʻchiq til oʻzbekchaga tushadi. */
export function tilniTanla(kod) {
  const qisqa = String(kod ?? '').slice(0, 2).toLowerCase()
  return YOQILGAN_TILLAR.includes(qisqa) ? qisqa : ASOSIY_TIL
}

/** Matn: `m('ru', 'stat', { jami: 3 })`. */
export function m(til, kalit, qiymatlar = {}) {
  const matn = MATNLAR[til]?.[kalit] ?? MATNLAR.uz[kalit] ?? kalit
  return matn.replace(/\{(\w+)\}/g, (_, k) => String(qiymatlar[k] ?? ''))
}
