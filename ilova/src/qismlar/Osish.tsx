import { useEffect, useLayoutEffect, useMemo, useRef, useState, type CSSProperties, type ReactNode } from 'react'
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
import { POLAPON, TUXUM } from '../rasmlar'
import { saqlash } from '../saqlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { bugunToshkent, ENG_KATTA_OY, olchamHaftasi, sanaMatni } from '../yosh'
import { Bolak, KonikmaBatafsil } from './Batafsil'
import { ChapStrelka, OdamBelgisi } from './Belgilar'
import { KattaHolat } from './Holat'
import { IsmYosh } from './IsmYosh'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { KattaRasm } from './KattaRasm'
import { Olchamlar } from './Olchamlar'

/**
 * «Oʻsish» ekrani (TZ 5.5): yosh bosqichlari ustunlari, hozirgi bosqichda bittadan
 * «Ha / Hali yoʻq» savollari va shu yoshdagi oʻlchamlar.
 */
export function Osish() {
  const { til, t } = useTil()
  const { nuqta, oylar, kun, profilniOch } = useIlova()
  const [korilayotgan, setKorilayotgan] = useState(nuqta)
  const { qiymat, xato, qayta } = useYuklash(
    () => Promise.all([yoshPaketiniYukla(til, korilayotgan), olchamPaketiniYukla(til)]),
    `${til}/${korilayotgan}`,
  )
  const [paket, olcham] = qiymat ?? [null, null]
  const hozirgimi = korilayotgan === nuqta

  useEffect(() => setKorilayotgan(nuqta), [nuqta])

  const olchamlar = olcham && (
    <Olchamlar
      paket={olcham}
      oy={hozirgimi ? oylar : korilayotgan}
      hafta={hozirgimi ? olchamHaftasi(oylar, kun) : null}
    />
  )

  return (
    <main className="sahifa osish">
      <header className="kapsula-tepa">
        <h1 className="kapsula-nom">
          <IsmYosh />
        </h1>
        <button type="button" className="doira-tugma" onClick={() => profilniOch()} aria-label={t('yosh.profil')}>
          <OdamBelgisi />
        </button>
      </header>

      <Yol hozirgi={nuqta} tanlangan={korilayotgan} tanla={setKorilayotgan} />

      {xato && <YuklashXatosi qayta={qayta} />}
      {!xato && !paket && <Yuklanmoqda />}
      {paket && hozirgimi && (
        <Tekshiruv key={`${til}/${nuqta}`} paket={paket}>
          {olchamlar}
        </Tekshiruv>
      )}
      {paket && !hozirgimi && (
        <>
          <Korish paket={paket} otgan={korilayotgan < nuqta} qaytish={() => setKorilayotgan(nuqta)} />
          {olchamlar}
        </>
      )}
    </main>
  )
}

/* ---------- Bosqichlar: har yosh bitta ustun, polapon hozirgisida turadi ---------- */

/** Ustun balandligi, px: birinchi yoshdan oxirgisigacha bir tekis oʻsadi. */
const ENG_PAST = 60
const ENG_BALAND = 152

function Yol({ hozirgi, tanlangan, tanla }: { hozirgi: number; tanlangan: number; tanla(oy: number): void }) {
  const { t, til } = useTil()
  const lenta = useRef<HTMLDivElement>(null)
  // Ustunlar 5 yoshda tugaydi; 6 yoshdan oshgan bolada oʻz bosqichigacha (47-qaror).
  const oxirgi = Math.max(ENG_KATTA_OY, hozirgi)
  const yoshlar = useMemo(() => YOSHLAR.filter((y) => y.oy <= oxirgi), [oxirgi])

  // Hozirgi bosqich ochilganda oʻrtada turadi.
  useLayoutEffect(() => {
    const el = lenta.current
    const ustun = el?.querySelector<HTMLElement>('.ustun-hozir')
    if (el && ustun) el.scrollLeft = ustun.offsetLeft + ustun.offsetWidth / 2 - el.clientWidth / 2
  }, [hozirgi, yoshlar])

  return (
    <section className="yol" aria-label={t('osish.yol')}>
      <h2 className="kichik-nom">{t('osish.yol')}</h2>
      <div className="ustunlar" ref={lenta}>
        {yoshlar.map((y, i) => {
          const hozir = y.oy === hozirgi
          const tur = hozir ? 'hozir' : y.oy < hozirgi ? 'otgan' : 'oldinda'
          const [son, birlik] = y.oy === 0 ? ['0', ''] : yoshNomi(y.oy, til).split(' ')
          return (
            <button
              key={y.oy}
              type="button"
              className={`ustun ustun-${tur}`}
              style={{ '--boyi': `${Math.round(ENG_PAST + ((ENG_BALAND - ENG_PAST) * i) / (yoshlar.length - 1))}px` } as CSSProperties}
              aria-pressed={y.oy === tanlangan}
              aria-label={`${yoshNomi(y.oy, til)}. ${t(`osish.${tur}`)}`}
              onClick={() => {
                telegram.titra('tanlov')
                tanla(y.oy)
              }}
            >
              {(hozir || y.oy === 0) && <img src={hozir ? POLAPON : TUXUM} alt="" />}
              <span className="ustun-tana">
                <span className="ustun-son">{son}</span>
                <span className="ustun-birlik">{birlik}</span>
              </span>
            </button>
          )
        })}
      </div>
    </section>
  )
}

