import type { ReactNode } from 'react'
import { SOHALAR, type Manba, type Mashgulot, type Odat, type Soha, type Yonalish, type YoshPaketi } from '../kontent'
import { useIlova } from '../kontekst'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { OngStrelka, XatBelgisi } from './Belgilar'
import { KattaRasm } from './KattaRasm'
import { Varaqa } from './Varaqa'

/** «Batafsil» ortidagi toʻliq matn: bazadan olinadi, ekrandagi 15 soʻz chegarasi bu yerda amal qilmaydi. */

export function Bolak({ nom, children }: { nom: string; children: ReactNode }) {
  return (
    <section className="bolak">
      <h3 className="bolak-nom">{nom}</h3>
      <div className="karta">{children}</div>
    </section>
  )
}

export function Manbalar({ manbalar, idlar }: { manbalar: Record<string, Manba>; idlar: string[] }) {
  const { t } = useTil()
  const royxat = [...new Set(idlar)].map((id) => manbalar[id]).filter(Boolean)
  if (royxat.length === 0) return null
  return (
    <Bolak nom={t('bat.manbalar')}>
      <ul className="manbalar">
        {royxat.map((m) => (
          <li key={m.nomi}>
            {m.url ? (
              <a
                href={m.url}
                onClick={(e) => {
                  e.preventDefault()
                  telegram.havolaniOch(m.url!)
                }}
              >
                {m.nomi}
              </a>
            ) : (
              <span>{m.nomi}</span>
            )}
          </li>
        ))}
      </ul>
    </Bolak>
  )
}

/** Har «Batafsil» oxirida: qoralama ekani va xato haqida xabar berish. */
export function Oxiri({ joy, qoralama }: { joy: string; qoralama: boolean }) {
  const { t } = useTil()
  const { xatoHaqida } = useIlova()
  return (
    <footer className="bat-oxiri">
      {qoralama && (
        <p className="qoralama-yozuv">
          <span className="qoralama-belgi">{t('qoralama.nom')}</span>
          {t('qoralama.izoh')}
        </p>
      )}
      <button type="button" className="amal-qator" onClick={() => xatoHaqida(joy)}>
        <XatBelgisi /> {t('bat.xato')}
      </button>
    </footer>
  )
}

interface Umumiy {
  paket: YoshPaketi
  yopish(): void
}

/** Bitta yoʻnalishda shu yoshdagi koʻnikmalar: har biri rasm va jumla, bosilsa «Batafsil». */
export function YonalishVaraqasi({
  paket,
  yonalish,
  yosh,
  ochish,
  yopish,
}: Umumiy & { yonalish: Yonalish; yosh: string; ochish(soha: Soha, indeks: number): void }) {
  const { t } = useTil()
  const bandlar = SOHALAR.flatMap((soha) =>
    paket.sohalar[soha].konikmalar.flatMap((k, indeks) => (k.yonalish === yonalish ? [{ soha, indeks, k }] : [])),
  )
  return (
    <Varaqa sarlavha={t(`yonalish.${yonalish}`)} ustYozuv={yosh} yopish={yopish}>
      <ul className="konikma-royxat">
        {bandlar.map(({ soha, indeks, k }) => (
          <li key={`${soha}.${indeks}`}>
            <button type="button" className="konikma-qator" onClick={() => ochish(soha, indeks)}>
              <span className={`konikma-rasm rang-${yonalish}`}>
                <KattaRasm kalit={k.bosh} />
              </span>
              <span className="konikma-matn">{k.matn}</span>
            </button>
          </li>
        ))}
      </ul>
      <Oxiri joy={`${paket.oy}oy: ${yonalish}`} qoralama={bandlar.some(({ soha }) => paket.sohalar[soha].holat === 'qoralama')} />
    </Varaqa>
  )
}

export function KonikmaBatafsil({ paket, soha, indeks, yopish }: Umumiy & { soha: Soha; indeks: number }) {
  const { t } = useTil()
  const karta = paket.sohalar[soha]
  const k = karta.konikmalar[indeks]
  return (
    <Varaqa sarlavha={k.matn} ustYozuv={t(k.yonalish ? `yonalish.${k.yonalish}` : `soha.${soha}`)} yopish={yopish} rasm={k.bosh}>
      {karta.nega && (
        <Bolak nom={t('bat.nega')}>
          <p>{karta.nega}</p>
        </Bolak>
      )}
      {karta.izoh && (
        <Bolak nom={t('bat.royxat')}>
          <p>{karta.izoh}</p>
        </Bolak>
      )}
      {k.cdc && <p className="eslatma-yozuv">{t('bat.cdc')}</p>}
      <Manbalar manbalar={paket.manbalar} idlar={[...k.m, ...karta.izohManba]} />
      <Oxiri joy={`${karta.id}.normal_holat[${indeks}]`} qoralama={karta.holat === 'qoralama'} />
    </Varaqa>
  )
}

