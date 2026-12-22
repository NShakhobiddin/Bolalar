import { useEffect, useLayoutEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import { savolPaketiniYukla, type SavolPaketi, type Soha, type Tashvish } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { qidir, yoshdaKorinishi, yoshgaMos } from '../qidiruv'
import { POLAPON, savolBelgisi } from '../rasmlar'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Bolak, Manbalar, Oxiri } from './Batafsil'
import { KitobBelgisi, QidiruvBelgisi, SavolBelgisi, YopishBelgisi } from './Belgilar'
import { HolatBelgisi } from './Holat'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { MetodJavobi } from './Metod'
import { Varaqa } from './Varaqa'

/** Bosh sahifada koʻrinadigan tashvishlar soni (TZ S2). */
const KOP_SORALADI = 6

type Ochiq = 'nima' | 'shifokor' | null

/**
 * «Savol» ekrani: ona tashvishini tanlaydi yoki qidiradi, javob bitta jumla va
 * svetofor holati (rang, shakl, soʻz) bilan chiqadi. Tashxis qoʻyilmaydi.
 * Mashhur metodlar («Doman», «Montessori») qidiruvda va «Hammasi» oxirida, alohida sarlavha ostida.
 */
export function Savol() {
  const { til, t } = useTil()
  const { nuqta } = useIlova()
  const { qiymat: paket, xato, qayta } = useYuklash(() => savolPaketiniYukla(til), `savol/${til}`)
  const [sorov, setSorov] = useState('')
  const [tanlangan, setTanlangan] = useState<string | null>(null)
  const [hammasi, setHammasi] = useState(false)

  const mos = useMemo(() => (paket ? yoshgaMos(paket.yozuvlar, nuqta) : []), [paket, nuqta])
  const topilgan = useMemo(() => (paket && sorov.trim() ? qidir(paket.yozuvlar, sorov) : null), [paket, sorov])
  const topilganMetod = useMemo(() => (paket && sorov.trim() ? qidir(paket.metodlar, sorov, true) : []), [paket, sorov])

  if (xato) return <main className="sahifa"><YuklashXatosi qayta={qayta} /></main>
  if (!paket) return <main className="sahifa"><Yuklanmoqda /></main>

  const qidirilmoqda = topilgan !== null
  const topilmadi = qidirilmoqda && topilgan.length === 0 && topilganMetod.length === 0
  const royxat = qidirilmoqda && !topilmadi ? topilgan : hammasi ? paket.yozuvlar : mos.slice(0, KOP_SORALADI)
  const metodlar = qidirilmoqda ? topilganMetod : hammasi ? paket.metodlar : []
  const tanlanganTashvish = tanlangan ? paket.yozuvlar.find((x) => x.id === tanlangan) : undefined
  const javob = tanlanganTashvish ? yoshdaKorinishi(tanlanganTashvish, nuqta) : null
  const metod = paket.metodlar.find((x) => x.id === tanlangan)
  const tanla = (id: string) => {
    telegram.titra('tanlov')
    setTanlangan(id === tanlangan ? null : id)
  }

  return (
    <main className="sahifa savol">
      <header className="sahifa-tepa">
        <h1 className="sarlavha">{t('savol.sarlavha')}</h1>
        <span className="doira-fon tepa-polapon">
          <img src={POLAPON} alt="" />
        </span>
      </header>

      <label className="qidiruv">
        <QidiruvBelgisi size={24} />
        <span className="yashirin">{t('savol.qidiruv')}</span>
        <input
          type="search"
          value={sorov}
          placeholder={t('savol.qidiruv')}
          enterKeyHint="search"
          autoComplete="off"
          onChange={(e) => {
            setSorov(e.target.value)
            setTanlangan(null)
          }}
        />
        {sorov && (
          <button type="button" className="qidiruv-tozalash" onClick={() => setSorov('')} aria-label={t('savol.tozalash')}>
            <YopishBelgisi size={18} />
          </button>
        )}
      </label>

      {topilmadi && (
        <div className="topilmadi" role="status">
          <p className="topilmadi-nom">{t('savol.topilmadi')}</p>
          <p>{t('savol.topilmadi_izoh')}</p>
        </div>
      )}

      {royxat.length > 0 && (
        <>
          <div className="royxat-tepa">
            <h2 className="kichik-nom">{qidirilmoqda && !topilmadi ? t('savol.natijalar') : t('savol.kop')}</h2>
            {!qidirilmoqda && (
              <button type="button" className="matn-tugma" aria-expanded={hammasi} onClick={() => setHammasi((h) => !h)}>
                {hammasi ? t('savol.kamroq') : t('savol.hammasi')}
              </button>
            )}
          </div>
          <ul className="tashvishlar">
            {royxat.map((x) => (
              <Tanlov key={x.id} yozuv={x} tanlangan={tanlangan} tanla={tanla}>
                <TashvishBelgisi kalit={x.belgi} />
              </Tanlov>
            ))}
          </ul>
        </>
      )}

      {javob && <Javob key={javob.id} tashvish={javob} paket={paket} />}

      {metodlar.length > 0 && (
        <>
          <div className="royxat-tepa">
            <h2 className="kichik-nom">{t('savol.metodlar')}</h2>
          </div>
          <ul className="tashvishlar">
            {metodlar.map((x) => (
              <Tanlov key={x.id} yozuv={x} tanlangan={tanlangan} tanla={tanla}>
                <KitobBelgisi size={24} />
              </Tanlov>
            ))}
          </ul>
        </>
      )}

      {metod && <MetodJavobi key={metod.id} metod={metod} paket={paket} />}
    </main>
  )
}

