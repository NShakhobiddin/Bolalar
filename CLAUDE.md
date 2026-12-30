# Polaponim

Onalar uchun bola rivojlanishi boʻyicha Telegram Mini App (0–6 yosh: 6 yoshga toʻlguncha, asosiy urgʻu 0–3 yosh; egasi, 2026-12-24). Dalilga asoslangan bilim bazasi tayyor, dizayn yoʻnalishi tanlangan. Kod `ilova/` papkasida, 1-bosqich: «Bugun» ekrani. Texnik topshiriq: `docs/texnik-topshiriq.md`. Bu papka claude.ai dagi ishdan koʻchirilgan.

Egasi: Shakhobiddin. U bilan oʻzbekcha, qisqa va aniq gaplash. Tez iteratsiya qiladi: variant koʻrsat, bir soʻzli tasdiq kut.

## Mahsulot qarori (oʻzgartirishdan oldin soʻra)

Bitta ekran, bitta fikr. Menyuda toʻrt band (4-band «Oʻyin» egasi qarori bilan 2026-12-11 da qoʻshildi):

1. **Bugun**: kuniga bitta karta, uch varaq (nima boʻlyapti, sinab koʻring, xavotir olmang). Har varaqda rasm va bitta jumla, rasm ustida ikki kichik karta: bugungi oʻyin va yosh hisobi. Pastda bosqich va toʻrt yoʻnalish.
2. **Oʻyin**: kuniga bitta oʻyin (bazadagi mashgʻulotlardan, `kontent/oyinlar.json`), «Oʻynaymiz» bilan qadamma-qadam rejim. Ball, seriya, «bajardim» yoʻq.
3. **Savol**: ona tashvishini yuziga qarab tanlaydi (egasi, 2026-12-30), javob bitta jumla va svetofor rangi bilan chiqadi.
4. **Oʻsish**: polapon bola bilan birga oʻsadi; bosqichda «Ha / Hali yoʻq» savollari.

Qoidalar:
- Asosiy jumla 15 soʻzgacha. «Bugun» pastidagi kartalar qisqa yorliq (egasi, 2026-12-24). Qolgani «Batafsil» ortida.
- Besh soha (tana, aql, qalb, jamiyat, muhit) menyuda koʻrsatilmaydi, faqat ichki tartib va rang. Bosh ekran pastida toʻrt yoʻnalish bor: fikrlash, harakat, nutq, his-tuygʻular (`kontent/yonalishlar.json`).
- 3D yoʻq, oʻyin mexanikasi (ball, seriya, «bajardim») yoʻq, uzun maʼlumot sahifalari yoʻq. Uchalasi sinab koʻrilgan va rad etilgan: `docs/qarorlar.md`. «Oʻyin» boʻlimi bola bilan birga oʻynaladigan oʻyinlar haqida, onaga oʻyin mexanikasi emas.
- Kunlik oʻyinlar tadqiqoti: `docs/tadqiqot/reports/`. Undagi yangi oʻyinlar bazaga egasi tasdiqlagandan keyin qoʻshiladi.

Toʻliq tavsif: `docs/konsepsiya.md`. Koʻrinishi: `dizayn/ekranlar/`.

## Kontent xavfsizligi (eng muhim)

- Tibbiy va rivojlanishga oid har bir jumla `bilim-bazasi/` dagi kartadan olinadi. Oʻzingdan fakt, raqam, yosh chegarasi qoʻshma.
- Qisqartirganda maʼno va raqamlar oʻzgarmasin. Har qisqa matn qaysi karta maydonidan olinganini saqla (`manba_maydon`).
- Baza `qoralama` holatida: pediatr, bolalar psixologi, logoped hali tekshirmagan. Ilovada buni yashirma.
- CDC koʻnikmalari (2 oy – 5 yosh) ekranga tarjima sifatida chiqmaydi: mazmuni oʻz soʻzimiz bilan beriladi, maʼno va yosh chegarasi saqlanadi, CDC manba sifatida koʻrsatiladi, CDC va HHS logotiplari ishlatilmaydi.
- Svetofor: holat doim shakl va soʻz bilan beriladi (doira, uchburchak, kvadrat), faqat rang bilan emas. Tashxis qoʻyilmaydi; sariq va qizilda «shifokorga» yoʻnaltiriladi.

## Til va brend

