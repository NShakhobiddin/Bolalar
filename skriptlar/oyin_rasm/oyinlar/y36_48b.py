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
from .y18_24b import _korin_sikl, _halqa, _qisqich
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
        yol.update({a - (4 if i else 2): OL, a: OL, b: (Q[0], Q[1] - 4), b + 3: (Q[0], Q[1] - 4)})
        qolda += f'<g {s.korin((a, b + 1), kalit=False)}><g {s.yur(Q, _tash(OL, Q, a, b, oxiri=b + 1))}>{_anjom(turlar[i])}</g></g>'
        stolda += f'<g transform="translate({Q[0]} {Q[1]})"><g {s.korin((b + 1, 97))}>{_anjom(turlar[i])}</g></g>'
    yol[vaqt[-1][1] + 8] = yol[100] = 'dam'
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
    navbatma(yollar['ch'], vaqt[:3], kotar=2, yaqin=3)
    navbatma(yollar['ong'], vaqt[3:], kotar=2, yaqin=3)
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
    devor = f'<rect class="fon" x="0" y="0" width="{ENI}" height="{YER - 40}" fill="{OQ}" opacity="0.35"/>'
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


# ---------------- t_tabiat: Tabiat xazinasi ----------------
# Parkda: maysa, daraxt. Ona qoʻlida rasmli roʻyxat (barg, tosh, pat, tayoq, gul), bola qoʻlida sumkacha.

TB_TUR = ('barg', 'tosh', 'pat', 'tayoq', 'gul')


def _tb_narsa(tur, k=1.0, poya=0):
    """Tabiat narsasi, (0, 0) — markazi. poya: gulning yerdagi poyasi uzunligi (pastga)."""
    sw = 2 / k
    if tur == 'barg':
        ich = (f'<path d="M-12 8 Q-14 -6 0 -12 Q10 -14 13 -11 Q14 2 2 9 Q-6 13 -12 8 Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
               f'<path d="M-14 11 L-10 7 Q0 -1 9 -8" fill="none" stroke="{SIYOH}" stroke-width="{1.5 / k:.2f}" stroke-linecap="round"/>')
    elif tur == 'tosh':
        ich = (f'<path d="M-13 6 Q-15 -4 -6 -8 Q4 -12 11 -5 Q16 2 10 7 Q0 10 -13 6 Z" fill="{KULRANG_OCH}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
               f'<path d="M-6 -3 Q-2 -6 3 -5" fill="none" stroke="{OQ}" stroke-width="{2 / k:.2f}" stroke-linecap="round"/>')
    elif tur == 'pat':
        ich = (f'<path d="M-12 12 Q-10 -4 4 -12 Q12 -15 13 -12 Q12 -2 0 6 Q-6 10 -12 12 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
               f'<path d="M-14 14 Q-2 2 12 -11 M-4 3 L-6 -3 M1 -2 L0 -8 M-2 6 L4 7 M3 1 L9 1" fill="none" stroke="{SIYOH}" stroke-width="{1.3 / k:.2f}" stroke-linecap="round"/>')
    elif tur == 'tayoq':
        ich = (f'<path d="M-15 7 L14 -6 M3 -1 L7 -11" stroke="{SIYOH}" stroke-width="{6.4 / k:.2f}" stroke-linecap="round"/>'
               f'<path d="M-15 7 L14 -6 M3 -1 L7 -11" stroke="{TANA}" stroke-width="{3 / k:.2f}" stroke-linecap="round"/>')
    else:
        barg = (f'<path d="M0 {12 + poya * 0.5:.1f} Q9 {6 + poya * 0.5:.1f} 12 {10 + poya * 0.5:.1f} Q6 {16 + poya * 0.5:.1f} 0 {12 + poya * 0.5:.1f} Z" '
                f'fill="{UYCHA}" stroke="{SIYOH}" stroke-width="{1.5 / k:.2f}"/>') if poya else ''
        ich = (f'<path d="M0 4 V{8 + poya}" stroke="{SIYOH}" stroke-width="{4.6 / k:.2f}" stroke-linecap="round"/><path d="M0 4 V{8 + poya}" stroke="{UYCHA}" stroke-width="{2 / k:.2f}" stroke-linecap="round"/>'
               + barg + ''.join(f'<circle cx="{6.5 * math.cos(math.radians(a)):.1f}" cy="{6.5 * math.sin(math.radians(a)):.1f}" r="5.2" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="{1.6 / k:.2f}"/>'
                                for a in range(-90, 270, 72))
               + f'<circle r="3.6" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="{1.5 / k:.2f}"/>')
    return f'<g transform="scale({k})">{ich}</g>'


TB_RY = 19                                  # roʻyxatda belgilar oraligʻi


def _royxat():
    """Rasmli roʻyxat (qogʻoz): (0, 0) — markazi; belgilar tepadan pastga."""
    h = TB_RY * 5 + 8
    ich = ''.join(f'<g transform="translate(0 {-h / 2 + 4 + TB_RY * (i + 0.5):.1f})">{_tb_narsa(t, 0.62)}</g>' for i, t in enumerate(TB_TUR))
    return f'<rect x="-15" y="{-h / 2}" width="30" height="{h}" rx="3" fill="{OQ}" stroke="{SIYOH}" stroke-width="2"/>' + ich


