"""12-guruh: tadqiqotdan qoʻshilgan 9–12 oylik oʻyinlar: t_divan, t_tunnel, a_korqil, a_burun.
Bu yoshda bola mebelni ushlab turadi va yonlab yuradi, emaklaydi, koʻrganini takrorlaydi."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y24_36 import _quyosh


# ---------------- t_divan: Divan boʻylab ----------------
# Past divan oʻrtada turibdi: ona uning ortida tizzalab oʻtirgan (yuzi bizga), bola old tomonda
# divanni ushlab turibdi (orqasi bizga). Ona suyanchiq ustidan qoʻl choʻzib, oʻyinchoqni oʻrindiqqa qoʻyadi.

DV_X0, DV_X1 = 14, 316          # divan chetlari
DV_ORIN = YER - 56              # oʻrindiq yostigʻining usti
DV_SUY = YER - 78               # suyanchiq usti
DV_ONA_K, DV_ONA_DY = 0.92, -16  # ona tizzada, beli rostlangan (yuqori tana koʻtarilgan)
DV_BOLA_K = 1.0
DV_TOP_R = 12
DV_TOP_Y = DV_ORIN - DV_TOP_R + 1
DV_TOP1 = (172, DV_TOP_Y)        # 1-qadamda toʻp shu yerga qoʻyiladi
DV_B0, DV_B1 = 100, 140           # bola: boshida va yonlab yurgandan keyin
DV_ONA = 238                     # ona divan ortida


def _divan_orqa():
    """Suyanchiq va suyanchiq yostiqlari (ona shu ortida)."""
    a, b = DV_X0 + 22, DV_X1 - 22
    yost = ''.join(f'<path d="M{x:.1f} {DV_SUY + 7} V{DV_ORIN - 4}" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" opacity="0.35"/>'
                   for x in (a + (b - a) / 3, a + 2 * (b - a) / 3))
    return (f'<rect x="{a}" y="{DV_SUY}" width="{b - a}" height="{DV_ORIN - DV_SUY + 6}" rx="11" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            + yost)


def _divan_old():
    """Oʻrindiq, old tomoni, yon tayanchlar va oyoqchalar."""
    a, b = DV_X0 + 18, DV_X1 - 18
    oyoq = ''.join(f'<rect x="{x}" y="{YER - 13}" width="9" height="13" rx="2.5" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
                   for x in (DV_X0 + 12, DV_X1 - 21))
    old = f'<rect x="{a}" y="{DV_ORIN + 4}" width="{b - a}" height="{YER - 12 - DV_ORIN - 4}" rx="7" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
    yostiq = ''.join(f'<rect x="{x0:.1f}" y="{DV_ORIN}" width="{x1 - x0:.1f}" height="13" rx="6.5" fill="{JAMIYAT_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
                     for x0, x1 in ((a + 2, (a + b) / 2 - 1), ((a + b) / 2 + 1, b - 2)))
    tayanch = ''.join(f'<rect x="{x}" y="{YER - 82}" width="26" height="{82 - 10}" rx="11" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
                      for x in (DV_X0, DV_X1 - 26))
    return oyoq + old + yostiq + tayanch


def _dv_ona(s, x):
    ona = Ona(s, x, k=DV_ONA_K)
    ona.dy = DV_ONA_DY
    return ona


def _dv_suyanch(ona, yon):
    """Ona kafti suyanchiq ustida (qoʻl koordinatasida)."""
    z = -1 if yon == 'ch' else 1
    return ona.mahalliy(ona.x + z * 34 * ona.k, DV_SUY - 2)


def _ensa(bola):
    """Orqadan koʻringan boshga toʻliqroq soch: ensagacha tushadi, quloqlar ochiq qoladi."""
    cx, cy, rx, ry = bola.BOSH
    y = cy + 10
    x = rx * math.sqrt(1 - (10 / ry) ** 2)
    return bola.bosh_ust(
        f'<path d="M{cx - x:.1f} {y} A{rx} {ry} 0 1 1 {cx + x:.1f} {y} Q{cx + 12} {cy + 18} {cx} {cy + 16} Q{cx - 12} {cy + 18} {cx - x:.1f} {y} Z" class="bs"/>'
        f'<path d="M{cx + 3} {cy - 13} Q{cx - 3} {cy - 13} {cx - 2} {cy - 18} Q{cx} {cy - 22} {cx + 6} {cy - 19}" class="bsc" stroke-width="1.8"/><g transform="translate({cx} 0)">{bant(cy, ry)}</g>')


def _dv_bola(s, x):
    """Divanni ushlab turgan bola (orqasi bizga): ikki kafti oʻrindiq yostigʻi ustida."""
    return _ensa(Chaqaloq(s, x, k=DV_BOLA_K, holat='tik', orqadan=True, orqa_tana=True))


def _dv_ona_chiz(s, ona):
    """Ona divan ortida: etagi divan ostidan koʻrinmasin (oʻrindiq chizigʻidan pastini qirqamiz)."""
    kid = s.yangi_id('dv')
    return (f'<clipPath id="{kid}"><rect x="0" y="0" width="{ENI}" height="{DV_ORIN}"/></clipPath>'
            f'<g clip-path="url(#{kid})">{ona.chiz(qolsiz=("ch", "ong"))}</g>')


def _dv_kaft(bola, yon, dx=0, dy=0):
    z = -1 if yon == 'ch' else 1
    return bola.mahalliy(bola.x + (z * 24 + dx) * bola.k, DV_ORIN + 3 + dy)


def _yonlab(s, bola, a, b, dx, qadam=2, qollar=None, kalit_qol=None, kalit=0.0):
    """Bola divanni ushlab, a..b oraligʻida dx ga yonlab yuradi (sahnada). Har qadamda: yetakchi oyoq
    koʻtarilib yon tomonga qoʻyiladi, tana siljiydi, ikkinchi oyoq ergashadi. Qoʻllar ham navbat bilan
    yostiq ustida suriladi. Tashqi guruh uchun siljish uslubini qaytaradi.
    qollar: {yon: {foiz: nuqta}} — yoʻldan tashqari qoʻl kadrlari (masalan, oʻyinchoqni olish).
    kalit_qol: {yon: nuqta} — harakatsiz rasmdagi kaft; kalit: harakatsiz rasmda yoʻlning qaysi ulushida."""
    CHO = 3
    d = (b - a) / qadam
    L = dx / qadam / bola.k                 # bir qadam (bola koordinatasida)
    old, orqa = ('ong', 'ch') if dx > 0 else ('ch', 'ong')
    oyoq = {y: {0: 'dam', a: 'dam'} for y in ('ch', 'ong')}
    qol = {y: {0: _dv_kaft(bola, y), a: _dv_kaft(bola, y)} for y in ('ch', 'ong')}
    yol = {0: (0, 0), a: (0, 0)}
    chay = {0: 0, a: 0}
    for i in range(qadam):
        t = a + d * i
        dam_o, dam_a = bola.tovon_dam(old), bola.tovon_dam(orqa)
        # yetakchi oyoq: koʻtarilib yarim qadam oldinga (tana ham yarim qadam siljiydi)
        # oʻrtada tizzalar bukiladi (tana CHO px pastga): oyoqlar yon tomonga yeta oladi
        c = CHO / bola.k
        oyoq[old][t + d * 0.25] = (dam_o[0] + L * 0.25, dam_o[1] - 4 - c / 2)
        oyoq[old][t + d * 0.5] = (dam_o[0] + L * 0.5, dam_o[1] - c)
        oyoq[old][t + d] = dam_o
        oyoq[orqa][t + d * 0.5] = (dam_a[0] - L * 0.5, dam_a[1] - c)
        oyoq[orqa][t + d * 0.75] = (dam_a[0] - L * 0.25, dam_a[1] - 4 - c / 2)
        oyoq[orqa][t + d] = dam_a
        # qoʻllar: yetakchisi oldin, ikkinchisi keyin suriladi
        qol[old][t + d * 0.3] = _dv_kaft(bola, old, L * 0.5 * bola.k, -3)
        qol[old][t + d * 0.5] = _dv_kaft(bola, old, L * 0.5 * bola.k)
        qol[old][t + d] = _dv_kaft(bola, old)
        qol[orqa][t + d * 0.5] = _dv_kaft(bola, orqa, -L * 0.5 * bola.k)
        qol[orqa][t + d * 0.8] = _dv_kaft(bola, orqa, -L * 0.2 * bola.k, -3)
        qol[orqa][t + d] = _dv_kaft(bola, orqa)
        yol[t + d * 0.5] = (dx * (i + 0.5) / qadam, CHO)
        yol[t + d] = (dx * (i + 1) / qadam, 0)
        chay[t + d * 0.5] = 3 if dx > 0 else -3
        chay[t + d] = 0
    for y in ('ch', 'ong'):
        oyoq[y][100] = 'dam'
        qol[y].update((qollar or {}).get(y, {}))
        qol[y].setdefault(100, qol[y][max(qol[y])])
        bola.oyoq(y, 'dam', dict(sorted(oyoq[y].items())), tomon='tashqi')
        bola.qol(y, (kalit_qol or {}).get(y, _dv_kaft(bola, y)), dict(sorted(qol[y].items())))
    yol[100], chay[100] = (dx, 0), 0
    bola.qism('tana', s.bur(0, chay, nuqta=(0, -30)))
    return s.sur((dx * kalit, 0), yol, ease='linear')


@sahna('t_divan', 1)
def t_divan_1():
    """Bola divanni ushlab turibdi. Ona toʻpni koʻrsatadi va bola yonidan sal nariroqqa,
    oʻrindiqqa qoʻyadi; bola boshini oʻsha tomonga buradi."""
    s = Sahna(8)
    ona = _dv_ona(s, DV_ONA).qara(-4, 3, {0: (-3, 1), 20: (-3, 1), 30: (-4, 4), 100: (-4, 4)}).gapir(8, 22, qadam=7).kul(48, 99)
    TOP = DV_TOP1
    ushla = ona.mahalliy(TOP[0] + 3, TOP[1] - DV_TOP_R - 2)
    korsat = (-42, -94)
    ona.qol('ch', ushla, {0: korsat, 8: (-46, -102), 16: korsat, 24: korsat, 36: ushla, 42: ushla,
                          50: _dv_suyanch(ona, 'ch'), 100: _dv_suyanch(ona, 'ch')})
    ona.qol('ong', _dv_suyanch(ona, 'ong'))
    top_qolda = f'<g {s.korin((0, 40), kalit=False)}>{ona.kaftda("ch", top(0, 0, DV_TOP_R), siljish=(0, -DV_TOP_R + 2))}</g>'
    top_divanda = top(*TOP, DV_TOP_R, s.korin((40, 100)))
    bola = _dv_bola(s, DV_B0)
    for y in ('ch', 'ong'):
        bola.qol(y, _dv_kaft(bola, y))
    bola.bosh(7, {0: -4, 22: -4, 34: 7, 100: 7})
    tebran = s.sakra(56, 74, dy=-3)
    return s.svg(_dv_ona_chiz(s, ona) + _divan_orqa() + _divan_old()
                 + ona.qol_svg('ch') + ona.qol_svg('ong') + top_divanda + top_qolda
                 + f'<g {tebran}>{soya(DV_B0, 26)}{bola.chiz()}</g>'
                 + chaqna(s, [(TOP[0] + 16, TOP[1] - 24, 0.7)], 42, 62))


@sahna('t_divan', 2)
def t_divan_2():
    """Bola divanni ushlagan holda ikki marta yonlab qadam tashlaydi, toʻpga yetib, uni oladi.
    Ona suyanchiq ortidan quvontiradi."""
    s = Sahna(8)
    ona = _dv_ona(s, DV_ONA).qara(-4, 3, {0: (-5, 4), 40: (-3, 4), 60: (-2, 4), 100: (-2, 4)}).gapir(10, 44, qadam=9).kul(64, 99)
    ona.qol('ch', _dv_suyanch(ona, 'ch'))
    ona.qol('ong', _dv_suyanch(ona, 'ong'))
    bola = _dv_bola(s, DV_B0)
    dx = DV_B1 - DV_B0
    # yurgandan keyin: oʻng qoʻl toʻpga choʻziladi, uni olib ozgina koʻtaradi
    olish = bola.mahalliy(DV_TOP1[0] - dx - 2, DV_TOP1[1] - 4)
    kotar = bola.mahalliy(DV_TOP1[0] - dx - 12, DV_TOP1[1] - 22)
    yur = _yonlab(s, bola, 6, 56, dx, qadam=3, kalit=1,
                  qollar={'ong': {60: (olish[0] - 2, olish[1] - 6), 68: olish, 72: olish, 82: kotar, 100: kotar}},
                  kalit_qol={'ong': olish})
    bola.bosh(6, {0: 6, 54: 6, 64: 10, 80: 0, 100: 0})
    top_divanda = top(*DV_TOP1, DV_TOP_R, s.korin((0, 72)))
    top_qolda = f'<g {s.korin((72, 100), kalit=False)}>{bola.kaftda("ong", top(0, 0, DV_TOP_R), siljish=(2, -6))}</g>'
    yol = nuqtali(DV_B0 + 26, DV_ORIN - 74, DV_B1 + 22, DV_ORIN - 74, strelka='bir', style=s.mayin((6, 56), kalit=False))
    return s.svg(_dv_ona_chiz(s, ona) + _divan_orqa() + _divan_old()
                 + ona.qol_svg('ch') + ona.qol_svg('ong') + top_divanda
                 + f'<g {yur}>{soya(DV_B0, 26)}{bola.chiz()}{top_qolda}</g>' + yol
                 + chaqna(s, [(DV_B1 + 28, DV_ORIN - 58, 0.8), (DV_B1 + 46, DV_ORIN - 38, 0.6)], 80, 98))


@sahna('t_divan', 3)
def t_divan_3():
    """Bola toʻpni koʻtarib turibdi: ona qarsak chalib maqtaydi. Keyin toʻpni oladi, divan ortidan
    tizzalab boshqa tomonga oʻtadi va toʻpni bolaning narigi yoniga qoʻyadi; bola oʻsha tomonga buriladi."""
    s = Sahna(9)
    ONA0, ONA1 = DV_ONA, 72
    ona = _dv_ona(s, ONA0).qara(-4, 3, {0: (-4, 2), 40: (-4, 2), 46: (-2, -1), 62: (-2, -1), 68: (4, 4), 100: (4, 4)})
    ona.kul(0, 30).gapir(4, 26, qadam=7).kul(74, 99, kalit=False).gapir(76, 92, qadam=8, kalit=False)
    chapak(ona, 4, 26, marta=3, y=-74)
    # qarsakdan keyin: chap kaft bolaning qoʻlidagi toʻpni oladi, boshdan baland koʻtarib oʻtadi, qoʻyadi
    bola = _dv_bola(s, DV_B1)
    kotar = bola.mahalliy(DV_TOP1[0] - 12, DV_TOP1[1] - 22)
    TOP_B = (bola.sahnaga(*kotar)[0] - 2, bola.sahnaga(*kotar)[1] - 6)       # toʻp bola qoʻlida (sahnada)
    TOP2 = (70, DV_TOP_Y)                                                      # yangi joy: bolaning chap tomonida
    dxo = ONA1 - ONA0
    ol = ona.mahalliy(TOP_B[0] + 2, TOP_B[1] - DV_TOP_R)
    baland = (-50, -146)
    qoy = ona.mahalliy(TOP2[0] - dxo + 2, TOP2[1] - DV_TOP_R - 2)
    chap = ona._kaft.get('ch')[1]
    yol = {p: v for p, v in chap.items() if p <= 30}
    yol.update({0: _dv_suyanch(ona, 'ch'), 30: _dv_suyanch(ona, 'ch'), 36: ol, 40: ol, 46: baland, 62: baland, 70: qoy, 74: qoy,
                82: _dv_suyanch(ona, 'ch'), 100: _dv_suyanch(ona, 'ch')})
    ona.qol('ch', qoy, yol)
    ong = ona._kaft.get('ong')[1]
    ong = {p: v for p, v in ong.items() if p <= 30}
    ong.update({0: _dv_suyanch(ona, 'ong'), 32: _dv_suyanch(ona, 'ong'), 100: _dv_suyanch(ona, 'ong')})
    ona.qol('ong', _dv_suyanch(ona, 'ong'), ong)
    # ona divan ortida chapga siljiydi (tizzalab): yengil tebranib
    siljish = {0: (0, 0), 46: (0, 0), 50: (dxo * 0.25, -4), 54: (dxo * 0.5, 0), 58: (dxo * 0.75, -4), 62: (dxo, 0), 100: (dxo, 0)}
    ona_sur = s.sur((dxo, 0), siljish, ease='linear')
    # bola: avval toʻpni koʻtarib turadi, berib yuboradi, qoʻli yostiqqa qaytadi; keyin chapga buriladi
    yur = _yonlab(s, bola, 80, 98, -8, qadam=1,
                  qollar={'ong': {0: kotar, 36: kotar, 40: kotar, 46: _dv_kaft(bola, 'ong'), 80: _dv_kaft(bola, 'ong')}})
    bola.bosh(-6, {0: 2, 64: 2, 72: -8, 100: -8})
    sakra = s.sakra(6, 18, dy=-4)
    top_bolada = f'<g {s.korin((0, 40), kalit=False)}>{bola.kaftda("ong", top(0, 0, DV_TOP_R), siljish=(2, -6))}</g>'
    top_onada = f'<g {s.korin((40, 74), kalit=False)}>{ona.kaftda("ch", top(0, 0, DV_TOP_R), siljish=(0, -DV_TOP_R + 2))}</g>'
    top_divanda = top(*TOP2, DV_TOP_R, s.korin((74, 100)))
    return s.svg(f'<g {ona_sur}>{_dv_ona_chiz(s, ona)}</g>' + _divan_orqa() + _divan_old()
                 + f'<g {ona_sur}>{ona.qol_svg("ch")}{ona.qol_svg("ong")}</g>' + top_divanda
                 + f'<g {sakra}><g {yur}>{soya(DV_B1, 26)}{bola.chiz()}{top_bolada}</g></g>'
                 + f'<g {ona_sur}>{top_onada}</g>'
                 + yurak(ONA0 + 34, 92, 1.1, s.suz(10, 34, dy=-16, kalit=False))
                 + chaqna(s, [(TOP2[0] - 18, TOP2[1] - 20, 0.7)], 74, 92))


# ---------------- t_tunnel: Quti tunnel ----------------
# Katta karton quti yoni bilan yotibdi (qiya koʻrinish: chuqurlik chap-yuqoriga). Chap uchi bizga
# koʻrinadi: ochilganda ichi qorongʻi. Bola oʻng uchidan kirib, front devor ortidan oʻtib, chap uchidan chiqadi.

QT_A, QT_B, QT_H = 150, 264, 70      # old devor: chap va oʻng cheti, balandligi
QT_OX, QT_OY = -26, -18              # chuqurlik
QT_TOP = YER - QT_H
QT_QOPQ = 22                         # ochilgan qopqoq uzunligi
KARTON, KARTON_OCH, KARTON_TOQ = TANA, TANA_FON, TOPCHA


def _qt_old():
    """Qutining old devori va usti (bola ichida boʻlsa, shular uni yopadi)."""
    a, b, t = QT_A, QT_B, QT_TOP
    ust = f'M{a} {t} L{b} {t} L{b + QT_OX} {t + QT_OY} L{a + QT_OX} {t + QT_OY} Z'
    return (f'<path d="{ust}" fill="{KARTON_OCH}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<rect x="{a}" y="{t}" width="{b - a}" height="{QT_H}" fill="{KARTON}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="M{a + 14} {t + 12} H{b - 14}" stroke="{KARTON_TOQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.55"/>'
            f'<path d="M{a + 22} {t + 20} H{a + 52}" stroke="{KARTON_TOQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.55"/>')


def _qt_ich():
    """Chap uchining ichi (ochiq): qorongʻi."""
    a, t = QT_A, QT_TOP
    return (f'<path d="M{a} {YER} L{a} {t} L{a + QT_OX} {t + QT_OY} L{a + QT_OX} {YER + QT_OY} Z" fill="{KULRANG}" '
            f'stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>')


def _skew(x, y, ich, ichki=''):
    """Uch tekisligidagi chizma: (0, 0) — uchning yuqori-old burchagi, x oʻqi chuqurlik boʻylab
    (chapga −20 da orqa qirra), y pastga. ichki: harakat uslubi."""
    return (f'<g transform="translate({x} {y}) skewY({math.degrees(math.atan2(-QT_OY, -QT_OX)):.2f})"><g {ichki}>{ich}</g></g>')


def _qopqoq_ust(x, style=''):
    """Uchning yuqori qopqogʻi: yopiq holatda uchning yuqori yarmi, ochilganda tepaga qayrilgan."""
    w = -QT_OX
    ich = (f'<rect x="{-w}" y="0" width="{w}" height="{QT_H / 2}" fill="{KARTON}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>')
    return _skew(x, QT_TOP, ich, style)


def _qopqoq_ost(x, style=''):
    """Uchning pastki qopqogʻi (yopiq holatda): pastki yarmi."""
    w = -QT_OX
    ich = (f'<rect x="{-w}" y="{QT_H / 2}" width="{w}" height="{QT_H / 2}" fill="{KARTON}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>')
    return _skew(x, QT_TOP, ich, style)


def _qopqoq_yer(x, yon, style=''):
    """Ochilgan pastki qopqoq: yerda yotadi, uchdan tashqariga (yon: −1 chapga, +1 oʻngga)."""
    return (f'<g transform="matrix({yon * QT_QOPQ} 0 {QT_OX} {QT_OY} {x} {YER})"><g {style}>'
            f'<path d="M0 0 H1 V1 H0 Z" fill="{KARTON_OCH}" stroke="{SIYOH}" stroke-width="{KONTUR}" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></g></g>')


def _qt_ochiq(s=None):
    """Ochiq quti: chap uchi ichi, ikkala uchda yerda yotgan va tepaga qayrilgan qopqoqlar."""
    ust = lambda x: _skew(x, QT_TOP, f'<rect x="{QT_OX}" y="{-QT_QOPQ}" width="{-QT_OX}" height="{QT_QOPQ}" fill="{KARTON_OCH}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round" transform="rotate(-8 0 0)"/>')
    return ust(QT_A) + ust(QT_B)


def _qt_sahna_ost():
    """Ochiq qutining bola ortidagi qismlari: chap uchi ichi va yerdagi qopqoqlar."""
    return soya((QT_A + QT_B) / 2 + QT_OX / 2, 74, 8) + _qt_ich() + _qopqoq_yer(QT_A, -1) + _qopqoq_yer(QT_B, 1)


def _qt_sahna_ust():
    return _qt_old() + _qt_ochiq()


@sahna('t_tunnel', 1)
def t_tunnel_1():
    """Ona yotqizilgan qutining ortida: ikki qoʻli bilan ikki uchining qopqogʻini ochadi. Ichi
    qorongʻi koʻrinadi; bola yonda oʻtirib kuzatadi."""
    s = Sahna(8)
    ona = Ona(s, (QT_A + QT_B) / 2, k=0.9).qara(0, 3, {0: (-3, 3), 30: (-3, 3), 36: (3, 3), 56: (3, 3), 64: (0, 4), 100: (0, 4)}).kul(66, 99)
    ona.dy = -16
    ust_ch = ona.mahalliy(QT_A - 8, QT_TOP - 6)
    tep_ch = ona.mahalliy(QT_A - 14, QT_TOP - 26)
    ust_ong = ona.mahalliy(QT_B - 8, QT_TOP - 6)
    tep_ong = ona.mahalliy(QT_B - 12, QT_TOP - 26)
    dam_ch, dam_ong = ona.mahalliy(ona.x - 30, QT_TOP - 16), ona.mahalliy(ona.x + 30, QT_TOP - 16)
    ona.qol('ch', dam_ch, {0: dam_ch, 10: dam_ch, 18: ust_ch, 22: ust_ch, 30: tep_ch, 36: tep_ch, 44: dam_ch, 100: dam_ch})
    ona.qol('ong', dam_ong, {0: dam_ong, 34: dam_ong, 42: ust_ong, 46: ust_ong, 54: tep_ong, 60: tep_ong, 68: dam_ong, 100: dam_ong})
    yopiq = lambda a, b: s.harakat(T('none'), {0: T('none'), a: T('none'), b: T('scaleY(0)'), 100: T('scaleY(0)')}, nuqta=(0, 0))
    yopiq_ost = lambda a, b: s.harakat(T('scaleY(0)'), {0: T('none'), a: T('none'), b: T('scaleY(0)'), 100: T('scaleY(0)')}, nuqta=(0, QT_H))
    ochil = lambda a, b: s.harakat(T('none'), {0: T('scaleX(0)'), a: T('scaleX(0)'), b: T('none'), 100: T('none')}, nuqta=(0, 0))
    ochil_ust = lambda a, b: s.harakat(T('none'), {0: T('scaleY(0)'), a: T('scaleY(0)'), b: T('none'), 100: T('none')}, nuqta=(0, 0))
    ust = lambda x, a, b: _skew(x, QT_TOP, f'<rect x="{QT_OX}" y="{-QT_QOPQ}" width="{-QT_OX}" height="{QT_QOPQ}" fill="{KARTON_OCH}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>', ochil_ust(a, b))
    yopiq_ust = lambda x, a, b: _qopqoq_ust(x, s.harakat(T('scaleY(0)'), {0: T('none'), a: T('none'), b: T('scaleY(0)'), 100: T('scaleY(0)')}, nuqta=(0, 0)))
    bola = Chaqaloq(s, 298, k=0.72).qara(-4, 0, {0: (-4, 0), 56: (-4, 0), 64: (-3, 2), 100: (-3, 2)}).kul(70, 99)
    yol = nuqtali(QT_B + 12, YER - 30, QT_A - 22, YER - 30, strelka='bir', style=s.mayin((68, 98), kalit=True))
    return s.svg(ona.chiz(qolsiz=('ch', 'ong'))
                 + soya((QT_A + QT_B) / 2 + QT_OX / 2, 74, 8) + _qt_ich()
                 + _qopqoq_yer(QT_A, -1, ochil(18, 30)) + _qopqoq_yer(QT_B, 1, ochil(42, 54))
                 + _qopqoq_ost(QT_A, yopiq_ost(18, 30))
                 + _qt_old() + yopiq_ust(QT_A, 18, 26) + ust(QT_A, 24, 32) + ust(QT_B, 46, 56)
                 + ona.qol_svg('ch') + ona.qol_svg('ong')
                 + soya(298, 30) + bola.chiz() + yol
                 + chaqna(s, [(QT_A - 34, QT_TOP - 2, 0.8), (QT_B + 26, QT_TOP - 8, 0.7)], 64, 90))


QT_BK = 0.62                          # emaklayotgan bola


def _bola_yuzcha(r=14):
    """Gap pufagi ichidagi chaqaloq yuzchasi (ismini aytib chaqirish belgisi)."""
    return (f'<circle r="{r}" fill="{TERI}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M-2 {-r + 1} Q-4 {-r - 6} 2 {-r - 6} Q6 {-r - 5} 4 {-r - 1}" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<circle cx="{-r * 0.38:.1f}" cy="-1.5" r="1.9" fill="{SIYOH}"/><circle cx="{r * 0.38:.1f}" cy="-1.5" r="1.9" fill="{SIYOH}"/>'
            f'<path d="M-4.5 4.5 Q0 8.5 4.5 4.5" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
            f'<ellipse cx="{-r * 0.62:.1f}" cy="3.5" rx="2.6" ry="1.8" fill="{PUSHTI}"/><ellipse cx="{r * 0.62:.1f}" cy="3.5" rx="2.6" ry="1.8" fill="{PUSHTI}"/>')


def _qt_bola(s, x):
    return Chaqaloq(s, x, YER - 2, k=QT_BK, holat='emaklash')


@sahna('t_tunnel', 2)
def t_tunnel_2():
    """Ona qutining narigi (chap) uchida qorni bilan yotib, ichiga qaraydi va bolani chaqiradi.
    Bola oʻng uchidan emaklab kiradi va devor ortida yoʻqoladi."""
    s = Sahna(8)
    ona = Ona(s, 52, YER - 9, k=0.84, holat='qorinda').qara(5, 1).gapir(4, 28, qadam=8).gapir(52, 72, qadam=8).kul(78, 99, kalit=False)
    bola = _qt_bola(s, 300).qara(-4, -1, {0: (-2, 2), 14: (-2, 2), 22: (-4, -1), 100: (-4, -1)}).kul(18, 30)
    yur = emakla(s, bola, 30, 92, sikl=5, qadam=24, kalit_sur=(-26, 0))
    return s.svg(_qt_sahna_ost() + f'<g {yur}>{bola.chiz()}</g>' + _qt_sahna_ust()
                 + soya(52, 48) + ona.chiz()
                 + gap(ona, 1, style=s.mayin((4, 30), (52, 74), kalit=True), k=0.8)
                 + pufak(100, 150, 50, 44, dum=(-28, 48), ich=_bola_yuzcha(), style=s.mayin((4, 30), (52, 74), kalit=True))
                 + nuqtali(QT_B + 30, YER - 50, QT_B - 14, YER - 50, strelka='bir', style=s.mayin((22, 50), kalit=False)))


@sahna('t_tunnel', 3)
def t_tunnel_3():
    """Bola tunneldan emaklab chiqadi. Ona yuzini yopib turgan qoʻllarini ochib: «Ku-ku!»
    Ikkalasi kuladi."""
    s = Sahna(8)
    ona = Ona(s, 46, YER - 9, k=0.82, holat='qorinda').qara(4, 1, {0: (0, 0), 40: (0, 0), 46: (4, 1), 100: (4, 1)})
    ona.ogiz(40, 52).kul(40, 99)
    yop, och = (11, -133), (46, -140)
    for yon, z in (('ch', -1), ('ong', 1)):
        yp, oc = (z * yop[0], yop[1]), (z * och[0], och[1])
        ona.qol(yon, oc, {0: yp, 38: yp, 44: oc, 100: oc}, tomon='tashqi')
    bola = _qt_bola(s, 206).qara(-4, 1).kul(44, 99)
    yur = emakla(s, bola, 2, 40, sikl=5, qadam=24, kalit_sur=(-74, 0))
    sakra = s.sakra(56, 72, dy=-3)
    return s.svg(_qt_sahna_ost() + f'<g {sakra}><g {yur}>{bola.chiz()}</g></g>' + _qt_sahna_ust()
                 + soya(46, 48) + ona.chiz()
                 + chaqna(s, [(112, 172, 0.9), (84, 150, 0.7), (140, 160, 0.7)], 42, 66)
                 + yurak(90, 130, 1.1, s.suz(60, 92, dy=-18, kalit=False)) + yurak(124, 146, 0.9, s.suz(68, 98, dy=-16, kalit=False)))


# ---------------- a_korqil: Koʻr va qil ----------------
# Ona va bola yuzma-yuz: ona ichida shaqildoq bor yopiq qutichani silkitadi, bola koʻradi va takrorlaydi.

KQ_ONA, KQ_BOLA = 100, 222
KQ_B = (-42, -40)                 # bola qutichani silkitganda chap kafti (bola koordinatasida)
KQ_H = (176, 194)                 # qoʻldan qoʻlga oʻtadigan joy (sahnada)
KQ_SIL = (0, -14)                 # kaftdan quti markazigacha


def _quticha(k=1.0, style=''):
    """Ichida shaqildoq bor, mahkam yopilgan quticha. Markazi (0, 0); ichki guruh `style` bilan aylanadi."""
    return (f'<g transform="scale({k})"><g {style}>'
            f'<rect x="-16" y="-13" width="32" height="26" rx="5" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}"/>'
            f'<rect x="-17.5" y="-15" width="35" height="9" rx="3.5" fill="{YURAKCHA}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}"/>'
            f'<circle cx="0" cy="4" r="4.6" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8"/></g></g>')


def _silkin(s, vaqtlar, kalit=0):
    """Quticha silkinganda aylanishi: har oraliqda chapga-oʻngga."""
    k = {0: 0, 100: 0}
    for a, b in vaqtlar:
        d = (b - a) / 4
        k[a] = 0
        for i in range(4):
            k[a + d * i + d / 2] = 16 if i % 2 == 0 else -16
        k[b] = 0
    return s.bur(kalit, k, origin='center')


def _shiq(s, x, y, vaqtlar, kalit=False):
    """Shaqildoq tovushi: qutichaning ikki yonida yoychalar."""
    st = s.mayin(*vaqtlar, kalit=kalit, otish=3)
    return ovoz(x + 22, y, 1, st, k=0.8) + ovoz(x - 22, y, -1, st, k=0.8)


def _silkit_yol(markaz, a, b, marta=4, amp=8):
    """Kaft yoʻli: a..b oraligʻida markaz atrofida yuqori-pastga silkinadi."""
    d = (b - a) / marta
    yol = {a: markaz}
    for i in range(marta):
        yol[a + d * i + d / 2] = (markaz[0], markaz[1] - amp)
        yol[a + d * (i + 1)] = (markaz[0], markaz[1] + amp * 0.4)
    yol[b] = markaz
    return yol


def _kq_sahna(s):
    ona = Ona(s, KQ_ONA, k=1.05).qara(4, 2)
    bola = Chaqaloq(s, KQ_BOLA, k=1.12).qara(-4, 1)
    fon = soya(KQ_ONA, 56) + soya(KQ_BOLA, 44) + yostiqcha(KQ_BOLA + 18, YER - 44, 76, 60, AQL)
    return ona, bola, fon


@sahna('a_korqil', 1)
def a_korqil_1():
    """Ona qutichani ikki marta silkitib koʻrsatadi: shaqir-shuqur ovoz chiqadi. Bola hayron boʻlib
    qaraydi, oxirida qoʻlini choʻzadi."""
    s = Sahna(8)
    ona, bola, fon = _kq_sahna(s)
    M = (156, 182)
    yol = {0: 'dam', 4: M}
    yol.update(_silkit_yol(M, 10, 34))
    yol.update(_silkit_yol(M, 52, 76))
    yol.update({100: M})
    ona.qol('ong', M, yol, tomon='past', sahnada=True)
    ona.kul(38, 50).kul(80, 99).gapir(12, 32, qadam=6)
    quti = ona.kaftda('ong', _quticha(1.0, _silkin(s, [(10, 34), (52, 76)])), siljish=KQ_SIL)
    bola.qara(-4, -1).qatlam('qosh_baland', 12, 32).qatlam('ogiz_o', 14, 30).kul(38, 50).kul(80, 99)
    choz = bola.mahalliy(KQ_H[0] + 14, KQ_H[1] - 8)
    bola.qol('ch', 'dam', {0: 'dam', 80: 'dam', 88: choz, 98: choz, 100: 'dam'}, tomon='past')
    qx, qy = ona.sahnaga(*ona._nuqta(M, 'ong', True))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + ona.qol_svg('ong') + quti
                 + _shiq(s, M[0], M[1] - 14 - 4, [(10, 34), (52, 76)], kalit=True))


@sahna('a_korqil', 2)
def a_korqil_2():
    """Ona qutichani bolaga beradi va kutadi. Bola uni silkitadi — ona qarsak chalib quvonadi."""
    s = Sahna(8.4)
    ona, bola, fon = _kq_sahna(s)
    qo, qb = (KQ_H[0] - 8, KQ_H[1]), (KQ_H[0] + 8, KQ_H[1])
    chapak(ona, 74, 94, marta=3, y=-78)
    qarsak = ona._kaft['ong'][1]
    yol = {0: ona.mahalliy(150, 172), 6: ona.mahalliy(150, 172), 14: ona.mahalliy(*qo), 18: ona.mahalliy(*qo), 26: 'dam', 66: 'dam'}
    yol.update({p: v for p, v in qarsak.items() if p >= 68})
    ona.qol('ong', ona.mahalliy(*qo), yol, tomon='past')
    ona.qol('ch', 'dam', ona._kaft['ch'][1])
    ona.qara(4, 2).gapir(76, 94, qadam=6).kul(72, 99)
    B = KQ_B
    yol_b = {0: 'dam', 8: 'dam', 14: bola.mahalliy(*qb), 18: bola.mahalliy(*qb), 26: B, 44: B}
    yol_b.update(_silkit_yol(B, 46, 70, marta=4, amp=7))
    yol_b.update({76: B, 100: B})
    bola.qol('ch', bola.mahalliy(*qb), yol_b, tomon='past')
    bola.qara(-4, -1).kul(50, 99).ogiz(52, 68, kalit=False)
    quti_ona = f'<g {s.korin((0, 16))}>{ona.kaftda("ong", _quticha(1.0), siljish=KQ_SIL)}</g>'
    quti_bola = f'<g {s.korin((16, 100), kalit=False)}>{bola.kaftda("ch", _quticha(1.0, _silkin(s, [(46, 70)])), siljish=(0, -13 / bola.k))}</g>'
    bx, by = bola.sahnaga(*B)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + quti_ona + quti_bola
                 + kutish(s, 146, 118, 28, 44)
                 + _shiq(s, bx, by - 13 - 4, [(46, 70)])
                 + yurak(132, 104, 1.1, s.suz(76, 98, dy=-18, kalit=False)))


@sahna('a_korqil', 3)
def a_korqil_3():
    """Kun oʻtadi (quyosh — oy — quyosh), ona va bola uxlaydi. Ertalab ona oʻsha qutichani beradi:
    bola darrov silkitadi — eslab qolgan. Ona quvonadi."""
    s = Sahna(9)
    ona, bola, fon = _kq_sahna(s)
    qo, qb = (KQ_H[0] - 8, KQ_H[1]), (KQ_H[0] + 8, KQ_H[1])
    tizza = ona.mahalliy(132, 222)
    ona.qol('ong', ona.mahalliy(*qo), {0: tizza, 54: tizza, 62: ona.mahalliy(*qo), 66: ona.mahalliy(*qo), 74: 'dam', 100: 'dam'}, tomon='past')
    ona.qatlam('koz_yumuq', 30, 50, kalit=False).qara(4, 2).kul(80, 99).qatlam('qosh_baland', 72, 80).gapir(82, 96, qadam=7, kalit=False)
    B = KQ_B
    yol_b = {0: 'dam', 56: 'dam', 62: bola.mahalliy(*qb), 66: bola.mahalliy(*qb), 70: B}
    yol_b.update(_silkit_yol(B, 70, 90, marta=4, amp=7))
    yol_b.update({100: B})
    bola.qol('ch', B, yol_b, tomon='past')
    bola.qatlam('koz_yumuq', 30, 50, kalit=False).qara(-4, -1).kul(70, 99).ogiz(72, 88, kalit=False)
    quti_ona = f'<g {s.korin((0, 64), kalit=False)}>{ona.kaftda("ong", _quticha(1.0), siljish=KQ_SIL)}</g>'
    quti_bola = f'<g {s.korin((64, 100))}>{bola.kaftda("ch", _quticha(1.0, _silkin(s, [(70, 90)], kalit=12)), siljish=(0, -13 / bola.k))}</g>'
    bx, by = bola.sahnaga(*B)
    kun = (_quyosh(292, 46, 13, s.mayin((0, 30), (52, 100), otish=4))
           + f'<g {s.mayin((30, 52), kalit=False, otish=4)}>{narsa("oy", 292, 46, 44)}</g>')
    uyqu_ = uyqu(150, 120, 1.0, s.suz(32, 50, dy=-14, kalit=False)) + uyqu(250, 128, 0.9, s.suz(34, 52, dy=-14, kalit=False))
    # bola eslaydi: boshi ustida qutichaning silkinishi (fikr pufagi)
    fikr = pufak(256, 98, 54, 44, dum=(-14, 34), ich=_quticha(0.8, _silkin(s, [(56, 70)], kalit=12))
                 + ovoz(18, -2, 1, k=0.55) + ovoz(-18, -2, -1, k=0.55), style=s.mayin((54, 72), kalit=False))
    return s.svg(kun + fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + quti_ona + quti_bola + uyqu_ + fikr
                 + _shiq(s, bx, by - 13 - 4, [(70, 90)], kalit=True)
                 + chaqna(s, [(150, 120, 0.9), (122, 100, 0.7)], 74, 96))


# ---------------- a_burun: Burning qani? ----------------
# Ona va bola yuzma-yuz. Qahramonlarda burun chizilmagan: «burun» — koʻz va ogʻiz oʻrtasi;
# tekkan joyda sariq halqa chaqnaydi. Gap pufagidagi belgi: burni ajratilgan yuzcha.

BR_ONA, BR_BOLA, BR_EGIL = 112, 214, 6
BR_PF, BR_DUM = (198, 56), (-46, 36)   # gap pufagi onaning yuzidan oʻngda, tepada


def _burun_nuqta(odam):
    """Burun: koʻz chizigʻi va ogʻiz oʻrtasi (qoʻl koordinatasida)."""
    kx, ky = odam.yuz_nuqta('koz')
    ox, oy = odam.yuz_nuqta('ogiz')
    return (kx + ox) / 2, ky + (oy - ky) * 0.45


def _yuz_burun(r=15, k=1.0):
    """Burni sariq halqa bilan ajratilgan yuzcha (pufak ichida)."""
    return (f'<g transform="scale({k})"><circle r="{r}" fill="{TERI}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<circle cx="{-r * 0.4:.1f}" cy="{-r * 0.22:.1f}" r="1.9" fill="{SIYOH}"/><circle cx="{r * 0.4:.1f}" cy="{-r * 0.22:.1f}" r="1.9" fill="{SIYOH}"/>'
            f'<path d="M-4.5 {r * 0.5:.1f} Q0 {r * 0.5 + 3.5:.1f} 4.5 {r * 0.5:.1f}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
            f'<circle cx="0" cy="{r * 0.14:.1f}" r="6.2" fill="none" stroke="{QUYOSH}" stroke-width="2.6"/>'
            f'<path d="M-2.4 {r * 0.02:.1f} Q-3.2 {r * 0.26:.1f} 0 {r * 0.26:.1f} Q3.2 {r * 0.26:.1f} 2.4 {r * 0.02:.1f}" fill="none" stroke="{SIYOH}" stroke-width="1.9" stroke-linecap="round"/></g>')


def _tegdi(s, x, y, vaqtlar, kalit=None):
    """Tekkan joyda sariq halqa chaqnaydi."""
    nat = ''
    for t in vaqtlar:
        nat += (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {s.pop(t, t + 14, kalit=(t == kalit))}>'
                f'<circle r="14" fill="none" stroke="{QUYOSH}" stroke-width="3.2"/></g></g>')
    return nat


def _br_sahna(s):
    ona = Ona(s, BR_ONA, k=1.05).qara(4, 2).egil(BR_EGIL)
    bola = Chaqaloq(s, BR_BOLA, k=1.12).qara(-4, 0)
    fon = soya(BR_ONA, 56) + soya(BR_BOLA, 44)
    return ona, bola, fon


@sahna('a_burun', 1)
def a_burun_1():
    """Ona oʻz burniga tegib: «Mening burnim!» Bola qiziqib qaraydi va kuladi."""
    s = Sahna(8)
    ona, bola, fon = _br_sahna(s)
    nb = _burun_nuqta(ona)
    tek = (nb[0] + 3, nb[1] + 5)
    ona.qol('ong', tek, {0: 'dam', 8: 'dam', 16: tek, 30: tek, 38: 'dam', 52: 'dam', 60: tek, 74: tek, 82: 'dam', 100: 'dam'}, tomon='past')
    ona.gapir(16, 30, qadam=7).gapir(60, 74, qadam=7).kul(34, 52).kul(82, 99)
    bola.qara(-4, -2).qatlam('qosh_baland', 16, 30).kul(36, 52).kul(78, 99).qatlam('ogiz_o', 18, 30)
    bx, by = ona.sahnaga(*nb)
    pf = pufak(BR_PF[0], BR_PF[1], 50, 46, dum=BR_DUM, ich=_yuz_burun(), style=s.mayin((14, 34), (58, 78), kalit=True))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + ona.qol_svg('ong')
                 + _tegdi(s, bx, by, [16, 60], kalit=60) + pf)


@sahna('a_burun', 2)
def a_burun_2():
    """Ona choʻzilib bolaning burniga yengil tegadi: «Sening burning!» Bola qiqirlab kuladi."""
    s = Sahna(8)
    ona, bola, fon = _br_sahna(s)
    bn = bola.sahnaga(*_burun_nuqta(bola))
    tek = ona.mahalliy(bn[0] - 4, bn[1] + 4)
    ona.qol('ong', tek, {0: 'dam', 8: 'dam', 18: tek, 26: tek, 34: 'dam', 50: 'dam', 60: tek, 68: tek, 76: 'dam', 100: 'dam'}, tomon='past')
    ona.gapir(18, 30, qadam=6).gapir(60, 72, qadam=6).kul(30, 50).kul(74, 99)
    bola.qara(-4, -1, {0: (-4, -1), 16: (-4, -1), 20: (-1, -2), 30: (-1, -2), 34: (-4, -1), 58: (-4, -1), 62: (-1, -2), 72: (-1, -2), 76: (-4, -1), 100: (-4, -1)})
    bola.kul(20, 46).kul(62, 92).ogiz(22, 40).ogiz(64, 86).qis(20, 62)
    pf = pufak(BR_PF[0], BR_PF[1], 50, 46, dum=BR_DUM, ich=_yuz_burun(), style=s.mayin((16, 34), (58, 76), kalit=True))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + ona.qol_svg('ong')
                 + _tegdi(s, *bn, [20, 62], kalit=62) + pf
                 + chaqna(s, [(bn[0] + 36, bn[1] - 30, 0.8), (bn[0] + 46, bn[1] + 4, 0.6)], 24, 44))


@sahna('a_burun', 3)
def a_burun_3():
    """Ona soʻraydi: «Burning qani?» — va kutadi. Bola oʻz burniga tegadi; ona qarsak chalib quvonadi."""
    s = Sahna(8.4)
    ona, bola, fon = _br_sahna(s)
    ona.gapir(4, 20, qadam=6).qara(4, 1).qatlam('qosh_baland', 22, 46).kul(60, 99)
    chapak(ona, 64, 88, marta=3, y=-62, kalit_birga=True)
    nb = _burun_nuqta(bola)
    tek = (nb[0] - 3, nb[1] + 5)
    bola.qol('ch', tek, {0: 'dam', 40: 'dam', 52: tek, 80: tek, 88: 'dam', 100: 'dam'}, tomon='past')
    bola.qara(-4, -1).qatlam('qosh_baland', 28, 42).kul(56, 99)
    bn = bola.sahnaga(*nb)
    pf = pufak(BR_PF[0], BR_PF[1], 50, 46, dum=BR_DUM, ich=_yuz_burun(), style=s.mayin((4, 26), kalit=False))
    return s.svg(fon + ona.chiz() + bola.chiz(qolsiz=('ch',)) + bola.qol_svg('ch')
                 + pf + kutish(s, 168, 106, 26, 46)
                 + _tegdi(s, *bn, [52], kalit=52)
                 + yurak(166, 100, 1.1, s.suz(66, 96, dy=-18, kalit=False))
                 + chaqna(s, [(bn[0] + 34, bn[1] - 34, 0.8)], 56, 80))
