// Bot tavsifi rasmi (BotFather → Edit Description Picture): 640x360 PNG.
// Chapda tayyor logo (dizayn/logo/polaponim-logo-tik.svg), oʻngda pastel kartada
// oʻyin generatori chizgan sahna (dizayn/oyinlar/), harakatsiz kadri.
// Ranglar dizayn/tokens.css dan. Logo va sahna qayta chizilmaydi.
//
//     node skriptlar/bot_rasm.cjs
//
// Playwright va Chromium kerak (bulut sessiyasida oʻrnatilgan).
const { chromium } = require('playwright')
const fs = require('fs')
const path = require('path')

const ILDIZ = path.resolve(__dirname, '..')
const CHIQISH = path.join(ILDIZ, 'dizayn', 'bot', 'polaponim-tavsif.png')
const SAHNA = 'a_kitob2-1' // ona chaqaloqqa kitob oʻqiyapti
const FON = 'quyosh-och'
const K = 1.3 // sahna kattaligi (330x290 dan)
const YER = 300 // sahna yeri kartaning qayerida turadi

const css = fs.readFileSync(path.join(ILDIZ, 'dizayn', 'tokens.css'), 'utf8')
const token = (nom) => css.match(new RegExp(`--${nom}:\\s*([^;]+);`))[1] // birinchisi kunduzgi
const logo = fs.readFileSync(path.join(ILDIZ, 'dizayn', 'logo', 'polaponim-logo-tik.svg'), 'utf8')
const sahna = fs.readFileSync(path.join(ILDIZ, 'dizayn', 'oyinlar', `${SAHNA}.svg`), 'utf8')

const html = `<!DOCTYPE html><html><body style="margin:0">
<style>
  * { animation: none !important }
  .logo svg { width: 272px; height: auto; display: block }
  .sahna svg { width: ${330 * K}px; height: auto; display: block }
</style>
<div style="width:640px;height:360px;background:${token('sut')};position:relative;overflow:hidden">
  <div class="logo" style="position:absolute;left:22px;top:106px">${logo}</div>
  <div style="position:absolute;left:316px;top:20px;width:300px;height:316px;border:2px solid ${token('tun')};border-radius:28px;background:${token(FON)};overflow:hidden">
    <div class="sahna" style="position:absolute;left:${150 - 165 * K}px;top:${YER - 262 * K}px">${sahna}</div>
  </div>
</div></body></html>`

;(async () => {
  const brauzer = await chromium.launch()
  const sahifa = await brauzer.newPage({ viewport: { width: 640, height: 360 }, deviceScaleFactor: 1 })
  await sahifa.setContent(html)
  await sahifa.screenshot({ path: CHIQISH })
  await brauzer.close()
  console.log(path.relative(ILDIZ, CHIQISH))
})()
