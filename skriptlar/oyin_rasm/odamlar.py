"""Odam qahramonlar: ona, ota, chaqaloq, kichkintoy, qiz, oʻgʻil. Hammasi bitta uslubda:
katta bosh, yumshoq shakl, bir xil yuz, 2,5px kontur. Bola har yoshda sariq (Quyosh) kiyimda,
ona yashil-moviy (Muhit) libosda: sahnada kim kimligi darhol bilinadi.

Har qahramon `Odam` vorisi. Koordinata: (0, 0) yerdagi oʻrta nuqta, y yuqoriga manfiy.
Qoʻl va oyoq ikki boʻlakli; kaft/tovon nuqtasi beriladi, burchaklar hisoblanadi (asos.kaft_yoli).
"""
import math

from .asos import (ANOR, AQL, JAMIYAT, KONTUR, KUBIK, KULRANG, KULRANG_OCH, MUHIT, OQ, PUSHTI, QUYOSH, QUYOSH_OCH,
                   SIYOH, TERI, TOPCHA, YER, YURAKCHA, O, T, boglam_style, kaft_yoli, kapsula, n, uch)

SOCH = SIYOH

# Muqobil yuz qatlami -> u yashiradigan asosiy qatlam
MUQOBIL = {
    'koz_kulgi': 'koz_ochiq', 'koz_yumuq': 'koz_ochiq',
    'ogiz_ochiq': 'ogiz', 'ogiz_o': 'ogiz', 'ogiz_xafa': 'ogiz', 'ogiz_til': 'ogiz', 'ogiz_mmm': 'ogiz',
    'qosh_baland': 'qosh', 'qosh_xafa': 'qosh',
}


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


