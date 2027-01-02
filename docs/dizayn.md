# Dizayn qoidalari

**«Hikoya» (egasi, 2026-12-24).** Manba: `dizayn/tokens.json`, CSS nusxasi: `dizayn/tokens.css`. Koʻrinishi: `dizayn/ekranlar/` (ilovaning oʻzidan olingan rasmlar). Qaysi prototipdan: `dizayn/prototiplar/README.md`. Avvalgi, qora konturli uslub: `dizayn/avvalgi/kontur-uslubi/`.

Bir jumlada: iliq rasm, bitta jumla va oq yumaloq kartalar, ekranda bitta qora tugma.

**«Bugun»: «Birlashgan» (egasi, 2026-12-30, `docs/qarorlar.md`, 54).** Ranglar va shrift shu, tuzilishi boshqa: varaq tugmalari (tanlangani nastarin), katta nastarin karta (34px burchak) ichida jumla, rasm va biroz qiya ikki kichik karta, ostida bosqich va toʻrt pastel yoʻnalish kartasi. Qora tugma yoʻq: «Batafsil» matnli tugma.

**«Oʻyin»: shu tuzilishda (2026-12-30, `docs/qarorlar.md`, 58).** Fon och kulrang, yirik sarlavha, qadamlar kichik rasmli kartalarda (tanlangani nastarin chegara va fon bilan), ostida bitta oq karta: kulrang tasmada vaqt va kerakli narsalar, nastarin katakda harakatli rasm, jumla, qora «Oʻynaymiz». Qadamma-qadam rejim: butun fon nastarin, tepada yoʻl chiziqlari va rasm, pastda oq varaq (34px burchak), dumaloq «Orqaga» va qora «Keyingi».

## Ranglar

| Token | Kunduzi | Tunda | Qayerda |
|---|---|---|---|
| `sahifa` | #EFEEF2 | #16121E | Ekran foni |
| `karta` | #FFFFFF | #241E30 | Karta, varaq, menyu |
| `tashqi` | #E1DFE8 | #0D0A13 | Keng ekranda ilovadan tashqi maydon |
| `siyoh` | #17131F | #F5F1FB | Sarlavha, asosiy jumla |
| `matn` | #3A3346 | #DCD5E8 | Uzun matn |
| `kulrang` | #635C70 | #B2A9C0 | Izoh |
| `nastarin` | #C29BFB | #BC92FA | Yagona urgʻu: dumaloq tugmalar, oʻsish ustunlari |
| `nastarin-toq` | #A872F5 | #BC92FA | Oʻyin plitasi, hozirgi yosh ustuni |
| `nastarin-matn` | #6F38C4 | #CFAEFF | Matnli tugma, faol menyu bandi |
| `nastarin-och` | #EEE4FE | #382C50 | Belgi orqasi |
| `tugma` / `tugma-matn` | #17131F / #FFFFFF | #F5F1FB / #17131F | Asosiy tugma |
| `osmon-tepa` → `osmon-past` | #F3EBFF → #D3BBFC | #2C2340 → #4A3A70 | Rasm ortidagi osmon |

Tungi rejim Telegram mavzusiga ergashadi (`colorScheme`), Telegramdan tashqarida qurilma sozlamasiga: `[data-mavzu='tun']`. Rasmlarning tungi nusxasi yoʻq: kontursiz boʻlgani uchun ikkala fonda ham koʻrinadi.

Toʻrt yoʻnalish (bosh ekran) va sohalar: fon va shu fondagi belgi rangi.

| | Fon | Belgi |
|---|---|---|
| Fikrlash (aql) | #ECE6F9 | #6A45B8 |
| Harakat (tana) | #DFF1E7 | #28705F |
| Nutq | #FBE3DB | #A8482F |
| His-tuygʻular (qalb) | #FCEFC4 | #8A6100 |
| Jamiyat | #FBE3EC | #A33A66 |
| Muhit | #E0ECF8 | #2F5F92 |

Svetofor: yashil #2F9E6B (doira), sariq #F0AE2C (uchburchak), qizil #D2453A (kvadrat). Doim shakl va soʻz bilan. Javob oynasining tepasi shu rangning och tusida.

