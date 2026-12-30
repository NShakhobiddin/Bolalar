"""11-guruh: tadqiqotdan qoʻshilgan 6–9 oylik oʻyinlar: t_qoldan, t_romol, a_qozon, a_oilakitob,
t_patnis, j_video. Bu yoshda bola suyanib yoki oʻzi oʻtiradi; qoʻllari bilan ushlaydi, uradi, tortadi."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..yuzcha import buvi_yuz, ona_yuz, ota_yuz
from ..joylashuv import *
from .y00_03 import _kafti
from .y03_06 import _qoshiq, _kosa, _teshik, CT_TESHIK, _halqa_suv, _sachrash, _tomchilar


def _burama(v, g):
    """Vektorni g darajaga (soat mili boʻyicha) buradi."""
    r = math.radians(g)
    return v[0] * math.cos(r) - v[1] * math.sin(r), v[0] * math.sin(r) + v[1] * math.cos(r)


def _qolda(markaz, burchak, ich, uzoq=22):
    """Ona kafti qayerda boʻlsin (x, y, burchak), toki narsa markazi `markaz` ga tushsin; va kaft
    koordinatasidagi narsa. Narsa barmoqlar uchida, bilakdan uzoqlashadigan tomonda."""
    dx, dy = _burama((0, -uzoq), burchak)
    return (markaz[0] - dx, markaz[1] - dy, burchak), f'<g transform="translate(0 {-uzoq}) rotate({-burchak})">{ich}</g>'


def _romolcha(rang=QUYOSH, k=1.0, burchak=0):
    """Kalta paxta roʻmolcha (yumshoq kvadrat, chetida chok, oʻrtasida gul nuqtalar). Markazi (0, 0)."""
    sw = KONTUR / k
    return (f'<g transform="rotate({burchak}) scale({k})">'
            f'<path d="M-15 -13 Q0 -17 15 -13 Q18 0 15 13 Q0 17 -15 13 Q-18 0 -15 -13 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-11 -9.5 Q0 -12.5 11 -9.5 Q13.5 0 11 9.5 Q0 12.5 -11 9.5 Q-13.5 0 -11 -9.5 Z" fill="none" stroke="{OQ}" stroke-width="1.6" stroke-dasharray="3 3"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{OQ}"/>' for x, y in ((-5, -4), (5, -4), (0, 4)))
            + '</g>')


def _strelka(s, a, b, egri=-18, style=''):
    """Nuqtali yoy-strelka a dan b ga (sahnada): qoʻldan qoʻlga oʻtishni koʻrsatadi."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + egri
    ux, uy = b[0] - mx, b[1] - my
    d = math.hypot(ux, uy) or 1
    ux, uy = ux / d, uy / d
    px, py = -uy, ux
    uch = f'M{b[0] - ux * 9 + px * 5:.1f} {b[1] - uy * 9 + py * 5:.1f} L{b[0]:.1f} {b[1]:.1f} L{b[0] - ux * 9 - px * 5:.1f} {b[1] - uy * 9 - py * 5:.1f}'
    return (f'<g {style}><path d="M{a[0]:.1f} {a[1]:.1f} Q{mx:.1f} {my:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{QUYOSH}" stroke-width="3.4" '
            f'stroke-linecap="round" stroke-dasharray="1 7"/><path d="{uch}" fill="none" stroke="{QUYOSH}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></g>')


# ---------------- t_qoldan: Qoʻldan qoʻlga ----------------

QD_HALQA = dict(k=0.78, rang=YURAKCHA)
QD_GILAM = AQL_FON
QD_SIL = (4, -8)                  # chaqaloq kaftidan halqa markazigacha (bola koordinatasida)
QD_SIL_CH = (-4, -8)


def _halqa(burchak=0):
    return halqa(0, 0, burchak=burchak, **QD_HALQA)


@sahna('t_qoldan', 1)
def t_qoldan_1():
    """Yaqindan: chalqancha yotgan chaqaloqning oʻng qoʻliga ona halqani uzatadi; chaqaloq ushlab oladi,
    koʻkragi oldiga keltirib qaraydi va jilmayadi."""
    s = Sahna(6.4)
    bola, fon = yaqin(s, rang=QD_GILAM)
    R, M = (30, -50), (8, -60)
    d = bola.kaft_dam('ong')
    bola.qol('ong', M, {0: d, 18: d, 26: R, 32: R, 44: M, 92: M, 100: d})
    bola.qol('ch', (-24, -40), {0: bola.kaft_dam('ch'), 40: bola.kaft_dam('ch'), 50: (-24, -40), 100: (-24, -40)})
    bola.qara(2.5, 1, {0: (1, 2), 14: (1, 2), 22: (4, 1), 34: (4, 1), 46: (1, 3), 100: (1, 3)})
    bola.qatlam('qosh_baland', (20, 34), kalit=False).kul(50, 92).qis(10, 70)
    # halqa: avval ona kaftida, 32 dan chaqaloq kaftida
    C = bola.sahnaga(R[0] + QD_SIL[0], R[1] + QD_SIL[1])
    tut, ich = _qolda(C, -38, _halqa())
    chet = (tut[0] + 120, tut[1] + 150, -38)
    qol = _kafti(s, chet, {0: chet, 8: chet, 24: tut, 32: tut, 46: chet, 100: chet}, ich)
    ona_halqa = f'<g {s.korin((0, 32), kalit=False)}>{qol}</g>'
    bola_halqa = f'<g {s.harakat(O(1), {0: O(0), 32: O(0), 32.01: O(1), 90: O(1), 98: O(0), 100: O(0)}, ease="linear")}>{bola.kaftda("ong", _halqa(), siljish=QD_SIL)}</g>'
    # ona qoʻli halqasiz chiqib ketadi
    qol_bosh = _kafti(s, chet, {0: chet, 32: tut, 46: chet, 100: chet}, '')
    ona_qol2 = f'<g {s.korin((32.01, 100), kalit=False)}>{qol_bosh}</g>'
    return s.svg(fon + bola.chiz(qolsiz=('ong',)) + bola_halqa + bola.qol_svg('ong') + ona_halqa + ona_qol2
                 + chaqna(s, [(222, 86, 0.8), (110, 96, 0.6)], 52, 80, kalit=True))


def _yoq(s, a, b, ich, kalit=True, otish=4):
    """a..b da koʻrinadigan narsa (chetlarida asta paydo boʻladi / yoʻqoladi)."""
    k = {0: O(0), 100: O(0)}
    if a > 0:
        k[a - otish] = O(0)
    k[a] = O(1)
    k[b] = O(1)
    if b < 100:
        k[b + otish] = O(0)
    else:
        k[0] = O(1)
    return f'<g {s.harakat(O(1 if kalit else 0), k, ease="linear")}>{ich}</g>'


@sahna('t_qoldan', 2)
def t_qoldan_2():
    """Yaqindan: halqa chaqaloqning oʻng qoʻlida. Ona roʻmolchani oʻsha qoʻlga uzatadi — chaqaloq qoʻllarini
    oʻrtada birlashtirib, halqani chap qoʻliga oʻtkazadi va oʻng qoʻli bilan roʻmolchani oladi."""
    s = Sahna(8)
    bola, fon = yaqin(s, rang=QD_GILAM)
    boshi, R = (26, -44), (32, -52)
    ort_o, ort_ch, chap = (6, -58), (-6, -58), (-30, -42)
    qol_o = {0: boshi, 22: boshi, 32: ort_o, 36: ort_o, 44: R, 52: R, 62: (28, -42), 90: (28, -42), 100: boshi}
    qol_ch = {0: bola.kaft_dam('ch'), 22: bola.kaft_dam('ch'), 32: ort_ch, 36: ort_ch, 46: chap, 90: chap, 100: bola.kaft_dam('ch')}
    bola.qol('ong', (28, -42), qol_o).qol('ch', chap, qol_ch)
    bola.qara(1.5, 2, {0: (4, 1), 10: (4, 1), 24: (0, 3), 40: (0, 3), 46: (4, 1), 60: (4, 1), 68: (-3, 2), 80: (-3, 2), 88: (1.5, 2), 100: (4, 1)})
    bola.kul(62, 90).qis(16, 76)
    # roʻmolcha: ona kaftida, 52 dan chaqaloqda
    C = bola.sahnaga(R[0] + 6, R[1] - 8)
    tut, ich = _qolda(C, -38, _romolcha(AQL, 0.9), uzoq=24)
    chet = (tut[0] + 120, tut[1] + 150, -38)
    ona = f'<g {s.korin((0, 52), kalit=False)}>{_kafti(s, chet, {0: chet, 6: chet, 22: tut, 52: tut, 64: chet, 100: chet}, ich)}</g>'
    ona_bosh = f'<g {s.korin((52.01, 100), kalit=False)}>{_kafti(s, chet, {0: chet, 52: tut, 64: chet, 100: chet}, "")}</g>'
    rom = _yoq(s, 52, 90, bola.kaftda('ong', _romolcha(AQL, 0.9), siljish=(9, -5)))
    h_o = bola.kaftda('ong', _halqa(), siljish=QD_SIL)
    h_ch = bola.kaftda('ch', _halqa(), siljish=(-9, -5))
    halqa_o = f'<g {s.harakat(O(0), {0: O(1), 34: O(1), 34.01: O(0), 96: O(0), 100: O(1)}, ease="linear")}>{h_o}</g>'
    halqa_ch = f'<g {s.harakat(O(1), {0: O(0), 34: O(0), 34.01: O(1), 90: O(1), 96: O(0), 100: O(0)}, ease="linear")}>{h_ch}</g>'
    a, b = bola.sahnaga(12, -70), bola.sahnaga(-28, -60)
    strelka = _strelka(s, a, b, egri=-16, style=s.mayin((26, 48)))
    return s.svg(fon + bola.chiz(qolsiz=('ong', 'ch')) + halqa_o + halqa_ch + rom + bola.qol_svg('ong') + bola.qol_svg('ch')
                 + ona + ona_bosh + strelka)


