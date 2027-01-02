// Ilova uchun paketlar: qisqa kontent (kontent/<til>/) va bazadagi «Batafsil» matnlari
// bitta obyektga yigʻiladi. Fayl yozmaydi: Vite plagini (ilova/vite.config.ts) va
// tekshiruv skripti shu funksiyalarni chaqiradi.
//
// Bazadan faqat ekranga kerakli maydonlar olinadi. CDC ning inglizcha asl matni
// (`asl_matn`) va uning tarjimasi (`normal_holat.matn`) paketga KIRMAYDI:
// koʻnikmalar faqat oʻz soʻzimiz bilan yozilgan qisqa matn orqali chiqadi (CLAUDE.md).

import { existsSync } from 'node:fs'
import path from 'node:path'
import { bazaniOqi, json, kartaId, KONTENT, RANGLAR, SOHALAR } from './baza.mjs'
import { lotin } from './yozuv.mjs'

export const TILLAR = ['uz', 'ru']

/** «Oʻsish» savollari faqat shu sohalardan (muhit bandlari tavsiya, koʻnikma emas). */
export const SAVOL_SOHALARI = ['tana', 'aql', 'qalb', 'jamiyat']

/** «Oʻyin» ekranida oʻyin sohasi: bazadagi `qitalar` ichida shulardan birinchisi. */
export const OYIN_SOHALARI = ['tana', 'aql', 'qalb', 'jamiyat']

/** 2–60 oy kartalaridagi standart qizil shart (bazadagi matn boshi). */
const STANDART_QIZIL = /^Avval qila olgan narsasini qila olmay qoldi yoki oldingi yosh \((.+?)\) ko'nikmalari ham yo'q(?:;\s*)?/

const kontentFayli = (til, ...qism) => path.join(KONTENT, til, ...qism)

/** «Bugun» ekranidagi yoʻnalishlar tartibi (kontent/yonalishlar.json kalitlari). */
export const YONALISHLAR = ['fikrlash', 'harakat', 'nutq', 'his']

/** Bazadagi koʻnikmaning `soha` belgisi qaysi yoʻnalishga kiradi. Muhit tavsiyalarida yoʻnalish yoʻq. */
export function yonalishi(soha, belgi) {
  if (soha === 'muhit') return null
  const { yonalishlar } = umumiyFayl('yonalishlar.json')
  return YONALISHLAR.find((y) => yonalishlar[y].includes(belgi)) ?? null
}

const kesh = new Map()
function oqi(til, ...qism) {
  const fayl = kontentFayli(til, ...qism)
  if (!kesh.has(fayl)) kesh.set(fayl, existsSync(fayl) ? json(fayl) : null)
  return kesh.get(fayl)
}

export function keshniTozala() {
  kesh.clear()
}

/** Ilovada koʻrsatilmaydigan mashgʻulotlar (kontent/yashirilgan.json): bazada qoladi. */
export function yashirinMashgulotlar() {
  return new Set(Object.keys(umumiyFayl('yashirilgan.json')?.mashgulotlar ?? {}))
}

/** Tilga bogʻliq boʻlmagan kontent fayli (kontent/<nom>). */
export function umumiyFayl(nom) {
  const fayl = path.join(KONTENT, nom)
  if (!kesh.has(fayl)) kesh.set(fayl, existsSync(fayl) ? json(fayl) : null)
  return kesh.get(fayl)
}

/** Til uchun barcha kerakli fayllar bormi (T4: toʻliq boʻlmagan til yoqilmaydi). */
export function tilTayyormi(til) {
  const { yoshlar } = bazaniOqi()
  const kerak = [
    ['interfeys.json'],
    ['mashgulotlar.json'],
    ['afsonalar.json'],
    ['natijalar.json'],
    ['savollar.json'],
    ['metodlar.json'],
    ['olchamlar.json'],
    ['bosqichlar.json'],
    ...yoshlar.map((oy) => ['konikmalar', `${oy}oy.json`]),
  ]
  if (til !== 'uz') {
    kerak.push(
      ['baza', 'mashgulotlar.json'],
      ['baza', 'afsonalar.json'],
      ['baza', 'kartalar.json'],
      ['baza', 'muammolar.json'],
      ['baza', 'metodlar.json'],
      ['baza', 'manbalar.json'],
      ['baza', 'olchamlar.json'],
    )
  }
  return kerak.every((q) => existsSync(kontentFayli(til, ...q)))
}

