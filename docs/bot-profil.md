# Bot profili: @polaponim_bot

BotFather ga qoʻyiladigan matn va rasmlar. Uzunliklar Telegram chegarasidan tekshirilgan (Bot API: `setMyDescription` 0–512, `setMyShortDescription` 0–120 belgi; core.telegram.org/bots/api, 2026-12-14).

Matnlar ilovadagi ogohlantirishlar bilan bir xil maʼnoda: shifokor oʻrnini bosmaydi, mutaxassislar hali tekshirmagan (`kontent/uz/interfeys.json`: `kirish.ogoh1`, `kirish.ogoh2`, `profil.haqida_matn`). Ruscha matnni rusiyzabon mutaxassis tekshiradi.

Yosh 0–8 dan 0–6 ga oʻzgardi (egasi, 2026-12-24). Qisqa tavsif, tavsif va buyruqlarni botning oʻzi qoʻyadi: admin botga `/profil` yuboradi (oʻzbekcha hammaga, ruscha Telegrami rus tilidagilarga). Matn oʻzgarsa: `ilova/tgcloud/lib/profil.js` ham yangilanadi (sinov solishtiradi), joylangach yana `/profil`.

## Nom

`Polaponim`

## Qisqa tavsif (About, /setabouttext, 120 belgigacha)

Profil sahifasida va bot havolasi ulashilganda chiqadi.

**uz** (96):

```
0–6 yoshli bola rivoji: har kuni bitta karta va bitta oʻyin. Onalar uchun, oʻzbek va rus tilida.
```

**ru** (97):

```
Развитие ребёнка 0–6 лет: каждый день одна карточка и одна игра. Для мам, на узбекском и русском.
```

## Tavsif (Description, /setdescription, 512 belgigacha)

Bot bilan boʻsh chatda, «Bu bot nima qila oladi?» ostida chiqadi.

**uz** (491):

```
Polaponim — 0–6 yoshli bola rivoji boʻyicha onalar uchun kunlik yordamchi.

Har kuni bolangiz yoshiga mos:
— bitta karta: bugun nima boʻlyapti, nima sinab koʻrish mumkin;
— bitta oʻyin: bola bilan birga, qadamma-qadam;
— savol: tashvishingizni tanlang, qisqa javob oling;
— oʻsish: rivojlanish bosqichlarini kuzating.

Xohlasangiz, har kuni soat 9:00 da eslatma yuboramiz.

Matnlar dalilga asoslangan bilim bazasidan olingan, mutaxassislar hali tekshirmagan. Ilova shifokor oʻrnini bosmaydi.
```

**ru** (488):

```
Polaponim — ежедневный помощник для мам о развитии ребёнка от 0 до 6 лет.

Каждый день по возрасту вашего ребёнка:
— одна карточка: что сейчас происходит и что можно попробовать;
— одна игра: вместе с ребёнком, шаг за шагом;
— вопрос: выберите, что беспокоит, и получите короткий ответ;
— рост: следите за этапами развития.

По желанию напомним каждый день в 9:00.

Тексты взяты из базы знаний, основанной на доказательствах. Специалисты их ещё не проверили. Приложение не заменяет врача.
```

## Buyruqlar (/setcommands)

Faqat hamma uchun ochiq buyruqlar; `/admin`, `/url`, `/stat`, `/profil` roʻyxatga kirmaydi.

```
start - Boshlash
stop - Eslatmani oʻchirish
til - Tilni tanlash
```

## Rasmlar

| Fayl | Qayerga | Qanday yasaladi |
|---|---|---|
| `dizayn/logo/polaponim-avatar.png` | /setuserpic (profil rasmi), 640x640, Telegram doira qilib kesadi | `skriptlar/logo.py` |
| `dizayn/bot/polaponim-tavsif.png` | Edit Description Picture (boʻsh chatdagi rasm), 640x360 | `node skriptlar/bot_rasm.cjs` |

Tavsif rasmi: chapda logo, oʻngda til tanlash ekranidagi quchoq rasmi (`dizayn/rasmlar/quchoq.svg`). Ikkalasi ham tayyor fayldan olinadi, qoʻlda chizilmaydi.

## BotFather qadamlari (egasi)

Har buyruqdan keyin BotFather botni tanlashni soʻraydi: @polaponim_bot.

1. `/setuserpic` → `polaponim-avatar.png`.
2. `/mybots` → @polaponim_bot → Edit Bot → Edit Description Picture → `polaponim-tavsif.png` (2026-12-30 da yangilandi: ona va bola ilovadagi koʻrinishda).

Tavsif, qisqa tavsif va buyruqlar BotFather da qoʻyilmaydi: @polaponim_bot ga `/profil` yuboriladi (faqat admin, matn oʻzgarganda qayta).

## Aloqa akkaunti (onalar yozadi)

Egasi qarori (2026-12-29): onalar uchun alohida Telegram akkaunt ochiladi. Akkaunt ochildi (egasi, 2027-01-02), @nomi kutilmoqda: `____`.

Manzil va ishlab chiquvchi nomi ikki joyda turadi, sinov ularning bir xilligini tekshiradi: `kontent/aloqa.json` (ilova profilidagi «Bizga yozish») va `ilova/tgcloud/lib/matnlar.js`, `ALOQA` (botning yordam xabari). Boʻsh tursa, ikkalasida ham hech narsa chiqmaydi.

Telegram qoidasi (telegram.org/faq, 2026-12-29): har akkauntga alohida mobil raqam kerak; username lotin harfi, raqam va pastki chiziqdan iborat va hammaga koʻrinadi; raqamni kim koʻrishi Settings → Privacy and Security → Phone Number da, ikki bosqichli himoya shu boʻlimda yoqiladi. Raqam, kod va parol repozitoriyga yoki chatga yozilmaydi.

**Ism:** `Polaponim aloqa`. **Rasm:** `dizayn/logo/polaponim-avatar.png`.

**Bio, uz** (65):

```
Savol va takliflar uchun. Shifokor emasmiz. Ilova: @polaponim_bot
```

**Bio, ru** (62):

```
Вопросы и предложения. Мы не врачи. Приложение: @polaponim_bot
```

**Birinchi javob, uz:**

```
Assalomu alaykum! Bu Polaponim ilovasining aloqa manzili. Xabaringizni oʻqib, javob yozamiz.

Biz shifokor emasmiz: tashxis va davo boʻyicha maslahat bera olmaymiz. Tashvish boʻlsa, shifokorga murojaat qiling. Tutqanoq, nafas qiynalishi yoki boʻgʻilishda darhol 103 yoki 112 ga qoʻngʻiroq qiling.

Iltimos, bolaning surati va tibbiy hujjatlarini yubormang.
```

**Birinchi javob, ru:**

```
Здравствуйте! Это контакт приложения Polaponim. Мы прочитаем ваше сообщение и ответим.

Мы не врачи и не можем советовать по диагнозу и лечению. Если что-то беспокоит, обратитесь к врачу. При судорогах, затруднённом дыхании или удушье сразу звоните 103 или 112.

Пожалуйста, не присылайте фотографии ребёнка и медицинские документы.
```

Tez yordam jumlasi `kontent/uz/natijalar.json` dagi qizil natija bilan bir xil maʼnoda. Ruscha matnni rusiyzabon mutaxassis tekshiradi.

Manzil maʼlum boʻlgach qoʻyiladigan joylar: maxfiylik siyosati, 8-boʻlim (uz va ru); taklif xabari (`docs/yopiq-sinov.md`); ilovada «Xato haqida xabar» yonida koʻrsatish (egasi tasdiqlasa).
