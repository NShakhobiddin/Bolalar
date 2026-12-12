"""9–12 oylikdan boshlanadigan oʻyinlar: t_emakla, a_imo, a_yashir, a_chapak, q_nomla, a_owl.
Bu yoshda bola oʻzi oʻtiradi va emaklaydi: koʻpincha polda, onasining roʻparasida chiziladi."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y06_09 import NV_M, _navbat6, _otish, _shiqildoq


def _koz_kor(s, a=0, b=100, otish=3):
    """Qahramon sikl boshida asta paydo boʻlib, oxirida asta yoʻqoladi (joyiga qaytishi uchun)."""
    k = {0: O(0), a: O(0), a + otish: O(1), b - otish: O(1), b: O(0), 100: O(0)}
    return s.harakat(O(1), k, ease='linear')


def _belgi_yoy(x, y, r=34, style='', uzun=11):
    """Harakat belgisi: nuqtaning ikki yonida qavs kabi yoylar (bosh chayqash, qoʻl silkitish)."""
    d = ''.join(f'M{x + z * r:.1f} {y - uzun:.1f} Q{x + z * (r + 7):.1f} {y:.1f} {x + z * r:.1f} {y + uzun:.1f} '
                f'M{x + z * (r + 8):.1f} {y - uzun * 0.6:.1f} Q{x + z * (r + 12):.1f} {y:.1f} {x + z * (r + 8):.1f} {y + uzun * 0.6:.1f} '
                for z in (-1, 1))
    return (f'<g {style}><path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" opacity="0.5"/></g>')


def _chayqa(odam, oraliqlar, marta=3, qara_y=2, bur=5):
    """Bosh chayqash («yoʻq»): oraliqlarda nigoh va bosh navbat bilan chapga-oʻngga."""
    yq, yb = {0: (0, qara_y)}, {0: 0}
    for a, b in oraliqlar:
        yq[a], yb[a] = (0, qara_y), 0
        d = (b - a) / (2 * marta)
        for i in range(2 * marta):
            z = -1 if i % 2 == 0 else 1
            yq[a + d * (i + 0.5)], yb[a + d * (i + 0.5)] = (z * 4.5, qara_y), z * bur
        yq[b], yb[b] = (0, qara_y), 0
    yq[100], yb[100] = (0, qara_y), 0
    odam.qara(-4.5, qara_y, yq).bosh(-bur, yb)
    return odam


def _silkit(odam, yon, a, b, tep, och, marta=4, tomon='tashqi'):
    """Qoʻl silkitish («xayr»): a..b oraligʻida kaft tep va och nuqtalari orasida."""
    d = (b - a) / (2 * marta)
    yol = {0: 'dam', max(a - 6, 0): 'dam'}
    for i in range(2 * marta + 1):
        yol[a + d * i] = tep if i % 2 == 0 else och
    yol[min(b + 6, 100)] = 'dam'
    yol[100] = 'dam'
    odam.qol(yon, tep, yol, tomon=tomon)
    return odam


# ---------------- t_emakla: Emaklashga yoʻl ----------------

@sahna('t_emakla', 1)
def t_emakla_1():
    s = Sahna(7.6)
    ona = Ona(s, 58, k=0.95).qara(4, 3).kul(84, 98)
    TOY = (148, YER - 13)
    toy = _otish(s, ona, [(6, TOY, top(0, 0, 13))])
    ona.gapir(26, 62, qadam=9)
    bola = Chaqaloq(s, 262, YER - 2, k=1.2, holat='emaklash').qara(-4, 1, {0: (-2, 3), 10: (-2, 3), 18: (-4, 1), 100: (-4, 1)})
    bola.kul(86, 98).qis(40, 70)
    choz = (-32, -13)
    yur = emakla(s, bola, 24, 78, sikl=3, qadam=18,
                 qoshimcha={('qol', 'ong'): {82: 'dam', 88: choz, 95: choz, 99: 'dam'}})
    belgi = nuqtali(226, 226, 174, 226, strelka='bir', style=s.mayin((14, 30)))
    return s.svg(soya(58, 52) + ona.chiz() + toy + belgi + f'<g {_koz_kor(s, 0, 99)}><g {yur}>{bola.chiz()}</g></g>'
                 + gap(ona, 1, style=s.mayin((26, 64)), k=0.75) + chaqna(s, [(TOY[0] - 6, TOY[1] - 30, 0.9), (TOY[0] + 24, TOY[1] - 40, 0.7)], 86, 99))


YOST_C, YOST_W, YOST_H = 200, 37, 24


def _tepalik(X):
    d = (X - YOST_C) / YOST_W
    return YOST_H * math.cos(math.pi / 2 * d) ** 2 if abs(d) < 1 else 0


def _tepalik_svg():
    """Yostiqdan «tepalik»: ustki chizigʻi `_tepalik` bilan bir xil (bola qoʻl-tizzasi shu chiziqda)."""
    nuqtalar = [(YOST_C + YOST_W * (i / 16 - 1), YER - _tepalik(YOST_C + YOST_W * (i / 16 - 1)) - 3) for i in range(33)]
    d = f'M{YOST_C - YOST_W - 4} {YER} ' + ' '.join(f'L{x:.1f} {y:.1f}' for x, y in nuqtalar) + f' L{YOST_C + YOST_W + 4} {YER} Z'
    return (f'<path d="{d}" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            + ''.join(f'<circle cx="{YOST_C + z * 16}" cy="{YER - _tepalik(YOST_C + z * 16) + 6:.1f}" r="2.4" fill="{OQ}"/>' for z in (-1, 1)))


@sahna('t_emakla', 2)
def t_emakla_2():
    s = Sahna(9)
    ona = Ona(s, 48, k=0.88).qara(4, 1).kul(88, 99)
    tep, past = (64, -106), (68, -98)
    yol = {0: tep}
    for i in range(6):
        yol[6 + i * 8], yol[10 + i * 8] = tep, past
    yol[60], yol[100] = tep, tep
    ona.qol('ong', tep, yol)
    ona.gapir(8, 52, qadam=11)
    sh = ona.kaftda('ong', _shiqildoq(0, 0, burchak=-150), siljish=(2, -14))
    x0, y0, k = 262, YER - 1, 1.0
    a, b, sikl, qadam = 8, 84, 4, 22
    bola = Chaqaloq(s, x0, y0, k=k, holat='emaklash').qara(-4, -1).kul(88, 99)
    emakla(s, bola, a, b, sikl=sikl, qadam=qadam)
    yur, bur = {0: (0, 0)}, {0: 0}
    for i, t in enumerate(emakla_vaqt(a, b, sikl)):
        X = x0 - i * qadam / 2 * k
        bh, bk = _tepalik(X - 13 * k), _tepalik(X + 46 * k)
        yur[t] = (X - x0, -(bh + bk) / 2)
        bur[t] = math.degrees(math.atan2(bh - bk, 59 * k))
    yur[100], bur[100] = yur[b], bur[b]
    ich = s.bur(0, bur, nuqta=(x0 + 16.5 * k, y0 - 7 * k))
    return s.svg(soya(48, 48) + _tepalik_svg() + ona.chiz() + sh
                 + f'<g {_koz_kor(s, 0, 99)}><g {s.yur((0, 0), yur)}><g {ich}>{bola.chiz()}</g></g></g>'
                 + gap(ona, 1, style=s.mayin((8, 54)), k=0.7, past=-0.2)
                 + chaqna(s, [(200, 150, 0.9), (236, 170, 0.7)], 86, 99) + yurak(150, 112, 1.0, s.suz(86, 99, dy=-12, kalit=False)))


@sahna('t_emakla', 3)
def t_emakla_3():
    s = Sahna(7)
    # chapda emaklayotgan bola, oʻngda oʻtirgan holda sudralib siljiydigan bola: ikkalasi ham meʼyor
    em = Chaqaloq(s, 136, YER - 2, k=1.0, holat='emaklash').qara(-4, 1).kul(66, 99)
    choz = (-30, -12)
    yur = emakla(s, em, 8, 56, sikl=2, qadam=18, qoshimcha={('qol', 'ong'): {60: 'dam', 66: choz, 94: choz, 99: 'dam'}})
    sx, sk_ = 276, 1.0
    ot = Chaqaloq(s, sx, k=sk_).qara(-4, 1).kul(66, 99)
    # sudralish: qoʻllar yerga tiraladi, tana oldinga siljiydi (uch marta)
    sur, qol = {0: (0, 0), 8: (0, 0)}, {0: 'dam', 8: 'dam'}
    for i in range(3):
        t = 8 + i * 16
        sur[t + 6], sur[t + 14] = (-i * 12, 0), (-(i + 1) * 12, 0)
        qol[t + 4], qol[t + 8], qol[t + 14] = (28, -12), (28, -12), 'dam'
    sur[100] = sur[t + 14]
    ot_soya = soya(sx, 40)
    ot.qol('ch', (-28, -12), {p: ((-v[0], v[1]) if v != 'dam' else v) for p, v in qol.items()} | {100: 'dam'}, tomon='past')
    ot.qol('ong', (28, -12), qol | {100: 'dam'}, tomon='past')
    ot_yur = s.sur((0, 0), sur)
    oyin = top(62, YER - 14, 14) + kubik(214, YER, 24, AQL, 'uchburchak')
    yurak_ = yurak(112, 146, 1.1, s.suz(66, 99, dy=-18)) + yurak(250, 128, 1.1, s.suz(70, 99, dy=-18))
    return s.svg(oyin + f'<g {_koz_kor(s, 0, 99)}><g {yur}>{em.chiz()}</g></g>'
                 + f'<g {_koz_kor(s, 0, 99)}><g {ot_yur}>{ot_soya}{ot.chiz()}</g></g>' + yurak_
                 + chaqna(s, [(48, 214, 0.8), (214, 206, 0.8)], 64, 96, kalit=True))


# ---------------- a_imo: Imolar ----------------

def _imo(s):
    ona = Ona(s, 86, k=1.08).qara(4, 2)
    bola = Chaqaloq(s, 236, k=1.05).qara(-4, 0)
    return ona, bola, soya(86, 58) + soya(236, 44)


@sahna('a_imo', 1)
def a_imo_1():
    s = Sahna(6)
    ona, bola, fon = _imo(s)
    _silkit(ona, 'ong', 8, 70, (44, -160), (60, -148), marta=5)
    ona.gapir(10, 30, qadam=10).kul(12, 96)
    bola.qatlam('qosh_baland', (10, 60)).qatlam('ogiz_o', (14, 40)).kul(66, 96).qis(50)
    qx, qy = ona.sahnaga(52, -154)
    return s.svg(fon + ona.chiz() + bola.chiz() + _belgi_yoy(qx, qy, 18, s.mayin((8, 72)), uzun=9)
                 + gap(ona, -1, style=s.mayin((10, 32)), k=0.7))


@sahna('a_imo', 2)
def a_imo_2():
    s = Sahna(6.4)
    ona, bola, fon = _imo(s)
    _chayqa(ona, [(10, 40), (56, 86)])
    ona.gapir(12, 28, qadam=8).gapir(58, 74, qadam=8, kalit=False)
    bola.qara(-4, 0, {0: (-4, 0), 12: (-4, 0), 18: (-5, -1), 100: (-5, -1)}).qatlam('qosh_baland', (12, 90)).qis(50)
    hx, hy = ona.yuz_sahnada('koz')
    return s.svg(fon + ona.chiz() + bola.chiz() + _belgi_yoy(hx, hy - 2, 40, s.mayin((10, 42), (56, 88))))


@sahna('a_imo', 3)
def a_imo_3():
    s = Sahna(6.4)
    ona, bola, fon = _imo(s)
    _silkit(bola, 'ong', 8, 46, (24, -74), (34, -68), marta=4)
    bola.kul(8, 96).ogiz(10, 44)
    ona.qara(4, 1).qatlam('ogiz_o', (12, 40)).qatlam('qosh_baland', (12, 40)).kul(46, 98).gapir(50, 80, qadam=8)
    chapak(ona, 50, 86, marta=4, y=-84, keng=22)
    bx, by = bola.sahnaga(29, -72)
    return s.svg(fon + ona.chiz() + bola.chiz() + _belgi_yoy(bx, by, 12, s.mayin((8, 48)), uzun=7)
                 + gap(ona, 1, style=s.mayin((50, 82)), k=0.7)
                 + chaqna(s, [(200, 120, 0.9), (276, 140, 0.8)], 50, 92, kalit=True) + yurak(160, 110, 1.1, s.suz(54, 96, dy=-22)))


# ---------------- a_yashir: Qayerda yashirindi? ----------------

YA_A, YA_B = 148, 276          # roʻmollar joyi (A — ayiqcha ostida)
YA_TEG = (YA_A + 22, 212)      # bola qoʻli roʻmolni ushlaydigan joy


def _yashir(s):
    ona = Ona(s, 62, k=1.0).qara(4, 3)
    bola = Chaqaloq(s, 214, k=1.0).qara(-4, 2)
    return ona, bola, soya(62, 54) + soya(214, 42)


def _yopiq(x=YA_A, rang=QALB, style=''):
    return romol_yopiq(x, YER, eni=64, boyi=62, rang=rang, style=style)


def _ayiq(style=''):
    return ayiq(YA_A, YER, 58, style=style)


def _yop(s, ona, t0, t1, t2, kalit_qolda=True):
    """Ona roʻmolni ayiqcha ustiga yopadi: t0 da qoʻl koʻtariladi, t1 da tushiradi, t2 da qaytadi.
    Qaytaradi: (qoʻldagi roʻmol, yopiq roʻmol)."""
    tep, past = ona.mahalliy(YA_A, 170), ona.mahalliy(YA_A, 188)
    ona.qol('ong', tep if kalit_qolda else 'dam', {0: 'dam', t0: 'dam', t0 + 14: tep, t1 - 4: past, t1: past, t2: 'dam', 100: 'dam'})
    qolda = f'<g {s.korin((0, t1), kalit=kalit_qolda)}>{ona.kaftda("ong", romol_osilgan(0, 0))}</g>'
    yopiq = f'<g {s.korin((t1, 97), kalit=not kalit_qolda)}>{_yopiq(style=s.sakra(t1, dy=-3, eni=4))}</g>'
    return qolda, yopiq


def _och(s, bola, t0, t1, kalit_ochiq=True):
    """Bola roʻmolni tortib oladi: t0 da ushlaydi, t1 gacha tizzasi oldiga tortadi; roʻmol qoʻlida,
    yuzidan pastda qoladi. Qaytaradi: (yopiq roʻmol, bola qoʻlidagi roʻmol)."""
    teg = bola.mahalliy(*YA_TEG)
    tort = bola.mahalliy(192, 236)
    bola.qol('ch', tort if kalit_ochiq else 'dam', {0: 'dam', t0 - 10: 'dam', t0: teg, t1: tort, 97: tort, 100: 'dam'})
    tekis = T('translate(30px,-4px) scale(0.62,0.5)')
    st = s.harakat(T('none'), {0: T('none'), t0: T('none'), t1: tekis, 100: tekis}, nuqta=(YA_A, YER))
    yopiq = f'<g {s.korin((0, t1), kalit=not kalit_ochiq)}><g {st}>{_yopiq()}</g></g>'
    qolda = f'<g {s.korin((t1, 97), kalit=kalit_ochiq)}>{bola.kaftda("ch", romol_osilgan(0, 0, 34, 26))}</g>'
    return yopiq, qolda


@sahna('a_yashir', 1)
def a_yashir_1():
    s = Sahna(6.4)
    ona, bola, fon = _yashir(s)
    qolda, yopiq = _yop(s, ona, 6, 34, 46)
    ona.qara(4, 4).gapir(50, 72, qadam=8).kul(76, 98)
    bola.qara(-4, 3).qatlam('ogiz_o', (34, 56)).qatlam('qosh_baland', (34, 70)).qis(16, 80)
    return s.svg(fon + ona.chiz() + _ayiq() + yopiq + bola.chiz() + qolda + gap(ona, 1, style=s.mayin((50, 74), kalit=False), k=0.7))


@sahna('a_yashir', 2)
def a_yashir_2():
    s = Sahna(6.4)
    ona, bola, fon = _yashir(s)
    for yon, z in (('ch', -1), ('ong', 1)):
        och = (z * 50, -84)
        ona.qol(yon, och, {0: 'dam', 4: och, 34: och, 42: 'dam', 100: 'dam'}, tomon='past')
    ona.qatlam('qosh_baland', (4, 40)).gapir(6, 30, qadam=8).qara(3, 3)
    teg = bola.mahalliy(*YA_TEG)
    bola.qara(-4, 3).qatlam('qosh_baland', (30, 64)).kul(84, 98)
    bola.qol('ch', teg, {0: 'dam', 64: 'dam', 76: teg, 100: teg})
    return s.svg(fon + ona.chiz() + _ayiq() + _yopiq() + bola.chiz() + gap(ona, 1, style=s.mayin((6, 32)), k=0.7)
                 + kutish(s, 132, 160, 34, 64, kalit=True) + chaqna(s, [(YA_A, 178, 0.8)], 78, 96))


@sahna('a_yashir', 3)
def a_yashir_3():
    s = Sahna(6.4)
    ona, bola, fon = _yashir(s)
    yopiq, qolda = _och(s, bola, 12, 30)
    bola.qara(-4, 3).qatlam('ogiz_o', (28, 42)).kul(42, 98).ogiz(46, 80)
    ona.qara(4, 3).gapir(34, 62, qadam=8).kul(34, 98)
    chapak(ona, 66, 94, marta=3, y=-84, keng=22)
    return s.svg(fon + ona.chiz() + _ayiq(s.sakra(30, dy=-8, eni=6)) + yopiq + bola.chiz() + qolda
                 + gap(ona, 1, style=s.mayin((34, 64)), k=0.7)
                 + chaqna(s, [(YA_A - 32, 186, 0.9), (YA_A + 8, 168, 0.8)], 30, 72, kalit=True)
                 + yurak(112, 118, 1.0, s.suz(42, 92, dx=-4, dy=-20)))


@sahna('a_yashir', 4)
def a_yashir_4():
    s = Sahna(8)
    ona, bola, fon = _yashir(s)
    qolda, _ = _yop(s, ona, 0, 18, 30, kalit_qolda=False)
    ona.qara(4, 4).gapir(32, 48, qadam=8).kul(84, 98)
    # bola ikkala roʻmolga navbat bilan qaraydi, keyin ayiqcha yashiringanini ochadi
    bola.qara(-4, 3, {0: (-4, 3), 34: (-4, 3), 42: (4, 3), 52: (4, 3), 58: (-4, 3), 100: (-4, 3)})
    yopiq, bqolda = _och(s, bola, 70, 84, kalit_ochiq=False)
    bola.qatlam('qosh_baland', (34, 62)).kul(84, 98).ogiz(86, 96)
    yopiq = f'<g {s.korin((18, 97))}>{yopiq}</g>'
    return s.svg(fon + ona.chiz() + _ayiq(s.sakra(84, dy=-8, eni=5)) + yopiq + _yopiq(YA_B, rang=AQL) + bola.chiz() + qolda + bqolda
                 + gap(ona, 1, style=s.mayin((32, 50)), k=0.7) + kutish(s, 178, 138, 34, 62, kalit=True)
                 + chaqna(s, [(YA_A - 30, 186, 0.9), (YA_A + 8, 168, 0.8)], 84, 99))


def _uzat2(s, ona, bola, ich, kimdan, a, b, oldin_ona=None, oldin_bola=None, ona_dam='dam', kalit=None):
    """Narsa qoʻldan qoʻlga NV_M nuqtada (ona — oʻng qoʻl, bola — chap qoʻl). kimdan: 'ona' yoki 'bola'.
    a..b oraligʻida qoʻllar choʻziladi, oʻrtada narsa egasini almashtiradi. oldin_*: a gacha kadrlar.
    kalit: qotgan rasm — None (qoʻllar uchrashgan, narsa kimdan qoʻlida) yoki (ona kafti, bola kafti, egasi)."""
    q_ona = ona.mahalliy(NV_M[0] - 9, NV_M[1] + 6)
    q_bola = bola.mahalliy(NV_M[0] + 9, NV_M[1] + 4)
    m = (a + b) / 2
    yo = {0: ona_dam, **(oldin_ona or {}), a: ona_dam, m - 4: q_ona, m + 4: q_ona, b: 'dam', 100: ona_dam}
    yb = {0: 'dam', **(oldin_bola or {}), a: 'dam', m - 4: q_bola, m + 4: q_bola, b: 'dam', 100: 'dam'}
    k_ona, k_bola, egasi = kalit or (q_ona, q_bola, kimdan)
    ona.qol('ong', k_ona, yo, tomon='past')
    bola.qol('ch', k_bola, yb, tomon='past')
    kim2 = 'bola' if kimdan == 'ona' else 'ona'

    def qolda(kim, st):
        if kim == 'ona':
            return f'<g {st}>{ona.kaftda("ong", ich, siljish=(9, -6))}</g>'
        return f'<g {st}>{bola.kaftda("ch", ich, siljish=(-9, -6))}</g>'
    return qolda(kimdan, s.korin((0, m), kalit=egasi == kimdan)) + qolda(kim2, s.korin((m, 100), kalit=egasi == kim2))


def _navbat_chiz(ona, bola, fon, orada=''):
    return fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + orada + ona.qol_svg('ong') + bola.qol_svg('ch')


# ---------------- a_chapak: Xayr-xayr va chapak ----------------

@sahna('a_chapak', 1)
def a_chapak_1():
    s = Sahna(7.6)
    ona, bola = tizzada(s, x=100, k=1.16, bk=0.72)
    ona.qara(4, 1).kul(10, 96).gapir(12, 30, qadam=9)
    bola.qara(4, 0).kul(16, 96)
    _silkit(ona, 'ong', 10, 84, (46, -160), (60, -148), marta=6)
    _silkit(bola, 'ong', 14, 84, (24, -74), (34, -68), marta=6)
    ota = Ota(s, 264, k=0.8).qara(-4, 2).kul(6, 96)
    _silkit(ota, 'ch', 6, 84, (-46, -150), (-60, -140), marta=6)
    # ota eshik tomon yuradi: oyoqlar navbat bilan qadam tashlaydi
    for yon, z in (('ch', 1), ('ong', -1)):
        k = {0: 0, 50: 0}
        for i in range(5):
            k[52 + i * 7] = z * 9 if i % 2 == 0 else -z * 9
        k[88], k[100] = 0, 0
        ota.qism(f'oyoq_{yon}', s.bur(0, k, nuqta=(z * -11, -112)))
    ket = s.sur((0, 0), {0: (0, 0), 50: (0, 0), 88: (96, 0), 100: (96, 0)})
    kor = s.harakat(O(1), {0: O(0), 4: O(1), 74: O(1), 88: O(0), 100: O(0)}, ease='linear')
    qx, qy = ona.sahnaga(53, -154)
    return s.svg(soya(100, 62) + ona.chiz(quchoq=bola.chiz()) + f'<g {kor}><g {ket}>{soya(264, 34)}{ota.chiz()}</g></g>'
                 + _belgi_yoy(qx, qy, 17, s.mayin((10, 86)), uzun=8) + yurak(190, 178, 1.0, s.suz(20, 70, dy=-20)))


def _qoshiq(s):
    ona = Ona(s, 92, k=1.08).qara(4, 2)
    bola = Chaqaloq(s, 240, k=1.05).qara(-4, 0)
    return ona, bola, soya(92, 58) + soya(240, 44)


@sahna('a_chapak', 2)
def a_chapak_2():
    s = Sahna(6.4)
    ona, bola, fon = _qoshiq(s)
    chapak(ona, 8, 84, marta=6, y=-84, keng=24)
    ona.gapir(8, 84, qadam=6.3).kul(8, 90)
    bola.qatlam('ogiz_o', (10, 34)).qatlam('qosh_baland', (10, 40)).kul(44, 96).qis(70)
    bola.qism('butun', s.sakra(46, 58, 70, 82, dy=-4, eni=5))
    notalar = (nota(150, 96, 1.1, s.suz(10, 50, dx=10, dy=-26), rang=QUYOSH) + nota(132, 70, 1.0, s.suz(30, 70, dx=8, dy=-24, kalit=False), juft=True)
               + nota(160, 84, 1.0, s.suz(52, 92, dx=12, dy=-24, kalit=False)))
    return s.svg(fon + ona.chiz() + bola.chiz() + notalar)


@sahna('a_chapak', 3)
def a_chapak_3():
    s = Sahna(6.4)
    ona, bola, fon = _qoshiq(s)
    chapak(bola, 8, 54, marta=4, y=-46, keng=20, kalit_birga=True)
    bola.kul(8, 98).ogiz(10, 54)
    ona.qatlam('ogiz_o', (12, 40)).qatlam('qosh_baland', (12, 40)).kul(46, 98).gapir(52, 82, qadam=8)
    for yon, z in (('ch', -1), ('ong', 1)):
        tep = (z * 44, -158)
        ona.qol(yon, 'dam', {0: 'dam', 46: 'dam', 54: tep, 84: tep, 92: 'dam', 100: 'dam'})
    return s.svg(fon + ona.chiz() + bola.chiz() + gap(ona, 1, style=s.mayin((52, 84), kalit=False), k=0.7)
                 + chaqna(s, [(208, 130, 0.9), (282, 150, 0.8), (240, 112, 0.7)], 10, 56, kalit=True)
                 + yurak(176, 128, 1.1, s.suz(56, 96, dy=-22, kalit=False)) + yurak(160, 74, 0.9, s.suz(62, 99, dy=-20, kalit=False)))


@sahna('a_chapak', 4)
def a_chapak_4():
    s = Sahna(7.6)
    ona, bola, fon = _navbat6(s)
    toy = _uzat2(s, ona, bola, _shiqildoq(0, 0, burchak=-20), 'bola', 46, 92)
    _chayqa(ona, [(6, 36)])
    ona.gapir(8, 22, qadam=7).gapir(46, 58, qadam=6).kul(74, 98)
    bola.qara(-3, 0).qatlam('qosh_baland', (8, 40)).kul(72, 98)
    hx, hy = ona.yuz_sahnada('koz')
    return s.svg(_navbat_chiz(ona, bola, fon, toy) + _belgi_yoy(hx, hy - 2, 40, s.mayin((6, 38), kalit=False))
                 + gap(ona, 1, style=s.mayin((46, 60)), k=0.7) + yurak(150, 110, 1.0, s.suz(70, 98, dy=-20, kalit=False)))


# ---------------- q_nomla: Hissiyotni nomla ----------------

def _nomla(s):
    ona, bola = tizzada(s, x=108, k=1.22, bk=0.72)
    return ona, bola


def _nomla_pufak(ich, style=''):
    return pufak(220, 70, 86, 66, dum=(-58, 46), ich=ich, style=style)


@sahna('q_nomla', 1)
def q_nomla_1():
    s = Sahna(8)
    ona, bola = _nomla(s)
    ona.qara(1, 4).qatlam('qosh_baland', (0, 48)).gapir(12, 40, qadam=9).kul(54, 98, kalit=False).gapir(58, 86, qadam=9, kalit=False)
    ona.egil(0, {0: 0, 8: -3, 18: 3, 28: -3, 38: 3, 48: 0, 100: 0})
    bola.qatlam('qosh_xafa', (0, 48)).qatlam('ogiz_xafa', (0, 48)).kul(54, 98, kalit=False).ogiz(56, 90, kalit=False)
    bx, by = ichki(ona, bola, 'tepa')
    bez = (bezovta(bx + 26, by + 22, 0.9, s.korin((4, 46))) + bezovta(bx - 26, by + 22, 0.9, s.korin((4, 46)), yon=-1))
    xafa = _nomla_pufak(yuz_rasm(0, 0, 44, fon=QUYOSH, ifoda='xafa'), s.mayin((10, 46)))
    kulgi = _nomla_pufak(yuz_rasm(0, 0, 44, fon=QUYOSH), s.mayin((56, 94), kalit=False))
    return s.svg(tizzada_chiz(ona, bola) + bez + xafa + kulgi + chaqna(s, [(bx + 30, by + 6, 0.8)], 56, 80))


@sahna('q_nomla', 2)
def q_nomla_2():
    s = Sahna(7)
    ona, bola = _nomla(s)
    mx = 286
    bola.qara(4, 2).qatlam('ogiz_o', (40, 56)).kul(60, 96)
    choz = (36, -54)
    bola.qol('ong', choz, {0: 'dam', 8: 'dam', 18: choz, 70: choz, 80: 'dam', 100: 'dam'})
    ona.qara(4, 2, {0: (4, 2), 60: (4, 2), 66: (1, 4), 100: (1, 4)}).gapir(18, 78, qadam=9).kul(66, 98)
    ich = mushuk(s, 0, 24, 0.52, dum=False)
    return s.svg(tizzada_chiz(ona, bola) + soya(mx, 22, 6) + mushuk(s, mx, YER, 0.7, miyov=(40, 56))
                 + ovoz(mx + 18, YER - 46, 1, s.mayin((40, 58), kalit=False), k=0.55)
                 + _nomla_pufak(ich, s.mayin((18, 82))) + chaqna(s, [(mx - 22, YER - 66, 0.7)], 10, 30))


@sahna('q_nomla', 3)
def q_nomla_3():
    s = Sahna(6.6)
    ona, bola, fon = _imo(s)
    kokrak = (6, -80)
    ona.qol('ong', kokrak, {0: 'dam', 6: kokrak, 80: kokrak, 90: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(1, 3).kul(8, 96).gapir(12, 62, qadam=9)
    bola.qara(-4, -1).kul(40, 96).qis(24)
    kx, ky = ona.sahnaga(*kokrak)
    return s.svg(fon + ona.chiz() + bola.chiz() + pufak(186, 66, 86, 66, dum=(-48, 50), ich=yuz_rasm(0, 0, 44, fon=MUHIT), style=s.mayin((12, 66)))
                 + yurak(kx + 30, ky - 4, 1.1, s.suz(30, 80, dx=16, dy=-30)) + yurak(kx + 24, ky + 6, 0.9, s.suz(56, 99, dx=20, dy=-26, kalit=False)))


# ---------------- a_owl: Kut va tingla ----------------

OWL_TEP = (66, -110)          # ona oʻyinchoqni koʻrsatib turgan kaft (ona ichida)


def _mashina(o=44):
    return narsa('mashina', 0, 0, o)


@sahna('a_owl', 1)
def a_owl_1():
    s = Sahna(8)
    ona, bola, fon = _navbat6(s)
    ona.qol('ong', OWL_TEP, {0: 'dam', 6: OWL_TEP, 94: OWL_TEP, 100: 'dam'})
    ona.qara(4, 1).qis(30, 70)
    bola.qara(-3, -2).qatlam('qosh_baland', (24, 76)).qatlam('ogiz_o', (76, 96)).qis(50)
    mash = ona.kaftda('ong', _mashina(), siljish=(0, -14))
    qum = narsa('qum-soat', 196, 70, 36, style=s.harakat(T('none'), {0: T('none'), 46: T('none'), 54: T('rotate(180deg)'), 100: T('rotate(180deg)')}))
    dots = kutish(s, 120, 84, 8, 36) + kutish(s, 120, 84, 40, 68, kalit=True) + kutish(s, 120, 84, 72, 96)
    return s.svg(_navbat_chiz(ona, bola, fon, mash) + qum + dots)


@sahna('a_owl', 2)
def a_owl_2():
    s = Sahna(7.6)
    ona, bola, fon = _navbat6(s)
    kor = bola.mahalliy(150, 140)
    import math as m_
    yx, yy = bola.yelka('ch')
    d = m_.hypot(kor[0] - yx, kor[1] - yy)
    kor = (yx + (kor[0] - yx) / d * 30, yy + (kor[1] - yy) / d * 30)
    toy = _uzat2(s, ona, bola, _mashina(40), 'ona', 40, 84, oldin_ona={4: OWL_TEP, 36: OWL_TEP}, oldin_bola={8: 'dam', 14: kor, 32: kor},
                 ona_dam=OWL_TEP, kalit=(OWL_TEP, kor, 'ona'))
    bola.qara(-3, -2).gapir(14, 32, qadam=6).kul(70, 98)
    ona.qara(4, 1).gapir(34, 56, qadam=7, kalit=False).kul(34, 98)
    return s.svg(_navbat_chiz(ona, bola, fon, toy) + gap(bola, -1, style=s.mayin((14, 34)), k=0.6)
                 + gap(ona, 1, style=s.mayin((34, 58), kalit=False), k=0.7) + chaqna(s, [(206, 120, 0.8)], 66, 90))


@sahna('a_owl', 3)
def a_owl_3():
    s = Sahna(7.6)
    ona, bola, fon = _navbat6(s)
    ush = (-12, -26)
    bola.qol('ch', ush, tomon='past').qara(-2, -2).gapir(8, 32, qadam=8).kul(40, 98)
    ona.qara(4, 1).gapir(48, 80, qadam=8).kul(46, 98)
    mash = bola.kaftda('ch', _mashina(36), siljish=(-2, -10))
    b_puf = pufak(276, 92, 62, 48, dum=(-26, 44), ich=_mashina(32), style=s.mayin((6, 40), kalit=True))
    o_puf = pufak(158, 60, 96, 66, dum=(-40, 46), ich=_mashina(60), style=s.mayin((46, 92), kalit=True))
    return s.svg(fon + ona.chiz() + bola.chiz() + mash + b_puf + o_puf + chaqna(s, [(206, 30, 0.8)], 50, 80))
