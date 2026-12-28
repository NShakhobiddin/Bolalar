"""60–72 oylikdan boshlanadigan oʻyinlar: t_arqon, t_bogich, t_besh_tosh, t_arqon_tortish, a_robot, a_harf_tovush,
a_tangram, a_stol_oyini, a_vaqt, q_dim_dim, q_yutuq_daftar, j_maktab_oyini, j_yordam_qilish.
Bola 5–6 yoshda: `Ogil` (sariq kiyimda) BK oʻlchamda; opasi yoki oʻrtogʻi `Qiz` (Jamiyat koʻylakda).
Rasm oʻzbek va rus tilida bir xil: soʻz va harf yozilmaydi (ikki yozuvda bir xil «M», «A» harf kartasidan tashqari)."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _strelka, _sorov_belgi, tokcha
from .y24_36 import _gap, _quyosh, _stol, _bolak_yoli, _bayroqcha
from .y36_48 import (QC_STOL, _qc_odamlar, _qc_stol, _bola_yuz, _ota_yuz, _buvi_yuz, _lavha, _belgi_tasdiq,
                     _qol_yoli, _koz_ostida, _raqam, _yulduz, SY_ORQA, SY_OLD, _sy_odamlar, _sy_stol, _zar, _figura)
from .y48_60 import _bola, _ortoq, _chapak_vaqt, _chapaklar, _qarsak, _ikki_qatlam, _ovoz, _ona_yuz, _yurish_bolak, _chiroq, _mashinacha

BK = 1.0


# ---------------- t_arqon: Arqon bilan sakrash ----------------
# Aylanayotgan arqon: ikki uchi qoʻlda, oʻrtasi scaleY bilan pastdan (oyoq ostidan) orqaga-tepaga, keyin oldidan
# pastga tushadi. Oldingi yarmida bola ustidan, orqa yarmida bola ortida chiziladi.

ARQON = ANOR


def _arqon_yol(A, B, D, keng=None):
    """A dan B gacha osilgan arqon: oʻrtasi qoʻl chizigʻidan D pastda. keng: halqa qoʻllardan shuncha tashqariga
    kengayadi (bir kishi aylantirganda — tanani aylanib oʻtadigan yumaloq halqa)."""
    (ax, ay), (bx, by) = A, B
    if keng is None:
        cy = (ay + by) / 2 + 2 * D
        return f'M{ax:.1f} {ay:.1f} Q{(ax + bx) / 2:.1f} {cy:.1f} {bx:.1f} {by:.1f}'
    cy = (ay + by) / 2 + D * 4 / 3
    return f'M{ax:.1f} {ay:.1f} C{ax - keng:.1f} {cy:.1f} {bx + keng:.1f} {cy:.1f} {bx:.1f} {by:.1f}'


def _arqon_aylana(s, A, B, D, pastda, dt, tepa_k=1.6, keng=None):
    """Aylanayotgan arqon. pastda — arqon oyoq ostidan oʻtadigan birinchi payt (foiz), dt — bir aylanish (foiz),
    100 / dt butun son. Qaytaradi (orqa, old): orqa — bola ortida (koʻtarilish), old — bola oldida (tepadan tushish).
    Kalit holat: arqon pastda (oyoq ostida), old nusxa koʻrinadi."""
    hy = (A[1] + B[1]) / 2
    kad = {}
    n8 = round(100 / dt * 8)
    for i in range(n8 + 1):
        t_ = 100 * i / n8
        v = math.cos(2 * math.pi * (t_ - pastda) / dt)
        kad[round(t_, 3)] = T(f'scaleY({v * (tepa_k if v < 0 else 1):.3f})')
    st = s.harakat(T('scaleY(1)'), kad, ease='linear', nuqta=((A[0] + B[0]) / 2, hy))
    qirq = lambda a, b: (max(0, a), min(99.98, b))
    old_or = [qirq(k * dt + pastda - dt / 2, k * dt + pastda) for k in range(-2, round(100 / dt) + 2)]
    orqa_or = [qirq(k * dt + pastda, k * dt + pastda + dt / 2) for k in range(-2, round(100 / dt) + 2)]
    old_or = [(round(a, 3), round(b, 3)) for a, b in old_or if b - a > 0.01]
    orqa_or = [(round(a, 3), round(b, 3)) for a, b in orqa_or if b - a > 0.01]
    yol = _arqon_yol(A, B, D, keng)
    chiz = lambda st2: (f'<g {st2}><g {st}><path d="{yol}" fill="none" stroke="{SIYOH}" stroke-width="5.5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
                        f'<path d="{yol}" fill="none" stroke="{ARQON}" stroke-width="3" stroke-linecap="round" vector-effect="non-scaling-stroke"/></g></g>')
    return chiz(s.korin(*orqa_or, kalit=False)), chiz(s.korin(*old_or, kalit=True))


def _dasta(x, y, burchak=0):
    """Arqon dastasi (qoʻlda)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({burchak})"><rect x="-3.5" y="-10" width="7" height="20" rx="3.5" '
            f'fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8"/></g>')


@sahna('t_arqon', 2)
def t_arqon_2():
    """Ikki kishi (ona va ota) arqonni sekin aylantiradi: arqon bola ortidan tepaga koʻtariladi, oldidan tushadi;
    pastga yetganda bola sakraydi va arqon oyoq ostidan oʻtadi. Toʻrt marta takrorlanadi."""
    s = Sahna(9)
    ona = Ona(s, 40, k=0.86, holat='tik').qara(6, 2).kul(0, 99)
    ota = Ota(s, 292, k=0.86).qara(-6, 2).kul(0, 99)
    BX = 166
    bola = _bola(s, BX).qara(0, 4).kul(0, 99)
    A = ona.sahnaga(*_koz_ostida(ona, 'ong', (98, 188)))
    B = ota.sahnaga(*_koz_ostida(ota, 'ch', (234, 188)))
    ona.qol('ong', ona.mahalliy(*A), tomon='past')
    ota.qol('ch', ota.mahalliy(*B), tomon='past')
    pastlar = [12.5, 37.5, 62.5, 87.5]
    D = YER - 2 - (A[1] + B[1]) / 2
    orqa, old = _arqon_aylana(s, A, B, D, 12.5, 25)
    bola.qism('butun', s.harakat(T('translateY(-14px)'), {0: T('none'), **{k: v for t in pastlar for k, v in
                                  ((t - 5, T('none')), (t - 3, T('translateY(2px)')), (t, T('translateY(-14px)')), (t + 4, T('none')))}, 100: T('none')}))
    bola.qatlam('ogiz_ochiq', *[(t - 2, t + 4) for t in pastlar], kalit=True)
    bola.qol('ch', (-22, -66), {0: (-22, -66), 100: (-22, -66)})
    bola.qol('ong', (22, -66))
    dasta = _dasta(A[0], A[1] - 2, -20) + _dasta(B[0], B[1] - 2, 20)
    return s.svg(soya(40, 46) + ona.chiz(qolsiz=('ong',)) + soya(292, 46) + ota.chiz(qolsiz=('ch',)) + orqa
                 + soya(BX, 26) + bola.chiz() + old + ona.qol_svg('ong') + ota.qol_svg('ch') + dasta)


def _yerdagi_arqon(x0, x1, y):
    d = f'M{x0} {y} Q{x0 + (x1 - x0) * 0.25:.0f} {y - 4} {(x0 + x1) / 2:.0f} {y} T{x1} {y}'
    return (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="5.5" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{ARQON}" stroke-width="3" stroke-linecap="round"/>'
            + _dasta(x0 - 4, y, 80) + _dasta(x1 + 4, y, 100))


@sahna('t_arqon', 1)
def t_arqon_1():
    """Arqon yerda yotadi. Bola uning ortida turadi va ustidan oldinga sakraydi, keyin orqaga — navbat bilan
    toʻrt marta. Ona yonida har qoʻnishda chapak chaladi."""
    s = Sahna(10)
    BX, AY, OLD = 206, YER + 6, 18                         # arqon chizigʻi; oldinga sakraganda bola shuncha pastga (bizga yaqin)
    ona = Ona(s, 58, k=0.86, holat='tik').qara(6, 3).kul(0, 99)
    bola = _bola(s, BX).qara(0, 3).kul(0, 99)
    sakrash = [(6, 1), (30, -1), (54, 1), (78, -1)]        # (boshlanish, yoʻnalish: 1 oldinga, -1 orqaga)
    yol, y = {0: (0, 0)}, 0
    for a, z in sakrash:
        y1 = y + z * OLD
        yol[a], yol[a + 2] = (0, y), (0, y + 2)
        yol[a + 5] = (0, (y + y1) / 2 - 20)
        yol[a + 9], yol[a + 11] = (0, y1 + 2), (0, y1)
        y = y1
    yol[100] = (0, 0)
    bola.qatlam('ogiz_ochiq', *[(a + 2, a + 9) for a, _ in sakrash], kalit=True)
    qol = {0: 'dam', 100: 'dam'}
    for a, _ in sakrash:
        qol[a + 1], qol[a + 5], qol[a + 10] = 'dam', None, 'dam'
    for yon, z in (('ch', -1), ('ong', 1)):
        q = {p: (v if v else (z * 34, -72)) for p, v in qol.items()}
        bola.qol(yon, (z * 34, -72), q)
    chap = [a + 10 for a, _ in sakrash]
    _chapaklar(ona, [(c - 4, c + 2, 1) for c in chap], y=-82, kalit='dam')
    old_or = [(0, 11), (35, 59), (83, 99.98)]               # bola arqon ortida: arqon uning oyogʻi ustidan
    arqon = _yerdagi_arqon(130, 286, AY)
    return s.svg(soya(58, 46) + ona.chiz() + arqon
                 + f'<g {s.sur((0, -12), yol)}>{soya(BX, 26)}{bola.chiz()}</g>'
                 + f'<g {s.korin(*old_or, kalit=False)}>{arqon}</g>' + _qarsak(s, ona, [c - 1 for c in chap], y=-82))


@sahna('t_arqon', 3)
def t_arqon_3():
    """Bola arqonni oʻzi aylantiradi: halqa ortidan tepaga koʻtariladi, oldidan tushadi, pastda bola sakraydi.
    Ona har sakrashni sanaydi: tepada 1, 2, 3, 4 raqamlari navbat bilan chiqadi."""
    s = Sahna(9)
    BX = 196
    ona = Ona(s, 60, k=0.86, holat='tik').qara(6, 1).kul(0, 99)
    bola = _bola(s, BX).qara(0, 4).kul(0, 99)
    qa, qb = (-33, -60), (33, -60)
    bola.qol('ch', qa, tomon='past')
    bola.qol('ong', qb, tomon='past')
    A, B = bola.sahnaga(*qa), bola.sahnaga(*qb)
    pastlar = [12.5, 37.5, 62.5, 87.5]
    D = YER - 3 - A[1]
    sakra = {0: T('none'), 100: T('none')}
    for t in pastlar:
        sakra.update({t - 5: T('none'), t - 3: T('translateY(2px)'), t: T('translateY(-14px)'), t + 4: T('none')})
    bstil = s.harakat(T('translateY(-14px)'), sakra)
    orqa, old = _arqon_aylana(s, A, B, D, 12.5, 25, tepa_k=1.95, keng=34)
    bola.qatlam('ogiz_ochiq', *[(t - 2, t + 4) for t in pastlar], kalit=True)
    for t in pastlar:
        ona.gapir(t, t + 6, qadam=3, kalit=False)
    raqamlar = ''
    for i, t in enumerate(pastlar):
        oxir = pastlar[i + 1] if i + 1 < len(pastlar) else 99
        raqamlar += f'<g {s.korin((t, oxir), kalit=(i == len(pastlar) - 1))}>{_raqam(i + 1, 112, 52, 24, eni=3.4)}</g>'
    dasta = _dasta(A[0], A[1] - 2, -10) + _dasta(B[0], B[1] - 2, 10)
    return s.svg(soya(60, 46) + ona.chiz() + f'<g {bstil}>{orqa}</g>' + soya(BX, 26)
                 + f'<g {bstil}>{bola.chiz(qolsiz=("ch", "ong"))}{old}{bola.qol_svg("ch")}{bola.qol_svg("ong")}{dasta}</g>'
                 + _ovoz(s, 92, 74, 1, [t + 1 for t in pastlar]) + raqamlar)


# ---------------- t_bogich: Bogʻich bogʻlashni oʻrganish ----------------
# Maket: tepadan koʻrinadigan oyoq kiyim (tumshugʻi pastda, ogʻzi tepada). Bogʻich bosqichlari:
# 0 boʻsh, 1 chalishtir, 2 tortish (tugun), 3 halqa, 4 aylantir, 5 tortish (kamalak tugun).

BOGICH = AQL
BG_TESHIK = [(-9, -22), (9, -22), (-9, -6), (9, -6), (-9, 10), (9, 10)]


def _oyoq_kiyim(fon=TANA_FON, k=1.0, maket=True):
    """Oyoq kiyim tepadan: (0, 0) — oʻrtasi, tumshugʻi pastda (y 44), ogʻzi tepada (y -40)."""
    tashqi = 'M0 47 C-25 47 -27 24 -25 4 C-23 -14 -20 -30 -16 -38 C-12 -46 12 -46 16 -38 C20 -30 23 -14 25 4 C27 24 25 47 0 47 Z'
    ogiz = 'M-12 -35 C-11 -42 11 -42 12 -35 C9 -31 -9 -31 -12 -35 Z'
    til = f'<path d="M-10 -28 L-11 16 Q0 21 11 16 L10 -28 Z" fill="{OQ if maket else KULRANG_OCH}" stroke="{SIYOH}" stroke-width="1.6"/>'
    teshik = ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.5"/>' for x, y in BG_TESHIK)
    ip = ''.join(_bg_ip(f'M{a[0]} {a[1]} L{b[0]} {b[1]}') for a, b in (((-9, 10), (9, -6)), ((9, 10), (-9, -6)), ((-9, -6), (9, -22)), ((9, -6), (-9, -22))))
    return (f'<g transform="scale({k})"><path d="{tashqi}" fill="{fon}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="{ogiz}" fill="{SIYOH}" opacity="0.12"/>{til}{teshik}{ip}</g>')


def _bg_ip(d):
    return (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{BOGICH}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


BG_BOSQICH = {
    0: ['M-9 -22 C-14 -24 -24 -20 -28 -8', 'M9 -22 C14 -24 24 -20 28 -8'],
    1: ['M-9 -22 C-6 -30 6 -38 16 -46', 'M9 -22 C6 -30 -6 -38 -16 -46'],
    2: ['M-9 -22 Q-3 -30 0 -30 Q-10 -36 -24 -44', 'M9 -22 Q3 -30 0 -30 Q10 -36 24 -44',
        'M-4 -29 Q0 -34 4 -29 Q0 -26 -4 -29 Z'],
    3: ['M-9 -22 Q-3 -30 0 -30 C-10 -32 -26 -40 -22 -50 C-18 -58 -6 -44 -2 -33', 'M9 -22 Q3 -30 0 -30 Q10 -36 24 -44'],
    4: ['M-9 -22 Q-3 -30 0 -30 C-10 -32 -26 -40 -22 -50 C-18 -58 -6 -44 -2 -33',
        'M9 -22 Q3 -30 0 -30 C6 -34 2 -42 -6 -40 C-10 -36 2 -32 8 -38 L16 -46'],
    5: ['M-9 -22 Q-3 -30 0 -30 C-10 -32 -26 -40 -24 -48 C-20 -56 -6 -40 0 -32',
        'M9 -22 Q3 -30 0 -30 C10 -32 26 -40 24 -48 C20 -56 6 -40 0 -32',
        'M-1 -31 C-6 -24 -12 -16 -14 -8', 'M1 -31 C6 -24 12 -16 14 -8'],
}
BG_UCHLAR = {0: ((-28, -8), (28, -8)), 1: ((16, -46), (-16, -46)), 2: ((-24, -44), (24, -44)), 3: ((-22, -50), (24, -44)),
             4: ((-22, -50), (16, -46)), 5: ((-24, -50), (24, -50))}


def _bg_bosqich(i, style=''):
    nat = ''.join(_bg_ip(d) for d in BG_BOSQICH[i] if not d.endswith('Z'))
    tugun = ''.join(f'<path d="{d}" fill="{BOGICH}" stroke="{SIYOH}" stroke-width="1.6"/>' for d in BG_BOSQICH[i] if d.endswith('Z'))
    if i >= 4:
        tugun += f'<ellipse cx="0" cy="-31" rx="4" ry="3.2" fill="{BOGICH}" stroke="{SIYOH}" stroke-width="1.6"/>'
    return f'<g {style}>{nat}{tugun}</g>'


BG_K = (1.5, 0.66)               # stolda yotgan maket: eni va (perspektivada) boʻyi masshtabi


BG_M = (240, 242)                # maket stolda
BG_LUPA = (158, 78)              # kattalashtirilgan koʻrinish (lupa)


def _lupa(s, m, r, ich, nishon):
    """Kattalashtirish doirasi: m — markazi, ich — (0, 0) atrofida chizilgan; nishon — qaysi joy kattalashtirilgan."""
    cid = s.yangi_id('lupa')
    (cx, cy), (nx, ny) = m, nishon
    a = math.atan2(ny - cy, nx - cx)
    ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
    return (f'<path d="M{ex:.1f} {ey:.1f} L{nx} {ny}" stroke="{SIYOH}" stroke-width="1.6" stroke-dasharray="3 4" stroke-linecap="round" opacity="0.6"/>'
            f'<circle cx="{nx}" cy="{ny}" r="3" fill="{SIYOH}" opacity="0.6"/>'
            f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{OQ}"/>'
            f'<g clip-path="url(#{cid})"><g transform="translate({cx} {cy})">{ich}</g></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SIYOH}" stroke-width="2.5"/>')


def _bg_stolda(x, y, ich):
    return f'<g transform="translate({x} {y}) scale({BG_K[0]} {BG_K[1]})">{ich}</g>'


def _bg_sahna(s, bosqichlar, kalit_i, qol_kalit_t, ona_gap=(), sanoq=False):
    """Stol (yuqoridan biroz koʻrinadi) ortida ona va bola; maket bola oldida yotadi. bosqichlar: [(i, a, b)] —
    i-bosqich a..b oraligʻida koʻrinadi; bola qoʻllari shu bosqich ip uchlarida. sanoq: onaning pufagida
    besh nuqta, har bosqichda bittasi yonadi (bosqichlarni sanab aytish)."""
    ona, bola = _sy_odamlar(s, BX=256, OX=58)
    MX, MY = BG_M
    uch = lambda i, j: (MX + BG_UCHLAR[i][j][0] * BG_K[0], MY + BG_UCHLAR[i][j][1] * BG_K[1])
    yol = {'ch': {}, 'ong': {}}
    for i, a, b in bosqichlar:
        for j, yon in ((0, 'ch'), (1, 'ong')):
            yol[yon][a + 1] = yol[yon][b - 1] = uch(i, j)
    for yon in yol:
        yol[yon][0] = yol[yon][min(yol[yon])]
        yol[yon][100] = yol[yon][max(yol[yon])]
        kal = min(yol[yon].items(), key=lambda kv: abs(kv[0] - qol_kalit_t))[1]
        _qol_yoli(bola, yon, kal, yol[yon])
    ich = ''.join(_bg_bosqich(i, s.korin((a, b), kalit=(i == kalit_i))) for i, a, b in bosqichlar)
    maket = _bg_stolda(MX, MY, _oyoq_kiyim() + ich)
    maket += _lupa(s, BG_LUPA, 46, f'<g transform="translate(0 {37 * 1.7:.1f}) scale(1.7)">{_oyoq_kiyim() + ich}</g>', (MX - 6, MY - 12))
    ona.qol('ong', _koz_ostida(ona, 'ong', (126, 232)), tomon='past')
    ona.qara(8, 5).kul(0, 99)
    bola.qara(-2, 8).kul(0, 99)
    for a, b in ona_gap:
        ona.gapir(a, b, qadam=3.5, kalit=False)
    return ona, bola, maket


@sahna('t_bogich', 1)
def t_bogich_1():
    """Stol ustida karton maket (oyoq kiyim tepadan, bogʻichi boʻsh). Bola ikki ip uchini ushlab, ularni
    chalishtiradi, keyin tortib tugun qiladi; soʻng boshidan. Ona yonida kuzatib, maqtaydi."""
    s = Sahna(12)
    ona, bola, maket = _bg_sahna(s, [(0, 0, 22), (1, 22, 52), (2, 52, 99.98)], 1, 40, ona_gap=((56, 66), (84, 94)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + maket
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(206, 200, 0.6), (290, 196, 0.6)], 86, 98))


@sahna('t_bogich', 2)
def t_bogich_2():
    """Besh bosqichni sanab aytish: chalishtir — tortish — halqa — aylantir — tortish. Har bosqichda ona aytadi,
    bola bajaradi (lupada kattaroq), oʻrtada besh nuqtadan bittasi yonadi; oxirida kamalak tugun tayyor."""
    s = Sahna(15)
    vaqt = [(0, 0, 8), (1, 8, 24), (2, 24, 40), (3, 40, 56), (4, 56, 72), (5, 72, 99.98)]
    ona, bola, maket = _bg_sahna(s, vaqt, 5, 90, ona_gap=[(a, a + 8) for _, a, _ in vaqt[1:]])
    bola.kul(0, 8, 76, 99)
    nuqta = ''
    for i, (_, a, _) in enumerate(vaqt[1:]):
        x = 122 + i * 18
        nuqta += (f'<circle cx="{x}" cy="150" r="6.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
                  f'<circle cx="{x}" cy="150" r="6.5" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" {s.korin((a, 99.98))}/>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + maket + nuqta
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(110, 50, 0.7), (206, 46, 0.7)], 76, 96))


def _poyabzal_yon(x, y, z=1, k=1.0, bant=''):
    """Oyoq kiyim yon tomondan: (x, y) — tagining tovon tomoni, z=1 tumshugʻi oʻngga. bant: bogʻich tuguni uslubi."""
    d = (f'M0 0 L{z * 30} 0 Q{z * 34} 0 {z * 33} -5 Q{z * 30} -11 {z * 18} -13 L{z * 9} -17 Q{z * 3} -19 {z * 1} -16 '
         f'L0 -6 Z')
    ip = ''.join(f'<path d="M{z * a} {b} L{z * (a + 5)} {b + 3}" stroke="{BOGICH}" stroke-width="2.2" stroke-linecap="round"/>'
                 for a, b in ((10, -16), (14, -14)))
    tugun = (f'<g {bant}><path d="M{z * 9} -17 q{z * -8} -9 {z * -6} -2 Z M{z * 9} -17 q{z * 9} -9 {z * 7} -1 Z" fill="none" stroke="{SIYOH}" '
             f'stroke-width="3.8" stroke-linejoin="round"/><path d="M{z * 9} -17 q{z * -8} -9 {z * -6} -2 Z M{z * 9} -17 q{z * 9} -9 {z * 7} -1 Z" '
             f'fill="none" stroke="{BOGICH}" stroke-width="2" stroke-linejoin="round"/></g>') if bant else ''
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="{d}" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-1 -3 H{z * 32}" stroke="{OQ}" stroke-width="3" stroke-linecap="round"/>{ip}{tugun}</g>')


@sahna('t_bogich', 3)
def t_bogich_3():
    """Ertalab (derazada quyosh chiqadi) bola gilamchada oʻtirib, oyogʻidagi oyoq kiyimini oʻzi bogʻlaydi: lupada
    besh bosqich ketma-ket, oxirida kamalak tugun. Bola onaga qarab kuladi, ona eshik oldida mamnun."""
    s = Sahna(15)
    BX = 196
    ona = Ona(s, 48, k=0.86, holat='tik').qara(6, 4).kul(0, 99)
    bola = _bola(s, BX, y=YER + 50).kul(76, 99)
    bola.qism('oyoq_ch', 'opacity="0"').qism('oyoq_ong', 'opacity="0"')
    bola.qara(4, 9, yol={0: (4, 9), 74: (4, 9), 78: (-8, 2), 100: (-8, 2)})
    bola.bosh(0, {0: 0, 74: 0, 78: -6, 100: -6})
    sw = KONTUR
    oyoq = (kapsula(BX - 9, YER + 2, BX - 34, YER + 8, 15, TERI, sw) + _poyabzal_yon(BX - 32, YER + 14, z=-1, k=0.9)
            + kapsula(BX + 9, YER + 2, BX + 26, YER - 30, 15, TERI, sw) + kapsula(BX + 26, YER - 30, BX + 14, YER - 6, 13, TERI, sw))
    uchlar = [(0, 0, 10), (1, 10, 26), (2, 26, 42), (3, 42, 56), (4, 56, 70), (5, 70, 99.98)]
    tufli = _poyabzal_yon(BX + 4, YER + 4, z=1, k=1.0, bant=s.korin((70, 99.98)))
    shx, shy = BX + 14, YER - 13                                         # bogʻich joyi (kaftlar shu yerda)
    for yon, z in (('ch', -1), ('ong', 1)):
        yol = {}
        for i, a, b in uchlar:
            d = 3 + (i % 2) * 4
            yol[a + 1] = (shx + z * d, shy - 2 - (i % 3) * 2)
            yol[b - 2] = (shx + z * (d + 3), shy - (i % 2) * 3)
        yol[0], yol[100] = yol[min(yol)], (shx + z * 9, shy + 2)
        yol[76], yol[80] = (shx + z * 9, shy + 2), (shx + z * 9, shy + 2)
        _qol_yoli(bola, yon, (shx + z * 9, shy + 2), yol)
    ich = ''.join(_bg_bosqich(i, s.korin((a, b), kalit=(i == 5))) for i, a, b in uchlar)
    lupa = _lupa(s, (282, 132), 40, f'<g transform="translate(0 {37 * 1.6:.1f}) scale(1.6)">{_oyoq_kiyim(fon=ANOR) + ich}</g>', (shx + 2, shy - 4))
    quyosh = _quyosh(132, 58, r=11, style=s.sur((0, 0), {0: (0, 16), 30: (0, 0), 100: (0, 0)}))
    deraza_ = deraza(150, 108, 84, 80)
    cid = s.yangi_id('deraza')
    oyna = (f'<clipPath id="{cid}"><rect x="108" y="28" width="84" height="80" rx="4"/></clipPath>'
            f'<g clip-path="url(#{cid})">{quyosh}</g>')
    return s.svg(deraza_ + oyna + soya(48, 46) + ona.chiz() + gilam(BX + 4, YER + 6, 170, 34, rang=QALB_FON)
                 + bola.chiz(qolsiz=('ch', 'ong')) + oyoq + tufli + bola.qol_svg('ch') + bola.qol_svg('ong') + lupa
                 + f'<g {s.pop(82, 99)}>{yurak(96, 70, 1.2)}</g>' + chaqna(s, [(250, 182, 0.6), (318, 86, 0.6)], 72, 92))


