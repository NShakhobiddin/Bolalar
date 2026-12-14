"""24–36 oylikdan boshlanadigan oʻyinlar: a_togri, t_top, t_ortimdan, j_bolishish, a_boshqotirma, a_dialog,
q_maxsus_vaqt, j_dasturxon, a_ikkiqadam, a_keyin, a_sana, t_plastilin, q_nafas, j_oshxona.
Bola 2–3 yoshda: `Kichkintoy` kattaroq oʻlchamda (k 1.1–1.2), stol va pol ishlarida `Chaqaloq(soch='kalta')`."""
import math

from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y12_24 import _egik, _strelka, _yurish, _sorov_belgi, _kitob, _chizish, _qoshiq, _kaft_uchun


def _yetkaz(odam, yon, v, ulush=0.97):
    """Mahalliy nuqtani qoʻl yetadigan masofaga tortadi (yelkadan shu yoʻnalishda): ishora qilish uchun."""
    S = odam.yelka(yon)
    dx, dy = v[0] - S[0], v[1] - S[1]
    d = math.hypot(dx, dy)
    m = (odam.L1 + odam.L2) * ulush
    return v if d <= m else (S[0] + dx * m / d, S[1] + dy * m / d)


def _qizil_top(x, y, r=15, style='', aylanish=''):
    """Katta qizil toʻp (bir rangli: «qizil toʻp» deyilganda adashmasin). (x, y) — markaz."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><g {aylanish}>'
            f'<circle r="{r}" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{-r * 0.92:.1f} {-r * 0.1:.1f} Q0 {r * 0.38:.1f} {r * 0.92:.1f} {-r * 0.1:.1f}" fill="none" stroke="{SIYOH}" stroke-width="1.8" opacity="0.5"/>'
            f'<path d="M{-r * 0.55:.1f} {-r * 0.5:.1f} Q{-r * 0.3:.1f} {-r * 0.75:.1f} {r * 0.05:.1f} {-r * 0.72:.1f}" fill="none" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" opacity="0.8"/></g></g></g>')


def _oq_top(x, y, r=12, style=''):
    """Rangsiz toʻp (oddiy «toʻp» soʻzi): oq, chiziqlari bor."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><circle r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M{-r * 0.92:.1f} {-r * 0.1:.1f} Q0 {r * 0.38:.1f} {r * 0.92:.1f} {-r * 0.1:.1f}" fill="none" stroke="{SIYOH}" stroke-width="1.6" opacity="0.6"/></g></g>')


def _yarim_top(r=13):
    """Chala aytilgan soʻz («to»): toʻpning yarmi chizilgan, yarmi uzuq chiziq."""
    return (f'<circle r="{r}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-dasharray="3 3.4" opacity="0.6"/>'
            f'<path d="M0 {-r} A{r} {r} 0 0 0 0 {r} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>')


def _top_ushlagan(bola, r=15):
    """Kichkintoy toʻpni ikki qoʻllab qorni oldida ushlab turibdi. Qaytaradi: quchoq SVG (bola koordinatasida)."""
    bola.qol('ch', (-12, -40))
    bola.qol('ong', (12, -40))
    return _qizil_top(0, -43, r)


# ---------------- a_togri: Toʻgʻri qilib qaytar ----------------

TG_ONA, TG_BOLA, TG_K = 70, 232, 1.12


@sahna('a_togri', 1)
def a_togri_1():
    """Bola «to» deydi (pufakda yarim toʻp). Ona tuzatmaydi: bosh irgʻab, «Ha, toʻp!» deydi (pufakda butun toʻp)."""
    s = Sahna(8)
    ona = Ona(s, TG_ONA, k=1.0).qara(4, 2).gapir(36, 58, qadam=9, kalit=False).kul(36, 99)
    ona.bosh(0, {0: 0, 36: 0, 41: 5, 46: 0, 51: 5, 56: 0, 100: 0})
    bola = Kichkintoy(s, TG_BOLA, k=TG_K).qara(-4, 0).gapir(6, 20, qadam=7, kalit=False).kul(62, 99, kalit=False).qis(30)
    quchoq = _top_ushlagan(bola)
    bo = bola.yuz_sahnada('gap_ch')
    p_bola = pufak(bo[0] - 24, bo[1] - 52, 46, 42, dum=(18, 46), ich=_yarim_top(), style=s.mayin((6, 92)))
    p_ona = pufak(124, 52, 64, 56, dum=(-34, 54), ich=_qizil_top(0, 0, 17) + chaqna(s, [(20, -16, 0.6)], 40, 60, kalit=True),
                  style=s.mayin((34, 92)))
    return s.svg(soya(TG_ONA, 52) + ona.chiz() + soya(TG_BOLA, 28) + f'<g {s.sakra(62, dy=-5)}>{bola.chiz(quchoq=quchoq)}</g>'
                 + p_bola + p_ona)


def _katta_qizil_belgi(s, a):
    """«Katta qizil toʻp»: pufakdagi toʻp a da kattalashib, qizarib ketadi."""
    k = {0: T('scale(0.62)'), a: T('scale(0.62)'), a + 10: T('scale(1.12)'), a + 14: T('scale(1)'), 100: T('scale(1)')}
    oddiy = _oq_top(0, 0, 15, style=s.harakat(O(0), {0: O(1), a + 6: O(1), a + 12: O(0), 100: O(0)}, ease='linear'))
    return f'<g {s.harakat(T("scale(1)"), k)}>{oddiy}{_qizil_top(0, 0, 15, style=s.harakat(O(1), {0: O(0), a + 6: O(0), a + 12: O(1), 100: O(1)}, ease="linear"))}</g>'


@sahna('a_togri', 2)
def a_togri_2():
    """Bola «Toʻp!» deydi (pufakda kichik toʻp). Ona yangi soʻz qoʻshadi: «Katta qizil toʻp» — pufakdagi toʻp
    kattalashib, qizil boʻladi."""
    s = Sahna(8)
    ona = Ona(s, TG_ONA, k=1.0).qara(4, 2).gapir(34, 62, qadam=9, kalit=False).kul(34, 99)
    kaft = (52, -66)
    ona.qol('ong', kaft, {0: 'dam', 30: 'dam', 36: kaft, 66: kaft, 74: 'dam', 100: 'dam'})
    bola = Kichkintoy(s, TG_BOLA, k=TG_K).qara(-4, 0).gapir(6, 20, qadam=7, kalit=False).kul(66, 99, kalit=False).qis(28)
    quchoq = _top_ushlagan(bola)
    bo = bola.yuz_sahnada('gap_ch')
    p_bola = pufak(bo[0] - 24, bo[1] - 52, 46, 42, dum=(18, 46), ich=_oq_top(0, 0, 11), style=s.mayin((6, 34)))
    p_ona = pufak(126, 52, 70, 60, dum=(-36, 54), ich=_katta_qizil_belgi(s, 40), style=s.mayin((32, 92)))
    return s.svg(soya(TG_ONA, 52) + ona.chiz() + soya(TG_BOLA, 28) + bola.chiz(quchoq=quchoq) + p_bola + p_ona
                 + chaqna(s, [(TG_BOLA - 36, 196, 0.7), (TG_BOLA + 34, 200, 0.6)], 52, 70))


@sahna('a_togri', 3)
def a_togri_3():
    """Ona savol beradi (pufakda toʻp va soʻroq), sabr bilan kutadi (uch nuqta). Bola javob beradi:
    pufakda toʻp va yuqoriga strelka — «Otaman!». Ona quvonadi."""
    s = Sahna(9)
    ona = Ona(s, TG_ONA, k=1.0).qara(4, 2).gapir(6, 26, qadam=9, kalit=False).kul(66, 99)
    ona.qatlam('qosh_baland', (6, 30), kalit=False)
    bola = Kichkintoy(s, TG_BOLA, k=TG_K).qara(-4, 0).gapir(50, 66, qadam=7).kul(70, 99, kalit=False).qis(40)
    bola.qatlam('qosh_baland', (30, 48), kalit=False)
    quchoq = _top_ushlagan(bola)
    sorov = _qizil_top(-10, 2, 14) + _sorov_belgi(16, 0, 1.0, KUBIK)
    javob = _qizil_top(-8, 8, 12) + _strelka('M10 12 L10 -10', (10, -14), -90)
    bo = bola.yuz_sahnada('gap_ch')
    p_ona = pufak(126, 52, 70, 58, dum=(-36, 54), ich=sorov, style=s.mayin((4, 40)))
    p_bola = pufak(bo[0] - 26, bo[1] - 56, 52, 48, dum=(20, 50), ich=javob, style=s.mayin((50, 92)))
    return s.svg(soya(TG_ONA, 52) + ona.chiz() + soya(TG_BOLA, 28) + f'<g {s.sakra(70, dy=-5)}>{bola.chiz(quchoq=quchoq)}</g>'
                 + kutish(s, bo[0] - 18, bo[1] - 30, 26, 46) + p_ona + p_bola)


# ---------------- t_top: Toʻp oʻyinlari ----------------

def _darvoza(x, y=YER, eni=58, boyi=46):
    """Kichkina darvoza (oldidan). Qaytaradi: (orqa, old) — toʻp ular orasida chiziladi."""
    w = eni / 2
    tor = ''.join(f'<path d="M{x - w + i:.1f} {y - boyi} V{y}" stroke="{KULRANG}" stroke-width="1.3" opacity="0.45"/>' for i in range(9, int(eni), 9))
    tor += ''.join(f'<path d="M{x - w} {y - boyi + j:.1f} H{x + w}" stroke="{KULRANG}" stroke-width="1.3" opacity="0.45"/>' for j in range(9, int(boyi), 9))
    orqa = f'<rect x="{x - w}" y="{y - boyi}" width="{eni}" height="{boyi}" fill="{OQ}" opacity="0.6"/>{tor}'
    ram = f'M{x - w} {y} V{y - boyi} H{x + w} V{y}'
    old = (f'<path d="{ram}" fill="none" stroke="{SIYOH}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
           f'<path d="{ram}" fill="none" stroke="{OQ}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>')
    return orqa, old


def _top_harakat(s, nuqtalar, kalit, ochiq, aylanish):
    """Toʻp: nuqtalar {foiz: (x, y)} markaz; ochiq {foiz: 0/1} koʻrinish; aylanish {foiz: daraja}."""
    yur = s.sur(kalit, nuqtalar, ease='linear')
    kor = s.harakat(O(1), {p: O(v) for p, v in ochiq.items()}, ease='linear')
    ayl = s.bur(0, aylanish, nuqta=(0, 0), ease='linear')
    return f'<g {kor}><g {yur}>{top(0, 0, 13, aylanish=ayl)}</g></g>'


TT_X, TT_DARVOZA = 128, 286


@sahna('t_top', 1)
def t_top_1():
    """Ona koʻrsatadi: tik turib tepadi (toʻp darvozaga dumalaydi), qoʻlda otadi (yoy boʻylab uchadi),
    choʻkkalab qoʻl bilan dumalatadi. Bola yonida kuzatib, har gal quvonadi."""
    s = Sahna(11)
    tik = Ona(s, TT_X, k=0.92, holat='tik').qara(4, 4).kul(0, 99)
    tik.qism('oyoq_ong', s.bur(-30, {0: 0, 6: 0, 10: 16, 12: -34, 18: 0, 100: 0}, nuqta=(10, -30)))
    past, oldin = _yetkaz(tik, 'ong', tik.mahalliy(160, 196)), tik.mahalliy(178, 150)
    tik.qol('ong', 'dam', {0: 'dam', 30: 'dam', 33: past, 38: past, 42: oldin, 48: 'dam', 100: 'dam'})
    tiz = Ona(s, TT_X, k=1.0).qara(4, 3).kul(0, 99)
    orqa_q, oldin_q = (152, 230), (176, 234)
    tiz.qol('ong', 'dam', {0: 'dam', 62: 'dam', 66: orqa_q, 70: orqa_q, 75: oldin_q, 80: 'dam', 100: 'dam'}, sahnada=True)
    Y = YER - 13
    ql = lambda odam, p: (odam.sahnaga(*p)[0] + 8, odam.sahnaga(*p)[1] - 4)
    yol = {0: (164, Y), 12: (164, Y), 26: (TT_DARVOZA - 4, Y), 30: (TT_DARVOZA - 4, Y), 31: ql(tik, past), 38: ql(tik, past),
           42: ql(tik, oldin)}
    A, B = ql(tik, oldin), (TT_DARVOZA - 2, YER - 22)
    for i in range(1, 5):
        t = i / 4
        yol[42 + 3 * i] = (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t - 70 * 4 * t * (1 - t))
    yol[58], yol[64], yol[70] = B, (orqa_q[0] + 6, orqa_q[1] + 8), (orqa_q[0] + 6, orqa_q[1] + 8)
    yol[75], yol[88], yol[92], yol[94], yol[100] = (oldin_q[0] + 8, Y), (TT_DARVOZA - 4, Y), (TT_DARVOZA - 4, Y), (164, Y), (164, Y)
    ochiq = {0: 1, 26: 1, 29: 0, 31: 0, 32: 1, 54: 1, 57: 0, 64: 0, 66: 1, 88: 1, 91: 0, 95: 0, 98: 1, 100: 1}
    aylanish = {0: 0, 12: 0, 26: 640, 30: 640, 31: 0, 74: 0, 88: 640, 94: 640, 94.01: 0, 100: 0}
    toʻp = _top_harakat(s, yol, (200, Y), ochiq, aylanish)
    tik_g = f'<g {s.harakat(O(1), {0: O(1), 61: O(1), 65: O(0), 95: O(0), 99: O(1), 100: O(1)}, ease="linear")}>{tik.chiz()}</g>'
    tiz_g = f'<g {s.harakat(O(0), {0: O(0), 61: O(0), 65: O(1), 95: O(1), 99: O(0), 100: O(0)}, ease="linear")}>{tiz.chiz()}</g>'
    bola = Kichkintoy(s, 44, k=1.1).qara(4, 2).kul(0, 99).qis(40)
    orqa, old = _darvoza(TT_DARVOZA)
    return s.svg(orqa + soya(TT_X, 46) + tik_g + tiz_g + soya(44, 27) + f'<g {s.sakra(27, 56, 89, dy=-6, eni=4)}>{bola.chiz()}</g>'
                 + toʻp + old + nuqtali(184, Y - 22, 254, Y - 22, strelka='bir', style=s.mayin((12, 28)))
                 + chaqna(s, [(TT_DARVOZA - 20, 198, 0.8), (TT_DARVOZA + 22, 204, 0.6)], 26, 40))


def _tep(s, bola, yon, t, kuch=32, kalit=0):
    """Tik turgan bola t da `yon` oyogʻi bilan tepadi (son atrofida burilib qaytadi). yon='ch' — chapga tepadi."""
    z = 1 if yon == 'ch' else -1
    hx = bola.SON[0] * (-1 if yon == 'ch' else 1)
    bola.qism(f'oyoq_{yon}', s.bur(kalit, {0: 0, t - 5: 0, t - 2: -z * 12, t: z * kuch, t + 5: 0, 100: 0}, nuqta=(hx, bola.SON[1])))
    return bola


def _yur_yol(s, bola, oraliqlar, kalit=(0, 0), qadam_px=16, tepish=None):
    """Bola bir necha oraliqda yuradi: oraliqlar [(a, b, x0, x1)] — a..b foizda x0 dan x1 ga (nisbiy siljish).
    Oyoqlar navbat bilan koʻtariladi, tana chayqaladi. tepish: {yon: {foiz: daraja}} — yurish orasida tepish
    (oyoq son atrofida buriladi). Tashqi guruh uchun siljish uslubini qaytaradi."""
    yol, ch, ong, chay = {0: (oraliqlar[0][2], 0)}, {0: T('none')}, {0: T('none')}, {0: 0}
    for a, b, x0, x1 in oraliqlar:
        yol[a] = (x0, 0)
        ch[a] = ong[a] = T('none')
        chay[a] = 0
        q = max(2, round(abs(x1 - x0) / qadam_px))
        d = (b - a) / q
        for i in range(q):
            t = a + d * i
            oyoq, boshqa = (ch, ong) if i % 2 == 0 else (ong, ch)
            oyoq[t + d * 0.5] = T(f'translate({(x1 - x0) / q * 0.25:.1f}px,-6px)')
            boshqa[t + d * 0.5] = T('none')
            oyoq[t + d] = boshqa[t + d] = T('none')
            yol[t + d * 0.5] = (x0 + (x1 - x0) * (i + 0.5) / q, -2)
            yol[t + d] = (x0 + (x1 - x0) * (i + 1) / q, 0)
            chay[t + d * 0.5] = 3 if i % 2 == 0 else -3
            chay[t + d] = 0
    yol[100] = (oraliqlar[-1][3], 0)
    ch[100] = ong[100] = T('none')
    chay[100] = 0
    for yon, kad in (tepish or {}).items():
        oyoq = ch if yon == 'ch' else ong
        oyoq.update({p: T(f'rotate({v}deg)') for p, v in kad.items()})
    bola.qism('oyoq_ch', s.harakat(T('none'), ch, nuqta=bola.son('ch')))
    bola.qism('oyoq_ong', s.harakat(T('none'), ong, nuqta=bola.son('ong')))
    bola.qism('tana', s.bur(0, chay, nuqta=(0, -30)))
    return s.sur(kalit, yol, ease='linear')


@sahna('t_top', 2)
def t_top_2():
    """Navbat bilan: ona toʻpni bolaga dumalatadi (strelka oʻngga), bola oyogʻi bilan qaytarib tepadi
    (strelka chapga), ona ushlab oladi."""
    s = Sahna(8)
    OX, BX, BK = 84, 248, 1.12
    ona = Ona(s, OX, k=1.0).qara(4, 3).kul(0, 99).gapir(30, 42, qadam=8, kalit=False)
    ust, oldin = (136, 233), (142, 234)
    ona.qol('ong', ust, {0: ust, 10: ust, 16: oldin, 24: 'dam', 50: 'dam', 58: ust, 100: ust}, sahnada=True)
    bola = Kichkintoy(s, BX, k=BK).qara(-4, 3).kul(44, 99).qis(20)
    _tep(s, bola, 'ch', 44)
    Y = YER - 13
    yol = {0: (140, Y), 14: (140, Y), 30: (214, Y), 42: (214, Y), 57: (142, Y), 100: (140, Y)}
    ayl = {0: 0, 14: 0, 30: 300, 42: 300, 57: 0, 100: 0}
    toʻp = _top_harakat(s, yol, (186, Y), {0: 1, 100: 1}, ayl)
    oldinga = nuqtali(150, Y - 34, 206, Y - 34, strelka='bir', style=s.mayin((12, 34)))
    ortga = nuqtali(206, Y - 50, 150, Y - 50, strelka='bir', style=s.mayin((42, 62)))
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BX, 28) + bola.chiz() + toʻp + ona.qol_svg('ong') + oldinga + ortga
                 + chaqna(s, [(BX - 30, 150, 0.7), (BX + 30, 156, 0.6)], 58, 74))


def _ot(x, y, k=1.0):
    """Maysa tutami."""
    return (f'<path transform="translate({x} {y}) scale({k})" d="M-6 0 Q-6 -8 -9 -12 Q-3 -8 -1 -2 Q0 -12 2 -15 Q3 -8 2 -2 Q5 -9 10 -11 Q6 -5 6 0 Z" '
            f'fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>')


def _quyosh(x, y, r=16, style=''):
    nur = ''.join(f'<path d="M{x + (r + 5) * math.cos(math.radians(a)):.1f} {y + (r + 5) * math.sin(math.radians(a)):.1f} '
                  f'L{x + (r + 12) * math.cos(math.radians(a)):.1f} {y + (r + 12) * math.sin(math.radians(a)):.1f}" stroke="{SIYOH}" '
                  f'stroke-width="2.6" stroke-linecap="round"/>' for a in range(0, 360, 45))
    return f'<g {style}>{nur}<circle cx="{x}" cy="{y}" r="{r}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="{KONTUR}"/></g>'


