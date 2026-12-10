import { useRef } from 'react'
import { useTil } from '../til'
import { useOyna } from './oyna'

interface Props {
  matn: string
  /** Tasdiqlash tugmasidagi yozuv: «Ha, oʻchirish». */
  ha: string
  javob(tasdiqlandi: boolean): void
}

/**
 * Qaytarib boʻlmaydigan amal oldidan soʻrov. Brauzerning `confirm` oynasi oʻrniga:
 * u Telegram ichida va baʼzi brauzerlarda ochilmaydi.
 */
export function Tasdiq({ matn, ha, javob }: Props) {
  const { t } = useTil()
  const bekor = useRef<HTMLButtonElement>(null)
  useOyna(() => javob(false), bekor)

  return (
    <div
      className="tasdiq-parda"
      onClick={(e) => {
        if (e.target === e.currentTarget) javob(false)
      }}
    >
      <div className="tasdiq" role="alertdialog" aria-modal="true" aria-describedby="tasdiq-matn">
        <p id="tasdiq-matn" className="tasdiq-matn">
          {matn}
        </p>
        <div className="tasdiq-tugmalar">
          <button type="button" className="oddiy-tugma" onClick={() => javob(false)} ref={bekor}>
            {t('umumiy.bekor')}
          </button>
          <button type="button" className="asosiy-tugma" onClick={() => javob(true)}>
            {ha}
          </button>
        </div>
      </div>
    </div>
  )
}
