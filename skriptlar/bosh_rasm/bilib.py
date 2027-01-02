"""«Bilib qoʻying» jumlalarining katta rasmlari (fonsiz): oʻyin qadamlarida mos rasm boʻlmaganlari.

suv, asal, surma, tanga, qalpoq, janjal, spirt, choy, boji: bola yonida kesib tashlangan narsa («mumkin emas» belgisi, faqat rang emas, shakl ham).
gosht, suttishi: bola yonida kerakli narsa (yashil halqa va belgilangan «ptichka»).
ota: ota chaqaloqni koʻtarib gapiryapti. yigi: yigʻlagan chaqaloq ona bagʻrida tinchlanadi. emizish: bola ona bagʻrida xotirjam.
begona: bola ona qoʻlida, buvi shoshilmay kutib turibdi. majburlash: bola yuzini oʻgirdi, ona qoshiqni qaytarib qoʻydi.
korsatish: bola toʻpni qoʻli bilan koʻrsatadi, ona nomini aytib, uzatadi.
"""
import math

from ..oyin_rasm import asos
from ..oyin_rasm.asos import (ANOR, AQL, AQL_FON, JAMIYAT, JAMIYAT_FON, KONTUR, KULRANG, KULRANG_OCH, MUHIT, MUHIT_FON, OQ, QALB, QALB_FON, QUYOSH, QUYOSH_OCH,
                              SIYOH, TANA_FON, T, UYCHA, YER, Sahna, soya, yurak)
from ..oyin_rasm.joylashuv import gap, ichki, qolda_tik, qolda_tik_chiz, quchoq, quchoq_chiz
from ..oyin_rasm.narsalar import baland_stul, gilam, narsa, pufak, top
from ..oyin_rasm.odamlar import Buvi, Chaqaloq, Kichkintoy, Ona, Ota, Yorgak
from ..oyin_rasm.uslub import yumshat

ST = f'stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round" stroke-linecap="round"'
SUV = '#8FB7F2'


# ---------------- narsalar: markazi (0, 0), sigʻimi taxminan 76 px ----------------

def _suv():
    """Suvli stakan: suv sathi va yaltirash."""
    return (f'<path d="M-29 -38L-21 37H21L29 -38Z" fill="{OQ}" {ST}/>'
            f'<path d="M-26 -12L-21 35H21L26 -12Q13 -18 0 -12T-26 -12Z" fill="{SUV}"/>'
            f'<path d="M-29 -38L-21 37H21L29 -38Z" fill="none" {ST}/>'
            f'<path d="M-15 -4L-12 24" fill="none" stroke="{OQ}" stroke-width="4.500" stroke-linecap="round" opacity=".8"/>')


def _asal():
    """Asal solingan shisha idish va yogʻoch qoshiqcha."""
    return (f'<path d="M14 -40L30 -66" fill="none" stroke="{SIYOH}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M14 -40L30 -66" fill="none" stroke="#D9A066" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M-27 -20C-36 -12 -37 26 -28 35H28C37 26 36 -12 27 -20Z" fill="{QUYOSH}" {ST}/>'
            f'<path d="M-32 4Q0 14 32 4L32 14Q0 24 -32 14Z" fill="{OQ}" opacity=".85"/>'
            f'<path d="M-24 -12C-28 -4 -28 -2 -28 0" fill="none" stroke="{OQ}" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
            f'<rect x="-29" y="-36" width="58" height="16" rx="7" fill="{QUYOSH_OCH}" {ST}/>')


def _surma():
    """Surmadon va uchi qoraygan milcha."""
    return (f'<path d="M22 32L34 -34" fill="none" stroke="{SIYOH}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M22 32L34 -34" fill="none" stroke="{KULRANG}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M31.500 -20L34.500 -37" fill="none" stroke="#3A3148" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-20 -12C-36 0 -34 34 -18 36H2C18 34 20 0 4 -12Z" fill="{QALB}" {ST}/>'
            f'<path d="M-25 12Q-8 20 9 12" fill="none" stroke="{OQ}" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
            f'<rect x="-17" y="-22" width="18" height="12" rx="4" fill="{QUYOSH}" {ST}/>'
            f'<circle cx="-8" cy="-29" r="8" fill="{QUYOSH}" {ST}/>')


