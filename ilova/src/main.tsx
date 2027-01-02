import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
// Toʻliq vazn fayllari: har subset unicode-range bilan, brauzer faqat sahifadagi harflar
// uchun kerakli qismini yuklaydi (lotin, ruschada kirill). Alohida latin-*.css va
// cyrillic-*.css ni birga ulab boʻlmaydi: ularda unicode-range yoʻq, biri ikkinchisini yopadi.
import '@fontsource/inter-tight/400.css'
import '@fontsource/inter-tight/500.css'
import '@fontsource/inter-tight/600.css'
import './uslub.css'
import { Ilova } from './Ilova'
import { shriftniOlcha } from './shrift'

shriftniOlcha()

createRoot(document.getElementById('ildiz')!).render(
  <StrictMode>
    <Ilova />
  </StrictMode>,
)