def _hovli(s, quyosh_x=300):
    """Ochiq havo: quyosh, daraxt, maysa. quyosh_x: odam boshi quyosh ostida qolmasin."""
    maysa = ''.join(_ot(x, YER + 2, k) for x, k in ((22, 1.0), (118, 0.8), (182, 1.0), (236, 0.8), (306, 1.0)))
    return (_quyosh(quyosh_x, 38, 14, s.bur(0, {0: 0, 100: 45}, ease='linear')) + daraxt(40, YER, 0.86) + maysa)


@sahna('t_top', 3)
def t_top_3():
    """Hovlida: bola toʻpni tepadi, ortidan yugurib boradi, yana tepadi va qaytadi. Ona daraxt yonida quvonadi."""
    s = Sahna(10)
    ona = Ona(s, 100, k=0.86, holat='tik').qara(4, 3).kul(0, 99)
    chapak(ona, 54, 70, marta=3, y=-70, keng=20)
    BX = 168
    bola = Kichkintoy(s, BX, k=1.04).qara(4, 2).kul(0, 99)
    tep = {4: 0, 7: 12, 9: -30, 13: 0, 44: 0, 47: 12, 49: -30, 53: 0}
    yur = _yur_yol(s, bola, [(16, 40, 0, 70), (76, 98, 70, 0)], kalit=(0, 0), tepish={'ong': tep})
    Y = YER - 12
    yol = {0: (BX + 22, Y), 9: (BX + 22, Y), 24: (BX + 96, Y), 49: (BX + 96, Y), 60: (BX + 140, Y), 64: (BX + 140, Y),
           66: (BX + 140, Y), 98: (BX + 22, Y), 100: (BX + 22, Y)}
    ochiq = {0: 1, 58: 1, 62: 0, 94: 0, 98: 1, 100: 1}
    ayl = {0: 0, 9: 0, 24: 360, 49: 360, 60: 600, 98: 600, 98.01: 0, 100: 0}
    toʻp = _top_harakat(s, yol, (BX + 60, Y), ochiq, ayl)
    return s.svg(_hovli(s) + soya(100, 40) + ona.chiz() + f'<g {yur}>{soya(BX, 25)}{bola.chiz()}</g>' + toʻp)


# ---------------- t_ortimdan: Ortimdan yur ----------------

def _bayroqcha(rang=QUYOSH):
    """Yetakchi bayroqchasi: (0, 0) — kaft, tayoq yuqoriga."""
    return (f'<path d="M0 6 L0 -36" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M0 6 L0 -36" stroke="{TOPCHA}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M1.5 -36 L24 -29 L1.5 -21 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>')


def _aylanish(s, a, b):
    """a..b oraligʻida bir marta aylanadi (old tomon — yon — orqa — yon — old): scaleX orqali."""
    d = (b - a) / 4
    k = {0: T('scaleX(1)'), a: T('scaleX(1)'), a + d: T('scaleX(0.12)'), a + 2 * d: T('scaleX(-1)'), a + 3 * d: T('scaleX(0.12)'),
         b: T('scaleX(1)'), 100: T('scaleX(1)')}
    return s.harakat(T('scaleX(1)'), k)


def _sakrash_qol(odam, sakrashlar, tepa_ch, tepa_ong, eni=5):
    """Har sakrashda ikki qoʻl yuqoriga koʻtariladi."""
    for yon, tepa in (('ch', tepa_ch), ('ong', tepa_ong)):
        yol = {0: 'dam', 100: 'dam'}
        for t in sakrashlar:
            yol[t - 2], yol[t + eni], yol[t + 2 * eni + 2] = 'dam', tepa, 'dam'
        odam.qol(yon, 'dam', yol)
    return odam


def _ortimdan(s, yetakchi_ona=True):
    """Ona va bola: yetakchi oʻngda (bayroqcha bilan) sakraydi va aylanadi, ikkinchisi chapda kechikib takrorlaydi."""
    OX, BX = (200, 100) if yetakchi_ona else (100, 222)
    ona = Ona(s, OX, k=0.9, holat='tik').qara(-4 if yetakchi_ona else 4, 3).kul(0, 99)
    bola = Kichkintoy(s, BX, k=1.06).qara(4 if yetakchi_ona else -4, 2).kul(0, 99).qis(70)
    ol, kech = (0, 6) if yetakchi_ona else (6, 0)            # ona va bola qachon boshlaydi
    _sakrash_qol(ona, (6 + ol, 22 + ol), (-52, -150), (52, -150))
    _sakrash_qol(bola, (6 + kech, 22 + kech), (-38, -84), (38, -84))
    bay_ona = ona.kaftda('ong', _bayroqcha()) if yetakchi_ona else ''
    bay_bola = '' if yetakchi_ona else bola.kaftda('ong', _bayroqcha())
    ona_g = f'<g {s.sakra(6 + ol, 22 + ol, dy=-16, eni=5)}><g {_aylanish(s, 46 + ol, 62 + ol)}>{ona.chiz()}{bay_ona}</g></g>'
    bola_g = f'<g {s.sakra(6 + kech, 22 + kech, dy=-14, eni=5)}><g {_aylanish(s, 46 + kech, 62 + kech)}>{bola.chiz()}{bay_bola}</g></g>'
    izlar = nuqtali(BX + 30, 150, OX - 36, 150, strelka='bir') if yetakchi_ona else nuqtali(OX + 34, 150, BX - 36, 150, strelka='bir')
    return soya(OX, 40) + soya(BX, 26) + ona_g + bola_g, f'<g {s.mayin((2, 98), kalit=True, otish=4)}>{izlar}</g>'


@sahna('t_ortimdan', 1)
def t_ortimdan_1():
    """Hovlida «ortimdan yur»: ona (bayroqcha bilan) oldinda sakraydi va aylanadi, bola orqasidan xuddi shunday qiladi."""
    s = Sahna(9)
    odamlar, izlar = _ortimdan(s, True)
    return s.svg(_hovli(s) + izlar + odamlar + chaqna(s, [(160, 120, 0.8), (260, 100, 0.6)], 80, 94))


@sahna('t_ortimdan', 2)
def t_ortimdan_2():
    """Endi bola boshlovchi: bayroqcha uning qoʻlida, u sakraydi va aylanadi; ona orqasidan takrorlaydi."""
    s = Sahna(9)
    odamlar, izlar = _ortimdan(s, False)
    return s.svg(_hovli(s) + izlar + odamlar + chaqna(s, [(160, 120, 0.8), (250, 104, 0.6)], 80, 94))


@sahna('t_ortimdan', 3)
def t_ortimdan_3():
    """Kun davomida jami kamida 180 daqiqa harakat: quyosh osmonda ertalabdan kechgacha yuradi, uchta soat
    (har biri 60 daqiqa) navbat bilan toʻladi. Bola bu orada yuradi, sakraydi, toʻp tepadi."""
    s = Sahna(12)
    quyosh = _quyosh(0, 0, 13)
    yol = {0: (24, 70), 50: (165, 24), 96: (306, 70), 100: (306, 70)}
    quyosh = f'<g {s.harakat(O(1), {0: O(0), 3: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease="linear")}><g {s.sur((165, 24), yol, ease="linear")}>{quyosh}</g></g>'
    soatlar = ''.join(soat_bolak(s, x, 94, 24, (15, 15, 15, 15), tuple(t0 + 6 * i for i in range(4)))
                      for x, t0 in ((95, 4), (165, 36), (235, 68)))
    BX = 150
    bola = Kichkintoy(s, BX, k=1.06).qara(2, 1).kul(0, 99).qis(60)
    yur = _yur_yol(s, bola, [(4, 16, 0, 40), (18, 30, 40, 0)], tepish={'ong': {72: 0, 75: 12, 77: -32, 81: 0}})
    _sakrash_qol(bola, (38, 48, 58), (-38, -84), (38, -84), eni=4)
    Y = YER - 12
    toʻp = _top_harakat(s, {0: (BX + 22, Y), 77: (BX + 22, Y), 90: (BX + 120, Y), 100: (BX + 120, Y)}, (BX + 22, Y),
                        {0: 0, 64: 0, 67: 1, 88: 1, 92: 0, 100: 0}, {0: 0, 77: 0, 90: 360, 100: 360})
    return s.svg(quyosh + soatlar + daraxt(40, YER, 0.8) + ''.join(_ot(x, YER + 2, 0.9) for x in (118, 236, 306))
                 + f'<g {yur}><g {s.sakra(38, 48, 58, dy=-14, eni=4)}>{soya(BX, 26)}{bola.chiz()}</g></g>' + toʻp)


# ---------------- j_bolishish: Boʻlishish va navbat ----------------

from .y12_24 import _nigoh, _kubik_yol


@sahna('j_bolishish', 1)
def j_bolishish_1():
    """Bola oʻrtogʻi bilan toʻpni navbat bilan tepishadi. Ona chetda turib kuzatadi (nigoh ularga qaratilgan)."""
    s = Sahna(8)
    ona = Ona(s, 56, k=0.9, holat='tik').qara(4, 4).kul(0, 99)
    BX, DX = 172, 290
    bola = Kichkintoy(s, BX, k=1.0).qara(4, 2).kul(0, 99).qis(30)
    dug = Dugona(s, DX, k=0.98).qara(-4, 2).kul(0, 99).qis(64)
    _tep(s, bola, 'ong', 12)
    _tep(s, dug, 'ch', 58)
    Y = YER - 13
    A, B = BX + 27, DX - 32
    topp = _top_harakat(s, {0: (A, Y), 12: (A, Y), 30: (B, Y), 58: (B, Y), 76: (A, Y), 100: (A, Y)},
                        ((A + B) / 2, Y), {0: 1, 100: 1}, {0: 0, 12: 0, 30: 300, 58: 300, 76: 0, 100: 0})
    return s.svg(soya(56, 44) + ona.chiz() + soya(BX, 25) + bola.chiz() + soya(DX, 24) + dug.chiz() + topp
                 + _nigoh(ona, 232, 150, s.mayin((2, 98), otish=4), qisqa=14)
                 + yurak(104, 62, 1.0, s.suz(30, 60, dy=-14)) + chaqna(s, [(232, 212, 0.7)], 26, 40) + chaqna(s, [(232, 212, 0.7)], 72, 86))


BL_MX, BL_O = 174, 26          # minora oʻrni va kubik oʻlchami


@sahna('j_bolishish', 2)
def j_bolishish_2():
    """Ona oʻrnak boʻladi: ikki kubigidan birini bolaning qoʻliga beradi («biri senga, biri menga»), keyin navbat
    bilan qurishadi: avval ona oʻz kubigini qoʻyadi, qoʻli bilan «endi sening navbating» deydi, bola ustiga qoʻyadi."""
    s = Sahna(9)
    OX, BOX = 98, 218
    ona = Ona(s, OX, k=1.0).qara(4, 3).kul(0, 99).gapir(4, 16, qadam=8, kalit=False).gapir(40, 52, qadam=8, kalit=False)
    bola = Kichkintoy(s, BOX, k=1.0).qara(-5, 3).kul(14, 99).qis(30)
    EG = 22
    ona.egil(EG, {0: 0, 2: EG, 62: EG, 70: 0, 100: 0})
    Y0, O_ = YER, BL_O
    pile1, pile2 = (128, Y0), (129, Y0 - O_)            # onaning ikki kubigi (ustma-ust), pastki nuqtasi
    ber = (188, Y0 - 40)                                 # qoʻldan qoʻlga uzatish joyi
    quchoq = (194, Y0 - 34)                              # bola kubikni ushlab turadi
    qoy, ust = (BL_MX, Y0), (BL_MX, Y0 - O_)
    tepa = (BL_MX + 4, Y0 - O_ - 14)
    ust_q = lambda v: (v[0], v[1] - O_ + 3)              # kaft kubik ustida
    chap_q = lambda v: (v[0] - O_ / 2 - 1, v[1] - O_ / 2)
    ong_q = lambda v: (v[0] + O_ / 2 + 1, v[1] - O_ / 2)
    p = lambda v: _yetkaz(ona, 'ong', _egik(ona, *v, EG))
    korsat = _yetkaz(ona, 'ong', _egik(ona, 188, 190, EG))
    ona.qol('ong', 'dam', {0: 'dam', 2: p(ust_q(pile2)), 5: p(ust_q(pile2)), 12: p(chap_q(ber)), 17: p(chap_q(ber)),
                                   22: p(ust_q(pile1)), 26: p(ust_q(pile1)), 31: p(ust_q((BL_MX, Y0 - 12))), 35: p(ust_q(qoy)), 37: p(ust_q(qoy)),
                                   43: korsat, 54: korsat, 60: 'dam', 100: 'dam'})
    bq = lambda v: _yetkaz(bola, 'ch', bola.mahalliy(*v))
    bola.qol('ch', bq(ong_q(ust)), {0: 'dam', 8: 'dam', 13: bq(ong_q(ber)), 17: bq(ong_q(ber)), 23: bq(ong_q(quchoq)), 58: bq(ong_q(quchoq)),
                                   66: bq(ong_q(tepa)), 72: bq(ong_q(ust)), 76: bq(ong_q(ust)), 84: 'dam', 100: 'dam'})
    k1 = _kubik_yol(s, {0: pile2, 5: pile2, 12: ber, 17: ber, 23: quchoq, 58: quchoq, 66: tepa, 72: ust, 100: ust}, ust, O_, ANOR, 'uchburchak')
    k2 = _kubik_yol(s, {0: pile1, 26: pile1, 31: (BL_MX, Y0 - 12), 35: qoy, 100: qoy}, qoy, O_, AQL, 'romb')
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')
    bolish = kubik(-14, 14, 18, ANOR, 'uchburchak') + kubik(14, 14, 18, AQL, 'romb') + f'<path d="M0 -16 V16" stroke="{SIYOH}" stroke-width="2.4" stroke-dasharray="3 3"/>'
    navbat = kubik(-12, 12, 18, ANOR, 'uchburchak') + _strelka('M2 -2 Q12 -14 22 -2', (23, -1), 30)
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BOX, 26) + bola.chiz(qolsiz=('ch',)) + f'<g {yangila}>{k2}{k1}</g>'
                 + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + pufak(154, 44, 66, 52, dum=(-32, 50), ich=bolish, style=s.mayin((2, 24)))
                 + pufak(166, 52, 60, 46, dum=(-40, 44), ich=navbat, style=s.mayin((40, 58), kalit=False))
                 + chaqna(s, [(BL_MX - 22, Y0 - 66, 0.8), (BL_MX + 22, Y0 - 72, 0.6)], 78, 94))


def _mashina_sorov():
    """«Men ham oʻynasam boʻladimi?»: mashinacha va soʻroq belgisi."""
    return narsa('mashina', -9, 0, 36) + _sorov_belgi(17, 0, 1.0, KUBIK)


@sahna('j_bolishish', 3)
def j_bolishish_3():
    """Ikki bola mashinachani talashadi (qoshlari chimirilgan). Ona: «Sen ham oʻynamoqchimisan? Soʻra» —
    qoʻli bilan bolaga ishora qiladi. Bola soʻraydi (mashina + soʻroq), oʻrtogʻi mashinani beradi, ikkalasi kuladi."""
    s = Sahna(10)
    BX, DX, C = 176, 278, 227
    CY = YER - 46
    ona = Ona(s, 58, k=0.95).qara(4, 3).kul(0, 99).gapir(24, 38, qadam=7, kalit=False)
    bola = Kichkintoy(s, BX, k=1.0).qara(4, 2)
    dug = Dugona(s, DX, k=0.98).qara(-4, 2)
    bola.qatlam('qosh_xafa', (0, 24), kalit=False).qatlam('ogiz_xafa', (0, 24), kalit=False).gapir(42, 56, qadam=7)
    bola.kul((66, 99), kalit=False).qis(36, 62)
    dug.qatlam('qosh_xafa', (0, 24), kalit=False).qatlam('ogiz_xafa', (0, 24), kalit=False).kul((60, 99), kalit=False).qis(30, 50)
    # mashina markazi: talash (tebranadi) -> oʻrtogʻida -> bolaga uzatiladi -> bolada
    QOL = 17
    m = {0: (C, CY), 4: (C - 6, CY), 8: (C + 6, CY), 12: (C - 6, CY), 16: (C + 6, CY), 20: (C, CY),
         26: (C + 14, CY + 3), 58: (C + 14, CY + 3), 64: (C - 2, CY), 68: (C - 2, CY), 76: (BX + 24, CY + 3), 100: (BX + 24, CY + 3)}
    mk = (C + 14, CY + 3)
    chap = lambda v: (v[0] - QOL, v[1] + 3)
    ong = lambda v: (v[0] + QOL, v[1] + 3)
    bm, dm = bola.mahalliy, dug.mahalliy
    sor = bm(BX + 32, CY - 2)
    bola.qol('ong', sor, {0: bm(*chap(m[0])), **{p: bm(*chap(m[p])) for p in (4, 8, 12, 16, 20)}, 23: bm(*chap(m[20])),
                          28: 'dam', 42: 'dam', 46: sor, 56: sor, 60: 'dam', 62: bm(*chap(m[64])), 64: bm(*chap(m[64])), 68: bm(*chap(m[68])),
                          76: bm(*chap(m[76])), 100: bm(*chap(m[76]))})
    dug.qol('ch', dm(*ong(mk)), {0: dm(*ong(m[0])), **{p: dm(*ong(m[p])) for p in (4, 8, 12, 16, 20)}, 26: dm(*ong(m[26])),
                                 58: dm(*ong(m[58])), 64: dm(*ong(m[64])), 68: dm(*ong(m[68])), 72: 'dam', 100: 'dam'})
    mashina = f'<g {s.yur(mk, m)}>{narsa("mashina", 0, 0, 44)}</g>'
    korsat = ona.mahalliy(132, 196)
    ona.qol('ong', 'dam', {0: 'dam', 24: 'dam', 28: korsat, 40: korsat, 46: 'dam', 100: 'dam'})
    titra = s.harakat(T('none'), {0: T('none'), 3: T('rotate(-3deg)'), 7: T('rotate(3deg)'), 11: T('rotate(-3deg)'),
                                  15: T('rotate(3deg)'), 19: T('rotate(-2deg)'), 22: T('none'), 100: T('none')}, nuqta=(C, YER))
    return s.svg(soya(58, 50) + ona.chiz() + f'<g {titra}>' + soya(BX, 25) + bola.chiz(qolsiz=('ong',)) + soya(DX, 24)
                 + dug.chiz(qolsiz=('ch',)) + mashina + bola.qol_svg('ong') + dug.qol_svg('ch') + '</g>'
                 + pufak(122, 46, 66, 46, dum=(-28, 40), ich=_mashina_sorov(), style=s.mayin((24, 42), kalit=False))
                 + pufak(196, 92, 66, 46, dum=(-16, 40), ich=_mashina_sorov(), style=s.mayin((42, 60)))
                 + yurak(227, 128, 1.1, s.suz(72, 96, dy=-18, kalit=False)) + chaqna(s, [(206, 150, 0.7), (250, 146, 0.8)], 74, 90))


# ---------------- a_boshqotirma: Boshqotirma va ranglar ----------------

BQ_S, BQ_P = 34, 5             # boʻlak oʻlchami, ramka qalinligi
BQ_CHEKKA = {                  # (tepa, oʻng, past, chap): 1 — doʻmboq, -1 — chuqurcha, 0 — tekis
    (0, 0): (0, 1, 1, 0), (1, 0): (0, 0, 1, -1), (0, 1): (-1, 1, 0, 0), (1, 1): (-1, 0, 0, -1)}


def _bolak_yoli(S, chekka, r=5.0):
    """Boshqotirma boʻlagining konturi (0..S kvadrat, chekkalarida doʻmboq yoki chuqurcha)."""
    t, o, p, c = chekka
    m = S / 2

    def yoy(v, x1, y1, x2, y2):
        return f' L{x1:g} {y1:g} A{r} {r} 0 0 {1 if v > 0 else 0} {x2:g} {y2:g}' if v else ''
    return (f'M0 0' + yoy(t, m - r, 0, m + r, 0) + f' L{S} 0' + yoy(o, S, m - r, S, m + r) + f' L{S} {S}'
            + yoy(p, m + r, S, m - r, S) + f' L0 {S}' + yoy(c, 0, m + r, 0, m - r) + ' Z')


