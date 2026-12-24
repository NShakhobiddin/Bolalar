// «Savol» qidiruvi (TZ 5.4, S5): bola yoshiga mos karta birinchi. Ishga tushirish: npm run sinov:server

import { test } from 'node:test'
import assert from 'node:assert/strict'
import { qidir, yoshiOldin, yoshgaMos } from '../src/qidiruv.ts'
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
