"""Bosh ekran va polapon rasmlarini yasaydi: dizayn/rasmlar/*.svg.

    python3 -m skriptlar.bosh_rasm

Odamli rasmlarda (quchoq, bola, bagrida, uyqu) oʻyin rasmlaridagidek `/*k*/…/**/` koʻrinish boʻlagi bor:
ilova uni profilda tanlangan soch, koʻylak, bola jinsi va kiyimiga almashtiradi.
"""
import re
from pathlib import Path

from ..oyin_rasm.korinish import uslub
from .bagrida import bagrida
from .polapon import polapon, tik, tuxumda
from .quchoq import portret, quchoq
from .uyqu import chalqancha

PAPKA = Path(__file__).resolve().parents[2] / 'dizayn' / 'rasmlar'
PAPKA.mkdir(exist_ok=True)


def yoz(nom, eni, boyi, ich, x=0, y=0):
    if 'class="' in ich:
        ich = ''.join(uslub(ich)) + ich
    ich = re.sub(r'(\d+\.\d{3,})', lambda m: f'{float(m[1]):.2f}'.rstrip('0').rstrip('.'), ich)
    (PAPKA / f'{nom}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {eni} {boyi}">{ich}</svg>\n', encoding='utf-8')


# Yelka va barglar chetigacha koʻrinadi: rasm tor joyda ham kesilmaydi.
yoz('quchoq', 480, 448, quchoq(), -20, 22)
yoz('bola', 192, 192, portret(), 55, 144)
yoz('bagrida', 300, 330, bagrida())
yoz('polapon', 220, 214, tik('t'))
yoz('polapon-tuxum', 220, 214, tuxumda('u'))
for holat in ('quchoq', 'burun', 'yurish'):
    yoz(f'polapon-{holat}', 220, 214, polapon(holat[0], holat))
(PAPKA / 'uyqu.svg').write_text(chalqancha(), encoding='utf-8')
print(f'{len(list(PAPKA.glob("*.svg")))} ta rasm: dizayn/rasmlar/')
