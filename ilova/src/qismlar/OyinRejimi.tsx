import { useRef, useState, type ReactNode } from 'react'
import type { Mashgulot } from '../kontent'
import { qadamRasmi } from '../rasmlar'
import { telegram } from '../telegram'
import { useTil } from '../til'
import { Bolak } from './Batafsil'
import { ChapStrelka, YopishBelgisi } from './Belgilar'
import { Doiralar, KattaRasm } from './KattaRasm'
import { useOyna } from './oyna'

interface Sahifa {
  kalit: string
  sarlavha: string
  /** Ekran oʻquvchi uchun toʻliq nom: «2-qadam, jami 3». */
  nom: string
  /** Qaysi qadamning rasmi koʻrinadi. */
  qadam: number
  ichi: ReactNode
}

/**
 * Qadamma-qadam rejim: ona bola bilan oʻynayotganda telefonda bitta qadamni koʻradi.
 * Avval xavfsizlik va kerakli narsalar, keyin har qadam alohida, oxirida «osonroq /
 * qiyinroq» (bazada boʻlsa). Tepada rasm, pastda oq varaqda matn va tugmalar. Hech narsa saqlanmaydi va hisoblanmaydi.
 */
export function OyinRejimi({ oyin, yopish }: { oyin: Mashgulot & { id: string }; yopish(): void }) {
  const { t } = useTil()
  const oyna = useRef<HTMLDivElement>(null)
  const [i, setI] = useState(0)
  // Telegram «Orqaga»si pastdagi dumaloq tugma kabi oldingi qadamga qaytaradi, birinchi varaqda va Esc bilan yopadi.
  useOyna((esc) => (esc || i === 0 ? yopish() : bor(i - 1)), oyna)

  const jami = oyin.qadamlar.length
  const sahifalar: Sahifa[] = [
    {
      kalit: 'tayyor',
      sarlavha: t('oyin.tayyorlaning'),
      nom: t('oyin.tayyorlaning'),
      qadam: 0,
      ichi: (
        <>
          <p className="rejim-vaqt">{t('bugun.izoh_daqiqa', { n: oyin.daqiqa })}</p>
          {/* Xavfsizlik birinchi: past ekranda pastda qolib ketmasin (narsalar «Oʻyin» ekranida ham bor). */}
          {oyin.xavfsizlik && (
            <Bolak nom={t('bat.xavfsizlik')}>
              <p>{oyin.xavfsizlik}</p>
            </Bolak>
          )}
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
        </>
      ),
    },
    ...oyin.qadamlar.map((qadam, n) => ({
      kalit: `qadam-${n}`,
      sarlavha: t('oyin.qadam', { n: n + 1 }),
      nom: t('oyin.qadam_jami', { n: n + 1, jami }),
      qadam: n,
      ichi: <p className={qadam.length > 80 ? 'rejim-qadam rejim-qadam-uzun' : 'rejim-qadam'}>{qadam}</p>,
    })),
  ]
  if (oyin.osonroq || oyin.qiyinroq) {
    sahifalar.push({
      kalit: 'keyin',
      sarlavha: t('oyin.keyingi_safar'),
      nom: t('oyin.keyingi_safar'),
      qadam: jami - 1,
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
      <div className="varaqa rejim" role="dialog" aria-modal="true" aria-label={oyin.nomi} tabIndex={-1} ref={oyna}>
        <header className="rejim-tepa">
          <h2>{oyin.nomi}</h2>
          <button type="button" className="doira-tugma doira-oq" onClick={yopish} aria-label={t('umumiy.yopish')}>
            <YopishBelgisi />
          </button>
        </header>

        <div className="rejim-chiziqlar" aria-hidden="true">
          {sahifalar.map((s, n) => (
            <span key={s.kalit} className={n <= i ? 'chiziq toliq' : 'chiziq'} />
          ))}
        </div>

        <div className="rejim-rasm">
          <Doiralar />
          <KattaRasm key={sahifa.qadam} kalit={qadamRasmi(oyin, sahifa.qadam)} yaqin />
        </div>

        <div className="rejim-varaq">
          <section className="rejim-ich" key={sahifa.kalit} aria-label={sahifa.nom} aria-live="polite">
            <h3 className="rejim-nom">{sahifa.sarlavha}</h3>
            {sahifa.ichi}
          </section>
          <footer className="rejim-amallar">
            {i > 0 && (
              <button type="button" className="doira-tugma rejim-orqaga" onClick={() => bor(i - 1)} aria-label={t('oyin.orqaga')}>
                <ChapStrelka />
              </button>
            )}
            <button type="button" className="asosiy-tugma" onClick={oxirgi ? yopish : () => bor(i + 1)}>
              {oxirgi ? t('umumiy.yopish') : t('oyin.keyingi')}
            </button>
          </footer>
        </div>
      </div>
    </div>
  )
}
