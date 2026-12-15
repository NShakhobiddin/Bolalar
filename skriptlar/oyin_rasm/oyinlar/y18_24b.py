"""14-guruh: tadqiqotdan qoʻshilgan 18–24 oylik oʻyinlar: a_topib, t_yostiq, a_juft, a_uch, t_qisqich, a_yarim.
Bu yoshda bola yuradi: `Kichkintoy` (tik); stol yonida yoki polda oʻtirganda `Chaqaloq(soch='kalta')`."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y12_24 import _yurish
from .y24_36 import _gap
from .y12_18b import _qolda, _xontaxta, _zina_yol, _zn_juftlik, _kosa_qism, KS_TY


def _korin_sikl(s):
    """Butun guruh sikl boshida paydo boʻladi, oxirida yoʻqoladi (joyiga qaytishi koʻrinmasin)."""
    return s.harakat(O(1), {0: O(0), 3: O(1), 95: O(1), 99: O(0), 100: O(0)}, ease='linear')


def _yoy_strelka(x1, y1, cx, cy, x2, y2, style=''):
    """Nuqtali egri strelka (Q egri chiziq) — koʻrsatilgan yoʻnalish."""
    a = math.atan2(y2 - cy, x2 - cx)
    p1 = x2 - 8 * math.cos(a - 0.6), y2 - 8 * math.sin(a - 0.6)
    p2 = x2 - 8 * math.cos(a + 0.6), y2 - 8 * math.sin(a + 0.6)
    return (f'<g {style}><g opacity="0.5" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            f'<path d="M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" stroke-dasharray="2 7"/>'
            f'<path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2:.1f} {y2:.1f} L{p2[0]:.1f} {p2[1]:.1f}"/></g></g>')


# ---------------- a_topib: Topib kel ----------------
# Ona chapda tizzada. Oʻngda oʻyinchoq qutisi, ustida toʻp. Bola yurib borib toʻpni oladi va onaga olib keladi.

TB_ONA, TB_ONA_K = 64, 1.05
TB_K = 1.05
TB_QUTI, TB_QUTI_ENI, TB_QUTI_BOYI = 294, 46, 36
TB_R = 12
TB_TOP = (TB_QUTI, YER - TB_QUTI_BOYI - 2 - TB_R)      # quti ustidagi toʻp markazi
TB_B0, TB_B1 = 196, 258                               # bola: boshlanish va quti yonidagi joy
TB_KOT = (0, -44)                                     # koʻtarib yurganda toʻp markazi (bola koordinatasida)


def _quti(x, y=YER, eni=46, boyi=36, rang=TANA):
    """Oʻyinchoq qutisi (oldidan): (x, y) — pastki oʻrtasi; qopqogʻi y - boyi - 2 da."""
    w = eni / 2
    return (f'<g transform="translate({n(float(x))} {n(float(y))})">'
            f'<rect x="{-w}" y="{-boyi}" width="{eni}" height="{boyi}" rx="4" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{-w - 3}" y="{-boyi - 2}" width="{eni + 6}" height="9" rx="3" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{-w + 9} {-boyi / 2 + 4:g} H{w - 9}" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" opacity="0.7"/></g>')


def _tb_ona(s):
    return Ona(s, TB_ONA, k=TB_ONA_K).qara(4, 2)


def _tb_fon():
    return soya(TB_ONA, 58) + soya(TB_QUTI, 30) + _quti(TB_QUTI, eni=TB_QUTI_ENI, boyi=TB_QUTI_BOYI)


def _tb_olish(bola, x_bola, a, b, c, oxir=None):
    """Bola quti yonida (x_bola): a..b oʻng qoʻlini toʻpga choʻzadi, b..c toʻpni koʻtarib, ikki qoʻllab ushlaydi.
    Qoʻl yoʻllari (bola koordinatasida, yurishdan keyingi joyga nisbatan)."""
    ush = ((TB_TOP[0] - TB_R + 1 - x_bola) / TB_K, (TB_TOP[1] - YER) / TB_K)
    kot_ong = (TB_KOT[0] + TB_R - 1, TB_KOT[1])
    kot_ch = (TB_KOT[0] - TB_R + 1, TB_KOT[1])
    ong = {0: 'dam', a - 6: 'dam', a: ush, b: ush, c: kot_ong}
    ch = {0: 'dam', b: 'dam', c: kot_ch}
    if oxir:
        ong.update(oxir.get('ong', {}))
        ch.update(oxir.get('ch', {}))
    ong.setdefault(100, kot_ong)
    ch.setdefault(100, kot_ch)
    return ush, ong, ch


@sahna('a_topib', 1)
def a_topib_1():
    """Ona koʻrinib turgan toʻpni soʻraydi: «Toʻpni olib kel» (pufakda toʻp). Bola toʻpga qaraydi,
    quti oldiga yurib boradi va toʻpni ikki qoʻllab oladi."""
    s = Sahna(8.4)
    ona = _tb_ona(s).gapir(6, 26, qadam=7).kul(60, 99)
    bola = Kichkintoy(s, TB_B0, k=TB_K)
    bola.qara(4, 1, {0: (-4, 1), 28: (-4, 1), 32: (4, 1), 100: (4, 1)}).kul(34, 99).qis(30, 70)
    dx = TB_B1 - TB_B0
    yur = _yurish(s, bola, 38, 66, dx, qadam=4, kalit=0.0)
    ush, ong, ch = _tb_olish(bola, TB_B1, 70, 76, 84)
    # harakatsiz rasmda bola joyida, qoʻllari dam holatida
    bola.qol('ong', 'dam', ong).qol('ch', 'dam', ch)
    top_joyida = top(*TB_TOP, TB_R, style=s.korin((0, 78), (96, 100), kalit=True))
    qolda = f'<g {s.korin((78, 96), kalit=False)}>' + bola.kaftda('ong', top(0, 0, TB_R), siljish=(-TB_R + 1, 0)) + '</g>'
    halqa = f'<circle cx="{TB_TOP[0]}" cy="{TB_TOP[1]}" r="{TB_R + 8}" fill="none" stroke="{QUYOSH}" stroke-width="3.6" {s.mayin((28, 60))}/>'
    pf = pufak(150, 64, 56, 46, dum=(-46, 44), ich=top(0, 0, 13), style=s.mayin((6, 40)))
    return s.svg(_tb_fon() + top_joyida + halqa + ona.chiz()
                 + f'<g {_korin_sikl(s)}><g {yur}>{soya(TB_B0, 25)}{bola.chiz()}{qolda}</g></g>'
                 + gap(ona, 1, style=s.mayin((6, 28), kalit=False)) + pf)


@sahna('a_topib', 2)
def a_topib_2():
    """Bola ikkilanib onaga qaraydi. Ona qoʻli bilan toʻpni koʻrsatadi (nuqtali yoy), bola qoʻl ketidan qarab,
    borib toʻpni oladi."""
    s = Sahna(8.4)
    ona = _tb_ona(s).gapir(10, 22, qadam=6).kul(66, 99)
    kor = ona.mahalliy(154, 138)
    ona.qol('ong', kor, {0: 'dam', 8: 'dam', 16: kor, 56: kor, 64: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(4, 1, {0: (4, 2), 14: (4, 2), 18: (5, -2), 50: (5, -2), 56: (4, 2), 100: (4, 2)})
    bola = Kichkintoy(s, TB_B0, k=TB_K)
    bola.qara(-4, 1, {0: (-4, 1), 22: (-4, 1), 26: (-2, -4), 34: (-2, -4), 38: (4, 1), 100: (4, 1)})
    bola.qatlam('qosh_baland', 0, 30).kul(40, 99).qis(36, 76)
    bola.bosh(0, {0: 0, 4: -6, 10: 6, 16: 0, 100: 0})
    dx = TB_B1 - TB_B0
    yur = _yurish(s, bola, 40, 64, dx, qadam=4, kalit=0.0)
    ush, ong, ch = _tb_olish(bola, TB_B1, 68, 74, 82)
    bola.qol('ong', 'dam', ong).qol('ch', 'dam', ch)
    top_joyida = top(*TB_TOP, TB_R, style=s.korin((0, 76), (96, 100), kalit=True))
    qolda = f'<g {s.korin((76, 96), kalit=False)}>' + bola.kaftda('ong', top(0, 0, TB_R), siljish=(-TB_R + 1, 0)) + '</g>'
    yoy = _yoy_strelka(166, 130, 236, 62, TB_TOP[0] - 6, TB_TOP[1] - 20, style=s.mayin((18, 58)))
    return s.svg(_tb_fon() + top_joyida + ona.chiz(qolsiz=('ong',))
                 + f'<g {_korin_sikl(s)}><g {yur}>{soya(TB_B0, 25)}{bola.chiz()}{qolda}</g></g>'
                 + ona.qol_svg('ong') + yoy)


@sahna('a_topib', 3)
def a_topib_3():
    """Bola toʻpni koʻtarib onaga olib keladi. Ona oladi va rahmat aytib nomlaydi: «Rahmat! Bu — toʻp»
    (pufakda yurak va toʻp). Bola quvonib sakraydi."""
    s = Sahna(8.4)
    B2 = 150
    ona = _tb_ona(s).gapir(56, 74, qadam=6).kul(52, 99)
    bola = Kichkintoy(s, TB_B1, k=TB_K).qara(-4, 1).kul(0, 99).qis(30, 80)
    yur = _yurish(s, bola, 4, 44, B2 - TB_B1, qadam=6, kalit=1.0)
    kot_ong = (TB_KOT[0] + TB_R - 1, TB_KOT[1])
    kot_ch = (TB_KOT[0] - TB_R + 1, TB_KOT[1])
    bola.qol('ong', 'dam', {0: kot_ong, 54: kot_ong, 60: 'dam', 100: 'dam'})
    bola.qol('ch', 'dam', {0: kot_ch, 54: kot_ch, 60: 'dam', 100: 'dam'})
    # ona toʻpni oladi
    top_x, top_y = B2 + TB_KOT[0] * TB_K, YER + TB_KOT[1] * TB_K
    ol = ona.mahalliy(top_x - TB_R + 1, top_y)
    tut = ona.mahalliy(97, 174)
    ona.qol('ong', tut, {0: 'dam', 40: 'dam', 48: ol, 54: ol, 64: tut, 100: tut}, tomon='past')
    bola_top = f'<g {s.korin((0, 54), kalit=False)}>' + bola.kaftda('ong', top(0, 0, TB_R), siljish=(-TB_R + 1, 0)) + '</g>'
    ona_top = _qolda(s, ona, 'ong', top(0, 0, TB_R), ofset=(TB_R - 1, 0), ko=[(54, 100)], kalit=True)
    sakra = s.sakra(66, 76, dy=-7)
    pf = pufak(154, 62, 66, 46, dum=(-58, 50), ich=_gap(yurak(0, 0, 1.3), top(0, 0, 11), oraliq=28), style=s.mayin((56, 92)))
    return s.svg(_tb_fon() + ona.chiz(qolsiz=('ong',))
                 + f'<g {_korin_sikl(s)}><g {yur}>{soya(TB_B1, 25)}<g {sakra}>{bola.chiz()}{bola_top}</g></g></g>'
                 + ona_top + ona.qol_svg('ong') + pf
                 + chaqna(s, [(206, 150, 0.8), (186, 120, 0.6)], 64, 84))


# ---------------- t_yostiq: Yostiqdan yostiqqa ----------------
# Polda yostiqlar qatori, atrofi — «daryo» (och koʻk tasma). Bola yostiqdan yostiqqa oʻtadi.

YS_RANG = (QALB, AQL, JAMIYAT, MUHIT)
YS_ENI, YS_BOYI = 46, 20
YS_UST = YER - 17                    # yostiq ustidagi turish nuqtasi
YS_X = (64, 114, 164, 214)           # 1–2-sahna: yostiqlar qatori
YS_ONA, YS_ONA_K = 284, 0.92         # 1–2-sahna: ona qator oxirida tizzada


def _yostiq(x, i, style=''):
    return yostiqcha(x, YER - YS_BOYI / 2, YS_ENI, YS_BOYI, YS_RANG[i % 4], style)


def _daryo(s, x0, x1):
    """«Daryo»: pol ustidagi och koʻk tasma, ichida sekin chayqaladigan toʻlqinlar."""
    tasma = (f'<rect x="{x0}" y="{YER - 5}" width="{x1 - x0}" height="17" rx="8.5" fill="{AQL_FON}" stroke="{AQL}" stroke-width="2"/>')
    toq = ''
    for i, x in enumerate(range(int(x0) + 16, int(x1) - 14, 30)):
        st = s.harakat(T('none'), {0: T('none'), 50: T('translateX(5px)'), 100: T('none')}, ease='ease-in-out', kech=-0.4 * (i % 3))
        toq += (f'<g {st}><path d="M{x} {YER + 4} q3.5 -3.5 7 0 t7 0" fill="none" stroke="{KUBIK}" stroke-width="2" stroke-linecap="round" opacity="0.8"/></g>')
    return tasma + toq


def _yostiqlar(xlar):
    return ''.join(_yostiq(x, i) for i, x in enumerate(xlar))


@sahna('t_yostiq', 1)
def t_yostiq_1():
    """Ona qator oxirida tizzada: oxirgi yostiqni qatorga qoʻyadi. Yostiqlar orasidagi kichik oraliqlar
    strelkalar bilan koʻrsatiladi. Bola qator boshida, polda kutib turibdi."""
    s = Sahna(8)
    X = YS_X
    ona = Ona(s, YS_ONA, k=YS_ONA_K).egil(-16).qara(-4, 5).gapir(44, 60, qadam=6).kul(64, 99)
    J = (X[3], YER - YS_BOYI / 2)
    QY = (-14, 9)                                    # kaftdan yostiq markazigacha
    tut0, ust, qoy = (252, 212), (J[0] - QY[0], J[1] - QY[1] - 14), (J[0] - QY[0], J[1] - QY[1])
    yol = {0: tut0, 8: tut0, 22: ust, 28: qoy, 32: qoy, 40: 'dam', 100: 'dam'}
    ona.qol('ch', 'dam', {p: (v if v == 'dam' else ona.mahalliy(*v)) for p, v in yol.items()}, tomon='past')
    qolda = _qolda(s, ona, 'ch', yostiqcha(0, 0, YS_ENI, YS_BOYI, YS_RANG[3]), ofset=QY, ko=[(0, 30)], kalit=False)
    yostiq4 = _yostiq(X[3], 3, s.korin((30, 100), kalit=True))
    bola = Kichkintoy(s, 36, k=1.0).qara(4, 4).kul(40, 99).qis(20, 66)
    bola.qatlam('qosh_baland', 6, 36)
    oraliq = ''.join(nuqtali(x - 10, YER - 36, x + 10, YER - 36, 'ikki', s.pop(36 + 6 * i, 96, kalit=True))
                     for i, x in enumerate(((X[0] + X[1]) / 2, (X[1] + X[2]) / 2, (X[2] + X[3]) / 2)))
    return s.svg(_daryo(s, 40, 240) + soya(YS_ONA, 50) + ona.chiz(qolsiz=('ch',))
                 + ''.join(_yostiq(x, i) for i, x in enumerate(X[:3])) + yostiq4
                 + qolda + ona.qol_svg('ch') + soya(36, 24) + bola.chiz() + oraliq)


@sahna('t_yostiq', 2)
def t_yostiq_2():
    """Bola qoʻllarini yonga yoyib, «daryo»ga tegmasdan yostiqdan yostiqqa oʻtadi. Ona qator oxirida tizzada
    kutib turibdi; bola oxirgisiga yetganda qarsak chaladi."""
    s = Sahna(9)
    X = YS_X
    boshi = (36, YER)
    kes = [(8, 20, (X[0], YS_UST)), (26, 38, (X[1], YS_UST)), (44, 56, (X[2], YS_UST)), (62, 74, (X[3], YS_UST))]
    bola = Kichkintoy(s, *boshi, k=1.0).qara(3, 4, {0: (3, 4), 76: (3, 4), 80: (4, 0), 100: (4, 0)})
    bola.qatlam('qosh_baland', 6, 74).kul(76, 99).qis(30, 60)
    sur, _ = _zina_yol(s, bola, boshi, kes, kalit_i=2)
    yoy_ch, yoy_ong = (-31, -60), (31, -60)
    tep_ch, tep_ong = (-22, -92), (22, -92)
    bola.qol('ch', yoy_ch, {0: yoy_ch, 76: yoy_ch, 82: tep_ch, 94: tep_ch, 100: yoy_ch})
    bola.qol('ong', yoy_ong, {0: yoy_ong, 76: yoy_ong, 82: tep_ong, 94: tep_ong, 100: yoy_ong})
    ona = Ona(s, YS_ONA, k=YS_ONA_K).qara(-4, 3).kul(0, 99)
    chapak(ona, 76, 94, marta=3, y=-74, keng=16)
    return s.svg(_daryo(s, 40, 240) + soya(YS_ONA, 50) + ona.chiz() + _yostiqlar(X)
                 + f'<g {_korin_sikl(s)}><g {sur}>{bola.chiz()}</g></g>'
                 + chaqna(s, [(X[3] - 32, 112, 0.8), (X[3] + 4, 92, 0.7)], 78, 96)
                 + yurak(X[3] - 50, 136, 1.1, s.suz(80, 98, dy=-14, kalit=False)))


@sahna('t_yostiq', 3)
def t_yostiq_3():
    """Avvaliga ona bolaning qoʻlidan ushlab, qator ortida yonma-yon yuradi; bola yostiqdan yostiqqa oʻtadi."""
    s = Sahna(9)
    X = (136, 188, 240, 292)
    boshi = (92, YER)
    kes = [(8, 22, (X[0], YS_UST)), (30, 44, (X[1], YS_UST)), (52, 66, (X[2], YS_UST)), (74, 88, (X[3], YS_UST))]
    ona, bola, ona_sur, bola_sur = _zn_juftlik(s, boshi, kes, kalit_i=2)
    bola.qol('ong', (30, -58))
    bola.qara(4, 4).kul(88, 99).qis(40, 70)
    ona.qara(4, 4).gapir(24, 30, qadam=6).gapir(46, 52, qadam=6).gapir(68, 74, qadam=6).kul(88, 99)
    korin = _korin_sikl(s)
    return s.svg(_daryo(s, 112, 318)
                 + f'<g {korin}><g {ona_sur}>{ona.chiz(qolsiz=("ong",))}</g></g>' + _yostiqlar(X)
                 + f'<g {korin}><g {bola_sur}>{bola.chiz()}</g><g {ona_sur}>{ona.qol_svg("ong")}</g></g>'
                 + chaqna(s, [(X[3] - 4, 116, 0.7)], 88, 98))


def _yur_bur(s, xy, yol, r=0, bur=None, ich=''):
    """Narsa: (0, 0) atrofida chizilgan `ich` sahnada `yol` boʻyicha yuradi va oʻz markazi atrofida buriladi."""
    b = s.bur(r, bur, nuqta=(0, 0)) if bur else s.harakat(T(f'rotate({r}deg)'), nuqta=(0, 0))
    return f'<g {s.yur(xy, yol)}><g {b}>{ich}</g></g>'


def _halqa(x, y, rx, ry, style=''):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="none" stroke="{QUYOSH}" stroke-width="3.4" {style}/>'


# ---------------- Stol atrofidagi oʻyinlar: a_juft, t_qisqich, a_yarim ----------------
# Ona chapda tizzada, sal oldinga egilgan; bola oʻngda oʻtiribdi; oʻrtada past xontaxta.

XT_ONA, XT_ONA_K, XT_EGIL = 100, 1.1, 14
XT_BOLA, XT_BOLA_K = 256, 1.2
XT_X0, XT_X1 = 128, 304
XT_UST = KS_TY - 4                     # xontaxta usti


def _xt_sahna(s):
    ona = Ona(s, XT_ONA, k=XT_ONA_K).egil(XT_EGIL).qara(4, 4)
    bola = Chaqaloq(s, XT_BOLA, k=XT_BOLA_K, soch='kalta').qara(-4, 3)
    return ona, bola, soya(XT_ONA, 58) + soya(XT_BOLA, 40)


def _xt_stol():
    return _xontaxta(XT_X0, XT_X1)


def _mh(odam, yol):
    """Sahnadagi yoʻl nuqtalarini qahramon koordinatasiga oʻtkazadi ('dam' oʻzgarmaydi)."""
    return {p: (v if v == 'dam' else odam.mahalliy(*v)) for p, v in yol.items()}


# ---------------- a_juft: Juftini top ----------------
# Paypoqlar stol ustida tik (tanish shaklda) koʻrsatiladi; kaft paypoq manjetida.

JF_X = (140, 172, 204)
JF_RANG = (KUBIK, JAMIYAT, ANOR)
JF_JUFT = 216                          # qizil paypoqning jufti shu yerga qoʻyiladi
JF_Y = XT_UST - 18                     # stoldagi paypoq langari (tagi stolda)
JF_QY = 14                             # kaft (manjet) dan langargacha



def _jf_paypoq(rang, st=''):
    """Kaftdagi paypoq: (0, 0) — manjet, paypoq pastga osilgan."""
    return paypoq(0, JF_QY, 1.0, rang, st)


@sahna('a_juft', 1)
def a_juft_1():
    """Ona har juftdan bittasini birma-bir olib, stolga qator qilib qoʻyadi. Bola koʻzi bilan kuzatadi."""
    s = Sahna(8)
    ona, bola, fon = _xt_sahna(s)
    vaqt = ((4, 14, 16, 22), (24, 34, 36, 42), (44, 54, 56, 62))
    yol = {0: 'dam'}
    qolda, stolda = '', ''
    for i, (a, b, c, d) in enumerate(vaqt):
        joy = (JF_X[i], JF_Y - JF_QY)
        yol[a], yol[(a + b) / 2], yol[b], yol[c], yol[d] = 'dam', (joy[0] - 8, joy[1] - 14), joy, joy, 'dam'
        qolda += _qolda(s, ona, 'ong', _jf_paypoq(JF_RANG[i]), ko=[(a - 2, c)], kalit=False)
        stolda += paypoq(JF_X[i], JF_Y, 1.0, JF_RANG[i], s.korin((c, 96), kalit=True))
    yol[100] = 'dam'
    ona.qol('ong', 'dam', _mh(ona, yol), tomon='past')
    ona.gapir(64, 76, qadam=6).kul(66, 99)
    bola.qara(-4, 3, {0: (-4, 3), 14: (-5, 4), 34: (-4, 4), 54: (-3, 4), 66: (-4, 1), 100: (-4, 3)}).kul(60, 99).qis(28, 70)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _xt_stol() + stolda + qolda + ona.qol_svg('ong')
                 + chaqna(s, [(156, 176, 0.6), (196, 168, 0.7)], 62, 80))


@sahna('a_juft', 2)
def a_juft_2():
    """Ona qizil paypoqni koʻtarib soʻraydi: «Bu qaysi biriga oʻxshaydi?» (pufakda paypoq va kutish).
    Bola qatorga qaraydi va qizil paypoqni koʻrsatadi; ona quvonib bosh irgʻaydi."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    H = (152, 158)
    ona.qol('ong', ona.mahalliy(*H), tomon='past')
    qolda = _qolda(s, ona, 'ong', _jf_paypoq(ANOR), ofset=(11, 0))
    ona.gapir(10, 26, qadam=6).qatlam('qosh_baland', 10, 44).kul(56, 99)
    ona.bosh(0, {0: 0, 58: 0, 62: 5, 66: -2, 70: 4, 74: 0, 100: 0})
    kor = (JF_X[2] + 4, JF_Y - 22)
    bola.qol('ch', bola.mahalliy(*kor), _mh(bola, {0: 'dam', 44: 'dam', 52: kor, 80: kor, 88: 'dam', 100: 'dam'}), tomon='past')
    bola.qara(-4, 3, {0: (-5, 0), 34: (-5, 0), 40: (-5, 4), 100: (-5, 4)}).qatlam('qosh_baland', 14, 44).kul(50, 99)
    stolda = ''.join(paypoq(x, JF_Y, 1.0, r) for x, r in zip(JF_X, JF_RANG))
    halqa = _halqa(JF_X[2] + 4, JF_Y + 1, 20, 24, s.mayin((50, 84)))
    pf = pufak(176, 62, 70, 48, dum=(-46, 46), ich=f'<g transform="translate(-12 0)">{paypoq(0, 0, 0.9, ANOR)}</g>', style=s.mayin((10, 60)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xt_stol() + stolda + halqa
                 + ona.qol_svg('ong') + qolda + bola.qol_svg('ch') + pf + kutish(s, 184, 64, 14, 50))


@sahna('a_juft', 3)
def a_juft_3():
    """Ona qizil paypoqni bolaga beradi va juftini koʻrsatib yordam beradi; bola uni jufti yoniga qoʻyadi.
    Juft porlaydi, ona qarsak chaladi."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    H, HO = (152, 158), (208, 186)
    P = (JF_X[2] - 2, JF_Y - 30)                           # ona qizil paypoqni koʻrsatadi
    QOY = (JF_JUFT, JF_Y - JF_QY)                          # bola paypoqni qoʻyganda kaft (manjet)
    oy = {0: H, 8: H, 18: (HO[0] - 11, HO[1]), 24: (HO[0] - 11, HO[1]),
          30: P, 42: P, 50: 'dam', 100: 'dam'}
    oy = _mh(ona, oy)
    chapak(ona, 54, 76, marta=3, y=-70, keng=16)
    oy.update({p: v for p, v in ona._kaft['ong'][1].items() if p >= 50})
    ona.qol('ong', 'dam', oy, tomon='past')
    ona.qol('ch', 'dam', ona._kaft['ch'][1])
    ona.qara(4, 4).kul(40, 99).gapir(54, 70, qadam=6)
    by = {0: 'dam', 12: 'dam', 20: HO, 24: HO, 32: (QOY[0], QOY[1] - 8), 38: QOY, 42: QOY, 48: 'dam', 100: 'dam'}
    bola.qol('ch', 'dam', _mh(bola, by), tomon='past')
    bola.qara(-4, 3).kul(40, 99).qis(50, 80)
    # paypoq: avval onaning qoʻlida (manjet kaftdan 11 px oʻngda), 22 dan bolaning qoʻlida, 40 dan stolda
    ona_qolda = _qolda(s, ona, 'ong', _jf_paypoq(ANOR), ofset=(11, 0), ko=[(0, 22)], kalit=False)
    bola_qolda = _qolda(s, bola, 'ch', _jf_paypoq(ANOR), ko=[(22, 40)], kalit=False)
    stolda = ''.join(paypoq(x, JF_Y, 1.0, r) for x, r in zip(JF_X, JF_RANG))
    juft = paypoq(JF_JUFT, JF_Y, 1.0, ANOR, s.korin((40, 100), kalit=True))
    halqa = _halqa((JF_X[2] + JF_JUFT) / 2 + 4, JF_Y + 1, 26, 25, s.mayin((44, 90)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xt_stol() + stolda + juft + halqa
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + ona_qolda + bola_qolda
                 + chaqna(s, [(JF_JUFT - 8, 160, 0.8), (JF_JUFT + 26, 178, 0.6)], 44, 64)
                 + yurak(176, 112, 1.1, s.suz(56, 90, dy=-16)))


# ---------------- a_uch: Uch deganda! ----------------
# Ona chapda tizzada, bola oʻngda polda oʻtiribdi, toʻpni tizzasida ikki qoʻllab ushlagan.

UC_ONA, UC_ONA_K, UC_EGIL = 70, 1.1, 14
UC_BOLA, UC_BOLA_K = 258, 1.25
UC_R = 13
UC_TIZZA = (250, 238)                   # bola tizzasidagi toʻp markazi
UC_POL = YER - UC_R                     # poldagi toʻp markazi balandligi
UC_TOX = 120                            # ona toʻxtatadigan joy
UC_PF = (168, 64)


def _uc_sahna(s):
    ona = Ona(s, UC_ONA, k=UC_ONA_K).egil(UC_EGIL).qara(4, 4)
    bola = Chaqaloq(s, UC_BOLA, k=UC_BOLA_K, soch='kalta').qara(-4, 2)
    return ona, bola, soya(UC_ONA, 58) + soya(UC_BOLA, 42)


def _uc_tut(bola, yol_ch=None, yol_ong=None):
    """Bola toʻpni tizzasida ikki yonidan ushlab turadi; yol_* — qoʻshimcha kadrlar (sahnada)."""
    ch, ong = (UC_TIZZA[0] - UC_R + 1, UC_TIZZA[1]), (UC_TIZZA[0] + UC_R - 1, UC_TIZZA[1])
    for yon, v, y in (('ch', ch, yol_ch), ('ong', ong, yol_ong)):
        yol = {0: v, 100: v}
        if y:
            yol.update(y)
        bola.qol(yon, bola.mahalliy(*v), _mh(bola, yol), tomon='past')
    return ch, ong


def _uc_nuqtalar(stlar, k=1.0, uchinchi_halqa=''):
    """Pufak ichidagi sanoq: uchta nuqta (bir, ikki, uch), uchinchisi kattaroq."""
    ich = ''
    for i, st in enumerate(stlar):
        r = 6.5 if i < 2 else 8.5
        ich += f'<g transform="translate({(i - 1) * 19} 0)"><g {st}><circle r="{r}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/></g></g>'
    if uchinchi_halqa:
        ich += f'<circle cx="19" cy="0" r="13" fill="none" stroke="{ANOR}" stroke-width="2.6" {uchinchi_halqa}/>'
    return f'<g transform="scale({k})">{ich}</g>'


def _uc_top(s, kalit, yol, bur_kalit=0, bur=None):
    return _yur_bur(s, kalit, yol, bur_kalit, bur, top(0, 0, UC_R))


def _dumala_burchak(x0, x1):
    """Polda x0 dan x1 ga dumalaganda burilish (daraja)."""
    return (x1 - x0) / (2 * math.pi * UC_R) * 360


@sahna('a_uch', 1)
def a_uch_1():
    """Bola toʻpni tizzasida ushlab turibdi. Ona sanaydi: «Bir… ikki… uch!» — pufakda nuqtalar birma-bir chiqadi.
    Bola kutadi; «uch»da toʻpni sal koʻtarib, tayyor turadi."""
    s = Sahna(8)
    ona, bola, fon = _uc_sahna(s)
    ona.gapir(12, 20, qadam=6).gapir(32, 40, qadam=6).gapir(52, 60, qadam=6).kul(60, 99)
    ko = {0: 0, 54: 0, 60: -7, 88: -7, 94: 0, 100: 0}
    ch, ong = (UC_TIZZA[0] - UC_R + 1, UC_TIZZA[1]), (UC_TIZZA[0] + UC_R - 1, UC_TIZZA[1])
    _uc_tut(bola, {p: (ch[0], ch[1] + d) for p, d in ko.items()}, {p: (ong[0], ong[1] + d) for p, d in ko.items()})
    bola.qara(-4, 1).qatlam('qosh_baland', 10, 56).kul(58, 99).qis(24, 46)
    toptut = _uc_top(s, UC_TIZZA, {p: (UC_TIZZA[0], UC_TIZZA[1] + d) for p, d in ko.items()})
    nuqta = _uc_nuqtalar([s.pop(12, 94, kalit=True), s.pop(32, 94, kalit=True), s.pop(52, 94, kalit=False)])
    pf = pufak(*UC_PF, 86, 44, dum=(-62, 46), ich=nuqta, style=s.mayin((8, 94)))
    return s.svg(fon + ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + toptut + bola.qol_svg('ch') + bola.qol_svg('ong') + pf
                 + chaqna(s, [(UC_TIZZA[0] - 28, 196, 0.6), (UC_TIZZA[0] + 26, 190, 0.7)], 56, 70))


@sahna('a_uch', 2)
def a_uch_2():
    """«…uch!» — uchinchi nuqta chiqqanda bola toʻpni dumalatadi; toʻp onaga yetib boradi, ona toʻxtatadi.
    Ikkalasi kuladi."""
    s = Sahna(8)
    ona, bola, fon = _uc_sahna(s)
    ona.gapir(4, 10, qadam=6).gapir(14, 20, qadam=6).gapir(26, 32, qadam=6).kul(34, 99)
    ch, ong = _uc_tut(bola, {30: (UC_TIZZA[0] - UC_R + 1, UC_TIZZA[1]), 34: (234, 242), 38: (234, 242), 46: 'dam', 100: 'dam'},
                      {30: (UC_TIZZA[0] + UC_R - 1, UC_TIZZA[1]), 34: (260, 236), 38: (260, 236), 46: 'dam', 100: 'dam'})
    bola.qol('ch', 'dam', bola._kaft['ch'][1], tomon='past').qol('ong', 'dam', bola._kaft['ong'][1], tomon='past')
    bola.qara(-4, 1, {0: (-4, 1), 34: (-4, 1), 40: (-5, 4), 100: (-5, 4)}).qatlam('qosh_baland', 0, 28).kul(30, 99)
    tox = (UC_TOX, UC_POL)
    ust = (UC_TOX - 2, UC_POL - UC_R - 2)
    ona.qol('ong', 'dam', _mh(ona, {0: 'dam', 48: 'dam', 56: ust, 76: ust, 84: 'dam', 100: 'dam'}), tomon='past')
    b = _dumala_burchak(236, UC_TOX)
    yol = {0: UC_TIZZA, 30: UC_TIZZA, 34: (236, UC_POL), 56: tox, 96: tox, 100: tox}
    kalit = (178, UC_POL)
    toptut = _uc_top(s, kalit, yol, b / 2, {0: 0, 34: 0, 56: b, 100: b})
    korin = s.harakat(O(1), {0: O(0), 3: O(1), 95: O(1), 99: O(0), 100: O(0)}, ease='linear')
    nuqta = _uc_nuqtalar([s.pop(4, 94, kalit=True), s.pop(14, 94, kalit=True), s.pop(26, 94, kalit=True)])
    pf = pufak(*UC_PF, 86, 44, dum=(-62, 46), ich=nuqta, style=s.mayin((2, 94)))
    iz = nuqtali(222, YER + 12, 150, YER + 12, 'bir', s.mayin((34, 60)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + f'<g {korin}>{toptut}</g>' + iz
                 + bola.qol_svg('ch') + bola.qol_svg('ong') + ona.qol_svg('ong') + pf
                 + chaqna(s, [(UC_PF[0] + 30, UC_PF[1] - 26, 0.8)], 26, 40)
                 + yurak(176, 150, 1.1, s.suz(58, 92, dy=-16, kalit=False)))


@sahna('a_uch', 3)
def a_uch_3():
    """Bola «bir»dayoq dumalatib yuboradi. Ona kulib toʻpni qaytaradi: «Yana bir marta, uchni kutamiz»
    (pufakda uchta nuqta, uchinchisi halqada). Bola toʻpni olib, yana tizzasiga qoʻyadi."""
    s = Sahna(8.4)
    ona, bola, fon = _uc_sahna(s)
    ona.gapir(6, 12, qadam=6).gapir(52, 68, qadam=7).kul(40, 99)
    ch0, ong0 = (UC_TIZZA[0] - UC_R + 1, UC_TIZZA[1]), (UC_TIZZA[0] + UC_R - 1, UC_TIZZA[1])
    QAYT = 238                                          # qaytgan toʻp bola oyogʻi oldida toʻxtaydi
    tut_ust = (QAYT - 4, UC_POL - UC_R - 1)
    _uc_tut(bola, {14: ch0, 18: (234, 242), 22: (234, 242), 30: 'dam', 70: 'dam', 76: tut_ust, 80: tut_ust, 88: ch0},
            {14: ong0, 18: (260, 236), 22: (260, 236), 30: 'dam', 80: 'dam', 88: ong0})
    bola.qol('ch', 'dam', bola._kaft['ch'][1], tomon='past').qol('ong', 'dam', bola._kaft['ong'][1], tomon='past')
    bola.qara(-4, 1, {0: (-4, 1), 18: (-4, 1), 22: (-5, 4), 74: (-5, 4), 78: (-4, 1), 100: (-4, 1)}).kul(4, 99)
    ust = (UC_TOX - 2, UC_POL - UC_R - 2)
    it = (UC_TOX + 16, UC_POL - UC_R + 2)
    ona.qol('ong', 'dam', _mh(ona, {0: 'dam', 32: 'dam', 40: ust, 48: ust, 54: it, 60: 'dam', 100: 'dam'}), tomon='past')
    b1 = _dumala_burchak(236, UC_TOX)
    b2 = _dumala_burchak(UC_TOX, QAYT)
    yol = {0: UC_TIZZA, 16: UC_TIZZA, 20: (236, UC_POL), 40: (UC_TOX, UC_POL), 50: (UC_TOX, UC_POL), 72: (QAYT, UC_POL),
           80: (QAYT, UC_POL), 88: UC_TIZZA, 100: UC_TIZZA}
    toptut = _uc_top(s, (190, UC_POL), yol, b1 + b2 * 0.6, {0: 0, 20: 0, 40: b1, 50: b1, 72: b1 + b2, 100: b1 + b2})
    sanoq = pufak(*UC_PF, 86, 44, dum=(-62, 46), style=s.mayin((4, 40), kalit=False),
                  ich=_uc_nuqtalar([s.pop(6, 40, kalit=False), 'opacity="0"', 'opacity="0"']))
    kut = pufak(*UC_PF, 86, 44, dum=(-62, 46), style=s.mayin((50, 94)),
                ich=_uc_nuqtalar(['', '', ''], uchinchi_halqa=s.mayin((56, 90))))
    iz = nuqtali(150, YER + 12, 222, YER + 12, 'bir', s.mayin((52, 74)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + toptut + iz
                 + bola.qol_svg('ch') + bola.qol_svg('ong') + ona.qol_svg('ong') + sanoq + kut)


# ---------------- t_qisqich: Kir qisqich ----------------
# Stolda tepasi kesilgan shaffof idish (kesilgan cheti sariq lenta bilan yopilgan) va kir qisqichlar.

QS_W, QS_H = 18, 13                      # idish yarim eni va yarim boʻyi: past, ogʻzi keng
QS_B = (200, XT_UST - QS_H)              # idish markazi (stolda)
QS_RANG = (QUYOSH, ANOR, KUBIK, MUHIT, JAMIYAT)
QS_K = 1.2                               # qisqich kattaligi
QS_YOT = XT_UST - 4.5 * QS_K             # stolda yotgan qisqich markazi


def _qisqich(rang, st=''):
    """Kir qisqich (tik): (0, 0) — oʻrtasi, uzunligi 26 * QS_K; tepada prujina."""
    return (f'<g {st}><g transform="scale({QS_K})"><rect x="-4.5" y="-13" width="9" height="26" rx="3.5" fill="{rang}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M0 3 V12" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-3" r="3.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.5"/></g></g>')


def _qs_joy(x, y, burchak, rang, st=''):
    return f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak})">{_qisqich(rang, st)}</g>'


def _butilka(ichi=''):
    """Tepasi kesilgan shaffof idish: (0, 0) — markazi; ogʻzi y = -QS_H da. ichi — ichidagi narsalar."""
    w, h = QS_W, QS_H
    orqa = f'<ellipse cx="0" cy="{-h}" rx="{w}" ry="5" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2"/>'
    tana = (f'<path d="M{-w} {-h} V{h - 5} Q{-w} {h} {-w + 5} {h} H{w - 5} Q{w} {h} {w} {h - 5} V{-h} A{w} 5 0 0 1 {-w} {-h} Z" '
            f'fill="{AQL_FON}" fill-opacity="0.5" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>')
    lenta = (f'<path d="M{-w} {-h} A{w} 5 0 0 0 {w} {-h}" fill="none" stroke="{QUYOSH}" stroke-width="5.5"/>'
             f'<ellipse cx="0" cy="{-h}" rx="{w}" ry="5" fill="none" stroke="{SIYOH}" stroke-width="1.8"/>')
    yalt = f'<path d="M{-w + 5} {-h + 8} V{h - 6}" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" opacity="0.85"/>'
    return orqa + ichi + tana + lenta + yalt


QS_ICH = ((-5, 7, 78, ANOR), (5, 3, 104, KUBIK), (0, -2, 86, MUHIT), (-3, 10, 96, JAMIYAT))   # idish ichidagi qisqichlar (x, y, burchak)


def _qs_ichi(nechta, st=''):
    return f'<g {st}>' + ''.join(_qs_joy(x, y, b, r) for x, y, b, r in QS_ICH[:nechta]) + '</g>'


def _qs_tushadi(s, a, b, P0, P1, r0, r1, rang, kalit=False):
    """Qoʻldan tushgan qisqich: a..b da P0 dan P1 ga tushadi, keyin oʻsha yerda qoladi."""
    return (f'<g {s.korin((a, 96), kalit=kalit)}>'
            + _yur_bur(s, P1, {0: P0, a: P0, b: P1, 100: P1}, r1, {0: r0, a: r0, b: r1, 100: r1}, _qisqich(rang)) + '</g>')


def _qs_qolda(s, odam, yon, rang, a, b, burilish, ko, kalit=False):
    """Kaftdagi qisqich (tepasidan ushlangan): olinganda yotgan holatdan tik holatga buriladi."""
    ich = f'<g {s.bur(0, {0: burilish, a: burilish, b: 0, 100: 0}, nuqta=(0, 0))}>{_qisqich(rang)}</g>'
    return _qolda(s, odam, yon, f'<g transform="translate(0 12)">{ich}</g>', ko=ko, kalit=kalit)


def _mini_butilka(tashqarida=False):
    ichi = '' if tashqarida else _qs_joy(0, 3, 80, ANOR)
    tash = _qs_joy(32, 0, 0, ANOR) if tashqarida else ''
    dx = -10 if tashqarida else 0
    return f'<g transform="translate({dx} 0) scale(0.8)">{_butilka(ichi)}{tash}</g>'


@sahna('t_qisqich', 1)
def t_qisqich_1():
    """Ona qisqichni idish ogʻzidan tushirib koʻrsatadi; keyin bola oʻzi soladi. Ona har birini sekin sanaydi:
    pufakda bitta, keyin ikkita nuqta."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    og = QS_B[1] - QS_H                                         # idish ogʻzi
    OP, BP = (150, QS_YOT), (232, QS_YOT)                       # ona va bola olgan qisqichlar (stolda)
    O_ust, B_ust = (196, og - 14), (208, og - 10)
    yol = {0: 'dam', 4: 'dam', 10: (OP[0], OP[1] - 10), 12: (OP[0], OP[1] - 10), 20: O_ust, 24: O_ust, 32: 'dam', 100: 'dam'}
    ona.qol('ong', 'dam', _mh(ona, yol), tomon='past')
    by = {0: 'dam', 38: 'dam', 46: (BP[0], BP[1] - 10), 48: (BP[0], BP[1] - 10), 56: B_ust, 60: B_ust, 68: 'dam', 100: 'dam'}
    bola.qol('ch', bola.mahalliy(*B_ust), _mh(bola, by), tomon='past')
    ona.gapir(26, 32, qadam=6).gapir(62, 68, qadam=6).kul(28, 99)
    bola.qara(-4, 2, {0: (-5, 1), 24: (-5, 1), 30: (-4, 4), 100: (-4, 4)}).kul(62, 99).qis(40, 80)
    stolda = (_qs_joy(*OP, 90, QS_RANG[1], s.korin((0, 12), (96, 100), kalit=False)) + _qs_joy(166, QS_YOT, 84, QS_RANG[2])
              + _qs_joy(*BP, 95, QS_RANG[0], s.korin((0, 48), (96, 100), kalit=False)) + _qs_joy(250, QS_YOT, 86, QS_RANG[3]))
    ona_qolda = _qs_qolda(s, ona, 'ong', QS_RANG[1], 12, 18, 90, [(12, 24)])
    bola_qolda = _qs_qolda(s, bola, 'ch', QS_RANG[0], 48, 54, 95, [(48, 60)], kalit=True)
    # idish ichiga tushish (idish markaziga nisbatan)
    tush1 = _qs_tushadi(s, 24, 30, (O_ust[0] - QS_B[0], O_ust[1] + 12 - QS_B[1]), (-5, 5), 0, 80, QS_RANG[1], kalit=True)
    tush2 = _qs_tushadi(s, 60, 66, (B_ust[0] - QS_B[0], B_ust[1] + 12 - QS_B[1]), (5, 3), 0, 104, QS_RANG[0])
    idish = f'<g transform="translate({QS_B[0]} {QS_B[1]})">{_butilka(tush1 + tush2)}</g>'
    nuqta = _uc_nuqtalar([s.pop(26, 94, kalit=True), s.pop(62, 94, kalit=False)])
    pf = pufak(170, 64, 64, 42, dum=(-40, 46), ich=f'<g transform="translate(10 0)">{nuqta}</g>', style=s.mayin((24, 94)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xt_stol() + stolda + idish
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + ona_qolda + bola_qolda + pf)


@sahna('t_qisqich', 2)
def t_qisqich_2():
    """Ona idishni koʻtarib toʻnkaradi — qisqichlar stolga sochiladi. Avval pufakda «ichida» (idish ichida qisqich),
    keyin «tashqarida» (qisqich idish yonida). Bola qarsak chaladi."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    L = (194, 170)
    ona.qol('ong', ona.mahalliy(*L), _mh(ona, {0: 'dam', 8: 'dam', 14: QS_B, 24: L, 62: L, 72: QS_B, 78: 'dam', 100: 'dam'}), tomon='past')
    ona.gapir(8, 20, qadam=6).gapir(46, 58, qadam=6).kul(36, 99)
    chapak(bola, 42, 62, marta=3, y=-38, keng=12)
    bola.qara(-4, 2, {0: (-4, 2), 30: (-4, 2), 36: (-4, 5), 100: (-4, 5)}).kul(36, 99)
    yol = {0: QS_B, 14: QS_B, 24: L, 62: L, 72: QS_B, 100: QS_B}
    idish = _yur_bur(s, L, yol, 180, {0: 0, 24: 0, 34: 180, 54: 180, 62: 360, 100: 360},
                     _butilka(_qs_ichi(4, s.korin((0, 34), (96, 100), kalit=False))))
    ogiz = (L[0], L[1] + QS_H)
    sochil = ''.join(_qs_tushadi(s, 34 + 3 * i, 44 + 3 * i, ogiz, (x, QS_YOT), 0, b, r, kalit=True)
                     for i, (x, b, r) in enumerate(((158, 80, ANOR), (176, 100, KUBIK), (220, 74, MUHIT), (240, 95, JAMIYAT))))
    pf1 = pufak(172, 62, 58, 46, dum=(-36, 50), ich=_mini_butilka(), style=s.mayin((6, 30), kalit=False))
    pf2 = pufak(172, 62, 70, 46, dum=(-36, 50), ich=_mini_butilka(True), style=s.mayin((44, 90)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _xt_stol() + sochil + idish
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong') + pf1 + pf2
                 + chaqna(s, [(150, 196, 0.6), (250, 190, 0.7)], 44, 60))


@sahna('t_qisqich', 3)
def t_qisqich_3():
    """Ona qisqichlarni kosa chetiga qistiradi; bola ularni birma-bir tortib olib, kosaga tashlaydi."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    K, KK = (216, KS_TY), 1.2
    orqa, old = _kosa_qism('katta')
    jt = lambda ich: f'<g transform="translate({K[0]} {K[1]}) scale({KK})">{ich}</g>'
    # ona birinchi qisqichni chetga bosib qistiradi
    P1 = (198, 205)
    bos0, bos1 = (P1[0], P1[1] - 22), (P1[0], P1[1] - 13)
    ona.qol('ong', 'dam', _mh(ona, {0: 'dam', 4: 'dam', 10: bos0, 16: bos1, 20: bos1, 28: 'dam', 100: 'dam'}), tomon='past')
    p1 = _yur_bur(s, P1, {0: (P1[0], P1[1] - 9), 10: (P1[0], P1[1] - 9), 16: P1, 100: P1}, 0, None, _qisqich(QS_RANG[0]))
    # bola 2- va 3-qisqichni tortib oladi va kosaga tashlaydi
    P3, P2 = (234, 205), (216, 207)
    qol_yol = {0: 'dam'}
    rimda, qolda, ichiga = '', '', ''
    for (P, a, rang, tush) in ((P2, 24, QS_RANG[2], (212, 182)), (P3, 54, QS_RANG[1], (220, 182))):
        ush, tep = (P[0], P[1] - 12), (P[0], P[1] - 26)
        qol_yol.update({a: 'dam', a + 6: ush, a + 8: ush, a + 14: tep, a + 20: tush, a + 22: tush, a + 28: 'dam'})
        rimda += f'<g {s.korin((0, a + 8), (96, 100), kalit=(a != 24))}>{_qs_joy(*P, 0, rang)}</g>'
        m = lambda v: (v[0], v[1] + 12)
        qolda += f'<g {s.korin((a + 8, a + 22), kalit=(a == 24))}>' + _yur_bur(
            s, m(tep), {0: P, a + 8: P, a + 14: m(tep), a + 20: m(tush), 100: m(tush)}, 0, None, _qisqich(rang)) + '</g>'
        ichiga += f'<g {s.korin((a + 22, 96), kalit=False)}>' + _yur_bur(
            s, (tush[0] - 2, K[1] - 12), {0: m(tush), a + 22: m(tush), a + 28: (tush[0] - 2, K[1] - 12), 100: (tush[0] - 2, K[1] - 12)},
            70, {0: 0, a + 22: 0, a + 28: 70, 100: 70}, _qisqich(rang)) + '</g>'
    qol_yol[100] = 'dam'
    bola.qol('ch', bola.mahalliy(P2[0], P2[1] - 26), _mh(bola, qol_yol), tomon='past')
    ona.gapir(38, 44, qadam=6).gapir(68, 74, qadam=6).kul(20, 99)
    bola.qara(-4, 3).qatlam('qosh_baland', 26, 36).kul(36, 99).qis(48, 80)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xt_stol() + jt(orqa) + ichiga + jt(old)
                 + p1 + rimda + ona.qol_svg('ong') + bola.qol_svg('ch') + qolda
                 + chaqna(s, [(182, 170, 0.6), (250, 164, 0.7)], 82, 96))


# ---------------- a_yarim: Ikki boʻlakli rasm ----------------
# Kartonga yopishtirilgan mushuk rasmi stolda tik turibdi; oʻrtasidan toʻgʻri kesilgan.

YR_E, YR_B = 84, 64
YR_C = (186, XT_UST - YR_B / 2)          # butun rasm markazi (stolda)


def _mushuk_rasm():
    """Rasm (karton markazi 0, 0): sariq fonda mushuk yuzi."""
    w, h = YR_E / 2, YR_B / 2
    fon = f'<rect x="{-w}" y="{-h}" width="{YR_E}" height="{YR_B}" rx="5" fill="{QUYOSH_OCH}"/>'
    quloq = ''.join(f'<path d="M{z * 8} -11 L{z * 19} -24 L{z * 19} -4 Z" fill="{TANA}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
                    for z in (-1, 1))
    bosh = f'<ellipse cx="0" cy="3" rx="21" ry="17" fill="{TANA}" stroke="{SIYOH}" stroke-width="2"/>'
    koz = ''.join(f'<circle cx="{z * 7.5}" cy="0" r="2.5" fill="{SIYOH}"/>' for z in (-1, 1))
    burun = f'<path d="M-2.8 6 H2.8 L0 9 Z" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="1.2" stroke-linejoin="round"/>'
    ogiz = f'<path d="M-4.5 12 Q-2.2 14.5 0 11.5 Q2.2 14.5 4.5 12" fill="none" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round"/>'
    moylov = ''.join(f'<path d="M{z * 10} {y0} L{z * 26} {y1}" stroke="{SIYOH}" stroke-width="1.3" stroke-linecap="round"/>'
                     for z in (-1, 1) for y0, y1 in ((8, 5), (11, 12)))
    return fon + quloq + bosh + koz + burun + ogiz + moylov


def _butun_rasm():
    w, h = YR_E / 2, YR_B / 2
    return _mushuk_rasm() + f'<rect x="{-w}" y="{-h}" width="{YR_E}" height="{YR_B}" rx="5" fill="none" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'


def _yarim(s, yon):
    """Rasmning yarmi: yon -1 — chap, +1 — oʻng. (0, 0) — boʻlak markazi."""
    w, h = YR_E / 2, YR_B / 2
    x0 = -w if yon < 0 else 0
    kid = s.yangi_id('kes')
    return (f'<g transform="translate({w / 2 if yon < 0 else -w / 2:g} 0)">'
            f'<clipPath id="{kid}"><rect x="{x0:g}" y="{-h:g}" width="{w:g}" height="{YR_B}"/></clipPath>'
            f'<g clip-path="url(#{kid})">{_mushuk_rasm()}</g>'
            f'<rect x="{x0:g}" y="{-h:g}" width="{w:g}" height="{YR_B}" rx="3" fill="none" stroke="{SIYOH}" stroke-width="{KONTUR}"/></g>')


def _jt2(P, ich, style=''):
    return f'<g transform="translate({n(float(P[0]))} {n(float(P[1]))})"><g {style}>{ich}</g></g>'


def _mini_mushuk(k=0.5):
    return f'<g transform="scale({k})">{_butun_rasm()}</g>'


@sahna('a_yarim', 1)
def a_yarim_1():
    """Butun rasm stolda turibdi. Ona uni koʻrsatib nomlaydi: «Bu — mushuk» (pufakda mushuk). Bola qarab, kuladi."""
    s = Sahna(8)
    ona, bola, fon = _xt_sahna(s)
    teg = (YR_C[0] - 22, YR_C[1] + 2)
    ona.qol('ong', ona.mahalliy(*teg), _mh(ona, {0: 'dam', 8: 'dam', 16: teg, 60: teg, 68: 'dam', 100: 'dam'}), tomon='past')
    ona.gapir(18, 36, qadam=6).kul(40, 99)
    bola.qara(-4, 4).qatlam('qosh_baland', 14, 30).kul(32, 99).qis(50, 80)
    pf = pufak(176, 62, 64, 50, dum=(-44, 50), ich=_mini_mushuk(0.55), style=s.mayin((16, 72)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _xt_stol() + _jt2(YR_C, _butun_rasm())
                 + ona.qol_svg('ong') + pf + chaqna(s, [(YR_C[0] + 30, YR_C[1] - 42, 0.7), (YR_C[0] - 40, YR_C[1] - 36, 0.6)], 34, 54))


@sahna('a_yarim', 2)
def a_yarim_2():
    """Ona chap yarmini surib, ikki boʻlakni ajratadi va soʻraydi: «Mushukni yana butun qilamizmi?»
    (pufakda butun mushuk va kutish). Bola qiziqib, oʻng boʻlakka qoʻl choʻzadi."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    w = YR_E / 4
    CH0, CH1 = (YR_C[0] - w, YR_C[1]), (YR_C[0] - w - 20, YR_C[1])
    ONG = (YR_C[0] + w, YR_C[1])
    q0, q1 = (CH0[0], CH0[1] + 6), (CH1[0], CH1[1] + 6)
    ona.qol('ong', 'dam', _mh(ona, {0: 'dam', 6: 'dam', 12: q0, 14: q0, 26: q1, 30: q1, 38: 'dam', 100: 'dam'}), tomon='past')
    ona.gapir(36, 50, qadam=6).qatlam('qosh_baland', 34, 62).kul(64, 99)
    cho = (ONG[0] + 8, ONG[1] + 6)
    bola.qol('ch', 'dam', _mh(bola, {0: 'dam', 66: 'dam', 74: cho, 90: cho, 96: 'dam', 100: 'dam'}), tomon='past')
    bola.qara(-4, 4).qatlam('qosh_baland', 28, 56).kul(60, 99)
    chap = f'<g {s.yur(CH1, {0: CH0, 14: CH0, 26: CH1, 96: CH1, 100: CH0})}>{_yarim(s, -1)}</g>'
    ong = _jt2(ONG, _yarim(s, 1))
    pf = pufak(178, 62, 72, 50, dum=(-46, 50), ich=f'<g transform="translate(-8 0)">{_mini_mushuk(0.5)}</g>', style=s.mayin((34, 92)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xt_stol() + chap + ong
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + pf + kutish(s, 200, 64, 40, 80))


@sahna('a_yarim', 3)
def a_yarim_3():
    """Bola oʻng boʻlakni oladi — u teskari. Ona boʻlakni burishga yordam beradi (egri strelka), bola uni
    chap yarmi yoniga suradi: mushuk yana butun. Ona maqtaydi (pufakda yurak)."""
    s = Sahna(8.4)
    ona, bola, fon = _xt_sahna(s)
    w = YR_E / 4
    L = (166, YR_C[1])
    R1 = (L[0] + 2 * w, YR_C[1])
    R0, P = (236, YR_C[1]), (204, YR_C[1] - 8)
    ush = lambda c: (c[0] + 10, c[1] + 6)
    by = {0: 'dam', 6: 'dam', 14: ush(R0), 26: ush(P), 30: ush(P), 36: 'dam', 44: 'dam', 50: ush(P), 62: ush(R1), 66: ush(R1), 72: 'dam', 100: 'dam'}
    bola.qol('ch', 'dam', _mh(bola, by), tomon='past')
    bola.qara(-4, 4).qatlam('qosh_baland', 10, 30).kul(36, 99).qis(50, 80)
    ona.qol('ong', ona.mahalliy(*P), _mh(ona, {0: 'dam', 22: 'dam', 28: P, 46: P, 54: 'dam', 100: 'dam'}), tomon='past')
    ona.gapir(30, 40, qadam=6).gapir(68, 82, qadam=7).kul(26, 99)
    bolak = _yur_bur(s, P, {0: R0, 14: R0, 26: P, 50: P, 62: R1, 96: R1, 100: R0}, 180,
                     {0: 180, 32: 180, 46: 360, 96: 360, 100: 180}, _yarim(s, 1))
    yoy = _yoy_strelka(P[0] - 22, P[1] - 38, P[0] + 2, P[1] - 66, P[0] + 26, P[1] - 38, style=s.mayin((26, 48)))
    halqa = _halqa((L[0] + R1[0]) / 2, YR_C[1], 52, 40, s.mayin((64, 92), kalit=False))
    pf = pufak(150, 62, 52, 44, dum=(-22, 48), ich=yurak(0, 0, 1.5), style=s.mayin((66, 94), kalit=False))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xt_stol() + _jt2(L, _yarim(s, -1)) + bolak
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + yoy + halqa + pf
                 + chaqna(s, [(R1[0] + 28, YR_C[1] - 40, 0.7), (L[0] - 30, YR_C[1] - 36, 0.6)], 64, 80))
