"""Oʻyin rasmlari asosi: ranglar (dizayn/tokens.json dan), sahna, animatsiya, boʻgʻinlar hisobi.

Har rasm bitta SVG fayl: 330x290 maydon, tekis rang. Bu yerda kontur 2,5px Siyoh bilan
chiziladi, yozishdan oldin uslub.py uni har rangning oʻz soyasiga almashtiradi. Harakat CSS
keyframes bilan beriladi; har elementning inline `transform`/`opacity` qiymati kalit poza
hisoblanadi: <style> olib tashlansa (animatsiyani kamaytirish rejimi) aynan shu poza qoladi.
"""
import json
import os
import sys
import math
from pathlib import Path

ILDIZ = Path(__file__).resolve().parents[2]
_T = json.loads((ILDIZ / 'dizayn' / 'tokens.json').read_text(encoding='utf-8'))

_R = _T['rasm']
SIYOH = _R['siyoh']
SOCH = _R['soch']
BELGI = _R['belgi']         # ovoz, nota, yoʻnalish, uyqu: ishora chiziqlari
OQ = _R['oq']
KULRANG = _R['kulrang']
KULRANG_OCH = _R['kulrang_och']
QUYOSH = _R['quyosh']
QUYOSH_OCH = _R['quyosh_och']
ANOR = _R['anor']
PUSHTI = _R['pushti']
TERI = _R['teri']
ONA_LIBOSI = _R['ona_libosi']
BOLA_LIBOSI = _R['bola_libosi']
TANA, AQL, QALB, JAMIYAT, MUHIT = (_R[k]['asosiy'] for k in ('tana', 'aql', 'qalb', 'jamiyat', 'muhit'))
TANA_FON, AQL_FON, QALB_FON, JAMIYAT_FON, MUHIT_FON = (_R[k]['fon'] for k in ('tana', 'aql', 'qalb', 'jamiyat', 'muhit'))
TOPCHA, KUBIK, YURAKCHA, EGIZAK, UYCHA = (_R[k]['qahramon'] for k in ('tana', 'aql', 'qalb', 'jamiyat', 'muhit'))

ENI, BOYI, YER = 330, 290, 262
KONTUR = 2.5
UCHQUN = 'M0 -9 L2.4 -2.4 L9 0 L2.4 2.4 L0 9 L-2.4 2.4 L-9 0 L-2.4 -2.4 Z'


def T(v):
    return f'transform:{v}'


def O(v):
    return f'opacity:{v:g}'


def n(v):
    """Sonni qisqa yozadi: 12.50 -> 12.5."""
    return f'{v:.2f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v)


