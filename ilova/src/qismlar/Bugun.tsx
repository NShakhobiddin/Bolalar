import { useRef, useState, type KeyboardEvent } from 'react'
import type { BugunKartasi } from '../kontent'
import { sahnaniTop } from '../rasmlar'
import { OngStrelka } from './Belgilar'
import { Rasm } from './Rasm'

interface Props {
  karta: BugunKartasi
  /** Bola chipidagi yozuv, masalan «2 yosh». */
  yosh: string
  xabarBer: (matn: string) => void
}

/**
 * «Bugun» ekrani: bitta karta, uch varaq. Varaqlar barmoq bilan suriladi
 * (brauzerning oʻz aylantirishi, scroll-snap) yoki sariq tugma bilan almashadi.
 */
export function Bugun({ karta, yosh, xabarBer }: Props) {
  const [faol, setFaol] = useState(0)
  const lenta = useRef<HTMLDivElement>(null)
  const soni = karta.varaqlar.length
  const oxirgi = faol === soni - 1

  function borish(i: number) {
    const el = lenta.current
    if (!el) return
    const tinch = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    el.scrollTo({ left: i * el.clientWidth, behavior: tinch ? 'auto' : 'smooth' })
  }

  function aylantirilganda() {
    const el = lenta.current
    if (!el || el.clientWidth === 0) return
    const i = Math.round(el.scrollLeft / el.clientWidth)
    setFaol(Math.min(soni - 1, Math.max(0, i)))
  }

  function tugmaBosilganda(e: KeyboardEvent<HTMLDivElement>) {
    if (e.key === 'ArrowRight') {
      e.preventDefault()
      borish(Math.min(soni - 1, faol + 1))
    } else if (e.key === 'ArrowLeft') {
      e.preventDefault()
      borish(Math.max(0, faol - 1))
    }
  }

  return (
    <main className="bugun">
      <header className="bugun-tepa">
        <div className="chiziqlar" aria-hidden="true">
          {karta.varaqlar.map((v, i) => (
            <span key={v.tur} className={i <= faol ? 'chiziq toliq' : 'chiziq'} />
          ))}
        </div>
        <div className="tepa-qator">
          <span className="chip">{yosh}</span>
          {karta.holat === 'qoralama' && (
            <button
              type="button"
              className="qoralama"
              onClick={() => xabarBer('Matnlarni mutaxassis hali tekshirmagan')}
            >
              Qoralama
            </button>
          )}
          <span className="hisob">
            <span className="yashirin">Varaq </span>
            {faol + 1}/{soni}
          </span>
        </div>
      </header>

      <div
        ref={lenta}
        className="varaqlar"
        onScroll={aylantirilganda}
        onKeyDown={tugmaBosilganda}
        tabIndex={0}
        role="region"
        aria-roledescription="karusel"
        aria-label="Bugungi karta"
      >
        {karta.varaqlar.map((v, i) => (
          <section
            key={v.tur}
            className="varaq"
            aria-roledescription="varaq"
            aria-label={`${i + 1}-varaq, jami ${soni}`}
            aria-hidden={i !== faol}
          >
            <div className="rasm-joyi">
              <Rasm sahna={sahnaniTop(karta.id, karta.qita, v.tur)} />
            </div>
            <div className="matn-blok">
              <span className="yorliq">{v.yorliq}</span>
              <p className="jumla">{v.matn}</p>
              <p className="izoh">{v.izoh}</p>
            </div>
          </section>
        ))}
      </div>

      <div className="amallar">
        <button
          type="button"
          className="batafsil"
          onClick={() => xabarBer('Batafsil sahifasi hali tayyor emas')}
        >
          Batafsil
        </button>
        <button
          type="button"
          className="keyingi"
          aria-label={oxirgi ? 'Birinchi varaqqa qaytish' : 'Keyingi varaq'}
          onClick={() => borish(oxirgi ? 0 : faol + 1)}
        >
          <OngStrelka />
        </button>
      </div>
    </main>
  )
}
