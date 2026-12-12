"""Narsalar: tayyor belgilar (dizayn/belgilar/narsa-*.svg) va sahna uchun chizilgan buyumlar.

Tayyor belgi qayta chizilmaydi: fayldan oʻqiladi, kerakli oʻlchamga keltiriladi va kontur
qalinligi sahnadagi 2,5px chiziqqa moslab qayta hisoblanadi.
"""
import re

from .asos import (O, ANOR, AQL, ILDIZ, JAMIYAT, TANA, KONTUR, KUBIK, KULRANG, MUHIT, OQ, PUSHTI, QALB, QUYOSH, QUYOSH_OCH,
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
    """Yuz tushirilgan yorqin rasm (karta). ifoda: 'kulgi', 'hayron', 'til', 'xafa'."""
    h = olcham / 2
    r = h * 0.62
    ich = (f'<rect x="{-h}" y="{-h}" width="{olcham}" height="{olcham}" rx="7" fill="{fon}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
           f'<circle r="{r:.1f}" fill="{TERI}" stroke="{SIYOH}" stroke-width="2"/>'
           f'<circle cx="{-r * 0.36:.1f}" cy="{-r * 0.18:.1f}" r="{r * 0.12:.1f}" fill="{SIYOH}"/><circle cx="{r * 0.36:.1f}" cy="{-r * 0.18:.1f}" r="{r * 0.12:.1f}" fill="{SIYOH}"/>')
    if ifoda == 'xafa':
        ich += (f'<path d="M{-r * 0.38:.1f} {r * 0.5:.1f} Q0 {r * 0.2:.1f} {r * 0.38:.1f} {r * 0.5:.1f}" fill="none" stroke="{SIYOH}" stroke-width="2" stroke-linecap="round"/>'
                f'<path d="M{-r * 0.52:.1f} {-r * 0.46:.1f} L{-r * 0.2:.1f} {-r * 0.56:.1f} M{r * 0.52:.1f} {-r * 0.46:.1f} L{r * 0.2:.1f} {-r * 0.56:.1f}" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round"/>')
    elif ifoda == 'hayron':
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


def aravacha(x, y=YER, k=1.0, rang=AQL):
    """Bolalar aravachasi (yondan, chapga qaragan). (x, y) — gʻildiraklar orasidagi yer nuqtasi.
    Qaytaradi: (orqa, old) — orasiga oʻtirgan bola chiziladi."""
    sw = KONTUR / k
    t = f'transform="translate({n(float(x))} {n(float(y))}) scale({k})"'
    orqa = (f'<g {t}><path d="M4 -72 Q30 -86 44 -58 L40 -44 L4 -44 Z" fill="{KUBIK}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M16 -77 Q27 -64 26 -46 M30 -76 Q37 -64 37 -50" fill="none" stroke="{SIYOH}" stroke-width="{1.8 / k:.2f}" stroke-linecap="round" opacity="0.5"/>'
            f'<path d="M-36 -58 H38" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linecap="round"/></g>')
    gildirak = ''.join(f'<circle cx="{cx}" cy="-11" r="11" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
                       f'<circle cx="{cx}" cy="-11" r="3.4" fill="{KULRANG}"/>' for cx in (-24, 24))
    old = (f'<g {t}><path d="M-24 -11 L-8 -30 L24 -11 M-8 -30 L36 -46 L60 -96" fill="none" stroke="{SIYOH}" stroke-width="{3.2 / k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M54 -100 L66 -94" stroke="{SIYOH}" stroke-width="{7 / k:.2f}" stroke-linecap="round"/>'
           f'{gildirak}'
           f'<path d="M-40 -58 Q-42 -36 -26 -30 L30 -30 Q42 -32 42 -46 L40 -58 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
           f'<path d="M-34 -50 H34" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.8"/></g>')
    return orqa, old


def baland_stul(x, y=YER, k=1.0, rang=TANA):
    """Bolalar baland stuli (oldidan). (x, y) — oyoqlar orasidagi yer nuqtasi; oʻtirgich y-92 da.
    Qaytaradi: (orqa, old) — orqa suyanchiq va oyoqlar, old — stolcha. Bola orasida chiziladi."""
    sw = KONTUR / k
    t = f'transform="translate({n(float(x))} {n(float(y))}) scale({k})"'
    oyoq = ''.join(kapsula(z * 20, -88, z * 34, -3, 7, rang, sw) for z in (-1, 1))
    tirgak = f'<path d="M-29 -34 H29" stroke="{SIYOH}" stroke-width="{7 + 2 * sw:.2f}" stroke-linecap="round"/><path d="M-29 -34 H29" stroke="{rang}" stroke-width="7" stroke-linecap="round"/>'
    orqa = (f'<g {t}>{oyoq}{tirgak}<rect x="-30" y="-166" width="60" height="80" rx="16" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<rect x="-31" y="-98" width="62" height="12" rx="5" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/></g>')
    old = (f'<g {t}><rect x="-44" y="-118" width="88" height="11" rx="5.5" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
           + ''.join(kapsula(z * 34, -108, z * 30, -95, 5, rang, sw) for z in (-1, 1)) + '</g>')
    return orqa, old


def daraxt(x, y=YER, k=1.0, style=''):
    """Daraxt. (x, y) — tanasining yerdagi oʻrtasi."""
    sw = KONTUR / k
    toj = ('M-38 -88 Q-52 -92 -48 -110 Q-56 -132 -34 -138 Q-30 -160 -8 -158 Q6 -174 24 -160 Q46 -162 46 -140 '
           'Q62 -128 52 -110 Q58 -90 40 -86 Q30 -72 12 -80 Q-4 -70 -18 -80 Q-34 -74 -38 -88 Z')
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})"><g {style}>'
            f'<path d="M-9 0 Q-6 -40 -8 -86 H8 Q6 -40 9 0 Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M0 -60 L-18 -84 M2 -50 L20 -78" stroke="{SIYOH}" stroke-width="{4.5 / k:.2f}" stroke-linecap="round"/>'
            f'<path d="{toj}" fill="{UYCHA}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-30 -118 Q-26 -132 -12 -136 M18 -142 Q32 -140 36 -128" fill="none" stroke="{OQ}" stroke-width="3" stroke-linecap="round" opacity="0.6"/></g></g>')


