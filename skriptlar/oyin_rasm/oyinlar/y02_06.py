"""2–6 oylikdan boshlanadigan oʻyinlar: t_qorin2, a_kitob2, t_ushla, a_navbat, a_kozgu, q_jilmay,
t_gimnastika, a_ogiz, j_kuku. 2–4 oylik chaqaloq mustaqil oʻtirmaydi: u qoʻlda, tizzada (suyab)
yoki yotgan holda chiziladi."""
from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna


# ---------------- t_qorin2: Qorin bilan yotish va oʻyinchoq ----------------

@sahna('t_qorin2', 1)
def t_qorin2_1():
    s = Sahna(5)
    ona, bola = qorinda(s, ona_x=62, bola_x=246)
    ona.egil(14)
    joy = (146, YER - 9)       # oʻyinchoq turadigan joy (sahnada)
    tutish = ona.mahalliy(joy[0], joy[1] - 14.5)
    ona.qol('ong', 'dam', {0: 'dam', 6: 'dam', 24: tutish, 38: tutish, 52: 'dam', 100: 'dam'}, tomon='past')
    oy = narsa('shiqildoq', 0, 0, 50, burchak=-32)
    qolda = f'<g {s.korin((0, 38), kalit=False)}>{ona.kaftda("ong", oy, siljish=(0, -6.5))}</g>'
    yerda = f'<g {s.korin((38, 100))}><g transform="translate({joy[0]} {joy[1] - 21})"><g {s.harakat(T("none"), {0: T("none"), 40: T("none"), 46: T("rotate(-6deg)"), 52: T("rotate(5deg)"), 58: T("none"), 100: T("none")}, origin="center bottom")}>{oy}</g></g></g>'
    bola.qara(-4.5, -0.5, {0: (0, 2), 30: (0, 2), 42: (-4.5, -0.5), 100: (-4.5, -0.5)}).qis(70)
    bola.bosh(-4, {0: 6, 30: 6, 46: -4, 92: -4, 100: 6})
    return s.svg(qorinda_chiz(ona, bola, eni=240, toshak_x=206, qolsiz=('ong',), orada=yerda, ustida=qolda + ona.qol_svg('ong'))
                 + chaqna(s, [(150, 182, 0.8)], 48, 70, kalit=False))


@sahna('t_qorin2', 2)
def t_qorin2_2():
    s = Sahna(6)
    # xavfsizlik maydoni «Doim kuzatuv ostida»: ona yonida, bolaga qarab turadi
    ona = Ona(s, 66, k=1.0).qara(3.5, 2.5).qis(46).kul(8, 22, kalit=False).kul(40, 54, kalit=False).kul(72, 86, kalit=False)
    bola = Chaqaloq(s, 212, YER - 9, k=1.3, holat='qorinda').qis(30, 80)
    # boshini koʻtarib-tushirib turadi: boʻlib-boʻlib mashq
    bola.bosh(-3, {0: 6, 8: -3, 20: -3, 26: 6, 32: 6, 40: -3, 52: -3, 58: 6, 64: 6, 72: -3, 84: -3, 90: 6, 100: 6})
    # soat yuzi: yarim doira = yarim soat; boʻlaklar har xil (har safar qancha boʻlishi muhim emas)
    soat_ = soat_bolak(s, 270, 72, 40, (8, 6, 9, 7), (8, 40, 72, 84))
    return s.svg(soya(66, 56) + toshak(212, 176) + ona.chiz() + bola.chiz() + soat_)


@sahna('t_qorin2', 3)
def t_qorin2_3():
    s = Sahna(5)
    ona = Ona(s, 96, YER - 9, k=1.05, holat='qorinda').qara(4, 1).gapir(48, 86, qadam=9).kul(48, 96)
    bola = Chaqaloq(s, 238, YER - 9, k=1.25, holat='qorinda').qara(-4, -1).qis(20)
    # tirsagiga tiraladi: koʻkrak va bosh koʻtariladi, bilaklar yerda qoladi
    kot = {0: (0, 0), 14: (0, 0), 30: (0, -9), 80: (0, -9), 94: (0, 0), 100: (0, 0)}
    bola.qism('tana', s.sur((0, -9), kot))
    dam = (12, -5.5)
    for yon, z in (('ch', -1), ('ong', 1)):
        bola.qol(yon, (z * dam[0], dam[1] + 9), {p: (z * dam[0], dam[1] - v[1]) for p, v in kot.items()})
    bola.kul(40, 90)
    return s.svg(toshak(165, 310) + ona.chiz() + bola.chiz() + ovoz(160, 218, 1, s.mayin((48, 88)), k=0.85)
                 + chaqna(s, [(206, 150, 0.9), (276, 166, 0.8)], 36, 84, kalit=True))


