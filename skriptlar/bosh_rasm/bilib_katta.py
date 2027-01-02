"""«Bilib qoʻying» katta rasmlari: 2–6 yoshga oid jumlalar (fonsiz). Bola bu yerda tik turadigan yoki karavotda yotgan.

qorongi: ona qorongʻidan qoʻrqqan bolani bagʻriga olgan, yonida oy va tungi chiroq. birga: ona va bola qoʻl ushlashib turibdi.
vahima: bola uyqusida bezovta, ona tegmay, yonida xotirjam oʻtiribdi. uyquvaqti: bola uxlayapti, yonida soat (yashil halqa va ptichka).
ogil: yigʻlagan oʻgʻil bolaning yelkasiga ota qoʻlini qoʻygan. kichrayish: chaqaloq onada, katta bola ham onaning quchogʻida.
salom: bola buvisiga qoʻl silkitib salom beryapti. barmoq: bola barmoqlari bilan uch va ikkini qoʻshyapti.
antibiotik, konfet: kesib tashlangan dori va mukofotga berilgan konfet. kreslo: bola kamari taqilgan avtokresloda (ptichka).
chokish: bola hovuzcha yonida, ona uni qoʻlidan ushlab turibdi. tishozi: ona bolaning tishini yuvyapti. nega: bola «nega?» deb soʻraydi, ona kitobdan javob qidiradi.
"""
from ..oyin_rasm.asos import (ANOR, AQL, JAMIYAT, KUBIK, KULRANG_OCH, MUHIT, OQ, PUSHTI, QALB, QUYOSH, QUYOSH_OCH,
                              SIYOH, TANA, UYCHA, YER, Sahna, bezovta, soya, uchqun, uyqu, yurak)
from ..oyin_rasm.joylashuv import quchoq, quchoq_chiz
from ..oyin_rasm.narsalar import narsa, pufak
from ..oyin_rasm.odamlar import Buvi, Chaqaloq, Kichkintoy, Ogil, Ona, Ota
from ..oyin_rasm.oyinlar.y12_24 import _sorov_belgi
from ..oyin_rasm.oyinlar.y24_36 import _gap, _plyus
from ..oyin_rasm.oyinlar.y36_48 import _barmoqlar
from ..oyin_rasm.shakl import kalta_soch
from .bilib import ST, SUV, _chayqal, _kerak, _mumkin_emas

TUN = '#5B6BB5'


# ---------------- narsalar ----------------

def _dori():
    """Kapsula va ikki tabletka: qiya chiziqning ikki yonida, ustidan chiziq oʻtsa ham taniladi."""
    return (f'<g transform="translate(17 -17) rotate(45)"><rect x="-29" y="-13" width="58" height="26" rx="13" fill="{QUYOSH}" {ST}/>'
            f'<path d="M0 -13H16A13 13 0 0 1 16 13H0Z" fill="{QALB}" {ST}/><path d="M-18 -5H-6M6 -5H17" stroke="{OQ}" stroke-width="4" stroke-linecap="round" opacity=".8"/></g>'
            f'<g transform="translate(-25 5)"><circle r="12.500" fill="{AQL}" {ST}/><path d="M-7 3L7 -3" stroke="{OQ}" stroke-width="3" stroke-linecap="round"/></g>'
            f'<g transform="translate(-4 29)"><circle r="12.500" fill="{AQL}" {ST}/><path d="M-7 -3L7 3" stroke="{OQ}" stroke-width="3" stroke-linecap="round"/></g>')


def _konfet():
    """Oʻralgan konfet: dumlari qiya chiziqqa koʻndalang."""
    return (f'<g transform="rotate(-45)"><path d="M-20 0L-44 -18C-39 -6 -39 6 -44 18ZM20 0L44 -18C39 -6 39 6 44 18Z" fill="{QUYOSH}" {ST}/>'
            f'<circle r="26" fill="{PUSHTI}" {ST}/><path d="M-11 -18C-17 -7 -17 7 -11 18M11 -18C17 -7 17 7 11 18" fill="none" stroke="{OQ}" stroke-width="5" stroke-linecap="round"/></g>')


