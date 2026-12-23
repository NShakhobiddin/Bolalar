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
| 15 | Nunito da ʻ belgisi keng edi («boʻlyapti» da oraliq) | Toraytirildi: ʻ va ʼ «Polapon Tutuq» shriftidan olinadi (`docs/dizayn.md`, Shrift) |
| 5 | Rasmlar: narsa belgilarini kim chizadi | Vaqtincha Claude chizdi: 33 narsa va 24 «Savol» belgisi (`dizayn/belgilar/`). Rassom toʻplami kelsa almashtiriladi |
| 7 | Qisqa matnlar | Oʻzbekcha toʻliq yozildi, hammasi `qoralama`: 319 koʻnikma, 160 mashgʻulot, 33 afsona, 31 natija, 48 tashvish |
| 20 | Rus tili | 2026-12-10: `kontent/ru/` toʻliq (xuddi shu sonlar, `qoralama`), «Batafsil» va 119 manba nomi ham ruscha; interfeys, yosh nomlari va koʻplik shakllari, kirill Nunito, ruscha qidiruv; botda ham yoqildi. Mutaxassis tekshiruvi ochiq (22) |
| 10 | Savol yorliqlari | 48 tashvishga yorliq yozildi (`kontent/uz/savollar.json`); mutaxassis koʻradi |
| 21 | Kontentni mustaqil qayta oʻqish | 2026-12-10: toʻrt tekshiruvchi 543 band va 48 tashvishni bazaga solishtirdi, 135 izoh. Raqam yoki yosh chegarasi buzilgani topilmadi. Saralab 105 tuzatish kiritildi: 15 va 18 oyda «Hali soʻz aytmaydi», «Hali yurmaydi» endi sariq va shifokorga (`yosh_boyicha`); «Sariqlik» sariq; 10 sariq tashvish shifokor yoki psixologga yoʻnaltiradi; CDC ga juda yaqin 18 jumla oʻz soʻzimiz bilan; misolga toraygan savollar kengaytirildi; 3 ta solishtirma savol olib tashlandi |

## Hali ochiq