/** Roʻyxatdagi bitta karta: tashvish yoki metod. */
function Tanlov({
  yozuv: x,
  tanlangan,
  tanla,
  children,
}: {
  yozuv: { id: string; soha: Soha; yorliq: string }
  tanlangan: string | null
  tanla(id: string): void
  children: ReactNode
}) {
  return (
    <li>
      <button type="button" className={`tashvish soha-${x.soha}`} aria-pressed={x.id === tanlangan} onClick={() => tanla(x.id)}>
        <span className="tashvish-belgi">{children}</span>
        <TashvishNomi matn={x.yorliq} />
      </button>
    </li>
  )
}

/** Yorliq shrifti shundan kichraymaydi; undan keyin soʻz boʻlinadi (oxirgi chora). */
const YORLIQ_ENG_KICHIK = 12

/**
 * Tashvish yorligʻi. Eng uzun soʻz kartaga sigʻmasa («Температура», «koʻrsatmaydi»), shrift
 * yarim pikseldan kichrayadi: soʻz oʻrtasidan boʻlinmasin. Harflar soni emas, haqiqiy kenglik
 * oʻlchanadi, chunki kirill harflari lotindan keng.
 */
function TashvishNomi({ matn }: { matn: string }) {
  const ref = useRef<HTMLSpanElement>(null)
  useLayoutEffect(() => {
    const el = ref.current
    if (!el) return
    const moslash = () => {
      el.style.fontSize = ''
      el.classList.add('olchanmoqda')
      let olcham = parseFloat(getComputedStyle(el).fontSize)
      while (el.scrollWidth > el.clientWidth + 0.5 && olcham > YORLIQ_ENG_KICHIK) {
        olcham -= 0.5
        el.style.fontSize = `${olcham}px`
      }
      el.classList.remove('olchanmoqda')
    }
    moslash()
    let tirik = true
    // Shrift keyinroq yuklansa, kengliklar oʻzgaradi.
    void document.fonts?.ready.then(() => tirik && moslash())
    window.addEventListener('resize', moslash)
    return () => {
      tirik = false
      window.removeEventListener('resize', moslash)
    }
  }, [matn])
  return (
    <span ref={ref} className="tashvish-nom">
      {matn}
    </span>
  )
}

function TashvishBelgisi({ kalit }: { kalit: string }) {
  const src = savolBelgisi(kalit)
  return src ? <img src={src} alt="" width={24} height={24} /> : <SavolBelgisi size={24} />
}

function Javob({ tashvish: x, paket }: { tashvish: Tashvish; paket: SavolPaketi }) {
  const { t } = useTil()
  const [ochiq, setOchiq] = useState<Ochiq>(null)
  const [batafsil, setBatafsil] = useState(false)
  const karta = useRef<HTMLElement>(null)

  useEffect(() => {
    const tinch = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    karta.current?.scrollIntoView({ block: 'nearest', behavior: tinch ? 'auto' : 'smooth' })
  }, [ochiq])

  const almashtir = (q: Exclude<Ochiq, null>) => setOchiq((o) => (o === q ? null : q))

  return (
    <section className="javob-karta" ref={karta} aria-live="polite">
      {x.rang === 'qizil' && <p className="shoshilinch">{t('savol.kutmasdan')}</p>}
      <HolatBelgisi rang={x.rang} matn={x.holat_matni} />
      <p className="javob-matn">{x.javob}</p>
      <div className="javob-tugmalar">
        {x.nima_qilay.length > 0 && (
          <button type="button" className="kapsula" aria-expanded={ochiq === 'nima'} onClick={() => almashtir('nima')}>
            {t('savol.nima')}
          </button>
        )}
        <button
          type="button"
          className="kapsula kapsula-sariq"
          aria-expanded={ochiq === 'shifokor'}
          onClick={() => almashtir('shifokor')}
        >
          {t('savol.shifokor')}
        </button>
      </div>
      {ochiq === 'nima' && (
        <ul className="nuqtali javob-ochiq">
          {x.nima_qilay.map((b) => (
            <li key={b}>{b}</li>
          ))}
        </ul>
      )}
      {ochiq === 'shifokor' && <p className="javob-ochiq">{x.qachon_shifokorga}</p>}
      <button type="button" className="batafsil" onClick={() => setBatafsil(true)}>
        {t('umumiy.batafsil')}
      </button>

      {batafsil && (
        <Varaqa sarlavha={x.nomi} ustYozuv={x.yorliq} yopish={() => setBatafsil(false)}>
          <Bolak nom={t('bat.izoh')}>
            <p>{x.izoh}</p>
          </Bolak>
          <section className="bolak ogoh-quti">
            <h3 className="bolak-nom">{t('bat.shifokor')}</h3>
            <p>{x.qachon_shifokorga}</p>
          </section>
          <Manbalar manbalar={paket.manbalar} idlar={x.m} />
          <Oxiri joy={`savol: ${x.id}`} qoralama={paket.holat === 'qoralama'} />
        </Varaqa>
      )}
    </section>
  )
}
