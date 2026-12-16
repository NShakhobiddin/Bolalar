"""19-guruh: tadqiqotdan qoʻshilgan 6–8 yoshli oʻyinlar: a_tovush_almash, a_teskari_ayt, j_buvim.
Bola 6–8 yoshda: `Ogil` (sariq kiyimda). Rasm oʻzbek va rus tilida bir xil: soʻz va harf yozilmaydi —
tovush rangli boʻlakcha, son raqam bilan, narsa belgi bilan beriladi."""

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _sorov_belgi
from .y24_36 import _gap, _non, _piyola
from .y36_48 import _qh_xona, _sy_stol, _raqam, _mini_odamcha, _buvi_yuz
from .y36_48b import _st_odamlar, _yol
from .y48_60 import _bola
from .y48_60b import _oyla, _koptok
from .y60_72 import _tovush_blok, _almash_belgi
from .y60_72b import _ih_odamlar, IH_OX, IH_BX


# ---------------- Buvi ----------------

class Buvi(Ona):
    """Buvi: onaning qomati, boshida gulli roʻmol (Qalb rangida, oq nuqtali), peshonasida oq soch."""

    def __init__(self, sahna, x, y=YER, k=1.0, libos=TANA, **kw):
        super().__init__(sahna, x, y, k, libos=libos, **kw)

    def _bosh(self):
        sw = KONTUR / (self.sk * self.BOSH_K)
        nuqta = ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="{OQ}"/>' for x, y in ((-24, -120), (24, -118), (-18, -104), (18, -104), (0, -100)))
        orqa = (f'<path d="M-29 -132 Q-31 -166 0 -167 Q31 -166 29 -132 Q31 -112 24 -98 Q0 -92 -24 -98 Q-31 -112 -29 -132 Z" '
                f'fill="{QALB}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>' + nuqta)
        old = (f'<path d="M-22 -136 Q-20 -151 0 -152 Q20 -151 22 -136 Q14 -145 0 -145.5 Q-14 -145 -22 -136 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw * 0.7:.2f}"/>'
               f'<path d="M-26.5 -133 Q-27 -163 0 -164 Q27 -163 26.5 -133 Q24 -150 0 -151.5 Q-24 -150 -26.5 -133 Z" fill="{QALB}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
               + ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="{OQ}"/>' for x, y in ((-14, -156), (0, -159), (14, -156))))
        return self._bosh_guruh(orqa, self.KONTUR_D, old)


# ---------------- a_tovush_almash: Bitta tovushni almashtir ----------------
# Stol ortida ona va bola (yaqin kadr). Soʻz — uchta rangli boʻlakcha (har tovush bittadan). Almashtirilgan
# birinchi tovush — boshqa rangdagi boʻlakcha. Soʻz va harf yozilmaydi: rasm ikki tilda bir xil.

TA_ESKI, TA_YANGI = 0, 3          # birinchi tovush: koʻk (AQL) -> yashil (MUHIT)
TA_ORALIQ = 30


def _ta_qator(s, birinchi, vaqtlar, oxir=97, kalit=True):
    """Pufak ichidagi soʻz: uchta boʻlakcha, birinchisi `birinchi` rangda. vaqtlar: har biri chiqadigan foiz."""
    ranglar = (birinchi, 1, 2)
    return _gap(*(f'<g {s.pop(t, oxir, kalit=kalit)}>{_tovush_blok(r)}</g>' for r, t in zip(ranglar, vaqtlar)), oraliq=TA_ORALIQ)


@sahna('a_tovush_almash', 1)
def a_tovush_almash_1():
    """Ona qisqa soʻz aytadi: pufakda uchta boʻlakcha birin-ketin chiqadi. Keyin soʻraydi: birinchi boʻlakcha
    tepaga koʻtarilib yoʻqoladi, oʻrniga boshqa rangli boʻlakcha tushadi va yonida soʻroq belgisi. Bola iyagini
    ushlab oʻylaydi."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    ona.qara(8, 4).kul(0, 99).gapir(6, 30, qadam=8, kalit=False).gapir(44, 62, qadam=6, kalit=False)
    bola.qara(-8, 2, {0: (-8, 2), 66: (-8, 2), 70: (-4, -6), 94: (-4, -6), 98: (-8, 2), 100: (-8, 2)})
    bola.qatlam('qosh_baland', (44, 96), kalit=True)
    _yol(bola, 'ch', 'dam', {0: 'dam', **{k: bola.sahnaga(*v) if isinstance(v, tuple) else v for k, v in _oyla(bola, 'ch', 70, 94).items()}, 100: 'dam'})
    x0 = -TA_ORALIQ - 16
    eski = (f'<g {s.sur((0, -14), {0: (0, 0), 44: (0, 0), 52: (0, -14), 100: (0, -14)})}>'
            f'<g {s.korin((8, 52), kalit=False)}>{_tovush_blok(TA_ESKI)}</g></g>')
    yangi = (f'<g {s.sur((0, 0), {0: (0, -14), 52: (0, -14), 60: (0, 0), 100: (0, 0)})}>'
             f'<g {s.korin((52, 98))}>{_tovush_blok(TA_YANGI)}</g></g>')
    ich = (f'<g transform="translate({x0} 0)">{eski}{yangi}</g>'
           f'<g transform="translate({x0 + TA_ORALIQ} 0)"><g {s.pop(16, 97)}>{_tovush_blok(1)}</g></g>'
           f'<g transform="translate({x0 + 2 * TA_ORALIQ} 0)"><g {s.pop(24, 97)}>{_tovush_blok(2)}</g></g>'
           f'<g transform="translate({x0 + 2 * TA_ORALIQ + 32} 0)"><g {s.pop(62, 97)}>{_sorov_belgi(0, 0, 1.1)}</g></g>')
    puf = pufak(150, 50, 136, 50, dum=(-46, 40), ich=ich, style=s.mayin((4, 98)))
    return s.svg(ona.chiz() + bola.chiz() + _sy_stol() + puf)


@sahna('a_tovush_almash', 2)
def a_tovush_almash_2():
    """Bola yangi soʻzni aytadi: uning pufagida yangi rangli boʻlakcha va qolgan ikkitasi. Soʻz kulgili chiqdi —
    ikkalasi kulib yuboradi, ona bosh irgʻaydi."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    bola.qara(-8, 2).kul(0, 99).gapir(8, 34, qadam=8, kalit=False).qatlam('ogiz_ochiq', (52, 76), kalit=True)
    bola.bosh(0, {0: 0, 50: 0, 54: -4, 58: 3, 62: -4, 66: 3, 70: 0, 100: 0})
    ona.qara(8, 4).kul(0, 99).qatlam('ogiz_ochiq', (52, 76), kalit=False)
    ona.bosh(0, {0: 0, 50: 0, 54: 4, 58: -3, 62: 4, 66: 0, 80: 0, 83: 5, 86: 0, 89: 5, 92: 0, 100: 0})
    puf = pufak(200, 46, 108, 48, dum=(24, 40), ich=_ta_qator(s, TA_YANGI, (10, 18, 26)), style=s.mayin((6, 98)))
    return s.svg(ona.chiz() + bola.chiz() + _sy_stol() + puf
                 + chaqna(s, [(120, 92, 0.6), (290, 100, 0.6)], 54, 70))


TA_KARTA = [(162, 236), (198, 236), (234, 236)]   # stol ustidagi kartalar qatori
TA_DASTA = (120, 236)                            # yangi kartalar dastasi (ona tomonda)
TA_CHET = (80, 238)                              # olingan karta


def _ta_karta(rang):
    return (f'<rect x="-15" y="-17" width="30" height="34" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<g transform="scale(0.8)">{_tovush_blok(rang)}</g>')


@sahna('a_tovush_almash', 3)
def a_tovush_almash_3():
    """Kartalarda koʻrsatish: stolda uchta karta (har tovush bittadan). Ona birinchi kartani chetga oladi va
    dastadan boshqa rangli kartani oʻrniga qoʻyadi. Bola qatorga qarab soʻzni yana aytadi (pufakda yangi
    qator), ona bosh irgʻaydi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    q = lambda P: (P[0], P[1] - 4)
    K0 = TA_KARTA[0]
    _yol(ona, 'ong', 'dam', {0: 'dam', 6: 'dam', 12: q(K0), 15: q(K0), 22: q(TA_CHET), 25: q(TA_CHET), 32: q(TA_DASTA), 35: q(TA_DASTA),
                             44: q(K0), 47: q(K0), 54: 'dam', 100: 'dam'}, tomon='tashqi')
    ona.qara(8, 8, {0: (8, 8), 54: (8, 8), 58: (8, 4), 100: (8, 4)}).kul(0, 99)
    ona.bosh(0, {0: 0, 84: 0, 87: 5, 90: 0, 93: 5, 96: 0, 100: 0})
    bola.qara(-8, 8, {0: (-8, 8), 56: (-8, 8), 60: (-8, 2), 100: (-8, 2)}).kul(0, 99).gapir(60, 80, qadam=6, kalit=False)
    eski = f'<g {s.yur(TA_CHET, {0: K0, 15: K0, 22: TA_CHET, 100: TA_CHET})}>{_ta_karta(TA_ESKI)}</g>'
    yangi = f'<g {s.yur(K0, {0: TA_DASTA, 35: TA_DASTA, 44: K0, 100: K0})}>{_ta_karta(TA_YANGI)}</g>'
    dasta = f'<g transform="translate({TA_DASTA[0] + 2} {TA_DASTA[1] + 3})">{_ta_karta(5)}</g>'
    qolgan = ''.join(f'<g transform="translate({x} {y})">{_ta_karta(r)}</g>' for (x, y), r in zip(TA_KARTA[1:], (1, 2)))
    puf = pufak(212, 48, 108, 48, dum=(18, 40), ich=_ta_qator(s, TA_YANGI, (62, 68, 74)), style=s.mayin((58, 98)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz() + _sy_stol() + dasta + qolgan + eski + yangi + ona.qol_svg('ong') + puf
                 + chaqna(s, [(K0[0], K0[1] - 24, 0.5)], 47, 58))


# ---------------- a_teskari_ayt: Teskari ayt ----------------
# Xonada ona (tizzada) va bola. Ona aytgan sonlar — chap pufakda, bola teskari aytgani — oʻng pufakda;
# orasida almashish belgisi. Raqamlar ikki tilda bir xil.

def _ta_sonlar(s, sonlar, vaqtlar, oraliq=28, h=22):
    return _gap(*(f'<g {s.pop(t, 97)}>{_raqam(son, 0, 0, h, eni=3)}</g>' for son, t in zip(sonlar, vaqtlar)), oraliq=oraliq)


def _teskari_sahna(s, sonlar, ona_vaqt, bola_vaqt, oyla=None, eni=96):
    ona, bola = _ih_odamlar(s)
    ona.qara(6, 2).kul(0, 99)
    for t in ona_vaqt:
        ona.gapir(t, t + 6, qadam=6, kalit=False)
    for t in bola_vaqt:
        bola.gapir(t, t + 6, qadam=6, kalit=False)
    bola.qara(-6, 2).kul(bola_vaqt[-1] + 8, 99)
    oxir = bola_vaqt[-1] + 10
    ona.bosh(0, {0: 0, oxir: 0, oxir + 3: 5, oxir + 6: 0, oxir + 9: 5, oxir + 12: 0, 100: 0})
    if oyla:
        dam = bola.kaft_dam('ch')
        bola.qol('ch', dam, {0: dam, **_oyla(bola, 'ch', *oyla, dam), 100: dam})
        bola.qatlam('qosh_baland', oyla, kalit=False)
    op = pufak(78, 44, eni, 46, dum=(10, 36), ich=_ta_sonlar(s, sonlar, ona_vaqt), style=s.mayin((ona_vaqt[0] - 4, 98)))
    bp = pufak(252, 44, eni, 46, dum=(-6, 40), ich=_ta_sonlar(s, sonlar[::-1], bola_vaqt), style=s.mayin((bola_vaqt[0] - 4, 98)))
    almash = f'<g transform="translate(165 46)"><g {s.pop(bola_vaqt[0] - 6, 98)}>{_almash_belgi(0.9)}</g></g>'
    yilt = chaqna(s, [(252, 84, 0.6), (210, 30, 0.5)], oxir, oxir + 14)
    return s.svg(_qh_xona() + soya(IH_OX, 52) + ona.chiz() + soya(IH_BX, 26) + bola.chiz() + op + bp + almash + yilt)


@sahna('a_teskari_ayt', 1)
def a_teskari_ayt_1():
    """Ona ikki son aytadi: chap pufakda 3, keyin 7. Bola teskari aytadi: oʻng pufakda 7, keyin 3 (orasida
    almashish belgisi). Ona bosh irgʻaydi."""
    return _teskari_sahna(Sahna(11), (3, 7), (8, 20), (46, 58))


@sahna('a_teskari_ayt', 2)
def a_teskari_ayt_2():
    """Uchta son: ona 2, 5, 8 deydi. Bola iyagini ushlab biroz oʻylaydi, keyin teskari aytadi: 8, 5, 2.
    Ona bosh irgʻaydi."""
    return _teskari_sahna(Sahna(13), (2, 5, 8), (6, 14, 22), (58, 66, 74), oyla=(32, 52), eni=112)


@sahna('a_teskari_ayt', 3)
def a_teskari_ayt_3():
    """Narsalar bilan: ona kitob, toʻp, piyola deydi (pufakda uchta belgi). Bola teskari aytadi: piyola, toʻp,
    kitob. Ona bosh irgʻaydi."""
    s = Sahna(13)
    ona, bola = _ih_odamlar(s)
    nars = ('kitob', 'top', 'piyola')
    ov, bv = (6, 14, 22), (48, 58, 68)
    ona.qara(6, 2).kul(0, 99)
    for t in ov:
        ona.gapir(t, t + 6, qadam=6, kalit=False)
    for t in bv:
        bola.gapir(t, t + 7, qadam=7, kalit=False)
    bola.qara(-6, 2).kul(76, 99)
    bola.qatlam('qosh_baland', (30, 46), kalit=False)
    ona.bosh(0, {0: 0, 78: 0, 81: 5, 84: 0, 87: 5, 90: 0, 100: 0})
    ich = lambda nomlar, vaqt: _gap(*(f'<g {s.pop(t, 97)}>{narsa(nm, 0, 0, 30)}</g>' for nm, t in zip(nomlar, vaqt)), oraliq=34)
    op = pufak(80, 44, 118, 48, dum=(8, 36), ich=ich(nars, ov), style=s.mayin((2, 98)))
    bp = pufak(250, 44, 118, 48, dum=(-4, 40), ich=ich(nars[::-1], bv), style=s.mayin((44, 98)))
    almash = f'<g transform="translate(165 92)"><g {s.pop(42, 98)}>{_almash_belgi(0.8)}</g></g>'
    return s.svg(_qh_xona() + soya(IH_OX, 52) + ona.chiz() + soya(IH_BX, 26) + bola.chiz() + op + bp + almash
                 + chaqna(s, [(250, 86, 0.6)], 78, 92))


# ---------------- j_buvim: Buvim bolaligida ----------------

def _xotira(s, a, oxir=97, kalit=True):
    """Pufak uchun: buvining bolaligi — ikki kichik bola koptok bilan yuguradi."""
    yur = lambda dx: s.sur((dx + 12, 0), {0: (dx, 0), a: (dx, 0), a + 30: (dx + 12, 0), 100: (dx + 12, 0)}, ease='linear')
    sakra = s.sur((0, 0), {0: (0, 0), a: (0, 0), a + 6: (0, -8), a + 12: (0, 0), a + 18: (0, -8), a + 24: (0, 0), 100: (0, 0)})
    return (f'<g {s.pop(a, oxir, kalit=kalit)}>'
            f'<g {yur(-30)}><g transform="scale(0.85)">{_mini_odamcha()}</g></g>'
            f'<g {yur(-4)}><g transform="translate(0 2) scale(0.75)">{_mini_odamcha()}</g></g>'
            f'<g transform="translate(30 8)"><g {sakra}>{_koptok(7)}</g></g></g>')


@sahna('j_buvim', 1)
def j_buvim_1():
    """Stol ortida ona va bola savol tayyorlaydi: pufakda buvining yuzi, keyin bola har savolni aytganda
    bittadan soʻroq belgisi chiqadi — uchta. Ona har biriga bosh irgʻaydi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    ona.qara(8, 4).kul(0, 99).gapir(4, 16, qadam=6, kalit=False)
    savol = (34, 52, 70)
    for t in savol:
        bola.gapir(t - 6, t + 2, qadam=4, kalit=False)
    bola.qara(-8, 2).kul(0, 99)
    bosh = {0: 0}
    for t in savol:
        bosh.update({t + 2: 0, t + 5: 5, t + 8: 0})
    bosh[100] = 0
    ona.bosh(0, bosh)
    ich = (f'<g transform="translate(-48 0)"><g {s.pop(6, 97)}>{_buvi_yuz(0.95)}</g></g>'
           + ''.join(f'<g transform="translate({-8 + i * 26} 0)"><g {s.pop(t, 97)}>{_sorov_belgi(0, 0, 1.1)}</g></g>' for i, t in enumerate(savol)))
    puf = pufak(158, 50, 138, 52, dum=(-40, 40), ich=ich, style=s.mayin((2, 98)))
    return s.svg(ona.chiz() + bola.chiz() + _sy_stol() + puf
                 + chaqna(s, [(232, 26, 0.5)], 74, 88))


BV_X, BV_BX = 84, 236


@sahna('j_buvim', 2)
def j_buvim_2():
    """Bola buvining yonida: soʻraydi (pufakda soʻroq). Buvi kulib, boshini sekin chayqatib hikoya qiladi:
    pufagida ikki kichik bola koptok bilan oʻynayapti. Bola qiziqib tinglaydi va bosh irgʻaydi."""
    s = Sahna(13)
    buvi = Buvi(s, BV_X, k=1.0)
    bola = _bola(s, BV_BX)
    bola.qara(-6, 2).kul(0, 99).gapir(4, 18, qadam=5, kalit=False)
    bola.qatlam('qosh_baland', (30, 80), kalit=True)
    bola.bosh(0, {0: 0, 82: 0, 85: 5, 88: 0, 91: 5, 94: 0, 100: 0})
    buvi.qara(6, 2).kul(0, 99).gapir(28, 78, qadam=6, kalit=False)
    buvi.bosh(0, {0: 0, 34: 0, 40: 4, 52: -3, 64: 4, 76: 0, 100: 0})
    bp = pufak(262, 52, 46, 44, dum=(-10, 38), ich=_sorov_belgi(0, 0, 1.4), style=s.mayin((2, 26), kalit=False))
    op = pufak(150, 50, 118, 56, dum=(-42, 40), ich=_xotira(s, 30), style=s.mayin((26, 98)))
    return s.svg(_qh_xona() + soya(BV_X, 52) + buvi.chiz() + soya(BV_BX, 26) + bola.chiz() + bp + op)


BJ_X = {'ota': 46, 'ona': 124, 'buvi': 208, 'bola': 286}
BJ_KK, BJ_BK, BJ_YELKA = 1.24, 1.38, 180


@sahna('j_buvim', 3)
def j_buvim_3():
    """Dasturxon atrofida oila: ota, ona, buvi va bola. Bola eshitgan hikoyasini aytib beradi — pufagida ikki
    kichik bola koptok bilan. Hamma unga qarab jilmayadi, buvi bosh irgʻaydi."""
    s = Sahna(13)
    ota = Ota(s, BJ_X['ota'], y=BJ_YELKA - 8 + 156 * 1.28, k=1.28)
    ona = Ona(s, BJ_X['ona'], y=BJ_YELKA + 93 * BJ_KK, k=BJ_KK)
    buvi = Buvi(s, BJ_X['buvi'], y=BJ_YELKA + 93 * BJ_KK, k=BJ_KK)
    bola = _bola(s, BJ_X['bola'], y=BJ_YELKA + 12 + 93 * BJ_BK, k=BJ_BK)
    bola.qara(-6, 2).kul(0, 99).gapir(6, 70, qadam=6, kalit=False)
    for odam, dx in ((ota, 7), (ona, 7), (buvi, 6)):
        odam.qara(dx, 2).kul(0, 99)
    buvi.bosh(0, {0: 0, 74: 0, 77: 5, 80: 0, 83: 5, 86: 0, 100: 0})
    ona.bosh(0, {0: 0, 78: 0, 81: 4, 84: 0, 100: 0})
    puf = pufak(226, 48, 118, 56, dum=(52, 40), ich=_xotira(s, 12), style=s.mayin((6, 98)))
    stol = _sy_stol() + _non(166, 226, r=18) + _piyola(118, 236, 24) + _piyola(214, 238, 24)
    return s.svg(ota.chiz() + ona.chiz() + buvi.chiz() + bola.chiz() + stol + puf
                 + chaqna(s, [(150, 30, 0.5)], 78, 92))
