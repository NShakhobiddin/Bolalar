"""0–2 oylikdan boshlanadigan oʻyinlar: q_teri, t_qorin0, a_yuz, a_kontrast, a_alla, j_parvarish, a_3t."""
from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *


# ---------------- q_teri: Teri-teriga ----------------

def _kokrakda(s):
    """Ona koʻkragida tagliqdagi chaqaloq (orqadan koʻrinadi)."""
    ona = Ona(s, 165, k=1.3, ochiq_yoqa=True).qara(0, 3)
    bola = Chaqaloq(s, 0, -7, k=0.76, holat='tik', orqadan=True, kiyim='tagliq', tashqi_k=1.3).bosh(10)
    bola.qol('ch', (-21, -74), tomon='tashqi').qol('ong', (21, -74), tomon='tashqi')
    bola.oyoq('ch', (-21, -17), tomon='tashqi').oyoq('ong', (21, -17), tomon='tashqi')
    ona.qol('ch', (4, -27))
    return ona, bola


@sahna('q_teri', 1)
def q_teri_1():
    s = Sahna(4.6)
    ona, bola = _kokrakda(s)
    ona.kul().qol('ong', (-6, -56), {0: (-6, -62), 50: (-6, -48), 100: (-6, -62)})
    yu = yurak(232, 96, 1.1, s.suz(8, 70, dx=8, dy=-22)) + yurak(250, 128, 0.8, s.suz(40, 98, dx=6, dy=-20, kalit=False))
    return s.svg(soya(165, 72) + ona.chiz(quchoq=bola.chiz(), orqa_qol=('ch',)) + yu)


@sahna('q_teri', 2)
def q_teri_2():
    s = Sahna(4.6)
    ona, bola = _kokrakda(s)
    f = {0: 0.3, 14: 0.3, 44: 1, 100: 1}
    adyol = (f'<g {s.harakat(T("scaleY(1)"), {p: T(f"scaleY({v})") for p, v in f.items()}, nuqta=(0, -12))}>'
             f'<path d="M-27 -66 Q0 -73 27 -66 Q33 -38 31 -12 Q0 -6 -31 -12 Q-33 -38 -27 -66 Z" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR / 1.3:.2f}" stroke-linejoin="round"/>'
             f'<path d="M-13 -62 V-16 M0 -64 V-14 M13 -62 V-16" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" opacity="0.8"/></g>')
    ona.kul(50, 100).qol('ong', (-4, -58), {0: (-4, -24), 14: (-4, -24), 44: (-4, -62), 60: (-4, -58), 100: (-4, -58)})
    yu = yurak(236, 100, 1.1, s.suz(52, 98, dx=8, dy=-22))
    return s.svg(soya(165, 72) + ona.chiz(quchoq=bola.chiz() + adyol, orqa_qol=('ch',)) + yu)


@sahna('q_teri', 3)
def q_teri_3():
    s = Sahna(5.4)
    ona, bola = polda(s)
    # ona ham charchagan: bir esnaydi
    ona.qara(3.5, 3.5).qatlam('ogiz_o', (56, 70), kalit=False).qatlam('koz_yumuq', (56, 70), kalit=False).qis(24, 86)
    ona.bosh(0, {0: 0, 54: 0, 60: -5, 68: -5, 74: 0, 100: 0})
    bola.uxla()
    bx, by = bola.yuz_sahnada('koz')
    uy = ''.join(uyqu(bx + 14 + i * 15, by - 34 - i * 19, 0.8 + i * 0.22, s.suz(4 + i * 24, 56 + i * 20, dx=6, dy=-12, kalit=i < 2)) for i in range(3))
    return s.svg(polda_chiz(ona, bola, rang=OQ) + uy)


# ---------------- t_qorin0: Qorin bilan yotish (ilk mashq) ----------------

def _qorin0(s, soat_bor=False):
    ona = Ona(s, 80, k=1.0).qara(3.5, 2.5).qis(46)
    bola = Chaqaloq(s, 224, YER - 9, k=1.3, holat='qorinda').qis(22, 78)
    bola.bosh(-2, {0: 4, 28: -4, 50: -4, 78: 4, 100: 4})
    qoshimcha = narsa('soat', 268, 62, 62, s.harakat(T('none'), {0: T('none'), 50: T('rotate(8deg)'), 100: T('none')})) if soat_bor else ''
    return s.svg(soya(80, 56) + toshak(224, 170) + ona.chiz() + bola.chiz() + qoshimcha)


