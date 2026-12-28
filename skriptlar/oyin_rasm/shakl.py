"""Qahramon shakllari: toraygan qoʻl-oyoq, barmoqli kaft, yuz, soch. Ranglar korinish.py sinflaridan."""
from .asos import _T, ANOR, BOLA_LIBOSI, BUVI_LIBOSI, ONA_LIBOSI, OPA_LIBOSI, OTA_LIBOSI, TERI, T, n
from .uslub import soya_rangi

KOZ = '#38222A'
CHIZIQ = '#43241D'
_Q = _T['qahramon']
# Koʻrinish (skin) bilan almashadigan ranglar -> (toʻldirish, soya chizigʻi) sinflari
SINF = {ONA_LIBOSI: ('ol', 'ol2'), BOLA_LIBOSI: ('bl', 'bl2'), OTA_LIBOSI: ('dl', 'dl2'), BUVI_LIBOSI: ('vl', 'vl2'), OPA_LIBOSI: ('pl', 'pl2'), TERI: ('tt', 'tc')}


def boya(rang):
    """Rang -> (toʻldirish, soya chizigʻi). Qahramonlar libosi koʻrinish (skin) bilan almashadi, qolgani oʻz rangida."""
    if rang in SINF:
        return tuple(f'class="{x}"' for x in SINF[rang])
    return f'fill="{rang}"', f'fill="none" stroke="{soya_rangi(rang, 0.84)}" stroke-linecap="round" stroke-linejoin="round"'


def yol(d, rang, sw=1.2, op=None):
    """Toʻldirilgan shakl va uning yupqa soya cheti."""
    t, c = boya(rang)
    return f'<path d="{d}" {c} stroke-width="{2 * sw:.2f}"/><path d="{d}" {t}/>'


def bolak(x, y1, y2, w1, w2):
    a, b = w1 / 2, w2 / 2
    return (f'M{n(float(x - a))} {n(float(y1))}A{a:.2f} {a:.2f} 0 0 1 {n(float(x + a))} {n(float(y1))}'
            f'L{n(float(x + b))} {n(float(y2))}A{b:.2f} {b:.2f} 0 0 1 {n(float(x - b))} {n(float(y2))}Z')


def _tekis(t):
    """Qoʻl-oyoqda rang tekis: har boʻlakning oʻz gradiyenti tirsakda aylana boʻlib koʻrinmasin."""
    return t.replace('class="bl"', 'class="blt"')


def azo(S, L1, L2, w, st, rang1, rang2, uchi, sk, qisqa=3, w3=None, yeng=None):
    """Ikki boʻlakli qoʻl yoki oyoq, osilgan holatda. w = (yelka, tirsak, bilak) eni; w3 — ikkinchi boʻlak boshi.
    Tirsakda chok yoʻq: ikki boʻlak ustidan yumaloq yamoq yotadi."""
    sx, sy = S
    ey, oy = sy + L1, sy + L1 + L2 - qisqa
    sw = 0.95 / sk
    yengcha = ''
    if yeng:            # kalta yeng: qoʻl teri rangida, yelkada mato
        d = f'M{sx - w[0] / 2:g} {sy:g}A{w[0] / 2:g} {w[0] / 2:g} 0 0 1 {sx + w[0] / 2:g} {sy:g}L{sx + w[1] / 2 + .9:g} {sy + L1 * yeng:g}Q{sx:g} {sy + L1 * yeng + 2.4:g} {sx - w[1] / 2 - .9:g} {sy + L1 * yeng:g}Z'
        t, c = boya(rang1)
        yengcha, rang1 = f'<path d="{d}" {c} stroke-width="{2 * sw:.2f}"/><path d="{d}" {_tekis(t)}/>', TERI
    t1, c1 = boya(rang1)
    t2, c2 = boya(rang2)
    t1, t2 = _tekis(t1), _tekis(t2)
    b1, b2 = bolak(sx, sy, ey, w[0], w[1]), bolak(sx, ey, oy, w3 or w[1], w[2])
    r = w[1] / 2
    uch3, uch4 = (st[2], st[3]) if len(st) > 3 else ('', '')
    if uch4:            # bilak burilishi: bosh barmoq toʻgʻri tomonda
        uchi = f'<g {uch4}>{uchi}</g>'
    return (f'<g {st[0]}><path d="{b1}" {c1} stroke-width="{2 * sw:.2f}"/><path d="{b1}" {t1}/>'
            f'<g {st[1]}><path d="{b2}" {c2} stroke-width="{2 * sw:.2f}"/><path d="{b2}" {t2}/>'
            f'<g {uch3}>{uchi}</g></g><circle cx="{n(float(sx))}" cy="{n(float(ey))}" r="{r:.2f}" {t1}/>{yengcha}</g>')


