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
from ..yuzcha import bola_yuz, buvi_yuz, ona_yuz
from .y12_24 import _sorov_belgi
from .y24_36 import _quyosh, _mushuk_belgi, _gap, _plyus, _non, _piyola
from .y36_48 import _qol_yoli, _koz_ostida, _sy_odamlar, _sy_stol, _zar, _raqam, _yulduz, _qc_odamlar, _qc_stol, QC_STOL, _tanga
from .y48_60 import _bola, _ortoq, _chapaklar, _ovoz, _yurish_bolak, _teng, _ikki_qatlam
from .y60_72 import _lupa, _ruchka, _daftar, _yozuv, _oy_yarim, _yd_bet_tik, _maysa, _sumka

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
    vaqt = {'devor_ona': (6, 24), 'devor_bola': (7, 26), 'karavot': (32, 43), 'gul': (48, 54), 'stol': (32, 42), 'divan': (46, 56)}
    ona_ish = [(XR_DEVOR_ONA, vaqt['devor_ona']), (XR_KARAVOT, vaqt['karavot']), (XR_GUL, vaqt['gul'])]
    bola_ish = [(XR_DEVOR_BOLA, vaqt['devor_bola']), (XR_STOL, vaqt['stol']), (XR_DIVAN, vaqt['divan'])]

    def qol_yoli(ishlar, dam):
        yol = {0: dam}
        for i, (nuq, (a, b)) in enumerate(ishlar):
            p = _xr_sahnada(nuq[0])
            yol[a - (0.3 * (a - ishlar[i - 1][1][1]) if i else 2)] = (p[0] - 3, p[1] - 12)
            for t, q in _yol_nuqtalari(nuq, a, b, bolak=max(4, int(_uzunlik(nuq) / 12))).items():
                qs = _xr_sahnada(q)
                yol[t] = (qs[0] - 3, qs[1] - 6)
            p = _xr_sahnada(nuq[-1])
            yol[b + (0.3 * (ishlar[i + 1][1][0] - b) if i + 1 < len(ishlar) else 2)] = (p[0] - 3, p[1] - 12)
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
    GX, UST = 224, 198
    OX, CX, DX = 282, 66, 106                 # ona toʻliq kadrda (oʻng chetdan kesilmaydi)
    tumba, gul = _tumba_gul(GX, UST)
    yashir = (GX - 6, UST)                    # sandiqcha tagi (tuvak ortida)
    ona = Ona(s, OX, k=0.86, holat='tik')
    ko = lambda v: _koz_ostida(ona, 'ch', v)
    _chapaklar(ona, [(76, 92, 3)], y=-74, kalit='birga',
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
    return s.svg(_xona_fon() + deraza(96, 150, 76, 80) + tumba + sandiq_yashirin + gul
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
    _chapaklar(bola, [(76, 94, 4)], y=-80, kalit='birga',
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
    for i, (nuq, a, b) in enumerate(ishlar):
        p = sahna_(nuq[0])
        yol[a - (0.3 * (a - ishlar[i - 1][2]) if i else 2)] = (p[0] - 3, p[1] - 10)
        for t, q in _yol_nuqtalari(nuq, a, b, bolak=6).items():
            qs = sahna_(q)
            yol[t] = (qs[0] - 3, qs[1] - 6)
        p = sahna_(nuq[-1])
        yol[b + (0.3 * (ishlar[i + 1][1] - b) if i + 1 < len(ishlar) else 1.5)] = (p[0] - 3, p[1] - 10)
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
    vaqt = {'yer': (22, 28), 'tana': (30, 34), 'toj': (36, 46), 'quyosh': (50, 58), 'top': (62, 70)}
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
    yozuv = ((8, 29), (33.5, 42))
    ishlar = [(KD_QATOR1, *yozuv[0]), (KD_QATOR2, *yozuv[1])]
    dam_b = (240, 254)
    _qol_yoli(bola, 'ch', dam_b, _kd_qalam_yoli(ishlar, dam_b), tomon='tashqi')
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 252)), tomon='past')
    qalam = bola.kaftda('ch', _ruchka(1.0), siljish=(4 / bola.k, 4 / bola.k))
    bola.qara(-5, 9, yol={0: (-5, 9), 46: (-5, 9), 50: (-10, 1), 100: (-10, 1)}).kul(0, 99).qatlam('ogiz_til', (6, 44), kalit=False)
    ona.qara(9, 7, yol={0: (9, 7), 46: (9, 7), 50: (10, 1), 100: (10, 1)}).kul(0, 99).gapir(52, 66, qadam=4, kalit=False)
    ona.qol('ong', _koz_ostida(ona, 'ong', (112, 254)), tomon='past')
    ich = f'<g transform="translate(-13 0)">{_qizil_ruchka_taqiq(0.9)}</g>' + yurak(16, 0, 1.0)
    pufak_ = pufak(40, 22, 72, 38, dum=(34, 36), ich=ich, style=s.mayin((48, 99.98), otish=3))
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
        return buvi_yuz(0.62)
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


# ---------------- a_navbat_oqish: Navbatma-navbat oʻqish ----------------
# Stolda tik turgan ochiq kitob (oldidan): har betda tepada kichik rasm, ostida toʻrt qator «soʻz» (yozuvsiz
# toʻrtburchakchalar). Oʻqilayotgan qator sariq yoʻl bilan belgilanadi, barmoq shu qator ostidan yuradi.

NQ_X, NQ_Y, NQ_W, NQ_H = 138, 208, 62, 74
NQ_BX = 252
NQ_QATOR = (0, 9, 18, 27)
NQ_SOZ = ((9, 14, 7, 15, 8), (15, 10, 12, 9, 6), (7, 17, 12, 10), (13, 8, 15, 9))     # har qatordagi soʻzlar uzunligi


def _soz_x(chap, qator):
    """Qatordagi soʻzlarning (x0, x1) oraliqlari (bet mahalliy koordinatasida)."""
    x = (-NQ_W if chap else 0) + 6
    nat = []
    for L in NQ_SOZ[qator]:
        if x + L > (0 if chap else NQ_W) - 5:
            break
        nat.append((x, x + L))
        x += L + 3.5
    return nat


def _matn_bet(chap, rasm):
    """Kitob beti (umurtqa (0, 0) da): tepada rasm, ostida soʻz-toʻrtburchakchalar."""
    x0 = -NQ_W if chap else 0
    h = NQ_H
    nat = f'<rect x="{x0}" y="{-h / 2}" width="{NQ_W}" height="{h}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
    nat += f'<g transform="translate({x0 + NQ_W / 2} {-h / 2 + 18})">{rasm}</g>'
    for q, y in enumerate(NQ_QATOR):
        nat += ''.join(f'<rect x="{a}" y="{y - 2}" width="{b - a}" height="4" rx="1.8" fill="{KULRANG}"/>' for a, b in _soz_x(chap, q))
    return nat


def _ayiq_rasm(k=1.0):
    """Kitob rasmi: ayiqcha va asal koʻzacha."""
    return (f'<g transform="scale({k})">' + ayiq(-6, 10, 26)
            + f'<path d="M5 2 Q4 10 9 10 H15 Q20 10 19 2 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<rect x="4" y="-1" width="16" height="4" rx="1.5" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.3"/></g>')


def _qator_yoli(chap, q, a, b, bolak=4):
    """Barmoq qator ostidan chapdan oʻngga: {t: (x, y)} (bet mahalliy)."""
    soz = _soz_x(chap, q)
    x0, x1 = soz[0][0], soz[-1][1]
    y = NQ_QATOR[q] + 5
    return {round(a + (b - a) * i / bolak, 2): (x0 + (x1 - x0) * i / bolak, y) for i in range(bolak + 1)}


def _nq_kitob(ich_ustidan=''):
    """Muqova, ikki bet va umurtqa: chapda ayiqcha rasmi, oʻngda daraxt (oʻrmon)."""
    muqova = f'<rect x="{-NQ_W - 4}" y="{-NQ_H / 2 - 4}" width="{2 * NQ_W + 8}" height="{NQ_H + 8}" rx="4" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2"/>'
    daraxt_ = (f'<rect x="-2" y="-2" width="4" height="10" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1"/>'
               f'<circle cx="0" cy="-6" r="7" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.3"/>'
               f'<circle cx="13" cy="-8" r="3.4" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.1"/>')
    return muqova + _matn_bet(True, _ayiq_rasm(1.0)) + _matn_bet(False, f'<g transform="scale(1.15)">{daraxt_}</g>') + ich_ustidan + f'<path d="M0 {-NQ_H / 2} V{NQ_H / 2}" stroke="{SIYOH}" stroke-width="2"/>'


def _yoritish(s, chap, oraliqlar, kalit_q=None):
    """Oʻqilayotgan qator ostida sariq yoʻl: oraliqlar [(q, a, b)]; kalit_q — kalit pozada yoritilgan qator."""
    nat = ''
    for q, a, b in oraliqlar:
        soz = _soz_x(chap, q)
        x0, x1 = soz[0][0] - 2, soz[-1][1] + 2
        nat += f'<rect x="{x0}" y="{NQ_QATOR[q] - 4.5}" width="{x1 - x0}" height="9" rx="3" fill="{QUYOSH}" opacity="0.6" {s.korin((a, b), kalit=q == kalit_q)}/>'
    return nat