export function tayyorTillar() {
  return TILLAR.filter(tilTayyormi)
}

/** Bazadagi uzun matn: oʻzbekchada yozuvi toʻgʻrilanadi, boshqa tilda tarjima faylidan olinadi. */
function bazaMatni(til, fayl, id, maydonlar, asl) {
  if (til === 'uz') {
    const natija = {}
    for (const m of maydonlar) if (asl[m] != null) natija[m] = lotinQiymat(asl[m])
    return natija
  }
  const tarjima = oqi(til, 'baza', fayl)?.[id]
  if (!tarjima) throw new Error(`kontent/${til}/baza/${fayl}: «${id}» tarjimasi yoʻq`)
  const natija = {}
  for (const m of maydonlar) {
    if (asl[m] == null) continue
    if (tarjima[m] == null) throw new Error(`kontent/${til}/baza/${fayl}: «${id}.${m}» tarjimasi yoʻq`)
    natija[m] = tarjima[m]
  }
  return natija
}

const MASHGULOT_MAYDONLARI = ['nomi', 'maqsad', 'materiallar', 'qadamlar', 'xavfsizlik', 'osonroq', 'qiyinroq', 'izoh']

const METOD_MAYDONLARI = ['nomi', 'goya', 'qadamlar', 'dalil_izoh', 'ehtiyot']

/** Manba nomi: oʻzbekchada bazadagidek, boshqa tilda `kontent/<til>/baza/manbalar.json` dan. */
function manbaNomi(til, id, mb) {
  if (til === 'uz') return lotin(mb.nomi)
  const nom = oqi(til, 'baza', 'manbalar.json')?.[id]
  if (!nom) throw new Error(`kontent/${til}/baza/manbalar.json: «${id}» yoʻq`)
  return nom
}

/**
 * Raqamlar oraligʻi («1–2», «8,2–17,6») satr oxirida tire bilan boʻlinmasin: tiredan keyin
 * koʻrinmas «soʻz bogʻlovchi» (U+2060) qoʻyiladi. Uzun tire satr boshida, oʻlchov birligi esa sonidan
 * ajralib qolmasin: oraga uzilmas boʻshliq. Kichik kartaga sigʻmaydigan yagona soʻzga yumshoq defis.
 * Manba matnlarga tegilmaydi, faqat paketga.
 */
const BOGLOVCHI = '\u2060'
const UZILMAS = '\u00a0'
function bolinmas(qiymat, kalit) {
  if (typeof qiymat === 'string') {
    if (kalit === 'url') return qiymat
    return qiymat
      .replace(/(\d)–(?=\d)/g, `$1–${BOGLOVCHI}`)
      .replace(/ — /g, `${UZILMAS}— `)
      .replace(/(\d) (?=(?:sm|kg|см|кг|мл|ml)(?![\p{L}]))/gu, `$1${UZILMAS}`)
      .replace(/Противоположност/g, 'Противо\u00adположност')
      .replace(/переворачивать/g, 'перевора\u00adчивать')
  }
  if (Array.isArray(qiymat)) return qiymat.map((q) => bolinmas(q))
  if (qiymat && typeof qiymat === 'object') return Object.fromEntries(Object.entries(qiymat).map(([k, q]) => [k, bolinmas(q, k)]))
  return qiymat
}

function lotinQiymat(q) {
  return Array.isArray(q) ? q.map(lotin) : lotin(q)
}

function bosh(matn) {
  const s = matn.trim()
  return s.charAt(0).toUpperCase() + s.slice(1)
}

