// kontent-plagini.ts yaratadigan modullar.

declare module 'virtual:polapon/kontent' {
  import type { OlchamPaketi, OyinPaketi, SavolPaketi, Til, Yosh, YoshPaketi } from './kontent'
  export const TILLAR: Til[]
  export const YOSHLAR: Yosh[]
  export const interfeys: Record<string, Record<string, string | string[]>>
  export const yoshYuklagichlari: Record<string, () => Promise<{ default: YoshPaketi }>>
  export const savolYuklagichlari: Record<string, () => Promise<{ default: SavolPaketi }>>
  export const oyinYuklagichlari: Record<string, () => Promise<{ default: OyinPaketi }>>
  export const olchamYuklagichlari: Record<string, () => Promise<{ default: OlchamPaketi }>>
}
