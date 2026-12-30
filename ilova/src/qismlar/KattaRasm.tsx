import { useContext } from 'react'
import { KorinishKonteksti } from '../qahramon'
import { BOLA, kattaRasm } from '../rasmlar'
import { HarakatliRasm } from './HarakatliRasm'
import { Rasm } from './Rasm'

/** Nastarin osmon ustidagi katta rasm: oʻyin qadami, quchoq yoki polapon narsa bilan. `yaqin`: qadam rasmi xona fonisiz, `tinch`: harakatsiz. Bezak: maʼno jumlada. */
export function KattaRasm({ kalit, yaqin, tinch }: { kalit: string | undefined; yaqin?: boolean; tinch?: boolean }) {
  const r = kattaRasm(kalit)
  const korinish = useContext(KorinishKonteksti)
  return (
    <div className={r.tur === 'bosh' ? `katta-rasm katta-${r.nom}` : `katta-rasm katta-${r.tur}`}>
      {r.tur === 'sahna' ? <Rasm sahna={r.sahna} /> : <HarakatliRasm src={r.src} korinish={r.odamli ? korinish : ''} yaqin={yaqin && r.tur === 'qadam'} qotgan={tinch} />}
    </div>
  )
}

/** Yuz rasmi profilda tanlangan koʻrinishda: sarlavhadagi bola (asosiy) yoki «Savol»dagi tashvish yuzi. */
export function Yuz({ src = BOLA, kech }: { src?: string; kech?: boolean }) {
  return <HarakatliRasm src={src} korinish={useContext(KorinishKonteksti)} kech={kech} />
}

/** Rasm ortidagi ikki och doira. Oʻyin qadami rasmining oʻz foni bor (xona yoki hovli): unga kalit berilsa, doira chizilmaydi. */
export function Doiralar({ kalit }: { kalit?: string }) {
  if (kalit && kattaRasm(kalit).tur === 'qadam') return null
  return (
    <svg className="doiralar" viewBox="0 0 472 472" aria-hidden="true" focusable="false">
      <circle cx="236" cy="236" r="236" />
      <circle cx="236" cy="236" r="170" />
    </svg>
  )
}
