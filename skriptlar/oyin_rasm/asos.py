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
OTA_LIBOSI, BUVI_LIBOSI, OPA_LIBOSI = 'ota_libosi', 'buvi_libosi', 'opa_libosi'   # rang emas, belgi: shakl.boya koʻrinish sinfiga aylantiradi
TANA, AQL, QALB, JAMIYAT, MUHIT = (_R[k]['asosiy'] for k in ('tana', 'aql', 'qalb', 'jamiyat', 'muhit'))
TANA_FON, AQL_FON, QALB_FON, JAMIYAT_FON, MUHIT_FON = (_R[k]['fon'] for k in ('tana', 'aql', 'qalb', 'jamiyat', 'muhit'))
TOPCHA, KUBIK, YURAKCHA, EGIZAK, UYCHA = (_R[k]['qahramon'] for k in ('tana', 'aql', 'qalb', 'jamiyat', 'muhit'))

ENI, BOYI, YER = 330, 290, 262
FON_TURI = None
# Birinchi kadr siklning shu foizidan boshlanadi (__main__ sahnaga qarab oʻzgartiradi)
BOSHI = 3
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
        self._urug = 0          # tasodifga oʻxshash, lekin har yasashda bir xil siljish
        self._kadrlar = {}
        self._nomlar = {}
        self._id = 0

    def yangi_id(self, old='k'):
        self._id += 1
        return f'{old}{self._id}'

    def harakat(self, asos, kadrlar=None, origin='center', ease='ease-in-out', davom=None, kech=0, nuqta=None, erkin=False):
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
            # Sikl boshida qahramonlar endi paydo boʻladi: harakat boʻsh kadrdan boshlanmasin
            siljish = 0 if erkin else BOSHI * self.davom / 100
            st += f';animation:{nom} {n(float(davom or self.davom))}s {ease} {n(round(float(kech - siljish), 2))}s infinite'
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

    def almash(self, oraliq, korin, kalit, qis=0.2, ms=110):
        """Yuz qatlami birdan emas, ~0,1 soniyada almashadi: eskisi qisilib yoʻqoladi, yangisi ochilib chiqadi.
        oraliq ichida `korin` boʻlsa koʻrinadi, boʻlmasa yashirinadi."""
        e = ms / 10 / self.davom
        bor, yoq = 'opacity:1;transform:none', f'opacity:0;transform:scaleY({qis})'
        ich, tash = (bor, yoq) if korin else (yoq, bor)
        jam = []
        for a, b in sorted(oraliq):
            if jam and a - jam[-1][1] < e * 1.05:
                jam[-1][1] = max(b, jam[-1][1])
            else:
                jam.append([a, b])
        k = {}
        for a, b in jam:
            d = min(e, (b - a) / 2.2)
            if a > d / 2:
                k[round(a - d / 2, 2)], k[round(a + d / 2, 2)] = tash, ich
            if b < 100 - d / 2:
                k[round(b - d / 2, 2)], k[round(b + d / 2, 2)] = ich, tash
        bosh = ich if jam and jam[0][0] <= e / 2 else tash
        oxir = ich if jam and jam[-1][1] >= 100 - e / 2 else tash
        k.setdefault(0, bosh)
        k.setdefault(100, oxir)
        return self.harakat(bor if kalit else yoq, k, ease='linear')

    def tirik(self, kadr, davom, nuqta=None, origin='center', kech=None):
        """Asosiy sikldan mustaqil sokin harakat (nafas, soch, koʻz qisish): qahramon qotib turmaydi."""
        self._urug += 1
        kech = -((self._urug * 0.618) % 1) * davom if kech is None else kech
        return self.harakat(T('none'), kadr, davom=davom, nuqta=nuqta, origin=origin, kech=round(kech, 2), erkin=True)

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

    def yur(self, kalit, nuqtalar=None, boluv=6, yelka=None):
        """Narsa nuqtadan nuqtaga yuradi, `kaft_yoli` bilan bir xil qadamda: qoʻldagi narsa kaftdan
        ajralmaydi. kalit va nuqtalar (x, y) px hisobida. yelka: ((x, y), qoʻl uzunligi, -1 chap | +1 oʻng, yuz) — kaft
        yelka yoki yuz yonidan aylanib oʻtsa, narsa ham shunday yuradi."""
        f = lambda v: T(f'translate({v[0]:.1f}px,{v[1]:.1f}px)')
        if not nuqtalar:
            return self.harakat(f(kalit), origin='0 0')
        kadr = {p: f(v) for p, v in yol_kadrlari(nuqtalar, boluv, *(yelka or ())).items()}
        return self.harakat(f(kalit), kadr, origin='0 0', ease='linear')

    def svg(self, *qismlar):
        from .fon import fon_tanla
        from .korinish import uslub
        ich = ''.join(qismlar)
        ich = fon_tanla(ich) + ich
        kf = ''.join(f'@keyframes {k}{{{v}}}' for k, v in self._kadrlar.items())
        korinish, defs = uslub(ich)
        # class="h": harakat. Kam harakat rejimida ilova faqat shu uslubni olib tashlaydi (HarakatliRasm.tsx).
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ENI} {BOYI}">{korinish}'
                f'<style class="h">{kf}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{defs}{ich}</svg>\n')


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


