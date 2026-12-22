# Dizayn qoidalari

Manba: `dizayn/tokens.json`. Koʻrinishi: `dizayn/ekranlar/uslub-doskasi.png`.

Ilovaning oʻzidan olingan rasmlar (390x844, 2026-12-10): `dizayn/ekranlar/ilova-kunduzgi.png` va `dizayn/ekranlar/ilova-tungi.png`. Maketlar bilan farq boʻlsa, maket emas, shu qoidalar va tokenlar asos.

## Ranglar

| Nom | Kod | Qayerda |
|---|---|---|
| Sut | #FFFAF4 | Ekran foni |
| Oq | #FFFFFF | Karta |
| Tun | #141B34 | Kontur, sarlavha |
| Matn | #2B3050 | Uzun matn |
| Kulrang | #4A5270 | Izoh |
| Quyosh | #FFC21A | Asosiy tugma, faol menyu, polapon |
| Anor | #FF4A3D | Kichik urgʻu (polapon tumshugʻi) |

Sohalar (asosiy, karta foni, qahramon rangi):

| Soha | Asosiy | Fon | Qahramon |
|---|---|---|---|
| Tana | #E3A886 | #F7E1D3 | Toʻpcha #E0793E |
| Aql | #9AB7E4 | #E1E6EF | Kubik #6495E6 |
| Qalb | #E6A3B0 | #F8E0E0 | Yurakcha #E66F8A |
| Jamiyat | #C0ACE3 | #ECE3EF | Egizaklar #A683E2 |
| Muhit | #7CC2B4 | #D8E9E1 | Uycha #34A59A |

Beshta asosiy rang bir xil yorugʻlikda: ustida Tun matn kontrasti 8,3:1.

Svetofor: yashil #86C99A (doira), sariq #F2CB6B (uchburchak), qizil #EC8A88 (kvadrat). Doim shakl va soʻz bilan.

Metod hukmi («Savol», mashhur metodlar) svetofor emas: rangsiz yorliq, belgi (tasdiq, undov, xoch) va soʻz bilan. Svetofor ranglari va shakllari faqat bolaning holati uchun.

## Tungi rejim

Telegram mavzusiga ergashadi (`colorScheme`), Telegramdan tashqarida qurilma sozlamasiga. Tokenlar `dizayn/tokens.css` da `[data-mavzu='tun']` ostida; nomlar oʻzgarmaydi, faqat qiymat almashadi.

| Nom | Kunduzi | Tunda | Qayerda |
|---|---|---|---|
| Sut | #FFFAF4 | #10162B | Ekran foni |
| Oq | #FFFFFF | #1C2442 | Karta |
| Qaymoq | #F6EDE4 | #0A0E1D | Keng ekranda ilovadan tashqi maydon |
| Tun | #141B34 | #F4EFE7 | Kontur, sarlavha |
| Matn | #2B3050 | #D9DCEA | Uzun matn |
| Kulrang | #4A5270 | #AEB5CF | Izoh |
| Soha fonlari | pastel | #3A2A23, #212C4A, #3B2530, #2D2649, #193634 | «Bugun» foni, tashvish kartasi |

Tunda ham oʻzgarmaydigan ranglar:

- **Siyoh** #141B34: yorqin fon ustidagi matn va kontur (sariq tugma, svetofor yorligʻi, faol menyu bandi). Sariq ustida oq matn yozilmaydi.
- **Qogʻoz** #FFFFFF: «Savol» belgisi turadigan doira.
- **Rasm paneli.** Rasmlar konturi doim Siyoh, shuning uchun tunda rasm qorongʻi fonga emas, sohaning och pastel paneliga (`--<soha>-och`, burchagi yumaloq) qoʻyiladi. Rasm fayllarining tungi nusxasi chizilmaydi.

Kontrast (tungi fonlarning hammasida, eng past qiymat): Tun 11,3:1, Matn 9,5:1, Kulrang 6,4:1. Siyoh matn sariq tugmada 10,5:1, svetofor yorliqlarida 6,9:1 dan yuqori.

