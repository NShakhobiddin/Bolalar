"""36–48 oylikdan boshlanadigan oʻyinlar: a_qarama, j_ism3, t_tosiq, t_toplar, t_qaychi, t_velosiped, t_tirmashish,
t_raqs, t_quvlash, t_bogbon, a_qofiya, a_son_yoli, a_juftini_top, a_saralash, q_qizil_yashil, q_qayta_hikoya,
j_rolli_reja, j_bekinmachoq, j_mehmon.
Bola 3–4 yoshda: `Ogil` (sariq kiyimda) BK oʻlchamda; oʻrtogʻi yoki opasi `Qiz` (Jamiyat koʻylakda)."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _egik, _strelka, _sorov_belgi, _nigoh
from .y24_36 import (_yetkaz, _gap, _yur_yol, _stol, _hovli, _quyosh, _bayroqcha, _sakrat, _hafta, _besh_daqiqa,
                     _taqiqli, _xafa_yuz, _mushuk_belgi, _tomchilar, _puf)

BK = 0.92                     # 3–4 yoshli bola (Ogil) oʻlchami


def _bola(s, x, k=BK, **kw):
    """Asosiy bola: 3–4 yoshli oʻgʻil, sariq kiyimda."""
    return Ogil(s, x, k=k, **kw)


def _ortoq(s, x, k=BK, **kw):
    """Oʻrtogʻi yoki opasi: qiz, binafsha (Jamiyat) koʻylakda."""
    q = Qiz(s, x, k=k, **kw)
    q.libos = JAMIYAT
    return q


def _koz_ostida(odam, yon, v):
    """Sahna nuqtasini qoʻl yetadigan mahalliy nuqtaga aylantiradi."""
    return _yetkaz(odam, yon, odam.mahalliy(*v))


# ---------------- a_qarama: Qarama-qarshi va juftlik ----------------

def _issiq_belgi(k=1.0):
    """Pufak uchun: bugʻ chiqayotgan qizil piyola («issiq»)."""
    bug = ''.join(f'<path d="M{dx} -14 q-4 -5 0 -10 q4 -5 0 -10" fill="none" stroke="{KULRANG}" stroke-width="2.4" stroke-linecap="round"/>' for dx in (-6, 2, 10))
    return (f'<g transform="scale({k}) translate(0 8)">{bug}<path d="M-13 -12 H17 L14 4 Q13 8 9 8 H-5 Q-9 8 -10 4 Z" fill="{ANOR}" stroke="{SIYOH}" '
            f'stroke-width="2.2" stroke-linejoin="round"/><path d="M15 -8 Q23 -8 22 -2 Q21 3 14 2" fill="none" stroke="{SIYOH}" stroke-width="2.2"/></g>')


def _sovuq_belgi(k=1.0):
    """Pufak uchun: qor parchasi («sovuq»)."""
    nur = ''
    for i in range(3):
        a = i * 60
        nur += (f'<g transform="rotate({a})"><path d="M0 -15 V15 M-5 -11 L0 -7 L5 -11 M-5 11 L0 7 L5 11" fill="none" stroke="{SIYOH}" '
                f'stroke-width="5.4" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M0 -15 V15 M-5 -11 L0 -7 L5 -11 M-5 11 L0 7 L5 11" fill="none" stroke="{AQL}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return f'<g transform="scale({k})">{nur}</g>'


@sahna('a_qarama', 1)
def a_qarama_1():
    """Qarama-qarshi soʻzlar: ona qoʻllarini keng yoyadi («katta», pufakda katta toʻp), soʻng kaftlarini
    yaqinlashtiradi («kichik», kichik toʻp); bola takrorlaydi. Keyin «issiq» (bugʻli piyola: ikkalasi yelpinadi)
    va «sovuq» (qor parchasi: ikkalasi oʻzini quchoqlab qaltiraydi)."""
    s = Sahna(13)
    OX, BX = 88, 236
    ona = Ona(s, OX, k=1.0).qara(5, 2).kul(0, 46, 96, 100).gapir(4, 12, qadam=4, kalit=False).gapir(26, 34, qadam=4, kalit=False)
    ona.gapir(50, 58, qadam=4, kalit=False).gapir(74, 82, qadam=4, kalit=False)
    ona.qatlam('ogiz_o', (60, 70), kalit=False).qatlam('koz_yumuq', (84, 94), kalit=False)
    bola = _bola(s, BX).qara(-5, 2).kul(0, 48, 96, 100).gapir(14, 20, qadam=4, kalit=False).gapir(36, 42, qadam=4, kalit=False)
    bola.qatlam('ogiz_o', (60, 72), kalit=False).qatlam('qosh_baland', (60, 72), kalit=False).qatlam('koz_yumuq', (84, 94), kalit=False)

    def imo(odam, keng, yaqin, yelpin, quch, kech):
        """Qoʻl kadrlari: katta (keng yoyilgan), kichik (kaftlar yaqin), issiq (yelpinish), sovuq (oʻzini quchoqlash)."""
        ch, ong = {0: 'dam'}, {0: 'dam'}
        for t0, poza in ((4 + kech, keng), (26 + kech, yaqin)):
            ch[t0], ong[t0] = 'dam', 'dam'
            ch[t0 + 5], ong[t0 + 5] = poza[0], poza[1]
            ch[t0 + 16 - kech], ong[t0 + 16 - kech] = poza[0], poza[1]
        ch[46], ong[46] = 'dam', 'dam'
        y0 = 48 + kech
        ong[y0] = 'dam'
        for i in range(4):
            ong[y0 + 2 + i * 4], ong[y0 + 4 + i * 4] = yelpin[0], yelpin[1]
        ong[70], ch[70] = 'dam', 'dam'
        ch[74 + kech], ong[74 + kech] = quch[0], quch[1]
        ch[94], ong[94] = quch[0], quch[1]
        ch[98], ong[98] = 'dam', 'dam'
        ch[100], ong[100] = 'dam', 'dam'
        odam.qol('ch', keng[0], ch).qol('ong', keng[1], ong)

    imo(ona, ((-80, -92), (80, -92)), ((-7, -74), (7, -74)), ((22, -112), (30, -106)), ((20, -80), (-20, -80)), 0)
    imo(bola, ((-50, -92), (50, -92)), ((-5, -78), (5, -78)), ((16, -116), (24, -110)), ((13, -86), (-13, -86)), 8)
    qaltira = lambda kech: s.sur((0, 0), {0: (0, 0), 76 + kech: (0, 0), **{76 + kech + i * 1.5: ((-1.6 if i % 2 else 1.6), 0) for i in range(1, 11)},
                                          94: (0, 0), 100: (0, 0)})
    ona.qism('butun', qaltira(0))
    bola.qism('butun', qaltira(6))
    pufaklar = [((2, 24), top(0, 0, 18), True), ((24, 46), top(0, 0, 8), False), ((48, 72), _issiq_belgi(1.0), False), ((72, 96), _sovuq_belgi(1.0), False)]
    puf = ''.join(pufak(156, 54, 60, 48, dum=(-30, 44), ich=ich, style=s.mayin(o, kalit=k)) for o, ich, k in pufaklar)
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 24) + bola.chiz() + puf)


KARTA_E, KARTA_B = 26, 32


def _karta_ich(tur):
    """Rasm kartasi ichidagi belgi ((0, 0) atrofida)."""
    return {'mushuk': _mushuk_belgi(0.36), 'top': top(0, 0, 8.5), 'gul': narsa('gul', 0, 0, 22),
            'olma': f'<circle r="8.5" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2"/><path d="M0 -8 Q1 -13 5 -14" fill="none" stroke="{SIYOH}" stroke-width="2"/>'}[tur]


def _karta(tur, style=''):
    """Rasmli karta: (0, 0) — markazi. tur: 'mushuk', 'top', 'gul', 'olma'."""
    w, h = KARTA_E / 2, KARTA_B / 2
    return (f'<g {style}><rect x="{-w}" y="{-h}" width="{KARTA_E}" height="{KARTA_B}" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'{_karta_ich(tur)}</g>')


@sahna('a_qarama', 2)
def a_qarama_2():
    """Bir xil rasmlarni juftlashtirish: stolda bir qator karta (toʻp, mushuk, gul, olma). Ona qoʻlidagi
    kartani koʻtarib koʻrsatadi, bola stoldan uning juftini topib koʻrsatadi; ona kartani juftining yoniga
    qoʻyadi. Ikkinchi karta (toʻp) bilan takrorlanadi."""
    s = Sahna(12)
    OX, BX = 70, 268
    Y = YER - 48
    ona = Ona(s, OX, k=1.0).qara(5, 0, yol={0: (5, 0), 12: (5, -2), 16: (8, 4), 34: (8, 4), 40: (5, -2), 52: (8, 4), 68: (8, 4), 74: (5, 0), 100: (5, 0)})
    ona.kul(0, 99).gapir(10, 18, qadam=4, kalit=False).gapir(44, 52, qadam=4, kalit=False)
    bola = _bola(s, BX).qara(-6, 4).kul(0, 99).gapir(20, 26, qadam=4, kalit=False).gapir(54, 60, qadam=4, kalit=False).qis(8, 76)
    qator = {'top': 140, 'mushuk': 170, 'gul': 200, 'olma': 230}
    cy = Y - KARTA_B / 2
    dasta = (114, cy + 4)
    korsat = (134, 140)
    joy = {'mushuk': (qator['mushuk'] + 6, cy - 10), 'top': (qator['top'] + 6, cy - 10)}
    tut = lambda c: (c[0] - 2, c[1] + 8)              # kaft kartaning pastki chetida
    e = lambda v: _koz_ostida(ona, 'ong', v)
    ona.qol('ong', e(tut(korsat)), {0: 'dam', 4: 'dam', 8: e(tut(dasta)), 12: e(tut(korsat)), 28: e(tut(korsat)), 34: e(tut(joy['mushuk'])),
                                    37: e(tut(joy['mushuk'])), 42: e(tut(dasta)), 46: e(tut(korsat)), 62: e(tut(korsat)), 68: e(tut(joy['top'])),
                                    71: e(tut(joy['top'])), 76: 'dam', 100: 'dam'})
    b = lambda v: _koz_ostida(bola, 'ch', v)
    bola.qol('ch', b((qator['mushuk'], cy - 30)), {0: 'dam', 16: 'dam', 22: b((qator['mushuk'], cy - 30)), 30: b((qator['mushuk'], cy - 30)),
                                                   34: 'dam', 50: 'dam', 56: b((qator['top'], cy - 30)), 64: b((qator['top'], cy - 30)), 68: 'dam', 100: 'dam'})
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')

    def kochar(tur, t):
        yol = {0: dasta, t: dasta, t + 4: korsat, t + 20: korsat, t + 26: joy[tur], 100: joy[tur]}
        kalit = korsat if tur == 'mushuk' else joy[tur]
        return f'<g {s.korin((t, 100), kalit=True)}><g {yangila}><g {s.yur(kalit, yol)}>{_karta(tur)}</g></g></g>'
    stol = _stol(186, eni=150, boyi=48)
    qatorlar = ''.join(f'<g transform="translate({x} {cy})">{_karta(t)}</g>' for t, x in qator.items())
    dastasi = ''.join(f'<g transform="translate({dasta[0] + i * 1.5} {dasta[1] - i * 2.5})"><rect x="-13" y="-16" width="26" height="32" rx="4" '
                      f'fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/></g>' for i in range(3))
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BX, 24) + bola.chiz() + stol + qatorlar + dastasi
                 + kochar('top', 42) + kochar('mushuk', 8) + ona.qol_svg('ong')
                 + _nigoh(bola, qator['mushuk'] + 4, cy - 20, s.mayin((18, 34), kalit=False), qisqa=12)
                 + _nigoh(bola, qator['top'] + 4, cy - 20, s.mayin((52, 68), kalit=False), qisqa=12)
                 + chaqna(s, [(qator['mushuk'] + 2, cy - 30, 0.8)], 24, 38) + chaqna(s, [(qator['top'] + 2, cy - 30, 0.8)], 58, 72)
                 + yurak(200, 104, 1.0, s.suz(76, 96, dy=-16, kalit=False)))


# ---------------- a_qarama-3, j_ism3: ism va yosh ----------------

def _bola_yuz(k=1.0, soch='ogil'):
    """Pufak uchun: bolaning kichik yuzi (oʻzi haqida gapirganda). soch: 'ogil' yoki 'qiz'."""
    kokil = ''.join(f'<path d="M{z * 11} -9 Q{z * 20} -11 {z * 19} -1 Q{z * 18} 6 {z * 13} 7 Z" fill="{SIYOH}"/>' for z in (-1, 1)) if soch == 'qiz' else ''
    return (f'<g transform="scale({k})">{kokil}<circle r="13" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-13 -1 Q-15 -15 0 -15 Q15 -15 13 -1 Q12 -7 7 -9 L4 -6 L1 -10 L-2 -6 L-6 -10 L-9 -7 Q-12 -5 -13 -1 Z" fill="{SIYOH}"/>'
            f'<circle cx="-4.6" cy="1" r="1.7" fill="{SIYOH}"/><circle cx="4.6" cy="1" r="1.7" fill="{SIYOH}"/>'
            f'<path d="M-4 6 Q0 9.5 4 6" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<ellipse cx="-8.5" cy="5" rx="2.6" ry="1.7" fill="{PUSHTI}"/><ellipse cx="8.5" cy="5" rx="2.6" ry="1.7" fill="{PUSHTI}"/></g>')


def _barmoqlar(soni=3, k=1.0, kaft=True):
    """Koʻtarilgan barmoqlar (yoshni koʻrsatish): kaft va `soni` ta tik barmoq, qolganlari bukilgan."""
    nat = ''
    xs = [-6, -2, 2, 6][:soni] if soni <= 4 else [-7, -3.5, 0, 3.5, 7]
    for i, x in enumerate(xs):
        h = 13 if i in (1, 2) else 11
        nat += f'<rect x="{x - 2.1}" y="{-h - 3}" width="4.2" height="{h + 3}" rx="2.1" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6"/>'
    k_ = f'<rect x="-8" y="-6" width="16" height="13" rx="5" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.8"/>' if kaft else ''
    bosh = f'<path d="M-8 1 Q-12 -2 -10 -6" fill="none" stroke="{SIYOH}" stroke-width="1.6"/>' if kaft else ''
    return f'<g transform="scale({k})">{nat}{k_}{bosh}</g>'


def _ism_yosh_sahna():
    """Ona ismini soʻraydi (pufakda bolaning yuzi va soʻroq), bola koʻksiga qoʻlini qoʻyib aytadi. Soʻng yoshini
    soʻraydi (barmoqlar va soʻroq), bola uchta barmogʻini koʻtarib koʻrsatadi. Ona quvonadi."""
    s = Sahna(12)
    OX, BX = 88, 234
    ona = Ona(s, OX, k=1.0).qara(5, 1).kul(0, 99).gapir(4, 14, qadam=4, kalit=False).gapir(46, 56, qadam=4, kalit=False)
    bola = _bola(s, BX).qara(-5, 1).kul(0, 99).gapir(20, 32, qadam=4, kalit=False).gapir(66, 74, qadam=4, kalit=False).qis(40)
    kokrak = (-2, -78)
    bola.qol('ch', 'dam', {0: 'dam', 16: 'dam', 21: kokrak, 38: kokrak, 43: 'dam', 100: 'dam'})
    kotar = (34, -122)
    bola.qol('ong', kotar, {0: 'dam', 58: 'dam', 64: kotar, 92: kotar, 97: 'dam', 100: 'dam'})
    barmoq = bola.kaftda('ong', f'<g {s.korin((61, 95))}>{_barmoqlar(3, bola.k, kaft=False)}</g>', siljish=(0, -4))
    sorov = lambda ich: _gap(ich, _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=30)
    chapak(ona, 78, 92, marta=2, y=-84, kalit_birga=True)
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 24) + bola.chiz() + barmoq
                 + pufak(140, 54, 74, 48, dum=(-30, 44), ich=sorov(_bola_yuz(1.05)), style=s.mayin((2, 22), kalit=False))
                 + pufak(140, 54, 74, 48, dum=(-30, 44), ich=sorov(_barmoqlar(3, 1.2)), style=s.mayin((44, 64), kalit=False))
                 + pufak(262, 70, 52, 48, dum=(-12, 46), ich=_bola_yuz(1.1), style=s.mayin((20, 44), kalit=False))
                 + pufak(262, 70, 52, 48, dum=(-12, 46), ich=_barmoqlar(3, 1.4), style=s.mayin((64, 96)))
                 + yurak(150, 116, 1.0, s.suz(78, 96, dy=-16, kalit=False)))


@sahna('a_qarama', 3)
def a_qarama_3():
    return _ism_yosh_sahna()


@sahna('j_ism3', 1)
def j_ism3_1():
    return _ism_yosh_sahna()


def _ota_yuz(k=1.0):
    """Pufak uchun: otaning yuzi (yonga taralgan kalta soch, koʻk yoqa)."""
    return (f'<g transform="scale({k})"><path d="M-10 11 L-15 17 H15 L10 11 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle r="13" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-13 -2 Q-15 -16 0 -16 Q15 -16 13 -2 Q12 -8 10 -10 Q2 -11 -6 -12 Q-11 -8 -13 -2 Z" fill="{SIYOH}"/>'
            f'<circle cx="-4.6" cy="1" r="1.6" fill="{SIYOH}"/><circle cx="4.6" cy="1" r="1.6" fill="{SIYOH}"/>'
            f'<path d="M-4 6 Q0 9 4 6" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/></g>')


def _buvi_yuz(k=1.0):
    """Pufak va surat uchun: buvining yuzi (boshida gulli roʻmol)."""
    return (f'<g transform="scale({k})"><path d="M0 -19 Q-19 -19 -18 0 Q-18 14 -10 17 L10 17 Q18 14 18 0 Q19 -19 0 -19 Z" fill="{QALB}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="2" rx="11.5" ry="12.5" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-11 -6 Q0 -13 11 -6" fill="none" stroke="{SIYOH}" stroke-width="1.8"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="{OQ}"/>' for x, y in ((-14, -6), (-12, 6), (13, -4), (14, 8), (0, -16)))
            + f'<path d="M-6.5 1.5 Q-4.5 -0.5 -2.5 1.5 M2.5 1.5 Q4.5 -0.5 6.5 1.5" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M-3.5 7 Q0 10 3.5 7" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<ellipse cx="-7" cy="5.5" rx="2.2" ry="1.4" fill="{PUSHTI}"/><ellipse cx="7" cy="5.5" rx="2.2" ry="1.4" fill="{PUSHTI}"/></g>')


def _surat(x, y, ich, eni=52, boyi=58):
    """Devordagi ramkali surat. (x, y) — markazi."""
    return (f'<g transform="translate({x} {y})"><path d="M-8 {-boyi / 2} L0 {-boyi / 2 - 12} L8 {-boyi / 2}" fill="none" stroke="{SIYOH}" stroke-width="2"/>'
            f'<circle cx="0" cy="{-boyi / 2 - 12}" r="2.2" fill="{SIYOH}"/>'
            f'<rect x="{-eni / 2}" y="{-boyi / 2}" width="{eni}" height="{boyi}" rx="4" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{-eni / 2 + 6}" y="{-boyi / 2 + 6}" width="{eni - 12}" height="{boyi - 12}" rx="2" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'{ich}</g>')


@sahna('j_ism3', 2)
def j_ism3_2():
    """Oila aʼzolarining ismlari: ona otani koʻrsatib soʻraydi (pufakda otaning yuzi va soʻroq), bola otaga qarab
    aytadi; ota qoʻl silkitadi. Soʻng devordagi buvining suratini koʻrsatib soʻraydi, bola aytadi."""
    s = Sahna(12)
    OX, BX, TX = 70, 186, 282
    SUR = (150, 70)
    ona = Ona(s, OX, k=1.0).kul(0, 99).gapir(4, 14, qadam=4, kalit=False).gapir(52, 62, qadam=4, kalit=False)
    ona.qara(6, 0, yol={0: (6, 0), 2: (7, -4), 24: (7, -4), 28: (6, 0), 46: (6, 0), 50: (6, -5), 92: (6, -5), 96: (6, 0), 100: (6, 0)})
    e = lambda v: _koz_ostida(ona, 'ong', v)
    ona.qol('ong', 'dam', {0: 'dam', 48: 'dam', 53: e((SUR[0] - 6, SUR[1] + 20)),
                           68: e((SUR[0] - 6, SUR[1] + 20)), 73: 'dam', 100: 'dam'})
    bola = _bola(s, BX).kul(0, 99).gapir(26, 36, qadam=4, kalit=False).gapir(72, 82, qadam=4, kalit=False).qis(44)
    bola.qara(6, 0, yol={0: (-6, 0), 14: (-6, 0), 18: (6, -2), 44: (6, -2), 48: (-4, -6), 92: (-4, -6), 96: (-6, 0), 100: (-6, 0)})
    b = lambda yon, v: _koz_ostida(bola, yon, v)
    bola.qol('ong', 'dam', {0: 'dam', 22: 'dam', 27: b('ong', (TX - 10, 140)), 40: b('ong', (TX - 10, 140)), 45: 'dam', 100: 'dam'})
    bola.qol('ch', b('ch', SUR), {0: 'dam', 68: 'dam', 73: b('ch', SUR), 86: b('ch', SUR), 91: 'dam', 100: 'dam'})
    ota = Ota(s, TX, k=0.94).qara(-5, 2).kul(0, 99).qis(60)
    silk = {0: 'dam', 26: 'dam', 30: (-40, -128)}
    for i in range(4):
        silk[33 + i * 3], silk[34.5 + i * 3] = (-46, -132), (-34, -130)
    silk.update({46: (-40, -128), 50: 'dam', 100: 'dam'})
    ota.qol('ch', 'dam', silk)
    sorov = lambda ich: _gap(ich, _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=30)
    return s.svg(_surat(*SUR, _buvi_yuz(1.3)) + soya(OX, 52) + ona.chiz() + soya(BX, 24) + bola.chiz() + soya(TX, 30) + ota.chiz()
                 + pufak(92, 40, 74, 48, dum=(-12, 44), ich=sorov(_ota_yuz(1.05)), style=s.mayin((4, 26), kalit=False))
                 + pufak(92, 40, 74, 48, dum=(-12, 44), ich=sorov(_buvi_yuz(0.95)), style=s.mayin((50, 72), kalit=False))
                 + pufak(232, 64, 54, 48, dum=(-28, 44), ich=_ota_yuz(1.15), style=s.mayin((26, 48), kalit=False))
                 + pufak(232, 64, 54, 48, dum=(-28, 44), ich=_buvi_yuz(1.0), style=s.mayin((72, 96)))
                 + _nigoh(bola, TX - 18, 128, s.mayin((22, 44), kalit=False), qisqa=14)
                 + _nigoh(bola, SUR[0] + 16, SUR[1] + 24, s.mayin((68, 92)), qisqa=12)
                 + chaqna(s, [(SUR[0] + 30, SUR[1] - 26, 0.7)], 76, 92))


@sahna('j_ism3', 3)
def j_ism3_3():
    """Tanishish oʻyini: bola qoʻl silkitib «Salom, mening ismim …» deydi (pufakda oʻz yuzi), qiz ham shunday
    javob beradi (uning yuzi). Soʻng ikkalasi qoʻl berib koʻrishadi. Ona chetda kuzatib turadi."""
    s = Sahna(11)
    OX, BX, QX = 62, 176, 256
    ona = Ona(s, OX, k=1.0).qara(6, 3).kul(0, 99).qis(30, 70)
    bola = _bola(s, BX).qara(5, 1).kul(0, 99).gapir(6, 18, qadam=4, kalit=False).qis(50)
    qiz = _ortoq(s, QX).qara(-5, 1).kul(0, 99).gapir(28, 40, qadam=4, kalit=False).qis(14, 80)
    MID = ((BX + QX) / 2, 200)

    def silkit(odam, yon, a, b):
        z = -1 if yon == 'ch' else 1
        yol = {0: 'dam', a - 4: 'dam', a: (z * 34, -124)}
        t = a
        while t + 3 < b:
            yol[t + 1.5], yol[t + 3] = (z * 38, -124), (z * 28, -125)
            t += 3
        yol[b], yol[b + 4] = (z * 34, -124), 'dam'
        return yol
    qol_b = _koz_ostida(bola, 'ong', MID)
    qol_q = _koz_ostida(qiz, 'ch', MID)
    silk = lambda v, d: (v[0], v[1] + d)
    yb = silkit(bola, 'ong', 4, 18)
    yb.update({52: 'dam', 58: qol_b, 62: silk(qol_b, 4), 66: qol_b, 70: silk(qol_b, 4), 74: qol_b, 82: qol_b, 88: 'dam', 100: 'dam'})
    bola.qol('ong', qol_b, yb)
    yq = silkit(qiz, 'ch', 26, 40)
    yq.update({52: 'dam', 58: qol_q, 62: silk(qol_q, 4), 66: qol_q, 70: silk(qol_q, 4), 74: qol_q, 82: qol_q, 88: 'dam', 100: 'dam'})
    qiz.qol('ch', qol_q, yq)
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 24) + bola.chiz() + soya(QX, 24) + qiz.chiz()
                 + pufak(130, 66, 52, 48, dum=(26, 44), ich=_bola_yuz(1.15), style=s.mayin((4, 30), kalit=False))
                 + pufak(300, 66, 52, 48, dum=(-26, 44), ich=_bola_yuz(1.15, soch='qiz'), style=s.mayin((26, 52), kalit=False))
                 + chaqna(s, [(MID[0] - 12, MID[1] - 26, 0.7), (MID[0] + 14, MID[1] - 30, 0.6)], 60, 80)
                 + yurak(MID[0], 118, 1.0, s.suz(76, 96, dy=-16, kalit=False)))


# ---------------- t_tosiq: Toʻsiqli yoʻl ----------------

TS_YOSTIQ, TS_LENTA, TS_STUL = 124, (164, 214), 252


def _stul(x, y=YER, rang=TANA, style=''):
    """Suyanchiqli stul (yon tomondan, suyanchigʻi chapda). (x, y) — oyoqlari orasining yerdagi oʻrtasi."""
    o = 18
    return (f'<g transform="translate({x} {y})"><g {style}>'
            + ''.join(f'<rect x="{dx - 2.5}" y="-38" width="5" height="38" rx="2" fill="{rang}" stroke="{SIYOH}" stroke-width="2"/>' for dx in (-o, o))
            + f'<rect x="{-o - 3}" y="-82" width="6" height="46" rx="2.5" fill="{rang}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{-o - 3}" y="-76" width="14" height="22" rx="3" fill="{rang}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{-o - 5}" y="-42" width="{2 * o + 10}" height="7" rx="3" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/></g></g>')


def _lenta(x0, x1, style=''):
    """Polga yopishtirilgan rangli lenta (yon tomondan yupqa chiziq)."""
    return (f'<path d="M{x0} {YER - 2} H{x1}" stroke="{SIYOH}" stroke-width="7.5" stroke-linecap="round" {style}/>'
            f'<path d="M{x0} {YER - 2} H{x1}" stroke="{QUYOSH}" stroke-width="3.8" stroke-linecap="round" {style}/>')


def _pol_yostiq(x, style=''):
    """Polda yotgan yostiq (ustidan sakraladi)."""
    return yostiqcha(x, YER - 11, 46, 22, rang=QALB, style=style)


def _bekat_belgilar():
    """Pufak uchun: yostiq → lenta → stul (yoʻl tartibi)."""
    yo = yostiqcha(0, 0, 22, 12, rang=QALB)
    le = f'<path d="M-9 3 H9" stroke="{SIYOH}" stroke-width="6" stroke-linecap="round"/><path d="M-9 3 H9" stroke="{QUYOSH}" stroke-width="3" stroke-linecap="round"/>'
    st = f'<g transform="scale(0.36) translate(0 40)">{_stul(0, 0)}</g>'
    o = lambda: _strelka('M-5 0 H3', (5, 0), 0)
    return _gap(yo, o(), le, o(), st, oraliq=18)


@sahna('t_tosiq', 1)
def t_tosiq_1():
    """Bekatlar yasash: ona qoʻlidagi yostiqni polga qoʻyadi, soʻng lentani polga choʻzib yopishtiradi, stulni
    surib qoʻyadi. Bola kutib turadi va quvonib sakraydi; nuqtali yoʻl bekatlardan oʻtadi."""
    s = Sahna(12)
    OX, BX = 64, 304
    EG = 22
    ona = Ona(s, OX, k=1.0).qara(5, 4).kul(0, 99)
    ona.egil(0, {0: 0, 6: 0, 14: EG, 22: EG, 28: 0, 34: 0, 40: EG, 56: EG, 62: 0, 100: 0})
    e = lambda yon, x, y: _yetkaz(ona, yon, _egik(ona, x, y, EG))
    quch_ch, quch_ong = (-14, -66), (14, -66)
    joy = (TS_YOSTIQ, YER - 11)
    ona.qol('ch', 'dam', {0: quch_ch, 6: quch_ch, 14: e('ch', joy[0] - 20, joy[1] - 4), 20: e('ch', joy[0] - 20, joy[1] - 4), 26: 'dam', 100: 'dam'})
    lenta_bosh = (TS_LENTA[0] - 30, YER - 8)
    ona.qol('ong', 'dam', {0: quch_ong, 6: quch_ong, 14: e('ong', joy[0] + 20, joy[1] - 4), 20: e('ong', joy[0] + 20, joy[1] - 4), 26: 'dam', 36: 'dam',
                              42: e('ong', *lenta_bosh), 54: e('ong', lenta_bosh[0] + 8, lenta_bosh[1]), 60: 'dam', 100: 'dam'})
    qolda = ona.sahnaga(0, -66)
    yostiq_yol = {0: qolda, 6: qolda, 14: joy, 100: joy}
    yostiq = (f'<g {s.harakat(O(1), {0: O(0), 3: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease="linear")}><g {s.yur(joy, yostiq_yol)}>'
              f'{yostiqcha(0, 0, 46, 22, rang=QALB)}</g></g>')
    lenta_st = s.harakat('stroke-dasharray:80 80;stroke-dashoffset:0', {0: 'stroke-dasharray:80 80;stroke-dashoffset:80', 42: 'stroke-dasharray:80 80;stroke-dashoffset:80',
                                                                     56: 'stroke-dasharray:80 80;stroke-dashoffset:0', 100: 'stroke-dasharray:80 80;stroke-dashoffset:0'}, ease='linear')
    stul = _stul(TS_STUL, style=s.harakat(T('none'), {0: T('translateY(-40px)') + ';opacity:0', 60: T('translateY(-40px)') + ';opacity:0',
                                                       66: T('none') + ';opacity:1', 70: T('translateY(-4px)') + ';opacity:1', 73: T('none') + ';opacity:1',
                                                       100: T('none') + ';opacity:1'}))
    bola = _bola(s, BX).qara(-6, 3).kul(0, 99).qis(30)
    bola.qism('butun', s.sakra(76, 88, dy=-10, eni=4))
    yol = f'<path d="M{TS_YOSTIQ - 34} {YER - 30} Q{TS_YOSTIQ} {YER - 70} {TS_YOSTIQ + 34} {YER - 24} L{TS_LENTA[1]} {YER - 24} Q{TS_STUL} {YER - 20} {TS_STUL + 2} {YER - 20}" fill="none" stroke="{KULRANG}" stroke-width="2.4" stroke-dasharray="4 6" stroke-linecap="round"/>'
    return s.svg(_lenta(*TS_LENTA, style=lenta_st) + stul + soya(OX, 52) + ona.chiz(qolsiz=('ch', 'ong')) + ona.qol_svg('ch') + yostiq + ona.qol_svg('ong')
                 + soya(BX, 24) + bola.chiz()
                 + f'<g {s.mayin((72, 98))}>{yol}</g>'
                 + pufak(200, 60, 96, 44, dum=(70, 40), ich=_bekat_belgilar(), style=s.mayin((72, 98))))


def _tosiq_otish(s, odam, x0, boshla, qol_yoy=None, qol_tepa=None, baland=30):
    """Toʻsiqli yoʻldan oʻtish: x0 dan yuradi, yostiq ustidan sakraydi, lentada qoʻllarini yoyib yuradi.
    boshla — foiz. Qaytaradi: (tashqi, sakrash) uslublari; qoʻllar shu yerda beriladi."""
    a = boshla
    yb, yx = TS_YOSTIQ - 30 - x0, TS_YOSTIQ + 28 - x0           # sakrashdan oldin va keyin (nisbiy)
    lx0, lx1 = TS_LENTA[0] - x0, TS_LENTA[1] + 4 - x0
    tashqi = _yur_yol(s, odam, [(a, a + 8, 0, yb), (a + 22, a + 24, yx, lx0), (a + 24, a + 46, lx0, lx1)], kalit=(lx0 + 20, 0), qadam_px=14,
                      tepish={'ch': {a + 9: -28, a + 19: -28, a + 21: 0}, 'ong': {a + 9: 24, a + 19: 24, a + 21: 0}})
    sakra = s.harakat(T('none'), {0: T('none'), a + 8: T('none'), a + 14: T(f'translateY({-baland}px)'), a + 20: T('none'), 100: T('none')})
    z = qol_yoy or ((-44, -100), (44, -100))
    tepa = qol_tepa or ((-28, -122), (28, -122))
    for i, yon in enumerate(('ch', 'ong')):
        odam.qol(yon, z[i], {0: 'dam', a + 6: 'dam', a + 10: tepa[i], a + 18: tepa[i], a + 23: z[i], a + 46: z[i], a + 50: 'dam', 100: 'dam'})
    return tashqi, sakra


@sahna('t_tosiq', 2)
def t_tosiq_2():
    """Bola avval yoʻlni qoʻli bilan koʻrsatib aytadi (pufakda: yostiq → lenta → stul), soʻng oʻtadi: yostiq
    ustidan sakraydi, lentada qoʻllarini yoyib yuradi. Ona chetda turib qarsak chaladi."""
    s = Sahna(12)
    BX, OX = 52, 300
    ona = Ona(s, OX, k=0.9, holat='tik').qara(-6, 4).kul(0, 99).qis(20)
    chapak(ona, 82, 96, marta=2, y=-72, keng=20, kalit_birga=True)
    bola = _bola(s, BX).kul(0, 99).gapir(6, 26, qadam=5, kalit=False)
    bola.qara(5, 2, yol={0: (4, 2), 6: (6, 4), 14: (7, 5), 22: (6, 2), 30: (4, 2), 100: (4, 2)})
    tashqi, sakra = _tosiq_otish(s, bola, BX, 34)
    # koʻrsatish: oʻng qoʻl yoʻl boʻylab yuradi (bekatdan bekatga)
    ong = dict(bola._kaft['ong'][1])
    ong.update({0: 'dam', 4: (44, -92), 12: (44, -86), 20: (44, -80), 26: (44, -84), 30: 'dam'})
    bola.qol('ong', bola._kaft['ong'][0], dict(sorted(ong.items())))
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 93: O(1), 97: O(0), 100: O(0)}, ease='linear')
    bola_g = f'<g {yangila}><g {tashqi}>{soya(BX, 24)}<g {sakra}>{bola.chiz()}</g></g></g>'
    return s.svg(_lenta(*TS_LENTA) + _pol_yostiq(TS_YOSTIQ) + _stul(TS_STUL) + soya(OX, 40) + ona.chiz() + bola_g
                 + pufak(118, 70, 96, 44, dum=(-56, 42), ich=_bekat_belgilar(), style=s.mayin((4, 32), kalit=False))
                 + chaqna(s, [(TS_LENTA[1] + 14, 108, 0.8)], 80, 94))


@sahna('t_tosiq', 3)
def t_tosiq_3():
    """Navbat onada: ona ham yostiq ustidan sakraydi va lentada qoʻllarini yoyib yuradi. Bola chetda qarsak chalib
    kuladi."""
    s = Sahna(12)
    OX, BX = 54, 302
    ona = Ona(s, OX, k=0.86, holat='tik').kul(0, 99).qara(5, 3)
    ona.SON = (10, -30)
    tashqi, sakra = _tosiq_otish(s, ona, OX, 10, qol_yoy=((-66, -100), (66, -100)), qol_tepa=((-44, -150), (44, -150)), baland=26)
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 93: O(1), 97: O(0), 100: O(0)}, ease='linear')
    ona_g = f'<g {yangila}><g {tashqi}>{soya(OX, 38)}<g {sakra}>{ona.chiz()}</g></g></g>'
    bola = _bola(s, BX).qara(-6, 2).kul(0, 99)
    bola.qatlam('ogiz_ochiq', (30, 40), (62, 72), kalit=False)
    chapak(bola, 28, 44, marta=3, y=-84, keng=18, kalit_birga=True)
    bola.qism('butun', s.sakra(64, 76, dy=-8, eni=4))
    return s.svg(_lenta(*TS_LENTA) + _pol_yostiq(TS_YOSTIQ) + _stul(TS_STUL) + ona_g + soya(BX, 24) + bola.chiz()
                 + chaqna(s, [(TS_YOSTIQ, 150, 0.8)], 24, 38) + yurak(BX - 34, 120, 1.0, s.suz(64, 90, dy=-16, kalit=False)))
