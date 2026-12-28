"""Koʻrinish (skin): qahramonlar rangi CSS oʻzgaruvchilarida, soch va jins turlari esa rasm ichida yashirin turadi.

Har SVG da `/*k*/ ... /**/` orasidagi boʻlak faqat koʻrinishni belgilaydi. Ilova shu boʻlakni almashtiradi
(ilova/src/qahramon.ts), chizma va harakat oʻzgarmaydi. Ranglar: dizayn/tokens.json, «qahramon» va «rasm».
Sinflar: ol — ona libosi, bl — bola libosi, t — teri, s — ona sochi, bs — bola sochi, rl — roʻmol;
s-<soch>, j-<jins> — bittasi koʻrinadigan qatlamlar.
"""
import re

from .asos import _T

_Q, _R = _T['qahramon'], _T['rasm']
SOCHLAR = ('turmak', 'uzun', 'romol')
JINSLAR = ('ogil', 'qiz')


def koylak(k):
    return {'--ol': k['asosiy'], '--ol2': k['soya'], '--on1': k['naqsh'], '--on2': k['naqsh_ichi'], '--onk': k['naqsh_kuchi'], '--oh': k['hoshiya']}


def kiyim(k):
    return {'--bl': k['asosiy'], '--bl2': k['soya']}


def _asosiy():
    s, b, r, t = _Q['ona_sochi'], _Q['bola_sochi'], _Q['romol'], _Q['teri']
    assert _Q['koylak']['nastarin']['asosiy'] == _R['ona_libosi'] and _Q['kiyim']['marjon']['asosiy'] == _R['bola_libosi'], 'tokens.json: asosiy libos rangi'
    return {'--fo': _Q['fon_zichligi']['kun'], **koylak(_Q['koylak']['nastarin']), **kiyim(_Q['kiyim']['marjon']), '--bh': _Q['yoqacha'],
            '--s': s['asosiy'], '--s2': s['soya'], '--s3': s['yogdu'], '--bs': b['asosiy'], '--bs2': b['soya'], '--bs3': b['yogdu'],
            '--rl': r['asosiy'], '--rl2': r['soya'], '--rl3': r['hoshiya'],
            '--t': _R['teri'], '--t2': t['soya'], '--t3': t['yogdu'], '--y': t['yonoq'], '--l': t['lab']}


ASOSIY = _asosiy()


def _ikat():
    return ''.join(
        f'<g transform="translate({x} {y})"><path d="M0-8l1.4 2-.4 1 1.8 1.7-.4 1.4 1.4 2.4-1.4 2.4.4 1.4-1.8 1.7.4 1L0 9l-1.4-2 .4-1-1.8-1.7.4-1.4-1.4-2.4 1.4-2.4-.4-1.4 1.8-1.7-.4-1z" fill="var(--on1)" opacity=".62"/>'
        f'<path d="M0-3.9l1.7 4.4L0 4.9l-1.7-4.4z" fill="var(--on2)" opacity=".8"/></g>' for x, y in ((4.7, 6.1), (14, 18.3), (4.7, 30.5), (14, -6.1)))


