"""13-guruh: tadqiqotdan qoʻshilgan 12–18 oylik oʻyinlar: a_kosacha, q_kitobyuz, t_zina, j_bekin, j_alo, t_qum.
Bu yoshda bola oʻtiradi, tik turadi va yura boshlaydi: `Chaqaloq(soch='kalta')` (oʻtirgan) va `Kichkintoy` (tik)."""
import math

from ..asos import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from ..joylashuv import *
from .y12_24 import _yurish, _qoshiq, _kaft_uchun
from .y24_36 import _gap
from .y36_48 import _parda, _buvi_yuz


def _qolda(s, odam, yon, ich, ofset=(0, 0), ko=None, kalit=True):
    """Kaftdagi narsa sahna koordinatasida: kaft yoʻlidan ofset (sahna px) qadar siljigan.
    Tana egilgan boʻlsa ham narsa tik turadi (kaftda() dan farqi shu). ko — koʻrinish oraliqlari."""
    k, yol = odam._kaft.get(yon) or (odam.kaft_dam(yon), None)
    f = lambda v: (odam.sahnaga(*v)[0] + ofset[0], odam.sahnaga(*v)[1] + ofset[1])
    st = s.yur(f(k), {p: f(v) for p, v in yol.items()} if yol else None)
    g = f'<g {st}>{ich}</g>'
    return f'<g {s.korin(*ko, kalit=kalit)}>{g}</g>' if ko else g


# ---------------- a_kosacha: Kosachalar ----------------
# Ona va bola past xontaxtaning ikki yonida; kosalar xontaxta ustida (polda onaning qoʻli yetmaydi).

KS_ONA, KS_ONA_K, KS_EGIL = 84, 1.1, 14
KS_BOLA, KS_BOLA_K = 252, 1.2
KS_TY = YER - 36                 # xontaxta usti
KS = {'katta': (58, UYCHA, MUHIT_FON), 'orta': (44, KUBIK, AQL_FON), 'kichik': (31, YURAKCHA, QALB_FON)}
KS_INI = {'orta': 9, 'kichik': 17}    # ichma-ich: kosa tubi kattasining tubidan shuncha yuqorida


def _kosa_qism(nom, tonkar=False):
    """Kosa (oldidan, sal tepadan): (orqa, old). (0, 0) — tik kosaning tubi; toʻnkarilganda — ogʻzi (pastda).
    Orqa — ichki boʻshliq; ichidagi kosa orqa va old orasida chiziladi."""
    eni, rang, ich = KS[nom]
    w, h, r = eni / 2, eni * 0.46, eni * 0.15
    sw = KONTUR
    yalt = f'<path d="M{-w * 0.62:.1f} {-h * 0.55:.1f} Q{-w * 0.55:.1f} {-h * 0.2:.1f} {-w * 0.3:.1f} {-h * 0.1:.1f}" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.75"/>'
    if tonkar:
        tana = (f'<path d="M{-w} 0 Q{-w * 0.96:.1f} {-h * 0.8:.1f} {-w * 0.46:.1f} {-h:.1f} L{w * 0.46:.1f} {-h:.1f} '
                f'Q{w * 0.96:.1f} {-h * 0.8:.1f} {w} 0 A{w} {r * 0.6:.1f} 0 0 1 {-w} 0 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
                f'<ellipse cx="0" cy="{-h:.1f}" rx="{w * 0.46:.1f}" ry="{r * 0.5:.1f}" fill="{ich}" stroke="{SIYOH}" stroke-width="{sw}"/>')
        return '', tana + f'<g transform="translate(0 {h * 0.35:.1f})">{yalt}</g>'
    orqa = f'<ellipse cx="0" cy="{-h:.1f}" rx="{w}" ry="{r:.1f}" fill="{ich}" stroke="{SIYOH}" stroke-width="{sw}"/>'
    old = (f'<path d="M{-w} {-h:.1f} Q{-w * 0.96:.1f} {-h * 0.2:.1f} {-w * 0.46:.1f} 0 L{w * 0.46:.1f} 0 '
           f'Q{w * 0.96:.1f} {-h * 0.2:.1f} {w} {-h:.1f} A{w} {r:.1f} 0 0 1 {-w} {-h:.1f} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
           + yalt)
    return orqa, old


def _kosa1(nom, tonkar=False):
    orqa, old = _kosa_qism(nom, tonkar)
    return orqa + old


def _uya(x, y, nomlar=('katta', 'orta', 'kichik'), style=''):
    """Ichma-ich kosalar: (x, y) — eng kattasining tubi."""
    ich = ''
    for nom in reversed(nomlar):
        orqa, old = _kosa_qism(nom)
        dy = -KS_INI.get(nom, 0) if nom != nomlar[0] else 0
        ich = f'<g transform="translate(0 {dy})">{orqa}{ich}{old}</g>'
    return f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>{ich}</g></g>'


def _jt(x, y, ich, style=''):
    return f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>{ich}</g></g>'


def _xontaxta(x0=112, x1=300, ty=KS_TY):
    """Past xontaxta (oldidan): usti ty da."""
    sw = KONTUR
    oyoq = ''.join(f'<rect x="{x - 6}" y="{ty + 6}" width="12" height="{YER - ty - 6}" rx="3" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw}"/>'
                   for x in (x0 + 14, x1 - 14))
    return (oyoq + f'<rect x="{x0}" y="{ty - 4}" width="{x1 - x0}" height="13" rx="4" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw}"/>'
            f'<path d="M{x0 + 6} {ty + 3} H{x1 - 6}" stroke="{TOPCHA}" stroke-width="1.6" opacity="0.5"/>')


def _ks_sahna(s):
    ona = Ona(s, KS_ONA, k=KS_ONA_K).egil(KS_EGIL).qara(4, 4)
    bola = Chaqaloq(s, KS_BOLA, k=KS_BOLA_K, soch='kalta').qara(-4, 3)
    fon = soya(KS_ONA, 58) + soya(KS_BOLA, 40)
    return ona, bola, fon


def _ogiz_yuqori(nom):
    """Kosa ogʻzi markazi tubidan qancha yuqorida."""
    return KS[nom][0] * 0.46


@sahna('a_kosacha', 1)
def a_kosacha_1():
    """Ichma-ich kosalar xontaxtada. Ona kichigini, keyin oʻrtachasini birma-bir chiqarib, yoniga qoʻyadi.
    Bola qiziqib qaraydi."""
    s = Sahna(8)
    ona, bola, fon = _ks_sahna(s)
    U = (184, KS_TY)                                  # uya (katta kosa tubi)
    J = {'kichik': (150, KS_TY), 'orta': (114, KS_TY)}
    t_ol = {'kichik': (16, 22, 34, 40), 'orta': (48, 54, 66, 72)}    # yetib keladi, ushlaydi, qoʻyadi, qoʻyib boʻldi
    yol = {0: 'dam', 8: 'dam'}
    for nom in ('kichik', 'orta'):
        a, b, c, d = t_ol[nom]
        uy = (U[0], U[1] - KS_INI[nom] - _ogiz_yuqori(nom) + 3)
        tep = (U[0] - 6, U[1] - 64)
        joy = (J[nom][0], J[nom][1] - _ogiz_yuqori(nom) + 3)
        yol[a], yol[b], yol[(b + c) / 2], yol[c], yol[d] = uy, uy, tep, joy, joy
    yol[80], yol[100] = 'dam', 'dam'
    kalit = (U[0], U[1] - KS_INI['orta'] - _ogiz_yuqori('orta') + 3)
    yol = {p: (v if v == 'dam' else ona.mahalliy(*v)) for p, v in yol.items()}
    ona.qol('ong', ona.mahalliy(*kalit), yol, tomon='past')
    ona.gapir(20, 32, qadam=6).gapir(52, 64, qadam=6).kul(76, 99)
    bola.qara(-4, 4).qatlam('qosh_baland', 22, 34).kul(40, 60).kul(74, 99).qis(30, 70)
    # kosalar
    korin = lambda *o, k=True: s.korin(*o, kalit=k)
    uya3 = _uya(*U, style=korin((0, 22), (96, 100), k=False))
    uya2 = _uya(*U, ('katta', 'orta'), style=korin((22, 54), k=True))
    uya1 = _uya(*U, ('katta',), style=korin((54, 96), k=False))
    qolda = ''
    for nom in ('kichik', 'orta'):
        a, b, c, d = t_ol[nom]
        h = _ogiz_yuqori(nom) - 3
        qolda += _qolda(s, ona, 'ong', _kosa1(nom), ofset=(0, h), ko=[(b, c)], kalit=False)
    joyda = (_jt(*J['kichik'], _kosa1('kichik'), korin((34, 96), k=True))
             + _jt(*J['orta'], _kosa1('orta'), korin((66, 96), k=False)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _xontaxta() + uya3 + uya2 + uya1 + joyda + qolda
                 + ona.qol_svg('ong') + chaqna(s, [(150, 176, 0.7), (214, 168, 0.6)], 76, 94))


def _kosa_belgi(nom, k=0.62):
    """Gap pufagi ichida bitta kosa (markazi 0, 0 atrofida)."""
    h = KS[nom][0] * 0.46
    return f'<g transform="scale({k}) translate(0 {h * 0.6:.1f})">{_kosa1(nom)}</g>'


@sahna('a_kosacha', 2)
def a_kosacha_2():
    """Bola oʻrtacha kosani oʻzi katta kosaga soladi. Ona koʻrsatib nomlaydi: «Katta kosa», «Kichik kosa»."""
    s = Sahna(8.4)
    ona, bola, fon = _ks_sahna(s)
    K, O_, KI = (198, KS_TY), (240, KS_TY), (146, KS_TY)
    ho = _ogiz_yuqori('orta') - 3
    ush = (O_[0], O_[1] - ho)                                    # oʻrtacha kosa ogʻzi
    tep = (220, 190)
    ich = (K[0] + 2, K[1] - KS_INI['orta'] - ho)
    yol = {0: 'dam', 8: 'dam', 16: ush, 20: ush, 30: tep, 40: ich, 46: ich, 54: 'dam', 100: 'dam'}
    yol = {p: (v if v == 'dam' else bola.mahalliy(*v)) for p, v in yol.items()}
    bola.qol('ch', bola.mahalliy(*ich), yol, tomon='past')
    bola.qara(-4, 4, {0: (-4, 4), 50: (-4, 4), 56: (-4, 1), 100: (-4, 1)}).kul(46, 99).qis(48)
    # ona: katta kosani, keyin kichigini koʻrsatib nomlaydi
    kk = (K[0] - 26, K[1] - 30)
    kc = (KI[0] - 4, KI[1] - 20)
    oy = {0: 'dam', 50: 'dam', 56: kk, 70: kk, 76: kc, 90: kc, 96: 'dam', 100: 'dam'}
    ona.qol('ong', 'dam', {p: (v if v == 'dam' else ona.mahalliy(*v)) for p, v in oy.items()}, tomon='past')
    ona.qara(4, 4).gapir(56, 68, qadam=6).gapir(76, 88, qadam=6).kul(4, 50).kul(90, 99)
    korin = lambda *o, k=True: s.korin(*o, kalit=k)
    katta_yolgiz = _uya(*K, ('katta',), style=korin((0, 44), k=False))
    juft = _uya(*K, ('katta', 'orta'), style=korin((44, 100), k=True))
    orta_joyida = _jt(*O_, _kosa1('orta'), korin((0, 20), k=False))
    qolda = _qolda(s, bola, 'ch', _kosa1('orta'), ofset=(0, ho), ko=[(20, 44)], kalit=False)
    kichik = _jt(*KI, _kosa1('kichik'))
    pf = (pufak(176, 70, 58, 50, dum=(-50, 34), ich=_kosa_belgi('katta', 0.6), style=s.mayin((54, 72), kalit=False))
          + pufak(176, 70, 58, 50, dum=(-50, 34), ich=_kosa_belgi('kichik', 0.8), style=s.mayin((74, 92), kalit=False)))
    halqa = (f'<g transform="translate({K[0]} {K[1] - 16})"><ellipse rx="40" ry="26" fill="none" stroke="{QUYOSH}" stroke-width="3.2" {s.mayin((56, 72), kalit=False)}/></g>'
             f'<g transform="translate({KI[0]} {KI[1] - 8})"><ellipse rx="24" ry="17" fill="none" stroke="{QUYOSH}" stroke-width="3.2" {s.mayin((76, 92), kalit=False)}/></g>')
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xontaxta() + katta_yolgiz + juft + orta_joyida + kichik
                 + halqa + qolda + bola.qol_svg('ch') + ona.qol_svg('ong') + pf
                 + chaqna(s, [(K[0] - 30, K[1] - 46, 0.7), (K[0] + 26, K[1] - 52, 0.8)], 44, 60))


