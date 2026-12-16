"""16-guruh: tadqiqotdan qoʻshilgan 3–4 yoshli oʻyinlar: a_naqsh, a_nusxa, q_yuzcha, a_uxla, t_tabiat, t_ombir, j_polvon.
Bola 3–4 yoshda: `Ogil` (sariq kiyimda), opasi `Qiz`. Stol oʻyinlarida ona va bola stol ortida (yaqin kadr)."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y12_24 import _yurish, _egik, _sorov_belgi, _chizish, _mum, _qalam_yoli, _doira_nuqtalar, _ochir, MUM_UCH
from .y24_36 import _gap, _yetkaz, _mushuk_belgi
from .y12_18b import _qolda
from .y18_24b import _korin_sikl, _halqa
from .y03_06 import _kosa
from .y36_48 import _bola, _ortoq, _koz_ostida, _sy_stol, SY_OK, QC_BK


# ---------------- Stol ortida: ona chapda, bola oʻngda (yaqin kadr) ----------------

ST_OX, ST_BX = 62, 214


def _st_odamlar(s, OX=ST_OX, BX=ST_BX):
    ona = Ona(s, OX, y=180 + 93 * SY_OK, k=SY_OK)
    bola = _bola(s, BX, y=192 + 93 * QC_BK, k=QC_BK)
    return ona, bola


ST_DAM = {'ona': {'ch': (40, 214), 'ong': (104, 216)}, 'bola': {'ch': (152, 214), 'ong': (280, 214)}}


def _yol(odam, yon, kalit, yol, tomon='past'):
    """Sahna nuqtalaridagi qoʻl yoʻli: 'dam' — qoʻl stol ustida turadi (ST_DAM); qoʻl yetmasa yelka tomon tortiladi."""
    dam = ST_DAM['ona' if isinstance(odam, Ona) else 'bola'][yon]
    f = lambda v: _koz_ostida(odam, yon, dam if v == 'dam' else v)
    odam.qol(yon, f(kalit), {p: f(v) for p, v in sorted(yol.items())}, tomon=tomon)


def _tash(P, Q, a, b, boshi=0, oxiri=96):
    """Narsa yoʻli: a gacha P da (qoʻlda yoki qutida), a..b da Q ga koʻtarilib oʻtadi, keyin Q da turadi."""
    return {boshi: P, a: P, (a + b) / 2: ((P[0] + Q[0]) / 2, min(P[1], Q[1]) - 14), b: Q, oxiri: Q}


# ---------------- a_naqsh: Naqshni davom ettir ----------------
# Stol ustida (yuqoridan) qoshiq va oʻtmas sanchqilar qatori. Ona narsalarni yonidagi stakandan oladi.

NQ_Y = 238                                  # qator markazi (y)
NQ_X = [100, 126, 152, 178, 204, 230]       # 1-qator: ona 4 tasini, bola qolgan 2 tasini qoʻyadi
NQ_STAKAN = (30, 222)                       # ona oldidagi stakan (anjomlar shu yerda)
NQ_UYUM = (294, 226)                        # bolaning oldidagi uyum


def _qoshiq_t(k=1.0):
    """Stol ustida yotgan choy qoshiq (yuqoridan): (0, 0) — markazi, choʻmichi tepada."""
    return (f'<g transform="scale({k})"><rect x="-2.6" y="-2" width="5.2" height="21" rx="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<ellipse cx="0" cy="-9" rx="7" ry="9" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<ellipse cx="-1.6" cy="-11" rx="2.2" ry="3.4" fill="{AQL_FON}"/></g>')


def _sanchqi_t(k=1.0):
    """Oʻtmas (yumaloq tishli) bolalar sanchqisi (yuqoridan): (0, 0) — markazi, tishlari tepada."""
    tish = ''.join(f'<rect x="{x - 1.5}" y="-19" width="3" height="11" rx="1.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>' for x in (-4.5, 0, 4.5))
    return (f'<g transform="scale({k})">{tish}<path d="M-7 -10 H7 Q7 -2 2.6 0 V19 Q0 21.5 -2.6 19 V0 Q-7 -2 -7 -10 Z" fill="{OQ}" '
            f'stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/></g>')


def _anjom(tur, k=1.2):
    return _qoshiq_t(k) if tur == 'q' else _sanchqi_t(k)


def _nq_stakan():
    x, y = NQ_STAKAN
    uchlar = (f'<g transform="translate({x - 6} {y - 26}) rotate(-12)">{_qoshiq_t(0.9)}</g>'
              f'<g transform="translate({x + 6} {y - 26}) rotate(10)">{_sanchqi_t(0.9)}</g>')
    return uchlar + stakan(x, y, 30, AQL)


def _nq_uyum(turlar, x0=NQ_UYUM[0], y=NQ_UYUM[1]):
    """Bolaning oldida yotgan anjomlar (yotiq)."""
    return ''.join(f'<g transform="translate({x0 + 6 * i} {y + 4 * (i % 2)}) rotate({70 + 14 * i})">{_anjom(t, 0.9)}</g>' for i, t in enumerate(turlar))


@sahna('a_naqsh', 1)
def a_naqsh_1():
    """Ona stakandan birma-bir oladi va stolga qator qilib qoʻyadi: qoshiq, sanchqi, qoshiq, sanchqi.
    Har qoʻyganda nomini aytadi. Bola kuzatadi; qator tayyor boʻlgach, ostida nuqtali strelka (davomi bor)."""
    s = Sahna(10)
    ona, bola = _st_odamlar(s)
    turlar = 'qsqs'
    vaqt = [(6, 14), (24, 32), (42, 50), (60, 68)]
    yol, qolda, stolda = {0: 'dam'}, '', ''
    OL = (NQ_STAKAN[0] + 10, NQ_STAKAN[1] - 30)
    for i, (a, b) in enumerate(vaqt):
        Q = (NQ_X[i], NQ_Y)
        yol.update({a - 4: OL, a: OL, b: (Q[0], Q[1] - 4), b + 3: (Q[0], Q[1] - 4), b + 8: 'dam'})
        qolda += f'<g {s.korin((a, b + 1), kalit=False)}><g {s.yur(Q, _tash(OL, Q, a, b, oxiri=b + 1))}>{_anjom(turlar[i])}</g></g>'
        stolda += f'<g transform="translate({Q[0]} {Q[1]})"><g {s.korin((b + 1, 97))}>{_anjom(turlar[i])}</g></g>'
    yol[100] = 'dam'
    _yol(ona, 'ong', 'dam', yol)
    for a, b in vaqt:
        ona.gapir(b, b + 6, qadam=3, kalit=False)
    ona.qara(8, 7).kul(72, 99)
    bola.qara(-6, 8, {0: (-8, 6), 40: (-6, 8), 70: (-3, 8), 100: (-3, 8)}).kul(74, 99).qis(30, 80)
    davomi = nuqtali(NQ_X[0] - 10, NQ_Y + 24, NQ_X[5] + 14, NQ_Y + 24, 'bir', s.mayin((74, 97)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz() + _sy_stol() + _nq_stakan() + stolda + davomi + qolda + ona.qol_svg('ong')
                 + chaqna(s, [(140, 214, 0.6)], 72, 86))


@sahna('a_naqsh', 2)
def a_naqsh_2():
    """Ona soʻraydi: «Keyingisi nima?» (pufakda soʻroq belgisi). Bola qatorga qarab oʻylaydi (xayolida qoshiq),
    uyumdan qoshiqni olib qatorga qoʻyadi, keyin sanchqini. Ona quvonadi."""
    s = Sahna(10)
    ona, bola = _st_odamlar(s)
    turlar = 'qsqs'
    stolda = ''.join(f'<g transform="translate({NQ_X[i]} {NQ_Y})">{_anjom(t)}</g>' for i, t in enumerate(turlar))
    kor = (NQ_X[3] + 4, NQ_Y - 22)
    _yol(ona, 'ong', 'dam', {0: 'dam', 4: kor, 22: kor, 28: 'dam', 100: 'dam'})
    ona.qara(8, 7, {0: (8, 7), 22: (9, 5), 100: (9, 5)}).gapir(6, 18, qadam=4, kalit=False).qatlam('qosh_baland', (6, 30), kalit=False).kul(66, 99)
    ona.bosh(0, {0: 0, 70: 0, 73: 5, 76: 0, 79: 5, 82: 0, 100: 0})
    U1, U2 = (NQ_UYUM[0] - 6, NQ_UYUM[1] + 4), (NQ_UYUM[0] + 8, NQ_UYUM[1])
    Q1, Q2 = (NQ_X[4], NQ_Y), (NQ_X[5], NQ_Y)
    _yol(bola, 'ch', 'dam', {0: 'dam', 40: 'dam', 44: U1, 46: U1, 54: (Q1[0], Q1[1] - 4), 57: (Q1[0], Q1[1] - 4), 62: 'dam', 100: 'dam'})
    _yol(bola, 'ong', 'dam', {0: 'dam', 56: 'dam', 60: U2, 62: U2, 70: (Q2[0], Q2[1] - 4), 73: (Q2[0], Q2[1] - 4), 78: 'dam', 100: 'dam'})
    bola.qara(-6, 8, {0: (-6, 8), 20: (-8, 2), 38: (-8, 2), 42: (-4, 8), 100: (-4, 8)}).qatlam('qosh_baland', (16, 38), kalit=False).kul(54, 99).qis(78)
    q = f'<g {s.yur(Q1, _tash(U1, Q1, 46, 54))}>{_anjom("q")}</g>'
    sn = f'<g {s.yur(Q2, _tash(U2, Q2, 62, 70))}>{_anjom("s")}</g>'
    yangi = f'<g {_korin_sikl(s)}>{q}{sn}</g>'
    halqa = _halqa((Q1[0] + Q2[0]) / 2, NQ_Y, 30, 24, s.mayin((74, 96)))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + _nq_stakan() + stolda + halqa + yangi
                 + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + pufak(132, 56, 52, 46, dum=(-22, 40), ich=_sorov_belgi(0, 0, 1.5), style=s.mayin((6, 30)))
                 + pufak(270, 52, 54, 50, dum=(-16, 44), ich=_qoshiq_t(0.95), style=s.mayin((22, 44)))
                 + chaqna(s, [(218, 210, 0.6)], 74, 90))


@sahna('a_naqsh', 3)
def a_naqsh_3():
    """Endi bola oʻz naqshini tuzadi: qoshiq, qoshiq, sanchqi — va yana qoshiq, qoshiq, sanchqi. Ona kuzatadi,
    oxirida chapak chaladi; yangi qator ostida halqa."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    turlar = 'qqsqqs'
    X = [140, 164, 188, 216, 240, 264]
    vaqt = [(6, 12), (16, 22), (26, 32), (40, 46), (50, 56), (60, 66)]
    yollar = {'ch': {0: 'dam'}, 'ong': {0: 'dam'}}
    yangi = ''
    for i, (a, b) in enumerate(vaqt):
        yon = 'ch' if i < 3 else 'ong'
        U = (NQ_UYUM[0] + 4 * (i % 3), NQ_UYUM[1])
        Q = (X[i], NQ_Y)
        yollar[yon].update({a - 3: U, a: U, b: (Q[0], Q[1] - 4), b + 2: (Q[0], Q[1] - 4)})
        yangi += f'<g {s.yur(Q, _tash(U, Q, a, b))}>{_anjom(turlar[i])}</g>'
    yollar['ch'][34] = 'dam'
    yollar['ong'][70] = 'dam'
    for yon in ('ch', 'ong'):
        yollar[yon][100] = 'dam'
        _yol(bola, yon, 'dam', yollar[yon])
    bola.qara(-2, 8).kul(0, 99).qis(36, 84).gapir(70, 78, qadam=4, kalit=False)
    ona.qara(9, 7).kul(0, 99).qis(50)
    chapak(ona, 76, 94, marta=3, y=-84, kalit_birga=True)
    uyum = f'<g {s.korin((0, 66), (97, 100), kalit=False)}>{_nq_uyum("qqs")}</g>'
    halqa = _halqa(202, NQ_Y, 80, 24, s.mayin((72, 96)))
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol() + uyum + f'<g {_korin_sikl(s)}>{yangi}</g>' + halqa
                 + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + yurak(132, 84, 1.0, s.suz(76, 96, dy=-16, kalit=False)))


