import { useEffect, useLayoutEffect, useRef, useState, type KeyboardEvent } from 'react'
import { telegram } from '../telegram'

export interface GildirakBandi {
  qiymat: number
  matn: string
}

interface Props {
  /** Ekran oʻqigich uchun nom: «Kun», «Oy», «Yil». */
  nom: string
  bandlar: GildirakBandi[]
  qiymat: number
  ozgar(qiymat: number): void
}

/** Aylantirish toʻxtagach qiymat shuncha vaqtdan keyin olinadi (inersiya tugashini kutadi). */
const TINCH_MS = 120

const TUGMA_QADAMI: Record<string, (i: number, oxiri: number) => number> = {
  ArrowUp: (i) => i - 1,
  ArrowDown: (i) => i + 1,
  PageUp: (i) => i - 5,
  PageDown: (i) => i + 5,
  Home: () => 0,
  End: (_, oxiri) => oxiri,
}

/**
 * Barmoq bilan aylantiriladigan tanlov: ustun qatorma-qator suriladi (scroll-snap),
 * oʻrtadagi qator tanlangan. Qatorni bosish ham uni tanlaydi. Klaviatura: ↑ ↓,
 * PageUp/PageDown, Home/End. Qator balandligi CSS dan oʻlchanadi (uslub.css, --qator).
 */
export function Gildirak({ nom, bandlar, qiymat, ozgar }: Props) {
  const ref = useRef<HTMLDivElement>(null)
  const indeks = Math.max(0, bandlar.findIndex((b) => b.qiymat === qiymat))
  const [markaz, setMarkaz] = useState(indeks)
  const markazRef = useRef(indeks)
  const taymer = useRef(0)
  const birinchi = useRef(true)
  const songgi = useRef({ bandlar, qiymat, ozgar })

  useLayoutEffect(() => {
    songgi.current = { bandlar, qiymat, ozgar }
  })

  function qator(): number {
    return ref.current?.querySelector('li')?.offsetHeight || 1
  }

  // Qiymat tashqaridan oʻzgarsa (birinchi chizish, klaviatura, kun qisqargan oy) — oʻsha qatorga.
  useLayoutEffect(() => {
    const el = ref.current
    if (!el) return
    const h = qator()
    if (Math.round(el.scrollTop / h) !== indeks) {
      el.scrollTo({ top: indeks * h, behavior: birinchi.current ? 'auto' : 'smooth' })
    }
    birinchi.current = false
  }, [indeks])

  useEffect(() => () => window.clearTimeout(taymer.current), [])

  function aylandi() {
    const el = ref.current
    if (!el) return
    const oxiri = songgi.current.bandlar.length - 1
    const i = Math.min(oxiri, Math.max(0, Math.round(el.scrollTop / qator())))
    if (i !== markazRef.current) {
      markazRef.current = i
      setMarkaz(i)
      telegram.titra('tanlov')
    }
    window.clearTimeout(taymer.current)
    taymer.current = window.setTimeout(() => {
      const { bandlar: b, qiymat: q, ozgar: o } = songgi.current
      if (b[i] && b[i].qiymat !== q) o(b[i].qiymat)
    }, TINCH_MS)
  }

  function tugma(e: KeyboardEvent) {
    const qadam = TUGMA_QADAMI[e.key]
    if (!qadam) return
    e.preventDefault()
    const oxiri = bandlar.length - 1
    const b = bandlar[Math.min(oxiri, Math.max(0, qadam(indeks, oxiri)))]
    if (b && b.qiymat !== qiymat) ozgar(b.qiymat)
  }

  return (
    <div
      ref={ref}
      className="gildirak"
      role="spinbutton"
      tabIndex={0}
      aria-label={nom}
      aria-valuenow={qiymat}
      aria-valuetext={bandlar[indeks]?.matn}
      onScroll={aylandi}
      onKeyDown={tugma}
    >
      <ul aria-hidden="true">
        {bandlar.map((b, i) => (
          <li
            key={b.qiymat}
            className={i === markaz ? 'markazda' : undefined}
            onClick={() => b.qiymat !== qiymat && ozgar(b.qiymat)}
          >
            {b.matn}
          </li>
        ))}
      </ul>
    </div>
  )
}