KAFT_UZ = 7         # bilakdan kaft markazigacha (kaft qisqarmaydi)


def qisqarish(S, H, L1, L2):
    """Kaft yelkaga yaqin boʻlsa, qoʻl aslida oldinga — tomoshabin tomonga — uzatilgan: ikkala boʻlak qisqaroq
    koʻrinadi. Aks holda tirsak yonga chiqib, qoʻl qanotga oʻxshab qoladi. 1 — toʻliq uzunlik."""
    return max(0.62, min(1.0, 0.32 + 1.15 * math.dist(S, H) / (L1 + L2)))


def _uzunlik(S, H, L1, L2, qisqa):
    f = qisqarish(S, H, L1, L2) if qisqa else 1.0
    return f, L1 * f, (L2 - KAFT_UZ) * f + KAFT_UZ if f < 1 else L2


def _tirsaklar(S, H, L1, L2, tomon, qisqa=False):
    """Ikki bukilish: [(baho, burchaklar)]. Baho katta boʻlgani tabiiyroq. tomon: 'tabiiy' (tirsak pastda va
    tanadan sal tashqarida, tana oʻqini kesib oʻtmaydi), 'tashqi' (tana oʻqidan uzoqda), 'ichki', 'past', 'tepa', 'ong', 'chap'."""
    nat = []
    z = -1 if S[0] < 0 else 1
    f, L1, L2 = _uzunlik(S, H, L1, L2, qisqa)
    for b in (1, -1):
        t1, t2 = ik(S, H, L1, L2, b)
        p1 = math.radians(t1 + 90)
        E = S[0] + L1 * math.cos(p1), S[1] + L1 * math.sin(p1)
        if tomon == 'tabiiy':
            baho = E[1] + 0.55 * z * E[0] - max(0, z * S[0] - 0.6 * L1 - z * E[0])
        else:
            baho = {'tashqi': abs(E[0]), 'ichki': -abs(E[0]), 'past': E[1], 'tepa': -E[1], 'ong': E[0], 'chap': -E[0]}[tomon]
        if tomon in ('tabiiy', 'past') and E[1] < S[1] - 0.15 * L1:     # tirsak yelkadan yuqorida: yuz va boʻyin oldidan oʻtmasin
            baho -= 2 * max(0, z * S[0] + 0.35 * L1 - z * E[0])
        nat.append((baho, (t1, t2, f)))
    return nat


def ik_tanla(S, H, L1, L2, tomon='tabiiy', qisqa=False):
    """Bitta poza uchun bukilish: (yelka, tirsak) burchagi va qisqarish."""
    return max(_tirsaklar(S, H, L1, L2, tomon, qisqa))[1]


