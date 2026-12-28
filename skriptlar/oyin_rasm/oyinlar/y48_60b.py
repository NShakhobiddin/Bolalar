"""17-guruh: tadqiqotdan qoʻshilgan 4–5 yoshli oʻyinlar: a_tarifla, a_avval_keyin, t_katak, a_son_sakra, q_qahramon,
a_teskari, a_kim_kop.
Bola 4–5 yoshda: `Ogil` (sariq kiyimda). Stol oʻyinlarida ona va bola stol ortida (yaqin kadr, 16-guruhdagidek)."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..yuzcha import bola_yuz
from ..joylashuv import *
from .y12_24 import _sorov_belgi, _chizish, _mum, _qalam_yoli, _ochir, MUM_UCH, _strelka
from .y24_36 import _gap, _yetkaz, _hovli, _quyosh
from .y12_18b import _qolda
from .y18_24b import _korin_sikl, _halqa
from .y36_48 import _chizgi_vaqti, _qalam_orasi, _koz_ostida, _sy_stol, _raqam, _lavha, _mini_odamcha, _almash_belgi, _TizzaliOgil, _belgi_tasdiq, _qh_xona
from .y36_48b import _st_odamlar, _yol, _tash, ST_DAM, _his, _skotch
from .y48_60 import _bola, _quyon_yuz, _oylash


def _iyak(odam, yon):
    """Oʻylaganda qoʻl iyakda (qoʻl koordinatasida)."""
    x, y = odam.yuz_nuqta('ogiz')
    return (x + (-4 if yon == 'ch' else 4), y + 16)


def _oyla(odam, yon, a, b, dam='dam'):
    """a..b oraligʻida qoʻl iyakda: yol qoʻshimcha sifatida qaytadi."""
    i = _iyak(odam, yon)
    return {a - 3: dam, a + 1: i, b - 1: i, b + 3: dam}


def _yuz_doira(ifoda, r=15, rang=OQ):
    """Pufak uchun: doirali yuz (his-tuygʻu)."""
    return f'<circle r="{r}" fill="{rang}" stroke="{SIYOH}" stroke-width="2"/>{_his(ifoda)}'


# ---------------- a_tarifla: Taʼrifla — topay ----------------
# Stol ustida qopcha (bola oldida). Narsa stol ostida — bolaning tizzasida — yashirinadi.

TF_QOP = (194, 240)                 # qopcha (pastki oʻrtasi)


def _qopcha(x, y, rang=TANA, k=1.0):
    """Ogʻzi bogʻichli matoli qopcha: (x, y) — tagining oʻrtasi."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-22 0 Q-30 -20 -14 -34 L-10 -38 H10 L14 -34 Q30 -20 22 0 Q0 6 -22 0 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="M-12 -36 Q-16 -44 -8 -46 M12 -36 Q16 -44 8 -46" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M-13 -33 Q0 -29 13 -33" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M-12 -18 Q-4 -12 4 -20" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round" opacity="0.4"/></g>')


def _koptok(r=11):
    """Qizil koptok (oq yoʻl bilan): (0, 0) — markaz."""
    return (f'<circle r="{r}" fill="{ANOR}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<path d="M{-r} 0 Q0 {r * 0.55:.1f} {r} 0" fill="none" stroke="{OQ}" stroke-width="2.4"/>'
            f'<path d="M{-r * 0.4:.1f} {-r * 0.55:.1f} Q{-r * 0.15:.1f} {-r * 0.75:.1f} {r * 0.15:.1f} {-r * 0.7:.1f}" fill="none" stroke="{OQ}" stroke-width="1.8" stroke-linecap="round" opacity="0.8"/>')


def _banan(k=1.0):
    """Sariq banan: (0, 0) — markaz."""
    return (f'<g transform="scale({k})"><path d="M-16 -8 Q-12 10 6 10 Q14 9 17 4 Q8 6 0 2 Q-9 -2 -12 -10 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-12 -10 L-15 -13" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M-9 -2 Q-2 6 10 6" fill="none" stroke="{SIYOH}" stroke-width="1.2" opacity="0.4"/></g>')


def _rang_dogi(rang):
    """Rang (taʼrifdagi «rangi»): boʻyoq dogʻi."""
    return f'<path d="M-11 -2 Q-12 -11 -2 -11 Q6 -13 10 -6 Q14 2 8 8 Q0 13 -7 9 Q-13 6 -11 -2 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'


def _olcham_belgi(w=22, ich=''):
    """Kattaligi: ikki tomonga strelka (oʻrtada shakl)."""
    h = w / 2
    return (ich + f'<path d="M{-h} 13 H{h} M{-h + 4} 9 L{-h} 13 L{-h + 4} 17 M{h - 4} 9 L{h} 13 L{h - 4} 17" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')


def _tepish_belgi():
    """Nima uchun kerak: oʻynash — yugurayotgan bolacha va koptok."""
    return f'<g transform="translate(-6 -2)">{_mini_odamcha()}</g><g transform="translate(13 10)">{_koptok(5)}</g>'


def _tf_qoplar():
    return _qopcha(*TF_QOP)


@sahna('a_tarifla', 1)
def a_tarifla_1():
    """Ona kaftlari bilan koʻzini yumadi. Bola qopchaga qoʻl solib, qizil koptokni oladi, unga qarab jilmayadi va
    stol ostiga — tizzasiga yashiradi. Ona koʻzini ochadi: «Tayyormi?» (pufakda soʻroq)."""
    s = Sahna(11)
    ona, bola = _st_odamlar(s)
    ch_k, ong_k = (-9, -124), (9, -124)
    for yon, kz in (('ch', ch_k), ('ong', ong_k)):
        dam = ona.mahalliy(*ST_DAM['ona'][yon])
        ona.qol(yon, kz, {0: dam, 4: dam, 10: kz, 72: kz, 78: dam, 100: dam}, tomon='past')
    ona.qara(8, 8, {0: (8, 8), 74: (8, 8), 78: (10, 3), 100: (10, 3)}).kul(0, 4, 82, 100).qatlam('koz_yumuq', (8, 76), kalit=False)
    ona.gapir(80, 90, qadam=4, kalit=False)
    og = (TF_QOP[0], TF_QOP[1] - 40)
    ich = (TF_QOP[0] + 2, TF_QOP[1] - 26)
    ust = (TF_QOP[0] - 4, 160)
    tiz = (TF_QOP[0] - 18, 292)
    _yol(bola, 'ch', 'dam', {0: 'dam', 12: 'dam', 18: og, 21: ich, 25: (ich[0] - 4, ich[1] + 2), 29: ich, 33: og, 38: ust, 48: ust,
                             56: tiz, 92: tiz, 98: 'dam', 100: 'dam'})
    bola.qara(-6, 8, {0: (-6, 8), 34: (-6, 8), 38: (-4, -2), 48: (-4, -2), 52: (-10, 4), 100: (-10, 4)})
    bola.kul(36, 50).qis(40).qatlam('qosh_baland', (36, 48), kalit=False)
    bola.qatlam('ogiz_o', (52, 68), kalit=False).kul(68, 100)
    top_ = _qolda(s, bola, 'ch', _koptok(), ofset=(-2, -8))
    top_ = f'<g {s.korin((30, 60), kalit=False)}>{top_}</g>'
    return s.svg(ona.chiz(qolsiz=('ch', 'ong')) + bola.chiz(qolsiz=('ch',)) + top_ + bola.qol_svg('ch') + _sy_stol() + _tf_qoplar()
                 + ona.qol_svg('ch') + ona.qol_svg('ong')
                 + pufak(132, 52, 52, 46, dum=(-24, 40), ich=_sorov_belgi(0, 0, 1.4), style=s.mayin((80, 98)))
                 + chaqna(s, [(150, 150, 0.5)], 40, 50))