@sahna('a_navbat_oqish', 1)
def a_navbat_oqish_1():
    """Navbat bilan oʻqish: stolda ochiq kitob. Avval ona chap betni oʻqiydi — barmogʻi qator ostidan yuradi,
    qator sariq boʻladi, ogʻzi gapiradi; bola tinglaydi. Keyin bola oʻng betni xuddi shunday oʻqiydi, ona tinglaydi."""
    s = Sahna(16)
    ona, bola = _qc_odamlar(s, BX=NQ_BX, OX=50)
    sahna_ = lambda p: (NQ_X + p[0], NQ_Y + p[1])
    ona_q = [(q, 6 + q * 10, 13 + q * 10) for q in range(4)]
    bola_q = [(q, 54 + q * 10, 61 + q * 10) for q in range(4)]
    dam_o, dam_b = (NQ_X - NQ_W + 8, NQ_Y + 32), (NQ_X + NQ_W - 8, NQ_Y + 32)

    def yol(chap, qatorlar, dam):
        y = {0: dam}
        for q, a, b in qatorlar:
            for t, p in _qator_yoli(chap, q, a, b).items():
                y[t] = sahna_(p)
            y[b + 1.2] = sahna_((_soz_x(chap, q)[-1][1], NQ_QATOR[q] + 8))
        y[max(y) + 4] = dam
        y[100] = dam
        return y
    _qol_yoli(ona, 'ong', dam_o, yol(True, ona_q, dam_o))
    kalit_b = sahna_(((_soz_x(False, 1)[0][0] + _soz_x(False, 1)[-1][1]) / 2, NQ_QATOR[1] + 5))
    _qol_yoli(bola, 'ch', kalit_b, yol(False, bola_q, dam_b))
    bola.qol('ong', _koz_ostida(bola, 'ong', (288, 262)), tomon='past')
    ona.qara(8, 8, yol={0: (8, 8), 46: (8, 8), 50: (10, 6), 100: (10, 6)}).kul(0, 99).gapir(6, 46, qadam=4, kalit=False)
    bola.qara(-6, 8).kul(0, 99).gapir(54, 94, qadam=4)
    kitob = f'<g transform="translate({NQ_X} {NQ_Y})">{_nq_kitob(_yoritish(s, True, ona_q) + _yoritish(s, False, bola_q, kalit_q=1))}</g>'
    belgi = (f'<g {s.korin((4, 48), kalit=False)}><g transform="translate({NQ_X - NQ_W / 2} {NQ_Y - NQ_H / 2 - 18})">{ona_yuz(0.85)}</g></g>'
             f'<g {s.korin((52, 99.98))}><g transform="translate({NQ_X + NQ_W / 2} {NQ_Y - NQ_H / 2 - 18})">{bola_yuz(0.85)}</g></g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + kitob + belgi
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong'))


@sahna('a_navbat_oqish', 2)
def a_navbat_oqish_2():
    """Qiyin soʻz: bola oʻng betning uchinchi qatorini oʻqiydi, uzun soʻzga kelib toʻxtaydi (soʻz sariq ramkada),
    qoshini chimirib oʻylaydi. Ona shoshmaydi: qum soat va besh nuqta birma-bir toʻladi (3–5 soniya kutish).
    Keyin lupada soʻz uch boʻgʻinga ajraladi — ona har birini aytadi, bola takrorlaydi; soʻz qayta qoʻshiladi,
    bola jilmayib qatorni davom ettiradi."""
    s = Sahna(16)
    ona, bola = _qc_odamlar(s, BX=NQ_BX, OX=50)
    sahna_ = lambda p: (NQ_X + p[0], NQ_Y + p[1])
    Q = 2
    sozlar = _soz_x(False, Q)
    qx0, qx1 = sozlar[1]
    y = NQ_QATOR[Q]
    dam_b = (NQ_X + NQ_W - 8, NQ_Y + 32)
    bq = {0: dam_b, 4: sahna_((sozlar[0][0], y + 5)), 10: sahna_((sozlar[0][1] + 2, y + 5)), 14: sahna_((qx0 + 1, y + 5)),
          86: sahna_((qx0 + 1, y + 5)), 90: sahna_((qx1, y + 5)), 95: sahna_((sozlar[-1][1], y + 5)), 99: dam_b, 100: dam_b}
    _qol_yoli(bola, 'ch', bq[14], bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (288, 262)), tomon='past')
    bola.qara(-6, 8, yol={0: (-6, 8), 72: (-6, 8), 74: (-6, 2), 86: (-6, 2), 88: (-6, 8), 100: (-6, 8)})
    bola.qatlam('qosh_xafa', (14, 48)).qatlam('ogiz_mmm', (16, 46)).kul(50, 99).gapir(4, 12, qadam=3, kalit=False)
    bola.gapir(73, 86, qadam=4, kalit=False).gapir(88, 96, qadam=3, kalit=False)
    dam_o = (NQ_X - NQ_W + 8, NQ_Y + 32)
    ona.qol('ong', _koz_ostida(ona, 'ong', dam_o), tomon='past')
    ona.qara(10, 6, yol={0: (10, 6), 46: (10, 6), 49: (8, 2), 70: (8, 2), 73: (10, 4), 100: (10, 4)}).kul(0, 99).gapir(50, 70, qadam=6.7, kalit=False)
    ramka = f'<rect x="{qx0 - 2}" y="{y - 4.5}" width="{qx1 - qx0 + 4}" height="9" rx="3" fill="none" stroke="{QUYOSH}" stroke-width="2.4" {s.korin((14, 88))}/>'
    yoritish = _yoritish(s, False, [(Q, 2, 96)], kalit_q=Q)
    kitob = f'<g transform="translate({NQ_X} {NQ_Y})">{_nq_kitob(yoritish + ramka)}</g>'
    # kutish: qum soat aylanadi, besh nuqta toʻladi
    QS = (106, 148)
    qum = (f'<g {s.mayin((16, 48), kalit=True, otish=2)}><g {s.bur(0, {0: 180, 16: 180, 20: 0, 100: 0}, nuqta=QS)}>'
           + narsa('qum-soat', QS[0], QS[1], 32) + '</g>'
           + ''.join(f'<circle cx="{QS[0] + 22 + i * 11}" cy="{QS[1]}" r="4.2" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
                     f'<circle cx="{QS[0] + 22 + i * 11}" cy="{QS[1]}" r="4.2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6" {s.korin((22 + i * 5, 99.98))}/>'
                     for i in range(5)) + '</g>')
    # lupada soʻz: uch boʻgʻinga ajraladi va qayta qoʻshiladi
    K = 3.0
    w = (qx1 - qx0) * K
    b = w / 3
    bogin = ''
    for i in range(3):
        dx = (i - 1) * 7
        sur = s.harakat(T('none'), {0: T('none'), 48: T('none'), 51: T(f'translate({dx}px,0px)'), 84: T(f'translate({dx}px,0px)'), 88: T('none'), 100: T('none')})
        puls = s.harakat(T('scale(1)'), {0: T('scale(1)'), **{t: T('scale(1)') for t in (52 + 6 * i, 74 + 4 * i)},
                                         **{t + 2: T('scale(1.25)') for t in (52 + 6 * i, 74 + 4 * i)},
                                         **{t + 4: T('scale(1)') for t in (52 + 6 * i, 74 + 4 * i)}, 100: T('scale(1)')}, nuqta=(-w / 2 + b * (i + 0.5), 0))
        bogin += (f'<g {sur}><g {puls}><rect x="{-w / 2 + b * i + 0.6:.1f}" y="-6" width="{b - 1.2:.1f}" height="12" rx="4" '
                  f'fill="{[ANOR, KUBIK, UYCHA][i]}" stroke="{SIYOH}" stroke-width="1.6"/></g></g>')
    LM = (150, 60)
    lupa = (f'<g {s.mayin((47, 92), kalit=True, otish=3)}>'
            + _lupa(s, LM, 38, f'<rect x="{-w / 2 - 22}" y="-9" width="{w + 44}" height="18" rx="4" fill="{QUYOSH}" opacity="0.35"/>'
                    f'<rect x="{-w / 2 - 30}" y="-3" width="12" height="6" rx="2.6" fill="{KULRANG}"/>'
                    f'<rect x="{w / 2 + 18}" y="-3" width="14" height="6" rx="2.6" fill="{KULRANG}"/>' + bogin,
                    sahna_(((qx0 + qx1) / 2, y - 5))) + '</g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + kitob + qum + lupa
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(LM[0] + 34, LM[1] - 32, 0.55), (sahna_((qx1, y))[0] + 6, sahna_((qx1, y))[1] - 12, 0.5)], 86, 98))


