# «Savol» boʻlimi: pediatrga jadval uchun topilmalar (2026-12-22, yangilangan 2026-12-24)

Holat: **jadval tayyor** (2026-12-24): `docs/tekshiruv/savol-javoblari.xlsx`, `python3 skriptlar/savol_jadval.py` yasaydi. Mutaxassis javobi kutilmoqda. **2026-12-29 da rasmiy manba aniq tasdiqlagan topilmalar tuzatildi** (`docs/tekshiruv/audit-2026-12-29.md`): `p_isitma3`, `p_isitma`, `p_ona`, `p_sariq`, `p_kozqiy`, `p_tish`, `p_bogilish`, `p_chokish`, `p_yol`, `p_autizm`, `p_vazn`, `p_hushyor`, `p_refleks`, `p_eshitish`. Quyidagi jadval oldingi holatni koʻrsatadi, tarix uchun. Quyidagilar kartalarni AAP sahifalari va ilova kodi bilan solishtirib topildi; AAP raqamlari 2026-12-24 da qayta tekshirildi, hammasi toʻgʻri chiqdi.

## Xavfsizlikka oid (avval shular)

| Karta | Topilma | Manba |
|---|---|---|
| `p_isitma3`, `p_isitma` | 38°C chegarasi AAP da toʻgʻri ichakda oʻlchangan harorat uchun berilgan; qoʻltiqda chegara pastroq boʻlishi mumkin. Kartada oʻlchash usuli yozilmagan | S28 |
| `p_isitma` | Faqat harorat bor. AAP: juda sust, boʻyni qotgan, nafasi qiyin, toshma, takroriy qusish yoki ich ketishi, tutqanoq boʻlsa, darhol shifokorga; 2 yoshgacha 24 soatdan, 2 yoshdan keyin 3 kundan uzoq isitma ham. «Nima qilay?» boʻsh | [AAP, 2022](https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/When-to-Call-the-Pediatrician.aspx) |
| `p_ona` | Oʻziga yoki chaqalogʻiga zarar yetkazish fikri haqida yozilmagan. AAP: darhol favqulodda xizmatga | [AAP, 2022](https://www.healthychildren.org/English/ages-stages/prenatal/delivery-beyond/Pages/Understanding-Motherhood-and-Mood-Baby-Blues-and-Beyond.aspx) |
| `p_sariq` | Birinchi 24 soatdagi sariqlik (darhol bilirubin tekshiruvi) va 2 haftadan (sunʼiy ovqat) yoki 4 haftadan (ona suti) uzoq davom etishi yozilmagan | S29 |
| `p_kozqiy` | Kartada 2 oy, boshqa AAP sahifasida 4 oydan keyin. Karta doim yashil: 1 yoshli bola onasi qidirsa ham «meʼyor» chiqadi | S31, [AAP, 2024](https://www.healthychildren.org/English/health-issues/conditions/eyes/Pages/Warning-Signs-of-Vison-Problems-in-Children.aspx) |
| `p_tish` | Tish uchun chegara ikki AAP sahifasida har xil: 38°C (S28) va 38,3°C; isitma kartasida 6 oydan keyin 39,4°C | S28, [AAP, 2024](https://www.healthychildren.org/English/ages-stages/baby/teething-tooth-care/Pages/Teething-4-to-7-Months.aspx) |
| `p_bogilish`, `p_chokish`, `p_yol` | «Darhol tez yordam» oldini olish haqida oʻqiyotgan onaga ham chiqadi; birinchi yordam yozilmagan. Tepada «Kutmasdan shifokorga», pastda «Xavfli, darhol tez yordam» birga chiqadi | kod: `Savol.tsx` |
| `p_autizm` | Karta 9 oydan sariq chiqadi, barmoq bilan koʻrsatish esa 15–18 oylik koʻnikma | S01 |
| `p_vazn` | Yashil «Dastlabki kunlarda odatiy» 2 oygacha chiqadi, 6 haftalik bolada ham: ilovada yosh oldingi yosh nuqtasiga yaxlitlanadi (0, 2, 4 oy) | kod: `yosh.ts` |
| `p_tungi`, `p_hushyor`, `p_xurrak` | Tortishish, uygʻotish qiyinligi, uyquda nafas toʻxtashi sariq «kuzating» ostida turibdi | baza |

## Umumiy

- Yoshga mos karta topilmasa, qidiruv boshqa yoshdagisini beradi: «ozib ketdi» va «koʻzi qiyshiq» har yoshda yashil karta.
- Tuzatildi (2026-12-24, egasi): «isitma» deb qidirilsa, chaqaloqqa avval qizil «3 oygacha isitma» chiqadi. Natijada yoshga mos kartalar oldinda (`qidiruv.ts`, sinovi `ilova/sinov/qidiruv.test.mjs`).
- Qidiruvda topilmaydigan mavzular: ich ketishi, qusish, toshma, allergiya, yiqilish va bosh jarohati, kuyish, zaharlanish, tutqanoq, yoʻtal, emlash, emizish.
- Tez yordam raqami har xil: boʻgʻilishda «103», boshqalarda «103 yoki 112».
- `p_refleks` «Reflekslar jadvali»ga havola qiladi, ilovada bunday jadval yoʻq.
- Eshitish kartalari 2–12 oyda va 4 yoshdan chiqadi, 1 yoshdan 4 yoshgacha oraliq boʻsh. Koʻrish: 4 oydan 3 yoshgacha boʻsh.
- 3 yoshdan 5 yoshgacha ikkita jahl kartasi birga chiqadi, biri yashil, biri sariq. Ekran kartalari ham ikkita.
