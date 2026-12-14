"""48–60 oylikdan boshlanadigan oʻyinlar: a_bogin, a_birinchi_tovush, a_dokon, a_uchdi, a_topishmoq, a_tez_aytish,
a_hikoya, a_tajriba, q_kutish, j_kozbog, j_qoshilish, m_ism_raqam.
Bola 4–5 yoshda: `Ogil` (sariq kiyimda) BK oʻlchamda; oʻrtogʻi yoki opasi `Qiz` (Jamiyat koʻylakda)."""
import math
import re

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _strelka, _sorov_belgi, _nigoh, _chizish, _mum, _doira_nuqtalar, _egik, _toy_yol
from .y24_36 import _yetkaz, _gap, _olma, _quyosh, _plyus, _sabzi, _mushuk_belgi
from .y36_48 import (QC_STOL, _qc_odamlar, _qc_stol, _bola_yuz, _ota_yuz, _buvi_yuz, _surat, _barmoqlar, _lavha, _belgi_tasdiq, _almash_belgi,
                     _qol_yoli, _koz_ostida, _yulduz, _RAQAM_YOL, _raqam, _tanga, _siyrak, _mini_odamcha, _choynak, _tezlik, _tor)

BK = 1.0                      # 4–5 yoshli bola (Ogil) oʻlchami


def _bola(s, x, k=BK, **kw):
    """Asosiy bola: 4–5 yoshli oʻgʻil, sariq kiyimda."""
    return Ogil(s, x, k=k, **kw)


def _ortoq(s, x, k=BK, **kw):
    """Oʻrtogʻi yoki opasi: qiz, binafsha (Jamiyat) koʻylakda."""
    q = Qiz(s, x, k=k, **kw)
    q.libos = JAMIYAT
    return q


# ---------------- a_bogin: Boʻgʻin chapagi ----------------
# Har boʻgʻin — bitta chapak va pufakdagi bitta nuqta (harf va raqam yozilmaydi).

def _chapak_vaqt(a, b, marta):
    """`chapak(odam, a, b, marta)` dagi qoʻllar uchrashadigan paytlar."""
    d = (b - a) / marta
    return [a + d * (i + 0.5) for i in range(marta)]


def _boginlar(s, vaqtlar, oraliq=15, r=5, rang=AQL, kalit=True):
    """Boʻgʻin nuqtalari: har biri oʻz chapagida chiqadi."""
    x0 = -oraliq * (len(vaqtlar) - 1) / 2
    return ''.join(f'<g transform="translate({x0 + i * oraliq:g} 0)"><g {s.pop(t - 1, 99, kalit=kalit)}>'
                   f'<circle r="{r}" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/></g></g>' for i, t in enumerate(vaqtlar))


def _boginli(rasm, nuqtalar, dy=15):
    """Pufak ichi: tepada soʻzning rasmi, pastda boʻgʻin nuqtalari."""
    return f'<g transform="translate(0 -7)">{rasm}</g><g transform="translate(0 {dy})">{nuqtalar}</g>'


def _qarsak(s, odam, vaqtlar, y=-78, kalit=False):
    """Har chapakda qoʻllar uchrashgan joyda kichik uchqunlar."""
    x, yy = odam.sahnaga(0, y)
    return ''.join(uchqun(x + dx, yy + dy, 0.6, s.pop(t - 1, t + 13, kalit=kalit and i == len(vaqtlar) - 1))
                   for i, t in enumerate(vaqtlar) for dx, dy in ((-17 * odam.k, -14 * odam.k), (17 * odam.k, -16 * odam.k)))


def _bogin_gapir(odam, vaqtlar, eni=4):
    for t in vaqtlar:
        odam.gapir(t - 2, t + eni, qadam=eni + 2, kalit=False)
    return odam


@sahna('a_bogin', 1)
def a_bogin_1():
    """«Ma-shi-na»: ona har boʻgʻinni aytib, chapak chaladi — pufakda mashina va har chapakda bitta nuqta (3 ta).
    Bola kuzatadi, soʻng oʻzi uch marta chapak chalib takrorlaydi; uning pufagida ham uchta nuqta chiqadi."""
    s = Sahna(10)
    OX, BX = 88, 236
    ona = Ona(s, OX, k=1.0).qara(5, 1).kul(0, 99)
    bola = _bola(s, BX).qara(-5, 1).kul(0, 6, 86, 100)
    vo, vb = _chapak_vaqt(10, 40, 3), _chapak_vaqt(54, 84, 3)
    chapak(ona, 10, 40, marta=3, y=-78, keng=26, kalit_birga=True)
    chapak(bola, 54, 84, marta=3, y=-80, keng=20, kalit_birga=True)
    _bogin_gapir(ona, vo)
    _bogin_gapir(bola, vb)
    bola.qara(-5, 1, yol={0: (-5, 1), 6: (-6, 4), 44: (-6, 4), 48: (-5, 1), 100: (-5, 1)}).qis(46)
    ona.qara(5, 1, yol={0: (5, 1), 50: (5, 1), 54: (6, 4), 90: (6, 4), 94: (5, 1), 100: (5, 1)})
    mashina = narsa('mashina', 0, 0, 40)
    puf_o = pufak(150, 50, 84, 62, dum=(-34, 52), ich=_boginli(mashina, _boginlar(s, vo, kalit=False)), style=s.mayin((4, 48), kalit=False))
    puf_b = pufak(192, 50, 84, 62, dum=(36, 54), ich=_boginli(mashina, _boginlar(s, vb)), style=s.mayin((48, 99)))
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + puf_o + puf_b
                 + _qarsak(s, ona, vo) + _qarsak(s, bola, vb, kalit=True)
                 + chaqna(s, [(130, 120, 0.7), (270, 104, 0.7)], 86, 98))


def _chapaklar(odam, seanslar, y=-80, keng=20, kalit='birga', ust=None):
    """Bir necha chapak seansi: seanslar [(a, b, marta)]. ust: {'ch': {foiz: nuqta}, 'ong': {...}} — seanslar
    orasidagi boshqa harakatlar. kalit: 'birga' (qoʻllar birga), 'dam' yoki {'ch': nuqta, 'ong': nuqta}."""
    for yon, z in (('ch', -1), ('ong', 1)):
        och, birga = (z * keng, y - 4), (z * 5, y)
        yol = {0: 'dam', 100: 'dam'}
        for a, b, marta in seanslar:
            d = (b - a) / marta
            yol[max(a - 5, 0)], yol[a] = 'dam', och
            for i in range(marta):
                yol[a + d * (i + 0.5)], yol[a + d * (i + 1)] = birga, och
            yol[min(b + 5, 100)] = 'dam'
        if ust:
            yol.update(ust.get(yon, {}))
        k = birga if kalit == 'birga' else (kalit[yon] if isinstance(kalit, dict) else 'dam')
        odam.qol(yon, k, yol)
    return odam


@sahna('a_bogin', 2)
def a_bogin_2():
    """Ismlarni chapaklash: bola koʻksiga qoʻlini qoʻyib oʻz ismini aytadi va chapaklaydi (pufakda oʻz yuzi va
    nuqtalar). Soʻng ona devordagi suratlarni koʻrsatadi — dadasi, keyin buvisi; bola har birining ismini
    chapaklaydi (yuzi va har chapakda bitta nuqta)."""
    s = Sahna(12)
    OX, BX = 80, 238
    OTA_S, BUVI_S = (146, 62), (196, 54)
    ona = Ona(s, OX, k=1.0).kul(0, 99).gapir(36, 44, qadam=4, kalit=False).gapir(64, 72, qadam=4, kalit=False)
    ona.qara(6, 1, yol={0: (6, 1), 34: (6, 1), 38: (7, -7), 48: (7, -7), 52: (6, 1), 64: (6, 1), 66: (8, -8), 76: (8, -8),
                        80: (6, 1), 100: (6, 1)})
    e = lambda v: _koz_ostida(ona, 'ong', v)
    p_ota, p_buvi = e((OTA_S[0] - 12, OTA_S[1] + 26)), e((BUVI_S[0] - 16, BUVI_S[1] + 26))
    ona.qol('ong', p_buvi, {0: 'dam', 34: 'dam', 39: p_ota, 60: p_ota, 66: p_buvi, 92: p_buvi, 97: 'dam', 100: 'dam'})
    S1, S2, S3 = (16, 34, 3), (46, 60, 2), (76, 92, 3)
    v1, v2, v3 = (_chapak_vaqt(*S) for S in (S1, S2, S3))
    kokrak = (-3, -80)
    _chapaklar(bola := _bola(s, BX), (S1, S2, S3), ust={'ch': {2: 'dam', 6: kokrak, 10: kokrak}})
    bola.kul(0, 6, 92, 100).qara(-5, 1, yol={0: (-5, 1), 36: (-5, 1), 40: (-8, -7), 48: (-8, -7), 52: (-5, 1), 64: (-5, 1),
                                               68: (-6, -8), 76: (-6, -8), 80: (-5, 1), 100: (-5, 1)})
    _bogin_gapir(bola, v1 + v2 + v3)
    bola.gapir(4, 10, qadam=3, kalit=False)
    puf = lambda ich, o, kalit=False: pufak(274, 50, 78, 64, dum=(-26, 58), ich=ich, style=s.mayin(o, kalit=kalit))
    yuz = lambda f: f'<g transform="translate(0 -2)">{f}</g>'
    return s.svg(_surat(*OTA_S, _ota_yuz(1.05), eni=44, boyi=50) + _surat(*BUVI_S, _buvi_yuz(0.95), eni=44, boyi=50)
                 + soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz()
                 + puf(_boginli(yuz(_bola_yuz(1.1)), _boginlar(s, v1, kalit=False)), (3, 38))
                 + puf(_boginli(yuz(_ota_yuz(1.1)), _boginlar(s, v2, kalit=False)), (40, 66))
                 + puf(_boginli(yuz(_buvi_yuz(0.95)), _boginlar(s, v3)), (68, 99), kalit=True)
                 + _qarsak(s, bola, v1 + v2 + v3, y=-80, kalit=True)
                 + chaqna(s, [(OTA_S[0] + 24, OTA_S[1] - 26, 0.6)], 40, 56) + chaqna(s, [(BUVI_S[0] + 24, BUVI_S[1] - 26, 0.6)], 68, 84))


def _kapalak(k=1.0):
    """Kapalak: (0, 0) — tanasining oʻrtasi, eni ~36k."""
    qanot = lambda z: (f'<path d="M0 -2 Q{z * 6} -17 {z * 15} -15 Q{z * 20} -12 {z * 16} -3 Q{z * 10} 1 0 0 Z" fill="{QALB}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
                       f'<path d="M0 1 Q{z * 12} 3 {z * 13} 9 Q{z * 11} 15 {z * 5} 12 Q{z * 1} 8 0 2 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
                       f'<circle cx="{z * 10}" cy="-8" r="2.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.2"/>')
    return (f'<g transform="scale({k})">{qanot(-1)}{qanot(1)}'
            f'<path d="M-1.5 -9 Q-4 -16 -7 -17 M1.5 -9 Q4 -16 7 -17" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="2.6" ry="10" fill="{SIYOH}"/></g>')


def _qator(rasm, soni, x0=-30, oraliq=15, r=5, style=''):
    """Taqqoslash lavhasidagi qator: chapda soʻz rasmi, oʻngda boʻgʻin nuqtalari."""
    return (f'<g {style}><g transform="translate({x0} 0)">{rasm}</g>'
            + ''.join(f'<circle cx="{x0 + 24 + i * oraliq}" cy="0" r="{r}" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8"/>' for i in range(soni))
            + '</g>')


@sahna('a_bogin', 3)
def a_bogin_3():
    """Kim koʻproq boʻgʻinli soʻz topadi: ona «ol-ma» deydi — 2 chapak (pufakda olma va 2 nuqta). Bola oʻylab
    (qoʻli iyagida), «ka-pa-lak» deydi — 3 chapak. Lavhada ikki qator taqqoslanadi: kapalak qatori uzunroq,
    yonida yulduz; ona bolaga chapak chaladi, bola quvonib sakraydi."""
    s = Sahna(12)
    OX, BX = 88, 236
    SO, SB = (10, 26, 2), (46, 66, 3)
    vo, vb = _chapak_vaqt(*SO), _chapak_vaqt(*SB)
    ona = Ona(s, OX, k=1.0).qara(5, 1).kul(0, 99)
    _chapaklar(ona, (SO, (76, 94, 4)), y=-78, keng=26)
    _bogin_gapir(ona, vo)
    iyak = (-5, -101)
    bola = _bola(s, BX).kul(0, 6, 72, 100).qis(8, 60)
    _chapaklar(bola, (SB,), ust={'ch': {28: 'dam', 31: iyak, 40: iyak}}, kalit='dam')
    _bogin_gapir(bola, vb)
    bola.qara(-5, 1, yol={0: (-5, 1), 6: (-6, 4), 28: (-6, 4), 31: (-3, -8), 40: (-3, -8), 44: (-5, 1), 100: (-5, 1)})
    bola.qism('butun', s.sakra(78, 88, dy=-10, eni=5))
    puf_o = pufak(150, 50, 84, 64, dum=(-34, 54), ich=_boginli(f'<g transform="translate(0 -2)">{_olma(0, 12, 11)}</g>', _boginlar(s, vo, kalit=False)),
                  style=s.mayin((4, 32), kalit=False))
    puf_b = pufak(196, 50, 84, 64, dum=(34, 56), ich=_boginli(_kapalak(0.95), _boginlar(s, vb, kalit=False)), style=s.mayin((42, 72), kalit=False))
    oyla = kutish(s, 262, 104, 28, 42)
    lavha = (f'<g {s.mayin((70, 99))}><rect x="104" y="14" width="122" height="78" rx="12" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
             f'<g transform="translate(150 34)">{_qator(_olma(0, 11, 10), 2)}</g>'
             f'<g transform="translate(150 70)">{_qator(_kapalak(0.82), 3)}</g>'
             f'<g transform="translate(212 70)"><g {s.pop(78, 99)}>{_yulduz(0.95)}</g></g></g>')
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + puf_o + puf_b + oyla + lavha
                 + _qarsak(s, ona, vo) + _qarsak(s, bola, vb)
                 + chaqna(s, [(206, 112, 0.7), (272, 120, 0.7)], 80, 96))


# ---------------- a_birinchi_tovush: Birinchi tovush ovi ----------------
# Tovush harf bilan emas, belgi bilan: yumuq lablar va uzun toʻlqin («mmm»).

def _koz_belgi(k=1.0):
    """«Koʻryapman»: ochiq koʻz."""
    return (f'<g transform="scale({k})"><path d="M-14 0 Q0 -13 14 0 Q0 13 -14 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<circle r="5.6" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.6"/><circle r="2.4" fill="{SIYOH}"/>'
            f'<circle cx="1.6" cy="-1.8" r="1" fill="{OQ}"/>'
            f'<path d="M-9 -7 L-11 -11 M0 -9.5 V-14 M9 -7 L11 -11" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/></g>')


def _tolqin_d(x0, y0, uzun, amp=3.2, qadam=8):
    """Gorizontal toʻlqin chizigʻi (oʻngga)."""
    d = f'M{x0} {y0}'
    for i in range(int(uzun / qadam)):
        x = x0 + i * qadam
        d += f' Q{x + qadam / 4:.1f} {y0 - amp * (1 if i % 2 == 0 else -1) * 2:.1f} {x + qadam / 2:.1f} {y0} T{x + qadam:.1f} {y0}' if False else \
             f' q{qadam / 4:.1f} {-amp * 2:.1f} {qadam / 2:.1f} 0 t{qadam / 2:.1f} 0'
    return d


def _mmm_belgi(k=1.0, rang=AQL):
    """«Mmm» tovushi: yumuq lablar va undan chiqayotgan uzun toʻlqin."""
    return (f'<g transform="scale({k})"><g transform="translate(-12 0)">'
            f'<path d="M-9 0 Q-4.5 -6 0 -3 Q4.5 -6 9 0 Q0 7 -9 0 Z" fill="{YURAKCHA}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-9 0 Q0 2 9 0" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/></g>'
            f'<path d="{_tolqin_d(0, 0, 24, amp=2.2, qadam=8)}" fill="none" stroke="{rang}" stroke-width="2.6" stroke-linecap="round"/></g>')


def _tovush_puf(rang=AQL):
    """Pufak ichi: «koʻryapman» + tovush (yumuq lablar va toʻlqin) + soʻroq."""
    return _gap(_koz_belgi(0.95), _mmm_belgi(0.95, rang), _sorov_belgi(0, 0, 0.95, KUBIK), oraliq=34)


@sahna('a_birinchi_tovush', 1)
def a_birinchi_tovush_1():
    """«Men «mmm» bilan boshlanadigan narsani koʻryapman…»: ona aytadi (pufakda koʻz, yumuq lablar va toʻlqin,
    soʻroq). Bola atrofga qaraydi, polda yotgan mashinani koʻrsatadi — yashil belgi; soʻng mushukni koʻrsatadi
    (mushuk miyovlaydi) — yana belgi. Toʻp tanlanmaydi. Ona quvonib chapak chaladi."""
    s = Sahna(11)
    OX, BX = 62, 160
    MSH, MUSH, TOP = (248, YER - 16), (304, YER), (202, YER - 13)
    ona = Ona(s, OX, k=1.0).kul(0, 4, 40, 100).gapir(6, 18, qadam=5, kalit=False)
    ona.qatlam('ogiz_mmm', (19, 32), kalit=False)
    ona.qara(6, 1, yol={0: (6, 1), 40: (6, 1), 46: (8, 5), 84: (8, 5), 88: (6, 1), 100: (6, 1)})
    chapak(ona, 86, 98, marta=2, y=-80, keng=24, kalit_birga=True)
    bola = _bola(s, BX).qis(8, 40)
    bola.qara(6, 4, yol={0: (-5, 1), 34: (-5, 1), 38: (-6, 6), 41: (6, 6), 44: (8, 8), 64: (8, 8), 67: (8, 2), 86: (8, 2), 90: (-5, 1), 100: (-5, 1)})
    bola.kul(0, 4, 56, 62, 76, 100, kalit=True).gapir(48, 56, qadam=4, kalit=False).gapir(68, 76, qadam=4, kalit=False)
    b = lambda v: _koz_ostida(bola, 'ong', v)
    p_msh, p_mush = b((MSH[0] - 6, MSH[1] - 4)), b((MUSH[0] - 10, MUSH[1] - 40))
    bola.qol('ong', p_mush, {0: 'dam', 44: 'dam', 49: p_msh, 62: p_msh, 68: p_mush, 86: p_mush, 91: 'dam', 100: 'dam'})
    belgi = lambda x, y, t: f'<g transform="translate({x} {y})"><g {s.pop(t, 99)}>{_belgi_tasdiq(1.15)}</g></g>'
    return s.svg(top(*TOP, 13) + narsa('mashina', MSH[0], MSH[1], 52) + mushuk(s, *MUSH, k=0.62, miyov=(70, 78))
                 + soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz()
                 + pufak(118, 46, 116, 52, dum=(-40, 52), ich=_tovush_puf(), style=s.mayin((4, 40)))
                 + belgi(MSH[0] + 2, MSH[1] - 30, 52) + belgi(MUSH[0] + 4, MUSH[1] - 66, 72)
                 + chaqna(s, [(MSH[0] + 24, MSH[1] - 20, 0.6), (MUSH[0] - 20, MUSH[1] - 56, 0.6)], 84, 98))


def _qush(k=1.0, qanot='', uchar=False):
    """Qush (oʻngga qaragan): (0, 0) — oyoqlari. qanot: qanotning harakat uslubi. uchar=True: oyoqsiz, uchib ketyapti."""
    return (f'<g transform="scale({k})">'
            + ('' if uchar else f'<path d="M-3 -2 V2 M3 -2 V2" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>')
            + f'<path d="M-12 -12 L-22 -18 L-20 -9 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-10" rx="13" ry="9" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<ellipse cx="2" cy="-7" rx="7" ry="4.6" fill="{OQ}" opacity="0.8"/>'
            f'<circle cx="10" cy="-20" r="7.5" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M16.5 -21.5 L23 -19 L16.5 -16.5 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle cx="12" cy="-21.5" r="1.6" fill="{SIYOH}"/>'
            f'<g {qanot}><path d="M-6 -12 Q-2 -24 8 -16 Q2 -8 -6 -12 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/></g></g>')


def _qanot_qoq(s, *oraliq):
    """Qanot qoqish: oraliqlarda qanot tez koʻtarilib tushadi."""
    k = {0: 0, 100: 0}
    for a, b in oraliq:
        k[a] = 0
        t = a
        while t + 2 <= b:
            k[t + 1], k[t + 2] = -40, 0
            t += 2
    return s.bur(0, k, nuqta=(-2, -12))


def _bogcha_fon(s):
    """Bogʻ yoʻlakchasi: quyosh, oʻt chizigʻi."""
    return (_quyosh(308, 30, 14) + f'<path d="M-4 {YER - 2} H{ENI + 4}" stroke="{MUHIT}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>')


@sahna('a_birinchi_tovush', 2)
def a_birinchi_tovush_2():
    """Navbat bilan, koʻchada: avval bola topishmoq tovushini aytadi (pufakda koʻz, yumuq lablar va toʻlqin) —
    ona atrofga qarab gulni koʻrsatadi, belgi chiqadi. Navbat almashadi (almashish belgisi): endi ona aytadi,
    bola daraxtdagi qushni topib koʻrsatadi; qush qanot qoqadi."""
    s = Sahna(12)
    OX, BX = 58, 196
    GUL, QUSH, DAR = (130, YER - 20), (286, 118), 292
    ona = Ona(s, OX, k=1.0).kul(0, 4, 34, 56, 92, 100).gapir(34, 40, qadam=3, kalit=False).gapir(58, 66, qadam=4, kalit=False)
    ona.qatlam('ogiz_mmm', (67, 78), kalit=False)
    ona.qara(6, 1, yol={0: (6, 1), 18: (6, 1), 22: (-4, 4), 25: (7, 7), 40: (7, 7), 44: (6, 1), 100: (6, 1)})
    e = lambda v: _koz_ostida(ona, 'ong', v)
    p_gul = e((GUL[0] - 4, GUL[1] - 6))
    ona.qol('ong', 'dam', {0: 'dam', 26: 'dam', 31: p_gul, 42: p_gul, 47: 'dam', 100: 'dam'})
    bola = _bola(s, BX).kul(0, 4, 40, 56, 88, 100).gapir(6, 16, qadam=5, kalit=False).gapir(84, 90, qadam=3, kalit=False)
    bola.qatlam('ogiz_mmm', (17, 28), kalit=False).qis(46)
    bola.qara(6, -8, yol={0: (-5, 1), 66: (-5, 1), 70: (6, 2), 74: (-4, -4), 78: (6, -8), 96: (6, -8), 99: (-5, 1), 100: (-5, 1)})
    b = lambda v: _koz_ostida(bola, 'ong', v)
    p_qush = b((QUSH[0] - 8, QUSH[1] - 8))
    bola.qol('ong', p_qush, {0: 'dam', 74: 'dam', 79: p_qush, 94: p_qush, 98: 'dam', 100: 'dam'})
    belgi = lambda x, y, t: f'<g transform="translate({x} {y})"><g {s.pop(t, 99)}>{_belgi_tasdiq(1.15)}</g></g>'
    qush = f'<g transform="translate({QUSH[0]} {QUSH[1]})">{_qush(0.9, _qanot_qoq(s, (82, 92)))}</g>'
    return s.svg(_bogcha_fon(s) + daraxt(DAR, YER, k=0.86) + qush + narsa('gul', GUL[0], GUL[1], 48)
                 + soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz()
                 + pufak(214, 50, 116, 52, dum=(-14, 56), ich=_tovush_puf(MUHIT), style=s.mayin((3, 44), kalit=False))
                 + pufak(118, 46, 116, 52, dum=(-40, 52), ich=_tovush_puf(QALB), style=s.mayin((56, 97)))
                 + f'<g transform="translate(168 54)"><g {s.pop(42, 60, kalit=False)}>{_almash_belgi()}</g></g>'
                 + belgi(GUL[0] + 2, GUL[1] - 36, 32) + belgi(QUSH[0] - 22, QUSH[1] - 34, 82))


