"""12–24 oylikdan boshlanadigan oʻyinlar: t_itar, a_sol, a_nomla, a_kitob12, t_dumalat, a_minora, t_pufak,
a_kengaytir, j_yigishtir, j_yordamchi, q_mehr, a_goyo, t_chiz.
Bu yoshda bola tik turadi va yuradi: `Kichkintoy` (tik) va `Chaqaloq(soch='kalta')` (oʻtirgan)."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y09_12 import _koz_kor


def _yurish(s, bola, a, b, dx, qadam=4, dy=0, kalit=0.0):
    """Tik turgan bola a..b oraligʻida dx ga yuradi: oyoqlar navbat bilan koʻtariladi, tana yengil
    chayqaladi. Tashqi guruh uchun uslub qaytaradi (bola shu guruh ichida chiziladi).
    kalit: harakatsiz rasmda yoʻlning qaysi ulushida turadi (0 — boshida, 1 — oxirida)."""
    d = (b - a) / qadam
    yol, ch, ong, chay = {0: (0, 0), a: (0, 0)}, {0: T('none'), a: T('none')}, {0: T('none'), a: T('none')}, {0: 0, a: 0}
    for i in range(qadam):
        t = a + d * i
        oyoq = ch if i % 2 == 0 else ong
        boshqa = ong if i % 2 == 0 else ch
        oyoq[t + d * 0.5] = T(f'translate({n(dx / qadam * 0.25)}px,-6px)')
        oyoq[t + d] = boshqa[t + d * 0.5] = boshqa[t + d] = T('none')
        boshqa[t + d * 0.5] = T('none')
        yol[t + d * 0.5] = (dx * (i + 0.5) / qadam, -2)
        yol[t + d] = (dx * (i + 1) / qadam, 0)
        chay[t + d * 0.5] = 3 if i % 2 == 0 else -3
        chay[t + d] = 0
    for k in (ch, ong):
        k[100] = T('none')
    yol[100], chay[100] = (dx, 0), 0
    bola.qism('oyoq_ch', s.harakat(T('none'), ch, ease='ease-in-out'))
    bola.qism('oyoq_ong', s.harakat(T('none'), ong, ease='ease-in-out'))
    bola.qism('tana', s.bur(0, chay, nuqta=(0, -30)))
    return s.sur((dx * kalit, dy), {p: (v[0], v[1] + dy) for p, v in yol.items()}, ease='linear')


# ---------------- t_itar: Itarib yurish ----------------

IT_X, IT_K = 248, 1.1          # bola turgan joy
IT_GRIP = (0, -47)             # dasta ushlagichi (bola koordinatasida): ikki qoʻl shu yerda


def _itar_bola(s, x=IT_X):
    """Bola aravachaning dastasini ikki qoʻllab ushlagan."""
    bola = Kichkintoy(s, x, k=IT_K)
    gx, gy = IT_GRIP
    bola.qol('ch', (gx - 7, gy)).qol('ong', (gx + 7, gy))
    return bola


def _itarma_bola(bola, ax_nisbiy=-58, gildirak=''):
    """Aravacha bola dastasidan ax_nisbiy px chapda (sahna px). Dasta uchi bola ushlagichida."""
    gx, gy = bola.sahnaga(*IT_GRIP)
    ax = bola.x + ax_nisbiy
    return itarma(ax, YER, dasta=(gx - ax, gy - YER), gildirak=gildirak), ax


def _aylan(s, a, b, marta):
    """Gʻildirak aylanishi: a..b oraligʻida `marta` aylanish (chapga yurganda manfiy)."""
    return s.harakat(T('rotate(0deg)'), {0: T('rotate(0deg)'), a: T('rotate(0deg)'), b: T(f'rotate({360 * marta:.0f}deg)'),
                                         100: T(f'rotate({360 * marta:.0f}deg)')}, ease='linear')


@sahna('t_itar', 1)
def t_itar_1():
    """Ona aravachani bolaga dumalatadi; bola dastani ushlab, onasi tomon yuradi."""
    s = Sahna(8)
    ona = Ona(s, 56, k=0.96).qara(4, 2).kul(70, 99)
    # ona aravachani oldinga itaradi (oʻng qoʻl dastada), keyin qoʻyib yuboradi
    bola = _itar_bola(s)
    gx, gy = bola.sahnaga(*IT_GRIP)
    ax0, ax1 = 118, IT_X - 58                     # aravacha: onadan bolaga
    dasta = (gx - ax1, gy - YER)
    ona_qol = (ax0 - 34, YER - 24)              # aravachaning orqa cheti
    ona.qol('ong', ona_qol, {0: ona_qol, 8: ona_qol, 16: (ona_qol[0] + 20, ona_qol[1]), 24: 'dam', 100: 'dam'},
            sahnada=True, tomon='past')
    # bola: 0–24 qoʻllari pastda, 24–32 dastani ushlaydi, 36–80 onasi tomon yuradi
    ushla = {0: 'dam', 26: 'dam', 32: (IT_GRIP[0] - 7, IT_GRIP[1]), 100: (IT_GRIP[0] - 7, IT_GRIP[1])}
    bola.qol('ch', (IT_GRIP[0] - 7, IT_GRIP[1]), ushla)
    bola.qol('ong', (IT_GRIP[0] + 7, IT_GRIP[1]), {p: (v if v == 'dam' else (IT_GRIP[0] + 7, IT_GRIP[1])) for p, v in ushla.items()})
    bola.qara(-4, 2, {0: (-4, 4), 30: (-4, 4), 36: (-4, 0), 100: (-4, 0)}).kul(36, 99)
    yur = _yurish(s, bola, 36, 80, -40, qadam=4, kalit=0)
    # aravacha: 8–24 onadan bolaga dumalaydi, 36–80 bola bilan birga yuradi
    ar_sur = s.sur((0, 0), {0: (ax0 - ax1, 0), 8: (ax0 - ax1, 0), 16: (ax0 + 20 - ax1, 0), 26: (0, 0), 36: (0, 0), 80: (-40, 0), 100: (-40, 0)}, ease='ease-in-out')
    ar_svg = itarma(ax1, YER, dasta=dasta, gildirak=s.harakat(T('none'), {0: T('rotate(0deg)'), 8: T('rotate(0deg)'), 24: T('rotate(420deg)'),
                                                                            36: T('rotate(420deg)'), 80: T('rotate(100deg)'), 100: T('rotate(100deg)')}))
    korin = _koz_kor(s, 0, 100, 3)
    return s.svg(soya(56, 50) + ona.chiz(qolsiz=('ong',))
                 + f'<g {korin}><g {yur}>{soya(IT_X, 22)}{bola.chiz(qolsiz=("ch", "ong"))}</g>'
                 + f'<g {ar_sur}>{ar_svg}</g><g {yur}>{bola.qol_svg("ch")}{bola.qol_svg("ong")}</g></g>'
                 + ona.qol_svg('ong')
                 + chaqna(s, [(120, 150, 0.9), (150, 128, 0.7)], 82, 99))


def _egik(ona, X, Y, burchak):
    """Sahna nuqtasi -> ona egilganda (burchak) qoʻl koordinatasi: egilish kadrlarida kaft shu nuqtaga tushadi."""
    eski = ona._egil
    ona._egil = burchak
    v = ona.mahalliy(X, Y)
    ona._egil = eski
    return v


def tokcha(x, y, eni=64):
    """Devordagi tokcha (yuqorida, bola yetmaydigan joy). (x, y) — taxta ustining oʻrtasi."""
    w = eni / 2
    return (''.join(f'<path d="M{x + z * (w - 10)} {y + 6} V{y + 22} L{x + z * (w - 22)} {y + 6}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>' for z in (-1, 1))
            + f'<rect x="{x - w}" y="{y}" width="{eni}" height="8" rx="3" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>')


def _oram(x, y, style=''):
    """Oʻralgan sim (halqa-halqa) va osilgan vilkasi."""
    return (f'<g transform="translate({x} {y})"><g {style}>'
            + ''.join(f'<ellipse cx="{dx}" cy="-9" rx="11" ry="9" fill="none" stroke="{SIYOH}" stroke-width="7.5"/>'
                      f'<ellipse cx="{dx}" cy="-9" rx="11" ry="9" fill="none" stroke="{KULRANG}" stroke-width="3"/>' for dx in (-4, 0, 4))
            + f'<path d="M12 -6 Q20 2 18 10" fill="none" stroke="{SIYOH}" stroke-width="7.5" stroke-linecap="round"/>'
              f'<path d="M12 -6 Q20 2 18 10" fill="none" stroke="{KULRANG}" stroke-width="3" stroke-linecap="round"/>'
              f'<rect x="12" y="9" width="12" height="9" rx="2.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/></g></g>')


@sahna('t_itar', 2)
def t_itar_2():
    """Ona yoʻldagi simni olib, baland tokchaga qoʻyadi; bola aravacha bilan boʻshagan yoʻldan yuradi."""
    s = Sahna(9)
    ona = Ona(s, 56, k=0.96).qara(4, 2, {0: (4, 2), 8: (4, 4), 28: (4, 4), 34: (4, -3), 42: (4, -3), 48: (4, 2), 100: (4, 2)}).kul(70, 99)
    EG = 22
    ona.egil(0, {0: 0, 8: 0, 18: EG, 26: EG, 34: 0, 100: 0})
    SIM_X = 142
    olish, TOK = (110, 250), (122, 118)
    # kaft: egilib simning uchini oladi (18–26), tokchaga koʻtaradi (34–42), qaytadi
    yol = {0: 'dam', 8: 'dam', 18: _egik(ona, *olish, EG), 26: _egik(ona, *olish, EG), 34: _egik(ona, TOK[0] - 2, TOK[1] - 4, 0),
           42: _egik(ona, TOK[0] - 2, TOK[1] - 4, 0), 50: 'dam', 100: 'dam'}
    ona.qol('ong', 'dam', yol)
    oram = ona.kaftda('ong', _oram(0, 0), siljish=(0, 4))
    oram_qolda = f'<g {s.korin((26, 42), kalit=False)}>{oram}</g>'
    oram_tokchada = _oram(TOK[0] - 2, TOK[1], s.korin((42, 96)))
    sim_yerda = sim(SIM_X, YER, 70, s.harakat(O(0), {0: O(0), 4: O(1), 26: O(1), 26.01: O(0), 100: O(0)}, ease='linear'))
    # bola aravacha bilan kutadi, sim olingach yuradi
    bola = _itar_bola(s, 270)
    bola.qara(-4, 1).kul(70, 99)
    yur = _yurish(s, bola, 50, 88, -48, qadam=4, kalit=0)
    ar, ax = _itarma_bola(bola, gildirak=s.harakat(T('none'), {0: T('none'), 50: T('none'), 88: T('rotate(-300deg)'), 100: T('rotate(-300deg)')}, ease='linear'))
    belgi = nuqtali(224, 274, 150, 274, strelka='bir', style=s.mayin((42, 92), kalit=True))
    korin = _koz_kor(s, 0, 100, 3)
    return s.svg(tokcha(TOK[0], TOK[1]) + oram_tokchada + sim_yerda + soya(56, 50) + ona.chiz(qolsiz=('ong',)) + belgi
                 + f'<g {korin}><g {yur}>{soya(270, 22)}{bola.chiz(qolsiz=("ch", "ong"))}{ar}{bola.qol_svg("ch")}{bola.qol_svg("ong")}</g></g>'
                 + ona.qol_svg('ong') + oram_qolda
                 + chaqna(s, [(198, 180, 0.9), (226, 160, 0.7)], 86, 99))


@sahna('t_itar', 3)
def t_itar_3():
    """Chapda yurgich ustiga taqiq belgisi chiqadi; oʻngda bola aravachani itarib, oʻz oyogʻida yuradi."""
    s = Sahna(8)
    xod = xodunok(82, YER, 1.0)
    belgi = taqiq(82, 214, 46, s.pop(8, 101, kalit=True))
    bola = _itar_bola(s, 292)
    bola.qara(-4, 1).kul(66, 99)
    yur = _yurish(s, bola, 20, 84, -60, qadam=5, kalit=0.6)
    ar, ax = _itarma_bola(bola, gildirak=s.harakat(T('rotate(-200deg)'), {0: T('none'), 20: T('none'), 84: T('rotate(-340deg)'), 100: T('rotate(-340deg)')}, ease='linear'))
    korin = _koz_kor(s, 0, 100, 4)
    return s.svg(soya(82, 50) + xod + belgi
                 + f'<g {korin}><g {yur}>{soya(292, 22)}{bola.chiz(qolsiz=("ch", "ong"))}{ar}{bola.qol_svg("ch")}{bola.qol_svg("ong")}</g></g>'
                 + yurak(236, 120, 1.1, s.suz(70, 99, dy=-16)))


# ---------------- a_sol: Solish va toʻkish ----------------

SOL_I = 150                    # idish oʻrtasi
SOL_EN, SOL_BO = 64, 36


def _strelka(d, uch, burchak):
    """Qalin strelka: d — yoʻl, uch — uchi (x, y), burchak — uchi qaragan yoʻnalish (daraja, 0 — oʻngga)."""
    a = math.radians(burchak)
    q = [(uch[0] - 8 * math.cos(a + z * 0.6), uch[1] - 8 * math.sin(a + z * 0.6)) for z in (-1, 1)]
    bosh = f'M{q[0][0]:.1f} {q[0][1]:.1f} L{uch[0]:.1f} {uch[1]:.1f} L{q[1][0]:.1f} {q[1][1]:.1f}'
    return (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<path d="{bosh}" fill="none" stroke="{SIYOH}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')


def _ich_belgi(ichiga=True):
    """Gap pufagi ichidagi belgi: kichik idish va strelka. ichiga — kubik idishga tushadi; aks holda chiqadi."""
    orqa, old = idish(0 if ichiga else -8, 22, 36, 17)
    if ichiga:
        return kubik(0, -11, 15, QUYOSH, '') + orqa + _strelka('M0 -6 V6', (0, 8), 90) + old
    return orqa + _strelka('M-8 4 Q-8 -14 4 -15', (7, -15), 0) + old + kubik(17, -6, 15, QUYOSH, '')


def _sol_pufak(ichiga, style):
    return pufak(150, 64, 62, 62, dum=(-50, 50), ich=_ich_belgi(ichiga), style=style)


def _sol_sahna(s, bola_x=222):
    ona = Ona(s, 60, k=1.0).qara(4, 3)
    bola = Chaqaloq(s, bola_x, k=1.08, soch='kalta').qara(-4, 3)
    return ona, bola


@sahna('a_sol', 1)
def a_sol_1():
    """Ona kubikni idishga tashlab koʻrsatadi va «Ichiga!» deydi."""
    s = Sahna(7)
    ona, bola = _sol_sahna(s)
    tut, ust = (116, 196), (146, 202)
    ona.qol('ong', ust, {0: tut, 8: tut, 20: ust, 26: ust, 36: 'dam', 78: 'dam', 90: tut, 100: tut}, sahnada=True)
    ona.gapir(26, 54, qadam=9).kul(30, 99)
    bola.kul(30, 99).qis(32)
    qolda = ona.kaftda('ong', kubik(0, 0, 20, QUYOSH, 'doira'), siljish=(0, 16))
    qolda = f'<g {s.harakat(O(1), {0: O(1), 26: O(1), 26.01: O(0), 84: O(0), 92: O(1), 100: O(1)}, ease="linear")}>{qolda}</g>'
    tush = kubik(146, 218, 20, QUYOSH, 'doira', s.harakat(O(0), {0: O(0), 26: O(0), 26.01: O(1), 100: O(1)}, ease='step-end'))
    tush = f'<g {s.sur((0, 0), {0: (0, 0), 26: (0, 0), 34: (0, 40), 100: (0, 40)}, ease="ease-in")}>{tush}</g>'
    orqa, old = idish(SOL_I, YER, SOL_EN, SOL_BO)
    belgi = nuqtali(122, 206, 122, 236, strelka='bir', style=s.mayin((10, 30), kalit=False))
    return s.svg(soya(60, 52) + ona.chiz(qolsiz=('ong',)) + soya(222, 34) + bola.chiz() + soya(SOL_I, 34, 6)
                 + orqa + tush + old + qolda + ona.qol_svg('ong') + _sol_pufak(True, s.mayin((26, 60)))
                 + chaqna(s, [(SOL_I - 14, 218, 0.7), (SOL_I + 18, 212, 0.9)], 32, 50))


SOL_TEP = (176, 214)           # bola kubikni idish ustida ushlab turadi (sahna)


def _bola_kubik(s, bola, ko, kalit=True):
    """Bola chap qoʻlidagi kubik; ko — koʻrinish oraliqlari."""
    k = bola.kaftda('ch', kubik(0, 0, 18, ANOR, 'uchburchak'), siljish=(0, 11))
    return f'<g {s.korin(*ko, kalit=kalit)}>{k}</g>'


def _tushadi(s, x, y, t, chuqur=36, rang=ANOR, shakl='uchburchak', olcham=18):
    """t da qoʻldan tushib, idish ichiga kiradi (old devor ortida yoʻqoladi)."""
    k = kubik(x, y, olcham, rang, shakl, s.harakat(O(0), {0: O(0), t: O(0), t + 0.01: O(1), t + 14: O(1), t + 14.01: O(0), 100: O(0)}, ease='step-end'))
    return f'<g {s.sur((0, 0), {0: (0, 0), t: (0, 0), t + 8: (0, chuqur), 100: (0, chuqur)}, ease="ease-in")}>{k}</g>'


@sahna('a_sol', 2)
def a_sol_2():
    """Ona qoʻli bilan «sening navbating» deydi va kutadi; bola kubikni oʻzi idishga soladi."""
    s = Sahna(8)
    ona, bola = _sol_sahna(s)
    taklif = ona.mahalliy(128, 222)
    # 6–30: kaft bilan bolaga «navbat» beradi; 66–90: qarsak chaladi
    for yon, z in (('ch', -1), ('ong', 1)):
        och, birga = (z * 20, -74), (z * 5, -70)
        yol = {0: 'dam', 62: 'dam', 66: och, 70: birga, 74: och, 78: birga, 82: och, 86: birga, 90: och, 96: 'dam', 100: 'dam'}
        if yon == 'ong':
            yol |= {6: 'dam', 14: taklif, 24: taklif, 32: 'dam'}
        ona.qol(yon, 'dam', dict(sorted(yol.items())))
    ona.kul(62, 99)
    tep = bola.mahalliy(*SOL_TEP)
    bola.qol('ch', tep, {0: 'dam', 34: 'dam', 46: tep, 52: tep, 62: 'dam', 100: 'dam'})
    bola.qara(-4, 3).kul(58, 99).qis(48)
    tx, ty = bola.sahnaga(tep[0], tep[1] + 11)
    orqa, old = idish(SOL_I, YER, SOL_EN, SOL_BO)
    return s.svg(soya(60, 52) + ona.chiz() + soya(222, 34) + bola.chiz(qolsiz=('ch',)) + soya(SOL_I, 34, 6)
                 + orqa + _tushadi(s, tx, ty, 52) + old + _bola_kubik(s, bola, ((0, 52), (90, 100))) + bola.qol_svg('ch')
                 + kutish(s, 96, 92, 26, 54, kalit=True)
                 + chaqna(s, [(SOL_I - 14, 216, 0.7), (SOL_I + 18, 208, 0.9)], 58, 76) + yurak(116, 120, 1.0, s.suz(68, 99, dy=-16, kalit=False)))


def _aylan_nuqta(P, M, burchak):
    """P nuqtani M atrofida burchak (daraja, soat yoʻnalishida) buradi."""
    a = math.radians(burchak)
    dx, dy = P[0] - M[0], P[1] - M[1]
    return M[0] + dx * math.cos(a) - dy * math.sin(a), M[1] + dx * math.sin(a) + dy * math.cos(a)


@sahna('a_sol', 3)
def a_sol_3():
    """Ona idishni yonboshiga agʻdaradi: kubiklar polga toʻkiladi, «Tashqariga!»."""
    s = Sahna(8)
    I = 154
    ona = Ona(s, 66, k=1.0).qara(4, 3)
    bola = Chaqaloq(s, 296, k=0.94, soch='kalta').qara(-4, 3)
    M = (I + SOL_EN / 2 * 0.84, YER)           # idishning oʻng pastki burchagi: shu atrofida agʻdariladi
    devor = (I - 28, YER - 18)
    yol = {0: 'dam', 4: 'dam', 12: devor}
    for t, b in ((16, 0), (26, 28)):
        yol[t] = _aylan_nuqta(devor, M, b)
    yol[34], yol[100] = 'dam', 'dam'
    ona.qol('ong', 'dam', yol, sahnada=True)
    ona.gapir(36, 62, qadam=9).kul(36, 99)
    bola.kul(40, 99).qis(30)
    bur = s.bur(84, {0: 0, 16: 0, 26: 28, 36: 84, 100: 84}, nuqta=M)
    orqa, old = idish(I, YER, SOL_EN, SOL_BO)
    idish_g = f'<g {_koz_kor(s, 0, 96, 3)}><g {bur}>{orqa}{old}</g></g>'
    ogiz = (M[0] + 34, YER - 16)            # agʻdarilgan idishning ogʻzi
    kubiklar = ''
    for i, (x, rang, shakl, burchak) in enumerate(((210, QUYOSH, 'doira', -8), (232, ANOR, 'uchburchak', 6), (253, AQL, 'romb', -4))):
        t = 34 + i * 4
        yol_k = {0: ogiz, t: ogiz, t + 10: (x, YER), 100: (x, YER)}
        ko = s.harakat(O(1), {0: O(0), t: O(0), t + 0.01: O(1), 92: O(1), 96: O(0), 100: O(0)}, ease='linear')
        kubiklar += f'<g {ko}><g {s.yur((x, YER), yol_k)}>{kubik(0, 0, 18, rang, shakl, burchak=burchak)}</g></g>'
    return s.svg(soya(66, 52) + ona.chiz(qolsiz=('ong',)) + soya(296, 30) + f'<g {s.sakra(44, 58, dy=-5)}>{bola.chiz()}</g>' + idish_g + kubiklar + ona.qol_svg('ong')
                 + _sol_pufak(False, s.mayin((36, 70))) + chaqna(s, [(214, 228, 0.8), (240, 222, 0.7)], 42, 62))


@sahna('a_sol', 4)
def a_sol_4():
    """Bola kubikni soladi — ona «Ichiga!» deydi; bola kubikni chiqaradi — ona «Tashqariga!» deydi."""
    s = Sahna(9)
    ona, bola = _sol_sahna(s)
    tep = bola.mahalliy(*SOL_TEP)
    chet = bola.mahalliy(170, 226)            # idish chetidan kubikni oladi
    kor = bola.mahalliy(180, 206)             # chiqargan kubikni onasiga koʻrsatadi (yuzidan uzoqda)
    bola.qol('ch', tep, {0: 'dam', 8: 'dam', 20: tep, 24: tep, 32: 'dam', 50: 'dam', 58: chet, 62: chet, 72: kor, 84: kor, 94: 'dam', 100: 'dam'})
    bola.qara(-4, 3, {0: (-4, 3), 64: (-4, 3), 70: (-1, -1), 86: (-1, -1), 92: (-4, 3), 100: (-4, 3)}).kul(28, 99).qis(66)
    ona.qara(4, 3).gapir(24, 44, qadam=9).gapir(66, 84, qadam=9, kalit=False).kul(24, 99)
    tx, ty = bola.sahnaga(tep[0], tep[1] + 11)
    orqa, old = idish(SOL_I, YER, SOL_EN, SOL_BO)
    return s.svg(soya(60, 52) + ona.chiz() + soya(222, 34) + bola.chiz(qolsiz=('ch',)) + soya(SOL_I, 34, 6)
                 + orqa + _tushadi(s, tx, ty, 24) + old + _bola_kubik(s, bola, ((0, 24), (60, 100))) + bola.qol_svg('ch')
                 + _sol_pufak(True, s.mayin((24, 48))) + _sol_pufak(False, s.mayin((64, 90), kalit=False)))


# ---------------- a_nomla: Koʻrganini nomlash ----------------

NM_MUSHUK = (272, 0.7)
NM_TOKCHA = 150                 # deraza tokchasi: mushuk shu yerda oʻtiradi


def _nm(s, bola_x=158):
    ona = Ona(s, 58, k=0.98)
    bola = Kichkintoy(s, bola_x, k=1.0)
    return ona, bola


def _nigoh(odam, X, Y, style, qisqa=12):
    """Koʻzdan narsagacha nuqtali chiziq (qayerga qarayotgani)."""
    x, y = odam.yuz_sahnada('koz')
    d = math.hypot(X - x, Y - y)
    ux, uy = (X - x) / d, (Y - y) / d
    return nuqtali(x + ux * 30, y + uy * 30, X - ux * qisqa, Y - uy * qisqa, strelka='bir', style=style)


@sahna('a_nomla', 1)
def a_nomla_1():
    """Bola mushukni koʻrsatadi; ona avval bolaga, keyin u koʻrsatgan mushukka qaraydi."""
    s = Sahna(8)
    ona, bola = _nm(s)
    mx, mk = NM_MUSHUK
    yuz = (mx, NM_TOKCHA - 57 * mk)
    korsat = (42, -92)
    bola.qol('ong', korsat, {0: 'dam', 8: 'dam', 18: korsat, 86: korsat, 94: 'dam', 100: 'dam'})
    bola.qara(4, -3).kul(20, 99)
    ona.qara(4, -1, {0: (3, 3), 26: (3, 3), 34: (4, -1), 100: (4, -1)}).bosh(4, {0: -2, 26: -2, 34: 4, 100: 4}).kul(36, 99)
    return s.svg(deraza(mx, NM_TOKCHA) + soya(58, 52) + ona.chiz() + soya(158, 24) + bola.chiz() + mushuk(s, mx, NM_TOKCHA, mk)
                 + _nigoh(bola, *yuz, s.mayin((18, 92)))
                 + _nigoh(ona, yuz[0], yuz[1] + 6, s.mayin((36, 92)))
                 + chaqna(s, [(mx - 34, yuz[1] - 20, 0.8), (mx + 30, yuz[1] - 26, 0.7)], 40, 70))


@sahna('a_nomla', 2)
def a_nomla_2():
    """Ona mushukka kaftini ochib, aniq va qisqa nomlaydi: pufakda mushuk."""
    s = Sahna(7)
    ona, bola = _nm(s)
    mx, mk = NM_MUSHUK
    kaft = (60, -112)
    ona.qol('ong', kaft, {0: 'dam', 8: 'dam', 16: kaft, 74: kaft, 84: 'dam', 100: 'dam'})
    ona.qara(4, -1).gapir(16, 58, qadam=9).kul(60, 99)
    bola.qara(4, -3, {0: (4, -3), 56: (4, -3), 62: (-4, -2), 100: (-4, -2)}).kul(60, 99).qis(64)
    return s.svg(deraza(mx, NM_TOKCHA) + soya(58, 52) + ona.chiz() + soya(158, 24) + bola.chiz() + mushuk(s, mx, NM_TOKCHA, mk, miyov=(66, 80))
                 + pufak(150, 50, 70, 62, dum=(-56, 52), ich=mushuk(s, 0, 26, 0.52, dum=False), style=s.mayin((16, 62)))
                 + chaqna(s, [(mx - 34, NM_TOKCHA - 60, 0.8)], 64, 84))


@sahna('a_nomla', 3)
def a_nomla_3():
    """Navbatma-navbat: bola tovush chiqaradi — ona kutadi — ona javob beradi (ikki marta)."""
    s = Sahna(9)
    ona = Ona(s, 82, k=1.0).qara(4, 2)
    bola = Kichkintoy(s, 226, k=1.04).qara(-4, 0)
    navbat = ((6, 20, 24, 34, 38, 50), (54, 68, 72, 82, 86, 98))
    for b_a, b_b, k_a, k_b, o_a, o_b in navbat:
        bola.gapir(b_a, b_b, qadam=7, kalit=b_a == 6)
        ona.gapir(o_a, o_b, qadam=9, kalit=False)
    ona.kul(38, 52).kul(86, 99, kalit=False)
    bola.kul(38, 52).kul(86, 99, kalit=False)
    belgilar = ''
    for b_a, b_b, k_a, k_b, o_a, o_b in navbat:
        belgilar += (gap(bola, -1, style=s.mayin((b_a, b_b + 2), kalit=b_a == 6), k=1.0)
                     + kutish(s, 112, 96, k_a, k_b + 2, kalit=b_a == 6)
                     + gap(ona, 1, style=s.mayin((o_a, o_b + 2), kalit=False), k=1.0))
    yurak_ = yurak(160, 120, 1.0, s.suz(88, 99, dy=-14, kalit=False))
    return s.svg(soya(82, 54) + ona.chiz() + soya(226, 25) + bola.chiz() + belgilar + yurak_)


@sahna('a_nomla', 4)
def a_nomla_4():
    """Kundalik ishni sharhlash: ona oftobadan suv quyadi, bola qoʻlini yuvadi; ona gapiradi."""
    s = Sahna(8)
    ona = Ona(s, 82, k=1.02).qara(4, 3)
    bola = Kichkintoy(s, 252, k=1.0).qara(-3, 3)
    # bola qoʻllari oldida birga, suv ostida ishqalaydi
    ch, ong = (-24, -46), (-12, -48)
    ich_ch, ich_ong = {0: ch}, {0: ong}
    for i in range(8):
        t = 14 + i * 9
        d = 4 if i % 2 == 0 else -4
        ich_ch[t], ich_ong[t] = (ch[0] + d, ch[1] + 1), (ong[0] - d, ong[1] - 1)
    ich_ch[90], ich_ong[90], ich_ch[100], ich_ong[100] = ch, ong, ch, ong
    bola.qol('ch', ch, ich_ch).qol('ong', ong, ich_ong).kul(30, 99)
    qx, qy = bola.sahnaga(-18, -48)
    # ona oftobani tutib, 10–88 oraligʻida qiyshaytirib suv quyadi
    OL, BUR = 0.72, 30
    jum0 = ((66 + 12) * OL, (-40 + 10) * OL)                 # jumrak uchi (dastadan, burilishgacha)
    jum_b = _aylan_nuqta(jum0, (0, 0), BUR)
    kx, ky = qx - 4 - jum_b[0], qy - 18 - jum_b[1]           # dasta: jumrak bola qoʻllari ustida boʻlsin
    tut = ona.mahalliy(kx, ky)
    ona.qol('ong', tut)
    ona.gapir(20, 70, qadam=9).kul(72, 99)
    bur = s.bur(BUR, {0: 0, 10: 0, 18: BUR, 80: BUR, 88: 0, 100: 0}, nuqta=(kx, ky))
    jx, jy = kx + jum_b[0], ky + jum_b[1]
    oqim = (f'<path d="M{jx:.1f} {jy:.1f} Q{jx + 3:.1f} {jy + 8:.1f} {qx:.1f} {qy - 4:.1f}" fill="none" stroke="{AQL}" stroke-width="4" '
            f'stroke-linecap="round" {s.korin((20, 80))}/>')
    tomchi = ''.join(f'<ellipse cx="{qx + dx}" cy="{qy + 10}" rx="2.4" ry="3.4" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.2" '
                     f'{s.harakat(O(0), {0: f"transform:translateY(0);{O(0)}", t: f"transform:translateY(0);{O(1)}", t + 8: f"transform:translateY(28px);{O(0)}", 100: f"transform:translateY(28px);{O(0)}"}, ease="ease-in")}/>'
                     for dx, t in ((-6, 24), (4, 34), (-2, 46), (6, 58), (0, 70)))
    orqa, old = idish(qx, YER, 60, 22, rang=AQL_FON)
    pufak_ = pufak(150, 58, 66, 60, dum=(-40, 50), ich=narsa('sovun', 0, 0, 40), style=s.mayin((20, 72)))
    return s.svg(soya(82, 54) + ona.chiz(qolsiz=('ong',)) + soya(252, 24) + bola.chiz() + orqa + tomchi + old
                 + oqim + f'<g {bur}>{kuza(kx, ky, 0, OL)}</g>' + ona.qol_svg('ong')
                 + pufak_ + chaqna(s, [(qx - 22, qy - 26, 0.7), (qx + 20, qy - 32, 0.6)], 76, 96))


# ---------------- a_kitob12: Kitob — tizzada ----------------

def _kitob(s, x, y, eni=96, varaq='', miyov=None):
    """Ochiq rasmli kitob (oldidan): chapda toʻp, oʻngda mushuk. varaq — aylanuvchi varaq uslubi
    (orqasida gul). (x, y) — pastki oʻrta nuqta. miyov: (a, b) — rasmdagi mushuk ogʻzini ochadi."""
    h, b = eni / 2, eni * 0.62
    sw = KONTUR
    bet = lambda z: f'<path d="M0 {-b + 6} Q{z * h * 0.5} {-b} {z * h} {-b + 2} V-3 Q{z * h * 0.5} -6 0 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    muqova = f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    chap_rasm = top(-h * 0.5, -b * 0.5, eni * 0.13)
    ong_rasm = mushuk(s, h * 0.5, -9, eni * 0.0044, dum=False, miyov=miyov)
    ayl = ''
    if varaq:
        ayl = f'<g {varaq}>{bet(1)}{narsa("gul", h * 0.5, -b * 0.5, eni * 0.34)}</g>'
    return (f'<g transform="translate({n(float(x))} {n(float(y))})">{muqova}{bet(-1)}{bet(1)}{chap_rasm}{ong_rasm}{ayl}'
            f'<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{sw}"/></g>')


def _tizza12(s, x=128, k=1.22, bk=0.8):
    """Ona tizzada, 1–2 yoshli bola tizzasida oʻtiribdi (chap qoʻli bilan quchoqlagan)."""
    ona = Ona(s, x, k=k).qara(2, 3)
    bola = Chaqaloq(s, 0, -8, k=bk, tashqi_k=k, soch='kalta').qara(2, 3)
    ona.qol('ch', (-6, -34))
    return ona, bola


KT_X, KT_K = 128, 1.22


def _kitob_joy(ona):
    return ona.sahnaga(12, 4)


@sahna('a_kitob12', 1)
def a_kitob12_1():
    """Ona tizzasini qoqib chaqiradi; bola kelib, tizzasiga oʻtiradi; oldida kitob ochiladi."""
    s = Sahna(8)
    ona, bola = _tizza12(s)
    qoq = [(30, -30), (30, -20)]
    yol = {0: 'dam', 4: qoq[0]}
    for i in range(5):
        yol[8 + i * 5], yol[10.5 + i * 5] = qoq[1], qoq[0]
    yol[34], yol[100] = 'dam', 'dam'
    ona.qol('ong', 'dam', yol)
    ona.qol('ch', (-6, -34), {0: 'dam', 42: 'dam', 48: (-6, -34), 100: (-6, -34)})
    ona.qara(4, 2, {0: (4, 2), 44: (4, 2), 50: (1, 4), 100: (1, 4)}).kul(4, 99)
    bola.kul(50, 99)
    # tik turgan bola onasi tomon yuradi (8–38), keyin tizzadagisi bilan almashadi
    tik = Kichkintoy(s, 268, k=0.98).qara(-4, 1).kul(4, 40)
    yur = _yurish(s, tik, 8, 38, -40, qadam=4, kalit=0)
    tik_g = f'<g {s.harakat(O(0), {0: O(1), 40: O(1), 46: O(0), 96: O(0), 100: O(1)}, ease="linear")}><g {yur}>{soya(268, 22)}{tik.chiz()}</g></g>'
    tizzada_ = s.harakat(O(1), {0: O(0), 42: O(0), 48: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease='linear')
    bx, by = _kitob_joy(ona)
    kitob = f'<g {s.harakat(O(1), {0: O(0), 54: O(0), 60: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease="linear")}>{_kitob(s, bx, by, 96)}</g>'
    return s.svg(soya(KT_X, 55 * KT_K) + ona.chiz(quchoq=f'<g {tizzada_}>{bola.chiz()}</g>') + kitob + tik_g
                 + yurak(KT_X + 50, 96, 1.1, s.suz(54, 92, dx=6, dy=-18)))


@sahna('a_kitob12', 2)
def a_kitob12_2():
    """Ona rasmdagi mushukni koʻrsatib nomlaydi va «miyov» deb tovushini chiqaradi."""
    s = Sahna(7)
    ona, bola = _tizza12(s)
    bx, by = _kitob_joy(ona)
    rasm = (bx + 24, by - 27)
    q = ona.mahalliy(rasm[0] + 27, rasm[1] + 6)           # kaft sahifa chetida: qoʻl bola yuzini toʻsmaydi, mushuk koʻrinadi
    ona.qol('ong', q, {0: 'dam', 6: 'dam', 14: q, 84: q, 92: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(1, 4).gapir(16, 40, qadam=9).gapir(50, 76, qadam=7, kalit=False).kul(80, 99)
    bola.qara(2, 4).kul(52, 99).qis(60)
    belgi = f'<circle cx="{rasm[0]}" cy="{rasm[1]}" r="19" fill="none" stroke="{QUYOSH}" stroke-width="4" {s.mayin((14, 86))}/>'
    ich1 = mushuk(s, 0, 26, 0.52, dum=False)
    ich2 = mushuk(s, -8, 26, 0.52, dum=False, miyov=(0, 100)) + ovoz(18, -6, 1, k=0.9)
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=_kitob(s, bx, by, 96, miyov=(50, 76)) + belgi + ona.qol_svg('ong'))
                 + pufak(236, 70, 74, 64, dum=(-54, 40), ich=ich1, style=s.mayin((16, 44), kalit=False))
                 + pufak(236, 70, 74, 64, dum=(-54, 40), ich=ich2, style=s.mayin((48, 82))))


def _bolaga(ona, bola, X, Y):
    """Sahna nuqtasi -> onaning tizzasidagi bola koordinatasi."""
    return bola.mahalliy(*ona.mahalliy(X, Y))


def _tizza_qol(ona, bola, yon):
    """Tizzadagi bolaning bitta qoʻli alohida (kitob ustidan chizish uchun)."""
    return ona._ochish() + bola.qol_svg(yon) + '</g>'


@sahna('a_kitob12', 3)
def a_kitob12_3():
    """Bola rasmni koʻrsatib «mi!» deydi; ona javob berib soʻzni kengaytiradi: mushuk sut ichyapti."""
    s = Sahna(8)
    ona, bola = _tizza12(s)
    bx, by = _kitob_joy(ona)
    rasm = (bx + 24, by - 27)
    korsat = _bolaga(ona, bola, rasm[0] - 6, rasm[1] - 16)
    bola.qol('ong', korsat, {0: 'dam', 6: 'dam', 14: korsat, 44: korsat, 52: 'dam', 100: 'dam'})
    bola.qara(2, 4, {0: (2, 4), 14: (2, 4), 18: (-1, -2), 40: (-1, -2), 46: (2, 4), 100: (2, 4)}).gapir(16, 36, qadam=7).kul(56, 99)
    ona.qara(1, 4).qatlam('qosh_baland', (16, 40)).gapir(48, 84, qadam=9, kalit=False).kul(48, 99)
    bola_ogiz = ona.sahnaga(*bola.sahnaga(*bola.yuz_nuqta('gap_ch')))
    kichik = pufak(62, 142, 50, 44, dum=(bola_ogiz[0] - 62, bola_ogiz[1] - 142 + 4), ich=mushuk(s, 0, 18, 0.38, dum=False), style=s.mayin((16, 44)))
    katta = pufak(236, 68, 84, 64, dum=(-60, 40), ich=mushuk(s, -16, 22, 0.42, dum=False) + narsa('piyola', 20, 8, 34), style=s.mayin((48, 90), kalit=False))
    belgi = f'<circle cx="{rasm[0]}" cy="{rasm[1]}" r="19" fill="none" stroke="{QUYOSH}" stroke-width="4" {s.mayin((14, 46))}/>'
    return s.svg(soya(ona.x, 55 * ona.k) + ona.chiz(quchoq=bola.chiz(qolsiz=('ong',))) + _kitob(s, bx, by, 96) + belgi + _tizza_qol(ona, bola, 'ong')
                 + kichik + katta
                 + kutish(s, 196, 100, 38, 48, kalit=True))


@sahna('a_kitob12', 4)
def a_kitob12_4():
    """Bola varaqlarni oʻzi aylantiradi — oldinga, keyin yana mushukka qaytadi; ona unga ergashadi."""
    s = Sahna(8)
    ona, bola = _tizza12(s)
    bx, by = _kitob_joy(ona)
    varaq = s.harakat(T('scaleX(-1)'), {0: T('scaleX(1)'), 16: T('scaleX(1)'), 26: T('scaleX(-1)'), 58: T('scaleX(-1)'), 68: T('scaleX(1)'), 100: T('scaleX(1)')},
                      nuqta=(0, 0))
    o, u, c = (_bolaga(ona, bola, bx + 24, by - 50), _bolaga(ona, bola, bx + 2, by - 66), _bolaga(ona, bola, bx - 20, by - 50))
    bola.qol('ong', o, {0: 'dam', 10: o, 16: o, 21: u, 26: c, 34: 'dam', 50: c, 58: c, 63: u, 68: o, 76: 'dam', 100: 'dam'})
    bola.qara(2, 4).kul(28, 56).qis(30)
    ona.qara(1, 4).kul(0, 99)
    kitob = _kitob(s, bx, by, 96, varaq=varaq)
    return s.svg(soya(ona.x, 55 * ona.k) + ona.chiz(quchoq=bola.chiz(qolsiz=('ong',))) + kitob + _tizza_qol(ona, bola, 'ong')
                 + chaqna(s, [(bx + 30, by - 76, 0.8), (bx - 26, by - 72, 0.7)], 28, 48)
                 + yurak(KT_X + 52, 98, 1.0, s.suz(30, 60, dx=6, dy=-16)))


# ---------------- t_dumalat: Dumalatish va yiqitish ----------------

@sahna('t_dumalat', 1)
def t_dumalat_1():
    """Ona toʻpni bolaga dumalatadi; bola ushlab, qaytarib dumalatadi."""
    s = Sahna(8)
    ona = Ona(s, 66, k=1.0).qara(4, 3)
    bola = Chaqaloq(s, 252, k=1.06, soch='kalta').qara(-4, 3)
    R, Y = 14, YER - 14
    A, B = 126, 212                                # toʻp: ona oldida — bola oldida
    EG = 16
    itar, ush = (A - R - 2, Y + 2), (A - R - 2, Y + 2)
    p0 = _egik(ona, *itar, EG)
    p1 = _egik(ona, itar[0] + 14, itar[1], EG)
    ona.egil(0, {0: EG, 12: EG, 22: 0, 58: 0, 68: EG, 100: EG})
    ona.qol('ong', 'dam', {0: p0, 8: p0, 12: p1, 22: 'dam', 58: 'dam', 68: p0, 100: p0})
    ona.kul(30, 56).kul(74, 99, kalit=False)
    # bola: qoʻllari toʻpni toʻxtatadi (30–36), qaytarib itaradi (42–48)
    tut_ch, tut_ong = bola.mahalliy(B + R - 2, Y - 6), bola.mahalliy(B + R - 4, Y + 6)
    it_ch, it_ong = bola.mahalliy(B + R - 14, Y - 6), bola.mahalliy(B + R - 16, Y + 6)
    bola.qol('ch', 'dam', {0: 'dam', 24: 'dam', 32: tut_ch, 42: tut_ch, 48: it_ch, 56: 'dam', 100: 'dam'})
    bola.qol('ong', 'dam', {0: 'dam', 24: 'dam', 32: tut_ong, 42: tut_ong, 48: it_ong, 56: 'dam', 100: 'dam'}, tomon='past')
    bola.kul(34, 60).qis(36)
    gir = (B - A) / R * 180 / math.pi
    yol = {0: (A, Y), 10: (A, Y), 32: (B, Y), 44: (B, Y), 68: (A, Y), 100: (A, Y)}
    ayl = s.harakat(T('none'), {0: T('rotate(0deg)'), 10: T('rotate(0deg)'), 32: T(f'rotate({gir:.0f}deg)'), 44: T(f'rotate({gir:.0f}deg)'),
                                68: T('rotate(0deg)'), 100: T('rotate(0deg)')}, ease='ease-out')
    yol_st = s.harakat(T(f'translate({(A + B) / 2}px,{Y}px)'), {p: T(f'translate({v[0]}px,{v[1]}px)') for p, v in yol.items()}, origin='0 0', ease='ease-out')
    toy = f'<g {yol_st}>{top(0, 0, R, aylanish=ayl)}</g>'
    belgi = nuqtali(A + 6, YER + 14, B - 6, YER + 14, strelka='ikki')
    return s.svg(soya(66, 52) + ona.chiz(qolsiz=('ong',)) + soya(252, 34) + bola.chiz(qolsiz=('ch', 'ong')) + belgi
                 + toy + bola.qol_svg('ch') + bola.qol_svg('ong') + ona.qol_svg('ong')
                 + chaqna(s, [(B - 10, Y - 36, 0.8)], 32, 46) + chaqna(s, [(A + 4, Y - 38, 0.8)], 68, 82))


MN_X = 180                     # minora
MN_KUBIK = ((QUYOSH, 'doira'), (ANOR, 'uchburchak'), (AQL, 'romb'), (JAMIYAT, 'doira'))


def _minora(s, x, olcham, yiqil=None, kalit_yiqil=False, oraliq=None):
    """Kubiklar minorasi. yiqil: (t, [(dx, burchak), ...]) — t da yiqila boshlaydi, har kubik
    yerga dx siljib, burchakka burilib tushadi. oraliq: (a, b) — shu oraliqda koʻrinadi (qayta qurish uchun)."""
    nat = ''
    for i, (rang, shakl) in enumerate(MN_KUBIK):
        y0 = YER - i * olcham
        ich = kubik(0, olcham / 2, olcham, rang, shakl)
        if yiqil:
            t, joy = yiqil
            dx, b = joy[i]
            kech = t + i * 1.5
            uch = (dx, YER - olcham / 2)
            k = {0: (x, y0 - olcham / 2, 0), kech: (x, y0 - olcham / 2, 0), kech + 6 + i * 2: (x + dx * 0.6, y0 - olcham / 2 - 4, b * 0.6),
                 kech + 12 + i * 2: (x + dx, uch[1], b), 100: (x + dx, uch[1], b)}
            f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px) rotate({v[2]:.0f}deg)')
            kal = k[100] if kalit_yiqil else k[0]
            st = s.harakat(f(kal), {p: f(v) for p, v in k.items()}, origin='0 0', ease='ease-in')
            nat += f'<g {st}>{ich}</g>'
        else:
            nat += f'<g transform="translate({x} {y0 - olcham / 2})">{ich}</g>'
    if oraliq:
        nat = f'<g {_koz_kor(s, *oraliq)}>{nat}</g>'
    return nat


@sahna('t_dumalat', 2)
def t_dumalat_2():
    """Ona minora quradi; bola qoʻli bilan urib yiqitadi; ikkalasi kuladi."""
    s = Sahna(8)
    ona = Ona(s, 62, k=1.0).qara(4, 2)
    bola = Kichkintoy(s, 244, k=1.0).qara(-4, 2)
    O_ = 24
    ur = bola.mahalliy(MN_X + O_ / 2 + 4, YER - 2.6 * O_)
    bola.qol('ch', 'dam', {0: 'dam', 18: 'dam', 26: (ur[0] + 8, ur[1] - 6), 30: ur, 38: 'dam', 100: 'dam'})
    bola.kul(34, 99).ogiz(36, 60)
    joy = [(-4, 8), (-22, -40), (-38, -100), (-52, -160)]
    minora = _minora(s, MN_X, O_, yiqil=(30, joy), kalit_yiqil=True, oraliq=(0, 96, 3))
    chapak(ona, 44, 74, marta=3, y=-84, keng=22, kalit_birga=True)
    ona.kul(36, 99)
    harakat_ = ''.join(f'<path d="M{MN_X - 22 - i * 6} {YER - 4 * O_ + i * 14} q-8 -4 -14 -2" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" opacity="0.5" {s.mayin((30, 44), kalit=True)}/>' for i in range(3))
    return s.svg(soya(62, 52) + ona.chiz() + soya(244, 24) + f'<g {s.sakra(40, 54, dy=-6)}>{bola.chiz()}</g>' + soya(MN_X, 20, 5) + minora + harakat_
                 + chaqna(s, [(MN_X - 30, YER - 70, 0.9), (MN_X + 10, YER - 96, 0.7)], 36, 56))


@sahna('t_dumalat', 3)
def t_dumalat_3():
    """Bola ipli oʻrdakchani ortidan tortib, onasi tomon yuradi; ona qoʻllarini ochib kutadi."""
    s = Sahna(8)
    ona = Ona(s, 60, k=1.0).qara(4, 2)
    # qoʻllarini bolaga ochib kutadi, u yetib kelgach qarsak chaladi
    for yon, z, och in (('ch', -1, (-40, -58)), ('ong', 1, (58, -54))):
        yol = {0: och, 78: och, 82: (z * 22, -88), 85: (z * 5, -84), 88: (z * 22, -88), 91: (z * 5, -84), 94: (z * 22, -88), 100: och}
        ona.qol(yon, och, yol)
    ona.kul(0, 99)
    X0 = 236
    bola = Kichkintoy(s, X0, k=1.0).qara(-4, 1).kul(30, 99)
    tort = (26, -30)
    bola.qol('ong', tort)
    yur = _yurish(s, bola, 8, 78, -70, qadam=6, kalit=0.5)
    hx, hy = bola.sahnaga(*bola.kaft_dam('ong') if False else tort)
    ox = X0 + 64
    ilgak = (ox - 22, YER - 12)
    ip = f'<path d="M{hx:.1f} {hy + 4:.1f} Q{(hx + ilgak[0]) / 2:.1f} {ilgak[1] + 4:.1f} {ilgak[0]} {ilgak[1]}" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/>'
    gil = s.harakat(T('rotate(-240deg)'), {0: T('none'), 8: T('none'), 78: T('rotate(-670deg)'), 100: T('rotate(-670deg)')}, ease='linear')
    belgi = nuqtali(X0 - 36, YER + 14, X0 - 106, YER + 14, strelka='bir', style=s.mayin((6, 80)))
    korin = _koz_kor(s, 0, 100, 3)
    return s.svg(soya(60, 52) + ona.chiz() + belgi
                 + f'<g {korin}><g {yur}>{soya(X0, 22)}{soya(ox, 22, 5)}{bola.chiz()}{ip}{ordakcha(ox, YER, 1.0, gildirak=gil)}</g></g>'
                 + yurak(118, 118, 1.1, s.suz(80, 99, dy=-16, kalit=False)))


# ---------------- a_minora: Ikki kubik ----------------

MI_X, MI_O = 188, 24           # minora oʻrni, kubik kattaligi


def _mi(s, ona_x=96):
    ona = Ona(s, ona_x, k=1.0).qara(4, 3)
    bola = Chaqaloq(s, 238, k=1.08, soch='kalta').qara(-4, 3)
    return ona, bola


def _kubik_yol(s, nuqtalar, kalit, olcham=MI_O, rang=AQL, shakl='romb', burilish=None, ko=None, kalit_bur=0, ease='ease-in-out'):
    """Kubik sahnada nuqtadan nuqtaga yuradi (pastki oʻrta nuqtasi). burilish: {foiz: daraja}. ko: koʻrinish oraliqlari."""
    bur = burilish or {p: 0 for p in nuqtalar}
    f = lambda v, b: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px) rotate({b:.0f}deg)')
    k = {}
    for p in sorted(set(nuqtalar) | set(bur)):
        v = nuqtalar.get(p) or nuqtalar[max(q for q in nuqtalar if q <= p)]
        b = bur.get(p, bur[max(q for q in bur if q <= p)])
        k[p] = f(v, b)
    st = s.harakat(f(kalit, kalit_bur), k, origin='0 0', ease=ease)
    ich = f'<g {st}><g transform="translate(0 {-olcham / 2})">{kubik(0, olcham / 2, olcham, rang, shakl)}</g></g>'
    return f'<g {s.korin(*ko)}>{ich}</g>' if ko else ich


@sahna('a_minora', 1)
def a_minora_1():
    """Ona ikkinchi kubikni birinchisining ustiga qoʻyib koʻrsatadi."""
    s = Sahna(7)
    ona, bola = _mi(s)
    EG = 20
    tiz = (134, 232)                                   # kubik ona tizzasi yonida
    tepa, qoy = (MI_X, YER - MI_O - 14), (MI_X, YER - MI_O)
    ona.egil(EG, {0: 0, 8: 0, 20: EG, 44: EG, 54: 0, 100: 0})
    p = lambda X, Y: _egik(ona, X, Y - MI_O, EG)       # kaft kubikning ustida
    ona.qol('ong', p(*qoy), {0: ona.mahalliy(tiz[0], tiz[1] - MI_O), 8: ona.mahalliy(tiz[0], tiz[1] - MI_O), 20: p(*tepa), 28: p(*tepa),
                             34: p(*qoy), 42: p(*qoy), 54: 'dam', 100: 'dam'})
    ona.kul(40, 99)
    bola.kul(40, 99).qis(42)
    kub = _kubik_yol(s, {0: tiz, 8: tiz, 20: tepa, 28: tepa, 34: qoy, 100: qoy}, qoy, rang=ANOR, shakl='uchburchak')
    kub = f'<g {s.harakat(O(1), {0: O(0), 4: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease="linear")}>{kub}</g>'
    pastki = f'<g transform="translate({MI_X} {YER})">{kubik(0, 0, MI_O, AQL, "romb")}</g>'
    return s.svg(soya(96, 52) + ona.chiz(qolsiz=('ong',)) + soya(238, 34) + bola.chiz() + soya(MI_X, 18, 5) + pastki + kub + ona.qol_svg('ong')
                 + chaqna(s, [(MI_X - 22, YER - 60, 0.8), (MI_X + 22, YER - 66, 0.7)], 36, 56))


def _bola_qoyadi(s, bola, a, b, kalit_qoyilgan=True):
    """Bola chap qoʻlidagi kubikni a..b oraligʻida minoraga qoʻyadi. Qaytaradi: (kaft yoʻli, kubik yoʻli)."""
    tiz = bola.sahnaga(*bola.kaft_dam('ch'))
    tepa, qoy = (MI_X, YER - MI_O - 12), (MI_X, YER - MI_O)
    q = lambda X, Y: bola.mahalliy(X + 4, Y - MI_O + 2)
    kaft = {0: 'dam', a: 'dam', a + 10: q(*tepa), b - 4: q(*qoy), b: q(*qoy), b + 8: 'dam'}
    kub = {0: (tiz[0], tiz[1] + MI_O - 2), a: (tiz[0], tiz[1] + MI_O - 2), a + 10: tepa, b - 4: qoy}
    return kaft, kub, q(*qoy), qoy


@sahna('a_minora', 2)
def a_minora_2():
    """Bola kubikni oʻzi qoʻyadi, keyin minorani urib yiqitadi va quvonadi."""
    s = Sahna(8)
    ona, bola = _mi(s, ona_x=80)
    kaft, kub, q_kalit, qoy = _bola_qoyadi(s, bola, 6, 26)
    ur = bola.mahalliy(MI_X + MI_O / 2 + 2, YER - 1.4 * MI_O)
    kaft |= {40: 'dam', 46: (ur[0] + 6, ur[1] - 8), 50: ur, 58: 'dam', 100: 'dam'}
    bola.qol('ch', q_kalit, dict(sorted(kaft.items())))
    bola.qara(-4, 3).kul(52, 99).ogiz(54, 72).qis(28)
    kub |= {50: qoy, 62: (MI_X - 44, YER), 100: (MI_X - 44, YER)}
    ust = _kubik_yol(s, kub, qoy, rang=ANOR, shakl='uchburchak', burilish={0: 0, 50: 0, 62: -100, 100: -100})
    ust = f'<g {s.harakat(O(1), {0: O(0), 4: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease="linear")}>{ust}</g>'
    past = _kubik_yol(s, {0: (MI_X, YER), 51: (MI_X, YER), 60: (MI_X - 16, YER), 100: (MI_X - 16, YER)}, (MI_X, YER), burilish={0: 0, 51: 0, 60: -24, 100: -24})
    past = f'<g {s.harakat(O(1), {0: O(0), 4: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease="linear")}>{past}</g>'
    for yon, z in (('ch', -1), ('ong', 1)):
        och, birga = (z * 22, -88), (z * 5, -84)
        ona.qol(yon, 'dam', {0: 'dam', 56: 'dam', 62: och, 66: birga, 70: och, 74: birga, 78: och, 84: 'dam', 100: 'dam'})
    ona.kul(30, 99)
    return s.svg(soya(80, 52) + ona.chiz() + soya(238, 34) + f'<g {s.sakra(56, 70, dy=-5)}>{bola.chiz(qolsiz=("ch",))}</g>' + soya(MI_X, 18, 5)
                 + past + ust + f'<g {s.sakra(56, 70, dy=-5)}>{bola.qol_svg("ch")}</g>'
                 + chaqna(s, [(MI_X - 30, YER - 46, 0.9), (MI_X + 6, YER - 70, 0.7)], 52, 72) + yurak(150, 112, 1.0, s.suz(64, 96, dy=-16, kalit=False)))


def _baland_belgi():
    """«Baland»: uchta kubik ustma-ust va yuqoriga strelka."""
    return (kubik(-8, 22, 13, AQL, '') + kubik(-8, 9, 13, ANOR, '') + kubik(-8, -4, 13, QUYOSH, '')
            + _strelka('M14 18 V-14', (14, -18), -90))


def _yiqildi_belgi():
    """«Yiqildi»: yerga sochilgan kubiklar va pastga egilgan strelka."""
    return (f'<path d="M-24 22 H26" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" opacity="0.5"/>'
            + kubik(-13, 21, 16, AQL, '', burchak=-20) + kubik(6, 21, 16, ANOR, '', burchak=28)
            + _strelka('M-18 -18 Q4 -24 12 -6', (13, -2), 75))


@sahna('a_minora', 3)
def a_minora_3():
    """Minora turganda ona «Baland!» deydi; bola yiqitganda — «Yiqildi!»."""
    s = Sahna(8)
    ona, bola = _mi(s, ona_x=80)
    ur = bola.mahalliy(MI_X + MI_O / 2 + 2, YER - 1.4 * MI_O)
    bola.qol('ch', 'dam', {0: 'dam', 40: 'dam', 46: (ur[0] + 6, ur[1] - 8), 50: ur, 58: 'dam', 100: 'dam'})
    bola.qara(-4, 2, {0: (-3, -2), 36: (-3, -2), 42: (-4, 3), 100: (-4, 3)}).kul(52, 99).ogiz(54, 70)
    ona.qara(4, 2).qatlam('qosh_baland', (8, 40)).gapir(8, 36, qadam=9).gapir(58, 84, qadam=9, kalit=False).kul(56, 99)
    ust = _kubik_yol(s, {0: (MI_X, YER - MI_O), 50: (MI_X, YER - MI_O), 62: (MI_X - 44, YER), 100: (MI_X - 44, YER)}, (MI_X, YER - MI_O),
                     rang=ANOR, shakl='uchburchak', burilish={0: 0, 50: 0, 62: -100, 100: -100})
    past = _kubik_yol(s, {0: (MI_X, YER), 51: (MI_X, YER), 60: (MI_X - 16, YER), 100: (MI_X - 16, YER)}, (MI_X, YER), burilish={0: 0, 51: 0, 60: -24, 100: -24})
    minora = f'<g {_koz_kor(s, 0, 97, 3)}>{past}{ust}</g>'
    p1 = pufak(170, 66, 66, 62, dum=(-58, 46), ich=_baland_belgi(), style=s.mayin((8, 40)))
    p2 = pufak(170, 66, 66, 62, dum=(-58, 46), ich=_yiqildi_belgi(), style=s.mayin((58, 88), kalit=False))
    return s.svg(soya(80, 52) + ona.chiz() + soya(238, 34) + bola.chiz(qolsiz=('ch',)) + soya(MI_X, 18, 5) + minora + bola.qol_svg('ch') + p1 + p2
                 + chaqna(s, [(MI_X - 30, YER - 46, 0.9)], 52, 70))


# ---------------- t_pufak: Sovun pufaklari ----------------

def _pufakcha_uch(s, A, B, t0, t1, r=11, yor=False, kalit=0.55, toʻlqin=10, kalit_kor=True):
    """Sovun pufagi A dan B ga uchadi (t0..t1): halqadan kichik chiqib kattalashadi, yoʻlda yengil tebranadi.
    yor=True: t1 da yoriladi (kattalashib yoʻqoladi), aks holda asta yoʻqoladi. kalit: harakatsiz rasmda yoʻlning qaysi ulushida."""
    def f(t, sc, o):
        x = A[0] + (B[0] - A[0]) * t
        y = A[1] + (B[1] - A[1]) * t - toʻlqin * math.sin(t * math.pi * 2)
        return f'transform:translate({x:.1f}px,{y:.1f}px) scale({sc});opacity:{o}'
    d = t1 - t0
    k = {0: f(0, 0.3, 0), t0: f(0, 0.3, 0), t0 + 0.01: f(0, 0.3, 1), t0 + min(5, d * 0.2): f(0.08, 1, 1),
         t0 + d * 0.5: f(0.5, 1, 1), t1: f(1, 1, 1)}
    if yor:
        k[t1 + 2.5], k[100] = f(1, 1.5, 0), f(1, 1.5, 0)
    else:
        k[t1 + 4], k[100] = f(1, 1, 0), f(1, 1, 0)
    k = {p: v for p, v in k.items() if p <= 100}
    st = s.harakat(f(kalit, 1, 1 if kalit_kor else 0), k, nuqta=(0, 0), ease='linear')
    return pufakcha(0, 0, r, st)


PF_TUT, PF_BUR = (116, 190), -10     # ona tayoqchani koʻkragi oldida tutadi; halqa lab yonida


def _tayoq_tut(ona):
    """Ona oʻng qoʻlida tayoqcha: kaft koʻkrak oldida (qoʻl yuzni toʻsmaydi). Qaytaradi: (kaft, halqa markazi)."""
    tut = ona.mahalliy(*PF_TUT)
    ona.qol('ong', tut)
    a = math.radians(PF_BUR)
    return tut, (PF_TUT[0] + 30 * math.sin(a), PF_TUT[1] - 30 * math.cos(a))


def _puflash(odam, a, b):
    """Puflayotgan lab: a..b oraligʻida ogʻiz «o»."""
    return odam.qatlam('ogiz_o', (a, b), kalit=False)


@sahna('t_pufak', 1)
def t_pufak_1():
    """Ona pufak puflaydi; pufaklar bolaga uchadi; bola qoʻlini choʻzib bittasini yoradi."""
    s = Sahna(8)
    ona = Ona(s, 68, k=1.0).qara(4, 0)
    tut, halqa = _tayoq_tut(ona)
    _puflash(ona, 6, 22).qatlam('ogiz_o', (58, 72), kalit=False).kul(76, 99)
    bola = Kichkintoy(s, 244, k=1.0).qara(-4, -3)
    tep = bola.mahalliy(212, 146)
    bola.qol('ong', 'dam').qol('ch', tep, {0: 'dam', 34: 'dam', 46: tep, 56: tep, 64: 'dam', 100: 'dam'})
    bola.kul(50, 99).qis(52)
    tayoq = ona.kaftda('ong', puflagich(0, 0, PF_BUR))
    pufaklar = (_pufakcha_uch(s, halqa, (212, 146), 10, 48, 13, yor=True, kalit=0.95)
                + _pufakcha_uch(s, halqa, (180, 70), 13, 52, 9, kalit=0.6)
                + _pufakcha_uch(s, halqa, (274, 96), 16, 60, 11, kalit=0.75, toʻlqin=-8)
                + _pufakcha_uch(s, halqa, (230, 56), 60, 94, 12, kalit=0.3)
                + _pufakcha_uch(s, halqa, (300, 130), 63, 96, 8, kalit=0.2, toʻlqin=-6))
    return s.svg(soya(68, 52) + ona.chiz(qolsiz=('ong',)) + soya(244, 24) + bola.chiz() + pufaklar + ona.qol_svg('ong') + tayoq
                 + chaqna(s, [(212, 146, 1.0), (226, 132, 0.6)], 48, 62))


@sahna('t_pufak', 2)
def t_pufak_2():
    """Ona pufaklar haqida gapiradi: katta (qoʻllari keng), kichik (qoʻllari yaqin), uchib ketdi (yuqoriga koʻrsatadi)."""
    s = Sahna(9)
    ona = Ona(s, 74, k=1.0).qara(4, -1)
    keng, yaqin, tepa = ((-40, -84), (44, -84)), ((-9, -80), (9, -80)), ((-14, -40), (40, -132))
    for i, yon in enumerate(('ch', 'ong')):
        yol = {0: 'dam', 4: keng[i], 30: keng[i], 38: yaqin[i], 62: yaqin[i], 70: tepa[i] if yon == 'ong' else 'dam', 92: tepa[i] if yon == 'ong' else 'dam', 98: 'dam', 100: 'dam'}
        ona.qol(yon, keng[i], yol)
    ona.gapir(6, 28, qadam=9).gapir(40, 60, qadam=9, kalit=False).gapir(72, 90, qadam=9, kalit=False).kul(0, 99)
    bola = Kichkintoy(s, 262, k=0.98).qara(-4, -2, {0: (-4, -2), 36: (-4, -2), 40: (-4, 1), 66: (-4, 1), 72: (-1, -4), 100: (-1, -4)}).kul(10, 99)
    PK = (198, 112)
    katta = pufakcha(*PK, 24, s.mayin((4, 34)))
    kichik = pufakcha(PK[0] - 4, PK[1] + 34, 8, s.mayin((36, 66), kalit=False))
    uch = _pufakcha_uch(s, (PK[0] + 10, 150), (250, 14), 68, 96, 12, kalit=0.5, toʻlqin=6)
    yoz = lambda ich, a, b, kalit: pufak(132, 54, 64, 58, dum=(-36, 52), ich=ich, style=s.mayin((a, b), kalit=kalit))
    i_katta = pufakcha(0, 0, 20)
    i_kichik = pufakcha(0, 4, 7)
    i_uch = pufakcha(-10, 8, 10) + _strelka('M12 16 V-14', (12, -18), -90)
    return s.svg(soya(74, 52) + ona.chiz() + soya(262, 24) + bola.chiz() + katta + kichik + uch
                 + yoz(i_katta, 6, 32, True) + yoz(i_kichik, 40, 64, False) + yoz(i_uch, 72, 94, False))


@sahna('t_pufak', 3)
def t_pufak_3():
    """Navbat bilan: ona puflaydi, tayoqchani bolaga beradi, bola puflaydi."""
    s = Sahna(10)
    ona = Ona(s, 68, k=1.0).qara(4, 0)
    tut, halqa = _tayoq_tut(ona)
    ber = (150, 206)
    ona.qol('ong', 'dam', {0: tut, 26: tut, 36: ona.mahalliy(*ber), 44: ona.mahalliy(*ber), 54: 'dam', 88: 'dam', 98: tut, 100: tut})
    _puflash(ona, 6, 22).kul(60, 99)
    bola = Kichkintoy(s, 236, k=1.0).qara(-4, 0)
    ol = bola.mahalliy(ber[0] + 10, ber[1] + 2)
    lab = (-14, -60)                                        # bola tayoqchani labi oldida tutadi
    bola.qol('ch', lab, {0: 'dam', 28: 'dam', 36: ol, 44: ol, 54: lab, 82: lab, 90: 'dam', 100: 'dam'})
    _puflash(bola, 58, 76).kul(80, 99).qis(84)
    bola.qatlam('ogiz_o', (58, 76), kalit=True)
    tayoq_ona = f'<g {s.korin((0, 44), (94, 100), kalit=False)}>{ona.kaftda("ong", puflagich(0, 0, PF_BUR))}</g>'
    tayoq_bola = f'<g {s.harakat(O(1), {0: O(0), 44: O(0), 44.01: O(1), 86: O(1), 92: O(0), 100: O(0)}, ease="linear")}>{bola.kaftda("ch", puflagich(0, 0, -64))}</g>'
    a = math.radians(-64)
    bh = bola.sahnaga(*lab)
    bhalqa = (bh[0] + 30 * math.sin(a), bh[1] - 30 * math.cos(a))
    pufaklar = (_pufakcha_uch(s, halqa, (170, 90), 8, 40, 11, kalit_kor=False) + _pufakcha_uch(s, halqa, (198, 130), 12, 44, 8, kalit_kor=False, toʻlqin=-8)
                + _pufakcha_uch(s, bhalqa, (130, 80), 60, 94, 12, kalit=0.7) + _pufakcha_uch(s, bhalqa, (150, 130), 64, 96, 9, kalit=0.6, toʻlqin=-8)
                + _pufakcha_uch(s, bhalqa, (110, 50), 68, 98, 7, kalit=0.5))
    return s.svg(soya(68, 52) + ona.chiz(qolsiz=('ong',)) + soya(236, 24) + bola.chiz(qolsiz=('ch',)) + pufaklar
                 + ona.qol_svg('ong') + tayoq_ona + bola.qol_svg('ch') + tayoq_bola
                 + yurak(120, 120, 1.0, s.suz(84, 99, dy=-14, kalit=False)))


# ---------------- a_kengaytir: Soʻzni kengaytirish ----------------

def _ichish_belgi():
    """«Sut ichamiz»: krujka va undan ichayotgan kulgan yuz."""
    return stakan(-14, 16, 26, AQL) + yuz_rasm(16, 0, 30, fon=QUYOSH) + _strelka('M-2 -12 Q4 -18 8 -14', (9, -13), 40)


@sahna('a_kengaytir', 1)
def a_kengaytir_1():
    """Bola «Sut!» deydi (pufakda krujka); ona kengaytiradi: «Sut ichamiz» (krujka va ichayotgan yuz), krujkani beradi."""
    s = Sahna(9)
    ona = Ona(s, 72, k=1.0).qara(4, 1)
    bola = Kichkintoy(s, 232, k=1.04).qara(-4, 0)
    tut = ona.mahalliy(112, 214)
    ber = (176, 212)
    ona.qol('ong', tut, {0: tut, 56: tut, 66: ona.mahalliy(*ber), 72: ona.mahalliy(*ber), 82: tut, 100: tut})
    ona.gapir(30, 54, qadam=9, kalit=False).kul(30, 99)
    korsat = (-38, -62)
    lab = (-12, -66)
    ol = bola.mahalliy(ber[0] + 12, ber[1] - 2)
    bola.qol('ch', korsat, {0: 'dam', 4: korsat, 26: korsat, 32: 'dam', 60: 'dam', 66: ol, 72: ol, 80: lab, 94: lab, 98: 'dam', 100: 'dam'})
    bola.gapir(6, 22, qadam=7).kul(80, 99, kalit=False).qis(30)
    krujka_ona = f'<g {s.korin((0, 70), (98, 100))}>{ona.kaftda("ong", stakan(0, 0, 24, AQL), siljish=(0, 12))}</g>'
    krujka_bola = f'<g {s.korin((70, 96), kalit=False)}>{bola.kaftda("ch", stakan(0, 0, 24, AQL), siljish=(4, 10))}</g>'
    bola_ogiz = bola.yuz_sahnada('gap_ch')
    p_bola = pufak(170, 134, 48, 44, dum=(bola_ogiz[0] - 170, bola_ogiz[1] - 134 + 4), ich=stakan(0, 14, 24, AQL), style=s.mayin((6, 28)))
    p_ona = pufak(126, 52, 82, 60, dum=(-34, 56), ich=_ichish_belgi(), style=s.mayin((30, 58)))
    return s.svg(soya(72, 52) + ona.chiz(qolsiz=('ong',)) + soya(232, 25) + bola.chiz(qolsiz=('ch',)) + krujka_ona + ona.qol_svg('ong')
                 + bola.qol_svg('ch') + krujka_bola + p_bola + p_ona + chaqna(s, [(214, 150, 0.7)], 82, 96))


@sahna('a_kengaytir', 2)
def a_kengaytir_2():
    """Bola mashinachani koʻrsatadi — ona darhol nomlaydi (pufakda mashina)."""
    s = Sahna(7)
    ona = Ona(s, 66, k=1.0).qara(4, 2, {0: (3, 1), 14: (3, 1), 18: (4, 3), 100: (4, 3)})
    ona.gapir(18, 50, qadam=9).kul(20, 99)
    bola = Kichkintoy(s, 182, k=1.02).qara(4, 3)
    korsat = (44, -48)
    bola.qol('ong', korsat, {0: 'dam', 8: 'dam', 14: korsat, 80: korsat, 88: 'dam', 100: 'dam'})
    bola.kul(52, 99).qis(54)
    mx = 284
    return s.svg(soya(66, 52) + ona.chiz() + soya(182, 24) + bola.chiz() + soya(mx, 26, 5) + narsa('mashina', mx, YER - 16, 52)
                 + pufak(124, 56, 66, 56, dum=(-38, 52), ich=narsa('mashina', 0, 2, 44), style=s.mayin((16, 82)))
                 + nuqtali(212, 206, mx - 26, YER - 30, strelka='bir', style=s.mayin((14, 84)))
                 + chaqna(s, [(mx - 20, YER - 46, 0.8), (mx + 22, YER - 40, 0.6)], 16, 34))


@sahna('a_kengaytir', 3)
def a_kengaytir_3():
    """Ona tik turib gapirsa, bola boshini koʻtarib qaraydi; ona choʻkkalab, koʻzlari bir chiziqda gaplashadi."""
    s = Sahna(9)
    X = 100
    tik = Ona(s, X, k=0.92, holat='tik').qara(3, 4).gapir(6, 26, qadam=9)
    tiz = Ona(s, X + 4, k=0.92).qara(4, 1).gapir(44, 80, qadam=9).kul(44, 99)
    tiz.egil(10)
    bola = Kichkintoy(s, 226, k=1.16).qara(-3, -4, {0: (-3, -4), 32: (-3, -4), 40: (-4, 0), 100: (-4, 0)}).kul(46, 99)
    bola.qatlam('qosh_baland', (4, 32), kalit=False)
    tik_g = f'<g {s.harakat(O(0), {0: O(1), 30: O(1), 36: O(0), 96: O(0), 100: O(1)}, ease="linear")}>{tik.chiz()}</g>'
    tiz_g = f'<g {s.harakat(O(1), {0: O(0), 32: O(0), 38: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease="linear")}>{tiz.chiz()}</g>'
    k1, k2 = tik.yuz_sahnada('koz'), bola.yuz_sahnada('koz')
    t1, t2 = tiz.yuz_sahnada('koz'), bola.yuz_sahnada('koz')
    past = nuqtali(k1[0] + 30, k1[1] + 10, k2[0] - 34, k2[1] - 6, strelka='yoq', style=s.mayin((4, 30), kalit=False))
    teng = nuqtali(t1[0] + 34, (t1[1] + t2[1]) / 2, t2[0] - 34, (t1[1] + t2[1]) / 2, strelka='ikki', style=s.mayin((44, 92)))
    tush = nuqtali(X + 44, 96, X + 44, 150, strelka='bir', style=s.mayin((26, 42), kalit=False))
    return s.svg(soya(X, 50) + tik_g + tiz_g + soya(226, 26) + bola.chiz() + past + teng + tush
                 + yurak((t1[0] + t2[0]) / 2, (t1[1] + t2[1]) / 2 - 30, 1.0, s.suz(70, 96, dy=-14, kalit=False)))


# ---------------- j_yigishtir: Yigʻishtirish qoʻshigʻi ----------------

def _takror_belgi():
    """«Har doim bir xil qoʻshiq»: nota va uni oʻrab turgan aylanma strelka."""
    return (nota(-2, 6, 1.0) + f'<path d="M14 -10 A18 18 0 1 1 -4 -18" fill="none" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>'
            + _strelka('M-4 -18 L-3 -18', (2, -18.5), 0))


YG_SAVAT = 250


def _sochilgan():
    return kubik(138, YER, 22, AQL, 'romb', burchak=-8) + top(172, YER - 12, 12) + narsa('mashina', 206, YER - 14, 40)


@sahna('j_yigishtir', 1)
def j_yigishtir_1():
    """Oʻyindan keyin ona har safar bir xil qoʻshiqni aytadi; bola tebranib tinglaydi."""
    s = Sahna(7)
    ona = Ona(s, 70, k=1.0).qara(4, 1).kul(0, 99).gapir(4, 96, qadam=12)
    ona.bosh(0, {0: 0, 15: -5, 35: 5, 55: -5, 75: 5, 95: 0, 100: 0})
    bola = Kichkintoy(s, 298, k=0.94).qara(-4, 0).kul(10, 99)
    bola.qism('tana', s.bur(0, {0: 0, 15: 4, 35: -4, 55: 4, 75: -4, 95: 0, 100: 0}, nuqta=(0, -30)))
    so, sold = savat(YG_SAVAT, YER, 50, 32)
    notalar = (nota(24, 112, 1.1, s.suz(4, 44, dx=-8, dy=-30)) + nota(34, 136, 0.9, s.suz(30, 70, dx=-10, dy=-28), rang=QUYOSH, juft=True)
               + nota(26, 124, 1.0, s.suz(58, 98, dx=-8, dy=-30, kalit=False)))
    return s.svg(soya(70, 52) + ona.chiz() + _sochilgan() + soya(298, 22) + bola.chiz() + so + sold
                 + pufak(176, 52, 64, 60, dum=(-62, 60), ich=_takror_belgi()) + notalar)


def _toy_yol(s, nuqtalar, ich, kalit, ko=(0, 100)):
    """Oʻyinchoq sahnada yuradi (ich (0, 0) atrofida); ko — asta koʻrinadigan oraliq (boshida paydo, oxirida yoʻqoladi)."""
    st = s.yur(kalit, nuqtalar)
    return f'<g {_koz_kor(s, *ko, 4)}><g {st}>{ich}</g></g>'


@sahna('j_yigishtir', 2)
def j_yigishtir_2():
    """Ona toʻpni, bola mashinachani savatga soladi — birga yigʻishtirishadi."""
    s = Sahna(8)
    SX = 170
    ona = Ona(s, 74, k=1.0).qara(4, 3).kul(40, 99)
    EG = 20
    TOP = (126, YER - 12)
    ust = (SX - 6, 204)
    ona.egil(EG, {0: 0, 6: 0, 14: EG, 36: EG, 44: 0, 100: 0})
    g = lambda X, Y: _egik(ona, X, Y - 12, EG)
    ona.qol('ong', g(*ust), {0: 'dam', 6: 'dam', 14: g(*TOP), 20: g(*TOP), 30: g(*ust), 36: g(*ust), 44: 'dam', 100: 'dam'})
    bola = Kichkintoy(s, 232, k=1.05).qara(-4, 3).kul(64, 99)
    tep = bola.mahalliy(SX + 14, 196)
    bola.qol('ch', 'dam', {0: 'dam', 46: 'dam', 56: tep, 62: tep, 70: 'dam', 100: 'dam'})
    so, sold = savat(SX, YER, 64, 36)
    ichi = (SX - 8, YER - 30)                     # savat ichida: tepasi chetidan koʻrinib turadi
    top_ = _toy_yol(s, {0: TOP, 20: TOP, 30: ust, 36: ust, 42: ichi, 100: ichi}, top(0, 0, 12), ust)
    hx, hy = bola.sahnaga(*tep)
    mash_qol = f'<g {s.korin((0, 62), (98, 100))}>{bola.kaftda("ch", narsa("mashina", 0, 0, 34), siljish=(0, 9))}</g>'
    mash_tush = _toy_yol(s, {0: (hx, hy + 9), 62: (hx, hy + 9), 70: (SX + 14, YER - 30), 100: (SX + 14, YER - 30)}, narsa('mashina', 0, 0, 34),
                         (SX + 14, YER - 30))
    mash_tush = f'<g {s.korin((62, 98), kalit=False)}>{mash_tush}</g>'
    return s.svg(soya(74, 52) + ona.chiz(qolsiz=('ong',)) + kubik(124, YER, 22, AQL, 'romb', burchak=-8) + soya(232, 25) + bola.chiz(qolsiz=('ch',))
                 + so + top_ + mash_tush + sold + ona.qol_svg('ong') + mash_qol + bola.qol_svg('ch')
                 + chaqna(s, [(SX - 20, YER - 56, 0.7)], 40, 54) + chaqna(s, [(SX + 22, YER - 58, 0.7)], 70, 84))


@sahna('j_yigishtir', 3)
def j_yigishtir_3():
    """Bola oxirgi kubikni savatga soladi; ona qarsak chalib maqtaydi; bola quvonadi."""
    s = Sahna(8)
    SX = 168
    ona = Ona(s, 74, k=1.0).qara(4, 2).kul(36, 99).gapir(40, 72, qadam=9)
    chapak(ona, 38, 70, marta=4, y=-84, keng=22, kalit_birga=True)
    bola = Kichkintoy(s, 232, k=1.05).qara(-4, 3, {0: (-4, 3), 30: (-4, 3), 36: (-4, 0), 100: (-4, 0)}).kul(36, 99)
    tep = bola.mahalliy(SX + 12, 196)
    bola.qol('ch', 'dam', {0: tep, 16: tep, 26: 'dam', 88: 'dam', 98: tep, 100: tep})
    so, sold = savat(SX, YER, 64, 36)
    hx, hy = bola.sahnaga(*tep)
    kub_qol = f'<g {s.korin((0, 16), (94, 100), kalit=False)}>{bola.kaftda("ch", kubik(0, 12, 20, ANOR, "uchburchak"))}</g>'
    kub_tush = f'<g {s.korin((16, 94))}><g {s.yur((SX + 10, YER - 22), {0: (hx, hy + 2), 16: (hx, hy + 2), 24: (SX + 10, YER - 22), 100: (SX + 10, YER - 22)})}>{kubik(0, 0, 20, ANOR, "uchburchak")}</g></g>'
    ichida = top(SX - 16, YER - 30, 12) + narsa('mashina', SX - 2, YER - 32, 32)
    return s.svg(soya(74, 52) + ona.chiz() + soya(232, 25) + f'<g {s.sakra(36, 52, dy=-6)}>{bola.chiz(qolsiz=("ch",))}</g>'
                 + so + ichida + kub_tush + sold + f'<g {s.sakra(36, 52, dy=-6)}>{bola.qol_svg("ch")}{kub_qol}</g>'
                 + pufak(150, 56, 60, 54, dum=(-46, 50), ich=yurak(0, 4, 1.6), style=s.mayin((40, 92)))
                 + chaqna(s, [(SX - 26, YER - 60, 0.8), (SX + 26, YER - 64, 0.7), (232, 120, 0.8)], 28, 60))


# ---------------- j_yordamchi: Kichik yordamchi ----------------

YR_SAVAT = 274


@sahna('j_yordamchi', 1)
def j_yordamchi_1():
    """Ona kir yigʻyapti; bola paypoqni olib, savatga eltib soladi."""
    s = Sahna(9)
    ona = Ona(s, 64, k=1.0).qara(4, 3).kul(60, 99)
    ona.qol('ong', ona.mahalliy(112, 236), tomon='past')
    uyum = futbolka(126, YER - 12, 1.1, rang=AQL) + paypoq(108, YER - 18, 1.0, rang=JAMIYAT, burchak=60) + futbolka(140, YER - 22, 1.0, rang=QUYOSH, burchak=-12)
    X0, DX = 162, 46
    bola = Kichkintoy(s, X0, k=1.02).qara(4, 2).kul(66, 99)
    tut = (24, -40)
    yur = _yurish(s, bola, 8, 50, DX, qadam=4, kalit=1.0)
    tash = bola.mahalliy(YR_SAVAT - 22 - DX, 204)          # savatning chap qismi ustida (yurib kelgandan keyin)
    bola.qol('ong', tash, {0: tut, 50: tut, 58: tash, 66: tash, 72: 'dam', 92: 'dam', 98: tut, 100: tut})
    so, sold = savat(YR_SAVAT, YER, 56, 40, rang=MUHIT)
    kuzat = f'<g {_koz_kor(s, 0, 100, 3)}>'
    paypoq_qol = f'<g {s.korin((0, 66), kalit=False)}>{bola.kaftda("ong", paypoq(0, 6, 1.0, rang=ANOR, burchak=-10))}</g>'
    # tashlangan paypoq savatga tushadi
    hx, hy = bola.sahnaga(*tash)
    hx, hy = hx + DX, hy + 6
    ich = (YR_SAVAT - 12, YER - 36)
    tush = f'<g {s.korin((66, 97))}><g {s.yur(ich, {0: (hx, hy), 66: (hx, hy), 74: ich, 100: ich})}>{paypoq(0, 0, 1.0, rang=ANOR, burchak=-30)}</g></g>'
    return s.svg(soya(64, 52) + ona.chiz(qolsiz=('ong',)) + uyum + ona.qol_svg('ong') + so + tush + sold
                 + kuzat + f'<g {yur}>{soya(X0, 24)}{bola.chiz(qolsiz=("ong",))}{paypoq_qol}{bola.qol_svg("ong")}</g></g>'
                 + chaqna(s, [(YR_SAVAT - 20, YER - 60, 0.8), (YR_SAVAT + 24, YER - 66, 0.6)], 70, 88))


def _supur(s, odam, tepa, past_uz, uzun, burchak, tebran, a, b, marta=3):
    """Supurgi bilan supurish: yuqori qoʻl `tepa` da (sahna), supurgi shu nuqta atrofida burchak±tebran
    oraligʻida tebranadi (a..b); pastki qoʻl dastada `past_uz` px pastda. Qaytaradi: supurgi SVG."""
    d = (b - a) / (2 * marta)
    bur = {0: burchak, a: burchak}
    for i in range(2 * marta):
        bur[a + d * (i + 0.5)] = burchak + (tebran if i % 2 == 0 else -tebran)
    bur[b], bur[100] = burchak, burchak
    nuqta = lambda br: (tepa[0] - past_uz * math.sin(math.radians(br)), tepa[1] + past_uz * math.cos(math.radians(br)))
    return bur, nuqta


@sahna('j_yordamchi', 2)
def j_yordamchi_2():
    """Ona supuradi — bola kichik supurgisi bilan uni takrorlaydi (biroz keyin)."""
    s = Sahna(8)
    ona = Ona(s, 86, k=0.92, holat='tik').qara(4, 4).kul(56, 99)
    O_TEPA, O_BUR = (104, 176), -26
    o_bur, o_nuqta = _supur(s, ona, O_TEPA, 30, 80, O_BUR, 12, 8, 48)
    ona.qol('ong', ona.mahalliy(*O_TEPA), tomon='past')
    ona.qol('ch', ona.mahalliy(*o_nuqta(O_BUR)), {p: ona.mahalliy(*o_nuqta(v)) for p, v in o_bur.items()}, tomon='past')
    o_supurgi = supurgi(*O_TEPA, 80, 0, style=s.bur(O_BUR, o_bur, nuqta=(0, 0)))
    bola = Kichkintoy(s, 248, k=1.05).qara(-4, 4).kul(70, 99)
    B_TEPA, B_BUR = (252, 200), 26
    b_bur, b_nuqta = _supur(s, bola, B_TEPA, 20, 60, B_BUR, 12, 44, 84)
    bola.qol('ong', bola.mahalliy(*B_TEPA))
    bola.qol('ch', bola.mahalliy(*b_nuqta(B_BUR)), {p: bola.mahalliy(*b_nuqta(v)) for p, v in b_bur.items()}, tomon='past')
    b_supurgi = supurgi(*B_TEPA, 66, 0, k=0.8, style=s.bur(B_BUR, b_bur, nuqta=(0, 0)))
    chang = ''.join(f'<circle cx="{x}" cy="{YER - 4}" r="2.2" fill="{KULRANG}" opacity="0.6" {s.harakat(O(0), {0: f"transform:translateX(0);{O(0)}", a: f"transform:translateX(0);{O(0.7)}", a + 30: f"transform:translateX({dx}px);{O(0)}", 100: f"transform:translateX({dx}px);{O(0)}"}, ease="ease-out")}/>'
                    for x, a, dx in ((150, 10, 18), (160, 22, 14), (154, 34, 16), (204, 46, -16), (196, 58, -14), (210, 70, -12)))
    korsat = nuqtali(140, 100, 220, 120, strelka='bir', style=s.mayin((36, 60)))
    return s.svg(soya(86, 40) + ona.chiz(qolsiz=('ong', 'ch')) + o_supurgi + ona.qol_svg('ong') + ona.qol_svg('ch')
                 + soya(248, 25) + bola.chiz(qolsiz=('ong', 'ch')) + b_supurgi + bola.qol_svg('ong') + bola.qol_svg('ch') + chang + korsat)


def _aniq_belgi():
    """Aniq maqtov: «Paypoqni savatga solding!» — paypoq, strelka, savat."""
    so, sold = savat(16, 22, 30, 18, rang=MUHIT)
    return paypoq(-18, -4, 0.9, rang=ANOR, burchak=-20) + _strelka('M-6 -6 Q4 -14 10 -6', (11, -2), 70) + so + sold


@sahna('j_yordamchi', 3)
def j_yordamchi_3():
    """Ona bola nima qilganini aniq aytib maqtaydi: pufakda paypoq va savat; bola quvonadi."""
    s = Sahna(7)
    ona = Ona(s, 70, k=1.0).qara(4, 2).kul(0, 99).gapir(10, 60, qadam=9)
    kaft = (52, -70)
    ona.qol('ong', kaft, {0: 'dam', 8: kaft, 70: kaft, 80: 'dam', 100: 'dam'})
    bola = Kichkintoy(s, 206, k=1.04).qara(-4, 0).kul(20, 99)
    so, sold = savat(276, YER, 56, 40, rang=MUHIT)
    ichi = paypoq(266, YER - 40, 1.0, rang=ANOR, burchak=-30) + futbolka(286, YER - 38, 0.9, rang=AQL, burchak=14)
    return s.svg(soya(70, 52) + ona.chiz() + soya(206, 25) + f'<g {s.sakra(30, 44, dy=-6)}>{bola.chiz()}</g>' + so + ichi + sold
                 + pufak(150, 56, 78, 60, dum=(-48, 50), ich=_aniq_belgi(), style=s.mayin((10, 72)))
                 + yurak(240, 130, 1.1, s.suz(30, 70, dy=-18)) + chaqna(s, [(206, 112, 0.8), (178, 130, 0.6)], 28, 50))


# ---------------- q_mehr: Mehribon javob ----------------

def _tomchi(x, y, style=''):
    """Koʻz yoshi tomchisi."""
    return (f'<g transform="translate({x:.1f} {y:.1f})"><g {style}><path d="M0 -5.5 Q4.6 1.2 0 4.6 Q-4.6 1.2 0 -5.5 Z" '
            f'fill="{AQL_FON}" stroke="{AQL}" stroke-width="1.8" stroke-linejoin="round"/></g></g>')


@sahna('q_mehr', 1)
def q_mehr_1():
    """Opa xafa (koʻz yoshi). Ona bolaning yelkasiga qoʻl qoʻyib, opaga qaraydi va hisni nomlaydi: pufakda xafa yuz.
    Bola onasiga qaraydi va oʻzi ham aytadi (kichik pufakda xafa yuz)."""
    s = Sahna(8)
    ona = Ona(s, 62, k=1.0).qara(4, 1).gapir(12, 42, qadam=9).qatlam('qosh_xafa', (10, 50), kalit=True)
    bola = Kichkintoy(s, 160, k=1.0).qara(4, 1, {0: (4, 1), 44: (4, 1), 48: (-4, -2), 56: (-4, -2), 60: (4, 1), 100: (4, 1)})
    bola.gapir(62, 82, qadam=8, kalit=False).qatlam('qosh_xafa', (60, 90), kalit=False)
    yelka = bola.sahnaga(*bola.yelka('ch'))
    ona.qol('ong', ona.mahalliy(yelka[0] + 3, yelka[1] + 3))
    qiz = Qiz(s, 270, k=0.84).qara(-3, 4).bosh(-6)
    qiz.qatlam('qosh_xafa').qatlam('ogiz_xafa').qis(30, 76)
    kz = qiz.yuz_sahnada('koz_ch')
    yosh = _tomchi(kz[0] - 1, kz[1] + 8, s.suz(4, 40, dy=16)) + _tomchi(kz[0] - 1, kz[1] + 8, s.suz(50, 86, dy=16, kalit=False))
    bo = bola.yuz_sahnada('gap_ong')
    p_ona = pufak(124, 50, 66, 58, dum=(-32, 56), ich=yuz_rasm(0, 0, 40, fon=QUYOSH, ifoda='xafa'), style=s.mayin((10, 52)))
    p_bola = pufak(212, 116, 44, 40, dum=(bo[0] - 212, bo[1] - 116 + 2), ich=yuz_rasm(0, 0, 28, fon=QUYOSH, ifoda='xafa'),
                   style=s.mayin((58, 90), kalit=False))
    return s.svg(soya(62, 52) + ona.chiz(qolsiz=('ong',)) + soya(160, 25) + bola.chiz() + ona.qol_svg('ong')
                 + soya(270, 28) + qiz.chiz() + yosh + p_ona + p_bola)


QM_AX, QM_OL = 228, 80   # ayiqcha (2-sahna): pastki oʻrtasi, oʻlchami
QM_YIQ = -84             # chapga (ona tomonga) yiqiladi


def _ayiq_nuqta(burchak, dx=0, dy=0):
    """Ayiqcha boshidagi nuqta (markazdan dx, dy; tik holatda), pastki chap burchak atrofida `burchak` ga agʻdarilganda."""
    k = QM_OL / 100
    M = (QM_AX - 19 * k / 0.72, YER)
    H = (QM_AX + dx, YER - 64 * k + dy)
    return _aylan_nuqta(H, M, burchak), M


@sahna('q_mehr', 2)
def q_mehr_2():
    """Ayiqcha yiqiladi. Ona: «Ogʻridimi?» (xavotirli qosh, ovoz), boshini silaydi, yuraklar chiqadi;
    keyin ayiqcha yana turadi. Bola diqqat bilan kuzatadi."""
    s = Sahna(9)
    Y = QM_YIQ
    _, M = _ayiq_nuqta(0)
    ayiq_bur = {0: 0, 8: 0, 16: Y - 6, 19: Y + 4, 22: Y, 84: Y, 89: Y * 0.55, 95: 0, 100: 0}
    ayiqcha = f'<g {s.bur(Y, ayiq_bur, nuqta=M)}>{ayiq(QM_AX, YER, QM_OL)}</g>'
    OX = 70
    ona = Ona(s, OX, k=1.0).qara(4, 3, {0: (3, 1), 10: (3, 1), 16: (4, 3), 100: (4, 3)})
    ona.gapir(22, 38, qadam=8, kalit=False).qatlam('qosh_xafa', (18, 46), kalit=False).kul(92, 99, kalit=False)
    EG = 14
    ona.egil(EG, {0: 0, 34: 0, 42: EG, 88: EG, 96: 0, 100: 0})
    yon = lambda b, d: _ayiq_nuqta(b, 0.3 * QM_OL, d)[0]     # yiqilganda boshning tepaga qaragan yoni
    a1, a2 = yon(Y, -10), yon(Y, 10)
    a1, a2 = (a1[0], a1[1]), (a2[0], a2[1])
    yol = {0: 'dam', 36: 'dam', 44: _egik(ona, *a2, EG)}
    for i, t in enumerate((50, 56, 62, 68, 74, 80)):
        yol[t] = _egik(ona, *(a1 if i % 2 == 0 else a2), EG)
    yol[84] = _egik(ona, *yon(Y, 0), EG)
    yol[87] = _egik(ona, *yon(Y * 0.74, 0), EG)
    yol[94] = 'dam'
    yol[100] = 'dam'
    ona.qol('ong', _egik(ona, *a1, EG), yol)
    bola = Kichkintoy(s, 286, k=1.0).qara(-4, 3, {0: (-4, 0), 10: (-4, 0), 16: (-4, 3), 100: (-4, 3)})
    bola.qatlam('qosh_baland', (14, 40), kalit=False).ogiz(16, 30, kalit=False).kul(56, 98).qis(46)
    og = ona.yuz_sahnada('gap_ong')
    tovush = ovoz(og[0] + 6, og[1] - 4, yon=1, style=s.mayin((22, 40), kalit=False), k=0.9)
    H = _ayiq_nuqta(Y)[0]
    yuraklar = (yurak(H[0] + 4, H[1] - 40, 1.0, s.suz(52, 80, dy=-20)) + yurak(H[0] + 28, H[1] - 30, 0.8, s.suz(62, 90, dy=-18, kalit=False)))
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(QM_AX - 22, 40) + ayiqcha + ona.qol_svg('ong')
                 + soya(286, 25) + bola.chiz() + tovush + yuraklar)


@sahna('q_mehr', 3)
def q_mehr_3():
    """Bola ayiqchaning boshini silaydi; ona quvonib qarsak chaladi va maqtaydi: pufakda ayiqcha va yurak."""
    s = Sahna(8)
    ona = Ona(s, 66, k=1.0).qara(4, 2).kul(0, 99).gapir(44, 70, qadam=9, kalit=False)
    chapak(ona, 40, 66, marta=3, y=-84, keng=22)
    AX, OL = 246, 56
    bola = Kichkintoy(s, 200, k=1.04).qara(3, 4, {0: (3, 4), 40: (3, 4), 46: (-4, 0), 100: (-4, 0)}).kul(46, 99).qis(24)
    tepa = (AX, YER - 98 * OL / 100 + 2)
    a1, a2 = bola.mahalliy(tepa[0] - 12, tepa[1] + 2), bola.mahalliy(tepa[0] + 3, tepa[1] - 1)
    yol = {0: 'dam', 4: a1}
    for i, t in enumerate((10, 16, 22, 28, 34)):
        yol[t] = a2 if i % 2 == 0 else a1
    yol[40] = 'dam'
    yol[100] = 'dam'
    bola.qol('ong', a1, yol)
    maqtov = ayiq(-12, 20, 34) + yurak(16, -6, 1.2)
    return s.svg(soya(66, 52) + ona.chiz() + soya(AX, 30) + ayiq(AX, YER, OL) + soya(200, 25)
                 + f'<g {s.sakra(74, dy=-6)}>{bola.chiz()}</g>'
                 + pufak(140, 54, 70, 58, dum=(-38, 52), ich=maqtov, style=s.mayin((42, 90)))
                 + yurak(AX + 12, 192, 1.0, s.suz(8, 40, dy=-18)) + yurak(222, 120, 1.1, s.suz(60, 92, dy=-18, kalit=False))
                 + chaqna(s, [(200, 116, 0.8), (174, 132, 0.6)], 70, 90))


# ---------------- a_goyo: «Goʻyo» oʻyini ----------------

AYIQ_RANG = TANA          # ayiqcha belgisining rangi (dizayn/belgilar/ayiqcha.svg bilan bir xil)


def _qoshiq(uzun=30, ovqat='', style=''):
    """Qoshiq: (0, 0) — dastasi (kaftda), choʻmichi +x tomonda. ovqat: choʻmichdagi ovqatning style i."""
    q = f'<ellipse cx="{uzun - 1}" cy="-0.5" rx="5" ry="2.6" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.4" {ovqat}/>' if ovqat else ''
    return (f'<g {style}><path d="M-5 0 L{uzun - 9} 0" stroke="{SIYOH}" stroke-width="6.4" stroke-linecap="round"/>'
            f'<path d="M-5 0 L{uzun - 9} 0" stroke="{AQL_FON}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<ellipse cx="{uzun - 1}" cy="0" rx="8.5" ry="5.2" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2.2"/>{q}</g>')


def _qoshiq_uchi(kaft, burchak, uzun=30):
    """Kaft nuqtasidan qoshiq choʻmichigacha (sahnada)."""
    a = math.radians(burchak)
    return kaft[0] + (uzun - 1) * math.cos(a), kaft[1] + (uzun - 1) * math.sin(a)


def _kaft_uchun(uch, burchak, uzun=30):
    """Choʻmich `uch` nuqtada boʻlishi uchun kaft qayerda turishi kerak."""
    a = math.radians(burchak)
    return uch[0] - (uzun - 1) * math.cos(a), uch[1] - (uzun - 1) * math.sin(a)


def _ayiq_yuz(x, y, olcham, burchak=0, uyqu=False):
    """Ayiqcha va (uyqu=True) yumuq koʻzlar: belgi koordinatasida ustidan chiziladi."""
    k = olcham / 100
    ich = ayiq(x, y, olcham, burchak=burchak)
    if uyqu:
        sw = min(1.2 / k, 3.2) * 2
        yum = ''.join(f'<circle cx="{cx}" cy="30" r="4" fill="{AYIQ_RANG}"/><path d="M{cx - 4.5} 29 Q{cx} 34 {cx + 4.5} 29" fill="none" stroke="{SIYOH}" '
                      f'stroke-width="{sw:.2f}" stroke-linecap="round"/>' for cx in (31, 49))
        ich += f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k:g}) translate(-40 -98)">{yum}</g>'
    return ich


GY_AX, GY_OL = 186, 70        # 1-sahna: ayiqcha yostiqchada
GY_PI = 128                   # piyola


@sahna('a_goyo', 1)
def a_goyo_1():
    """Ona piyoladan qoshiqda olib, ayiqchani «boqadi» (uch marta); ayiqcha quvonib sakraydi.
    Bola qiziqib qaraydi, har gal ogʻzini ochadi."""
    s = Sahna(8)
    ona = Ona(s, 70, k=1.0).qara(4, 3)
    asos_y = YER - 16
    ogiz = (GY_AX - 9, asos_y - 56 * GY_OL / 100 + 3)
    B_UCH, B_BUR = (GY_PI - 2, YER - 22), 40
    M_BUR = -8
    B, M = _kaft_uchun(B_UCH, B_BUR), _kaft_uchun(ogiz, M_BUR)
    yol, bur = {0: B}, {0: B_BUR}
    for t0 in (6, 28, 50):
        yol[t0], yol[t0 + 4], yol[t0 + 12], yol[t0 + 16] = B, B, M, M
        bur[t0], bur[t0 + 4], bur[t0 + 12], bur[t0 + 16] = B_BUR, B_BUR, M_BUR, M_BUR
    yol[74], yol[100] = B, B
    bur[74], bur[100] = B_BUR, B_BUR
    ona.qol('ong', M, yol, sahnada=True)
    ona.ogiz((16, 22), (38, 44), (60, 66)).kul(70, 99, kalit=False)
    ovqat = s.korin((10, 18), (32, 40), (54, 62))
    qoshiq = ona.kaftda('ong', _qoshiq(ovqat=ovqat, style=s.bur(M_BUR, bur, nuqta=(0, 0))))
    bola = Chaqaloq(s, 270, k=1.08, soch='kalta').qara(-4, 2).ogiz((18, 24), (40, 46), (62, 68)).kul(70, 99, kalit=False).qis(30)
    ayiqcha = f'<g {s.sakra(18, 40, 62, dy=-5, eni=4)}>{ayiq(GY_AX, asos_y, GY_OL)}</g>'
    pi = narsa('piyola', GY_PI, YER - 15, 44)
    return s.svg(soya(70, 52) + ona.chiz(qolsiz=('ong',)) + soya(GY_AX, 32) + yostiqcha(GY_AX, YER - 9, 58, 18, rang=QALB) + ayiqcha
                 + soya(270, 30) + bola.chiz() + soya(GY_PI, 22, 4) + pi + qoshiq + ona.qol_svg('ong')
                 + chaqna(s, [(GY_AX + 26, 186, 0.8), (GY_AX - 4, 160, 0.6)], 66, 86))


def _sorov_belgi(x, y, k=1.0, rang=SIYOH):
    """Soʻroq belgisi (shakl, matn emas)."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-5 -7 Q-5 -13 1 -13 Q7 -13 7 -7.5 Q7 -3.5 2 -1.5 Q1 -1 1 2.5" fill="none" '
            f'stroke="{rang}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="1" cy="8" r="2" fill="{rang}"/></g>')