def mushuk(sahna, x, y=YER, k=1.0, style='', miyov=None, dum=True):
    """Oʻtirgan mushuk (oldidan). (x, y) — yerdagi oʻrta nuqta. miyov: (a, b) — shu oraliqda
    ogʻzini ochadi (ovoz chiqaradi)."""
    sw = KONTUR / k
    r = TOPCHA
    dum_st = sahna.harakat('transform:none', {0: 'transform:none', 30: 'transform:rotate(-14deg)', 60: 'transform:rotate(6deg)', 100: 'transform:none'},
                           nuqta=(16, -8)) if dum else ''
    ogiz_yop = sahna.yashirin(miyov, kalit=False) if miyov else ''
    ogiz_och = sahna.korin(miyov, kalit=False) if miyov else 'style="opacity:0"'
    bosh = (f'<path d="M-20 -58 L-22 -82 L-6 -70 Q0 -72 6 -70 L22 -82 L20 -58 Q22 -40 0 -38 Q-22 -40 -20 -58 Z" fill="{r}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-17 -76 L-10 -70 M17 -76 L10 -70" stroke="{PUSHTI}" stroke-width="3" stroke-linecap="round"/>'
            f'<ellipse cx="-8" cy="-57" rx="2.6" ry="3.4" fill="{SIYOH}"/><ellipse cx="8" cy="-57" rx="2.6" ry="3.4" fill="{SIYOH}"/>'
            f'<path d="M-2.6 -50.5 H2.6 L0 -48 Z" fill="{SIYOH}" stroke="{SIYOH}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<g {ogiz_yop}><path d="M-5 -45 Q-2.5 -43 0 -46 Q2.5 -43 5 -45" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round"/></g>'
            f'<g {ogiz_och}><ellipse cx="0" cy="-44" rx="3.6" ry="3.8" fill="{ANOR}" stroke="{SIYOH}" stroke-width="1.6"/></g>'
            f'<path d="M-10 -49 L-26 -52 M-10 -46 L-25 -44 M10 -49 L26 -52 M10 -46 L25 -44" stroke="{SIYOH}" stroke-width="1.3" stroke-linecap="round" opacity="0.7"/>')
    tana = (f'<g {dum_st}><path d="M16 -8 Q40 -10 38 -34 Q37 -44 30 -46" fill="none" stroke="{SIYOH}" stroke-width="{9 + 2 * sw:.2f}" stroke-linecap="round"/>'
            f'<path d="M16 -8 Q40 -10 38 -34 Q37 -44 30 -46" fill="none" stroke="{r}" stroke-width="9" stroke-linecap="round"/></g>'
            f'<path d="M-18 0 Q-24 -30 -10 -42 Q0 -46 10 -42 Q24 -30 18 0 Z" fill="{r}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-6 -30 Q0 -24 6 -30 M-8 -20 Q0 -14 8 -20" fill="none" stroke="{SIYOH}" stroke-width="1.8" stroke-linecap="round" opacity="0.45"/>'
            + ''.join(f'<ellipse cx="{z * 8}" cy="-3" rx="6.5" ry="4.5" fill="{r}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>' for z in (-1, 1)))
    return f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})"><g {style}>{tana}{bosh}</g></g>'


