// Server kodini (tgcloud/) Node da sinash uchun: `sdk` va `sdk/db` ni soxta modulga yoʻnaltiradi.
// Bu platformaning oʻzi emas: faqat bizning mantiqni tekshiradi. Haqiqiy sinov: `npx tgcloud run`.
import { register } from 'node:module'

register('./sdk-ilgak.mjs', import.meta.url)