@sahna('a_kosacha', 3)
def a_kosacha_3():
    """Kosalar toʻnkarilib minora boʻlgan: ona eng kichigini tepaga qoʻyadi, bola minorani yiqitadi;
    kosalar dumalab tushadi, ikkalasi kuladi."""
    s = Sahna(8)
    ona, bola, fon = _ks_sahna(s)
    X = 196
    hk, ho, hc = (_ogiz_yuqori(n_) for n_ in ('katta', 'orta', 'kichik'))
    yk, yo, yc = KS_TY, KS_TY - hk, KS_TY - hk - ho          # har kosa ogʻzi (pastda)
    # ona kichigini tepaga qoʻyadi
    tut = (X, yc - hc + 4)
    oy = {0: (150, 160), 8: (150, 160), 16: tut, 22: tut, 30: 'dam', 56: 'dam'}
    oy = {p: (v if v == 'dam' else ona.mahalliy(*v)) for p, v in oy.items()}
    chapak(ona, 60, 84, marta=3, y=-70, keng=18)
    # qarsak oʻng qoʻl yoʻlini almashtirib yuborgan: kosani qoʻyish + qarsak
    oy.update({p: v for p, v in ona._kaft['ong'][1].items() if p >= 54})
    ona.qol('ong', 'dam', oy, tomon='past')
    ona.qol('ch', 'dam', ona._kaft['ch'][1])
    ona.qara(4, 2).kul(30, 99).gapir(24, 36, qadam=6)
    # bola turtadi
    teg, tur = (214, 186), (206, 180)
    by = {0: 'dam', 30: 'dam', 40: teg, 46: tur, 54: 'dam', 100: 'dam'}
    bola.qol('ch', bola.mahalliy(*teg), {p: (v if v == 'dam' else bola.mahalliy(*v)) for p, v in by.items()}, tomon='past')
    bola.qara(-4, 0).qatlam('ogiz_o', 40, 50).kul(52, 99).qis(56, 76)
    # kosalar: 46 da tushadi
    korinish = s.harakat(O(1), {0: O(0), 4: O(1), 95: O(1), 99: O(0), 100: O(0)}, ease='linear')

    def tushadi(nom, boshi, oxiri, burchak, kech=0):
        a, b = 46 + kech, 58 + kech
        sur = s.sur((0, 0), {0: (0, 0), a: (0, 0), (a + b) / 2: ((oxiri[0] - boshi[0]) * 0.5, oxiri[1] - boshi[1] - 26), b: (oxiri[0] - boshi[0], oxiri[1] - boshi[1]),
                              100: (oxiri[0] - boshi[0], oxiri[1] - boshi[1])}, ease='linear')
        bur = s.bur(0, {0: 0, a: 0, b: burchak, 100: burchak}, nuqta=(0, 0))
        return f'<g transform="translate({boshi[0]} {boshi[1]})"><g {sur}><g {bur}>{_kosa1(nom, True)}</g></g></g>'

    katta = f'<g transform="translate({X} {yk})"><g {s.bur(0, {0: 0, 46: 0, 50: -12, 56: 6, 60: 0, 100: 0}, nuqta=(-29, 0))}>{_kosa1("katta", True)}</g></g>'
    orta = tushadi('orta', (X, yo), (244, KS_TY - ho), 180, kech=2)
    kichik = tushadi('kichik', (X, yc), (146, KS_TY - hc), -180)
    kichik_g = f'<g {s.korin((16, 100), kalit=True)}>{kichik}</g>'
    qolda = _qolda(s, ona, 'ong', _kosa1('kichik', True), ofset=(0, hc - 4), ko=[(0, 16)], kalit=False)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + _xontaxta()
                 + f'<g {korinish}>{katta}{orta}{kichik_g}</g>' + qolda + bola.qol_svg('ch') + ona.qol_svg('ong')
                 + chaqna(s, [(150, 176, 0.8), (240, 168, 0.7), (196, 140, 0.9)], 54, 74)
                 + yurak(120, 104, 1.1, s.suz(64, 94, dy=-18, kalit=False)))


# ---------------- q_kitobyuz: Kitobdagi yuzlar ----------------
# Ona tizzada, bola yonida oʻtiribdi. Ona ochiq kitobni chap qoʻlida ikkalasiga koʻrsatib turibdi:
# oʻng betda bola yuzi (xafa → xursand), chap betda toʻp (ketib qolgan).

KY_ONA, KY_ONA_K = 118, 1.1
KY_BOLA, KY_BOLA_K = 238, 1.15
KY_X, KY_Y, KY_ENI = 174, YER, 100          # kitob pastki oʻrtasi va eni (polda turibdi)


def _ky_sahna(s):
    ona = Ona(s, KY_ONA, k=KY_ONA_K).qara(4, 3)
    bola = Chaqaloq(s, KY_BOLA, k=KY_BOLA_K, soch='kalta').qara(-4, 2)
    ona.qol('ch', ona.mahalliy(KY_X - KY_ENI / 2 + 4, KY_Y - 36), tomon='past')
    return ona, bola, soya(KY_ONA, 60) + soya(KY_BOLA, 38)


def _ky_yuz(r, xafa_st='', xursand_st=''):
    """Kitobdagi bola yuzi: (0, 0) markaz. Xafa va xursand qatlamlari alohida uslub bilan."""
    sw = 2
    xafa = (f'<g {xafa_st}><path d="M{-r * 0.36:.1f} {r * 0.5:.1f} Q0 {r * 0.22:.1f} {r * 0.36:.1f} {r * 0.5:.1f}" fill="none" stroke="{SIYOH}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="M{-r * 0.56:.1f} {-r * 0.4:.1f} L{-r * 0.2:.1f} {-r * 0.52:.1f} M{r * 0.56:.1f} {-r * 0.4:.1f} L{r * 0.2:.1f} {-r * 0.52:.1f}" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="M{-r * 0.42:.1f} {r * 0.02:.1f} Q{-r * 0.5:.1f} {r * 0.2:.1f} {-r * 0.42:.1f} {r * 0.26:.1f} Q{-r * 0.34:.1f} {r * 0.2:.1f} {-r * 0.42:.1f} {r * 0.02:.1f} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="1.2"/></g>')
    xursand = (f'<g {xursand_st}><path d="M{-r * 0.4:.1f} {r * 0.24:.1f} Q0 {r * 0.66:.1f} {r * 0.4:.1f} {r * 0.24:.1f}" fill="none" stroke="{SIYOH}" stroke-width="{sw}" stroke-linecap="round"/>'
               + ''.join(f'<circle cx="{z * r * 0.6:.1f}" cy="{r * 0.2:.1f}" r="{r * 0.15:.1f}" fill="{PUSHTI}" opacity="0.8"/>' for z in (-1, 1)) + '</g>')
    return (f'<circle r="{r}" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw}"/>'
            f'<path d="M{-r * 0.98:.1f} {-r * 0.15:.1f} Q{-r:.1f} {-r * 1.08:.1f} 0 {-r * 1.02:.1f} Q{r:.1f} {-r * 1.08:.1f} {r * 0.98:.1f} {-r * 0.15:.1f} '
            f'Q{r * 0.6:.1f} {-r * 0.62:.1f} {-r * 0.1:.1f} {-r * 0.55:.1f} Q{-r * 0.6:.1f} {-r * 0.5:.1f} {-r * 0.98:.1f} {-r * 0.15:.1f} Z" fill="{SIYOH}"/>'
            + ''.join(f'<circle cx="{z * r * 0.36:.1f}" cy="{-r * 0.12:.1f}" r="{r * 0.1:.1f}" fill="{SIYOH}"/>' for z in (-1, 1))
            + xafa + xursand)


