import { useEffect, useState } from 'react'

const TINCH = '(prefers-reduced-motion: reduce)'

/**
 * Harakatli SVG rasm (oʻyin qadami). Bezak uchun: maʼno jumlada beriladi.
 *
 * <img> ichidagi SVG brauzerda harakatni kamaytirish sozlamasiga boʻysunmaydi, shuning uchun
 * bu rejimda rasm matn sifatida olinadi, <style> (animatsiya) olib tashlanadi va kalit poza
 * qotgan holda koʻrsatiladi. Rasm faqat oʻz faylimiz: tashqi manba yoʻq.
 */
export function HarakatliRasm({ src }: { src: string }) {
  const [tinch, setTinch] = useState(() => window.matchMedia(TINCH).matches)
  const [qotgan, setQotgan] = useState<{ src: string; url: string }>()

  useEffect(() => {
    const mq = window.matchMedia(TINCH)
    const ozgardi = () => setTinch(mq.matches)
    mq.addEventListener('change', ozgardi)
    return () => mq.removeEventListener('change', ozgardi)
  }, [])

  useEffect(() => {
    if (!tinch) return
    let bekor = false
    fetch(src)
      .then((j) => (j.ok ? j.text() : Promise.reject(new Error(String(j.status)))))
      .then((matn) => {
        if (bekor) return
        const ich = matn.replace(/<style>[\s\S]*?<\/style>/, '')
        setQotgan({ src, url: `data:image/svg+xml;charset=utf-8,${encodeURIComponent(ich)}` })
      })
      .catch(() => {
        // Olinmasa harakatli rasm qoladi: maʼno baribir jumlada.
      })
    return () => {
      bekor = true
    }
  }, [src, tinch])

  // Qotgan nusxa tayyor boʻlguncha hech narsa chizilmaydi: harakat bir lahza ham boshlanmasin.
  if (tinch && qotgan?.src !== src) return <div className="rasm harakatli-rasm" aria-hidden="true" />
  return (
    <img
      className="rasm harakatli-rasm"
      src={tinch && qotgan ? qotgan.url : src}
      alt=""
      aria-hidden="true"
      draggable={false}
      width={330}
      height={290}
    />
  )
}