# ---------------- t_besh_tosh: Besh tosh ----------------
# Polda (gilam, yuqoridan biroz koʻrinadi) ona va bola oʻtiradi. Har tosh uch koʻrinishda: kaftda, polda, havoda.

BT_RANG = [KULRANG_OCH, AQL_FON, TANA_FON, JAMIYAT_FON, MUHIT_FON]   # silliq toshlar (tokenlardan)
BT_POL = [(176, 234), (200, 252), (222, 232), (246, 250), (198, 220)]


def _tosh(i=0, k=1.35):
    return (f'<ellipse rx="{6.2 * k:.1f}" ry="{4.8 * k:.1f}" fill="{BT_RANG[i % 5]}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M{-2.6 * k:.1f} {-1.8 * k:.1f} q{1.5 * k:.1f} {-1.2 * k:.1f} {3 * k:.1f} {-0.6 * k:.1f}" stroke="{OQ}" stroke-width="1.4" stroke-linecap="round" fill="none"/>')


def _chaqaloq_yuz(k=1.0):
    """Pufak uchun: chaqaloq yuzi (bitta jingalak soch, soʻrgʻich)."""
    return (f'<g transform="scale({k})"><circle r="12" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M-2 -12 q-1 -6 4 -5 q3 1 0 3" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<circle cx="-4" cy="-1" r="1.5" fill="{SIYOH}"/><circle cx="4" cy="-1" r="1.5" fill="{SIYOH}"/>'
            f'<ellipse cx="0" cy="6" rx="4.5" ry="3" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.4"/></g>')


def _bt_ogohlik():
    """Xavfsizlik: kichkintoy va mayda toshlar — taqiq belgisi ostida."""
    toshlar = ''.join(f'<g transform="translate({x} {y})">{_tosh(i, 0.9)}</g>' for i, (x, y) in enumerate(((10, 4), (18, -3), (21, 6))))
    return (f'<g transform="translate(-6 0)">{_chaqaloq_yuz(1.0)}</g>{toshlar}'
            f'<g transform="translate(4 0) scale(0.5)">{taqiq(0, 0, 40)}</g>')


def _pol():
    """Gilam: usti yuqoridan biroz koʻrinadi (stol oʻrnida)."""
    return (f'<rect x="-4" y="{SY_ORQA}" width="{ENI + 8}" height="{BOYI - SY_ORQA + 4}" fill="{QALB_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            + ''.join(f'<path d="M-4 {y} H{ENI + 4}" stroke="{QALB}" stroke-width="3" opacity="0.6"/>' for y in (214, 272)))


def _bt_toshlar(s, bola, holat, kalit):
    """holat: har tosh uchun [(tur, a, b, qoʻshimcha)] — tur: 'kaft' (kaftda, siljish), 'pol' (polda, joyi),
    'havo' (havoda, {foiz: (x, y)}). kalit: har tosh uchun kalit holatdagi tur indeksi."""
    nat_kaft, nat_ost = '', ''
    for i, qismlar in enumerate(holat):
        for j, (tur, a, b, q) in enumerate(qismlar):
            k_ = kalit[i] == j
            st = s.korin((a, b), kalit=k_)
            if tur == 'kaft':
                nat_kaft += bola.kaftda('ch', f'<g {st}><g transform="translate({q[0]} {q[1]})">{_tosh(i)}</g></g>')
            elif tur == 'pol':
                nat_ost += f'<g {st}><g transform="translate({q[0]} {q[1]})">{_tosh(i)}</g></g>'
            else:
                yol, kal = q
                nat_kaft += f'<g {st}><g {s.sur(kal, yol, ease="linear")}>{_tosh(i)}</g></g>'
    return nat_ost, nat_kaft


def _otish_yoli(A, B, a, b, tepa):
    """Otilgan tosh: A dan tepaga (y = tepa), soʻng B ga tushadi (tezlanish bilan)."""
    yol = {}
    for j in range(9):
        u = j / 8
        x = A[0] + (B[0] - A[0]) * u
        # parabola: u=0 da A, u=0.5 da tepa, u=1 da B
        y = (1 - u) * (1 - 2 * u) * A[1] + 4 * u * (1 - u) * tepa + u * (2 * u - 1) * B[1]
        yol[round(a + (b - a) * u, 2)] = (round(x, 1), round(y, 1))
    return yol


def _bt_odamlar(s):
    ona, bola = _sy_odamlar(s, BX=262, OX=56)
    ona.qol('ong', _koz_ostida(ona, 'ong', (120, 236)), tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (304, 240)), tomon='past')
    return ona, bola


@sahna('t_besh_tosh', 1)
def t_besh_tosh_1():
    """Avval ona eslatadi (pufakda: kichkintoy va mayda tosh — taqiq belgisi). Soʻng bola kaftidagi besh toshni
    gilamga sochadi, bittasini oladi va havoga otib, qaytib ilib oladi."""
    s = Sahna(14)
    ona, bola = _bt_odamlar(s)
    e = lambda v: bola.sahnaga(*_koz_ostida(bola, 'ch', v))
    H0, PAST = e((208, 192)), e((198, 206))
    F0 = BT_POL[0]
    ol = e((F0[0] + 2, F0[1] - 4))
    tepa_q = e((206, 176))
    hy = {0: H0, 32: H0, 35: PAST, 38: H0, 44: H0, 48: ol, 51: ol, 55: H0, 58: PAST, 61: tepa_q, 66: tepa_q, 78: H0, 81: (H0[0], H0[1] + 4), 84: H0, 100: H0}
    bola.qol('ch', bola.mahalliy(*tepa_q), {t: bola.mahalliy(*v) for t, v in hy.items()}, tomon='past')
    tutam = [(-7, -5), (3, -8), (8, -2), (-3, 1), (5, 4)]
    holat, kalit = [], []
    for i, F in enumerate(BT_POL):
        sochish = (_otish_yoli(PAST, F, 35, 41 + i, min(PAST[1], F[1]) - 18 - i * 3), F)
        if i == 0:
            otish = (_otish_yoli(tepa_q, H0, 61, 78, 62), (H0[0] - 2, 62))
            holat.append([('kaft', 0, 35, tutam[i]), ('havo', 35, 41, sochish), ('pol', 41, 48, F), ('kaft', 48, 61, (0, -3)),
                          ('havo', 61, 78, otish), ('kaft', 78, 99.98, (0, -3))])
            kalit.append(4)
        else:
            holat.append([('kaft', 0, 35, tutam[i]), ('havo', 35, 41 + i, sochish), ('pol', 41 + i, 99.98, F)])
            kalit.append(2)
    ost, ust = _bt_toshlar(s, bola, holat, kalit)
    ona.qara(10, 4).kul(0, 99).gapir(4, 26, qadam=4, kalit=False)
    bola.qara(-4, 4, yol={0: (-6, 2), 56: (-4, 6), 62: (-2, -10), 70: (-2, -10), 78: (-2, 2), 100: (-6, 2)}).kul(80, 99)
    p = pufak(150, 46, 82, 52, dum=(-50, 46), ich=_bt_ogohlik(), style=s.mayin((2, 32), kalit=False))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _pol() + ost + ona.qol_svg('ong')
                 + bola.qol_svg('ong') + bola.qol_svg('ch') + ust + p + chaqna(s, [(230, 160, 0.6), (296, 150, 0.6)], 80, 94))


BT_KAFT = [(0, -5), (-7, 1), (7, 2), (-2, 4), (4, -1)]       # toshlar kaftda (A tosh — 0)


def _bt_qol(bola, tsikllar, tepa=40):
    """Otish-olish-ilish tsikllari uchun qoʻl yoʻli va A toshning holatlari. tsikllar: [(otish, ilish, joy)] — joy:
    poldan olinadigan toshlar oʻrtasi. Qaytaradi: (qoʻl yoʻli {foiz: sahna nuqtasi}, A holatlari, olish paytlari)."""
    e = lambda v: bola.sahnaga(*_koz_ostida(bola, 'ch', v))
    H0, PAST, TEPA = e((210, 196)), e((206, 206)), e((208, 180))
    hy = {0: H0}
    a_holat, olishlar, oldingi = [], [], 0
    for ot, il, (cx, cy) in tsikllar:
        ol = e((cx + 2, cy - 4))
        olish = round(ot + (il - ot) * 0.42, 2)
        hy.update({ot - 4: H0, ot - 2: PAST, ot: TEPA, ot + 3: TEPA, olish - 2: ol, olish + 2: ol, il - 5: H0, il: (H0[0], H0[1] + 4),
                   il + 3: H0})
        yol = _otish_yoli(TEPA, (H0[0], H0[1] + 4), ot, il, tepa)
        a_holat += [('kaft', oldingi, ot, BT_KAFT[0]), ('havo', ot, il, (yol, (TEPA[0], tepa)))]
        olishlar.append(olish)
        oldingi = il
    a_holat.append(('kaft', oldingi, 99.98, BT_KAFT[0]))
    hy[100] = H0
    return hy, a_holat, olishlar


@sahna('t_besh_tosh', 2)
def t_besh_tosh_2():
    """Bola bitta toshni havoga otadi; u tushguncha qoʻli gilamdan bitta toshni oladi va qaytib, tushayotgan toshni
    ilib oladi. Ikki marta (birinchi, keyin ikkinchi tosh). Ona chapak chaladi."""
    s = Sahna(13)
    ona, bola = _bt_odamlar(s)
    hy, a_holat, ol = _bt_qol(bola, [(8, 36, BT_POL[1]), (46, 74, BT_POL[2])])
    holat = [a_holat, [('pol', 0, ol[0], BT_POL[1]), ('kaft', ol[0], 99.98, BT_KAFT[1])],
             [('pol', 0, ol[1], BT_POL[2]), ('kaft', ol[1], 99.98, BT_KAFT[2])], [('pol', 0, 99.98, BT_POL[3])], [('pol', 0, 99.98, BT_POL[4])]]
    ost, ust = _bt_toshlar(s, bola, holat, [1, 0, 0, 0, 0])
    kal = min(hy.items(), key=lambda kv: abs(kv[0] - 21))[1]
    bola.qol('ch', bola.mahalliy(*kal), {t: bola.mahalliy(*v) for t, v in sorted(hy.items())}, tomon='past')
    bola.qara(-4, 4, yol={0: (-6, 4), 8: (-2, -10), 14: (-4, 8), 24: (-2, -8), 36: (-6, 4), 46: (-2, -10), 52: (-4, 8), 62: (-2, -8),
                          74: (-6, 4), 100: (-6, 4)}).kul(76, 99)
    ona.qara(10, 2).kul(0, 99).gapir(78, 88, qadam=3, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _pol() + ost + ona.qol_svg('ong')
                 + bola.qol_svg('ong') + bola.qol_svg('ch') + ust + chaqna(s, [(226, 150, 0.6), (300, 146, 0.6)], 76, 92))


@sahna('t_besh_tosh', 3)
def t_besh_tosh_3():
    """Qiyinroq: avval yonma-yon ikki toshni birga oladi (gilam ustida «2»), keyin toshlar yana sochiladi va
    uchtasini birga oladi («3»). Har safar havodagi toshni ilib oladi."""
    s = Sahna(14)
    ona, bola = _bt_odamlar(s)
    J1 = {1: (194, 246), 2: (208, 250), 3: (240, 232), 4: (174, 226)}
    J2 = {1: (198, 248), 2: (212, 251), 3: (206, 238), 4: (174, 226)}
    m = lambda J, ix: (sum(J[i][0] for i in ix) / len(ix), sum(J[i][1] for i in ix) / len(ix))
    hy, a_holat, ol = _bt_qol(bola, [(6, 34, m(J1, (1, 2))), (54, 82, m(J2, (1, 2, 3)))])
    R = 47                                                        # qayta sochish
    holat = [a_holat]
    for i in (1, 2, 3, 4):
        h = []
        if i in (1, 2):
            h += [('pol', 0, ol[0], J1[i]), ('kaft', ol[0], R, BT_KAFT[i])]
        else:
            h += [('pol', 0, R, J1[i])]
        if i in (1, 2, 3):
            h += [('pol', R, ol[1], J2[i]), ('kaft', ol[1], 99.98, BT_KAFT[i])]
        else:
            h += [('pol', R, 99.98, J2[i])]
        holat.append(h)
    ost, ust = _bt_toshlar(s, bola, holat, [3, 2, 2, 2, 1])
    kal = min(hy.items(), key=lambda kv: abs(kv[0] - (ol[1] - 1)))[1]
    bola.qol('ch', bola.mahalliy(*kal), {t: bola.mahalliy(*v) for t, v in sorted(hy.items())}, tomon='past')
    bola.qara(-4, 6, yol={0: (-6, 4), 6: (-2, -10), 12: (-4, 8), 22: (-2, -8), 34: (-6, 4), 54: (-2, -10), 60: (-4, 8), 70: (-2, -8),
                          82: (-6, 4), 100: (-6, 4)}).kul(36, 46, 84, 99)
    ona.qara(10, 3).kul(0, 99).gapir(36, 44, qadam=3, kalit=False).gapir(84, 94, qadam=3, kalit=False)
    belgi = (f'<g {s.korin((ol[0] - 1, R - 2), kalit=False)}><g {s.pop(ol[0] - 1, R - 2, kalit=False)}>{_raqam(2, 162, 150, 22, eni=3.4)}</g></g>'
             f'<g {s.korin((ol[1] - 1, 99.98))}><g {s.pop(ol[1] - 1, 99.98)}>{_raqam(3, 162, 150, 22, eni=3.4)}</g></g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _pol() + ost + ona.qol_svg('ong')
                 + bola.qol_svg('ong') + bola.qol_svg('ch') + ust + belgi)


# ---------------- t_arqon_tortish: Arqon tortish ----------------
# Maysada (yumshoq yer) ikki jamoa: chapda ona va bola, oʻngda qiz va ota. Arqon oʻrtasida lenta, yerda oʻrta chiziq.

AT_Y = 192                       # arqon balandligi
AT_O = 166                       # oʻrta chiziq
AT_X = {'ona': 44, 'bola': 110, 'qiz': 222, 'ota': 288}


def _maysa():
    tup = ''.join(f'<path d="M{x} {y} l-3 -7 M{x} {y} l0 -9 M{x} {y} l3 -7" stroke="{MUHIT}" stroke-width="2" stroke-linecap="round"/>'
                  for x, y in ((18, 276), (70, 284), (132, 272), (204, 284), (252, 274), (312, 282), (96, 266), (290, 264)))
    return f'<rect x="-4" y="{YER - 10}" width="{ENI + 8}" height="{BOYI - YER + 14}" fill="{MUHIT_FON}"/>{tup}'


def _orta_chiziq(x=AT_O):
    return f'<path d="M{x} {YER - 6} L{x} {BOYI}" stroke="{OQ}" stroke-width="4" stroke-dasharray="7 5" stroke-linecap="round"/>'


def _at_arqon(x0=14, x1=316, lenta_st=''):
    d = f'M{x0} {AT_Y} L{x1} {AT_Y}'
    lenta = (f'<g {lenta_st}><path d="M{AT_O} {AT_Y} l-6 16 l6 -4 l6 4 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
             f'<circle cx="{AT_O}" cy="{AT_Y}" r="4.5" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.8"/></g>')
    return (f'<path d="{d}" stroke="{SIYOH}" stroke-width="7.5" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{TANA}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{SIYOH}" stroke-width="1" stroke-dasharray="3 5" opacity="0.35"/>{lenta}')


def _at_jamoalar(s):
    ona = Ona(s, AT_X['ona'], k=0.9, holat='tik')
    bola = _bola(s, AT_X['bola'])
    qiz = _ortoq(s, AT_X['qiz'])
    ota = Ota(s, AT_X['ota'], k=0.9)
    return ona, bola, qiz, ota


def _at_ushla(odam, z, dx=None, kalit_dx=0, ofset=(10, 30)):
    """Ikki qoʻl arqonda, oʻrta tomonda (z=1 oʻngda). dx: {foiz: siljish} — arqon bilan birga."""
    x = odam.x
    for yon, o in (('ch', ofset[0] if z > 0 else -ofset[1]), ('ong', ofset[1] if z > 0 else -ofset[0])):
        nuq = lambda d: _koz_ostida(odam, yon, (x + o + d, AT_Y))
        odam.qol(yon, nuq(kalit_dx), {t: nuq(v) for t, v in dx.items()} if dx else None, tomon='past')


def _qol_mushti(oralgan=False):
    """Pufak uchun: arqonni ushlagan musht (oralgan=True — arqon qoʻlga oʻralgan)."""
    arqon = (f'<path d="M-22 0 H22" stroke="{SIYOH}" stroke-width="6" stroke-linecap="round"/>'
             f'<path d="M-22 0 H22" stroke="{TANA}" stroke-width="3.4" stroke-linecap="round"/>')
    musht = (f'<rect x="-8" y="-9" width="16" height="17" rx="6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.8"/>'
             + ''.join(f'<path d="M-6 {y} H5" stroke="{SIYOH}" stroke-width="1.2" opacity="0.6"/>' for y in (-3, 2))
             + f'<path d="M-3 8 L-4 16 M3 8 L4 16" stroke="{SIYOH}" stroke-width="1.8"/>')
    oram = ''
    if oralgan:
        oram = ''.join(f'<path d="M{x} -11 C{x + 9} -10 {x + 9} 12 {x} 12" fill="none" stroke="{SIYOH}" stroke-width="5.6"/>'
                       f'<path d="M{x} -11 C{x + 9} -10 {x + 9} 12 {x} 12" fill="none" stroke="{TANA}" stroke-width="3.2"/>' for x in (-4, 2))
    return f'<g transform="translate(0 -2)">{arqon}{musht}{oram}</g>'


@sahna('t_arqon_tortish', 1)
def t_arqon_tortish_1():
    """Maysada ikki jamoa arqonni ikki uchidan ushlab turadi; oʻrtasiga lenta bogʻlanadi (paydo boʻladi),
    yerda oʻrta chiziq chiziladi. Ona eslatadi: arqonni mushtda ushlash mumkin, qoʻlga oʻrash — yoʻq."""
    s = Sahna(13)
    ona, bola, qiz, ota = _at_jamoalar(s)
    for odam, z in ((ona, 1), (bola, 1), (qiz, -1), (ota, -1)):
        _at_ushla(odam, z)
        odam.kul(0, 99).qara(5 * z, 2)
    ona.gapir(42, 66, qadam=4, kalit=False)
    bola.qara(-6, -4, yol={0: (6, 2), 40: (6, 2), 44: (-6, -4), 80: (-6, -4), 84: (6, 2), 100: (6, 2)})
    lenta = s.pop(8, 99.98)
    chiziq = f'<g {s.mayin((18, 99.98), otish=4)}>{_orta_chiziq()}</g>'
    gap = _gap(_lavha(_qol_mushti() + f'<g transform="translate(13 -12)">{_belgi_tasdiq(0.8)}</g>', 44, 38),
               _lavha(_qol_mushti(True) + f'<g transform="translate(0 0) scale(0.42)">{taqiq(0, 0, 40)}</g>', 44, 38), oraliq=52)
    p = pufak(132, 36, 112, 56, dum=(-70, 58), ich=gap, style=s.mayin((40, 94), kalit=True))
    return s.svg(_maysa() + chiziq + soya(AT_X['ona'], 44) + ona.chiz(qolsiz=('ch', 'ong')) + soya(AT_X['ota'], 46) + ota.chiz(qolsiz=('ch', 'ong'))
                 + soya(AT_X['bola'], 26) + bola.chiz(qolsiz=('ch', 'ong')) + soya(AT_X['qiz'], 26) + qiz.chiz(qolsiz=('ch', 'ong'))
                 + _at_arqon(lenta_st=lenta)
                 + ''.join(o.qol_svg('ch') + o.qol_svg('ong') for o in (ona, bola, qiz, ota)) + p)


def _at_sahna(s, dx, egil=None, kalit_dx=0):
    """Toʻrt kishi arqonni ushlab turadi; dx: {foiz: arqon siljishi}. egil: {foiz: burchak} — bolalar orqaga
    tortilib ogʻadi (chap jamoa chapga, oʻng jamoa oʻngga)."""
    ona, bola, qiz, ota = _at_jamoalar(s)
    for odam, z in ((ona, 1), (bola, 1), (qiz, -1), (ota, -1)):
        _at_ushla(odam, z, dx, kalit_dx)
        odam.qara(5 * z, 2)
    if egil:
        k0 = egil.get('kalit', 0)
        e = {t: v for t, v in egil.items() if t != 'kalit'}
        bola.qism('tana', s.bur(-k0, {t: -v for t, v in e.items()}, nuqta=(0, -46)))
        qiz.qism('tana', s.bur(k0, e, nuqta=(0, -46)))
        ona.egil(-k0 * 0.6, {t: -v * 0.6 for t, v in e.items()})
    return ona, bola, qiz, ota


def _at_chiz(s, ona, bola, qiz, ota, arqon_st, lenta_st='', qoshimcha=''):
    return (soya(AT_X['ona'], 44) + ona.chiz(qolsiz=('ch', 'ong')) + soya(AT_X['ota'], 46) + ota.chiz(qolsiz=('ch', 'ong'))
            + soya(AT_X['bola'], 26) + bola.chiz(qolsiz=('ch', 'ong')) + soya(AT_X['qiz'], 26) + qiz.chiz(qolsiz=('ch', 'ong'))
            + f'<g {arqon_st}>{_at_arqon(lenta_st=lenta_st)}</g>' + qoshimcha
            + ''.join(o.qol_svg('ch') + o.qol_svg('ong') for o in (ona, bola, qiz, ota)))


@sahna('t_arqon_tortish', 2)
def t_arqon_tortish_2():
    """Ishora: ona sanaydi — tepada 1, 2, 3 chiqadi. «Uch» da hamma tortadi: bolalar orqaga ogʻadi, arqon u yoq-bu
    yoqqa biroz siljiydi, yuzlarda zoʻr berish."""
    s = Sahna(11)
    dx = {0: 0, 40: 0, 46: -4, 52: 3, 58: -5, 64: 2, 70: -4, 76: 3, 82: -3, 88: 2, 94: 0, 100: 0}
    eg = {'kalit': 7, 0: 0, 38: 0, 44: 7, 94: 7, 98: 0, 100: 0}
    ona, bola, qiz, ota = _at_sahna(s, dx, eg, kalit_dx=-4)
    for i, o in enumerate((ona, bola, qiz, ota)):
        o.kul(0, 38).qis(44, 94)
    ona.gapir(4, 12, qadam=3, kalit=False).gapir(16, 24, qadam=3, kalit=False).gapir(28, 38, qadam=3, kalit=False)
    raq = ''.join(f'<g {s.korin((4 + i * 12, 16 + i * 12 if i < 2 else 46), kalit=(i == 2))}><g {s.pop(4 + i * 12, 16 + i * 12 if i < 2 else 46)}>'
                  f'{_raqam(i + 1, AT_O, 86, 30, eni=4)}</g></g>' for i in range(3))
    arqon_st = s.sur((-4, 0), {t: (v, 0) for t, v in dx.items()})
    return s.svg(_maysa() + _orta_chiziq() + _at_chiz(s, ona, bola, qiz, ota, arqon_st) + raq
                 + _ovoz(s, 92, 86, 1, [6, 18, 30]))


