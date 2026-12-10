import type { Rang } from '../kontent'
import { useTil } from '../til'

/** Svetofor shakli: doira, uchburchak, kvadrat. Holat faqat rang bilan berilmaydi (CLAUDE.md). */
export function Shakl({ rang, size = 16 }: { rang: Rang; size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 16 16" aria-hidden="true" focusable="false" className="shakl">
      {rang === 'yashil' && <circle cx="8" cy="8" r="6.5" />}
      {rang === 'sariq' && <path d="M8 1.6 L15 14 H1 Z" strokeLinejoin="round" />}
      {rang === 'qizil' && <rect x="2" y="2" width="12" height="12" rx="2" />}
    </svg>
  )
}

/** Holat yorligʻi: rang, shakl va soʻz birga. */
export function HolatBelgisi({ rang, matn, katta }: { rang: Rang; matn: string; katta?: boolean }) {
  const { t } = useTil()
  return (
    <span className={`holat holat-${rang}${katta ? ' holat-katta' : ''}`}>
      <Shakl rang={rang} size={katta ? 18 : 16} />
      <span className="yashirin">{t(`shakl.${rang}`)}: </span>
      {matn}
    </span>
  )
}
