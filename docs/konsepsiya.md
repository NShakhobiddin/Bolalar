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

Rasm: `dizayn/ekranlar/1-bugun-1.png`, `-2.png`, `-3.png`. Namuna: `dizayn/namuna-html/bugun.html`.

- Kuniga bitta karta, uch varaq. Instagram «stories» kabi varaqlanadi.
- Varaq tuzilishi: tepada uch boʻlakli chiziq va bola chipi, katta rasm, sariq yorliq, bitta jumla (30px), kulrang izoh, «Batafsil» va sariq «keyingi» tugmasi.
- Varaqlar:
  1. «Nima boʻlyapti»: shu yoshdagi bitta koʻnikma. Manba: `normal_holat`.
  2. «Bugun sinab koʻring»: bitta mashgʻulotning bitta qadami va davomiyligi. Manba: `mashgulotlar`.
  3. «Xavotir olmang»: bitta afsonaning rad etilishi. Manba: `afsonalar`.
- Karta foni sohaning och rangi. Kun sohasi kunlar boʻyicha almashadi.
- «Batafsil»: shu kartaning bazadagi toʻliq matni (hali chizilmagan).

## Oʻyin

Rasm: `dizayn/ekranlar/4-oyin.png`, `4-oyin-rejim.png`.

- Kuniga bitta oʻyin: katta rasm, «Bugungi oʻyin» yorligʻi, oʻyin nomi, bitta jumla, daqiqa. Fon oʻyin sohasining och rangi.
- «Oʻynaymiz» (sariq): qadamma-qadam rejim. Avval kerakli narsalar va xavfsizlik, keyin har qadam alohida katta harf bilan, oxirida «osonroq / qiyinroq» (bazada boʻlsa).
- «Batafsil»: maqsad, materiallar, qadamlar, xavfsizlik, manbalar. «Boshqasi»: shu kunning keyingi oʻyini (masalan, kerakli narsa uyda boʻlmasa).
- Oʻyinlar bazadagi mashgʻulotlardan (`kontent/oyinlar.json`), bolaning aniq oyiga qarab. Sohalar navbatma-navbat almashadi; roʻyxat tugagach takrorlanadi.
- Hech narsa hisoblanmaydi: ball, seriya, «bajardim» yoʻq.

## 2. Savol

Rasm: `dizayn/ekranlar/2-savol.png`. Namuna: `dizayn/namuna-html/savol.html`.

- Sarlavha «Nima bezovta qilyapti?», qidiruv maydoni, shu yoshda koʻp soʻraladigan 6 ta tashvish (belgi va 1–2 soʻz).
- Tashvish bosilganda javob kartasi: svetofor yorligʻi («Bu yoshda odatiy»), bitta jumla, ikki tugma: «Nima qilay?» va «Shifokorga qachon?».
- Manba: `kartalar/kutubxona/muammolar.json` (`nomi`, `izoh`, `qachon_shifokorga`, `yosh`).
- Tashvish yorliqlari onaning tilida yoziladi: bazada «Nutq kechikishi», ekranda «Gapirmaydi».
- Mashhur metodlar (2026-12-22): ona «Doman» yoki «Zaysev» deb qidirsa, hukm va bitta jumla chiqadi. Roʻyxati «Hammasi» oxirida. Manba: `kartalar/kutubxona/metodlar.json` (`hukm`, `goya`, `qadamlar`, `dalil_izoh`, `ehtiyot`).

## 3. Oʻsish

Rasm: `dizayn/ekranlar/3-osish.png`. Namuna: `dizayn/namuna-html/osish.html`.

- Yoʻl: tuxumdan katta polapongacha. Hozirgi bosqich katta va sariq doirada, oʻtgan va kelgusi bosqichlar xira.
- Yoʻl ostida «Oʻlchamlar» kartasi (2026-12-22): shu yoshdagi vazn, boʻy va bosh aylanasi oraligʻi. Qiz va oʻgʻil jadvali alohida.
- Undan keyin «2 yoshda odatda» kartasi: koʻnikma va ikki tugma, «Ha» va «Hali yoʻq».
- Natija bazadagi `svetofor` qoidasi bilan beriladi (yashil, sariq, qizil: `shart` va `harakat`).
- Muhim: natija uchun shu yoshning barcha koʻnikmalari soʻralishi kerak. Rasmda uchtasi koʻrsatilgan, bu faqat koʻrinish. Qisman javobdan «hammasi joyida» degan xulosa chiqarilmaydi.

## Ekrandan tashqari gʻoyalar

- Bot har kuni kartani Telegramga yuboradi, bosilganda ilova ochiladi.
- «Dadasiga yuborish»: kartani oilaga ulashish.
- Har bosqichda shu yoshga mos Polapon kitobi tavsiyasi (bazada `tavsiya_kitob` maydoni bor, hozir boʻsh).
- Kuzatuv varaqasini chop etish (bazada `chop_etiladigan`).

## Hali chizilmagan

Kirish va yosh tanlash, «Batafsil» sahifasi, javob kartasining «Nima qilay?» va «Shifokorga qachon?» holatlari, Oʻsish natijasi, tungi rejim, boʻsh va xato holatlar.
