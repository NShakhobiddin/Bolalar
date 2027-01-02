# Texnik topshiriq: Polaponim, 1-versiya

| | |
|---|---|
| Holat | Qoralama, egasi tasdiqlashi kerak |
| Sana | 2026-12-09, yangilandi 2026-12-10 |
| Asos | `CLAUDE.md`, `docs/`, `bilim-bazasi/` v0.3, `kontent/`, `dizayn/`, `ilova/` prototipi, egasining 2026-12-09 va 2026-12-10 dagi javoblari, Telegram rasmiy hujjati (Mini Apps, Serverless) |

Talablar raqamlangan (F1, B2, S3 …): ish, test va qabul shu raqamlarga tayanadi.

## 1. Maqsad

Polaponim (avvalgi ish nomi: Polapon Olami): 0–6 yoshli bola onalari uchun Telegram Mini App va bot. Ona uch savolga tez javob oladi:

| Savol | Ekran |
|---|---|
| Bugun nima qilay? | Bugun |
| Bu normalmi? | Savol |
| Biz qayerdamiz? | Oʻsish |

Rivojlanish va sogʻliqqa oid har bir matn dalilga asoslangan bilim bazasidan olinadi (`bilim-bazasi/`).

1-versiya natijasi: Telegram ichida ishlaydigan ilova (Bugun, Savol, Oʻsish), har kuni eslatma yuboradigan bot, oʻzbek va rus tillari. Ilova hammaga ochiq boʻladi, «Qoralama» belgisi bilan; mutaxassis tekshiruvi bunga parallel boradi.

Biznes: hozir bepul, keyin pullik obuna. Toʻlov 1-versiyaga kirmaydi, lekin arxitektura unga tayyor boʻladi.

## 2. Kelishilgan qarorlar

| № | Mavzu | Qaror |
|---|---|---|
| 1 | Maqsad | Hozir bepul, keyin pullik obuna |
| 2 | 1-versiya doirasi | Bugun, Oʻyin, Savol, Oʻsish va kunlik bot (Oʻyin 2026-12-11 da qoʻshildi) |
| 3 | Bola yoshi | Tugʻilgan sana soʻraladi, yosh har kuni avtomatik hisoblanadi |
| 4 | Tillar | Oʻzbek (lotin) va rus |
| 5 | CDC koʻnikmalari | Tarjima koʻrsatilmaydi: mazmuni oʻz soʻzimiz bilan, CDC manba sifatida |
| 6 | Chiqarish | Hammaga ochiq, «Qoralama» belgisi bilan; tekshiruv parallel |
| 7 | Server | Oʻz serverimiz yoʻq. Kod GitHub da, ilova va bot Telegram Serverless da ishlaydi (7-boʻlim) |
| 8 | Rus matnlari | Claude tarjima qiladi, rusiyzabon mutaxassis tekshiradi |
| 9 | Stek | Vite + React + TypeScript |
| 10 | Mahsulot | Bitta ekran, bitta fikr; menyuda toʻrt band (Bugun, Oʻyin, Savol, Oʻsish); ball, seriya, 3D yoʻq (`docs/qarorlar.md`) |
| 11 | Tungi rejim | 1-versiyada bor, Telegram mavzusiga ergashadi |
| 12 | Ochiq chiqarish | Pediatr tekshiruvi kutilmaydi: ilova «Qoralama» belgisi bilan ochiladi, tekshiruv parallel boradi |

## 3. Foydalanuvchi va ssenariylar

Ona, 20–35 yosh. Vaqti kam, telefon bir qoʻlda, koʻpincha kechasi. Telegram orqali keladi: botni ochadi yoki doʻsti yuborgan havolani bosadi. Tili oʻzbek yoki rus.

1. **Birinchi kirish.** Til aniqlanadi, ogohlantirishni oʻqiydi, bola ismi (ixtiyoriy) va tugʻilgan sanasini kiritadi, «Bugun» ochiladi.
2. **Har kuni.** Bot eslatma yuboradi, tugma ilovani ochadi, ona kunlik kartani varaqlaydi.
3. **Tashvish.** «Savol»da tashvishni tanlaydi yoki yozadi. Bir jumla javob, svetofor holati, «Nima qilay?» va «Shifokorga qachon?» chiqadi.
4. **Tekshiruv.** «Oʻsish»da hozirgi bosqich savollariga «Ha / Hali yoʻq» deb javob beradi; hammasiga javob berilgach natija chiqadi.

## 4. 1-versiya doirasi

**Kiradi:** birinchi kirish va profil, yosh hisoblash, «Bugun» (kunlik karta va «Batafsil»), «Savol», «Oʻsish», kunlik eslatma boti, xato haqida xabar, oʻzbek va rus tillari, Telegram mavzusiga moslashish.

**Kirmaydi (13-boʻlim):** pullik obuna, AI maslahatchi, bir nechta bola, chala tugʻilganlik uchun tuzatilgan yosh, kitob tavsiyalari, chop etiladigan varaqalar, «Dadasiga yuborish», kirill yozuvi.

## 5. Funksional talablar

### 5.1 Birinchi kirish va profil

- **F1.** Til: birinchi ochilishda soʻraladi («Tilni tanlang / Выберите язык», ikki teng tugma; egasi, 2026-12-10). Sabab: oʻzbekzabon ona Telegramni ruscha yoki inglizcha ishlatishi mumkin. Tanlovgacha va eski profillarda: Telegram tili `ru` boʻlsa rus, aks holda oʻzbek. Profilda almashtiriladi. Bot ham Telegram tilidan boshlaydi, `/til` bilan almashtiriladi; ilovada tanlangan til botga ham oʻtadi (eslatma va menyu tugmasi shu tilda).
- **F2.** Ogohlantirish ekrani, bir marta, «Tushundim» tugmasi bilan: ilova shifokor oʻrnini bosmaydi; matnlar mutaxassis tekshiruvida; tashvish boʻlsa shifokorga murojaat qiling. Matni yuridik koʻrikdan oʻtadi (12-boʻlim).
- **F3.** Bola: ism (ixtiyoriy, 30 belgigacha) va tugʻilgan sana. Sana kelajakda boʻlmaydi; bola 6 yoshga toʻlmagan boʻladi (71 oygacha; egasi, 2026-12-24). Ilovada oʻsib 6 yoshdan oshgan bola chiqarib yuborilmaydi: unga 72–96 oylik kontent chiqadi, sanasi oʻzgarmasa ismini tuzatish mumkin. Sana uch gʻildirakda (kun, oy, yil) barmoq bilan aylantirib tanlanadi; yangi bola uchun bugundan boshlanadi, ostida yosh yoki xato darhol chiqadi (egasi, 2026-12-10). Sana bugunligicha qolib «Boshlash» bosilsa, soʻraladi: «Bolangiz bugun tugʻildimi?» (2027-01-02); qora tugma «Sanani tanlash». Aks holda gʻildirakka tegmagan onaning katta bolasiga chaqaloq maslahati chiqardi. Gʻildirak ochiq turganda Telegramning pastga surib yopishi oʻchiriladi (`disableVerticalSwipes`, Bot API 7.7+).
- **F4.** Profil oynasi «Bugun» va «Oʻsish» tepasidagi yorliqdan ochiladi, qoʻngʻiroqcha toʻgʻridan-toʻgʻri eslatmaga olib boradi (menyu bandlari oʻzgarmaydi). Ichida: ism, sana, «Qahramonlar» (F6), til, eslatma yoqish yoki oʻchirish, «Bizga yozish» (aloqa akkaunti bilan suhbat; `kontent/aloqa.json` toʻldirilgach chiqadi), «Xato haqida xabar», «Maʼlumotlarimni oʻchirish», ilova haqida (versiya, ishlab chiquvchi nomi, manbalar, qoralama izohi).
- **F5.** «Maʼlumotlarimni oʻchirish»: profil va javoblar oʻchadi, chat bot roʻyxatidan chiqariladi. Avval Telegram bulutidan oʻchiriladi; aloqa uzilsa hech narsa oʻchmaydi va «Oʻchirib boʻlmadi» deb aytiladi.
- **F6. Qahramonlar** (egasi, 2026-12-28). Rasmlardagi oila koʻrinishi, besh varaq: ona (sochi: turmak, uzun, roʻmol; koʻylagi 5 xil), bola (oʻgʻil yoki qiz: profildagi `jins`; kiyimi 4 rang), ota (soqolsiz, soqolli, doʻppili; koʻylagi 4 rang), buvi (roʻmoli va koʻylagi 4 xildan), opa (kokil, oʻrim, kalta; koʻylagi 4 rang). Tepada tanlangan qahramon qatnashgan jonli namuna, tanlov darhol saqlanadi; barcha 532 oʻyin rasmiga, «Bugun»dagi bosh rasmlarga va sarlavhadagi bola yuziga tegishli. Hammasi boshidan ochiq. Roʻyxat va ranglar: `dizayn/oyinlar/korinish.json` (generatordan).

