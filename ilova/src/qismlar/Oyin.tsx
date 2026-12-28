import { useMemo, useState } from 'react'
import { oyinPaketiniYukla, yoshPaketiniYukla } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { qadamKaliti } from '../rasmlar'
import { bugungiTanlov, kunlikOyinlar } from '../tanlash'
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
 * «Oʻyin» ekrani (TZ 5.9): kuniga bitta oʻyin, bazadagi mashgʻulotlardan. Tepada qadam rasmi,
 * ostida qadamlar: bosilgan qadamning rasmi koʻrinadi. «Oʻynaymiz» qadamma-qadam rejimni ochadi,
 * dumaloq tugma shu kunning navbatidagi keyingi oʻyinni koʻrsatadi. Ball, seriya va «bajardim»
 * yoʻq (CLAUDE.md).
 */
export function Oyin() {
  const { til, t } = useTil()
  const { oylar, nuqta, kun, xabarBer } = useIlova()
  const oyinlar = useYuklash(() => oyinPaketiniYukla(til), `oyin/${til}`)
  // «Bugun» ekranidagi mashgʻulot shu kuni bu yerda birinchi boʻlib chiqmasin.
  const yosh = useYuklash(() => yoshPaketiniYukla(til, nuqta), `${til}/${nuqta}`)
  const [tartib, setTartib] = useState(0)
  const [qadam, setQadam] = useState<number | null>(null)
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
  const vaqt = [t('bugun.izoh_daqiqa', { n: oyin.daqiqa }), ...(oyin.milliy ? [t('bat.milliy')] : [])].join(' · ')
  // Boshida oʻrtadagi qadam: oʻyinning eng koʻrinarli lahzasi.
  const tanlangan = qadam ?? Math.floor(oyin.qadamlar.length / 2)
  const rasm = qadamKaliti(oyin.id, tanlangan) ?? (oyin.rasm ? `narsa:${oyin.rasm}` : undefined)

  return (
    <main className="bosh oyin">
      <section className="osmon osmon-past" aria-label={t(tartib === 0 ? 'oyin.bugungi' : 'oyin.boshqa')}>
        <Doiralar kalit={rasm} />
        <KattaRasm key={`${oyin.id}.${tanlangan}`} kalit={rasm} />
        <header className="osmon-tepa oyin-tepa">
          <h2 className="bolim-nomi">{t(tartib === 0 ? 'oyin.bugungi' : 'oyin.boshqa')}</h2>
          {navbat.length > 1 && (
            <button
              type="button"
              className="doira-tugma doira-oq"
              aria-label={t('oyin.boshqasi')}
              onClick={() => {
                telegram.titra('tanlov')
                setQadam(null)
                setTartib((n) => n + 1)
              }}
            >
              <AylanBelgisi />
            </button>
          )}
        </header>
      </section>

      <div className="oq-varaq">
        <h1 className={oyin.nomi.length > 34 ? 'oyin-nomi oyin-nomi-uzun' : 'oyin-nomi'} aria-live="polite">
          {oyin.nomi}
        </h1>
        <p className="oyin-vaqt">
          {vaqt}. {oyin.materiallar.length > 0 ? `${t('bat.kerak')}: ${oyin.materiallar.map(qisqaNarsa).join(', ')}.` : t('oyin.materialsiz')}
        </p>
        <div className="izoh-qator">
          {qoralama && (
            <button type="button" className="qoralama" onClick={() => xabarBer(t('qoralama.izoh'))}>
              {t('qoralama.nom')}
            </button>
          )}
          <button type="button" className="matn-tugma izoh-batafsil" onClick={() => setOchiq('batafsil')}>
            {t('umumiy.batafsil')}
          </button>
        </div>
        <ol className="oyin-qadamlar">
          {oyin.qadamlar.map((x, n) => (
            <li key={n}>
              <button
                type="button"
                className="oyin-qadam"
                aria-pressed={n === tanlangan}
                onClick={() => {
                  if (n !== tanlangan) telegram.titra('tanlov')
                  setQadam(n)
                }}
              >
                <span className="qadam-raqam">{n + 1}</span>
                <span>{x}</span>
              </button>
            </li>
          ))}
        </ol>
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
