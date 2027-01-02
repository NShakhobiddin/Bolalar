"""Bosh ekran, «Bilib qoʻying», polapon va «Savol» yuzlari rasmlarini yasaydi: dizayn/rasmlar/*.svg, dizayn/yuzlar/*.svg.

    python3 -m skriptlar.bosh_rasm

Odamli rasmlarda (quchoq, bola, bagrida, uyqu, bilib-*, yuzlar) oʻyin rasmlaridagidek `/*k*/…/**/` koʻrinish boʻlagi bor:
ilova uni profilda tanlangan soch, koʻylak, bola jinsi va kiyimiga almashtiradi.
"""
import re
from pathlib import Path

from ..oyin_rasm.korinish import uslub
from .bagrida import bagrida
from .bilib import RASMLAR as BILIB, bilib_svg
from .bilib_katta import RASMLAR as BILIB_KATTA
from .polapon import polapon, tik, tuxumda
from .quchoq import portret, quchoq
from .savol_yuz import RASM as YUZLAR, yuz_svg
from .uyqu import chalqancha

PAPKA = Path(__file__).resolve().parents[2] / 'dizayn' / 'rasmlar'
YUZ_PAPKA = PAPKA.parent / 'yuzlar'
for papka in (PAPKA, YUZ_PAPKA):
    papka.mkdir(exist_ok=True)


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
BILIB.update(BILIB_KATTA)
for nom in BILIB:
    (PAPKA / f'bilib-{nom}.svg').write_text(bilib_svg(nom), encoding='utf-8')
for eski in YUZ_PAPKA.glob('*.svg'):
    eski.unlink()
for tashvish in YUZLAR:
    (YUZ_PAPKA / f'{tashvish}.svg').write_text(yuz_svg(tashvish), encoding='utf-8')
print(f'{len(list(PAPKA.glob("*.svg")))} ta rasm: dizayn/rasmlar/, {len(YUZLAR)} ta yuz: dizayn/yuzlar/')
