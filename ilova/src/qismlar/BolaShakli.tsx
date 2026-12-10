import { useId, useMemo, useState, type FormEvent, type ReactNode } from 'react'
import { oyNomlari, useTil } from '../til'
import { bugunToshkent, ENG_KATTA_OY, oydagiKunlar, sanaMatni, sanaOqi, tugilganSanaXatosi } from '../yosh'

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

/** Bola ismi (ixtiyoriy) va tugʻilgan sanasi: kun, oy, yil alohida tanlanadi (TZ F3). */
export function BolaShakli({ boshlangich, tugmaMatni, saqla, children }: Props) {
  const { til, t } = useTil()
  const id = useId()
  const bugun = useMemo(() => bugunToshkent(), [])
  const eski = boshlangich ? sanaOqi(boshlangich.tugilgan) : null
  const [ism, setIsm] = useState(boshlangich?.ism ?? '')
  const [kun, setKun] = useState(eski ? String(eski.d) : '')
  const [oy, setOy] = useState(eski ? String(eski.m) : '')
  const [yil, setYil] = useState(eski ? String(eski.y) : '')
  const [xato, setXato] = useState<string | null>(null)

  const oylar = oyNomlari(til)
  const yillar = useMemo(() => {
    const soni = Math.ceil(ENG_KATTA_OY / 12) + 1
    return Array.from({ length: soni }, (_, i) => bugun.y - i)
  }, [bugun.y])
  const kunlarSoni = oy && yil ? oydagiKunlar(Number(yil), Number(oy)) : 31

  function yubor(e: FormEvent) {
    e.preventDefault()
    if (!kun || !oy || !yil) return setXato(t('bola.xato_tola'))
    const sana = { y: Number(yil), m: Number(oy), d: Number(kun) }
    const sabab = tugilganSanaXatosi(sana, bugun)
    if (sabab) return setXato(t(`bola.xato_${sabab}`))
    setXato(null)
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
        <div className="sana-qator">
          <select className="kiritish tanlov" aria-label={t('bola.kun')} value={kun} onChange={(e) => setKun(e.target.value)}>
            {!kun && <option value="">{t('bola.kun')}</option>}
            {Array.from({ length: kunlarSoni }, (_, i) => (
              <option key={i + 1} value={i + 1}>
                {i + 1}
              </option>
            ))}
          </select>
          <select className="kiritish tanlov" aria-label={t('bola.oy')} value={oy} onChange={(e) => setOy(e.target.value)}>
            {!oy && <option value="">{t('bola.oy')}</option>}
            {oylar.map((nom, i) => (
              <option key={nom} value={i + 1}>
                {nom}
              </option>
            ))}
          </select>
          <select className="kiritish tanlov" aria-label={t('bola.yil')} value={yil} onChange={(e) => setYil(e.target.value)}>
            {!yil && <option value="">{t('bola.yil')}</option>}
            {yillar.map((y) => (
              <option key={y} value={y}>
                {y}
              </option>
            ))}
          </select>
        </div>
      </fieldset>

      <p className="shakl-xato" role="alert">
        {xato ?? ''}
      </p>

      <button type="submit" className="asosiy-tugma">
        {tugmaMatni}
      </button>
      {children}
    </form>
  )
}
