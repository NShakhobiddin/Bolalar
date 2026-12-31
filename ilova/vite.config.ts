import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { fileURLToPath } from 'node:url'
import { kontentPlagini } from './kontent-plagini'

// Kontent (../kontent), baza (../bilim-bazasi) va belgilar (../dizayn) repozitoriy
// ildizida turadi, ilova ularni nusxalamasdan toʻgʻridan-toʻgʻri oʻqiydi.
const repoIldizi = fileURLToPath(new URL('..', import.meta.url))

export default defineConfig({
  plugins: [react(), kontentPlagini()],
  // Nisbiy yoʻllar: Telegram Serverless host ildizidan ham, istalgan papkadan ham ochiladi.
  base: './',
  server: { fs: { allow: [repoIldizi] } },
  build: {
    // Eski Android WebView va iOS 14 ham ochsin (docs/dizayn.md, «Eski telefonlar»).
    target: ['chrome80', 'safari14'],
    // SVG belgilar JS ichiga tiqilmaydi: alohida fayl boʻlib, keraklisi yuklanadi.
    assetsInlineLimit: 0,
  },
})
