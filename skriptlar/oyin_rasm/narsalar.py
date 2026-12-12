"""Narsalar: tayyor belgilar (dizayn/belgilar/narsa-*.svg) va sahna uchun chizilgan buyumlar.

Tayyor belgi qayta chizilmaydi: fayldan oʻqiladi, kerakli oʻlchamga keltiriladi va kontur
qalinligi sahnadagi 2,5px chiziqqa moslab qayta hisoblanadi.
"""
import re

from .asos import (O, ANOR, AQL, ILDIZ, JAMIYAT, KONTUR, KUBIK, KULRANG, MUHIT, OQ, PUSHTI, QALB, QUYOSH, QUYOSH_OCH,
                   SIYOH, TERI, YER, YURAKCHA, EGIZAK, UYCHA, TOPCHA, kapsula, n)

_KESH = {}


def _belgi(nom):
    if nom not in _KESH:
        fayl = ILDIZ / 'dizayn' / 'belgilar' / f'narsa-{nom}.svg'
        if not fayl.exists():
            fayl = ILDIZ / 'dizayn' / 'belgilar' / f'{nom}.svg'
        matn = fayl.read_text(encoding='utf-8')
        _KESH[nom] = re.search(r'<svg[^>]*>(.*)</svg>', matn, re.S).group(1)
    return _KESH[nom]


def narsa(nom, x, y, olcham=48, style='', burchak=0, markaz=(50, 50)):
    """Tayyor belgi: markazi (x, y) da, eni `olcham` px (belgi maydoni 100x100).
    style: ichki guruhga (harakat uchun). markaz: belgining qaysi nuqtasi (x, y) ga tushadi."""
    k = olcham / 100
    # 2px chiziq sahnada ~2,4px boʻlsin; ingichka chiziqlar ham shu nisbatda
    koef = min(1.2 / k, 3.2)
    ich = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1)) * koef:.2f}"', _belgi(nom))
    ich = ich.replace('></rect>', '/>').replace('></circle>', '/>').replace('></path>', '/>').replace('></ellipse>', '/>')
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k:g}) translate({-markaz[0]} {-markaz[1]})">'
            f'<g {style}>{ich}</g></g>')


def toshak(cx, eni=150, y=YER, rang=QALB, qalin=10, chiziq=True):
    """Yerdagi toʻshak yoki adyol (yon tomondan, yupqa)."""
    x = cx - eni / 2
    ich = ''
    if chiziq:
        qadam = eni / 5
        ich = ''.join(f'<path d="M{x + qadam * i:.1f} {y - qalin + 3.2} V{y - 3.2}" stroke="{OQ}" stroke-width="3" stroke-linecap="round"/>' for i in range(1, 5))
    return (f'<rect x="{x:g}" y="{y - qalin}" width="{eni}" height="{qalin}" rx="{qalin / 2}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>' + ich)


def gilam(cx, cy, eni=200, boyi=110, rang=QALB, style=''):
    """Tepadan koʻringan adyol: chaqaloq ustida yotadi."""
    x, y = cx - eni / 2, cy - boyi / 2
    yol = ''.join(f'<path d="M{x + eni * i / 4:.1f} {y + 9} V{y + boyi - 9}" stroke="{OQ}" stroke-width="3.4" stroke-linecap="round" opacity="0.75"/>' for i in (1, 2, 3))
    return (f'<g {style}><rect x="{x:g}" y="{y:g}" width="{eni}" height="{boyi}" rx="16" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>{yol}</g>')


