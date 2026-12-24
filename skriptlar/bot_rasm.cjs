// Bot tavsifi rasmi (BotFather → Edit Description Picture): 640x360 PNG.
// Chapda tayyor logo (dizayn/logo/polaponim-logo-tik.svg), oʻngda quchoq rasmi
// (dizayn/rasmlar/quchoq.svg), nastarin osmon va ikki och doira ustida.
// Ranglar dizayn/tokens.css dan. Logo va rasm qayta chizilmaydi.
//
//     node skriptlar/bot_rasm.cjs
//
// Playwright va Chromium kerak (bulut sessiyasida oʻrnatilgan).
const { chromium } = require('playwright')
const fs = require('fs')
const path = require('path')

const ILDIZ = path.resolve(__dirname, '..')
const CHIQISH = path.join(ILDIZ, 'dizayn', 'bot', 'polaponim-tavsif.png')

const css = fs.readFileSync(path.join(ILDIZ, 'dizayn', 'tokens.css'), 'utf8')
const token = (nom) => css.match(new RegExp(`--${nom}:\\s*([^;]+);`))[1] // birinchisi kunduzgi
const oqi = (...yol) => fs.readFileSync(path.join(ILDIZ, 'dizayn', ...yol), 'utf8')
const logo = oqi('logo', 'polaponim-logo-tik.svg')
const quchoq = oqi('rasmlar', 'quchoq.svg')
const doira = (r) =>
  `<div style="position:absolute;left:${452 - r}px;top:${196 - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;background:${token('halqa')}"></div>`

const html = `<!DOCTYPE html><html><body style="margin:0">
<style>
  .logo svg { width: 236px; height: auto; display: block }
  .quchoq svg { width: 390px; height: auto; display: block }
</style>
<div style="width:640px;height:360px;background:linear-gradient(${token('osmon-tepa')}, ${token('osmon-past')});position:relative;overflow:hidden">
  ${doira(212)}${doira(152)}
  <div class="logo" style="position:absolute;left:30px;top:96px">${logo}</div>
  <div class="quchoq" style="position:absolute;left:257px;top:22px">${quchoq}</div>
</div></body></html>`

;(async () => {
  const brauzer = await chromium.launch()
  const sahifa = await brauzer.newPage({ viewport: { width: 640, height: 360 }, deviceScaleFactor: 1 })
  await sahifa.setContent(html)
  await sahifa.screenshot({ path: CHIQISH })
  await brauzer.close()
  console.log(path.relative(ILDIZ, CHIQISH))
})()
