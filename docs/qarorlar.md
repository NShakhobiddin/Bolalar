# Qarorlar tarixi

2026-yil 9-dekabr, claude.ai dagi ish. Tartib bilan.

| № | Nima sinaldi | Natija | Sabab |
|---|---|---|---|
| 1 | 3D sayyora (Three.js), besh qitʼa | Rad | Ogʻir (kutubxona 565 KB), boshqaruvi murakkab, onaning savollariga javob bermaydi |
| 2 | 3D bola figurasi | Rad | Oddiy shakllardan qoʻpol chiqdi; yaxshi model uchun 3D rassom kerak |
| 3 | Oʻyin halqasi: kunlik gul, «Oʻynadik!», maqtov | Rad | Egasi: onalarga oʻyin emas, maʼlumot kerak |
| 4 | Maʼlumot paneli: bosh ekran, uch boʻlimli soha kartasi | Rad | Egasi: matn koʻp, chalkash |
| 5 | Bitta ekran, bitta fikr: Bugun, Savol, Oʻsish | Tanlangan | Kam matn, katta rasm, uch aniq vazifa |
| 6 | Stek: Vite + React + TypeScript (Preact va oddiy HTML bilan solishtirildi) | Tanlangan | Misol va yordam koʻp, keyin dasturchi topish oson; kerak boʻlsa Preact ga oʻtish mumkin |

Rad etilganlar rasmi: `dizayn/avvalgi/`.

## Mahsulot va texnik qarorlar (2026-12-09)

Egasining javoblari. Tafsilot: `docs/texnik-topshiriq.md`.

