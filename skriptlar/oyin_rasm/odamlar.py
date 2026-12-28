"""Odam qahramonlar: ona, ota, buvi, chaqaloq, kichkintoy, qiz, oʻgʻil. Hammasi bitta uslubda:
katta bosh, yumshoq shakl, bir xil yuz. Bola har yoshda shaftoli kiyimda, ona nastarin libosda:
sahnada kim kimligi darhol bilinadi.

Har qahramon `Odam` vorisi. Koordinata: (0, 0) yerdagi oʻrta nuqta, y yuqoriga manfiy.
Qoʻl va oyoq ikki boʻlakli; kaft/tovon nuqtasi beriladi, burchaklar hisoblanadi (asos.kaft_yoli).
Shakllar shakl.py da, ranglar koʻrinish sinflarida (korinish.py): ilova har birining sochi va libosini,
bolaning jinsini almashtira oladi. Qahramon turgan joyida ham nafas oladi, koʻz qisadi (Sahna.tirik).
"""
import math

from .asos import ANOR, BOLA_LIBOSI, BUVI_LIBOSI, KONTUR, KUBIK, ONA_LIBOSI, OPA_LIBOSI, OQ, OTA_LIBOSI, QUYOSH_OCH, TERI, YER, T, ik_tanla, kaft_yoli, kapsula, n, uch
from .shakl import (ONA_YUZI, OTA_YUZI, azo, bolak, bosh_d, boya, buvi_kozoynak, buvi_soch, kaft, kalta_soch, kokil_soch, ona_soch, opa_kalta,
                    opa_orim, ota_soch, yol, yuz)

# Muqobil yuz qatlami -> u yashiradigan asosiy qatlam
MUQOBIL = {
    'koz_kulgi': 'koz_ochiq', 'koz_yumuq': 'koz_ochiq',
    'ogiz_ochiq': 'ogiz', 'ogiz_o': 'ogiz', 'ogiz_xafa': 'ogiz', 'ogiz_til': 'ogiz', 'ogiz_mmm': 'ogiz',
    'qosh_baland': 'qosh', 'qosh_xafa': 'qosh',
}


# Bir vaqtga toʻgʻri kelsa, qaysi qatlam qoladi: aniq ifoda umumiysidan ustun (yuzda bitta ogʻiz, bir juft koʻz)
USTUN = ('ogiz_til', 'ogiz_mmm', 'ogiz_o', 'ogiz_xafa', 'ogiz_ochiq', 'koz_yumuq', 'koz_kulgi', 'qosh_xafa', 'qosh_baland')


def _aylan(x, y, markaz, burchak):
    """Nuqtani markaz atrofida burish (CSS rotate kabi: musbat — soat mili boʻyicha)."""
    e = math.radians(burchak)
    dx, dy = x - markaz[0], y - markaz[1]
    return markaz[0] + dx * math.cos(e) - dy * math.sin(e), markaz[1] + dx * math.sin(e) + dy * math.cos(e)


def _birlashma(oraliqlar):
    """Oraliqlar birlashmasi (ustma-ust tushganlari qoʻshiladi)."""
    nat = []
    for a, b in sorted(oraliqlar):
        if nat and a <= nat[-1][1]:
            nat[-1][1] = max(nat[-1][1], b)
        else:
            nat.append([a, b])
    return [tuple(x) for x in nat]


def _ayirma(oraliqlar, chiq):
    """Oraliqlardan `chiq` oraliqlari olib tashlanadi; 1% dan qisqa parchalar tushib qoladi."""
    nat = list(oraliqlar)
    for c, d in chiq:
        nat = [q for a, b in nat for q in ((a, min(b, c)), (max(a, d), b)) if q[1] - q[0] > 1]
    return nat