/** Bazadagi qizil shartni ekran uchun boʻlaklarga ajratadi. Matnga tegmaydi, faqat boʻladi. */
export function qizilShart(shart) {
  const mos = shart.match(STANDART_QIZIL)
  const qolgan = mos ? shart.slice(mos[0].length) : shart
  return {
    /** Standart shart bor: orqaga ketish savoli va oldingi nuqta savollari ishlatiladi. */
    standart: Boolean(mos),
    belgilar: qolgan
      .split(';')
      .map((b) => b.trim())
      .filter(Boolean)
      .map(bosh),
  }
}

function natijaMatni(til, rang, harakat, joy) {
  const yozuv = oqi(til, 'natijalar.json')?.yozuvlar.find((y) => y.rang === rang && y.manba_matn === harakat)
  if (!yozuv) throw new Error(`kontent/${til}/natijalar.json: ${joy} uchun «${rang}» matni yoʻq`)
  return yozuv.matn
}

/** Bitta yosh nuqtasi uchun toʻliq paket. */
export function yoshPaketi(til, oy) {
  const baza = bazaniOqi()
  const konikmaFayli = oqi(til, 'konikmalar', `${oy}oy.json`)
  if (!konikmaFayli) throw new Error(`kontent/${til}/konikmalar/${oy}oy.json topilmadi`)
  const qisqaMashgulot = oqi(til, 'mashgulotlar.json')?.yozuvlar ?? {}
  const qisqaAfsona = oqi(til, 'afsonalar.json')?.yozuvlar ?? {}
  const tarjimaKarta = til === 'uz' ? null : oqi(til, 'baza', 'kartalar.json')
  const yashirin = yashirinMashgulotlar()
  const boshRasmlar = umumiyFayl('bosh-rasmlar.json')
  const bosqich = oqi(til, 'bosqichlar.json')?.yozuvlar[oy]

  const sohalar = {}
  const mashgulotlar = {}
  const afsonalar = {}
  const manbaIdlari = new Set()
  const manba = (idlar = []) => {
    idlar.forEach((id) => manbaIdlari.add(id))
    return idlar
  }
  const mashgulotQosh = (m) => {
    if (mashgulotlar[m.id]) return
    const q = qisqaMashgulot[m.id]
    if (!q) throw new Error(`kontent/${til}/mashgulotlar.json: «${m.id}» yoʻq`)
    mashgulotlar[m.id] = {
      matn: q.matn,
      ...(q.rasm ? { rasm: q.rasm } : {}),
      daqiqa: m.daqiqa,
      milliy: Boolean(m.milliy),
      ...(boshRasmlar.mashgulotlar[m.id] ? { bosh: boshRasmlar.mashgulotlar[m.id] } : {}),
      ...bazaMatni(til, 'mashgulotlar.json', m.id, MASHGULOT_MAYDONLARI, m),
      m: manba(m.manba),
    }
  }

  for (const soha of SOHALAR) {
    const id = kartaId(oy, soha)
    const k = baza.karta.get(id)
    const qisqa = konikmaFayli.kartalar[id]
    if (!qisqa) throw new Error(`kontent/${til}/konikmalar/${oy}oy.json: «${id}» yoʻq`)
    if (qisqa.length !== k.normal_holat.length) {
      throw new Error(`${id}: bazada ${k.normal_holat.length} ta koʻnikma, kontentda ${qisqa.length} ta`)
    }

    const yonalish = (i) => yonalishi(soha, k.normal_holat[i].soha)
    const korinadi = k.mashgulotlar.filter((m) => !yashirin.has(m.id))
    if (korinadi.length === 0) throw new Error(`${id}: yashirilgandan keyin mashgʻulot qolmadi`)
    for (const m of korinadi) mashgulotQosh(m)
    for (const a of k.afsonalar) {
      if (afsonalar[a.id]) continue
      const q = qisqaAfsona[a.id]
      if (!q) throw new Error(`kontent/${til}/afsonalar.json: «${a.id}» yoʻq`)
      afsonalar[a.id] = {
        matn: q.matn,
        ...(q.rasm ? { rasm: q.rasm } : {}),
        dalil: a.dalil ?? null,
        ...(boshRasmlar.afsonalar[a.id] ? { bosh: boshRasmlar.afsonalar[a.id] } : {}),
        ...bazaMatni(til, 'afsonalar.json', a.id, ['afsona', 'haqiqat'], a),
        m: manba(a.manba),
      }
    }

    const izohlar =
      til === 'uz'
        ? { izoh: k.oraliq_izoh?.matn ? lotin(k.oraliq_izoh.matn) : null, nega: k.nega_muhim?.matn ? lotin(k.nega_muhim.matn) : null }
        : { izoh: tarjimaKarta?.[id]?.oraliq_izoh ?? null, nega: tarjimaKarta?.[id]?.nega_muhim ?? null }
    if (til !== 'uz') {
      if (k.oraliq_izoh?.matn && !izohlar.izoh) throw new Error(`kontent/${til}/baza/kartalar.json: «${id}.oraliq_izoh» yoʻq`)
      if (k.nega_muhim?.matn && !izohlar.nega) throw new Error(`kontent/${til}/baza/kartalar.json: «${id}.nega_muhim» yoʻq`)
    }

    const qizil = qizilShart(k.svetofor.qizil.shart)
    const qizilBelgilar =
      til === 'uz' ? qizil.belgilar.map(lotin) : (tarjimaKarta?.[id]?.qizil_belgilar ?? [])
    if (til !== 'uz' && qizilBelgilar.length !== qizil.belgilar.length) {
      throw new Error(`kontent/${til}/baza/kartalar.json: «${id}.qizil_belgilar» soni mos emas`)
    }

    sohalar[soha] = {
      id,
      holat: konikmaFayli.holat,
      konikmalar: qisqa.map((q, i) => ({
        matn: q.matn,
        ...(q.savol ? { savol: q.savol } : {}),
        ...(k.normal_holat[i].cdc ? { cdc: true } : {}),
        ...(boshRasmlar.konikmalar[id] ? { bosh: boshRasmlar.konikmalar[id][i] } : {}),
        ...(yonalish(i) ? { yonalish: yonalish(i) } : {}),
        ...(bosqich?.manba_maydon === `${id}.normal_holat[${i}]` ? { bosqich: bosqich.nomi } : {}),
        m: manba(k.normal_holat[i].manba),
      })),
      mashgulotlar: korinadi.map((m) => m.id),
      afsonalar: k.afsonalar.map((a) => a.id),
      ...izohlar,
      izohManba: manba([...(k.oraliq_izoh?.manba ?? []), ...(k.nega_muhim?.manba ?? [])]),
      natija: Object.fromEntries(RANGLAR.map((r) => [r, natijaMatni(til, r, k.svetofor[r].harakat, id)])),
      qizil: { standart: qizil.standart, belgilar: qizilBelgilar },
    }
  }

  // Oldingi nuqta savollari: qizil qoidasi uchun (TZ 5.5, O5).
  const i = baza.yoshlar.indexOf(oy)
  let oldingi = null
  if (i > 0) {
    const oldingiOy = baza.yoshlar[i - 1]
    const fayl = oqi(til, 'konikmalar', `${oldingiOy}oy.json`)
    if (!fayl) throw new Error(`kontent/${til}/konikmalar/${oldingiOy}oy.json topilmadi`)
    oldingi = {
      oy: oldingiOy,
      savollar: Object.fromEntries(
        SAVOL_SOHALARI.map((s) => [s, (fayl.kartalar[kartaId(oldingiOy, s)] ?? []).flatMap((q) => (q.savol ? [q.savol] : []))]),
      ),
    }
  }

  // Kundalik odatlar (hisobotning 6-boʻlimi): har odat bazadagi mashgʻulotga bogʻlanadi,
  // shu yoshga mos birinchisi olinadi. Odat uchun yangi matn yozilmaydi, faqat nomi.
  const odatlar = []
  const odatNomi = oqi(til, 'odatlar.json')?.yozuvlar ?? {}
  for (const o of json(path.join(KONTENT, 'odatlar.json')).odatlar) {
    const m = o.mashgulotlar
      .map((id) => baza.mashgulotlar.get(id))
      .find((m) => m && !yashirin.has(m.id) && m.yosh[0] <= oy && oy <= m.yosh[1])
    if (!m) continue
    const nomi = odatNomi[o.id]?.nomi
    if (!nomi) throw new Error(`kontent/${til}/odatlar.json: «${o.id}» yoʻq`)
    mashgulotQosh(m)
    odatlar.push({ id: o.id, nomi, mashgulot: m.id })
  }

  const manbalar = {}
  for (const id of [...manbaIdlari].sort()) {
    const mb = baza.manbalar.get(id)
    if (!mb) throw new Error(`manbalar.json: «${id}» yoʻq`)
    manbalar[id] = { nomi: manbaNomi(til, id, mb), ...(mb.url ? { url: mb.url } : {}) }
  }

  return bolinmas({ til, oy, sohalar, mashgulotlar, afsonalar, odatlar, manbalar, oldingi })
}