/** Mashgʻulot yoki oʻyinning toʻliq matni: «Bugun» va «Oʻyin» ekranlari uchun umumiy. */
export function MashgulotVaraqasi({
  m,
  manbalar,
  joy,
  qoralama,
  yopish,
  qoshimcha,
}: {
  m: Mashgulot
  manbalar: Record<string, Manba>
  joy: string
  qoralama: boolean
  yopish(): void
  /** Manbalardan oldin chiqadigan qoʻshimcha boʻlak («Bugun»da kundalik odat). */
  qoshimcha?: ReactNode
}) {
  const { t } = useTil()
  return (
    <Varaqa sarlavha={m.nomi} ustYozuv={t('bugun.izoh_daqiqa', { n: m.daqiqa })} yopish={yopish}>
      {m.milliy && <p className="nishon">{t('bat.milliy')}</p>}
      <Bolak nom={t('bat.maqsad')}>
        <p>{m.maqsad}</p>
      </Bolak>
      {m.materiallar.length > 0 && (
        <Bolak nom={t('bat.kerak')}>
          <ul className="nuqtali">
            {m.materiallar.map((x) => (
              <li key={x}>{x}</li>
            ))}
          </ul>
        </Bolak>
      )}
      <Bolak nom={t('bat.qadamlar')}>
        <ol className="qadamlar">
          {m.qadamlar.map((x, i) => (
            <li key={i}>
              <span className="qadam-raqam" aria-hidden="true">{i + 1}</span>
              <span>{x}</span>
            </li>
          ))}
        </ol>
      </Bolak>
      {m.xavfsizlik && (
        <Bolak nom={t('bat.xavfsizlik')}>
          <p>{m.xavfsizlik}</p>
        </Bolak>
      )}
      {m.osonroq && (
        <Bolak nom={t('bat.osonroq')}>
          <p>{m.osonroq}</p>
        </Bolak>
      )}
      {m.qiyinroq && (
        <Bolak nom={t('bat.qiyinroq')}>
          <p>{m.qiyinroq}</p>
        </Bolak>
      )}
      {m.izoh && (
        <Bolak nom={t('bat.izoh')}>
          <p>{m.izoh}</p>
        </Bolak>
      )}
      {qoshimcha}
      <Manbalar manbalar={manbalar} idlar={m.m} />
      <Oxiri joy={joy} qoralama={qoralama} />
    </Varaqa>
  )
}

/** Kundalik odat: nomi va bogʻlangan mashgʻulotning qisqa jumlasi; toʻliq matni tugma ortida. */
export function OdatBolagi({ odat, paket, ochish }: { odat: Odat; paket: YoshPaketi; ochish(): void }) {
  const { t } = useTil()
  const m = paket.mashgulotlar[odat.mashgulot]
  if (!m) return null
  return (
    <Bolak nom={t('bat.odat')}>
      <p className="odat-nom">{odat.nomi}</p>
      <p>{m.matn}</p>
      <button type="button" className="amal-qator" onClick={ochish}>
        {t('bat.odat_qanday')} <OngStrelka size={18} />
      </button>
    </Bolak>
  )
}

export function MashgulotBatafsil({
  paket,
  id,
  soha,
  yopish,
  qoshimcha,
}: Umumiy & { id: string; soha: Soha; qoshimcha?: ReactNode }) {
  return (
    <MashgulotVaraqasi
      m={paket.mashgulotlar[id]}
      manbalar={paket.manbalar}
      joy={`mashgulot: ${id}`}
      qoralama={paket.sohalar[soha].holat === 'qoralama'}
      yopish={yopish}
      qoshimcha={qoshimcha}
    />
  )
}

/** Afsona bugungi sohadan boshqasidan ham olinishi mumkin: u turgan hamma karta qaraladi. */
export const afsonaQoralama = (paket: YoshPaketi, id: string) =>
  Object.values(paket.sohalar).some((s) => s.holat === 'qoralama' && s.afsonalar.includes(id))

export function AfsonaBatafsil({ paket, id, yopish }: Umumiy & { id: string }) {
  const { t } = useTil()
  const a = paket.afsonalar[id]
  return (
    <Varaqa sarlavha={a.matn} ustYozuv={t('bugun.q_bilib')} yopish={yopish} rasm={a.bosh}>
      <Bolak nom={t('bat.afsona')}>
        <p className="afsona-matn">{a.afsona}</p>
      </Bolak>
      <Bolak nom={t('bat.haqiqat')}>
        <p>{a.haqiqat}</p>
      </Bolak>
      {a.dalil && (
        <Bolak nom={t('bat.dalil')}>
          <p>{t(`bat.dalil_${a.dalil}`)}</p>
        </Bolak>
      )}
      <Manbalar manbalar={paket.manbalar} idlar={a.m} />
      <Oxiri joy={`afsona: ${id}`} qoralama={afsonaQoralama(paket, id)} />
    </Varaqa>
  )
}