class Odam:
    """Umumiy qahramon. Vorislar YELKA, L1, L2, DAM, BOYIN, YUZ va `_tana()` ni beradi."""

    YELKA = (20, -90)
    L1, L2 = 30, 28
    QOL_ENI = 12
    DAM = (14, 20)          # dam holati: yelka va tirsak burchagi (tashqariga, ichkariga)
    BOYIN = (0, -100)
    YUZ = (0, -130)         # koʻzlar chizigʻining oʻrtasi (qoʻl koordinatasida)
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

    def qol(self, yon, kalit='dam', yol=None, tomon='tashqi', sahnada=False):
        """Qoʻl: kalit — harakatsiz holatdagi kaft nuqtasi; yol — {foiz: nuqta}. 'dam' = dam holati."""
        kalit = self._nuqta(kalit, yon, sahnada)
        yol = {p: self._nuqta(v, yon, sahnada) for p, v in yol.items()} if yol else None
        self._kaft[yon] = (kalit, yol)
        self.p[f'qol_{yon}'] = kaft_yoli(self.s, self.yelka(yon), self.L1, self.L2, kalit, yol, tomon)
        return self

    def kaftda(self, yon, ich, ichki=False, siljish=(0, 0)):
        """Kaftdagi narsa: `ich` (0, 0) nuqta atrofida chizilgan SVG; kaft bilan birga yuradi.
        ichki=False: sahna koordinatasida (qahramondan tashqarida chiziladi).
        ichki=True: qahramonning oʻz koordinatasida (`chiz(quchoq=...)` orqali ichida chiziladi).
        siljish: kaftdan narsa markazigacha (qoʻl koordinatasida)."""
        kalit, yol = self._kaft.get(yon) or (self.kaft_dam(yon), None)
        f = (lambda v: (v[0] + siljish[0], v[1] + siljish[1])) if ichki else (lambda v: self.sahnaga(v[0] + siljish[0], v[1] + siljish[1]))
        st = self.s.yur(f(kalit), {p: f(v) for p, v in yol.items()} if yol else None)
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
        oraliq, t = [], a
        while t < b - 0.01:
            oraliq.append((t, min(t + qadam * 0.6, b)))
            t += qadam
        return self.qatlam('ogiz_ochiq', *oraliq, kalit=kalit)

    def uxla(self):
        return self.qatlam('koz_yumuq')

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

    def _qatlam_style(self, nom):
        """Qatlamning opacity uslubi (asosiy qatlamlar muqobillari koʻringanda yashirinadi)."""
        if nom in MUQOBIL:
            if nom not in self._q:
                return 'style="opacity:0"'
            oraliq, kalit = self._q[nom]
            return self.s.korin(*oraliq, kalit=kalit) if oraliq else ''
        yashir, doim, kalit = [], False, False
        for m, asosiy in MUQOBIL.items():
            if asosiy == nom and m in self._q:
                oraliq, k = self._q[m]
                doim = doim or not oraliq
                yashir += oraliq
                kalit = kalit or k
        if doim:
            return 'style="opacity:0"'
        return self.s.yashirin(*_birlashma(yashir), kalit=kalit) if yashir else ''

    def _yuz(self):
        """Yuz qatlamlari: yonoq, qosh, koʻz, ogʻiz. Koordinata bosh ichida (masshtabdan oldin)."""
        fx, fy = self.YUZ
        e = self.KOZ_DX
        tur = self.YUZ_TURI
        kk = self.sk * self.BOSH_K
        ing = (1.9 if tur != 'ota' else 2.5) / kk
        qal = 2.7 / kk
        st = self._qatlam_style
        ona = tur == 'ona'
        rx, ry = {'ona': (3.4, 4.6), 'ota': (3.3, 4.4)}.get(tur, (3.7, 5.0))
        ycx, yrx, yry = {'ona': (15.5, 5, 3.3), 'ota': (15.5, 4.6, 3)}.get(tur, (17, 5.4, 3.6))
        my = {'ona': 0, 'ota': 0.5}.get(tur, -1.5)
        chiziq = f'fill="none" stroke="{SIYOH}" stroke-linecap="round" stroke-linejoin="round"'
        qosh = f'M{-e - 4.5} -10 Q{-e} -13 {-e + 4.5} -10.5 M{e - 4.5} -10.5 Q{e} -13 {e + 4.5} -10'
        qosh_xafa = f'M{-e - 4.5} -9 Q{-e} -11 {-e + 4.5} -14 M{e - 4.5} -14 Q{e} -11 {e + 4.5} -9'
        kiprik = (f'<path d="M{-e - 4.1} -2.2 L{-e - 7.1} -4.4 M{e + 4.1} -2.2 L{e + 7.1} -4.4" {chiziq} stroke-width="{ing:.2f}"/>') if ona else ''
        kiprik_yumuq = (f'<path d="M{-e - 4.5} -0.5 L{-e - 7.2} 1.6 M{e + 4.5} -0.5 L{e + 7.2} 1.6" {chiziq} stroke-width="{ing:.2f}"/>') if ona else ''
        if ona:
            ogiz = f'<path d="M-6.5 11.5 Q0 13.2 6.5 11.5 Q0 19.5 -6.5 11.5 Z" fill="{YURAKCHA}" stroke="{SIYOH}" stroke-width="{ing:.2f}" stroke-linejoin="round"/>'
        else:
            ogiz = f'<path d="M-5.5 {11.5 + my} Q0 {17.5 + my} 5.5 {11.5 + my}" {chiziq} stroke-width="{2.4 / kk:.2f}"/>'
        qis = self._qis or ''
        mmm = ''
        if 'ogiz_mmm' in self._q:
            # yumuq lablar («mmm» deb gʻoʻngʻillash): faqat ishlatilgan rasmda chiziladi
            lab = (f'<path d="M-5.5 {13 + my} Q-2.7 {10.6 + my} 0 {12.2 + my} Q2.7 {10.6 + my} 5.5 {13 + my} Q0 {17 + my} -5.5 {13 + my} Z" '
                   f'fill="{YURAKCHA}" stroke="{SIYOH}" stroke-width="{ing:.2f}" stroke-linejoin="round"/>') if ona else ''
            mmm = (f'<g {st("ogiz_mmm")}>{lab}<path d="M-5.5 {13 + my} Q0 {14.4 + my} 5.5 {13 + my}" {chiziq} stroke-width="{2.2 / kk:.2f}"/></g>')
        return f'''<g transform="translate({n(float(fx + self._qara[0]))} {n(float(fy + self._qara[1]))})"><g {self._qara_st}>
<ellipse cx="{-ycx}" cy="9.5" rx="{yrx}" ry="{yry}" fill="{PUSHTI}"/><ellipse cx="{ycx}" cy="9.5" rx="{yrx}" ry="{yry}" fill="{PUSHTI}"/>
<g {st('qosh')}><path d="{qosh}" {chiziq} stroke-width="{ing:.2f}"/></g>
<g {st('qosh_baland')}><path d="{qosh}" {chiziq} stroke-width="{ing:.2f}" transform="translate(0 -3.5)"/></g>
<g {st('qosh_xafa')}><path d="{qosh_xafa}" {chiziq} stroke-width="{ing:.2f}"/></g>
<g {st('koz_ochiq')}><g {qis}><ellipse cx="{-e}" cy="0" rx="{rx}" ry="{ry}" fill="{SIYOH}"/><ellipse cx="{e}" cy="0" rx="{rx}" ry="{ry}" fill="{SIYOH}"/>
<circle cx="{-e + 1.2}" cy="-1.8" r="1.3" fill="{OQ}"/><circle cx="{e + 1.2}" cy="-1.8" r="1.3" fill="{OQ}"/>{kiprik}</g></g>
<g {st('koz_kulgi')}><path d="M{-e - 4.5} 1.5 Q{-e} -4.5 {-e + 4.5} 1.5 M{e - 4.5} 1.5 Q{e} -4.5 {e + 4.5} 1.5" {chiziq} stroke-width="{qal:.2f}"/></g>
<g {st('koz_yumuq')}><path d="M{-e - 4.5} -0.5 Q{-e} 4 {-e + 4.5} -0.5 M{e - 4.5} -0.5 Q{e} 4 {e + 4.5} -0.5" {chiziq} stroke-width="{qal:.2f}"/>{kiprik_yumuq}</g>
<g {st('ogiz')}>{ogiz}</g>
<g {st('ogiz_ochiq')}><path d="M-7 {10.5 + my} Q0 {9.8 + my} 7 {10.5 + my} Q6.5 {20.5 + my} 0 {20.5 + my} Q-6.5 {20.5 + my} -7 {10.5 + my} Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{ing:.2f}" stroke-linejoin="round"/></g>
<g {st('ogiz_o')}><ellipse cx="0" cy="{15 + my}" rx="3.6" ry="4.2" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{ing:.2f}"/></g>
<g {st('ogiz_xafa')}><path d="M-5.5 {17 + my} Q0 {12 + my} 5.5 {17 + my}" {chiziq} stroke-width="{2.4 / kk:.2f}"/></g>
<g {st('ogiz_til')}><path d="M-6.5 {11.5 + my} Q0 {16 + my} 6.5 {11.5 + my}" {chiziq} stroke-width="{2.4 / kk:.2f}"/><path d="M-3.4 {14 + my} Q-3.8 {21.5 + my} 0 {21.5 + my} Q3.8 {21.5 + my} 3.4 {14 + my} Z" fill="{YURAKCHA}" stroke="{SIYOH}" stroke-width="{ing:.2f}" stroke-linejoin="round"/></g>{mmm}
</g></g>'''

    def _bosh_guruh(self, orqa, kontur_d, old):
        """Bosh: orqa soch, yuz konturi, old soch, yuz qatlamlari (kontur ichida qirqilgan)."""
        kid = self.s.yangi_id('q')
        sw = KONTUR / (self.sk * self.BOSH_K)
        ochish = ''
        yopish = ''
        if self.BOSH_K != 1:
            ochish = f'<g transform="translate(0 {self.BOYIN[1] * (1 - self.BOSH_K):.2f}) scale({self.BOSH_K})">'
            yopish = '</g>'
        return (f'<g {self.p.get("bosh", "")}>{ochish}{orqa}'
                f'<path d="{kontur_d}" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                f'<clipPath id="{kid}"><path d="{kontur_d}"/></clipPath>'
                f'<g clip-path="url(#{kid})">{self._yuz()}</g>{old}{getattr(self, "_ust", "")}{yopish}</g>')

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
    KONTUR_D = 'M-23 -138 Q-24.5 -111 0 -107.5 Q24.5 -111 23 -138 Q22 -159 0 -159 Q-22 -159 -23 -138 Z'

    def __init__(self, sahna, x, y=YER, k=1.0, holat='tizza', libos=MUHIT, ochiq_yoqa=False, **kw):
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
        sw = KONTUR / self.sk
        sx, sy = self.yelka(yon)
        hy = sy + self.L1 + self.L2
        w = self.QOL_ENI
        uchi = (f'<circle cx="{n(float(sx))}" cy="{n(float(hy))}" r="8" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
                f'<rect x="{sx - w / 2 - 1.3:g}" y="{hy - 13.5:g}" width="{w + 2.6:g}" height="6.5" rx="2.6" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>')
        st = self._qol_st(yon)
        return (f'<g {st[0]}>' + kapsula(sx, sy, sx, sy + self.L1, w, self.libos, sw)
                + f'<g {st[1]}>' + kapsula(sx, sy + self.L1, sx, hy - 9, w, self.libos, sw) + uchi + '</g></g>')

    def _bosh(self):
        orqa = f'<circle cx="2" cy="-166" r="10" fill="{SOCH}"/><ellipse cx="0" cy="-135" rx="27.5" ry="27" fill="{SOCH}"/>'
        sw = KONTUR / (self.sk * self.BOSH_K)
        orqa += ''.join(
            f'<circle cx="{z * 23.5}" cy="-130" r="4.2" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
            f'<circle cx="{z * 24.5}" cy="-123.5" r="2.3" fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="{1.4 / self.sk:.2f}"/>' for z in (-1, 1))
        old = (f'<path d="M-24.5 -132 Q-27 -160 0 -161 Q27 -160 24.5 -132 Q23.5 -147 8 -153 Q-11 -150.5 -24.5 -132 Z" fill="{SOCH}"/>'
               f'<path d="M8 -153 Q5 -157.5 4.5 -160.5" fill="none" stroke="{KULRANG}" stroke-width="1.2" stroke-linecap="round"/>')
        return self._bosh_guruh(orqa, self.KONTUR_D, old)

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        sw = KONTUR / self.sk
        ing = 1.9 / self.sk
        L = self.libos
        if self.holat == 'qorinda':
            return self._qorinda(qollar)
        if self.holat == 'tik':
            # oyoq qismi berilsa (qism('oyoq_ong', ...)), oyoq son (±10, -30) atrofida harakatlanadi: tepish
            def oyoq_svg(z, yon):
                ich = (kapsula(z * 10, -30, z * 10, -9, 8, TERI, sw)
                       + f'<path d="M{z * 4} -9.5 Q{z * 3} 0 {z * 8} 0 L{z * 20} 0 Q{z * 24} -0.5 {z * 22.5} -5 Q{z * 19} -9.5 {z * 16} -9.5 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
                return f'<g {self.p[f"oyoq_{yon}"]}>{ich}</g>' if f'oyoq_{yon}' in self.p else ich
            oyoq = oyoq_svg(-1, 'ch') + oyoq_svg(1, 'ong')
            etak = (oyoq + f'<path d="M-20.5 -115 Q-26 -84 -37 -26 Q0 -17 37 -26 Q26 -84 20.5 -115 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                    f'<path d="M-35.3 -35 Q0 -26.5 35.3 -35 L37 -26 Q0 -17 -37 -26 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                    f'<path d="M-13 -92 Q-17 -66 -19 -46 M13 -92 Q17 -66 19 -46" fill="none" stroke="{SIYOH}" stroke-width="{ing:.2f}" stroke-linecap="round" opacity="0.45"/>')
        else:
            etak = (f'<path d="M-20.5 -57 Q-30 -45 -47 -24 Q-58 -9 -53 0 L53 0 Q58 -9 47 -24 Q30 -45 20.5 -57 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                    f'<path d="M-54.6 -9 Q0 -1 54.6 -9 Q56 -4 53 0 L-53 0 Q-56 -4 -54.6 -9 Z" fill="{QUYOSH_OCH}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                    f'<path d="M-22 -30 Q-24 -20 -22 -11 M22 -30 Q24 -20 22 -11" fill="none" stroke="{SIYOH}" stroke-width="{ing:.2f}" stroke-linecap="round" opacity="0.45"/>')
        tana = (f'<path d="M-7 -102 Q-18 -101 -24 -95 Q-27 -78 -21 -58 L-23 -49 L23 -49 L21 -58 Q27 -78 24 -95 Q18 -101 7 -102 Z" fill="{L}"/>'
                f'<path d="M-7 -102 Q-18 -101 -24 -95 Q-27 -78 -21 -58 M7 -102 Q18 -101 24 -95 Q27 -78 21 -58" fill="none" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
        boyin = f'<path d="M-5.5 -112 L-5.5 -100 Q0 -94 5.5 -100 L5.5 -112 Z" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        if self.ochiq_yoqa:
            # koʻkrak ochiq (teri-teriga): keng oʻyiq
            yoqa = f'<path d="M-9 -103 Q-17 -84 0 -68 Q17 -84 9 -103 Q0 -98 -9 -103 Z" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            tugma = ''
        else:
            yoqa = f'<path d="M-6.5 -103 Q-15 -102 -14 -93.5 Q-6 -92.5 0 -98.5 Q6 -92.5 14 -93.5 Q15 -102 6.5 -103 Q0 -96.5 -6.5 -103 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            tugma = ''.join(f'<circle cx="0" cy="{cy}" r="1.6" fill="{SIYOH}" opacity="0.55"/>' for cy in (-86, -77))
        kotar = f' transform="translate(0 {self.dy})"' if self.dy else ''
        return (f'<g {g("butun")}>{etak}<g{kotar}><g {g("tana")}>{tana}{boyin}{yoqa}{tugma}'
                f'{self._bosh()}{qollar}</g></g></g>')

    def _qorinda(self, qollar):
        """Qorni bilan yotgan: orqada tana doʻngligi, oldinda bosh va bilaklar."""
        g = lambda q: self.p.get(q, '')
        sw = KONTUR / self.sk
        L = self.libos
        tana = (f'<path d="M-60 0 Q-66 -40 -30 -47 L30 -47 Q66 -40 60 0 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
        yoqa = f'<path d="M-15 -6 Q0 3 15 -6 L13 0 L-13 0 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        return (f'<g {g("butun")}>{tana}<g transform="translate(0 {self.dy})"><g {g("tana")}>'
                f'{self._bosh()}{qollar}</g></g></g>')


# ---------------- Ota ----------------

class Ota(Odam):
    """Ota: tik turgan, koʻk koʻylak va shimda."""

    YELKA = (27, -92)
    L1, L2 = 39, 35
    QOL_ENI = 14
    DAM = (9, 11)
    BOYIN = (0, -104)
    BEL = (0, -50)
    YUZ = (0, -130)
    BOSH_K = 1.14
    YUZ_TURI = 'ota'
    KONTUR_D = 'M-23.5 -138 Q-25 -110.5 0 -107 Q25 -110.5 23.5 -138 Q22 -159 0 -159 Q-22 -159 -23.5 -138 Z'

    def __init__(self, sahna, x, y=YER, k=1.0, libos=AQL, **kw):
        super().__init__(sahna, x, y, k, dy=-64, **kw)
        self.libos = libos

    def _qol(self, yon):
        sw = KONTUR / self.sk
        sx, sy = self.yelka(yon)
        hy = sy + self.L1 + self.L2
        uchi = f'<circle cx="{n(float(sx))}" cy="{n(float(hy))}" r="8.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
        st = self._qol_st(yon)
        return (f'<g {st[0]}>' + kapsula(sx, sy, sx, sy + self.L1, self.QOL_ENI, self.libos, sw)
                + f'<g {st[1]}>' + kapsula(sx, sy + self.L1, sx, hy - 9, self.QOL_ENI, self.libos, sw) + uchi + '</g></g>')

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        sw = KONTUR / self.sk
        ing = 1.9 / self.sk
        L = self.libos
        oyoq = ''.join(
            f'<g {g("oyoq_ch" if z < 0 else "oyoq_ong")}>' + kapsula(z * 11, -112, z * 11, -12, 16, KULRANG, sw)
            + f'<path d="M{z * 3} -10 Q{z * 2} 0 {z * 7} 0 L{z * 23} 0 Q{z * 27.5} -0.5 {z * 26} -5.5 Q{z * 22} -10.5 {z * 17} -10.5 Z" fill="{TOPCHA}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/></g>'
            for z in (-1, 1))
        tana = (f'<path d="M-8 -103 Q-21 -102 -27.5 -95 Q-29 -75 -24 -48 Q0 -43 24 -48 Q29 -75 27.5 -95 Q21 -102 8 -103 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                f'<path d="M0 -97 L0 -47" stroke="{SIYOH}" stroke-width="{ing:.2f}" opacity="0.5"/>'
                + ''.join(f'<circle cx="0" cy="{cy}" r="1.5" fill="{SIYOH}" opacity="0.6"/>' for cy in (-86, -74, -62)))
        boyin = f'<path d="M-6.5 -112 L-6.5 -100 Q0 -94 6.5 -100 L6.5 -112 Z" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        yoqa = f'<path d="M-7.5 -104 L-15 -100.5 L-8 -91.5 L0 -98 L8 -91.5 L15 -100.5 L7.5 -104 Q0 -97.5 -7.5 -104 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        swb = KONTUR / (self.sk * self.BOSH_K)
        orqa = ''.join(f'<circle cx="{z * 23.5}" cy="-130" r="4.4" fill="{TERI}" stroke="{SIYOH}" stroke-width="{swb:.2f}"/>' for z in (-1, 1))
        old = f'<path d="M-24.5 -133 Q-28 -161.5 0 -162 Q28 -161.5 24.5 -133 Q23.5 -143 20 -148 Q6 -151 -10 -152.5 Q-21 -146 -24.5 -133 Z" fill="{SOCH}"/>'
        return (f'<g {g("butun")}>{oyoq}<g transform="translate(0 {self.dy})"><g {g("tana")}>{tana}{boyin}{yoqa}'
                f'{self._bosh_guruh(orqa, self.KONTUR_D, old)}{qollar}</g></g></g>')


# ---------------- Bolalar ----------------

def _ellips_d(cx, cy, rx, ry):
    return f'M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z'


KOKIL = 'M-7 {a} Q-7 {b} 3 {c} Q-1 {d} 5.5 {e} Q10 {f} 8.5 {g} Q0 {h} -7 {a} Z'


def _kokil(tepa):
    """Chaqaloq kokili: bosh tepasidagi jingalak. tepa: bosh ellipsining yuqori nuqtasi (y)."""
    t = tepa
    return f'<path d="M-7 {t + 2} Q-7 {t - 9.5} 3 {t - 11} Q-1 {t - 6} 5.5 {t - 4.5} Q10 {t - 2.5} 8.5 {t + 3} Q0 {t - 1} -7 {t + 2} Z" fill="{SOCH}"/>'


def _kalta_soch(cy):
    """Kichkintoy sochi: yonga taralgan kalta soch. cy: bosh markazi (y)."""
    d = cy + 95
    return (f'<g transform="translate(0 {d})"><path d="M-25.5 -97 Q-29 -122.5 0 -123 Q29 -122.5 25.5 -97 Q23 -109 10 -113.5 Q-6 -105 -25.5 -97 Z" fill="{SOCH}"/>'
            f'<path d="M-3 -122 Q-2 -130 5 -129 Q2 -126.5 4 -122 Z" fill="{SOCH}"/></g>')


class Bola(Odam):
    """Bolalar uchun umumiy: qoʻl (yeng + bilak), yumaloq bosh."""

    YUZ_TURI = 'bola'
    KOZ_DX = 10.5
    BOSH = (0, -95, 27, 25.5)   # cx, cy, rx, ry
    KAFT = 6
    libos = QUYOSH
    yeng_uzun = False

    def _qol(self, yon):
        sw = KONTUR / self.sk
        sx, sy = self.yelka(yon)
        hy = sy + self.L1 + self.L2
        uchi = f'<circle cx="{n(float(sx))}" cy="{n(float(hy))}" r="{self.KAFT}" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
        bilak = self.libos if self.yeng_uzun else TERI
        w = self.QOL_ENI
        st = self._qol_st(yon)
        return (f'<g {st[0]}>' + kapsula(sx, sy, sx, sy + self.L1, w, self.yeng_rang(), sw)
                + f'<g {st[1]}>' + kapsula(sx, sy + self.L1, sx, hy - 2, w * (1 if self.yeng_uzun else 0.86), bilak, sw) + uchi + '</g></g>')

    def yeng_rang(self):
        return self.libos

    def _bosh_shakl(self, orqa='', old=''):
        cx, cy, rx, ry = self.BOSH
        sw = KONTUR / self.sk
        quloq = ''.join(f'<circle cx="{cx + z * (rx - 0.5)}" cy="{cy + 2}" r="4.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>' for z in (-1, 1))
        return self._bosh_guruh(orqa + quloq, _ellips_d(cx, cy, rx, ry), old)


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

    def __init__(self, sahna, x, y=YER, k=1.0, holat='otirgan', kiyim='kombinezon', soch='kokil', orqadan=False, libos=QUYOSH,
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
        sw = KONTUR / self.sk
        sx, sy = self.son(yon)
        hy = sy + self.O1 + self.O2
        z = -1 if yon == 'ch' else 1
        rang = TERI if self.kiyim == 'tagliq' else self.libos
        tovon = (f'<ellipse cx="{n(float(sx + z * 1.5))}" cy="{n(float(hy))}" rx="6.8" ry="7.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>')
        st = self._oyoq_st(yon)
        return (f'<g {st[0]}>' + kapsula(sx, sy, sx, sy + self.O1, 13, rang, sw)
                + f'<g {st[1]}>' + kapsula(sx, sy + self.O1, sx, hy - 3, 12, rang, sw) + tovon + '</g></g>')

    def _soch(self):
        cx, cy, rx, ry = self.BOSH
        if self.orqadan:
            # orqadan: boshning yuqori qismi siyrak soch, tepada jingalak
            return (f'<path d="M{-rx - 0.8} {cy + 3} Q{-rx - 2} {cy - ry - 3} 0 {cy - ry - 1.5} Q{rx + 2} {cy - ry - 3} {rx + 0.8} {cy + 3} '
                    f'Q{rx * 0.55:.1f} {cy - 3} {rx * 0.2:.1f} {cy + 1} Q0 {cy - 4} {-rx * 0.2:.1f} {cy + 1} Q{-rx * 0.55:.1f} {cy - 3} {-rx - 0.8} {cy + 3} Z" fill="{SOCH}"/>'
                    f'<path d="M3 {cy - 13} Q-3 {cy - 13} -2 {cy - 18} Q0 {cy - 22} 6 {cy - 19}" fill="none" stroke="{KULRANG}" stroke-width="1.8" stroke-linecap="round"/>')
        if self.soch == 'kalta':
            return _kalta_soch(cy)
        return _kokil(cy - ry)

    def _yuz(self):
        return '' if self.orqadan else super()._yuz()

    def _tana(self, qollar):
        g = lambda q: self.p.get(q, '')
        sw = KONTUR / self.sk
        L = self.libos
        if self.holat == 'qorinda':
            # orqada tana va tovonlar, oldinda bosh va bilaklar
            tana = (f'<ellipse cx="46" cy="-17" rx="7" ry="8" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" transform="rotate(28 46 -17)"/>'
                    f'<ellipse cx="52" cy="-30" rx="7" ry="8" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" transform="rotate(8 52 -30)"/>'
                    f'<path d="M-24 0 Q-30 -26 -8 -30 Q26 -44 46 -32 Q56 -20 48 -6 Q40 0 30 0 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
            return f'<g {g("butun")}>{tana}<g {g("tana")}>{self._bosh_shakl(old=self._soch())}{qollar}</g></g>'
        if self.holat == 'emaklash':
            # uzoq qoʻl-oyoq tana ortida, yaqinlari oldida; bosh eng ustida
            govda = (f'<path d="M-25 -36 Q-27 -55 -8 -54 Q20 -57 35 -45 Q43 -34 33 -25 Q8 -21 -15 -25 Q-25 -28 -25 -36 Z" '
                     f'fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
            if self.kiyim == 'tagliq':
                govda += f'<path d="M20 -51 Q34 -48 38 -38 Q40 -29 33 -25 Q24 -23 18 -25 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            return (f'<g {g("butun")}>{self._oyoq("ch")}{self._qol("ch")}<g {g("tana")}>{govda}</g>'
                    f'{self._oyoq("ong")}{self._qol("ong")}<g {g("tana")}>{self._bosh_shakl(old=self._soch())}</g></g>')
        if self.holat == 'tik':
            teri = self.kiyim == 'tagliq'
            rang = TERI if teri else L
            govda = f'<path d="M-15 -68 Q-22 -66 -22 -58 L-21 -36 Q-20 -24 0 -23 Q20 -24 21 -36 L22 -58 Q22 -66 15 -68 Q0 -72 -15 -68 Z" fill="{rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            if teri:
                govda += f'<path d="M-21.6 -47 Q0 -42 21.6 -47 L21 -36 Q20 -24 0 -23 Q-20 -24 -21 -36 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            elif self.orqa_tana:
                govda += f'<path d="M0 -62 V-30" stroke="{SIYOH}" stroke-width="{1.9 / self.sk:.2f}" stroke-linecap="round" opacity="0.45"/>'
            elif not self.orqadan:
                govda += f'<path d="M-12 -69 Q-13.5 -54 0 -53 Q13.5 -54 12 -69 Q0 -64 -12 -69 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            oyoqlar = self._oyoq('ch') + self._oyoq('ong')
            return (f'<g {g("butun")}>{oyoqlar}<g {g("tana")}>{govda}{self._bosh_shakl(old=self._soch())}{qollar}</g></g>')
        oyoq = ''.join(
            f'<ellipse cx="{z * 17}" cy="-8.5" rx="15.5" ry="9" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" transform="rotate({z * 14} {z * 17} -8.5)"/>'
            f'<ellipse cx="{z * 31}" cy="-8" rx="7.2" ry="8.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}" transform="rotate({z * 14} {z * 31} -8)"/>' for z in (-1, 1))
        govda = f'<path d="M-25 -9 Q-29.5 -38 -15 -50 Q0 -55 15 -50 Q29.5 -38 25 -9 Q0 0 -25 -9 Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        if self.orqadan:
            # orqadan: oyoqlar tana ortida (koʻrinmaydi), koʻkrakcha oʻrniga orqa chok
            oyoq = ''
            govda += f'<path d="M0 -47 V-12" stroke="{SIYOH}" stroke-width="{1.9 / self.sk:.2f}" stroke-linecap="round" opacity="0.45"/>'
        else:
            govda += f'<path d="M-12.5 -51 Q-14 -35.5 0 -34.5 Q14 -35.5 12.5 -51 Q0 -45 -12.5 -51 Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        return f'<g {g("butun")}>{oyoq}<g {g("tana")}>{govda}{self._bosh_shakl(old=self._soch())}{qollar}</g></g>'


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
        sw = KONTUR / self.sk
        cx, cy, rx, ry = self.BOSH
        orama = (f'<path d="M-15 -46 Q-23 -22 -9 -3 Q0 4 9 -3 Q23 -22 15 -46 Q0 -54 -15 -46 Z" fill="{self.rang}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                 f'<path d="M-16 -40 Q2 -34 14.5 -14" fill="none" stroke="{SIYOH}" stroke-width="{1.9 / self.sk:.2f}" stroke-linecap="round" opacity="0.5"/>')
        kokil = f'<path d="M-5 {cy - ry + 1.5} Q-5 {cy - ry - 7} 2 {cy - ry - 8} Q-0.5 {cy - ry - 4.5} 4 {cy - ry - 3.5} Q7 {cy - ry - 2} 6 {cy - ry + 2} Q0 {cy - ry - 1} -5 {cy - ry + 1.5} Z" fill="{SOCH}"/>'
        quloq = ''.join(f'<circle cx="{z * (rx - 0.5)}" cy="{cy + 2}" r="3.6" fill="{TERI}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>' for z in (-1, 1))
        bosh = self._bosh_guruh(quloq, _ellips_d(cx, cy, rx, ry), kokil)
        return self._ochish() + f'<g {g("butun")}>{orama}{bosh}</g></g>'


class _Tik(Bola):
    """Tik turgan bola: oyoqlar son atrofida aylanadi."""

    KIYIM = 'shorti'
    etak = KUBIK
    DAM = (12, 14)
    yalang = False          # yalangoyoq: paypoq va poyabzalsiz (masalan, silliq polda oʻynaganda)

    def _oyoq_tik(self, yon):
        sw = KONTUR / self.sk
        z = -1 if yon == 'ch' else 1
        hx, hy = self.SON[0] * z, self.SON[1]
        paypoq = '' if self.yalang else f'<rect x="{hx - 5.6:g}" y="-15.5" width="11.2" height="6" rx="2.2" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}"/>'
        return (f'<g {self.p.get("oyoq_" + yon, "")}>' + kapsula(hx, hy, hx, -9, 8.6, TERI, sw) + paypoq
                + f'<path d="M{hx - z * 6:g} -9.5 Q{hx - z * 7:g} 0 {hx - z * 2:g} 0 L{hx + z * 10:g} 0 Q{hx + z * 14:g} -0.5 {hx + z * 12.5:g} -5 Q{hx + z * 9:g} -9.5 {hx + z * 6:g} -9.5 Z" '
                  f'fill="{TERI if self.yalang else ANOR}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/></g>')

    def _kiyim(self):
        sw = KONTUR / self.sk
        yx, yy = self.YELKA
        by = self.BOYIN[1]
        sy = self.SON[1]
        L = self.libos
        if self.KIYIM == 'koylak':
            bel = sy + 4
            return (f'<path d="M-9 {by - 1} Q{-yx + 0.5} {by} {-yx - 1.5} {yy - 0.5} L{-yx - 10.5} {bel} Q0 {bel + 6.5} {yx + 10.5} {bel} L{yx + 1.5} {yy - 0.5} Q{yx - 0.5} {by} 9 {by - 1} Q0 {by + 4} -9 {by - 1} Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                    f'<path d="M{-yx - 9.4} {bel - 6.5} Q0 {bel} {yx + 9.4} {bel - 6.5} L{yx + 10.5} {bel} Q0 {bel + 6.5} {-yx - 10.5} {bel} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                    f'<path d="M-6.5 {by - 1.5} Q-14 {by - 0.5} -13 {by + 7} Q-5.5 {by + 8} 0 {by + 3} Q5.5 {by + 8} 13 {by + 7} Q14 {by - 0.5} 6.5 {by - 1.5} Q0 {by + 4} -6.5 {by - 1.5} Z" fill="{OQ}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
        bel = sy - 8
        return (f'<path d="M{-yx - 2} {bel - 3} L{yx + 2} {bel - 3} L{yx + 3.5} {sy + 9} Q{yx - 6} {sy + 12} 1.8 {sy + 9} L0 {sy + 3} L-1.8 {sy + 9} Q{-yx + 6} {sy + 12} {-yx - 3.5} {sy + 9} Z" fill="{self.etak}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
                f'<path d="M-9 {by - 1} Q{-yx + 0.5} {by} {-yx - 1.5} {yy - 0.5} L{-yx - 3} {bel} Q0 {bel + 4} {yx + 3} {bel} L{yx + 1.5} {yy - 0.5} Q{yx - 0.5} {by} 9 {by - 1} Q0 {by + 5} -9 {by - 1} Z" fill="{L}" stroke="{SIYOH}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')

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
        return '', _kalta_soch(self.BOSH[1])


class Dugona(Kichkintoy):
    """Bolaning tengdosh oʻrtogʻi (qiz, 1–3 yosh): ikki kichik kokil, qizil bant, binafsha (Jamiyat) koʻylak.
    Asosiy bola doim sariq kiyimda, oʻrtogʻi undan rangi va sochi bilan farq qiladi."""

    KIYIM = 'koylak'
    libos = JAMIYAT

    def _sochlar(self):
        kokil = ''.join(
            f'<path d="M{z * 21} -112 Q{z * 35} -116 {z * 35} -102 Q{z * 35} -91 {z * 28} -88 Q{z * 25.5} -97 {z * 22} -105 Z" fill="{SOCH}"/>'
            for z in (-1, 1))
        bant = ''.join(
            f'<path d="M{z * 22.5} -111 Q{z * 23} -120 {z * 30} -118 Q{z * 28} -113.5 {z * 31.5} -108.5 Q{z * 25.5} -106 {z * 22.5} -111 Z" '
            f'fill="{ANOR}" stroke="{SIYOH}" stroke-width="{1.7 / self.sk:.2f}" stroke-linejoin="round"/>' for z in (-1, 1))
        old = (f'<path d="M-25.5 -97 Q-29 -122.5 0 -123 Q29 -122.5 25.5 -97 Q22.5 -109 12 -113 Q0 -106 -12 -113 Q-22.5 -109 -25.5 -97 Z" '
               f'fill="{SOCH}"/>' + bant)
        return kokil, old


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
        return '', (f'<path d="M-25 -126 Q-28.5 -151.5 0 -152 Q28.5 -151.5 25 -126 Q24 -136 17 -139.5 L12.5 -134.5 L7 -141 '
                    f'L1.5 -135 L-4.5 -141 L-10 -134.5 L-16 -139.5 Q-23.5 -135 -25 -126 Z" fill="{SOCH}"/>')


class Qiz(Ogil):
    """Qiz bola (4–8 yosh): ikki kokil, qizil bant."""

    KIYIM = 'koylak'

    def _sochlar(self):
        kokil = ''.join(
            f'<path d="M{z * 23} -132 Q{z * 40} -135 {z * 39} -116 Q{z * 38} -102 {z * 29} -98 Q{z * 25.5} -108 {z * 23} -117 Z" fill="{SOCH}"/>' for z in (-1, 1))
        bant = ''.join(
            f'<path d="M{z * 24.5} -130 Q{z * 26} -141 {z * 34} -138.5 Q{z * 31} -133 {z * 35} -127.5 Q{z * 28} -124 {z * 24.5} -130 Z" fill="{ANOR}" stroke="{SIYOH}" stroke-width="{1.8 / self.sk:.2f}" stroke-linejoin="round"/>' for z in (-1, 1))
        orqa = kokil + f'<ellipse cx="0" cy="-127" rx="27.5" ry="26.5" fill="{SOCH}"/>'
        old = f'<path d="M-25 -127 Q-28 -151.5 0 -152 Q28 -151.5 25 -127 Q22 -138 12 -142 Q0 -134 -12 -142 Q-22 -138 -25 -127 Z" fill="{SOCH}"/>' + bant
        return orqa, old