# ---------------- a_kitob2: Kitob va qoʻshiq ----------------

def kitob_ochiq(x, y, eni=64, style='', varaq=''):
    """Ochiq kitob (oldidan). (x, y) — pastki oʻrta nuqta (umurtqa ostida). varaq: aylanuvchi varaq uslubi."""
    h = eni / 2
    b = eni * 0.62
    sw = KONTUR
    muqova = f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    chap = f'<path d="M0 {-b + 6} Q{-h * 0.5} {-b} {-h} {-b + 2} V-3 Q{-h * 0.5} -6 0 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    ong = f'<path d="M0 {-b + 6} Q{h * 0.5} {-b} {h} {-b + 2} V-3 Q{h * 0.5} -6 0 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    rasm_ch = f'<circle cx="{-h * 0.5:.1f}" cy="{-b * 0.52:.1f}" r="{eni * 0.11:.1f}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8"/>'
    rasm_ong = (f'<path d="M{h * 0.22:.1f} {-b * 0.32:.1f} L{h * 0.5:.1f} {-b * 0.78:.1f} L{h * 0.78:.1f} {-b * 0.32:.1f} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>')
    aylanuvchi = ''
    if varaq:
        aylanuvchi = (f'<g {varaq}><path d="M0 {-b + 6} Q{h * 0.5} {-b} {h} {-b + 2} V-3 Q{h * 0.5} -6 0 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
                      f'<circle cx="{h * 0.5:.1f}" cy="{-b * 0.52:.1f}" r="{eni * 0.1:.1f}" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.8"/></g>')
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>{muqova}{chap}{ong}{rasm_ch}{rasm_ong}{aylanuvchi}'
            f'<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{sw}"/></g></g>')


@sahna('a_kitob2', 1)
def a_kitob2_1():
    s = Sahna(5.4)
    ona, bola = tizzada(s)
    joy = (50, -70)
    ona.qara(3, 2.5).gapir(0, 100, qadam=10).qol('ong', joy, tomon='past')
    bola.qara(3.5, 0).qis(36)
    varaq = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), 40: T('scaleX(1)'), 52: T('scaleX(-1)'), 100: T('scaleX(-1)')}, nuqta=(0, 0))
    kitob = ona.kaftda('ong', kitob_ochiq(0, 0, 66, varaq=varaq), siljish=(0, 9))
    notalar = nota(250, 92, 1.2, s.suz(6, 56, dx=10, dy=-26)) + nota(272, 128, 1.0, s.suz(50, 100, dx=8, dy=-24, kalit=False), rang=QUYOSH, juft=True)
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + ona.qol_svg('ong')) + notalar)


def _kitob_yerda(s):
    ona, bola = tizzada(s)
    bola.qara(2, 3.5)
    kitob = kitob_ochiq(*ona.sahnaga(10, 4), 84)
    return ona, bola, kitob


@sahna('a_kitob2', 2)
def a_kitob2_2():
    s = Sahna(5.4)
    ona, bola, kitob = _kitob_yerda(s)
    rasm = ona.mahalliy(*siljit(ona.sahnaga(10, 4), 21, -27))
    tepa = (rasm[0] + 6, rasm[1] - 22)
    ona.qara(1.5, 4).gapir(10, 90, qadam=20)
    ona.qol('ong', rasm, {0: tepa, 10: tepa, 26: rasm, 80: rasm, 94: tepa, 100: tepa}, tomon='past')
    x, y = siljit(ona.sahnaga(10, 4), 21, -27)
    belgi = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="none" stroke="{QUYOSH}" stroke-width="4" {s.mayin((28, 80))}/>'
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + belgi + ona.qol_svg('ong'))
                 + gap(ona, 1, style=s.mayin((10, 92))))


@sahna('a_kitob2', 3)
def a_kitob2_3():
    s = Sahna(5.6)
    ona, bola, kitob = _kitob_yerda(s)
    ona.qara(-1, 4, {0: (1.5, 4), 26: (1.5, 4), 34: (-1.5, 3), 100: (-1.5, 3)}).gapir(0, 22, qadam=7.5, kalit=False).gapir(56, 84, qadam=7.5)
    ona.qatlam('qosh_baland', (30, 54), kalit=False)
    ona.bosh(-6, {0: 0, 26: 0, 36: -6, 100: -6})
    ona.qol('ong', (18, -30), tomon='past')
    bola.qara(0, -1, {0: (2, 3.5), 24: (2, 3.5), 30: (0, -1), 100: (0, -1)}).gapir(26, 50, qadam=8).kul(84, 98, kalit=False)
    bola_ov = gap(bola, 1, ona, k=0.65, style=s.mayin((26, 52)))
    ona_ov = gap(ona, 1, style=s.mayin((56, 86), kalit=False))
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + ona.qol_svg('ong')) + bola_ov + ona_ov
                 + kutish(s, 222, 98, 52, 60, kalit=False))