def _tanga():
    """Tanga va uni bogʻlaydigan plastir."""
    return (f'<g transform="rotate(-18)"><rect x="-40" y="-15" width="80" height="30" rx="13" fill="#F2C6A0" {ST}/>'
            f'<rect x="-15" y="-15" width="30" height="30" fill="#FBE6D3"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.700" fill="#D9A27A"/>' for x in (-29, -22, 22, 29) for y in (-5, 5)) + '</g>'
            f'<circle r="21" fill="{QUYOSH}" {ST}/><circle r="14.500" fill="none" stroke="{OQ}" stroke-width="2.600" opacity=".9"/>'
            f'<path d="M0 -8L2.300 -2.600L8 -2L3.700 1.800L5 7.500L0 4.500L-5 7.500L-3.700 1.800L-8 -2L-2.300 -2.600Z" fill="{OQ}"/>')


def _qalpoq():
    """Popukli toʻqilgan qalpoqcha."""
    return (f'<circle cx="0" cy="-36" r="11" fill="{OQ}" {ST}/>'
            f'<path d="M-33 16C-36 -18 -20 -30 0 -30C20 -30 36 -18 33 16Z" fill="{JAMIYAT}" {ST}/>'
            f'<path d="M-14 -24Q-20 -6 -19 12M0 -28V12M14 -24Q20 -6 19 12" fill="none" stroke="{OQ}" stroke-width="2.600" stroke-linecap="round" opacity=".55"/>'
            f'<rect x="-38" y="10" width="76" height="20" rx="9" fill="{OQ}" {ST}/>'
            f'<path d="M-24 14V26M-12 14V26M0 14V26M12 14V26M24 14V26" stroke="{KULRANG_OCH}" stroke-width="2.600" stroke-linecap="round"/>')


def _yulduz(r1, r2, n=9):
    """Tishli (jahldor) pufak chizigʻi."""
    return 'M' + 'L'.join(f'{(r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n):.1f} {-(r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n):.1f}' for i in range(2 * n)) + 'Z'


def _janjal():
    """Ikki tishli gap pufagi: jahl bilan aytishuv. Qiya chiziqning ikki yonida turadi."""
    chaqmoq = lambda c: f'<path d="M3 -13L-8 2H-1L-4 13L8 -3H1Z" fill="{c}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'
    return (f'<g transform="translate(16 -18)"><path d="{_yulduz(29, 20)}" fill="{QALB}" {ST}/>{chaqmoq(OQ)}</g>'
            f'<g transform="translate(-18 17) rotate(12)"><path d="{_yulduz(27, 19)}" fill="{QUYOSH}" {ST}/>{chaqmoq(OQ)}</g>')


def _boji():
    """Boʻji: shoxli, tishli soya. Koʻzlari qiya chiziqdan tepada, ogʻzi pastda: ikkalasi ham koʻrinadi."""
    return (f'<path d="M-25 -18L-31 -42L-12 -31M25 -18L31 -42L12 -31" fill="{JAMIYAT}" {ST}/>'
            f'<path d="M-32 34C-36 -14 -24 -34 0 -34C24 -34 36 -14 32 34L21 24L11 36L0 25L-11 36L-21 24Z" fill="{JAMIYAT}" {ST}/>'
            + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7.500" ry="8.500" fill="{OQ}"/><circle cx="{x - 1}" cy="{y + 2}" r="3.600" fill="{SIYOH}"/>' for x, y in ((2, -17), (20, -11)))
            + f'<path d="M-6 -31L6 -27M28 -21L17 -22" fill="none" stroke="{SIYOH}" stroke-width="3.200" stroke-linecap="round"/>'
            + f'<path d="M-25 2H-4L-7.500 10L-11 3.500L-14.500 10L-18 3.500L-21.500 10Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.800" stroke-linejoin="round"/>')


def _spirt():
    """Spirt shishasi (alanga belgisi: yonuvchi)."""
    return (f'<rect x="-22" y="-44" width="20" height="14" rx="4" fill="{AQL}" {ST}/>'
            f'<path d="M-21 -30H-3V-22C6 -18 8 -12 8 -4V30C8 36 5 38 0 38H-24C-29 38 -32 36 -32 30V-4C-32 -12 -30 -18 -21 -22Z" fill="{OQ}" {ST}/>'
            f'<path d="M-30 -2H6V30C6 35 4 36 0 36H-24C-28 36 -30 35 -30 30Z" fill="{SUV}" opacity=".55"/>'
            f'<rect x="-27" y="2" width="30" height="27" rx="5" fill="{OQ}"/>'
            f'<path d="M-12 5C-10 11 -4 13 -4 19.500C-4 24.500 -8 27 -12 27C-16 27 -20 24.500 -20 19.500C-20 15.500 -16.500 14 -16.500 10C-14 11 -12 9 -12 5Z" fill="{ANOR}"/>'
            f'<path d="M-12 17C-11 20 -8.500 21 -8.500 23.500C-8.500 26 -10 27 -12 27C-14 27 -15.500 26 -15.500 23.500C-15.500 21.500 -13 20 -12 17Z" fill="{QUYOSH}"/>')


