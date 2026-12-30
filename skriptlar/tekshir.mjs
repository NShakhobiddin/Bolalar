// Kontent tekshiruvi (TZ 6.3, 3-qadam). Ishlatish: node skriptlar/tekshir.mjs
// Xato boʻlsa 1 kod bilan chiqadi: ilova yigʻilmaydi va CI toʻxtaydi.
//
// Nimani tekshiradi:
// - qamrov: bazadagi har koʻnikma, mashgʻulot, afsona, natija va tashvish uchun matn bor;
// - manba_maydon bazadagi haqiqiy maydonni koʻrsatadi;
// - soʻz soni chegaralari;
// - raqamlar: qisqa matndagi har raqam manba matnida bor (yangi raqam qoʻshilmagan);
// - yozuv: ʻ ʼ « », emoji va kirill yoʻq;
// - sariq va qizil natijalar shifokorga yoʻnaltiradi;
// - «Oʻyin» roʻyxati bazadagi mashgʻulotlardan va har oyga yetarli;
// - kundalik odatlar bazadagi mashgʻulotga bogʻlangan va har oyga kamida bittadan;
// - metodlar: bazadagi hukmi bor har metod uchun matn va (ruschada) tarjima bor;
// - oʻlchamlar jadvali toʻliq (har hafta va oy, ikki jins), tartibli va manbali;
// - «Bugun»: har koʻnikma va afsonaga katta rasm, har koʻnikmaga yoʻnalish, har yoshga bosqich nomi;
// - har til uchun paketlar yigʻiladi.

import { existsSync, readdirSync, readFileSync } from 'node:fs'
import path from 'node:path'
import { bazaniOqi, ILDIZ, json, kartaId, KONTENT, natijaManbalari, RANGLAR, SOHALAR } from './baza.mjs'
import { lotin, raqamlar, sozlarSoni, yozuvXatolari } from './yozuv.mjs'
import {
  hukmliMetodlar,
  olchamPaketi,
  oyinPaketi,
  savollarPaketi,
  tilTayyormi,
  TILLAR,
  yashirinMashgulotlar,
  YONALISHLAR,
  yonalishi,
  yoshPaketi,
} from './yigish.mjs'

const HOLATLAR = ['qoralama', 'mutaxassis_tekshiruvida', 'tasdiqlangan']
const CHEGARA = { matn: 15, savol: 7, yorliq: 3, holat_matni: 4, javob: 15, band: 10 }
const HUKMLAR = ['tavsiya_etiladi', 'ehtiyotkorlik', 'tavsiya_etilmaydi']
/** Ilova 6 yoshgacha (72 oy): undan katta yoshga katta rasm va bosqich nomi shart emas. */
const ILOVA_OXIRI = 72
/** «Oʻyin» ekranida har oylik bolaga kamida shuncha oʻyin boʻlsin. */
const OYIN_KAMIDA = 5

const YONALTIRISH = {
  uz: /shifokor|psixolog|tez yordam|logoped|\b103\b/i,
  ru: /врач|педиатр|психолог|скор(ую|ая|ой)|логопед|\b103\b/i,
}

