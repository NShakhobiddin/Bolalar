import { useCallback, useEffect, useState, type CSSProperties } from 'react'
import type { BugunKartasi } from './kontent'
import { Bugun } from './qismlar/Bugun'
import { PastkiMenyu } from './qismlar/PastkiMenyu'

interface Props {
  karta: BugunKartasi
  yosh: string
}

const XABAR_VAQTI_MS = 2600

export function Ilova({ karta, yosh }: Props) {
  const [xabar, setXabar] = useState<{ matn: string; kalit: number } | null>(null)
  const xabarBer = useCallback((matn: string) => setXabar({ matn, kalit: Date.now() }), [])

  useEffect(() => {
    if (!xabar) return
    const taymer = window.setTimeout(() => setXabar(null), XABAR_VAQTI_MS)
    return () => window.clearTimeout(taymer)
  }, [xabar])

  // Ekran foni kun sohasining och rangi (docs/konsepsiya.md).
  const fon = { '--fon': `var(--${karta.qita}-fon)` } as CSSProperties

  return (
    <div className="ekran" style={fon}>
      <Bugun karta={karta} yosh={yosh} xabarBer={xabarBer} />
      <PastkiMenyu faol="bugun" xabarBer={xabarBer} />
      <p className={xabar ? 'xabar korinadi' : 'xabar'} role="status" aria-live="polite">
        {xabar?.matn ?? ''}
      </p>
    </div>
  )
}
