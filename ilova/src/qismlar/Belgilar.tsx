// Interfeys belgilari: 24 x 24, 1,8px chiziq, emoji emas (CLAUDE.md).

import type { ReactNode } from 'react'

interface Props {
  size?: number
}

function Chiziq({ size = 22, qalin = 1.8, children }: Props & { qalin?: number; children: ReactNode }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={qalin}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
    >
      {children}
    </svg>
  )
}

export function BugunBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M4 10.5 12 4l8 6.5V19a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 19z" />
      <path d="M9.5 20.5V15a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1v5.5" />
    </Chiziq>
  )
}

/** Oʻyinchoq kubiklar: «Oʻyin» boʻlimi. */
export function OyinBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <rect x="3.5" y="12.5" width="8" height="8" rx="2" />
      <rect x="12.5" y="12.5" width="8" height="8" rx="2" />
      <rect x="8" y="3.5" width="8" height="8" rx="2" />
    </Chiziq>
  )
}

export function SavolBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M12 4c4.7 0 8.5 3.2 8.5 7.3s-3.8 7.3-8.5 7.3c-1 0-2-.2-3-.5L4.5 20l1.2-3.6C4.3 15 3.5 13.3 3.5 11.3 3.5 7.2 7.3 4 12 4z" />
      <path d="M10 9.7a2 2 0 1 1 2.8 1.9c-.6.3-.8.6-.8 1.2 M12 15.2v.01" />
    </Chiziq>
  )
}

export function OsishBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M12 20.5V11" />
      <path d="M12 13.5c0-3.6-2.5-6-7-6 0 4 2.5 6.3 7 6z" />
      <path d="M12 11c0-4 2.8-6.5 7.5-6.5 0 4.5-3 7-7.5 6.5z" />
    </Chiziq>
  )
}

export function OngStrelka({ size = 24 }: Props) {
  return (
    <Chiziq size={size} qalin={2}>
      <path d="M5 12 H19 M13 6 L19 12 L13 18" />
    </Chiziq>
  )
}

export function ChapStrelka({ size = 22 }: Props) {
  return (
    <Chiziq size={size} qalin={2}>
      <path d="M19 12 H5 M11 6 L5 12 L11 18" />
    </Chiziq>
  )
}

export function QidiruvBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2}>
      <circle cx="10.5" cy="10.5" r="6" />
      <path d="M15 15 L20 20" />
    </Chiziq>
  )
}

export function YopishBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2}>
      <path d="M6 6 L18 18 M18 6 L6 18" />
    </Chiziq>
  )
}

export function PastBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2}>
      <path d="M6 9 L12 15 L18 9" />
    </Chiziq>
  )
}

export function TasdiqBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.2}>
      <path d="M5 12.5 L10 17.5 L19 7" />
    </Chiziq>
  )
}

export function EhtiyotBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.2}>
      <path d="M12 4.5 V13.5 M12 19 V19.1" />
    </Chiziq>
  )
}

export function QongiroqBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M6 16 V11 A6 6 0 0 1 18 11 V16 L19.5 18 H4.5 Z" />
      <path d="M10 20.5 H14" />
    </Chiziq>
  )
}

export function TilBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <circle cx="12" cy="12" r="8.5" />
      <path d="M3.5 12 H20.5 M12 3.5 C9 6.5 9 17.5 12 20.5 C15 17.5 15 6.5 12 3.5" />
    </Chiziq>
  )
}

export function QalqonBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M12 3.5 L19 6 V11.5 C19 16 16 19 12 20.5 C8 19 5 16 5 11.5 V6 Z" />
      <path d="M9 12 L11.2 14.2 L15 10" />
    </Chiziq>
  )
}

export function XatBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M5 5 H19 A1.5 1.5 0 0 1 20.5 6.5 V14.5 A1.5 1.5 0 0 1 19 16 H11 L7 19.5 V16 H5 A1.5 1.5 0 0 1 3.5 14.5 V6.5 A1.5 1.5 0 0 1 5 5 Z" />
      <path d="M12 8 V11.2 M12 13.4 V13.5" />
    </Chiziq>
  )
}

export function SuhbatBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M5 5 H19 A1.5 1.5 0 0 1 20.5 6.5 V14.5 A1.5 1.5 0 0 1 19 16 H11 L7 19.5 V16 H5 A1.5 1.5 0 0 1 3.5 14.5 V6.5 A1.5 1.5 0 0 1 5 5 Z" />
      <path d="M8 9 H16 M8 12 H13" />
    </Chiziq>
  )
}