@sahna('t_qorin0', 1)
def t_qorin0_1():
    return _qorin0(Sahna(4.4))


@sahna('t_qorin0', 2)
def t_qorin0_2():
    s = Sahna(4.4)
    ona = Ona(s, 98, YER - 9, k=1.05, holat='qorinda').qara(4, 1).gapir(8, 62).kul(66, 96, kalit=False)
    bola = Chaqaloq(s, 240, YER - 9, k=1.25, holat='qorinda').qara(-4, 0).kul(52, 96).qis(24)
    bola.bosh(0, {0: 3, 40: -3, 70: -3, 100: 3})
    ov = ovoz(158, 232, 1, s.mayin((8, 64)), k=0.9)
    return s.svg(toshak(165, 310) + ona.chiz() + bola.chiz() + ov)


@sahna('t_qorin0', 3)
def t_qorin0_3():
    return _qorin0(Sahna(4.4), soat_bor=True)


# ---------------- a_yuz: Yuzma-yuz ----------------

@sahna('a_yuz', 1)
def a_yuz_1():
    s = Sahna(4.6)
    ona, bola = quchoq(s)
    f = lambda a, b: {0: a, 14: a, 40: b, 86: b, 100: a}
    ona.bosh(-14, f(0, -14)).qara(-2.5, 3, f((0, 1), (-2.5, 3))).qis(64)
    bola.qara(1.5, -1.5).qis(50).kul(70, 96, kalit=False)
    return s.svg(quchoq_chiz(ona, bola) + chaqna(s, [(96, 112, 0.9), (232, 150, 0.8)], 42, 84, kalit=True))


@sahna('a_yuz', 2)
def a_yuz_2():
    s = Sahna(4.6)
    ona, bola = quchoq(s)
    ona.bosh(-14).qara(-2.5, 3).gapir(6, 60, qadam=9).kul(64, 98)
    bola.qara(1.5, -1.5).kul(58, 98).ogiz(64, 94)
    ov = gap(ona, -1, style=s.mayin((6, 62)))
    return s.svg(quchoq_chiz(ona, bola) + ov)


@sahna('a_yuz', 3)
def a_yuz_3():
    s = Sahna(5)
    ona, bola = quchoq(s)
    ona.bosh(-3, {0: -14, 34: -14, 54: -3, 92: -3, 100: -14}).qara(-2, 3).gapir(0, 22, qadam=9, kalit=False).qis(74)
    bola.qara(-4.5, 1.5, {0: (1.5, -1.5), 22: (1.5, -1.5), 34: (-4.5, 1.5), 92: (-4.5, 1.5), 100: (1.5, -1.5)})
    ov = gap(ona, -1, style=s.mayin((0, 24), kalit=False))
    return s.svg(quchoq_chiz(ona, bola) + ov + kutish(s, 222, 74, 56, 94, kalit=True))


# ---------------- a_kontrast: Kontrast kartalar ----------------

KARTA_JOY = (50, -62)   # ona kafti (karta shu nuqta ustida)


def _karta_sahna(s):
    ona, bola = quchoq(s, x=132, bir_qol=True)
    ona.bosh(-8).qara(-2.5, 3)
    bola.qara(2.6, 1.6)
    return ona, bola


@sahna('a_kontrast', 1)
def a_kontrast_1():
    s = Sahna(4.8)
    ona, bola = _karta_sahna(s)
    ona.qol('ong', KARTA_JOY, {0: 'dam', 8: 'dam', 32: KARTA_JOY, 90: KARTA_JOY, 100: 'dam'}, tomon='past')
    bola.qis(60)
    k = ona.kaftda('ong', karta(0, -27, 'doira', 46))
    bx, by = ichki(ona, bola)
    kx, ky = ona.sahnaga(KARTA_JOY[0], KARTA_JOY[1])
    chiziq = nuqtali(bx + 30, by - 7, kx - 30, ky - 30, style=s.mayin((34, 90)))
    return s.svg(quchoq_chiz(ona, bola, qolsiz=('ong',)) + chiziq + k + ona.qol_svg('ong'))