def kaft(x, y, r, u, sk):
    """Yumshoq kaft: toʻrt barmoq birga, bosh barmoq alohida. u: bosh barmoq tomoni (+1/-1)."""
    k = r / 8
    sw = 0.9 / (sk * k)
    d = 'M-4.8 -9C-7.9 -5 -8.8 .5 -7.4 5C-5.8 9.6 4.6 10.2 6.3 5.4C7.9 .8 7.6 -4.6 4.8 -9Z'
    b = 'M4.6 -5.6C8.6 -6.4 11.6 -2.4 11.2 1.4C10.9 4.4 7.9 4.5 6.4 1.8Z'
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({u * k:.3f} {k:.3f})">'
            f'<path d="{b}{d}" class="tc" stroke-width="{2 * sw:.2f}"/><path d="{b}" class="tt"/><path d="{d}" class="tt"/>'
            f'<path d="M-3.4 8V4M.2 8.5V4.2M3.6 7.9V4" class="tc" stroke-width="{1.1 / k:.2f}" opacity=".85"/></g>')


def gulcha(x, y, r=2.6):
    g = ''.join(f'<circle cx="0" cy="{-r * 1.15:.2f}" r="{r}" transform="rotate({i * 72})"/>' for i in range(5))
    return f'<g transform="translate({x} {y})"><g style="fill:var(--rl3)">{g}</g><circle r="{r * 0.62:.2f}" fill="#8A4A3A"/></g>'


def bosh_d(cx, cy, rx, ry):
    """Bola boshi: tepasi yumaloq, lunjlari toʻla."""
    return (f'M{cx - rx} {cy - 1}C{cx - rx} {cy - ry * .82:.1f} {cx - rx * .58:.1f} {cy - ry} {cx} {cy - ry}'
            f'C{cx + rx * .58:.1f} {cy - ry} {cx + rx} {cy - ry * .82:.1f} {cx + rx} {cy - 1}'
            f'C{cx + rx + 1.2} {cy + ry * .66:.1f} {cx + rx * .62:.1f} {cy + ry} {cx} {cy + ry}'
            f'C{cx - rx * .62:.1f} {cy + ry} {cx - rx - 1.2} {cy + ry * .66:.1f} {cx - rx} {cy - 1}Z')


ONA_YUZI = ('M-22.4 -141C-23.8 -123 -15.5 -107.2 0 -107.2C15.5 -107.2 23.8 -123 22.4 -141'
            'C21.5 -154 12 -160.5 0 -160.5C-12 -160.5 -21.5 -154 -22.4 -141Z')