def _tolqin_chiz(s, x0, y0, uzun, a, b, c, yon=1, rang=AQL, kalit=False, amp=3, qadam=10):
    """Ogʻizdan chiqayotgan toʻlqin: a..b da chizilib boradi, c gacha turadi, keyin soʻnadi. yon=-1: chapga."""
    f = lambda o, op: f'stroke-dashoffset:{o};opacity:{op}'
    st = s.harakat(f(0, 1) if kalit else f(100, 0), {0: f(100, 0), a: f(100, 1), b: f(0, 1), c: f(0, 1), c + 4: f(0, 0), 100: f(0, 0)}, ease='linear')
    return (f'<g transform="translate({x0:.1f} {y0:.1f}) scale({yon} 1)"><path d="{_tolqin_d(0, 0, uzun, amp=amp, qadam=qadam)}" pathLength="100" '
            f'stroke-dasharray="100" fill="none" stroke="{rang}" stroke-width="3.4" stroke-linecap="round" {st}/></g>')


def _belgi_rad(k=1.0):
    """«Bunday emas»: qizil doirada oq xoch (shakl va rang)."""
    return (f'<g transform="scale({k})"><circle r="8" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-3.2 -3.2 L3.2 3.2 M3.2 -3.2 L-3.2 3.2" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round"/></g>')


def _harf_karta(k=1.0):
    """Harf yozilgan kartochka (M shakli)."""
    return (f'<g transform="scale({k})"><rect x="-11" y="-13" width="22" height="26" rx="4" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-6 7 V-7 L0 2 L6 -7 V7" fill="none" stroke="{SIYOH}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></g>')


def _ochiq_ogiz(k=1.0):
    """Ochiq ogʻiz (harf nomini aytish)."""
    return (f'<g transform="scale({k})"><path d="M-9 -3 Q0 -7 9 -3 Q8 8 0 8 Q-8 8 -9 -3 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-5 4 Q0 1 5 4" fill="none" stroke="{YURAKCHA}" stroke-width="2.4" stroke-linecap="round"/></g>')


@sahna('a_birinchi_tovush', 3)
def a_birinchi_tovush_3():
    """Harf nomini emas, tovushini: tepadagi lavhada — harf kartochkasi va ochiq ogʻiz (nomini aytish) yonida qizil
    xoch, yumuq lablar va uzun toʻlqin («mmm») yonida yashil belgi. Ona lablarini yumib «mmm» deydi — ogʻzidan
    uzun toʻlqin chiqadi; bola takrorlaydi, uning toʻlqini onaga qarab chiqadi. Ikkalasi kuladi."""
    s = Sahna(11)
    ona, bola = _qc_odamlar(s)
    ona.qara(8, 2).kul(0, 6, 84, 100).qatlam('ogiz_mmm', (10, 40), kalit=False)
    bola.qara(-8, 2).kul(0, 6, 84, 100, kalit=False).qatlam('ogiz_mmm', (46, 78), kalit=True).qis(30)
    ona.bosh(0, {0: 0, 82: 0, 85: 5, 88: 0, 91: 5, 94: 0, 100: 0})
    ox, oy = ona.yuz_sahnada('ogiz')
    bx, by = bola.yuz_sahnada('ogiz')
    tol = (_tolqin_chiz(s, ox + 18, oy, 52, 12, 32, 40, rang=AQL)
           + _tolqin_chiz(s, bx - 22, by, 48, 48, 68, 78, yon=-1, rang=QUYOSH, kalit=True))
    chap = f'<g transform="translate(-12 0)">{_harf_karta(1.0)}</g><g transform="translate(14 2)">{_ochiq_ogiz(0.9)}</g>'
    ong = f'<g transform="translate(0 1)">{_mmm_belgi(1.05, QUYOSH)}</g>'
    lavha = (f'<g transform="translate(166 46)"><rect x="-74" y="-30" width="148" height="60" rx="14" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
             f'<g transform="translate(-36 0)">{_lavha(chap, w=56, h=40)}</g><g transform="translate(36 0)">{_lavha(ong, w=56, h=40)}</g>'
             f'<g transform="translate(-10 -18)"><g {s.pop(8, 99)}>{_belgi_rad(1.05)}</g></g>'
             f'<g transform="translate(62 -18)"><g {s.pop(16, 99)}>{_belgi_tasdiq(1.05)}</g></g></g>')
    return s.svg(ona.chiz() + bola.chiz() + _qc_stol() + tol + lavha
                 + yurak(166, 120, 0.9, s.suz(84, 98, dy=-14, kalit=False)))



# ---------------- a_dokon: Doʻkon oʻyini ----------------
# Narxlar: olma — 1, nok — 2, mashinacha — 3 (rasmdagi misol). Pul — sariq tangalar.

def _yol_namuna(d, qadam=0.8):
    """Raqam yoʻli (M, L, H, V, C, Z; mutlaq) -> nuqtalar roʻyxati (chizish va qalam uchi uchun)."""
    tok = re.findall(r'[MLHVCZ]|-?\d*\.?\d+', d)
    i, cur, bosh, nat = 0, (0.0, 0.0), (0.0, 0.0), []

    def chiziq(a, b):
        n_ = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / qadam))
        nat.extend((a[0] + (b[0] - a[0]) * j / n_, a[1] + (b[1] - a[1]) * j / n_) for j in range(1, n_ + 1))
    while i < len(tok):
        c = tok[i]
        i += 1
        if c == 'M':
            cur = bosh = (float(tok[i]), float(tok[i + 1]))
            nat.append(cur)
            i += 2
        elif c in 'LHV':
            b = {'L': lambda: (float(tok[i]), float(tok[i + 1])), 'H': lambda: (float(tok[i]), cur[1]), 'V': lambda: (cur[0], float(tok[i]))}[c]()
            i += 2 if c == 'L' else 1
            chiziq(cur, b)
            cur = b
        elif c == 'C':
            p1, p2, p3 = [(float(tok[i + 2 * j]), float(tok[i + 2 * j + 1])) for j in range(3)]
            i += 6
            for j in range(1, 11):
                u = j / 10
                nat.append(tuple((1 - u) ** 3 * cur[q] + 3 * (1 - u) ** 2 * u * p1[q] + 3 * (1 - u) * u * u * p2[q] + u ** 3 * p3[q] for q in (0, 1)))
            cur = p3
        elif c == 'Z':
            chiziq(cur, bosh)
            cur = bosh
    return nat


def _raqam_chiz(s, son, x, y, h, a, b, rang=AQL, eni=2.4):
    """Son a..b oraligʻida qoʻlda yozilgandek chiziladi. Qaytaradi: (svg, qalam uchi vaqtlari)."""
    s_ = str(son)
    k = h / 10
    w = 6 + 8.2 * (len(s_) - 1)
    x0 = x - w * k / 2
    svg, vaqt = '', []
    d = (b - a) / len(s_)
    for i, c in enumerate(s_):
        pts = [(x0 + i * 8.2 * k + px * k, y - h / 2 + py * k) for px, py in _yol_namuna(_RAQAM_YOL[c])]
        g, v = _chizish(s, pts, round(a + d * i, 2), round(a + d * (i + 0.85), 2), rang=rang, eni=eni)
        svg += g
        vaqt += v
    return svg, vaqt


def _nok(x, y, r=11, rang=MUHIT, style=''):
    """Nok: (x, y) — pastki oʻrta nuqta."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>'
            f'<path d="M0 {-r * 2.55:.1f} Q{r * 0.2:.1f} {-r * 2.9:.1f} {r * 0.5:.1f} {-r * 3.05:.1f}" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M0 {-r * 2.55:.1f} Q{-r * 0.55:.1f} {-r * 2.55:.1f} {-r * 0.6:.1f} {-r * 1.75:.1f} Q{-r * 1.15:.1f} {-r * 1.25:.1f} {-r * 1.05:.1f} {-r * 0.6:.1f} '
            f'Q{-r * 0.75:.1f} 0 0 0 Q{r * 0.75:.1f} 0 {r * 1.05:.1f} {-r * 0.6:.1f} Q{r * 1.15:.1f} {-r * 1.25:.1f} {r * 0.6:.1f} {-r * 1.75:.1f} '
            f'Q{r * 0.55:.1f} {-r * 2.55:.1f} 0 {-r * 2.55:.1f} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="M{-r * 0.55:.1f} {-r * 1.2:.1f} Q{-r * 0.7:.1f} {-r * 0.8:.1f} {-r * 0.55:.1f} {-r * 0.5:.1f}" fill="none" stroke="{OQ}" stroke-width="2.2" stroke-linecap="round" opacity="0.8"/></g></g>')


DK_OX, DK_BX = 78, 232                         # yaqin kadr: ona va bola
DK_Y = 273                                     # narx yorligʻi markazi (stol chetida)
DK_X = {'olma': 124, 'nok': 156, 'mashina': 190}
DK_NARX = {'olma': 1, 'nok': 2, 'mashina': 3}


def _yorliq(x, y=DK_Y, ich=''):
    """Narx yorligʻi: stol chetiga yopishtirilgan oq kartochka."""
    return (f'<g transform="translate({x} {y})"><rect x="-13" y="-11" width="26" height="22" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<circle cx="-8.5" cy="-6.5" r="1.4" fill="{KULRANG}"/></g>{ich}')


def _mollar(kim=('olma', 'nok', 'mashina'), style=None):
    style = style or {}
    nat = ''
    for m in kim:
        x, st = DK_X[m], style.get(m, '')
        nat += {'olma': lambda: _olma(x, QC_STOL, 13, st), 'nok': lambda: _nok(x, QC_STOL, 11.5, style=st),
                'mashina': lambda: f'<g {st}>{narsa("mashina", x, QC_STOL - 15, 46)}</g>'}[m]()
    return nat


@sahna('a_dokon', 1)
def a_dokon_1():
    """Narx yozish: stol ustida olma, nok va oʻyinchoq mashina, stol chetida boʻsh yorliqlar. Ona qalam bilan
    har biriga narx yozadi (1, 2, 3 — raqam chizilib boradi); bola har safar shuncha barmogʻini koʻtarib koʻrsatadi."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s, BX=DK_BX, OX=DK_OX)
    oraliq = {'olma': (8, 16), 'nok': (34, 44), 'mashina': (62, 74)}
    yozuv, yol = '', {}
    MK = 1.3
    uch = (5 * MK, 12 * MK)
    for m, (a, b) in oraliq.items():
        g, v = _raqam_chiz(s, DK_NARX[m], DK_X[m], DK_Y + 1, 13, a, b)
        yozuv += g
        v = _siyrak(v, 0.6)
        (t0, p0), (t1, p1) = v[0], v[-1]
        yol[t0 - 3] = (p0[0] - uch[0] - 2, p0[1] - uch[1] - 7)
        yol.update({t_: (p[0] - uch[0], p[1] - uch[1]) for t_, p in v})
        yol[t1 + 2] = (p1[0] - uch[0] - 2, p1[1] - uch[1] - 7)
    e = lambda v: _koz_ostida(ona, 'ong', v)
    oldin, keyin = min(yol), max(yol)
    yol = {round(t_, 2): e(p) for t_, p in sorted(yol.items())}
    yol.update({0: 'dam', oldin - 3: 'dam', keyin + 4: 'dam', 100: 'dam'})
    ona.qol('ong', 'dam', yol, tomon='past')
    ona.qara(8, 6).kul(0, 4, 84, 100).gapir(18, 24, qadam=3, kalit=False).gapir(46, 52, qadam=3, kalit=False).gapir(76, 82, qadam=3, kalit=False)
    qalam = ona.kaftda('ong', f'<g transform="scale({MK})">{_mum(AQL, uch=(5, 12))}</g>')
    old = (oldin - 0.5, keyin + 0.5)                       # qoʻl stol chetidan yuqorida: old qatlamga oʻtadi
    qol_old = f'<g {s.korin(old, kalit=False)}>{ona.qol_svg("ong")}{qalam}</g>'
    qol_orqa = f'<g {s.yashirin(old, kalit=False)}>{ona.qol_svg("ong")}{qalam}</g>'
    # bola: har narxdan keyin barmoqlarini koʻtaradi
    tepa = (-50, -110)
    korsat = {'olma': (18, 32), 'nok': (46, 60), 'mashina': (76, 98)}
    yb = {0: 'dam'}
    for m, (a, b) in korsat.items():
        yb.update({a - 2: 'dam', a + 3: tepa, b - 3: tepa, b + 2: 'dam'})
    yb[100] = 'dam'
    yb = {t_: v for t_, v in sorted(yb.items()) if t_ <= 100}
    bola.qol('ch', tepa, yb, tomon='tashqi')
    barmoq = ''.join(bola.kaftda('ch', f'<g {s.korin((a + 2, b - 2), kalit=(m == "mashina"))}>{_barmoqlar(DK_NARX[m], bola.k * 0.9, kaft=False)}</g>', siljish=(0, -4))
                     for m, (a, b) in korsat.items())
    bola.qara(-8, 6).kul(0, 4, 20, 30, 48, 58, 78, 100).gapir(20, 26, qadam=3, kalit=False).gapir(48, 54, qadam=3, kalit=False).gapir(78, 84, qadam=3, kalit=False)
    yorliqlar = ''.join(_yorliq(x) for x in DK_X.values())
    return s.svg(ona.chiz(qolsiz=('ong',)) + qol_orqa + bola.chiz() + barmoq + _qc_stol() + _mollar() + yorliqlar + yozuv + qol_old)


def _ikki_qatlam(s, odam, yon, old_oraliq, ich='', kalit=False):
    """Qoʻl stol ortida (dam) va oldida (stol ustida ishlayotganda): ikki nusxa, old_oraliq da old nusxa koʻrinadi.
    ich: kaftdagi narsalar (shu qoʻl bilan birga qatlam almashadi). kalit=True: kalit pozada old nusxa.
    Qaytaradi: (orqa, old)."""
    q = odam.qol_svg(yon) + ich
    return f'<g {s.yashirin(*old_oraliq, kalit=kalit)}>{q}</g>', f'<g {s.korin(*old_oraliq, kalit=kalit)}>{q}</g>'


def _yorliqlar_yozilgan(yorit=None):
    """Narxlari yozilgan yorliqlar. yorit: {mol: style} — shu yorliq atrofida sariq hoshiya."""
    yorit = yorit or {}
    nat = ''
    for m, x in DK_X.items():
        if m in yorit:
            nat += f'<rect x="{x - 17}" y="{DK_Y - 15}" width="34" height="30" rx="7" fill="{QUYOSH}" {yorit[m]}/>'
        nat += _yorliq(x) + _raqam(DK_NARX[m], x, DK_Y + 1, h=13, rang=AQL, eni=2.4)
    return nat


@sahna('a_dokon', 2)
def a_dokon_2():
    """Bola — sotuvchi, ona — xaridor: ona nokni koʻrsatadi (yorligʻida 2), kaftida ikki tanga uzatadi; bola
    tangalarni olib sanaydi (pufakda tangalar birin-ketin), stolga qoʻyadi va nokni onaga beradi. Rollar
    almashadi (almashish belgisi): bola olmani koʻrsatadi (yorligʻida 1), bitta tanga beradi, ona olmani uzatadi."""
    s = Sahna(16)
    ona, bola = _qc_odamlar(s, BX=DK_BX, OX=DK_OX)
    MO, MB = (160, 210), (180, 210)                        # uchrashuv: ona kafti, bola kafti
    ol = lambda m, dy=-12: (DK_X[m], QC_STOL + dy)         # stoldagi narsani olish nuqtasi
    T1, T2 = (212, 246), (224, 246)                        # tangalar stolda
    eo = lambda v: _koz_ostida(ona, 'ong', v)
    eb = lambda v: _koz_ostida(bola, 'ch', v)
    yo = {0: 'dam', 3: 'dam', 7: eo((152, 226)), 12: eo((152, 226)), 16: eo(MO), 50: eo(MO), 55: eo((104, 208)), 60: 'dam',
          66: 'dam', 70: eo(MO), 80: eo(MO), 83: eo(ol('olma')), 86: eo(ol('olma')), 89: eo(MO), 92: eo(MO), 96: 'dam', 100: 'dam'}
    ona.qol('ong', eo(MO), yo, tomon='past')
    yb = {0: 'dam', 15: 'dam', 20: eb(MB), 24: eb(MB), 29: eb((204, 228)), 35: eb((204, 228)), 38: eb((T1[0] + 4, T1[1] - 10)),
          40: eb((T1[0] + 4, T1[1] - 10)), 43: eb(ol('nok')), 45: eb(ol('nok')), 48: eb(MB), 51: eb(MB), 55: 'dam',
          62: 'dam', 65: eb((140, 222)), 69: eb((140, 222)), 72: eb((T1[0], T1[1] - 10)), 74: eb((T1[0], T1[1] - 10)), 77: eb(MB),
          80: eb(MB), 89: eb(MB), 91: eb(MB), 95: eb((206, 226)), 99: eb((206, 226)), 100: 'dam'}
    bola.qol('ch', eb(MB), yb, tomon='past')
    ona.qara(8, 5).kul(0, 4, 52, 60, 92, 100).gapir(6, 12, qadam=3, kalit=False).gapir(50, 54, qadam=4, kalit=False).gapir(88, 92, qadam=4, kalit=False)
    bola.qara(-8, 5).kul(0, 4, 36, 44, 94, 100).qis(12).gapir(29, 35, qadam=3, kalit=False).gapir(64, 70, qadam=3, kalit=False)
    tanga = lambda o, k=True: f'<g {s.korin(*o, kalit=k)}>{_tanga(1.25)}</g>'
    ikki_tanga = lambda o, k=False: f'<g {s.korin(*o, kalit=k)}><g transform="translate(-5 2)">{_tanga(1.25)}</g><g transform="translate(5 -2)">{_tanga(1.25)}</g></g>'
    nok_q = lambda o: f'<g {s.korin(*o, kalit=False)}>{_nok(0, 14, 11.5)}</g>'
    olma_q = lambda o: f'<g {s.korin(*o, kalit=False)}>{_olma(0, 14, 13)}</g>'
    # kaftdagi narsalar
    ona_ich = (ona.kaftda('ong', ikki_tanga(((0, 22),), True), siljish=(0, -8)) + ona.kaftda('ong', nok_q(((51, 62),)), siljish=(0, -10))
               + ona.kaftda('ong', tanga(((78, 98),), k=False), siljish=(0, -8)) + ona.kaftda('ong', olma_q(((84, 90),)), siljish=(0, -10)))
    bola_ich = (bola.kaftda('ch', ikki_tanga(((22, 38),)), siljish=(0, -8)) + bola.kaftda('ch', nok_q(((44, 51),)), siljish=(0, -10))
                + bola.kaftda('ch', tanga(((72, 78),), k=False), siljish=(0, -8)) + bola.kaftda('ch', olma_q(((90, 100),)), siljish=(0, -10)))
    o_orqa, o_old = _ikki_qatlam(s, ona, 'ong', ((5, 58), (68, 94)), ona_ich, kalit=True)
    b_orqa, b_old = _ikki_qatlam(s, bola, 'ch', ((17, 53), (63, 99.9)), bola_ich, kalit=True)
    stolda = (_mollar(style={'nok': s.yashirin((44, 98), kalit=False), 'olma': s.yashirin((84, 98), kalit=False)})
              + f'<g transform="translate({T1[0]} {T1[1]})">{tanga(((39, 73),), k=False)}</g>'
              + f'<g transform="translate({T2[0]} {T2[1]})">{tanga(((39, 99.9),), k=False)}</g>')
    yorliq = _yorliqlar_yozilgan({'nok': s.mayin((6, 50)), 'olma': s.mayin((63, 96), kalit=False)})
    sanash = (f'<g transform="translate({DK_BX + 52} 74)"><g {s.mayin((26, 42), kalit=False)}>'
              f'{pufak(0, 0, 60, 40, dum=(-22, 34))}'
              f'<g transform="translate(-11 0)"><g {s.pop(28, 99, kalit=False)}>{_tanga(1.5)}</g></g>'
              f'<g transform="translate(11 0)"><g {s.pop(33, 99, kalit=False)}>{_tanga(1.5)}</g></g></g></g>')
    almash = f'<g transform="translate(150 58)"><g {s.pop(54, 68, kalit=False)}>{_almash_belgi()}</g></g>'
    return s.svg(ona.chiz(qolsiz=('ong',)) + o_orqa + bola.chiz(qolsiz=('ch',)) + b_orqa + _qc_stol() + stolda + yorliq
                 + o_old + b_old + sanash + almash)


def _teng(k=1.0):
    return f'<path d="M-6 -3 H6 M-6 3 H6" stroke="{SIYOH}" stroke-width="{2.6 * k:.2f}" stroke-linecap="round"/>'