@sahna('t_arqon_tortish', 3)
def t_arqon_tortish_3():
    """Chap jamoa asta-sekin tortib oladi: hammasi chapga siljiydi, lenta oʻrta chiziqdan oʻtadi. Shunda bola
    qoʻllarini koʻtarib sakraydi, ona kuladi; qiz va ota ham kulib chapak chaladi."""
    s = Sahna(12)
    DX, X0 = -14, 8                                       # boshida lenta chiziqdan oʻngda, oxirida chapda
    sil = {0: X0, 8: X0, 16: 0, 20: 2, 30: -6, 34: -4, 46: -11, 56: DX, 100: DX}
    ona, bola, qiz, ota = _at_sahna(s, None, {'kalit': 0, 0: 0, 6: 7, 54: 7, 60: 0, 100: 0})
    for o in (ona, bola, qiz, ota):
        o.qis(8, 54).kul(58, 99)
    # bola va qiz arqonni qoʻyib yuboradi
    for yon, z in (('ch', -1), ('ong', 1)):
        k, _ = bola._kaft[yon]
        bola.qol(yon, k, {0: k, 58: k, 63: (z * 30, -118), 70: (z * 34, -110), 76: (z * 30, -118), 99: (z * 30, -118), 100: k})
    bola.qism('butun', s.sakra(64, 76, dy=-12, eni=4)).qatlam('ogiz_ochiq', (60, 96), kalit=True)
    kq = qiz._kaft
    _chapaklar(qiz, [(64, 90, 4)], y=-84, kalit='birga', ust={'ch': {0: kq['ch'][0], 58: kq['ch'][0]}, 'ong': {0: kq['ong'][0], 58: kq['ong'][0]}})
    ona.gapir(60, 72, qadam=3, kalit=False)
    hammasi = s.sur((DX, 0), {t: (v, 0) for t, v in sil.items()})
    ich = _maysa() + _orta_chiziq(AT_O - 8) + f'<g {hammasi}>' + _at_chiz(s, ona, bola, qiz, ota, '') + _qarsak(s, qiz, _chapak_vaqt(64, 90, 4), y=-84) + '</g>'
    return s.svg(ich + chaqna(s, [(40, 70, 0.7), (118, 58, 0.7)], 62, 96))


# ---------------- a_robot: Robot tili ----------------
# Soʻz yozilmaydi: har tovush — rangli boʻlakcha. Robot tovushlarni alohida-alohida, pauza bilan aytadi;
# topuvchi ularni bitta soʻzga birlashtiradi (boʻlakchalar yaqinlashib, bitta kapsulaga aylanadi) — chiroq yonadi.

RB_RANG = [AQL, QUYOSH, QALB, MUHIT, JAMIYAT, TANA]
RB_B = 22                        # boʻlakcha oʻlchami


def _tovush_blok(i):
    r = RB_RANG[i % len(RB_RANG)]
    return (f'<rect x="{-RB_B / 2}" y="{-RB_B / 2}" width="{RB_B}" height="{RB_B}" rx="4" fill="{r}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="-3.5" y="-3.5" width="7" height="7" rx="1.5" fill="{OQ}" opacity="0.7"/>')


def _antenna(odam, tepa, eni=12):
    """Robot oʻyini uchun boshga taqiladigan karton antenna (ikki tayoqcha, uchida shar)."""
    return ''.join(f'<path d="M{z * eni} {tepa + 6} L{z * (eni + 6)} {tepa - 14}" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/>'
                   f'<circle cx="{z * (eni + 6)}" cy="{tepa - 17}" r="4.5" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2"/>' for z in (-1, 1))


def _soz_boʻlak(s, og, joy, vaqtlar, birlash, soz_x, y, oxir=96, kalit=True, rang0=0):
    """Tovush boʻlakchalari: og — gapiruvchining ogʻzi (sahna), joy — birinchi boʻlak oʻrni (x, y), boʻlaklar
    oraligʻi 30 px. vaqtlar — har boʻlak chiqadigan payt. birlash — (a, b): boʻlaklar soz_x atrofida yonma-yon
    yigʻiladi va kapsula paydo boʻladi. Qaytaradi SVG."""
    nat = ''
    nb = len(vaqtlar)
    a, b = birlash
    for i, t in enumerate(vaqtlar):
        p = (joy[0] + i * 30, joy[1])
        q = (soz_x - (nb - 1) * RB_B / 2 + i * RB_B, y)
        yol = {0: og, t: og, t + 4: p, a: p, b: q, 100: q}
        nat += (f'<g {s.korin((t, oxir), kalit=kalit)}><g {s.sur(q if kalit else og, yol)}>'
                f'<g {s.pop(t, oxir, kalit=kalit)}>{_tovush_blok(rang0 + i)}</g></g></g>')
    w = nb * RB_B + 10
    kap = (f'<rect x="{soz_x - w / 2}" y="{y - RB_B / 2 - 5}" width="{w}" height="{RB_B + 10}" rx="{(RB_B + 10) / 2}" fill="none" '
           f'stroke="{SIYOH}" stroke-width="2.4" {s.mayin((b, oxir), kalit=kalit, otish=3)}/>')
    return nat + kap


def _robot_qol(odam, vaqtlar, kalit_i=0):
    """Robotdek qoʻl harakati: tirsak yonga chiqqan, bilak navbat bilan tepaga va pastga; har tovushda keskin almashadi."""
    yx, yy = odam.YELKA
    x, d = yx + odam.L1 * 0.95, odam.L2 * 0.95
    pozalar = [((-x, yy - d), (x, yy + d)), ((-x, yy + d), (x, yy - d))]
    for j, yon in enumerate(('ch', 'ong')):
        yol = {0: pozalar[1][j]}
        for i, t in enumerate(vaqtlar):
            p = pozalar[i % 2][j]
            yol[t - 1.5] = yol[max(yol)] if yol else p
            yol[t] = p
        yol[100] = yol[max(yol)]
        odam.qol(yon, pozalar[kalit_i % 2][j], dict(sorted(yol.items())), tomon='tashqi')


@sahna('a_robot', 1)
def a_robot_1():
    """Ona boshiga antenna taqib, robotdek gapiradi: har tovushda qoʻllari keskin almashadi va tepada bitta rangli
    boʻlakcha chiqadi — ikki tovush, orasida pauza. Bola oʻylaydi, boʻlakchalar birlashib bitta soʻz boʻladi:
    bola «topdim!» deb sakraydi, tepasida chiroq yonadi."""
    s = Sahna(12)
    OX, BX = 72, 240
    ona = Ona(s, OX, k=1.0).qara(6, -2).kul(0, 99)
    bola = _bola(s, BX).qara(-6, -2)
    vaqt = [6, 22]
    _robot_qol(ona, vaqt, kalit_i=1)
    for t in vaqt:
        ona.gapir(t, t + 6, qadam=6, kalit=False)
    ona.bosh_ust(_antenna(ona, -158, 13))
    ona.bosh(0, {0: 0, 5: 0, 6: -6, 20: -6, 22: 6, 34: 6, 36: 0, 100: 0})
    bola.qatlam('qosh_baland', (8, 40), kalit=False).qis(30).kul(48, 99).qatlam('ogiz_ochiq', (48, 62), kalit=True)
    bola.qism('butun', s.sakra(48, dy=-10, eni=4))
    og = ona.yuz_sahnada('ogiz')
    soz = _soz_boʻlak(s, og, (128, 70), vaqt, (36, 44), 166, 70)
    chiroq = f'<g {s.pop(46, 96)}><g transform="translate({BX + 4} 92)">{_chiroq(1.2)}</g></g>'
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + soz + chiroq
                 + chaqna(s, [(BX - 36, 104, 0.6), (BX + 40, 100, 0.6)], 48, 62))


@sahna('a_robot', 2)
def a_robot_2():
    """Avval uzun soʻz emas: ona oltita boʻlakli uzun zanjirni koʻrsatadi — u ustidan chiziladi va yoʻqoladi.
    Oʻrniga uch tovushli soʻz: robot uch boʻlakni pauza bilan aytadi, bola birlashtiradi va topadi."""
    s = Sahna(13)
    OX, BX = 72, 240
    ona = Ona(s, OX, k=1.0).qara(6, -2).kul(0, 99)
    bola = _bola(s, BX).qara(-6, -2)
    vaqt = [32, 44, 56]
    _robot_qol(ona, vaqt, kalit_i=0)
    ona.gapir(4, 16, qadam=3, kalit=False)
    for t in vaqt:
        ona.gapir(t, t + 6, qadam=6, kalit=False)
    ona.bosh_ust(_antenna(ona, -158, 13))
    bola.qatlam('qosh_baland', (30, 64), kalit=False).qis(54).kul(72, 99).qatlam('ogiz_ochiq', (72, 86), kalit=True)
    bola.qism('butun', s.sakra(72, dy=-10, eni=4))
    og = ona.yuz_sahnada('ogiz')
    uzun = ''.join(f'<g transform="translate({-50 + i * 20} 0) scale(0.8)"><g {s.pop(4 + i * 1.8, 30, kalit=False)}>{_tovush_blok(i)}</g></g>' for i in range(6))
    chizish = (f'<path d="M-62 12 L62 -12" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round" {s.mayin((16, 30), kalit=False, otish=2)}/>'
               f'<path d="M-62 12 L62 -12" stroke="{ANOR}" stroke-width="4" stroke-linecap="round" {s.mayin((16, 30), kalit=False, otish=2)}/>')
    p_uzun = pufak(166, 54, 150, 46, dum=(-56, 44), ich=uzun + chizish, style=s.mayin((3, 30), kalit=False))
    soz = _soz_boʻlak(s, og, (128, 70), vaqt, (62, 70), 166, 70)
    chiroq = f'<g {s.pop(72, 96)}><g transform="translate({BX + 4} 92)">{_chiroq(1.2)}</g></g>'
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + p_uzun + soz + chiroq
                 + chaqna(s, [(BX - 36, 104, 0.6), (BX + 40, 100, 0.6)], 72, 86))


@sahna('a_robot', 3)
def a_robot_3():
    """Navbat almashadi: endi antenna bolada. Bola robotdek qoʻllarini keskin almashtirib, tovushlarni alohida
    aytadi; ona oʻylab, boʻlakchalarni birlashtiradi va topadi — onaning tepasida chiroq yonadi, ikkalasi kuladi."""
    s = Sahna(12)
    OX, BX = 72, 240
    ona = Ona(s, OX, k=1.0).qara(6, -2)
    bola = _bola(s, BX).qara(-6, -2).kul(0, 99)
    vaqt = [6, 20, 34]
    _robot_qol(bola, vaqt, kalit_i=1)
    for t in vaqt:
        bola.gapir(t, t + 6, qadam=6, kalit=False)
    bola.bosh_ust(_antenna(bola, -150, 10))
    bola.bosh(0, {0: 0, 5: 0, 6: 6, 18: 6, 20: -6, 32: -6, 34: 6, 46: 6, 48: 0, 100: 0})
    ona.qatlam('qosh_baland', (8, 50), kalit=False).kul(0, 6, 60, 99).qatlam('ogiz_ochiq', (58, 72), kalit=True)
    og = bola.yuz_sahnada('ogiz')
    soz = _soz_boʻlak(s, og, (210, 70), [6, 20, 34], (48, 56), 166, 70, rang0=2)
    chiroq = f'<g {s.pop(58, 96)}><g transform="translate({OX + 2} 26)">{_chiroq(1.2)}</g></g>'
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 26) + bola.chiz() + soz + chiroq
                 + chaqna(s, [(OX - 40, 40, 0.6), (OX + 44, 44, 0.6)], 58, 72))


# ---------------- a_harf_tovush: Harf–tovush kartalari ----------------
# Faqat ikki yozuvda (lotin va kirill) bir xil koʻrinadigan va bir xil oʻqiladigan harflar: «M» va «A».

_HARF_YOL = {'M': 'M0 10 V0 L3 6.5 L6 0 V10', 'A': 'M0 10 L3 0 L6 10 M1.1 6.6 H4.9'}


def _harf(h, x, y, boy=28, rang=SIYOH, eni=4):
    k = boy / 10
    return (f'<path d="{_HARF_YOL[h]}" transform="translate({x - 3 * k:.1f} {y - 5 * k:.1f}) scale({k:.3f})" fill="none" stroke="{rang}" '
            f'stroke-width="{eni / k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')


def _harf_karta(h, w=50, boy=60, rang=AQL):
    """Harf kartasi: (0, 0) — oʻrtasi."""
    return (f'<rect x="{-w / 2}" y="{-boy / 2}" width="{w}" height="{boy}" rx="7" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<rect x="{-w / 2 + 4}" y="{boy / 2 - 9}" width="{w - 8}" height="5" rx="2.5" fill="{rang}"/>'
            + _harf(h, 0, -3, boy * 0.5, eni=4.4))


def _ogiz_ovozi(s, odam, vaqtlar, yon=1, kalit=False):
    x, y = odam.yuz_sahnada('ogiz')
    return _ovoz(s, x + yon * (odam.k * odam.BOSH_K * 24 + 2), y - 4, yon, vaqtlar, kalit=kalit)


@sahna('a_harf_tovush', 1)
def a_harf_tovush_1():
    """Yaqin kadr: ona «M» kartasini koʻrsatib, lablarini yumib «mmm» deydi (ogʻizdan ovoz yoylari); bola
    takrorlaydi. Karta aylanib «A» boʻladi: ona ogʻzini katta ochib «aaa» deydi, bola takrorlaydi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=250, OX=58)
    KX, KY = 146, 138
    ona.qol('ong', _koz_ostida(ona, 'ong', (KX - 10, KY + 36)), tomon='past')
    bola.qol('ch', _koz_ostida(bola, 'ch', (214, 250)), tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 250)), tomon='past')
    aylan = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), 46: T('scaleX(1)'), 50: T('scaleX(0)'), 54: T('scaleX(1)'), 94: T('scaleX(1)'),
                                       98: T('scaleX(0)'), 100: T('scaleX(1)')})
    kartalar = (f'<g {aylan}><g {s.korin((0, 50), (98, 99.98), kalit=False)}>{_harf_karta("M", rang=AQL)}</g>'
                f'<g {s.korin((50, 98))}>{_harf_karta("A", rang=QALB)}</g></g>')
    karta = ona.kaftda('ong', f'<g transform="translate(10 -36)">{kartalar}</g>')
    ona.qara(8, -2).kul(0, 99).qatlam('ogiz_ochiq', (56, 74), kalit=True)
    bola.qara(-8, -2).kul(0, 99).qatlam('ogiz_ochiq', (78, 94), kalit=False)
    ovoz = (_ogiz_ovozi(s, ona, [8, 18], 1) + _ogiz_ovozi(s, bola, [28, 38], -1) + _ogiz_ovozi(s, ona, [58, 66], 1, kalit=True)
            + _ogiz_ovozi(s, bola, [80, 88], -1))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + karta + ona.qol_svg('ong')
                 + bola.qol_svg('ch') + bola.qol_svg('ong') + ovoz)


def _mandarin(k=1.0):
    """Mandarin: (0, 0) — tagi."""
    return (f'<g transform="scale({k})"><ellipse cx="0" cy="-9" rx="10.5" ry="9" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<path d="M0 -18 q5 -7 10 -4 q-4 5 -10 4 Z" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle cx="-4" cy="-12" r="1.6" fill="{OQ}" opacity="0.7"/></g>')


def _likop(x, y, eni=46):
    return (f'<path d="M{x - eni / 2} {y - 8} Q{x} {y + 6} {x + eni / 2} {y - 8} Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>')


def _puls(s, a, b, x, y):
    """Narsa topilganda bir-ikki marta kattalashib-kichrayadi (x, y — tagi)."""
    return s.harakat(T('scale(1)'), {0: T('scale(1)'), a: T('scale(1)'), a + 3: T('scale(1.22)'), a + 6: T('scale(1)'), a + 9: T('scale(1.18)'),
                                     a + 12: T('scale(1)'), 100: T('scale(1)')}, nuqta=(x, y))


@sahna('a_harf_tovush', 2)
def a_harf_tovush_2():
    """Ona «M» kartasini koʻtarib «mmm» deydi. Bola atrofga qarab, shu tovush bilan boshlanadigan narsalarni
    topib, qoʻli bilan koʻrsatadi: tokchadagi oʻyinchoq mashina, keyin likopchadagi mandarin. Har topilganida
    narsa «sakraydi» va ustida belgi chiqadi. Tokchadagi kitob «M» bilan boshlanmaydi — unga belgi chiqmaydi."""
    s = Sahna(13)
    OX, BX = 52, 166
    ona = Ona(s, OX, k=0.95).qara(6, -2).kul(0, 99)
    bola = _bola(s, BX).kul(0, 99)
    ona.qol('ong', _koz_ostida(ona, 'ong', (104, 150)), tomon='past')
    karta = ona.kaftda('ong', f'<g transform="translate(8 -32) scale(0.85)">{_harf_karta("M")}</g>')
    TX, TY = 276, 136                                         # tokcha
    MX, MY = 268, YER - 44                                    # stolcha ustidagi likopcha
    mash, kitob = (258, TY), (300, TY)
    yol = {0: 'dam', 14: 'dam', 20: _koz_ostida(bola, 'ong', (mash[0], mash[1] - 10)), 40: _koz_ostida(bola, 'ong', (mash[0], mash[1] - 10)),
           46: 'dam', 50: 'dam', 56: _koz_ostida(bola, 'ong', (MX, MY - 12)), 76: _koz_ostida(bola, 'ong', (MX, MY - 12)), 82: 'dam', 100: 'dam'}
    bola.qol('ong', _koz_ostida(bola, 'ong', (MX, MY - 12)), yol, tomon='past')
    bola.qara(6, -6, yol={0: (-6, -2), 12: (-6, -2), 16: (7, -8), 44: (7, -8), 50: (7, 3), 80: (7, 3), 86: (-6, -2), 100: (-6, -2)})
    bola.bosh(0, {0: 0, 12: 0, 16: 6, 80: 6, 86: 0, 100: 0})
    ona.gapir(2, 10, qadam=6, kalit=False).gapir(26, 34, qadam=4, kalit=False).gapir(62, 70, qadam=4, kalit=False)
    ovoz = _ogiz_ovozi(s, ona, [3], 1)
    narsalar = (tokcha(TX, TY, 92) + f'<g {_puls(s, 22, 0, *mash)}><g transform="translate({mash[0]} {mash[1]})">{_mashinacha(0.8)}</g></g>'
                + narsa('kitob', kitob[0], kitob[1] - 15, 30)
                + _stol(MX, eni=70, boyi=44) + _likop(MX, MY) + f'<g {_puls(s, 58, 0, MX, MY - 6)}>'
                + f'<g transform="translate({MX - 7} {MY - 4})">{_mandarin(0.85)}</g><g transform="translate({MX + 8} {MY - 5})">{_mandarin(0.8)}</g></g>')
    belgi = (f'<g {s.pop(24, 99.98)}><g transform="translate({mash[0]} {mash[1] - 34})">{_belgi_tasdiq(1.2)}</g></g>'
             f'<g {s.pop(60, 99.98)}><g transform="translate({MX} {MY - 36})">{_belgi_tasdiq(1.2)}</g></g>')
    return s.svg(narsalar + soya(OX, 50) + ona.chiz(qolsiz=('ong',)) + ona.qol_svg('ong') + karta + soya(BX, 26) + bola.chiz()
                 + ovoz + belgi)


HT_W, HT_H = 26, 34              # stoldagi kichik harf kartasi


def _harf_kichik(h, rang):
    return (f'<rect x="{-HT_W / 2}" y="{-HT_H / 2}" width="{HT_W}" height="{HT_H}" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="{-HT_W / 2 + 3}" y="{HT_H / 2 - 6}" width="{HT_W - 6}" height="3.5" rx="1.7" fill="{rang}"/>'
            + _harf(h, 0, -2, 15, eni=3.2))


@sahna('a_harf_tovush', 3)
def a_harf_tovush_3():
    """Tanish harflardan soʻz: stolda «M», «A», «M», «A» kartalari sochilgan. Ona ikkitasini, bola qolgan ikkitasini
    qatorga terib qoʻyadi — soʻz tuziladi (atrofida ramka). Ona uni oʻqiydi, bola onaga ishora qiladi, yurak chiqadi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=240, OX=56)
    S = QC_STOL
    cy = S - HT_H / 2
    harflar = [('M', AQL), ('A', QALB), ('M', AQL), ('A', QALB)]
    bosh = [(126, -12), (184, 10), (272, 9), (226, -9)]
    qator = [124, 152, 180, 208]
    # kim, olish, qoʻyish
    rej = [(ona, 6, 14), (ona, 20, 28), (bola, 38, 48), (bola, 52, 62)]
    yollar = {ona: {0: None}, bola: {0: None}}
    nat_st, nat_qol = '', {ona: '', bola: ''}
    for i, ((h, r), (bx, bur), qx, (odam, a, b)) in enumerate(zip(harflar, bosh, qator, rej)):
        yon = 'ong' if odam is ona else 'ch'
        karta = _harf_kichik(h, r)
        nat_st += (f'<g {s.korin((0, a), kalit=False)}><g transform="translate({bx} {cy}) rotate({bur})">{karta}</g></g>'
                   f'<g {s.korin((b, 99.98))}><g transform="translate({qx} {cy})">{karta}</g></g>')
        nat_qol[odam] += f'<!--{i}-->'
        yollar[odam].update({a - 4: (bx, S - HT_H - 6), a: (bx, S - HT_H + 2), (a + b) / 2: ((bx + qx) / 2, S - HT_H - 14),
                             b: (qx, S - HT_H + 2), b + 3: (qx, S - HT_H - 8)})
    dam = {ona: (92, 246), bola: (230, 252)}
    for odam, yon in ((ona, 'ong'), (bola, 'ch')):
        y = navbatma(yollar[odam], [(a, b) for k, a, b in rej if k is odam])
        y[0] = dam[odam]
        y[min(t for t in y if t) - 6] = dam[odam]
        if odam is bola:
            y.update({70: (166, 196), 86: (166, 196), 92: dam[bola]})
        else:
            y[max(y) + 4] = dam[odam]
        y[100] = dam[odam]
        _qol_yoli(odam, yon, dam[odam], {t: v for t, v in y.items() if v is not None})
    bola.qol('ong', _koz_ostida(bola, 'ong', (290, 252)), tomon='past')
    for i, ((h, r), (odam, a, b_)) in enumerate(zip(harflar, rej)):
        yon = 'ong' if odam is ona else 'ch'
        nat_qol[odam] = nat_qol[odam].replace(f'<!--{i}-->', odam.kaftda(yon, f'<g {s.korin((a, b_), kalit=False)}>{_harf_kichik(h, r)}</g>',
                                                                       siljish=(0, (HT_H / 2 - 2) / odam.k)))
    ona.qara(8, 5, yol={0: (8, 5), 64: (8, 5), 68: (8, -2), 100: (8, -2)}).kul(0, 99).gapir(66, 76, qadam=5, kalit=False)
    bola.qara(-8, 5, yol={0: (-8, 5), 64: (-8, 5), 68: (-10, -2), 100: (-10, -2)}).kul(0, 99)
    w = 4 * 28 + 6
    ramka = (f'<rect x="{166 - w / 2}" y="{cy - HT_H / 2 - 5}" width="{w}" height="{HT_H + 10}" rx="10" fill="none" stroke="{SIYOH}" '
             f'stroke-width="2.6" {s.mayin((64, 99.98), otish=3)}/>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + nat_st + ramka
                 + ona.qol_svg('ong') + nat_qol[ona] + bola.qol_svg('ch') + nat_qol[bola] + bola.qol_svg('ong')
                 + f'<g {s.pop(72, 99.98)}>{yurak(152, 96, 1.6)}</g>' + chaqna(s, [(118, 186, 0.6), (246, 182, 0.6)], 64, 80))


# ---------------- a_tangram: Tangram va boshqotirma ----------------
# Stol ustidagi ish yuqoridan koʻrinadi: stolda perspektivada (eni TG_K, boʻyi TG_K * TG_YASSI), lupada kattaroq.
# Tangram boʻlaklari (yetti dona) tokenli ranglarda; uy uchta boʻlakdan: ikki katta uchburchak (devor) va
# oʻrta uchburchak (tom). Qolgan toʻrttasi chetda yotadi.

TG_U = 7.0                       # tangram birligi (mahalliy px): katta uchburchak kateti 2√2 · TG_U
TG_K, TG_YASSI = 1.15, 0.5
TG_M = (192, 238)                # stol ustidagi ish markazi
TG_LUPA, TG_LR, TG_LK = (164, 80), 56, 1.3
R2 = math.sqrt(2)


def _tg_poly(nuqtalar):
    """Koʻpburchak: (nuqtalar birlikda) -> markazi va markazga nisbatan yoʻl (px)."""
    cx = sum(x for x, _ in nuqtalar) / len(nuqtalar)
    cy = sum(y for _, y in nuqtalar) / len(nuqtalar)
    d = 'M' + ' L'.join(f'{(x - cx) * TG_U:.2f} {(y - cy) * TG_U:.2f}' for x, y in nuqtalar) + ' Z'
    return (cx * TG_U, cy * TG_U), d


def _tg_shakl(d, rang, eni=1.6):
    return (f'<path d="{d}" fill="{rang}" stroke="{SIYOH}" stroke-width="{eni}" stroke-linejoin="round" '
            f'vector-effect="non-scaling-stroke"/>')


# uy (pastki oʻrtasi 0, 0): devor — 2√2 kvadrat, diagonal boʻyicha ikki katta uchburchak; tom — oʻrta uchburchak
UY = [([(-R2, 0), (R2, 0), (-R2, -2 * R2)], ANOR),
      ([(R2, 0), (R2, -2 * R2), (-R2, -2 * R2)], KUBIK),
      ([(-R2, -2 * R2), (R2, -2 * R2), (0, -3 * R2)], QUYOSH)]
