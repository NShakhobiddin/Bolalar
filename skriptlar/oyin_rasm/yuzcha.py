"""Kichik yuzlar: gap pufagi, devordagi surat va oila kitobchasi uchun. Sochlar katta qahramonlarnikidan olinadi,
shuning uchun pufakdagi yuz ham tanlangan koʻrinishda chiqadi. (0, 0) — yuz markazi, eni 24 birlik atrofida."""
from .asos import OTA_LIBOSI
from .odamlar import _ikki_jins, _opa_sochi, bant
from .shakl import CHIZIQ, KOZ, ONA_YUZI, OTA_YUZI, bosh_d, buvi_kozoynak, buvi_soch, kokil_soch, ona_soch, ota_soch, yol


class _Tinch:
    """Sahna oʻrnida: kichik yuzda soch tebranmaydi."""

    def tirik(self, *a, **kw):
        return ''


_S = _Tinch()


def _yuz(e, katta, kulgi=False):
    """Koʻzlar oʻrtasiga nisbatan sodda yuz: koʻz, qosh, burun, tabassum, yonoq."""
    c = f'fill="none" stroke="{CHIZIQ}" stroke-linecap="round"'
    og = 12.5 if katta else 11
    koz = (''.join(f'<path d="M{z * e - 4.4} 1.400Q{z * e} -4.400 {z * e + 4.4} 1.400" {c} stroke-width="2.600"/>' for z in (-1, 1)) if kulgi else
           ''.join(f'<ellipse cx="{z * e}" cy="0" rx="3.600" ry="4.700" fill="{KOZ}"/><circle cx="{z * e - 1.1}" cy="-1.700" r="1.300" fill="#fff"/>' for z in (-1, 1)))
    return (''.join(f'<ellipse cx="{z * (15.5 if katta else 17)}" cy="8.500" rx="7" ry="5.400" class="y"/>' for z in (-1, 1)) + koz
            + f'<path d="M-6 {og}Q0 {og + 6} 6 {og}" class="lc" stroke-width="2.600"/>')


def _yigish(k, olcham, cy, orqa, kontur, osti, yuz_, old, koz_y, yoqa=''):
    return (f'<g transform="scale({k})"><g transform="scale({olcham}) translate(0 {-cy})">{yoqa}{orqa}<path d="{kontur}" class="tc" stroke-width="2.600"/>'
            f'<path d="{kontur}" class="t"/><g transform="translate(0 {koz_y})">{osti}{yuz_}</g>{old}</g></g>')


def _yoqacha(libos):
    return yol('M-19 -100C-28 -98 -33 -94 -34 -89H34C33 -94 28 -98 19 -100Z', libos, 1.2)


def ona_yuz(k=1.0):
    _, orqa, old = ona_soch(_S, yotgan=True)
    return _yigish(k, .5, -136, orqa, ONA_YUZI, '', _yuz(9.5, True), old, -130)


def ota_yuz(k=1.0):
    orqa, osti, old = ota_soch()
    # katta qahramonda soqolning ortiqcha chetini yuz qirqib turadi, bu yerda chet yuz konturi boʻylab tugaydi
    osti = osti.replace('M-36 -30L', 'M-24.600 -9L').replace('L36 -30V38H-36Z', 'L24.600 -9C25.500 14 14 24.500 0 24.500C-14 24.500 -25.500 14 -24.600 -9Z')
    return _yigish(k, .44, -137, orqa, OTA_YUZI, osti, _yuz(9.5, True), old, -130, _yoqacha(OTA_LIBOSI))


def buvi_yuz(k=1.0):
    orqa, old = buvi_soch(kalta=True)
    return _yigish(k, .54, -132, orqa, ONA_YUZI, '', _yuz(9.5, True, kulgi=True) + buvi_kozoynak(), old, -130)


def bola_yuz(k=1.0, soch='ogil'):
    """soch: 'ogil' — bosh qahramon bola (jinsi koʻrinishdan), 'qiz' — opa yoki oʻrtoq."""
    orqa, old = _ikki_jins(_S, 0) if soch == 'ogil' else _opa_sochi(_S, 0, kichik=True, orim=2)
    quloq = ''.join(f'<ellipse cx="{z * 26.4}" cy="4" rx="4" ry="5" class="tt"/>' for z in (-1, 1))
    return _yigish(k, .5, 0, orqa + quloq, bosh_d(0, 0, 26, 25), '', _yuz(10.5, False), old, 3)


def chaqaloq_yuz(k=1.0):
    quloq = ''.join(f'<ellipse cx="{z * 26.4}" cy="4" rx="4" ry="5" class="tt"/>' for z in (-1, 1))
    return _yigish(k, .5, 0, quloq, bosh_d(0, 0, 26, 25), '', _yuz(10.5, False), kokil_soch(_S, 0, 25, 26) + bant(0, 25), 3)