@sahna('a_dokon', 3)
def a_dokon_3():
    """«Ikkita olma va bitta nok — qancha boʻladi?»: stolda ikki olma (yorligʻi 1 va 1) va nok (2). Ona soʻraydi
    (pufakda olma + olma + nok = soʻroq) va yorliqlarni birma-bir koʻrsatadi; bola barmoq bilan sanaydi: 1, 2, 3, 4.
    Javob: toʻrt tanga (bolaning pufagida). Ona chapak chaladi."""
    s = Sahna(13)
    ona, bola = _qc_odamlar(s, BX=DK_BX, OX=DK_OX)
    X = {'olma1': 122, 'olma2': 152, 'nok': 184}
    NARX = {'olma1': 1, 'olma2': 1, 'nok': 2}
    eo = lambda v: _koz_ostida(ona, 'ong', v)
    korsat = {'olma1': (30, 38), 'olma2': (41, 49), 'nok': (52, 64)}
    yo = {0: 'dam', 26: 'dam'}
    for m, (a, b) in korsat.items():
        p_ = eo((X[m] - 2, DK_Y + 19))
        yo[a], yo[b - 2] = p_, p_
    yo[68] = 'dam'
    _chapaklar(ona, ((76, 94, 3),), y=-82, keng=12, kalit='dam', ust={'ong': yo})   # yaqin kadr: kaftlar yelkadan ichkarida, tirsak pastga tushadi va kadrda qoladi
    o_orqa, o_old = _ikki_qatlam(s, ona, 'ong', ((28, 66),))
    ona.qara(8, 4).kul(0, 4, 70, 100).gapir(4, 22, qadam=4, kalit=False).gapir(30, 34, qadam=3, kalit=False).gapir(41, 45, qadam=3, kalit=False)
    # bola: barmoq bilan sanaydi (1, 2, 3, 4) va javob beradi
    tepa = (-50, -110)
    bola.qol('ch', tepa, {0: 'dam', 26: 'dam', 31: tepa, 96: tepa, 99: 'dam', 100: 'dam'}, tomon='tashqi')
    sanoq = [(1, 32, 42), (2, 42, 53), (3, 53, 59), (4, 59, 98)]
    barmoq = ''.join(bola.kaftda('ch', f'<g {s.korin((a, b), kalit=(son == 4))}>{_barmoqlar(son, bola.k * 0.9, kaft=False)}</g>', siljish=(0, -4))
                     for son, a, b in sanoq)
    bola.qara(-8, 6, yol={0: (-6, -2), 26: (-6, -2), 30: (-8, 6), 64: (-8, 6), 68: (-6, -2), 100: (-6, -2)}).kul(0, 4, 70, 100).qis(16)
    for son, a, b in sanoq:
        bola.gapir(a, a + 4, qadam=4, kalit=False)
    bola.gapir(66, 74, qadam=4, kalit=False)
    stolda = (_olma(X['olma1'], QC_STOL, 13) + _olma(X['olma2'], QC_STOL, 13) + _nok(X['nok'], QC_STOL, 11.5))
    yorliq = ''
    for m, x in X.items():
        a, b = korsat[m]
        yorliq += (f'<rect x="{x - 17}" y="{DK_Y - 15}" width="34" height="30" rx="7" fill="{QUYOSH}" {s.mayin((a - 2, b + 2), kalit=False)}/>'
                   + _yorliq(x) + _raqam(NARX[m], x, DK_Y + 1, h=13, rang=AQL, eni=2.4))
    savol = _gap(_olma(0, 11, 10), _plyus(0.8), _olma(0, 11, 10), _plyus(0.8), _nok(0, 13, 9), _teng(1.0), _sorov_belgi(0, 0, 0.95, KUBIK), oraliq=20)
    javob = ''.join(f'<g transform="translate({-21 + i * 14} 0)">{_tanga(1.25)}</g>' for i in range(4))
    puf_o = pufak(150, 40, 162, 46, dum=(-56, 46), ich=savol, style=s.mayin((2, 30)))
    puf_b = pufak(274, 52, 74, 38, dum=(-16, 36), ich=javob, style=s.mayin((64, 99)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + o_orqa + bola.chiz() + barmoq + _qc_stol() + stolda + yorliq + o_old
                 + puf_o + puf_b + chaqna(s, [(222, 70, 0.7), (316, 92, 0.6)], 74, 94)
                 + yurak(150, 112, 0.9, s.suz(78, 96, dy=-14, kalit=False)))



# ---------------- a_uchdi: Uchdi-uchdi ----------------
# Boshlovchi (ona) «… uchdi!» deydi: uchadigan narsada hamma qoʻlini koʻtaradi, uchmaydiganida — yoʻq.

def _sigir(k=1.0):
    """Sigirning boshi (oldidan): shoxlari, quloqlari, dogʻlari, pushti tumshugʻi."""
    return (f'<g transform="scale({k})">'
            + ''.join(f'<path d="M{z * 9} -14 Q{z * 13} -24 {z * 19} -22" fill="none" stroke="{SIYOH}" stroke-width="5.4" stroke-linecap="round"/>'
                      f'<path d="M{z * 9} -14 Q{z * 13} -24 {z * 19} -22" fill="none" stroke="{QUYOSH_OCH}" stroke-width="2.6" stroke-linecap="round"/>'
                      f'<path d="M{z * 12} -9 Q{z * 25} -14 {z * 26} -6 Q{z * 22} -1 {z * 12} -3 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>' for z in (-1, 1))
            + f'<path d="M-13 -12 Q0 -19 13 -12 Q16 0 13 9 H-13 Q-16 0 -13 -12 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M3 -16 Q10 -15 12 -8 Q6 -6 3 -10 Z" fill="{SIYOH}"/><path d="M-13 -2 Q-8 -4 -9 3 Q-12 4 -14 2 Z" fill="{SIYOH}"/>'
            f'<circle cx="-5.5" cy="-5" r="2" fill="{SIYOH}"/><circle cx="5.5" cy="-5" r="2" fill="{SIYOH}"/>'
            f'<rect x="-14" y="2" width="28" height="15" rx="7.5" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<ellipse cx="-5" cy="9.5" rx="2" ry="2.6" fill="{SIYOH}"/><ellipse cx="5" cy="9.5" rx="2" ry="2.6" fill="{SIYOH}"/></g>')


def _uchar_qush(s, a, b, k=1.0, kalit=False):
    """Pufak uchun: qanot qoqib uchayotgan qush."""
    return f'<g transform="translate(-2 10)">{_qush(k, _qanot_qoq(s, (a, b)), uchar=True)}</g>'


def _qol_kotar(odam, oraliqlar, tepa_ch, tepa_ong, silkit=4, kalit=False, ust=None):
    """Ikkala qoʻlni koʻtarish (oraliqlarda), tepada yengil silkitish. ust: {'ch': {...}, 'ong': {...}} qoʻshimcha."""
    for yon, tepa in (('ch', tepa_ch), ('ong', tepa_ong)):
        z = -1 if yon == 'ch' else 1
        yol = {0: 'dam', 100: 'dam'}
        for a, b in oraliqlar:
            yol[max(a - 3, 0)], yol[a + 2] = 'dam', tepa
            t_ = a + 2
            while t_ + 4 <= b - 3:
                yol[t_ + 2], yol[t_ + 4] = (tepa[0] + z * silkit, tepa[1] + 3), tepa
                t_ += 4
            yol[b - 3], yol[b + 1] = tepa, 'dam'
        if ust:
            yol.update(ust.get(yon, {}))
        odam.qol(yon, tepa if kalit else 'dam', {k_: v for k_, v in sorted(yol.items()) if 0 <= k_ <= 100})
    return odam


UC_OX, UC_BX, UC_QX = 62, 176, 276
UC_ONA_Q = ((-46, -154), (46, -154))
UC_BOLA_Q = ((-42, -120), (42, -120))


def _uc_odamlar(s):
    ona = Ona(s, UC_OX, k=1.0).qara(5, 1)
    bola = _bola(s, UC_BX).qara(-4, 1)
    qiz = _ortoq(s, UC_QX).qara(-6, 1)
    return ona, bola, qiz


@sahna('a_uchdi', 1)
def a_uchdi_1():
    """«Qush uchdi!»: ona (boshlovchi) aytadi — pufakda qanot qoqib uchayotgan qush; hamma qoʻlini koʻtarib,
    qanotdek silkitadi. Soʻng «Kapalak uchdi!» — yana hamma qoʻlini koʻtaradi."""
    s = Sahna(10)
    ona, bola, qiz = _uc_odamlar(s)
    up = ((16, 42), (64, 90))
    _qol_kotar(ona, up, *UC_ONA_Q, silkit=6, kalit=True)
    _qol_kotar(bola, up, *UC_BOLA_Q, kalit=True)
    _qol_kotar(qiz, ((18, 43), (66, 91)), *UC_BOLA_Q, kalit=True)
    ona.kul(0, 99).gapir(4, 14, qadam=4, kalit=False).gapir(52, 62, qadam=4, kalit=False)
    bola.kul(0, 2, 18, 44, 66, 100).qis(8, 56)
    qiz.kul(0, 2, 20, 45, 68, 100).qis(10, 58)
    for o in (bola, qiz):
        o.qatlam('ogiz_ochiq', (20, 38), (68, 86), kalit=False)
    puf = (pufak(130, 46, 64, 52, dum=(-40, 50), ich=_uchar_qush(s, 4, 40, 1.05), style=s.mayin((2, 44)))
           + pufak(130, 46, 64, 52, dum=(-40, 50), ich=f'<g {s.bur(0, {0: 0, 52: 0, 55: -10, 58: 10, 61: -10, 64: 10, 67: -10, 70: 10, 73: 0, 100: 0})}>{_kapalak(1.0)}</g>',
                    style=s.mayin((48, 94), kalit=False)))
    return s.svg(soya(UC_OX, 52) + ona.chiz() + soya(UC_BX, 26) + bola.chiz() + soya(UC_QX, 26) + qiz.chiz() + puf
                 + chaqna(s, [(150, 120, 0.6), (232, 104, 0.6), (318, 110, 0.6)], 20, 40)
                 + chaqna(s, [(150, 120, 0.6), (232, 104, 0.6), (318, 110, 0.6)], 68, 88))


@sahna('a_uchdi', 2)
def a_uchdi_2():
    """«Sigir uchdi!»: pufakda sigir — hech kim qoʻl koʻtarmaydi. Bolaning qoʻli bir oz koʻtarilib, toʻxtab qoladi;
    qiz kulgisini kaftini ogʻziga qoʻyib bosadi. Ikkalasining tepasida yashil belgi. Soʻng «Qush uchdi!» — endi
    hamma qoʻlini koʻtaradi."""
    s = Sahna(11)
    ona, bola, qiz = _uc_odamlar(s)
    up = ((62, 90),)
    _qol_kotar(ona, up, *UC_ONA_Q, silkit=6)
    _qol_kotar(bola, up, *UC_BOLA_Q, ust={'ong': {14: 'dam', 19: (34, -108), 23: (34, -108), 28: 'dam'}})
    lab = qiz.yuz_nuqta('ogiz')
    _qol_kotar(qiz, ((64, 91),), *UC_BOLA_Q, ust={'ch': {28: 'dam', 33: (lab[0] - 2, lab[1] + 6), 44: (lab[0] - 2, lab[1] + 6), 49: 'dam'}})
    ona.kul(0, 99).gapir(4, 14, qadam=4, kalit=False).gapir(52, 60, qadam=4, kalit=False)
    bola.qatlam('qosh_baland', (17, 30), kalit=False).qatlam('ogiz_o', (19, 27), kalit=False).kul(30, 46, 64, 100).qis(8, 54)
    qiz.kul(0, 46, 66, 100).qis(12)
    for o in (bola, qiz):
        o.qatlam('ogiz_ochiq', (68, 86), kalit=False)
    belgi = lambda x, t_: f'<g transform="translate({x} 92)"><g {s.pop(t_, 50)}>{_belgi_tasdiq(1.2)}</g></g>'
    puf = (pufak(130, 46, 64, 52, dum=(-40, 50), ich=f'<g transform="translate(0 4)">{_sigir(1.05)}</g>', style=s.mayin((2, 48)))
           + pufak(130, 46, 64, 52, dum=(-40, 50), ich=_uchar_qush(s, 52, 90, 1.05), style=s.mayin((50, 94), kalit=False)))
    return s.svg(soya(UC_OX, 52) + ona.chiz() + soya(UC_BX, 26) + bola.chiz() + soya(UC_QX, 26) + qiz.chiz() + puf
                 + belgi(UC_BX, 32) + belgi(UC_QX, 35)
                 + chaqna(s, [(150, 120, 0.6), (226, 104, 0.6), (318, 110, 0.6)], 66, 88))


def _fant_puf():
    """Fant: qoʻshiq (nota) yoki sakrash (sakrayotgan bola)."""
    sakra = (f'<g transform="translate(0 -1)">{_mini_odamcha(kul=True)}</g>'
             f'<path d="M-12 12 Q-12 4 -8 2 M12 12 Q12 4 8 2" fill="none" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round" opacity="0.5"/>')
    return _gap(_lavha(nota(0, 0, 1.15)), _lavha(sakra), oraliq=44)


@sahna('a_uchdi', 3)
def a_uchdi_3():
    """Xato — fant: «Sigir uchdi!» deganda qiz adashib qoʻlini koʻtaradi; hamma kuladi, qiz kaftini ogʻziga
    qoʻyadi. Ona fantni aytadi (pufakda nota va sakrayotgan bola): qiz qoʻshiq aytadi (notalar suzadi), keyin
    uch marta sakraydi; bola va ona chapak chalib turadi."""
    s = Sahna(13)
    ona, bola, qiz = _uc_odamlar(s)
    lab = qiz.yuz_nuqta('ogiz')
    xato = {}
    _qol_kotar(qiz, ((12, 28),), *UC_BOLA_Q, ust={'ch': {31: 'dam', 35: (lab[0] - 2, lab[1] + 6), 42: (lab[0] - 2, lab[1] + 6), 46: 'dam'}})
    qiz.qatlam('ogiz_o', (28, 34), kalit=False).qatlam('qosh_baland', (26, 36), kalit=False).kul(36, 42, 50, 100)
    qiz.qatlam('ogiz_ochiq', (48, 64), kalit=True).qism('butun', s.sakra(68, 76, 84, dy=-12, eni=4))
    qiz.qara(-6, 1, yol={0: (-6, 1), 46: (-6, 1), 50: (0, 2), 100: (0, 2)})
    _chapaklar(bola, ((66, 92, 5),), y=-80, keng=20, kalit='dam')
    _chapaklar(ona, ((66, 92, 5),), y=-80, keng=26, kalit='dam')
    ona.kul(30, 100).gapir(3, 12, qadam=4, kalit=False).gapir(36, 44, qadam=4, kalit=False)
    bola.kul(30, 100).qatlam('ogiz_ochiq', (30, 38), kalit=False).qis(10)
    sway = s.bur(0, {0: 0, 48: 0, 52: -4, 56: 4, 60: -4, 64: 0, 100: 0}, nuqta=(UC_QX, YER))
    qiz.qism('tana', sway)
    notalar = ''.join(nota(UC_QX + dx, 104, 1.0, s.suz(t_, t_ + 14, dx=dx * 0.4, dy=-20, kalit=(i == 1)), juft=(i % 2 == 1))
                      for i, (dx, t_) in enumerate(((-26, 48), (22, 52), (-14, 58))))
    puf = (pufak(130, 46, 64, 52, dum=(-40, 50), ich=f'<g transform="translate(0 4)">{_sigir(1.05)}</g>', style=s.mayin((2, 30), kalit=False))
           + pufak(132, 46, 100, 52, dum=(-42, 50), ich=_fant_puf(), style=s.mayin((34, 62))))
    return s.svg(soya(UC_OX, 52) + ona.chiz() + soya(UC_BX, 26) + bola.chiz() + soya(UC_QX, 26) + qiz.chiz() + puf + notalar
                 + _qarsak(s, bola, _chapak_vaqt(66, 92, 5), y=-80)
                 + chaqna(s, [(UC_QX - 30, 100, 0.6), (UC_QX + 34, 96, 0.6)], 84, 98))



# ---------------- a_topishmoq: Topishmoqlar ----------------
# Topishmoq — belgilar qatori (alomatlar) va soʻroq; javob — pufakdagi rasm.

def _quloqlar(k=1.0, yorit=''):
    """Uzun quloqlar (quyonniki): (0, 0) — quloqlar asosi."""
    return (f'<g transform="scale({k})">' + ''.join(
        f'<g transform="translate({z * 5} 0) rotate({z * 16})"><ellipse cx="0" cy="-12" rx="5.2" ry="13" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
        f'<ellipse cx="0" cy="-11" rx="2.4" ry="9" fill="{PUSHTI}"/></g>' for z in (-1, 1)) + '</g>')


def _quyon_yuz(k=1.0, quloq_st='', ogiz_st=''):
    """Quyonning boshi (oldidan): uzun quloqlar, pushti burun, moʻylovlar, ikki tishi."""
    quloq = ''.join(f'<g transform="translate({z * 6} -9) rotate({z * 12})"><ellipse cx="0" cy="-12" rx="5.4" ry="13" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
                    f'<ellipse cx="0" cy="-11" rx="2.4" ry="8.5" fill="{PUSHTI}"/></g>' for z in (-1, 1))
    return (f'<g transform="scale({k})"><g {quloq_st}>{quloq}</g>'
            f'<ellipse cx="0" cy="3" rx="14" ry="12.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<circle cx="-5.5" cy="0" r="1.9" fill="{SIYOH}"/><circle cx="5.5" cy="0" r="1.9" fill="{SIYOH}"/>'
            f'<ellipse cx="-9" cy="6" rx="2.6" ry="1.6" fill="{PUSHTI}"/><ellipse cx="9" cy="6" rx="2.6" ry="1.6" fill="{PUSHTI}"/>'
            f'<path d="M-2.2 4.5 H2.2 L0 6.8 Z" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<g {ogiz_st}><path d="M0 6.8 V9 M-3.5 9 Q0 11 3.5 9" fill="none" stroke="{SIYOH}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<rect x="-2.4" y="9.6" width="4.8" height="3.6" rx="0.8" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.1"/></g>'
            f'<path d="M-7 6 L-17 4 M-7 8 L-16 10 M7 6 L17 4 M7 8 L16 10" stroke="{SIYOH}" stroke-width="1" stroke-linecap="round" opacity="0.6"/></g>')


def _bug_belgi(k=1.0):
    """Issiq bugʻ: uchta toʻlqinli chiziq."""
    return (f'<g transform="scale({k})">' + ''.join(
        f'<path d="M{dx} 10 q-4 -5 0 -10 q4 -5 0 -10" fill="none" stroke="{KULRANG}" stroke-width="2.8" stroke-linecap="round"/>' for dx in (-7, 0, 7)) + '</g>')


def _quyish_belgi(k=1.0):
    """Piyolaga quyish: piyola va unga tushayotgan oqim strelkasi."""
    return (f'<g transform="scale({k})">{narsa("piyola", 0, 6, 26)}'
            f'<path d="M0 -14 V-3" stroke="{TANA}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M-4 -6 L0 -1.5 L4 -6" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>')


def _topishmoq(*belgilar):
    """Topishmoq pufagi ichi: alomat lavhalari va soʻroq."""
    return _gap(*[_lavha(b, w=34, h=34) for b in belgilar], _sorov_belgi(0, 0, 0.95, KUBIK), oraliq=38)


TP_OX, TP_BX = 84, 236


def _oylash(s, odam, yon, a, b, iyak=None):
    """Qoʻl iyakda (oʻylayapti) a..b oraligʻida; yol qoʻshimcha sifatida qaytadi."""
    iyak = iyak or ((-5, -101) if yon == 'ch' else (5, -101))
    return {a - 3: 'dam', a + 1: iyak, b - 1: iyak, b + 3: 'dam'}


@sahna('a_topishmoq', 1)
def a_topishmoq_1():
    """Oddiy topishmoqlar: ona aytadi — pufakda alomatlar: uzun quloqlar, sabzi va soʻroq. Bola oʻylaydi (qoʻli
    iyagida), «quyon!» deydi — pufagida quyon. Keyin uy buyumi: bugʻ va piyolaga quyish — bola «choynak!» deydi.
    Ona har safar chapak chaladi."""
    s = Sahna(13)
    ona = Ona(s, TP_OX, k=1.0).qara(5, 1).kul(0, 99).gapir(4, 18, qadam=4, kalit=False).gapir(52, 66, qadam=4, kalit=False)
    _chapaklar(ona, ((38, 48, 2), (86, 96, 2)), y=-80, keng=26, kalit='dam')
    bola = _bola(s, TP_BX).qara(-5, 1).qis(8)
    bola.qol('ch', 'dam', {0: 'dam', **_oylash(s, bola, 'ch', 22, 32), **_oylash(s, bola, 'ch', 68, 78), 100: 'dam'})
    bola.qara(-5, 1, yol={0: (-5, 1), 22: (-5, 1), 25: (-3, -8), 32: (-3, -8), 35: (-5, 1), 68: (-5, 1), 71: (-3, -8), 78: (-3, -8),
                          81: (-5, 1), 100: (-5, 1)})
    bola.kul(0, 4, 34, 50, 82, 100).gapir(34, 40, qadam=3, kalit=False).gapir(82, 88, qadam=3, kalit=False)
    q1 = _topishmoq(f'<g transform="translate(0 12)">{_quloqlar(0.8)}</g>', f'<g transform="rotate(-30)">{_sabzi(0.62)}</g>')
    q2 = _topishmoq(_bug_belgi(0.8), _quyish_belgi(0.95))
    puf = (pufak(150, 46, 132, 52, dum=(-48, 52), ich=q1, style=s.mayin((2, 34), kalit=False))
           + pufak(150, 46, 132, 52, dum=(-48, 52), ich=q2, style=s.mayin((50, 82)))
           + pufak(272, 56, 60, 56, dum=(-24, 50), ich=f'<g transform="translate(0 6)">{_quyon_yuz(1.0)}</g>', style=s.mayin((32, 50), kalit=False))
           + pufak(272, 56, 60, 56, dum=(-24, 50), ich=f'<g transform="translate(0 15)">{_choynak(0.9)}</g>', style=s.mayin((80, 99))))
    return s.svg(soya(TP_OX, 52) + ona.chiz() + soya(TP_BX, 26) + bola.chiz() + puf
                 + kutish(s, 262, 104, 22, 32) + kutish(s, 262, 104, 68, 78)
                 + chaqna(s, [(130, 118, 0.6), (284, 112, 0.6)], 38, 50) + chaqna(s, [(130, 118, 0.6), (284, 112, 0.6)], 86, 98))


@sahna('a_topishmoq', 2)
def a_topishmoq_2():
    """«Nega quyon?»: ona soʻraydi (pufakda quyon va soʻroq). Bola tushuntiradi: kaftlarini boshiga qoʻyib quloq
    yasaydi — pufagida uzun quloqlar yonida yashil belgi; soʻng sabzi kemirgandek qiladi — sabzi yonida ham belgi.
    Ona bosh irgʻab tinglaydi, yurak."""
    s = Sahna(12)
    ona = Ona(s, TP_OX, k=1.0).qara(5, 1).kul(0, 99).gapir(4, 14, qadam=4, kalit=False).qis(30, 60)
    ona.bosh(0, {0: 0, 74: 0, 77: 5, 80: 0, 83: 5, 86: 0, 100: 0})
    bola = _bola(s, TP_BX).qara(-5, 1).kul(0, 4, 30, 46, 74, 100).qis(16)
    quloq = ((-30, -127), (30, -127))
    ogiz = (5, -104)
    bola.qol('ch', quloq[0], {0: 'dam', 20: 'dam', 25: quloq[0], 44: quloq[0], 48: 'dam', 100: 'dam'})
    yo = {0: 'dam', 20: 'dam', 25: quloq[1], 44: quloq[1], 49: ogiz}
    for i in range(6):
        yo[51 + i * 3], yo[52.5 + i * 3] = (ogiz[0], ogiz[1] + 3), ogiz
    yo.update({70: ogiz, 74: 'dam', 100: 'dam'})
    bola.qol('ong', quloq[1], yo)
    bola.qatlam('ogiz_ochiq', *[(51 + i * 3, 52.5 + i * 3) for i in range(6)], kalit=False).gapir(24, 32, qadam=4, kalit=False)
    barmoq = ''.join(bola.kaftda(yon, f'<g {s.korin((24, 46))}><g transform="rotate({z * 12})">{_barmoqlar(2, bola.k * 1.05, kaft=False)}</g></g>', siljish=(0, -6))
                     for yon, z in (('ch', -1), ('ong', 1)))
    tik = lambda x, t_: f'<g transform="translate({x} -16)"><g {s.pop(t_, 99)}>{_belgi_tasdiq(1.0)}</g></g>'
    ich = (f'<g transform="translate(-42 0)">{_lavha(f"<g transform=\"translate(0 12)\">{_quloqlar(0.75)}</g>", w=34, h=34)}</g>'
           f'<g transform="translate(0 4)">{_quyon_yuz(0.95)}</g>'
           f'<g transform="translate(42 0)">{_lavha(f"<g transform=\"rotate(-30)\">{_sabzi(0.6)}</g>", w=34, h=34)}</g>'
           + tik(-28, 30) + tik(56, 56))
    puf = (pufak(150, 46, 72, 52, dum=(-48, 52), ich=_gap(_quyon_yuz(0.85), _sorov_belgi(0, 0, 0.95, KUBIK), oraliq=30), style=s.mayin((2, 22), kalit=False))
           + pufak(214, 50, 140, 58, dum=(20, 56), ich=ich, style=s.mayin((20, 99))))
    return s.svg(soya(TP_OX, 52) + ona.chiz() + soya(TP_BX, 26) + bola.chiz() + barmoq + puf
                 + yurak(140, 112, 1.0, s.suz(78, 96, dy=-16, kalit=False)))


def _sut_kosa(k=1.0):
    """Sut quyilgan kosa."""
    return (f'<g transform="scale({k})"><path d="M-14 -3 H14 Q13 10 0 10 Q-13 10 -14 -3 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-3" rx="14" ry="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-5 -14 q-2 -3 0 -6 M2 -13 q-2 -3 0 -6" fill="none" stroke="{OQ}" stroke-width="0" /></g>')


def _sichqon(k=1.0):
    """Sichqoncha (yon koʻrinish, chapga qaragan)."""
    return (f'<g transform="scale({k})"><path d="M10 4 Q20 4 18 -6 Q17 -12 22 -13" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M-12 2 Q-14 -8 -2 -10 Q10 -11 11 2 Q11 6 0 6 H-8 Q-12 6 -12 2 Z" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<circle cx="-4" cy="-10" r="4.6" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="1.8"/><circle cx="-4" cy="-10" r="2.2" fill="{PUSHTI}"/>'
            f'<circle cx="-8.5" cy="-3" r="1.3" fill="{SIYOH}"/><circle cx="-13.5" cy="0.5" r="1.6" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="1"/></g>')


@sahna('a_topishmoq', 3)
def a_topishmoq_3():
    """Endi bola topishmoq toʻqiydi (almashish belgisi): pufagida alomatlar — kosada sut va sichqoncha, soʻroq.
    Ona oʻylaydi (qoʻli iyagida), «mushuk!» deydi — pufagida mushuk. Bola quvonib chapak chaladi."""
    s = Sahna(12)
    ona = Ona(s, TP_OX, k=1.0).qara(5, 1).kul(0, 6, 50, 100).qis(20)
    ona.qol('ong', 'dam', {0: 'dam', **_oylash(s, ona, 'ong', 32, 48, iyak=(6, -106)), 100: 'dam'}, tomon='past')
    ona.qara(5, 1, yol={0: (5, 1), 32: (5, 1), 35: (3, -8), 48: (3, -8), 51: (5, 1), 100: (5, 1)}).gapir(52, 58, qadam=3, kalit=False)
    bola = _bola(s, TP_BX).qara(-5, 1).kul(0, 4, 56, 100).gapir(14, 28, qadam=4, kalit=False).qis(38)
    _chapaklar(bola, ((60, 82, 3),), kalit='dam')
    bola.qism('butun', s.sakra(84, dy=-8, eni=5))
    q = _topishmoq(f'<g transform="translate(0 2)">{_sut_kosa(0.9)}</g>', f'<g transform="translate(1 3)">{_sichqon(0.95)}</g>')
    puf = (pufak(206, 48, 132, 52, dum=(30, 56), ich=q, style=s.mayin((10, 52)))
           + pufak(100, 44, 64, 58, dum=(-12, 50), ich=f'<g transform="translate(0 2)">{_mushuk_belgi(0.62)}</g>', style=s.mayin((50, 99))))
    almash = f'<g transform="translate(166 126)"><g {s.pop(0.5, 16, kalit=False)}>{_almash_belgi()}</g></g>'
    return s.svg(soya(TP_OX, 52) + ona.chiz() + soya(TP_BX, 26) + bola.chiz() + puf + almash
                 + kutish(s, 140, 108, 32, 48)
                 + _qarsak(s, bola, _chapak_vaqt(60, 82, 3)) + chaqna(s, [(204, 104, 0.6), (274, 100, 0.6)], 84, 98))



# ---------------- a_tez_aytish: Tez aytish ----------------
# Tezlik belgisi: shilliqqurt (sekin) va quyon (tez). Boʻgʻinlar — nuqtalar: sekin aytilganda siyrak, tezda zich.

def _shilliqqurt(k=1.0):
    """Shilliqqurt (oʻngga sudralyapti): (0, 0) — tanasi ostining oʻrtasi."""
    return (f'<g transform="scale({k})">'
            f'<path d="M-16 0 H10 Q16 0 16 -6 L15 -12 Q14 -15 12 -12 L11 -6 Q8 -3 4 -3 H-16 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M12 -12 L10 -19 M15 -12 L17 -19" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<circle cx="10" cy="-19.5" r="1.6" fill="{SIYOH}"/><circle cx="17" cy="-19.5" r="1.6" fill="{SIYOH}"/>'
            f'<circle cx="-4" cy="-10" r="10" fill="{TANA}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M-4 -10 m0 -2.5 a2.5 2.5 0 1 1 -2.5 2.5 a5 5 0 0 1 5 -5 a7.5 7.5 0 0 1 7 7" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>')


def _tez_quyon(k=1.0):
    """Tez: quyon boshi va orqasida tezlik chiziqlari."""
    return (f'<g transform="scale({k})"><path d="M-26 -4 H-16 M-28 3 H-17 M-25 10 H-17" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" opacity="0.5"/>'
            f'<g transform="translate(0 4)">{_quyon_yuz(0.78)}</g></g>')


def _ritm(s, vaqtlar, oraliq, r=4.6, rang=QALB, kalit=True):
    """Boʻgʻinlar ritmi: nuqtalar oʻz vaqtida chiqadi."""
    return _boginlar(s, vaqtlar, oraliq=oraliq, r=r, rang=rang, kalit=kalit)


def _sekin_gapir(odam, vaqtlar, ochiq=5):
    """Har boʻgʻinda ogʻiz keng ochiladi (sekin, aniq)."""
    for i, t_ in enumerate(vaqtlar):
        odam.qatlam('ogiz_ochiq' if i % 2 == 0 else 'ogiz_o', (t_ - 1, t_ + ochiq), kalit=False)
    return odam


@sahna('a_tez_aytish', 1)
def a_tez_aytish_1():
    """Avval sekin va aniq: ona tez aytishni sekin aytadi — pufakda shilliqqurt va boʻgʻin nuqtalari siyrak, birin-ketin
    chiqadi; har boʻgʻinda ogʻzi keng ochiladi va bosh irgʻaydi. Bola tinglab, xuddi shunday sekin takrorlaydi."""
    s = Sahna(12)
    OX, BX = 88, 236
    vo, vb = [8, 17, 26, 35], [56, 65, 74, 83]
    ona = Ona(s, OX, k=1.0).qara(5, 1).kul(0, 4, 44, 100)
    _sekin_gapir(ona, vo)
    ona.bosh(0, {0: 0, **{t_ + d: a for t_ in vo for d, a in ((-1, 0), (2.5, 4), (6, 0))}, 100: 0})
    bola = _bola(s, BX).qara(-5, 1).kul(0, 4, 90, 100).qis(20)
    _sekin_gapir(bola, vb)
    bola.bosh(0, {0: 0, **{t_ + d: a for t_ in vb for d, a in ((-1, 0), (2.5, -4), (6, 0))}, 100: 0})
    ich = lambda v, kalit: (f'<g transform="translate(-34 6)">{_shilliqqurt(1.0)}</g>'
                            f'<g transform="translate(18 0)">{_ritm(s, v, oraliq=16, kalit=kalit)}</g>')
    puf = (pufak(150, 48, 128, 48, dum=(-48, 50), ich=ich(vo, False), style=s.mayin((3, 46), kalit=False))
           + pufak(196, 48, 128, 48, dum=(36, 56), ich=ich(vb, True), style=s.mayin((50, 99))))
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + puf)


