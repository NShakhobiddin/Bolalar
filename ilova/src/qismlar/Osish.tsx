import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import {
  olchamPaketiniYukla,
  SAVOL_SOHALARI,
  YOSHLAR,
  yoshNomi,
  yoshPaketiniYukla,
  type SavolSohasi,
  type YoshPaketi,
} from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import {
  BOSH_JAVOBLAR,
  javobniQoy,
  joriySavollar,
  oldingiSavollar,
  osishHolati,
  qizilBelgilar,
  type Javob,
  type OsishJavoblari,
  type OsishSavoli,
} from '../osish-qoida'
import { POLAPON, QAHRAMONLAR, TUXUM } from '../rasmlar'
import { saqlash } from '../saqlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { bugunToshkent, ENG_KATTA_OY, olchamHaftasi, sanaMatni } from '../yosh'
import { KonikmaBatafsil } from './Batafsil'
import { HolatBelgisi } from './Holat'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { Olchamlar } from './Olchamlar'

/** «Oʻsish» ekrani: yosh bosqichlari yoʻli va hozirgi bosqichda «Ha / Hali yoʻq» savollari (TZ 5.5). */
export function Osish() {
  const { til, t } = useTil()
  const { profil, nuqta, oylar, kun } = useIlova()
  const [korilayotgan, setKorilayotgan] = useState(nuqta)
  const { qiymat, xato, qayta } = useYuklash(
    () => Promise.all([yoshPaketiniYukla(til, korilayotgan), olchamPaketiniYukla(til)]),
    `${til}/${korilayotgan}`,
  )
  const [paket, olcham] = qiymat ?? [null, null]
  const hozirgimi = korilayotgan === nuqta

  useEffect(() => setKorilayotgan(nuqta), [nuqta])

  return (
    <main className="sahifa osish">
      <header className="sahifa-tepa">
        <h1 className="sarlavha">
          {profil.ism ? t('osish.sarlavha_ism', { ism: profil.ism }) : t('osish.sarlavha')}
        </h1>
      </header>

      <Yol hozirgi={nuqta} tanlangan={korilayotgan} tanla={setKorilayotgan} />

      {xato && <YuklashXatosi qayta={qayta} />}
      {!xato && !paket && <Yuklanmoqda />}
      {olcham && (
        <Olchamlar
          paket={olcham}
          oy={hozirgimi ? oylar : korilayotgan}
          hafta={hozirgimi ? olchamHaftasi(oylar, kun) : null}
        />
      )}
      {paket && hozirgimi && <Tekshiruv key={`${til}/${nuqta}`} paket={paket} />}
      {paket && !hozirgimi && (
        <Korish paket={paket} otgan={korilayotgan < nuqta} qaytish={() => setKorilayotgan(nuqta)} />
      )}
    </main>
  )
}

/* ---------- Yoʻl ---------- */

const QADAM = 92
const CHET = 70
const BOYI = 178
const ORTA = 88
const TEBRANISH = 22

function nuqtaJoyi(i: number): { x: number; y: number } {
  return { x: CHET + i * QADAM, y: ORTA + (i % 2 === 0 ? TEBRANISH : -TEBRANISH) }
}

function Yol({ hozirgi, tanlangan, tanla }: { hozirgi: number; tanlangan: number; tanla(oy: number): void }) {
  const { t, til } = useTil()
  const lenta = useRef<HTMLDivElement>(null)
  // Yoʻl 5 yosh bosqichida tugaydi; 6 yoshdan oshgan bolada oʻz bosqichigacha (47-qaror).
  const oxirgi = Math.max(ENG_KATTA_OY, hozirgi)
  const yoshlar = useMemo(() => YOSHLAR.filter((y) => y.oy <= oxirgi), [oxirgi])
  const eni = CHET * 2 + (yoshlar.length - 1) * QADAM

  const chiziq = useMemo(() => {
    let d = ''
    yoshlar.forEach((_, i) => {
      const { x, y } = nuqtaJoyi(i)
      if (i === 0) d = `M${x} ${y}`
      else {
        const oldingi = nuqtaJoyi(i - 1)
        d += ` C${oldingi.x + QADAM / 2} ${oldingi.y} ${x - QADAM / 2} ${y} ${x} ${y}`
      }
    })
    return d
  }, [yoshlar])

  // Hozirgi bosqich ochilganda oʻrtada turadi.
  useLayoutEffect(() => {
    const el = lenta.current
    if (!el) return
    const i = Math.max(0, yoshlar.findIndex((y) => y.oy === hozirgi))
    el.scrollLeft = nuqtaJoyi(i).x - el.clientWidth / 2
  }, [hozirgi, yoshlar])

  return (
    <div className="yol" ref={lenta} role="group" aria-label={t('osish.yol')}>
      <div className="yol-ich" style={{ width: eni, height: BOYI }}>
        <svg className="yol-chiziq" width={eni} height={BOYI} aria-hidden="true" focusable="false">
          <path d={chiziq} />
        </svg>
        {yoshlar.map((y, i) => {
          const { x, y: tepa } = nuqtaJoyi(i)
          const hozir = y.oy === hozirgi
          const tur = hozir ? 'hozir' : y.oy < hozirgi ? 'otgan' : 'oldinda'
          return (
            <button
              key={y.oy}
              type="button"
              className={`yol-nuqta yol-${tur}`}
              style={{ left: x, top: tepa }}
              aria-pressed={y.oy === tanlangan}
              aria-label={`${yoshNomi(y.oy, til)}. ${t(`osish.${tur === 'hozir' ? 'hozir' : tur}`)}`}
              onClick={() => {
                telegram.titra('tanlov')
                tanla(y.oy)
              }}
            >
              <span className="yol-doira">
                <img src={y.oy === 0 && !hozir ? TUXUM : POLAPON} alt="" />
              </span>
              <span className="yol-nom">{y.oy === 0 && !hozir ? t('osish.tuxum') : yoshNomi(y.oy, til)}</span>
            </button>
          )
        })}
      </div>
    </div>
  )
}

