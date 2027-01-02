# Qisqa kontent

Ekranlar bazadagi uzun matnni emas, undan olingan qisqa matnni koʻrsatadi. Bu papkada shu qisqa matnlar turadi. Uzun matn («Batafsil») bazaning oʻzidan olinadi.

## Qoidalar

- Asosiy jumla 15 soʻzgacha.
- Yangi fakt qoʻshilmaydi. Raqamlar va yosh chegaralari bazadagidek qoladi.
- Har yozuvda `manba_maydon`: bazaning qaysi maydonidan olingan.
- `holat`: `qoralama`, `mutaxassis_tekshiruvida` yoki `tasdiqlangan` (bazadagi bilan bir xil). Mutaxassis koʻrmaguncha `qoralama`.
- Yozuv: ʻ (U+02BB), ʼ (U+02BC), « ». Emoji yoʻq.
- CDC koʻnikmalari (2 oy – 5 yosh) tarjima qilinmaydi: mazmuni oʻz soʻzimiz bilan yoziladi, maʼno va yosh chegarasi saqlanadi.
- Tashxis qoʻyilmaydi. Sariq va qizil holatda shifokorga yoʻnaltiriladi.

Tekshiruv: `node skriptlar/tekshir.mjs` (ilova yigʻilganda ham ishlaydi). U qamrovni, soʻz sonini, raqamlarni, yozuv belgilarini va `manba_maydon` larni tekshiradi.

## Fayllar

| Fayl | Nima | Soni |
|---|---|---|
| `yoshlar.json` | 16 yosh nuqtasi: oy va har tilda qisqa nom (`{"uz": "1,5 yosh", "ru": "1,5 года"}`) | 16 |
| `belgilar.json` | Ruxsat etilgan rasm va belgi nomlari | — |
| `bosh-rasmlar.json` | «Bugun»ning katta rasmlari: har koʻnikma, afsona va oʻyin boʻlmagan mashgʻulotga bittadan | — |
| `yonalishlar.json` | Toʻrt yoʻnalish: bazadagi `soha` belgisi qaysi yoʻnalishga kirishi | 4 |
| `uz/bosqichlar.json`, `ru/bosqichlar.json` | Yosh bosqichi nomi, har biri bazadagi bitta koʻnikmadan (`manba_maydon`) | 13 |
| `aloqa.json` | Onalar yozadigan akkaunt va ishlab chiquvchi nomi (profildagi «Bizga yozish»). Hozir boʻsh: egasi @nomini berishi kerak | 1 |
| `uz/interfeys.json` | Tugma, sarlavha va xabarlar | — |
| `uz/konikmalar/<oy>oy.json` | Koʻnikma va tavsiyalar: «Nima boʻlyapti» jumlasi va «Oʻsish» savoli | 319 |
| `uz/mashgulotlar.json` | «Bugun sinab koʻring» va «Oʻyin» jumlasi | 228 |
| `yashirilgan.json` | Bazada bor, lekin ilovada koʻrsatilmaydigan mashgʻulotlar va sababi (hozir `t_lanka`) | 1 |
| `oyinlar.json` | «Oʻyin» boʻlimiga kiradigan mashgʻulotlar roʻyxati (id) va chiqarilganlar sababi | 175 |
| `odatlar.json` | Kundalik odatlar: har biri bazadagi mashgʻulot(lar)ga bogʻlangan; «Bugun» Batafsil ichida chiqadi | 9 |
| `uz/odatlar.json`, `ru/odatlar.json` | Odat nomi (3 soʻzgacha) | 9 |
| `uz/olchamlar.json`, `ru/olchamlar.json` | «Oʻlchamlar» kartasidagi jumla; raqam va izohlar bazadagi `kutubxona/olchamlar.json` dan | 1 |
| `uz/afsonalar.json` | «Bilib qoʻying» jumlasi | 50 |
| `uz/natijalar.json` | «Oʻsish» natija matnlari | 31 |
| `uz/savollar.json` | «Savol» tashvishlari | 55 |
| `shoshilinch.json` | «Savol» → «Hammasi» boshidagi «Shoshilinch» guruhi: tashvish kalitlari, tartibi bilan | 8 |
| `uz/metodlar.json` | «Savol»dagi mashhur metodlar: bazada `hukm` maydoni bor hammasi | 22 |
| `ru/` | Xuddi shu tuzilma, rus tilida, va `ru/baza/`: «Batafsil» matnlari tarjimasi (pastda) | |
| `namuna_*.json` | Birinchi namunalar (tarix uchun; ilova ishlatmaydi) | 3 |