/** «Savol»da chiqadigan metodlar: bazada hukmi borlar. Hukmsiz metod koʻrsatilmaydi. */
export function hukmliMetodlar() {
  return [...bazaniOqi().metodlar.values()].filter((m) => m.hukm)
}

/** «Savol» ekrani: 55 tashvish va hukmi bor mashhur metodlar. */
export function savollarPaketi(til) {
  const baza = bazaniOqi()
  const qisqa = oqi(til, 'savollar.json')
  if (!qisqa) throw new Error(`kontent/${til}/savollar.json topilmadi`)
  const qisqaMetod = oqi(til, 'metodlar.json')
  if (!qisqaMetod) throw new Error(`kontent/${til}/metodlar.json topilmadi`)
  const manbalar = {}
  const yozuvlar = [...baza.muammolar.values()].map((p) => {
    const q = qisqa.yozuvlar[p.id]
    if (!q) throw new Error(`kontent/${til}/savollar.json: «${p.id}» yoʻq`)
    for (const id of p.manba ?? []) {
      const mb = baza.manbalar.get(id)
      if (mb) manbalar[id] = { nomi: manbaNomi(til, id, mb), ...(mb.url ? { url: mb.url } : {}) }
    }
    return {
      id: p.id,
      tartib: q.tartib,
      yosh: p.yosh,
      soha: p.qitalar[0],
      yorliq: q.yorliq,
      sinonimlar: q.sinonimlar ?? [],
      rang: q.holat_rangi,
      holat_matni: q.holat_matni,
      javob: q.javob,
      ...(q.yosh_boyicha?.length
        ? {
            yosh_boyicha: q.yosh_boyicha.map((b) => ({
              dan: b.dan,
              rang: b.holat_rangi,
              holat_matni: b.holat_matni,
              ...(b.javob ? { javob: b.javob } : {}),
            })),
          }
        : {}),
      // Kunlar bilan oʻlchanadigan chegara: «3 haftada ham vazniga qaytmasa» (oy nuqtasi buni bilmaydi).
      ...(q.kun_boyicha ? { kun_boyicha: q.kun_boyicha.map((b) => ({ dan: b.dan_kun, rang: b.holat_rangi, holat_matni: b.holat_matni, javob: b.javob })) } : {}),
      nima_qilay: (q.nima_qilay ?? []).map((b) => b.matn),
      ...bazaMatni(til, 'muammolar.json', p.id, ['nomi', 'izoh', 'qachon_shifokorga', 'darhol', 'tez_yordam'], p),
      m: p.manba ?? [],
    }
  })
  yozuvlar.sort((a, b) => a.tartib - b.tartib)

  const metodlar = hukmliMetodlar().map((m) => {
    const q = qisqaMetod.yozuvlar[m.id]
    if (!q) throw new Error(`kontent/${til}/metodlar.json: «${m.id}» yoʻq`)
    for (const id of m.manba) {
      const mb = baza.manbalar.get(id)
      if (!mb) throw new Error(`manbalar.json: «${id}» yoʻq`)
      manbalar[id] = { nomi: manbaNomi(til, id, mb), ...(mb.url ? { url: mb.url } : {}) }
    }
    return {
      id: m.id,
      tartib: q.tartib,
      yosh: m.yosh,
      soha: m.qitalar[0],
      hukm: m.hukm,
      yorliq: q.yorliq,
      sinonimlar: q.sinonimlar ?? [],
      javob: q.javob,
      ...bazaMatni(til, 'metodlar.json', m.id, METOD_MAYDONLARI, m),
      dalil: m.dalil,
      m: m.manba,
    }
  })
  metodlar.sort((a, b) => a.tartib - b.tartib)
  return bolinmas({ til, holat: qisqa.holat, yozuvlar, shoshilinch: umumiyFayl('shoshilinch.json').savollar, metodHolati: qisqaMetod.holat, metodlar, manbalar })
}

