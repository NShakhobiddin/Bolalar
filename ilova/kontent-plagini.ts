// Kontentni ilovaga ulaydi. Fayllar nusxalanmaydi: ../kontent va ../bilim-bazasi
// yigʻish paytida oʻqiladi va har yosh nuqtasi alohida boʻlak (chunk) boʻladi,
// shunda telefon faqat kerakli yoshni yuklaydi.
//
// virtual:polapon/kontent        — tayyor tillar, interfeys matnlari, yosh nuqtalari, yuklagichlar
// virtual:polapon/yosh/<til>/<oy> — bitta yosh nuqtasi paketi
// virtual:polapon/savol/<til>     — «Savol» ekrani paketi
// virtual:polapon/oyin/<til>      — «Oʻyin» ekrani paketi
// virtual:polapon/olcham/<til>    — vazn, boʻy va bosh aylanasi oraliqlari

import path from 'node:path'
import type { Plugin } from 'vite'
import { bazaniOqi, ILDIZ, json, KONTENT } from '../skriptlar/baza.mjs'
import { keshniTozala, olchamPaketi, oyinPaketi, savollarPaketi, tayyorTillar, yoshPaketi } from '../skriptlar/yigish.mjs'
import { kontentniTekshir } from '../skriptlar/tekshir.mjs'

const OLD = 'virtual:polapon/'
const ICHKI = '\0polapon/'

export function kontentPlagini(): Plugin {
  let ishlabChiqish = false

  function tekshir(xatoBer: (matn: string) => never, ogohBer: (matn: string) => void) {
    const { xatolar, ogohlar } = kontentniTekshir()
    for (const o of ogohlar) ogohBer(`Kontent: ${o}`)
    if (xatolar.length === 0) return
    const matn = `Kontent tekshiruvi oʻtmadi (${xatolar.length} ta xato):\n  ${xatolar.slice(0, 30).join('\n  ')}`
    if (ishlabChiqish) ogohBer(matn)
    else xatoBer(matn)
  }

  return {
    name: 'polapon-kontent',
    configResolved(config) {
      ishlabChiqish = config.command === 'serve'
    },
    buildStart() {
      keshniTozala()
      tekshir(
        (m) => this.error(m),
        (m) => this.warn(m),
      )
    },
    resolveId(id) {
      if (id.startsWith(OLD)) return ICHKI + id.slice(OLD.length)
      return null
    },
    load(id) {
      if (!id.startsWith(ICHKI)) return null
      const [tur, til, oy] = id.slice(ICHKI.length).split('/')
      this.addWatchFile(path.join(KONTENT, 'uz', 'interfeys.json'))

      if (tur === 'kontent') {
        const tillar = tayyorTillar()
        const { yoshlar } = bazaniOqi()
        const interfeys = Object.fromEntries(tillar.map((t) => [t, json(path.join(KONTENT, t, 'interfeys.json'))]))
        const yoshNuqtalari = json(path.join(KONTENT, 'yoshlar.json'))
        const yosh = tillar.flatMap((t) => yoshlar.map((o: number) => `  '${t}/${o}': () => import('${OLD}yosh/${t}/${o}'),`))
        const savol = tillar.map((t) => `  '${t}': () => import('${OLD}savol/${t}'),`)
        const oyin = tillar.map((t) => `  '${t}': () => import('${OLD}oyin/${t}'),`)
        const olcham = tillar.map((t) => `  '${t}': () => import('${OLD}olcham/${t}'),`)
        return [
          `export const TILLAR = ${JSON.stringify(tillar)}`,
          `export const YOSHLAR = ${JSON.stringify(yoshNuqtalari)}`,
          `export const interfeys = ${JSON.stringify(interfeys)}`,
          `export const yoshYuklagichlari = {\n${yosh.join('\n')}\n}`,
          `export const savolYuklagichlari = {\n${savol.join('\n')}\n}`,
          `export const oyinYuklagichlari = {\n${oyin.join('\n')}\n}`,
          `export const olchamYuklagichlari = {\n${olcham.join('\n')}\n}`,
        ].join('\n')
      }
      if (tur === 'yosh') return `export default ${JSON.stringify(yoshPaketi(til, Number(oy)))}`
      if (tur === 'savol') return `export default ${JSON.stringify(savollarPaketi(til))}`
      if (tur === 'oyin') return `export default ${JSON.stringify(oyinPaketi(til))}`
      if (tur === 'olcham') return `export default ${JSON.stringify(olchamPaketi(til))}`
      return null
    },
    // Kontent yoki baza oʻzgarsa: kesh tozalanadi va sahifa qayta yuklanadi.
    handleHotUpdate({ file, server }) {
      const nisbiy = path.relative(ILDIZ, file)
      if (!nisbiy.startsWith('kontent') && !nisbiy.startsWith('bilim-bazasi')) return
      keshniTozala()
      for (const modul of server.moduleGraph.idToModuleMap.values()) {
        if (modul.id?.startsWith(ICHKI)) server.moduleGraph.invalidateModule(modul)
      }
      server.ws.send({ type: 'full-reload' })
      return []
    },
  }
}
