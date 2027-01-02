import { useEffect, useRef, useState } from 'react'
import aloqa from '../../../kontent/aloqa.json'
import { TILLAR } from '../kontent'
import { useIlova, type ProfilJoyi } from '../kontekst'
import { saqlash, type Profil as ProfilTuri } from '../saqlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { BolaShakli } from './BolaShakli'
import { QalqonBelgisi, QongiroqBelgisi, SavatBelgisi, SuhbatBelgisi, TilBelgisi, XatBelgisi } from './Belgilar'
import { Logo } from './Logo'
import { Qahramonlar } from './Qahramonlar'
import { Varaqa } from './Varaqa'

interface Props {
  /** Ochilganda shu blok koʻrinib tursin. */
  joy?: ProfilJoyi
  yopish(): void
  yangila(p: Omit<ProfilTuri, 'v' | 'yangilangan'>): void
  /** Hamma maʼlumot oʻchirilgach chaqiriladi (F5). */
  ochirildi(): void
}

const VERSIYA = '0.2'

/** Profil: bola, qahramonlar, til, kunlik eslatma, xato haqida xabar, maʼlumotni oʻchirish (TZ 5.6). */
export function Profil({ joy, yopish, yangila, ochirildi }: Props) {
  const { til, t } = useTil()
  const { profil, xabarBer, tasdiq, xatoHaqida } = useIlova()
  const serverBor = telegram.serverBor()
  const [eslatma, setEslatma] = useState<boolean | null>(null)
  const [band, setBand] = useState(false)
  const eslatmaBloki = useRef<HTMLElement>(null)

  useEffect(() => {
    if (joy === 'eslatma') eslatmaBloki.current?.scrollIntoView({ block: 'center' })
  }, [joy])

  useEffect(() => {
    if (!serverBor) return
    let bekor = false
    telegram.server<{ eslatma: boolean }>('holat').then(
      (h) => !bekor && setEslatma(Boolean(h.eslatma)),
      () => !bekor && setEslatma(null),
    )
    return () => {
      bekor = true
    }
  }, [serverBor])

  async function eslatmaniOzgartir() {
    if (band) return
    const yoq = !eslatma
    setBand(true)
    try {
      if (yoq && !(await telegram.yozishRuxsati())) throw new Error('ruxsat berilmadi')
      const h = await telegram.server<{ eslatma: boolean }>('eslatma', { yoq, til })
      setEslatma(Boolean(h.eslatma))
      telegram.titra('tayyor')
    } catch {
      xabarBer(t('profil.eslatma_xato'))
    } finally {
      setBand(false)
    }
  }

  async function ochir() {
    if (!(await tasdiq(t('profil.ochirish_savol'), t('profil.ochirish_ha')))) return
    try {
      await saqlash.hammasiniOchir()
    } catch {
      xabarBer(t('profil.ochirish_xato'))
      return
    }
    if (serverBor) await telegram.server('ochirish').catch(() => xabarBer(t('profil.eslatma_xato')))
    ochirildi()
  }

  return (
    <Varaqa sarlavha={t('profil.sarlavha')} yopish={yopish}>
      <section className="blok">
        <h3 className="blok-nom">{t('profil.bola')}</h3>
        <BolaShakli
          boshlangich={{ ism: profil.ism, tugilgan: profil.tugilgan }}
          tugmaMatni={t('umumiy.saqlash')}
          saqla={(m) => {
            yangila({ ...profil, ...m })
            xabarBer(t('profil.saqlandi'))
          }}
        />
        {!saqlash.bulutda() && <p className="eslatma-yozuv">{t('profil.zaxira')}</p>}
      </section>

      <Qahramonlar yangila={yangila} />

      {TILLAR.length > 1 && (
        <section className="blok">
          <h3 className="blok-nom">
            <TilBelgisi /> {t('profil.til')}
          </h3>
          <div className="ikki-tugma" role="group" aria-label={t('profil.til')}>
            {TILLAR.map((kod) => (
              <button
                key={kod}
                type="button"
                className="tanlov-tugma"
                aria-pressed={kod === til}
                onClick={() => kod !== til && yangila({ ...profil, til: kod })}
              >
                {t(`profil.til_${kod}`)}
              </button>
            ))}
          </div>
        </section>
      )}

      <section className="blok" ref={eslatmaBloki}>
        <h3 className="blok-nom">
          <QongiroqBelgisi /> {t('profil.eslatma')}
        </h3>
        <div className="qator-orasi">
          <p className="blok-matn">{serverBor ? t('profil.eslatma_izoh') : t('profil.eslatma_yoq')}</p>
          <button
            type="button"
            className="ulagich"
            role="switch"
            aria-checked={eslatma === true}
            aria-label={t('profil.eslatma')}
            disabled={!serverBor || band}
            onClick={eslatmaniOzgartir}
          >
            <span className="ulagich-dona" />
          </button>
        </div>
      </section>

      <section className="blok">
        <h3 className="blok-nom">
          <QalqonBelgisi /> {t('profil.ogohlantirish')}
        </h3>
        <ul className="nuqtali">
          <li>{t('kirish.ogoh1')}</li>
          <li>{t('kirish.ogoh2')}</li>
          <li>{t('kirish.ogoh3')}</li>
        </ul>
        <p className="blok-matn">{t('profil.haqida_matn')}</p>
      </section>

      <div className="amal-royxat">
        {aloqa.akkaunt && (
          <button type="button" className="amal-qator" onClick={() => telegram.suhbatniOch(aloqa.akkaunt)}>
            <SuhbatBelgisi /> {t('profil.aloqa')}
          </button>
        )}
        <button type="button" className="amal-qator" onClick={() => xatoHaqida('profil')}>
          <XatBelgisi /> {t('profil.xato')}
        </button>
        <button type="button" className="amal-qator xavfli" onClick={ochir}>
          <SavatBelgisi /> {t('profil.ochirish')}
        </button>
      </div>

      <div className="haqida">
        <Logo />
        {aloqa.dasturchi && <p className="versiya">{t('profil.dasturchi', { nom: aloqa.dasturchi })}</p>}
        <p className="versiya">{t('profil.versiya', { v: VERSIYA })}</p>
      </div>
    </Varaqa>
  )
}