# ---------------- t_ushla: Ushla va tep ----------------

@sahna('t_ushla', 1)
def t_ushla_1():
    s = Sahna(4.4)
    ona, bola = polda(s)
    ona.qara(4, 3.5).kul(30, 70).qis(86)
    bola.qara(-3, 0).kul(20, 80)
    tepish(bola)
    for yon, z in (('ch', -1), ('ong', 1)):
        d = bola.kaft_dam(yon)
        bola.qol(yon, 'dam', {0: d, 20: (z * 34, -80), 35: d, 55: (z * 34, -80), 70: d, 100: d})
    return s.svg(polda_chiz(ona, bola) + chaqna(s, [(300, 200, 0.85), (196, 196, 0.7)], 24, 72, kalit=True))


@sahna('t_ushla', 2)
def t_ushla_2():
    s = Sahna(5)
    bola, fon = yaqin(s)
    oy_x, oy_y = 226, 122          # shiqildoq markazi
    k = 0.6
    oy = narsa('shiqildoq', oy_x, oy_y, 100 * k, burchak=180, style=s.harakat(T('none'), {0: T('none'), 8: T('rotate(-7deg)'), 16: T('rotate(6deg)'), 24: T('none'), 100: T('none')}))
    # qoʻl bandida: halqa uchi (belgi ichida 32° buralgan)
    import math
    a = math.radians(180 + 32)
    dasta = (oy_x + 34 * k * -math.sin(a), oy_y + 34 * k * math.cos(a))
    shar = (oy_x - 20 * k * -math.sin(a) + 2, oy_y - 20 * k * math.cos(a) + 2)
    qol_ona = bilak(*dasta, burchak=-140, k=1.3)
    ushla = bola.mahalliy(*shar)
    bola.qol('ong', ushla, {0: 'dam', 26: 'dam', 46: ushla, 82: ushla, 94: 'dam', 100: 'dam'}, tomon='past')
    bola.qol('ch', 'dam', {0: 'dam', 30: 'dam', 46: (-34, -74), 62: 'dam', 100: 'dam'})
    bola.qara(3, -2).kul(48, 84)
    tepish(bola, sekin=True)
    return s.svg(fon + bola.chiz(qolsiz=('ong',)) + oy + bola.qol_svg('ong') + qol_ona + chaqna(s, [(256, 96, 0.8), (200, 92, 0.7)], 46, 76))


@sahna('t_ushla', 3)
def t_ushla_3():
    s = Sahna(5)
    bola, fon = yaqin(s)
    joy = (165, 248)
    chet = (300, 312)
    yost = f'<g {s.yur(joy, {0: chet, 6: chet, 22: joy, 100: joy})}>' + yostiqcha(0, 0, 64, 30, JAMIYAT, s.harakat(T('none'), {0: T('none'), 44: T('none'), 50: T('translateY(4px) rotate(3deg)'), 58: T('none'), 70: T('none'), 76: T('translateY(4px) rotate(-3deg)'), 84: T('none'), 100: T('none')})) + '</g>'
    qol_ona = bilak(0, 0, -50, 1.3, s.yur((joy[0] + 34, joy[1] + 4), {0: (chet[0] + 34, chet[1] + 4), 6: (chet[0] + 34, chet[1] + 4), 22: (joy[0] + 34, joy[1] + 4), 34: (chet[0] + 60, chet[1] + 20), 100: (chet[0] + 60, chet[1] + 20)}))
    # tepish: tizza bukiladi, keyin oyoq yostiqqa tegadi
    for yon, z, kech in (('ch', -1, 0), ('ong', 1, 26)):
        d = bola.tovon_dam(yon)
        buk = (z * 15, -15)
        teg = (z * 8, d[1] + 1)
        bola.oyoq(yon, teg, {0: d, 30 + kech: d, 40 + kech: buk, 48 + kech: teg, 56 + kech: d, 100: d}, tomon='tashqi')
    bola.qara(0, 3).kul(48, 90)
    return s.svg(fon + yost + bola.chiz() + qol_ona + chaqna(s, [(118, 236, 0.8), (214, 236, 0.8)], 48, 86))