@sahna('a_kontrast', 2)
def a_kontrast_2():
    s = Sahna(5.6)
    ona, bola = _karta_sahna(s)
    past = (KARTA_JOY[0] + 4, KARTA_JOY[1] + 14)
    ona.qol('ong', KARTA_JOY, {0: KARTA_JOY, 38: KARTA_JOY, 46: past, 54: KARTA_JOY, 88: KARTA_JOY, 95: past, 100: KARTA_JOY}, tomon='past')
    bola.qis(24, 72)
    burama = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), 40: T('scaleX(1)'), 46: T('scaleX(0)'), 52: T('scaleX(1)'),
                                        90: T('scaleX(1)'), 95: T('scaleX(0)'), 100: T('scaleX(1)')})
    kartalar = (f'<g {burama}><g {s.yashirin((46, 95), kalit=False)}>{karta(0, -27, "doira", 46)}</g>'
                f'<g {s.korin((46, 95), kalit=False)}>{karta(0, -27, "yol", 46)}</g></g>')
    return s.svg(quchoq_chiz(ona, bola, qolsiz=('ong',)) + ona.kaftda('ong', kartalar) + ona.qol_svg('ong'))


@sahna('a_kontrast', 3)
def a_kontrast_3():
    s = Sahna(5.2)
    ona, bola = _karta_sahna(s)
    ona.qol('ong', 'dam', {0: KARTA_JOY, 46: KARTA_JOY, 66: 'dam', 100: 'dam'}, tomon='past')
    bola.qara(-3.5, 1.5, {0: (2.6, 1.6), 20: (2.6, 1.6), 32: (-3.5, 1.5), 100: (-3.5, 1.5)})
    bola.qatlam('ogiz_o', (24, 46), kalit=False).qatlam('koz_yumuq', (52, 100))
    k = ona.kaftda('ong', karta(0, -27, 'yol', 46))
    return s.svg(quchoq_chiz(ona, bola, qolsiz=('ong',)) + k + ona.qol_svg('ong') + kutish(s, 196, 74, 68, 98, kalit=True))


# ---------------- a_alla: Ovoz va alla ----------------

@sahna('a_alla', 1)
def a_alla_1():
    s = Sahna(4.8)
    ona, bola = polda(s)
    ona.qara(3.5, 3).gapir(4, 88, qadam=12).qis(92)
    tepa, past = -80, -58
    ona.qol('ch', (-13, tepa), {0: (-13, tepa), 40: (-13, tepa), 64: (-13, past), 84: (-13, past), 100: (-13, tepa)}, tomon='past')
    ona.qol('ong', (13, tepa), {0: (13, tepa), 40: (13, tepa), 64: (13, past), 84: (13, past), 100: (13, tepa)}, tomon='past')
    yuqori, quyi = ona.sahnaga(0, tepa - 3), ona.sahnaga(0, past - 3)
    yol = s.yur(yuqori, {0: yuqori, 40: yuqori, 64: quyi, 84: quyi, 100: yuqori})
    taxla = s.harakat(T('scaleY(1)'), {0: T('scaleY(1)'), 46: T('scaleY(1)'), 62: T('scaleY(0.5)'), 86: T('scaleY(0.5)'), 96: T('scaleY(1)'), 100: T('scaleY(1)')}, origin='center top')
    kiyim = f'<g {yol}>{koylakcha(0, 0, 1.0, style=taxla)}</g>'
    bola.qara(-3, 0).qis(30)
    tepish(bola, sekin=True)
    ov = gap(ona, 1, style=s.mayin((4, 90)))
    return s.svg(polda_chiz(ona, bola, qolsiz=('ch', 'ong'), ustida=kiyim + ona.qol_svg('ch') + ona.qol_svg('ong')) + taxlam(26) + ov)


@sahna('a_alla', 2)
def a_alla_2():
    s = Sahna(4.8)
    ona, bola = quchoq(s)
    ona.bosh(-9).qara(-2.5, 3).kul().gapir(0, 100, qadam=12.5).egil(0, {0: -3.5, 50: 3.5, 100: -3.5})
    bola.qara(1.5, -1.5).qis(40, 86)
    notalar = (nota(238, 92, 1.3, s.suz(0, 55, dx=10, dy=-30)) + nota(262, 132, 1.1, s.suz(30, 85, dx=8, dy=-28, kalit=False), rang=QUYOSH, juft=True)
               + nota(70, 82, 1.1, s.suz(55, 100, dx=-8, dy=-26, kalit=False), rang=YURAKCHA))
    return s.svg(quchoq_chiz(ona, bola) + notalar)