def _choy():
    """Bugʻi chiqib turgan piyola choy."""
    return (narsa('piyola', 0, 8, 84)
            + f'<path d="M-12 -20C-18 -27 -7 -32 -13 -41M10 -20C4 -27 15 -32 9 -41" fill="none" stroke="{KULRANG}" stroke-width="4" stroke-linecap="round"/>')


def _gosht():
    """Likopcha: qiyma kotlet, baliq va pishgan tuxum (boʻlagi)."""
    return (f'<circle r="45" fill="{KULRANG_OCH}"/><circle r="36" fill="{OQ}"/>'
            f'<g transform="translate(-13 -14) rotate(-14)"><ellipse rx="17" ry="11.500" fill="#B97A58" {ST}/><path d="M-9 -3.500Q-3 -7 3 -5M-2 3.500Q4 5 9 1" fill="none" stroke="#8F5A3E" stroke-width="2.400" stroke-linecap="round"/></g>'
            f'<g transform="translate(6 17) rotate(-10)"><path d="M14 0L27 -9V9Z" fill="{AQL}" {ST}/><path d="M-22 0C-14 -13 6 -13 17 0C6 13 -14 13 -22 0Z" fill="{AQL}" {ST}/>'
            f'<circle cx="-13" cy="-2.500" r="2" fill="{SIYOH}"/><path d="M-6 -6Q-2 0 -6 6" fill="none" stroke="{OQ}" stroke-width="2.400" stroke-linecap="round"/></g>'
            f'<g transform="translate(20 -13) rotate(18)"><ellipse rx="11" ry="14" fill="{OQ}" {ST}/><circle cy="2" r="6.500" fill="{QUYOSH}"/></g>')


def _chotka():
    """Tish choʻtkasi, ustida guruch donasidek pasta."""
    return (f'<g transform="rotate(-24)"><path d="M-46 8C-46 3 -42 2 -38 2H4C8 2 9 -1 14 -1H38C43 -1 45 2 45 6.500C45 11 43 14 38 14H-38C-43 14 -46 12 -46 8Z" fill="{MUHIT}" {ST}/>'
            f'<path d="M12 -1V-17H40V-1Z" fill="{OQ}" {ST}/><path d="M19 -14V-4M26 -14V-4M33 -14V-4" stroke="{KULRANG_OCH}" stroke-width="2.400" stroke-linecap="round"/>'
            f'<ellipse cx="26" cy="-20" rx="6.500" ry="3.600" fill="{QALB}" {ST}/></g>')


def _kerak(narsa_, k, style):
    """Oq doira ichida kerakli narsa: yashil halqa, pastida belgilangan doiracha."""
    return (f'<g transform="translate(200 204)"><g {style}><circle r="54" fill="{OQ}"/><g transform="scale({k})">{narsa_}</g>'
            f'<circle r="54" fill="none" stroke="{MUHIT}" stroke-width="7"/><g transform="translate(40 -40)"><circle r="17" fill="{UYCHA}" stroke="{OQ}" stroke-width="4"/>'
            f'<path d="M-7 0.500L-2 5.500L7.500 -5" fill="none" stroke="{OQ}" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/></g></g></g>')


def _mumkin_emas(narsa, k, style):
    """Oq doira ichida narsa, ustida qizil halqa va qiya chiziq."""
    return (f'<g transform="translate(200 204)"><g {style}><circle r="54" fill="{OQ}"/><g transform="scale({k})">{narsa}</g>'
            f'<path d="M-38 -38L38 38" stroke="{OQ}" stroke-width="13" stroke-linecap="round"/><path d="M-38 -38L38 38" stroke="{ANOR}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle r="54" fill="none" stroke="{ANOR}" stroke-width="8"/></g></g>')


# ---------------- sahnalar ----------------

