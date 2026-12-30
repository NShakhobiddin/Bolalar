"""18-guruh: tadqiqotdan qoʻshilgan 5–6 yoshli oʻyinlar: a_tovush_quti, t_olib_yur, q_ikki_his, q_toxta_oyla, t_kuch.
Bola 5–6 yoshda: `Ogil` (sariq kiyimda). Stol oʻyinlarida ona va bola stol ortida (yaqin kadr, 16–17-guruhdagidek)."""
import math

from ..odamlar import _aylan

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..yuzcha import bola_yuz
from ..joylashuv import *
from .y12_24 import _sorov_belgi, _ochir
from .y24_36 import _gap, _quyosh, _yur_yol, _ot, _plyus, _yetkaz
from .y12_18b import _qolda
from .y18_24b import _halqa
from .y36_48 import _qh_xona, _koz_ostida, _sy_stol, _raqam, _mini_odamcha, _belgi_tasdiq, _TizzaliOgil
from .y36_48b import _st_odamlar, _yol, ST_DAM, _his
from .y48_60 import _bola, _ovoz
from .y48_60b import _yuz_doira, _iyak, _oyla, _tana_ichida, _sakrash, _koptok, _pl_ona
from .y60_72 import _tovush_blok


# ---------------- a_tovush_quti: Tovush qutichalari ----------------
# Stol ustida qogʻoz: ikki katak (soʻz «ot» — ikki tovush). Har katak ostida bittadan tugma; bola tugmani katakka
# surib qoʻyadi. Ona aytgan har tovush — pufakdagi bitta rangli boʻlakcha (soʻz yozilmaydi). 3-qadamda tugmalar
# oʻrniga harf kartochkalari: «O» va «T» (lotin va kirill yozuvida bir xil).

TQ_KAT = [(150, 232), (186, 232)]          # kataklar markazi
TQ_TUG = [(150, 253), (186, 253)]          # tugmalarning boshlangʻich joyi (katak ostida)
TQ_W, TQ_H = 32, 24


def _tq_qogoz():
    x0, x1, y0, y1 = 124, 212, 214, 262
    nat = f'<path d="M{x0 + 2} {y0} H{x1 - 2} L{x1 + 2} {y1} H{x0 - 2} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
    for cx, cy in TQ_KAT:
        nat += f'<rect x="{cx - TQ_W / 2}" y="{cy - TQ_H / 2}" width="{TQ_W}" height="{TQ_H}" rx="2" fill="none" stroke="{SIYOH}" stroke-width="2.2"/>'
    return nat


def _tugma(r=6.5, rang=AQL):
    return (f'<circle r="{r}" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<circle cx="-1.8" cy="-1.6" r="1.1" fill="{SIYOH}"/><circle cx="1.8" cy="-1.6" r="1.1" fill="{SIYOH}"/>'
            f'<circle cx="-1.8" cy="1.8" r="1.1" fill="{SIYOH}"/><circle cx="1.8" cy="1.8" r="1.1" fill="{SIYOH}"/>')


_HARF2 = {'O': 'M3 0 C-1 0 -1 10 3 10 C7 10 7 0 3 0 Z', 'T': 'M0 0 H6 M3 0 V10'}


def _harf2(h, boy=14, eni=3):
    k = boy / 10
    return (f'<path d="{_HARF2[h]}" transform="translate({-3 * k:.1f} {-5 * k:.1f}) scale({k:.3f})" fill="none" stroke="{SIYOH}" '
            f'stroke-width="{eni / k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')


def _harf_kartochka(h):
    """Kichik harf kartochkasi: (0, 0) — oʻrtasi, katakka sigʻadi."""
    return (f'<rect x="-12" y="-10" width="24" height="20" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
            + _harf2(h, 13, 2.8))


def _tq_pufak_bloklar(s, vaqtlar, x, oraliq=34, oxir=97, kalit=True):
    """Pufak ichida tovush boʻlakchalari: har biri oʻz vaqtida chiqadi (soʻz sekin, tovushma-tovush)."""
    x0 = -oraliq * (len(vaqtlar) - 1) / 2
    return ''.join(f'<g transform="translate({x0 + i * oraliq:g} 0)"><g {s.pop(t, oxir, kalit=kalit)}>{_tovush_blok(i)}</g></g>'
                   for i, t in enumerate(vaqtlar))


def _ona_ovoz(s, ona, vaqtlar, kalit=False):
    x, y = ona.yuz_sahnada('ogiz')
    return _ovoz(s, x + 34, y - 2, 1, vaqtlar, kalit=kalit)


@sahna('a_tovush_quti', 1)
def a_tovush_quti_1():
    """Ona qisqa soʻzni sekin, tovushma-tovush aytadi: «o» — pauza — «t». Har tovushda ogʻzidan ovoz yoylari
    chiqadi va pufakda bittadan rangli boʻlakcha paydo boʻladi (ikkitasi oraligʻi keng). Bola diqqat bilan
    tinglaydi; stolda ikki katakli qogʻoz va katak ostida ikki tugma."""
    s = Sahna(11)
    ona, bola = _st_odamlar(s)
    vaqt = [12, 44]
    for t in vaqt:
        ona.gapir(t, t + 14, qadam=14, kalit=False)
    ona.qatlam('ogiz_o', (12, 26), kalit=True)
    ona.qara(8, 4).kul(0, 10, 76, 100)
    ona.bosh(0, {0: 0, 10: 0, 14: -4, 28: -4, 42: 0, 46: 4, 60: 4, 66: 0, 100: 0})
    bola.qara(-8, 2).qatlam('qosh_baland', (12, 70), kalit=True).kul(76, 100)
    bola.bosh(0, {0: 0, 76: 0, 79: 5, 82: 0, 85: 5, 88: 0, 100: 0})
    tug = ''.join(f'<g transform="translate({x} {y})">{_tugma()}</g>' for x, y in TQ_TUG)
    puf = pufak(168, 52, 104, 50, dum=(-46, 40), ich=_tq_pufak_bloklar(s, vaqt, 0, oraliq=46), style=s.mayin((8, 97)))
    return s.svg(ona.chiz() + bola.chiz() + _sy_stol() + _tq_qogoz() + tug + _ona_ovoz(s, ona, vaqt, kalit=True) + puf)