def karta(x, y, tur='doira', olcham=46, style='', burchak=0):
    """Oq-qora kontrast karta. tur: 'doira' (nishon), 'yol' (yoʻl-yoʻl), 'katak', 'yuz'."""
    h = olcham / 2
    r = f'<rect x="{-h}" y="{-h}" width="{olcham}" height="{olcham}" rx="6" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
    if tur == 'doira':
        ich = (f'<circle r="{h * 0.72:.1f}" fill="{SIYOH}"/><circle r="{h * 0.47:.1f}" fill="{OQ}"/><circle r="{h * 0.22:.1f}" fill="{SIYOH}"/>')
    elif tur == 'yol':
        eni = olcham / 7
        ich = ''.join(f'<rect x="{-h + eni * i:.1f}" y="{-h + 5}" width="{eni:.1f}" height="{olcham - 10}" fill="{SIYOH}"/>' for i in (1, 3, 5))
    elif tur == 'katak':
        q = (olcham - 10) / 3
        ich = ''.join(f'<rect x="{-h + 5 + q * i:.1f}" y="{-h + 5 + q * j:.1f}" width="{q:.1f}" height="{q:.1f}" fill="{SIYOH}"/>'
                      for i in range(3) for j in range(3) if (i + j) % 2 == 0)
    else:
        ich = (f'<circle cx="{-h * 0.34:.1f}" cy="{-h * 0.2:.1f}" r="{h * 0.14:.1f}" fill="{SIYOH}"/><circle cx="{h * 0.34:.1f}" cy="{-h * 0.2:.1f}" r="{h * 0.14:.1f}" fill="{SIYOH}"/>'
               f'<path d="M{-h * 0.4:.1f} {h * 0.22:.1f} Q0 {h * 0.62:.1f} {h * 0.4:.1f} {h * 0.22:.1f}" fill="none" stroke="{SIYOH}" stroke-width="3" stroke-linecap="round"/>')
    return f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak})"><g {style}>{r}{ich}</g></g>'


def kozgu(cx, y=YER, eni=74, boyi=82, ich='', style=''):
    """Yerda turadigan xavfsiz koʻzgu (yumshoq ramka). ich: aks (koʻzgu ichida chiziladi, qirqiladi)."""
    x, t = cx - eni / 2, y - boyi
    kid = f'kz{int(cx)}{int(eni)}'
    oyna = f'<rect x="{x + 8:g}" y="{t + 8:g}" width="{eni - 16}" height="{boyi - 16}" rx="8"'
    return (f'<g {style}><rect x="{x:g}" y="{t:g}" width="{eni}" height="{boyi}" rx="15" fill="{JAMIYAT}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'{oyna} fill="#E1E6EF" stroke="{SIYOH}" stroke-width="2"/>'
            f'<clipPath id="{kid}">{oyna}/></clipPath><g clip-path="url(#{kid})">{ich}</g>'
            f'<path d="M{x + 16:g} {t + 26:g} L{x + 28:g} {t + 14:g}" stroke="{OQ}" stroke-width="3.4" stroke-linecap="round"/></g>')


def yostiqcha(x, y, eni=44, boyi=30, rang=JAMIYAT, style='', burchak=0):
    """Yumshoq yostiqcha (tepish uchun)."""
    w, h = eni / 2, boyi / 2
    d = (f'M{-w} {-h} Q0 {-h * 0.62:.1f} {w} {-h} Q{w * 0.8:.1f} 0 {w} {h} Q0 {h * 0.62:.1f} {-w} {h} Q{-w * 0.8:.1f} 0 {-w} {-h} Z')
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak})"><g {style}><path d="{d}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<circle cx="{-w * 0.35:.1f}" cy="0" r="2.4" fill="{OQ}"/><circle cx="{w * 0.35:.1f}" cy="0" r="2.4" fill="{OQ}"/></g></g>')


def kubik(x, y, olcham=26, rang=AQL, shakl='doira', style='', burchak=0):
    """Bitta kubik. (x, y) — pastki oʻrta nuqta."""
    h = olcham / 2
    if shakl == 'doira':
        ich = f'<circle cx="0" cy="{-h}" r="{h * 0.42:.1f}" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8"/>'
    elif shakl == 'uchburchak':
        ich = f'<path d="M0 {-h * 1.5:.1f} L{h * 0.52:.1f} {-h * 0.58:.1f} H{-h * 0.52:.1f} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
    elif shakl == 'romb':
        ich = f'<path d="M0 {-h * 1.52:.1f} L{h * 0.52:.1f} {-h} L0 {-h * 0.48:.1f} L{-h * 0.52:.1f} {-h} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round"/>'
    else:
        ich = ''
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak})"><g {style}>'
            f'<rect x="{-h}" y="{-olcham}" width="{olcham}" height="{olcham}" rx="5" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>{ich}</g></g>')


