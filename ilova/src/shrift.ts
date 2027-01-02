// Android telefon sozlamasidagi «Shrift oʻlchami» Mini App matnini ham kattalashtiradi, lekin px da
// berilgan qutilarni emas. Necha marta kattalashganini bir marta oʻlchab, CSS ga beramiz:
// --yirik (1 dan 2 gacha) va 1,15 dan boshlab «yirik» sinfi (uslub.css, «Katta shrift»).

const YIRIK_CHEGARASI = 1.14

export function shriftniOlcha(): void {
  const namuna = document.createElement('span')
  namuna.className = 'shrift-namuna'
  document.body.append(namuna)
  const marta = namuna.offsetHeight / 100
  namuna.remove()
  if (!(marta > 1)) return
  const ildiz = document.documentElement
  ildiz.style.setProperty('--yirik', String(Math.min(marta, 2)))
  ildiz.classList.toggle('yirik', marta >= YIRIK_CHEGARASI)
}