@sahna('a_tez_aytish', 2)
def a_tez_aytish_2():
    """Asta-sekin tezlashtirish: ona va bola birga aytadi. Pufakda yoʻl: shilliqqurtdan quyonga strelka; sariq
    belgi sekindan tezga siljiydi. Har aylanishda boʻgʻinlar tezroq chiqadi — ogʻizlar tezroq ochilib-yopiladi,
    boshlar tezroq tebranadi. Oxirida ikkalasi kuladi."""
    s = Sahna(13)
    OX, BX = 88, 236
    davralar = [(8, 30, 4), (36, 54, 6), (60, 76, 8)]     # (boshi, oxiri, boʻgʻinlar soni)
    ona = Ona(s, OX, k=1.0).qara(5, 1).kul(0, 4, 80, 100)
    bola = _bola(s, BX).qara(-5, 1).kul(0, 4, 80, 100)
    bo, bb = {0: 0, 100: 0}, {0: 0, 100: 0}
    for a, b, son in davralar:
        d = (b - a) / son
        for i in range(son):
            t_ = a + d * i
            for o in (ona, bola):
                o.qatlam('ogiz_ochiq', (t_, t_ + d * 0.55), kalit=False)
            bo.update({t_: 0, t_ + d * 0.5: 4})
            bb.update({t_: 0, t_ + d * 0.5: -4})
        bo[b], bb[b] = 0, 0
    ona.bosh(0, bo)
    bola.bosh(0, bb)
    # silkinib kulish
    for o in (ona, bola):
        o.qism('butun', s.sakra(82, 88, dy=-4, eni=3))
    yol = 'M-24 18 H24'
    marker = s.sur((48, 0), {0: (0, 0), 8: (0, 0), 30: (14, 0), 36: (14, 0), 54: (30, 0), 60: (30, 0), 76: (48, 0), 96: (48, 0), 100: (0, 0)})
    ich = (f'<g transform="translate(-40 2)">{_shilliqqurt(0.9)}</g><g transform="translate(42 -2)">{_tez_quyon(0.9)}</g>'
           f'<path d="M-24 18 H24" stroke="{SIYOH}" stroke-width="2.4" stroke-dasharray="3 4" stroke-linecap="round"/>'
           f'<path d="M20 13 L26 18 L20 23" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<g transform="translate(-24 18)"><g {marker}><circle r="6" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/></g></g>')
    puf = pufak(165, 44, 136, 62, dum=(-4, 58), ich=ich, style=s.mayin((2, 99)))
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + puf
                 + chaqna(s, [(132, 114, 0.6), (274, 110, 0.6)], 80, 96))


def _chalkash(k=1.0):
    """Adashgan tez aytish: chigallashgan chiziq (ip koptokdek)."""
    d = 'M-16 4 C-10 -12 2 -12 0 0 C-2 10 -14 6 -8 -4 C-2 -14 14 -8 8 2 C4 10 -6 2 2 -6 C8 -12 18 -2 16 6'
    return (f'<g transform="scale({k})"><path d="{d}" fill="none" stroke="{QALB}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')


def _doq_barmoq(k=1.0):
    """Doʻq qilayotgan barmoq (tanbeh): koʻtarilgan koʻrsatkich barmoq va silkinish chiziqlari."""
    return (f'<g transform="scale({k})"><g transform="translate(0 6)">{_barmoqlar(1, 1.0)}</g>'
            f'<path d="M-10 -14 Q-13 -10 -10 -6 M10 -14 Q13 -10 10 -6" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>')


@sahna('a_tez_aytish', 3)
def a_tez_aytish_3():
    """Kulgi bilan, tanbehsiz: bola tez aytayotib adashadi — pufagida chigal chiziq, ogʻzi «o» boʻlib qoladi. Ona
    kulib yuboradi, bola ham kuladi; ona uni yelkasidan quchadi. Ona pufagida: doʻq qilayotgan barmoq yonida qizil
    xoch (tanbeh yoʻq) va yurak."""
    s = Sahna(11)
    OX, BX = 92, 184
    ona = Ona(s, OX, k=1.0).qara(5, 1).kul(0, 4, 28, 100).qatlam('ogiz_ochiq', (30, 44), kalit=False)
    bola = _bola(s, BX).qara(-5, 1).kul(0, 4, 32, 100).qis(12)
    for i in range(8):
        bola.qatlam('ogiz_ochiq', (4 + i * 2.6, 5.4 + i * 2.6), kalit=False)
    bola.qatlam('ogiz_o', (25, 31), kalit=False).qatlam('qosh_baland', (24, 32), kalit=False).qatlam('ogiz_ochiq', (32, 46), kalit=True)
    yelka = bola.sahnaga(*bola.yelka('ch'))
    quch = _koz_ostida(ona, 'ong', (yelka[0] + 2, yelka[1] + 4))
    ona.qol('ong', quch, {0: 'dam', 34: 'dam', 40: quch, 96: quch, 99: 'dam', 100: 'dam'}, tomon='past')
    for o in (ona, bola):
        o.qism('tana', s.sakra(34, 40, 46, dy=-3, eni=3))
    tez = (f'<g transform="translate(-26 0)">{_tez_quyon(0.8)}</g>'
           f'<g transform="translate(20 4)">{_ritm(s, [5 + i * 2.6 for i in range(6)], oraliq=8, r=3.4, kalit=False)}</g>')
    chigal = (pufak(238, 50, 100, 50, dum=(-36, 52), ich=tez, style=s.mayin((2, 24), kalit=False, otish=2))
              + pufak(238, 50, 60, 50, dum=(-36, 52), ich=_chalkash(1.15), style=s.mayin((22, 44), kalit=False, otish=2)))
    ich = (f'<g transform="translate(-20 0)">{_lavha(_doq_barmoq(1.0), w=34, h=36)}</g>'
           f'<g transform="translate(-6 -14)"><g {s.pop(54, 99)}>{_belgi_rad(0.95)}</g></g>'
           + yurak(22, 0, 1.3))
    puf = pufak(112, 46, 92, 54, dum=(-6, 50), ich=ich, style=s.mayin((48, 99)))
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BX, 26) + bola.chiz() + ona.qol_svg('ong') + chigal + puf
                 + chaqna(s, [(150, 112, 0.6), (214, 100, 0.6)], 32, 48)
                 + yurak(240, 96, 0.9, s.suz(70, 94, dy=-16, kalit=False)))



# ---------------- a_hikoya: Hikoyani davom ettir ----------------
# Hikoya — lavhalar: ona qoʻshgan lavha yashil (Muhit) hoshiyada, bolaniki — sariq (Quyosh).

def _quyon_mini(k=1.0):
    """Kichkina quyon (oʻtirgan, oldidan): (0, 0) — yerdagi oʻrta nuqta."""
    return (f'<g transform="scale({k})"><ellipse cx="0" cy="-9" rx="10" ry="9" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<ellipse cx="-6" cy="-1" rx="4" ry="2.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<ellipse cx="6" cy="-1" rx="4" ry="2.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<g transform="translate(0 -22)">{_quyon_yuz(0.62)}</g></g>')


def _hikoya_ich(tur):
    """Hikoya lavhasi ichi ((0, 0) atrofida, ~46x38): 'quyon' — oʻtloqda quyon, 'sabzi' — quyon sabzi topdi,
    'dost' — quyon va qush."""
    yer = f'<path d="M-22 14 H22" stroke="{MUHIT}" stroke-width="3" stroke-linecap="round"/>'
    if tur == 'quyon':
        return yer + _quyosh(14, -10, 5).replace('stroke-width="2.6"', 'stroke-width="1.6"') + f'<g transform="translate(-4 14)">{_quyon_mini(0.82)}</g>'
    if tur == 'sabzi':
        return yer + f'<g transform="translate(-8 14)">{_quyon_mini(0.82)}</g><g transform="translate(13 9) rotate(-70)">{_sabzi(0.5)}</g>'
    return yer + f'<g transform="translate(-9 14)">{_quyon_mini(0.82)}</g><g transform="translate(13 14)">{_qush(0.62)}</g>'


def _hikoya_lavha(tur, rang, style=''):
    return (f'<g {style}><rect x="-27" y="-22" width="54" height="44" rx="6" fill="{OQ}" stroke="{rang}" stroke-width="4"/>'
            f'<rect x="-27" y="-22" width="54" height="44" rx="6" fill="none" stroke="{SIYOH}" stroke-width="1.4"/>'
            f'<g transform="translate(0 2)">{_hikoya_ich(tur)}</g></g>')


HK_OX, HK_BX = 84, 240


@sahna('a_hikoya', 1)
def a_hikoya_1():
    """Ona hikoyani boshlaydi: «Bir kuni kichkina quyon…» — pufakda oʻtloqdagi quyon (lavha) va davomi kutilayotgan
    uch nuqta. Bola qiziqib tinglaydi, soʻng qoʻlini iyagiga qoʻyib, keyingi gapni oʻylaydi."""
    s = Sahna(11)
    ona = Ona(s, HK_OX, k=1.0).qara(5, 1).kul(0, 4, 56, 100).gapir(6, 40, qadam=5, kalit=False)
    ona.qol('ong', 'dam', {0: 'dam', 8: 'dam', 13: (40, -120), 38: (40, -120), 44: 'dam', 100: 'dam'})
    bola = _bola(s, HK_BX).qara(-5, 1).kul(0, 4, 86, 100).qis(24)
    bola.qatlam('qosh_baland', (14, 44), kalit=False).qatlam('ogiz_o', (20, 30), kalit=False)
    bola.qol('ch', 'dam', {0: 'dam', **_oylash(s, bola, 'ch', 56, 84), 100: 'dam'})
    bola.qara(-5, 1, yol={0: (-5, 1), 56: (-5, 1), 59: (-3, -8), 84: (-3, -8), 87: (-5, 1), 100: (-5, 1)})
    sakra = s.sakra(14, 30, dy=-5, eni=4)
    lav = f'<g transform="translate(-14 0)"><g transform="translate(0 2)">{_hikoya_lavha("quyon", MUHIT)}</g></g>'
    ich = lav + kutish(s, 24, 6, 26, 99, kalit=True)
    puf = pufak(156, 48, 112, 62, dum=(-50, 50), ich=ich, style=s.mayin((3, 99)))
    return s.svg(soya(HK_OX, 52) + ona.chiz() + soya(HK_BX, 26) + bola.chiz() + puf
                 + kutish(s, 264, 104, 58, 86))


@sahna('a_hikoya', 2)
def a_hikoya_2():
    """Navbat bilan: tepada hikoya qatori. Ona gapiradi — birinchi lavha (oʻtloqdagi quyon, yashil hoshiya) chiqadi;
    bola qoʻshadi — ikkinchi lavha (quyon sabzi topdi, sariq hoshiya); yana ona — uchinchi (quyon va qush doʻst).
    Lavhalar orasida strelkalar — hikoya tartibi."""
    s = Sahna(13)
    ona = Ona(s, HK_OX, k=1.0).qara(5, -2).kul(0, 4, 26, 60, 84, 100).gapir(6, 24, qadam=4, kalit=False).gapir(62, 80, qadam=4, kalit=False)
    bola = _bola(s, HK_BX).qara(-5, -2).kul(0, 4, 56, 100).gapir(32, 50, qadam=4, kalit=False).qis(16, 70)
    bola.qol('ong', 'dam', {0: 'dam', 32: 'dam', 37: (36, -124), 50: (36, -124), 55: 'dam', 100: 'dam'})
    ona.qol('ong', 'dam', {0: 'dam', 6: 'dam', 11: (42, -122), 22: (42, -122), 27: 'dam', 62: 'dam', 67: (42, -122), 78: (42, -122), 83: 'dam', 100: 'dam'})
    slot = [(88, 46), (165, 46), (242, 46)]
    lav = [('quyon', MUHIT, 12), ('sabzi', QUYOSH, 38), ('dost', MUHIT, 68)]
    qator = ''
    for (x, y), (tur, rang, t_) in zip(slot, lav):
        qator += f'<g transform="translate({x} {y})"><g {s.pop(t_, 99)}>{_hikoya_lavha(tur, rang)}</g></g>'
    strelka = ''.join(f'<g {s.mayin((t_, 99), otish=3)}><path d="M{x + 31} 46 H{x + 44}" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round"/>'
                      f'<path d="M{x + 40} 41.5 L{x + 45} 46 L{x + 40} 50.5" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>'
                      for x, t_ in ((88, 38), (165, 68)))
    # kim gapirayotgani: lavhadan gapiruvchiga nuqtali chiziq
    iz = (nuqtali(98, 72, 112, 96, strelka='yoq', style=s.mayin((8, 30), kalit=False))
          + nuqtali(176, 72, 216, 100, strelka='yoq', style=s.mayin((34, 56), kalit=False))
          + nuqtali(232, 72, 116, 98, strelka='yoq', style=s.mayin((64, 86), kalit=False)))
    return s.svg(soya(HK_OX, 52) + ona.chiz() + soya(HK_BX, 26) + bola.chiz() + qator + strelka + iz
                 + chaqna(s, [(130, 110, 0.6), (272, 104, 0.6)], 86, 98))


def _lenta(ich='', eni=64, style=''):
    """Pufak uchun: nom lentasi (hikoya nomi) — ikki uchi ayri tasma, ichida belgilar."""
    w = eni / 2
    uch = lambda s_: (f'<path d="M{s_ * (w - 6)} -4 L{s_ * (w + 10)} -4 L{s_ * (w + 5)} 4 L{s_ * (w + 10)} 12 L{s_ * (w - 6)} 12 Z" '
                      f'fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>')
    return (f'<g {style}>{uch(-1)}{uch(1)}<rect x="{-w}" y="-12" width="{eni}" height="22" rx="3" fill="{QUYOSH_OCH}" stroke="{SIYOH}" '
            f'stroke-width="2"/>{ich}</g>')