def _boqasanmi_belgi():
    """«Ayiqcha och, boqasanmi?»: ayiqcha, qoshiq va soʻroq."""
    return ayiq(-16, 22, 40) + f'<g transform="translate(17 1) rotate(180)">{_qoshiq(22)}</g>' + _sorov_belgi(24, -12, 0.9, AQL)


@sahna('a_goyo', 2)
def a_goyo_2():
    """Ona soʻraydi: «Ayiqcha och, uni boqasanmi?» (pufakda ayiqcha, qoshiq, soʻroq) va bolaga ishora qiladi.
    Bola qoshiqni olib, ayiqchani ikki marta boqadi, keyin qoshiqni piyolaga qoʻyadi. Ona quvonadi."""
    s = Sahna(9)
    ona = Ona(s, 62, k=1.0).qara(4, 2).gapir(6, 32, qadam=9).kul(50, 99)
    kaft = (56, -60)
    ona.qol('ong', kaft, {0: 'dam', 6: kaft, 34: kaft, 42: 'dam', 100: 'dam'})
    AX, OL = 188, 66
    asos_y = YER - 16
    PI = 230
    bola = Chaqaloq(s, 268, k=1.08, soch='kalta').qara(-4, 2, {0: (-4, -2), 32: (-4, -2), 38: (-4, 2), 100: (-4, 2)})
    bola.kul(84, 99, kalit=False).qis(20)
    U = 22
    ogiz = (AX + 8, asos_y - 56 * OL / 100 + 3)
    B_BUR, M_BUR = 120, 186
    B, M = _kaft_uchun((PI - 2, YER - 20), B_BUR, U), _kaft_uchun(ogiz, M_BUR, U)
    yol = {0: 'dam', 38: 'dam', 44: B, 46: B, 54: M, 58: M, 64: B, 66: B, 74: M, 78: M, 86: B, 88: B, 94: 'dam', 100: 'dam'}
    bur = {0: B_BUR, 46: B_BUR, 54: M_BUR, 58: M_BUR, 64: B_BUR, 66: B_BUR, 74: M_BUR, 78: M_BUR, 86: B_BUR, 100: B_BUR}
    bola.qol('ch', M, yol, sahnada=True)
    ovqat = s.korin((46, 56), (66, 76))
    qolda = f'<g {s.korin((44, 88))}>{bola.kaftda("ch", _qoshiq(U, ovqat=ovqat, style=s.bur(M_BUR, bur, nuqta=(0, 0))))}</g>'
    piyolada = f'<g {s.korin((0, 44), (88, 100), kalit=False)}><g transform="translate({bola.sahnaga(*B)[0]:.1f} {bola.sahnaga(*B)[1]:.1f})">{_qoshiq(U, style=s.harakat(T(f"rotate({B_BUR}deg)"), nuqta=(0, 0)))}</g></g>'
    ayiqcha = f'<g {s.sakra(56, 76, dy=-5, eni=4)}>{ayiq(AX, asos_y, OL)}</g>'
    return s.svg(soya(62, 52) + ona.chiz() + soya(AX, 32) + yostiqcha(AX, YER - 9, 56, 18, rang=QALB) + ayiqcha
                 + soya(268, 30) + bola.chiz(qolsiz=('ch',)) + soya(PI, 20, 4) + narsa('piyola', PI, YER - 14, 40) + piyolada
                 + qolda + bola.qol_svg('ch')
                 + pufak(140, 54, 84, 60, dum=(-40, 52), ich=_boqasanmi_belgi(), style=s.mayin((4, 46)))
                 + yurak(120, 120, 1.0, s.suz(80, 98, dy=-16, kalit=False)) + chaqna(s, [(AX + 24, 180, 0.8), (AX - 18, 172, 0.6)], 58, 74))