@sahna('t_qoldan', 3)
def t_qoldan_3():
    """Chaqaloq ona tizzasida suyanib oʻtiribdi va halqani qoʻldan qoʻlga oʻtkazadi; ona har gal harakatni
    nomlaydi: «Bu qoʻlingdan — bu qoʻlingga!»"""
    s = Sahna(7.2)
    ona, bola = tizzada(s, x=150, k=1.25, bk=0.74)
    ong, ch, ort_o, ort_ch = (20, -32), (-20, -32), (5, -38), (-5, -38)
    yo = {0: ong, 14: ong, 22: ort_o, 28: ort_o, 36: ong, 62: ong, 70: ort_o, 76: ort_o, 84: ong, 100: ong}
    ych = {0: ch, 14: ch, 22: ort_ch, 28: ort_ch, 36: ch, 62: ch, 70: ort_ch, 76: ort_ch, 84: ch, 100: ch}
    bola.qol('ong', ort_o, yo, tomon='past').qol('ch', ort_ch, ych, tomon='past')
    bola.qara(0, 3, {0: (3, 3), 18: (0, 3), 36: (-3, 3), 66: (0, 3), 84: (3, 3), 100: (3, 3)}).kul(36, 60).kul(84, 100)
    ona.qol('ch', (-26, -24)).qol('ong', (26, -24))     # qoʻllar bola ortida, beli yonida
    ona.qara(1, 4).gapir(20, 36, qadam=6).gapir(68, 84, qadam=6).kul(40, 60).kul(88, 100)
    # halqa: 0–25 oʻngda, 25–73 chapda, 73– oʻngda
    h_o = bola.kaftda('ong', _halqa(), ichki=True, siljish=(7, -8))
    h_ch = bola.kaftda('ch', _halqa(), ichki=True, siljish=(-7, -8))
    ichida = (f'<g {s.korin((0, 25), (73, 100), kalit=False)}>{h_o}</g>' + f'<g {s.korin((25.01, 72.99), kalit=True)}>{h_ch}</g>')
    return s.svg(soya(ona.x, 55 * ona.k) + ona.chiz(quchoq=bola.chiz(quchoq=ichida), orqa_qol=('ch', 'ong'))
                 + gap(ona, 1, style=s.mayin((20, 38), (68, 86))))


# ---------------- t_romol: Roʻmol tortish ----------------

RM_RANG = (QUYOSH, KUBIK, YURAKCHA, UYCHA)


def _quti(s, x, y=YER, k=1.0):
    """Boʻsh salfetka qutisi (oldidan, sal tepadan). Qaytaradi: (orqa, old, tirqish (x, y), kesish id).
    Tirqishdan chiqayotgan narsa orqa va old orasida, `clip-path` bilan chiziladi."""
    w, h, d = 31 * k, 30 * k, 10 * k
    sw = KONTUR
    tx, ty = x, y - h - d / 2
    orqa = (f'<rect x="{x - w:.1f}" y="{y - h - d:.1f}" width="{2 * w:.1f}" height="{d + 4:.1f}" rx="{3 * k:.1f}" fill="{JAMIYAT_FON}" stroke="{SIYOH}" stroke-width="{sw}"/>'
            f'<ellipse cx="{tx}" cy="{ty:.1f}" rx="{14 * k:.1f}" ry="{3.2 * k:.1f}" fill="{SIYOH}"/>')
    gul = ''.join(f'<circle cx="{x + dx * k:.1f}" cy="{y - h / 2 + dy * k:.1f}" r="{2.4 * k:.1f}" fill="{OQ}"/>'
                  for dx, dy in ((-20, -6), (-8, 5), (6, -5), (19, 4), (-16, 9), (14, -9)))
    old = (f'<rect x="{x - w:.1f}" y="{y - h:.1f}" width="{2 * w:.1f}" height="{h:.1f}" rx="{3 * k:.1f}" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{sw}"/>{gul}')
    cid = s.yangi_id('qt')
    # kesish: tirqish chizigʻidan yuqori yoki qutining ikki yonidagi hamma joy
    kes = (f'<clipPath id="{cid}"><rect x="-400" y="-400" width="1200" height="{400 + ty:.1f}"/>'
           f'<rect x="-400" y="-400" width="{400 + x - w:.1f}" height="1200"/><rect x="{x + w:.1f}" y="-400" width="1200" height="1200"/></clipPath>')
    return orqa, old, (tx, ty), cid, kes


def _bitta(i, k=0.9):
    """Bitta alohida roʻmolcha: kaftdan (0, 0) pastga osilib turadi. Roʻmolchalar bir-biriga bogʻlanmaydi
    (uzun arqon boʻlsa, boʻgʻilish xavfi: baza, t_romol, «Xavfsizlik»)."""
    return f'<g transform="translate(0 {12 * k:.1f})">{_romolcha(RM_RANG[i], k, 6)}</g>'


@sahna('t_romol', 1)
def t_romol_1():
    """Yaqindan: ona roʻmolchalarni birma-bir qutining tirqishiga tiqadi; oxirgisining uchini chiqarib
    qoʻyadi. Roʻmolchalar alohida-alohida."""
    s = Sahna(7.2)
    orqa, old, (tx, ty), cid, kes = _quti(s, 138, 252, k=2.5)
    stol = (f'<rect x="-10" y="226" width="350" height="80" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M0 236 H330" stroke="{OQ}" stroke-width="3" opacity="0.5"/>')
    # stol ustida yotgan roʻmolchalar: har biri navbat bilan koʻtarilib tirqishga kiradi
    yot = [(256, 262), (288, 248), (306, 272)]
    kir = [(10, 30), (34, 54), (58, 78)]
    nat_yot, nat_kir = '', ''
    for i, ((x, y), (a, b)) in enumerate(zip(yot, kir)):
        r = _romolcha(RM_RANG[i], 1.5, 12 * (i - 1))
        g = 45 if i == 2 else 0
        nat_yot += f'<g {s.korin((0, a), kalit=False)}><g transform="translate({x} {y})">{r}</g></g>'
        oxiri = ty + (10 if i == 2 else 44)
        yol = {0: (x, y), a: (x, y), a + 8: (tx + 6, ty - 40), b - 6: (tx, ty - 6), b: (tx, oxiri), 100: (tx, oxiri)}
        st = s.yur((tx, oxiri), yol)
        nat_kir += f'<g {st}>{_romolcha(RM_RANG[i], 1.5, g)}</g>'
    # qoʻl har roʻmolchani olib, tirqishga itaradi
    yol = {0: (360, 300, -40)}
    for (x, y), (a, b) in zip(yot, kir):
        yol.update({a - 4: (x + 10, y + 12, -40), a + 8: (tx + 16, ty - 28, -40), b - 6: (tx + 10, ty + 6, -40), b: (tx + 10, ty + 14, -40)})
    yol.update({86: (360, 300, -40), 100: (360, 300, -40)})
    qol = _kafti(s, (360, 300, -40), dict(sorted(yol.items())), '')
    return s.svg(stol + orqa + f'{kes}<g clip-path="url(#{cid})">{nat_kir}</g>' + old + nat_yot + qol
                 + chaqna(s, [(tx - 40, ty - 40, 0.8), (tx + 50, ty - 30, 0.7)], 82, 98, kalit=True))


RM_X, RM_K = 166, 1.2              # quti (yon koʻrinishda), ikkalasining oldida


def _romol_sahna(s, bola_x=218):
    ona = Ona(s, 104, k=1.08).qara(4, 3)
    bola = Chaqaloq(s, bola_x, k=1.1).qara(-3, 2)
    fon = soya(104, 58) + soya(bola_x, 46) + yostiqcha(bola_x + 18, YER - 44, 76, 60, MUHIT)
    return ona, bola, fon


def _uyum(s, soni, x, y=YER - 2, oraliq=()):
    """Polda yotgan, tortib chiqarilgan roʻmolchalar uyumi: i-roʻmolcha oraliq[i] da koʻrinadi
    (None — boshidan bor)."""
    nat = ''
    for i in range(soni):
        dx, dy, g = ((0, 0, -10), (16, -4, 14), (-12, -6, 6), (8, -12, -20))[i]
        st = s.pop(*oraliq[i]) if i < len(oraliq) and oraliq[i] else ''
        nat += f'<g transform="translate({x + dx} {y + dy})"><g {st}>{_romolcha(RM_RANG[i], 0.75, g)}</g></g>'
    return nat


@sahna('t_romol', 2)
def t_romol_2():
    """Ona qutidagi roʻmolchaning uchidan ushlab, sekin yuqoriga tortadi: bitta roʻmolcha
    chiqadi. Chaqaloq hayron boʻlib qaraydi, keyin kuladi. Ona roʻmolchani qaytarib tiqadi."""
    s = Sahna(6.4)
    ona, bola, fon = _romol_sahna(s)
    orqa, old, (tx, ty), cid, kes = _quti(s, RM_X, k=RM_K)
    ust, tep = ona.mahalliy(tx + 4, ty - 4), ona.mahalliy(tx + 4, ty - 66)
    ona.qol('ong', tep, {0: 'dam', 10: 'dam', 18: ust, 24: ust, 56: tep, 74: tep, 88: ust, 94: ust, 100: 'dam'}, tomon='past')
    zan = ona.kaftda('ong', _bitta(0, 1.05), siljish=(-3, 2))
    ona.qara(4, 1, {0: (4, 3), 20: (4, 3), 30: (4, 1), 100: (4, 1)}).kul(60, 90).gapir(30, 54, qadam=8)
    bola.qara(-3, -1, {0: (-3, 2), 24: (-3, 2), 40: (-3, -1), 100: (-3, -1)})
    bola.qatlam('qosh_baland', (34, 58)).qatlam('ogiz_o', (34, 58), kalit=False).kul(60, 90, kalit=False)
    bola.qol('ch', (-22, -40), {0: 'dam', 56: 'dam', 64: (-22, -40), 84: (-22, -40), 92: 'dam', 100: 'dam'}, tomon='past')
    zan = f'<g {s.korin((18, 94))}>{zan}</g>'
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + orqa + f'{kes}<g clip-path="url(#{cid})">{zan}</g>' + old
                 + ona.qol_svg('ong') + chaqna(s, [(bola.x + 26, 150, 0.8)], 60, 88, kalit=True))