class Sahna:
    """Bitta rasm. `harakat` elementning style atributini qaytaradi va kadrlarni yigʻadi."""

    def __init__(self, davom=3.6):
        self.davom = davom
        self._kadrlar = {}
        self._nomlar = {}
        self._id = 0

    def yangi_id(self, old='k'):
        self._id += 1
        return f'{old}{self._id}'

    def harakat(self, asos, kadrlar=None, origin='center', ease='ease-in-out', davom=None, kech=0, nuqta=None):
        """asos: kalit poza (CSS deklaratsiya). kadrlar: {foiz: CSS deklaratsiya}.
        nuqta=(x, y): aylanish markazi elementning oʻz koordinatalarida (boʻgʻin uchun)."""
        if nuqta:
            st = f'transform-box:view-box;transform-origin:{n(float(nuqta[0]))}px {n(float(nuqta[1]))}px;{asos}'
        else:
            st = f'transform-box:fill-box;transform-origin:{origin};{asos}'
        if kadrlar:
            matn = ''.join(f'{p:g}%{{{v}}}' for p, v in sorted(kadrlar.items()))
            nom = self._nomlar.get(matn)
            if nom is None:
                nom = self._nomlar[matn] = f'h{len(self._nomlar) + 1}'
                self._kadrlar[nom] = matn
            st += f';animation:{nom} {n(float(davom or self.davom))}s {ease} {n(float(kech))}s infinite'
        return f'style="{st}"'

    # --- tez-tez uchraydigan harakatlar ---

    def korin(self, *oraliq, kalit=True):
        """Berilgan oraliqlarda (foiz) koʻrinadi, qolgan vaqt yashirin."""
        k = {0: O(0), 100: O(0)}
        for a, b in oraliq:
            k[a], k[a + 0.01], k[b], k[b + 0.01] = O(0), O(1), O(1), O(0)
        return self.harakat(O(1 if kalit else 0), k, ease='step-end')

    def yashirin(self, *oraliq, kalit=True):
        """Berilgan oraliqlarda yashirin, qolgan vaqt koʻrinadi. kalit=True: kalit pozada yashirin."""
        k = {0: O(1), 100: O(1)}
        for a, b in oraliq:
            k[a], k[a + 0.01], k[b], k[b + 0.01] = O(1), O(0), O(0), O(1)
        return self.harakat(O(0 if kalit else 1), k, ease='step-end')

    def mayin(self, *oraliq, kalit=True, otish=5):
        """Oraliqlarda asta paydo boʻlib, asta yoʻqoladi."""
        k = {0: O(0), 100: O(0)}
        for a, b in oraliq:
            k[a], k[a + otish], k[b - otish], k[b] = O(0), O(1), O(1), O(0)
        return self.harakat(O(1 if kalit else 0), k, ease='linear')

    def pop(self, a, b, kalit=True, kech=0):
        """Uchqun kabi: a da sakrab chiqadi, b da yoʻqoladi."""
        d = b - a
        if d >= 14:
            k = {0: T('scale(0)'), a: T('scale(0)'), a + 7: T('scale(1.2)'), a + 13: T('scale(1)'),
                 b - 7: T('scale(1)'), b: T('scale(0)'), 100: T('scale(0)')}
        else:                   # qisqa oraliq: bosqichlar oraliqqa sigʻsin
            k = {0: T('scale(0)'), a: T('scale(0)'), round(a + d * 0.35, 2): T('scale(1.2)'), round(a + d * 0.55, 2): T('scale(1)'),
                 round(b - d * 0.2, 2): T('scale(1)'), b: T('scale(0)'), 100: T('scale(0)')}
        return self.harakat(T('scale(1)' if kalit else 'scale(0)'), k, kech=kech)

    def sakra(self, *vaqtlar, dy=-6, kalit=False, eni=7):
        """Har vaqtda bir marta yengil sakraydi (yuqoriga dy)."""
        k = {0: T('none'), 100: T('none')}
        for t in vaqtlar:
            k[t], k[t + eni], k[t + 2 * eni] = T('none'), T(f'translateY({dy}px)'), T('none')
        return self.harakat(T(f'translateY({dy}px)') if kalit else T('none'), k)

    def bur(self, kalit, kadrlar, nuqta=None, origin='center', ease='ease-in-out'):
        """Burilish: kalit va kadrlar daraja hisobida."""
        return self.harakat(T(f'rotate({n(float(kalit))}deg)'), {p: T(f'rotate({n(float(v))}deg)') for p, v in kadrlar.items()},
                            nuqta=nuqta, origin=origin, ease=ease)

    def sur(self, kalit, kadrlar, ease='ease-in-out', qoshimcha=''):
        """Siljish: kalit va kadrlar (x, y) px hisobida."""
        f = lambda v: T(f'translate({n(float(v[0]))}px,{n(float(v[1]))}px){qoshimcha}')
        return self.harakat(f(kalit), {p: f(v) for p, v in kadrlar.items()}, ease=ease, origin='0 0')

    def suz(self, a, b, dx=0, dy=-16, kalit=True):
        """a..b oraligʻida paydo boʻlib, suzib ketadi va yoʻqoladi (nota, yurak, uyqu belgisi)."""
        f = lambda t, o: f'transform:translate({dx * t:.1f}px,{dy * t:.1f}px);opacity:{o}'
        d = b - a
        k = {0: f(0, 0), a: f(0, 0), a + d * 0.25: f(0.25, 1), a + d * 0.7: f(0.7, 1), b: f(1, 0), 100: f(1, 0)}
        return self.harakat(f(0.4, 1) if kalit else f(0, 0), k, ease='linear')

    def yur(self, kalit, nuqtalar=None, boluv=6):
        """Narsa nuqtadan nuqtaga yuradi, `kaft_yoli` bilan bir xil qadamda: qoʻldagi narsa kaftdan
        ajralmaydi. kalit va nuqtalar (x, y) px hisobida."""
        f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px)')
        if not nuqtalar:
            return self.harakat(f(kalit), origin='0 0')
        tartib = sorted(nuqtalar)
        kadr = {}
        for a, b in zip(tartib, tartib[1:]):
            A, B = nuqtalar[a], nuqtalar[b]
            if A == B:
                kadr[a] = f(A)
                continue
            for i in range(boluv):
                t = i / boluv
                k = silliq(t)
                kadr[round(a + (b - a) * t, 2)] = f((A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k))
        kadr[tartib[-1]] = f(nuqtalar[tartib[-1]])
        return self.harakat(f(kalit), kadr, origin='0 0', ease='linear')

    def svg(self, *qismlar):
        kf = ''.join(f'@keyframes {k}{{{v}}}' for k, v in self._kadrlar.items())
        css = kf + '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
        ich = ''.join(qismlar)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ENI} {BOYI}">'
                f'<style>{css}</style>{ich}</svg>\n')


