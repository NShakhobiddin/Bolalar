"""Koʻrinish (skin): qahramonlar rangi CSS oʻzgaruvchilarida, soch va jins turlari esa rasm ichida yashirin turadi.

Har SVG da `/*k*/ ... /**/` orasidagi boʻlak faqat koʻrinishni belgilaydi. Ilova shu boʻlakni almashtiradi
(ilova/src/qahramon.ts), chizma va harakat oʻzgarmaydi. Ranglar: dizayn/tokens.json, «qahramon» va «rasm».
Sinflar: ol — ona libosi, bl — bola, dl — ota, vl — buvi, pl — opa libosi, t — teri, s — ona va ota sochi,
bs — bolalar sochi, rl — ona roʻmoli, br — buvi roʻmoli; s- (ona sochi), j- (bola jinsi), d- (ota), p- (opa sochi) —
bittasi koʻrinadigan qatlamlar.
"""
import re

from .asos import _T

_Q, _R = _T['qahramon'], _T['rasm']
SOCHLAR = ('turmak', 'uzun', 'romol')
JINSLAR = ('ogil', 'qiz')
# Tanlov -> (sinf harfi, qatlamlar). Birinchisi asosiy.
QATLAM = {'soch': ('s', SOCHLAR), 'jins': ('j', JINSLAR), 'ota_soch': ('d', ('soch', 'soqol', 'doppi')), 'opa_soch': ('p', ('kokil', 'orim', 'kalta'))}


def koylak(k):
    return {'--ol': k['asosiy'], '--ol2': k['soya'], '--on1': k['naqsh'], '--on2': k['naqsh_ichi'], '--onk': k['naqsh_kuchi'], '--oh': k['hoshiya']}


def _ozgaruvchi(*nomlar):
    return lambda k: dict(zip(nomlar, k.values()))


# Rang tanlovi -> token qatorini CSS oʻzgaruvchilariga aylantiradi
RANG = {'koylak': koylak, 'kiyim': _ozgaruvchi('--bl', '--bl2'), 'ota_koylak': _ozgaruvchi('--dl', '--dl2'),
        'buvi_romol': _ozgaruvchi('--br', '--br2', '--br3', '--br4'), 'buvi_koylak': _ozgaruvchi('--vl', '--vl2', '--vl3'),
        'opa_koylak': _ozgaruvchi('--pl', '--pl2')}


def _asosiy():
    s, b, r, t = _Q['ona_sochi'], _Q['bola_sochi'], _Q['romol'], _Q['teri']
    birinchi = {k: v for nom, f in RANG.items() for k, v in f(next(iter(_Q[nom].values()))).items()}
    assert _Q['koylak']['nastarin']['asosiy'] == _R['ona_libosi'] and _Q['kiyim']['marjon']['asosiy'] == _R['bola_libosi'], 'tokens.json: asosiy libos rangi'
    return {'--fo': _Q['fon_zichligi']['kun'], **birinchi, '--bh': _Q['yoqacha'],
            '--s': s['asosiy'], '--s2': s['soya'], '--s3': s['yogdu'], '--bs': b['asosiy'], '--bs2': b['soya'], '--bs3': b['yogdu'],
            '--rl': r['asosiy'], '--rl2': r['soya'], '--rl3': r['hoshiya'],
            '--t': _R['teri'], '--t2': t['soya'], '--t3': t['yogdu'], '--y': t['yonoq'], '--l': t['lab']}


ASOSIY = _asosiy()


def _ikat():
    return ''.join(
        f'<g transform="translate({x} {y})"><path d="M0-8l1.4 2-.4 1 1.8 1.7-.4 1.4 1.4 2.4-1.4 2.4.4 1.4-1.8 1.7.4 1L0 9l-1.4-2 .4-1-1.8-1.7.4-1.4-1.4-2.4 1.4-2.4-.4-1.4 1.8-1.7-.4-1z" fill="var(--on1)" opacity=".62"/>'
        f'<path d="M0-3.9l1.7 4.4L0 4.9l-1.7-4.4z" fill="var(--on2)" opacity=".8"/></g>' for x, y in ((4.7, 6.1), (14, 18.3), (4.7, 30.5), (14, -6.1)))


