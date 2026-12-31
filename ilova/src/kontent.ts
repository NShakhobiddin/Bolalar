// Kontent turlari va yuklagichlar. Matnlar ../kontent va ../bilim-bazasi dan
// yigʻish paytida olinadi (kontent-plagini.ts), bu yerda faqat shakli tasvirlanadi.

import {
  olchamYuklagichlari,
  oyinYuklagichlari,
  savolYuklagichlari,
  TILLAR,
  yoshYuklagichlari,
  YOSHLAR,
} from 'virtual:polapon/kontent'
import { oyinRasmlariniYukla } from './rasmlar'

export { TILLAR, YOSHLAR }

export type Til = 'uz' | 'ru'

export const SOHALAR = ['tana', 'aql', 'qalb', 'jamiyat', 'muhit'] as const
export type Soha = (typeof SOHALAR)[number]

/** «Oʻsish» savollari shu sohalardan: muhit bandlari koʻnikma emas, tavsiya. */
export const SAVOL_SOHALARI = ['tana', 'aql', 'qalb', 'jamiyat'] as const
export type SavolSohasi = (typeof SAVOL_SOHALARI)[number]

/** «Bugun» ekranidagi toʻrt yoʻnalish (kontent/yonalishlar.json). */
export const YONALISHLAR = ['fikrlash', 'harakat', 'nutq', 'his'] as const
export type Yonalish = (typeof YONALISHLAR)[number]

export const RANGLAR = ['yashil', 'sariq', 'qizil'] as const
export type Rang = (typeof RANGLAR)[number]

export type Holat = 'qoralama' | 'mutaxassis_tekshiruvida' | 'tasdiqlangan'

export interface Yosh {
  oy: number
  /** Har tilda bosqich nomi: «1,5 yosh», «1,5 года». */
  nom: Record<string, string>
}

export interface Konikma {
  /** «Bugun»dagi jumla. */
  matn: string
  /** «Oʻsish»dagi qisqa savol; muhit kartalarida yoʻq. */
  savol?: string
  /** CDC koʻnikmasi: mazmuni oʻz soʻzimiz bilan berilgan, manba sifatida CDC koʻrsatiladi. */
  cdc?: boolean
  /** Katta rasm (kontent/bosh-rasmlar.json): «a_yuz-1», «bosh:quchoq» yoki «narsa:suv». */
  bosh?: string
  /** Muhit tavsiyalarida yoʻq. */
  yonalish?: Yonalish
  /** Shu yosh bosqichining nomi: «Ilk qadamlar». Har yosh paketida bitta koʻnikmada. */
  bosqich?: string
  /** Manba id lari (YoshPaketi.manbalar kalitlari). */
  m: string[]
}

export interface SohaKartasi {
  id: string
  holat: Holat
  konikmalar: Konikma[]
  mashgulotlar: string[]
  afsonalar: string[]
  izoh: string | null
  nega: string | null
  izohManba: string[]
  natija: Record<Rang, string>
  qizil: { standart: boolean; belgilar: string[] }
}

export interface Mashgulot {
  matn: string
  rasm?: string
  /** Qadam rasmi yoʻq kundalik ishning katta rasmi (kontent/bosh-rasmlar.json). */
  bosh?: string
  daqiqa: number
  milliy: boolean
  nomi: string
  maqsad: string
  materiallar: string[]
  qadamlar: string[]
  xavfsizlik?: string
  osonroq?: string
  qiyinroq?: string
  izoh?: string
  m: string[]
}

export interface Afsona {
  matn: string
  rasm?: string
  /** Katta rasm (kontent/bosh-rasmlar.json). */
  bosh?: string
  dalil: 'A' | 'B' | 'C' | null
  afsona: string
  haqiqat: string
  m: string[]
}

/** Kundalik odat (hisobotning 6-boʻlimi): bazadagi mashgʻulotga bogʻlangan, yangi matn yoʻq. */
export interface Odat {
  id: string
  nomi: string
  /** YoshPaketi.mashgulotlar kaliti. */
  mashgulot: string
}

export interface Manba {
  nomi: string
  url?: string
}

export interface YoshPaketi {
  til: Til
  oy: number
  sohalar: Record<Soha, SohaKartasi>
  mashgulotlar: Record<string, Mashgulot>
  afsonalar: Record<string, Afsona>
  /** Shu yoshga mos kundalik odatlar. */
  odatlar: Odat[]
  manbalar: Record<string, Manba>
  /** Oldingi yosh nuqtasi savollari: qizil qoidasi uchun. Birinchi nuqtada null. */
  oldingi: { oy: number; savollar: Record<SavolSohasi, string[]> } | null
}

export interface Tashvish {
  id: string
  tartib: number
  /** Tashvish dolzarb boʻlgan yosh oraligʻi, oyda [dan, gacha]. */
  yosh: [number, number]
  soha: Soha
  yorliq: string
  sinonimlar: string[]
  rang: Rang
  holat_matni: string
  javob: string
  /** Yoshga qarab boshqa holat: bola `dan` oyga yetganda rang, holat va javob almashadi. */
  yosh_boyicha?: { dan: number; rang: Rang; holat_matni: string; javob?: string }[]
  /** Xuddi shunday, lekin `dan` tugʻilgandan beri oʻtgan kunlarda. */
  kun_boyicha?: Tashvish['yosh_boyicha']
  nima_qilay: string[]
  nomi: string
  izoh: string
  qachon_shifokorga: string
  /** Qachon 103 yoki 112 ga qoʻngʻiroq qilinadi: `darhol` dan ham yuqorida, eng birinchi blok. */
  tez_yordam?: string
  /** Xavfli belgilar: alohida qizil blokda chiqadi. */
  darhol?: string
  m: string[]
}