/**
 * «Oʻyin» ekrani: kontent/oyinlar.json dagi tanlangan oʻyinlar. Hammasi bazadagi
 * mashgʻulotlar: qisqa jumla kontent/<til>/mashgulotlar.json dan, qolgani bazadan.
 */
export function oyinPaketi(til) {
  const baza = bazaniOqi()
  const royxat = umumiyFayl('oyinlar.json')
  if (!royxat) throw new Error('kontent/oyinlar.json topilmadi')
  const qisqa = oqi(til, 'mashgulotlar.json')?.yozuvlar ?? {}
  const yashirin = yashirinMashgulotlar()
  const manbalar = {}
  const oyinlar = royxat.oyinlar.map((id) => {
    const m = baza.mashgulotlar.get(id)
    if (!m) throw new Error(`kontent/oyinlar.json: «${id}» bazada yoʻq`)
    if (yashirin.has(id)) throw new Error(`kontent/oyinlar.json: «${id}» yashirilgan (kontent/yashirilgan.json)`)
    const q = qisqa[id]
    if (!q) throw new Error(`kontent/${til}/mashgulotlar.json: «${id}» yoʻq`)
    for (const mid of m.manba ?? []) {
      const mb = baza.manbalar.get(mid)
      if (!mb) throw new Error(`manbalar.json: «${mid}» yoʻq`)
      manbalar[mid] = { nomi: manbaNomi(til, mid, mb), ...(mb.url ? { url: mb.url } : {}) }
    }
    return {
      id,
      yosh: m.yosh,
      soha: m.qitalar.find((s) => OYIN_SOHALARI.includes(s)) ?? m.qitalar[0],
      matn: q.matn,
      ...(q.rasm ? { rasm: q.rasm } : {}),
      daqiqa: m.daqiqa,
      milliy: Boolean(m.milliy),
      ...bazaMatni(til, 'mashgulotlar.json', id, MASHGULOT_MAYDONLARI, m),
      m: m.manba ?? [],
    }
  })
  return bolinmas({ til, holat: royxat.holat, oyinlar, manbalar })
}

