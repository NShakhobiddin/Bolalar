"""72–96 oylikdan boshlanadigan oʻyinlar: a_xarita, a_kundalik, a_navbat_oqish, a_zar_hisob, a_sakrab_sanash,
q_xato_dost, j_tejash, j_oila_kengash.
Bola 6–8 yoshda: `Ogil` (sariq kiyimda) BK oʻlchamda; opasi `Qiz` (Jamiyat koʻylakda).
Rasm oʻzbek va rus tilida bir xil: soʻz va harf yozilmaydi; xaritadagi «X» — belgi (ikki chiziq)."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _sorov_belgi
from .y24_36 import _quyosh, _mushuk_belgi
from .y36_48 import _qol_yoli, _koz_ostida, _sy_odamlar, _sy_stol, _zar, _yulduz, _qc_odamlar, _qc_stol, _buvi_yuz
from .y48_60 import _bola, _ortoq, _chapaklar, _ovoz, _yurish_bolak
from .y60_72 import _lupa, _ruchka, _daftar, _yozuv, _oy_yarim, _yd_bet_tik

BK = 1.0


def _uzunlik(nuqtalar):
    return sum(math.dist(a, b) for a, b in zip(nuqtalar, nuqtalar[1:]))


def _chiziq(s, nuqtalar, a, b, rang=SIYOH, eni=2.2):
    """Qalam bilan chizilayotgan siniq chiziq: a..b oraligʻida boshidan oxirigacha paydo boʻladi."""
    L = _uzunlik(nuqtalar) + 1
    d = f'M{nuqtalar[0][0]:.1f} {nuqtalar[0][1]:.1f}' + ''.join(f' L{x:.1f} {y:.1f}' for x, y in nuqtalar[1:])
    st = s.harakat(f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:0px',
                   {0: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:{L:.1f}px', a: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:{L:.1f}px',
                    b: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:0px', 100: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:0px'}, ease='linear')
    return (f'<path d="{d}" fill="none" stroke="{rang}" stroke-width="{eni}" stroke-linecap="round" stroke-linejoin="round" {st}/>')


def _yol_nuqtalari(nuqtalar, a, b, bolak=8):
    """Chiziq boʻylab qalam uchining vaqt boʻyicha oʻrni: {t: (x, y)} (mahalliy)."""
    L = _uzunlik(nuqtalar)
    nat = {}
    for i in range(bolak + 1):
        q = L * i / bolak
        for p0, p1 in zip(nuqtalar, nuqtalar[1:]):
            d = math.dist(p0, p1)
            if q <= d + 1e-6:
                u = q / d if d else 0
                nat[round(a + (b - a) * i / bolak, 2)] = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)
                break
            q -= d
    return nat


def _doira_nuq(cx, cy, r, n=14, bosh=-90):
    return [(cx + r * math.cos(math.radians(bosh + 360 * i / n)), cy + r * math.sin(math.radians(bosh + 360 * i / n))) for i in range(n + 1)]


# ---------------- a_xarita: Xazina xaritasi ----------------
# Xona xaritasi (yuqoridan): devorlar, pastki devorda eshik oraligʻi, karavot, stol, divan, gul tuvagi.

XR_DEVOR_ONA = [(0, -30), (-40, -30), (-40, 30), (4, 30)]
XR_DEVOR_BOLA = [(20, 30), (40, 30), (40, -30), (0, -30)]
XR_KARAVOT = [(-36, -26), (-14, -26), (-14, -2), (-36, -2), (-36, -26)]
XR_GUL = _doira_nuq(-30, 21, 5, 10)
XR_STOL = _doira_nuq(14, -12, 8, 12)
XR_DIVAN = [(26, 2), (35, 2), (35, 24), (26, 24)]


def _xarita(s, vaqt, x_belgi=None, qalinlik=1.0):
    """Xona xaritasi (mahalliy, markazi 0, 0): qogʻoz, chiziqlar vaqt boʻyicha chiziladi; tepa devorda deraza.
    vaqt: {'devor_ona': (a, b), ...}; berilmagani tayyor holda. x_belgi: (x, y, a) — «X» belgisi a da paydo boʻladi."""
    e = 2.2 * qalinlik
    v = lambda k: vaqt.get(k, (0, 0.01))
    nat = f'<rect x="-48" y="-38" width="96" height="76" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="{1.8 * qalinlik:.2f}"/>'
    to = lambda k, ich: f'<g {s.mayin((v(k)[1], 99.98), otish=3)}>{ich}</g>'
    nat += to('karavot', f'<rect x="-36" y="-26" width="22" height="24" fill="{AQL_FON}"/>')
    nat += to('stol', f'<circle cx="14" cy="-12" r="8" fill="{QUYOSH_OCH}"/>')
    nat += to('divan', f'<rect x="26" y="2" width="9" height="22" fill="{QALB_FON}"/>')
    nat += to('gul', f'<circle cx="-30" cy="21" r="5" fill="{MUHIT}"/>')
    nat += _chiziq(s, XR_DEVOR_ONA, *v('devor_ona'), eni=e * 1.3) + _chiziq(s, XR_DEVOR_BOLA, *v('devor_bola'), eni=e * 1.3)
    nat += f'<g {s.mayin((v("devor_bola")[1], 99.98), otish=3)}><rect x="4" y="-32.5" width="16" height="5" fill="{AQL_FON}" stroke="{AQL}" stroke-width="{1.2 * qalinlik:.2f}"/></g>'
    nat += _chiziq(s, XR_KARAVOT, *v('karavot'), rang=AQL, eni=e) + to('karavot', f'<rect x="-33" y="-23" width="16" height="6" rx="2" fill="{OQ}" stroke="{AQL}" stroke-width="{e * 0.7:.2f}"/>')
    nat += _chiziq(s, XR_STOL, *v('stol'), rang=TOPCHA, eni=e) + _chiziq(s, XR_DIVAN, *v('divan'), rang=ANOR, eni=e)
    nat += _chiziq(s, XR_GUL, *v('gul'), rang=UYCHA, eni=e)
    if x_belgi:
        x, y, a = x_belgi
        nat += (f'<g {s.pop(a, 99.98)}><path d="M{x - 5} {y - 5} L{x + 5} {y + 5} M{x + 5} {y - 5} L{x - 5} {y + 5}" stroke="{ANOR}" '
                f'stroke-width="{3.4 * qalinlik:.2f}" stroke-linecap="round"/></g>')
    return nat


XR_M, XR_YS = (168, 226), 0.45
XR_LUPA, XR_LR, XR_LK = (150, 72), 52, 1.02


def _xr_sahnada(p):
    return (XR_M[0] + p[0], XR_M[1] + p[1] * XR_YS)


@sahna('a_xarita', 1)
def a_xarita_1():
    """Xona xaritasini birga chizish: stolda qogʻoz. Ona devorning chap va tepa yarmini, bola oʻng yarmini bir
    vaqtda chizadi (pastki devorda eshik oraligʻi qoladi). Keyin ona karavot va gul tuvagini, bola stol va divanni
    chizadi. Lupada xarita yuqoridan koʻrinadi; oxirida ikkalasi bir-biriga qarab kuladi."""
    s = Sahna(14)
    ona, bola = _sy_odamlar(s, BX=240, OX=56)
    vaqt = {'devor_ona': (4, 24), 'devor_bola': (6, 26), 'karavot': (32, 44), 'gul': (48, 54), 'stol': (32, 42), 'divan': (46, 56)}
    ona_ish = [(XR_DEVOR_ONA, vaqt['devor_ona']), (XR_KARAVOT, vaqt['karavot']), (XR_GUL, vaqt['gul'])]
    bola_ish = [(XR_DEVOR_BOLA, vaqt['devor_bola']), (XR_STOL, vaqt['stol']), (XR_DIVAN, vaqt['divan'])]

    def qol_yoli(ishlar, dam):
        yol = {0: dam}
        for nuq, (a, b) in ishlar:
            p = _xr_sahnada(nuq[0])
            yol[a - 3] = (p[0] - 3, p[1] - 12)
            for t, q in _yol_nuqtalari(nuq, a, b, bolak=max(4, int(_uzunlik(nuq) / 12))).items():
                qs = _xr_sahnada(q)
                yol[t] = (qs[0] - 3, qs[1] - 6)
            p = _xr_sahnada(nuq[-1])
            yol[b + 2] = (p[0] - 3, p[1] - 12)
        yol[max(yol) + 4] = dam
        yol[100] = dam
        return yol
    dam_o, dam_b = (100, 250), (222, 252)
    _qol_yoli(ona, 'ong', dam_o, qol_yoli(ona_ish, dam_o))
    _qol_yoli(bola, 'ch', dam_b, qol_yoli(bola_ish, dam_b), tomon='tashqi')
    bola.qol('ong', _koz_ostida(bola, 'ong', (276, 252)), tomon='past')
    qalam_o = ona.kaftda('ong', _ruchka(1.0), siljish=(4 / ona.k, 4 / ona.k))
    qalam_b = bola.kaftda('ch', _ruchka(1.0), siljish=(4 / bola.k, 4 / bola.k))
    ona.qara(8, 8, yol={0: (8, 8), 60: (8, 8), 64: (9, 1), 100: (9, 1)}).kul(0, 99).gapir(28, 34, qadam=3, kalit=False)
    bola.qara(-6, 9, yol={0: (-6, 9), 60: (-6, 9), 64: (-9, 1), 100: (-9, 1)}).kul(0, 99).qatlam('ogiz_til', (34, 56), kalit=False)
    stol = f'<g transform="translate({XR_M[0]} {XR_M[1]}) scale(1 {XR_YS})">{_xarita(s, vaqt)}</g>'
    lupa = _lupa(s, XR_LUPA, XR_LR, f'<g transform="scale({XR_LK})">{_xarita(s, vaqt, qalinlik=0.85)}</g>', (XR_M[0], XR_M[1] - 10))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + stol + lupa
                 + ona.qol_svg('ong') + qalam_o + bola.qol_svg('ch') + qalam_b + bola.qol_svg('ong')
                 + chaqna(s, [(XR_LUPA[0] + 44, XR_LUPA[1] - 40, 0.6), (XR_LUPA[0] - 46, XR_LUPA[1] - 36, 0.5)], 62, 80))


def _sandiq(k=1.0):
    """Xazina sandiqchasi: (0, 0) — tagi oʻrtasi."""
    return (f'<g transform="scale({k})"><rect x="-13" y="-14" width="26" height="14" rx="2" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-13 -14 Q-13 -24 0 -24 Q13 -24 13 -14 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-6 -14 V0 M6 -14 V0" stroke="{SIYOH}" stroke-width="1.4" opacity="0.5"/>'
            f'<rect x="-3" y="-17" width="6" height="7" rx="1.5" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.5"/></g>')


def _xona_fon():
    """Xona: pol va devor ostidagi taxta."""
    return (f'<rect x="-4" y="{YER - 4}" width="{ENI + 8}" height="{BOYI - YER + 8}" fill="{TANA_FON}"/>'
            f'<path d="M-4 {YER - 4} H{ENI + 4}" stroke="{SIYOH}" stroke-width="2.2"/>')


def _divan(x0, x1, y=YER):
    """Divan (yon tomondan emas, old tomondan): (x0..x1) — eni, y — pol."""
    w = x1 - x0
    return (f'<rect x="{x0}" y="{y - 74}" width="{w}" height="44" rx="12" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x0 + 6}" y="{y - 44}" width="{w - 12}" height="26" rx="6" fill="{QALB_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x0 - 4}" y="{y - 58}" width="16" height="48" rx="7" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x1 - 12}" y="{y - 58}" width="16" height="48" rx="7" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{x0 + 6} {y - 10} V{y} M{x1 - 6} {y - 10} V{y}" stroke="{SIYOH}" stroke-width="4" stroke-linecap="round"/>')


def _tumba_gul(x, ust):
    """Gul tuvagi past tumba ustida: x — oʻrtasi, ust — tumba usti."""
    tumba = (f'<rect x="{x - 28}" y="{ust}" width="56" height="{YER - ust}" rx="3" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
             f'<path d="M{x - 22} {ust + 12} H{x + 22}" stroke="{SIYOH}" stroke-width="1.6" opacity="0.4"/>'
             f'<circle cx="{x}" cy="{ust + 26}" r="2.4" fill="{SIYOH}"/>')
    barg = ''.join(f'<path d="M{x} {ust - 30} Q{x + dx * 0.4:.1f} {ust - 30 - dy * 0.7:.1f} {x + dx} {ust - 30 - dy} Q{x + dx * 0.9:.1f} {ust - 30 - dy * 0.4:.1f} {x} {ust - 30} Z" '
                   f'fill="{MUHIT if i % 2 else UYCHA}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
                   for i, (dx, dy) in enumerate(((-34, 40), (34, 44), (-22, 66), (24, 70), (-6, 84), (8, 80))))
    tuvak = f'<path d="M{x - 17} {ust - 32} H{x + 17} L{x + 13} {ust} H{x - 13} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
    return tumba, barg + tuvak


@sahna('a_xarita', 2)
def a_xarita_2():
    """Xazinani topish: ona sandiqchani gul tuvagi ortiga yashiradi, bola esa koʻzini yumib turadi. Bola
    koʻzini ochib, qoʻlidagi xaritaga qaraydi — lupada xarita, gul turgan joyda «X». Bola gul tomon yuradi,
    tuvak ortidan sandiqchani topib, baland koʻtaradi; ona chapak chaladi."""
    s = Sahna(14)
    GX, UST = 232, 198
    OX, CX, DX = 290, 66, 114
    tumba, gul = _tumba_gul(GX, UST)
    yashir = (GX - 6, UST)                    # sandiqcha tagi (tuvak ortida)
    ona = Ona(s, OX, k=0.86, holat='tik')
    ko = lambda v: _koz_ostida(ona, 'ch', v)
    _chapaklar(ona, [(76, 92, 3)], y=-74, keng=18, kalit='birga',
               ust={'ch': {0: ko((yashir[0] + 4, yashir[1] - 30)), 3: ko((yashir[0] + 4, yashir[1] - 30)),
                           9: ko((yashir[0] + 2, yashir[1] - 12)), 12: ko((yashir[0] + 2, yashir[1] - 12)), 17: 'dam'}})
    ona_sandiq = f'<g {s.korin((0, 11), kalit=False)}>' + ona.kaftda('ch', f'<g transform="translate(0 {14 / ona.k:.1f})">{_sandiq(1 / ona.k)}</g>') + '</g>'
    ona.qara(-6, 4, yol={0: (-4, 6), 14: (-4, 6), 18: (-8, 0), 100: (-8, 0)}).kul(0, 99).gapir(18, 24, qadam=3, kalit=False)
    bola = _bola(s, CX)
    yur = _yurish_bolak(s, bola, [(28, 54, DX, 7)], kalit_dx=DX)
    xarita_qol = (-8, -70)
    bola.qol('ch', xarita_qol)
    ush = _koz_ostida(bola, 'ong', (yashir[0] - DX - 4, yashir[1] - 12))
    tepa = (34, -122)
    bola.qol('ong', tepa, {0: (6, -122), 14: (6, -122), 18: 'dam', 55: 'dam', 59: ush, 63: ush, 70: tepa, 96: tepa, 99: 'dam', 100: 'dam'})
    bola.qatlam('koz_yumuq', (0, 15), kalit=False)
    bola.qara(-2, 8, yol={0: (-2, 8), 14: (-2, 8), 17: (-3, 10), 26: (-3, 10), 28: (5, 0), 54: (5, 0), 56: (7, 6), 64: (7, 6), 68: (4, -5), 100: (4, -5)}).kul(16, 99)
    bola.qatlam('ogiz_ochiq', (64, 78), kalit=False)
    qogoz = (f'<rect x="-15" y="-11" width="30" height="22" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="{1.6 / bola.k:.2f}"/>'
             f'<path d="M-11 -7 H11 V7 H3 M-3 7 H-11 Z" fill="none" stroke="{SIYOH}" stroke-width="1"/>'
             f'<path d="M-9 3 L-5 7 M-5 3 L-9 7" stroke="{ANOR}" stroke-width="1.4" stroke-linecap="round"/>')
    xarita_qolda = bola.kaftda('ch', f'<g transform="translate(4 6)">{qogoz}</g>')
    bola_sandiq = f'<g {s.korin((63, 99.98))}>' + bola.kaftda('ong', f'<g transform="translate(0 2)">{_sandiq(0.95)}</g>') + '</g>'
    lupa_m = (CX - 16, 50)
    lupa = (f'<g {s.mayin((15, 99.98), otish=3)}>'
            + _lupa(s, lupa_m, 38, f'<g transform="scale(0.76)">{_xarita(s, {}, x_belgi=(-30, 21, 17))}</g>', lupa_m)
            + '</g>')
    sandiq_yashirin = f'<g {s.korin((11, 63), kalit=False)}><g transform="translate({yashir[0]} {yashir[1]})">{_sandiq(0.95)}</g></g>'
    return s.svg(_xona_fon() + deraza(96, 150, 76, 80) + _divan(262, 340) + tumba + sandiq_yashirin + gul
                 + soya(OX, 40) + ona.chiz() + ona_sandiq
                 + f'<g {yur}>{soya(CX, 30)}{bola.chiz()}{xarita_qolda}{bola_sandiq}{lupa}</g>'
                 + chaqna(s, [(yashir[0] - 6, 120, 0.7), (yashir[0] + 22, 100, 0.6)], 70, 92))


def _parda(x0, x1, y0, y1, rang=JAMIYAT_FON):
    """Osilib turgan parda: x0..x1, tepada halqalar, burmalar."""
    w = x1 - x0
    burma = ''.join(f'<path d="M{x0 + w * i / 4:.1f} {y0 + 6} V{y1 - 4}" stroke="{SIYOH}" stroke-width="1.4" opacity="0.35"/>' for i in (1, 2, 3))
    return (f'<path d="M{x0} {y0} H{x1} V{y1} Q{x1 - w / 4} {y1 + 4} {x0 + w / 2} {y1} Q{x0 + w / 4} {y1 + 4} {x0} {y1} Z" fill="{rang}" '
            f'stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>' + burma)


@sahna('a_xarita', 3)
def a_xarita_3():
    """Endi bola yashiradi: ona koʻzini yumib turadi, bola sandiqchani deraza tokchasiga, parda ortiga qoʻyadi va
    chetga chiqib kulib turadi. Ona xaritaga qaraydi — lupada deraza yonida «X». Ona deraza tomon yuradi, pardani
    surib sandiqchani topadi va koʻtaradi; bola sakrab chapak chaladi."""
    s = Sahna(14)
    WX, SILL = 196, 172
    PX0, PX1 = 218, 252                       # oʻng parda (surilganda oʻng chetga yigʻiladi)
    yashir = (230, SILL)
    OX, DX = 62, 98
    CX, CDX = 262, 40
    ona = Ona(s, OX, k=0.86, holat='tik')
    yur_o = _yurish_bolak(s, ona, [(28, 52, DX, 6)], kalit_dx=DX)
    ko = lambda v: _koz_ostida(ona, 'ong', (v[0] - DX, v[1]))
    koz = ko((OX + DX + 10, 104))
    tepa = ko((OX + DX + 34, 104))
    ona.qol('ong', tepa, {0: koz, 14: koz, 18: 'dam', 52: 'dam', 55: ko((PX0 + 4, 150)), 58: ko((PX0 + 4, 150)), 63: ko((PX0 + 22, 150)),
                          65: ko((PX0 + 22, 150)), 68: ko((yashir[0], SILL - 12)), 71: ko((yashir[0], SILL - 12)), 77: tepa, 96: tepa, 99: 'dam', 100: 'dam'})
    ona.qol('ch', (-14, -72))
    ona.qatlam('koz_yumuq', (0, 15), kalit=False)
    ona.qara(-2, 8, yol={0: (-2, 8), 14: (-2, 8), 17: (-3, 10), 26: (-3, 10), 28: (6, 0), 52: (6, 0), 54: (8, 2), 72: (8, 2), 76: (5, -4), 100: (5, -4)})
    ona.kul(16, 99).qatlam('ogiz_ochiq', (66, 78), kalit=False)
    qogoz = (f'<rect x="-15" y="-11" width="30" height="22" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="{1.6 / ona.k:.2f}"/>'
             f'<path d="M-11 -7 H11 V7 H3 M-3 7 H-11 Z" fill="none" stroke="{SIYOH}" stroke-width="1"/>'
             f'<path d="M2 -6 L6 -2 M6 -6 L2 -2" stroke="{ANOR}" stroke-width="1.4" stroke-linecap="round"/>')
    xarita_qolda = ona.kaftda('ch', f'<g transform="translate(-2 8)">{qogoz}</g>')
    ona_sandiq = f'<g {s.korin((70, 99.98))}>' + ona.kaftda('ong', f'<g transform="translate(0 {3 / ona.k:.1f})">{_sandiq(0.95 / ona.k)}</g>') + '</g>'
    lupa_m = (OX - 30, 36)
    lupa = (f'<g {s.mayin((15, 99.98), otish=3)}>'
            + _lupa(s, lupa_m, 29, f'<g transform="scale(0.58)">{_xarita(s, {}, x_belgi=(12, -22, 17))}</g>', lupa_m) + '</g>')
    # bola: sandiqchani parda ortiga qoʻyadi (2..12), oʻngga chiqadi (16..28), soʻng sakrab chapak chaladi
    bola = _bola(s, CX)
    yur_b = _yurish_bolak(s, bola, [(16, 28, CDX, 3)], kalit_dx=CDX)
    bk = lambda v: _koz_ostida(bola, 'ch', v)
    _chapaklar(bola, [(76, 94, 4)], y=-80, keng=16, kalit='birga',
               ust={'ch': {0: bk((yashir[0] + 2, SILL - 34)), 3: bk((yashir[0] + 2, SILL - 34)), 9: bk((yashir[0] + 2, SILL - 14)),
                           12: bk((yashir[0] + 2, SILL - 14)), 16: 'dam'}})
    bola.qara(-6, 2, yol={0: (-6, 4), 14: (-6, 4), 18: (-8, 0), 100: (-8, 0)}).kul(0, 99).qatlam('ogiz_ochiq', (20, 40), kalit=False)
    bola_sandiq = f'<g {s.korin((0, 11), kalit=False)}>' + bola.kaftda('ch', f'<g transform="translate(0 12)">{_sandiq(0.95)}</g>') + '</g>'
    sakra = s.sakra(76, 94, dy=-10)
    sandiq_yashirin = f'<g {s.korin((11, 70), kalit=False)}><g transform="translate({yashir[0]} {yashir[1]})">{_sandiq(0.95)}</g></g>'
    sur = s.harakat(T('scaleX(0.36)'), {0: T('none'), 55: T('none'), 63: T('scaleX(0.36)'), 99: T('scaleX(0.36)'), 100: T('none')}, nuqta=(PX1, 0))
    parda_ch = _parda(WX - 56, WX - 22, 80, 238)
    parda_ong = f'<g {sur}>{_parda(PX0, PX1, 80, 238)}</g>'
    karniz = f'<path d="M{WX - 62} 80 H{WX + 62}" stroke="{TOPCHA}" stroke-width="5" stroke-linecap="round"/>'
    return s.svg(_xona_fon() + _divan(-30, 64) + deraza(WX, SILL, 76, 80) + sandiq_yashirin + karniz + parda_ch + parda_ong
                 + f'<g {yur_b}><g {sakra}>{soya(CX, 30)}{bola.chiz()}{bola_sandiq}</g></g>'
                 + f'<g {yur_o}>{soya(OX, 40)}{ona.chiz()}{xarita_qolda}{ona_sandiq}{lupa}</g>'
                 + chaqna(s, [(yashir[0] - 22, 70, 0.7), (yashir[0] + 4, 52, 0.6)], 74, 94))


# ---------------- a_kundalik: Rasmli kundalik ----------------
# Daftar stolda (bola oldida), oʻng betida bugungi voqea: bogʻda toʻp oʻynadik (yer, daraxt, quyosh, toʻp);
# ostida bitta qator qoʻlyozma (soʻzsiz). Lupada oʻng bet kattalashgan.

KD_D = (204, 240)                 # daftar stolda (markazi)
KD_BET = (17, 0)                  # oʻng bet markazi (daftar ichida)
KD_LUPA, KD_LR, KD_LK = (150, 76), 54, 2.0
KD_YER = [(-14, 3), (14, 3)]
KD_TANA = [(-8, 3), (-8, -5)]
KD_TOJ = _doira_nuq(-8, -9.5, 5, 12, bosh=90)
KD_QUYOSH = _doira_nuq(9, -15, 3.2, 10)
KD_TOP = _doira_nuq(5, -0.5, 2.8, 10)
KD_QATOR1, KD_QATOR2 = [(-14, 10), (12, 10)], [(-14, 16), (-2, 16)]


def _kd_bet(s, vaqt, yozuv=None):
    """Bugungi bet (oʻng bet ichida, markazi 0, 0): rasm chiziqlari vaqt boʻyicha; yozuv: ((a, b), (a, b)) — ikki
    qatorli bitta gap shu oraliqlarda yoziladi."""
    v = lambda k: vaqt.get(k, (0, 0.01))
    to = lambda k, ich: f'<g {s.mayin((v(k)[1], 99.98), otish=2)}>{ich}</g>'
    e = 0.9
    nat = (to('yer', f'<path d="M-15 3 H15 V5 H-15 Z" fill="{MUHIT}" opacity="0.6"/>')
           + to('toj', f'<circle cx="-8" cy="-9.5" r="5" fill="{UYCHA}"/>') + to('quyosh', f'<circle cx="9" cy="-15" r="3.2" fill="{QUYOSH}"/>')
           + to('top', f'<circle cx="5" cy="-0.5" r="2.8" fill="{ANOR}"/>'))
    nat += (_chiziq(s, KD_YER, *v('yer'), rang=MUHIT, eni=e) + _chiziq(s, KD_TANA, *v('tana'), rang=TOPCHA, eni=e * 1.4)
            + _chiziq(s, KD_TOJ, *v('toj'), rang=SIYOH, eni=e * 0.8) + _chiziq(s, KD_QUYOSH, *v('quyosh'), rang=SIYOH, eni=e * 0.8)
            + _chiziq(s, KD_TOP, *v('top'), rang=SIYOH, eni=e * 0.8))
    if yozuv:
        (a1, b1), (a2, b2) = yozuv
        nat += _yozuv(s, KD_QATOR1[0][0], KD_QATOR1[0][1], KD_QATOR1[1][0] - KD_QATOR1[0][0], a1, b1, rang=SIYOH, eni=1.0)
        nat += _yozuv(s, KD_QATOR2[0][0], KD_QATOR2[0][1], KD_QATOR2[1][0] - KD_QATOR2[0][0], a2, b2, rang=SIYOH, eni=1.0)
    return nat


def _kd_kecha_bet():
    """Kechagi bet (chap bet): yomgʻir va soyabon rasmi, ostida qator."""
    tomchi = ''.join(f'<path d="M{x} {y} l-1 2.4" stroke="{AQL}" stroke-width="0.9" stroke-linecap="round"/>' for x, y in ((-10, -16), (-4, -18), (3, -17), (10, -15), (-12, -9), (11, -8)))
    soyabon = (f'<path d="M-8 -6 Q0 -16 8 -6 Q4 -8 0 -6 Q-4 -8 -8 -6 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="0.7"/>'
               f'<path d="M0 -6 V2 Q0 4 -2 3" fill="none" stroke="{SIYOH}" stroke-width="0.8"/>')
    yoz = ''.join(f'<path d="M-14 {y} ' + ''.join(f'l2 {(-1.2 if i % 2 else 1)}' for i in range(n)) + f'" fill="none" stroke="{KULRANG}" stroke-width="0.9"/>'
                  for y, n in ((10, 13), (16, 6)))
    return tomchi + soyabon + yoz


def _kd_ikkala(s, ich_ong):
    """Daftar stolda va oʻng beti lupada. ich_ong — chaqiriladigan funksiya (har safar yangi chizma)."""
    stol = f'<g transform="translate({KD_D[0]} {KD_D[1]}) scale(1 0.5)">{_daftar(ich_chap=_kd_kecha_bet(), ich_ong=ich_ong())}</g>'
    nishon = (KD_D[0] + KD_BET[0], KD_D[1] - 4)
    lupa = _lupa(s, KD_LUPA, KD_LR, f'<g transform="scale({KD_LK}) translate({-KD_BET[0]} {-KD_BET[1]})">{_daftar(ich_chap=_kd_kecha_bet(), ich_ong=ich_ong())}</g>', nishon)
    return stol + lupa


def _kd_qalam_yoli(ishlar, dam):
    """Bola qalami: ishlar [(nuqtalar, a, b)] — bet ichidagi chiziqlar. Qaytaradi: {t: sahna nuqtasi}."""
    sahna_ = lambda p: (KD_D[0] + KD_BET[0] + p[0], KD_D[1] + (KD_BET[1] + p[1]) * 0.5)
    yol = {0: dam}
    for nuq, a, b in ishlar:
        p = sahna_(nuq[0])
        yol[a - 2] = (p[0] - 3, p[1] - 10)
        for t, q in _yol_nuqtalari(nuq, a, b, bolak=6).items():
            qs = sahna_(q)
            yol[t] = (qs[0] - 3, qs[1] - 6)
        p = sahna_(nuq[-1])
        yol[b + 1.5] = (p[0] - 3, p[1] - 10)
    yol[max(yol) + 4] = dam
    yol[100] = dam
    return yol


def _kechki_deraza(x0, y0, w=40, h=40):
    """Kechki deraza: toʻq osmon, oy va yulduzlar."""
    yul = ''.join(f'<g transform="translate({x0 + dx} {y0 + dy}) scale(0.42)">{_yulduz(1.0)}</g>' for dx, dy in ((10, 9), (30, 28), (30, 9)))
    return (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            + _oy_yarim(x0 + 12, y0 + 26, 6.5) + yul
            + f'<path d="M{x0 + w / 2} {y0} V{y0 + h}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{x0 - 5}" y="{y0 + h}" width="{w + 10}" height="6" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>')


@sahna('a_kundalik', 1)
def a_kundalik_1():
    """Kechqurun (derazada oy va yulduzlar) bola daftarining yangi betiga kunning bitta voqeasini chizadi.
    Avval eslaydi — pufakda bogʻda toʻp oʻynagani; soʻng lupada bet ustida yer, daraxt, quyosh va toʻp birma-bir
    chiziladi. Chap betda kechagi rasm (yomgʻir, soyabon). Ona yonida kuzatib, oxirida maqtaydi."""
    s = Sahna(15)
    ona, bola = _sy_odamlar(s, BX=262, OX=56)
    vaqt = {'yer': (22, 28), 'tana': (30, 34), 'toj': (35, 46), 'quyosh': (50, 58), 'top': (62, 70)}
    ishlar = [(KD_YER, *vaqt['yer']), (KD_TANA, *vaqt['tana']), (KD_TOJ, *vaqt['toj']), (KD_QUYOSH, *vaqt['quyosh']), (KD_TOP, *vaqt['top'])]
    dam_b = (240, 254)
    _qol_yoli(bola, 'ch', dam_b, _kd_qalam_yoli(ishlar, dam_b), tomon='tashqi')
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 252)), tomon='past')
    qalam = bola.kaftda('ch', _ruchka(1.0), siljish=(4 / bola.k, 4 / bola.k))
    bola.qara(-4, -6, yol={0: (-4, -6), 18: (-4, -6), 21: (-5, 9), 100: (-5, 9)}).kul(0, 99).qatlam('ogiz_til', (24, 72), kalit=False)
    ona.qara(9, 7, yol={0: (9, 7), 80: (9, 7), 83: (10, 2), 100: (10, 2)}).kul(0, 99).gapir(84, 94, qadam=4, kalit=False)
    ona.qol('ong', _koz_ostida(ona, 'ong', (112, 254)), tomon='past')
    esdalik = (f'<path d="M-24 12 H24" stroke="{MUHIT}" stroke-width="4" stroke-linecap="round"/>'
               f'<rect x="-15" y="-2" width="4" height="14" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.4"/>'
               f'<circle cx="-13" cy="-6" r="9" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.6"/>'
               f'<circle cx="16" cy="-10" r="5" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.4"/>'
               f'<circle cx="7" cy="6" r="5" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.4"/>')
    pufak_ = pufak(280, 44, 70, 50, dum=(-12, 42), ich=esdalik, style=s.mayin((3, 20), kalit=False, otish=3))
    return s.svg(_kechki_deraza(6, 4) + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + _kd_ikkala(s, lambda: _kd_bet(s, vaqt)) + ona.qol_svg('ong') + bola.qol_svg('ch') + qalam + bola.qol_svg('ong')
                 + pufak_ + chaqna(s, [(KD_LUPA[0] + 46, KD_LUPA[1] - 40, 0.6)], 74, 90))


def _qizil_ruchka_taqiq(k=1.0):
    """Qizil ruchka ustidan ingichka taqiq doirasi: tuzatmang (pufak uchun)."""
    ruchka = (f'<g transform="rotate(35)"><rect x="-3" y="-15" width="6" height="22" rx="2" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.6"/>'
              f'<path d="M-3 7 L0 13 L3 7 Z" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/></g>')
    return (f'<g transform="scale({k})">{ruchka}<circle r="15" fill="none" stroke="{SIYOH}" stroke-width="2.4"/>'
            f'<path d="M-10.6 -10.6 L10.6 10.6" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round"/></g>')


@sahna('a_kundalik', 2)
def a_kundalik_2():
    """Rasm ostiga bitta gap: bola lupada koʻrinib turgan bet pastiga ikki qator qoʻlyozma yozadi (soʻzsiz). Ona
    tuzatmaydi — pufakida qizil ruchka ustidan chiziq va yurak: imlo xatosiga hozircha qaralmaydi, maqtaladi."""
    s = Sahna(14)
    ona, bola = _sy_odamlar(s, BX=262, OX=56)
    yozuv = ((8, 30), (33, 42))
    ishlar = [(KD_QATOR1, *yozuv[0]), (KD_QATOR2, *yozuv[1])]
    dam_b = (240, 254)
    _qol_yoli(bola, 'ch', dam_b, _kd_qalam_yoli(ishlar, dam_b), tomon='tashqi')
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 252)), tomon='past')
    qalam = bola.kaftda('ch', _ruchka(1.0), siljish=(4 / bola.k, 4 / bola.k))
    bola.qara(-5, 9, yol={0: (-5, 9), 46: (-5, 9), 50: (-10, 1), 100: (-10, 1)}).kul(0, 99).qatlam('ogiz_til', (6, 44), kalit=False)
    ona.qara(9, 7, yol={0: (9, 7), 46: (9, 7), 50: (10, 1), 100: (10, 1)}).kul(0, 99).gapir(52, 66, qadam=4, kalit=False)
    ona.qol('ong', _koz_ostida(ona, 'ong', (112, 254)), tomon='past')
    ich = f'<g transform="translate(-13 0)">{_qizil_ruchka_taqiq(0.9)}</g>' + yurak(16, 0, 1.0)
    pufak_ = pufak(58, 40, 76, 50, dum=(6, 40), ich=ich, style=s.mayin((48, 99.98), otish=3))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + _kd_ikkala(s, lambda: _kd_bet(s, {}, yozuv=yozuv)) + ona.qol_svg('ong') + bola.qol_svg('ch') + qalam + bola.qol_svg('ong')
                 + pufak_ + chaqna(s, [(KD_LUPA[0] + 46, KD_LUPA[1] - 40, 0.6)], 50, 66))


def _kd_belgi(tur):
    """Kundalik betidagi rasm (tik bet uchun, markazi 0, 0, taxminan 28x22)."""
    if tur == 'yomgir':
        tomchi = ''.join(f'<path d="M{x} {y} l-1.6 3.6" stroke="{AQL}" stroke-width="1.6" stroke-linecap="round"/>' for x, y in ((-12, -10), (-5, -12), (5, -12), (12, -9)))
        return (tomchi + f'<path d="M-11 0 Q0 -14 11 0 Q5.5 -3 0 0 Q-5.5 -3 -11 0 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/>'
                f'<path d="M0 0 V9 Q0 11.5 -3 10.5" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>')
    if tur == 'bog':
        return (f'<path d="M-14 8 H14" stroke="{MUHIT}" stroke-width="3" stroke-linecap="round"/>'
                f'<rect x="-10" y="-1" width="3" height="9" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1"/>'
                f'<circle cx="-8.5" cy="-5" r="6.5" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.3"/>'
                f'<circle cx="10" cy="-8" r="3.6" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.2"/>'
                f'<circle cx="5" cy="4" r="3.6" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.2"/>')
    if tur == 'mushuk':
        return _mushuk_belgi(0.36)
    if tur == 'buvi':
        return _buvi_yuz(0.62)
    if tur == 'tort':
        return (f'<rect x="-11" y="-2" width="22" height="11" rx="2" fill="{QALB_FON}" stroke="{SIYOH}" stroke-width="1.4"/>'
                f'<path d="M-11 2 Q-7 5 -3.5 2 Q0 5 3.5 2 Q7 5 11 2" fill="none" stroke="{OQ}" stroke-width="1.8"/>'
                f'<rect x="-1.2" y="-9" width="2.4" height="7" fill="{AQL}" stroke="{SIYOH}" stroke-width="0.9"/>'
                f'<path d="M0 -14 Q2.4 -11 0 -9.5 Q-2.4 -11 0 -14 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="0.9"/>')
    # 'gul'
    gul = ''.join(f'<circle cx="{6 * math.cos(math.radians(a)):.1f}" cy="{-4 + 6 * math.sin(math.radians(a)):.1f}" r="3.6" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="1"/>' for a in range(0, 360, 72))
    return (f'<path d="M0 2 V11 M0 7 Q5 4 7 7" fill="none" stroke="{UYCHA}" stroke-width="2" stroke-linecap="round"/>'
            + gul + f'<circle cx="0" cy="-4" r="3" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1"/>')


def _kalendar(s, x, y, kalit_t):
    """Devordagi hafta kalendari: yetti katak, yettinchisi (dam olish kuni) sariq va ustida ochiq kitob."""
    katak = ''.join(f'<rect x="{x + 6 + i * 11}" y="{y + 14}" width="9" height="9" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.3"/>' for i in range(7))
    kitob = (f'<path d="M-8 -3 Q-4 -6 0 -3 Q4 -6 8 -3 V5 Q4 2 0 5 Q-4 2 -8 5 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/>'
             f'<path d="M0 -3 V5" stroke="{SIYOH}" stroke-width="1.2"/>')
    return (f'<rect x="{x}" y="{y}" width="89" height="30" rx="3" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2"/>'
            + ''.join(f'<circle cx="{x + cx}" cy="{y}" r="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4"/>' for cx in (16, 44, 72))
            + katak
            + f'<g {_puls_k(s, kalit_t, x + 76.5, y + 18.5)}><rect x="{x + 72}" y="{y + 14}" width="9" height="9" rx="1.5" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.3"/></g>'
            + f'<g transform="translate({x + 76.5} {y - 10})">{kitob}</g>')


def _puls_k(s, a, x, y):
    return s.harakat(T('scale(1)'), {0: T('scale(1)'), a: T('scale(1)'), a + 3: T('scale(1.35)'), a + 6: T('scale(1)'), a + 9: T('scale(1.3)'),
                                     a + 12: T('scale(1)'), 100: T('scale(1)')}, nuqta=(x, y))


@sahna('a_kundalik', 3)
def a_kundalik_3():
    """Haftada bir marta: devordagi kalendarda dam olish kuni sariq, ustida kitob. Ona va bola kundalikni birga
    varaqlab oʻqiydi: betlarda haftaning rasmlari (yomgʻir va soyabon, bogʻda toʻp; mushuk, buvi; gul, tort),
    ostida qatorlar. Avval ona, keyin bola oʻqiydi; bola varaqni ikki marta ochadi; oxirida ikkalasi kuladi."""
    s = Sahna(16)
    ona, bola = _qc_odamlar(s, BX=250, OX=50)
    X, Y = 146, 198
    W, H = 52, 64
    bet = lambda tur, chap: _yd_bet_tik(_kd_belgi(tur), W, H, chap)
    F = (30, 34, 38, 62, 66, 70)
    sx = lambda kadr: s.harakat(T('scaleX(1)'), {p: T(f'scaleX({v})') for p, v in kadr.items()}, nuqta=(0, 0), ease='linear')
    muqova = f'<rect x="{-W - 4}" y="{-H / 2 - 4}" width="{2 * W + 8}" height="{H + 8}" rx="4" fill="{QALB}" stroke="{SIYOH}" stroke-width="2.2"/>'
    chap = (f'<g {s.korin((0, F[2]), kalit=False)}>{bet("yomgir", True)}</g>'
            f'<g {s.korin((F[2], F[5]), kalit=False)}>{bet("mushuk", True)}</g>'
            f'<g {s.korin((F[5], 99.98))}>{bet("gul", True)}</g>')
    ong = (bet('tort', False)
           + f'<g {s.korin((0, F[4]), kalit=False)}><g {sx({0: 1, F[3]: 1, F[4]: 0, 100: 0})}>{bet("buvi", False)}</g></g>'
           + f'<g {s.korin((0, F[1]), kalit=False)}><g {sx({0: 1, F[0]: 1, F[1]: 0, 100: 0})}>{bet("bog", False)}</g></g>')
    aylan = (f'<g {s.korin((F[1], F[2]), kalit=False)}><g {sx({0: 0, F[1]: 0, F[2]: 1, 100: 1})}>{bet("mushuk", True)}</g></g>'
             f'<g {s.korin((F[4], F[5]), kalit=False)}><g {sx({0: 0, F[4]: 0, F[5]: 1, 100: 1})}>{bet("gul", True)}</g></g>')
    daftar = (f'<g transform="translate({X} {Y})">{muqova}{chap}{ong}{aylan}'
              f'<path d="M0 {-H / 2} V{H / 2}" stroke="{SIYOH}" stroke-width="2"/></g>')
    ona.qol('ong', _koz_ostida(ona, 'ong', (X - W - 2, Y + 10)), tomon='past')
    tut = (X + W + 3, Y + 18)
    k = lambda v: _koz_ostida(bola, 'ch', v)
    bola.qol('ch', k(tut), {0: k(tut), F[0] - 4: k(tut), F[0]: k((X + W - 4, Y - 12)), F[1]: k((X + 6, Y - 20)), F[2] + 2: k(tut),
                            F[3] - 4: k(tut), F[3]: k((X + W - 4, Y - 12)), F[4]: k((X + 6, Y - 20)), F[5] + 2: k(tut), 100: k(tut)})
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 262)), tomon='past')
    ona.qara(8, 7, yol={0: (8, 7), 76: (8, 7), 80: (10, 1), 100: (10, 1)}).kul(0, 99).gapir(6, 26, qadam=4, kalit=False)
    ona.qatlam('ogiz_ochiq', (80, 96), kalit=False)
    bola.qara(-6, 7, yol={0: (-6, 7), 76: (-6, 7), 80: (-10, 1), 100: (-10, 1)}).kul(0, 99).gapir(42, 58, qadam=4, kalit=False)
    bola.qatlam('ogiz_ochiq', (80, 96), kalit=False)
    return s.svg(_kalendar(s, 8, 24, 2) + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + daftar
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + yurak(210, 108, 1.2, s.suz(80, 96, dy=-14, kalit=True))
                 + chaqna(s, [(X - 44, Y - H / 2 - 12, 0.5), (X + 46, Y - H / 2 - 10, 0.5)], 80, 96))
