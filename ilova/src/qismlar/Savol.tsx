import { useMemo, useState, type ReactNode } from 'react'
import { savolPaketiniYukla, yoshNomi, type SavolPaketi, type Soha, type Tashvish } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { qidir, yoshdaKorinishi, yoshgaMos, yoshiOldin } from '../qidiruv'
import { savolBelgisi } from '../rasmlar'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Bolak, Manbalar, Oxiri } from './Batafsil'
import { KitobBelgisi, QidiruvBelgisi, SavolBelgisi, YopishBelgisi } from './Belgilar'
import { KattaHolat, Shakl } from './Holat'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { HukmBelgisi, MetodJavobi } from './Metod'
import { Varaqa } from './Varaqa'

/** Bosh sahifada koʻrinadigan tashvishlar soni (TZ S2). */
const KOP_SORALADI = 6

/**
 * «Savol» ekrani: ona tashvishini tanlaydi yoki qidiradi. Roʻyxatda har tashvish yonida shu
 * yoshdagi svetofor holati (rang, shakl, soʻz); bosilsa javob alohida oynada ochiladi.
 * Tashxis qoʻyilmaydi.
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
  const topilgan = useMemo(() => (paket && sorov.trim() ? yoshiOldin(qidir(paket.yozuvlar, sorov), nuqta) : null), [paket, sorov, nuqta])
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
    setTanlangan(id)
  }

  return (
    <main className="sahifa savol">
      <label className="qidiruv">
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
          <button type="button" className="doira-tugma" onClick={() => setSorov('')} aria-label={t('savol.tozalash')}>
            <YopishBelgisi size={20} />
          </button>
        )}
        {!sorov && (
          <span className="doira-tugma" aria-hidden="true">
            <QidiruvBelgisi />
          </span>
        )}
      </label>

      <h1 className="sarlavha">{t('savol.sarlavha')}</h1>

      {topilmadi && (
        <div className="topilmadi" role="status">
          <p className="topilmadi-nom">{t('savol.topilmadi')}</p>
          <p>{t('savol.topilmadi_izoh')}</p>
        </div>
      )}

      {royxat.length > 0 && (
        <>
          <div className="royxat-tepa">
            <h2 className="kichik-nom">
              {qidirilmoqda && !topilmadi ? t('savol.natijalar') : hammasi ? t('savol.hammasi') : t('savol.kop')}
            </h2>
            {!qidirilmoqda && (
              <button type="button" className="matn-tugma" aria-expanded={hammasi} onClick={() => setHammasi((h) => !h)}>
                {hammasi ? t('savol.kamroq') : t('savol.hammasi')}
              </button>
            )}
          </div>
          <ul className="tashvishlar">
            {royxat.map((x) => (
              <Tanlov key={x.id} yozuv={x} tanla={tanla} belgi={<TashvishBelgisi kalit={x.belgi} />}>
                <HolatYozuvi tashvish={yoshdaKorinishi(x, nuqta)} />
              </Tanlov>
            ))}
          </ul>
        </>
      )}

      {metodlar.length > 0 && (
        <>
          <div className="royxat-tepa">
            <h2 className="kichik-nom">{t('savol.metodlar')}</h2>
          </div>
          <ul className="tashvishlar">
            {metodlar.map((x) => (
              <Tanlov key={x.id} yozuv={x} tanla={tanla} belgi={<KitobBelgisi size={24} />}>
                <HukmBelgisi hukm={x.hukm} />
              </Tanlov>
            ))}
          </ul>
        </>
      )}

      {paket.holat === 'qoralama' && <p className="eslatma-yozuv">{t('qoralama.izoh')}.</p>}

      {javob && <Javob tashvish={javob} paket={paket} yosh={yoshNomi(nuqta, til)} yopish={() => setTanlangan(null)} />}
      {metod && <MetodJavobi metod={metod} paket={paket} yopish={() => setTanlangan(null)} />}
    </main>
  )
}

/** Roʻyxatdagi bitta qator: tashvish yoki metod. */
function Tanlov({
  yozuv: x,
  tanla,
  belgi,
  children,
}: {
  yozuv: { id: string; soha: Soha; yorliq: string }
  tanla(id: string): void
  belgi: ReactNode
  children: ReactNode
}) {
  return (
    <li>
      <button type="button" className="tashvish" onClick={() => tanla(x.id)}>
        <span className={`tashvish-belgi rang-${x.soha}`}>{belgi}</span>
        <span className="tashvish-matn">
          <span className="tashvish-nom">{x.yorliq}</span>
          {children}
        </span>
      </button>
    </li>
  )
}

function HolatYozuvi({ tashvish: x }: { tashvish: Tashvish }) {
  const { t } = useTil()
  return (
    <span className="holat-yozuv">
      <Shakl rang={x.rang} size={14} />
      <span className="yashirin">{t(`shakl.${x.rang}`)}: </span>
      {x.holat_matni}
    </span>
  )
}

function TashvishBelgisi({ kalit }: { kalit: string }) {
  const src = savolBelgisi(kalit)
  return src ? <img src={src} alt="" width={25} height={25} /> : <SavolBelgisi size={25} />
}

/** Javob oynasi: katta svetofor shakli, bitta jumla, nima qilish va qachon shifokorga. */
function Javob({
  tashvish: x,
  paket,
  yosh,
  yopish,
}: {
  tashvish: Tashvish
  paket: SavolPaketi
  yosh: string
  yopish(): void
}) {
  const { t } = useTil()
  const [batafsil, setBatafsil] = useState(false)
  return (
    <Varaqa sarlavha={x.yorliq} ustYozuv={yosh} yopish={yopish} tus={x.rang}>
      <KattaHolat rang={x.rang} matn={x.holat_matni} />
      <section className="karta">
        {x.rang === 'qizil' && <p className="shoshilinch">{t('savol.kutmasdan')}</p>}
        <p className="javob-matn">{x.javob}</p>
      </section>
      {x.nima_qilay.length > 0 && (
        <Bolak nom={t('savol.nima')}>
          <ul className="satrlar">
            {x.nima_qilay.map((b) => (
              <li key={b}>{b}</li>
            ))}
          </ul>
        </Bolak>
      )}
      <Bolak nom={t('savol.shifokor')}>
        <p>{x.qachon_shifokorga}</p>
      </Bolak>
      {batafsil ? (
        <>
          <Bolak nom={t('bat.izoh')}>
            <p>
              <strong>{x.nomi}.</strong> {x.izoh}
            </p>
          </Bolak>
          <Manbalar manbalar={paket.manbalar} idlar={x.m} />
        </>
      ) : (
        <button type="button" className="oddiy-tugma" onClick={() => setBatafsil(true)}>
          {t('umumiy.batafsil')}
        </button>
      )}
      <Oxiri joy={`savol: ${x.id}`} qoralama={paket.holat === 'qoralama'} />
    </Varaqa>
  )
}
