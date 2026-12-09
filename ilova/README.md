# Ilova

Polapon Olami Telegram Mini App ning frontendi. Vite + React + TypeScript, backend yoʻq.

Hozir 1-bosqich: faqat «Bugun» ekrani, 2 yosh uchun namuna karta bilan.

Ilova maʼlumotni nusxalamaydi, repozitoriydan toʻgʻridan-toʻgʻri oʻqiydi:

| Nima | Qayerdan |
|---|---|
| Matnlar | `../kontent/*.json` |
| Belgilar (SVG) | `../dizayn/belgilar/` |
| Ranglar, kontur, shrift nomi | `../dizayn/tokens.css` |
| Nunito shrifti | `@fontsource/nunito` (ilova ichida, Google Fonts siz) |

## Ishga tushirish

```bash
cd ilova
npm install
npm run dev
```

Telefonda koʻrish: kompyuter va telefon bitta Wi-Fi da boʻlsa, `npm run dev` chiqargan «Network» manzilini telefonda oching.

| Buyruq | Nima qiladi |
|---|---|
| `npm run dev` | Ishlab chiqish serveri |
| `npm run build` | TypeScript tekshiruvi va `dist/` ga yigʻish |
| `npm run preview` | Yigʻilgan `dist/` ni koʻrsatish |
| `npm run tekshir` | Faqat TypeScript tekshiruvi |

## Tuzilma

| Fayl | Nima |
|---|---|
| `src/kontent.ts` | Kontentni yuklaydi va tekshiradi: varaqlar soni va tartibi, boʻsh maydonlar. Ishlab chiqishda 15 soʻzdan uzun jumla va oddiy apostrof uchun ogohlantiradi. |
| `src/rasmlar.ts` | Har varaq rasmi qaysi belgilardan yigʻilishi |
| `src/qismlar/Bugun.tsx` | «Bugun» ekrani: uch varaq, surish, sariq tugma |
| `src/qismlar/PastkiMenyu.tsx` | Uch bandli menyu |
| `src/uslub.css` | Joylashuv (ranglar tokenlardan) |

## Hali yoʻq

Yosh tanlash va saqlash, Telegram SDK, «Batafsil» sahifasi, «Savol» va «Oʻsish» ekranlari, tungi rejim. Bular bosilganda «hali tayyor emas» degan qisqa xabar chiqadi.