@sahna('t_romol', 3)
def t_romol_3():
    """Chaqaloq oʻzi tortadi: tirqishdan uchini ushlab, yuqoriga tortib chiqaradi, yoniga tashlaydi va yana
    tortadi; roʻmolchalar uyumi oʻsadi. Oxirida bitta-bitta qaytarib soladi, ona qutini ushlab turadi."""
    s = Sahna(8)
    ona, bola, fon = _romol_sahna(s)
    orqa, old, (tx, ty), cid, kes = _quti(s, RM_X, k=RM_K)
    ux, uy = tx + 50, YER + 4                     # uyum
    ust, tep, tash = bola.mahalliy(tx + 5, ty - 2), bola.mahalliy(tx + 8, ty - 31), bola.mahalliy(ux - 8, uy - 24)
    ol = bola.mahalliy(ux - 12, uy - 24)
    yol = {0: 'dam', 6: 'dam', 12: ust, 16: ust, 26: tep, 30: tep, 36: tash, 40: tash, 46: ust, 50: ust, 60: tep, 64: tep, 70: tash,
           73: tash, 78: ol, 81: ol, 88: ust, 92: ust, 100: 'dam'}
    bola.qol('ch', tep, yol, tomon='past')
    zan = bola.kaftda('ch', _bitta(1), siljish=(-2, 2))
    zan2 = bola.kaftda('ch', _bitta(2), siljish=(-2, 2))
    bir = bola.kaftda('ch', _romolcha(RM_RANG[2], 0.75, 0), siljish=(-2, -4))
    tortish = f'<g {s.korin((12, 36))}>{zan}</g><g {s.korin((46, 70), kalit=False)}>{zan2}</g><g {s.korin((81, 92), kalit=False)}>{bir}</g>'
    uyum = _uyum(s, 3, ux, uy, oraliq=(None, (36, 100), (70, 81)))
    bola.qara(-2, 0, {0: (-3, 2), 10: (-3, 2), 20: (-2, -1), 40: (2, 3), 46: (-3, 2), 56: (-2, -1), 70: (2, 3), 84: (-3, 2), 100: (-3, 2)})
    bola.kul(26, 46).kul(60, 76).ogiz(28, 40)
    tut = ona.mahalliy(tx - 30, ty + 6)
    ona.qol('ong', tut, {0: 'dam', 76: 'dam', 82: tut, 94: tut, 100: 'dam'}, tomon='past')
    ona.kul(26, 70).gapir(30, 42, qadam=6).gapir(84, 92, qadam=6)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + orqa + f'{kes}<g clip-path="url(#{cid})">{tortish}</g>' + old + uyum
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + gap(ona, 1, style=s.mayin((30, 44), (84, 94), kalit=False))
                 + chaqna(s, [(bola.x + 30, 150, 0.8), (bola.x - 34, 128, 0.6)], 26, 46, kalit=True))


# ---------------- a_qozon: Qozon nogʻorasi ----------------

QZ_X = 152                      # qozoncha (polda, ikkalasining oʻrtasida)
QZ_K = 0.82                     # qozoncha kichik: chaqaloq qoʻli yetadi
QZ_URISH = (QZ_X - 9, YER - 31)     # onaning urish nuqtasi (qopqoqning chap yogʻi)
QZ_KOSA = (116, YER + 6)            # agʻdarilgan plastik kosa (ona oldida)
BQ_BURCHAK, BQ_K = -104, 0.62   # chaqaloq qoʻlidagi qoshiq: deyarli yotiq, choʻmichi qozonchaga


def _qozoncha(x, y=YER, k=1.0):
    """Kichik metall qozoncha, qopqogʻi bilan (yon tomondan). (x, y) — pastki oʻrtasi."""
    sw = KONTUR / k
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<rect x="-36" y="-27" width="10" height="6" rx="3" fill="{SIYOH}"/><rect x="26" y="-27" width="10" height="6" rx="3" fill="{SIYOH}"/>'
            f'<path d="M-28 -31 H28 V-8 Q28 0 20 0 H-20 Q-28 0 -28 -8 Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-20 -22 V-8" stroke="{OQ}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<path d="M-31 -31 Q0 -46 31 -31 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<rect x="-6" y="-46" width="12" height="7" rx="3.5" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/></g>')


def _kosa_tes(x, y=YER, k=1.0):
    """Agʻdarib qoʻyilgan plastik kosa (nogʻora oʻrnida). (x, y) — pastki oʻrtasi."""
    sw = KONTUR / k
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-21 0 Q-21 -22 0 -22 Q21 -22 21 0 Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-12 -12 Q-6 -17 2 -18" fill="none" stroke="{OQ}" stroke-width="2.6" stroke-linecap="round" opacity="0.7"/></g>')


def _qoshiq_qolda(burchak=140, k=0.85):
    """Dastasining uchidan ushlangan qoshiq (kaft koordinatasida): choʻmichi `burchak` tomonga."""
    return f'<g transform="rotate({burchak}) translate(0 {-25 * k:.1f})">{_qoshiq(0, 0, 0, k)}</g>'


def _qoshiq_kaft(nuqta, burchak=140, k=0.85):
    """Choʻmichi `nuqta` ga tegishi uchun kaft qayerda boʻladi."""
    dx, dy = _burama((0, -(25 + 15 + 11) * k), burchak)
    return nuqta[0] - dx, nuqta[1] - dy


def _zarb(s, x, y, vaqtlar, rang=QUYOSH, dumaloq=False, kalit=None):
    """Urilgan joyda qisqa porlash: har vaqtda paydo boʻlib, tez soʻnadi. Qozoncha — chiziqlar,
    plastik kosa — dumaloq nuqtalar (boshqacha tovush)."""
    nat = ''
    for t in vaqtlar:
        nur = ''
        for g in (-165, -125, -90, -55, -15):
            c, n = math.cos(math.radians(g)), math.sin(math.radians(g))
            nur += (f'<circle cx="{13 * c:.1f}" cy="{13 * n:.1f}" r="3.2" fill="{rang}" stroke="{SIYOH}" stroke-width="1.4"/>' if dumaloq else
                    f'<path d="M{7 * c:.1f} {7 * n:.1f} L{17 * c:.1f} {17 * n:.1f}" stroke="{rang}" stroke-width="3.6" stroke-linecap="round"/>')
        nat += f'<g transform="translate({x} {y})"><g {s.pop(t, t + 10, kalit=(t == kalit))}>{nur}</g></g>'
    return nat


def _qozon_sahna(s):
    ona = Ona(s, 92, k=1.08).qara(4, 3).egil(10)
    bola = Chaqaloq(s, 214, k=1.1).qara(-3, 2)
    fon = soya(92, 58) + soya(214, 46) + yostiqcha(232, YER - 44, 76, 60, QALB)
    return ona, bola, fon


@sahna('a_qozon', 1)
def a_qozon_1():
    """Ona va chaqaloq polda yuzma-yuz. Ona yogʻoch qoshiq bilan qozoncha qopqogʻini ikki marta uradi va
    «Dum-dum!» deydi. Chaqaloq hayron boʻlib qaraydi, keyin kuladi."""
    s = Sahna(6.4)
    ona, bola, fon = _qozon_sahna(s)
    urish = _qoshiq_kaft(QZ_URISH)
    tepa = (urish[0] - 4, urish[1] - 15)
    yol = {0: tepa}
    for t in (14, 30, 62, 78):
        yol.update({t - 6: tepa, t: urish, t + 5: tepa})
    yol[100] = tepa
    ona.qol('ong', ona.mahalliy(*urish), {p: ona.mahalliy(*v) for p, v in yol.items()}, tomon='past')
    qoshiq = ona.kaftda('ong', _qoshiq_qolda())
    ona.gapir(14, 34, qadam=8).gapir(62, 82, qadam=8).kul(40, 56).kul(88, 100)
    bola.qatlam('qosh_baland', (14, 36)).qatlam('ogiz_o', (14, 36), kalit=False).kul(40, 58).kul(84, 100)
    bola.qol('ch', (-20, -40), {0: 'dam', 40: 'dam', 46: (-20, -40), 56: 'dam', 86: 'dam', 92: (-20, -40), 100: 'dam'}, tomon='past')
    bola.qol('ong', (20, -40), {0: 'dam', 40: 'dam', 46: (20, -40), 56: 'dam', 86: 'dam', 92: (20, -40), 100: 'dam'}, tomon='past')
    zarb = _zarb(s, QZ_URISH[0] + 4, QZ_URISH[1] - 2, (14, 30, 62, 78), kalit=14)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _qozoncha(QZ_X, k=QZ_K) + qoshiq + ona.qol_svg('ong') + zarb
                 + gap(ona, 1, style=s.mayin((12, 36), (60, 84))))


@sahna('a_qozon', 2)
def a_qozon_2():
    """Ona qoshiqni chaqaloqqa uzatadi; chaqaloq oladi. Ona qoʻlini tushirib, jim kutadi (nuqtalar);
    chaqaloq qoshiqqa, keyin qozonchaga qaraydi."""
    s = Sahna(6.4)
    ona, bola, fon = _qozon_sahna(s)
    M = (QZ_X + 24, YER - 56)                     # qoshiq qoʻldan qoʻlga oʻtadigan joy (koʻkrakdan past)
    ko, kb = (M[0] - 14, M[1] + 8), (M[0] + 12, M[1] + 8)
    ona.qol('ong', 'dam', {0: 'dam', 10: 'dam', 24: ona.mahalliy(*ko), 34: ona.mahalliy(*ko), 46: 'dam', 100: 'dam'}, tomon='past')
    bdam = (-20, -30)
    bola.qol('ch', bdam, {0: 'dam', 20: 'dam', 28: bola.mahalliy(*kb), 36: bola.mahalliy(*kb), 48: bdam, 100: bdam}, tomon='past')
    q_ona = f'<g {s.korin((0, 32), kalit=False)}>{ona.kaftda("ong", _qoshiq_qolda(80))}</g>'
    q_bola = f'<g {s.korin((32.01, 100))}>{bola.kaftda("ch", _qoshiq_qolda(-60))}</g>'
    ona.gapir(14, 28, qadam=7, kalit=False)
    bola.qara(-2, 2, {0: (-3, 2), 26: (-1, -1), 40: (-2, 0), 56: (-2, 3), 100: (-2, 3)}).qatlam('qosh_baland', (30, 50), kalit=False).kul(60, 96)
    ox, oy = ona.yuz_sahnada('tepa')
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qozoncha(QZ_X, k=QZ_K) + q_ona + q_bola
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + kutish(s, ox + 40, oy + 4, 46, 96, kalit=True)
                 + gap(ona, 1, style=s.mayin((12, 30), kalit=False)))