# ishlatilmaydigan boʻlaklar: kichik uchburchak ×2, kvadrat, parallelogramm (oʻz shakli, joyi, burchagi)
TG_QOLGAN = [([(0, 0), (R2, 0), (0, -R2)], UYCHA, (-34, 20), 20),
             ([(0, 0), (R2, 0), (0, -R2)], YURAKCHA, (-20, 27), -70),
             ([(0, 0), (R2, 0), (R2, -R2), (0, -R2)], EGIZAK, (-6, 22), 30),
             ([(0, 0), (2, 0), (2 + R2 / 2, -R2 / 2), (R2 / 2, -R2 / 2)], TOPCHA, (-30, 32), -12)]


def _tg_harakat(s, kalit, kadrlar):
    """Boʻlak: (x, y, burchak) — markazining joyi (mahalliy px) va burilishi."""
    f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px) rotate({v[2]:g}deg)')
    return s.harakat(f(kalit), {p: f(v) for p, v in kadrlar.items()}, nuqta=(0, 0))


def _tg_qolgan():
    nat = ''
    for nuq, rang, (x, y), r in TG_QOLGAN:
        _, d = _tg_poly(nuq)
        nat += f'<g transform="translate({x} {y}) rotate({r})">{_tg_shakl(d, rang)}</g>'
    return nat


def _tg_namuna(shakl, x, y, k=1.0, w=30, h=40, rang=KULRANG):
    """Namuna karta: oq qogʻoz, ustida kulrang siluet (boʻlak chegaralari ingichka chiziq). shakl — [(nuqtalar, rang)];
    (x, y) — karta markazi; siluet pastki oʻrtasi karta pastidan 5 yuqorida."""
    sil = ''.join(f'<path d="M{" L".join(f"{a * TG_U * k:.2f} {b * TG_U * k:.2f}" for a, b in nuq)} Z" fill="{rang}" '
                  f'stroke="{OQ}" stroke-width="0.9" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>' for nuq, _ in shakl)
    return (f'<g transform="translate({x} {y})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="3" fill="{OQ}" '
            f'stroke="{SIYOH}" stroke-width="1.4" vector-effect="non-scaling-stroke"/>'
            f'<g transform="translate(0 {h / 2 - 5})">{sil}</g></g>')


# mushuk (oʻtirgan, chapga qaragan) va qayiq siluetlari — pufakdagi keyingi namunalar uchun
_MUSHUK = [[(0, 0), (4, 0), (2, -2)], [(0, 0), (2, -2), (0, -4)], [(0, -4), (R2, -4), (R2, -4 - R2), (0, -4 - R2)],
           [(0, -4 - R2), (0.7, -4 - R2), (0, -5.1 - R2)], [(R2 - 0.7, -4 - R2), (R2, -4 - R2), (R2, -5.1 - R2)],
           [(3.4, 0), (4.6, 0), (5.4, -1.6), (4.2, -1.6)]]
MUSHUK_SIL = [([(x - 2.4, y) for x, y in nuq], None) for nuq in _MUSHUK]
QAYIQ_SIL = [([(-3, -1.2), (3, -1.2), (2, 0), (-2, 0)], TOPCHA), ([(0.2, -1.5), (0.2, -5.5), (2.8, -1.5)], ANOR),
             ([(-0.2, -1.5), (-0.2, -4.2), (-2.2, -1.5)], QUYOSH)]


def _tg_sahna(s, BX=266):
    ona, bola = _sy_odamlar(s, BX=BX, OX=56)
    return ona, bola


def _tg_stolga(v):
    """Mahalliy (yuqoridan) nuqta -> sahnadagi stol nuqtasi."""
    return (TG_M[0] + v[0] * TG_K, TG_M[1] + v[1] * TG_K * TG_YASSI)


def _tg_ikkala(s, ich, nishon=None, lk=TG_LK):
    """ich: mahalliy chizma (yoki uni yasaydigan funksiya: har nusxada clipPath id lari yangi boʻlsin);
    stolda perspektivada va lupada kattalashtirib chiziladi."""
    if callable(ich):
        return (f'<g transform="translate({TG_M[0]} {TG_M[1]}) scale({TG_K} {TG_K * TG_YASSI})">{ich()}</g>'
                + _lupa(s, TG_LUPA, TG_LR, f'<g transform="scale({lk})">{ich()}</g>', nishon or (TG_M[0] - 4, TG_M[1] - 6)))
    stol = f'<g transform="translate({TG_M[0]} {TG_M[1]}) scale({TG_K} {TG_K * TG_YASSI})">{ich}</g>'
    return stol + _lupa(s, TG_LUPA, TG_LR, f'<g transform="scale({TG_LK})">{ich}</g>', nishon or (TG_M[0] - 4, TG_M[1] - 6))


def _tg_qurish(s, shakl, uy_joy, boshlar, vaqtlar, kalit_t=99):
    """Boʻlaklar boshlangʻich joyidan (x, y, burchak) uy_joy (pastki oʻrtasi) dagi oʻz oʻrniga koʻchadi.
    vaqtlar: [(olish, qoʻyish)]. Qaytaradi: (chizma, qoʻl yoʻli {foiz: mahalliy nuqta})."""
    nat, yol = '', {}
    for (nuq, rang), b0, (a, b) in zip(shakl, boshlar, vaqtlar):
        (cx, cy), d = _tg_poly(nuq)
        oxir = (uy_joy[0] + cx, uy_joy[1] + cy, 0)
        kadr = {0: b0, a: b0, b: oxir, 100: oxir}
        kal = oxir if kalit_t >= b else b0
        nat += f'<g {_tg_harakat(s, kal, kadr)}>{_tg_shakl(d, rang)}</g>'
        yol.update({a - 4: (b0[0], b0[1] - 4), a: b0[:2], (a + b) / 2: ((b0[0] + oxir[0]) / 2, (b0[1] + oxir[1]) / 2 - 6),
                    b: oxir[:2], b + 3: (oxir[0], oxir[1] - 4)})
    return nat, navbatma(yol, vaqtlar)


@sahna('a_tangram', 1)
def a_tangram_1():
    """Stolda namuna karta (uy siluet) va tangram boʻlaklari. Bola kartaga qarab, uchta boʻlakni birma-bir olib,
    yonida uy yasaydi: ikki katta uchburchak — devor, oʻrta uchburchak — tom (lupada kattaroq). Uy tayyor —
    uchqun; ona keyingi namunalarni taklif qiladi: pufakda mushuk va qayiq siluetlari."""
    s = Sahna(13)
    ona, bola = _tg_sahna(s)
    karta = _tg_namuna(UY, -20, -6)
    uy_joy = (16, 12)
    boshlar = [(30, 28, 60), (6, 32, -110), (30, -26, 150)]
    vaqtlar = [(8, 20), (26, 38), (44, 56)]
    boʻlaklar, yol = _tg_qurish(s, UY, uy_joy, boshlar, vaqtlar)
    ich = karta + _tg_qolgan() + boʻlaklar
    dam = (238, 250)
    sy = {t: _tg_stolga(v) for t, v in yol.items()}
    sy.update({0: dam, 3: dam, 62: dam, 100: dam})
    _qol_yoli(bola, 'ch', dam, sy)
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 252)), tomon='past')
    qarash = {0: (-6, 8), 4: (-9, 8), 8: (-4, 8)}
    for a, b in vaqtlar:
        qarash.update({a - 2: (-9, 8), a + 2: (-4, 8), b + 2: (-9, 8)})
    qarash.update({60: (-6, 4), 100: (-6, 4)})
    bola.qara(-6, 4, yol=qarash).kul(0, 99)
    ona.qol('ong', _koz_ostida(ona, 'ong', (128, 234)), tomon='past')
    ona.qara(8, 5, yol={0: (8, 5), 62: (8, 5), 66: (6, -2), 100: (6, -2)}).kul(0, 99).gapir(68, 80, qadam=4, kalit=False)
    keyingi = (f'<g transform="translate(-16 0)">{_tg_namuna(MUSHUK_SIL, 0, 0, k=0.5, w=26, h=34)}</g>'
               f'<g transform="translate(16 0)">{_tg_namuna(QAYIQ_SIL, 0, 0, k=0.5, w=26, h=34)}</g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _tg_ikkala(s, ich, _tg_stolga((14, -4)))
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(222, 40, 0.7), (212, 132, 0.6), (98, 60, 0.6)], 58, 74)
                 + pufak(84, 30, 76, 48, dum=(-22, 42), ich=keyingi, style=s.mayin((68, 99.98))))


def _tg_belgi(s, son, x, y, oraliq, kalit=True):
    """Bosqich raqami: lupa chetidagi oq doirachada."""
    return (f'<g {s.pop(*oraliq, kalit=kalit)}><g transform="translate({x} {y})"><circle r="11" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'{_raqam(son, 0, 0, h=12, eni=2.6)}</g></g>')


@sahna('a_tangram', 2)
def a_tangram_2():
    """Ikki bosqich. 1: bola uch boʻlakni toʻgʻridan-toʻgʻri namuna karta ustiga — siluetga qoʻyadi. Keyin
    boʻlaklarni olib, 2: kartaning yonida, unga qarab-qarab uyni qaytadan yasaydi (koʻzi karta va ish orasida)."""
    s = Sahna(16)
    ona, bola = _tg_sahna(s)
    karta = _tg_namuna(UY, -20, -8, h=44)
    ust = (-20, 9)
    yon = (18, 10)
    boshlar = [(24, 28, 60), (4, 32, -110), (30, -24, 150)]
    A = [(6, 14), (18, 26), (30, 38)]
    B = [(58, 66), (70, 78), (82, 90)]
    yol = {}
    nat = ''
    for (nuq, rang), b0, (a1, b1), (a2, b2) in zip(UY, boshlar, A, B):
        (cx, cy), d = _tg_poly(nuq)
        p1 = (ust[0] + cx, ust[1] + cy, 0)
        p2 = (yon[0] + cx, yon[1] + cy, 0)
        kadr = {0: b0, a1: b0, b1: p1, 44: p1, 52: b0, a2: b0, b2: p2, 100: p2}
        nat += f'<g {_tg_harakat(s, p2, kadr)}>{_tg_shakl(d, rang)}</g>'
        for a, b, x0, x1 in ((a1, b1, b0, p1), (a2, b2, b0, p2)):
            yol.update({a - 3: (x0[0], x0[1] - 4), a: x0[:2], (a + b) / 2: ((x0[0] + x1[0]) / 2, (x0[1] + x1[1]) / 2 - 6),
                        b: x1[:2], b + 3: (x1[0], x1[1] - 4)})
    yol.update({44: (-20, -4), 52: (16, 26)})
    dam = (238, 250)
    sy = {t: _tg_stolga(v) for t, v in yol.items()}
    sy.update({0: dam, 2: dam, 55: dam, 94: dam, 100: dam})
    _qol_yoli(bola, 'ch', dam, sy)
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 252)), tomon='past')
    karta_q, ish_q = (-10, 8), (-4, 8)
    qarash = {0: karta_q, 40: ish_q, 56: ish_q}
    for a, b in B:
        qarash.update({a - 4: karta_q, a - 1: karta_q, a + 1: ish_q, (a + b) / 2: karta_q, b - 2: ish_q})
    qarash.update({92: (-6, 4), 100: (-6, 4)})
    bola.qara(-6, 4, yol=qarash).kul(0, 99)
    ona.qol('ong', _koz_ostida(ona, 'ong', (128, 234)), tomon='past')
    ona.qara(8, 5).kul(0, 99).gapir(2, 8, qadam=3, kalit=False).gapir(54, 60, qadam=3, kalit=False)
    LX, LY = TG_LUPA
    belgilar = _tg_belgi(s, 1, LX - 44, LY - 40, (2, 48), kalit=False) + _tg_belgi(s, 2, LX + 44, LY - 40, (52, 99.98))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _tg_ikkala(s, karta + _tg_qolgan() + nat, _tg_stolga((0, -2)))
                 + belgilar + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(LX - 50, LY + 30, 0.6), (LX + 52, LY + 26, 0.6)], 38, 46)
                 + chaqna(s, [(LX + 58, LY - 6, 0.7), (LX - 54, LY + 20, 0.6), (220, 140, 0.6)], 90, 99))


# boshqotirma: 4 × 3 boʻlak; chekka: (tepa, oʻng, past, chap) — 1 doʻmboq, -1 chuqurcha, 0 tekis (ramka chekkasi)
JB_U, JB_Q, JB_P = 4, 3, 14
_JB_V = {(0, 0): 1, (1, 0): -1, (2, 0): 1, (0, 1): -1, (1, 1): 1, (2, 1): -1, (0, 2): 1, (1, 2): 1, (2, 2): -1}   # (u, q) | (u+1, q)
_JB_H = {(0, 0): -1, (1, 0): 1, (2, 0): -1, (3, 0): 1, (0, 1): 1, (1, 1): -1, (2, 1): 1, (3, 1): -1}                # (u, q) / (u, q+1)


def _jb_chekka(u, q):
    tepa = -_JB_H[(u, q - 1)] if q > 0 else 0
    past = _JB_H[(u, q)] if q < JB_Q - 1 else 0
    chap = -_JB_V[(u - 1, q)] if u > 0 else 0
    ong = _JB_V[(u, q)] if u < JB_U - 1 else 0
    return (tepa, ong, past, chap)


def _jb_rasm():
    """Boshqotirma rasmi (0..56 × 0..42, chetidan 6 px ortiq): osmon, quyosh, yashil tepalik, daraxt."""
    W, H = JB_U * JB_P, JB_Q * JB_P
    return (f'<rect x="-6" y="-6" width="{W + 12}" height="{H + 12}" fill="{AQL_FON}"/>'
            f'<circle cx="{W - 13}" cy="11" r="7" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="0.8"/>'
            f'<path d="M-6 {H - 10} Q{W * 0.4} {H - 22} {W + 6} {H - 12} V{H + 6} H-6 Z" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="0.8"/>'
            f'<rect x="13" y="{H - 24}" width="3.4" height="10" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="0.8"/>'
            f'<circle cx="14.7" cy="{H - 27}" r="7" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="0.8"/>')


def _jb_bolak(s, u, q, kalit, kadrlar):
    P = JB_P
    cid = s.yangi_id('jb')
    d = _bolak_yoli(P, _jb_chekka(u, q), r=2.6)
    ich = (f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
           f'<g clip-path="url(#{cid})"><g transform="translate({-u * P} {-q * P})">{_jb_rasm()}</g></g>'
           f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="1.2" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>')
    return f'<g {_tg_harakat(s, kalit, kadrlar)}><g transform="translate({-P / 2} {-P / 2})">{ich}</g></g>'


@sahna('a_tangram', 3)
def a_tangram_3():
    """Boshqotirma (12 boʻlak). Ona maslahat beradi: pufakda bir chetki boʻlak, tekis tomoni sariq bilan
    belgilangan. Bola avval tekis tomonli oʻnta chetki boʻlakni olib ramkani yigʻadi (ramka sariq yonadi),
    soʻng oʻrtadagi ikkitasini qoʻyadi — rasm (quyosh, tepalik, daraxt) toʻladi."""
    s = Sahna(16)
    ona, bola = _tg_sahna(s)
    P = JB_P
    X0, Y0 = -JB_U * P / 2, -JB_Q * P / 2
    joy = lambda u, q: (X0 + u * P + P / 2, Y0 + q * P + P / 2)
    chet = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (2, 2), (1, 2), (0, 2), (0, 1)]
    orta = [(1, 1), (2, 1)]
    uyum = [(40, 22, 30), (52, 8, -40), (34, 34, 80), (58, 30, 10), (46, 40, -70), (62, 16, 55), (38, 10, -15),
            (54, 44, 120), (30, 26, -100), (64, 40, 35), (44, 30, 170), (56, 22, -140)]
    vaqt = [(6 + i * 5.4, 6 + i * 5.4 + 3.2) for i in range(len(chet))] + [(70, 76), (80, 86)]
    tartib = chet + orta
    rejalar = []
    yol = {}
    for (u, q), b0, (a, b) in zip(tartib, uyum, vaqt):
        p1 = (*joy(u, q), 0)
        rejalar.append((u, q, p1, {0: b0, a: b0, b: p1, 100: p1}))
        yol.update({a - 1.2: (b0[0], b0[1] - 3), a: b0[:2], b: p1[:2], b + 0.8: (p1[0], p1[1] - 3)})
    navbatma(yol, vaqt, kotar=0.8, yaqin=1.2)

    def ich():
        nat = ''.join(_jb_bolak(s, u, q, p1, k) for u, q, p1, k in rejalar)
        ramka = (f'<rect x="{X0 - 1.5}" y="{Y0 - 1.5}" width="{JB_U * P + 3}" height="{JB_Q * P + 3}" rx="2" fill="none" stroke="{QUYOSH}" '
                 f'stroke-width="3" vector-effect="non-scaling-stroke" {s.mayin((60, 72), kalit=False, otish=3)}/>')
        bosh = (f'<rect x="{X0}" y="{Y0}" width="{JB_U * P}" height="{JB_Q * P}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1" '
                f'stroke-dasharray="2 2" vector-effect="non-scaling-stroke" opacity="0.7"/>')
        return bosh + nat + ramka
    dam = (238, 250)
    sy = {t: _tg_stolga(v) for t, v in yol.items()}
    sy.update({0: dam, 3: dam, 90: dam, 100: dam})
    _qol_yoli(bola, 'ch', dam, sy)
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 252)), tomon='past')
    bola.qara(-6, 8, yol={0: (-6, 4), 4: (-6, 8), 88: (-6, 8), 92: (-8, 2), 100: (-8, 2)}).kul(0, 99)
    ona.qol('ong', _koz_ostida(ona, 'ong', (128, 234)), tomon='past')
    ona.qara(8, 5).kul(0, 99).gapir(2, 14, qadam=4, kalit=False).gapir(88, 96, qadam=4, kalit=False)
    # pufak: chetki boʻlak, tekis tomoni sariq
    Pb = 30
    d = _bolak_yoli(Pb, (0, 1, -1, 1), r=5.5)
    maslahat = (f'<g transform="translate({-Pb / 2} {-Pb / 2 + 3})"><path d="{d}" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
                f'<path d="M0 0 H{Pb}" stroke="{QUYOSH}" stroke-width="5" stroke-linecap="round"/>'
                f'<path d="M0 0 H{Pb}" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round"/></g>')
    LX, LY = TG_LUPA
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _tg_ikkala(s, ich, _tg_stolga((0, 0)), lk=1.55)
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + pufak(78, 30, 56, 48, dum=(-16, 40), ich=maslahat, style=s.mayin((2, 40), kalit=False))
                 + chaqna(s, [(LX - 52, LY - 30, 0.6), (LX + 54, LY - 28, 0.6)], 60, 72)
                 + chaqna(s, [(LX + 58, LY - 6, 0.7), (LX - 54, LY + 20, 0.6), (220, 140, 0.6)], 86, 99))


# ---------------- a_stol_oyini: Stol oʻyinlari ----------------
# «Ilon-narvon»ning oddiy varianti: 4 × 3 katak (pastdan ilonizi: 1–4 oʻngdan chapga — bola tomonidan, 5–8
# chapdan oʻngga, 9–12 yana oʻngdan chapga).
# Narvon 2 -> 7, ilon 11 -> 4. Taxta stolda perspektivada yotadi; figuralar tik turadi.

IN_U, IN_Q, IN_C = 4, 3, 24          # ustun, qator, katak (mahalliy px)
IN_YASSI = 0.5
IN_NARVON, IN_ILON = (2, 7), (11, 4)


def _in_katak(son):
    """Katak raqami (1..12) -> (ustun, qator)."""
    q = (son - 1) // IN_U
    i = (son - 1) % IN_U
    return (IN_U - 1 - i if q % 2 == 0 else i), q


def _in_mahalliy(son):
    u, q = _in_katak(son)
    return (-IN_U * IN_C / 2 + (u + 0.5) * IN_C, IN_Q * IN_C / 2 - (q + 0.5) * IN_C)


def _in_narvon(A, B, eni=4.5):
    (ax, ay), (bx, by) = A, B
    L = math.hypot(bx - ax, by - ay)
    nx, ny = -(by - ay) / L * eni, (bx - ax) / L * eni
    temir = ''.join(f'<path d="M{ax + sx * nx:.1f} {ay + sx * ny:.1f} L{bx + sx * nx:.1f} {by + sx * ny:.1f}" stroke="{TOPCHA}" stroke-width="2.6" '
                    f'stroke-linecap="round"/>' for sx in (-1, 1))
    pog = ''.join(f'<path d="M{ax + (bx - ax) * f - nx:.1f} {ay + (by - ay) * f - ny:.1f} L{ax + (bx - ax) * f + nx:.1f} {ay + (by - ay) * f + ny:.1f}" '
                  f'stroke="{TOPCHA}" stroke-width="2" stroke-linecap="round"/>' for f in (0.2, 0.4, 0.6, 0.8))
    return pog + temir


def _in_ilon(A, B):
    (ax, ay), (bx, by) = A, B
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * 6, dx / L * 6
    d = (f'M{ax:.1f} {ay:.1f} C{ax + dx * 0.3 + nx:.1f} {ay + dy * 0.3 + ny:.1f} {ax + dx * 0.4 - nx:.1f} {ay + dy * 0.4 - ny:.1f} '
         f'{ax + dx * 0.55:.1f} {ay + dy * 0.55:.1f} S{ax + dx * 0.85 + nx:.1f} {ay + dy * 0.85 + ny:.1f} {bx:.1f} {by:.1f}')
    return (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{MUHIT}" stroke-width="2.8" stroke-linecap="round"/>'
            f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="1.4"/>'
            f'<circle cx="{ax - 1.6:.1f}" cy="{ay - 1:.1f}" r="0.9" fill="{SIYOH}"/><circle cx="{ax + 1.6:.1f}" cy="{ay - 1:.1f}" r="0.9" fill="{SIYOH}"/>')


def _in_taxta(x, y, k=1.0, yassi=IN_YASSI):
    """Taxta: (x, y) — markazi stolda."""
    W, H = IN_U * IN_C, IN_Q * IN_C
    kat = ''
    for son in range(1, IN_U * IN_Q + 1):
        cx, cy = _in_mahalliy(son)
        rang = QUYOSH_OCH if (son % 2) else OQ
        kat += f'<rect x="{cx - IN_C / 2}" y="{cy - IN_C / 2}" width="{IN_C}" height="{IN_C}" fill="{rang}" stroke="{SIYOH}" stroke-width="1" vector-effect="non-scaling-stroke"/>'
    oxir = _in_mahalliy(IN_U * IN_Q)
    bosh = _in_mahalliy(1)
    belgi = (f'<circle cx="{oxir[0]}" cy="{oxir[1]}" r="7" fill="{ANOR}" opacity="0.85"/>'
             f'<circle cx="{bosh[0]}" cy="{bosh[1]}" r="7" fill="{MUHIT_FON}" stroke="{MUHIT}" stroke-width="2"/>')
    return (f'<g transform="translate({x} {y}) scale({k} {k * yassi})">'
            f'<rect x="{-W / 2 - 5}" y="{-H / 2 - 5}" width="{W + 10}" height="{H + 10}" rx="5" fill="{TANA}" stroke="{SIYOH}" stroke-width="2.2" vector-effect="non-scaling-stroke"/>'
            + kat + belgi + _in_narvon(_in_mahalliy(IN_NARVON[0]), _in_mahalliy(IN_NARVON[1]))
            + _in_ilon(_in_mahalliy(IN_ILON[0]), _in_mahalliy(IN_ILON[1])) + '</g>')


def _in_joy(son, x, y, k=1.0, yassi=IN_YASSI):
    mx, my = _in_mahalliy(son)
    return (x + mx * k, y + my * k * yassi)


def _strelka_yoq(x1, y1, x2, y2, rang=SIYOH, eni=2.4):
    a = math.atan2(y2 - y1, x2 - x1)
    u1 = (x2 - 5 * math.cos(a - 0.5), y2 - 5 * math.sin(a - 0.5))
    u2 = (x2 - 5 * math.cos(a + 0.5), y2 - 5 * math.sin(a + 0.5))
    return (f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} M{u1[0]:.1f} {u1[1]:.1f} L{x2:.1f} {y2:.1f} L{u2[0]:.1f} {u2[1]:.1f}" '
            f'fill="none" stroke="{rang}" stroke-width="{eni}" stroke-linecap="round" stroke-linejoin="round"/>')


def _qoida_varaq(s, x, y, yorit):
    """Qoidalar varaqasi (soʻzsiz, rasmli): 1) zar -> figura yuradi; 2) narvon — yuqoriga; 3) ilon — pastga.
    (x, y) — markazi; yorit: [(qator, (a, b))] — qator orqasi sariq yonadi."""
    w, h = 58, 70
    nat = (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
           f'<path d="M{w / 2 - 10} {-h / 2} L{w / 2} {-h / 2 + 10}" stroke="{SIYOH}" stroke-width="1.6"/>')
    qy = [-h / 2 + 13, 0, h / 2 - 13]
    for i, oraliq in yorit:
        nat += f'<rect x="{-w / 2 + 3}" y="{qy[i] - 10}" width="{w - 6}" height="20" rx="4" fill="{QUYOSH_OCH}" {s.mayin(oraliq, kalit=False, otish=2)}/>'
    nat += (f'<g transform="translate(-16 {qy[0]}) scale(0.62)">{_zar(3)}</g>' + _strelka_yoq(-7, qy[0], 6, qy[0])
            + f'<g transform="translate(15 {qy[0] + 7}) scale(0.62)">{_figura(QUYOSH, 1.0)}</g>')
    nat += (f'<g transform="translate(-12 {qy[1]})">{_in_narvon((0, 8), (0, -8), eni=4)}</g>'
            + _strelka_yoq(6, qy[1] + 7, 6, qy[1] - 7, rang=MUHIT, eni=2.8) + _strelka_yoq(6, qy[1] + 7, 6, qy[1] - 7, eni=1.2))
    nat += (f'<g transform="translate(-12 {qy[2]})">{_in_ilon((0, -7), (2, 8))}</g>'
            + _strelka_yoq(6, qy[2] - 7, 6, qy[2] + 7, rang=ANOR, eni=2.8) + _strelka_yoq(6, qy[2] - 7, 6, qy[2] + 7, eni=1.2))
    return f'<g transform="translate({x} {y})">{nat}</g>', [(x, y + q) for q in qy]


