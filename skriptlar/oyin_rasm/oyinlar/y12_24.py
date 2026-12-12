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