«103 yoki 112 ga qoʻngʻiroq qiling» boʻlagi ilovadagi yagona toʻliq qizil karta: `--qizil` 14% qoramtir, oq matn (kunduz va tunda bir xil, kontrast 5,6:1), kvadrat shakl. «Kutmasdan shifokorga» esa och qizil tusda qoladi: ikkalasi adashmasin.

Metod hukmi («Savol», mashhur metodlar) svetofor emas: rangsiz yorliq, belgi (tasdiq, undov, xoch) va soʻz bilan. Svetofor ranglari va shakllari faqat bolaning holati uchun.

Kontrast 2026-12-24 da ilovaning oʻzida oʻlchandi (uz va ru, kunduz va tun, hamma ekran): matn 4,5:1 dan past joy yoʻq.

### Eski telefonlar

Eng eski qoʻllanadigan brauzer: Android WebView 80 va iOS 14 (`ilova/vite.config.ts`, `target`). 2026-12-31 da haqiqiy Chromium 80, 87, 91 va 99 da koʻrildi: 87 dan boshlab koʻrinish yangi telefondagidek, 80 da oraliqlar zichroq, lekin hammasi oʻqiladi. iOS 14–15 haqiqiy telefonda sinalmagan.

- Aralash rang `color-mix()` bilan yozilmaydi: tayyor qiymat `dizayn/tokens.css` ga token boʻlib qoʻshiladi (`qizil-toq`, `qizil-karta`, `ustun`, `chiziq-bosh` va boshqalar). Asosiy rang oʻzgarsa, hosilasi ham qayta hisoblanadi: ulushlar `dizayn/tokens.json` da, `hosila`.
- `var()` bor qatorda zaxira qator ishlamaydi: brauzer qiymatni kech tekshiradi va uslubni butunlay tashlab yuboradi. Balandlik uchun `--ekran-boyi` ishlatiladi, toʻgʻridan-toʻgʻri `100dvh` emas.
- Qoidani `ilova/sinov/eski-telefon.test.mjs` tekshiradi.

### Katta shrift

Android WebView matnni telefon sozlamasidagi shrift oʻlchamiga koʻpaytiradi (`font-size` va px dagi `line-height`), px dagi qutilarni esa yoʻq. iPhone da bunday emas. Telegram buni oʻchirib qoʻygan-qoʻymagani tasdiqlanmagan, shuning uchun ilova tayyor turadi (2027-01-02):

- `ilova/src/shrift.ts` ochilishda necha marta kattalashganini oʻlchaydi: `--yirik` (1–2) va 1,15 dan boshlab `yirik` sinfi. Oddiy shriftda ekran oʻzgarmaydi.
- Qoidalar `uslub.css` oxirida, «Katta shrift». Sarlavhalar kamroq kattalashadi, joy matn va tugmaga qoladi. Yonma-yon qatorlar (menyu, sana gʻildiragi, oʻlchamlar jadvali) 1,5 dan keyin kattalashmaydi.
- Yangi matnli qutiga qattiq `height` berma: `min-height` ishlat yoki `calc(… * var(--yirik))`. `em` ga ishonma: WebView uni kattalashtirmasligi mumkin.
- Tekshirish: CSS dagi `font-size` va `line-height` px qiymatlarini 1,15, 1,3 va 1,5 ga koʻpaytirib, 360 va 390px da hamma ekranni aylan.

## Shakl

- Kontur yoʻq. Karta fondan rangi va yumshoq soyasi (`--soya`) bilan ajraladi.
- Burchak: karta 26px, varaq 36px, tugma va tepadagi yorliq toʻliq yumaloq.
- Ekranda koʻpi bilan bitta asosiy tugma («Bugun»da yoʻq): toʻliq enli, qora (tunda oq), 56px. Yonida koʻpi bilan bitta dumaloq nastarin tugma.
- Menyu pastda suzadi: toʻrt band, belgi va soʻz.
- Bosish maydoni kamida 44px.

## Shrift

Inter Tight (`@fontsource/inter-tight`, OFL): 600 sarlavha va yorliq, 500 matn, 400 izoh. Jumla 30px, sarlavha 34px, tugma 18px, matn 17px, izoh 14px. Harf oraligʻi sarlavhada biroz zich. ʻ va ʼ shu shriftda toʻgʻri chiqadi, alohida belgi shrifti kerak emas.