@sahna('a_stol_oyini', 1)
def a_stol_oyini_1():
    """Ona qoidalar varaqasini (rasmli) koʻtarib, qatorma-qator oʻqiydi; bola barmogʻi bilan har qatorni koʻrsatadi.
    Stolda — oddiy variant: 12 katakli «ilon-narvon». Bola zar tashlaydi (bir), figurasi narvon tagiga yuradi va
    narvondan koʻtariladi; varaqada narvon qatori yana yonadi."""
    s = Sahna(15)
    ona, bola = _sy_odamlar(s, BX=250, OX=60)
    TX, TY, TK = 200, 226, 1.0
    vx, vy = 158, 160
    varaq, qatorlar = _qoida_varaq(s, vx, vy, [(0, (8, 20)), (1, (20, 32)), (2, (32, 44)), (1, (70, 88))])
    taxta = _in_taxta(TX, TY, TK)
    joy = lambda son: _in_joy(son, TX, TY, TK)
    p1, p2, p7 = joy(1), joy(2), joy(7)
    FK = 0.8
    fig = {0: p1, 60: p1, 63: (p1[0] + (p2[0] - p1[0]) / 2, p1[1] - 10), 66: p2, 72: p2, 82: p7, 100: p7}
    ona_fig_joy = joy(3)
    figuralar = (f'<g transform="translate({ona_fig_joy[0] + 4} {ona_fig_joy[1]})">{_figura(MUHIT, FK)}</g>'
                 f'<g {s.yur(p7, fig)}>{_figura(QUYOSH, FK)}</g>')
    # zar: bola oʻng tomonida, oladi (46), silkitadi, tashlaydi (54..58) — bir
    Z0, Z1 = (254, 232), (256, 254)
    zy = {0: Z0, 46: Z0, 48: (Z0[0], Z0[1] - 12), 50: (Z0[0] - 3, Z0[1] - 16), 52: (Z0[0] + 2, Z0[1] - 12), 54: (Z0[0] - 2, Z0[1] - 16),
          56: ((Z0[0] + Z1[0]) / 2, Z1[1] - 12), 58: Z1, 100: Z1}
    aylan = s.bur(0, {0: 0, 54: 0, 58: 360, 100: 360}, nuqta=(0, 0), ease='ease-out')
    zar = (f'<ellipse cx="{Z1[0]}" cy="{Z1[1] + 9}" rx="9" ry="2" fill="{SIYOH}" opacity="0.15"/>'
           f'<g {s.yur(Z1, zy)}><g {aylan}><g transform="scale(0.8)"><g {s.korin((0, 56), kalit=False)}>{_zar(4)}</g>'
           f'<g {s.korin((56, 99.98))}>{_zar(1)}</g></g></g></g>')
    tut = lambda v: (v[0] + 2, v[1] - 14)
    qy = [q for _, q in qatorlar]
    bq = {0: (226, 214), 4: (226, 214)}
    for i, (a, b) in enumerate([(8, 20), (20, 32), (32, 44)]):
        bq[a + 1] = bq[b - 2] = (vx + 22, qy[i] + 2)
    bq.update({45: (Z0[0] + 1, Z0[1] - 4), 46: (Z0[0] + 1, Z0[1] - 4)})
    bq.update({t_: (v[0] + 1, v[1] - 4) for t_, v in zy.items() if 48 <= t_ <= 54})
    bq.update({57: (246, 214), 59: tut(p1), 60: tut(p1)})
    bq.update({t_: tut(v) for t_, v in fig.items() if 60 <= t_ <= 82})
    bq.update({86: (226, 214), 100: (226, 214)})
    _qol_yoli(bola, 'ch', (226, 214), bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (290, 230)), tomon='past')
    bola.qara(-8, 6, yol={0: (-8, 3), 6: (-8, 3), 8: (-7, 2), 44: (-7, 2), 46: (-2, 8), 60: (-6, 9), 84: (-6, 9), 88: (-10, 2), 100: (-10, 2)})
    bola.kul(0, 99).qis(84)
    # ona: varaqni chap pastki burchagidan ushlaydi
    ona.qol('ong', _koz_ostida(ona, 'ong', (vx - 28, vy + 10)), tomon='past')
    ona.qara(7, 3, yol={0: (7, 3), 46: (7, 3), 50: (8, 8), 100: (8, 8)}).kul(0, 99)
    for a, b in [(9, 18), (21, 30), (33, 42), (72, 82)]:
        ona.gapir(a, b, qadam=3, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + taxta + figuralar + zar
                 + varaq + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(p7[0] - 12, p7[1] - 30, 0.6), (p7[0] + 14, p7[1] - 26, 0.6)], 82, 96))


def _xafa_yuz(k=1.0):
    """Pufak uchun: xafa yuzcha (his-tuygʻuni nomlash) — sariq doira, pastga egilgan ogʻiz."""
    return (f'<g transform="scale({k})"><circle r="13" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<circle cx="-4.5" cy="-2.5" r="1.8" fill="{SIYOH}"/><circle cx="4.5" cy="-2.5" r="1.8" fill="{SIYOH}"/>'
            f'<path d="M-7 -7.5 L-2.5 -6 M7 -7.5 L2.5 -6" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M-5 7 Q0 2.5 5 7" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/></g>')


@sahna('a_stol_oyini', 2)
def a_stol_oyini_2():
    """Ona figurasini oxirgi katakka yetkazadi — u yutdi (bayroq, uchqun). Bola xafa: qoshi tushadi, qoʻllarini
    chalishtiradi. Ona unga oʻgirilib, qoʻlini bolaning yelkasiga qoʻyib, his-tuygʻuni nomlaydi (pufakda xafa yuzcha
    va yurak). Bola asta yumshaydi, jilmayadi."""
    s = Sahna(14)
    ona, bola = _sy_odamlar(s, BX=240, OX=76)
    TX, TY = 196, 226
    joy = lambda son: _in_joy(son, TX, TY)
    FK = 0.8
    p10, p11, p12 = joy(10), joy(11), joy(12)
    oyol = {0: p10, 5: p10, 8: ((p10[0] + p11[0]) / 2, p10[1] - 10), 11: p11, 14: ((p11[0] + p12[0]) / 2, p11[1] - 10), 17: p12, 100: p12}
    bp = joy(8)
    figuralar = (f'<g transform="translate({bp[0]} {bp[1]})">{_figura(QUYOSH, FK)}</g>'
                 f'<g {s.yur(p12, oyol)}>{_figura(MUHIT, FK)}</g>')
    tut = lambda v: (v[0] - 2, v[1] - 14)
    dam_o = (156, 248)
    oq = {0: dam_o, 2: dam_o, 4: tut(p10), 5: tut(p10)}
    oq.update({t_: tut(v) for t_, v in oyol.items() if 5 <= t_ <= 17})
    yelka = (bola.sahnaga(-16.5, -93)[0] + 4, 196)
    oq.update({21: dam_o, 30: dam_o, 36: yelka, 100: yelka})
    _qol_yoli(ona, 'ong', yelka, oq)
    ona.qara(6, 8, yol={0: (6, 8), 20: (6, 8), 26: (9, 2), 100: (9, 2)}).kul(0, 22, 60, 99, kalit=True).gapir(36, 52, qadam=4, kalit=False)
    ona.gapir(62, 70, qadam=4, kalit=False)
    # bola: 20..64 xafa — qoshi va ogʻzi; qoʻllar chalishgan; boshi biroz egik
    bola.qatlam('qosh_xafa', (19, 64), kalit=False).qatlam('ogiz_xafa', (19, 62), kalit=False)
    bola.kul(0, 17, 72, 99).qara(-4, 8, yol={0: (-6, 8), 18: (-6, 8), 22: (-2, 10), 52: (-2, 10), 58: (-8, 2), 100: (-8, 2)})
    bola.bosh(0, {0: 0, 20: 0, 26: 6, 54: 6, 62: 0, 100: 0})
    dam_ch, dam_ong = (224, 232), (282, 232)
    kch, kong = (bola.sahnaga(0, -70)[0] + 14, 206), (bola.sahnaga(0, -70)[0] - 14, 202)
    _qol_yoli(bola, 'ch', dam_ch, {0: dam_ch, 20: dam_ch, 26: kch, 60: kch, 68: dam_ch, 100: dam_ch})
    _qol_yoli(bola, 'ong', dam_ong, {0: dam_ong, 20: dam_ong, 26: kong, 60: kong, 68: dam_ong, 100: dam_ong})
    yurak_ = yurak(13, -1, 0.9)
    gap = f'<g transform="translate(-9 0)">{_xafa_yuz(0.9)}</g>{yurak_}'
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _in_taxta(TX, TY) + figuralar
                 + bola.qol_svg('ong') + bola.qol_svg('ch') + ona.qol_svg('ong')
                 + chaqna(s, [(p12[0] - 12, p12[1] - 28, 0.6), (p12[0] + 12, p12[1] - 32, 0.6)], 16, 30)
                 + pufak(128, 52, 64, 44, dum=(-18, 40), ich=gap, style=s.mayin((34, 70), kalit=False))
                 + yurak(196, 112, 1.2, s.suz(72, 96, dy=-14, kalit=True)))


# shashka: 6 × 6 boʻlak (mahalliy, yuqoridan), qora kataklarda donalar; ona chapda (ANOR), bola oʻngda (QUYOSH)
SH_N, SH_C = 6, 14
SH_M = (196, 232)                 # stolda markazi
SH_YASSI = 0.5


def _sh_xy(u, q):
    return (-SH_N * SH_C / 2 + (u + 0.5) * SH_C, -SH_N * SH_C / 2 + (q + 0.5) * SH_C)


def _sh_taxta():
    W = SH_N * SH_C
    nat = (f'<rect x="{-W / 2 - 4}" y="{-W / 2 - 4}" width="{W + 8}" height="{W + 8}" rx="3" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2" vector-effect="non-scaling-stroke"/>'
           f'<rect x="{-W / 2}" y="{-W / 2}" width="{W}" height="{W}" fill="{QUYOSH_OCH}"/>')
    for u in range(SH_N):
        for q in range(SH_N):
            if (u + q) % 2:
                x, y = _sh_xy(u, q)
                nat += f'<rect x="{x - SH_C / 2}" y="{y - SH_C / 2}" width="{SH_C}" height="{SH_C}" fill="{TANA}"/>'
    return nat + f'<rect x="{-W / 2}" y="{-W / 2}" width="{W}" height="{W}" fill="none" stroke="{SIYOH}" stroke-width="1.2" vector-effect="non-scaling-stroke"/>'


def _sh_dona(rang):
    return (f'<circle r="5.4" fill="{rang}" stroke="{SIYOH}" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
            f'<circle r="3" fill="none" stroke="{SIYOH}" stroke-width="0.8" opacity="0.5" vector-effect="non-scaling-stroke"/>')


def _sh_stolga(v):
    return (SH_M[0] + v[0], SH_M[1] + v[1] * SH_YASSI)


@sahna('a_stol_oyini', 3)
def a_stol_oyini_3():
    """Shashka. Bola donasini tanlab, qoʻlini ustida ushlab turadi. Ona soʻraydi (pufakda soʻroq): «Nega shu
    yurishni tanlading?». Bola oʻylab tushuntiradi — lupada ikki yoʻl uzuq strelka bilan: oddiy yurish va
    onaning donasi ustidan sakrash; sakrash sariq boʻlib tanlanadi. Bola sakraydi, onaning donasi olinadi."""
    s = Sahna(15)
    ona, bola = _sy_odamlar(s, BX=262, OX=60)
    biz = [(5, 0), (5, 2), (4, 5), (5, 4)]
    ular = [(0, 1), (1, 0), (0, 3), (1, 4), (0, 5)]
    tanla, nishon, yegan, oddiy = (4, 3), (2, 1), (3, 2), (3, 4)
    A, Bj, Yj, Oj = _sh_xy(*tanla), _sh_xy(*nishon), _sh_xy(*yegan), _sh_xy(*oddiy)
    yur = {0: A, 60: A, 64: ((A[0] + Bj[0]) / 2, (A[1] + Bj[1]) / 2 - 6), 68: Bj, 100: Bj}

    def ich():
        nat = _sh_taxta()
        nat += ''.join(f'<g transform="translate({_sh_xy(*p)[0]} {_sh_xy(*p)[1]})">{_sh_dona(QUYOSH)}</g>' for p in biz)
        nat += ''.join(f'<g transform="translate({_sh_xy(*p)[0]} {_sh_xy(*p)[1]})">{_sh_dona(ANOR)}</g>' for p in ular)
        nat += f'<g {s.korin((0, 68), kalit=False)}><g transform="translate({Yj[0]} {Yj[1]})">{_sh_dona(ANOR)}</g></g>'
        halqa = f'<circle r="8.5" fill="none" stroke="{QUYOSH}" stroke-width="2.4" vector-effect="non-scaling-stroke" {s.mayin((4, 60), kalit=False, otish=3)}/>'
        nat += f'<g {s.yur(Bj, yur)}>{halqa}{_sh_dona(QUYOSH)}</g>'
        # oʻylash: ikki yoʻl uzuq strelka bilan; sakrash sariq boʻlib tanlanadi
        o1 = (f'<g {s.mayin((30, 50), kalit=False, otish=3)}>'
              f'<path d="M{A[0] - 3:.1f} {A[1] + 3:.1f} L{Oj[0] + 3:.1f} {Oj[1] - 3:.1f}" stroke="{SIYOH}" stroke-width="2" stroke-dasharray="3 2.5" '
              f'stroke-linecap="round" vector-effect="non-scaling-stroke"/></g>')
        jump = f'M{A[0] - 2:.1f} {A[1] - 4:.1f} Q{Yj[0] + 2:.1f} {Yj[1] - 10:.1f} {Bj[0] + 3:.1f} {Bj[1] + 1:.1f}'
        o2 = (f'<g {s.mayin((36, 62), kalit=False, otish=3)}><path d="{jump}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-dasharray="3 2.5" '
              f'stroke-linecap="round" vector-effect="non-scaling-stroke"/></g>'
              f'<g {s.mayin((46, 62), kalit=False, otish=2)}><path d="{jump}" fill="none" stroke="{SIYOH}" stroke-width="4.6" vector-effect="non-scaling-stroke"/>'
              f'<path d="{jump}" fill="none" stroke="{QUYOSH}" stroke-width="2.6" vector-effect="non-scaling-stroke"/></g>')
        return nat + o1 + o2

    stol = f'<g transform="translate({SH_M[0]} {SH_M[1]}) scale(1 {SH_YASSI})">{ich()}</g>'
    LX, LY, LR, LK = 158, 78, 54, 1.5
    nish = _sh_stolga(((A[0] + Bj[0]) / 2, (A[1] + Bj[1]) / 2))
    lupa = _lupa(s, (LX, LY), LR, f'<g transform="scale({LK}) translate({-(A[0] + Bj[0]) / 2:.1f} {-(A[1] + Bj[1]) / 2:.1f})">{ich()}</g>', nish)
    # olingan dona: stol chetida (bola tomonida) paydo boʻladi
    ol = f'<g {s.korin((72, 99.98))}><g transform="translate(262 252) scale(1 0.6)">{_sh_dona(ANOR)}</g></g>'
    ust = lambda v: (_sh_stolga(v)[0] + 2, _sh_stolga(v)[1] - 6)
    dam = (240, 252)
    bq = {0: dam, 2: dam, 6: ust(A), 58: ust(A), 60: ust(A)}
    bq.update({t_: ust(v) for t_, v in yur.items() if 60 <= t_ <= 68})
    bq.update({70: (ust(Yj)[0], ust(Yj)[1]), 72: (256, 246), 76: dam, 100: dam})
    _qol_yoli(bola, 'ch', dam, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (292, 250)), tomon='past')
    bola.qara(-8, 8, yol={0: (-8, 8), 12: (-8, 8), 16: (-10, 2), 26: (-10, 2), 30: (-6, 9), 100: (-6, 9)}).kul(64, 99).gapir(32, 56, qadam=4, kalit=False)
    ona.qol('ong', _koz_ostida(ona, 'ong', (128, 250)), tomon='past')
    ona.qara(8, 6, yol={0: (8, 6), 10: (9, 2), 30: (9, 2), 34: (8, 7), 100: (8, 7)}).kul(0, 10, 30, 99).gapir(12, 26, qadam=4, kalit=False)
    savol = _sorov_belgi(0, 2, 1.5, KUBIK)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + stol + ol + lupa
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + pufak(30, 36, 42, 40, dum=(22, 36), ich=savol, style=s.mayin((10, 32), kalit=False))
                 + chaqna(s, [(LX - 50, LY + 24, 0.6), (LX + 52, LY - 22, 0.6)], 68, 84))


# ---------------- a_vaqt: Kun tartibi va soat ----------------

KT_W, KT_H = 36, 46


def _oy_yarim(x, y, r=8, rang=QUYOSH):
    """Yarim oy (hilol): (x, y) — markazi."""
    return (f'<path d="M{x + r * 0.3:.1f} {y - r:.1f} A{r} {r} 0 1 0 {x + r * 0.3:.1f} {y + r:.1f} A{r * 0.78:.1f} {r * 0.78:.1f} 0 1 1 {x + r * 0.3:.1f} {y - r:.1f} Z" '
            f'fill="{rang}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>')


def _nurli_quyosh(x, y, r=7, yarim=False):
    """Kichik quyosh nurlari bilan; yarim=True: ufqdan chiqayotgan (pastki yarmi yashirin)."""
    burchak = range(180, 361, 45) if yarim else range(0, 360, 45)
    nur = ''.join(f'<path d="M{x + (r + 2.5) * math.cos(math.radians(a)):.1f} {y + (r + 2.5) * math.sin(math.radians(a)):.1f} '
                  f'L{x + (r + 6.5) * math.cos(math.radians(a)):.1f} {y + (r + 6.5) * math.sin(math.radians(a)):.1f}" stroke="{SIYOH}" '
                  f'stroke-width="1.8" stroke-linecap="round"/>' for a in burchak)
    if yarim:
        return nur + f'<path d="M{x - r} {y} A{r} {r} 0 0 1 {x + r} {y} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
    return nur + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6"/>'


def _kun_karta(tur, w=KT_W, h=KT_H):
    """Kun tartibi kartasi (0, 0 — markazi): 'ertalab' — ufqdan chiqayotgan quyosh; 'tushlik' — tepada quyosh,
    bugʻ chiqayotgan kosa; 'kech' — toʻq fon, yarim oy va yulduzlar."""
    fon = {'ertalab': QUYOSH_OCH, 'tushlik': AQL_FON, 'kech': KULRANG}[tur]
    nat = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="5" fill="{fon}" stroke="{SIYOH}" stroke-width="2"/>'
    if tur == 'ertalab':
        nat += (_nurli_quyosh(0, 6, 9, yarim=True)
                + f'<path d="M{-w / 2 + 3} 6 H{w / 2 - 3}" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
                + f'<path d="M{-w / 2 + 2} 7 H{w / 2 - 2} V{h / 2 - 5} Q{w / 2 - 2} {h / 2 - 2} {w / 2 - 5} {h / 2 - 2} H{-w / 2 + 5} '
                  f'Q{-w / 2 + 2} {h / 2 - 2} {-w / 2 + 2} {h / 2 - 5} Z" fill="{MUHIT}" opacity="0.8"/>')
    elif tur == 'tushlik':
        nat += (_nurli_quyosh(0, -12, 6)
                + ''.join(f'<path d="M{dx} 1 q-2.5 -3 0 -6" fill="none" stroke="{KULRANG}" stroke-width="1.6" stroke-linecap="round"/>' for dx in (-5, 0, 5))
                + f'<path d="M-12 4 H12 Q11 16 0 16 Q-11 16 -12 4 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
                + f'<path d="M-9 8 H9" stroke="{ANOR}" stroke-width="2" stroke-linecap="round"/>')
    else:
        nat += (_oy_yarim(-4, -4, 10)
                + f'<g transform="translate(10 -13) scale(0.42)">{_yulduz()}</g><g transform="translate(9 9) scale(0.34)">{_yulduz()}</g>'
                + f'<g transform="translate(-10 13) scale(0.3)">{_yulduz()}</g>')
    return nat