def _choyshab(x1, x2, y, boyi, rang=QALB_FON, style=''):
    """Ayiqcha ustidagi kichik adyol (yon tomondan): x1..x2, pastki chizigʻi y."""
    return (f'<g {style}><path d="M{x1} {y} Q{x1 - 3} {y - boyi} {x1 + 8} {y - boyi - 2} Q{(x1 + x2) / 2} {y - boyi - 7} {x2 - 4} {y - boyi + 2} '
            f'Q{x2 + 4} {y - boyi / 2} {x2} {y} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="M{x1 + 6} {y - boyi + 6} Q{(x1 + x2) / 2} {y - boyi + 1} {x2 - 6} {y - boyi + 8}" fill="none" stroke="{QALB}" stroke-width="3" stroke-linecap="round"/></g>')


@sahna('a_goyo', 3)
def a_goyo_3():
    """Avval ayiqchani choʻmiltiradi: idishda pufakchalar, bola boshini ishqalaydi. Keyin uxlatadi: yostiqda,
    adyol ostida, koʻzlari yumuq, «z» lar; bola adyolni silaydi, ona ohista gapiradi."""
    s = Sahna(10)
    ona = Ona(s, 64, k=1.0).qara(4, 3).kul(4, 46, kalit=False).gapir(8, 30, qadam=9, kalit=False).kul((4, 46), (58, 96))
    bola = Chaqaloq(s, 268, k=1.08, soch='kalta').qara(-4, 2).kul(4, 46, kalit=False).qis(70)
    # choʻmilish (0–48)
    IX, OL = 206, 66
    a1, a2 = (226, 206), (219, 197)
    # uxlash (54–96)
    AY = YER - 24
    b1, b2 = (216, AY - 14), (228, AY - 12)
    yol = {0: 'dam', 6: a1}
    for i, t in enumerate((11, 16, 21, 26, 31, 36)):
        yol[t] = a2 if i % 2 == 0 else a1
    yol[42], yol[56], yol[62] = 'dam', 'dam', b1
    for i, t in enumerate((68, 74, 80, 86)):
        yol[t] = b2 if i % 2 == 0 else b1
    yol[92], yol[100] = 'dam', 'dam'
    bola.qol('ch', b1, yol, sahnada=True)
    bir = s.harakat(O(0), {0: O(1), 46: O(1), 52: O(0), 96: O(0), 100: O(1)}, ease='linear')
    ikki = s.harakat(O(1), {0: O(0), 48: O(0), 54: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease='linear')
    orqa, old = idish(IX, YER, 86, 32, rang=AQL)
    kopik = ''.join(pufakcha(IX + dx, YER - 32 + dy, r) for dx, dy, r in ((-26, -2, 7), (-12, -6, 9), (22, -4, 8), (32, 0, 6)))
    uchar = ''.join(pufakcha(IX + dx, YER - 60, r, s.suz(a, a + 26, dx=dx2, dy=-30)) for dx, r, a, dx2 in
                    ((-22, 6, 4, -6), (24, 5, 12, 8), (-6, 7, 20, -4), (14, 4, 28, 6)))
    chomil = f'<g {bir}>{soya(IX, 40)}{orqa}{ayiq(IX, YER - 12, OL)}{kopik}{old}{uchar}</g>'
    yostiq = yostiqcha(180, YER - 9, 50, 20, rang=OQ)
    uxla = (f'<g {ikki}>{soya(204, 48)}{yostiq}{_ayiq_yuz(232, YER - 19, 72, -70, uyqu=True)}{_choyshab(198, 244, YER - 3, 30)}'
            f'{uyqu(176, 184, 1.0, s.suz(58, 80, dx=10, dy=-24))}{uyqu(194, 192, 0.8, s.suz(70, 94, dx=10, dy=-22, kalit=False))}</g>')
    og = ona.yuz_sahnada('gap_ong')
    tovush = ovoz(og[0] + 4, og[1] - 2, yon=1, style=s.mayin((8, 30), (62, 80), kalit=False), k=0.8)
    return s.svg(soya(64, 52) + ona.chiz() + chomil + uxla + soya(268, 30) + bola.chiz(qolsiz=('ch',))
                 + bola.qol_svg('ch') + tovush)


# ---------------- t_chiz: Chiz va boʻya ----------------

def _egri(nuqtalar, yopiq=False):
    """Nuqtalar orqali silliq yoʻl (Catmull-Rom). Qaytaradi: (d, namunalar) — namunalar [(uzunlik, (x, y)), ...]."""
    P = list(nuqtalar)
    if yopiq:
        P = [P[-1]] + P + [P[0], P[1]]
    else:
        P = [P[0]] + P + [P[-1]]
    d = f'M{P[1][0]:.1f} {P[1][1]:.1f}'
    nam, L = [(0.0, P[1])], 0.0
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
        eski = p1
        for j in range(1, 9):
            t = j / 8
            v = tuple((1 - t) ** 3 * p1[q] + 3 * (1 - t) ** 2 * t * c1[q] + 3 * (1 - t) * t * t * c2[q] + t ** 3 * p2[q] for q in (0, 1))
            L += math.hypot(v[0] - eski[0], v[1] - eski[1])
            eski = v
            nam.append((L, v))
    return d, nam


def _doira_nuqtalar(cx, cy, r, bosh=-90, n=8, ry=None):
    ry = ry or r
    return [(cx + r * math.cos(math.radians(bosh + 360 * i / n)), cy + ry * math.sin(math.radians(bosh + 360 * i / n))) for i in range(n)]


def _chizish(s, nuqtalar, a, b, rang=AQL, eni=4.5, yopiq=False, kalit=True):
    """a..b oraligʻida chiziladigan chizgʻi. Qaytaradi: (svg, vaqtlar) — vaqtlar [(foiz, (x, y))] qalam uchi uchun."""
    d, nam = _egri(nuqtalar, yopiq)
    L = nam[-1][0] + 1
    f = lambda v: f'stroke-dashoffset:{v:.1f}'
    st = s.harakat(f(0 if kalit else L), {0: f(L), a: f(L), b: f(0), 100: f(0)}, ease='linear')
    svg = (f'<path d="{d}" fill="none" stroke="{rang}" stroke-width="{eni}" stroke-linecap="round" stroke-linejoin="round" '
           f'stroke-dasharray="{L:.1f} {L:.1f}" {st}/>')
    vaqt = [(a + (b - a) * l / (L - 1), p) for l, p in nam[::2]]
    if vaqt[-1][1] != nam[-1][1]:
        vaqt.append((b, nam[-1][1]))
    return svg, vaqt


MUM_UCH = (-10, -4)       # kaftdan mum qalam uchigacha


def _mum(rang=AQL, uch=MUM_UCH):
    """Yoʻgʻon mum qalam: (0, 0) — kaft, uchi `uch` da."""
    ux, uy = uch
    chiz = f'M{-ux * 0.4:.1f} {-uy * 0.4:.1f} L{ux * 0.78:.1f} {uy * 0.78:.1f}'
    return (f'<path d="{chiz}" stroke="{SIYOH}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="{chiz}" stroke="{rang}" stroke-width="4.4" stroke-linecap="round"/>'
            f'<circle cx="{ux}" cy="{uy}" r="2.8" fill="{rang}" stroke="{SIYOH}" stroke-width="1.6"/>')


def _qalam_yoli(vaqtlar, oldin, keyin, uch=MUM_UCH):
    """Qalam uchi vaqtlari -> kaft yoʻli. oldin/keyin: (foiz, nuqta) qoʻshimcha kadrlar."""
    yol = {t: (p[0] - uch[0], p[1] - uch[1]) for t, p in vaqtlar}
    yol.update(dict(oldin))
    yol.update(dict(keyin))
    return yol


def _ochir(s, a=90, b=96):
    """Chizgʻilar takrorlanish oldidan oʻchadi (boshida chizgʻi hali chizilmagan boʻladi)."""
    return s.harakat(O(1), {0: O(1), a: O(1), b: O(0), 100: O(0)}, ease='linear')


TC_QOGOZ = (118, 110, 152, 116)     # x, y, eni, boyi


@sahna('t_chiz', 1)
def t_chiz_1():
    """Kichkintoy devordagi katta qogʻozga mum qalam bilan erkin chizgʻilaydi; ona yonida quvonib kuzatadi, aralashmaydi."""
    s = Sahna(9)
    ona = Ona(s, 70, k=1.0).qara(4, 1).kul(16, 99)
    bola = Kichkintoy(s, 286, k=1.1).qara(-4, 1).qis(80).kul(76, 99, kalit=False)
    nuqtalar = [(240, 198), (228, 184), (244, 176), (254, 190), (234, 206), (226, 194), (240, 182), (252, 202), (240, 214), (228, 206)]
    chizgi, vaqt = _chizish(s, nuqtalar, 8, 70, rang=ANOR, eni=5)
    bosh_k = (vaqt[0][1][0] - MUM_UCH[0], vaqt[0][1][1] - MUM_UCH[1])
    oxir = (vaqt[-1][1][0] - MUM_UCH[0], vaqt[-1][1][1] - MUM_UCH[1])
    yol = _qalam_yoli(vaqt, [(0, 'dam'), (4, bosh_k)], [(76, oxir), (84, 'dam'), (100, 'dam')])
    bola.qol('ch', oxir, yol, sahnada=True)
    mum = bola.kaftda('ch', _mum(ANOR))
    x, y, eni, boyi = TC_QOGOZ
    return s.svg(qogoz(x, y, eni, boyi) + f'<g {_ochir(s)}>{chizgi}</g>' + soya(70, 52) + ona.chiz() + soya(286, 27)
                 + bola.chiz(qolsiz=('ch',)) + mum + bola.qol_svg('ch')
                 + yurak(120, 120, 1.0, s.suz(74, 94, dy=-16, kalit=False)) + chaqna(s, [(214, 160, 0.7), (256, 150, 0.6)], 72, 88))


ONA_UCH = (10, -6)        # ona oʻng qoʻlida qalam oʻngga-yuqoriga qaraydi


def _kaft(uch_nuqta, uch=MUM_UCH):
    return uch_nuqta[0] - uch[0], uch_nuqta[1] - uch[1]


@sahna('t_chiz', 2)
def t_chiz_2():
    """Ona koʻrsatadi: avval tik chiziq, keyin doira chizadi. Bola qarab turadi, soʻng oʻzi yonida chiziq va doira chizadi."""
    s = Sahna(10)
    ona = Ona(s, 62, k=1.0).qara(4, 1, {0: (4, 1), 40: (4, 1), 46: (4, 3), 100: (4, 3)}).gapir(8, 36, qadam=9, kalit=False).kul(78, 99)
    EG = 10
    ona.egil(EG, {0: 0, 4: EG, 40: EG, 48: 0, 100: 0})
    o_chiz, o_v = _chizish(s, [(130, 134), (130, 176)], 8, 18, rang=KUBIK, eni=5)
    o_doi, o_v2 = _chizish(s, _doira_nuqtalar(158, 166, 13) + [_doira_nuqtalar(158, 166, 13)[0]], 22, 36, rang=KUBIK, eni=5)
    loc = lambda p: _egik(ona, *_kaft(p, ONA_UCH), EG)
    yol = {t: loc(p) for t, p in o_v + o_v2}
    yol.update({0: 'dam', 4: loc(o_v[0][1]), 20: loc(o_v2[0][1]), 40: loc(o_v2[-1][1]), 48: 'dam', 100: 'dam'})
    ona.qol('ong', loc(o_v2[-1][1]), yol)
    o_mum = f'<g {s.korin((3, 46))}>{ona.kaftda("ong", _mum(KUBIK, ONA_UCH))}</g>'
    bola = Kichkintoy(s, 284, k=1.2).qara(-4, -1, {0: (-4, -1), 40: (-4, -1), 46: (-4, 1), 100: (-4, 1)}).kul(80, 99, kalit=False).qis(30)
    b_chiz, b_v = _chizish(s, [(220, 166), (221, 196)], 48, 58, rang=ANOR, eni=5)
    dn = _doira_nuqtalar(238, 186, 9)
    b_doi, b_v2 = _chizish(s, dn + [dn[0]], 62, 76, rang=ANOR, eni=5)
    yol = {t: _kaft(p) for t, p in b_v + b_v2}
    yol.update({0: 'dam', 42: 'dam', 46: _kaft(b_v[0][1]), 60: _kaft(b_v2[0][1]), 78: _kaft(b_v2[-1][1]), 86: 'dam', 100: 'dam'})
    bola.qol('ch', _kaft(b_v2[-1][1]), yol, sahnada=True)
    b_mum = bola.kaftda('ch', _mum(ANOR))
    x, y, eni, boyi = TC_QOGOZ
    chizgilar = f'<g {_ochir(s, 92, 97)}>{o_chiz}{o_doi}{b_chiz}{b_doi}</g>'
    return s.svg(qogoz(x, y, eni, boyi) + chizgilar + soya(62, 52) + ona.chiz(qolsiz=('ong',)) + o_mum + ona.qol_svg('ong')
                 + soya(284, 29) + bola.chiz(qolsiz=('ch',)) + b_mum + bola.qol_svg('ch')
                 + chaqna(s, [(200, 150, 0.7), (250, 136, 0.6)], 78, 92))


def _uzun_belgi():
    """«Uzun chiziq»: pufak ichida uzun chiziq."""
    return f'<path d="M-1 -21 Q3 0 1 21" fill="none" stroke="{ANOR}" stroke-width="5.5" stroke-linecap="round"/>'


def _dumaloq_belgi():
    """«Dumaloq»: pufak ichida doira."""
    return f'<circle cx="0" cy="0" r="16" fill="none" stroke="{ANOR}" stroke-width="5.5"/>'


@sahna('t_chiz', 3)
def t_chiz_3():
    """Qogʻozda bolaning chizgani: uzun chiziq va doira. Ona birini koʻrsatib «uzun chiziq» deydi (pufakda chiziq),
    keyin ikkinchisini koʻrsatib «dumaloq» deydi (pufakda doira). Bola quvonadi."""
    s = Sahna(9)
    ona = Ona(s, 62, k=1.0).qara(4, 1).gapir(14, 40, qadam=9, kalit=False).gapir(54, 80, qadam=9, kalit=False).kul(0, 99)
    EG = 10
    ona.egil(EG, {0: 0, 8: EG, 88: EG, 96: 0, 100: 0})
    CHIZIQ = ((150, 128), (152, 206))
    DOIRA = (214, 166, 26)
    ona._egil = EG
    yelka = ona.sahnaga(*ona.yelka('ong'))
    def tomon(p, uz=66):
        dx, dy = p[0] - yelka[0], p[1] - yelka[1]
        d = math.hypot(dx, dy)
        q = min(uz, d - 6) / d
        return _egik(ona, yelka[0] + dx * q, yelka[1] + dy * q, EG)
    k1 = tomon((CHIZIQ[0][0] - 2, 168))
    k2 = tomon((DOIRA[0] - DOIRA[2], DOIRA[1]))
    ona.qol('ong', k1, {0: 'dam', 10: 'dam', 16: k1, 42: k1, 50: k2, 82: k2, 92: 'dam', 100: 'dam'})
    bola = Kichkintoy(s, 288, k=1.12).qara(-4, 0).kul(0, 99).qis(48)
    bola.qol('ch', (-24, -40))
    b_mum = bola.kaftda('ch', _mum(ANOR))
    x, y, eni, boyi = TC_QOGOZ
    (x1, y1), (x2, y2) = CHIZIQ
    yorit1 = f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{QUYOSH_OCH}" stroke-width="16" stroke-linecap="round" {s.mayin((16, 44))}/>'
    yorit2 = f'<circle cx="{DOIRA[0]}" cy="{DOIRA[1]}" r="{DOIRA[2]}" fill="none" stroke="{QUYOSH_OCH}" stroke-width="16" {s.mayin((52, 84), kalit=False)}/>'
    rasm = (f'<path d="M{x1} {y1} Q{x1 + 6} {(y1 + y2) / 2} {x2} {y2}" fill="none" stroke="{ANOR}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="{_egri(_doira_nuqtalar(*DOIRA, n=9, ry=DOIRA[2] * 0.94) + [_doira_nuqtalar(*DOIRA, n=9)[0]])[0]}" fill="none" stroke="{ANOR}" stroke-width="5" stroke-linecap="round"/>')
    p1 = pufak(116, 48, 60, 62, dum=(-30, 56), ich=_uzun_belgi(), style=s.mayin((14, 46)))
    p2 = pufak(116, 48, 60, 62, dum=(-30, 56), ich=_dumaloq_belgi(), style=s.mayin((52, 86), kalit=False))
    return s.svg(qogoz(x, y, eni, boyi) + yorit1 + yorit2 + rasm + soya(62, 52) + ona.chiz() + soya(288, 27)
                 + f'<g {s.sakra(88, dy=-6)}>{bola.chiz(qolsiz=("ch",))}{b_mum}{bola.qol_svg("ch")}</g>' + p1 + p2)