def _bukish_yoli(kadr, L1, davom):
    """Butun harakat uchun bukilishlar: tirsak narigi tomonga sakrab oʻtmaydi. Ikki narsa tortiladi: pozaning
    tabiiyligi va tirsakning kadrlar orasidagi tezligi; sikl boshi va oxiri bir xil.
    kadr: {foiz: _tirsaklar natijasi} -> {foiz: 0 yoki 1}."""
    ps = sorted(kadr)
    vaqt = lambda i: (ps[min(i + 1, len(ps) - 1)] - ps[max(i - 1, 0)]) / 2 * davom / 100
    narx = lambda i, b: 1.5 * (max(kadr[ps[i]])[0] - kadr[ps[i]][b][0]) / L1 * vaqt(i)

    def tirsak(p, b):
        t1, _, f = kadr[p][b][1]
        r = math.radians(t1 + 90)
        return L1 * f * math.cos(r), L1 * f * math.sin(r)

    def otish(i, a, b):
        d = math.dist(tirsak(ps[i - 1], a), tirsak(ps[i], b)) / L1
        tez = d / max((ps[i] - ps[i - 1]) * davom / 100, 0.01)      # soniyada yelka uzunliklari
        almashdi = 0.5 + min(abs(kadr[ps[i - 1]][a][1][1]), abs(kadr[ps[i]][b][1][1])) / 25 if a != b else 0
        return max(0, tez - 5) * d * 0.9 + almashdi
    eng = None
    for bosh in (0, 1):
        jam, yol = {bosh: narx(0, bosh)}, {bosh: [bosh]}
        for i in range(1, len(ps)):
            yangi, yy = {}, {}
            for b in (0, 1):
                v, a = min((jam[a] + otish(i, a, b), a) for a in jam)
                yangi[b], yy[b] = v + narx(i, b), yol[a] + [b]
            jam, yol = yangi, yy
        oxir = jam[bosh] if len(ps) > 1 else min(jam.values())
        if eng is None or oxir < eng[0]:
            eng = oxir, yol[bosh]
    return dict(zip(ps, eng[1]))


def _silliq_bukish(burchak, nuqtalar, davom, oyna=0.14):
    """Tirsak narigi tomonga bukilsa (qoʻl deyarli toʻgʻri paytda), bu bir lahzada emas, ~0,25 soniyada boʻladi:
    oʻsha lahza yonidagi oraliq kadrlar olib tashlanadi, burchaklar ravon oʻtadi. Kalit nuqtalar qoladi."""
    ps = sorted(burchak)
    e = oyna * 100 / davom
    for a, b in zip(ps, ps[1:]):
        if a not in burchak or b not in burchak:
            continue
        x, y = burchak[a][1], burchak[b][1]
        if x * y < 0 and min(abs(x), abs(y)) > 3 and max(abs(x), abs(y)) < 60:
            m = (a + b) / 2
            for p in ps:
                if abs(p - m) < e and p not in nuqtalar and p in burchak:
                    del burchak[p]


def yol_kadrlari(nuqtalar, boluv=6, S=None, uzunlik=0, z=0, yuz=None):
    """Kalit nuqtalar orasidagi kadrlar: {foiz: (x, y)}. Kaft toʻgʻri chiziqda yuradi; chiziq yelkaning (S)
    yonidan oʻtsa, kaft yelkani yoy boʻylab aylanib oʻtadi (aks holda tirsak bir lahzada aylanib ketadi).
    yuz: (x, y, radius) — kaft yuz oldidan ham oʻtmaydi, uni tashqi tomondan aylanib oʻtadi."""
    tartib = sorted(nuqtalar)
    kadr = {}
    for a, b in zip(tartib, tartib[1:]):
        A, B = nuqtalar[a], nuqtalar[b]
        if A == B:
            kadr[a] = A
            continue
        yoy = _yoy_yol(A, B, S, uzunlik, z) if S else None
        for i in range(boluv):
            t = i / boluv
            k = silliq(t)
            P = yoy(k) if yoy else (A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k)
            kadr[round(a + (b - a) * t, 2)] = _yuzsiz(P, A, B, yuz, z) if yuz and i else P
    kadr[tartib[-1]] = nuqtalar[tartib[-1]]
    return kadr


