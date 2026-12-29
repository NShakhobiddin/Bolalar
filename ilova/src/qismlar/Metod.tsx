import { useState } from 'react'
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
export function HukmBelgisi({ hukm }: { hukm: Hukm }) {
  const { t } = useTil()
  const Belgi = { tavsiya_etiladi: TasdiqBelgisi, ehtiyotkorlik: EhtiyotBelgisi, tavsiya_etilmaydi: YopishBelgisi }[hukm]
  return (
    <span className="hukm">
      <Belgi size={16} />
      {t(`metod.${hukm}`)}
    </span>
  )
}

/** «Savol»da mashhur metod: hukm, bitta jumla, «Nima qilay?» va «Batafsil»da manbalari. */
export function MetodJavobi({ metod: x, paket, yopish }: { metod: Metod; paket: SavolPaketi; yopish(): void }) {
  const { t } = useTil()
  const { oylar } = useIlova()
  const [batafsil, setBatafsil] = useState(false)
  // Tavsiya etilmaydigan metodda qadamlar «oʻrniga nima qilish» haqida: yosh chegarasi unga tegishli emas.
  const tavsiya = x.hukm !== 'tavsiya_etilmaydi'
  const haliErta = tavsiya && oylar < x.yosh[0]

  return (
    <Varaqa sarlavha={x.yorliq} ustYozuv={t('savol.metodlar')} yopish={yopish}>
      <div className="hukm-qator">
        <HukmBelgisi hukm={x.hukm} />
        {tavsiya && (
          <span className="hukm-yosh">{t('metod.yosh', { dan: yoshYozuvi(x.yosh[0], t), gacha: yoshYozuvi(x.yosh[1], t) })}</span>
        )}
      </div>
      <section className="karta">
        <p className="javob-matn">{x.javob}</p>
      </section>
      {haliErta ? (
        <p className="karta">{t('metod.hali_erta', { yosh: yoshYozuvi(x.yosh[0], t) })}</p>
      ) : (
        <Bolak nom={t('savol.nima')}>
          <ul className="satrlar">
            {x.qadamlar.map((q) => (
              <li key={q}>{q}</li>
            ))}
          </ul>
        </Bolak>
      )}
      {x.ehtiyot && (
        <Bolak nom={t('metod.ehtiyot')}>
          <p>{x.ehtiyot}</p>
        </Bolak>
      )}
      {batafsil ? (
        <>
          <Bolak nom={t('metod.goya')}>
            <p>
              <strong>{x.nomi}.</strong> {x.goya}
            </p>
          </Bolak>
          <Bolak nom={t('metod.malum')}>
            <p>{x.dalil_izoh}</p>
          </Bolak>
          <Bolak nom={t('metod.dalil')}>
            <p>{t(`bat.dalil_${x.dalil}`)}</p>
          </Bolak>
          <Manbalar manbalar={paket.manbalar} idlar={x.m} />
        </>
      ) : (
        <button type="button" className="oddiy-tugma" onClick={() => setBatafsil(true)}>
          {t('umumiy.batafsil')}
        </button>
      )}
      <Oxiri joy={`metod: ${x.id}`} qoralama={paket.metodHolati === 'qoralama'} />
    </Varaqa>
  )
}