Ilova bu fayllarni nusxalamaydi: yigʻish paytida `skriptlar/yigish.mjs` ularni baza bilan birlashtirib, har yosh nuqtasi uchun bitta paket qiladi.

## Format

### Koʻnikmalar: `uz/konikmalar/24oy.json`

Har kartadagi yozuvlar bazadagi `normal_holat` bilan bir xil tartibda va sonda.

```json
{
 "yosh_oy": 24,
 "holat": "qoralama",
 "kartalar": {
  "24oy_qalb": [
   {
    "manba_maydon": "24oy_qalb.normal_holat[0]",
    "matn": "2 yoshda bola boshqalar xafa boʻlganini seza boshlaydi.",
    "savol": "Boshqalar xafa boʻlganini sezadi"
   }
  ]
 }
}
```

- `matn`: «Bugun»dagi jumla, 15 soʻzgacha.
- `savol`: «Oʻsish»dagi qisqa koʻnikma, odatda 5 soʻzgacha, manbadagi «yoki», «yordam bilan», «urinadi» kabi shart tushib qolsa, 7 tagacha, «Ha / Hali yoʻq» deb javob beriladigan shaklda. Muhit kartalarida `savol` yoʻq: ular koʻnikma emas, tavsiya. Ona uyda kuzatib «Ha» yoki «Hali yoʻq» deya olmaydigan bandlarda ham `savol` yozilmaydi (masalan refleks, oʻrtacha boʻy, «oʻzini tanishi»): bunday band «Bugun»da chiqadi, «Oʻsish» roʻyxatiga kirmaydi.

### Mashgʻulotlar: `uz/mashgulotlar.json`

```json
{
 "holat": "qoralama",
 "yozuvlar": {
  "q_mehr": {
   "manba_maydon": "kutubxona/mashgulotlar.json: q_mehr",
   "matn": "Ayiqcha «yiqilsa», birga silab, achinib qoʻying.",
   "rasm": "ayiqcha"
  }
 }
}
```

- `rasm` ixtiyoriy: `belgilar.json` dagi `narsalar` roʻyxatidan, qadam rasmi yoʻq joyda chiqadi. Fayli: `dizayn/belgilar/narsa-<nom>.svg`. «Bugun»ning katta rasmi `bosh-rasmlar.json` dan.
- Daqiqa bazadan avtomatik olinadi, bu yerda yozilmaydi.

### Afsonalar: `uz/afsonalar.json`

```json
{
 "holat": "qoralama",
 "yozuvlar": {
  "f_tantrum": {
   "manba_maydon": "kutubxona/afsonalar.json: f_tantrum",
   "matn": "Jahl qilishi yomon tarbiya emas. 1–3 yoshda bu odatiy.",
   "rasm": "bulut-jahl"
  }
 }
}
```

### Natijalar: `uz/natijalar.json`

Bazadagi har xil `svetofor.<rang>.harakat` matni uchun bitta yozuv. `manba_matn` bazadagi matn bilan harfma-harf bir xil boʻladi.

```json
{
 "holat": "qoralama",
 "yozuvlar": [
  {
   "rang": "qizil",
   "manba_maydon": "svetofor.qizil.harakat",
   "manba_matn": "Kutmasdan shifokorga",
   "matn": "Kutmasdan shifokorga boring."
  }
 ]
}
```

### Tashvishlar: `uz/savollar.json`

