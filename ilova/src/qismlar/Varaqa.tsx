import { useRef, type ReactNode } from 'react'
import { useTil } from '../til'
import { YopishBelgisi } from './Belgilar'
import { useOyna } from './oyna'

interface Props {
  sarlavha: string
  yopish(): void
  children: ReactNode
  /** Sarlavha ostidagi kichik yozuv (soha, yosh). */
  ustYozuv?: string
}

/**
 * Toʻliq ekranli oyna: «Batafsil», profil, xato haqida xabar.
 * Telegram «Orqaga» tugmasi va Esc bilan yopiladi; fokus oynaga oʻtadi va qaytadi.
 */
export function Varaqa({ sarlavha, ustYozuv, yopish, children }: Props) {
  const { t } = useTil()
  const oyna = useRef<HTMLDivElement>(null)
  useOyna(yopish, oyna)

  return (
    <div className="varaqa-parda">
      <div className="varaqa" role="dialog" aria-modal="true" aria-label={sarlavha} tabIndex={-1} ref={oyna}>
        <header className="varaqa-tepa">
          <div className="varaqa-nom">
            {ustYozuv && <p className="varaqa-ust">{ustYozuv}</p>}
            <h2>{sarlavha}</h2>
          </div>
          <button type="button" className="dumaloq" onClick={yopish} aria-label={t('umumiy.yopish')}>
            <YopishBelgisi />
          </button>
        </header>
        <div className="varaqa-ich">{children}</div>
      </div>
    </div>
  )
}
