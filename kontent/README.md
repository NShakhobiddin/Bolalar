# Qisqa kontent

Ekranlar bazadagi uzun matnni emas, undan olingan qisqa matnni koʻrsatadi. Bu papkada format va uchta namuna bor. Qolgani yaratilishi kerak.

## Qoidalar

- Asosiy jumla 15 soʻzgacha.
- Yangi fakt qoʻshilmaydi. Raqamlar va yosh chegaralari bazadagidek qoladi.
- Har yozuvda `manba_maydon`: qaysi karta va qaysi maydondan olingan.
- `holat`: `qoralama` yoki `tekshirilgan`. Mutaxassis koʻrmaguncha `qoralama`.
- Yozuv: ʻ (U+02BB), ʼ (U+02BC), « ».

## Fayllar

| Fayl | Ekran | Nechta kerak |
|---|---|---|
| `yoshlar.json` | Hammasi | Tayyor: 16 yosh nuqtasi (oy va qisqa nom) |
| `namuna_bugun_24oy_qalb.json` | Bugun | 80 ta (har karta uchun 3 varaq) |
| `namuna_savol_jahl.json` | Savol | 48 ta (har muammo uchun) |
| `namuna_osish_24oy.json` | Oʻsish | 16 ta (har yosh uchun, barcha koʻnikmalar bilan) |

Bu jadval birinchi namunalar uchun. Toʻliq hajm (taxminan 1 200 ta oʻzbekcha qisqa matn va ularning ruschasi) va kunlik karta tanlash qoidasi: `docs/texnik-topshiriq.md`, 5.3 va 6.2.

## Yaratish tartibi (taklif)

1. Skript bazadan har yozuv uchun manba matnlarini yigʻadi.
2. Qisqa variant yoziladi, `manba_maydon` bilan.
3. Avtomatik tekshiruv: soʻz soni, raqamlar manbadagi bilan bir xilmi, yozuv belgilari.
4. Egasi va mutaxassis koʻradi, shundan keyin `tekshirilgan`.
