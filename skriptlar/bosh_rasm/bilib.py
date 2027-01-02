"""«Bilib qoʻying» jumlalarining katta rasmlari (fonsiz): oʻyin qadamlarida mos rasm boʻlmaganlari.

suv, asal, surma, tanga, qalpoq: bola yonida kesib tashlangan narsa («mumkin emas» belgisi, faqat rang emas, shakl ham).
ota: ota chaqaloqni koʻtarib gapiryapti. yigi: yigʻlagan chaqaloq ona bagʻrida tinchlanadi.
"""
from ..oyin_rasm import asos
from ..oyin_rasm.asos import ANOR, AQL_FON, JAMIYAT, JAMIYAT_FON, KONTUR, KULRANG, KULRANG_OCH, MUHIT_FON, OQ, QALB, QUYOSH, QUYOSH_OCH, SIYOH, T, Sahna, yurak
from ..oyin_rasm.joylashuv import gap, ichki, quchoq, quchoq_chiz
from ..oyin_rasm.narsalar import gilam
from ..oyin_rasm.odamlar import Chaqaloq, Ota, Yorgak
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
    belgi = s.harakat(T('none'), {0: T('none'), 30: T('none'), 36: T('rotate(-7deg)'), 42: T('rotate(7deg)'), 48: T('rotate(-4deg)'), 54: T('none'), 100: T('none')})
    return s.svg(gilam(104, 146, 192, 250, rang), bola.chiz(), _mumkin_emas(narsa, k, belgi))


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
    'ota': (ota, '50 -64 236 324'),
    'yigi': (yigi, '52 -32 236 306'),
}


def bilib_svg(nom):
    asos.FON_TURI = 'yoq'
    sahna, joy = RASMLAR[nom]
    return yumshat(sahna()).replace('viewBox="0 0 330 290"', f'viewBox="{joy}"', 1)