@sahna('a_tarifla', 2)
def a_tarifla_2():
    """Bola nomini aytmay taʼriflaydi — pufagida birin-ketin: qizil dogʻ (rangi), qoʻllarini yoyib koʻrsatgan kattaligi
    (dumaloq va strelka), nima uchun kerakligi (yugurib oʻynayotgan bolacha va koptok). Ona oʻylab, topadi — pufagida
    koptok; bola koptokni stol ostidan chiqarib koʻrsatadi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    bola.gapir(6, 66, qadam=6, kalit=False)
    ch_ol, ong_ol = (-40, -104), (40, -104)
    tiz_ch, tiz_ong = _koz_ostida(bola, 'ch', (184, 290)), _koz_ostida(bola, 'ong', (246, 290))
    kot = (TF_QOP[0] - 6, 176)
    bola.qol('ch', bola.mahalliy(*kot), {0: tiz_ch, 26: tiz_ch, 30: ch_ol, 44: ch_ol, 48: tiz_ch, 80: tiz_ch, 86: _koz_ostida(bola, 'ch', kot),
                                          98: _koz_ostida(bola, 'ch', kot), 100: tiz_ch}, tomon='past')
    bola.qol('ong', tiz_ong, {0: tiz_ong, 26: tiz_ong, 30: ong_ol, 44: ong_ol, 48: tiz_ong, 100: tiz_ong}, tomon='past')
    bola.qara(-8, 4).kul(0, 99).qis(70)
    dam = _koz_ostida(ona, 'ong', ST_DAM['ona']['ong'])
    ona.qol('ong', dam, {0: dam, **_oyla(ona, 'ong', 54, 72, dam), 100: dam}, tomon='past')
    ona.qara(8, 6, {0: (8, 6), 54: (8, 6), 57: (6, -4), 72: (6, -4), 75: (8, 6), 100: (8, 6)}).kul(76, 100).qatlam('qosh_baland', (54, 72), kalit=False)
    ona.gapir(74, 84, qadam=4, kalit=False)
    top_ = f'<g {s.korin((84, 99.98))}>{_qolda(s, bola, "ch", _koptok(), ofset=(-2, -8))}</g>'
    dumaloq = f'<circle r="7" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
    ich = _gap(f'<g {s.pop(6, 97)}>{_rang_dogi(ANOR)}</g>', f'<g {s.pop(28, 97)}>{_olcham_belgi(24, dumaloq)}</g>',
               f'<g {s.pop(48, 97)}>{_tepish_belgi()}</g>', oraliq=34)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz() + top_ + _sy_stol() + _tf_qoplar() + ona.qol_svg('ong')
                 + pufak(228, 50, 118, 52, dum=(-14, 52), ich=ich, style=s.mayin((4, 97)))
                 + pufak(84, 46, 52, 46, dum=(-20, 42), ich=_koptok(13), style=s.mayin((74, 97)))
                 + chaqna(s, [(178, 150, 0.7), (214, 140, 0.6)], 86, 98))


@sahna('a_tarifla', 3)
def a_tarifla_3():
    """Rollar almashadi (tepada almashish belgisi): endi ona narsani yashirgan, taʼriflaydi — sariq dogʻ, uzun shakl,
    yeyiladigan narsa (piyola va qoshiq). Bola iyagini ushlab oʻylaydi, topadi — pufagida banan; ona bananni
    stol ostidan chiqaradi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    ona.gapir(14, 62, qadam=6, kalit=False).qara(8, 6).kul(0, 99)
    tiz = _koz_ostida(ona, 'ong', (116, 290))
    kot = (128, 172)
    ona.qol('ong', ona.mahalliy(*kot), {0: tiz, 80: tiz, 86: _koz_ostida(ona, 'ong', kot), 98: _koz_ostida(ona, 'ong', kot), 100: tiz}, tomon='past')
    ona.qol('ch', ona.mahalliy(*ST_DAM['ona']['ch']))
    dam = _koz_ostida(bola, 'ch', ST_DAM['bola']['ch'])
    bola.qol('ch', dam, {0: dam, **_oyla(bola, 'ch', 62, 76, dam), 100: dam}, tomon='past')
    bola.qara(-8, 4, {0: (-8, 4), 62: (-8, 4), 65: (-4, -4), 76: (-4, -4), 79: (-8, 4), 100: (-8, 4)}).qatlam('qosh_baland', (62, 76), kalit=False)
    bola.gapir(76, 86, qadam=4, kalit=False).kul(0, 60, 84, 100)
    banan = f'<g {s.korin((84, 99.98))}>{_qolda(s, ona, "ong", _banan(1.5), ofset=(6, -12))}</g>'
    uzun = f'<rect x="-12" y="-4" width="24" height="8" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
    yeyish = f'<g transform="translate(0 2)">{narsa("ovqat", 0, 0, 30)}</g>'
    ich = _gap(f'<g {s.pop(14, 97)}>{_rang_dogi(QUYOSH)}</g>', f'<g {s.pop(30, 97)}>{_olcham_belgi(28, uzun)}</g>',
               f'<g {s.pop(46, 97)}>{yeyish}</g>', oraliq=36)
    almash = f'<g transform="translate(165 34)"><g {s.pop(0, 16)}>{_almash_belgi(1.0)}</g></g>'
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + banan + ona.qol_svg('ong') + _sy_stol() + _tf_qoplar()
                 + bola.qol_svg('ch') + almash
                 + pufak(104, 50, 122, 52, dum=(-24, 52), ich=ich, style=s.mayin((12, 97)))
                 + pufak(256, 48, 54, 46, dum=(-10, 44), ich=_banan(1.0), style=s.mayin((76, 97)))
                 + chaqna(s, [(110, 150, 0.7), (150, 140, 0.6)], 86, 98))


# ---------------- a_kim_kop: Kimniki koʻp? ----------------
# Uyda yasalgan kartalar: tepada raqam, ostida shuncha nuqta. Orqasi koʻk (Aql). Ona kartalarni ikkiga boʻladi.

KK_DECK = (150, 230)
KK_ONA_P, KK_ONA_O = (92, 242), (140, 236)        # ona: dasta va ochilgan karta
KK_BOLA_P, KK_BOLA_O = (254, 244), (204, 236)     # bola: dasta va ochilgan karta
KK_YUT = (298, 228)                               # bola yutgan kartalar


def _kk_nuqtalar(son, r=2.3):
    qator = [min(son, 5), max(son - 5, 0)]
    nat = ''
    for j, m in enumerate(qator):
        for i in range(m):
            nat += f'<circle cx="{(i - (m - 1) / 2) * 5.4:.1f}" cy="{6 + j * 6.4:.1f}" r="{r}" fill="{ANOR}"/>'
    return nat


def _kk_yuz(son):
    """Karta yuzi: (0, 0) — markaz, 30x40."""
    return (f'<rect x="-15" y="-20" width="30" height="40" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            + _raqam(son, 0, -9, 13, eni=2.4) + _kk_nuqtalar(son))


def _kk_orqa():
    return (f'<rect x="-15" y="-20" width="30" height="40" rx="4" fill="{AQL}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<rect x="-10" y="-15" width="20" height="30" rx="2.5" fill="none" stroke="{OQ}" stroke-width="1.6" opacity="0.8"/>'
            f'<circle r="4" fill="{OQ}" opacity="0.8"/>')


def _kk_dasta(x, y, soni):
    return ''.join(f'<g transform="translate({x - i * 1.2:.1f} {y - i * 1.6:.1f})">{_kk_orqa()}</g>' for i in range(soni))


def _kk_ochish(s, son, yol, a, b, kalit_yuz=True):
    """Karta yoʻl boʻylab yuradi va a..b oraligʻida aylanib ochiladi (orqasi -> yuzi)."""
    m = (a + b) / 2
    ayl = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), a: T('scaleX(1)'), m: T('scaleX(0.05)'), b: T('scaleX(1)'), 100: T('scaleX(1)')})
    orqa = f'<g {s.korin((0, m), kalit=not kalit_yuz)}>{_kk_orqa()}</g>'
    yuz = f'<g {s.korin((m, 99.98), kalit=kalit_yuz)}>{_kk_yuz(son)}</g>'
    return f'<g {s.yur(yol[max(yol)], yol)}><g {ayl}>{orqa}{yuz}</g></g>'


def _katta(k=1.0):
    """«Koʻp» belgisi (>)."""
    return (f'<g transform="scale({k})"><path d="M-6 -9 L7 0 L-6 9" fill="none" stroke="{SIYOH}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></g>')


@sahna('a_kim_kop', 1)
def a_kim_kop_1():
    """Ona kartalar dastasini birma-bir ikkiga boʻladi: bittasi oʻziga, bittasi bolaga. Keyin ikkalasi oʻz dastasidan
    bittadan kartani olib ochadi: onada 5, bolada 8."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    kart = ''
    vaqt = [(6 + 7 * i, 11 + 7 * i) for i in range(6)]
    oq = {0: 'dam', 3: (KK_DECK[0], KK_DECK[1] - 6)}
    for i, (a, b) in enumerate(vaqt):
        D = (KK_DECK[0] - i * 1.2, KK_DECK[1] - (5 - i) * 1.6)
        P = KK_ONA_P if i % 2 == 0 else KK_BOLA_P
        P = (P[0] - (i // 2) * 1.2, P[1] - (i // 2) * 1.6)
        oq[a] = (D[0], D[1] - 6)
        oq[a + 2.5] = (D[0] + (-10 if i % 2 == 0 else 10), D[1] - 4)
        yol = {0: D, a: D, b: P, 100: P}
        if i == 4:
            yol = {0: D, a: D, b: P, 58: P, 63: (P[0] + 10, P[1] - 22), 70: KK_ONA_O, 100: KK_ONA_O}
            kart += _kk_ochish(s, 5, yol, 62, 70)
        elif i == 5:
            yol = {0: D, a: D, b: P, 66: P, 71: (P[0] - 10, P[1] - 22), 78: KK_BOLA_O, 100: KK_BOLA_O}
            kart += _kk_ochish(s, 8, yol, 70, 78)
        else:
            kart += f'<g {s.yur(P, yol)}>{_kk_orqa()}</g>'
    oq[50] = (KK_DECK[0], KK_DECK[1] - 6)
    oq.update({54: 'dam', 56: (KK_ONA_P[0] + 2, KK_ONA_P[1] - 8), 58: (KK_ONA_P[0] + 2, KK_ONA_P[1] - 8),
               63: (KK_ONA_P[0] + 12, KK_ONA_P[1] - 30), 70: (KK_ONA_O[0], KK_ONA_O[1] - 8), 74: (KK_ONA_O[0], KK_ONA_O[1] - 8),
               80: 'dam', 100: 'dam'})
    _yol(ona, 'ong', 'dam', oq)
    _yol(bola, 'ong', 'dam', {0: 'dam', 60: 'dam', 64: (KK_BOLA_P[0] - 2, KK_BOLA_P[1] - 8), 66: (KK_BOLA_P[0] - 2, KK_BOLA_P[1] - 8),
                              71: (KK_BOLA_P[0] - 12, KK_BOLA_P[1] - 30), 78: (KK_BOLA_O[0], KK_BOLA_O[1] - 8),
                              82: (KK_BOLA_O[0], KK_BOLA_O[1] - 8), 88: 'dam', 100: 'dam'})
    ona.qara(8, 8).kul(0, 99).gapir(6, 46, qadam=7, kalit=False)
    bola.qara(-6, 8, {0: (-8, 6), 50: (-6, 8), 84: (-3, 8), 100: (-3, 8)}).kul(0, 99).qis(30)
    bola.qatlam('ogiz_ochiq', (80, 94), kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + _sy_stol()
                 + f'<g {_korin_sikl(s)}>{kart}</g>' + ona.qol_svg('ong') + bola.qol_svg('ong')
                 + chaqna(s, [(KK_BOLA_O[0] + 14, KK_BOLA_O[1] - 26, 0.6)], 80, 94))


def _kk_stol_holat():
    """2–3-sahna: dastalar (2 tadan) va ochilgan kartalar."""
    return _kk_dasta(*KK_ONA_P, 2) + _kk_dasta(*KK_BOLA_P, 2)


@sahna('a_kim_kop', 2)
def a_kim_kop_2():
    """Kattaroq son ikkala kartani oladi: 8 atrofida sariq halqa. Bola onaning 5 kartasini oʻz kartasi ustiga suradi,
    keyin ikkalasini yonidagi yutuq dastasiga qoʻyadi. Ona jilmayib bosh irgʻaydi."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    Y = (KK_YUT[0], KK_YUT[1])
    B2 = (KK_BOLA_O[0] - 3, KK_BOLA_O[1] - 4)
    besh = {0: KK_ONA_O, 26: KK_ONA_O, 38: B2, 50: B2, 62: (Y[0] - 3, Y[1] - 4), 100: (Y[0] - 3, Y[1] - 4)}
    sakkiz = {0: KK_BOLA_O, 50: KK_BOLA_O, 62: Y, 100: Y}
    karta = (f'<g {s.yur(Y, sakkiz)}>{_kk_yuz(8)}</g>' + f'<g {s.yur(besh[100], besh)}>{_kk_yuz(5)}</g>')
    tut = lambda P: (P[0], P[1] - 8)
    _yol(bola, 'ch', 'dam', {0: 'dam', 20: 'dam', 26: tut(KK_ONA_O), 38: tut(B2), 44: 'dam', 100: 'dam'})
    _yol(bola, 'ong', 'dam', {0: 'dam', 44: 'dam', 50: tut(KK_BOLA_O), 62: tut(Y), 66: tut(Y), 72: 'dam', 100: 'dam'})
    bola.qara(-6, 8, {0: (-4, 8), 20: (-8, 8), 44: (-2, 8), 100: (2, 8)}).kul(0, 99).qatlam('ogiz_ochiq', (4, 16), kalit=False)
    ona.qara(8, 8, {0: (8, 8), 60: (10, 6), 100: (10, 6)}).kul(0, 99).gapir(66, 76, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 66: 0, 69: 5, 72: 0, 75: 5, 78: 0, 100: 0})
    halqa = _halqa(KK_BOLA_O[0], KK_BOLA_O[1], 24, 30, s.mayin((2, 24), kalit=False))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _kk_stol_holat() + halqa
                 + f'<g {_korin_sikl(s)}>{karta}</g>' + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(KK_BOLA_O[0] + 18, KK_BOLA_O[1] - 30, 0.7), (KK_BOLA_O[0] - 16, KK_BOLA_O[1] - 34, 0.6)], 4, 20)
                 + chaqna(s, [(Y[0] - 4, Y[1] - 34, 0.6)], 64, 78))