/* ---------- Hozirgi bosqich: savollar va natija ---------- */

/** Navbatdagi bitta savol: shu yosh koʻnikmasi, oldingi yosh koʻnikmasi yoki xavotirli belgilar. */
type Band = { id: string; qism: 'joriy' | 'oldingi'; savol: OsishSavoli } | { id: 'belgi'; qism: 'belgi' }

function bandlar(paket: YoshPaketi, javoblar: OsishJavoblari): Band[] {
  const band = (qism: 'joriy' | 'oldingi') => (savol: OsishSavoli) => ({ id: `${qism}.${savol.kalit}`, qism, savol })
  return [
    ...joriySavollar(paket).map(band('joriy')),
    ...oldingiSavollar(paket, javoblar).map(band('oldingi')),
    { id: 'belgi', qism: 'belgi' },
  ]
}

function bandJavobi(b: Band, javoblar: OsishJavoblari): Javob | null | undefined {
  return b.qism === 'belgi' ? javoblar.belgi : javoblar[b.qism][b.savol.kalit]
}

/** `keyin` dan keyingi birinchi javobsiz savol; boʻlmasa boshidan qidiriladi. */
function javobsiz(royxat: Band[], javoblar: OsishJavoblari, keyin = -1): string | null {
  const navbat = [...royxat.slice(keyin + 1), ...royxat.slice(0, keyin + 1)]
  return navbat.find((b) => bandJavobi(b, javoblar) == null)?.id ?? null
}