@sahna('a_vaqt', 1)
def a_vaqt_1():
    """Rasmli kun tartibi: stolda uch karta aralash turibdi. Ona «ertalab» kartasini (ufqdan chiqayotgan quyosh)
    birinchi oʻringa qoʻyadi, bola «tushlik» (kosa) va «kechqurun» (oy, yulduz) kartalarini ketidan teradi. Keyin
    kartalar navbat bilan yonadi va ostida tartib strelkasi chiziladi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=244, OX=56)
    S = QC_STOL
    cy = S - KT_H / 2
    qator = {'ertalab': 118, 'tushlik': 158, 'kech': 198}
    bosh = {'ertalab': (84, -10), 'tushlik': (236, 9), 'kech': (276, -8)}
    rej = [('ertalab', ona, 'ong', 6, 16), ('tushlik', bola, 'ch', 24, 36), ('kech', bola, 'ch', 42, 54)]
    nat, qolda = '', {(ona, 'ong'): '', (bola, 'ch'): '', (bola, 'ong'): ''}
    yollar = {(ona, 'ong'): {}, (bola, 'ch'): {}, (bola, 'ong'): {}}
    for tur, odam, yon, a, b in rej:
        bx, bur = bosh[tur]
        qx = qator[tur]
        karta = _kun_karta(tur)
        nat += (f'<g {s.korin((0, a), kalit=False)}><g transform="translate({bx} {cy}) rotate({bur})">{karta}</g></g>'
                f'<g {s.korin((b, 99.98))}><g {_puls(s, 58 + 10 * list(qator).index(tur), 0, qx, S)}><g transform="translate({qx} {cy})">{karta}</g></g></g>')
        y = yollar[(odam, yon)]
        y.update({a - 4: (bx, S - KT_H - 6), a: (bx, S - KT_H + 4), (a + b) / 2: ((bx + qx) / 2, S - KT_H - 16),
                  b: (qx, S - KT_H + 4), b + 3: (qx, S - KT_H - 8)})
    dam = {(ona, 'ong'): (92, 266), (bola, 'ch'): (252, 262), (bola, 'ong'): (292, 258)}
    for (odam, yon), y in yollar.items():
        navbatma(y, [(a, b) for _, k, yn, a, b in rej if (k, yn) == (odam, yon)])
        d = dam[(odam, yon)]
        y[0] = y[min(y) - 5] = d
        y[max(y) + 4] = d
        y[100] = d
        _qol_yoli(odam, yon, d, y, tomon='tashqi' if odam is bola else 'past')
    for tur, odam, yon, a, b_ in rej:
        qolda[(odam, yon)] += odam.kaftda(yon, f'<g {s.korin((a, b_), kalit=False)}>{_kun_karta(tur)}</g>', siljish=(0, (KT_H / 2 - 4) / odam.k))
    ona.qara(8, 6, yol={0: (8, 6), 56: (8, 6), 60: (4, 8), 70: (8, 8), 80: (11, 8), 90: (9, 0), 100: (9, 0)}).kul(0, 99)
    ona.gapir(8, 16, qadam=4, kalit=False).gapir(58, 66, qadam=4, kalit=False)
    bola.qara(-8, 6, yol={0: (-8, 6), 56: (-8, 6), 60: (-11, 8), 70: (-6, 8), 80: (-2, 8), 90: (-9, 0), 100: (-9, 0)}).kul(0, 99)
    bola.gapir(68, 76, qadam=4, kalit=False).gapir(78, 86, qadam=4, kalit=False)
    strelka = (f'<g {s.mayin((58, 99.98), otish=4)}><path d="M102 {S + 18} H214" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/>'
               f'<path d="M206 {S + 12} L215 {S + 18} L206 {S + 24}" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + nat + strelka
                 + ona.qol_svg('ong') + qolda[(ona, 'ong')] + bola.qol_svg('ch') + qolda[(bola, 'ch')]
                 + bola.qol_svg('ong') + qolda[(bola, 'ong')]
                 + chaqna(s, [(100, 196, 0.6), (232, 194, 0.6)], 88, 99))


def _uycha(x, y, k=1.0):
    """Kichik uy (buvining uyi): (x, y) — pastki oʻrtasi."""
    return (f'<g transform="translate({x} {y}) scale({k})"><rect x="-10" y="-13" width="20" height="13" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M-13 -12 L0 -23 L13 -12 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<rect x="-3" y="-8" width="6" height="8" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.2"/></g>')


def _kun_sahifa(tur, w, h):
    """Kecha / bugun / ertaga sahifasi (0, 0 — markazi). Tepasida halqalar (kalendar varagʻi)."""
    if tur == 'kecha':          # bogʻda top oʻynadik
        chegara = f'stroke="{SIYOH}" stroke-width="2"'
        ich = (f'<path d="M{-w / 2 + 2} 8 Q0 2 {w / 2 - 2} 8 V{h / 2 - 5} Q{w / 2 - 2} {h / 2 - 2} {w / 2 - 5} {h / 2 - 2} H{-w / 2 + 5} '
               f'Q{-w / 2 + 2} {h / 2 - 2} {-w / 2 + 2} {h / 2 - 5} Z" fill="{MUHIT}"/>'
               f'<rect x="-11" y="-6" width="3" height="11" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1"/><circle cx="-9.5" cy="-9" r="7" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.4"/>'
               f'<circle cx="8" cy="9" r="5.5" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.4"/><path d="M3 8 Q8 5 13 8" fill="none" stroke="{OQ}" stroke-width="1.2"/>')
        fon = AQL_FON
    elif tur == 'bugun':        # rasm chizyapmiz
        chegara = f'stroke="{SIYOH}" stroke-width="2"'
        ich = (f'<rect x="-13" y="-10" width="24" height="22" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4" transform="rotate(-6)"/>'
               + _nurli_quyosh(-2, 0, 4.5)
               + f'<g transform="translate(10 6) rotate(35)"><rect x="-2.6" y="-13" width="5.2" height="18" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="1.2"/>'
                 f'<path d="M-2.6 5 L0 10 L2.6 5 Z" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.2" stroke-linejoin="round"/></g>')
        fon = QUYOSH_OCH
    else:                       # ertaga buvinikiga boramiz
        chegara = f'stroke="{SIYOH}" stroke-width="2" stroke-dasharray="4 3"'
        ich = _uycha(-3, 14, 1.15) + f'<g transform="translate(12 -10) scale(0.7)">{yurak(0, 0)}</g>'
        fon = OQ
    halqa = ''.join(f'<rect x="{dx - 1.6}" y="{-h / 2 - 5}" width="3.2" height="9" rx="1.6" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="1"/>' for dx in (-w / 4, w / 4))
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{fon}" {chegara}/>' + ich + halqa


def _egri_strelka(x1, x2, y, egik=-10, rang=SIYOH):
    """Egri strelka x1 dan x2 ga (y balandlikda, oʻrtasi egik px yuqorida)."""
    yon = 1 if x2 > x1 else -1
    return (f'<path d="M{x1} {y} Q{(x1 + x2) / 2} {y + egik * 2} {x2} {y}" fill="none" stroke="{rang}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M{x2 - yon * 7} {y - 6} L{x2} {y} L{x2 - yon * 8} {y + 2}" fill="none" stroke="{rang}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')


@sahna('a_vaqt', 2)
def a_vaqt_2():
    """Kecha, bugun, ertaga: stolda uchta kalendar varagʻi. Chapdagisi — kecha (bogʻda top oʻynadik, ustida
    orqaga egri strelka), oʻrtadagisi — bugun (sariq ramka, rasm chizyapmiz), oʻngdagisi — ertaga (uzuq ramka,
    buvining uyi va yurak, ustida oldinga strelka). Ona kecha va bugunni koʻrsatib aytadi, bola ertagani
    koʻrsatib gapiradi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=262, OX=56)
    S = QC_STOL
    L = 212                                                  # kalendar tokchasi (stol ustida, ikki oyoqchada)
    tokcha_ = (f'<rect x="114" y="{L}" width="7" height="{S - L}" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2"/>'
               f'<rect x="210" y="{L}" width="7" height="{S - L}" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2"/>'
               f'<rect x="104" y="{L}" width="122" height="7" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="2"/>')
    kartalar = [('kecha', 128, 32, 42), ('bugun', 166, 38, 50), ('ertaga', 204, 32, 42)]
    davr = {'kecha': (6, 30), 'bugun': (36, 60), 'ertaga': (66, 92)}
    nat = ''
    for tur, x, w, h in kartalar:
        a, b_ = davr[tur]
        nat += f'<g {_puls(s, a + 2, 0, x, L)}><g transform="translate({x} {L - h / 2})">{_kun_sahifa(tur, w, h)}</g></g>'
    bugun_ramka = f'<rect x="{166 - 22}" y="{L - 54}" width="44" height="56" rx="6" fill="none" stroke="{QUYOSH}" stroke-width="3.2"/>'
    strelkalar = (f'<g {s.mayin((6, 99.98), otish=3)}>{_egri_strelka(140, 116, L - 50, egik=-5)}</g>'
                  f'<g {s.mayin((66, 99.98), otish=3)}>{_egri_strelka(192, 216, L - 50, egik=-5)}</g>')
    dam_o = (92, 266)
    kch, bgn = (118, L - 10), (152, L - 10)                    # varaqlarning pastki chap burchagi: rasm ochiq qoladi
    oq = {0: dam_o, 4: dam_o, 8: kch, 28: kch, 38: bgn, 58: bgn, 64: dam_o, 100: dam_o}
    _qol_yoli(ona, 'ong', dam_o, oq, tomon='past')          # tirsak pastda: qoʻl yuz oldidan oʻtmaydi
    dam_b = (268, 264)
    ert = (216, L - 14)                                      # varaqning pastki oʻng burchagi: qoʻl iyakdan pastda oʻtadi
    bq = {0: dam_b, 64: dam_b, 68: ert, 90: ert, 94: dam_b, 100: dam_b}
    _qol_yoli(bola, 'ch', dam_b, bq, tomon='past')
    bola.qol('ong', _koz_ostida(bola, 'ong', (308, 258)), tomon='past')
    ona.qara(8, 6, yol={0: (8, 6), 6: (6, 8), 34: (8, 8), 62: (11, 3), 100: (11, 3)}).kul(0, 99)
    ona.gapir(10, 26, qadam=4, kalit=False).gapir(40, 56, qadam=4, kalit=False)
    bola.qara(-8, 6, yol={0: (-8, 6), 6: (-12, 8), 34: (-8, 8), 64: (-3, 8), 100: (-3, 8)}).kul(0, 99)
    bola.gapir(22, 28, qadam=3, kalit=False).gapir(52, 58, qadam=3, kalit=False).gapir(70, 88, qadam=4, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + tokcha_ + nat + bugun_ramka + strelkalar
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(226, L - 50, 0.6), (184, L - 60, 0.5)], 74, 92))


def _oyinchoq_soat(s, x, y, r, daq_kalit, daq_kadr, soat_kalit, soat_kadr, yarim_oraliq):
    """Oʻyinchoq soat (raqamsiz: 12 ta belgi, 12/3/6/9 da kattaroq). Daqiqa millari (uzun, qizil) va soat mili
    (kalta, toʻq) burchak bilan aylanadi (0° — tepada). yarim_oraliq: oʻng yarmi sariq toʻladigan payt (a, b)."""
    yarim_r = (r - 6) / 2
    aylana = math.pi * 2 * yarim_r
    a, b = yarim_oraliq
    yarim = (f'<g transform="rotate(-90 {x} {y})"><circle cx="{x}" cy="{y}" r="{yarim_r:.2f}" fill="none" stroke="{QUYOSH}" stroke-width="{2 * yarim_r:.2f}" '
             + s.harakat(f'stroke-dasharray:{aylana / 2:.2f}px {aylana:.2f}px',
                         {0: f'stroke-dasharray:0px {aylana:.2f}px', a: f'stroke-dasharray:0px {aylana:.2f}px',
                          b: f'stroke-dasharray:{aylana / 2:.2f}px {aylana:.2f}px', 100: f'stroke-dasharray:{aylana / 2:.2f}px {aylana:.2f}px'},
                         ease='linear')[:-1] + ';opacity:0.75"/></g>')
    belgi = ''
    for i in range(12):
        ug = math.radians(i * 30 - 90)
        r1 = r - 4
        r2 = r - (11 if i % 3 == 0 else 7)
        belgi += (f'<path d="M{x + r1 * math.cos(ug):.1f} {y + r1 * math.sin(ug):.1f} L{x + r2 * math.cos(ug):.1f} {y + r2 * math.sin(ug):.1f}" '
                  f'stroke="{SIYOH}" stroke-width="{3 if i % 3 == 0 else 1.8}" stroke-linecap="round"/>')
    oyoq = ''.join(f'<path d="M{x + dx} {y + r - 4} L{x + dx * 1.5} {y + r + 12}" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>' for dx in (-18, 18))
    daq = (f'<g {s.bur(daq_kalit, daq_kadr, nuqta=(x, y), ease="linear")}>'
           f'<path d="M{x} {y + 5} L{x} {y - r + 9}" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
           f'<path d="M{x} {y + 5} L{x} {y - r + 9}" stroke="{ANOR}" stroke-width="2.6" stroke-linecap="round"/></g>')
    soat_ = (f'<g {s.bur(soat_kalit, soat_kadr, nuqta=(x, y), ease="linear")}>'
             f'<path d="M{x} {y + 4} L{x} {y - r * 0.5}" stroke="{SIYOH}" stroke-width="6" stroke-linecap="round"/></g>')
    return (oyoq + f'<circle cx="{x}" cy="{y}" r="{r + 4}" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r - 2}" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>' + yarim + belgi + soat_ + daq
            + f'<circle cx="{x}" cy="{y}" r="3.6" fill="{SIYOH}"/>')