def _tb_fon():
    from .y60_72 import _maysa
    return _maysa()


def _tb_ona(s, x=56):
    """Ona tik turibdi, oʻng qoʻlida roʻyxat (koʻkragi oldida). Qaytaradi: (ona, roʻyxat svg, roʻyxat markazi)."""
    ona = Ona(s, x, k=0.92, holat='tik').qara(5, 3)
    q = (30, -84)
    ona.qol('ong', q)
    h = ona.sahnaga(*q)
    M = (h[0] + 6, h[1] + 40)
    return ona, f'<g transform="translate({M[0]:.1f} {M[1]:.1f})">{_royxat()}</g>', M


def _ry_halqa(M, i, style):
    y = M[1] - (TB_RY * 5 + 8) / 2 + 4 + TB_RY * (i + 0.5)
    return f'<rect x="{M[0] - 13:.1f}" y="{y - 9:.1f}" width="26" height="18" rx="5" fill="none" stroke="{QUYOSH}" stroke-width="3.2" {style}/>'


@sahna('t_tabiat', 1)
def t_tabiat_1():
    """Parkda qidiramiz: ona roʻyxatdagi rasmni birma-bir koʻrsatadi (sariq ramka), bola atrofga qarab
    topadi va koʻrsatadi: barg, tosh, pat, tayoq, gul — har biri topilganda sariq halqa ichida."""
    s = Sahna(12)
    ona, ry, M = _tb_ona(s)
    bola = _bola(s, 146, k=0.92).qara(5, 2)
    joy = {'barg': (206, YER - 6), 'tosh': (244, YER - 4), 'pat': (172, YER - 4), 'tayoq': (280, YER - 4), 'gul': (296, YER - 40)}
    narsalar = (''.join(f'<g transform="translate({joy[t][0]} {joy[t][1]})">{_tb_narsa(t, 1.3)}</g>' for t in TB_TUR[:4])
                + f'<g transform="translate({joy["gul"][0]} {joy["gul"][1]})">{_tb_narsa("gul", 1.3, poya=26)}</g>')
    halqa, yol, qara = '', {0: 'dam'}, {0: (5, 2)}
    for i, t in enumerate(TB_TUR):
        a = 6 + 18 * i
        x, y = joy[t]
        halqa += _ry_halqa(M, i, s.mayin((a, a + 16), kalit=False)) + _halqa(x, y, 24, 21, s.mayin((a + 6, a + 16), kalit=False))
        kor = _yetkaz(bola, 'ong', bola.mahalliy(x, y - 20))
        yol.update({a + 4: 'dam', a + 8: kor, a + 14: kor, a + 17: 'dam'})
        qara.update({a + 2: (6, 4), a + 6: (6, 6), a + 16: (6, 6)})
    yol[100] = 'dam'
    bola.qol('ong', 'dam', yol).qara(5, 2, qara).kul(0, 99).qis(20, 60)
    ona.kul(0, 99).gapir(6, 96, qadam=10, kalit=False)
    return s.svg(_tb_fon() + daraxt(318, YER - 2, 0.7) + soya(56, 36) + soya(146, 22) + narsalar + ona.chiz(qolsiz=('ong',)) + ry
                 + ona.qol_svg('ong') + bola.chiz() + halqa)


def _tb_sumka(ich=''):
    """Kichik mato sumkacha: (0, 0) — dastasi (kaft), sumka pastga osilgan. ich — ogʻzidan chiqib turgan narsalar."""
    return (f'<path d="M-8 6 Q-8 -4 0 -4 Q8 -4 8 6" fill="none" stroke="{SIYOH}" stroke-width="2.4"/>'
            + ich + f'<path d="M-14 6 H14 L12 32 Q0 36 -12 32 Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M-9 14 H9" stroke="{OQ}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>')