# ---------------- a_navbat: Navbatma-navbat gaplashuv ----------------

def _navbat(s):
    ona, bola = quchoq(s, yorgak=False)
    ona.bosh(-12)
    return ona, bola


@sahna('a_navbat', 1)
def a_navbat_1():
    s = Sahna(5)
    ona, bola = _navbat(s)
    bola.qatlam('ogiz_o', (8, 34)).qis(60)
    ona.qatlam('ogiz_o', (44, 70)).qatlam('qosh_baland', (44, 70)).qis(20)
    bola_ov = gap(bola, -1, ona, k=0.7, style=s.mayin((8, 36), kalit=False))
    ona_ov = gap(ona, -1, style=s.mayin((44, 72)))
    return s.svg(quchoq_chiz(ona, bola) + bola_ov + ona_ov)


@sahna('a_navbat', 2)
def a_navbat_2():
    s = Sahna(5.6)
    ona, bola = _navbat(s)
    ona.qatlam('ogiz_o', (4, 26), kalit=False).qis(70)
    bola.qatlam('ogiz_o', (64, 90)).kul(92, 99, kalit=False)
    ona_ov = gap(ona, -1, style=s.mayin((4, 28), kalit=False))
    bola_ov = gap(bola, -1, ona, k=0.7, style=s.mayin((64, 92)))
    return s.svg(quchoq_chiz(ona, bola) + ona_ov + kutish(s, 214, 86, 30, 62, kalit=False) + bola_ov)


@sahna('a_navbat', 3)
def a_navbat_3():
    s = Sahna(6)
    ona, bola = _navbat(s)
    ona.kul(0, 20).qatlam('qosh_baland', (26, 48), (54, 76)).qatlam('ogiz_o', (26, 48), kalit=False).qatlam('ogiz_til', (54, 76)).kul(82, 100, kalit=False)
    ona.bosh(-12, {0: -12, 26: -12, 34: -4, 46: -4, 54: -16, 76: -16, 84: -12, 100: -12})
    bola.kul(34, 96).ogiz(56, 80)
    return s.svg(quchoq_chiz(ona, bola) + chaqna(s, [(70, 140, 0.8), (110, 108, 0.7)], 56, 84))


# ---------------- a_kozgu: Koʻzgu va yuzlar ----------------

def _aks(s, cx, y, bola):
    """Koʻzgudagi aks: chaqaloq boshi (kichik), haqiqiy bolaga qarab turadi. y — koʻzgu pastki cheti."""
    a = Chaqaloq(s, cx + 3, y - 12, k=0.78, holat='qorinda').qara(4, 0)
    for nom, (oraliq, kalit) in bola._q.items():
        a._q[nom] = (oraliq, kalit)
    return a.chiz()


def _kozgu_sahna(s, kozgu_x=152):
    ona, bola = qorinda(s, ona_x=54, bola_x=252, k=0.95, bk=1.25)
    bola.qara(-5, -0.5).bosh(-5)
    return ona, bola


@sahna('a_kozgu', 1)
def a_kozgu_1():
    s = Sahna(5)
    ona, bola = _kozgu_sahna(s)
    joy, chet = (140, YER - 9), (100, YER - 9)
    tutq = lambda p: ona.mahalliy(p[0] - 34, p[1] - 40)
    ona.egil(10).qol('ong', tutq(joy), {0: tutq(chet), 8: tutq(chet), 34: tutq(joy), 44: tutq(joy), 60: 'dam', 100: 'dam'}, tomon='past')
    bola.qara(-5, -0.5, {0: (0, 2), 40: (0, 2), 50: (-5, -0.5), 100: (-5, -0.5)}).kul(56, 96)
    kz = f'<g {s.yur(joy, {0: chet, 8: chet, 34: joy, 100: joy})}>' + kozgu(0, 0, 70, 80, ich=_aks(s, 0, 0, bola)) + '</g>'
    return s.svg(qorinda_chiz(ona, bola, eni=250, toshak_x=200, qolsiz=('ong',), orada=kz, ustida=ona.qol_svg('ong')) + chaqna(s, [(140, 150, 0.8)], 56, 90))