def kesilgan(narsa, k=.84, kiyim='kombinezon', rang=QALB):
    """Chaqaloq koʻrpachada chalqancha yotibdi (tepadan) va kulyapti; yonida kesib tashlangan narsa.
    Kompozitsiya tor: bosh kartada rasmga oʻng yarmi qoladi."""
    s = Sahna(5.2)
    bola = Chaqaloq(s, 88, 234, k=1.55, holat='tik', kiyim=kiyim)
    bola.qara(0, 0, {0: (0, 0), 30: (0, 0), 38: (3, 0), 62: (3, 0), 70: (0, 0), 100: (0, 0)}).kul(66, 98).qis(22, 58)
    bola.qol('ong', 'dam', {0: 'dam', 66: 'dam', 76: (30, -74), 86: 'dam', 100: 'dam'})
    belgi = _chayqal(s)
    return s.svg(gilam(104, 146, 192, 250, rang), bola.chiz(), _mumkin_emas(narsa, k, belgi))


def _chayqal(s):
    """Belgi ikki marta chayqaladi."""
    return s.harakat(T('none'), {0: T('none'), 30: T('none'), 36: T('rotate(-7deg)'), 42: T('rotate(7deg)'), 48: T('rotate(-4deg)'), 54: T('none'), 100: T('none')})


def boji():
    """Kichkintoy xotirjam turibdi, yonida kesib tashlangan boʻji."""
    s = Sahna(5.2)
    bola = Kichkintoy(s, 88, YER, k=1.78).qara(0, 0, {0: (0, 0), 30: (0, 0), 38: (3.5, 1), 62: (3.5, 1), 70: (0, 0), 100: (0, 0)}).kul(66, 98).qis(22, 58)
    return s.svg(soya(88, 46), bola.chiz(), _mumkin_emas(_boji(), 1, _chayqal(s)))


def gosht():
    """Bola baland stulda, ogʻzini ochib ovqat kutyapti; yonida goʻsht, baliq va tuxum."""
    s = Sahna(5.2)
    orqa, old = baland_stul(88, YER, 1.3)
    bola = Chaqaloq(s, 88, YER - 92 * 1.3, k=1.02).qara(2, 1, {0: (0, 1), 24: (0, 1), 32: (4, 2), 60: (4, 2), 70: (2, 1), 92: (2, 1), 100: (0, 1)})
    bola.ogiz((34, 58), kalit=False).kul(64, 96).qis(18)
    bola.qol('ong', 'dam', {0: 'dam', 34: 'dam', 44: (30, -56), 54: (28, -50), 62: 'dam', 100: 'dam'})
    return s.svg(orqa, bola.chiz(), old, _kerak(_gosht(), 1, _chayqal(s)))


def suttishi():
    """Bola oʻtiribdi, kulganda birinchi tishlari koʻrinadi; yonida choʻtka, ustida guruch donasidek pasta."""
    s = Sahna(5.2)
    bola = Chaqaloq(s, 88, YER - 2, k=1.72).qara(0, 0, {0: (0, 0), 30: (0, 0), 38: (3, 0), 58: (3, 0), 66: (0, 0), 100: (0, 0)}).qis(18, 60)
    bola.qatlam('ogiz_ochiq')
    return s.svg(soya(88, 62), bola.chiz(), _kerak(_chotka(), 1, _chayqal(s)))


def emizish():
    """Olti oydan katta bola ona bagʻrida xotirjam yotibdi, ona unga qarab jilmayadi."""
    s = Sahna(6)
    ona, bola = quchoq(s, x=165, k=1.4, yorgak=False)
    ona.egil(0, {0: 0, 25: -1.5, 50: 0, 75: 1.5, 100: 0}).qis(30).kul(46, 96)
    bola.qatlam('koz_yumuq', (34, 88)).qis(14)
    return s.svg(quchoq_chiz(ona, bola), yurak(256, 110, 1.4, s.suz(50, 96, dx=6, dy=-20)))


def begona():
    """Ona bolani koʻtarib turibdi, buvi uzoqroqda shoshilmay kutyapti: bola avval hadiksiraydi, keyin jilmayadi."""
    s = Sahna(6.4)
    ona, bola = qolda_tik(s, 120, k=1.35)
    ona.qara(-2, 3, {0: (1, 1), 20: (1, 1), 28: (-2, 3), 100: (-2, 3)}).kul(60, 98).qis(44)
    bola.qara(3, 0).qatlam('qosh_xafa', (4, 46)).qatlam('ogiz_xafa', (4, 46)).kul(62, 98, kalit=False).qis(52)
    buvi = Buvi(s, 268, k=1.2, holat='tik').qara(-3, 1).kul(56, 98).qis(20)
    buvi.qol('ch', (-10, -62)).qol('ong', (6, -60))
    return s.svg(soya(268, 48), buvi.chiz(), qolda_tik_chiz(ona, bola), yurak(206, 40, 1.2, s.suz(62, 98, dx=6, dy=-16)))