```json
{
 "holat": "qoralama",
 "yozuvlar": {
  "p_tantrum": {
   "manba_maydon": "kutubxona/muammolar.json: p_tantrum",
   "tartib": 3,
   "yorliq": "Jahl qiladi",
   "belgi": "jahl",
   "sinonimlar": ["tantrum", "injiqlik", "baqiradi", "yerga yotib oladi", "истерика"],
   "holat_rangi": "yashil",
   "holat_matni": "Bu yoshda odatiy",
   "javob": "Jahl 2–15 daqiqa davom etadi, 3 yoshdan keyin kamayadi.",
   "nima_qilay": [
    {
     "matn": "Yaxshi xulqini darhol maqtang.",
     "manba_maydon": "kutubxona/mashgulotlar.json: q_maqta"
    }
   ]
  }
 }
}
```

- `tartib`: kichik son oldin chiqadi (shu yoshda koʻp soʻraladigan 6 tasi).
- `belgi`: `belgilar.json` dagi `savol` roʻyxatidan. Fayli: `dizayn/belgilar/savol-<nom>.svg`. 2026-12-30 dan ilovada koʻrinmaydi: oʻrnida `dizayn/yuzlar/<id>.svg`.
- `yorliq`: kartadagi nom, 3 soʻzgacha. Bitta soʻz 12 harfdan uzun boʻlmasin: 360px ekranda kartaga sigʻmaydi.
- `holat_rangi`: `yashil`, `sariq` yoki `qizil`. Bazada bu maydon yoʻq, shuning uchun ehtiyotkor qoida bilan tanlanadi:
  - `yashil`: faqat bazadagi `izoh` buni odatiy, meʼyoriy yoki zararsiz desa;
  - `qizil`: `qachon_shifokorga` shartsiz «kutmasdan» yoki «darhol» desa;
  - `sariq`: qolgan hammasi (shubha boʻlsa ham sariq). Sariq holat matni yoki javobi shifokorga (yoki psixolog, logopedga) yoʻnaltiradi.
- `yosh_boyicha` (ixtiyoriy): bazada bir yosh uchun odatiy, keyingisi uchun shifokorga deyilgan boʻlsa. Masalan `p_soz12`: 12 oyda yashil, `{"dan": 15, "holat_rangi": "sariq", "holat_matni": "…", "javob": "…"}`. Bola `dan` oyga yetganda rang, holat va javob (berilsa) almashadi. `dan` tashvishning yosh oraligʻi ichida boʻladi; matnlar ham bazadan.
- `kun_boyicha` (ixtiyoriy): xuddi shunday, lekin kunda (`dan_kun`), chunki dastlabki haftalarda oy yetmaydi. Masalan `p_vazn`: 21 kundan sariq «Shifokorga koʻrsating». Faqat kartaning yosh oraligʻida ishlaydi.
- `tez_yordam` va `darhol` bu yerda yozilmaydi: bazadan toʻliq chiqadi. Avval `tez_yordam` («103 yoki 112 ga qoʻngʻiroq qiling»), keyin `darhol` («Kutmasdan shifokorga»). `tez_yordam` bor har tashvish `shoshilinch.json` roʻyxatida turadi.
- `nima_qilay`: 3 tagacha band, har biri bazadagi maydondan (`manba_maydon` bilan). Bazada `birinchi_yordam` boʻlsa, oʻzbekcha band uning qadami bilan soʻzma-soʻz bir xil. Bazada maslahat boʻlmasa, boʻsh roʻyxat.
- «Shifokorga qachon?» matni bu yerda yozilmaydi: bazadagi `qachon_shifokorga` toʻliq chiqadi.

### Metodlar: `uz/metodlar.json`

```json
{
 "holat": "qoralama",
 "yozuvlar": {
  "mt_ibuka": {
   "manba_maydon": "kutubxona/metodlar.json: mt_ibuka",
   "tartib": 5,
   "yorliq": "Ibuka",
   "sinonimlar": ["masaru ibuka", "3 yoshdan keyin kech", "ибука"],
   "javob": "Kech emas: miya rivojlanishi kattalikda ham davom etadi. Rivojlanishidan xavotir boʻlsa, shifokor bilan gaplashing."
  }
 }
}
```