class Odam:
    """Umumiy qahramon. Vorislar YELKA, L1, L2, DAM, BOYIN, YUZ va `_tana()` ni beradi."""

    YELKA = (20, -90)
    L1, L2 = 30, 28
    QOL_ENI = 12
    DAM = (14, 20)          # dam holati: yelka va tirsak burchagi (tashqariga, ichkariga)
    BOYIN = (0, -100)
    YUZ = (0, -130)         # koʻzlar chizigʻining oʻrtasi (qoʻl koordinatasida)
    YUZ_R = 25              # shu doira ichidan kaft oʻtib ketmaydi (yuzni toʻsmaydi)
    KOZ_DX = 9.5
    BOSH_K = 1.0            # bosh boʻyin atrofida shuncha kattalashtirilgan
    YUZ_TURI = 'bola'
    YUZ_ENI = 30            # yuz oʻrtasidan quloq chetigacha (ovoz belgisi shundan tashqarida)
    BEL = (0, -55)
    SON = None              # oyoq boʻgʻini (boʻlsa)
    O1, O2 = 0, 0
    DAM_OYOQ = (4, 0)

    def __init__(self, sahna, x, y=YER, k=1.0, burilish=0, dy=0, tashqi_k=1.0):
        self.s, self.x, self.y, self.k, self.burilish = sahna, x, y, k, burilish
        self.sk = k * tashqi_k  # chiziq qalinligi uchun toʻliq masshtab (boshqa qahramon ichida chizilsa)
        self._dam_nuqta = None  # dam holati kaft nuqtasi bilan berilsa: ((x, y), tomon)
        self.dy = dy            # yuqori tana siljishi (tik turgan kattalarda)
        self.p = {}             # qism -> style
        self._q = {}            # yuz qatlami -> (oraliqlar, kalit)
        self._kaft = {}
        self._egil = 0
        self._bosh_b = 0
        self._qara = (0, 0)
        self._qara_st = ''
        self._qis = None
        self.dam = self.DAM
        self.dam_oyoq = self.DAM_OYOQ

    # --- koordinatalar ---

    def sahnaga(self, lx, ly):
        """Qahramon ichidagi (qoʻl koordinatasidagi) nuqta -> sahna nuqtasi.
        Tana egilgan boʻlsa (`egil` kalit burchagi), nuqta ham bel atrofida buriladi."""
        if self._egil:
            lx, ly = _aylan(lx, ly, self.BEL, self._egil)
        ly += self.dy
        a = math.radians(self.burilish)
        return (self.x + self.k * (lx * math.cos(a) - ly * math.sin(a)),
                self.y + self.k * (lx * math.sin(a) + ly * math.cos(a)))

    def mahalliy(self, X, Y):
        """Sahna nuqtasi -> qahramon ichidagi nuqta."""
        a = math.radians(self.burilish)
        dx, dy = (X - self.x) / self.k, (Y - self.y) / self.k
        lx, ly = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a) - self.dy
        if self._egil:
            lx, ly = _aylan(lx, ly, self.BEL, -self._egil)
        return lx, ly

    def _bosh_nuqta(self, x, y):
        bx, by = self.BOYIN
        return bx + (x - bx) * self.BOSH_K, by + (y - by) * self.BOSH_K

    def yuz_nuqta(self, nom='koz'):
        """Yuzdagi nuqta (qoʻl koordinatasida): 'koz', 'koz_ch', 'koz_ong', 'ogiz', 'tepa'."""
        fx, fy = self.YUZ
        fx, fy = fx + self._qara[0], fy + self._qara[1]
        e = self.KOZ_DX
        w = self.YUZ_ENI + 8
        x, y = self._bosh_nuqta(*{'koz': (fx, fy), 'koz_ch': (fx - e, fy), 'koz_ong': (fx + e, fy),
                                  'ogiz': (fx, fy + 14), 'tepa': (fx, fy - 30),
                                  'gap_ch': (fx - w, fy + 10), 'gap_ong': (fx + w, fy + 10)}[nom])
        return _aylan(x, y, self.BOYIN, self._bosh_b) if self._bosh_b else (x, y)

    def yuz_sahnada(self, nom='koz'):
        return self.sahnaga(*self.yuz_nuqta(nom))

    def yelka(self, yon):
        return (-self.YELKA[0] if yon == 'ch' else self.YELKA[0], self.YELKA[1])

    def kaft_dam(self, yon):
        z = -1 if yon == 'ch' else 1
        if self._dam_nuqta:
            return (self._dam_nuqta[0][0] * z, self._dam_nuqta[0][1])
        return uch(self.yelka(yon), self.L1, self.L2, -self.dam[0] * z, self.dam[1] * z)

    def son(self, yon):
        return (-self.SON[0] if yon == 'ch' else self.SON[0], self.SON[1])

    def tovon_dam(self, yon):
        z = -1 if yon == 'ch' else 1
        return uch(self.son(yon), self.O1, self.O2, -self.dam_oyoq[0] * z, self.dam_oyoq[1] * z)

    # --- harakat ---

    def _nuqta(self, v, yon, sahnada, oyoq=False):
        if v == 'dam':
            return self.tovon_dam(yon) if oyoq else self.kaft_dam(yon)
        return self.mahalliy(*v) if sahnada else v

    TEZLIK = 380            # kaftning oʻrtacha eng katta tezligi, px/s (sahna oʻlchamida)

    def _ritmla(self, yol, yon):
        """Harakat vaqtini tuzatadi. Sikl oxirida qoʻl boshlangʻich joyiga oʻzi qaytadi (sakrab oʻtmaydi);
        juda tez harakat yonidagi toʻxtashdan vaqt oladi: ertaroq boshlanadi, kerak boʻlsa kechroq tugaydi."""
        if any(p < 0 for p in yol):
            yol = {p: v for p, v in yol.items() if p >= 0}
        ps = sorted(yol)
        if len(ps) < 3 or ps[0] > 0.01 or ps[-1] < 99.99:
            return yol
        teng = lambda a, b: math.dist(a, b) < 1
        f = 100 / self.s.davom
        S = self.yelka(yon)
        burchak = lambda v: math.radians(ik_tanla(S, v, self.L1, self.L2, qisqa=True)[0])

        def kerak(a, b):                # kaft va tirsak yoʻliga qarab kamida shuncha vaqt (foiz)
            d = abs((burchak(a) - burchak(b) + math.pi) % (2 * math.pi) - math.pi)
            return max(0.18, math.dist(a, b) * self.sk / self.TEZLIK, d * self.L1 * self.sk / 300) * f
        # toʻxtashlar: [boshlanishi, tugashi, nuqta]
        tur = []
        for p in ps:
            if tur and teng(tur[-1][2], yol[p]):
                tur[-1][1] = p
            else:
                tur.append([p, p, yol[p]])
        if not teng(tur[0][2], tur[-1][2]):
            bosh, oxir = tur[0], tur[-1]
            if math.dist(bosh[2], oxir[2]) <= 2 or oxir[1] - oxir[0] < 0.3 * f:
                if len(tur) < 2 or oxir[1] > oxir[0]:
                    return yol
                # oxirgi harakat boshqa joyda tugaydi: sikl boshidagi joyida tugasin
                tur[-1][2] = bosh[2]
            else:
                k = min(kerak(oxir[2], bosh[2]), (oxir[1] - oxir[0]) * 0.6)
                oxir[1] = 100 - k
                tur.append([100, 100, bosh[2]])
        for a, b in zip(tur, tur[1:]):
            yetmaydi = kerak(a[2], b[2]) - (b[0] - a[1])
            if yetmaydi > 0.02 * f:
                oldin = min(yetmaydi, (a[1] - a[0]) * 0.55)
                a[1] -= oldin
                b[0] += min(yetmaydi - oldin, (b[1] - b[0]) * 0.4)
        nat = {}
        for a, b, v in tur:
            nat[round(a, 2)] = nat[round(b, 2)] = v
        return nat

    def chapak_nuqta(self, yon, y=-80):
        """Qarsakda kaftning ikki joyi: (ochiq, birga). Tirsaklar biqinda qoladi, faqat bilaklar ochilib-yopiladi:
        ochiq kaft yelkadan ichkarida va deyarli yelka balandligida turadi (aks holda tirsaklar qanotdek yoyiladi)."""
        z = -1 if yon == 'ch' else 1
        sx, sy = abs(self.YELKA[0]), self.YELKA[1]
        birga = max(y, sy + 0.24 * self.L1)
        och = sy + 0.06 * self.L1 if birga < sy + 0.5 * self.L1 else birga - 0.3 * self.L1
        return (z * (sx - 0.24 * self.L1), och), (z * 0.13 * self.L1, birga)

    def qol(self, yon, kalit='dam', yol=None, tomon='tabiiy', sahnada=False):
        """Qoʻl: kalit — harakatsiz holatdagi kaft nuqtasi; yol — {foiz: nuqta}. 'dam' = dam holati."""
        kalit = self._nuqta(kalit, yon, sahnada)
        yol = {p: self._nuqta(v, yon, sahnada) for p, v in yol.items()} if yol else None
        yol = self._ritmla(yol, yon) if yol else None
        self._kaft[yon] = (kalit, yol)
        self.p[f'qol_{yon}'] = kaft_yoli(self.s, self.yelka(yon), self.L1, self.L2, kalit, yol, tomon, z=-1 if yon == 'ch' else 1,
                                          yuz=(*self.YUZ, self.YUZ_R))
        return self

    def kaftda(self, yon, ich, ichki=False, siljish=(0, 0)):
        """Kaftdagi narsa: `ich` (0, 0) nuqta atrofida chizilgan SVG; kaft bilan birga yuradi.
        ichki=False: sahna koordinatasida (qahramondan tashqarida chiziladi).
        ichki=True: qahramonning oʻz koordinatasida (`chiz(quchoq=...)` orqali ichida chiziladi).
        siljish: kaftdan narsa markazigacha (qoʻl koordinatasida)."""
        kalit, yol = self._kaft.get(yon) or (self.kaft_dam(yon), None)
        f = (lambda v: (v[0] + siljish[0], v[1] + siljish[1])) if ichki else (lambda v: self.sahnaga(v[0] + siljish[0], v[1] + siljish[1]))
        # yelka narsa koordinatasida: kaft yelkani yoy boʻylab aylanib oʻtsa, narsa ham
        yelka = (f(self.yelka(yon)), (self.L1 + self.L2) * (1 if ichki else self.k), -1 if yon == 'ch' else 1,
                 (*f(self.YUZ), self.YUZ_R * (1 if ichki else self.k)))
        st = self.s.yur(f(kalit), {p: f(v) for p, v in yol.items()} if yol else None, yelka=yelka)
        return f'<g {st}>{ich}</g>'

    def oyoq(self, yon, kalit='dam', yol=None, tomon='tashqi', sahnada=False):
        kalit = self._nuqta(kalit, yon, sahnada, True)
        yol = {p: self._nuqta(v, yon, sahnada, True) for p, v in yol.items()} if yol else None
        self.p[f'oyoq_{yon}'] = kaft_yoli(self.s, self.son(yon), self.O1, self.O2, kalit, yol, tomon)
        return self

    def qism(self, nom, style):
        self.p[nom] = style
        return self

    def bosh_ust(self, svg, style=''):
        """Bosh ustidagi qoʻshimcha (bosh koordinatasida, bosh bilan birga ogʻadi): masalan, koʻz bogʻlami."""
        self._ust = getattr(self, '_ust', '') + (f'<g {style}>{svg}</g>' if style else svg)
        return self

    def bosh(self, kalit, kadrlar=None):
        """Boshni boʻyin atrofida ogʻdirish (daraja)."""
        self.p['bosh'] = self.s.bur(kalit, kadrlar or {}, nuqta=self.BOYIN) if kadrlar else self.s.harakat(T(f'rotate({kalit}deg)'), nuqta=self.BOYIN)
        self._bosh_b = kalit
        return self

    def qatlam(self, nom, *oraliq, kalit=True):
        """Yuz qatlami: oraliqlarda koʻrinadi. Oraliq berilmasa doim koʻrinadi.
        Oraliq: (a, b) juftliklar yoki ketma-ket sonlar: kul(20, 60) = kul((20, 60))."""
        if oraliq and not isinstance(oraliq[0], (tuple, list)):
            oraliq = list(zip(oraliq[::2], oraliq[1::2]))
        # qayta chaqirilsa oraliqlar qoʻshiladi (gapir(...).gapir(...)); kalit — oxirgi chaqiruvniki
        avval = self._q.get(nom)
        if oraliq and avval and avval[0]:
            oraliq = _birlashma(list(avval[0]) + list(oraliq))
        self._q[nom] = (list(oraliq), kalit)
        return self

    def kul(self, *oraliq, kalit=True):
        return self.qatlam('koz_kulgi', *oraliq, kalit=kalit)

    def ogiz(self, *oraliq, kalit=True):
        return self.qatlam('ogiz_ochiq', *oraliq, kalit=kalit)

    def gapir(self, a, b, qadam=5, kalit=True):
        """a..b oraligʻida gapiradi: ogʻiz ochilib-yopiladi."""
        qisqa = 17 / self.s.davom                   # 0,17 soniyadan qisqa ochilish — lip etib koʻringan xato
        qadam = max(qadam, qisqa / 0.6)
        oraliq, t = [], a
        while t < b - qisqa:
            oraliq.append((round(t, 2), round(min(t + qadam * 0.6, b), 2)))
            t += qadam
        return self.qatlam('ogiz_ochiq', *oraliq, kalit=kalit)

    def uxla(self):
        return self.qatlam('koz_yumuq')

    def _bant(self, cy, ry):
        """Chaqaloq qizning banti. Uxlab yotganda taqilmaydi: beshikda ortiqcha narsa boʻlmaydi."""
        yumuq = self._q.get('koz_yumuq')
        doim = yumuq and (not yumuq[0] or sum(b - a for a, b in yumuq[0]) > 90)
        return '' if doim else bant(cy, ry)

    def qis(self, *vaqtlar):
        """Koʻz qisish (tirik koʻrinishi uchun)."""
        k = {0: T('none'), 100: T('none')}
        for t in vaqtlar:
            k[t - 2.5], k[t], k[t + 2.5] = T('none'), T('scaleY(0.12)'), T('none')
        self._qis = self.s.harakat(T('none'), k)
        return self

    def qara(self, dx, dy=0, yol=None):
        """Yuz qismlarini surish: bosh shu tomonga burilgandek koʻrinadi.
        yol: {foiz: (dx, dy)} — nigoh harakati; (dx, dy) kalit poza boʻlib qoladi."""
        self._qara = (dx, dy)
        if yol:
            self._qara_st = self.s.sur((0, 0), {p: (v[0] - dx, v[1] - dy) for p, v in yol.items()})
        return self

    # --- chizish ---

    def _ochish(self):
        return f'<g transform="translate({n(float(self.x))} {n(float(self.y))}) rotate({n(float(self.burilish))}) scale({n(float(self.k))})">'

    def _choksiz(self, nom):
        """Qatlam oraliqlari. Shu joydagi (koʻz, ogʻiz, qosh) ifodalar sikl boshida ham, oxirida ham boʻlsa, ular
        sikl chetigacha choʻziladi: aks holda har aylanishda asosiy koʻz yoki ogʻiz bir lahza ustma-ust chiqadi."""
        hamma = [o for m in self._q if MUQOBIL.get(m) == MUQOBIL[nom] for o in self._q[m][0]]
        if not hamma or min(a for a, _ in hamma) > 2 or max(b for _, b in hamma) < 98:
            return self._q[nom][0]
        return [(0 if a <= 2 else a, 100 if b >= 98 else b) for a, b in self._q[nom][0]]

    def _oraliq(self, nom):
        """Qatlam koʻrinadigan oraliqlar: shu joydagi ustunroq qatlam vaqti ayirib tashlanadi."""
        ustun = [o for m in USTUN[:USTUN.index(nom)] if MUQOBIL[m] == MUQOBIL[nom] and m in self._q for o in self._choksiz(m)]
        return _ayirma(self._choksiz(nom), ustun)

    def _kalit_yuz(self):
        """Harakatsiz pozadagi yuz: har joyda bitta qatlam, ifodalar bir-biriga zid emas (kulgan koʻz bilan
        xafa ogʻiz yoki qosh birga chiqmaydi)."""
        bor = [m for m, (_, k) in self._q.items() if k]
        oxirgi = lambda *nomlar: next((m for m in reversed(bor) if m in nomlar), None)
        koz = oxirgi('koz_kulgi', 'koz_yumuq')
        if koz == 'koz_kulgi':
            bor = [m for m in bor if not m.endswith('_xafa')]
        ogiz = 'ogiz_ochiq' if koz == 'koz_kulgi' and 'ogiz_ochiq' in bor else oxirgi(*(m for m in MUQOBIL if MUQOBIL[m] == 'ogiz'))
        return {koz, ogiz, oxirgi('qosh_baland', 'qosh_xafa')} - {None}

    def _qatlam_style(self, nom):
        """Qatlamning opacity uslubi (asosiy qatlamlar muqobillari koʻringanda yashirinadi)."""
        if nom in MUQOBIL:
            if nom not in self._q:
                return 'style="opacity:0"'
            oraliq, kalit = self._oraliq(nom), nom in self._kalit_yuz()
            if not self._q[nom][0]:
                return ''
            return self.s.almash(oraliq, True, kalit) if oraliq else 'style="opacity:0"'
        yashir, doim, kalit = [], False, False
        for m, asosiy in MUQOBIL.items():
            if asosiy == nom and m in self._q:
                oraliq = self._choksiz(m)
                doim = doim or not oraliq
                yashir += oraliq
                kalit = kalit or m in self._kalit_yuz()
        if doim:
            return 'style="opacity:0"'
        return self.s.almash(_birlashma(yashir), False, not kalit) if yashir else ''

    def _yuz(self):
        """Yuz qatlamlari: yonoq, burun, qosh, koʻz, ogʻiz (shakl.yuz)."""
        fx, fy = self.YUZ
        return (f'<g transform="translate({n(float(fx + self._qara[0]))} {n(float(fy + self._qara[1]))})"><g {self._qara_st}>'
                f'{getattr(self, "_osti", "")}{yuz(self, self._qatlam_style)}{getattr(self, "_yuz_ust", "")}</g></g>')

    def _nafas(self, bosh=False):
        """Nafas: koʻkrak sekin koʻtariladi, bosh u bilan birga bir oz koʻtariladi."""
        self._ritm = getattr(self, '_ritm', None) or round(3 + (self.x * 7 % 10) / 14, 2)
        kech = -((self.x * 0.137) % 1) * self._ritm
        if bosh:
            return self.s.tirik({0: T('none'), 50: T('translateY(-1px) rotate(.7deg)'), 100: T('none')}, self._ritm, nuqta=self.BOYIN, kech=kech)
        return self.s.tirik({0: T('none'), 50: T('scale(1.012,1.018)'), 100: T('none')}, self._ritm, nuqta=self.BEL, kech=kech)

    def _bosh_guruh(self, orqa, kontur_d, old):
        """Bosh: orqa soch, yuz, old soch, yuz qatlamlari (yuz ichida qirqilgan)."""
        kid = self.s.yangi_id('q')
        sw = 1.1 / (self.sk * self.BOSH_K)
        ochish = ''
        yopish = ''
        if self.BOSH_K != 1:
            ochish = f'<g transform="translate(0 {self.BOYIN[1] * (1 - self.BOSH_K):.2f}) scale({self.BOSH_K})">'
            yopish = '</g>'
        return (f'<g {self.p.get("bosh", "")}><g {self._nafas(True)}>{ochish}{orqa}'
                f'<path d="{kontur_d}" class="tc" stroke-width="{2 * sw:.2f}"/><path d="{kontur_d}" class="t"/>'
                f'<clipPath id="{kid}"><path d="{kontur_d}"/></clipPath>'
                f'<g clip-path="url(#{kid})">{self._yuz()}</g>{old}{getattr(self, "_ust", "")}{yopish}</g></g>')

    def _boglam(self, S, L1, L2, w, st, rang1, rang2, uchi, w2=None):
        """Ikki boʻlakli qoʻl/oyoq, osilgan holatda chiziladi. uchi: kaft/tovon SVG (oxirgi nuqtada)."""
        sw = KONTUR / self.sk
        sx, sy = S
        ey = sy + L1
        return (f'<g {st[0]}>' + kapsula(sx, sy, sx, ey, w, rang1, sw)
                + f'<g {st[1]}>' + kapsula(sx, ey, sx, ey + L2 - 3, w2 or w, rang2, sw) + uchi + '</g></g>')

    def _dam_style(self, S, L1, burchak, z):
        return (f'style="transform-box:view-box;transform-origin:{n(float(S[0]))}px {n(float(S[1]))}px;transform:rotate({-burchak[0] * z}deg)"',
                f'style="transform-box:view-box;transform-origin:{n(float(S[0]))}px {n(float(S[1] + L1))}px;transform:rotate({burchak[1] * z}deg)"')

    def _qol_st(self, yon):
        z = -1 if yon == 'ch' else 1
        if f'qol_{yon}' not in self.p and self._dam_nuqta:
            self.qol(yon, tomon=self._dam_nuqta[1])
        return self.p.get(f'qol_{yon}') or self._dam_style(self.yelka(yon), self.L1, self.dam, z)

    def _oyoq_st(self, yon):
        z = -1 if yon == 'ch' else 1
        return self.p.get(f'oyoq_{yon}') or self._dam_style(self.son(yon), self.O1, self.dam_oyoq, z)

    def _qol(self, yon):
        raise NotImplementedError

    def _tana(self, qollar):
        raise NotImplementedError

    def chiz(self, qolsiz=(), quchoq='', orqa_qol=()):
        """Qahramon SVG si. qolsiz: ('ch', 'ong') — shu qoʻllar chizilmaydi (keyin `qol_svg` bilan ustidan).
        quchoq: qoʻlda koʻtarilgan narsa yoki bola (qahramonning oʻz koordinatasida); tana bilan birga
        harakatlanadi, qoʻllar uning ustidan chiziladi. orqa_qol: quchoq ortida qoladigan qoʻllar."""
        orqa = ''.join(self._qol(y) for y in orqa_qol)
        old = ''.join(self._qol(y) for y in ('ch', 'ong') if y not in qolsiz and y not in orqa_qol)
        return self._ochish() + self._tana(orqa + quchoq + old) + '</g>'

    def qol_svg(self, yon):
        """Bitta qoʻl alohida: boshqa narsa yoki qahramon ustidan chizish uchun."""
        ich = self._qol(yon)
        # tartib `_tana` dagidek: butun > yuqori tana siljishi (dy) > tana (egilish shu siljish ichida)
        if 'tana' in self.p:
            ich = f'<g {self.p["tana"]}>{ich}</g>'
        if self.dy:
            ich = f'<g transform="translate(0 {self.dy})">{ich}</g>'
        if 'butun' in self.p:
            ich = f'<g {self.p["butun"]}>{ich}</g>'
        return self._ochish() + ich + '</g>'


