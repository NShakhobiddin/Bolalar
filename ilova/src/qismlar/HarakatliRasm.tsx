import { useEffect, useMemo, useRef, useState } from 'react'
import { rasmniMosla } from '../qahramon'

const TINCH = '(prefers-reduced-motion: reduce)'

interface Props {
  src: string
  /** Qahramonlar koʻrinishi (qahramon.ts, korinishCss). Boʻsh: rasm oʻz holicha. */
  korinish: string
  /** Xona fonisiz, odamlarga yaqin koʻrinish: «Bugun» kartasi. */
  yaqin?: boolean
  /** Harakatsiz kadr: kichik qadam kartalari. */
  qotgan?: boolean
  /** Uzun roʻyxatda: rasm ekranga yaqinlashgandagina olinadi va chiziladi. */
  kech?: boolean
}

/**
 * SVG rasm: oʻyin qadami, bosh rasm yoki bola belgisi. Bezak uchun: maʼno jumlada beriladi.
 *
 * <img> ichidagi SVG sahifa uslubini ham, harakatni kamaytirish sozlamasini ham koʻrmaydi. Shuning
 * uchun qahramonlar tanlangan, tungi, kam harakat yoki yaqin koʻrinishda rasm matn sifatida olinadi, koʻrinishi
 * almashtiriladi, kerak boʻlsa harakati olib tashlanadi. Rasm faqat oʻz faylimiz: tashqi manba yoʻq.
 */
export function HarakatliRasm({ src, korinish, yaqin, qotgan, kech = false }: Props) {
  const [kamHarakat, setTinch] = useState(() => window.matchMedia(TINCH).matches)
  const [olingan, setOlingan] = useState<{ src: string; matn: string | null }>()
  const [uzoq, setUzoq] = useState(kech)
  const joy = useRef<HTMLDivElement>(null)
  const tinch = qotgan || kamHarakat
  const ozgaradi = tinch || yaqin || korinish !== ''

  useEffect(() => {
    const mq = window.matchMedia(TINCH)
    const ozgardi = () => setTinch(mq.matches)
    mq.addEventListener('change', ozgardi)
    return () => mq.removeEventListener('change', ozgardi)
  }, [])

  useEffect(() => {
    if (!uzoq || !joy.current) return
    const kuzatuvchi = new IntersectionObserver((k) => k.some((x) => x.isIntersecting) && setUzoq(false), { rootMargin: '600px' })
    kuzatuvchi.observe(joy.current)
    return () => kuzatuvchi.disconnect()
  }, [uzoq])

  useEffect(() => {
    if (!ozgaradi || uzoq) return
    let bekor = false
    fetch(src)
      .then((j) => (j.ok ? j.text() : Promise.reject(new Error(String(j.status)))))
      .then(
        (matn) => !bekor && setOlingan({ src, matn }),
        // Olinmasa rasm oʻz holicha chiqadi: maʼno baribir jumlada.
        () => !bekor && setOlingan({ src, matn: null }),
      )
    return () => {
      bekor = true
    }
  }, [src, ozgaradi, uzoq])

  const matn = ozgaradi && olingan?.src === src ? olingan.matn : null
  const mosi = useMemo(
    () => (matn === null ? src : `data:image/svg+xml;charset=utf-8,${encodeURIComponent(rasmniMosla(matn, korinish, tinch, yaqin))}`),
    [src, matn, korinish, tinch, yaqin],
  )

  // Matn kelguncha hech narsa chizilmaydi: boshqa qahramon yoki harakat bir lahza ham koʻrinmasin.
  if (uzoq || (ozgaradi && olingan?.src !== src)) return <div ref={joy} className="rasm harakatli-rasm" aria-hidden="true" />
  return (
    <img
      // Chetidan chiqadigan rasm kartaning chetigacha chiziladi (uslub.css, .ochiq).
      className={yaqin && matn?.includes('data-ochiq') ? 'rasm harakatli-rasm ochiq' : 'rasm harakatli-rasm'}
      src={mosi}
      alt=""
      aria-hidden="true"
      draggable={false}
      // Internet uzilsa, buzuq rasm belgisi oʻrniga boʻsh joy qoladi.
      onLoad={(e) => (e.currentTarget.style.visibility = '')}
      onError={(e) => (e.currentTarget.style.visibility = 'hidden')}
      width={330}
      height={290}
    />
  )
}