# ---------------- a_nusxa: Nusxa ol ----------------
# Stol ustida ikki minora: onaniki chapda (NS_MX), bolaniki oʻngda (NS_BX). Har birining oldida kubik uyumi.

NS_O = 26                                   # kubik oʻlchami
NS_Y = 254                                  # kubiklar turadigan joy (stol usti, old tomon)
NS_MX, NS_BX = 128, 210
NS_ONA_UYUM = [(76, NS_Y), (100, NS_Y), (88, NS_Y - NS_O)]
NS_BOLA_UYUM = [(262, NS_Y), (286, NS_Y), (274, NS_Y - NS_O)]


def _kub(rang):
    return kubik(0, 0, NS_O, rang, '')


def _qavat(x, i):
    return (x, NS_Y - NS_O * i)


def _ushla(v):
    """Kubikni ushlash nuqtasi (kubik markazi)."""
    return (v[0], v[1] - NS_O / 2)


def _qur(s, odam, yon, harakatlar):
    """harakatlar: [(a, b, P, Q, rang)] — a da P dagi kubikni oladi, b da Q ga qoʻyadi (P, Q — kubik tagi).
    Qoʻl yoʻlini beradi va kubiklarni qaytaradi (oxirgi joyida turgan holati — kalit)."""
    yol, kub = {0: 'dam'}, ''
    for j, (a, b, P, Q, rang) in enumerate(harakatlar):
        yol[a - 4], yol[a] = _ushla(P), _ushla(P)
        yol[b], yol[b + 2] = _ushla(Q), _ushla(Q)
        keyingi = harakatlar[j + 1][0] - 4 if j + 1 < len(harakatlar) else 100
        if keyingi - (b + 2) > 8:
            yol[b + 6] = 'dam'
        kub += f'<g {s.yur(Q, _tash(P, Q, a, b))}>{_kub(rang)}</g>'
    yol[100] = 'dam'
    _yol(odam, yon, 'dam', yol)
    return kub