def _chizgi_seriya(s, ch, a, b, rang=AQL, eni=2.6, tanaf=1.2):
    """Bir necha chizgʻi a..b da ketma-ket chiziladi (uzunligiga qarab). Qaytaradi: (svg, [vaqtlar])."""
    uz = [sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(pts + ([pts[0]] if y else []), pts[1:] + ([pts[0]] if y else [])))
          for pts, y in ch]
    birlik = (b - a - tanaf * (len(ch) - 1)) / sum(uz)
    svg, vaqtlar, t = '', [], a
    for (pts, y), L in zip(ch, uz):
        t1 = t + L * birlik
        g, v = _chizish(s, pts, round(t, 2), round(t1, 2), rang=rang, eni=eni, yopiq=y)
        svg += g
        vaqtlar.append(v)
        t = t1 + tanaf
    return svg, vaqtlar


def _qalam_kaft(vaqtlar, uch, ichida=None):
    """Qalam uchi vaqtlari -> kaft yoʻli (chizgʻilar orasida qalam biroz koʻtariladi)."""
    yol = {}
    for v in vaqtlar:
        (t0, p0), (t1, p1) = v[0], v[-1]
        yol[t0 - 0.5] = (p0[0] - uch[0] + 2, p0[1] - uch[1] - 5)
        yol.update({t_: (p[0] - uch[0], p[1] - uch[1]) for t_, p in _siyrak(v)})
        yol[t1 + 0.5] = (p1[0] - uch[0] + 2, p1[1] - uch[1] - 5)
    return yol


HK_Q = (110, 164, 96, 82)                       # 3-qadam: taxtachadagi qogʻoz (x, y, eni, boʻyi)


def _hk_nom_chizgi():
    """Hikoya nomi (qoʻlyozma kabi toʻlqin chiziq, matn emas): ikki soʻz."""
    x, y, w, h = HK_Q
    nat = []
    for x0, x1 in ((x + 14, x + 46), (x + 52, x + 82)):
        n = int((x1 - x0) / 1.6)
        pts = [(x0 + (x1 - x0) * i / n - 1.6 * math.sin(2 * math.pi * 4 * i / n),
                y + 13 - 3.4 * abs(math.sin(math.pi * 4 * i / n))) for i in range(n + 1)]
        nat.append((pts, False))
    return nat


def _hk_rasm_chizgi():
    """Bolaning rasmi (sahna koordinatasida): quyon va qush yonma-yon, tagida yer."""
    x, y, w, h = HK_Q
    cx, cy = x + 32, y + 50                     # quyon boshi
    qx, qy = x + 70, y + 64                     # qush tanasi
    return [
        (_doira_nuqtalar(cx, cy, 8), True),                                                     # quyon: bosh
        ([(cx - 4, cy - 7), (cx - 7, cy - 16), (cx - 7, cy - 23), (cx - 4, cy - 24), (cx - 1, cy - 16), (cx - 0.5, cy - 8)], False),  # quloq
        ([(cx + 2, cy - 8), (cx + 4, cy - 16), (cx + 7, cy - 23), (cx + 10, cy - 22), (cx + 8, cy - 14), (cx + 5, cy - 6.5)], False),  # quloq
        (_doira_nuqtalar(cx, cy + 19, 10, n=10, ry=10), True),                                  # tana
        (_doira_nuqtalar(qx, qy, 6.5, n=8), True),                                              # qush: tana
        (_tor([(qx + 6, qy - 3), (qx + 12, qy - 1), (qx + 6.5, qy + 1.5)]), False),             # tumshuq
        ([(qx - 5, qy), (qx - 1, qy - 5), (qx + 2, qy + 1)], False),                            # qanot
        (_tor([(x + 10, y + 74), (x + 86, y + 74)]), False),                                    # yer
    ]


def _hk_taxta():
    x, y, w, h = HK_Q
    return (f'<rect x="{x - 7}" y="{y - 9}" width="{w + 14}" height="{QC_STOL - y + 9}" rx="5" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{x + w / 2 - 13}" y="{y - 13}" width="26" height="10" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>')


@sahna('a_hikoya', 3)
def a_hikoya_3():
    """Oxirida nom (yaqin kadr): ona soʻraydi — pufakda nom lentasi va soʻroq. Bola oʻylab aytadi — lentada quyon va
    qush. Ona nomni qogʻoz tepasiga yozadi (toʻlqin chiziq, matn emas), bola tagiga hikoya rasmini chizadi:
    quyon va qush. Ikkalasi rasmga qarab jilmayadi."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=242)
    x, y, w, h = HK_Q
    NA, NB = 30, 44                             # ona nom yozadi
    RA, RB = 50, 88                             # bola rasm chizadi
    nom, nv = _chizgi_seriya(s, _hk_nom_chizgi(), NA, NB, rang=MUHIT, eni=2.2, tanaf=2)
    rasm, rv = _chizgi_seriya(s, _hk_rasm_chizgi(), RA, RB, rang=AQL, eni=2.6)
    # ona: taxtachani ushlaydi, nom yozadi
    OK_ = 1.3
    ouch = (12 * OK_, -7 * OK_)
    ushla = (x - 3, y + 66)
    oy = {0: ushla, NA - 7: ushla, **_qalam_kaft(nv, ouch), NB + 6: ushla, 100: ushla}
    _qol_yoli(ona, 'ong', ushla, {round(t_, 2): p for t_, p in sorted(oy.items())}, tomon='past')
    oqalam = ona.kaftda('ong', f'<g transform="scale({OK_})">{_mum(MUHIT, uch=(12, -7))}</g>')
    # bola: avval iyagida (oʻylaydi), soʻng stolda, keyin chizadi
    MK = 1.5
    buch = (-16 * MK, -6 * MK)
    iyak = bola.sahnaga(-7, -101)
    stol = (x + w + 36, QC_STOL - 2)
    by = {0: stol, 6: stol, 10: iyak, 18: iyak, 23: stol, RA - 6: stol, **_qalam_kaft(rv, buch), RB + 5: stol, 100: stol}
    _qol_yoli(bola, 'ch', stol, {round(t_, 2): p for t_, p in sorted(by.items())}, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (298, 250)))
    bqalam = bola.kaftda('ch', f'<g transform="scale({MK})">{_mum(AQL, uch=(-16, -6))}</g>')
    ona.qara(8, 3, yol={0: (6, -3), 4: (6, -3), 19: (9, -3), 28: (9, 5), 100: (9, 5)}).kul(0, 99).gapir(3, 15, qadam=4, kalit=False).qis(46, 82)
    ona.bosh(0, {0: 0, 90: 0, 92.5: 5, 95: 0, 97.5: 5, 100: 0})
    bola.qara(-8, 6, yol={0: (-6, -2), 8: (-4, -8), 18: (-4, -8), 21: (-6, -2), 28: (-8, 6), 100: (-8, 6)})
    bola.kul(0, 4, 20, 32, 89, 99, kalit=True).gapir(20, 30, qadam=4, kalit=False).qis(60)
    soru = _lenta(_sorov_belgi(0, 0, 0.8, KUBIK), eni=48)
    javob = _lenta(_gap(f'<g transform="translate(0 2)">{_quyon_yuz(0.42)}</g>', f'<g transform="translate(0 3)">{_qush(0.5)}</g>', oraliq=26), eni=58)
    p1 = pufak(126, 40, 92, 50, dum=(-36, 48), ich=soru, style=s.mayin((2, 20), kalit=False))
    p2 = pufak(246, 38, 96, 50, dum=(-4, 48), ich=javob, style=s.mayin((19, 99)))
    orqa, old = _ikki_qatlam(s, bola, 'ch', ((8, 22), (RA - 4, RB + 4)), ich=bqalam)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + bola.qol_svg('ong') + orqa
                 + _hk_taxta() + nom + rasm + oqalam + ona.qol_svg('ong') + old + p1 + p2
                 + chaqna(s, [(x + 18, y + 26, 0.6), (x + 88, y + 34, 0.6)], 88, 98))


# ---------------- a_tajriba: Uydagi tajribalar (choʻkadimi yoki suzadimi?) ----------------
# Shaffof togʻora stolda (yon tomondan): suv ostidagi narsa suv rangiga kiradi. Ona doim yonida (xavfsizlik).
# Faqat koʻrinadigan natija: olma suzadi, tosh choʻkadi. Sababi chizilmaydi (oʻylash bolaga qoldiriladi).

TJ_OX, TJ_BX = 50, 250
TJ_X, TJ_R, TJ_W, TJ_B = 128, 202, 214, QC_STOL - 2      # togʻora: markaz x, ogʻzi, suv yuzasi, tubi
TJ_WT, TJ_WB = 50, 42                                    # togʻora yarim eni: ogʻzida, tubida


def _tj_yarim(y):
    return TJ_WT - (TJ_WT - TJ_WB) * (y - TJ_R) / (TJ_B - TJ_R)


def _togora():
    """Qaytaradi: (orqa, yuza, old). Tartib: orqa, yuza, suvdagi narsalar, old."""
    x, R, W, B = TJ_X, TJ_R, TJ_W, TJ_B
    wt, wb, ww = TJ_WT, TJ_WB, _tj_yarim(TJ_W)
    orqa = (f'<path d="M{x - wt} {R} L{x - wb} {B} H{x + wb} L{x + wt} {R} Z" fill="{AQL_FON}" opacity="0.55"/>'
            f'<path d="M{x - wt} {R} A{wt} 7 0 0 1 {x + wt} {R}" fill="none" stroke="{SIYOH}" stroke-width="2"/>')
    yuza = f'<ellipse cx="{x}" cy="{W}" rx="{ww:.1f}" ry="5.5" fill="{AQL_FON}" stroke="{KUBIK}" stroke-width="1.6"/>'
    old = (f'<path d="M{x - ww:.1f} {W} L{x - wb} {B} H{x + wb} L{x + ww:.1f} {W} A{ww:.1f} 5.5 0 0 1 {x - ww:.1f} {W} Z" fill="{AQL}" fill-opacity="0.5"/>'
           f'<path d="M{x + ww:.1f} {W} A{ww:.1f} 5.5 0 0 1 {x - ww:.1f} {W}" fill="none" stroke="{KUBIK}" stroke-width="1.6"/>'
           f'<path d="M{x - wt} {R} L{x - wb} {B} H{x + wb} L{x + wt} {R}" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linejoin="round"/>'
           f'<path d="M{x + wt} {R} A{wt} 7 0 0 1 {x - wt} {R}" fill="none" stroke="{SIYOH}" stroke-width="2.6"/>'
           f'<path d="M{x - wt + 7} {R + 12} L{x - wb + 5} {B - 8}" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>')
    return orqa, yuza, old


def _tosh(k=1.0):
    """Tosh: (0, 0) — markazi, tubi y≈+6·k."""
    return (f'<g transform="scale({k})"><path d="M-10 2 Q-11 -5 -3.5 -6.5 Q5 -8.5 9.5 -2.5 Q12 4 4.5 5.8 Q-6 7.5 -10 2 Z" fill="{KULRANG}" '
            f'stroke="{SIYOH}" stroke-width="{2 / k:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-5 -3 Q-1 -5 3 -4" fill="none" stroke="{OQ}" stroke-width="{1.6 / k:.2f}" stroke-linecap="round" opacity="0.6"/></g>')


def _tj_olma(r=10):
    """Olma (0, 0) — markazi atrofida."""
    return _olma(0, r, r=r)


def _suv_quti(ich='', uzra='', k=1.0):
    """Pufak/jadval uchun: suvli kichik idish. ich — suvdagi narsa (suv rangiga kiradi), uzra — ustidan."""
    tolqin = 'M-15 -1 Q-11.25 -3.6 -7.5 -1 T0 -1 T7.5 -1 T15 -1'
    return (f'<g transform="scale({k})"><rect x="-16" y="-15" width="32" height="29" rx="4" fill="{OQ}"/>{ich}'
            f'<path d="{tolqin} V10 Q15 13 12 13 H-12 Q-15 13 -15 10 Z" fill="{AQL}" fill-opacity="0.55"/>'
            f'<path d="{tolqin}" fill="none" stroke="{KUBIK}" stroke-width="1.6"/>{uzra}'
            f'<rect x="-16" y="-15" width="32" height="29" rx="4" fill="none" stroke="{SIYOH}" stroke-width="1.8"/></g>')


def _narsa_kichik(tur):
    if tur == 'olma':
        return f'<g transform="scale(0.55)">{_tj_olma()}</g>'
    if tur == 'tosh':
        return _tosh(0.62)
    return f'<circle r="5" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.6"/>'


def _suzadi(tur='olma', k=1.0):
    """«Suzadi»: narsa suv yuzasida (yarmi suvda)."""
    return _suv_quti(f'<g transform="translate(0 -1)">{_narsa_kichik(tur)}</g>', k=k)


def _chokadi(tur='olma', k=1.0):
    """«Choʻkadi»: narsa tubida, ustida pastga strelka."""
    strelka = (f'<path d="M9 -12 V-1" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
               f'<path d="M5.5 -4.5 L9 -1 L12.5 -4.5" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    return _suv_quti(f'<g transform="translate(-3 8)">{_narsa_kichik(tur)}</g>', uzra=strelka, k=k)


def _kaft_nuqta(odam, yon, t):
    """Qoʻl yoʻlidagi kadr (t) da kaft qayerda (sahnada)."""
    kalit, yol = odam._kaft[yon]
    return odam.sahnaga(*yol[t])


def _tolqin_halqa(s, x, t, keng=22):
    """Suvga tushganda suv yuzasida tarqaladigan halqa."""
    k = {0: 'transform:scale(0.2);opacity:0', t: 'transform:scale(0.2);opacity:0', t + 1: 'transform:scale(0.3);opacity:1',
         t + 9: 'transform:scale(1);opacity:0', 100: 'transform:scale(1);opacity:0'}
    return (f'<ellipse cx="{x}" cy="{TJ_W}" rx="{keng}" ry="{keng * 0.24:.1f}" fill="none" stroke="{KUBIK}" stroke-width="2" '
            f'{s.harakat("transform:scale(1);opacity:0", k, ease="ease-out")}/>')


@sahna('a_tajriba', 1)
def a_tajriba_1():
    """Avval taxmin (yaqin kadr): stolda suvli shaffof togʻora. Ona olmani togʻora ustida koʻtarib soʻraydi —
    pufakda: suzadimi (olma suv yuzasida), soʻroq, choʻkadimi (olma tubida). Bola qoʻlini iyagiga qoʻyib oʻylaydi
    va taxminini aytadi — pufagida «choʻkadi». Ona tinglab bosh irgʻaydi; hali sinamagan."""
    s = Sahna(12)
    ona, bola = _qc_odamlar(s, BX=TJ_BX, OX=TJ_OX)
    orqa, yuza, old = _togora()
    tepa = (TJ_X - 8, 164)
    _qol_yoli(ona, 'ong', tepa, {0: (TJ_X - 14, 182), 6: tepa, 100: tepa}, tomon='past')
    olma = ona.kaftda('ong', f'<g transform="translate(0 -12)">{_tj_olma()}</g>')
    ona.qara(8, -2, yol={0: (6, -4), 22: (6, -4), 26: (10, -1), 100: (10, -1)}).kul(0, 99).gapir(4, 20, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 72: 0, 74.5: 5, 77: 0, 79.5: 5, 82: 0, 100: 0})
    bola.qara(-8, -3, yol={0: (-8, -3), 26: (-8, -3), 29: (-4, -9), 50: (-4, -9), 53: (-8, -3), 100: (-8, -3)})
    bola.kul(0, 4, 72, 99, kalit=True).qis(12, 62).gapir(56, 68, qadam=4, kalit=False)
    bola.qatlam('qosh_baland', (6, 22), kalit=False)
    bstol = _koz_ostida(bola, 'ch', (TJ_BX - 34, 250))
    bola.qol('ch', bstol, {0: bstol, 23: bstol, 27: (-5, -101), 49: (-5, -101), 53: bstol, 100: bstol})
    bola.qol('ong', _koz_ostida(bola, 'ong', (TJ_BX + 40, 250)))
    soru = _gap(_suzadi(k=1.12), _sorov_belgi(0, 0, 0.9, KUBIK), _chokadi(k=1.12), oraliq=44)
    p1 = pufak(138, 40, 136, 56, dum=(-46, 48), ich=soru, style=s.mayin((2, 99)))
    p2 = pufak(266, 40, 72, 56, dum=(-12, 48), ich=_chokadi(k=1.12), style=s.mayin((54, 99)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz() + _qc_stol() + orqa + yuza + old + ona.qol_svg('ong') + olma
                 + p1 + p2 + kutish(s, 300, 100, 28, 50))


TJ_J = (116, 56, 72, 74)                                  # devordagi jadval: x, y, eni, boʻyi
TJ_JX = (TJ_J[0] + TJ_J[2] * 0.25, TJ_J[0] + TJ_J[2] * 0.75)  # ustunlar oʻrtasi: suzadi, choʻkadi
TJ_LIK = (210, QC_STOL)                                   # likopcha (olma va tosh shu yerda turadi)


def _jadval(ich=''):
    """Devorga yopishtirilgan ikki ustunli jadval: ustunlar boshida «suzadi» va «choʻkadi» belgilari."""
    x, y, w, h = TJ_J
    lenta = ''.join(f'<rect x="{lx - 9}" y="{y - 5}" width="18" height="9" rx="1.5" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.4" '
                    f'transform="rotate({r} {lx} {y})"/>' for lx, r in ((x + 6, -20), (x + w - 6, 20)))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M{x + w / 2} {y + 4} V{y + h - 4} M{x + 4} {y + 26} H{x + w - 4}" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<g transform="translate({TJ_JX[0]} {y + 13})">{_suzadi("narsa", k=0.62)}</g>'
            f'<g transform="translate({TJ_JX[1]} {y + 13})">{_chokadi("narsa", k=0.62)}</g>' + ich + lenta)


def _jadval_chizgi(tur):
    """Jadvalga chiziladigan natija: olma (chap ustun) yoki tosh (oʻng ustun)."""
    x, y, w, h = TJ_J
    if tur == 'olma':
        cx, cy = TJ_JX[0], y + 50
        return [(_doira_nuqtalar(cx, cy, 8, n=10), True), (_tor([(cx, cy - 8), (cx + 2, cy - 13)]), False)]
    cx, cy = TJ_JX[1], y + 51
    return [([(cx - 10, cy + 2), (cx - 9, cy - 4), (cx - 3, cy - 7), (cx + 5, cy - 6), (cx + 10, cy - 1), (cx + 8, cy + 4), (cx, cy + 6)], True)]


def _likopcha(x, y):
    return (f'<path d="M{x - 15} {y - 3} Q{x} {y + 4} {x + 15} {y - 3} L{x + 11} {y + 1} H{x - 11} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<ellipse cx="{x}" cy="{y - 4}" rx="19" ry="4.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>')


@sahna('a_tajriba', 2)
def a_tajriba_2():
    """Sinab koʻrish (yaqin kadr): bola likopchadan olmani olib, suvga qoʻyib yuboradi — olma tebranib suv yuzasida
    qoladi; ona devordagi jadvalning «suzadi» ustuniga olma chizadi. Keyin bola toshni tashlaydi — tosh tubiga
    choʻkadi; ona «choʻkadi» ustuniga tosh chizadi. Ona butun vaqt yonida."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=TJ_BX, OX=TJ_OX)
    orqa, yuza, old = _togora()
    lx, ly = TJ_LIK
    OLMA0, TOSH0 = (lx - 7, ly - 13), (lx + 9, ly - 10)       # likopchadagi joyi (markazi)
    TA, TT = 18, 62                                            # olma / tosh qoʻyib yuboriladi
    UO, UT = (158, 186), (141, 186)                            # suv ustidagi kaft
    ofs = (-1, 7)                                              # kaftdan narsa markazigacha
    k_ = lambda p: (p[0] - ofs[0], p[1] - ofs[1])              # narsa markazi -> kaft
    dam = (TJ_BX - 22, 250)
    yol = {0: dam, 3: dam, 8: k_(OLMA0), 10: k_(OLMA0), 15: UO, TA: UO, TA + 5: dam, 46: dam, 51: k_(TOSH0), 53: k_(TOSH0), 59: UT, TT: UT,
           TT + 5: dam, 100: dam}
    _qol_yoli(bola, 'ch', dam, yol, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (TJ_BX + 40, 250)))
    W = TJ_W
    olma_yol = {0: OLMA0, 10: OLMA0, 15: (UO[0] + ofs[0], UO[1] + ofs[1]), TA: (UO[0] + ofs[0], UO[1] + ofs[1]),
                TA + 4: (UO[0], W + 7), TA + 7: (UO[0], W - 3), TA + 10: (UO[0], W + 3), TA + 13: (UO[0], W), 100: (UO[0], W)}
    tosh_yol = {0: TOSH0, 53: TOSH0, 59: (UT[0] + ofs[0], UT[1] + ofs[1]), TT: (UT[0] + ofs[0], UT[1] + ofs[1]),
                TT + 3: (UT[0], W + 2), TT + 12: (UT[0] - 2, TJ_B - 6), 100: (UT[0] - 2, TJ_B - 6)}
    olma = f'<g {s.yur((UO[0], W), olma_yol)}>{_tj_olma()}</g>'
    tosh = f'<g {s.yur((UT[0] - 2, TJ_B - 6), tosh_yol)}>{_tosh(1.0)}</g>'
    # ona: jadvalga belgilaydi
    A1, B1, A2, B2 = 30, 42, 74, 86
    r1, v1 = _chizgi_seriya(s, _jadval_chizgi('olma'), A1, B1, rang=ANOR, eni=2.4)
    r2, v2 = _chizgi_seriya(s, _jadval_chizgi('tosh'), A2, B2, rang=KULRANG, eni=2.4)
    PK = 1.3
    ouch = (12 * PK, -7 * PK)
    odam_ = (TJ_X - 76, 250)
    oy = {0: odam_, A1 - 7: odam_, **_qalam_kaft(v1, ouch), B1 + 6: odam_, A2 - 7: odam_, **_qalam_kaft(v2, ouch), B2 + 6: odam_, 100: odam_}
    _qol_yoli(ona, 'ong', odam_, {round(t_, 2): p for t_, p in sorted(oy.items())}, tomon='past')
    qalam = ona.kaftda('ong', f'<g transform="scale({PK})">{_mum(KUBIK, uch=(12, -7))}</g>')
    # nigohlar
    jad = (-6, -8)
    ona.qara(8, 2, yol={0: (9, 3), 20: (9, 6), A1 - 6: (4, -9), B1 + 2: (4, -9), B1 + 6: (9, 4), A2 - 6: (4, -9), B2 + 2: (4, -9), B2 + 5: (9, 3), 100: (9, 3)})
    ona.kul(0, 99).gapir(TA + 6, TA + 14, qadam=4, kalit=False).gapir(TT + 6, TT + 14, qadam=4, kalit=False)
    bola.qara(-8, 4, yol={0: (-4, 8), 12: (-8, 2), TA + 14: (-8, 5), A1: jad, B1 + 2: jad, B1 + 5: (-4, 8), 54: (-8, 2), TT + 14: (-8, 6),
                          A2: jad, B2 + 2: jad, B2 + 5: (-8, 4), 100: (-8, 4)})
    bola.qatlam('ogiz_o', (TA + 3, TA + 12), (TT + 4, TT + 14), kalit=False).qatlam('qosh_baland', (TA + 2, TA + 14), (TT + 3, TT + 15), kalit=False)
    bola.kul(0, 4, 90, 99, kalit=True).qis(30, 70)
    nat = _jadval(r1 + r2)
    return s.svg(nat + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qc_stol() + orqa + yuza + olma + tosh + old
                 + _tolqin_halqa(s, UO[0], TA + 3) + _tolqin_halqa(s, UT[0], TT + 2)
                 + _likopcha(lx, ly - 1) + ona.qol_svg('ong') + qalam + bola.qol_svg('ch')
                 + chaqna(s, [(TJ_J[0] - 6, TJ_J[1] + 20, 0.6), (TJ_J[0] + TJ_J[2] + 6, TJ_J[1] + 40, 0.6)], 88, 99))


