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
from .y24_36 import _quyosh
from .y36_48 import _qol_yoli, _koz_ostida, _sy_odamlar, _sy_stol, _zar
from .y48_60 import _bola, _ortoq, _chapaklar, _ovoz, _yurish_bolak
from .y60_72 import _lupa, _ruchka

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
