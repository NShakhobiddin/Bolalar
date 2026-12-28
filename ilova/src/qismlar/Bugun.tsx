import { useMemo, useRef, useState, type KeyboardEvent, type TouchEvent } from 'react'
import {
  oyinPaketiniYukla,
  SOHALAR,
  yoshNomi,
  yoshPaketiniYukla,
  YONALISHLAR,
  type Konikma,
  type Soha,
  type Yonalish,
  type YoshPaketi,
} from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { BAGRIDA, POLAPON, qadamKaliti, QUCHOQ } from '../rasmlar'
import { bugungiOdat, bugungiTanlov, kunlikOyinlar } from '../tanlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { kunQismi } from '../yosh'
import { AfsonaBatafsil, KonikmaBatafsil, MashgulotBatafsil, OdatBolagi, YonalishVaraqasi } from './Batafsil'
import { OngStrelka, PleyBelgisi, QongiroqBelgisi, YonalishBelgisi } from './Belgilar'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { IsmYosh } from './IsmYosh'
import { BolaYuzi, Doiralar, KattaRasm } from './KattaRasm'
import { OyinRejimi } from './OyinRejimi'

type VaraqTuri = 'nima' | 'sinab' | 'xavotir'

interface Varaq {
  tur: VaraqTuri
  nom: string
  matn: string
  izoh: string
  rasm: string | undefined
}

/** Ustma-ust ochiladigan oynalar: yopilganda `orqaga` dagisi qayta ochiladi. */
type Oyna =
  | { tur: 'sinab' | 'xavotir' | 'odat' | 'rejim' }
  | { tur: 'konikma'; soha: Soha; indeks: number; orqaga?: Yonalish }
  | { tur: 'yonalish'; yonalish: Yonalish }

/** Barmoq shuncha px yonga surilsa, varaq almashadi. */
const SURISH = 48

/** Jumla uzunligiga qarab shrift: 15 soʻzgacha jumla uch-toʻrt qatorga sigʻsin. */
function jumlaOlchami(matn: string): string {
  if (matn.length <= 62) return 'jumla'
  return matn.length <= 96 ? 'jumla jumla-orta' : 'jumla jumla-uzun'
}

/** Shu yosh bosqichining nomi va ostidagi koʻnikma (kontent/<til>/bosqichlar.json). */
function bosqichniTop(paket: YoshPaketi): { soha: Soha; indeks: number; k: Konikma } | null {
  for (const soha of SOHALAR) {
    const indeks = paket.sohalar[soha].konikmalar.findIndex((k) => k.bosqich)
    if (indeks >= 0) return { soha, indeks, k: paket.sohalar[soha].konikmalar[indeks] }
  }
  return null
}

/**
 * «Bugun» — bosh ekran («Hikoya», docs/qarorlar.md). Tepada bugungi kartaning uch varagʻi:
 * katta rasm barmoq bilan suriladi (brauzerning oʻz aylantirishi, scroll-snap), ostidagi oq
 * varaqda bitta jumla. Pastga surilsa: bugungi oʻyin, kun hisobi, bosqich va toʻrt yoʻnalish.
 */
