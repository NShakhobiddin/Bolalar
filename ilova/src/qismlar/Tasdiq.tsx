import { useRef } from 'react'
import { useTil } from '../til'
import { useOyna } from './oyna'

interface Props {
  matn: string
  /** Tasdiqlash tugmasidagi yozuv: «Ha, oʻchirish». */
  ha: string
  /** Rad etish tugmasi; berilmasa «Bekor qilish». Berilsa, asosiy (qora) tugma shu boʻladi: toʻgʻri yoʻl rad etish. */
  yoq?: string
  javob(tasdiqlandi: boolean): void
}

/**
 * Qaytarib boʻlmaydigan amal yoki shubhali sana oldidan soʻrov. Brauzerning `confirm` oynasi oʻrniga:
 * u Telegram ichida va baʼzi brauzerlarda ochilmaydi.
 */
export function Tasdiq({ matn, ha, yoq, javob }: Props) {
  const { t } = useTil()
  const bekor = useRef<HTMLButtonElement>(null)
  useOyna(() => javob(false), bekor)

  const haTugma = (
    <button type="button" className={yoq ? 'oddiy-tugma' : 'asosiy-tugma'} onClick={() => javob(true)}>
      {ha}
    </button>
  )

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
          {yoq && haTugma}
          <button type="button" className={yoq ? 'asosiy-tugma' : 'oddiy-tugma'} onClick={() => javob(false)} ref={bekor}>
            {yoq ?? t('umumiy.bekor')}
          </button>
          {!yoq && haTugma}
        </div>
      </div>
    </div>
  )
}
