import { useEffect, useId, useMemo, useState, type FormEvent, type ReactNode } from 'react'
import { telegram } from '../telegram'
import { oyNomlari, useTil } from '../til'
import {
  bugunToshkent,
  ENG_KATTA_OY,
  oydagiKunlar,
  sanaMatni,
  sanaOqi,
  toliqOylar,
  tugilganSanaXatosi,
  yoshYozuvi,
} from '../yosh'
import { Gildirak } from './Gildirak'
import { Tasdiq } from './Tasdiq'

export interface BolaMalumoti {
  ism: string
  /** YYYY-MM-DD */
  tugilgan: string
}

interface Props {
  boshlangich?: BolaMalumoti
  tugmaMatni: string
  saqla(m: BolaMalumoti): void
  /** Tugma ostidagi yozuv (maʼlumot qayerda saqlanishi). */
  children?: ReactNode
}

const ISM_UZUNLIGI = 30

/**
 * Bola ismi (ixtiyoriy) va tugʻilgan sanasi (TZ F3). Sana uch gʻildirakda: kun, oy, yil
 * barmoq bilan aylantiriladi. Yangi bola uchun bugungi sanadan boshlanadi; ostida yosh
 * yoki xato darhol koʻrinadi, shunda ona nimani tanlaganini koʻradi.
 */
export function BolaShakli({ boshlangich, tugmaMatni, saqla, children }: Props) {
  const { til, t } = useTil()
  const id = useId()
  const bugun = useMemo(() => bugunToshkent(), [])
  const boshi = (boshlangich && sanaOqi(boshlangich.tugilgan)) || bugun
  const [ism, setIsm] = useState(boshlangich?.ism ?? '')
  const [kun, setKun] = useState(boshi.d)
  const [oy, setOy] = useState(boshi.m)
  const [yil, setYil] = useState(boshi.y)
  const [urindi, setUrindi] = useState(false)
  const [bugunmi, setBugunmi] = useState(false)

  // Gʻildirak aylantirilganda Telegram ilovani yopib yubormasin.
  useEffect(() => {
    telegram.vertikalSurish(false)
    return () => telegram.vertikalSurish(true)
  }, [])

  const kunlar = useMemo(
    () => Array.from({ length: oydagiKunlar(yil, oy) }, (_, i) => ({ qiymat: i + 1, matn: String(i + 1) })),
    [yil, oy],
  )
  const oylar = useMemo(() => oyNomlari(til).map((matn, i) => ({ qiymat: i + 1, matn })), [til])
  // Saqlangan bola 6 yoshdan oshgan boʻlsa, uning yili ham gʻildirakda turadi.
  const birinchiYil = Math.min(bugun.y - Math.ceil(ENG_KATTA_OY / 12), boshi.y)
  const yillar = useMemo(
    () =>
      Array.from({ length: bugun.y - birinchiYil + 1 }, (_, i) => birinchiYil + i).map((y) => ({
        qiymat: y,
        matn: String(y),
      })),
    [bugun.y, birinchiYil],
  )

  // 31-kun tanlangan boʻlsa va oy qisqaroq boʻlsa, oyning oxirgi kuni olinadi.
  const sana = { y: yil, m: oy, d: Math.min(kun, kunlar.length) }
  const xato = tugilganSanaXatosi(sana, bugun)
  // Ilovada oʻsib 6 yoshdan oshgan bola: sanasi oʻzgarmasa, ismini tuzatish mumkin.
  const sabab = xato === 'katta' && sanaMatni(sana) === boshlangich?.tugilgan ? null : xato

  function yubor(e: FormEvent) {
    e.preventDefault()
    setUrindi(true)
    if (sabab) return
    // Gʻildirakka tegilmagan boʻlishi mumkin: unda katta bolaga chaqaloq maslahati chiqardi.
    if (sanaMatni(sana) === sanaMatni(bugun) && boshlangich?.tugilgan !== sanaMatni(sana)) setBugunmi(true)
    else tayyor()
  }

  function tayyor() {
    saqla({ ism: ism.trim().slice(0, ISM_UZUNLIGI), tugilgan: sanaMatni(sana) })
  }

  return (
    <form className="shakl-blok" onSubmit={yubor} noValidate>
      <label className="maydon" htmlFor={`${id}-ism`}>
        <span className="maydon-nom">
          {t('bola.ism')} <span className="maydon-izoh">({t('bola.ism_izoh')})</span>
        </span>
        <input
          id={`${id}-ism`}
          className="kiritish"
          type="text"
          value={ism}
          maxLength={ISM_UZUNLIGI}
          placeholder={t('bola.ism_namuna')}
          autoComplete="off"
          enterKeyHint="next"
          onChange={(e) => setIsm(e.target.value)}
        />
      </label>

      <fieldset className="maydon sana">
        <legend className="maydon-nom">{t('bola.sana')}</legend>
        <div className="sana-gildirak">
          <Gildirak nom={t('bola.kun')} bandlar={kunlar} qiymat={sana.d} ozgar={setKun} />
          <Gildirak nom={t('bola.oy')} bandlar={oylar} qiymat={oy} ozgar={setOy} />
          <Gildirak nom={t('bola.yil')} bandlar={yillar} qiymat={yil} ozgar={setYil} />
        </div>
      </fieldset>

      {sabab ? (
        <p className="shakl-xato" role={urindi ? 'alert' : undefined} aria-live="polite">
          {t(`bola.xato_${sabab}`)}
        </p>
      ) : (
        <p className="shakl-holat" aria-live="polite">
          {t('bola.yoshi', { yosh: yoshYozuvi(toliqOylar(sana, bugun), t) })}
        </p>
      )}

      <button type="submit" className="asosiy-tugma">
        {tugmaMatni}
      </button>
      {children}
      {bugunmi && (
        <Tasdiq
          matn={t('bola.bugun_savol')}
          ha={t('bola.bugun_ha')}
          yoq={t('bola.bugun_yoq')}
          javob={(ha) => {
            setBugunmi(false)
            if (ha) tayyor()
          }}
        />
      )}
    </form>
  )
}
