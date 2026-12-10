# Ilova

Polaponim Telegram Mini App ning frontendi: Vite + React + TypeScript. Oʻz serverimiz yoʻq; bot va eslatma Telegram Serverless da ishlaydi (`tgcloud/`, hali yozilmagan).

Hozirgi holat: uchala ekran («Bugun», «Savol», «Oʻsish»), kirish, profil, «Batafsil», tungi rejim tayyor. Oʻzbekcha kontent toʻliq, `qoralama` holatida. Bot, joylash va rus tili navbatda (`../docs/texnik-topshiriq.md`, 10-boʻlim).

Ilova maʼlumotni nusxalamaydi, repozitoriydan toʻgʻridan-toʻgʻri oʻqiydi:

| Nima | Qayerdan |
|---|---|
| Matnlar | `../kontent/<til>/*.json`, yigʻishda `../bilim-bazasi/` bilan birlashtiriladi |
| Belgilar (SVG) | `../dizayn/belgilar/` |
| Ranglar, kontur, shrift nomi | `../dizayn/tokens.css` (tungi rejim ham shu yerda) |
| Nunito shrifti | `@fontsource/nunito` (ilova ichida, Google Fonts siz) |
| ʻ va ʼ belgilari | `../dizayn/shrift/tutuq.css` («Polapon Tutuq») |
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

## Kontent qanday yetib keladi

`kontent-plagini.ts` yigʻish paytida `../skriptlar/yigish.mjs` orqali paketlar yasaydi:

- `virtual:polapon/kontent`: tillar, yosh nuqtalari, interfeys matnlari;
- `virtual:polapon/yosh/<til>/<oy>`: bitta yosh nuqtasining hamma matni (har biri alohida fayl, 20–36 KB, kerak boʻlganda yuklanadi);
- `virtual:polapon/savol/<til>`: 48 tashvish.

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
| `src/rasmlar.ts` | Rasm qaysi belgilardan yigʻilishi |
| `src/qismlar/Kirish.tsx`, `BolaShakli.tsx` | Birinchi ochilish: salom, bola tugʻilgan sanasi |
| `src/qismlar/Bugun.tsx` | Kunlik karta: uch varaq, surish, sariq tugma |
| `src/qismlar/Savol.tsx` | Tashvishlar, qidiruv, svetofor javobi |
| `src/qismlar/Osish.tsx` | Oʻsish yoʻli, «Ha / Hali yoʻq» savollari, natija |
| `src/qismlar/Profil.tsx`, `XatoXabari.tsx` | Sozlamalar, ogohlantirish, xato haqida xabar |
| `src/qismlar/Varaqa.tsx`, `Tasdiq.tsx`, `oyna.ts` | Toʻliq ekranli oyna, tasdiq soʻrovi, «Orqaga» navbati |
| `src/qismlar/Batafsil.tsx` | «Batafsil» sahifalari: manba, dalil darajasi, «Qoralama» belgisi |
| `src/uslub.css` | Joylashuv (ranglar faqat tokenlardan) |

## Hali yoʻq

- Bot va kunlik eslatma (`tgcloud/`): profil ichidagi eslatma tugmasi va «Xato haqida xabar» serversiz oʻchiq turadi.
- Rus tili: til tanlovi ikkinchi til qoʻshilganda oʻzi paydo boʻladi.
- Avtomatik testlar (yosh hisobi, karta tanlovi, natija qoidasi, qidiruv).