export function Bugun({ oyingaOt }: { oyingaOt(): void }) {
  const { til, t } = useTil()
  const { nuqta, oylar, kun, marra, xabarBer, profilniOch } = useIlova()
  const { qiymat: paket, xato, qayta } = useYuklash(() => yoshPaketiniYukla(til, nuqta), `${til}/${nuqta}`)
  const oyinlar = useYuklash(() => oyinPaketiniYukla(til), `oyin/${til}`)
  const tanlov = useMemo(() => (paket ? bugungiTanlov(paket, kun) : null), [paket, kun])
  const [faol, setFaol] = useState(0)
  const [oyna, setOyna] = useState<Oyna | null>(null)
  const odat = useMemo(() => (paket && tanlov ? bugungiOdat(paket, kun, tanlov.mashgulot) : null), [paket, tanlov, kun])
  const oyin = useMemo(
    () => (oyinlar.qiymat && tanlov ? kunlikOyinlar(oyinlar.qiymat, oylar, kun, tanlov.mashgulot)[0] : undefined),
    [oyinlar.qiymat, tanlov, oylar, kun],
  )
  const lenta = useRef<HTMLDivElement>(null)
  const barmoq = useRef<{ x: number; y: number } | null>(null)

  const varaqlar = useMemo<Varaq[]>(() => {
    if (!paket || !tanlov) return []
    const k = paket.sohalar[tanlov.soha].konikmalar[tanlov.konikma]
    const mashgulot = paket.mashgulotlar[tanlov.mashgulot]
    const afsona = paket.afsonalar[tanlov.afsona]
    const tavsiya = tanlov.soha === 'muhit'
    return [
      {
        tur: 'nima',
        nom: t(tavsiya ? 'bugun.q_muhim' : 'bugun.q_nima'),
        matn: k.matn,
        izoh: tavsiya
          ? t('bugun.izoh_tavsiya')
          : t('bugun.izoh_odatiy', { soha: t(k.yonalish ? `yonalish.${k.yonalish}` : `soha.${tanlov.soha}`) }),
        rasm: k.bosh,
      },
      {
        tur: 'sinab',
        nom: t('bugun.q_sinab'),
        matn: mashgulot.matn,
        izoh: t('bugun.izoh_daqiqa', { n: mashgulot.daqiqa }),
        // Oʻyinda oʻrta qadam (eng koʻrinarli lahza), kundalik ishda kontent/bosh-rasmlar.json.
        rasm: qadamKaliti(tanlov.mashgulot, Math.floor(mashgulot.qadamlar.length / 2)) ?? mashgulot.bosh,
      },
      {
        tur: 'xavotir',
        nom: t('bugun.q_xavotir'),
        matn: afsona.matn,
        izoh: afsona.manba_qisqa ? t('bugun.izoh_manba', { nom: afsona.manba_qisqa }) : t('bugun.izoh_tadqiqot'),
        // Bir kunda ikki varaqda bitta quchoq rasmi turmasin.
        rasm: afsona.bosh === QUCHOQ && k.bosh === QUCHOQ ? BAGRIDA : afsona.bosh,
      },
    ]
  }, [paket, tanlov, t])
  const bosqich = useMemo(() => (paket ? bosqichniTop(paket) : null), [paket])

  if (xato) return <main className="sahifa"><YuklashXatosi qayta={qayta} /></main>
  if (!paket || !tanlov) return <main className="sahifa"><Yuklanmoqda /></main>

  const soni = varaqlar.length
  const oxirgi = faol === soni - 1
  const qoralama = paket.sohalar[tanlov.soha].holat === 'qoralama'
  // «Termometrni tayyor tuting» kabi kundalik ish oʻyin emas: unda faqat «Batafsil».
  const oyinmi = qadamKaliti(tanlov.mashgulot, 0) != null

  function borish(i: number) {
    const el = lenta.current
    if (!el || i < 0 || i >= soni) return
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

  function tugmaBosilganda(e: KeyboardEvent<HTMLElement>) {
    const qadam = { ArrowRight: 1, ArrowLeft: -1 }[e.key]
    if (!qadam) return
    e.preventDefault()
    borish(faol + qadam)
  }

  /** Rasm oʻzi suriladi; jumla ustida ham xuddi shu harakat ishlasin. */
  function barmoqKotarildi(e: TouchEvent) {
    const boshi = barmoq.current
    barmoq.current = null
    if (!boshi) return
    const dx = e.changedTouches[0].clientX - boshi.x
    const dy = e.changedTouches[0].clientY - boshi.y
    if (Math.abs(dx) > SURISH && Math.abs(dx) > 2 * Math.abs(dy)) borish(faol + (dx < 0 ? 1 : -1))
  }

  const konikmaniOch = () => setOyna({ tur: 'konikma', soha: tanlov.soha, indeks: tanlov.konikma })
  const yopish = () => setOyna(null)
  const v = varaqlar[faol]

  return (
    <main className="bosh">
      <section className="osmon" aria-label={t('bugun.karta')} onKeyDown={tugmaBosilganda}>
        <Doiralar kalit={v.rasm} />
        <div ref={lenta} className="lenta" onScroll={aylantirilganda} tabIndex={-1} aria-hidden="true">
          {varaqlar.map((x) => (
            <div key={x.tur} className="lenta-rasm">
              <KattaRasm kalit={x.rasm} />
            </div>
          ))}
        </div>

        <header className="osmon-tepa">
          <div className="kapsula-tepa">
            <button type="button" className="kim" onClick={() => profilniOch()}>
              <span className="kim-yuz">
                <BolaYuzi />
              </span>
              <span className="kim-matn">
                <span className="kim-salom">{t(`salom.${kunQismi()}`)}</span>
                <span className="kim-ism">
                  <IsmYosh />
                </span>
              </span>
              <span className="yashirin">. {t('yosh.profil')}</span>
            </button>
            <button
              type="button"
              className="doira-tugma"
              onClick={() => profilniOch('eslatma')}
              aria-label={t('profil.eslatma')}
            >
              <QongiroqBelgisi />
            </button>
          </div>
          <div className="boliklar">
            {varaqlar.map((x, i) => (
              <button
                key={x.tur}
                type="button"
                className="bolik"
                aria-current={i === faol ? 'true' : undefined}
                onClick={() => borish(i)}
              >
                {x.nom}
              </button>
            ))}
          </div>
        </header>
      </section>

      <div className="oq-varaq">
        <section
          aria-label={t('bugun.varaq', { n: faol + 1, jami: soni })}
          onTouchStart={(e) => (barmoq.current = { x: e.touches[0].clientX, y: e.touches[0].clientY })}
          onTouchEnd={barmoqKotarildi}
        >
          {/* Uch jumla bir katakda ustma-ust: varaq almashganda ostidagi qismlar sakramaydi. */}
          <div className="jumlalar" aria-live="polite">
            {varaqlar.map((x, i) => (
              <h1 key={x.tur} className={jumlaOlchami(x.matn)} aria-hidden={i !== faol}>
                {x.matn}
              </h1>
            ))}
          </div>
          <div className="izoh-qator">
            <p className="izoh">{v.izoh}</p>
            {qoralama && (
              <button type="button" className="qoralama" onClick={() => xabarBer(t('qoralama.izoh'))}>
                {t('qoralama.nom')}
              </button>
            )}
            {v.tur === 'sinab' && oyinmi && (
              <button type="button" className="matn-tugma izoh-batafsil" onClick={() => setOyna({ tur: 'sinab' })}>
                {t('umumiy.batafsil')}
              </button>
            )}
          </div>
          <div className="bosh-amallar">
            <button
              type="button"
              className="asosiy-tugma"
              onClick={() => {
                telegram.titra('yengil')
                if (v.tur === 'nima') konikmaniOch()
                else if (v.tur === 'xavotir') setOyna({ tur: 'xavotir' })
                else setOyna({ tur: oyinmi ? 'rejim' : 'sinab' })
              }}
            >
              {t(v.tur === 'sinab' && oyinmi ? 'oyin.boshlash' : 'umumiy.batafsil')}
            </button>
            <button
              type="button"
              className="keyingi"
              aria-label={t(oxirgi ? 'bugun.boshiga' : 'bugun.keyingi')}
              onClick={() => {
                telegram.titra('yengil')
                borish(oxirgi ? 0 : faol + 1)
              }}
            >
              <OngStrelka />
            </button>
          </div>
        </section>

        <div className="plitalar">
          <button type="button" className="plita plita-oyin" onClick={oyingaOt}>
            <span className="plita-son">{oyin && t('bugun.izoh_daqiqa', { n: oyin.daqiqa })}</span>
            <span className="plita-pley">
              <PleyBelgisi />
            </span>
            <span className="plita-nom">{t('oyin.bugungi')}</span>
            <span className="plita-matn">{oyin?.nomi}</span>
          </button>
          <div className="plita">
            <p className="plita-son">{t('bugun.hayot', { n: kun + 1 })}</p>
            <span className="olchov" aria-hidden="true">
              <span style={{ width: `${Math.round(marra.ulush * 100)}%` }} />
            </span>
            <p className="plita-nom">
              {marra.oy % 12 === 0
                ? t('bugun.marra_yosh', { m: marra.oy / 12, n: marra.qoldi })
                : t('bugun.marra_oy', { m: marra.oy, n: marra.qoldi })}
            </p>
          </div>
        </div>

        {bosqich && (
          <button
            type="button"
            className="bosqich"
            onClick={() => setOyna({ tur: 'konikma', soha: bosqich.soha, indeks: bosqich.indeks })}
          >
            <span className="bosqich-nom">{bosqich.k.bosqich}</span>
            <span className="bosqich-matn">{bosqich.k.matn}</span>
            <span className="bosqich-batafsil">
              {t('umumiy.batafsil')} <OngStrelka size={18} />
            </span>
            <img src={POLAPON} alt="" className="bosqich-rasm" />
          </button>
        )}

        <h2 className="bolim-nomi">{t('bugun.yonalishlar')}</h2>
        <ul className="yonalishlar">
          {YONALISHLAR.map((y) => (
            <li key={y}>
              <button type="button" className={`yonalish rang-${y}`} onClick={() => setOyna({ tur: 'yonalish', yonalish: y })}>
                <span className="yonalish-doira">
                  <YonalishBelgisi kalit={y} size={30} />
                </span>
                {t(`yonalish.${y}`)}
              </button>
            </li>
          ))}
        </ul>

        {qoralama && (
          <p className="eslatma-yozuv bosh-eslatma">
            {t('qoralama.izoh')}.
          </p>
        )}
      </div>

      {oyna?.tur === 'konikma' && (
        <KonikmaBatafsil
          paket={paket}
          soha={oyna.soha}
          indeks={oyna.indeks}
          yopish={() => setOyna(oyna.orqaga ? { tur: 'yonalish', yonalish: oyna.orqaga } : null)}
        />
      )}
      {oyna?.tur === 'yonalish' && (
        <YonalishVaraqasi
          paket={paket}
          yonalish={oyna.yonalish}
          yosh={yoshNomi(nuqta, til)}
          ochish={(soha, indeks) => setOyna({ tur: 'konikma', soha, indeks, orqaga: oyna.yonalish })}
          yopish={yopish}
        />
      )}
      {oyna?.tur === 'rejim' && (
        <OyinRejimi oyin={{ id: tanlov.mashgulot, ...paket.mashgulotlar[tanlov.mashgulot] }} yopish={yopish} />
      )}
      {oyna?.tur === 'sinab' && (
        <MashgulotBatafsil
          paket={paket}
          id={tanlov.mashgulot}
          soha={tanlov.soha}
          yopish={yopish}
          qoshimcha={odat && <OdatBolagi odat={odat} paket={paket} ochish={() => setOyna({ tur: 'odat' })} />}
        />
      )}
      {oyna?.tur === 'odat' && odat && (
        <MashgulotBatafsil paket={paket} id={odat.mashgulot} soha={tanlov.soha} yopish={() => setOyna({ tur: 'sinab' })} />
      )}
      {oyna?.tur === 'xavotir' && (
        <AfsonaBatafsil paket={paket} id={tanlov.afsona} soha={tanlov.soha} yopish={yopish} />
      )}
    </main>
  )
}