def _mushuk_rasm(W):
    """Boshqotirma rasmi: mushuk yuzi (0..W kvadratda)."""
    k = W / 60
    return (f'<g transform="scale({k:g})"><rect width="60" height="60" fill="{QUYOSH_OCH}"/>'
            f'<path d="M9 30 L12 6 L26 17 Q30 16 34 17 L48 6 L51 30 Q54 52 30 53 Q6 52 9 30 Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M14 13 L21 18 M46 13 L39 18" stroke="{PUSHTI}" stroke-width="3" stroke-linecap="round"/>'
            f'<ellipse cx="22" cy="31" rx="3" ry="4" fill="{SIYOH}"/><ellipse cx="38" cy="31" rx="3" ry="4" fill="{SIYOH}"/>'
            f'<path d="M27 38 H33 L30 41 Z" fill="{SIYOH}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<path d="M24 45 Q27 48 30 45 Q33 48 36 45" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M19 40 L3 37 M19 43 L4 46 M41 40 L57 37 M41 43 L56 46" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round" opacity="0.7"/></g>')


def _bolak(s, ustun, qator, kalit, yol=None, burchak=0):
    """Bitta boʻlak (rasm qismi bilan). kalit/yol — boʻlak markazining sahnadagi oʻrni."""
    S = BQ_S
    cid = s.yangi_id()
    d = _bolak_yoli(S, BQ_CHEKKA[(ustun, qator)])
    ich = (f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
           f'<g clip-path="url(#{cid})"><g transform="translate({-ustun * S} {-qator * S})">{_mushuk_rasm(2 * S)}</g></g>'
           f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>')
    return f'<g {s.yur(kalit, yol)}><g transform="rotate({burchak}) translate({-S / 2} {-S / 2})">{ich}</g></g>'


def _bq_ramka(x, y):
    """Boshqotirma taxtachasi: (x, y) — chap yuqori burchak; boʻsh uyalar uzuq chiziq bilan."""
    S, P = BQ_S, BQ_P
    W = 2 * S + 2 * P
    uya = ''.join(f'<path d="{_bolak_yoli(S, BQ_CHEKKA[(u, q)])}" transform="translate({x + P + u * S} {y + P + q * S})" fill="none" '
                  f'stroke="{SIYOH}" stroke-width="1.4" stroke-dasharray="3 3" opacity="0.45"/>' for u in (0, 1) for q in (0, 1))
    return (f'<rect x="{x}" y="{y}" width="{W}" height="{W}" rx="6" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="{x + P}" y="{y + P}" width="{2 * S}" height="{2 * S}" fill="{OQ}"/>' + uya)


def _bq_markaz(x, y, u, q):
    return (x + BQ_P + u * BQ_S + BQ_S / 2, y + BQ_P + q * BQ_S + BQ_S / 2)


def _mushuk_belgi(k=0.55):
    """Pufak ichida: mushuk yuzi (nomlash)."""
    return f'<g transform="scale({k}) translate(-30 -32)">{_mushuk_rasm(60).replace(f"<rect width=\"60\" height=\"60\" fill=\"{QUYOSH_OCH}\"/>", "")}</g>'


@sahna('a_boshqotirma', 1)
def a_boshqotirma_1():
    """Birga yigʻishadi: ona pastki chap boʻlakni joyiga qoʻyib nomlaydi («mushuk»), bola qoʻlidagi oxirgi boʻlakni
    qoʻyadi, rasm toʻladi — bola qarsak chaladi va «mushuk» deydi."""
    s = Sahna(9)
    OX, BOX = 80, 244
    RX, RY = 137, YER - 2 * BQ_S - 2 * BQ_P
    ona = Ona(s, OX, k=1.0).qara(4, 4).kul(0, 99).gapir(28, 40, qadam=7, kalit=False)
    bola = Chaqaloq(s, BOX, k=1.04, soch='kalta').qara(-5, 3).kul(70, 99, kalit=False).gapir(74, 88, qadam=7).qis(20, 60)
    EG = 22
    ona.egil(EG, {0: 0, 3: EG, 30: EG, 36: 0, 100: 0})
    bl, br = _bq_markaz(RX, RY, 0, 1), _bq_markaz(RX, RY, 1, 1)
    # ona: yerdagi boʻlakni oladi va joyiga qoʻyadi (kaft boʻlakning chap qismida)
    b1 = (124, YER - 17)
    of1 = (-9, -4)
    h = lambda v: _yetkaz(ona, 'ong', _egik(ona, v[0] + of1[0], v[1] + of1[1], EG))
    yol1 = {0: b1, 8: b1, 16: (b1[0] + 14, b1[1] - 40), 24: bl, 100: bl}
    ona.qol('ong', 'dam', {0: 'dam', 3: 'dam', 8: h(b1), 16: h(yol1[16]), 24: h(bl), 28: h(bl), 34: 'dam', 100: 'dam'})
    # bola: qoʻlidagi boʻlakni koʻrib turadi, soʻng joyiga qoʻyadi, keyin qarsak
    of2 = (11, -3)
    b2 = (216, YER - 38)
    hb = lambda v: _yetkaz(bola, 'ch', bola.mahalliy(v[0] + of2[0], v[1] + of2[1]))
    yol2 = {0: b2, 44: b2, 52: (br[0] + 4, br[1] - 32), 60: br, 100: br}
    chapak(bola, 70, 94, marta=3, y=-46, keng=20)
    bola.qol('ong', 'dam', bola._kaft['ong'][1])
    och, birga = (-20, -50), (-5, -46)
    bola.qol('ch', hb(br), {0: hb(b2), 44: hb(b2), 52: hb(yol2[52]), 60: hb(br), 64: hb(br), 70: och,
                            74: birga, 78: och, 82: birga, 86: och, 90: birga, 94: och, 98: hb(b2), 100: hb(b2)})
    yangila = s.harakat(O(1), {0: O(0), 2: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    tl, tr = _bq_markaz(RX, RY, 0, 0), _bq_markaz(RX, RY, 1, 0)
    bolaklar = (_bolak(s, 0, 0, tl) + _bolak(s, 1, 0, tr) + _bolak(s, 0, 1, bl, yol1)
                + f'<g {yangila}>' + _bolak(s, 1, 1, br, yol2) + '</g>')
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BOX, 34) + bola.chiz(qolsiz=('ch',)) + _bq_ramka(RX, RY) + bolaklar
                 + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + pufak(128, 50, 58, 48, dum=(-26, 46), ich=_mushuk_belgi(), style=s.mayin((26, 44), kalit=False))
                 + pufak(262, 96, 58, 48, dum=(-12, 40), ich=_mushuk_belgi(), style=s.mayin((72, 94)))
                 + chaqna(s, [(RX - 8, RY - 6, 0.8), (RX + 86, RY - 10, 0.7), (RX + 40, RY - 22, 0.6)], 64, 84))


def _boyoq_tomchi(rang=ANOR, k=1.0):
    """Rang belgisi: boʻyoq tomchisi."""
    return (f'<g transform="scale({k})"><path d="M0 -15 Q11 -1 11 5 A11 11 0 0 1 -11 5 Q-11 -1 0 -15 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-5 3 Q-5 8 -1 10" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.8"/></g>')


def _uchburchak_blok(x, y=YER, eni=36, boyi=31, rang=QUYOSH, style=''):
    """Uchburchak shaklli yogʻoch blok. (x, y) — pastki oʻrta nuqta."""
    h = eni / 2
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><path d="M{-h} 0 L0 {-boyi} L{h} 0 Z" fill="{rang}" stroke="{SIYOH}" '
            f'stroke-width="{KONTUR}" stroke-linejoin="round"/></g></g>')


def _sakrat(s, *vaqtlar, dy=-8):
    """Narsa koʻrsatilganda joyida sakraydi (pastki nuqtasidan)."""
    k = {0: T('none'), 100: T('none')}
    for t in vaqtlar:
        k[t - 2.5], k[t], k[t + 3] = T('none'), T(f'translate(0px,{dy}px)'), T('none')
    return s.harakat(T('none'), k)


def _stol(x, eni=124, boyi=44):
    """Bolalar stolchasi (yogʻoch rang). (x) — oʻrtasi, ust tomoni YER - boyi da."""
    return kursi(x, YER, eni, boyi, TANA)


BQ_STOL_X, BQ_STOL_Y = 192, YER - 44


@sahna('a_boshqotirma', 2)
def a_boshqotirma_2():
    """Stolchada uch narsa. Ona birma-bir koʻrsatib nomlaydi: rangini (qizil kubik — boʻyoq tomchisi), shaklini
    (uchburchak), hayvonni (mushuk). Koʻrsatilgan narsa sakraydi, bola soʻzni takrorlaydi."""
    s = Sahna(10)
    OX, BOX = 70, 290
    ona = Ona(s, OX, k=1.0).qara(4, 3).kul(0, 99)
    bola = Kichkintoy(s, BOX, k=1.0).qara(-5, 3).kul(0, 99, kalit=False).qis(30, 60, 90)
    EG = 10
    ona.egil(EG, {0: 0, 3: EG, 90: EG, 96: 0, 100: 0})
    Y = BQ_STOL_Y
    KX, UX, MX = 156, 194, 232
    davr = [(4, 26), (36, 58), (68, 90)]
    for a, b in davr:
        ona.gapir(a + 3, a + 12, qadam=6, kalit=False)
        bola.gapir(a + 13, a + 21, qadam=6, kalit=False)
    nishon = [(KX, Y - 40), (UX, Y - 42), (MX, Y - 52)]
    hk = [_yetkaz(ona, 'ong', _egik(ona, *v, EG), 0.95) for v in nishon]
    yol = {0: 'dam', 3: 'dam'}
    for (a, b), v in zip(davr, hk):
        yol[a + 2], yol[b - 2] = v, v
    yol[96], yol[100] = 'dam', 'dam'
    ona.qol('ong', hk[0], yol)
    narsalar = (kubik(KX, Y, 30, ANOR, '', style=_sakrat(s, 9, 15))
                + _uchburchak_blok(UX, Y, style=_sakrat(s, 41, 47))
                + f'<g {_sakrat(s, 73, 79)}>{mushuk(s, MX, Y, k=0.52, miyov=(74, 82))}</g>')
    belgilar = [_boyoq_tomchi(), f'<path d="M-14 11 L0 -13 L14 11 Z" fill="none" stroke="{SIYOH}" stroke-width="3.4" stroke-linejoin="round"/>', _mushuk_belgi()]
    pufaklar = ''.join(pufak(146, 50, 56, 48, dum=(-26, 44), ich=ich, style=s.mayin((a, b), kalit=(i == 0)))
                       for i, ((a, b), ich) in enumerate(zip(davr, belgilar)))
    return s.svg(soya(BQ_STOL_X, 66) + soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BOX, 26) + bola.chiz()
                 + _stol(BQ_STOL_X) + narsalar + ona.qol_svg('ong') + pufaklar)


@sahna('a_boshqotirma', 3)
def a_boshqotirma_3():
    """Ona soʻraydi: «Qaysi biri qizil?» (boʻyoq tomchisi + soʻroq). Bola stolchadagi uch kubikka qarab, qizilini
    oladi va koʻtarib koʻrsatadi; ona qarsak chalib maqtaydi."""
    s = Sahna(9)
    OX, BOX = 70, 242
    ona = Ona(s, OX, k=1.0).qara(4, 3).kul(0, 99).gapir(4, 18, qadam=7, kalit=False)
    bola = Kichkintoy(s, BOX, k=1.0).qara(-5, 6, yol={0: (-5, 6), 10: (-9, 7), 18: (-5, 7), 26: (-2, 8), 34: (-2, 8),
                                                      46: (-4, 1), 100: (-4, 1)})
    bola.kul(52, 99).qis(30)
    chapak(ona, 58, 84, marta=3, y=-84)
    O_ = 26
    Y = BQ_STOL_Y
    SR, KK, QZ = 166, 196, 226                      # sariq, koʻk, qizil kubiklar
    ush = lambda v: (v[0], v[1] - O_ + 3)
    h = lambda v: _yetkaz(bola, 'ch', bola.mahalliy(*ush(v)))
    tepa = bola.sahnaga(-38, -84)
    tepa = (tepa[0], tepa[1] + O_ - 3)
    yer = (QZ, Y)
    kyol = {0: yer, 38: yer, 50: tepa, 100: tepa}
    bola.qol('ch', h(tepa), {0: 'dam', 30: 'dam', 38: h(yer), 50: h(tepa), 94: h(tepa), 100: h(tepa)})
    kub = f'<g {s.yur(tepa, kyol)}>{kubik(0, 0, O_, ANOR, "")}</g>'
    yangila = s.harakat(O(1), {0: O(0), 2: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease='linear')
    sorov = f'<g transform="translate(-8 0)">{_boyoq_tomchi(k=0.9)}{_sorov_belgi(16, 0, 1.0, KUBIK)}</g>'
    return s.svg(soya(BQ_STOL_X, 66) + soya(OX, 52) + ona.chiz() + bola.chiz(qolsiz=('ch',)) + _stol(BQ_STOL_X)
                 + kubik(KK, Y, O_, KUBIK, '') + kubik(SR, Y, O_, QUYOSH, '') + f'<g {yangila}>{kub}</g>' + bola.qol_svg('ch')
                 + pufak(140, 50, 62, 48, dum=(-30, 44), ich=sorov, style=s.mayin((2, 40)))
                 + chaqna(s, [(tepa[0] - 24, tepa[1] - 36, 0.8), (tepa[0] + 4, tepa[1] - 52, 0.7)], 52, 86)
                 + yurak(124, 112, 1.0, s.suz(62, 90, dy=-16, kalit=False)))


# ---------------- a_dialog: Dialogik oʻqish (PEER) ----------------

DL_ONA, DL_BOLA, DL_KITOB, DL_ENI = 94, 224, 150, 100


def _dl(s, egil=None):
    """Ona tizzada (chapda), bola yonida oʻtiribdi, oldilarida katta ochiq kitob (chapda toʻp, oʻngda mushuk)."""
    ona = Ona(s, DL_ONA, k=1.0).qara(4, 4).kul(0, 99)
    bola = Chaqaloq(s, DL_BOLA, k=1.04, soch='kalta').qara(-5, 5)
    if egil:
        ona.egil(*egil)
    return ona, bola


def _dl_mushuk():
    """Kitobdagi mushuk (sahna nuqtasi): koʻrsatish uchun."""
    return (DL_KITOB + DL_ENI * 0.25, YER - 30)


def _dl_top():
    return (DL_KITOB - DL_ENI * 0.25, YER - 2 - DL_ENI * 0.31)


def _dl_chiz(s, ona, bola, ona_qol=(), bola_qol=(), ustida='', miyov=None, orqada=''):
    return s.svg(orqada + soya(DL_ONA, 52) + ona.chiz(qolsiz=ona_qol) + soya(DL_BOLA, 34) + bola.chiz(qolsiz=bola_qol)
                 + _kitob(s, DL_KITOB, YER - 2, DL_ENI, miyov=miyov)
                 + ''.join(ona.qol_svg(q) for q in ona_qol) + ''.join(bola.qol_svg(q) for q in bola_qol) + ustida)


def _gap(*qismlar, oraliq=30):
    """Pufak ichidagi «gap»: belgilar yonma-yon (har biri (0, 0) atrofida chizilgan)."""
    x0 = -oraliq * (len(qismlar) - 1) / 2
    return ''.join(f'<g transform="translate({x0 + i * oraliq:g} 0)">{q}</g>' for i, q in enumerate(qismlar))


def _plyus(k=1.0):
    return f'<path d="M-6 0 H6 M0 -6 V6" stroke="{SIYOH}" stroke-width="{3 * k:g}" stroke-linecap="round" transform="scale({k})"/>'


def _mini_top():
    return top(0, 0, 11)


@sahna('a_dialog', 1)
def a_dialog_1():
    """Ona kitobdagi mushukni koʻrsatib soʻraydi: «Bu kim? Nima qilyapti?» (mushuk + soʻroq). Bola oʻylaydi
    (uch nuqta), soʻng mushukni koʻrsatib javob beradi."""
    s = Sahna(9)
    EG = 12
    ona, bola = _dl(s, (EG, {0: 0, 3: EG, 36: EG, 42: 0, 100: 0}))
    ona.gapir(5, 22, qadam=7, kalit=False)
    bola.gapir(56, 68, qadam=6, kalit=False).kul(56, 96, kalit=False).qis(20, 44)
    mx, my = _dl_mushuk()
    kor = _yetkaz(ona, 'ong', _egik(ona, mx - 13, my - 22, EG))
    ona.qol('ong', kor, {0: 'dam', 3: 'dam', 8: kor, 34: kor, 40: 'dam', 100: 'dam'})
    bk = _yetkaz(bola, 'ch', bola.mahalliy(mx + 13, my - 22))
    bola.qol('ch', 'dam', {0: 'dam', 50: 'dam', 56: bk, 86: bk, 92: 'dam', 100: 'dam'})
    sorov = _gap(_mushuk_belgi(0.5), _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=30)
    return _dl_chiz(s, ona, bola, ('ong',), ('ch',),
                    pufak(132, 44, 66, 48, dum=(-26, 46), ich=sorov, style=s.mayin((4, 38)))
                    + kutish(s, DL_BOLA + 30, 136, 38, 54)
                    + pufak(262, 100, 54, 46, dum=(-24, 40), ich=_mushuk_belgi(0.55), style=s.mayin((56, 94), kalit=False)))


@sahna('a_dialog', 2)
def a_dialog_2():
    """Bola: «mushuk» (pufakda mushuk). Ona maqtaydi (uchqun, yurak) va bitta soʻz qoʻshib kengaytiradi:
    «Mushuk toʻp oʻynayapti» (mushuk + toʻp), kitobdagi toʻpni ham koʻrsatadi."""
    s = Sahna(10)
    EG = 14
    ona, bola = _dl(s, (EG, {0: 0, 38: 0, 42: EG, 84: EG, 90: 0, 100: 0}))
    bola.gapir(3, 15, qadam=6, kalit=False).kul(20, 99).qis(50)
    ona.gapir(42, 60, qadam=6, kalit=False)
    mx, my = _dl_mushuk()
    tx, ty = _dl_top()
    bk = _yetkaz(bola, 'ch', bola.mahalliy(mx + 13, my - 22))
    bola.qol('ch', 'dam', {0: bk, 24: bk, 30: 'dam', 100: 'dam'})
    km, kt = (_yetkaz(ona, 'ong', _egik(ona, mx - 13, my - 22, EG)), _yetkaz(ona, 'ong', _egik(ona, tx + 12, ty - 16, EG)))
    ona.qol('ong', kt, {0: 'dam', 40: 'dam', 46: km, 58: km, 64: kt, 80: kt, 88: 'dam', 100: 'dam'})
    keng = _gap(_mushuk_belgi(0.46), _plyus(), _mini_top(), oraliq=27)
    return _dl_chiz(s, ona, bola, ('ong',), ('ch',),
                    pufak(262, 100, 54, 46, dum=(-24, 40), ich=_mushuk_belgi(0.55), style=s.mayin((2, 32)))
                    + chaqna(s, [(118, 82, 0.8), (84, 70, 0.6)], 28, 42) + yurak(66, 96, 1.0, s.suz(26, 46, dy=-14, kalit=False))
                    + pufak(132, 44, 92, 48, dum=(-26, 46), ich=keng, style=s.mayin((40, 92))))


@sahna('a_dialog', 3)
def a_dialog_3():
    """Ona kengaytirilgan gapni aytadi (mushuk + toʻp), bola uni takrorlaydi — uning pufagida ham mushuk va toʻp.
    Ona quvonadi (yurak)."""
    s = Sahna(9)
    ona, bola = _dl(s)
    ona.gapir(4, 22, qadam=6, kalit=False)
    bola.gapir(40, 60, qadam=6, kalit=False).kul(62, 99).qis(30)
    mx, my = _dl_mushuk()
    bk = _yetkaz(bola, 'ch', bola.mahalliy(mx + 13, my - 22))
    bola.qol('ch', bk, {0: 'dam', 36: 'dam', 42: bk, 80: bk, 86: 'dam', 100: 'dam'})
    keng = lambda k: _gap(_mushuk_belgi(0.46 * k), _plyus(k), f'<g transform="scale({k})">{_mini_top()}</g>', oraliq=27 * k)
    return _dl_chiz(s, ona, bola, (), ('ch',),
                    pufak(132, 44, 92, 48, dum=(-26, 46), ich=keng(1), style=s.mayin((2, 34), kalit=False))
                    + pufak(250, 96, 88, 46, dum=(-30, 44), ich=keng(0.95), style=s.mayin((38, 94)))
                    + yurak(70, 92, 1.0, s.suz(64, 92, dy=-16, kalit=False)) + chaqna(s, [(206, 140, 0.7)], 62, 80))


def _uy_belgi(k=1.0):
    """Uy belgisi (oʻz hayoti: «bizning uyda»)."""
    return (f'<g transform="scale({k})"><path d="M-11 -1 L0 -11 L11 -1 V10 H-11 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<rect x="-3" y="2" width="6" height="8" fill="{TANA}" stroke="{SIYOH}" stroke-width="1.6"/></g>')


@sahna('a_dialog', 4)
def a_dialog_4():
    """Oxirida kitobni hayotga bogʻlaydi: ona soʻraydi «Senda ham shunday mushuk bormi?» (mushuk + uy + soʻroq).
    Bola xonadagi mushukka oʻgirilib koʻrsatadi va «ha» deydi; mushuk miyovlaydi."""
    s = Sahna(10)
    ona, bola = _dl(s)
    ona.gapir(4, 22, qadam=6, kalit=False).qara(4, 4, {0: (4, 4), 50: (4, 4), 56: (6, 1), 100: (6, 1)})
    bola.qara(-5, 5, {0: (-5, 5), 34: (-5, 5), 40: (6, 2), 100: (6, 2)}).gapir(52, 64, qadam=6, kalit=False).kul(52, 99).qis(24, 70)
    MX = 292
    kor = (40, -54)
    bola.qol('ong', kor, {0: 'dam', 38: 'dam', 46: kor, 90: kor, 96: 'dam', 100: 'dam'})
    sorov = _gap(_mushuk_belgi(0.44), _uy_belgi(0.95), _sorov_belgi(0, 0, 0.95, KUBIK), oraliq=26)
    return _dl_chiz(s, ona, bola, (), ('ong',),
                    pufak(132, 44, 96, 48, dum=(-26, 46), ich=sorov, style=s.mayin((2, 40)))
                    + pufak(218, 62, 58, 46, dum=(-6, 46), ich=_gap(_mushuk_belgi(0.46), yurak(0, 0, 0.9), oraliq=24),
                            style=s.mayin((50, 94), kalit=False))
                    + soya(MX, 22) + mushuk(s, MX, YER, k=0.62, miyov=(56, 70))
                    + nuqtali(DL_BOLA + 46, 196, MX - 22, 214, strelka='bir', style=s.mayin((44, 90), kalit=False)))


# ---------------- q_maxsus_vaqt: 5 daqiqalik «maxsus vaqt» (PRIDE) ----------------

def _besh_daqiqa(s, x=290, y=42, r=24, a=4, b=90):
    """5 daqiqa: soat yuzida 12 dan 1 gacha boʻlak (beshdan bir soat) va shu boʻlak boʻylab yuradigan mil (raqamsiz)."""
    rr = r - 4
    p1 = (x, y - rr)
    p2 = (x + rr * math.cos(math.radians(-60)), y + rr * math.sin(math.radians(-60)))
    belgi = ''.join(f'<path d="M{x + (r - 3) * math.cos(math.radians(u)):.1f} {y + (r - 3) * math.sin(math.radians(u)):.1f} '
                    f'L{x + (r - 7) * math.cos(math.radians(u)):.1f} {y + (r - 7) * math.sin(math.radians(u)):.1f}" stroke="{SIYOH}" '
                    f'stroke-width="2.2" stroke-linecap="round"/>' for u in range(0, 360, 90))
    mil = s.bur(30, {0: 0, a: 0, b: 30, 96: 30, 100: 0}, nuqta=(x, y), ease='linear')
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{x} {y} L{p1[0]:.1f} {p1[1]:.1f} A{rr} {rr} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            + belgi + f'<g {mil}><path d="M{x} {y} V{y - rr + 3}" stroke="{SIYOH}" stroke-width="2.8" stroke-linecap="round"/></g>'
            f'<circle cx="{x}" cy="{y}" r="3" fill="{SIYOH}"/>')


