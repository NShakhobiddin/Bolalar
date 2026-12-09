# Polapon Olami

Onalar uchun bola rivojlanishi boʻyicha Telegram Mini App (0–8 yosh). Dalilga asoslangan bilim bazasi tayyor, dizayn yoʻnalishi tanlangan, kod hali yozilmagan. Bu papka claude.ai dagi ishdan koʻchirilgan.

Egasi: Shakhobiddin. U bilan oʻzbekcha, qisqa va aniq gaplash. Tez iteratsiya qiladi: variant koʻrsat, bir soʻzli tasdiq kut.

## Mahsulot qarori (oʻzgartirishdan oldin soʻra)

Bitta ekran, bitta fikr. Menyuda faqat uch band:

1. **Bugun**: kuniga bitta karta, uch varaq (nima boʻlyapti, bugun sinab koʻring, xavotir olmang). Har varaqda katta rasm va bitta jumla.
2. **Savol**: ona tashvishini tanlaydi, javob bitta jumla va svetofor rangi bilan chiqadi.
3. **Oʻsish**: polapon bola bilan birga oʻsadi; bosqichda «Ha / Hali yoʻq» savollari.

Qoidalar:
- Ekranda 15 soʻzgacha asosiy matn. Qolgani «Batafsil» ortida.
- Besh soha (tana, aql, qalb, jamiyat, muhit) navigatsiyada koʻrsatilmaydi, faqat ichki tartib va rang.
- 3D yoʻq, oʻyin mexanikasi (ball, seriya, «bajardim») yoʻq, uzun maʼlumot sahifalari yoʻq. Uchalasi sinab koʻrilgan va rad etilgan: `docs/qarorlar.md`.

Toʻliq tavsif: `docs/konsepsiya.md`. Koʻrinishi: `dizayn/ekranlar/`.

## Kontent xavfsizligi (eng muhim)

- Tibbiy va rivojlanishga oid har bir jumla `bilim-bazasi/` dagi kartadan olinadi. Oʻzingdan fakt, raqam, yosh chegarasi qoʻshma.
- Qisqartirganda maʼno va raqamlar oʻzgarmasin. Har qisqa matn qaysi karta maydonidan olinganini saqla (`manba_maydon`).
- Baza `qoralama` holatida: pediatr, bolalar psixologi, logoped hali tekshirmagan. Ilovada buni yashirma.
- Svetofor: holat doim shakl va soʻz bilan beriladi (doira, uchburchak, kvadrat), faqat rang bilan emas. Tashxis qoʻyilmaydi; sariq va qizilda «shifokorga» yoʻnaltiriladi.

## Til va brend

- Oʻzbek lotin yozuvi. oʻ va gʻ uchun ʻ (U+02BB), tutuq belgisi uchun ʼ (U+02BC). Toʻgʻri qoʻshtirnoq: « ».
- Interfeysda emoji yoʻq. Belgilar SVG.
- Polapon logosi fayli qayta chizilmaydi va shrift bilan terilmaydi. Rasmiy fayl kelguncha joyi boʻsh qoladi.
- `dizayn/belgilar/polapon-vaqtinchalik.svg` rasmiy maskot emas, vaqtinchalik oʻrinbosar.

## Dizayn

- Tokenlar: `dizayn/tokens.json`, `dizayn/tokens.css`. Qoidalar: `docs/dizayn.md`.
- Sut fon, pastel kartalar, 2px Tun kontur, ekranda bitta sariq (Quyosh) tugma, shrift Nunito.
- Bosish maydoni kamida 44px, matn kontrasti kamida 4,5:1.
- `dizayn/namuna-html/` faqat koʻrinish namunasi (qattiq 390x844 oʻlcham, inline uslub). Undan nusxa koʻchirma, komponentlarni qaytadan yoz.

## Papkalar

- `bilim-bazasi/`: 80 karta (16 yosh x 5 soha), kutubxonalar, sxema, dalillar sharhi. Oʻqish uchun; oʻzgartirish kerak boʻlsa avval soʻra.
- `kontent/`: ilova uchun qisqa matnlar formati va uchta namuna. Qolganini yaratish kerak: `kontent/README.md`.
- `dizayn/`: tokenlar, SVG belgilar, ekran rasmlari, namuna HTML, rad etilgan variantlar rasmlari.
- `docs/`: konsepsiya, dizayn qoidalari, qarorlar tarixi, ochiq savollar.

## Texnik yoʻnalish (taklif, hali tasdiqlanmagan)

- Statik frontend (masalan Vite + React + TypeScript), maʼlumot JSON fayllardan, 1-versiyada backend yoʻq.
- Telegram Mini Apps SDK va saqlash usulini joriy rasmiy hujjatdan tekshir, xotiradan yozma.
- Kunlik kartani yuboradigan bot keyingi bosqich (egasi aiogram 3 ni biladi).
- Yengil boʻlsin: ogʻir kutubxonalar va 3D kerak emas.

Stekni tanlashdan oldin egasiga 2–3 variantni qisqa solishtirib koʻrsat.

## Ish tartibi

- Boshlashdan oldin `docs/ochiq-savollar.md` ni oʻqi.
- Har ekranni 390px kenglikda tekshir va rasmini `dizayn/ekranlar/` bilan solishtir.
- Kontent oʻzgarsa, har jumlaning manba maydonini qayta tekshir.