# ---------------- Boʻgʻinlar: ikki boʻlakli qoʻl va oyoq ----------------

def ik(S, H, L1, L2, bukish=1):
    """Yelka S dan kaft H ga: (yelka, tirsak) burchagi, CSS rotate darajasida.
    0° = boʻlak pastga osilgan. bukish: tirsak qaysi tomonga bukiladi (+1/-1)."""
    dx, dy = H[0] - S[0], H[1] - S[1]
    D = max(min(math.hypot(dx, dy), L1 + L2 - 0.01), abs(L1 - L2) + 0.01)
    phi = math.atan2(dy, dx)
    a = math.acos(max(-1, min(1, (L1 * L1 + D * D - L2 * L2) / (2 * L1 * D))))
    p1 = phi + bukish * a
    E = S[0] + L1 * math.cos(p1), S[1] + L1 * math.sin(p1)
    Hx, Hy = S[0] + D * math.cos(phi), S[1] + D * math.sin(phi)
    p2 = math.atan2(Hy - E[1], Hx - E[0])
    t1 = math.degrees(p1) - 90
    t2 = (math.degrees(p2) - math.degrees(p1) + 180) % 360 - 180
    return t1, t2


def ik_tanla(S, H, L1, L2, tomon='tashqi'):
    """Ikki bukilishdan birini tanlaydi. tomon: 'tashqi' (tirsak tana oʻqidan uzoqda),
    'ichki', 'past' (tirsak pastda), 'tepa', 'ong' (tirsak oʻngda), 'chap'."""
    nat = []
    for b in (1, -1):
        t1, t2 = ik(S, H, L1, L2, b)
        p1 = math.radians(t1 + 90)
        E = S[0] + L1 * math.cos(p1), S[1] + L1 * math.sin(p1)
        baho = {'tashqi': abs(E[0]), 'ichki': -abs(E[0]), 'past': E[1], 'tepa': -E[1], 'ong': E[0], 'chap': -E[0]}[tomon]
        nat.append((baho, (t1, t2)))
    return max(nat)[1]


def uch(S, L1, L2, a1, a2):
    """Toʻgʻri kinematika: burchaklardan kaft nuqtasi."""
    p1 = math.radians(a1 + 90)
    E = S[0] + L1 * math.cos(p1), S[1] + L1 * math.sin(p1)
    p2 = math.radians(a1 + a2 + 90)
    return E[0] + L2 * math.cos(p2), E[1] + L2 * math.sin(p2)


def silliq(t):
    return t * t * (3 - 2 * t)


def _yoy(kadrlar):
    """Har keyingi burchak oldingisidan 180° dan uzoq boʻlmasin (eng qisqa yoʻl)."""
    tartib = sorted(kadrlar)
    oldingi = list(kadrlar[tartib[0]])
    yangi = {}
    for p in tartib:
        v = list(kadrlar[p])
        for i in (0, 1):
            while v[i] - oldingi[i] > 180:
                v[i] -= 360
            while v[i] - oldingi[i] < -180:
                v[i] += 360
        yangi[p] = v
        oldingi = v
    return yangi


def boglam_style(sahna, S, L1, kalit, kadrlar=None, ease='linear'):
    """(yelka_style, tirsak_style): kalit va kadrlar (yelka, tirsak) burchaklarida."""
    k1 = k2 = None
    if kadrlar:
        kadrlar = _yoy(kadrlar)
        k1 = {p: T(f'rotate({v[0]:.1f}deg)') for p, v in kadrlar.items()}
        k2 = {p: T(f'rotate({v[1]:.1f}deg)') for p, v in kadrlar.items()}
        # bir xil qiymatli ketma-ket kadrlar animatsiyasiz qoladi
        if len(set(k1.values())) == 1 and len(set(k2.values())) == 1:
            k1 = k2 = None
    return (sahna.harakat(T(f'rotate({kalit[0]:.1f}deg)'), k1, nuqta=S, ease=ease),
            sahna.harakat(T(f'rotate({kalit[1]:.1f}deg)'), k2, nuqta=(S[0], S[1] + L1), ease=ease))