def _ky_nuqtalar():
    """Sahnada: kitobdagi yuz markazi va toʻp markazi."""
    h, b = KY_ENI / 2, KY_ENI * 0.62
    return (KY_X + h * 0.5, KY_Y - b * 0.52), (KY_X - h * 0.52, KY_Y - b * 0.4)


def _ky_kitob(xafa_st='', xursand_st='', top_st=''):
    """Ochiq kitob (oldidan). Oʻng betda yuz, chap betda toʻp va harakat chiziqlari."""
    x, y, eni = KY_X, KY_Y, KY_ENI
    h, b = eni / 2, eni * 0.62
    sw = KONTUR
    bet = lambda z: f'<path d="M0 {-b + 6} Q{z * h * 0.5} {-b} {z * h} {-b + 2} V-3 Q{z * h * 0.5} -6 0 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    muqova = f'<path d="M{-h - 3} {-b + 4} V2 Q{-h * 0.5} -2 0 4 Q{h * 0.5} -2 {h + 3} 2 V{-b + 4} Z" fill="{QALB}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
    yuz = f'<g transform="translate({h * 0.5:.1f} {-b * 0.52:.1f})">{_ky_yuz(eni * 0.16, xafa_st, xursand_st)}</g>'
    chiziq = ''.join(f'<path d="M{-h * 0.52 - 12 - i * 2:.1f} {-b * 0.4 - 6 + i * 6:.1f} h-{9 - i * 2}" stroke="{KULRANG}" stroke-width="2" stroke-linecap="round"/>' for i in range(3))
    return (f'<g transform="translate({n(float(x))} {n(float(y))})">{muqova}{bet(-1)}{bet(1)}{yuz}<g {top_st}>{chiziq}</g>'
            f'<path d="M0 {-b + 6} V0" stroke="{SIYOH}" stroke-width="{sw}"/></g>')


def _ky_top(s, P, style=''):
    return f'<g {style}>{top(P[0], P[1], KY_ENI * 0.085)}</g>'


def _ky_pufak_ich(nom):
    if nom == 'xafa':
        return yuz_rasm(-8, -2, 30, QALB_FON, 'xafa') + top(17, 10, 7)
    if nom == 'yordam':
        return top(-12, 2, 9) + yurak(12, 0, 1.15)
    return ''


KY_PF = (202, 66)


