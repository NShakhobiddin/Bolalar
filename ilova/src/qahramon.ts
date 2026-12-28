// Rasmlardagi qahramonlar koʻrinishi: ona sochi, koʻylagi, bola jinsi va kiyimi.
// Har odamli rasm (dizayn/oyinlar/*.svg va dizayn/rasmlar: quchoq, bagrida, bola, uyqu) ichida `/*k*/ … /**/` boʻlagi bor: ilova faqat shuni almashtiradi,
// chizma va harakat oʻzgarmaydi. Variant va ranglar dizayn/oyinlar/korinish.json da
// (python3 -m skriptlar.oyin_rasm yozadi). Hammasi boshidan ochiq: yutib olinadigan narsa yoʻq.

import { createContext } from 'react'
import * as KORINISH from '../../dizayn/oyinlar/korinish.json'
import type { Jins } from './kontent'

export type Bezak = 'soch' | 'koylak' | 'kiyim'
/** Profilda saqlanadi. Tanlanmagan yoki notanish qiymat oʻrnida roʻyxatdagi birinchisi chiqadi. */
export type Korinish = Partial<Record<Bezak, string>>
type Ranglar = Record<string, Record<string, string | number>>

const RANGLAR: Record<'koylak' | 'kiyim', Ranglar> = { koylak: KORINISH.koylak, kiyim: KORINISH.kiyim }

export const VARIANTLAR: Record<Bezak, readonly string[]> = {
  soch: KORINISH.soch,
  koylak: Object.keys(KORINISH.koylak),
  kiyim: Object.keys(KORINISH.kiyim),
}

export function tanlangan(k: Korinish | undefined, bezak: Bezak): string {
  const nom = k?.[bezak]
  return nom && VARIANTLAR[bezak].includes(nom) ? nom : VARIANTLAR[bezak][0]
}

/** Koʻylak yoki kiyim ranglari: CSS oʻzgaruvchilari. */
export function ranglari(bezak: 'koylak' | 'kiyim', nom: string): Record<string, string | number> {
  return RANGLAR[bezak][nom] ?? {}
}

// Rasmdagi koʻrinish boʻlagi oʻrniga qoʻyiladigan CSS. Boʻsh matn: rasm oʻz holicha (asosiy koʻrinish, kunduzgi rejim).
export function korinishCss(k: Korinish | undefined, jins: Jins | undefined, tun: boolean): string {
  const [soch, koylak, kiyim] = (['soch', 'koylak', 'kiyim'] as const).map((b) => tanlangan(k, b))
  const bola = jins ?? KORINISH.jins[0]
  const asosiy =
    soch === VARIANTLAR.soch[0] && koylak === VARIANTLAR.koylak[0] && kiyim === VARIANTLAR.kiyim[0] && bola === KORINISH.jins[0]
  if (asosiy && !tun) return ''
  const ranglar = { ...ranglari('koylak', koylak), ...ranglari('kiyim', kiyim), ...(tun ? KORINISH.tun : {}) }
  const yashirin = [
    ...KORINISH.soch.filter((x) => x !== soch).map((x) => `.s-${x}`),
    ...KORINISH.jins.filter((x) => x !== bola).map((x) => `.j-${x}`),
  ]
  const qatorlar = Object.entries(ranglar).map(([nom, qiymat]) => `${nom}:${qiymat}`)
  return `svg{${qatorlar.join(';')}}${yashirin.join(',')}{display:none}`
}

const JOYI = /\/\*k\*\/[\s\S]*?\/\*\*\//
const HARAKAT = /<style[^>]*>\s*@keyframes[\s\S]*?<\/style>/

/** Rasm matniga koʻrinishni qoʻyadi; `tinch` boʻlsa harakatni olib tashlaydi, kalit poza qoladi. */
export function rasmniMosla(svg: string, css: string, tinch: boolean): string {
  const korinishli = css ? svg.replace(JOYI, () => `/*k*/${css}/**/`) : svg
  return tinch ? korinishli.replace(HARAKAT, '') : korinishli
}

/** Hamma odamli rasm uchun bitta koʻrinish: Ilova profil va mavzudan yigʻadi. */
export const KorinishKonteksti = createContext('')
