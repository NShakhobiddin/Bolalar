import { useState, type CSSProperties } from 'react'
import { useIlova } from '../kontekst'
import { ranglari, tanlangan, VARIANTLAR, type Bezak, type RangBezagi, type SochBezagi } from '../qahramon'
import type { Profil } from '../saqlash'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { OdamBelgisi } from './Belgilar'
import { KattaRasm } from './KattaRasm'
import { JinsTanlovi } from './Olchamlar'

/** Namuna sahnasi bola yoshiga yaqin: oʻtirgan chaqaloq yoki tik turgan bola. */
const TIK_TURGAN_OY = 18
const NAMUNA = { chaqaloq: 'a_imo-1', bola: 't_raqs-1' }

type Kim = 'ona' | 'bola' | 'ota' | 'buvi' | 'opa'
/** Har qahramon: shakli (soch), ranglari va u koʻrinadigan namuna sahnasi. */
const KIMLAR: Record<Kim, { soch?: SochBezagi; ranglar: RangBezagi[]; namuna?: string }> = {
  ona: { soch: 'soch', ranglar: ['koylak'] },
  bola: { ranglar: ['kiyim'] },
  ota: { soch: 'ota_soch', ranglar: ['ota_koylak'], namuna: 't_arqon-2' },
  buvi: { ranglar: ['buvi_romol', 'buvi_koylak'], namuna: 'j_buvim-2' },
  opa: { soch: 'opa_soch', ranglar: ['opa_koylak'], namuna: 'a_uchdi-2' },
}

/** Naqshli mato namunasi (doira ustida). */
const NAQSH: Partial<Record<RangBezagi, string>> = {
  koylak: 'M20 8 25 20 20 32 15 20ZM7 13 10 20 7 27 4 20ZM33 13 36 20 33 27 30 20Z',
  buvi_romol:
    'M20 16.500a3.6 3.6 0 1 1 .01 0M25 20.100a3.6 3.6 0 1 1 .01 0M23.1 26a3.6 3.6 0 1 1 .01 0M16.9 26a3.6 3.6 0 1 1 .01 0M15 20.100a3.6 3.6 0 1 1 .01 0',
  buvi_koylak: 'M20 27C12 25 10 18 11 12C17 14 20 20 20 27C20 20 23 14 29 12C30 18 28 25 20 27Z',
}

/** Profil: rasmlardagi oila koʻrinishi. Bir vaqtda bitta qahramon; tanlov darhol saqlanadi. */
export function Qahramonlar({ yangila }: { yangila(p: Omit<Profil, 'v' | 'yangilangan'>): void }) {
  const { t } = useTil()
  const { profil, oylar } = useIlova()
  const { korinish, jins } = profil
  const [kim, setKim] = useState<Kim>('ona')
  const { soch, ranglar, namuna } = KIMLAR[kim]

  function tanla(bezak: Bezak, nom: string) {
    telegram.titra('tanlov')
    if (nom !== tanlangan(korinish, bezak, jins)) yangila({ ...profil, korinish: { ...korinish, [bezak]: nom } })
  }

  return (
    <section className="blok">
      <h3 className="blok-nom">
        <OdamBelgisi /> {t('qahramon.sarlavha')}
      </h3>
      <div className="qahramon-sahna">
        <KattaRasm kalit={namuna ?? (oylar < TIK_TURGAN_OY ? NAMUNA.chaqaloq : NAMUNA.bola)} />
      </div>
      <p className="blok-matn">{t('qahramon.izoh')}</p>

      <div className="kim-tanlov" role="group" aria-label={t('qahramon.sarlavha')}>
        {(Object.keys(KIMLAR) as Kim[]).map((x) => (
          <button
            key={x}
            type="button"
            aria-pressed={x === kim}
            onClick={() => {
              telegram.titra('tanlov')
              setKim(x)
            }}
          >
            {t(`qahramon.${x}`)}
          </button>
        ))}
      </div>

      {soch && (
        <div className="bezak">
          <p className="bezak-nom">{t(`qahramon.${soch}`)}</p>
          <div className="uch-tugma" role="group" aria-label={t(`qahramon.${soch}`)}>
            {VARIANTLAR[soch].map((nom) => (
              <button
                key={nom}
                type="button"
                className="tanlov-tugma"
                aria-pressed={nom === tanlangan(korinish, soch, jins)}
                onClick={() => tanla(soch, nom)}
              >
                {t(`qahramon.${soch}_${nom}`)}
              </button>
            ))}
          </div>
        </div>
      )}
      {kim === 'bola' && (
        <div className="bezak">
          <p className="bezak-nom">{t('qahramon.jins')}</p>
          <JinsTanlovi jins={jins} />
        </div>
      )}
      {ranglar.map((bezak) => {
        const hozir = tanlangan(korinish, bezak)
        return (
          <div key={bezak} className="bezak">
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
                    <circle cx="20" cy="20" r="19" />
                    {NAQSH[bezak] && <path d={NAQSH[bezak]} />}
                  </svg>
                </button>
              ))}
            </div>
          </div>
        )
      })}
    </section>
  )
}
