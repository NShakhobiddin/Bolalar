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
from .y12_24 import _egik, _strelka, _sorov_belgi, _nigoh, _chizish, _mum, _qalam_yoli, MUM_UCH, _doira_nuqtalar
from .y24_36 import (_yetkaz, _gap, _yur_yol, _stol, _hovli, _quyosh, _bayroqcha, _sakrat, _hafta, _besh_daqiqa,
                     _taqiqli, _xafa_yuz, _mushuk_belgi, _tomchilar, _puf, _olma, _dasturxon, _uy_belgi, DX_STOL)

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
        ch[45 + kech / 4], ong[45 + kech / 4] = 'dam', 'dam'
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
    BX, OX = 52, 286                                 # ona toʻliq kadrda (oʻng chetdan kesilmaydi)
    ona = Ona(s, OX, k=0.88, holat='tik').qara(-6, 4).kul(0, 99).qis(20)
    chapak(ona, 82, 96, marta=2, y=-72, kalit_birga=True)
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
    chapak(bola, 28, 44, marta=3, y=-84, kalit_birga=True)
    bola.qism('butun', s.sakra(64, 76, dy=-8, eni=4))
    return s.svg(_lenta(*TS_LENTA) + _pol_yostiq(TS_YOSTIQ) + _stul(TS_STUL) + ona_g + soya(BX, 24) + bola.chiz()
                 + chaqna(s, [(TS_YOSTIQ, 150, 0.8)], 24, 38) + yurak(BX - 34, 120, 1.0, s.suz(64, 90, dy=-16, kalit=False)))


# ---------------- t_toplar: Toʻp otish va ilish ----------------

def _uchish(s, kalit, bolaklar, n=8):
    """Toʻp parvozi: bolaklar [(t0, t1, A, B, h)] — t0..t1 da A dan B ga, h px balandlikdagi yoy boʻylab
    (h=0 — toʻgʻri chiziq). Orada toʻp oxirgi nuqtada turadi. Translate uslubi (chiziqli)."""
    f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px)')
    k = {}
    for t0, t1, A, B, h in bolaklar:
        for i in range(n + 1):
            u = i / n
            x = A[0] + (B[0] - A[0]) * u
            y = A[1] + (B[1] - A[1]) * u - 4 * h * u * (1 - u)
            k[round(t0 + (t1 - t0) * u, 2)] = f((x, y))
    tartib = sorted(k)
    k.setdefault(0, k[tartib[0]])
    k.setdefault(100, k[tartib[-1]])
    return s.harakat(f(kalit), k, origin='0 0', ease='linear')


def _ushlash(odam, markaz, r, yon_kadr, z=1):
    """Toʻpni ikki qoʻllab ushlash nuqtalari (mahalliy): markaz — toʻp markazi (sahnada)."""
    v = odam.mahalliy(*markaz)
    return (v[0] - r / odam.k - 2, v[1] + 2), (v[0] + r / odam.k + 2, v[1] + 2)


@sahna('t_toplar', 1)
def t_toplar_1():
    """Bir-biriga katta toʻp otish (1–2 metr): bola koʻkragidan ikki qoʻllab onaga otadi, ona ushlaydi va qaytarib
    otadi, bola qoʻllarini ochib ilib oladi. Polda masofa nuqtali strelka bilan."""
    s = Sahna(9)
    OX, BX, R = 82, 248, 15
    ona = Ona(s, OX, k=1.0).qara(6, 0).kul(0, 99).qis(60)
    bola = _bola(s, BX).qara(-6, 0).kul(0, 99).qis(20)
    bq = bola.sahnaga(0, -80)                              # bolaning koʻkragi oldidagi toʻp
    oq = ona.sahnaga(8, -80)                               # onaning qoʻlidagi toʻp
    ilish = (bq[0] - 22, bq[1] - 18)                       # bola ilib oladigan nuqta
    B = lambda c: _ushlash(bola, c, R, None)
    Om = lambda c: _ushlash(ona, c, R, None)
    bb, ba, bi = B(bq), B((bq[0] - 12, bq[1] - 20)), B(ilish)
    oo = Om(oq)
    for i, yon in enumerate(('ch', 'ong')):
        bola.qol(yon, bb[i], {0: bb[i], 6: bb[i], 12: ba[i], 15: 'dam', 52: 'dam', 60: (bi[i][0] - 8 * (1 - 2 * i), bi[i][1]), 66: bi[i], 74: bb[i], 100: bb[i]})
        ona.qol(yon, oo[i], {0: 'dam', 12: (oo[i][0] + 10, oo[i][1] - 6), 24: oo[i], 40: oo[i], 46: (oo[i][0] + 8, oo[i][1] - 10), 50: 'dam', 100: 'dam'})
    top_st = _uchish(s, bq, [(0, 12, bq, bq, 0), (12, 24, (bq[0] - 12, bq[1] - 20), oq, 40), (24, 42, oq, oq, 0),
                             (44, 66, (oq[0] + 6, oq[1] - 8), ilish, 46), (66, 74, ilish, bq, 0), (74, 100, bq, bq, 0)])
    masofa = nuqtali(OX + 56, YER - 6, BX - 32, YER - 6, strelka='ikki', style=f'style="opacity:0.8"')
    return s.svg(masofa + soya(OX, 52) + ona.chiz(qolsiz=('ch', 'ong')) + ona.qol_svg('ch') + soya(BX, 24) + bola.chiz(qolsiz=('ch', 'ong'))
                 + bola.qol_svg('ch') + f'<g {top_st}>{top(0, 0, R)}</g>' + ona.qol_svg('ong') + bola.qol_svg('ong')
                 + chaqna(s, [(oq[0], oq[1] - 26, 0.7)], 22, 34) + chaqna(s, [(ilish[0], ilish[1] - 26, 0.7)], 64, 78))


@sahna('t_toplar', 2)
def t_toplar_2():
    """Uddalasa qiyinlashtirish: bola orqaga yurib masofani uzaytiradi (nuqtali strelka choʻziladi). Ona katta
    toʻpni yerga qoʻyib, kichikroq toʻp bilan otadi; bola ilib olib, qaytarib otadi."""
    s = Sahna(11)
    OX, BX0, D, R = 82, 222, 52, 9
    BX = BX0 + D
    ona = Ona(s, OX, k=1.0).qara(6, 0).kul(0, 99).gapir(4, 14, qadam=4, kalit=False).qis(80)
    bola = _bola(s, BX0).qara(-6, 0).kul(0, 99).qis(30)
    yur = _yur_yol(s, bola, [(4, 24, 0, D)], kalit=(D, 0), qadam_px=14)
    # endi bola D ga surilgan: mahalliy nuqtalar surilmagan bola uchun, sahna nuqtalari esa D qoʻshib hisoblanadi
    joyda = lambda c: (c[0] - D, c[1])
    oq = ona.sahnaga(8, -80)
    bq = (BX + 0, YER - 80 * BK)
    ilish = (bq[0] - 14, bq[1] - 5)
    B = lambda c: _ushlash(bola, joyda(c), R, None)
    O_ = lambda c: _ushlash(ona, c, R, None)
    bi, bb, ba = B(ilish), B(bq), B((bq[0] - 12, bq[1] - 20))
    oo = O_(oq)
    silk = {0: 'dam', 2: (52, -104), 6: (62, -100), 10: (52, -104), 14: (62, -100), 18: 'dam'}
    for i, yon in enumerate(('ch', 'ong')):
        k = {0: 'dam', 26: 'dam', 30: oo[i], 36: oo[i], 40: (oo[i][0] + 8, oo[i][1] - 10), 44: 'dam', 66: 'dam', 78: oo[i], 86: oo[i], 92: 'dam', 100: 'dam'}
        if yon == 'ong':
            k.update(silk)
        ona.qol(yon, oo[i], dict(sorted(k.items())))
        bola.qol(yon, bi[i], {0: 'dam', 34: 'dam', 42: (bi[i][0] - 6 * (1 - 2 * i), bi[i][1]), 52: bi[i], 58: bb[i], 62: bb[i], 66: ba[i], 69: 'dam', 100: 'dam'})
    top_st = _uchish(s, oq, [(0, 30, oq, oq, 0), (40, 52, (oq[0] + 6, oq[1] - 8), ilish, 44), (52, 58, ilish, bq, 0), (58, 66, bq, bq, 0),
                             (66, 78, (bq[0] - 12, bq[1] - 20), oq, 40), (78, 100, oq, oq, 0)])
    kichik = f'<g {s.harakat(O(1), {0: O(0), 26: O(0), 28: O(1), 100: O(1)}, ease="step-end")}><g {top_st}>{top(0, 0, R)}</g></g>'
    katta = top(OX - 58, YER - 15, 15)
    qisqa = nuqtali(OX + 56, YER - 6, BX0 - 32, YER - 6, strelka='ikki', style=s.korin((0, 20), kalit=False))
    uzun = nuqtali(OX + 56, YER - 6, BX - 32, YER - 6, strelka='ikki', style=s.korin((20, 100)))
    return s.svg(qisqa + uzun + katta + soya(OX, 52) + ona.chiz(qolsiz=('ch', 'ong')) + ona.qol_svg('ch')
                 + f'<g {yur}>{soya(BX0, 24)}{bola.chiz(qolsiz=("ch", "ong"))}{bola.qol_svg("ch")}</g>'
                 + kichik + ona.qol_svg('ong') + f'<g {yur}>{bola.qol_svg("ong")}</g>'
                 + chaqna(s, [(ilish[0], ilish[1] - 22, 0.7)], 50, 64) + chaqna(s, [(oq[0], oq[1] - 24, 0.7)], 76, 90))


@sahna('t_toplar', 3)
def t_toplar_3():
    """Yerga urib ilish va devorga otib ilish: bola toʻpni polga uradi, sakrab qaytganini ikki qoʻllab ushlaydi
    (ikki marta). Soʻng devorga otadi, qaytganini ilib oladi. Ona qarsak chaladi."""
    s = Sahna(11)
    OX, BX, R = 60, 196, 13
    DEVOR = 292
    ona = Ona(s, OX, k=1.0).qara(6, 3).kul(0, 99).qis(30)
    chapak(ona, 80, 94, marta=2, y=-84, kalit_birga=True)
    bola = _bola(s, BX).qara(2, 4).kul(0, 99).qis(44)
    bq = bola.sahnaga(0, -78)
    pol = (bq[0] + 2, YER - R)
    dv = (DEVOR - R - 2, bq[1] - 22)
    ilish = (bq[0] + 12, bq[1] - 4)
    B = lambda c: _ushlash(bola, c, R, None)
    bb, bp, bi = B(bq), B((bq[0], bq[1] + 12)), B(ilish)
    otish = B((bq[0] + 14, bq[1] - 16))
    for i, yon in enumerate(('ch', 'ong')):
        k = {0: bb[i]}
        for t0 in (4, 22):
            k[t0], k[t0 + 4], k[t0 + 7], k[t0 + 14] = bb[i], bp[i], (bp[i][0] - 2 * (1 - 2 * i), bp[i][1] - 6), bb[i]
        k.update({42: bb[i], 48: otish[i], 51: 'dam', 60: 'dam', 68: (bi[i][0] + 6 * (2 * i - 1), bi[i][1]), 74: bi[i], 80: bb[i], 100: bb[i]})
        bola.qol(yon, bb[i], k)
    bolak = []
    for t0 in (4, 22):
        bolak += [(t0, t0 + 4, bq, bq, 0), (t0 + 4, t0 + 8, (bq[0] + 1, bq[1] + 12), pol, 0), (t0 + 8, t0 + 14, pol, bq, 0)]
    bolak += [(40, 48, bq, bq, 0), (48, 60, (bq[0] + 14, bq[1] - 16), dv, 14), (60, 74, dv, ilish, 20), (74, 80, ilish, bq, 0), (80, 100, bq, bq, 0)]
    top_st = _uchish(s, bq, bolak, n=6)
    ezil = s.harakat(T('none'), {0: T('none'), 11.5: T('none'), 12: T('scale(1.15,0.82)'), 13: T('none'), 29.5: T('none'), 30: T('scale(1.15,0.82)'),
                                 31: T('none'), 59.5: T('none'), 60: T('scale(0.82,1.12)'), 61: T('none'), 100: T('none')})
    devor = (f'<rect x="{DEVOR}" y="40" width="{ENI - DEVOR + 4}" height="{YER - 40}" fill="{MUHIT_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
             + ''.join(f'<path d="M{DEVOR} {y} H{ENI}" stroke="{SIYOH}" stroke-width="1.4" opacity="0.25"/>' for y in range(70, YER, 30)))
    zarb = ''.join(f'<g {s.korin((t, t + 5), kalit=False)}><path d="M{pol[0] - 18} {YER - 4} l-6 -4 M{pol[0] + 18} {YER - 4} l6 -4" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/></g>'
                   for t in (11, 29))
    zarb += f'<g {s.korin((59, 64), kalit=False)}><path d="M{DEVOR - 4} {dv[1] - 18} l-6 -5 M{DEVOR - 4} {dv[1] + 18} l-6 5" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/></g>'
    return s.svg(devor + soya(OX, 52) + ona.chiz() + soya(BX, 24) + bola.chiz(qolsiz=('ch', 'ong')) + bola.qol_svg('ch')
                 + f'<g {top_st}><g {ezil}>{top(0, 0, R)}</g></g>' + bola.qol_svg('ong') + zarb
                 + chaqna(s, [(ilish[0] + 4, ilish[1] - 26, 0.7)], 74, 88))


# ---------------- t_qaychi: Qaychi bilan qirqish ----------------

def _qaychi(s=None, kesish=(), kalit_ochiq=False, k=1.0):
    """Bolalar qaychisi (uchi toʻmtoq, dastasi rangli): (0, 0) — oʻq, tigʻlari yuqori-chapga, dastalari pastki-oʻngda.
    kesish: qirqish lahzalari (foiz) — oldin ochiladi, shu lahzada yopiladi."""
    def tig(z):
        return (f'<path d="M0 0 L{-17 + z * 1.5:.1f} {-15 - z * 1.5:.1f} Q{-19 + z:.1f} {-18 - z:.1f} {-16 - z:.1f} {-18 + z:.1f} L{2 * z:.1f} {-2 * z + 0.5:.1f} Z" '
                f'fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>')
    dasta = lambda cx, cy, rang: (f'<ellipse cx="{cx}" cy="{cy}" rx="5.5" ry="4.2" fill="none" stroke="{SIYOH}" stroke-width="5"/>'
                                  f'<ellipse cx="{cx}" cy="{cy}" rx="5.5" ry="4.2" fill="none" stroke="{rang}" stroke-width="2.8"/>')
    st = ['', '']
    if s and kesish:
        for i, z in enumerate((-1, 1)):
            kad = {0: 0, 100: 0}
            for t in kesish:
                kad[t - 5], kad[t - 2.5], kad[t] = 0, z * 14, 0
            st[i] = s.bur(z * 14 if kalit_ochiq else 0, kad, nuqta=(0, 0))
    return (f'<g transform="scale({k})"><g {st[0]}>{tig(-1)}<path d="M1 1 L7 8" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>{dasta(9, 11, ANOR)}</g>'
            f'<g {st[1]}>{tig(1)}<path d="M1 0 L11 4" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>{dasta(14, 5, ANOR)}</g>'
            f'<circle r="1.8" fill="{KULRANG}"/></g>')


QC_BK, QC_OK = 1.75, 1.45            # yaqin kadr: bola va ona kattalashtirilgan (oyoqlari kadrdan tashqarida)
QC_STOL = 252                        # stolning ust cheti (yaqin kadrda)


def _qc_odamlar(s, BX=222, OX=58, BY=QC_STOL + 104):
    """Yaqin kadr: bola stol ortida, ona chapda yonida. Qaytaradi: (ona, bola)."""
    ona = Ona(s, OX, y=322, k=QC_OK)
    bola = _bola(s, BX, y=BY, k=QC_BK)
    return ona, bola


def _qc_stol():
    return (f'<rect x="-4" y="{QC_STOL}" width="{ENI + 8}" height="{BOYI - QC_STOL + 4}" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M-4 {QC_STOL + 9} H{ENI + 4}" stroke="{SIYOH}" stroke-width="1.6" opacity="0.3"/>')


@sahna('t_qaychi', 1)
def t_qaychi_1():
    """Avval qogʻoz chetini qisqa-qisqa qirqish (yaqin kadr): bola chap qoʻlida qogʻoz tasmasi, oʻngida uchi
    toʻmtoq bolalar qaychisi. Pastki chetdan qisqa kesiklar qiladi (har kesishda qaychi ochilib-yopiladi).
    Ona yonida kuzatib turadi."""
    s = Sahna(11)
    ona, bola = _qc_odamlar(s)
    ona.qara(7, 7).kul(0, 99).qis(40).gapir(84, 92, qadam=4, kalit=False)
    bola.qara(-3, 8).kul(0, 99).qis(60)
    QX0, QX1, QY0, QY1 = 124, 250, 206, 238                 # qogʻoz tasmasi (iyakdan pastda)
    bola.qol('ch', _koz_ostida(bola, 'ch', (QX0 + 3, (QY0 + QY1) / 2)))
    kesiklar = [(236, 14), (220, 32), (204, 50), (188, 68)]
    nuqta = lambda x: (x + 3, QY1 + 8)
    yol = {0: nuqta(kesiklar[0][0] + 14)}
    for x, t_ in kesiklar:
        yol[t_ - 8] = nuqta(x)
        yol[t_ + 2] = nuqta(x)
    yol[84], yol[100] = nuqta(kesiklar[0][0] + 14), nuqta(kesiklar[0][0] + 14)
    QK = 1.9
    kaft = lambda v: _koz_ostida(bola, 'ong', (v[0] + 13 * QK, v[1] + 9 * QK))
    bola.qol('ong', kaft(nuqta(198)), {p: kaft(v) for p, v in yol.items()})
    qaychi = f'<g {s.yur(nuqta(198), yol)}><g transform="rotate(8)">{_qaychi(s, [t_ for _, t_ in kesiklar], kalit_ochiq=True, k=QK)}</g></g>'
    qogoz_ = f'<rect x="{QX0}" y="{QY0}" width="{QX1 - QX0}" height="{QY1 - QY0}" rx="3" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.4"/>'
    kesik = ''.join(f'<path d="M{x} {QY1} V{QY1 - 16}" stroke="{SIYOH}" stroke-width="2.6" {s.korin((t_, 96))}/>' for x, t_ in kesiklar)
    silkit = s.sur((0, 0), {0: (0, 0), 80: (0, 0), 84: (0, -6), 88: (0, 0), 92: (0, -6), 96: (0, 0), 100: (0, 0)})
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol()
                 + bola.qol_svg('ch') + f'<g {silkit}>{qogoz_}{kesik}</g>' + qaychi + bola.qol_svg('ong')
                 + _nigoh(ona, 200, QY1 - 4, s.mayin((4, 80)), qisqa=14)
                 + chaqna(s, [(QX1 + 10, QY0 - 14, 0.9)], 80, 94))


def _aylan(v, gradus):
    a = math.radians(gradus)
    return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))


def _kesik_ochil(s, d, a, b, kalit=True):
    """Kesik chizigʻi (yoʻl `d`) a..b oraligʻida qaychi ortidan asta paydo boʻladi, 96–100 da yoʻqoladi."""
    f = lambda v, o=1: f'stroke-dashoffset:{v:g};opacity:{o}'
    st = s.harakat(f(0), {0: f(100, 0), a: f(100), b: f(0), 95: f(0), 99: f(0, 0), 100: f(100, 0)} if kalit is not None else None, ease='linear')
    return (f'<path d="{d}" pathLength="100" stroke-dasharray="100 100" fill="none" stroke="{SIYOH}" stroke-width="2.6" '
            f'stroke-linecap="round" {st}/>')


@sahna('t_qaychi', 2)
def t_qaychi_2():
    """Keyin toʻgʻri chiziq boʻylab, soʻng egri chiziq: varaqda ikki punktir chiziq. Qaychi oʻng chetdan
    toʻgʻri chiziq boʻylab qirqib boradi (orqasidan kesik qoladi), keyin egri chiziq boʻylab. Ona yonida."""
    s = Sahna(12)
    ona, bola = _qc_odamlar(s)
    ona.qara(8, 8).kul(0, 99).qis(60).gapir(2, 10, qadam=4, kalit=False)
    bola.qara(-3, 8).kul(0, 99).qis(30)
    QX0, QX1, QY0, QY1 = 134, 266, 186, 248
    TY, EY, EA, ED = 214, 236, 4, 30                # toʻgʻri chiziq, egri chiziq: oʻrta, amplituda, toʻlqin uzunligi
    egri = lambda x: EY + EA * math.sin(2 * math.pi * (QX1 - x) / ED)
    OXIR = 166                                      # qaychi shu nuqtagacha qirqadi
    bola.qol('ch', _koz_ostida(bola, 'ch', (QX0 + 3, (QY0 + QY1) / 2)))
    BURCH, QK = -20, 1.6
    qyon = _aylan((13 * QK, 9 * QK), BURCH)
    kaft = lambda v: _koz_ostida(bola, 'ong', (v[0] + qyon[0], v[1] + qyon[1]))
    # qaychi yoʻli: 4–32 toʻgʻri chiziq, 32–40 chetga chiqadi (kesik koʻrinadi), 46–80 egri chiziq, 80–88 yana chetga
    CHET = (QX1 + 16, TY + 14)
    yol, kes = {0: CHET, 2: CHET, 4: (QX1, TY)}, []
    for i in range(1, 8):
        t_ = 4 + i * 4
        yol[t_] = (round(QX1 - (QX1 - OXIR) * i / 7, 1), TY)
        kes.append(t_ - 1)
    yol[40], yol[44], yol[46] = CHET, CHET, (QX1, round(egri(QX1), 1))
    for i in range(1, 18):
        t_ = 46 + i * 2
        x = QX1 - (QX1 - OXIR) * i / 17
        yol[t_] = (round(x, 1), round(egri(x), 1))
        if i % 2 == 0:
            kes.append(t_ - 1)
    yol[88], yol[100] = CHET, CHET
    kalit_n = CHET
    bola.qol('ong', kaft(kalit_n), {p: kaft(v) for p, v in yol.items()})
    qaychi = f'<g {s.yur(kalit_n, yol, boluv=3)}><g transform="rotate({BURCH})">{_qaychi(s, kes, kalit_ochiq=True, k=QK)}</g></g>'
    egri_d = lambda x1, x2: 'M' + ' L'.join(f'{x:.1f} {egri(x):.1f}' for x in range(int(x1), int(x2) - 1, -2))
    varaq = (f'<rect x="{QX0}" y="{QY0}" width="{QX1 - QX0}" height="{QY1 - QY0}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.4"/>'
             f'<path d="M{QX1} {TY} H{QX0 + 12}" stroke="{AQL}" stroke-width="2.6" stroke-dasharray="6 5"/>'
             f'<path d="{egri_d(QX1, QX0 + 12)}" fill="none" stroke="{TANA}" stroke-width="2.6" stroke-dasharray="6 5"/>'
             + _kesik_ochil(s, f'M{QX1} {TY} H{OXIR}', 4, 32) + _kesik_ochil(s, egri_d(QX1, OXIR), 46, 80))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol()
                 + bola.qol_svg('ch') + varaq + qaychi + bola.qol_svg('ong')
                 + _nigoh(ona, 214, TY + 4, s.mayin((4, 94)), qisqa=14)
                 + chaqna(s, [(QX1 - 4, QY0 - 12, 0.9)], 86, 96))


def _poxol(x0, x1, y, h, rang=MUHIT, tish=8):
    """Qirqilgan oʻt: yuqori cheti tishli (zigzag) qirqilgan tasma."""
    nuq = [f'{x0} {y + h}', f'{x0} {y + 5}']
    x = x0
    while x + tish <= x1:
        nuq += [f'{x + tish / 2:g} {y}', f'{x + tish:g} {y + 5}']
        x += tish
    nuq += [f'{x1} {y + 5}', f'{x1} {y + h}']
    return f'<path d="M{" L".join(nuq)} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'


@sahna('t_qaychi', 3)
def t_qaychi_3():
    """Qirqilganlardan applikatsiya: varaqda oldin qirqilgan oʻt (chetli tasma), quyosh va uy devori bor.
    Bola stol ustidan uchburchak tomni olib, uy ustiga qoʻyib bosadi, keyin eshikchani. Soʻng ona qarsak chaladi."""
    s = Sahna(12)
    ona, bola = _qc_odamlar(s)
    ona.qara(8, 6).kul(0, 99).qis(40).gapir(76, 90, qadam=4, kalit=False)
    bola.qara(-2, 7).kul(0, 99).qis(70)
    chapak(ona, 74, 94, marta=3, y=-84, kalit_birga=True)
    VX0, VX1, VY0, VY1 = 142, 250, 190, 250
    bola.qol('ch', _koz_ostida(bola, 'ch', (VX0 + 2, 224)))
    UX, UY, UE, UB = 204, 236, 38, 24                       # uy devori: oʻrta x, pastki y, eni, boʻyi
    tom_joy, eshik_joy = (UX, UY - UB - 8), (UX, UY - 7)
    tom_uyum, eshik_uyum = (262, 262), (284, 258)
    tom = lambda: f'<path d="M-26 8 H26 L0 -10 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
    eshik = lambda: f'<rect x="-6" y="-7" width="12" height="14" rx="2" fill="{AQL}" stroke="{SIYOH}" stroke-width="2"/>'
    BOS = lambda p: (p[0], p[1] + 3)
    dam = (244, 252)
    kaft = {0: dam, 6: dam, 14: tom_uyum, 16: tom_uyum, 30: tom_joy, 32: BOS(tom_joy), 34: tom_joy, 36: BOS(tom_joy), 38: tom_joy,
            46: eshik_uyum, 48: eshik_uyum, 62: eshik_joy, 64: BOS(eshik_joy), 66: eshik_joy, 68: BOS(eshik_joy), 70: eshik_joy,
            78: dam, 100: dam}
    bola.qol('ong', _koz_ostida(bola, 'ong', dam), {p: _koz_ostida(bola, 'ong', v) for p, v in kaft.items()})

    def bolak(chiz, uyum, joy, olish, qoyish):
        yol = {0: uyum, olish: uyum}
        for p in sorted(kaft):
            if olish < p <= qoyish + 8:
                yol[p] = kaft[p]
        yol[qoyish + 8], yol[96] = joy, joy
        surish = s.yur(joy, yol)
        # 96–100: varaqdan yoʻqolib, stol ustida qaytadan paydo boʻladi (takrorlash uchun)
        return (f'<g {s.korin((0, 96))}><g {surish}>{chiz()}</g></g>'
                f'<g {s.korin((96, 99.98), kalit=False)} transform="translate({uyum[0]} {uyum[1]})">{chiz()}</g>')

    varaq = (f'<rect x="{VX0}" y="{VY0}" width="{VX1 - VX0}" height="{VY1 - VY0}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.4"/>'
             f'<circle cx="{VX0 + 20}" cy="{VY0 + 17}" r="9" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/>'
             f'<rect x="{UX - UE / 2}" y="{UY - UB}" width="{UE}" height="{UB}" rx="1.5" fill="{TANA}" stroke="{SIYOH}" stroke-width="2"/>'
             + _poxol(VX0 + 4, VX1 - 4, UY - 6, VY1 - UY + 3))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol()
                 + bola.qol_svg('ch') + varaq
                 + bolak(tom, tom_uyum, tom_joy, 16, 30) + bolak(eshik, eshik_uyum, eshik_joy, 48, 62)
                 + bola.qol_svg('ong')
                 + _nigoh(ona, UX, UY - 22, s.mayin((6, 72)), qisqa=14)
                 + chaqna(s, [(VX1 - 14, VY0 - 10, 1), (VX0 + 46, VY0 - 14, 0.8)], 74, 94))


# ---------------- t_velosiped ----------------

class _DubulgaliOgil(Ogil):
    """Dubulgʻa kiygan oʻgʻil bola: dubulgʻa sochni yopadi, quloq yonida tasma."""

    DUBULGA = AQL

    def _sochlar(self):
        orqa, old = super()._sochlar()
        sw = KONTUR / (self.sk * self.BOSH_K)
        dub = (f'<path d="M-30 -121 Q-33 -163 0 -164 Q33 -163 30 -121 Q27 -134 0 -136 Q-27 -134 -30 -121 Z" fill="{self.DUBULGA}" '
               f'stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
               + ''.join(f'<path d="M{x} -157 Q{x * 1.1:.1f} -150 {x * 1.25:.1f} -143" stroke="{SIYOH}" stroke-width="{2.2 / self.sk:.2f}" '
                         f'stroke-linecap="round" fill="none"/>' for x in (-9, 0, 9))
               + ''.join(f'<path d="M{z * 25} -124 L{z * 21} -108" stroke="{SIYOH}" stroke-width="{2 / self.sk:.2f}" stroke-linecap="round"/>' for z in (-1, 1)))
        return orqa, old + dub


VL_K = BK
VL_RUL = (14, -68)                 # rul dastasi (bola koordinatasida)


def _gildirak(s, cx, cy, r, aylan):
    """Velosiped gʻildiragi: shina, gʻildirak toʻgʻini, aylanuvchi parraklar. aylan — aylanish uslubi."""
    parrak = ''.join(f'<path d="M{r * 0.78 * math.cos(math.radians(a)):.1f} {r * 0.78 * math.sin(math.radians(a)):.1f} '
                     f'L{-r * 0.78 * math.cos(math.radians(a)):.1f} {-r * 0.78 * math.sin(math.radians(a)):.1f}" stroke="{KULRANG}" stroke-width="1.6"/>'
                     for a in (0, 60, 120))
    return (f'<g transform="translate({cx} {cy})"><circle r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="5"/>'
            f'<g {aylan}>{parrak}</g><circle r="3.2" fill="{SIYOH}"/></g>')


def _velosiped(s, aylan='', pedal=False, rang=ANOR):
    """Bolalar velosipedi (yondan, oʻngga qaragan), bola koordinatasida: (0, 0) — egar ostidagi yer nuqtasi.
    pedal=False: pedalsiz muvozanat velosipedi. Qaytaradi: (orqa qism, old qism) — bola ular orasida chiziladi."""
    R, OR, OL = 19, (-26, -19), (34, -19)
    ramka = (f'<path d="M{OR[0]} {OR[1]} L-6 -34 L20 -40" fill="none" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M{OR[0]} {OR[1]} L-6 -34 L20 -40" fill="none" stroke="{rang}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M-4 -34 L-1 -44" stroke="{SIYOH}" stroke-width="4" stroke-linecap="round"/>')
    if pedal:
        ramka += (f'<path d="M-6 -34 L4 -20 L{OR[0]} {OR[1]}" fill="none" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<path d="M-6 -34 L4 -20 L{OR[0]} {OR[1]}" fill="none" stroke="{rang}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<circle cx="4" cy="-20" r="5" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>')
    egar = (f'<path d="M-24 -46 Q-23 -50 -2 -49 Q10 -49 11 -46 Q4 -43 -24 -44 Z" fill="{SIYOH}"/>' if pedal else
            f'<path d="M-15 -46 Q-14 -50 -2 -49 Q10 -49 11 -46 Q4 -43 -15 -44 Z" fill="{SIYOH}"/>')
    rul = (f'<path d="M{OL[0]} {OL[1]} L20 -40 L{VL_RUL[0] + 1} {VL_RUL[1] + 2}" fill="none" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M{OL[0]} {OL[1]} L20 -40 L{VL_RUL[0] + 1} {VL_RUL[1] + 2}" fill="none" stroke="{rang}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M{VL_RUL[0] - 6} {VL_RUL[1]} H{VL_RUL[0] + 8}" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round"/>'
           f'<path d="M{VL_RUL[0] + 2} {VL_RUL[1]} H{VL_RUL[0] + 8}" stroke="{KULRANG}" stroke-width="3.5" stroke-linecap="round"/>')
    orqa = _gildirak(s, *OR, R, aylan) + _gildirak(s, *OL, R, aylan) + ramka + egar
    return orqa, rul