@sahna('t_tabiat', 2)
def t_tabiat_2():
    """Topganini sumkaga soladi: daraxtdan barg aylanib tushadi, bola ushlab oladi va sumkasiga soladi;
    keyin uzun poyali gulni olib, u ham sumkaga. Roʻyxatda shu rasmlar sariq ramkada; ona quvonadi."""
    s = Sahna(11)
    ona, ry, M = _tb_ona(s, x=52)
    BX = 196
    bola = _bola(s, BX, k=0.92).qara(5, 0)
    sq = (-6, -62)
    bola.qol('ch', sq)
    S = bola.sahnaga(*sq)
    ogiz = (S[0] + 4, S[1] + 4)
    tut = (24, -112)
    T_ = bola.sahnaga(*tut)
    G = (BX + 28, YER)
    gb = bola.sahnaga(30, -64)
    bola.qol('ong', 'dam', {0: 'dam', 16: 'dam', 24: tut, 30: tut, 38: bola.mahalliy(*ogiz), 42: bola.mahalliy(*ogiz), 48: 'dam',
                            54: 'dam', 60: (30, -64), 64: (30, -64), 72: bola.mahalliy(*ogiz), 76: bola.mahalliy(*ogiz), 82: 'dam', 100: 'dam'})
    bola.qara(5, 0, {0: (6, -6), 28: (6, -4), 32: (-2, 6), 44: (4, 6), 56: (6, 4), 70: (-2, 6), 82: (0, 2), 100: (0, 2)})
    bola.kul(0, 99).qis(12, 50, 90)
    # barg: shoxdan aylanib tushadi (0–30), qoʻlda sumkaga (30–42), keyin ichida
    B0 = (T_[0] + 34, 96)
    barg_yol = {0: B0, 6: B0, 12: (T_[0] + 14, 120), 18: (T_[0] + 30, 140), 24: (T_[0] + 6, T_[1] - 6), 30: (T_[0] + 2, T_[1] - 6),
                38: (ogiz[0], ogiz[1] - 6), 42: (ogiz[0], ogiz[1] + 2), 100: (ogiz[0], ogiz[1] + 2)}
    barg = f'<g {s.korin((0, 42), (97, 100), kalit=False)}><g {s.yur(B0, barg_yol)}>{_tb_narsa("barg", 0.9)}</g></g>'
    gul_yol = {0: (gb[0], gb[1] + 4), 60: (gb[0], gb[1] + 4), 64: (gb[0], gb[1] - 4), 72: (ogiz[0] + 2, ogiz[1] - 14), 76: (ogiz[0] + 2, ogiz[1] - 6), 100: (ogiz[0] + 2, ogiz[1] - 6)}
    gul = f'<g {s.korin((0, 76), (97, 100))}><g {s.yur(gul_yol[0], gul_yol)}>{_tb_narsa("gul", 0.9, poya=20)}</g></g>'
    ichida = (f'<g {s.korin((42, 97), kalit=False)}><g transform="translate(-4 4) rotate(-20)">{_tb_narsa("barg", 0.7)}</g></g>'
              f'<g {s.korin((76, 97), kalit=False)}><g transform="translate(5 -2)">{_tb_narsa("gul", 0.7)}</g></g>')
    sumka = bola.kaftda('ch', _tb_sumka(ichida))
    halqa = _ry_halqa(M, 0, s.mayin((32, 50), kalit=False)) + _ry_halqa(M, 4, s.mayin((66, 84), kalit=False))
    ona.kul(0, 99).qara(5, 3, {0: (5, -2), 20: (5, -2), 34: (6, 3), 100: (6, 3)}).gapir(44, 52, qadam=4, kalit=False).gapir(78, 86, qadam=4, kalit=False)
    return s.svg(_tb_fon() + daraxt(BX + 76, YER - 2, 0.78) + soya(52, 36) + soya(BX, 22) + ona.chiz(qolsiz=('ong',)) + ry + ona.qol_svg('ong')
                 + halqa + bola.chiz(qolsiz=('ong',)) + gul + sumka + bola.qol_svg('ong') + barg
                 + chaqna(s, [(BX - 10, 150, 0.6)], 78, 94))


@sahna('t_tabiat', 3)
def t_tabiat_3():
    """Uyda: qoʻllar yuvilgan (pufakda sovun). Topilganlar stolga terib qoʻyilgan. Bola bargni koʻtarib
    gapiradi, keyin ona toshni koʻrsatib soʻraydi; gaplashayotgan narsa sariq halqada."""
    s = Sahna(11)
    ona, bola = _st_odamlar(s)
    X = [104, 146, 188, 230, 272]
    Y = 240
    tartib = ('tosh', 'pat', 'tayoq', 'gul', 'barg')
    stolda = ''
    for x, t in zip(X, tartib):
        if t != 'barg':
            stolda += f'<g transform="translate({x} {Y})">{_tb_narsa(t, 1.3)}</g>'
    P = (X[4], Y)
    H = (292, 168)
    _yol(bola, 'ong', 'dam', {0: 'dam', 18: 'dam', 24: (P[0], P[1] - 4), 28: (P[0], P[1] - 4), 36: (H[0] + 4, H[1] + 10), 56: (H[0] + 4, H[1] + 10),
                              64: (P[0], P[1] - 4), 66: (P[0], P[1] - 4), 72: 'dam', 100: 'dam'})
    barg = f'<g {s.yur(P, {0: P, 28: P, 36: H, 56: H, 64: P, 100: P})}>{_tb_narsa("barg", 1.3)}</g>'
    bola.qara(-2, 6, {0: (-6, 4), 20: (2, 8), 32: (4, -2), 56: (4, -2), 62: (-6, 6), 100: (-6, 6)}).kul(0, 99).gapir(34, 54, qadam=5, kalit=False)
    kor = (X[0] + 8, Y - 18)
    _yol(ona, 'ong', 'dam', {0: 'dam', 64: 'dam', 70: kor, 90: kor, 96: 'dam', 100: 'dam'})
    ona.qara(8, 6, {0: (8, 6), 30: (9, 2), 60: (9, 2), 66: (6, 8), 100: (6, 8)}).kul(0, 99).gapir(68, 86, qadam=5, kalit=False)
    halqa = _halqa(H[0], H[1], 22, 20, s.mayin((36, 58), kalit=False)) + _halqa(X[0], Y, 24, 20, s.mayin((68, 94), kalit=False))
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ong',)) + _sy_stol() + stolda + halqa + barg
                 + ona.qol_svg('ong') + bola.qol_svg('ong')
                 + pufak(120, 54, 56, 46, dum=(-24, 42), ich=narsa('sovun', 0, 0, 34), style=s.mayin((2, 18)))
                 + pufak(272, 76, 56, 46, dum=(-34, 38), ich=_tb_narsa('barg', 1.1), style=s.mayin((36, 56), kalit=False))
                 + pufak(120, 54, 56, 46, dum=(-24, 42), ich=_tb_narsa('tosh', 1.1), style=s.mayin((70, 90), kalit=False)))


