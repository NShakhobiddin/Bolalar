import type { ComponentType } from 'react'
import { useTil } from '../til'
import { BugunBelgisi, OsishBelgisi, OyinBelgisi, SavolBelgisi } from './Belgilar'

export type Bolim = 'bugun' | 'oyin' | 'savol' | 'osish'

const BANDLAR: { id: Bolim; Belgi: ComponentType<{ size?: number }> }[] = [
  { id: 'bugun', Belgi: BugunBelgisi },
  { id: 'oyin', Belgi: OyinBelgisi },
  { id: 'savol', Belgi: SavolBelgisi },
  { id: 'osish', Belgi: OsishBelgisi },
]

/** Pastki menyu: toʻrt band (CLAUDE.md; «Oʻyin» egasi qarori bilan qoʻshilgan, docs/qarorlar.md). */
export function PastkiMenyu({ faol, tanla }: { faol: Bolim; tanla(b: Bolim): void }) {
  const { t } = useTil()
  return (
    <nav className="menyu" aria-label={t('menyu.nom')}>
      <div className="menyu-ich">
        {BANDLAR.map(({ id, Belgi }) => (
        <button
          key={id}
          type="button"
          className="menyu-band"
          aria-current={id === faol ? 'page' : undefined}
          onClick={() => tanla(id)}
        >
          <Belgi />
          <span>{t(`menyu.${id}`)}</span>
        </button>
        ))}
      </div>
    </nav>
  )
}