def romol_yopiq(x, y=YER, eni=54, boyi=34, rang=MUHIT, style=''):
    """Narsa ustiga yopilgan roʻmol (doʻmpayib turadi). (x, y) — pastki oʻrta nuqta."""
    w, h = eni / 2, boyi
    d = (f'M{-w} 0 Q{-w * 0.9:.1f} {-h * 0.7:.1f} {-w * 0.45:.1f} {-h * 0.92:.1f} Q0 {-h * 1.08:.1f} {w * 0.45:.1f} {-h * 0.92:.1f} '
         f'Q{w * 0.9:.1f} {-h * 0.7:.1f} {w} 0 Q{w * 0.75:.1f} -5 {w * 0.5:.1f} 0 Q{w * 0.25:.1f} -5 0 0 Q{-w * 0.25:.1f} -5 {-w * 0.5:.1f} 0 Q{-w * 0.75:.1f} -5 {-w} 0 Z')
    nuqta = ''.join(f'<circle cx="{px * w:.1f}" cy="{py * h:.1f}" r="2.4" fill="{OQ}"/>' for px, py in ((-0.45, -0.45), (0.1, -0.7), (0.5, -0.35), (-0.05, -0.25)))
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><path d="{d}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'{nuqta}</g></g>')


def pufak(x, y, eni=64, boyi=48, dum=(-20, 34), ich='', style='', rang=OQ):
    """Gap pufagi (matnsiz): markazi (x, y), ichida rasm. dum — pufak markazidan dum uchigacha;
    dum pastga qaraydi (gapirayotgan odam tomonga). ich: (0, 0) atrofida chizilgan SVG."""
    w, h = eni / 2, boyi / 2
    bx = max(-w + 13, min(w - 13, dum[0] * 0.45))
    tepa = f'M{bx - 7:.1f} {h - 2} L{dum[0]:.1f} {dum[1]:.1f} L{bx + 7:.1f} {h - 2}'
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}>'
            f'<path d="{tepa} Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<rect x="{-w}" y="{-h}" width="{eni}" height="{boyi}" rx="15" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}"/>'
            f'<path d="M{bx - 5.6:.1f} {h - 3.5} L{dum[0] * 0.92 + bx * 0.08:.1f} {dum[1] * 0.92 + (h - 2) * 0.08:.1f} L{bx + 5.6:.1f} {h - 3.5} Z" fill="{rang}"/>'
            f'{ich}</g></g>')


