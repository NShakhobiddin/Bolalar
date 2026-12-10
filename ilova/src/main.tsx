import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
// Toʻliq vazn fayllari: har subset unicode-range bilan, brauzer faqat sahifadagi harflar
// uchun kerakli qismini yuklaydi (lotin, ruschada kirill). Alohida latin-*.css va
// cyrillic-*.css ni birga ulab boʻlmaydi: ularda unicode-range yoʻq, biri ikkinchisini yopadi.
import '@fontsource/nunito/600.css'
import '@fontsource/nunito/700.css'
import '@fontsource/nunito/800.css'
import '@fontsource/nunito/900.css'
import './uslub.css'
import { Ilova } from './Ilova'

createRoot(document.getElementById('ildiz')!).render(
  <StrictMode>
    <Ilova />
  </StrictMode>,
)