def _turgan(joylar_ranglar):
    return ''.join(f'<g transform="translate({x} {y})">{_kub(r)}</g>' for (x, y), r in joylar_ranglar)


@sahna('a_nusxa', 1)
def a_nusxa_1():
    """Ona uyumdan uch kubik olib minora quradi: koʻk, qizil, sariq. Keyin bola oʻz uyumidan xuddi shu
    tartibda yonida minora quradi. Ikkala minora yonma-yon turadi; ona quvonadi."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    ranglar = (AQL, ANOR, QUYOSH)
    mk = _qur(s, ona, 'ong', [(6 + 10 * i, 12 + 10 * i, NS_ONA_UYUM[i], _qavat(NS_MX, i), r) for i, r in enumerate(ranglar)])
    bk = _qur(s, bola, 'ong', [(46 + 14 * i, 54 + 14 * i, NS_BOLA_UYUM[i], _qavat(NS_BX, i), r) for i, r in enumerate(ranglar)])
    ona.qara(8, 7).gapir(4, 34, qadam=6, kalit=False).kul(84, 99)
    bola.qara(-8, 7, {0: (-8, 7), 40: (-8, 7), 46: (-2, 8), 100: (-4, 8)}).kul(84, 99).qis(40)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + _sy_stol()
                 + f'<g {_korin_sikl(s)}>{mk}{bk}</g>' + ona.qol_svg('ong') + bola.qol_svg('ong')
                 + chaqna(s, [(NS_MX, 160, 0.7), (NS_BX, 160, 0.7)], 86, 98))


@sahna('a_nusxa', 2)
def a_nusxa_2():
    """Bola koʻk kubikni qoʻygan, keyingisini bilmay ikkilanadi (qoʻli uyum ustida). Ona soʻraydi:
    «Qizili qayerda?» (pufakda qizil kubik va soʻroq) va oʻz minorasidagi qizil kubikni koʻrsatadi.
    Bola qizilni, keyin sariqni qoʻyadi."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    ranglar = (AQL, ANOR, QUYOSH)
    minora = _turgan([(_qavat(NS_MX, i), r) for i, r in enumerate(ranglar)])
    qizil = _ushla(_qavat(NS_MX, 1))
    _yol(ona, 'ong', 'dam', {0: 'dam', 22: 'dam', 28: (qizil[0] - 10, qizil[1] + 2), 44: (qizil[0] - 10, qizil[1] + 2), 50: 'dam', 100: 'dam'})
    ona.qara(8, 7).gapir(22, 36, qadam=4, kalit=False).qatlam('qosh_baland', (22, 44), kalit=False).kul(60, 99)
    ona.bosh(0, {0: 0, 82: 0, 85: 5, 88: 0, 91: 5, 94: 0, 100: 0})
    havo = (NS_BOLA_UYUM[0][0] + 12, NS_Y - 48)
    yol = {0: 'dam', 2: havo, 6: (havo[0] + 12, havo[1]), 10: havo, 14: (havo[0] + 12, havo[1]), 18: 'dam'}
    kub = ''
    for a, b, P, i, r in ((54, 62, NS_BOLA_UYUM[0], 1, ANOR), (70, 78, NS_BOLA_UYUM[1], 2, QUYOSH)):
        Q = _qavat(NS_BX, i)
        yol.update({a - 4: _ushla(P), a: _ushla(P), b: _ushla(Q), b + 2: _ushla(Q)})
        kub += f'<g {s.yur(Q, _tash(P, Q, a, b))}>{_kub(r)}</g>'
    yol[86], yol[100] = 'dam', 'dam'
    _yol(bola, 'ong', 'dam', yol)
    bola.qara(-4, 8, {0: (-4, 8), 6: (4, 8), 12: (-4, 8), 18: (-4, 8), 22: (-8, 2), 40: (-8, 2), 46: (-8, 6), 52: (2, 8), 100: (-2, 8)})
    bola.qatlam('qosh_baland', (0, 22), kalit=False).kul(62, 99).qis(30)
    koʻk = _turgan([(_qavat(NS_BX, 0), AQL)])
    halqa = _halqa(qizil[0], qizil[1], 22, 20, s.mayin((28, 50)))
    savol = _gap(kubik(0, 12, 22, ANOR, ''), _sorov_belgi(0, 0, 1.3), oraliq=28)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + _sy_stol() + minora + koʻk + f'<g {_korin_sikl(s)}>{kub}</g>'
                 + halqa + ona.qol_svg('ong') + bola.qol_svg('ong')
                 + pufak(140, 56, 74, 50, dum=(-26, 44), ich=savol, style=s.mayin((22, 48)))
                 + chaqna(s, [(NS_BX, 160, 0.7)], 80, 94))


