// Kunlik karta tanlash (TZ 5.3, B1). Server kerak emas: ilova oʻzi hisoblaydi.

import { SOHALAR, type Konikma, type Odat, type Oyin, type OyinPaketi, type Soha, type YoshPaketi } from './kontent'
import { oyBoshi, type Sana } from './yosh'

export interface BugungiTanlov {
  soha: Soha
  /** Shu sohaning `konikmalar` roʻyxatidagi oʻrin. */
  konikma: number
  mashgulot: string
  afsona: string
}

/** Koʻnikma shuncha kundan keyin qaytishi mumkin; ungacha navbat keyingi sohaga oʻtadi. */
const KONIKMA_ORASI = 10
/** «Bilib qoʻying» shuncha kun ichida chiqqan boʻlsa, shu yoshdagi boshqa sohadan olinadi. */
const AFSONA_ORASI = 7

/** Oʻyin yoshga mos roʻyxatning shuncha ulushi aylangandan keyin qaytadi. */
const OYIN_ORASI = 0.6

/** `oxirgi` da eng uzoq vaqt chiqmagani (hech chiqmagani birinchi); teng boʻlsa, roʻyxatda oldin turgani. */
function engEski<T>(royxat: readonly T[], oxirgi: Map<T, number>): T {
  let tanlangan = royxat[0]
  for (const x of royxat) if ((oxirgi.get(x) ?? -1) < (oxirgi.get(tanlangan) ?? -1)) tanlangan = x
  return tanlangan
}

/** Mashgʻulotning katta rasmi: oʻyinda oʻrta qadam (eng koʻrinarli lahza), kundalik ishda kontent/bosh-rasmlar.json. */
export function ortaQadam(mashgulot: { qadamlar: readonly unknown[] }): number {
  return Math.floor(mashgulot.qadamlar.length / 2)
}

/**
 * `kun`: bola tugʻilganidan beri oʻtgan kunlar. Oldingi kunlar ham shu qoida bilan qayta
 * hisoblanadi, shuning uchun hech narsa saqlanmaydi va bir kunda tanlov oʻzgarmaydi.
 * Soha navbat bilan keladi, lekin koʻnikmasi yaqinda chiqqan boʻlsa (masalan 36 oyda «tana»da
 * bitta koʻnikma), navbat keyingisiga oʻtadi. Mashgʻulot va afsona: eng uzoq chiqmagani, lekin
 * rasmi shu kungi boshqa varaqda yoki kecha shu varaqda chiqqani oʻtkazib yuboriladi.
 */
export function bugungiTanlov(paket: YoshPaketi, kun: number): BugungiTanlov {
  const kunlar = bugungiTanlovlar(paket, kun)
  return kunlar[kunlar.length - 1]
}

