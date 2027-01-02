# Ochiq savollar

Asosiy roʻyxat endi texnik topshiriqda: `docs/texnik-topshiriq.md`, 12-boʻlim (har savol tavsiya bilan). Bu yerda faqat qisqa holat.

## Hal qilinganlar (2026-12-09 va 2026-12-10)

| № | Savol | Qaror |
|---|---|---|
| 1 | Konsepsiya tasdiqlanganmi? | Ha: Bugun, Savol, Oʻsish 1-versiyaga kiradi |
| 2 | Stek | Vite + React + TypeScript |
| 6 | Bola yoshi qanday soʻraladi va qayerda saqlanadi? | Tugʻilgan sana; Telegram CloudStorage (TZ 5.2, 7.2) |
| 9 | Boʻsh karta | Xato yozilgan edi: boʻsh karta `12oy_qalb`, `15oy_qalb` emas. Ataylab: CDC ning 12 oylik roʻyxatida bu soha yoʻq (TZ 6.4) |
| 11 | Oʻsish savollari soni va tartibi | Hozirgi nuqtaning muhitsiz barcha koʻnikmalari, 10–19 ta; natija qoidasi TZ 5.5 da (mutaxassis tasdiqlaydi) |
| 14 | Oddiy apostrof | Ekranga chiqarishda avtomatik oʻgiriladi (TZ 6.4) |
| 13 | Tungi rejim | 1-versiyada bor, Telegram mavzusiga ergashadi |
| 16 | Bot va hosting texnologiyasi | Telegram Serverless, kod GitHub da (TZ 7) |
| 17 | Ochiq chiqarishdan oldin pediatr tekshiruvi | Kutilmaydi; «Qoralama» belgisi bilan ochiladi (TZ 11, 1-xavf) |
| 15 | Nunito da ʻ belgisi keng edi | Ahamiyatini yoʻqotdi: yangi shrift Inter Tight da ʻ va ʼ toʻgʻri chiqadi (2026-12-24) |
| 5 | Rasmlar: narsa belgilarini kim chizadi | Vaqtincha Claude chizdi: 33 narsa va 24 «Savol» belgisi (`dizayn/belgilar/`). Rassom toʻplami kelsa almashtiriladi |
| 7 | Qisqa matnlar | Oʻzbekcha toʻliq yozildi, hammasi `qoralama`: 319 koʻnikma, 160 mashgʻulot, 33 afsona, 31 natija, 48 tashvish |
| 20 | Rus tili | 2026-12-10: `kontent/ru/` toʻliq (xuddi shu sonlar, `qoralama`), «Batafsil» va 119 manba nomi ham ruscha; interfeys, yosh nomlari va koʻplik shakllari, kirill Nunito, ruscha qidiruv; botda ham yoqildi. Mutaxassis tekshiruvi ochiq (22) |
| 10 | Savol yorliqlari | 55 tashvishga yorliq yozildi (`kontent/uz/savollar.json`); mutaxassis koʻradi |
| 21 | Kontentni mustaqil qayta oʻqish | 2026-12-10: toʻrt tekshiruvchi 543 band va 48 tashvishni bazaga solishtirdi, 135 izoh. Raqam yoki yosh chegarasi buzilgani topilmadi. Saralab 105 tuzatish kiritildi: 15 va 18 oyda «Hali soʻz aytmaydi», «Hali yurmaydi» endi sariq va shifokorga (`yosh_boyicha`); «Sariqlik» sariq; 10 sariq tashvish shifokor yoki psixologga yoʻnaltiradi; CDC ga juda yaqin 18 jumla oʻz soʻzimiz bilan; misolga toraygan savollar kengaytirildi; 3 ta solishtirma savol olib tashlandi |
| 30 | Yangi dizayn | 2026-12-24: «Hikoya» tanlandi va ilovaga koʻchirildi (`docs/qarorlar.md`, 48) |

## Hali ochiq

