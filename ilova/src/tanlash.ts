// Kunlik karta tanlash (TZ 5.3, B1). Server kerak emas: ilova oʻzi hisoblaydi.

import { SOHALAR, type Odat, type Oyin, type OyinPaketi, type Soha, type YoshPaketi } from './kontent'

export interface BugungiTanlov {
  soha: Soha
  /** Shu sohaning `konikmalar` roʻyxatidagi oʻrin. */
  konikma: number
  mashgulot: string
  afsona: string
}

/**
 * `kun`: bola tugʻilganidan beri oʻtgan kunlar.
 * Kun sohasi: koʻnikmasi bor sohalar roʻyxatidan `kun mod n`.
 * Shu sohaning nechanchi chiqishi `k = floor(kun / n)`: koʻnikma, mashgʻulot va
 * afsona oʻz roʻyxatidan `k mod uzunlik` boʻyicha olinadi.
 */
export function bugungiTanlov(paket: YoshPaketi, kun: number): BugungiTanlov {
  const d = Math.max(0, Math.floor(kun))
  const sohalar = SOHALAR.filter((s) => paket.sohalar[s].konikmalar.length > 0)
  if (sohalar.length === 0) throw new Error(`${paket.oy} oy: koʻnikmali soha yoʻq`)
  const soha = sohalar[d % sohalar.length]
  const k = Math.floor(d / sohalar.length)
  const karta = paket.sohalar[soha]
  if (karta.mashgulotlar.length === 0 || karta.afsonalar.length === 0) {
    throw new Error(`${karta.id}: mashgʻulot yoki afsona yoʻq`)
  }
  return {
    soha,
    konikma: k % karta.konikmalar.length,
    mashgulot: karta.mashgulotlar[k % karta.mashgulotlar.length],
    afsona: karta.afsonalar[k % karta.afsonalar.length],
  }
}

/**
 * Kundalik odat: yoshga mos odatlardan `kun mod n`-chisi. «Bugun sinab koʻring»da chiqqan
 * mashgʻulot bilan bir xil boʻlsa, keyingisi olinadi.
 */
export function bugungiOdat(paket: YoshPaketi, kun: number, chetla?: string): Odat | null {
  const royxat = paket.odatlar ?? []
  if (royxat.length === 0) return null
  const d = Math.max(0, Math.floor(kun))
  const o = royxat[d % royxat.length]
  if (o.mashgulot !== chetla || royxat.length === 1) return o
  return royxat[(d + 1) % royxat.length]
}

/**
 * «Oʻyin» ekrani (TZ 5.9): bugungi oʻyin va «Boshqasi» uchun navbat.
 *
 * Bolaning oyiga mos oʻyinlar sohalar boʻyicha navbatma-navbat terib chiqiladi
 * (tana, aql, qalb, jamiyat, keyin yana tana…), har soha ichida baza tartibi.
 * Bugungi oʻyin: shu navbatdagi `kun mod n`-oʻyin, ertaga keyingisi. Roʻyxat tugagach
 * boshidan takrorlanadi: bir oʻyinni qayta oʻynash foydali (docs/tadqiqot).
 * `chetla`: shu kuni «Bugun» ekranida chiqqan mashgʻulot, bu yerda oxiriga suriladi.
 * 8 yoshdan katta bolaga oxirgi yosh oraligʻidagi oʻyinlar beriladi.
 */
export function kunlikOyinlar(paket: OyinPaketi, oylar: number, kun: number, chetla?: string): Oyin[] {
  if (paket.oyinlar.length === 0) return []
  const eng = Math.max(...paket.oyinlar.map((o) => o.yosh[1]))
  const oy = Math.min(Math.max(0, Math.floor(oylar)), eng)
  const mos = paket.oyinlar.filter((o) => o.yosh[0] <= oy && oy <= o.yosh[1])
  if (mos.length === 0) return []

  const guruhlar = SOHALAR.map((s) => mos.filter((o) => o.soha === s)).filter((g) => g.length > 0)
  const navbat: Oyin[] = []
  for (let i = 0; navbat.length < mos.length; i++) {
    for (const g of guruhlar) if (i < g.length) navbat.push(g[i])
  }

  const bosh = Math.max(0, Math.floor(kun)) % navbat.length
  const tartib = [...navbat.slice(bosh), ...navbat.slice(0, bosh)]
  const i = chetla && tartib.length > 1 ? tartib.findIndex((o) => o.id === chetla) : -1
  return i < 0 ? tartib : [...tartib.slice(0, i), ...tartib.slice(i + 1), tartib[i]]
}
