"""10-guruh: tadqiqotdan qoʻshilgan 3–6 oylik oʻyinlar: a_qolcha, t_atrof, a_ovoz, a_mato, t_tizza,
t_chomil. Bu yoshdagi chaqaloq hali oʻzi oʻtirmaydi: u yotgan, qorni bilan, tizzada yoki qoʻlda."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y00_03 import _kafti, _vanna


def _ushlab(s, bola, nuqtalar, burchak, kalit=None):
    """Chaqaloq qoʻli yoki oyogʻini ushlagan ona kafti (yaqin koʻrinishda, kadr chetidan).
    nuqtalar: {foiz: bola nuqtasi yoki sahna nuqtasi ('s', x, y)}; burchak — bilak burchagi."""
    def f(v):
        if v[0] == 's':
            return (v[1], v[2], burchak)
        x, y = bola.sahnaga(*v)
        return (x, y, burchak)
    yol = {p: f(v) for p, v in nuqtalar.items()}
    return _kafti(s, f(kalit) if kalit else yol[0], yol, '')


# ---------------- a_qolcha: Qoʻlcha-oyoqcha ----------------

@sahna('a_qolcha', 1)
def a_qolcha_1():
    """Yaqindan: ona qoʻllari chaqaloq kaftlarini yuzi oldida birlashtiradi; chaqaloq qoʻllariga qaraydi.
    Keyin bir qoʻl oyogʻini sekin koʻtarib koʻrsatadi; chaqaloq oyogʻiga qaraydi."""
    s = Sahna(7.2)
    bola, fon = yaqin(s, kiyim='tagliq')
    birga = {'ch': (-6.5, -58), 'ong': (6.5, -58)}
    for yon in ('ch', 'ong'):
        d = bola.kaft_dam(yon)
        bola.qol(yon, birga[yon], {0: d, 10: d, 26: birga[yon], 50: birga[yon], 58: d, 100: d})
    tov = bola.tovon_dam('ch')
    kot = (-19, -25)
    bola.oyoq('ch', kot, {0: tov, 64: tov, 76: kot, 90: kot, 98: tov, 100: tov})
    # ona kafti bilakdan ushlaydi: chaqaloq kafti ochiq koʻrinadi
    bil = lambda v, z: (v[0] + z * 5, v[1] + 8)
    chet_ch, chet_ong, chet_yon = ('s', 20, 330), ('s', 310, 330), ('s', -40, 262)
    tov_ush, kot_ush = (tov[0] - 8, tov[1] + 2), (kot[0] - 8, kot[1] + 5)
    qch = _ushlab(s, bola, {0: chet_ch, 6: chet_ch, 10: bil(bola.kaft_dam('ch'), -1), 26: bil(birga['ch'], -1), 48: bil(birga['ch'], -1),
                            56: chet_ch, 100: chet_ch}, 34, kalit=bil(birga['ch'], -1))
    qong = _ushlab(s, bola, {0: chet_ong, 6: chet_ong, 10: bil(bola.kaft_dam('ong'), 1), 26: bil(birga['ong'], 1), 48: bil(birga['ong'], 1),
                             56: chet_ong, 100: chet_ong}, -34, kalit=bil(birga['ong'], 1))
    qyon = _ushlab(s, bola, {0: chet_yon, 58: chet_yon, 66: tov_ush, 76: kot_ush, 90: kot_ush, 97: tov_ush, 100: chet_yon}, 64)
    bola.qara(0, 2.5, {0: (0, 0), 20: (0, 0), 28: (0, 2.5), 52: (0, 2.5), 60: (-1, 0), 72: (-1.5, 4), 94: (-1.5, 4), 100: (0, 0)})
    bola.kul(32, 50).kul(78, 94, kalit=False).qatlam('qosh_baland', (26, 34), (72, 80), kalit=False).qis(14, 62)
    return s.svg(fon + bola.chiz() + qch + qong + qyon
                 + chaqna(s, [(198, 92, 0.8), (130, 98, 0.6)], 28, 48, kalit=True))


QO_EGIL = 22


def _qolcha_polda(s):
    """Ona tizzada, chaqaloq yonida chalqancha (oyoqlari onaga yaqin)."""
    ona, bola = polda(s, kiyim='tagliq', bosh='ong', egil=QO_EGIL, bola_x=134, bk=1.05)
    return ona, bola


def _opich(s, nishon, a, b, kalit=False):
    """Oʻpich: ona labini choʻchchaytirgandan keyin chaqaloq qoʻli yoki oyogʻi ustida yurakcha paydo boʻlib, suzib ketadi."""
    return yurak(nishon[0] + 4, nishon[1] - 12, 0.8, s.suz(a, b, dx=6, dy=-18, kalit=kalit))


@sahna('a_qolcha', 2)
def a_qolcha_2():
    """Ona chaqaloq oyogʻini koʻtarib «Bu — oyoqcha!» deydi va oʻpadi (lablaridan yurakcha uchadi); keyin qoʻlini
    koʻtarib nomlaydi va oʻpadi. Chaqaloq qaraydi, kuladi."""
    s = Sahna(8.4)
    ona, bola = _qolcha_polda(s)
    tov = bola.tovon_dam('ch')
    kot_s = (bola.x + 12, 216)
    kot = bola.mahalliy(*kot_s)
    bola.oyoq('ch', kot, {0: tov, 6: tov, 18: kot, 54: kot, 62: tov, 100: tov})
    kaft = bola.kaft_dam('ch')
    qkot = (-34, -50)
    bola.qol('ch', kaft, {0: kaft, 64: kaft, 72: qkot, 92: qkot, 98: kaft, 100: kaft})
    ona._egil = QO_EGIL
    ush = lambda v: bola.sahnaga(v[0] - 3, v[1] + 9)          # tovon ostidan, boldirdan
    ushq = lambda v: bola.sahnaga(v[0] + 2, v[1] + 9)         # bilakdan
    ona.qol('ong', ush(kot), {0: 'dam', 6: ush(tov), 18: ush(kot), 54: ush(kot), 62: ush(tov), 64: ushq(kaft), 72: ushq(qkot),
                              92: ushq(qkot), 98: 'dam', 100: 'dam'}, tomon='past', sahnada=True)
    ona._egil = 0
    ona.qara(4, 4).gapir(20, 38, qadam=8).gapir(72, 82, qadam=8, kalit=False).qatlam('ogiz_o', (40, 52), (84, 94), kalit=False).kul(54, 70, kalit=False)
    ona.bosh(10, {0: 0, 36: 0, 42: 10, 54: 10, 60: 0, 80: 0, 85: 10, 94: 10, 100: 0})
    bola.qara(0, 3.5, {0: (0, 0), 14: (0, 0), 22: (0, 3.5), 56: (0, 3.5), 62: (-3, 2), 96: (-3, 2), 100: (0, 0)})
    bola.kul(44, 60).kul(86, 98, kalit=False).qis(30, 76)
    oyoq_s = bola.sahnaga(*kot)
    qol_s = bola.sahnaga(*qkot)
    opich = _opich(s, oyoq_s, 46, 64) + _opich(s, qol_s, 88, 100)
    return s.svg(polda_chiz(ona, bola, rang=AQL_FON, qolsiz=('ong',), ustida=ona.qol_svg('ong'))
                 + gap(ona, 1, k=0.9, style=s.mayin((20, 40)), past=0.75) + gap(ona, 1, k=0.9, style=s.mayin((72, 84), kalit=False), past=0.75) + opich)


@sahna('a_qolcha', 3)
def a_qolcha_3():
    """Ona toʻxtab kutadi (uch nuqta); chaqaloq oyogʻini koʻtarib unga qaraydi, ikki qoʻli bilan ushlaydi —
    ona kuladi."""
    s = Sahna(7.2)
    ona, bola = polda(s, kiyim='tagliq', bola_x=266, bk=1.15)
    ona.egil(6).qara(4, 3.5).qis(20).kul(62, 96)
    tepish(bola, sekin=True)
    tov = bola.tovon_dam('ong')
    kot = (13, -42)
    bola.oyoq('ong', kot, {0: tov, 30: tov, 44: kot, 92: kot, 98: tov, 100: tov})
    ush = {'ch': (5, -46), 'ong': (17, -45)}
    for yon in ('ch', 'ong'):
        d = bola.kaft_dam(yon)
        bola.qol(yon, ush[yon], {0: d, 44: d, 56: ush[yon], 92: ush[yon], 98: d, 100: d})
    bola.qara(0, 3.5, {0: (0, -2), 30: (0, -2), 40: (0, 3.5), 94: (0, 3.5), 100: (0, -2)})
    bola.qatlam('qosh_baland', (40, 56), kalit=False).kul(60, 92).qis(16)
    ox, oy = ona.yuz_sahnada('tepa')
    return s.svg(polda_chiz(ona, bola, rang=AQL_FON) + kutish(s, ox + 30, oy - 6, 6, 44)
                 + chaqna(s, [(262, 190, 0.8), (312, 202, 0.7)], 58, 88, kalit=True))


# ---------------- t_atrof: Atrofdagi oʻyinchoqlar ----------------

def _qoshiq(x, y, burchak=0, k=1.0, style=''):
    """Yogʻoch qoshiq: (x, y) — oʻrtasi; burchak 0 — choʻmichi tepada."""
    sw = KONTUR / k
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k})"><g {style}>'
            f'<rect x="-4" y="-4" width="8" height="34" rx="4" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<ellipse cx="0" cy="-15" rx="10" ry="13" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<ellipse cx="0" cy="-15" rx="5.5" ry="8" fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="{1.6 / k:.2f}"/>'
            f'<path d="M0 6 V24" stroke="{TOPCHA}" stroke-width="{1.6 / k:.2f}" stroke-linecap="round" opacity="0.5"/></g></g>')


def _kosa(x, y, k=1.0, rang=KUBIK, style=''):
    """Plastik kosa (oldidan): (x, y) — markazi."""
    sw = KONTUR / k
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})"><g {style}>'
            f'<path d="M-19 -6 H19 Q19 14 0 14 Q-19 14 -19 -6 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-6" rx="19" ry="5.5" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<path d="M-11 4 Q0 9 11 4" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/></g></g>')


AT_M = (165, 168)                     # chaqaloq qorni (aylanish markazi)
AT_JOY = {'qoshiq': (62, 150), 'top': (165, 56), 'kosa': (268, 150)}
AT_CHIZ = {'qoshiq': lambda x, y: _qoshiq(x, y, -70), 'top': lambda x, y: top(x, y, 15),
           'kosa': lambda x, y: _kosa(x, y)}
AT_QOL = {'qoshiq': ((-40, 152), 90), 'top': ((165, -40), 180), 'kosa': ((370, 152), -90)}


def _atrof_bola(s):
    """Tepadan: chaqaloq qorni bilan yotibdi, boshini koʻtargan, bilaklari oldinda yerda."""
    bola = Chaqaloq(s, 165, 214, k=1.0, holat='tik', orqa_tana=True)
    bola.qol('ch', (-27, -80), tomon='past').qol('ong', (27, -80), tomon='past')
    return bola


def _atrof_fon():
    return gilam(165, 150, 304, 254, MUHIT_FON)


def _aylana(style=''):
    """Nuqtali aylana: oʻyinchoqlar qoʻl yetmaydigan masofada, atrofida."""
    return (f'<g {style}><ellipse cx="{AT_M[0]}" cy="{AT_M[1] - 16}" rx="103" ry="96" fill="none" stroke="{SIYOH}" stroke-width="2.4" '
            f'stroke-dasharray="2 8" stroke-linecap="round" opacity="0.45"/></g>')


@sahna('t_atrof', 1)
def t_atrof_1():
    """Ona chaqaloqni poldagi toʻshakka qorni bilan yotqizadi; chaqaloq boshini koʻtaradi, ona yonida qoladi."""
    s = Sahna(5.4)
    ona = Ona(s, 96, k=1.08).qara(4, 3)
    bola = Chaqaloq(s, 200, YER - 9, k=1.2, holat='qorinda').qara(-3, 0)
    tep = 26
    bola.qism('butun', s.sur((0, 0), {0: (0, -tep), 10: (0, -tep), 40: (0, 0), 100: (0, 0)}))
    eg = 26
    ona.egil(eg, {0: eg, 48: eg, 62: 6, 100: 6})
    orqa = bola.sahnaga(-24, -18)
    ona._egil = eg
    tepa = (orqa[0], orqa[1] - tep * bola.k)
    ona.qol('ong', orqa, {0: tepa, 10: tepa, 40: orqa, 48: orqa, 62: 'dam', 100: 'dam'}, tomon='past', sahnada=True)
    ona._egil = 0
    ona.kul(64, 100).qis(84)
    bola.bosh(-4, {0: 4, 56: 4, 70: -4, 100: -4}).kul(76, 98).qis(30)
    yer = top(300, YER - 15, 13) + _qoshiq(262, YER - 8, -90, k=0.85)
    return s.svg(soya(96, 58) + toshak(214, 190, rang=MUHIT_FON) + yer + ona.chiz(qolsiz=('ong',)) + bola.chiz() + ona.qol_svg('ong')
                 + chaqna(s, [(238, 150, 0.8)], 70, 94))


def _qoyish(s, nom, a, b):
    """Ona qoʻli narsani kadr chetidan olib kelib, joyiga qoʻyadi (a..b). Qaytaradi: (qoʻl, yerdagi narsa)."""
    (cx, cy), burchak = AT_QOL[nom]
    jx, jy = AT_JOY[nom]
    z = math.radians(burchak)
    # kaft narsadan 22px qoʻl tomonda
    kx, ky = jx - 22 * math.sin(z), jy + 22 * math.cos(z)
    chet, joy = (cx, cy, burchak), (kx, ky, burchak)
    yol = {0: chet, a: chet, a + (b - a) * 0.5: joy, a + (b - a) * 0.6: joy, b: chet, 100: chet}
    ich = f'<g {s.korin((0, a + (b - a) * 0.55), kalit=False)}>{AT_CHIZ[nom](0, -22)}</g>'
    yerda = f'<g {s.korin((a + (b - a) * 0.55, 100))}>{AT_CHIZ[nom](jx, jy)}</g>'
    return _kafti(s, chet, yol, ich), yerda


@sahna('t_atrof', 2)
def t_atrof_2():
    """Tepadan: ona qoʻli qoshiq, toʻp va kosani chaqaloq atrofiga, qoʻli yetmaydigan joyga birma-bir qoʻyadi;
    chaqaloq har biriga qaraydi. Oxirida nuqtali aylana."""
    s = Sahna(7.2)
    bola = _atrof_bola(s)
    qollar, yerda = '', ''
    for nom, a, b in (('qoshiq', 4, 26), ('top', 30, 52), ('kosa', 56, 78)):
        q, y = _qoyish(s, nom, a, b)
        qollar += q
        yerda += y
    nig = {'qoshiq': (-4, 1), 'top': (0, -3), 'kosa': (4, 1)}
    bola.qara(0, -2, {0: (0, 0), 10: (0, 0), 16: nig['qoshiq'], 30: nig['qoshiq'], 40: nig['top'], 56: nig['top'], 66: nig['kosa'],
                      80: nig['kosa'], 88: (0, -2), 100: (0, -2)})
    bola.bosh(0, {0: 0, 12: 0, 18: -8, 32: -8, 40: 0, 58: 0, 66: 8, 80: 8, 88: 0, 100: 0})
    bola.kul(18, 26).kul(44, 52).kul(70, 78).qis(36, 92)
    return s.svg(_atrof_fon() + _aylana(s.mayin((80, 100))) + yerda + bola.chiz() + qollar)


@sahna('t_atrof', 3)
def t_atrof_3():
    """Chaqaloq kosa tomonga burilib choʻziladi: ikki marta urinadi. Keyin ona qoʻli kosani uning qoʻliga
    beradi va maqtaydi (ovoz, yurak). Kalit — choʻzilib burilgan."""
    s = Sahna(7.2)
    bola = _atrof_bola(s)
    bur = 24
    aylan = s.bur(bur, {0: 0, 8: 0, 22: bur, 100: bur}, nuqta=AT_M)
    dam, choz, yarim = (27, -80), (39, -83), (31, -78)
    bola.qol('ong', choz, {0: dam, 14: dam, 28: choz, 36: yarim, 44: choz, 54: yarim, 64: choz, 92: choz, 100: dam})
    bola.qara(3, -3).bosh(6).qatlam('qosh_baland', (24, 34), (42, 52), kalit=False).kul(68, 94, kalit=False).qis(56)
    # kosa: avval yerda, keyin ona qoʻli uni chaqaloq qoʻliga suradi
    jx, jy = AT_JOY['kosa']
    yetdi = bola.sahnaga(*choz)
    r = math.radians(bur)
    qol_y = (AT_M[0] + (yetdi[0] - AT_M[0]) * math.cos(r) - (yetdi[1] - AT_M[1]) * math.sin(r),
             AT_M[1] + (yetdi[0] - AT_M[0]) * math.sin(r) + (yetdi[1] - AT_M[1]) * math.cos(r))
    kos_yol = {0: (jx, jy), 56: (jx, jy), 68: (qol_y[0] + 10, qol_y[1] + 2), 92: (qol_y[0] + 10, qol_y[1] + 2), 100: (jx, jy)}
    kosa = f'<g {s.yur((jx, jy), kos_yol)}>{_kosa(0, 0)}</g>'
    chet, tut = (370, jy, -90), (jx + 22, jy, -90)
    q_yol = {0: chet, 50: chet, 56: tut, 68: (qol_y[0] + 32, qol_y[1] + 2, -90), 74: (qol_y[0] + 32, qol_y[1] + 2, -90), 84: chet, 100: chet}
    qol = _kafti(s, chet, q_yol, '')
    yerda = AT_CHIZ['qoshiq'](*AT_JOY['qoshiq']) + AT_CHIZ['top'](*AT_JOY['top'])
    maqtov = (ovoz(300, 96, -1, s.mayin((70, 92), kalit=False), k=1.0) + yurak(232, 74, 1.0, s.suz(72, 98, dx=6, dy=-20, kalit=False)))
    return s.svg(_atrof_fon() + _aylana() + yerda + f'<g {aylan}>{bola.chiz()}</g>' + kosa + qol + maqtov
                 + chaqna(s, [(214, 120, 0.8)], 24, 34) + chaqna(s, [(214, 120, 0.8)], 42, 52, kalit=True))


# ---------------- a_ovoz: Ovoz qayerda? ----------------
# Ona tizzada, chaqaloq tizzasida (oldinga qarab). Shaqildoq avval chaqaloq ortida (u koʻrmaydi):
# qoʻl va shaqildoq chaqaloq ortida chiziladi; «Mana!» da old tomonga, yuzi yoniga chiqadi.

def _shaqildoq(k=1.0, silkin=''):
    """Uyda yasalgan shaqildoq: shaffof plastik idishda guruch, qopqogʻi yelimlanib lenta bilan oʻralgan.
    (0, 0) — kaft (idish ostini ushlaydi), idish tepaga qarab."""
    sw = KONTUR / k
    don = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="1.7" fill="{OQ}" stroke="{TANA}" stroke-width="1.2" transform="rotate({a} {x} {y})"/>'
                  for x, y, a in ((-5, -8, 20), (1, -7, -30), (6, -9, 10), (-2, -12, 60), (4, -13, -10), (-6, -14, 40)))
    return (f'<g transform="scale({k})"><g {silkin}>'
            f'<path d="M-10 -4 Q-10 0 -6 0 H6 Q10 0 10 -4 V-30 Q10 -34 6 -36 H-6 Q-10 -34 -10 -30 Z" fill="{AQL_FON}" fill-opacity="0.85" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'{don}'
            f'<path d="M-6 -30 V-8" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.9"/>'
            f'<rect x="-8" y="-46" width="16" height="11" rx="2.5" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<rect x="-9.5" y="-40" width="19" height="5" rx="1.5" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="{1.6 / k:.2f}"/>'
            '</g></g>')


OV_X, OV_K, OV_BK = 160, 1.38, 0.7


def _ovoz_tizza(s, yon='ong'):
    """yon: shaqildoq qaysi qoʻlda ('ong' — chaqaloqning oʻng tomonida, sahnada oʻngda)."""
    ona = Ona(s, OV_X, k=OV_K).qara(0, 3.5)
    bola = Chaqaloq(s, 0, -8, k=OV_BK, tashqi_k=OV_K)
    if yon == 'ong':
        ona.qol('ch', (-18, -22), tomon='past')
    else:
        ona.qol('ong', (18, -22), tomon='past')
    return ona, bola


def _silkit(vaqtlar, d=3.2):
    """Kichik silkinish: har vaqt oraligʻida kaft biroz u yon-bu yon yuradi. Qaytaradi: {foiz: (dx, dy)} siljish."""
    k = {}
    for a, b in vaqtlar:
        t, i = a, 0
        while t < b - 0.01:
            k[round(t, 2)] = (0, 0) if i % 2 == 0 else (d * (1 if (i // 2) % 2 == 0 else -1), -d * 0.6)
            t += 2.5
            i += 1
        k[b] = (0, 0)
    return k


def _ovoz_sahna(s, ona, bola, yon, yol, kalit, oldinda, silk_vaqt, ovoz_vaqt, kalit_oldinda=False, kalit_ovoz=False, ustida=''):
    """yol: {foiz: kaft nuqtasi (ona koordinatasida)}; kalit: kalit pozadagi kaft nuqtasi. oldinda: shaqildoq
    old tomonda koʻrinadigan oraliqlar [(a, b)]; qolgan vaqtda u chaqaloq ortida. silk_vaqt: silkitish oraliqlari."""
    z = 1 if yon == 'ong' else -1
    silk = _silkit(silk_vaqt)
    toliq = dict(yol)
    for p, (dx, dy) in silk.items():
        avval = max(q for q in yol if q <= p)
        toliq[p] = (yol[avval][0] + dx * z, yol[avval][1] + dy)
    ona.qol(yon, kalit, dict(sorted(toliq.items())), tomon='tashqi')
    burish = {0: 0, 100: 0}
    for a, b in silk_vaqt:
        t, i = a, 0
        while t < b - 0.01:
            burish[round(t, 2)] = 0 if i % 2 == 0 else 12 * z * (1 if (i // 2) % 2 == 0 else -1)
            t += 2.5
            i += 1
        burish[b] = 0
    silkin = s.bur(0, dict(sorted(burish.items())), nuqta=(0, 0))
    kor_old = s.korin(*oldinda, kalit=kalit_oldinda)
    kor_orqa = s.yashirin(*oldinda, kalit=kalit_oldinda)
    shaq_ich = f'<g transform="scale({1 / OV_K:.4f})">{_shaqildoq(1.0, silkin)}</g>'
    orqada = f'<g {kor_orqa}>{ona._qol(yon)}{ona.kaftda(yon, shaq_ich, ichki=True)}</g>'
    oldi = f'<g {kor_old}>{ona.qol_svg(yon)}{ona.kaftda(yon, _shaqildoq(1.0, silkin))}</g>'
    ovozlar = ''
    for a, b in ovoz_vaqt:
        x, y = ona.sahnaga(*yol[max(q for q in yol if q <= a)])
        ovozlar += ovoz(x + z * 22, y - 40, z, s.mayin((a, b), kalit=kalit_ovoz), k=1.0)
    return (soya(OV_X, 55 * OV_K) + ona.chiz(quchoq=orqada + bola.chiz(), qolsiz=(yon,)) + oldi + ovozlar + ustida)


OV_ORQA, OV_OLD = (34, -22), (43, -56)


@sahna('a_ovoz', 1)
def a_ovoz_1():
    """Ona shaqildoqni chaqaloq ortida, oʻng tomonda (u koʻrmaydigan joyda) sekin chaladi: kichik ovoz
    toʻlqinlari. Chaqaloq qoshini koʻtarib, koʻzi bilan oʻsha tomonni qidira boshlaydi."""
    s = Sahna(6)
    ona, bola = _ovoz_tizza(s)
    yol = {0: 'dam', 8: 'dam', 20: OV_ORQA, 92: OV_ORQA, 100: 'dam'}
    ona.qara(0, 4.5).kul(0, 14, kalit=False).qis(60)
    bola.qara(2.6, -0.5, {0: (0, 1), 34: (0, 1), 42: (2.6, -0.5), 92: (2.6, -0.5), 100: (0, 1)})
    bola.qatlam('qosh_baland', (36, 60), (72, 90)).qis(20)
    return s.svg(_ovoz_sahna(s, ona, bola, 'ong', yol, OV_ORQA, [], [(24, 44), (60, 80)], [(24, 46), (60, 82)], kalit_ovoz=True))


def _mana(s, ona, bola, yon, a=0):
    """Shaqildoq chalinadi (a+4..a+20); chaqaloq boshini oʻsha tomonga buradi (a+22..a+30), ona kutadi;
    keyin shaqildoqni old tomonga, yuzi yoniga chiqarib «Mana!» deydi; ikkalasi kuladi."""
    z = 1 if yon == 'ong' else -1
    orqa, old = (z * OV_ORQA[0], OV_ORQA[1]), (z * OV_OLD[0], OV_OLD[1])
    yol = {0: orqa, 34: orqa, 44: old, 90: old, 100: orqa}
    ona.qara(0, 4.5).qatlam('qosh_baland', (24, 40)).kul(48, 90).gapir(48, 62, qadam=7, kalit=False).qis(16)
    bola.qara(z * 3, 0, {0: (0, 1), 20: (0, 1), 28: (z * 3, 0), 100: (z * 3, 0)})
    bola.bosh(z * 10, {0: 0, 20: 0, 30: z * 10, 92: z * 10, 100: 0})
    bola.kul(52, 90).ogiz(54, 70).qis(36)
    ox, oy = ona.yuz_sahnada('tepa')
    shx, shy = ona.sahnaga(*old)
    ustida = (kutish(s, ox + z * 34 - (22 if z < 0 else 0), oy + 6, 18, 40) + gap(ona, z, k=0.9, style=s.mayin((48, 66), kalit=False))
              + chaqna(s, [(shx + z * 30, shy - 52, 0.9), (shx + z * 40, shy - 10, 0.7)], 48, 84, kalit=True))
    return _ovoz_sahna(s, ona, bola, yon, yol, old, [(44, 100)], [(4, 20)], [(4, 22)], kalit_oldinda=True, ustida=ustida)


@sahna('a_ovoz', 2)
def a_ovoz_2():
    """Shaqildoq chaqaloq ortida chalinadi; chaqaloq boshini oʻngga buradi — ona kutadi (uch nuqta).
    Keyin uni old tomonga, yuzi yoniga chiqarib «Mana!» deydi; ikkalasi kuladi."""
    s = Sahna(6.4)
    ona, bola = _ovoz_tizza(s)
    return s.svg(_mana(s, ona, bola, 'ong'))


@sahna('a_ovoz', 3)
def a_ovoz_3():
    """Boshqa tomonda: ona chaqaloqni oʻng qoʻli bilan ushlab, chap qoʻlida shaqildoqni chap tomonda chaladi;
    chaqaloq chapga buriladi, «Mana!»."""
    s = Sahna(6.4)
    ona, bola = _ovoz_tizza(s, yon='ch')
    return s.svg(_mana(s, ona, bola, 'ch'))


# ---------------- a_mato: Matolarni his qil ----------------

def _mato(tur, eni=44, boyi=38, k=1.0):
    """Toʻrtburchak mato boʻlagi (popuksiz), markazi (0, 0). tur: 'atlas' (milliy naqsh, yaltiroq),
    'jun' (toʻqilgan), 'paxta' (oq, mayin), 'sochiq' (yoʻl-yoʻl)."""
    w, h = eni / 2, boyi / 2
    sw = KONTUR / k
    shakl = (f'M{-w} {-h + 4} Q{-w} {-h} {-w + 4} {-h} Q0 {-h + 3} {w - 4} {-h} Q{w} {-h} {w} {-h + 4} '
             f'L{w} {h - 4} Q{w} {h} {w - 4} {h} Q0 {h - 3} {-w + 4} {h} Q{-w} {h} {-w} {h - 4} Z')
    kid = f'mt{tur}{int(eni)}{int(boyi)}'
    if tur == 'atlas':
        fon, naqsh = YURAKCHA, ''.join(
            f'<path d="M{x} {-h} L{x + 6} {-h / 2} L{x} 0 L{x + 6} {h / 2} L{x} {h}" fill="none" stroke="{r}" stroke-width="4.2" stroke-linejoin="round"/>'
            for x, r in ((-w + 6, QUYOSH), (-w + 18, KUBIK), (-w + 30, QUYOSH), (-w + 42, KUBIK)))
        naqsh += f'<path d="M{-w + 5} {-h + 8} Q0 {-h + 2} {w - 5} {-h + 10}" fill="none" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.75"/>'
    elif tur == 'jun':
        fon, naqsh = JAMIYAT, ''.join(
            f'<path d="M{x - 3.5} {y - 3} L{x} {y + 2} L{x + 3.5} {y - 3}" fill="none" stroke="{EGIZAK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            for x in range(int(-w) + 7, int(w) - 3, 8) for y in range(int(-h) + 8, int(h) - 2, 8))
    elif tur == 'paxta':
        fon, naqsh = OQ, ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{AQL}"/>'
                                 for x in range(int(-w) + 6, int(w) - 2, 9) for y in range(int(-h) + 6, int(h) - 2, 9))
    else:
        fon, naqsh = MUHIT, (f'<rect x="{-w}" y="{-h + 6}" width="{eni}" height="5" fill="{OQ}" opacity="0.85"/>'
                             f'<rect x="{-w}" y="{h - 11}" width="{eni}" height="5" fill="{OQ}" opacity="0.85"/>'
                             + ''.join(f'<path d="M{x} {-h + 14} V{h - 14}" stroke="{UYCHA}" stroke-width="1.4" stroke-dasharray="1.5 3" opacity="0.7"/>'
                                       for x in range(int(-w) + 6, int(w) - 2, 6)))
    return (f'<g transform="scale({k})"><clipPath id="{kid}"><path d="{shakl}"/></clipPath>'
            f'<path d="{shakl}" fill="{fon}"/><g clip-path="url(#{kid})">{naqsh}</g>'
            f'<path d="{shakl}" fill="none" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/></g>')


def _kaftdagi(markaz, burchak, ich, uzoq=26):
    """Narsa markazi `markaz` (sahnada) boʻlishi uchun kaft qayerda boʻlishi kerak: (x, y, burchak), va
    kaft koordinatasidagi narsa (`_kafti` ichiga)."""
    r = math.radians(burchak)
    dx, dy = uzoq * math.sin(r), -uzoq * math.cos(r)
    return (markaz[0] - dx, markaz[1] - dy, burchak), f'<g transform="translate(0 {-uzoq}) rotate({-burchak})">{ich}</g>'


@sahna('a_mato', 1)
def a_mato_1():
    """Yaqindan: ona qoʻli atlas boʻlagini chaqaloq koʻkragi ustiga tutadi — chaqaloq qoʻllari bilan unga tegadi,
    silaydi; keyin mato oyoqlari ostiga qoʻyiladi — oyoqlari bilan tegadi."""
    s = Sahna(7.2)
    bola, fon = yaqin(s, kiyim='tagliq')
    B = -40
    kok, oyoq = bola.sahnaga(0, -42), bola.sahnaga(0, -4)
    mato = _mato('atlas', 78, 64)
    k_kok, ich = _kaftdagi(kok, B, mato, uzoq=36)
    chet = (k_kok[0] + 120, k_kok[1] + 150, B)
    silash = lambda p, d: (p[0] + d, p[1], B)
    # oyoq tomonda: mato yerda (chaqaloq ostida), kaft uning burchagini ushlab turadi
    burchak_n = (oyoq[0] + 34, oyoq[1] + 26, B)
    yol = {0: chet, 6: chet, 20: k_kok, 30: k_kok, 36: silash(k_kok, 4), 42: k_kok, 48: silash(k_kok, -4), 54: k_kok,
           62: _kaftdagi(oyoq, B, '', uzoq=36)[0], 64: burchak_n, 90: burchak_n, 98: chet, 100: chet}
    qol = _kafti(s, k_kok, yol, f'<g {s.korin((0, 63))}>{ich}</g>')
    yerda = f'<g {s.korin((63, 92), kalit=False)}><g transform="translate({oyoq[0]:.1f} {oyoq[1]:.1f})">{mato}</g></g>'
    tegish = {'ch': (-9, -46), 'ong': (9, -42)}
    for yon in ('ch', 'ong'):
        d = bola.kaft_dam(yon)
        t = tegish[yon]
        bola.qol(yon, t, {0: d, 22: d, 30: t, 36: (t[0] + 3, t[1]), 42: t, 48: (t[0] - 3, t[1] + 2), 54: t, 60: d, 100: d})
    for yon, z in (('ch', -1), ('ong', 1)):
        d = bola.tovon_dam(yon)
        t = (z * 7, -9)
        bola.oyoq(yon, d, {0: d, 64: d, 70: t, 76: d, 80: t, 86: d, 100: d} if yon == 'ch' else {0: d, 67: d, 73: t, 79: d, 83: t, 89: d, 100: d})
    bola.qara(0, 2.5, {0: (0, 0), 14: (0, 0), 24: (0, 2.5), 56: (0, 2.5), 64: (0, 4), 92: (0, 4), 100: (0, 0)})
    bola.qatlam('qosh_baland', (22, 32)).kul(34, 56).kul(72, 90, kalit=False).qis(12)
    # koʻkrak ustida: mato qoʻl bilan birga, chaqaloq qoʻllari uning ustida
    return s.svg(fon + yerda + bola.chiz(qolsiz=('ch', 'ong')) + qol + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(232, 112, 0.8), (100, 124, 0.6)], 32, 54, kalit=True))


@sahna('a_mato', 2)
def a_mato_2():
    """Ona yonida egilib, jun boʻlagini chaqaloq koʻkragi ustiga tutadi va «Yumshoq» deydi; chaqaloq qoʻllari
    bilan tegadi. Keyin atlasni olib «Silliq» deydi. Yonida taxlangan matolar."""
    s = Sahna(7.6)
    ona, bola = polda(s, kiyim='tagliq', ona_x=112, bola_x=268, bk=1.05, egil=18)
    kok = bola.sahnaga(0, -44)
    burchak = (kok[0] - 24, kok[1] - 16)
    tepa = (kok[0] - 44, kok[1] - 84)          # matolar shu yerda almashtiriladi (chaqaloq ustida emas)
    ona.qol('ong', burchak, {0: tepa, 4: tepa, 14: burchak, 40: burchak, 47: tepa, 53: tepa, 62: burchak, 90: burchak, 97: tepa, 100: tepa},
            tomon='past', sahnada=True)
    ona.qara(4, 4).gapir(16, 32, qadam=8).gapir(66, 80, qadam=8, kalit=False).kul(34, 44, kalit=False).kul(82, 94, kalit=False).qis(56)
    tegish = {'ch': (-10, -48), 'ong': (8, -40)}
    for yon in ('ch', 'ong'):
        d = bola.kaft_dam(yon)
        t = tegish[yon]
        bola.qol(yon, t, {0: d, 16: d, 24: t, 30: (t[0] + 3, t[1]), 36: t, 44: d, 64: d, 72: t, 78: (t[0] + 3, t[1]), 84: t, 92: d, 100: d})
    bola.qara(0, -3).kul(26, 40).kul(74, 90, kalit=False).qis(10, 54)
    jun = f'<g {s.korin((0, 50), (97, 100))}>{ona.kaftda("ong", f"<g transform=\"translate(24 16)\">{_mato("jun", 56, 46)}</g>")}</g>'
    atlas = f'<g {s.korin((50, 97), kalit=False)}>{ona.kaftda("ong", f"<g transform=\"translate(24 16)\">{_mato("atlas", 56, 46)}</g>")}</g>'
    taxlangan = (f'<g transform="translate(34 {YER - 6})">' + ''.join(f'<g transform="translate(0 {-i * 9})">{_mato(m, 40, 10)}</g>'
                                                                    for i, m in enumerate(('sochiq', 'paxta', 'jun'))) + '</g>')
    return s.svg(polda_chiz(ona, bola, rang=MUHIT_FON, qolsiz=('ong',), ustida=jun + atlas + bola.qol_svg('ch') + bola.qol_svg('ong') + ona.qol_svg('ong'))
                 + taxlangan + gap(ona, 1, k=0.9, style=s.mayin((16, 34)), past=0.75) + gap(ona, 1, k=0.9, style=s.mayin((66, 82), kalit=False), past=0.75))


@sahna('a_mato', 3)
def a_mato_3():
    """Yaqindan: yangi mato (sochiq) koʻkrak ustiga keladi; chaqaloq qoshini koʻtarib qaraydi, keyin kuladi va
    ikki qoʻli bilan ushlaydi. Ona qoʻli matoni biroz tortadi — chaqaloq qoʻyib yubormaydi; ona qoʻyib yuboradi,
    mato chaqaloqda qoladi. Mato yuziga yopilmaydi."""
    s = Sahna(7.6)
    bola, fon = yaqin(s, kiyim='tagliq')
    B = -40
    kok = bola.sahnaga(0, -40)
    mato = _mato('sochiq', 74, 58)
    tort = (12, 12)                          # ona tortganda mato shuncha siljiydi (sahnada)
    k0, ich = _kaftdagi(kok, B, mato, uzoq=36)
    k1 = (k0[0] + tort[0], k0[1] + tort[1], B)
    chet = (k0[0] + 120, k0[1] + 150, B)
    yol = {0: chet, 4: chet, 16: k0, 46: k0, 54: k1, 60: k0, 66: k1, 72: k0, 76: k0, 86: chet, 100: chet}
    qol = _kafti(s, k1, yol, f'<g {s.korin((0, 76))}>{ich}</g>')
    qoldi = f'<g {s.korin((76, 100), kalit=False)}><g transform="translate({kok[0]:.1f} {kok[1]:.1f})">{mato}</g></g>'
    ush = {'ch': (-22, -50), 'ong': (20, -50)}
    t1 = lambda v: (v[0] + tort[0] / bola.k, v[1] + tort[1] / bola.k)
    for yon in ('ch', 'ong'):
        d, u = bola.kaft_dam(yon), ush[yon]
        bola.qol(yon, t1(u), {0: d, 34: d, 44: u, 54: t1(u), 60: u, 66: t1(u), 72: u, 94: u, 100: d})
    bola.qara(0, 2.5, {0: (0, 0), 12: (0, 0), 18: (0, 2.5), 100: (0, 2.5)})
    bola.qatlam('qosh_baland', (16, 30)).kul(30, 44).kul(76, 96, kalit=False).ogiz(52, 74).qis(10)
    return s.svg(fon + bola.chiz(qolsiz=('ch', 'ong')) + qoldi + qol + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(234, 110, 0.8), (98, 120, 0.6)], 78, 96))


# ---------------- t_tizza: Tizzada choptirish ----------------
# Ona tizzada oʻtiribdi, chaqaloq uning tizzasida yuzma-yuz (orqadan koʻrinadi); ona ikki qoʻli bilan
# uni qoʻltigʻidan mahkam ushlab turadi — qoʻllar hech qachon qoʻyib yubormaydi.

TZ_X, TZ_K, TZ_BK = 165, 1.32, 0.74
TZ_USH = (19, -40)            # ona kafti: chaqaloq qoʻltigʻi ostida (ona koordinatasida)


def _tizza(s, sakrash):
    """sakrash: {foiz: chaqaloq siljishi (ona koordinatasida, px)} — qoʻllar ham birga yuradi."""
    ona = Ona(s, TZ_X, k=TZ_K).qara(0, 3.5)
    bola = Chaqaloq(s, 0, -8, k=TZ_BK, tashqi_k=TZ_K, orqadan=True)
    kalit = sakrash.get('kalit', (0, 0))
    yol = {p: v for p, v in sakrash.items() if p != 'kalit'}
    bola.qism('butun', s.sur((kalit[0] / TZ_BK, kalit[1] / TZ_BK), {p: (v[0] / TZ_BK, v[1] / TZ_BK) for p, v in yol.items()}))
    for yon, z in (('ch', -1), ('ong', 1)):
        u = (z * TZ_USH[0], TZ_USH[1])
        ona.qol(yon, (u[0] + kalit[0], u[1] + kalit[1]), {p: (u[0] + v[0], u[1] + v[1]) for p, v in yol.items()}, tomon='tashqi')
    return ona, bola


def _tizza_chiz(ona, bola, ustida=''):
    return soya(TZ_X, 64) + ona.chiz(quchoq=bola.chiz()) + ustida


def _sakra_kadr(vaqtlar, dy=-7, eni=6):
    k = {0: (0, 0), 100: (0, 0)}
    for t in vaqtlar:
        k[t], k[t + eni], k[t + 2 * eni] = (0, 0), (0, dy), (0, 0)
    return k


@sahna('t_tizza', 1)
def t_tizza_1():
    """Ona chaqaloqni qoʻltigʻidan ushlab, tizzasiga yuzma-yuz oʻtqazadi; chaqaloq boshini tik tutib oʻtiradi.
    Ona uni mahkam ushlab turadi va kuladi."""
    s = Sahna(5)
    ona, bola = _tizza(s, {0: (0, -34), 12: (0, -34), 46: (0, 0), 100: (0, 0)})
    ona.kul(50, 96).qis(24)
    bola.bosh(0, {0: 4, 40: 4, 52: 0, 100: 0})
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq = (z * 36, -64)
        bola.qol(yon, 'dam', {0: 'dam', 60: 'dam', 68: yuq, 80: yuq, 88: 'dam', 100: 'dam'})
    return s.svg(_tizza_chiz(ona, bola, chaqna(s, [(96, 120, 0.8), (236, 112, 0.9)], 60, 90, kalit=True)))


@sahna('t_tizza', 2)
def t_tizza_2():
    """Ona qoʻshiqcha aytadi va ritmda yumshoq choptiradi (toʻrt marta kichik sakrash); notalar suzadi,
    chaqaloq qoʻllarini siltaydi."""
    s = Sahna(5.2)
    vaqt = [4, 28, 52, 76]
    ona, bola = _tizza(s, _sakra_kadr(vaqt))
    ona.kul(0, 100).gapir(0, 100, qadam=12)
    ona.bosh(0, {0: -4, 25: 4, 50: -4, 75: 4, 100: -4})
    for yon, z, kech in (('ch', -1, 0), ('ong', 1, 24)):
        yuq = (z * 36, -64)
        bola.qol(yon, 'dam', {0: 'dam', 4 + kech: 'dam', 10 + kech: yuq, 18 + kech: 'dam', 52 + kech: 'dam', 58 + kech: yuq, 66 + kech: 'dam', 100: 'dam'})
    notalar = ''.join(nota(x, y, 1.1, s.suz(a, a + 40, dx=dx, dy=-28, kalit=(i == 0)), rang=r, juft=(i % 2 == 1))
                      for i, (a, x, y, dx, r) in enumerate(((2, 236, 116, 8, QALB), (26, 88, 120, -8, QUYOSH), (50, 246, 140, 8, AQL), (60, 80, 150, -8, YURAKCHA))))
    return s.svg(_tizza_chiz(ona, bola, notalar))


@sahna('t_tizza', 3)
def t_tizza_3():
    """Qoʻshiqcha oxiri: ikki marta choptirgach, ona toʻxtaydi — chaqaloq kutadi (qoʻllari tepada). Keyin uni
    sekin biroz koʻtaradi va ismini aytadi: ikkalasi kuladi. Qoʻllar qoʻltiqdan qoʻyib yubormaydi."""
    s = Sahna(6.4)
    sak = _sakra_kadr([4, 18])
    sak.update({30: (0, 0), 46: (0, 0), 56: (0, -20), 70: (0, -20), 82: (0, 0), 100: (0, 0), 'kalit': (0, -20)})
    ona, bola = _tizza(s, sak)
    ona.gapir(2, 28, qadam=9, kalit=False).qatlam('qosh_baland', (32, 46), kalit=False).gapir(56, 66, qadam=6).kul(66, 90).qis(40)
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq = (z * 36, -66)
        bola.qol(yon, yuq, {0: 'dam', 30: 'dam', 38: yuq, 82: yuq, 90: 'dam', 100: 'dam'})
    ox, oy = ona.yuz_sahnada('tepa')
    ustida = (kutish(s, ox + 36, oy + 8, 30, 48) + gap(ona, 1, k=0.9, style=s.mayin((56, 70)))
              + chaqna(s, [(90, 110, 0.9), (240, 104, 0.9), (252, 160, 0.7)], 56, 84, kalit=True)
              + nota(236, 116, 1.1, s.suz(2, 30, dx=8, dy=-24, kalit=False), rang=QALB))
    return s.svg(_tizza_chiz(ona, bola, ustida))


# ---------------- t_chomil: Choʻmilishda tepinish ----------------

CH_V = (165, 156, 116, 126)      # vannacha tepadan: cx, cy, rx, ry
CH_BOLA = (165, 250, 1.4)        # chaqaloq: x, y, k (chalqancha, tepadan)
CH_KAFT = (196, 167)             # ona kafti: chaqaloqning oʻng qoʻltigʻi
CH_BILAK = 130                   # bilak tepa-chapdan keladi va bosh ostidan oʻtadi
CH_SUV = 188                     # suv chizigʻi: koʻkrakdan past


def _chomil_bola(s):
    x, y, k = CH_BOLA
    bola = Chaqaloq(s, x, y, k=k, holat='tik', kiyim='tagliq').qara(-2, -2)
    for yon, z in (('ch', -1), ('ong', 1)):
        bola.qol(yon, (z * 38, -48))
    return bola


def _vanna_ust():
    """Tepadan koʻringan vannacha: chekka (halqa) va ichidagi suv."""
    cx, cy, rx, ry = CH_V
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<ellipse cx="{cx}" cy="{cy + 3}" rx="{rx - 12}" ry="{ry - 12}" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2"/>')


def _bilak_ust(s, style=''):
    """Bosh ostidagi bilak (chaqaloqdan oldin chiziladi) va qoʻltiqdagi kaft (chaqaloqdan keyin)."""
    ost = bilak(*CH_KAFT, CH_BILAK, 1.25, uzunlik=240)
    kx, ky = CH_KAFT
    # kaft bilak davomida: barmoqlar qoʻltiq ostidan chaqaloq yonini ushlab chiqadi
    barmoq = ''.join(f'<path d="M{x} 12 V17" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>' for x in (-4, 1, 6))
    ust = (f'<g transform="translate({kx} {ky}) rotate({CH_BILAK - 180})">'
           f'<rect x="-11" y="-6" width="22" height="30" rx="10" fill="{TERI}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
           f'<ellipse cx="-11" cy="4" rx="5" ry="8" transform="rotate(-24 -11 4)" fill="{TERI}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>{barmoq}</g>')
    return ost, ust


def _halqa_suv(s, x, y, a, b, k=1.0, kalit=False):
    """Suvda tarqaladigan halqa."""
    f = lambda m, o: f'transform:scale({m:.2f});opacity:{o}'
    st = s.harakat(f(1.0, 0.8) if kalit else f(0.3, 0), {0: f(0.3, 0), a: f(0.3, 0), a + 1: f(0.3, 1), b: f(1.4, 0), 100: f(1.4, 0)}, ease='linear')
    return (f'<g transform="translate({x} {y}) scale({k})"><ellipse {st} rx="34" ry="14" fill="none" stroke="{OQ}" stroke-width="2.6"/></g>')


def _suv_ust(s, ich='', style=''):
    """Suv yuzasi koʻkrakdan pastni yarim shaffof qoplaydi; ustida koʻpik. ich — suv ostidagi halqalar."""
    cx, cy, rx, ry = CH_V
    cid = s.yangi_id('sv')
    y, x0, m = CH_SUV, cx - rx - 24, 9
    w = (2 * rx + 48) / m
    tolqin = f'M{x0} {y} ' + ''.join(f'Q{x0 + (i + 0.5) * w:.1f} {y + (4 if i % 2 else -4)} {x0 + (i + 1) * w:.1f} {y} ' for i in range(m))
    tebran = s.sur((0, 0), {0: (0, 0), 25: (-8, 1), 50: (0, 0), 75: (8, 1), 100: (0, 0)})
    kopik = ''.join(f'<circle cx="{cx + dx}" cy="{cy + 54 + dy}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
                    for dx, dy, r in ((-30, -2, 8), (-17, 5, 9.5), (0, -3, 10.5), (17, 4, 9.5), (31, -2, 8), (0, 12, 7)))
    return (f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy + 3}" rx="{rx - 12}" ry="{ry - 12}"/></clipPath>'
            f'<g {style}><g clip-path="url(#{cid})"><g {tebran}>'
            f'<path d="{tolqin}V{cy + ry} H{x0} Z" fill="{AQL_FON}" fill-opacity="0.66"/>'
            f'<path d="{tolqin}" fill="none" stroke="{OQ}" stroke-width="2.6" opacity="0.9"/></g>{ich}</g>{kopik}</g>')


def _sachrash(s, x, y, t, kalit=False):
    """Oyoq suvni urganda atrofga sachragan tomchilar halqasi (markazdan otilib chiqadi)."""
    tom = ''
    for i, g in enumerate(range(0, 360, 45)):
        r = math.radians(g + 20)
        d = 21 if i % 2 else 16
        tom += (f'<circle cx="{d * math.cos(r):.1f}" cy="{d * math.sin(r) * 0.8:.1f}" r="{4.6 if i % 2 else 3.6}" '
                f'fill="{OQ}" stroke="{AQL}" stroke-width="2.2"/>')
    return f'<g transform="translate({x:.1f} {y:.1f})"><g {s.pop(t, t + 14, kalit=kalit)}>{tom}</g></g>'


def _tomchilar(s, x, y, t, z=1, kalit=False):
    """Oyoqdan sachragan uch tomchi: t foizda chiqib, uchib yoʻqoladi."""
    return ''.join(f'<circle cx="{x + ox}" cy="{y}" r="{r}" fill="{OQ}" stroke="{AQL}" stroke-width="2.2" {s.suz(t, t + 14, dx=dx, dy=dy, kalit=kalit)}/>'
                   for ox, dx, dy, r in ((-5, -26 * z, -10, 5.2), (0, -6 * z, -32, 6.2), (5, 20 * z, -20, 5), (2, 32 * z, 0, 4.2)))


@sahna('t_chomil', 1)
def t_chomil_1():
    """Tepadan: ikki qoʻl chaqaloqni iliq suvga sekin tushiradi (halqalar tarqaladi); pastdagi qoʻl chiqib
    ketadi, bittasi qoladi: bilak bosh va orqa ostida, kaft qoʻltiqda. Chaqaloq tinchlanib jilmayadi."""
    s = Sahna(7.2)
    bola = _chomil_bola(s)
    bola.qatlam('qosh_baland', (8, 30), kalit=False).kul(44, 86).qis(16, 64)
    tush = s.harakat(T('scale(1)'), {0: T('scale(1.14)'), 8: T('scale(1.14)'), 26: T('scale(1)'), 86: T('scale(1)'),
                                     98: T('scale(1.14)'), 100: T('scale(1.14)')}, nuqta=(165, 180))
    ost, ust = _bilak_ust(s)
    ich, tash = (152, 220, 37), (62, 340, 37)
    qol2 = _kafti(s, tash, {0: ich, 30: ich, 44: tash, 78: tash, 90: ich, 100: ich}, '')
    suv = s.harakat(O(1), {0: O(0), 20: O(0), 27: O(1), 86: O(1), 92: O(0), 100: O(0)}, ease='linear')
    halqa = (_halqa_suv(s, 165, 236, 24, 46, k=1.6) + _halqa_suv(s, 165, 236, 32, 54, k=2.1)
             + _halqa_suv(s, 165, 236, 60, 84, k=1.8))
    return s.svg(_vanna_ust() + f'<g {tush}>{ost}{qol2}{bola.chiz()}{ust}</g>' + _suv_ust(s, halqa, suv))


@sahna('t_chomil', 2)
def t_chomil_2():
    """Tepadan: bir qoʻl boshi va orqasini ushlab turibdi; chaqaloq oyoqlarini navbatma-navbat tepib suvni
    chalpillatadi (tomchilar sachraydi, halqalar tarqaladi), qoʻllarini ham silkitadi. Ona qoʻshiq aytadi."""
    s = Sahna(6.4)
    bola = _chomil_bola(s)
    tomchi, halqa = '', ''
    for yon, z, kech in (('ch', -1, 0), ('ong', 1, 12.5)):
        dam = bola.tovon_dam(yon)
        buk = (z * 15, -15)
        yol, t = {0: dam}, kech
        while t + 20 <= 100:
            yol[t], yol[t + 10], yol[t + 20] = dam, buk, dam
            fx, fy = bola.sahnaga(*dam)
            kal = yon == 'ong' and t == 37.5
            tomchi += _sachrash(s, fx, fy + 2, t + 17, kalit=kal) + _tomchilar(s, fx + z * 4, fy - 4, t + 18, z, kalit=kal)
            halqa += _halqa_suv(s, fx, fy - 2, t + 18, t + 38, k=0.7, kalit=kal)
            t += 25
        yol[100] = dam
        bola.oyoq(yon, buk if yon == 'ch' else dam, dict(sorted(yol.items())))
        qyuq, qpast = (z * 38, -48), (z * 36, -38)
        bola.qol(yon, qyuq, {0: qyuq, 10 + kech: qyuq, 16 + kech: qpast, 22 + kech: qyuq, 60 + kech: qyuq, 66 + kech: qpast,
                             72 + kech: qyuq, 100: qyuq})
    bola.kul(0, 100).qis(40, 88)
    ost, ust = _bilak_ust(s)
    notalar = ''.join(nota(x, y, 1.0, s.suz(a, a + 40, dx=dx, dy=-22, kalit=(i == 0)), rang=r, juft=(i % 2 == 1))
                      for i, (a, x, y, dx, r) in enumerate(((4, 60, 132, -6, QALB), (30, 116, 46, 6, QUYOSH), (56, 52, 150, -6, AQL),
                                                            (78, 124, 34, 6, YURAKCHA))))
    # oyoqlar suv yuzasida tepinadi: ularni suv ustidan yana bir bor chizamiz (kesib olingan)
    cid = s.yangi_id('oy')
    oyoq = f'<clipPath id="{cid}"><rect x="0" y="{bola.y - 24}" width="{ENI}" height="60"/></clipPath><g clip-path="url(#{cid})">{bola.chiz()}</g>'
    return s.svg(_vanna_ust() + ost + bola.chiz() + ust + _suv_ust(s, halqa) + oyoq + tomchi + notalar)


CT_X, CT_ENI, CT_BOYI = 210, 100, 36       # togʻora (yon tomondan)
CT_P = (CT_X + CT_ENI / 2 - 8, YER)        # agʻdarilish nuqtasi: oʻng pastki burchak
CT_BURCHAK = 24
CT_TESHIK = (296, 268)                      # poldagi suv oqadigan teshik


def _aylan_p(p, g):
    """Nuqtani CT_P atrofida g darajaga (soat mili boʻyicha) buradi."""
    r = math.radians(g)
    dx, dy = p[0] - CT_P[0], p[1] - CT_P[1]
    return CT_P[0] + dx * math.cos(r) - dy * math.sin(r), CT_P[1] + dx * math.sin(r) + dy * math.cos(r)


def _togora(suv_style=''):
    """Choʻmiltirish togʻorasi (yon tomondan, dastasiz): chekka, suv va koʻpik (suv_style bilan yoʻqoladi), old devor."""
    x, y, w, b = CT_X, YER, CT_ENI / 2, CT_BOYI
    chekka = (f'<ellipse cx="{x}" cy="{y - b}" rx="{w}" ry="9" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
              f'<ellipse cx="{x}" cy="{y - b + 1}" rx="{w - 6}" ry="5.5" fill="none" stroke="{SIYOH}" stroke-width="1.4" opacity="0.5"/>')
    suv = (f'<g {suv_style}><ellipse cx="{x}" cy="{y - b + 1}" rx="{w - 6}" ry="5.5" fill="{AQL_FON}"/>'
           + ''.join(f'<circle cx="{x + dx}" cy="{y - b - 1 + dy}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
                     for dx, dy, r in ((-26, 0, 5.5), (-16, -3, 7), (-4, -1, 5), (16, -2, 6.5), (27, 0, 5))) + '</g>')
    old = (f'<path d="M{x - w} {y - b} Q{x} {y - b + 14} {x + w} {y - b} L{x + w - 8} {y - 4} Q{x + w - 10} {y} {x + w - 18} {y} '
           f'L{x - w + 18} {y} Q{x - w + 10} {y} {x - w + 8} {y - 4} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
           f'<path d="M{x - w + 14} {y - b * 0.45:.1f} Q{x} {y - b * 0.45 + 8:.1f} {x + w - 14} {y - b * 0.45:.1f}" fill="none" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>')
    return chekka + suv + old


def _teshik():
    x, y = CT_TESHIK
    panjara = ''.join(f'<path d="M{x + dx} {y - 3.2} V{y + 3.2}" stroke="{OQ}" stroke-width="1.8" opacity="0.8"/>' for dx in (-8, -3, 2, 7))
    return f'<ellipse cx="{x}" cy="{y}" rx="16" ry="5.5" fill="{SIYOH}" opacity="0.85"/>{panjara}'


@sahna('t_chomil', 3)
def t_chomil_3():
    """Ona sochiqqa oʻralgan chaqaloqni bir qoʻli bilan quchoqlab turibdi; boʻsh qoʻli bilan togʻorani
    agʻdarib, suvni darhol toʻkadi (suv poldagi teshikka oqadi). Keyin qoʻli yana chaqaloqqa qaytadi."""
    s = Sahna(8.0)
    ona, bola = quchoq(s, x=104, k=1.2, bir_qol=True)
    bola.rang = QALB_FON
    bola.qatlam('koz_yumuq', (8, 26), (78, 94), kalit=False).qis(50)
    ona.kul(0, 100).qis(30, 90)
    ona.qara(3, 3, {0: (-2.5, 3), 16: (-2.5, 3), 22: (3, 3), 70: (3, 3), 78: (-2.5, 3), 100: (-2.5, 3)})

    # agʻdarilish burchagi vaqt boʻyicha (zich kadrlar: qoʻl chekkadan ajralmaydi)
    def burchak(t):
        if t <= 30 or t >= 72:
            return 0
        if t < 42:
            return CT_BURCHAK * silliq((t - 30) / 12)
        if t <= 60:
            return CT_BURCHAK
        return CT_BURCHAK * (1 - silliq((t - 60) / 12))
    vaqtlar = [0, 30] + list(range(32, 72, 2)) + [72, 100]
    bur = s.harakat(T(f'rotate({CT_BURCHAK}deg)'), {t: T(f'rotate({burchak(t):.2f}deg)') for t in vaqtlar}, nuqta=CT_P, ease='linear')

    tut = (CT_X - CT_ENI / 2 + 3, YER - CT_BOYI - 2)      # chap chekka: kaft shu yerdan ushlaydi
    dam = ona.sahnaga(2, -44)
    yol = {0: dam, 14: dam, 28: tut}
    yol.update({t: _aylan_p(tut, burchak(t)) for t in vaqtlar if 30 <= t <= 72})
    yol.update({84: dam, 100: dam})
    ona.qol('ong', _aylan_p(tut, CT_BURCHAK), yol, sahnada=True)

    suv = s.harakat(O(0.55), {0: O(1), 36: O(1), 56: O(0), 97: O(0), 100: O(1)}, ease='linear')
    lab = _aylan_p((CT_X + CT_ENI / 2, YER - CT_BOYI), CT_BURCHAK)
    tx, ty = CT_TESHIK
    d = f'M{lab[0]:.1f} {lab[1]:.1f} Q{lab[0] + 18:.1f} {lab[1] - 4:.1f} {tx - 2} {ty - 3}'
    oqim_st = s.mayin((38, 62), otish=4)
    oqish = s.harakat('stroke-dashoffset:0', {0: 'stroke-dashoffset:0', 100: 'stroke-dashoffset:-120'}, ease='linear', davom=1.2)
    oqim = (f'<g {oqim_st}><path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{AQL_FON}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{OQ}" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 9" {oqish}/></g>')
    sachra = ''.join(f'<circle cx="{tx + ox}" cy="{ty - 6}" r="{r}" fill="{OQ}" stroke="{AQL}" stroke-width="2" {s.suz(a, a + 12, dx=dx, dy=-12, kalit=(i == 0))}/>'
                     for i, (a, ox, dx, r) in enumerate(((42, -4, -10, 3.4), (46, 4, 10, 3), (50, 0, -4, 3.6), (54, -2, 8, 3))))
    yu = yurak(*ichki(ona, bola, 'tepa'), 0.9, s.suz(84, 100, dx=4, dy=-18, kalit=False))
    return s.svg(_teshik() + quchoq_chiz(ona, bola, qolsiz=('ong',)) + f'<g {bur}>{_togora(suv)}</g>' + oqim + sachra
                 + ona.qol_svg('ong') + yu)