@sahna('a_nusxa', 3)
def a_nusxa_3():
    """Almashamiz: bola sariq, qizil, koʻk minora quradi; ona nusxa oladi, lekin ataylab tepaga yashil kubik
    qoʻyadi. Bola xatoni koʻrib kuladi va koʻrsatadi (pufakda koʻk kubik). Ona yashilni olib, koʻkni qoʻyadi."""
    s = Sahna(15)
    ona, bola = _st_odamlar(s)
    ranglar = (QUYOSH, ANOR, AQL)
    bk = _qur(s, bola, 'ong', [(4 + 9 * i, 9 + 9 * i, NS_BOLA_UYUM[i], _qavat(NS_BX, i), r) for i, r in enumerate(ranglar)])
    UY = [(76, NS_Y), (100, NS_Y), (88, NS_Y - NS_O), (52, NS_Y)]     # onaning uyumi: sariq, qizil, yashil, koʻk
    yol, mk = {0: 'dam'}, ''
    for a, b, P, i, r in ((36, 42, UY[0], 0, QUYOSH), (46, 52, UY[1], 1, ANOR), (56, 62, UY[2], 2, MUHIT)):
        Q = _qavat(NS_MX, i)
        yol.update({a - 4: _ushla(P), a: _ushla(P), b: _ushla(Q), b + 2: _ushla(Q)})
        if r != MUHIT:
            mk += f'<g {s.yur(Q, _tash(P, Q, a, b))}>{_kub(r)}</g>'
    tepa = _qavat(NS_MX, 2)
    chet = (100, NS_Y)
    # yashil: uyumdan tepaga (56–62), xato koʻrsatilgach chetga (78–84)
    yashil = {0: UY[2], 56: UY[2], 59: (110, NS_Y - 70), 62: tepa, 78: tepa, 81: (116, NS_Y - 70), 84: chet, 96: chet}
    mk += f'<g {s.yur(chet, yashil)}>{_kub(MUHIT)}</g>'
    mk += f'<g {s.yur(tepa, _tash(UY[3], tepa, 88, 94))}>{_kub(AQL)}</g>'
    yol.update({76: _ushla(tepa), 78: _ushla(tepa), 84: _ushla(chet), 85: _ushla(chet), 86: _ushla(UY[3]), 88: _ushla(UY[3]),
                94: _ushla(tepa), 96: _ushla(tepa), 100: 'dam'})
    _yol(ona, 'ong', 'dam', yol)
    ona.qara(8, 7, {0: (9, 7), 30: (6, 8), 64: (9, 4), 74: (9, 4), 78: (6, 8), 100: (8, 7)}).kul(0, 30).kul(66, 99).qis(52)
    ona.gapir(68, 74, qadam=3, kalit=False)
    kor = (tepa[0] + 18, tepa[1] - 16)
    _yol(bola, 'ch', 'dam', {0: 'dam', 64: 'dam', 68: kor, 76: kor, 80: 'dam', 100: 'dam'})
    bola.qara(-6, 8, {0: (-2, 8), 30: (-8, 6), 100: (-8, 6)}).kul(0, 99).qis(20, 90).qatlam('ogiz_ochiq', (64, 76), kalit=False)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + f'<g {_korin_sikl(s)}>{bk}{mk}</g>' + ona.qol_svg('ong') + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + pufak(268, 58, 52, 50, dum=(-14, 44), ich=kubik(0, 13, 24, AQL, ''), style=s.mayin((64, 82)))
                 + chaqna(s, [(NS_MX, 150, 0.7)], 94, 99))