/** Tugʻilgan kundan `kun` gacha har kungi tanlov: oxirgisi bugungi, indeksi — kun raqami. */
export function bugungiTanlovlar(paket: YoshPaketi, kun: number): BugungiTanlov[] {
  const kartalar = SOHALAR.filter((s) => paket.sohalar[s].konikmalar.length > 0).map((soha) => ({ soha, ...paket.sohalar[soha] }))
  if (kartalar.length === 0) throw new Error(`${paket.oy} oy: koʻnikmali soha yoʻq`)
  for (const k of kartalar) {
    if (k.mashgulotlar.length === 0 || k.afsonalar.length === 0) throw new Error(`${k.id}: mashgʻulot yoki afsona yoʻq`)
  }
  const hammaAfsona = [...new Set(kartalar.flatMap((k) => k.afsonalar))]
  const konikmalar = new Map<Konikma, number>()
  const mashgulotlar = new Map<string, number>()
  const afsonalar = new Map<string, number>()
  const orasi = <T,>(x: T, oxirgi: Map<T, number>, d: number) => d - (oxirgi.get(x) ?? -Infinity)
  const mashgulotRasmi = (id: string) => paket.mashgulotlar[id].bosh ?? `${id}-${ortaQadam(paket.mashgulotlar[id]) + 1}`
  const afsonaRasmi = (id: string) => paket.afsonalar[id].bosh
  /** Rasmi `band` da yoʻqlari; hammasi band boʻlsa, roʻyxat oʻzicha qoladi. */
  const rasmiBosh = (royxat: readonly string[], rasmi: (id: string) => string | undefined, band: readonly (string | undefined)[]) => {
    const r = royxat.filter((id) => !band.includes(rasmi(id)))
    return r.length > 0 ? r : royxat
  }

  const kunlar: BugungiTanlov[] = []
  const bugun = Math.max(0, Math.floor(kun))
  let navbat = 0
  for (let d = 0; d <= bugun; d++) {
    let tartib = navbat
    let konikma: Konikma | null = null
    for (let i = 0; i < kartalar.length; i++) {
      const n = (navbat + i) % kartalar.length
      const k = engEski(kartalar[n].konikmalar, konikmalar)
      if (konikma && orasi(k, konikmalar, d) <= orasi(konikma, konikmalar, d)) continue
      tartib = n
      konikma = k
      if (orasi(k, konikmalar, d) >= KONIKMA_ORASI) break
    }
    const karta = kartalar[tartib]
    const kecha = kunlar[d - 1]
    const mashgulot = engEski(
      rasmiBosh(karta.mashgulotlar, mashgulotRasmi, [konikma!.bosh, kecha && mashgulotRasmi(kecha.mashgulot)]),
      mashgulotlar,
    )
    const band = [konikma!.bosh, mashgulotRasmi(mashgulot), kecha && afsonaRasmi(kecha.afsona)]
    let afsona = engEski(rasmiBosh(karta.afsonalar, afsonaRasmi, band), afsonalar)
    if (orasi(afsona, afsonalar, d) < AFSONA_ORASI) afsona = engEski(rasmiBosh(hammaAfsona, afsonaRasmi, band), afsonalar)
    kunlar.push({ soha: karta.soha, konikma: karta.konikmalar.indexOf(konikma!), mashgulot, afsona })
    konikmalar.set(konikma!, d)
    mashgulotlar.set(mashgulot, d)
    afsonalar.set(afsona, d)
    navbat = (tartib + 1) % kartalar.length
  }
  return kunlar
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
 * Bolaning oyiga mos oʻyinlar sohalar almashib keladi, har sohadan eng uzoq vaqt chiqmagani;
 * ertaga navbatdagi keyingisi. Oʻyinlar takrorlanadi: bir oʻyinni qayta oʻynash foydali (docs/tadqiqot). Oldingi kunlar
 * tugʻilgan sanadan qayta hisoblanadi, hech narsa saqlanmaydi.
 * `bugunda`: har kuni (indeks — kun raqami) «Bugun» ekranida chiqqan mashgʻulot, bu yerda oxiriga
 * suriladi. Navbatdagisi shuning oʻzi boʻlsa, oʻrniga boshqasi chiqadi; qaysi kuni nima chiqqani
 * hisobda turadi, shuning uchun u ertasiga yana qaytmaydi.
 * 8 yoshdan katta bolaga oxirgi yosh oraligʻidagi oʻyinlar beriladi.
 */
export function kunlikOyinlar(paket: OyinPaketi, tugilgan: Sana, kun: number, bugunda: readonly string[] = []): Oyin[] {
  if (paket.oyinlar.length === 0) return []
  const eng = Math.max(...paket.oyinlar.map((o) => o.yosh[1]))
  const bugun = Math.max(0, Math.floor(kun))
  const oxirgi = new Map<Oyin, number>()
  /** Ekranda birinchi boʻlib chiqqan kuni: navbatdagisi yoki uning oʻrniga qoʻyilgani. */
  const korsatilgan = new Map<Oyin, number>()
  const sohaOxirgi = new Map<Soha, number>()
  // Har sohaning eng eski oʻyini; yetarlicha tanaffus boʻlganlari ichida sohasi eng oldin chiqqani.
  const keyingi = (guruhlar: Oyin[][], d: number, orasi: number, sohalar: Map<Soha, number>) => {
    const boshlar = guruhlar.filter((g) => g.length > 0).map((g) => engEski(g, oxirgi))
    const tayyor = boshlar.filter((o) => d - (oxirgi.get(o) ?? -Infinity) >= orasi)
    if (tayyor.length === 0) return engEski(boshlar, oxirgi)
    const soha = engEski(tayyor.map((o) => o.soha), sohalar)
    return tayyor.find((o) => o.soha === soha)!
  }

  for (let oy = 0, d = 0; ; oy++) {
    const mos = paket.oyinlar.filter((o) => o.yosh[0] <= Math.min(oy, eng) && Math.min(oy, eng) <= o.yosh[1])
    const guruhlar = SOHALAR.map((s) => mos.filter((o) => o.soha === s))
    const orasi = mos.length * OYIN_ORASI
    const oxir = oyBoshi(tugilgan, oy + 1)
    for (; d < oxir; d++) {
      if (mos.length === 0) {
        if (d === bugun) return []
        continue
      }
      const navbatdagi = keyingi(guruhlar, d, orasi, sohaOxirgi)
      let birinchi = navbatdagi
      if (d === bugun || navbatdagi.id === bugunda[d]) {
        const navbat: Oyin[] = []
        const sohalar = new Map(sohaOxirgi)
        while (navbat.length < mos.length) {
          const o = keyingi(guruhlar.map((g) => g.filter((x) => !navbat.includes(x))), d + navbat.length, orasi, sohalar)
          sohalar.set(o.soha, d + navbat.length)
          navbat.push(o)
        }
        if (navbatdagi.id === bugunda[d] && navbat.length > 1) {
          // Oʻrniga yaqinda chiqmagan va yaqinda chiqmaydigan oʻyin: ikki tomonga eng uzoq turgani.
          const uzoq = (o: Oyin) => Math.min(d - (korsatilgan.get(o) ?? -Infinity), navbat.indexOf(o))
          birinchi = navbat.slice(1).reduce((a, o) => (uzoq(o) > uzoq(a) ? o : a))
        }
        if (d === bugun) {
          const oxiriga = navbat.filter((o) => o.id === bugunda[d] && o !== birinchi)
          return [birinchi, ...navbat.filter((o) => o !== birinchi && !oxiriga.includes(o)), ...oxiriga]
        }
      }
      oxirgi.set(navbatdagi, d)
      korsatilgan.set(birinchi, d)
      sohaOxirgi.set(navbatdagi.soha, d)
    }
  }
}
