# Ilova

Polaponim Telegram Mini App: frontend (Vite + React + TypeScript) va bot (Telegram Serverless, `tgcloud/`). Oʻz serverimiz yoʻq.

Hozirgi holat: uchala ekran («Bugun», «Savol», «Oʻsish»), kirish, profil, «Batafsil», tungi rejim va bot kodi tayyor. Oʻzbekcha va ruscha kontent toʻliq, `qoralama` holatida (ruschani rusiyzabon mutaxassis hali koʻrmagan). Botni Telegramga joylash egasining qadamlarini kutyapti (pastda).

Ilova maʼlumotni nusxalamaydi, repozitoriydan toʻgʻridan-toʻgʻri oʻqiydi:

| Nima | Qayerdan |
|---|---|
| Matnlar | `../kontent/<til>/*.json`, yigʻishda `../bilim-bazasi/` bilan birlashtiriladi |
| Rasmlar (SVG) | `../dizayn/rasmlar/`, `../dizayn/yuzlar/`, `../dizayn/oyinlar/`, `../dizayn/belgilar/` |
| Ranglar, soya, shrift nomi | `../dizayn/tokens.css` (tungi rejim ham shu yerda) |
| Inter Tight shrifti | `@fontsource/inter-tight` (ilova ichida, Google Fonts siz) |
| Logo | `../dizayn/logo/polaponim-*.svg` (`src/qismlar/Logo.tsx`) |

## Ishga tushirish

```bash
cd ilova
npm install
npm run dev
```

Telefonda koʻrish: kompyuter va telefon bitta Wi-Fi da boʻlsa, `npm run dev` chiqargan «Network» manzilini telefonda oching. Telegramdan tashqarida ham ishlaydi: maʼlumot brauzerda saqlanadi, mavzu qurilma sozlamasidan olinadi.

| Buyruq | Nima qiladi |
|---|---|
| `npm run dev` | Ishlab chiqish serveri |
| `npm run build` | Kontent tekshiruvi, TypeScript tekshiruvi va `dist/` ga yigʻish |
| `npm run preview` | Yigʻilgan `dist/` ni koʻrsatish |
| `npm run tekshir` | Faqat TypeScript tekshiruvi |
| `node ../skriptlar/tekshir.mjs` | Faqat kontent tekshiruvi (qamrov, soʻz soni, raqamlar, manba maydonlari) |
| `npm run sinov:server` | Bot sinovlari (soxta SDK bilan, internetsiz), ilova qoidalari (yosh, kunlik karta, «Oʻsish» natijasi) va «Savol» qidiruvi |
| `npm run deploy` | Yigʻish va Telegramga joylash (`tgcloud push`) |
| `npm run migrate` | Baza jadvalini yangilash (`tgcloud migrate`) |

## Kontent qanday yetib keladi

`kontent-plagini.ts` yigʻish paytida `../skriptlar/yigish.mjs` orqali paketlar yasaydi:

- `virtual:polapon/kontent`: tillar, yosh nuqtalari, interfeys matnlari;
- `virtual:polapon/yosh/<til>/<oy>`: bitta yosh nuqtasining hamma matni (har biri alohida fayl, 20–36 KB, kerak boʻlganda yuklanadi);
- `virtual:polapon/savol/<til>`: 55 tashvish va «Shoshilinch» guruhi (`kontent/shoshilinch.json`).

Kontentda xato boʻlsa (manba maydoni yoʻq, raqam bazadagidan farq qiladi, soʻz chegarasi oshgan), yigʻish toʻxtaydi.

## Tuzilma

| Fayl | Nima |
|---|---|
| `src/Ilova.tsx` | Qobiq: profil, til, mavzu, boʻlim almashishi, oynalar |
| `src/telegram.ts` | Telegram Mini Apps SDK oʻrami; Telegramdan tashqarida xavfsiz zaxira |
| `src/saqlash.ts` | Profil va «Oʻsish» javoblari: Telegram CloudStorage, qurilmada nusxa |
| `src/yosh.ts`, `src/tanlash.ts` | Yosh hisobi; kunlik karta tanlovi |
| `src/osish-qoida.ts` | «Oʻsish» natijasi qoidasi (yashil, sariq, qizil) |
| `src/qidiruv.ts` | «Savol» qidiruvi |
| `src/rasmlar.ts`, `src/qismlar/KattaRasm.tsx` | Rasm kaliti qaysi faylga tushishi; katta rasm |
| `src/qismlar/Kirish.tsx`, `BolaShakli.tsx` | Birinchi ochilish: salom, bola tugʻilgan sanasi |
| `src/qismlar/Bugun.tsx` | Bosh ekran: uch varaq, bugungi oʻyin, yosh hisobi, bosqich, toʻrt yoʻnalish |
| `src/qismlar/Oyin.tsx`, `OyinRejimi.tsx` | Kunlik oʻyin va qadamma-qadam rejim |
| `src/qismlar/Savol.tsx` | Tashvishlar, qidiruv, svetofor javobi |
| `src/qismlar/Metod.tsx` | «Savol»dagi mashhur metod javobi: hukm, bitta jumla, «Batafsil» |
| `src/qismlar/Osish.tsx` | Oʻsish ustunlari, bittadan «Ha / Hali yoʻq» savollari, natija |
| `src/qismlar/Profil.tsx`, `XatoXabari.tsx` | Sozlamalar, ogohlantirish, xato haqida xabar |
| `src/qismlar/Varaqa.tsx`, `Tasdiq.tsx`, `oyna.ts` | Toʻliq ekranli oyna, tasdiq soʻrovi, «Orqaga» navbati |
| `src/qismlar/Batafsil.tsx` | «Batafsil» sahifalari: manba, dalil darajasi, «Qoralama» belgisi |
| `src/uslub.css` | Joylashuv (ranglar faqat tokenlardan) |