@sahna('a_kozgu', 2)
def a_kozgu_2():
    s = Sahna(6)
    ona, bola = _kozgu_sahna(s)
    tut = ona.mahalliy(128, 230)
    ona.egil(10).qara(4, 2.5).gapir(14, 40, qadam=8).gapir(64, 90, qadam=8).qol('ong', tut, {0: 'dam', 8: tut, 100: tut}, tomon='past')
    bola.qara(-5, -1).kul(20, 44).qatlam('ogiz_o', (68, 92)).qatlam('qosh_baland', (68, 92))
    burama = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), 46: T('scaleX(1)'), 52: T('scaleX(0)'), 58: T('scaleX(1)'), 100: T('scaleX(1)')})
    rasm = (f'<g {burama}><g {s.yashirin((52, 100), kalit=False)}>{yuz_rasm(0, -26, 50, QUYOSH, "kulgi")}</g>'
            f'<g {s.korin((52, 100), kalit=False)}>{yuz_rasm(0, -26, 50, UYCHA, "hayron")}</g></g>')
    return s.svg(qorinda_chiz(ona, bola, eni=250, toshak_x=200, qolsiz=('ong',), ustida=ona.kaftda('ong', rasm) + ona.qol_svg('ong')))


@sahna('a_kozgu', 3)
def a_kozgu_3():
    s = Sahna(5.2)
    ona, bola = _kozgu_sahna(s)
    korsat = ona.mahalliy(104, 206)
    ona.egil(8).qara(4, 1).gapir(30, 74, qadam=9).kul(76, 98, kalit=False)
    ona.qol('ong', korsat, {0: 'dam', 20: 'dam', 34: korsat, 76: korsat, 90: 'dam', 100: 'dam'}, tomon='past')
    bola.kul(10, 96).ogiz(40, 76)
    kz = f'<g transform="translate(140 {YER - 9})">' + kozgu(0, 0, 70, 80, ich=_aks(s, 0, 0, bola)) + '</g>'
    return s.svg(qorinda_chiz(ona, bola, eni=250, toshak_x=200, qolsiz=('ong',), orada=kz, ustida=ona.qol_svg('ong'))
                 + gap(ona, 1, k=0.75, style=s.mayin((30, 76)))
                 + chaqna(s, [(196, 130, 0.9), (120, 140, 0.7)], 36, 80, kalit=True))


# ---------------- q_jilmay: Jilmayish oʻyini ----------------

def _jilmay(s):
    ona, bola = polda(s, egil=18, bola_x=262)
    ona.qara(4, 4).bosh(8)
    bola.qara(-2.5, 0)
    return ona, bola


@sahna('q_jilmay', 1)
def q_jilmay_1():
    s = Sahna(5)
    ona, bola = _jilmay(s)
    ona.kul(10, 96).qis(4)
    bola.qis(40, 80)
    return s.svg(polda_chiz(ona, bola) + kutish(s, 168, 112, 30, 96, kalit=True))


@sahna('q_jilmay', 2)
def q_jilmay_2():
    s = Sahna(5)
    ona, bola = _jilmay(s)
    bola.kul(10, 96)
    ona.kul(34, 98).gapir(40, 76, qadam=9)
    ov = gap(ona, 1, style=s.mayin((40, 78)))
    return s.svg(polda_chiz(ona, bola) + chaqna(s, [(bola.yuz_sahnada()[0] + 30, 206, 0.8)], 10, 34, kalit=False) + ov
                 + yurak(196, 128, 1.1, s.suz(50, 98, dx=6, dy=-24)))


@sahna('q_jilmay', 3)
def q_jilmay_3():
    s = Sahna(6)
    ona, bola = _jilmay(s)
    ona.qatlam('qosh_baland', (6, 30), (68, 92)).qatlam('ogiz_o', (6, 30)).qatlam('ogiz_til', (38, 60)).kul(38, 60).kul(68, 92)
    ona.bosh(8, {0: 8, 6: 2, 30: 2, 38: 14, 60: 14, 68: 8, 100: 8})
    bola.kul(14, 98).ogiz(40, 96)
    sakra = {0: T('none'), 40: T('none'), 46: T('translateX(-3px)'), 52: T('none'), 58: T('translateX(-3px)'), 64: T('none'), 100: T('none')}
    bola.qism('butun', s.harakat(T('none'), sakra))
    return s.svg(polda_chiz(ona, bola) + chaqna(s, [(200, 196, 0.9), (180, 280, 0.7)], 40, 92, kalit=True))


# ---------------- t_gimnastika: Muloyim gimnastika ----------------

