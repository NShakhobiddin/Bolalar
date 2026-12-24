"""Bosh ekran va polapon rasmlarini yasaydi: dizayn/rasmlar/*.svg.

    python3 -m skriptlar.bosh_rasm
"""
import re
from pathlib import Path

from .bagrida import bagrida
from .polapon import polapon, tik, tuxumda
from .quchoq import portret, quchoq
from .uyqu import chalqancha

PAPKA = Path(__file__).resolve().parents[2] / 'dizayn' / 'rasmlar'
PAPKA.mkdir(exist_ok=True)


def yoz(nom, eni, boyi, ich, x=0, y=0):
    ich = re.sub(r'(\d+\.\d{3,})', lambda m: f'{float(m[1]):.2f}'.rstrip('0').rstrip('.'), ich)
    (PAPKA / f'{nom}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {eni} {boyi}">{ich}</svg>\n', encoding='utf-8')


# Yelka va barglar chetigacha koʻrinadi: rasm tor joyda ham kesilmaydi.
yoz('quchoq', 480, 425, quchoq(), -20, 45)
yoz('bola', 172, 172, portret(), 65, 150)
yoz('bagrida', 300, 330, bagrida())
yoz('polapon', 220, 214, tik('t'))
yoz('polapon-tuxum', 220, 214, tuxumda('u'))
for holat in ('quchoq', 'burun', 'yurish'):
    yoz(f'polapon-{holat}', 220, 214, polapon(holat[0], holat))
(PAPKA / 'uyqu.svg').write_text(chalqancha(), encoding='utf-8')
print(f'{len(list(PAPKA.glob("*.svg")))} ta rasm: dizayn/rasmlar/')