def ona_soch(sahna, yotgan=False):
    """Uch xil soch: turmak, uzun, roʻmol. Hammasi rasmda bor, koʻrinish faqat bittasini koʻrsatadi.
    (tana ortidagi, yuz ortidagi, yuz oldidagi) qatlamlar. yotgan: qorni bilan yotganda soch va roʻmol yerdan oʻtib ketmasin."""
    tebran = sahna.tirik({0: T('rotate(-1.6deg)'), 50: T('rotate(1.6deg)'), 100: T('rotate(-1.6deg)')}, 4.2, nuqta=(0, -128), kech=0)
    kalta = lambda y, k: f' transform="translate(0 {y * (1 - k):.1f}) scale(1 {k})"' if yotgan else ''
    etak = ('<path d="M-29 -136C-30.5 -170 30.5 -170 29 -136C30 -119 27 -108 21 -102C12 -97 -12 -97 -21 -102C-27 -108 -30 -119 -29 -136Z" class="rl"/>' if yotgan else
            '<path d="M-29 -136C-30.5 -170 30.5 -170 29 -136C30 -119 27 -108 22.5 -101C28 -97 31 -90 31 -82C18 -71 -18 -71 -31 -82C-31 -90 -28 -97 -22.5 -101C-27 -108 -30 -119 -29 -136Z" class="rl"/>'
            '<path d="M-31 -82C-18 -71 18 -71 31 -82" style="fill:none;stroke:var(--rl3)" stroke-width="2.2" stroke-linecap="round"/>'
            '<path d="M-22 -101C-10 -93 10 -93 22 -101M-26 -92C-12 -83 8 -82 20 -88" class="rc" stroke-width="1.5" opacity=".9"/>')
    ort = (f'<g class="s-uzun"{kalta(-140, .5)}><g ' + tebran + '><path d="M-27 -140C-30 -170 30 -170 28 -140C28 -118 38 -106 36 -84C35 -70 31 -60 25 -56C14 -62 -12 -62 -24 -57C-31 -62 -35 -70 -36 -84C-38 -106 -28 -118 -27 -140Z" class="s"/>'
           '<path d="M-30 -104C-32 -90 -30 -76 -26 -66M30 -106C33 -92 31 -76 27 -66M24 -112C27 -96 25 -80 20 -68" class="sc" stroke-width="1.5" opacity=".5"/></g></g>')
    orqa = ('<g class="s-turmak"><path d="M-9 -162C-12.5 -177 -4 -182.5 3.5 -182C12.5 -181.5 16.5 -172 11.5 -162Z" class="s"/>'
            '<path d="M-4 -171C-2 -177 4 -178.5 9 -175.5M-3 -165.5C1 -171 7 -171.5 10.5 -168" class="sc" stroke-width="1.4" opacity=".75"/>'
            '<path d="M-27 -138C-27.5 -169 27.5 -169 27 -138C27 -126 24 -118 19 -113L-19 -113C-24 -118 -27 -126 -27 -138Z" class="s"/></g>'
            f'<g class="s-romol">{etak}</g>')
    old = ('<g class="s-turmak"><path d="M-24.8 -129C-29.5 -158 -14 -164 1 -164C18 -164 29.5 -157 24.8 -129C24 -143 17 -150 8.5 -153.5C0 -147.5 -17 -147 -24.8 -129Z" class="s"/>'
           '<path d="M-24.6 -131C-26.2 -124 -24.5 -118 -21.5 -114.5C-23 -121 -22.8 -127 -21.9 -132.5Z" class="s"/>'
           '<path d="M-19 -149C-14 -156 -5 -159.5 3 -159.8M12.5 -158.5C18 -155.5 21.8 -150 23 -143" class="sc" stroke-width="1.5" opacity=".8"/>'
           f'{gulcha(15.5, -159.5)}</g>'
           '<g class="s-uzun"><path d="M-.5 -160C-14 -153 -21.5 -141 -23.6 -116C-31 -134 -30 -164.5 0 -164.5C30 -164.5 31 -134 23.6 -116C21.5 -141 13 -153 -.5 -160Z" class="s"/>'
           '<path d="M-6 -160.5C-16 -156 -23 -147 -25 -135M6 -160.5C16 -156 23 -147 25 -135" class="sc" stroke-width="1.5" opacity=".75"/>'
           f'<path{kalta(-124, .45)} d="M22 -124C31 -113 33 -98 29 -84C27 -76 23 -71 19 -69C24 -84 22.5 -100 17.5 -111Z" class="s"/>{gulcha(20, -152, 3)}{gulcha(24.5, -144.5, 2)}</g>'
           '<g class="s-romol"><path d="M-23.2 -131C-28.5 -161 -14 -167 0 -167C14 -167 28.5 -161 23.2 -131C22 -146 13 -154 0 -154C-13 -154 -22 -146 -23.2 -131Z" class="rl"/>'
           '<path d="M-22.9 -134C-21.5 -147 -13 -154 0 -154C13 -154 21.5 -147 22.9 -134" style="fill:none;stroke:var(--rl3)" stroke-width="1.9" stroke-linecap="round"/>'
           '<path d="M-23.5 -146C-19 -156 -10 -161 0 -161.5" class="rc" stroke-width="1.4" opacity=".8"/></g>')
    return ort, orqa, old


OTA_YUZI = 'M-23.5 -138 Q-25 -110.5 0 -107 Q25 -110.5 23.5 -138 Q22 -159 0 -159 Q-22 -159 -23.5 -138 Z'


