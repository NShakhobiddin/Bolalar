// Ekranlar uchun umumiy holat: bola yoshi, qisqa xabar, profil va xato oynalari.

import { createContext, useCallback, useContext, useEffect, useRef, useState } from 'react'
import type { Jins } from './kontent'
import type { Profil } from './saqlash'
import type { Marra, Sana } from './yosh'

/** Profil shu blokda ochiladi (qoʻngʻiroq tugmasi eslatmaga olib boradi). */
export type ProfilJoyi = 'eslatma'

export interface IlovaHolati {
  profil: Profil
  tugilgan: Sana
  /** Bolaning toʻliq oylari. */
  oylar: number
  /** Yosh nuqtasi (oyda): kontent shu nuqta boʻyicha olinadi. */
  nuqta: number
  /** Tugʻilgandan beri oʻtgan kunlar. */
  kun: number
  /** «15 oy 12 kunlik» */
  yosh: string
  /** Navbatdagi oy yoki tugʻilgan kun. */
  marra: Marra
  /** Profildagi jins: oʻlchamlar jadvali va oʻyin rasmlaridagi bola uchun. */
  jinsniYoz(jins: Jins): void
  xabarBer(matn: string): void
  /** Qaytarib boʻlmaydigan amal oldidan soʻrov; `ha` — tasdiqlash tugmasidagi yozuv. */
  tasdiq(matn: string, ha: string): Promise<boolean>
  profilniOch(joy?: ProfilJoyi): void
  /** «Xato haqida xabar» oynasi; `joy` qaysi matn haqida ekanini bildiradi. */
  xatoHaqida(joy: string): void
}

export const IlovaKonteksti = createContext<IlovaHolati | null>(null)

export function useIlova(): IlovaHolati {
  const holat = useContext(IlovaKonteksti)
  if (!holat) throw new Error('IlovaKonteksti topilmadi')
  return holat
}

export interface Yuklash<T> {
  qiymat: T | null
  xato: boolean
  qayta(): void
}

/**
 * Kontent boʻlagini yuklaydi; uzilsa «Qayta urinish» uchun `qayta` beradi. Baʼzi brauzerlar (Safari)
 * yuklanmagan modulni eslab qoladi, ilova yangilanganda esa eski fayl nomi yoʻqoladi: ikkala holda
 * qayta urinish foyda bermaydi. Shuning uchun ikkinchi urinish ham oʻxshamasa va aloqa bor boʻlsa, sahifa yangilanadi.
 */
export function useYuklash<T>(yukla: () => Promise<T>, kalit: string): Yuklash<T> {
  const [holat, setHolat] = useState<{ kalit: string; qiymat: T | null; xato: boolean }>({
    kalit,
    qiymat: null,
    xato: false,
  })
  const [urinish, setUrinish] = useState(0)
  const yuklaRef = useRef(yukla)
  yuklaRef.current = yukla

  useEffect(() => {
    let bekor = false
    setHolat((h) => (h.kalit === kalit && h.qiymat ? h : { kalit, qiymat: null, xato: false }))
    yuklaRef.current().then(
      (qiymat) => {
        if (!bekor) setHolat({ kalit, qiymat, xato: false })
      },
      (sabab) => {
        if (import.meta.env.DEV) console.error(sabab)
        if (bekor) return
        setHolat({ kalit, qiymat: null, xato: true })
        if (urinish > 0) {
          fetch('./', { cache: 'no-store' }).then(
            (j) => j.ok && !bekor && window.location.reload(),
            () => undefined,
          )
        }
      },
    )
    return () => {
      bekor = true
    }
  }, [kalit, urinish])

  const qayta = useCallback(() => setUrinish((n) => n + 1), [])
  const mos = holat.kalit === kalit
  return { qiymat: mos ? holat.qiymat : null, xato: mos && holat.xato, qayta }
}