- Hukm bu yerda yozilmaydi: bazadagi `hukm` dan olinadi. Bazada hukmi bor har metodning matni boʻlishi shart, hukmsizi qoʻshilmaydi.
- `manba_maydon`: bitta maydondan olingan boʻlsa, `.maydon` bilan; bir nechta maydondan boʻlsa, faqat id.
- `yorliq`: tashvishdagidek, 3 soʻzgacha, soʻz 12 harfdan uzun emas. `sinonimlar` da boshqa yozilishlari ham boʻlsin («zaytsev», «зайцев»): metod faqat soʻz boshidan qidiriladi.
- `javob`: 15 soʻzgacha, bazadagi `goya`, `qadamlar`, `dalil_izoh` yoki `ehtiyot` dan. Metodni maqtash yoki yomonlash emas: nima maʼlum va nima qilish kerak.

## Rus tili

`kontent/ru/` da oʻzbekchadagi barcha fayllar bor, ular oʻzbekcha qisqa matndan tarjima qilinadi (CDC ning inglizcha yoki ruscha rasmiy matnidan emas). Qoʻshimcha `ru/baza/`: bazadagi uzun matnlar faqat oʻzbekchada, shuning uchun «Batafsil» uchun tarjima alohida turadi.

| Fayl | Nima |
|---|---|
| `ru/baza/kartalar.json` | `{ "<karta>": { "oraliq_izoh", "nega_muhim", "qizil_belgilar": [...] } }`; `qizil_belgilar` soni bazadagi qizil shart boʻlaklari bilan teng |
| `ru/baza/mashgulotlar.json` | `nomi, maqsad, materiallar, qadamlar, xavfsizlik, osonroq, qiyinroq` |
| `ru/baza/afsonalar.json` | `afsona, haqiqat` |
| `ru/baza/muammolar.json` | `nomi, izoh, birinchi_yordam, tez_yordam, darhol, qachon_shifokorga` (bazada bori) |
| `ru/baza/metodlar.json` | `nomi, goya, qadamlar, dalil_izoh, ehtiyot`, faqat hukmi bor metodlar |
| `ru/baza/manbalar.json` | `{ "S01": "…" }`: manba nomi (inglizcha sarlavha oʻzgarmaydi) |
| `ru/baza/olchamlar.json` | `{ "oraliq": { "matn": "…" } }`: oʻlchamlar izohlari |

- `natijalar.json` da `manba_matn` oʻzbekcha asl matn boʻlib qoladi (ilova natijani shu bilan topadi), faqat `matn` ruscha.
- `savollar.json` da `sinonimlar` ruscha qidiruv soʻzlari. Qidiruv ruscha soʻz oxirini kesib solishtiradi («температуры» → «температур»).
- Yigʻishda raqamlar oraligʻidagi tiredan keyin koʻrinmas U+2060 qoʻyiladi: «1–2» satr oxirida boʻlinmaydi. Manba fayllarga yozilmaydi.
- Tekshiruv ruschada ham shu chegaralar, raqamlar va yoʻnaltirish («врач», «педиатр», «психолог», «логопед», «скорая») bilan ishlaydi. Til toʻliq boʻlmasa (bitta fayl yetishmasa), ilovada yoqilmaydi.

### Interfeys: oʻrin belgilari va koʻplik

`{n}`, `{ism}` kabi oʻrin belgilari har tilda bir xil boʻladi (tekshiruv solishtiradi). Ruschada son bilan oʻzgaradigan soʻz uchun `{n:год|года|лет}`: bitta, bir nechta (2–4), koʻp (5+) shakli; kasr son («1,5») ikkinchi shaklni oladi. Masalan `"yosh.yosh": "{n} {n:год|года|лет}"`.

## Yaratish tartibi

1. `node skriptlar/manba.mjs <papka>`: bazadan har birlik uchun manba matnlarini yigʻadi.
2. Qisqa variant yoziladi, `manba_maydon` bilan.
3. `node skriptlar/tekshir.mjs`: avtomatik tekshiruv.
4. Egasi va mutaxassis koʻradi, shundan keyin holat oʻzgaradi.
