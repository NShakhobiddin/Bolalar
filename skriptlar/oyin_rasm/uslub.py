"""Yumshoq uslub («Hikoya» dizayni): qora kontur oʻrniga har rangning oʻz toʻqroq soyasi.

Sahnalar avvalgidek Siyoh kontur bilan chiziladi (chizma kodi sodda qoladi), `yumshat` esa
faylga yozishdan oldin uni almashtiradi:
- rangli shaklning konturi: shu rangning toʻqroq soyasi, koʻpi bilan 1,2px;
- kapsula (qoʻl, oyoq) ostidagi keng Siyoh chiziq: usti qaysi rangda boʻlsa, shuning soyasi;
- yolgʻiz chiziq (ogʻiz, qosh, tikuv): soch rangi; Siyoh toʻldirish (koʻz, nuqta): toʻq jigarrang.
"""
import colorsys
import re

from .asos import _T

_R = _T['rasm']
INK = _R['siyoh'].upper()
KONTUR = 1.2
OQ_SOYA = _R['oq_soya']


def soya_rangi(h, k=0.86):
    """Rangning toʻqroq soyasi. Oqqa yaqin ranglar kulrang emas, nastarin tusda toʻqlashadi."""
    r, g, b = (int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4))
    if min(r, g, b) > 0.93:
        return OQ_SOYA
    x, y, z = colorsys.rgb_to_hls(r, g, b)
    return '#%02X%02X%02X' % tuple(round(max(0, min(1, v)) * 255) for v in colorsys.hls_to_rgb(x, y * k, z))


def _atr(teg, nom):
    m = re.search(r'\s' + nom + r'="([^"]*)"', teg)
    return m.group(1) if m else None


def _qoy(teg, nom, v):
    return re.sub(r'(\s' + nom + r')="[^"]*"', lambda m: f'{m.group(1)}="{v}"', teg, count=1)


def _rang(v):
    return v if v and v.startswith('#') else None


def yumshat(matn, kontur=KONTUR, chiziq=None, toldirish=None):
    """SVG matnini yumshoq uslubga oʻtkazadi. chiziq, toldirish: yolgʻiz Siyoh oʻrniga ranglar."""
    chiziq, toldirish = chiziq or _R['soch'], toldirish or _R['koz']
    teglar = re.split(r'(<[^>]+>)', matn)
    for i, g in enumerate(teglar):
        if not g.startswith('<') or g.startswith(('</', '<style', '<svg', '<!', '<?')):
            continue
        fill, st = _atr(g, 'fill'), _atr(g, 'stroke')
        if fill and fill.upper() == INK:
            soyami = g.startswith('<ellipse') and float(_atr(g, 'opacity') or 1) <= 0.12
            g = _qoy(g, 'fill', _R['yer_soyasi'] if soyami else toldirish)
        if st and st.upper() == INK:
            w = float(_atr(g, 'stroke-width') or 1)
            if _rang(fill) and fill.upper() != INK:
                g = _qoy(_qoy(g, 'stroke', soya_rangi(fill)), 'stroke-width', f'{min(w, kontur):.2f}'.rstrip('0').rstrip('.'))
            else:
                g = _yolgiz(teglar, i, g, w, kontur, chiziq)
        teglar[i] = g
    return ''.join(teglar)


def _yolgiz(teglar, i, g, w, kontur, chiziq):
    d = _atr(g, 'd')
    if d:
        # kapsula: shu yoʻl rangli chiziq bilan ustidan yana chiziladi
        for j in range(i + 1, min(i + 90, len(teglar))):
            t = teglar[j]
            if t.startswith('<path') and _atr(t, 'd') == d:
                st2 = _atr(t, 'stroke')
                if _rang(st2) and st2.upper() != INK:
                    w2 = float(_atr(t, 'stroke-width') or 1)
                    return _qoy(_qoy(g, 'stroke', soya_rangi(st2)), 'stroke-width', f'{w2 + 1.6 * kontur:.2f}')
                break
        # konturi alohida (ochiq) chizilgan shakl: oldingi toʻldirilgan yoʻlning soyasi
        for j in range(i - 1, max(-1, i - 5), -1):
            t = teglar[j]
            f = _atr(t, 'fill') if t.startswith('<path') else None
            if _rang(f) and (_atr(t, 'd') or '')[:14] == d[:14]:
                return _qoy(_qoy(g, 'stroke', soya_rangi(f)), 'stroke-width', f'{min(w, kontur):.2f}')
    return _qoy(g, 'stroke', chiziq)
