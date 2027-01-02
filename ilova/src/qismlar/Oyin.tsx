import { useMemo, useState } from 'react'
import { oyinPaketiniYukla, yoshPaketiniYukla } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { qadamRasmi } from '../rasmlar'
import { bugungiTanlovlar, kunlikOyinlar } from '../tanlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { MashgulotVaraqasi } from './Batafsil'
import { AylanBelgisi } from './Belgilar'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { Doiralar, KattaRasm } from './KattaRasm'
import { OyinRejimi } from './OyinRejimi'

/** «Ogʻzi keng idish (masalan, butilka)» → «ogʻzi keng idish»: qator ichida qisqa, toʻliq nomi Batafsilda. */
function qisqaNarsa(nom: string): string {
  const qisqa = nom.replace(/\s*\([^)]*\)/g, '')
  return /^\p{Lu}[\p{Ll}ʻʼ]/u.test(qisqa) ? qisqa.charAt(0).toLowerCase() + qisqa.slice(1) : qisqa
}

/**
 * «Oʻyin» ekrani (TZ 5.9): kuniga bitta oʻyin, bazadagi mashgʻulotlardan. Tepada qadamlar kichik
 * rasmli kartalarda, ostidagi kartada bosilgan qadamning harakatli rasmi va jumlasi. «Oʻynaymiz»
 * qadamma-qadam rejimni ochadi, dumaloq tugma shu kunning navbatidagi keyingi oʻyinni koʻrsatadi.
 * Ball, seriya va «bajardim» yoʻq (CLAUDE.md).
 */
export function Oyin() {
  const { til, t } = useTil()
  const { tugilgan, nuqta, kun, xabarBer } = useIlova()
  const oyinlar = useYuklash(() => oyinPaketiniYukla(til), `oyin/${til}`)
  // «Bugun» ekranidagi mashgʻulot shu kuni bu yerda birinchi boʻlib chiqmasin.
  const yosh = useYuklash(() => yoshPaketiniYukla(til, nuqta), `${til}/${nuqta}`)
  const [tartib, setTartib] = useState(0)
  const [qadam, setQadam] = useState(0)
  const [ochiq, setOchiq] = useState<'rejim' | 'batafsil' | null>(null)

  const yoshTayyor = yosh.qiymat !== null || yosh.xato
  const navbat = useMemo(() => {
    if (!oyinlar.qiymat || !yoshTayyor) return null
    let bugunda: string[] = []
    if (yosh.qiymat) {
      try {
        bugunda = bugungiTanlovlar(yosh.qiymat, kun).map((x) => x.mashgulot)
      } catch {
        bugunda = []
      }
    }
    return kunlikOyinlar(oyinlar.qiymat, tugilgan, kun, bugunda)
  }, [oyinlar.qiymat, yosh.qiymat, yoshTayyor, tugilgan, kun])

  const oyin = navbat && navbat.length > 0 ? navbat[tartib % navbat.length] : null

  if (oyinlar.xato) return <main className="sahifa"><YuklashXatosi qayta={oyinlar.qayta} /></main>
  if (!oyinlar.qiymat || !navbat) return <main className="sahifa"><Yuklanmoqda /></main>
  if (!oyin) {
    return (
      <main className="sahifa">
        <div className="holat-ekran" role="status">
          <p className="holat-izoh">{t('oyin.yoq')}</p>
        </div>
      </main>
    )
  }

  const qoralama = oyinlar.qiymat.holat === 'qoralama'
  const kerak = oyin.materiallar.length > 0 ? oyin.materiallar.map(qisqaNarsa).join(', ') : t('oyin.materialsiz')

  return (
    <main className="sahifa oyin">
      <header className="kapsula-tepa">
        <h2 className="kapsula-nom">{t(tartib === 0 ? 'oyin.bugungi' : 'oyin.boshqa')}</h2>
        {qoralama && (
          <button type="button" className="qoralama" onClick={() => xabarBer(t('qoralama.izoh'))}>
            {t('qoralama.nom')}
          </button>
        )}
        {navbat.length > 1 && (
          <button
            type="button"
            className="doira-tugma"
            aria-label={t('oyin.boshqasi')}
            onClick={() => {
              telegram.titra('tanlov')
              setQadam(0)
              setTartib((n) => n + 1)
            }}
          >
            <AylanBelgisi />
          </button>
        )}
      </header>

      <div className="oyin-bosh">
        <h1 className={oyin.nomi.length > 34 ? 'oyin-nomi oyin-nomi-uzun' : 'oyin-nomi'} aria-live="polite">
          {oyin.nomi}
        </h1>
        <p className="oyin-maqsad">
          {oyin.milliy && `${t('bat.milliy')}. `}
          {oyin.maqsad}
        </p>
      </div>

      <div className="qadam-kartalar" role="group" aria-label={t('bat.qadamlar')}>
        {oyin.qadamlar.map((_, n) => (
          <button
            key={`${oyin.id}.${n}`}
            type="button"
            className="qadam-karta"
            aria-pressed={n === qadam}
            onClick={() => {
              if (n !== qadam) telegram.titra('tanlov')
              setQadam(n)
            }}
          >
            <KattaRasm kalit={qadamRasmi(oyin, n)} yaqin tinch />
            <span>{t('oyin.qadam', { n: n + 1 })}</span>
          </button>
        ))}
      </div>

      <section className="karta oyin-karta">
        <dl className="oyin-malumot">
          <div>
            <dt>{t('oyin.vaqt')}</dt>
            <dd>{t('bugun.izoh_daqiqa', { n: oyin.daqiqa })}</dd>
          </div>
          <div>
            <dt>{t('bat.kerak')}</dt>
            <dd>{kerak}</dd>
          </div>
        </dl>
        <div className="oyin-rasm">
          <Doiralar />
          <KattaRasm key={`${oyin.id}.${qadam}`} kalit={qadamRasmi(oyin, qadam)} yaqin />
        </div>
        {/* Hamma qadam bir katakda ustma-ust: qadam almashganda tugma sakramaydi. */}
        <div className="jumlalar oyin-gaplar" aria-live="polite">
          {oyin.qadamlar.map((x, n) => (
            <p key={n} className={x.length > 70 ? 'jumla-joyi oyin-gap oyin-gap-uzun' : 'jumla-joyi oyin-gap'} aria-hidden={n !== qadam}>
              {x}
            </p>
          ))}
        </div>
        <div className="oyin-amal">
          <button
            type="button"
            className="asosiy-tugma"
            onClick={() => {
              telegram.titra('yengil')
              setOchiq('rejim')
            }}
          >
            {t('oyin.boshlash')}
          </button>
        </div>
        <button type="button" className="matn-tugma oyin-batafsil" onClick={() => setOchiq('batafsil')}>
          {t('umumiy.batafsil')}
        </button>
      </section>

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
