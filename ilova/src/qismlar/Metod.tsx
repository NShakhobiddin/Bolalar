import { useEffect, useRef, useState } from 'react'
import type { Hukm, Metod, SavolPaketi } from '../kontent'
import { useIlova } from '../kontekst'
import { useTil } from '../til'
import { yoshYozuvi } from '../yosh'
import { Bolak, Manbalar, Oxiri } from './Batafsil'
import { EhtiyotBelgisi, TasdiqBelgisi, YopishBelgisi } from './Belgilar'
import { Varaqa } from './Varaqa'

/**
 * Metod hukmi: belgi va soʻz. Svetofor rangi va shakli ataylab ishlatilmaydi: u bolaning
 * holati uchun (sariq va qizil shifokorga yoʻnaltiradi), bu esa metodga baho.
 */
function HukmBelgisi({ hukm }: { hukm: Hukm }) {
  const { t } = useTil()
  const Belgi = { tavsiya_etiladi: TasdiqBelgisi, ehtiyotkorlik: EhtiyotBelgisi, tavsiya_etilmaydi: YopishBelgisi }[hukm]
  return (
    <span className="hukm">
      <Belgi size={18} />
      {t(`metod.${hukm}`)}
    </span>
  )
}

/** «Savol»da mashhur metod: hukm, bitta jumla, «Nima qilay?» va manbalari bilan «Batafsil». */
export function MetodJavobi({ metod: x, paket }: { metod: Metod; paket: SavolPaketi }) {
  const { t } = useTil()
  const { oylar } = useIlova()
  const [ochiq, setOchiq] = useState(false)
  const [batafsil, setBatafsil] = useState(false)
  const karta = useRef<HTMLElement>(null)
  // Tavsiya etilmaydigan metodda qadamlar «oʻrniga nima qilish» haqida: yosh chegarasi unga tegishli emas.
  const tavsiya = x.hukm !== 'tavsiya_etilmaydi'
  const haliErta = tavsiya && oylar < x.yosh[0]

  useEffect(() => {
    const tinch = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    karta.current?.scrollIntoView({ block: 'nearest', behavior: tinch ? 'auto' : 'smooth' })
  }, [ochiq])

  return (
    <section className="javob-karta" ref={karta} aria-live="polite">
      <div className="hukm-qator">
        <HukmBelgisi hukm={x.hukm} />
        {tavsiya && (
          <span className="hukm-yosh">{t('metod.yosh', { dan: yoshYozuvi(x.yosh[0], t), gacha: yoshYozuvi(x.yosh[1], t) })}</span>
        )}
      </div>
      <p className="javob-matn">{x.javob}</p>
      {haliErta ? (
        <p className="javob-ochiq">{t('metod.hali_erta')}</p>
      ) : (
        <div className="javob-tugmalar">
          <button type="button" className="kapsula" aria-expanded={ochiq} onClick={() => setOchiq((o) => !o)}>
            {t('savol.nima')}
          </button>
        </div>
      )}
      {ochiq && !haliErta && (
        <div className="javob-ochiq">
          <ul className="nuqtali">
            {x.qadamlar.map((q) => (
              <li key={q}>{q}</li>
            ))}
          </ul>
          {x.ehtiyot && (
            <p className="hukm-ehtiyot">
              <strong>{t('metod.ehtiyot')}:</strong> {x.ehtiyot}
            </p>
          )}
        </div>
      )}
      <button type="button" className="batafsil" onClick={() => setBatafsil(true)}>
        {t('umumiy.batafsil')}
      </button>

      {batafsil && (
        <Varaqa sarlavha={x.nomi} ustYozuv={t(`metod.${x.hukm}`)} yopish={() => setBatafsil(false)}>
          <Bolak nom={t('metod.goya')}>
            <p>{x.goya}</p>
          </Bolak>
          <Bolak nom={t('metod.malum')}>
            <p>{x.dalil_izoh}</p>
          </Bolak>
          {x.ehtiyot && (
            <section className="bolak ogoh-quti">
              <h3 className="bolak-nom">{t('metod.ehtiyot')}</h3>
              <p>{x.ehtiyot}</p>
            </section>
          )}
          <Bolak nom={t('metod.dalil')}>
            <p>{t(`bat.dalil_${x.dalil}`)}</p>
          </Bolak>
          <Manbalar manbalar={paket.manbalar} idlar={x.m} />
          <Oxiri joy={`metod: ${x.id}`} qoralama={paket.metodHolati === 'qoralama'} />
        </Varaqa>
      )}
    </section>
  )
}
