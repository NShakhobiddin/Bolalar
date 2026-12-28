# Maxfiylik siyosati (qoralama)

> **Qoralama.** Yurist hali koʻrmagan. Matn ilovaning hozirgi kodiga qarab yozilgan (2026-12-10, jins qatori 2026-12-22, qahramonlar koʻrinishi va til qatori 2026-12-28):
> `ilova/src/saqlash.ts`, `ilova/tgcloud/`. Kod oʻzgarsa, bu matn ham yangilanadi.
> Pastda: yurist uchun savollar. Ilovaga va BotFather ga faqat yurist koʻrgandan keyin qoʻyiladi.
>
> **Ungacha nima amal qiladi** (rasmiy sahifalardan, 2026-12-28): oʻz siyosati boʻlmagan har bot va Mini App ga Telegramning
> [standart siyosati](https://telegram.org/privacy-tpa) avtomatik qoʻllanadi, ilova sozlamalarida unga tugma ham oʻzi chiqadi.
> Demak, ilovani ochishga bu toʻsiq emas. Lekin standart matn bizga mosligiga oʻzimiz javobgarmiz; oʻz siyosatimiz
> BotFather da koʻrsatilgach, standarti oʻrniga oʻshanisi amal qiladi
> ([bot dasturchilari shartlari](https://telegram.org/tos/bot-developers), 4-boʻlim).

Ikki til: [Oʻzbekcha](#ozbekcha) · [Русский](#русский)

---

## Oʻzbekcha

**Polaponim: maxfiylik siyosati**
Kuchga kirgan sana: ____ (yurist tasdiqlagach)

Polaponim — 0–6 yoshli bola rivojlanishi boʻyicha kunlik maslahat beradigan Telegram ilovasi va bot.
Biz imkon qadar kam maʼlumot olamiz va bola haqidagi maʼlumotni oʻz serverimizga yubormaymiz.

### 1. Siz kiritadigan maʼlumot va u qayerda turadi

| Maʼlumot | Qayerda | Kim koʻradi |
|---|---|---|
| Bola ismi (ixtiyoriy), tugʻilgan sanasi | Telegram CloudStorage — Telegram serverlarida, sizning Telegram hisobingizga bogʻlangan; nusxasi telefoningiz xotirasida | Faqat ilova, sizning telefoningizda. Bizning serverimizga yuborilmaydi |
| Bola qizmi yoki oʻgʻilmi (ixtiyoriy, «Oʻlchamlar» jadvali va oʻyin rasmlaridagi bola koʻrinishi uchun) | Xuddi shunday | Xuddi shunday |
| «Oʻsish» javoblari («Ha / Hali yoʻq»), tekshirilgan sana | Xuddi shunday | Xuddi shunday |
| Ogohlantirish koʻrilganmi, oʻyin rasmlaridagi qahramonlar koʻrinishi | Xuddi shunday | Xuddi shunday |
| Ilova tili | Xuddi shunday; botdan foydalansangiz, serverda ham (2-boʻlim) | Ilova va bot: eslatma shu tilda keladi |

Ilova Telegramdan tashqarida (brauzerda, sayt orqali) ochilsa, bu maʼlumot faqat shu qurilma brauzerida saqlanadi.

### 2. Bot va eslatma uchun serverda nima saqlanadi

Kunlik eslatma ishlashi uchun Telegram Serverless bazasida bitta qator turadi:

- Telegram ID raqamingiz;
- tanlangan til;
- eslatma yoqilganmi;
- botga qoʻshilgan vaqt.

Bu qatorda bola haqida hech narsa yoʻq. Bundan tashqari:

- kuniga nechta eslatma yuborilgani — faqat umumiy son, kimga ekani yozilmaydi, 30 kundan keyin oʻchadi;
- spamdan himoya uchun Telegram ID bir soatgacha vaqtinchalik xotirada turadi (eslatma tasdigʻi, xato xabarlari soni).

Ilova ochilganda Telegram unga ismingiz, username, profil rasmingiz va Telegram tilini ham beradi.
Biz ulardan faqat tilni ishlatamiz, qolganini saqlamaymiz.

### 3. «Xato haqida xabar»

Siz yozgan matn, ilovadagi joy (masalan, qaysi karta) va til egasining Telegram chatiga yuboriladi.
Ismingiz va Telegram ID ingiz qoʻshilmaydi. Xabar bizning bazamizda saqlanmaydi, lekin egasining
Telegram chatida xabar sifatida qoladi. Xabarga bola haqida shaxsiy maʼlumot yozmang.

### 4. Nima qilmaymiz

- Analitika, reklama va kuzatuv vositalari yoʻq.
- Telefon raqami, joylashuv, rasm, kontaktlar soʻralmaydi.
- Maʼlumot sotilmaydi va boshqalarga berilmaydi.
- Ilova tashxis qoʻymaydi va shifokor oʻrnini bosmaydi.

### 5. Boshqa xizmatlar

- **Telegram** ilova va bot ishlaydigan platforma; Telegram oʻz maxfiylik siyosati asosida ishlaydi.
  Ilova ochilganda Telegram skripti (telegram.org) yuklanadi.
- **GitHub Pages** saytni joylaydi; GitHub server jurnallarida IP manzil boʻlishi mumkin.
- «Manbalar» havolasini bossangiz, tashqi sayt ochiladi va oʻsha saytning qoidalari amal qiladi.
- Shriftlar va matnlar ilovaning oʻzida, boshqa saytdan yuklanmaydi.

### 6. Maʼlumotni oʻchirish

- **Profil → «Maʼlumotlarimni oʻchirish»**: bola maʼlumoti va barcha javoblar Telegram CloudStorage dan
  va telefondan oʻchadi, serverdagi qator ham oʻchadi.
- **/stop** buyrugʻi: eslatma toʻxtaydi (qator qoladi: til va «eslatma oʻchiq»).
- **Botni bloklash**: serverdagi qator avtomatik oʻchadi.
- Siz haqingizda serverda nima saqlanganini soʻrashingiz mumkin: 30 kun ichida javob beramiz (aloqa: 8-boʻlim).

### 7. Bolalar haqida

Ilova ota-onalar uchun. Bola maʼlumotini ota-ona kiritadi va uni istalgan vaqtda oʻchira oladi.
Ism majburiy emas: istasangiz, laqab yozing yoki boʻsh qoldiring.

### 8. Oʻzgarishlar va aloqa

Siyosat oʻzgarsa, yangi sana bilan shu yerda chiqadi; muhim oʻzgarish boʻlsa, bot orqali xabar beramiz.
Savol va soʻrovlar uchun: ____ (aloqa manzili — egasi kiritadi). «Xato haqida xabar» ismsiz keladi, unga javob yoza olmaymiz.

---

## Русский

**Polaponim: политика конфиденциальности**
Дата вступления в силу: ____ (после проверки юристом)

Polaponim — приложение и бот в Telegram с ежедневными советами о развитии ребёнка от 0 до 6 лет.
Мы собираем как можно меньше данных и не отправляем данные о ребёнке на свой сервер.

### 1. Что вы вводите и где это хранится

| Данные | Где | Кто видит |
|---|---|---|
| Имя ребёнка (необязательно), дата рождения | Telegram CloudStorage — на серверах Telegram, привязано к вашему аккаунту; копия в памяти телефона | Только приложение на вашем телефоне. На наш сервер не отправляется |
| Девочка или мальчик (необязательно, для таблицы «Вес и рост» и вида ребёнка на картинках игр) | Там же | Так же |
| Ответы в разделе «Рост» («Да / Пока нет»), дата проверки | Там же | Так же |
| Просмотрено ли предупреждение, вид героев на картинках игр | Там же | Так же |
| Язык приложения | Там же; если вы пользуетесь ботом, то и на сервере (раздел 2) | Приложение и бот: напоминание приходит на этом языке |

Если приложение открыто вне Telegram (в браузере, через сайт), эти данные хранятся только в браузере этого устройства.

### 2. Что хранится на сервере для бота и напоминаний

Чтобы работали ежедневные напоминания, в базе Telegram Serverless хранится одна строка:

- ваш Telegram ID;
- выбранный язык;
- включено ли напоминание;
- время подключения к боту.

В этой строке нет данных о ребёнке. Кроме того:

- сколько напоминаний отправлено за день — только общее число, без получателей, удаляется через 30 дней;
- для защиты от спама Telegram ID до одного часа хранится во временной памяти (подтверждение напоминания, число сообщений об ошибке).

При открытии приложения Telegram передаёт ему также ваше имя, username, фото профиля и язык Telegram.
Мы используем из этого только язык, остальное не храним.

### 3. «Сообщить об ошибке»

Ваш текст, место в приложении (например, какая карточка) и язык отправляются в Telegram-чат владельца.
Ваше имя и Telegram ID не добавляются. Сообщение не хранится в нашей базе, но остаётся в Telegram-чате
владельца. Не пишите в сообщении личные данные ребёнка.

### 4. Чего мы не делаем

- Нет аналитики, рекламы и средств отслеживания.
- Не запрашиваем номер телефона, геолокацию, фото, контакты.
- Не продаём и не передаём данные другим.
- Приложение не ставит диагнозы и не заменяет врача.

### 5. Другие сервисы

- **Telegram** — платформа, на которой работают приложение и бот; Telegram действует по своей политике
  конфиденциальности. При открытии приложения загружается скрипт Telegram (telegram.org).
- **GitHub Pages** размещает сайт; в журналах серверов GitHub может быть IP-адрес.
- Ссылки в разделе «Источники» открывают внешние сайты, там действуют их правила.
- Шрифты и тексты находятся в самом приложении и не загружаются с других сайтов.

### 6. Удаление данных

- **Профиль → «Удалить мои данные»**: данные ребёнка и все ответы удаляются из Telegram CloudStorage
  и с телефона, строка на сервере тоже удаляется.
- **Команда /stop**: напоминания прекращаются (строка остаётся: язык и «напоминание выключено»).
- **Блокировка бота**: строка на сервере удаляется автоматически.
- Вы можете спросить, какие данные о вас хранятся на сервере: ответим в течение 30 дней (контакт: раздел 8).

### 7. О детях

Приложение предназначено для родителей. Данные о ребёнке вводит родитель и может удалить их в любой момент.
Имя не обязательно: можно написать прозвище или оставить поле пустым.

### 8. Изменения и контакты

Если политика изменится, новая версия с датой появится здесь; о важных изменениях сообщим через бота.
Вопросы и запросы: ____ (контакт — указывает владелец). «Сообщить об ошибке» приходит без имени, ответить на него мы не можем.

---

## Yurist uchun savollar

1. **Maʼlumotni Oʻzbekistonda saqlash.** «Shaxsga doir maʼlumotlar toʻgʻrisida»gi qonun (2019) va keyingi
   oʻzgartishlardagi mahalliy saqlash talabi bizga taalluqlimi: Telegram ID va til Telegram serverlarida
   turadi, bola maʼlumoti foydalanuvchining Telegram CloudStorage ida. Roʻyxatdan oʻtish (operator reyestri) kerakmi?
2. **Rossiya foydalanuvchilari.** Ruscha versiya Rossiyadagi onalarga ham chiqsa, 152-FZ talablari
   (lokalizatsiya, rozilik shakli) qoʻllanadimi?
3. **Bola maʼlumoti.** Ota-ona kiritgan bola ismi va tugʻilgan sanasi uchun alohida rozilik kerakmi
   yoki ilovadagi ogohlantirish va shu siyosat yetarlimi?
4. **Telegram qoidalari.** Biz [standart siyosat](https://telegram.org/privacy-tpa) va
   [dasturchi shartlari](https://telegram.org/tos/bot-developers) bilan solishtirdik (2026-12-28), quyidagi jadval.
   Yurist tasdiqlasin: bu matn ularga zid emasmi va oʻz siyosatimiz kerakmi yoki standarti yetadimi?
5. **Aloqa va operator.** Siyosatda kim operator sifatida koʻrsatiladi (jismoniy shaxs yoki tashkilot),
   qaysi aloqa manzili yoziladi.
6. **Tibbiy masʼuliyat.** «Shifokor oʻrnini bosmaydi» va «mutaxassis hali tekshirmagan» ogohlantirishlari
   yetarlimi, alohida foydalanish shartlari (ommaviy oferta) kerakmi?

## Telegram talablari bilan solishtirish (2026-12-28)

| Talab | Qayerda | Bizda |
|---|---|---|
| Siyosat oson topiladigan boʻlsin | Shartlar, 4 | Bor: Telegram ilova sozlamalarida tugmani oʻzi chiqaradi |
| Faqat xizmatga kerakli maʼlumot yigʻilsin | Shartlar, 4.3; siyosat, 5.1 | Mos: bazada toʻrtta ustun, analitika yoʻq |
| Soʻrov boʻlsa maʼlumot oʻchirilsin | Shartlar, 4.2 | Mos: «Maʼlumotlarimni oʻchirish», botni bloklash |
| Soʻralmagan xabar yuborilmasin | Shartlar, 5.2 (b) | Mos: eslatma faqat ona yoqsa keladi, `/stop` bor |
| Odam oʻz maʼlumoti nusxasini soʻray olsin, javob 30 kun ichida | Siyosat, 7.3–7.4 | **Yetishmaydi:** javob yozsa boʻladigan aloqa manzili yoʻq, «Xato haqida xabar» ismsiz keladi |
| Dasturchi kimligi koʻrsatilsin | Siyosat, 3.1 | **Yetishmaydi:** botda ham, ilovada ham yozilmagan (5-savol) |
| Maʼlumot sizib chiqsa, xabar berilsin | Shartlar, 4.4 (b) | Matnda yoʻq, yurist jumlasini aytadi |

Sayt (GitHub Pages) Telegramdan tashqarida, standart siyosat unga tegishli emas. U yerda bizning serverimiz yoʻq, maʼlumot brauzerda qoladi.