def _vl_aylanish(s, yol, r=19 * VL_K):
    """Gʻildirak aylanishi siljishga mos: yol {foiz: x} — burchak = yoʻl / r."""
    x0 = yol[min(yol)]
    return s.bur(0, {p: (x - x0) / r * 180 / math.pi for p, x in yol.items()}, nuqta=(0, 0), ease='linear')


@sahna('t_velosiped', 1)
def t_velosiped_1():
    """Avval pedalsiz muvozanat velosipedi: dubulgʻali bola egarda oʻtirib, oyoqlari bilan yerdan itarib
    yuradi, keyin oyoqlarini koʻtarib sirgʻanadi. Ona chetda kuzatib, oxirida qarsak chaladi."""
    s = Sahna(12)
    BX, OX = 46, 288
    ona = Ona(s, OX, k=0.86, holat='tik').qara(-7, 4).kul(0, 99).qis(30).gapir(84, 92, qadam=4, kalit=False)
    chapak(ona, 82, 96, marta=2, y=-72, kalit_birga=True)
    bola = _DubulgaliOgil(s, BX, k=VL_K).kul(0, 99).qara(4, 1)
    for yon in ('ch', 'ong'):
        bola.qol(yon, _yetkaz(bola, yon, (VL_RUL[0] - 2 if yon == 'ch' else VL_RUL[0] + 4, VL_RUL[1])))
    # oyoqlar: 4–40 itarish (navbat bilan orqaga), 40–60 sirgʻanish (ikkalasi oldinga koʻtarilgan), 60–80 yana itarish
    ch, ong = {0: 0, 4: 0}, {0: 0, 4: 0}
    for i, t_ in enumerate((4, 13, 22, 31, 60, 70)):
        a, b = (ch, ong) if i % 2 == 0 else (ong, ch)
        a[t_ + 4.5], b[t_ + 4.5] = 26, -8
        a[t_ + 9], b[t_ + 9] = 0, 0
    for d in (ch, ong):
        d[44], d[56] = -24, -24
        d[60], d[80], d[100] = 0, 0, 0
    bola.qism('oyoq_ch', s.bur(-24, ch, nuqta=bola.son('ch')))
    bola.qism('oyoq_ong', s.bur(-24, ong, nuqta=bola.son('ong')))
    X1 = 150
    yol = {0: 0, 4: 0, 40: X1 * 0.42, 60: X1 * 0.7, 80: X1, 100: X1}
    tashqi = s.sur((X1 * 0.56, 0), {p: (v, 0) for p, v in yol.items()}, ease='linear')
    orqa, old = _velosiped(s, _vl_aylanish(s, yol))
    korinish = s.harakat(O(1), {0: O(0), 4: O(1), 90: O(1), 96: O(0), 100: O(0)}, ease='linear')
    vel = f'<g transform="translate({BX} {YER}) scale({VL_K})">'
    bola_g = (f'<g {korinish}><g {tashqi}>{soya(BX + 4, 40)}{vel}{orqa}</g>'
              f'{bola.chiz(orqa_qol=("ch",))}{vel}{old}</g>{bola.qol_svg("ong")}</g></g>')
    return s.svg(_hovli(s, quyosh_x=226) + soya(OX, 40) + ona.chiz() + bola_g
                 + chaqna(s, [(BX + X1 + 10, 150, 0.8)], 82, 94))


VL_PEDAL, VL_KRANK = (4, -20), 8.5


def _pedallar(s, aylan):
    """Pedal krank: (0, 0) — oʻqi; aylan — aylanish uslubi (nuqta=(0, 0))."""
    return (f'<g transform="translate({VL_PEDAL[0]} {VL_PEDAL[1]})"><g {aylan}>'
            f'<path d="M0 {-VL_KRANK} V{VL_KRANK}" stroke="{SIYOH}" stroke-width="3.4" stroke-linecap="round"/>'
            + ''.join(f'<rect x="-5" y="{y - 1.8}" width="10" height="3.6" rx="1.5" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="1.4"/>' for y in (-VL_KRANK, VL_KRANK))
            + '</g></g>')


