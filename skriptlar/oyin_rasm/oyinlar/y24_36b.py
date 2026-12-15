"""15-guruh: tadqiqotdan qoʻshilgan 2–3 yoshli oʻyinlar: a_sevimli, t_lenta, t_savat, a_qayerda, j_tashiymiz, a_quti.
Bola: tik turganda `Kichkintoy`, polda oʻtirganda `Chaqaloq(soch='kalta')`."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y12_24 import _yurish, _kitob, _egik, _sorov_belgi
from .y24_36 import _gap, _yetkaz, _mushuk_belgi
from .y12_18b import _qolda
from .y48_60 import _yurish_bolak
from .y18_24b import _korin_sikl, _halqa


# ---------------- a_sevimli: Sevimli kitob — yana bir bor ----------------
# Kechqurun, uyqu oldidan: ona tizzada (chapda), bola yonida oʻtiribdi, oldilarida ochiq kitob
# (chapda toʻp, oʻngda mushuk). Burchakda oy. Har gal — oʻsha bitta kitob (koʻk muqova).

SV_ONA, SV_BOLA, SV_KITOB, SV_ENI = 96, 226, 152, 100
SV_MUQOVA = KUBIK
SV_OY = (300, 34)


def _yopiq_kitob(k=1.0, rang=SV_MUQOVA):
    """Yopiq kitob, muqovasi bizga qarab: (0, 0) — markaz. Muqovada toʻp rasmi (shu kitob ekani bilinsin)."""
    w, h = 26 * k, 34 * k
    return (f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{3 * k:.1f}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{-w / 2 + 5 * k:.1f} {-h / 2:.1f} V{h / 2:.1f}" stroke="{SIYOH}" stroke-width="{1.8 * k:.1f}" opacity="0.5"/>'
            + top(2.5 * k, 0, 6.5 * k))


def _yotgan_kitob(x, y, eni, rang):
    """Polda yotgan yopiq kitob (yondan): (x, y) — pastki oʻrtasi."""
    return (f'<rect x="{x - eni / 2:.1f}" y="{y - 9}" width="{eni}" height="9" rx="2.5" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M{x - eni / 2 + 5:.1f} {y - 4.5} H{x + eni / 2 - 3:.1f}" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round"/>')


def _tun_belgi(k=1.0):
    """«Bir kecha»: kichik oy va oʻsha kitob."""
    return (f'<g transform="scale({k})">{narsa("oy", -13, -12, 20)}<g transform="translate(6 4)">{_yopiq_kitob(0.62)}</g></g>')


def _sv(s, egil=None):
    ona = Ona(s, SV_ONA, k=1.0).qara(4, 4)
    bola = Chaqaloq(s, SV_BOLA, k=1.04, soch='kalta').qara(-5, 5)
    if egil:
        ona.egil(*egil)
    return ona, bola


def _sv_mushuk():
    return (SV_KITOB + SV_ENI * 0.25, YER - 30)


def _sv_top():
    return (SV_KITOB - SV_ENI * 0.25, YER - 2 - SV_ENI * 0.31)


def _sv_fon():
    return narsa('oy', *SV_OY, 40) + soya(SV_ONA, 52) + soya(SV_BOLA, 34)


@sahna('a_sevimli', 1)
def a_sevimli_1():
    """Bir hafta uchun bitta kitob: ona uchta kitobdan koʻk muqovalisini oladi, bolaga koʻrsatadi va ochib qoʻyadi.
    Keyin uch kecha ketma-ket — har gal oʻsha kitob (tepada oy va oʻsha kitob belgisi birma-bir chiqadi)."""
    s = Sahna(10)
    EG = -12
    ona, bola = _sv(s, (0, {0: 0, 4: EG, 14: EG, 22: 0, 100: 0}))
    stak = (40, YER)
    ol = _egik(ona, stak[0] + 2, YER - 22, EG)
    kor = (8, -68)
    qoy = _yetkaz(ona, 'ch', _egik(ona, SV_KITOB - 30, YER - 34, 0))
    ona.qol('ch', 'dam', {0: 'dam', 4: 'dam', 10: ol, 14: ol, 22: kor, 30: kor, 36: qoy, 40: qoy, 46: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(4, 4, {0: (-4, 5), 16: (-4, 5), 22: (4, 1), 32: (4, 1), 36: (4, 5), 100: (4, 5)})
    ona.kul(20, 34).gapir(48, 58, qadam=5).gapir(66, 76, qadam=5).gapir(84, 94, qadam=5)
    bola.qara(-5, 0, {0: (-5, 5), 18: (-5, 5), 22: (-5, -1), 32: (-5, -1), 36: (-5, 5), 100: (-5, 5)})
    bola.kul(22, 99, kalit=False).qis(12, 60)
    bola.bosh(0, {0: 0, 24: 0, 27: 6, 30: -2, 33: 4, 36: 0, 100: 0})
    qolda = _qolda(s, ona, 'ch', _yopiq_kitob(), ofset=(0, -12), ko=[(10, 38)], kalit=False)
    ustdagi = _yotgan_kitob(stak[0], YER - 18, 40, SV_MUQOVA)
    stak_svg = (_yotgan_kitob(stak[0], YER, 44, QALB) + _yotgan_kitob(stak[0] + 1, YER - 9, 42, MUHIT)
                + f'<g {s.korin((0, 10), (97, 100), kalit=True)}>{ustdagi}</g>')
    kitob = f'<g {s.korin((38, 97), kalit=True)}>{_kitob(s, SV_KITOB, YER - 2, SV_ENI)}</g>'
    kechalar = ''.join(f'<g transform="translate({x} 56)"><g {s.pop(a, 97, kalit=True)}>{_tun_belgi(1.3)}</g></g>'
                       for x, a in ((112, 46), (166, 64), (220, 82)))
    return s.svg(_sv_fon() + ona.chiz(qolsiz=('ch',)) + bola.chiz() + kitob + stak_svg + qolda + ona.qol_svg('ch') + kechalar
                 + chaqna(s, [(150, 150, 0.7)], 26, 36))


@sahna('a_sevimli', 2)
def a_sevimli_2():
    """Har safar 1–2 yangi soʻz: ona kitobdagi mushukni koʻrsatib aytadi (pufakda mushuk), keyin toʻpni
    (pufakda toʻp). Koʻrsatilgan rasm atrofida sariq halqa; bola qaraydi va quvonadi."""
    s = Sahna(10)
    EG = 12
    ona, bola = _sv(s, (EG, {0: 0, 4: EG, 86: EG, 92: 0, 100: 0}))
    ona.kul(0, 99).gapir(14, 30, qadam=6).gapir(56, 72, qadam=6)
    mx, my = _sv_mushuk()
    tx, ty = _sv_top()
    km = _yetkaz(ona, 'ong', _egik(ona, mx - 13, my - 20, EG))
    kt = _yetkaz(ona, 'ong', _egik(ona, tx + 10, ty - 14, EG))
    ona.qol('ong', km, {0: 'dam', 4: 'dam', 10: km, 40: km, 48: kt, 82: kt, 90: 'dam', 100: 'dam'})
    bola.qara(-5, 5, {0: (-5, 5), 10: (-4, 6), 44: (-4, 6), 50: (-7, 6), 100: (-7, 6)}).kul(30, 99).qis(40, 80)
    halqa_m = _halqa(mx, my - 6, 26, 22, s.mayin((10, 44)))
    halqa_t = _halqa(tx, ty, 18, 18, s.mayin((50, 86), kalit=False))
    return s.svg(_sv_fon() + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _kitob(s, SV_KITOB, YER - 2, SV_ENI)
                 + halqa_m + halqa_t + ona.qol_svg('ong')
                 + pufak(132, 52, 60, 48, dum=(-24, 44), ich=_mushuk_belgi(0.55), style=s.mayin((12, 44)))
                 + pufak(132, 52, 60, 48, dum=(-24, 44), ich=top(0, 0, 13), style=s.mayin((54, 88), kalit=False)))


@sahna('a_sevimli', 3)
def a_sevimli_3():
    """Ikkinchi oʻqish (tepada ikki kecha belgisi): ona mushukni koʻrsatadi va soʻz oldidan toʻxtaydi
    (pufakda uch nuqta — kutish). Bola soʻzni oʻzi aytadi (pufagida mushuk); ona quvonadi."""
    s = Sahna(10)
    EG = 12
    ona, bola = _sv(s, (EG, {0: 0, 4: EG, 50: EG, 56: 0, 100: 0}))
    ona.gapir(8, 16, qadam=6).kul(56, 99)
    mx, my = _sv_mushuk()
    km = _yetkaz(ona, 'ong', _egik(ona, mx - 13, my - 20, EG))
    ona.qol('ong', km, {0: 'dam', 4: 'dam', 10: km, 48: km, 54: 'dam', 100: 'dam'})
    ona.qara(4, 4, {0: (4, 4), 22: (4, 4), 26: (6, 1), 52: (6, 1), 56: (4, 4), 100: (4, 4)})
    bk = _yetkaz(bola, 'ch', bola.mahalliy(mx + 12, my - 20))
    bola.qol('ch', 'dam', {0: 'dam', 36: 'dam', 42: bk, 70: bk, 76: 'dam', 100: 'dam'})
    bola.qara(-5, 5).gapir(42, 54, qadam=6, kalit=False).kul(40, 99).qis(20)
    kechalar = ''.join(f'<g transform="translate({x} 42)">{_tun_belgi(1.1)}</g>' for x in (36, 82))
    return s.svg(_sv_fon() + kechalar + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _kitob(s, SV_KITOB, YER - 2, SV_ENI)
                 + _halqa(mx, my - 6, 26, 22, s.mayin((10, 50))) + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + pufak(140, 60, 64, 42, dum=(-26, 40), ich=kutish(s, -11, 0, 16, 40, kalit=True), style=s.mayin((14, 42)))
                 + pufak(270, 100, 54, 46, dum=(-22, 40), ich=_mushuk_belgi(0.55), style=s.mayin((44, 92), kalit=False))
                 + yurak(70, 104, 1.0, s.suz(60, 90, dy=-16, kalit=False)) + chaqna(s, [(214, 150, 0.7)], 56, 76))


# ---------------- t_lenta: Lenta ustida yur ----------------
# Polga yopishtirilgan uzun sariq lenta. Bola yalangoyoq; yechilgan paypoqlari chetda turadi.

LN_Y = YER - 2


def _lenta_chiz(x0, x1, style=''):
    """Polga yopishtirilgan sariq qogʻoz lenta (yondan qaraganda yupqa chiziq)."""
    return (f'<path d="M{x0} {LN_Y} H{x1}" stroke="{SIYOH}" stroke-width="8" stroke-linecap="round" {style}/>'
            f'<path d="M{x0} {LN_Y} H{x1}" stroke="{QUYOSH}" stroke-width="4.2" stroke-linecap="round" {style}/>')


def _lenta_rulon(r=10):
    """Lenta oʻrami (yon tomondan): (0, 0) — markaz."""
    return (f'<circle r="{r}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<circle r="{r * 0.48:.1f}" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M0 {-r * 0.48:.1f} V{-r:.1f}" stroke="{SIYOH}" stroke-width="1.6" opacity="0.5"/>')


def _paypoqlar(x, y=YER):
    """Yechib qoʻyilgan bir juft paypoq (polda yonma-yon turibdi)."""
    return paypoq(x - 9, y - 16, 0.95, KUBIK) + paypoq(x + 9, y - 16, 0.95, KUBIK)


def _ona_yur(s, a, b, dx, qadam=4, kalit=0.0):
    """Tik turgan ona a..b oraligʻida dx ga yuradi (etak ostida oyoq koʻrinmaydi: yengil chayqalib siljiydi)."""
    d = (b - a) / qadam
    yol = {0: (0, 0), a: (0, 0)}
    for i in range(qadam):
        t = a + d * i
        yol[round(t + d * 0.5, 2)] = (dx * (i + 0.5) / qadam, -3)
        yol[round(t + d, 2)] = (dx * (i + 1) / qadam, 0)
    yol[100] = (dx, 0)
    return s.sur((dx * kalit, 0), yol, ease='linear')


@sahna('t_lenta', 1)
def t_lenta_1():
    """Ona polda tizzada: katta lenta oʻramini itarib dumalatadi — oʻram dumalab, ortida 2–3 metrlik toʻgʻri
    sariq chiziq qoladi. Tepada chiziq uzunligi (nuqtali strelka). Yalangoyoq bola oʻngda qarab turibdi."""
    s = Sahna(9)
    X0, X1, R = 104, 268, 13
    L = X1 - X0
    EG = 16
    ona = Ona(s, 58, k=1.0).egil(0, {0: EG, 26: EG, 34: 0, 100: 0})
    ona.qara(5, 5, {0: (5, 5), 30: (5, 5), 40: (6, 2), 100: (6, 2)}).kul(0, 99).gapir(70, 80, qadam=5)
    itar0 = _egik(ona, X0 - R + 2, YER - R - 6, EG)
    itar1 = _yetkaz(ona, 'ong', _egik(ona, X0 + 8, YER - R * 2 - 1, EG))
    ona.qol('ong', 'dam', {0: itar0, 10: itar0, 18: itar1, 24: itar1, 32: 'dam', 100: 'dam'}, tomon='past')
    ush = s.sur((L, 0), {0: (0, 0), 10: (0, 0), 56: (L, 0), 100: (L, 0)}, ease='ease-in-out')
    ayl = s.harakat(T(f'rotate({math.degrees(L / R):.0f}deg)'), {0: T('rotate(0deg)'), 10: T('rotate(0deg)'),
                                                                 56: T(f'rotate({math.degrees(L / R):.0f}deg)'), 100: T(f'rotate({math.degrees(L / R):.0f}deg)')},
                    nuqta=(0, 0))
    rulon = f'<g transform="translate({X0} {YER - R})"><g {ush}><g {ayl}>{_lenta_rulon(R)}</g></g></g>'
    chiziq = _lenta_chiz(X0, X1, s.harakat(f'stroke-dasharray:{L + 2} {L + 2};stroke-dashoffset:0',
                                           {0: f'stroke-dashoffset:{L + 2}', 10: f'stroke-dashoffset:{L + 2}', 56: 'stroke-dashoffset:0', 100: 'stroke-dashoffset:0'}))
    bola = Kichkintoy(s, 304, k=0.95).qara(-5, 4, {0: (-6, 2), 20: (-6, 2), 40: (-3, 5), 56: (-1, 6), 70: (-5, 4), 100: (-5, 4)})
    bola.yalang = True
    bola.kul(56, 99).qis(30, 80)
    olcham = nuqtali(X0, LN_Y - 26, X1, LN_Y - 26, 'ikki', s.mayin((66, 98)))
    return s.svg(soya(58, 52) + ona.chiz(qolsiz=('ong',)) + chiziq + rulon + ona.qol_svg('ong')
                 + soya(304, 22) + bola.chiz() + olcham)


@sahna('t_lenta', 2)
def t_lenta_2():
    """Ona tik turib, qoʻllarini yonga «qanot» qilib yoyadi va lenta ustidan sekin yuradi. Yalangoyoq bola
    lenta boshida qarab turibdi; yechilgan paypoqlari yonida."""
    s = Sahna(9)
    X0, X1 = 62, 316
    ona = Ona(s, 106, k=0.94, holat='tik').qara(3, 6)
    ona.kul(0, 99).gapir(8, 18, qadam=5)
    yur = _ona_yur(s, 20, 84, 150, qadam=5, kalit=0.3)
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq, past = (z * 92, -100), (z * 90, -90)
        ona.qol(yon, yuq, {0: 'dam', 10: 'dam', 18: yuq, 34: past, 50: yuq, 66: past, 84: yuq, 92: 'dam', 100: 'dam'})
    bola = Kichkintoy(s, 40, k=0.9).qara(5, 2, {0: (5, 2), 40: (6, 2), 84: (7, 3), 100: (5, 2)})
    bola.yalang = True
    bola.kul(40, 99).qis(24, 70)
    return s.svg(_lenta_chiz(X0, X1) + soya(40, 20) + bola.chiz() + _paypoqlar(16, YER + 4)
                 + f'<g {_korin_sikl(s)}><g {yur}>{soya(106, 34)}{ona.chiz()}</g></g>')


@sahna('t_lenta', 3)
def t_lenta_3():
    """Endi yalangoyoq bola qoʻllarini «qanot» qilib, lenta ustidan yuradi: oyogʻi chiziqdan tushmaydi.
    Ona lenta oxirida tizzada kutib, bola yetib kelganda qarsak chaladi."""
    s = Sahna(9)
    X0, X1 = 52, 240
    B0, B1 = 74, 206
    bola = Kichkintoy(s, B0, k=1.0).qara(4, 6, {0: (4, 6), 76: (4, 6), 80: (3, 2), 100: (3, 2)})
    bola.yalang = True
    bola.qatlam('qosh_baland', 10, 70).kul(76, 99).qis(40)
    yur = _yurish(s, bola, 10, 74, B1 - B0, qadam=8, kalit=0.45)
    yoy_ch, yoy_ong = (-46, -68), (46, -68)
    bola.qol('ch', yoy_ch, {0: 'dam', 4: 'dam', 10: yoy_ch, 74: yoy_ch, 80: (-22, -90), 94: (-22, -90), 100: 'dam'})
    bola.qol('ong', yoy_ong, {0: 'dam', 4: 'dam', 10: yoy_ong, 74: yoy_ong, 80: (22, -90), 94: (22, -90), 100: 'dam'})
    ona = Ona(s, 282, k=0.96).qara(-4, 4).kul(0, 99).gapir(30, 40, qadam=5)
    chapak(ona, 78, 94, marta=3, y=-74, keng=16)
    return s.svg(_paypoqlar(22, YER + 4) + soya(282, 50) + ona.chiz() + _lenta_chiz(X0, X1)
                 + f'<g {_korin_sikl(s)}><g {yur}>{bola.chiz()}</g></g>'
                 + chaqna(s, [(B1 - 30, 150, 0.8), (B1 + 4, 128, 0.7)], 78, 96))


# ---------------- t_savat: Savatga ot ----------------
# Paypoqdan oʻralgan yumshoq toʻplar va kir savat.

SA_ENI, SA_BOYI = 62, 40
SA_R = 10


def _paypoq_top(r=SA_R, rang=KUBIK):
    """Oʻralgan paypoq (toʻp): (0, 0) — markaz. Ustida qayrilgan oq qirgʻogʻi."""
    return (f'<circle r="{r}" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M{-r * 0.86:.1f} {-r * 0.42:.1f} Q0 {-r * 0.05:.1f} {r * 0.86:.1f} {-r * 0.42:.1f} L{r * 0.62:.1f} {-r * 0.78:.1f} '
            f'Q0 {-r * 0.48:.1f} {-r * 0.62:.1f} {-r * 0.78:.1f} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>')


PP_RANG = (KUBIK, QALB, MUHIT, JAMIYAT)


def _pp_uyum(x, y=YER):
    """Polda paypoq toʻplar uyumi: pastda uchta, tepada bitta."""
    r = SA_R
    return ''.join(f'<g transform="translate({x + dx:.1f} {y - r - dy:.1f})">{_paypoq_top(r, PP_RANG[i])}</g>'
                   for i, (dx, dy) in enumerate(((-r * 2, 0), (0, 0), (r * 2, 0), (-r, r * 1.6))))


def _uchish(p0, p1, baland, a, b, boluv=8):
    """Narsa p0 dan p1 ga yoy boʻylab uchadi (choʻqqisi p0 va p1 dan `baland` px tepada): {foiz: nuqta}."""
    cx, cy = (p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - baland * 2
    yol = {}
    for i in range(boluv + 1):
        u = i / boluv
        yol[round(a + (b - a) * u, 2)] = ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * cx + u * u * p1[0],
                                          (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * cy + u * u * p1[1])
    return yol


def _savat_ichida(s, x, ich_svg='', sur=''):
    """Savat: orqasi, ichidagi narsalar (`ich_svg`), oldi. sur — butun savat siljishi."""
    orqa, old = savat(x, YER, SA_ENI, SA_BOYI, TANA)
    g = orqa + ich_svg + old
    return f'<g {sur}>{g}</g>' if sur else g


@sahna('t_savat', 1)
def t_savat_1():
    """Bola paypoq toʻplar uyumi yonida turibdi. Ona kir savatni koʻtarib keladi va bir metrcha narida polga
    qoʻyadi; bola bilan savat orasida masofa (nuqtali strelka) chiqadi."""
    s = Sahna(8)
    SX = 216
    ona = Ona(s, 286, k=0.96).egil(0, {0: -8, 40: -8, 48: 0, 100: 0}).qara(-5, 4).kul(46, 99).gapir(48, 58, qadam=5)
    ush0, ush1 = (262, 200), (SX + SA_ENI / 2 - 3, YER - SA_BOYI + 1)
    yol = {0: ush0, 10: ush0, 34: ush1, 40: ush1, 48: 'dam', 100: 'dam'}
    ona.qol('ch', 'dam', {p: (v if v == 'dam' else _egik(ona, *v, -8)) for p, v in yol.items()}, tomon='past')
    ofs = (ush1[0] - SX, ush1[1] - YER)
    sav_yol = {0: (ush0[0] - ofs[0] - SX, ush0[1] - ofs[1] - YER), 10: (ush0[0] - ofs[0] - SX, ush0[1] - ofs[1] - YER),
               34: (0, 0), 100: (0, 0)}
    sur = s.sur((0, 0), sav_yol, ease='ease-in-out')
    bola = Kichkintoy(s, 70, k=1.0).qara(5, 3, {0: (5, 1), 30: (6, 3), 50: (5, 5), 100: (5, 5)})
    bola.kul(44, 99).qis(20, 70)
    masofa = nuqtali(96, YER - 76, SX - SA_ENI / 2 - 4, YER - 76, 'ikki', s.mayin((46, 98)))
    return s.svg(f'<g {s.mayin((30, 100))}>{soya(SX, 34)}</g>' + soya(286, 48) + ona.chiz(qolsiz=('ch',)) + _savat_ichida(s, SX, sur=sur) + ona.qol_svg('ch')
                 + soya(70, 24) + bola.chiz() + _pp_uyum(118) + masofa)


@sahna('t_savat', 2)
def t_savat_2():
    """Ona pastdan otishni koʻrsatadi: «Qara» — toʻpni koʻrsatadi, «silkit» — qoʻlini orqaga va oldinga silkitadi,
    «qoʻyib yubor» — toʻp yoy boʻylab uchib, savatga tushadi. Bola qarab turib, quvonib qarsak chaladi."""
    s = Sahna(9)
    SX = 266
    ona = Ona(s, 104, k=1.0).qara(5, 3).kul(46, 99)
    ona.gapir(4, 12, qadam=5).gapir(16, 26, qadam=5).gapir(30, 38, qadam=5)
    kor, orqa, old_ = (134, 196), (126, 238), (150, 196)
    yol = {0: kor, 14: kor, 22: orqa, 26: orqa, 32: old_, 36: (152, 204), 44: 'dam', 100: 'dam'}
    ona.qol('ong', 'dam', {p: (v if v == 'dam' else ona.mahalliy(*v)) for p, v in yol.items()}, tomon='past')
    qolda = _qolda(s, ona, 'ong', _paypoq_top(), ofset=(0, -SA_R + 2), ko=[(0, 32)], kalit=True)
    tush = (SX, YER - SA_BOYI - 2)
    uch = _uchish((old_[0], old_[1] - SA_R + 2), tush, 34, 32, 50)
    uch[56] = (SX, YER - 18)
    top_uch = f'<g {s.korin((32, 56), kalit=False)}><g {s.yur(tush, uch)}>{_paypoq_top()}</g></g>'
    bola = Kichkintoy(s, 36, k=0.94).qara(5, 2, {0: (5, 2), 30: (6, 1), 40: (7, -3), 50: (7, 3), 100: (6, 3)})
    bola.kul(52, 99).qis(24)
    chapak(bola, 56, 72, marta=3, y=-58, keng=14)
    return s.svg(soya(104, 50) + ona.chiz(qolsiz=('ong',)) + soya(SX, 34) + _savat_ichida(s, SX, top_uch)
                 + qolda + ona.qol_svg('ong') + soya(36, 22) + bola.chiz() + _pp_uyum(176, YER)
                 + chaqna(s, [(SX - 26, 196, 0.8), (SX + 22, 186, 0.7)], 54, 70))


@sahna('t_savat', 3)
def t_savat_3():
    """Bola qoʻlini boshidan baland koʻtarib, yuqoridan otadi — toʻp savatga tushadi; savat yonidagi ona qarsak
    chaladi. Keyin bola savat oldiga boradi: ona ham, bola ham savatdan paypoq oladi; bola uni qaytib joyiga
    olib keladi — qaytadan boshlashadi (aylana strelka)."""
    s = Sahna(10)
    SX, B0 = 244, 74
    B1 = SX - SA_ENI / 2 - 12                     # savat yonida
    bola = Kichkintoy(s, B0, k=1.0)
    yur = _yurish_bolak(s, bola, [(46, 60, B1 - B0, 5), (74, 90, B0 - B1, 5)])
    tepa, oldin = (28, -90), (32, -74)
    ol_b = bola.mahalliy(SX - SA_ENI / 2 + 12 - (B1 - B0), YER - SA_BOYI + 4)
    tut = (24, -50)
    bola.qol('ong', tut, {0: tut, 6: tut, 14: tepa, 18: tepa, 22: oldin, 28: 'dam', 60: 'dam', 64: ol_b, 68: ol_b, 74: tut, 100: tut})
    bola.qara(5, 1, {0: (5, 1), 20: (6, -3), 34: (6, 2), 60: (6, 5), 70: (6, 5), 74: (-5, 2), 90: (-5, 2), 94: (5, 2), 100: (5, 1)})
    bola.kul(30, 99).qis(50)
    rel = bola.sahnaga(*oldin)
    tush = (SX, YER - SA_BOYI - 2)
    uch = _uchish((rel[0], rel[1] - SA_R), tush, 30, 22, 36)
    uch[42] = (SX, YER - 18)
    top_qolda = _qolda(s, bola, 'ong', _paypoq_top(SA_R, QALB), ofset=(0, -SA_R + 2), ko=[(0, 22), (68, 100)], kalit=True)
    top_uch = f'<g {s.korin((22, 42), kalit=False)}><g {s.yur(tush, uch)}>{_paypoq_top(SA_R, QALB)}</g></g>'
    ichi = ''.join(f'<g transform="translate({SX + dx} {YER - 15})">{_paypoq_top(SA_R, r)}</g>' for dx, r in ((-12, KUBIK), (12, MUHIT)))
    ona = Ona(s, 292, k=0.88).qara(-5, 4, {0: (-6, 2), 30: (-6, 2), 40: (-5, 5), 100: (-5, 5)}).kul(0, 99)
    chapak(ona, 38, 50, marta=2, y=-74, keng=14)
    ol_o = ona.mahalliy(SX + 14, YER - SA_BOYI + 4)
    kor = ona.mahalliy(SX + 30, 178)
    ona.qol('ch', 'dam', {0: 'dam', 50: 'dam', 60: ol_o, 66: ol_o, 74: kor, 100: kor}, tomon='past')
    ona_top = _qolda(s, ona, 'ch', _paypoq_top(SA_R, MUHIT), ofset=(0, -SA_R + 2), ko=[(66, 100)], kalit=True)
    ichi_qolgan = f'<g transform="translate({SX - 12} {YER - 15})">{_paypoq_top(SA_R, KUBIK)}</g>'
    ichi_o = f'<g {s.korin((0, 66), kalit=False)}><g transform="translate({SX + 12} {YER - 15})">{_paypoq_top(SA_R, MUHIT)}</g></g>'
    qayta = _qayta_belgi(B0, 112, s.pop(90, 99, kalit=False))
    return s.svg(soya(292, 44) + ona.chiz(qolsiz=('ch',)) + soya(SX, 34)
                 + _savat_ichida(s, SX, ichi_qolgan + ichi_o + top_uch) + ona_top + ona.qol_svg('ch')
                 + f'<g {_korin_sikl(s)}><g {yur}>{soya(B0, 24)}{bola.chiz()}{top_qolda}</g></g>'
                 + chaqna(s, [(SX - 24, 200, 0.8), (SX + 20, 188, 0.7)], 38, 52) + qayta)


def _qayta_belgi(x, y, style=''):
    """«Qaytadan»: ikki egri strelkadan aylana."""
    r = 16
    yoy = lambda a0, a1: (f'M{x + r * math.cos(math.radians(a0)):.1f} {y + r * math.sin(math.radians(a0)):.1f} '
                          f'A{r} {r} 0 0 1 {x + r * math.cos(math.radians(a1)):.1f} {y + r * math.sin(math.radians(a1)):.1f}')
    uch = lambda a: (lambda px, py, d: f'M{px - 6 * math.cos(d - 0.6):.1f} {py - 6 * math.sin(d - 0.6):.1f} L{px:.1f} {py:.1f} '
                     f'L{px - 6 * math.cos(d + 0.6):.1f} {py - 6 * math.sin(d + 0.6):.1f}')(
        x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), math.radians(a + 90))
    d = yoy(200, 340) + ' ' + uch(340) + ' ' + yoy(20, 160) + ' ' + uch(160)
    return (f'<g {style}><path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{QUYOSH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


# ---------------- a_qayerda: Ustida, ostida, ortida ----------------
# Bolalar stolchasi, kir savat va ayiqcha. Pufakda joy soʻzi — kichik rasm: stol ostida, savat ichida, stol ustida.

QY_STOL_ENI, QY_STOL_BOYI = 120, 52


def _qy_stol(x):
    return kursi(x, YER, QY_STOL_ENI, QY_STOL_BOYI, TANA)


def _joy_belgi(joy):
    """Pufak ichidagi joy rasmi: 'ostida' — kichik stol va ostida ayiqcha; 'ustida' — ustida; 'ichida' — savatda."""
    if joy == 'ichida':
        orqa, old = savat(0, 18, 44, 26, TANA)
        ich = orqa + ayiq(0, 4, 28) + old
    else:
        ich = kursi(0, 18, 54, 28, TANA) + (ayiq(0, 18, 22) if joy == 'ostida' else ayiq(0, -10, 26))
    return f'<g transform="translate(0 -3)">{ich}</g>'


def _koz_yop(odam, oraliq, qochir=4):
    """Kaftlar oraliqda koʻzlar ustida (koʻz yumuq), oraliqdan tashqarida dam holatida. qol yoʻllari beriladi."""
    a, b = oraliq
    for yon in ('ch', 'ong'):
        kx, ky = odam.yuz_nuqta('koz_' + yon)
        z = -1 if yon == 'ch' else 1
        koz = (kx + 2 * z, ky + 2)
        odam.qol(yon, 'dam', {0: 'dam', a - qochir: 'dam', a: koz, b: koz, b + qochir: 'dam', 100: 'dam'})
    odam.qatlam('koz_yumuq', (a, b), kalit=False)
    return odam


@sahna('a_qayerda', 1)
def a_qayerda_1():
    """Bola qarab turibdi. Ona ayiqchani stolcha ostiga qoʻyadi va joyini aytadi: «Stol ostida» (pufakda kichik
    stol, ostida ayiqcha). Ayiqcha atrofida sariq halqa."""
    s = Sahna(8)
    SX = 184
    EG = 20
    ona = Ona(s, 66, k=1.08).egil(0, {0: 0, 8: EG, 40: EG, 48: 0, 100: 0}).qara(5, 5).kul(50, 99).gapir(50, 66, qadam=6)
    joy = (SX - 34, YER)
    qol0, qol1 = (112, 200), _yetkaz(ona, 'ong', _egik(ona, joy[0] + 2, YER - 24, EG))
    ona.qol('ong', 'dam', {0: ona.mahalliy(*qol0), 8: _egik(ona, *qol0, EG), 30: qol1, 36: qol1, 44: 'dam', 100: 'dam'}, tomon='past')
    ush = (0, 24)
    tut = _qolda(s, ona, 'ong', ayiq(0, ush[1], 36), ko=[(0, 34)], kalit=False)
    joyida = ayiq(joy[0], YER, 36, s.korin((34, 100), kalit=True))
    bola = Kichkintoy(s, 290, k=1.0).qara(-5, 4, {0: (-5, 1), 20: (-6, 4), 40: (-6, 6), 100: (-6, 5)})
    bola.qatlam('qosh_baland', 4, 36).kul(56, 99).qis(30, 80)
    halqa = _halqa(joy[0], YER - 18, 26, 22, s.mayin((40, 96)))
    return s.svg(soya(66, 56) + soya(SX, 62) + ona.chiz(qolsiz=('ong',)) + _qy_stol(SX) + joyida + tut + ona.qol_svg('ong')
                 + halqa + soya(290, 24) + bola.chiz()
                 + pufak(150, 66, 80, 66, dum=(-34, 50), ich=_joy_belgi('ostida'), style=s.mayin((48, 98))))


@sahna('a_qayerda', 2)
def a_qayerda_2():
    """Bola kaftlari bilan koʻzini yopadi. Ona ayiqchani yashirincha savatga soladi va faqat soʻz bilan aytadi:
    «Savat ichida» (pufakda savat va ayiqcha). Bola koʻzini ochib, savatga boradi va ayiqchani topib koʻtaradi."""
    s = Sahna(10)
    SX = 136
    ona = Ona(s, 60, k=1.0).qara(5, 4, {0: (5, 4), 30: (6, 2), 100: (5, 2)}).kul(32, 99).gapir(36, 52, qadam=6)
    joy = (SX, YER - 10)
    qol0 = ona.mahalliy(104, 200)
    sol = ona.mahalliy(SX - 4, YER - SA_BOYI - 8)
    ona.qol('ong', 'dam', {0: qol0, 6: qol0, 16: sol, 22: sol, 30: 'dam', 100: 'dam'}, tomon='past')
    tut = _qolda(s, ona, 'ong', ayiq(0, 26, 32), ko=[(0, 22)], kalit=False)
    B0, B1 = 286, SX + 44
    bola = Kichkintoy(s, B0, k=1.0).qara(-5, 3, {0: (-5, 3), 56: (-6, 3), 62: (-6, 6), 100: (-5, 2)})
    _koz_yop(bola, (4, 34))
    bola.kul(76, 99).qis(50)
    yur = _yurish(s, bola, 54, 70, B1 - B0, qadam=4, kalit=0.0)
    ich = bola.mahalliy(SX + 10 - (B1 - B0), YER - SA_BOYI + 4)
    tepa = (-26, -66)
    kx, ky = bola.yuz_nuqta('koz_ch')
    koz = (kx - 2, ky + 2)                         # _koz_yop dagi nuqta; keyin shu qoʻl ayiqchani oladi
    bola.qol('ch', 'dam', {0: 'dam', 4: koz, 34: koz, 38: 'dam', 70: 'dam', 74: ich, 78: ich, 86: tepa, 96: tepa, 100: 'dam'})
    savatda = f'<g {s.korin((22, 78), kalit=False)}>' + ayiq(SX, YER - 10, 32) + '</g>'
    bolada = f'<g {s.korin((78, 100), kalit=False)}>' + bola.kaftda('ch', ayiq(0, 24, 32), siljish=(0, 0)) + '</g>'
    orqa, old = savat(SX, YER, SA_ENI, SA_BOYI, TANA)
    return s.svg(soya(60, 52) + soya(SX, 34) + ona.chiz(qolsiz=('ong',)) + orqa + savatda + old + tut + ona.qol_svg('ong')
                 + f'<g {_korin_sikl(s)}><g {yur}>{soya(B0, 24)}{bola.chiz()}{bolada}</g></g>'
                 + pufak(120, 68, 76, 66, dum=(-28, 50), ich=_joy_belgi('ichida'), style=s.mayin((34, 70)))
                 + chaqna(s, [(SX + 26, 150, 0.8), (SX + 62, 134, 0.7)], 82, 98))


@sahna('a_qayerda', 3)
def a_qayerda_3():
    """Endi bola yashiradi: ona koʻzini yopib turadi, bola ayiqchani stolcha ustiga qoʻyadi va aytadi:
    «Stol ustida» (pufakda stol, ustida ayiqcha). Ona koʻzini ochib, quvonadi."""
    s = Sahna(9)
    SX = 186
    ona = Ona(s, 62, k=1.0).qara(5, 3).kul(64, 99)
    _koz_yop(ona, (4, 56), qochir=5)
    joy = (SX + 18, YER - QY_STOL_BOYI)
    B0, B1 = 292, SX + 64
    bola = Kichkintoy(s, B0, k=1.0).qara(-5, 4, {0: (-5, 4), 40: (-5, 4), 46: (-3, 1), 100: (-3, 1)})
    bola.kul(0, 99).qis(20).gapir(46, 60, qadam=6, kalit=False)
    yur = _yurish(s, bola, 6, 20, B1 - B0, qadam=3, kalit=1.0)
    qoy = bola.mahalliy(joy[0] + 4 - (B1 - B0), joy[1] - 26)
    tut = (-22, -48)
    bola.qol('ch', 'dam', {0: tut, 20: tut, 28: qoy, 34: qoy, 40: 'dam', 100: 'dam'})
    qolda = f'<g {s.korin((0, 32), kalit=False)}>' + bola.kaftda('ch', ayiq(0, 26, 30)) + '</g>'
    ustida = ayiq(joy[0], joy[1], 30, s.korin((32, 100), kalit=True))
    return s.svg(soya(62, 52) + soya(SX, 62) + ona.chiz() + _qy_stol(SX) + ustida
                 + f'<g {yur}>{soya(B0, 24)}{bola.chiz()}{qolda}</g>'
                 + _halqa(joy[0], joy[1] - 16, 24, 22, s.mayin((36, 96)))
                 + pufak(270, 70, 80, 66, dum=(6, 50), ich=_joy_belgi('ustida'), style=s.mayin((44, 92)))
                 + yurak(104, 110, 1.0, s.suz(66, 94, dy=-16, kalit=False)))


# ---------------- j_tashiymiz: Birga tashiymiz ----------------
# Binafsha choyshab (oq yoʻlli), oʻyinchoqlar: ayiqcha, toʻp, kubik. Ona chapda, bola oʻngda.
# Koʻtarilganda: ona ikki burchagidan (ikki qoʻli bir joyda), bola qolgan ikkitasidan ushlaydi.

TS_RANG, TS_ORQA = JAMIYAT, EGIZAK


def _choyshab_yer(cx, eni=132):
    """Polda yoyilgan choyshab (oldidan, sal qiya koʻrinadi): (cx, YER) — oʻrtasi."""
    w, ich = eni / 2, 12
    y0, y1 = YER - 7, YER + 9
    d = f'M{cx - w + ich:.1f} {y0} H{cx + w - ich:.1f} L{cx + w:.1f} {y1} H{cx - w:.1f} Z'
    yol = ''.join(f'<path d="M{cx - w + ich + t * (eni - 2 * ich):.1f} {y0 + 2.5} L{cx - w + t * eni:.1f} {y1 - 2.5}" stroke="{OQ}" '
                  f'stroke-width="3" stroke-linecap="round" opacity="0.8"/>' for t in (0.25, 0.5, 0.75))
    return f'<path d="{d}" fill="{TS_RANG}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>' + yol


def _ts_qirra(A, B, chuq):
    """Ikki burchak orasidagi osilgan qirra (kvadrat egri): boshqaruv nuqtasi va t dagi nuqta funksiyasi."""
    c = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2 + chuq * 2)
    f = lambda t: ((1 - t) ** 2 * A[0] + 2 * (1 - t) * t * c[0] + t * t * B[0], (1 - t) ** 2 * A[1] + 2 * (1 - t) * t * c[1] + t * t * B[1])
    return c, f


def _choyshab_osilgan(A, A2, B, B2, ich='', chuq=8, qorin=40):
    """Toʻrt burchagidan ushlab koʻtarilgan choyshab (oldidan): A, B — chap va oʻng yaqin burchaklar (old qirra),
    A2, B2 — uzoq burchaklar (orqa qirra, sal tepada). ich — ichidagi oʻyinchoqlar (orqa va old qatlam orasida)."""
    (ax, ay), (bx, by) = A, B
    c, f = _ts_qirra(A, B, chuq)
    c2, _ = _ts_qirra(A2, B2, chuq * 0.5)
    sw = f'stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"'
    orqa = (f'<path d="M{A2[0]:.1f} {A2[1]:.1f} Q{c2[0]:.1f} {c2[1]:.1f} {B2[0]:.1f} {B2[1]:.1f} L{bx:.1f} {by:.1f} '
            f'Q{c[0]:.1f} {c[1]:.1f} {ax:.1f} {ay:.1f} Z" fill="{TS_ORQA}" {sw}/>')
    q = qorin * 1.25
    old = (f'<path d="M{ax:.1f} {ay:.1f} Q{c[0]:.1f} {c[1]:.1f} {bx:.1f} {by:.1f} C{bx - 6:.1f} {by + q:.1f} {ax + 6:.1f} {ay + q:.1f} {ax:.1f} {ay:.1f} Z" '
           f'fill="{TS_RANG}" {sw}/>')
    tub = (ay + by) / 2 + qorin * 0.9
    burma = ''
    for t, dx in ((0.3, -8), (0.5, 0), (0.7, 8)):
        px, py = f(t)
        burma += (f'<path d="M{px:.1f} {py + 4:.1f} Q{px + dx * 0.4:.1f} {(py + tub) / 2:.1f} {px + dx:.1f} {tub - 6:.1f}" fill="none" stroke="{OQ}" '
                  f'stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
    uch = ''.join(f'<path d="M{x - 3 * z:.1f} {y + 2:.1f} L{x - 8 * z:.1f} {y - 8:.1f} L{x + 3 * z:.1f} {y - 4:.1f} Z" fill="{rang}" {sw}/>'
                  for (x, y), z, rang in ((A2, 1, TS_ORQA), (B2, -1, TS_ORQA), (A, 1, TS_RANG), (B, -1, TS_RANG)))
    return orqa + ich + old + burma + uch


def _ts_oyinchoq(A, B, chuq=8):
    """Choyshab ichidagi oʻyinchoqlar: pastki qismi old qirra ortida qoladi."""
    _, f = _ts_qirra(A, B, chuq)
    (x1, y1), (x2, y2), (x3, y3) = f(0.26), f(0.5), f(0.74)
    return (ayiq(x1, y1 + 5, 36) + kubik(x3, y3 + 5, 24, KUBIK, 'doira', burchak=8) + top(x2, y2 - 4, 12))


def _uycha(x, y=YER, eni=54, boyi=44):
    """Oʻyinchoqlar «uyi»: karton uycha (devor, tom, eshik). (x, y) — pastki oʻrtasi."""
    w = eni / 2
    sw = f'stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"'
    return (f'<rect x="{x - w}" y="{y - boyi}" width="{eni}" height="{boyi}" rx="3" fill="{TANA_FON}" {sw}/>'
            f'<path d="M{x - w - 6} {y - boyi + 3} L{x} {y - boyi - 28} L{x + w + 6} {y - boyi + 3} Z" fill="{QALB}" {sw}/>'
            f'<path d="M{x - 11} {y} V{y - 20} Q{x - 11} {y - 31} {x} {y - 31} Q{x + 11} {y - 31} {x + 11} {y - 20} V{y} Z" fill="{KULRANG}" {sw}/>')


@sahna('j_tashiymiz', 1)
def j_tashiymiz_1():
    """Polda choyshab yoyilgan, ustida kubik. Ona tizzada ayiqchani choyshabga qoʻyadi; bola qoʻlidagi toʻpni
    choyshabga tashlaydi. Endi oʻyinchoqlar choyshab ustida."""
    s = Sahna(8)
    CX = 184
    EG = 20
    ona = Ona(s, 62, k=1.04).egil(0, {0: 0, 8: EG, 34: EG, 42: 0, 100: 0}).qara(5, 5, {0: (5, 5), 40: (5, 5), 50: (6, 3), 100: (6, 3)})
    ona.kul(40, 99)
    joy = (CX - 46, YER)
    qol0 = (104, 200)
    qol1 = _yetkaz(ona, 'ong', _egik(ona, joy[0] + 2, YER - 24, EG))
    ona.qol('ong', 'dam', {0: ona.mahalliy(*qol0), 8: _egik(ona, *qol0, EG), 26: qol1, 32: qol1, 40: 'dam', 100: 'dam'}, tomon='past')
    tut = _qolda(s, ona, 'ong', ayiq(0, 24, 32), ko=[(0, 30)], kalit=False)
    joyida = ayiq(joy[0], joy[1], 32, s.korin((30, 100), kalit=True))
    B = 278
    bola = Kichkintoy(s, B, k=1.0).qara(-5, 4, {0: (-5, 2), 20: (-6, 5), 40: (-6, 6), 100: (-6, 5)})
    bola.kul(60, 99).qis(30, 80)
    tut_b = (-20, -50)
    tash = bola.mahalliy(240, YER - 48)
    bola.qol('ch', 'dam', {0: tut_b, 44: tut_b, 52: tash, 58: tash, 66: 'dam', 100: 'dam'})
    R = 10
    qolda = _qolda(s, bola, 'ch', top(0, 0, R), ofset=(-1, R - 2), ko=[(0, 56)], kalit=False)
    p0 = bola.sahnaga(*tash)
    p0 = (p0[0] - 1, p0[1] + R - 2)
    tush = (230, YER - R + 1)
    tushish = s.yur(tush, {0: p0, 56: p0, 64: tush, 68: (tush[0] - 2, tush[1] - 7), 72: tush, 100: tush})
    top_ = f'<g {s.korin((56, 100), kalit=True)}><g {tushish}>{top(0, 0, R)}</g></g>'
    return s.svg(soya(62, 56) + _choyshab_yer(CX) + kubik(CX + 6, YER + 1, 22, KUBIK, 'doira', burchak=-6)
                 + ona.chiz(qolsiz=('ong',)) + joyida + tut + ona.qol_svg('ong') + top_
                 + soya(B, 24) + bola.chiz() + qolda)


TS_OX, TS_BX = 76, 264          # 2-sahna: ona va bola
TS_OK, TS_BK = 0.94, 1.0
TS_EG = 8                        # ona choyshab tomonga sal egilgan
# Burchaklar (shaxs x ga nisbatan, YER ga nisbatan; pastki holat). Ona: yaqin — oʻng qoʻl, uzoq — chap qoʻl
# (tanasi oldida). Bola: yaqin — chap qoʻl, uzoq — oʻng qoʻl (koʻkragi oldida).
TS_ONA = {'ong': (44, -76), 'ch': (10, -86)}
TS_BOLA = {'ch': (-30, -48), 'ong': (-8, -52)}
TS_KOT = 12                      # koʻtarish balandligi


def _ts_burchak(x, nisbiy, dy=0):
    return (x + nisbiy[0], YER + nisbiy[1] + dy)


def _ts_ushla(s, odam, x, nisbiy, kadrlar):
    """Ikki qoʻl choyshab burchaklarida; kadrlar: {foiz: dy} — choyshab koʻtarilishi."""
    for yon, v in nisbiy.items():
        kalit_p = max(kadrlar)
        odam.qol(yon, odam.mahalliy(*_ts_burchak(x, v, kadrlar[kalit_p])),
                 {p: odam.mahalliy(*_ts_burchak(x, v, dy)) for p, dy in kadrlar.items()})
    return odam


def _ts_choyshab(ox, bx, dy=0):
    A, A2 = _ts_burchak(ox, TS_ONA['ong'], dy), _ts_burchak(ox, TS_ONA['ch'], dy)
    B, B2 = _ts_burchak(bx, TS_BOLA['ch'], dy), _ts_burchak(bx, TS_BOLA['ong'], dy)
    return _choyshab_osilgan(A, A2, B, B2, _ts_oyinchoq(A, B)), (A, A2, B, B2)


def _ts_juftlik(ona, bola, ich):
    """Ona va bola tanasi, ular orasida choyshab, ustidan toʻrt qoʻl (burchaklarni ushlab turibdi)."""
    return (ona.chiz(qolsiz=('ch', 'ong')) + bola.chiz(qolsiz=('ch', 'ong')) + ich
            + ona.qol_svg('ch') + ona.qol_svg('ong') + bola.qol_svg('ong') + bola.qol_svg('ch'))


@sahna('j_tashiymiz', 2)
def j_tashiymiz_2():
    """Ona ikki burchagidan, bola qolgan ikki burchagidan ushlab turibdi (har juft qoʻl atrofida sariq halqa:
    avval onaniki, keyin bolaniki). Keyin birga koʻtarishadi — oʻyinchoqlar choyshab ichida."""
    s = Sahna(9)
    kot = {0: 0, 54: 0, 66: -TS_KOT, 100: -TS_KOT}
    ona = Ona(s, TS_OX, k=TS_OK, holat='tik').egil(TS_EG).qara(5, 6, {0: (5, 6), 40: (6, 4), 66: (6, 1), 100: (6, 2)})
    ona.kul(0, 99).gapir(8, 20, qadam=5).gapir(48, 56, qadam=4)
    _ts_ushla(s, ona, TS_OX, TS_ONA, kot)
    bola = Kichkintoy(s, TS_BX, k=TS_BK).qara(-5, 4, {0: (-5, 5), 30: (-6, 3), 66: (-6, 1), 100: (-6, 2)})
    bola.kul(62, 99).qis(66)
    _ts_ushla(s, bola, TS_BX, TS_BOLA, kot)
    sur = s.sur((0, -TS_KOT), {p: (0, dy) for p, dy in kot.items()})
    ch, (A, A2, B, B2) = _ts_choyshab(TS_OX, TS_BX)
    hq = lambda P, Q, st: _halqa((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2, 22, 17, st)
    return s.svg(soya(TS_OX, 34) + soya(TS_BX, 24)
                 + _ts_juftlik(ona, bola, f'<g {sur}>{ch}</g>')
                 + f'<g {sur}>{hq(A, A2, s.mayin((8, 96)))}{hq(B, B2, s.mayin((28, 96)))}</g>')


@sahna('j_tashiymiz', 3)
def j_tashiymiz_3():
    """Ikkovi choyshabni koʻtarib, oʻyinchoqlarni tushirmay oʻngdagi «uy»ga olib boradi (birga, bir xil qadamda).
    Yetib kelganda quvonishadi: «Birga uddaladik!» (uchqunlar va yurak)."""
    s = Sahna(10)
    DX = 30
    OX, BX = 36, 36 + TS_BX - TS_OX
    UX = 310
    ona = Ona(s, OX, k=TS_OK, holat='tik').egil(TS_EG)
    ona.qara(6, 2, {0: (6, 2), 20: (6, 4), 40: (6, 2), 60: (6, 4), 74: (6, 2), 100: (6, 2)}).kul(0, 99).gapir(76, 88, qadam=5, kalit=False)
    _ts_ushla(s, ona, OX, TS_ONA, {0: -TS_KOT, 100: -TS_KOT})
    bola = Kichkintoy(s, BX, k=TS_BK).qara(6, 2, {0: (6, 2), 30: (-6, 2), 40: (6, 2), 74: (6, 2), 80: (-6, 2), 100: (-6, 2)})
    bola.kul(70, 99).qis(78)
    _ts_ushla(s, bola, BX, TS_BOLA, {0: -TS_KOT, 100: -TS_KOT})
    yur = _yurish(s, bola, 12, 68, DX, qadam=7, kalit=1.0)
    ch, _ = _ts_choyshab(OX, BX, -TS_KOT)
    return s.svg(soya(UX, 28) + f'<g {s.sakra(2, 16, dy=-7, eni=6)}>{_uycha(UX, eni=42, boyi=38)}</g>'
                 + f'<g {yur}>{soya(OX, 34)}{soya(BX, 24)}{_ts_juftlik(ona, bola, ch)}</g>'
                 + nuqtali(BX + 26, YER + 15, UX - 18, YER + 15, 'bir', s.mayin((2, 40), kalit=False))
                 + chaqna(s, [(UX - 30, 160, 0.8), (UX + 28, 150, 0.7), (UX, 128, 0.9)], 72, 92)
                 + yurak((OX + BX) / 2 + DX, 100, 1.1, s.suz(76, 96, dy=-16, kalit=False)))


# ---------------- a_quti: Katta karton quti ----------------
# Katta boʻsh karton quti: ustidan ochiq, qopqoqlari tepaga ochilgan (old qopqoq pastga qayrilgan).
# Bola ichida oʻtirganda ham qopqoqlar doim ochiq (xavfsizlik maydoni). Bola qutida: `Chaqaloq(soch='kalta')`.

AQ_ENI, AQ_BOYI = 104, 56
AQ_CH = (22, -14)                # chuqurlik: orqa qirra oʻngga va tepaga siljigan
AQ_KARTON, AQ_OCH = TANA, TANA_FON


def _aq_p(*nuq):
    return 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in nuq) + ' Z'


def _aq_quti(x, y=YER, eni=AQ_ENI, boyi=AQ_BOYI):
    """Ustidan ochiq karton quti (sal tepadan): (x, y) — old devor pastki oʻrtasi. (orqa, old) qaytaradi:
    orqa — tik turgan orqa va yon qopqoqlar, ichi (ichidagi bola shu ikkisi orasida chiziladi);
    old — old va oʻng devor, pastga qayrilgan old qopqoq."""
    w, (dx, dy) = eni / 2, AQ_CH
    t = y - boyi
    sw = f'stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"'
    soyali = lambda d: f'<path d="{d}" fill="{SIYOH}" opacity="0.18"/>'
    orqa_q = _aq_p((x - w + dx, t + dy), (x + w + dx, t + dy), (x + w + dx + 3, t + dy - 26), (x - w + dx + 3, t + dy - 26))
    chap_q = _aq_p((x - w, t), (x - w + dx, t + dy), (x - w + dx - 8, t + dy - 26), (x - w - 8, t - 26))
    ong_q = _aq_p((x + w, t), (x + w + dx, t + dy), (x + w + dx + 8, t + dy - 26), (x + w + 8, t - 26))
    ich = _aq_p((x - w, t), (x + w, t), (x + w + dx, t + dy), (x - w + dx, t + dy))
    orqa = (f'<path d="{orqa_q}" fill="{AQ_OCH}" {sw}/>' + f'<path d="{chap_q}" fill="{AQ_OCH}" {sw}/>'
            + f'<path d="{ich}" fill="{AQ_KARTON}" {sw}/>' + soyali(ich)
            + f'<path d="{ong_q}" fill="{AQ_OCH}" {sw}/>')
    yon = _aq_p((x + w, y), (x + w + dx, y + dy), (x + w + dx, t + dy), (x + w, t))
    old_q = _aq_p((x - w - 2, t), (x + w + 2, t), (x + w, t + 13), (x - w, t + 13))
    old = (f'<rect x="{x - w:.1f}" y="{t:.1f}" width="{eni}" height="{boyi}" fill="{AQ_KARTON}" {sw}/>'
           f'<path d="{yon}" fill="{AQ_KARTON}" {sw}/>' + soyali(yon)
           + f'<path d="{old_q}" fill="{AQ_OCH}" {sw}/>'
           f'<path d="M{x - w + 14:.1f} {t + 26} H{x + w - 30:.1f} M{x - w + 22:.1f} {t + 34} H{x - w + 46:.1f}" stroke="{TOPCHA}" '
           f'stroke-width="2.4" stroke-linecap="round" opacity="0.55"/>')
    return orqa, old


def _oy_pufak(x, y, eni, boyi, dum, ich='', style=''):
    """Xayol pufagi: yumaloq toʻrtburchak va bosh tomonga ikki doiracha (gap emas — xayol). dum — markazdan
    oxirgi doirachagacha. ich: (0, 0) atrofida chizilgan rasm."""
    w, h = eni / 2, boyi / 2
    sw = f'stroke="{SIYOH}" stroke-width="{KONTUR}"'
    d1 = (dum[0] * 0.66, dum[1] * 0.66)
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>'
            f'<circle cx="{dum[0]:.1f}" cy="{dum[1]:.1f}" r="3.6" fill="{OQ}" {sw}/>'
            f'<circle cx="{d1[0]:.1f}" cy="{d1[1]:.1f}" r="6.5" fill="{OQ}" {sw}/>'
            f'<rect x="{-w}" y="{-h}" width="{eni}" height="{boyi}" rx="{min(h, 22)}" fill="{OQ}" {sw}/>{ich}</g></g>')


def _kema_belgi(k=1.0):
    """Kema: qayiq tanasi, yelkan va ostida toʻlqin."""
    sw = f'stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"'
    return (f'<g transform="scale({k})"><path d="M2 2 V-24 L17 -2 Z" fill="{OQ}" {sw}/><path d="M-1 2 V-21 L-12 -2 Z" fill="{QUYOSH}" {sw}/>'
            f'<path d="M-19 3 H19 L12 13 H-12 Z" fill="{QALB}" {sw}/>'
            f'<path d="M-20 18 q5 -4 10 0 t10 0 t10 0 t10 0" fill="none" stroke="{KUBIK}" stroke-width="2.4" stroke-linecap="round"/></g>')


def _uy_xayol(k=1.0):
    """Uy: devor, tom va eshik (karton uychaning kichik shakli)."""
    sw = f'stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"'
    return (f'<g transform="scale({k})"><rect x="-14" y="-6" width="28" height="22" fill="{AQ_OCH}" {sw}/>'
            f'<path d="M-19 -4 L0 -22 L19 -4 Z" fill="{QALB}" {sw}/><rect x="-5" y="4" width="10" height="12" fill="{KULRANG}" {sw}/></g>')


def _tezlik(x, y, style=''):
    """Harakat chiziqlari (orqada): uchta qisqa gorizontal chiziq."""
    return (f'<g {style}>' + ''.join(f'<path d="M{x - l} {y + dy} H{x}" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" opacity="0.5"/>'
                                     for l, dy in ((18, -10), (26, 0), (16, 10))) + '</g>')


AQ_X = 184                       # 2–3-sahna: quti


def _aq_bola(s, x=AQ_X):
    """Qutida oʻtirgan bola (old devor ortida, ichki tub chuqurlikning oʻrtasida)."""
    return Chaqaloq(s, x + AQ_CH[0] / 2, y=YER + AQ_CH[1] / 2, k=1.2, soch='kalta')


def _aq_kes(kid, ich):
    """Qutidagi bola: quti tubidan pastdagi qismi koʻrinmaydi (choʻkkanda polga «kirib» ketmasin)."""
    return (f'<clipPath id="{kid}"><rect x="0" y="0" width="{ENI}" height="{YER - 3}"/></clipPath>'
            f'<g clip-path="url(#{kid})">{ich}</g>')


@sahna('a_quti', 1)
def a_quti_1():
    """Ona tizzada katta boʻsh qutini bolaga qarab itarib beradi — hech narsa demaydi (ogʻzi yopiq), keyin
    jim kutadi (uch nuqta). Bola yaqinlashib, qutiga moʻralaydi, qiziqadi (soʻroq belgisi) va chetidan ushlaydi."""
    s = Sahna(9)
    X0, X1 = 158, 180
    EG = 20
    ona = Ona(s, 54, k=1.04).egil(0, {0: 0, 6: EG, 30: EG, 38: 0, 100: 0}).qara(5, 5, {0: (5, 5), 36: (5, 5), 46: (6, 2), 100: (6, 2)})
    ona.kul(36, 99)
    tut = lambda X: (X - AQ_ENI / 2 + 6, YER - 26)
    q0, q1 = _yetkaz(ona, 'ong', _egik(ona, *tut(X0), EG)), _yetkaz(ona, 'ong', _egik(ona, *tut(X1), EG))
    ona.qol('ong', 'dam', {0: 'dam', 6: q0, 10: q0, 28: q1, 32: q1, 40: 'dam', 100: 'dam'}, tomon='past')
    sur = s.sur((X1 - X0, 0), {0: (0, 0), 10: (0, 0), 28: (X1 - X0, 0), 100: (X1 - X0, 0)})
    orqa, old = _aq_quti(X0)
    B0, B1 = 304, 278
    bola = Kichkintoy(s, B0, k=1.0).qara(-5, 3, {0: (-5, 2), 30: (-6, 4), 56: (-5, 7), 76: (-5, 7), 84: (-6, 3), 100: (-6, 3)})
    bola.qatlam('qosh_baland', 52, 99).kul(84, 99)
    yur = _yurish(s, bola, 38, 52, B1 - B0, qadam=3, kalit=1.0)
    chet = bola.mahalliy(X1 + AQ_ENI / 2 + AQ_CH[0] - 2 - (B1 - B0), YER - AQ_BOYI + AQ_CH[1] + 4)
    bola.qol('ch', chet, {0: 'dam', 64: 'dam', 72: chet, 100: chet})
    return s.svg(f'<g {sur}>{soya(X0 + 10, 70, 8)}{orqa}{old}</g>'
                 + soya(54, 56) + ona.chiz()
                 + kutish(s, 98, 92, 44, 80)
                 + f'<g {yur}>{soya(B0, 24)}{bola.chiz()}</g>'
                 + f'<g {s.pop(56, 98)}>{_sorov_belgi(B1 + 4, 140, 1.5, KUBIK)}</g>')


def _aq_rul(bola, a, b, marta=3, y=-60, kalit=None):
    """Bola xayoliy rulni buradi: a..b da ikki qoʻl koʻkrak oldida navbat bilan tepaga-pastga."""
    d = (b - a) / (marta * 2)
    yol = {'ch': {0: 'dam', a - 4: 'dam'}, 'ong': {0: 'dam', a - 4: 'dam'}}
    for i in range(marta * 2 + 1):
        t = round(a + d * i, 2)
        z = 1 if i % 2 == 0 else -1
        yol['ch'][t] = (-15, y + 5 * z)
        yol['ong'][t] = (15, y - 5 * z)
    for yon in ('ch', 'ong'):
        yol[yon][b + 4], yol[yon][100] = 'dam', 'dam'
        bola.qol(yon, kalit[yon] if kalit else 'dam', yol[yon])
    return bola


@sahna('a_quti', 2)
def a_quti_2():
    """Bola qutiga kirib oʻtirgan, ona chetda kuzatadi (gapirmaydi). Bola xayolida quti navbat bilan: uy (bola
    ichiga yashirinib, yana chiqadi), mashina (rulni buradi, quti titraydi), kema (quti chayqaladi)."""
    s = Sahna(12)
    ona = Ona(s, 54, k=1.0).qara(5, 4, {0: (5, 4), 30: (6, 3), 64: (6, 4), 100: (5, 4)}).kul(0, 99)
    orqa, old = _aq_quti(AQ_X)
    bola = _aq_bola(s)
    bola.qara(4, 2, {0: (4, 2), 30: (5, 1), 34: (6, 0), 64: (6, 0), 68: (-4, 2), 100: (-4, 2)}).kul(0, 99)
    rul = {'ch': (-15, -50), 'ong': (15, -50)}
    _aq_rul(bola, 38, 62, marta=3, y=-50, kalit=rul)
    # uy: 6..28 bola qutiga choʻkib yashirinadi va qaytib chiqadi
    yashir = s.sur((0, 0), {0: (0, 0), 6: (0, 0), 12: (0, 46), 20: (0, 46), 26: (0, 0), 100: (0, 0)})
    # mashina: 38..62 quti va bola titraydi; kema: 70..94 chayqaladi
    titra = {0: (0, 0), 38: (0, 0)}
    for i in range(12):
        titra[round(38 + i * 2, 2)] = (0, -1.5 if i % 2 else 0)
    titra[62], titra[100] = (0, 0), (0, 0)
    tit = s.sur((0, 0), titra, ease='linear')
    chayq = s.bur(0, {0: 0, 68: 0, 74: -4, 80: 4, 86: -4, 92: 3, 96: 0, 100: 0}, nuqta=(AQ_X + AQ_CH[0] / 2, YER))
    pufak_ich = (f'<g {s.korin((2, 32), kalit=False)}>{_uy_xayol(1.25)}</g>'
                 f'<g {s.korin((32, 66), kalit=True)}>{narsa("mashina", 0, 2, 46)}</g>'
                 f'<g {s.korin((66, 98), kalit=False)}>{_kema_belgi(1.1)}</g>')
    bx = AQ_X + AQ_CH[0] / 2
    return s.svg(soya(54, 52) + ona.chiz()
                 + f'<g {chayq}><g {tit}>{soya(AQ_X + 10, 70, 8)}{orqa}{_aq_kes("aquti2kes", f"<g {yashir}>{bola.chiz()}</g>")}{old}</g></g>'
                 + _tezlik(AQ_X - AQ_ENI / 2 - 8, YER - 30, s.mayin((38, 62), kalit=False))
                 + _oy_pufak(272, 64, 76, 64, (-42, 38), pufak_ich, s.mayin((2, 98))))


@sahna('a_quti', 3)
def a_quti_3():
    """Bola qutida «mashina haydaydi» (rulni buradi). Ona bola boshlagan oʻyinga ergashadi: u ham rul buradi
    va soʻz qoʻshadi — pufagida tez ketayotgan mashina. Bola kuladi. Qopqoqlar ochiq."""
    s = Sahna(10)
    ona = Ona(s, 60, k=1.0).qara(5, 4, {0: (5, 4), 24: (6, 3), 100: (6, 2)}).kul(0, 99).gapir(52, 76, qadam=6, kalit=False)
    orqa, old = _aq_quti(AQ_X)
    bola = _aq_bola(s)
    bola.qara(4, 1, {0: (4, 1), 40: (4, 1), 48: (-5, 2), 100: (-5, 2)}).kul(0, 99).qis(56, 90)
    rul = {'ch': (-15, -50), 'ong': (15, -50)}
    _aq_rul(bola, 4, 92, marta=8, y=-50, kalit=rul)
    o_rul = {'ch': (-16, -74), 'ong': (16, -74)}
    _aq_rul(ona, 28, 92, marta=5, y=-74, kalit=o_rul)
    titra = {0: (0, 0), 4: (0, 0)}
    for i in range(44):
        titra[round(4 + i * 2, 2)] = (0, -1.5 if i % 2 else 0)
    titra[92], titra[100] = (0, 0), (0, 0)
    tit = s.sur((0, 0), titra, ease='linear')
    gap = narsa('mashina', 6, 2, 44) + _tezlik(-18, 2)
    return s.svg(soya(60, 52) + ona.chiz()
                 + f'<g {tit}>{soya(AQ_X + 10, 70, 8)}{orqa}{bola.chiz()}{old}</g>'
                 + _tezlik(AQ_X - AQ_ENI / 2 - 8, YER - 30, s.mayin((4, 92)))
                 + pufak(98, 46, 84, 60, dum=(-14, 44), ich=gap, style=s.mayin((50, 96)))
                 + chaqna(s, [(AQ_X + 64, 150, 0.8), (AQ_X - 10, 138, 0.7)], 64, 84))
