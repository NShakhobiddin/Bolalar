import { useEffect, useMemo, useState } from 'react'
import { oyinPaketiniYukla, yoshPaketiniYukla, type Soha } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { narsaliSahna } from '../rasmlar'
import { bugungiTanlov, kunlikOyinlar } from '../tanlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { MashgulotVaraqasi } from './Batafsil'
import { OngStrelka } from './Belgilar'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { OyinRejimi } from './OyinRejimi'
import { Rasm } from './Rasm'

/**
 * «Oʻyin» ekrani (TZ 5.9): kuniga bitta oʻyin, bazadagi mashgʻulotlardan.
 * «Oʻynaymiz» qadamma-qadam rejimni ochadi, «Boshqasi» shu kunning navbatidagi
 * keyingi oʻyinni koʻrsatadi. Ball, seriya va «bajardim» yoʻq (CLAUDE.md).
 */
export function Oyin({ sohaniBildir }: { sohaniBildir(soha: Soha | null): void }) {
  const { til, t } = useTil()
  const { oylar, nuqta, kun, chip, xabarBer, profilniOch } = useIlova()
  const oyinlar = useYuklash(() => oyinPaketiniYukla(til), `oyin/${til}`)
  // «Bugun» ekranidagi mashgʻulot shu kuni bu yerda birinchi boʻlib chiqmasin.
  const yosh = useYuklash(() => yoshPaketiniYukla(til, nuqta), `${til}/${nuqta}`)
  const [tartib, setTartib] = useState(0)
  const [ochiq, setOchiq] = useState<'rejim' | 'batafsil' | null>(null)

  const yoshTayyor = yosh.qiymat !== null || yosh.xato
  const navbat = useMemo(() => {
    if (!oyinlar.qiymat || !yoshTayyor) return null
    let chetla: string | undefined
    if (yosh.qiymat) {
      try {
        chetla = bugungiTanlov(yosh.qiymat, kun).mashgulot
      } catch {
        chetla = undefined
      }
    }
    return kunlikOyinlar(oyinlar.qiymat, oylar, kun, chetla)
  }, [oyinlar.qiymat, yosh.qiymat, yoshTayyor, oylar, kun])

  const oyin = navbat && navbat.length > 0 ? navbat[tartib % navbat.length] : null
  const soha = oyin?.soha ?? null
  useEffect(() => {
    sohaniBildir(soha)
    return () => sohaniBildir(null)
  }, [soha, sohaniBildir])

  if (oyinlar.xato) return <main className="bugun"><YuklashXatosi qayta={oyinlar.qayta} /></main>
  if (!oyinlar.qiymat || !navbat) return <main className="bugun"><Yuklanmoqda /></main>
  if (!oyin) {
    return (
      <main className="bugun">
        <div className="holat-ekran" role="status">
          <p className="holat-izoh">{t('oyin.yoq')}</p>
        </div>
      </main>
    )
  }

  const qoralama = oyinlar.qiymat.holat === 'qoralama'
  const izoh = [t('bugun.izoh_daqiqa', { n: oyin.daqiqa }), ...(oyin.milliy ? [t('bat.milliy')] : [])].join(' · ')

  return (
    <main className="bugun">
      <header className="bugun-tepa">
        <div className="tepa-qator oyin-tepa">
          <button type="button" className="chip" onClick={profilniOch} aria-label={`${chip}. ${t('yosh.profil')}`}>
            {chip}
          </button>
          {qoralama && (
            <button type="button" className="qoralama" onClick={() => xabarBer(t('qoralama.izoh'))}>
              {t('qoralama.nom')}
            </button>
          )}
        </div>
      </header>

      <section className="varaq oyin-varaq" aria-labelledby="oyin-nomi">
        <div className="rasm-joyi">
          <div className="sahna">
            <Rasm sahna={narsaliSahna(oyin.rasm)} />
          </div>
        </div>
        <div className="matn-blok">
          <span className="yorliq">{tartib === 0 ? t('oyin.bugungi') : t('oyin.boshqa')}</span>
          <h1 className="oyin-nomi" id="oyin-nomi">
            {oyin.nomi}
          </h1>
          <p className="jumla">{oyin.matn}</p>
          <p className="izoh">{izoh}</p>
        </div>
      </section>

      <div className="amallar oyin-amallar">
        <div className="oyin-havolalar">
          <button type="button" className="batafsil" onClick={() => setOchiq('batafsil')}>
            {t('umumiy.batafsil')}
          </button>
          {navbat.length > 1 && (
            <button
              type="button"
              className="batafsil"
              onClick={() => {
                telegram.titra('tanlov')
                setTartib((n) => n + 1)
              }}
            >
              {t('oyin.boshqasi')}
            </button>
          )}
        </div>
        <button
          type="button"
          className="asosiy-tugma oyin-boshla"
          onClick={() => {
            telegram.titra('yengil')
            setOchiq('rejim')
          }}
        >
          {t('oyin.boshlash')}
          <OngStrelka size={22} />
        </button>
      </div>

      {ochiq === 'rejim' && <OyinRejimi oyin={oyin} yopish={() => setOchiq(null)} />}
      {ochiq === 'batafsil' && (
        <MashgulotVaraqasi
          m={oyin}
          manbalar={oyinlar.qiymat.manbalar}
          joy={`oyin: ${oyin.id}`}
          qoralama={qoralama}
          yopish={() => setOchiq(null)}
        />
      )}
    </main>
  )
}