@sahna('a_navbat_oqish', 3)
def a_navbat_oqish_3():
    """Oʻqib boʻlgach: kitob yopiq turibdi (muqovada ayiqcha va asal koʻzachasi). Ona soʻraydi — pufakda ayiqcha
    va soʻroq. Bola qoʻli bilan koʻrsatib, voqeani aytib beradi — pufagida ayiqcha daraxt tagida asal topgani,
    yurakcha chiqadi. Ona bosh irgʻab tinglaydi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=250, OX=50)
    KX, KY = 146, 214
    muqova = (f'<g transform="translate({KX} {KY})"><rect x="-32" y="-40" width="64" height="78" rx="4" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.4"/>'
              f'<rect x="-32" y="-40" width="8" height="78" rx="3" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="2"/>'
              f'<rect x="-18" y="-30" width="44" height="44" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
              f'<g transform="translate(4 -10)">{_ayiq_rasm(1.15)}</g>'
              f'<rect x="-14" y="22" width="36" height="4" rx="2" fill="{OQ}" opacity="0.8"/></g>')
    ona.qol('ong', _koz_ostida(ona, 'ong', (KX - 30, KY + 26)), tomon='past')
    ona.qara(9, 4, yol={0: (9, 4), 100: (9, 4)}).kul(0, 99).gapir(6, 18, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 62: 0, 65: 5, 68: -1, 71: 5, 74: 0, 100: 0})
    bola.qara(-8, 2, yol={0: (-8, 2), 22: (-8, 2), 25: (-3, -7), 33: (-3, -7), 36: (-8, 2), 100: (-8, 2)}).kul(0, 99)
    bola.qatlam('ogiz_mmm', (24, 33), kalit=False).gapir(36, 60, qadam=4)
    imo = (206, 214)
    _qol_yoli(bola, 'ch', imo, {0: (222, 262), 34: (222, 262), 38: imo, 46: (212, 206), 54: imo, 58: (222, 262), 100: (222, 262)})
    bola.qol('ong', _koz_ostida(bola, 'ong', (288, 258)), tomon='past')
    savol = f'<g transform="translate(-12 6)">{ayiq(0, 12, 26)}</g>' + _sorov_belgi(16, 1, 1.05, KUBIK)
    ona_puf = pufak(112, 52, 66, 48, dum=(-16, 40), ich=savol, style=s.mayin((4, 30), kalit=False, otish=3))
    voqea = (f'<path d="M-30 18 H30" stroke="{MUHIT}" stroke-width="4" stroke-linecap="round"/>'
             f'<rect x="12" y="-6" width="6" height="24" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.4"/>'
             f'<circle cx="15" cy="-14" r="13" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.6"/>'
             f'<g transform="translate(-10 -2)">{_ayiq_rasm(1.2)}</g>')
    yurak_ = ''.join(f'<g {s.pop(a, 99.98)}>' + yurak(x, y, 0.6) + '</g>' for a, x, y in ((46, -30, -16), (54, 32, 4)))
    bola_puf = pufak(214, 48, 84, 58, dum=(18, 46), ich=voqea + yurak_, style=s.mayin((34, 99.98), otish=3))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + muqova
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong') + ona_puf + bola_puf)


# ---------------- a_zar_hisob: zar bilan qoʻshish-ayirish ----------------
# Stol ortida (yuqoridan biroz koʻrinadi): ona chapda, bola oʻngda. Zarlar stolda katta (ZH_K).

ZH_K = 1.4          # stoldagi zar
ZH_PK = 1.2         # pufakdagi zar


def _minus(k=1.0):
    return f'<path d="M-6 0 H6" stroke="{SIYOH}" stroke-width="{3 * k:g}" stroke-linecap="round" transform="scale({k})"/>'


def _zar_soya(x, y, k=ZH_K):
    return f'<ellipse cx="{x}" cy="{y + 9 * k + 1:.1f}" rx="{10 * k:.1f}" ry="{2.4 * k:.1f}" fill="{SIYOH}" opacity="0.15"/>'


def _zar_uchir(s, qol_yol, b, joy, son, oldingi, siljish=(0, 0), k=ZH_K, burchak=360, ora=(5, 2)):
    """Zar qoʻldan uchadi: qol_yol {t: kaft nuqtasi} — birinchi vaqtda kaft zarni oladi (zar shu paytgacha
    kaft + siljish nuqtasida yotadi, `oldingi` yuzi), oxirgi vaqtda qoʻyib yuboradi. Zar aylanib, b da `joy`
    ga tushadi va `son` ni koʻrsatadi. Sikl oxirida (95..99) asta yoʻqolib, boshida joyida paydo boʻladi."""
    tl = sorted(qol_yol)
    t_ol, t0 = tl[0], tl[-1]
    f = lambda p: (p[0] + siljish[0], p[1] + siljish[1])
    yol = {0: f(qol_yol[t_ol])}
    yol.update({t: f(p) for t, p in qol_yol.items()})
    p0 = yol[t0]
    yol[round((t0 + b) / 2, 2)] = ((p0[0] + joy[0]) / 2, min(p0[1], joy[1]) - 22)
    yol[b] = joy
    yol[b + 2] = (joy[0] + (joy[0] - p0[0]) * 0.04, joy[1] - 4)
    yol[b + 4] = joy
    yol[100] = joy
    aylan = s.bur(0, {0: 0, t0: 0, b: burchak, 100: burchak}, nuqta=(0, 0), ease='ease-out')
    orta = round((t0 + b) / 2, 2)
    yuz = (f'<g {s.korin((0, t0), kalit=False)}>{_zar(oldingi, k)}</g>'
           f'<g {s.korin((t0, orta), kalit=False)}>{_zar(ora[0], k)}</g>'
           f'<g {s.korin((orta, b), kalit=False)}>{_zar(ora[1], k)}</g>'
           f'<g {s.korin((b, 99.98))}>{_zar(son, k)}</g>')
    soya_ = s.harakat('opacity:1', {0: 'opacity:0', t_ol: 'opacity:0', b: 'opacity:0', b + 0.5: 'opacity:1', 100: 'opacity:1'}, ease='step-end')
    return (f'<g {s.mayin((0, 99), otish=3)}><g {soya_}>{_zar_soya(*joy, k=k)}</g>'
            f'<g {s.yur(joy, yol)}><g {aylan}>{yuz}</g></g></g>')


def _zar_yorit(s, x, y, a, b, k=ZH_K):
    """Zar ortidagi yorugʻlik (sanalayotganda)."""
    r = 13 * k
    return f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" rx="{6 * k:.1f}" fill="{QUYOSH}" {s.mayin((a, b), kalit=False, otish=3)}/>'


def _silkit_yoli(H, a, b, yuqori, throw, t_throw, marta=2):
    """Kaft: a da H dan zarlarni oladi, yuqoriga koʻtarib silkitadi, t_throw da `throw` nuqtasida qoʻyib yuboradi."""
    yol = {a: H, a + 3: yuqori}
    d = (t_throw - 2 - (a + 3)) / (2 * marta)
    for i in range(2 * marta):
        yol[round(a + 3 + d * (i + 1), 2)] = (yuqori[0] + (5 if i % 2 == 0 else 0), yuqori[1] + (6 if i % 2 == 0 else 0))
    yol[t_throw] = throw
    return yol


@sahna('a_zar_hisob', 1)
def a_zar_hisob_1():
    """Ikki zarni tashlab, qoʻshish: bola ikkala zarni qoʻliga olib silkitadi va stolga tashlaydi — toʻrt va uch.
    Zarlar navbat bilan yorishadi, bolaning pufagida: toʻrt nuqtali zar + uch nuqtali zar = 7. Ona bosh irgʻaydi."""
    s = Sahna(12)
    ona, bola = _sy_odamlar(s, BX=264, OX=56)
    H = (228, 238)
    S1, S2 = (-8, -1), (8, 3)
    L1, L2 = (150, 240), (184, 248)
    zy = _silkit_yoli(H, 6, 20, (222, 204), (198, 214), 20)
    dam_b = (230, 216)
    bq = {0: dam_b, 3: dam_b}
    bq.update(zy)
    bq[25], bq[100] = dam_b, dam_b
    _qol_yoli(bola, 'ch', dam_b, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (298, 216)))
    bola.qara(-7, 7, yol={0: (-4, 8), 6: (-4, 8), 10: (-3, 1), 18: (-3, 1), 22: (-8, 7), 100: (-8, 7)}).kul(52, 99, kalit=False)
    bola.gapir(31, 35, qadam=4, kalit=False).gapir(38, 42, qadam=4, kalit=False).gapir(46, 52, qadam=3, kalit=False)
    ona.qara(7, 7, yol={0: (6, 5), 18: (6, 5), 24: (6, 8), 50: (6, 8), 53: (9, 2), 70: (9, 2), 74: (6, 5), 100: (6, 5)}).kul(0, 4, 54, 99).qis(12)
    ona.bosh(0, {0: 0, 54: 0, 57: 5, 60: -1, 63: 5, 66: 0, 100: 0})
    ona.qol('ong', _koz_ostida(ona, 'ong', (102, 228)), tomon='past')
    zar1 = _zar_uchir(s, zy, 26, L1, 4, 2, siljish=S1, ora=(5, 1))
    zar2 = _zar_uchir(s, zy, 28, L2, 3, 6, siljish=S2, burchak=-360, ora=(2, 6))
    yorit = _zar_yorit(s, *L1, 29, 40) + _zar_yorit(s, *L2, 36, 46)
    hisob = _gap(f'<g {s.pop(31, 99.98)}>{_zar(4, ZH_PK)}</g>', f'<g {s.pop(36, 99.98)}>{_plyus(0.8)}</g>',
                 f'<g {s.pop(38, 99.98)}>{_zar(3, ZH_PK)}</g>', f'<g {s.pop(44, 99.98)}>{_teng(0.9)}</g>',
                 f'<g {s.pop(47, 99.98)}>{_raqam(7, 0, 0, 22, eni=3.2)}</g>', oraliq=23)
    puf = pufak(168, 44, 136, 46, dum=(52, 40), ich=hisob, style=s.mayin((30, 99.98), otish=3))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + yorit + zar1 + zar2
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong') + puf
                 + chaqna(s, [(236, 26, 0.7), (100, 30, 0.6)], 48, 62))


def _fishka(k=1.0, rang=ANOR):
    """Ochko fishkasi (yonidan, sal tepadan): (0, 0) — pastki markazi; qalinligi 4k."""
    return (f'<g transform="scale({k})"><path d="M-8 -4 V0 A8 3 0 0 0 8 0 V-4" fill="{rang}" stroke="{SIYOH}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<ellipse cy="-4" rx="8" ry="3" fill="{rang}" stroke="{SIYOH}" stroke-width="1.5"/>'
            f'<ellipse cy="-4" rx="4.4" ry="1.5" fill="none" stroke="{OQ}" stroke-width="1.2" opacity="0.75"/></g>')


ZH_FK = 1.3         # fishka oʻlchami


def _fishka_ustun(x, y, soni, k=ZH_FK, rang=ANOR):
    """Ustun boʻlib turgan fishkalar: (x, y) — pastki markazi."""
    return (f'<ellipse cx="{x}" cy="{y + 1}" rx="{9 * k:.1f}" ry="{2.6 * k:.1f}" fill="{SIYOH}" opacity="0.15"/>'
            + ''.join(f'<g transform="translate({x} {y - i * 4 * k:.1f})">{_fishka(k, rang)}</g>' for i in range(soni)))


def _tarelka(x, y, soni=4):
    """Fishkalar turgan tarelka (sal tepadan): (x, y) — markazi."""
    fish = ''.join(f'<g transform="translate({x + dx} {y + dy})">{_fishka(1.05)}</g>' for dx, dy in ((-9, 1), (7, 2), (-1, -1), (3, -5))[:soni])
    return (f'<ellipse cx="{x}" cy="{y + 3}" rx="24" ry="8.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<ellipse cx="{x}" cy="{y + 2}" rx="16" ry="5" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.2" opacity="0.8"/>' + fish)


def _zar_yotgan(x, y, son, k=1.3):
    return _zar_soya(x, y, k) + f'<g transform="translate({x} {y})">{_zar(son, k)}</g>'


@sahna('a_zar_hisob', 2)
def a_zar_hisob_2():
    """Kim kattaroq son olsa — bitta ochko: ikkalasi ham zar tashlagan. Onaning zarlari (ikki va uch) yorishadi —
    pufagida 5. Bolaniki (olti va ikki) — pufagida 8. Sakkiz kattaroq: bolaning pufagi yiltillaydi, ona bosh
    irgʻaydi. Bola tarelkadan bitta fishkani olib, oʻz ustuniga qoʻyadi (bir edi — ikki boʻldi) va quvonadi."""
    s = Sahna(13)
    ona, bola = _sy_odamlar(s, BX=264, OX=62)
    ZK = 1.3
    MZ1, MZ2 = (74, 246), (102, 252)
    BZ1, BZ2 = (252, 254), (282, 248)
    M_ST, B_ST, TAR = (130, 238), (212, 242), (180, 220)
    dam_b = (238, 216)
    olish, qoy = (TAR[0] + 3, TAR[1] - 6), (B_ST[0] + 1, B_ST[1] - 4 * ZH_FK - 7)
    bq = {0: dam_b, 46: dam_b, 50: olish, 52: olish, 55: (204, 212), 58: qoy, 60: qoy, 63: dam_b}
    yuqori_ch, yuqori_ong = (-29, -127), (29, -127)
    dam_ch, dam_ong = _koz_ostida(bola, 'ch', dam_b), _koz_ostida(bola, 'ong', (298, 218))
    ch_yol = {p: _koz_ostida(bola, 'ch', v) for p, v in bq.items()}
    ch_yol.update({67: yuqori_ch, 72: (-24, -131), 77: yuqori_ch, 82: (-24, -131), 87: dam_ch, 100: dam_ch})
    bola.qol('ch', dam_ch, ch_yol, tomon='past')
    bola.qol('ong', dam_ong, {0: dam_ong, 63: dam_ong, 67: yuqori_ong, 72: (24, -131), 77: yuqori_ong, 82: (24, -131), 87: dam_ong, 100: dam_ong})
    bola.qara(-6, 8, yol={0: (-9, 4), 4: (-9, 6), 16: (-9, 6), 20: (3, 8), 34: (3, 8), 46: (-6, 6), 60: (-6, 7), 64: (-2, 2), 100: (-2, 2)})
    bola.kul(62, 99).gapir(22, 28, qadam=3, kalit=False).qatlam('ogiz_ochiq', (64, 86), kalit=False)
    sakra = s.sakra(68, 78, dy=-5, eni=5)
    ona.qara(6, 8, yol={0: (6, 8), 16: (6, 8), 20: (9, 6), 34: (9, 6), 37: (9, 1), 46: (9, 5), 62: (9, 5), 66: (9, 1), 100: (9, 1)})
    ona.kul(0, 4, 36, 99).gapir(6, 12, qadam=3, kalit=False)
    ona.bosh(0, {0: 0, 38: 0, 41: 5, 44: 0, 47: 5, 50: 0, 100: 0})
    ona.qol('ong', _koz_ostida(ona, 'ong', (112, 226)), tomon='past')
    yorit = (_zar_yorit(s, *MZ1, 4, 18, ZK) + _zar_yorit(s, *MZ2, 4, 18, ZK)
             + _zar_yorit(s, *BZ1, 20, 34, ZK) + _zar_yorit(s, *BZ2, 20, 34, ZK))
    zarlar = _zar_yotgan(*MZ1, 2, ZK) + _zar_yotgan(*MZ2, 3, ZK) + _zar_yotgan(*BZ1, 6, ZK) + _zar_yotgan(*BZ2, 2, ZK)
    yangi = bola.kaftda('ch', f'<g {s.korin((50, 59), kalit=False)}>{_fishka(ZH_FK)}</g>', siljish=(0, 5 / bola.k))
    ustunda = (f'<g {s.harakat("opacity:1", {0: "opacity:0", 59: "opacity:0", 59.01: "opacity:1", 94: "opacity:1", 98: "opacity:0", 100: "opacity:0"}, ease="linear")}>'
               f'<g transform="translate({B_ST[0]} {B_ST[1] - 4 * ZH_FK:.1f})">{_fishka(ZH_FK)}</g></g>')
    stol = _tarelka(*TAR) + _fishka_ustun(*M_ST, 1) + _fishka_ustun(*B_ST, 1) + ustunda
    tepish = s.harakat(T('scale(1)'), {0: T('scale(1)'), 36: T('scale(1)'), 39: T('scale(1.18)'), 42: T('scale(1)'), 45: T('scale(1.18)'),
                                       48: T('scale(1)'), 100: T('scale(1)')}, nuqta=(0, 0))
    m_puf = pufak(122, 44, 48, 44, dum=(-22, 38), ich=_raqam(5, 0, 0, 24, eni=3.4), style=s.mayin((6, 99.98), otish=3))
    b_puf = (f'<g {s.mayin((22, 99.98), otish=3)}><g transform="translate(206 44)"><g {tepish}>'
             + pufak(0, 0, 48, 44, dum=(22, 38), ich=_raqam(8, 0, 0, 24, eni=3.4)) + '</g></g></g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + f'<g {sakra}>{bola.chiz(qolsiz=("ch", "ong"))}</g>' + _sy_stol() + yorit + zarlar + stol
                 + ona.qol_svg('ong') + f'<g {sakra}>{bola.qol_svg("ong")}</g>' + yangi + f'<g {sakra}>{bola.qol_svg("ch")}</g>' + m_puf + b_puf
                 + chaqna(s, [(238, 22, 0.7), (180, 18, 0.6)], 36, 50) + chaqna(s, [(B_ST[0] - 18, B_ST[1] - 20, 0.6)], 59, 72))


@sahna('a_zar_hisob', 3)
def a_zar_hisob_3():
    """Ayirish: bola zarlarni tashlaydi — olti va ikki. Avval katta son (olti), keyin kichigi (ikki) yorishadi;
    ona soʻraydi — pufagida: olti nuqtali zar − ikki nuqtali zar = ?. Bola oʻylaydi (qoʻli iyagida) va javob
    beradi — pufagida 4. Ona chapak chaladi."""
    s = Sahna(13)
    ona, bola = _sy_odamlar(s, BX=264, OX=56)
    H = (228, 238)
    S1, S2 = (-8, -1), (8, 3)
    L1, L2 = (146, 242), (184, 248)
    zy = _silkit_yoli(H, 5, 19, (222, 204), (198, 214), 19)
    dam_b = (230, 216)
    bq = {0: dam_b, 2: dam_b}
    bq.update(zy)
    bq[24] = dam_b
    ch_yol = {p: _koz_ostida(bola, 'ch', v) for p, v in bq.items()}
    dam_l = ch_yol[24]
    ch_yol.update({50: dam_l, 54: (-5, -101), 62: (-5, -101), 66: dam_l, 100: dam_l})
    bola.qol('ch', dam_l, ch_yol, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (298, 216)))
    bola.qara(-7, 7, yol={0: (-4, 8), 5: (-4, 8), 9: (-3, 1), 17: (-3, 1), 21: (-8, 7), 30: (-8, 7), 34: (-9, 1), 52: (-9, 1),
                          55: (-3, -8), 62: (-3, -8), 65: (-6, 2), 100: (-6, 2)})
    bola.qatlam('ogiz_mmm', (54, 62), kalit=False).gapir(66, 72, qadam=3, kalit=False).kul(74, 99)
    ona.qara(7, 7, yol={0: (6, 5), 17: (6, 5), 23: (6, 8), 28: (6, 8), 31: (9, 2), 100: (9, 2)}).kul(0, 4, 72, 99)
    ona.gapir(31, 47, qadam=4, kalit=False)
    o_dam = {'ch': _koz_ostida(ona, 'ch', (40, 224)), 'ong': _koz_ostida(ona, 'ong', (102, 228))}
    _chapaklar(ona, ((76, 92, 3),), y=-88, kalit=o_dam,
               ust={yon: {0: v, 71: v, 97: v, 100: v} for yon, v in o_dam.items()})
    zar1 = _zar_uchir(s, zy, 25, L1, 6, 3, siljish=S1, ora=(2, 5))
    zar2 = _zar_uchir(s, zy, 27, L2, 2, 5, siljish=S2, burchak=-360, ora=(4, 1))
    yorit = _zar_yorit(s, *L1, 30, 42) + _zar_yorit(s, *L2, 37, 48)
    savol = _gap(f'<g {s.pop(32, 99.98)}>{_zar(6, ZH_PK)}</g>', f'<g {s.pop(37, 99.98)}>{_minus(0.8)}</g>',
                 f'<g {s.pop(39, 99.98)}>{_zar(2, ZH_PK)}</g>', f'<g {s.pop(43, 99.98)}>{_teng(0.9)}</g>',
                 f'<g {s.pop(45, 99.98)}>{_sorov_belgi(0, 0, 0.95, KUBIK)}</g>', oraliq=23)
    o_puf = pufak(148, 30, 128, 42, dum=(-50, 38), ich=savol, style=s.mayin((30, 99.98), otish=3))
    b_puf = pufak(246, 42, 46, 44, dum=(16, 40), ich=f'<g {s.pop(66, 99.98)}>{_raqam(4, 0, 0, 24, eni=3.4)}</g>',
                  style=s.mayin((65, 99.98), otish=3))
    q_orqa, q_old = zip(*(_ikki_qatlam(s, ona, yon, ((0, 73), (95, 100)), kalit=True) for yon in ('ch', 'ong')))
    return s.svg(ona.chiz(qolsiz=('ch', 'ong')) + ''.join(q_orqa) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + yorit + zar1 + zar2
                 + ''.join(q_old) + bola.qol_svg('ch') + bola.qol_svg('ong') + o_puf + b_puf
                 + chaqna(s, [(276, 22, 0.7), (222, 74, 0.6)], 68, 82))


# ---------------- a_sakrab_sanash: sakrab sanash ----------------
# Hovlida (maysa). Har sakrash qoʻnadigan joy ustida son paydo boʻladi; oyoq izi — nuqtali yoy.

SS_Y = 42           # sonlar qatori
SS_OX, SS_OK, SS_BK = 46, 0.88, 1.12


def _sakrash_bolak(s, bola, sakrashlar, kalit_dx=0.0, baland=24):
    """Bola sakraydi: sakrashlar [(a, b, dx)] — a da choʻkkalaydi, oʻrtada eng tepada, b da qoʻnadi.
    Havoda oyoqlar bukiladi, qoʻllar koʻtariladi. Tashqi guruh uslubini qaytaradi; qoʻllar yoʻli ham shu yerda."""
    yol, oy, x0 = {0: (0, 0)}, {0: T('none')}, 0
    qol_yol = {0: 'dam'}
    for a, b, dx in sakrashlar:
        d = b - a
        yol[a - 3], yol[a] = (x0, 0), (x0, 3)
        for i in range(1, 6):
            u = i / 6
            yol[round(a + d * u, 2)] = (x0 + dx * u, -baland * 4 * u * (1 - u))
        yol[b], yol[b + 2.5] = (x0 + dx, 3), (x0 + dx, 0)
        oy[a], oy[round(a + d * 0.3, 2)], oy[round(b - d * 0.15, 2)], oy[b] = T('none'), T('translate(0px,-6px)'), T('translate(0px,-6px)'), T('none')
        qol_yol[a - 3], qol_yol[a] = 'dam', 'orqa'
        qol_yol[round(a + d * 0.45, 2)], qol_yol[b] = 'tepa', 'dam'
        x0 += dx
    yol[100], oy[100], qol_yol[100] = (x0, 0), T('none'), 'dam'
    for yon, z in (('ch', -1), ('ong', 1)):
        nuq = {'dam': 'dam', 'orqa': (z * 22, -60), 'tepa': (z * 42, -120)}
        bola.qol(yon, 'dam', {p: nuq[v] for p, v in qol_yol.items()})
    bola.qism('oyoq_ch', s.harakat(T('none'), oy, ease='ease-in-out'))
    bola.qism('oyoq_ong', s.harakat(T('none'), oy, ease='ease-in-out'))
    return s.sur((kalit_dx, 0), yol, ease='linear'), yol


def _sakrash_soya(s, x, yol, kalit_dx):
    """Bola ostidagi soya: x boʻyicha yuradi, havoda kichrayadi."""
    sur = s.sur((kalit_dx, 0), {p: (v[0], 0) for p, v in yol.items()}, ease='linear')
    kich = s.harakat(T('scale(1)'), {p: T(f'scale({max(0.55, 1 + v[1] / 40):.2f})') for p, v in yol.items()}, nuqta=(x, YER), ease='linear')
    return f'<g {sur}><g {kich}>{soya(x, 28, 6)}</g></g>'


def _sakrash_izi(s, x0, x1, a, b, baland=24):
    """Sakrash yoyi (oyoq izi): nuqtali, sakrashdan keyin asta koʻrinadi."""
    d = f'M{x0} {YER - 4} Q{(x0 + x1) / 2} {YER - 4 - baland * 2} {x1} {YER - 4}'
    return (f'<path d="{d}" fill="none" stroke="{OQ}" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round" '
            f'{s.mayin((a, b), otish=3)}/>')


def _sakrash_sahna(s, BX0, dx, sonlar, boshi=None, kalit_oxir=True):
    """Ona chapda; bola BX0 dan dx qadam bilan 4 marta sakraydi. sonlar: har qoʻnishda paydo boʻladigan son.
    boshi: boshlangʻich joy ustidagi son (boʻlsa)."""
    vaqt = [(8, 18), (24, 34), (40, 50), (56, 66)]
    ona = Ona(s, SS_OX, k=SS_OK, holat='tik').qara(5, -2, yol={0: (5, 1), 100: (5, 1)}).kul(0, 4, 70, 100)
    for a, b in vaqt:
        ona.gapir(b, b + 5, qadam=5, kalit=False)
    chapak(ona, 74, 90, marta=3, y=-82)
    yon = 1 if dx > 0 else -1
    bola = _bola(s, BX0, k=SS_BK).qara(5 * yon, -1).kul(70, 99)
    for a, b in vaqt:
        bola.gapir(b, b + 5, qadam=5, kalit=False)
    jami = dx * len(vaqt)
    st, yol = _sakrash_bolak(s, bola, [(a, b, dx) for a, b in vaqt], kalit_dx=jami)
    korin = s.harakat('opacity:1', {0: 'opacity:0', 3: 'opacity:1', 93: 'opacity:1', 97: 'opacity:0', 100: 'opacity:0'}, ease='linear')
    izlar = ''.join(_sakrash_izi(s, BX0 + dx * i, BX0 + dx * (i + 1), b, 96) for i, (a, b) in enumerate(vaqt))
    raqam = lambda son, x: _raqam(son, x, SS_Y, 22 if son < 10 else 20, eni=3.2)
    sonlar_svg = ''.join(f'<g transform="translate({BX0 + dx * (i + 1)} {SS_Y})"><g {s.pop(b, 96)}>'
                         f'<g transform="translate({-(BX0 + dx * (i + 1))} {-SS_Y})">{raqam(son, BX0 + dx * (i + 1))}</g></g></g>'
                         for i, ((a, b), son) in enumerate(zip(vaqt, sonlar)))
    if boshi is not None:
        sonlar_svg += f'<g {s.mayin((0, 97), otish=3)}>{raqam(boshi, BX0)}</g>'
    sonlar_svg += chaqna(s, [(BX0 + jami + 18 * yon, SS_Y - 18, 0.7)], 66, 80)
    return (_maysa() + soya(SS_OX, 36, 7) + ona.chiz() + izlar + f'<g {korin}>{_sakrash_soya(s, BX0, yol, jami)}'
            f'<g {st}>{bola.chiz()}</g></g>' + sonlar_svg)


@sahna('a_sakrab_sanash', 1)
def a_sakrab_sanash_1():
    """Hovlida: bola oldinga toʻrt marta sakraydi; har qoʻnishda ikkalasi sonni aytadi — joy ustida 2, 4, 6, 8
    paydo boʻladi, orqada nuqtali yoy qoladi. Oxirida ona chapak chaladi."""
    s = Sahna(10)
    return s.svg(_sakrash_sahna(s, 128, 40, (2, 4, 6, 8)))


@sahna('a_sakrab_sanash', 2)
def a_sakrab_sanash_2():
    """Chapak bilan 5 tadan: ona va bola yuzma-yuz turib, birga toʻrt marta chapak chaladi. Har chapakda
    ikkalasi sonni aytadi — tepada 5, 10, 15, 20 paydo boʻladi; chapak ovozi yoylar bilan taraladi."""
    s = Sahna(10)
    OX, BX = 92, 236
    ona = Ona(s, OX, k=SS_OK, holat='tik').qara(5, 0).kul(0, 4, 72, 100)
    bola = _bola(s, BX, k=SS_BK).qara(-5, -1).kul(72, 100)
    chapak(ona, 8, 72, marta=4, y=-82)
    chapak(bola, 8, 72, marta=4, y=-74)
    vaqt = [16, 32, 48, 64]
    for t_ in vaqt:
        ona.gapir(t_, t_ + 6, qadam=6, kalit=False)
        bola.gapir(t_, t_ + 6, qadam=6, kalit=False)
    o_q, b_q = ona.sahnaga(0, -82), bola.sahnaga(0, -74)
    ovoz = _ovoz(s, o_q[0] + 12, o_q[1], 1, vaqt) + _ovoz(s, b_q[0] - 12, b_q[1], -1, vaqt)
    xs = (130, 168, 210, 254)
    sonlar = ''.join(f'<g transform="translate({x} {SS_Y})"><g {s.pop(t_, 96)}>'
                     f'<g transform="translate({-x} {-SS_Y})">{_raqam(son, x, SS_Y, 22 if son < 10 else 20, eni=3.2)}</g></g></g>'
                     for x, t_, son in zip(xs, vaqt, (5, 10, 15, 20)))
    return s.svg(_maysa() + soya(OX, 36, 7) + ona.chiz() + soya(BX, 28, 6) + bola.chiz() + ovoz + sonlar
                 + chaqna(s, [(266, SS_Y - 10, 0.7), (108, SS_Y + 2, 0.6)], 66, 80))


@sahna('a_sakrab_sanash', 3)
def a_sakrab_sanash_3():
    """Teskari sanash: bola oʻngdan (ustida 10) onaga qarab orqaga toʻrt marta sakraydi; har qoʻnishda
    ikkalasi sonni aytadi — 8, 6, 4, 2. Oxirida ona chapak chaladi."""
    s = Sahna(10)
    return s.svg(_sakrash_sahna(s, 288, -40, (8, 6, 4, 2), boshi=10))


# ---------------- q_xato_dost: bugungi xatom — bugungi sabogʻim ----------------
# Pufakda: xato (rasm) → saboq (chiroq). Saboqning oʻzi chizilmaydi: chiroq — «bir narsa oʻrgandim».

def _chiroq(k=1.0, style=''):
    """Yonib turgan chiroq (lampochka): (0, 0) — shishasining markazi."""
    nur = ''.join(f'<path d="M{9.5 * math.cos(math.radians(u)):.1f} {9.5 * math.sin(math.radians(u)) - 2:.1f} '
                  f'L{13.5 * math.cos(math.radians(u)):.1f} {13.5 * math.sin(math.radians(u)) - 2:.1f}" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
                  for u in (-160, -125, -90, -55, -20))
    return (f'<g transform="scale({k})"><g {style}>{nur}</g>'
            f'<path d="M-3.4 5 Q-3.6 2.6 -5 1 A7 7 0 1 1 5 1 Q3.6 2.6 3.4 5 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M-2.6 -2 Q-3 -5 -0.6 -6" fill="none" stroke="{OQ}" stroke-width="1.4" stroke-linecap="round"/>'
            f'<rect x="-3.6" y="5" width="7.2" height="5" rx="1.4" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M-3.6 7.5 H3.6" stroke="{SIYOH}" stroke-width="1"/></g>')


def _strelka_kichik(k=1.0):
    return (f'<path d="M-7 0 H6 M1.5 -4.5 L6.5 0 L1.5 4.5" fill="none" stroke="{SIYOH}" stroke-width="{2.4 * k:.1f}" '
            f'stroke-linecap="round" stroke-linejoin="round" transform="scale({k})"/>')


def _kuygan_qozon(k=1.0):
    """Xato: kuyib ketgan qozon — tepasida qora tutun."""
    tutun = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SIYOH}" opacity="0.8"/>' for x, y, r in ((-4, -11, 4.2), (2, -15, 4.6), (6, -9, 3.6), (-1, -19, 3.2)))
    return (f'<g transform="scale({k})">{tutun}'
            f'<path d="M-12 -4 H12 Q12 8 0 8 Q-12 8 -12 -4 Z" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-12 -4 H-15 M12 -4 H15" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M-13 -5 H13" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/></g>')


def _tokilgan_stakan(k=1.0):
    """Xato: agʻdarilib ketgan krujka va toʻkilgan suv (koʻlmak, tomchilar)."""
    tomchi = ''.join(f'<path d="M{x} {y - 3} Q{x + 2.2} {y} {x} {y + 1.6} Q{x - 2.2} {y} {x} {y - 3} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="1"/>'
                     for x, y in ((14, -5), (19, -1)))
    return (f'<g transform="scale({k}) translate(-4 0)"><path d="M0 8 Q-3 4 5 3 Q16 1 22 5 Q26 9 15 10 Q6 11 0 8 Z" fill="{AQL}" opacity="0.85" stroke="{SIYOH}" stroke-width="1.3"/>'
            f'<g transform="translate(-14 6) rotate(90)">{stakan(0, 0, 18, rang=QALB, ich=AQL)}</g>{tomchi}</g>')


def _xato_saboq(s, xato, a, k=1.0, kalit=True, oraliq=24):
    """Pufak ichi: xato → chiroq; a dan boshlab birma-bir chiqadi."""
    yiltir = s.harakat(T('scale(1)'), {0: T('scale(1)'), a + 14: T('scale(1)'), a + 17: T('scale(1.25)'), a + 20: T('scale(1)'), 100: T('scale(1)')}, nuqta=(0, -2))
    return _gap(f'<g {s.pop(a, 99.98, kalit=kalit)}>{xato}</g>', f'<g {s.pop(a + 7, 99.98, kalit=kalit)}>{_strelka_kichik(k)}</g>',
                f'<g {s.pop(a + 10, 99.98, kalit=kalit)}>{_chiroq(k * 1.15, style=yiltir)}</g>', oraliq=oraliq)


def _kechki_stol(x0=122, x1=206):
    """Kechki ovqat: stol ustida ikki tarelka (ovqat bilan), non, piyolalar."""
    tarelka = lambda x, y: (f'<ellipse cx="{x}" cy="{y + 3}" rx="22" ry="7.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
                            f'<ellipse cx="{x}" cy="{y + 1}" rx="12" ry="4" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.4"/>'
                            f'<path d="M{x - 6} {y} q3 -3 6 0 q3 -3 6 0" fill="none" stroke="{MUHIT}" stroke-width="2" stroke-linecap="round"/>')
    return (tarelka(x0, 226) + tarelka(x1, 226) + _non((x0 + x1) / 2, 218, 15)
            + _piyola(x0 - 30, 250, 22) + _piyola(x1 + 30, 250, 22))


@sahna('q_xato_dost', 1)
def q_xato_dost_1():
    """Kechki ovqat (derazada oy): navbat bilan har kim bugungi bitta xatosini va sabogʻini aytadi. Avval ona —
    pufagida kuyib ketgan qozon → chiroq. Bola tinglaydi. Soʻng bola — toʻkilgan stakan → chiroq. Ona bosh
    irgʻab tinglaydi; ikkalasi jilmayadi."""
    s = Sahna(14)
    ona, bola = _sy_odamlar(s, BX=264, OX=56)
    ona.qol('ong', _koz_ostida(ona, 'ong', (90, 226)), tomon='past')
    ona.qara(8, 2, yol={0: (8, 2), 100: (8, 2)}).kul(0, 4, 82, 99).gapir(6, 32, qadam=4, kalit=False).qis(40)
    ona.bosh(0, {0: 0, 66: 0, 69: 5, 72: -1, 75: 5, 78: 0, 100: 0})
    bola.qol('ch', _koz_ostida(bola, 'ch', (240, 226)), tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (298, 218)))
    bola.qara(-9, 2).kul(0, 4, 82, 99).gapir(46, 72, qadam=4, kalit=False).qis(20)
    bola.bosh(0, {0: 0, 28: 0, 31: -5, 34: 0, 100: 0})
    o_puf = pufak(120, 30, 100, 42, dum=(-46, 40), ich=_xato_saboq(s, _kuygan_qozon(1.0), 6), style=s.mayin((4, 99.98), otish=3))
    b_puf = pufak(240, 30, 100, 42, dum=(22, 42), ich=_xato_saboq(s, _tokilgan_stakan(1.0), 46), style=s.mayin((44, 99.98), otish=3))
    return s.svg(_kechki_deraza(144, 108, 40, 36) + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _kechki_stol()
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong') + o_puf + b_puf
                 + yurak(166, 86, 0.7, s.suz(84, 98, dy=-12, kalit=False)))


def _nuqtalar(s, a, oraliq=9, r=3.2, kalit=True):
    """Pufak ichida uchta nuqta (oʻylayapti): a, a+4, a+8 da birma-bir."""
    return ''.join(f'<circle cx="{(i - 1) * oraliq}" cy="0" r="{r}" fill="{SIYOH}" {s.mayin((a + i * 4, 99.98), kalit=kalit, otish=2)}/>' for i in range(3))


@sahna('q_xato_dost', 2)
def q_xato_dost_2():
    """Avval ona aytadi — namuna: qoʻlini koʻksiga qoʻyib, oʻz xatosini va sabogʻini aytadi (pufakda kuygan
    qozon → chiroq). Bola diqqat bilan tinglaydi. Soʻng ona kaftini bolaga ochib navbat beradi; bola qoʻlini
    iyagiga qoʻyib oʻylaydi (pufagida uch nuqta)."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s, BX=252, OX=58)
    kok = ona.sahnaga(-3, -80)
    dam_o, navbat = (128, 266), (178, 226)
    _qol_yoli(ona, 'ong', kok, {0: dam_o, 2: dam_o, 7: kok, 36: kok, 41: dam_o, 46: dam_o, 52: navbat, 64: navbat, 70: dam_o, 100: dam_o}, tomon='past')
    ona.qara(8, 3, yol={0: (8, 3), 100: (8, 3)}).kul(0, 4, 70, 99).gapir(8, 34, qadam=4).qis(44)
    ona.bosh(0, {0: 0, 6: 0, 10: 5, 34: 5, 38: 0, 50: 0, 54: 4, 64: 4, 68: 0, 100: 0})
    dam_b = (214, 266)
    b_yol = {p: _koz_ostida(bola, 'ch', v) for p, v in {0: dam_b, 56: dam_b, 100: dam_b}.items()}
    b_yol.update({60: (-5, -101), 84: (-5, -101), 88: b_yol[0]})
    bola.qol('ch', b_yol[0], b_yol, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (300, 266)), tomon='past')
    bola.qara(-9, 1, yol={0: (-9, 1), 58: (-9, 1), 61: (-4, -8), 84: (-4, -8), 88: (-9, 1), 100: (-9, 1)}).qis(26)
    bola.qatlam('ogiz_mmm', (60, 84), kalit=False).qatlam('qosh_baland', (8, 34), kalit=True).kul(88, 99, kalit=False)
    o_puf = pufak(132, 44, 104, 46, dum=(-30, 40), ich=_xato_saboq(s, _kuygan_qozon(1.05), 8), style=s.mayin((6, 99.98), otish=3))
    b_puf = (pufak(250, 50, 62, 36, dum=(14, 34), ich=_nuqtalar(s, 60, kalit=False), style=s.mayin((58, 92), kalit=False, otish=3)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol()
                 + f'<g transform="translate(166 {QC_STOL}) scale(1.3)"><g transform="translate(-166 -226)">{_non(166, 222, 15)}</g></g>'
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong') + o_puf + b_puf)


def _har_xil_paypoq(k=1.0):
    """Kulgili xato: ikki oyoqqa ikki xil paypoq (biri qizil, biri yoʻl-yoʻl koʻk)."""
    yol = ''.join(f'<path d="M-5.6 {y} H5.6" stroke="{OQ}" stroke-width="1.8"/>' for y in (-7, -2, 3))
    return (f'<g transform="scale({k})"><g transform="translate(-10 0) scale(0.6)">{paypoq(0, 0, 1.0, rang=ANOR)}</g>'
            f'<g transform="translate(9 0) scale(0.6)">{paypoq(0, 0, 1.0, rang=AQL)}{yol}</g></g>')


def _masxara_taqiq(s, x, y, style=''):
    """«Masxara emas»: tilini chiqarib, barmogʻi bilan koʻrsatib kulayotgan yuz — ustidan taqiq belgisi."""
    yuz = (f'<circle r="15" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
           f'<path d="M-15 -2 Q-16 -17 0 -17 Q16 -17 15 -2 Q11 -9 0 -11 Q-11 -9 -15 -2 Z" fill="{SIYOH}"/>'
           f'<path d="M-8 -1 L-4 1 L-8 3 M8 -1 L4 1 L8 3" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M-7 6 Q0 9 7 6" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
           f'<path d="M-3.4 7.4 Q-3.6 14 0 14 Q3.6 14 3.4 7.4 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.5" stroke-linejoin="round"/>')
    barmoq = (f'<g transform="translate(17 12)"><rect x="0" y="-2.6" width="13" height="5.2" rx="2.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6"/>'
              f'<rect x="-6" y="-5" width="10" height="10" rx="4" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6"/></g>')
    return (f'<g transform="translate({x} {y})"><g {style}><circle r="33" fill="{OQ}"/>'
            f'<g transform="translate(-6 -2)">{yuz}{barmoq}</g>{taqiq(0, 0, 32)}</g></g>')


@sahna('q_xato_dost', 3)
def q_xato_dost_3():
    """Kulgi bilan, masxara emas: bola kulgili xatosini aytadi — pufagida ikki xil paypoq → chiroq. Ona bilan
    birga maza qilib kulishadi (boshlari chayqaladi, kulgi yoylari, yurakchalar). Tepada belgi: birovni
    barmoq bilan koʻrsatib kulish — mumkin emas."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s, BX=252, OX=58)
    ona.qol('ong', _koz_ostida(ona, 'ong', (128, 266)), tomon='past')
    bola.qol('ch', _koz_ostida(bola, 'ch', (214, 266)), tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (300, 266)), tomon='past')
    ona.qara(8, 2).kul(0, 4, 32, 99).qatlam('ogiz_ochiq', (32, 60), kalit=True).qis(16)
    bola.qara(-8, 1).gapir(6, 28, qadam=4, kalit=False).kul(32, 99).qatlam('ogiz_ochiq', (32, 60), kalit=True)
    chay = {0: 0, 32: 0, 36: -6, 40: 3, 44: -6, 48: 3, 52: -5, 56: 2, 60: 0, 100: 0}
    ona.bosh(0, {k_: v for k_, v in chay.items()})
    bola.bosh(0, {k_: -v for k_, v in chay.items()})
    o_sakra = s.sakra(34, 42, 50, dy=-3, eni=4)
    b_sakra = s.sakra(36, 44, 52, dy=-3, eni=4)
    kulgi = lambda x, y, yon, a: ''.join(f'<path d="M{x + yon * j * 6} {y - 9 - j * 2} Q{x + yon * (j * 6 + 5)} {y} {x + yon * j * 6} {y + 9 + j * 2}" fill="none" '
                                         f'stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round" {s.mayin((a + j * 1.5, 62), kalit=False, otish=3)}/>' for j in range(3))
    b_puf = pufak(244, 42, 100, 44, dum=(18, 42), ich=_xato_saboq(s, _har_xil_paypoq(1.0), 6), style=s.mayin((4, 99.98), otish=3))
    belgi = _masxara_taqiq(s, 142, 50, style=s.pop(64, 99.98))
    yuraklar = (yurak(150, 150, 0.8, s.suz(60, 84, dy=-16, kalit=False)) + yurak(182, 136, 0.6, s.suz(66, 90, dy=-14, kalit=False)))
    return s.svg(f'<g {o_sakra}>{ona.chiz(qolsiz=("ong",))}</g>' + f'<g {b_sakra}>{bola.chiz(qolsiz=("ch", "ong"))}</g>' + _qc_stol()
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + kulgi(14, 118, -1, 34) + kulgi(318, 140, 1, 36) + b_puf + belgi + yuraklar)


# ---------------- j_tejash: tejash idishi ----------------
# Uchta shaffof idish, yorligʻida belgi (soʻz emas): sarflash — xarid sumkasi, yigʻish — oʻsib boruvchi
# tanga ustunlari, yordam — yurak. Tangalar sariq.

def _tanga_yotgan(k=1.0):
    """Yotgan tanga (yonidan, sal tepadan): (0, 0) — pastki markazi."""
    return _fishka(k, rang=QUYOSH)


def _tanga_ustun(soni, k=1.0):
    return ''.join(f'<g transform="translate(0 {-i * 4 * k:.1f})">{_tanga_yotgan(k)}</g>' for i in range(soni))


def _osish_belgi(k=1.0):
    """«Yigʻish» yorligʻi: chapdan oʻngga oʻsib boruvchi uchta tanga ustuni."""
    return (f'<g transform="scale({k})">' + ''.join(f'<g transform="translate({-8 + i * 8} 6)">{_tanga_ustun(i + 1, 0.5)}</g>' for i in range(3))
            + '</g>')


TJ_BELGI = {'sarflash': lambda: _sumka(0.78), 'yigish': lambda: _osish_belgi(1.0), 'yordam': lambda: yurak(0, 1, 0.5)}


def _banka(x, y, w=32, h=46, belgi='', ich='', yh=None):
    """Shaffof idish (oldidan): (x, y) — tubining oʻrtasi. ich: ichidagi tangalar (idish koordinatasida, (0, 0) — tub).
    belgi: yorliqdagi belgi (yorliq idishning yuqori qismida)."""
    hw = w / 2
    tana = f'M{-hw} {-h + 8} Q{-hw} {-h + 4} {-hw + 4} {-h + 4} H{hw - 4} Q{hw} {-h + 4} {hw} {-h + 8} V-4 Q{hw} 0 {hw - 4} 0 H{-hw + 4} Q{-hw} 0 {-hw} -4 Z'
    return (f'<g transform="translate({x} {y})"><path d="{tana}" fill="{AQL_FON}" opacity="0.55"/>{ich}'
            f'<path d="{tana}" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<rect x="{-hw - 2}" y="{-h}" width="{w + 4}" height="6" rx="2.4" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M{-hw + 4} {-h + 12} V{-14}" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" opacity="0.8"/>'
            + (f'<rect x="{-hw + 4}" y="{-h + 10}" width="{w - 8}" height="{yh or w - 10}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.5"/>'
               f'<g transform="translate(0 {-h + 10 + (yh or w - 10) / 2:.1f})">{belgi}</g>' if belgi else '') + '</g>')


@sahna('j_tejash', 1)
def j_tejash_1():
    """Bolaga kichik pul: ona qoʻlidagi uchta tangani bolaning ochiq kaftiga birma-bir qoʻyadi (har birida
    yiltillaydi). Bola kaftini yaqinroq olib qaraydi. Ona aytadi — pufagida tanga → chiroq (oʻrganish uchun)."""
    s = Sahna(12)
    ona, bola = _qc_odamlar(s, BX=248, OX=58)
    KAFT = (182, 238)
    dam_o, ustida = (112, 262), (KAFT[0] - 2, KAFT[1] - 36)
    _qol_yoli(ona, 'ong', ustida, {0: dam_o, 4: dam_o, 10: ustida, 40: ustida, 46: dam_o, 100: dam_o}, tomon='past')
    dam_b, yaqin = (212, 266), (200, 214)
    _qol_yoli(bola, 'ch', KAFT, {0: dam_b, 2: dam_b, 8: KAFT, 44: KAFT, 52: yaqin, 70: yaqin, 76: KAFT, 100: KAFT}, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (298, 266)), tomon='past')
    tushish = (14, 24, 34)
    o_stek = ''.join(ona.kaftda('ong', f'<g {s.korin((a, b), kalit=False)}><g transform="translate(0 {7 / ona.k:.2f}) scale({1 / ona.k:.3f})">'
                                       f'{_tanga_ustun(n_, 1.6)}</g></g>')
                     for n_, a, b in ((3, 0, 14), (2, 14, 24), (1, 24, 34)))
    b_stek = ''.join(bola.kaftda('ch', f'<g {s.korin((a, b), kalit=(n_ == 3))}><g transform="translate(0 {-2 / bola.k:.2f}) scale({1 / bola.k:.3f})">'
                                       f'{_tanga_ustun(n_, 1.6)}</g></g>')
                     for n_, a, b in ((1, 15, 24), (2, 25, 34), (3, 35, 99.98)))
    tush = ''.join(f'<g {s.korin((t_ - 1.5, t_ + 1), kalit=False)}><g {s.yur(KAFT, {0: (ustida[0], ustida[1] + 7), t_ - 1.5: (ustida[0], ustida[1] + 7), t_ + 1: (KAFT[0], KAFT[1] - 2 - i * 6.4), 100: (KAFT[0], KAFT[1])})}>'
                   f'{_tanga_yotgan(1.6)}</g></g>' for i, t_ in enumerate((14, 24, 34)))
    ona.qara(9, 5, yol={0: (9, 5), 46: (9, 5), 50: (9, 0), 100: (9, 0)}).kul(0, 4, 74, 99).gapir(52, 66, qadam=4, kalit=False)
    bola.qara(-7, 7, yol={0: (-7, 7), 44: (-7, 7), 50: (-6, 4), 72: (-6, 4), 76: (-7, 7), 100: (-7, 7)}).kul(36, 99)
    yilt = chaqna(s, [(KAFT[0] + 16, KAFT[1] - 18, 0.55)], 14, 22) + chaqna(s, [(KAFT[0] - 16, KAFT[1] - 22, 0.55)], 24, 32) \
        + chaqna(s, [(KAFT[0] + 14, KAFT[1] - 28, 0.6)], 34, 44)
    puf = pufak(134, 44, 92, 44, dum=(-30, 40), ich=_gap(_tanga(1.7), _strelka_kichik(1.0), _chiroq(1.2), oraliq=26),
                style=s.mayin((50, 99.98), otish=3))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol()
                 + bola.qol_svg('ch') + b_stek + tush + bola.qol_svg('ong') + ona.qol_svg('ong') + o_stek + yilt + puf)


TJ_TK = 1.3         # idishdagi tanga


@sahna('j_tejash', 2)
def j_tejash_2():
    """Uch idishga boʻlish: stolda uchta shaffof idish (yorliqlarida sumka, oʻsuvchi ustunlar, yurak). Bola
    chap kaftidagi uchta tangadan birini olib birinchi idishga, keyingisini ikkinchisiga, oxirgisini
    uchinchisiga tashlaydi — har birida tangalar bittaga koʻpayadi. Ona bosh irgʻab kuzatadi."""
    s = Sahna(12)
    ona, bola = _qc_odamlar(s, BX=252, OX=56)
    JY, JW, JH = QC_STOL + 6, 34, 58
    JX = (150, 192, 234)
    BOR = (1, 2, 1)
    KAFT = (268, 238)
    OLISH = (KAFT[0] - 2, KAFT[1] - 10)
    dam_b = (250, 254)
    tashlash = (8, 28, 48)
    yol = {0: dam_b, 3: dam_b}
    for a, x in zip(tashlash, JX):
        yol.update({a: OLISH, a + 2: OLISH, a + 5: (x + 6, JY - JH - 16), a + 8: (x + 2, JY - JH - 6), a + 10: (x + 2, JY - JH - 6)})
    yol[60], yol[100] = dam_b, dam_b
    _qol_yoli(bola, 'ch', dam_b, yol, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', KAFT), tomon='past')
    k_ = 1 / bola.k
    qolda = ''.join(bola.kaftda('ch', f'<g {s.korin((a + 1, a + 9), kalit=False)}><g transform="translate(0 {5 * k_:.2f}) scale({k_:.3f})">'
                                      f'{_tanga_yotgan(TJ_TK)}</g></g>') for a in tashlash)
    kaftda = ''.join(bola.kaftda('ong', f'<g {s.korin((a, b), kalit=(n_ == 0))}><g transform="translate(0 {-3 * k_:.2f}) scale({k_:.3f})">'
                                        f'{_tanga_ustun(n_, TJ_TK)}</g></g>')
                     for n_, a, b in ((3, 0, 9), (2, 9, 29), (1, 29, 49), (0, 49, 99.98)) if n_)
    bankalar = ''
    for i, (a, x, belgi) in enumerate(zip(tashlash, JX, ('sarflash', 'yigish', 'yordam'))):
        tepa = -2 - BOR[i] * 4 * TJ_TK
        qoyish = bola.sahnaga(*_koz_ostida(bola, 'ch', (x + 2, JY - JH - 6)))
        p0 = (qoyish[0] - x, qoyish[1] + 5 - JY)
        tush = (f'<g {s.harakat("opacity:1", {0: "opacity:0", a + 9: "opacity:0", a + 9.01: "opacity:1", 95: "opacity:1", 98: "opacity:0", 100: "opacity:0"}, ease="linear")}>'
                f'<g {s.yur((0, tepa), {0: p0, a + 9: p0, a + 13: (0, tepa), 100: (0, tepa)})}>{_tanga_yotgan(TJ_TK)}</g></g>')
        bankalar += _banka(x, JY, JW, JH, TJ_BELGI[belgi](), _tanga_ustun(BOR[i], TJ_TK) + tush)
        bankalar += chaqna(s, [(x + 14, JY - JH - 4, 0.5)], a + 12, a + 20)
    bola.qara(-6, 7, yol={0: (-2, 7), 6: (2, 7), 9: (-4, 6), 26: (1, 7), 29: (-4, 6), 46: (1, 7), 49: (-2, 6), 62: (-6, 6), 100: (-6, 6)}).kul(64, 99)
    ona.qara(9, 6).kul(0, 4, 64, 99).bosh(0, {0: 0, 20: 0, 23: 4, 26: 0, 40: 0, 43: 4, 46: 0, 60: 0, 63: 4, 66: 0, 100: 0})
    ona.qol('ong', _koz_ostida(ona, 'ong', (108, 266)), tomon='past')
    ch_orqa, ch_old = _ikki_qatlam(s, bola, 'ch', ((4, 60),), ich=qolda)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + ona.qol_svg('ong')
                 + bola.qol_svg('ong') + kaftda + ch_orqa + bankalar + ch_old)


def _maqsad_rasm(k=1.0):
    """Maqsad rasmi (velosiped) — yopishqoq tasmalar bilan: (0, 0) — markazi."""
    tasma = ''.join(f'<rect x="{x - 5}" y="{y - 2.5}" width="10" height="5" rx="1" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="0.8" '
                    f'opacity="0.9" transform="rotate({u} {x} {y})"/>' for x, y, u in ((-15, -12, -30), (15, -12, 30)))
    return (f'<g transform="scale({k})"><rect x="-18" y="-14" width="36" height="28" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
            + narsa('velosiped', 0, 1, 30) + tasma + '</g>')


def _kun_deraza(s, x, y, w, h, kunlar):
    """Deraza: kunduz (quyosh, ochiq osmon) va kecha (oy, toʻq osmon) almashadi. kunlar: kunduz oraliqlari."""
    kun = s.korin(*kunlar)
    yul = ''.join(f'<g transform="translate({x + dx} {y + dy}) scale(0.36)">{_yulduz(1.0)}</g>' for dx, dy in ((w * 0.75, 9), (w * 0.3, 10)))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'{_oy_yarim(x + w * 0.55, y + h * 0.62, 6)}{yul}'
            f'<g {kun}><rect x="{x + 1.2}" y="{y + 1.2}" width="{w - 2.4}" height="{h - 2.4}" rx="2" fill="{AQL_FON}"/>'
            f'{_quyosh(x + w * 0.5, y + h * 0.55, 7)}</g>'
            f'<path d="M{x + w / 2} {y} V{y + h}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{x - 4}" y="{y + h}" width="{w + 8}" height="5" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>')


@sahna('j_tejash', 3)
def j_tejash_3():
    """Maqsad: bola yigʻish idishiga velosiped rasmini yopishtiradi. Soʻng kunlar oʻtadi (derazada kun va tun
    almashadi): har kuni bola idishga bitta tanga tashlaydi — tangalar ustuni koʻtariladi. Bola kuzatib
    quvonadi, rasm yiltillaydi; ona yonida jilmayadi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=252, OX=46)
    JX, JY, JW, JH = 162, QC_STOL + 6, 62, 108
    TK = 1.6
    RASM = (JX, JY - JH + 52)
    dam_b = (214, 268)
    yol = {0: dam_b, 3: dam_b, 9: (RASM[0] + 4, RASM[1] + 6), 15: (RASM[0] + 4, RASM[1] + 6), 19: dam_b}
    kunlar = [(28, 40), (44, 56), (60, 72), (76, 88)]
    BOR = 2
    for c0, c1 in kunlar:
        yol.update({c0 + 1: dam_b, c0 + 4: (JX + 6, JY - JH - 10), c0 + 6: (JX + 4, JY - JH - 4), c0 + 7: (JX + 4, JY - JH - 4), c0 + 10: dam_b})
    yol[100] = dam_b
    _qol_yoli(bola, 'ch', dam_b, yol, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (300, 268)), tomon='past')
    k_ = 1 / bola.k
    rasm_qolda = bola.kaftda('ch', f'<g {s.korin((0, 15), kalit=False)}><g transform="translate({-4 * k_:.2f} {-6 * k_:.2f}) scale({k_:.3f})">{_maqsad_rasm(1.0)}</g></g>')
    rasm = f'<g {s.harakat("opacity:1", {0: "opacity:0", 15: "opacity:0", 15.01: "opacity:1", 95: "opacity:1", 98: "opacity:0", 100: "opacity:0"}, ease="linear")}><g transform="translate({RASM[0]} {RASM[1]})">{_maqsad_rasm(1.0)}</g></g>'
    tanga_q = ''.join(bola.kaftda('ch', f'<g {s.korin((c0 + 1, c0 + 7), kalit=False)}><g transform="translate(0 {5 * k_:.2f}) scale({k_:.3f})">{_tanga_yotgan(TK)}</g></g>')
                      for c0, c1 in kunlar)
    ich = _tanga_ustun(BOR, TK)
    for i, (c0, c1) in enumerate(kunlar):
        q = bola.sahnaga(*_koz_ostida(bola, 'ch', (JX + 4, JY - JH - 4)))
        p0, tepa = (q[0] - JX, q[1] + 5 - JY), -(BOR + i) * 4 * TK
        ich += (f'<g {s.harakat("opacity:1", {0: "opacity:0", c0 + 7: "opacity:0", c0 + 7.01: "opacity:1", 95: "opacity:1", 98: "opacity:0", 100: "opacity:0"}, ease="linear")}>'
                f'<g {s.yur((0, tepa), {0: p0, c0 + 7: p0, c0 + 11: (0, tepa), 100: (0, tepa)})}>{_tanga_yotgan(TK)}</g></g>')
    banka = _banka(JX, JY, JW, JH, _osish_belgi(1.0), ich, yh=20)
    deraza = _kun_deraza(s, 188, 10, 50, 40, [(0, 28), (34, 44), (50, 60), (66, 76), (82, 100)])
    bola.qara(-7, 5, yol={0: (-7, 5), 20: (-7, 5), 24: (-7, 8), 88: (-7, 8), 91: (-5, 2), 100: (-5, 2)}).kul(90, 99).qis(30, 62)
    bola.qatlam('qosh_baland', (40, 88), kalit=False)
    ona.qara(9, 6, yol={0: (9, 6), 88: (9, 6), 91: (9, 2), 100: (9, 2)}).kul(0, 4, 88, 99)
    ona.qol('ong', _koz_ostida(ona, 'ong', (98, 268)), tomon='past')
    ch_orqa, ch_old = _ikki_qatlam(s, bola, 'ch', ((2, 20), *((c0, c0 + 11) for c0, c1 in kunlar)), ich=rasm_qolda + tanga_q)
    return s.svg(deraza + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + ona.qol_svg('ong') + bola.qol_svg('ong')
                 + ch_orqa + banka + rasm + ch_old
                 + chaqna(s, [(RASM[0] + 24, RASM[1] - 16, 0.7), (RASM[0] - 26, RASM[1] - 10, 0.55)], 88, 98))