# ---------------- q_yuzcha: Tuygʻular yuzi ----------------
# Toʻrt oq karta, har birida mum qalamda chizilgan yuz: xursand, xafa, jahldor, qoʻrqqan.

QY_X = [104, 150, 200, 246]
QY_Y = 236                                  # karta markazi (stolda)
QY_TUR = ('xursand', 'xafa', 'jahl', 'qorq')
QY_RANG = (QUYOSH, AQL, ANOR, JAMIYAT)      # har kartaning mum qalam rangi
QY_R = 12


def _his(ifoda, style=''):
    """Yuz chizgʻilari (doirasiz): koʻz, qosh, ogʻiz; (0, 0) — yuz markazi."""
    q = f'fill="none" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    koz = f'<circle cx="-4.5" cy="-2" r="1.8" fill="{SIYOH}"/><circle cx="4.5" cy="-2" r="1.8" fill="{SIYOH}"/>'
    if ifoda == 'xursand':
        ich = koz + f'<path d="M-6 3.5 Q0 9.5 6 3.5" {q}/>'
    elif ifoda == 'xafa':
        ich = koz + f'<path d="M-5.5 8 Q0 3 5.5 8" {q}/><path d="M-8 -6 L-3 -8 M8 -6 L3 -8" {q}/>'
    elif ifoda == 'jahl':
        ich = koz + f'<path d="M-5.5 7 Q0 4.5 5.5 7" {q}/><path d="M-8 -8.5 L-2.5 -5.5 M8 -8.5 L2.5 -5.5" {q}/>'
    else:
        ich = (f'<circle cx="-4.5" cy="-2" r="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/><circle cx="4.5" cy="-2" r="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.6"/>'
               f'<circle cx="-4.5" cy="-2" r="1" fill="{SIYOH}"/><circle cx="4.5" cy="-2" r="1" fill="{SIYOH}"/>'
               f'<ellipse cx="0" cy="6" rx="2.6" ry="3.2" {q}/><path d="M-8 -9 Q-5 -11.5 -2 -9.5 M8 -9 Q5 -11.5 2 -9.5" {q}/>')
    return f'<g {style}>{ich}</g>'


def _qy_karta(i, ich_style='', doira=True):
    """Karta (0, 0) markazda: oq qogʻoz, rangli doira va yuz."""
    d = f'<circle r="{QY_R}" fill="none" stroke="{QY_RANG[i]}" stroke-width="3.4"/>' if doira else ''
    return (f'<rect x="-20" y="-23" width="40" height="46" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>'
            f'<g transform="translate(0 -1)">{d}{_his(QY_TUR[i], ich_style)}</g>')