/* ---------- Hozirgi bosqich: savollar va natija ---------- */

function Tekshiruv({ paket }: { paket: YoshPaketi }) {
  const { t, til } = useTil()
  const { xabarBer, tasdiq } = useIlova()
  const oy = paket.oy
  const [yozuv, setYozuv] = useState(() => saqlash.osishTez(oy))
  const [javoblar, setJavoblar] = useState<OsishJavoblari>(() => {
    const y = saqlash.osishTez(oy)
    return y ? { joriy: y.joriy, oldingi: y.oldingi, belgi: y.belgi } : BOSH_JAVOBLAR
  })
  const [batafsil, setBatafsil] = useState<{ soha: SavolSohasi; indeks: number } | null>(null)
  const ozgardi = useRef(false)

  // Boshqa qurilmada yangiroq javob boʻlsa, oʻshani olamiz.
  useEffect(() => {
    let bekor = false
    saqlash.osish(oy).then((y) => {
      if (bekor || !y || ozgardi.current) return
      setYozuv(y)
      setJavoblar({ joriy: y.joriy, oldingi: y.oldingi, belgi: y.belgi })
    })
    return () => {
      bekor = true
    }
  }, [oy])

  const joriy = useMemo(() => joriySavollar(paket), [paket])
  const oldingi = useMemo(() => oldingiSavollar(paket, javoblar), [paket, javoblar])
  const belgilar = useMemo(() => qizilBelgilar(paket), [paket])
  const holat = useMemo(() => osishHolati(paket, javoblar), [paket, javoblar])
  const tavsiyalar = paket.sohalar.muhit.konikmalar

  function saqla(yangi: OsishJavoblari) {
    ozgardi.current = true
    setJavoblar(yangi)
    const h = osishHolati(paket, yangi)
    const natija = h.rang ? { rang: h.rang, sana: sanaMatni(bugunToshkent()) } : yozuv?.natija
    const y = { ...yangi, natija }
    setYozuv((e) => ({ v: 1, yangilangan: e?.yangilangan ?? '', ...y }))
    void saqlash.osishniYoz(oy, y)
    if (h.rang && !holat.rang) telegram.titra('tayyor')
  }

  async function qaytadan() {
    if (!(await tasdiq(t('osish.qayta_savol'), t('osish.qayta_ha')))) return
    saqla({ joriy: {}, oldingi: {}, belgi: null })
    xabarBer(t('osish.hisob', { jami: holat.jami, n: 0 }))
  }

  const qator = (s: OsishSavoli, qism: 'joriy' | 'oldingi') => (
    <SavolQatori
      key={`${qism}.${s.kalit}`}
      savol={s}
      javob={javoblar[qism][s.kalit]}
      javobBer={(j) => {
        telegram.titra('tanlov')
        saqla(javobniQoy(paket, javoblar, qism, s.kalit, j))
      }}
      batafsil={
        qism === 'joriy'
          ? () => {
              const [soha, indeks] = s.kalit.split('.')
              setBatafsil({ soha: soha as SavolSohasi, indeks: Number(indeks) })
            }
          : undefined
      }
    />
  )

  return (
    <>
      <section className="karta">
        <h2 className="kichik-nom">{t('osish.odatda')}</h2>
        <div className="olchov-blok">
          <div className="olchov" aria-hidden="true">
            <span style={{ width: `${(holat.javobBerilgan / holat.jami) * 100}%` }} />
          </div>
          <p className="hisob-yozuv" role="status">
            {t('osish.hisob', { jami: holat.jami, n: holat.javobBerilgan })}
          </p>
        </div>
        {oy >= 72 && <p className="eslatma-yozuv">{t('osish.skrining')}</p>}
        <ul className="savollar">{joriy.map((s) => qator(s, 'joriy'))}</ul>
      </section>

      {oldingi.length > 0 && paket.oldingi && (
        <section className="karta">
          <h2 className="kichik-nom">{t('osish.oldingi', { yosh: yoshNomi(paket.oldingi.oy, til) })}</h2>
          <p className="eslatma-yozuv">{t('osish.oldingi_izoh')}</p>
          <ul className="savollar">{oldingi.map((s) => qator(s, 'oldingi'))}</ul>
        </section>
      )}

      <section className="karta">
        <h2 className="kichik-nom">{t('osish.belgilar')}</h2>
        <ul className="nuqtali">
          {belgilar.orqaga && <li>{t('osish.orqaga')}</li>}
          {belgilar.belgilar.map((b) => (
            <li key={b}>{b}</li>
          ))}
        </ul>
        <div className="ikki-tugma" role="group" aria-label={t('osish.belgilar')}>
          <button
            type="button"
            className="tanlov-tugma"
            aria-pressed={javoblar.belgi === 0}
            onClick={() => saqla({ ...javoblar, belgi: 0 })}
          >
            {t('osish.yoq_bor')}
          </button>
          <button
            type="button"
            className="tanlov-tugma"
            aria-pressed={javoblar.belgi === 1}
            onClick={() => saqla({ ...javoblar, belgi: 1 })}
          >
            {t('osish.bor')}
          </button>
        </div>
      </section>

      {holat.rang && (
        <section className={`karta natija natija-${holat.rang}`} aria-live="polite">
          <h2 className="kichik-nom">{t('osish.natija')}</h2>
          <HolatBelgisi rang={holat.rang} matn={t(`osish.natija_${holat.rang}`)} katta />
          {holat.matnlar.map((m) => (
            <p key={m} className="natija-matn">
              {m}
            </p>
          ))}
          {holat.haliYoq.length > 0 && (
            <>
              <h3 className="bolak-nom">{t('osish.hali_yoq')}</h3>
              <ul className="nuqtali">
                {holat.haliYoq.map((s) => (
                  <li key={s.kalit}>{s.matn}</li>
                ))}
              </ul>
            </>
          )}
          <div className="qator-orasi">
            {yozuv?.natija && <span className="hisob-yozuv">{t('osish.sana', { sana: sanaKorinishi(yozuv.natija.sana) })}</span>}
            <button type="button" className="matn-tugma" onClick={qaytadan}>
              {t('osish.qayta')}
            </button>
          </div>
        </section>
      )}

      {tavsiyalar.length > 0 && (
        <section className="karta soha-muhit tavsiyalar">
          <h2 className="kichik-nom">
            <img src={QAHRAMONLAR.muhit} alt="" className="kichik-qahramon" />
            {t('osish.tavsiyalar')}
          </h2>
          <ul className="nuqtali">
            {tavsiyalar.map((k) => (
              <li key={k.matn}>{k.matn}</li>
            ))}
          </ul>
        </section>
      )}

      {batafsil && (
        <KonikmaBatafsil paket={paket} soha={batafsil.soha} indeks={batafsil.indeks} yopish={() => setBatafsil(null)} />
      )}
    </>
  )
}