@sahna('a_alla', 3)
def a_alla_3():
    s = Sahna(5.4)
    ona, bola = quchoq(s)
    ona.bosh(-12).qara(-2.5, 3).qis(30, 80)
    bola.qara(1.5, -1.5).qatlam('qosh_baland', (4, 46), kalit=False).qatlam('ogiz_o', (4, 46), kalit=False).kul(54, 98).ogiz(54, 98)
    qimir = {0: 0, 50: 0, 58: -7, 66: 6, 74: -7, 82: 6, 90: 0, 100: 0}
    bola.qism('butun', s.bur(-5, qimir, nuqta=(0, -30)))
    notalar = nota(240, 96, 1.2, s.suz(0, 46, dx=10, dy=-28, kalit=False)) + nota(262, 134, 1.0, s.suz(48, 96, dx=8, dy=-26), rang=QUYOSH, juft=True)
    return s.svg(quchoq_chiz(ona, bola) + notalar + chaqna(s, [(86, 124, 0.9), (112, 206, 0.75)], 56, 92, kalit=True))


# ---------------- j_parvarish: Gaplashib parvarish ----------------

@sahna('j_parvarish', 1)
def j_parvarish_1():
    s = Sahna(4.8)
    ona, bola = polda(s, kiyim='tagliq', bosh='ong', egil=22, bola_x=128)
    ona.qara(4, 3.5).gapir(6, 84, qadam=12).qis(90)
    son = bola.sahnaga(0, -28)
    tepa = (son[0] - 12, son[1] - 40)
    ona.qol('ong', son, {0: tepa, 16: tepa, 42: son, 70: son, 92: tepa, 100: tepa}, tomon='past', sahnada=True)
    toza = f'<g {s.korin((0, 42), kalit=False)}>{ona.kaftda("ong", tagliq(0, 12, 1.1))}</g>'
    bola.qara(0, 0).qis(60).kul(50, 96, kalit=False)
    bola.qol('ch', 'dam', {0: 'dam', 50: 'dam', 62: (-25, -80), 76: (-25, -80), 88: 'dam', 100: 'dam'})
    ov = gap(ona, 1, style=s.mayin((6, 86)))
    return s.svg(polda_chiz(ona, bola, rang=AQL_FON, qolsiz=('ong',), ustida=toza + ona.qol_svg('ong')) + ov)


@sahna('j_parvarish', 2)
def j_parvarish_2():
    s = Sahna(4.8)
    ona, bola = quchoq(s, oyna=True)
    ona.bosh(14).qara(2.5, 3).gapir(4, 58, qadam=9).kul(62, 98, kalit=False).qis(80)
    bola.qara(-1.5, -1.5).qis(34).kul(60, 98, kalit=False)
    ov = gap(ona, 1, style=s.mayin((4, 60)))
    yu = yurak(84, 110, 1.0, s.suz(58, 98, dx=-6, dy=-22))
    return s.svg(quchoq_chiz(ona, bola) + ov + yu)


@sahna('j_parvarish', 3)
def j_parvarish_3():
    s = Sahna(5.6)
    ona, bola = quchoq(s, oyna=True)
    ona.bosh(14).qara(2.5, 3).qatlam('qosh_baland', (6, 36), kalit=False).gapir(52, 80, qadam=9).kul(82, 98, kalit=False)
    bola.qara(-1.5, -1.5).ogiz(6, 30, kalit=False).kul(70, 98)
    bx, by = ichki(ona, bola, 'ogiz')
    bola_ovoz = gap(bola, 1, ona, k=0.7, style=s.mayin((6, 32), kalit=False))
    ona_ovoz = gap(ona, 1, style=s.mayin((52, 82)))
    return s.svg(quchoq_chiz(ona, bola) + bola_ovoz + kutish(s, 78, 74, 30, 52) + ona_ovoz)


# ---------------- a_3t: 3T suhbati ----------------