export type Hukm = 'tavsiya_etiladi' | 'ehtiyotkorlik' | 'tavsiya_etilmaydi'

/** Mashhur metod yoki kitob: hukmi bazadan (kutubxona/metodlar.json), javobi qisqa kontentdan. */
export interface Metod {
  id: string
  tartib: number
  /** Metod mos keladigan yosh, oyda [dan, gacha]. */
  yosh: [number, number]
  soha: Soha
  hukm: Hukm
  yorliq: string
  sinonimlar: string[]
  javob: string
  nomi: string
  goya: string
  qadamlar: string[]
  dalil_izoh: string
  ehtiyot?: string
  /** Xulosa tayangan dalil kuchi (metodning yaxshiligi emas). */
  dalil: 'A' | 'B' | 'C'
  m: string[]
}

export interface SavolPaketi {
  til: Til
  holat: Holat
  yozuvlar: Tashvish[]
  /** «Hammasi» boshidagi «Shoshilinch» guruhi: tashvish kalitlari, shu tartibda. */
  shoshilinch: string[]
  metodHolati: Holat
  metodlar: Metod[]
  manbalar: Record<string, Manba>
}

/** «Oʻyin» ekranidagi oʻyin: bazadagi mashgʻulot va uning yosh oraligʻi. */
export interface Oyin extends Mashgulot {
  id: string
  /** Oyda [dan, gacha], ikkalasi ham kiradi. */
  yosh: [number, number]
  soha: Soha
}

export interface OyinPaketi {
  til: Til
  holat: Holat
  oyinlar: Oyin[]
  manbalar: Record<string, Manba>
}

export type Jins = 'qiz' | 'ogil'
export const OLCHAMLAR = ['vazn', 'boy', 'bosh'] as const
export type Olcham = (typeof OLCHAMLAR)[number]

/** [−2 SD, mediana, +2 SD]: vazn kg, boʻy va bosh aylanasi sm. */
export type Oraliq = [number, number, number]

/** Indeks — toʻliq hafta yoki oy soni. Bosh aylanasi 24 oygacha, keyin yoʻq. */
export type OlchamJadvali = Record<Jins, Record<Olcham, Oraliq[]>>

export interface OlchamIzohi {
  id: string
  bolim: 'mano' | 'olchash' | 'shifokor'
  /** Oyda [dan, gacha]: shu yoshda koʻrsatiladi. */
  yosh: [number, number]
  matn: string
  m: string[]
}

/** JSST oʻsish jadvallari (bilim-bazasi/kartalar/kutubxona/olchamlar.json). */
export interface OlchamPaketi {
  til: Til
  holat: Holat
  matn: string
  izohlar: OlchamIzohi[]
  /** 0–13 hafta. */
  hafta: OlchamJadvali
  /** 0–107 oy. */
  oy: OlchamJadvali
  manbalar: Record<string, Manba>
}

export function yoshNomi(oy: number, til: Til): string {
  const nom = YOSHLAR.find((y) => y.oy === oy)?.nom
  return nom?.[til] ?? nom?.uz ?? `${oy}`
}

export const YOSH_NUQTALARI: number[] = YOSHLAR.map((y) => y.oy)

const yoshKeshi = new Map<string, Promise<YoshPaketi>>()

export function yoshPaketiniYukla(til: Til, oy: number): Promise<YoshPaketi> {
  const kalit = `${til}/${oy}`
  let vada = yoshKeshi.get(kalit)
  if (!vada) {
    const yuklagich = yoshYuklagichlari[kalit]
    if (!yuklagich) return Promise.reject(new Error(`Kontent topilmadi: ${kalit}`))
    vada = Promise.all([yuklagich(), oyinRasmlariniYukla()]).then(([m]) => m.default)
    // Yuklash uzilsa, keyingi urinish qaytadan soʻrasin.
    vada.catch(() => yoshKeshi.delete(kalit))
    yoshKeshi.set(kalit, vada)
  }
  return vada
}

const savolKeshi = new Map<Til, Promise<SavolPaketi>>()

export function savolPaketiniYukla(til: Til): Promise<SavolPaketi> {
  let vada = savolKeshi.get(til)
  if (!vada) {
    const yuklagich = savolYuklagichlari[til]
    if (!yuklagich) return Promise.reject(new Error(`Kontent topilmadi: savol/${til}`))
    vada = yuklagich().then((m) => m.default)
    vada.catch(() => savolKeshi.delete(til))
    savolKeshi.set(til, vada)
  }
  return vada
}

const oyinKeshi = new Map<Til, Promise<OyinPaketi>>()

export function oyinPaketiniYukla(til: Til): Promise<OyinPaketi> {
  let vada = oyinKeshi.get(til)
  if (!vada) {
    const yuklagich = oyinYuklagichlari[til]
    if (!yuklagich) return Promise.reject(new Error(`Kontent topilmadi: oyin/${til}`))
    vada = Promise.all([yuklagich(), oyinRasmlariniYukla()]).then(([m]) => m.default)
    vada.catch(() => oyinKeshi.delete(til))
    oyinKeshi.set(til, vada)
  }
  return vada
}

const olchamKeshi = new Map<Til, Promise<OlchamPaketi>>()

export function olchamPaketiniYukla(til: Til): Promise<OlchamPaketi> {
  let vada = olchamKeshi.get(til)
  if (!vada) {
    const yuklagich = olchamYuklagichlari[til]
    if (!yuklagich) return Promise.reject(new Error(`Kontent topilmadi: olcham/${til}`))
    vada = yuklagich().then((m) => m.default)
    vada.catch(() => olchamKeshi.delete(til))
    olchamKeshi.set(til, vada)
  }
  return vada
}