# ---------------- t_ombir: Qisqich bilan tashiymiz ----------------
# Stol ustida ikki kosa (A — chapda, B — oʻngda), qogʻoz sharchalar, oshxona qisqichi; keyin likopcha va kir qisqichlar.

OM_A, OM_B = (184, 240), (264, 240)          # kosalar markazi
OM_K = 1.3
OM_UCH = 34                                  # kaftdan qisqich uchigacha (pastga)
OM_RANG = (OQ, QUYOSH_OCH, AQL_FON)


def _sharcha(r=7.5, rang=OQ):
    """Gʻijimlangan qogʻoz sharcha: (0, 0) — markazi."""
    return (f'<circle r="{r}" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M{-r * 0.6:.1f} {-r * 0.1:.1f} L{-r * 0.1:.1f} {-r * 0.4:.1f} L{r * 0.3:.1f} {r * 0.1:.1f} M{-r * 0.2:.1f} {r * 0.5:.1f} L{r * 0.5:.1f} {-r * 0.5:.1f}" '
            f'fill="none" stroke="{SIYOH}" stroke-width="1" stroke-linecap="round" opacity="0.55"/>')


def _varaq(rang=OQ):
    """Tekis qogʻoz varaq (qoʻllarda): (0, 0) — markazi."""
    return (f'<path d="M-16 -12 L14 -14 L16 12 L-14 13 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M-10 -5 H9 M-10 1 H9 M-10 7 H4" stroke="{SIYOH}" stroke-width="1" opacity="0.25"/>')