def _oy(x, y, r=40):
    """Tungi osmon boʻlagi: doira ichida oy va yulduzlar."""
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="{TUN}"/><path d="M7 -21A21 21 0 1 0 20 12A17 17 0 1 1 7 -21Z" fill="{QUYOSH_OCH}"/></g>'
            + uchqun(x + r * .5, y - r * .32, .7) + uchqun(x - r * .62, y - r * .38, .5) + uchqun(x + r * .28, y + r * .08, .45))


def _tunchiroq(x, y=YER):
    """Kichik tungi chiroq: atrofida mayin yorugʻlik."""
    return (f'<circle cx="{x}" cy="{y - 46}" r="44" fill="{QUYOSH_OCH}" opacity=".85"/>'
            f'<path d="M{x} {y - 30}V{y - 4}" stroke="{SIYOH}" stroke-width="8" stroke-linecap="round"/><path d="M{x} {y - 30}V{y - 4}" stroke="{TANA}" stroke-width="5" stroke-linecap="round"/>'
            f'<ellipse cx="{x}" cy="{y - 3}" rx="16" ry="5" fill="{TANA}" {ST}/>'
            f'<path d="M{x - 24} {y - 30}L{x - 13} {y - 64}H{x + 13}L{x + 24} {y - 30}Z" fill="{QUYOSH}" {ST}/>')


def _karavot(s, x, k=1.42, rang=AQL, eni=150, tepa=12, past=272):
    """Tepadan koʻringan karavot: (bola, ost, ust). Bola yostiqda, adyol koʻkragigacha yopilgan."""
    bola = Kichkintoy(s, x, tepa + 62 + 92 * k, k=k)
    x0 = x - eni / 2
    yostiq = f'<rect x="{x - 53}" y="{tepa + 18}" width="106" height="82" rx="26" fill="{OQ}" {ST}/>'
    ost = (f'<rect x="{x0}" y="{tepa}" width="{eni}" height="{past - tepa}" rx="26" fill="{TANA}" {ST}/>'
           f'<rect x="{x0 + 11}" y="{tepa + 11}" width="{eni - 22}" height="{past - tepa - 22}" rx="18" fill="{OQ}"/>{yostiq}')
    y = tepa + 62 + 30 * k
    nafas = s.tirik({0: 'transform:none', 50: 'transform:scale(1.012,1.016)', 100: 'transform:none'}, 3.2, nuqta=(x, past))
    a, b = x0 + 5, x0 + eni - 5
    ust = (f'<g {nafas}><path d="M{a} {y + 12}Q{x} {y - 6} {b} {y + 12}V{past - 24}Q{b} {past - 6} {b - 18} {past - 6}H{a + 18}Q{a} {past - 6} {a} {past - 24}Z" fill="{rang}" {ST}/>'
           f'<path d="M{a} {y + 12}Q{x} {y - 6} {b} {y + 12}V{y + 32}Q{x} {y + 14} {a} {y + 32}Z" fill="{OQ}" {ST}/>'
           + ''.join(yurak(x + dx, y + dy, .9, rang=OQ) for dx, dy in ((-36, 58), (4, 74), (40, 54))) + '</g>')
    return bola, ost, ust


class _FaqatOgil(Kichkintoy):
    """Jumla aynan oʻgʻil bola haqida: sochi koʻrinish bilan qizga almashmaydi."""

    def _sochlar(self):
        return '', kalta_soch(self.s, self.BOSH[1])


def _tomchi(s, x, y, a, b):
    return (f'<g transform="translate({x:.1f} {y:.1f})"><g {s.suz(a, b, dx=0, dy=20)}><path d="M0 -8C6 -1 6 6 0 6C-6 6 -6 -1 0 -8Z" fill="{SUV}" stroke="{SIYOH}" stroke-width="1.600"/></g></g>')


# ---------------- sahnalar ----------------

