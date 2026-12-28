"""Qahramon shakllari: toraygan qoʻl-oyoq, barmoqli kaft, yuz, soch. Ranglar korinish.py sinflaridan."""
from .asos import BOLA_LIBOSI, ONA_LIBOSI, TERI, T, n
from .uslub import soya_rangi

KOZ = '#38222A'
CHIZIQ = '#43241D'


def boya(rang):
    """Rang -> (toʻldirish, soya chizigʻi). Ona va bola libosi koʻrinish (skin) bilan almashadi, qolgani oʻz rangida."""
    if rang == ONA_LIBOSI:
        return 'class="ol"', 'class="ol2"'
    if rang == BOLA_LIBOSI:
        return 'class="bl"', 'class="bl2"'
    if rang == TERI:
        return 'class="tt"', 'class="tc"'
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
    uch3 = st[2] if len(st) > 2 else ''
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
    sirga = lambda z: sahna.tirik({0: T('rotate(-9deg)'), 50: T('rotate(9deg)'), 100: T('rotate(-9deg)')}, 2.1, nuqta=(z * 24, -126), kech=0)
    quloq = ''.join(f'<ellipse cx="{z * 23.2}" cy="-130.5" rx="3.9" ry="5.2" class="tt"/><path d="M{z * 24.4} -133Q{z * 22.4} -130.5 {z * 24} -128" class="tc" stroke-width="1.1"/>'
                    f'<g {sirga(z)}><circle cx="{z * 24}" cy="-122.3" r="2.4" fill="#F8C758"/></g>' for z in (-1, 1))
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
            f'<g class="s-turmak s-uzun">{quloq}</g>'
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
    ona, ota = tur == 'ona', tur == 'ota'
    kk = o.sk * o.BOSH_K
    q = max(0.8, min(1.15, 1 / kk ** 0.35))         # kichik qahramonda chiziq juda ingichka boʻlib qolmasin
    my = 0 if ona else (0.5 if ota else -1.5)
    c = f'fill="none" stroke="{CHIZIQ}" stroke-linecap="round" stroke-linejoin="round"'
    rx, ry = (3.4, 4.7) if ona else (3.2, 4.3) if ota else (4, 5.2)
    ycx = 14.8 if ona else 15.5 if ota else 17.5
    qs = 'class="sc" style="stroke:var(--s)"' if (ona or ota) else 'class="bsc" style="stroke:var(--bs)"'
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