Jumla uzun yoki ekran past boʻlsa, jumla kichrayadi va rasm qisqaradi; matn kesilmaydi. Tekshirilgan oʻlchamlar: 390x844, 390x700, 360x640, 768x900; «Bugun» 2026-12-30 da: 320x640, 360x640, 360x740, 375x667, 390x844, 430x932.

## Rasmlar

| Tur | Joyi | Nima |
|---|---|---|
| Bosh rasmlar | `dizayn/rasmlar/` (40 ta) | Quchoq (ona va bola), bagʻrida, bola yuzi, uxlayotgan chaqaloq, polaponning besh holati, «Bilib qoʻying» uchun 31 rasm (`bilib-*`) |
| «Savol» yuzlari | `dizayn/yuzlar/` (55 ta) | Bitta ifoda va bitta belgi, 220x214, javob matniga zid kelmaydi (1 yoshgacha koʻrpasiz); `skriptlar/bosh_rasm/savol_yuz.py` |
| Oʻyin qadamlari | `dizayn/oyinlar/` | Harakatli, 330x290 (pastda) |
| Narsa | `dizayn/belgilar/narsa-<kalit>.svg` | 100x100, tekis rang, kontursiz |

- Bosh rasmlar generatordan: `python3 -m skriptlar.bosh_rasm`. Qoʻlda tahrirlanmaydi.
- Odamli bosh rasmlar (`quchoq`, `bagrida`, `bola`, `uyqu`, `bilib-*`) ham profilda tanlangan koʻrinishda chiqadi (egasi, 2026-12-28), sarlavhadagi bola yuzi ham. Polapon rasmlari oʻzgarmaydi.
- `bilib-*`: oʻyin qadamlarida mosi boʻlmagan «Bilib qoʻying» jumlalariga (`skriptlar/bosh_rasm/bilib.py`, 2–6 yosh: `bilib_katta.py`), harakatli, koʻrinishga moslashadi. Narsa taqiqlansa, bola yonida oq doirada shu narsa, ustida qizil halqa va qiya chiziq: faqat rang emas, shakl ham. Narsa kerak boʻlsa (ovqat, tish choʻtkasi, uyqu soati), yashil halqa va «ptichka». Xavfli holat koʻrsatilmaydi: choʻkish jumlasida ona bolaning qoʻlidan ushlab turibdi.
- `uyqu`: chaqaloq chalqancha, tekis joyda yotadi. Yostiq, oʻyinchoq va soch banti chizilmaydi.
- «Bugun»ning qaysi jumlasida qaysi rasm chiqishi: `kontent/bosh-rasmlar.json`. Rasm jumlaga zid boʻlmasin.
- Ortida ikki och doira (`--halqa`); oʻyin qadami rasmida doira yoʻq, uning oʻz foni bor. Yuzlar varaq ostiga kirmasin: past ekranda ham tekshiriladi.
- «Bugun» va «Oʻyin»da oʻyin rasmi yaqin koʻrinishda: xona foni yashiriladi (`class="fon"`), rasm odamlar egallagan joygacha qirqiladi (`data-yaqin`), ortida doiralar. Rasm oʻzgarsa: `python3 -m skriptlar.oyin_rasm`, keyin `node skriptlar/qirqim.mjs`. Qoʻl, daraxt yoki bino rasm chetidan chiqadigan 13 rasm (`skriptlar/oyin_rasm/__main__.py`, `OCHIQ`) «Oʻyin»da tekis kesilmaydi, kartaning chetigacha davom etadi.
- Polapon: sariq joʻja, vaqtinchalik oʻrinbosar, rasmiy maskot emas. Bosh qahramon ona va bola; polapon yosh kartasida, «Oʻsish» yoʻlida va natijada.

### Oʻyin qadamlari: odam qahramonlar (2026-12-12)

«Oʻynaymiz» rejimida har qadamning oʻz harakatli rasmi bor: ona (yoki ota) bola bilan shu qadamni qanday qilayotgani. Egasi toʻplamni va onaning sochini (turmak, yon tomonda pecha) tasdiqlagan.

