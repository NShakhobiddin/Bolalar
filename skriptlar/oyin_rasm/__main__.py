"""Oʻyin rasmlarini yasaydi: dizayn/oyinlar/<oʻyin>-<qadam>.svg va royxat.json.

    python3 -m skriptlar.oyin_rasm            hammasi
    python3 -m skriptlar.oyin_rasm j_kuku     faqat shu oʻyin(lar)
"""
import importlib
import inspect
import json
import pkgutil
import re
import sys

from . import asos, oyinlar
from .asos import ILDIZ
from .korinish import ilova_uchun
from .royxat import QADAMLAR, SAHNALAR
from .uslub import yumshat

for m in pkgutil.iter_modules(oyinlar.__path__):
    importlib.import_module(f'{oyinlar.__name__}.{m.name}')

# Fonni kod oʻzi aniqlay olmaydigan sahnalar
FON = {
    'hovli': 'a_sayr-1 a_sayr-2 a_sayr-3 a_sakrab_sanash-1 a_sakrab_sanash-3 t_quvlash-3 t_velosiped-3 t_tirmashish-3 j_maktab_oyini-3 t_soya-1 t_soya-3',
    'tepa': 't_soya-2',
    # Kechki sahna yoki devorda soat, rasm, tokcha bor: quyoshli deraza ortiqcha
    'derazasiz': 'q_qahramon-1 q_qahramon-2 q_qahramon-3 q_qayta_hikoya-1 q_qayta_hikoya-2 q_qayta_hikoya-3 q_xato_dost-1 q_xato_dost-2 q_xato_dost-3 '
                 'a_sevimli-1 a_sevimli-2 a_sevimli-3 a_korqil-3 a_oilakitob-3 a_juftini_top-3 a_son_yoli-4 a_bogin-2 a_harf_tovush-2 a_tajriba-2 a_tajriba-3 '
                 'a_vaqt-1 j_oshxona-3 q_yuzcha-3 q_maxsus_vaqt-1 q_maxsus_vaqt-4 t_kokrak-3 t_qorin0-3 t_qorin2-2 t_chiz-1 t_chiz-2 t_chiz-3 t_bogbon-3',
}
FON = {nom: tur for tur, nomlar in FON.items() for nom in nomlar.split()}

# Sekin boshlanadigan sahnalar: birinchi kadr boʻsh qolmasin (siklning foizi)
BOSHI = {'t_quvlash-1': 5, 't_quvlash-2': 5, 't_velosiped-2': 5, 't_itar-3': 6, 'a_juftini_top-3': 14, 'j_oila_kengash-1': 62}


def fon_turi(nom, f):
    """Sahna qayerda: `tepa` — yaqindan, tepadan koʻrinish; `hovli`; `derazasiz` — sahnaning oʻz derazasi bor; `uy`."""
    if nom in FON:
        return FON[nom]
    kod = inspect.getsource(f)
    bor = lambda *x: any(v in kod for v in x)
    if bor('yaqin('):
        return 'tepa'
    if bor('deraza(', '_deraza'):
        return 'derazasiz'
    return 'hovli' if bor('_hovli', '_ot(', 'maysa', 'daraxt(', '_bogʻ', '_sv_maydon', '_kt_fon') else 'uy'


def qisqart(svg):
    """Ortiqcha nollar: 12.500 -> 12.5."""
    return re.sub(r'(\d)\.(\d*?)0+(?![\d])', lambda m: m[1] + ('.' + m[2] if m[2] else ''), svg)


assert set(FON) | set(BOSHI) <= set(SAHNALAR), 'FON yoki BOSHI da yoʻq sahna'
PAPKA = ILDIZ / 'dizayn' / 'oyinlar'
PAPKA.mkdir(exist_ok=True)
# Bosh ekrandagi yaqin koʻrinish: odamlar egallagan joy («x y eni boʻyi»), `node skriptlar/qirqim.mjs` oʻlchaydi
QIRQIM = PAPKA / 'qirqim.json'
QIRQIM = json.loads(QIRQIM.read_text(encoding='utf-8')) if QIRQIM.exists() else {}

# Qoʻl, daraxt yoki bino rasm chetidan chiqadi: «Oʻyin» ekrani ularni kartaning chetigacha chizadi (uslub.css, .ochiq)
OCHIQ = set('a_birinchi_tovush-2 j_maktab_oyini-3 t_agdar-1 t_chomil-1 t_chomil-2 t_ikki_tomon-1 t_ikki_tomon-2 t_ikki_tomon-3 '
            't_soya-1 t_soya-2 t_soya-3 t_tabiat-1 t_ushla-2'.split())
assert OCHIQ <= set(SAHNALAR), 'OCHIQ da yoʻq sahna'


def yaqin(nom, svg):
    ochiq = 'data-ochiq="1" preserveAspectRatio="xMidYMax meet" ' if nom in OCHIQ else ''
    joy = f'data-yaqin="{QIRQIM[nom]}" ' if nom in QIRQIM else ''
    return svg.replace('<svg ', f'<svg {joy}{ochiq}', 1)


faqat = sys.argv[1:]
soni = 0
for nom, f in SAHNALAR.items():
    if faqat and nom.rsplit('-', 1)[0] not in faqat:
        continue
    asos.FON_TURI, asos.BOSHI = fon_turi(nom, f), BOSHI.get(nom, 3)
    (PAPKA / f'{nom}.svg').write_text(yaqin(nom, qisqart(yumshat(f()))), encoding='utf-8')
    soni += 1

if not faqat:
    kerak = {f'{nom}.svg' for nom in SAHNALAR}
    for fayl in PAPKA.glob('*.svg'):
        if fayl.name not in kerak:
            fayl.unlink()
            print('ortiqcha fayl oʻchirildi:', fayl.name)

royxat = {oyin: [q.get(i) for i in range(1, max(q) + 1)] for oyin, q in sorted(QADAMLAR.items())}
(PAPKA / 'royxat.json').write_text(json.dumps(royxat, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
(PAPKA / 'korinish.json').write_text(json.dumps(ilova_uchun(), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'{soni} ta rasm, {len(royxat)} ta oʻyin, {sum(len(v) for v in royxat.values())} qadam')