### 5.2 Yosh hisoblash

- **Y1.** Bugungi sana Toshkent vaqti (UTC+5) bilan olinadi. Ona yigʻib qoʻygan ilovaga qaytganda sana qayta oʻqiladi: kun almashgan boʻlsa, yosh, karta va oʻyin yangilanadi.
- **Y2.** Yosh oyda: toʻliq oylar soni. Tugʻilgan kun shu oyda boʻlmasa (masalan 31-sana), oyning oxirgi kuni olinadi.
- **Y3.** Yosh nuqtasi: `kontent/yoshlar.json` dagi 16 nuqtadan bola yoshidan kichik yoki teng eng kattasi. 72, 84 va 96 nuqtalari faqat ilovada oʻsib 6 yoshdan oshgan bolaga; «Oʻsish» yoʻli boshqalarda 60 oyda (5 yosh) tugaydi.
- **Y4.** Tepadagi yorliqda haqiqiy yosh: 1 oygacha «N kunlik», 2 yoshgacha «N oy M kunlik», 2–3 yosh «N yosh M oy», 3 yoshdan «N yosh». Ism boʻlsa oldida: «Asal, 2 yosh». Joy yetmasa yosh ikkinchi qatorga tushadi («Bugun»da salom oʻrniga); faqat juda uzun ism qisqaradi.
- **Y5.** Yangi nuqtaga oʻtganda «Bugun» va «Oʻsish» yangi nuqta kontentiga oʻtadi; «Oʻsish»da yangi bosqich belgisi chiqadi.

### 5.3 Bugun

Dizayn «Birlashgan» (`docs/qarorlar.md`, 54; ranglar «Hikoya»dan, 48): tepada uch varaq tugmasi, ostida katta karta: jumla, rasm va ustida bugungi oʻyin bilan kun hisobi. Pastda bosqich kartasi va toʻrt yoʻnalish.

- **B1. Kunlik karta tanlash.** Server kerak emas, ilova oʻzi hisoblaydi:
  - `d`: bola tugʻilganidan beri oʻtgan kunlar.
  - Shu nuqtada «Nima boʻlyapti» matni bor sohalar navbat bilan keladi (masalan 12 oyda qalb koʻnikmasi yoʻq, 4 soha). Sohaning navbatdagi koʻnikmasi oxirgi 10 kunda chiqqan boʻlsa, navbat keyingi sohaga oʻtadi.
  - Koʻnikma, mashgʻulot va afsona: shu soha roʻyxatidan eng uzoq vaqt chiqmagani. Afsona oxirgi 7 kunda chiqqan boʻlsa, shu yoshdagi boshqa soha roʻyxatidan olinadi.
  - Bir kunda uch varaqda uch xil rasm: mashgʻulot va afsonaning rasmi shu kungi boshqa varaqda yoki kecha shu varaqda chiqqan boʻlsa, navbatdagi keyingisi olinadi (2027-01-02). Koʻnikma oʻtkazilmaydi: ketma-ket kunga tushadigan ikki koʻnikmaga bir xil rasm berilmaydi.
  - Oldingi kunlar har safar tugʻilgan kundan boshlab qayta hisoblanadi: hech narsa saqlanmaydi. Kod: `ilova/src/tanlash.ts`, `bugungiTanlov`.
  - Bir kun ichida karta oʻzgarmaydi.
- **B2. Takrorlanish** (2027-01-02). 3–8 yoshda bitta nuqta 365 kun davom etadi, unikal koʻnikmalar esa 17–25 ta: har biri yiliga oʻrtacha 15–20 marta qaytadi. Bitta yosh nuqtasi ichida koʻnikma kamida 10 kun, mashgʻulot va afsona kamida 7 kundan keyin qaytadi, hamma mashgʻulot va afsona navbatga tushadi (sinovda tekshiriladi). Yosh nuqtasi almashgan kuni afsona kecha chiqqani bilan bir xil boʻlib qolishi mumkin: 6 yilda koʻpi bilan bir-ikki marta. Chastota boʻyicha qaror: 12-boʻlim, 5-savol.
- **B3. «Batafsil».** Varaq manbasining toʻliq mazmuni:
  - koʻnikma: oʻz soʻzimiz bilan berilgan matn, `oraliq_izoh`, `nega_muhim`;
  - mashgʻulot: maqsad, daqiqa, materiallar, barcha qadamlar, xavfsizlik, «osonroq», «qiyinroq»;
  - afsona: afsona, haqiqat, dalil darajasi.

  Har birida manbalar roʻyxati (nomi va havolasi) bor. Telegramda «Orqaga» tugmasi bilan yopiladi.
- **B4. Rasm.** Har jumlaning rasmi `kontent/bosh-rasmlar.json` da: oʻyin qadami, bosh rasm yoki polapon va narsa. Oʻyinda oʻrta qadam rasmi olinadi. Tekshiruv: 0–60 oylik har koʻnikma, afsona va mashgʻulotning rasmi bor, fayli mavjud.
- **B5.** Varaqlash: varaq tugmalari, surish (rasm, jumla va kartalar ustida), klaviatura strelkalari. Matnli tugmalar: «Batafsil» har varaqda, oʻyin boʻlsa yonida «Oʻynaymiz» (qadamma-qadam rejim).
- **B5a. Kartalar.** Rasm ustida: bugungi oʻyin («Oʻyin» boʻlimini ochadi); hayotining nechanchi kuni va keyingi oyigacha (3 yoshdan keyin tugʻilgan kunigacha) qolgan kun. Pastda: bosqich nomi va jumlasi (`kontent/<til>/bosqichlar.json`); toʻrt yoʻnalish (`kontent/yonalishlar.json`), bosilganda shu yosh koʻnikmalari roʻyxati.
- **B6. Kundalik odat** (2026-12-17, `docs/qarorlar.md`, 38). «Bugun sinab koʻring» varagʻining «Batafsil» qismida, manbalardan oldin, kuniga bitta odat: nomi, bogʻlangan mashgʻulotning qisqa jumlasi va «Qanday qilinadi» tugmasi (mashgʻulotning toʻliq matnini ochadi; yopilganda oldingi «Batafsil»ga qaytadi).
  - Roʻyxat: `kontent/odatlar.json` (9 odat, tadqiqot hisobotining 6-boʻlimi). Har odat bazadagi bir yoki bir nechta mashgʻulotga bogʻlanadi; nuqta yoshiga mos birinchisi olinadi. Odat uchun yangi matn yozilmaydi, faqat nomi (`kontent/uz|ru/odatlar.json`).
  - Tanlash: yoshga mos odatlardan `d mod n`-chisi; bugungi mashgʻulot bilan bir xil boʻlsa, keyingisi (`ilova/src/tanlash.ts`, `bugungiOdat`).
  - Tekshiruv: har mashgʻulot bazada, yashirilmagan; 0–96 oyning har oyida kamida bitta odat; har tilda nomi bor.