## Shakl

- Kontur: 2px Tun. Burchak 20–28px, tugma va chiplar toʻliq yumaloq.
- Qattiq soya `0 4px 0 #141B34` faqat asosiy tugma va asosiy kartada.
- Ekranda bitta sariq tugma.

## Shrift

Nunito: 900 sarlavha, 800 yorliq, 600 matn. Karta jumlasi 30px, matn 15px, izoh 13px dan kichik emas.

Jumla uzun boʻlsa yoki ekran past boʻlsa, karta jumlasi 21px gacha kichrayadi va rasm qisqaradi; matn hech qachon kesilmaydi (eng uzun jumlalar 360x520 ekranda tekshirilgan).

**ʻ va ʼ belgilari.** Nunito da ʻ (U+02BB) va ʼ (U+02BC) harf kengligida chizilgan, «boʻlyapti» kabi soʻzlarda oraliq ochilib qoladi. Shuning uchun bu ikki belgi «Polapon Tutuq» shriftidan olinadi: `dizayn/shrift/tutuq-*.woff2`, Nunito ning oʻz ‘ ’ shakllari, toʻrt qalinlikda, har biri 1 KB dan kichik. Qayta yasash: `python3 skriptlar/shrift.py`. Matnda belgilar oʻzgarmaydi (U+02BB, U+02BC), faqat koʻrinishi torayadi. Nunito litsenziyasi (OFL) `dizayn/shrift/OFL.txt` da.

## Qahramonlar

- Polapon: sariq joʻja, boshida tuxum poʻchogʻi. Bu yerdagi SVG vaqtinchalik.
- Besh soha qahramoni: `dizayn/belgilar/qahramon-*.svg`. Oddiy shakl, ikki koʻz, tabassum, 2px kontur.
- Rasmlar shu qismlardan yigʻiladi: polapon, bitta narsa, bir-ikki uchqun, ostida soya.

### Oʻyin qadamlari: odam qahramonlar (2026-12-12)

«Oʻynaymiz» rejimida har qadamning oʻz harakatli rasmi bor: ona (yoki ota) bola bilan shu qadamni qanday qilayotgani. Egasi toʻplamni va onaning sochini (turmak, yon tomonda pecha) tasdiqlagan.