def majburlash():
    """Bola yuzini oʻgirdi: ona qoshiqni majburlamay likopchaga qaytaradi va jilmayadi."""
    s = Sahna(6.4)
    x, k, ox = 96, 1.16, 236
    orqa, old = baland_stul(x, YER, k)
    bola = Chaqaloq(s, x, YER - 92 * k, k=.86)
    bola.qara(-4, 1, {0: (2, 1), 10: (2, 1), 20: (-4.5, 1), 46: (-4.5, 1), 58: (1, 1), 94: (1, 1), 100: (2, 1)})
    bola.qatlam('qosh_xafa', (16, 48)).kul(62, 96, kalit=False).qis(54)
    bola.qol('ong', (24, -40), {0: 'dam', 12: 'dam', 22: (27, -44), 42: (27, -44), 54: 'dam', 100: 'dam'})
    ona = Ona(s, ox, k=1.25).qara(-4, 2).kul(56, 98).qis(36)
    yaqin, kosa = (x + 50, YER - 150 * k), (x + 62, YER - 118 * k)
    ona.egil(-5)
    f = ona.mahalliy
    ona.qol('ch', f(*kosa), {0: f(*kosa), 10: f(*yaqin), 24: f(*yaqin), 40: f(*kosa), 100: f(*kosa)})
    qoshiq = (f'<g transform="rotate(-12)"><path d="M2 0H-20" stroke="{SIYOH}" stroke-width="7" stroke-linecap="round"/><path d="M2 0H-20" stroke="{AQL}" stroke-width="4.500" stroke-linecap="round"/>'
              f'<ellipse cx="-25" cy="0" rx="8" ry="5.500" fill="{AQL}" {ST}/><ellipse cx="-25" cy="-1.500" rx="5" ry="3" fill="{QUYOSH_OCH}"/></g>')
    kosacha = (f'<g transform="translate({x + 20} {YER - 118 * k + 1:.1f})"><ellipse cy="-13" rx="17" ry="4.500" fill="{QUYOSH_OCH}" {ST}/><path d="M-17 -13C-16 -3 -9 0 0 0C9 0 16 -3 17 -13Q0 -7 -17 -13Z" fill="{QALB}" {ST}/></g>')
    return s.svg(soya(ox, 68), ona.chiz(qolsiz=('ch',)), orqa, bola.chiz(), old, kosacha, ona.kaftda('ch', qoshiq), ona.qol_svg('ch'),
                 yurak(ox + 42, 76, 1.3, s.suz(56, 96, dx=5, dy=-20)))


def korsatish():
    """Bola toʻpga qoʻl choʻzadi; ona «toʻp» deb aytadi (pufakda toʻp) va uzatadi."""
    s = Sahna(6.4)
    bx, ox = 92, 236
    bola = Chaqaloq(s, bx, YER, k=1.3).qara(3, 0).kul(60, 97, kalit=False).qis(18, 52)
    yet, ol = (47, -56), (40, -36)
    bola.qol('ong', yet, {0: 'dam', 8: yet, 16: (44, -50), 24: yet, 46: yet, 56: ol, 92: ol, 100: 'dam'})
    bola.ogiz((8, 24), kalit=False)
    ona = Ona(s, ox, k=1.25).qara(-3.5, 3).kul(62, 97, kalit=False).qis(14, 48)
    f = ona.mahalliy
    tizza, uzat = (196, 232), (158, 206)
    ona.qol('ch', f(*tizza), {0: f(*tizza), 40: f(*tizza), 56: f(*uzat), 66: f(*uzat), 78: f(*tizza), 100: f(*tizza)})
    ona.gapir(22, 50, qadam=7)
    onada = (tizza[0] - 15, tizza[1] - 14)
    olingan = (bx + 45 * 1.3, YER - 36 * 1.3 - 12)
    toy = f'<g {s.yur(onada, {0: onada, 40: onada, 56: olingan, 94: olingan, 100: onada})}>{top(0, 0, 15)}</g>'
    aytdi = pufak(168, 46, 62, 50, dum=(28, 40), ich=top(0, 0, 15), style=s.mayin((20, 74)))
    return s.svg(soya(ox, 68), soya(bx, 48), ona.chiz(qolsiz=('ch',)), bola.chiz(), toy, ona.qol_svg('ch'), aytdi)