def _undov(k=1.0):
    """Buyruq belgisi: undov (shakl)."""
    return (f'<g transform="scale({k})"><path d="M0 -12 V3" stroke="{SIYOH}" stroke-width="4.4" stroke-linecap="round"/>'
            f'<circle cx="0" cy="10.5" r="2.8" fill="{SIYOH}"/></g>')


def _xafa_yuz(k=1.0):
    """Tanqid belgisi: qovogʻi soliq yuz."""
    return (f'<g transform="scale({k})"><circle r="12" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<circle cx="-4.3" cy="-2" r="1.6" fill="{SIYOH}"/><circle cx="4.3" cy="-2" r="1.6" fill="{SIYOH}"/>'
            f'<path d="M-6 -6.5 L-2.5 -5 M6 -6.5 L2.5 -5" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M-4.6 7 Q0 3.2 4.6 7" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/></g>')


def _taqiqli(ich, k=0.36):
    """Belgi ustida taqiq (qizil doira va chiziq)."""
    return ich + f'<g transform="scale({k})">{taqiq(0, 0, 40)}</g>'


MV_ONA, MV_BOLA = 84, 236
MV_ONA_M, MV_BOLA_M = 142, 196      # onaning va bolaning minorasi


def _minora(x, ranglar, O_=24, shakllar=None):
    """Ustma-ust kubiklar (pastdan yuqoriga)."""
    shakllar = shakllar or ['doira', 'romb', 'uchburchak', 'doira']
    return ''.join(kubik(x, YER - i * O_, O_, r, shakllar[i % len(shakllar)]) for i, r in enumerate(ranglar))


@sahna('q_maxsus_vaqt', 1)
def q_maxsus_vaqt_1():
    """5 daqiqa (soatda boʻlaklar toʻladi). Bola oʻyinni oʻzi tanlaydi: uchta oʻyinchoqdan kubiklarni koʻrsatadi,
    ona bosh irgʻab unga ergashadi — tanlov bolaniki."""
    s = Sahna(10)
    OX, BOX = 56, 266
    ona = Ona(s, OX, k=1.0).qara(4, 4, {0: (4, 4), 14: (4, 4), 20: (6, 6), 100: (6, 6)}).kul(0, 99)
    ona.bosh(0, {0: 0, 30: 0, 34: 6, 38: -2, 42: 5, 46: 0, 100: 0})
    bola = Chaqaloq(s, BOX, k=1.04, soch='kalta').qara(-5, 4).kul(30, 99).gapir(30, 42, qadam=6, kalit=False).qis(20, 70)
    QX, GX, KX = 124, 168, 214
    kor = _yetkaz(bola, 'ch', bola.mahalliy(KX + 4, YER - 74))
    bola.qol('ch', kor, {0: 'dam', 10: 'dam', 18: kor, 46: kor, 52: 'dam', 100: 'dam'})
    sakra = _sakrat(s, 24, 30)
    xira = s.harakat(O(1), {0: O(1), 26: O(1), 32: O(0.45), 94: O(0.45), 99: O(1), 100: O(1)}, ease='linear')
    oyinchoqlar = (f'<g {xira}>' + narsa('qalam', QX, YER - 22, 50, burchak=-30) + narsa('qogirchoq', GX, YER - 28, 60) + '</g>'
                   + f'<g {sakra}>' + kubik(KX - 13, YER, 24, KUBIK, 'romb') + kubik(KX + 13, YER, 24, ANOR, 'doira')
                   + kubik(KX, YER - 24, 24, QUYOSH, 'uchburchak') + '</g>')
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BOX, 34) + bola.chiz(qolsiz=('ch',)) + oyinchoqlar + bola.qol_svg('ch')
                 + _besh_daqiqa(s) + pufak(250, 112, 52, 44, dum=(10, 40), ich=kubik(0, 12, 24, ANOR, 'doira'), style=s.mayin((28, 56), kalit=False))
                 + chaqna(s, [(KX, YER - 64, 0.8)], 26, 44))


def _mv_sahna(s, bola_kubik=(0, 30, 46), ona_kubik=None, EG=22):
    """Ona va bola yonma-yon, har birining oʻz minorasi. bola_kubik: (boshlash, koʻtarish, qoʻyish) — bola qoʻlidagi
    qizil kubikni oʻz minorasining ustiga qoʻyadi. ona_kubik: xuddi shunday (taqlid)."""
    ona = Ona(s, MV_ONA, k=1.0).qara(4, 4).kul(0, 99)
    bola = Chaqaloq(s, MV_BOLA, k=1.04, soch='kalta').qara(-5, 4).qis(22, 70)
    O_ = 24
    narsa_ = ''

    def qoy(odam, yon, x, past, t, egik=None):
        a, b, c = t
        tepa_n, ust = (x + 2, YER - 2 * O_ - 14), (x, YER - 2 * O_)
        ush = lambda v: (v[0] + (11 if yon == 'ch' else -11), v[1] - O_ / 2)
        f = (lambda v: _yetkaz(odam, yon, _egik(odam, *ush(v), egik))) if egik is not None else (lambda v: _yetkaz(odam, yon, odam.mahalliy(*ush(v))))
        odam.qol(yon, f(ust), {0: f(past), b: f(past), c - 5: f(tepa_n), c: f(ust), c + 4: f(ust), c + 10: 'dam', 100: 'dam'})
        return f'<g {s.yur(ust, {0: past, b: past, c - 5: tepa_n, c: ust, 100: ust})}>{kubik(0, 0, O_, ANOR, "uchburchak")}</g>'
    narsa_ += qoy(bola, 'ch', MV_BOLA_M, (MV_BOLA - 30, YER - 20), bola_kubik)
    if ona_kubik:
        ona.egil(EG, {0: 0, ona_kubik[1] - 4: 0, ona_kubik[1]: EG, ona_kubik[2] + 6: EG, ona_kubik[2] + 12: 0, 100: 0})
        narsa_ += qoy(ona, 'ong', MV_ONA_M, (MV_ONA + 40, YER - 34), ona_kubik, EG)
    return ona, bola, narsa_


def _mv_chiz(s, ona, bola, narsa_, ona_qol=(), ustida=''):
    return s.svg(soya(MV_ONA, 52) + ona.chiz(qolsiz=ona_qol) + soya(MV_BOLA, 34) + bola.chiz(qolsiz=('ch',))
                 + _minora(MV_ONA_M, (KUBIK, QUYOSH)) + _minora(MV_BOLA_M, (KUBIK, QUYOSH)) + narsa_
                 + ''.join(ona.qol_svg(q) for q in ona_qol) + bola.qol_svg('ch') + ustida)


@sahna('q_maxsus_vaqt', 2)
def q_maxsus_vaqt_2():
    """Bolaga ergashadi: bola minorasiga qizil kubik qoʻyadi — ona ham oʻzinikiga xuddi shunday qoʻyadi (taqlid).
    Bola «minora!» deydi — ona aynan qaytaradi (bir xil pufak), soʻng maqtaydi (yurak, uchqun)."""
    s = Sahna(10)
    ona, bola, narsa_ = _mv_sahna(s, (0, 6, 22), (0, 28, 44))
    bola.gapir(52, 62, qadam=5, kalit=False).kul(52, 99)
    ona.gapir(66, 76, qadam=5, kalit=False).gapir(84, 92, qadam=5, kalit=False)
    gap = lambda k: kubik(0, 13, 26 * k, ANOR, 'uchburchak')
    return _mv_chiz(s, ona, bola, narsa_, ('ong',),
                    pufak(266, 110, 48, 46, dum=(-18, 40), ich=gap(1), style=s.mayin((50, 92)))
                    + pufak(150, 52, 48, 46, dum=(-30, 46), ich=gap(0.9), style=s.mayin((64, 82)))
                    + yurak(120, 104, 1.0, s.suz(84, 98, dy=-14, kalit=False)) + chaqna(s, [(MV_BOLA_M, YER - 92, 0.7), (MV_ONA_M, YER - 92, 0.7)], 84, 96)
                    + nuqtali(MV_BOLA_M - 22, YER - 84, MV_ONA_M + 22, YER - 84, strelka='bir', style=s.mayin((26, 48), kalit=False)))


@sahna('q_maxsus_vaqt', 3)
def q_maxsus_vaqt_3():
    """Bu vaqtda ona buyruq (undov), savol (soʻroq) va tanqid (qovogʻi soliq yuz) bermaydi: uchala belgi taqiq bilan
    birin-ketin chiqadi. Ona jim kulib kuzatadi, bola oʻynayveradi."""
    s = Sahna(10)
    ona, bola, narsa_ = _mv_sahna(s, (0, 46, 62))
    bola.kul(66, 99)
    ich = ''.join(f'<g transform="translate({x} 0)">{q}</g>' for x, q in zip((-38, 0, 38), [
        f'<g {s.pop(6, 96)}>{_taqiqli(_undov())}</g>', f'<g {s.pop(26, 96)}>{_taqiqli(_sorov_belgi(0, 0, 1.0, SIYOH))}</g>',
        f'<g {s.pop(46, 96)}>{_taqiqli(_xafa_yuz())}</g>']))
    return _mv_chiz(s, ona, bola, narsa_, (),
                    pufak(132, 50, 124, 50, dum=(-36, 48), ich=ich))


@sahna('q_maxsus_vaqt', 4)
def q_maxsus_vaqt_4():
    """5 daqiqa tugadi (mil boʻlak oxirida). Ona bolani orqasidan quchoqlab aytadi: «Sen bilan oʻynash juda yoqdi»
    (yurak + kubik). Bola kuladi, yuraklar uchadi. Yonida birga qurilgan minora."""
    s = Sahna(9)
    OX = 166
    ona = Ona(s, OX, k=1.0).qara(3, 5).kul(0, 99).gapir(8, 26, qadam=7, kalit=False)
    ona.bosh(6, {0: 0, 4: 6, 90: 6, 96: 0, 100: 0})
    bola = Kichkintoy(s, 16, 0, k=0.86, tashqi_k=1.0).qara(-2, 2).kul(0, 99).qis(40)
    bola.bosh(0, {0: 0, 30: 0, 36: -8, 80: -8, 86: 0, 100: 0})
    ona.qol('ch', (2, -44)).qol('ong', (28, -40))
    soat = _besh_daqiqa(s, a=0, b=0.01)
    gap = _gap(yurak(0, 0, 1.2), kubik(0, 12, 24, ANOR, 'uchburchak'), oraliq=30)
    yuraklar = (yurak(130, 120, 1.0, s.suz(30, 62, dy=-26, kalit=False)) + yurak(226, 112, 0.9, s.suz(46, 78, dy=-26, kalit=False))
                + yurak(214, 150, 0.8, s.suz(64, 94, dy=-24, kalit=False)))
    return s.svg(soya(OX, 56) + ona.chiz(quchoq=bola.chiz()) + _minora(74, (KUBIK, QUYOSH, ANOR)) + soya(74, 20)
                 + soat + pufak(102, 50, 70, 46, dum=(32, 46), ich=gap) + yuraklar)


# ---------------- j_dasturxon: Dasturxon yordamchisi ----------------

def _dasturxon(x, eni=170, boyi=30):
    """Xontaxta ustida dasturxon (yon tomondan): ust tekisligi YER - boyi da, old tomonida naqshli osilgan chet."""
    w = eni / 2
    top_y = YER - boyi
    oyoq = ''.join(f'<rect x="{x + z * (w - 14) - 4:.1f}" y="{top_y + 10}" width="8" height="{boyi - 10}" rx="3" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>' for z in (-1, 1))
    mato = (f'<path d="M{x - w} {top_y - 2} H{x + w} V{top_y + 14} Q{x + w - 6} {top_y + 18} {x + w - 12} {top_y + 14} '
            + ''.join(f'Q{x + w - 12 - 12 * i - 6} {top_y + 18} {x + w - 24 - 12 * i} {top_y + 14} ' for i in range(int((eni - 24) / 12)))
            + f'L{x - w} {top_y + 14} Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>')
    naqsh = ''.join(f'<path d="M{x - w + 10 + 16 * i} {top_y + 6} l4 -4 l4 4 l-4 4 Z" fill="{ANOR}"/>' for i in range(int((eni - 16) / 16)))
    return oyoq + mato + naqsh


def _non(x, y, r=17, style=''):
    """Oʻzbek noni (oldidan, yotgan holda): qirrasi qalin, oʻrtasi chekichli. (x, y) — markaz."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>'
            f'<ellipse rx="{r}" ry="{r * 0.46:.1f}" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<ellipse cy="-0.6" rx="{r * 0.56:.1f}" ry="{r * 0.22:.1f}" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.5"/>'
            + ''.join(f'<circle cx="{dx * r * 0.22:.1f}" cy="{dy * r * 0.1 - 0.6:.1f}" r="0.9" fill="{SIYOH}"/>' for dx, dy in ((-1, 0), (0, -1), (1, 0), (0, 1), (0, 0)))
            + '</g></g>')


def _salfetka(x, y, k=1.0, style=''):
    """Taxlangan salfetka (uchburchak). (x, y) — pastki oʻrta nuqta."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})"><g {style}>'
            f'<path d="M-11 0 L0 -15 L11 0 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M0 -15 L-3 0" stroke="{SIYOH}" stroke-width="1.4" opacity="0.6"/></g></g>')


def _piyola(x, y, olcham=26):
    """Piyola (belgi). (x, y) — pastki oʻrta nuqta."""
    return narsa('piyola', x, y - olcham * 0.36, olcham)


DX_STOL = YER - 30           # dasturxon ust tekisligi


@sahna('j_dasturxon', 1)
def j_dasturxon_1():
    """Ona dasturxon ortida: «non, piyola, salfetka» (pufakda uchala belgi), qoʻli bilan joyini koʻrsatadi.
    Bola nonni ikki qoʻllab koʻtarib keladi va dasturxonga qoʻyadi; ona quvonadi."""
    s = Sahna(10)
    TX = 190
    ona = Ona(s, 236, k=0.95).qara(-5, 4).kul(0, 99).gapir(2, 14, qadam=6, kalit=False).gapir(58, 66, qadam=6, kalit=False)
    BX, YUR = 40, 66
    bola = Kichkintoy(s, BX, k=1.0).qara(4, 3).kul(50, 99).qis(30)
    yur = _yur_yol(s, bola, [(8, 40, 0, YUR)], kalit=(YUR, 0))
    ush = (YUR + 2, -44)                       # ushlab kelish (nisbiy, bola tanasiga nisbatan)
    qoy = (YUR + 8, DX_STOL - YER - 4)
    bola.qol('ch', (qoy[0] - 12 - YUR, qoy[1] + 1), {0: (-12, -42), 42: (-12, -42), 50: (qoy[0] - 12 - YUR, qoy[1] + 1), 56: (qoy[0] - 12 - YUR, qoy[1] + 1), 62: 'dam', 100: 'dam'})
    bola.qol('ong', (qoy[0] + 12 - YUR, qoy[1] + 1), {0: (12, -42), 42: (12, -42), 50: (qoy[0] + 12 - YUR, qoy[1] + 1), 56: (qoy[0] + 12 - YUR, qoy[1] + 1), 62: 'dam', 100: 'dam'})
    non_yol = s.yur((BX + qoy[0], YER + qoy[1]), {0: (BX, YER - 44), 8: (BX, YER - 44), 40: (BX + YUR, YER - 44), 42: (BX + YUR, YER - 44),
                                                   50: (BX + qoy[0], YER + qoy[1]), 100: (BX + qoy[0], YER + qoy[1])})
    korsat = _yetkaz(ona, 'ch', ona.mahalliy(BX + YUR + 26, DX_STOL - 18))
    ona.qol('ch', korsat, {0: 'dam', 22: 'dam', 30: korsat, 46: korsat, 54: 'dam', 100: 'dam'})
    vazifa = _gap(_non(0, 3, 13), narsa('piyola', 0, -1, 26), _salfetka(0, 8, 1.0), oraliq=31)
    return s.svg(soya(236, 48) + ona.chiz() + _dasturxon(TX) + _piyola(214, DX_STOL) + _piyola(248, DX_STOL) + _salfetka(272, DX_STOL)
                 + f'<g {yur}>{soya(BX, 26)}{bola.chiz()}</g>' + f'<g {non_yol}>{_non(0, 0)}</g>'
                 + pufak(172, 48, 104, 46, dum=(40, 44), ich=vazifa, style=s.mayin((0, 20)))
                 + yurak(270, 110, 1.0, s.suz(58, 82, dy=-16, kalit=False)) + chaqna(s, [(BX + YUR + 8, DX_STOL - 34, 0.8)], 50, 66))


