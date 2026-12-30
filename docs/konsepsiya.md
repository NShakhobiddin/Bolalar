# Konsepsiya

## Kim uchun

Asosiy auditoriya: 20–35 yoshli onalar. Bola yoshi: 0–6 (6 yoshga toʻlguncha), asosiy urgʻu 0–3 yosh (egasi, 2026-12-24). Oʻqishga vaqti kam, telefon bir qoʻlda, koʻpincha kechasi. Ilova sodda, chiroyli va koʻzni charchatmaydigan boʻlishi kerak.

## Ona ilovani nima uchun ochadi

| Savol | Ekran |
|---|---|
| Bugun nima qilay? | Bugun |
| Bola bilan nima oʻynaymiz? | Oʻyin |
| Bu normalmi? | Savol |
| Biz qayerdamiz? | Oʻsish |

Shuning uchun menyuda shu toʻrt band bor («Oʻyin» 2026-12-11 da qoʻshildi, `docs/qarorlar.md`, 24).

## 1. Bugun

Rasm: `dizayn/ekranlar/1-bugun.png`, `1-bugun-past.png`. Dizayn: «Birlashgan» (egasi, 2026-12-30, `docs/qarorlar.md`, 54).

- Kuniga bitta karta, uch varaq. Tepadagi tugmalar bilan yoki barmoq bilan surib almashtiriladi.
- Birinchi koʻrinish: tepada salom va bolaning yoshi, uch varaq tugmasi, katta kartada bitta jumla, «Batafsil» (oʻyinda «Oʻynaymiz» ham) va rasm. Rasm ustida ikki kichik karta: bugungi oʻyin; hayotining nechanchi kuni va keyingi oyigacha qolgan kun.
- Varaqlar:
  1. «Nima boʻlyapti»: shu yoshdagi bitta koʻnikma. Manba: `normal_holat`.
  2. «Sinab koʻring»: bitta mashgʻulotning bitta qadami va davomiyligi. Manba: `mashgulotlar`.
  3. «Bilib qoʻying»: bitta afsonaning rad etilishi yoki ogohlantirish. Manba: `afsonalar`.
- Pastga aylantirilsa: yosh bosqichi kartasi («Tayanchsiz oʻtirish»), «Bu yoshda nimalar rivojlanadi?»: toʻrt yoʻnalish (fikrlash, harakat, nutq, his-tuygʻular). Bular qisqa yorliq, uzun matn «Batafsil» ortida.
- Yoʻnalish bosilsa, shu yoshdagi koʻnikmalar roʻyxati ochiladi. Bu menyu bandi emas va baho emas.
- «Hayotining N-kuni» taqvim hisobi, seriya emas: kirgan-kirmaganga bogʻliq emas.

## Oʻyin

Rasm: `dizayn/ekranlar/4-oyin.png`, `4-oyin-rejim.png`, `4-oyin-qadam.png`. Dizayn: «Birlashgan» (`docs/qarorlar.md`, 58).

- Kuniga bitta oʻyin: nomi, nimaga foydasi va qadamlar kichik rasmli kartalarda. Ostida bitta karta: vaqt, kerakli narsalar, tanlangan qadamning harakatli rasmi va jumlasi.
- «Oʻynaymiz» (asosiy tugma): qadamma-qadam rejim. Avval xavfsizlik va kerakli narsalar, keyin har qadam alohida katta harf bilan, oxirida «osonroq / qiyinroq» (bazada boʻlsa).
- «Batafsil»: maqsad, materiallar, qadamlar, xavfsizlik, manbalar. «Boshqasi»: shu kunning keyingi oʻyini (masalan, kerakli narsa uyda boʻlmasa).
- Oʻyinlar bazadagi mashgʻulotlardan (`kontent/oyinlar.json`), bolaning aniq oyiga qarab. Sohalar navbatma-navbat almashadi; roʻyxat tugagach takrorlanadi.
- Hech narsa hisoblanmaydi: ball, seriya, «bajardim» yoʻq.

## 2. Savol

Rasm: `dizayn/ekranlar/2-savol.png`, `2-savol-tungi.png`, `2-savol-hammasi.png`, `2-javob.png`, `2-javob-shoshilinch.png`.

- Sarlavha «Nima bezovta qilyapti?», qidiruv maydoni, shu yoshda koʻp soʻraladigan 6 ta tashvish (yuz, 1–2 soʻz va svetofor holati). «Hammasi» va qidiruv ham shu koʻrinishda.
- «Hammasi» boshida «Shoshilinch» guruhi (egasi, 2026-12-30): boʻgʻilish, tutqanoq, zaharlanish, bosh urilishi, kuyish, yoʻtal, ich ketishi, toshma. Ularning javobida eng avval «103 yoki 112 ga qoʻngʻiroq qiling» turadi.
- Tashvish bosilganda javob oynasi: yuz, svetofor holati («Bu yoshda odatiy»), bitta jumla, «Nima qilay?» va «Shifokorga qachon?».
- Manba: `kartalar/kutubxona/muammolar.json` (`nomi`, `izoh`, `birinchi_yordam`, `tez_yordam`, `darhol`, `qachon_shifokorga`, `yosh`).
- Tashvish yorliqlari onaning tilida yoziladi: bazada «Nutq kechikishi», ekranda «Gapirmaydi».
- Mashhur metodlar (2026-12-22): ona «Doman» yoki «Zaysev» deb qidirsa, hukm va bitta jumla chiqadi. Roʻyxati «Hammasi» oxirida. Manba: `kartalar/kutubxona/metodlar.json` (`hukm`, `goya`, `qadamlar`, `dalil_izoh`, `ehtiyot`).

## 3. Oʻsish

Rasm: `dizayn/ekranlar/3-osish.png`.

- Yoʻl: yoshlar oʻsib boradigan ustunlar, hozirgi yosh ustunida polapon turadi. Boshqa ustun bosilsa, oʻsha yosh koʻrinadi.
- Yoʻl ostida «Oʻlchamlar» kartasi (2026-12-22): shu yoshdagi vazn, boʻy va bosh aylanasi oraligʻi. Qiz va oʻgʻil jadvali alohida.
- Savollar bittadan chiqadi: bitta savol, «Ha» va «Hali yoʻq». «Hamma savollar» roʻyxatida javobni koʻrish va oʻzgartirish mumkin.
- Natija bazadagi `svetofor` qoidasi bilan beriladi (yashil, sariq, qizil: `shart` va `harakat`).
- Muhim: natija uchun shu yoshning barcha koʻnikmalari soʻralishi kerak. Qisman javobdan «hammasi joyida» degan xulosa chiqarilmaydi.

## Ekrandan tashqari gʻoyalar

- Bot har kuni kartani Telegramga yuboradi, bosilganda ilova ochiladi.
- «Dadasiga yuborish»: kartani oilaga ulashish.
- Har bosqichda shu yoshga mos Polapon kitobi tavsiyasi (bazada `tavsiya_kitob` maydoni bor, hozir boʻsh).
- Kuzatuv varaqasini chop etish (bazada `chop_etiladigan`).