def _yonida(narsa_, k):
    """Bola chapda turibdi va belgiga qaraydi, yonida kesib tashlangan narsa."""
    s = Sahna(5.2)
    bola = Kichkintoy(s, 88, YER, k=1.78).qara(0, 0, {0: (0, 0), 30: (0, 0), 38: (3.5, 1), 62: (3.5, 1), 70: (0, 0), 100: (0, 0)}).kul(66, 98).qis(22, 58)
    return s.svg(soya(88, 46), bola.chiz(), _mumkin_emas(narsa_, k, _chayqal(s)))


def qorongi():
    """Bola qorongʻidan choʻchigan, ona uni bagʻriga olib gapiradi: bola tinchlanadi. Yonida oy va tungi chiroq."""
    s = Sahna(6.4)
    ona = Ona(s, 146, k=1.36).qara(3, 5).kul(54, 98).gapir(14, 46, qadam=7).qis(8)
    ona.bosh(6)
    bola = Kichkintoy(s, 18, 0, k=.86, tashqi_k=1.36).qara(-1, 1, {0: (3, -1), 16: (3, -1), 26: (-1, 1), 100: (-1, 1)})
    bola.qatlam('qosh_xafa', (0, 44)).qatlam('ogiz_xafa', (0, 44)).kul(56, 98, kalit=False).qis(34)
    ona.qol('ch', (2, -44)).qol('ong', (30, -40))
    return s.svg(_oy(264, 42), _tunchiroq(272), soya(146, 76), ona.chiz(quchoq=bola.chiz()), yurak(66, 84, 1.3, s.suz(56, 96, dx=-6, dy=-20)))


def birga():
    """Ona va bola qoʻl ushlashib turibdi: ona gapiryapti, bola unga qarab kulyapti."""
    s = Sahna(5.6)
    ona = Ona(s, 112, k=1.22, holat='tik').qara(4, 4).gapir(6, 48, qadam=7).kul(54, 98).qis(50)
    bola = Kichkintoy(s, 226, k=1.3).qara(-4, -2).kul(44, 97).qis(18)
    a, b = (176, 172), (180, 166)
    yol = {0: a, 25: b, 50: a, 75: b, 100: a}
    ona.qol('ong', a, yol, sahnada=True)
    bola.qol('ch', a, yol, sahnada=True)
    return s.svg(soya(112, 48), soya(226, 36), ona.chiz(), bola.chiz(), yurak(190, 62, 1.4, s.suz(50, 96, dx=6, dy=-20)))


def vahima():
    """Bola uyqusida bezovta (koʻzi yumuq, ogʻzi ochiq), keyin tinchlanadi. Ona tegmaydi: yonida xotirjam oʻtiradi."""
    s = Sahna(6.4)
    bola, ost, ust = _karavot(s, 92)
    bola.uxla().qatlam('qosh_xafa', (0, 52)).qatlam('ogiz_ochiq', (4, 20), (26, 44))
    bola.bosh(0, {0: 0, 6: -6, 14: 6, 24: -6, 34: 6, 44: -3, 54: 0, 100: 0})
    ona = Ona(s, 246, k=1.16).qara(-4, 3).qis(20, 48).kul(66, 98)
    belgi = bezovta(140, 50, 1.5, s.mayin((2, 50))) + bezovta(44, 50, 1.5, s.mayin((2, 50)), yon=-1)
    return s.svg(_oy(226, 4, 30), ost, bola.chiz(), ust, soya(246, 62), ona.chiz(), belgi, uyqu(146, 46, 1.3, s.mayin((58, 98), kalit=False)))


def uyquvaqti():
    """Bola karavotda tinch uxlayapti, yonida soat: har kuni bir vaqtda."""
    s = Sahna(5.2)
    bola, ost, ust = _karavot(s, 92, rang=JAMIYAT, past=266)
    bola.uxla()
    return s.svg(ost, bola.chiz(), ust, uyqu(156, 34, 1.5, s.mayin((8, 96))), uyqu(176, 12, 1.05, s.mayin((22, 96))), _kerak(narsa('soat', 0, 0, 90), 1, _chayqal(s)))