# ---------------- j_oila_kengash: oilaviy kengash ----------------
# Stol ortida butun oila: ota, ona, opa va bola. Qoida varagʻi soʻzsiz: mavzu belgisi va chiziqlar.

OK_X = {'ota': 46, 'ona': 124, 'qiz': 208, 'bola': 286}
OK_KK, OK_BK = 1.24, 1.38           # kattalar va bolalar
OK_YELKA = 180                      # kattalar yelkasi (bolalarniki biroz pastroq)


def _oila_stolda(s):
    ota = Ota(s, OK_X['ota'], y=OK_YELKA - 8 + 156 * 1.28, k=1.28)
    ona = Ona(s, OK_X['ona'], y=OK_YELKA + 93 * OK_KK, k=OK_KK)
    qiz = _ortoq(s, OK_X['qiz'], y=OK_YELKA + 10 + 93 * OK_BK, k=OK_BK)
    bola = _bola(s, OK_X['bola'], y=OK_YELKA + 12 + 93 * OK_BK, k=OK_BK)
    return ota, ona, qiz, bola


def _oila_belgi(k=1.0):
    """Kalendar katagi uchun: stol atrofida toʻrt bosh (oila yigʻilishi)."""
    boshlar = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{SIYOH}" stroke-width="1"/>'
                      for x, y, r, c in ((-6, -3, 2.6, AQL), (-2, -4, 2.6, MUHIT), (2.5, -2, 2, JAMIYAT), (6, -2, 2, QUYOSH)))
    return f'<g transform="scale({k})">{boshlar}<rect x="-8" y="0" width="16" height="3.4" rx="1.2" fill="{TANA}" stroke="{SIYOH}" stroke-width="1"/></g>'