def _ombir(s, kalit, kadrlar):
    """Oshxona qisqichi: (0, 0) — kaft (tutqich), uchlari pastda OM_UCH da; burchak — har pallaning ochilishi."""
    palla = lambda z: (f'<path d="M0 -8 L{z * 3} -6 L{z * 3.5} {OM_UCH - 4} Q{z * 4} {OM_UCH + 1} {z * 1} {OM_UCH + 1}" fill="none" stroke="{SIYOH}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<path d="M0 -8 L{z * 3} -6 L{z * 3.5} {OM_UCH - 4} Q{z * 4} {OM_UCH + 1} {z * 1} {OM_UCH + 1}" fill="none" stroke="{KULRANG_OCH}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
    return ''.join(f'<g {s.bur(z * kalit, {p: z * v for p, v in kadrlar.items()}, nuqta=(0, -8))}>{palla(z)}</g>' for z in (-1, 1))


def _om_kosa(P, rang=KUBIK):
    """Kosa ikki qism: (orqa — ogʻzi, old — tanasi); sharchalar orasida chiziladi va ichida koʻrinadi."""
    x, y, k = P[0], P[1], OM_K
    sw = KONTUR / k
    g = lambda ich: f'<g transform="translate({x} {y}) scale({k})">{ich}</g>'
    orqa = g(f'<ellipse cx="0" cy="-6" rx="19" ry="5.5" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>')
    old = g(f'<path d="M-19 -6 Q0 -1 19 -6 Q19 14 0 14 Q-19 14 -19 -6 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-11 4 Q0 9 11 4" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>')
    return orqa, old


def _kosalar(ich):
    ao, ad = _om_kosa(OM_A)
    bo, bd = _om_kosa(OM_B, AQL)
    return ao + bo + ich + ad + bd


def _kosada(P, i, n_=3):
    """Kosa ichidagi i-sharcha joyi (ustidan koʻrinadi)."""
    return (P[0] + (i - (n_ - 1) / 2) * 12, P[1] - 6 * OM_K - 1 - (3 if i == 1 else 0))


@sahna('t_ombir', 1)
def t_ombir_1():
    """Qogʻozdan sharcha yasaymiz: ona varaqni gʻijimlab sharcha qiladi va kosaga soladi; keyin bola ham
    ikki qoʻllab gʻijimlaydi va oʻz sharchasini kosaga tashlaydi."""
    s = Sahna(10)
    ona, bola = _st_odamlar(s)
    # ona: varaq oʻng qoʻlida (koʻkrak oldida), 4–20 gʻijimlanadi, 22–28 kosaga
    OH = (118, 196)
    _yol(ona, 'ong', 'dam', {0: OH, 20: OH, 28: (_kosada(OM_A, 0)[0], OM_A[1] - 22), 31: (_kosada(OM_A, 0)[0], OM_A[1] - 22), 36: 'dam', 100: 'dam'})
    ona.qol('ong', ona._kaft['ong'][0], ona._kaft['ong'][1])
    f = lambda m: T(f'scale({m})')
    gij = lambda a, b: (s.harakat(f(0.01), {0: f(1), a: f(1), b: f(0.01), 100: f(0.01)}),
                        s.harakat(f(1), {0: f(0.01), a: f(0.01), b: f(1), 100: f(1)}))
    v1, sh1 = gij(6, 20)
    ona_v = _qolda(s, ona, 'ong', f'<g {v1}>{_varaq()}</g>', ofset=(4, -14), ko=[(0, 22)], kalit=False)
    t1 = _kosada(OM_A, 0)
    sh_ona = f'<g {s.yur(t1, {0: (OH[0] + 4, OH[1] - 14), 20: (OH[0] + 4, OH[1] - 14), 28: (t1[0], t1[1] - 14), 32: t1, 100: t1})}><g {sh1}>{_sharcha()}</g></g>'
    ona.qara(8, 7, {0: (8, 4), 26: (8, 8), 100: (8, 8)}).kul(0, 99)
    # bola: ikki qoʻllab varaq (40–62 gʻijimlanadi), keyin 66–74 kosaga tashlaydi
    BM = (226, 196)
    _yol(bola, 'ch', 'dam', {0: 'dam', 34: 'dam', 40: (BM[0] - 14, BM[1]), 62: (BM[0] - 4, BM[1]), 66: 'dam', 100: 'dam'})
    t2 = _kosada(OM_A, 2)
    _yol(bola, 'ong', 'dam', {0: 'dam', 34: 'dam', 40: (BM[0] + 14, BM[1]), 62: (BM[0] + 4, BM[1]), 70: (t2[0] + 6, t2[1] - 20), 74: (t2[0] + 6, t2[1] - 20), 80: 'dam', 100: 'dam'})
    v2, sh2 = gij(44, 62)
    bola_v = f'<g {s.korin((38, 64), kalit=False)}><g transform="translate({BM[0]} {BM[1] - 2})"><g {v2}>{_varaq(QUYOSH_OCH)}</g></g></g>'
    sh_bola = f'<g {s.korin((44, 100))}><g {s.yur(t2, {0: BM, 62: BM, 70: (t2[0] + 4, t2[1] - 20), 76: t2, 100: t2})}><g {sh2}>{_sharcha(rang=QUYOSH_OCH)}</g></g></g>'
    bola.qara(-4, 6, {0: (-8, 4), 30: (-8, 6), 38: (0, 6), 100: (-6, 7)}).kul(0, 99).qis(30, 86)
    oldin = _sharcha().join([f'<g transform="translate({_kosada(OM_A, 1)[0]} {_kosada(OM_A, 1)[1]})">', '</g>'])
    return s.svg(ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch', 'ong')) + _sy_stol()
                 + _kosalar(f'<g {_korin_sikl(s)}>{oldin}{sh_ona}{sh_bola}</g>')
                 + ona.qol_svg('ong') + ona_v + bola.qol_svg('ch') + bola.qol_svg('ong') + bola_v
                 + chaqna(s, [(OM_A[0], OM_A[1] - 40, 0.6)], 78, 92))


@sahna('t_ombir', 2)
def t_ombir_2():
    """Bola oshxona qisqichi bilan sharchalarni birma-bir chap kosadan olib, oʻng kosaga oʻtkazadi:
    qisqich ochiladi, sharchani qisadi, koʻtarib oʻtkazadi, qoʻyib yuboradi. Ona kuzatib quvonadi."""
    s = Sahna(12)
    ona, bola = _st_odamlar(s)
    OCH, YOP = 12, 3
    yol, bur, shar = {0: 'dam'}, {0: OCH}, ''
    for i in range(3):
        a = 8 + 30 * i
        A, B = _kosada(OM_A, i), _kosada(OM_B, i)
        Ah, Bh = (A[0], A[1] - OM_UCH - 2), (B[0], B[1] - OM_UCH - 2)
        yol.update({a - 3: (Ah[0], Ah[1] - 16), a: Ah, a + 4: Ah, a + 8: (Ah[0] + 16, Ah[1] - 24), a + 14: (Bh[0], Bh[1] - 18), a + 16: Bh, a + 19: Bh, a + 21: (Bh[0], Bh[1] - 18)})
        bur.update({a: OCH, a + 3: YOP, a + 16: YOP, a + 18: OCH})
        sy = {p: (v[0], v[1] + OM_UCH + 2) for p, v in yol.items() if a + 3 <= p <= a + 16}
        sy.update({0: A, a + 3: A, a + 16: B, 100: B})
        shar += f'<g {s.yur(B, sy)}>{_sharcha(rang=OM_RANG[i])}</g>'
    yol[95], yol[100] = 'dam', 'dam'
    _yol(bola, 'ong', 'dam', yol)
    ombir = _qolda(s, bola, 'ong', _ombir(s, OCH, bur))
    bola.qara(-6, 8).kul(0, 99).qis(30, 70).qatlam('ogiz_til', (10, 90), kalit=False)
    ona.qara(9, 7).kul(0, 99).gapir(90, 96, qadam=3, kalit=False)
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ong',)) + _sy_stol()
                 + _kosalar(f'<g {_korin_sikl(s)}>{shar}</g>')
                 + bola.qol_svg('ong') + ombir + chaqna(s, [(OM_B[0], OM_B[1] - 40, 0.6)], 90, 98))