@sahna('a_qozon', 3)
def a_qozon_3():
    """Chaqaloq qoshiq bilan qozonchani ikki marta uradi; ona jilmayib, xuddi shunday ikki marta kosani
    kafti bilan uradi — boshqacha tovush. Yana bir bor: chaqaloq uradi, ona takrorlaydi."""
    s = Sahna(8)
    ona, bola, fon = _qozon_sahna(s)
    urish = (QZ_X + 13, YER - 30)
    ku = _qoshiq_kaft(urish, burchak=BQ_BURCHAK, k=BQ_K)
    bu, bt = bola.mahalliy(*ku), bola.mahalliy(ku[0] + 2, ku[1] - 10)
    yb = {0: bt}
    for t in (8, 20, 56, 68):
        yb.update({t - 5: bt, t: bu, t + 4: bt})
    yb[100] = bt
    bola.qol('ch', bu, yb, tomon='past')
    qoshiq = bola.kaftda('ch', _qoshiq_qolda(BQ_BURCHAK, BQ_K))
    kosa_ust = (QZ_KOSA[0], QZ_KOSA[1] - 24)
    ou, ot = ona.mahalliy(*kosa_ust), ona.mahalliy(kosa_ust[0] - 3, kosa_ust[1] - 16)
    yo = {0: 'dam', 26: 'dam', 30: ot}
    for t in (36, 46, 76, 86):
        yo.update({t - 4: ot, t: ou, t + 4: ot})
    yo.update({94: 'dam', 100: 'dam'})
    ona.qol('ong', ou, yo, tomon='past')
    bola.qara(-1, 3).kul(10, 30).kul(58, 78).ogiz(8, 24)
    ona.qara(3, 3).kul(30, 54).kul(70, 96)
    zarb = (_zarb(s, urish[0] + 2, urish[1] - 2, (8, 20, 56, 68), kalit=8)
            + _zarb(s, kosa_ust[0] - 2, kosa_ust[1] - 2, (36, 46, 76, 86), rang=KUBIK, dumaloq=True))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _qozoncha(QZ_X, k=QZ_K) + _kosa_tes(*QZ_KOSA)
                 + qoshiq + ona.qol_svg('ong') + bola.qol_svg('ch') + zarb
                 + chaqna(s, [(250, 140, 0.8)], 10, 30, kalit=True))


# ---------------- a_oilakitob: Oila kitobchasi ----------------

from .y24_36 import _quyosh


def _foto(ich, eni=34, boyi=40, fon=QUYOSH_OCH):
    """Kitobchadagi surat: oq hoshiya, ichida yuz. Markazi (0, 0)."""
    return (f'<rect x="{-eni / 2}" y="{-boyi / 2}" width="{eni}" height="{boyi}" rx="2.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<rect x="{-eni / 2 + 3.5}" y="{-boyi / 2 + 3.5}" width="{eni - 7}" height="{boyi - 11}" rx="1.5" fill="{fon}"/>'
            f'<g transform="translate(0 {-3.5})">{ich}</g>')


def _lenta_ust(eni, boyi):
    """Surat ustidagi shaffof lenta: oqish qatlam va yaltiroq chiziq. Markazi (0, 0)."""
    h, b = eni / 2, boyi / 2
    return (f'<rect x="{-h}" y="{-b}" width="{eni}" height="{boyi}" rx="2" fill="{OQ}" opacity="0.42" stroke="{OQ}" stroke-width="1.6"/>'
            f'<path d="M{-h + 6} {b - 8} L{-h + 18} {-b + 6}" stroke="{OQ}" stroke-width="3.2" stroke-linecap="round" opacity="0.9"/>')


OK_FOTO = dict(
    ona=_foto(ona_yuz(0.78), fon=QALB_FON),
    ota=_foto(ota_yuz(0.78), fon=AQL_FON),
    buvi=_foto(buvi_yuz(0.6)),
)


def _oila_kitob(x, y, eni=96, chap='', ong='', varaq='', ayl='', style=''):
    """Uyda yasalgan oila kitobchasi (oldidan): karton varaqlar, suratlar lenta ostida, umurtqasi
    qizil ip bilan tikilgan. (x, y) — umurtqa osti. varaq: aylanuvchi varaq uslubi (ustida ayl)."""
    h, b = eni / 2, eni * 0.62
    sw = KONTUR
    bet = lambda z: (f'<path d="M0 {-b + 6} Q{z * h * 0.5} {-b} {z * h} {-b + 2} V-3 Q{z * h * 0.5} -6 0 0 Z" '
                     f'fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>')
    joy = lambda z, ich: f'<g transform="translate({z * h * 0.52:.1f} {-b * 0.5:.1f})">{ich}{_lenta_ust(36, 42) if ich else ""}</g>'
    muqova = (f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{TANA}" '
              f'stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>')
    aylan = f'<g {varaq}>{bet(1)}{joy(1, ayl)}</g>' if varaq else ''
    chok = ''.join(f'<path d="M-4 {yy:.1f} H4" stroke="{YURAKCHA}" stroke-width="2.6" stroke-linecap="round"/>'
                   for yy in (-b + 14, -b * 0.5, -10))
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>{muqova}{bet(-1)}{bet(1)}{joy(-1, chap)}{joy(1, ong)}{aylan}'
            f'<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{sw}"/>{chok}</g></g>')


def _igna(k=1.0):
    """Igna (kumush), qulogʻidan qizil ip chiqadi. (0, 0) — uchi, igna yuqoriga qarab chiziladi."""
    return (f'<g transform="scale({k})"><path d="M0 0 L2.2 -30 Q0 -34 -2.2 -30 Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-28" rx="0.9" ry="2.4" fill="{SIYOH}"/>'
            f'<path d="M0 -28 Q10 -40 4 -52 Q-2 -62 10 -70" fill="none" stroke="{YURAKCHA}" stroke-width="2.4" stroke-linecap="round"/></g>')


OB_V = (156, 150, 124, 120)        # yuqoridan: oldingi karton varaq (markaz x, y, eni, boʻyi)
OB_F = (166, 146)                  # surat markazi
OB_FK = 1.75                       # surat kattaligi (yaqindan)