@sahna('a_kim_kop', 3)
def a_kim_kop_3():
    """Ovoz chiqarib solishtiring: bola avval oʻz kartasini (8), keyin onanikini (5) koʻrsatib aytadi — pufagida
    8, «koʻp» belgisi va 5. Ona bosh irgʻab tasdiqlaydi (pufakda yashil belgi)."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    tut = lambda P: (P[0] + 2, P[1] - 16)
    _yol(bola, 'ch', 'dam', {0: 'dam', 6: tut(KK_BOLA_O), 22: tut(KK_BOLA_O), 28: tut(KK_ONA_O), 46: tut(KK_ONA_O), 52: 'dam', 100: 'dam'})
    bola.gapir(8, 50, qadam=6, kalit=False).qara(-6, 8, {0: (-4, 8), 24: (-4, 8), 28: (-10, 8), 50: (-10, 8), 56: (-8, 2), 100: (-8, 2)})
    bola.kul(0, 99)
    ona.qara(8, 8, {0: (8, 8), 54: (8, 8), 58: (9, 2), 100: (9, 2)}).kul(0, 99).gapir(60, 70, qadam=4, kalit=False)
    ona.bosh(0, {0: 0, 60: 0, 63: 5, 66: 0, 69: 5, 72: 0, 100: 0})
    yorit = (_halqa(KK_BOLA_O[0], KK_BOLA_O[1], 22, 28, s.mayin((6, 26), kalit=False))
             + _halqa(KK_ONA_O[0], KK_ONA_O[1], 22, 28, s.mayin((28, 48), kalit=False)))
    kichik = lambda son: f'<g transform="scale(0.78)">{_kk_yuz(son)}</g>'
    ich = _gap(f'<g {s.pop(8, 97)}>{kichik(8)}</g>', f'<g {s.pop(20, 97)}>{_katta(1.0)}</g>', f'<g {s.pop(30, 97)}>{kichik(5)}</g>', oraliq=30)
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch',)) + _sy_stol() + _kk_stol_holat()
                 + f'<g transform="translate({KK_ONA_O[0]} {KK_ONA_O[1]})">{_kk_yuz(5)}</g>'
                 + f'<g transform="translate({KK_BOLA_O[0]} {KK_BOLA_O[1]})">{_kk_yuz(8)}</g>' + yorit + bola.qol_svg('ch')
                 + pufak(236, 50, 106, 56, dum=(-14, 52), ich=ich, style=s.mayin((6, 97)))
                 + pufak(92, 50, 50, 44, dum=(-22, 42), ich=_belgi_tasdiq(1.4), style=s.mayin((58, 97)))
                 + chaqna(s, [(176, 150, 0.6)], 64, 80))


# ---------------- a_avval_keyin: Avval, keyin, oxirida ----------------
# Voqea uch rasmda: urugʻ yerda — nihol chiqdi — gul ochildi. Ona tez chizadi (qora qalam), keyin rasmlar rangli.

AK_O = [108, 150, 192]               # ona chizgan joylar (x)
AK_B = [176, 214, 252]               # bola oldidagi joylar (x)
AK_Y = 240
AK_TUR = ('urug', 'nihol', 'gul')


def _ak_varaq():
    return f'<rect x="-18" y="-22" width="36" height="44" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'


def _ak_rasm(tur):
    """Varaqdagi rangli rasm: (0, 0) — varaq markazi."""
    q = f'stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"'
    yer = f'<path d="M-14 13 Q-6 8 0 8 Q6 8 14 13 Z" fill="{TANA}" {q}/>'
    if tur == 'urug':
        return yer + f'<ellipse cx="0" cy="5" rx="3.4" ry="2.4" fill="{TANA}" {q}/>'
    barg = lambda y, k: (f'<path d="M0 {y} Q-9 {y - 7} -11 {y - 2} Q-6 {y + 3} 0 {y} Z" fill="{MUHIT}" {q}/>'
                         f'<path d="M0 {y} Q9 {y - 7} 11 {y - 2} Q6 {y + 3} 0 {y} Z" fill="{MUHIT}" {q}/>') if k else ''
    if tur == 'nihol':
        return yer + f'<path d="M0 9 V-2" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round"/>' + barg(-2, 1)
    gul = ''.join(f'<circle cx="{4.6 * math.cos(math.radians(a)):.1f}" cy="{-12 + 4.6 * math.sin(math.radians(a)):.1f}" r="3.4" fill="{PUSHTI}" {q}/>' for a in range(0, 360, 72))
    return (yer + f'<path d="M0 9 V-10" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round"/>' + barg(3, 1) + gul
            + f'<circle cx="0" cy="-12" r="2.6" fill="{QUYOSH}" {q}/>')


def _ak_karta(tur, style=''):
    return f'<g {style}>{_ak_varaq()}{_ak_rasm(tur)}</g>'


def _ak_chiziqlar(tur, cx, cy):
    """Qalam bilan chiziladigan chizgʻilar (sahnada): [nuqtalar, yopiq]."""
    yer = ([(cx - 14, cy + 12), (cx - 6, cy + 8.5), (cx + 6, cy + 8.5), (cx + 14, cy + 12)], False)
    if tur == 'urug':
        return [yer, ([(cx + 3.4 * math.cos(math.radians(a)), cy + 5 + 2.4 * math.sin(math.radians(a))) for a in range(0, 360, 45)], True)]
    if tur == 'nihol':
        return [yer, ([(cx, cy + 9), (cx, cy - 2)], False), ([(cx, cy - 2), (cx - 8, cy - 8), (cx - 11, cy - 4), (cx - 5, cy), (cx, cy - 2)], False),
                ([(cx, cy - 2), (cx + 8, cy - 8), (cx + 11, cy - 4), (cx + 5, cy), (cx, cy - 2)], False)]
    return [yer, ([(cx, cy + 9), (cx, cy - 10)], False),
            ([(cx + 6 * math.cos(math.radians(a)), cy - 12 + 6 * math.sin(math.radians(a))) for a in range(0, 360, 40)], True)]


@sahna('a_avval_keyin', 1)
def a_avval_keyin_1():
    """Ertakdan keyin ona uch varaqqa tez rasm chizadi: avval yerdagi urugʻ, keyin chiqqan nihol, oxirida ochilgan gul.
    Har rasm chizilgach rangga kiradi. Bola qiziqib kuzatadi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    svg, yol = '', {0: 'dam'}
    for i, tur in enumerate(AK_TUR):
        cx, cy = AK_O[i], AK_Y
        svg += f'<g transform="translate({cx} {cy})">{_ak_varaq()}</g>'
        qism = _ak_chiziqlar(tur, cx, cy)
        a = 4 + i * 30
        chizgilar = [_chizish(s, nuq, t0, t1, rang=SIYOH, eni=2, yopiq=yopiq) for (nuq, yopiq), (t0, t1) in zip(qism, _chizgi_vaqti(qism, a, a + 22))]
        vaqtlar = [v for _, v in chizgilar]
        for (chiz, vaqt), (oldin, _) in zip(chizgilar, _qalam_orasi(vaqtlar)):
            p0 = vaqt[0][1]
            svg += chiz
            yol.update(_qalam_yoli(vaqt, [(oldin, (p0[0] - MUM_UCH[0], p0[1] - MUM_UCH[1] - 6))], []))
        svg += f'<g transform="translate({cx} {cy})"><g {s.mayin((a + 23, 99), otish=3)}>{_ak_rasm(tur)}</g></g>'
        yol[a + 25] = (cx + 14, cy - 26)
    yol[96], yol[100] = 'dam', 'dam'
    _yol(ona, 'ong', 'dam', yol)
    qalam = _qolda(s, ona, 'ong', _mum(SIYOH))
    ona.qara(8, 8).kul(0, 99)
    bola.qara(-8, 8, {0: (-10, 6), 30: (-9, 7), 62: (-7, 8), 100: (-7, 8)}).kul(0, 99).qis(40, 70)
    bola.qatlam('qosh_baland', (14, 30), kalit=False).qatlam('ogiz_o', (80, 92), kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz() + _sy_stol() + f'<g {_ochir(s, 96, 99)}>{svg}</g>'
                 + ona.qol_svg('ong') + qalam + chaqna(s, [(AK_O[2] + 20, AK_Y - 30, 0.6)], 84, 96))