OM_L = (214, 226)                            # likopcha markazi (keng stolda)
OM_LR = 30
OM_STOL = 170                                # keng stol usti (bu sahnada stol kattaroq koʻrinadi)
OM_QK = 1.1                                 # kir qisqich kichraytirilgan


def _likopcha():
    x, y = OM_L
    return (f'<circle cx="{x}" cy="{y}" r="{OM_LR}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<circle cx="{x}" cy="{y}" r="{OM_LR - 9}" fill="none" stroke="{SIYOH}" stroke-width="1.4" opacity="0.35"/>')


@sahna('t_ombir', 3)
def t_ombir_3():
    """Bola kir qisqichlarni birma-bir sariq likopcha chetiga qistiradi — «quyosh nurlari»: oʻng qoʻli bilan
    oʻngdagi uyumdan, chap qoʻli bilan chapdagi uyumdan. Oxirida likopcha chiqayotgan quyoshga oʻxshaydi,
    ona chapak chaladi."""
    s = Sahna(13)
    ona = Ona(s, 52, y=150 + 93 * 1.3, k=1.3)
    bola = _bola(s, 214, y=146 + 93 * 1.35, k=1.35)
    ishlar = [('ong', -15, ANOR), ('ong', -45, AQL), ('ong', -75, UYCHA), ('ch', -105, JAMIYAT), ('ch', -135, TOPCHA), ('ch', -165, ANOR)]
    uyum = {'ong': [(286, 240), (298, 232), (290, 222)], 'ch': [(142, 240), (130, 232), (138, 222)]}
    dam = {'ch': (158, 198), 'ong': (270, 198)}
    yollar = {'ch': {0: 'dam'}, 'ong': {0: 'dam'}}
    qisqichlar = ''
    for j, (yon, br, rang) in enumerate(ishlar):
        a = 6 + 14 * j
        r = math.radians(br)
        Q = (OM_L[0] + (OM_LR + 9) * math.cos(r), OM_L[1] + (OM_LR + 9) * math.sin(r))
        P = uyum[yon][j % 3]
        yollar[yon].update({a - 4: P, a: P, a + 4: ((P[0] + Q[0]) / 2, min(P[1], Q[1]) - 22), a + 8: Q, a + 10: Q, a + 13: 'dam'})
        yol = {0: P, a: P, a + 4: ((P[0] + Q[0]) / 2, min(P[1], Q[1]) - 22), a + 8: Q, 96: Q}
        aylan = {0: 90, a: 90, a + 7: br + 90, 100: br + 90}
        qisqichlar += (f'<g {s.yur(Q, yol)}><g {s.bur(br + 90, aylan)}><g transform="scale({OM_QK})">{_qisqich(rang)}</g></g></g>')
    for yon in ('ch', 'ong'):
        yollar[yon][100] = 'dam'
        f = lambda v: _koz_ostida(bola, yon, dam[yon] if v == 'dam' else v)
        bola.qol(yon, f('dam'), {p: f(v) for p, v in sorted(yollar[yon].items())}, tomon='past')
    bola.qara(-4, 8, {0: (2, 8), 40: (2, 8), 46: (-8, 8), 100: (-4, 8)}).kul(0, 99).qis(40, 80)
    chapak(ona, 88, 96, marta=2, y=-84, kalit_birga=True)
    ona.qara(9, 7).kul(0, 99)
    stol = (f'<rect x="-4" y="{OM_STOL}" width="{ENI + 8}" height="{YER + 6 - OM_STOL}" fill="{TANA_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<rect x="-4" y="{YER + 6}" width="{ENI + 8}" height="{BOYI - YER}" fill="{TANA}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>')
    return s.svg(ona.chiz() + bola.chiz(qolsiz=('ch', 'ong')) + stol + _likopcha()
                 + f'<g {_korin_sikl(s)}>{qisqichlar}</g>' + bola.qol_svg('ch') + bola.qol_svg('ong')
                 + chaqna(s, [(OM_L[0] + 56, OM_L[1] - 46, 0.8)], 90, 99))


# ---------------- j_polvon: Polvonlar (yostiq bilan) ----------------
# Polda qalin yumshoq matras. Ona chapda, bola oʻngda — ikkalasi matrasda tizzalab turibdi
# (matrasning old cheti tizzalarni yopadi). Yostiqlar: onaniki binafsha, bolaniki sariq.

PV_ONA, PV_BOLA = 98, 222
PV_Q = 30                                    # matras qalinligi
PV_BK = 0.92