def _yuzsiz(P, A, B, yuz, z):
    """Yuz oldidagi oraliq nuqtani yuz chetiga suradi. Harakat yuzning oʻzida boshlansa yoki tugasa (iyakka,
    ogʻizga qoʻl tegishi), faqat shu nuqtagacha boʻlgan doira hisobga olinadi."""
    C, r = yuz[:2], yuz[2]
    r = min(r, math.dist(A, C) * 0.98, math.dist(B, C) * 0.98)
    dx, dy = P[0] - C[0], P[1] - C[1]
    if math.hypot(dx, dy) >= r:
        return P
    a, b = A[0] - C[0], B[0] - C[0]
    if a * b < 0 and min(abs(a), abs(b)) > 0.4 * r:         # yuzning bir yonidan narigi yoniga: iyak ostidan
        return P[0], C[1] + math.copysign(math.sqrt(r * r - dx * dx), 1 if A[1] + B[1] > 2 * C[1] - r else -1)
    yon = z if (a + b) * z > -0.4 * r else -z               # pastdan tepaga: yuzning yonidan
    return C[0] + yon * math.sqrt(r * r - dy * dy), P[1]


def _yoy_yol(A, B, S, uzunlik, z):
    """Yelka atrofidagi yoy, agar toʻgʻri chiziq yelkaga juda yaqin kelsa; boʻlmasa None."""
    ra, rb = math.dist(A, S), math.dist(B, S)
    d = math.dist(A, B)
    t = max(0, min(1, ((S[0] - A[0]) * (B[0] - A[0]) + (S[1] - A[1]) * (B[1] - A[1])) / (d * d)))
    yaqin = math.dist((A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t), S)
    if yaqin > 0.5 * uzunlik or yaqin > 0.86 * min(ra, rb):
        return None
    fa = math.atan2(A[1] - S[1], A[0] - S[0])
    f = (math.atan2(B[1] - S[1], B[0] - S[0]) - fa + math.pi) % (2 * math.pi) - math.pi
    if abs(f) > math.radians(150):          # deyarli qarama-qarshi: tashqaridan (tanadan uzoqdan) aylanadi
        if math.cos(fa + f / 2) * z < 0:
            f -= math.copysign(2 * math.pi, f)
    if abs(f) < math.radians(25):
        return None
    return lambda k: (S[0] + (ra + (rb - ra) * k) * math.cos(fa + f * k), S[1] + (ra + (rb - ra) * k) * math.sin(fa + f * k))


def uch(S, L1, L2, a1, a2):
    """Toʻgʻri kinematika: burchaklardan kaft nuqtasi."""
    p1 = math.radians(a1 + 90)
    E = S[0] + L1 * math.cos(p1), S[1] + L1 * math.sin(p1)
    p2 = math.radians(a1 + a2 + 90)
    return E[0] + L2 * math.cos(p2), E[1] + L2 * math.sin(p2)


def silliq(t):
    t = 1 - (1 - t) ** 1.28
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