# ---------------- Ona ----------------

class Ona(Odam):
    """Ona. holat: 'tizza' (tizzada oʻtirgan), 'tik' (tik turgan), 'qorinda' (qorni bilan yotgan).
    Soch: tepada turmak, peshona sochi yonga taralgan (egasi tanlagan, 2026-12-12)."""

    YELKA = (24, -93)
    L1, L2 = 38, 34
    QOL_ENI = 12.5
    DAM = (14, 20)
    BOYIN = (0, -104)
    BEL = (0, -55)
    YUZ = (0, -130)
    BOSH_K = 1.14
    YUZ_TURI = 'ona'
    TIK_DY = -58
    SOYA = {}
    BOSH_D = ONA_YUZI
    KONTUR_D = 'M-23 -138 Q-24.5 -111 0 -107.5 Q24.5 -111 23 -138 Q22 -159 0 -159 Q-22 -159 -23 -138 Z'

    def __init__(self, sahna, x, y=YER, k=1.0, holat='tizza', libos=ONA_LIBOSI, ochiq_yoqa=False, **kw):
        super().__init__(sahna, x, y, k, dy=self.TIK_DY if holat == 'tik' else 0, **kw)
        self.holat, self.libos, self.ochiq_yoqa = holat, libos, ochiq_yoqa
        if holat == 'qorinda':
            # yuqori tana yerga yaqin: bosh pastda, tirsaklar yerda
            self.dy = 96
            self.YELKA = (31, -121)
            self.L1, self.L2 = 22, 30
            self._dam_nuqta = ((17, -103), 'tashqi')

    def egil(self, kalit, kadrlar=None):
        """Yuqori tanani bel atrofida ogʻdirish (daraja; musbat — oʻngga). Kalit burchak
        koordinata hisobida ham ishlatiladi: `qol(..., sahnada=True)`, `kaftda`, `yuz_sahnada`."""
        self._egil = kalit
        self.p['tana'] = self.s.bur(kalit, kadrlar, nuqta=self.BEL) if kadrlar else self.s.harakat(T(f'rotate({kalit}deg)'), nuqta=self.BEL)
        return self

    def _qol(self, yon):
        sx, sy = self.yelka(yon)
        hy = sy + self.L1 + self.L2
        w = self.QOL_ENI
        u = 1 if yon == 'ch' else -1
        manjet = f'<path d="M{sx - 5.2:g} {hy - 11:g}Q{sx:g} {hy - 9.4:g} {sx + 5.2:g} {hy - 11:g}" class="ohc" stroke-width="2.600"/>'
        uchi = kaft(sx, hy, 8, u, self.sk) + manjet
        return azo((sx, sy), self.L1, self.L2, (w + 2.6, w + .4, w - 1.8), self._qol_st(yon), self.libos, self.libos, uchi, self.sk, qisqa=12)

    def _bosh(self):
        self._soch_ort, orqa, old = ona_soch(self.s, yotgan=self.holat == 'qorinda')
        return self._bosh_guruh(orqa, self.BOSH_D, old)

    def _orqa_soch(self):
        """Uzun soch: tana ortida, lekin bosh bilan birga ogʻadi."""
        ich = getattr(self, '_soch_ort', '')
        if not ich:
            return ''
        return (f'<g {self.p.get("bosh", "")}><g transform="translate(0 {self.BOYIN[1] * (1 - self.BOSH_K):.2f}) scale({self.BOSH_K})">{ich}</g></g>')

    def _soyali(self, d, soya='os'):
        """Mato: naqsh, ustidan yumshoq soya, yupqa toʻq chet."""
        nat = yol(d, self.libos, 0.95 / self.sk)
        return nat + (f'<path d="{d}" class="{self.SOYA.get(soya, soya)}"/>' if self.libos in (ONA_LIBOSI, BUVI_LIBOSI) else '')

    def _etak_soya(self, d):
        return f'<path d="{d}" class="oe"/>'

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        if self.holat == 'qorinda':
            return self._qorinda(qollar)
        burma = lambda d, op='.42': f'<path d="{d}" {boya(self.libos)[1]} stroke-width="1.700" opacity="{op}"/>'
        hoshiya = lambda d, w=2.800: f'<path d="{d}" class="ohc" stroke-width="{w}"/>'
        if self.holat == 'tik':
            def oyoq_svg(z, yon):
                ich = (yol(bolak(z * 10, -32, -9, 9.500, 7), TERI, 0.9 / self.sk)
                       + yol(f'M{z * 5} -7.500C{z * 4.500} -1.500 {z * 7} 0 {z * 11} 0L{z * 18} 0C{z * 23} 0 {z * 22.500} -4.500 {z * 18.500} -5.800C{z * 15.500} -6.800 {z * 14.500} -7 {z * 13.500} -8.500Q{z * 9} -3.500 {z * 5} -7.500Z', '#E07F66', 0.9 / self.sk))
                return f'<g {self.p[f"oyoq_{yon}"]}>{ich}</g>' if f'oyoq_{yon}' in self.p else ich
            d = 'M-20.500 -116C-25 -90 -32 -56 -38.500 -27C-24 -19.500 24 -19.500 38.500 -27C32 -56 25 -90 20.500 -116Z'
            shabada = self.s.tirik({0: T('skewX(-.9deg)'), 50: T('skewX(.9deg)'), 100: T('skewX(-.9deg)')}, 3.8, nuqta=(0, -110))
            etak = (oyoq_svg(-1, 'ch') + oyoq_svg(1, 'ong') + f'<g {shabada}>' + self._soyali(d) + self._etak_soya(d)
                    + burma('M-12 -92C-16 -70 -20 -50 -22 -34M13 -92C17 -70 21 -50 23 -34M1 -84C0 -66 1 -50 0 -36') + hoshiya('M-36.800 -32.500C-22 -25.500 22 -25.500 36.800 -32.500') + '</g>')
        else:
            d = 'M-20 -58C-27 -49 -41 -38 -51 -22C-59.500 -9 -57 0 -48 0C-30 1.200 -12 -1 0 -2.600C12 -1 30 1.200 48 0C57 0 59.500 -9 51 -22C41 -38 27 -49 20 -58Z'
            etak = (self._soyali(d) + self._etak_soya(d)
                    + burma('M-16 -50C-24 -38 -32 -27 -33 -14M16 -50C24 -38 32 -27 33 -14M-5 -47C-9 -34 -10 -24 -8 -14M7 -44C10 -33 11 -24 9 -15')
                    + hoshiya('M-54 -6.500C-32 -4.500 -12 -6.500 0 -8.200C12 -6.500 32 -4.500 54 -6.500'))
        d = 'M-7 -102.500C-15 -102 -22 -100 -25 -94C-28 -80 -23.500 -68 -21 -58L-22.500 -49C-10 -45.500 10 -45.500 22.500 -49L21 -58C23.500 -68 28 -80 25 -94C22 -100 15 -102 7 -102.500Z'
        tana = f'<g {self._nafas()}>' + self._soyali(d) + burma('M-12 -76C-10 -68 -11 -60 -13 -54', '.3') + '</g>'
        boyin = '<path d="M-6 -114V-101C-4 -95 4 -95 6 -101V-114Z" class="t2"/>'
        if self.ochiq_yoqa:
            yoqa = '<path d="M-9.500 -102.500C-15 -86 -8 -73 0 -69C8 -73 15 -86 9.500 -102.500C4 -98 -4 -98 -9.500 -102.500Z" class="t"/>' + hoshiya('M-9.500 -102.500C-15 -86 -8 -73 0 -69C8 -73 15 -86 9.500 -102.500', 2)
        else:
            yoqa = '<path d="M-9 -102.600C-7 -93 7 -93 9 -102.600C6 -105 -6 -105 -9 -102.600Z" class="t2"/>' + hoshiya('M-9.500 -102.300C-7 -92.500 7 -92.500 9.500 -102.300') + hoshiya('M0 -94.500V-84', 1.500)
        kotar = f' transform="translate(0 {self.dy})"' if self.dy else ''
        bosh = self._bosh()
        ort = f'<g{kotar}><g {g("tana")}>{self._orqa_soch()}</g></g>'
        return (f'<g {g("butun")}>{ort}{etak}<g{kotar}><g {g("tana")}>{tana}{boyin}{yoqa}{self._ustki()}{bosh}{qollar}</g></g></g>')

    def _ustki(self):
        return ''

    def _qorinda(self, qollar):
        """Qorni bilan yotgan: orqada tana doʻngligi, oldinda bosh va bilaklar."""
        g = lambda q: self.p.get(q, '')
        tana = self._soyali('M-60 0C-68 -36 -46 -48 -28 -48L28 -48C46 -48 68 -36 60 0Z')
        bosh = self._bosh()
        return (f'<g {g("butun")}>{tana}<g transform="translate(0 {self.dy})"><g {g("tana")}>{self._orqa_soch()}'
                f'{bosh}{qollar}</g></g></g>')


