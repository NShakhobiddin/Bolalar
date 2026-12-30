import { useEffect, useRef, type RefObject } from 'react'
import { telegram } from '../telegram'

// Ustma-ust ochilgan oynalar (masalan «Batafsil» ustida «Xato haqida xabar»):
// Telegram «Orqaga» tugmasi va Esc faqat eng ustkisiga tegishli. `esc`: klaviaturadagi Esc bosildi.
type Yopish = (esc: boolean) => void
const navbat: Yopish[] = []
let orqaganiOl: (() => void) | null = null

const ustkisiniYop = (esc: boolean) => navbat[navbat.length - 1]?.(esc)
const tugma = (e: KeyboardEvent) => {
  if (e.key === 'Escape') ustkisiniYop(true)
}

function oynaOchildi(yopish: Yopish): () => void {
  navbat.push(yopish)
  if (navbat.length === 1) {
    orqaganiOl = telegram.orqaga(() => ustkisiniYop(false))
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
export function useOyna(yopish: Yopish, fokus: RefObject<HTMLElement | null>): void {
  const yopishRef = useRef(yopish)
  yopishRef.current = yopish

  useEffect(() => {
    const oldingi = document.activeElement as HTMLElement | null
    fokus.current?.focus()
    const ol = oynaOchildi((esc) => yopishRef.current(esc))
    return () => {
      ol()
      oldingi?.focus?.()
    }
  }, [fokus])
}