| № | Mavzu | Qaror |
|---|---|---|
| 7 | Maqsad | Hozir bepul, keyin pullik obuna |
| 8 | 1-versiya doirasi | Bugun, Savol, Oʻsish va kunlik eslatma boti |
| 9 | Bola yoshi | Tugʻilgan sana soʻraladi, yosh avtomatik hisoblanadi |
| 10 | Tillar | Oʻzbek (lotin) va rus |
| 11 | CDC koʻnikmalari | Tarjima koʻrsatilmaydi: mazmuni oʻz soʻzimiz bilan, CDC manba sifatida |
| 12 | Chiqarish | Hammaga ochiq, «Qoralama» belgisi bilan; mutaxassis tekshiruvi parallel |
| 13 | Server | Oʻz serverimiz yoʻq: Telegram imkoniyatlari va serverless funksiya |
| 14 | Rus matnlari | Claude tarjima qiladi, rusiyzabon mutaxassis tekshiradi |
| 15 | Platforma (2026-12-10) | Kod GitHub da, ilova va bot Telegram Serverless da. Cloudflare va Python (aiogram) variantlari olinmadi |
| 16 | Tungi rejim (2026-12-10) | 1-versiyada bor |
| 17 | Ochiq chiqarish (2026-12-10) | Pediatr tekshiruvi kutilmaydi; «Qoralama» belgisi bilan ochiladi |
| 18 | Nom (2026-12-10) | **Polaponim**. Ikki turda nom variantlari koʻrildi (`dizayn/ekranlar/nom-prototiplar.png`, `logo-nom-prototiplar-2.png`); «Polapon Olami» ish nomi edi |
| 19 | Logo (2026-12-10) | Belgi «Yuz»: tuxum poʻchogʻidagi polapon yuzi. Yozuv: «polaponim» kichik harfda, i ning nuqtasi sariq (uch variantdan 2-si: `dizayn/ekranlar/polaponim-logo.png`). Fayllar: `dizayn/logo/` |
| 20 | Sayt (2026-12-10) | GitHub Pages da: https://nshakhobiddin.github.io/Bolalar/. Brauzerda ochiladi, maʼlumot qurilmada qoladi. Telegram ichidagi Mini App esa `https://app<id>.tgcloud.ai/` dan: eslatma tugmasi va «Xato haqida xabar» endpointlari faqat shu hostda ishlaydi |
| 21 | Til tanlash (2026-12-10) | Birinchi ochilishda alohida ekran: «Tilni tanlang / Выберите язык», ikki teng oq tugma (sariq emas: ikki til teng). Telegram tili taxmin sifatida qoladi, chunki oʻzbekzabon ona Telegramni ruscha yoki inglizcha ishlatishi mumkin. Keyin profilda almashtiriladi |
| 22 | Bot (2026-12-10) | @polaponim_bot. Joylash GitHub orqali ham boʻladi: sirlarda faqat CLI tokeni (`TGCLOUD_TOKEN`), bot tokeni hech qayerda yoʻq |
| 23 | Sana tanlash (2026-12-10) | Ochiluvchi roʻyxat oʻrniga aylantiriladigan gʻildirak: kun, oy, yil, beshta qator koʻrinadi, oʻrtadagisi tanlangan. Ostida tanlangan sanadagi yosh («Yoshi: 2 yosh 3 oy») yoki xato. Rasm: `dizayn/ekranlar/0-bola-sanasi.png` |
| 24 | «Oʻyin» boʻlimi (2026-12-11) | Menyuda toʻrtinchi band: Bugun, Oʻyin, Savol, Oʻsish. Egasi uch variantdan (2-varaqni almashtirish, 4-varaq, 4-band) 4-bandni tanladi. Kuniga bitta oʻyin bazadagi 160 mashgʻulotdan tanlangan 110 tasidan (`kontent/oyinlar.json`; parvarish, xavfsizlik va tarbiya maslahatlari kirmaydi). «Oʻynaymiz»: qadamma-qadam rejim (tayyorlanish, qadamlar, «osonroq / qiyinroq»). «Boshqasi»: shu kunning keyingi oʻyini. 3-qarordagi oʻyin mexanikasi (gul, «Oʻynadik!», maqtov) qaytmaydi: hech narsa hisoblanmaydi va saqlanmaydi. Tadqiqot: `docs/tadqiqot/reports/` |
| 25 | Lanka (2026-12-11) | Egasi: kerak emas. Ilovaning hech bir ekranida koʻrsatilmaydi (`kontent/yashirilgan.json`): anʼanaviy lanka ichida qoʻrgʻoshin plastinka boʻladi, bazada ogohlantirish yoʻq. Bazaning oʻzida qoladi, olib tashlash mutaxassis tekshiruvi bilan birga |
| 26 | Oʻyin qadamlari rasmlari (2026-12-12) | Har qadamga harakatli rasm: ona yoki ota bola bilan shu qadamni bajaradi. Egasi odam qahramonlar toʻplamini va onaning turmak sochini tasdiqladi. Teri rangi uchun bitta token (`rasm.teri`). Yasash: `python3 -m skriptlar.oyin_rasm`. Yosh guruhlari boʻyicha chiziladi: 1-guruh 0–6 oy (16 oʻyin, 48 rasm). Qoidalar: `docs/dizayn.md`, «Oʻyin qadamlari» |
| 27 | Tadqiqotdagi yangi oʻyinlar (2026-12-14) | Egasi «Ikkalasi» tanladi: avval 337 rasm sifat tekshiruvi, keyin tadqiqot rejasidagi, bazada yoʻq oʻyinlar 0–3 oydan boshlab bazaga qoʻshiladi va rasmi chiziladi. 0–3 oy: 9 ta oʻyin (5.1-boʻlim: J01, J02, J03, J05, N1, N2, N3, N4, M02), manbalar S120–S126. Bazada borlari qayta qoʻshilmadi: M01 = `a_alla`, K03 = `a_navbat`, N7 ≈ `t_ushla`. Raqamlar va xavfsizlik tadqiqot eslatmalaridan; daqiqa oraligʻining kichigi olindi. Mutaxassis tekshiruvi qolgan bazadagidek kutiladi |
| 28 | 3–6 oylik oʻyinlar (2026-12-15) | Egasi «Xa» dedi. Hisobotning 5.2-boʻlimidan 6 ta oʻyin: N6 `a_qolcha`, J04 `t_atrof`, N5 `a_ovoz`, N8 `a_mato`, N10 `t_tizza` (milliy), J06 `t_chomil`. Manbalar S127 (Harvard, 6 va 9 oylik oʻyinlar) va S128 (Hewitt 2017). Qayta qoʻshilmadi: N9 ≈ `t_ushla`, M05 = `j_kuku`, K03 = `a_navbat`. Dalili zaif (C): N8 (tamoyil CCD dan, oʻyinning oʻzi oʻrganilmagan), J06 ning harakatga foydasi, N10 (Harvard 6 oydan beradi; 4 oylik chegara tadqiqotdagi «bosh tik turganda» shartidan). Mutaxassis tekshiruvi bazadagidek kutiladi |
| 29 | 6–9 oylik oʻyinlar (2026-12-15) | Egasi «Xa» dedi. Hisobotning 5.3-boʻlimidan 6 ta oʻyin: J07 `t_qoldan`, J12 `t_romol`, N11 `a_qozon`, N24 `a_oilakitob`, J14 `t_patnis`, N34 `j_video`. Yangi manbalar: S129 (Dowdall 2020, kitob oʻqish meta-tahlili) va S130 (AAP, suv munchoqlari). Qayta qoʻshilmadi: N14 ≈ `a_sayr` va `a_3t`, J09 ≈ `t_emakla`, N12 ≈ `a_yashir`, N13 ≈ `j_navbat`, M04 = `a_chapak`, N02 ≈ `t_tizza`. Dalili zaif (C): J07, J12, N11, J14 oʻyinlarining oʻzi (tamoyili CCD dan); N24 uchun Dowdall 1–6 yoshli bolalarda oʻtkazilgan; N34 ning rivojlanishga foydasi oʻrganilmagan, faqat ekran chegarasidan istisno ekani manbali (S114), shuning uchun «faqat qarindosh uzoqda boʻlsa». Mutaxassis tekshiruvi bazadagidek kutiladi |
| 30 | 9–12 oylik oʻyinlar (2026-12-15) | Egasi «xa» dedi. Hisobotning 5.4-boʻlimidan 4 ta oʻyin: J11 `t_divan`, J10 `t_tunnel`, N16 `a_korqil`, N20 `a_burun`. Yangi manbalar: S131 (Meltzoff 1988, 9 oyliklarda taqlid, PubMed tekshirildi), S132 (AAP, mebel agʻdarilishi), S133 (AAP, yurgizgich). Qayta qoʻshilmadi: N19 ≈ `a_nomla`, N15 ≈ `a_tushir` va `a_sol`, N18 ≈ `j_kuku` va `a_yashir`, N23 ≈ `t_emakla`, N22 ≈ `a_chapak`, K18 ≈ `a_qozon`, N17 ≈ `t_patnis`, N21 ≈ N20 va `a_goyo`. N35 (qogʻoz yirtish) manbasiz, qoʻshilmadi. Dalili zaif (C): J10 va J11 oʻyinlarining oʻzi (faol oʻyin tamoyili WHO dan, xavfsizlik AAP dan); N16 uchun Meltzoff laboratoriya tajribasi, uy oʻyini sifatida oʻrganilmagan. N20 CCD dan (A). Mutaxassis tekshiruvi bazadagidek kutiladi |
| 31 | 12–18 oylik oʻyinlar (2026-12-15) | Egasi «xa» dedi. Hisobotning 5.5-boʻlimidan 6 ta oʻyin: N26 `a_kosacha`, H1 `q_kitobyuz`, N33 `t_zina`, N28 `j_bekin`, N27 `j_alo`, N32 `t_qum`. Yangi manbalar: S134 (Harvard, 12 oylik 5 oʻyin, PDF tekshirildi), S135 (Brownell 2013, Drummond 2014, PubMed tekshirildi), S136 (CDC, 1–2 yosh, zinaga toʻsiq), S137 (AAP, mashina bekinmachoq joyi emas). Qayta qoʻshilmadi: N19 avval koʻrilgan, N31 ≈ `a_kitob12` va `a_sayr`, J15 ≈ `j_yigishtir` va `a_sol`, J16 ≈ `t_dumalat`, N01 ≈ `a_yashir`, H2 ≈ `q_kozgu` va `q_nomla`, N03 ≈ `a_korqil`, N29 ≈ `a_sayr` va `a_nomla`, H4 ≈ `t_tizza`. M03 (barmoq oʻyini) matni hali toʻplanmagan, qoʻshilmadi. Dalili zaif (C): N27, N28 (Harvard tavsiyasi), N33 (faol oʻyin tamoyili WHO va CDC dan), N26 va N32 CCD dan (A), oʻyinning oʻzi sinalmagan. H1 kuzatuv tadqiqoti (B), 18–30 oylik bolalarda. Mutaxassis tekshiruvi bazadagidek kutiladi |
| 32 | 18–24 oylik oʻyinlar (2026-12-15) | Egasi «xa» dedi. Hisobotning 5.6-boʻlimidan 6 ta oʻyin: N30 `a_topib`, J23 `t_yostiq`, N37 `a_juft`, N05 `a_uch`, N25 va K13 birlashtirildi: `t_qisqich`, N39 `a_yarim`. Yangi manba: S138 (Harvard, 18 oylik 5 oʻyin, PDF tekshirildi). Qayta qoʻshilmadi: J17 ≈ `j_yordamchi` va `a_topib`, J18 ≈ `t_zina`, H3 ≈ `a_goyo` va `j_bolishish`, H5 ≈ `q_xayr`, N40 ≈ `t_chiz`, N38 matni toʻplanmagan va ≈ `q_erkalama`. J22 (skotch) dalili zaif (C), lentani chaynash xavfi bor: egasi hal qiladi. N24, N20, N27, N21, H1, N01 avvalgi guruhlarda koʻrilgan. Dalili zaif (C): N05 va J23 (Harvard tavsiyasi; J23 faol oʻyin tamoyili WHO va CDC dan). N30, N37, N39 CDC va CCD tavsiyasiga (A), N25 CCD ga (A) tayanadi, oʻyinning oʻzi sinalmagan. Mutaxassis tekshiruvi bazadagidek kutiladi |
| 33 | 2–3 yoshli oʻyinlar (2026-12-15) | Egasi «xa» dedi. Hisobotning 5.7-boʻlimidan 6 ta oʻyin: L1 `a_sevimli`, J27 `t_lenta`, J28 `t_savat`, S1 `a_qayerda`, H13 `j_tashiymiz`, K17 `a_quti`. Yangi manbalar: S139 (Horst 2011, Williams va Horst 2014), S140 (Logan 2012, Wick 2017), S141 (Pruden 2011), S142 (Bay-Hinitz 1994), S143 (Bonawitz 2011), hammasi PubMed da tekshirildi; CDC ning 2 yosh va 30 oylik maslahatlari (S01) sahifadan tekshirildi: katta quti bilan oʻyin, «ustida/ostida» kabi soʻzlar, toʻp otish. Qayta qoʻshilmadi: N1 ≈ `a_sana`, L2 ≈ `a_dialog` va `a_owl`, H27 ≈ `q_qilaolaman`, N07 ≈ `t_raqs`, M06 ≈ `j_bekin`, K16 ≈ `a_juft`, J35 ≈ `t_qum` (qum oʻyinining foydasi haqida dalil nomuvofiq), N4 ≈ `a_kosacha`, S2 ≈ `a_boshqotirma`. L3 qoʻshiq matni hali toʻplanmagan, qoʻshilmadi. H1 va N05 avvalgi guruhlarda koʻrilgan. Dalil yoshi farq qiladi: L1 dalili 3 yoshlilarda, J27 va J28 dalili 3,3–5,5 yoshlilarda (bogʻcha dasturlari, ishonchlilik juda past), H13 dalili 4–5 yoshlilarda (bogʻcha), K17 dalili maktabgacha yoshda; S1 dalili kuzatuv (B). Oʻyinlarning oʻzi sinalmagan. Mutaxassis tekshiruvi bazadagidek kutiladi |

## Saqlanib qolgan qarorlar

- Auditoriya: 20–35 yoshli onalar.
- Ranglar sokin va past toʻyinganlikda; yorqin rang faqat bitta tugmada.
- Vizual uslub egasi koʻrsatgan shablonlar ruhida: maskot, pastel kartalar, kontur.
- Rang oilasi uchun tayanch: Hurlbert va Ling (2007, Current Biology) tajribasida koʻk hammaga yoqqan, ayollarning tanlovi pushti va nastarin tomonga siljigan. Qatnashchilar britaniyalik va xitoylik edi, shuning uchun bu faraz, onalar bilan sinash kerak.

## Bilim bazasi

v0.3, 0–8 yosh: 80 karta, 203 oʻyin va mashgʻulot (43 tasi tadqiqotdan qoʻshilgan: 27–33-qarorlar), 41 metod, 48 muammo, 33 afsona, 143 manba. Tafsilot: `bilim-bazasi/README.md` va `bilim-bazasi/Dalillar_sharhi_v0.3.md`.
