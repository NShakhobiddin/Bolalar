import { useRef, useState, type ReactNode } from 'react'
import type { Mashgulot } from '../kontent'
import { qadamKaliti } from '../rasmlar'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Bolak } from './Batafsil'
import { YopishBelgisi } from './Belgilar'
import { Doiralar, KattaRasm } from './KattaRasm'
import { useOyna } from './oyna'

interface Sahifa {
  kalit: string
  sarlavha: string
  /** Ekran oʻquvchi uchun toʻliq nom: «2-qadam, jami 3». */
  nom: string
  ichi: ReactNode
}

/**
 * Qadamma-qadam rejim: ona bola bilan oʻynayotganda telefonda bitta qadamni koʻradi.
 * Avval kerakli narsalar va xavfsizlik, keyin har qadam alohida, oxirida «osonroq /
 * qiyinroq» (bazada boʻlsa). Hech narsa saqlanmaydi va hisoblanmaydi.
 */
export function OyinRejimi({ oyin, yopish }: { oyin: Mashgulot & { id: string }; yopish(): void }) {
  const { t } = useTil()
  const oyna = useRef<HTMLDivElement>(null)
  useOyna(yopish, oyna)
  const [i, setI] = useState(0)

  const jami = oyin.qadamlar.length
  const sahifalar: Sahifa[] = [
    {
      kalit: 'tayyor',
      sarlavha: t('oyin.tayyorlaning'),
      nom: t('oyin.tayyorlaning'),
      ichi: (
        <>
          <p className="rejim-vaqt">{t('bugun.izoh_daqiqa', { n: oyin.daqiqa })}</p>
          <Bolak nom={t('bat.kerak')}>
            {oyin.materiallar.length > 0 ? (
              <ul className="nuqtali rejim-royxat">
                {oyin.materiallar.map((x) => (
                  <li key={x}>{x}</li>
                ))}
              </ul>
            ) : (
              <p>{t('oyin.materialsiz')}</p>
            )}
          </Bolak>
          {oyin.xavfsizlik && (
            <Bolak nom={t('bat.xavfsizlik')}>
              <p>{oyin.xavfsizlik}</p>
            </Bolak>
          )}
        </>
      ),
    },
    ...oyin.qadamlar.map((qadam, n) => {
      const rasm = qadamKaliti(oyin.id, n) ?? (oyin.rasm ? `narsa:${oyin.rasm}` : undefined)
      return {
        kalit: `qadam-${n}`,
        sarlavha: t('oyin.qadam', { n: n + 1 }),
        nom: t('oyin.qadam_jami', { n: n + 1, jami }),
        ichi: (
          <>
            <div className="rejim-rasm">
              <Doiralar kalit={rasm} />
              <KattaRasm kalit={rasm} />
            </div>
            <p className="rejim-qadam">{qadam}</p>
          </>
        ),
      }
    }),
  ]
  if (oyin.osonroq || oyin.qiyinroq) {
    sahifalar.push({
      kalit: 'keyin',
      sarlavha: t('oyin.keyingi_safar'),
      nom: t('oyin.keyingi_safar'),
      ichi: (
        <>
          {oyin.osonroq && (
            <Bolak nom={t('bat.osonroq')}>
              <p>{oyin.osonroq}</p>
            </Bolak>
          )}
          {oyin.qiyinroq && (
            <Bolak nom={t('bat.qiyinroq')}>
              <p>{oyin.qiyinroq}</p>
            </Bolak>
          )}
        </>
      ),
    })
  }

  const sahifa = sahifalar[i]
  const oxirgi = i === sahifalar.length - 1

  function bor(yangi: number) {
    telegram.titra('yengil')
    setI(yangi)
  }

  return (
    <div className="varaqa-parda">
      <div className="varaqa" role="dialog" aria-modal="true" aria-label={oyin.nomi} tabIndex={-1} ref={oyna}>
        <header className="kapsula-tepa varaqa-tepa">
          <div className="kapsula-nom ikki-qator">
            <h2>{sahifa.sarlavha}</h2>
            <p>{oyin.nomi}</p>
          </div>
          <button type="button" className="doira-tugma" onClick={yopish} aria-label={t('umumiy.yopish')}>
            <YopishBelgisi />
          </button>
        </header>

        <div
          className="rejim-chiziqlar"
          style={{ gridTemplateColumns: `repeat(${sahifalar.length}, minmax(0, 1fr))` }}
          aria-hidden="true"
        >
          {sahifalar.map((s, n) => (
            <span key={s.kalit} className={n <= i ? 'chiziq toliq' : 'chiziq'} />
          ))}
        </div>

        <section className="varaqa-ich rejim-ich" key={sahifa.kalit} aria-label={sahifa.nom} aria-live="polite">
          {sahifa.ichi}
        </section>

        <footer className="rejim-amallar">
          {i > 0 ? (
            <button type="button" className="oddiy-tugma" onClick={() => bor(i - 1)}>
              {t('oyin.orqaga')}
            </button>
          ) : null}
          <button type="button" className="asosiy-tugma" onClick={oxirgi ? yopish : () => bor(i + 1)}>
            {oxirgi ? t('umumiy.yopish') : t('oyin.keyingi')}
          </button>
        </footer>
      </div>
    </div>
  )
}