export function kontentniTekshir() {
  const xatolar = []
  const ogohlar = []
  const baza = bazaniOqi()
  const belgilar = json(path.join(KONTENT, 'belgilar.json'))
  const yoshlar = json(path.join(KONTENT, 'yoshlar.json'))

  if (JSON.stringify(yoshlar.map((y) => y.oy)) !== JSON.stringify(baza.yoshlar)) {
    xatolar.push('yoshlar.json: yosh nuqtalari baza bilan mos emas')
  }

  // --- Yashirilgan mashgʻulotlar: bazada bor, ilovada koʻrsatilmaydi ---
  const yashirin = yashirinMashgulotlar()
  for (const id of yashirin) if (!baza.mashgulotlar.has(id)) xatolar.push(`yashirilgan.json: «${id}» bazada yoʻq`)

  // --- «Oʻyin» roʻyxati (tilga bogʻliq emas) ---
  const oyinFayli = path.join(KONTENT, 'oyinlar.json')
  const oyinlar = existsSync(oyinFayli) ? json(oyinFayli) : null
  if (!oyinlar) xatolar.push('oyinlar.json: fayl yoʻq')
  else {
    if (!HOLATLAR.includes(oyinlar.holat)) xatolar.push(`oyinlar.json: holat «${oyinlar.holat}» notoʻgʻri`)
    const royxat = new Set()
    for (const id of oyinlar.oyinlar ?? []) {
      if (!baza.mashgulotlar.has(id)) xatolar.push(`oyinlar.json: «${id}» bazada yoʻq`)
      if (royxat.has(id)) xatolar.push(`oyinlar.json: «${id}» takrorlangan`)
      if (yashirin.has(id)) xatolar.push(`oyinlar.json: «${id}» yashirilgan, roʻyxatda boʻlmasin`)
      royxat.add(id)
    }
    for (const id of Object.keys(oyinlar.chiqarilgan ?? {})) {
      if (!baza.mashgulotlar.has(id)) xatolar.push(`oyinlar.json: chiqarilgan «${id}» bazada yoʻq`)
      if (royxat.has(id)) xatolar.push(`oyinlar.json: «${id}» ham roʻyxatda, ham chiqarilgan`)
    }
    for (let oy = 0; oy <= baza.yoshlar.at(-1); oy++) {
      const n = [...royxat].filter((id) => {
        const m = baza.mashgulotlar.get(id)
        return m && m.yosh[0] <= oy && oy <= m.yosh[1]
      }).length
      if (n < OYIN_KAMIDA) xatolar.push(`oyinlar.json: ${oy} oylik bolaga ${n} ta oʻyin (kamida ${OYIN_KAMIDA})`)
    }

    // --- Oʻyin qadamlari rasmlari (dizayn/oyinlar, skriptlar/oyin_rasm yasaydi) ---
    const rasmPapka = path.join(ILDIZ, 'dizayn', 'oyinlar')
    const rasmFayli = path.join(rasmPapka, 'royxat.json')
    const rasmlar = existsSync(rasmFayli) ? json(rasmFayli) : {}
    for (const [id, qadamlar] of Object.entries(rasmlar)) {
      const m = baza.mashgulotlar.get(id)
      if (!royxat.has(id)) xatolar.push(`oyinlar/royxat.json: «${id}» oʻyinlar roʻyxatida yoʻq`)
      if (!m) continue
      if (!Array.isArray(qadamlar) || qadamlar.length !== m.qadamlar.length) {
        xatolar.push(`oyinlar/royxat.json: «${id}» ${qadamlar?.length} rasm, bazada ${m.qadamlar.length} qadam`)
      }
      for (const nom of qadamlar ?? []) {
        if (nom && !existsSync(path.join(rasmPapka, `${nom}.svg`))) xatolar.push(`oyinlar/royxat.json: ${nom}.svg yoʻq`)
      }
    }
    // Qahramonlar koʻrinishi: ilova har rasmdagi `/*k*/…/**/` boʻlagini almashtiradi (ilova/src/qahramon.ts)
    const korinish = existsSync(path.join(rasmPapka, 'korinish.json')) ? json(path.join(rasmPapka, 'korinish.json')) : null
    if (!korinish) xatolar.push('oyinlar/korinish.json: fayl yoʻq')
    const belgisiz = (svg) => svg.split('/*k*/').length !== 2 || !/\/\*k\*\/[^<]*?\/\*\*\//.test(svg)
    for (const nom of ['quchoq', 'bagrida', 'bola', 'uyqu']) {
      const fayl = path.join(ILDIZ, 'dizayn', 'rasmlar', `${nom}.svg`)
      if (!existsSync(fayl) || belgisiz(readFileSync(fayl, 'utf8'))) xatolar.push(`rasmlar/${nom}.svg: rasm yoki koʻrinish belgisi yoʻq`)
    }
    // «Savol» yuzlari (dizayn/yuzlar): har tashvishda bor
    const yuzPapka = path.join(ILDIZ, 'dizayn', 'yuzlar')
    const yuzlar = new Set(existsSync(yuzPapka) ? readdirSync(yuzPapka).map((f) => f.replace(/\.svg$/, '')) : [])
    const tashvishlar = savollarPaketi('uz').yozuvlar
    for (const { id } of tashvishlar) if (!yuzlar.has(id)) xatolar.push(`yuzlar/${id}.svg: tashvishning yuzi yoʻq`)
    // «Shoshilinch» guruhi: bazadagi tashvishlar, takrorsiz; tez yordam belgilari yozilgan hamma tashvish shu yerda
    const shoshilinch = json(path.join(KONTENT, 'shoshilinch.json')).savollar
    if (new Set(shoshilinch).size !== shoshilinch.length) xatolar.push('shoshilinch.json: takrorlangan kalit')
    for (const id of shoshilinch) if (!baza.muammolar.has(id)) xatolar.push(`shoshilinch.json: «${id}» bazada yoʻq`)
    for (const p of baza.muammolar.values()) if (p.tez_yordam && !shoshilinch.includes(p.id)) xatolar.push(`shoshilinch.json: «${p.id}» yoʻq`)
    for (const id of yuzlar) {
      if (!tashvishlar.some((x) => x.id === id)) xatolar.push(`yuzlar/${id}.svg: bunday tashvish yoʻq`)
      const svg = readFileSync(path.join(yuzPapka, `${id}.svg`), 'utf8')
      if (/class="korpa"/.test(svg) && tashvishlar.some((x) => x.id === id && x.yosh[0] < 12)) xatolar.push(`yuzlar/${id}.svg: 1 yoshgacha chaqaloq koʻrpasiz chiziladi (xavfsiz uyqu)`)
      if (belgisiz(svg) || !/<style class="h">@keyframes/.test(svg)) xatolar.push(`yuzlar/${id}.svg: koʻrinish belgisi yoki harakat uslubi yoʻq`)
    }
    for (const nom of Object.values(rasmlar).flat().filter(Boolean)) {
      const fayl = path.join(rasmPapka, `${nom}.svg`)
      if (!existsSync(fayl)) continue
      const svg = readFileSync(fayl, 'utf8')
      if (belgisiz(svg)) xatolar.push(`oyinlar/${nom}.svg: koʻrinish belgisi yoʻq`)
      if (!/ data-yaqin="\d+ -?\d+ \d+ \d+"/.test(svg)) xatolar.push(`oyinlar/${nom}.svg: yaqin koʻrinish oʻlchovi yoʻq (node skriptlar/qirqim.mjs)`)
      if (svg.split('<style class="h">@keyframes').length !== 2) xatolar.push(`oyinlar/${nom}.svg: harakat uslubi alohida emas`)
    }
    for (const til of korinish ? TILLAR : []) {
      const matnlar = existsSync(path.join(KONTENT, til, 'interfeys.json')) ? json(path.join(KONTENT, til, 'interfeys.json')) : {}
      const kalitlar = [
        ...Object.entries(korinish.qatlam).flatMap(([b, q]) => [b, ...(b === 'jins' ? [] : q.turlar.map((x) => `${b}_${x}`))]),
        ...Object.entries(korinish.rang).flatMap(([b, r]) => [b, ...Object.keys(r).map((x) => `${b}_${x}`)]),
      ]
      for (const k of kalitlar) if (!matnlar[`qahramon.${k}`]) xatolar.push(`[${til}] interfeys.json: «qahramon.${k}» yoʻq`)
    }
    const rasmsiz = [...royxat].filter((id) => !rasmlar[id]).length
    if (rasmsiz) ogohlar.push(`oyinlar: ${rasmsiz} ta oʻyinning qadam rasmi hali yoʻq`)
  }

  // --- Kundalik odatlar (hisobotning 6-boʻlimi): bazadagi mashgʻulotga bogʻlanadi ---
  const odatFayli = path.join(KONTENT, 'odatlar.json')
  const odatlar = existsSync(odatFayli) ? json(odatFayli) : null
  if (!odatlar) xatolar.push('odatlar.json: fayl yoʻq')
  else {
    if (!HOLATLAR.includes(odatlar.holat)) xatolar.push(`odatlar.json: holat «${odatlar.holat}» notoʻgʻri`)
    const idlar = new Set()
    for (const od of odatlar.odatlar ?? []) {
      if (idlar.has(od.id)) xatolar.push(`odatlar.json: «${od.id}» takrorlangan`)
      idlar.add(od.id)
      for (const id of od.mashgulotlar ?? []) {
        if (!baza.mashgulotlar.has(id)) xatolar.push(`odatlar.json: «${od.id}» → «${id}» bazada yoʻq`)
        if (yashirin.has(id)) xatolar.push(`odatlar.json: «${od.id}» → «${id}» yashirilgan`)
      }
    }
    for (let oy = 0; oy <= baza.yoshlar.at(-1); oy++) {
      const bor = (odatlar.odatlar ?? []).some((od) =>
        (od.mashgulotlar ?? []).some((id) => {
          const m = baza.mashgulotlar.get(id)
          return m && m.yosh[0] <= oy && oy <= m.yosh[1]
        }),
      )
      if (!bor) xatolar.push(`odatlar.json: ${oy} oylik bolaga odat yoʻq`)
    }
    for (const til of TILLAR) {
      const nomlar = existsSync(path.join(KONTENT, til, 'odatlar.json')) ? json(path.join(KONTENT, til, 'odatlar.json')).yozuvlar : null
      if (!nomlar) {
        xatolar.push(`[${til}] odatlar.json: fayl yoʻq`)
        continue
      }
      for (const id of idlar) {
        const nom = nomlar[id]?.nomi
        if (!nom) xatolar.push(`[${til}] odatlar.json: «${id}» nomi yoʻq`)
        else {
          if (sozlarSoni(nom) > CHEGARA.yorliq) xatolar.push(`[${til}] odatlar.json: «${id}» nomi ${CHEGARA.yorliq} soʻzdan uzun`)
          for (const sabab of yozuvXatolari(nom, til)) xatolar.push(`[${til}] odatlar.json: ${sabab} — «${nom}»`)
        }
      }
      for (const id of Object.keys(nomlar)) if (!idlar.has(id)) xatolar.push(`[${til}] odatlar.json: «${id}» roʻyxatda yoʻq`)
    }
  }

  // --- Oʻlchamlar jadvali (tilga bogʻliq emas): JSST dan skriptlar/olchamlar.py yigʻadi ---
  const olcham = baza.olchamlar
  const OLCHAM_UZUNLIGI = { hafta: { vazn: 14, boy: 14, bosh: 14 }, oy: { vazn: 108, boy: 108, bosh: 25 } }
  for (const [davr, olchovlar] of Object.entries(OLCHAM_UZUNLIGI)) {
    for (const jins of ['qiz', 'ogil']) {
      for (const [nom, uzunlik] of Object.entries(olchovlar)) {
        const qatorlar = olcham[davr]?.[jins]?.[nom] ?? []
        const joy = `olchamlar.json: ${davr}.${jins}.${nom}`
        if (qatorlar.length !== uzunlik) xatolar.push(`${joy}: ${qatorlar.length} qator, kutilgan ${uzunlik}`)
        qatorlar.forEach((q, i) => {
          if (!(q.length === 3 && q.every(Number.isFinite) && 0 < q[0] && q[0] < q[1] && q[1] < q[2])) xatolar.push(`${joy}[${i}]: «${q}» tartibsiz`)
          if (i > 0 && q[1] < qatorlar[i - 1][1]) xatolar.push(`${joy}[${i}]: mediana kamaygan`)
        })
      }
    }
  }
  for (const id of [...Object.values(olcham.jadval_manba).flat(), ...olcham.izohlar.flatMap((z) => z.manba)]) {
    if (!baza.manbalar.has(id)) xatolar.push(`olchamlar.json: «${id}» manbasi yoʻq`)
  }

  // --- Metodlar: hukm bazada, qisqa javob kontentda ---
  const metodlar = new Map(hukmliMetodlar().map((m) => [m.id, m]))
  for (const [id, m] of metodlar) {
    if (!HUKMLAR.includes(m.hukm)) xatolar.push(`metodlar.json: «${id}» hukmi «${m.hukm}» notoʻgʻri`)
    for (const mid of m.manba) if (!baza.manbalar.has(mid)) xatolar.push(`metodlar.json: «${id}» → «${mid}» manbasi yoʻq`)
  }

  // --- «Bugun»ning katta rasmlari: har koʻnikma va afsonaga bittadan ---
  const yonalishlar = json(path.join(KONTENT, 'yonalishlar.json')).yonalishlar
  if (Object.keys(yonalishlar).join() !== YONALISHLAR.join()) xatolar.push(`yonalishlar.json: kalitlar ${YONALISHLAR.join(', ')} boʻlsin`)
  const boshRasmlar = json(path.join(KONTENT, 'bosh-rasmlar.json'))
  const boshRasm = (joy, r) => {
    const [, tur, nom] = String(r).match(/^(?:(bosh|narsa):)?(.+)$/) ?? []
    const f = tur === 'bosh' ? ['rasmlar', nom] : tur === 'narsa' ? ['belgilar', `narsa-${nom}`] : ['oyinlar', nom]
    if (!existsSync(path.join(ILDIZ, 'dizayn', f[0], `${f[1]}.svg`))) xatolar.push(`bosh-rasmlar.json: ${joy} → «${r}» rasmi yoʻq`)
  }
  for (const oy of baza.yoshlar) {
    for (const soha of SOHALAR) {
      const id = kartaId(oy, soha)
      const holatlar = baza.karta.get(id).normal_holat
      const r = boshRasmlar.konikmalar[id]
      if (r) {
        if (r.length !== holatlar.length) xatolar.push(`bosh-rasmlar.json: ${id} da ${r.length} rasm, bazada ${holatlar.length} koʻnikma`)
        r.forEach((q, i) => boshRasm(`${id}[${i}]`, q))
      } else if (oy < ILOVA_OXIRI) xatolar.push(`bosh-rasmlar.json: ${id} yoʻq`)
      if (soha === 'muhit' || oy >= ILOVA_OXIRI) continue
      for (const n of holatlar) if (!yonalishi(soha, n.soha)) xatolar.push(`yonalishlar.json: «${n.soha}» (${id}) hech bir yoʻnalishda yoʻq`)
    }
  }
  for (const id of baza.afsonalar.keys()) {
    if (boshRasmlar.afsonalar[id]) boshRasm(id, boshRasmlar.afsonalar[id])
    else xatolar.push(`bosh-rasmlar.json: «${id}» afsonasi yoʻq`)
  }
  // Ilovada koʻrinadigan har mashgʻulotning rasmi bor: oʻyin qadami yoki shu fayldagi rasm.
  const qadamRasmlari = json(path.join(ILDIZ, 'dizayn', 'oyinlar', 'royxat.json'))
  for (const [id, r] of Object.entries(boshRasmlar.mashgulotlar)) {
    if (!baza.mashgulotlar.has(id)) xatolar.push(`bosh-rasmlar.json: «${id}» mashgʻuloti bazada yoʻq`)
    boshRasm(id, r)
  }
  for (const oy of baza.yoshlar.filter((o) => o < ILOVA_OXIRI)) {
    for (const soha of SOHALAR) {
      for (const { id } of baza.karta.get(kartaId(oy, soha)).mashgulotlar) {
        if (!yashirin.has(id) && !qadamRasmlari[id] && !boshRasmlar.mashgulotlar[id]) xatolar.push(`bosh-rasmlar.json: «${id}» mashgʻulotining rasmi yoʻq`)
      }
    }
  }
  for (const id of Object.keys(boshRasmlar.konikmalar)) if (!baza.karta.has(id)) xatolar.push(`bosh-rasmlar.json: «${id}» kartasi bazada yoʻq`)
  for (const id of Object.keys(boshRasmlar.afsonalar)) if (!baza.afsonalar.has(id)) xatolar.push(`bosh-rasmlar.json: «${id}» afsonasi bazada yoʻq`)

  const hisobot = {}

  for (const til of TILLAR) {
    const papka = path.join(KONTENT, til)
    if (!existsSync(papka)) {
      if (til === 'uz') xatolar.push('kontent/uz papkasi yoʻq')
      continue
    }
    const x = (joy, sabab) => xatolar.push(`[${til}] ${joy}: ${sabab}`)
    const o = (joy, sabab) => ogohlar.push(`[${til}] ${joy}: ${sabab}`)
    // Bosqich nomi har tilda: «1,5 yosh», «1,5 года». Raqamlari oʻzbekcha nom bilan bir xil boʻlsin.
    const yoshNomi = new Map(yoshlar.map((y) => [y.oy, y.nom?.[til]]))
    for (const y of yoshlar) {
      const nom = y.nom?.[til]
      if (typeof nom !== 'string' || nom === '') x(`yoshlar.json: ${y.oy}`, 'bosqich nomi yoʻq')
      else {
        for (const sabab of yozuvXatolari(nom, til)) x(`yoshlar.json: ${y.oy}`, `${sabab} — «${nom}»`)
        if (raqamlar(nom).join() !== raqamlar(y.nom.uz ?? '').join()) x(`yoshlar.json: ${y.oy}`, `raqam oʻzbekcha nomdan farq qiladi — «${nom}»`)
      }
    }
    const sanoq = { konikma: 0, savol: 0, mashgulot: 0, afsona: 0, natija: 0, tashvish: 0, metod: 0, qoralama: 0, jami: 0 }

    const fayl = (...qism) => {
      const f = path.join(papka, ...qism)
      if (!existsSync(f)) return null
      try {
        return json(f)
      } catch (e) {
        x(qism.join('/'), `JSON xato: ${e.message}`)
        return null
      }
    }

    /** Ekranga chiqadigan bitta matnni tekshiradi. */
    const matnTekshir = (joy, matn, chegara, manbaMatni, qoshimchaRaqamlar = []) => {
      if (typeof matn !== 'string' || matn.trim() === '') return x(joy, 'boʻsh matn')
      for (const sabab of yozuvXatolari(matn, til)) x(joy, `${sabab} — «${matn}»`)
      const soz = sozlarSoni(matn)
      if (soz > chegara) x(joy, `${soz} soʻz, chegara ${chegara} — «${matn}»`)
      if (manbaMatni != null) {
        const bor = new Set([...raqamlar(manbaMatni), ...qoshimchaRaqamlar])
        for (const r of raqamlar(matn)) {
          if (!bor.has(r)) x(joy, `«${r}» raqami manbada yoʻq — «${matn}»`)
        }
      }
    }
    const holatTekshir = (joy, holat) => {
      if (!HOLATLAR.includes(holat)) x(joy, `holat «${holat}» notoʻgʻri (${HOLATLAR.join(', ')})`)
      return holat
    }

    // --- Koʻnikmalar ---
    for (const oy of baza.yoshlar) {
      const nom = `konikmalar/${oy}oy.json`
      const f = fayl('konikmalar', `${oy}oy.json`)
      if (!f) {
        x(nom, 'fayl yoʻq')
        continue
      }
      if (f.yosh_oy !== oy) x(nom, `yosh_oy ${f.yosh_oy}, kutilgan ${oy}`)
      const holat = holatTekshir(nom, f.holat)
      const kutilgan = SOHALAR.map((s) => kartaId(oy, s))
      for (const k of Object.keys(f.kartalar ?? {})) if (!kutilgan.includes(k)) x(nom, `ortiqcha karta «${k}»`)
      // Kartaning oʻz yoshi raqam sifatida ishlatilishi mumkin: «2 yoshda», «1,5 yoshda», «15 oyda».
      const yoshRaqamlari = [...raqamlar(yoshNomi.get(oy) ?? ''), String(oy)]
      for (const soha of SOHALAR) {
        const id = kartaId(oy, soha)
        const k = baza.karta.get(id)
        const royxat = f.kartalar?.[id]
        if (!Array.isArray(royxat)) {
          x(nom, `«${id}» yoʻq`)
          continue
        }
        if (royxat.length !== k.normal_holat.length) {
          x(id, `bazada ${k.normal_holat.length} ta koʻnikma, kontentda ${royxat.length} ta`)
          continue
        }
        royxat.forEach((q, i) => {
          const joy = `${id}.normal_holat[${i}]`
          const n = k.normal_holat[i]
          if (q.manba_maydon !== joy) x(joy, `manba_maydon «${q.manba_maydon}»`)
          const manbaMatni = `${n.matn} ${n.asl_matn ?? ''}`
          matnTekshir(`${joy}.matn`, q.matn, CHEGARA.matn, manbaMatni, yoshRaqamlari)
          sanoq.konikma++
          if (holat === 'qoralama') sanoq.qoralama++
          if (soha === 'muhit') {
            if (q.savol != null) x(joy, 'muhit kartasida savol boʻlmaydi')
          } else if (q.savol != null) {
            // `savol` ixtiyoriy: ona kuzata olmaydigan yoki «Hali yoʻq» javobi maʼnosiz bandlarda yozilmaydi.
            matnTekshir(`${joy}.savol`, q.savol, CHEGARA.savol, manbaMatni, yoshRaqamlari)
            if (typeof q.savol === 'string' && /[.!?]$/.test(q.savol)) x(`${joy}.savol`, `oxirida tinish belgisi — «${q.savol}»`)
            sanoq.savol++
          }
        })
      }
    }

    // --- Bosqich nomlari: har yoshda bitta, ostida qaysi koʻnikma jumlasi chiqishi manba_maydon da ---
    const bosqichlar = fayl('bosqichlar.json')
    if (!bosqichlar) x('bosqichlar.json', 'fayl yoʻq')
    else {
      holatTekshir('bosqichlar.json', bosqichlar.holat)
      for (const oy of baza.yoshlar) {
        const b = bosqichlar.yozuvlar[oy]
        if (!b) {
          if (oy < ILOVA_OXIRI) x('bosqichlar.json', `${oy} oy yoʻq`)
          continue
        }
        matnTekshir(`bosqichlar.json: ${oy}`, b.nomi, CHEGARA.yorliq, '')
        const [, id, i] = String(b.manba_maydon).match(/^(\d+oy_(?!muhit)\w+)\.normal_holat\[(\d+)\]$/) ?? []
        if (!id || !id.startsWith(`${oy}oy_`) || !baza.karta.get(id)?.normal_holat[Number(i)]) x(`bosqichlar.json: ${oy}`, `manba_maydon «${b.manba_maydon}»`)
      }
    }

    // --- Mashgʻulotlar va afsonalar ---
    const kutubxona = (nom, asos, sanoqKaliti) => {
      const f = fayl(`${nom}.json`)
      if (!f) return x(`${nom}.json`, 'fayl yoʻq')
      const holat = holatTekshir(`${nom}.json`, f.holat)
      for (const id of Object.keys(f.yozuvlar ?? {})) if (!asos.has(id)) x(`${nom}.json`, `bazada yoʻq id «${id}»`)
      for (const [id, asl] of asos) {
        const q = f.yozuvlar?.[id]
        if (!q) {
          x(`${nom}.json`, `«${id}» yoʻq`)
          continue
        }
        const kutilganManba = `kutubxona/${nom}.json: ${id}`
        if (q.manba_maydon !== kutilganManba && !String(q.manba_maydon).startsWith(`${kutilganManba}.`)) {
          x(`${nom}: ${id}`, `manba_maydon «${q.manba_maydon}»`)
        }
        matnTekshir(`${nom}: ${id}.matn`, q.matn, CHEGARA.matn, JSON.stringify(asl))
        if (q.rasm != null && !belgilar.narsalar.includes(q.rasm)) x(`${nom}: ${id}`, `rasm «${q.rasm}» belgilar.json da yoʻq`)
        sanoq[sanoqKaliti]++
        if (holat === 'qoralama') sanoq.qoralama++
      }
    }
    kutubxona('mashgulotlar', baza.mashgulotlar, 'mashgulot')
    kutubxona('afsonalar', baza.afsonalar, 'afsona')

    // --- Natijalar ---
    const natijalar = fayl('natijalar.json')
    if (!natijalar) x('natijalar.json', 'fayl yoʻq')
    else {
      const holat = holatTekshir('natijalar.json', natijalar.holat)
      const kerak = natijaManbalari()
      for (const n of kerak) {
        const q = natijalar.yozuvlar?.find((y) => y.rang === n.rang && y.manba_matn === n.harakat)
        const joy = `natijalar: ${n.rang} «${n.harakat.slice(0, 40)}…»`
        if (!q) {
          x(joy, 'matn yoʻq')
          continue
        }
        if (q.manba_maydon !== `svetofor.${n.rang}.harakat`) x(joy, `manba_maydon «${q.manba_maydon}»`)
        matnTekshir(joy, q.matn, CHEGARA.matn, n.harakat)
        // Sariq va qizilda yoʻnaltirish boʻlishi shart (CLAUDE.md). Muhit sariq matni ham shifokorni tilga oladi.
        if (n.rang !== 'yashil' && typeof q.matn === 'string' && !YONALTIRISH[til].test(q.matn)) {
          x(joy, `«${n.rang}» natijada shifokorga yoʻnaltirish yoʻq — «${q.matn}»`)
        }
        sanoq.natija++
        if (holat === 'qoralama') sanoq.qoralama++
      }
      for (const y of natijalar.yozuvlar ?? []) {
        if (!kerak.some((n) => n.rang === y.rang && n.harakat === y.manba_matn)) {
          x('natijalar.json', `bazada yoʻq manba_matn «${String(y.manba_matn).slice(0, 50)}»`)
        }
      }
    }

    // --- Tashvishlar ---
    const savollar = fayl('savollar.json')
    if (!savollar) x('savollar.json', 'fayl yoʻq')
    else {
      const holat = holatTekshir('savollar.json', savollar.holat)
      const tartiblar = new Map()
      const yorliqlar = new Map()
      for (const id of Object.keys(savollar.yozuvlar ?? {})) if (!baza.muammolar.has(id)) x('savollar.json', `bazada yoʻq id «${id}»`)
      for (const [id, p] of baza.muammolar) {
        const q = savollar.yozuvlar?.[id]
        const joy = `savollar: ${id}`
        if (!q) {
          x(joy, 'yoʻq')
          continue
        }
        const manbaMatni = `${p.nomi} ${p.izoh} ${p.qachon_shifokorga} ${p.darhol ?? ''} ${p.tez_yordam ? `103 112 ${p.tez_yordam}` : ''} ${(p.birinchi_yordam ?? []).join(' ')}`
        if (q.manba_maydon !== `kutubxona/muammolar.json: ${id}`) x(joy, `manba_maydon «${q.manba_maydon}»`)
        if (!Number.isInteger(q.tartib)) x(joy, 'tartib butun son emas')
        else if (tartiblar.has(q.tartib)) x(joy, `tartib ${q.tartib} takrorlangan (${tartiblar.get(q.tartib)})`)
        else tartiblar.set(q.tartib, id)
        matnTekshir(`${joy}.yorliq`, q.yorliq, CHEGARA.yorliq, manbaMatni)
        if (yorliqlar.has(q.yorliq)) x(joy, `yorliq «${q.yorliq}» takrorlangan (${yorliqlar.get(q.yorliq)})`)
        // 360px ekranda «Savol» kartasiga sigʻadigan eng uzun soʻz (docs/dizayn.md).
        const uzunSoz = String(q.yorliq ?? '').split(/\s+/).find((s) => s.length > 12)
        if (uzunSoz) x(joy, `yorliqdagi «${uzunSoz}» soʻzi 12 harfdan uzun, kartaga sigʻmaydi`)
        yorliqlar.set(q.yorliq, id)
        if (!belgilar.savol.includes(q.belgi)) x(joy, `belgi «${q.belgi}» belgilar.json da yoʻq`)
        if (!RANGLAR.includes(q.holat_rangi)) x(joy, `holat_rangi «${q.holat_rangi}»`)
        matnTekshir(`${joy}.holat_matni`, q.holat_matni, CHEGARA.holat_matni, manbaMatni)
        matnTekshir(`${joy}.javob`, q.javob, CHEGARA.javob, manbaMatni)
        if (!Array.isArray(q.sinonimlar)) x(joy, 'sinonimlar roʻyxat emas')
        if (!Array.isArray(q.nima_qilay) || q.nima_qilay.length > 3) x(joy, 'nima_qilay: 0–3 band kutilgan')
        for (const [i, band] of (q.nima_qilay ?? []).entries()) {
          const bjoy = `${joy}.nima_qilay[${i}]`
          const mos = String(band.manba_maydon).match(/^kutubxona\/(muammolar|mashgulotlar)\.json: ([a-z0-9_]+)(\.[a-z_]+(\[\d+\])?)?$/)
          let bandManbasi = null
          if (!mos) x(bjoy, `manba_maydon «${band.manba_maydon}»`)
          else if (mos[1] === 'muammolar') {
            if (mos[2] !== id) x(bjoy, `boshqa tashvishga ishora: «${mos[2]}»`)
            // «.maydon[n]» bazada bor boʻlsin; birinchi yordam qadami oʻzbekchada soʻzma-soʻz bazadagidek.
            const [, maydon, , n] = String(band.manba_maydon).match(/\.([a-z_]+)(\[(\d+)\])?$/) ?? []
            const asl = maydon && maydon !== 'json' ? (n === undefined ? p[maydon] : p[maydon]?.[n]) : ''
            if (asl === undefined) x(bjoy, `bazada «${maydon}» maydoni yoʻq`)
            else if (til === 'uz' && maydon === 'birinchi_yordam' && lotin(asl) !== band.matn) x(bjoy, 'birinchi yordam qadami bazadagidan farq qiladi')
            bandManbasi = manbaMatni
          } else {
            const m = baza.mashgulotlar.get(mos[2])
            if (!m) x(bjoy, `mashgʻulot «${mos[2]}» bazada yoʻq`)
            else bandManbasi = JSON.stringify(m)
          }
          matnTekshir(bjoy, band.matn, CHEGARA.band, bandManbasi)
        }
        // Holat rangi bazada yoʻq: ehtiyotkorlik qoidalari (kontent/README.md).
        if (q.holat_rangi === 'yashil' && YONALTIRISH[til].test(q.holat_matni ?? '')) {
          o(joy, 'yashil holat matnida shifokor tilga olingan')
        }
        if (q.holat_rangi !== 'yashil' && !YONALTIRISH[til].test(`${q.holat_matni} ${q.javob}`)) {
          o(joy, `«${q.holat_rangi}» holatda holat_matni yoki javob shifokorni tilga olmaydi`)
        }
        if (til === 'uz' && q.holat_rangi !== 'qizil' && /^(kutmasdan|darhol)|— kutmasdan shifokorga$/i.test(p.qachon_shifokorga.trim()) ) {
          o(joy, `bazada shoshilinch yoʻnaltirish bor, rang esa «${q.holat_rangi}»`)
        }
        // Yoshga qarab boshqa holat: masalan, 12 oyda odatiy, 15 oyda shifokorga (kontent/README.md).
        if (q.yosh_boyicha !== undefined && !Array.isArray(q.yosh_boyicha)) x(joy, 'yosh_boyicha roʻyxat emas')
        let oldingiDan = p.yosh[0]
        for (const [i, b] of (q.yosh_boyicha ?? []).entries()) {
          const yjoy = `${joy}.yosh_boyicha[${i}]`
          if (!Number.isInteger(b.dan) || b.dan <= oldingiDan || b.dan > p.yosh[1]) {
            x(yjoy, `dan ${b.dan}: ${oldingiDan} dan katta va ${p.yosh[1]} dan oshmasligi kerak`)
          } else oldingiDan = b.dan
          if (!RANGLAR.includes(b.holat_rangi)) x(yjoy, `holat_rangi «${b.holat_rangi}»`)
          matnTekshir(`${yjoy}.holat_matni`, b.holat_matni, CHEGARA.holat_matni, manbaMatni)
          if (b.javob !== undefined) matnTekshir(`${yjoy}.javob`, b.javob, CHEGARA.javob, manbaMatni)
          if (b.holat_rangi === 'yashil' && YONALTIRISH[til].test(b.holat_matni ?? '')) {
            o(yjoy, 'yashil holat matnida shifokor tilga olingan')
          }
          if (b.holat_rangi !== 'yashil' && !YONALTIRISH[til].test(`${b.holat_matni} ${b.javob ?? q.javob}`)) {
            x(yjoy, `«${b.holat_rangi}» holatda shifokorga yoʻnaltirish yoʻq`)
          }
        }
        for (const [i, b] of (q.kun_boyicha ?? []).entries()) {
          const kjoy = `${joy}.kun_boyicha[${i}]`
          if (!Number.isInteger(b.dan_kun) || b.dan_kun < 1) x(kjoy, `dan_kun ${b.dan_kun}`)
          if (!RANGLAR.includes(b.holat_rangi)) x(kjoy, `holat_rangi «${b.holat_rangi}»`)
          matnTekshir(`${kjoy}.holat_matni`, b.holat_matni, CHEGARA.holat_matni, manbaMatni)
          matnTekshir(`${kjoy}.javob`, b.javob, CHEGARA.javob, manbaMatni)
          if (b.holat_rangi !== 'yashil' && !YONALTIRISH[til].test(`${b.holat_matni} ${b.javob}`)) x(kjoy, 'shifokorga yoʻnaltirish yoʻq')
        }
        sanoq.tashvish++
        if (holat === 'qoralama') sanoq.qoralama++
      }
    }

    // --- Metodlar ---
    const metodMatni = fayl('metodlar.json')
    if (!metodMatni) x('metodlar.json', 'fayl yoʻq')
    else {
      const holat = holatTekshir('metodlar.json', metodMatni.holat)
      const tarjima = til === 'uz' ? null : (fayl('baza', 'metodlar.json') ?? {})
      const korilgan = { tartib: new Set(), yorliq: new Set() }
      for (const id of Object.keys(metodMatni.yozuvlar ?? {})) if (!metodlar.has(id)) x('metodlar.json', `bazada hukmli metod emas: «${id}»`)
      for (const id of Object.keys(tarjima ?? {})) if (!metodlar.has(id)) x('baza/metodlar.json', `bazada hukmli metod emas: «${id}»`)
      for (const [id, m] of metodlar) {
        const q = metodMatni.yozuvlar?.[id]
        const joy = `metodlar: ${id}`
        if (!q) {
          x(joy, 'yoʻq')
          continue
        }
        const kutilgan = `kutubxona/metodlar.json: ${id}`
        if (q.manba_maydon !== kutilgan && !(q.manba_maydon?.startsWith(`${kutilgan}.`) && m[q.manba_maydon.slice(kutilgan.length + 1)])) {
          x(joy, `manba_maydon «${q.manba_maydon}»`)
        }
        for (const kalit of ['tartib', 'yorliq']) {
          if (korilgan[kalit].has(q[kalit])) x(joy, `${kalit} «${q[kalit]}» takrorlangan`)
          korilgan[kalit].add(q[kalit])
        }
        if (!Number.isInteger(q.tartib)) x(joy, 'tartib butun son emas')
        if (!Array.isArray(q.sinonimlar)) x(joy, 'sinonimlar roʻyxat emas')
        const asl = JSON.stringify([m.nomi, m.goya, m.qadamlar, m.dalil_izoh, m.ehtiyot])
        matnTekshir(`${joy}.yorliq`, q.yorliq, CHEGARA.yorliq, asl)
        const uzunSoz = String(q.yorliq ?? '').split(/\s+/).find((s) => s.length > 12)
        if (uzunSoz) x(joy, `yorliqdagi «${uzunSoz}» soʻzi 12 harfdan uzun, kartaga sigʻmaydi`)
        matnTekshir(`${joy}.javob`, q.javob, CHEGARA.javob, asl)
        if (tarjima) {
          const r = tarjima[id] ?? {}
          for (const kalit of ['nomi', 'goya', 'dalil_izoh', 'ehtiyot']) {
            if (m[kalit] != null) matnTekshir(`baza/metodlar.json: ${id}.${kalit}`, r[kalit], Infinity, m[kalit])
          }
          if (r.qadamlar?.length !== m.qadamlar.length) x(`baza/metodlar.json: ${id}`, `qadamlar soni ${r.qadamlar?.length}, bazada ${m.qadamlar.length}`)
          else r.qadamlar.forEach((s, i) => matnTekshir(`baza/metodlar.json: ${id}.qadamlar[${i}]`, s, Infinity, m.qadamlar[i]))
        }
        sanoq.metod++
        if (holat === 'qoralama') sanoq.qoralama++
      }
    }

    // --- Oʻlchamlar: kartadagi jumla va izohlar ---
    const olchamMatni = fayl('olchamlar.json')
    if (!olchamMatni) x('olchamlar.json', 'fayl yoʻq')
    else {
      holatTekshir('olchamlar.json', olchamMatni.holat)
      const karta = olchamMatni.yozuvlar?.karta
      const manbaId = String(karta?.manba_maydon).match(/^kutubxona\/olchamlar\.json: (.+)$/)?.[1].split(', ') ?? []
      const asl = manbaId.map((m) => olcham.izohlar.find((z) => `izohlar.${z.id}` === m))
      if (asl.length === 0 || asl.includes(undefined)) x('olchamlar.json: karta', `manba_maydon «${karta?.manba_maydon}»`)
      matnTekshir('olchamlar.json: karta', karta?.matn, CHEGARA.matn, asl.map((z) => z?.matn).join(' '))
      if (til !== 'uz') {
        const tarjima = fayl('baza', 'olchamlar.json') ?? {}
        for (const z of olcham.izohlar) matnTekshir(`baza/olchamlar.json: ${z.id}`, tarjima[z.id]?.matn, Infinity, z.matn)
        for (const id of Object.keys(tarjima)) if (!olcham.izohlar.some((z) => z.id === id)) x('baza/olchamlar.json', `bazada yoʻq id «${id}»`)
      }
    }

    // --- Interfeys ---
    const interfeys = fayl('interfeys.json')
    if (!interfeys) x('interfeys.json', 'fayl yoʻq')
    else {
      for (const [kalit, qiymat] of Object.entries(interfeys)) {
        for (const matn of Array.isArray(qiymat) ? qiymat : [qiymat]) {
          if (typeof matn !== 'string' || matn === '') {
            x(`interfeys.${kalit}`, 'boʻsh yoki matn emas')
            continue
          }
          // «Русский» til nomi har tilda oʻz yozuvida turadi.
          if (kalit.startsWith('profil.til_')) continue
          for (const sabab of yozuvXatolari(matn.replace(/\{[a-z_]+(:[^}]+)?\}/g, 'x'), til)) x(`interfeys.${kalit}`, `${sabab} — «${matn}»`)
        }
      }
      if (til !== 'uz') {
        const asos = json(path.join(KONTENT, 'uz', 'interfeys.json'))
        for (const k of Object.keys(asos)) if (!(k in interfeys)) x('interfeys.json', `«${k}» kaliti yoʻq`)
        for (const k of Object.keys(interfeys)) if (!(k in asos)) x('interfeys.json', `ortiqcha kalit «${k}»`)
        // Oʻrin belgilari ({n}, {ism}) ikki tilda bir xil: biri tushib qolsa, ekranda raqam yoki ism yoʻqoladi.
        const belgilari = (q) => [...new Set([...String(q).matchAll(/\{([a-z_]+)(?::[^}]+)?\}/g)].map((m) => m[1]))].sort().join()
        for (const [k, q] of Object.entries(asos)) {
          if (k in interfeys && !Array.isArray(q) && belgilari(q) !== belgilari(interfeys[k])) {
            x(`interfeys.${k}`, `oʻrin belgilari mos emas: «${q}» → «${interfeys[k]}»`)
          }
          if (Array.isArray(q) && (!Array.isArray(interfeys[k]) || interfeys[k].length !== q.length)) {
            x(`interfeys.${k}`, `roʻyxat uzunligi ${q.length} boʻlishi kerak`)
          }
        }
      }
    }

    // --- Paketlar yigʻiladimi ---
    const tayyor = tilTayyormi(til)
    if (tayyor && !xatolar.some((e) => e.startsWith(`[${til}]`))) {
      try {
        let hajm = 0
        for (const oy of baza.yoshlar) {
          const p = yoshPaketi(til, oy)
          hajm += JSON.stringify(p).length
          if (!SOHALAR.some((s) => p.sohalar[s].konikmalar.length > 0)) x(`${oy} oy`, 'hech bir sohada koʻnikma yoʻq')
        }
        hajm += JSON.stringify(savollarPaketi(til)).length
        hajm += JSON.stringify(oyinPaketi(til)).length
        hajm += JSON.stringify(olchamPaketi(til)).length
        sanoq.paketHajmiKB = Math.round(hajm / 1024)
      } catch (e) {
        x('paket', e.message)
      }
    }
    sanoq.jami = sanoq.konikma + sanoq.savol + sanoq.mashgulot + sanoq.afsona + sanoq.natija + sanoq.tashvish + sanoq.metod
    hisobot[til] = { tayyor, ...sanoq }
  }

  return { xatolar, ogohlar, hisobot }
}