### 5.4 Savol

- **S1.** Ekranda: sarlavha «Nima bezovta qilyapti?», qidiruv, shu yoshda koʻp soʻraladigan 6 ta tashvish va «Hammasi» (yoshga mos barcha tashvishlar).
- **S1a. Yuzlar** (egasi, 2026-12-30). Hamma roʻyxatda (bosh, «Hammasi», qidiruv) chapda tashvishning yuzi, oʻngda yorliq va svetofor holati; metodda yuz oʻrnida kitob belgisi. Bosh roʻyxatning oltalasi 390x844 da menyudan yuqorida koʻrinadi. Javob oynasida yuz tepada, holat kartasi (shakl va soʻz) uning ostida. Fayl: `dizayn/yuzlar/<tashvish id>.svg`, profildagi koʻrinishga ergashadi, kam harakat sozlamasida qimirlamaydi. Bezak uchun: maʼno yorliq va holatda. Boshqa yosh javobida yuz chiqmaydi. Uzun roʻyxatda pastdagi yuzlar surilganda yuklanadi. Tekshiruv: har tashvishning yuzi bor; 1 yoshgacha uchraydigan tashvish rasmida koʻrpa yoʻq (xavfsiz uyqu).
- **S1b. Shoshilinch** (egasi, 2026-12-30). «Hammasi» boshida «Shoshilinch» guruhi: `kontent/shoshilinch.json` dagi 8 tashvish, shu tartibda; qolganlari «Boshqa savollar» sarlavhasi ostida, takrorlanmaydi. Qidiruvda guruh yoʻq. Bazasida `tez_yordam` bor tashvishning javobida «103 yoki 112 ga qoʻngʻiroq qiling» boʻlagi bitta jumladan keyin, «Kutmasdan shifokorga» dan oldin chiqadi.
- **S2.** Manba: `kutubxona/muammolar.json` (55 ta). Tashvishning yosh oraligʻi bola yosh nuqtasini qamrasa, u yoshga mos hisoblanadi. 6 ta tashvish kontentdagi `tartib` maydoni boʻyicha chiqadi.
- **S3.** Har tashvish uchun qisqa kontent:
  - yorliq: ona tilida, 1–2 soʻz («Gapirmaydi»);
  - yuz: SVG (S1a);
  - holat: yashil, sariq yoki qizil, shakli va soʻzi bilan;
  - javob: 15 soʻzgacha;
  - «Nima qilay?»: 3 tagacha qisqa band;
  - «Shifokorga qachon?»: bazadagi `qachon_shifokorga`, maʼnosi toʻliq saqlanadi.