def _hafta(s, x0=62, y=28, qadam=34, ich_f=None, boshlash=6, oraliq=11):
    """Hafta qatori: yetti kun katakchasi, har biriga birin-ketin bir xil belgi tushadi (har kuni bitta vazifa)."""
    nat = ''
    for i in range(7):
        x = x0 + i * qadam
        a = boshlash + i * oraliq
        nat += f'<rect x="{x - 13}" y="{y - 13}" width="26" height="26" rx="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
        nat += f'<g transform="translate({x} {y})"><g {s.pop(a, 97)}>{ich_f()}</g></g>'
    return nat


@sahna('j_dasturxon', 2)
def j_dasturxon_2():
    """Har kuni bitta doimiy vazifa: bola dasturxon ortida yurib, har joyga salfetka qoʻyadi. Tepada hafta qatori:
    har kunga bir xil salfetka belgisi tushadi."""
    s = Sahna(11)
    TX = 172
    BX = 92
    bola = Kichkintoy(s, BX, k=1.0).qara(3, 4).kul(0, 99).qis(30, 70)
    joylar = [(10, 20), (46, 56), (82, 92)]            # qoʻyish vaqtlari
    toʻxtash = [0, 60, 120]
    yur = _yur_yol(s, bola, [(24, 40, 0, 60), (60, 76, 60, 120)], kalit=(120, 0))
    bola.qol('ch', (-10, -46))
    stopka = (-2, -48)                                   # chap qoʻldagi salfetkalar (bola koordinatasida)
    ong = {0: 'dam'}
    salfetkalar = ''
    for (a, b), dx in zip(joylar, toʻxtash):
        joy = (18, DX_STOL - YER)                      # bola koordinatasida (shu toʻxtashda)
        bosh = (stopka[0] + 8, stopka[1] + 8)
        ong[a - 4], ong[a], ong[b], ong[b + 4] = 'dam', (bosh[0] + 1, bosh[1] - 4), (joy[0] + 2, joy[1] - 3), 'dam'
        sx = BX + dx
        A, B = (sx + bosh[0], YER + bosh[1]), (sx + joy[0], YER + joy[1])
        salfetkalar += f'<g {s.korin((a, 99))}><g {s.yur(B, {0: A, a: A, b: B, 100: B})}>{_salfetka(0, 0)}</g></g>'
    ong[100] = 'dam'
    bola.qol('ong', 'dam', ong)
    stopka_svg = ''.join(_salfetka(stopka[0] + 2 * i, stopka[1] + 9 - 3 * i, 0.9) for i in range(2))
    return s.svg(f'<g {yur}>{soya(BX, 26)}{bola.chiz(quchoq=stopka_svg)}</g>' + _dasturxon(TX, eni=210) + salfetkalar
                 + _hafta(s, ich_f=lambda: _salfetka(0, 7, 0.85)))


@sahna('j_dasturxon', 3)
def j_dasturxon_3():
    """Oila oldida maqtash: dasturxon tayyor. Ona bolani koʻrsatib maqtaydi (dasturxon + yurak), ota qarsak chaladi,
    bola uyalib kuladi."""
    s = Sahna(9)
    TX = 168
    ona = Ona(s, 76, k=0.95).qara(5, 4).kul(0, 99).gapir(6, 26, qadam=7, kalit=False)
    bola = Kichkintoy(s, 178, k=1.0).qara(-1, 3).kul(20, 99).qis(12)
    bola.bosh(0, {0: 0, 22: 0, 28: 8, 70: 8, 76: 0, 100: 0})
    ota = Ota(s, 282, k=0.82).qara(-4, 2).kul(0, 99)
    chapak(ota, 30, 62, marta=4, y=-78, keng=26, kalit_birga=True)
    korsat = _yetkaz(ona, 'ong', ona.mahalliy(150, 186))
    ona.qol('ong', korsat, {0: 'dam', 4: korsat, 30: korsat, 36: 'dam', 100: 'dam'})
    stol = (_dasturxon(TX, eni=180) + _non(TX - 4, DX_STOL - 6) + _piyola(TX - 52, DX_STOL) + _piyola(TX + 46, DX_STOL)
            + _salfetka(TX - 76, DX_STOL) + _salfetka(TX + 72, DX_STOL))
    mini = (f'<g transform="translate(0 6) scale(0.62)"><path d="M-40 -2 H40 V8 H-40 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="4"/>'
            f'{_non(0, -8, 14)}{_piyola(-26, -2, 22)}{_piyola(26, -2, 22)}</g>')
    maqtov = _gap(mini, yurak(0, 0, 1.2), oraliq=48)
    return s.svg(soya(76, 48) + ona.chiz(qolsiz=('ong',)) + bola.chiz() + soya(282, 30) + ota.chiz() + stol + ona.qol_svg('ong')
                 + pufak(114, 48, 104, 48, dum=(-14, 46), ich=maqtov, style=s.mayin((2, 40)))
                 + chaqna(s, [(150, 132, 0.8), (210, 128, 0.7), (180, 108, 0.6)], 30, 70, kalit=True)
                 + yurak(232, 110, 1.0, s.suz(40, 70, dy=-18, kalit=False)) + yurak(124, 124, 0.9, s.suz(56, 86, dy=-18, kalit=False)))


# ---------------- a_ikkiqadam: Ikki bosqichli topshiriq ----------------

def _oyinchoq_quti(x, eni=52, boyi=34, rang=KUBIK):
    """Oʻyinchoq qutisi: (orqa, old) — orasiga tushgan narsa chiziladi. (x) — oʻrtasi, tagi YER da."""
    w = eni / 2
    orqa = f'<path d="M{x - w + 3} {YER - boyi - 6} H{x + w - 3} V{YER - boyi + 4} H{x - w + 3} Z" fill="{SIYOH}" opacity="0.85"/>'
    old = (f'<rect x="{x - w}" y="{YER - boyi}" width="{eni}" height="{boyi}" rx="5" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
           f'<path d="M{x - w + 8} {YER - boyi + 9} H{x + w - 8}" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>'
           + kubik(x - 9, YER - 6, 12, QUYOSH, '') + _qizil_top(x + 10, YER - 12, 6))
    return orqa, old


ESHIK_X, ESHIK_ENI, ESHIK_BOYI = 268, 48, 128


def _eshik(s, yopilish=None, ochiq=True):
    """Eshik (old tomondan): chap tomonda ilmoq. Ochiq holda tabaqa tor (ichkari qorongʻi koʻrinadi).
    yopilish: (a, b) — shu oraliqda yopiladi. ochiq: kalit holatda ochiqmi."""
    x, w, h = ESHIK_X, ESHIK_ENI, ESHIK_BOYI
    y = YER - h
    rom = (f'<rect x="{x - 5}" y="{y - 5}" width="{w + 10}" height="{h + 5}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SIYOH}" opacity="0.8"/>')
    if yopilish:
        a, b = yopilish
        k = {0: T('scaleX(0.32)'), a: T('scaleX(0.32)'), b: T('scaleX(1)'), 100: T('scaleX(1)')}
        st = s.harakat(T('scaleX(0.32)' if ochiq else 'scaleX(1)'), k, nuqta=(x, y))
    else:
        st = s.harakat(T('scaleX(0.32)' if ochiq else 'scaleX(1)'))
    tabaqa = (f'<g {st}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
              f'<rect x="{x + 8}" y="{y + 12}" width="{w - 16}" height="{h * 0.36:.1f}" rx="3" fill="none" stroke="{SIYOH}" stroke-width="2" opacity="0.5"/>'
              f'<rect x="{x + 8}" y="{y + h * 0.56:.1f}" width="{w - 16}" height="{h * 0.36:.1f}" rx="3" fill="none" stroke="{SIYOH}" stroke-width="2" opacity="0.5"/>'
              f'<circle cx="{x + w - 8}" cy="{y + h * 0.5:.1f}" r="3.4" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6"/></g>')
    return rom + tabaqa


def _mini_eshik(yopiq=True):
    """Pufak uchun eshik belgisi."""
    return (f'<rect x="-10" y="-14" width="20" height="28" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<circle cx="5" cy="1" r="2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.2"/>')


def _qutiga():
    """Pufak uchun «oʻyinchoqni qutiga»: ayiqcha, strelka, quti."""
    return (ayiq(-17, 15, 30) + _strelka('M-4 0 H5', (6, 0), 0).replace('stroke-width="3.2"', 'stroke-width="2.6"')
            + narsa('quti', 20, 1, 30))


@sahna('a_ikkiqadam', 1)
def a_ikkiqadam_1():
    """Ona ikki qadamli topshiriq beradi: «Oʻyinchoqni qutiga qoʻy va eshikni yop» (pufakda: ayiqcha→quti, eshik).
    Bola ayiqchani qutiga solib, eshik oldiga borib uni yopadi."""
    s = Sahna(12)
    OX, BX, QX = 50, 112, 196
    ona = Ona(s, OX, k=0.86).qara(5, 3).kul(0, 99).gapir(2, 18, qadam=6, kalit=False)
    bola = Kichkintoy(s, BX, k=1.0).qara(4, 3).kul(0, 99).qis(24, 60)
    d1, d2 = 54, 132                                    # birinchi va ikkinchi toʻxtash (nisbiy)
    yur = _yur_yol(s, bola, [(20, 34, 0, d1), (50, 68, d1, d2)], kalit=(d2, 0))
    # ayiqcha qoʻlda (bola koordinatasida), 36 da qutiga tashlanadi
    ayiq_q = f'<g {s.korin((0, 38), kalit=False)}>{ayiq(0, -26, 34)}</g>'
    bola.qol('ch', 'dam', {0: (-11, -42), 36: (-11, -42), 40: (-4, -46), 44: 'dam', 100: 'dam'})
    eshik_q = (ESHIK_X + 6 - BX - d2, -60)
    bola.qol('ong', 'dam', {0: (11, -42), 36: (11, -42), 40: (16, -46), 44: 'dam', 68: 'dam', 72: eshik_q, 80: (eshik_q[0] + 6, -60), 84: 'dam', 100: 'dam'})
    A = (BX + d1, YER - 26)
    tush = f'<g {s.korin((38, 100))}><g {s.yur((QX, YER - 22), {0: A, 38: A, 41: (QX - 4, YER - 62), 46: (QX, YER - 22), 100: (QX, YER - 22)})}>{ayiq(0, 0, 34)}</g></g>'
    orqa, old = _oyinchoq_quti(QX)
    gap = _gap(_qutiga(), _mini_eshik(), oraliq=56)
    return s.svg(_eshik(s, (72, 82)) + soya(OX, 42) + ona.chiz() + orqa + tush + old
                 + f'<g {yur}>{soya(BX, 26)}{bola.chiz(quchoq=ayiq_q)}</g>'
                 + pufak(110, 50, 120, 56, dum=(-46, 50), ich=gap, style=s.mayin((0, 30)))
                 + chaqna(s, [(QX, YER - 60, 0.7)], 46, 60) + chaqna(s, [(ESHIK_X + 24, YER - ESHIK_BOYI - 12, 0.8)], 82, 96))


@sahna('a_ikkiqadam', 2)
def a_ikkiqadam_2():
    """Bajardi: ayiqcha qutida, eshik yopiq. Bola onasiga qaytib keladi, ona qarsak chalib maqtaydi
    (yurak va uchqun), bola quvonib sakraydi."""
    s = Sahna(9)
    OX, BX, QX = 62, 200, 196
    ona = Ona(s, OX, k=0.9).qara(5, 3).kul(0, 99).gapir(44, 60, qadam=7, kalit=False)
    chapak(ona, 40, 70, marta=4, y=-80, keng=24, kalit_birga=True)
    bola = Kichkintoy(s, BX, k=1.0).qara(-4, 3).kul(0, 99).qis(20)
    yur = _yur_yol(s, bola, [(4, 32, 52, 0)], kalit=(0, 0))
    sakra = s.sakra(46, 62, 78, dy=-12, eni=6)
    orqa, old = _oyinchoq_quti(QX + 52)
    return s.svg(_eshik(s, ochiq=False) + soya(OX, 46) + ona.chiz() + orqa + ayiq(QX + 52, YER - 22, 34) + old
                 + f'<g {yur}>{soya(BX, 26)}<g {sakra}>{bola.chiz()}</g></g>'
                 + pufak(126, 50, 52, 46, dum=(-26, 46), ich=yurak(0, 0, 1.5),
                         style=s.mayin((40, 92)))
                 + chaqna(s, [(BX - 70, 128, 0.9), (BX - 26, 118, 0.7), (BX - 48, 96, 0.6)], 44, 86, kalit=True))


def _tort(s, x, y=YER, shamlar=3, yonish=None):
    """Tugʻilgan kun torti: shamlar soni yosh (raqamsiz). yonish: {sham_raqami: foiz} — shu paytda yonadi."""
    w = 28
    nat = (f'<rect x="{x - w}" y="{y - 30}" width="{2 * w}" height="30" rx="6" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
           f'<path d="M{x - w} {y - 22} Q{x - w + 7} {y - 15} {x - w + 14} {y - 22} Q{x - w + 21} {y - 15} {x} {y - 22} Q{x + 7} {y - 15} {x + 14} {y - 22} '
           f'Q{x + 21} {y - 15} {x + w} {y - 22}" fill="none" stroke="{OQ}" stroke-width="3.4" stroke-linecap="round"/>'
           f'<rect x="{x - w - 5}" y="{y - 4}" width="{2 * w + 10}" height="5" rx="2.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>')
    for i in range(shamlar):
        sx = x + (i - (shamlar - 1) / 2) * 14
        nat += f'<rect x="{sx - 2.6:.1f}" y="{y - 46}" width="5.2" height="16" rx="2" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8"/>'
        alanga = f'<path d="M{sx:.1f} {y - 58} Q{sx + 5:.1f} {y - 51} {sx:.1f} {y - 47} Q{sx - 5:.1f} {y - 51} {sx:.1f} {y - 58} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.5" stroke-linejoin="round"/>'
        if yonish and i in yonish:
            nat += f'<g transform="translate({sx:.1f} {y - 49})"><g {s.pop(yonish[i], 97)}><g transform="translate({-sx:.1f} {-(y - 49)})">{alanga}</g></g></g>'
        else:
            nat += alanga
    return nat


@sahna('a_ikkiqadam', 3)
def a_ikkiqadam_3():
    """3 yoshda uch qadamliga: tortda uchinchi sham yonadi va onaning pufagiga uchinchi topshiriq qoʻshiladi
    (ayiqcha→quti, eshik, poyabzal→juft). Bola tinglab, bosh irgʻaydi."""
    s = Sahna(9)
    OX, BX = 70, 222
    ona = Ona(s, OX, k=0.92).qara(5, 3).kul(0, 99).gapir(4, 20, qadam=7, kalit=False).gapir(46, 62, qadam=7, kalit=False)
    bola = Kichkintoy(s, BX, k=1.0).qara(-4, 2).kul(0, 99).qis(30, 76)
    bola.bosh(0, {0: 0, 64: 0, 68: 6, 72: -2, 76: 5, 80: 0, 100: 0})
    uch = f'<g {s.pop(44, 97)}>{narsa("poyabzal", 0, 0, 34)}</g>'
    gap = (f'<g transform="translate(-58 0)">{_qutiga()}</g>' + f'<g transform="translate(0 0)">{_mini_eshik()}</g>'
           + f'<g transform="translate(46 2)">{uch}</g>')
    return s.svg(soya(OX, 48) + ona.chiz() + soya(BX, 26) + bola.chiz() + _tort(s, 292, shamlar=3, yonish={2: 38})
                 + pufak(140, 50, 176, 56, dum=(-50, 50), ich=gap)
                 + chaqna(s, [(292 + 14, YER - 70, 0.8)], 38, 56) + chaqna(s, [(186, 34, 0.7)], 44, 60))


# ---------------- a_keyin: Keyin nima boʻladi? ----------------

def _hikoya_kitob(s, x, y, eni=100, varaq=None):
    """Hikoyali kitob (oldidan): chap betda dumalayotgan toʻp, oʻng betda mushuk unga qarab turibdi.
    varaq: (a, b) — shu oraliqda oʻng bet ag'dariladi; ostidagi yangi bet: mushuk toʻpni ushlab olgan."""
    h, b = eni / 2, eni * 0.62
    sw = KONTUR
    bet = lambda z, ich='': (f'<path d="M0 {-b + 6} Q{z * h * 0.5} {-b} {z * h} {-b + 2} V-3 Q{z * h * 0.5} -6 0 0 Z" fill="{OQ}" '
                             f'stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>{ich}')
    muqova = f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    tr = eni * 0.1
    chap = (top(-h * 0.42, -b * 0.36, tr)
            + ''.join(f'<path d="M{-h * 0.42 - tr - 4 - 7 * i:.1f} {-b * 0.36 - 5 + 5 * i:.1f} h-8" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" opacity="0.55"/>' for i in range(3)))
    mk = eni * 0.0042
    ong_eski = mushuk(s, h * 0.55, -8, mk, dum=False)
    ong_yangi = mushuk(s, h * 0.6, -8, mk, dum=False) + top(h * 0.3, -14, tr * 0.8) + f'<path d="M{h * 0.22:.1f} {-b + 16:.1f} l3 3 m0 -6 l-3 3" stroke="{SIYOH}" stroke-width="0"/>'
    nat = muqova + bet(-1, chap)
    if varaq:
        a, c = varaq
        m = (a + c) / 2
        flip = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), a: T('scaleX(1)'), c: T('scaleX(-1)'), 96: T('scaleX(-1)'), 99: T('scaleX(1)'), 100: T('scaleX(1)')},
                         nuqta=(0, 0), ease='ease-in-out')
        old_yuz = s.harakat(O(1), {0: O(1), m: O(1), m + 0.1: O(0), 99: O(0), 99.1: O(1), 100: O(1)}, ease='step-end')
        nat += bet(1, ong_yangi) + f'<g {flip}>{bet(1)}<g {old_yuz}>{ong_eski}</g><g {s.harakat(O(0), {0: O(0), m: O(0), m + 0.1: O(1), 99: O(1), 99.1: O(0), 100: O(0)}, ease="step-end")}>{narsa("gul", h * 0.5, -b * 0.5, eni * 0.3)}</g></g>'
    else:
        nat += bet(1, ong_eski)
    return f'<g transform="translate({n(float(x))} {n(float(y))})">{nat}<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{sw}"/></g>'


