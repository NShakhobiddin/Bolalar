// Bilim bazasini oʻqiydi (faqat oʻqish: bilim-bazasi/ oʻzgartirilmaydi).

import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import path from 'node:path'

export const ILDIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
export const BAZA = path.join(ILDIZ, 'bilim-bazasi', 'kartalar')
// Tekshiruvdan oldingi qoralama papkani sinash uchun: POLAPON_KONTENT=<papka>.
export const KONTENT = process.env.POLAPON_KONTENT ?? path.join(ILDIZ, 'kontent')

export const SOHALAR = ['tana', 'aql', 'qalb', 'jamiyat', 'muhit']
export const RANGLAR = ['yashil', 'sariq', 'qizil']

export function json(fayl) {
  return JSON.parse(readFileSync(fayl, 'utf8'))
}

let kesh = null

/** Baza: kartalar (80), kutubxonalar va yosh nuqtalari. */
export function bazaniOqi() {
  if (kesh) return kesh
  const kartalar = json(path.join(BAZA, 'kartalar_hammasi.json'))
  const kutubxona = (nom) => json(path.join(BAZA, 'kutubxona', `${nom}.json`))
  const royxat = (nom) => new Map(kutubxona(nom).map((x) => [x.id, x]))
  const yoshlar = [...new Set(kartalar.map((k) => k.bosqich.oy))].sort((a, b) => a - b)
  kesh = {
    kartalar,
    karta: new Map(kartalar.map((k) => [k.id, k])),
    yoshlar,
    mashgulotlar: royxat('mashgulotlar'),
    afsonalar: royxat('afsonalar'),
    muammolar: royxat('muammolar'),
    metodlar: royxat('metodlar'),
    manbalar: royxat('manbalar'),
    olchamlar: kutubxona('olchamlar'),
  }
  return kesh
}

export function kartaId(oy, soha) {
  return `${oy}oy_${soha}`
}

/** «Oʻsish» natijasi matnlari uchun: bazadagi har xil (rang, harakat) juftlari. */
export function natijaManbalari() {
  const { kartalar } = bazaniOqi()
  const korilgan = new Map()
  for (const k of kartalar) {
    for (const rang of RANGLAR) {
      const harakat = k.svetofor[rang].harakat
      const kalit = `${rang}|${harakat}`
      if (!korilgan.has(kalit)) korilgan.set(kalit, { rang, harakat, kartalar: [] })
      korilgan.get(kalit).kartalar.push(k.id)
    }
  }
  return [...korilgan.values()]
}
