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