| № | Savol | Qayerda |
|---|---|---|
| 3 | Nom: Polaponim, bot: @polaponim_bot. Qolgani: tovar belgisi boʻshligini tekshirish | Egasi, TZ 12.9 |
| 4 | Logo tayyor (`dizayn/logo/`). Qolgani: rasmiy maskot; belgi hozir vaqtinchalik polapon rasmidan chizilgan | Egasi, TZ 12.8 |
| 8 | Mutaxassislar: pediatr, bolalar psixologi, logoped, rusiyzabon muharrir. Xabarlar va holati: `docs/tekshiruv/xabarlar.md`. Pediatrga yuborildi (egasi, 2027-01-02), javob kutilmoqda | TZ 12.12 |
| 12 | Haqiqiy telefonda va Telegram ichida sinash. Bot joylandi va Main Mini App sozlandi, ilova Telegramda ochildi (2026-12-10): https://app9185021642.tgcloud.ai/. `/admin`, `/url` va «Xato haqida xabar» ishladi (egasi tasdiqladi, 2026-12-28). Ekranlar koʻrib chiqildi, `/profil` ishladi (egasi, 2026-12-30), 9:00 dagi eslatma keldi (egasi, 2026-12-31). Qolgani: `/stat`, haqiqiy Android telefon (egasi iPhone da koʻrdi) | TZ 10, 6-bosqich |
| 32 | Yopiq sinov: kimlarni chaqirish va qachon boshlash. Taklif xabari (uz, ru), haftalik reja va savollar tayyor: `docs/yopiq-sinov.md` | Egasi, TZ 10, 9-bosqich |
| 18 | BotFather qadamlari. Bot, Serverless, CLI tokeni va Mini App manzili tayyor; tavsif va buyruqlar `/profil` bilan qoʻyildi (egasi, 2026-12-30). Qolgani: tavsif rasmini almashtirish (`docs/bot-profil.md`) | Egasi |
| 19 | «Oʻsish» savollari va natija qoidasi. Mutaxassis toʻldiradigan jadval: `docs/tekshiruv/osish-savollari.xlsx` (`python3 skriptlar/osish_jadval.py` yasaydi): qoida haqida 12 savol, natija matnlari, 0–5 yoshdagi 166 savol (21 tasida alohida savol), bosqich nomlari. CDC asl matni jonli sahifa bilan solishtirildi (2026-12-24): 159 koʻnikmaning hammasi mos. Asosiy topilmalar: bogʻliq boʻlmagan ikki «Hali yoʻq» ham qizil beradi; «Avval qila olgan narsasini qila olmay qoldi» eng oxirida soʻraladi; 15–17 oylik bola yurmasa, «Savol» yashil, «Oʻsish» sariq deydi; yangi tugʻilganda isitmaning oʻzi qizil belgilar orasida yoʻq. Manbadan torroq yozilgan 5 savol tuzatildi (2026-12-24, egasi): 1,5 yosh «uchta soʻz», 2 yosh «zina» va «qopqoq», 4 yosh «ovqat yoki suv», 5 yosh «qoida yoki navbat» | Pediatr, psixolog, logoped |
| 22 | Rus matnini rusiyzabon mutaxassis tekshiradi: atamalar, moslashtirilgan misollar va qisqartirilgan joylar roʻyxati `docs/rus-tarjima-izohlari.md` da | Rusiyzabon muharrir, logoped |
| 23 | Maxfiylik siyosati qoralamasi (`docs/maxfiylik-siyosati.md`, uz + ru): yurist koʻradi, 6 ta savol oxirida. Telegram talablari bilan solishtirildi (2026-12-28): ungacha Telegramning standart siyosati amal qiladi. Aloqa uchun alohida akkaunt ochiladi (egasi, 2026-12-29; matnlari `docs/bot-profil.md` da). Akkaunt ochildi (egasi, 2027-01-02), ilova va botda joyi tayyor (`kontent/aloqa.json`). Egasidan: @nomi va ishlab chiquvchi nomi | Yurist, egasi |
| 24 | Kunlik oʻyinlar tadqiqoti (`docs/tadqiqot/reports/`) boʻyicha bazaga takliflar, egasi tasdiqlashi kerak: tadqiqotdagi yangi oʻyinlar va 28 kunlik reja. `q_termometr` svetofor ranglarini ishlatadi | Egasi, pediatr, psixolog, logoped |
| 25 | Oʻlchamlar (`olchamlar.json`): 1) JSST jadvallari notijoriy foydalanish uchun ochiq, ilova pullik boʻlsa yoki reklama qoʻyilsa JSST ruxsati kerak; 2) pediatr koʻradi: «Shifokorga qachon?» matni, bosh aylanasi izohi, muddatidan oldin tugʻilgan bola jumlasi; 3) Sogʻliqni saqlash vazirligining 145-buyrugʻi (2007) shu jadvallarni belgilaganini tasdiqlash | Egasi, pediatr |
| 26 | Ekran chegarasi: ilovada «18 oygacha ekran tavsiya etilmaydi». JSST 2019: 2 yoshgacha tavsiya etilmaydi. AAP 2026: qatʼiy yosh yoʻq, baʼzan qisqa sifatli video zarar qilmaydi. 18 oylik kartada esa «ota-ona xohlasa, sifatli kontent va kattalar bilan birga» deyilgan. Qaysi chegara qolishini pediatr aytadi | Pediatr |
| 28 | Metod hukmlari. Mutaxassis toʻldiradigan jadval: `docs/tekshiruv/metod-hukmlari.xlsx` (`python3 skriptlar/metod_jadval.py` yasaydi), har metod yonida alohida savol bor. (`metodlar.json`, `hukm`; 2026-12-22 dan ilovada, «Savol»da koʻrinadi, qisqa jumlalari `kontent/uz/metodlar.json`): Doman, Ibuka va Zaysev «tavsiya etilmaydi»; massaj, imo tili, Valdorf va boshqalar «ehtiyotkorlik bilan». Hukmlar toʻgʻrimi? Doman kartasi rivojlanishida qiyinchilik bor bolalarning ota-onalari uchun yetarlicha muloyimmi? | Pediatr, psixolog, logoped |
| 29 | «Savol»dagi 55 javob. Mutaxassis toʻldiradigan jadval: `docs/tekshiruv/savol-javoblari.xlsx` (`python3 skriptlar/savol_jadval.py` yasaydi): har javob yonida alohida savol, xavfsizlikka oid 22 tasi boshida, oxirida 9 umumiy savol. 21 va 26-savollarning «Savol»ga oid qismi ham shu yerda. Topilmalar: `docs/tekshiruv/savol-topilmalari.md` | Pediatr, psixolog, logoped |
| 31 | Yosh bosqichlari nomlari (`kontent/uz/bosqichlar.json`, 13 ta: «Ilk kulgi», «Tayanchsiz oʻtirish» va boshqalar) hamda toʻrt yoʻnalishga boʻlinish (`kontent/yonalishlar.json`): nom tashvish uygʻotmaydimi? Bosqich nomlari `osish-savollari.xlsx` ning «Yoshlar» varagʻida | Psixolog, pediatr |
| 27 | `f_massaj` afsonasi: Cochrane sharhida (2013) boʻyga taʼsir saqlangan, qolgani ishonchsiz. Bizda massaj koʻp tayinlanadi. Matn yetarlicha ehtiyotkormi? | Pediatr |
| 33 | 2026-12-29 auditidan qolgan bahsli joylar: `docs/tekshiruv/audit-2026-12-29.md`. Yetti shoshilinch mavzu (yiqilish, kuyish, zaharlanish, tutqanoq, ich ketishi, toshma, yoʻtal) 2026-12-30 da bazaga va ilovaga `qoralama` holatida qoʻshildi (57-qaror). Manbalar bir-biriga toʻgʻri kelmagan 13 savol pediatrga: `docs/tekshiruv/shoshilinch-mavzular.md`, `savol-javoblari.xlsx` ning 16–22-qatorlari | Pediatr, psixolog |
| 34 | 0–6 oy uchun 12 ta «Bilib qoʻying» jumlasi egasi tasdigʻi bilan bazaga va ilovaga qoʻshildi (2027-01-02, 61-qaror). Mutaxassisga 8 savol ochiq, yuborishga tayyor xabar: `docs/tekshiruv/xabarlar.md`, 5-boʻlim. Beshik mavzusi alohida, avval pediatr bilan | Pediatr, psixolog |
| 35 | 6 oy – 2 yosh uchun 15 ta «Bilib qoʻying» jumlasi egasi tasdigʻi bilan bazaga va ilovaga qoʻshildi (2027-01-02, 62-qaror). Mutaxassisga 13 savol ochiq, shu jumladan bir yoshgacha sigir suti (JSST va AAP farq qiladi). Yuborishga tayyor xabar: `docs/tekshiruv/xabarlar.md`, 6-boʻlim | Pediatr, psixolog, logoped |
| 36 | 3–6 yosh uchun 18 ta «Bilib qoʻying» jumlasi egasi tasdigʻi bilan bazaga va ilovaga qoʻshildi (2027-01-02, 63-qaror). Mutaxassisga 9 savol ochiq: pediatrga 4 ta, psixologga 5 ta. Yuborishga tayyor xabar: `docs/tekshiruv/xabarlar.md`, 7-boʻlim | Pediatr, psixolog |
| 21 | Qayta oʻqishdan qolgan, mutaxassis hal qiladigan savollar: «Boʻgʻilish», «Choʻkish», «Yoʻl» rangi qizil (yozuvi yumshatildi, 2026-12-29), oldini olish haqida qidirgan onaga ham chiqadi; «Tik» yashilmi yoki sariq; «depressiya» qidiruvi «Ona kayfiyati» kartasiga olib boradi (sariq, 2 haftadan oshsa shifokorga); CDC ga yaqinlik chegarasi (2–4 soʻzli koʻnikmalar oʻzgarmagan) | Pediatr, psixolog |