// Toʻgʻridan-toʻgʻri ishga tushirilganda hisobot chiqaradi.
if (process.argv[1] && path.resolve(process.argv[1]) === path.resolve(new URL(import.meta.url).pathname)) {
  const { xatolar, ogohlar, hisobot } = kontentniTekshir()
  for (const [til, h] of Object.entries(hisobot)) {
    console.log(
      `${til}: ${h.tayyor ? 'toʻliq' : 'TOʻLIQ EMAS'} — koʻnikma ${h.konikma}, savol ${h.savol}, mashgʻulot ${h.mashgulot}, ` +
        `afsona ${h.afsona}, natija ${h.natija}, tashvish ${h.tashvish}, metod ${h.metod}; qoralama ${h.qoralama}` +
        (h.paketHajmiKB ? `; paketlar ${h.paketHajmiKB} KB` : ''),
    )
  }
  if (ogohlar.length) {
    console.log(`\nOgohlantirishlar (${ogohlar.length}):`)
    for (const s of ogohlar) console.log('  ' + s)
  }
  if (xatolar.length) {
    console.error(`\nXatolar (${xatolar.length}):`)
    for (const s of xatolar) console.error('  ' + s)
    process.exit(1)
  }
  console.log('\nKontent tekshiruvi: xato yoʻq.')
}
