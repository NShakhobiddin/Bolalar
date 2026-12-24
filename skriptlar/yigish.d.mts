export const TILLAR: string[]
export const SAVOL_SOHALARI: string[]
export const YONALISHLAR: string[]
export function yonalishi(soha: string, belgi: string): string | null
export function keshniTozala(): void
export function tilTayyormi(til: string): boolean
export function tayyorTillar(): string[]
export function qizilShart(shart: string): { standart: boolean; belgilar: string[] }
export function yoshPaketi(til: string, oy: number): unknown
export function savollarPaketi(til: string): unknown
export function olchamPaketi(til: string): unknown
