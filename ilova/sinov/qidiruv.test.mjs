// «Savol» qidiruvi (TZ 5.4, S5): bola yoshiga mos karta birinchi. Ishga tushirish: npm run sinov:server

import { test } from 'node:test'
import assert from 'node:assert/strict'
import { boshqaYosh, qidir, satrlar, yoshdaKorinishi, yoshiOldin, yoshgaMos } from '../src/qidiruv.ts'
import { savollarPaketi } from '../../skriptlar/yigish.mjs'

const paket = { uz: savollarPaketi('uz').yozuvlar, ru: savollarPaketi('ru').yozuvlar }
const birinchi = (til, sorov, oy) => yoshiOldin(qidir(paket[til], sorov), oy)[0]?.id

test('chaqaloqda isitma soʻrovi avval qizil kartani beradi, 4 oydan keyin umumiy kartani', () => {
  for (const [til, soz] of [['uz', 'isitma'], ['uz', 'harorat'], ['uz', 'issigʻi chiqdi'], ['ru', 'температура'], ['ru', 'жар']]) {
    assert.equal(birinchi(til, soz, 0), 'p_isitma3', `${soz}, 0 oy`)
    assert.equal(birinchi(til, soz, 2), 'p_isitma3', `${soz}, 2 oy`)
    assert.equal(birinchi(til, soz, 4), 'p_isitma', `${soz}, 4 oy`)
  }
})

test('«gapirmaydi» yolgʻon haqidagi kartaga olib bormaydi', () => {
  for (const [til, soz] of [['uz', 'gapirmaydi'], ['ru', 'не говорит']]) {
    assert.ok(!qidir(paket[til], soz).some((x) => x.id === 'p_yolgon'), soz)
    assert.equal(birinchi(til, soz, 12), 'p_soz12')
    assert.equal(birinchi(til, soz, 24), 'p_nutq')
  }
  assert.equal(birinchi('ru', 'говорит неправду', 48), 'p_yolgon')
})

test('har sinonim va yosh: natija yoʻqolmaydi, mos karta bor boʻlsa birinchi turadi', () => {
  for (const yozuvlar of Object.values(paket)) {
    for (const soz of new Set(yozuvlar.flatMap((x) => [x.yorliq, ...x.sinonimlar]))) {
      const topilgan = qidir(yozuvlar, soz)
      assert.ok(topilgan.length > 0, `«${soz}» topilmadi`)
      for (const oy of [0, 2, 4, 6, 9, 12, 15, 18, 24, 30, 36, 48, 60]) {
        const tartib = yoshiOldin(topilgan, oy)
        assert.equal(new Set(tartib).size, topilgan.length)
        const mos = yoshgaMos(topilgan, oy)
        assert.deepEqual(tartib.slice(0, mos.length), mos, `«${soz}», ${oy} oy`)
      }
    }
  }
})

const karta = (til, id) => paket[til].find((x) => x.id === id)

test('vazn: 3 haftagacha odatiy, 21-kundan shifokorga', () => {
  for (const til of ['uz', 'ru']) {
    assert.equal(yoshdaKorinishi(karta(til, 'p_vazn'), 0, 20).rang, 'yashil')
    assert.equal(yoshdaKorinishi(karta(til, 'p_vazn'), 0, 21).rang, 'sariq')
  }
})

test('yosh boʻyicha rang bazadagi chegaraga mos: koʻz 2 oy, yurish 15 oy, tuvak 4 yosh, enurez 7 yosh', () => {
  for (const [id, oy] of [['p_kozqiy', 2], ['p_yurish', 15], ['p_soz12', 15], ['p_hojat', 48], ['p_enurez', 84]]) {
    assert.equal(yoshdaKorinishi(karta('uz', id), oy - 1).rang, 'yashil', `${id}, ${oy} oydan oldin`)
    assert.equal(yoshdaKorinishi(karta('uz', id), oy).rang, 'sariq', `${id}, ${oy} oyda`)
  }
})

test('shoshilinch mavzular: rang yosh chegarasida almashadi, qidiruvda birinchi chiqadi', () => {
  for (const [id, oy] of [['p_yiqilish', 12], ['p_yotal', 4]]) {
    assert.equal(yoshdaKorinishi(karta('uz', id), oy - 1).rang, 'qizil', `${id}, ${oy} oydan oldin`)
    assert.equal(yoshdaKorinishi(karta('uz', id), oy).rang, 'sariq', `${id}, ${oy} oyda`)
  }
  for (const [soz, id] of [['yiqildi', 'p_yiqilish'], ['kuydi', 'p_kuyish'], ['zaharlandi', 'p_zahar'], ['tutqanoq', 'p_tutqanoq'], ['ich ketish', 'p_ich_ketish'], ['toshma', 'p_toshma'], ['yoʻtal', 'p_yotal']]) {
    for (const oy of [0, 9, 24, 60]) assert.equal(birinchi('uz', soz, oy), id, `«${soz}», ${oy} oy`)
  }
  for (const [soz, id] of [['упал', 'p_yiqilish'], ['ожог', 'p_kuyish'], ['отравился', 'p_zahar'], ['судороги', 'p_tutqanoq'], ['понос', 'p_ich_ketish'], ['сыпь', 'p_toshma'], ['кашель', 'p_yotal']]) {
    for (const oy of [0, 9, 24, 60]) assert.equal(birinchi('ru', soz, oy), id, `«${soz}», ${oy} oy`)
  }
})

test('yashil javob faqat oʻz yoshida yashil, sariq va qizil har yoshda koʻrinadi', () => {
  const vazn = karta('uz', 'p_vazn')
  assert.equal(boshqaYosh(vazn, 0), false)
  assert.equal(boshqaYosh(vazn, 24), true)
  assert.equal(boshqaYosh(karta('uz', 'p_isitma3'), 24), false)
})

test('xavfli belgilar alohida va ikki tilda bir xil sonda', () => {
  for (const x of paket.uz) {
    const ru = karta('ru', x.id)
    for (const maydon of ['tez_yordam', 'darhol']) {
      assert.equal(Boolean(x[maydon]), Boolean(ru[maydon]), `${x.id}.${maydon}`)
      if (x[maydon]) assert.equal(satrlar(x[maydon]).length, satrlar(ru[maydon]).length, `${x.id}.${maydon}`)
    }
    assert.equal(satrlar(x.qachon_shifokorga).length, satrlar(ru.qachon_shifokorga).length, `${x.id}: «Shifokorga qachon?»`)
    assert.ok(satrlar(x.qachon_shifokorga).every((s) => s.trim().length > 3), x.id)
  }
})