- **Qahramonlar.** Ona: tizzada, tik turgan, qorinda yotgan. Ota. Bola yoshiga qarab: yoʻrgʻakdagi chaqaloq, chaqaloq (yotgan, qorinda, oʻtirgan, emaklayotgan, orqadan), kichkintoy, oʻgʻil, qiz. Yuz: ikki koʻz, qosh, ogʻiz, yonoqda pushti; ifodalar (kulgi, yumuq koʻz, «o», xafa) qatlam bilan almashadi.
- **Rang.** Faqat tokenlar. Teri uchun bitta qoʻshimcha token: `rasm.teri` (`dizayn/tokens.json`), faqat shu rasmlarda. Kontur 2,5px Siyoh, rang tekis, ostida soya.
- **Oʻlcham.** 330x290, yer chizigʻi 262. Ekranda 290px gacha kattalashadi, past ekranda qisqaradi.
- **Harakat.** SVG ichidagi CSS animatsiya, 3–9 soniyalik takrorlanuvchi sikl. Har boʻgʻin (yelka, tirsak, son, tizza) burchak bilan aylanadi; qoʻl kaftni yoʻl boʻylab olib boradi, qoʻldagi narsa kaft bilan birga yuradi.
- **Harakatsiz kadr.** Har element joyida asosiy holatda chizilgan, animatsiya faqat undan ogʻadi. Shuning uchun `<style>` olib tashlansa ham rasm maʼnoli qoladi. Kam harakat sozlamasida («Reduce motion») ilova SVG ni oʻqib, uslubini olib tashlab, shu kadrni koʻrsatadi: `<img>` ichidagi SVG brauzer sozlamasiga oʻzi ergashmaydi.
- **Kontent.** Rasm qadam jumlasini va mashgʻulotning xavfsizlik maydonini koʻrsatadi, yangi maslahat qoʻshmaydi. Xavfsizlik maydoniga zid holat chizilmaydi: masalan, bolaning boshiga roʻmol yopilmaydi (`a_yashir` xavfsizlik maydoni), shuning uchun «Ku-ku» ning 3-qadamida bolaning yuzi qoʻl bilan yashiriladi. «Qayerda yashirindi?» da bola roʻmolni tizzasi oldiga tortib oladi: roʻmol uning yuzidan yuqoriga koʻtarilmaydi. Oʻzi oʻtira olmaydigan yoshdagi bola yolgʻiz oʻtirgan holda chizilmaydi: qoʻlda, tizzada yoki yotgan holda. Masalan, «Ku-ku» da (4–9 oy) bola onaning tizzasida: 1–2-qadamda onaga qarab oʻtiradi (orqadan koʻrinadi), ona roʻmolni oʻz yuziga tutadi.
- **Yasash.** `python3 -m skriptlar.oyin_rasm [id ...]` (repozitoriy ildizidan): `dizayn/oyinlar/<id>-<qadam>.svg` va `royxat.json` (oʻyin → har qadam rasmi yoki `null`). Qahramonlar `skriptlar/oyin_rasm/odamlar.py`, narsalar `narsalar.py` (karta belgilaridan `narsa-*.svg`), sahnalar `oyinlar/y<yosh>.py` da. Qoʻlda chizilmaydi va tahrirlanmaydi: oʻzgarish generatorda.
- **Tekshiruv.** `node skriptlar/tekshir.mjs`: `royxat.json` dagi har oʻyin roʻyxatda bor, rasmlar soni qadamlar soniga teng, har fayl mavjud. Rasmi yoʻq oʻyin ogohlantirish beradi va qadam rejimida avvalgi narsa rasmi chiqadi.

## Belgilar

Hammasi `dizayn/belgilar/` da, SVG, faqat tokendagi ranglar bilan. Roʻyxat: `kontent/belgilar.json`.

| Tur | Fayl | Oʻlcham | Uslub |
|---|---|---|---|
| Narsa (karta rasmi) | `narsa-<kalit>.svg` (33 ta), eski `ayiqcha.svg`, `bulut-jahl.svg` | 100x100 | Tekis rang, 2,5px Siyoh kontur, soya yoʻq |
| «Savol» belgisi | `savol-<kalit>.svg` (24 ta) | 24x24 | Faqat 2px Siyoh chiziq, rang yoʻq |
| Menyu va tugma belgilari | `ilova/src/qismlar/Belgilar.tsx` | 24x24 | 2px chiziq, rangi matn rangidan |

Narsa va «Savol» belgilari vaqtinchalik: rassom chizgan toʻplam kelsa, shu nomlar bilan almashtiriladi (TZ 12.7).

## Oynalar

- «Batafsil», profil, xato haqida xabar: toʻliq ekranli oyna, pastdan koʻtariladi, oʻng yuqorida dumaloq «Yopish». Telegram «Orqaga» tugmasi va Esc faqat eng ustki oynani yopadi.
- Qaytarib boʻlmaydigan amal (maʼlumotni oʻchirish, javoblarni tozalash): ekran pastida kichik karta, «Bekor qilish» va sariq tasdiq tugmasi. Brauzerning `confirm` oynasi ishlatilmaydi.
- Qisqa xabar: menyu ustida 2,6 soniya turadigan qora yorliq.

## Ilhom manbai

Egasi koʻrsatgan shablonlardan tamoyillar olingan: maskotli bosh ekran, pastel kartalar, ingichka kontur, pastki menyu. Ulardagi tayyor personaj va ekranlar koʻchirilmagan va koʻchirilmasin.

