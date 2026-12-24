"""Oʻyin rasmlarini yasaydi: dizayn/oyinlar/<oʻyin>-<qadam>.svg va royxat.json.

    python3 -m skriptlar.oyin_rasm            hammasi
    python3 -m skriptlar.oyin_rasm j_kuku     faqat shu oʻyin(lar)
"""
import importlib
import json
import pkgutil
import sys

from . import oyinlar
from .asos import ILDIZ
from .royxat import QADAMLAR, SAHNALAR
from .uslub import yumshat

for m in pkgutil.iter_modules(oyinlar.__path__):
    importlib.import_module(f'{oyinlar.__name__}.{m.name}')

PAPKA = ILDIZ / 'dizayn' / 'oyinlar'
PAPKA.mkdir(exist_ok=True)
faqat = sys.argv[1:]
soni = 0
for nom, f in SAHNALAR.items():
    if faqat and nom.rsplit('-', 1)[0] not in faqat:
        continue
    (PAPKA / f'{nom}.svg').write_text(yumshat(f()), encoding='utf-8')
    soni += 1

if not faqat:
    kerak = {f'{nom}.svg' for nom in SAHNALAR}
    for fayl in PAPKA.glob('*.svg'):
        if fayl.name not in kerak:
            fayl.unlink()
            print('ortiqcha fayl oʻchirildi:', fayl.name)

royxat = {oyin: [q.get(i) for i in range(1, max(q) + 1)] for oyin, q in sorted(QADAMLAR.items())}
(PAPKA / 'royxat.json').write_text(json.dumps(royxat, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'{soni} ta rasm, {len(royxat)} ta oʻyin, {sum(len(v) for v in royxat.values())} qadam')
