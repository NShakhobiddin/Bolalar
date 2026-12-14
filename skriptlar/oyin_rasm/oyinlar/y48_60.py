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
from .y24_36 import _yetkaz, _gap, _olma
from .y36_48 import (_bola_yuz, _ota_yuz, _buvi_yuz, _surat, _barmoqlar, _lavha, _belgi_tasdiq, _almash_belgi,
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