@sahna('a_tovush_quti', 2)
def a_tovush_quti_2():
    """Ona birinchi tovushni aytadi (pufakda birinchi boʻlakcha) — bola birinchi tugmani yuqoriga, katakka suradi.
    Ikkinchi tovush — ikkinchi tugma ikkinchi katakka. Bola «2 ta» deydi (pufakda 2);
    ona jilmayib bosh irgʻaydi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    vaqt = [8, 40]
    for t in vaqt:
        ona.gapir(t, t + 12, qadam=12, kalit=False)
    ona.qara(8, 4, {0: (8, 4), 20: (8, 4), 24: (9, 8), 100: (9, 8)}).kul(0, 99)
    ona.bosh(0, {0: 0, 78: 0, 81: 5, 84: 0, 87: 5, 90: 0, 100: 0})
    q = lambda P: (P[0], P[1] - 2)
    _yol(bola, 'ch', 'dam', {0: 'dam', 16: 'dam', 20: q(TQ_TUG[0]), 23: q(TQ_TUG[0]), 29: q(TQ_KAT[0]), 33: q(TQ_KAT[0]), 37: 'dam',
                             48: 'dam', 52: q(TQ_TUG[1]), 55: q(TQ_TUG[1]), 61: q(TQ_KAT[1]), 65: q(TQ_KAT[1]), 69: 'dam', 100: 'dam'})
    bola.qara(-8, 6, {0: (-8, 2), 14: (-8, 2), 18: (-8, 8), 66: (-8, 8), 70: (-8, 2), 100: (-8, 2)}).kul(0, 99)
    bola.gapir(70, 80, qadam=5, kalit=False)
    tug = ''.join(f'<g {s.yur(TQ_KAT[i], {0: TQ_TUG[i], a: TQ_TUG[i], b: TQ_KAT[i], 100: TQ_KAT[i]})}>{_tugma()}</g>'
                  for i, (a, b) in enumerate(((23, 29), (55, 61))))
    puf = pufak(168, 52, 104, 50, dum=(-46, 40), ich=_tq_pufak_bloklar(s, vaqt, 0, oraliq=46), style=s.mayin((4, 97)))
    bpuf = pufak(266, 64, 48, 42, dum=(-6, 38), ich=_raqam(2, 0, 0, 22, eni=3), style=s.mayin((70, 97)))
    yorit = ''.join(_halqa(TQ_KAT[i][0], TQ_KAT[i][1], 20, 16, s.mayin((t, t + 12), kalit=False)) for i, t in enumerate((29, 61)))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch',)) + _sy_stol() + _tq_qogoz() + yorit + tug + bola.qol_svg('ch') + puf + bpuf
                 + chaqna(s, [(TQ_KAT[0][0], TQ_KAT[0][1] - 20, 0.5)], 29, 40) + chaqna(s, [(TQ_KAT[1][0], TQ_KAT[1][1] - 20, 0.5)], 61, 72))


TQ_DASTA = (246, 236)        # harf kartochkalari dastasi (bola yonida)
TQ_CHET = (108, 250)         # olingan tugmalar (ona tomonda, qogʻoz chetida)


@sahna('a_tovush_quti', 3)
def a_tovush_quti_3():
    """Tugmalar oʻrniga harflar: bola birinchi katakdagi tugmani chetga oladi va oʻrniga «O» kartochkasini qoʻyadi;
    keyin ikkinchisiga «T». Ona soʻzni yana aytadi (pufakda ikki boʻlakcha) va bosh irgʻaydi."""
    s = Sahna(14)
    ona, bola = _st_odamlar(s)
    q = lambda P: (P[0], P[1] - 2)
    chet = [TQ_CHET, (TQ_CHET[0] + 4, TQ_CHET[1] + 6)]
    yol = {0: 'dam'}
    tug, kart = '', ''
    for i, (h, t0) in enumerate((('O', 6), ('T', 38))):
        K, C = TQ_KAT[i], chet[i]
        yol.update({t0: 'dam', t0 + 4: q(K), t0 + 6: q(K), t0 + 11: q(C), t0 + 13: q(C), t0 + 18: q(TQ_DASTA), t0 + 20: q(TQ_DASTA),
                    t0 + 26: q(K), t0 + 28: q(K), t0 + 31: 'dam'})
        tug += f'<g {s.yur(C, {0: K, t0 + 6: K, t0 + 11: C, 100: C})}>{_tugma()}</g>'
        kart += f'<g {s.yur(K, {0: TQ_DASTA, t0 + 20: TQ_DASTA, t0 + 26: K, 100: K})}>{_harf_kartochka(h)}</g>'
    yol[100] = 'dam'
    _yol(bola, 'ch', 'dam', yol)
    bola.qara(-8, 8, {0: (-8, 2), 4: (-8, 8), 70: (-8, 8), 74: (-8, 2), 100: (-8, 2)}).kul(0, 99)
    ona.qara(8, 6).kul(0, 99)
    vaqt = [72, 80]
    for t in vaqt:
        ona.gapir(t, t + 6, qadam=6, kalit=False)
    ona.bosh(0, {0: 0, 86: 0, 89: 5, 92: 0, 95: 5, 98: 0, 100: 0})
    puf = pufak(168, 52, 104, 50, dum=(-46, 40), ich=_tq_pufak_bloklar(s, vaqt, 0, oraliq=30), style=s.mayin((68, 98)))
    dasta = f'<g transform="translate({TQ_DASTA[0] + 2} {TQ_DASTA[1] + 3})"><rect x="-12" y="-10" width="24" height="20" rx="3" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.8"/></g>'
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch',)) + _sy_stol() + _tq_qogoz() + dasta + tug + kart + bola.qol_svg('ch') + puf
                 + chaqna(s, [(TQ_KAT[0][0], TQ_KAT[0][1] - 20, 0.5)], 32, 42) + chaqna(s, [(TQ_KAT[1][0], TQ_KAT[1][1] - 20, 0.5)], 64, 74))


# ---------------- t_olib_yur: Toʻpni olib yur ----------------
# Hovlida maysa. Besh shisha (tagida ozgina qum) bir qatorda. Bola toʻpni kichik tepishlar bilan ilon izi qilib
# olib oʻtadi: toq shishalar ortidan, juft shishalar oldidan oʻtadi (shishalar ikki qatlamda chiziladi).

OY_SH = [62, 112, 162, 212, 262]
OY_Y = YER - 2                   # shishalar tagi
OY_BK = 0.72
OY_R = 10                        # toʻp radiusi


def _oy_fon(s):
    maysa = ''.join(_ot(x, y, k) for x, y, k in ((20, 284, 0.9), (96, 286, 0.7), (190, 287, 0.8), (300, 285, 0.9), (140, 232, 0.6), (250, 230, 0.6)))
    return (_quyosh(304, 34, 13, s.bur(0, {0: 0, 100: 45}, ease='linear'))
            + f'<rect x="-4" y="{YER - 40}" width="{ENI + 8}" height="{BOYI - YER + 44}" fill="{MUHIT_FON}"/>'
            f'<path d="M-4 {YER - 40} H{ENI + 4}" stroke="{SIYOH}" stroke-width="2" opacity="0.35"/>' + maysa)


def _shisha(k=1.0):
    """Plastik shisha, tagida qum: (0, 0) — tagining oʻrtasi."""
    return (f'<g transform="scale({k})"><path d="M-8 0 V-20 Q-8 -26 -4 -29 V-34 H4 V-29 Q8 -26 8 -20 V0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-7 -1 V-8 H7 V-1 Z" fill="{TANA}"/>'
            f'<path d="M-8 0 V-20 Q-8 -26 -4 -29 V-34 H4 V-29 Q8 -26 8 -20 V0 Z" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="-5" y="-39" width="10" height="5.5" rx="1.5" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-4 -22 V-12" stroke="{AQL_FON}" stroke-width="2.4" stroke-linecap="round"/></g>')


def _oy_shishalar(toq=None, style=None):
    """toq=True — 1, 3, 5-shishalar; False — 2, 4; None — hammasi."""
    style = style or {}
    return ''.join(f'<g transform="translate({x} {OY_Y})"><g {style.get(i, "")}>{_shisha()}</g></g>' for i, x in enumerate(OY_SH)
                   if toq is None or (i % 2 == 0) == toq)


def _poyabzal(k=1.0, yon=1):
    """Yerdagi poyabzal (yondan): (0, 0) — tagining oʻrtasi."""
    return (f'<g transform="scale({k * yon} {k})"><path d="M-14 0 Q-16 -6 -12 -9 L-6 -10 Q-2 -16 4 -15 L8 -10 Q15 -8 15 -3 L15 0 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-15 0 H15" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/><path d="M-1 -12 L3 -9 M-3 -10 L1 -7" stroke="{OQ}" stroke-width="1.4" stroke-linecap="round"/></g>')


@sahna('t_olib_yur', 1)
def t_olib_yur_1():
    """Ona tizzada maysaga besh shishani birma-bir bir qatorda qoʻyadi (har biri qoʻyilganda paydo boʻladi);
    birinchi ikkitasi orasida masofa strelkasi. Bola orqaroqda, oyogʻi ostida toʻp, kuzatib turadi."""
    s = Sahna(12)
    joylar = [(6 + 15 * i, 14 + 15 * i, x) for i, x in enumerate(OY_SH)]
    ona, tashqi = _pl_ona(s, joylar, 8, kalit_x=OY_SH[2])
    ona.kul(0, 99)
    shishalar = ''.join(f'<g transform="translate({x} {OY_Y})"><g {s.pop(b - 6, 99.9, kalit=(i <= 2))}>{_shisha()}</g></g>'
                        for i, (a, b, x) in enumerate(joylar))
    masofa = nuqtali(OY_SH[0] + 10, OY_Y + 14, OY_SH[1] - 10, OY_Y + 14, strelka='ikki', style=s.mayin((26, 99)))
    BX, BY = 28, YER - 40
    bola = _bola(s, BX, y=BY, k=0.56).qara(4, 6).kul(0, 99).qis(40)
    toʻp = f'<g transform="translate({BX + 15} {BY - 6})">{_koptok(6)}</g>'
    return s.svg(_oy_fon(s) + soya(BX, 14, 4, BY) + bola.chiz() + toʻp + f'<g {_ochir(s, 95, 99)}>{shishalar}{masofa}</g>'
                 + f'<g {tashqi}>{ona.chiz()}</g>')


def _oy_ilon(x, dy=9):
    """Ilon izi: x nuqtada yoʻlning chuqurlik siljishi (toq shisha yonida — orqada, juft — oldida)."""
    return -dy * math.cos(math.pi * (x - OY_SH[0]) / (OY_SH[1] - OY_SH[0]))


@sahna('t_olib_yur', 2)
def t_olib_yur_2():
    """Bola toʻpni kichik-kichik tepib, shishalar orasidan ilon izi qilib olib oʻtadi: toʻp oyogʻidan uzoqlashmaydi.
    1-shisha ortidan, 2-si oldidan va hokazo. Ona chetda turib kuzatadi."""
    s = Sahna(12)
    X0, X1 = 26, 284
    a, b = 4, 92
    tep = {}
    qadam = 10
    for i in range(qadam):
        t = a + (b - a) * (i + 0.5) / qadam
        tep.update({t - 1.5: 0, t: -22, t + 2: 0})
    bola = _bola(s, 0, k=OY_BK).qara(4, 8).kul(0, 99)
    bola.qol('ch', (-30, -62)).qol('ong', (30, -62))
    yur = _yur_yol(s, bola, [(a, b, X0, X1)], kalit=(OY_SH[2] - 20, 0), qadam_px=14, tepish={'ong': tep})
    # chuqurlik (ilon izi): alohida tashqi guruh
    nuq = {0: (0, _oy_ilon(X0))}
    for i in range(41):
        t = a + (b - a) * i / 40
        nuq[round(t, 2)] = (0, _oy_ilon(X0 + (X1 - X0) * i / 40))
    nuq[100] = (0, _oy_ilon(X1))
    chuq = s.sur((0, _oy_ilon(OY_SH[2] - 20)), nuq, ease='linear')
    # toʻp: bola oldida, har tepishdan keyin biroz oldinga dumalaydi
    tnuq = {0: (X0 + 22, OY_Y - OY_R + 4 + _oy_ilon(X0 + 22))}
    for i in range(41):
        t = a + (b - a) * i / 40
        x = X0 + 22 + (X1 - X0) * i / 40
        tnuq[round(t, 2)] = (x, OY_Y - OY_R + 4 + _oy_ilon(x))
    tnuq[100] = tnuq[max(tnuq)]
    kx = OY_SH[2] + 2
    toʻp = f'<g {s.yur((kx, OY_Y - OY_R + 4 + _oy_ilon(kx)), tnuq)}><g {s.bur(0, {0: 0, 100: 720}, ease="linear")}>{_koptok(OY_R)}</g></g>'
    ona = Ona(s, 308, y=YER - 40, k=0.56, holat='tik').qara(-6, 4).kul(0, 99)
    odam = f'<g {chuq}><g transform="translate(0 {OY_Y + 4})"><g {yur}>{soya(0, 18, 4, 0)}<g transform="translate(0 {-YER})">{bola.chiz()}</g></g></g></g>'
    return s.svg(_oy_fon(s) + soya(308, 15, 4, YER - 40) + ona.chiz() + _oy_shishalar(toq=False) + odam + toʻp + _oy_shishalar(toq=True))


OY_GOL = 278                     # darvoza: ikki poyabzal bir xil x da, biri uzoqda, biri yaqinda


@sahna('t_olib_yur', 3)
def t_olib_yur_3():
    """Oxirida gol: ikki poyabzal orasi — darvoza (biri uzoqroqda, biri yaqinroqda). Bola toʻpni olib kelib, kuchliroq
    tepadi; toʻp poyabzallar orasidan dumalab oʻtadi — uchqunlar. Bola qoʻllarini koʻtarib sakraydi, ona qarsak chaladi."""
    s = Sahna(11)
    X0, X1 = 70, 176
    bola = _bola(s, 0, k=OY_BK).qara(4, 8, {0: (4, 8), 40: (4, 8), 50: (8, 2), 100: (8, 2)}).kul(0, 99)
    tep = {a: v for a, v in ((10, 0), (11.5, -22), (13.5, 0), (24, 0), (25.5, -22), (27.5, 0), (42, 0), (45, 16), (49, -46), (55, -10), (58, 0))}
    yur = _yur_yol(s, bola, [(4, 38, X0, X1)], kalit=(X1, 0), qadam_px=18, tepish={'ong': tep})
    for j, yon in enumerate(('ch', 'ong')):
        z = 2 * j - 1
        bola.qol(yon, (z * 30, -62), {0: (z * 30, -62), 60: (z * 30, -62), 64: (z * 36, -120), 90: (z * 36, -120), 96: (z * 30, -62), 100: (z * 30, -62)})
    bola.qatlam('ogiz_ochiq', (62, 92), kalit=False)
    sakra = s.sakra(64, 76, dy=-10, eni=4)
    Y = OY_Y - OY_R + 4
    tnuq = {0: (X0 + 22, Y), 4: (X0 + 22, Y), 38: (X1 + 18, Y), 48: (X1 + 18, Y), 64: (OY_GOL + 22, Y), 100: (OY_GOL + 22, Y)}
    toʻp = f'<g {s.yur((OY_GOL + 22, Y), tnuq)}><g {s.bur(0, {0: 0, 38: 400, 48: 400, 64: 900, 100: 900})}>{_koptok(OY_R)}</g></g>'
    uzoq = f'<g transform="translate({OY_GOL - 8} {OY_Y - 22})">{_poyabzal(0.8, -1)}</g>'
    yaqin = f'<g transform="translate({OY_GOL + 8} {OY_Y + 20})">{_poyabzal(1.0, -1)}</g>'
    ona = Ona(s, 52, y=YER - 40, k=0.56, holat='tik').qara(5, 4).kul(0, 99)
    chapak(ona, 62, 92, marta=4, y=-84, kalit_birga=True)
    odam = f'<g transform="translate(0 {OY_Y + 4})"><g {yur}><g {sakra}>{soya(0, 18, 4, 0)}<g transform="translate(0 {-YER})">{bola.chiz()}</g></g></g></g>'
    tezlik = ''.join(f'<path d="M{x} {Y + dy} h-14" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round" opacity="0.4" {s.mayin((48, 62), kalit=False, otish=3)}/>'
                     for x, dy in ((222, -6), (230, 2), (218, 8)))
    return s.svg(_oy_fon(s) + soya(52, 15, 4, YER - 40) + ona.chiz() + uzoq + odam + tezlik + toʻp + yaqin
                 + chaqna(s, [(OY_GOL + 4, OY_Y - 40, 0.7), (OY_GOL + 30, OY_Y - 30, 0.6)], 62, 84, kalit=True))


# ---------------- q_ikki_his: Ikki his birga ----------------
# Xonada gilamcha. Ona tizzada (chapda), bola tik (oʻngda). His — pufakdagi doirali yuz; ikki his — ikki yuz «+» bilan.

IH_OX, IH_BX = 84, 240


def _ih_odamlar(s):
    ona = Ona(s, IH_OX, k=1.0)
    bola = _bola(s, IH_BX)
    return ona, bola


def _ikki_yuz(s, a, b, ifoda=('xursand', 'xafa'), oxir=97, kalit=True, r=14):
    """Ikki yuz va orasida «+»: birinchisi a da, ikkinchisi b da chiqadi."""
    return _gap(f'<g {s.pop(a, oxir, kalit=kalit)}>{_yuz_doira(ifoda[0], r)}</g>', f'<g {s.pop((a + b) / 2, oxir, kalit=kalit)}>{_plyus(0.8)}</g>',
                f'<g {s.pop(b, oxir, kalit=kalit)}>{_yuz_doira(ifoda[1], r)}</g>', oraliq=30)


def _mehmon_ketdi(s, a, b):
    """Pufak uchun: eshik va undan chiqib ketayotgan ikki kichik odamcha (mehmonlar ketyapti)."""
    eshik = (f'<rect x="-34" y="-18" width="22" height="34" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8"/>'
             f'<circle cx="-16" cy="0" r="1.6" fill="{SIYOH}"/>')
    yur = lambda dx: s.sur((dx + 30, 0), {0: (dx, 0), a: (dx, 0), b: (dx + 30, 0), 100: (dx + 30, 0)}, ease='linear')
    return (eshik + f'<g {yur(-18)}><g transform="translate(0 2) scale(0.9)">{_mini_odamcha()}</g></g>'
            + f'<g {yur(-6)}><g transform="translate(0 4) scale(0.8)">{_mini_odamcha()}</g></g>')


@sahna('q_ikki_his', 1)
def q_ikki_his_1():
    """Ona oʻzidan misol aytadi: pufakda eshikdan mehmonlar chiqib ketyapti. Keyin ikki yuz chiqadi: biri xursand
    (dam olaman), biri xafa (xayrlashdim), orasida «+». Ona qoʻlini koʻksiga qoʻyadi; bola qiziqib tinglaydi."""
    s = Sahna(13)
    ona, bola = _ih_odamlar(s)
    ona.qara(6, 2).kul(0, 99).gapir(4, 36, qadam=6, kalit=False).gapir(46, 80, qadam=6, kalit=False)
    kok = (8, -78)
    ona.qol('ong', kok, {0: 'dam', 40: 'dam', 46: kok, 88: kok, 94: 'dam', 100: 'dam'})
    bola.qara(-6, 2).qatlam('qosh_baland', (10, 40), kalit=False).kul(0, 10, 46, 100)
    bola.bosh(0, {0: 0, 80: 0, 83: 5, 86: 0, 89: 5, 92: 0, 100: 0})
    p1 = pufak(160, 50, 100, 52, dum=(-50, 40), ich=_mehmon_ketdi(s, 8, 36), style=s.mayin((2, 42), kalit=False))
    p2 = pufak(160, 50, 100, 52, dum=(-50, 40), ich=_ikki_yuz(s, 48, 62), style=s.mayin((44, 98)))
    return s.svg(_qh_xona() + soya(IH_OX, 52) + ona.chiz() + soya(IH_BX, 26) + bola.chiz() + p1 + p2)


@sahna('q_ikki_his', 2)
def q_ikki_his_2():
    """Ona soʻraydi: pufakda bolaning yuzi, ikki yuz va soʻroq — «Senda ham ikki his birga boʻlganmi?». Bola
    iyagini ushlab oʻylaydi, keyin esladi: koʻzlari ochilib, jilmayadi va barmogʻini koʻtaradi."""
    s = Sahna(12)
    ona, bola = _ih_odamlar(s)
    ona.qara(6, 2).kul(0, 99).gapir(6, 34, qadam=6, kalit=False)
    dam = bola.kaft_dam('ch')
    barmoq = (-32, -126)
    bola.qol('ch', barmoq, {0: dam, **_oyla(bola, 'ch', 42, 66, dam), 72: barmoq, 94: barmoq, 98: dam, 100: dam})
    bola.qara(-6, 2, {0: (-6, 2), 42: (-6, 2), 45: (-2, -6), 66: (-2, -6), 70: (-6, 2), 100: (-6, 2)})
    bola.qatlam('qosh_baland', (40, 66), kalit=False).kul(70, 100).qatlam('ogiz_ochiq', (70, 82), kalit=True)
    ich = (f'<g transform="translate(-62 0)">{bola_yuz(0.85)}</g>' + _ikki_yuz(s, 10, 18, r=11)
           + f'<g transform="translate(60 0)">{_sorov_belgi(0, 0, 1.0)}</g>')
    puf = pufak(160, 50, 168, 50, dum=(-56, 40), ich=ich, style=s.mayin((4, 98)))
    return s.svg(_qh_xona() + soya(IH_OX, 52) + ona.chiz() + soya(IH_BX, 26) + bola.chiz() + puf
                 + chaqna(s, [(IH_BX - 34, 92, 0.6), (IH_BX + 34, 96, 0.6)], 70, 84))


@sahna('q_ikki_his', 3)
def q_ikki_his_3():
    """Bola oʻz misolini aytadi: pufagida velosiped, keyin ikki yuz — xursand va qoʻrqqan. Ona ikkala hisni
    nomlab qaytaradi: uning pufagida xuddi shu ikki yuz birin-ketin chiqadi va bosh irgʻaydi."""
    s = Sahna(13)
    ona, bola = _ih_odamlar(s)
    bola.qara(-6, 2).kul(0, 99).gapir(4, 44, qadam=6, kalit=False)
    ona.qara(6, 2).kul(0, 99).gapir(54, 82, qadam=7, kalit=False)
    ona.bosh(0, {0: 0, 84: 0, 87: 5, 90: 0, 93: 5, 96: 0, 100: 0})
    ifoda = ('xursand', 'qorquv')
    bich = f'<g transform="translate(-50 0)"><g {s.pop(6, 98)}>{narsa("velosiped", 0, 0, 34)}</g></g>' + f'<g transform="translate(24 0)">{_ikki_yuz(s, 20, 32, ifoda, r=11)}</g>'
    bp = pufak(232, 46, 156, 50, dum=(4, 46), ich=bich, style=s.mayin((2, 98)))
    op = pufak(72, 44, 96, 46, dum=(12, 36), ich=_ikki_yuz(s, 56, 70, ifoda, r=12), style=s.mayin((52, 98)))
    return s.svg(_qh_xona() + soya(IH_OX, 52) + ona.chiz() + soya(IH_BX, 26) + bola.chiz() + bp + op
                 + chaqna(s, [(150, 96, 0.6)], 72, 86))


# ---------------- q_toxta_oyla: Toʻxta, oʻyla, qil ----------------
# Devorda uchta oq qogʻoz doira (svetofor ranglari emas, faqat shakl): kaft — «toʻxta», fikr buluti — «oʻyla»,
# strelka — «qil». Faol doira atrofida halqa. Stolda kubik minora; bola qurgan minora qulaydi.

TO_D = [(116, 25), (162, 25), (208, 25)]
TO_R = 16
TO_TY = 248                              # stol ustidagi kubiklar tagi
TO_K = 22                                # kubik oʻlchami
TO_RANG = [AQL, JAMIYAT, QALB, TANA]
TO_MINORA = [(188, TO_TY), (188, TO_TY - TO_K), (189, TO_TY - 2 * TO_K), (190, TO_TY - 3 * TO_K)]
TO_SOCH = [(146, 256, 90), (170, 262, -18), (222, 258, 14), (246, 254, 84)]       # qulagandan keyin (x, y, burchak)
TO_PIR = [(166, TO_TY), (190, TO_TY), (214, TO_TY), (190, TO_TY - TO_K)]          # piramida


def _to_kaft():
    return (f'<path d="M-6 9 Q-8 3 -7 -2 V-8 Q-7 -10.5 -5 -10.5 Q-3 -10.5 -3 -8 V-3 V-11 Q-3 -13.5 -1 -13.5 Q1 -13.5 1 -11 V-3 V-10 '
            f'Q1 -12.5 3 -12.5 Q5 -12.5 5 -10 V-2 V-6 Q5 -8 6.8 -8 Q8.6 -8 8.4 -5.5 V2 Q8 8 4 10 Z" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>')


def _to_bulut():
    return (f'<path d="M-9 5 Q-14 5 -13 0 Q-14 -6 -8 -6 Q-7 -12 -1 -11 Q4 -14 7 -9 Q13 -9 12 -3 Q15 3 9 5 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle cx="-7" cy="10" r="2.2" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.3"/><circle cx="-10" cy="14" r="1.3" fill="{SIYOH}"/>')


def _to_strelka():
    return f'<path d="M-10 0 H8 M2 -6 L9 0 L2 6" fill="none" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'


def _to_doiralar(s, faol, a=4, b=97):
    """Uch doira; faol (0, 1, 2) a..b oraligʻida halqa bilan ajratiladi va bir oz kattalashadi."""
    belgi = [_to_kaft(), _to_bulut(), _to_strelka()]
    nat = ''
    for i, (x, y) in enumerate(TO_D):
        st = ''
        if i == faol:
            st = s.harakat(T('scale(1.12)'), {0: T('scale(1)'), a: T('scale(1)'), a + 4: T('scale(1.18)'), a + 8: T('scale(1.12)'),
                                               b - 3: T('scale(1.12)'), b: T('scale(1)'), 100: T('scale(1)')})
        nat += (f'<g transform="translate({x} {y})"><g {st}><circle r="{TO_R}" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>{belgi[i]}</g></g>')
        if i == faol:
            nat += f'<circle cx="{x}" cy="{y}" r="{TO_R + 5}" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-dasharray="4 4" {s.mayin((a, b))}/>'
    return nat


def _to_fon():
    return f'<rect class="fon" x="-4" y="-4" width="{ENI + 8}" height="{TO_TY - 40}" fill="{AQL_FON}" opacity="0.35"/>'


def _kubikcha(rang, k=TO_K):
    """Kubik: (0, 0) — markazi (aylanish uchun)."""
    return f'<rect x="{-k / 2}" y="{-k / 2}" width="{k}" height="{k}" rx="4" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/><circle r="{k * 0.2:.1f}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.5"/>'


def _to_blok(s, i, kalit, yol, ayl=None, kalit_b=0):
    """i-kubik: yol {foiz: (x, tag_y)}, ayl {foiz: daraja}."""
    m = lambda P: (P[0], P[1] - TO_K / 2)
    ich = _kubikcha(TO_RANG[i])
    if ayl:
        ich = f'<g {s.bur(kalit_b, ayl)}>{ich}</g>'
    return f'<g {s.yur(m(kalit), {p: m(v) for p, v in yol.items()})}>{ich}</g>'


def _nafas(s, odam, vaqtlar, yon=1):
    """Nafas chiqarish: ogʻiz oldidan uchta mayin yoy."""
    x, y = odam.yuz_sahnada('ogiz')
    x += yon * 30
    nat = ''
    for t in vaqtlar:
        for j in range(2):
            d = f'M{x + yon * j * 8:.1f} {y - 4 + j * 4:.1f} q{yon * 6} -5 {yon * 12} 0 q{yon * 6} 5 {yon * 12} 0'
            nat += f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" opacity="0.6" {s.mayin((t + j * 2, t + j * 2 + 12), kalit=False, otish=3)}/>'
    return nat


@sahna('q_toxta_oyla', 1)
def q_toxta_oyla_1():
    """Muammo: bola minoraga toʻrtinchi kubikni qoʻyadi — minora chayqalib qulaydi. Bola xafa boʻladi. Ona kaftini
    koʻrsatadi, devordagi «toʻxta» doirasi (kaft) ajraladi. Ikkalasi koʻzini yumib chuqur nafas oladi, sekin
    chiqaradi — ikki marta; bolaning yuzi tinchlanadi."""
    s = Sahna(14)
    ona, bola = _st_odamlar(s)
    ust = (TO_MINORA[3][0], TO_MINORA[3][1] - 30)
    q = lambda P: (P[0], P[1] - TO_K / 2 - 2)
    _yol(bola, 'ch', 'dam', {0: q(ust), 6: q(TO_MINORA[3]), 9: q(TO_MINORA[3]), 13: 'dam', 100: 'dam'})
    bloklar = ''
    for i in range(4):
        P, (sx, sy, sa) = TO_MINORA[i], TO_SOCH[i]
        yol = {0: P, 10: P, 15: ((P[0] + sx) / 2, min(P[1], sy) - 10), 20: (sx, sy), 100: (sx, sy)}
        if i == 3:
            yol = {0: ust, 6: P, 10: P, 15: ((P[0] + sx) / 2, P[1] - 14), 20: (sx, sy), 100: (sx, sy)}
        ayl = {0: 0, 10: 0, 12: 4, 20: sa, 100: sa}
        bloklar += _to_blok(s, i, (sx, sy), yol, ayl, sa)
    bola.qara(-8, 8, {0: (-6, 8), 20: (-6, 8), 24: (-6, 2), 100: (-6, 2)})
    bola.qatlam('qosh_xafa', (20, 40), kalit=False).qatlam('ogiz_xafa', (20, 40), kalit=False).kul(0, 10, 84, 100)
    nafas = [(42, 54, 64), (66, 78, 84)]                 # (nafas olish boshi, chiqarish boshi, oxiri)
    for odam in (ona, bola):
        odam.qatlam('koz_yumuq', *[(a, b) for a, b, _ in nafas], kalit=False)
    bola.qism('tana', s.harakat(T('none'), {0: T('none'), **{k: v for a, b, c in nafas for k, v in ((a, T('none')), (b, T('translateY(-4px)')), (c, T('none')))}, 100: T('none')}))
    kaft = (34, -150)
    ona.qol('ong', kaft, {0: 'dam', 22: 'dam', 26: kaft, 38: kaft, 42: 'dam', 100: 'dam'})
    ona.qara(8, 4).kul(0, 99).gapir(24, 34, qadam=5, kalit=False)
    return s.svg(_to_fon() + _to_doiralar(s, 0, 24, 97) + ona.chiz() + bola.chiz(qolsiz=('ch',)) + _sy_stol() + bloklar + bola.qol_svg('ch')
                 + _nafas(s, bola, [b for a, b, c in nafas], 1) + _nafas(s, ona, [b for a, b, c in nafas], 1))


def _to_soch_belgi():
    """Pufak uchun: sochilgan kubiklar."""
    k = 12
    return ''.join(f'<g transform="translate({x} {y}) rotate({a})">{_kubikcha(r, k)}</g>'
                   for x, y, a, r in ((-12, 6, 20, AQL), (2, 8, -12, JAMIYAT), (14, 4, 40, QALB), (-2, -5, 70, TANA)))


def _to_minora_belgi():
    k = 11
    return ''.join(f'<g transform="translate(0 {12 - i * k})">{_kubikcha(TO_RANG[i], k)}</g>' for i in range(3))


def _to_piramida_belgi():
    k = 11
    return ''.join(f'<g transform="translate({x} {y})">{_kubikcha(r, k)}</g>'
                   for x, y, r in ((-11, 8, AQL), (0, 8, JAMIYAT), (11, 8, QALB), (0, -3, TANA)))


def _to_stol_soch():
    return ''.join(f'<g transform="translate({x} {y - TO_K / 2}) rotate({a})">{_kubikcha(TO_RANG[i])}</g>' for i, (x, y, a) in enumerate(TO_SOCH))


@sahna('q_toxta_oyla', 2)
def q_toxta_oyla_2():
    """«Oʻyla» doirasi (fikr buluti) ajraladi. Bola iyagini ushlab oʻylaydi: pufagida avval muammo — sochilgan
    kubiklar va xafa yuz; keyin ikki fikr: 1 — yana tik minora, 2 — keng tagli minora. Bola ikkinchisini
    tanlaydi (halqa), jilmayadi; ona bosh irgʻaydi."""
    s = Sahna(14)
    ona, bola = _st_odamlar(s)
    dam = _koz_ostida(bola, 'ch', ST_DAM['bola']['ch'])
    bola.qol('ch', dam, {0: dam, **_oyla(bola, 'ch', 8, 64, dam), 100: dam}, tomon='past')
    bola.qara(-6, 2, {0: (-6, 2), 8: (-6, 2), 11: (-2, -6), 64: (-2, -6), 67: (-6, 2), 100: (-6, 2)})
    bola.qatlam('qosh_baland', (30, 64), kalit=False).kul(70, 100).gapir(70, 80, qadam=5, kalit=False)
    ona.qara(8, 4).kul(0, 99).bosh(0, {0: 0, 80: 0, 83: 5, 86: 0, 89: 5, 92: 0, 100: 0})
    p1 = pufak(266, 70, 108, 48, dum=(-24, 40), ich=_gap(f'<g {s.pop(6, 34)}>{_to_soch_belgi()}</g>', f'<g {s.pop(14, 34)}>{_yuz_doira("xafa", 13)}</g>', oraliq=44),
               style=s.mayin((4, 36), kalit=False))
    fikr = lambda son, belgi, t: (f'<g {s.pop(t, 98)}><g transform="translate(0 4)">{belgi}</g>'
                                  f'<g transform="translate(16 -12)">{_raqam(son, 0, 0, 10, eni=2)}</g></g>')
    ich2 = _gap(fikr(1, _to_minora_belgi(), 40), fikr(2, _to_piramida_belgi(), 52), oraliq=50)
    tanla = f'<circle cx="{266 + 25}" cy="72" r="22" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-dasharray="4 4" {s.mayin((68, 98))}/>'
    p2 = pufak(266, 70, 108, 52, dum=(-24, 42), ich=ich2, style=s.mayin((38, 98)))
    return s.svg(_to_fon() + _to_doiralar(s, 1) + ona.chiz() + bola.chiz() + _sy_stol() + _to_stol_soch() + p1 + p2 + tanla
                 + chaqna(s, [(312, 50, 0.6)], 70, 84))


def _tasdiq_oq(k=1.0):
    """Ha, ishladi: oq doirada belgi (rangsiz — svetofor emas)."""
    return (f'<g transform="scale({k})"><circle r="9" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-4.2 0.2 L-1.2 3.4 L4.4 -3.2" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


@sahna('q_toxta_oyla', 3)
def q_toxta_oyla_3():
    """«Qil» doirasi (strelka) ajraladi. Bola fikrini sinaydi: sochilgan kubiklardan keng tagli minora quradi —
    pastga uchta, ustiga bitta. Ona soʻraydi (pufakda minora va soʻroq): «Ishladimi?» Bola bosh irgʻaydi va
    jilmayadi; pufagida belgi."""
    s = Sahna(14)
    ona, bola = _st_odamlar(s)
    q = lambda P: (P[0], P[1] - TO_K / 2 - 2)
    R = 'dam'
    yol = {0: R}
    bloklar = ''
    for i, j in enumerate((0, 1, 2, 3)):
        t0 = 4 + i * 13
        A, B = TO_SOCH[j], TO_PIR[i]
        yol.update({t0: q(A), t0 + 3: q(A), t0 + 9: q(B), t0 + 11: q(B)})
        bloklar += _to_blok(s, j, B, {0: A[:2], t0 + 3: A[:2], t0 + 9: B, 100: B}, {0: A[2], t0 + 3: A[2], t0 + 9: 0, 100: 0}, 0)
    yol.update({58: R, 100: R})
    _yol(bola, 'ong', R, yol)
    bola.qara(-6, 8, {0: (-6, 8), 56: (-6, 8), 62: (-6, 2), 100: (-6, 2)}).kul(0, 99)
    bola.bosh(0, {0: 0, 76: 0, 79: 5, 82: 0, 85: 5, 88: 0, 100: 0})
    ona.qara(8, 6).kul(0, 99).gapir(60, 70, qadam=5, kalit=False)
    op = pufak(150, 76, 78, 46, dum=(-30, 30), ich=_gap(_to_piramida_belgi(), _sorov_belgi(0, 0, 1.0), oraliq=32), style=s.mayin((58, 98)))
    bp = pufak(272, 70, 52, 44, dum=(-14, 38), ich=_tasdiq_oq(1.3), style=s.mayin((76, 98)))
    return s.svg(_to_fon() + _to_doiralar(s, 2) + ona.chiz() + bola.chiz(qolsiz=('ong',)) + _sy_stol() + bloklar + bola.qol_svg('ong') + op + bp
                 + chaqna(s, [(TO_PIR[3][0], TO_PIR[3][1] - 32, 0.6)], 56, 70))


# ---------------- t_kuch: Kuch daqiqasi ----------------
# Xonada gilamcha, oʻngda devor. Ona tizzada (chapda) sanaydi: pufakda raqamlar. Yotib bajariladigan mashqlarda
# bola butun tanasi bilan ogʻadi (yon tomondan koʻrinish oʻrniga soddalashtirilgan).

KU_DEVOR = 292
KU_OX = 56


def _ku_xona(devor=True):
    nat = f'<rect x="-4" y="{YER - 6}" width="{ENI + 8}" height="{BOYI - YER + 10}" fill="{QALB_FON}"/><path d="M-4 {YER - 6} H{ENI + 4}" stroke="{SIYOH}" stroke-width="2" opacity="0.3"/>'
    if devor:
        nat += (f'<rect x="{KU_DEVOR}" y="30" width="{ENI - KU_DEVOR + 4}" height="{YER - 30}" fill="{MUHIT_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
                + ''.join(f'<path d="M{KU_DEVOR} {y} H{ENI}" stroke="{SIYOH}" stroke-width="1.4" opacity="0.25"/>' for y in range(60, YER, 30)))
    return nat


def _sanoq(s, vaqtlar, x, y, oxirgi_kalit=True, eni=46, boyi=42, dum=(-18, 36), h=22):
    """Ona sanaydi: pufakda raqamlar birin-ketin (har biri keyingisigacha)."""
    ich = ''
    for i, t in enumerate(vaqtlar):
        b = vaqtlar[i + 1] if i + 1 < len(vaqtlar) else 98
        ich += f'<g {s.korin((t, b), kalit=(oxirgi_kalit and i == len(vaqtlar) - 1))}>{_raqam(i + 1, 0, 0, h if i < 9 else h - 3, eni=3)}</g>'
    return pufak(x, y, eni, boyi, dum=dum, ich=ich, style=s.mayin((vaqtlar[0] - 2, 98)))


def _butun_ogma(s, odam, kalit, kadr, piv=(0, 0)):
    odam.qism('butun', s.bur(kalit, kadr, nuqta=piv))


def _ogma_mahalliy(P, odam, th, piv=(0, 0)):
    """Sahna nuqtasi -> butun tanasi `th` darajaga (piv atrofida) ogʻgan qahramon ichidagi nuqta."""
    lx, ly = (P[0] - odam.x) / odam.k, (P[1] - odam.y) / odam.k
    return _aylan(lx, ly, piv, -th)


@sahna('t_kuch', 1)
def t_kuch_1():
    """Devorga tayanib qoʻl bukish: bola devorga qarab qiya turadi, kaftlari devorda. Tirsaklarini bukib devorga
    yaqinlashadi va itarib qaytadi — 5 marta. Ona tizzada har birini sanaydi: pufakda 1 dan 5 gacha."""
    s = Sahna(12)
    BX, k = 216, 1.0
    bola = _bola(s, BX, k=k).qara(6, 2).kul(0, 99)
    H = (KU_DEVOR - 5, YER - 84)
    vaqt = [10 + 17 * i for i in range(5)]
    A, B = 12, 24                            # toʻgʻri qoʻl va bukilgan qoʻl burchagi
    kad = {0: A}
    for t in vaqt:
        kad.update({t - 4: A, t + 2: B, t + 8: A})
    kad[100] = A
    _butun_ogma(s, bola, A, kad)
    for yon, dy in (('ong', -4), ('ch', 6)):
        P = (H[0], H[1] + dy)
        yol = {p: _yetkaz(bola, yon, _ogma_mahalliy(P, bola, v)) for p, v in kad.items()}
        bola.qol(yon, _yetkaz(bola, yon, _ogma_mahalliy(P, bola, A)), yol, tomon='ichki')
    ona = Ona(s, KU_OX, k=0.95).qara(6, 0).kul(0, 99)
    for t in vaqt:
        ona.gapir(t, t + 6, qadam=6, kalit=False)
    return s.svg(_ku_xona() + soya(KU_OX, 50) + ona.chiz() + soya(BX + 20, 30) + bola.chiz()
                 + _sanoq(s, [t + 2 for t in vaqt], 118, 70))


def _ku_ayiq(s, X0, X1, a, b, ko, th=115, bel_h=54, k=0.82, qadam=4):
    """Ayiqdek yurish (yondan): kaft va tovonlarga tayanib, bel tepada — «Λ» shakl. Bolaning tanasi bel atrofida
    ogʻadi, oyoqlari alohida chiziladi. a..b da X0 dan X1 ga yuradi; qoʻl va oyoqlar navbat bilan qadam tashlaydi."""
    y0 = YER - bel_h + 46 * k
    bola = _bola(s, 0, y=y0, k=k).qara(4, 8).kul(0, 99)
    bel = (0, -46)
    bola.qism('tana', s.harakat(T(f'rotate({th}deg)'), nuqta=bel))
    bola.qism('oyoq_ch', 'style="opacity:0"').qism('oyoq_ong', 'style="opacity:0"')
    d = (b - a) / qadam
    yer_y = (YER - 3 - y0) / k
    for j, yon in enumerate(('ch', 'ong')):
        yx, yy = _aylan(*bola.yelka(yon), bel, th)
        g0 = yx + 4
        yol = {0: (g0, yer_y)}
        for i in range(qadam):
            t = a + d * i
            yol[t] = (g0, yer_y)
            if (i + j) % 2 == 0:
                yol[t + d * 0.5] = (g0 + 8, yer_y - 8)
                yol[t + d] = (g0, yer_y)
        yol[100] = (g0, yer_y)
        f = lambda v: _yetkaz(bola, yon, _tana_ichida(v, th, 0))
        bola.qol(yon, f((g0, yer_y)), {p: f(v) for p, v in sorted(yol.items())}, tomon='ichki')
    hip = (0, YER - bel_h)
    oyoq = ''
    for j, fx in enumerate((-36, -26)):
        F = {0: (fx, YER - 4)}
        for i in range(qadam):
            t = a + d * i
            F[t] = (fx, YER - 4)
            if (i + j) % 2 == 1:
                F[t + d * 0.5] = (fx + 8, YER - 10)
                F[t + d] = (fx, YER - 4)
        F[100] = (fx, YER - 4)
        L = math.hypot(fx, YER - 4 - hip[1])
        ang = lambda v: math.degrees(math.atan2(v[0] - hip[0], -(v[1] - hip[1])))
        bur = s.bur(ang(F[0]) - 180, {p: ang(v) - 180 for p, v in sorted(F.items())}, nuqta=hip)
        uz = math.hypot(*(F[0][0] - hip[0], F[0][1] - hip[1]))
        ich = (kapsula(0, hip[1], 0, hip[1] + uz, 8.6 * k, TERI)
               + f'<rect x="-5" y="{hip[1] + uz - 12:.1f}" width="10" height="5.5" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
               + f'<path d="M-5 {hip[1] + uz - 5:.1f} Q-6 {hip[1] + uz + 2:.1f} -1 {hip[1] + uz + 2:.1f} L9 {hip[1] + uz + 2:.1f} Q11 {hip[1] + uz - 2:.1f} 6 {hip[1] + uz - 6:.1f} Z" '
                 f'fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>')
        oyoq += f'<g {bur}>{ich}</g>'
    yur = s.sur((X1, 0), {0: (X0, 0), a: (X0, 0), b: (X1, 0), 100: (X1, 0)}, ease='linear')
    return f'<g {s.korin(ko, kalit=False)}><g {yur}>{soya(-10, 40, 5)}{oyoq}{bola.chiz()}</g></g>'


def _ku_baqa(s, X0, vaqtlar, dx=26, ko=(0, 100), kalit_sakra=False):
    """Baqadek sakrash: choʻkkalab (tizzalar yonga), qoʻllar oldinda; sakraganda qoʻllar tepada, oyoqlar toʻgʻri.
    vaqtlar — har sakrash boshi (dav. 8 %)."""
    bola = _TizzaliOgil(s, 0, k=OY_BK + 0.1).qara(0, 6).kul(0, 99)
    CH = 16                                          # choʻkkalash chuqurligi (mahalliy)
    chok = {'ch': (-18, -CH), 'ong': (18, -CH)}
    tik = {'ch': bola.tovon_dam('ch'), 'ong': bola.tovon_dam('ong')}
    qol_ch = {'ch': (-8, -54), 'ong': (8, -54)}
    qol_tepa = {'ch': (-30, -128), 'ong': (30, -128)}
    tana = {0: T(f'translate(0px,{CH}px)')}
    yur = {0: (X0, 0)}
    oy = {y: {0: chok[y]} for y in ('ch', 'ong')}
    qo = {y: {0: qol_ch[y]} for y in ('ch', 'ong')}
    for i, t in enumerate(vaqtlar):
        tana.update({t: T(f'translate(0px,{CH}px)'), t + 4: T('translate(0px,-22px)'), t + 8: T(f'translate(0px,{CH}px)')})
        yur.update({t: (X0 + dx * i, 0), t + 8: (X0 + dx * (i + 1), 0)})
        for y in ('ch', 'ong'):
            oy[y].update({t: chok[y], t + 2.5: tik[y], t + 5.5: tik[y], t + 8: chok[y]})
            qo[y].update({t: qol_ch[y], t + 3: qol_tepa[y], t + 5: qol_tepa[y], t + 8: qol_ch[y]})
    tana[100] = tana[max(tana)]
    yur[100] = yur[max(yur)]
    bola.qism('butun', s.harakat(T(f'translate(0px,{CH}px)'), tana))
    for y in ('ch', 'ong'):
        oy[y][100] = chok[y]
        qo[y][100] = qol_ch[y]
        bola.oyoq(y, chok[y], dict(sorted(oy[y].items())), tomon='tashqi')
        bola.qol(y, qol_ch[y], dict(sorted(qo[y].items())))
    return f'<g {s.korin(ko)}><g {s.sur(yur[100], yur, ease="ease-in-out")}>{soya(0, 26, 5)}{bola.chiz()}</g></g>'


@sahna('t_kuch', 2)
def t_kuch_2():
    """Avval ayiqdek yurish: bola qoʻl va oyoqlariga tayanib, qoʻllarini navbat bilan oldinga qoʻyib yuradi (onaning
    pufagida ayiqcha). Soʻng baqadek sakrash: choʻkkalab, qoʻllarini koʻtarib oldinga sakraydi — 5 marta;
    ona sanaydi."""
    s = Sahna(14)
    ayiq_ = _ku_ayiq(s, 146, 196, 4, 42, (0, 46))
    vaqt = [50 + 9 * i for i in range(5)]
    baqa = _ku_baqa(s, 190, vaqt, dx=20, ko=(46, 99.98))
    ona = Ona(s, KU_OX, k=0.95).qara(6, 0).kul(0, 99).gapir(2, 10, qadam=4, kalit=False)
    for t in vaqt:
        ona.gapir(t + 8, t + 12, qadam=4, kalit=False)
    p1 = pufak(118, 70, 52, 46, dum=(-18, 36), ich=ayiq(0, 2, 36), style=s.mayin((2, 44), kalit=False))
    return s.svg(_ku_xona(devor=False) + soya(KU_OX, 50) + ona.chiz() + ayiq_ + baqa + p1
                 + _sanoq(s, [t + 8 for t in vaqt], 118, 70))


def _oyoq_yetkaz(odam, yon, v, ulush=0.97):
    S = odam.son(yon)
    dx, dy = v[0] - S[0], v[1] - S[1]
    d = math.hypot(dx, dy)
    m = (odam.O1 + odam.O2) * ulush
    return v if d <= m else (S[0] + dx * m / d, S[1] + dy * m / d)


def _takror(k=1.0):
    """Yana bir marta: aylana strelka, ichida 2."""
    return (f'<g transform="scale({k})"><path d="M10 -9 A13 13 0 1 0 13 3" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M4 -12 L11 -9.5 L9.5 -2.5" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            + _raqam(2, 0, 0, 12, eni=2.4) + '</g>')


@sahna('t_kuch', 3)
def t_kuch_3():
    """Tizzada taxta: bola tizzalari va kaftlariga tayanib, tanasini tekis tutadi. Ona 1 dan 10 gacha sanaydi
    (pufakda raqamlar). Soʻng bola turib, qoʻllarini silkitadi; ona pufagida «yana bir marta» belgisi."""
    s = Sahna(14)
    BX, th = 150, 60
    piv = (0, -22)
    K = OY_BK + 0.1
    bola = _TizzaliOgil(s, BX, y=YER + 6 * K, k=K).qara(4, 8).kul(0, 99)         # tizzalar yerga yaqin
    yer = -6 * K
    nafas = {0: T(f'rotate({th}deg)'), 100: T(f'rotate({th}deg)')}
    for i in range(5):
        t = 4 + 13 * i
        nafas.update({t: T(f'rotate({th}deg)'), t + 6: T(f'rotate({th - 1.5}deg)'), t + 12: T(f'rotate({th}deg)')})
    bola.qism('butun', s.harakat(T(f'rotate({th}deg)'), nafas, nuqta=piv))
    L = lambda q: _aylan(q[0] / bola.k, q[1] / bola.k, piv, -th)
    for yon in ('ch', 'ong'):
        bola.oyoq(yon, _oyoq_yetkaz(bola, yon, L((-20 * K, yer - 3))), tomon='tashqi')
    for yon, gx in zip(('ch', 'ong'), (64, 76)):
        bola.qol(yon, _yetkaz(bola, yon, L((gx * K, yer - 4))), tomon='ichki')
    taxta = f'<g {s.korin((0, 72))}>{soya(BX + 30, 50, 5)}{bola.chiz()}</g>'
    tik = _bola(s, BX + 40, k=OY_BK + 0.1).qara(-2, 2).kul(0, 99)
    for j, yon in enumerate(('ch', 'ong')):
        z = 2 * j - 1
        tepa = (z * 34, -122)
        tik.qol(yon, tepa, {0: 'dam', 74: 'dam', 78: tepa, 82: (z * 28, -128), 86: tepa, 90: (z * 28, -128), 94: tepa, 100: tepa})
    turdi = f'<g {s.korin((72, 99.98), kalit=False)}>{soya(BX + 40, 26, 5)}{tik.chiz()}</g>'
    ona = Ona(s, KU_OX, k=0.95).qara(6, 0).kul(0, 99)
    vaqt = [4 + 6.6 * i for i in range(10)]
    for t in vaqt:
        ona.gapir(t, t + 3, qadam=3, kalit=False)
    ona.gapir(76, 84, qadam=4, kalit=False)
    sanoq = _sanoq(s, vaqt, 118, 70)
    sanoq = f'<g {s.korin((0, 74))}>{sanoq}</g>'
    takror = pufak(118, 70, 52, 46, dum=(-18, 36), ich=_takror(1.1), style=s.mayin((74, 98), kalit=False))
    return s.svg(_ku_xona(devor=False) + soya(KU_OX, 50) + ona.chiz() + taxta + turdi + sanoq + takror
                 + chaqna(s, [(BX + 10, 140, 0.6), (BX + 70, 136, 0.6)], 76, 92))