@sahna('a_avval_keyin', 2)
def a_avval_keyin_2():
    """Ona varaqlarni yigʻib aralashtiradi va bola oldiga tartibsiz qoʻyadi: gul, urugʻ, nihol. Bola avval urugʻni
    boshiga oʻtkazadi, keyin nihollini oʻrtaga — gul oxirga suriladi. Tartib tiklangach, uchalasi atrofida halqa."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    M = (150, AK_Y)
    B = {t: (x, AK_Y) for t, x in zip(AK_TUR, AK_B)}
    yol = {
        'urug': {0: (AK_O[0], AK_Y), 4: (AK_O[0], AK_Y), 12: M, 26: M, 34: B['nihol'], 46: B['nihol'], 52: (B['nihol'][0] - 19, AK_Y - 22), 58: B['urug'], 100: B['urug']},
        'nihol': {0: (AK_O[1], AK_Y), 4: (AK_O[1], AK_Y), 12: M, 26: M, 38: B['gul'], 66: B['gul'], 72: (B['gul'][0] - 19, AK_Y - 22), 78: B['nihol'], 100: B['nihol']},
        'gul': {0: (AK_O[2], AK_Y), 4: (AK_O[2], AK_Y), 12: M, 26: M, 30: B['urug'], 50: B['urug'], 58: B['nihol'], 70: B['nihol'], 78: B['gul'], 100: B['gul']},
    }
    silk = s.bur(0, {0: 0, 14: 0, 17: -8, 20: 8, 23: -6, 26: 0, 100: 0}, nuqta=M)
    kartalar = ''
    for tur in ('gul', 'nihol', 'urug'):
        kartalar += f'<g {s.yur(yol[tur][100], yol[tur])}><g {s.harakat(T("rotate(0deg)"), {0: T("rotate(0deg)"), 14: T("rotate(0deg)"), 17: T("rotate(-8deg)"), 20: T("rotate(8deg)"), 23: T("rotate(-6deg)"), 26: T("rotate(0deg)"), 100: T("rotate(0deg)")})}>{_ak_karta(tur)}</g></g>'
    tut = lambda P: (P[0], P[1] - 12)
    _yol(ona, 'ong', 'dam', {0: 'dam', 4: tut((AK_O[2], AK_Y)), 12: tut(M), 17: (M[0] - 4, M[1] - 16), 20: (M[0] + 4, M[1] - 10), 23: tut(M),
                             26: tut(M), 32: tut((176, AK_Y)), 38: 'dam', 100: 'dam'})
    _yol(bola, 'ch', 'dam', {0: 'dam', 42: 'dam', 46: tut(B['nihol']), 52: (B['nihol'][0] - 19, AK_Y - 34), 58: tut(B['urug']), 62: 'dam', 100: 'dam'})
    _yol(bola, 'ong', 'dam', {0: 'dam', 62: 'dam', 66: tut(B['gul']), 72: (B['gul'][0] - 19, AK_Y - 34), 78: tut(B['nihol']), 82: 'dam', 100: 'dam'})
    ona.qara(8, 8, {0: (6, 8), 36: (9, 8), 100: (9, 8)}).kul(0, 99).gapir(28, 40, qadam=5, kalit=False)
    bola.qara(-6, 8, {0: (-10, 6), 30: (-4, 8), 60: (2, 8), 100: (-2, 8)}).kul(0, 99).qatlam('qosh_baland', (34, 48), kalit=False)
    bola.qis(84)
    halqa = _halqa(B['nihol'][0], AK_Y, 64, 32, s.mayin((84, 98)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + f'<g {_korin_sikl(s)}>{kartalar}</g>' + halqa
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(B['gul'][0] + 22, AK_Y - 34, 0.6), (B['urug'][0] - 22, AK_Y - 34, 0.6)], 84, 96))


@sahna('a_avval_keyin', 3)
def a_avval_keyin_3():
    """Bola rasmlarga qarab aytadi: «Avval…» — urugʻni koʻrsatadi, «keyin…» — nihol, «oxirida…» — gul. Har biri
    koʻrsatilganda yorishadi va pufakda tartib bilan strelkalar orasida chiqadi. Ona bosh irgʻab quvonadi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    kor = lambda x: (x, AK_Y - 26)
    _yol(bola, 'ch', 'dam', {0: 'dam', 6: kor(AK_B[0]), 22: kor(AK_B[0]), 26: kor(AK_B[1]), 42: kor(AK_B[1]), 46: 'dam', 100: 'dam'})
    _yol(bola, 'ong', 'dam', {0: 'dam', 42: 'dam', 46: kor(AK_B[2]), 62: kor(AK_B[2]), 66: 'dam', 100: 'dam'})
    bola.gapir(8, 62, qadam=6, kalit=False).kul(0, 99)
    bola.qara(-4, 8, {0: (-4, 8), 24: (-4, 8), 28: (0, 8), 44: (0, 8), 48: (4, 8), 64: (4, 8), 68: (-8, 2), 100: (-8, 2)})
    ona.qara(9, 6).kul(0, 99)
    ona.bosh(0, {0: 0, 68: 0, 71: 5, 74: 0, 77: 5, 80: 0, 100: 0})
    kartalar = ''.join(f'<g transform="translate({x} {AK_Y})">{_ak_karta(t)}</g>' for x, t in zip(AK_B, AK_TUR))
    yorit = ''.join(_halqa(x, AK_Y, 24, 28, s.mayin((6 + 20 * i, 26 + 20 * i), kalit=False)) for i, x in enumerate(AK_B))
    kichik = lambda t: f'<g transform="scale(0.7)">{_ak_karta(t)}</g>'
    strelka = f'<g transform="scale(0.8)">{_strelka("M-6 0 H5", (6, 0), 0)}</g>'
    ich = _gap(f'<g {s.pop(8, 97)}>{kichik("urug")}</g>', f'<g {s.mayin((24, 97))}>{strelka}</g>', f'<g {s.pop(28, 97)}>{kichik("nihol")}</g>',
               f'<g {s.mayin((44, 97))}>{strelka}</g>', f'<g {s.pop(48, 97)}>{kichik("gul")}</g>', oraliq=24)
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + kartalar + yorit + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + pufak(206, 50, 140, 52, dum=(8, 52), ich=ich, style=s.mayin((6, 97)))
                 + chaqna(s, [(110, 150, 0.6), (150, 140, 0.5)], 70, 84))


# ---------------- q_qahramon: Qahramon nima his qildi? ----------------
# Kechki xona. Ona tizzada kitobni ushlagan, bola yonida. Ertakda: quyonchaning shari uchib ketadi.

QK_OX, QK_BX = 86, 246
QK_KITOB = (168, 248, 112)           # umurtqa ostidagi nuqta va eni (kitob polda, ikkalasining oldida)


def _shar(rang=ANOR, k=1.0, ip=14):
    """Havo shari: (0, 0) — ip uchi; shar ip tepasida."""
    return (f'<g transform="scale({k})"><path d="M0 0 Q-3 {-ip * 0.5:.1f} 0 {-ip}" fill="none" stroke="{SIYOH}" stroke-width="1.4"/>'
            f'<ellipse cx="0" cy="{-ip - 9}" rx="7" ry="9" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-2 {-ip + 0.5} L2 {-ip + 0.5} L0 {-ip - 1.5} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="1.2"/>'
            f'<path d="M-3 {-ip - 13} Q-1 {-ip - 16} 2 {-ip - 15}" fill="none" stroke="{OQ}" stroke-width="1.6" stroke-linecap="round" opacity="0.8"/></g>')


def _quyoncha(k=1.0, xafa=False):
    """Kitobdagi quyoncha (oʻtirgan, oldidan): (0, 0) — yerdagi oʻrta nuqta. xafa=True: ogʻzi pastga, koʻz yoshi."""
    yuz = _quyon_yuz(0.62, ogiz_st='opacity="0"' if xafa else '')
    qosh = ''
    if xafa:
        yuz += (f'<g transform="scale(0.62)"><path d="M-4 11 Q0 7.5 4 11" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/>'
                f'<path d="M-6 4 q-1.5 3 0 4 q1.5 -1 0 -4 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="0.9"/></g>')
        qosh = f'<path d="M-6 -25 L-2 -26.5 M6 -25 L2 -26.5" stroke="{SIYOH}" stroke-width="1.3" stroke-linecap="round"/>'
    return (f'<g transform="scale({k})"><ellipse cx="0" cy="-9" rx="10" ry="9" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<ellipse cx="-6" cy="-1" rx="4" ry="2.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<ellipse cx="6" cy="-1" rx="4" ry="2.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<g transform="translate(0 -22)">{yuz}</g>{qosh}</g>')


def _bet(z, h, b, ich='', style=''):
    """Kitob beti (z=-1 chap, 1 oʻng); ich — bet markaziga nisbatan."""
    d = f'M0 {-b + 6} Q{z * h * 0.5} {-b} {z * h} {-b + 2} V-3 Q{z * h * 0.5} -6 0 0 Z'
    return (f'<g {style}><path d="{d}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<g transform="translate({z * h * 0.5:.1f} {-b * 0.5:.1f})">{ich}</g></g>')


def _qk_kitob(s, chap, ong, varaq=None, style=''):
    """Ochiq kitob QK_KITOB da. varaq: (uslub, orqa_ich) — chapga aylanuvchi oʻng bet (oldi `ong` dagi avvalgi rasm)."""
    x, y, eni = QK_KITOB
    h, b = eni / 2, eni * 0.62
    muqova = f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
    nat = muqova + _bet(-1, h, b, chap) + _bet(1, h, b, ong)
    if varaq:
        nat += f'<g {varaq[0]}>{_bet(1, h, b, varaq[1])}</g>'
    return f'<g transform="translate({x} {y})"><g {style}>{nat}<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{KONTUR}"/></g></g>'


def _qk_odamlar(s, BX=QK_BX):
    ona = Ona(s, QK_OX, k=1.0).qara(5, 4)
    bola = _bola(s, BX).qara(-6, 4)
    x, y, eni = QK_KITOB
    ona.qol('ong', _koz_ostida(ona, 'ong', (x - eni / 2 + 10, y - 8)), tomon='past')
    return ona, bola


def _pauza(k=1.0):
    """Toʻxtash belgisi: doirada ikki tik chiziq."""
    return (f'<g transform="scale({k})"><circle r="13" fill="{OQ}" stroke="{SIYOH}" stroke-width="2.2"/>'
            f'<rect x="-6" y="-6.5" width="4" height="13" rx="1.4" fill="{SIYOH}"/><rect x="2" y="-6.5" width="4" height="13" rx="1.4" fill="{SIYOH}"/></g>')