@sahna('a_3t', 1)
def a_3t_1():
    s = Sahna(5)
    ona = Ona(s, 74, k=1.0)
    bola = Chaqaloq(s, 184, k=1.12).qara(4.5, 1).qis(16).kul(64, 96, kalit=False)
    ona.qara(4, 2.5, {0: (3, 2.5), 14: (3, 2.5), 26: (5, 0.5), 100: (5, 0.5)}).gapir(46, 84, qadam=9.5)
    nishon = (60, -84)
    ona.qol('ong', nishon, {0: 'dam', 28: 'dam', 44: nishon, 88: nishon, 100: 'dam'}, tomon='past')
    ayiq = narsa('ayiqcha', 284, YER - 30, 62, s.harakat(T('none'), {0: T('none'), 46: T('none'), 54: T('scale(1.12)'), 62: T('none'), 100: T('none')}, origin='center bottom'))
    bx, by = bola.yuz_sahnada('koz')
    nigoh = nuqtali(bx + 36, by + 4, 252, YER - 44, 'bir', s.mayin((2, 98)))
    ov = ovoz(118, 118, 1, s.mayin((46, 86)), k=0.8, burchak=-12)
    return s.svg(soya(74, 56) + soya(184, 42) + soya(284, 24, 6) + nigoh + ona.chiz() + bola.chiz() + ayiq + ov)


def _paypoqli(x, y, k, style):
    """Oyoqqa kiydirilgan paypoq (oyoq ustidan chiziladi)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><g {style}>'
            f'<path d="M-8 -12 H8 V2 Q8 10 0 10 Q-8 10 -8 2 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}" stroke-linejoin="round"/>'
            f'<rect x="-9.5" y="-15" width="19" height="6.5" rx="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}"/></g></g>')


@sahna('a_3t', 2)
def a_3t_2():
    s = Sahna(5.6)
    bola, fon = yaqin(s)
    bola.qara(0, 2).kul(34, 48, kalit=False).kul(78, 96)
    ch, ong = bola.sahnaga(*bola.tovon_dam('ch')), bola.sahnaga(*bola.tovon_dam('ong'))
    chet_ch, chet_ong = (ch[0] - 64, ch[1] + 130), (ong[0] + 64, ong[1] + 130)
    q_ch = bilak(0, 0, 26, 1.25, s.yur(chet_ch, {0: chet_ch, 8: chet_ch, 26: ch, 34: ch, 46: chet_ch, 100: chet_ch}))
    q_ong = bilak(0, 0, -26, 1.25, s.yur(ong, {0: chet_ong, 50: chet_ong, 68: ong, 76: ong, 90: chet_ong, 100: chet_ong}))
    # paypoq qoʻlda keladi, oyoqqa yetgach oyoqda qoladi
    qolda_ch = f'<g {s.yur(chet_ch, {0: chet_ch, 8: chet_ch, 26: ch, 100: ch})}><g {s.korin((0, 26), kalit=False)}>{paypoq(0, -2, 1.25)}</g></g>'
    qolda_ong = f'<g {s.yur(ong, {0: chet_ong, 50: chet_ong, 68: ong, 100: ong})}><g {s.korin((40, 68), kalit=False)}>{paypoq(0, -2, 1.25)}</g></g>'
    oyoqda = _paypoqli(ch[0], ch[1], 1.25, s.korin((26, 97))) + _paypoqli(ong[0], ong[1], 1.25, s.korin((68, 97)))
    sanoq = chaqna(s, [(ch[0] - 34, ch[1] - 30, 0.8)], 27, 46) + chaqna(s, [(ong[0] + 34, ong[1] - 30, 0.8)], 69, 92, kalit=True)
    return s.svg(fon + bola.chiz() + oyoqda + qolda_ch + qolda_ong + q_ch + q_ong + sanoq)


@sahna('a_3t', 3)
def a_3t_3():
    s = Sahna(5.8)
    ona = Ona(s, 92, k=1.08).qara(3.5, 2.5).gapir(34, 56, qadam=7.5, kalit=False).qis(76)
    bola = Chaqaloq(s, 232, k=1.18).qara(-4, -0.5).gapir(4, 26, qadam=7.5).kul(40, 60, kalit=False).qis(70)
    bola.qol('ch', 'dam', {0: 'dam', 4: 'dam', 12: (-30, -62), 22: (-30, -62), 30: 'dam', 100: 'dam'})
    bola_ovoz = ovoz(184, 172, -1, s.mayin((4, 28)), k=0.8)
    ona_ovoz = ovoz(142, 132, 1, s.mayin((34, 58), kalit=False), k=0.85)
    return s.svg(soya(92, 60) + soya(232, 44) + ona.chiz() + bola.chiz() + bola_ovoz + ona_ovoz + kutish(s, 148, 96, 62, 98, kalit=True))