- **Qahramonlar.** Ona: tizzada, tik turgan, qorinda yotgan. Ota. Buvi: roʻmol, koʻzoynak, nimcha. Opa (oʻrtoq va dugona ham shu qiz). Bola yoshiga qarab: yoʻrgʻakdagi chaqaloq, chaqaloq (yotgan, qorinda, oʻtirgan, emaklayotgan, orqadan), kichkintoy, bola. Pufak, surat va telefon ekranidagi kichik yuzlar ham shu odamlarniki (`skriptlar/oyin_rasm/yuzcha.py`). Yuz: ikki koʻz, qosh, ogʻiz, yonoqda pushti; ifodalar (kulgi, yumuq koʻz, «o», xafa) qatlam bilan almashadi.
- **Koʻrinish (egasi, 2026-12-28).** Hamma qahramon silliq soyali: kattaroq koʻz, kiprik, yonoq, gulli koʻylak, kaft va barmoqlar. Tanlanadi: ona sochi (turmak, uzun, roʻmol) va koʻylagi (5); bola jinsi va kiyimi (4); ota koʻrinishi (soqolsiz, soqolli, doʻppili) va koʻylagi (4); buvi roʻmoli (4) va koʻylagi (4); opa sochi (kokil, oʻrim, kalta) va koʻylagi (4). Shakllar har rasmda qatlam boʻlib turadi, bittasi koʻrinadi; ranglar CSS oʻzgaruvchilarida (`qahramon` tokenlari). Ona profilda oʻzgartiradi («Qahramonlar»), hammasi boshidan ochiq: ball, qulf, xarid yoʻq. Asosiy koʻrinish: har qatordagi birinchi variant. Bola qiz boʻlsa va opa sochi tanlanmagan boʻlsa, opa oʻrim soch bilan chiqadi: ikki qiz bir xil koʻrinmasin. Opaning koʻylak ranglari bola kiyimi ranglarida yoʻq. «Bugun»da oʻyin rasmi chiqqan joyda ham shu koʻrinish. Bosh rasmlar ham shu koʻrinishda. Profilda besh varaq (Ona, Bola, Ota, Buvi, Opa): bir vaqtda bitta qahramon, tepada u qatnashgan jonli sahna.
- **Fon.** Sahna ortida xira xona yoki hovli (`fon.py`), tunda yanada xira. Sahnaning oʻz derazasi, soati yoki javoni boʻlsa fon derazasiz (`__main__.py`, `FON`).
- **Rang.** Faqat tokenlar: `dizayn/tokens.json`, `rasm` va `qahramon`. Qora kontur yoʻq: har shakl oʻz rangining toʻqroq soyasi bilan ajraladi, soch va qosh jigarrang (`skriptlar/oyin_rasm/uslub.py`). Matnda rang aytilgan narsa shu rangda qoladi: «qizil kubik» qizil.
- **Oʻlcham.** 330x290, yer chizigʻi 262. Ekranda 290px gacha kattalashadi, past ekranda qisqaradi.
- **Harakat.** SVG ichidagi CSS animatsiya, 3–9 soniyalik takrorlanuvchi sikl. Har boʻgʻin (yelka, tirsak, son, tizza) burchak bilan aylanadi; qoʻl kaftni yoʻl boʻylab olib boradi, qoʻldagi narsa kaft bilan birga yuradi. Koʻz ochib-yumish, nafas va soch tebranishi doimiy. Sikl boʻsh kadrdan boshlanmaydi: boshlanishi 3% oldinga surilgan, ayrim sahnalarda koʻproq (`__main__.py`, `BOSHI`).
- **Yuz va qoʻl (2026-12-28).** Bir vaqtda bitta koʻz va bitta ogʻiz qatlami koʻrinadi, ogʻiz shakli kamida 0,17 soniya turadi, sikl tutashgan joyda yuz miltillamaydi. Tirsak gavda tomonga qayrilmaydi, qoʻl oldinga choʻzilganda qisqarib koʻrinadi, kaft yuzni kesib oʻtmaydi (yuzga tegish qadamning oʻzida aytilmagan boʻlsa). Chapakda ikki kaft bir nuqtada uchrashadi. Har kaftda toʻrt barmoq va bosh barmoq toʻgʻri tomonda.
- **Harakatsiz kadr.** Har element joyida asosiy holatda chizilgan, animatsiya faqat undan ogʻadi. Shuning uchun harakat uslubi olib tashlansa ham rasm maʼnoli qoladi. SVG da ikki uslub bor: birinchisi ranglar va koʻrinish (ichida `/*k*/…/**/` belgisi: ilova tanlangan koʻrinishni shu yerga qoʻyadi, `ilova/src/qahramon.ts`), ikkinchisi `<style class="h">` faqat harakat. Kam harakat sozlamasida («Reduce motion») ilova SVG ni oʻqib, ikkinchisini olib tashlab, shu kadrni koʻrsatadi: `<img>` ichidagi SVG brauzer sozlamasiga oʻzi ergashmaydi.
- **Kontent.** Rasm qadam jumlasini va mashgʻulotning xavfsizlik maydonini koʻrsatadi, yangi maslahat qoʻshmaydi. Xavfsizlik maydoniga zid holat chizilmaydi: masalan, bolaning boshiga roʻmol yopilmaydi (`a_yashir` xavfsizlik maydoni), shuning uchun «Ku-ku» ning 3-qadamida bolaning yuzi qoʻl bilan yashiriladi. «Qayerda yashirindi?» da bola roʻmolni tizzasi oldiga tortib oladi: roʻmol uning yuzidan yuqoriga koʻtarilmaydi. Oʻzi oʻtira olmaydigan yoshdagi bola yolgʻiz oʻtirgan holda chizilmaydi: qoʻlda, tizzada yoki yotgan holda. Masalan, «Ku-ku» da (4–9 oy) bola onaning tizzasida: 1–2-qadamda onaga qarab oʻtiradi (orqadan koʻrinadi), ona roʻmolni oʻz yuziga tutadi.
- **Yasash.** `python3 -m skriptlar.oyin_rasm [id ...]` (repozitoriy ildizidan): `dizayn/oyinlar/<id>-<qadam>.svg` va `royxat.json` (oʻyin → har qadam rasmi yoki `null`), `korinish.json` (tanlovlar va ranglar, ilova shundan oʻqiydi). Qahramonlar `skriptlar/oyin_rasm/odamlar.py` (shakllar `shakl.py`, tanlovlar `korinish.py`), narsalar `narsalar.py` (karta belgilaridan `narsa-*.svg`), sahnalar `oyinlar/y<yosh>.py` da. Qoʻlda chizilmaydi va tahrirlanmaydi: oʻzgarish generatorda.
- **Tekshiruv.** `node skriptlar/tekshir.mjs`: `royxat.json` dagi har oʻyin roʻyxatda bor, rasmlar soni qadamlar soniga teng, har fayl mavjud, har rasmda koʻrinish belgisi va alohida harakat uslubi bor, har tanlovning ikki tilda nomi bor. Rasmi yoʻq oʻyin ogohlantirish beradi va qadam rejimida avvalgi narsa rasmi chiqadi.