def _qy_chiz(s, odam, yon, kartalar, rest):
    """kartalar: [(i, a)] — a dan boshlab i-kartaga doira (a..a+10) va yuz (a+11..a+16) chiziladi.
    Qoʻlda mum qalam; qaytaradi: (karta svg, qalam svg)."""
    svg, yol = '', {0: rest}
    for i, a in kartalar:
        cx, cy = QY_X[i], QY_Y - 1
        chiz, vaqt = _chizish(s, _doira_nuqtalar(cx, cy, QY_R, n=10), a, a + 10, rang=QY_RANG[i], eni=3.4, yopiq=True)
        svg += (f'<g transform="translate({cx} {QY_Y})"><rect x="-20" y="-23" width="40" height="46" rx="4" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/></g>'
                + chiz + f'<g transform="translate({cx} {cy})">{_his(QY_TUR[i], s.korin((a + 12, 100)))}</g>')
        yol.update(_qalam_yoli(vaqt, [(a - 4, (cx + 10, cy - 30))], [(a + 12, (cx - 4 - MUM_UCH[0], cy - 2 - MUM_UCH[1])),
                                                                         (a + 14, (cx + 4 - MUM_UCH[0], cy - 2 - MUM_UCH[1])),
                                                                         (a + 16, (cx - MUM_UCH[0], cy + 6 - MUM_UCH[1])),
                                                                         (a + 20, (cx + 12, cy - 30))]))
    yol[100] = rest
    _yol(odam, yon, rest, yol)
    qalam = _qolda(s, odam, yon, _mum(QY_RANG[kartalar[0][0]]))
    return f'<g {_ochir(s, 95, 99)}>{svg}</g>', qalam


@sahna('q_yuzcha', 1)
def q_yuzcha_1():
    """Birga chizamiz: ona mum qalam bilan ikki kartaga yuz chizadi — xursand va xafa; keyin bola qolgan ikkitasiga —
    jahldor va qoʻrqqan. Har yuz chizilgach, chizgan odam yuzga qaraydi."""
    s = Sahna(13)
    ona, bola = _st_odamlar(s)
    ok, oq = _qy_chiz(s, ona, 'ong', [(0, 4), (1, 26)], ST_DAM['ona']['ong'])
    bk, bq = _qy_chiz(s, bola, 'ong', [(2, 50), (3, 72)], ST_DAM['bola']['ong'])
    ona.qara(8, 8).kul(0, 99).gapir(48, 92, qadam=8, kalit=False)
    bola.qara(-6, 8, {0: (-8, 6), 46: (-2, 8), 100: (-2, 8)}).kul(0, 99).qis(30)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + _sy_stol() + ok + bk
                 + ona.qol_svg('ong') + oq + bola.qol_svg('ong') + bq)


def _yomgir(k=1.0):
    """Pufak uchun: yomgʻirli bulut («xafa boʻladigan payt»)."""
    tomchi = ''.join(f'<path d="M{x} {y} q-3 5 0 7 q3 -2 0 -7 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.4"/>' for x, y in ((-9, 6), (0, 9), (9, 6)))
    return (f'<g transform="scale({k})"><path d="M-17 2 Q-21 -8 -11 -9 Q-9 -18 0 -16 Q8 -20 12 -11 Q21 -10 18 0 Q16 4 10 3 H-12 Q-16 4 -17 2 Z" '
            f'fill="{KULRANG_OCH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>{tomchi}</g>')


@sahna('q_yuzcha', 2)
def q_yuzcha_2():
    """Ona xafa kartani olib yuzi yoniga koʻtaradi va xuddi shunday xafa yuz qiladi; qachon xafa boʻlishini
    aytadi (pufakda yomgʻirli bulut). Bola qarab, oʻzi ham xafa yuz qiladi; keyin ikkalasi kuladi."""
    s = Sahna(11)
    ona, bola = _st_odamlar(s)
    qolgan = ''.join(f'<g transform="translate({QY_X[i]} {QY_Y})">{_qy_karta(i)}</g>' for i in (0, 2, 3))
    P, H = (QY_X[1], QY_Y), (130, 128)
    ushla = lambda v: (v[0] + 4, v[1] + 18)
    ona.qol('ong', _koz_ostida(ona, 'ong', ushla(H)), {p: _koz_ostida(ona, 'ong', v) for p, v in
               {0: ST_DAM['ona']['ong'], 4: ushla(P), 8: ushla(P), 18: ushla(H), 76: ushla(H), 86: ushla(P), 90: ushla(P), 96: ST_DAM['ona']['ong'], 100: ST_DAM['ona']['ong']}.items()}, tomon='past')
    karta = f'<g {s.yur(H, {0: P, 8: P, 18: H, 76: H, 86: P, 100: P})}>{_qy_karta(1)}</g>'
    ona.qara(8, 8, {0: (8, 8), 18: (8, 8), 22: (9, 3), 74: (9, 3), 80: (8, 8), 100: (8, 8)})
    for nom in ('qosh_xafa', 'ogiz_xafa'):
        ona.qatlam(nom, (20, 74))
    ona.gapir(42, 62, qadam=5, kalit=False).kul(82, 99)
    bola.qara(-6, 4, {0: (-4, 8), 16: (-8, 3), 100: (-8, 3)})
    for nom in ('qosh_xafa', 'ogiz_xafa'):
        bola.qatlam(nom, (56, 78), kalit=False)
    bola.kul(82, 99).qis(30, 70)
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz() + _sy_stol() + qolgan + karta + ona.qol_svg('ong')
                 + pufak(210, 50, 60, 48, dum=(-56, 50), ich=_yomgir(), style=s.mayin((40, 66)))
                 + chaqna(s, [(150, 150, 0.6), (250, 170, 0.6)], 84, 98))