@sahna('a_oilakitob', 1)
def a_oilakitob_1():
    """Yuqoridan, stol ustida: ona buvining suratini karton varaqqa yopishtiradi, ustini shaffof
    lenta bilan qoplab silaydi, keyin varaqlarni chetidan igna-ip bilan tikadi (choklar birma-bir)."""
    s = Sahna(9)
    cx, cy, w, hgt = OB_V
    x0, y0 = cx - w / 2, cy - hgt / 2
    stol = (f'<rect x="12" y="20" width="306" height="252" rx="10" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            + ''.join(f'<path d="M24 {y} Q120 {y - 6} 306 {y + 2}" fill="none" stroke="{OQ}" stroke-width="2.4" opacity="0.35"/>' for y in (52, 236, 262)))
    varaqlar = ''.join(f'<rect x="{x0 + d}" y="{y0 + d}" width="{w}" height="{hgt}" rx="4" fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
                       for d in (10, 5, 0))
    foto = f'<g transform="translate({OB_F[0]} {OB_F[1]}) scale({OB_FK})">{OK_FOTO["buvi"]}</g>'
    # 1) surat qoʻlda keladi (6–22), varaqda qoladi (22 dan)
    tut, ich = _qolda(OB_F, -36, f'<g transform="scale({OB_FK})">{OK_FOTO["buvi"]}</g>', uzoq=36)
    chet = (tut[0] + 150, tut[1] + 150, -36)
    bos = (tut[0] + 2, tut[1] + 3, -36)
    qol_foto = f'<g {s.korin((0, 24), kalit=False)}>{_kafti(s, chet, {0: chet, 6: chet, 20: tut, 23: bos, 30: chet, 100: chet}, ich)}</g>'
    foto_joyda = _yoq(s, 23, 94, foto)
    # 2) lenta: tepadan pastga yoyiladi (36–54), kaft silab tushadi
    lw, lh = 38 * OB_FK, 44 * OB_FK
    lenta = (f'<g transform="translate({OB_F[0]} {OB_F[1] - lh / 2:.1f})"><g {s.harakat(T("scaleY(1)"), {0: T("scaleY(0)"), 36: T("scaleY(0)"), 54: T("scaleY(1)"), 100: T("scaleY(1)")}, nuqta=(0, 0))}>'
             f'<g transform="translate(0 {lh / 2:.1f})">{_lenta_ust(lw, lh)}</g></g></g>')
    lenta = _yoq(s, 36, 94, lenta)
    silash = lambda yy: (OB_F[0] + 10, yy, -20)
    chet2 = (OB_F[0] + 160, OB_F[1] + 170, -20)
    qol_lenta = _kafti(s, chet2, {0: chet2, 32: chet2, 36: silash(OB_F[1] - lh / 2 + 10), 54: silash(OB_F[1] + lh / 2 - 6), 60: chet2, 100: chet2}, '')
    # 3) tikish: igna varaq chetida yuqoridan pastga yuradi, choklar paydo boʻladi (62–88)
    choklar, igna_yol = '', {}
    qadamlar = [y0 + 16 + i * (hgt - 32) / 4 for i in range(5)]
    for i, yy in enumerate(qadamlar):
        t = 64 + i * 5.5
        choklar += (f'<path d="M{x0 - 6} {yy:.1f} H{x0 + 12}" stroke="{YURAKCHA}" stroke-width="3.4" stroke-linecap="round" {s.mayin((t, 94), otish=1.5)}/>')
        igna_yol.update({t - 2.5: (x0 + 14, yy - 6, 30), t: (x0 + 6, yy + 1, 30)})
    chet3 = (x0 - 150, y0 + hgt + 210, 30)
    yol3 = {0: chet3, 58: chet3, 62: (x0 + 14, qadamlar[0] - 6, 30)}
    yol3.update(igna_yol)
    yol3.update({88: (x0 + 10, qadamlar[-1] + 4, 30), 94: chet3, 100: chet3})
    tutq, ichq = (0, 0, 0), f'<g transform="translate(0 -14) rotate(-30)">{_igna(1.1)}</g>'
    qol_igna = _kafti(s, chet3, dict(sorted(yol3.items())), ichq)
    return s.svg(stol + varaqlar + foto_joyda + lenta + choklar + qol_foto + qol_lenta + qol_igna
                 + chaqna(s, [(OB_F[0] + 48, OB_F[1] - 64, 0.9), (OB_F[0] - 56, OB_F[1] + 58, 0.7)], 86, 96, kalit=True))


OK_X, OK_K, OK_BK, OK_ENI = 136, 1.25, 0.74, 88


def _oila_tizza(s):
    """Chaqaloq onaning tizzasida, kitobcha oldida (chaqaloq qoʻli yetadigan balandlikda)."""
    ona, bola = tizzada(s, x=OK_X, k=OK_K, bk=OK_BK)
    bola.qara(2, 4)
    bx, by = ona.sahnaga(12, -6)
    return ona, bola, bx, by


def _bola_qoli(ona, bola, yon):
    """Ona quchogʻidagi chaqaloqning bitta qoʻli, sahna koordinatasida (kitob ustidan chiziladi)."""
    x0, y0 = ona.sahnaga(*bola.sahnaga(0, 0))
    return f'<g transform="translate({x0:.2f} {y0:.2f}) scale({ona.k * bola.k:.4f})">{bola.qol_svg(yon)}</g>'


def _varaq(s, a, b, qaytish=(95, 100), oldin=False):
    """Varaq a..b da sekin ochiladi (oʻngdan chapga), oxirida tez joyiga qaytadi."""
    k = {0: T('scaleX(1)'), a: T('scaleX(1)'), b: T('scaleX(-1)'), qaytish[0]: T('scaleX(-1)'), qaytish[1]: T('scaleX(1)')}
    return s.harakat(T('scaleX(-1)'), k, nuqta=(0, 0))


@sahna('a_oilakitob', 2)
def a_oilakitob_2():
    """Chaqaloq onaning tizzasida. Ona varaqni sekin ochadi: buvining surati chiqadi. Ona suratni
    koʻrsatib «Bu — buvi» deydi; chaqaloq qarab jilmayadi."""
    s = Sahna(8)
    ona, bola, bx, by = _oila_tizza(s)
    kitob = _oila_kitob(bx, by, OK_ENI, chap=OK_FOTO['ona'], ong=OK_FOTO['buvi'], varaq=_varaq(s, 22, 46), ayl=OK_FOTO['ota'])
    h, b = OK_ENI / 2, OK_ENI * 0.62
    a, c, d = ona.mahalliy(bx + h - 4, by - 26), ona.mahalliy(bx + 4, by - b - 6), ona.mahalliy(bx - h + 18, by - 30)
    kor = ona.mahalliy(bx + h + 3, by - 30)           # varaqning oʻng cheti: surat ochiq, qoʻl bola yuzidan tashqarida
    ona.qol('ong', kor, {0: 'dam', 14: 'dam', 22: a, 34: c, 46: d, 52: kor, 88: kor, 95: 'dam', 100: 'dam'}, tomon='tashqi')
    ona.qara(1, 4).gapir(54, 82, qadam=9)
    bola.qara(2, 4, {0: (1, 3), 20: (1, 3), 30: (3, 3), 46: (2, 4), 100: (2, 4)}).qatlam('qosh_baland', (40, 54), kalit=False).kul(60, 90).qis(70)
    fx, fy = bx + h * 0.52, by - b * 0.5
    belgi = f'<rect x="{fx - 22:.1f}" y="{fy - 25:.1f}" width="44" height="50" rx="9" fill="none" stroke="{QUYOSH}" stroke-width="4" {s.mayin((52, 88))}/>'
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + belgi + ona.qol_svg('ong'))
                 + gap(ona, 1, style=s.mayin((52, 84))))


@sahna('a_oilakitob', 3)
def a_oilakitob_3():
    """Chaqaloqning oʻzi varaqni ochadi: onaning surati chiqadi. Kafti bilan suratni shapatilab
    koʻrsatadi va onasiga qaraydi; ona nomlaydi. Burchakda quyosh botib, oy chiqadi, yana quyosh —
    ertasi kuni ham shu kitob."""
    s = Sahna(10)
    ona, bola, bx, by = _oila_tizza(s)
    kitob = _oila_kitob(bx, by, OK_ENI, chap=OK_FOTO['ota'], ong=OK_FOTO['ona'], varaq=_varaq(s, 16, 30), ayl=OK_FOTO['buvi'])
    h, b = OK_ENI / 2, OK_ENI * 0.62
    ich = lambda X, Y: bola.mahalliy(*ona.mahalliy(X, Y))      # chaqaloq ona quchogʻida chizilgan
    ush = ich(bx + 26, by - 34)
    ot = ich(bx - 14, by - 40)
    pat, pat_t = ich(bx + 20, by - 22), ich(bx + 20, by - 31)
    bola.qol('ong', pat, {0: 'dam', 8: 'dam', 15: ush, 30: ot, 36: 'dam', 42: pat_t, 46: pat, 50: pat_t, 54: pat, 64: pat, 72: 'dam', 100: 'dam'})
    bola.qara(2, 4, {0: (2, 4), 54: (2, 4), 60: (-1, -3), 80: (-1, -3), 86: (2, 4), 100: (2, 4)}).kul(56, 84).gapir(44, 52, qadam=4, kalit=False)
    ona.qara(1, 4, {0: (1, 4), 56: (1, 4), 60: (2, 2), 84: (2, 2), 88: (1, 4), 100: (1, 4)}).gapir(62, 80, qadam=8).kul(30, 46)
    kun = (_quyosh(292, 44, 13, _yoqsiz := s.mayin((0, 32), (70, 100), otish=5))
           + f'<g {s.mayin((38, 64), kalit=False, otish=5)}>{narsa("oy", 292, 44, 44)}</g>')
    sur = soya(ona.x, 55 * ona.k) + ona.chiz(quchoq=bola.chiz(qolsiz=('ong',))) + kitob + _bola_qoli(ona, bola, 'ong')
    return s.svg(sur + gap(ona, 1, style=s.mayin((60, 82))) + kun
                 + chaqna(s, [(bx + 44, by - 70, 0.8)], 44, 60, kalit=True))


# ---------------- t_patnis: Suv patnisi ----------------

from .y12_24 import _aylan_nuqta

PT_RANG = JAMIYAT


def _patnis(x, y=YER, eni=104, k=1.0, suv_st='', suv=True, ich=''):
    """Sayoz plastik patnis (yon-tepadan): chekka, ichida 1–2 sm suv (suv_st bilan paydo boʻladi),
    old devor. ich — suv ustidagi narsalar (piyola, gubka). (x, y) — pastki oʻrta nuqta."""
    w = eni / 2
    sw = KONTUR / k
    chekka = f'<rect x="{-w}" y="-31" width="{eni}" height="24" rx="11" fill="{PT_RANG}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
    tub = f'<rect x="{-w + 6}" y="-27" width="{eni - 12}" height="15" rx="7" fill="{JAMIYAT_FON}" stroke="{SIYOH}" stroke-width="{1.4 / k:.2f}"/>'
    suvi = ''
    if suv:
        tolqin = ''.join(f'<path d="M{dx - 7} {dy} Q{dx} {dy - 3} {dx + 7} {dy}" fill="none" stroke="{OQ}" stroke-width="{2 / k:.2f}" stroke-linecap="round"/>'
                         for dx, dy in ((-w * 0.55, -20), (-w * 0.1, -23), (w * 0.4, -19)))
        suvi = f'<g {suv_st}><rect x="{-w + 6}" y="-27" width="{eni - 12}" height="15" rx="7" fill="{AQL}" opacity="0.55"/>{tolqin}</g>'
    old = (f'<path d="M{-w} -20 Q0 -15 {w} -20 L{w - 3} -4 Q{w - 4} 0 {w - 11} 0 H{-w + 11} Q{-w + 4} 0 {-w + 3} -4 Z" '
           f'fill="{PT_RANG}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
           f'<path d="M{-w + 12} -10 Q0 -6 {w - 12} -10" fill="none" stroke="{OQ}" stroke-width="{2.6 / k:.2f}" stroke-linecap="round" opacity="0.6"/>')
    return f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})">{chekka}{tub}{suvi}{ich}{old}</g>'


def _piyola(burchak=0, k=1.0, suv=False):
    """Kichik plastik piyola (yon tomondan). (0, 0) — tubining oʻrtasi."""
    ich = f'<ellipse cx="0" cy="-20" rx="12" ry="3.4" fill="{AQL_FON if suv else OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
    return (f'<g transform="rotate({burchak}) scale({k})"><path d="M-12 -20 Q-12 -2 -6 0 H6 Q12 -2 12 -20 Z" fill="{UYCHA}" stroke="{SIYOH}" '
            f'stroke-width="{KONTUR / k:.2f}" stroke-linejoin="round"/>{ich}'
            f'<path d="M-7 -14 Q-7 -6 -3 -4" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/></g>')


def _gubka(k=1.0, style=''):
    """Hoʻl gubka (sariq, teshikchali). (0, 0) — markazi."""
    teshik = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="1.8" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.1"/>'
                     for x, y in ((-10, -4), (-2, 3), (7, -5), (11, 4), (-8, 6), (2, -7)))
    return (f'<g transform="scale({k})"><g {style}><rect x="-18" y="-12" width="36" height="24" rx="7" fill="{QUYOSH}" stroke="{SIYOH}" '
            f'stroke-width="{KONTUR / k:.2f}"/>{teshik}</g></g>')


def _patnis_sahna(s, bola_x=226):
    ona = Ona(s, 86, k=1.08).qara(4, 3).egil(8)
    bola = Chaqaloq(s, bola_x, k=1.1).qara(-3, 3)
    fon = soya(86, 58) + soya(bola_x, 46) + yostiqcha(bola_x + 20, YER - 44, 76, 60, QALB)
    return ona, bola, fon