| № | Savol | Qayerda |
|---|---|---|
| 3 | Nom: Polaponim, bot: @polaponim_bot. Qolgani: tovar belgisi boʻshligini tekshirish | Egasi, TZ 12.9 |
| 4 | Logo tayyor (`dizayn/logo/`). Qolgani: rasmiy maskot; belgi hozir vaqtinchalik polapon rasmidan chizilgan | Egasi, TZ 12.8 |
| 8 | Mutaxassislar: pediatr, bolalar psixologi, logoped, rusiyzabon muharrir | TZ 12.12 |
| 12 | Haqiqiy telefonda va Telegram ichida sinash. Bot joylandi va Main Mini App sozlandi, ilova Telegramda ochildi (2026-12-10): https://app9185021642.tgcloud.ai/. Qolgani: `/admin`, `/url`, eslatma, «Xato haqida xabar», `/stat`, ekranlar | TZ 10, 6-bosqich |
| 18 | BotFather qadamlari: bot yaratish, Serverless ni yoqish, CLI tokeni, Mini App manzili | TZ 7.7, egasi |
| 19 | «Oʻsish» savollari: 319 koʻnikmadan 200 tasi «Ha / Hali yoʻq» savoliga aylantirildi, kuzatib boʻlmaydiganlari (masalan refleks, «oʻzini tanishi», «koʻproq tushunadi») savolsiz qoldirildi. Tanlovni mutaxassis koʻrishi kerak | Pediatr |
| 22 | Rus matnini rusiyzabon mutaxassis tekshiradi: atamalar, moslashtirilgan misollar va qisqartirilgan joylar roʻyxati `docs/rus-tarjima-izohlari.md` da | Rusiyzabon muharrir, logoped |
| 23 | Maxfiylik siyosati qoralamasi (`docs/maxfiylik-siyosati.md`, uz + ru): yurist koʻradi, 6 ta savol oxirida | Yurist, egasi |
| 24 | Kunlik oʻyinlar tadqiqoti (`docs/tadqiqot/reports/`) boʻyicha bazaga takliflar, egasi tasdiqlashi kerak: tadqiqotdagi yangi oʻyinlar va 28 kunlik reja. `q_termometr` svetofor ranglarini ishlatadi | Egasi, pediatr, psixolog, logoped |
| 25 | Oʻlchamlar (`olchamlar.json`): 1) JSST jadvallari notijoriy foydalanish uchun ochiq, ilova pullik boʻlsa yoki reklama qoʻyilsa JSST ruxsati kerak; 2) pediatr koʻradi: «Shifokorga qachon?» matni, bosh aylanasi izohi, muddatidan oldin tugʻilgan bola jumlasi; 3) Sogʻliqni saqlash vazirligining 145-buyrugʻi (2007) shu jadvallarni belgilaganini tasdiqlash | Egasi, pediatr |
| 26 | Ekran chegarasi: ilovada «18 oygacha ekran tavsiya etilmaydi». JSST 2019: 2 yoshgacha tavsiya etilmaydi. AAP 2026: qatʼiy yosh yoʻq, baʼzan qisqa sifatli video zarar qilmaydi. 18 oylik kartada esa «ota-ona xohlasa, sifatli kontent va kattalar bilan birga» deyilgan. Qaysi chegara qolishini pediatr aytadi | Pediatr |
| 28 | Metod hukmlari. Mutaxassis toʻldiradigan jadval: `docs/tekshiruv/metod-hukmlari.xlsx` (`python3 skriptlar/metod_jadval.py` yasaydi), har metod yonida alohida savol bor. (`metodlar.json`, `hukm`; 2026-12-22 dan ilovada, «Savol»da koʻrinadi, qisqa jumlalari `kontent/uz/metodlar.json`): Doman, Ibuka va Zaysev «tavsiya etilmaydi»; massaj, imo tili, Valdorf va boshqalar «ehtiyotkorlik bilan». Hukmlar toʻgʻrimi? Doman kartasi rivojlanishida qiyinchilik bor bolalarning ota-onalari uchun yetarlicha muloyimmi? | Pediatr, psixolog, logoped |
| 29 | «Savol»dagi 48 javob: pediatr jadvali tasdiqlangan, dizayn ishi sabab toʻxtatib turilgan. Topilmalar, jumladan 9 ta xavfsizlik masalasi: `docs/tekshiruv/savol-topilmalari.md` | Egasi, pediatr |
| 30 | Yangi dizayn: egasi Nastarin va Iliqni birlashtirishni soʻradi, **Birlashgan** variant tayyor (2026-12-23). Shu asosda 5 ta bosh ekran prototipi berildi (Hikoya, Kartalar, Mozaika, Yoʻl, Polapon), egasi tanlaydi. Bu bilan birga oʻzgaradi: tokenlar, shrift (Inter Tight), konturning olib tashlanishi, toʻrt yoʻnalishning bosh ekranda koʻrinishi, 15 soʻz qoidasi, bosqich nomlari. Tahlil: `docs/tadqiqot/dizayn-tahlili.md`, rasmlar: `dizayn/prototiplar/` | Egasi |
| 31 | Yosh qamrovi: hozir 0–8 yosh. Tavsiya (2026-12-23): 1-versiya 0–6 yosh (6 yoshga toʻlguncha), asosiy urgʻu 0–3 yosh; 6–8 yosh bazada qoladi, keyin ochiladi. Sabab: CDC koʻnikmalar roʻyxati 5 yoshda tugaydi, 228 mashgʻulotdan faqat 11 tasi 6 yoshdan boshlanadi, mutaxassis tekshiradigan karta 80 tadan 65 taga tushadi. Tasdiqlansa: tugʻilgan sana chegarasi, bot tavsifi, maxfiylik siyosati va texnik topshiriq oʻzgaradi | Egasi |
| 27 | `f_massaj` afsonasi: Cochrane sharhida (2013) boʻyga taʼsir saqlangan, qolgani ishonchsiz. Bizda massaj koʻp tayinlanadi. Matn yetarlicha ehtiyotkormi? | Pediatr |
| 21 | Qayta oʻqishdan qolgan, mutaxassis hal qiladigan savollar: «Boʻgʻilish», «Choʻkish», «Yoʻl» qizil holati («darhol tez yordam») oldini olish haqida qidirgan onaga ham chiqadi; «Tik» yashilmi yoki sariq; «depressiya» qidiruvi «Ona kayfiyati» kartasiga olib boradi (sariq, 2 haftadan oshsa shifokorga); 18 oy savoli «uchta soʻz aytadi» (manbada «uch va undan koʻp aytishga urinadi»); CDC ga yaqinlik chegarasi (2–4 soʻzli koʻnikmalar oʻzgarmagan) | Pediatr, psixolog |