def boglam_style(sahna, S, L1, kalit, kadrlar=None, ease='linear', L2=0):
    """(yelka_style, tirsak_style, bilak_style): kalit va kadrlar — (yelka, tirsak) burchagi va qisqarish.
    Qisqarish boʻlakning oʻz oʻqi boʻylab: tirsak va kaft guruhlari uni qaytarib qoʻyadi, kaft hech qachon ezilmaydi."""
    # boshqa kadrlarda ham bir xil transform roʻyxati boʻlsin (aks holda brauzer oraliqni notoʻgʻri hisoblaydi)
    qisqa = lambda v: len(v) > 2 and v[2] < 0.995
    uzun = qisqa(kalit) or any(qisqa(v) for v in (kadrlar or {}).values())
    m = lambda v, teskari=False: f'{(1 / v[2] if teskari else v[2]):.3g}'
    y1 = lambda v: T(f'rotate({v[0]:.1f}deg)' + (f' scaleY({m(v)})' if uzun else ''))
    y2 = lambda v: T((f'scaleY({m(v, True)}) ' if uzun else '') + f'rotate({v[1]:.1f}deg)' + (f' scaleY({m(v)})' if uzun else ''))
    y3 = lambda v, w: T((f'scaleY({m(v, True)}) ' if uzun else '') + f'rotate({w:g}deg)')
    k1 = k2 = None
    if kadrlar:
        kadrlar = _yoy(kadrlar)
        k1, k2 = {p: y1(v) for p, v in kadrlar.items()}, {p: y2(v) for p, v in kadrlar.items()}
        # bir xil qiymatli ketma-ket kadrlar animatsiyasiz qoladi
        if len(set(k1.values())) == 1 and len(set(k2.values())) == 1:
            k1 = k2 = None
    w = _bilak(sahna, kadrlar) if k1 and L2 else None
    k3 = None
    if k1 and (uzun or w):
        k3 = {p: y3(v, w[p] if w else 0) for p, v in kadrlar.items()}
        if len(set(k3.values())) == 1:
            k3 = None
    bilak = ''
    if L2 and (uzun or k3):
        bilak = sahna.harakat(y3(kalit, 0) if uzun else T('none'), k3, nuqta=(S[0], S[1] + L1 + L2 - KAFT_UZ), ease=ease)
    return (sahna.harakat(y1(kalit), k1, nuqta=S, ease=ease),
            sahna.harakat(y2(kalit), k2, nuqta=(S[0], S[1] + L1), ease=ease), bilak)


def _bilak(sahna, kadrlar, kuch=0.055, chek=20):
    """Kaft bilakdan bir oz kechikadi: harakat boshida orqada qoladi, toʻxtaganda yumshoq yetib oladi."""
    tartib = sorted(kadrlar)
    tez = {tartib[0]: 0}
    for a, b in zip(tartib, tartib[1:]):
        ms = (b - a) * sahna.davom / 100
        w = ((kadrlar[b][0] + kadrlar[b][1]) - (kadrlar[a][0] + kadrlar[a][1])) / max(ms, 0.02)
        tez[b] = max(-chek, min(chek, -w * kuch))
    k, old = {}, 0
    for p in tartib:
        old = old * 0.45 + tez[p] * 0.55
        k[p] = round(old, 1)
    k[tartib[0]] = k[tartib[-1]] = 0
    return None if max(abs(v) for v in k.values()) < 1.5 else k


def kaft_yoli(sahna, S, L1, L2, kalit, nuqtalar, tomon='tabiiy', boluv=6, z=0, yuz=None):
    """Kaft nuqtadan nuqtaga toʻgʻri chiziqda yuradi; har oraliq kadrda burchaklar qayta
    hisoblanadi. Burchak emas, nuqta berilgani uchun qoʻl chetga aylanib ketmaydi.
    kalit: harakatsiz rejimdagi kaft nuqtasi. nuqtalar: {foiz: (x, y)} yoki None.
    z: -1 chap, +1 oʻng qoʻl (kaft koʻtarilganda buriladi); 0 — oyoq."""
    if os.environ.get('QOL_YETMAYDI'):          # tekshiruv: kaft yetmaydigan nuqtalar (qoʻl choʻzilib qoladi)
        for p, v in [('kalit', kalit)] + sorted((nuqtalar or {}).items()):
            d = math.hypot(v[0] - S[0], v[1] - S[1])
            if d > (L1 + L2) * 1.03:
                print(f'  qoʻl yetmaydi: {p}: {d:.1f} > {L1 + L2}', file=sys.stderr)
    if not nuqtalar:
        b = ik_tanla(S, kalit, L1, L2, tomon, bool(z))
        return boglam_style(sahna, S, L1, b, L2=L2 if z else 0) + (_kaft_buril(sahna, S, L1 + L2, z, b),)
    nuqtalar = {round(p, 2): v for p, v in nuqtalar.items()}
    tartib = sorted(nuqtalar)
    ikki = lambda H: _tirsaklar(S, H, L1, L2, tomon, bool(z))
    kadr = {p: ikki(v) for p, v in yol_kadrlari(nuqtalar, boluv, *((S, L1 + L2, z, yuz) if z else ())).items()}
    tanlov = _bukish_yoli(kadr, L1, sahna.davom)
    burchak = {p: kadr[p][b][1] for p, b in tanlov.items()}
    _silliq_bukish(burchak, nuqtalar, sahna.davom)
    # harakatsiz poza: harakatdagi xuddi shu nuqtaning bukilishi
    yaqin = min(tartib, key=lambda p: math.dist(nuqtalar[p], kalit))
    kb = ikki(kalit)[tanlov[yaqin]][1] if math.dist(nuqtalar[yaqin], kalit) < 12 else ik_tanla(S, kalit, L1, L2, tomon, bool(z))
    return boglam_style(sahna, S, L1, kb, burchak, L2=L2) + (_kaft_buril(sahna, S, L1 + L2, z, kb, burchak),)