PT_X = 160


@sahna('t_patnis', 1)
def t_patnis_1():
    """Ona polga qoʻyilgan sayoz patnisga koʻzadan ozgina suv quyadi (suv tubini yupqa qoplaydi).
    Chaqaloq yonida yostiqqa suyanib oʻtiribdi: hayron boʻlib qaraydi, keyin kuladi."""
    s = Sahna(8)
    ona, bola, fon = _patnis_sahna(s)
    OL, BUR = 0.66, 42
    jum0 = ((66 + 12) * OL, (-40 + 10) * OL)
    jum_b = _aylan_nuqta(jum0, (0, 0), BUR)
    tx, ty = PT_X - 18, YER - 22                         # suv tushadigan joy
    kx, ky = tx - 6 - jum_b[0], ty - 34 - jum_b[1]
    ona.qol('ong', ona.mahalliy(kx, ky), {0: 'dam', 4: 'dam', 12: ona.mahalliy(kx, ky), 84: ona.mahalliy(kx, ky), 92: 'dam', 100: 'dam'}, tomon='past')
    bur = s.bur(BUR, {0: 0, 16: 0, 24: BUR, 70: BUR, 78: 0, 100: 0}, nuqta=(kx, ky))
    kuza_g = f'<g {s.korin((12, 84))}><g {bur}>{kuza(kx, ky, 0, OL)}</g></g>'
    jx, jy = kx + jum_b[0], ky + jum_b[1]
    oqim = (f'<path d="M{jx:.1f} {jy:.1f} Q{jx + 3:.1f} {jy + 10:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="{AQL}" stroke-width="4.5" '
            f'stroke-linecap="round" {s.korin((25, 70))}/>')
    suv_st = s.harakat(O(0.8), {0: O(0), 26: O(0), 62: O(1), 94: O(1), 100: O(0)}, ease='linear')
    halqalar = ''.join(_halqa_suv(s, tx, ty + 2, t, t + 14, k=0.5, kalit=(t == 40)) for t in (28, 40, 52, 64))
    ona.kul(30, 66).gapir(70, 84, qadam=7, kalit=False)
    bola.qara(-3, 3, {0: (-3, 1), 20: (-3, 1), 26: (-4, 4), 100: (-4, 4)}).qatlam('qosh_baland', (26, 50)).qatlam('ogiz_o', (26, 46)).kul(54, 92, kalit=False)
    bola.qol('ch', (-22, -36), {0: 'dam', 52: 'dam', 58: (-22, -36), 66: 'dam', 72: (-22, -36), 80: 'dam', 100: 'dam'}, tomon='past')
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _patnis(PT_X, eni=104, suv_st=suv_st) + halqalar
                 + oqim + kuza_g + ona.qol_svg('ong'))


def _kaft_k(s, kalit, kadrlar, ich, k=1.6):
    """_kafti kabi, lekin kattaroq qoʻl (yaqindan olingan sahna uchun)."""
    f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px) rotate({v[2]:.1f}deg)')
    st = s.harakat(f(kalit), {p: f(v) for p, v in kadrlar.items()} if kadrlar else None, nuqta=(0, 0), ease='linear')
    return f'<g {st}>{ich}{bilak(0, 0, 0, k)}</g>'


PY_K, PY_YUZ = 2.0, 221          # yaqin patnis masshtabi, suv yuzasi (sahnada)


@sahna('t_patnis', 2)
def t_patnis_2():
    """Yaqindan, patnis yonidan: ona koʻrsatadi — kafti bilan suvni ikki marta shapillatadi (tomchilar
    sachraydi), piyolani suvdan olib qaytadan quyadi, keyin hoʻl gubkani suv ustida siqadi (tomchilar)."""
    s = Sahna(10)
    px, py = 165, 270
    # A) shapillatish
    shap = [(112, 12), (134, 22)]
    yol = {0: (150, -60, 180), 4: (124, 150, 180)}
    for x, t in shap:
        yol.update({t - 4: (x, PY_YUZ - 26, 180), t: (x, PY_YUZ - 6, 180), t + 3: (x + 4, PY_YUZ - 24, 180)})
    yol.update({30: (150, -60, 180), 100: (150, -60, 180)})
    qol_a = _kaft_k(s, (150, -60, 180), yol, '')
    sachra = ''.join(_sachrash(s, x, PY_YUZ, t) + _tomchilar(s, x, PY_YUZ - 6, t, kalit=False) + _halqa_suv(s, x, PY_YUZ + 2, t, t + 16, k=0.7)
                     for x, t in shap)
    # B) piyola: suvdan olinadi, koʻtariladi, qiyshayib quyiladi, joyiga qaytadi
    PK = 1.6
    P0, P1 = (212, PY_YUZ + 8), (204, 150)
    def piy_holat(t):
        if t <= 36 or t >= 66:
            return P0, 0
        if t < 44:
            u = silliq((t - 36) / 8)
            return (P0[0] + (P1[0] - P0[0]) * u, P0[1] + (P1[1] - P0[1]) * u), 0
        if t < 58:
            return P1, -78 * (silliq((t - 44) / 5) if t < 49 else 1)
        if t < 62:
            return P1, -78 * (1 - silliq((t - 58) / 4))
        u = silliq((t - 62) / 4)
        return (P1[0] + (P0[0] - P1[0]) * u, P1[1] + (P0[1] - P1[1]) * u), 0
    vaqt = [0, 36, 38, 40, 42, 44, 45, 46, 47, 48, 49, 58, 59, 60, 61, 62, 63, 64, 65, 66, 100]
    f = lambda t: T(f'translate({piy_holat(t)[0][0]:.1f}px,{piy_holat(t)[0][1]:.1f}px) rotate({piy_holat(t)[1]:.1f}deg)')
    piy_st = s.harakat(f(54), {t: f(t) for t in vaqt}, nuqta=(0, 0), ease='linear')
    piyola_q = f'<g {piy_st}>{_piyola(0, PK, suv=True)}</g>'
    def kaft_p(t):
        (x, y), g = piy_holat(t)
        dx, dy = _burama((15 * PK, -16 * PK), g)
        return (x + dx, y + dy, 150)
    yol_b = {0: (425, 60, 150), 30: (425, 60, 150), 36: kaft_p(36)}
    yol_b.update({t: kaft_p(t) for t in vaqt if 36 <= t <= 66})
    yol_b.update({72: (425, 60, 150), 100: (425, 60, 150)})
    qol_b = _kaft_k(s, kaft_p(54), dict(sorted(yol_b.items())), '')
    lab = _burama((-12 * PK, -20 * PK), -78)
    lx, ly = P1[0] + lab[0], P1[1] + lab[1]
    oqim = (f'<path d="M{lx:.1f} {ly:.1f} Q{lx - 6:.1f} {ly + 20:.1f} {lx - 4:.1f} {PY_YUZ:.1f}" fill="none" stroke="{SIYOH}" stroke-width="9" stroke-linecap="round" {s.korin((49, 58))}/>'
            f'<path d="M{lx:.1f} {ly:.1f} Q{lx - 6:.1f} {ly + 20:.1f} {lx - 4:.1f} {PY_YUZ:.1f}" fill="none" stroke="{AQL_FON}" stroke-width="5" stroke-linecap="round" {s.korin((49, 58))}/>')
    oqim += ''.join(_halqa_suv(s, lx - 4, PY_YUZ + 2, t, t + 12, k=0.6, kalit=(t == 50)) for t in (50, 55))
    # C) gubka: suvdan olinadi, ikki marta siqiladi, tomchilar tushadi
    G0, G1 = (262, PY_YUZ + 2), (262, 156)
    GK = 1.5
    def gub_p(t):
        if t <= 68 or t >= 96:
            return G0
        if t < 74:
            u = silliq((t - 68) / 6)
        elif t < 90:
            u = 1
        else:
            u = 1 - silliq((t - 90) / 6)
        return (G0[0], G0[1] + (G1[1] - G0[1]) * u)
    gv = [0, 68, 70, 72, 74, 90, 92, 94, 96, 100]
    gub_st = s.yur(G0, {t: gub_p(t) for t in gv})
    siq = s.harakat(T('none'), {0: T('none'), 77: T('none'), 80: T('scale(1.12,0.66)'), 83: T('none'), 85: T('scale(1.12,0.66)'), 88: T('none'), 100: T('none')}, nuqta=(0, 0))
    gubka_q = f'<g {gub_st}>{_gubka(GK, siq)}</g>'
    yol_c = {0: (300, -70, 200), 62: (300, -70, 200)}
    yol_c.update({t: (gub_p(t)[0] + 4, gub_p(t)[1] - 22, 200) for t in gv if 68 <= t <= 96})
    yol_c.update({100: (300, -70, 200)})
    qol_c = _kaft_k(s, (300, -70, 200), dict(sorted(yol_c.items())), '')
    tom = ''
    for i, (dx, t) in enumerate(((-10, 80), (6, 81), (-2, 85), (12, 86), (-14, 87))):
        y0 = G1[1] + 14
        tom += (f'<ellipse cx="{G1[0] + dx}" cy="{y0}" rx="3.2" ry="4.4" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.4" '
                f'{s.harakat(O(0), {0: f"transform:translateY(0);{O(0)}", t - 0.5: f"transform:translateY(0);{O(0)}", t: f"transform:translateY(0);{O(1)}", t + 6: f"transform:translateY({PY_YUZ - y0:.0f}px);{O(1)}", t + 7: f"transform:translateY({PY_YUZ - y0:.0f}px);{O(0)}", 100: f"transform:translateY({PY_YUZ - y0:.0f}px);{O(0)}"}, ease="ease-in")}/>')
        tom += _halqa_suv(s, G1[0] + dx, PY_YUZ + 2, t + 6, t + 16, k=0.4)
    patnis = _patnis(px, py, eni=150, k=PY_K)
    # Qoʻl tepadan tushadi: rasm chetida tekis kesilmaydi, asta soʻnadi
    niqob = ('<linearGradient id="tpg" x2="0" y2="1"><stop offset=".08" stop-color="#000"/><stop offset=".25" stop-color="#fff"/></linearGradient>'
             '<mask id="tp" maskUnits="userSpaceOnUse" x="-60" y="-60" width="450" height="400"><rect x="-60" y="-60" width="450" height="400" fill="url(#tpg)"/></mask>')
    return s.svg(niqob + patnis + sachra + oqim + tom + piyola_q + gubka_q + f'<g mask="url(#tp)">{qol_a + qol_b + qol_c}</g>')