def kaft_yoli(sahna, S, L1, L2, kalit, nuqtalar, tomon='tashqi', boluv=6):
    """Kaft nuqtadan nuqtaga toʻgʻri chiziqda yuradi; har oraliq kadrda burchaklar qayta
    hisoblanadi. Burchak emas, nuqta berilgani uchun qoʻl chetga aylanib ketmaydi.
    kalit: harakatsiz rejimdagi kaft nuqtasi. nuqtalar: {foiz: (x, y)} yoki None."""
    if os.environ.get('QOL_YETMAYDI'):          # tekshiruv: kaft yetmaydigan nuqtalar (qoʻl choʻzilib qoladi)
        for p, v in [('kalit', kalit)] + sorted((nuqtalar or {}).items()):
            d = math.hypot(v[0] - S[0], v[1] - S[1])
            if d > (L1 + L2) * 1.03:
                print(f'  qoʻl yetmaydi: {p}: {d:.1f} > {L1 + L2}', file=sys.stderr)
    if not nuqtalar:
        return boglam_style(sahna, S, L1, ik_tanla(S, kalit, L1, L2, tomon))
    tartib = sorted(nuqtalar)
    kadr = {}
    for a, b in zip(tartib, tartib[1:]):
        A, B = nuqtalar[a], nuqtalar[b]
        if A == B:
            kadr[a] = ik_tanla(S, A, L1, L2, tomon)
            continue
        for i in range(boluv):
            t = i / boluv
            k = silliq(t)
            Hn = A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k
            kadr[round(a + (b - a) * t, 2)] = ik_tanla(S, Hn, L1, L2, tomon)
    kadr[tartib[-1]] = ik_tanla(S, nuqtalar[tartib[-1]], L1, L2, tomon)
    return boglam_style(sahna, S, L1, ik_tanla(S, kalit, L1, L2, tomon), kadr)


# ---------------- Oddiy shakllar ----------------

def kapsula(x1, y1, x2, y2, w, rang, sw=KONTUR):
    """Konturli yumaloq uchli chiziq (qoʻl, oyoq boʻlagi)."""
    d = f'M{n(float(x1))} {n(float(y1))} L{n(float(x2))} {n(float(y2))}'
    return (f'<path d="{d}" stroke="{SIYOH}" stroke-width="{w + 2 * sw:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{rang}" stroke-width="{w:.2f}" stroke-linecap="round"/>')


def soya(cx, rx, ry=9, y=YER):
    return f'<ellipse cx="{n(float(cx))}" cy="{y}" rx="{rx}" ry="{ry}" fill="{SIYOH}" opacity="0.1"/>'


def uchqun(x, y, k=1.0, style=''):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="{UCHQUN}" fill="{QUYOSH}" '
            f'stroke="{SIYOH}" stroke-width="1.6" stroke-linejoin="round" {style}/></g>')


def ovoz(x, y, yon=1, style='', k=1.0, burchak=0):
    """Ovoz chiziqlari (matnsiz gap): uchta yoy. yon: +1 oʻngga, -1 chapga."""
    d = ''.join(
        f'<path d="M{yon * r * 0.2:.1f} {-r} Q{yon * r * 1.1:.1f} 0 {yon * r * 0.2:.1f} {r}" '
        f'fill="none" stroke="{BELGI}" stroke-width="{2.4 / k:.2f}" stroke-linecap="round"/>'
        for r in (5, 9.5, 14))
    return f'<g transform="translate({n(float(x))} {n(float(y))}) rotate({burchak}) scale({k})"><g {style}>{d}</g></g>'