def ogil():
    """Oʻgʻil bola yigʻlayapti, ota engashib yelkasiga qoʻlini qoʻygan va gapiryapti: bola yengil tortadi."""
    s = Sahna(6.4)
    ota = Ota(s, 226, k=1.24).qara(-4, 5).bosh(-7).gapir(10, 46, qadam=7).kul(60, 98).qis(54)
    bola = _FaqatOgil(s, 110, k=1.42).qara(2, 1).qis(20, 78)
    bola.qatlam('qosh_xafa', (0, 50)).qatlam('ogiz_xafa', (0, 50)).kul(62, 98, kalit=False)
    yelka = bola.sahnaga(*bola.yelka('ong'))
    ota.qol('ch', (yelka[0] + 2, yelka[1] - 1), sahnada=True)
    kch, kong = bola.yuz_sahnada('koz_ch'), bola.yuz_sahnada('koz_ong')
    return s.svg(soya(226, 50), soya(110, 40), ota.chiz(qolsiz=('ch',)), bola.chiz(), ota.qol_svg('ch'),
                 _tomchi(s, kch[0] - 3, kch[1] + 15, 2, 24), _tomchi(s, kong[0] + 3, kong[1] + 15, 12, 34), _tomchi(s, kch[0] - 3, kch[1] + 15, 24, 46),
                 yurak(156, 52, 1.4, s.suz(58, 98, dx=-4, dy=-20, kalit=False)))


def kichrayish():
    """Chaqaloq onaning bir qoʻlida, ikkinchi qoʻli bilan katta bolani bagʻriga tortgan: unga ham vaqt bor."""
    s = Sahna(6)
    ona, chaqaloq = quchoq(s, x=126, k=1.3, bir_qol=True)
    ona.qara(3.5, 2).bosh(5).kul(50, 98).gapir(8, 40, qadam=7).qis(46)
    chaqaloq.uxla()
    bola = Kichkintoy(s, 228, k=1.3).qara(-4, -1).qis(28).kul(44, 97)
    bola.bosh(-6)
    yelka = bola.sahnaga(*bola.yelka('ch'))
    ona.qol('ong', (yelka[0] + 4, yelka[1] + 8), sahnada=True)
    return s.svg(soya(228, 36), quchoq_chiz(ona, chaqaloq, qolsiz=('ong',)), bola.chiz(), ona.qol_svg('ong'), yurak(190, 52, 1.5, s.suz(46, 96, dx=4, dy=-20)))


def salom():
    """Bola quchoqlashmay, qoʻl silkitib salom beradi; buvi ham xursand, qoʻlini koʻksiga qoʻygan."""
    s = Sahna(6)
    bola = Kichkintoy(s, 96, k=1.5).qara(3.5, -1).kul(38, 97).gapir(8, 34, qadam=7).qis(4)
    a, b = (31, -92), (38, -88)
    bola.qol('ong', a, {0: 'dam', 6: 'dam', 14: a, 20: b, 26: a, 32: b, 38: a, 44: b, 50: a, 64: a, 72: 'dam', 100: 'dam'})
    buvi = Buvi(s, 232, k=1.18, holat='tik').qara(-3, 3).kul(30, 98).qis(16)
    buvi.qol('ong', (-4, -78), {0: 'dam', 26: 'dam', 36: (-4, -78), 90: (-4, -78), 100: 'dam'})
    return s.svg(soya(232, 46), buvi.chiz(), soya(96, 40), bola.chiz(), yurak(166, 54, 1.4, s.suz(40, 92, dx=4, dy=-20)))