def _tomchi_b():
    return (f'<path d="M0 -15 Q11 -1 7 6 Q0 13 -7 6 Q-11 -1 0 -15 Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-3.5 1 Q-4 5 -1 7" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round"/>')


def _qor_b():
    nur = ''
    for g in (0, 60, 120):
        nur += (f'<g transform="rotate({g})"><path d="M0 -14 V14 M-4 -10 L0 -6 L4 -10 M-4 10 L0 6 L4 10" fill="none" stroke="{KUBIK}" '
                f'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return nur


def _stakan_b(tola):
    ich = (f'<path d="M-10.3 -8 L-8 12 H8 L10.3 -8 Z" fill="{AQL}" opacity="0.75"/>'
           f'<path d="M-7 -8 Q-3.5 -10.5 0 -8 Q3.5 -5.5 7 -8" fill="none" stroke="{OQ}" stroke-width="1.8" stroke-linecap="round"/>') if tola else ''
    return (f'<path d="M-11.5 -14 L-8 12 H8 L11.5 -14 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>{ich}'
            f'<path d="M-11.5 -14 L-8 12 H8 L11.5 -14" fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>')


PB_X, PB_ENI = 218, 90                       # toʻkish: patnis (ona tizzasida bola bilan)
PB_P = (PB_X + PB_ENI / 2 - 4, YER)          # agʻdarilish nuqtasi (oʻng past burchak)
PB_BUR = 30
PB_TESHIK = (304, 270)


def _pb_aylan(p, g):
    r = math.radians(g)
    dx, dy = p[0] - PB_P[0], p[1] - PB_P[1]
    return PB_P[0] + dx * math.cos(r) - dy * math.sin(r), PB_P[1] + dx * math.sin(r) + dy * math.cos(r)


@sahna('t_patnis', 3)
def t_patnis_3():
    """Chaqaloq kafti bilan suvni shapillatadi; ona har safar nomlaydi — pufakda: tomchi («Hoʻl»), qor
    uchquni («Sovuq»), toʻla va boʻsh stakan («Toʻla», «Boʻsh»). Oʻyin tugagach: ona chaqaloqni tizzasiga
    oladi va boʻsh qoʻli bilan patnisni agʻdarib, suvni darhol teshikka toʻkadi."""
    s = Sahna(12)
    # A) nomlash (0–54)
    ona, bola, fon = _patnis_sahna(s)
    urish = [8, 20, 32, 44]
    tep, teg = bola.mahalliy(200, 222), bola.mahalliy(196, YER - 21)
    yb = {0: 'dam', 4: tep}
    for t in urish:
        yb.update({t - 2: tep, t: teg, t + 3: tep})
    yb.update({52: 'dam', 100: 'dam'})
    bola.qol('ch', teg, yb, tomon='past')
    bola.qara(-3, 3).kul(8, 50).ogiz(10, 16)
    ona.qara(3, 2).gapir(8, 52, qadam=6).kul(0, 54, kalit=False)
    sach = ''.join(_tomchilar(s, 196, YER - 26, t, kalit=(t == 8)) + _halqa_suv(s, 194, YER - 18, t, t + 12, k=0.45) for t in urish)
    belgilar = (_tomchi_b(), _qor_b(), _stakan_b(True), _stakan_b(False))
    pufaklar = ''.join(pufak(150, 70, 58, 50, dum=(-30, 44), ich=b, style=s.pop(t + 1, t + 12, kalit=(i == 0)))
                       for i, (t, b) in enumerate(zip(urish, belgilar)))
    a_qism = f'<g {s.harakat(O(1), {0: O(1), 54: O(1), 58: O(0), 97: O(0), 100: O(1)}, ease="linear")}>' \
             f'{fon}{ona.chiz()}{bola.chiz(qolsiz=("ch",))}{_patnis(PT_X, eni=104)}{bola.qol_svg("ch")}{sach}</g>'
    # B) toʻkish (58–96)
    ona2, bola2 = tizzada(s, x=116, k=1.1, bk=0.74)
    bola2.qara(3, 3, {0: (1, 3), 62: (1, 3), 68: (4, 3), 100: (4, 3)}).qatlam('qosh_baland', (70, 82), kalit=False).kul(86, 96, kalit=False)
    ona2.qara(3, 3).kul(86, 96, kalit=False)

    def burchak(t):
        if t <= 66 or t >= 90:
            return 0
        if t < 74:
            return PB_BUR * silliq((t - 66) / 8)
        if t <= 84:
            return PB_BUR
        return PB_BUR * (1 - silliq((t - 84) / 6))
    vaqtlar = [0, 66] + list(range(68, 90, 2)) + [90, 100]
    bur = s.harakat(T('none'), {t: T(f'rotate({burchak(t):.2f}deg)') for t in vaqtlar}, nuqta=PB_P, ease='linear')
    tut = (PB_X - PB_ENI / 2 + 3, YER - 29)
    dam = ona2.sahnaga(8, -40)
    yol = {0: dam, 60: dam, 64: tut}
    yol.update({t: _pb_aylan(tut, burchak(t)) for t in vaqtlar if 66 <= t <= 90})
    yol.update({96: dam, 100: dam})
    ona2.qol('ong', dam, yol, sahnada=True)
    suv = s.harakat(O(1), {0: O(1), 70: O(1), 84: O(0), 97: O(0), 100: O(1)}, ease='linear')
    lab = _pb_aylan((PB_X + PB_ENI / 2, YER - 31), PB_BUR)
    tx, ty = PB_TESHIK
    d = f'M{lab[0]:.1f} {lab[1]:.1f} Q{lab[0] + 16:.1f} {lab[1] - 2:.1f} {tx - 2} {ty - 3}'
    oqim_st = s.mayin((72, 86), otish=3)
    oqish = s.harakat('stroke-dashoffset:0', {0: 'stroke-dashoffset:0', 100: 'stroke-dashoffset:-120'}, ease='linear', davom=1.2)
    oqim = (f'<g {oqim_st}><path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{AQL_FON}" stroke-width="5.5" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{OQ}" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 9" {oqish}/></g>')
    teshik = (f'<ellipse cx="{tx}" cy="{ty}" rx="15" ry="5" fill="{SIYOH}" opacity="0.85"/>'
              + ''.join(f'<path d="M{tx + dx} {ty - 3} V{ty + 3}" stroke="{OQ}" stroke-width="1.8" opacity="0.8"/>' for dx in (-7, -2, 3, 8)))
    b_qism = (f'<g {s.harakat(O(0), {0: O(0), 56: O(0), 60: O(1), 96: O(1), 99: O(0), 100: O(0)}, ease="linear")}>'
              f'{teshik}{tizzada_chiz(ona2, bola2, qolsiz=("ong",))}<g {bur}>{_patnis(PB_X, eni=PB_ENI, suv_st=suv)}</g>{oqim}{ona2.qol_svg("ong")}'
              f'{yurak(150, 112, 0.9, s.suz(86, 98, dx=4, dy=-16, kalit=False))}</g>')
    return s.svg(a_qism + pufaklar + b_qism)


# ---------------- j_video: Videoqoʻngʻiroq ----------------

VD_X, VD_K, VD_BK = 116, 1.2, 0.74
TL = (210, 126)                         # telefon markazi (ona oʻng qoʻlida, yuzlari balandligida, oʻng tomonda)
TL_W, TL_H = 54, 92


def _vd_tizza(s):
    ona, bola = tizzada(s, x=VD_X, k=VD_K, bk=VD_BK)
    ona.qara(4, 1)
    bola.qara(4, 0)
    return ona, bola


def _telefon(s, ekran, x=0, y=0, ochiq_st=''):
    """Telefon (ekrani bizga qaragan). ekran — ekran ichi, (0, 0) markaz atrofida, ekranga qirqiladi.
    ochiq_st: ekran yorugʻligi (soʻnsa — qora ekran)."""
    cid = s.yangi_id('tl')
    w, h = TL_W / 2, TL_H / 2
    return (f'<g transform="translate({x} {y})">'
            f'<rect x="{-w}" y="{-h}" width="{TL_W}" height="{TL_H}" rx="10" fill="{SIYOH}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<clipPath id="{cid}"><rect x="{-w + 4}" y="{-h + 8}" width="{TL_W - 8}" height="{TL_H - 16}" rx="5"/></clipPath>'
            f'<rect x="{-w + 4}" y="{-h + 8}" width="{TL_W - 8}" height="{TL_H - 16}" rx="5" fill="#2A3350"/>'
            f'<g {ochiq_st}><g clip-path="url(#{cid})">{ekran}</g></g>'
            f'<rect x="-7" y="{-h + 3}" width="14" height="2.4" rx="1.2" fill="#4A5578"/></g>')


def _dada(s, k=0.62):
    """Telefon ekranidagi dada (ekran markaziga nisbatan): koʻzi ekran oʻrtasidan sal yuqorida,
    yelkasi va koʻkragi koʻrinadi."""
    return Ota(s, 0, 114.5, k=k)


def _ekran(s, ota, ich_old=''):
    fon = f'<rect x="-30" y="-50" width="60" height="100" fill="{AQL_FON}"/>'
    oz = (f'<rect x="7" y="20" width="14" height="18" rx="2.5" fill="{QALB_FON}" stroke="{OQ}" stroke-width="1.4"/>'
          f'<circle cx="11.5" cy="27" r="3" fill="{TERI}"/><circle cx="17" cy="30" r="2.4" fill="{TERI}"/>')
    return fon + ota.chiz() + ich_old + oz


@sahna('j_video', 1)
def j_video_1():
    """Chaqaloq onaning tizzasida. Ona telefonni oʻz qoʻlida, ikkalasining oldida ushlab turibdi.
    Avval ekranda chaqiruv (dada surati atrofida halqalar), keyin dada chiqib jilmayadi; chaqaloq qarab
    jilmayadi. Telefon butun vaqt onaning qoʻlida."""
    s = Sahna(7)
    ona, bola = _vd_tizza(s)
    tut = ona.mahalliy(TL[0], TL[1] + TL_H / 2 - 4)
    ona.qol('ong', tut, tomon='past')
    ota = _dada(s)
    ota.kul(40, 100).qara(-2, 2)
    ota.qol('ong', (30, -150), {0: 'dam', 40: 'dam', 46: (30, -150), 50: (40, -158), 54: (30, -150), 58: (40, -158), 64: 'dam', 100: 'dam'}, tomon='tashqi')
    video = f'<g {s.harakat(O(1), {0: O(0), 34: O(0), 40: O(1), 96: O(1), 100: O(0)}, ease="linear")}>{_ekran(s, ota)}</g>'
    chaqir = (f'<g {s.harakat(O(0), {0: O(1), 34: O(1), 40: O(0), 96: O(0), 100: O(1)}, ease="linear")}>'
              f'<rect x="-30" y="-50" width="60" height="100" fill="#2A3350"/>'
              + ''.join(f'<circle r="15" fill="none" stroke="{AQL_FON}" stroke-width="2.4" '
                        f'{s.harakat(T("scale(1)"), {0: T("scale(1)") + ";opacity:0", t: T("scale(1)") + ";opacity:1", t + 12: T("scale(2)") + ";opacity:0", 100: T("scale(2)") + ";opacity:0"}, nuqta=(0, 0))}/>'
                        for t in (2, 14, 24))
              + f'<g transform="translate(0 0)">{ota_yuz(1.0)}</g>'
              + f'<circle cx="0" cy="30" r="7" fill="{UYCHA}" stroke="{OQ}" stroke-width="1.6"/></g>')
    tel = ona.kaftda('ong', _telefon(s, chaqir + video, 0, -TL_H / 2 + 4))
    bola.qara(4, 0, {0: (2, 2), 10: (4, 0), 100: (4, 0)}).qatlam('qosh_baland', (36, 52), kalit=False).kul(52, 96).qis(70)
    ona.kul(44, 96)
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=tel + ona.qol_svg('ong'))
                 + chaqna(s, [(TL[0] + 36, TL[1] - 52, 0.8)], 40, 60, kalit=True))