# ---------------- Buvi ----------------

class Buvi(Ona):
    """Buvi: onaning qomati, gulli roʻmol, oppoq soch, koʻzoynak, bargli koʻylak ustidan nimcha.
    Roʻmoli va koʻylagi koʻrinish bilan almashadi."""

    YUZ_TURI = 'buvi'
    SOYA = {'os': 'vs'}

    def __init__(self, sahna, x, y=YER, k=1.0, libos=BUVI_LIBOSI, **kw):
        super().__init__(sahna, x, y, k, libos=libos, **kw)
        self._yuz_ust = buvi_kozoynak(self.KOZ_DX)

    def _bosh(self):
        orqa, old = buvi_soch()
        return self._bosh_guruh(orqa, self.BOSH_D, old)

    def _etak_soya(self, d):
        return ''

    def _ustki(self):
        d = 'M-9.500 -102C-16 -101.500 -21.500 -99.500 -24 -94.500C-26.800 -81 -22.800 -68 -20.500 -58L-22 -49.200C-16.500 -47.500 -10.500 -46.800 -5 -46.500C-3 -62 -3.500 -82 -9.500 -102Z'
        bolak_ = f'<path d="{d}" class="vq"/><path d="M-9 -99.500C-4 -81 -3.300 -62 -5.200 -47" class="ohc" stroke-width="1.600"/>'
        return f'<g {self._nafas()}>{bolak_}<g transform="scale(-1 1)">{bolak_}</g></g>'