def ota_soch():
    """Ota: kalta soch, soqolli, doʻppili. Koʻrinish bittasini koʻrsatadi. (yuz ortidagi, koʻz-ogʻiz ostidagi, yuz oldidagi) qatlamlar;
    oʻrtadagisi koʻzlar oʻrtasiga nisbatan: soqol ogʻiz bilan birga siljiydi."""
    quloq = ''.join(f'<ellipse cx="{z * 23.5}" cy="-130.500" rx="4.200" ry="5.400" class="tt"/><path d="M{z * 24.8} -133Q{z * 22.6} -130.500 {z * 24.4} -128" class="tc" stroke-width="1.100"/>' for z in (-1, 1))
    orqa = quloq + '<path d="M-24.4 -128C-25 -106 -13 -100.5 0 -100.5C13 -100.5 25 -106 24.4 -128Z" class="s d-soqol"/>'
    osti = ('<g class="d-soqol"><path d="M-36 -30L-23 -3C-22.500 4 -20 9.500 -14.500 11.500C-10.500 12.700 -6.500 8.800 0 9.300C6.500 8.800 10.500 12.700 14.500 11.500C20 9.500 22.500 4 23 -3L36 -30V38H-36Z" class="s"/>'
            '<path d="M-8.200 13.200C-4 11 4 11 8.200 13.200C7.800 18.500 4 20.300 0 20.300C-4 20.300 -7.800 18.500 -8.200 13.200Z" class="tt"/></g>')
    soch = ('<path d="M-24.800 -131C-29.500 -160 -15 -166.500 1 -166.500C19 -166.500 29 -158 24.800 -131C24 -141 22.500 -146 19.500 -150C7 -149 -8 -151 -16 -155.500C-21 -149 -24 -141 -24.800 -131Z" class="s"/>'
            '<path d="M-19 -152C-14 -159 -6 -162 2 -162M12 -160.500C18 -157.500 21.500 -152 22.800 -146" class="sc" stroke-width="1.500" opacity=".75"/>')
    d = _Q['dopi']
    bodom = ''.join(f'<path transform="translate({x} {y}) rotate({a})" d="M.8 -5.2C4.6 -3.400 5 2.600 .6 4.600C-3.800 5 -5 .600 -2.600 -1.800C-1.200 -3.200 1.200 -3 .8 -5.200Z" fill="{d["naqsh"]}"/><circle cx="{x}" cy="{y + 1.4}" r="1.100" fill="{d["asosiy"]}"/>'
                    for x, y, a in ((-14.5, -161, -16), (0, -164.500, 0), (14.5, -161, 16)))
    dopi = ('<path d="M-24.800 -129C-26.800 -140 -26.500 -149 -24 -154L24 -154C26.500 -149 26.800 -140 24.800 -129C24 -138 23 -143 20.500 -146.500C10 -150.500 -10 -150.500 -20.500 -146.500C-23 -143 -24 -138 -24.800 -129Z" class="s"/>'
            f'<path d="M-26 -147.500C-27.500 -160 -22.500 -171 -15.500 -174.500C-6 -178 6 -178 15.500 -174.500C22.500 -171 27.500 -160 26 -147.500C14 -153.500 -14 -153.500 -26 -147.500Z" fill="{d["asosiy"]}"/>'
            f'<path d="M-25.600 -151.200C-14 -157 14 -157 25.600 -151.200" fill="none" stroke="{d["naqsh"]}" stroke-width="1.300" stroke-dasharray="2.600 1.500"/>{bodom}')
    return orqa, osti, f'<g class="d-soch">{soch}</g><g class="d-soqol"><path d="M-23.700 -127C-22.500 -112 -13 -107 0 -107C13 -107 22.500 -112 23.700 -127" style="fill:none;stroke:var(--s2)" stroke-width="3" stroke-linecap="round"/>{soch}</g><g class="d-doppi">{dopi}</g>'