def _dada_ekran(s, ota):
    """Ekran ichi: fon, dada (qoʻllari yuzi ustidan chiziladi), oʻz-koʻrinish oynachasi."""
    fon = f'<rect x="-30" y="-50" width="60" height="100" fill="{AQL_FON}"/>'
    oz = (f'<rect x="7" y="20" width="14" height="18" rx="2.5" fill="{QALB_FON}" stroke="{OQ}" stroke-width="1.4"/>'
          f'<circle cx="11.5" cy="27" r="3" fill="{TERI}"/><circle cx="17" cy="30" r="2.4" fill="{TERI}"/>')
    return fon + ota.chiz(qolsiz=('ch', 'ong')) + ota.qol_svg('ch') + ota.qol_svg('ong') + oz


def _tel_belgi(style=''):
    """Telefon atrofidagi koʻrsatish halqasi (telefon koordinatasida)."""
    return (f'<rect x="{-TL_W / 2 - 7}" y="{-TL_H / 2 - 7}" width="{TL_W + 14}" height="{TL_H + 14}" rx="15" fill="none" '
            f'stroke="{QUYOSH}" stroke-width="4" {style}/>')


@sahna('j_video', 2)
def j_video_2():
    """Dada ekranda ku-ku oʻynaydi: kaftlari bilan yuzini yopadi, ochib kuladi (ikki marta), keyin
    qoʻshiq aytadi (notalar). Ona telefonni chaqaloqqa yaqinlashtirib koʻrsatadi va «Ana, dada!» deydi.
    Chaqaloq har ochilishda hayron boʻlib, kuladi."""
    s = Sahna(10)
    ona, bola = _vd_tizza(s)
    tut = ona.mahalliy(TL[0], TL[1] + TL_H / 2 - 4)
    yaqin_ = ona.mahalliy(TL[0] - 12, TL[1] + TL_H / 2 + 2)
    ona.qol('ong', yaqin_, {0: tut, 22: tut, 28: yaqin_, 42: yaqin_, 48: tut, 100: tut}, tomon='past')
    ota = _dada(s)
    yop = {'ch': (-9, -134), 'ong': (9, -134)}
    och = {'ch': (-30, -128), 'ong': (30, -128)}
    for yon in ('ch', 'ong'):
        ota.qol(yon, och[yon], {0: 'dam', 4: 'dam', 9: yop[yon], 17: yop[yon], 20: och[yon], 26: och[yon], 30: 'dam',
                                50: 'dam', 55: yop[yon], 63: yop[yon], 66: och[yon], 72: och[yon], 76: 'dam', 100: 'dam'}, tomon='past')
    ota.kul(20, 30).kul(66, 76).ogiz(20, 28).ogiz(66, 74).gapir(80, 98, qadam=6, kalit=False).qara(-2, 2)
    ekran = _dada_ekran(s, ota)
    belgi = _tel_belgi(s.mayin((26, 46)))
    tel = ona.kaftda('ong', f'<g transform="translate(0 {-TL_H / 2 + 4})">{belgi}</g>' + _telefon(s, ekran, 0, -TL_H / 2 + 4))
    ona.gapir(28, 42, qadam=7).kul(20, 30, kalit=False).kul(66, 80, kalit=False).qara(3, 1)
    bola.qara(4, 0).qatlam('qosh_baland', (16, 24), (62, 70), kalit=False).ogiz(22, 34).kul(22, 46).kul(68, 90, kalit=False).qis(56)
    notalar = (nota(TL[0] - 40, TL[1] - 30, 1.0, s.suz(80, 96, dx=-8, dy=-22, kalit=False))
               + nota(TL[0] + 30, TL[1] - 46, 0.9, s.suz(86, 100, dx=6, dy=-20, kalit=False), rang=QUYOSH, juft=True))
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=tel + ona.qol_svg('ong'))
                 + gap(ona, 1, style=s.mayin((26, 44)), k=0.7) + notalar
                 + chaqna(s, [(TL[0] + 34, TL[1] - 56, 0.7)], 20, 32, kalit=True))


@sahna('j_video', 3)
def j_video_3():
    """Xayrlashuv: dada ekranda qoʻl silkitadi, ona ham, chaqaloq ham qoʻl silkitib «Xayr!» deydi.
    Keyin ekran oʻchadi, ona telefonni pastga qoʻyib, chaqaloqni ikki qoʻli bilan quchoqlaydi (yurak)."""
    s = Sahna(9)
    ona, bola = _vd_tizza(s)
    tut = ona.mahalliy(TL[0], TL[1] + TL_H / 2 - 4)
    past = ona.mahalliy(TL[0] - 12, TL[1] + 82)            # ekran oʻchgach, telefon pastga tushadi va olib qoʻyiladi
    ona.qol('ong', tut, {0: tut, 62: tut, 72: past, 78: past, 86: (6, -40), 96: (6, -40), 100: tut}, tomon='past')
    # ona chap qoʻli quchoqdan chiqib silkitadi
    sil = (-46, -104)
    yc = {0: (-6, -34), 8: (-6, -34), 14: sil}
    for i in range(5):
        yc[18 + i * 7], yc[21.5 + i * 7] = (sil[0] - 7, sil[1] + 2), (sil[0] + 7, sil[1] - 2)
    yc.update({56: sil, 62: (-6, -34), 100: (-6, -34)})
    ona.qol('ch', sil, yc, tomon='tashqi')
    # chaqaloq oʻng qoʻli silkitadi
    bs = (30, -66)                                          # yuzidan oʻngda, yonogʻi balandligida
    yb = {0: 'dam', 10: 'dam', 16: bs}
    for i in range(5):
        yb[19 + i * 7], yb[22.5 + i * 7] = (bs[0] + 5, bs[1] - 2), (bs[0] - 3, bs[1] + 2)
    yb.update({56: bs, 62: 'dam', 100: 'dam'})
    bola.qol('ong', bs, yb)
    ota = _dada(s)
    ds = (34, -150)
    yo = {0: 'dam', 6: 'dam', 12: ds}
    for i in range(5):
        yo[16 + i * 7], yo[19.5 + i * 7] = (ds[0] + 6, ds[1] - 4), (ds[0] - 4, ds[1] + 2)
    yo.update({54: ds, 58: 'dam', 100: 'dam'})
    ota.qol('ong', ds, yo, tomon='tashqi').kul(12, 56).gapir(14, 30, qadam=6, kalit=False).qara(-2, 2)
    ekran = _dada_ekran(s, ota)
    ochiq = s.harakat(O(1), {0: O(1), 58: O(1), 64: O(0), 97: O(0), 100: O(1)}, ease='linear')
    tel_st = s.harakat(O(1), {0: O(1), 72: O(1), 78: O(0), 97: O(0), 100: O(1)}, ease='linear')
    tel = f'<g {tel_st}>{ona.kaftda("ong", _telefon(s, ekran, 0, -TL_H / 2 + 4, ochiq_st=ochiq))}</g>'
    ona.gapir(16, 30, qadam=7).kul(32, 58, kalit=False).kul(84, 98, kalit=False).qara(3, 1, {0: (3, 1), 80: (3, 1), 84: (1, 4), 100: (1, 4)})
    bola.qara(4, 0, {0: (4, 0), 80: (4, 0), 84: (0, -3), 100: (0, -3)}).gapir(20, 30, qadam=5, kalit=False).kul(18, 56).kul(84, 98, kalit=False)
    bx, by = ona.sahnaga(*bola.sahnaga(*bola.yuz_nuqta('tepa')))
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=tel + ona.qol_svg('ong'))
                 + gap(ona, -1, style=s.mayin((14, 32)), k=0.7)
                 + yurak(bx + 30, by - 4, 1.0, s.suz(84, 100, dx=4, dy=-18, kalit=False))
                 + chaqna(s, [(TL[0] + 34, TL[1] - 56, 0.7)], 16, 40, kalit=True))