def _varaq_belgi():
    """«Keyingi bet»: ochiq kitob burchagi va egri strelka."""
    return (f'<path d="M-12 10 V-8 Q-6 -11 0 -8 V10 Q-6 7 -12 10 Z M0 -8 Q6 -11 12 -8 V10 Q6 7 0 10" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            + _strelka('M8 -2 Q2 -16 -8 -10', (-9, -10), 200).replace('stroke-width="3.2"', 'stroke-width="2.4"'))


@sahna('a_keyin', 1)
def a_keyin_1():
    """Ona bet ochishdan oldin toʻxtaydi: «Keyin nima boʻladi?» (varaq + soʻroq). Bola oʻylaydi va taxmin qiladi
    (mushuk toʻpni ushlaydi). Ona betni ochadi — rostdan ham mushuk toʻpni ushlagan, uchqun."""
    s = Sahna(10)
    EG = 12
    ona, bola = _dl(s, (EG, {0: 0, 3: EG, 84: EG, 90: 0, 100: 0}))
    ona.gapir(8, 22, qadam=7, kalit=False)
    bola.gapir(46, 58, qadam=6, kalit=False).kul(80, 99, kalit=False).qis(26, 66)
    h, b = DL_ENI / 2, DL_ENI * 0.62
    burchak = _yetkaz(ona, 'ong', _egik(ona, DL_KITOB + h - 8, YER - b + 8, EG))
    chap_tomon = _yetkaz(ona, 'ong', _egik(ona, DL_KITOB - h + 12, YER - b + 10, EG))
    ona.qol('ong', burchak, {0: 'dam', 3: 'dam', 8: burchak, 68: burchak, 79: chap_tomon, 84: chap_tomon, 90: 'dam', 100: 'dam'})
    sorov = _gap(_varaq_belgi(), _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=30)
    taxmin = _gap(_mushuk_belgi(0.46), top(0, 0, 10), oraliq=28)
    return s.svg(soya(DL_ONA, 52) + ona.chiz(qolsiz=('ong',)) + soya(DL_BOLA, 34) + bola.chiz()
                 + _hikoya_kitob(s, DL_KITOB, YER - 2, DL_ENI, varaq=(68, 79)) + ona.qol_svg('ong')
                 + pufak(132, 44, 70, 48, dum=(-26, 46), ich=sorov, style=s.mayin((6, 42)))
                 + kutish(s, DL_BOLA + 30, 136, 28, 44)
                 + pufak(254, 100, 66, 46, dum=(-22, 40), ich=taxmin, style=s.mayin((44, 70)))
                 + chaqna(s, [(DL_KITOB + 34, YER - 72, 0.8), (DL_KITOB + 12, YER - 80, 0.6)], 80, 96))


def _bet_belgi(ich=''):
    """Pufak uchun kitob beti (rasm) belgisi."""
    return f'<rect x="-13" y="-12" width="26" height="24" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>{ich}'


def _dumalash_belgi(k=1.0):
    """Dumalayotgan toʻp: toʻp va orqasida harakat chiziqlari."""
    return (f'<g transform="scale({k})">{top(4, 0, 10)}'
            + ''.join(f'<path d="M{-9 - 4 * i} {-5 + 5 * i} h-7" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" opacity="0.6"/>' for i in range(3))
            + '</g>')


@sahna('a_keyin', 2)
def a_keyin_2():
    """Ona rasmni koʻrsatib soʻraydi: «Bu yerda nima boʻlyapti?» (bet + soʻroq). Bola toʻpni koʻrsatib javob beradi:
    «toʻp dumalayapti» (harakat chiziqli toʻp)."""
    s = Sahna(9)
    EG = 14
    ona, bola = _dl(s, (EG, {0: 0, 3: EG, 40: EG, 46: 0, 100: 0}))
    ona.gapir(6, 22, qadam=7, kalit=False)
    bola.gapir(54, 68, qadam=6, kalit=False).kul(54, 96, kalit=False).qis(24, 44)
    h, b = DL_ENI / 2, DL_ENI * 0.62
    tx, ty = DL_KITOB - h * 0.42, YER - 2 - b * 0.36
    kor = _yetkaz(ona, 'ong', _egik(ona, tx + 2, ty - 16, EG))
    ona.qol('ong', kor, {0: 'dam', 3: 'dam', 8: kor, 38: kor, 44: 'dam', 100: 'dam'})
    bk = _yetkaz(bola, 'ch', bola.mahalliy(tx + 10, ty - 34))
    bola.qol('ch', 'dam', {0: 'dam', 48: 'dam', 54: bk, 86: bk, 92: 'dam', 100: 'dam'})
    sorov = _gap(_bet_belgi(top(0, 1, 7)), _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=32)
    return s.svg(soya(DL_ONA, 52) + ona.chiz(qolsiz=('ong',)) + soya(DL_BOLA, 34) + bola.chiz(qolsiz=('ch',))
                 + _hikoya_kitob(s, DL_KITOB, YER - 2, DL_ENI) + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + pufak(132, 44, 72, 48, dum=(-26, 46), ich=sorov, style=s.mayin((4, 44)))
                 + kutish(s, DL_BOLA + 30, 136, 34, 50)
                 + pufak(262, 100, 58, 46, dum=(-24, 40), ich=_dumalash_belgi(), style=s.mayin((52, 94), kalit=False)))


@sahna('a_keyin', 3)
def a_keyin_3():
    """Bola: «toʻp» (pufakda toʻp). Ona kengaytiradi: «Toʻp dumalayapti, mushuk quvyapti»
    (dumalayotgan toʻp + mushuk), ikkalasini ham koʻrsatadi."""
    s = Sahna(10)
    EG = 14
    ona, bola = _dl(s, (EG, {0: 0, 34: 0, 38: EG, 86: EG, 92: 0, 100: 0}))
    bola.gapir(3, 15, qadam=6, kalit=False).kul(20, 99).qis(50)
    ona.gapir(40, 62, qadam=6, kalit=False)
    h, b = DL_ENI / 2, DL_ENI * 0.62
    tx, ty = DL_KITOB - h * 0.42, YER - 2 - b * 0.36
    mx, my = DL_KITOB + h * 0.55, YER - 30
    bk = _yetkaz(bola, 'ch', bola.mahalliy(tx + 10, ty - 34))
    bola.qol('ch', 'dam', {0: bk, 24: bk, 30: 'dam', 100: 'dam'})
    kt, km = _yetkaz(ona, 'ong', _egik(ona, tx + 2, ty - 16, EG)), _yetkaz(ona, 'ong', _egik(ona, mx - 12, my - 22, EG))
    ona.qol('ong', km, {0: 'dam', 36: 'dam', 42: kt, 58: kt, 64: km, 82: km, 90: 'dam', 100: 'dam'})
    keng = _gap(_dumalash_belgi(0.9), _plyus(), _mushuk_belgi(0.46), oraliq=30)
    return s.svg(soya(DL_ONA, 52) + ona.chiz(qolsiz=('ong',)) + soya(DL_BOLA, 34) + bola.chiz(qolsiz=('ch',))
                 + _hikoya_kitob(s, DL_KITOB, YER - 2, DL_ENI) + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + pufak(262, 100, 50, 44, dum=(-24, 40), ich=top(0, 0, 11), style=s.mayin((2, 32)))
                 + pufak(132, 44, 104, 48, dum=(-26, 46), ich=keng, style=s.mayin((38, 94)))
                 + chaqna(s, [(118, 82, 0.8)], 26, 40))


# ---------------- a_sana: Sanaymiz ----------------

def _olma(x, y, r=12, style=''):
    """Olma: (x, y) — pastki oʻrta nuqta."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>'
            f'<path d="M0 {-r * 1.75:.1f} Q{r * 0.15:.1f} {-r * 2.15:.1f} {r * 0.5:.1f} {-r * 2.3:.1f}" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M{r * 0.1:.1f} {-r * 1.9:.1f} Q{r * 0.7:.1f} {-r * 2.45:.1f} {r * 1.05:.1f} {-r * 2.05:.1f} Q{r * 0.5:.1f} {-r * 1.6:.1f} {r * 0.1:.1f} {-r * 1.9:.1f} Z" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M0 {-r * 1.6:.1f} Q{-r * 0.45:.1f} {-r * 2.05:.1f} {-r:.1f} {-r * 1.55:.1f} Q{-r * 1.25:.1f} {-r * 1.05:.1f} {-r:.1f} {-r * 0.4:.1f} '
            f'Q{-r * 0.6:.1f} 0 0 {-r * 0.12:.1f} Q{r * 0.6:.1f} 0 {r:.1f} {-r * 0.4:.1f} Q{r * 1.25:.1f} {-r * 1.05:.1f} {r:.1f} {-r * 1.55:.1f} '
            f'Q{r * 0.45:.1f} {-r * 2.05:.1f} 0 {-r * 1.6:.1f} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="M{-r * 0.55:.1f} {-r * 1.25:.1f} Q{-r * 0.7:.1f} {-r * 0.9:.1f} {-r * 0.6:.1f} {-r * 0.6:.1f}" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.8"/></g></g>')


def _nuqtalar(s, vaqtlar, oraliq=16, r=5.5, rang=SIYOH, kalit=True):
    """Sanoq: nuqtalar yonma-yon, har biri oʻz vaqtida paydo boʻladi (raqam yozilmaydi)."""
    x0 = -oraliq * (len(vaqtlar) - 1) / 2
    return ''.join(f'<g transform="translate({x0 + i * oraliq:g} 0)"><g {s.pop(t, 96, kalit=kalit)}><circle r="{r}" fill="{rang}"/></g></g>'
                   for i, t in enumerate(vaqtlar))


ZN_X0, ZN_ENI, ZN_BOYI = 158, 34, 22      # zinapoya: birinchi pogʻona boshi, pogʻona eni va balandligi


def _zinapoya(soni=4):
    nat = ''
    for i in range(soni):
        x = ZN_X0 + i * ZN_ENI
        nat += f'<rect x="{x}" y="{YER - ZN_BOYI * (i + 1)}" width="{330 - x + 4}" height="{ZN_BOYI * (i + 1)}" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
    return nat


@sahna('a_sana', 1)
def a_sana_1():
    """Zinapoyada sanaymiz: bola pogʻonama-pogʻona chiqadi, har qadamda ikkalasi sanaydi — pufakda nuqta qoʻshiladi
    (bir, ikki, uch). Ona pastda turib qoʻllab-quvvatlaydi."""
    s = Sahna(10)
    ona = Ona(s, 74, k=0.86, holat='tik').qara(5, 1).kul(0, 99)
    BX = 128
    bola = Kichkintoy(s, BX, k=1.0).qara(4, 1).kul(0, 99).qis(30, 80)
    qadamlar = [(12, 24), (36, 48), (60, 72)]
    toʻxta = [ZN_X0 + (i + 0.5) * ZN_ENI - BX for i in range(3)]          # har pogʻona oʻrtasi (nisbiy)
    yur = _yur_yol(s, bola, [(a, b, toʻxta[i - 1] if i else 0, toʻxta[i]) for i, (a, b) in enumerate(qadamlar)],
                   kalit=(toʻxta[-1], 0), qadam_px=40)
    # vertikal: har qadam oxirida bir pogʻona yuqoriga
    v = {0: T('none')}
    for i, (a, b) in enumerate(qadamlar):
        v[a + (b - a) * 0.4] = T(f'translate(0px,{-ZN_BOYI * i}px)')
        v[b] = T(f'translate(0px,{-ZN_BOYI * (i + 1)}px)')
    v[92], v[97], v[100] = T(f'translate(0px,{-ZN_BOYI * 3}px)'), T(f'translate(0px,{-ZN_BOYI * 3}px)'), T('none')
    tik = s.harakat(T(f'translate(0px,{-ZN_BOYI * 3}px)'), v, ease='ease-in-out')
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 93: O(1), 97: O(0), 100: O(0)}, ease='linear')
    for a, b in qadamlar:
        bola.gapir(b, b + 6, qadam=6, kalit=False)
        ona.gapir(b, b + 6, qadam=6, kalit=False)
    sanoq = _nuqtalar(s, [b for a, b in qadamlar])
    return s.svg(_zinapoya() + soya(74, 40) + ona.chiz() + f'<g {yangila}><g {tik}><g {yur}>{bola.chiz()}</g></g></g>'
                 + pufak(118, 52, 70, 40, dum=(-24, 36), ich=sanoq)
                 + ''.join(chaqna(s, [(ZN_X0 + (i + 0.5) * ZN_ENI, YER - ZN_BOYI * (i + 1) - 8, 0.6)], b, b + 12) for i, (a, b) in enumerate(qadamlar)))


SN_OLMA = (156, 190, 224)


@sahna('a_sana', 2)
def a_sana_2():
    """Barmoq bilan koʻrsatib sanaymiz: ona stolchadagi olmalarni birma-bir koʻrsatadi, koʻrsatilgan olma sakraydi,
    pufakdagi sanoqqa nuqta qoʻshiladi. Bola ham birga sanaydi."""
    s = Sahna(10)
    OX, BOX = 70, 284
    ona = Ona(s, OX, k=1.0).qara(4, 3).kul(0, 99)
    bola = Kichkintoy(s, BOX, k=1.0).qara(-5, 3).kul(0, 99).qis(40)
    EG = 10
    ona.egil(EG, {0: 0, 3: EG, 84: EG, 90: 0, 100: 0})
    Y = BQ_STOL_Y
    davr = [(6, 26), (32, 52), (58, 78)]
    yol = {0: 'dam', 3: 'dam'}
    olmalar = ''
    for (a, b), x in zip(davr, SN_OLMA):
        v = _yetkaz(ona, 'ong', _egik(ona, x - 4, Y - 38, EG), 0.95)
        yol[a], yol[b - 4] = v, v
        ona.gapir(a + 4, a + 10, qadam=6, kalit=False)
        bola.gapir(a + 8, a + 14, qadam=6, kalit=False)
        olmalar += _olma(x, Y, 12, style=_sakrat(s, a + 5, a + 11))
    yol[86], yol[100] = 'dam', 'dam'
    ona.qol('ong', 'dam', yol)
    sanoq = _nuqtalar(s, [a + 5 for a, b in davr])
    return s.svg(soya(BQ_STOL_X, 66) + soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BOX, 26) + bola.chiz()
                 + _stol(BQ_STOL_X) + olmalar + ona.qol_svg('ong')
                 + pufak(150, 52, 70, 40, dum=(-30, 40), ich=sanoq))


@sahna('a_sana', 3)
def a_sana_3():
    """«Nechta?»: ona soʻraydi (olma + soʻroq). Bola olmalarga qarab oʻylaydi va javob beradi — pufagida uchta nuqta.
    Ona qarsak chalib maqtaydi."""
    s = Sahna(9)
    OX, BOX = 70, 284
    ona = Ona(s, OX, k=1.0).qara(4, 3).kul(0, 99).gapir(4, 18, qadam=7, kalit=False)
    chapak(ona, 62, 86, marta=3, y=-84, keng=24)
    bola = Kichkintoy(s, BOX, k=1.0).qara(-6, 5, yol={0: (-6, 5), 24: (-6, 5), 30: (-9, 6), 36: (-6, 6), 42: (-3, 6), 48: (-4, 2), 100: (-4, 2)})
    bola.gapir(50, 60, qadam=5, kalit=True).kul(62, 99)
    Y = BQ_STOL_Y
    olmalar = ''.join(_olma(x, Y, 12, style=_sakrat(s, t, t + 5)) for x, t in zip(SN_OLMA, (30, 36, 42)))
    sorov = _gap(_olma(0, 12, 10), _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=28)
    return s.svg(soya(BQ_STOL_X, 66) + soya(OX, 52) + ona.chiz() + soya(BOX, 26) + bola.chiz()
                 + _stol(BQ_STOL_X) + olmalar
                 + pufak(140, 50, 66, 48, dum=(-30, 46), ich=sorov, style=s.mayin((2, 40)))
                 + pufak(270, 104, 64, 40, dum=(4, 36), ich=_nuqtalar(s, (50, 50, 50)), style=s.mayin((48, 94)))
                 + chaqna(s, [(190, 160, 0.8), (240, 150, 0.6)], 62, 86))


# ---------------- t_plastilin: Plastilin va munchoq ----------------

PL_RANG = ANOR


def _ilon_belgi(rang=PL_RANG, k=1.0):
    """«Ilon»: toʻlqinli uzun plastilin, bir uchida koʻzlar."""
    return (f'<g transform="scale({k})"><path d="M-18 4 Q-11 -6 -4 2 Q3 10 10 1 Q14 -4 18 -2" fill="none" stroke="{SIYOH}" stroke-width="10.5" stroke-linecap="round"/>'
            f'<path d="M-18 4 Q-11 -6 -4 2 Q3 10 10 1 Q14 -4 18 -2" fill="none" stroke="{rang}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<circle cx="17" cy="-3.5" r="1.3" fill="{SIYOH}"/></g>')


def _kulcha_belgi(rang=PL_RANG, k=1.0):
    """«Kulcha»: yassi doira, ustida barmoq izlari."""
    return (f'<g transform="scale({k})"><ellipse rx="15" ry="11" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/>'
            + ''.join(f'<circle cx="{dx}" cy="{dy}" r="1.6" fill="{SIYOH}" opacity="0.5"/>' for dx, dy in ((-6, -3), (0, -5), (6, -3), (-3, 3), (4, 3)))
            + '</g>')


def _yumaloq_belgi(rang=PL_RANG, k=1.0):
    return (f'<g transform="scale({k})"><circle r="11" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M-5 -4 Q-3 -7 1 -7" fill="none" stroke="{OQ}" stroke-width="2.2" stroke-linecap="round" opacity="0.7"/></g>')


@sahna('t_plastilin', 1)
def t_plastilin_1():
    """Ona plastilindan yasaydi: kaftlar orasida yumaloq qiladi, choʻzib «ilon» qiladi, yana yumaloqlab bosib
    «kulcha» qiladi. Pufakda har birining belgisi; bola kuzatib nomlaydi."""
    s = Sahna(12)
    OX, BOX, PX = 80, 278, 156
    ona = Ona(s, OX, k=1.0).qara(5, 5).kul(0, 99)
    bola = Kichkintoy(s, BOX, k=1.0).qara(-6, 4).kul(0, 99).qis(30, 70)
    EG = 20
    ona.egil(EG, {0: 0, 3: EG, 90: EG, 96: 0, 100: 0})
    Y = BQ_STOL_Y
    e = lambda x, y: _yetkaz(ona, 'ong', _egik(ona, x, y, EG))
    ec = lambda x, y: _yetkaz(ona, 'ch', _egik(ona, x, y, EG))
    # 1) yumaloqlash: kaftlar ikki yonda aylanadi; 2) choʻzish: kaftlar ustida yoyiladi; 3) bosish: oʻng kaft bosadi
    ong = {0: 'dam', 3: 'dam', 6: e(PX + 13, Y - 14)}
    ch = {0: 'dam', 3: 'dam', 6: ec(PX - 13, Y - 14)}
    for i in range(3):
        t = 8 + i * 7
        ong[t], ong[t + 3.5] = e(PX + 12, Y - 18), e(PX + 14, Y - 10)
        ch[t], ch[t + 3.5] = ec(PX - 14, Y - 10), ec(PX - 12, Y - 18)
    ong[32], ch[32] = e(PX + 4, Y - 14), ec(PX - 4, Y - 14)
    ong[50], ch[50] = e(PX + 26, Y - 12), ec(PX - 26, Y - 12)
    ong[54], ch[54] = 'dam', 'dam'
    ong[66], ong[72], ong[76], ong[82], ong[88] = e(PX, Y - 26), e(PX, Y - 10), e(PX, Y - 10), e(PX, Y - 26), 'dam'
    ch[100], ong[100] = 'dam', 'dam'
    ona.qol('ong', e(PX, Y - 10), ong).qol('ch', 'dam', ch)
    for a in (8, 36, 70):
        ona.gapir(a + 14, a + 22, qadam=6, kalit=False)
        bola.gapir(a + 20, a + 26, qadam=6, kalit=False)
    shakl = s.harakat(T('scale(1.5,0.45)'), {0: T('scale(1.2,0.8) rotate(8deg)'), 6: T('scale(1.2,0.8) rotate(8deg)'), 28: T('scale(1,1)'),
                                             34: T('scale(1,1)'), 50: T('scale(2.3,0.5)'), 60: T('scale(2.3,0.5)'), 64: T('scale(1,1)'),
                                             72: T('scale(1.5,0.45)'), 96: T('scale(1.5,0.45)'), 100: T('scale(1.2,0.8) rotate(8deg)')},
                      nuqta=(PX, Y))
    koz = s.korin((50, 62), kalit=False)
    iz = s.korin((74, 97))
    plast = (f'<g {shakl}><circle cx="{PX}" cy="{Y - 14}" r="14" fill="{PL_RANG}" stroke="{SIYOH}" stroke-width="{KONTUR}"/></g>'
             f'<g {koz}><circle cx="{PX + 28}" cy="{Y - 8}" r="1.8" fill="{SIYOH}"/></g>'
             f'<g {iz}>' + ''.join(f'<circle cx="{PX + dx}" cy="{Y - 3.5}" r="1.4" fill="{SIYOH}" opacity="0.5"/>' for dx in (-12, -5, 2, 9)) + '</g>')
    belgilar = [(8, 32, _yumaloq_belgi(k=1.1)), (36, 64, _ilon_belgi(k=1.1)), (70, 96, _kulcha_belgi(k=1.1))]
    pufaklar = ''.join(pufak(132, 52, 58, 46, dum=(-22, 44), ich=ich, style=s.mayin((a, b), kalit=(i == 2))) for i, (a, b, ich) in enumerate(belgilar))
    return s.svg(soya(BQ_STOL_X, 66) + soya(OX, 52) + ona.chiz(qolsiz=('ch', 'ong')) + soya(BOX, 26) + bola.chiz()
                 + _stol(BQ_STOL_X) + plast + ona.qol_svg('ch') + ona.qol_svg('ong') + pufaklar)


def _munchoq(x, y, r=8, rang=QUYOSH):
    """Katta munchoq (oʻrtasida teshik). (x, y) — markaz."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rang}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r * 0.28:.1f}" ry="{r * 0.5:.1f}" fill="{SIYOH}" opacity="0.55"/>')


@sahna('t_plastilin', 2)
def t_plastilin_2():
    """Katta munchoqlarni yoʻgʻon ipga tizish: ona ipning bir uchini ushlab turadi, bola yangi munchoqni ip uchiga
    kiydirib, qolganlari yoniga suradi. Ona yonida kuzatadi (faqat katta munchoq)."""
    s = Sahna(9)
    OX, BOX = 92, 244
    ona = Ona(s, OX, k=1.0).qara(5, 4).kul(0, 99)
    bola = Chaqaloq(s, BOX, k=1.04, soch='kalta').qara(-5, 5).kul(60, 99).qis(30)
    A, B = (146, 194), (214, 206)                            # ipning ona tutgan uchi va boʻsh uchi (qattiq uch)
    ip_d = f'M{A[0]} {A[1]} Q{(A[0] + B[0]) / 2} {max(A[1], B[1]) + 12} {B[0]} {B[1]}'
    ip = (f'<path d="{ip_d}" fill="none" stroke="{SIYOH}" stroke-width="5.6" stroke-linecap="round"/>'
          f'<path d="{ip_d}" fill="none" stroke="{TANA}" stroke-width="3" stroke-linecap="round"/>'
          f'<path d="M{B[0] - 1} {B[1] - 0.3} L{B[0] + 7} {B[1] - 3}" stroke="{SIYOH}" stroke-width="4" stroke-linecap="round"/>')
    ona.qol('ong', _yetkaz(ona, 'ong', ona.mahalliy(A[0] - 6, A[1] + 1)))

    def egri(t):
        # ip boʻylab nuqta (kvadrat Bezye)
        cx, cy = (A[0] + B[0]) / 2, max(A[1], B[1]) + 12
        return ((1 - t) ** 2 * A[0] + 2 * (1 - t) * t * cx + t * t * B[0], (1 - t) ** 2 * A[1] + 2 * (1 - t) * t * cy + t * t * B[1])
    ranglar = [ANOR, KUBIK, MUHIT]
    tizilgan = ''.join(_munchoq(*egri(0.15 + 0.19 * i), 10, r) for i, r in enumerate(ranglar))
    yangi_joy = egri(0.72)
    boshla = (B[0] + 14, B[1] + 22)
    uch = (B[0] + 9, B[1] - 3)
    yol = {0: boshla, 14: boshla, 28: uch, 34: uch, 48: (yangi_joy[0], yangi_joy[1]), 100: yangi_joy}
    bq = lambda v: _yetkaz(bola, 'ch', bola.mahalliy(v[0] + 5, v[1] + 4))
    bola.qol('ch', bq(yangi_joy), {0: bq(boshla), 14: bq(boshla), 28: bq(uch), 34: bq(uch), 48: bq(yangi_joy), 56: bq(yangi_joy), 62: 'dam', 100: 'dam'})
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')
    munchoq = f'<g {yangila}><g {s.yur(yangi_joy, yol)}>{_munchoq(0, 0, 10, QUYOSH)}</g></g>'
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BOX, 34) + bola.chiz(qolsiz=('ch',)) + ip + tizilgan + munchoq
                 + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + _nigoh(ona, B[0] - 4, B[1] - 14, s.mayin((10, 60), kalit=False), qisqa=10)
                 + chaqna(s, [(yangi_joy[0] + 4, yangi_joy[1] - 22, 0.8)], 52, 70))