@sahna('q_qahramon', 1)
def q_qahramon_1():
    """Ona kitob oʻqiydi: quyoncha shari bilan oʻynayapti. Varaq ochiladi — shar uchib ketdi, quyoncha xafa. Shu
    muhim joyda ona oʻqishni toʻxtatadi (toʻxtash belgisi) va bolaga qaraydi; bola ham rasmga diqqat bilan qaraydi."""
    s = Sahna(12)
    ona, bola = _qk_odamlar(s)
    ona.gapir(4, 44, qadam=5, kalit=False).kul(0, 46).qara(5, 8, {0: (5, 8), 46: (5, 8), 50: (8, 0), 100: (8, 0)})
    bola.qara(-8, 8, {0: (-8, 8), 50: (-8, 8), 54: (-8, 4), 100: (-8, 4)}).kul(0, 30).qatlam('qosh_baland', (36, 99), kalit=True)
    bola.qatlam('ogiz_o', (36, 60), kalit=False)
    x, y, eni = QK_KITOB
    h, b = eni / 2, eni * 0.62
    # 1-juft bet: chapda quyoncha (shar ipini ushlagan), oʻngda quyosh va maysa
    chap1 = f'<g transform="translate(-2 16)">{_quyoncha(1.12)}</g><g transform="translate(8 6)">{_shar(ANOR, 1.05)}</g>'
    ong1 = (f'<circle cx="6" cy="-8" r="7" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.6"/>'
            f'<path d="M-14 16 Q-8 10 -4 16 Q2 10 6 16 Q12 10 16 16" fill="none" stroke="{MUHIT}" stroke-width="2.4" stroke-linecap="round"/>')
    # 2-juft bet: chapda xafa quyoncha (tepaga qaragan), oʻngda uchib ketayotgan shar
    chap2 = f'<g transform="translate(0 16)">{_quyoncha(1.12, xafa=True)}</g>'
    uch = s.harakat(T('translate(4px,-10px)'), {0: T('translate(0px,6px)'), 32: T('translate(0px,6px)'), 60: T('translate(4px,-10px)'),
                                                 100: T('translate(4px,-10px)')})
    ong2 = f'<g {uch}><g transform="translate(-2 10) rotate(10)">{_shar(ANOR, 1.05)}</g></g>'
    varaq = s.harakat(T('scaleX(-1)'), {0: T('scaleX(1)'), 22: T('scaleX(1)'), 32: T('scaleX(-1)'), 100: T('scaleX(-1)')}, nuqta=(0, 0))
    korin1 = lambda: s.korin((0, 27), kalit=False)
    oldi = f'<g {korin1()}>{_bet(1, h, b, ong1)}</g>' + f'<g {s.korin((27, 99.98))}>{_bet(1, h, b, chap2.replace("translate(0 16)", "translate(0 16) scale(-1 1)"))}</g>'
    kitob = (f'<g transform="translate({x} {y})">'
             f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
             f'<g {s.korin((0, 32), kalit=False)}>{_bet(-1, h, b, chap1)}</g><g {s.korin((32, 99.98))}>{_bet(-1, h, b, chap2)}</g>'
             f'<g {s.korin((0, 22), kalit=False)}>{_bet(1, h, b, ong1)}</g><g {s.korin((22, 99.98))}>{_bet(1, h, b, ong2)}</g>'
             f'<g {s.korin((22, 32), kalit=False)}><g {varaq}>{oldi}</g></g>'
             f'<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{KONTUR}"/></g>')
    pauza = f'<g transform="translate({x} {y - b - 22})"><g {s.pop(46, 97)}>{_pauza(1.1)}</g></g>'
    return s.svg(_qh_xona(oy=True) + ona.chiz(qolsiz=('ong',)) + bola.chiz() + kitob + ona.qol_svg('ong') + pauza)


def _qk_kitob2(s):
    """Toʻxtagan joy: chapda xafa quyoncha, oʻngda uchib ketgan shar."""
    return _qk_kitob(s, f'<g transform="translate(0 16)">{_quyoncha(1.12, xafa=True)}</g>',
                     f'<g transform="translate(2 -4) rotate(10)">{_shar(ANOR, 1.05)}</g>')


@sahna('q_qahramon', 2)
def q_qahramon_2():
    """Ona soʻraydi: «Quyoncha hozir nima his qilyapti? Nega?» — pufakda quyoncha va soʻroq. Bola javob beradi:
    pufagida xafa yuz va uchib ketgan shar. Ona yana soʻraydi: «Sen nima qilarding?» — pufakda bolaning yuzi va
    soʻroq. Bola: quyonchani quchoqlardim — pufagida quyoncha va yurak."""
    s = Sahna(14)
    ona, bola = _qk_odamlar(s)
    x, y, eni = QK_KITOB
    tut = _koz_ostida(ona, 'ong', (x - eni / 2 + 10, y - 8))
    kor = _koz_ostida(ona, 'ong', (x - eni / 4, y - 46))
    ona.qol('ong', tut, {0: tut, 3: kor, 20: kor, 25: tut, 100: tut}, tomon='past')
    ona.gapir(4, 22, qadam=5, kalit=False).gapir(52, 68, qadam=5, kalit=False).kul(0, 99).qara(7, 0)
    bola.qara(-6, 2, {0: (-8, 8), 4: (-6, 2), 100: (-6, 2)}).gapir(28, 46, qadam=5, kalit=False).gapir(74, 92, qadam=5, kalit=False)
    bola.qatlam('qosh_xafa', (24, 48), kalit=False).qatlam('ogiz_xafa', (24, 28), kalit=False).kul(70, 100)
    bola.qol('ong', 'dam', {0: 'dam', 72: 'dam', 76: (8, -84), 92: (8, -84), 96: 'dam', 100: 'dam'})
    ona.bosh(0, {0: 0, 44: 0, 47: 5, 50: 0, 90: 0, 93: 5, 96: 0, 100: 0})
    quyon_bosh = f'<g transform="translate(0 4)">{_quyon_yuz(0.8)}</g>'
    savol1 = _gap(quyon_bosh, _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=30)
    javob1 = _gap(_yuz_doira('xafa', 14), f'<g transform="translate(0 14)">{_shar(ANOR, 1.05)}</g>', oraliq=32)
    savol2 = _gap(bola_yuz(1.0), _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=30)
    javob2 = _gap(quyon_bosh, yurak(0, 0, 1.2), oraliq=32)
    return s.svg(_qh_xona() + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _qk_kitob2(s) + ona.qol_svg('ong')
                 + pufak(86, 48, 80, 52, dum=(0, 48), ich=savol1, style=s.mayin((2, 26), kalit=False))
                 + pufak(250, 56, 80, 52, dum=(-4, 44), ich=javob1, style=s.mayin((26, 50), kalit=False))
                 + pufak(86, 48, 80, 52, dum=(0, 48), ich=savol2, style=s.mayin((50, 74), kalit=False))
                 + pufak(250, 56, 80, 52, dum=(-4, 44), ich=javob2, style=s.mayin((72, 98)))
                 + yurak(276, 116, 0.8, s.suz(80, 98, dy=-16, kalit=False)))


@sahna('q_qahramon', 3)
def q_qahramon_3():
    """Oxirida ona kitobni yopib tizzasiga qoʻyadi va soʻraydi: «Senda ham shunday boʻlganmi?» — pufakda bolaning yuzi,
    shar va soʻroq. Bola eslaydi: pufagida shari uchib ketgan bolacha. Ona uni quchadi, ikkalasi jilmayadi."""
    s = Sahna(13)
    BX = 198
    ona = Ona(s, QK_OX, k=1.0).qara(6, 3)
    bola = _bola(s, BX).qara(-6, 2)
    tiz_ch, tiz_ong = ona.mahalliy(QK_OX - 14, 236), ona.mahalliy(QK_OX + 20, 236)
    x, y, eni = QK_KITOB
    ochiq_ong = _koz_ostida(ona, 'ong', (x - eni / 2 + 10, y - 8))
    ona.qol('ch', tiz_ch, tomon='past')
    yelka = bola.sahnaga(*bola.yelka('ch'))
    quch = _koz_ostida(ona, 'ong', (yelka[0] + 2, yelka[1] + 4))
    ona.qol('ong', quch, {0: ochiq_ong, 6: ochiq_ong, 14: tiz_ong, 66: tiz_ong, 74: quch, 96: quch, 100: tiz_ong}, tomon='past')
    ona.gapir(16, 34, qadam=5, kalit=False).kul(0, 14, 60, 100)
    bola.qara(-6, 2, {0: (-6, 4), 36: (-6, 2), 40: (-2, -8), 58: (-2, -8), 62: (-6, 2), 100: (-6, 2)})
    bola.qatlam('qosh_baland', (38, 58), kalit=False).gapir(46, 60, qadam=5, kalit=False).kul(66, 100)
    kitob_ochiq_ = f'<g {s.korin((0, 10), kalit=False)}>{_qk_kitob2(s)}</g>'
    yopiq = (f'<g {s.yur((QK_OX + 4, 236), {0: (x - eni / 2 + 16, y - 6), 10: (x - eni / 2 + 16, y - 6), 16: (QK_OX + 4, 236), 100: (QK_OX + 4, 236)})}><g {s.korin((10, 99.98))}>'
             f'<rect x="-30" y="-36" width="60" height="40" rx="4" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
             f'<g transform="translate(0 -12)">{_quyon_yuz(0.6)}</g></g></g>')
    savol = _gap(bola_yuz(1.0), f'<g transform="translate(0 14)">{_shar(ANOR, 0.8)}</g>', _sorov_belgi(0, 0, 1.0, KUBIK), oraliq=24)
    eslash = _lavha(f'<g transform="translate(-6 6)">{_mini_odamcha(kul=False)}</g><g transform="translate(10 -2)">{_shar(ANOR, 0.6)}</g>', w=44, h=42)
    eslash_puf = pufak(228, 50, 62, 56, dum=(-20, 48), ich=eslash, style=s.mayin((44, 70), kalit=False))
    return s.svg(_qh_xona(oy=True) + ona.chiz(qolsiz=('ch', 'ong')) + bola.chiz() + kitob_ochiq_ + ona.qol_svg('ch') + yopiq + ona.qol_svg('ong')
                 + pufak(96, 46, 92, 52, dum=(-4, 48), ich=savol, style=s.mayin((14, 40)))
                 + eslash_puf + yurak(150, 112, 1.0, s.suz(76, 96, dy=-18, kalit=False)) + yurak(176, 100, 0.8, s.suz(82, 98, dy=-18, kalit=True)))


# ---------------- a_teskari: Bosh — oyoq teskari ----------------
# Buyruq pufakda belgi bilan: «bosh» — bolaning yuzi, «oyoq» — poyabzal. Bola «oyoq»da choʻkkalab tizzalarini ushlaydi.

TS_OX, TS_BX = 92, 232
TS_BOSH_B = ((-20, -130), (20, -130))          # bola: qoʻllar boshda
TS_OYOQ_B = ((-25, -58), (25, -58))            # bola: choʻkkalab, qoʻllar tizzada (tana TS_CHOK pastda)
TS_CHOK = 30
TS_BOSH_O = ((-30, -146), (30, -146))          # ona: qoʻllar boshda