@sahna('a_vaqt', 3)
def a_vaqt_3():
    """Soat: butun va yarim soat (raqamsiz oʻyinchoq soat). Avval butun soat: uzun mil tepada (12 belgisi yonadi).
    Bola uzun milni ushlab, oʻng tomondan pastgacha aylantiradi — soat mili biroz siljiydi, oʻng yarmi sariq
    toʻladi: yarim soat (pastdagi belgi yonadi). Ona aytadi, bola takrorlaydi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=250, OX=52)
    X, Y, R = 164, 190, 40
    A0, A1 = 36, 58
    daq_kadr = {0: 0, A0: 0, A1: 180, 100: 180}
    soat_kadr = {0: 90, A0: 90, A1: 105, 100: 105}
    soat_ = _oyinchoq_soat(s, X, Y, R, 180, daq_kadr, 105, soat_kadr, (A0, A1))
    uch = lambda g: (X + (R - 12) * math.sin(math.radians(g)), Y - (R - 12) * math.cos(math.radians(g)))
    dam = (232, 262)
    bq = {0: dam, 26: dam, 32: uch(0), A0: uch(0)}
    for i in range(1, 7):
        t_ = A0 + (A1 - A0) * i / 6
        bq[round(t_, 2)] = uch(180 * i / 6)
    bq.update({A1 + 4: dam, 100: dam})
    _qol_yoli(bola, 'ch', dam, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (300, 258)), tomon='past')
    ona.qol('ong', _koz_ostida(ona, 'ong', (X - R - 4, Y + 18)), tomon='past')
    belgilar = (f'<g {s.pop(6, 30, kalit=False)}><circle cx="{X}" cy="{Y - R + 3}" r="5" fill="none" stroke="{QUYOSH}" stroke-width="3"/></g>'
                f'<g {s.pop(62, 96)}><circle cx="{X}" cy="{Y + R - 3}" r="5" fill="none" stroke="{QUYOSH}" stroke-width="3"/></g>')
    ona.qara(8, 4).kul(0, 99).gapir(8, 20, qadam=4, kalit=False).gapir(62, 74, qadam=4, kalit=False)
    bola.qara(-8, 2, yol={0: (-8, 2), 30: (-8, 2), 34: (-6, 6), 60: (-6, 6), 64: (-8, 2), 100: (-8, 2)}).kul(0, 99)
    bola.gapir(22, 28, qadam=3, kalit=False).gapir(78, 88, qadam=4, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + soat_ + belgilar
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(X + R + 12, Y - 30, 0.6), (X - R - 10, Y - 34, 0.6)], 60, 78))


# ---------------- q_dim_dim: Dim-dim ----------------
# Hamma qatorda turadi: chapda boshlovchi — ona, keyin ota, opasi (qiz) va bola. Jim turish — ogʻiz qisilgan
# («mmm» qatlami); kulgan oʻyindan chiqadi: bir chetga oʻtib, xira tortadi.

DD_X = {'ona': 50, 'ota': 132, 'qiz': 208, 'bola': 280}


def _dd_odamlar(s):
    ona = Ona(s, DD_X['ona'], k=0.86, holat='tik')
    ota = Ota(s, DD_X['ota'], k=0.84)
    qiz = _ortoq(s, DD_X['qiz'], k=1.0)
    bola = _bola(s, DD_X['bola'], k=1.0)
    return ona, ota, qiz, bola


def _jim_belgi():
    """Pufak uchun: «jim» — yuzcha, ogʻzi oldida tik barmoq."""
    return (f'<circle r="13" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<circle cx="-4.5" cy="-3" r="1.6" fill="{SIYOH}"/><circle cx="4.5" cy="-3" r="1.6" fill="{SIYOH}"/>'
            f'<path d="M-5 6 H5" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
            f'<rect x="-2.6" y="-1" width="5.2" height="16" rx="2.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.8"/>')


def _kulgili_yuz(s, ona, a, b, tur='til'):
    """Boshlovchi kulgili yuz qiladi: tur 'til' — til chiqarib, qoshlar baland, kaftlar quloq yonida silkinadi;
    'o' — ogʻiz «o», bosh u yoq-bu yoqqa."""
    ona.qatlam('qosh_baland', (a, b), kalit=False).qatlam('ogiz_til' if tur == 'til' else 'ogiz_o', (a, b), kalit=False)
    ona.bosh(0, {0: 0, a: 0, a + 3: 8, a + 7: -8, a + 11: 8, a + 15: -8, a + 19: 8, min(a + 23, b): 0, 100: 0})
    qx, qy = ona.yuz_sahnada('koz')
    for yon, z in (('ch', -1), ('ong', 1)):
        p1 = (qx + z * 30, qy - 2)
        p2 = (qx + z * 32, qy - 12)
        yol = {0: 'dam', a - 3: 'dam', 100: 'dam'}
        t, i = a, 0
        while t < b - 3:
            yol[t] = p1 if i % 2 == 0 else p2
            t += 3.5
            i += 1
        yol[b] = 'dam'
        ona.qol(yon, 'dam', {k: (v if isinstance(v, str) else _koz_ostida(ona, yon, v)) for k, v in yol.items()}, tomon='tashqi')
    return ona


def _chiqish(s, a, b, dx=0, dy=8, xira=0.35):
    """Oʻyindan chiqish: a..b da biroz siljib, xira tortadi (oxirigacha shunday qoladi)."""
    f = lambda t, o: f'transform:translate({t * dx:.1f}px,{t * dy:.1f}px);opacity:{o}'
    return s.harakat(f(1, xira), {0: f(0, 1), a: f(0, 1), b: f(1, xira), 100: f(1, xira)})


@sahna('q_dim_dim', 1)
def q_dim_dim_1():
    """Hamma jim: ona (boshlovchi) barmogʻini labiga qoʻyib «jim» ishorasini qiladi (pufakda ham). Keyin hammaning
    ogʻzi qisilgan, kulmay turishadi; bir-biriga qarab qoʻyishadi. Bola bir lahza kulib yuborishiga oz qoladi —
    koʻzlari kuladi, lekin labini qisib chidaydi."""
    s = Sahna(12)
    ona, ota, qiz, bola = _dd_odamlar(s)
    lab = ona.yuz_sahnada('ogiz')
    ona.qol('ong', 'dam', {0: 'dam', 2: _koz_ostida(ona, 'ong', (lab[0] + 1, lab[1] + 2)), 18: _koz_ostida(ona, 'ong', (lab[0] + 1, lab[1] + 2)),
                           24: 'dam', 100: 'dam'})
    ona.qara(6, 2).qatlam('ogiz_mmm', (0, 99.98))
    for odam, q in ((ota, (-6, 2)), (qiz, (-6, 1)), (bola, (-7, 1))):
        odam.qatlam('ogiz_mmm', (16, 99.98))
    ota.qara(-6, 2, yol={0: (-6, 2), 40: (-6, 2), 44: (6, 2), 60: (6, 2), 64: (-6, 2), 100: (-6, 2)}).qatlam('qosh_baland', (20, 99.98))
    qiz.qara(-6, 1, yol={0: (-6, 1), 30: (-6, 1), 34: (6, 1), 52: (6, 1), 56: (-6, 1), 100: (-6, 1)})
    bola.qara(-7, 1, yol={0: (-7, 1), 46: (-7, 1), 50: (-3, 0), 70: (-3, 0), 74: (-7, 1), 100: (-7, 1)})
    bola.kul(50, 68, kalit=False).bosh(0, {0: 0, 50: 0, 52: 3, 54: -3, 56: 3, 58: -3, 60: 3, 62: -3, 66: 0, 100: 0})
    return s.svg(soya(DD_X['ona'], 40) + soya(DD_X['ota'], 40) + soya(DD_X['qiz'], 32) + soya(DD_X['bola'], 32)
                 + ona.chiz() + ota.chiz() + qiz.chiz() + bola.chiz()
                 + pufak(100, 40, 48, 46, dum=(-22, 34), ich=_jim_belgi(), style=s.mayin((2, 24), kalit=False)))


@sahna('q_dim_dim', 2)
def q_dim_dim_2():
    """Boshlovchi kulgili yuz qiladi: tilini chiqaradi, qoshlarini koʻtaradi, kaftlarini quloq yonida silkitadi,
    boshini u yoq-bu yoqqa tebratadi. Birinchi boʻlib ota kulib yuboradi — u oʻyindan chiqadi: bir chetga
    oʻtib, xira tortadi. Qiz va bola labini qisib chidab turibdi."""
    s = Sahna(13)
    ona, ota, qiz, bola = _dd_odamlar(s)
    _kulgili_yuz(s, ona, 6, 44)
    ona.qara(6, 2).kul(56, 99, kalit=True)
    ota.qara(-6, 2).qatlam('ogiz_mmm', (0, 40)).kul(40, 99.98).qatlam('ogiz_ochiq', (40, 99.98)).qatlam('qosh_baland', (40, 60), kalit=False)
    ota.bosh(0, {0: 0, 40: 0, 43: -6, 46: 4, 49: -6, 52: 4, 56: 0, 100: 0})
    ota.qol('ch', 'dam', {0: 'dam', 40: 'dam', 45: _koz_ostida(ota, 'ch', (DD_X['ota'] - 10, YER - 54)), 60: _koz_ostida(ota, 'ch', (DD_X['ota'] - 10, YER - 54)), 66: 'dam', 100: 'dam'})
    ota.qol('ong', 'dam', {0: 'dam', 40: 'dam', 45: _koz_ostida(ota, 'ong', (DD_X['ota'] + 10, YER - 50)), 60: _koz_ostida(ota, 'ong', (DD_X['ota'] + 10, YER - 50)), 66: 'dam', 100: 'dam'})
    for odam, q in ((qiz, (-6, 1)), (bola, (-7, 1))):
        odam.qara(*q).qatlam('ogiz_mmm', (0, 99.98))
    qiz.qatlam('qosh_baland', (20, 44), kalit=False)
    bola.qis(30, 70)
    chiq = _chiqish(s, 60, 72, dx=0, dy=-6)
    kulgi = ''.join(f'<g {s.pop(42 + i * 3, 60)}>{uchqun(DD_X["ota"] + dx, YER - 150 + dy, 0.6)}</g>' for i, (dx, dy) in enumerate(((-30, 6), (28, -2))))
    return s.svg(soya(DD_X['ona'], 40) + f'<g {chiq}>{soya(DD_X["ota"], 40) + ota.chiz()}</g>' + soya(DD_X['qiz'], 32) + soya(DD_X['bola'], 32)
                 + ona.chiz() + qiz.chiz() + bola.chiz() + kulgi)


@sahna('q_dim_dim', 3)
def q_dim_dim_3():
    """Ota allaqachon chiqqan (xira). Boshlovchi yana kulgili yuz qiladi (ogʻzi «o», boshi tebranadi). Qiz kulib
    yuboradi — u ham chiqadi. Bola oxirigacha chidadi — u gʻolib: boshi ustida yulduz, hamma chapak chaladi,
    bola endi kulib sakraydi."""
    s = Sahna(14)
    ona, ota, qiz, bola = _dd_odamlar(s)
    _kulgili_yuz(s, ona, 4, 34, tur='o')
    ona.qara(6, 2).kul(56, 99, kalit=True)
    qiz.qara(-6, 1).qatlam('ogiz_mmm', (0, 36)).kul(36, 99.98).qatlam('ogiz_ochiq', (36, 52), kalit=False)
    qiz.bosh(0, {0: 0, 36: 0, 39: -6, 42: 4, 45: -6, 48: 0, 100: 0})
    bola.qara(-7, 1, yol={0: (-7, 1), 60: (-7, 1), 64: (-4, 4), 100: (-4, 4)}).qatlam('ogiz_mmm', (0, 60)).kul(62, 99.98)
    bola.qatlam('ogiz_ochiq', (62, 99.98))
    ota.qara(6, 2).kul(0, 99.98)
    _chapaklar(ona, [(64, 92, 5)], y=-84, kalit='dam')
    _chapaklar(ota, [(64, 92, 5)], y=-84, kalit='dam')
    _chapaklar(qiz, [(66, 92, 4)], y=-62, kalit='dam')
    bola.qol('ch', 'dam', {0: 'dam', 62: 'dam', 66: (-26, -120), 96: (-26, -120), 100: 'dam'})
    bola.qol('ong', 'dam', {0: 'dam', 62: 'dam', 66: (26, -120), 96: (26, -120), 100: 'dam'})
    sakra = s.sakra(70, 80, 90, dy=-10)
    chiq = _chiqish(s, 52, 62, dx=0, dy=-4)
    ota_xira = 'style="opacity:0.35;transform:translate(0px,-6px)"'
    tepa = bola.sahnaga(0, -170)
    return s.svg(soya(DD_X['ona'], 40) + f'<g {ota_xira}>{soya(DD_X["ota"], 40) + ota.chiz()}</g>'
                 + f'<g {chiq}>{soya(DD_X["qiz"], 32) + qiz.chiz()}</g>' + soya(DD_X['bola'], 32)
                 + ona.chiz() + f'<g {sakra}>{bola.chiz()}</g>'
                 + f'<g {s.pop(64, 99.98)}><g transform="translate({tepa[0]} {tepa[1]})">{_yulduz(1.4)}</g></g>'
                 + chaqna(s, [(tepa[0] - 26, tepa[1] + 10, 0.7), (tepa[0] + 26, tepa[1] + 8, 0.7)], 66, 86))


# ---------------- q_yutuq_daftar: Harakat daftari ----------------
# Daftar stolda (perspektivada), uning oʻng beti lupada kattaroq: yozuv soʻzsiz — belgi va qoʻlyozma chiziqlari
# (chiziq asta «yoziladi»: stroke-dashoffset).

YD_D = (124, 238)                # daftar stolda (markazi)
YD_DK, YD_YASSI = 1.0, 0.5
YD_LUPA, YD_LR, YD_LK = (166, 76), 54, 2.0
YD_BET = (17, 0)                 # oʻng bet markazi (daftar ichida, mahalliy)


def _daftar(ich_chap='', ich_ong=''):
    """Ochiq daftar (yuqoridan, mahalliy; markazi 0, 0): ikki bet, chiziqlar, oʻrtada simli tikuv."""
    w, h = 34, 44
    bet = lambda x0: (f'<rect x="{x0}" y="{-h / 2}" width="{w}" height="{h}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.4" vector-effect="non-scaling-stroke"/>'
                      + ''.join(f'<path d="M{x0 + 2} {y} H{x0 + w - 2}" stroke="{AQL}" stroke-width="0.6" vector-effect="non-scaling-stroke"/>'
                                for y in range(-h // 2 + 8, h // 2 - 2, 6)))
    tikuv = ''.join(f'<circle cx="0" cy="{y}" r="1.4" fill="none" stroke="{KULRANG}" stroke-width="0.9" vector-effect="non-scaling-stroke"/>' for y in range(-h // 2 + 3, h // 2, 5))
    return (f'<rect x="{-w - 3}" y="{-h / 2 - 3}" width="{2 * w + 6}" height="{h + 6}" rx="3" fill="{QALB}" stroke="{SIYOH}" stroke-width="1.6" vector-effect="non-scaling-stroke"/>'
            + bet(-w) + bet(0) + tikuv + f'<g transform="translate({-w / 2} 0)">{ich_chap}</g><g transform="translate({w / 2} 0)">{ich_ong}</g>')


def _yozuv(s, x, y, w, a, b, rang=KUBIK, eni=1.3):
    """Qoʻlyozma chizigʻi (soʻzsiz): x..x+w da toʻlqinsimon; a..b da chapdan oʻngga yoziladi."""
    nuq, t = [], 0
    while t <= w:
        nuq.append((x + t, y + (-1.3 if (t // 2) % 2 else 0.9)))
        t += 2
    d = f'M{nuq[0][0]:.1f} {nuq[0][1]:.1f}' + ''.join(f' L{px:.1f} {py:.1f}' for px, py in nuq[1:])
    L = w * 1.6 + 4
    st = s.harakat(f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:0px',
                   {0: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:{L:.1f}px', a: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:{L:.1f}px',
                    b: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:0px', 100: f'stroke-dasharray:{L:.1f}px;stroke-dashoffset:0px'}, ease='linear')
    return (f'<path d="{d}" fill="none" stroke="{rang}" stroke-width="{eni}" stroke-linecap="round" stroke-linejoin="round" '
            f'vector-effect="non-scaling-stroke" {st}/>')


def _ruchka(k=1.0):
    """Ruchka (qoʻlda): (0, 0) — uchi, yuqori-oʻngga qiya."""
    return (f'<g transform="scale({k}) rotate(35)"><rect x="-2.4" y="-24" width="4.8" height="20" rx="1.6" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M-2.4 -4 L0 1 L2.4 -4 Z" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/></g>')


def _yd_ikkala(s, ich):
    """Daftar stolda va oʻng beti lupada."""
    stol = f'<g transform="translate({YD_D[0]} {YD_D[1]}) scale({YD_DK} {YD_DK * YD_YASSI})">{ich()}</g>'
    nishon = (YD_D[0] + YD_BET[0] * YD_DK, YD_D[1] - 4)
    lupa = _lupa(s, YD_LUPA, YD_LR, f'<g transform="scale({YD_LK}) translate({-YD_BET[0]} {-YD_BET[1]})">{ich()}</g>', nishon)
    return stol + lupa


def _yd_yozish(s, ona, vaqtlar, kalit_t=None):
    """Onaning ruchkali qoʻli daftarning oʻng betida qatorlar boʻylab yuradi. vaqtlar: [(a, b, qator_y)] —
    mahalliy (daftar) y. Qaytaradi: ruchka chizmasi (kaftda)."""
    dam = (98, 252)
    sahna_ = lambda lx, ly: (YD_D[0] + lx * YD_DK, YD_D[1] + ly * YD_DK * YD_YASSI)
    yol = {0: dam}
    for i, (a, b, qy) in enumerate(vaqtlar):
        x0, x1 = 4, 30
        p0 = sahna_(x0, qy)
        yol[a - (0.25 * (a - vaqtlar[i - 1][1]) if i else 2)] = (p0[0] - 3, p0[1] - 8)
        n_ = 6
        for j in range(n_ + 1):
            t = a + (b - a) * j / n_
            p = sahna_(x0 + (x1 - x0) * j / n_, qy)
            yol[round(t, 2)] = (p[0] - 3, p[1] - 6 - (2 if j % 2 else 0))
        yol[b + (0.25 * (vaqtlar[i + 1][0] - b) if i + 1 < len(vaqtlar) else 1.5)] = (sahna_(x1, qy)[0] - 3, sahna_(x1, qy)[1] - 10)
    yol[max(yol) + 4] = dam
    yol[100] = dam
    kalit = dam if kalit_t is None else min(yol.items(), key=lambda kv: abs(kv[0] - kalit_t))[1]
    _qol_yoli(ona, 'ong', kalit, yol)
    return ona.kaftda('ong', _ruchka(1.0), siljish=(4 / ona.k, 4 / ona.k))


def _bolak_belgi(rang=AQL_FON, k=1.0):
    """Boshqotirma boʻlagi belgisi (0, 0 — markazi)."""
    return f'<g transform="scale({k}) translate(-7 -7)"><path d="{_bolak_yoli(14, (1, -1, 1, 0), r=2.6)}" fill="{rang}" stroke="{SIYOH}" stroke-width="1.2" vector-effect="non-scaling-stroke"/></g>'


YD_P = (216, 240)                # boshqotirma stolda (bola oldida)


def _yd_boshqotirma(s, oxirgi_yol, oxirgi_kalit):
    """Kichik boshqotirma stolda (perspektivada): 11 boʻlak joyida, oxirgisi (1, 1) oxirgi_yol boʻyicha keladi."""
    P = JB_P
    X0, Y0 = -JB_U * P / 2, -JB_Q * P / 2
    nat = ''
    for u in range(JB_U):
        for q in range(JB_Q):
            p = (X0 + u * P + P / 2, Y0 + q * P + P / 2, 0)
            if (u, q) == (1, 1):
                nat += _jb_bolak(s, u, q, oxirgi_kalit, oxirgi_yol)
            else:
                nat += _jb_bolak(s, u, q, p, {0: p, 100: p})
    return f'<g transform="translate({YD_P[0]} {YD_P[1]}) scale(1 0.5)">{nat}</g>'


def _yd_joy(v):
    return (YD_P[0] + v[0], YD_P[1] + v[1] * 0.5)


@sahna('q_yutuq_daftar', 1)
def q_yutuq_daftar_1():
    """Bola qiyin boshqotirmani oxirigacha yigʻadi: berilib (tilini chiqarib) oxirgi boʻlakni qoʻyadi — uchqun.
    Ona buni koʻrib, daftariga yozadi: lupada betda boshqotirma boʻlagi belgisi va qoʻlyozma qatorlar paydo boʻladi
    (soʻzsiz). Kun nuqtasi sariq yonadi."""
    s = Sahna(14)
    ona, bola = _sy_odamlar(s, BX=262, OX=56)
    P = JB_P
    joy = (-JB_U * P / 2 + 1.5 * P, -JB_Q * P / 2 + 1.5 * P, 0)
    b0 = (40, 20, 70)
    oyol = {0: b0, 10: b0, 24: joy, 100: joy}
    jb = _yd_boshqotirma(s, oyol, joy)
    tut = lambda v: (_yd_joy(v)[0] + 2, _yd_joy(v)[1] - 6)
    dam_b = (244, 256)
    bq = {0: dam_b, 4: dam_b, 8: tut(b0), 10: tut(b0), 17: tut(((b0[0] + joy[0]) / 2, (b0[1] + joy[1]) / 2 - 8)), 24: tut(joy), 27: tut(joy), 32: dam_b, 100: dam_b}
    _qol_yoli(bola, 'ch', dam_b, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 252)), tomon='past')
    bola.qara(-4, 9, yol={0: (-4, 9), 30: (-4, 9), 34: (-9, 2), 100: (-9, 2)}).qatlam('ogiz_til', (4, 24), kalit=False)
    bola.qatlam('qosh_xafa', (4, 24), kalit=False).kul(26, 99)
    qatorlar = [(40, 52, -2), (56, 68, 4), (72, 84, 10)]
    ruchka = _yd_yozish(s, ona, qatorlar, kalit_t=100)
    ona.qara(8, 6, yol={0: (10, 4), 24: (10, 4), 30: (8, 7), 100: (8, 7)}).kul(0, 99).gapir(26, 34, qadam=4, kalit=False)

    def ich():
        bet = (f'<circle cx="11" cy="-16" r="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1" vector-effect="non-scaling-stroke"/>'
               f'<circle cx="11" cy="-16" r="2.6" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1" vector-effect="non-scaling-stroke" {s.korin((86, 99.98))}/>'
               f'<g {s.korin((36, 99.98))}><g transform="translate(-9 -13)">{_bolak_belgi(AQL_FON, 0.62)}</g></g>')
        bet += ''.join(_yozuv(s, -13, qy, 26, a, b) for a, b, qy in qatorlar)
        oldingi = ''.join(_yozuv(s, -13, qy, 22, 0, 0.01, rang=KULRANG) for qy in (-8, -2, 4))
        return _daftar(ich_chap=oldingi, ich_ong=bet)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + jb + _yd_ikkala(s, ich)
                 + ona.qol_svg('ong') + ruchka + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(YD_P[0] - 30, YD_P[1] - 24, 0.6), (YD_P[0] + 30, YD_P[1] - 26, 0.6)], 24, 40)
                 + f'<g {s.pop(4, 26, kalit=False)}><path d="M228 112 q-3.5 6 0 8 q3.5 -2 0 -8 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.2"/></g>')


def _qayta_belgi(k=1.0, rang=MUHIT):
    """«Yana urindi» belgisi: aylana strelka."""
    return (f'<g transform="scale({k})"><path d="M6 -5 A7 7 0 1 0 7 3" fill="none" stroke="{rang}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M2 -7 L7 -5 L6 0" fill="none" stroke="{rang}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>')


@sahna('q_yutuq_daftar', 2)
def q_yutuq_daftar_2():
    """Natijani emas, harakatni yozish. Bola boʻlakni qoʻymoqchi — sigʻmaydi, boʻlak qaytadi; bola uni burib,
    yana urinadi — joyiga tushadi. Ona daftarga avval yulduz (natija) chiza boshlaydi — u ustidan chiziladi (taqiq)
    va oʻchadi; oʻrniga «yana urindi» (aylana strelka) va «burib koʻrdi» (boʻlak) belgilari va qatorlar yoziladi."""
    s = Sahna(15)
    ona, bola = _sy_odamlar(s, BX=262, OX=56)
    P = JB_P
    joy = (-JB_U * P / 2 + 1.5 * P, -JB_Q * P / 2 + 1.5 * P, 0)
    b0 = (40, 20, 70)
    yaqin = (joy[0] + 4, joy[1] - 4, 70)
    oyol = {0: b0, 4: b0, 10: yaqin, 13: yaqin, 18: b0, 22: (b0[0], b0[1], 0), 28: yaqin[:2] + (0,), 32: joy, 100: joy}
    jb = _yd_boshqotirma(s, oyol, joy)
    tut = lambda v: (_yd_joy(v)[0] + 2, _yd_joy(v)[1] - 6)
    dam_b = (244, 256)
    bq = {0: dam_b, 2: tut(b0)}
    bq.update({t_: tut(v) for t_, v in oyol.items() if 4 <= t_ <= 32})
    bq.update({35: dam_b, 100: dam_b})
    _qol_yoli(bola, 'ch', dam_b, bq)
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 252)), tomon='past')
    bola.qara(-4, 9, yol={0: (-4, 9), 36: (-4, 9), 40: (-9, 2), 100: (-9, 2)}).qatlam('qosh_xafa', (13, 22), kalit=False).kul(32, 99)
    qatorlar = [(4, 12, -12), (52, 62, 0), (66, 76, 6), (80, 90, 12)]
    ruchka = _yd_yozish(s, ona, qatorlar, kalit_t=100)
    ona.qara(8, 6, yol={0: (8, 6), 12: (8, 6), 16: (10, 4), 36: (10, 4), 40: (8, 7), 100: (8, 7)}).kul(0, 99)
    ona.gapir(36, 46, qadam=4, kalit=False)

    def ich():
        yulduz_ = (f'<g {s.korin((4, 34), kalit=False)}><g {s.harakat(O(1), {0: O(0), 4: O(0), 12: O(1), 28: O(1), 34: O(0), 100: O(0)}, ease="linear")}>'
                   f'<g transform="translate(0 -9) scale(0.62)">{_yulduz()}</g>'
                   f'<g {s.korin((14, 34), kalit=False)}><g transform="translate(0 -9)"><circle r="8.5" fill="none" stroke="{ANOR}" stroke-width="1.8" vector-effect="non-scaling-stroke"/>'
                   f'<path d="M-6 6 L6 -6" stroke="{ANOR}" stroke-width="1.8" stroke-linecap="round" vector-effect="non-scaling-stroke"/></g></g></g></g>')
        belgilar = (f'<g {s.pop(40, 99.98)}><g transform="translate(-8 -13) scale(0.6)">{_qayta_belgi()}</g></g>'
                    f'<g {s.pop(46, 99.98)}><g transform="translate(4 -13)">{_bolak_belgi(AQL_FON, 0.62)}</g></g>')
        bet = yulduz_ + belgilar + ''.join(_yozuv(s, -13, qy, 26, a, b) for a, b, qy in qatorlar[1:])
        oldingi = ''.join(_yozuv(s, -13, qy, 22, 0, 0.01, rang=KULRANG) for qy in (-8, -2, 4))
        return _daftar(ich_chap=oldingi, ich_ong=bet)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + jb + _yd_ikkala(s, ich)
                 + ona.qol_svg('ong') + ruchka + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(YD_P[0] - 30, YD_P[1] - 24, 0.6), (YD_P[0] + 30, YD_P[1] - 26, 0.6)], 32, 46))


def _bant_belgi(k=1.0):
    """Bogʻich tuguni belgisi (kamalak tugun)."""
    ip = 'M-1 0 C-12 -9 -13 5 -1 1 Z M1 0 C12 -9 13 5 1 1 Z M-1 1 L-6 10 M1 1 L6 10'
    return (f'<g transform="scale({k})"><path d="{ip}" fill="none" stroke="{SIYOH}" stroke-width="4.2" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="{ip}" fill="none" stroke="{BOGICH}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<circle r="2.6" fill="{BOGICH}" stroke="{SIYOH}" stroke-width="1.2"/></g>')


def _arqon_belgi(k=1.0):
    """Sakrash arqoni belgisi: yoy va ikki dasta."""
    return (f'<g transform="scale({k})"><path d="M-9 -4 Q0 16 9 -4" fill="none" stroke="{ARQON}" stroke-width="2.2"/>'
            f'<rect x="-11.5" y="-11" width="5" height="9" rx="2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.2"/>'
            f'<rect x="6.5" y="-11" width="5" height="9" rx="2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.2"/></g>')


def _uy_belgi(k=1.0):
    """Tangram uy belgisi."""
    nat = ''.join(f'<path d="M{" L".join(f"{a * 4:.1f} {b * 4:.1f}" for a, b in nuq)} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="1"/>' for nuq, rang in UY)
    return f'<g transform="scale({k}) translate(0 8)">{nat}</g>'


def _yd_bet_tik(belgi, w=46, h=58, chap=True):
    """Tik turgan daftar beti (oldidan): (0, 0) — umurtqa tomoni oʻrtasi; chap=True — bet umurtqadan chapda."""
    z = -1 if chap else 1
    x0 = -w if chap else 0
    chiz = ''.join(f'<path d="M{x0 + 4} {y} H{x0 + w - 4}" stroke="{AQL}" stroke-width="0.8"/>' for y in range(-h // 2 + 10, h // 2 - 2, 7))
    yoz = ''.join(f'<path d="M{x0 + 7} {y} ' + ''.join(f'l2.2 {(-1.4 if i % 2 else 1.4)}' for i in range(int((w - 16 - (dx * 6)) / 2.2))) + f'" fill="none" '
                  f'stroke="{KUBIK}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>' for dx, y in ((0, 6), (1, 13), (2, 20)))
    return (f'<rect x="{x0}" y="{-h / 2}" width="{w}" height="{h}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>' + chiz
            + f'<g transform="translate({x0 + w / 2} {-h / 2 + 15})">{belgi}</g>' + yoz)


@sahna('q_yutuq_daftar', 3)
def q_yutuq_daftar_3():
    """Hafta oxiri: ona va bola daftarni birga ochib oʻqiydi. Tepada haftaning yetti nuqtasi birma-bir yonadi
    (har kuni yozilgan). Betlarda belgilar: boshqotirma, bogʻich tuguni; varaq ochiladi — arqon, tangram uy.
    Ona oʻqiydi, bola faxr bilan jilmayadi — yurak."""
    s = Sahna(15)
    ona, bola = _qc_odamlar(s, BX=250, OX=50)
    X, Y = 140, 204                       # daftar umurtqasi (oʻrtasi)
    W, H = 46, 58
    A_ch, A_ong = _yd_bet_tik(_bolak_belgi(AQL_FON, 1.0), W, H, True), _yd_bet_tik(_bant_belgi(), W, H, False)
    B_ch, B_ong = _yd_bet_tik(_arqon_belgi(), W, H, True), _yd_bet_tik(_uy_belgi(), W, H, False)
    F0, F1, F2 = 48, 52, 56
    sx = lambda kalit, kadr: s.harakat(T(f'scaleX({kalit})'), {p: T(f'scaleX({v})') for p, v in kadr.items()}, nuqta=(0, 0), ease='linear')
    muqova = f'<rect x="{-W - 4}" y="{-H / 2 - 4}" width="{2 * W + 8}" height="{H + 8}" rx="4" fill="{QALB}" stroke="{SIYOH}" stroke-width="2.2"/>'
    varaq_old = f'<g {s.korin((0, F1), kalit=False)}><g {sx(1, {0: 1, F0: 1, F1: 0, 100: 0})}>{A_ong}</g></g>'
    varaq_orqa = f'<g {s.korin((F1, 99.98))}><g {sx(1, {0: 0, F1: 0, F2: 1, 100: 1})}>{B_ch}</g></g>'
    daftar = (f'<g transform="translate({X} {Y})">{muqova}<g {s.korin((0, F2), kalit=False)}>{A_ch}</g>{B_ong}{varaq_old}{varaq_orqa}'
              f'<path d="M0 {-H / 2} V{H / 2}" stroke="{SIYOH}" stroke-width="2"/></g>')
    nuqtalar = ''
    for i in range(7):
        x = X - 36 + i * 12
        nuqtalar += (f'<circle cx="{x}" cy="{Y - H / 2 - 16}" r="4.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
                     f'<circle cx="{x}" cy="{Y - H / 2 - 16}" r="4.4" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6" {s.korin((2 + i * 2.2, 99.98))}/>')
    ona.qol('ong', _koz_ostida(ona, 'ong', (X - W - 2, Y + 10)), tomon='past')
    tut = (X + W + 3, Y + 18)
    bola.qol('ch', _koz_ostida(bola, 'ch', tut), {0: _koz_ostida(bola, 'ch', tut), F0 - 4: _koz_ostida(bola, 'ch', tut),
                                                  F0: _koz_ostida(bola, 'ch', (X + W - 4, Y - 12)), F1: _koz_ostida(bola, 'ch', (X + 6, Y - 20)),
                                                  F2 + 2: _koz_ostida(bola, 'ch', tut), 100: _koz_ostida(bola, 'ch', tut)})
    bola.qol('ong', _koz_ostida(bola, 'ong', (296, 262)), tomon='past')
    ona.qara(8, 7).kul(0, 99).gapir(20, 44, qadam=4, kalit=False).gapir(60, 84, qadam=4, kalit=False)
    bola.qara(-6, 7, yol={0: (-6, 7), 86: (-6, 7), 90: (-10, 0), 100: (-10, 0)}).kul(0, 99).gapir(88, 96, qadam=4, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + nuqtalar + daftar
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + yurak(212, 112, 1.3, s.suz(70, 96, dy=-16, kalit=True))
                 + chaqna(s, [(X - 44, Y - H / 2 - 18, 0.5), (X + 46, Y - H / 2 - 16, 0.5)], 16, 30))


# ---------------- j_maktab_oyini: Maktab oʻyini ----------------
# Sinf: chapda moʻyqalam doskasi (shakllar: doira, uchburchak, kvadrat), oʻrtada oʻqituvchi koʻrsatkich bilan,
# oʻngda parta — oʻquvchilar uning ortida oʻtiradi (pastki tanasi parta ortida).

MK_PARTA = 212                   # parta usti


def _doska(x=14, y=92, w=96, h=76):
    """Doska (devorda, toʻq yashil): (x, y) — chap yuqori burchak; boʻr bilan doira, uchburchak, kvadrat
    (kvadrat pastki qatorda: oʻqituvchining qoʻli yuz oldiga koʻtarilmasin)."""
    ch = f'fill="none" stroke="{OQ}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'
    sh = {'doira': (x + 18, y + 24), 'uch': (x + 47, y + 24), 'kv': (x + 32, y + 54)}
    return (f'<rect x="{x - 5}" y="{y - 5}" width="{w + 10}" height="{h + 10}" rx="4" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<circle cx="{sh["doira"][0]}" cy="{sh["doira"][1]}" r="11" {ch}/>'
            f'<path d="M{sh["uch"][0] - 12} {sh["uch"][1] + 10} L{sh["uch"][0]} {sh["uch"][1] - 11} L{sh["uch"][0] + 12} {sh["uch"][1] + 10} Z" {ch}/>'
            f'<rect x="{sh["kv"][0] - 10}" y="{sh["kv"][1] - 10}" width="20" height="20" {ch}/>'
            f'<path d="M{x + 60} {y + 46} q5 -4 10 0 t10 0 M{x + 60} {y + 58} q5 -4 10 0 t10 0" fill="none" stroke="{OQ}" stroke-width="1.8" opacity="0.7" stroke-linecap="round"/>'
            f'<rect x="{x + w - 22}" y="{y + h - 4}" width="16" height="5" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.2"/>'), sh


def _parta(x0, x1, y=MK_PARTA):
    return (f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="8" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x0 + 6}" y="{y + 8}" width="{x1 - x0 - 12}" height="{BOYI - y - 4}" fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{x0 + 6} {y + 30} H{x1 - 6}" stroke="{SIYOH}" stroke-width="1.6" opacity="0.4"/>')


def _korsatkich(uz=46, burchak=-150):
    """Koʻrsatkich tayoq: (0, 0) — kaftda, burchak boʻyicha choʻzilgan."""
    a = math.radians(burchak)
    ex, ey = uz * math.cos(a), uz * math.sin(a)
    return (f'<path d="M{-ex * 0.12:.1f} {-ey * 0.12:.1f} L{ex:.1f} {ey:.1f}" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M{-ex * 0.12:.1f} {-ey * 0.12:.1f} L{ex:.1f} {ey:.1f}" stroke="{TOPCHA}" stroke-width="2.6" stroke-linecap="round"/>')


def _almash_belgi(k=1.0):
    """Navbat almashish: ikki egri strelka (aylanib oʻrin almashadi)."""
    return (f'<g transform="scale({k})"><path d="M-14 -3 Q0 -16 14 -3" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M8 -6 L14 -3 L13 -10" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M14 5 Q0 18 -14 5" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M-8 8 L-14 5 L-13 12" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


def _ryukzak(x, y, k=1.0):
    """Ryukzak (yerda turgan): (x, y) — tagi oʻrtasi."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-8 -26 Q0 -34 8 -26" fill="none" stroke="{SIYOH}" stroke-width="2.4"/>'
            f'<rect x="-13" y="-28" width="26" height="28" rx="7" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<rect x="-9" y="-12" width="18" height="10" rx="3" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="1.8"/></g>')


def _korsat_yoli(odam, yon, nishonlar, dam='dam', kalit=None):
    """Koʻrsatkich bilan shakllarni navbat bilan koʻrsatish: nishonlar [(a, b, (x, y))] — kaft nuqtasi.
    kalit: kalit pozada qaysi nishon koʻrsatiladi (tartib raqami) yoki None — qoʻl pastda."""
    yol = {0: dam, 100: dam}
    for a, b, v in nishonlar:
        yol[a - 2] = yol.get(a - 2, dam)
        yol[a] = yol[b] = _koz_ostida(odam, yon, v)
    odam.qol(yon, dam if kalit is None else _koz_ostida(odam, yon, nishonlar[kalit][2]), yol)


@sahna('j_maktab_oyini', 1)
def j_maktab_oyini_1():
    """Navbat bilan: avval ona — oʻqituvchi: doska yonida koʻrsatkich bilan doira, uchburchak, kvadratni koʻrsatadi,
    bola (ayiqcha bilan partada) javob beradi. Oʻrtada almashish belgisi — endi bola oʻqituvchi, ona partada
    oʻquvchi: bola koʻrsatadi, ona javob beradi."""
    s = Sahna(16)
    doska, sh = _doska()
    TX, PX0, PX1 = 140, 190, 334
    BX = 116
    A, B = (0, 50), (50, 99.98)
    # A: ona oʻqituvchi, bola partada
    ona_A = Ona(s, TX, k=0.86, holat='tik').qara(-4, 0, yol={0: (-4, 0), 4: (-8, -2), 40: (-8, -2), 44: (6, 2), 100: (6, 2)}).kul(0, 99)
    bola_A = _bola(s, 252, y=YER + 30).qara(-8, -2).kul(0, 99)
    def qol_nuqta(v, uz, burchak):
        """Tayoq uchi shakl chetiga tegadigan kaft nuqtasi."""
        a = math.radians(burchak)
        return (v[0] + 6 - uz * math.cos(a), v[1] + 6 - uz * math.sin(a))
    nish = [(a, b, qol_nuqta(sh[k], 40, -150)) for a, b, k in ((6, 14, 'doira'), (18, 26, 'uch'), (30, 38, 'kv'))]
    _korsat_yoli(ona_A, 'ch', nish)
    for a, b, _ in nish:
        ona_A.gapir(a, a + 5, qadam=2.5, kalit=False)
        bola_A.gapir(a + 6, b + 2, qadam=2.5, kalit=False)
    bola_A.qol('ch', _koz_ostida(bola_A, 'ch', (236, MK_PARTA + 2)), tomon='past').qol('ong', _koz_ostida(bola_A, 'ong', (268, MK_PARTA + 2)), tomon='past')
    # B: bola oʻqituvchi, ona partada
    bola_B = _bola(s, BX).qara(-6, -2, yol={0: (-6, -2), 90: (-6, -2), 94: (6, 1), 100: (6, 1)}).kul(0, 99)
    ona_B = Ona(s, 252, y=YER + 34, k=0.92).qara(-6, -2).kul(0, 99)
    # bola kalta: kaft yuz oldiga chiqmasin — kaft yelkadan pastroqda turadi, tayoq esa shaklga qarab buriladi
    kaft_b = {'doira': (70, 160), 'uch': (78, 166), 'kv': (84, 188)}
    nish_b = [(a, b, kaft_b[k]) for a, b, k in ((60, 68, 'doira'), (72, 80, 'uch'), (84, 92, 'kv'))]
    def burchak(k):
        (hx, hy), (sx, sy) = kaft_b[k], sh[k]
        return round(math.degrees(math.atan2(sy + 8 - hy, sx + 6 - hx)), 1)
    bb = {k: burchak(k) for k in kaft_b}
    tayoq_bur = s.bur(bb['uch'], {0: bb['doira'], 68: bb['doira'], 70: bb['uch'], 80: bb['uch'], 82: bb['kv'], 100: bb['kv']}, nuqta=(0, 0))
    _korsat_yoli(bola_B, 'ch', nish_b, kalit=1)
    for a, b, _ in nish_b:
        bola_B.gapir(a, a + 5, qadam=2.5, kalit=False)
        ona_B.gapir(a + 6, b + 2, qadam=2.5, kalit=False)
    ona_B.qol('ch', _koz_ostida(ona_B, 'ch', (230, MK_PARTA + 2)), tomon='past').qol('ong', _koz_ostida(ona_B, 'ong', (274, MK_PARTA + 2)), tomon='past')
    tayoq_A = ona_A.kaftda('ch', _korsatkich(40, -150))
    tayoq_B = bola_B.kaftda('ch', f'<g {tayoq_bur}>{_korsatkich(48, 0)}</g>')
    oqituvchi_A = f'<g {s.korin(A, kalit=False)}>{soya(TX, 40)}{ona_A.chiz(qolsiz=("ch",))}{ona_A.qol_svg("ch")}{tayoq_A}</g>'
    oqituvchi_B = f'<g {s.korin(B)}>{soya(BX, 30)}{bola_B.chiz(qolsiz=("ch",))}{bola_B.qol_svg("ch")}{tayoq_B}</g>'
    oquvchi = f'<g {s.korin(A, kalit=False)}>{bola_A.chiz()}</g><g {s.korin(B)}>{ona_B.chiz()}</g>'
    ayiqcha = ayiq(308, MK_PARTA + 2, 46)
    return s.svg(doska + _ryukzak(176, YER, 0.9) + oqituvchi_A + oqituvchi_B + oquvchi + ayiqcha + _parta(PX0, PX1)
                 + f'<g {s.pop(44, 58, kalit=False)}><g transform="translate(162 22)">{_almash_belgi(1.2)}</g></g>')