export function SavatBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M5 7 H19 M10 7 V4.5 H14 V7 M7 7 L8 19.5 H16 L17 7" />
      <path d="M10.5 11 V16 M13.5 11 V16" />
    </Chiziq>
  )
}

export function ShifokorBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <rect x="4" y="7" width="16" height="13" rx="3" />
      <path d="M9 7 V5 A1 1 0 0 1 10 4 H14 A1 1 0 0 1 15 5 V7" />
      <path d="M12 10.5 V16.5 M9 13.5 H15" />
    </Chiziq>
  )
}

export function KitobBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M12 7 C10 5.5 7 5 4 5.5 V18 C7 17.5 10 18 12 19.5 C14 18 17 17.5 20 18 V5.5 C17 5 14 5.5 12 7 Z" />
      <path d="M12 7 V19.5" />
    </Chiziq>
  )
}

/** Yana biri: «Oʻyin»dagi boshqa oʻyin. */
export function AylanBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M4.5 12a7.5 7.5 0 0 1 13-5.1L19.5 9 M19.5 4.5V9H15 M19.5 12a7.5 7.5 0 0 1-13 5.1L4.5 15 M4.5 19.5V15H9" />
    </Chiziq>
  )
}

export function PleyBelgisi({ size = 20 }: Props) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">
      <path d="M8.5 5.8v12.4a.6.6 0 0 0 .9.5l9.6-6.2a.6.6 0 0 0 0-1L9.4 5.3a.6.6 0 0 0-.9.5z" />
    </svg>
  )
}

export function OdamBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <circle cx="12" cy="8.5" r="4" />
      <path d="M4.5 20c.8-3.8 3.7-6 7.5-6s6.7 2.2 7.5 6" />
    </Chiziq>
  )
}

/** Toʻrt yoʻnalish va sohalar belgilari: `kalit` — yoʻnalish yoki soha nomi. */
const YONALISH_SHAKLLARI: Record<string, ReactNode> = {
  fikrlash: (
    <path d="M12 5.5a3 3 0 0 0-5.5 1A3.2 3.2 0 0 0 4 10a3.2 3.2 0 0 0 .7 4.5A3.2 3.2 0 0 0 8 18.7a2.6 2.6 0 0 0 4-.7z M12 5.5a3 3 0 0 1 5.5 1A3.2 3.2 0 0 1 20 10a3.2 3.2 0 0 1-.7 4.5 3.2 3.2 0 0 1-3.3 4.2 2.6 2.6 0 0 1-4-.7z M8 10.5c1.2 0 2 .8 2 2 M16 10.5c-1.2 0-2 .8-2 2" />
  ),
  harakat: (
    <path d="M8.5 4c1.9 0 2.8 1.9 2.7 4.3-.1 1.8-.7 2.9-.7 4.2H6.3C6 11 5.5 10 5.5 8c0-2.4 1.2-4 3-4z M6.5 15h4c0 1.7-.7 2.8-2 2.8s-2-1.1-2-2.8z M15.7 7c1.8 0 2.9 1.6 2.9 4 0 1.8-.5 2.8-.8 4.2h-4.1c0-1.3-.6-2.4-.7-4.2C12.9 8.7 13.9 7 15.7 7z M13.7 17.7h4c0 1.7-.7 2.8-2 2.8s-2-1.1-2-2.8z" />
  ),
  nutq: (
    <path d="M12 4.5c4.7 0 8.5 3 8.5 7s-3.8 7-8.5 7c-1 0-2-.1-2.9-.4L4.5 20l1.2-3.5c-1.4-1.2-2.2-3-2.2-5 0-4 3.8-7 8.5-7z M8.3 11.5v.01 M12 11.5v.01 M15.7 11.5v.01" />
  ),
  his: <path d="M12 20s-7.8-4.5-7.8-10.2A4.3 4.3 0 0 1 12 7.4a4.3 4.3 0 0 1 7.8 2.4C19.8 15.5 12 20 12 20z" />,
}

export function YonalishBelgisi({ kalit, size = 24 }: { kalit: string; size?: number }) {
  return <Chiziq size={size}>{YONALISH_SHAKLLARI[kalit]}</Chiziq>
}
