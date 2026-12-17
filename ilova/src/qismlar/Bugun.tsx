import { useEffect, useMemo, useRef, useState, type KeyboardEvent } from 'react'
import { yoshPaketiniYukla, type Soha } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { narsaliSahna, qahramonliSahna, type Sahna } from '../rasmlar'
import { bugungiOdat, bugungiTanlov } from '../tanlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { AfsonaBatafsil, KonikmaBatafsil, MashgulotBatafsil, OdatBolagi } from './Batafsil'
import { OngStrelka } from './Belgilar'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { Rasm } from './Rasm'

type VaraqTuri = 'nima' | 'sinab' | 'xavotir'

interface Varaq {
  tur: VaraqTuri
  yorliq: string
  matn: string
  izoh: string
  sahna: Sahna
}

/**
 * «Bugun» ekrani: kuniga bitta karta, uch varaq (CLAUDE.md). Varaqlar barmoq bilan
 * suriladi (brauzerning oʻz aylantirishi, scroll-snap) yoki sariq tugma bilan almashadi.
 */
export function Bugun({ sohaniBildir }: { sohaniBildir(soha: Soha | null): void }) {
  const { til, t } = useTil()
  const { nuqta, kun, chip, xabarBer, profilniOch } = useIlova()
  const { qiymat: paket, xato, qayta } = useYuklash(() => yoshPaketiniYukla(til, nuqta), `${til}/${nuqta}`)
  const tanlov = useMemo(() => (paket ? bugungiTanlov(paket, kun) : null), [paket, kun])
  const [faol, setFaol] = useState(0)
  const [batafsil, setBatafsil] = useState<VaraqTuri | 'odat' | null>(null)
  const odat = useMemo(() => (paket && tanlov ? bugungiOdat(paket, kun, tanlov.mashgulot) : null), [paket, tanlov, kun])
  const lenta = useRef<HTMLDivElement>(null)

  const soha = tanlov?.soha ?? null
  useEffect(() => {
    sohaniBildir(soha)
    return () => sohaniBildir(null)
  }, [soha, sohaniBildir])

  const varaqlar = useMemo<Varaq[]>(() => {
    if (!paket || !tanlov) return []
    const karta = paket.sohalar[tanlov.soha]
    const mashgulot = paket.mashgulotlar[tanlov.mashgulot]
    const afsona = paket.afsonalar[tanlov.afsona]
    const sohaNomi = t(`soha.${tanlov.soha}`)
    const tavsiya = tanlov.soha === 'muhit'
    return [
      {
        tur: 'nima',
        yorliq: t(tavsiya ? 'bugun.muhim' : 'bugun.nima_bolyapti'),
        matn: karta.konikmalar[tanlov.konikma].matn,
        izoh: t(tavsiya ? 'bugun.izoh_tavsiya' : 'bugun.izoh_odatiy', { soha: sohaNomi }),
        sahna: qahramonliSahna(tanlov.soha),
      },
      {
        tur: 'sinab',
        yorliq: t('bugun.sinab_koring'),
        matn: mashgulot.matn,
        izoh: t('bugun.izoh_daqiqa', { n: mashgulot.daqiqa }),
        sahna: narsaliSahna(mashgulot.rasm),
      },
      {
        tur: 'xavotir',
        yorliq: t('bugun.xavotir_olmang'),
        matn: afsona.matn,
        izoh: afsona.manba_qisqa ? t('bugun.izoh_manba', { nom: afsona.manba_qisqa }) : t('bugun.izoh_tadqiqot'),
        sahna: narsaliSahna(afsona.rasm),
      },
    ]
  }, [paket, tanlov, t])

  if (xato) return <main className="bugun"><YuklashXatosi qayta={qayta} /></main>
  if (!paket || !tanlov) return <main className="bugun"><Yuklanmoqda /></main>

  const soni = varaqlar.length
  const oxirgi = faol === soni - 1
  const karta = paket.sohalar[tanlov.soha]

  function borish(i: number) {
    const el = lenta.current
    if (!el) return
    const tinch = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    el.scrollTo({ left: i * el.clientWidth, behavior: tinch ? 'auto' : 'smooth' })
  }

  function aylantirilganda() {
    const el = lenta.current
    if (!el || el.clientWidth === 0) return
    const i = Math.min(soni - 1, Math.max(0, Math.round(el.scrollLeft / el.clientWidth)))
    if (i !== faol) {
      setFaol(i)
      telegram.titra('tanlov')
    }
  }

  function tugmaBosilganda(e: KeyboardEvent<HTMLDivElement>) {
    if (e.key === 'ArrowRight') {
      e.preventDefault()
      borish(Math.min(soni - 1, faol + 1))
    } else if (e.key === 'ArrowLeft') {
      e.preventDefault()
      borish(Math.max(0, faol - 1))
    }
  }

  return (
    <main className="bugun">
      <header className="bugun-tepa">
        <div className="chiziqlar" aria-hidden="true">
          {varaqlar.map((v, i) => (
            <span key={v.tur} className={i <= faol ? 'chiziq toliq' : 'chiziq'} />
          ))}
        </div>
        <div className="tepa-qator">
          <button type="button" className="chip" onClick={profilniOch} aria-label={`${chip}. ${t('yosh.profil')}`}>
            {chip}
          </button>
          {karta.holat === 'qoralama' && (
            <button type="button" className="qoralama" onClick={() => xabarBer(t('qoralama.izoh'))}>
              {t('qoralama.nom')}
            </button>
          )}
          <span className="hisob">
            <span className="yashirin">{t('bugun.hisob')} </span>
            {faol + 1}/{soni}
          </span>
        </div>
      </header>

      <div
        ref={lenta}
        className="varaqlar"
        onScroll={aylantirilganda}
        onKeyDown={tugmaBosilganda}
        tabIndex={0}
        role="region"
        aria-roledescription="karusel"
        aria-label={t('bugun.karta')}
      >
        {varaqlar.map((v, i) => (
          <section
            key={v.tur}
            className="varaq"
            aria-roledescription="varaq"
            aria-label={t('bugun.varaq', { n: i + 1, jami: soni })}
            aria-hidden={i !== faol}
          >
            <div className="rasm-joyi">
              <div className="sahna">
                <Rasm sahna={v.sahna} />
              </div>
            </div>
            <div className="matn-blok">
              <span className="yorliq">{v.yorliq}</span>
              <p className="jumla">{v.matn}</p>
              <p className="izoh">{v.izoh}</p>
            </div>
          </section>
        ))}
      </div>

      <div className="amallar">
        <button type="button" className="batafsil" onClick={() => setBatafsil(varaqlar[faol].tur)}>
          {t('umumiy.batafsil')}
        </button>
        <button
          type="button"
          className="keyingi"
          aria-label={oxirgi ? t('bugun.boshiga') : t('bugun.keyingi')}
          onClick={() => {
            telegram.titra('yengil')
            borish(oxirgi ? 0 : faol + 1)
          }}
        >
          <OngStrelka />
        </button>
      </div>

      {batafsil === 'nima' && (
        <KonikmaBatafsil paket={paket} soha={tanlov.soha} indeks={tanlov.konikma} yopish={() => setBatafsil(null)} />
      )}
      {batafsil === 'sinab' && (
        <MashgulotBatafsil
          paket={paket}
          id={tanlov.mashgulot}
          soha={tanlov.soha}
          yopish={() => setBatafsil(null)}
          qoshimcha={odat && <OdatBolagi odat={odat} paket={paket} ochish={() => setBatafsil('odat')} />}
        />
      )}
      {batafsil === 'odat' && odat && (
        <MashgulotBatafsil paket={paket} id={odat.mashgulot} soha={tanlov.soha} yopish={() => setBatafsil('sinab')} />
      )}
      {batafsil === 'xavotir' && (
        <AfsonaBatafsil paket={paket} id={tanlov.afsona} soha={tanlov.soha} yopish={() => setBatafsil(null)} />
      )}
    </main>
  )
}
