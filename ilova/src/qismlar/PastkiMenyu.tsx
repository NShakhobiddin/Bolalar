import type { ComponentType } from 'react'
import { BugunBelgisi, OsishBelgisi, SavolBelgisi } from './Belgilar'

export type Bolim = 'bugun' | 'savol' | 'osish'

const BANDLAR: { id: Bolim; nom: string; Belgi: ComponentType<{ size?: number }> }[] = [
  { id: 'bugun', nom: 'Bugun', Belgi: BugunBelgisi },
  { id: 'savol', nom: 'Savol', Belgi: SavolBelgisi },
  { id: 'osish', nom: 'Oʻsish', Belgi: OsishBelgisi },
]

interface Props {
  faol: Bolim
  xabarBer: (matn: string) => void
}

/** Pastki menyu: faqat uch band (CLAUDE.md). 1-bosqichda faqat «Bugun» ishlaydi. */
export function PastkiMenyu({ faol, xabarBer }: Props) {
  return (
    <nav className="menyu" aria-label="Asosiy menyu">
      {BANDLAR.map(({ id, nom, Belgi }) => (
        <button
          key={id}
          type="button"
          className="menyu-band"
          aria-current={id === faol ? 'page' : undefined}
          onClick={() => {
            if (id !== faol) xabarBer(`«${nom}» boʻlimi hali tayyor emas`)
          }}
        >
          <Belgi />
          <span>{nom}</span>
        </button>
      ))}
    </nav>
  )
}