- Tillar: oʻzbek (lotin) va rus. Rus matnini Claude tarjima qiladi, rusiyzabon mutaxassis tekshiradi.
- Oʻzbek lotin yozuvi. oʻ va gʻ uchun ʻ (U+02BB), tutuq belgisi uchun ʼ (U+02BC). Toʻgʻri qoʻshtirnoq: « ».
- Interfeysda emoji yoʻq. Belgilar SVG.
- Nom: **Polaponim** (egasi tanlagan, 2026-12-10; avvalgi ish nomi «Polapon Olami»). Bot: @polaponim_bot (https://t.me/polaponim_bot, egasi yaratdi 2026-12-10). Tovar belgisi hali tekshirilmagan.
- Logo: `dizayn/logo/polaponim-*.svg` (belgi «Yuz» va yozuv; `python3 skriptlar/logo.py` yasaydi). Logoni qoʻlda qayta chizma va shrift bilan terma: tayyor fayllarni ishlat.
- Polapon rasmlari (`dizayn/rasmlar/polapon*.svg`) rasmiy maskot emas, vaqtinchalik oʻrinbosar. Bosh rasmlar va «Savol» yuzlari (`dizayn/yuzlar/`) generatordan: `python3 -m skriptlar.bosh_rasm`.
- Oʻyin qadamlarining harakatli rasmlari (`dizayn/oyinlar/`) generatordan: `python3 -m skriptlar.oyin_rasm` (keyin `node skriptlar/qirqim.mjs`). Qoʻlda tahrirlama. Ona, bola, ota, buvi va opa koʻrinishi profilda tanlanadi (egasi, 2026-12-28; hammasi boshidan ochiq). Qoidalar: `docs/dizayn.md`, «Oʻyin qadamlari».

## Dizayn

- Tokenlar: `dizayn/tokens.json`, `dizayn/tokens.css`. Qoidalar: `docs/dizayn.md`.
- «Hikoya» (egasi, 2026-12-24): och kulrang fon, bitta nastarin rang, oq yumaloq kartalar, kontur yoʻq, ekranda bitta qora asosiy tugma, shrift Inter Tight, bosh qahramon ona va bola. «Bugun» tuzilishi «Birlashgan» (egasi, 2026-12-30): varaq tugmalari, katta karta, qora tugmasiz. «Oʻyin» ham shu tuzilishda: qadam kartalari va bitta katta karta (`docs/qarorlar.md`, 58).
- Bosish maydoni kamida 44px, matn kontrasti kamida 4,5:1.
- `dizayn/namuna-html/` faqat koʻrinish namunasi (qattiq 390x844 oʻlcham, inline uslub). Undan nusxa koʻchirma, komponentlarni qaytadan yoz.

## Papkalar

- `bilim-bazasi/`: 80 karta (16 yosh x 5 soha, 0–8 yosh), kutubxonalar, sxema, dalillar sharhi. Ilova 0–6 yoshni qamraydi, 72–96 oylik 15 karta oʻchirilmaydi: keyin ochilishi mumkin. Oʻqish uchun; oʻzgartirish kerak boʻlsa avval soʻra.
- `kontent/`: ilova uchun qisqa matnlar formati va uchta namuna. Qolganini yaratish kerak: `kontent/README.md`.
- `dizayn/`: tokenlar, SVG rasmlar (`rasmlar/`, `yuzlar/`, `oyinlar/`, `belgilar/`), ekran rasmlari, prototiplar, avvalgi va rad etilgan variantlar (`avvalgi/`), eski namuna HTML.
- `docs/`: konsepsiya, dizayn qoidalari, qarorlar tarixi, ochiq savollar.

## Texnik yoʻnalish

- Stek tasdiqlangan (2026-12-09): Vite + React + TypeScript, `ilova/` papkasida. Kontent JSON fayllardan.
- Oʻz serverimiz yoʻq. Platforma: Telegram Serverless (tasdiqlangan 2026-12-10). Bot kodi va endpointlar Telegramda, kod GitHub da. Sayt GitHub Pages da: https://nshakhobiddin.github.io/Bolalar/ (egasi, 2026-12-10); Telegram ichidagi Mini App tgcloud manzilidan ochiladi, chunki endpointlar faqat shu hostda: https://app9185021642.tgcloud.ai/ (birinchi joylash 2026-12-10, GitHub Actions orqali). Server kodi `ilova/tgcloud/` da, oddiy JavaScript; qoidalari: `ilova/AGENTS.md` va `ilova/docs/tgcloud-sdk.md`.
- Bola maʼlumoti Telegram CloudStorage da turadi, bizning bazaga bormaydi. Bazada faqat eslatma uchun: tg_id, til, eslatma holati.
- CLI tokeni (`TGCLOUD_TOKEN`, `.tgcloud/`) hech qachon repozitoriyga yoki chatga yozilmaydi.
- Ilova `kontent/`, `dizayn/rasmlar/`, `dizayn/yuzlar/`, `dizayn/oyinlar/`, `dizayn/belgilar/` va `dizayn/tokens.css` ni nusxalamasdan toʻgʻridan-toʻgʻri oʻqiydi. Rang yoki matnni kodga qattiq yozma.
- Telegram Mini Apps SDK va saqlash usulini joriy rasmiy hujjatdan tekshir, xotiradan yozma.
- Kunlik eslatma boti 1-versiyaga kiradi (Telegram Serverless: handler, vazifa va cron jadvali).
- Tungi rejim 1-versiyada bor, Telegram mavzusiga ergashadi (tokenlar: `dizayn/tokens.css`).
- Yengil boʻlsin: ogʻir kutubxonalar va 3D kerak emas.


## Ish tartibi

- Boshlashdan oldin `docs/texnik-topshiriq.md` va `docs/ochiq-savollar.md` ni oʻqi.
- Har ekranni 390px kenglikda tekshir va rasmini `dizayn/ekranlar/` bilan solishtir.
- Kontent oʻzgarsa, har jumlaning manba maydonini qayta tekshir.