def _matras():
    """Matrasning old tomoni (odamlardan keyin chiziladi: tizzalarni yopadi)."""
    y0 = YER - PV_Q
    tikuv = ''.join(f'<path d="M{x} {y0 + 7} V{YER - 7}" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>' for x in (78, 138, 198, 258))
    return (f'<rect x="20" y="{y0}" width="290" height="{PV_Q + 4}" rx="10" fill="{AQL}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>' + tikuv
            + f'<rect x="-4" y="{YER + 6}" width="{ENI + 8}" height="{BOYI - YER}" fill="{TANA_FON}"/>')


def _matras_ust():
    return f'<path d="M30 {YER - PV_Q + 2} L44 {YER - PV_Q - 12} H288 L300 {YER - PV_Q + 2} Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'


def _pv(s):
    ona = Ona(s, PV_ONA, k=1.0).qara(6, 1)
    bola = _bola(s, PV_BOLA, y=YER + 14, k=PV_BK).qara(-6, 1)
    return ona, bola


def _kaft_belgi(k=1.0):
    """«Toʻxta!» belgisi: ochiq kaft (shakl)."""
    barm = ''.join(f'<rect x="{x - 2.6}" y="{y}" width="5.2" height="{h}" rx="2.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6"/>'
                   for x, y, h in ((-7.5, -14, 14), (-2.5, -17, 16), (2.5, -16, 15), (7.5, -13, 12)))
    return (f'<g transform="scale({k})">{barm}<path d="M-10 -4 H10 V6 Q10 14 0 14 Q-10 14 -10 6 Z" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M-10 2 L-16 -6 Q-18 -9 -15 -10 Q-12 -10 -10 -6" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/></g>')


def _bosh_taqiq(k=1.0):
    """«Yuz va boshga tegmaymiz»: yuz belgisi ustida taqiq."""
    return (f'<g transform="scale({k})"><circle r="11" fill="{TERI}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<circle cx="-4" cy="-2" r="1.5" fill="{SIYOH}"/><circle cx="4" cy="-2" r="1.5" fill="{SIYOH}"/>'
            f'<path d="M-4 4 Q0 7 4 4" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>' + taqiq(0, 0, 15 * k))


def _matras_belgi(k=1.0):
    return (f'<g transform="scale({k})"><rect x="-18" y="-4" width="36" height="12" rx="4" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.8"/>'
            f'<path d="M-15 -4 L-11 -10 H11 L15 -4 Z" fill="{AQL_FON}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/></g>')


@sahna('j_polvon', 1)
def j_polvon_1():
    """Avval qoida: ona kaftini koʻtarib «Toʻxta!» deydi — bola darhol qotib qoladi (pufakda kaft). Keyin
    ona yuziga ishora qiladi (pufakda yuz va taqiq), soʻng matrasni koʻrsatadi (pufakda matras). Bola bosh irgʻaydi."""
    s = Sahna(12)
    ona, bola = _pv(s)
    kaft = (34, -118)
    yuz = ona.yuz_nuqta('ogiz')
    pastga = (58, -34)
    ona.qol('ong', 'dam', {0: 'dam', 4: kaft, 26: kaft, 32: 'dam', 36: (yuz[0] + 10, yuz[1] + 4), 56: (yuz[0] + 10, yuz[1] + 4), 62: 'dam',
                           66: pastga, 86: pastga, 92: 'dam', 100: 'dam'})
    ona.qara(6, 1).gapir(6, 18, qadam=4, kalit=False).gapir(38, 50, qadam=4, kalit=False).gapir(68, 80, qadam=4, kalit=False)
    ona.qatlam('qosh_baland', (4, 26)).kul(56, 99)
    # bola: boshida yostiq bilan qoʻl silkitadi, «Toʻxta!» da qotadi; keyin har qoidaga bosh irgʻaydi
    for yon, z in (('ch', -1), ('ong', 1)):
        yuq = (z * 20, -128)
        bola.qol(yon, 'dam', {0: 'dam', 2: yuq, 6: (z * 24, -120), 10: yuq, 12: 'dam', 100: 'dam'})
    bola.kul(0, 10).qatlam('ogiz_o', (12, 26)).kul(30, 99).qis(40, 70)
    bola.bosh(0, {0: 0, 50: 0, 53: 5, 56: 0, 59: 5, 62: 0, 84: 0, 87: 5, 90: 0, 93: 5, 96: 0, 100: 0})
    kaft_p = pufak(176, 48, 50, 46, dum=(-36, 42), ich=_kaft_belgi(1.3), style=s.mayin((6, 30)))
    yuz_p = pufak(176, 48, 50, 46, dum=(-36, 42), ich=_bosh_taqiq(1.0), style=s.mayin((36, 60), kalit=False))
    mat_p = pufak(176, 48, 56, 46, dum=(-36, 42), ich=_matras_belgi(1.1), style=s.mayin((66, 92), kalit=False))
    return s.svg(_matras_ust() + soya(PV_ONA, 50, y=YER - PV_Q) + ona.chiz() + bola.chiz() + _matras()
                 + kaft_p + yuz_p + mat_p)