# Gradiyent va naqshlar: rasmga faqat ishlatilgani yoziladi
DEFS = {
    'ol': f'<pattern id="ol" width="18.6" height="24.4" patternUnits="userSpaceOnUse" patternTransform="rotate(6)"><rect width="19" height="25" style="fill:var(--ol)"/><g style="opacity:var(--onk)">{_ikat()}</g></pattern>',
    'os': '<linearGradient id="os" x1="0" y1="0" x2="1" y2=".35"><stop offset=".1" style="stop-color:var(--ol2);stop-opacity:0"/><stop offset="1" style="stop-color:var(--ol2);stop-opacity:.62"/></linearGradient>',
    'oe': '<linearGradient id="oe" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" style="stop-color:var(--ol2);stop-opacity:0"/><stop offset="1" style="stop-color:var(--ol2);stop-opacity:.5"/></linearGradient>',
    'sy': '<linearGradient id="sy" x1="0" y1="0" x2="1" y2=".4"><stop offset=".2" stop-color="#2B1B4A" stop-opacity="0"/><stop offset="1" stop-color="#2B1B4A" stop-opacity=".2"/></linearGradient>',
    'bl': '<linearGradient id="bl" x1="0" y1="0" x2=".7" y2="1"><stop offset=".3" style="stop-color:var(--bl)"/><stop offset="1" style="stop-color:var(--bl2)"/></linearGradient>',
    't': '<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--t3)"/><stop offset=".75" style="stop-color:var(--t)"/></linearGradient>',
    'sg': '<linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--s3)"/><stop offset=".45" style="stop-color:var(--s)"/><stop offset="1" style="stop-color:var(--s2)"/></linearGradient>',
    'bg': '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--bs3)"/><stop offset=".4" style="stop-color:var(--bs)"/><stop offset="1" style="stop-color:var(--bs2)"/></linearGradient>',
    'mg': '<linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--bs);stop-opacity:.42"/><stop offset=".45" style="stop-color:var(--bs);stop-opacity:.16"/><stop offset="1" style="stop-color:var(--bs);stop-opacity:0"/></linearGradient>',
    'rg': '<linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset=".3" style="stop-color:var(--rl)"/><stop offset="1" style="stop-color:var(--rl2)"/></linearGradient>',
    'y': '<radialGradient id="y"><stop offset="0" style="stop-color:var(--y);stop-opacity:.62"/><stop offset="1" style="stop-color:var(--y);stop-opacity:0"/></radialGradient>',
}
TOLA = {'ol': 'url(#ol)', 'os': 'url(#os)', 'oe': 'url(#oe)', 'bl': 'url(#bl)', 'blt': 'var(--bl)', 't': 'url(#t)', 'tt': 'var(--t)', 't2': 'var(--t2)',
        's': 'url(#sg)', 'bs': 'url(#bg)', 'rl': 'url(#rg)', 'oh': 'var(--oh)', 'bh': 'var(--bh)', 'y': 'url(#y)', 'l': 'var(--l)'}
CHIZIQ = {'ol2': '--ol2', 'bl2': '--bl2', 'tc': '--t2', 'sc': '--s3', 'bsc': '--bs3', 'rc': '--rl2', 'ohc': '--oh', 'lc': '--l'}


def yashirin_css(soch='turmak', jins='ogil'):
    """Tanlanmagan soch va jins qatlamlari."""
    return ','.join([f'.s-{x}' for x in SOCHLAR if x != soch] + [f'.j-{x}' for x in JINSLAR if x != jins]) + '{display:none}'


def uslub(ich):
    """Rasmda ishlatilgan sinflar uchun <style> va <defs>."""
    sinflar = {x for m in re.findall(r'class="([^"]+)"', ich) for x in m.split()}
    tola = ''.join(f'.{k}{{fill:{v}}}' for k, v in TOLA.items() if k in sinflar)
    chiz = [k for k in CHIZIQ if k in sinflar]
    if chiz:
        tola += ','.join(f'.{k}' for k in chiz) + '{fill:none;stroke-linecap:round;stroke-linejoin:round}' + ''.join(f'.{k}{{stroke:var({CHIZIQ[k]})}}' for k in chiz)
    defs = ''.join(v for k, v in DEFS.items() if f'url(#{k})' in tola or f'url(#{k})' in ich)
    ozgar = {k: v for k, v in ASOSIY.items() if f'var({k})' in tola + defs + ich}
    css = 'svg{' + ';'.join(f'{a}:{b}' for a, b in ozgar.items()) + '}' + tola + f'/*k*/{yashirin_css()}/**/'
    return f'<style>{css}</style>', f'<defs>{defs}</defs>' if defs else ''


def ilova_uchun():
    """dizayn/oyinlar/korinish.json: ilova shu fayldan oʻqiydi."""
    return {'izoh': 'python3 -m skriptlar.oyin_rasm yozadi, qoʻlda tahrirlanmaydi. Manba: dizayn/tokens.json, «qahramon»',
            'soch': list(SOCHLAR), 'jins': list(JINSLAR),
            'koylak': {n: koylak(k) for n, k in _Q['koylak'].items()}, 'kiyim': {n: kiyim(k) for n, k in _Q['kiyim'].items()},
            'tun': {'--fo': _Q['fon_zichligi']['tun']}}