def top(x, y, r=17, style='', aylanish=''):
    """Toʻp. (x, y) — markaz. aylanish: ichki guruh uslubi (dumalash uchun)."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><g {aylanish}><circle r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{-r * 0.71:.1f} {-r * 0.71:.1f} Q{-r * 0.3:.1f} 0 {-r * 0.71:.1f} {r * 0.71:.1f} A{r} {r} 0 0 1 {-r * 0.71:.1f} {-r * 0.71:.1f} Z" fill="{PUSHTI}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M{r * 0.71:.1f} {-r * 0.71:.1f} Q{r * 0.3:.1f} 0 {r * 0.71:.1f} {r * 0.71:.1f} A{r} {r} 0 0 0 {r * 0.71:.1f} {-r * 0.71:.1f} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M0 {-r} Q{-r * 0.42:.1f} 0 0 {r} Q{r * 0.42:.1f} 0 0 {-r} Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="2" stroke-linejoin="round"/></g></g></g>')


def paypoq(x, y, k=1.0, rang=ANOR, style='', burchak=0):
    """Paypoq."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k})"><g {style}>'
            f'<path d="M-6 -14 H6 V2 Q6 6 10 8 Q15 11 13 15 Q11 18 4 16 Q-6 13 -6 4 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}" stroke-linejoin="round"/>'
            f'<rect x="-7.5" y="-17" width="15" height="6.5" rx="2.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}"/></g></g>')