def _hafta_tasma(s, x, y, yur=None, kalit_kun=6, belgili=6):
    """Devordagi hafta: yetti katak, `belgili` katakda oila belgisi. yur: {foiz: katak} — yoritgich yuradi."""
    W, H = 20, 22
    katak = ''.join(f'<rect x="{x + i * W}" y="{y}" width="{W - 2}" height="{H}" rx="3" fill="{QUYOSH_OCH if i == belgili else OQ}" '
                    f'stroke="{SIYOH}" stroke-width="1.5"/>' for i in range(7))
    belgi = f'<g transform="translate({x + belgili * W + (W - 2) / 2} {y + H / 2 + 1})">{_oila_belgi(1.0)}</g>'
    ramka = f'<rect x="{x - 2}" y="{y - 2}" width="{W + 2}" height="{H + 4}" rx="4" fill="none" stroke="{ANOR}" stroke-width="3"/>'
    st = s.sur((kalit_kun * W, 0), {p: (v * W, 0) for p, v in yur.items()}, ease='ease-in-out') if yur else ''
    return (f'<rect x="{x - 6}" y="{y - 12}" width="{7 * W + 10}" height="{H + 18}" rx="4" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2"/>'
            + ''.join(f'<circle cx="{x + cx}" cy="{y - 12}" r="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4"/>' for cx in (20, 68, 116))
            + katak + belgi + f'<g {st}>{ramka}</g>')