def _ts_bosh_belgi():
    return bola_yuz(1.05)


def _ts_oyoq_belgi():
    return narsa('poyabzal', 0, 0, 34)


def _ts_buyruqlar(s, odam, seq, pozalar, kalit_poza=None, chok=0):
    """seq: [(a, b, poza)] — a..b oraligʻida poza ('bosh', 'oyoq'); qolgan vaqt qoʻllar dam holatida.
    chok>0: «oyoq» pozasida tana shuncha pastga tushadi (choʻkkalash)."""
    yol = {'ch': {0: 'dam'}, 'ong': {0: 'dam'}}
    past = {0: T('none')}
    for a, b, poza in seq:
        q = pozalar[poza]
        for j, yon in enumerate(('ch', 'ong')):
            yol[yon].update({a - 3: 'dam', a + 1: q[j], b - 1: q[j], b + 3: 'dam'})
        if chok:
            v = T(f'translateY({chok}px)') if poza == 'oyoq' else T('none')
            past.update({a - 3: T('none'), a + 1: v, b - 1: v, b + 3: T('none')})
    for j, yon in enumerate(('ch', 'ong')):
        yol[yon][100] = 'dam'
        odam.qol(yon, pozalar[kalit_poza][j] if kalit_poza else 'dam', dict(sorted(yol[yon].items())), tomon='past')
    if chok:
        past[100] = T('none')
        odam.qism('tana', s.harakat(T(f'translateY({chok}px)') if kalit_poza == 'oyoq' else T('none'), dict(sorted(past.items()))))


def _ts_odamlar(s):
    ona = Ona(s, TS_OX, k=0.86, holat='tik').qara(4, 0).kul(0, 99)
    bola = _bola(s, TS_BX).qara(-4, 0)
    return ona, bola


def _ts_buyruq_pufak(s, x, dum, seq, kalit_i=None):
    """Ona (yoki bola) buyrugʻi: har (a, b, poza) uchun pufak belgi bilan."""
    nat = ''
    for i, (a, b, poza) in enumerate(seq):
        ich = _ts_bosh_belgi() if poza == 'bosh' else _ts_oyoq_belgi()
        nat += pufak(x, 46, 52, 48, dum=dum, ich=ich, style=s.mayin((a - 4, b), kalit=(i == kalit_i), otish=3))
    return nat


@sahna('a_teskari', 1)
def a_teskari_1():
    """Avval oddiy: ona «Boshingni ushla!» deydi (pufakda bolaning yuzi) — ikkalasi qoʻllarini boshiga qoʻyadi.
    «Oyogʻingni ushla!» (pufakda poyabzal) — bola choʻkkalab oyogʻini ushlaydi. Yana «bosh»."""
    s = Sahna(12)
    ona, bola = _ts_odamlar(s)
    seq = [(8, 30, 'bosh'), (42, 64, 'oyoq'), (76, 96, 'bosh')]
    _ts_buyruqlar(s, ona, [(a, b, p) for a, b, p in seq if p == 'bosh'], {'bosh': TS_BOSH_O}, kalit_poza='bosh')
    _ts_buyruqlar(s, bola, [(a + 3, b, p) for a, b, p in seq], {'bosh': TS_BOSH_B, 'oyoq': TS_OYOQ_B}, kalit_poza='bosh', chok=TS_CHOK)
    for a, b, p in seq:
        ona.gapir(a - 4, a + 6, qadam=4, kalit=False)
    bola.kul(0, 99)
    return s.svg(soya(TS_OX, 36) + ona.chiz() + soya(TS_BX, 26) + bola.chiz()
                 + _ts_buyruq_pufak(s, 158, (-34, 40), seq, kalit_i=0))


@sahna('a_teskari', 2)
def a_teskari_2():
    """Endi teskari: ona «bosh» deydi — bola choʻkkalab oyogʻini ushlaydi; «oyoq» deydi — bola boshini ushlaydi.
    Har safar bola yonida almashish belgisi chiqadi; ona kulib turadi."""
    s = Sahna(12)
    ona, bola = _ts_odamlar(s)
    seq = [(8, 32, 'bosh'), (44, 68, 'oyoq'), (78, 96, 'bosh')]
    teskari = {'bosh': 'oyoq', 'oyoq': 'bosh'}
    _ts_buyruqlar(s, bola, [(a + 4, b, teskari[p]) for a, b, p in seq], {'bosh': TS_BOSH_B, 'oyoq': TS_OYOQ_B}, kalit_poza='oyoq', chok=TS_CHOK)
    for a, b, p in seq:
        ona.gapir(a - 4, a + 6, qadam=4, kalit=False)
    ona.qol('ong', 'dam', {0: 'dam', 4: (40, -150), 30: (40, -150), 36: 'dam', 100: 'dam'})
    bola.kul(0, 99).qatlam('qosh_baland', (8, 14), (44, 50), (78, 84), kalit=False)
    belgi = ''.join(f'<g transform="translate({TS_BX + 46} 112)"><g {s.pop(a + 6, b, kalit=(i == 0))}>{_almash_belgi(0.8)}</g></g>' for i, (a, b, p) in enumerate(seq))
    return s.svg(soya(TS_OX, 36) + ona.chiz() + soya(TS_BX, 26) + bola.chiz() + belgi
                 + _ts_buyruq_pufak(s, 158, (-34, 40), seq, kalit_i=0))


@sahna('a_teskari', 3)
def a_teskari_3():
    """Avval sekin, keyin tezroq: buyruqlar tobora tez almashadi (bola yonida tezlik chiziqlari). Oxirida bola buyruq
    beradi: «oyoq» (pufagida poyabzal) — ona teskari qilib, boshini ushlaydi; ikkalasi kuladi."""
    s = Sahna(13)
    ona, bola = _ts_odamlar(s)
    teskari = {'bosh': 'oyoq', 'oyoq': 'bosh'}
    seq = [(6, 22, 'bosh'), (26, 38, 'oyoq'), (41, 49, 'bosh'), (52, 59, 'oyoq')]
    _ts_buyruqlar(s, bola, [(a + 2, b, teskari[p]) for a, b, p in seq], {'bosh': TS_BOSH_B, 'oyoq': TS_OYOQ_B}, chok=TS_CHOK)
    _ts_buyruqlar(s, ona, [(74, 96, 'bosh')], {'bosh': TS_BOSH_O}, kalit_poza='bosh')
    for a, b, p in seq:
        ona.gapir(a - 3, a + 4, qadam=3, kalit=False)
    bola.gapir(64, 74, qadam=4, kalit=False).kul(0, 99).qatlam('ogiz_ochiq', (78, 96), kalit=True)
    ona.qatlam('ogiz_ochiq', (80, 96), kalit=True)
    tez = f'<g transform="translate({TS_BX - 40} 0)">{_tezlik_ch(150, s.mayin((38, 60), kalit=False))}</g>'
    return s.svg(soya(TS_OX, 36) + ona.chiz() + soya(TS_BX, 26) + bola.chiz() + tez
                 + _ts_buyruq_pufak(s, 158, (-34, 40), seq)
                 + pufak(216, 42, 52, 48, dum=(14, 42), ich=_ts_oyoq_belgi(), style=s.mayin((62, 97), otish=3))
                 + chaqna(s, [(TS_OX + 40, 70, 0.7), (TS_BX - 40, 100, 0.6)], 80, 96))


def _tezlik_ch(y, style=''):
    """Tezlik chiziqlari (chapga qaragan): (0, y) — oʻng uchi."""
    return f'<g {style}>' + ''.join(f'<path d="M{-d} {y + dy} H{-d - L}" stroke="{SIYOH}" stroke-width="2.4" stroke-linecap="round" opacity="0.4"/>'
                                    for d, dy, L in ((0, -14, 14), (4, 0, 20), (0, 14, 12))) + '</g>'


# ---------------- Polda katak chizish / yopishtirish (umumiy) ----------------
# Ona tizzada, chapga egilgan: chap qoʻli bilan oʻzining chap yonidagi katakka ishlaydi; katakdan katakka siljiydi.

PL_K = 0.84                    # ona oʻlchami
PL_DX = 40                     # ona markazidan ishlanayotgan katakkacha (sahna px)
PL_EGIL = -40


def _pl_ona(s, joylar, ish, kalit_x=None):
    """joylar: [(a, b, x)] — a..b oraligʻida ona x katakda ishlaydi (qoʻli pastga tegib-koʻtariladi).
    Qaytaradi: (ona, tashqi uslub). Ona x=0 da quriladi, tashqi guruh siljitadi."""
    ona = Ona(s, 0, k=PL_K).egil(PL_EGIL).qara(-6, 6)
    past, tepa = ona.mahalliy(-PL_DX, YER - 6), ona.mahalliy(-PL_DX + 4, YER - 22)
    yol, siljish = {0: tepa}, {}
    for a, b, x in joylar:
        siljish[a - 3], siljish[b] = (x + PL_DX, 0), (x + PL_DX, 0)
        t = a
        while t + ish <= b + 0.01:
            yol[t], yol[t + ish * 0.5] = past, past
            t += ish
            yol[t] = tepa
    yol[100] = tepa
    ona.qol('ch', past, dict(sorted(yol.items())), tomon='past')
    ona.qol('ong', 'dam')
    t0, t1 = min(siljish), max(siljish)
    siljish[0], siljish[100] = siljish[t0], siljish[t1]
    kalit = (kalit_x + PL_DX, 0) if kalit_x is not None else siljish[t1]
    return ona, s.yur(kalit, dict(sorted(siljish.items())))


# ---------------- a_son_sakra: Son yoʻlida sakra ----------------
# Xona poli; 1–10 qogʻoz kataklar toʻgʻri chiziqda, lenta bilan yopishtirilgan.

SS_X = [22 + 26 * i for i in range(10)]
SS_Y0, SS_Y1 = 250, 272


def _ss_pol():
    return (f'<rect x="-4" y="{YER - 24}" width="{ENI + 8}" height="{BOYI - YER + 28}" fill="{TANA_FON}"/>'
            f'<path d="M-4 {YER - 24} H{ENI + 4}" stroke="{SIYOH}" stroke-width="2" opacity="0.35"/>')