def ota():
    """Ota chaqaloqni ikki qoʻllab koʻtarib turibdi, unga qarab gapiryapti; yurakcha."""
    s = Sahna(5.6)
    o = Ota(s, 165, 372, k=1.72).qara(-2.5, 4).bosh(-7)
    o.gapir(6, 52, qadam=7).kul(56, 98).qis(54)
    b = Yorgak(s, 8, -60, k=.68, burilish=-62, tashqi_k=1.72).qara(1.5, -1.5)
    b.kul(40, 98).qis(20)
    o.qol('ch', (-14, -66)).qol('ong', (14, -58))
    o.orqa_qol = ('ch',)
    return s.svg(o.chiz(quchoq=b.chiz(), orqa_qol=o.orqa_qol), gap(o, -1, k=1.0, style=s.mayin((8, 52))),
                 yurak(256, 74, 1.5, s.suz(56, 98, dx=8, dy=-22)))


def yigi():
    """Ona yigʻlagan chaqaloqni darrov bagʻriga olgan: tebratadi, bola tinchlanib jilmayadi."""
    s = Sahna(6)
    ona, bola = quchoq(s, x=165, k=1.4)
    ona.egil(0, {0: 0, 12: -3, 26: 3, 40: -3, 54: 2, 70: -1.5, 86: 1.5, 100: 0}).qis(36, 80).kul(58, 98)
    bola.qatlam('qosh_xafa', (0, 42)).qatlam('ogiz_xafa', (0, 42)).kul(56, 98, kalit=False).qis(48)
    tomchi = lambda x, y, a, b: (f'<g transform="translate({x} {y})"><g {s.suz(a, b, dx=-2, dy=18)}>'
                                 f'<path d="M0 -7C5 -1 5 5 0 5C-5 5 -5 -1 0 -7Z" fill="{SUV}" stroke="{SIYOH}" stroke-width="1.600"/></g></g>')
    x, y = ichki(ona, bola)
    return s.svg(quchoq_chiz(ona, bola), tomchi(x - 9, y + 15, 2, 22), tomchi(x - 9, y + 15, 20, 40), yurak(256, 110, 1.4, s.suz(56, 98, dx=6, dy=-20, kalit=False)))


# nom: (sahna, koʻrinadigan joy). Ota boshi va ona turmagi rasm chetidan chiqadi, shuning uchun joyi balandroq
RASMLAR = {
    'suv': (lambda: kesilgan(_suv(), .92, rang=MUHIT_FON), '2 14 272 264'),
    'asal': (lambda: kesilgan(_asal()), '2 14 272 264'),
    'surma': (lambda: kesilgan(_surma(), 1, rang=QUYOSH_OCH), '2 14 272 264'),
    'tanga': (lambda: kesilgan(_tanga(), 1, 'taglik', AQL_FON), '2 14 272 264'),
    'qalpoq': (lambda: kesilgan(_qalpoq(), .92, rang=JAMIYAT_FON), '2 14 272 264'),
    'janjal': (lambda: kesilgan(_janjal(), 1, rang=JAMIYAT_FON), '2 14 272 264'),
    'spirt': (lambda: kesilgan(_spirt(), 1, 'taglik', TANA_FON), '2 14 272 264'),
    'choy': (lambda: kesilgan(_choy(), 1, rang=QALB_FON), '2 14 272 264'),
    'boji': (boji, '2 14 272 264'),
    'gosht': (gosht, '2 14 272 264'),
    'suttishi': (suttishi, '2 14 272 264'),
    'emizish': (emizish, '52 -32 236 306'),
    'begona': (begona, '40 -86 288 362'),
    'korsatish': (korsatish, '30 -8 300 284'),
    'majburlash': (majburlash, '30 -8 300 284'),
    'ota': (ota, '50 -64 236 324'),
    'yigi': (yigi, '52 -32 236 306'),
}


def bilib_svg(nom):
    asos.FON_TURI = 'yoq'
    sahna, joy = RASMLAR[nom]
    return yumshat(sahna()).replace('viewBox="0 0 330 290"', f'viewBox="{joy}"', 1)
