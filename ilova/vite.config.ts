import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { fileURLToPath } from 'node:url'

// Kontent (../kontent) va belgilar (../dizayn) repozitoriy ildizida turadi,
// ilova ularni nusxalamasdan toʻgʻridan-toʻgʻri oʻqiydi.
const repoIldizi = fileURLToPath(new URL('..', import.meta.url))

export default defineConfig({
  plugins: [react()],
  // Nisbiy yoʻllar: ilova istalgan papkadan yoki statik hostingdan ochiladi.
  base: './',
  server: { fs: { allow: [repoIldizi] } },
})