def tagliq(x, y, k=1.0, style='', burchak=0):
    """Toza tagliq (buklangan)."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k})"><g {style}>'
            f'<path d="M-17 -10 Q0 -5 17 -10 L15 6 Q0 13 -15 6 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR / k:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-12 -3 H-7 M7 -3 H12" stroke="{MUHIT}" stroke-width="3" stroke-linecap="round"/></g></g>')


def bilak(x, y, burchak=0, k=1.0, style='', uzunlik=190, rang=MUHIT):
    """Kadr chetidan kirib kelgan ona qoʻli (yaqindan olingan sahnalar uchun). (x, y) — kaft markazi.
    burchak: 0 — qoʻl pastdan keladi; musbat — soat mili boʻyicha."""
    sw = KONTUR / k
    return (f'<g {style}><g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k})">'
            + kapsula(0, 12, 0, uzunlik, 13, rang, sw)
            + f'<circle cx="0" cy="0" r="8.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<rect x="-8" y="7" width="16" height="7" rx="2.8" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/></g></g>')


def soat(x, y, olcham=40, style=''):
    """Soat (vaqt: «bir necha daqiqa», «kuniga bir necha marta»)."""
    return narsa('soat', x, y, olcham, style)


def koylakcha(x, y, k=1.0, rang=QUYOSH, style=''):
    """Bola koʻylakchasi. (x, y) — yelka chizigʻi oʻrtasi (ushlanadigan joy), pastga osilib turadi."""
    sw = KONTUR / k
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})"><g {style}>'
            f'<path d="M-8 0 Q0 5 8 0 L19 4 L25 15 L17 20 L14 15 V36 Q0 39 -14 36 V15 L-17 20 L-25 15 L-19 4 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-8 0 Q0 9 8 0" fill="none" stroke="{SIYOH}" stroke-width="{sw * 0.8:.2f}" stroke-linecap="round"/></g></g>')


def taxlam(x, y=YER, ranglar=(AQL, QUYOSH, QALB)):
    """Taxlangan kiyimlar dastasi (yerda). (x, y) — pastki oʻrta nuqta."""
    nat = ''
    for i, r in enumerate(ranglar):
        yy = y - 9 * (i + 1)
        nat += f'<rect x="{x - 20 + i * 1.5:g}" y="{yy}" width="{40 - i * 3}" height="9" rx="3.5" fill="{r}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
    return nat


def yuz_rasm(x, y, olcham=50, fon=QUYOSH, ifoda='kulgi', style='', burchak=0):
    """Yuz tushirilgan yorqin rasm (karta). ifoda: 'kulgi', 'hayron', 'til'."""
    h = olcham / 2
    r = h * 0.62
    ich = (f'<rect x="{-h}" y="{-h}" width="{olcham}" height="{olcham}" rx="7" fill="{fon}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
           f'<circle r="{r:.1f}" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
           f'<circle cx="{-r * 0.36:.1f}" cy="{-r * 0.18:.1f}" r="{r * 0.12:.1f}" fill="{SIYOH}"/><circle cx="{r * 0.36:.1f}" cy="{-r * 0.18:.1f}" r="{r * 0.12:.1f}" fill="{SIYOH}"/>')
    if ifoda == 'hayron':
        ich += f'<ellipse cx="0" cy="{r * 0.36:.1f}" rx="{r * 0.16:.1f}" ry="{r * 0.2:.1f}" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.6"/>'
    elif ifoda == 'til':
        ich += (f'<path d="M{-r * 0.38:.1f} {r * 0.26:.1f} Q0 {r * 0.5:.1f} {r * 0.38:.1f} {r * 0.26:.1f}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
                f'<path d="M{-r * 0.16:.1f} {r * 0.38:.1f} Q0 {r * 0.72:.1f} {r * 0.16:.1f} {r * 0.38:.1f} Z" fill="{YURAKCHA}" stroke="{SIYOH}" stroke-width="1.6"/>')
    else:
        ich += f'<path d="M{-r * 0.4:.1f} {r * 0.22:.1f} Q0 {r * 0.6:.1f} {r * 0.4:.1f} {r * 0.22:.1f}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
    return f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak})"><g {style}>{ich}</g></g>'


def halqa(x, y, k=1.0, rang=YURAKCHA, style='', burchak=0):
    """Katta tishlash halqasi (ogʻizga sigʻmaydi). (x, y) — markaz."""
    sw = KONTUR / k
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k})"><g {style}>'
            f'<circle r="17" fill="none" stroke="{SIYOH}" stroke-width="{11 + 2 * sw:.2f}"/><circle r="17" fill="none" stroke="{rang}" stroke-width="11"/>'
            + ''.join(f'<circle cx="{17 * c:.1f}" cy="{17 * s_:.1f}" r="2.2" fill="{OQ}"/>' for c, s_ in ((1, 0), (0, 1), (-1, 0), (0, -1)))
            + '</g></g>')


def gadir_top(x, y, r=15, rang=UYCHA, style=''):
    """Gʻadir-budur (doʻmboqli) toʻp. (x, y) — markaz."""
    import math
    d = ''
    soni = 12
    for i in range(soni):
        a1 = 2 * math.pi * i / soni
        a2 = 2 * math.pi * (i + 0.5) / soni
        a3 = 2 * math.pi * (i + 1) / soni
        p1 = (r * math.cos(a1), r * math.sin(a1))
        c = ((r + 6) * math.cos(a2), (r + 6) * math.sin(a2))
        p3 = (r * math.cos(a3), r * math.sin(a3))
        d += (f'M{p1[0]:.1f} {p1[1]:.1f} ' if i == 0 else '') + f'Q{c[0]:.1f} {c[1]:.1f} {p3[0]:.1f} {p3[1]:.1f} '
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><path d="{d}Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            + ''.join(f'<circle cx="{r * 0.45 * math.cos(a):.1f}" cy="{r * 0.45 * math.sin(a):.1f}" r="2.2" fill="{OQ}"/>' for a in (0.4, 2.5, 4.4))
            + '</g></g>')


def soat_bolak(sahna, x, y, r=34, bolaklar=(), oraliq=()):
    """Soat yuzi: bolaklar — daqiqalar roʻyxati (ketma-ket toʻldiriladi, 12 dan boshlab).
    oraliq: har bolak paydo boʻladigan foiz. Raqam yozilmaydi: yarim doira = yarim soat."""
    import math
    nat = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OQ}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
    boshi = 0
    for i, (daq, t) in enumerate(zip(bolaklar, oraliq)):
        a1 = math.radians(boshi * 6 - 90 + 2)
        a2 = math.radians((boshi + daq) * 6 - 90 - 2)
        rr = r - 5
        p1 = (x + rr * math.cos(a1), y + rr * math.sin(a1))
        p2 = (x + rr * math.cos(a2), y + rr * math.sin(a2))
        katta = 1 if daq > 30 else 0
        st = sahna.harakat(O(1), {0: O(0), t: O(0), t + 4: O(1), 96: O(1), 100: O(0)}, ease='linear')
        nat += f'<path d="M{x} {y} L{p1[0]:.1f} {p1[1]:.1f} A{rr} {rr} 0 {katta} 1 {p2[0]:.1f} {p2[1]:.1f} Z" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="1.8" stroke-linejoin="round" {st}/>'
        boshi += daq
    nat += ''.join(f'<path d="M{x + (r - 3) * math.cos(math.radians(a)):.1f} {y + (r - 3) * math.sin(math.radians(a)):.1f} L{x + (r - 8) * math.cos(math.radians(a)):.1f} {y + (r - 8) * math.sin(math.radians(a)):.1f}" stroke="{SIYOH}" stroke-width="2.2" stroke-linecap="round"/>' for a in range(0, 360, 90))
    nat += f'<circle cx="{x}" cy="{y}" r="3" fill="{SIYOH}"/>'
    return nat