QD_Y = 92                                   # devordagi kartalar markazi
QD_X = [118, 166, 214, 262]


def _skotch(x, y):
    return f'<rect x="{x - 9}" y="{y - 4}" width="18" height="8" rx="1.5" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="1.4" transform="rotate(-8 {x} {y})"/>'


@sahna('q_yuzcha', 3)
def q_yuzcha_3():
    """Kartalar devorga ilinadi: ona oxirgisini (xursand) iladi. Sariq halqa har kartada bir xil toʻxtaydi —
    hech biri «yomon» emas. Bola qoʻrqqan yuzga qarab, kaftlarini
    yuziga qoʻyib shunday yuz qiladi; ona bosh irgʻab jilmayadi."""
    s = Sahna(12)
    ona = Ona(s, 62, k=0.96, holat='tik').qara(5, -3)
    bola = _bola(s, 268, k=0.92).qara(-4, -5)
    devor = f'<rect x="0" y="0" width="{ENI}" height="{YER - 40}" fill="{OQ}" opacity="0.35"/>'
    kartalar = ''
    for i in (1, 2, 3):
        x = QD_X[i]
        kartalar += f'<g transform="translate({x} {QD_Y})">{_qy_karta(i)}</g>' + _skotch(x, QD_Y - 23)
    J = (QD_X[0], QD_Y)
    qol = (J[0] - 2, J[1] + 14)
    ona.qol('ong', ona.mahalliy(*qol), {0: ona.mahalliy(*qol), 16: ona.mahalliy(*qol), 22: 'dam', 100: 'dam'})
    birinchi = f'<g transform="translate({J[0]} {J[1]})">{_qy_karta(0)}</g>' + f'<g {s.korin((14, 100))}>{_skotch(J[0], J[1] - 23)}</g>'
    halqa = ''.join(_halqa(QD_X[i], QD_Y, 28, 31, s.mayin((24 + 10 * i, 32 + 10 * i), kalit=False)) for i in range(4))
    for yon, z in (('ch', -1), ('ong', 1)):
        yuz = (z * 17, -110)
        bola.qol(yon, 'dam', {0: 'dam', 64: 'dam', 70: yuz, 86: yuz, 92: 'dam', 100: 'dam'})
    bola.qara(-4, -5, {0: (-4, -5), 64: (-3, -6), 88: (-3, -6), 92: (-5, 0), 100: (-4, -5)})
    bola.qatlam('ogiz_o', (70, 88), kalit=False).qatlam('qosh_baland', (70, 88), kalit=False).kul(0, 66).kul(92, 99)
    ona.kul(0, 99).bosh(0, {0: 0, 76: 0, 79: 5, 82: 0, 85: 5, 88: 0, 100: 0}).qara(5, -3, {0: (5, -3), 70: (6, 2), 100: (6, 2)})
    return s.svg(devor + soya(62, 40) + soya(268, 26) + kartalar + birinchi + halqa + ona.chiz() + bola.chiz()
                 + chaqna(s, [(190, 140, 0.6)], 88, 98))


# ---------------- a_uxla: Uxlayotgan mushuklar ----------------
# Yumshoq toʻshak (yuqoridan biroz) ustida bola va opasi. Ona chapda tizzada. Mushuk boʻlganda boshda quloqchalar.

UX_ONA = 58
UX_BOLALAR = ((196, 'ogil'), (278, 'qiz'))  # tik turganda x
UX_YOTOQ = ((300, YER - 38, 'qiz'), (312, YER - 16, 'ogil'))   # yotganda: oyoq uchi (x, y)
UX_K = 0.86


def _ux_toshak():
    return gilam(226, YER - 30, 220, 60, QALB_FON) + f'<rect x="116" y="{YER - 6}" width="220" height="11" rx="5" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'


def _ux_bola(s, x, tur, k=UX_K, **kw):
    return (_ortoq if tur == 'qiz' else _bola)(s, x, k=k, **kw)


def _quloqcha():
    """Mushuk quloqchalari (bosh koordinatasida, tepada)."""
    return ''.join(f'<path d="M{z * 7} -146 L{z * 18} -165 L{z * 25} -139 Z" fill="{SIYOH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
                   f'<path d="M{z * 11} -146 L{z * 18} -159 L{z * 22} -142 Z" fill="{PUSHTI}"/>' for z in (-1, 1))


