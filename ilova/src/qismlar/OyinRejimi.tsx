import { useRef, useState, type ReactNode } from 'react'
import type { Oyin } from '../kontent'
import { narsaliSahna, oyinQadamRasmi } from '../rasmlar'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Bolak } from './Batafsil'
import { YopishBelgisi } from './Belgilar'
import { HarakatliRasm } from './HarakatliRasm'
import { useOyna } from './oyna'
import { Rasm } from './Rasm'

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
export function OyinRejimi({ oyin, yopish }: { oyin: Oyin; yopish(): void }) {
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
            <section className="bolak ogoh-quti">
              <h3 className="bolak-nom">{t('bat.xavfsizlik')}</h3>
              <p>{oyin.xavfsizlik}</p>
            </section>
          )}
        </>
      ),
    },
    ...oyin.qadamlar.map((qadam, n) => {
      const rasm = oyinQadamRasmi(oyin.id, n)
      return {
        kalit: `qadam-${n}`,
        sarlavha: t('oyin.qadam', { n: n + 1 }),
        nom: t('oyin.qadam_jami', { n: n + 1, jami }),
        ichi: (
          <>
            <p className="rejim-qadam">{qadam}</p>
            <div className={rasm ? 'rejim-rasm odamli' : 'rejim-rasm'}>
              <div className="sahna">{rasm ? <HarakatliRasm src={rasm} /> : <Rasm sahna={narsaliSahna(oyin.rasm)} />}</div>
            </div>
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
        <header className="varaqa-tepa">
          <div className="varaqa-nom">
            <p className="varaqa-ust">{oyin.nomi}</p>
            <h2>{sahifa.sarlavha}</h2>
          </div>
          <button type="button" className="dumaloq" onClick={yopish} aria-label={t('umumiy.yopish')}>
            <YopishBelgisi />
          </button>
        </header>

        <div
          className="chiziqlar rejim-chiziqlar"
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
          ) : (
            <span />
          )}
          <button type="button" className="asosiy-tugma" onClick={oxirgi ? yopish : () => bor(i + 1)}>
            {oxirgi ? t('umumiy.yopish') : t('oyin.keyingi')}
          </button>
        </footer>
      </div>
    </div>
  )
}
