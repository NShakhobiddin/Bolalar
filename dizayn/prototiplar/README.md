# Yangi dizayn prototiplari (2026-12-22)

Holat: **taklif**. Egasi bittasini tanlaydi, ilova kodi hali oʻzgarmagan. Tahlil: `docs/tadqiqot/dizayn-tahlili.md`.

Bosib koʻriladigan sahifa (egasining claude.ai hisobida, yopiq): https://claude.ai/artifact/TiCwwwszT8uKrrcHj4QBWT

| Yoʻnalish | Asosiy fikr | Rasm |
|---|---|---|
| 1. Kun | Kunning beshta payti: Tong, Tush, Sayr, Oqshom, Uyqu | `rasmlar/1-kun.jpg` |
| 2. Javob | Savoldan boshlanadi, javobning oʻzi doira, uchburchak yoki kvadrat | `rasmlar/2-javob.jpg` |
| 3. Kitob | Onaning rasmli kitobi: bitta sahifa, bitta jumla | `rasmlar/3-kitob.jpg` |
| 4. Soʻzana | Bola yoshi soʻzana guli: har oy bitta gulbarg | `rasmlar/4-sozana.jpg` |
| 5. Tovush | Qoʻli band ona uchun: matn oʻqib beriladi | `rasmlar/5-tovush.jpg` |

Egasi yuborgan namunalar (Pinterest va ChatGPT maketi) uslubida, 2026-12-23: https://claude.ai/artifact/8UrfUdiK2BBwKvJ2hEVXQQ

| Variant | Asosiy fikr | Rasm |
|---|---|---|
| Nastarin | Och kulrang fon, nastarin rang, bosh ekranda ona-bola rasmi va ikki karta | `rasmlar/6-nastarin.jpg` |
| Iliq | Krem fon, sariq, bola kartasi, polapon, toʻrt yoʻnalish | `rasmlar/7-iliq.jpg` |
| **Birlashgan** (egasi soʻradi) | Nastarin koʻrinishi, Iliq imkoniyatlari | `rasmlar/8-birlashgan.jpg` |

**Tanlangan: 1. Hikoya (egasi, 2026-12-24).** Ilovaga koʻchirilgan, qoidalari `docs/dizayn.md` da.

Birlashgan dizayn asosida 5 ta bosh ekran, 2026-12-23 (egasi soʻradi): https://claude.ai/artifact/XLduNyq5ZUGxLWf96rVLxq

Rang, shrift, menyu, matn va imkoniyatlar bir xil, bosh ekranning tuzilishi har xil. Har birida bosh ekran, ikkinchi varaq va bitta oʻziga xos ekran bor.

| Prototip | Asosiy fikr | Oʻziga xos ekran | Rasm |
|---|---|---|---|
| 1. Hikoya | Butun ekranli rasm, pastda bitta jumla, varaqlar hikoya kabi almashadi | Oʻyin | `rasmlar/9-hikoya.jpg` |
| 2. Kartalar | Uch varaq ustma-ust uchta rangli karta, bosilgani ochiladi | Oʻyin qadamlari ham karta | `rasmlar/10-kartalar.jpg` |
| 3. Mozaika | Hammasi bitta ekranda, aylantirmasdan | Oʻsish | `rasmlar/11-mozaika.jpg` |
| 4. Yoʻl | Kun yoʻl kabi: uchta bekat, polapon tanlangan bekatga yuradi | Oʻsish: yosh yoʻli | `rasmlar/12-yol.jpg` |
| 5. Polapon | Polapon oʻrtada va gapiradi, atrofida toʻrt yoʻnalish va oy halqasi | Savol: suhbat koʻrinishida | `rasmlar/13-polapon.jpg` |

«Yoʻl»da bekatlar bajarilgan deb belgilanmaydi: ball, seriya va «bajardim» yoʻq degan qoida saqlangan.

Hammasida bitta bola (Ali, 15 oylik, oʻylab topilgan) va bazadagi bir xil matnlar: farq faqat dizayn va tuzilishda.

## Qayta yasash

`manba/` dagi skriptlar yasaydi, natija `manba/chiqish/` ga tushadi (gitga kirmaydi):

```bash
cd dizayn/prototiplar/manba && for f in kun_san p1_kun p2_javob p3_kitob p4_sozana p5_tovush sahifa; do python3 $f.py; done
```

- Nastarin va Iliq: `python3 p6_uslub.py`, natija `manba/chiqish2/` ga tushadi. Rasmlar: `quchoq.py` (ona va bola), `jojo.py` (polapon). Tekshirish: `CHIQ=chiqish2 node koz.mjs …`.
- Birlashgan asosidagi 5 prototip: `python3 p7_besh.py`, natija `manba/chiqish3/` ga tushadi. Yangi rasmlar: `bolajon.py` (polaponning uch holati, polaponli bola, yoʻl manzarasi). Avval `cp support-mahalliy.js chiqish3/support.js`.
- `rasm.py`: `dizayn/oyinlar/` dagi har qanday rasmni qora kontursiz yangi uslubga oʻtkazadi. 533 rasmni qayta chizish shart emas.
- `yasa.py`: umumiy quruvchi va bazadan olingan matnlar. `sahifa.py`: joylashuv.
- `koz.mjs`: rasmga olish va tekshiruv (44px, kontrast, chetdan chiqish). Avval `cp support-mahalliy.js chiqish/support.js`. Bu fayl faqat mahalliy koʻrish uchun, sahifaga yuklanmaydi.