def barmoq():
    """Bola ikki qoʻlida uch va ikki barmogʻini koʻtargan; pufakda shu ikkisi qoʻshilyapti."""
    s = Sahna(6)
    bola = Ogil(s, 122, k=1.52).qara(0, -1, {0: (0, 1), 12: (0, 1), 20: (-4, 2), 36: (-4, 2), 44: (4, 2), 60: (4, 2), 68: (0, -1), 100: (0, 1)})
    bola.gapir(20, 62, qadam=8).kul(66, 97).qis(16)
    for yon, z, son in (('ch', -1, 3), ('ong', 1, 2)):
        p = (z * 33, -98)
        bola.qol(yon, p, {0: 'dam', 6: 'dam', 16: p, 92: p, 100: 'dam'})
        bola_barmoq = bola.kaftda(yon, f'<g {s.korin((14, 93))}>{_barmoqlar(son, bola.k * .95, kaft=False)}</g>', siljish=(0, -4))
        setattr(bola, f'b_{yon}', bola_barmoq)
    fikr = pufak(240, 34, 126, 62, dum=(-42, 52), ich=f'<g transform="translate(0 8)">{_gap(_barmoqlar(3, 1.5), _plyus(1.1), _barmoqlar(2, 1.5), oraliq=36)}</g>', style=s.mayin((26, 96)))
    return s.svg(soya(122, 42), bola.chiz(), bola.b_ch, bola.b_ong, fikr)


