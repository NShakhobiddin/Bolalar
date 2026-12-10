import { useEffect, useState } from 'react'
import { TILLAR, type Til } from '../kontent'
import { POLAPON, yolgizPolapon } from '../rasmlar'
import { saqlash } from '../saqlash'
import { telegram } from '../telegram'
import { tarjimaYarat, useTil } from '../til'
import { BolaShakli, type BolaMalumoti } from './BolaShakli'
import { KitobBelgisi, OngStrelka, QalqonBelgisi, ShifokorBelgisi } from './Belgilar'
import { Logo } from './Logo'
import { Rasm } from './Rasm'

interface Props {
  tayyor(m: BolaMalumoti): void
  tilTanla(til: Til): void
}

/** Birinchi ochilish: til, ogohlantirish (F2), keyin bola maʼlumoti (F3). */
export function Kirish({ tayyor, tilTanla }: Props) {
  const { t } = useTil()
  const tilSoraladi = TILLAR.length > 1
  const [qadam, setQadam] = useState<0 | 1 | 2>(tilSoraladi ? 0 : 1)

  useEffect(() => {
    if (qadam === 2) return telegram.orqaga(() => setQadam(1))
    if (qadam === 1 && tilSoraladi) return telegram.orqaga(() => setQadam(0))
  }, [qadam, tilSoraladi])

  if (qadam === 0) {
    return (
      <TilTanlash
        tanla={(kod) => {
          tilTanla(kod)
          setQadam(1)
        }}
      />
    )
  }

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

/**
 * Til tanlash: Telegram tili koʻpincha onaning oʻqiydigan tili emas (oʻzbekzabon
 * ona Telegramni ruscha yoki inglizcha ishlatishi mumkin), shuning uchun soʻraladi.
 * Har yozuv oʻz tilida: tanlashdan oldin qaysi tilni oʻqishi nomaʼlum.
 */
function TilTanlash({ tanla }: { tanla(til: Til): void }) {
  const lugatlar = TILLAR.map((kod) => ({ kod, t: tarjimaYarat(kod) }))
  return (
    <main className="kirish">
      <Logo tur="yozuv" />
      <div className="kirish-rasm">
        <div className="sahna">
          <Rasm sahna={yolgizPolapon()} />
        </div>
      </div>
      <h1 className="sarlavha til-sarlavha">
        {lugatlar.map(({ kod, t }) => (
          <span key={kod} lang={kod}>
            {t('kirish.til_tanlang')}
          </span>
        ))}
      </h1>
      <div className="til-tugmalar">
        {lugatlar.map(({ kod, t }) => (
          <button key={kod} type="button" lang={kod} className="til-tugma" onClick={() => tanla(kod)}>
            {t(`profil.til_${kod}`)}
            <OngStrelka size={24} />
          </button>
        ))}
      </div>
    </main>
  )
}
