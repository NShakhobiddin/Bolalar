// Kunlik karta tanlash (TZ 5.3, B1). Server kerak emas: ilova oʻzi hisoblaydi.

import { SOHALAR, type Soha, type YoshPaketi } from './kontent'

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
