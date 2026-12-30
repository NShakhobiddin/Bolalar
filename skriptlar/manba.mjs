// Qisqa matn yozish uchun manba paketlari (TZ 6.3, 1-qadam).
// Har birlik uchun: id, manba_maydon va bazadagi asl matn.
// Ishlatish: node skriptlar/manba.mjs <chiqish-papkasi>

import { mkdirSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { bazaniOqi, natijaManbalari, SOHALAR, kartaId, json, KONTENT } from './baza.mjs'

const chiqish = process.argv[2]
if (!chiqish) {
  console.error('Chiqish papkasini koʻrsating: node skriptlar/manba.mjs <papka>')
  process.exit(1)
}
mkdirSync(chiqish, { recursive: true })

const baza = bazaniOqi()
const yoshNomlari = new Map(json(path.join(KONTENT, 'yoshlar.json')).map((y) => [y.oy, y.nom.uz]))
const manbaNomi = (id) => `${id}: ${baza.manbalar.get(id)?.nomi ?? '?'}`
const yoz = (nom, qiymat) =>
  writeFileSync(path.join(chiqish, nom), JSON.stringify(qiymat, null, 1) + '\n')

// 1. Koʻnikmalar: har yosh nuqtasi alohida.
for (const oy of baza.yoshlar) {
  const kartalar = {}
  for (const soha of SOHALAR) {
    const k = baza.karta.get(kartaId(oy, soha))
    kartalar[k.id] = {
      soha,
      oraliq_izoh: k.oraliq_izoh?.matn ?? null,
      birliklar: k.normal_holat.map((n, i) => ({
        manba_maydon: `${k.id}.normal_holat[${i}]`,
        matn: n.matn,
        asl_matn: n.asl_matn ?? null,
        kichik_soha: n.soha ?? null,
        cdc: (n.manba ?? []).includes('S01'),
        manba: (n.manba ?? []).map(manbaNomi),
      })),
    }
  }
  yoz(`konikmalar_${oy}oy.json`, { yosh_oy: oy, yosh_nomi: yoshNomlari.get(oy), kartalar })
}

// 2. Mashgʻulotlar (160).
yoz(
  'mashgulotlar.json',
  [...baza.mashgulotlar.values()].map((m) => ({
    manba_maydon: `kutubxona/mashgulotlar.json: ${m.id}`,
    ...m,
    manba: m.manba.map(manbaNomi),
  })),
)

// 3. Afsonalar (33).
yoz(
  'afsonalar.json',
  [...baza.afsonalar.values()].map((a) => ({
    manba_maydon: `kutubxona/afsonalar.json: ${a.id}`,
    ...a,
    manba: (a.manba ?? []).map(manbaNomi),
  })),
)

// 4. «Oʻsish» natijalari: bazadagi har xil harakat matnlari.
yoz(
  'natijalar.json',
  natijaManbalari().map((n) => ({
    rang: n.rang,
    manba_matn: n.harakat,
    kartalar_soni: n.kartalar.length,
    namuna_kartalar: n.kartalar.slice(0, 4),
  })),
)

// 5. Tashvishlar (55), shu tashvish yozilgan kartalardagi mashgʻulot va metodlar bilan
// (yetti shoshilinch mavzu hech qaysi kartada yoʻq: ular hamma yoshga bir xil).
yoz(
  'muammolar.json',
  [...baza.muammolar.values()].map((p) => {
    const kartalar = baza.kartalar.filter((k) => k.muammolar.some((x) => x.id === p.id))
    // Faqat nom va maqsad: qadamlar mashgulotlar.json paketida bor.
    const aloqador = new Map()
    for (const k of kartalar) {
      for (const m of k.mashgulotlar) {
        if (!aloqador.has(m.id)) aloqador.set(m.id, `${m.id}: ${m.nomi} (${m.maqsad})`)
      }
    }
    return {
      manba_maydon: `kutubxona/muammolar.json: ${p.id}`,
      ...p,
      manba: p.manba.map(manbaNomi),
      yozilgan_kartalar: kartalar.map((k) => k.id),
      shu_kartalardagi_mashgulotlar: [...aloqador.values()],
    }
  }),
)

console.log(`Manba paketlari yozildi: ${chiqish}`)