class _TizzaliOgil(Ogil):
    """Oyoqlari tizzadan bukiladigan bola (son va boldir, `oyoq` bilan nuqtaga): pedal, argʻimchoq."""

    O1, O2 = 24, 22

    def _oyoq_tik(self, yon):
        st = self.p.get('oyoq_' + yon)
        if not isinstance(st, tuple):
            return super()._oyoq_tik(yon)
        sw = KONTUR / self.sk
        hx, hy = self.son(yon)
        ey = hy + self.O1 + self.O2
        poyabzal = (f'<path d="M{hx - 4:g} {ey - 3:g} Q{hx - 5:g} {ey + 4:g} {hx:g} {ey + 4:g} L{hx + 9:g} {ey + 4:g} Q{hx + 12:g} {ey + 3:g} {hx + 10:g} {ey - 1:g} '
                    f'Q{hx + 6:g} {ey - 4:g} {hx + 2:g} {ey - 4:g} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
        return (f'<g {st[0]}>' + kapsula(hx, hy, hx, hy + self.O1, 8.6, TERI, sw)
                + f'<g {st[1]}>' + kapsula(hx, hy + self.O1, hx, ey - 2, 8.6, TERI, sw) + poyabzal + '</g></g>')


class _PedalOgil(_TizzaliOgil, _DubulgaliOgil):
    """Velosipedda pedal aylantiradigan, dubulgʻali bola."""


def _pedal_oyoq(s, bola, a, b, aylana, kalit_burchak=60):
    """Oyoqlar pedalda: a..b foizda `aylana` marta aylanadi (ch va ong qarama-qarshi), tizzalar oldinga.
    Krank aylanish uslubini qaytaradi."""
    nuqta = lambda g: (round(VL_PEDAL[0] + VL_KRANK * math.sin(math.radians(g)), 2), round(VL_PEDAL[1] - VL_KRANK * math.cos(math.radians(g)), 2))
    for yon, siljish, tomon in (('ch', 0, 'ichki'), ('ong', 180, 'tashqi')):
        yol = {0: nuqta(siljish), a: nuqta(siljish)}
        qadam = 12 * aylana
        for i in range(1, qadam + 1):
            yol[round(a + (b - a) * i / qadam, 2)] = nuqta(siljish + 360 * aylana * i / qadam)
        yol[100] = nuqta(siljish)
        bola.oyoq(yon, nuqta(siljish + kalit_burchak), yol, tomon=tomon)
    return s.bur(kalit_burchak, {0: 0, a: 0, b: 360 * aylana, 100: 360 * aylana}, nuqta=(0, 0), ease='linear')


@sahna('t_velosiped', 2)
def t_velosiped_2():
    """Yon gʻildiraklarsiz pedalli velosiped: bola pedal aylantiradi, ona orqasidan egarni ushlab birga yuguradi."""
    s = Sahna(12)
    BX, X1 = 112, 140
    OX = BX - 96                        # ona boshi bolaning dubulgʻasidan ajralib turadi
    ona = Ona(s, OX, k=0.82, holat='tik').qara(5, 4).kul(0, 99).qis(50).gapir(30, 44, qadam=4, kalit=False)
    ona.SON = (10, -30)
    _yur_yol(s, ona, [(4, 86, 0, X1)], qadam_px=24)
    ona.egil(34)
    ona.qol('ong', ona.mahalliy(BX - 22 * VL_K, YER - 47 * VL_K))
    chx, chy = ona.sahnaga(*ona.yelka('ch'))
    ona.qol('ch', ona.mahalliy(chx - 4, chy + 52))
    bola = _PedalOgil(s, BX, k=VL_K).kul(0, 99).qara(4, 1)
    for yon in ('ch', 'ong'):
        bola.qol(yon, _yetkaz(bola, yon, (VL_RUL[0] - 2 if yon == 'ch' else VL_RUL[0] + 4, VL_RUL[1])))
    krank = _pedal_oyoq(s, bola, 4, 86, 4)
    yol = {0: 0, 4: 0, 86: X1, 100: X1}
    tashqi = s.sur((X1 * 0.5, 0), {p: (v, 0) for p, v in yol.items()}, ease='linear')
    orqa, old = _velosiped(s, _vl_aylanish(s, yol), pedal=True)
    korinish = s.harakat(O(1), {0: O(0), 4: O(1), 90: O(1), 96: O(0), 100: O(0)}, ease='linear')
    vel = f'<g transform="translate({BX} {YER}) scale({VL_K})">'
    return s.svg(_hovli(s) + f'<g {korinish}><g {tashqi}>{soya(OX, 34)}{soya(BX + 4, 40)}{ona.chiz(qolsiz=("ong",))}'
                 f'{vel}{orqa}{_pedallar(s, krank)}</g>{bola.chiz(orqa_qol=("ch",))}{vel}{old}</g>{bola.qol_svg("ong")}'
                 f'{ona.qol_svg("ong")}</g></g>')


def _mashina(rang=QALB):
    """Yengil mashina (yondan, chapga qaragan): (0, 0) — gʻildiraklar orasidagi yer nuqtasi."""
    return (f'<path d="M-36 -10 Q-37 -22 -26 -23 L-16 -24 L-8 -36 Q-5 -39 0 -39 L18 -39 Q24 -39 27 -33 L32 -24 Q38 -23 38 -16 L38 -10 Z" '
            f'fill="{rang}" stroke="{SIYOH}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-11 -25 L-5 -34 L5 -34 L5 -25 Z M9 -25 L9 -34 L19 -34 Q22 -34 24 -30 L27 -25 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<rect x="-38" y="-18" width="6" height="4" rx="1.5" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.4"/>'
            + ''.join(f'<circle cx="{x}" cy="-8" r="8" fill="{SIYOH}"/><circle cx="{x}" cy="-8" r="3.4" fill="{KULRANG}"/>' for x in (-20, 22)))


def _vel_belgi():
    """Kichik velosiped belgisi (taqiq ichida): (0, 0) — markaz."""
    g = ''.join(f'<circle cx="{x}" cy="6" r="9" fill="none" stroke="{SIYOH}" stroke-width="3"/>' for x in (-13, 13))
    return g + f'<path d="M-13 6 L-4 -6 L9 -6 L13 6 M-4 -6 L-7 -11 M9 -6 L7 -13 H12" fill="none" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'


def _yol_fon(s, y0=146, y1=176):
    """Orqada avtomobil yoʻli (mashina oʻtib turadi) va undan ajratuvchi buta qatori."""
    yol = (f'<rect x="-4" y="{y0}" width="{ENI + 8}" height="{y1 - y0}" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2.4"/>'
           f'<path d="M0 {(y0 + y1) / 2} H{ENI}" stroke="{OQ}" stroke-width="2.6" stroke-dasharray="14 12"/>')
    mashina = f'<g {s.sur((150, 0), {0: (420, 0), 46: (-80, 0), 100: (-80, 0)}, ease="linear")}><g transform="translate(0 {y1 - 4}) scale(0.9)">{_mashina()}</g></g>'
    buta = ''.join(f'<circle cx="{x}" cy="{y1 + 10}" r="13" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="2.2"/>' for x in range(4, ENI + 20, 22))
    return yol + mashina + f'<rect x="-4" y="{y1 + 8}" width="{ENI + 8}" height="{YER - y1}" fill="{MUHIT_FON}"/>' + buta


@sahna('t_velosiped', 3)
def t_velosiped_3():
    """Faqat yoʻldan uzoq, tekis joyda: bola bogʻda (butalar bilan ajratilgan) dubulgʻada velosiped haydaydi.
    Orqada avtomobil yoʻli, mashina oʻtadi; yoʻl ustida taqiq: velosiped yoʻlda emas. Ona yaqinda kuzatadi."""
    s = Sahna(12)
    BX, OX, X1 = 104, 40, 150
    ona = Ona(s, OX, k=0.86, holat='tik').qara(7, 4).kul(0, 99).qis(30)
    bola = _PedalOgil(s, BX, k=VL_K).kul(0, 99).qara(5, 1)
    for yon in ('ch', 'ong'):
        bola.qol(yon, _yetkaz(bola, yon, (VL_RUL[0] - 2 if yon == 'ch' else VL_RUL[0] + 4, VL_RUL[1])))
    krank = _pedal_oyoq(s, bola, 4, 86, 3)
    yol = {0: 0, 4: 0, 86: X1, 100: X1}
    tashqi = s.sur((X1 * 0.55, 0), {p: (v, 0) for p, v in yol.items()}, ease='linear')
    orqa, old = _velosiped(s, _vl_aylanish(s, yol), pedal=True)
    korinish = s.harakat(O(1), {0: O(0), 4: O(1), 90: O(1), 96: O(0), 100: O(0)}, ease='linear')
    vel = f'<g transform="translate({BX} {YER}) scale({VL_K})">'
    bola_g = (f'<g {korinish}><g {tashqi}>{soya(BX + 4, 40)}{vel}{orqa}{_pedallar(s, krank)}</g>'
              f'{bola.chiz(orqa_qol=("ch",))}{vel}{old}</g>{bola.qol_svg("ong")}</g></g>')
    belgi = f'<g transform="translate(272 100)"><g {s.sakra(20, 64, dy=-4)}>{_vel_belgi()}<g transform="scale(0.62)">{taqiq(0, 0, 40)}</g></g></g>'
    return s.svg(_yol_fon(s) + _quyosh(176, 42, 14, s.bur(0, {0: 0, 100: 45}, ease='linear'))
                 + belgi + soya(OX, 34) + ona.chiz() + bola_g)


# ---------------- t_tirmashish ----------------

TR_X, TR_YARIM, TR_PAG = 214, 38, 30          # narvon markazi, yarim eni, pogʻona oraligʻi
TR_YUMSHOQ = YER - 6                          # yumshoq toʻshama usti


def _yumshoq_toshama(x0=150, x1=300):
    """Yumshoq yer: qalin rezina toʻshama (nuqtali)."""
    nuqta = ''.join(f'<circle cx="{x}" cy="{TR_YUMSHOQ + 5 + (i % 2) * 4}" r="1.6" fill="{SIYOH}" opacity="0.3"/>' for i, x in enumerate(range(x0 + 8, x1 - 4, 11)))
    return f'<rect x="{x0}" y="{TR_YUMSHOQ}" width="{x1 - x0}" height="{YER + 10 - TR_YUMSHOQ}" rx="6" fill="{QALB_FON}" stroke="{SIYOH}" stroke-width="2.4"/>' + nuqta


def _narvon(soni=5, belgi=None):
    """Oʻyin maydonchasi narvoni (oldindan): ikki ustun, pogʻonalar, tepada bayroqcha.
    belgi: {pogʻona: style} — shu pogʻona ustida halqa (oyoq qoʻyiladigan joy)."""
    x0, x1 = TR_X - TR_YARIM, TR_X + TR_YARIM
    tepa = TR_YUMSHOQ - TR_PAG * soni - 14
    ustun = ''.join(f'<rect x="{x - 4}" y="{tepa}" width="8" height="{TR_YUMSHOQ - tepa + 2}" rx="3" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2"/>' for x in (x0, x1))
    pog = ''.join(f'<rect x="{x0}" y="{TR_YUMSHOQ - TR_PAG * i - 3}" width="{2 * TR_YARIM}" height="6" rx="3" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/>' for i in range(1, soni + 1))
    bayroq = (f'<path d="M{x1} {tepa} V{tepa - 26}" stroke="{SIYOH}" stroke-width="2.6"/>'
              f'<path d="M{x1 + 1} {tepa - 26} L{x1 + 20} {tepa - 20} L{x1 + 1} {tepa - 14} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>')
    halqa = ''.join(f'<ellipse cx="{TR_X + 10}" cy="{TR_YUMSHOQ - TR_PAG * i}" rx="14" ry="6" fill="none" stroke="{ANOR}" stroke-width="3" stroke-dasharray="5 3" {st}/>'
                    for i, st in (belgi or {}).items())
    return ustun + pog + bayroq + halqa


def _tirmash(s, bola, bosqichlar, kalit_pog):
    """Bola narvonda pogʻonama-pogʻona chiqadi/tushadi: bosqichlar [(a, b, i0, i1)] — a..b foizda i0 dan i1 pogʻonaga.
    Qoʻllar ustunda (sirpanib), oyoqlar navbat bilan koʻtariladi. Tashqi siljish uslubini qaytaradi."""
    yol = {0: (0, -TR_PAG * bosqichlar[0][2])}
    ch, ong = {0: 0}, {0: 0}
    for a, b, i0, i1 in bosqichlar:
        yol[a] = (0, -TR_PAG * i0)
        ch[a] = ong[a] = 0
        q = abs(i1 - i0)
        d = (b - a) / q
        for j in range(q):
            t_ = a + d * j
            oyoq, boshqa = (ong, ch) if j % 2 == 0 else (ch, ong)
            oyoq[t_ + d * 0.35], boshqa[t_ + d * 0.35] = -18 if oyoq is ong else 18, 0
            yol[t_ + d * 0.35] = (0, -TR_PAG * (i0 + (i1 - i0) * j / q))
            yol[t_ + d] = (0, -TR_PAG * (i0 + (i1 - i0) * (j + 1) / q))
            oyoq[t_ + d] = boshqa[t_ + d] = 0
    yol[100] = (0, -TR_PAG * bosqichlar[-1][3])
    ch[100] = ong[100] = 0
    bola.qism('oyoq_ch', s.bur(0, ch, nuqta=bola.son('ch')))
    bola.qism('oyoq_ong', s.bur(0, ong, nuqta=bola.son('ong')))
    for yon, z in (('ch', -1), ('ong', 1)):
        bola.qol(yon, bola.mahalliy(TR_X + z * TR_YARIM, YER - 100))
    return s.sur((0, -TR_PAG * kalit_pog), yol)


@sahna('t_tirmashish', 1)
def t_tirmashish_1():
    """Bola oʻzi tanlagan balandlikka chiqadi: narvonda pogʻonama-pogʻona ikkinchi pogʻonagacha, pastda yumshoq
    toʻshama. Ona yonida, qoʻllari tayyor turadi, lekin koʻtarib qoʻymaydi. Soʻng bola oʻzi pastga tushadi."""
    s = Sahna(12)
    OX = 122
    ona = Ona(s, OX, k=0.86, holat='tik').qara(7, -3).kul(0, 99).qis(50).gapir(46, 56, qadam=4, kalit=False)
    ona.qol('ong', ona.mahalliy(TR_X - TR_YARIM - 10, 178))       # qoʻli tayyor, lekin bolaga tegmaydi
    bola = _bola(s, TR_X, y=TR_YUMSHOQ).kul(0, 99).qis(40)
    bola.qara(0, -5, yol={0: (0, -5), 40: (0, -5), 46: (-5, 0), 58: (-5, 0), 62: (0, 4), 100: (0, -5)})
    tashqi = _tirmash(s, bola, [(6, 38, 0, 2), (64, 92, 2, 0)], 2)
    return s.svg(daraxt(30, YER, 0.8) + _quyosh(292, 40, 14, s.bur(0, {0: 0, 100: 45}, ease='linear'))
                 + _yumshoq_toshama() + _narvon() + soya(OX, 34) + ona.chiz()
                 + f'<g {tashqi}>{bola.chiz()}</g>'
                 + chaqna(s, [(TR_X + 46, TR_YUMSHOQ - TR_PAG * 2 - 120, 0.9)], 40, 56))


def _undov(k=1.0, rang=SIYOH):
    """Undov belgisi (shakl): (0, 0) — markaz."""
    return (f'<g transform="scale({k})"><path d="M0 -11 V3" stroke="{rang}" stroke-width="4.4" stroke-linecap="round"/>'
            f'<circle cx="0" cy="10" r="2.6" fill="{rang}"/></g>')


def _oyoq_kiyim(k=1.0):
    """Bola oyogʻi (tufli) belgisi, oʻngga qaragan: (0, 0) — markaz."""
    return (f'<g transform="scale({k})"><path d="M-12 -4 Q-14 7 -6 7 L10 7 Q15 6 13 0 Q10 -5 3 -5 L1 -11 L-10 -11 Z" fill="{ANOR}" '
            f'stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/></g>')


@sahna('t_tirmashish', 2)
def t_tirmashish_2():
    """«Ehtiyot boʻl!» oʻrniga: «Oyogʻingni qayerga qoʻyasan?». Ona gapiradi: pufakda avval undov belgisi
    chiziladi va ustiga taqiq tushadi, oʻrniga oyoq va soʻroq chiqadi. Bola oyogʻiga qarab, keyingi pogʻonani
    (halqa) tanlaydi va oʻzi chiqadi; keyin qaytib tushadi."""
    s = Sahna(12)
    OX = 122
    ona = Ona(s, OX, k=0.86, holat='tik').qara(7, -4).kul(0, 99).qis(60).gapir(4, 34, qadam=4, kalit=False)
    ona.qol('ong', ona.mahalliy(TR_X - TR_YARIM - 10, 178))
    bola = _bola(s, TR_X, y=TR_YUMSHOQ).kul(0, 4, 62, 100).qis(30)
    bola.qara(0, -5, yol={0: (-6, -3), 20: (-6, -3), 26: (3, 6), 44: (3, 6), 50: (0, -5), 100: (0, -5)})
    tashqi = _tirmash(s, bola, [(46, 64, 2, 3), (82, 96, 3, 2)], 2)
    undov = (f'<g {s.korin((0, 17), kalit=False)}>{_undov(1.1)}<g transform="scale(0.36)"><g {s.pop(8, 17, kalit=False)}>{taqiq(0, 0, 40)}</g></g></g>')
    savol = f'<g {s.korin((17, 60))}>{_gap(_oyoq_kiyim(1.15), _sorov_belgi(0, 0, 1.2), oraliq=34)}</g>'
    bubble = pufak(84, 27, 100, 44, dum=(48, 38), ich=undov + savol, style=s.mayin((2, 62), otish=3))
    halqa = _narvon(belgi={3: s.mayin((24, 60))}).split('<ellipse', 1)[1]
    return s.svg(daraxt(30, YER, 0.8) + _quyosh(292, 40, 14, s.bur(0, {0: 0, 100: 45}, ease='linear'))
                 + _yumshoq_toshama() + _narvon() + soya(OX, 34) + ona.chiz()
                 + f'<g {tashqi}>{bola.chiz()}</g>' + '<ellipse' + halqa + bubble
                 + chaqna(s, [(TR_X + 48, TR_YUMSHOQ - TR_PAG * 3 - 118, 0.9)], 64, 80))


TT_X, TT_BAR = 76, 122                 # turnik: bola markazi, tayoq balandligi
AR_P, AR_O = (264, 66), 202            # argʻimchoq: osilish nuqtasi, oʻtirgich balandligi


def _turnik(x0=TT_X - 46, x1=TT_X + 46, y=TT_BAR):
    ustun = ''.join(f'<rect x="{x - 4}" y="{y - 6}" width="8" height="{TR_YUMSHOQ - y + 8}" rx="3" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2"/>' for x in (x0, x1))
    return ustun + f'<rect x="{x0 - 2}" y="{y - 3}" width="{x1 - x0 + 4}" height="6" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>'


def _argimchoq_ramka():
    px, py = AR_P
    oyoq = ''.join(f'<path d="M{px + z * 30} {py - 4} L{px + z * 58} {TR_YUMSHOQ + 2}" stroke="{SIYOH}" stroke-width="8" stroke-linecap="round"/>'
                   f'<path d="M{px + z * 30} {py - 4} L{px + z * 58} {TR_YUMSHOQ + 2}" stroke="{AQL}" stroke-width="4.4" stroke-linecap="round"/>' for z in (-1, 1))
    return oyoq + f'<rect x="{px - 40}" y="{py - 8}" width="80" height="8" rx="3" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2.2"/>'


@sahna('t_tirmashish', 3)
def t_tirmashish_3():
    """Turnikda osilib turish, argʻimchoqni oʻzi uchirish: avval bola turnikda ikki qoʻllab osilib, oyoqlarini
    tebratadi; keyin argʻimchoqda oyoqlarini oldinga choʻzib-bukib oʻzi uchadi. Ona oʻrtada kuzatadi."""
    s = Sahna(12)
    OX = 166
    ona = Ona(s, OX, k=0.84, holat='tik').kul(0, 99).qis(40)
    ona.qara(-7, -3, yol={0: (-7, -3), 46: (-7, -3), 52: (7, 0), 94: (7, 0), 99: (-7, -3), 100: (-7, -3)})
    # turnik: qoʻllar tayoqda, tana tebranadi, oyoqlar navbat bilan
    bt = _bola(s, TT_X, y=TT_BAR + 124 * BK).kul(0, 99).qis(30)
    for yon, z in (('ch', -1), ('ong', 1)):
        bt.qol(yon, (z * 36, -124))
    bt.qism('oyoq_ch', s.bur(0, {0: 0, 10: 14, 20: -6, 30: 14, 40: -6, 46: 0, 100: 0}, nuqta=bt.son('ch')))
    bt.qism('oyoq_ong', s.bur(0, {0: 0, 10: 8, 20: -14, 30: 8, 40: -14, 46: 0, 100: 0}, nuqta=bt.son('ong')))
    tebr = s.bur(0, {0: 0, 10: -5, 20: 5, 30: -5, 40: 5, 46: 0, 100: 0}, nuqta=(TT_X, TT_BAR))
    turnik_bola = f'<g {s.korin((0, 47), (97, 99.98))}><g {tebr}>{bt.chiz()}</g></g>'
    # argʻimchoq: tebranma; oldinga borganda oyoqlar choʻziladi, orqaga borganda bukiladi
    px, py = AR_P
    ba = _TizzaliOgil(s, px, y=AR_O + 46 * BK, k=BK).kul(0, 99).qis(20).qara(4, 0)
    for yon, z in (('ch', -1), ('ong', 1)):
        ba.qol(yon, (z * 22, -96))
    choz, buk = {'ch': (30, -34), 'ong': (46, -30)}, {'ch': (-6, -8), 'ong': (8, -6)}
    burchak = {0: 0, 52: 0, 57: -13, 67.5: 12, 78: -13, 88.5: 12, 96: 0, 100: 0}
    for yon, tomon in (('ch', 'ichki'), ('ong', 'tashqi')):
        yol = {0: buk[yon], 52: buk[yon], 57: choz[yon], 67.5: buk[yon], 78: choz[yon], 88.5: buk[yon], 96: buk[yon], 100: buk[yon]}
        ba.oyoq(yon, choz[yon], yol, tomon=tomon)
    zanjir = ''.join(f'<path d="M{px + z * 12} {py} L{px + z * 22} {AR_O}" stroke="{KULRANG}" stroke-width="2.4" stroke-dasharray="4 2"/>' for z in (-1, 1))
    orindiq = f'<rect x="{px - 26}" y="{AR_O - 2}" width="52" height="8" rx="3" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2"/>'
    ar_bola = f'<g {s.korin((48, 97), kalit=False)}>{ba.chiz()}</g>'
    argimchoq = f'<g {s.bur(0, burchak, nuqta=AR_P)}>{zanjir}{ar_bola}{orindiq}</g>'
    return s.svg(_quyosh(170, 36, 13, s.bur(0, {0: 0, 100: 45}, ease='linear')) + _yumshoq_toshama(14, 318)
                 + _turnik() + _argimchoq_ramka() + soya(OX, 32) + ona.chiz() + turnik_bola + argimchoq)


# ---------------- t_raqs ----------------

RQ_KOL, RQ_ONA, RQ_BOLA = 40, 136, 252          # kolonka, ona, bola


def _kolonka(s, x, ijro, y=YER, kalit_pauza=False):
    """Musiqa kolonkasi: ijro [(a, b)] oraliqlarida karnaylari urib turadi va notalar uchadi; qolgan vaqtda
    ustida «pauza» belgisi (ikki chiziq). Kalit: ijro holatida."""
    urish = {0: T('scale(1)'), 100: T('scale(1)')}
    for a, b in ijro:
        t_ = a
        while t_ + 6 <= b:
            urish[t_], urish[t_ + 3], urish[t_ + 6] = T('scale(1)'), T('scale(1.18)'), T('scale(1)')
            t_ += 6
    karnay = ''.join(f'<g transform="translate({x} {y - cy})"><g {s.harakat(T("scale(1)"), urish)}>'
                     f'<circle r="{r}" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/><circle r="{r * 0.4:.1f}" fill="{SIYOH}"/></g></g>'
                     for cy, r in ((44, 7), (20, 11)))
    quti = f'<rect x="{x - 19}" y="{y - 62}" width="38" height="62" rx="6" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
    notalar = ''
    for i, (a, b) in enumerate(ijro):
        d = b - a
        for j in range(max(1, int(d // 12))):
            t0 = a + j * 12
            notalar += nota(x + 6 + (j % 3) * 9, y - 76, 1.25 + (j % 2) * 0.15, s.suz(t0, min(t0 + 28, b), dx=14 + j % 3 * 8, dy=-46, kalit=(i == 0 and j == 1 and not kalit_pauza)),
                            rang=(EGIZAK, QUYOSH, YURAKCHA)[j % 3], juft=bool(j % 2))
    tox = [(b, a2) for (_, b), (a2, _) in zip(ijro, ijro[1:])] + ([(ijro[-1][1], 100)] if ijro[-1][1] < 100 else [])
    pauza = f'<g {s.korin(*tox, kalit=kalit_pauza)}><rect x="{x - 15}" y="{y - 98}" width="30" height="30" rx="8" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.4"/>' \
            f'<path d="M{x - 5} {y - 90} V{y - 76} M{x + 5} {y - 90} V{y - 76}" stroke="{SIYOH}" stroke-width="4" stroke-linecap="round"/></g>'
    return quti + karnay + notalar + pauza


def _raqs(s, odam, oraliqlar, qollar, qotish=None, zarb=12, bola=True, qot_chay=0, qot_tep=(0, 0), qot_sakra=0, kalit_qot=False):
    """Raqs: oraliqlar [(a, b)] da har zarbda qoʻllar almashadi, tana chayqaladi, sakraydi.
    qollar: ((ch1, ong1), (ch2, ong2)) — ikki holat. qotish: {yon: nuqta} — oraliqdan tashqarida qotgan holat
    (yoʻq boʻlsa ikkinchi holat). Kalit — birinchi holat."""
    qot = qotish or {'ch': qollar[1][0], 'ong': qollar[1][1]}
    yol = {'ch': {0: qot['ch']}, 'ong': {0: qot['ong']}}
    chay, sakra, tep = {0: qot_chay}, {0: T(f'translateY({qot_sakra}px)')}, {0: qot_tep}
    for a, b in oraliqlar:
        t_, i = a, 0
        while t_ + zarb <= b + 0.01:
            h = qollar[i % 2]
            for j, yon in enumerate(('ch', 'ong')):
                yol[yon][t_ + 2] = h[j]
                yol[yon][t_ + zarb] = h[j]
            chay[t_ + zarb / 2] = 7 if i % 2 == 0 else -7
            sakra[t_ + zarb / 4], sakra[t_ + zarb / 2] = T('translateY(-5px)'), T('none')
            tep[t_ + zarb / 2] = 12 if i % 2 == 0 else -12
            t_ += zarb
            i += 1
        for yon in ('ch', 'ong'):
            yol[yon][t_ + 2] = qot[yon]
        chay[t_ + 2], sakra[t_ + 2], tep[t_ + 2] = qot_chay, T(f'translateY({qot_sakra}px)'), qot_tep
    for yon in ('ch', 'ong'):
        yol[yon][100] = yol[yon][max(yol[yon])] if max(yol[yon]) > 99 else qot[yon]
        odam.qol(yon, qot[yon] if kalit_qot else qollar[0][0 if yon == 'ch' else 1], dict(sorted(yol[yon].items())))
    chay[100], sakra[100], tep[100] = chay[0], sakra[0], tep[0]
    ch_t = {p: (v[0] if isinstance(v, tuple) else max(v, 0)) for p, v in tep.items()}
    ong_t = {p: (v[1] if isinstance(v, tuple) else min(v, 0)) for p, v in tep.items()}
    k_ = (lambda d: d[0]) if kalit_qot else (lambda d: 0)
    if bola:
        odam.qism('tana', s.bur(k_(chay), chay, nuqta=(0, -46)))
        odam.qism('oyoq_ch', s.bur(k_(ch_t), ch_t, nuqta=odam.son('ch')))
        odam.qism('oyoq_ong', s.bur(k_(ong_t), ong_t, nuqta=odam.son('ong')))
    else:
        odam.egil(0, {p: v * 0.7 for p, v in chay.items()})
        if kalit_qot:
            odam.p['tana'] = odam.p['tana'].replace('transform:rotate(0deg)', f'transform:rotate({n(float(chay[0] * 0.7))}deg)')
    odam.qism('butun', s.harakat(sakra[0] if kalit_qot else T('none'), sakra))


# raqs: bir qoʻl baland, ikkinchisi yelka boʻyida; tirsaklar doim pastda va tashqarida, bilak yuz oldidan oʻtmaydi
RQ_BOLA_Q = (((-38, -122), (37, -103)), ((-37, -103), (38, -122)))
RQ_ONA_Q = (((-60, -174), (72, -130)), ((-72, -130), (60, -174)))


@sahna('t_raqs', 1)
def t_raqs_1():
    """Musiqa yangraganda raqs tushing: kolonkadan notalar uchadi, ona va bola zarbga qoʻllarini navbat bilan
    koʻtarib, chayqalib, sakrab raqs tushadi."""
    s = Sahna(12)
    ona = Ona(s, RQ_ONA, k=0.86, holat='tik').kul(0, 99).qis(30).qara(4, 0)
    bola = _bola(s, RQ_BOLA).kul(0, 99).qara(-4, 0).gapir(30, 60, qadam=6, kalit=False)
    _raqs(s, ona, [(0, 96)], RQ_ONA_Q, bola=False)
    _raqs(s, bola, [(0, 96)], RQ_BOLA_Q)
    return s.svg(_kolonka(s, RQ_KOL, [(0, 100)]) + soya(RQ_ONA, 36) + ona.chiz() + soya(RQ_BOLA, 26) + bola.chiz())


def _qor(k=1.0, rang=AQL):
    """Qor parchasi (qotish belgisi)."""
    shox = ''.join(f'<g transform="rotate({a})"><path d="M0 -11 V11 M-4 -8 L0 -4 L4 -8 M-4 8 L0 4 L4 8" fill="none" stroke="{SIYOH}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<path d="M0 -11 V11 M-4 -8 L0 -4 L4 -8 M-4 8 L0 4 L4 8" fill="none" stroke="{rang}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>'
                   for a in (0, 60, 120))
    return f'<g transform="scale({k})">{shox}</g>'


def _qor_parchalar(s, nuqtalar, a, b):
    return ''.join(f'<g transform="translate({x} {y})"><g {s.pop(a + i * 3, b)}>{_qor(k)}</g></g>' for i, (x, y, k) in enumerate(nuqtalar))


@sahna('t_raqs', 2)
def t_raqs_2():
    """Musiqa toʻxtasa — hamma qotib qoladi: raqs paytida musiqa toʻxtaydi (kolonkada pauza), ona va bola
    aynan shu holatda qotadi (atrofida qor parchalari), musiqa qaytsa — yana raqs."""
    s = Sahna(12)
    ona = Ona(s, RQ_ONA, k=0.86, holat='tik').kul(0, 48, 82, 100, kalit=False).qis(30).qara(4, 0)
    ona.qatlam('ogiz_o', (50, 82))
    bola = _bola(s, RQ_BOLA).kul(0, 48, 84, 100, kalit=False).qara(-4, 0)
    bola.qatlam('ogiz_o', (50, 84))
    bola.qatlam('qosh_baland', (50, 84))
    _raqs(s, ona, [(0, 48), (86, 98)], RQ_ONA_Q, bola=False, qot_chay=6, kalit_qot=True)
    _raqs(s, bola, [(0, 48), (86, 98)], RQ_BOLA_Q, qot_chay=-7, qot_tep=(16, 0), kalit_qot=True)
    qor = _qor_parchalar(s, [(RQ_ONA - 52, 92, 0.9), (RQ_ONA + 58, 70, 0.8), (RQ_BOLA + 40, 116, 0.8), (RQ_BOLA - 42, 150, 0.7)], 52, 84)
    return s.svg(_kolonka(s, RQ_KOL, [(0, 48), (86, 100)], kalit_pauza=True) + soya(RQ_ONA, 36) + ona.chiz() + soya(RQ_BOLA, 26) + bola.chiz() + qor)


def _bir_oyoq_belgi():
    """Bir oyoqda turgan odamcha (chiziqlardan): (0, 0) — markaz."""
    return (f'<circle cx="0" cy="-15" r="6" fill="{TERI}" stroke="{SIYOH}" stroke-width="2.4"/>'
            f'<path d="M0 -9 V7 M-13 -3 H13 M0 7 V21 M0 7 L9 11 L3 15" fill="none" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


@sahna('t_raqs', 3)
def t_raqs_3():
    """Qiyinlashtiring: ona «Bir oyoqda qot!» deydi (pufakda bir oyoqda turgan odamcha) — musiqa toʻxtaganda
    ikkalasi bir oyoqda, qoʻllarini yoyib qotadi. Keyin «Hayvon boʻlib qot!» (pufakda mushuk) — mushukdek
    panjalarini koʻtarib qotishadi. Oraliqlarda raqs."""
    s = Sahna(14)
    RAQS = [(0, 16), (46, 62), (92, 100)]
    Q1, Q2 = (18, 46), (64, 92)
    ona = Ona(s, RQ_ONA, k=0.86, holat='tik').qis(30).qara(-3, 0).kul(0, 18, 46, 64, 92, 100, kalit=False)
    ona.gapir(12, 20, qadam=4, kalit=False).qatlam('ogiz_ochiq', (58, 66), kalit=False)
    ona.qatlam('ogiz_o', Q1, kalit=False).qatlam('ogiz_ochiq', (66, 92))
    bola = _TizzaliOgil(s, RQ_BOLA).qara(-4, 0).kul(0, 18, 46, 64, 92, 100, kalit=False)
    bola.qatlam('ogiz_o', Q1, kalit=False).qatlam('ogiz_ochiq', (66, 92)).qatlam('qosh_baland', (66, 92))
    # qoʻllar: raqs (ikki holat navbat bilan), 1-qotish — qoʻllar yon tomonga yoyilgan, 2-qotish — mushuk panjalari
    def qollar(odam, raqs_h, q1, q2):
        for j, yon in enumerate(('ch', 'ong')):
            yol = {}
            for a, b in RAQS:
                for i, t_ in enumerate(range(a, b, 8)):
                    yol[t_ + 2], yol[t_ + 8] = raqs_h[i % 2][j], raqs_h[i % 2][j]
            for (a, b), q in ((Q1, q1), (Q2, q2)):
                yol[a + 2], yol[b] = q[j], q[j]
            yol[0], yol[100] = raqs_h[0][j], raqs_h[0][j]
            odam.qol(yon, q2[j], dict(sorted(yol.items())))
    qollar(bola, RQ_BOLA_Q, ((-52, -96), (52, -96)), ((-31, -112), (31, -112)))
    qollar(ona, RQ_ONA_Q, ((-90, -102), (90, -102)), ((-42, -150), (42, -150)))
    # tana chayqalishi va sakrash faqat raqsda
    chay, sakra = {0: 0, 100: 0}, {0: T('none'), 100: T('none')}
    for a, b in RAQS:
        for i, t_ in enumerate(range(a, b, 8)):
            chay[t_ + 4], chay[t_ + 8] = (6 if i % 2 == 0 else -6), 0
            sakra[t_ + 2], sakra[t_ + 4] = T('translateY(-5px)'), T('none')
    for a, b in (Q1, Q2):
        chay[a], chay[b] = 0, 0
        sakra[a], sakra[b] = T('none'), T('none')
    bola.qism('tana', s.bur(0, chay, nuqta=(0, -46))).qism('butun', s.harakat(T('none'), sakra))
    ona.egil(0, {p: v * 0.6 for p, v in chay.items()}).qism('butun', s.harakat(T('none'), sakra))
    # 1-qotish: bola oʻng oyogʻini bukib koʻtaradi (laylakdek), ona ham oʻng oyogʻini koʻtaradi
    tik, kotar = (9, 0), (1, -25)
    bola.oyoq('ong', tik, {0: tik, Q1[0]: tik, Q1[0] + 4: kotar, Q1[1] - 2: kotar, Q1[1] + 2: tik, 100: tik})
    ona.qism('oyoq_ong', s.harakat(T('none'), {0: T('none'), Q1[0]: T('none'), Q1[0] + 4: T('translate(6px,-14px)'), Q1[1] - 2: T('translate(6px,-14px)'),
                                                  Q1[1] + 2: T('none'), 100: T('none')}, nuqta=(10, -30)))
    belgi1 = f'<g {s.korin((12, 46), kalit=False)}>{_bir_oyoq_belgi()}</g>'
    belgi2 = f'<g {s.korin((58, 92))}>{_mushuk_belgi(0.6)}</g>'
    bubble = pufak(68, 42, 78, 62, dum=(50, 34), ich=belgi1 + belgi2, style=s.mayin((12, 46), (58, 92), otish=3))
    return s.svg(_kolonka(s, RQ_KOL + 2, RAQS, kalit_pauza=True) + soya(RQ_ONA, 36) + ona.chiz() + soya(RQ_BOLA, 26) + bola.chiz() + bubble)


# ---------------- t_quvlash ----------------

def _yulduz(k=1.0, rang=QUYOSH):
    """Besh burchakli yulduz (quvlovchi belgisi): (0, 0) — markaz."""
    nuq = []
    for i in range(10):
        r = 11 if i % 2 == 0 else 4.6
        a = math.radians(-90 + i * 36)
        nuq.append(f'{r * math.cos(a):.1f} {r * math.sin(a):.1f}')
    return f'<path d="M{" L".join(nuq)} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round" transform="scale({k})"/>'


def _yugur(s, odam, oraliqlar, kalit=(0, 0), qadam_px=20, qollar=((-24, -84), (24, -66), (-22, -66), (26, -84)), tik_ona=False):
    """Yugurish: _yur_yol qadamlari va har qadamda qoʻllar navbat bilan yuqori-past (bukilgan qoʻl).
    qollar: (ch_yuqori, ong_past, ch_past, ong_yuqori). Tashqi siljish uslubini qaytaradi."""
    if tik_ona:
        odam.SON = (10, -30)
    tashqi = _yur_yol(s, odam, oraliqlar, kalit=kalit, qadam_px=qadam_px)
    ch, ong = {0: qollar[0]}, {0: qollar[1]}
    for a, b, x0, x1 in oraliqlar:
        q = max(2, round(abs(x1 - x0) / qadam_px))
        d = (b - a) / q
        for i in range(q + 1):
            t_ = a + d * i
            ch[round(t_, 2)], ong[round(t_, 2)] = (qollar[0], qollar[1]) if i % 2 == 0 else (qollar[2], qollar[3])
    ch[100], ong[100] = qollar[0], qollar[1]
    odam.qol('ch', qollar[0], ch)
    odam.qol('ong', qollar[1], ong)
    return tashqi


QV_ONA_Q = ((-44, -36), (30, -28), (-30, -28), (44, -36))


def _tezlik(x, y, style=''):
    """Yugurish chiziqlari (orqada): (x, y) — oʻng uchi."""
    return f'<g {style}>' + ''.join(f'<path d="M{x - d} {y + dy} H{x - d - L}" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" opacity="0.35"/>' for d, dy, L in ((0, -14, 16), (6, 0, 20), (0, 14, 14))) + '</g>'


@sahna('t_quvlash', 1)
def t_quvlash_1():
    """Bitta bola «quvlovchi» (boshida yulduzcha), qolganlar qochadi: oʻgʻil orqadan yuguradi, qiz va ona
    oldinda kulib qochadi."""
    s = Sahna(12)
    BX, QX, OX, DX = 40, 156, 236, 56
    yangila = s.harakat(O(1), {0: O(0), 4: O(1), 90: O(1), 96: O(0), 100: O(0)}, ease='linear')
    bola = _bola(s, BX).kul(0, 99).qara(6, 0).gapir(10, 80, qadam=10, kalit=False)
    qiz = _ortoq(s, QX).kul(0, 99).qara(-7, 0).qatlam('ogiz_ochiq', (8, 88))
    ona = Ona(s, OX, k=0.86, holat='tik').kul(0, 99).qara(-7, 0).qatlam('ogiz_ochiq', (8, 88))
    tb = _yugur(s, bola, [(6, 88, 0, DX + 14)], kalit=(DX * 0.5, 0))
    tq = _yugur(s, qiz, [(6, 88, 0, DX)], kalit=(DX * 0.5, 0))
    to = _yugur(s, ona, [(6, 88, 0, DX - 10)], kalit=(DX * 0.45, 0), qadam_px=26, qollar=QV_ONA_Q, tik_ona=True)
    yulduz = f'<g transform="translate({BX} {YER - 168 * BK})"><g {s.sakra(10, 34, 58, dy=-4, eni=6)}>{_yulduz(1.1)}</g></g>'
    tez = s.korin((8, 88))
    return s.svg(_hovli(s).replace(daraxt(40, YER, 0.86), '')
                 + f'<g {yangila}><g {to}>{soya(OX, 32)}{_tezlik(OX - 42, YER - 90, tez)}{ona.chiz()}</g>'
                 f'<g {tq}>{soya(QX, 24)}{_tezlik(QX - 30, YER - 70, tez)}{qiz.chiz()}</g>'
                 f'<g {tb}>{soya(BX, 24)}{_tezlik(BX - 30, YER - 70, tez)}{bola.chiz()}{yulduz}</g></g>')


@sahna('t_quvlash', 2)
def t_quvlash_2():
    """Quvlovchi tekkizsa — u yangi quvlovchi: oʻgʻil yetib olib qizning yelkasiga tegadi (uchqun), yulduzcha
    uning boshidan qizning boshiga uchib oʻtadi; endi qiz quvlaydi, oʻgʻil kulib orqaga qochadi."""
    s = Sahna(12)
    BX, QX = 54, 168
    YB, YQ = 88, 40                    # tegishgacha siljish (oʻgʻil, qiz)
    yangila = s.harakat(O(1), {0: O(0), 4: O(1), 92: O(1), 97: O(0), 100: O(0)}, ease='linear')
    bola = _bola(s, BX).kul(0, 99).qatlam('ogiz_ochiq', (6, 32), (58, 92))
    bola.qara(6, 0, yol={0: (6, 0), 50: (6, 0), 56: (7, -1), 100: (7, -1)})
    qiz = _ortoq(s, QX).kul(0, 34, 44, 100).qara(-7, 0).qatlam('ogiz_ochiq', (6, 32), (58, 92)).qatlam('ogiz_o', (34, 46), kalit=False)
    qiz.qatlam('qosh_baland', (34, 46), kalit=False)
    tb = _yugur(s, bola, [(4, 34, 0, YB), (56, 92, YB, -20)], kalit=(YB, 0))
    tq = _yugur(s, qiz, [(4, 34, 0, YQ), (56, 92, YQ, -30)], kalit=(YQ, 0))
    # tegish: oʻng qoʻl qizning yelkasiga
    teg = (QX + YQ - 15 * BK, YER - 88 * BK)
    teg_l = ((teg[0] - BX - YB) / BK, (teg[1] - YER) / BK)
    kalit, yol = bola._kaft['ong']
    yol = {p: v for p, v in yol.items() if not 32 < p < 48}
    yol.update({33: (24, -66), 36: teg_l, 42: teg_l, 47: (24, -66)})
    bola.qol('ong', teg_l, dict(sorted(yol.items())))
    # yulduzcha: oʻgʻil boshida -> uchib -> qiz boshida
    YY = YER - 168 * BK
    y_bola = f'<g {s.korin((0, 42), kalit=False)}><g transform="translate({BX} {YY})">{_yulduz(1.1)}</g></g>'
    y_qiz = f'<g {s.korin((54, 99.98))}><g transform="translate({QX} {YY})">{_yulduz(1.1)}</g></g>'
    dx = (QX + YQ) - (BX + YB)
    uch = s.sur((0, 0), {0: (0, 0), 42: (0, 0), 48: (dx / 2, -30), 54: (dx, 0), 100: (dx, 0)})
    y_uch = f'<g {s.korin((42, 54), kalit=False)}><g transform="translate({BX + YB} {YY})"><g {uch}>{_yulduz(1.1)}</g></g></g>'
    oz = lambda x, st: f'<g transform="translate({2 * x} 0) scale(-1 1)">{_tezlik(x, YER - 70, st)}</g>'    # oʻngda (chapga yugurganda)
    return s.svg(_hovli(s).replace(daraxt(40, YER, 0.86), '')
                 + f'<g {yangila}><g {tq}>{soya(QX, 24)}{_tezlik(QX - 30, YER - 70, s.korin((6, 34), kalit=False))}{oz(QX + 30, s.korin((58, 92), kalit=False))}'
                 f'{qiz.chiz()}{y_qiz}</g>'
                 f'<g {tb}>{soya(BX, 24)}{_tezlik(BX - 30, YER - 70, s.korin((6, 34), kalit=False))}{oz(BX + 30, s.korin((58, 92), kalit=False))}'
                 f'{bola.chiz()}{y_bola}</g>{y_uch}</g>'
                 + chaqna(s, [(teg[0] + 4, teg[1] - 8, 1.0)], 34, 46))


def _konus(x, y, k=1.0, style=''):
    """Yoʻl-yoʻl konus (chegara belgisi): (x, y) — asosi oʻrtasi."""
    return (f'<g transform="translate({x} {y}) scale({k})"><g {style}>'
            f'<rect x="-14" y="-5" width="28" height="6" rx="2" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M-9 -5 L-2.5 -34 Q0 -37 2.5 -34 L9 -5 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-6.4 -16 L6.4 -16 L5.2 -22 L-5.2 -22 Z" fill="{OQ}"/></g></g>')


QV_KONUS = [(20, 282), (34, 224), (296, 224), (310, 282)]      # chap-old, chap-orqa, oʻng-orqa, oʻng-old


@sahna('t_quvlash', 3)
def t_quvlash_3():
    """Xavfsiz chegaralarni oldindan kelishib oling: ona gapirib qoʻllarini keng yoyadi, chegara chizigʻi
    konusdan konusga birma-bir tortiladi (konus sakraydi), bolalar qarab turadi. Soʻng bolalar faqat chegara
    ichida quvlashadi."""
    s = Sahna(12)
    OX, BX, QX = 165, 58, 272
    ona = Ona(s, OX, k=0.84, holat='tik').kul(0, 99).qis(40).gapir(6, 56, qadam=7, kalit=False)
    yoy = {'ch': (-84, -108), 'ong': (84, -108)}
    for yon in ('ch', 'ong'):
        ona.qol(yon, yoy[yon], {0: 'dam', 6: 'dam', 12: yoy[yon], 54: yoy[yon], 60: 'dam', 100: 'dam'})
    oraliq = [(8, 20), (20, 32), (32, 44), (44, 56)]
    yon_nigoh = [(-7, 4), (-6, -1), (6, -1), (7, 4)]
    q = {0: (0, 2), 60: (0, 2), 100: (0, 2)}
    for (a, b), v in zip(oraliq, yon_nigoh):
        q[a + 2] = q[b] = v
    ona.qara(0, 2, yol=q)
    konus = [_konus(kx, ky, 0.95 if ky < 250 else 1.05, s.sakra(oraliq[min(i, 3)][0] if i < 4 else 56, dy=-7, eni=4)) for i, (kx, ky) in enumerate(QV_KONUS)]
    chiziq = ''
    for i, (a, b) in enumerate(oraliq[:3]):
        (x0, y0), (x1, y1) = QV_KONUS[i], QV_KONUS[i + 1]
        st = s.mayin((a + 4, 97), otish=4)
        chiziq += (f'<g {st}><path d="M{x0} {y0 - 3} L{x1} {y1 - 3}" stroke="{SIYOH}" stroke-width="6" stroke-dasharray="10 7" stroke-linecap="round"/>'
                   f'<path d="M{x0} {y0 - 3} L{x1} {y1 - 3}" stroke="{QUYOSH}" stroke-width="3" stroke-dasharray="10 7" stroke-linecap="round"/></g>')
    (x0, y0), (x1, y1) = QV_KONUS[3], QV_KONUS[0]
    old = (f'<g {s.mayin((48, 97), otish=4)}><path d="M{x0} {y0 - 3} L{x1} {y1 - 3}" stroke="{SIYOH}" stroke-width="6" stroke-dasharray="10 7" stroke-linecap="round"/>'
           f'<path d="M{x0} {y0 - 3} L{x1} {y1 - 3}" stroke="{QUYOSH}" stroke-width="3" stroke-dasharray="10 7" stroke-linecap="round"/></g>')
    # bolalar: chiziq tortilayotganda qaraydi, keyin chegara ichida quvlashadi
    bola = _bola(s, BX).kul(0, 99).qatlam('ogiz_ochiq', (62, 96), kalit=False)
    qiz = _ortoq(s, QX).kul(0, 99).qatlam('ogiz_ochiq', (62, 96), kalit=False)
    for odam in (bola, qiz):
        odam.qara(0, 2, yol=q)
    tb = _yugur(s, bola, [(62, 78, 0, 56), (80, 96, 56, 0)])
    tq = _yugur(s, qiz, [(62, 78, 0, -56), (80, 96, -56, 0)])
    for odam in (bola, qiz):
        for yon in ('ch', 'ong'):
            k_, y_ = odam._kaft[yon]
            odam.qol(yon, 'dam', {p: v for p, v in y_.items() if p >= 60} | {0: 'dam', 58: 'dam'})
    return s.svg(_quyosh(292, 40, 14, s.bur(0, {0: 0, 100: 45}, ease='linear')) + f'<rect x="-4" y="216" width="{ENI + 8}" height="{BOYI - 212}" fill="{MUHIT_FON}"/>'
                 + chiziq + konus[1] + konus[2] + soya(OX, 32) + ona.chiz()
                 + f'<g {tb}>{soya(BX, 24)}{bola.chiz()}</g><g {tq}>{soya(QX, 24)}{qiz.chiz()}</g>'
                 + old + konus[0] + konus[3])


# ---------------- t_bogbon ----------------

def _tuvak(x, y, eni=52, boyi=34, ich='', nam_st=None):
    """Gul tuvagi (terrakota) tuprogʻi bilan: (x, y) — tubining oʻrtasi. ich — tuproqdan chiqadigan narsa
    (tuproq ustidagi (x, y - boyi + 3) nuqtaga nisbatan emas, sahna koordinatasida). nam_st — hoʻl tuproq uslubi."""
    w, wt = eni / 2, eni / 2 - 7
    ty = y - boyi
    tuproq = (f'<ellipse cx="{x}" cy="{ty + 4}" rx="{w - 3}" ry="5" fill="{TOPCHA}"/>'
              f'<ellipse cx="{x}" cy="{ty + 4}" rx="{w - 3}" ry="5" fill="{SIYOH}" opacity="0.55"/>')
    if nam_st is not None:
        tuproq += f'<ellipse cx="{x}" cy="{ty + 4}" rx="{w - 3}" ry="5" fill="{SIYOH}" opacity="0.3" {nam_st}/>'
    return (ich + f'<path d="M{x - w + 3} {ty + 8} L{x - wt} {y} H{x + wt} L{x + w - 3} {ty + 8} Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<rect x="{x - w}" y="{ty}" width="{eni}" height="9" rx="3" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2.4"/>' + tuproq)


def _urug(x, y, burchak=20, k=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{4.2 * k:.1f}" ry="{2.9 * k:.1f}" fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="1.3" transform="rotate({burchak} {x} {y})"/>'


def _suvdon(rang=AQL):
    """Bolalar suvdoni (chapga qaragan): (0, 0) — dastasidagi ushlash nuqtasi; jumragi chap-yuqorida,
    uchi (-46, -20) da."""
    return (f'<path d="M-24 -8 L-42 -18" stroke="{SIYOH}" stroke-width="8" stroke-linecap="round"/><path d="M-24 -8 L-42 -18" stroke="{rang}" stroke-width="4" stroke-linecap="round"/>'
            f'<ellipse cx="-44" cy="-19" rx="3.4" ry="5.5" fill="{rang}" stroke="{SIYOH}" stroke-width="2" transform="rotate(-30 -44 -19)"/>'
            f'<path d="M-4 -10 Q6 -12 5 0 Q4 8 -4 8" fill="none" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-4 -10 Q6 -12 5 0 Q4 8 -4 8" fill="none" stroke="{rang}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<rect x="-30" y="-14" width="27" height="26" rx="7" fill="{rang}" stroke="{SIYOH}" stroke-width="2.4"/>'
            f'<path d="M-26 -6 H-8" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>')


BG_TUVAK = (190, QC_STOL)         # tuvak tubi (yaqin kadrda stol ustida)


@sahna('t_bogbon', 1)
def t_bogbon_1():
    """Urugʻ eking va sugʻoring (yaqin kadr): bola barmogʻi bilan tuproqda chuqurcha qiladi, idishchadan loviya
    olib tashlaydi, ustini yopib bosadi, keyin suvdon bilan sugʻoradi (tomchilar, tuproq qorayadi). Ona yonida."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s)
    ona.qara(8, 7).kul(0, 99).qis(50).gapir(4, 12, qadam=4, kalit=False).qatlam('ogiz_ochiq', (86, 94), kalit=False)
    bola.qara(-5, 8).kul(0, 99).qis(40)
    TX, TY = BG_TUVAK
    TUP = (TX + 2, TY - 40 + 4)                          # tuproq oʻrtasi
    IDISH = (272, QC_STOL - 4)
    TUTQICH = (292, QC_STOL - 10)                        # stol ustidagi suvdon dastasi
    QUY = (248, 212)                                     # sugʻorish paytida dasta
    BURCH, SK = -14, 1.2
    dam = (262, 250)
    yol = {0: dam, 4: dam, 12: TUP, 15: (TUP[0], TUP[1] + 4), 18: TUP, 26: (IDISH[0], IDISH[1] - 4), 29: IDISH, 31: (IDISH[0], IDISH[1] - 6),
           38: (TUP[0] + 4, TUP[1] - 14), 41: (TUP[0] + 4, TUP[1] - 14), 44: TUP, 46: (TUP[0], TUP[1] + 2), 48: TUP, 50: (TUP[0], TUP[1] + 2), 52: TUP,
           59: TUTQICH, 61: TUTQICH, 68: QUY, 86: QUY, 93: TUTQICH, 95: TUTQICH, 100: dam}
    bola.qol('ong', _koz_ostida(bola, 'ong', QUY), {p: _koz_ostida(bola, 'ong', v) for p, v in yol.items()})
    bola.qol('ch', _koz_ostida(bola, 'ch', (166, 250)))
    # urugʻ: idishchadan qoʻlda chuqurchaga, tushib tuproq ostida qoladi
    uy = {0: IDISH, 29: IDISH}
    uy.update({p: (v[0], v[1] + 3) for p, v in yol.items() if 29 < p <= 41})
    uy[45], uy[100] = (TUP[0], TUP[1] + 1), (TUP[0], TUP[1] + 1)
    urug = f'<g {s.korin((0, 46), (97, 99.98), kalit=False)}><g {s.yur(TUP, uy)}>{_urug(0, 0)}</g></g>'
    idish = (f'<path d="M{IDISH[0] - 16} {IDISH[1] - 8} Q{IDISH[0]} {IDISH[1] + 14} {IDISH[0] + 16} {IDISH[1] - 8} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
             + _urug(IDISH[0] - 6, IDISH[1] - 9, -10) + _urug(IDISH[0] + 6, IDISH[1] - 10, 25))
    # suvdon: stol ustida -> qoʻlda -> egiladi -> qaytadi
    sy = {0: TUTQICH, 61: TUTQICH, 68: QUY, 86: QUY, 93: TUTQICH, 100: TUTQICH}
    egil = s.bur(BURCH, {0: 0, 63: 0, 69: BURCH, 85: BURCH, 91: 0, 100: 0}, nuqta=(0, 0))
    suvdon = f'<g {s.yur(QUY, sy)}><g {egil}><g transform="scale({SK})">{_suvdon()}</g></g></g>'
    uchi = _aylan((-46 * SK, -20 * SK), BURCH)
    tomchi = ''
    for i in range(5):
        a = 69 + i * 3.4
        x0, y0 = QUY[0] + uchi[0] + (i % 3 - 1) * 3, QUY[1] + uchi[1] + 4
        st = s.harakat(f'transform:translate(0px,{(TUP[1] - y0) * 0.5:.0f}px);opacity:1',
                       {0: 'transform:translate(0px,0px);opacity:0', a: 'transform:translate(0px,0px);opacity:1',
                        a + 7: f'transform:translate(0px,{TUP[1] - y0 - 2:.0f}px);opacity:1', a + 7.5: f'transform:translate(0px,{TUP[1] - y0 - 2:.0f}px);opacity:0',
                        100: f'transform:translate(0px,{TUP[1] - y0 - 2:.0f}px);opacity:0'}, ease='linear')
        tomchi += f'<g {st}>{_tomchilar([(x0, y0)], 1.5)}</g>'
    tuvak = _tuvak(TX, TY, eni=62, boyi=40, nam_st=s.mayin((74, 97), otish=4))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + bola.qol_svg('ch')
                 + idish + tuvak + urug + tomchi + suvdon + bola.qol_svg('ong')
                 + _nigoh(ona, TUP[0] - 6, TUP[1] - 4, s.mayin((4, 94)), qisqa=12)
                 + chaqna(s, [(TX - 30, TY - 52, 0.9)], 86, 96))


def _nihol(x, y, bosqich, k=1.0):
    """Nihol: (x, y) — tuproqdan chiqqan joyi. bosqich 1 — urugʻ barglari, 2 — poya va ikki barg, 3 — baland, toʻrt barg."""
    poya = {1: 9, 2: 20, 3: 34}[bosqich] * k
    barg = lambda by, z, L: (f'<path d="M{x} {y - by:.1f} Q{x + z * L * 0.5:.1f} {y - by - L * 0.55:.1f} {x + z * L:.1f} {y - by - L * 0.15:.1f} '
                             f'Q{x + z * L * 0.55:.1f} {y - by + L * 0.25:.1f} {x} {y - by:.1f} Z" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>')
    b = barg(poya, -1, 9 * k) + barg(poya, 1, 9 * k)
    if bosqich == 3:
        b += barg(poya * 0.55, -1, 11 * k) + barg(poya * 0.55, 1, 11 * k)
    elif bosqich == 2:
        b = barg(poya, -1, 11 * k) + barg(poya, 1, 11 * k)
    return f'<path d="M{x} {y} V{y - poya:.1f}" stroke="{SIYOH}" stroke-width="{4.4 * k:.1f}" stroke-linecap="round"/><path d="M{x} {y} V{y - poya:.1f}" stroke="{MUHIT}" stroke-width="{2 * k:.1f}" stroke-linecap="round"/>' + b


def _nihol_chizgi(cx, by, bosqich):
    """Qogʻozdagi nihol chizgisi (bir uzluksiz chiziq uchun nuqtalar): pastdan yuqoriga, chap va oʻng barg."""
    h = {1: 8, 2: 15, 3: 22}[bosqich]
    L = {1: 6, 2: 8, 3: 9}[bosqich]
    t_ = by - h
    return [(cx, by), (cx, by - h * 0.5), (cx, t_), (cx - L * 0.6, t_ - L * 0.5), (cx - L, t_ - 1), (cx - L * 0.4, t_ + 1.5), (cx, t_),
            (cx + L * 0.6, t_ - L * 0.5), (cx + L, t_ - 1), (cx + L * 0.4, t_ + 1.5), (cx, t_)]


@sahna('t_bogbon', 2)
def t_bogbon_2():
    """Har kuni oʻsishini kuzating, rasmini chizing: tepada kunlar (quyoshcha) birin-ketin qoʻshiladi, tuvakdagi
    nihol kunma-kun oʻsadi; bola har kuni unga qarab, qogʻozdagi navbatdagi katakka shu kungi niholni chizadi."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s, BX=236)
    ona.qara(8, 4).kul(0, 99).qis(50)
    TX, TY = 140, QC_STOL
    TUP_Y = TY - 40 + 4
    KUN = [(6, 34), (36, 64), (66, 97)]
    CHIZ = [(14, 28), (44, 58), (74, 88)]
    nihol = ''.join(f'<g {s.korin((a, b), kalit=(i == 2))}>{_nihol(TX + 2, TUP_Y, i + 1, 1.2)}</g>' for i, (a, b) in enumerate(KUN))
    kun = ''.join(f'<rect x="{x - 13}" y="17" width="26" height="26" rx="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
                  f'<g transform="translate({x} 30)"><g {s.pop(a, 97)}>{_quyosh(0, 0, 6).replace("stroke-width=\"2.6\"", "stroke-width=\"1.8\"")}</g></g>'
                  for x, (a, _) in zip((130, 165, 200), KUN))
    # qogʻoz: uch katak; har katakka bola shu kungi niholni chizadi
    QX0, QY0, QE, QB = 178, 198, 112, 48
    katak = ''.join(f'<path d="M{QX0 + QE * i / 3:.1f} {QY0 + 4} V{QY0 + QB - 4}" stroke="{SIYOH}" stroke-width="1.6" opacity="0.4"/>' for i in (1, 2))
    chizgi, vaqtlar = '', []
    for i, (a, b) in enumerate(CHIZ):
        cx = QX0 + QE * (i + 0.5) / 3
        svg, v = _chizish(s, _nihol_chizgi(cx, QY0 + QB - 8, i + 1), a, b, rang=MUHIT, eni=3.2)
        chizgi += svg
        vaqtlar += v
    MK = 1.5                                            # yaqin kadrda mum qalam kattaroq
    uch = (-12 * MK, -10 * MK)
    dam = (300, 244)                                    # qogʻozdan oʻngda, stolda dam oladi
    yol = {0: dam, 100: dam}
    for i, (a, b) in enumerate(CHIZ):
        v0 = [p for t_, p in vaqtlar if a - 0.01 <= t_ <= b + 0.01]
        yol[a - 5] = (v0[0][0] - uch[0], v0[0][1] - uch[1] - 8)
        yol[b + 4] = dam
    yol.update({t_: (p[0] - uch[0], p[1] - uch[1]) for t_, p in vaqtlar})
    yol = dict(sorted(yol.items()))
    bola.qol('ong', _koz_ostida(bola, 'ong', dam), {p: _koz_ostida(bola, 'ong', v) for p, v in yol.items()})
    bola.qol('ch', _koz_ostida(bola, 'ch', (QX0 + 4, QY0 + QB / 2)))
    q = {0: (0, 6)}
    for (a, b), (c, d) in zip(KUN, CHIZ):
        q[a + 1], q[c - 3] = (-8, 3), (-8, 3)
        q[c], q[d] = (2, 7), (2, 7)
    q[100] = (0, 6)
    bola.qara(0, 6, yol=q).kul(0, 99).qis(50)
    mum = bola.kaftda('ong', f'<g transform="scale({MK})">{_mum(MUHIT, uch=(-12, -10))}</g>')
    qogoz_ = (f'<rect x="{QX0}" y="{QY0}" width="{QE}" height="{QB}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.4"/>' + katak
              + f'<g {s.harakat(O(1), {0: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease="linear")}>{chizgi}</g>')
    return s.svg(kun + ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + bola.qol_svg('ch') + qogoz_
                 + nihol + _tuvak(TX, TY, eni=62, boyi=40) + mum + bola.qol_svg('ong')
                 + _nigoh(ona, TX + 2, TUP_Y - 30, s.mayin((4, 96)), qisqa=12))


def _chizgich(x, yp, boyi, eni=14):
    """Tik turgan chizgʻich (oq, qora boʻlinmalar): x — oʻrtasi, yp — pastki uchi, boyi — uzunligi."""
    y0 = yp - boyi
    bol = ''.join(f'<path d="M{x + eni / 2:.1f} {yp - 4 - i * 7:.1f} H{x + eni / 2 - (8 if i % 3 == 0 else 4):.1f}" stroke="{SIYOH}" stroke-width="1.5" stroke-linecap="round"/>'
                  for i in range(int((boyi - 8) / 7) + 1))
    return (f'<rect x="{x - eni / 2:.1f}" y="{y0:.1f}" width="{eni}" height="{boyi}" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>' + bol)


def _ikki_strelka(x, y1, y2, rang=MUHIT, st=''):
    """Tik ikki tomonlama strelka (y1 pastda, y2 tepada)."""
    return (f'<g {st}><path d="M{x} {y1 - 3} V{y2 + 3}" stroke="{SIYOH}" stroke-width="5.6" stroke-linecap="round"/>'
            f'<path d="M{x} {y1 - 3} V{y2 + 3}" stroke="{rang}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M{x - 5} {y2 + 6} L{x} {y2} L{x + 5} {y2 + 6} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M{x - 5} {y1 - 6} L{x} {y1} L{x + 5} {y1 - 6} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/></g>')


@sahna('t_bogbon', 3)
def t_bogbon_3():
    """Kattaroq bola oʻsishni chizgʻich bilan oʻlchaydi (yaqin kadr): tuvakka chizgʻich tiqilgan. Bola nihol
    uchidan chizgʻichgacha qaraydi (punktir) va mum qalam bilan chizgʻichga belgi qoʻyadi. Kunlar oʻtadi
    (quyoshchalar), nihol oʻsadi — bola yangi belgini qoʻyadi; ikki belgi orasida oʻsish strelkasi chiqadi."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s, BX=280)
    ona.qara(8, 3).kul(0, 99).qis(50).gapir(84, 92, qadam=4, kalit=False)
    TX, TY = 160, QC_STOL
    TUP_Y = TY - 40 + 4
    NX, NK = TX - 6, 1.5                                 # nihol poyasi
    RX = TX + 26                                         # chizgʻich
    H = {1: 9 * NK + 4, 3: 34 * NK + 4}                 # nihol boʻyi (bosqich -> px)
    Y = {b: TUP_Y - h for b, h in H.items()}
    nihol = (f'<g {s.korin((0, 46), (97, 99.98), kalit=False)}>{_nihol(NX, TUP_Y, 1, NK)}</g>'
             f'<g {s.korin((46, 97))}><g {s.harakat(T("scale(1)"), {0: T("scale(0.35)"), 46: T("scale(0.35)"), 60: T("scale(1)"), 100: T("scale(1)")}, nuqta=(NX, TUP_Y))}>'
             f'{_nihol(NX, TUP_Y, 3, NK)}</g></g>')
    kun = ''.join(f'<rect x="{x - 13}" y="17" width="26" height="26" rx="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
                  f'<g transform="translate({x} 30)"><g {s.pop(a, 97)}>{_quyosh(0, 0, 6).replace("stroke-width=\"2.6\"", "stroke-width=\"1.8\"")}</g></g>'
                  for x, a in zip((130, 165, 200), (2, 40, 47)))
    punktir = lambda b, st: (f'<path d="M{NX + 4} {Y[b]:.1f} H{RX - 8}" stroke="{SIYOH}" stroke-width="2" stroke-dasharray="3 3" '
                             f'stroke-linecap="round" {st}/>')
    chizgich = _chizgich(RX, TUP_Y + 6, 94)
    # belgilar: mum qalam bilan chizgʻich ustiga, oʻngdan chapga
    BELGI = {1: (18, 24), 3: (64, 70)}
    belgi, vaqtlar = '', {}
    for b, (a, c) in BELGI.items():
        svg, v = _chizish(s, [(RX + 9, Y[b]), (RX - 8, Y[b])], a, c, rang=ANOR, eni=3.6)
        belgi += svg
        vaqtlar[b] = v
    MK = 1.5
    uch = (-16 * MK, -6 * MK)
    dam = (232, 246)
    yol = {0: dam, 12: dam, 34: dam, 58: dam, 80: dam, 100: dam}
    for b, (a, c) in BELGI.items():
        v = vaqtlar[b]
        yol[a - 4] = (v[0][1][0] - uch[0] + 4, v[0][1][1] - uch[1] - 8)
        yol.update({t_: (p[0] - uch[0], p[1] - uch[1]) for t_, p in v})
        yol[c + 4] = (v[-1][1][0] - uch[0] + 6, v[-1][1][1] - uch[1] - 6)
    yol = dict(sorted(yol.items()))
    bola.qol('ch', _koz_ostida(bola, 'ch', dam), {p: _koz_ostida(bola, 'ch', v) for p, v in yol.items()})
    bola.qol('ong', _koz_ostida(bola, 'ong', (300, 248)))
    bola.qara(-8, 5, yol={0: (-8, 5), 4: (-9, 3), 14: (-7, 4), 30: (-8, 5), 50: (-9, 1), 60: (-7, 3), 80: (-6, 4), 100: (-8, 5)}).kul(0, 99).qis(50)
    mum = bola.kaftda('ch', f'<g transform="scale({MK})">{_mum(ANOR, uch=(-16, -6))}</g>')
    strelka = _ikki_strelka(RX + 16, Y[1], Y[3], st=s.mayin((82, 97)))
    ochir = s.harakat(O(1), {0: O(1), 95: O(1), 98: O(0), 100: O(0)}, ease='linear')
    return s.svg(kun + ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + bola.qol_svg('ong')
                 + chizgich + nihol + _tuvak(TX, TY, eni=62, boyi=40)
                 + punktir(1, s.mayin((6, 40), kalit=False)) + punktir(3, s.mayin((56, 96)))
                 + f'<g {ochir}>{belgi}</g>' + strelka + mum + bola.qol_svg('ch')
                 + _nigoh(ona, RX, Y[3] + 4, s.mayin((4, 96)), qisqa=12)
                 + chaqna(s, [(RX + 26, Y[3] - 8, 0.8)], 84, 96))


# ---------------- a_qofiya ----------------
# Soʻzlar matnsiz: har soʻz — rasm; qofiya — rasm tagidagi bir xil sariq chiziqcha (oxiri bir xil eshitiladi).

def _tosh_b():
    """Tosh: yotgan notekis oval, mayda dogʻlari bilan."""
    return (f'<path d="M-14 3 Q-15 -6 -6 -8 Q3 -11 10 -6 Q16 -1 13 5 Q8 9 -2 9 Q-12 9 -14 3 Z" fill="{KULRANG_OCH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-8 -3 Q-4 -6 1 -5.5" fill="none" stroke="{OQ}" stroke-width="2" stroke-linecap="round" opacity="0.85"/>'
            f'<circle cx="5" cy="2" r="1.3" fill="{SIYOH}" opacity="0.45"/><circle cx="-5" cy="4" r="1" fill="{SIYOH}" opacity="0.45"/>'
            f'<circle cx="9" cy="-3" r="0.9" fill="{SIYOH}" opacity="0.45"/>')


def _qosh_b():
    """Koʻz va uning ustida qalin qosh."""
    return (f'<path d="M-11 4 Q0 -5 11 4 Q0 12 -11 4 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="4" r="3.4" fill="{SIYOH}"/>'
            f'<path d="M-12 -6 Q0 -15 12 -6" fill="none" stroke="{SIYOH}" stroke-width="4.4" stroke-linecap="round"/>')


def _osh_b():
    """Lagandagi osh: guruch, sabzi, goʻsht."""
    return (f'<ellipse cx="0" cy="6" rx="16" ry="5" fill="{AQL}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-12 5 Q-11 -9 0 -10 Q11 -9 12 5 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-7 -1 l3.4 -1.2 M2 -5 l3.4 1 M-2 1.5 l3.6 0 M5 0.5 l3 -1.2" stroke="{ANOR}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<circle cx="-3" cy="-6" r="2.4" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.2"/>')


def _bemani_b(style=''):
    """Bemaʼni soʻz: toʻqib chiqarilgan kulgili maxluqcha (pushti, uch koʻzli, moʻylovli antennali)."""
    koz = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4"/><circle cx="{x + 1}" cy="{y + 0.8}" r="{r * 0.45:.1f}" fill="{SIYOH}"/>'
                  for x, y, r in ((-5, -3, 3.6), (4.5, -4, 3), (0, -9.5, 2.4)))
    return (f'<g {style}><path d="M-5 -12 Q-9 -19 -12 -18 M5 -12 Q8 -20 12 -18" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<circle cx="-12" cy="-18" r="2.4" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.3"/><circle cx="12" cy="-18" r="2.4" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.3"/>'
            f'<path d="M-13 8 Q-16 -6 -6 -13 Q0 -16 6 -13 Q16 -6 13 8 Q8 6 6 9 Q3 6 0 9 Q-3 6 -6 9 Q-8 6 -13 8 Z" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'{koz}<path d="M-4 3 Q0 6.5 4 3" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>')


def _qofiya_iz(style=''):
    """Qofiya belgisi: soʻz rasmi tagidagi sariq chiziqcha (hamma qofiyadosh soʻzda bir xil)."""
    return f'<g transform="translate(0 17)"><g {style}><rect x="-9" y="-2.5" width="18" height="5" rx="2.5" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6"/></g></g>'


def _soz(rasm, iz_style=''):
    return rasm + _qofiya_iz(iz_style)


QF_OX, QF_BX = 80, 238
QF_ONA_P, QF_BOLA_P = (124, 52), (252, 58)


@sahna('a_qofiya', 1)
def a_qofiya_1():
    """Ona «tosh» deydi (pufakda tosh). Bola oʻxshash soʻzlarni birin-ketin aytadi: bosh (boshiga tegadi),
    qosh (qoshini koʻtarib, unga ishora qiladi), osh (qornini silab, labini yalaydi). Har soʻz pufakka qoʻshiladi,
    hammasining tagida bir xil sariq qofiya belgisi. Ona har javobga bosh irgʻaydi, oxirida qarsak chaladi."""
    s = Sahna(13)
    ona = Ona(s, QF_OX, k=1.0).qara(5, 1).kul(0, 99).gapir(4, 14, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 34: 0, 37: 5, 40: 0, 56: 0, 59: 5, 62: 0, 78: 0, 81: 5, 84: 0, 100: 0})
    chapak(ona, 86, 96, marta=2, y=-84)
    bola = _bola(s, QF_BX).qara(-5, 1).kul(0, 99).qis(16)
    bola.gapir(22, 30, qadam=4, kalit=False).gapir(44, 52, qadam=4, kalit=False).gapir(66, 74, qadam=4, kalit=False)
    bola.qatlam('qosh_baland', (44, 60), kalit=False).qatlam('ogiz_til', (76, 88), kalit=False)
    bosh = _yetkaz(bola, 'ch', (-27, -124))
    qosh = _yetkaz(bola, 'ch', (-21, -133))
    qorin_ch, qorin_ong = (-7, -60), (8, -64)
    bola.qol('ch', 'dam', {0: 'dam', 20: 'dam', 25: bosh, 28: (bosh[0] + 1, bosh[1] - 3), 31: bosh, 36: bosh, 40: 'dam', 42: 'dam',
                           47: qosh, 58: qosh, 62: 'dam', 64: 'dam', 69: qorin_ch, 73: (qorin_ch[0] + 4, qorin_ch[1] - 2),
                           77: qorin_ch, 81: (qorin_ch[0] + 4, qorin_ch[1] - 2), 86: qorin_ch, 90: 'dam', 100: 'dam'})
    bola.qol('ong', 'dam', {0: 'dam', 64: 'dam', 69: qorin_ong, 73: (qorin_ong[0] - 4, qorin_ong[1] + 2), 77: qorin_ong,
                            81: (qorin_ong[0] - 4, qorin_ong[1] + 2), 86: qorin_ong, 90: 'dam', 100: 'dam'})
    javob = _gap(*(f'<g {s.pop(a, 97)}>{_soz(r)}</g>' for r, a in ((_bola_yuz(0.95), 22), (_qosh_b(), 44), (_osh_b(), 66))), oraliq=36)
    return s.svg(soya(QF_OX, 52) + ona.chiz() + soya(QF_BX, 24) + bola.chiz()
                 + pufak(*QF_ONA_P, 64, 58, dum=(-30, 50), ich=f'<g transform="translate(0 -6)">{_soz(_tosh_b())}</g>', style=s.mayin((2, 97)))
                 + pufak(*QF_BOLA_P, 120, 58, dum=(-14, 50), ich=f'<g transform="translate(0 -6)">{javob}</g>', style=s.mayin((18, 97)))
                 + chaqna(s, [(296, 26, 0.7)], 86, 97))


@sahna('a_qofiya', 2)
def a_qofiya_2():
    """Bola toʻqib chiqarilgan «gosh» deydi (pufakda kulgili maxluqcha). Ikkovi kulishadi. Keyin toshning va
    maxluqchaning sariq qofiya belgilari birga yalt etadi: kulgili, lekin qofiya. Ona qarsak chaladi."""
    s = Sahna(11)
    ona = Ona(s, QF_OX, k=1.0).qara(5, 1).kul(0, 99).gapir(2, 10, qadam=4, kalit=False).qatlam('ogiz_ochiq', (28, 52))
    chapak(ona, 70, 86, marta=3, y=-84)
    bola = _bola(s, QF_BX).qara(-5, 1).kul(0, 99).gapir(14, 22, qadam=4, kalit=False).qatlam('ogiz_ochiq', (28, 52))
    qah = s.sakra(30, 36, 42, 48, dy=-3, eni=4)
    qah2 = s.sakra(31, 37, 43, 49, dy=-4, eni=4)
    bola.qol('ch', 'dam', {0: 'dam', 28: 'dam', 32: (-10, -66), 48: (-10, -66), 52: 'dam', 100: 'dam'})
    yalt = s.harakat(T('scale(1)'), {0: T('scale(1)'), 56: T('scale(1)'), 59: T('scale(1.5)'), 62: T('scale(1)'),
                                     65: T('scale(1.5)'), 68: T('scale(1)'), 100: T('scale(1)')})
    lip = s.bur(0, {0: 0, 18: 0, 22: -10, 26: 8, 30: -8, 34: 6, 38: 0, 100: 0}, nuqta=(0, 8))
    p_ona = pufak(*QF_ONA_P, 64, 58, dum=(-30, 50), ich=f'<g transform="translate(0 -6)">{_tosh_b()}{_qofiya_iz(yalt)}</g>', style=s.mayin((0.5, 97)))
    p_bola = pufak(*QF_BOLA_P, 64, 58, dum=(-14, 50), ich=f'<g transform="translate(0 -6)">{_bemani_b(lip)}{_qofiya_iz(yalt)}</g>',
                   style=s.mayin((12, 97)))
    return s.svg(soya(QF_OX, 52) + f'<g {qah}>{ona.chiz()}</g>' + soya(QF_BX, 24) + f'<g {qah2}>{bola.chiz()}</g>'
                 + p_ona + p_bola
                 + chaqna(s, [(QF_ONA_P[0] + 22, QF_ONA_P[1] + 18, 0.6), (QF_BOLA_P[0] + 22, QF_BOLA_P[1] + 18, 0.6)], 56, 72)
                 + chaqna(s, [(296, 30, 0.7)], 74, 92))


def _satr(soni=3, x0=-44):
    """Sheʼr satri oʻrnida: qisqa yumaloq chiziqchalar (soʻzlar), matnsiz."""
    return ''.join(f'<rect x="{x0 + i * 15}" y="-2.5" width="11" height="5" rx="2.5" fill="{KULRANG_OCH}" stroke="{SIYOH}" stroke-width="1.2"/>' for i in range(soni))


@sahna('a_qofiya', 3)
def a_qofiya_3():
    """Qofiyali qisqa sheʼr: ona ritmda qarsak chalib aytadi (pufakda ikki satr: birinchisi «tosh» bilan tugaydi,
    ikkinchisining oxiri — boʻsh katak va soʻroq). Ona toʻxtab, qoʻli bilan bolaga navbat beradi; bola oʻylab,
    «osh» deydi — osh boʻsh katakka tushadi, qofiya belgisi yalt etadi. Ona quvonib qarsak chaladi."""
    s = Sahna(13)
    ona = Ona(s, QF_OX, k=1.0).qara(5, 1).kul(0, 99).gapir(4, 34, qadam=5, kalit=False)
    bola = _bola(s, QF_BX).qara(-5, 1).kul(0, 30, 56, 99).gapir(48, 56, qadam=4, kalit=False).qis(20)
    bola.qara(-5, 1, yol={0: (-5, 1), 36: (-5, 1), 40: (-2, -6), 46: (-2, -6), 50: (-5, 1), 100: (-5, 1)})
    # ona: ritmda qarsak (sheʼr), soʻng qoʻli bilan navbat beradi, oxirida quvonib qarsak
    d = 4
    (och_ch, birga_ch), (och_ong, birga_ong) = (ona.chapak_nuqta(yon, -82) for yon in ('ch', 'ong'))
    ych, yong = {0: 'dam', 2: och_ch}, {0: 'dam', 2: och_ong}
    for i in range(8):
        t_ = 4 + i * d
        ych[t_ + d / 2], ych[t_ + d] = birga_ch, och_ch
        yong[t_ + d / 2], yong[t_ + d] = birga_ong, och_ong
    nav = _yetkaz(ona, 'ong', (66, -100))
    ych.update({40: 'dam', 72: 'dam', 74: och_ch, 76: birga_ch, 78: och_ch, 80: birga_ch, 82: och_ch, 84: birga_ch, 88: 'dam', 100: 'dam'})
    yong.update({40: nav, 58: nav, 64: 'dam', 72: 'dam', 74: och_ong, 76: birga_ong, 78: och_ong, 80: birga_ong, 82: och_ong, 84: birga_ong,
                 88: 'dam', 100: 'dam'})
    ona.qol('ch', 'dam', ych).qol('ong', 'dam', yong)
    bola.qol('ong', 'dam', {0: 'dam', 38: 'dam', 42: (7, -101), 47: (7, -101), 51: 'dam', 100: 'dam'})
    notalar = ''.join(nota(x, y, 0.8, s.suz(a, a + 14, dx=dx, dy=-22, kalit=False)) for x, y, a, dx in
                      ((40, 112, 6, -6), (130, 120, 14, 6), (52, 104, 22, -4), (138, 112, 30, 5)))
    # pufak: ikki satr; birinchisi tosh bilan, ikkinchisi boʻsh katak (soʻroq) bilan tugaydi
    yalt = s.harakat(T('scale(1)'), {0: T('scale(1)'), 64: T('scale(1)'), 68: T('scale(1.5)'), 72: T('scale(1)'), 100: T('scale(1)')})
    katak = (f'<g {s.harakat(O(0), {0: O(1), 62: O(1), 64: O(0), 100: O(0)}, ease="linear")}>'
             f'<rect x="-13" y="-12" width="26" height="24" rx="5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-dasharray="4 3"/>'
             f'{_sorov_belgi(0, 0, 0.8, KUBIK)}</g>'
             f'<g transform="translate(0 -1) scale(0.85)"><g {s.pop(62, 97)}>{_osh_b()}</g></g>')
    satr1 = f'<g transform="translate(0 -18)">{_satr()}</g><g transform="translate(30 -22) scale(0.85)">{_tosh_b()}{_qofiya_iz()}</g>'
    satr2 = f'<g transform="translate(0 18)">{_satr()}</g><g transform="translate(30 16)">{katak}<g transform="scale(0.85)">{_qofiya_iz(yalt)}</g></g>'
    p_ona = pufak(128, 50, 104, 84, dum=(-40, 66), ich=satr1 + satr2, style=s.mayin((2, 97)))
    p_bola = pufak(260, 70, 56, 52, dum=(-18, 46), ich=f'<g transform="translate(0 -5)">{_osh_b()}{_qofiya_iz()}</g>', style=s.mayin((46, 97)))
    return s.svg(soya(QF_OX, 52) + ona.chiz() + soya(QF_BX, 24) + bola.chiz() + notalar + p_ona + p_bola
                 + chaqna(s, [(158, 76, 0.7), (186, 40, 0.6)], 64, 82))


# ---------------- a_son_yoli ----------------
# Raqamlar shrift bilan emas, chiziq bilan chiziladi (0..6 x 0..10 birlikdagi qoʻlyozma shakllar).

_RAQAM_YOL = {
    '0': 'M3 0 C7 0 7 10 3 10 C-1 10 -1 0 3 0 Z',
    '1': 'M0.8 2.4 L3.6 0 V10',
    '2': 'M0.4 2.6 C0.6 -0.6 6 -0.8 5.6 3 C5.4 5 2 7 0.2 10 H6',
    '3': 'M0.5 1 C2 -0.4 5.8 0 5.4 2.6 C5.1 4.4 3.4 4.9 2.2 4.9 C4 4.9 6 5.6 5.8 7.6 C5.6 10.4 1.6 10.6 0.2 9',
    '4': 'M4.4 10 V0 L0 7 H6',
    '5': 'M5.6 0 H1.2 L0.8 4.4 C2.6 3.4 5.8 3.8 5.8 6.8 C5.8 10.4 1.6 10.6 0.2 9',
    '6': 'M5 0.6 C2 -0.4 0.2 3 0.2 6.4 C0.2 9 1.6 10 3 10 C4.8 10 5.8 8.6 5.8 6.8 C5.8 5 4.6 3.8 3 3.8 C1.6 3.8 0.4 4.8 0.2 6.4',
    '7': 'M0.2 0 H5.8 L2.2 10',
    '8': 'M3 4.8 C0.6 4.6 0.6 0 3 0 C5.4 0 5.4 4.6 3 4.8 C0.2 5 0.2 10 3 10 C5.8 10 5.8 5 3 4.8 Z',
    '9': 'M5.8 3.6 C5.6 5.2 4.4 6.2 3 6.2 C1.4 6.2 0.2 5 0.2 3.2 C0.2 1.4 1.4 0 3 0 C4.6 0 5.8 1.4 5.8 3.6 C5.8 7 4.4 10 1 9.6',
}


def _raqam(son, x, y, h=16, rang=SIYOH, eni=2.4):
    """Son (masalan 7 yoki 10): markazi (x, y), balandligi h px; har raqam chiziq bilan chiziladi."""
    s_ = str(son)
    k = h / 10
    w = 6 + 2.2 * (len(s_) - 1) + 6 * (len(s_) - 1)
    x0 = x - w * k / 2
    return ''.join(f'<path d="{_RAQAM_YOL[c]}" transform="translate({x0 + i * 8.2 * k:.1f} {y - h / 2:.1f}) scale({k:.3f})" fill="none" '
                   f'stroke="{rang}" stroke-width="{eni / k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' for i, c in enumerate(s_))


def _figura(rang=QUYOSH, k=1.3):
    """Oʻyin figurasi (yon koʻrinish): (0, 0) — taglik oʻrtasi; boshi (0, -21k) da."""
    return (f'<g transform="scale({k})"><ellipse cx="0" cy="-1.5" rx="9" ry="3.2" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-7 -2 Q-6 -8 -3 -13 L-2.6 -15 H2.6 L3 -13 Q6 -8 7 -2 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-15" rx="4.6" ry="1.8" fill="{rang}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<circle cy="-21" r="5.6" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-2.6 -23 Q-1 -25 1 -25" fill="none" stroke="{OQ}" stroke-width="1.6" stroke-linecap="round" opacity="0.8"/></g>')


_ZAR_NUQTA = {1: [(0, 0)], 2: [(-4, -4), (4, 4)], 3: [(-4, -4), (0, 0), (4, 4)], 4: [(-4, -4), (4, -4), (-4, 4), (4, 4)],
              5: [(-4, -4), (4, -4), (0, 0), (-4, 4), (4, 4)], 6: [(-4, -4), (4, -4), (-4, 0), (4, 0), (-4, 4), (4, 4)]}


def _zar(son, k=1.0):
    """Zar (yuzi): (0, 0) — markazi, eni 18k."""
    return (f'<g transform="scale({k})"><rect x="-9" y="-9" width="18" height="18" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.9" fill="{SIYOH}"/>' for x, y in _ZAR_NUQTA[son]) + '</g>')


def _son_taxta(x0, y0, w, h, sonlar, yorit=None, oxir=None):
    """Son yoʻli taxtasi: bir qator katak (chapdan oʻngga), har birida raqam. yorit: {son: style} — katak yorishi.
    oxir: oxirgi katak ustidagi belgi (bayroqcha) uchun son."""
    n_ = len(sonlar)
    yorit = yorit or {}
    nat = f'<rect x="{x0 - 4}" y="{y0 - 4}" width="{w * n_ + 8}" height="{h + 8}" rx="6" fill="{TANA}" stroke="{SIYOH}" stroke-width="2.2"/>'
    for i, son in enumerate(sonlar):
        x = x0 + i * w
        nat += f'<rect x="{x + 1}" y="{y0}" width="{w - 2}" height="{h}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4"/>'
        if son in yorit:
            nat += f'<rect x="{x + 1}" y="{y0}" width="{w - 2}" height="{h}" rx="3" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.4" {yorit[son]}/>'
        nat += _raqam(son, x + w / 2, y0 + h / 2, h=min(h * 0.56, w * 0.62 if son < 10 else w * 0.42), eni=2.2 if h > 20 else 1.6)
    if oxir:
        fx = x0 + n_ * w + 4
        nat = f'<g transform="translate({fx} {y0 + h - 2}) scale(0.62)">{_bayroqcha(ANOR)}</g>' + nat
    return nat


def _katak_x(x0, w, son, boshi=1):
    return x0 + (son - boshi + 0.5) * w


def _sakrash_yoli(nuqtalar, vaqtlar, baland=16):
    """Figura sakrab yuradigan yoʻl: nuqtalar [(x, y)...], vaqtlar [(a, b)...] — har sakrash oraligʻi. Qaytaradi {foiz: (x, y)}."""
    yol = {}
    for (p, q), (a, b) in zip(zip(nuqtalar, nuqtalar[1:]), vaqtlar):
        yol[a] = p
        yol[(a + b) / 2] = ((p[0] + q[0]) / 2, min(p[1], q[1]) - baland)
        yol[b] = q
    return yol


SY_ORQA, SY_OLD = 204, 266                        # stol usti: orqa va old cheti (usti biroz yuqoridan koʻrinadi)
SY_X0, SY_W, SY_Y0, SY_H = 24, 28, 236, 24       # taxta: 1–10, chapdan oʻngga (stol ustida)
SY_FK = 1.1                                       # figura oʻlchami
SY_TAG = SY_Y0 + 3                                # figura taglik chizigʻi
SY_ZAR = (186, 216)                               # zar tushadigan joy (taxta ortida, stolda)
SY_BK, SY_OK = 1.6, 1.45


def _sy_odamlar(s, BX=262, OX=56):
    """Stol ortida: ona chapda, bola oʻngda; yelkalari stol ustidan yuqorida (y ~ 180)."""
    ona = Ona(s, OX, y=180 + 93 * SY_OK, k=SY_OK)
    bola = _bola(s, BX, y=180 + 93 * SY_BK, k=SY_BK)
    return ona, bola


def _sy_stol():
    return (f'<rect x="-4" y="{SY_ORQA}" width="{ENI + 8}" height="{SY_OLD - SY_ORQA}" fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="-4" y="{SY_OLD}" width="{ENI + 8}" height="{BOYI - SY_OLD + 4}" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>')


def _sy_x(son):
    return _katak_x(SY_X0, SY_W, son)


def _sy_figura(s, rang, kalit, yol):
    return f'<g {s.yur(kalit, yol)}>{_figura(rang, SY_FK)}</g>'


def _sy_tutish(x, y=SY_TAG):
    """Figurani ushlash nuqtasi (sahnada): tanasidan."""
    return (x + 2, y - 15 * SY_FK)


def _zar_tashla(s, qol_yol, b, son, oldingi, kalit_son):
    """Zar: qoʻl yoʻli (qol_yol: {foiz: (x, y)}) tugagach, aylanib SY_ZAR ga b da tushadi va `son` ni koʻrsatadi."""
    t0 = max(qol_yol)
    p0 = qol_yol[t0]
    yol = {0: SY_ZAR}
    yol.update(qol_yol)
    yol[(t0 + b) / 2] = ((p0[0] + SY_ZAR[0]) / 2, min(p0[1], SY_ZAR[1]) - 18)
    yol[b], yol[100] = SY_ZAR, SY_ZAR
    aylan = s.bur(0, {0: 0, t0: 0, b: 360, 100: 360}, nuqta=(0, 0), ease='ease-out')
    yuz = (f'<g {s.korin((0, t0), kalit=False)}>{_zar(oldingi)}</g>'
           f'<g {s.korin((t0, b), kalit=False)}>{_zar(3)}</g>'
           f'<g {s.korin((b, 99.98), kalit=(kalit_son == son))}>{_zar(son)}</g>')
    return f'<g {s.yur(SY_ZAR, yol)}><g {aylan}>{yuz}</g></g>'


def _qol_yoli(odam, yon, kalit, yol, tomon='past'):
    odam.qol(yon, _koz_ostida(odam, yon, kalit), {p: _koz_ostida(odam, yon, v) for p, v in sorted(yol.items())}, tomon=tomon)


@sahna('a_son_yoli', 1)
def a_son_yoli_1():
    """Navbat bilan: bola zarni silkitib tashlaydi (ikki), oʻz sariq figurasini ikki katak oldinga suradi. Keyin
    ona zarni oladi, tashlaydi (bir), yashil figurasini bir katak suradi. Taxta — 1 dan 10 gacha bir qator."""
    s = Sahna(14)
    ona, bola = _sy_odamlar(s)
    B0, B1 = 7, 9            # bola figurasi
    O0, O1 = 4, 5            # ona figurasi
    # bola: zarni oladi (4..8), silkitadi (8..16), tashlaydi (16..21); figura 7 -> 8 -> 9 (26..40)
    silk = (204, 204)
    zy = {4: SY_ZAR, 8: (SY_ZAR[0], SY_ZAR[1] - 6), 10: silk, 12: (silk[0], silk[1] - 6), 14: silk, 16: (silk[0], silk[1] - 6)}
    bp = [(_sy_x(i), SY_TAG) for i in range(B0, B1 + 1)]
    b_yol = {0: bp[0], 26: bp[0]}
    b_yol.update(_sakrash_yoli(bp, [(27, 33), (34, 40)]))
    b_yol.update({96: bp[-1], 97: bp[0], 100: bp[0]})
    dam_b = (226, 214)
    bq = {0: dam_b, 2: dam_b, 5: (SY_ZAR[0] + 6, SY_ZAR[1] - 2)}
    bq.update({t_: (p[0] + 6, p[1] - 2) for t_, p in zy.items() if 8 <= t_})
    bq[19] = (silk[0] - 6, silk[1] + 4)
    bq[24] = _sy_tutish(*bp[0])
    bq.update({t_: _sy_tutish(*p) for t_, p in b_yol.items() if 26 <= t_ <= 40})
    bq[45], bq[100] = dam_b, dam_b
    _qol_yoli(bola, 'ch', dam_b, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 214)))
    bola.qara(-6, 6, yol={0: (-6, 6), 18: (-7, 4), 24: (-3, 8), 42: (-8, 5), 100: (-6, 6)}).kul(0, 99).qis(60)
    # ona: zarni oladi (48..52), silkitadi, tashlaydi (60..65); figura 4 -> 5 (68..76)
    silk_o = (138, 202)
    op = [(_sy_x(i), SY_TAG) for i in range(O0, O1 + 1)]
    o_yol = {0: op[0], 67: op[0]}
    o_yol.update(_sakrash_yoli(op, [(68, 76)]))
    o_yol.update({96: op[-1], 97: op[0], 100: op[0]})
    dam_o = (112, 214)
    zo = {48: SY_ZAR, 52: (SY_ZAR[0], SY_ZAR[1] - 6), 54: silk_o, 56: (silk_o[0], silk_o[1] - 6), 58: silk_o, 60: (silk_o[0], silk_o[1] - 6)}
    oq = {0: dam_o, 44: dam_o, 48: (SY_ZAR[0] - 6, SY_ZAR[1] - 2)}
    oq.update({t_: (p[0] - 6, p[1] - 2) for t_, p in zo.items() if 52 <= t_})
    oq[63] = (silk_o[0] + 8, silk_o[1] + 6)
    oq[66] = _sy_tutish(*op[0])
    oq.update({t_: _sy_tutish(*p) for t_, p in o_yol.items() if 67 <= t_ <= 76})
    oq[81], oq[100] = dam_o, dam_o
    _qol_yoli(ona, 'ong', dam_o, oq)
    ona.qara(6, 6, yol={0: (6, 6), 4: (8, 4), 44: (8, 4), 48: (6, 6), 100: (6, 6)}).kul(0, 99).qis(30)
    zar1 = f'<g {s.korin((0, 48), kalit=False)}>{_zar_tashla(s, zy, 22, 2, 1, 1)}</g>'
    zar2 = f'<g {s.korin((48, 99.98))}>{_zar_tashla(s, zo, 65, 1, 2, 1)}</g>'
    soya_z = f'<ellipse cx="{SY_ZAR[0]}" cy="{SY_ZAR[1] + 10}" rx="11" ry="2.4" fill="{SIYOH}" opacity="0.15"/>'
    yorit = {8: s.mayin((32, 46), kalit=False), 9: s.mayin((39, 54)), 5: s.mayin((75, 90))}
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + soya_z
                 + _son_taxta(SY_X0, SY_Y0, SY_W, SY_H, list(range(1, 11)), yorit=yorit, oxir=True)
                 + _sy_figura(s, MUHIT, op[-1], o_yol) + _sy_figura(s, QUYOSH, bp[-1], b_yol)
                 + zar1 + zar2 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong'))


def _vergul(k=1.0):
    return f'<path d="M1 -1 Q2 3 -1.6 6" fill="none" stroke="{SIYOH}" stroke-width="{2.6 * k:.1f}" stroke-linecap="round"/>'


@sahna('a_son_yoli', 2)
def a_son_yoli_2():
    """Har qadamda raqamni aytish (yaqinroq): zar ikkini koʻrsatgan. Bola figurasini 3 dan 4 ga suradi — katak
    yorishadi, bola «4» deydi; yana 5 ga — «5». Pufakda «4, 5». Ona tinglab, bosh irgʻaydi."""
    s = Sahna(12)
    ona, bola = _sy_odamlar(s)
    X0 = 108                                        # taxta oʻngga surilgan: 4 va 5 bola oldida
    sx = lambda son: _katak_x(X0, SY_W, son)
    bp = [(sx(i), SY_TAG) for i in (3, 4, 5)]
    b_yol = {0: bp[0], 10: bp[0]}
    b_yol.update(_sakrash_yoli(bp, [(11, 18), (32, 39)]))
    b_yol.update({95: bp[-1], 96: bp[0], 100: bp[0]})
    dam_b = (226, 214)
    bq = {0: dam_b, 4: dam_b, 9: _sy_tutish(*bp[0])}
    bq.update({t_: _sy_tutish(*p) for t_, p in b_yol.items() if 10 <= t_ <= 39})
    bq[44], bq[100] = dam_b, dam_b
    _qol_yoli(bola, 'ch', dam_b, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 214)))
    bola.qara(-6, 7, yol={0: (-6, 7), 18: (-6, 7), 21: (-2, 2), 28: (-2, 2), 31: (-6, 7), 39: (-6, 7), 42: (-2, 2), 52: (-2, 2), 56: (-6, 7), 100: (-6, 7)})
    bola.kul(0, 99).gapir(19, 27, qadam=4, kalit=False).gapir(40, 48, qadam=4, kalit=False)
    ona.qara(7, 6).kul(0, 99).qis(70)
    ona.bosh(0, {0: 0, 24: 0, 27: 5, 30: 0, 45: 0, 48: 5, 51: 0, 100: 0})
    ona.qol('ong', _koz_ostida(ona, 'ong', (130, 214)), tomon='past')
    yorit = {4: s.mayin((17, 40), kalit=False), 5: s.mayin((38, 95))}
    pufak_ich = _gap(f'<g {s.pop(19, 97)}>{_raqam(4, 0, 0, 26, eni=3.4)}</g>', f'<g {s.pop(40, 97)}>{_vergul()}</g>',
                     f'<g {s.pop(40, 97)}>{_raqam(5, 0, 0, 26, eni=3.4)}</g>', oraliq=17)
    zar = f'<g transform="translate({SY_ZAR[0]} {SY_ZAR[1]})">{_zar(2)}</g>'
    o_fig = f'<g transform="translate({sx(1)} {SY_TAG})">{_figura(MUHIT, SY_FK)}</g>'
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + f'<ellipse cx="{SY_ZAR[0]}" cy="{SY_ZAR[1] + 10}" rx="11" ry="2.4" fill="{SIYOH}" opacity="0.15"/>' + zar
                 + _son_taxta(X0, SY_Y0, SY_W, SY_H, list(range(1, 11)), yorit=yorit, oxir=True)
                 + o_fig + _sy_figura(s, QUYOSH, bp[-1], b_yol) + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + pufak(222, 46, 76, 52, dum=(16, 44), ich=pufak_ich, style=s.mayin((18, 97)))
                 + chaqna(s, [(sx(5) + 14, SY_Y0 - 6, 0.6)], 40, 54))


@sahna('a_son_yoli', 3)
def a_son_yoli_3():
    """Kim birinchi 10 ga yetsa — gʻolib: bola figurasini 8 dan 9 ga, 9 dan 10 ga (marra bayroqchasi) suradi.
    10-katak yorishadi, uchqunlar; bola qoʻllarini koʻtarib quvonadi, ona qarsak chaladi."""
    s = Sahna(12)
    ona, bola = _sy_odamlar(s)
    X0 = 16
    sx = lambda son: _katak_x(X0, SY_W, son)
    bp = [(sx(i), SY_TAG) for i in (8, 9, 10)]
    b_yol = {0: bp[0], 10: bp[0]}
    b_yol.update(_sakrash_yoli(bp, [(11, 18), (21, 28)]))
    b_yol.update({95: bp[-1], 96: bp[0], 100: bp[0]})
    dam_b = (226, 214)
    yuqori_ch, yuqori_ong = (-29, -127), (29, -127)
    bq = {0: dam_b, 4: dam_b, 9: _sy_tutish(*bp[0])}
    bq.update({t_: _sy_tutish(*p) for t_, p in b_yol.items() if 10 <= t_ <= 28})
    bq[31] = (bq[28][0] - 4, bq[28][1] - 8)
    bola.qol('ch', _koz_ostida(bola, 'ch', dam_b), {**{p: _koz_ostida(bola, 'ch', v) for p, v in sorted(bq.items()) if p <= 31},
                                                     36: yuqori_ch, 42: (-24, -131), 48: yuqori_ch, 54: (-24, -131), 60: yuqori_ch, 66: yuqori_ch,
                                                     72: _koz_ostida(bola, 'ch', dam_b), 100: _koz_ostida(bola, 'ch', dam_b)}, tomon='past')
    o_dam = _koz_ostida(bola, 'ong', (296, 214))
    bola.qol('ong', o_dam, {0: o_dam, 31: o_dam, 36: yuqori_ong, 42: (24, -131), 48: yuqori_ong, 54: (24, -131), 60: yuqori_ong,
                            66: yuqori_ong, 72: o_dam, 100: o_dam})
    bola.qara(-6, 7, yol={0: (-6, 7), 32: (-6, 7), 36: (0, 2), 70: (0, 2), 74: (-6, 7), 100: (-6, 7)}).kul(0, 99)
    bola.qatlam('ogiz_ochiq', (34, 70), kalit=False)
    ona.qara(7, 5).kul(0, 99)
    chapak(ona, 36, 66, marta=4, y=-84)
    yorit = {10: s.mayin((27, 95))}
    zar = f'<g transform="translate({SY_ZAR[0]} {SY_ZAR[1]})">{_zar(2)}</g>'
    o_fig = f'<g transform="translate({sx(6)} {SY_TAG})">{_figura(MUHIT, SY_FK)}</g>'
    sakra = s.sakra(38, 50, 62, dy=-6, eni=6)
    return s.svg(ona.chiz() + f'<g {sakra}>{bola.chiz(qolsiz=("ch", "ong"))}</g>' + _sy_stol()
                 + f'<ellipse cx="{SY_ZAR[0]}" cy="{SY_ZAR[1] + 10}" rx="11" ry="2.4" fill="{SIYOH}" opacity="0.15"/>' + zar
                 + _son_taxta(X0, SY_Y0, SY_W, SY_H, list(range(1, 11)), yorit=yorit, oxir=True)
                 + o_fig + _sy_figura(s, QUYOSH, bp[-1], b_yol) + f'<g {sakra}>{bola.qol_svg("ch")}{bola.qol_svg("ong")}</g>'
                 + chaqna(s, [(sx(10) - 6, SY_Y0 - 26, 0.9), (sx(10) + 18, SY_Y0 - 40, 0.7), (sx(10) - 30, SY_Y0 - 44, 0.6)], 28, 46)
                 + chaqna(s, [(176, 70, 0.8), (300, 92, 0.7)], 40, 70))


def _mini_taxta():
    """Hafta katagi uchun: kichik taxta va figura."""
    return (f'<rect x="-10" y="-3" width="20" height="9" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.4"/>'
            + ''.join(f'<rect x="{-8 + i * 5.6:.1f}" y="-1" width="4.4" height="5" rx="1" fill="{OQ}"/>' for i in range(3))
            + f'<g transform="translate(1 -2) scale(0.42)">{_figura(QUYOSH, 1.0)}</g>')


def _chorak_soat(s, x, y, r=24, a=4, b=90):
    """15 daqiqa: soat yuzida 12 dan 3 gacha chorak va shu chorak boʻylab yuradigan mil (raqamsiz)."""
    rr = r - 4
    belgi = ''.join(f'<path d="M{x + (r - 3) * math.cos(math.radians(u)):.1f} {y + (r - 3) * math.sin(math.radians(u)):.1f} '
                    f'L{x + (r - 7) * math.cos(math.radians(u)):.1f} {y + (r - 7) * math.sin(math.radians(u)):.1f}" stroke="{SIYOH}" '
                    f'stroke-width="2.2" stroke-linecap="round"/>' for u in range(0, 360, 90))
    mil = s.bur(90, {0: 0, a: 0, b: 90, 96: 90, 100: 0}, nuqta=(x, y), ease='linear')
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{x} {y} V{y - rr} A{rr} {rr} 0 0 1 {x + rr} {y} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            + belgi + f'<g {mil}><path d="M{x} {y} V{y - rr + 3}" stroke="{SIYOH}" stroke-width="2.8" stroke-linecap="round"/></g>'
            f'<circle cx="{x}" cy="{y}" r="3" fill="{SIYOH}"/>')


@sahna('a_son_yoli', 4)
def a_son_yoli_4():
    """Haftada 3–4 marta, 15 daqiqadan: tepada hafta qatori — uch kunga taxta belgisi tushadi, toʻrtinchisi
    xiraroq (ixtiyoriy); yonida chorak soat (15 daqiqa). Pastda: avval 1–10 taxta (figura 10 gacha sakraydi),
    keyin strelka va 1–20 taxta (figura 20 gacha)."""
    s = Sahna(13)
    hafta = ''
    for i in range(7):
        x = 40 + i * 32
        hafta += f'<rect x="{x - 13}" y="31" width="26" height="26" rx="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
    for i, a, xira in ((0, 4, False), (2, 10, False), (4, 16, False), (6, 22, True)):
        x = 40 + i * 32
        ich = f'<g opacity="0.45">{_mini_taxta()}</g>' if xira else _mini_taxta()
        hafta += f'<g transform="translate({x} 44) scale(1.15)"><g {s.pop(a, 97)}>{ich}</g></g>'
    soat = _chorak_soat(s, 290, 46, 24, 4, 50)
    # 1–10 taxta
    T1 = (34, 118, 26, 28)
    t1p = [(_katak_x(T1[0], T1[2], i), T1[1] + 3) for i in range(1, 11)]
    t1y = {0: t1p[0], 26: t1p[0]}
    t1y.update(_sakrash_yoli(t1p, [(27 + i * 2.4, 28.8 + i * 2.4) for i in range(9)], baland=10))
    t1y.update({96: t1p[-1], 97: t1p[0], 100: t1p[0]})
    taxta1 = _son_taxta(*T1[:2], T1[2], T1[3], list(range(1, 11)), oxir=True) + f'<g {s.yur(t1p[-1], t1y)}>{_figura(QUYOSH, 1.0)}</g>'
    # 1–20 taxta (strelkadan keyin)
    T2 = (19, 222, 14.2, 22)
    t2p = [(_katak_x(T2[0], T2[2], i), T2[1] + 3) for i in range(1, 21)]
    t2y = {0: t2p[0], 62: t2p[0]}
    t2y.update(_sakrash_yoli(t2p, [(63 + i * 1.5, 64.2 + i * 1.5) for i in range(19)], baland=8))
    t2y.update({96: t2p[-1], 97: t2p[0], 100: t2p[0]})
    taxta2 = (f'<g {s.mayin((54, 97))}>' + _son_taxta(*T2[:2], T2[2], T2[3], list(range(1, 21)), oxir=True)
              + f'<g {s.yur(t2p[-1], t2y)}>{_figura(QUYOSH, 0.8)}</g></g>')
    strelka = f'<g {s.mayin((50, 97))}>' \
              f'<path d="M165 160 V192" stroke="{SIYOH}" stroke-width="6" stroke-linecap="round"/>' \
              f'<path d="M165 160 V192" stroke="{QUYOSH}" stroke-width="2.6" stroke-linecap="round"/>' \
              f'<path d="M157 188 L165 200 L173 188 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/></g>'
    return s.svg(hafta + soat + taxta1 + strelka + taxta2)


# ---------------- a_juftini_top ----------------

JT_W, JT_H = 30, 27


def _karta_orqa(w=JT_W, h=JT_H):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="3.5" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M0 {-h / 2 + 5} L{w / 2 - 6} 0 L0 {h / 2 - 5} L{-w / 2 + 6} 0 Z" fill="none" stroke="{OQ}" stroke-width="1.6" opacity="0.7"/>')


def _karta_yuz(tur, w=JT_W, h=JT_H):
    rasm = {'yurak': yurak(0, 0.5, 1.1, rang=QALB),
            'quyosh': _quyosh(0, 0, 5.4).replace('stroke-width="2.6"', 'stroke-width="1.6"').replace(f'stroke-width="{KONTUR}"', 'stroke-width="1.6"'),
            'top': top(0, 0, 8.6).replace(f'stroke-width="{KONTUR}"', 'stroke-width="1.6"').replace('stroke-width="2"', 'stroke-width="1.3"')}[tur]
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="3.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>' + rasm


def _ochar_karta(s, tur, ochiq=(), kalit_ochiq=False, otish=2.5):
    """Ochiladigan karta: (0, 0) — markazi. ochiq: [(a, b)] — yuzi koʻrinadigan oraliqlar; a va b atrofida
    `otish` davomida agʻdariladi (b >= 99 — oxirigacha ochiq). Qaytaradi: svg."""
    if not ochiq:
        return _karta_orqa()
    k = {0: T('scaleX(1)'), 100: T('scaleX(1)')}
    for a, b in ochiq:
        k[a - otish], k[a], k[a + otish] = T('scaleX(1)'), T('scaleX(0.05)'), T('scaleX(1)')
        if b < 99:
            k[b - otish], k[b], k[b + otish] = T('scaleX(1)'), T('scaleX(0.05)'), T('scaleX(1)')
    agdar = s.harakat(T('scaleX(1)'), k)
    yuz_or = [(a, min(b, 99.98)) for a, b in ochiq]
    return (f'<g {agdar}><g {s.yashirin(*yuz_or, kalit=kalit_ochiq)}>{_karta_orqa()}</g>'
            f'<g {s.korin(*yuz_or, kalit=kalit_ochiq)}>{_karta_yuz(tur)}</g></g>')


JT_OX, JT_BX = 70, 250
JT_JOY = {'A': (136, 221), 'B': (172, 221), 'C': (208, 221), 'D': (136, 251), 'E': (172, 251), 'F': (208, 251)}
JT_TUR = {'A': 'quyosh', 'B': 'yurak', 'C': 'yurak', 'D': 'top', 'E': 'quyosh', 'F': 'top'}


def _jt_odamlar(s):
    ona = Ona(s, JT_OX, y=180 + 93 * SY_OK, k=SY_OK)
    bola = _bola(s, JT_BX, y=180 + 93 * QC_BK, k=QC_BK)
    return ona, bola


def _dasta(x, y, soni=3):
    """Teskari turgan kartalar dastasi."""
    return ''.join(f'<g transform="translate({x + i} {y - i * 2})">{_karta_orqa()}</g>' for i in range(soni))


@sahna('a_juftini_top', 1)
def a_juftini_top_1():
    """Kartalarni teskari yoyish: ona va bola oʻz dastasidan kartani olib, stolga qator-qator teskari qoʻyadi
    (ona toʻrttasini, bola ikkitasini). Oxirida stolda olti karta, hammasi orqasi bilan."""
    s = Sahna(12)
    ona, bola = _jt_odamlar(s)
    ona.qara(7, 7).kul(0, 99).qis(70)
    bola.qara(-6, 7).kul(0, 99).qis(64)
    O_D, B_D = (102, 216), (246, 216)                      # dastalar
    navbat = [('A', 'ona', 6), ('C', 'bola', 12), ('D', 'ona', 20), ('F', 'bola', 28), ('B', 'ona', 36), ('E', 'ona', 50)]
    kartalar = ''
    qyol = {'ona': {}, 'bola': {}}
    for nom, kim, p in navbat:
        d = O_D if kim == 'ona' else B_D
        joy = JT_JOY[nom]
        yol = {0: d, p: d, p + 8: joy, 96: joy, 97: d, 100: d}
        kartalar += f'<g {s.korin((p, 97))}><g {s.yur(joy, yol)}>{_karta_orqa()}</g></g>'
        q = qyol[kim]
        q[p - 4], q[p] = (d[0], d[1] - 6), (d[0], d[1] - 6)
        q[p + 8], q[p + 11] = (joy[0], joy[1] - 6), (joy[0] + (6 if kim == 'ona' else -6), joy[1] - 14)
    o_dam, b_dam = (98, 212), (240, 210)
    for kim in qyol:
        navbatma(qyol[kim], [(p, p + 8) for _, k, p in navbat if k == kim], kotar=3, yaqin=4)
    oy = {0: o_dam, 100: o_dam, 64: o_dam}
    oy.update(qyol['ona'])
    by = {0: b_dam, 100: b_dam, 44: b_dam}
    by.update(qyol['bola'])
    _qol_yoli(ona, 'ong', o_dam, oy)
    _qol_yoli(bola, 'ch', b_dam, by)
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 212)))
    dastalar = (f'<g {s.korin((0, 50), (97, 99.98), kalit=False)}>{_dasta(*O_D)}</g>'
                f'<g {s.korin((0, 28), (97, 99.98), kalit=False)}>{_dasta(*B_D)}</g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + dastalar + kartalar
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong'))


@sahna('a_juftini_top', 2)
def a_juftini_top_2():
    """Navbat bilan ikkitadan ochish: bola ikki kartani ochadi — ikkalasi yurak: uchqunlar, bola juftni oʻziga
    oladi. Ona ikkitasini ochadi — quyosh va toʻp, bir xil emas: ikkalasi yana teskari yopiladi."""
    s = Sahna(14)
    ona, bola = _jt_odamlar(s)
    UYUM = [(262, 216), (267, 211)]
    o_dam, b_dam = (98, 212), (240, 210)
    # bola: C (7) va B (14) ni ochadi; 30..44 da ikkalasini uyumga oladi
    tutish = lambda v: (v[0] + 6, v[1] - 10)
    by = {0: b_dam, 2: b_dam, 5: tutish(JT_JOY['C']), 8: tutish(JT_JOY['C']), 11: tutish(JT_JOY['B']), 15: tutish(JT_JOY['B']),
          19: b_dam, 28: b_dam, 31: tutish(JT_JOY['C']), 36: tutish(UYUM[0]), 39: tutish(JT_JOY['B']), 44: tutish(UYUM[1]),
          48: b_dam, 100: b_dam}
    _qol_yoli(bola, 'ch', b_dam, by)
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 212)))
    bola.qara(-6, 7).kul(0, 99).qis(80).qatlam('ogiz_ochiq', (18, 28), kalit=False)
    # ona: A (54) va D (62) ni ochadi, 78 da ikkalasini yopadi
    oy = {0: o_dam, 48: o_dam, 52: tutish(JT_JOY['A']), 55: tutish(JT_JOY['A']), 59: tutish(JT_JOY['D']), 62: tutish(JT_JOY['D']),
          66: o_dam, 72: o_dam, 75: tutish(JT_JOY['A']), 78: tutish(JT_JOY['A']), 80: tutish(JT_JOY['D']), 82: tutish(JT_JOY['D']),
          87: o_dam, 100: o_dam}
    _qol_yoli(ona, 'ong', o_dam, oy)
    ona.qara(7, 7).kul(0, 64, 78, 100).qatlam('ogiz_o', (64, 76), kalit=False).qatlam('qosh_baland', (64, 76), kalit=False)
    ona.bosh(0, {0: 0, 20: 0, 23: 5, 26: 0, 29: 5, 32: 0, 100: 0})
    kartalar = ''
    for nom, joy in JT_JOY.items():
        tur = JT_TUR[nom]
        if nom == 'C':
            ich, yol = _ochar_karta(s, tur, [(7, 97)], kalit_ochiq=True), {0: joy, 31: joy, 36: UYUM[0], 96: UYUM[0], 97: joy, 100: joy}
        elif nom == 'B':
            ich, yol = _ochar_karta(s, tur, [(14, 97)], kalit_ochiq=True), {0: joy, 39: joy, 44: UYUM[1], 96: UYUM[1], 97: joy, 100: joy}
        elif nom == 'A':
            ich, yol = _ochar_karta(s, tur, [(54, 78)]), None
        elif nom == 'D':
            ich, yol = _ochar_karta(s, tur, [(62, 80)]), None
        else:
            ich, yol = _karta_orqa(), None
        kalit = UYUM[0] if nom == 'C' else UYUM[1] if nom == 'B' else joy
        kartalar += f'<g {s.yur(kalit, yol)}>{ich}</g>' if yol else f'<g transform="translate({joy[0]} {joy[1]})">{ich}</g>'
    # B va C uyumga oxirgi boʻlib chiziladi (ustida)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + kartalar
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(188, 202, 0.7), (214, 196, 0.6), (160, 198, 0.5)], 17, 30))


def _karta_tor(x, y, ustun, qator, w=11, h=13, oraliq=2.4, style=''):
    """Kichik teskari kartalar toʻri: markazi (x, y)."""
    W, H = ustun * (w + oraliq) - oraliq, qator * (h + oraliq) - oraliq
    x0, y0 = x - W / 2, y - H / 2
    ich = ''.join(f'<rect x="{x0 + c * (w + oraliq):.1f}" y="{y0 + r * (h + oraliq):.1f}" width="{w}" height="{h}" rx="2" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.4"/>'
                  for r in range(qator) for c in range(ustun))
    return f'<g {style}>{ich}</g>'


@sahna('a_juftini_top', 3)
def a_juftini_top_3():
    """Kartalar sonini oshirish: 6 ta (2 x 3) -> 12 ta (3 x 4) -> 24 ta (4 x 6); har toʻr ustida soni.
    Pastda bola kattalashib boradi (yoshga qarab)."""
    s = Sahna(12)
    tor = [(54, 6, 3, 2, 4), (150, 12, 4, 3, 30), (262, 24, 6, 4, 56)]
    nat = ''
    for x, son, u, q, a in tor:
        nat += f'<g transform="translate({x} 46)"><g {s.pop(a, 97)}>{_raqam(son, 0, 0, 24, eni=3.2)}</g></g>'
        nat += f'<g transform="translate({x} 102)"><g {s.pop(a + 4, 97)}>{_karta_tor(0, 0, u, q)}</g></g>'
    for x0, x1, a in ((82, 112, 24), (192, 218, 50)):
        nat += (f'<g {s.mayin((a, 97))}><path d="M{x0} 102 H{x1 - 6}" stroke="{SIYOH}" stroke-width="5.6" stroke-linecap="round"/>'
                f'<path d="M{x0} 102 H{x1 - 6}" stroke="{QUYOSH}" stroke-width="2.4" stroke-linecap="round"/>'
                f'<path d="M{x1 - 8} 95 L{x1 + 2} 102 L{x1 - 8} 109 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/></g>')
    bolalar = ''
    for (x, son, u, q, a), k in zip(tor, (0.56, 0.66, 0.76)):
        b_ = _bola(s, x, k=k).kul(0, 99).qis(a + 20)
        bolalar += f'<g {s.mayin((a + 2, 97))}>{soya(x, 22 * k / 0.9)}{b_.chiz()}</g>'
    return s.svg(nat + bolalar)


# ---------------- a_saralash ----------------

SR_BX, SR_OX = 200, 50
SR_L, SR_R = 160, 226                 # laganlar markazi (x)
SR_LY = 250                            # laganlar qatori (y): old tomonda
SR_JOY = {'L1': (147, SR_LY), 'L2': (173, SR_LY), 'R1': (213, SR_LY), 'R2': (239, SR_LY)}
SR_UYUM = [(172, 216), (194, 216), (216, 216), (238, 216)]     # boshida bolaning oldida


def _sr_odamlar(s, bola_cls=None):
    ona = Ona(s, SR_OX, y=180 + 93 * SY_OK, k=SY_OK)
    bola = (bola_cls or _bola)(s, SR_BX, y=192 + 93 * QC_BK, k=QC_BK)
    return ona, bola


def _shakl(tur, rang, k=1.0):
    """Saralash narsasi: 'doira' yoki 'kvadrat', (0, 0) — markazi; k=1 da eni 18."""
    if tur == 'doira':
        return f'<circle r="{10.4 * k:.1f}" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'
    return f'<rect x="{-9.8 * k:.1f}" y="{-9.8 * k:.1f}" width="{19.6 * k:.1f}" height="{19.6 * k:.1f}" rx="2.5" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'


def _lagan(x, y, w=58, h=34, belgi='', belgi_st=''):
    """Saralash idishi (yuqoridan): ichida qoida belgisi (xira)."""
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="8" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<rect x="{x - w / 2 + 4}" y="{y - h / 2 + 4}" width="{w - 8}" height="{h - 8}" rx="5" fill="none" stroke="{SIYOH}" stroke-width="1.2" opacity="0.3"/>'
            f'<g transform="translate({x} {y})"><g {belgi_st}>{belgi}</g></g>')


def _rang_dogi(rang):
    return f'<path d="M-12 -2 Q-13 -10 -4 -10 Q2 -13 8 -8 Q14 -5 11 2 Q13 9 4 9 Q-3 12 -8 8 Q-14 6 -12 -2 Z" fill="{rang}" opacity="0.38"/>'


def _shakl_izi(tur, k=1.0):
    if tur == 'doira':
        return f'<circle r="{10 * k:.1f}" fill="none" stroke="{KULRANG}" stroke-width="1.8" stroke-dasharray="3 2.4" opacity="0.7"/>'
    return f'<rect x="{-9.5 * k:.1f}" y="{-9.5 * k:.1f}" width="{19 * k:.1f}" height="{19 * k:.1f}" rx="2" fill="none" stroke="{KULRANG}" stroke-width="1.8" stroke-dasharray="3 2.4" opacity="0.7"/>'


def _qoida_pufak(s, ich, style):
    return pufak(122, 40, 76, 50, dum=(-40, 48), ich=ich, style=style)


def _kochir(odam, yon, harakatlar, dam):
    """Qoʻl yoʻli: harakatlar [(a, b, P, Q)] — a da P dan oladi, b da Q ga qoʻyadi (sahna nuqtalari)."""
    t = lambda v: (v[0] + 3, v[1] - 7)
    yol = {0: dam, 100: dam}
    for a, b, P, Q in harakatlar:
        yol[a - 4], yol[a] = t(P), t(P)
        yol[b], yol[b + 3] = t(Q), (Q[0] + 3, Q[1] - 16)
        yol[b + 7] = dam
    _qol_yoli(odam, yon, dam, yol)


def _narsa_yoli(P, Q, a, b, kalit_Q=True):
    """Narsa yoʻli: a gacha P da, a..b da Q ga (biroz koʻtarilib), oxirida yana P ga (sikl)."""
    return {0: P, a: P, (a + b) / 2: ((P[0] + Q[0]) / 2, min(P[1], Q[1]) - 10), b: Q, 96: Q, 97: P, 100: P}


@sahna('a_saralash', 1)
def a_saralash_1():
    """Rang boʻyicha saralash: ona «rang boʻyicha» deydi (pufakda qizil va koʻk dogʻ). Chap laganda qizil dogʻ,
    oʻngda koʻk. Bola narsalarni birma-bir oladi: qizil doira va qizil kvadrat chapga, koʻk kvadrat va koʻk
    doira oʻngga. Ona bosh irgʻab quvonadi."""
    s = Sahna(13)
    ona, bola = _sr_odamlar(s)
    ona.qara(7, 5).kul(0, 99).gapir(2, 10, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 58: 0, 61: 5, 64: 0, 67: 5, 70: 0, 100: 0})
    bola.qara(-2, 8).kul(0, 99).qis(74)
    narsalar = [('doira', ANOR, SR_UYUM[0], SR_JOY['L1'], 10, 18, 'ch'), ('kvadrat', AQL, SR_UYUM[3], SR_JOY['R2'], 18, 26, 'ong'),
                ('kvadrat', ANOR, SR_UYUM[1], SR_JOY['L2'], 32, 40, 'ch'), ('doira', AQL, SR_UYUM[2], SR_JOY['R1'], 42, 50, 'ong')]
    nat = ''
    for tur, rang, P, Q, a, b, _ in narsalar:
        nat += f'<g {s.yur(Q, _narsa_yoli(P, Q, a, b))}>{_shakl(tur, rang)}</g>'
    _kochir(bola, 'ch', [(a, b, P, Q) for _, _, P, Q, a, b, y in narsalar if y == 'ch'], (146, 212))
    _kochir(bola, 'ong', [(a, b, P, Q) for _, _, P, Q, a, b, y in narsalar if y == 'ong'], (254, 212))
    pufak_ich = _gap(_rang_dogi(ANOR).replace('opacity="0.38"', ''), _rang_dogi(AQL).replace('opacity="0.38"', ''), oraliq=30)
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + _lagan(SR_L, SR_LY, belgi=_rang_dogi(ANOR)) + _lagan(SR_R, SR_LY, belgi=_rang_dogi(AQL))
                 + nat + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + _qoida_pufak(s, pufak_ich, s.mayin((1, 97)))
                 + chaqna(s, [(SR_L, SR_LY - 22, 0.6), (SR_R, SR_LY - 22, 0.6)], 54, 68))


@sahna('a_saralash', 2)
def a_saralash_2():
    """Qoida oʻzgaradi: narsalar rang boʻyicha saralangan. Ona «Endi shakl boʻyicha!» deydi (pufakda doira va
    kvadrat izi). Laganlardagi belgilar rang dogʻidan shakl iziga almashadi: chap — doira, oʻng — kvadrat. Bola
    qizil kvadratni koʻtaradi, koʻk doirani chapga oʻtkazadi, qizil kvadratni oʻngga qoʻyadi."""
    s = Sahna(13)
    ona, bola = _sr_odamlar(s)
    ona.qara(7, 5).kul(0, 99).gapir(6, 16, qadam=4, kalit=False).qatlam('qosh_baland', (6, 18), kalit=False)
    ona.bosh(0, {0: 0, 70: 0, 73: 5, 76: 0, 100: 0})
    bola.qara(-2, 8, yol={0: (-2, 8), 6: (-6, 0), 18: (-6, 0), 22: (-2, 8), 100: (-2, 8)}).kul(0, 99).qis(24)
    bola.qatlam('ogiz_o', (16, 24), kalit=False)
    L1, L2, R1, R2 = (SR_JOY[k] for k in ('L1', 'L2', 'R1', 'R2'))
    HAVO = (193, 222)
    # boshlanish: L1 qizil doira, L2 qizil kvadrat, R1 koʻk doira, R2 koʻk kvadrat
    qk = {0: L2, 30: L2, 35: HAVO, 52: HAVO, 58: R1, 96: R1, 97: L2, 100: L2}
    kd = {0: R1, 38: R1, 42: ((R1[0] + L2[0]) / 2, R1[1] - 12), 46: L2, 96: L2, 97: R1, 100: R1}
    nat = (f'<g transform="translate({L1[0]} {L1[1]})">{_shakl("doira", ANOR)}</g>'
           f'<g transform="translate({R2[0]} {R2[1]})">{_shakl("kvadrat", AQL)}</g>'
           f'<g {s.yur(L2, kd)}>{_shakl("doira", AQL)}</g><g {s.yur(R1, qk)}>{_shakl("kvadrat", ANOR)}</g>')
    t = lambda v: (v[0] + 3, v[1] - 7)
    ch_dam, ong_dam = (146, 212), (254, 212)
    _qol_yoli(bola, 'ch', ch_dam, {0: ch_dam, 26: ch_dam, 30: t(L2), 35: t(HAVO), 52: t(HAVO), 58: t(R1), 61: (R1[0] + 3, R1[1] - 16), 66: ch_dam, 100: ch_dam})
    _qol_yoli(bola, 'ong', ong_dam, {0: ong_dam, 34: ong_dam, 38: t(R1), 42: (t(R1)[0] - 23, t(R1)[1] - 12), 46: t(L2), 49: (L2[0] + 3, L2[1] - 16),
                                     54: ong_dam, 100: ong_dam})
    eski = s.harakat(O(0), {0: O(1), 12: O(1), 18: O(0), 96: O(0), 99: O(1), 100: O(1)}, ease='linear')
    yangi = s.harakat(O(1), {0: O(0), 12: O(0), 18: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    laganlar = (_lagan(SR_L, SR_LY) + _lagan(SR_R, SR_LY)
                + f'<g {eski}><g transform="translate({SR_L} {SR_LY})">{_rang_dogi(ANOR)}</g><g transform="translate({SR_R} {SR_LY})">{_rang_dogi(AQL)}</g></g>'
                + f'<g {yangi}><g transform="translate({SR_L} {SR_LY})">{_shakl_izi("doira", 1.3)}</g><g transform="translate({SR_R} {SR_LY})">{_shakl_izi("kvadrat", 1.3)}</g></g>')
    eski_p = _qoida_pufak(s, _gap(_rang_dogi(ANOR).replace('opacity="0.38"', ''), _rang_dogi(AQL).replace('opacity="0.38"', ''), oraliq=30),
                          s.mayin((0.5, 8), kalit=False))
    yangi_p = _qoida_pufak(s, _gap(_shakl_izi('doira', 1.2).replace('opacity="0.7"', ''), _shakl_izi('kvadrat', 1.2).replace('opacity="0.7"', ''), oraliq=30),
                           s.mayin((8, 97)))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + laganlar + nat + bola.qol_svg('ong') + bola.qol_svg('ch')
                 + eski_p + yangi_p + chaqna(s, [(162, 20, 0.7)], 8, 22) + chaqna(s, [(SR_L, SR_LY - 22, 0.6), (SR_R, SR_LY - 22, 0.6)], 64, 78))


@sahna('a_saralash', 3)
def a_saralash_3():
    """Kattaroq bola uchun uchinchi qoida — oʻlcham: ona pufagida katta va kichik doira izi. Laganlarda ham: chap —
    katta, oʻng — kichik. Opasi (kattaroq qiz) katta-kichik narsalarni oladi: rangi va shakli qanday boʻlmasin,
    kattalari chapga, kichiklari oʻngga."""
    s = Sahna(13)
    ona, bola = _sr_odamlar(s, bola_cls=_ortoq)
    ona.qara(7, 5).kul(0, 99).gapir(2, 10, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 58: 0, 61: 5, 64: 0, 67: 5, 70: 0, 100: 0})
    bola.qara(-2, 8).kul(0, 99).qis(74)
    KK, KC = 1.2, 0.6
    L1, L2, R1, R2 = (SR_JOY[k] for k in ('L1', 'L2', 'R1', 'R2'))
    L1, L2 = (L1[0] - 3, L1[1]), (L2[0] + 1, L2[1])
    narsalar = [('kvadrat', AQL, KK, SR_UYUM[0], L1, 10, 18, 'ch'), ('doira', ANOR, KC, SR_UYUM[3], R2, 18, 26, 'ong'),
                ('doira', ANOR, KK, SR_UYUM[1], L2, 32, 40, 'ch'), ('kvadrat', AQL, KC, SR_UYUM[2], R1, 42, 50, 'ong')]
    nat = ''
    for tur, rang, k, P, Q, a, b, _ in narsalar:
        nat += f'<g {s.yur(Q, _narsa_yoli(P, Q, a, b))}>{_shakl(tur, rang, k)}</g>'
    _kochir(bola, 'ch', [(a, b, P, Q) for _, _, _, P, Q, a, b, y in narsalar if y == 'ch'], (146, 212))
    _kochir(bola, 'ong', [(a, b, P, Q) for _, _, _, P, Q, a, b, y in narsalar if y == 'ong'], (254, 212))
    katta, kichik = _shakl_izi('doira', 1.25), _shakl_izi('doira', 0.55)
    pufak_ich = _gap(katta.replace('opacity="0.7"', ''), kichik.replace('opacity="0.7"', ''), oraliq=30)
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + _lagan(SR_L, SR_LY, belgi=katta) + _lagan(SR_R, SR_LY, belgi=kichik)
                 + nat + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + _qoida_pufak(s, pufak_ich, s.mayin((1, 97)))
                 + chaqna(s, [(SR_L, SR_LY - 22, 0.6), (SR_R, SR_LY - 22, 0.6)], 54, 68))


# ---------------- q_qizil_yashil ----------------
# Holat doim rang + shakl bilan: yashil doira (yur), sariq uchburchak (sekin), qizil kvadrat (toʻxta).

from ..asos import _T as _TOKEN
from .y24_36 import _ot

SV = {k: v['rang'] for k, v in _TOKEN['svetofor'].items()}


def _sv_belgi(tur, k=1.0):
    """Svetofor belgisi: 'yashil' — doira, 'sariq' — uchburchak, 'qizil' — kvadrat (rangi va shakli bilan)."""
    r = SV[tur]
    if tur == 'yashil':
        ich = f'<circle r="11" fill="{r}" stroke="{SIYOH}" stroke-width="2.2"/>'
    elif tur == 'sariq':
        ich = f'<path d="M0 -12 L12 9 H-12 Z" fill="{r}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
    else:
        ich = f'<rect x="-10" y="-10" width="20" height="20" rx="2.5" fill="{r}" stroke="{SIYOH}" stroke-width="2.2"/>'
    return f'<g transform="scale({k})">{ich}</g>'


SV_YUGUR_Q = ((-24, -84), (24, -66), (-22, -66), (26, -84))
SV_QOT_Q = ((-52, -100), (52, -100))
SV_SEKIN_Q = ((-34, -62), (34, -62))


def _sv_bola(s, bola, bolaklar, kalit_x):
    """bolaklar: [(tur, a, b, x0, x1)] — tur: 'yugur', 'sekin' (yurish) yoki 'qot' (x0 da qotadi).
    Oyoqlar _yur_yol bilan, qoʻllar holatga qarab. Tashqi siljish uslubini qaytaradi."""
    yurish = [(a, b, x0, x1) for tur, a, b, x0, x1 in bolaklar if tur != 'qot']
    tashqi = _yur_yol(s, bola, yurish, kalit=(kalit_x, 0), qadam_px=20)
    ch, ong = {}, {}
    for tur, a, b, x0, x1 in bolaklar:
        if tur == 'yugur':
            q = max(2, round(abs(x1 - x0) / 20))
            d = (b - a) / q
            for i in range(q + 1):
                c, o = (SV_YUGUR_Q[0], SV_YUGUR_Q[1]) if i % 2 == 0 else (SV_YUGUR_Q[2], SV_YUGUR_Q[3])
                ch[round(a + d * i, 2)], ong[round(a + d * i, 2)] = c, o
        else:
            c, o = SV_QOT_Q if tur == 'qot' else SV_SEKIN_Q
            ch[a + 1.5], ong[a + 1.5], ch[b - 1.5], ong[b - 1.5] = c, o, c, o
    ch[0], ong[0] = ch[min(ch)], ong[min(ong)]
    ch[100], ong[100] = ch[0], ong[0]
    return tashqi, ch, ong


def _sv_maydon():
    maysa = ''.join(_ot(x, YER + 2, k) for x, k in ((14, 0.9), (104, 0.8), (176, 1.0), (226, 0.8), (318, 0.9)))
    return _quyosh(36, 40, 13) + maysa


SV_OX = 276


def _sv_ona(s, signallar, kalit_tur):
    """Ona (tik) bola tomonga qaraydi; signallar: [(a, b, tur)] — pufakda shu belgi, qoʻli bilan ishora:
    yashil — qoʻl oldinga silkinadi, sariq — kaft pastga sekin bosiladi, qizil — kaft oldinga «toʻxta»."""
    ona = Ona(s, SV_OX, k=0.9, holat='tik').qara(-7, 2).kul(0, 99)
    ora = []
    yol = {0: 'dam', 100: 'dam'}
    for a, b, tur in signallar:
        ora.append((a, a + 6))
        if tur == 'yashil':
            yol.update({a + 1: (-62, -96), a + 4: (-50, -78), a + 7: (-62, -96), a + 10: (-50, -78), a + 13: (-62, -96), b - 3: (-60, -92)})
        elif tur == 'sariq':
            yol.update({a + 1: (-58, -84), a + 6: (-58, -72), a + 11: (-58, -84), a + 16: (-58, -72), b - 3: (-58, -80)})
        else:
            yol.update({a + 1: (-80, -104), b - 3: (-80, -104)})
        yol[b] = yol[b - 3]
    kalit = {'yashil': (-60, -92), 'sariq': (-58, -80), 'qizil': (-80, -104)}[kalit_tur]
    ona.qol('ch', kalit, dict(sorted(yol.items())))
    ona.qatlam('ogiz_ochiq', *ora, kalit=False)
    qizil = [(a + 1, b - 1) for a, b, tur in signallar if tur == 'qizil']
    kaft = ona.kaftda('ch', f'<g {s.korin(*qizil, kalit=(kalit_tur == "qizil"))}>{_barmoqlar(5, 1.05)}</g>', siljish=(0, -6)) if qizil else ''
    puf = kaft + ''.join(pufak(SV_OX - 50, 50, 50, 46, dum=(26, 42), ich=_sv_belgi(tur), style=s.korin((a, b), kalit=(tur == kalit_tur)))
                  for a, b, tur in signallar)
    return ona, puf


@sahna('q_qizil_yashil', 1)
def q_qizil_yashil_1():
    """«Yashil!» — ona pufagida yashil doira, qoʻli bilan «kel» deydi: bola yuguradi. «Qizil!» — qizil kvadrat,
    ona kafti bilan «toʻxta» koʻrsatadi: bola qoʻllarini yoyib qotib qoladi. Yana yashil — yuguradi, yana qizil —
    qotadi."""
    s = Sahna(12)
    ona, puf = _sv_ona(s, [(0.5, 34, 'yashil'), (34, 58, 'qizil'), (58, 82, 'yashil'), (82, 97, 'qizil')], 'qizil')
    BX = 44
    bolak = [('yugur', 4, 34, 0, 76), ('qot', 35, 60, 76, 76), ('yugur', 60, 82, 76, 128), ('qot', 83, 99, 128, 128)]
    bola = _bola(s, BX).qara(6, 0).kul(0, 34, 58, 82, kalit=False).qatlam('ogiz_ochiq', (4, 34), (60, 82), kalit=False).qis(46, 90)
    tashqi, ch, ong = _sv_bola(s, bola, bolak, 76)
    bola.qol('ch', SV_QOT_Q[0], ch).qol('ong', SV_QOT_Q[1], ong)
    qaytish = s.harakat(O(1), {0: O(0), 2: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    tezlik = _tezlik(BX - 26, YER - 70, s.korin((4, 34), (60, 82), kalit=False))
    return s.svg(_sv_maydon() + soya(SV_OX, 40) + ona.chiz() + f'<g {qaytish}><g {tashqi}>{tezlik}{soya(BX, 24)}{bola.chiz()}</g></g>' + puf)


@sahna('q_qizil_yashil', 2)
def q_qizil_yashil_2():
    """«Sariq!» — sekin yuring: yashil doirada bola yuguradi, sariq uchburchakda qoʻllarini yoyib, kichik
    qadamlar bilan sekin yuradi (ona kafti bilan pastga «sekin» ishorasini qiladi), qizil kvadratda qotadi."""
    s = Sahna(13)
    ona, puf = _sv_ona(s, [(0.5, 28, 'yashil'), (28, 64, 'sariq'), (64, 97, 'qizil')], 'sariq')
    BX = 40
    bolak = [('yugur', 4, 28, 0, 62), ('sekin', 30, 62, 62, 98), ('qot', 65, 99, 98, 98)]
    bola = _bola(s, BX).qara(6, 2).kul(0, 28, kalit=False).qatlam('ogiz_ochiq', (4, 28), kalit=False).qis(50, 80)
    tashqi, ch, ong = _sv_bola(s, bola, bolak, 80)
    bola.qol('ch', SV_SEKIN_Q[0], ch).qol('ong', SV_SEKIN_Q[1], ong)
    qaytish = s.harakat(O(1), {0: O(0), 2: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    tezlik = _tezlik(BX - 26, YER - 70, s.korin((4, 28), kalit=False))
    return s.svg(_sv_maydon() + soya(SV_OX, 40) + ona.chiz() + f'<g {qaytish}><g {tashqi}>{tezlik}{soya(BX, 24)}{bola.chiz()}</g></g>' + puf)


@sahna('q_qizil_yashil', 3)
def q_qizil_yashil_3():
    """Ranglar oʻrniga qoʻl belgilari: ona avval barmogʻini labiga qoʻyadi (soʻzsiz). Keyin faqat qoʻl bilan:
    «kel» silkishi — bola yuguradi; kaft oldinga — qotadi; kaft pastga sekin — sekin yuradi; yana kaft — qotadi.
    Pufak yoʻq: rang aytilmaydi."""
    s = Sahna(13)
    ona = Ona(s, SV_OX, k=0.9, holat='tik').qara(-7, 2).kul(0, 99)
    lab = ona.yuz_nuqta('ogiz')
    lab = (lab[0] - 4, lab[1] + 10)
    toxta = (-80, -104)
    yol = {0: lab, 9: lab, 12: (-62, -96), 15: (-50, -78), 18: (-62, -96), 21: (-50, -78), 24: (-62, -96), 27: (-50, -78), 30: (-62, -96),
           36: toxta, 58: toxta, 62: (-58, -84), 67: (-58, -72), 72: (-58, -84), 77: (-58, -72), 82: (-58, -80), 88: toxta, 97: toxta, 100: lab}
    ona.qol('ch', toxta, yol)
    kaft = ona.kaftda('ch', f'<g {s.korin((37, 59), (89, 99.5))}>{_barmoqlar(5, 1.05)}</g>', siljish=(0, -6))
    shh = ona.kaftda('ch', f'<g {s.korin((0.5, 10), kalit=False)}>{_barmoqlar(1, 1.05)}</g>', siljish=(0, -6))
    BX = 40
    bolak = [('yugur', 12, 34, 0, 62), ('qot', 36, 60, 62, 62), ('sekin', 62, 86, 62, 94), ('qot', 88, 99, 94, 94)]
    bola = _bola(s, BX).qara(6, 0).kul(0, 34, kalit=False).qatlam('ogiz_ochiq', (12, 34), kalit=False).qis(48, 70)
    tashqi, ch, ong = _sv_bola(s, bola, bolak, 62)
    ch[0], ong[0], ch[100], ong[100] = SV_QOT_Q[0], SV_QOT_Q[1], SV_QOT_Q[0], SV_QOT_Q[1]
    ch[11], ong[11] = SV_YUGUR_Q[0], SV_YUGUR_Q[1]
    bola.qol('ch', SV_QOT_Q[0], ch).qol('ong', SV_QOT_Q[1], ong)
    qaytish = s.harakat(O(1), {0: O(0), 2: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    tezlik = _tezlik(BX - 26, YER - 70, s.korin((12, 34), kalit=False))
    px, py = ona.sahnaga(*toxta)
    harakat_iz = (f'<g {s.korin((37, 59), (89, 99.5))}>'
                  + ''.join(f'<path d="M{px - 16 + d:.1f} {py - 20:.1f} q-6 10 0 20" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round" opacity="0.45"/>'
                            for d in (0, -7)) + '</g>')
    return s.svg(_sv_maydon() + soya(SV_OX, 40) + ona.chiz() + kaft + shh + harakat_iz
                 + f'<g {qaytish}><g {tashqi}>{tezlik}{soya(BX, 24)}{bola.chiz()}</g></g>')


# ---------------- q_qayta_hikoya ----------------
# Tinch kechki uy (chiroq yoniq). Voqea pufaklarda kichik lavhalarda: yugurdi, yiqildi, ogʻridi, tuzaldi.

QH_OX, QH_BX = 92, 204


def _lavha(ich, w=36, h=36, bosh=False, style=''):
    """Pufak ichidagi kichik lavha (ramka). bosh=True: boʻsh joy — punktir ramka."""
    chiziq = 'stroke-dasharray="4 3"' if bosh else ''
    return (f'<g {style}><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" {chiziq}/>'
            f'{ich}</g>')


def _mini_odamcha(kul=True, xafa=False):
    """Lavha uchun soddalashtirilgan kichkina bola (oʻngga yuguryapti): (0, 0) — tanasi oʻrtasi."""
    q = lambda d, rang, w: (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="{w + 2.4}" stroke-linecap="round" stroke-linejoin="round"/>'
                            f'<path d="{d}" fill="none" stroke="{rang}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    ogiz = 'M-0.6 -10.4 Q2 -12.6 4.6 -10.4' if xafa else ('M-0.4 -11.6 Q2 -8.8 4.4 -11.6' if kul else 'M0 -10.6 H4')
    return (q('M-1 5 L-6 10 L-9 13', TERI, 3) + q('M1 5 L6 9 L6 14', TERI, 3)
            + q('M-3 -4 L-8 0', TERI, 2.8) + q('M3 -4 L8 -8', TERI, 2.8)
            + f'<rect x="-4.6" y="1.4" width="9.2" height="5" rx="2" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.3"/>'
            + f'<rect x="-5" y="-7" width="10" height="10" rx="3.4" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.4"/>'
            + f'<circle cx="2" cy="-14" r="6.4" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.4"/>'
            + f'<path d="M-4.4 -14.6 Q-4.6 -21 2 -21 Q8.6 -21 8.4 -14.6 Q6 -17.6 2 -17.2 Q-2 -17.6 -4.4 -14.6 Z" fill="{SIYOH}"/>'
            + f'<circle cx="0.4" cy="-13.6" r="0.9" fill="{SIYOH}"/><circle cx="4.4" cy="-13.6" r="0.9" fill="{SIYOH}"/>'
            + f'<path d="{ogiz}" fill="none" stroke="{SIYOH}" stroke-width="1.1" stroke-linecap="round"/>')


def _mini_bola(s, poza='yugur', kul=False):
    """Lavha uchun: 'yugur' — yugurayotgan bola, 'yiqil' — yerga yiqilgan (tizzasida uchqun)."""
    yer = f'<path d="M-16 15 H16" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round" opacity="0.4"/>'
    if poza == 'yugur':
        return (f'<g transform="translate(1 1)">{_mini_odamcha(kul=kul)}</g>' + yer
                + f'<path d="M-14 -6 h-3 M-13 -1 h-4" stroke="{SIYOH}" stroke-width="1.3" stroke-linecap="round" opacity="0.45"/>')
    return (f'<g transform="translate(0 7) rotate(-84)">{_mini_odamcha(xafa=True)}</g>' + yer + uchqun(9, 2, 0.4))


def _ogridi_yuz(k=1.0):
    """His-tuygʻu: ogʻrigan, xafa yuz va koʻz yoshi."""
    return _xafa_yuz(k) + _tomchilar([(-6 * k, 5 * k)], 1.1 * k)


def _plastir_tizza(k=1.0):
    """Bukilgan oyoq (yon koʻrinish), tizzasida plastir — tuzalgan."""
    d = 'M-14 -3 H1 L5 12 H11'
    return (f'<g transform="scale({k})"><path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="9.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{TERI}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-14 -3 H-6" stroke="{AQL}" stroke-width="7" stroke-linecap="butt"/>'
            f'<g transform="translate(1.5 -1) rotate(-38)"><rect x="-6.5" y="-3.4" width="13" height="6.8" rx="2" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.3"/>'
            f'<circle cx="-1.8" cy="0" r="0.8" fill="{SIYOH}"/><circle cx="1.8" cy="0" r="0.8" fill="{SIYOH}"/></g></g>')


def _chiroq(x=304):
    """Kechki chiroq (yerda turadi), atrofida mayin yorugʻlik."""
    return (f'<circle cx="{x}" cy="{YER - 112}" r="40" fill="{QUYOSH_OCH}" opacity="0.7"/>'
            f'<path d="M{x} {YER} V{YER - 100}" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M{x} {YER} V{YER - 100}" stroke="{TANA}" stroke-width="2" stroke-linecap="round"/>'
            f'<ellipse cx="{x}" cy="{YER - 1}" rx="13" ry="3.4" fill="{TANA}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M{x - 16} {YER - 100} L{x - 9} {YER - 126} H{x + 9} L{x + 16} {YER - 100} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>')


def _qh_xona(oy=False):
    nat = _chiroq() + f'<ellipse cx="150" cy="{YER + 4}" rx="150" ry="11" fill="{QALB_FON}" stroke="{SIYOH}" stroke-width="2"/>'
    if oy:
        nat = (f'<rect x="262" y="22" width="50" height="50" rx="5" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
               f'<path d="M296 34 A10 10 0 1 0 300 54 A8 8 0 1 1 296 34 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.6"/>'
               + uchqun(276, 36, 0.4) + uchqun(282, 60, 0.32)) + nat
    return nat


def _qh_odamlar(s):
    ona = Ona(s, QH_OX, k=1.0).qara(5, 3).kul(0, 99)
    bola = _bola(s, QH_BX).qara(-5, 1)
    # ona oʻng qoʻli bilan bolaning yelkasini quchadi
    yelka = bola.sahnaga(*bola.yelka('ch'))
    ona.qol('ong', _koz_ostida(ona, 'ong', (yelka[0] - 2, yelka[1] + 4)), tomon='past')
    return ona, bola


@sahna('q_qayta_hikoya', 1)
def q_qayta_hikoya_1():
    """Tinch kechki vaqt (derazada oy, chiroq yoniq): ona bolani yoniga olib, «Bugun yiqilganingni eslaymizmi?»
    deb soʻraydi — pufakda yiqilgan bola va soʻroq. Bola oʻylab, bosh irgʻaydi."""
    s = Sahna(10)
    ona, bola = _qh_odamlar(s)
    ona.gapir(8, 24, qadam=5, kalit=False)
    bola.qara(-5, 1, yol={0: (-5, 1), 26: (-5, 1), 30: (-2, -6), 44: (-2, -6), 48: (-5, 1), 100: (-5, 1)}).kul(50, 99, kalit=False).qis(14)
    bola.bosh(0, {0: 0, 48: 0, 52: 6, 56: 0, 60: 6, 64: 0, 100: 0})
    ich = _gap(_lavha(_mini_bola(s, 'yiqil')), _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=34)
    return s.svg(_qh_xona(oy=True) + ona.chiz() + bola.chiz()
                 + pufak(110, 54, 84, 56, dum=(-22, 50), ich=ich, style=s.mayin((6, 97))))


@sahna('q_qayta_hikoya', 2)
def q_qayta_hikoya_2():
    """Bola oʻzi aytadi: pufagida lavhalar birin-ketin — yugurdi, yiqildi, keyin boʻsh joy (soʻroq). Ona boʻsh
    joyni toʻldiradi va his-tuygʻuni nomlaydi: pufagida ogʻrigan, xafa yuz; xuddi shu yuz bolaning boʻsh
    lavhasiga tushadi. Bola «ha» deb bosh irgʻaydi."""
    s = Sahna(13)
    ona, bola = _qh_odamlar(s)
    ona.gapir(38, 52, qadam=5, kalit=False)
    bola.gapir(6, 30, qadam=5, kalit=False).qis(34)
    bola.bosh(0, {0: 0, 58: 0, 62: 6, 66: 0, 70: 6, 74: 0, 100: 0})
    bosh = _lavha(_sorov_belgi(0, 0, 0.9, KUBIK), bosh=True, style=s.harakat(O(0), {0: O(1), 44: O(1), 45: O(0), 100: O(0)}, ease='step-end'))
    toldi = f'<g {s.pop(44, 97)}>{_lavha(_ogridi_yuz(1.05))}</g>'
    ich = _gap(f'<g {s.pop(6, 97)}>{_lavha(_mini_bola(s, "yugur"))}</g>', f'<g {s.pop(16, 97)}>{_lavha(_mini_bola(s, "yiqil"))}</g>',
               f'<g {s.pop(26, 97)}>{bosh}{toldi}</g>', oraliq=40)
    return s.svg(_qh_xona() + ona.chiz() + bola.chiz()
                 + pufak(232, 48, 136, 52, dum=(-26, 52), ich=ich, style=s.mayin((4, 97)))
                 + pufak(70, 56, 52, 50, dum=(4, 46), ich=_ogridi_yuz(1.2), style=s.mayin((38, 97)))
                 + nuqtali(96, 52, 152, 50, strelka='bir', style=s.mayin((42, 97))))


@sahna('q_qayta_hikoya', 3)
def q_qayta_hikoya_3():
    """Yaxshi yakun: ona «Keyin tizzang tuzaldi va yana oʻynading» deydi — pufagida tizzadagi plastir, soʻng
    yana quvonib yugurayotgan bola. Bola jilmayib onasiga suyanadi, yurakchalar."""
    s = Sahna(11)
    ona, bola = _qh_odamlar(s)
    ona.gapir(6, 34, qadam=5, kalit=False)
    bola.kul(30, 99).qis(16).qatlam('ogiz_ochiq', (32, 44), kalit=False)
    suyan = s.bur(-6, {0: 0, 40: 0, 48: -6, 92: -6, 98: 0, 100: 0}, nuqta=(QH_BX, YER))
    ich = _gap(f'<g {s.pop(6, 97)}>{_lavha(_plastir_tizza(1.05))}</g>',
               f'<g {s.mayin((14, 97))}>{_strelka("M-7 0 H6", (7, 0), 0)}</g>',
               f'<g {s.pop(20, 97)}>{_lavha(_mini_bola(s, "yugur", kul=True))}</g>', oraliq=30)
    return s.svg(_qh_xona() + ona.chiz() + f'<g {suyan}>{bola.chiz()}</g>'
                 + pufak(110, 50, 112, 56, dum=(-22, 54), ich=ich, style=s.mayin((4, 97)))
                 + yurak(150, 120, 1.0, s.suz(52, 76, dy=-18, kalit=False)) + yurak(176, 104, 0.8, s.suz(62, 86, dy=-18, kalit=True)))


# ---------------- j_rolli_reja ----------------
# Doʻkon oʻyini: reja (bola chizadi: ona — xaridor, savat bilan; bola — sotuvchi, peshtaxta ortida), oʻyin va
# rollarni almashish (sotuvchi kepkasi onaga oʻtadi), oxirida rejani birga tekshirish.

RR_BX = 224                                    # yaqin kadr: bola
RR_Q = (124, 194, 88, 52)                      # reja qogʻozi: x, y, eni, boʻyi (taxtachada, stol ustida)
RR_RANG = AQL                                  # bolaning mum qalami


def _tor(nuqtalar, yopiq=False, qadam=4.0):
    """Siniq chiziqni zichlaydi: Catmull-Rom burchaklarni yumaloqlamasin (qoʻl bilan chizilgan toʻgʻri chiziqlar)."""
    P = list(nuqtalar) + ([nuqtalar[0]] if yopiq else [])
    nat = []
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        m = max(1, int(math.hypot(x2 - x1, y2 - y1) / qadam))
        nat += [(x1 + (x2 - x1) * i / m, y1 + (y2 - y1) * i / m) for i in range(m)]
    nat.append(P[-1])
    return nat


def _reja_chizgilar():
    """Bolaning reja rasmi (sahna koordinatasida): chapda ona (uchburchak koʻylak) savat bilan — xaridor;
    oʻngda bola (boshida kepka) peshtaxta yonida, peshtaxtada ikki olma — sotuvchi. [(nuqtalar, yopiq)]."""
    return [
        (_doira_nuqtalar(138, 207, 5.5), True),                                     # ona: bosh
        (_tor([(138, 213), (130, 235), (146, 235)], yopiq=True), False),            # koʻylak
        (_tor([(134, 241), (134, 235.5), (142, 235.5), (142, 241)]), False),        # oyoqlar
        (_tor([(143, 221), (151, 225)]), False),                                    # qoʻl
        ([(149, 225), (151, 231), (157, 234), (163, 231), (165, 225)], True),       # savat
        ([(151, 225), (153, 218.5), (157, 216.5), (161, 218.5), (163, 225)], False),  # savat dastasi
        (_doira_nuqtalar(178, 211, 5), True),                                       # bola: bosh
        ([(172.5, 209), (174, 204.5), (178, 203), (182, 204.5), (183.5, 208.5), (189, 209.5)], False),  # kepka
        (_tor([(178, 216), (178, 228.5), (173.5, 240)]), False),                    # tana, oyoq
        (_tor([(178, 228.5), (182.5, 240)]), False),                                # oyoq
        (_tor([(178, 221), (186, 225)]), False),                                    # qoʻl
        (_tor([(186, 226), (207, 226), (207, 242), (186, 242)], yopiq=True), False),  # peshtaxta
        (_doira_nuqtalar(192, 222.4, 3.3, n=6), True),                              # olmalar
        (_doira_nuqtalar(201, 222.4, 3.3, n=6), True),
    ]


def _reja_taxta():
    """Taxtacha (qisqichli) va oq qogʻoz: stol ustida tik suyab qoʻyilgan."""
    x, y, w, h = RR_Q
    return (f'<rect x="{x - 7}" y="{y - 9}" width="{w + 14}" height="{QC_STOL - y + 9}" rx="5" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{x + w / 2 - 13}" y="{y - 13}" width="26" height="10" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>')


def _reja_rasm(s, a=None, b=None):
    """Reja rasmi. a..b berilsa — shu oraliqda chiziladi (qaytaradi: svg, vaqtlar); aks holda tayyor rasm."""
    ch = _reja_chizgilar()
    if a is None:
        return ''.join(_chizish(s, p, 0, 0.5, rang=RR_RANG, eni=2.6, yopiq=y)[0] for p, y in ch), []
    svg, vaqtlar = '', []
    for (pts, y), (t0, t1) in zip(ch, _chizgi_vaqti(ch, a, b)):
        g, v = _chizish(s, pts, t0, t1, rang=RR_RANG, eni=2.6, yopiq=y)
        svg += g
        vaqtlar.append(v)
    return svg, vaqtlar


def _chizgi_vaqti(ch, a, b, tanaf=9):
    """Chizgʻilar vaqti: qalam har birini uzunligiga, oraliqni esa masofasiga qarab bosib oʻtadi (qoʻl bir
    chizgʻidan ikkinchisiga sakramaydi). ch: [(nuqtalar, yopiqmi)]. Qaytaradi: [(boshi, oxiri)]."""
    uz = [sum(math.dist(p, q) for p, q in zip(pts, pts[1:] + ([pts[0]] if y else []))) for pts, y in ch]
    oxir = [pts[0] if y else pts[-1] for pts, y in ch]
    ora = [tanaf + 0.8 * math.dist(p, pts[0]) for p, (pts, _) in zip(oxir, ch[1:])] + [0]
    birlik = (b - a) / (sum(uz) + sum(ora))
    nat, t = [], a
    for L, o in zip(uz, ora):
        nat.append((round(t, 2), round(t + L * birlik, 2)))
        t += (L + o) * birlik
    return nat


def _qalam_orasi(vaqtlar):
    """Chizgʻilar orasida qalam koʻtarilib-tushadigan vaqtlar: [(boshlanishdan oldin, tugagandan keyin)]."""
    nat = []
    for i, v in enumerate(vaqtlar):
        old = v[0][0] - vaqtlar[i - 1][-1][0] if i else 2.5
        key = vaqtlar[i + 1][0][0] - v[-1][0] if i + 1 < len(vaqtlar) else 2.5
        nat.append((v[0][0] - old * 0.2, v[-1][0] + key * 0.2))
    return nat


def _siyrak(vaqtlar, oraliq=0.7):
    """Qalam yoʻli kadrlarini siyraklashtiradi (fayl hajmi uchun): kamida `oraliq` foiz, oxirgisi doim qoladi."""
    nat = [vaqtlar[0]]
    for t_, p in vaqtlar[1:-1]:
        if t_ - nat[-1][0] >= oraliq:
            nat.append((t_, p))
    return nat + [vaqtlar[-1]]


def _dokon_belgi(k=1.0):
    """Pufak uchun: doʻkon — yoʻl-yoʻl soyabon, ustunlar, peshtaxtada olmalar."""
    yol = ''.join(f'<rect x="{-15 + i * 7.5}" y="-15" width="7.5" height="9" fill="{ANOR if i % 2 == 0 else OQ}"/>' for i in range(4))
    return (f'<g transform="scale({k})">'
            f'<path d="M-12 -6 V6 M12 -6 V6" stroke="{SIYOH}" stroke-width="2"/>{yol}'
            f'<path d="M-15 -15 H15 V-6 Q11.25 -2 7.5 -6 Q3.75 -2 0 -6 Q-3.75 -2 -7.5 -6 Q-11.25 -2 -15 -6 Z" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle cx="-5" cy="3" r="3.4" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.4"/><circle cx="3" cy="3" r="3.4" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.4"/>'
            f'<rect x="-15" y="6" width="30" height="9" rx="1.5" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8"/></g>')


def _rr_odamlar(s):
    ona, bola = _qc_odamlar(s, BX=RR_BX)
    x, y, w, h = RR_Q
    ona.qol('ong', _koz_ostida(ona, 'ong', (x - 4, y + 34)), tomon='past')           # taxtachani ushlab turadi
    return ona, bola


@sahna('j_rolli_reja', 1)
def j_rolli_reja_1():
    """Oʻyindan oldin reja: ona «Doʻkon oʻynaymiz. Kim kim boʻladi?» deb soʻraydi (pufakda doʻkon va soʻroq).
    Bola aytib turib, taxtachadagi qogʻozga chizadi: ona — savat bilan xaridor, oʻzi — kepkali sotuvchi,
    peshtaxtada olmalar. Ona jilmayib bosh irgʻaydi."""
    s = Sahna(14)
    ona, bola = _rr_odamlar(s)
    A, B = 24, 88
    rasm, vaqtlar = _reja_rasm(s, A, B)
    MK = 1.5
    uch = (-16 * MK, -6 * MK)
    dam = bola.sahnaga(-7, -101)                       # mum qalamli qoʻl iyagida: oʻylaydi / tayyor
    yol = {0: dam, A - 6: dam}
    for v, (oldin, keyin) in zip(vaqtlar, _qalam_orasi(vaqtlar)):
        p0, p1 = v[0][1], v[-1][1]
        yol[oldin] = (p0[0] - uch[0] + 2, p0[1] - uch[1] - 5)
        yol.update({t_: (p[0] - uch[0], p[1] - uch[1]) for t_, p in _siyrak(v)})
        yol[keyin] = (p1[0] - uch[0] + 2, p1[1] - uch[1] - 5)
    yol[B + 4], yol[100] = dam, dam
    yol = {round(t_, 2): p for t_, p in sorted(yol.items())}
    _qol_yoli(bola, 'ch', dam, yol, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (272, 250)))
    bola.qara(-8, 6, yol={0: (-7, -3), A - 4: (-7, -3), A: (-8, 6), 100: (-8, 6)}).kul(B + 2, 99, kalit=True).qis(12, 60)
    bola.gapir(A + 4, A + 22, qadam=5, kalit=False).gapir(A + 34, A + 50, qadam=5, kalit=False)
    ona.qara(10, 5, yol={0: (6, -2), A: (10, 5), 100: (10, 5)}).kul(0, 99).gapir(3, 16, qadam=4, kalit=False).qis(40)
    ona.bosh(0, {0: 0, B: 0, B + 2.5: 5, B + 5: 0, B + 7.5: 5, B + 10: 0, 100: 0})
    mum = bola.kaftda('ch', f'<g transform="scale({MK})">{_mum(RR_RANG, uch=(-16, -6))}</g>')
    ochir = s.harakat(O(1), {0: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    ich = _gap(_dokon_belgi(1.0), _sorov_belgi(0, 0, 0.9, KUBIK), oraliq=36)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + bola.qol_svg('ong')
                 + _reja_taxta() + f'<g {ochir}>{rasm}</g>' + ona.qol_svg('ong') + mum + bola.qol_svg('ch')
                 + pufak(150, 42, 84, 50, dum=(-50, 44), ich=ich, style=s.mayin((2, 97))))


def _belgi_tasdiq(k=1.0):
    """Rejadagi band bajarildi: yashil doirada oq belgi (shakl va rang)."""
    return (f'<g transform="scale({k})"><circle r="8" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-3.8 0.2 L-1 3.2 L4 -3" fill="none" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


def _reja_mini(k=1.0):
    """Pufak uchun: kichik reja qogʻozi (taxtacha) — ichida ikki odamcha."""
    return (f'<g transform="scale({k})"><rect x="-13" y="-14" width="26" height="30" rx="3" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<rect x="-10" y="-9" width="20" height="22" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4"/>'
            f'<rect x="-5" y="-17" width="10" height="5" rx="1.5" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="1.4"/>'
            + ''.join(f'<circle cx="{x}" cy="-2" r="2.4" fill="none" stroke="{RR_RANG}" stroke-width="1.5"/>'
                      f'<path d="M{x} 0.5 V7 M{x - 3} 3 H{x + 3}" stroke="{RR_RANG}" stroke-width="1.5" stroke-linecap="round"/>' for x in (-4.5, 4.5))
            + '</g>')


# --- 2-qadam: doʻkon oʻyini ---

RR_OX, RR_BX2 = 92, 224                         # ona (tizzada) va bola (tik) — peshtaxta ikki yonida
RR_P0, RR_P1, RR_PY = 136, 204, 206             # peshtaxta: chap, oʻng, ust
RR_OLMA = {'L': 166, 'M': 178, 'R': 190}        # peshtaxtadagi olmalar (x)
RR_SAVAT = (148, RR_PY)                         # xaridor savati peshtaxtada
RR_TANGA = (198, RR_PY - 2)                     # sotuvchi tangani shu yerga qoʻyadi
RR_OR = 6                                       # olma radiusi


def _tanga(k=1.0):
    return (f'<g transform="scale({k})"><circle r="5.2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<circle r="2.6" fill="none" stroke="{SIYOH}" stroke-width="1" opacity="0.5"/></g>')


def _kepka(k=1.0):
    """Sotuvchi kepkasi: (0, 0) — gumbaz asosining oʻrtasi, soyabogʻi oʻngga."""
    return (f'<g transform="scale({k})">'
            f'<path d="M16 -2 Q30 -3 36 2 Q28 5 16 3 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-22 1 Q-23 -16 0 -18 Q23 -16 22 1 Q0 -3 -22 1 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-21 -3 Q0 -7 21 -3" fill="none" stroke="{OQ}" stroke-width="2.6"/>'
            f'<circle cx="0" cy="-18" r="2.6" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.6"/></g>')


def _kepka_joyi(odam, yb):
    """Kepka asosi (sahnada) va masshtabi: yb — boshning (kattalashtirilmagan) koordinatasidagi balandlik."""
    return odam.sahnaga(*odam._bosh_nuqta(odam.YUZ[0], yb)), odam.k * odam.BOSH_K


def _soyabon(x0, x1, y0, y1, ustunlar):
    """Doʻkon soyaboni: yoʻl-yoʻl, pastki cheti toʻlqinli; ustunlar peshtaxtadan koʻtariladi."""
    n_ = 6
    w = (x1 - x0) / n_
    ust = ''.join(f'<path d="M{x} {RR_PY} V{y1}" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
                  f'<path d="M{x} {RR_PY} V{y1}" stroke="{TANA}" stroke-width="2"/>' for x in ustunlar)
    tolqin = ''.join(f' Q{x0 + w * (i + 0.5):.1f} {y1 + 7} {x0 + w * (i + 1):.1f} {y1}' for i in reversed(range(n_)))
    tolqin = f'M{x1} {y0} L{x1} {y1}' + ''.join(f' Q{x1 - w * (i + 0.5):.1f} {y1 + 7} {x1 - w * (i + 1):.1f} {y1}' for i in range(n_)) + f' L{x0} {y0} Z'
    yol = ''.join(f'<rect x="{x0 + i * w:.1f}" y="{y0}" width="{w:.1f}" height="{y1 - y0 + 7}" fill="{ANOR if i % 2 == 0 else OQ}"/>' for i in range(n_))
    return (ust + f'<clipPath id="soyabon"><path d="{tolqin}"/></clipPath><g clip-path="url(#soyabon)">{yol}</g>'
            f'<path d="{tolqin}" fill="none" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>')


def _peshtaxta():
    x0, x1, y = RR_P0, RR_P1, RR_PY
    return (f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{YER - y}" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x0 - 5}" y="{y - 2}" width="{x1 - x0 + 10}" height="9" rx="3" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{x0 + 8} {y + 22} H{x1 - 8} M{x0 + 8} {y + 38} H{x1 - 8}" stroke="{SIYOH}" stroke-width="1.6" opacity="0.3"/>')


def _almash_belgi(k=1.0):
    """Rollarni almashish: ikki qarama-qarshi strelka (yuqorisi oʻngga, pastkisi chapga)."""
    return (f'<g transform="scale({k})"><circle r="17" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            + _strelka('M-9 -4 Q0 -12 9 -4', (9.5, -3.5), 40) + _strelka('M9 4 Q0 12 -9 4', (-9.5, 3.5), 220) + '</g>')


@sahna('j_rolli_reja', 2)
def j_rolli_reja_2():
    """Reja boʻyicha oʻynash: peshtaxta ustida yoʻl-yoʻl soyabon (doʻkon). Bola — sotuvchi (qizil kepkada):
    peshtaxtadan olma olib onaga uzatadi, ona tanga beradi va olmani savatiga soladi. Keyin rollar almashadi
    (almashish belgisi): kepka boladan onaning boshiga oʻtadi. Endi ona sotadi — olma uzatadi, bola tanga beradi."""
    s = Sahna(15)
    ona = Ona(s, RR_OX, k=1.0)
    bola = _bola(s, RR_BX2)
    r_o, r_b = (112, 238), (210, 202)                     # dam: ona qoʻli tizzasida, bola qoʻli peshtaxta chetida
    sv_x, sv_y = RR_SAVAT
    olma_ush = lambda x: (x, RR_PY - RR_OR - 1)          # olmani ushlash nuqtasi
    M_O, M_B = (160, 186), (174, 186)                     # A: uchrashish (ona, bola)
    C_O, C_B = (174, 184), (188, 184)                     # C: uchrashish
    # ona: A — tanga uzatadi, olmani savatga soladi; C — olma olib uzatadi, tanga oladi
    _qol_yoli(ona, 'ong', M_O, {0: r_o, 4: r_o, 12: M_O, 20: M_O, 27: (sv_x, sv_y - 18), 31: (sv_x, sv_y - 18), 37: r_o,
                               58: r_o, 65: olma_ush(RR_OLMA['L']), 67: olma_ush(RR_OLMA['L']), 72: C_O, 80: C_O, 87: r_o, 100: r_o}, tomon='past')
    # bola: A — olma olib uzatadi, tangani peshtaxtaga qoʻyadi; C — tangani olib beradi, olmani oladi
    _qol_yoli(bola, 'ch', M_B, {0: r_b, 3: r_b, 8: olma_ush(RR_OLMA['R']), 10: olma_ush(RR_OLMA['R']), 14: M_B, 20: M_B,
                               25: (RR_TANGA[0], RR_TANGA[1] - 3), 27: (RR_TANGA[0], RR_TANGA[1] - 3), 31: r_b,
                               58: r_b, 64: (RR_TANGA[0], RR_TANGA[1] - 3), 66: (RR_TANGA[0], RR_TANGA[1] - 3), 72: C_B, 80: C_B, 87: r_b, 100: r_b}, tomon='past')
    bola.qol('ong', 'dam')
    # narsalar: kaftda va peshtaxtada (koʻrinish oraliqlari)
    olma_q = f'<g transform="translate(0 -1)">{_olma(0, RR_OR, RR_OR)}</g>'
    narsa_ = ''
    narsa_ += ona.kaftda('ong', f'<g {s.korin((0, 16), (76, 100))}>{_tanga()}</g>', siljish=(0, -6))
    narsa_ += ona.kaftda('ong', f'<g {s.korin((16, 29), kalit=False)}>{olma_q}</g>', siljish=(0, -8))
    narsa_ += ona.kaftda('ong', f'<g {s.korin((66, 76), kalit=False)}>{olma_q}</g>', siljish=(0, -8))
    narsa_ += bola.kaftda('ch', f'<g {s.korin((9, 16))}>{olma_q}</g>', siljish=(0, -8))
    narsa_ += bola.kaftda('ch', f'<g {s.korin((16, 26), (65, 76), kalit=False)}>{_tanga(0.92)}</g>', siljish=(0, -6))
    narsa_ += bola.kaftda('ch', f'<g {s.korin((76, 97), kalit=False)}>{olma_q}</g>', siljish=(0, -8))
    stolda = (f'<g {s.korin((0, 9), (97, 100), kalit=False)}>{_olma(RR_OLMA["R"], RR_PY, RR_OR)}</g>'
              f'<g {s.korin((0, 66), (97, 100))}>{_olma(RR_OLMA["L"], RR_PY, RR_OR)}</g>'
              + _olma(RR_OLMA['M'], RR_PY, RR_OR)
              + f'<g transform="translate({RR_TANGA[0]} {RR_TANGA[1]})"><g {s.korin((26, 65), kalit=False)}>{_tanga()}</g></g>')
    sv_orqa, sv_old = savat(sv_x, sv_y, eni=24, boyi=15, rang=QUYOSH)
    savat_ = (f'<path d="M{sv_x - 10} {sv_y - 15} Q{sv_x} {sv_y - 32} {sv_x + 10} {sv_y - 15}" fill="none" stroke="{SIYOH}" stroke-width="4.4" stroke-linecap="round"/>'
              f'<path d="M{sv_x - 10} {sv_y - 15} Q{sv_x} {sv_y - 32} {sv_x + 10} {sv_y - 15}" fill="none" stroke="{TANA}" stroke-width="2" stroke-linecap="round"/>'
              + sv_orqa + f'<g {s.korin((29, 97), kalit=False)}>{_olma(sv_x + 1, sv_y - 9, RR_OR)}</g>' + sv_old)
    # yuzlar
    ona.kul(0, 99).gapir(14, 22, qadam=4, kalit=False).gapir(70, 78, qadam=4, kalit=False)
    ona.qara(8, 3, yol={0: (8, 3), 38: (8, 3), 41: (9, -6), 52: (4, -7), 56: (8, 3), 100: (8, 3)})
    bola.gapir(10, 18, qadam=4, kalit=False).gapir(78, 86, qadam=4, kalit=False).kul(38, 58, 88, 99, kalit=False)
    bola.qara(-8, 3, yol={0: (-8, 3), 38: (-8, 3), 41: (-4, -7), 52: (-9, -5), 56: (-8, 3), 100: (-8, 3)})
    # kepka: bolada -> (uchadi) -> onada
    (kb, kbk), (ko, kok) = _kepka_joyi(bola, -139), _kepka_joyi(ona, -157)
    tepa = ((kb[0] + ko[0]) / 2, min(kb[1], ko[1]) - 58)
    kyol = {0: kb, 40: kb, 46: tepa, 52: ko, 96: ko, 99: ko, 99.5: kb, 100: kb}
    kmas = s.harakat(T(f'scale({kbk:.3f})'), {0: T(f'scale({kbk:.3f})'), 40: T(f'scale({kbk:.3f})'), 52: T(f'scale({kok:.3f})'),
                                             99: T(f'scale({kok:.3f})'), 99.5: T(f'scale({kbk:.3f})'), 100: T(f'scale({kbk:.3f})')}, origin='0 0')
    kepka = f'<g {s.yur(kb, kyol)}><g {s.harakat(O(1), {0: O(1), 96: O(1), 99: O(0), 99.5: O(1), 100: O(1)}, ease="linear")}><g {kmas}>{_kepka()}</g></g></g>'
    yoy = f'M{kb[0]:.1f} {kb[1] - 22:.1f} Q{tepa[0]:.1f} {tepa[1] - 30:.1f} {ko[0] + 4:.1f} {ko[1] - 26:.1f}'
    yoy_st = s.mayin((34, 54))
    ux, uy = ko[0] + 4, ko[1] - 26
    a = math.atan2(uy - (tepa[1] - 30), ux - tepa[0])
    uchi = ''.join(f'L{ux - 8 * math.cos(a + z * 0.55):.1f} {uy - 8 * math.sin(a + z * 0.55):.1f} M{ux:.1f} {uy:.1f} ' for z in (-1, 1))
    yoy_ = (f'<g {yoy_st}><path d="{yoy}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-dasharray="3 4" stroke-linecap="round"/>'
            f'<path d="M{ux:.1f} {uy:.1f} {uchi}" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round"/></g>')
    almash = f'<g transform="translate(170 34)"><g {s.pop(34, 60)}>{_almash_belgi()}</g></g>'
    return s.svg(_soyabon(128, 212, 74, 98, (RR_P0 + 4, RR_P1 - 4)) + soya(RR_OX, 50) + soya(RR_BX2, 26)
                 + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _peshtaxta() + stolda + savat_
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + narsa_ + kepka + yoy_ + almash
                 + chaqna(s, [(150, 150, 0.7), (202, 160, 0.7)], 88, 97))


@sahna('j_rolli_reja', 3)
def j_rolli_reja_3():
    """Oxirida: ona rejani koʻrsatib «Rejamiz bajarildimi?» deb soʻraydi (pufakda reja va soʻroq). Ona
    qogʻozdagi har bir bandni koʻrsatadi — xaridor, sotuvchi va doʻkon; bola «ha!» deb bosh irgʻaydi va
    bandning yonida yashil belgi chiqadi. Oxirida ikkalasi quvonadi."""
    s = Sahna(12)
    ona, bola = _qc_odamlar(s, BX=RR_BX)
    rasm, _ = _reja_rasm(s)
    x, y, w, h = RR_Q
    ushla = (x - 4, y + 34)
    BAND = [((138, 243), (154, 204), 28), ((190, 246), (198, 205), 52)]        # (ona koʻrsatadi, belgi, vaqt)
    yol = {0: ushla, 22: ushla}
    for (kp, _, t_) in BAND:
        yol[t_ - 6], yol[t_ + 6] = kp, kp
    yol[BAND[-1][2] + 14], yol[100] = ushla, ushla
    _qol_yoli(ona, 'ong', ushla, yol)
    ona.qara(10, 5, yol={0: (8, -2), 20: (8, -2), 24: (10, 6), 70: (10, 6), 76: (12, -1), 100: (12, -1)})
    ona.kul(0, 99).gapir(4, 18, qadam=4, kalit=False).gapir(70, 80, qadam=4, kalit=False)
    stol_ong, tepa = (272, 250), (290, 166)                   # oxirida bola qoʻlini quvonib koʻtaradi
    _qol_yoli(bola, 'ong', stol_ong, {0: stol_ong, 76: stol_ong, 82: tepa, 92: tepa, 98: stol_ong, 100: stol_ong}, tomon='tashqi')
    bola.qara(-8, 6, yol={0: (-7, -3), 20: (-7, -3), 24: (-8, 6), 70: (-8, 6), 76: (-10, -2), 100: (-10, -2)})
    bosh = {0: 0, 100: 0}
    for (_, _, t_) in BAND:
        bosh.update({t_: 0, t_ + 2.5: 6, t_ + 5: 0, t_ + 7.5: 6, t_ + 10: 0})
    bola.bosh(0, bosh).kul(BAND[0][2], BAND[0][2] + 12, BAND[1][2], 99, kalit=True)
    bola.qatlam('ogiz_ochiq', (BAND[0][2], BAND[0][2] + 8), (BAND[1][2], BAND[1][2] + 8), (76, 92), kalit=False)
    belgi = ''.join(f'<g transform="translate({bx} {by})"><g {s.pop(t_ + 2, 97)}>{_belgi_tasdiq(0.9)}</g></g>' for (_, (bx, by), t_) in BAND)
    ich = _gap(_reja_mini(1.0), _sorov_belgi(0, 0, 0.9, KUBIK), oraliq=34)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + _qc_stol() + bola.qol_svg('ong')
                 + _reja_taxta() + rasm + belgi + ona.qol_svg('ong')
                 + pufak(150, 42, 84, 50, dum=(-50, 44), ich=ich, style=s.mayin((2, 30)))
                 + chaqna(s, [(118, 186, 0.8), (226, 196, 0.7)], 78, 96)
                 + yurak(250, 74, 0.9, s.suz(78, 96, dy=-16, kalit=False)))


# ---------------- j_bekinmachoq ----------------
# Xona: deraza, uzun parda (xavfsiz bekinish joyi), kreslo. Muzlatkich, sandiq, mashina yukxonasi —
# faqat taqiq belgisi bilan (xavfsizlik maydoni), ularga bekinish chizilmaydi.

BM_PARDA = (12, 100, 28, YER - 16)              # parda: x0, x1, tepa, past (oyoqlar koʻrinib turadi)


def _parda(x0, x1, y0, y1, rang=JAMIYAT_FON, style=''):
    """Polgacha tushgan parda: tepada sim va halqalar, burmalar, pastki cheti toʻlqinli."""
    n_ = 5
    w = (x1 - x0) / n_
    past = ''.join(f' Q{x1 - w * (i + 0.5):.1f} {y1 + 5} {x1 - w * (i + 1):.1f} {y1}' for i in range(n_))
    d = f'M{x0} {y0} H{x1} L{x1 + 2} {y1}{past} L{x0} {y0} Z'
    burma = ''.join(f'<path d="M{x0 + w * i:.1f} {y0 + 6} Q{x0 + w * i - 3:.1f} {(y0 + y1) / 2:.1f} {x0 + w * i + 1:.1f} {y1 - 2}" fill="none" '
                    f'stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round" opacity="0.25"/>' for i in range(1, n_))
    halqa = ''.join(f'<circle cx="{x0 + 5 + (x1 - x0 - 10) * i / 4:.1f}" cy="{y0}" r="3.2" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>' for i in range(5))
    return (f'<g {style}><path d="{d}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>{burma}</g>'
            f'<path d="M{x0 - 8} {y0 - 3} H{x1 + 12}" stroke="{SIYOH}" stroke-width="4.4" stroke-linecap="round"/>{halqa}')


def _sanoq_pufak(s, x, y, vaqtlar, kalit_son=10, dum=(16, 26), kalit=True):
    """Sanash pufagi: vaqtlar [(son, a, b)] — har son oʻz oraligʻida koʻrinadi."""
    ich = ''.join(f'<g {s.korin((a, b), kalit=(son == kalit_son))}>{_raqam(son, 0, 0, h=18, eni=3)}</g>' for son, a, b in vaqtlar)
    return pufak(x, y, 50, 42, dum=dum, ich=ich, style=s.mayin((vaqtlar[0][1] - 2, vaqtlar[-1][2] + 2), kalit=kalit))


def _yuz_kaft(yon, k=1.0):
    """Koʻzni yopgan kaft (old tomondan): toʻrt barmoq yuqoriga, bosh barmoq ichkariga; (0, 0) — kaft oʻrtasi."""
    z = -1 if yon == 'ch' else 1
    barmoq = ''.join(f'<rect x="{x - 2.4:.1f}" y="{-17 + abs(x + 1.5 * z) * 0.35:.1f}" width="4.8" height="14" rx="2.4" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6"/>'
                     for x in (-6, -2, 2, 6))
    return (f'<g transform="scale({k}) rotate({-12 * z})">{barmoq}'
            f'<rect x="-8.6" y="-7" width="17.2" height="15" rx="6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M{-7 * z} -5 H{-5 * z}" stroke="{TERI}" stroke-width="3"/>'
            f'<path d="M{8 * z} 1 Q{12 * z} -1 {11 * z} -6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>')


def _koz_yopadi(odam, a=0, b=100):
    """Ikki kaft bilan koʻzini yopadi (koʻzlar yumuq). Qaytaradi: kaftlar SVG (qoʻllardan keyin chiziladi)."""
    kaft = ''
    for yon in ('ch', 'ong'):
        kx, ky = odam.yuz_nuqta('koz_' + yon)
        z = -1 if yon == 'ch' else 1
        odam.qol(yon, (kx + 6 * z, ky + 12), tomon='tashqi')
        kaft += odam.kaftda(yon, _yuz_kaft(yon, odam.k * 1.05), siljish=(-5 * z, -9))
    odam.qatlam('koz_yumuq', (a, b))
    return kaft


@sahna('j_bekinmachoq', 1)
def j_bekinmachoq_1():
    """Ona izlovchi: kaftlari bilan koʻzini yopib, ovoz chiqarib 10 gacha sanaydi (pufakda sonlar birin-ketin).
    Bola sekin, oyoq uchida «tss» deb pardaga boradi va parda ortiga bekinadi — pastdan oyoqchalari koʻrinib
    turadi; bir marta parda chetidan moʻralab qaraydi."""
    s = Sahna(14)
    OX, BX = 254, 192
    ona = Ona(s, OX, k=0.95, holat='tik').kul(0, 99, kalit=False).gapir(4, 94, qadam=4.5)
    kaftlar = _koz_yopadi(ona)
    x0, x1, y0, y1 = BM_PARDA
    YASH, MORA = 52, 110                                    # bola: parda ortida, moʻralaganda
    bola = _bola(s, BX).kul(0, 99).qara(4, 0)
    tashqi = _yur_yol(s, bola, [(6, 40, 0, YASH - BX), (56, 60, YASH - BX, MORA - BX), (74, 78, MORA - BX, YASH - BX)],
                      kalit=(MORA - BX, 0), qadam_px=14)
    lab = bola.yuz_nuqta('ogiz')
    bola.qol('ong', (lab[0] + 3, lab[1] + 12), tomon='past')
    shh = bola.kaftda('ong', _barmoqlar(1, 0.95), siljish=(0, -6))
    qaytish = s.harakat(O(1), {0: O(0), 3: O(1), 95: O(1), 98: O(0), 100: O(0)}, ease='linear')
    sonlar = [(i + 1, 4 + 9 * i, 4 + 9 * (i + 1)) for i in range(10)]
    return s.svg(deraza(150, 132, eni=64, boyi=86)
                 + f'<g {qaytish}><g {tashqi}>{soya(BX, 22)}{bola.chiz()}{shh}</g></g>'
                 + _parda(x0, x1, y0, y1) + soya(OX, 34) + ona.chiz(qolsiz=('ch', 'ong')) + ona.qol_svg('ch') + ona.qol_svg('ong') + kaftlar
                 + _sanoq_pufak(s, 190, 52, sonlar, dum=(30, 18)))


def _kreslo(x, rang=QALB):
    """Yumshoq kreslo (oldidan): suyanchigʻi baland — ortiga bekinish mumkin. (x) — oʻrtasi."""
    sw = KONTUR
    return (f'<path d="M{x - 40} {YER} v-8 M{x + 40} {YER} v-8" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="{x - 44}" y="176" width="88" height="66" rx="16" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw}"/>'
            f'<path d="M{x - 30} 188 Q{x} 182 {x + 30} 188" fill="none" stroke="{SIYOH}" stroke-width="1.8" opacity="0.25"/>'
            f'<rect x="{x - 40}" y="222" width="80" height="26" rx="9" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw}"/>'
            + ''.join(f'<rect x="{x + z * 46 - 10}" y="200" width="20" height="56" rx="9" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw}"/>' for z in (-1, 1)))


@sahna('j_bekinmachoq', 2)
def j_bekinmachoq_2():
    """Topildi! Ona pardani ochadi — bola quvonib sakraydi, ikkalasi kuladi. Endi topilgan bola izlovchi
    (almashish belgisi): bola koʻzini yopib sanaydi, ona esa sekin borib kreslo ortiga bekinadi — boshi
    koʻrinib turadi."""
    s = Sahna(15)
    x0, x1, y0, y1 = BM_PARDA
    OX, KX, BX = 134, 270, 72
    # parda: 8..16 da chapga yigʻiladi (ona uni bolaning boshidan yuqorida ushlaydi)
    FOLD = 0.45
    parda_st = s.harakat(T(f'scale({FOLD},1)'), {0: T('none'), 8: T('none'), 16: T(f'scale({FOLD},1)'), 96: T(f'scale({FOLD},1)'), 99.5: T('none'), 100: T('none')},
                         nuqta=(x0, y0))
    # ona (tik): pardani tortadi, keyin kreslo ortiga yuradi va choʻkadi; 68 da tizzadagi ona bilan almashadi
    ona = Ona(s, OX, k=0.95, holat='tik').kul(0, 99).gapir(18, 30, qadam=4, kalit=False)
    ona.qara(-8, 2, yol={0: (-8, 2), 40: (-8, 2), 46: (8, 0), 66: (8, 0), 70: (-8, 2), 100: (-8, 2)})
    chet = (x1 - 1, 96)
    yigil = (x0 + (x1 - x0) * FOLD, 88)
    _qol_yoli(ona, 'ch', ona.sahnaga(*ona.kaft_dam('ch')), {0: ona.sahnaga(*ona.kaft_dam('ch')), 4: chet, 8: chet, 16: yigil, 22: yigil, 30: ona.sahnaga(*ona.kaft_dam('ch')), 100: ona.sahnaga(*ona.kaft_dam('ch'))},
              tomon='tashqi')
    yur = {0: (0, 0), 48: (0, 0), 66: (KX - OX, 0), 70: (KX - OX, 58 * 0.95), 100: (KX - OX, 58 * 0.95)}
    for i in range(6):
        t_ = 48 + 3 * i + 1.5
        yur[t_] = ((KX - OX) * (t_ - 48) / 18, -3)
    ona_tik = (f'<clipPath id="bm_pol"><rect x="0" y="0" width="{ENI}" height="{YER}"/></clipPath>'
               f'<g clip-path="url(#bm_pol)"><g {s.korin((0, 70), (99.9, 100))}><g {s.sur((0, 0), yur, ease="linear")}>{ona.chiz()}</g></g></g>')
    ona2 = Ona(s, KX, k=0.95).kul(0, 99).qara(-9, 0).qis(80)
    ona_tiz = (f'<clipPath id="bm_kreslo"><rect x="0" y="0" width="{ENI}" height="238"/></clipPath>'
               f'<g clip-path="url(#bm_kreslo)"><g {s.korin((70, 99.9), kalit=False)}>{ona2.chiz()}</g></g>')
    # qoʻllari kreslo ortida, faqat barmoqlari suyanchiq chetida koʻrinadi
    barmoq = lambda x: ''.join(f'<rect x="{x + d - 2.3:.1f}" y="171" width="4.6" height="10" rx="2.3" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.5"/>'
                               for d in (-6, -2, 2, 6))
    ona_tiz_qol = f'<g {s.korin((70, 99.9), kalit=False)}>{barmoq(KX - 24)}{barmoq(KX + 24)}</g>'
    # bola: parda ortida -> topildi (sakrab, qoʻllar tepada) -> koʻzini yopib sanaydi
    bola = _bola(s, BX).qara(6, 0).kul(16, 40, kalit=True).qatlam('ogiz_ochiq', (16, 34)).qatlam('koz_yumuq', (44, 96), kalit=False)
    bola.gapir(48, 94, qadam=4.8, kalit=False)
    kaft_ish = s.korin((44, 96), kalit=False)
    yol = {}
    for yon, tepa in (('ch', (-18, -133)), ('ong', (24, -131))):
        kx, ky = bola.yuz_nuqta('koz_' + yon)
        z = -1 if yon == 'ch' else 1
        koz = (kx + 6 * z, ky + 12)
        bola.qol(yon, tepa, {0: 'dam', 15: 'dam', 19: tepa, 34: tepa, 38: 'dam', 40: 'dam', 44: koz, 96: koz, 99: 'dam', 100: 'dam'}, tomon='tashqi')
        yol[yon] = bola.kaftda(yon, f'<g {kaft_ish}>{_yuz_kaft(yon, bola.k * 1.05)}</g>', siljish=(-5 * z, -9))
    sakra = s.sakra(20, 30, dy=-8, kalit=True)
    sonlar = [(i + 1, 48 + 9.6 * i, 48 + 9.6 * (i + 1)) for i in range(5)]
    almash = f'<g transform="translate(196 46)"><g {s.pop(38, 60)}>{_almash_belgi(0.9)}</g></g>'
    return s.svg(deraza(150, 132, eni=64, boyi=86)
                 + soya(BX, 22) + f'<g {sakra}>{bola.chiz()}{yol["ch"]}{yol["ong"]}</g>'
                 + _parda(x0, x1, y0, y1, style=parda_st)
                 + ona_tiz + f'<g {s.korin((0, 68), kalit=True)}><g {s.sur((0, 0), {k_: (v[0], 0) for k_, v in yur.items()}, ease="linear")}>{soya(OX, 34)}</g></g>'
                 + ona_tik + _kreslo(KX) + ona_tiz_qol
                 + almash + _sanoq_pufak(s, 80, 52, sonlar, kalit_son=0, dum=(-2, 40), kalit=False)
                 + chaqna(s, [(106, 128, 0.9), (34, 118, 0.7)], 18, 34, kalit=True))


def _muzlatkich_b():
    """Belgi: muzlatkich (ikki eshikli, tutqichli)."""
    return (f'<rect x="-8" y="-13" width="16" height="26" rx="3" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-8 -3 H8 M4.5 -10 V-6 M4.5 0 V6" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>')


def _sandiq_b():
    """Belgi: sandiq (gumbaz qopqoqli, temir tasmali, qulfli)."""
    return (f'<path d="M-13 -2 V11 H13 V-2 Z" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M-13 -2 Q-13 -12 0 -12 Q13 -12 13 -2 Z" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M-7 -11 V11 M7 -11 V11" stroke="{KULRANG}" stroke-width="2.2"/>'
            f'<rect x="-2.6" y="-3" width="5.2" height="6" rx="1" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.2"/>')


def _yukxona_b():
    """Belgi: mashina (yondan), orqadagi yukxona qopqogʻi ochiq."""
    return (f'<path d="M-9 -12 L-15 -21" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M-15 4 V-4 Q-14 -8 -9 -9 L-6 -9 L-1 -15 H8 L13 -8 Q15 -7 15 -3 V4 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M0.5 -13 H7 L10 -9 H0.5 Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.2" stroke-linejoin="round"/>'
            + ''.join(f'<circle cx="{x}" cy="5" r="3.6" fill="{SIYOH}"/><circle cx="{x}" cy="5" r="1.4" fill="{KULRANG}"/>' for x in (-8, 8)))


@sahna('j_bekinmachoq', 3)
def j_bekinmachoq_3():
    """Xavfsiz joylarni oldindan kelishib oling: ona parda va kreslo ortini koʻrsatadi — ularda yashil belgi
    («mumkin»). Keyin pufakda muzlatkich, sandiq va mashina yukxonasi — har birida taqiq belgisi (qizil doira
    va chiziq: «mumkin emas»); ona «yoʻq» deb bosh chayqaydi, bola tushunib bosh irgʻaydi."""
    s = Sahna(14)
    x0, x1, y0, y1 = BM_PARDA
    OX, BX, KX = 146, 206, 272
    ona = Ona(s, OX, k=1.0).kul(0, 99).gapir(8, 16, qadam=4, kalit=False).gapir(50, 70, qadam=4.5, kalit=False)
    ona.qara(-8, 0, yol={0: (4, 2), 6: (-9, -1), 24: (-9, -1), 28: (9, 0), 46: (9, 0), 50: (6, -6), 100: (6, -6)})
    dam_ch, dam_ong = ona.sahnaga(*ona.kaft_dam('ch')), ona.sahnaga(*ona.kaft_dam('ong'))
    PARDA_K = (74, 140)
    _qol_yoli(ona, 'ch', dam_ch, {0: dam_ch, 6: dam_ch, 12: PARDA_K, 24: PARDA_K, 30: dam_ch, 100: dam_ch})
    ona_barmoq = ona.kaftda('ch', f'<g {s.korin((11, 25), kalit=False)}>{_barmoqlar(1, 1.0)}</g>', siljish=(0, -6))
    ona.bosh(0, {0: 0, 72: 0, 74: -6, 77: 6, 80: -6, 83: 6, 86: 0, 100: 0})
    bola = _bola(s, BX).qis(20, 60).kul(86, 99, kalit=True).gapir(32, 42, qadam=4, kalit=False)
    # kreslo ortini bola oʻzi koʻrsatadi
    bdam = bola.sahnaga(*bola.kaft_dam('ong'))
    _qol_yoli(bola, 'ong', bdam, {0: bdam, 26: bdam, 32: (250, 168), 46: (250, 168), 52: bdam, 100: bdam}, tomon='past')
    bola_barmoq = bola.kaftda('ong', f'<g {s.korin((31, 47), kalit=False)}>{_barmoqlar(1, 0.9)}</g>', siljish=(0, -6))
    bola.qara(-8, 0, yol={0: (-6, 0), 8: (-10, -2), 26: (-10, -2), 30: (10, 0), 46: (10, 0), 50: (-4, -7), 84: (-4, -7), 88: (-6, 0), 100: (-6, 0)})
    bola.bosh(0, {0: 0, 86: 0, 88.5: 6, 91: 0, 93.5: 6, 96: 0, 100: 0})
    tasdiq = ''.join(f'<g transform="translate({x} {y})"><g {s.pop(t_, 97)}>{_belgi_tasdiq(1.3)}</g></g>'
                     for x, y, t_ in ((56, 92, 13), (KX, 156, 33)))
    lav = lambda ich, t_: f'<g {s.pop(t_, 97)}>{_lavha(_taqiqli(ich, 0.38), w=40, h=40)}</g>'
    ich = _gap(lav(_muzlatkich_b(), 52), lav(_sandiq_b(), 60), lav(_yukxona_b(), 68), oraliq=46)
    return s.svg(deraza(150, 132, eni=64, boyi=86) + _parda(x0, x1, y0, y1) + _kreslo(KX)
                 + soya(OX, 50) + ona.chiz() + ona_barmoq + soya(BX, 22) + bola.chiz() + bola_barmoq + tasdiq
                 + pufak(166, 42, 150, 54, dum=(-26, 54), ich=ich, style=s.mayin((48, 97))))


# ---------------- j_mehmon: Xola-xola ----------------
# Bola — mezbon, qoʻgʻirchoq va ayiqcha — mehmon. Salom (qoʻl koʻksida), choynakdan piyolaga choy, «marhamat»
# (piyolani uzatish), «rahmat» (yurak). Soʻng rollar almashadi: ona mezbon, bola mehmon.

CH_UCH = (-26, -27)                 # choynak jumragi uchi (choynak koordinatasida, k=1)
CH_DASTA = (21, -14)                # choynak dastasi (ushlash nuqtasi)


def _choynak(k=1.0, yon=1):
    """Choynak (oq, koʻk paxta naqshli): (0, 0) — tubi oʻrtasi; jumragi chapga (yon=-1 da oʻngga)."""
    gul = ''.join(f'<path d="M{x} {y - 3.4} L{x + 2.6} {y} L{x} {y + 3.4} L{x - 2.6} {y} Z" fill="{AQL}"/>' for x, y in ((-8, -12), (0, -10), (8, -12)))
    return (f'<g transform="scale({k * -yon} {k})" transform-origin="0 0"><g transform="scale(-1 1)">'
            f'<path d="M14 -22 Q27 -23 25 -12 Q23 -4 14 -6" fill="none" stroke="{SIYOH}" stroke-width="4.6" stroke-linecap="round"/>'
            f'<path d="M14 -22 Q27 -23 25 -12 Q23 -4 14 -6" fill="none" stroke="{OQ}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M-13 -9 Q-21 -11 -26 -27 L-22.5 -28 Q-19 -17 -12 -16 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-15 0 Q-20 -10 -15 -20 Q-10 -27 0 -27 Q10 -27 15 -20 Q20 -10 15 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'{gul}<ellipse cx="0" cy="-26.5" rx="8.5" ry="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<circle cx="0" cy="-30.5" r="2.6" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.6"/></g></g>')


def _bug(s, x, y, a, b, k=1.0):
    """Piyoladan koʻtarilayotgan bugʻ."""
    return ''.join(f'<g {s.suz(a + i * 5, b + i * 5, dy=-12, kalit=True)}><path d="M{x + dx:.1f} {y:.1f} q{-3 * k:.1f} {-4 * k:.1f} 0 {-8 * k:.1f} q{3 * k:.1f} {-4 * k:.1f} 0 {-8 * k:.1f}" '
                   f'fill="none" stroke="{KULRANG}" stroke-width="2.2" stroke-linecap="round"/></g>' for i, dx in enumerate((-5 * k, 4 * k)))


def _piyola_q(x, y, k=1.0, choy=False, style=''):
    """Piyola (sahnada): (x, y) — tubi; choy=True — ichida choy (koʻrinadigan qatlam)."""
    return f'<g {style}>{narsa("piyola", x, y - 34 * k * 0.36, 34 * k)}</g>'


def _piyola_belgi(k=1.0):
    """Pufak uchun: bugʻi chiqayotgan choyli piyola («marhamat»)."""
    bug = ''.join(f'<path d="M{dx} -8 q-3 -4 0 -8 q3 -4 0 -8" fill="none" stroke="{KULRANG}" stroke-width="2" stroke-linecap="round"/>' for dx in (-5, 4))
    return f'<g transform="scale({k})">{bug}{narsa("piyola", 0, 2, 34)}</g>'


MH_DOLL = (136, 228)                                 # yaqin kadr: qoʻgʻirchoq markazi (stol ortida)
MH_P = (196, QC_STOL)                                # mehmon piyolasi (stol ustida)


def _mh_qogirchoq(s, kadrlar=None, x=MH_DOLL[0], y=MH_DOLL[1], olcham=92):
    """Mehmon qoʻgʻirchoq (stol ortida oʻtiribdi); kadrlar — taʼzim (burilish) kadrlari."""
    st = s.bur(0, kadrlar, nuqta=(x, QC_STOL + 20)) if kadrlar else ''
    return f'<g {st}>{narsa("qogirchoq", x, y, olcham)}</g>'


def _qol_koksida(odam, yon='ong'):
    """Qoʻl koʻksida (salom / rahmat) — qoʻl koordinatasida."""
    return (-3 if yon == 'ong' else 3, -78)


def _korpacha(x, eni=46, rang=QALB):
    """Polda koʻrpacha (oldidan): (x) — oʻrtasi."""
    return (f'<rect x="{x - eni / 2}" y="{YER - 9}" width="{eni}" height="10" rx="4" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M{x - eni / 2 + 6} {YER - 4} H{x + eni / 2 - 6}" stroke="{QUYOSH}" stroke-width="2" stroke-dasharray="4 3"/>')


@sahna('j_mehmon', 1)
def j_mehmon_1():
    """Bola — mezbon: xontaxta ortida turibdi, dasturxonda choynak va piyolalar. Mehmonlar — oʻyinchoqlar:
    ayiqcha koʻrpachada oʻtiribdi, ona qoʻgʻirchoqni «yurgizib» olib keladi va koʻrpachaga oʻtqazadi. Bola
    qoʻlini koʻksiga qoʻyib salom beradi va kaftini ochib joyni koʻrsatadi — «marhamat»; qoʻgʻirchoq taʼzim qiladi."""
    s = Sahna(14)
    TX, OX, BX = 196, 52, 196
    Q0, Q1, AYQ = 84, 120, 276                                    # qoʻgʻirchoq: kelishi, joyi; ayiqcha joyi
    QY = YER - 8                                                  # qoʻgʻirchoq tagi (koʻrpacha ustida)
    QO = 50                                                       # qoʻgʻirchoq oʻlchami
    ona = Ona(s, OX, k=1.0).kul(0, 99).gapir(8, 28, qadam=5, kalit=False).gapir(74, 84, qadam=4, kalit=False)
    ona.qara(9, 6)
    # qoʻgʻirchoq: uch sakrash bilan keladi (6..30), oʻtiradi; 74..84 da taʼzim
    qyol = {0: (Q0, QY), 6: (Q0, QY)}
    for i in range(3):
        a_ = 6 + 8 * i
        qyol[a_ + 4] = (Q0 + (Q1 - Q0) * (i + 0.5) / 3, QY - 14)
        qyol[a_ + 8] = (Q0 + (Q1 - Q0) * (i + 1) / 3, QY)
    qyol[100] = (Q1, QY)
    doll_st = s.bur(0, {0: 0, 74: 0, 78: 14, 82: 14, 86: 0, 100: 0}, nuqta=(0, 0))
    doll = f'<g {s.yur((Q1, QY), qyol)}><g {doll_st}>{narsa("qogirchoq", 0, -QO * 0.43, QO)}</g></g>'
    ush = lambda p: (p[0] - 12, p[1] - QO * 0.55)
    _qol_yoli(ona, 'ong', ush((Q1, QY)), {t_: ush(p) for t_, p in qyol.items()} | {74: ush((Q1, QY)), 78: (Q1 - 4, QY - QO * 0.6), 82: (Q1 - 4, QY - QO * 0.6), 86: ush((Q1, QY))})
    # bola: salom (34..46: qoʻl koʻksida, taʼzim), «marhamat» (50..72: kaft ochiq, joyni koʻrsatadi)
    bola = _bola(s, BX).qara(-8, 4).kul(46, 99, kalit=True).gapir(34, 42, qadam=4, kalit=False).gapir(52, 62, qadam=4, kalit=False)
    kok = _qol_koksida(bola)
    bola.qol('ong', 'dam', {0: 'dam', 32: 'dam', 36: kok, 46: kok, 50: 'dam', 100: 'dam'})
    MARH = (164, 204)
    _qol_yoli(bola, 'ch', MARH, {0: bola.sahnaga(*bola.kaft_dam('ch')), 48: bola.sahnaga(*bola.kaft_dam('ch')), 54: MARH, 72: MARH,
                                 78: bola.sahnaga(*bola.kaft_dam('ch')), 100: bola.sahnaga(*bola.kaft_dam('ch'))}, tomon='past')
    kaft = bola.kaftda('ch', f'<g {s.korin((53, 73))}><g transform="rotate(-78)">{_barmoqlar(5, 0.9)}</g></g>', siljish=(-2, -2))
    bola.bosh(0, {0: 0, 34: 0, 38: 10, 44: 10, 48: 0, 100: 0})
    stol = (_dasturxon(TX, eni=124) + f'<g transform="translate({TX} {DX_STOL})">{_choynak(0.78)}</g>'
            + _piyola_q(TX - 40, DX_STOL, k=0.7) + _piyola_q(TX + 40, DX_STOL, k=0.7))
    ich = _gap(_uy_belgi(1.1), yurak(0, 0, 1.1), oraliq=30)
    return s.svg(soya(OX, 50) + ona.chiz(qolsiz=('ong',)) + bola.chiz() + stol
                 + _korpacha(Q1) + _korpacha(AYQ) + ayiq(AYQ, YER - 6, 52) + doll + ona.qol_svg('ong') + kaft
                 + pufak(214, 56, 76, 46, dum=(-14, 46), ich=ich, style=s.mayin((50, 97)))
                 + yurak(Q1 + 6, YER - 70, 0.8, s.suz(80, 97, dy=-16, kalit=False)))


@sahna('j_mehmon', 2)
def j_mehmon_2():
    """Salomlashish va choy (yaqin kadr, dasturxon): mezbon bola qoʻlini koʻksiga qoʻyib taʼzim qiladi, ona
    qoʻgʻirchoqni taʼzim qildiradi. Bola choynakdan mehmon piyolasiga choy quyadi va piyolani qoʻgʻirchoq tomon
    suradi — «marhamat» (pufakda bugʻli piyola). Qoʻgʻirchoq «rahmat» deydi (pufakda yurak), bola quvonadi."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=252)
    # salom: bola (2..14), qoʻgʻirchoq (8..18); rahmat: qoʻgʻirchoq (66..76)
    tazim = s.bur(0, {0: 0, 3: 0, 8: -8, 13: -8, 17: 0, 100: 0}, nuqta=(252, 330))
    dk = {0: 0, 9: 0, 13: -14, 17: -14, 20: 0, 66: 0, 70: -14, 75: -14, 78: 0, 100: 0}
    doll = _mh_qogirchoq(s, dk)
    ona.qol('ong', _koz_ostida(ona, 'ong', (MH_DOLL[0] - 24, MH_DOLL[1] + 8)), tomon='past')
    ona.qara(8, 2).kul(0, 99).gapir(10, 18, qadam=4, kalit=False).gapir(66, 76, qadam=4, kalit=False)
    # choynak: stolda (dam) -> koʻtariladi -> quyadi (26..38) -> joyiga
    K = 1.45
    CH0 = (298, QC_STOL)                                         # choynak tubi (stolda)
    dasta = lambda p: (p[0] + CH_DASTA[0] * K, p[1] + CH_DASTA[1] * K)
    QUY = (MH_P[0] + 40, MH_P[1] - 12)                           # quyish payti choynak tubi
    hd, hq = dasta(CH0), dasta(QUY)
    a = math.radians(-34)
    dx, dy = CH_DASTA[0] * K, CH_DASTA[1] * K
    hq_t = (QUY[0] + dx * math.cos(a) - dy * math.sin(a), QUY[1] + dx * math.sin(a) + dy * math.cos(a))   # egilgan choynak dastasi
    kok = bola.sahnaga(*_qol_koksida(bola))
    _qol_yoli(bola, 'ong', hd, {0: kok, 13: kok, 18: hd, 21: hd, 26: hq, 29: hq_t, 36: hq_t, 39: hq, 43: hd, 46: hd, 52: (300, 240), 100: (300, 240)})
    ch_yol = {0: CH0, 21: CH0, 26: QUY, 38: QUY, 43: CH0, 100: CH0}
    burch = s.bur(0, {0: 0, 26: 0, 29: -34, 36: -34, 39: 0, 100: 0}, nuqta=(0, 0))
    choynak = f'<g {s.yur(CH0, ch_yol)}><g {burch}>{_choynak(K)}</g></g>'
    # oqim: jumrak uchidan piyolaga (quyish paytida, burchak -34)
    a = math.radians(-34)
    ux, uy = CH_UCH[0] * K, CH_UCH[1] * K
    tip = (QUY[0] + ux * math.cos(a) - uy * math.sin(a), QUY[1] + ux * math.sin(a) + uy * math.cos(a))
    oqim = (f'<path d="M{tip[0]:.1f} {tip[1]:.1f} Q{tip[0] - 3:.1f} {tip[1] + 10:.1f} {MH_P[0] + 2:.1f} {MH_P[1] - 12:.1f}" fill="none" '
            f'stroke="{TANA}" stroke-width="3.4" stroke-linecap="round" {s.korin((29.5, 36), kalit=False)}/>')
    # piyola: stolda; 48..56 da bola uni qoʻgʻirchoq tomon suradi
    P1 = (MH_P[0] - 26, MH_P[1])
    p_yol = {0: MH_P, 48: MH_P, 56: P1, 97: P1, 99.5: MH_P, 100: MH_P}
    sur_q = (MH_P[0] + 10, MH_P[1] - 14)
    ch_dam = (262, 250)
    _qol_yoli(bola, 'ch', ch_dam, {0: ch_dam, 44: ch_dam, 48: sur_q, 56: (P1[0] + 10, P1[1] - 14), 62: ch_dam, 100: ch_dam})
    piyola = f'<g {s.sur((0, 0), {t_: (p[0] - MH_P[0], p[1] - MH_P[1]) for t_, p in p_yol.items()}, ease="ease-in-out")}>{_piyola_q(*MH_P, k=1.3)}{_bug(s, MH_P[0], MH_P[1] - 22, 40, 60)}{_bug(s, MH_P[0], MH_P[1] - 22, 60, 80)}</g>'
    bola.qara(-7, 3, yol={0: (-8, 0), 18: (-8, 0), 21: (8, 4), 24: (-6, 5), 44: (-6, 5), 58: (-9, 0), 100: (-9, 0)})
    bola.kul(76, 99, kalit=True).gapir(3, 12, qadam=4, kalit=False).gapir(56, 64, qadam=4, kalit=False)
    marhamat = pufak(210, 54, 52, 46, dum=(14, 40), ich=_piyola_belgi(), style=s.mayin((56, 72)))
    rahmat = pufak(150, 118, 50, 44, dum=(-8, 46), ich=yurak(0, 2, 1.3), style=s.mayin((66, 97)))
    return s.svg(f'<g {tazim}>{bola.chiz(qolsiz=("ch", "ong"))}</g>' + ona.chiz(qolsiz=('ong',)) + doll + ona.qol_svg('ong')
                 + _qc_stol() + piyola + oqim + f'<g {tazim}>{bola.qol_svg("ch")}</g>' + choynak + f'<g {tazim}>{bola.qol_svg("ong")}</g>'
                 + marhamat + rahmat + yurak(176, 160, 0.9, s.suz(80, 97, dy=-14, kalit=False)))


@sahna('j_mehmon', 3)
def j_mehmon_3():
    """Rollar almashadi (almashish belgisi): endi ona — mezbon, bola — mehmon. Ona qoʻlini koʻksiga qoʻyib
    salom beradi, choynakdan bolaning piyolasiga choy quyadi va «marhamat» deydi. Bola qoʻlini koʻksiga
    qoʻyib «rahmat» deydi (yurak) va piyolani ikki qoʻllab olib, choy ichgandek qiladi."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=246)
    K = 1.45
    P = (212, QC_STOL)                                            # bolaning piyolasi
    CH0 = (122, QC_STOL)
    QUY = (P[0] - 40, P[1] - 12)
    A = 34                                                        # choynak oʻngga egiladi (jumragi oʻngda)
    dasta = lambda p: (p[0] - CH_DASTA[0] * K, p[1] + CH_DASTA[1] * K)
    a = math.radians(A)
    dx, dy = -CH_DASTA[0] * K, CH_DASTA[1] * K
    hd, hq = dasta(CH0), dasta(QUY)
    hq_t = (QUY[0] + dx * math.cos(a) - dy * math.sin(a), QUY[1] + dx * math.sin(a) + dy * math.cos(a))
    kok_o = ona.sahnaga(-3, -80)
    _qol_yoli(ona, 'ong', hd, {0: hd, 12: hd, 16: kok_o, 24: kok_o, 28: hd, 31: hd, 36: hq, 39: hq_t, 47: hq_t, 50: hq, 54: hd, 100: hd})
    ona.bosh(0, {0: 0, 16: 0, 19: 6, 23: 6, 26: 0, 100: 0})
    ona.qara(9, 3).kul(0, 99).gapir(16, 24, qadam=4, kalit=False).gapir(56, 66, qadam=4, kalit=False)
    ch_yol = {0: CH0, 31: CH0, 36: QUY, 50: QUY, 54: CH0, 100: CH0}
    burch = s.bur(0, {0: 0, 36: 0, 39: A, 47: A, 50: 0, 100: 0}, nuqta=(0, 0))
    choynak = f'<g {s.yur(CH0, ch_yol)}><g {burch}>{_choynak(K, yon=-1)}</g></g>'
    ux, uy = -CH_UCH[0] * K, CH_UCH[1] * K
    tip = (QUY[0] + ux * math.cos(a) - uy * math.sin(a), QUY[1] + ux * math.sin(a) + uy * math.cos(a))
    oqim = (f'<path d="M{tip[0]:.1f} {tip[1]:.1f} Q{tip[0] + 3:.1f} {tip[1] + 10:.1f} {P[0] - 2:.1f} {P[1] - 12:.1f}" fill="none" '
            f'stroke="{TANA}" stroke-width="3.4" stroke-linecap="round" {s.korin((39.5, 46), kalit=False)}/>')
    # bola: salom (koʻksida), rahmat (66..76: koʻksida, taʼzim), keyin piyolani olib ichgandek (80..94)
    tazim = s.bur(0, {0: 0, 16: 0, 20: -7, 24: -7, 27: 0, 66: 0, 70: -7, 75: -7, 78: 0, 100: 0}, nuqta=(246, 330))
    kok_b = bola.sahnaga(*_qol_koksida(bola))
    bdam_o, bdam_c = (296, 250), (252, 252)
    lab = bola.yuz_sahnada('ogiz')
    ICH = (lab[0] - 6, lab[1] + 22)
    _qol_yoli(bola, 'ong', bdam_o, {0: bdam_o, 14: bdam_o, 18: kok_b, 26: kok_b, 30: bdam_o, 64: bdam_o, 68: kok_b, 77: kok_b, 80: (P[0] + 14, P[1] - 12),
                                     83: (P[0] + 14, P[1] - 12), 88: (ICH[0] + 14, ICH[1] + 2), 94: (ICH[0] + 14, ICH[1] + 2), 97: bdam_o, 100: bdam_o})
    _qol_yoli(bola, 'ch', bdam_c, {0: bdam_c, 78: bdam_c, 80: (P[0] - 13, P[1] - 10), 83: (P[0] - 13, P[1] - 10), 88: (ICH[0] - 13, ICH[1] + 4),
                                   94: (ICH[0] - 13, ICH[1] + 4), 97: bdam_c, 100: bdam_c})
    p_yol = {0: P, 83: P, 88: ICH, 94: ICH, 97: P, 100: P}
    piyola = (f'<g {s.sur((0, 0), {t_: (q[0] - P[0], q[1] - P[1]) for t_, q in p_yol.items()})}>{_piyola_q(*P, k=1.3)}'
              f'{_bug(s, P[0], P[1] - 22, 50, 70)}{_bug(s, P[0], P[1] - 22, 70, 86)}</g>')
    bola.qara(-8, 2, yol={0: (-9, -2), 30: (-9, -2), 34: (-8, 5), 50: (-8, 5), 54: (-9, -1), 80: (-9, -1), 83: (-6, 6), 100: (-6, 6)})
    bola.kul(66, 80, kalit=True).gapir(18, 26, qadam=4, kalit=False).gapir(66, 76, qadam=4, kalit=False).qatlam('koz_yumuq', (88, 94), kalit=False)
    almash = f'<g transform="translate(165 40)"><g {s.pop(0, 16, kalit=True)}>{_almash_belgi(1.0)}</g></g>'
    marhamat = pufak(132, 70, 52, 46, dum=(-20, 40), ich=_piyola_belgi(), style=s.mayin((56, 72)))
    rahmat = pufak(206, 60, 50, 44, dum=(10, 40), ich=yurak(0, 2, 1.3), style=s.mayin((66, 97)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + f'<g {tazim}>{bola.chiz(qolsiz=("ch", "ong"))}</g>' + _qc_stol()
                 + oqim + piyola + f'<g {tazim}>{bola.qol_svg("ch")}{bola.qol_svg("ong")}</g>' + choynak + ona.qol_svg('ong')
                 + almash + marhamat + rahmat)