@sahna('j_polvon', 2)
def j_polvon_2():
    """Yostiq bilan itarishamiz: bola yostigʻi bilan itaradi — ona orqaga ogʻib, kulib matrasga yiqiladi
    (bola yutdi). Keyingi gal ona sekin itaradi — bola orqaga oʻtirib qoladi va kuladi (har doim emas)."""
    s = Sahna(12)
    ona, bola = _pv(s)
    # ona: 0–30 itarishish, 30–44 orqaga ogʻadi, 44–56 qaytadi, 64–72 itaradi
    ona.egil(0, {0: 4, 20: 4, 30: 8, 38: -26, 50: -26, 58: 4, 66: 12, 74: 4, 100: 4})
    oq = (44, -82)
    for yon, d in (('ch', (0, 8)), ('ong', (2, -10))):
        q = (oq[0] + d[0], oq[1] + d[1])
        osh = (q[0] - 10, q[1] - 40)
        ona.qol(yon, q, {0: q, 34: q, 40: osh, 50: osh, 58: q, 100: q})
    ona.kul(0, 99).qatlam('ogiz_ochiq', (36, 54), kalit=False).qis(60)
    ona_yos = ona.kaftda('ong', yostiqcha(0, 0, 26, 40, JAMIYAT, burchak=8), siljish=(4, 8))
    # bola: 20–30 oldinga intilib itaradi; 64–74 orqaga «oʻtiradi»
    bq = (-20, -94)
    for yon, d in (('ch', (2, -10)), ('ong', (0, 8))):
        bola.qol(yon, (bq[0] + d[0], bq[1] + d[1]))
    bola.kul(0, 99).qatlam('ogiz_ochiq', (30, 44), (72, 86), kalit=False).qis(56)
    bola_yos = bola.kaftda('ch', yostiqcha(0, 0, 26, 40, QUYOSH, burchak=-8), siljish=(-4, 8))
    harakat = s.sur((0, 0), {0: (0, 0), 20: (0, 0), 30: (-14, 0), 50: (-14, 0), 58: (0, 0), 66: (6, 0), 72: (14, 12), 88: (14, 12), 96: (0, 0), 100: (0, 0)})
    ogish = s.bur(0, {0: 0, 66: 0, 72: 10, 88: 10, 96: 0, 100: 0}, nuqta=(PV_BOLA, YER - 20))
    return s.svg(_matras_ust() + soya(PV_ONA, 50, y=YER - PV_Q) + ona.chiz() + ona_yos
                 + f'<g {harakat}><g {ogish}>{bola.chiz()}{bola_yos}</g></g>' + _matras()
                 + chaqna(s, [(PV_ONA + 30, 120, 0.7)], 38, 52) + chaqna(s, [(PV_BOLA + 20, 112, 0.7)], 72, 86))


@sahna('j_polvon', 3)
def j_polvon_3():
    """Tinchlanamiz: ikkalasi chuqur nafas oladi (koʻkrak sekin koʻtariladi, koʻzlar yumuq), keyin bola onaga
    yaqinlashadi va ular quchoqlashadi; tepada yurakcha."""
    s = Sahna(11)
    ona, bola = _pv(s)
    ona.qara(6, 2).qatlam('koz_yumuq', (8, 40), kalit=False).kul(44, 99)
    bola.qatlam('koz_yumuq', (8, 40), kalit=False).kul(44, 99)
    nafas = lambda: s.harakat(T('scale(1)'), {0: T('scale(1)'), 10: T('scale(1)'), 20: T('scale(1.03)'), 28: T('scale(1)'), 38: T('scale(1.03)'), 46: T('scale(1)'), 100: T('scale(1)')}, origin='bottom')
    # bola 48–60 onaga yaqinlashadi; ona qoʻllari 56–64 bola yelkasiga
    BX = PV_ONA + 50
    yur = s.sur((BX - PV_BOLA, 0), {0: (0, 0), 48: (0, 0), 60: (BX - PV_BOLA, 0), 96: (BX - PV_BOLA, 0), 100: (0, 0)})
    yelka = ona.mahalliy(BX - 12, YER + 14 - 88 * PV_BK)
    yelka2 = ona.mahalliy(BX + 14, YER + 14 - 76 * PV_BK)
    ona.qol('ch', yelka, {0: 'dam', 56: 'dam', 64: yelka, 94: yelka, 98: 'dam', 100: 'dam'})
    ona.qol('ong', yelka2, {0: 'dam', 56: 'dam', 64: yelka2, 94: yelka2, 98: 'dam', 100: 'dam'})
    bq = (-30, -72)
    bola.qol('ch', bq, {0: 'dam', 54: 'dam', 62: bq, 94: bq, 98: 'dam', 100: 'dam'})
    bola.qara(-6, 1, {0: (-6, 1), 44: (-6, 1), 50: (-6, -3), 100: (-6, -3)})
    return s.svg(_matras_ust() + soya(PV_ONA, 50, y=YER - PV_Q) + f'<g {nafas()}>{ona.chiz(qolsiz=("ch", "ong"))}</g>'
                 + f'<g {yur}><g {nafas()}>{bola.chiz()}</g></g>' + ona.qol_svg('ch') + ona.qol_svg('ong') + _matras()
                 + yurak(BX - 30, 70, 1.2, s.suz(66, 96, dy=-14, kalit=True)))
