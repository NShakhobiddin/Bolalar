import { useEffect, useState } from 'react'
import { POLAPON, yolgizPolapon } from '../rasmlar'
import { saqlash } from '../saqlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { BolaShakli, type BolaMalumoti } from './BolaShakli'
import { KitobBelgisi, QalqonBelgisi, ShifokorBelgisi } from './Belgilar'
import { Logo } from './Logo'
import { Rasm } from './Rasm'

/** Birinchi ochilish: ogohlantirish (F2), keyin bola maʼlumoti (F3). */
export function Kirish({ tayyor }: { tayyor(m: BolaMalumoti): void }) {
  const { t } = useTil()
  const [qadam, setQadam] = useState<1 | 2>(1)

  useEffect(() => {
    if (qadam !== 2) return
    return telegram.orqaga(() => setQadam(1))
  }, [qadam])

  if (qadam === 1) {
    return (
      <main className="kirish">
        <Logo tur="yozuv" />
        <div className="kirish-rasm">
          <div className="sahna">
            <Rasm sahna={yolgizPolapon()} />
          </div>
        </div>
        <h1 className="sarlavha">{t('kirish.salom')}</h1>
        <p className="kirish-gap">{t('kirish.gap')}</p>
        <ul className="ogohlar">
          <li>
            <span className="ogoh-belgi"><ShifokorBelgisi /></span>
            {t('kirish.ogoh1')}
          </li>
          <li>
            <span className="ogoh-belgi"><KitobBelgisi /></span>
            {t('kirish.ogoh2')}
          </li>
          <li>
            <span className="ogoh-belgi"><QalqonBelgisi /></span>
            {t('kirish.ogoh3')}
          </li>
        </ul>
        <button type="button" className="asosiy-tugma kirish-tugma" onClick={() => setQadam(2)}>
          {t('kirish.tushundim')}
        </button>
      </main>
    )
  }

  return (
    <main className="kirish kirish-shakl">
      <div className="kirish-kichik">
        <span className="doira-fon">
          <img src={POLAPON} alt="" />
        </span>
      </div>
      <h1 className="sarlavha">{t('bola.sarlavha')}</h1>
      <BolaShakli tugmaMatni={t('bola.boshlash')} saqla={tayyor}>
        <p className="maxfiy">{saqlash.bulutda() ? t('bola.maxfiy') : t('bola.maxfiy_qurilma')}</p>
      </BolaShakli>
    </main>
  )
}