def nota(x, y, k=1.0, style='', rang=EGIZAK, juft=False):
    """Musiqa notasi (qoʻshiq, alla)."""
    sw = 2 / k
    if juft:
        ich = (f'<path d="M-5 6 V-9 L8 -12 V3" fill="none" stroke="{BELGI}" stroke-width="{sw + 0.6:.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
               f'<ellipse cx="-8.5" cy="6.5" rx="4.6" ry="3.6" fill="{rang}" stroke="{BELGI}" stroke-width="{sw:.2f}" transform="rotate(-18 -8.5 6.5)"/>'
               f'<ellipse cx="4.5" cy="3.5" rx="4.6" ry="3.6" fill="{rang}" stroke="{BELGI}" stroke-width="{sw:.2f}" transform="rotate(-18 4.5 3.5)"/>')
    else:
        ich = (f'<path d="M3 6 V-11 Q8 -9 9 -3" fill="none" stroke="{BELGI}" stroke-width="{sw + 0.6:.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
               f'<ellipse cx="-0.5" cy="6.5" rx="4.8" ry="3.8" fill="{rang}" stroke="{BELGI}" stroke-width="{sw:.2f}" transform="rotate(-18 -0.5 6.5)"/>')
    return f'<g transform="translate({x} {y}) scale({k})"><g {style}>{ich}</g></g>'


def yurak(x, y, k=1.0, style='', rang=YURAKCHA):
    d = 'M0 9 C-11 1 -10 -8 -4.5 -8 C-2 -8 0 -6 0 -4 C0 -6 2 -8 4.5 -8 C10 -8 11 1 0 9 Z'
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="{d}" fill="{rang}" stroke="{SIYOH}" '
            f'stroke-width="{1.8 / k:.2f}" stroke-linejoin="round" {style}/></g>')


def uyqu(x, y, k=1.0, style=''):
    """Uyqu belgisi: «z» shaklidagi chiziq (harf emas, shakl)."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-5 -5 H5 L-5 5 H5" fill="none" stroke="{BELGI}" '
            f'stroke-width="{2.4 / k:.2f}" stroke-linecap="round" stroke-linejoin="round" {style}/></g>')


def nuqtali(x1, y1, x2, y2, strelka='ikki', style=''):
    """Nuqtali chiziq: yoʻnalish yoki masofa. strelka: 'ikki', 'bir' (oxirida), 'yoq'."""
    a = math.atan2(y2 - y1, x2 - x1)

    def uch_(x, y, yon):
        u = a + (0 if yon > 0 else math.pi)
        p1 = x - 7 * math.cos(u - 0.6), y - 7 * math.sin(u - 0.6)
        p2 = x - 7 * math.cos(u + 0.6), y - 7 * math.sin(u + 0.6)
        return f'M{p1[0]:.1f} {p1[1]:.1f} L{x:.1f} {y:.1f} L{p2[0]:.1f} {p2[1]:.1f}'

    uchlar = ''
    if strelka in ('ikki', 'bir'):
        uchlar += uch_(x2, y2, 1)
    if strelka == 'ikki':
        uchlar += uch_(x1, y1, -1)
    return (f'<g {style}><g opacity="0.45" stroke="{BELGI}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke-dasharray="2 7"/><path d="{uchlar}"/></g></g>')


def chaqna(sahna, nuqtalar, a, b, kalit=False):
    """Bir nechta uchqun: a da chiqadi, b da yoʻqoladi. nuqtalar: (x, y) yoki (x, y, k)."""
    nat = ''
    for i, v in enumerate(nuqtalar):
        k = v[2] if len(v) > 2 else 1.0
        nat += uchqun(v[0], v[1], k, sahna.pop(a, b, kalit=kalit, kech=-0.12 * i))
    return nat


def kutish(sahna, x, y, a, b, kalit=False):
    """Kutish belgisi: uchta nuqta ketma-ket paydo boʻladi (a..b), keyin yoʻqoladi."""
    d = (b - a) / 4
    nat = ''
    for i in range(3):
        st = sahna.korin((a + d * i, b), kalit=kalit)
        nat += f'<circle cx="{x + i * 11}" cy="{y}" r="3.4" fill="{BELGI}" opacity="0.55" {st}/>'
    return nat


def bezovta(x, y, k=1.0, style='', yon=1):
    """Bezovtalik belgisi: boshning yonida uchta qisqa chiziq. yon=-1: chap tomonga oynalangan."""
    return (f'<g transform="translate({n(float(x))} {n(float(y))}) scale({yon * k} {k})"><g {style}>'
            f'<path d="M0 -12 L3 -4 M10 -9 L7 -2 M14 2 L6 3" fill="none" stroke="{ANOR}" stroke-width="{2.6 / k:.2f}" stroke-linecap="round"/></g></g>')
