import { useRef, type ReactNode } from 'react'
import type { Rang } from '../kontent'
import { useTil } from '../til'
import { YopishBelgisi } from './Belgilar'
import { KattaRasm } from './KattaRasm'
import { useOyna } from './oyna'

interface Props {
  sarlavha: string
  yopish(): void
  children: ReactNode
  /** Tepadagi kichik yozuv (yoʻnalish, yosh). */
  ustYozuv?: string
  /** Sarlavha ustidagi katta rasm kaliti (kontent/bosh-rasmlar.json). */
  rasm?: string
  /** Oyna tepasining svetofor tusi (javob oynasi). */
  tus?: Rang
}

/**
 * Toʻliq ekranli oyna: «Batafsil», «Savol» javobi, profil, xato haqida xabar.
 * Telegram «Orqaga» tugmasi va Esc bilan yopiladi; fokus oynaga oʻtadi va qaytadi.
 */
export function Varaqa({ sarlavha, ustYozuv, rasm, tus, yopish, children }: Props) {
  const { t } = useTil()
  const oyna = useRef<HTMLDivElement>(null)
  useOyna(yopish, oyna)
  // Javobda asosiysi holat, profil va xabarda shaklning oʻzi: sarlavha kapsulada turadi.
  const tepada = tus != null || !ustYozuv

  return (
    <div className="varaqa-parda">
      <div
        className={tus ? `varaqa tus-${tus}` : 'varaqa'}
        role="dialog"
        aria-modal="true"
        aria-label={sarlavha}
        tabIndex={-1}
        ref={oyna}
      >
        <header className="kapsula-tepa varaqa-tepa">
          {tepada ? (
            <div className="kapsula-nom ikki-qator">
              <h2>{sarlavha}</h2>
              {ustYozuv && <p>{ustYozuv}</p>}
            </div>
          ) : (
            <p className="kapsula-nom">{ustYozuv}</p>
          )}
          <button type="button" className="doira-tugma" onClick={yopish} aria-label={t('umumiy.yopish')}>
            <YopishBelgisi />
          </button>
        </header>
        <div className="varaqa-ich">
          {rasm && (
            <div className="varaqa-rasm">
              <KattaRasm kalit={rasm} />
            </div>
          )}
          {!tepada && <h2 className={sarlavha.length > 62 ? 'varaqa-nom varaqa-nom-uzun' : 'varaqa-nom'}>{sarlavha}</h2>}
          {children}
        </div>
      </div>
    </div>
  )
}
