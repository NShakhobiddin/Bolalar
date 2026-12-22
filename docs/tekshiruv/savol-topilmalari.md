# «Savol» boʻlimi: pediatrga jadval uchun topilmalar (2026-12-22)

Holat: **toʻxtatib turilgan**. Egasi «Savol»dagi 48 javob uchun pediatr jadvalini tasdiqladi, keyin dizaynni tubdan qayta koʻrishni birinchi oʻringa qoʻydi. Hech bir karta hali oʻzgartirilmagan. Quyidagilar kartalarni AAP sahifalari va ilova kodi bilan solishtirib topildi.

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
| `p_tungi`, `p_hushyor`, `p_xurrak` | Tortishish, uygʻotish qiyinligi, uyquda nafas toʻxtashi sariq «kuzating» ostida turibdi | baza |

## Umumiy

- Qidiruv bola yoshiga qaramaydi: «vazni kamaydi» va «koʻzi qiyshiq» har yoshda yashil karta beradi.
- Qidiruvda topilmaydigan mavzular: ich ketishi, qusish, toshma, allergiya, yiqilish va bosh jarohati, kuyish, zaharlanish, tutqanoq, yoʻtal, emlash, emizish.
- Tez yordam raqami har xil: boʻgʻilishda «103», boshqalarda «103 yoki 112».
- `p_refleks` «Reflekslar jadvali»ga havola qiladi, ilovada bunday jadval yoʻq.
- Eshitish kartalari 2–9 oy va 4–8 yosh uchun; 1–3 yosh oraligʻi boʻsh.
- 3–4 yoshda ikkita jahl kartasi birga chiqadi, biri yashil, biri sariq.