def _ss_katak(i, yorit='', lenta=True):
    """i-katak (1..10) polda: biroz qiya toʻrtburchak, ichida raqam. yorit — sariq qatlam uslubi."""
    x = SS_X[i - 1]
    d = f'M{x - 11} {SS_Y0} H{x + 11} L{x + 12.5} {SS_Y1} H{x - 12.5} Z'
    nat = f'<path d="{d}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
    if yorit:
        nat += f'<path d="{d}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round" {yorit}/>'
    nat += _raqam(i, x, (SS_Y0 + SS_Y1) / 2 + 1, 11 if i < 10 else 10, eni=2)
    if lenta:
        nat += f'<rect x="{x - 4}" y="{SS_Y0 - 2.5}" width="8" height="5" rx="1" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1" opacity="0.9"/>'
    return nat


def _ss_kataklar(yorit=None):
    yorit = yorit or {}
    return ''.join(_ss_katak(i, yorit.get(i, '')) for i in range(1, 11))


def _sakrash(s, nuqtalar, vaqtlar, baland=18):
    """Bola katakdan katakka sakraydi: nuqtalar [x...], vaqtlar [(a, b)...]. Tashqi siljish uslubi (kalit — oxirgi joy)."""
    yol = {0: (nuqtalar[0], 0)}
    for (p, q), (a, b) in zip(zip(nuqtalar, nuqtalar[1:]), vaqtlar):
        yol[a], yol[(a + b) / 2], yol[b] = (p, 0), ((p + q) / 2, -baland), (q, 0)
    yol[100] = (nuqtalar[-1], 0)
    return yol


def _sakrash_qollar(odam, vaqtlar, yuqori=((-30, -118), (30, -118)), kalit='dam'):
    for j, yon in enumerate(('ch', 'ong')):
        yol = {0: 'dam'}
        for a, b in vaqtlar:
            yol.update({a - 1: 'dam', (a + b) / 2: yuqori[j], b: 'dam'})
        yol[100] = 'dam'
        odam.qol(yon, kalit if kalit == 'dam' else kalit[j], dict(sorted(yol.items())))


SS_BK = 0.86
SS_OX = 296


@sahna('a_son_sakra', 1)
def a_son_sakra_1():
    """Ona tizzada polga 1 dan 10 gacha qogʻoz kataklarni toʻgʻri chiziq qilib qoʻyadi va har birini lenta bilan
    bosib yopishtiradi; kataklar birin-ketin paydo boʻladi. Bola orqaroqda turib kuzatadi."""
    s = Sahna(14)
    joylar = [(4 + 9 * i, 10 + 9 * i, SS_X[i]) for i in range(10)]
    ona, tashqi = _pl_ona(s, joylar, 3, kalit_x=SS_X[5])
    ona.kul(0, 99)
    kataklar = ''.join(f'<g {s.pop(b - 4, 99.9, kalit=(i <= 5))}>{_ss_katak(i + 1, lenta=False)}</g>'
                       f'<g {s.korin((b - 1, 99.98), kalit=(i <= 5))}><rect x="{SS_X[i] - 4}" y="{SS_Y0 - 2.5}" width="8" height="5" rx="1" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1"/></g>'
                       for i, (a, b, x) in enumerate(joylar))
    bola = _bola(s, 284, y=YER - 26, k=0.7).qara(0, 6, {0: (-4, 6), 40: (0, 6), 100: (4, 6)}).kul(0, 99).qis(30, 70)
    return s.svg(_ss_pol() + soya(284, 16, 4, YER - 26) + bola.chiz() + f'<g {_ochir(s, 95, 99)}>{kataklar}</g>' + f'<g {tashqi}>{ona.chiz()}</g>')


@sahna('a_son_sakra', 2)
def a_son_sakra_2():
    """Bola 1-katakdan boshlab ikki oyoqlab sakraydi va har qoʻngan katakdagi sonni aytadi: katak yorishadi, boshi
    ustidagi pufakda shu son. 6 ga yetadi. Ona oʻng tomonda turib quvonadi."""
    s = Sahna(13)
    nuq = [SS_X[i] for i in range(6)]
    vaqt = [(10 + 12 * i, 17 + 12 * i) for i in range(5)]
    bola = _bola(s, 0, k=SS_BK).kul(0, 99).qara(-2, 4)
    for a, b in [(2, 8)] + vaqt:
        bola.gapir(b, b + 6, qadam=3, kalit=False)
    _sakrash_qollar(bola, vaqt)
    yur = s.yur((nuq[-1], 0), _sakrash(s, nuq, vaqt))
    ona = Ona(s, SS_OX, k=0.8, holat='tik').qara(-5, 2).kul(0, 99)
    chapak(ona, 74, 94, marta=3, y=-84, kalit_birga=True)
    yorit = {1: s.mayin((2, 99))}
    yorit.update({i + 2: s.mayin((b, 99)) for i, (a, b) in enumerate(vaqt)})
    sonlar = f'<g {s.korin((2, 10), kalit=False)}>{_raqam(1, 0, 0, 22, eni=3)}</g>' + ''.join(
        f'<g {s.korin((b, (vaqt[i + 1][1] if i + 1 < len(vaqt) else 99.98)), kalit=(i == len(vaqt) - 1))}>{_raqam(i + 2, 0, 0, 22, eni=3)}</g>' for i, (a, b) in enumerate(vaqt))
    puf = pufak(0, YER - 182, 46, 40, dum=(10, 34), ich=sonlar)
    return s.svg(_ss_pol() + _ss_kataklar(yorit) + soya(SS_OX, 30) + ona.chiz()
                 + f'<g {yur}>{soya(0, 20, 6)}{bola.chiz()}{puf}</g>'
                 + chaqna(s, [(SS_X[5], SS_Y0 - 10, 0.7)], 70, 86))


def _yoy_belgi(k=1.0):
    """Bitta sakrash: yoy-strelka."""
    return (f'<g transform="scale({k})"><path d="M-9 5 Q0 -12 8 3" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M3 1 L8.5 4 L9.5 -2" fill="none" stroke="{SIYOH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')


@sahna('a_son_sakra', 3)
def a_son_sakra_3():
    """Topshiriqlar: bola 3 da turibdi. Ona: «2 ta oldinga!» (pufakda ikki sakrash yoyi) — bola ikki marta sakrab
    5 ga qoʻnadi va «5!» deydi. Ona: «6 ga sakra!» (pufakda 6) — bola 6 ga sakraydi, ona qarsak chaladi."""
    s = Sahna(14)
    nuq = [SS_X[2], SS_X[3], SS_X[4], SS_X[5]]
    vaqt = [(22, 29), (32, 39), (66, 73)]
    bola = _bola(s, 0, k=SS_BK).kul(0, 99).qara(4, -2, {0: (4, -2), 20: (2, 4), 100: (2, 4)})
    bola.gapir(42, 52, qadam=4, kalit=False).gapir(76, 82, qadam=3, kalit=False)
    _sakrash_qollar(bola, vaqt)
    yol = _sakrash(s, nuq, vaqt)
    yur = s.yur((nuq[2], 0), yol)
    ona = Ona(s, SS_OX, k=0.8, holat='tik').qara(-5, 2).kul(0, 99)
    ona.gapir(4, 16, qadam=4, kalit=False).gapir(54, 62, qadam=4, kalit=False)
    chapak(ona, 80, 96, marta=3, y=-84, kalit_birga=True)
    ikki = _gap(_yoy_belgi(1.1), _yoy_belgi(1.1), oraliq=22)
    olti = _gap(_raqam(6, 0, 0, 22, eni=3), _yoy_belgi(1.0), oraliq=24)
    ona_puf = (pufak(246, 52, 66, 44, dum=(26, 40), ich=ikki, style=s.mayin((2, 46)))
               + pufak(246, 52, 66, 44, dum=(26, 40), ich=olti, style=s.mayin((52, 80), kalit=False)))
    bola_puf = pufak(0, YER - 182, 46, 40, dum=(10, 34), ich=_raqam(5, 0, 0, 22, eni=3), style=s.mayin((40, 60)))
    yorit = {3: s.mayin((0, 22), kalit=False), 5: s.mayin((39, 66)), 6: s.mayin((73, 99), kalit=False)}
    return s.svg(_ss_pol() + _ss_kataklar(yorit) + soya(SS_OX, 30) + ona.chiz()
                 + f'<g {yur}>{soya(0, 20, 6)}{bola.chiz()}{bola_puf}</g>' + ona_puf
                 + chaqna(s, [(SS_X[5], SS_Y0 - 10, 0.7)], 76, 92))


# ---------------- t_katak: Katakcha sakrash ----------------
# Hovlidagi tekis asfalt; boʻr bilan 8 katak: 1, 2, 3 — bittadan, 4|5 — yonma-yon (uzoq|yaqin), 6, 7|8.

KT_US, KT_OS = 244, 282                # asfalt ustida kataklar zonasi: uzoq va yaqin cheti
KT_UST = [(52, 88), (88, 124), (124, 160), (160, 196), (196, 232), (232, 268)]     # ustunlar (x0, x1)
KT_JOY = {1: 70, 2: 106, 3: 142, 4: 178, 5: 178, 6: 214, 7: 250, 8: 250}
KT_BK = 0.78


def _kt_fon(s):
    return (_quyosh(304, 36, 13, s.bur(0, {0: 0, 100: 45}, ease='linear'))
            + f'<rect x="-4" y="{KT_US - 8}" width="{ENI + 8}" height="{BOYI - KT_US + 12}" fill="{KULRANG_OCH}"/>'
            f'<path d="M-4 {KT_US - 8} H{ENI + 4}" stroke="{SIYOH}" stroke-width="2" opacity="0.4"/>')


def _kt_katak_d(i):
    """i-katakning yoʻli (qiya: uzoq cheti 4 px oʻngga)."""
    ust = {1: 0, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 5, 8: 5}[i]
    x0, x1 = KT_UST[ust]
    y0, y1 = (KT_US, KT_OS) if i not in (4, 5, 7, 8) else ((KT_US, (KT_US + KT_OS) / 2) if i in (4, 7) else ((KT_US + KT_OS) / 2, KT_OS))
    sx = lambda x, y: x + 4 * (KT_OS - y) / (KT_OS - KT_US) - 2
    return f'M{sx(x0, y0):.1f} {y0:.1f} H{sx(x1, y0):.1f} L{sx(x1, y1):.1f} {y1:.1f} H{sx(x0, y1):.1f} Z', ((x0 + x1) / 2 + 0.5, (y0 + y1) / 2)


def _kt_katak(i, yorit=''):
    d, (cx, cy) = _kt_katak_d(i)
    nat = f'<path d="{d}" fill="none" stroke="{OQ}" stroke-width="2.8" stroke-linejoin="round"/>'
    if yorit:
        nat = f'<path d="{d}" fill="{QUYOSH_OCH}" {yorit}/>' + nat
    return nat + _raqam(i, cx, cy, 8 if i in (4, 5, 7, 8) else 10, rang=OQ, eni=1.8)