/** YYYY-MM-DD → DD.MM.YYYY */
function sanaKorinishi(sana: string): string {
  const [y, m, d] = sana.split('-')
  return `${d}.${m}.${y}`
}

function SavolQatori({
  savol,
  javob,
  javobBer,
  batafsil,
}: {
  savol: OsishSavoli
  javob: Javob | undefined
  javobBer(j: Javob): void
  batafsil?: () => void
}) {
  const { t } = useTil()
  return (
    <li className="savol-qator">
      <span className={`savol-qahramon soha-${savol.soha}`}>
        <img src={QAHRAMONLAR[savol.soha]} alt="" />
      </span>
      {batafsil ? (
        <button type="button" className="savol-matn" onClick={batafsil}>
          {savol.matn}
        </button>
      ) : (
        <span className="savol-matn">{savol.matn}</span>
      )}
      <span className="javoblar" role="group" aria-label={savol.matn}>
        <button type="button" className="javob javob-ha" aria-pressed={javob === 1} onClick={() => javobBer(1)}>
          {t('osish.ha')}
        </button>
        <button type="button" className="javob javob-yoq" aria-pressed={javob === 0} onClick={() => javobBer(0)}>
          {t('osish.yoq')}
        </button>
      </span>
    </li>
  )
}

/* ---------- Boshqa bosqichni koʻrish (savolsiz, O1) ---------- */

function Korish({ paket, otgan, qaytish }: { paket: YoshPaketi; otgan: boolean; qaytish(): void }) {
  const { t, til } = useTil()
  return (
    <section className="karta">
      <div className="karta-tepa">
        <h2 className="kichik-nom">{yoshNomi(paket.oy, til)}</h2>
        <span className="hisob-yozuv">{t(otgan ? 'osish.otgan' : 'osish.oldinda')}</span>
      </div>
      <ul className="savollar korish">
        {SAVOL_SOHALARI.flatMap((soha) =>
          paket.sohalar[soha].konikmalar
            .filter((k) => k.savol)
            .map((k) => (
              <li key={`${soha}.${k.savol}`} className="savol-qator">
                <span className={`savol-qahramon soha-${soha}`}>
                  <img src={QAHRAMONLAR[soha]} alt="" />
                </span>
                <span className="savol-matn">{k.savol}</span>
              </li>
            )),
        )}
      </ul>
      <button type="button" className="oddiy-tugma" onClick={qaytish}>
        {t('osish.hozirgiga')}
      </button>
    </section>
  )
}