def _kelish(s, a, dy=36, kalit=True):
    """a da stol ortidan koʻtarilib oʻz oʻrniga oʻtiradi (asta paydo boʻlib); sikl oxirida asta ketadi.
    Yon tomondan emas: shunda kelayotgan odam yonidagining ustidan oʻtmaydi."""
    sur = s.sur((0, 0), {0: (0, dy), a: (0, dy), a + 6: (0, 0), 94: (0, 0), 98: (0, dy), 100: (0, dy)})
    kor = s.harakat('opacity:1', {0: 'opacity:0', a: 'opacity:0', a + 5: 'opacity:1', 94: 'opacity:1', 98: 'opacity:0', 100: 'opacity:0'}, ease='linear')
    return sur, kor


@sahna('j_oila_kengash', 1)
def j_oila_kengash_1():
    """Haftada bir marta: devordagi haftalik kalendarda yoritgich kunma-kun yuradi va oila belgisi bor kunga
    yetadi — katak yiltillaydi. Shunda oila stol atrofiga birma-bir kelib oʻtiradi: ota, ona, opa, bola."""
    s = Sahna(12)
    ota, ona, qiz, bola = _oila_stolda(s)
    yur = {0: 0, 4: 0}
    for i in range(1, 7):
        yur[4 + i * 5] = i
        yur[4 + i * 5 + 1.5] = i
    yur.update({95: 6, 98: 0, 100: 0})
    tasma = _hafta_tasma(s, 96, 22, yur)
    kelish = {'ota': 40, 'ona': 46, 'qiz': 52, 'bola': 58}
    odamlar = ''
    for nom, odam in (('ota', ota), ('ona', ona), ('qiz', qiz), ('bola', bola)):
        a = kelish[nom]
        odam.qara(4 if odam.x < 165 else -4, 2).kul(0, 4, a + 10, 99).qis(a + 20)
        sur, kor = _kelish(s, a)
        odamlar += f'<g {kor}><g {sur}>{odam.chiz()}</g></g>'
    yilt = chaqna(s, [(96 + 6 * 20 + 20, 18, 0.6), (96 + 6 * 20 - 4, 52, 0.5)], 34, 46)
    return s.svg(tasma + odamlar + _sy_stol() + yilt)