# ---------------- Ota ----------------

class Ota(Odam):
    """Ota: tik turgan, koʻylak va shimda. Sochi, soqoli yoki doʻppisi va koʻylagi koʻrinish bilan almashadi."""

    YELKA = (27, -92)
    L1, L2 = 39, 35
    QOL_ENI = 14
    DAM = (9, 11)
    BOYIN = (0, -104)
    BEL = (0, -50)
    YUZ = (0, -130)
    BOSH_K = 1.14
    YUZ_TURI = 'ota'
    KONTUR_D = OTA_YUZI

    def __init__(self, sahna, x, y=YER, k=1.0, libos=OTA_LIBOSI, **kw):
        super().__init__(sahna, x, y, k, dy=-64, **kw)
        self.libos = libos

    def _qol(self, yon):
        sx, sy = self.yelka(yon)
        hy = sy + self.L1 + self.L2
        w = self.QOL_ENI
        uchi = kaft(sx, hy, 8.8, 1 if yon == 'ch' else -1, self.sk) + f'<path d="M{sx - 6:g} {hy - 11:g}Q{sx:g} {hy - 9.4:g} {sx + 6:g} {hy - 11:g}" class="ohc" stroke-width="2.400"/>'
        return azo((sx, sy), self.L1, self.L2, (w + 2.6, w + .4, w - 1.6), self._qol_st(yon), self.libos, self.libos, uchi, self.sk, qisqa=12)

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        ink = 0.95 / self.sk
        oyoq = ''.join(
            f'<g {g("oyoq_ch" if z < 0 else "oyoq_ong")}>' + yol(bolak(z * 11, -112, -11, 19, 14.500), '#5B5470', ink)
            + yol(f'M{z * 3.500} -9C{z * 3} -2 {z * 5} 0 {z * 9} 0L{z * 22} 0C{z * 28.500} 0 {z * 27.500} -5.500 {z * 22.500} -7.200Q{z * 18} -8.500 {z * 17} -10.500Z', '#8A5A44', ink) + '</g>'
            for z in (-1, 1))
        d = 'M-8 -103.500C-18 -103 -26 -101 -28.500 -94C-31 -78 -27 -62 -25 -47C-10 -42.500 10 -42.500 25 -47C27 -62 31 -78 28.500 -94C26 -101 18 -103 8 -103.500Z'
        tana = (f'<g {self._nafas()}>' + yol(d, self.libos, ink) + f'<path d="{d}" fill="url(#sy)"/>'
                f'<path d="M0 -95V-46" {boya(self.libos)[1]} stroke-width="1.600" opacity=".7"/>'
                + ''.join(f'<circle cx="0" cy="{cy}" r="1.400" fill="#fff" opacity=".9"/>' for cy in (-86, -74, -62)) + '</g>')
        boyin = '<path d="M-7 -114V-101C-4 -94 4 -94 7 -101V-114Z" class="t2"/>'
        yoqa = yol('M-8 -104.500L-15.500 -101L-8.500 -91.500L0 -98.500L8.500 -91.500L15.500 -101L8 -104.500Q0 -97.500 -8 -104.500Z', self.libos, ink)
        orqa, self._osti, old = ota_soch()
        return (f'<g {g("butun")}>{oyoq}<g transform="translate(0 {self.dy})"><g {g("tana")}>{tana}{boyin}{yoqa}'
                f'{self._bosh_guruh(orqa, self.KONTUR_D, old)}{qollar}</g></g></g>')


# ---------------- Bolalar ----------------

class Bola(Odam):
    """Bolalar uchun umumiy: qoʻl (yeng + bilak), yumaloq bosh."""

    YUZ_TURI = 'bola'
    KOZ_DX = 10.5
    YUZ_R = 31
    BOSH = (0, -95, 27, 25.5)   # cx, cy, rx, ry
    KAFT = 6
    libos = BOLA_LIBOSI
    yeng_uzun = False

    def _qol(self, yon):
        sx, sy = self.yelka(yon)
        hy = sy + self.L1 + self.L2
        bilak = self.libos if self.yeng_uzun else TERI
        w = self.QOL_ENI
        uchi = kaft(sx, hy, self.KAFT, 1 if yon == 'ch' else -1, self.sk)
        if self.yeng_uzun:
            uchi += f'<path d="M{sx - w * .42:.1f} {hy - 6.5:g}Q{sx:g} {hy - 5.2:g} {sx + w * .42:.1f} {hy - 6.5:g}" style="fill:none;stroke:var(--bh)" stroke-width="1.900" stroke-linecap="round"/>'
        return azo((sx, sy), self.L1, self.L2, (w + 1.6, w + .4 if self.yeng_uzun else w * .86, w * (.9 if self.yeng_uzun else .74)), self._qol_st(yon),
                   self.yeng_rang(), bilak, uchi, self.sk, qisqa=6, yeng=None if self.yeng_uzun or self.yeng_rang() == TERI else .74)

    def yeng_rang(self):
        return self.libos

    def _bosh_shakl(self, orqa='', old=''):
        cx, cy, rx, ry = self.BOSH
        quloq = ''.join(f'<ellipse cx="{cx + z * (rx + .4)}" cy="{cy + 4}" rx="4.700" ry="5.600" class="t2"/><ellipse cx="{cx + z * (rx - .2)}" cy="{cy + 4}" rx="3.700" ry="4.600" class="tt"/>' for z in (-1, 1))
        return self._bosh_guruh(orqa + getattr(self, '_soch_orqa', '') + quloq, bosh_d(cx, cy, rx, ry), old)


