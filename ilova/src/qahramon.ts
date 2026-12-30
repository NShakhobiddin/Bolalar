// Rasmlardagi qahramonlar koʻrinishi: ona, bola, ota, buvi va opaning sochi hamda libosi, bola jinsi.
// Har odamli rasm (dizayn/oyinlar/*.svg va dizayn/rasmlar: quchoq, bagrida, bola, uyqu) ichida `/*k*/ … /**/` boʻlagi bor: ilova faqat shuni almashtiradi,
// chizma va harakat oʻzgarmaydi. Variant va ranglar dizayn/oyinlar/korinish.json da
// (python3 -m skriptlar.oyin_rasm yozadi). Hammasi boshidan ochiq: yutib olinadigan narsa yoʻq.

import { createContext } from 'react'
import * as KORINISH from '../../dizayn/oyinlar/korinish.json'
import type { Jins } from './kontent'

export type SochBezagi = Exclude<keyof typeof KORINISH.qatlam, 'jins'>
export type RangBezagi = keyof typeof KORINISH.rang
export type Bezak = SochBezagi | RangBezagi
/** Profilda saqlanadi. Tanlanmagan yoki notanish qiymat oʻrnida asosiysi chiqadi. */
export type Korinish = Partial<Record<Bezak, string>>
type Ranglar = Record<string, Record<string, string | number>>

const QATLAM: Record<SochBezagi | 'jins', { harf: string; turlar: string[] }> = KORINISH.qatlam
const RANG: Record<RangBezagi, Ranglar> = KORINISH.rang
const SOCH_BEZAKLARI = Object.keys(QATLAM).filter((b) => b !== 'jins') as SochBezagi[]
const RANG_BEZAKLARI = Object.keys(RANG) as RangBezagi[]

export const VARIANTLAR = Object.fromEntries([
  ...SOCH_BEZAKLARI.map((b) => [b, QATLAM[b].turlar]),
  ...RANG_BEZAKLARI.map((b) => [b, Object.keys(RANG[b])]),
]) as Record<Bezak, readonly string[]>

export function tanlangan(k: Korinish | undefined, bezak: Bezak, jins?: Jins): string {
  const nom = k?.[bezak]
  if (nom && VARIANTLAR[bezak].includes(nom)) return nom
  // Bola qiz boʻlsa, opasi boshqa soch bilan chiqadi: ikkalasi bir xil koʻrinmasin
  return bezak === 'opa_soch' && jins === 'qiz' ? 'orim' : VARIANTLAR[bezak][0]
}

/** Libos yoki roʻmol ranglari: CSS oʻzgaruvchilari. */
export function ranglari(bezak: RangBezagi, nom: string): Record<string, string | number> {
  return RANG[bezak][nom] ?? {}
}

// Rasmdagi koʻrinish boʻlagi oʻrniga qoʻyiladigan CSS. Boʻsh matn: rasm oʻz holicha (asosiy koʻrinish, kunduzgi rejim).
export function korinishCss(k: Korinish | undefined, jins: Jins | undefined, tun: boolean): string {
  const bola = jins ?? QATLAM.jins.turlar[0]
  const qatlamlar = [...SOCH_BEZAKLARI.map((b) => [b, tanlangan(k, b, jins)] as const), ['jins', bola] as const]
  const ranglar = RANG_BEZAKLARI.map((b) => [b, tanlangan(k, b)] as const)
  const asosiy = qatlamlar.every(([b, x]) => x === QATLAM[b].turlar[0]) && ranglar.every(([b, x]) => x === VARIANTLAR[b][0])
  if (asosiy && !tun) return ''
  const qiymatlar = Object.assign({}, ...ranglar.map(([b, x]) => ranglari(b, x)), tun ? KORINISH.tun : {})
  const yashirin = qatlamlar.flatMap(([b, x]) => QATLAM[b].turlar.filter((y) => y !== x).map((y) => `.${QATLAM[b].harf}-${y}`))
  const qatorlar = Object.entries(qiymatlar).map(([nom, qiymat]) => `${nom}:${qiymat}`)
  return `svg{${qatorlar.join(';')}}${yashirin.join(',')}{display:none}`
}

const JOYI = /\/\*k\*\/[\s\S]*?\/\*\*\//
const HARAKAT = /<style[^>]*>\s*@keyframes[\s\S]*?<\/style>/

const YAQIN = /data-yaqin="([^"]+)"(.*?)viewBox="[^"]+"/

/**
 * Rasm matniga koʻrinishni qoʻyadi; `tinch` boʻlsa harakatni olib tashlaydi, kalit poza qoladi.
 * `yaqin`: xona foni yashiriladi va rasm odamlar egallagan joygacha qirqiladi (skriptlar/qirqim.mjs).
 */
export function rasmniMosla(svg: string, css: string, tinch: boolean, yaqin = false): string {
  let s = css ? svg.replace(JOYI, () => `/*k*/${css}/**/`) : svg
  if (yaqin) s = s.replace(YAQIN, '$2viewBox="$1"').replace('</style>', '.fon{display:none}</style>')
  return tinch ? s.replace(HARAKAT, '') : s
}

/** Hamma odamli rasm uchun bitta koʻrinish: Ilova profil va mavzudan yigʻadi. */
export const KorinishKonteksti = createContext('')