def _gul(x, y, k=1):
    """Mayda gul: besh yaproq, oʻrtasi alohida rang (buvi roʻmoli)."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0-3.6a1.7 1.7 0 1 1 .01 0M3.4-1.1a1.7 1.7 0 1 1 .01 0M2.1 2.9a1.7 1.7 0 1 1 .01 0M-2.1 2.9a1.7 1.7 0 1 1 .01 0M-3.4-1.1a1.7 1.7 0 1 1 .01 0" '
            f'transform="translate(0 1.7)" style="fill:var(--br3)"/><circle cy=".4" r="1.2" style="fill:var(--br4)"/></g>')


def _barg(x, y, a):
    return f'<path transform="translate({x} {y}) rotate({a})" d="M0-3.4C2-1.4 2 1.4 0 3.4C-2 1.4-2-1.4 0-3.4Z"/>'


# Gradiyent va naqshlar: rasmga faqat ishlatilgani yoziladi
DEFS = {
    'ol': f'<pattern id="ol" width="18.6" height="24.4" patternUnits="userSpaceOnUse" patternTransform="rotate(6)"><rect width="19" height="25" style="fill:var(--ol)"/><g style="opacity:var(--onk)">{_ikat()}</g></pattern>',
    'os': '<linearGradient id="os" x1="0" y1="0" x2="1" y2=".35"><stop offset=".1" style="stop-color:var(--ol2);stop-opacity:0"/><stop offset="1" style="stop-color:var(--ol2);stop-opacity:.62"/></linearGradient>',
    'oe': '<linearGradient id="oe" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" style="stop-color:var(--ol2);stop-opacity:0"/><stop offset="1" style="stop-color:var(--ol2);stop-opacity:.5"/></linearGradient>',
    'sy': '<linearGradient id="sy" x1="0" y1="0" x2="1" y2=".4"><stop offset=".2" stop-color="#2B1B4A" stop-opacity="0"/><stop offset="1" stop-color="#2B1B4A" stop-opacity=".2"/></linearGradient>',
    'bl': '<linearGradient id="bl" x1="0" y1="0" x2=".7" y2="1"><stop offset=".3" style="stop-color:var(--bl)"/><stop offset="1" style="stop-color:var(--bl2)"/></linearGradient>',
    'dl': '<linearGradient id="dl" x1="0" y1="0" x2=".8" y2="1"><stop offset=".25" style="stop-color:var(--dl)"/><stop offset="1" style="stop-color:var(--dl2)"/></linearGradient>',
    'pl': '<linearGradient id="pl" x1="0" y1="0" x2=".7" y2="1"><stop offset=".3" style="stop-color:var(--pl)"/><stop offset="1" style="stop-color:var(--pl2)"/></linearGradient>',
    'vl': f'<pattern id="vl" width="17" height="19" patternUnits="userSpaceOnUse" patternTransform="rotate(8)"><rect width="18" height="20" style="fill:var(--vl)"/><g style="fill:var(--vl3)" opacity=".7">{_barg(4, 5, 30)}{_barg(7.4, 4.4, -35)}{_barg(12.5, 14.5, -30)}{_barg(15.9, 13.9, 35)}</g></pattern>',
    'vs': '<linearGradient id="vs" x1="0" y1="0" x2="1" y2=".35"><stop offset=".1" style="stop-color:var(--vl2);stop-opacity:0"/><stop offset="1" style="stop-color:var(--vl2);stop-opacity:.6"/></linearGradient>',
    'br': f'<pattern id="br" width="19" height="21" patternUnits="userSpaceOnUse"><rect width="20" height="22" style="fill:var(--br)"/>{_gul(5, 6)}{_gul(14.5, 16.5, .8)}</pattern>',
    't': '<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--t3)"/><stop offset=".75" style="stop-color:var(--t)"/></linearGradient>',
    'sg': '<linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--s3)"/><stop offset=".45" style="stop-color:var(--s)"/><stop offset="1" style="stop-color:var(--s2)"/></linearGradient>',
    'bg': '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--bs3)"/><stop offset=".4" style="stop-color:var(--bs)"/><stop offset="1" style="stop-color:var(--bs2)"/></linearGradient>',
    'mg': '<linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--bs);stop-opacity:.42"/><stop offset=".45" style="stop-color:var(--bs);stop-opacity:.16"/><stop offset="1" style="stop-color:var(--bs);stop-opacity:0"/></linearGradient>',
    'rg': '<linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset=".3" style="stop-color:var(--rl)"/><stop offset="1" style="stop-color:var(--rl2)"/></linearGradient>',
    'y': '<radialGradient id="y"><stop offset="0" style="stop-color:var(--y);stop-opacity:.62"/><stop offset="1" style="stop-color:var(--y);stop-opacity:0"/></radialGradient>',
}
TOLA = {'dl': 'url(#dl)', 'pl': 'url(#pl)', 'vl': 'url(#vl)', 'vs': 'url(#vs)', 'vq': 'var(--vl2)', 'br': 'url(#br)',
        'ol': 'url(#ol)', 'os': 'url(#os)', 'oe': 'url(#oe)', 'bl': 'url(#bl)', 'blt': 'var(--bl)', 't': 'url(#t)', 'tt': 'var(--t)', 't2': 'var(--t2)',
        's': 'url(#sg)', 'bs': 'url(#bg)', 'rl': 'url(#rg)', 'oh': 'var(--oh)', 'bh': 'var(--bh)', 'y': 'url(#y)', 'l': 'var(--l)'}
CHIZIQ = {'dl2': '--dl2', 'pl2': '--pl2', 'vl2': '--vl2', 'brc': '--br2', 'ol2': '--ol2', 'bl2': '--bl2', 'tc': '--t2', 'sc': '--s3', 'bsc': '--bs3', 'rc': '--rl2', 'ohc': '--oh', 'lc': '--l'}


def yashirin_css(sinflar=None):
    """Asosiy boʻlmagan qatlamlar yashirin. sinflar berilsa, faqat rasmda borlari yoziladi."""
    nomlar = [f'{harf}-{x}' for harf, turlar in QATLAM.values() for x in turlar[1:]]
    nomlar = [x for x in nomlar if sinflar is None or x in sinflar]
    return ','.join(f'.{x}' for x in nomlar) + '{display:none}' if nomlar else ''


def uslub(ich):
    """Rasmda ishlatilgan sinflar uchun <style> va <defs>."""
    sinflar = {x for m in re.findall(r'class="([^"]+)"', ich) for x in m.split()}
    tola = ''.join(f'.{k}{{fill:{v}}}' for k, v in TOLA.items() if k in sinflar)
    chiz = [k for k in CHIZIQ if k in sinflar]
    if chiz:
        tola += ','.join(f'.{k}' for k in chiz) + '{fill:none;stroke-linecap:round;stroke-linejoin:round}' + ''.join(f'.{k}{{stroke:var({CHIZIQ[k]})}}' for k in chiz)
    defs = ''.join(v for k, v in DEFS.items() if f'url(#{k})' in tola or f'url(#{k})' in ich)
    ozgar = {k: v for k, v in ASOSIY.items() if f'var({k})' in tola + defs + ich}
    css = 'svg{' + ';'.join(f'{a}:{b}' for a, b in ozgar.items()) + '}' + tola + f'/*k*/{yashirin_css(sinflar)}/**/'
    return f'<style>{css}</style>', f'<defs>{defs}</defs>' if defs else ''


def ilova_uchun():
    """dizayn/oyinlar/korinish.json: ilova shu fayldan oʻqiydi."""
    return {'izoh': 'python3 -m skriptlar.oyin_rasm yozadi, qoʻlda tahrirlanmaydi. Manba: dizayn/tokens.json, «qahramon»',
            'qatlam': {nom: {'harf': harf, 'turlar': list(turlar)} for nom, (harf, turlar) in QATLAM.items()},
            'rang': {nom: {n: f(k) for n, k in _Q[nom].items()} for nom, f in RANG.items()},
            'tun': {'--fo': _Q['fon_zichligi']['tun']}}