class Chaqaloq(Bola):
    """Chaqaloq. holat: 'otirgan', 'tik' (toʻliq tana: koʻtarib turilgan; `burilish` bilan chalqancha
    yotgan), 'qorinda' (qorni bilan, boshini koʻtargan). kiyim: 'kombinezon' yoki 'tagliq'.
    soch: 'kokil' (chaqaloq) yoki 'kalta' (1 yoshdan katta)."""

    YELKA = (17, -45)
    L1, L2 = 17, 15
    QOL_ENI = 11
    DAM = (22, 30)
    BOYIN = (0, -52)
    YUZ = (0, -75)
    BOSH = (0, -78, 27.5, 25.5)
    KAFT = 6.2
    yeng_uzun = True

    def __init__(self, sahna, x, y=YER, k=1.0, holat='otirgan', kiyim='kombinezon', soch='kokil', orqadan=False, libos=BOLA_LIBOSI,
                 orqa_tana=False, **kw):
        super().__init__(sahna, x, y, k, **kw)
        self.holat, self.kiyim, self.soch, self.orqadan, self.libos = holat, kiyim, soch, orqadan, libos
        # orqa_tana: tepadan koʻrinadigan qorni bilan yotgan bola — tananing orqasi, yuz koʻtarilgan
        self.orqa_tana = orqa_tana
        if holat == 'tik':
            self.YELKA, self.L1, self.L2 = (17, -62), 16, 14
            self.BOYIN, self.YUZ, self.BOSH = (0, -68), (0, -92), (0, -95, 27.5, 25.5)
            self.SON, self.O1, self.O2 = (10, -31), 14, 13
            self.dam, self.dam_oyoq = (20, 22), (6, 0)
        elif holat == 'qorinda':
            self.YELKA, self.L1, self.L2 = (21, -20), 13, 17
            self.BOYIN, self.YUZ, self.BOSH = (0, -12), (0, -36), (0, -39, 27.5, 25.5)
            self._dam_nuqta = ((12, -5.5), 'tashqi')
        elif holat == 'emaklash':
            # yondan: chapga qarab emaklaydi; 'ch' — uzoq tomondagi qoʻl/oyoq, 'ong' — yaqin tomondagi
            self.L1, self.L2 = 17.5, 16.5
            self.O1, self.O2 = 25, 21
            self.BOYIN, self.YUZ, self.BOSH = (-15, -50), (-20, -70), (-20, -73, 27.5, 25.5)
            self.SON = (24, -35)

    # --- emaklash: ikkala qoʻl/oyoq bir tomonda (yondan koʻrinish) ---
    EM_YELKA = {'ch': (-9, -42), 'ong': (-13, -39)}
    EM_SON = {'ch': (21, -37), 'ong': (25, -34)}
    EM_KAFT = {'ch': (-11, -8), 'ong': (-15, -5.5)}
    EM_TOVON = {'ch': (44, -9), 'ong': (48, -7)}

    def yelka(self, yon):
        return self.EM_YELKA[yon] if self.holat == 'emaklash' else super().yelka(yon)

    def son(self, yon):
        return self.EM_SON[yon] if self.holat == 'emaklash' else super().son(yon)

    def kaft_dam(self, yon):
        return self.EM_KAFT[yon] if self.holat == 'emaklash' else super().kaft_dam(yon)

    def tovon_dam(self, yon):
        return self.EM_TOVON[yon] if self.holat == 'emaklash' else super().tovon_dam(yon)

    def _qol_st(self, yon):
        if self.holat == 'emaklash' and f'qol_{yon}' not in self.p:
            self.qol(yon, 'dam', tomon='ong')
        return super()._qol_st(yon)

    def _oyoq_st(self, yon):
        if self.holat == 'emaklash' and f'oyoq_{yon}' not in self.p:
            self.oyoq(yon, 'dam', tomon='past')
        return super()._oyoq_st(yon)

    def yeng_rang(self):
        return TERI if self.kiyim == 'tagliq' else self.libos

    def _qol(self, yon):
        if self.kiyim == 'tagliq':
            self.yeng_uzun = False
        return super()._qol(yon)

    def _oyoq(self, yon):
        sx, sy = self.son(yon)
        hy = sy + self.O1 + self.O2
        z = -1 if yon == 'ch' else 1
        rang = TERI if self.kiyim == 'tagliq' else self.libos
        ink = 0.95 / self.sk
        x, y = sx + z * 1.5, hy
        tovon = (yol(f'M{x - 6.2:g} {y - 5.500:g}C{x - 8:g} {y + 1:g} {x - 6.5:g} {y + 8:g} {x:g} {y + 8:g}C{x + 6.5:g} {y + 8:g} {x + 8:g} {y + 1:g} {x + 6.2:g} {y - 5.500:g}Z', TERI, ink)
                 + f'<path d="M{x - 3:g} {y + 7:g}V{y + 4.800:g}M{x:g} {y + 7.300:g}V{y + 5:g}M{x + 3:g} {y + 7:g}V{y + 4.800:g}" class="tc" stroke-width="1.100"/>')
        return azo((sx, sy), self.O1, self.O2, (14.5, 13.4, 11.4), self._oyoq_st(yon), rang, rang, tovon, self.sk, qisqa=5)

    def _soch(self):
        cx, cy, rx, ry = self.BOSH
        if self.orqadan:
            # orqadan: boshning yuqori qismi soch, tepada jingalak
            return (f'<g transform="translate({cx} {cy})"><path d="M{-rx - .8} 4C{-rx - 2.500} {-ry * 1.38:.1f} {rx + 2.500} {-ry * 1.38:.1f} {rx + .8} 4C{rx * .8:.1f} 11 {rx * .45:.1f} 15 0 15.500C{-rx * .45:.1f} 15 {-rx * .8:.1f} 11 {-rx - .8} 4Z" class="bs"/>'
                    f'<path d="M4 -11C-3 -12 -4 -18.500 2 -20C8 -21 11 -15 7 -12M-19 -4C-17 -13 -12 -18 -6 -20.500M19 -2C18 -9 16 -13 13 -16" class="bsc" stroke-width="1.700" opacity=".8"/>{self._bant(0, ry)}</g>')
        if self.soch == 'kalta':
            orqa, old = _ikki_jins(self.s, cy)
            self._soch_orqa = f'<g transform="translate({cx} 0)">{orqa}</g>'
            return f'<g transform="translate({cx} 0)">{old}</g>'
        return f'<g transform="translate({cx} 0)">{kokil_soch(self.s, cy, ry, rx)}{self._bant(cy, ry)}</g>'

    def _yuz(self):
        return '' if self.orqadan else super()._yuz()

    def _bib(self, x0, y0, en, bal):
        """Oʻmizdagi oq yoqacha."""
        d = f'M{-en} {y0}C{-en - 2} {y0 + bal * .9:.1f} {-en * .5:.1f} {y0 + bal} 0 {y0 + bal}C{en * .5:.1f} {y0 + bal} {en + 2} {y0 + bal * .9:.1f} {en} {y0}C{en * .5:.1f} {y0 + 4.500} {-en * .5:.1f} {y0 + 4.500} {-en} {y0}Z'
        return (f'<path d="{d}" class="bl2" stroke-width="{1.7 / self.sk:.2f}" opacity=".7"/><path d="{d}" class="bh"/>'
                f'<path d="M0 {y0 + bal * .82:.1f}C-3.200 {y0 + bal * .66:.1f} -3 {y0 + bal * .47:.1f} -1.300 {y0 + bal * .47:.1f}Q0 {y0 + bal * .48:.1f} 0 {y0 + bal * .58:.1f}Q0 {y0 + bal * .48:.1f} 1.300 {y0 + bal * .47:.1f}C3 {y0 + bal * .47:.1f} 3.200 {y0 + bal * .66:.1f} 0 {y0 + bal * .82:.1f}Z" class="blt"/>')

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        L = self.libos
        ink = 0.95 / self.sk
        chok = lambda d: f'<path d="{d}" {boya(L)[1]} stroke-width="{1.7 / self.sk:.2f}" opacity=".7"/>'
        oyoqcha = lambda x, y, b: (f'<g transform="rotate({b} {x} {y})">' + yol(f'M{x - 6.8:g} {y:g}C{x - 7.4:g} {y - 6:g} {x - 4:g} {y - 9:g} {x:g} {y - 9:g}C{x + 4:g} {y - 9:g} {x + 7.4:g} {y - 6:g} {x + 6.8:g} {y:g}C{x + 6.4:g} {y + 6:g} {x + 3.5:g} {y + 8.400:g} {x:g} {y + 8.400:g}C{x - 3.5:g} {y + 8.400:g} {x - 6.4:g} {y + 6:g} {x - 6.8:g} {y:g}Z', TERI, ink)
                                   + f'<path d="M{x - 3.2:g} {y - 6.200:g}Q{x:g} {y - 3.800:g} {x + 3.2:g} {y - 6.200:g}" class="tc" stroke-width="1.200"/></g>')
        if self.holat == 'qorinda':
            # orqada tana va tovonlar, oldinda bosh va bilaklar
            silkin = self.s.tirik({0: T('rotate(-5deg)'), 50: T('rotate(6deg)'), 100: T('rotate(-5deg)')}, 2.3, nuqta=(44, -12))
            d = 'M-24 0C-32 -20 -24 -30 -6 -31C16 -33 28 -43 45 -34C58 -27 56 -8 44 -2C36 0 30 0 22 0Z'
            tana = (f'<g {silkin}>{oyoqcha(47, -18, 28)}{oyoqcha(53, -31, 8)}</g>' + yol(d, L, ink) + chok('M34 -35C28 -26 28 -14 34 -4'))
            return f'<g {g("butun")}>{tana}<g {g("tana")}>{self._bosh_shakl(old=self._soch())}{qollar}</g></g>'
        if self.holat == 'emaklash':
            d = 'M-25 -36C-27 -52 -18 -56 -4 -55C16 -57 28 -52 36 -44C44 -34 40 -24 28 -24C10 -21 -6 -22 -16 -25C-23 -27 -25 -30 -25 -36Z'
            govda = yol(d, L, ink)
            if self.kiyim == 'tagliq':
                govda += yol('M20 -52C32 -49 38 -42 40 -34C40 -27 34 -24 18 -24.500C24 -33 24 -43 20 -52Z', OQ, ink)
            return (f'<g {g("butun")}>{self._oyoq("ch")}{self._qol("ch")}<g {g("tana")}>{govda}</g>'
                    f'{self._oyoq("ong")}{self._qol("ong")}<g {g("tana")}>{self._bosh_shakl(old=self._soch())}</g></g>')
        if self.holat == 'tik':
            teri = self.kiyim == 'tagliq'
            d = 'M-14 -69C-21 -68 -23 -64 -23 -57C-23 -48 -24 -40 -22 -33C-20 -25 -10 -23 0 -23C10 -23 20 -25 22 -33C24 -40 23 -48 23 -57C23 -64 21 -68 14 -69C6 -72 -6 -72 -14 -69Z'
            govda = yol(d, TERI if teri else L, ink)
            if teri:
                govda += (yol('M-23 -47C-10 -42 10 -42 23 -47C23.500 -41 23 -37 22 -33C20 -25 10 -23 0 -23C-10 -23 -20 -25 -22 -33C-23 -37 -23.500 -41 -23 -47Z', OQ, ink)
                          + '<path d="M-1.800 -52Q0 -50.500 1.800 -52" class="tc" stroke-width="1.300"/>')
            elif self.orqa_tana:
                govda += chok('M0 -62V-30')
            elif not self.orqadan:
                govda += self._bib(0, -69, 11.5, 15.5)
            oyoqlar = self._oyoq('ch') + self._oyoq('ong')
            return (f'<g {g("butun")}>{oyoqlar}<g {g("tana")}><g {self._nafas_bola(-30)}>{govda}</g>{self._bosh_shakl(old=self._soch())}{qollar}</g></g>')
        oyoq = ''.join(
            yol(f'M{z * 3} -14C{z * 8} -21 {z * 26} -17 {z * 32} -10C{z * 35} -4 {z * 30} 1 {z * 22} 1C{z * 12} 2 {z * 2} 0 {z * 1} -5Z', L, ink)
            + oyoqcha(z * 31, -7.5, z * 16) for z in (-1, 1))
        d = 'M-25 -10C-29 -26 -24 -44 -14 -50C-6 -54 6 -54 14 -50C24 -44 29 -26 25 -10C20 -2 -20 -2 -25 -10Z'
        govda = yol(d, L, ink)
        if self.orqadan:
            # orqadan: oyoqlar tana ortida (koʻrinmaydi), chok
            oyoq = ''
            govda += chok('M0 -47V-12')
        else:
            govda += self._bib(0, -51, 12, 16.5)
        return f'<g {g("butun")}><g {g("tana")}><g {self._nafas_bola(-6)}>{govda}</g></g>{oyoq}<g {g("tana")}>{self._bosh_shakl(old=self._soch())}{qollar}</g></g>'

    def _nafas_bola(self, y):
        return self.s.tirik({0: T('none'), 50: T('scale(1.016,1.022)'), 100: T('none')}, 2.6, nuqta=(0, y))


