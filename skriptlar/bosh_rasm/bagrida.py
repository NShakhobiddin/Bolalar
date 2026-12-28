"""Oʻtirgan bola polaponni bagʻriga bosgan (300x330). Kiyimi va jinsi tanlangan koʻrinishdan."""
from .polapon import polapon
from .quchoq import bola_boshi, chiziq, yoy


def _oyoq(z):
    return (f'<g transform="translate(150 0) scale({z} 1)">' + yoy('M58 262C84 262 104 272 112 284', 44, 'var(--bl2)') + yoy('M58 261C84 261 104 271 112 283', 40, 'var(--bl)')
            + '<ellipse cx="118" cy="284" rx="19" ry="25" class="tt" transform="rotate(-18 118 284)"/>' + chiziq('M110 268Q114 262 120 262', 2.4, 'tc')
            + '<ellipse cx="119" cy="289" rx="9" ry="12" class="t2" opacity=".5" transform="rotate(-18 119 289)"/></g>')


def _qol(z):
    """Polaponni quchgan qoʻl: yeng, manjet, barmoqlari polapon qorni ustida."""
    return (f'<g transform="translate(150 0) scale({z} 1)">' + yoy('M62 190C84 214 78 246 40 258', 35, 'var(--bl2)') + yoy('M61 189C82 213 76 244 40 256', 31, 'var(--bl)')
            + ''.join(yoy(d, 10.5, 'var(--t2)') for d in ('M36 247L17 246', 'M36 255L13 255.500', 'M36 263L16 264.500'))
            + '<path d="M44 240C34 239 26 241 25 247L25 264C26 271 36 272 44 271Z" class="tt"/>'
            + ''.join(yoy(d, 8, 'var(--t)') for d in ('M36 247L17 246', 'M36 255L13 255.500', 'M36 263L16 264.500'))
            + yoy('M45 239L44 273', 5.5, 'var(--bh)') + '</g>')


def bagrida(pre='b'):
    j = pre + 'j'
    s = '<ellipse cx="150" cy="312" rx="112" ry="11" fill="#3B2A55" opacity=".13"/>'
    s += '<path d="M92 170C76 206 70 252 80 290C96 312 204 312 220 290C230 252 224 206 208 170C190 152 110 152 92 170Z" class="bl"/>'
    s += yoy('M116 162Q150 186 184 162', 7, 'var(--bh)')
    s += _oyoq(-1) + _oyoq(1)
    s += f'<g transform="translate(-1 -112)">{bola_boshi("rotate(-5 150 240)", ochiq=True)}</g>'
    s += (f'<g transform="translate(84 172) scale(.6)">{polapon(j, "quchoq").split("<path d=" + chr(34) + "M110 178C92")[0]}'
          f'<ellipse cx="70" cy="102" rx="16" ry="11" fill="url(#{j}y)"/><ellipse cx="150" cy="102" rx="16" ry="11" fill="url(#{j}y)"/>'
          '<path d="M75 88Q85 77 95 88M125 88Q135 77 145 88" stroke="#33211B" stroke-width="5" fill="none" stroke-linecap="round"/>'
          '<path d="M98 95Q110 84 122 95Q119 99 110 99.500Q101 99 98 95Z" fill="#F08A3C"/><path d="M100.500 98Q110 102 119.500 98Q116 109 110 109Q104 109 100.500 98Z" fill="#D86A28"/></g>')
    return s + _qol(-1) + _qol(1)