@sahna('t_gimnastika', 1)
def t_gimnastika_1():
    s = Sahna(9)
    bola, fon = yaqin(s)
    yol_q, yol_o = {}, {}
    for yon, z in (('ch', -1), ('ong', 1)):
        d = bola.kaft_dam(yon)
        buk, yoz = (z * 10, -52), (z * 42, -60)
        yol_q[yon] = {0: d, 6: buk, 14: yoz, 22: buk, 30: yoz, 38: buk, 44: d, 100: d}
        do = bola.tovon_dam(yon)
        bo = (z * 13, -16)
        yol_o[yon] = {0: do, 54: do, 62: bo, 70: do, 78: bo, 86: do, 100: do}
        bola.qol(yon, 'dam', yol_q[yon]).oyoq(yon, 'dam', yol_o[yon])
    bola.qara(0, 1).kul(10, 40).kul(58, 90)
    qollar = ''
    for yon, z in (('ch', -1), ('ong', 1)):
        yol = {p: bola.sahnaga(*v) for p, v in yol_q[yon].items() if p <= 44}
        yol.update({p: siljit(bola.sahnaga(*v), 0, 6) for p, v in yol_o[yon].items() if p >= 54})
        yol[100] = yol[0]
        qollar += bilak(0, 0, -z * 37, 1.25, s.yur(yol[0], yol))
    notalar = nota(66, 70, 1.1, s.suz(4, 48, dx=-6, dy=-24, kalit=False), rang=EGIZAK) + nota(268, 64, 1.0, s.suz(50, 96, dx=6, dy=-24), rang=QUYOSH, juft=True)
    return s.svg(fon + bola.chiz() + qollar + notalar)


def _sakrat(s, toxta=None):
    """Qoʻltiqdan ushlab yengil sakratish. toxta: shu foizdan keyin sakrash toʻxtaydi."""
    ona, bola = kotar(s)
    kotarish = [10, 26, 42, 58, 74] if toxta is None else [t for t in (10, 26) if t < toxta]
    k = {0: (0, 0), 100: (0, 0)}
    for t in kotarish:
        k[t], k[t + 7], k[t + 14] = (0, 0), (0, -9), (0, 0)
    bola.qism('butun', s.sur((0, 0), dict(sorted(k.items()))))
    for yon, z in (('ch', -1), ('ong', 1)):
        q = bola.sahnaga(z * 19, -56)
        ona.qol(yon, q, {p: (q[0] + v[0], q[1] + v[1]) for p, v in sorted(k.items())}, sahnada=True)
    return ona, bola


@sahna('t_gimnastika', 2)
def t_gimnastika_2():
    s = Sahna(5)
    ona, bola = _sakrat(s)
    ona.kul(10, 90).gapir(10, 80, qadam=16)
    bola.kul(16, 90).ogiz(30, 80)
    yer = ''.join(f'<path d="M{x} {YER + 4} h14" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" opacity="0.35"/>' for x in (126, 190))
    return s.svg(kotar_chiz(ona, bola) + yer + chaqna(s, [(96, 150, 0.8), (240, 144, 0.8)], 20, 80))


@sahna('t_gimnastika', 3)
def t_gimnastika_3():
    s = Sahna(6)
    ona, bola = _sakrat(s, toxta=36)
    bola.qatlam('qosh_xafa', (28, 62)).qatlam('ogiz_xafa', (28, 62)).qis(80)
    ona.qatlam('qosh_baland', (34, 66), kalit=False).gapir(46, 70, qadam=8, kalit=False).kul(76, 98, kalit=False)
    bx, by = bola.yuz_sahnada('tepa')
    bez = bezovta(bx + 22, by + 12, 1.1, s.korin((28, 62), kalit=False)) + bezovta(bx - 22, by + 12, 1.1, s.korin((28, 62), kalit=False), yon=-1)
    return s.svg(kotar_chiz(ona, bola) + bez + yurak(236, 120, 1.0, s.suz(70, 99, dx=6, dy=-20, kalit=False)))


# ---------------- a_ogiz: Ogʻiz bilan oʻrganish ----------------

def _ogiz_tizza(s):
    """«Ogʻiz» sahnalari: kattaroq, onaning chap qoʻli bolani belidan suyaydi."""
    ona, bola = tizzada(s, x=150, k=1.38, bk=0.7)
    ona.qol('ch', (-18, -22), tomon='past')
    return ona, bola


def _ogiz_bola(s, ushla=(0, -40)):
    ona, bola = _ogiz_tizza(s)
    bola.qara(0, 2)
    for yon, z in (('ch', -1), ('ong', 1)):
        bola.qol(yon, (ushla[0] + z * 9, ushla[1]), tomon='past')
    return ona, bola