class Yorgak(Bola):
    """Yoʻrgakdagi chaqaloq (0–2 oy): qoʻlda koʻtarib turiladi. (0, 0) yoʻrgakning pastki uchi,
    bosh tepada; qiyalatish uchun `burilish`."""

    YELKA = (0, -40)
    BOYIN = (0, -44)
    YUZ = (0, -60)
    BOSH = (0, -62, 21, 19.5)
    KOZ_DX = 8
    YUZ_ENI = 24

    def __init__(self, sahna, x, y=YER, k=1.0, rang=QUYOSH_OCH, **kw):
        super().__init__(sahna, x, y, k, **kw)
        self.rang = rang

    def _yuz(self):
        # kichik yuz: bola yuzining 0,74 nusxasi
        fx, fy = self.YUZ
        asl_k, asl_e, asl_yuz, asl_q = self.sk, self.KOZ_DX, self.YUZ, self._qara
        self.sk, self.KOZ_DX, self.YUZ, self._qara = self.sk * 0.74, 10.5, (0, 0), (asl_q[0] / 0.74, asl_q[1] / 0.74)
        ich = super()._yuz()
        self.sk, self.KOZ_DX, self.YUZ, self._qara = asl_k, asl_e, asl_yuz, asl_q
        return f'<g transform="translate({fx} {fy}) scale(0.74)">{ich}</g>'

    def chiz(self, qolsiz=()):
        g = lambda q: self.p.get(q, '')
        ink = 0.95 / self.sk
        cx, cy, rx, ry = self.BOSH
        d = 'M-15 -47C-24 -28 -18 -8 -8 -2C-3 2 3 2 8 -2C18 -8 24 -28 15 -47C8 -53 -8 -53 -15 -47Z'
        c = boya(self.rang)[1]
        nafas = self.s.tirik({0: T('none'), 50: T('scale(1.025,1.012)'), 100: T('none')}, 2.8, nuqta=(0, -20))
        orama = (f'<g {nafas}>' + yol(d, self.rang, ink) + f'<path d="M-17 -42C-4 -36 10 -26 16 -12M-19 -30C-8 -26 2 -18 8 -4" {c} stroke-width="{1.8 / self.sk:.2f}"/></g>')
        quloq = ''.join(f'<ellipse cx="{z * (rx + .2)}" cy="{cy + 3}" rx="3.600" ry="4.400" class="tt"/>' for z in (-1, 1))
        bosh = self._bosh_guruh(quloq, bosh_d(cx, cy, rx, ry), kokil_soch(self.s, cy, ry, rx) + self._bant(cy, ry))
        return self._ochish() + f'<g {g("butun")}>{orama}{bosh}</g></g>'


class _Tik(Bola):
    """Tik turgan bola: oyoqlar son atrofida aylanadi."""

    KIYIM = 'shorti'
    etak = KUBIK
    DAM = (12, 14)
    yalang = False          # yalangoyoq: paypoq va poyabzalsiz (masalan, silliq polda oʻynaganda)

    def _poyabzal(self, x, y, z):
        """Tuflicha (yoki yalangoyoq kaft). z: uchi qaysi tomonda."""
        ink = 0.95 / self.sk
        d = f'M{x - z * 5.6:g} {y - 8.5:g}C{x - z * 7:g} {y - 3:g} {x - z * 5.500:g} {y:g} {x - z * 1:g} {y:g}L{x + z * 9.5:g} {y:g}C{x + z * 15:g} {y:g} {x + z * 14:g} {y - 5:g} {x + z * 10:g} {y - 6.300:g}Q{x + z * 6.5:g} {y - 7.200:g} {x + z * 5.6:g} {y - 9:g}Z'
        if self.yalang:
            return yol(d, TERI, ink) + f'<path d="M{x + z * 9.5:g} {y - 1.200:g}v-2.200M{x + z * 6.8:g} {y - .8:g}v-2.200" class="tc" stroke-width="1.100"/>'
        return (yol(d, '#E07F66', ink) + f'<path d="M{x - z * 5:g} {y - .9:g}H{x + z * 11.5:g}" stroke="#fff" stroke-width="1.900" stroke-linecap="round" fill="none"/>')

    def _oyoq_tik(self, yon):
        z = -1 if yon == 'ch' else 1
        hx, hy = self.SON[0] * z, self.SON[1]
        ink = 0.95 / self.sk
        paypoq = '' if self.yalang else yol(f'M{hx - 5:g} -15.500Q{hx:g} -14 {hx + 5:g} -15.500L{hx + 4.6:g} -8.500H{hx - 4.6:g}Z', OQ, ink)
        return (f'<g {self.p.get("oyoq_" + yon, "")}>' + yol(bolak(hx, hy, -10, 10.8, 8), TERI, ink) + paypoq + self._poyabzal(hx, 0, z) + '</g>')

    def _kiyim(self):
        ink = 0.95 / self.sk
        yx, yy = self.YELKA
        by = self.BOYIN[1]
        sy = self.SON[1]
        L = self.libos
        c = boya(L)[1]
        nafas = self.s.tirik({0: T('none'), 50: T('scale(1.014,1.018)'), 100: T('none')}, 2.9, nuqta=(0, sy))
        hoshiya = lambda d, w=2.200: f'<path d="{d}" style="fill:none;stroke:var(--bh)" stroke-width="{w}" stroke-linecap="round"/>'
        if self.KIYIM == 'koylak':
            bel = sy + 4
            d = f'M-9 {by - 1}C{-yx + 2} {by - .5} {-yx - 1} {yy - 3} {-yx - 1.5} {yy}C{-yx - 1} {yy + 12} {-yx - 6} {bel - 12} {-yx - 11} {bel - 1}C{-yx + 2} {bel + 6} {yx - 2} {bel + 6} {yx + 11} {bel - 1}C{yx + 6} {bel - 12} {yx + 1} {yy + 12} {yx + 1.5} {yy}C{yx + 1} {yy - 3} {yx - 2} {by - .5} 9 {by - 1}Q0 {by + 4} -9 {by - 1}Z'
            chayqal = self.s.tirik({0: T('skewX(-1.4deg)'), 50: T('skewX(1.4deg)'), 100: T('skewX(-1.4deg)')}, 3.1, nuqta=(0, yy))
            return (f'<g {chayqal}>' + yol(d, L, ink) + f'<path d="M-6 {yy + 16}Q-9 {bel - 8} -10.500 {bel - 2}M6 {yy + 16}Q9 {bel - 8} 10.500 {bel - 2}" {c} stroke-width="1.500" opacity=".7"/>'
                    + hoshiya(f'M{-yx - 9.3} {bel - 4.8}C{-yx + 2} {bel + 1.6} {yx - 2} {bel + 1.6} {yx + 9.3} {bel - 4.8}', 2.500) + '</g>'
                    + hoshiya(f'M-9.500 {by - .6}Q0 {by + 6} 9.500 {by - .6}', 2.500))
        bel = sy - 8
        d = f'M-9 {by - 1}C{-yx + 2} {by - .5} {-yx - 1.5} {yy - 3} {-yx - 1.5} {yy}L{-yx - 3} {bel}Q0 {bel + 5} {yx + 3} {bel}L{yx + 1.5} {yy}C{yx + 1.5} {yy - 3} {yx - 2} {by - .5} 9 {by - 1}Q0 {by + 5} -9 {by - 1}Z'
        sh = f'M{-yx - 2} {bel - 3}H{yx + 2}L{yx + 4} {sy + 8.5}Q{yx - 6} {sy + 12} 1.500 {sy + 9.5}L0 {sy + 3}L-1.500 {sy + 9.5}Q{-yx + 6} {sy + 12} {-yx - 4} {sy + 8.5}Z'
        return (yol(sh, self.etak, ink) + f'<path d="{sh}" fill="url(#sy)"/><g {nafas}>' + yol(d, L, ink) + '</g>' + hoshiya(f'M-9.500 {by - .6}Q0 {by + 6} 9.500 {by - .6}'))

    def _sochlar(self):
        return '', ''

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        orqa, old = self._sochlar()
        return (f'<g {g("butun")}>{self._oyoq_tik("ch")}{self._oyoq_tik("ong")}<g {g("tana")}>{self._kiyim()}'
                f'{self._bosh_shakl(orqa, old)}{qollar}</g></g>')