def _kichik_soat(k=1.0, mil=60):
    """Kichik soat yuzi (raqamsiz): katta mil tepaga, kichik mil `mil` darajada."""
    return (f'<g transform="scale({k})"><circle r="7" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M0 0 V-5" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M0 0 L{3.6 * math.sin(math.radians(mil)):.1f} {-3.6 * math.cos(math.radians(mil)):.1f}" stroke="{ANOR}" stroke-width="1.8" stroke-linecap="round"/></g>')


def _mavzu_belgi(tur, k=1.0, mil=60):
    """Masala belgisi: 'ekran' — ekran va soat (ekran vaqti), 'yumush' — supurgi (uy yumushlari)."""
    if tur == 'ekran':
        return (f'<g transform="scale({k})">{narsa("ekran", -3, 0, 24)}'
                f'<g transform="translate(9 7)">{_kichik_soat(1.0, mil)}</g></g>')
    return f'<g transform="scale({k})">{supurgi(0, -14, uzun=34, burchak=-28, k=0.55)}</g>'


def _mavzu_karta(tur, k=1.0):
    """Stolda tik turgan karta (masala), ichida belgi: (0, 0) — kartaning pastki oʻrtasi."""
    return (f'<g transform="scale({k})"><rect x="-20" y="-34" width="40" height="34" rx="5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<g transform="translate(0 -17)">{_mavzu_belgi(tur, 1.0)}</g></g>')


