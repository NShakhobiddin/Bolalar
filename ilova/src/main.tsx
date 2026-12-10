import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource/nunito/latin-600.css'
import '@fontsource/nunito/latin-700.css'
import '@fontsource/nunito/latin-800.css'
import '@fontsource/nunito/latin-900.css'
import './uslub.css'
import { Ilova } from './Ilova'

createRoot(document.getElementById('ildiz')!).render(
  <StrictMode>
    <Ilova />
  </StrictMode>,
)