def _yotganlar(s, style='', uxla=True):
    """Toʻshakda yotgan ikki bola (koʻzlari yumuq), opasi orqada."""
    svg = ''
    for x, y, tur in UX_YOTOQ:
        b = _ux_bola(s, x, tur, y=y, burilish=-90)
        if uxla:
            b.uxla()
        svg += b.chiz()
    return f'<g {style}>{svg}</g>'


def _mushuklar(s, a, b, style='', miyov=()):
    """Tik turgan «mushuklar»: quloqchali, kaftlari panja boʻlib yuz oldida; a..b da panjalar chayqaladi."""
    svg = ''
    for j, (x, tur) in enumerate(UX_BOLALAR):
        bola = _ux_bola(s, x, tur).qara(-4, 2).kul(0, 99).bosh_ust(_quloqcha())
        for yon, z in (('ch', -1), ('ong', 1)):
            p, q = (z * 13, -112), (z * 13, -120)
            bola.qol(yon, p, {0: p, a: p, (a + b) / 2: q, b: p, 100: p})
        for m, n_ in miyov:
            bola.qatlam('ogiz_o', (m + 2 * j, n_ + 2 * j), kalit=False)
        svg += soya(x, 20) + bola.chiz()
    return f'<g {style}>{svg}</g>'


def _alla(s, a, b, kalit=True):
    return (nota(150, 96, 1.2, s.suz(a, a + (b - a) * 0.6, dx=10, dy=-28, kalit=kalit))
            + nota(176, 130, 1.0, s.suz(a + (b - a) * 0.4, b, dx=8, dy=-26, kalit=False), rang=QUYOSH, juft=True))


@sahna('a_uxla', 1)
def a_uxla_1():
    """Ona qisqa alla aytadi (notalar, pufakda oy). Bola va opasi yumshoq toʻshakda qimirlamay «uxlaydi»:
    koʻzlari yumuq, tepada «z» belgilari."""
    s = Sahna(9)
    ona = Ona(s, UX_ONA, k=1.0).qara(6, 3).kul(0, 99).gapir(6, 90, qadam=10)
    uy = ''.join(uyqu(180 + i * 15, 176 - i * 17, 0.8 + i * 0.2, s.suz(10 + i * 26, 60 + i * 18, dx=6, dy=-12, kalit=i < 2)) for i in range(3))
    return s.svg(soya(UX_ONA, 52) + _ux_toshak() + ona.chiz() + _yotganlar(s) + _alla(s, 0, 96) + uy
                 + pufak(112, 46, 50, 44, dum=(-24, 40), ich=narsa('oy', 0, 0, 30), style=s.mayin((4, 94))))


@sahna('a_uxla', 2)
def a_uxla_2():
    """Ona aytadi: «Uygʻonamiz… mushuk!» (pufakda mushuk). Bolalar sakrab turadi — boshida quloqchalar,
    kaftlari panja boʻlib yuz oldida, «miyov» deyishadi. Ona ham panja qilib kuladi."""
    s = Sahna(9)
    ona = Ona(s, UX_ONA, k=1.0).qara(6, 2).kul(0, 99).gapir(8, 24, qadam=5, kalit=False)
    for yon, z in (('ch', -1), ('ong', 1)):
        p = (z * 14, -88)
        ona.qol(yon, p, {0: 'dam', 30: 'dam', 36: p, 96: p, 100: 'dam'})
    yot = _yotganlar(s, s.korin((0, 32), (97, 100), kalit=False))
    tur = _mushuklar(s, 50, 70, s.korin((32, 97)), miyov=((48, 60), (72, 84)))
    uy = uyqu(180, 176, 0.9, s.suz(0, 20, dx=6, dy=-12, kalit=False))
    return s.svg(soya(UX_ONA, 52) + _ux_toshak() + ona.chiz() + yot + tur + uy
                 + chaqna(s, [(214, 70, 0.7), (290, 70, 0.7)], 32, 46)
                 + pufak(126, 46, 54, 50, dum=(-30, 46), ich=_mushuk_belgi(0.6), style=s.mayin((10, 40))))


@sahna('a_uxla', 3)
def a_uxla_3():
    """Yana «uxlash vaqti»: ona allani boshlaydi (pufakda oy). «Mushuklar» toʻshakka yotadi va yana
    qimirlamay qoladi — koʻzlari yumuq, tepada «z»."""
    s = Sahna(9)
    ona = Ona(s, UX_ONA, k=1.0).qara(6, 3).kul(0, 99).gapir(14, 92, qadam=10)
    tur = _mushuklar(s, 2, 12, s.korin((0, 30), (97, 100), kalit=False))
    yot = _yotganlar(s, s.korin((30, 97)))
    uy = ''.join(uyqu(180 + i * 15, 176 - i * 17, 0.8 + i * 0.2, s.suz(44 + i * 14, 80 + i * 8, dx=6, dy=-12, kalit=i < 2)) for i in range(3))
    return s.svg(soya(UX_ONA, 52) + _ux_toshak() + ona.chiz() + tur + yot + _alla(s, 16, 96) + uy
                 + pufak(112, 46, 50, 44, dum=(-24, 40), ich=narsa('oy', 0, 0, 30), style=s.mayin((12, 94))))