## Belgilar

| Tur | Fayl | Uslub |
|---|---|---|
| «Savol» belgisi | `dizayn/belgilar/savol-<kalit>.svg` (24 ta) | 24x24, chiziq, rangli doira ichida. Ilovada ishlatilmaydi (56-qaror: oʻrnida yuzlar) |
| Menyu, tugma va yoʻnalish belgilari | `ilova/src/qismlar/Belgilar.tsx` | 24x24, 2px chiziq, rangi matn rangidan |

Narsa va «Savol» belgilari vaqtinchalik: rassom chizgan toʻplam kelsa, shu nomlar bilan almashtiriladi (TZ 12.7). Roʻyxat: `kontent/belgilar.json`. Emoji ishlatilmaydi.

## Oynalar

- «Batafsil», javob, profil, xato haqida xabar: toʻliq ekranli oyna, pastdan koʻtariladi. Tepada oq yorliq: nom, oʻngda dumaloq «Yopish». Telegram «Orqaga» tugmasi va Esc faqat eng ustki oynani yopadi.
- Qaytarib boʻlmaydigan amal (maʼlumotni oʻchirish, javoblarni tozalash): ekran pastida kichik karta, «Bekor qilish» va tasdiq tugmasi. Brauzerning `confirm` oynasi ishlatilmaydi.
- Qisqa xabar: menyu ustida 2,6 soniya turadigan qora yorliq.

## Ilhom manbai

