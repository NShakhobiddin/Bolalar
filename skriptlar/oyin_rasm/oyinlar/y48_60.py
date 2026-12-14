"""48–60 oylikdan boshlanadigan oʻyinlar: a_bogin, a_birinchi_tovush, a_dokon, a_uchdi, a_topishmoq, a_tez_aytish,
a_hikoya, a_tajriba, q_kutish, j_kozbog, j_qoshilish, m_ism_raqam.
Bola 4–5 yoshda: `Ogil` (sariq kiyimda) BK oʻlchamda; oʻrtogʻi yoki opasi `Qiz` (Jamiyat koʻylakda)."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _strelka, _sorov_belgi, _nigoh
from .y24_36 import _yetkaz, _gap, _olma, _quyosh
from .y36_48 import (QC_STOL, _qc_odamlar, _qc_stol, _bola_yuz, _ota_yuz, _buvi_yuz, _surat, _barmoqlar, _lavha, _belgi_tasdiq, _almash_belgi,
                     _qol_yoli, _koz_ostida, _yulduz)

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


def _qush(k=1.0, qanot=''):
    """Qoʻnib turgan qush (oʻngga qaragan): (0, 0) — oyoqlari. qanot: qanotning harakat uslubi."""
    return (f'<g transform="scale({k})">'
            f'<path d="M-3 -2 V2 M3 -2 V2" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M-12 -12 L-22 -18 L-20 -9 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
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