## Logo va nom

**Qaror (2026-12-10): nom Polaponim, belgi «Yuz», yozuv kichik harfda, i ning nuqtasi sariq.** Koʻrinishi: `dizayn/ekranlar/polaponim-logo.png` (2-variant).

| Fayl (`dizayn/logo/`) | Nima |
|---|---|
| `polaponim-belgi.svg` | Belgi: tuxum poʻchogʻidagi polapon yuzi, 200x200. Manba fayl |
| `polaponim-logo.svg` | Yotiq logo: belgi + «polaponim» |
| `polaponim-logo-tun.svg` | Shuning oʻzi, qorongʻi fon uchun (harflar #F4EFE7) |
| `polaponim-logo-tik.svg` | Tik logo: belgi yozuv ustida |
| `polaponim-yozuv.svg` | Faqat yozuv |
| `polaponim-avatar.svg`, `.png` | Telegram avatari, 640x640, Quyosh-och fonda; doira qilib kesilganda belgi toʻliq sigʻadi |
| `prototiplar/` | Tanlanmagan belgilar (qoralama, ishlatilmaydi) |

- Harflar Nunito 900 dan konturga aylantirilgan (shrift kerak emas). Qayta yasash: `python3 skriptlar/logo.py`.
- Logo qoʻlda qayta chizilmaydi va shrift bilan terilmaydi: faqat shu fayllar ishlatiladi.
- Matn ichida nom bosh harf bilan yoziladi: «Polaponim». Kichik harf faqat logoda.
- Ilovada: kirish ekranida yozuv (34px), profil pastida yotiq logo (40px). Harflar rangi mavzuga ergashadi, belgi va sariq nuqta oʻzgarmaydi (`ilova/src/qismlar/Logo.tsx`).
- Belgi atrofida kamida belgi enining 1/4 qismicha boʻsh joy.
- Belgi vaqtinchalik polapon rasmidan chizilgan; rasmiy maskot kelsa, qayta chiziladi.
- Bot manzili: @polaponim_bot (2026-12-10). Tovar belgisi boʻshligi tekshirilmagan.

Koʻrib chiqilgan variantlar (hammasi qoralama):

**1-tur (2026-12-10), hozirgi uslubda.** Rasmlar: `dizayn/ekranlar/logo-prototiplar.png`, `dizayn/ekranlar/nom-prototiplar.png`. Belgilar fayli: `dizayn/logo/prototiplar/` (200x200, 5px Siyoh kontur, faqat tokendagi ranglar).

- Logo belgisi (Telegram avatari va ilova belgisi uchun): A · Yuz (tavsiya), B · Tong, C · Bagʻir, D · Suhbat, E · Qadamlar, F · Gul.
- Nom: Polapon Olami (hozirgi, tavsiya), Polapon Bugun, Polapon Qadam, Polaponim, Tetapoya, Oyijon.
- Bot manzili (username) va tovar belgisi boʻshligi hech bir nom uchun tekshirilmagan.

**2-tur (2026-12-10): polaponga bogʻlanmagan variantlar.** Egasi: nom va logo Polaponga aloqador boʻlishi shart emas. Rasm: `dizayn/ekranlar/logo-nom-prototiplar-2.png`. Har biri nom va belgi jufti: Aylanay (tavsiya), Dilband, Nihol, Tetapoya, Ilk, Birga; zaxira nomlar: Tetik, Tong, Navnihol, Oyijon. Belgilar: `dizayn/logo/prototiplar/`. Yozuv Nunito da terilgan; tanlangan variant uchun harflar alohida chiziladi. Polaponsiz nom tanlansa, ilova nomi va hujjatlar almashadi; ilova ichidagi qahramon haqida alohida qaror kerak.

**Avvalgi qoralama.** `dizayn/ekranlar/logo-va-nom.png`: A · Bagʻir, B · Gul, C · Tuxum-olam (3D olam konsepsiyasi uchun chizilgan, u rad etilgan).