Egasi koʻrsatgan namunalardan faqat tamoyillar olingan: och fon, bitta nastarin rang, oq yumaloq kartalar, suzuvchi menyu, iliq ona-bola rasmi. Ulardagi rasm, personaj va ekranlar koʻchirilmagan va koʻchirilmasin.

## Logo va nom

**Qaror (2026-12-10): nom Polaponim, belgi «Yuz», yozuv kichik harfda, i ning nuqtasi sariq.** Koʻrinishi: `dizayn/ekranlar/polaponim-logo.png` (2-variant).

| Fayl (`dizayn/logo/`) | Nima |
|---|---|
| `polaponim-belgi.svg` | Belgi: tuxum poʻchogʻidagi polapon yuzi, 200x200. Manba fayl |
| `polaponim-logo.svg` | Yotiq logo: belgi + «polaponim» |
| `polaponim-logo-tun.svg` | Shuning oʻzi, qorongʻi fon uchun (harflar #F4EFE7) |
| `polaponim-logo-tik.svg` | Tik logo: belgi yozuv ustida |
| `polaponim-yozuv.svg` | Faqat yozuv |
| `polaponim-avatar.svg`, `.png` | Telegram avatari, 640x640, och sariq fonda; doira qilib kesilganda belgi toʻliq sigʻadi |
| `prototiplar/` | Tanlanmagan belgilar (qoralama, ishlatilmaydi) |

- Harflar Nunito 900 dan konturga aylantirilgan (dizayn almashganda logo oʻzgarmadi) (shrift kerak emas). Qayta yasash: `python3 skriptlar/logo.py`.
- Logo qoʻlda qayta chizilmaydi va shrift bilan terilmaydi: faqat shu fayllar ishlatiladi.
- Matn ichida nom bosh harf bilan yoziladi: «Polaponim». Kichik harf faqat logoda.
- Ilovada: kirish ekranida yozuv (34px), profil pastida yotiq logo (40px). Harflar rangi mavzuga ergashadi, belgi va sariq nuqta oʻzgarmaydi (`ilova/src/qismlar/Logo.tsx`).
- Belgi atrofida kamida belgi enining 1/4 qismicha boʻsh joy.
- Belgi vaqtinchalik polapon rasmidan chizilgan; rasmiy maskot kelsa, qayta chiziladi.
- Bot manzili: @polaponim_bot (2026-12-10). Tovar belgisi boʻshligi tekshirilmagan.

Koʻrib chiqilgan variantlar (hammasi qoralama):

**1-tur (2026-12-10), oʻsha paytdagi konturli uslubda.** Rasmlar: `dizayn/ekranlar/logo-prototiplar.png`, `dizayn/ekranlar/nom-prototiplar.png`. Belgilar fayli: `dizayn/logo/prototiplar/` (200x200, 5px Siyoh kontur, faqat oʻsha paytdagi tokenlar).

- Logo belgisi (Telegram avatari va ilova belgisi uchun): A · Yuz (tavsiya), B · Tong, C · Bagʻir, D · Suhbat, E · Qadamlar, F · Gul.
- Nom: Polapon Olami (hozirgi, tavsiya), Polapon Bugun, Polapon Qadam, Polaponim, Tetapoya, Oyijon.
- Bot manzili (username) va tovar belgisi boʻshligi hech bir nom uchun tekshirilmagan.

**2-tur (2026-12-10): polaponga bogʻlanmagan variantlar.** Egasi: nom va logo Polaponga aloqador boʻlishi shart emas. Rasm: `dizayn/ekranlar/logo-nom-prototiplar-2.png`. Har biri nom va belgi jufti: Aylanay (tavsiya), Dilband, Nihol, Tetapoya, Ilk, Birga; zaxira nomlar: Tetik, Tong, Navnihol, Oyijon. Belgilar: `dizayn/logo/prototiplar/`. Yozuv Nunito da terilgan; tanlangan variant uchun harflar alohida chiziladi. Polaponsiz nom tanlansa, ilova nomi va hujjatlar almashadi; ilova ichidagi qahramon haqida alohida qaror kerak.

**Avvalgi qoralama.** `dizayn/ekranlar/logo-va-nom.png`: A · Bagʻir, B · Gul, C · Tuxum-olam (3D olam konsepsiyasi uchun chizilgan, u rad etilgan).
