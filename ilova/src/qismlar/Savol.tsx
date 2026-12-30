import { useMemo, useState, type ReactNode } from 'react'
import { savolPaketiniYukla, yoshNomi, type SavolPaketi, type Soha, type Tashvish, type Til } from '../kontent'
import { useIlova, useYuklash } from '../kontekst'
import { boshqaYosh, qidir, satrlar, yoshdaKorinishi, yoshgaMos, yoshiOldin } from '../qidiruv'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Bolak, Manbalar, Oxiri } from './Batafsil'
import { KitobBelgisi, QidiruvBelgisi, SavolBelgisi, YopishBelgisi } from './Belgilar'
import { KattaHolat, Shakl } from './Holat'
import { Yuklanmoqda, YuklashXatosi } from './Holatlar'
import { Yuz } from './KattaRasm'
import { HukmBelgisi, MetodJavobi } from './Metod'
import { Varaqa } from './Varaqa'

/** Bosh sahifada koʻrinadigan tashvishlar soni (TZ S2). */
const KOP_SORALADI = 6

type Rasmlar = typeof import('../savolRasmlari')

/** Matnlar va rasm manzillari birga keladi: roʻyxat belgidan yuzga sakrab oʻzgarmasin. */
const yukla = async (til: Til): Promise<[SavolPaketi, Rasmlar]> => Promise.all([savolPaketiniYukla(til), import('../savolRasmlari')])

/**
 * «Savol» ekrani: ona tashvishini tanlaydi yoki qidiradi. Roʻyxatda har tashvish yonida shu
 * yoshdagi svetofor holati (rang, shakl, soʻz); bosilsa javob alohida oynada ochiladi.
 * Bosh roʻyxatda (6 ta) tashvishning yuzi, «Hammasi» va qidiruvda kichik belgisi turadi.
 * Tashxis qoʻyilmaydi.
 * Mashhur metodlar («Doman», «Montessori») qidiruvda va «Hammasi» oxirida, alohida sarlavha ostida.
 */
export function Savol() {
  const { til, t } = useTil()
  const { nuqta, kun } = useIlova()
  const { qiymat, xato, qayta } = useYuklash(() => yukla(til), `savol/${til}`)
  const [paket, rasmlar] = qiymat ?? []
  const [sorov, setSorov] = useState('')
  const [tanlangan, setTanlangan] = useState<string | null>(null)
  const [hammasi, setHammasi] = useState(false)

  const mos = useMemo(() => (paket ? yoshgaMos(paket.yozuvlar, nuqta) : []), [paket, nuqta])
  const topilgan = useMemo(() => (paket && sorov.trim() ? yoshiOldin(qidir(paket.yozuvlar, sorov), nuqta) : null), [paket, sorov, nuqta])
  const topilganMetod = useMemo(() => (paket && sorov.trim() ? qidir(paket.metodlar, sorov, true) : []), [paket, sorov])

  if (xato) return <main className="sahifa"><YuklashXatosi qayta={qayta} /></main>
  if (!paket || !rasmlar) return <main className="sahifa"><Yuklanmoqda /></main>

  const qidirilmoqda = topilgan !== null
  const topilmadi = qidirilmoqda && topilgan.length === 0 && topilganMetod.length === 0
  const royxat = qidirilmoqda && !topilmadi ? topilgan : hammasi ? paket.yozuvlar : mos.slice(0, KOP_SORALADI)
  const yuzli = !qidirilmoqda && !hammasi
  const metodlar = qidirilmoqda ? topilganMetod : hammasi ? paket.metodlar : []
  const tanlanganTashvish = tanlangan ? paket.yozuvlar.find((x) => x.id === tanlangan) : undefined
  const javob = tanlanganTashvish ? yoshdaKorinishi(tanlanganTashvish, nuqta, kun) : null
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
          <ul className={yuzli ? 'tashvishlar yuzli' : 'tashvishlar'}>
            {royxat.map((x) => (
              <Tanlov key={x.id} yozuv={x} tanla={tanla} belgi={<TashvishBelgisi src={rasmlar.savolBelgisi(x.belgi)} yuz={yuzli ? rasmlar.tashvishYuzi(x.id) : undefined} />}>
                <HolatYozuvi tashvish={yoshdaKorinishi(x, nuqta, kun)} boshqa={boshqaYosh(x, nuqta)} />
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

      {javob && <Javob tashvish={javob} yuz={rasmlar.tashvishYuzi(javob.id)} paket={paket} yosh={yoshNomi(nuqta, til)} boshqa={boshqaYosh(tanlanganTashvish!, nuqta)} yopish={() => setTanlangan(null)} />}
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

function HolatYozuvi({ tashvish: x, boshqa }: { tashvish: Tashvish; boshqa: boolean }) {
  const { t } = useTil()
  if (boshqa) return <span className="holat-yozuv">{t('savol.boshqa_yosh')}</span>
  return (
    <span className="holat-yozuv">
      <Shakl rang={x.rang} size={14} />
      <span className="yashirin">{t(`shakl.${x.rang}`)}: </span>
      {x.holat_matni}
    </span>
  )
}

function TashvishBelgisi({ src, yuz }: { src?: string; yuz?: string }) {
  if (yuz) return <Yuz src={yuz} />
  return src ? <img src={src} alt="" width={25} height={25} /> : <SavolBelgisi size={25} />
}

/** «a; b; c» matni bitta uzun abzas emas, qisqa satrlar boʻlib chiqadi. */
function Satrlar({ matnlar }: { matnlar: string[] }) {
  return (
    <ul className="satrlar">
      {matnlar.map((s) => (
        <li key={s}>{s}</li>
      ))}
    </ul>
  )
}

/** Javob oynasi: tashvish yuzi va svetofor holati (yuzi yoʻq boʻlsa katta shakl), bitta jumla, xavfli belgilar, nima qilish va qachon shifokorga. */
function Javob({
  tashvish: x,
  yuz,
  paket,
  yosh,
  boshqa,
  yopish,
}: {
  tashvish: Tashvish
  yuz?: string
  paket: SavolPaketi
  yosh: string
  boshqa: boolean
  yopish(): void
}) {
  const { t } = useTil()
  const [batafsil, setBatafsil] = useState(false)
  return (
    <Varaqa sarlavha={x.yorliq} ustYozuv={yosh} yopish={yopish} tus={boshqa ? undefined : x.rang}>
      {yuz && !boshqa && (
        <div className="javob-yuz">
          <Yuz src={yuz} />
        </div>
      )}
      {boshqa ? <p className="boshqa-yosh">{t('savol.boshqa_yosh_izoh')}</p> : <KattaHolat rang={x.rang} matn={x.holat_matni} qator={yuz !== undefined} />}
      <section className="karta">
        <p className="javob-matn">{x.javob}</p>
      </section>
      {x.darhol && (
        <section className="karta darhol">
          <h3 className="kichik-nom">
            <Shakl rang="qizil" size={18} />
            {t('savol.kutmasdan')}
          </h3>
          <Satrlar matnlar={satrlar(x.darhol)} />
        </section>
      )}
      {x.nima_qilay.length > 0 && (
        <Bolak nom={t('savol.nima')}>
          <Satrlar matnlar={x.nima_qilay} />
        </Bolak>
      )}
      <Bolak nom={t('savol.shifokor')}>
        <Satrlar matnlar={satrlar(x.qachon_shifokorga)} />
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