@sahna('a_ogiz', 1)
def a_ogiz_1():
    s = Sahna(5.6)
    ona, bola = _ogiz_tizza(s)
    tut = (0, -42)         # bola koʻkragi oldida
    ogiz = (0, -60)        # ogʻiz oldida (halqa ogʻizdan katta)
    halqa_m = bola.sahnaga(tut[0], tut[1] + 1)      # halqa markazi (ona koordinatasida)
    berish = (halqa_m[0] + 12, halqa_m[1] + 2)
    tepa = (berish[0] + 34, berish[1] - 14)
    ona.qol('ong', 'dam', {0: tepa, 6: tepa, 24: berish, 30: berish, 42: 'dam', 100: 'dam'}, tomon='tabiiy')
    for yon, z in (('ch', -1), ('ong', 1)):
        d = bola.kaft_dam(yon)
        bola.qol(yon, (z * 9, ogiz[1]), {0: d, 20: d, 28: (z * 9, tut[1]), 40: (z * 9, tut[1]), 54: (z * 9, ogiz[1]), 76: (z * 9, ogiz[1]), 90: (z * 9, tut[1]), 100: d})
    bola.qara(0, 2, {0: (3, 0), 18: (3, 0), 30: (0, 2), 100: (0, 2)}).qatlam('ogiz_o', (52, 78)).qis(36)
    ona_qolida = f'<g {s.korin((0, 28), kalit=False)}>{ona.kaftda("ong", halqa(0, 0, 0.9 * bola.sk), siljish=(-12, -2))}</g>'
    bola_qolida = f'<g {s.korin((28, 92))}>{bola.kaftda("ong", halqa(0, 0, 0.9), ichki=True, siljish=(-9, 1))}</g>'
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ichida=bola_qolida, ustida=ona_qolida + ona.qol_svg('ong')))


def _toylar(s, navbat):
    """Uch xil oʻyinchoq: yumshoq (ayiqcha), qattiq (kubik), gʻadir-budur (toʻp).
    navbat: [(oʻyinchoq, boshi, oxiri)] — shu vaqtda bola qoʻlida, qolgan vaqt yerda."""
    joylar = {'ayiq': (232, YER - 22), 'kubik': (268, YER), 'top': (302, YER - 16)}
    chiz = {'ayiq': lambda x, y: narsa('ayiqcha', x, y, 46), 'kubik': lambda x, y: kubik(x, y, 28, AQL, 'uchburchak'),
            'top': lambda x, y: gadir_top(x, y, 13)}
    qoldagi = {'ayiq': (0, 0), 'kubik': (0, 14), 'top': (0, 0)}
    yerda, qolda = '', {}
    for nom, a, b in navbat:
        yerda += f'<g {s.yashirin((a, b), kalit=False)}>{chiz[nom](*joylar[nom])}</g>'
        qolda[nom] = (a, b, chiz[nom](*qoldagi[nom]))
    return yerda, qolda


@sahna('a_ogiz', 2)
def a_ogiz_2():
    s = Sahna(7.2)
    ona, bola = _ogiz_bola(s)
    yerda, qolda = _toylar(s, [('ayiq', 4, 34), ('kubik', 36, 66), ('top', 68, 98)])
    ichida = ''.join(f'<g {s.korin((a, b), kalit=nom == "ayiq")}>{bola.kaftda("ong", ich, ichki=True, siljish=(-9, -10))}</g>' for nom, (a, b, ich) in qolda.items())
    bola.kul(10, 26).qatlam('ogiz_o', (44, 60)).kul(76, 92)
    pop = ''.join(chaqna(s, [(250, 120, 0.7)], a, a + 12) for a in (4, 36, 68))
    return s.svg(tizzada_chiz(ona, bola, ichida=ichida) + yerda + pop)


@sahna('a_ogiz', 3)
def a_ogiz_3():
    s = Sahna(5.6)
    ona, bola = _ogiz_bola(s, ushla=(0, -48))
    korsat = ona.mahalliy(*ona.sahnaga(*bola.sahnaga(12, -44)))
    tepa = (korsat[0] + 22, korsat[1] - 6)
    ona.qara(-0.5, 4).gapir(20, 80, qadam=12).qol('ong', korsat, {0: tepa, 14: korsat, 84: korsat, 96: tepa, 100: tepa}, tomon='past')
    bola.qara(0, 3, {0: (0, 2), 40: (0, 2), 50: (-2, -2), 70: (-2, -2), 80: (0, 2), 100: (0, 2)}).kul(50, 72)
    ichida = bola.kaftda('ong', gadir_top(0, 0, 14), ichki=True, siljish=(-9, -4))
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ichida=ichida, ustida=ona.qol_svg('ong'))
                 + gap(ona, 1, style=s.mayin((20, 82))))