@sahna('j_oila_kengash', 2)
def j_oila_kengash_2():
    """Bitta masala: stolda ikki karta — ekran va soat (ekran vaqti) hamda supurgi (uy yumushlari). Ona
    navbat bilan ikkalasini koʻrsatadi, oila qaraydi. Bittasi tanlanadi: supurgi kartasi chetga oladi,
    ekran kartasini ona stol oʻrtasiga qoʻyadi — u yiltillaydi. Hamma bosh irgʻaydi."""
    s = Sahna(12)
    ota, ona, qiz, bola = _oila_stolda(s)
    A0, B0, M = (146, 244), (204, 244), (174, 242)
    dam_o = (112, 246)
    tegish = lambda p: (p[0] + 4, p[1] - 38)
    _qol_yoli(ona, 'ong', dam_o, {0: dam_o, 4: dam_o, 9: tegish(A0), 15: tegish(A0), 19: tegish(B0), 25: tegish(B0), 29: dam_o,
                                  34: tegish(A0), 37: tegish(A0), 44: tegish(M), 47: tegish(M),
                                  52: dam_o, 100: dam_o}, tomon='past')
    qarash = {'ota': (6, 7), 'ona': (5, 8), 'qiz': (-5, 7), 'bola': (-7, 7)}
    for nom, odam in (('ota', ota), ('ona', ona), ('qiz', qiz), ('bola', bola)):
        dx, dy = qarash[nom]
        odam.qara(dx, dy, yol={0: (dx, dy), 8: (dx - 2, dy), 16: (dx - 2, dy), 20: (dx + 2, dy), 28: (dx + 2, dy), 34: (dx, dy), 100: (dx, dy)})
        odam.kul(0, 4, 56, 99).bosh(0, {0: 0, 54: 0, 57: 4, 60: 0, 63: 4, 66: 0, 100: 0})
    ona.gapir(8, 14, qadam=3, kalit=False).gapir(19, 25, qadam=3, kalit=False)
    a_yol = s.yur(M, {0: A0, 37: A0, 44: M, 100: M})
    a_kat = s.harakat(T('scale(1)'), {0: T('scale(1)'), 44: T('scale(1)'), 48: T('scale(1.25)'), 52: T('scale(1.15)'), 100: T('scale(1.15)')}, nuqta=(0, 0))
    karta_a = f'<g {a_yol}><g {a_kat}>{_mavzu_karta("ekran", 1.2)}</g></g>'
    b_yol = s.yur((B0[0] + 50, B0[1]), {0: B0, 30: B0, 38: (B0[0] + 50, B0[1]), 100: (B0[0] + 50, B0[1])})
    b_kor = s.harakat('opacity:0', {0: 'opacity:1', 30: 'opacity:1', 38: 'opacity:0', 100: 'opacity:0'}, ease='linear')
    karta_b = f'<g {b_kor}><g {b_yol}>{_mavzu_karta("yumush", 1.2)}</g></g>'
    yorit = (f'<rect x="{A0[0] - 28}" y="{A0[1] - 45}" width="56" height="49" rx="8" fill="{QUYOSH}" {s.mayin((7, 17), kalit=False, otish=2)}/>'
             f'<rect x="{B0[0] - 28}" y="{B0[1] - 45}" width="56" height="49" rx="8" fill="{QUYOSH}" {s.mayin((17, 27), kalit=False, otish=2)}/>')
    return s.svg(''.join(o.chiz(qolsiz=('ong',)) if o is ona else o.chiz() for o in (ota, ona, qiz, bola)) + _sy_stol()
                 + yorit + ona.qol_svg('ong') + karta_b + karta_a
                 + chaqna(s, [(M[0] + 32, M[1] - 50, 0.65), (M[0] - 34, M[1] - 40, 0.5)], 46, 60))


OK_QOIDA_W, OK_QOIDA_H = 52, 64
OK_QATOR = [[(-16, 8), (16, 8)], [(-16, 15), (10, 15)], [(-16, 22), (14, 22)]]


def _qoida_varaq(s=None, chizish=None, k=1.0):
    """Qoida varagʻi (soʻzsiz): tepada masala belgisi, uch qator chiziq, pastda oilaning toʻrt «imzosi» (rangli
    nuqta). chizish: [(a, b)] — har qator shu oraliqda yoziladi (boʻlmasa tayyor)."""
    w, h = OK_QOIDA_W, OK_QOIDA_H
    qatorlar = ''
    for i, q in enumerate(OK_QATOR):
        if chizish:
            qatorlar += _chiziq(s, q, *chizish[i], rang=SIYOH, eni=2.2)
        else:
            qatorlar += f'<path d="M{q[0][0]} {q[0][1]} H{q[1][0]}" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/>'
    imzo = ''.join(f'<circle cx="{-15 + i * 10}" cy="{h / 2 - 8}" r="3" fill="{c}" stroke="{SIYOH}" stroke-width="1"/>'
                   for i, c in enumerate((AQL, MUHIT, JAMIYAT, QUYOSH)))
    return (f'<g transform="scale({k})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<g transform="translate(0 {-h / 2 + 15})">{_mavzu_belgi("ekran", 0.9)}</g><g transform="translate(0 -6)">{qatorlar}</g>{imzo}</g>')


@sahna('j_oila_kengash', 3)
def j_oila_kengash_3():
    """Har kim fikr aytadi: navbat bilan ota, ona, opa va bola gapiradi — pufaklarida ekran va soat (har kimniki
    oʻzicha). Soʻng ona stoldagi varaqqa qoidani yozadi, hamma qaraydi. Varaq devorga koʻtarilib ilinadi
    (qadoqcha bilan), hamma unga qarab jilmayadi."""
    s = Sahna(14)
    ota, ona, qiz, bola = _oila_stolda(s)
    navbat = (('ota', ota, 4, 30), ('ona', ona, 15, 60), ('qiz', qiz, 26, 120), ('bola', bola, 37, 160))
    pufaklar = ''
    for nom, odam, a, mil in navbat:
        odam.gapir(a + 1, a + 9, qadam=3, kalit=False)
        x = OK_X[nom]
        dum = (-6, 34) if nom in ('ota', 'ona') else (6, 34)
        pufaklar += pufak(x + (6 if nom == 'ota' else 0), 50, 50, 40, dum=dum, ich=f'<g transform="translate(-4 0)">{narsa("ekran", -6, 0, 22)}'
                          f'<g transform="translate(9 6) scale(1.25)">{_kichik_soat(1.0, mil)}</g></g>', style=s.mayin((a, a + 11), kalit=False, otish=2))
    V = (170, 236)                                     # stoldagi varaq (yotgan)
    VY = 0.5
    chizish = [(56, 59), (61.5, 64.5), (67, 70)]
    yotgan_ich = _qoida_varaq(s, chizish)
    kor_yot = s.harakat('opacity:0', {0: 'opacity:0', 50: 'opacity:0', 52: 'opacity:1', 74: 'opacity:1', 77: 'opacity:0', 100: 'opacity:0'}, ease='linear')
    yotgan = f'<g {kor_yot}><g transform="translate({V[0]} {V[1]}) scale(1 {VY})">{yotgan_ich}</g></g>'
    sahna_nuqta = lambda p: (V[0] + p[0], V[1] + (p[1] - 6) * VY)
    qalam = {0: (112, 246), 50: (112, 246), 54: sahna_nuqta((-16, 2))}
    for (a, b), q in zip(chizish, OK_QATOR):
        qalam[a] = sahna_nuqta(q[0])
        qalam[b] = sahna_nuqta(q[1])
    qalam.update({73: (112, 246), 100: (112, 246)})
    _qol_yoli(ona, 'ong', (112, 246), {t_: (p[0] + 3, p[1] - 4) if 52 <= t_ <= 72 else p for t_, p in qalam.items()}, tomon='past')
    ruchka = ona.kaftda('ong', f'<g {s.korin((50, 74), kalit=False)}><g transform="scale({1 / ona.k:.3f})">{_ruchka(1.0)}</g></g>',
                        siljish=(-3 / ona.k, 4 / ona.k))
    DEVOR = (168, 44)
    tik_kat = s.harakat(T('scale(1)'), {0: T('scale(0.4)'), 76: T('scale(0.4)'), 82: T('scale(1.08)'), 85: T('scale(1)'), 100: T('scale(1)')}, nuqta=(0, 0))
    kor_tik = s.harakat('opacity:1', {0: 'opacity:0', 76: 'opacity:0', 79: 'opacity:1', 96: 'opacity:1', 99: 'opacity:0', 100: 'opacity:0'}, ease='linear')
    tik = f'<g {kor_tik}><g transform="translate({DEVOR[0]} {DEVOR[1]})"><g {tik_kat}>{_qoida_varaq()}</g></g></g>'
    pin = f'<g transform="translate({DEVOR[0]} {DEVOR[1] - OK_QOIDA_H / 2 + 3})"><g {s.pop(84, 96)}><circle r="4.2" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.6"/></g></g>'
    qarash = {'ota': (6, 4), 'ona': (6, 6), 'qiz': (-5, 4), 'bola': (-7, 4)}
    for nom, odam, a, mil in navbat:
        dx, dy = qarash[nom]
        sx = 4 if OK_X[nom] < OK_X[navbat[[n_[0] for n_ in navbat].index(nom)][0]] else 0
        yol = {0: (dx, dy)}
        for nom2, o2, a2, m2 in navbat:
            if nom2 != nom:
                d = 7 if OK_X[nom2] > OK_X[nom] else -7
                yol[a2 + 1], yol[a2 + 10] = (d, 1), (d, 1)
            else:
                yol[a2 + 1], yol[a2 + 10] = (dx, 0), (dx, 0)
        yol.update({50: (5 if OK_X[nom] < 168 else -5, 8), 74: (5 if OK_X[nom] < 168 else -5, 8),
                    78: (3 if OK_X[nom] < 168 else -3, -8), 100: (3 if OK_X[nom] < 168 else -3, -8)})
        odam.qara(*yol[100], yol=dict(sorted(yol.items())))
        odam.kul(0, 4, 84, 99)
    return s.svg(tik + pin + ''.join(o.chiz(qolsiz=('ong',)) if o is ona else o.chiz() for o in (ota, ona, qiz, bola)) + _sy_stol()
                 + yotgan + ona.qol_svg('ong') + ruchka + pufaklar
                 + chaqna(s, [(DEVOR[0] + 34, DEVOR[1] - 26, 0.7), (DEVOR[0] - 36, DEVOR[1] + 6, 0.55)], 84, 96))