/** `children` (oʻlchamlar) savol va roʻyxatdan keyin, tavsiyalardan oldin turadi. */
function Tekshiruv({ paket, children }: { paket: YoshPaketi; children: ReactNode }) {
  const { t, til } = useTil()
  const { xabarBer, tasdiq } = useIlova()
  const oy = paket.oy
  const [yozuv, setYozuv] = useState(() => saqlash.osishTez(oy))
  const [javoblar, setJavoblar] = useState<OsishJavoblari>(() => {
    const y = saqlash.osishTez(oy)
    return y ? { joriy: y.joriy, oldingi: y.oldingi, belgi: y.belgi } : BOSH_JAVOBLAR
  })
  /** Ekrandagi savol; null — hammasiga javob berilgan. */
  const [joy, setJoy] = useState<string | null>(() => javobsiz(bandlar(paket, javoblar), javoblar))
  const [royxatOchiq, setRoyxatOchiq] = useState(false)
  const [batafsil, setBatafsil] = useState<{ soha: SavolSohasi; indeks: number } | null>(null)
  const ozgardi = useRef(false)

  // Boshqa qurilmada yangiroq javob boʻlsa, oʻshani olamiz.
  useEffect(() => {
    let bekor = false
    saqlash.osish(oy).then((y) => {
      if (bekor || !y || ozgardi.current) return
      const j = { joriy: y.joriy, oldingi: y.oldingi, belgi: y.belgi }
      setYozuv(y)
      setJavoblar(j)
      setJoy(javobsiz(bandlar(paket, j), j))
    })
    return () => {
      bekor = true
    }
  }, [oy, paket])

  const royxat = useMemo(() => bandlar(paket, javoblar), [paket, javoblar])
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

  function javobBer(b: Band, j: Javob, keyingiga = true) {
    telegram.titra('tanlov')
    const yangi = b.qism === 'belgi' ? { ...javoblar, belgi: j } : javobniQoy(paket, javoblar, b.qism, b.savol.kalit, j)
    saqla(yangi)
    const yangiRoyxat = bandlar(paket, yangi)
    if (keyingiga || joy === null) {
      setJoy(javobsiz(yangiRoyxat, yangi, keyingiga ? yangiRoyxat.findIndex((x) => x.id === b.id) : -1))
    }
  }

  async function qaytadan() {
    if (!(await tasdiq(t('osish.qayta_savol'), t('osish.qayta_ha')))) return
    saqla(BOSH_JAVOBLAR)
    setRoyxatOchiq(false)
    setJoy(javobsiz(bandlar(paket, BOSH_JAVOBLAR), BOSH_JAVOBLAR))
    xabarBer(t('osish.hisob', { jami: holat.jami, n: 0 }))
  }

  const n = royxat.findIndex((b) => b.id === joy)
  const band = n >= 0 ? royxat[n] : null
  const konikma = band?.qism === 'joriy' ? konikmaJoyi(band.savol.kalit) : null
  // Bazada koʻnikma darak gap («yuradi»): ekranda soʻroq boʻlib chiqadi («yuradimi?»).
  const savolMatni = !band ? '' : band.qism === 'belgi' ? t('osish.belgilar') : t('osish.savol_matni', { matn: band.savol.matn })
  const oldingiYosh = paket.oldingi ? t('osish.oldingi', { yosh: yoshNomi(paket.oldingi.oy, til) }) : ''

  // Belgilar savoli hech qachon yolgʻiz chiqmaydi: ona nimaga javob berayotganini koʻrib turadi.
  const belgiRoyxati = (
    <ul className="nuqtali">
      {belgilar.orqaga && <li>{t('osish.orqaga')}</li>}
      {belgilar.belgilar.map((b) => (
        <li key={b}>{b}</li>
      ))}
    </ul>
  )

  return (
    <>
      {band && (
        <section className="karta savol-karta" aria-live="polite">
          <div className="karta-tepa">
            <p className="hisob-yozuv">{t('osish.savol_n', { n: n + 1, jami: holat.jami })}</p>
            {n > 0 && (
              <button
                type="button"
                className="savol-orqaga"
                aria-label={t('osish.oldingi_savol')}
                onClick={() => setJoy(royxat[n - 1].id)}
              >
                <ChapStrelka size={20} />
              </button>
            )}
          </div>
          <div className="olchov" aria-hidden="true">
            <span style={{ width: `${(holat.javobBerilgan / holat.jami) * 100}%` }} />
          </div>
          {konikma && (
            <div className="savol-rasm">
              <KattaRasm kalit={paket.sohalar[konikma.soha].konikmalar[konikma.indeks].bosh} />
            </div>
          )}
          <h2 className="savol-katta">{savolMatni}</h2>
          {band.qism === 'belgi' && belgiRoyxati}
          <div className="ikki-tugma" role="group" aria-label={savolMatni}>
            {(band.qism === 'belgi' ? BELGI_JAVOBLARI : KONIKMA_JAVOBLARI).map(({ javob, matn, asosiy }) => (
              <button
                key={javob}
                type="button"
                className={asosiy ? 'asosiy-tugma' : 'oddiy-tugma'}
                aria-pressed={bandJavobi(band, javoblar) === javob}
                onClick={() => javobBer(band, javob)}
              >
                {t(matn)}
              </button>
            ))}
          </div>
          {/* Izoh tugmalardan keyin: ular hamma savolda bir joyda tursin, menyu ostiga tushmasin. */}
          {band.qism === 'oldingi' && (
            <p className="eslatma-yozuv">
              {oldingiYosh}. {t('osish.oldingi_izoh')}
            </p>
          )}
          {konikma && (
            <button type="button" className="matn-tugma" onClick={() => setBatafsil(konikma)}>
              {t('umumiy.batafsil')}
            </button>
          )}
          {oy >= 72 && <p className="eslatma-yozuv">{t('osish.skrining')}</p>}
        </section>
      )}

      {!band && holat.rang && (
        <section className="karta natija" aria-live="polite">
          <h2 className="kichik-nom">{t('osish.natija')}</h2>
          <KattaHolat rang={holat.rang} matn={t(`osish.natija_${holat.rang}`)} />
          {holat.matnlar.map((m) => (
            <p key={m} className="natija-matn">
              {m}
            </p>
          ))}
          {holat.haliYoq.length > 0 && (
            <div className="natija-yoq">
              <h3>{t('osish.hali_yoq')}</h3>
              <ul className="nuqtali">
                {holat.haliYoq.map((s) => (
                  <li key={s.kalit}>{s.matn}</li>
                ))}
              </ul>
            </div>
          )}
          <div className="qator-orasi">
            {yozuv?.natija && <span className="hisob-yozuv">{t('osish.sana', { sana: sanaKorinishi(yozuv.natija.sana) })}</span>}
            <button type="button" className="matn-tugma" onClick={qaytadan}>
              {t('osish.qayta')}
            </button>
          </div>
        </section>
      )}

      <button type="button" className="oddiy-tugma royxat-tugma" aria-expanded={royxatOchiq} onClick={() => setRoyxatOchiq((o) => !o)}>
        {t(royxatOchiq ? 'osish.royxat_yop' : 'osish.royxat')}
        <span className="hisob-yozuv">
          {holat.javobBerilgan}/{holat.jami}
        </span>
      </button>

      {royxatOchiq && (
        <section className="karta">
          <h2 className="kichik-nom">{t('osish.odatda')}</h2>
          <ul className="savollar">
            {royxat.map((b) => (
              <SavolQatori
                key={b.id}
                matn={b.qism === 'belgi' ? t('osish.belgilar') : b.savol.matn}
                izoh={b.qism === 'oldingi' ? oldingiYosh : undefined}
                ostida={b.qism === 'belgi' ? belgiRoyxati : undefined}
                javoblar={b.qism === 'belgi' ? BELGI_JAVOBLARI : KONIKMA_JAVOBLARI}
                javob={bandJavobi(b, javoblar)}
                javobBer={(j) => javobBer(b, j, false)}
              />
            ))}
          </ul>
        </section>
      )}

      {children}

      {tavsiyalar.length > 0 && (
        <Bolak nom={t('osish.tavsiyalar')}>
          <ul className="satrlar">
            {tavsiyalar.map((k) => (
              <li key={k.matn}>{k.matn}</li>
            ))}
          </ul>
        </Bolak>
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

/** «tana.0» → soha va koʻnikma tartibi. */
function konikmaJoyi(kalit: string): { soha: SavolSohasi; indeks: number } {
  const [soha, indeks] = kalit.split('.')
  return { soha: soha as SavolSohasi, indeks: Number(indeks) }
}

interface JavobTugmasi {
  javob: Javob
  /** Interfeys kaliti. */
  matn: string
  /** Qora tugma: xavotirsiz javob. */
  asosiy: boolean
}

const KONIKMA_JAVOBLARI: JavobTugmasi[] = [
  { javob: 1, matn: 'osish.ha', asosiy: true },
  { javob: 0, matn: 'osish.yoq', asosiy: false },
]
const BELGI_JAVOBLARI: JavobTugmasi[] = [
  { javob: 0, matn: 'osish.yoq_bor', asosiy: true },
  { javob: 1, matn: 'osish.bor', asosiy: false },
]

/** «Hamma savollar» roʻyxatidagi qator: javobni koʻrish va oʻzgartirish. */
function SavolQatori({
  matn,
  izoh,
  ostida,
  javoblar,
  javob,
  javobBer,
}: {
  matn: string
  izoh?: string
  ostida?: ReactNode
  javoblar: JavobTugmasi[]
  javob: Javob | null | undefined
  javobBer(j: Javob): void
}) {
  const { t } = useTil()
  return (
    <li className="savol-qator">
      <div className="savol-matn">
        {izoh && <span className="hisob-yozuv">{izoh}</span>}
        {matn}
        {ostida}
      </div>
      <span className="javoblar" role="group" aria-label={matn}>
        {javoblar.map((j) => (
          <button key={j.javob} type="button" className="javob" aria-pressed={javob === j.javob} onClick={() => javobBer(j.javob)}>
            {t(j.matn)}
          </button>
        ))}
      </span>
    </li>
  )
}

/* ---------- Boshqa bosqichni koʻrish (savolsiz, O1) ---------- */

function Korish({ paket, otgan, qaytish }: { paket: YoshPaketi; otgan: boolean; qaytish(): void }) {
  const { t, til } = useTil()
  return (
    <section className="karta korish">
      <div className="karta-tepa">
        <h2 className="kichik-nom">{yoshNomi(paket.oy, til)}</h2>
        <span className="hisob-yozuv">{t(otgan ? 'osish.otgan' : 'osish.oldinda')}</span>
      </div>
      <ul className="nuqtali">
        {SAVOL_SOHALARI.flatMap((soha) =>
          paket.sohalar[soha].konikmalar.filter((k) => k.savol).map((k) => <li key={`${soha}.${k.savol}`}>{k.savol}</li>),
        )}
      </ul>
      <button type="button" className="oddiy-tugma" onClick={qaytish}>
        {t('osish.hozirgiga')}
      </button>
    </section>
  )
}