def _qongiroq(k=1.0):
    """Maktab qoʻngʻirogʻi (qoʻl qoʻngʻirogʻi): (0, 0) — qoʻngʻiroq markazi."""
    return (f'<g transform="scale({k})"><rect x="-2.5" y="-24" width="5" height="12" rx="2" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-13 9 Q-13 -13 0 -13 Q13 -13 13 9 L16 12 H-16 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="14" r="3.4" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.6"/></g>')


@sahna('j_maktab_oyini', 2)
def j_maktab_oyini_2():
    """Sinf mashqi: ona — oʻqituvchi soʻraydi (pufakda soʻroq). Qiz va bola qoʻl koʻtaradi; ona avval qizni
    koʻrsatadi — u javob beradi, bola qoʻli koʻtarilgancha navbat kutadi. Keyin bolani koʻrsatadi — u javob beradi.
    Soʻng qoʻngʻiroq chalinadi — tanaffus: bolalar oʻrnidan turib, qoʻllarini koʻtarib sakraydi."""
    s = Sahna(16)
    doska, sh = _doska()
    TX, PX0, PX1 = 132, 176, 334
    QX, BX = 210, 284
    ona = Ona(s, TX, k=0.86, holat='tik')
    qiz = _ortoq(s, QX, y=YER + 30)
    bola = _bola(s, BX, y=YER + 30)
    # qiz: 14..34 qoʻli tepada (26..34 javob beradi); bola: 16..52 qoʻli tepada — navbat kutadi (44..52 javob beradi)
    # tanaffus 70..96: ikkala qoʻl tepada, sakraydi
    QOL = (37, -126)
    qiz.qol('ong', QOL, {0: 'dam', 12: 'dam', 15: QOL, 32: QOL, 35: 'dam', 68: 'dam', 72: (26, -128), 96: (26, -128), 99: 'dam', 100: 'dam'})
    qiz.qol('ch', 'dam', {0: 'dam', 68: 'dam', 72: (-26, -128), 96: (-26, -128), 99: 'dam', 100: 'dam'})
    bola.qol('ong', QOL, {0: 'dam', 12: 'dam', 16: QOL, 50: QOL, 53: 'dam', 68: 'dam', 72: (26, -128), 96: (26, -128), 99: 'dam', 100: 'dam'})
    bola.qol('ch', 'dam', {0: 'dam', 68: 'dam', 72: (-26, -128), 96: (-26, -128), 99: 'dam', 100: 'dam'})
    qiz.qara(-6, -2).kul(0, 99).gapir(26, 34, qadam=3)
    bola.qara(-7, -2, yol={0: (-7, -2), 25: (-7, -2), 27: (-3, -1), 35: (-3, -1), 37: (-7, -2), 100: (-7, -2)}).kul(0, 99).gapir(44, 52, qadam=3, kalit=False)
    # oʻqituvchi: soʻraydi (3..12), qizni koʻrsatadi (22..34), bolani (40..52); 54..66 qoʻngʻiroq chaladi
    ona.qara(6, 0, yol={0: (6, 0), 36: (6, 0), 39: (9, -1), 54: (9, -1), 56: (5, -2), 100: (5, -2)}).kul(0, 99).gapir(3, 12, qadam=3, kalit=False)
    ko = lambda v: _koz_ostida(ona, 'ong', v)
    q_nuqta, b_nuqta = (TX + 34, 138), (TX + 62, 116)
    qong, qong2 = (TX + 40, 112), (TX + 46, 106)
    ona.qol('ong', ko(q_nuqta), {0: 'dam', 20: 'dam', 23: ko(q_nuqta), 34: ko(q_nuqta), 38: ko(b_nuqta), 51: ko(b_nuqta),
                                 54: ko(qong), 56: ko(qong2), 58: ko(qong), 60: ko(qong2), 62: ko(qong), 64: ko(qong2), 66: ko(qong), 69: 'dam', 100: 'dam'})
    tayoq = (f'<g {s.korin((21, 37))}>' + ona.kaftda('ong', _korsatkich(40, -4)) + '</g>'
             + f'<g {s.korin((37, 53), kalit=False)}>' + ona.kaftda('ong', _korsatkich(54, 12)) + '</g>')
    qongiroq = tayoq + (f'<g {s.korin((53, 68), kalit=False)}>' + ona.kaftda('ong', f'<g transform="translate(0 15)">{_qongiroq(0.62)}</g>') + '</g>'
                + _ovoz(s, qong2[0] + 14, qong2[1] + 14, 1, [55, 59, 63], kalit=False))
    nuqtalar = ''.join(f'<circle cx="{dx}" cy="0" r="2.6" fill="{SIYOH}"/>' for dx in (-7, 0, 7))
    javob = (pufak(QX + 22, 102, 34, 24, dum=(-10, 22), ich=nuqtalar, style=s.mayin((25, 35), otish=2))
             + pufak(BX + 18, 102, 34, 24, dum=(-10, 22), ich=nuqtalar, style=s.mayin((43, 53), kalit=False, otish=2)))
    tur = s.harakat(T('none'), {0: T('none'), 68: T('none'), 72: T('translate(0px,-30px)'), 76: T('translate(0px,-40px)'),
                                80: T('translate(0px,-30px)'), 84: T('translate(0px,-40px)'), 88: T('translate(0px,-30px)'),
                                92: T('translate(0px,-40px)'), 96: T('translate(0px,-30px)'), 99: T('none'), 100: T('none')})
    savol = _sorov_belgi(0, 2, 1.4, KUBIK)
    return s.svg(doska + _ryukzak(170, YER, 0.85) + soya(TX, 40) + ona.chiz(qolsiz=('ong',)) + ona.qol_svg('ong') + qongiroq
                 + f'<g {tur}>{qiz.chiz()}{bola.chiz()}</g>' + _parta(PX0, PX1) + javob
                 + pufak(178, 40, 44, 40, dum=(-22, 38), ich=savol, style=s.mayin((2, 18), kalit=False))
                 + chaqna(s, [(QX, 96, 0.6), (BX, 96, 0.6)], 74, 94))


def _mb_deraza(x, y, w=22, h=26):
    """Maktab derazasi: (x, y) — chap yuqori burchagi."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h * 0.42:.1f} H{x + w}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M{x + 3} {y + 9} L{x + 8} {y + 4}" stroke="{OQ}" stroke-width="2" stroke-linecap="round"/>')


def _maktab_bino(s, x0=176, x1=346, cx=262, tepa=96, asos=206):
    """Maktab binosi (yozuvsiz): ikki qator deraza, oʻrtada oq portal, uchburchak peshtoq va soat (raqamsiz),
    eshik va zinapoya, tepada hilpiragan bayroqcha, oldida butalar."""
    sw = 2.4
    devor = (f'<rect x="{x0}" y="{tepa}" width="{x1 - x0}" height="{asos - tepa}" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="{sw}"/>'
             f'<rect x="{x0 - 4}" y="{tepa - 8}" width="{x1 - x0 + 8}" height="10" rx="2" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{sw}"/>')
    derazalar = ''.join(_mb_deraza(x, y) for x in (x0 + 10, cx + 46) for y in (tepa + 14, tepa + 62))
    portal = (f'<rect x="{cx - 34}" y="{tepa - 4}" width="68" height="{asos - tepa + 4}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}"/>'
              + _mb_deraza(cx - 26, tepa + 14, 20, 24) + _mb_deraza(cx + 6, tepa + 14, 20, 24)
              + f'<path d="M{cx - 42} {tepa - 2} L{cx} {tepa - 36} L{cx + 42} {tepa - 2} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
              f'<circle cx="{cx}" cy="{tepa - 15}" r="9" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
              f'<path d="M{cx} {tepa - 15} V{tepa - 21} M{cx} {tepa - 15} H{cx + 5}" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>')
    eshik_y = asos - 58
    eshik = (f'<path d="M{cx - 17} {asos - 10} V{eshik_y + 12} Q{cx - 17} {eshik_y} {cx} {eshik_y} Q{cx + 17} {eshik_y} {cx + 17} {eshik_y + 12} V{asos - 10} Z" '
             f'fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
             f'<path d="M{cx} {eshik_y} V{asos - 10}" stroke="{SIYOH}" stroke-width="1.8"/>'
             f'<circle cx="{cx - 4}" cy="{asos - 32}" r="1.8" fill="{SIYOH}"/><circle cx="{cx + 4}" cy="{asos - 32}" r="1.8" fill="{SIYOH}"/>'
             f'<rect x="{cx - 26}" y="{asos - 10}" width="52" height="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
             f'<rect x="{cx - 32}" y="{asos - 4}" width="64" height="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>')
    py = tepa - 72
    hilpira = s.harakat(T('none'), {0: T('none'), 25: T('scaleX(0.84) skewY(5deg)'), 50: T('none'), 75: T('scaleX(0.9) skewY(-4deg)'), 100: T('none')},
                        nuqta=(cx + 2, py + 7), davom=1.6)
    bayroq = (f'<path d="M{cx} {tepa - 36} V{py - 2}" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>'
              f'<g {hilpira}><path d="M{cx + 1} {py} L{cx + 28} {py + 7} L{cx + 1} {py + 14} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/></g>')
    buta = ''.join(f'<circle cx="{x}" cy="{asos - 8}" r="12" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="2.2"/>' for x in (x0 + 6, x0 + 24, cx + 52, cx + 70))
    return bayroq + devor + derazalar + portal + eshik + buta


def _ryukzak_orqa(x, k=1.0):
    """Bola yelkasidagi ryukzak: orqadan chetlari koʻrinadi (bola chizilishidan oldin)."""
    return (f'<g transform="translate({x} {YER}) scale({k})"><rect x="-25" y="-95" width="50" height="44" rx="10" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.4"/>'
            f'<rect x="-25" y="-74" width="50" height="14" rx="4" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="2"/></g>')


RYUKZAK_TASMA = (f'<path d="M-11 -91 Q-13 -76 -12 -62 M11 -91 Q13 -76 12 -62" fill="none" stroke="{SIYOH}" stroke-width="6.6" stroke-linecap="round"/>'
                 f'<path d="M-11 -91 Q-13 -76 -12 -62 M11 -91 Q13 -76 12 -62" fill="none" stroke="{ANOR}" stroke-width="3.4" stroke-linecap="round"/>')


@sahna('j_maktab_oyini', 3)
def j_maktab_oyini_3():
    """Maktab binosini oldindan koʻrish: ona va ryukzakli bola qoʻl ushlashib yoʻlakdan maktab tomon yuradi
    (bino orqada, ufqda). Yetib kelgach toʻxtaydi; bola hayratlanib binoni koʻrsatadi, ona unga gapirib
    tushuntiradi. Oxirida bola onasiga qarab kuladi. Bayroqcha hilpiraydi, derazalar yaltiraydi."""
    s = Sahna(14)
    OX, DX = 40, 66
    CX = OX + 80
    UFQ = 206
    ona = Ona(s, OX, k=0.86, holat='tik')
    bola = _bola(s, CX)
    H = (OX + 41, 190)
    ona.qol('ong', _koz_ostida(ona, 'ong', H))
    bola.qol('ch', _koz_ostida(bola, 'ch', H))
    yur = _yurish_bolak(s, ona, [(4, 46, DX, 6)], kalit_dx=DX)
    _yurish_bolak(s, bola, [(4, 46, DX, 6)], kalit_dx=DX)
    nishon = _koz_ostida(bola, 'ong', (CX + 44, 142))
    bola.qol('ong', nishon, {0: 'dam', 50: 'dam', 55: nishon, 84: nishon, 89: 'dam', 100: 'dam'})
    bola.qara(6, -4, yol={0: (5, 0), 48: (5, 0), 52: (6, -4), 86: (6, -4), 89: (-6, -2), 100: (-6, -2)}).kul(0, 99)
    bola.qatlam('ogiz_o', (52, 62), kalit=False).qatlam('qosh_baland', (52, 66))
    ona.qara(6, 3, yol={0: (6, 0), 50: (6, 0), 54: (6, 3), 100: (6, 3)}).kul(0, 99).gapir(60, 82, qadam=4, kalit=False)
    odamlar = (f'<g {yur}>' + soya(OX, 40) + soya(CX, 30) + _ryukzak_orqa(CX, BK) + ona.chiz()
               + bola.chiz(quchoq=RYUKZAK_TASMA) + '</g>')
    fon = (f'<rect x="-4" y="{UFQ}" width="{ENI + 8}" height="{BOYI - UFQ + 4}" fill="{MUHIT_FON}" stroke="{SIYOH}" stroke-width="2"/>'
           f'<path d="M236 {UFQ} H288 L{ENI + 30} {BOYI + 4} H-4 V{YER - 14} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>')
    return s.svg(_quyosh(162, 32, 13, s.bur(0, {0: 0, 100: 45}, ease="linear")) + daraxt(30, UFQ + 4, 0.62)
                 + fon + _maktab_bino(s, asos=UFQ) + odamlar
                 + chaqna(s, [(199, 124, 0.55), (318, 166, 0.55), (254, 120, 0.5)], 60, 80))


# ---------------- j_yordam_qilish: Mehr ishi ----------------
MI_W, MI_H = 28, 38


def _telefon(k=1.0):
    """Telefon goʻshagi belgisi."""
    d = 'M-7 -9 Q-10 -9 -10 -5 Q-10 6 3 9 Q7 10 8 6 L8 3 L3 1 L1 4 Q-4 2 -6 -3 L-3 -5 L-4 -9 Z'
    return f'<path transform="scale({k})" d="{d}" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'


def _sumka(k=1.0):
    """Xarid sumkasi (dastali), ichidan sabzi bargi koʻrinadi."""
    return (f'<g transform="scale({k})"><path d="M-3 -9 Q-1 -15 2 -10 M1 -9 Q5 -14 7 -9" fill="none" stroke="{UYCHA}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M-5 -8 Q-5 -14 0 -14 Q5 -14 5 -8" fill="none" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M-9 -8 H9 L7 7 H-7 Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/></g>')


def _mehr_karta(tur, w=MI_W, h=MI_H):
    """Mehr ishi kartasi (0, 0 — markazi): 'qongiroq' — buvi yuzi va goʻshak; 'qoshni' — qoʻshni uyi va sumka;
    'rasm' — ramkadagi rasm (yurak) va bant — sovgʻa."""
    fon = {'qongiroq': AQL_FON, 'qoshni': QUYOSH_OCH, 'rasm': QALB_FON}[tur]
    nat = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="5" fill="{fon}" stroke="{SIYOH}" stroke-width="2"/>'
    if tur == 'qongiroq':
        nat += f'<g transform="translate(0 -5)">{_buvi_yuz(0.5)}</g><g transform="translate(5 10)">{_telefon(0.62)}</g>'
    elif tur == 'qoshni':
        nat += _uycha(-4, 2, 0.78) + f'<g transform="translate(6 11)">{_sumka(0.72)}</g>'
    else:
        nat += (f'<rect x="-9" y="-8" width="18" height="20" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
                + yurak(0, 3, 0.62) + f'<g transform="translate(0 -9)">{_bant_belgi(0.6)}</g>')
    return nat


def _hafta_varaq(x0, x1, y0, y1, n=7):
    """Hafta rejasi varagʻi (stolda tik turadi): yetti ustun, har ustun tepasida kun doirachasi."""
    w = (x1 - x0) / n
    chiziq = ''.join(f'<path d="M{x0 + w * i:.1f} {y0 + 4} V{y1 - 3}" stroke="{SIYOH}" stroke-width="1.2" opacity="0.35"/>' for i in range(1, n))
    doira = ''.join(f'<circle cx="{x0 + w * (i + 0.5):.1f}" cy="{y0 + 8}" r="4.2" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>' for i in range(n))
    return (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            + chiziq + doira)


@sahna('j_yordam_qilish', 1)
def j_yordam_qilish_1():
    """Haftaga mehr ishlari rejasi: stolda yetti ustunli hafta varagʻi. Ona «buvi-buvaga qoʻngʻiroq» kartasini
    (buvi yuzi, goʻshak) bir kunga qoʻyadi, bola «qoʻshniga yordam» (uy, sumka) va «rasm sovgʻa» (ramkadagi
    yurak, bant) kartalarini boshqa kunlarga qoʻyadi. Soʻng shu kunlar sariq yonadi, ustida yurakchalar chiqadi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=262, OX=56)
    S = QC_STOL
    X0, X1 = 92, 238
    w = (X1 - X0) / 7
    Y0 = S - 58
    cy = S - MI_H / 2 - 5
    ustun = {'qongiroq': 1, 'qoshni': 3, 'rasm': 5}
    qator = {t: X0 + w * (i + 0.5) for t, i in ustun.items()}
    bosh = {'qongiroq': (84, -10), 'qoshni': (258, 9), 'rasm': (296, -8)}
    rej = [('qongiroq', ona, 'ong', 6, 18), ('qoshni', bola, 'ch', 24, 36), ('rasm', bola, 'ch', 42, 54)]
    nat, qolda = '', {(ona, 'ong'): '', (bola, 'ch'): '', (bola, 'ong'): ''}
    yollar = {(ona, 'ong'): {}, (bola, 'ch'): {}, (bola, 'ong'): {}}
    yonish = ''
    for i, (tur, odam, yon, a, b) in enumerate(rej):
        bx, bur = bosh[tur]
        qx = qator[tur]
        karta = _mehr_karta(tur)
        t = 60 + 8 * i
        nat += (f'<g {s.korin((0, a), kalit=False)}><g transform="translate({bx} {S - MI_H / 2}) rotate({bur})">{karta}</g></g>'
                f'<g {s.korin((b, 99.98))}><g {_puls(s, t, 0, qx, S - 5)}><g transform="translate({qx:.1f} {cy})">{karta}</g></g></g>')
        yonish += (f'<circle cx="{qx:.1f}" cy="{Y0 + 8}" r="4.2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6" {s.mayin((t, 99.98), otish=2)}/>'
                   + f'<g {s.pop(82 + 4 * i, 99.98)}>' + yurak(round(qx, 1), Y0 - 12, 0.9) + '</g>')
        y = yollar[(odam, yon)]
        y.update({a - 4: (bx, S - MI_H - 6), a: (bx, S - MI_H + 4), (a + b) / 2: ((bx + qx) / 2, S - MI_H - 6),
                  b: (qx, cy - MI_H / 2 + 6), b + 3: (qx, cy - MI_H / 2 - 8)})
    dam = {(ona, 'ong'): (92, 266), (bola, 'ch'): (270, 262), (bola, 'ong'): (310, 258)}
    for (odam, yon), y in yollar.items():
        navbatma(y, [(a, b) for _, k, yn, a, b in rej if (k, yn) == (odam, yon)])
        d = dam[(odam, yon)]
        if y:
            y[0] = y[min(y) - 5] = d
            y[max(y) + 4] = d
        y[100] = d
        _qol_yoli(odam, yon, d, y, tomon='tashqi' if odam is bola else 'past')
    for tur, odam, yon, a, b_ in rej:
        qolda[(odam, yon)] += odam.kaftda(yon, f'<g {s.korin((a, b_), kalit=False)}>{_mehr_karta(tur)}</g>', siljish=(0, (MI_H / 2 - 4) / odam.k))
    ona.qara(8, 6, yol={0: (8, 6), 56: (8, 6), 60: (6, 2), 80: (6, 2), 84: (9, 0), 100: (9, 0)}).kul(0, 99)
    ona.gapir(6, 14, qadam=4, kalit=False).gapir(60, 72, qadam=4, kalit=False)
    bola.qara(-8, 6, yol={0: (-8, 6), 56: (-8, 6), 60: (-10, 2), 80: (-10, 2), 84: (-9, 0), 100: (-9, 0)}).kul(0, 99)
    bola.gapir(26, 32, qadam=3, kalit=False).gapir(44, 50, qadam=3, kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + _hafta_varaq(X0, X1, Y0, S - 1) + yonish + nat
                 + ona.qol_svg('ong') + qolda[(ona, 'ong')] + bola.qol_svg('ch') + qolda[(bola, 'ch')]
                 + bola.qol_svg('ong') + qolda[(bola, 'ong')])


def _smartfon(x, y, k=1.0):
    """Stolda yotgan telefon (yuqoridan biroz qiya): (x, y) — markazi."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-17 -5 L13 -7 Q17 -7 18 -4 L19 4 Q19 7 15 7 L-16 7 Q-20 7 -20 4 L-20 -2 Q-20 -5 -17 -5 Z" '
            f'fill="{SIYOH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-15 -3 L12 -4.6 L14 4 L-16 4.5 Z" fill="{AQL_FON}"/></g>')


@sahna('j_yordam_qilish', 2)
def j_yordam_qilish_2():
    """Yaxshilikdan keyin suhbat: stolda telefon (buviga qoʻngʻiroq qilindi). Ona soʻraydi — pufakda buvining
    yuzi va soʻroq. Bola oʻylab javob beradi — uning pufagida buvi kulib turibdi, atrofida yurakchalar chiqadi:
    buvi xursand boʻldi. Ona tinglab, bosh irgʻab tabassum qiladi."""
    s = Sahna(14)
    ona, bola = _qc_odamlar(s, BX=250, OX=56)
    S = QC_STOL
    # ona: soʻraydi (6..18), keyin tinglaydi, 62..74 bosh irgʻaydi
    ona.qara(8, 4, yol={0: (8, 4), 100: (8, 4)}).kul(0, 99).gapir(6, 18, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 62: 0, 65: 5, 68: -1, 71: 5, 74: 0, 100: 0})
    _qol_yoli(ona, 'ong', (96, 266), {0: (96, 266), 4: (96, 266), 8: (118, 236), 18: (118, 236), 22: (96, 266), 100: (96, 266)})
    # bola: avval onaga qaraydi, oʻylaydi (yuqoriga qarab), soʻng gapirib beradi; qoʻli bilan imo qiladi
    bola.qara(-8, 2, yol={0: (-8, 2), 20: (-8, 2), 24: (-3, -7), 32: (-3, -7), 35: (-8, 2), 100: (-8, 2)}).kul(0, 99)
    bola.qatlam('ogiz_mmm', (22, 32), kalit=False).gapir(36, 58, qadam=4)
    _qol_yoli(bola, 'ch', (222, 262), {0: (222, 262), 34: (222, 262), 38: (206, 226), 56: (206, 226), 60: (222, 262), 100: (222, 262)}, tomon='tashqi')
    bola.qol('ong', _koz_ostida(bola, 'ong', (288, 258)), tomon='past')
    savol = f'<g transform="translate(-9 0)">{_buvi_yuz(0.82)}</g>' + _sorov_belgi(16, 1, 1.05, KUBIK)
    ona_puf = pufak(118, 52, 64, 46, dum=(-14, 40), ich=savol, style=s.mayin((4, 30), kalit=False, otish=3))
    yurak_ = ''.join(f'<g {s.pop(a, 99.98)}>' + yurak(x, y, 0.62) + '</g>' for a, x, y in ((44, -24, -8), (50, 24, -10), (56, 20, 12)))
    bola_puf = pufak(206, 50, 74, 54, dum=(16, 44), ich=f'{_buvi_yuz(1.05)}{yurak_}', style=s.mayin((34, 99.98), otish=3))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _qc_stol() + _smartfon(160, S + 18, 1.1)
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong') + ona_puf + bola_puf)