def buvi_soch(kalta=False):
    """Buvi: gulli roʻmol, peshonada oppoq soch. kalta: roʻmol etagi yelkaga tushmaydi (kichik yuz)."""
    h = _Q['buvi_sochi']
    etak = ('<path d="M-29 -136C-30.5 -170 30.5 -170 29 -136C30 -119 27 -108 21 -102C12 -97 -12 -97 -21 -102C-27 -108 -30 -119 -29 -136Z" class="br"/>' if kalta else
            '<path d="M-29 -136C-30.5 -170 30.5 -170 29 -136C30 -119 27.5 -108 24 -101C31 -96 35 -88 35.500 -79C20 -67.500 -20 -67.500 -35.500 -79C-35 -88 -31 -96 -24 -101C-27.5 -108 -30 -119 -29 -136Z" class="br"/>'
            '<path d="M-35.500 -79C-20 -67.500 20 -67.500 35.500 -79" class="brc" stroke-width="2.200"/>'
            '<path d="M-22 -101C-10 -92 10 -92 22 -101M-27 -91C-12 -82 8 -81 21 -87" class="brc" stroke-width="1.500" opacity=".8"/>')
    old = (f'<path d="M-23.200 -130C-23.500 -150 -12 -158 0 -158C12 -158 23.500 -150 23.200 -130C20.500 -140 11 -146.500 0 -151C-11 -146.500 -20.500 -140 -23.200 -130Z" fill="{h["asosiy"]}"/>'
           f'<path d="M-3 -152.500C-11 -149.500 -18 -144.500 -21.500 -137.500M3 -152.500C11 -149.500 18 -144.500 21.500 -137.500M0 -156V-151" fill="none" stroke="{h["soya"]}" stroke-width="1.200" stroke-linecap="round"/>'
           '<path d="M-23.200 -131C-28.5 -161 -14 -167.500 0 -167.500C14 -167.500 28.5 -161 23.200 -131C22.500 -146 13 -155 0 -155C-13 -155 -22.500 -146 -23.200 -131Z" class="br"/>'
           '<path d="M-23 -133C-22 -147 -13 -155 0 -155C13 -155 22 -147 23 -133" class="brc" stroke-width="1.700"/>')
    d = etak.split('"')[1]          # oq roʻmol oq pufakda ham koʻrinsin: yupqa chet
    return f'<path d="{d}" class="brc" stroke-width="2"/>' + etak, old


def buvi_kozoynak(e=9.5):
    """Koʻzlar oʻrtasiga nisbatan: yupqa koʻzoynak va koʻz chetidagi mayin ajin."""
    s = 'fill="none" stroke="#B48A4A" stroke-linecap="round"'
    return (''.join(f'<circle cx="{z * e}" cy=".4" r="7.300" fill="#fff" fill-opacity=".16" stroke="#B48A4A" stroke-width="1.250"/>'
                    f'<path d="M{z * (e + 7.200)} -1L{z * 24} -3.400" {s} stroke-width="1.250"/>'
                    f'<path d="M{z * (e - 3.5)} 10.200Q{z * e} 11.600 {z * (e + 3.500)} 10" class="tc" stroke-width="1" opacity=".8"/>' for z in (-1, 1))
            + f'<path d="M{7.300 - e} -.8Q0 -3 {e - 7.300} -.8" {s} stroke-width="1.250"/>')


