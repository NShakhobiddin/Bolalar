import type { Rang } from '../kontent'
import { useTil } from '../til'

/** Svetofor shakli: doira, uchburchak, kvadrat. Holat faqat rang bilan berilmaydi (CLAUDE.md). */
export function Shakl({ rang, size = 16 }: { rang: Rang; size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 16 16" aria-hidden="true" focusable="false" className={`shakl shakl-${rang}`}>
      {rang === 'yashil' && <circle cx="8" cy="8" r="6.5" />}
      {rang === 'sariq' && <path d="M8 1.6 L15 14 H1 Z" strokeLinejoin="round" />}
      {rang === 'qizil' && <rect x="2" y="2" width="12" height="12" rx="2" />}
    </svg>
  )
}

/** Holat yorligʻi: rang, shakl va soʻz birga. */
export function HolatBelgisi({ rang, matn }: { rang: Rang; matn: string }) {
  const { t } = useTil()
  return (
    <span className={`holat holat-${rang}`}>
      <Shakl rang={rang} size={18} />
      <span className="yashirin">{t(`shakl.${rang}`)}: </span>
      {matn}
    </span>
  )
}

/** Javob va natija tepasida: katta shakl va ostida holat soʻzi. */
export function KattaHolat({ rang, matn, qator }: { rang: Rang; matn: string; qator?: boolean }) {
  const { t } = useTil()
  return (
    <p className={qator ? 'katta-holat holat-qatori' : 'katta-holat'}>
      <Shakl rang={rang} size={qator ? 40 : 104} />
      <span className="yashirin">{t(`shakl.${rang}`)}: </span>
      <span>{matn}</span>
    </p>
  )
}