def _chiroq(k=1.0):
    """Gʻoya belgisi: yonayotgan chiroq (shakl). (0, 0) — markazi."""
    nur = ''.join(f'<path d="M{13 * math.cos(math.radians(a)):.1f} {-3 + 13 * math.sin(math.radians(a)):.1f} '
                  f'L{18 * math.cos(math.radians(a)):.1f} {-3 + 18 * math.sin(math.radians(a)):.1f}" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
                  for a in (-160, -125, -90, -55, -20))
    return (f'<g transform="scale({k})">{nur}<path d="M-4.5 6 Q-9 1 -9 -4 A9 9 0 1 1 9 -4 Q9 1 4.5 6 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="-4.5" y="6" width="9" height="6" rx="1.5" fill="{KULRANG_OCH}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-2.5 -2 L0 1 L2.5 -2" fill="none" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></g>')


@sahna('a_tajriba', 3)
def a_tajriba_3():
    """Nega shunday boʻldi — birga oʻylash (yaqin kadr): togʻorada olma suv yuzasida, tosh tubida; devordagi jadval
    toʻldirilgan. Ona soʻraydi — pufakda suzgan olma, choʻkkan tosh va soʻroq. Ikkalasi oʻylaydi (qoʻl iyakda,
    uch nuqta). Bolada gʻoya chiqadi (pufakda chiroq), aytib beradi; ona tinglab bosh irgʻaydi, keyin oʻzi
    ham qoʻshadi. Sabab chizilmaydi — oʻylash ularniki."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=TJ_BX, OX=TJ_OX)
    orqa, yuza, old = _togora()
    olma = f'<g transform="translate(158 {TJ_W})">{_tj_olma()}</g>'
    tosh = f'<g transform="translate(139 {TJ_B - 6})">{_tosh(1.0)}</g>'
    jad = _jadval(''.join(_chizish(s, p, 0, 0.5, rang=r_, eni=2.4, yopiq=y)[0]
                          for tur, r_ in (('olma', ANOR), ('tosh', KULRANG)) for p, y in _jadval_chizgi(tur)))
    # ona: qoʻli iyagida oʻylaydi (22..50), keyin stolda
    mx, my = ona.yuz_sahnada('ogiz')
    ostol = (TJ_X - 76, 250)
    iyak = (mx + 14, my + 26)
    _qol_yoli(ona, 'ong', ostol, {0: ostol, 20: ostol, 25: iyak, 50: iyak, 55: ostol, 100: ostol}, tomon='past')
    ona.qara(8, 3, yol={0: (9, 3), 20: (9, 3), 24: (5, -8), 50: (5, -8), 54: (10, -2), 100: (10, -2)})
    ona.kul(0, 20, 56, 99).gapir(3, 16, qadam=4, kalit=False).gapir(84, 94, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 24: 0, 28: -6, 48: -6, 52: 0, 72: 0, 74.5: 5, 77: 0, 79.5: 5, 82: 0, 100: 0})
    # bola: oʻylaydi, gʻoya, aytadi
    bstol = _koz_ostida(bola, 'ch', (TJ_BX - 22, 250))
    bola.qol('ch', bstol, {0: bstol, 21: bstol, 25: (-5, -101), 49: (-5, -101), 53: bstol, 100: bstol})
    bola.qol('ong', _koz_ostida(bola, 'ong', (TJ_BX + 40, 250)))
    bola.qara(-8, 2, yol={0: (-8, 4), 20: (-8, 4), 24: (-3, -9), 50: (-3, -9), 54: (-8, 2), 100: (-8, 2)})
    bola.kul(0, 4, 54, 99, kalit=True).qis(12, 36).gapir(58, 72, qadam=4, kalit=False)
    bola.qatlam('qosh_baland', (50, 62), kalit=False)
    soru = _gap(_suzadi('olma'), _chokadi('tosh'), _sorov_belgi(0, 0, 0.85, KUBIK), oraliq=34)
    p1 = pufak(62, 25, 108, 42, dum=(26, 38), ich=soru, style=s.mayin((2, 99)))
    p2 = pufak(262, 40, 62, 54, dum=(-10, 48), ich=_chiroq(1.0), style=s.mayin((52, 99)))
    return s.svg(jad + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _qc_stol() + orqa + yuza + olma + tosh + old
                 + ona.qol_svg('ong') + p1 + p2 + kutish(s, 300, 100, 26, 48) + kutish(s, 100, 84, 28, 50)
                 + f'<g transform="translate(262 40)"><g {s.pop(52, 70, kalit=False)}><circle r="20" fill="{QUYOSH_OCH}" opacity="0.8"/></g></g>'
                 + yurak(200, 150, 0.9, s.suz(88, 99, dy=-14, kalit=False)))


# ---------------- q_kutish: Kutishni oʻrganish ----------------
# Qum soat: qum yuqoridan pastga oqadi (a..b). Tugagach — kutilgan narsa beriladi.

def _qum_soat(s, x, y, h, a, b, kalit=0.5, aylan=None, style=''):
    """Qum soat: (x, y) — pastki oʻrta nuqta, boʻyi h. a..b oraligʻida qum oqadi; kalit — kalit pozada oqqan ulush.
    aylan=(t0, t1): shu oraliqda 180° aylantiriladi (avval tugagan qum tepaga oʻtadi)."""
    k = h / 82
    f = lambda q: T(f'scaleY({max(q, 0.001):.3f})')
    tepa = s.harakat(f(1 - kalit), {0: f(1), a: f(1), b: f(0), 100: f(0)}, ease='linear', nuqta=(50, 45))
    past = s.harakat(f(kalit), {0: f(0), a: f(0), b: f(1), 100: f(1)}, ease='linear', nuqta=(50, 82))
    oqim = s.korin((a, b), kalit=0 < kalit < 1)
    ich = (f'<path d="M30 16 H70 C70 36 55 42 55 50 C55 58 70 64 70 84 H30 C30 64 45 58 45 50 C45 42 30 36 30 16 Z" fill="{OQ}"/>'
           f'<path d="M37 30 H63 C60 37 55 41 50 45 C45 41 40 37 37 30 Z" fill="{QUYOSH}" {tepa}/>'
           f'<path d="M35 82 C37 72 44 67 50 67 C56 67 63 72 65 82 Z" fill="{QUYOSH}" {past}/>'
           f'<path d="M50 45 V80" stroke="{QUYOSH}" stroke-width="2.4" stroke-dasharray="3 2" {oqim}/>'
           f'<path d="M30 16 H70 C70 36 55 42 55 50 C55 58 70 64 70 84 H30 C30 64 45 58 45 50 C45 42 30 36 30 16 Z" fill="none" stroke="{SIYOH}" '
           f'stroke-width="{2.4 / k * 0.5:.2f}" stroke-linejoin="round"/>'
           f'<path d="M36 22 C36 32 42 38 46 42" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.8"/>'
           + ''.join(f'<rect x="24" y="{yy}" width="52" height="9" rx="4.5" fill="{TANA}" stroke="{SIYOH}" stroke-width="{2.4 / k * 0.5:.2f}"/>' for yy in (9, 82)))
    if aylan:
        t0, t1 = aylan
        r = lambda d: T(f'rotate({d}deg)')
        ich = f'<g {s.harakat(r(0), {0: r(180), t0: r(180), t1: r(360), 100: r(360)}, nuqta=(50, 50))}>{ich}</g>'
    return f'<g transform="translate({x - 50 * k:.1f} {y - 91 * k:.1f}) scale({k:.3f})"><g {style}>{ich}</g></g>'


def _qum_belgi(k=1.0):
    """Pufak uchun: qum soat (tepasi toʻla)."""
    return narsa('qum-soat', 0, 0, 36 * k)


QK_OX, QK_BX = 56, 236
QK_QS = (146, QC_STOL)                                   # qum soat (stolda)
QK_M = (96, QC_STOL)                                     # mashinacha (ona tomonda)


def _mashinacha(k=1.0):
    """Oʻyinchoq mashina: (0, 0) — gʻildiraklar tagi."""
    return narsa('mashina', 0, 0, 44 * k, markaz=(50, 81))


@sahna('q_kutish', 1)
def q_kutish_1():
    """Kichik narsani kutish (yaqin kadr): bola oʻyinchoq mashinaga qoʻl choʻzadi. Ona: «Qum soat tugaguncha kutamiz,
    keyin olasan» (pufakda qum soat → mashina) va qum soatni agʻdaradi. Qum oqadi, bola qarab kutadi. Qum tugagach,
    ona mashinani uzatadi — bola xursand."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=QK_BX, OX=QK_OX)
    A, B = 20, 78                                          # qum oqadi
    qx, qy = QK_QS
    mx, my = QK_M
    MO, MB = (178, 222), (196, 222)                        # uzatish: ona kafti, bola kafti
    eo = lambda v: _koz_ostida(ona, 'ong', v)
    eb = lambda v: _koz_ostida(bola, 'ch', v)
    ostol = eo((mx - 30, 250))
    ushla = eo((qx - 14, qy - 36))
    yo = {0: ostol, 6: ostol, 11: ushla, 18: ushla, 23: ostol, 80: ostol, 84: eo((mx + 2, my - 12)), 87: eo((mx + 2, my - 12)),
          92: eo(MO), 95: eo(MO), 99: ostol, 100: ostol}
    ona.qol('ong', ostol, yo, tomon='past')
    bstol = eb((QK_BX - 30, 250))
    yb = {0: bstol, 2: bstol, 6: eb((150, 232)), 10: eb((150, 232)), 14: bstol, 88: bstol, 92: eb(MB), 95: eb(MB), 99: eb((QK_BX - 22, 236)),
          100: eb((QK_BX - 22, 236))}
    bola.qol('ch', bstol, yb, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (QK_BX + 40, 250)))
    # mashina: stolda -> ona kaftida -> bola kaftida
    mash = lambda o, k_=False: f'<g {s.korin(*o, kalit=k_)}>{_mashinacha(0.9)}</g>'
    ona_ich = ona.kaftda('ong', mash(((86, 94),)), siljish=(0, 4))
    bola_ich = bola.kaftda('ch', mash(((94, 99.9),)), siljish=(0, 4))
    stolda = f'<g transform="translate({mx} {my})">{mash(((0, 86),), True)}</g>'
    o_orqa, o_old = _ikki_qatlam(s, ona, 'ong', ((8, 21), (82, 97)), ona_ich)
    b_orqa, b_old = _ikki_qatlam(s, bola, 'ch', ((3, 13), (90, 99.9)), bola_ich)
    ona.qara(8, 4, yol={0: (10, 2), 24: (10, 2), 28: (8, 6), 100: (8, 6)}).kul(0, 99).gapir(4, 18, qadam=4, kalit=False).gapir(90, 96, qadam=3, kalit=False)
    bola.qara(-8, 5, yol={0: (-8, 3), 4: (-10, 6), 14: (-10, 6), 18: (-6, 6), 100: (-6, 6)})
    bola.kul(0, 4, 92, 99).qatlam('qosh_baland', (2, 14), kalit=False).qis(30, 54, 72)
    bola.bosh(0, {0: 0, 30: 0, 38: -4, 46: 0, 54: 4, 62: 0, 100: 0})
    gap = _gap(_qum_belgi(), _strelka('M-7 0 H5', (7, 0), 0), _mashinacha(0.8), oraliq=34)
    p1 = pufak(150, 44, 124, 60, dum=(-62, 48), ich=gap, style=s.mayin((2, 99)))
    qum = _qum_soat(s, qx, qy, 58, A, B, kalit=0.45, aylan=(11, 18))
    return s.svg(ona.chiz(qolsiz=('ong',)) + o_orqa + bola.chiz(qolsiz=('ch',)) + b_orqa + _qc_stol() + qum + stolda
                 + o_old + b_old + p1 + kutish(s, 296, 100, 36, 70)
                 + chaqna(s, [(QK_BX - 50, 200, 0.6), (QK_BX + 40, 180, 0.6)], 90, 99))


QK_KUB = [(312, QC_STOL), (291, QC_STOL), (301.5, QC_STOL - 20)]   # stoldagi kubiklar (pastki oʻrta)
QK_MINORA = 210                                                 # minora shu yerda quriladi


