"""9-guruh: tadqiqotdan qoʻshilgan 0–3 oylikdan boshlanadigan oʻyinlar: t_kokrak, t_ikki_tomon,
t_akaopa, t_soya, t_erkin, q_silash, a_kuzat, q_qoshiq, q_erkalama."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y24_36 import _quyosh, _ot
from .y48_60 import _qush, _qanot_qoq


# ---------------- umumiy ----------------

class _Chaq(Chaqaloq):
    """Chaqaloq qoʻshimchalari. ensa=True: orqadan koʻringanda boshini koʻtarsa, boʻyni koʻrinadi
    (bosh ortida, tana ustida turadi). shlyapa: 'old' — boshida shlyapa (oldidan),
    'tepa' — chalqancha yotgan bola tepadan: shlyapa chetlari yuz atrofida halqa boʻlib koʻrinadi."""

    def __init__(self, *a, ensa=False, shlyapa=None, shlyapa_st='', **kw):
        super().__init__(*a, **kw)
        self.ensa, self.shlyapa, self.shlyapa_st = ensa, shlyapa, shlyapa_st

    def _bosh_shakl(self, orqa='', old=''):
        sw = KONTUR / self.sk
        cx, cy, rx, ry = self.BOSH
        g = (lambda v: f'<g {self.shlyapa_st}>{v}</g>') if self.shlyapa_st else (lambda v: v)
        if self.shlyapa == 'old':
            old += g(_shlyapa(cx, cy - ry * 0.5, rx, sw))
        elif self.shlyapa == 'tepa':
            orqa = g(f'<ellipse cx="{cx}" cy="{cy - 4}" rx="{rx + 13}" ry="{ry + 14}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
                     f'<ellipse cx="{cx}" cy="{cy - 4}" rx="{rx + 6}" ry="{ry + 7}" fill="none" stroke="{AQL}" stroke-width="{4 / self.sk:.2f}" opacity="0.8"/>') + orqa
        boyin = ''
        if self.ensa:
            by = self.BOYIN[1]
            boyin = (f'<path d="M-7.5 {cy + 12} V{by - 1.5} Q0 {by - 2.5} 7.5 {by - 1.5} V{cy + 12} Z" fill="{TERI}"/>'
                     f'<path d="M-7.5 {cy + 12} V{by - 1.5} M7.5 {cy + 12} V{by - 1.5}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
        return boyin + super()._bosh_shakl(orqa, old)


def _shlyapa(cx, y, rx, sw):
    """Quyoshdan shlyapa (oldidan): keng chetli, oq, koʻk lentali. y — chetining oʻrtasi."""
    return (f'<path d="M{cx - rx * 0.78:.1f} {y} Q{cx - rx * 0.8:.1f} {y - rx * 0.86:.1f} {cx} {y - rx * 0.88:.1f} '
            f'Q{cx + rx * 0.8:.1f} {y - rx * 0.86:.1f} {cx + rx * 0.78:.1f} {y} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M{cx - rx * 0.79:.1f} {y - 5} Q{cx} {y - 9} {cx + rx * 0.79:.1f} {y - 5} L{cx + rx * 0.78:.1f} {y} Q{cx} {y - 4} {cx - rx * 0.78:.1f} {y} Z" '
            f'fill="{AQL}" stroke="{SIYOH}" stroke-width="{sw * 0.8:.2f}" stroke-linejoin="round"/>'
            f'<ellipse cx="{cx}" cy="{y + 1}" rx="{rx * 1.32:.1f}" ry="{rx * 0.24:.1f}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>')


def _kafti(s, kalit, kadrlar, ich):
    """Kadr chetidan kirgan qoʻl (bilak) va kaftidagi narsa. kalit/kadrlar: (x, y, burchak);
    burchak 0 — qoʻl pastdan, 180 — tepadan. `ich` kaft koordinatasida, narsa qoʻldan uzoqlashadigan
    tomonga (yuqoriga) qarab chiziladi."""
    f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px) rotate({v[2]:.1f}deg)')
    st = s.harakat(f(kalit), {p: f(v) for p, v in kadrlar.items()} if kadrlar else None, nuqta=(0, 0), ease='linear')
    return f'<g {st}>{ich}{bilak(0, 0, 0, 1.25)}</g>'


def _yol(boshi, oxiri, oraliqlar, nuqta, qadam=2):
    """Silliq harakat kadrlari: oraliqlar — [(a, b, u0, u1)]: a..b foizda u u0 dan u1 ga oʻtadi
    (oraliqlar orasida joyida turadi); nuqta(u) — (x, y, ...) qiymat. Qaytaradi: {foiz: qiymat}."""
    k = {0: nuqta(boshi)}
    u = boshi
    for a, b, u0, u1 in oraliqlar:
        k[a] = nuqta(u0)
        t = a + qadam
        while t < b - 0.01:
            k[round(t, 2)] = nuqta(u0 + (u1 - u0) * silliq((t - a) / (b - a)))
            t += qadam
        k[b] = nuqta(u1)
        u = u1
    k[100] = nuqta(oxiri if oxiri is not None else u)
    return k


# ---------------- t_kokrak: Koʻkrakda yotish ----------------

def _suyanchiq(cx=165):
    """Katta suyanchiq yostiq: ona unga yarim suyanib yotibdi."""
    return (f'<path d="M{cx - 92} {YER} Q{cx - 96} 150 {cx - 82} 116 Q{cx - 70} 92 {cx} 90 Q{cx + 70} 92 {cx + 82} 116 '
            f'Q{cx + 96} 150 {cx + 92} {YER} Z" fill="{JAMIYAT_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="M{cx - 66} 116 Q{cx} 100 {cx + 66} 116" fill="none" stroke="{OQ}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'
            f'<path d="M{cx - 80} 200 Q{cx - 84} 160 {cx - 74} 132 M{cx + 80} 200 Q{cx + 84} 160 {cx + 74} 132" fill="none" stroke="{SIYOH}" stroke-width="1.9" stroke-linecap="round" opacity="0.35"/>')


def _kokrak9(s):
    """Ona suyanchiqqa suyanib oʻtiribdi, kombinezondagi chaqaloq koʻkragida yuzma-yuz (orqadan koʻrinadi)."""
    ona = Ona(s, 165, k=1.3).qara(0, 3)
    bola = _Chaq(s, 0, -7, k=0.76, holat='tik', orqadan=True, tashqi_k=1.3, ensa=True)
    bola.qol('ch', (-21, -74), tomon='tashqi').qol('ong', (21, -74), tomon='tashqi')
    bola.oyoq('ch', (-21, -17), tomon='tashqi').oyoq('ong', (21, -17), tomon='tashqi')
    ona.qol('ch', (4, -27))
    return ona, bola


def _kokrak_chiz(ona, bola, bola_st='', ustida=''):
    ich = f'<g {bola_st}>{bola.chiz()}</g>' if bola_st else bola.chiz()
    return _suyanchiq() + soya(165, 72) + ona.chiz(quchoq=ich, orqa_qol=('ch',)) + ustida


def _bosh_kot(s, bola, kadrlar, kalit):
    """Orqadan koʻringan bosh: (koʻtarilish px, ogʻish daraja)."""
    f = lambda v: T(f'translate(0px,{-v[0]:.1f}px) rotate({v[1]:.1f}deg)')
    bola.qism('bosh', s.harakat(f(kalit), {p: f(v) for p, v in kadrlar.items()}, nuqta=bola.BOYIN))
    return bola


@sahna('t_kokrak', 1)
def t_kokrak_1():
    """Ona suyanchiqqa yarim suyanadi va chaqaloqni tizzasidan koʻkragiga yuzma-yuz yotqizadi; kuladi, yurak."""
    s = Sahna(5.2)
    ona, bola = _kokrak9(s)
    past = 16
    sur = s.sur((0, 0), {0: (0, past), 10: (0, past), 38: (0, 0), 100: (0, 0)})
    ona.qol('ch', (4, -27), {0: (4, -27 + past), 10: (4, -27 + past), 38: (4, -27), 100: (4, -27)})
    ona.qol('ong', (-6, -56), {0: (-4, -56 + past), 10: (-4, -56 + past), 38: (-6, -56), 54: (-6, -56), 66: (-6, -48), 78: (-6, -58), 90: (-6, -50), 100: (-6, -56)})
    ona.qara(0, 3).kul(42, 100).qis(20)
    _bosh_kot(s, bola, {0: (0, 0), 30: (0, 0), 44: (0, 10), 100: (0, 10)}, (0, 10))
    yu = yurak(240, 92, 1.1, s.suz(46, 96, dx=8, dy=-22)) + yurak(258, 124, 0.8, s.suz(60, 100, dx=6, dy=-18, kalit=False))
    return s.svg(_kokrak_chiz(ona, bola, sur, yu))


@sahna('t_kokrak', 2)
def t_kokrak_2():
    """Ona gaplashadi, qoshini koʻtaradi, «o» qiladi; chaqaloq uni koʻrish uchun boshini koʻtaradi — ona kuladi."""
    s = Sahna(5.6)
    ona, bola = _kokrak9(s)
    ona.qol('ong', (-6, -52))
    ona.qara(0, 3).gapir(4, 34, qadam=8).qatlam('qosh_baland', (4, 48)).qatlam('ogiz_o', (36, 48), kalit=False).kul(52, 96)
    kot = (8, 0)
    _bosh_kot(s, bola, {0: (0, 10), 30: (0, 10), 46: kot, 82: kot, 94: (0, 10), 100: (0, 10)}, kot)
    # qoʻllar bilan koʻkrakka tiraladi
    for yon, z in (('ch', -1), ('ong', 1)):
        d, t = (z * 21, -74), (z * 19, -66)
        bola.qol(yon, t, {0: d, 30: d, 46: t, 82: t, 94: d, 100: d}, tomon='tashqi')
    gp = gap(ona, 1, style=s.mayin((4, 36)))
    bx, by = ona.sahnaga(0, -7 - 95 * 0.76)
    return s.svg(_kokrak_chiz(ona, bola, ustida=gp + chaqna(s, [(bx - 40, by - 6, 0.8), (bx + 42, by + 2, 0.7)], 48, 82, kalit=True)))


@sahna('t_kokrak', 3)
def t_kokrak_3():
    """Chaqaloq bir yonogʻida yotibdi; ona qoʻli bilan yordam beradi — boshini koʻtarib, ikkinchi yonogʻiga
    oʻgiradi. Soatda 3 daqiqa, keyin yana 2 daqiqa toʻladi (3–5 daqiqa)."""
    s = Sahna(6.4)
    ona, bola = _kokrak9(s)
    _bosh_kot(s, bola, {0: (0, 10), 34: (0, 10), 42: (5, 0), 50: (0, -10), 86: (0, -10), 92: (5, 0), 98: (0, 10), 100: (0, 10)}, (0, -10))
    yon = (-4, -66)
    ona.qol('ong', (-6, -52), {0: (-6, -52), 28: (-6, -52), 36: yon, 52: yon, 60: (-6, -52), 80: (-6, -52), 86: yon, 98: yon, 100: (-6, -52)})
    ona.qara(0, 3).kul(54, 80).qis(20, 70)
    soat = soat_bolak(s, 272, 64, r=30, bolaklar=(3, 2), oraliq=(10, 52))
    return s.svg(_kokrak_chiz(ona, bola, ustida=soat))


# ---------------- t_ikki_tomon: Ikki tomonga qara ----------------
# Tepadan: chaqaloq chalqancha; ona qoʻli shaqildoqni boshi atrofida yoy boʻylab olib boradi.

IT_M = (165, 98)          # yoy markazi (bosh ustida)
IT_R = (106, 74)


def _it_nuqta(u, shoshma=0.0):
    """u=0 — chap yon, 0,5 — tepada, 1 — oʻng yon. Qaytaradi: (x, y, qoʻl burchagi)."""
    a = math.pi * (1 + u)
    return (IT_M[0] + IT_R[0] * math.cos(a), IT_M[1] + IT_R[1] * math.sin(a), 150 + 60 * u + shoshma)


def _shaq_qolda():
    """Kaft koordinatasida: shaqildoq dastasi kaftda, boshi qoʻldan uzoqda."""
    return narsa('shiqildoq', 0, -7.6, 54, burchak=-32)


def _it_nigoh(u):
    return (-5 + 10 * u, -2.5 * math.sin(math.pi * u))


def _it_yoy(oqim=1):
    """Nuqtali yoy: shaqildoq yoʻli. oqim=1 — chapdan oʻngga, -1 — oʻngdan chapga."""
    cx, cy = IT_M[0], IT_M[1] + 14
    rx, ry = IT_R[0] - 30, IT_R[1] - 24
    a = (cx - rx, cy) if oqim > 0 else (cx + rx, cy)
    b = (cx + rx, cy) if oqim > 0 else (cx - rx, cy)
    sweep = 1 if oqim > 0 else 0
    z = 1 if oqim > 0 else -1
    uch = f'M{b[0] - z * 9:.1f} {b[1] - 5:.1f} L{b[0]:.1f} {b[1] + 2:.1f} L{b[0] + z * 4:.1f} {b[1] - 9:.1f}'
    return (f'<g opacity="0.45" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            f'<path d="M{a[0]:.1f} {a[1]:.1f} A{rx} {ry} 0 0 {sweep} {b[0]:.1f} {b[1]:.1f}" stroke-dasharray="2 7"/><path d="{uch}"/></g>')


@sahna('t_ikki_tomon', 1)
def t_ikki_tomon_1():
    """Qoʻl shaqildoqni chaqaloqning chap yonida koʻrsatadi va silkitadi; chaqaloq oʻsha tomonga qaraydi."""
    s = Sahna(5.2)
    bola, fon = yaqin(s)
    chap = _it_nuqta(0)
    chet = (-40, -20, 150)
    silk = lambda d: (chap[0], chap[1], chap[2] + d)
    qol = {0: chet, 6: chet, 22: chap, 28: chap, 32: silk(-12), 36: silk(10), 40: silk(-12), 44: silk(10), 48: chap,
           62: chap, 66: silk(-12), 70: silk(10), 74: chap, 88: chap, 98: chet, 100: chet}
    bola.qara(-5, 0, {0: (0, 0), 30: (0, 0), 38: (-5, 0), 90: (-5, 0), 98: (0, 0), 100: (0, 0)}).kul(44, 88).qis(16, 56)
    bola.bosh(-5, {0: 0, 30: 0, 38: -5, 90: -5, 98: 0, 100: 0})
    return s.svg(fon + bola.chiz() + _kafti(s, chap, qol, _shaq_qolda())
                 + chaqna(s, [(chap[0] + 28, chap[1] + 40, 0.8), (chap[0] - 8, chap[1] + 52, 0.6)], 30, 50, kalit=True))


def _it_supur(s, oqim, boshi, oxiri, chiqish=False):
    """Shaqildoq bir yondan ikkinchisiga sekin oʻtadi; chaqaloq boshini burib kuzatadi."""
    u0, u1 = (0, 1) if oqim > 0 else (1, 0)
    bola, fon = yaqin(s)
    chet0 = (-40, -20, 150) if oqim > 0 else (370, -20, 210)
    chet1 = (370, -20, 210) if oqim > 0 else (-40, -20, 150)
    yol = _yol(u0, u1, [(boshi, oxiri, u0, u1)], _it_nuqta)
    yol = {p: v for p, v in yol.items() if p > 18}
    yol.update({0: chet0, 4: chet0, 18: _it_nuqta(u0)})
    if chiqish:
        yol = {p: v for p, v in yol.items() if p <= oxiri}
        yol.update({oxiri + 6: _it_nuqta(u1), 96: chet1, 100: chet1})
    else:
        yol = {p: v for p, v in yol.items() if p <= oxiri}
        yol.update({90: _it_nuqta(u1), 98: chet0, 100: chet0})
    nigoh = _yol(u0, u1, [(boshi, oxiri, u0, u1)], _it_nigoh, qadam=4)
    nigoh.update({0: (0, 0), 10: (0, 0), 20: _it_nigoh(u0)})
    nigoh = {p: v for p, v in nigoh.items() if p <= oxiri or p >= 100}
    nigoh.update({oxiri + 8: _it_nigoh(u1), 94: _it_nigoh(u1), 100: (0, 0)})
    kalit = _it_nigoh(u0)
    bola.qara(*kalit, dict(sorted(nigoh.items()))).qis(12, 88).kul(oxiri + 4, 94)
    burish = {p: -5 + 10 * ((v[0] + 5) / 10) for p, v in nigoh.items()}
    bola.bosh(burish[20], dict(sorted(burish.items())))
    return bola, fon, _kafti(s, _it_nuqta(u0), dict(sorted(yol.items())), _shaq_qolda())


@sahna('t_ikki_tomon', 2)
def t_ikki_tomon_2():
    """Shaqildoq chapdan tepa orqali oʻngga sekin oʻtadi; chaqaloq boshini burib kuzatadi."""
    s = Sahna(6.4)
    bola, fon, qol = _it_supur(s, 1, 26, 76)
    return s.svg(fon + _it_yoy(1) + bola.chiz() + qol + chaqna(s, [(250, 150, 0.8)], 78, 94))


@sahna('t_ikki_tomon', 3)
def t_ikki_tomon_3():
    """Keyingi safar: shaqildoq oʻng yondan boshlanadi, chapga oʻtadi; oxirida qoʻl uni olib ketadi (beshikda qolmaydi)."""
    s = Sahna(6.4)
    bola, fon, qol = _it_supur(s, -1, 26, 72, chiqish=True)
    return s.svg(fon + _it_yoy(-1) + bola.chiz() + qol + chaqna(s, [(80, 150, 0.8)], 74, 90))


# ---------------- t_akaopa: Aka-opa bilan qorin oʻyini ----------------

class _OpaQorinda(Qiz):
    """Opasi qorni bilan yotibdi (oldidan): orqada tana doʻngligi, oldinda bosh va tirsaklar
    (`Ona._qorinda` kabi). Oyoqlari tana ortida, koʻrinmaydi."""

    def __init__(self, sahna, x, y=YER, k=1.0, **kw):
        super().__init__(sahna, x, y, k, **kw)
        self.libos = JAMIYAT
        self.dy = 80
        self.YELKA = (23, -100)
        self.L1, self.L2 = 13, 17
        self._dam_nuqta = ((15, -86), 'tashqi')

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        sw = KONTUR / self.sk
        tana = (f'<path d="M-46 0 Q-52 -30 -24 -38 Q0 -44 24 -38 Q52 -30 46 0 Z" fill="{self.libos}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                f'<path d="M-34 -10 Q0 -2 34 -10" fill="none" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>')
        orqa, old = self._sochlar()
        return (f'<g {g("butun")}>{tana}<g transform="translate(0 {self.dy})"><g {g("tana")}>'
                f'{self._bosh_shakl(orqa, old)}{qollar}</g></g></g>')


AO_ONA, AO_OPA, AO_BOLA, AO_TOSHAK = 46, 140, 248, (208, 236)


def _akaopa(s):
    ona = Ona(s, AO_ONA, k=0.82).qara(4, 3)
    opa = _OpaQorinda(s, AO_OPA, YER - 9, k=1.14).qara(4, 1)
    bola = Chaqaloq(s, AO_BOLA, YER - 9, k=1.02, holat='qorinda').qara(-4, 0)
    return ona, opa, bola


def _akaopa_chiz(ona, opa, bola, orada='', ustida=''):
    return soya(ona.x, 46) + toshak(AO_TOSHAK[0], AO_TOSHAK[1]) + ona.chiz() + opa.chiz() + orada + bola.chiz() + ustida


@sahna('t_akaopa', 1)
def t_akaopa_1():
    """Ona chaqaloqni toʻshakka qorni bilan yotqizadi (qoʻllari bilan tushiradi); opasi yonida chapak chalib kutadi."""
    s = Sahna(5.4)
    ona = Ona(s, 100, k=1.08).qara(4, 3)
    bola = Chaqaloq(s, 190, YER - 9, k=1.15, holat='qorinda').qara(-3, 0)
    opa = Qiz(s, 298, k=0.74).qara(-3, 3)
    opa.libos = JAMIYAT
    tep = 26
    bola.qism('butun', s.sur((0, 0), {0: (0, -tep), 10: (0, -tep), 40: (0, 0), 100: (0, 0)}))
    eg = 26
    ona.egil(eg, {0: eg, 48: eg, 62: 0, 100: 0})
    orqa = bola.sahnaga(-24, -18)
    ona._egil = eg
    tepa = (orqa[0], orqa[1] - tep * bola.k)
    ona.qol('ong', orqa, {0: tepa, 10: tepa, 40: orqa, 48: orqa, 62: 'dam', 100: 'dam'}, tomon='past', sahnada=True)
    ona._egil = 0
    ona.kul(64, 100).qis(84)
    bola.bosh(0, {0: 4, 60: 4, 74: -4, 100: -4}).kul(76, 98).qis(30)
    chapak(opa, 66, 94, marta=3, y=-72, keng=14)
    opa.kul(68, 96)
    return s.svg(soya(100, 58) + soya(298, 26, 6) + toshak(210, 170) + opa.chiz() + ona.chiz(qolsiz=('ong',)) + bola.chiz() + ona.qol_svg('ong'))


@sahna('t_akaopa', 2)
def t_akaopa_2():
    """Opasi chaqaloq bilan yuzma-yuz qorni bilan yotib qoʻshiq aytadi (notalar); chaqaloq boshini koʻtarib
    tinglaydi; ona yonida oʻtirib kuzatadi."""
    s = Sahna(5.6)
    ona, opa, bola = _akaopa(s)
    ona.kul(34, 62).qis(14, 84)
    opa.gapir(4, 90, qadam=11).kul(4, 96).qis(60)
    opa.bosh(0, {0: -4, 25: 4, 50: -4, 75: 4, 100: -4})
    bola.bosh(0, {0: 4, 20: -3, 80: -3, 100: 4}).kul(40, 96).ogiz(56, 70).qis(30)
    notalar = (nota(190, 150, 1.1, s.suz(4, 50, dx=10, dy=-30)) + nota(176, 128, 1.0, s.suz(30, 76, dx=8, dy=-28, kalit=False), rang=QUYOSH, juft=True)
               + nota(196, 160, 1.0, s.suz(56, 100, dx=10, dy=-26, kalit=False), rang=YURAKCHA))
    return s.svg(_akaopa_chiz(ona, opa, bola, ustida=notalar))


@sahna('t_akaopa', 3)
def t_akaopa_3():
    """Opasi katta ayiqchani koʻrsatib qimirlatadi (qoʻlidan bermaydi); chaqaloq qaraydi va kuladi. Ona yonida
    oʻtirib kuzatadi: nigoh chizigʻi, yurak."""
    s = Sahna(5.6)
    ona, opa, bola = _akaopa(s)
    q, q2 = (46, -110), (47, -117)
    opa.qol('ong', q, {0: 'dam', 8: 'dam', 20: q, 34: q2, 48: q, 62: q2, 76: q, 88: 'dam', 100: 'dam'}, tomon='past')
    ayiq = opa.kaftda('ong', narsa('ayiqcha', 4, -18, 50), siljish=(0, 0))
    opa.kul(20, 90).ogiz(30, 70)
    bola.bosh(0, {0: 4, 20: -3, 86: -3, 100: 4}).qara(-3, -2, {0: (-4, 0), 20: (-3, -2), 86: (-3, -2), 100: (-4, 0)}).kul(36, 90).ogiz(40, 80)
    ona.qara(4, 4).kul(30, 70).qis(16, 86)
    ox, oy = ona.yuz_sahnada('koz')
    nigoh = nuqtali(ox + 24, oy + 10, AO_OPA - 38, YER - 76, 'bir', s.mayin((6, 96)))
    return s.svg(_akaopa_chiz(ona, opa, bola, ustida=ayiq + nigoh + yurak(70, 112, 1.0, s.suz(50, 96, dx=4, dy=-20))))


# ---------------- t_soya: Soyada gilamcha ----------------
# Yondan: katta daraxt soyasi; quyosh oʻngda, uning yorugʻi faqat soyadan tashqariga tushadi.

SY_DARAXT, SY_K = 72, 2.2
SY_ONA = 150
SY_QUSH = (236, 96)
SY_BARG = (194, 94)


def _soya_fon(s, gilam_st=''):
    yoruq = f'<ellipse cx="292" cy="{YER}" rx="44" ry="8" fill="{QUYOSH_OCH}"/>'
    soyasi = f'<ellipse cx="116" cy="{YER + 1}" rx="128" ry="13" fill="{SIYOH}" opacity="0.13"/>'
    maysa = ''.join(_ot(x, YER + 2, k) for x, k in ((262, 0.9), (300, 1.0), (322, 0.8)))
    gilamcha = f'<g {gilam_st}>{toshak(SY_ONA + 12, 170, rang=QALB)}</g>' if gilam_st else toshak(SY_ONA + 12, 170, rang=QALB)
    return (_quyosh(298, 40, 15, s.bur(0, {0: 0, 100: 45}, ease='linear')) + daraxt(SY_DARAXT, YER, SY_K)
            + yoruq + soyasi + maysa + gilamcha)


def _soya_quchoq(s, shlyapa_st=''):
    """Ona gilamchada tizzada, shlyapali chaqaloqni chap qoʻlida koʻtargan; oʻng qoʻli boʻsh."""
    ona = Ona(s, SY_ONA, k=0.95).qara(-2.5, 3).bosh(-9)
    bola = _Chaq(s, 16, -42, k=0.6, holat='tik', burilish=-62, tashqi_k=0.95, shlyapa='old', shlyapa_st=shlyapa_st).qara(1.5, -1.5)
    ona.qol('ch', (-10, -50))
    return ona, bola


@sahna('t_soya', 1)
def t_soya_1():
    """Daraxt soyasida gilamcha yoyiladi; ona quchogʻidagi chaqaloqqa shlyapa kiydiradi."""
    s = Sahna(5.6)
    yoy = s.harakat(T('none'), {0: T('scaleX(0.04)'), 6: T('scaleX(0.04)'), 24: T('none'), 100: T('none')}, origin='left center')
    rulon_yol = {0: (SY_ONA - 73, YER - 5), 6: (SY_ONA - 73, YER - 5), 24: (SY_ONA + 97, YER - 5), 100: (SY_ONA + 97, YER - 5)}
    rulon = (f'<g {s.korin((0, 24), kalit=False)}><g {s.yur(rulon_yol[24], rulon_yol)}>'
             f'<circle r="8" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR}"/><circle r="3" fill="none" stroke="{OQ}" stroke-width="2"/></g></g>')
    ustida = s.korin((52, 100))
    ona, bola = _soya_quchoq(s, shlyapa_st=ustida)
    bosh = bola.sahnaga(0, -107.75)
    qolda = (bosh[0] + 46, bosh[1] + 30)
    ona.qol('ong', bosh, {0: 'dam', 26: 'dam', 36: qolda, 40: qolda, 52: bosh, 58: bosh, 68: 'dam', 100: 'dam'}, tomon='past')
    sw = KONTUR / (0.6 * 0.95)
    shl = f'<g transform="rotate(-62) scale({0.6 * 0.95:.3f})">{_shlyapa(0, 0, 27.5, sw)}</g>'
    qoldagi = f'<g {s.korin((0, 52), kalit=False)}>{ona.kaftda("ong", shl)}</g>'
    ona.kul(60, 100).qis(18)
    bola.kul(62, 96).qis(30)
    return s.svg(_soya_fon(s, yoy) + rulon + soya(SY_ONA, 50) + ona.chiz(quchoq=bola.chiz(), orqa_qol=('ch',), qolsiz=('ong',))
                 + qoldagi + ona.qol_svg('ong') + chaqna(s, [(SY_ONA - 70, 170, 0.8), (SY_ONA - 30, 132, 0.6)], 58, 86))


def _barg_shox(s, barg_st=''):
    """Soyabondan chiqqan shox: uchida barglar va qush."""
    sh = kapsula(176, 74, 252, 100, 6, TOPCHA, KONTUR)
    barg = lambda x, y, a: (f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.8" transform="rotate({a} {x} {y})"/>')
    shingil = f'<g {barg_st}>{barg(SY_BARG[0] - 6, SY_BARG[1] - 2, 60) + barg(SY_BARG[0] + 6, SY_BARG[1], 120) + barg(SY_BARG[0], SY_BARG[1] + 8, 90)}</g>'
    return sh + barg(218, 84, -30) + shingil


@sahna('t_soya', 3)
def t_soya_3():
    """Ona avval shoxdagi barglarni, keyin qushni koʻrsatib nomlaydi; chaqaloq qaraydi. Barglar tebranadi, qush qanot qoqadi."""
    s = Sahna(6.4)
    ona, bola = _soya_quchoq(s)
    from .y06_09 import _korsat
    qb, qq = _korsat(ona, SY_BARG, 62), _korsat(ona, SY_QUSH, 62)
    ona.qol('ong', qq, {0: 'dam', 6: 'dam', 14: qb, 40: qb, 48: 'dam', 52: 'dam', 60: qq, 88: qq, 96: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(2, 1, {0: (-2.5, 3), 8: (2, 0), 42: (2, 0), 54: (3, 1), 90: (3, 1), 100: (-2.5, 3)}).gapir(16, 40, qadam=8).gapir(62, 88, qadam=8, kalit=True)
    ona.bosh(4, {0: -9, 8: 2, 90: 4, 100: -9})
    bola.qara(3, -3, {0: (1.5, -1.5), 12: (3, -3), 94: (3, -3), 100: (1.5, -1.5)}).kul(64, 92).ogiz(70, 86).qis(46)
    silkin = s.bur(0, {0: 0, 14: 0, 20: 14, 26: -10, 32: 12, 38: 0, 100: 0}, nuqta=SY_BARG)
    qush = f'<g transform="translate({SY_QUSH[0]} {SY_QUSH[1]})">{_qush(0.9, _qanot_qoq(s, (62, 74)))}</g>'
    gaplar = gap(ona, 1, k=0.7, style=s.mayin((16, 42), kalit=False)) + gap(ona, 1, k=0.7, style=s.mayin((62, 90)))
    return s.svg(_soya_fon(s) + _barg_shox(s, silkin) + qush + soya(SY_ONA, 50) + ona.chiz(quchoq=bola.chiz(), orqa_qol=('ch',))
                 + gaplar + chaqna(s, [(SY_BARG[0] + 18, SY_BARG[1] - 22, 0.7)], 16, 40) + chaqna(s, [(SY_QUSH[0] + 26, SY_QUSH[1] - 36, 0.8)], 62, 90, kalit=True))


def _soya_tepadan(s):
    """Tepadan: gilamcha ustida soya, burchaklarda daraxt barglari."""
    fon = gilam(165, 148, 254, 232, QALB)
    soyasi = (f'<rect x="38" y="32" width="254" height="232" rx="16" fill="{SIYOH}" opacity="0.1"/>'
              + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{SIYOH}" opacity="0.06"/>' for x, y, rx, ry in
                        ((70, 230, 30, 18), (262, 214, 26, 16), (250, 60, 34, 20), (82, 92, 22, 14))))
    toj = ('M-38 -88 Q-52 -92 -48 -110 Q-56 -132 -34 -138 Q-30 -160 -8 -158 Q6 -174 24 -160 Q46 -162 46 -140 '
           'Q62 -128 52 -110 Q58 -90 40 -86 Q30 -72 12 -80 Q-4 -70 -18 -80 Q-34 -74 -38 -88 Z')
    barg = lambda x, y, k, a: (f'<g transform="translate({x} {y}) rotate({a}) scale({k})"><path d="{toj}" transform="translate(0 120)" fill="{UYCHA}" '
                               f'stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}" stroke-linejoin="round"/></g>')
    return fon + soyasi, barg(-6, -4, 0.9, 30) + barg(338, 2, 0.8, -150) + barg(330, 296, 0.7, 160)


@sahna('t_soya', 2)
def t_soya_2():
    """Tepadan, soyada: chaqaloq chalqancha yotibdi (shlyapa chetlari yuzi atrofida); ona qoʻllari uni qorniga
    agʻdaradi, chaqaloq boshini koʻtaradi; keyin yana chalqancha. Kalit — qorni bilan."""
    s = Sahna(7.2)
    fon, barglar = _soya_tepadan(s)
    M = (165, 160)
    yot_kor = s.harakat(O(0), {0: O(1), 40: O(1), 40.01: O(0), 88: O(0), 88.01: O(1), 100: O(1)}, ease='linear')
    yot = s.harakat(T('none'), {0: T('none'), 34: T('none'), 40: T('scaleX(0.4)'), 88: T('scaleX(0.4)'), 94: T('none'), 100: T('none')}, nuqta=M)
    qor_kor = s.harakat(O(1), {0: O(0), 40: O(0), 40.01: O(1), 88: O(1), 88.01: O(0), 100: O(0)}, ease='linear')
    qor = s.harakat(T('none'), {0: T('scaleX(0.4)'), 40: T('scaleX(0.4)'), 46: T('none'), 82: T('none'), 88: T('scaleX(0.4)'), 100: T('scaleX(0.4)')}, nuqta=M)
    bola = _Chaq(s, 165, 228, k=1.5, holat='tik', shlyapa='old').qara(0, 1).kul(8, 30).qis(20)
    tepish(bola, boshi=4)
    qb = _Chaq(s, 165, 228, k=1.5, holat='tik', orqa_tana=True, shlyapa='old').qara(0, -2, {0: (0, 2), 46: (0, 2), 54: (0, -2), 80: (0, -2), 100: (0, 2)})
    qb.kul(58, 80).qis(66)
    qb.qol('ch', (-27, -80), tomon='past').qol('ong', (27, -80), tomon='past')
    # ona qoʻllari: ikki yondan keladi, agʻdaradi, qaytadi
    ch_tut, ong_tut = (126, 178, 38), (204, 178, -38)
    ch_chet, ong_chet = (20, 330, 38), (310, 330, -38)
    def qol_yol(tut, chet):
        return {0: chet, 30: chet, 36: tut, 46: tut, 54: chet, 78: chet, 84: tut, 94: tut, 100: chet}
    qollar = _kafti(s, ch_chet, qol_yol(ch_tut, ch_chet), '') + _kafti(s, ong_chet, qol_yol(ong_tut, ong_chet), '')
    return s.svg(fon + f'<g {yot_kor}><g {yot}>{bola.chiz()}</g></g>' + f'<g {qor_kor}><g {qor}>{qb.chiz()}</g></g>'
                 + qollar + barglar + chaqna(s, [(232, 96, 0.8), (98, 104, 0.7)], 56, 80, kalit=True))


# ---------------- t_erkin: Erkin qoʻl-oyoq ----------------

@sahna('t_erkin', 1)
def t_erkin_1():
    """Ona koʻrpachada yotgan uygʻoq chaqaloqning yoʻrgagini yechadi: yoʻrgak ochiladi, chaqaloq qoʻl-oyogʻini yozadi."""
    s = Sahna(6)
    ona = Ona(s, 86, k=1.0).qara(4, 3.5)
    ona.egil(22, {0: 22, 40: 22, 52: 6, 100: 6})
    bola = Chaqaloq(s, 128, 244, k=0.9, holat='tik', burilish=90)
    yor = Yorgak(s, 141, 244, k=1.18, burilish=90).qara(0, 1.5).qis(20)
    yor.qism('butun', s.yashirin((36, 100)))
    ona._egil = 22
    ush, tort = (166, 242), (176, 228)
    ona.qol('ong', ush, {0: ush, 8: ush, 20: tort, 26: ush, 32: tort, 38: ush, 48: 'dam', 100: 'dam'}, tomon='past', sahnada=True)
    ona._egil = 0
    ona.gapir(52, 76, qadam=8).kul(80, 100).qis(30)
    bola.qism('butun', s.korin((36, 100)))
    bola.qara(0, -1).kul(50, 96).qis(70)
    for yon, z in (('ch', -1), ('ong', 1)):
        yoz = (z * 34, -74)
        bola.qol(yon, yoz, {0: 'dam', 40: 'dam', 50: yoz, 64: yoz, 72: 'dam', 80: yoz, 100: yoz})
    tepish(bola, sekin=True, boshi=44)
    ochiq = s.harakat(T('none'), {0: T('scaleY(0.35)'), 30: T('scaleY(0.35)'), 38: T('none'), 100: T('none')}, origin='center')
    mato = f'<rect x="104" y="214" width="124" height="60" rx="12" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="{KONTUR}" {ochiq}/>'
    return s.svg(soya(86, 55) + gilam(214, 244, 214, 66, AQL_FON) + mato + ona.chiz(qolsiz=('ong',)) + yor.chiz() + bola.chiz() + ona.qol_svg('ong')
                 + chaqna(s, [(208, 204, 0.8), (150, 206, 0.6)], 44, 64) + gap(ona, 1, k=0.7, style=s.mayin((52, 78), kalit=False)))


@sahna('t_erkin', 2)
def t_erkin_2():
    """Ona chaqaloq ustiga egilib, yuzma-yuz gaplashadi; chaqaloq qaraydi, «aa» deb javob beradi, qoʻllarini qimirlatadi."""
    s = Sahna(5.6)
    ona, bola = polda(s, bola_x=262)
    ona.egil(24, {0: 6, 14: 24, 86: 24, 98: 6, 100: 6}).qara(4.5, 4).gapir(18, 50, qadam=8).kul(54, 70).gapir(72, 84, qadam=8, kalit=False).qis(90)
    bola.qara(0, -3).kul(20, 50).ogiz(56, 68).qis(36, 80)
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq = (z * 32, -76)
        bola.qol(yon, 'dam', {0: 'dam', 50: 'dam', 56: yuq, 62: 'dam', 68: yuq, 74: 'dam', 100: 'dam'})
    tepish(bola, sekin=True, boshi=50)
    return s.svg(polda_chiz(ona, bola, rang=AQL_FON) + gap(ona, 1, k=0.7, style=s.mayin((18, 52))) + gap(bola, -1, k=0.6, style=s.mayin((56, 70), kalit=False), burchak=-90))


@sahna('t_erkin', 3)
def t_erkin_3():
    """Chaqaloq koʻrpachada qoʻl-oyogʻini erkin qimirlatadi (tepinadi, qoʻllarini siltaydi); ona yonida oʻtirib kuzatadi."""
    s = Sahna(5)
    ona, bola = polda(s, bola_x=262)
    ona.qara(4, 3.5).kul(20, 60).qis(76)
    bola.qara(0, -1).kul(10, 46).ogiz(56, 76).qis(86)
    tepish(bola)
    for yon, z, kech in (('ch', -1, 0), ('ong', 1, 12.5)):
        yuq, yon_ = (z * 34, -76), (z * 38, -52)
        yol = {0: 'dam'}
        for i in range(4):
            t = i * 25 + kech
            if t + 20 <= 100:
                yol[t], yol[t + 10], yol[t + 20] = 'dam', (yuq if i % 2 == 0 else yon_), 'dam'
        yol[100] = 'dam'
        bola.qol(yon, 'dam', dict(sorted(yol.items())))
    return s.svg(polda_chiz(ona, bola, rang=AQL_FON) + chaqna(s, [(198, 196, 0.8), (300, 206, 0.7), (250, 286, 0.6)], 14, 86, kalit=True))


# ---------------- q_silash: Mayin silash ----------------

def _vanna(x, y=YER, eni=110, boyi=34):
    """Chaqaloq choʻmiltiriladigan past vannacha (dastasiz), ustida koʻpik. Qaytaradi: (orqa, old)."""
    w = eni / 2
    orqa = (f'<ellipse cx="{x}" cy="{y - boyi}" rx="{w}" ry="9" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<ellipse cx="{x}" cy="{y - boyi + 1}" rx="{w - 6}" ry="5.5" fill="{AQL_FON}"/>'
            + ''.join(f'<circle cx="{x + dx}" cy="{y - boyi - 1 + dy}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
                      for dx, dy, r in ((-30, 0, 6), (-20, -3, 7.5), (-8, -1, 5.5), (14, -2, 7), (26, 0, 5.5))))
    old = (f'<path d="M{x - w} {y - boyi} Q{x} {y - boyi + 14} {x + w} {y - boyi} L{x + w - 8} {y - 4} Q{x + w - 10} {y} {x + w - 18} {y} '
           f'L{x - w + 18} {y} Q{x - w + 10} {y} {x - w + 8} {y - 4} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
           f'<path d="M{x - w + 14} {y - boyi * 0.45:.1f} Q{x} {y - boyi * 0.45 + 8:.1f} {x + w - 14} {y - boyi * 0.45:.1f}" fill="none" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>')
    return orqa, old


@sahna('q_silash', 1)
def q_silash_1():
    """Choʻmiltirgandan keyin: ona sochiqqa oʻralgan chaqaloqni quchoqlab sekin tebratadi; yonida choʻmiltirish
    togʻorasi, undan pufakchalar uchadi. Hamma tinch."""
    s = Sahna(6.4)
    ona, bola = quchoq(s, x=128, k=1.25)
    bola.rang = AQL_FON
    ona.egil(0, {0: -2.5, 50: 2.5, 100: -2.5}).kul().qis()
    bola.qatlam('koz_yumuq', (20, 34), (64, 78)).qis(50)
    orqa, old = _vanna(270)
    suv = ''
    pufaklar = (pufakcha(254, 200, 9, s.suz(0, 50, dx=-4, dy=-60)) + pufakcha(282, 208, 7, s.suz(24, 76, dx=6, dy=-56, kalit=False))
                + pufakcha(266, 214, 11, s.suz(50, 100, dx=-2, dy=-64, kalit=False)))
    yu = yurak(214, 120, 1.0, s.suz(10, 70, dx=6, dy=-20))
    return s.svg(quchoq_chiz(ona, bola) + orqa + suv + old + pufaklar + yu)


@sahna('q_silash', 2)
def q_silash_2():
    """Ona chaqaloq oyogʻini sondan tovongacha sekin silaydi va xirgoyi qiladi (yumuq lablar, notalar)."""
    s = Sahna(6.4)
    ona, bola = polda(s, kiyim='tagliq', bosh='ong', egil=22, bola_x=128)
    son, tovon = bola.sahnaga(-10, -30), bola.sahnaga(*bola.tovon_dam('ch'))
    tepa = lambda p: (p[0] + 2, p[1] - 12)
    yol = {0: son}
    for i in range(3):
        t = i * 33
        yol[t], yol[t + 22], yol[t + 27], yol[t + 33] = son, tovon, tepa(tovon), tepa(son)
    yol[100] = son
    ona.qol('ong', son, dict(sorted(yol.items())), tomon='past', sahnada=True)
    ona.qara(4, 3.5).qatlam('ogiz_mmm').kul(30, 70).qis(86)
    bola.qara(0, 0).kul(20, 96).qis(10)
    notalar = (nota(150, 150, 1.1, s.suz(0, 50, dx=10, dy=-28), rang=QALB) + nota(176, 166, 0.9, s.suz(34, 84, dx=8, dy=-26, kalit=False), rang=AQL, juft=True)
               + nota(160, 158, 1.0, s.suz(66, 100, dx=8, dy=-22, kalit=False), rang=QALB))
    return s.svg(polda_chiz(ona, bola, rang=AQL_FON, qolsiz=('ong',), ustida=ona.qol_svg('ong')) + notalar)


@sahna('q_silash', 3)
def q_silash_3():
    """Yaqindan: qoʻl chaqaloq qoʻlini yelkadan kaftigacha silaydi. Chaqaloq yuzini burib, qovogʻini soladi —
    qoʻl darhol toʻxtaydi va olinadi; chaqaloq tinchlanadi. Kalit — qoʻl olingan, chaqaloq yuzini burgan."""
    s = Sahna(6.4)
    bola, fon = yaqin(s, kiyim='tagliq')
    yelka = bola.sahnaga(-17, -58)
    kaft = bola.sahnaga(*bola.kaft_dam('ch'))
    chet = (40, 330, 30)
    tut = lambda p: (p[0], p[1], 30)
    yuq = lambda p: (p[0] - 6, p[1] - 10, 30)
    toxta = (80, 268, 30)
    yol = {0: chet, 6: tut(yelka), 18: tut(kaft), 22: yuq(kaft), 26: tut(yelka), 34: tut(kaft), 38: yuq(kaft), 46: toxta, 72: toxta, 82: chet, 100: chet}
    qol = _kafti(s, toxta, yol, '')
    bola.qara(5, 0, {0: (0, 1), 34: (0, 1), 38: (5, 0), 70: (5, 0), 80: (0, 1), 100: (0, 1)})
    bola.bosh(9, {0: 0, 34: 0, 38: 9, 70: 9, 80: 0, 100: 0})
    bola.qatlam('qosh_xafa', (36, 68)).qatlam('ogiz_xafa', (36, 68)).kul(84, 98, kalit=False).qis(14, 90)
    bx, by = bola.yuz_sahnada('koz')
    bez = bezovta(bx + 50, by - 6, 1.2, s.korin((37, 66)))
    return s.svg(fon + bola.chiz() + qol + bez)


# ---------------- a_kuzat: Koʻz bilan kuzat ----------------

KZ_JOY = (50, -64)     # ona kafti: piyola shu yerda koʻrsatiladi


def _dastali(rang=ANOR):
    """Rangli dastali piyola (krujka): kaft dastada (0, 0), piyola chapda."""
    return (f'<path d="M-6 -14 Q4 -14 4 -4 Q4 6 -6 6" fill="none" stroke="{SIYOH}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-6 -14 Q4 -14 4 -4 Q4 6 -6 6" fill="none" stroke="{rang}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<path d="M-36 -20 L-34 8 Q-33 13 -28 13 H-12 Q-7 13 -6 8 L-4 -20 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<ellipse cx="-20" cy="-20" rx="16" ry="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{OQ}"/>' for x, y in ((-28, -8), (-16, -4), (-24, 4), (-12, 6)))
            + f'<path d="M-35 -12 H-5" stroke="{QUYOSH}" stroke-width="3"/>')


def _kuzat(s):
    ona, bola = quchoq(s, x=132, bir_qol=True)
    ona.bosh(-8).qara(-2.5, 3)
    return ona, bola


def _kuzat_chiz(ona, bola, ustida=''):
    # piyola bilakdan ustida chiziladi; dastasini ushlagan kaft yana bir bor ustidan
    k = ona.k
    piyola = (f'<g transform="scale(1.35)">{_dastali()}</g>'
              f'<circle r="{8 * k:.1f}" fill="{TERI}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>')
    return quchoq_chiz(ona, bola, qolsiz=('ong',)) + ona.qol_svg('ong') + ona.kaftda('ong', piyola) + ustida


@sahna('a_kuzat', 1)
def a_kuzat_1():
    """Chaqaloq hushyor (koʻzlari ochiq, qoshi koʻtariladi); ona rangli piyolani yuzidan bir qarich narida koʻrsatadi."""
    s = Sahna(5)
    ona, bola = _kuzat(s)
    ona.qol('ong', KZ_JOY, {0: 'dam', 8: 'dam', 30: KZ_JOY, 92: KZ_JOY, 100: 'dam'}, tomon='past').kul(44, 90).qis(20)
    bola.qara(2.6, 1.6, {0: (1.5, -1.5), 30: (1.5, -1.5), 38: (2.6, 1.6), 94: (2.6, 1.6), 100: (1.5, -1.5)}).qatlam('qosh_baland', (36, 60)).qis(70)
    kx, ky = ona.sahnaga(KZ_JOY[0] - 20, KZ_JOY[1] - 4)
    return s.svg(_kuzat_chiz(ona, bola, chaqna(s, [(kx + 36, ky - 24, 0.8), (kx - 8, ky - 40, 0.6)], 36, 60, kalit=True)))


@sahna('a_kuzat', 2)
def a_kuzat_2():
    """Piyola koʻrsatilgan, chaqaloq hali boshqa yoqqa qarab turibdi; ona kutadi (uch nuqta). Chaqaloq piyolani
    topib qaraydi — nigoh chizigʻi, ona kuladi."""
    s = Sahna(6)
    ona, bola = _kuzat(s)
    ona.qol('ong', KZ_JOY, tomon='past').kul(62, 96).qis(30)
    bola.qara(2.6, 1.6, {0: (-2, 1.5), 54: (-2, 1.5), 60: (2.6, 1.6), 96: (2.6, 1.6), 100: (-2, 1.5)}).qatlam('qosh_baland', (60, 80)).qis(20, 40)
    bx, by = ichki(ona, bola)
    kx, ky = ona.sahnaga(KZ_JOY[0] - 20, KZ_JOY[1] - 4)
    chiziq = nuqtali(bx + 28, by - 6, kx - 22, ky - 6, 'bir', s.mayin((60, 96)))
    return s.svg(_kuzat_chiz(ona, bola, chiziq + kutish(s, 214, 70, 8, 56, kalit=True) + chaqna(s, [(kx + 34, ky - 26, 0.8)], 60, 84)))


@sahna('a_kuzat', 3)
def a_kuzat_3():
    """Ona piyolani sekin bir yondan ikkinchi yonga olib boradi (ikki marta); chaqaloq koʻzi bilan kuzatadi."""
    s = Sahna(7.2)
    ona, bola = _kuzat(s)
    A, B = (46, -82), (60, -46)
    ona.qol('ong', KZ_JOY, {0: KZ_JOY, 6: KZ_JOY, 20: A, 26: A, 46: B, 52: B, 72: A, 78: A, 92: KZ_JOY, 100: KZ_JOY}, tomon='past').qis(36, 84)
    nA, nB, nK = (1.5, -0.5), (2.6, 3), (2.6, 1.6)
    bola.qara(*nK, {0: nK, 6: nK, 22: nA, 26: nA, 48: nB, 52: nB, 74: nA, 78: nA, 94: nK, 100: nK}).qis(10, 60)
    return s.svg(_kuzat_chiz(ona, bola))


# ---------------- q_qoshiq: Oʻyin qoʻshigʻi ----------------

def _qoshiq(s):
    ona, bola = quchoq(s, yorgak=False)
    ona.bosh(-9).qara(-2.5, 3)
    bola.qara(1.5, -1.5)
    return ona, bola


def _notalar(s, oraliqlar, x=232, y=104, ranglar=(EGIZAK, QUYOSH, YURAKCHA, AQL), sekin=False):
    """Har oraliqda bitta nota suzib chiqadi. sekin=True: kattaroq va yumshoqroq siljiydi."""
    nat = ''
    for i, (a, b) in enumerate(oraliqlar):
        dx, dy = (6, -22) if sekin else ((10 if i % 2 == 0 else -6), -32)
        nat += nota(x + (i % 3) * 14, y + (i % 2) * 22, 1.2 if sekin else 1.05, s.suz(a, b, dx=dx, dy=dy, kalit=(i == 0)),
                    rang=ranglar[i % len(ranglar)], juft=(i % 3 == 1))
    return nat


@sahna('q_qoshiq', 1)
def q_qoshiq_1():
    """Hushyor chaqaloq bilan yuzma-yuz: ona kulib, shoʻx qoʻshiq aytadi (tez notalar, yengil tebranish); chaqaloq kuladi."""
    s = Sahna(4.8)
    ona, bola = _qoshiq(s)
    ona.kul(0, 100).gapir(0, 100, qadam=8)
    ona.egil(0, {0: -2, 12.5: 2, 25: -2, 37.5: 2, 50: -2, 62.5: 2, 75: -2, 87.5: 2, 100: -2})
    bola.kul(24, 96).ogiz(30, 50).ogiz(62, 86).qis(12)
    return s.svg(quchoq_chiz(ona, bola) + _notalar(s, [(0, 40), (22, 62), (46, 86), (66, 100)]))


@sahna('q_qoshiq', 2)
def q_qoshiq_2():
    """Ona bir qator kuylab toʻxtaydi va kutadi (uch nuqta); chaqaloq ovoz chiqarib javob beradi; ona kulib davom etadi."""
    s = Sahna(6.4)
    ona, bola = _qoshiq(s)
    ona.gapir(2, 28, qadam=8).gapir(66, 94, qadam=8, kalit=False).qatlam('qosh_baland', (30, 60)).kul(58, 70).qis(44)
    bola.qatlam('ogiz_o', (40, 54)).kul(58, 96).qis(20, 80)
    gp = gap(bola, 1, ona, k=0.6, style=s.mayin((40, 56)), burchak=-30)
    return s.svg(quchoq_chiz(ona, bola) + _notalar(s, [(2, 32), (66, 96)]) + kutish(s, 214, 70, 30, 58) + gp)


@sahna('q_qoshiq', 3)
def q_qoshiq_3():
    """Shoʻx qoʻshiq; chaqaloq esnaydi va koʻzini ishqalab charchaydi — ona sekin allaga oʻtadi: sekin tebranadi,
    notalar yumshoq; chaqaloq uxlaydi."""
    s = Sahna(8)
    ona, bola = _qoshiq(s)
    ona.gapir(0, 32, qadam=6.5, kalit=False).kul(0, 32).gapir(48, 100, qadam=14).qis(40)
    ona.egil(0, {0: -2, 8: 2, 16: -2, 24: 2, 32: 0, 46: 0, 64: -4, 82: 4, 100: -2})
    bola.qatlam('ogiz_o', (34, 44)).qatlam('koz_yumuq', (34, 44), (62, 100)).qis(24, 52)
    uy = ''.join(uyqu(218 + i * 14, 116 - i * 16, 0.8 + i * 0.2, s.suz(66 + i * 8, 100, dx=6, dy=-10, kalit=(i < 2))) for i in range(3))
    return s.svg(quchoq_chiz(ona, bola) + _notalar(s, [(0, 18), (10, 28), (20, 38)])
                 + _notalar(s, [(48, 80), (70, 100)], x=74, y=104, ranglar=(QALB, AQL), sekin=True) + uy)


# ---------------- q_erkalama: Erkalama ----------------

@sahna('q_erkalama', 1)
def q_erkalama_1():
    """Ona koʻrpachada yotgan chaqaloq yonida qisqa erkalama qoʻshiqchasini ohang bilan aytadi; chaqaloq qaraydi, kuladi."""
    s = Sahna(5.2)
    ona, bola = polda(s, bola_x=262, egil=10)
    ona.qara(4, 3.5).gapir(4, 86, qadam=10).kul(4, 96).bosh(0, {0: -5, 25: 5, 50: -5, 75: 5, 100: -5})
    bola.qara(0, -3).kul(30, 96).qis(16)
    notalar = (nota(150, 120, 1.1, s.suz(4, 50, dx=10, dy=-26), rang=QALB) + nota(168, 140, 1.0, s.suz(40, 90, dx=8, dy=-24, kalit=False), rang=QUYOSH, juft=True))
    return s.svg(polda_chiz(ona, bola) + notalar + yurak(214, 186, 0.9, s.suz(50, 96, dx=6, dy=-20)))


@sahna('q_erkalama', 2)
def q_erkalama_2():
    """Yaqindan: ona qoʻllari chaqaloq kaftlarini ushlab, qoʻshiq ritmida yumshoq harakatlantiradi — ochib, koʻkragida
    uchrashtiradi. Bosh yerda, tayanchli; silkitilmaydi."""
    s = Sahna(4.8)
    bola, fon = yaqin(s)
    kch, kong = bola.kaft_dam('ch'), bola.kaft_dam('ong')
    och_ch, och_ong = (kch[0] - 6, kch[1] - 14), (kong[0] + 6, kong[1] - 14)
    birga_ch, birga_ong = (-7, -46), (7, -46)
    for yon, och, birga in (('ch', och_ch, birga_ch), ('ong', och_ong, birga_ong)):
        yol = {0: och}
        for i in range(4):
            yol[i * 25 + 12.5], yol[i * 25 + 25] = birga, och
        bola.qol(yon, och, yol)
    def qol(yon, och, birga, burchak):
        f = lambda p: bola.sahnaga(*p) + (burchak,)
        yol = {0: f(och)}
        for i in range(4):
            yol[i * 25 + 12.5], yol[i * 25 + 25] = f(birga), f(och)
        return _kafti(s, f(och), yol, '')
    bola.qara(0, 1).kul(0, 100).ogiz(12, 20).ogiz(62, 70)
    return s.svg(fon + bola.chiz() + qol('ch', och_ch, birga_ch, 24) + qol('ong', och_ong, birga_ong, -24)
                 + nota(244, 64, 1.2, s.suz(0, 50, dx=10, dy=-26), rang=QALB) + nota(84, 70, 1.1, s.suz(50, 100, dx=-8, dy=-24, kalit=False), rang=QUYOSH, juft=True))


@sahna('q_erkalama', 3)
def q_erkalama_3():
    """Har gal shu qoʻshiqcha: ona boshlashi bilan (bir xil nota) chaqaloq qoshini koʻtarib, kulib, qoʻl-oyogʻini
    siltaydi — kutib qoladi. Ikki marta takrorlanadi."""
    s = Sahna(7)
    ona, bola = polda(s, bola_x=262, egil=10)
    ona.qara(4, 3.5)
    for a in (4, 54):
        ona.gapir(a, a + 36, qadam=9).kul(a + 6, a + 40)
        bola.qatlam('qosh_baland', (a + 4, a + 22)).kul(a + 8, a + 40).ogiz(a + 10, a + 24)
    bola.qara(0, -3).qis(48, 96)
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq = (z * 34, -76)
        bola.qol(yon, 'dam', {0: 'dam', 8: 'dam', 14: yuq, 20: 'dam', 26: yuq, 32: 'dam', 58: 'dam', 64: yuq, 70: 'dam', 76: yuq, 82: 'dam', 100: 'dam'})
    tepish(bola, boshi=6)
    notalar = nota(150, 120, 1.2, s.suz(4, 44, dx=10, dy=-26), rang=QALB) + nota(150, 120, 1.2, s.suz(54, 94, dx=10, dy=-26, kalit=False), rang=QALB)
    return s.svg(polda_chiz(ona, bola) + notalar + chaqna(s, [(214, 190, 0.8), (300, 200, 0.7)], 10, 30) + chaqna(s, [(214, 190, 0.8), (300, 200, 0.7)], 60, 80, kalit=True))
