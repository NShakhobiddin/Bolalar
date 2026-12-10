// Interfeys matnlari: kontent/<til>/interfeys.json. Kodda matn yozilmaydi (CLAUDE.md).

import { createContext, useContext } from 'react'
import { interfeys, TILLAR } from 'virtual:polapon/kontent'
import type { Til } from './kontent'

export type Tarjima = (kalit: string, qiymatlar?: Record<string, string | number>) => string

/**
 * Koʻplik shakli: `{n:год|года|лет}` — son qiymatiga qarab shakl tanlanadi
 * (Intl.PluralRules: one, few, many; kasr son «other» → ikkinchi shakl: «1,5 года»).
 * Oʻzbekchada kerak emas, lekin sintaksis har tilda ishlaydi.
 */
function koplikShakli(til: Til, qiymat: string | number, shakllar: string[]): string {
  const son = Number(String(qiymat).replace(',', '.'))
  if (!Number.isFinite(son) || shakllar.length === 0) return shakllar[0] ?? ''
  const tur = new Intl.PluralRules(til).select(son)
  const tartib = { one: 0, few: 1, many: 2, other: 1, two: 1, zero: 2 }[tur] ?? 0
  return shakllar[Math.min(tartib, shakllar.length - 1)]
}

export function tarjimaYarat(til: Til): Tarjima {
  const lugat = interfeys[til] ?? interfeys.uz
  return (kalit, qiymatlar) => {
    const xom = lugat[kalit]
    if (typeof xom !== 'string') {
      if (import.meta.env.DEV) console.warn(`Interfeys matni yoʻq: ${kalit} (${til})`)
      return kalit
    }
    if (!qiymatlar) return xom
    return xom.replace(/\{([a-z_]+)(?::([^}]+))?\}/g, (butun, nom: string, shakllar?: string) => {
      if (!(nom in qiymatlar)) return butun
      return shakllar ? koplikShakli(til, qiymatlar[nom], shakllar.split('|')) : String(qiymatlar[nom])
    })
  }
}

export function oyNomlari(til: Til): string[] {
  const royxat = (interfeys[til] ?? interfeys.uz).oylar
  return Array.isArray(royxat) ? royxat : []
}

/** Til tayyor boʻlmasa (kontent toʻliq emas), oʻzbekchaga qaytadi (TZ T4). */
export function tilniTanla(xohish: string | null | undefined): Til {
  const qisqa = (xohish ?? '').toLowerCase().slice(0, 2)
  return (TILLAR as string[]).includes(qisqa) ? (qisqa as Til) : 'uz'
}

export interface TilHolati {
  til: Til
  t: Tarjima
}

export const TilKonteksti = createContext<TilHolati>({ til: 'uz', t: tarjimaYarat('uz') })

export function useTil(): TilHolati {
  return useContext(TilKonteksti)
}
