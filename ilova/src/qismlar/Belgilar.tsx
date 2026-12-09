// Interfeys belgilari: 24 x 24, 2px Tun chiziq, emoji emas (CLAUDE.md).

import type { ReactNode } from 'react'

interface Props {
  size?: number
}

function Chiziq({ size = 22, children }: Props & { children: ReactNode }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={2}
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
    <svg
      width={size}
      height={size}
      viewBox="0 0 20 20"
      fill="none"
      stroke="currentColor"
      strokeWidth={2.6}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
    >
      <path d="M4 10 H16 M11 5 L16 10 L11 15" />
    </svg>
  )
}