def ayiq(x, y, olcham=44, style='', burchak=0):
    """Ayiqcha (tayyor belgi). (x, y) — pastki oʻrta nuqta."""
    return narsa('ayiqcha', x, y, olcham, style=style, burchak=burchak, markaz=(40, 98))


def romol_osilgan(x, y, eni=44, boyi=46, rang=QALB, style=''):
    """Qoʻlda ushlangan (osilib turgan) roʻmol. (x, y) — ushlangan uchi (tepada)."""
    w, h = eni / 2, boyi
    past = (f'Q{-w * 0.75:.1f} {h - 5} {-w * 0.5:.1f} {h} Q{-w * 0.25:.1f} {h - 5} 0 {h} '
            f'Q{w * 0.25:.1f} {h - 5} {w * 0.5:.1f} {h} Q{w * 0.75:.1f} {h - 5} {w} {h}')
    d = f'M0 0 C{-w * 0.3:.1f} {h * 0.15:.1f} {-w * 0.95:.1f} {h * 0.55:.1f} {-w} {h} {past} C{w * 0.95:.1f} {h * 0.55:.1f} {w * 0.3:.1f} {h * 0.15:.1f} 0 0 Z'
    burma = f'M0 5 Q{-w * 0.25:.1f} {h * 0.5:.1f} {-w * 0.35:.1f} {h - 4} M0 5 Q{w * 0.15:.1f} {h * 0.5:.1f} {w * 0.3:.1f} {h - 4}'
    nuqta = ''.join(f'<circle cx="{px * w:.1f}" cy="{py * h:.1f}" r="2.3" fill="{OQ}"/>' for px, py in ((-0.5, 0.72), (0.1, 0.45), (0.55, 0.8), (-0.1, 0.85)))
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><path d="{d}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="{burma}" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round" opacity="0.35"/>{nuqta}</g></g>')


def romol_parda(x, y, eni=66, boyi=58, rang=QALB, style=''):
    """Yuz oldiga parda kabi tutilgan roʻmol: ustki chetining oʻrtasidan ushlangan. (x, y) — ushlangan joy."""
    w, h = eni / 2, boyi
    past = ''.join(f'Q{w * (0.75 - i * 0.5):.1f} {h - 5} {w * (0.5 - i * 0.5):.1f} {h} ' for i in range(4))
    d = (f'M0 0 C{-w * 0.5:.1f} -2 {-w * 0.9:.1f} 2 {-w} 7 L{-w * 0.96:.1f} {h} '
         + ''.join(f'Q{-w * (0.75 - i * 0.5):.1f} {h - 5} {-w * (0.5 - i * 0.5):.1f} {h} ' for i in range(4))
         + f'L{w} 7 C{w * 0.9:.1f} 2 {w * 0.5:.1f} -2 0 0 Z')
    burma = f'M{-w * 0.45:.1f} 6 Q{-w * 0.5:.1f} {h * 0.5:.1f} {-w * 0.42:.1f} {h - 4} M{w * 0.4:.1f} 6 Q{w * 0.48:.1f} {h * 0.5:.1f} {w * 0.42:.1f} {h - 4}'
    nuqta = ''.join(f'<circle cx="{px * w:.1f}" cy="{py * h:.1f}" r="2.4" fill="{OQ}"/>' for px, py in ((-0.6, 0.35), (0.05, 0.55), (0.62, 0.3), (-0.2, 0.85), (0.5, 0.8)))
    return (f'<g transform="translate({n(float(x))} {n(float(y))})"><g {style}><path d="{d}" fill="{rang}" stroke="{SIYOH}" stroke-width="{KONTUR}" stroke-linejoin="round"/>'
            f'<path d="{burma}" fill="none" stroke="{SIYOH}" stroke-width="1.6" stroke-linecap="round" opacity="0.3"/>{nuqta}</g></g>')