@sahna('q_kitobyuz', 1)
def q_kitobyuz_1():
    """Ona kitobdagi yuzni koʻrsatib, hisni va sababini aytadi: «U xafa, toʻpi ketdi». Bola tikilib qaraydi."""
    s = Sahna(8)
    ona, bola, fon = _ky_sahna(s)
    F, P = _ky_nuqtalar()
    q, qt = ona.mahalliy(F[0] + 6, F[1] - 20), ona.mahalliy(P[0] + 10, P[1] - 14)
    ona.qol('ong', q, {0: 'dam', 8: 'dam', 16: q, 46: q, 54: qt, 76: qt, 84: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(4, 4).gapir(16, 34, qadam=7).gapir(56, 72, qadam=6).qatlam('qosh_xafa', 16, 46)
    bola.qara(-4, 3).qatlam('qosh_xafa', 22, 50)
    halqa_yuz = f'<circle cx="{F[0]:.1f}" cy="{F[1]:.1f}" r="20" fill="none" stroke="{QUYOSH}" stroke-width="3.6" {s.mayin((14, 50))}/>'
    halqa_top = f'<circle cx="{P[0]:.1f}" cy="{P[1]:.1f}" r="13" fill="none" stroke="{QUYOSH}" stroke-width="3.6" {s.mayin((54, 82), kalit=False)}/>'
    pf = pufak(*KY_PF, 66, 50, dum=(-62, 44), ich=_ky_pufak_ich('xafa'), style=s.mayin((14, 78)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz() + _ky_kitob() + _ky_top(s, P) + halqa_yuz + halqa_top
                 + ona.qol_svg('ch') + ona.qol_svg('ong') + pf)


@sahna('q_kitobyuz', 2)
def q_kitobyuz_2():
    """Ona soʻraydi: «U qanday?» va kutadi. Bola yuzni koʻrsatadi, oʻzi ham xafa yuz qiladi; ona quvonadi."""
    s = Sahna(8.4)
    ona, bola, fon = _ky_sahna(s)
    F, P = _ky_nuqtalar()
    ona.qara(4, 3, {0: (4, 4), 20: (4, 4), 26: (5, 1), 70: (5, 1), 76: (4, 3), 100: (4, 3)})
    ona.gapir(4, 18, qadam=6).qatlam('qosh_baland', 4, 46).kul(76, 99)
    ona.bosh(0, {0: 0, 76: 0, 80: 5, 84: -2, 88: 4, 92: 0, 100: 0})
    tek = (F[0] + 13, F[1] + 12)
    bola.qol('ch', tek, {0: 'dam', 44: 'dam', 52: tek, 80: tek, 88: 'dam', 100: 'dam'}, sahnada=True, tomon='past')
    bola.qara(-4, 3, {0: (-4, 2), 40: (-4, 2), 46: (-4, 4), 100: (-4, 4)})
    bola.qatlam('qosh_xafa', 50, 76).qatlam('ogiz_xafa', 52, 74).kul(80, 99)
    halqa_yuz = f'<circle cx="{F[0]:.1f}" cy="{F[1]:.1f}" r="20" fill="none" stroke="{QUYOSH}" stroke-width="3.6" {s.mayin((50, 80))}/>'
    javob = pufak(258, 84, 46, 42, dum=(-16, 34), ich=yuz_rasm(0, 0, 28, QALB_FON, 'xafa'), style=s.mayin((54, 82)))
    return s.svg(fon + ona.chiz() + bola.chiz(qolsiz=('ch',)) + _ky_kitob() + _ky_top(s, P) + halqa_yuz
                 + bola.qol_svg('ch') + ona.qol_svg('ch') + gap(ona, 1, style=s.mayin((4, 20), kalit=False))
                 + kutish(s, 190, 118, 22, 46) + javob
                 + chaqna(s, [(150, 108, 0.7), (226, 128, 0.6)], 80, 96))


@sahna('q_kitobyuz', 3)
def q_kitobyuz_3():
    """Ona soʻraydi: «Unga nima yordam beradi?» Ona toʻpni rasmdagi bolaning yoniga «qaytaradi»,
    bola uni silaydi — rasmdagi yuz kuladi."""
    s = Sahna(8.4)
    ona, bola, fon = _ky_sahna(s)
    F, P = _ky_nuqtalar()
    D = (F[0] - 22, F[1] - 16)                       # toʻpning yangi joyi: yuz yonida
    ol, qoy = ona.mahalliy(P[0] + 2, P[1] - 8), ona.mahalliy(D[0] + 2, D[1] - 8)
    ona.qol('ong', 'dam', {0: 'dam', 20: 'dam', 28: ol, 32: ol, 44: qoy, 48: qoy, 56: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(4, 4).gapir(4, 18, qadam=6).kul(50, 99)
    sila = [(F[0] + 13, F[1] + 9), (F[0] + 17, F[1] + 4)]
    by = {0: 'dam', 52: 'dam', 58: sila[0]}
    for i in range(4):
        by[62 + i * 6], by[65 + i * 6] = sila[1], sila[0]
    by[90], by[100] = 'dam', 'dam'
    bola.qol('ch', sila[0], by, sahnada=True, tomon='past')
    bola.qara(-4, 4).kul(52, 99).qis(56, 84)
    xafa_st, xursand_st = s.korin((0, 48), kalit=False), s.korin((48, 100), kalit=True)
    kitob = _ky_kitob(xafa_st, xursand_st, top_st=s.korin((0, 30), kalit=False))
    joyida = _ky_top(s, P, s.korin((0, 30), kalit=False))
    qolda = _qolda(s, ona, 'ong', top(0, 0, KY_ENI * 0.085), ofset=(7, 10), ko=[(30, 46)], kalit=False)
    yangi = _ky_top(s, D, s.korin((46, 100), kalit=True))
    pf = pufak(*KY_PF, 60, 46, dum=(-62, 44), ich=_ky_pufak_ich('yordam'), style=s.mayin((4, 24), kalit=False))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + kitob + joyida + yangi + qolda
                 + bola.qol_svg('ch') + ona.qol_svg('ch') + ona.qol_svg('ong') + pf
                 + chaqna(s, [(F[0] + 22, F[1] - 26, 0.8), (F[0] - 30, F[1] - 34, 0.6)], 48, 66)
                 + yurak(208, 150, 1.1, s.suz(60, 94, dy=-20, kalit=False)))


# ---------------- t_zina: Zinapoyada ----------------
# Uch past zina oʻngga koʻtariladi. Bola onaning qoʻlidan ushlab chiqadi; ona doim bir zina pastda (bola ortida).

ZN_X0, ZN_EN, ZN_H = 128, 56, 20          # birinchi zina chap cheti, zina eni va balandligi
ZN_ONA_K, ZN_BOLA_K = 0.9, 1.1
ZN_ORA = (-58, ZN_H)                      # ona bolaga nisbatan: bir zina chapda va pastda
ZN_QOL = (-36, -66)                       # qoʻllar uchrashadigan nuqta (bola koordinatasida)


def _zina_joy(i):
    """i-zinaning (0 — yer) ustidagi turish nuqtasi (sahna)."""
    if i == 0:
        return ZN_X0 - 30, YER
    return ZN_X0 + ZN_EN * (i - 0.5), YER - ZN_H * i


def _zina(nuqta_st=None):
    """Uch zina (oldidan). nuqta_st: har zina yuzidagi sanoq nuqtalari uslubi (1, 2, 3 ta)."""
    sw = KONTUR
    ich = ''
    for i in (1, 2, 3):
        x = ZN_X0 + ZN_EN * (i - 1)
        y = YER - ZN_H * i
        ich += (f'<rect x="{x}" y="{y}" width="{ENI - x + 10}" height="{ZN_H * i}" fill="{MUHIT_FON}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
                f'<rect x="{x}" y="{y}" width="{ENI - x + 10}" height="5" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw}"/>')
    nuqta = ''
    for i in (1, 2, 3):
        x = ZN_X0 + ZN_EN * (i - 1) + ZN_EN / 2
        y = YER - ZN_H * (i - 1) - ZN_H / 2 + 2
        dots = ''.join(f'<circle cx="{x + (j - (i - 1) / 2) * 11:.1f}" cy="{y:.1f}" r="4.2" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8"/>' for j in range(i))
        nuqta += f'<g {nuqta_st[i - 1]}>{dots}</g>' if nuqta_st else dots
    return ich + nuqta


def _zina_yol(s, bola, boshi, kesimlar, kalit_i=0):
    """Bola zinadan chiqadi/tushadi. kesimlar: [(a, b, nuqta)] — a..b da `nuqta` ga oʻtadi.
    Oyoqlar navbat bilan koʻtariladi. Bola guruhi uchun sur uslubi (boshi dan nisbiy)."""
    yol, ch, ong = {0: (0, 0)}, {0: T('none')}, {0: T('none')}
    joriy = boshi
    nuqtalar = [boshi]
    for a, b, nuq in kesimlar:
        dx, dy = nuq[0] - joriy[0], nuq[1] - joriy[1]
        nis = (joriy[0] - boshi[0], joriy[1] - boshi[1])
        old, orqa = (ong, ch) if dx >= 0 else (ch, ong)
        yol[a] = nis
        yol[(a + b) / 2] = (nis[0] + dx * 0.5, nis[1] + min(dy, 0) - 5)
        yol[b] = (nis[0] + dx, nis[1] + dy)
        m = (a + b) / 2
        for k_, t0, t1 in ((old, a, m), (orqa, m, b)):
            k_[t0] = T('none')
            k_[(t0 + t1) / 2] = T(f'translate({n(dx * 0.25)}px,{n(min(dy, 0) - 7)}px)')
            k_[t1] = T('none')
        joriy = nuq
        nuqtalar.append(nuq)
    yol[100] = (joriy[0] - boshi[0], joriy[1] - boshi[1])
    for k_ in (ch, ong):
        k_[100] = T('none')
    bola.qism('oyoq_ch', s.harakat(T('none'), ch, ease='ease-in-out'))
    bola.qism('oyoq_ong', s.harakat(T('none'), ong, ease='ease-in-out'))
    kp = nuqtalar[kalit_i]
    return s.sur((kp[0] - boshi[0], kp[1] - boshi[1]), yol, ease='ease-in-out'), yol


def _zn_juftlik(s, boshi, kesimlar, kalit_i=0, bola_qara=4):
    """Bola va ona (bir zina pastda, bola birinchi zinaga chiqquncha yerda) qoʻl ushlashib yuradi.
    Qaytaradi: (ona, bola, ona_sur, bola_sur)."""
    bola = Kichkintoy(s, boshi[0], boshi[1], k=ZN_BOLA_K).qara(bola_qara, 1)
    o0 = (boshi[0] + ZN_ORA[0], min(boshi[1] + ZN_ORA[1], YER))
    ona = Ona(s, *o0, k=ZN_ONA_K, holat='tik').qara(4, 3)
    bola_sur, yol = _zina_yol(s, bola, boshi, kesimlar, kalit_i)
    onayol, qol = {}, {}
    for p, (dx, dy) in sorted(yol.items()):
        tx, ty = boshi[0] + dx, boshi[1] + dy
        ox, oy = tx + ZN_ORA[0], min(ty + ZN_ORA[1], YER)
        onayol[p] = (ox - o0[0], oy - o0[1])
        M = (tx + ZN_QOL[0] * ZN_BOLA_K, ty + ZN_QOL[1] * ZN_BOLA_K)
        qol[p] = ona.mahalliy(M[0] - onayol[p][0], M[1] - onayol[p][1])
    kalit_p = min(yol, key=lambda p: math.hypot(yol[p][0] - (kesimlar[kalit_i - 1][2][0] - boshi[0] if kalit_i else 0),
                                                 yol[p][1] - (kesimlar[kalit_i - 1][2][1] - boshi[1] if kalit_i else 0)))
    ona_sur = s.sur(onayol[kalit_p], onayol, ease='ease-in-out')
    bola.qol('ch', ZN_QOL, tomon='tashqi')
    ona.qol('ong', qol[kalit_p], qol, tomon='past')
    return ona, bola, ona_sur, bola_sur


@sahna('t_zina', 1)
def t_zina_1():
    """Bola onaning qoʻlidan ushlab, zinadan sekin chiqadi; ona ortida, bir zina pastda yuradi va sanaydi:
    «Bir, ikki, uch». Har zinada sanoq nuqtalari chiqadi."""
    s = Sahna(9)
    boshi = _zina_joy(0)
    kes = [(8, 26, _zina_joy(1)), (34, 52, _zina_joy(2)), (60, 78, _zina_joy(3))]
    ona, bola, ona_sur, bola_sur = _zn_juftlik(s, boshi, kes, kalit_i=2)
    ona.gapir(26, 32, qadam=6).gapir(52, 58, qadam=6).gapir(78, 84, qadam=6).kul(84, 99)
    bola.kul(80, 99).qis(40)
    strelka = nuqtali(150, 250, 300, 196, strelka='bir', style=s.mayin((2, 8), kalit=True))
    nuqta_st = [s.pop(26, 98, kalit=True), s.pop(52, 98, kalit=True), s.pop(78, 98, kalit=False)]
    korin = s.harakat(O(1), {0: O(0), 3: O(1), 95: O(1), 99: O(0), 100: O(0)}, ease='linear')
    return s.svg(_zina(nuqta_st) + strelka
                 + f'<g {korin}><g {ona_sur}>{ona.chiz(qolsiz=("ong",))}</g>'
                 + f'<g {bola_sur}>{bola.chiz()}</g><g {ona_sur}>{ona.qol_svg("ong")}</g></g>'
                 + yurak(300, 120, 1.1, s.suz(82, 98, dy=-16, kalit=False)))


@sahna('t_zina', 2)
def t_zina_2():
    """Pastga tushish: bola onaning qoʻlidan ushlab, zinama-zina tushadi; ona doim bir zina pastda, unga qarab turadi."""
    s = Sahna(9)
    boshi = _zina_joy(3)
    kes = [(10, 28, _zina_joy(2)), (36, 54, _zina_joy(1)), (62, 80, _zina_joy(0))]
    ona, bola, ona_sur, bola_sur = _zn_juftlik(s, boshi, kes, kalit_i=1, bola_qara=-3)
    bola.qara(-3, 4)
    ona.qara(4, 1).gapir(28, 34, qadam=6).gapir(54, 60, qadam=6).kul(80, 99)
    bola.kul(82, 99, kalit=False).qis(30, 60)
    korin = s.harakat(O(1), {0: O(0), 3: O(1), 95: O(1), 99: O(0), 100: O(0)}, ease='linear')
    strelka = nuqtali(300, 196, 150, 250, strelka='bir', style=s.mayin((2, 10), kalit=True))
    return s.svg(_zina() + strelka
                 + f'<g {korin}><g {ona_sur}>{ona.chiz(qolsiz=("ong",))}</g>'
                 + f'<g {bola_sur}>{bola.chiz()}</g><g {ona_sur}>{ona.qol_svg("ong")}</g></g>'
                 + chaqna(s, [(150, 150, 0.7)], 80, 96))


def _zina_belgi():
    """Gap pufagi ichida: kichik zina va yuqoriga strelka («yana!»)."""
    zina = f'<path d="M-20 12 H-8 V4 H4 V-4 H16 V12 Z" fill="{MUHIT_FON}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
    strelka = (f'<path d="M-16 -2 Q-10 -16 4 -14" fill="none" stroke="{QUYOSH}" stroke-width="3" stroke-linecap="round"/>'
               f'<path d="M-1 -19 L5 -14 L-1 -9" fill="none" stroke="{QUYOSH}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    return zina + strelka


@sahna('t_zina', 3)
def t_zina_3():
    """Tepada: ona qarsak chalib harakatini maqtaydi, bola qoʻllarini koʻtarib quvonadi. Keyin bola zinani
    koʻrsatib «yana!» deydi — ona bosh irgʻab, qoʻlini yana ushlaydi."""
    s = Sahna(8.4)
    T_ = _zina_joy(3)
    O_ = (T_[0] + ZN_ORA[0], T_[1] + ZN_ORA[1])
    bola = Kichkintoy(s, *T_, k=ZN_BOLA_K).qara(-3, 2)
    ona = Ona(s, *O_, k=ZN_ONA_K, holat='tik').qara(4, 2)
    M = (T_[0] + ZN_QOL[0] * ZN_BOLA_K, T_[1] + ZN_QOL[1] * ZN_BOLA_K)
    Mo = ona.mahalliy(*M)
    chapak(ona, 12, 36, marta=3, y=-62, keng=14, kalit_birga=True)
    oy = {p: v for p, v in ona._kaft['ong'][1].items() if 6 <= p <= 42}
    oy.update({0: Mo, 6: Mo, 46: 'dam', 84: 'dam', 92: Mo, 100: Mo})
    ona.qol('ong', ona._kaft['ong'][0], {p: (ona.kaft_dam('ong') if v == 'dam' else v) for p, v in oy.items()}, tomon='past')
    ona.gapir(14, 34, qadam=7).kul(36, 99).bosh(0, {0: 0, 66: 0, 70: 5, 74: -2, 78: 4, 82: 0, 100: 0})
    tep_ch, tep_ong = (-24, -92), (24, -92)
    kor = (-36, -42)
    bola.qol('ch', tep_ch, {0: ZN_QOL, 8: ZN_QOL, 14: tep_ch, 40: tep_ch, 48: kor, 78: kor, 88: ZN_QOL, 100: ZN_QOL})
    bola.qol('ong', tep_ong, {0: 'dam', 8: 'dam', 14: tep_ong, 40: tep_ong, 46: 'dam', 100: 'dam'})
    bola.kul(10, 44).ogiz(48, 60).qara(-3, 2, {0: (-3, 2), 44: (-3, 2), 48: (-4, 4), 80: (-4, 4), 86: (-3, 2), 100: (-3, 2)})
    sakra = s.sakra(20, 30, dy=-6)
    pf = pufak(294, 42, 52, 46, dum=(-20, 40), ich=_zina_belgi(), style=s.mayin((50, 82), kalit=False))
    return s.svg(_zina() + ona.chiz(qolsiz=('ong',)) + f'<g {sakra}>{bola.chiz()}</g>' + ona.qol_svg('ong') + pf
                 + yurak(O_[0] + 44, 56, 1.1, s.suz(16, 46, dy=-12, kalit=True))
                 + chaqna(s, [(T_[0] + 34, T_[1] - 128, 0.8), (T_[0] + 46, T_[1] - 92, 0.6)], 14, 40, kalit=True))


# ---------------- j_bekin: Bekinmachoq ----------------
# Chapda polgacha yetmaydigan parda: ortidagi bolaning oyoqchalari koʻrinib turadi. Ona bolani
# koʻzdan qochirmaydi (koʻzini yummaydi): xavfsizlik maydoni — «bola doim koʻzingiz oldida».

BK_PARDA = (14, 122, 30, YER - 22)       # parda: x0, x1, tepa, past
BK_BOLA, BK_BOLA_K = 70, 1.1              # parda ortidagi bola


def _bk_parda(s=None, silkin=(), style=''):
    """Parda. silkin: [(a, b)] — bola ortida kulib qimirlaganda parda tebranadi."""
    x0, x1, y0, y1 = BK_PARDA
    if silkin:
        k = {0: 0, 100: 0}
        for a, b in silkin:
            d = (b - a) / 4
            k.update({a: 0, a + d: 1.6, a + 2 * d: -1.4, a + 3 * d: 1.0, b: 0})
        style = s.bur(0, k, nuqta=((x0 + x1) / 2, y0))
    return _parda(x0, x1, y0, y1, style=style)


def _egilib(odam, e, f):
    """Egilish vaqtincha e boʻlganda f() natijasi: kalit pozadan boshqa paytdagi nuqtalar uchun."""
    asl = odam._egil
    odam._egil = e
    try:
        return f()
    finally:
        odam._egil = asl


def _stol(cx, eni=92, boyi=60):
    """Kichik stol (oldidan): ust taxta va toʻrt oyoq (orqadagilari ichkariroqda). cx — oʻrtasi."""
    sw = KONTUR
    w, ty = eni / 2, YER - boyi
    orqa = ''.join(f'<rect x="{cx + z * (w - 22) - 3.5:.1f}" y="{ty + 6}" width="7" height="{boyi - 12}" rx="3" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{sw}"/>'
                   for z in (-1, 1))
    old = ''.join(f'<rect x="{cx + z * (w - 9) - 5:.1f}" y="{ty + 6}" width="10" height="{boyi - 6}" rx="3.5" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw}"/>'
                  for z in (-1, 1))
    return (orqa + old + f'<rect x="{cx - w}" y="{ty - 4}" width="{eni}" height="13" rx="4" fill="{TANA}" stroke="{SIYOH}" stroke-width="{sw}"/>'
            f'<path d="M{cx - w + 6} {ty + 3} H{cx + w - 6}" stroke="{TOPCHA}" stroke-width="1.6" opacity="0.5"/>')


def _chiroq(x, uzun=26):
    """Shiftdan osilgan chiroq: sim, qalpoq va lampochka."""
    sw = KONTUR
    return (f'<path d="M{x} 0 V{uzun}" stroke="{SIYOH}" stroke-width="2.4"/>'
            f'<path d="M{x - 6} {uzun} H{x + 6} L{x + 19} {uzun + 18} H{x - 19} Z" fill="{AQL}" stroke="{SIYOH}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<path d="M{x - 7} {uzun + 18} A7 7 0 0 0 {x + 7} {uzun + 18}" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2"/>')


@sahna('j_bekin', 1)
def j_bekin_1():
    """Bola yurib borib parda ortiga «bekinadi»: pastdan oyoqchalari koʻrinib turadi, keyin parda chetidan
    moʻralaydi — koʻrinib tursa ham boʻladi. Ona tizzada oʻtirib uni koʻzdan qochirmay kuzatadi va kuladi."""
    s = Sahna(9)
    BX0, PK = 188, 44
    bola = Kichkintoy(s, BX0, k=BK_BOLA_K).kul(0, 99)
    bola.qara(6, 0, yol={0: (-6, 0), 50: (-6, 0), 56: (6, 0), 82: (6, 0), 88: (-6, 0), 100: (-6, 0)})
    yur = _yurish(s, bola, 8, 40, BK_BOLA - BX0, qadam=6, kalit=1.0)
    mora = s.sur((PK, 0), {0: (0, 0), 50: (0, 0), 56: (PK, 0), 80: (PK, 0), 86: (0, 0), 100: (0, 0)})
    qayt = s.harakat(O(1), {0: O(0), 3: O(1), 95: O(1), 98: O(0), 100: O(0)}, ease='linear')
    ona = Ona(s, 268, k=1.0).kul(0, 99)
    ona.qara(-9, 1, yol={0: (-5, 2), 8: (-5, 2), 40: (-9, 1), 100: (-9, 1)})
    ona.gapir(58, 76, qadam=5, kalit=False).qatlam('qosh_baland', (56, 82))
    bx, by = BK_BOLA + PK, YER - 95 * BK_BOLA_K
    return s.svg(soya(268, 52) + ona.chiz()
                 + f'<g {qayt}><g {yur}><g {mora}>{soya(BX0, 22)}{bola.chiz()}</g></g></g>' + _bk_parda()
                 + chaqna(s, [(bx + 38, by - 30, 0.8), (bx + 44, by + 6, 0.6)], 56, 80, kalit=True))


@sahna('j_bekin', 2)
def j_bekin_2():
    """Bola parda ortida (oyoqchalari koʻrinadi). Ona ovoz chiqarib izlaydi: egilib stol ostiga qaraydi, qoʻli
    bilan koʻrsatadi va «Yoʻq!» deb bosh chayqaydi; keyin shiftdagi chiroqqa qaraydi — yana «Yoʻq!». Har gal
    parda qimirlaydi: bola ichida kuladi. Oxirida ona parda tomonga qaraydi."""
    s = Sahna(10)
    SX, OX, LX = 178, 272, 212
    E = -24
    ona = Ona(s, OX, k=1.0).egil(E, {0: 0, 6: 0, 12: E, 34: E, 40: 0, 100: 0}).kul(76, 99, kalit=False)
    U = ona.mahalliy(SX + 22, YER - 26)                                 # stol osti (egilganda)
    L = _egilib(ona, 0, lambda: ona.mahalliy(LX + 14, 102))             # chiroq tomonga (tik)
    ona.qol('ch', U, {0: 'dam', 6: 'dam', 12: U, 34: U, 40: 'dam', 44: 'dam', 50: L, 70: L, 76: 'dam', 100: 'dam'})
    ona.qara(-7, 8, yol={0: (-5, 2), 6: (-5, 2), 12: (-7, 8), 34: (-7, 8), 40: (-4, 0), 44: (-3, -9), 72: (-3, -9),
                         78: (-9, 1), 100: (-9, 1)})
    ona.gapir(12, 22, qadam=5).gapir(26, 33, qadam=3.5, kalit=False).gapir(48, 58, qadam=5, kalit=False).gapir(62, 69, qadam=3.5, kalit=False)
    ona.qatlam('qosh_baland', (12, 24), (46, 60))
    ona.bosh(0, {0: 0, 24: 0, 26: -6, 28: 6, 30: -6, 32: 6, 34: 0, 60: 0, 62: -6, 64: 6, 66: -6, 68: 6, 70: 0, 100: 0})
    bola = Kichkintoy(s, BK_BOLA, k=BK_BOLA_K).kul(0, 99)
    sakra = s.sakra(27, 63, dy=-3, eni=3)
    gap1 = gap(ona, -1, style=s.mayin((12, 34), kalit=True))
    gap2 = _egilib(ona, 0, lambda: gap(ona, -1, style=s.mayin((48, 70), kalit=False)))
    return s.svg(_chiroq(LX) + _stol(SX) + f'<g {sakra}>{bola.chiz()}</g>' + _bk_parda(s, ((24, 36), (60, 72)))
                 + soya(OX, 52) + ona.chiz() + gap1 + gap2
                 + chaqna(s, [(104, 118, 0.7)], 24, 38) + chaqna(s, [(104, 118, 0.7)], 60, 74))


@sahna('j_bekin', 3)
def j_bekin_3():
    """«Topdim!»: ona pardani chetga tortadi, bola quvonib qoʻllarini koʻtaradi, onaning oldiga yuradi — ona uni
    quchoqlaydi. Keyin almashadi: ona parda ortiga bekinadi, lekin biroz koʻrinib turadi (etagi chiqib turibdi,
    boshi parda chetidan moʻralaydi). Bola uni koʻrsatib kuladi."""
    s = Sahna(12)
    x0, x1, y0, y1 = BK_PARDA
    # --- A: topdim va quchoq (0..52) ---
    OA, BA, BH = 164, 80, 100                             # ona, parda ortidagi va quchoqdagi bola
    FOLD = 0.44
    E_TORT, E_QUCH = -26, -6
    ona = Ona(s, OA, k=1.0).egil(E_QUCH, {0: 0, 4: 0, 9: E_TORT, 20: E_TORT, 26: 0, 32: 0, 38: E_QUCH, 100: E_QUCH})
    ona.kul(0, 99).gapir(14, 26, qadam=4, kalit=False).qatlam('qosh_baland', (12, 24), kalit=False)
    ona.qara(-6, 4, yol={0: (-8, 2), 30: (-8, 2), 36: (-6, 4), 100: (-6, 4)})
    tort = lambda X, Y: _egilib(ona, E_TORT, lambda: ona.mahalliy(X, Y))
    G0, G1 = tort(x1 - 3, 200), tort(x0 + (x1 - x0) * FOLD - 3, 200)   # pastroqdan: qoʻl bola yuzini yopmasin
    ch_q = ona.mahalliy(BH - 16, 212)                     # bolaning orqasidan (beli)
    ong_q = ona.mahalliy(BH + 24, 206)                    # bolaning yonida
    ona.qol('ch', ch_q, {0: 'dam', 4: 'dam', 9: G0, 12: G0, 20: G1, 26: 'dam', 34: 'dam', 40: ch_q, 100: ch_q})
    ona.qol('ong', ong_q, {0: 'dam', 34: 'dam', 40: ong_q, 100: ong_q})
    parda_st = s.harakat(T(f'scale({FOLD},1)'), {0: T('none'), 12: T('none'), 20: T(f'scale({FOLD},1)'), 100: T(f'scale({FOLD},1)')},
                         nuqta=(x0, y0))
    bola = Kichkintoy(s, BA, k=BK_BOLA_K).kul(0, 99).qara(6, -2)
    tep_ch, tep_ong = (-24, -92), (24, -92)
    bola.qol('ch', 'dam', {0: 'dam', 18: 'dam', 22: tep_ch, 28: tep_ch, 32: 'dam', 100: 'dam'})
    yelka = bola.mahalliy(OA - 26 - (BH - BA), 172)
    bola.qol('ong', yelka, {0: 'dam', 18: 'dam', 22: tep_ong, 28: tep_ong, 32: 'dam', 36: 'dam', 42: yelka, 100: yelka})
    bola.qatlam('ogiz_ochiq', (20, 32), kalit=False)
    yur = _yurish(s, bola, 30, 38, BH - BA, qadam=2, kalit=1.0)
    sakra = s.sakra(21, dy=-8)
    A = (f'<g {sakra}><g {yur}>{soya(BA, 22)}{bola.chiz(qolsiz=("ong",))}</g></g>' + _bk_parda(style=parda_st)
         + soya(OA, 52) + ona.chiz() + f'<g {sakra}><g {yur}>{bola.qol_svg("ong")}</g></g>'
         + yurak(OA - 20, 64, 1.1, s.suz(40, 52, dy=-16, kalit=True))
         + chaqna(s, [(BA + 40, 120, 0.8), (BA - 30, 110, 0.7)], 18, 32))
    # --- B: ona parda ortida, biroz koʻrinadi (52..100) ---
    OB, BB = 108, 236
    E_MORA = 22
    ona2 = Ona(s, OB, k=1.0).egil(E_MORA, {0: 0, 58: 0, 64: E_MORA, 76: E_MORA, 81: 0, 85: 0, 90: E_MORA, 100: E_MORA})
    ona2.kul(0, 99).qara(8, 2)
    bola2 = Kichkintoy(s, BB, k=BK_BOLA_K).kul(66, 99, kalit=False).qara(-6, 0, yol={0: (6, -2), 58: (6, -2), 62: (-6, 0), 100: (-6, 0)})
    kor = bola2.mahalliy(BB - 44, 176)
    bola2.qol('ch', kor, {0: 'dam', 64: 'dam', 70: kor, 100: kor})
    bola2.gapir(70, 84, qadam=4, kalit=False)
    B = (soya(OB, 52) + ona2.chiz() + _bk_parda() + soya(BB, 22) + f'<g {s.sakra(72, dy=-6)}>{bola2.chiz()}</g>'
         + chaqna(s, [(150, 112, 0.8), (BB + 34, 140, 0.7)], 70, 92))
    return s.svg(f'<g {s.mayin((0, 52), kalit=True, otish=3)}>{A}</g>' + f'<g {s.mayin((50, 100), kalit=False, otish=3)}>{B}</g>')


# ---------------- j_alo: Alo, kim bu? ----------------
# «Telefon» — banan (haqiqiy telefon yoʻq). Ona tizzada chapda, bola tik oʻngda.

AL_ONA, AL_ONA_K = 108, 1.1
AL_BOLA, AL_BOLA_K = 242, 1.15


def _banan(k=1.0, oyna=False):
    """Banan (tik turgan, oʻngga egilgan; oyna=True — chapga): (0, 0) — oʻrtasi, ushlanadigan joy."""
    return (f'<g transform="scale({-k if oyna else k} {k})">'
            f'<path d="M-5 -26 L-3 -19" stroke="{SIYOH}" stroke-width="3.6" stroke-linecap="round"/>'
            f'<path d="M-4 -20 Q20 0 -1 22 Q-3 23.5 -4 21 Q5 0 -7 -18 Q-6 -21 -4 -20 Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-2.5 -14 Q9 0 -1 15" fill="none" stroke="{TOPCHA}" stroke-width="1.6" stroke-linecap="round" opacity="0.6"/>'
            f'<circle cx="-2.5" cy="21.5" r="1.6" fill="{SIYOH}"/></g>')


def _al_odamlar(s):
    ona = Ona(s, AL_ONA, k=AL_ONA_K)
    bola = Kichkintoy(s, AL_BOLA, k=AL_BOLA_K)
    return ona, bola, soya(AL_ONA, 58) + soya(AL_BOLA, 24)


def _quloq(odam, yon, dx=0, dy=0):
    """Quloq yonidagi nuqta (sahnada): telefon shu yerga tutiladi."""
    if isinstance(odam, Ona):
        x, y = odam._bosh_nuqta(23.5, -130)
    else:
        x, y = odam.BOSH[2] - 0.5, odam.BOSH[1] + 2
    z = -1 if yon == 'ch' else 1
    return odam.sahnaga(z * x + dx, y + dy)


def _banan_tut(s, odam, yon, kadrlar, kalit, oyna=False, ofset=(0, -8)):
    """Qoʻldagi banan: kaftdan ofset qadar siljigan, burchagi kadrlar boʻyicha (daraja). Quloqqa tutilganda
    bananning doʻngi tashqariga qaraydi: chap quloqda oyna=True."""
    b = _banan(1.25, oyna)
    ich = f'<g {s.bur(kalit, kadrlar, origin="center")}>{b}</g>' if kadrlar else f'<g transform="rotate({kalit})">{b}</g>'
    return _qolda(s, odam, yon, ich, ofset=ofset)


@sahna('j_alo', 1)
def j_alo_1():
    """Ona bananni «telefon» qilib qulogʻiga tutadi va gapiradi: «Alo, buvi! Yaxshimisiz?» (pufakda buvining
    yuzi). Bola qiziqib qaraydi, keyin kuladi."""
    s = Sahna(9)
    ona, bola, fon = _al_odamlar(s)
    Q = _quloq(ona, 'ong', 9, 10)
    ona.qol('ong', ona.mahalliy(*Q), {0: 'dam', 6: 'dam', 14: ona.mahalliy(*Q), 86: ona.mahalliy(*Q), 94: 'dam', 100: 'dam'})
    ona.kul(0, 99).gapir(16, 76, qadam=5).qara(3, -3, yol={0: (5, 2), 10: (3, -3), 80: (3, -3), 88: (5, 2), 100: (5, 2)})
    bola.qara(-6, 0).qatlam('qosh_baland', (10, 50)).kul(52, 99, kalit=False)
    banan = _banan_tut(s, ona, 'ong', {0: 0, 6: 0, 14: 18, 86: 18, 94: 0, 100: 0}, 18)
    pf = pufak(176, 50, 58, 52, dum=(-26, 34), ich=_buvi_yuz(1.05), style=s.mayin((18, 78)))
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + ona.qol_svg('ong') + banan + f'<g {s.sakra(54, dy=-6)}>{bola.chiz()}</g>'
                 + pf + gap(ona, -1, style=s.mayin((18, 76))))


@sahna('j_alo', 2)
def j_alo_2():
    """«Jiring-jiring!»: banan ona qoʻlida tebranadi (ovoz yoylari). Ona «Bu senga!» deb uni bolaning qulogʻiga
    tutadi. Bola avval hayron, keyin quloq solib kuladi."""
    s = Sahna(9)
    ona, bola, fon = _al_odamlar(s)
    Old = ona.mahalliy(172, 166)                              # oldinda ushlab turibdi
    Qb = _quloq(bola, 'ch', -3, 30)                           # qoʻl bananning pastki qismida
    B = ona.mahalliy(*Qb)
    ona.qol('ong', B, {0: 'dam', 4: 'dam', 10: Old, 34: Old, 46: B, 100: B})
    ona.kul(0, 99).gapir(10, 28, qadam=3.5, kalit=False).gapir(32, 44, qadam=4.5).qara(5, 0)
    ona.qatlam('qosh_baland', (8, 30), kalit=False)
    bola.qara(-6, 0).qatlam('qosh_baland', (10, 34), kalit=False).kul(48, 99)
    tebran = {0: 0, 10: 0}
    for i in range(8):
        tebran[12 + i * 2.5] = 12 if i % 2 == 0 else -12
    tebran.update({32: 0, 46: -10, 100: -10})
    banan = _banan_tut(s, ona, 'ong', tebran, -10, oyna=True, ofset=(0, -16))
    ov = s.mayin((10, 32), kalit=False)
    ovozlar = ovoz(196, 146, 1, ov) + ovoz(148, 146, -1, ov)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + f'<g {s.sakra(50, dy=-5)}>{bola.chiz()}</g>' + ona.qol_svg('ong') + banan
                 + ovozlar + gap(ona, -1, style=s.mayin((32, 46), kalit=True)))


@sahna('j_alo', 3)
def j_alo_3():
    """Bola bananni oʻz qulogʻiga tutib turibdi. Ona «Alo» deyishga undaydi va kutadi (nuqtalar). Bola nimadir
    deydi — ona javob beradi, ikkalasi kuladi (yurak)."""
    s = Sahna(10)
    ona, bola, fon = _al_odamlar(s)
    Qb = _quloq(bola, 'ch', -3, 22)
    bola.qol('ch', bola.mahalliy(*Qb))
    bola.qara(-6, 0).gapir(40, 56, qadam=4).kul(80, 99, kalit=False).qatlam('qosh_baland', (40, 58), kalit=False)
    ona.qara(5, 0).gapir(4, 12, qadam=4, kalit=False).gapir(60, 78, qadam=4.5, kalit=False).kul(60, 99, kalit=False)
    ona.qatlam('qosh_baland', (14, 38))
    banan = _banan_tut(s, bola, 'ch', None, -10, oyna=True)
    return s.svg(fon + ona.chiz() + bola.chiz(qolsiz=('ch',)) + bola.qol_svg('ch') + banan
                 + gap(ona, 1, style=s.mayin((2, 14), (60, 78), kalit=False))
                 + kutish(s, 160, 104, 14, 38)
                 + gap(bola, 1, style=s.mayin((40, 58), kalit=True))
                 + yurak(176, 84, 1.1, s.suz(80, 98, dy=-16, kalit=False)) + chaqna(s, [(206, 96, 0.7)], 80, 96))


# ---------------- t_qum: Qum bilan oʻyin ----------------
# Hovlidagi toza qum. Ona tizzada chapda, bola qumda oʻtiribdi (oʻngda). Plastik qoshiq va piyola.

QM_ONA, QM_ONA_K, QM_EGIL = 70, 1.1, 14
QM_BOLA, QM_BOLA_K = 258, 1.25
QM_QUM = YER - 6                  # qum usti
QM_PK = 1.4                       # piyola kattaligi
QM_PH = 20 * QM_PK                # piyola boʻyi (tubidan ogʻzigacha)
QM_Q = 36                         # qoshiq uzunligi (kaftdan choʻmichgacha)
QUM, QUM_DON = QUYOSH_OCH, TOPCHA


def _qum_don(nuqtalar, r=1.3):
    return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{QUM_DON}" opacity="0.7"/>' for x, y in nuqtalar)


def _qum_maydon():
    """Qum maydoni: toʻlqinsimon usti va mayda donachalar."""
    d = f'M-10 {QM_QUM + 3} ' + ''.join(f'Q{10 + 40 * i} {QM_QUM - 4} {30 + 40 * i} {QM_QUM + 2} ' for i in range(9)) + f'V{BOYI + 10} H-10 Z'
    don = _qum_don([(18 + 37 * i + (i % 3) * 5, QM_QUM + 9 + (i % 2) * 8) for i in range(9)])
    return f'<path d="{d}" fill="{QUM}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>' + don


def _uyum(x, eni=40, boyi=14, style=''):
    """Qum uyumi (pastki chetining oʻrtasi (x, QM_QUM)). style — tagidan kattalashadi."""
    w = eni / 2
    d = f'M{x - w} {QM_QUM + 3} Q{x - w * 0.55:.1f} {QM_QUM - boyi} {x} {QM_QUM - boyi} Q{x + w * 0.55:.1f} {QM_QUM - boyi} {x + w} {QM_QUM + 3} Z'
    don = _qum_don([(x - w * 0.4, QM_QUM - boyi * 0.3), (x + w * 0.1, QM_QUM - boyi * 0.65), (x + w * 0.45, QM_QUM - boyi * 0.15)])
    return f'<g {style}><path d="{d}" fill="{QUM}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>{don}</g>'


def _qm_piyola(yuz_st='', uyum_st=''):
    """Plastik piyola (yon tomondan): (0, 0) — tubining oʻrtasi. yuz_st — ogʻzidagi qum yuzasi, uyum_st —
    tepasidagi qum uyumchasi (toʻlganda) koʻrinishi."""
    k = QM_PK
    sw, iw = KONTUR / k, 1.8 / k
    tana = f'<path d="M-12 -20 Q-12 -2 -6 0 H6 Q12 -2 12 -20 Z" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
    ogiz = f'<ellipse cx="0" cy="-20" rx="12" ry="3.4" fill="{OQ}" stroke="{SIYOH}" stroke-width="{iw:.2f}"/>'
    yuz = f'<ellipse cx="0" cy="-20" rx="12" ry="3.4" fill="{QUM}" stroke="{SIYOH}" stroke-width="{iw:.2f}" {yuz_st}/>' if yuz_st is not None else ''
    uyum = (f'<g {uyum_st}><path d="M-11.5 -20 Q-8 -28.5 0 -28.5 Q8 -28.5 11.5 -20 Z" fill="{QUM}" stroke="{SIYOH}" stroke-width="{iw:.2f}" stroke-linejoin="round"/>'
            f'<circle cx="-4" cy="-24" r="1" fill="{QUM_DON}"/><circle cx="3.5" cy="-25.5" r="1" fill="{QUM_DON}"/></g>') if uyum_st is not None else ''
    yalt = f'<path d="M-7 -14 Q-7 -6 -3 -4" fill="none" stroke="{OQ}" stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>'
    return f'<g transform="scale({k})">{tana}{ogiz}{yuz}{uyum}{yalt}</g>'


def _qoshiq_qolda(s, odam, burchak_kalit, burchaklar, qum_st):
    """Qoʻldagi qoshiq: kaft yoʻlida, burchagi (daraja) kadrlar boʻyicha; qum_st — choʻmichdagi qum."""
    q = _qoshiq(QM_Q, ovqat=qum_st)
    ich = f'<g {s.bur(burchak_kalit, burchaklar, nuqta=(0, 0))}>{q}</g>' if burchaklar else f'<g transform="rotate({burchak_kalit})">{q}</g>'
    return _qolda(s, odam, 'ong', ich)


def _tokil(s, x, y, a, b, kalit=False, dy=14):
    """Qoshiq yoki piyoladan toʻkilayotgan qum donalari: (x, y) dan pastga, a..b oraligʻida."""
    don = _qum_don([(x - 3, y), (x + 2, y + 5), (x - 1, y + 10), (x + 3, y + 14)], r=2.3)
    st = s.harakat(T('translateY(4px)') if kalit else T('none'),
                   {0: T('none'), a: T('none'), b: T(f'translateY({dy}px)'), 100: T(f'translateY({dy}px)')}, ease='linear')
    return f'<g {s.korin((a, b), kalit=kalit)}><g {st}>{don}</g></g>'


@sahna('t_qum', 1)
def t_qum_1():
    """Ona qoshiq bilan uyumdan qum oladi va piyolaga soladi — uch marta; piyola asta toʻladi (oxirida
    tepasida uyumcha). Bola qiziqib kuzatadi va kuladi."""
    s = Sahna(10)
    ona = Ona(s, QM_ONA, k=QM_ONA_K).egil(QM_EGIL).qara(5, 6).kul(90, 99, kalit=False)
    bola = Chaqaloq(s, QM_BOLA, k=QM_BOLA_K, soch='kalta').qara(-6, 4)
    bola.qatlam('qosh_baland', (24, 30), (54, 60), (84, 90), kalit=False).kul(88, 99, kalit=False)
    UY, PX = (150, QM_QUM), 192
    rim = QM_QUM + 2 - QM_PH
    dam = ona.sahnaga(*ona.kaft_dam('ong'))
    kaft, burchak, qum_ko, tokil = {0: dam, 100: dam}, {0: 20, 100: 20}, [], ''
    for i, a in enumerate((4, 34, 64)):
        for dt, uch, b in ((0, (UY[0] - 4, UY[1] - 20), 50), (5, (UY[0] + 2, UY[1] - 6), 40), (10, (UY[0] + 18, rim - 22), 8),
                           (16, (PX - 4, rim - 12), 6), (20, (PX - 2, rim - 8), 62), (25, (PX - 8, rim - 20), 12)):
            kaft[a + dt], burchak[a + dt] = _kaft_uchun(uch, b, QM_Q), b
        qum_ko.append((a + 5, a + 20))
        tokil += _tokil(s, PX - 1, rim - 6, a + 19, a + 25, kalit=(i == 1))
    kaft[94] = dam
    burchak[94] = 20
    ona.qol('ong', ona.mahalliy(*kaft[54]), {p: ona.mahalliy(*v) for p, v in kaft.items()})
    qoshiq = _qoshiq_qolda(s, ona, 62, burchak, s.korin(*qum_ko, kalit=False))
    piyola = _jt(PX, QM_QUM + 2, _qm_piyola(s.korin((24, 99.9)), s.harakat(T('scale(1,0.5)'), {0: T('scale(0)'), 54: T('scale(0)'), 56: T('scale(1,0.5)'),
                                                                                              84: T('scale(1,0.5)'), 86: T('scale(1)'), 99.9: T('scale(1)'), 100: T('scale(0)')},
                                                                                            nuqta=(0, -20))))
    return s.svg(_qum_maydon() + _uyum(UY[0], 46, 16) + piyola + tokil
                 + ona.chiz(qolsiz=('ong',)) + qoshiq + ona.qol_svg('ong') + f'<g {s.sakra(90, dy=-5)}>{bola.chiz()}</g>')


QM_G0 = (258, 238)               # bola chap qoʻli piyolani shu yerdan ushlab turadi (piyola oʻng yonidan)
QM_GP = (-14, 20)                # ushlagan joydan piyola tubining oʻrtasigacha
QM_TOK = (206, 214)              # piyolani koʻtarib agʻdaradigan joy
QM_UY2 = 206                     # agʻdarilgan qum uyumi


def _qm_bola(s, bola, shapil=True):
    """Bola oʻzi: qoshiq bilan ikki marta piyolaga qum soladi (4..42), qoshiqni qoʻyadi (44..50), piyolani
    koʻtarib agʻdaradi — qum toʻkilib uyum boʻladi (52..66), boʻsh piyolani joyiga qoʻyadi (66..72);
    shapil=True — keyin ikki kafti bilan qumni shapillatadi (74..94). Kalit — agʻdarish payti.
    Qaytaradi: bola tanasidan keyin chiziladigan SVG."""
    sq = bola.sahnaga
    # oʻng qoʻl: qoshiq
    dam = sq(*bola.kaft_dam('ong'))
    kaft, burchak, qum_ko = {0: dam, 2: dam}, {0: 60, 2: 60}, []
    for a in (4, 23):
        for dt, uch, b in ((0, (298, QM_QUM - 14), 70), (4, (300, QM_QUM - 2), 74), (8, (292, QM_QUM - 34), 120),
                           (12, (QM_G0[0] + QM_GP[0] + 2, QM_G0[1] + QM_GP[1] - QM_PH - 12), 180),
                           (15, (QM_G0[0] + QM_GP[0] + 2, QM_G0[1] + QM_GP[1] - QM_PH - 8), 148), (18, (226, 206), 170)):
            kaft[a + dt], burchak[a + dt] = _kaft_uchun(uch, b, QM_Q), b
        qum_ko.append((a + 4, a + 16))
    QY = (290, 242)                                                 # qoshiq qumga qoʻyiladi
    kaft.update({44: QY, 48: QY, 54: dam, 100: dam})
    burchak.update({44: 12, 100: 12})
    if shapil:
        for t_ in (76, 84, 92):
            kaft.update({t_ - 2: dam, t_: (286, 244), t_ + 2: dam})
    bola.qol('ong', bola.mahalliy(*dam), {p: bola.mahalliy(*v) for p, v in kaft.items()})
    qoshiq = f'<g {s.korin((0, 48), kalit=False)}>{_qoshiq_qolda(s, bola, 60, burchak, s.korin(*qum_ko, kalit=False))}</g>'
    qoshiq += f'<g {s.korin((48, 100))}><g transform="translate({QY[0]} {QY[1]}) rotate(12)">{_qoshiq(QM_Q)}</g></g>'
    # chap qoʻl: piyola
    tok, joy = QM_TOK, QM_G0
    ch = {0: joy, 50: joy, 56: tok, 66: tok, 72: joy, 100: joy}
    if shapil:
        pat = (QM_UY2 + 8, QM_QUM - 16)
        for t_ in (80, 88):
            ch.update({t_ - 3: joy, t_: pat, t_ + 2: pat, t_ + 4: joy})
    bola.qol('ch', bola.mahalliy(*tok), {p: bola.mahalliy(*v) for p, v in ch.items()})
    pyl = lambda: _qm_piyola(s.korin((19, 60), kalit=False), s.korin((38, 60), kalit=False))
    ayl = s.bur(-120, {0: 0, 56: 0, 61: -120, 66: -120, 71: 0, 100: 0}, nuqta=(0, 0))
    qolda = _qolda(s, bola, 'ch', f'<g {ayl}><g transform="translate({QM_GP[0]} {QM_GP[1]})">{pyl()}</g></g>')
    piyola = (f'<g {s.korin((0, 72))}>{qolda}</g>'
              + f'<g {s.korin((72, 100), kalit=False)}>{_jt(joy[0] + QM_GP[0], joy[1] + QM_GP[1], _qm_piyola(None, None))}</g>')
    # toʻkilgan qum
    uy_st = s.harakat(T('scale(0.6)'), {0: T('scale(0)'), 60: T('scale(0)'), 66: T('scale(1)'), 98: T('scale(1)'), 100: T('scale(0)')},
                      nuqta=(QM_UY2, QM_QUM))
    uyum = _uyum(QM_UY2, 38, 18, uy_st) + _tokil(s, tok[0] - 1, tok[1] + 18, 60, 67, kalit=True, dy=18)
    sachra = ''
    if shapil:
        for t_, (x, y) in ((76, (286, 250)), (80, (QM_UY2 + 8, QM_QUM - 14)), (84, (286, 250)), (88, (QM_UY2 + 8, QM_QUM - 14)), (92, (286, 250))):
            sachra += f'<g {s.pop(t_, t_ + 5, kalit=False)}>{_qum_don([(x - 12, y - 8), (x + 11, y - 10), (x, y - 16)], r=2)}</g>'
    return piyola, uyum, qoshiq, sachra


@sahna('t_qum', 2)
def t_qum_2():
    """Bola oʻzi oʻynaydi: qoshiq bilan piyolani toʻldiradi, qoshiqni qoʻyib, piyolani koʻtaradi va agʻdaradi —
    qum toʻkilib uyumcha boʻladi. Soʻng kaftlari bilan qumni shapillatadi, qum donalari sachraydi. Ona kuladi."""
    s = Sahna(11)
    ona = Ona(s, QM_ONA, k=QM_ONA_K).qara(8, 5, yol={0: (8, 5), 70: (8, 5), 76: (7, 1), 100: (7, 1)}).kul(0, 99)
    bola = Chaqaloq(s, QM_BOLA, k=QM_BOLA_K, soch='kalta').qara(-6, 5)
    bola.qatlam('qosh_baland', (56, 70)).kul(74, 99, kalit=False).ogiz(76, 94, kalit=False)
    piyola, uyum, qoshiq, sachra = _qm_bola(s, bola)
    return s.svg(_qum_maydon() + _uyum(150, 46, 16) + ona.chiz()
                 + bola.chiz(qolsiz=('ch', 'ong')) + uyum + piyola + bola.qol_svg('ch') + qoshiq + bola.qol_svg('ong') + sachra
                 + chaqna(s, [(QM_UY2 - 26, 200, 0.7)], 64, 78))


def _qm_belgi(tur):
    """Pufak uchun: 'toldi' — tepasigacha qum toʻla piyola; 'tokildi' — agʻdarilgan piyola va toʻkilgan qum."""
    if tur == 'toldi':
        return f'<g transform="translate(0 15) scale(0.72)">{_qm_piyola("", "")}</g>'
    don = _qum_don([(-7, 4), (-3, 8), (-8, 11)], r=1.8)
    uy = (f'<path d="M-18 18 Q-14 9 -7 9 Q0 9 4 18 Z" fill="{QUM}" stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round"/>')
    return (f'{uy}{don}<g transform="translate(6 -4) rotate(-120) translate({QM_GP[0] * 0.72:.1f} {QM_GP[1] * 0.72:.1f}) scale(0.72)">'
            f'{_qm_piyola(None, None)}</g>')


@sahna('t_qum', 3)
def t_qum_3():
    """Bola piyolani toʻldiradi — ona aytadi: «Toʻldi!» (pufakda toʻla piyola). Bola agʻdaradi — ona: «Toʻkildi!»
    (agʻdarilgan piyola). Har harakatga bitta soʻz; ikkalasi kuladi."""
    s = Sahna(11)
    ona = Ona(s, QM_ONA, k=QM_ONA_K).qara(8, 5, yol={0: (8, 5), 74: (8, 5), 80: (7, 1), 100: (7, 1)})
    ona.gapir(40, 50, qadam=5).gapir(64, 74, qadam=5, kalit=False).kul(76, 99, kalit=False).qatlam('qosh_baland', (38, 52), (62, 76), kalit=False)
    bola = Chaqaloq(s, QM_BOLA, k=QM_BOLA_K, soch='kalta').qara(-6, 5)
    bola.qatlam('qosh_baland', (56, 70)).kul(76, 99, kalit=False)
    piyola, uyum, qoshiq, _ = _qm_bola(s, bola, shapil=False)
    ich = _gap(f'<g {s.pop(40, 97)}>{_qm_belgi("toldi")}</g>', f'<g {s.pop(64, 97)}>{_qm_belgi("tokildi")}</g>', oraliq=44)
    return s.svg(_qum_maydon() + _uyum(150, 46, 16) + ona.chiz()
                 + bola.chiz(qolsiz=('ch', 'ong')) + uyum + piyola + bola.qol_svg('ch') + qoshiq + bola.qol_svg('ong')
                 + pufak(158, 58, 100, 58, dum=(-56, 42), ich=ich, style=s.mayin((38, 98)))
                 + yurak(242, 112, 1.0, s.suz(80, 98, dy=-16, kalit=False)))