/**
 * «Oʻsish» ekranidagi oʻlchamlar: JSST jadvallaridan vazn, boʻy va bosh aylanasi oraligʻi.
 * Raqamlar bazadan oʻzgarishsiz oʻtadi, izohlar bazadagi `izohlar` dan.
 */
export function olchamPaketi(til) {
  const { olchamlar, manbalar: bazaManbalari } = bazaniOqi()
  const qisqa = oqi(til, 'olchamlar.json')
  if (!qisqa) throw new Error(`kontent/${til}/olchamlar.json topilmadi`)
  const manbalar = {}
  const manba = (idlar) => {
    for (const id of idlar) {
      const mb = bazaManbalari.get(id)
      if (!mb) throw new Error(`manbalar.json: «${id}» yoʻq`)
      manbalar[id] = { nomi: manbaNomi(til, id, mb), ...(mb.url ? { url: mb.url } : {}) }
    }
    return idlar
  }
  const izohlar = olchamlar.izohlar.map((z) => ({
    id: z.id,
    bolim: z.bolim,
    yosh: z.yosh,
    ...bazaMatni(til, 'olchamlar.json', z.id, ['matn'], z),
    m: manba(z.manba),
  }))
  return {
    ...bolinmas({ til, holat: qisqa.holat, matn: qisqa.yozuvlar.karta.matn, izohlar }),
    hafta: olchamlar.hafta,
    oy: olchamlar.oy,
    manbalar,
  }
}