@sahna('t_plastilin', 3)
def t_plastilin_3():
    """Bola yasaganini koʻtarib koʻrsatadi va aytib beradi: «ilon!» (pufakda ilon). Ona tinglaydi, boshini
    egib quvonadi, soʻng soʻraydi — u yana nima qilsin?"""
    s = Sahna(9)
    OX, BX = 84, 214
    ona = Ona(s, OX, k=1.0).qara(5, 3).kul(0, 99).gapir(62, 76, qadam=6, kalit=False)
    ona.bosh(0, {0: 0, 22: 0, 28: 7, 56: 7, 62: 0, 100: 0})
    bola = Kichkintoy(s, BX, k=1.04).qara(-4, 2).kul(0, 99).gapir(14, 44, qadam=6, kalit=False).qis(56)
    bola.qol('ch', (-17, -48), {0: (-14, -40), 8: (-14, -40), 14: (-17, -48), 90: (-17, -48), 96: (-14, -40), 100: (-14, -40)})
    bola.qol('ong', (17, -48), {0: (14, -40), 8: (14, -40), 14: (17, -48), 90: (17, -48), 96: (14, -40), 100: (14, -40)})
    ilon = bola.kaftda('ch', f'<g transform="translate(17 -3)">{_ilon_belgi(k=1.25)}</g>', ichki=True)
    sorov = _gap(_ilon_belgi(k=0.9), _sorov_belgi(0, 0, 0.95, KUBIK), oraliq=30)
    return s.svg(soya(OX, 52) + ona.chiz() + soya(BX, 27) + bola.chiz(quchoq=ilon)
                 + pufak(262, 104, 60, 46, dum=(-28, 42), ich=_ilon_belgi(k=1.15), style=s.mayin((12, 56)))
                 + yurak(124, 110, 1.0, s.suz(30, 56, dy=-16, kalit=False))
                 + pufak(140, 50, 76, 46, dum=(-30, 46), ich=sorov, style=s.mayin((60, 92), kalit=False)))


# ---------------- q_nafas: Tinchlanish usullari ----------------