- **S4.** Bazada holat rangi yoʻq, «Nima qilay?» uchun `birinchi_yordam` faqat shoshilinch mavzularda bor (6.4). Ular kontentda manba bilan yoziladi. Holat rangi eng xavfli joy: pediatr birinchi navbatda shuni tekshiradi.
- **S4a. Internet uzilsa.** «Savol» javoblari ilova ochilgach 3 soniyada oldindan olinadi: keyin internetsiz ham ochiladi. Olib ulgurmagan boʻlsa, xato ekranida 103 va 112 haqidagi jumla ham chiqadi (`savol.topilmadi_izoh`).
- **S5. Qidiruv** qurilmaning oʻzida ishlaydi. Yorliq, sinonimlar (uz va ru) va bazadagi nom boʻyicha qidiradi. Soʻrov yorliq yoki sinonimning oʻzi boʻlsa, oʻsha tashvish oldinda («упал» avval yiqilish, keyin «Упало настроение»). Apostrof turlari (oʻ, o', o‘) va harf katta-kichikligi farq qilmaydi. Natijada bola yoshiga mos tashvishlar oldinda turadi, qolganlari keyin (egasi, 2026-12-24): chaqaloqda «isitma» avval qizil «3 oygacha isitma»ni beradi. Topilmasa: «Topilmadi», «Tashvish boʻlsa, shifokorga murojaat qiling» va tashvishlar roʻyxati chiqadi. AI ishlatilmaydi.
- **S6.** Qizil holatda javob kartasi tepasida «Kutmasdan shifokorga» yozuvi turadi.
- **S7. Mashhur metodlar** (egasi, 2026-12-22). Bazada `hukm` maydoni bor 22 metod («Doman», «Montessori», «Zaysev kubiklari» va boshqalar) qidiruvda va «Hammasi» oxirida, tashvishlardan keyin, «Mashhur metodlar» sarlavhasi ostida chiqadi. Boshlangʻich 6 ta tashvish orasiga kirmaydi.
  - Karta: hukm (belgi va soʻz: tavsiya etiladi, ehtiyotkorlik bilan, tavsiya etilmaydi), yosh oraligʻi, bitta jumla, «Nima qilay?» (bazadagi `qadamlar` va `ehtiyot`), «Batafsil» (gʻoyasi, nima maʼlum, ehtiyot, dalil darajasi, manbalar).
  - Hukm svetofor emas: rangi yoʻq, chunki sariq va qizil bolani shifokorga yoʻnaltiradi, bu esa metodga baho.
  - Bola metodning quyi yoshidan kichik boʻlsa, qadamlar oʻrniga «Bolangizga hali erta» chiqadi. Tavsiya etilmaydigan metodda yosh koʻrsatilmaydi, qadamlari esa oʻrniga nima qilishni aytadi.

### 5.5 Oʻsish

- **O1. Yoʻl.** Yosh nuqtalari oʻsib boradigan ustunlar, hozirgisida polapon turadi. Boshqa nuqtani bosib koʻrish mumkin, savollar esa faqat hozirgi nuqtada.
- **O2. Savollar.** Hozirgi nuqtaning tana, aql, qalb va jamiyat koʻnikmalari (nuqtaga qarab 10–19 ta). Muhit bandlari koʻnikma emas, tavsiya (uyqu, ekran, skrining): ular savol boʻlmaydi, «Shu yoshda tavsiyalar» roʻyxatida chiqadi.
- **O3.** Savollar bittadan chiqadi (egasi tanlagan dizayn, 2026-12-24): qisqa koʻnikma (oʻz soʻzimiz bilan), «Ha» va «Hali yoʻq» tugmalari, «Batafsil», «Oldingi savol». «Hamma savollar» roʻyxati ham bor. Javoblar saqlanadi va oʻzgartirilishi mumkin.
- **O4.** Natija faqat hamma savolga javob berilgach chiqadi. Undan oldin «19 tadan 7 tasiga javob berildi» kabi holat koʻrinadi.
- **O5. Natija qoidasi, 0–60 oy.** Bazadagi `svetofor` matnidan olingan, mutaxassis tasdiqlaydi:
  - qizil: «Avval qila olgan narsasini qila olmay qoldimi?» degan qoʻshimcha savolga «Ha» javobi; yoki «Hali yoʻq» boʻlgan sohada oldingi nuqta koʻnikmalaridan ham «Hali yoʻq» bor (bu holda oldingi nuqtaning shu soha savollari qoʻshimcha soʻraladi);
  - sariq: kamida bitta «Hali yoʻq», qizil shart yoʻq;
  - yashil: hammasi «Ha», orqaga ketish yoʻq.

  Umumiy natija eng ogʻir holat boʻyicha chiqadi, ostida «Hali yoʻq» koʻnikmalar roʻyxati turadi.
- **O6. Natija qoidasi, 72–96 oy.** Bazada noaniq shart («koʻpchiligi bor») va aniq qizil belgilar bor. Qizil belgilar alohida savol sifatida soʻraladi. Mutaxassis chegara belgilaguncha: hammasi «Ha» boʻlsa yashil, aks holda sariq. 6–8 yosh bandlari skrining meʼyori emasligi ekranda aytiladi.
- **O7.** Natija matni bazadagi `svetofor.harakat` dan, oʻz soʻzimiz bilan qisqartiriladi. Tashxis soʻzlari ishlatilmaydi. Sariq va qizilda shifokorga yoʻnaltiriladi.
- **O8.** «Qaytadan tekshirish»: javoblar tozalanadi. Oxirgi natija sanasi saqlanadi.
- **O9. Oʻlchamlar** (egasi, 2026-12-22). Yoʻl ostida karta: vazn, boʻy va bosh aylanasi (24 oygacha) oraligʻi, JSST jadvallaridan (−2…+2 SD). Raqam bolaning aniq oyi boʻyicha, 3 oygacha hafta boʻyicha olinadi; boshqa nuqta koʻrilayotganda shu nuqta oyi. Jins birinchi marta kartada soʻraladi va profilda saqlanadi (`jins`, ixtiyoriy). Persentil, grafik, svetofor va baho yoʻq. «Batafsil»: quyi, oʻrta va yuqori qiymat, maʼnosi, shifokorga qachon, qanday oʻlchanadi, manbalar.

### 5.6 Kunlik bot

- **K1.** `/start`: salom, «Ilovani ochish» tugmasi (Mini App) va «Har kuni eslatma yuborilsinmi?» savoli.
- **K2.** Eslatma kuniga bir marta yuboriladi, standart vaqt 09:00 Toshkent (12-boʻlim, 2-savol). Matn umumiy: «Bugungi karta tayyor» va tugma. Bola maʼlumoti serverga bormaydi, shuning uchun xabarda karta mazmuni boʻlmaydi.
- **K3.** Buyruqlar: `/start`, `/stop` (eslatmani oʻchirish), `/til`. Eslatma ilova profilidan ham yoqiladi va oʻchiriladi.
- **K4.** Botni bloklagan foydalanuvchi roʻyxatdan avtomatik chiqariladi.
- **K5.** Ilovadagi «Xato haqida xabar» egasining admin chatiga keladi: karta id, varaq, til va ona yozgan matn.
- **K6.** `/stat` (obunachilar soni, kecha yuborilgan eslatmalar) faqat egasining Telegram ID si uchun ishlaydi.

### 5.7 Til

- **T1.** Interfeys matnlari kodda emas, til fayllarida turadi (`uz`, `ru`).
- **T2.** Kontent tilga qarab ajratiladi: `kontent/uz/`, `kontent/ru/`. Ikkala tilda id va `manba_maydon` bir xil.
- **T3.** Oʻzbekcha: lotin, ʻ (U+02BB), ʼ (U+02BC), « ». Ruscha: « ».
- **T4.** Rus kontenti 100% boʻlmaguncha rus tili yoqilmaydi; tekshiruv skripti buni nazorat qiladi. Bir ekranda ikki til aralashmaydi.
- **T5.** Inter Tight shriftining kirill toʻplami ham ulanadi: toʻliq vazn fayllari `unicode-range` bilan, brauzer faqat kerakli toʻplamni yuklaydi.

### 5.8 Qoralama va xavfsizlik

- **X1.** Ekrandagi matnlardan biri `qoralama` boʻlsa, «Qoralama» belgisi koʻrinadi; bosilganda izoh chiqadi.
- **X2.** Ogohlantirish (F2) profilda doim ochiq turadi.
- **X3.** Svetofor holati doim shakl, soʻz va rang bilan beriladi: doira, uchburchak, kvadrat. Tashxis qoʻyilmaydi.
- **X4.** CDC asosidagi matnlar tarjima emas, mazmuni oʻz soʻzimiz bilan beriladi. «Batafsil»da «CDC maʼlumotlari asosida» deb yoziladi. CDC va HHS logotiplari ishlatilmaydi.
- **X5.** «Xato haqida xabar» har «Batafsil» sahifasida va javob kartasida bor.

### 5.9 Oʻyin

Egasi qarori 2026-12-11 (`docs/qarorlar.md`, 24). Rasm: `dizayn/ekranlar/4-oyin.png`, `4-oyin-rejim.png`.

- **OY1. Roʻyxat.** `kontent/oyinlar.json`: bazadagi `kutubxona/mashgulotlar.json` dan tanlangan oʻyinlar (175 ta; 65 tasi tadqiqotdan qoʻshilgan: 9 tasi 0–3 oylik, 2026-12-14; 6 tasi 3–6 oylik, 6 tasi 6–9 oylik, 4 tasi 9–12 oylik, 6 tasi 12–18 oylik, 6 tasi 18–24 oylik va 6 tasi 2–3 yoshli, 2026-12-15; 7 tasi 3–4 yoshli, 7 tasi 4–5 yoshli, 5 tasi 5–6 yoshli va 3 tasi 6–8 yoshli, 2026-12-16). Parvarish, xavfsizlik va tarbiya maslahatlari kirmaydi. Chiqarilganlar sababi bilan: `q_termometr` (svetofor ranglari), `t_oq_terak` (ikki guruh kerak); `q_kun_eslash`, `j_dasturxon_suhbat`, `q_mening_hissim` kundalik odat (B6). `t_lanka` ilovada umuman koʻrsatilmaydi (`kontent/yashirilgan.json`, `docs/qarorlar.md`, 25). Tekshiruv: har id bazada, takror yoʻq, 0–96 oyning har oyida kamida 5 oʻyin.
- **OY2. Matn.** Qisqa jumla `kontent/<til>/mashgulotlar.json` dan, nomi, maqsad, materiallar, qadamlar, xavfsizlik, «osonroq / qiyinroq» bazadan (rus tilida `kontent/ru/baza/mashgulotlar.json`). Yangi matn yozilmaydi.
- **OY3. Kunlik tanlov.** Server kerak emas. Bolaning toʻliq oyiga mos oʻyinlar (`yosh[0] ≤ oy ≤ yosh[1]`; 96 oydan katta bolaga 96 oy) sohalar almashib keladi, har sohadan eng uzoq vaqt chiqmagani olinadi; oʻyin roʻyxatning kamida 60% i aylangach qaytadi (2027-01-02). Oldingi kunlar tugʻilgan sanadan qayta hisoblanadi, hech narsa saqlanmaydi. Shu kuni «Bugun» 2-varagʻida chiqqan mashgʻulot navbat oxiriga suriladi, birinchi boʻlib yaqin kunlarda chiqmagani chiqadi; oldingi kunlarda nima almashtirilgani ham hisobda, shuning uchun u ertasiga qaytmaydi (2027-01-02). Kod: `ilova/src/tanlash.ts`, `kunlikOyinlar`.
- **OY4. Ekran.** Tuzilishi «Birlashgan» (`docs/qarorlar.md`, 58). Nom va maqsad (oldida «Milliy oʻyin»), qadamlar kichik rasmli kartalarda. Ostida bitta karta: vaqt va kerakli narsalar (koʻpi bilan 3 qator, toʻliq roʻyxat OY5 da), tanlangan qadamning harakatli rasmi va jumlasi, asosiy tugma «Oʻynaymiz» (menyu ustida doim koʻrinadi) va «Batafsil». Tepada dumaloq «Boshqasi». Past ekranda maqsad va sarlavhalar yashirinadi: rasm, jumla va tugma sigʻsin.
- **OY5. Qadamma-qadam rejim.** Tepada rasm, pastda oq varaqda matn va tugmalar. Tayyorlanish (daqiqa, xavfsizlik, kerakli narsalar; xavfsizlik birinchi, past ekranda ham koʻrinsin), har qadam alohida, oxirida «osonroq / qiyinroq» (boʻlsa). Dumaloq «Orqaga», «Keyingi», oxirida «Yopish». Telegram «Orqaga» ham oldingi qadamga qaytaradi, birinchi varaqda yopadi; «×» va Esc doim yopadi.
- **OY5a. Qadam rasmlari.** Har qadamda harakatli rasm: `dizayn/oyinlar/<id>-<qadam>.svg`, roʻyxati `royxat.json` (`docs/qarorlar.md`, 26). Ilova ularni nusxalamasdan oʻqiydi (`ilova/src/rasmlar.ts`, `qadamKaliti`). Kam harakat sozlamasida harakatsiz kadr chiqadi. Rasmi hali yoʻq oʻyinda karta rasmi qoladi.
- **OY6. Oʻyin mexanikasi yoʻq.** Hech narsa saqlanmaydi va hisoblanmaydi: ball, seriya, «bajardim», «Oʻynadik!» yoʻq.
- **OY7. Keyin.** Tadqiqotdagi yangi oʻyinlar (`docs/tadqiqot/reports/`) bazaga egasi va mutaxassis tasdiqlagandan keyin qoʻshiladi; 28 kunlik reja va qiyinlik darajalari shundan keyin.

## 6. Kontent

### 6.1 Qoidalar

- Har bir jumla bazadagi maydondan olinadi va `manba_maydon` bilan saqlanadi. Yangi fakt, raqam yoki yosh chegarasi qoʻshilmaydi.
- Asosiy jumla 15 soʻzgacha. Raqamlar va yosh chegaralari bazadagidek qoladi.
- CDC koʻnikmalari (2 oy – 5 yosh): bazadagi `normal_holat.matn` CDC tarjimasi, shuning uchun ekranga chiqmaydi, faqat ichki manba boʻlib qoladi. Ekranga mazmuni oʻz soʻzimiz bilan chiqadi.
- Healthwise, ASHA, AAP matnlari bazada allaqachon oʻz soʻzimiz bilan berilgan (`bilim-bazasi/README.md`), shunday qoladi.
- Bilim bazasi faqat oʻqiladi. Oʻzgartirish kerak boʻlsa, egasidan soʻraladi.

### 6.2 Kerakli matnlar hajmi

| Tur | Manba | Oʻzbekcha | Ruscha |
|---|---|---|---|
| «Nima boʻlyapti» jumlasi | `normal_holat` | 319 | 319 |
| «Oʻsish» savoli (qisqa koʻnikma) | `normal_holat`, muhitsiz | 231 | 231 |
| «Bugun sinab koʻring» jumlasi | `mashgulotlar` | 228 | 228 |
| «Bilib qoʻying» jumlasi | `afsonalar` | 83 | 83 |
| Savol: yorliq, holat, javob, nima qilay, sinonimlar | `muammolar` | 55 ta, har biri 5 maydon | 55 x 5 |
| «Oʻsish» natija matnlari | `svetofor` | 80 karta x 3 | 80 x 3 |
| «Batafsil» uchun baza matni | mashgʻulot, afsona, muammo, karta izohlari | bor (apostrof oʻgiriladi) | taxminan 20 000 soʻz tarjima |
| Interfeys matnlari | — | taxminan 150 | taxminan 150 |
| Narsa belgilari (SVG) | mashgʻulot va afsonalar | taxminan 100 | — |

Jami taxminan 1 200 ta oʻzbekcha qisqa matn (319 + 231 + 160 + 33 + 240 + 240) va shuncha ruscha.

### 6.3 Ishlab chiqarish tartibi

1. Skript bazadan har birlik uchun manba matnini yigʻadi: id, `manba_maydon`, asl matn.
2. Claude oʻzbekcha qisqa variantni yozadi (holat `qoralama`).
3. Avtomatik tekshiruv (har commit da):
   - soʻz soni;
   - raqamlar va yosh chegaralari manbadagi bilan bir xilmi;
   - ʻ ʼ « » belgilari;
   - boʻsh maydonlar;
   - id lar bazada bormi;
   - rus tili qamrovi.
4. Egasi koʻradi.
5. Mutaxassis tekshiruvi jadval orqali boradi: eksport, «holat» va «izoh» ustunlari, keyin import. Import qilinganda holat yangilanadi.
6. Claude rus tiliga tarjima qiladi, rusiyzabon mutaxassis tekshiradi.
7. Ilova yangi kontent bilan yigʻiladi va chiqariladi.

### 6.4 Bazada topilgan kamchiliklar

| № | Kamchilik | Yechim |
|---|---|---|
| 1 | Matnlarda 10 661 ta oddiy apostrof ('), ʻ va ʼ umuman yoʻq | Ekranga chiqarishda avtomatik oʻgiriladi: oʻ, gʻ (katta harf bilan ham) va ʼ. Istisnolar (inglizcha nomlar, havolalar) roʻyxat bilan |
| 2 | Qoʻshtirnoqlar aralash: “ ” 428 ta, « » 485 ta | « » ga keltiriladi |
| 3 | Holat nomlari mos emas: baza `qoralama / mutaxassis_tekshiruvida / tasdiqlangan`, kontent `qoralama / tekshirilgan` | Bitta roʻyxat: bazadagi uchtasi |
| 4 | `muammolar.json` da holat rangi va «Nima qilay?» yoʻq | Kontentda yoziladi, pediatr birinchi tekshiradi |
| 5 | `12oy_qalb` da koʻnikma yoʻq (`ochiq-savollar.md` da xato bilan 15oy_qalb deb yozilgan) | Ataylab: CDC ning 12 oylik roʻyxatida bu soha yoʻq. B1 qoidasi bu sohani oʻtkazib yuboradi |
| 6 | Muhit bandlari koʻnikma emas, tavsiya | «Oʻsish»da savol boʻlmaydi (O2) |
| 7 | 72–96 oy svetofor sharti noaniq («koʻpchiligi») | O6, mutaxassis chegara belgilaydi |
| 8 | `tavsiya_kitob`: 13 kartada «Ilk kitobim (Polapon)» seriyasi, nomi «tanlanadi» | Keyingi versiya |
| 9 | Afsona 83 ta (2027-01-02 da 0–6 oyga 12 ta, 6 oy – 2 yoshga 15 ta, 3–6 yoshga 18 ta qoʻshildi) | 6 oydan 6 yoshgacha 14 kunda takror yoʻq; har yosh boʻlagida 26–34 ta, bitta jumla 60 kunda koʻpi bilan 4 marta qaytadi. 0–6 oyda 19–21 ta, 14 kunda kamida 12 xil |
| 10 | 80 kartaning hammasi `qoralama`, tekshiruvchi va sana boʻsh | X1 va 6.3 |

Ijobiy tomoni: 80 kartaning hammasi sxemaga toʻliq mos keladi. Alohida fayllar `kartalar_hammasi.json` bilan bir xil. Har kartada kamida bitta mashgʻulot va bitta afsona bor.

## 7. Arxitektura

Platforma: **Telegram Serverless** (rasmiy hujjat: core.telegram.org/bots/serverless, 2026-12-10 da oʻqilgan). Telegramning oʻzi Mini App fayllarini joylaydi va botning server kodini ishga tushiradi. Alohida hosting, server va domen kerak emas.

### 7.1 Umumiy sxema

```
Ona (Telegram)
 ├─ Bot chati ───────────────► tgcloud/handlers (message, callback_query, my_chat_member)
 │                               ├─ Baza (SQLite): obunachilar (tg_id, til, eslatma)
 │                               └─ Jadval: har kuni 04:00 UTC (09:00 Toshkent) ► tasks/eslatma
 └─ Mini App: https://app<id>.tgcloud.ai/ (statik, Vite + React)
      ├─ Kontent: JSON, ilova bilan birga yigʻiladi
      ├─ Telegram CloudStorage: bola, javoblar, sozlamalar
      └─ Telegram.WebApp.Serverless.call ► tgcloud/endpoints (eslatma, xato, ochirish)
```

- Kod GitHub da (`NShakhobiddin/Bolalar`). Joylash: `npm run deploy` (yigʻish va `tgcloud push`) yoki GitHub Actions.
- Sayt GitHub Pages da ham: https://nshakhobiddin.github.io/Bolalar/ (`.github/workflows/sayt.yml`, asosiy shoxga har push da). Brauzerda Telegramsiz ishlaydi; eslatma va xato xabari u yerda oʻchiq turadi, chunki endpointlar tgcloud hostida.
- Server kodi oddiy JavaScript modullar: `ilova/tgcloud/`. Platforma talabi: npm paketlari ishlamaydi, faqat `sdk` (baza, Bot API, vazifalar, kv). Python va aiogram bu platformada ishlamaydi.
- Endpoint chaqiruvida `initData` ni platformaning oʻzi tekshiradi (`ctx.initData.user`), imzoni oʻzimiz tekshirmaymiz.
- Bot Telegram CloudStorage ni oʻqiy olmaydi: u faqat Mini App ichida ishlaydi. Shuning uchun eslatma umumiy boʻladi, kartani esa ilova oʻzi hisoblaydi.

### 7.2 Qayerda nima saqlanadi

| Maʼlumot | Qayerda | Izoh |
|---|---|---|
| Bola ismi, tugʻilgan sana, jinsi (ixtiyoriy) | Telegram CloudStorage | Bizning bazaga bormaydi |
| «Oʻsish» javoblari, til, ogohlantirish koʻrilgani, qahramonlar koʻrinishi | Telegram CloudStorage | |
| tg_id, til, eslatma holati, qoʻshilgan sana | Serverless bazasi, `obunachilar` jadvali | Faqat eslatma uchun |
| Admin chat id, kunlik hisoblagichlar | Serverless `kv` | |
| Xato xabarlari | Egasining admin chatida | Bazada saqlanmaydi |
| Kontent | Ilova ichida | |

CloudStorage (Bot API 6.9+): har foydalanuvchiga 1024 kalit, kalit 1–128 belgi (`A-Z a-z 0-9 _ -`), qiymat 4096 belgigacha. Bizga 20 tadan kam kalit kerak. CloudStorage yoʻq boʻlsa (eski Telegram yoki brauzer), qurilma xotirasi (`localStorage`) zaxira boʻladi.

### 7.3 Server kodi (`ilova/tgcloud/`)

| Modul | Vazifa |
|---|---|
| `schema.js` | `obunachilar` jadvali |
| `handlers/message.js` | `/start`, `/stop`, `/til`; admin uchun `/admin`, `/stat`, `/url`, `/profil` (bot tavsifi va buyruqlari, uz va ru) |
| `handlers/callback_query.js` | Tugmalar: eslatma «Ha / Yoʻq», til tanlash |
| `handlers/my_chat_member.js` | Botni bloklagan foydalanuvchini roʻyxatdan chiqarish (K4) |
| `endpoints/holat.js`, `endpoints/eslatma.js` | Profil oynasi: eslatma holatini oʻqish va oʻzgartirish, tilni saqlash |
| `endpoints/til.js` | Ilovada tanlangan til botga oʻtadi; bot roʻyxatida yoʻq odam yozilmaydi |
| `endpoints/xato.js` | «Xato haqida xabar»ni admin chatiga yuborish (K5) |
| `endpoints/ochirish.js` | «Maʼlumotlarimni oʻchirish» (F5) |
| `tasks/eslatma.js` | Kunlik eslatma: 25 tadan yuboradi, davomini oʻzi navbatga qoʻyadi, `retry_after` ga amal qiladi |
| `lib/` | Bot matnlari (uz, ru), baza va sozlama yordamchilari |

Jadval `tgcloud.jsonc` da: `"kunlik-eslatma": { "task": "eslatma", "cron": "0 4 * * *" }`. Cron doim UTC, foydalanuvchiga alohida jadval yoʻq.

Admin: `/admin` buyrugʻini birinchi yuborgan foydalanuvchi admin boʻladi (kv da saqlanadi). Egasi botni ochgach darhol shuni yuboradi. `/url <manzil>` Mini App manzilini saqlaydi (eslatma tugmasi va menyu tugmasi uchun; umumiy menyu tugmasi oʻzbekcha, ruschani tanlagan chatda ruscha): kod bu manzilni platformadan ololmaydi.

Sinov: `ilova/sinov/` (bot soxta `sdk` bilan, ilova qoidalari haqiqiy kontent bilan, `npm run sinov:server`); GitHub Actions: `.github/workflows/joylash.yml` (har push da tekshiruv; `TGCLOUD_TOKEN` boʻlsa asosiy tarmoqdan joylash).

### 7.4 Telegram integratsiyasi (rasmiy hujjatdan tekshirildi, Bot API 10.1)

| Nima | Qanday |
|---|---|
| SDK | `<head>` da birinchi skript: `https://telegram.org/js/telegram-web-app.js` |
| Tayyorlik | `Telegram.WebApp.ready()` interfeys chizilgach, `expand()` |
| Mavzu | `colorScheme` (`light` / `dark`) va `themeChanged` hodisasi; tungi rejim shunga ergashadi |
| Ilovaga qaytish | `activated` hodisasi (8.0+) va `visibilitychange`: kun almashsa, karta yangilanadi |
| Sarlavha va fon rangi | `setHeaderColor`, `setBackgroundColor`, `setBottomBarColor` ekran foniga mos |
| Xavfsiz hudud | CSS: `--tg-safe-area-inset-*`, `--tg-content-safe-area-inset-*` (Bot API 8.0+) |
| «Orqaga» | `BackButton.show()`, `onClick`: «Batafsil» va oynalarni yopadi (6.1+) |
| Titrash | `HapticFeedback.selectionChanged()`, `impactOccurred('light')` (6.1+) |
| Saqlash | `CloudStorage` (6.9+), zaxira `localStorage` |
| Server chaqiruvi | `Telegram.WebApp.Serverless.call(nom, maʼlumot, callback)` |
| Til | `initDataUnsafe.user.language_code` |
| Xabar ruxsati | `initDataUnsafe.user.allows_write_to_pm`, kerak boʻlsa `requestWriteAccess()` (6.9+) |
| Ochish | Asosiy Mini App: `https://t.me/<bot>?startapp`; chatdagi menyu tugmasi BotFather da |

Maxfiylik siyosati (2026-12-28, telegram.org): oʻz siyosatimiz boʻlmasa, Telegramning standart siyosati avtomatik amal qiladi va ilova sozlamalarida tugmasi chiqadi, demak ochishga toʻsiq emas. Hammaga ochishdan oldin javob yozsa boʻladigan aloqa manzili kerak: `docs/maxfiylik-siyosati.md`, oxirgi jadval.

Hali tekshirilmagan: Telegram Serverless narxi va chegaralari (hujjatda aniq raqam yoʻq).

### 7.5 Xavfsizlik

- Bot tokeni kodda ham, repozitoriyda ham yoʻq: platforma uni oʻzi ishlatadi. CLI tokeni (`app<id>:<maxfiy>`) faqat egasining kompyuterida (`.tgcloud/`, git ga kirmaydi) va GitHub sirlarida (`TGCLOUD_TOKEN`).
- Endpointlar faqat Mini App dan, haqiqiy Telegram foydalanuvchisi nomidan chaqiriladi; ochiq API yoʻq.
- Admin buyruqlari faqat admin ID si uchun ishlaydi.
- Kontent matn sifatida chiqariladi, HTML sifatida emas.
- «Maʼlumotlarimni oʻchirish» CloudStorage ni ham, bazadagi qatorni ham oʻchiradi.

### 7.6 Papkalar

| Papka | Nima |
|---|---|
| `ilova/` | Mini App (frontend) va Telegram Serverless loyihasi ildizi (`tgcloud.jsonc`) |
| `ilova/tgcloud/` | Bot va endpointlar (faqat shu papkadagi `.js` fayllar serverga joylanadi) |
| `skriptlar/` | Kontent yigʻish va tekshirish |
| `kontent/uz/`, `kontent/ru/` | Qisqa matnlar |

### 7.7 Egasi bajaradigan qadamlar (bir marta)

1. @BotFather da bot yaratish (nom va username). Bajarildi: @polaponim_bot (2026-12-10).
2. Bot sozlamalarida **Serverless** ni yoqish, **CLI Access** dan token olish.
3. Joylash, ikki yoʻldan biri. Kompyutersiz: GitHub sirlariga `TGCLOUD_TOKEN` qoʻshish, keyin Actions → «Tekshirish va joylash» → Run workflow; ilova manzili ish natijasi sahifasida chiqadi. Kompyuterda: `cd ilova && npm install && npx tgcloud login` (token soʻraladi), keyin `npm run deploy` va `npx tgcloud migrate`.
4. Botga darhol `/admin` yuborish. Bajarildi: admin egasi (2026-12-28).
5. Botga `/url https://app<id>.tgcloud.ai/` yuborish (`deploy` chiqargan manzil) va shu manzilni BotFather da **Main Mini App** qilib qoʻyish. Bajarildi (2026-12-28).
6. Tekshirish: `/start`, «Ha», profildagi eslatma, «Xato haqida xabar», `/stat`; eslatmani darhol: `npx tgcloud run tasks/eslatma '{ majburiy: true }'`.
7. `TGCLOUD_TOKEN` GitHub sirlarida boʻlsa, asosiy tarmoqqa har push da avtomatik joylanadi. Bot tokeni hech qayerga qoʻyilmaydi.

Batafsil: `ilova/README.md`, «Joylash».

## 8. Nofunksional talablar

- **N1. Tezlik.** JavaScript 120 KB gacha (gzip; hozir asosiy yigʻma 112 KB, oʻyin rasmlari manzillari 10 KB alohida boʻlakda). Rasmlar SVG. Shrift ilova ichidan, faqat lotin va kirill toʻplamlari. Oʻlchandi (2027-01-02, 9 oylik bola, «Bugun» jumlasi chiqquncha): oddiy mobil internet (1,6 Mbit/s, protsessor 4 marta sekin) 1,8 s, ikkinchi ochilish 0,7 s; juda sekin (400 kbit/s, 6 marta sekin) 5,7–6,2 s, ikkinchi ochilish 1,6 s.
- **N2. Qurilmalar.** Telegram iOS va Android asosiy, Telegram Desktop qoʻshimcha. Eng eski brauzer: Android WebView 80, iOS 14 (`docs/dizayn.md`, «Eski telefonlar»). Boʻlimda kutilmagan xato chiqsa, oq ekran oʻrniga xabar, 103/112 va menyu qoladi. Ekran kengligi 360–480px, balandligi (Telegram sarlavhasidan tashqari) 590px dan: asosiy tugma («Bugun»da jumla, «Batafsil» va bugungi oʻyin) birinchi koʻrinishda menyu ustida turadi.
- **N3. Qulaylik.** Bosish maydoni kamida 44px. Matn kontrasti kamida 4,5:1. Svetofor shakl va soʻz bilan. Ekran oʻquvchi uchun yorliqlar. «Harakatni kamaytirish» sozlamasi hurmat qilinadi. Android sozlamasidagi katta shriftda (1,5 gacha) matn kesilmaydi, hamma tugma ishlaydi (`docs/dizayn.md`, «Katta shrift»).
- **N4. Dizayn.** Faqat `dizayn/tokens.*` ishlatiladi, `docs/dizayn.md` qoidalari amal qiladi. Chizilmagan ekran avval maket qilinadi va egasi tasdiqlaydi: kirish, profil, «Batafsil», javob kartasi holatlari, «Oʻsish» natijasi, boʻsh va xato holatlari, tungi rejim.
- **N5. Maxfiylik.** Faqat kerakli maʼlumot yigʻiladi (7.2). Maxfiylik siyosati oʻzbek va rus tilida boʻladi.
- **N6. Ishonchlilik.** Kontent xatosi oq ekran emas, tushunarli xabar chiqaradi. «Qayta urinish» ikkinchi marta ham yordam bermasa va aloqa bor boʻlsa, ilova oʻzini yangilaydi (Safari yuklanmagan faylni eslab qoladi, yangi versiyada eski fayl yoʻqoladi).

## 9. Test va qabul

- Unit testlar (`npm run sinov:server`, har push da): yosh hisoblash (oy oxiri, kabisa yil), kunlik karta tanlash (B1), oʻyin navbati, svetofor qoidasi (O4–O6): `ilova/sinov/qoidalar.test.mjs`; qidiruv (S5): `ilova/sinov/qidiruv.test.mjs`; saqlash, oʻchirish (F5) va ilovaga qaytish: `ilova/sinov/saqlash.test.mjs`.
- Kontent tekshiruvi (6.3) har commit da ishlaydi.
- Ekranlar 360, 390 va 430px da rasmga olinadi va dizayn bilan solishtiriladi.
- Telegram ichida: iOS, Android, Desktop; yorugʻ va qorongʻi mavzu.
- Bot: start va stop, eslatma, bloklangan foydalanuvchi, admin buyruqlari.

## 10. Bosqichlar

Har bosqich oxirida egasi telefonda koʻradi va «ha» deydi.

| № | Bosqich | Natija | Qabul mezoni |
|---|---|---|---|
| 0 | Tayyorgarlik (egasi) | Bot nomi va username, BotFather da Serverless va CLI tokeni (7.7), logo, mutaxassislar | Roʻyxat yopilgan yoki muddati belgilangan |
| 1 | «Bugun» prototipi | Tayyor | Bajarildi |
| 2 | Profil va yosh | F1–F5, Y1–Y5, interfeys tillari | Sana kiritilganda toʻgʻri nuqta va chip; maʼlumot qayta ochganda saqlanib qoladi |
| 3 | Kontent tartibi va «Bugun» toʻliq | Skriptlar, tekshiruv, 319 + 160 + 33 oʻzbekcha matn, B1–B4 | 16 nuqtaning hammasida karta ochiladi; tekshiruv xatosiz |
| 4 | «Savol» | 55 tashvish kontenti, S1–S6 | Har yosh uchun 6 ta tashvish; qidiruv ishlaydi |
| 5 | «Oʻsish» | O1–O8, natija ekrani | Qoida testlari oʻtadi; qisman javobda natija chiqmaydi |
| 5a | «Oʻyin» (2026-12-11) | OY1–OY6, 175 oʻyin, qadamma-qadam rejim | Har oyda kamida 5 oʻyin; tekshiruv xatosiz; 360 va 390 px da sigʻadi |
| 6 | Telegram ichida | SDK, mavzu va tungi rejim, «Orqaga», Telegram Serverless ga joylash | iOS va Androidda Telegram ichida ishlaydi |
| 7 | Bot | K1–K6, Telegram Serverless | Eslatma kelib, tugma ilovani ochadi; `/stop` ishlaydi |
| 8 | Rus tili | Tarjima, kirill shrift, T1–T5 | Rus qamrovi 100%; mutaxassis koʻrgan |
| 9 | Chiqarish | Yopiq sinov (`docs/yopiq-sinov.md`), keyin hammaga | Sinovchilardan kelgan xatolar tuzatilgan |

## 11. Xavflar

| № | Xavf | Kamaytirish |
|---|---|---|
| 1 | Mutaxassis tekshiruvisiz ochiq chiqarish: notoʻgʻri tibbiy yoʻnaltirish | Egasining qarori (2026-12-10): kutilmaydi, ochiladi. «Qoralama» belgisi, ogohlantirish, xato tugmasi. «Savol» holati ehtiyotkor tanlanadi (shubha boʻlsa sariq). Pediatr birinchi navbatda uch joyni koʻradi: «Savol» holat ranglari, «Shifokorga qachon?» va «Oʻsish» qizil qoidasi |
| 2 | Shaxsiy maʼlumotlar qonuni: maʼlumot Telegram serverlarida turadi (CloudStorage va Serverless bazasi) | Minimal maʼlumot (7.2); yurist bilan tekshirish |
| 3 | 3–8 yoshda kunlik karta tez-tez takrorlanadi | Ikki hafta ichida 12–14 xil asosiy jumla chiqadi, ketma-ket takror yoʻq (B2, 2027-01-02). Chastota qarori (12-boʻlim, 5-savol), keyin kontentni koʻpaytirish |
| 4 | Telegram Serverless yangi platforma: narxi va chegaralari hujjatda aniq emas, shartlari oʻzgarishi mumkin | Server kodi kichik va oddiy (7.3); kerak boʻlsa boshqa hostingga koʻchirish oson: frontend oddiy statik sayt, maʼlumot kam |
| 7 | Joylangan ilova faqat egasining iPhone ida koʻrilgan (2026-12-30, kamchilik topilmadi). Android haqiqiy telefonda koʻrilmagan, eski Chromium 80–99 da sinaldi (2026-12-31) | Yopiq sinov (`docs/yopiq-sinov.md`): Android, `/stat`. Eslatma iPhone ga 9:00 da keldi (2026-12-31) |
| 5 | Rus tibbiy matnining aniqligi | Rusiyzabon mutaxassis tekshiruvi (T4) |
| 6 | Rasmiy logo va maskot yoʻq | Vaqtinchalik oʻrinbosar; chiqarishdan oldin kerak |

## 12. Ochiq savollar

| № | Savol | Tavsiya |
|---|---|---|
| 1 | ~~Bot texnologiyasi~~ | Hal: Telegram Serverless, kod GitHub da (2026-12-10) |
| 2 | Eslatma vaqti hamma uchun bir xilmi yoki ona tanlaydimi? | 1-versiyada 09:00; tanlash keyin |
| 3 | Bir nechta bola kerakmi? | 1-versiyada bitta, maʼlumot tuzilmasi koʻpga tayyor |
| 4 | ~~Tungi rejim 1-versiyadami?~~ | Hal: ha (2026-12-10) |
| 5 | 3–8 yoshda karta har kuni chiqadimi? | Har kuni, takrorlanishni kuzatib, keyin qaror |
| 6 | Koʻp soʻraladigan 6 tashvish tartibini kim belgilaydi? | Claude taklif qiladi, egasi tasdiqlaydi, pediatr koʻradi |
| 7 | Narsa belgilarini (taxminan 100 ta SVG) kim chizadi? | Claude shu uslubda chizadi, egasi tasdiqlaydi |
| 8 | Rasmiy logo va maskot fayllari qachon keladi? | Chiqarishdan oldin |
| 9 | ~~Bot nomi va username~~ | Hal: @polaponim_bot (2026-12-10) |
| 10 | Qizil holatda shoshilinch yordam raqami koʻrsatilsinmi? | Ha, raqam rasmiy manbadan tasdiqlangach |
| 11 | Analitika 1-versiyada qanday? | Faqat bot statistikasi (K6), ilova ichida kuzatuv yoʻq |
| 12 | Mutaxassislar kim, tekshiruv qachon? | Pediatr birinchi: Savol va Oʻsish qizil qoidasi |
| 13 | Maxfiylik siyosati va foydalanish shartlarini kim yozadi? | Claude qoralama yozadi, yurist koʻradi |
| 14 | 2-versiyada qaysi qism pullik boʻladi? | Keyin hal qilinadi |
| 15 | ~~Ochiq chiqarishdan oldin pediatr minimal tekshiruvi~~ | Hal: kutilmaydi, ochiladi (2026-12-10). Xavf: 11-boʻlim, 1 |
| 16 | BotFather qadamlari (7.7): bot, Serverless, CLI tokeni | Egasi bajaradi; token chatga yozilmaydi va repozitoriyga kirmaydi |

## 13. Keyingi versiyalar

- Pullik obuna (Telegram Stars imkoniyati tekshiriladi).
- AI maslahatchi: faqat baza va manbalardan javob beradi, topmasa shifokorga yoʻnaltiradi (`bilim-bazasi/README.md`).
- Bir nechta bola.
- Chala tugʻilgan bolalar uchun tuzatilgan yosh.
- Polapon kitoblari tavsiyasi (`tavsiya_kitob`).
- Chop etiladigan kuzatuv varaqalari (`chop_etiladigan`).
- «Dadasiga yuborish».
- Kirill yozuvi.
- Eslatma vaqtini tanlash.