def _boglagich(x, y, k=1):
    """Soch bogʻichi: kichik qizil bant."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({k})">' + yol('M0 0C-4 -5.500 -9.500 -4 -8.500 0C-8 3.500 -3.500 3.500 0 0C4 -5.500 9.500 -4 8.500 0C8 3.500 3.500 3.500 0 0Z', ANOR, .5)
            + '<circle r="2.100" fill="#C24A45"/></g>')


def opa_orim(sahna, cy, soni=5):
    """Opa: bitta uzun oʻrim, uchida bant. soni: oʻrim boʻgʻinlari (yotganda yoki kichkintoyda kam)."""
    teb = sahna.tirik({0: T('rotate(-3deg)'), 50: T('rotate(3.500deg)'), 100: T('rotate(-3deg)')}, 2.8, nuqta=(24, cy + 6))
    ich = ''
    for i in range(soni):
        x, y, k = 26 + i * .5, 10 + i * 7.6, 1.08 - i * .075
        ich += (f'<g transform="translate({n(x)} {n(y)}) scale({n(k)})"><path d="M0 -6C-7.500 -6 -8 2 -1 6.500C1.500 3 2 -2 0 -6Z" class="bs"/><path d="M0 -6C7.500 -6 8 2 1 6.500C-1.500 3 -2 -2 0 -6Z" class="bs"/>'
                '<path d="M-4.800 -3C-5 .5 -3.500 3 -1 5M4.800 -3C5 .5 3.500 3 1 5" class="bsc" stroke-width="1.100" opacity=".75"/></g>')
    x, y = 26 + soni * .5, 10 + (soni - 1) * 7.6 + 7
    tola = f'<path d="M{x - 2.6} {y}C{x - 6} {y + 6} {x - 3.500} {y + 11} {x} {y + 13}C{x + 3.500} {y + 11} {x + 6} {y + 6} {x + 2.6} {y}Z" class="bs"/>'
    orqa = f'<ellipse cx="0" cy="{cy - 3}" rx="27.500" ry="26.500" class="bs"/><g {teb}><g transform="translate(0 {cy})">{ich}{tola}{_boglagich(x, y + .5, .8)}</g></g>'
    old = (f'<g transform="translate(0 {cy})"><path d="M-25.800 5C-31 -20 -18 -29.500 0 -29.500C18 -29.500 31 -20 25.800 5C25.300 -5 22 -12 15.500 -17C5 -11 -12 -8.500 -21.300 -11.500C-24 -6.500 -25.300 -1 -25.800 5Z" class="bs"/>'
           '<path d="M-20.500 -15C-15 -21.500 -4 -21.500 8 -26M15.500 -23C20 -20 22.800 -15.500 23.800 -10" class="bsc" stroke-width="1.700" opacity=".8"/></g>')
    return orqa, old


def opa_kalta(cy):
    """Opa: iyakkacha kalta soch, qizil soch tasmasi."""
    orqa = f'<path transform="translate(0 {cy})" d="M-27.500 -4C-31 -33 31 -33 27.500 -4C30 8 31 18 28 26C18 30.500 -18 30.500 -28 26C-31 18 -30 8 -27.500 -4Z" class="bs"/>'
    yon = ''.join(f'<path d="M{z * 25.500} -13C{z * 30.500} 0 {z * 31.500} 17 {z * 28} 26C{z * 25} 28 {z * 22.500} 26.500 {z * 22} 24C{z * 24.500} 12 {z * 24.500} 0 {z * 21} -11Z" class="bs"/>' for z in (-1, 1))
    old = (f'<g transform="translate(0 {cy})">{yon}<path d="M-25.800 2C-31 -20 -18 -29.500 0 -29.500C18 -29.500 31 -20 25.800 2C24.800 -3 23.800 -6.500 22 -9.500C9 -6.500 -9 -6.500 -22 -9.500C-23.800 -6.500 -24.800 -3 -25.800 2Z" class="bs"/>'
           '<path d="M-10 -9C-10.500 -13 -9.500 -16 -8 -18.500M2 -8.500C1.500 -12 2 -15 3 -18M13 -9.500C13.500 -13 13 -16 12 -18.500" class="bsc" stroke-width="1.500" opacity=".7"/>'
           + yol('M-27.200 -11C-22 -26 22 -26 27.200 -11L26 -15.500C20.500 -29.500 -20.500 -29.500 -26 -15.500Z', ANOR, .4) + _boglagich(16.5, -24, .95) + '</g>')
    return orqa, old


def kokil_soch(sahna, cy, ry, rx=27, k=1):
    """0–1 yosh: mayin soch va tepada jingalak."""
    t = cy - ry
    s = sahna.tirik({0: T('rotate(-7deg)'), 50: T('rotate(8deg)'), 100: T('rotate(-7deg)')}, 2.7, nuqta=(0, t + 2))
    return (f'<path d="M{-rx} {cy - 1}C{-rx} {cy - ry * .82:.1f} {-rx * .58:.1f} {t} 0 {t}C{rx * .58:.1f} {t} {rx} {cy - ry * .82:.1f} {rx} {cy - 1}Q0 {cy - 9} {-rx} {cy - 1}Z" fill="url(#mg)"/>'
            f'<g {s}><path d="M-6.5 {t + 3}C-8 {t - 7} -2 {t - 13} 6 {t - 11.5}C2 {t - 9.5} 1.5 {t - 6} 5.5 {t - 4.500}C9.5 {t - 3} 9 {t + 1} 7.5 {t + 3.200}C3 {t + .5} -2 {t + .5} -6.5 {t + 3}Z" class="bs"/></g>')


def kalta_soch(sahna, cy, turi='kichik'):
    """1 yoshdan: kalta soch, tepada tutam."""
    s = sahna.tirik({0: T('rotate(-6deg)'), 50: T('rotate(7deg)'), 100: T('rotate(-6deg)')}, 2.9, nuqta=(1, -27))
    if turi == 'katta':
        d = 'M-25.6 4C-30.5 -20 -17 -30 0 -30C19 -30 30.5 -19 25.6 4C25 -6 22 -12 18 -15.5C8 -12 -8 -13.5 -15.5 -18C-20.5 -13 -24.6 -6 -25.6 4Z'
    else:
        d = 'M-26.6 4C-31 -20 -16 -29 1 -28.8C18 -28.6 31 -19 26.6 4C25.5 -6 22 -11.5 17 -15C11 -10.5 1 -11 -4.5 -17C-9 -11 -20.5 -9.5 -26.6 4Z'
    return (f'<g transform="translate(0 {cy})"><g {s}><path d="M-3 -27C-5 -35 1.5 -39.5 8 -36.5C4 -35.5 3 -31 5.5 -27Z" class="bs"/></g><path d="{d}" class="bs"/>'
            f'<path d="M-20.5 -13C-17.5 -19.5 -11 -23.5 -4 -24.5M8 -25C15 -23.5 20 -18.5 22 -12.5" class="bsc" stroke-width="1.7" opacity=".8"/></g>')


def yuz(o, st):
    """Yuz qatlamlari (kelib chiqishi: koʻzlar oʻrtasi). st(nom) — qatlam uslubi."""
    e = o.KOZ_DX
    tur = o.YUZ_TURI
    ona, buvi = tur == 'ona', tur == 'buvi'
    ota = tur == 'ota' or buvi      # katta odam yuzi: oʻlchamlar bir xil
    kk = o.sk * o.BOSH_K
    q = max(0.8, min(1.15, 1 / kk ** 0.35))         # kichik qahramonda chiziq juda ingichka boʻlib qolmasin
    my = 0 if ona else (0.5 if ota else -1.5)
    c = f'fill="none" stroke="{CHIZIQ}" stroke-linecap="round" stroke-linejoin="round"'
    rx, ry = (3.4, 4.7) if ona else (3.2, 4.3) if ota else (4, 5.2)
    ycx = 14.8 if ona else 15.5 if ota else 17.5
    qs = f'class="sc" style="stroke:{_Q["buvi_sochi"]["soya"]}"' if buvi else 'class="sc" style="stroke:var(--s)"' if (ona or ota) else 'class="bsc" style="stroke:var(--bs)"'
    qe = (2.5 if ota else 1.8) * q
    qosh = lambda f: ''.join(f(z) for z in (-1, 1))
    q1 = qosh(lambda z: f'M{z * (e - 4.4):.1f} -10.8Q{z * (e + .6):.1f} -14 {z * (e + 4.8):.1f} -10')
    qx = qosh(lambda z: f'M{z * (e - 4.4):.1f} -14Q{z * (e - .5):.1f} -11.5 {z * (e + 4.6):.1f} -9.2')
    kiprik = qosh(lambda z: f'M{z * (e - 4):.1f} -3.2C{z * (e - 1.5):.1f} -6.6 {z * (e + 3):.1f} -6.2 {z * (e + 4.4):.1f} -1.6L{z * (e + 6.8):.1f} -3.6') if ona else ''
    koz = ''.join(f'<ellipse cx="{z * e}" cy="0" rx="{rx}" ry="{ry}" fill="{KOZ}"/><circle cx="{z * e - 1.1:.1f}" cy="-1.9" r="1.45" fill="#fff"/><circle cx="{z * e + 1.2:.1f}" cy="1.9" r=".7" fill="#fff" opacity=".75"/>' for z in (-1, 1))
    if ona:
        koz += f'<path d="{kiprik}" {c} stroke-width="{1.5 * q:.2f}"/>'
    kul = qosh(lambda z: f'M{z * e - 4.6:.1f} 1.6Q{z * e} -5 {z * e + 4.6:.1f} 1.6')
    kul_k = qosh(lambda z: f'M{z * (e + 4.4):.1f} 1.2L{z * (e + 6.6):.1f} -.4') if ona else ''
    yum = qosh(lambda z: f'M{z * e - 4.8:.1f} -.6Q{z * e} 3.8 {z * e + 4.8:.1f} -.6')
    yum_k = qosh(lambda z: f'M{z * (e - 2):.1f} 1.1l{-z * .5:.1f} 2.5M{z * (e + 1.4):.1f} 1.3l{z * .6:.1f} 2.5M{z * (e + 4.2):.1f} 0l{z * 1.8:.1f} 1.9')
    lab = 'class="lc"'
    if ona:
        kulgi = '<path d="M-6 11.6Q0 14 6 11.6Q0 19 -6 11.6Z" class="l" stroke="#C9545A" stroke-width=".9" stroke-linejoin="round"/>'
    else:
        kulgi = f'<path d="M-5.5 {11.8 + my}Q0 {17.4 + my} 5.5 {11.8 + my}" {lab} stroke-width="{2.3 * q:.2f}"/>'
    tish = f'<path d="M-5.2 {11.3 + my}Q0 {12.6 + my} 5.2 {11.3 + my}L4.5 {13.2 + my}Q0 {14.3 + my} -4.5 {13.2 + my}Z" fill="#fff"/>' if (ona or ota) else ''
    ochiq = (f'<path d="M-6.8 {10.6 + my}Q0 {12.1 + my} 6.8 {10.6 + my}C6.7 {17 + my} 3.8 {20.3 + my} 0 {20.3 + my}C-3.8 {20.3 + my} -6.7 {17 + my} -6.8 {10.6 + my}Z" fill="#A93A45"/>'
             f'<path d="M-4.3 {17.9 + my}Q0 {14.6 + my} 4.3 {17.9 + my}Q2.5 {20.3 + my} 0 {20.3 + my}Q-2.5 {20.3 + my} -4.3 {17.9 + my}Z" fill="#EE8E86"/>{tish}')
    mmm = ''
    if 'ogiz_mmm' in o._q:
        mmm = f'<g {st("ogiz_mmm")}><path d="M-5 {13.4 + my}Q-2.5 {11.8 + my} 0 {13 + my}Q2.5 {11.8 + my} 5 {13.4 + my}Q0 {16.4 + my} -5 {13.4 + my}Z" class="l"/></g>'
    til = ''
    if 'ogiz_til' in o._q:
        til = (f'<g {st("ogiz_til")}><path d="M-6.5 {11.6 + my}Q0 {16 + my} 6.5 {11.6 + my}" {lab} stroke-width="{2.3 * q:.2f}"/>'
               f'<path d="M-3.4 {14 + my}Q-3.8 {21.5 + my} 0 {21.5 + my}Q3.8 {21.5 + my} 3.4 {14 + my}Z" fill="#EE8E86"/></g>')
    qatlam = lambda nom, ich: f'<g {st(nom)}>{ich}</g>'
    qis = o._qis or o.s.tirik({0: T('none'), 92.5: T('none'), 95: T('scaleY(.08)'), 98: T('none'), 100: T('none')}, 3.7)
    yq = lambda nom: nom in o._q
    nat = f'<ellipse cx="{-ycx}" cy="9" rx="7.6" ry="5.8" class="y"/><ellipse cx="{ycx}" cy="9" rx="7.6" ry="5.8" class="y"/>'
    nat += f'<path d="M-1.9 {6.2 if ona or ota else 5.200}Q0 {7.9 if ona or ota else 6.900} 1.9 {6.2 if ona or ota else 5.200}" class="tc" stroke-width="{1.6 * q:.2f}"/>'
    nat += qatlam('qosh', f'<path d="{q1}" {qs} stroke-width="{qe:.2f}"/>')
    if yq('qosh_baland'):
        nat += qatlam('qosh_baland', f'<path d="{q1}" {qs} stroke-width="{qe:.2f}" transform="translate(0 -3.5)"/>')
    if yq('qosh_xafa'):
        nat += qatlam('qosh_xafa', f'<path d="{qx}" {qs} stroke-width="{qe:.2f}"/>')
    nat += qatlam('koz_ochiq', f'<g {qis}>{koz}</g>')
    if yq('koz_kulgi'):
        nat += qatlam('koz_kulgi', f'<path d="{kul}" {c} stroke-width="{2.5 * q:.2f}"/>' + (f'<path d="{kul_k}" {c} stroke-width="{1.4 * q:.2f}"/>' if ona else ''))
    if yq('koz_yumuq'):
        nat += qatlam('koz_yumuq', f'<path d="{yum}" {c} stroke-width="{2.2 * q:.2f}"/><path d="{yum_k}" {c} stroke-width="{1.3 * q:.2f}"/>')
    nat += qatlam('ogiz', kulgi)
    if yq('ogiz_ochiq'):
        nat += qatlam('ogiz_ochiq', ochiq)
    if yq('ogiz_o'):
        nat += qatlam('ogiz_o', f'<ellipse cx="0" cy="{15 + my}" rx="3.5" ry="4.3" fill="#A93A45"/>')
    if yq('ogiz_xafa'):
        nat += qatlam('ogiz_xafa', f'<path d="M-5.2 {16.8 + my}Q0 {12 + my} 5.2 {16.8 + my}" {lab} stroke-width="{2.3 * q:.2f}"/>')
    return nat + til + mmm