def kreslo():
    """Bola avtokresloda oʻtiribdi: kamarlari yelkasidan oʻtib, oʻrtada toʻqaga ulangan. Burchakda ptichka."""
    s = Sahna(5.2)
    x, k = 150, 1.62
    bola = Chaqaloq(s, x, YER - 24, k=k, soch='kalta').qara(0, 0, {0: (0, 0), 24: (0, 0), 32: (4, 0), 46: (4, 0), 56: (-4, 0), 68: (-4, 0), 76: (0, 0), 100: (0, 0)}).kul(74, 98).qis(18, 50)
    f = lambda px, py: f'{x + px * k:.1f} {YER - 24 + py * k:.1f}'
    tasma = lambda d: (f'<path d="{d}" fill="none" stroke="{SIYOH}" stroke-width="12" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{KUBIK}" stroke-width="9" stroke-linecap="round"/>')
    orqa = (f'<path d="M{x - 62} 34C{x - 50} 14 {x + 50} 14 {x + 62} 34L{x + 74} 150L{x + 84} 232C{x + 84} 256 {x + 70} 264 {x + 50} 264H{x - 50}C{x - 70} 264 {x - 84} 256 {x - 84} 232L{x - 74} 150Z" fill="{JAMIYAT}" {ST}/>'
            f'<path d="M{x - 50} 46C{x - 40} 30 {x + 40} 30 {x + 50} 46L{x + 60} 150L{x + 64} 222H{x - 64}L{x - 60} 150Z" fill="{OQ}" {ST}/>'
            f'<path d="M{x - 74} 60C{x - 88} 64 {x - 88} 132 {x - 76} 140L{x - 62} 134L{x - 60} 66ZM{x + 74} 60C{x + 88} 64 {x + 88} 132 {x + 76} 140L{x + 62} 134L{x + 60} 66Z" fill="{JAMIYAT}" {ST}/>')
    kamar = (tasma(f'M{f(-12, -48)}L{f(-4, -22)}') + tasma(f'M{f(12, -48)}L{f(4, -22)}') + tasma(f'M{f(0, -18)}V{YER - 24 - 5 * k:.1f}')
             + f'<rect x="{x - 13}" y="{YER - 24 - 27 * k:.1f}" width="26" height="20" rx="6" fill="{ANOR}" {ST}/><rect x="{x - 5}" y="{YER - 24 - 23.5 * k:.1f}" width="10" height="8" rx="2.500" fill="{OQ}" opacity=".85"/>')
    yon = ''.join(f'<path d="M{x + z * 90} 196C{x + z * 92} 182 {x + z * 70} 180 {x + z * 68} 194L{x + z * 64} 246C{x + z * 64} 262 {x + z * 88} 262 {x + z * 89} 246Z" fill="{JAMIYAT}" {ST}/>' for z in (-1, 1))
    ptichka = (f'<g transform="translate({x + 84} 44)"><g {_chayqal(s)}><circle r="25" fill="{UYCHA}" stroke="{OQ}" stroke-width="5"/>'
               f'<path d="M-10 1L-3 8L11 -7" fill="none" stroke="{OQ}" stroke-width="6.500" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    bola.qol('ch', (-31, -12)).qol('ong', (31, -12))
    return s.svg(soya(x, 84), orqa, bola.chiz(qolsiz=('ch', 'ong')), kamar, yon, bola.qol_svg('ch'), bola.qol_svg('ong'), ptichka)


def chokish():
    """Bola hovuzcha yonida oʻrdakchaga qarayapti, ona uni qoʻlidan ushlab turibdi: qoʻl yetadigan joyda."""
    s = Sahna(6)
    ona = Ona(s, 236, k=1.22).qara(-4, 3).kul(56, 98).qis(20, 50)
    bola = Kichkintoy(s, 136, YER - 20, k=1.28).qara(-4, 4, {0: (-4, 4), 52: (-4, 4), 62: (4, 0), 92: (4, 0), 100: (-4, 4)}).kul(20, 50).qis(56)
    ushla = (180, 196)
    ona.qol('ch', ushla, sahnada=True)
    bola.qol('ong', ushla, sahnada=True)
    bola.qol('ch', (-32, -46), {0: 'dam', 12: 'dam', 22: (-32, -46), 46: (-32, -46), 56: 'dam', 100: 'dam'})
    suz = s.harakat('transform:none', {0: 'transform:none', 25: 'transform:translate(6px,-2px) rotate(4deg)', 50: 'transform:none', 75: 'transform:translate(-5px,-2px) rotate(-4deg)', 100: 'transform:none'})
    tolqin = s.sur((0, 0), {0: (0, 0), 50: (7, 0), 100: (0, 0)})
    hovuz = (f'<ellipse cx="74" cy="244" rx="70" ry="24" fill="{PUSHTI}" {ST}/><ellipse cx="74" cy="240" rx="57" ry="16" fill="{SUV}" {ST}/>'
             f'<g {tolqin}><path d="M34 243q6 -5 12 0t12 0M88 248q6 -5 12 0t12 0" fill="none" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity=".9"/></g>')
    ordak = (f'<g transform="translate(70 238)"><g {suz}><path d="M-15 -14Q-18 1 1 1Q21 1 23 -18Q14 -14 10 -16Q2 -20 -6 -16Z" fill="{QUYOSH}" {ST}/><circle cx="-11" cy="-24" r="9.500" fill="{QUYOSH}" {ST}/>'
             f'<path d="M-19 -25L-29 -22L-19 -19Z" fill="{ANOR}" {ST}/><circle cx="-13" cy="-26" r="1.900" fill="{SIYOH}"/></g></g>')
    return s.svg(soya(236, 66), soya(136, 34, y=YER - 20), ona.chiz(qolsiz=('ch',)), bola.chiz(), ona.qol_svg('ch'), hovuz, ordak)


def tishozi():
    """Bola ogʻzini ochgan, ona choʻtkani oldinga-orqaga yurgizib, tishini yuvyapti."""
    s = Sahna(5.6)
    bola = Kichkintoy(s, 104, k=1.5).qara(3, -1).qis(30, 86)
    bola.qatlam('ogiz_ochiq', (0, 66)).kul(70, 98, kalit=False)
    ona = Ona(s, 240, k=1.24).qara(-4, 3).kul(72, 98).qis(24, 58)
    ona.egil(-5)
    og = bola.yuz_sahnada('ogiz')
    a, b, dam = (og[0] + 46, og[1] + 6), (og[0] + 38, og[1] + 5), (og[0] + 62, og[1] + 32)
    yol = {0: a}
    for i in range(11):
        yol[4 + i * 5.4] = b if i % 2 else a
    yol.update({66: a, 74: dam, 92: dam, 100: a})
    ona.qol('ch', a, yol, sahnada=True)
    chotka = (f'<g transform="rotate(8)"><path d="M10 -4H-22C-25 -4 -26 -6.500 -30 -6.500H-42C-46 -6.500 -46 2.500 -42 2.500H10C14 2.500 14 -4 10 -4Z" fill="{MUHIT}" {ST}/>'
              f'<path d="M-43 -6.500V-15H-28V-6.500Z" fill="{OQ}" {ST}/><path d="M-38 -13V-8M-33 -13V-8" stroke="{KULRANG_OCH}" stroke-width="1.800" stroke-linecap="round"/></g>')
    return s.svg(soya(240, 66), soya(104, 40), ona.chiz(qolsiz=('ch',)), bola.chiz(), ona.kaftda('ch', chotka), ona.qol_svg('ch'),
                 uchqun(og[0] - 52, og[1] - 6, 1.1, s.pop(68, 96)), uchqun(og[0] - 40, og[1] + 18, .8, s.pop(74, 98)), yurak(176, 40, 1.3, s.suz(70, 98, dx=4, dy=-18, kalit=False)))


def nega():
    """Bola quyoshni oʻylab «nega?» deb soʻraydi (pufakda quyosh va soʻroq), ona kitobni ochib javob beradi."""
    s = Sahna(6.4)
    bola = Kichkintoy(s, 96, k=1.42).qara(3.5, -1).gapir(4, 28, qadam=7).kul(60, 97).qis(40)
    bola.qol('ong', (29, -74), {0: 'dam', 6: (29, -74), 28: (29, -74), 38: 'dam', 100: 'dam'})
    ona = Ona(s, 236, k=1.22).qara(-4, 3).gapir(36, 60, qadam=7).kul(66, 98).qis(20)
    ona.qol('ch', (-17, -44)).qol('ong', (17, -44))
    kitob = ('<g transform="translate(0 -46)">'
             f'<path d="M0 -17C-9 -24 -24 -24 -33 -20V16C-24 12 -9 12 0 19C9 12 24 12 33 16V-20C24 -24 9 -24 0 -17Z" fill="{KUBIK}" {ST}/>'
             f'<path d="M0 -19C-8 -25 -21 -25 -29 -22V11C-21 8 -8 8 0 14C8 8 21 8 29 11V-22C21 -25 8 -25 0 -19Z" fill="{OQ}" {ST}/><path d="M0 -19V14" stroke="{KULRANG_OCH}" stroke-width="2"/>'
             f'<circle cx="-15" cy="-7" r="6.500" fill="{QUYOSH}"/><path d="M8 -12H22M8 -5H22M8 2H18" stroke="{KULRANG_OCH}" stroke-width="2.600" stroke-linecap="round"/></g>')
    quyosh = (f'<circle r="10" fill="{QUYOSH}" {ST}/>' + ''.join(f'<path d="M0 -14V-18" stroke="{QUYOSH}" stroke-width="3.400" stroke-linecap="round" transform="rotate({i * 45})"/>' for i in range(8)))
    savol = pufak(128, 26, 92, 52, dum=(-20, 42), ich=_gap(quyosh, _sorov_belgi(0, 0, 1.25, KUBIK), oraliq=42), style=s.mayin((2, 62)))
    return s.svg(soya(96, 38), soya(236, 66), bola.chiz(), ona.chiz(quchoq=kitob), savol, yurak(184, 62, 1.3, s.suz(62, 98, dx=3, dy=-18, kalit=False)))


RASMLAR = {
    'nega': (nega, '34 -14 278 292'),
    'qorongi': (qorongi, '34 -36 286 322'),
    'birga': (birga, '36 -46 252 326'),
    'vahima': (vahima, '8 -34 304 314'),
    'uyquvaqti': (uyquvaqti, '2 0 272 280'),
    'ogil': (ogil, '40 -64 260 346'),
    'kichrayish': (kichrayish, '30 -14 256 294'),
    'salom': (salom, '30 -52 264 332'),
    'barmoq': (barmoq, '40 -4 268 284'),
    'antibiotik': (lambda: _yonida(_dori(), 1), '2 14 272 264'),
    'konfet': (lambda: _yonida(_konfet(), .95), '2 14 272 264'),
    'kreslo': (kreslo, '22 6 256 270'),
    'chokish': (chokish, '0 0 310 280'),
    'tishozi': (tishozi, '36 -2 280 280'),
}