def _alanga(x, y, k=1.0, style=''):
    """Xayoliy sham alangasi (barmoq ustida, uzuq kontur): haqiqiy olov emas, «sham puflagandek» oʻyini."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})"><g {style}>'
            f'<path d="M0 -16 Q8 -6 6 1 Q4 6 0 6 Q-4 6 -6 1 Q-8 -6 0 -16 Z" fill="{QUYOSH}" fill-opacity="0.75" stroke="{SIYOH}" '
            f'stroke-width="1.8" stroke-dasharray="3 2.4" stroke-linejoin="round"/>'
            f'<path d="M0 -6 Q3 -1 0 3 Q-3 -1 0 -6 Z" fill="{ANOR}" opacity="0.7"/></g></g>')


def _puf(s, x1, y1, x2, y2, a, b, kalit=True):
    """Puflash: ogʻizdan chiqqan havo chiziqlari a..b oraligʻida oqadi (kalit: harakatsiz rasmda koʻrinadi)."""
    nat = ''
    for i, dy in enumerate((-7, 0, 7)):
        d = f'M{x1} {y1 + dy * 0.4:.1f} Q{(x1 + x2) / 2:.1f} {(y1 + y2) / 2 + dy - 4:.1f} {x2} {y2 + dy:.1f}'
        st = s.harakat('opacity:1;stroke-dashoffset:14' if kalit else 'opacity:0', {0: 'opacity:0;stroke-dashoffset:40', a + i * 2: 'opacity:0;stroke-dashoffset:40',
                                                           a + i * 2 + 4: 'opacity:1;stroke-dashoffset:28', b - 4: 'opacity:1;stroke-dashoffset:0',
                                                           b: 'opacity:0;stroke-dashoffset:-8', 100: 'opacity:0;stroke-dashoffset:-8'}, ease='linear')
        nat += f'<path d="{d}" fill="none" stroke="{AQL}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="12 10" {st}/>'
    return nat


def _nafas_ol(s, odam, a, b, kalit=False):
    """Chuqur nafas olish: a..b da yelkalar koʻtariladi (tana biroz choʻziladi), koʻzlar yumiladi."""
    odam.qatlam('koz_yumuq', (a, b), kalit=kalit)
    return s.harakat(T('none'), {0: T('none'), a: T('none'), b: T('scale(1.03,1.05)'), b + 4: T('scale(1.03,1.05)'), b + 18: T('none'), 100: T('none')},
                     nuqta=(0, 0))


def _sham_belgi():
    """Pufak uchun: sham va puflash chiziqlari («sham puflagandek»)."""
    return (f'<rect x="-14" y="-4" width="8" height="18" rx="2" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            + _alanga(-10, -6, 0.75)
            + ''.join(f'<path d="M{16} {-6 + 6 * i} q-5 -2 -10 0" fill="none" stroke="{AQL}" stroke-width="2.6" stroke-linecap="round"/>' for i in range(3)))


@sahna('q_nafas', 1)
def q_nafas_1():
    """Xotirjam paytda «chuqur nafas» oʻyini: ona barmogʻini sham qilib koʻtaradi (xayoliy alanga, uzuq kontur).
    Ikkalasi chuqur nafas oladi (koʻzlar yumuq, koʻkrak koʻtariladi, orqada nafas doirasi kattalashadi), soʻng bola
    sham puflagandek sekin puflaydi: doira kichrayadi, alanga egilib oʻchadi. Ona pufakda: sham va puflash."""
    s = Sahna(10)
    OX, BX = 88, 222
    ona = Ona(s, OX, k=1.0).qara(5, 3).kul(0, 6, 34, 99).gapir(0, 8, qadam=5, kalit=False)
    ona.qatlam('koz_yumuq', (8, 30), kalit=False)
    ona.qism('tana', s.harakat(T('none'), {0: T('none'), 8: T('none'), 28: T('scale(1.02,1.04)'), 32: T('scale(1.02,1.04)'), 44: T('none'), 100: T('none')},
                               nuqta=ona.BEL))
    bola = Kichkintoy(s, BX, k=1.04).qara(-5, 2).kul(62, 99, kalit=False)
    bola.qatlam('koz_yumuq', (8, 32), kalit=False)
    bola.qatlam('ogiz_o', (36, 60))
    bola.qism('tana', s.harakat(T('none'), {0: T('none'), 8: T('none'), 30: T('scale(1.04,1.06)'), 34: T('scale(1.04,1.06)'), 58: T('none'), 100: T('none')},
                                nuqta=(0, -30)))
    shamq = (166, 176)                                        # onaning koʻtarilgan kafti (sahnada)
    ona.qol('ong', _yetkaz(ona, 'ong', ona.mahalliy(*shamq)))
    kx, ky = ona.sahnaga(*ona._kaft['ong'][0])
    barmoq = (f'<rect x="{kx - 2.8:.1f}" y="{ky - 17:.1f}" width="5.6" height="13" rx="2.8" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>')
    alanga = s.harakat(T('rotate(-16deg)'), {0: T('none'), 38: T('none'), 42: T('rotate(-14deg)'), 47: T('rotate(-26deg) scale(0.75)'),
                                              53: T('rotate(-30deg) scale(0)'), 72: T('scale(0)'), 78: T('scale(1.15)'), 82: T('none'), 100: T('none')},
                       nuqta=(0, 5))
    # nafas doirasi: bola orqasida, nafas olganda kattalashadi, puflaganda kichrayadi
    dx, dy = BX, YER - 62
    doira = s.harakat(T('scale(0.75)'), {0: T('scale(0.45)'), 8: T('scale(0.45)'), 30: T('scale(1)'), 36: T('scale(1)'), 58: T('scale(0.45)'), 100: T('scale(0.45)')},
                      nuqta=(dx, dy))
    nafas = (f'<g {s.mayin((4, 62))}><g {doira}><circle cx="{dx}" cy="{dy}" r="52" fill="{AQL}" fill-opacity="0.3" stroke="{AQL}" '
             f'stroke-width="2.6" stroke-dasharray="7 5"/></g></g>')
    ogiz = bola.yuz_sahnada('ogiz')
    return s.svg(nafas + soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BX, 27) + bola.chiz() + ona.qol_svg('ong') + barmoq
                 + _alanga(kx, ky - 19, style=alanga)
                 + _puf(s, ogiz[0] - 15, ogiz[1], kx + 8, ky - 24, 38, 58)
                 + pufak(118, 50, 62, 46, dum=(-22, 46), ich=_sham_belgi(), style=s.mayin((0, 36)))
                 + yurak(150, 112, 1.0, s.suz(64, 92, dy=-16, kalit=False)))


def _tebran(a=0, b=100, burchak=4, davr=20):
    """Sekin chayqalish kadrlari (daraja): a..b oraligʻida chapga-oʻngga."""
    k = {0: 0, a: 0, 100: 0}
    t, z = a + davr / 2, 1
    while t < b - davr / 4:
        k[round(t, 1)] = burchak * z
        t += davr
        z = -z
    k[b] = 0
    return k


@sahna('q_nafas', 2)
def q_nafas_2():
    """Ona yumshoq oʻyinchoqni quchoqlab, koʻzini yumib sekin chayqaladi: tinchlanishni koʻrsatadi. Bola kuzatadi,
    soʻng oʻz ayiqchasini koʻkragiga bosib, xuddi shunday chayqaladi."""
    s = Sahna(11)
    OX, BX = 96, 232
    ona = Ona(s, OX, k=1.0).kul(0, 8, 92, 100, kalit=False).qatlam('koz_yumuq', (8, 92))
    ona.qism('tana', s.bur(0, _tebran(6, 94, 3.5, 22), nuqta=ona.BEL))
    ona.qol('ch', (-16, -60)).qol('ong', (16, -60))
    ona_ayiq = ayiq(0, -45, 56)
    bola = Kichkintoy(s, BX, k=1.06).qara(-4, 1).kul(0, 30, kalit=False).qatlam('koz_yumuq', (46, 92)).qis(18)
    bola.qism('tana', s.bur(0, _tebran(44, 94, 4, 22), nuqta=(0, -30)))
    quch_ch, quch_ong = (-10, -38), (10, -38)
    bola.qol('ch', quch_ch, {0: 'dam', 30: 'dam', 40: quch_ch, 96: quch_ch, 100: 'dam'})
    bola.qol('ong', quch_ong, {0: (20, -32), 30: (20, -32), 40: quch_ong, 96: quch_ong, 100: (20, -32)})
    b_ayiq = bola.kaftda('ong', ayiq(0, 12, 38), ichki=True, siljish=(-10, 0))
    return s.svg(soya(OX, 52) + ona.chiz(quchoq=ona_ayiq) + soya(BX, 27) + bola.chiz(quchoq=b_ayiq)
                 + _nigoh(bola, OX + 20, YER - 80, s.mayin((6, 30), kalit=False), qisqa=12)
                 + yurak(BX - 38, 150, 0.9, s.suz(62, 90, dy=-18, kalit=False))
                 + yurak(OX + 52, 128, 0.9, s.suz(30, 58, dy=-18, kalit=False)))


@sahna('q_nafas', 3)
def q_nafas_3():
    """Jahl chiqqanda: bola qovogʻini solib depsinadi, boshida «momaqaldiroq bulut». Ona yumshoq ovozda «sham»ni
    eslatadi (pufakda) va barmogʻini sham qilib koʻtaradi. Ikkalasi chuqur nafas olib puflaydi: alanga oʻchadi,
    bulut tarqaladi, bola kulib qoʻyadi."""
    s = Sahna(12)
    OX, BX = 88, 230
    ona = Ona(s, OX, k=1.0).qara(5, 3).kul(0, 8, 64, 100, kalit=False).gapir(10, 28, qadam=6, kalit=False)
    ona.qatlam('koz_yumuq', (36, 46), kalit=False).qatlam('ogiz_o', (48, 58), kalit=False)
    bola = Kichkintoy(s, BX, k=1.06).qara(-5, 2).kul(64, 100, kalit=False)
    bola.qatlam('qosh_xafa', (0, 34)).qatlam('ogiz_xafa', (0, 34))
    bola.qatlam('koz_yumuq', (36, 46), kalit=False).qatlam('ogiz_o', (48, 58), kalit=False)
    # depsinish (0–14), soʻng nafas: koʻkrak koʻtariladi (36–46), puflaganda tushadi (48–58)
    bola.qism('butun', s.sakra(2, 12, dy=-5, eni=3))
    bola.qism('tana', s.harakat(T('none'), {0: T('none'), 36: T('none'), 44: T('scale(1.04,1.06)'), 48: T('scale(1.04,1.06)'), 58: T('none'), 100: T('none')},
                                nuqta=(0, -30)))
    musht = (-14, -37)
    bola.qol('ch', musht, {0: musht, 32: musht, 38: 'dam', 100: 'dam'})
    bola.qol('ong', (-musht[0], musht[1]), {0: (-musht[0], musht[1]), 32: (-musht[0], musht[1]), 38: 'dam', 100: 'dam'})
    sham = _yetkaz(ona, 'ong', ona.mahalliy(162, 178))
    ona.qol('ong', 'dam', {0: 'dam', 26: 'dam', 34: sham, 62: sham, 70: 'dam', 100: 'dam'})
    alanga = s.harakat(T('scale(0)'), {0: T('scale(0)'), 30: T('scale(0)'), 35: T('none'), 48: T('none'), 51: T('rotate(-14deg)'),
                                       54: T('rotate(-24deg) scale(0.75)'), 58: T('scale(0)'), 100: T('scale(0)')}, nuqta=(0, 5))
    barmoq = (f'<g {s.mayin((28, 68), kalit=False)}><rect x="-2.8" y="-17" width="5.6" height="13" rx="2.8" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
              + _alanga(0, -19, style=alanga) + '</g>')
    kx, ky = ona.sahnaga(*sham)
    bulut_st = s.harakat(T('none'), {0: 'transform:none;opacity:1', 48: 'transform:none;opacity:1', 60: 'transform:scale(1.3) translateY(-8px);opacity:0',
                                     100: 'transform:scale(1.3) translateY(-8px);opacity:0'})
    tepa = bola.sahnaga(*bola.yuz_nuqta('tepa'))
    bulut = f'<g {s.sakra(4, 14, 24, dy=-3, eni=3)}>{narsa("bulut-jahl", tepa[0] + 6, tepa[1] - 30, 62, style=bulut_st, markaz=(40, 38))}</g>'
    bo = bola.yuz_sahnada('ogiz')
    oo = ona.yuz_sahnada('ogiz')
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BX, 27) + bola.chiz() + ona.qol_svg('ong') + ona.kaftda('ong', barmoq) + bulut
                 + pufak(132, 50, 62, 46, dum=(-30, 46), ich=_sham_belgi(), style=s.mayin((8, 40)))
                 + _puf(s, bo[0] - 15, bo[1], kx + 8, ky - 26, 48, 58, kalit=False)
                 + _puf(s, oo[0] + 14, oo[1] + 2, kx - 6, ky - 28, 48, 58, kalit=False)
                 + chaqna(s, [(tepa[0] - 4, tepa[1] - 30, 0.8), (tepa[0] + 26, tepa[1] - 16, 0.6)], 62, 84)
                 + yurak(162, 118, 1.0, s.suz(68, 94, dy=-16, kalit=False)))


# ---------------- j_oshxona: Oshxona yordamchisi ----------------

def _tomchilar(nuqtalar, k=1.0):
    """Suv tomchilari (yuvilgani bilinsin)."""
    return ''.join(f'<path d="M{x} {y - 3.4 * k:.1f} Q{x + 2.4 * k:.1f} {y:.1f} {x} {y + 1.6 * k:.1f} Q{x - 2.4 * k:.1f} {y:.1f} {x} {y - 3.4 * k:.1f} Z" '
                   f'fill="{AQL}" stroke="{SIYOH}" stroke-width="1"/>' for x, y in nuqtalar)


def _sabzi(k=1.0, hol=True):
    """Sabzi (yotgan, uchi oʻngda). (0, 0) — oʻrtasi."""
    return (f'<g transform="scale({k})">'
            f'<path d="M-12 -3 Q-14 -8 -19 -10 M-12 -2 Q-17 -3 -21 -1 M-12 -1 Q-15 3 -19 6" fill="none" stroke="{SIYOH}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-12 -3 Q-14 -8 -19 -10 M-12 -2 Q-17 -3 -21 -1 M-12 -1 Q-15 3 -19 6" fill="none" stroke="{UYCHA}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M-12 -6 Q-4 -7.5 14 0 Q-4 7.5 -12 6 Q-14.5 0 -12 -6 Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-4 -3.4 L-1 -2 M2 2.6 L5 1.4" stroke="{SIYOH}" stroke-width="1.4" stroke-linecap="round" opacity="0.5"/>'
            + (_tomchilar([(-3, -9), (6, -6)], 0.9) if hol else '') + '</g>')


def _pomidor(r=9.0, hol=True):
    """Pomidor. (0, 0) — markazi."""
    return (f'<circle r="{r}" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M0 {-r + 1} l-5 -2 l3 3.4 l-4 2 l5 -0.6 l1 3.6 l1 -3.6 l5 0.6 l-4 -2 l3 -3.4 Z" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="1.3" stroke-linejoin="round"/>'
            f'<path d="M{-r * 0.55:.1f} {-r * 0.1:.1f} Q{-r * 0.5:.1f} {-r * 0.5:.1f} {-r * 0.15:.1f} {-r * 0.6:.1f}" fill="none" stroke="{OQ}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>'
            + (_tomchilar([(r * 0.5, -r * 0.2)], 0.9) if hol else ''))


def _tarelka(x, y, eni=46):
    """Yassi likopcha (yon tomondan). (x, y) — ostining oʻrtasi."""
    w = eni / 2
    return (f'<path d="M{x - w} {y - 4} Q{x} {y + 3} {x + w} {y - 4} L{x + w - 6} {y} H{x - w + 6} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>')


def _kafgir(uzun=24, style=''):
    """Yogʻoch kafgir, tik ushlangan: (0, 0) — kaftdagi dastasi, choʻmichi pastda."""
    return (f'<g {style}><path d="M0 -6 V{uzun - 6}" stroke="{SIYOH}" stroke-width="6.4" stroke-linecap="round"/>'
            f'<path d="M0 -6 V{uzun - 6}" stroke="{TANA}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="{uzun}" rx="5.6" ry="8" fill="{TANA}" stroke="{SIYOH}" stroke-width="2.2"/></g>')


def _kafgir_yotgan(x, y, uzun=30):
    """Stol ustida yotgan kafgir. (x, y) — dastasining uchi, choʻmichi oʻngda."""
    return (f'<path d="M{x} {y} H{x + uzun - 10}" stroke="{SIYOH}" stroke-width="6.4" stroke-linecap="round"/>'
            f'<path d="M{x} {y} H{x + uzun - 10}" stroke="{TANA}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<ellipse cx="{x + uzun - 2}" cy="{y - 1}" rx="8" ry="4.4" fill="{TANA}" stroke="{SIYOH}" stroke-width="2.2"/>')


OSH_STOL = YER - 36


@sahna('j_oshxona', 1)
def j_oshxona_1():
    """Bolaga oddiy ish: likopchadagi yuvilgan sabzi va pomidorni bittalab idishga soladi, soʻng kafgir bilan
    aralashtiradi. Ona yonida kuzatadi va maqtaydi."""
    s = Sahna(12)
    OX, BX, SX, IX = 72, 222, 180, 222
    Y = OSH_STOL
    ona = Ona(s, OX, k=1.0).qara(5, 3).kul(0, 99).gapir(64, 78, qadam=6, kalit=False)
    bola = Kichkintoy(s, BX, k=1.04).qara(-3, 4).kul(0, 99).qis(30)
    m = lambda yon, v: _yetkaz(bola, yon, bola.mahalliy(*v))
    dam_ch, dam_ong = m('ch', (204, Y - 3)), m('ong', (242, Y - 3))
    sabzi_joy, pom_joy = (SX - 6, Y - 9), (SX + 10, Y - 12)
    ustida, ichida = (IX - 2, Y - 34), (IX - 2, Y - 24)
    ch = {0: dam_ch, 6: dam_ch, 12: m('ch', sabzi_joy), 16: m('ch', sabzi_joy), 24: m('ch', ustida), 28: m('ch', ichida), 31: m('ch', ustida),
          36: m('ch', pom_joy), 40: m('ch', pom_joy), 48: m('ch', ustida), 52: m('ch', ichida), 55: m('ch', ustida), 60: dam_ch, 100: dam_ch}
    bola.qol('ch', dam_ch, ch)
    kaf_joy = (250, Y - 3)
    aral = (IX + 2, Y - 31)
    ong = {0: dam_ong, 54: dam_ong, 58: m('ong', kaf_joy), 62: m('ong', aral)}
    for i, t in enumerate(range(64, 86, 4)):
        ong[t] = m('ong', (aral[0] + (-7 if i % 2 == 0 else 7), aral[1] + (1 if i % 2 == 0 else -1)))
    ong.update({88: m('ong', aral), 92: m('ong', kaf_joy), 96: dam_ong, 100: dam_ong})
    bola.qol('ong', m('ong', aral), ong)
    # sabzavotlar: kaft bilan yuradi, idishga tushadi; sikl boshida likopchada qayta paydo boʻladi
    yangila = s.harakat(O(1), {0: O(0), 3: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')
    sab_yol = {0: sabzi_joy, 12: sabzi_joy, 16: sabzi_joy, 24: (ustida[0], ustida[1] + 6), 28: (ichida[0] - 6, ichida[1] + 8), 100: (ichida[0] - 6, ichida[1] + 8)}
    pom_yol = {0: pom_joy, 36: pom_joy, 40: pom_joy, 48: (ustida[0], ustida[1] + 7), 52: (ichida[0] + 8, ichida[1] + 7), 100: (ichida[0] + 8, ichida[1] + 7)}
    silkin = s.sur((0, 0), {0: (0, 0), 62: (0, 0), 66: (-2, 0), 70: (2, -1), 74: (-2, 0), 78: (2, -1), 82: (-2, 0), 86: (0, 0), 100: (0, 0)})
    sabzavot = (f'<g {silkin}><g {yangila}><g {s.yur(sab_yol[100], sab_yol)}>{_sabzi()}</g></g>'
                f'<g {yangila}><g {s.yur(pom_yol[100], pom_yol)}>{_pomidor()}</g></g></g>')
    orqa, old = idish(IX, Y, 58, 22)
    qolda = s.korin((57, 93))
    yotgan = s.yashirin((57, 93))
    kafgir = bola.kaftda('ong', _kafgir(24, style=qolda))
    return s.svg(soya(OX, 52) + ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + kursi(196, YER, 156, YER - Y, TANA)
                 + _tarelka(SX, Y) + f'<g {yotgan}>{_kafgir_yotgan(kaf_joy[0] - 4, Y - 3)}</g>'
                 + orqa + sabzavot + kafgir + old + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + _nigoh(ona, SX + 4, Y - 20, s.mayin((6, 56), kalit=False), qisqa=12)
                 + yurak(130, 116, 1.0, s.suz(74, 96, dy=-16, kalit=False)))


def _suv_idish(x, y, eni=52, boyi=20):
    """Suvli idish: (orqa, old). Suv yuzasi ogʻzidan sal pastda."""
    orqa, old = idish(x, y, eni, boyi, rang=AQL)
    w = eni / 2
    suv = f'<ellipse cx="{x}" cy="{y - boyi + 3}" rx="{w - 5}" ry="5" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.4"/>'
    return orqa + suv, old


def _yuv_belgi():
    """Pufak uchun: sabzi va tomchilar («yuvyapmiz»)."""
    return f'<g transform="translate(-4 2)">{_sabzi(1.05, hol=False)}</g>' + _tomchilar([(-14, -12), (-4, -14), (8, -11), (16, -4)], 1.3)


def _likopchaga_belgi():
    """Pufak uchun: sabzi → likopcha."""
    lik = (f'<path d="M-11 2 Q0 9 11 2 L8 7 H-8 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
           f'<ellipse cx="0" cy="1" rx="15" ry="5" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
           f'<ellipse cx="0" cy="1" rx="8" ry="2.4" fill="none" stroke="{SIYOH}" stroke-width="1.2" opacity="0.4"/>')
    return _gap(_sabzi(0.85, hol=False), _strelka('M-7 0 H5', (7, 0), 0), lik, oraliq=28)


@sahna('j_oshxona', 2)
def j_oshxona_2():
    """Ona ish qilar ekan, aytib boradi: sabzini suvga botirib yuvadi («yuvyapmiz»), soʻng likopchaga qoʻyadi
    («likopchaga qoʻyamiz»). Pufakda har gapning belgisi. Bola qarab turadi, boshini egib takrorlaydi."""
    s = Sahna(12)
    OX, BX, WX, LX = 82, 250, 142, 190
    Y = OSH_STOL
    EG = 16
    ona = Ona(s, OX, k=1.0).qara(5, 4).kul(0, 99).gapir(8, 32, qadam=6, kalit=False).gapir(48, 72, qadam=6, kalit=False)
    ona.egil(EG, {0: 0, 4: EG, 90: EG, 96: 0, 100: 0})
    e = lambda x, y: _yetkaz(ona, 'ong', _egik(ona, x, y, EG))
    tepa, past = (WX - 2, Y - 34), (WX - 2, Y - 16)
    ong = {0: 'dam', 4: e(*tepa)}
    for t in (10, 18, 26):
        ong[t], ong[t + 4] = e(*past), e(*tepa)
    ong.update({40: e(*tepa), 50: e(LX - 4, Y - 22), 56: e(LX - 4, Y - 12), 60: e(LX - 4, Y - 12), 66: e(LX - 10, Y - 30), 74: 'dam', 100: 'dam'})
    ona.qol('ong', e(*past), ong)
    # sabzi kaftda (0–58), soʻng likopchada qoladi; sikl boshida yana qoʻlda paydo boʻladi
    kalit, yol = ona._kaft['ong']
    sab = lambda v: (ona.sahnaga(*v)[0] + 5, ona.sahnaga(*v)[1] + 5)
    sab_yol = {p: sab(v) for p, v in yol.items() if p <= 56}
    sab_yol.update({60: (LX + 2, Y - 8), 100: (LX + 2, Y - 8)})
    sab_yol[0] = sab(ona.kaft_dam('ong'))
    yangila = s.harakat(O(1), {0: O(0), 4: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')
    sabzi = f'<g {yangila}><g {s.yur(sab(kalit), sab_yol)}>{_sabzi()}</g></g>'
    sachrash = ''.join(f'<g {s.pop(t, t + 7, kalit=(t == 18))}>' + _tomchilar([(WX - 16, Y - 30), (WX + 14, Y - 32), (WX - 4, Y - 36)], 1.2) + '</g>'
                       for t in (10, 18, 26))
    orqa, old = _suv_idish(WX, Y)
    bola = Kichkintoy(s, BX, k=1.0).qara(-6, 4).kul(0, 99).gapir(34, 40, qadam=6, kalit=False).gapir(76, 82, qadam=6, kalit=False).qis(44)
    bola.bosh(0, {0: 0, 30: 0, 34: -7, 42: -7, 46: 0, 72: 0, 76: -7, 84: -7, 88: 0, 100: 0})
    return s.svg(soya(OX, 52) + ona.chiz(qolsiz=('ong',)) + soya(BX, 26) + bola.chiz() + kursi(184, YER, 150, YER - Y, TANA)
                 + _tarelka(LX, Y) + orqa + sabzi + old + sachrash + ona.qol_svg('ong')
                 + pufak(140, 50, 66, 46, dum=(-24, 46), ich=_yuv_belgi(), style=s.mayin((6, 40)))
                 + pufak(144, 50, 98, 46, dum=(-28, 46), ich=_likopchaga_belgi(), style=s.mayin((46, 80), kalit=False)))


OSH_PEC_X, OSH_PEC_Y = 232, YER - 98                       # oshxona javoni: chap cheti va ust tomoni


def _oshxona_javon():
    """Kattalar balandligidagi oshxona javoni (shkaf), ustida isitgich; devorda yuqori tokcha."""
    x, y = OSH_PEC_X, OSH_PEC_Y
    w = ENI - x + 4
    shkaf = (f'<rect x="{x}" y="{y}" width="{w}" height="{YER - y}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
             f'<path d="M{x + w / 2:.1f} {y + 14} V{YER - 6}" stroke="{SIYOH}" stroke-width="2"/>'
             + ''.join(f'<rect x="{cx - 2.5:.1f}" y="{y + 40}" width="5" height="16" rx="2.5" fill="{KULRANG}"/>' for cx in (x + w / 2 - 10, x + w / 2 + 10))
             + f'<rect x="{x - 4}" y="{y - 2}" width="{w + 4}" height="10" rx="3" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>')
    pec = (f'<rect x="{OSH_QOZON_X - 30}" y="{y - 8}" width="60" height="8" rx="2" fill="{SIYOH}"/>'
           f'<ellipse cx="{OSH_QOZON_X}" cy="{y - 8}" rx="22" ry="3" fill="{ANOR}" opacity="0.85"/>')
    tokcha = (f'<rect x="{OSH_TOKCHA[0] - 30}" y="{OSH_TOKCHA[1]}" width="60" height="7" rx="2" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
              + ''.join(f'<path d="M{cx} {OSH_TOKCHA[1] + 7} l0 9 l8 -9" fill="none" stroke="{SIYOH}" stroke-width="2.4" stroke-linejoin="round"/>'
                        for cx in (OSH_TOKCHA[0] - 22, OSH_TOKCHA[0] + 14)))
    return shkaf + pec + tokcha


OSH_QOZON_X = 296
OSH_TOKCHA = (246, 98)


def _qozon(s, x, y):
    """Bugʻ chiqib turgan qozon (issiq). (x, y) — ostining oʻrtasi."""
    tana = (''.join(f'<path d="M{z * 24} -24 h{z * 7} v6 h{-z * 7}" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>' for z in (-1, 1))
            + f'<path d="M-24 -28 L-22 -3 Q-21 0 -17 0 H17 Q21 0 22 -3 L24 -28 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            + f'<path d="M-27 -28 Q0 -38 27 -28 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            + f'<rect x="-5" y="-39" width="10" height="6" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/>')
    bug = ''
    for i, dx in enumerate((-12, 0, 12)):
        k = {0: 'opacity:0;transform:translateY(0px)', 100: 'opacity:0;transform:translateY(-14px)'}
        for t0 in (i * 11, 33 + i * 11, 66 + i * 11):
            k[t0], k[t0 + 12], k[t0 + 30] = 'opacity:0;transform:translateY(0px)', 'opacity:0.9;transform:translateY(-6px)', 'opacity:0;transform:translateY(-16px)'
        st = s.harakat('opacity:0.8;transform:translateY(-5px)', {p: v for p, v in sorted(k.items()) if p <= 100}, ease='linear')
        bug += f'<path d="M{dx} -44 q-5 -6 0 -12 q5 -6 0 -12" fill="none" stroke="{KULRANG}" stroke-width="2.6" stroke-linecap="round" {st}/>'
    return f'<g transform="translate({x} {y})">{bug}{tana}</g>'


def _pichoq(burchak=0):
    """Oshxona pichogʻi. (0, 0) — dastasining oʻrtasi (kaftda), tigʻi oʻngda."""
    return (f'<g transform="rotate({burchak})"><path d="M7 -3.5 H30 Q38 -3 42 2 Q34 4 7 4 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<rect x="-9" y="-4" width="17" height="8" rx="3" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="2"/></g>')


@sahna('j_oshxona', 3)
def j_oshxona_3():
    """Issiq va oʻtkir narsalar uzoqda: bola oʻz past stolchasida idishini aralashtiradi. Ona javon chetidagi
    pichoqni olib, baland tokchaga qoʻyadi; qaynayotgan qozon va pichoq ustida taqiq belgisi. Ona bolaga qarab kuladi."""
    s = Sahna(12)
    OX, BX, IX = 186, 64, 74
    Y = OSH_STOL
    ona = Ona(s, OX, k=1.0, holat='tik').kul(0, 99)
    ona.qara(6, 0, yol={0: (6, 0), 40: (6, 0), 46: (-6, 3), 86: (-6, 3), 92: (6, 0), 100: (6, 0)})
    chet, tok = (246, OSH_PEC_Y - 2), (OSH_TOKCHA[0] - 8, OSH_TOKCHA[1] - 4)
    m = lambda v: _yetkaz(ona, 'ong', ona.mahalliy(*v))
    ona.qol('ong', m(tok), {0: 'dam', 8: 'dam', 14: m(chet), 18: m(chet), 28: m(tok), 34: m(tok), 40: 'dam', 100: 'dam'})
    kalit, yol = ona._kaft['ong']
    pq = lambda v: ona.sahnaga(*v)
    p_yol = {p: pq(v) for p, v in yol.items() if 14 <= p <= 34}
    p_yol.update({0: pq(yol[14]), 100: pq(yol[34])})
    yangila = s.harakat(O(1), {0: O(0), 4: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')
    pichoq = (f'<g {yangila}><g {s.yur(pq(kalit), p_yol)}>{_pichoq(-6)}'
              f'{taqiq(14, -22, 12, style=s.pop(4, 97))}</g></g>')
    # bola: oʻz stolchasida aralashtiradi
    bola = Kichkintoy(s, BX, k=1.04).qara(3, 4).kul(0, 99).qis(20, 70)
    b = lambda yon, v: _yetkaz(bola, yon, bola.mahalliy(*v))
    aral = (IX + 2, Y - 25)
    ong = {0: b('ong', aral)}
    for i, t in enumerate(range(4, 100, 6)):
        ong[t] = b('ong', (aral[0] + (-7 if i % 2 == 0 else 7), aral[1] + (1 if i % 2 == 0 else -1)))
    ong[100] = b('ong', aral)
    bola.qol('ong', b('ong', aral), ong).qol('ch', b('ch', (IX - 26, Y - 4)))
    orqa, old = idish(IX, Y, 54, 22)
    kafgir = bola.kaftda('ong', _kafgir(20))
    ichida = f'<g transform="translate({IX - 6} {Y - 14})">{_sabzi(0.8, hol=False)}</g><g transform="translate({IX + 9} {Y - 14})">{_pomidor(7, hol=False)}</g>'
    return s.svg(_oshxona_javon() + _qozon(s, OSH_QOZON_X, OSH_PEC_Y - 8) + taqiq(OSH_QOZON_X + 4, OSH_PEC_Y - 96, 13, style=s.pop(4, 97))
                 + soya(OX, 40) + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + kursi(IX, YER, 92, YER - Y, TANA)
                 + orqa + ichida + kafgir + old + bola.qol_svg('ong') + pichoq + ona.qol_svg('ong')
                 + yurak(130, 120, 1.0, s.suz(54, 82, dy=-16, kalit=False)))
