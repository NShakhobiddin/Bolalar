import type { CSSProperties } from 'react'
import { useIlova } from '../kontekst'
import { ranglari, tanlangan, VARIANTLAR, type Bezak } from '../qahramon'
import type { Profil } from '../saqlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { OdamBelgisi } from './Belgilar'
import { KattaRasm } from './KattaRasm'
import { JinsTanlovi } from './Olchamlar'

/** Namuna sahnasi bola yoshiga yaqin: oʻtirgan chaqaloq yoki tik turgan bola. */
const TIK_TURGAN_OY = 18
const NAMUNA = { chaqaloq: 'a_imo-1', bola: 't_raqs-1' }

/** Profil: oʻyin rasmlaridagi ona va bola koʻrinishi. Tanlov darhol saqlanadi. */
export function Qahramonlar({ yangila }: { yangila(p: Omit<Profil, 'v' | 'yangilangan'>): void }) {
  const { t } = useTil()
  const { profil, oylar } = useIlova()
  const { korinish, jins } = profil

  function tanla(bezak: Bezak, nom: string) {
    telegram.titra('tanlov')
    if (nom !== tanlangan(korinish, bezak)) yangila({ ...profil, korinish: { ...korinish, [bezak]: nom } })
  }

  const ranglar = (bezak: 'koylak' | 'kiyim') => {
    const hozir = tanlangan(korinish, bezak)
    return (
      <div className="bezak">
        <p className="bezak-nom">
          {t(`qahramon.${bezak}`)} <span>{t(`qahramon.${bezak}_${hozir}`)}</span>
        </p>
        <div className="bezak-ranglar" role="group" aria-label={t(`qahramon.${bezak}`)}>
          {VARIANTLAR[bezak].map((nom) => (
            <button
              key={nom}
              type="button"
              className={`bezak-rang bezak-${bezak}`}
              aria-pressed={nom === hozir}
              aria-label={t(`qahramon.${bezak}_${nom}`)}
              onClick={() => tanla(bezak, nom)}
            >
              <svg viewBox="0 0 40 40" style={ranglari(bezak, nom) as CSSProperties} aria-hidden="true" focusable="false">
                <circle cx="20" cy="20" r="20" />
                {bezak === 'koylak' && <path d="M20 8 25 20 20 32 15 20ZM7 13 10 20 7 27 4 20ZM33 13 36 20 33 27 30 20Z" />}
              </svg>
            </button>
          ))}
        </div>
      </div>
    )
  }

  const soch = tanlangan(korinish, 'soch')
  return (
    <section className="blok">
      <h3 className="blok-nom">
        <OdamBelgisi /> {t('qahramon.sarlavha')}
      </h3>
      <div className="qahramon-sahna">
        <KattaRasm kalit={oylar < TIK_TURGAN_OY ? NAMUNA.chaqaloq : NAMUNA.bola} />
      </div>
      <p className="blok-matn">{t('qahramon.izoh')}</p>

      <div className="bezak">
        <p className="bezak-nom">{t('qahramon.soch')}</p>
        <div className="uch-tugma" role="group" aria-label={t('qahramon.soch')}>
          {VARIANTLAR.soch.map((nom) => (
            <button key={nom} type="button" className="tanlov-tugma" aria-pressed={nom === soch} onClick={() => tanla('soch', nom)}>
              {t(`qahramon.soch_${nom}`)}
            </button>
          ))}
        </div>
      </div>
      {ranglar('koylak')}
      <div className="bezak">
        <p className="bezak-nom">{t('qahramon.jins')}</p>
        <JinsTanlovi jins={jins} />
      </div>
      {ranglar('kiyim')}
    </section>
  )
}