# ---------------- j_kuku: Ku-ku ----------------
# 4–9 oylik bola hali oʻzi oʻtirmasligi mumkin: u onaning tizzasida. 1–2-qadamda onaga qarab
# oʻtiradi (orqadan koʻrinadi): ona chap qoʻli bilan uni ushlab, oʻng qoʻlida roʻmolni oʻz yuziga
# tutadi. 3-qadamda bola oldinga qarab oʻtiradi, ona orqasidan kafti bilan uning koʻzini yopadi.

KU_X, KU_K, KU_BK = 165, 1.32, 0.74


def _kuku(s, orqadan=True):
    ona = Ona(s, KU_X, k=KU_K).qara(0, 3)
    bola = Chaqaloq(s, 0, -8, k=KU_BK, tashqi_k=KU_K, orqadan=orqadan)
    ona.qol('ch', (-6, -34))
    return ona, bola


def _kuku_romol(ona, style=''):
    """Ona oʻz yuziga tutgan roʻmol: kaftdan pastga osilib, yuzini yopadi."""
    return f'<g {style}>{ona.kaftda("ong", romol_parda(0, 0, 70, 62), siljish=(0, 2))}</g>'


KU_YUZ = (0, -153)          # roʻmolni ushlagan kaft: peshona oldida
KU_OCH = (54, -128)         # roʻmol yon tomonga olingan


@sahna('j_kuku', 1)
def j_kuku_1():
    s = Sahna(3.8)
    ona, bola = _kuku(s)
    ona.qol('ong', KU_YUZ, {0: 'dam', 10: 'dam', 30: KU_YUZ, 84: KU_YUZ, 96: 'dam', 100: 'dam'}, tomon='past')
    bola.bosh(-8, {0: 0, 34: -8, 80: -8, 100: 0})
    rom = _kuku_romol(ona, s.korin((0, 100)))
    return s.svg(soya(KU_X, 64) + ona.chiz(quchoq=bola.chiz(), qolsiz=('ong',)) + rom + ona.qol_svg('ong')
                 + kutish(s, 222, 100, 36, 80, kalit=True))


@sahna('j_kuku', 2)
def j_kuku_2():
    s = Sahna(3.2)
    ona, bola = _kuku(s)
    ona.qol('ong', KU_OCH, {0: KU_YUZ, 22: KU_YUZ, 32: KU_OCH, 72: KU_OCH, 84: KU_YUZ, 100: KU_YUZ}, tomon='past')
    ona.kul(30, 76).ogiz(30, 68)
    bola.qism('tana', s.harakat(T('translateY(-5px)'), {0: T('none'), 34: T('none'), 42: T('translateY(-6px)'), 50: T('none'),
                                                          58: T('translateY(-6px)'), 66: T('none'), 100: T('none')}))
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq = (z * 34, -68)
        bola.qol(yon, yuq, {0: 'dam', 34: 'dam', 42: yuq, 70: yuq, 80: 'dam', 100: 'dam'})
    rom = _kuku_romol(ona)
    ov = gap(ona, -1, style=s.mayin((30, 74)), k=0.9)
    return s.svg(soya(KU_X, 64) + ona.chiz(quchoq=bola.chiz(), qolsiz=('ong',)) + rom + ona.qol_svg('ong') + ov
                 + chaqna(s, [(96, 104), (250, 170, 0.9)], 34, 78, kalit=True))


@sahna('j_kuku', 3)
def j_kuku_3():
    s = Sahna(3.8)
    ona, bola = _kuku(s, orqadan=False)
    bola.qara(0, 1)
    yop = bola.sahnaga(*bola.yuz_nuqta('koz'))     # ona koordinatasida (bola uning ichida chiziladi)
    yop = (yop[0] + 2, yop[1] - 1)
    ona.qol('ong', yop, {0: 'dam', 10: 'dam', 26: yop, 46: yop, 56: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(0, 4).kul(56, 88).ogiz(54, 72, kalit=False)
    bola.kul(57, 88).ogiz(57, 88)
    bola.qism('tana', s.harakat(T('none'), {0: T('none'), 58: T('none'), 65: T('translateY(-6px)'), 72: T('none'), 79: T('translateY(-6px)'), 86: T('none'), 100: T('none')}))
    ov = gap(ona, 1, style=s.mayin((54, 74), kalit=False), k=0.9)
    return s.svg(soya(KU_X, 64) + ona.chiz(quchoq=bola.chiz(), qolsiz=('ong',)) + ona.qol_svg('ong') + ov
                 + chaqna(s, [(234, 170), (96, 150, 0.85)], 57, 90))