def _kt_kataklar(yorit=None):
    yorit = yorit or {}
    return ''.join(_kt_katak(i, yorit.get(i, '')) for i in range(1, 9))


def _tosh(k=1.0):
    return (f'<g transform="scale({k})"><ellipse cx="0" cy="0" rx="7" ry="3.6" fill="{KULRANG}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-3 -1.4 Q0 -2.6 3 -1.6" fill="none" stroke="{OQ}" stroke-width="1.2" stroke-linecap="round" opacity="0.7"/></g>')


def _bor(k=1.0):
    """Qoʻldagi boʻr boʻlagi: (0, 0) — kaft, uchi pastga-chapga."""
    return f'<g transform="scale({k})"><path d="M2 -2 L-8 8" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round"/><path d="M2 -2 L-8 8" stroke="{OQ}" stroke-width="3.6" stroke-linecap="round"/></g>'


@sahna('t_katak', 1)
def t_katak_1():
    """Ona tizzada asfaltga boʻr bilan kataklarni chizadi: 1, 2, 3, keyin yonma-yon 4 va 5, 6, yonma-yon 7 va 8 —
    har biri chizilgach paydo boʻladi. Bola orqaroqda, qoʻlida yassi tosh, kuzatib turadi."""
    s = Sahna(13)
    ustunlar = [(i, x) for i, x in enumerate([70, 106, 142, 178, 214, 250])]
    joylar = [(6 + 13 * i, 14 + 13 * i, x) for i, x in ustunlar]
    ona, tashqi = _pl_ona(s, joylar, 4, kalit_x=142)
    ona.kul(0, 99)
    bor = _qolda(s, ona, 'ch', _bor())
    katak_ustun = {1: 0, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 5, 8: 5}
    kataklar = ''.join(f'<g {s.mayin((joylar[katak_ustun[i]][1] - 3, 99), kalit=(katak_ustun[i] <= 2), otish=3)}>{_kt_katak(i)}</g>' for i in range(1, 9))
    BX, BY = 272, KT_US - 12
    bola = _bola(s, BX, y=BY, k=0.68).qara(0, 6).kul(0, 99).qis(40)
    bola.qol('ong', (8, -70))
    tosh = bola.kaftda('ong', _tosh(1.0), siljish=(2, -6))
    return s.svg(_kt_fon(s) + soya(BX, 14, 4, BY) + bola.chiz() + tosh + f'<g {_ochir(s, 95, 99)}>{kataklar}</g>'
                 + f'<g {tashqi}>{ona.chiz()}{bor}</g>')


def _bir_oyoq(odam, vaqtlar, yon='ch', kalit=True):
    """vaqtlar [(a, b)] — shu oraliqlarda bir oyoq bukilib koʻtariladi."""
    z = -1 if yon == 'ch' else 1
    tik, kot = (z * 9, 0), (z * 2, -24)
    yol = {0: tik}
    for a, b in vaqtlar:
        yol.update({a: tik, a + 2: kot, b - 2: kot, b: tik})
    yol[100] = tik
    odam.oyoq(yon, kot if kalit else tik, dict(sorted(yol.items())))


@sahna('t_katak', 2)
def t_katak_2():
    """Bola toshni 1-katakka tashlaydi (tosh yerda qoladi). Keyin bir oyoqda sakrab 1-katak ustidan oʻtadi: 2, 3,
    4|5 da ikki oyogʻini yoyib qoʻnadi, 6 da yana bir oyoqda. Qoʻllari muvozanat uchun yon tomonda. Ona kuzatadi."""
    s = Sahna(13)
    X0 = 24
    bola = _TizzaliOgil(s, 0, k=KT_BK).kul(0, 99).qara(4, 4)
    T1 = (KT_JOY[1], (KT_US + KT_OS) / 2)
    tash_q = {0: 'dam', 6: (12, -84), 12: (26, -54), 16: (30, -78), 20: (30, -78), 26: 'dam', 100: 'dam'}
    yoy = ((-42, -100), (42, -100))
    for j, yon in enumerate(('ch', 'ong')):
        yol = {0: 'dam', 28: 'dam', 32: yoy[j], 96: yoy[j], 100: 'dam'} if yon == 'ch' else {**tash_q, 28: 'dam', 32: yoy[j], 96: yoy[j]}
        bola.qol(yon, yoy[j], dict(sorted(yol.items())))
    nuq = [X0, KT_JOY[2], KT_JOY[3], KT_JOY[4], KT_JOY[6]]
    vaqt = [(34, 44), (48, 56), (60, 68), (74, 82)]
    yol = _sakrash(s, nuq, vaqt, baland=18)
    yur = s.yur((KT_JOY[6], 0), yol)
    _bir_oyoq(bola, [(32, 61), (68, 99)])
    bola.oyoq('ong', (9, 0), {0: (9, 0), 66: (9, 0), 68: (14, 0), 72: (14, 0), 74: (9, 0), 100: (9, 0)})
    tosh_yol = {0: (X0 + 24 * KT_BK + 2, YER - 54 * KT_BK), 12: (X0 + 26 * KT_BK, YER - 54 * KT_BK), 16: ((X0 + T1[0]) / 2 + 10, T1[1] - 40), 22: T1, 100: T1}
    tosh = f'<g {s.yur(T1, tosh_yol)}>{_tosh(1.2)}</g>'
    ona = Ona(s, 300, y=KT_US - 6, k=0.7, holat='tik').qara(-6, 2).kul(0, 99)
    yorit = {1: s.mayin((22, 40), kalit=False), 2: s.mayin((44, 50), kalit=False), 3: s.mayin((56, 62), kalit=False),
             4: s.mayin((68, 76), kalit=False), 5: s.mayin((68, 76), kalit=False), 6: s.mayin((82, 99))}
    return s.svg(_kt_fon(s) + soya(300, 22, 5, KT_US - 6) + ona.chiz() + _kt_kataklar(yorit) + tosh
                 + f'<g transform="translate(0 {(KT_US + KT_OS) / 2 - YER + 4:.1f})"><g {yur}>{soya(0, 16, 4)}<g transform="translate(0 0)">{bola.chiz()}</g></g></g>')


def _tana_ichida(nuqta, egil, past, markaz=(0, -46)):
    """Sahnadagi (odam ichidagi) nuqta -> tana guruhi ichidagi nuqta: tana `past` px tushgan va `egil` darajaga burilgan."""
    x, y = nuqta[0], nuqta[1] - past
    a = math.radians(-egil)
    dx, dy = x - markaz[0], y - markaz[1]
    return (markaz[0] + dx * math.cos(a) - dy * math.sin(a), markaz[1] + dx * math.sin(a) + dy * math.cos(a))


@sahna('t_katak', 3)
def t_katak_3():
    """Qaytishda: bola 2-katakda bir oyoqda turib, egilib 1-katakdagi toshni oladi (oyogʻini yerga qoʻymaydi),
    1-katak ustidan sakrab chiqadi. Keyin toshni 2-katakka tashlaydi; ona qarsak chaladi."""
    s = Sahna(13)
    BX0, BX1 = KT_JOY[2], 24
    bola = _TizzaliOgil(s, 0, k=KT_BK).kul(0, 99).qara(-4, 6, {0: (-4, 6), 26: (-4, 6), 30: (2, 4), 44: (4, 4), 100: (4, 4)})
    EG, PS = -30, 28
    T1 = (KT_JOY[1] + 4, (KT_US + KT_OS) / 2)
    T2 = (KT_JOY[2], (KT_US + KT_OS) / 2)
    gy = (KT_US + KT_OS) / 2 + 4                     # bola tovoni (sahnada)
    ol = _tana_ichida(((T1[0] - BX0) / KT_BK, (T1[1] - gy) / KT_BK - 6), EG, PS)
    egil = T(f'translateY({PS}px) rotate({EG}deg)')
    bola.qism('tana', s.harakat(egil, {0: T('none'), 8: T('none'), 16: egil, 22: egil, 30: T('none'), 100: T('none')}, nuqta=(0, -46)))
    yoy = ((-42, -100), (42, -100))
    ushla = (-18, -78)
    bola.qol('ch', ol, {0: yoy[0], 8: yoy[0], 16: ol, 22: ol, 30: ushla, 48: ushla, 52: (-34, -62), 56: (-4, -104), 60: (-24, -96), 66: 'dam', 100: 'dam'})
    bola.qol('ong', (40, -116), {0: yoy[1], 8: yoy[1], 16: (40, -116), 22: (40, -116), 30: yoy[1], 40: yoy[1], 44: 'dam', 100: 'dam'})
    _bir_oyoq(bola, [(0, 42)])
    yol = {0: (BX0, 0), 30: (BX0, 0), 36: ((BX0 + BX1) / 2, -22), 42: (BX1, 0), 100: (BX1, 0)}
    yur = s.yur((BX0, 0), yol)
    dy = gy - YER
    qolda = f'<g {s.korin((18, 56), kalit=False)}>{_qolda(s, bola, "ch", _tosh(1.2), ofset=(0, 4))}</g>'
    qolda = f'<g transform="translate(0 {dy:.1f})"><g {yur}>{qolda}</g></g>'
    yerda = f'<g transform="translate({T1[0]} {T1[1]})"><g {s.korin((0, 18))}>{_tosh(1.2)}</g></g>'
    otish = ((BX1 + 4 * KT_BK, gy - 104 * KT_BK + 4))
    uchar = f'<g {s.korin((56, 99.98), kalit=False)}><g {s.yur(T2, {0: otish, 56: otish, 60: ((otish[0] + T2[0]) / 2, otish[1] - 26), 66: T2, 100: T2})}>{_tosh(1.2)}</g></g>'
    ona = Ona(s, 300, y=KT_US - 6, k=0.7, holat='tik').qara(-6, 2).kul(0, 99)
    chapak(ona, 70, 92, marta=3, y=-84, kalit_birga=True)
    yorit = {1: s.mayin((10, 26)), 2: s.mayin((64, 99), kalit=False)}
    return s.svg(_kt_fon(s) + soya(300, 22, 5, KT_US - 6) + ona.chiz() + _kt_kataklar(yorit) + yerda + uchar
                 + f'<g transform="translate(0 {dy:.1f})"><g {yur}>{soya(0, 16, 4)}{bola.chiz()}</g></g>' + qolda
                 + chaqna(s, [(T2[0], T2[1] - 16, 0.6)], 66, 80))