def kaft_teskari(z, burchak, avval=None):
    """Bosh barmoq teskari tomonga oʻtadimi? Qoʻl osilganda bosh barmoq tana tomonda, yonga yoki yuqoriga
    koʻtarilganda bilak buriladi: bosh barmoq yuqorida, boshga qaragan tomonda. z: -1 chap, +1 oʻng qoʻl."""
    teta = (-z * (burchak[0] + burchak[1]) + 180) % 360 - 180        # 0 pastga, 90 tashqariga, -90 ichkariga
    chet = 0 if avval is None else (-14 if avval else 14)
    return teta > 52 + chet or teta < -128 - chet


def _kaft_buril(sahna, S, uzunlik, z, kalit, burchak=None):
    """Kaftning bilak oʻqi atrofida burilishi (scaleX): koʻtarilganda bosh barmoq toʻgʻri tomonda boʻlsin."""
    if not z:
        return ''
    f = lambda v: T(f'scaleX({v:g})')
    asos = f(-1) if kaft_teskari(z, kalit) else T('none')
    nuqta = (S[0], S[1] + uzunlik)
    if not burchak:
        return '' if asos == T('none') else sahna.harakat(asos, nuqta=nuqta)
    ps = sorted(burchak)
    hol = kaft_teskari(z, burchak[ps[0]])
    holat, otish = hol, []
    for p in ps[1:]:
        yangi = kaft_teskari(z, burchak[p], holat)
        if yangi != holat:
            otish.append((p, yangi))
            holat = yangi
    if holat != hol:                    # sikl boshi va oxiri bir xil boʻlsin
        otish.append((99.5, hol))
    e = 9 / sahna.davom                 # yarim burilish 0,09 soniya
    i = 0
    while i < len(otish) - 1:           # juda tez ortga qaytish: burilmaydi
        if otish[i + 1][0] - otish[i][0] < 3 * e:
            del otish[i:i + 2]
        else:
            i += 1
    if not otish:
        asos = f(-1) if hol else T('none')
        return '' if not hol else sahna.harakat(asos, nuqta=nuqta)
    v = lambda h: -1 if h else 1
    k = {0: f(v(hol)), 100: f(v(hol))}
    for p, h in otish:
        p = min(max(p, 1.1 * e), 100 - 1.1 * e)
        k[round(p - e, 2)], k[round(p, 2)], k[round(p + 0.01, 2)], k[round(p + e, 2)] = f(v(not h)), f(0.35 * v(not h)), f(0.35 * v(h)), f(v(h))
    return sahna.harakat(asos, k, nuqta=nuqta, ease='linear')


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
        f'<path d="M{yon * r * 0.8:.1f} {-r * 0.6:.1f}A{r} {r} 0 0 {1 if yon > 0 else 0} {yon * r * 0.8:.1f} {r * 0.6:.1f}" '
        f'fill="none" stroke="{BELGI}" stroke-width="{2.4 / k:.2f}" stroke-linecap="round" opacity="{op}"/>'
        for r, op in ((5, 1), (11, 0.75), (17, 0.5)))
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