## Bot (`tgcloud/`)

Telegram Serverless da ishlaydi. Faqat `tgcloud/` ichidagi `.js` fayllar serverga boradi; qoidalari `AGENTS.md` va `docs/tgcloud-sdk.md` da (platforma hujjati, oʻzgartirilmaydi). Oddiy JavaScript, npm paketlarsiz, `sdk` dan import.

| Fayl | Nima |
|---|---|
| `tgcloud/schema.js` | `obunachilar` jadvali: faqat tg_id, til, eslatma, qoʻshilgan vaqt |
| `tgcloud/handlers/message.js` | `/start`, `/stop`, `/til`; admin uchun `/admin`, `/stat`, `/url` |
| `tgcloud/handlers/callback_query.js` | Tugmalar: eslatma «Ha / Kerak emas», til |
| `tgcloud/handlers/my_chat_member.js` | Botni bloklagan odam roʻyxatdan chiqadi |
| `tgcloud/endpoints/holat.js`, `eslatma.js` | Profil: eslatma holati, yoqish va oʻchirish |
| `tgcloud/endpoints/til.js` | Ilovada tanlangan til botga oʻtadi (eslatma, menyu tugmasi) |
| `tgcloud/endpoints/xato.js` | «Xato haqida xabar» admin chatiga (kim yozgani yuborilmaydi, soatiga 5 ta) |
| `tgcloud/endpoints/ochirish.js` | «Maʼlumotlarimni oʻchirish»: bazadagi qator |
| `tgcloud/tasks/eslatma.js` | Kunlik eslatma: 25 tadan, davomini oʻzi navbatga qoʻyadi |
| `tgcloud/lib/` | Bot matnlari (uz, ru), baza va sozlama yordamchilari |
| `tgcloud.jsonc` | Mini App papkasi (`dist`) va jadval: har kuni 04:00 UTC (09:00 Toshkent) |
| `sinov/` | Mahalliy sinovlar; `sdk` oʻrniga xotiradagi soxta modul |

Bot matnlari `tgcloud/lib/matnlar.js` da, chunki server `kontent/` papkasini oʻqiy olmaydi. Unda tibbiy gap yoʻq. `YOQILGAN_TILLAR`: `uz` va `ru`; yangi foydalanuvchining tili Telegram tilidan olinadi, `/til` bilan yoki ilova profilida almashtiriladi.

### Sayt (GitHub Pages)

Manzil: https://nshakhobiddin.github.io/Bolalar/. `.github/workflows/sayt.yml` asosiy shoxga har push da yigʻib joylaydi. Bir marta kerak: GitHub → Settings → Pages → Build and deployment → Source: **GitHub Actions**, keyin Actions → «Sayt (GitHub Pages)» → Run workflow.

Saytda ilova Telegramsiz ishlaydi: maʼlumot brauzerda saqlanadi, eslatma tugmasi va «Xato haqida xabar» oʻchiq. Telegram ichida Mini App `tgcloud` manzilidan ochilsin (pastda), aks holda bu ikkisi ishlamaydi.

### Joylash (egasi, bir marta)

1. @BotFather: bot yaratish (bajarildi: @polaponim_bot), keyin **bot → Serverless** ni yoqish va **CLI Access → Access token** ni olish (`app<raqam>:<maxfiy>`). Token hech kimga va chatga yuborilmaydi.
2. Kompyuterda:
   ```bash
   cd ilova
   npm install
   npx tgcloud login
   npm run deploy
   npx tgcloud migrate
   ```
   `login` tokenni soʻraydi va `.tgcloud/` ga saqlaydi (git ga tushmaydi). `deploy` oxirida ilova manzilini chiqaradi: `https://app<id>.tgcloud.ai/`.
3. Telegramda botga darhol `/admin` yuboring: birinchi yuborgan admin boʻladi, xato xabarlari shu chatga keladi.
4. Botga `/url https://app<id>.tgcloud.ai/` yuboring: eslatma tugmasi va menyu tugmasi ilovani ochadi. BotFather da shu manzilni **Main Mini App** qilib ham qoʻying.
5. Tekshirish: `/start`, «Ha», profilda eslatma tugmasi, «Xato haqida xabar», `/stat`. Eslatmani darhol sinash: `npx tgcloud run tasks/eslatma '{ majburiy: true }'`.
6. Kompyutersiz yoʻl (2-qadam oʻrniga): GitHub → Settings → Secrets and variables → Actions → New repository secret, nomi `TGCLOUD_TOKEN`, qiymati CLI tokeni. Keyin Actions → «Tekshirish va joylash» → Run workflow; ilova manzili ish natijasi sahifasida (Summary) chiqadi. Shundan keyin asosiy tarmoqqa har push avtomatik joylanadi: `.github/workflows/joylash.yml`. Bot tokeni GitHub ga ham qoʻyilmaydi.

Birinchi joylash: 2026-12-10, GitHub Actions orqali. Ilova manzili: https://app9185021642.tgcloud.ai/ (baza jadvali `obunachilar` va `kunlik-eslatma` jadvali yaratildi).

## Hali yoʻq

- Joylashdan keyingi egasi qadamlari (yuqorida, 3–5): `/admin`, `/url`, Main Mini App, Telegram ichida sinov.
- Avtomatik testlar (yosh hisobi, karta tanlovi, natija qoidasi, qidiruv).