@sahna('q_kutish', 2)
def q_kutish_2():
    """Kutishda yordam beradigan usullar (yaqin kadr): qum oqib turibdi, mashina hali ona tomonda. Ona usullarni
    aytadi — pufakda nota va kubik. Avval birga qoʻshiq aytishadi (notalar uchadi, ikkalasi chayqaladi), keyin bola
    boshqa ish qiladi: kubiklardan minora quradi. Qum tugaydi — bola jilmayadi."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=QK_BX, OX=QK_OX)
    qx, qy = QK_QS
    mx, my = QK_M
    eb = lambda v: _koz_ostida(bola, 'ong', v)
    KO = 20                                                    # kubik oʻlchami
    bstol = (QK_BX + 24, 250)
    vaqt = [(52, 60), (64, 72), (76, 84)]                      # (olish, qoʻyish)
    yb = {0: eb(bstol), 50: eb(bstol)}
    ofs = (0, 12)                                              # kaftdan kubik tagigacha
    for (t0, t1), (kx, ky), j in zip(vaqt, QK_KUB, range(3)):
        ol = (kx - ofs[0], ky - ofs[1])
        qoy = (QK_MINORA - ofs[0], QC_STOL - j * KO - ofs[1])
        yb.update({t0 - 2: eb((ol[0], ol[1] - 6)), t0: eb(ol), t0 + 1.5: eb(ol), t1 - 2: eb((qoy[0], qoy[1] - 8)), t1: eb(qoy), t1 + 1.5: eb(qoy)})
    yb.update({90: eb(bstol), 100: eb(bstol)})
    bola.qol('ong', eb(bstol), yb, tomon='past')
    ona.qol('ong', _koz_ostida(ona, 'ong', (mx - 30, 250)))
    ranglar = (TOPCHA, KUBIK, YURAKCHA)
    kub = lambda r, o, k_: f'<g {s.korin(*o, kalit=k_)}>{kubik(0, 0, KO, rang=r, shakl="")}</g>'
    stolda, qolda, minora = '', '', ''
    for (t0, t1), (kx, ky), j, r in zip(vaqt, QK_KUB, range(3), ranglar):
        stolda += f'<g transform="translate({kx} {ky})">{kub(r, ((0, t0),), j > 1)}</g>'
        qolda += bola.kaftda('ong', kub(r, ((t0, t1),), False), siljish=(0, ofs[1]))
        minora += f'<g transform="translate({QK_MINORA} {QC_STOL - j * KO})">{kub(r, ((t1, 99.9),), j < 2)}</g>'
    # qoʻshiq: 12..46
    sw = lambda a, b, d: {0: 0, a: 0, **{a + (b - a) * i / 6: (d if i % 2 else -d) for i in range(1, 6)}, b: 0, 100: 0}
    ona.kul(0, 99).gapir(3, 10, qadam=3, kalit=False).gapir(14, 46, qadam=5, kalit=False).qara(9, 2, yol={0: (10, 0), 48: (10, 0), 52: (9, 6), 100: (9, 6)})
    ona.bosh(0, sw(14, 46, 5))
    bola.bosh(0, sw(14, 46, -5))
    bola.gapir(14, 46, qadam=5, kalit=False).kul(14, 46, 92, 99).qara(-6, 6, yol={0: (-8, 2), 12: (-8, 2), 48: (-6, 3), 52: (2, 9), 90: (2, 9),
                                                                                   93: (-10, 6), 100: (-10, 6)})
    notalar = ''.join(nota(x, y, 0.9, s.suz(t, t + 14, dy=-22, kalit=False), juft=j)
                      for x, y, t, j in ((112, 120, 14, False), (196, 112, 20, True), (120, 112, 28, True), (204, 118, 34, False)))
    gap = _gap(f'<g transform="translate(0 2)"><g {s.pop(3, 99)}>{nota(0, 0, 1.3)}</g></g>',
               f'<g transform="translate(0 10)"><g {s.pop(8, 99)}>{kubik(0, 0, 20, rang=KUBIK, shakl="")}</g></g>', oraliq=36)
    p1 = pufak(140, 44, 88, 54, dum=(-52, 48), ich=gap, style=s.mayin((1, 99)))
    qum = _qum_soat(s, qx, qy, 58, 2, 94, kalit=0.6)
    b_orqa, b_old = _ikki_qatlam(s, bola, 'ong', ((49, 91),), qolda, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + ona.qol_svg('ong') + bola.chiz(qolsiz=('ong',)) + b_orqa + _qc_stol() + qum
                 + f'<g transform="translate({mx} {my})">{_mashinacha(0.9)}</g>' + stolda + minora + b_old + p1 + notalar
                 + chaqna(s, [(QK_MINORA + 18, 196, 0.6), (qx + 24, 196, 0.6)], 88, 100))


@sahna('q_kutish', 3)
def q_kutish_3():
    """Kutish vaqtini asta uzaytirish va maqtash (yaqin kadr): stolda kichik qum soat (oldingi safar — tugagan).
    Ona endi kattaroq qum soatni agʻdaradi (pufakda kichik → katta). Qum uzoqroq oqadi; bola xotirjam kutadi —
    ohista xirgoyi qiladi. Qum tugagach, ona chapak chalib maqtaydi (pufakda yulduz va yurak), bola gʻururlanadi."""
    s = Sahna(16)
    ona, bola = _qc_odamlar(s, BX=QK_BX, OX=QK_OX)
    KX, QX = 118, 160                                       # kichik va katta qum soat
    A, B = 18, 80
    eo = lambda v: _koz_ostida(ona, 'ong', v)
    ushla = eo((QX - 16, QC_STOL - 44))
    _chapaklar(ona, ((84, 96, 3),), y=-80, keng=15, kalit='dam', ust={'ong': {4: 'dam', 9: ushla, 16: ushla, 21: 'dam'}})
    bola.qol('ch', _koz_ostida(bola, 'ch', (QK_BX - 28, 250))).qol('ong', _koz_ostida(bola, 'ong', (QK_BX + 40, 250)))
    ona.qara(8, 4, yol={0: (10, 0), 22: (10, 0), 26: (8, 6), 80: (8, 6), 84: (12, 2), 100: (12, 2)})
    ona.kul(0, 99).gapir(2, 14, qadam=4, kalit=False).gapir(84, 96, qadam=4, kalit=False)
    bola.qara(-8, 5, yol={0: (-9, 0), 22: (-9, 0), 26: (-8, 6), 82: (-8, 6), 86: (-8, 0), 100: (-8, 0)})
    bola.kul(0, 4, 84, 99, kalit=True).qis(34, 58).gapir(36, 44, qadam=6, kalit=False).gapir(56, 64, qadam=6, kalit=False)
    bola.bosh(0, {0: 0, 84: 0, 88: -5, 92: 0, 96: -5, 100: 0})
    kichik = _qum_soat(s, KX, QC_STOL, 36, 0, 0.2, kalit=1)
    katta = _qum_soat(s, QX, QC_STOL, 64, A, B, kalit=0.5, aylan=(9, 16))
    gap1 = _gap(_qum_belgi(0.7), _strelka('M-7 0 H5', (7, 0), 0), _qum_belgi(1.1), oraliq=30)
    p1 = pufak(150, 44, 104, 62, dum=(-62, 48), ich=gap1, style=s.mayin((1, 34)))
    gap2 = _gap(_yulduz(1.0), yurak(0, 0, 1.2), oraliq=34)
    p2 = pufak(150, 44, 88, 52, dum=(-62, 48), ich=gap2, style=s.mayin((84, 99), kalit=False))
    yulduz = f'<g transform="translate({QK_BX} 66)"><g {s.pop(86, 99)}>{_yulduz(1.3)}</g></g>'
    notalar = ''.join(nota(x, y, 0.8, s.suz(t, t + 14, dy=-18, kalit=False)) for x, y, t in ((302, 132, 36), (306, 126, 56)))
    return s.svg(ona.chiz() + bola.chiz() + _qc_stol() + kichik + katta + p1 + p2 + yulduz + notalar
                 + kutish(s, 298, 100, 64, 80)
                 + chaqna(s, [(QK_BX - 46, 118, 0.7), (QK_BX + 46, 110, 0.7)], 86, 100))


# ---------------- j_kozbog: Koʻz bogʻlash ----------------
# Koʻzi bogʻlangan bola (roʻmol — qizil tasma, bosh bilan birga). Qolganlar chapak chalib chaqiradi.

def _koz_boglam(odam, rang=ANOR):
    """Koʻz bogʻlami (bosh koordinatasida): koʻzlar ustidan tasma, chap yonida tugun va ikki uchi."""
    cx, cy, rx, ry = odam.BOSH
    y = odam.YUZ[1]
    w = rx + 1.6
    sw = KONTUR / odam.sk * 0.85
    return (f'<path d="M{-w} {y - 6.5} Q0 {y - 10.5} {w} {y - 6.5} L{w} {y + 5.5} Q0 {y + 1.5} {-w} {y + 5.5} Z" fill="{rang}" stroke="{SIYOH}" '
            f'stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M{-w - 1} {y + 1} Q{-w - 9} {y + 6} {-w - 8} {y + 15} L{-w - 4} {y + 13} Q{-w - 4} {y + 6} {-w + 1} {y + 3} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M{-w - 1} {y} Q{-w - 12} {y - 1} {-w - 14} {y + 8} L{-w - 10} {y + 9} Q{-w - 9} {y + 3} {-w + 1} {y + 2} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<circle cx="{-w}" cy="{y}" r="3.6" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>')


def _ovoz(s, x, y, yon, vaqtlar, kalit=False):
    """Chapak ovozi: har chapakda uchta yoy yon tomonga (yon: -1 chapga, 1 oʻngga) taraladi."""
    nat = ''
    for i, t in enumerate(vaqtlar):
        for j in range(3):
            r = 7 + j * 6
            d = f'M{x + yon * r * 0.5:.1f} {y - r:.1f} Q{x + yon * r * 1.2:.1f} {y} {x + yon * r * 0.5:.1f} {y + r:.1f}'
            k_ = kalit and i == len(vaqtlar) - 1
            nat += (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round" '
                    f'{s.mayin((t + j * 1.2, t + j * 1.2 + 9), kalit=k_, otish=3)}/>')
    return nat


KB_OX, KB_BX, KB_QX = 58, 160, 276


def _kb_qiz(s, x=KB_QX):
    return _ortoq(s, x)


@sahna('j_kozbog', 1)
def j_kozbog_1():
    """Ona bolaning koʻzini roʻmol bilan bogʻlaydi (tasma koʻz ustida, tugun yonida). Soʻng qiz va ona navbat bilan
    chapak chalib chaqiradi — chapakdan ovoz yoylari taraladi; koʻzi bogʻlangan bola boshini ovoz tomonga buradi."""
    s = Sahna(13)
    ona = Ona(s, KB_OX, k=1.0)
    bola = _bola(s, KB_BX)
    qiz = _kb_qiz(s)
    hx, hy = bola.sahnaga(bola.BOSH[0] - bola.BOSH[2] - 2, bola.YUZ[1])        # tugun joyi (bola boshi chap yonida)
    e = lambda v: _koz_ostida(ona, 'ong', v)
    tug = {4: 'dam', 9: e((hx - 4, hy + 2)), 12: e((hx - 2, hy - 2)), 15: e((hx - 4, hy + 3)), 18: e((hx - 2, hy - 1)), 23: 'dam'}
    vq1, vo, vq2 = _chapak_vaqt(30, 42, 3), _chapak_vaqt(50, 62, 3), _chapak_vaqt(72, 84, 3)
    _chapaklar(ona, ((50, 62, 3),), y=-78, keng=20, kalit='dam', ust={'ong': tug})
    _chapaklar(qiz, ((30, 42, 3), (72, 84, 3)), y=-84, keng=15, kalit='birga')
    rom = ona.kaftda('ong', f'<g {s.korin((0, 12), kalit=False)}><rect x="-12" y="-4" width="24" height="8" rx="3" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2"/></g>')
    bola.bosh_ust(_koz_boglam(bola), s.harakat(O(1), {0: O(0), 12: O(0), 13: O(1), 100: O(1)}, ease='linear'))
    bola.bosh(0, {0: 0, 28: 0, 32: 9, 44: 9, 48: 0, 50: -9, 64: -9, 68: 0, 72: 9, 86: 9, 90: 0, 100: 0}).qatlam('ogiz_o', (30, 44), (50, 64), (72, 86), kalit=False)
    bola.kul(0, 99)
    bola.qol('ch', 'dam', {0: 'dam', 24: 'dam', 30: (-34, -62), 92: (-34, -62), 96: 'dam', 100: 'dam'})
    bola.qol('ong', 'dam', {0: 'dam', 24: 'dam', 30: (34, -62), 92: (34, -62), 96: 'dam', 100: 'dam'})
    ona.qara(6, -2).kul(0, 99).gapir(50, 62, qadam=4, kalit=False)
    qiz.qara(-6, 0).kul(0, 99).gapir(30, 42, qadam=4, kalit=False).gapir(72, 84, qadam=4, kalit=False)
    qx, qy = qiz.sahnaga(0, -84)
    ox, oy = ona.sahnaga(0, -78)
    return s.svg(soya(KB_OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(KB_BX, 26) + bola.chiz() + ona.qol_svg('ong') + rom
                 + soya(KB_QX, 26) + qiz.chiz()
                 + _ovoz(s, qx - 26, qy - 4, -1, vq1 + vq2, kalit=True) + _ovoz(s, ox + 28, oy - 4, 1, vo)
                 + _qarsak(s, qiz, vq1 + vq2, y=-84, kalit=True) + _qarsak(s, ona, vo))


def _yurish_bolak(s, bola, bolaklar, kalit_dx=0.0):
    """Bir necha yurish boʻlagi: bolaklar [(a, b, dx, qadam)] — har boʻlakda dx ga yuradi, orada turadi.
    Tashqi guruh uslubini qaytaradi (bola shu guruh ichida chiziladi)."""
    yol, ch, ong, chay = {0: (0, 0)}, {0: T('none')}, {0: T('none')}, {0: 0}
    x0 = 0
    for a, b, dx, qadam in bolaklar:
        d = (b - a) / qadam
        yol[a], ch[a], ong[a], chay[a] = (x0, 0), T('none'), T('none'), 0
        for i in range(qadam):
            t = a + d * i
            oyoq, boshqa = (ch, ong) if i % 2 == 0 else (ong, ch)
            oyoq[t + d * 0.5] = T(f'translate({n(dx / qadam * 0.25)}px,-6px)')
            oyoq[t + d] = boshqa[t + d * 0.5] = boshqa[t + d] = T('none')
            yol[t + d * 0.5] = (x0 + dx * (i + 0.5) / qadam, -2)
            yol[t + d] = (x0 + dx * (i + 1) / qadam, 0)
            chay[t + d * 0.5] = 3 if i % 2 == 0 else -3
            chay[t + d] = 0
        x0 += dx
    ch[100] = ong[100] = T('none')
    yol[100], chay[100] = (x0, 0), 0
    bola.qism('oyoq_ch', s.harakat(T('none'), ch, ease='ease-in-out'))
    bola.qism('oyoq_ong', s.harakat(T('none'), ong, ease='ease-in-out'))
    bola.qism('tana', s.bur(0, chay, nuqta=(0, -30)))
    return s.sur((kalit_dx, 0), yol, ease='linear')


@sahna('j_kozbog', 2)
def j_kozbog_2():
    """Ovozga qarab topish: qiz chapak chalib chaqiradi, koʻzi bogʻlangan bola qoʻllarini oldinga choʻzib, ovoz
    tomonga ehtiyotkor qadamlar bilan yuradi. Har chapakdan keyin yana bir oz yuradi. Oxirida qoʻli qizning
    yelkasiga tegadi — topdi! Ikkalasi kuladi, ona chetda tabassum bilan kuzatadi."""
    s = Sahna(14)
    X0 = 118
    ona = Ona(s, 40, k=0.92).qara(6, 0).kul(0, 99).gapir(84, 94, qadam=4, kalit=False)
    bola = _bola(s, X0)
    qiz = _kb_qiz(s)
    bolak = [(14, 32, 52, 4), (46, 64, 52, 4)]
    yur = _yurish_bolak(s, bola, bolak, kalit_dx=52)
    vq = _chapak_vaqt(2, 12, 3) + _chapak_vaqt(34, 44, 3)
    _chapaklar(qiz, ((2, 12, 3), (34, 44, 3)), y=-84, keng=15, kalit='birga',
               ust={'ch': {72: 'dam', 100: 'dam'}})
    bola.bosh_ust(_koz_boglam(bola))
    bola.bosh(5, {0: 0, 3: 8, 14: 8, 30: 3, 35: 8, 46: 8, 64: 3, 100: 3})
    yelka = qiz.sahnaga(-17, -88)
    BX1 = X0 + 104
    tegi = (yelka[0] - BX1 - 4, yelka[1] - YER + 2)                     # bola koordinatasida (yurgandan keyin)
    bola.qol('ch', (-34, -62), {0: 'dam', 10: 'dam', 14: (-34, -62), 92: (-34, -62), 96: 'dam', 100: 'dam'})
    bola.qol('ong', (34, -62), {0: 'dam', 10: 'dam', 14: (34, -62), 66: (34, -62), 72: tegi, 92: tegi, 96: 'dam', 100: 'dam'}, tomon='past')
    bola.kul(0, 99).qatlam('ogiz_o', (4, 30), (36, 66), kalit=True).ogiz((74, 92), kalit=False)
    qiz.qara(-6, 1).kul(0, 99).gapir(2, 12, qadam=3.4, kalit=False).gapir(34, 44, qadam=3.4, kalit=False).ogiz((74, 92), kalit=False)
    qiz.bosh(0, {0: 0, 74: 0, 78: -6, 84: 4, 90: 0, 100: 0})
    qx, qy = qiz.sahnaga(0, -84)
    return s.svg(soya(40, 48) + ona.chiz() + f'<g {yur}>{soya(X0, 26)}{bola.chiz()}</g>' + soya(KB_QX, 26) + qiz.chiz()
                 + _ovoz(s, qx - 26, qy - 4, -1, vq, kalit=True) + _qarsak(s, qiz, vq, y=-84)
                 + chaqna(s, [(yelka[0] - 6, yelka[1] - 36, 0.8), (yelka[0] + 40, yelka[1] - 60, 0.7)], 72, 92))


def _zina_belgi(k=1.0):
    """Pufak uchun: zina (yon tomondan)."""
    return (f'<g transform="scale({k})"><path d="M-16 13 V5 H-8 V-3 H0 V-11 H8 V-19 H16 V13 Z" fill="{TANA}" stroke="{SIYOH}" '
            f'stroke-width="2" stroke-linejoin="round"/></g>')


def _burchak_belgi(k=1.0):
    """Pufak uchun: stol — oʻtkir burchagi qizil uchqun bilan belgilangan."""
    return (f'<g transform="scale({k})"><rect x="-17" y="-6" width="30" height="6" rx="1" fill="{TANA}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="-14" y="0" width="5" height="15" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<rect x="6" y="0" width="5" height="15" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M15 -9 L19 -13 M16 -4 L21 -4 M15 1 L19 5" stroke="{ANOR}" stroke-width="2" stroke-linecap="round"/></g>')


@sahna('j_kozbog', 3)
def j_kozbog_3():
    """Oʻyindan oldin joy tayyorlanadi: ona aytadi — pufakda zina va oʻtkir burchakli stol, yonida qizil xoch («bunday
    joyda emas»). Soʻng egilib, poldagi toʻp va kubikni savatga soladi. Pol boʻshaydi: oʻyin maydoni (punktir)
    va yashil belgi chiqadi. Bolalar tayyor: bolaning qoʻlida roʻmol."""
    s = Sahna(14)
    OX, SX = 54, 172
    ona = Ona(s, OX, k=1.0).kul(0, 99).gapir(4, 22, qadam=4, kalit=False)
    EG = 20
    TOP_, KUB = (126, YER - 12), (148, YER)
    ust = (SX - 4, 206)
    ona.egil(0, {0: 0, 34: 0, 40: EG, 72: EG, 78: 0, 100: 0})
    g = lambda X, Y: _egik(ona, X, Y - 12, EG)
    ona.qol('ong', 'dam', {0: 'dam', 36: 'dam', 42: g(*TOP_), 46: g(*TOP_), 52: g(*ust), 55: g(*ust), 60: g(KUB[0], KUB[1] - 14),
                           64: g(KUB[0], KUB[1] - 14), 70: g(*ust), 73: g(*ust), 78: 'dam', 100: 'dam'})
    ona.qara(6, 1, yol={0: (6, 0), 34: (6, 0), 40: (5, 6), 74: (5, 6), 80: (7, 0), 100: (7, 0)})
    bola = _bola(s, 230).qara(-6, 0).kul(0, 99)
    qiz = _kb_qiz(s, 294).qara(-6, 0).kul(0, 99)
    bola.qol('ch', (-14, -70))
    rom = bola.kaftda('ch', f'<g transform="rotate(-70)"><rect x="-14" y="-4" width="28" height="8" rx="3" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2"/></g>')
    so, sold = savat(SX, YER, 52, 32)
    ichi = (SX - 6, YER - 28)
    top_ = _toy_yol(s, {0: TOP_, 46: TOP_, 52: ust, 55: ust, 58: ichi, 100: ichi}, top(0, 0, 12), ichi)
    kh = (KUB[0], KUB[1] - 14)
    kub = _toy_yol(s, {0: KUB, 64: KUB, 70: (ust[0], ust[1] + 12), 73: (ust[0], ust[1] + 12), 76: (SX + 8, YER - 16), 100: (SX + 8, YER - 16)},
                   kubik(0, 0, 22, AQL, 'romb'), (SX + 8, YER - 16))
    maydon = (f'<ellipse cx="258" cy="{YER + 1}" rx="64" ry="11" fill="{MUHIT_FON}" stroke="{MUHIT}" stroke-width="2.4" stroke-dasharray="7 5" '
              f'{s.mayin((80, 99))}/>')
    tasdiq = f'<g transform="translate(262 92)"><g {s.pop(82, 99)}>{_belgi_tasdiq(1.3)}</g></g>'
    ich = _gap(_zina_belgi(), _burchak_belgi(), _belgi_rad(1.15), oraliq=36)
    p1 = pufak(150, 50, 124, 56, dum=(-62, 46), ich=ich, style=s.mayin((2, 99)))
    return s.svg(maydon + soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + so + top_ + kub + sold + ona.qol_svg('ong')
                 + soya(230, 26) + bola.chiz(qolsiz=('ch',)) + bola.qol_svg('ch') + rom + soya(294, 26) + qiz.chiz() + p1 + tasdiq)


# ---------------- j_qoshilish: Oʻyinga qoʻshilishni mashq qilish ----------------
# Yaqin kadr: stolda qoʻgʻirchoqlar. Ona ikki qoʻgʻirchoq (A, B) uchun, bola uchinchisi (C) uchun gapiradi.

def _qogirchoq(koylak=YURAKCHA, soch=TOPCHA, k=0.52, ogiz_st=None):
    """Qoʻgʻirchoq (narsa-qogirchoq asosida, rangi tanlanadi): (0, 0) — oyoq tagi. ogiz_st: {'kul'|'xafa': style}."""
    sw = 2 * min(1.2 / k, 3.2) * 0.9
    s_ = f'stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round"'
    ogiz_st = ogiz_st or {'kul': ''}
    ogiz = {'kul': 'M45.5 36 Q50 39.6 54.5 36', 'xafa': 'M45.5 38.5 Q50 35 54.5 38.5'}
    og = ''.join(f'<path d="{ogiz[m]}" fill="none" {s_} {st}/>' for m, st in ogiz_st.items())
    return (f'<g transform="scale({k}) translate(-50 -93)">'
            f'<ellipse cx="25" cy="58" rx="5.5" ry="12" fill="{TANA_FON}" {s_} transform="rotate(38 25 58)"/>'
            f'<ellipse cx="75" cy="58" rx="5.5" ry="12" fill="{TANA_FON}" {s_} transform="rotate(-38 75 58)"/>'
            f'<rect x="37" y="78" width="9" height="15" rx="4.5" fill="{TANA_FON}" {s_}/><rect x="54" y="78" width="9" height="15" rx="4.5" fill="{TANA_FON}" {s_}/>'
            f'<path d="M39 44 H61 L74 82 H26 Z" fill="{koylak}" {s_}/>'
            f'<circle cx="50" cy="28" r="18" fill="{TANA_FON}" {s_}/>'
            f'<path d="M32 27 C31 9 69 9 68 27 C60 19 40 19 32 27 Z" fill="{soch}" {s_}/>'
            f'<circle cx="44" cy="30" r="2.4" fill="{SIYOH}"/><circle cx="56" cy="30" r="2.4" fill="{SIYOH}"/>{og}'
            f'<circle cx="50" cy="56" r="2.6" fill="{OQ}"/><circle cx="50" cy="66" r="2.6" fill="{OQ}"/></g>')


QQ_OX, QQ_BX = 56, 240
QQ_A, QQ_B = 102, 162                                  # ona qoʻgʻirchoqlari
QQ_C0, QQ_C1 = 240, 216                                # bola qoʻgʻirchogʻi: boshida va yaqinlashgach
QQ_RANG = {'A': (KUBIK, SIYOH), 'B': (MUHIT, TOPCHA), 'C': (QUYOSH, SIYOH), 'D': (JAMIYAT, TOPCHA)}


def _qq(nom, k=0.7, ogiz_st=None):
    return _qogirchoq(*QQ_RANG[nom], k=k, ogiz_st=ogiz_st)


def _toplar_yoli(s, otishlar, kalit_t):
    """Toʻp A va B oʻrtasida uchadi. otishlar: [(t0, t1, 'AB'|'BA')] — kim kimga. Toʻp kalit pozasi kalit_t vaqtidagi joyi."""
    ya, yb = (QQ_A + 14, 224), (QQ_B - 14, 224)
    tepa = ((ya[0] + yb[0]) / 2, 192)
    yol = {}
    for t0, t1, yon in otishlar:
        p0, p1 = (ya, yb) if yon == 'AB' else (yb, ya)
        yol[t0], yol[(t0 + t1) / 2], yol[t1] = p0, tepa, p1
    bosh = otishlar[0][2]
    yol[0] = ya if bosh == 'AB' else yb
    yol[100] = yol[max(yol)]
    kalit = tepa
    return f'<g {s.yur(kalit, dict(sorted(yol.items())))}>{top(0, 0, 8)}</g>'


@sahna('j_qoshilish', 1)
def j_qoshilish_1():
    """Qoʻgʻirchoqlar bilan sahna (yaqin kadr): stolda ikki qoʻgʻirchoq toʻp oʻynaydi — toʻp ulardan biriga, keyin
    ikkinchisiga uchadi, ushlagani sakraydi. Ona B ni ushlab, ular nomidan gapiradi (pufakda: ikki qoʻgʻirchoq va toʻp).
    Bola oʻz qoʻgʻirchogʻini (sariq) yaqinlashtiradi — u ham oʻynamoqchi (pufakda: sariq qoʻgʻirchoq, toʻp va yurak)."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=QQ_BX, OX=QQ_OX)
    ot = [(4, 14, 'AB'), (20, 30, 'BA'), (36, 46, 'AB'), (52, 62, 'BA'), (68, 78, 'AB'), (84, 94, 'BA')]
    toplar = _toplar_yoli(s, ot, 41)
    a_sak = s.sakra(*[t1 - 2 for t0, t1, y in ot if y == 'BA'], dy=-7, eni=4)
    b_sak = s.sakra(*[t1 - 2 for t0, t1, y in ot if y == 'AB'], dy=-7, eni=4)
    dA = f'<g transform="translate({QQ_A} {QC_STOL})"><g {a_sak}>{_qq("A")}</g></g>'
    dB = f'<g {b_sak}>{_qq("B")}</g>'
    ona.qol('ong', _koz_ostida(ona, 'ong', (QQ_B, QC_STOL - 24)), tomon='past')
    dB = f'<g transform="translate({QQ_B} {QC_STOL})">{dB}</g>'
    eb = lambda v: _koz_ostida(bola, 'ch', v)
    c0, c1 = (QQ_C0, QC_STOL - 24), (QQ_C1, QC_STOL - 24)
    bola.qol('ch', eb(c1), {0: eb(c0), 28: eb(c0), 38: eb(c1), 100: eb(c1)}, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (QQ_BX + 40, 250)))
    dC = bola.kaftda('ch', _qq('C'), siljish=(0, 14))
    ona.qara(8, 6).kul(0, 99).gapir(4, 24, qadam=5, kalit=False)
    bola.qara(-8, 6).kul(0, 4, 40, 99).qis(16).gapir(46, 62, qadam=4, kalit=False)
    gap_o = _gap(_qq('A', k=0.36), top(0, -8, 6), _qq('B', k=0.36), oraliq=28)
    gap_b = _gap(_qq('C', k=0.36), top(0, -8, 6), yurak(0, -10, 1.0), oraliq=28)
    p1 = pufak(118, 44, 104, 58, dum=(-36, 48), ich=f'<g transform="translate(0 16)">{gap_o}</g>', style=s.mayin((2, 99)))
    p2 = pufak(256, 44, 104, 58, dum=(-6, 48), ich=f'<g transform="translate(0 16)">{gap_b}</g>', style=s.mayin((44, 99)))
    nigoh = nuqtali(QQ_C1 - 14, 208, QQ_B + 26, 204, strelka='bir', style=s.mayin((38, 99)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qc_stol() + ona.qol_svg('ong') + dA + dB
                 + bola.qol_svg('ch') + dC + toplar + nigoh + p1 + p2)


def _qq_sahna(s, ona, bola, c_yol=None, c_ogiz=None, c_st=''):
    """Umumiy: ona B ni ushlaydi, bola C ni ushlaydi (c_yol — kaft yoʻli, sahnada). Qaytaradi: (ona qoʻli, dA uchun joy, dB, dC)."""
    ona.qol('ong', _koz_ostida(ona, 'ong', (QQ_B, QC_STOL - 24)), tomon='past')
    eb = lambda v: _koz_ostida(bola, 'ch', v)
    c1 = (QQ_C1, QC_STOL - 24)
    if c_yol:
        bola.qol('ch', eb(c1), {t: eb(v) for t, v in c_yol.items()}, tomon='past')
    else:
        bola.qol('ch', eb(c1), tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (QQ_BX + 40, 250)))
    return bola.kaftda('ch', f'<g {c_st}>{_qq("C", ogiz_st=c_ogiz)}</g>', siljish=(0, 14))


