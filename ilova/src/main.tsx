import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource/nunito/latin-600.css'
import '@fontsource/nunito/latin-700.css'
import '@fontsource/nunito/latin-800.css'
import '@fontsource/nunito/latin-900.css'
import './uslub.css'
import { bugungiKarta, yoshNomi } from './kontent'
import { Ilova } from './Ilova'

const ildiz = createRoot(document.getElementById('ildiz')!)

try {
  const karta = bugungiKarta()
  ildiz.render(
    <StrictMode>
      <Ilova karta={karta} yosh={yoshNomi(karta.yosh_oy)} />
    </StrictMode>,
  )
} catch (xato) {
  // Kontent notoʻgʻri boʻlsa, boʻsh ekran emas, aniq xabar chiqadi.
  console.error(xato)
  ildiz.render(
    <main className="xato">
      <h1>Kartani ochib boʻlmadi</h1>
      <p>{xato instanceof Error ? xato.message : String(xato)}</p>
    </main>,
  )
}