class Kichkintoy(_Tik):
    """Kichkintoy (1–3 yosh), tik turgan."""

    YELKA = (17, -64)
    L1, L2 = 17, 15
    QOL_ENI = 10.5
    BOYIN = (0, -70)
    YUZ = (0, -92)
    BOSH = (0, -95, 27, 25.5)
    SON = (9, -30)

    def _sochlar(self):
        return _ikki_jins(self.s, self.BOSH[1])


class Dugona(Kichkintoy):
    """Bolaning tengdosh oʻrtogʻi (qiz, 1–3 yosh): sochi va koʻylagi opaniki kabi (koʻrinish bilan almashadi).
    Koʻylak ranglari bola kiyimi ranglarida yoʻq: ikkalasi doim ajralib turadi."""

    KIYIM = 'koylak'
    libos = OPA_LIBOSI

    def _sochlar(self):
        return _opa_sochi(self.s, self.BOSH[1], kichik=True)


def bant(cy, ry):
    """Chaqaloq qiz: jingalak tagida bant."""
    y = cy - ry + 3
    return ('<g class="j-qiz">' + yol(f'M0 {y}C-6 {y - 8} -14 {y - 5} -12 {y + 1}C-11 {y + 6} -5 {y + 5} 0 {y}C6 {y - 8} 14 {y - 5} 12 {y + 1}C11 {y + 6} 5 {y + 5} 0 {y}Z', ANOR, 0.7)
            + f'<circle cx="0" cy="{y}" r="2.800" fill="#C24A45"/></g>')


def _ikki_jins(s, cy, turi='kichik'):
    """Bosh qahramon bola: oʻgʻil va qiz sochi bir rasmda, koʻrinish faqat bittasini koʻrsatadi."""
    orqa, old = _ikki_kokil(s, cy, kichik=turi == 'kichik')
    return f'<g class="j-qiz">{orqa}</g>', f'<g class="j-ogil">{kalta_soch(s, cy, turi)}</g><g class="j-qiz">{old}</g>'


def _opa_sochi(s, cy, kichik=False, orim=3):
    """Opa yoki oʻrtoq qiz: uch xil soch bir rasmda, koʻrinish bittasini koʻrsatadi."""
    turlar = {'kokil': _ikki_kokil(s, cy, kichik), 'orim': opa_orim(s, cy, orim), 'kalta': opa_kalta(cy)}
    return tuple(''.join(f'<g class="p-{nom}">{juft[i]}</g>' for nom, juft in turlar.items()) for i in (0, 1))


def _ikki_kokil(s, cy, kichik=False):
    """Qizlar sochi: ikki kokil, qizil bant. Kokillar sekin tebranadi."""
    orqa, bant = '', ''
    for z in (-1, 1):
        teb = s.tirik({0: T('rotate(-5deg)'), 50: T('rotate(6deg)'), 100: T('rotate(-5deg)')}, 2.5, nuqta=(z * 24, cy - 8))
        kk = (f'M{z * 20} {cy - 15}C{z * 34} {cy - 22} {z * 40} {cy - 10} {z * 36.5} {cy + 1}C{z * 35} {cy + 7} {z * 31} {cy + 9} {z * 27.5} {cy + 8}C{z * 29} {cy + 1} {z * 26} {cy - 4} {z * 22} {cy - 7}Z' if kichik else
              f'M{z * 21} {cy - 14}C{z * 38} {cy - 21} {z * 44} {cy - 4} {z * 40} {cy + 12}C{z * 38} {cy + 21} {z * 33} {cy + 26} {z * 28.5} {cy + 26}C{z * 31} {cy + 15} {z * 28} {cy + 4} {z * 23} {cy - 2}Z')
        chiz = f'M{z * 29} {cy - 13}C{z * 35} {cy - 10} {z * 35.5} {cy - 3} {z * 33} {cy + 3}' if kichik else f'M{z * 30} {cy - 12}C{z * 37} {cy - 6} {z * 37.500} {cy + 6} {z * 34} {cy + 16}'
        orqa += f'<g {teb}><path d="{kk}" class="bs"/><path d="{chiz}" class="bsc" stroke-width="1.600" opacity=".7"/></g>'
        x, y = z * 24.500, cy - 11
        bant += (yol(f'M{x} {y}C{x - 5} {y - 8} {x + z * 2 - 1} {y - 11} {x + z * 1} {y - 1}C{x + z * 9} {y - 6} {x + z * 11} {y + 1} {x + z * 1} {y + 1}Z', ANOR, 0.5)
                 + yol(f'M{x} {y}C{x - 4 - z * 3} {y + 8} {x + z * 5} {y + 10} {x + z * 1.500} {y + 1}Z', ANOR, 0.5) + f'<circle cx="{x}" cy="{y}" r="2.400" fill="#C24A45"/>')
    orqa += f'<ellipse cx="0" cy="{cy - 3}" rx="27.500" ry="26.500" class="bs"/>'
    old = (f'<g transform="translate(0 {cy})"><path d="M-25.800 2C-31 -20 -18 -29.500 0 -29.500C18 -29.500 31 -20 25.800 2C24 -8 19 -14 11.500 -18C7 -13 3 -11 0 -11C-3 -11 -7 -13 -11.500 -18C-19 -14 -24 -8 -25.800 2Z" class="bs"/>'
           f'<path d="M-20.500 -13C-17 -20 -11 -23.500 -5 -25M5 -25C12 -23.500 18 -20 21 -12.500" class="bsc" stroke-width="1.700" opacity=".8"/></g>' + bant)
    return orqa, old


class Ogil(_Tik):
    """Oʻgʻil bola (4–8 yosh)."""

    YELKA = (16.5, -93)
    L1, L2 = 21, 19
    QOL_ENI = 9.5
    KAFT = 5.8
    BOYIN = (0, -99)
    YUZ = (0, -121)
    BOSH = (0, -124, 26, 25)
    SON = (9, -46)

    def _sochlar(self):
        return _ikki_jins(self.s, self.BOSH[1], 'katta')


class Qiz(Ogil):
    """Qiz bola (4–8 yosh): opa yoki oʻrtoq. Sochi (kokil, oʻrim, kalta) va koʻylagi koʻrinish bilan almashadi."""

    KIYIM = 'koylak'
    libos = OPA_LIBOSI
    ORIM = 5

    def _sochlar(self):
        return _opa_sochi(self.s, self.BOSH[1], orim=self.ORIM)