@sahna('j_qoshilish', 2)
def j_qoshilish_2():
    """Avval kuzatish, keyin soʻrash (yaqin kadr): sariq qoʻgʻirchoq chetda turib oʻyinni kuzatadi (koʻz belgisi,
    nuqtali nigoh). Soʻng bola uning nomidan soʻraydi: «Men ham oʻynasam boʻladimi?» (pufakda sariq qoʻgʻirchoq, toʻp,
    soʻroq). Ona qoʻgʻirchoqlar nomidan «Ha!» deydi (yashil belgi). Toʻp sariq qoʻgʻirchoqqa ham uchadi — u sakraydi."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=QQ_BX, OX=QQ_OX)
    pA, pB, pBo, pC = (QQ_A + 14, 224), (QQ_B - 14, 224), (QQ_B + 14, 224), (QQ_C1 - 14, 224)
    tepa = lambda p, q, h=192: ((p[0] + q[0]) / 2, h)
    yol = {0: pA, 4: pA, 9: tepa(pA, pB), 14: pB, 20: pB, 25: tepa(pA, pB), 30: pA, 36: pA, 41: tepa(pA, pB), 46: pB,
           76: pB, 78: pBo, 82: tepa(pBo, pC, 204), 86: pC, 90: pC, 100: pC}
    toplar = f'<g {s.yur(pC, yol)}>{top(0, 0, 8)}</g>'
    a_sak = s.sakra(28, dy=-7, eni=4)
    b_sak = s.sakra(12, 44, dy=-7, eni=4)
    c_sak = s.sakra(84, dy=-8, eni=4)
    dA = f'<g transform="translate({QQ_A} {QC_STOL})"><g {a_sak}>{_qq("A")}</g></g>'
    dB = f'<g transform="translate({QQ_B} {QC_STOL})"><g {b_sak}>{_qq("B")}</g></g>'
    dC = _qq_sahna(s, ona, bola, c_st=c_sak)
    ona.qara(8, 6).kul(0, 99).gapir(62, 72, qadam=4, kalit=False)
    bola.qara(-8, 6).kul(0, 4, 74, 99).qis(20).gapir(46, 58, qadam=4, kalit=False)
    koz = pufak(256, 44, 84, 58, dum=(-6, 48), ich=_gap(f'<g transform="translate(0 16)">{_qq("C", k=0.36)}</g>', _koz_belgi(0.9), oraliq=32),
                style=s.mayin((4, 42), kalit=False))
    nigoh = nuqtali(QQ_C1 - 14, 208, QQ_B + 26, 204, strelka='bir', style=s.mayin((4, 44), kalit=False))
    soru = _gap(_qq('C', k=0.36), top(0, -8, 6), _sorov_belgi(0, -8, 0.85, KUBIK), oraliq=28)
    p2 = pufak(256, 44, 104, 58, dum=(-6, 48), ich=f'<g transform="translate(0 16)">{soru}</g>', style=s.mayin((44, 99)))
    ha = _gap(f'<g transform="translate(0 16)">{_qq("A", k=0.36)}</g>', f'<g transform="translate(0 16)">{_qq("B", k=0.36)}</g>',
              _belgi_tasdiq(1.3), oraliq=28)
    p1 = pufak(118, 44, 104, 58, dum=(-36, 48), ich=ha, style=s.mayin((60, 99)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qc_stol() + ona.qol_svg('ong') + dA + dB
                 + bola.qol_svg('ch') + dC + toplar + nigoh + koz + p1 + p2
                 + chaqna(s, [(QQ_C1 + 24, 200, 0.6), (QQ_B, 186, 0.6)], 86, 100))


QQ_C2, QQ_D, QQ_MIN = 246, 304, 276                    # 3-qadam: C yangi joyda, D qoʻgʻirchoq, kubik minora


@sahna('j_qoshilish', 3)
def j_qoshilish_3():
    """«Yoʻq» desa (yaqin kadr): sariq qoʻgʻirchoq soʻraydi, ona qoʻgʻirchoqlar nomidan «Yoʻq» deydi (qizil xoch) —
    sariq biroz xafa. Ona boshqa yoʻlni koʻrsatadi: pufakda kubik bilan oʻynayotgan binafsha qoʻgʻirchoq. Bola sariqni
    oʻsha tomonga olib boradi, soʻraydi va «Ha» javobini oladi; ikkalasi minoraga kubik qoʻyadi."""
    s = Sahna(16)
    ona, bola = _qc_odamlar(s, BX=QQ_BX, OX=QQ_OX)
    pA, pB = (QQ_A + 14, 224), (QQ_B - 14, 224)
    tepa = ((pA[0] + pB[0]) / 2, 192)
    yol = {0: pA, 40: pA, 45: tepa, 50: pB, 56: pB, 61: tepa, 66: pA, 72: pA, 77: tepa, 82: pB, 88: pB, 93: tepa, 98: pA, 100: pA}
    toplar = f'<g {s.yur(pA, yol)}>{top(0, 0, 8)}</g>'
    dA = f'<g transform="translate({QQ_A} {QC_STOL})"><g {s.sakra(64, 96, dy=-6, eni=4)}>{_qq("A")}</g></g>'
    dB = f'<g transform="translate({QQ_B} {QC_STOL})"><g {s.sakra(48, 80, dy=-6, eni=4)}>{_qq("B")}</g></g>'
    c1, c2 = (QQ_C1, QC_STOL - 24), (QQ_C2, QC_STOL - 24)
    dC = _qq_sahna(s, ona, bola, c_yol={0: c1, 44: c1, 54: c2, 100: c2},
                   c_ogiz={'kul': s.yashirin((26, 46), kalit=False), 'xafa': s.korin((26, 46), kalit=False)},
                   c_st=s.sakra(88, dy=-7, eni=4))
    # D va minora
    KO = 16
    dD = f'<g transform="translate({QQ_D} {QC_STOL})"><g {s.sakra(74, dy=-6, eni=4)}>{_qq("D")}</g></g>'
    minora = (kubik(QQ_MIN, QC_STOL, KO, rang=TOPCHA, shakl='') + kubik(QQ_MIN, QC_STOL - KO, KO, rang=AQL, shakl='')
              + f'<g transform="translate({QQ_MIN} {QC_STOL - 2 * KO})"><g {s.yur((0, 0), {0: (0, -40), 80: (0, -40), 86: (0, 0), 100: (0, 0)})}>'
              f'<g {s.korin((80, 99.9))}>{kubik(0, 0, KO, rang=YURAKCHA, shakl="")}</g></g></g>')
    ona.qara(8, 6).kul(0, 14, 40, 99).gapir(18, 28, qadam=4, kalit=False).gapir(38, 48, qadam=4, kalit=False)
    bola.qara(-8, 6, yol={0: (-8, 6), 44: (-8, 6), 50: (2, 7), 100: (2, 7)}).kul(0, 4, 74, 99).qis(12, 60)
    bola.gapir(2, 14, qadam=4, kalit=False).gapir(58, 68, qadam=4, kalit=False).qatlam('ogiz_xafa', (28, 40), kalit=False)
    mini = lambda nom: f'<g transform="translate(0 16)">{_qq(nom, k=0.36)}</g>'
    yoq = _gap(mini('A'), mini('B'), _belgi_rad(1.3), oraliq=28)
    boshqa = _gap(mini('D'), kubik(0, 8, 18, rang=YURAKCHA, shakl=''), oraliq=32)
    soru1 = _gap(mini('C'), top(0, -8, 6), _sorov_belgi(0, -8, 0.85, KUBIK), oraliq=28)
    soru2 = _gap(mini('C'), kubik(0, 2, 16, rang=YURAKCHA, shakl=''), _sorov_belgi(0, -8, 0.85, KUBIK), oraliq=28)
    ha = _gap(mini('D'), _belgi_tasdiq(1.3), oraliq=32)
    pL = lambda ich, st, w=104: pufak(118, 44, w, 58, dum=(-36, 48), ich=ich, style=st)
    pR = lambda ich, st, w=104: pufak(256, 44, w, 58, dum=(-6, 48), ich=ich, style=st)
    puflar = (pR(soru1, s.mayin((1, 24), kalit=False)) + pL(yoq, s.mayin((16, 38))) + pL(boshqa, s.mayin((38, 60), kalit=False), 84)
              + pR(soru2, s.mayin((56, 72), kalit=False)) + pR(ha, s.mayin((70, 99)), 84))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qc_stol() + ona.qol_svg('ong') + dA + dB + minora + dD
                 + bola.qol_svg('ch') + dC + toplar + puflar
                 + chaqna(s, [(QQ_MIN - 18, 200, 0.6), (QQ_D + 10, 182, 0.6)], 84, 100))


# ---------------- m_ism_raqam: Ism, telefon va favqulodda raqamlar ----------------
# Telefon raqami haqiqiy raqam bilan emas, nuqtalar bilan koʻrsatiladi. 103 va 112 — chiziq bilan chizilgan raqamlar.

def _ona_yuz(k=1.0):
    """Pufak uchun: onaning yuzi (tugilgan soch, sirgʻa)."""
    return (f'<g transform="scale({k})"><circle cx="1" cy="-17" r="5.5" fill="{SIYOH}"/>'
            f'<circle r="13" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-13 0 Q-15 -16 0 -16 Q15 -16 13 0 Q12 -9 4 -11 Q-6 -10 -13 0 Z" fill="{SIYOH}"/>'
            + ''.join(f'<circle cx="{z * 13}" cy="5" r="2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.2"/>' for z in (-1, 1))
            + f'<circle cx="-4.5" cy="1" r="1.6" fill="{SIYOH}"/><circle cx="4.5" cy="1" r="1.6" fill="{SIYOH}"/>'
            f'<path d="M-4 6 Q0 9.5 4 6" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>')


def _telefon_belgi(k=1.0):
    """Mobil telefon (shakl): (0, 0) — markazi."""
    return (f'<g transform="scale({k})"><rect x="-8" y="-13" width="16" height="26" rx="3.5" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="-5.5" y="-9.5" width="11" height="16" rx="1.5" fill="{AQL_FON}"/>'
            f'<circle cx="0" cy="9.5" r="1.6" fill="{OQ}"/></g>')


def _kartochka(k=1.0):
    """Telefon raqami yozilgan kartochka: telefon belgisi va raqam oʻrnida nuqtalar (haqiqiy raqam emas)."""
    nuq = ''.join(f'<circle cx="{-2 + i * 4.6:.1f}" cy="0" r="1.6" fill="{SIYOH}"/>' for i in range(5))
    return (f'<g transform="scale({k})"><rect x="-18" y="-11" width="36" height="22" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<g transform="translate(-11 0) scale(0.5)">{_telefon_belgi()}</g>{nuq}</g>')


def _nota_bilan(ich, t=None):
    return f'<g transform="translate(-6 0)">{ich}</g>' + nota(26, -6, 0.9)


@sahna('m_ism_raqam', 1)
def m_ism_raqam_1():
    """Qoʻshiq qilib yodlash: ona kartochkani koʻrsatib kuylaydi, bola qoʻshiladi va chayqaladi. Pufakda navbat bilan:
    bolaning oʻz yuzi (toʻliq ismi), ona va ota yuzi (ularning ismlari), telefon va kartochka (raqam). Har birida nota."""
    s = Sahna(14)
    OX, BX = 84, 238
    ona = Ona(s, OX, k=1.0).qara(6, 0).kul(0, 99).gapir(4, 96, qadam=6, kalit=False)
    bola = _bola(s, BX).qara(-6, 0).kul(0, 99).gapir(8, 96, qadam=6, kalit=False)
    sw = {0: 0, **{4 + i * 8: (5 if i % 2 == 0 else -5) for i in range(12)}, 100: 0}
    ona.bosh(0, sw)
    bola.bosh(0, {t: -v for t, v in sw.items()})
    ushla = _koz_ostida(ona, 'ong', (134, 172))
    ona.qol('ong', ushla, tomon='past')
    karta = ona.kaftda('ong', f'<g transform="translate(6 -10)">{_kartochka(1.3)}</g>')
    ich1 = _nota_bilan(_bola_yuz(1.2))
    ich2 = _nota_bilan(_gap(_ona_yuz(1.1), _ota_yuz(1.1), oraliq=30))
    ich3 = _nota_bilan(_gap(_telefon_belgi(1.1), _kartochka(1.0), oraliq=34))
    hammasi = _gap(_bola_yuz(0.95), _gap(_ona_yuz(0.85), _ota_yuz(0.85), oraliq=24), _telefon_belgi(0.95), oraliq=42)
    yashir = s.harakat(O(1), {0: O(0), 100: O(0)})
    p = lambda ich, w, st: pufak(166, 46, w, 58, dum=(-50, 50), ich=ich, style=st)
    puflar = (p(ich1, 72, s.mayin((3, 34), kalit=False)) + p(ich2, 104, s.mayin((34, 66), kalit=False))
              + p(ich3, 112, s.mayin((66, 98), kalit=False)) + p(hammasi, 136, yashir))
    notalar = ''.join(nota(x, y, 0.9, s.suz(t, t + 16, dy=-22, kalit=False), juft=j)
                      for x, y, t, j in ((132, 118, 10, False), (200, 104, 24, True), (128, 112, 42, True), (204, 110, 56, False),
                                         (134, 116, 74, False), (198, 106, 86, True)))
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + ona.qol_svg('ong') + karta + soya(BX, 26) + bola.chiz() + puflar + notalar)


IR_PT = (184, 304, 200)          # peshtaxta: chap, oʻng, ust


def _peshtaxta():
    x0, x1, y = IR_PT
    return (f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{YER - y}" rx="3" fill="{MUHIT_FON}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{x0 - 6}" y="{y - 8}" width="{x1 - x0 + 12}" height="10" rx="3" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="2"/>'
            + ''.join(f'<rect x="{x0 + 12 + i * 36}" y="{y + 16}" width="24" height="16" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>' for i in range(3)))


def _kassa(x, y):
    """Oʻyinchoq kassa apparati: (x, y) — taglik oʻrtasi."""
    return (f'<g transform="translate({x} {y})"><path d="M-20 0 L-16 -20 H16 L20 0 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="-11" y="-34" width="22" height="13" rx="2" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2"/>'
            + ''.join(f'<circle cx="{-9 + i * 6}" cy="-8" r="1.8" fill="{OQ}"/>' for i in range(4)) + '</g>')


def _kassa_belgi(k=1.0):
    return f'<g transform="scale({k})"><g transform="translate(0 12)">{_kassa(0, 0)}</g></g>'


def _ona_bola_belgi(k=1.0):
    """Pufak uchun: bolasi bor ona (katta va kichik yuz yonma-yon)."""
    return f'<g transform="scale({k})"><g transform="translate(-7 0)">{_ona_yuz(1.0)}</g><g transform="translate(12 6)">{_bola_yuz(0.7, soch="qiz")}</g></g>'


@sahna('m_ism_raqam', 2)
def m_ism_raqam_2():
    """Rolli oʻyin «adashsa»: bola atrofga qarab ona yoʻqligini sezadi (soʻroq belgisi); oʻylaydi — kimdan soʻrash
    mumkin: kassir yoki bolali ona. Kassir boʻlib turgan ona tomon yuradi, «onam yoʻq» deydi va kartochkani koʻrsatadi.
    «Kassir» telefon qiladi (ovoz yoylari), ikkalasi kuladi."""
    s = Sahna(16)
    X0, DX = 52, 84
    OX = 250
    ona = Ona(s, OX, k=1.0).qara(-6, 1).kul(0, 99).gapir(66, 82, qadam=4, kalit=False)
    bola = _bola(s, X0)
    yur = _yurish_bolak(s, bola, [(26, 44, DX, 5)], kalit_dx=DX)
    bola.bosh(0, {0: 0, 3: -10, 9: -10, 12: 10, 18: 10, 21: 0, 100: 0})
    bola.kul(0, 99).qatlam('ogiz_o', (2, 22), kalit=False).gapir(46, 58, qadam=4, kalit=False)
    bola.qara(4, 0)
    karta_qol = (28, -66)
    bola.qol('ong', karta_qol, {0: 'dam', 56: 'dam', 60: karta_qol, 92: karta_qol, 96: 'dam', 100: 'dam'}, tomon='past')
    karta = bola.kaftda('ong', f'<g transform="translate(4 -8)">{_kartochka(1.2)}</g>', ichki=True)
    hy = ona.YUZ[1] + 6
    quloq = _koz_ostida(ona, 'ong', ona.sahnaga(24, hy))
    ona.qol('ong', 'dam', {0: 'dam', 60: 'dam', 66: quloq, 88: quloq, 94: 'dam', 100: 'dam'})
    tel = ona.kaftda('ong', f'<g {s.korin((64, 90), kalit=False)}>{_telefon_belgi(0.95)}</g>')
    ox, oy = ona.sahnaga(30, hy)
    oylash = pufak(X0 + 34, 64, 100, 54, dum=(-26, 44), ich=_gap(_kassa_belgi(0.9), _ona_bola_belgi(0.9), oraliq=44),
                   style=s.mayin((13, 26), kalit=False))
    bx = X0 + DX
    gap = pufak(bx + 22, 70, 76, 50, dum=(-18, 40), ich=_gap(_ona_yuz(0.95), _sorov_belgi(0, 0, 1.2), oraliq=30),
                style=s.mayin((46, 62), kalit=False))
    sorov = f'<g {s.pop(2, 13, kalit=False)}>{_sorov_belgi(X0 + 2, 96, 1.6)}</g>'
    yurak_ = f'<g {s.pop(88, 99, kalit=True)}>{yurak(196, 104, 1.3)}</g>'
    return s.svg(soya(OX, 50) + ona.chiz() + _peshtaxta() + _kassa(278, IR_PT[2] - 8) + tel + _ovoz(s, ox + 10, oy, 1, [68, 77])
                 + f'<g {yur}>{soya(X0, 26)}{bola.chiz(quchoq=karta)}</g>' + sorov + oylash + gap + yurak_)


def _tez_yordam(k=1.0):
    """Tez yordam mashinasi (yon tomondan, soddalashtirilgan; xoch belgisisiz): (0, 0) — markazi."""
    return (f'<g transform="scale({k})"><rect x="-4" y="-17" width="8" height="5" rx="2" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M-18 8 V-12 H8 L14 -3 H18 V8 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M9 -10 L13 -4 H9 Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<rect x="-18" y="-2" width="26" height="4" fill="{ANOR}"/>'
            + ''.join(f'<circle cx="{x}" cy="9" r="4" fill="{SIYOH}"/><circle cx="{x}" cy="9" r="1.5" fill="{KULRANG}"/>' for x in (-10, 10)) + '</g>')


def _mayoq(k=1.0):
    """Favqulodda yordam chirogʻi (mayoq) va nur chiziqlari: (0, 0) — markazi."""
    nur = ''.join(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
                  for x1, y1, x2, y2 in ((-12, -6, -17, -9), (12, -6, 17, -9), (-8, -12, -11, -17), (8, -12, 11, -17), (0, -15, 0, -20)))
    return (f'<g transform="scale({k})">{nur}<path d="M-9 6 V-2 A9 9 0 0 1 9 -2 V6 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-4 -2 A4 4 0 0 1 0 -6" fill="none" stroke="{OQ}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<rect x="-13" y="6" width="26" height="6" rx="2" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/></g>')


IR_K = (86, 72)                  # raqamlar kartasi: eni, boʻyi


def _raqam_karta(style1='', style2=''):
    """Ikki qatorli karta: tez yordam — 103, mayoq — 112. style1/2: qator ortidagi yorituvchi (navbat bilan)."""
    w, h = IR_K
    qator = lambda y, belgi, son, st: (f'<rect x="{-w / 2 + 4}" y="{y - 14}" width="{w - 8}" height="28" rx="5" fill="{QUYOSH_OCH}" {st}/>'
                                      f'<g transform="translate({-w / 2 + 22} {y})">{belgi}</g>{_raqam(son, w / 2 - 24, y, 15, eni=2.6)}')
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            + qator(-h / 4 + 1, _tez_yordam(0.8), 103, style1) + qator(h / 4 - 1, _mayoq(0.8), 112, style2))


IR_TX = 218                     # oʻyinchoq telefon oʻrtasi
IR_TUG = {'1': (-15, -50), '2': (0, -50), '3': (15, -50), '0': (0, -14)}    # tugmalar (telefon tagidan)


def _toy_telefon(s, x, y, terish):
    """Stolda tik turgan oʻyinchoq telefon: ekran va 3x4 tugma. terish: [(raqam, t)] — t da tugma bosiladi
    (tugma yonadi) va ekranda raqam paydo boʻladi."""
    tug = ''
    for r in range(4):
        for c in range(3):
            tx, ty = -15 + c * 15, -50 + r * 12
            tug += f'<rect x="{tx - 5.5}" y="{ty - 4.5}" width="11" height="9" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.5"/>'
    yon = ''
    for raq, t in terish:
        tx, ty = IR_TUG[raq]
        yon += (f'<rect x="{tx - 5.5}" y="{ty - 4.5}" width="11" height="9" rx="3" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.5" '
                f'{s.mayin((t, t + 6), kalit=False, otish=1)}/>')
    ekran = ''
    for i, (raq, t) in enumerate(terish):
        ekran += f'<g {s.korin((t + 1, 99), kalit=True)}>{_raqam(raq, -11 + i * 11, -71, 11, eni=2.4)}</g>'
    return (f'<g transform="translate({x} {y})"><rect x="-26" y="-86" width="52" height="86" rx="10" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="-20" y="-80" width="40" height="18" rx="4" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'{tug}{yon}{ekran}</g>')


@sahna('m_ism_raqam', 3)
def m_ism_raqam_3():
    """103 va 112 (yaqin kadr): ona kartani koʻtarib koʻrsatadi — tez yordam va 103, mayoq va 112; har qatorni
    aytganda shu qator yonadi, bola takrorlaydi. Soʻng bola oʻyinchoq telefonda 1, 0, 3 ni bosadi: tugma yonadi,
    ekranda raqam paydo boʻladi. Oxirida telefon «jiringlaydi», ona maqtaydi."""
    s = Sahna(15)
    OX, BX = 50, 264
    ona, bola = _qc_odamlar(s, BX=BX, OX=OX)
    terish = [('1', 54), ('0', 64), ('3', 74)]
    ty = QC_STOL
    KX, KY = 146, 146                                    # karta oʻrtasi (ona koʻtarib turadi)
    ona.qol('ong', _koz_ostida(ona, 'ong', (KX - 12, KY + IR_K[1] / 2 + 4)), tomon='past')
    karta = ona.kaftda('ong', f'<g transform="translate(12 {-IR_K[1] / 2 - 4})">'
                       f'{_raqam_karta(s.mayin((3, 26), kalit=True), s.mayin((26, 48), kalit=False))}</g>')
    eb = lambda v: _koz_ostida(bola, 'ch', v)
    tug = lambda r: (IR_TX + IR_TUG[r][0] + 2, ty + IR_TUG[r][1] + 6)
    dam = (BX - 30, 250)
    yb = {0: eb(dam), 48: eb(dam)}
    for raq, t in terish:
        yb[t - 4] = eb((tug(raq)[0] + 4, tug(raq)[1] - 8))
        yb[t] = eb(tug(raq))
        yb[t + 3] = eb((tug(raq)[0] + 4, tug(raq)[1] - 8))
    yb.update({82: eb(dam), 100: eb(dam)})
    bola.qol('ch', eb(tug('0')), yb, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (BX + 40, 250)))
    ona.qara(8, 2, yol={0: (8, 4), 48: (8, 4), 52: (10, 4), 100: (10, 4)}).kul(0, 99)
    ona.gapir(4, 22, qadam=4, kalit=False).gapir(28, 44, qadam=4, kalit=False).gapir(88, 96, qadam=3, kalit=False)
    bola.qara(-8, 4, yol={0: (-10, 5), 48: (-10, 5), 52: (-6, 6), 100: (-6, 6)}).kul(0, 99)
    bola.gapir(14, 24, qadam=4, kalit=False).gapir(36, 46, qadam=4, kalit=False)
    jiring = _ovoz(s, IR_TX - 28, ty - 46, -1, [82, 89], kalit=True)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qc_stol() + _toy_telefon(s, IR_TX, ty, terish)
                 + karta + ona.qol_svg('ong') + bola.qol_svg('ch') + jiring
                 + chaqna(s, [(IR_TX - 38, ty - 98, 0.6), (KX - 50, KY - 42, 0.6)], 88, 99))
