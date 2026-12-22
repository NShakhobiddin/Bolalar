// Interfeys belgilari: 24 x 24, 2px chiziq, emoji emas (CLAUDE.md).

import type { ReactNode } from 'react'

interface Props {
  size?: number
}

function Chiziq({ size = 22, qalin = 2, children }: Props & { qalin?: number; children: ReactNode }) {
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
      <rect x="5" y="4" width="14" height="16" rx="3" />
      <path d="M9 9 H15 M9 13 H13" />
    </Chiziq>
  )
}

/** Oʻyinchoq kubiklar: «Oʻyin» boʻlimi. */
export function OyinBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <rect x="3.5" y="13" width="8" height="7.5" rx="1.5" />
      <rect x="12.5" y="13" width="8" height="7.5" rx="1.5" />
      <path d="M8 10 L12 3.5 L16 10 Z" />
    </Chiziq>
  )
}

export function SavolBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M5 4.5 H19 A1 1 0 0 1 20 5.5 V15 A1 1 0 0 1 19 16 H12 L8 20 V16 H5 A1 1 0 0 1 4 15 V5.5 A1 1 0 0 1 5 4.5 Z" />
      <path d="M10 8.6 A2.1 2.1 0 1 1 12.9 10.6 C12.3 10.9 12 11.3 12 12" />
      <path d="M12 13.9 V14" />
    </Chiziq>
  )
}

export function OsishBelgisi(p: Props) {
  return (
    <Chiziq {...p}>
      <path d="M12 20 V11" />
      <path d="M12 12 C12 7.5 8.5 6 5 6 C5 10 7.5 12 12 12 Z" />
      <path d="M12 15 C12 11.5 15 10 19 10 C19 13.5 16.5 15 12 15 Z" />
    </Chiziq>
  )
}

export function OngStrelka({ size = 26 }: Props) {
  return (
    <Chiziq size={size} qalin={2.6}>
      <path d="M5 12 H19 M13 6 L19 12 L13 18" />
    </Chiziq>
  )
}

export function ChapStrelka({ size = 22 }: Props) {
  return (
    <Chiziq size={size} qalin={2.4}>
      <path d="M19 12 H5 M11 6 L5 12 L11 18" />
    </Chiziq>
  )
}

export function QidiruvBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.4}>
      <circle cx="10.5" cy="10.5" r="6" />
      <path d="M15 15 L20 20" />
    </Chiziq>
  )
}

export function YopishBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.4}>
      <path d="M6 6 L18 18 M18 6 L6 18" />
    </Chiziq>
  )
}

export function PastBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.4}>
      <path d="M6 9 L12 15 L18 9" />
    </Chiziq>
  )
}

export function TasdiqBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.6}>
      <path d="M5 12.5 L10 17.5 L19 7" />
    </Chiziq>
  )
}

export function EhtiyotBelgisi(p: Props) {
  return (
    <Chiziq {...p} qalin={2.6}>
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
