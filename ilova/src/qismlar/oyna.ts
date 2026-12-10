import { useEffect, useRef, type RefObject } from 'react'
import { telegram } from '../telegram'

// Ustma-ust ochilgan oynalar (masalan «Batafsil» ustida «Xato haqida xabar»):
// Telegram «Orqaga» tugmasi va Esc faqat eng ustkisini yopadi.
const navbat: Array<() => void> = []
let orqaganiOl: (() => void) | null = null

const ustkisiniYop = () => navbat[navbat.length - 1]?.()
const tugma = (e: KeyboardEvent) => {
  if (e.key === 'Escape') ustkisiniYop()
}

function oynaOchildi(yopish: () => void): () => void {
  navbat.push(yopish)
  if (navbat.length === 1) {
    orqaganiOl = telegram.orqaga(ustkisiniYop)
    document.addEventListener('keydown', tugma)
  }
  return () => {
    const i = navbat.lastIndexOf(yopish)
    if (i >= 0) navbat.splice(i, 1)
    if (navbat.length > 0) return
    orqaganiOl?.()
    orqaganiOl = null
    document.removeEventListener('keydown', tugma)
  }
}

/** Oyna ochiq turganda: fokus `fokus` ga oʻtadi, yopilganda oldingi joyiga qaytadi. */
export function useOyna(yopish: () => void, fokus: RefObject<HTMLElement | null>): void {
  const yopishRef = useRef(yopish)
  yopishRef.current = yopish

  useEffect(() => {
    const oldingi = document.activeElement as HTMLElement | null
    fokus.current?.focus()
    const ol = oynaOchildi(() => yopishRef.current())
    return () => {
      ol()
      oldingi?.focus?.()
    }
  }, [fokus])
}
