import { useState } from 'react'
import { OLCHAMLAR, type Jins, type OlchamIzohi, type OlchamPaketi, type Olcham, type Oraliq } from '../kontent'
import { useIlova } from '../kontekst'
import { telegram } from '../telegram'
import { useTil, type Tarjima } from '../til'
import { Bolak, Manbalar, Oxiri } from './Batafsil'
import { Varaqa } from './Varaqa'

const JINSLAR: Jins[] = ['qiz', 'ogil']
const BIRLIK: Record<Olcham, string> = { vazn: 'olcham.kg', boy: 'olcham.sm', bosh: 'olcham.sm' }
/** Koʻrinmas soʻz bogʻlovchi: oraliq tiredan boʻlinmasin (yigish.mjs dagi bilan bir xil). */
const BOGLOVCHI = '\u2060'

/** Oʻzbek va rus yozuvida kasr vergul bilan: 7,6. */
const son = (n: number) => n.toFixed(1).replace('.', ',')

/** Oʻlcham yoshi har doim aniq oy bilan: vazn va boʻy 3 yoshdan keyin ham oy sayin oʻzgaradi. */
function yoshMatni(oy: number, hafta: number | null, t: Tarjima): string {
  if (hafta === 0 || (hafta === null && oy === 0)) return t('yosh.yangi')
  if (hafta !== null) return t('olcham.hafta', { n: hafta })
  const y = Math.floor(oy / 12)
  const o = oy % 12
  if (y === 0) return t('yosh.oy', { n: o })
  return o === 0 ? t('yosh.yosh', { n: y }) : t('yosh.yosh_oy', { y, o })
}

interface Props {
  paket: OlchamPaketi
  oy: number
  /** 3 oygacha toʻliq haftalar soni, keyin null. */
  hafta: number | null
}

export function JinsTanlovi({ jins }: { jins: Jins | undefined }) {
  const { t } = useTil()
  const { jinsniYoz } = useIlova()
  return (
    <div className="ikki-tugma" role="group" aria-label={t('olcham.jins')}>
      {JINSLAR.map((j) => (
        <button
          key={j}
          type="button"
          className="tanlov-tugma"
          aria-pressed={j === jins}
          onClick={() => {
            telegram.titra('tanlov')
            if (j !== jins) jinsniYoz(j)
          }}
        >
          {t(`olcham.${j}`)}
        </button>
      ))}
    </div>
  )
}

/** «Oʻsish» ekrani: shu yoshdagi vazn, boʻy va bosh aylanasi oraligʻi (JSST jadvallari). */
export function Olchamlar({ paket, oy, hafta }: Props) {
  const { t } = useTil()
  const { profil } = useIlova()
  const [batafsil, setBatafsil] = useState(false)
  const { jins } = profil
  // Profil keyin 9 yoshdan oshsa, jadval tugaydi: karta chiqmaydi.
  if (hafta === null && !paket.oy.qiz.vazn[oy]) return null
  const yosh = yoshMatni(oy, hafta, t)

  const qatorlar = jins
    ? OLCHAMLAR.flatMap((olcham): { olcham: Olcham; oraliq: Oraliq }[] => {
        const oraliq = hafta === null ? paket.oy[jins][olcham][oy] : paket.hafta[jins][olcham][hafta]
        return oraliq ? [{ olcham, oraliq }] : []
      })
    : []

  return (
    <section className="karta olchamlar">
      <div className="karta-tepa">
        <h2 className="kichik-nom">{t('olcham.sarlavha')}</h2>
        <span className="hisob-yozuv">{jins ? `${t(`olcham.${jins}`)} · ${yosh}` : yosh}</span>
      </div>

      {!jins && (
        <>
          <p className="olcham-savol">{t('olcham.jins')}</p>
          <p className="eslatma-yozuv">{t('olcham.jins_nega')}</p>
          <JinsTanlovi jins={jins} />
        </>
      )}

      {jins && (
        <>
          <dl className="olcham-royxat">
            {qatorlar.map(({ olcham, oraliq }) => (
              <div key={olcham}>
                <dt>{t(`olcham.${olcham}`)}</dt>
                <dd>{t(BIRLIK[olcham], { n: `${son(oraliq[0])}–${BOGLOVCHI}${son(oraliq[2])}` })}</dd>
              </div>
            ))}
          </dl>
          <p className="olcham-izoh">{paket.matn}</p>
          <button type="button" className="matn-tugma olcham-batafsil" onClick={() => setBatafsil(true)}>
            {t('umumiy.batafsil')}
          </button>
        </>
      )}

      {batafsil && jins && (
        <OlchamBatafsil
          paket={paket}
          oy={oy}
          yosh={yosh}
          jins={jins}
          qatorlar={qatorlar}
          yopish={() => setBatafsil(false)}
        />
      )}
    </section>
  )
}

function OlchamBatafsil({
  paket,
  oy,
  yosh,
  jins,
  qatorlar,
  yopish,
}: {
  paket: OlchamPaketi
  oy: number
  yosh: string
  jins: Jins
  qatorlar: { olcham: Olcham; oraliq: Oraliq }[]
  yopish(): void
}) {
  const { t } = useTil()
  const izohlar = paket.izohlar.filter((z) => z.yosh[0] <= oy && oy <= z.yosh[1])
  const bolim = (nom: OlchamIzohi['bolim']) =>
    izohlar.filter((z) => z.bolim === nom).map((z) => <p key={z.id}>{z.matn}</p>)

  return (
    <Varaqa sarlavha={t('olcham.sarlavha')} ustYozuv={yosh} yopish={yopish}>
      <JinsTanlovi jins={jins} />
      <table className="olcham-jadval">
        <thead>
          <tr>
            <td />
            <th scope="col">{t('olcham.quyi')}</th>
            <th scope="col">{t('olcham.orta')}</th>
            <th scope="col">{t('olcham.yuqori')}</th>
          </tr>
        </thead>
        <tbody>
          {qatorlar.map(({ olcham, oraliq }) => (
            <tr key={olcham}>
              <th scope="row">
                {t(`olcham.${olcham}`)}, {t(BIRLIK[olcham], { n: '' }).trim()}
              </th>
              {oraliq.map((n, i) => (
                <td key={i}>{son(n)}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <Bolak nom={t('olcham.mano')}>{bolim('mano')}</Bolak>
      <Bolak nom={t('bat.shifokor')}>{bolim('shifokor')}</Bolak>
      <Bolak nom={t('olcham.olchash')}>{bolim('olchash')}</Bolak>
      <Manbalar manbalar={paket.manbalar} idlar={izohlar.flatMap((z) => z.m)} />
      {/* Jins va aniq yosh xabarga qoʻshilmaydi: bola maʼlumoti telefondan chiqmaydi. */}
      <Oxiri joy="oʻlchamlar" qoralama={paket.holat === 'qoralama'} />
    </Varaqa>
  )
}
