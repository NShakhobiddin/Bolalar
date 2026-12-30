"""«Savol»dagi 55 tashvishning yuzlari: dizayn/yuzlar/<tashvish>.svg.

Bosh, soch va libos bola portretidan (quchoq.py), shuning uchun profilda tanlangan koʻrinish (jins, kiyim, ona
sochi va koʻylagi) shu rasmlarda ham ishlaydi. Har rasm: bitta ifoda va bitta belgi. Rasm javobning maʼnosini
qaytaradi, yangi maslahat qoʻshmaydi: 6 oygacha bolada tish yoʻq, termometr raqamli (javob matnidagidek).
"""
import re

from ..oyin_rasm.korinish import uslub
from .quchoq import BANT, BANT2, _ona_boshi, _romol_etak, _soch_orqa, ikat, panja, yoy

QORA, QOSH, BURUN, LAB, OGIZ, TIL = '#43241D', '#94604A', '#D98F70', '#C4574F', '#8E3A3A', '#E98B86'
OQ, NASTARIN, NASTARIN2, YASHIL, YASHIL2, KOK, SARIQ, TOQ = '#FFFFFF', '#C9B4F2', '#A98BE3', '#B7E0C8', '#8FC7A6', '#BFDDF5', '#F6C667', '#2F2A3D'
KULRANG, TUMAN = '#D9D5E3', '#7A6F96'


def ch(d, w=3, rang=QORA, op=''):
    return f'<path d="{d}" stroke="{rang}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"' + (f' opacity="{op}"' if op else '') + '/>'


def sh(d, rang, qosh=''):
    return f'<path d="{d}" fill="{rang}"{qosh}/>'


def gur(ich, x=0, y=0, a=0, k=1):
    return f'<g transform="translate({x} {y})' + (f' rotate({a})' if a else '') + (f' scale({k})' if k != 1 else '') + f'">{ich}</g>'


# ---------- Koʻz, qosh, ogʻiz ----------
def koz(x, qx=0, qy=0, k=1, yarim=0):
    """Ochiq koʻz. qx, qy: qarash tomoni; k: kattaligi; yarim: qovoq tushganligi (0–1)."""
    q = f'<g class="q"><ellipse rx="{8.6 * k}" ry="{10.4 * k}" fill="{QORA}"/><circle cx="-2.800" cy="-3.600" r="{3.3 * k}" fill="#FFF"/><circle cx="3.200" cy="3.800" r="1.600" fill="#FFF" opacity=".85"/></g>'
    if yarim:
        y = -9 + 9 * yarim
        return gur(gur(q, qx, qy) + f'<path d="M-12.500 -13Q0 -17 12.500 -13V{y}Q0 {y - 3.5} -12.500 {y}Z" class="tt"/>' + ch(f'M-11.500 {y}Q0 {y - 3.5} 11.500 {y}', 2.8), x, 247)
    return gur(gur(q, qx, qy) + gur(ch(f'M-11 {-5 - 16 * (k - 1)}Q0 {-15.5 * k} 11 {-5 - 16 * (k - 1)}', 2.8), qx * .7, qy * (1 if qy < 0 else .5)), x, 247)


def oqli_koz(x, qx=0):
    """Oqi koʻrinadigan koʻz: gʻilaylik faqat shunda bilinadi."""
    return gur(f'<ellipse rx="13.500" ry="12" fill="#FFF"/><g class="q"><circle cx="{qx}" cy=".5" r="7.800" fill="{QORA}"/><circle cx="{qx - 2.4}" cy="-2.600" r="2.600" fill="#FFF"/></g>' + ch('M-14.500 -2Q-10 -13 0 -13Q10 -13 14.500 -2', 3), x, 247)


def kozlar(qx=0, qy=0, k=1, yarim=0):
    return koz(126, qx, qy, k, yarim) + koz(176, qx, qy, k, yarim)


uxla = lambda: ''.join(gur(ch('M-10.500 0Q0 8 10.500 0', 2.6) + ch('M-7.600 2l-2.300 2.900M-2.600 3.700l-1.100 4M3.100 3.600l1.100 4M7.900 1.700l2.500 2.900', 1.6), x, 248) for x in (126, 176))
qis = lambda: ch('M115 241L136 249L116 256M187 241L166 249L186 256', 3.2)  # qattiq yumilgan koʻz
qosh = lambda a, b, c, w=3: ch(f'M114 {a}Q124 {b} 134 {c}M168 {c}Q178 {b} 188 {a}', w, QOSH)
BUR = ch('M146 259Q151 264 156 259', 2.6, BURUN)
TOGRI, TABASSUM, GAMGIN = ch('M142 277H160', 3, LAB), ch('M137 273Q151 287 165 273', 3, LAB), ch('M140 280Q151 272 162 280', 3, LAB)
yonoq = lambda k=1.35, n=2: ''.join(f'<ellipse cx="{x}" cy="266" rx="{17 * k}" ry="{14 * k}" class="y"/>' for x in (112, 190) for _ in range(n))
baqir = lambda tish=True: sh('M130 291Q129 270 151 269Q173 270 172 291Q162 298 151 298Q140 298 130 291Z', OGIZ) + sh('M139 293Q151 283 163 293Q157 298 151 298Q145 298 139 293Z', TIL) + (sh('M138 272.500Q151 268 164 272.500V275Q151 279 138 275Z', OQ) if tish else '')
tomchi = lambda x, y, c='#8FC0EC': sh(f'M{x} {y}c-5 7 -6 9.500 -6 12.500a6 6 0 0 0 12 0c0 -3 -1 -5.500 -6 -12.500z', c, ' class="tom"')

# ---------- Bosh ----------
QULOQ = '<ellipse cx="91" cy="252" rx="11" ry="14" class="t2"/><ellipse cx="93" cy="252" rx="6" ry="8" class="tt"/>'
YUZ = '<path d="M92 236C92 200 118 180 151 180C184 180 210 200 210 236C210 276 186 300 151 300C116 300 92 276 92 236Z" class="t"/><ellipse cx="112" cy="266" rx="17" ry="14" class="y"/><ellipse cx="190" cy="266" rx="17" ry="14" class="y"/>'
_BANT = 'M0 0C-9 -13 -1 -23 5 -17C9 -13 6 -5 0 0C11 -10 24 -10 24 -1C24 8 10 7 0 0C5 9 3 19 -5 17C-12 15 -7 5 0 0Z'
bant = lambda x, y, z=1, k=1, a=0: gur(sh(_BANT, BANT) + f'<circle r="5.400" fill="{BANT2}"/>', x, y, a).replace('">', f' scale({z * k} {k})">', 1)
JINGALAK = '<path d="M150 170C146 152 158 144 168 150C160 152 158 160 162 170Z" class="bs"/>'
_OGIL = '<path d="M89 240C84 192 114 164 154 166C194 166 220 196 213 240C208 224 200 214 188 208C176 216 150 216 138 204C128 216 100 216 89 240Z" class="bs"/><path d="M106 200C114 186 130 178 146 178M170 180C186 184 198 194 203 208" class="bsc" stroke-width="3" opacity=".8"/>'
_KATTA = '<path d="M88 242C82 190 112 162 154 163C196 163 221 194 214 242C211 230 207 221 200 214C176 214 150 209 128 194C122 208 98 218 88 242Z" class="bs"/><path d="M112 192C124 180 142 174 160 175M132 188C152 200 176 206 200 206" class="bsc" stroke-width="3" opacity=".75"/>'
_QIZ = '<path d="M88 240C83 190 113 165 151 165C190 165 219 190 214 240C210 226 202 213 186 203C176 211 164 214 151 214C138 214 126 211 117 203C100 213 92 226 88 240Z" class="bs"/><path d="M151 166V188M106 196C114 183 128 176 142 175M160 175C176 176 190 184 197 197" class="bsc" stroke-width="2.8" opacity=".8"/>'
_KOKIL = lambda z: f'<g transform="translate({151 + z * 57} 208) scale({z * .88} .88)"><path d="M-8 -9C12 -27 38 -13 39 14C39.500 32 32 45 18 51C21 36 17 22 4 11Z" class="bs"/><path d="M7 -8C22 -9 30 4 28 24M4 3C14 9 20 18 22 32" class="bsc" stroke-width="2.6" opacity=".75"/></g>'
# Chaqaloq: siyrak soch, qizda peshonaband
_SIYRAK = '<path d="M97 214C101 186 123 172 151 172C180 172 201 186 205 214C196 198 180 191 166 193C158 186 146 186 138 193C122 190 106 198 97 214Z" class="bs" opacity=".88"/>'


def bosh(yuz_, yosh='bola', burish=4):
    """yosh: chaqaloq (0–6 oy), bola, katta (4–6 yosh). yuz_: koʻz, qosh, burun, ogʻiz."""
    orqa = old = ''
    if yosh == 'chaqaloq':
        old = JINGALAK.replace('<path', '<path transform="translate(0 6)"') + _SIYRAK + '<g class="j-qiz">' + ch('M95 214Q151 184 207 214', 8, BANT) + bant(151, 197, 1, .8, 45) + '</g>'
    else:
        orqa = f'<g class="j-qiz">{_KOKIL(-1)}{_KOKIL(1)}</g>'
        old = f'<g class="j-ogil">{(JINGALAK + _OGIL) if yosh == "bola" else _KATTA}</g><g class="j-qiz">{_QIZ}{bant(94, 206, -1)}{bant(208, 206)}</g>'
    return f'<g transform="rotate({burish} 150 240)">{orqa}{QULOQ}{YUZ}{yuz_}{old}</g>'


TANA = '<path d="M84 380C84 320 112 292 150 292C190 292 218 320 218 380Z" class="blt"/><path d="M126 296Q151 315 176 296" style="stroke:var(--bh)" fill="none" stroke-linecap="round" stroke-width="7"/>'


def yeng(d, w=30):
    """Yeng: d — yelkadan bilakkacha."""
    return yoy(d, w + 4, 'var(--bl2)') + yoy(d, w, 'var(--bl)')


def qol(d, x, y, a, k=.92, w=30):
    """Yeng va panja."""
    return yeng(d, w) + panja(x, y, a, k)


def musht(x, y, z=1, k=1):
    """Siqilgan musht: toʻrt barmoq boʻgʻini oldinda."""
    s = '<path d="M-15 -8C-15 -16 -7 -18 0 -18C9 -18 16 -14 16 -5C17 6 12 15 0 15C-12 15 -16 5 -15 -8Z" class="tt"/><path d="M-15 -8C-15 -16 -7 -18 0 -18C9 -18 16 -14 16 -5C17 6 12 15 0 15C-12 15 -16 5 -15 -8Z" class="tc" stroke-width="2.4"/>'
    s += '<path d="M-7 -17V-5M1 -18V-5M9 -16V-5M-14 -4H15" class="tc" stroke-width="2"/><path d="M-12 1Q-2 -4 7 1Q9 7 1 7H-9" class="tt"/><path d="M-12 1Q-2 -4 7 1Q9 7 1 7H-9" class="tc" stroke-width="2.200"/>'
    return f'<g transform="translate({x} {y}) scale({z * k} {k})">{s}</g>'


# ---------- Belgilar ----------
def termometr(x, y, a=28, k=1):
    """Raqamli termometr: javob matnida ham raqamlisi tavsiya qilingan. Ekranida son yoʻq."""
    d = 'M-13 -44Q-13 -54 -3 -54H3Q13 -54 13 -44V-2C13 8 6 12 5.500 20V34Q5.500 40 0 40Q-5.500 40 -5.500 34V20C-6 12 -13 8 -13 -2Z'
    return gur(sh(d, '#FFF') + sh('M-5.500 26H5.500V34Q5.500 40 0 40Q-5.500 40 -5.500 34Z', '#B9B3C9') + f'<path d="{d}" fill="none" stroke="#CFC8DF" stroke-width="2.400"/>'
               + '<rect x="-8" y="-34" width="16" height="27" rx="4" fill="#FBD9D4"/>' + ch('M0 -28V-13M-5 -23L0 -28L5 -23', 3.4, '#D2453A') + f'<circle cy="-44" r="4.200" fill="{NASTARIN2}"/>', x, y, a, k)


def pufak(x, y, eni=58, boyi=42, dum=1, tola=OQ, ich='', uzuq=False):
    """Gap pufagi. dum: 1 — dumi chapga-pastga, -1 — oʻngga-pastga."""
    a, b = eni / 2, boyi / 2
    d = f'M{-a + 14} {-b}H{a - 14}Q{a} {-b} {a} {-b + 14}V{b - 14}Q{a} {b} {a - 14} {b}H{-a + 26}L{-a + 6} {b + 13}L{-a + 11} {b - 1}Q{-a} {b - 3} {-a} {b - 14}V{-b + 14}Q{-a} {-b} {-a + 14} {-b}Z'
    chet = f' stroke="{NASTARIN2}" stroke-width="2.600" stroke-linejoin="round"' + (' stroke-dasharray="1 7" stroke-linecap="round"' if uzuq else '')
    return f'<g transform="translate({x} {y})"><path d="{d}" fill="{tola}"{chet} transform="scale({dum} 1)"/>{ich}</g>'


def telefon(x, y, a=0, k=1):
    return gur(f'<rect x="-25" y="-42" width="50" height="84" rx="10" fill="{TOQ}"/><rect x="-25" y="-42" width="50" height="84" rx="10" fill="none" stroke="#5B536F" stroke-width="2.500"/><rect x="-18" y="-35" width="17" height="24" rx="6" fill="#4A435E"/><circle cx="-9.500" cy="-28.500" r="4.200" fill="#8E86A6"/><circle cx="-9.500" cy="-18" r="4.200" fill="#8E86A6"/>', x, y, a, k)


qoshiq = lambda x, y, a=-14: gur(f'<rect x="8" y="-4.500" width="66" height="9" rx="4.500" fill="{NASTARIN2}"/><ellipse rx="21" ry="13" fill="{NASTARIN}"/>' + sh('M-16 -3Q-11 -19 0 -15Q12 -18 17 -3Q0 5 -16 -3Z', '#F2B45C') + '<circle cx="-4" cy="-9" r="2.400" fill="#FBE0AE"/>', x, y, a)
xalqa = lambda x, y: gur(f'<circle r="21" fill="none" stroke="{YASHIL2}" stroke-width="12"/><circle cx="-15" cy="-15" r="7" fill="{YASHIL}"/><circle cx="16" cy="-14" r="7" fill="{YASHIL}"/><circle cx="0" cy="21" r="7" fill="{YASHIL}"/>', x, y)
shaqildoq = lambda x, y, a: gur(f'<rect x="-4.500" y="14" width="9" height="38" rx="4.500" fill="{NASTARIN2}"/><circle cy="52" r="8" fill="none" stroke="{NASTARIN2}" stroke-width="5"/><circle r="21" fill="{SARIQ}"/>' + sh('M-21 -2Q0 9 21 -2V4Q0 15 -21 4Z', '#F29A5C') + '<circle cx="-7" cy="-9" r="4" fill="#FCE7B5"/>', x, y, a)
popuk = lambda x, y, z=1: f'<g transform="translate({x} {y}) scale({z} 1)">' + sh('M-17 -30H9V-10C24 -7 33 1 33 13Q33 20 26 20H-13Q-19 20 -19 13Z', '#8FB8E8') + sh('M-19 13H33Q33 23 26 23H-13Q-19 23 -19 13Z', OQ) + ch('M-17 -30H9', 6, '#6F9DD6') + ch('M6 -14l9 -4M9 -7l9 -4', 2.6, OQ) + '</g>'
tuvak = lambda x, y, k=1: gur(sh('M-40 -34C-40 -56 -14 -58 -8 -40H30C41 -40 44 -34 42 -26L36 8Q34 18 23 18H-20Q-31 18 -33 8Z', YASHIL2) + f'<ellipse cx="4" cy="-32" rx="37" ry="10.500" fill="{YASHIL}"/><ellipse cx="6" cy="-31" rx="24" ry="5.500" fill="#6FAE8A"/>' + sh('M-26 -12Q3 -2 33 -12L31 0Q3 9 -24 0Z', YASHIL, ' opacity=".6"'), x, y, 0, k)
kapalak = lambda x, y, a=14, k=1: gur(sh('M0 2C-10 -22 -32 -22 -30 -6C-29 4 -14 7 0 4C-14 8 -22 14 -16 22C-10 28 -2 16 0 6Z', '#F29A5C') + sh('M0 2C10 -22 32 -22 30 -6C29 4 14 7 0 4C14 8 22 14 16 22C10 28 2 16 0 6Z', '#F6B36B') + ch('M0 -6V18M0 -6Q-3 -14 -8 -17M0 -6Q3 -14 8 -17', 3, '#5B4636'), x, y, a, k)
top = lambda x, y, r=34: gur(f'<circle r="{r}" fill="#F6C667"/>' + sh(f'M0 {-r}C{r * .55} {-r * .5} {r * .55} {r * .5} 0 {r}C{-r * .55} {r * .5} {-r * .55} {-r * .5} 0 {-r}Z', '#F7F1FF') + ch(f'M{-r + 1} 0H{r - 1}', 3, '#E3A93E', '.5') + f'<circle r="6" fill="{NASTARIN2}"/>', x, y, 18)


def kitob(y=322, tashqi=True):
    """Ochiq kitob: tashqi — muqovasi bizga qaragan (bola oʻqiyapti)."""
    if tashqi:
        return (f'<path d="M84 {y - 22}Q118 {y - 34} 151 {y - 20}Q184 {y - 34} 218 {y - 22}V{y + 44}H84Z" fill="#FFF"/><path d="M78 {y - 14}Q116 {y - 27} 151 {y - 12}Q186 {y - 27} 224 {y - 14}V{y + 50}H78Z" fill="#8FB8E8"/>'
                + ch(f'M151 {y - 12}V{y + 40}', 4, '#6F9DD6') + f'<circle cx="188" cy="{y + 8}" r="9" fill="#F6C667"/>' + sh(f'M100 {y + 2}h30v5h-30zM100 {y + 12}h20v5h-20z', '#CFE1F6'))
    return (f'<path d="M70 {y - 6}Q112 {y - 22} 151 {y - 4}Q190 {y - 22} 232 {y - 6}V{y + 40}H70Z" fill="#8FB8E8"/><path d="M78 {y - 12}Q116 {y - 26} 151 {y - 8}Q186 {y - 26} 224 {y - 12}V{y + 40}H78Z" fill="#FFF"/>'
            + ch(f'M151 {y - 8}V{y + 34}', 3, KULRANG) + ch(f'M92 {y - 3}Q114 {y - 11} 138 {y - 2}M92 {y + 9}Q114 {y + 1} 138 {y + 10}M164 {y - 2}Q188 {y - 11} 210 {y - 3}M164 {y + 10}Q188 {y + 1} 210 {y + 9}', 3, KULRANG))


koptok_qollari = qol('M100 330Q94 348 112 352', 118, 338, -28, .8, 26) + qol('M204 330Q210 348 192 352', 184, 338, 208, .8, 26)
z_harfi = lambda x, y, k: gur(ch('M-9 -10H9L-9 10H9', 5.4, NASTARIN2), x, y, -8, k)
tolqin = lambda x, y, z=1, a=0: f'<g transform="translate({x} {y}) rotate({a}) scale({z} 1)">' + ch('M0 -9Q7 0 0 9M11 -16Q22 0 11 16', 4.4, NASTARIN2) + '</g>'

# ---------- 55 rasm: tashvish kaliti -> (chizma, qoʻshimcha CSS) ----------
uch_nuqta = ''.join(f'<circle cx="{x}" r="4.200" fill="{NASTARIN2}"/>' for x in (-14, 0, 14))
chiziqlar = lambda c: ch('M-15 -6H15M-15 6H5', 4.6, c)


def kichik(ich, k=.86, x=150, y=352):
    """Yonida belgi boʻlgan rasmda bosh biroz kichrayadi (pastki qirradan)."""
    return f'<g transform="translate({x * (1 - k):.2f} {y * (1 - k):.2f}) scale({k})">{ich}</g>'


def ona():
    d = 'M96 474C98 400 128 318 204 270C222 300 266 300 284 262C340 282 372 350 376 474Z'
    b = _ona_boshi(False)
    # yumuq koʻz, qosh va tabassum oʻrniga: pastga qaragan charchoq koʻz, koʻtarilgan qosh, tushgan lab
    b, n = re.subn(r'<g transform="translate\(221 146\).*?(?=<path d="M247 146C249)', '@@', b, flags=re.S)
    b, m = re.subn(r'<path d="M233 182Q247 196.*?/>', '##', b)
    assert n == 1 and m == 1
    k = lambda x, z: gur(gur(f'<g class="q"><ellipse rx="9" ry="10.500" fill="{QORA}"/><circle cx="-2.800" cy="-1.500" r="2.900" fill="#FFF"/></g>', 0, 2) + f'<path d="M{-15 * z} -5Q0 -19 {15 * z} -17V-8Q0 -10 {-15 * z} 1Z" class="tt"/>'
                      + ch(f'M{-14.5 * z} 1Q{-4 * z} -8 {13 * z} -8', 3) + ch(f'M{-14 * z} 1l{-4 * z} 2.500', 2.2), x, 147)
    b = b.replace('@@', k(221, 1) + k(271, -1) + '<path d="M205 128Q218 120 234 111M259 111Q275 120 288 128" class="sc" style="stroke:var(--s)" stroke-width="3.6"/>')
    b = b.replace('##', ch('M236 191Q248 180 260 191', 3.4, LAB) + tomchi(212, 164))
    return (f'<g transform="translate(-4 124) scale(.63)"><defs>{ikat()}</defs>{_soch_orqa()}<path d="M204 200L210 262C214 292 270 296 274 262L270 196Z" class="t2"/><path d="{d}" fill="url(#ok)"/>'
            f'<path d="M203 270C222 302 268 302 285 262" style="fill:none;stroke:var(--oh);stroke-width:5;stroke-linecap:round"/>{_romol_etak()}{b}</g>')


def tarozi():
    """Chaqaloq tarozisi: yumshoq choʻmichli ustki qism va siferblat."""
    return (sh('M52 292Q52 284 60 286Q150 312 240 286Q248 284 248 292Q246 318 220 318H80Q54 318 52 292Z', NASTARIN) + ch('M58 290Q150 318 242 290', 4, OQ, '.8') + sh('M92 318H208L216 330H84Z', NASTARIN2)
            + sh('M84 330Q84 326 90 326H210Q216 326 217 331L222 360H78Z', OQ) + f'<path d="M124 350A26 26 0 0 1 176 350Z" fill="#F3EEFC" stroke="{NASTARIN2}" stroke-width="2.600" stroke-linejoin="round"/>'
            + ch('M150 348L160 335', 3.4, '#D2453A') + ch('M131 346l3 .8M135 338l2.500 2M142 332l1.500 2.800M150 329.500v3M169 346l-3 .8', 1.8, NASTARIN2))


def korpa(y=336):
    """Koʻrpa. Faqat 1 yoshdan katta bola rasmida."""
    return ('<g class="korpa">' + sh(f'M-20 {y}Q80 {y - 40} 151 {y - 24}Q222 {y - 40} 320 {y}V{y + 84}H-20Z', KOK) + ch(f'M-20 {y}Q80 {y - 37} 151 {y - 21}Q222 {y - 37} 320 {y}', 6, OQ)
            + ''.join(f'<circle cx="{x}" cy="{y + d}" r="4" fill="#FFF"/>' for x, d in ((92, 4), (124, -4), (178, -4), (212, 4), (150, 10))) + '</g>')


def etak():
    """Ona koʻylagining cheti: bola shunga yopishgan."""
    return f'<defs>{ikat()}</defs>' + '<path d="M206 120C214 190 200 260 214 360H280V120Z" fill="url(#ok)"/>' + '<path d="M222 130C228 200 218 270 230 356M246 130C250 210 242 280 250 356" class="ol2" stroke-width="4" opacity=".55"/>'


def oy(x, y, k=1):
    """Yarim oy: tungi holatlar."""
    return gur(sh('M4 -20A20 20 0 1 0 18 10A16 16 0 0 1 4 -20Z', SARIQ), x, y, 0, k)


def bulut(x, y, ich):
    """Toʻq bulut: jahl yoki yomon tush."""
    return gur(sh('M-18 16C-30 16 -34 4 -25 -2C-28 -14 -14 -22 -6 -15C0 -26 18 -23 19 -11C30 -10 32 7 21 10C19 18 8 20 2 15C-3 20 -13 20 -18 16Z', TUMAN) + ich, x, y)


def chizgich():
    """Boʻy oʻlchagich va yuqoriga oʻq."""
    return (sh('M212 150H244Q248 150 248 154V360H208V154Q208 150 212 150Z', '#FBE0A6') + ch(''.join(f'M208 {y}h{16 if n % 2 == 0 else 10}' for n, y in enumerate(range(168, 352, 15))), 3, '#D9A441')
            + ch('M236 230V186M227 196L236 186L245 196', 4.4, NASTARIN2))


def pol_tarozisi(x, y, k=1):
    return gur(sh('M-40 -26Q-39 -34 -30 -34H30Q39 -34 40 -26L46 18Q47 28 36 28H-36Q-47 28 -46 18Z', OQ) + sh('M-46 16Q-46 28 -36 28H36Q46 28 46 16V24Q46 35 36 35H-36Q-46 35 -46 24Z', NASTARIN2)
               + f'<path d="M-20 -6A20 20 0 0 1 20 -6Z" fill="#F3EEFC" stroke="{NASTARIN2}" stroke-width="2.600" stroke-linejoin="round"/>' + ch('M0 -8L8 -18', 3.2, '#D2453A')
               + ch('M-24 6V16M24 6V16M-12 11H12', 3, KULRANG), x, y, 0, k)


def unitaz(x, y, k=1):
    """Hojatxona: bachkisi, oʻrindigʻi va kosasi."""
    c = f' stroke="{KULRANG}" stroke-width="2.600" stroke-linejoin="round"'
    return gur(f'<path d="M-28 -52H28Q33 -52 33 -47V-12H-33V-47Q-33 -52 -28 -52Z" fill="#FFF"{c}/><rect x="-7" y="-44" width="14" height="7" rx="3.500" fill="{NASTARIN2}"/>'
               f'<path d="M-36 -4C-34 20 -18 26 -16 34V46H16V34C18 26 34 20 36 -4Z" fill="#FFF"{c}/><ellipse cy="-6" rx="40" ry="11" fill="{NASTARIN}"/><ellipse cy="-6" rx="25" ry="5.500" fill="#BFDDF2"/>', x, y, 0, k)


def koz_jadvali(x, y):
    """Bolalar uchun koʻrish jadvali: harf oʻrniga shakllar."""
    b = ch('M-13 -14V-24L-5 -31L3 -24V-14ZM13 -30h12v12h-12z', 3.4, NASTARIN2)
    b += f'<circle cx="-12" cy="0" r="5" fill="none" stroke="{NASTARIN2}" stroke-width="3"/>' + ch('M-1 4V-2L4 -6L9 -2V4ZM17 -5h8v8h-8z', 2.8, NASTARIN2)
    b += f'<circle cx="-14" cy="19" r="3" fill="{NASTARIN2}"/><circle cx="-4" cy="19" r="3" fill="{NASTARIN2}"/><rect x="3.500" y="16.500" width="5.500" height="5.500" fill="{NASTARIN2}"/><rect x="14" y="16.500" width="5.500" height="5.500" fill="{NASTARIN2}"/>'
    return gur(f'<rect x="-26" y="-40" width="58" height="72" rx="9" fill="#FFF" stroke="{KULRANG}" stroke-width="2.400"/>' + b, x, y, 6)


def ryukzak(x, y, k=1):
    return gur(ch('M-10 -36Q-10 -48 0 -48Q10 -48 10 -36', 6, '#6F9DD6') + sh('M-32 -10C-32 -30 -20 -40 0 -40C20 -40 32 -30 32 -10V26Q32 36 22 36H-22Q-32 36 -32 26Z', '#8FB8E8')
               + sh('M-22 6Q-22 -1 -15 -1H15Q22 -1 22 6V22Q22 29 15 29H-15Q-22 29 -22 22Z', '#BFD8F4') + ch('M-22 9H22', 3, '#6F9DD6') + '<rect x="-4" y="6" width="8" height="10" rx="3" fill="#F6C667"/>' + ch('M-26 -14Q0 -22 26 -14', 3, '#6F9DD6'), x, y, 6, k)


def togora():
    """Suvli togʻora."""
    return (sh('M152 316H262L250 352Q248 360 240 360H176Q167 360 165 352Z', NASTARIN2) + f'<ellipse cx="207" cy="316" rx="55" ry="13" fill="{NASTARIN}"/><ellipse cx="207" cy="317" rx="47" ry="9" fill="#6FB1E8"/>'
            + ch('M178 317Q186 313 194 317M204 321Q212 317 220 321M222 314Q229 311 236 314', 2.4, '#DCEEFC'))


def kreslo():
    """Avtokreslo suyanchigʻi (bola orqasida)."""
    return (sh('M44 214C44 172 64 146 100 146H202C238 146 258 172 258 214V368H44Z', NASTARIN2) + sh('M64 222C64 188 80 166 108 166H194C222 166 238 188 238 222V368H64Z', NASTARIN))


def kamar():
    """Besh nuqtali kamar va toʻqasi (bola oldida)."""
    return (ch('M121 304L146 340M181 304L156 340', 13, '#5B536F') + ch('M121 304L146 340M181 304L156 340', 1.8, '#8E86A6') + '<rect x="134" y="326" width="34" height="26" rx="8" fill="#EDEAF4" stroke="#5B536F" stroke-width="2.600"/><rect x="144" y="334" width="14" height="10" rx="3.500" fill="#D2453A"/>')


def piyola(x, y, k=1):
    """Bugʻi chiqib turgan choy."""
    return gur(ch('M-13 -26Q-20 -35 -13 -43Q-7 -51 -13 -59M4 -28Q-3 -37 4 -45Q10 -53 4 -61M21 -26Q14 -35 21 -43Q27 -51 21 -59', 4.2, '#B9B3C9')
               + sh('M-34 -14H42Q42 14 20 22H-12Q-34 14 -34 -14Z', OQ) + f'<ellipse cx="4" cy="-14" rx="38" ry="8.500" fill="#F3EEFC"/><ellipse cx="4" cy="-13" rx="31" ry="5.500" fill="#C98B4B"/>'
               + ch('M-29 -1Q4 11 37 -1', 4, '#6F9DD6') + ''.join(f'<circle cx="{a}" cy="{b}" r="2.600" fill="#6F9DD6"/>' for a, b in ((-14, 10), (4, 13), (22, 10))) + sh('M-10 22H18V27H-10Z', KULRANG), x, y, 0, k)


def dori(x, y, k=1):
    """Ogʻzi ochiq dori idishi va sochilgan tabletkalar."""
    t = lambda a, b, c: f'<ellipse cx="{a}" cy="{b}" rx="8.500" ry="6" fill="{c}"/>' + ch(f'M{a - 5} {b}H{a + 5}', 1.8, '#FFF', '.8')
    return gur(gur(sh('M-20 -22H20Q24 -22 24 -17V28Q24 34 18 34H-18Q-24 34 -24 28V-17Q-24 -22 -20 -22Z', '#F0975A') + sh('M-24 -6H24V20H-24Z', '#FFF') + ch('M-12 2H12M-12 11H4', 3.4, NASTARIN2)
                   + sh('M-17 -30H17V-22H-17Z', '#F9C79F') + '<ellipse cy="-30" rx="17" ry="4.500" fill="#A85A28"/>', 0, 0, 14)
               + t(26, 38, '#E5806E') + t(4, 42, '#8FB8E8') + t(-20, 43, '#E5806E'), x, y, 0, k)


def soat(x, y, k=1):
    return gur(f'<circle r="25" fill="#FFF" stroke="{NASTARIN2}" stroke-width="5"/>' + ch('M0 -18v3M18 0h-3M0 18v-3M-18 0h3', 2.6, KULRANG) + ch('M0 0V-12M0 0L9 5', 4, TOQ) + '<circle r="3" fill="#D2453A"/>', x, y, 0, k)


def qogoz(x, y, k=1):
    """Hojatxona qogʻozi oʻrami."""
    c = ' stroke="#B4A9CF" stroke-width="3" stroke-linejoin="round"'
    return gur(f'<path d="M-30 -30H18V26H-30Z" fill="#FFF"/><path d="M18 -26V44L10 39L2 44L-6 39L-14 44V0H18Z" fill="#F1ECFB"{c}/><path d="M-30 -30H18C28 -30 34 -18 34 -2C34 14 28 26 18 26H-30Z" fill="#FFF"{c}/>'
               f'<ellipse cx="-30" cy="-2" rx="15" ry="28" fill="#F3EEFC"{c}/><ellipse cx="-30" cy="-2" rx="5.500" ry="11" fill="#C98B4B"/>' + ch('M-4 -20V16M10 -20V16', 2.2, KULRANG, '.8'), x, y, 0, k)


pif = lambda x, y, k=1: gur(sh('M-14 11C-24 11 -26 -1 -17 -4C-18 -14 -5 -18 1 -11C8 -18 21 -13 18 -3C27 0 25 11 15 11Z', NASTARIN), x, y, 0, k)
SHIM, SHIM2 = '#8FB8E8', '#6F9DD6'
paypoq = lambda x, y, a: gur('<ellipse rx="13" ry="8.500" fill="#FFF" stroke="#D9D5E3" stroke-width="2.200"/>', x, y, a)
dogcha = lambda *n: ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#D9564B" opacity=".82"/>' for x, y, r in n)
a_harfi = ch('M-5 6L0 -7L5 6M-3 2H3', 3, NASTARIN2)
chaqmoq = sh('M3 -9L-9 8H-1L-5 22L9 3H1L6 -9Z', SARIQ)
tishlar = lambda: sh('M129 272Q151 264 173 272Q175 291 151 291Q127 291 129 272Z', OGIZ) + sh('M133 274Q151 268 169 274Q170 287 151 287Q132 287 133 274Z', OQ) + ch('M133 280H169M142 272V286M151 271V287M160 272V286', 1.8, '#D8B9B4')
buyum = (f'<circle cx="196" cy="316" r="15" fill="{YASHIL2}"/><circle cx="222" cy="306" r="15" fill="{YASHIL}"/><circle cx="191" cy="311" r="4" fill="#DDF2E6"/><circle cx="217" cy="301" r="4" fill="#EAF7EF"/>' + ch('M203 302Q208 292 216 291', 3.4, '#6FAE8A')
         + '<circle cx="224" cy="332" r="16" fill="#F6C667" stroke="#E3A93E" stroke-width="3"/><circle cx="224" cy="332" r="8.500" fill="none" stroke="#E3A93E" stroke-width="2.400"/>' + sh('M176 336C176 326 186 322 194 326C202 322 211 328 209 337C207 346 197 350 192 346C186 350 176 345 176 336Z', '#C98B4B') + ch('M193 327Q190 336 193 345', 2.4, '#A76E34'))
ushoq = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C98B4B"/>' for x, y, r in ((131, 279, 2.4), (136, 287, 1.8), (169, 281, 2.4), (163, 289, 2), (150, 292, 1.6)))
pechenye = lambda x, y: gur(sh('M-22 0A22 22 0 1 1 8 20.500Q4 14 -2 14Q-4 6 -11 7Q-14 0 -22 0Z', '#DDA45E') + ''.join(f'<circle cx="{a}" cy="{b}" r="3.200" fill="#8A5A34"/>' for a, b in ((-8, -10), (6, -12), (12, 0), (2, -1), (10, 11))), x, y, 160)

RASM = {
    'p_kolika': TANA + bosh(yonoq() + qis() + qosh(232, 226, 236, 3.2) + BUR + baqir(False) + tomchi(107, 262) + tomchi(196, 262), 'chaqaloq', 7)
        + yeng('M92 352Q84 340 86 332') + musht(84, 318, 1, .95) + yeng('M210 352Q218 340 216 332') + musht(218, 318, -1, .95),
    'p_isitma3': kichik(TANA + bosh(yonoq(1.5, 3) + kozlar(0, 3, 1, .62) + qosh(234, 227, 227) + BUR + ch('M139 278Q145 273 151 278Q157 283 163 278', 3, LAB), 'chaqaloq', -4), .92, 120) + termometr(222, 290, 20, 1.05),
    'p_sariq': TANA + bosh(kozlar(0, 1) + qosh(231, 226, 229) + BUR + TABASSUM, 'chaqaloq'),
    'p_ona': ona(),
    'p_vazn': kichik(TANA + bosh(kozlar(1, -2) + qosh(229, 223, 227) + BUR + f'<ellipse cx="151" cy="277" rx="5.500" ry="6" fill="{OGIZ}"/>', 'chaqaloq'), .8, 150, 306) + tarozi(),
    # koʻrpasiz: bazada 1 yoshgacha chaqaloq koʻrpa va yostiqsiz yotqiziladi (skriptlar/tekshir.mjs tekshiradi)
    'p_hushyor': kichik(TANA + bosh(uxla() + qosh(231, 226, 230) + BUR + ch('M144 276Q151 282 158 276', 3, LAB), 'chaqaloq', -9) + yeng('M92 352Q80 342 78 326') + musht(76, 312, 1, .95) + yeng('M210 352Q222 342 224 326') + musht(226, 312, -1, .95), .9, 130)
        + z_harfi(216, 196, .8) + z_harfi(238, 168, 1.15),
    'p_ekran': TANA + bosh('<defs><linearGradient id="nur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FC6FF" stop-opacity="0"/><stop offset="1" stop-color="#8FC6FF" stop-opacity=".75"/></linearGradient></defs><path d="M93 246H209C206 280 184 300 151 300C118 300 96 280 93 246Z" fill="url(#nur)"/>' + kozlar(0, 4, 1.08) + qosh(226, 220, 225) + BUR + f'<ellipse cx="151" cy="277" rx="4.500" ry="4" fill="{OGIZ}"/>', 'bola', 0)
        + gur(telefon(0, 0, 90, .95), 150, 334) + panja(108, 338, 0, .74) + panja(192, 338, 180, .74),
    'p_ikkitil': kichik(TANA + bosh(kozlar(0, -1) + qosh(227, 220, 226) + BUR + sh('M134 271Q151 276 168 271Q165 291 151 291Q137 291 134 271Z', OGIZ) + sh('M141 286Q151 278 161 286Q157 291 151 291Q145 291 141 286Z', TIL)), .84)
        + pufak(76, 172, 58, 42, -1, NASTARIN, chiziqlar(OQ)) + pufak(226, 172, 58, 42, 1, YASHIL, chiziqlar(OQ)),
    'p_kozqiy': TANA + bosh(oqli_koz(126, 0) + oqli_koz(176, -5.6) + qosh(226, 219, 224) + BUR + TABASSUM, 'chaqaloq', 0),
    'p_jilmay': TANA + bosh(kozlar(0, 0) + qosh(229, 226, 229) + BUR + ch('M143 277H159', 3.2, LAB), 'chaqaloq', 0),
    'p_eshitish': kichik(TANA + bosh(kozlar(4, 1) + qosh(229, 225, 229) + BUR + TOGRI, 'chaqaloq', 6), .9, 200) + shaqildoq(66, 214, -16) + tolqin(94, 210, 1, -4),
    'p_isitma': kichik(TANA + bosh(yonoq(1.5, 3) + kozlar(0, 3, 1, .58) + qosh(234, 227, 226) + BUR + ch('M139 278Q145 273 151 278Q157 283 163 278', 3, LAB)), .92, 120) + termometr(224, 288, 20, 1.05),
    'p_tish': TANA + bosh(yonoq(1.2, 1) + kozlar(0, 2) + qosh(232, 226, 225) + BUR + sh('M133 271Q151 266 169 271Q167 290 151 290Q135 290 133 271Z', OGIZ) + sh('M140 290v-8q5.500 -4 11 0v8zM152 290v-7q5 -3.500 10 0v6q-4 1 -10 1z', OQ) + tomchi(168, 284, '#A9D3F3')) + xalqa(206, 318) + panja(170, 334, -18, .8),
    'p_ovqatrad': TANA + bosh(kozlar(-4, 1) + qosh(225, 226, 232, 3.4) + BUR + ch('M141 279Q146 274 151 277Q156 280 161 275', 3.6, LAB), 'bola', -7) + qoshiq(196, 296, -20) + qol('M100 350Q112 340 128 338', 142, 331, -28, .86, 28),
    'p_emakla': f'<ellipse cx="150" cy="338" rx="118" ry="26" fill="{YASHIL}"/>' + yoy('M228 300Q242 290 240 268', 27, 'var(--bl2)') + yoy('M228 300Q242 290 240 268', 23.5, 'var(--bl)') + gur('<path d="M-11 6C-13 -4 -12 -16 -4 -19C6 -21 13 -14 12 -2L11 6Z" class="tt"/><path d="M-11 6C-13 -4 -12 -16 -4 -19C6 -21 13 -14 12 -2L11 6" class="tc" stroke-width="2.200"/>', 240, 254, 6)
        + '<path d="M150 330C150 286 190 268 222 276C250 284 256 312 244 330Z" class="blt"/><path d="M196 276Q214 272 226 277C250 285 256 312 244 330" class="bl2" stroke-width="2.6"/>'
        + kichik(bosh(kozlar(0, 1) + qosh(228, 222, 227) + BUR + TABASSUM, 'bola', -3), .9, 118, 322) + qol('M118 302Q96 314 84 324', 74, 330, 158, .82, 28) + qol('M170 304Q180 318 188 326', 200, 331, 14, .82, 28),
    'p_ajralish': TANA + etak() + bosh(kozlar(3, -4) + qosh(233, 226, 222) + BUR + GAMGIN + tomchi(110, 262), 'bola', 9) + qol('M150 344Q178 340 198 328', 212, 322, -22, .9, 28) + qol('M112 352Q160 362 196 352', 212, 348, -10, .9, 26),
    'p_tantrum': TANA + bosh(yonoq(1.5, 2) + qis() + qosh(222, 226, 238, 4) + BUR + baqir()) + yeng('M92 354Q78 342 76 330') + musht(74, 312, 1, 1.05) + yeng('M210 354Q224 342 226 330') + musht(228, 312, -1, 1.05)
        + ch('M72 184Q62 178 66 168Q58 162 62 152M230 184Q240 178 236 168Q244 162 240 152', 4.4, '#E5806E'),
    'p_yurish': kichik(TANA + bosh(kozlar(4, 4) + qosh(227, 221, 226) + BUR + TABASSUM, 'bola', 4), .92, 100) + gur(popuk(0, 0, 1), 196, 306, -6) + gur(popuk(0, 0, 1), 218, 326, 0, 1.06),
    'p_soz12': kichik(TANA + bosh(kozlar(2, -2) + qosh(226, 219, 225) + BUR + f'<ellipse cx="151" cy="277" rx="6" ry="6.500" fill="{OGIZ}"/>'), .88, 110) + pufak(224, 184, 62, 46, 1, OQ, '', True),
    'p_nutq': kichik(TANA + bosh(kozlar(0, 0) + qosh(230, 225, 227) + BUR + ch('M141 277Q151 280 161 277', 3.6, LAB), 'katta'), .88, 110) + pufak(224, 184, 62, 46, 1, OQ, uch_nuqta),
    'p_hojat': kichik(TANA + bosh(kozlar(4, 4) + qosh(231, 224, 224) + BUR + ch('M141 277Q146 273 151 277Q156 281 161 277', 3, LAB)), .92, 110) + tuvak(206, 334, 1),
    'p_sdvg': kichik(TANA + bosh(kozlar(4, -4.500, 1.04) + qosh(224, 216, 222) + BUR + sh('M139 272Q151 277 163 272Q161 284 151 284Q141 284 139 272Z', OGIZ), 'katta', 6), .92, 130) + kitob(326, False) + kapalak(228, 176),
    'p_ekran2': TANA + bosh(kozlar(-4, 1) + qosh(223, 226, 234, 3.4) + BUR + ch('M141 280Q151 274 161 280', 3.2, LAB) + ch('M146 286Q151 288 156 286', 2.2, BURUN), 'katta', -5)
        + telefon(150, 330, 8, .92) + qol('M94 340Q96 356 120 350', 132, 342, -16, .84, 28) + qol('M208 340Q206 358 184 352', 172, 326, 196, .84, 28),
    'p_dostsizlik': TANA + bosh(kozlar(-4, 3) + qosh(234, 227, 224) + BUR + GAMGIN, 'katta', -6) + top(152, 336) + koptok_qollari,
    'p_disleksiya': kichik(TANA + bosh(kozlar(0, 4) + qosh(233, 226, 224) + BUR + ch('M139 278Q145 273 151 278Q157 283 163 278', 3, LAB), 'katta', 0), .92, 130) + kitob(322) + panja(88, 340, 0, .74) + panja(214, 340, 180, .74)
        + gur(ch('M-10 12L0 -12L10 12M-6 4H6', 5, NASTARIN2), 214, 178, 18) + gur(f'<ellipse rx="8.500" ry="10.500" fill="none" stroke="{YASHIL2}" stroke-width="5"/>', 240, 208, -12),
    'p_tungi': kichik(TANA + bosh(uxla() + qosh(235, 227, 222, 3.4) + BUR + sh('M141 281Q141 271 151 271Q161 271 161 281Q151 285 141 281Z', OGIZ), 'katta', -6) + korpa(), .9, 120)
        + bulut(222, 178, ch('M-14 5L-7 -4L-1 7L7 -5L12 6L19 -2', 3.4, '#F1EAFF')) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{TUMAN}"/>' for x, y, r in ((203, 207, 4.6), (196, 217, 3))),
    # Quyidagilar bosh roʻyxatga kam chiqadi: «Hammasi», qidiruv va javob oynasi uchun
    'p_refleks': yeng('M98 336Q70 326 66 296') + yeng('M204 336Q232 326 236 296') + panja(62, 268, -104, .92) + panja(240, 268, -76, .92)
        + kichik(TANA + bosh(kozlar(0, 0, 1.12) + qosh(223, 215, 221) + BUR + f'<ellipse cx="151" cy="279" rx="8" ry="9.500" fill="{OGIZ}"/>', 'chaqaloq', 0), .9, 151),
    'p_bogilish': kichik(TANA + bosh(kozlar(4, 4, 1.06) + qosh(225, 217, 223) + BUR + f'<ellipse cx="151" cy="278" rx="7" ry="8" fill="{OGIZ}"/>', 'bola', 5), .92, 110) + buyum,
    'p_ism': kichik(TANA + bosh(kozlar(4.500, 3) + qosh(228, 222, 226) + BUR + ch('M140 275Q151 283 162 275', 3, LAB), 'bola', 6), .88, 180) + pufak(76, 178, 56, 44, 1, OQ, ch('M0 -12V2', 5.400, NASTARIN2) + f'<circle cy="11" r="3.400" fill="{NASTARIN2}"/>') + top(230, 326, 25),
    'p_autizm': kichik(TANA + bosh(kozlar(-2, 2) + qosh(229, 225, 228) + BUR + TOGRI, 'bola', -3), .88, 110)
        + pufak(222, 184, 66, 48, 1, OQ, yoy('M-2 -5H21', 11, 'var(--t2)') + yoy('M-2 -5H21', 8, 'var(--t)') + '<path d="M-20 -8Q-20 -12 -14 -12H0Q6 -12 6 -6V7Q6 13 0 13H-14Q-20 13 -20 8Z" class="tt"/><path d="M-20 -8Q-20 -12 -14 -12H0Q6 -12 6 -6V7Q6 13 0 13H-14Q-20 13 -20 8ZM-6 1H6M-6 7H5" class="tc" stroke-width="2"/>', True),
    'p_enurez': kichik(TANA + bosh(yonoq(1.3, 1) + kozlar(-4, 3) + qosh(233, 226, 224) + BUR + ch('M141 277Q146 273 151 277Q156 281 161 277', 3, LAB), 'katta', -5) + korpa(), .92, 130) + oy(230, 180, 1.05)
        + sh('M150 312c-9 13 -13 18 -13 24a13 13 0 0 0 26 0c0 -6 -4 -11 -13 -24z', '#5FA6E0') + ch('M145 336a6 6 0 0 0 5 6', 2.600, OQ),
    'p_enkoprez': kichik(TANA + bosh(yonoq(1.3, 1) + kozlar(-4, 3) + qosh(233, 226, 224) + BUR + ch('M141 278Q151 273 161 278', 3, LAB), 'katta', -5), .92, 110) + unitaz(220, 318, .84),
    'p_xurrak': kichik(TANA + bosh(uxla() + qosh(230, 225, 229) + BUR + f'<ellipse cx="151" cy="279" rx="9" ry="8" fill="{OGIZ}"/>' + sh('M145 284Q151 279 157 284Q154 287 151 287Q148 287 145 284Z', TIL), 'katta', -10) + korpa(), .9, 116)
        + gur(ch('M0 -8Q7 0 0 8M10 -14Q21 0 10 14M20 -20Q35 0 20 20', 4.6, NASTARIN2), 208, 222, -24) + z_harfi(238, 164, 1.05),
    'p_barmoq': TANA + bosh(kozlar(0, 2, 1, .4) + qosh(230, 225, 229) + BUR + ch('M143 277Q151 272 159 277', 3, LAB), 'katta', 0) + yeng('M208 356Q204 334 176 318', 28) + musht(158, 308, 1, 1)
        + yoy('M147 302Q144 290 150 281', 13.500, 'var(--t2)') + yoy('M147 302Q144 290 150 281', 10.500, 'var(--t)'),
    'p_balogat': kichik(TANA + bosh(kozlar(4, -2) + qosh(228, 221, 226) + BUR + TOGRI, 'katta', 3), .9, 90) + chizgich(),
    'p_vazn_bmi': kichik(TANA + bosh(kozlar(4, 4) + qosh(229, 223, 227) + BUR + ch('M141 276Q151 282 161 276', 3, LAB), 'katta', 4), .92, 100) + pol_tarozisi(204, 322, .98),
    # koʻrish tekshiruvidagi holat: bitta koʻzini kafti bilan yopib, jadvalga qaraydi
    'p_korish': kichik(TANA + bosh(koz(176, 3, -2, 1.04) + qosh(228, 220, 225) + BUR + ch('M142 277Q151 281 160 276', 3, LAB), 'katta', 4) + yeng('M104 350Q86 326 104 294', 27) + panja(109, 268, -72, .98), .9, 100) + koz_jadvali(224, 192),
    'p_eshitish2': kichik(TANA + bosh(kozlar(-3, 0) + qosh(226, 218, 226) + BUR + f'<ellipse cx="151" cy="278" rx="5.500" ry="6" fill="{OGIZ}"/>', 'katta', -4), .9, 200) + yeng('M112 342Q84 336 80 300', 27) + panja(80, 272, -82, .86) + tolqin(46, 236, 1, 8),
    'p_duduq': kichik(TANA + bosh(kozlar(1, -1) + qosh(231, 224, 224) + BUR + sh('M139 273Q151 270 163 273Q162 285 151 285Q140 285 139 273Z', OGIZ)), .88, 110)
        + pufak(218, 182, 76, 44, 1, OQ, gur(a_harfi, -24, 1) + gur(a_harfi, 0, 1) + gur(a_harfi, 24, 1) + ch('M-14 2h4M10 2h4', 3, NASTARIN2)),
    'p_talaffuz': kichik(TANA + bosh(kozlar(1, -1) + qosh(227, 221, 226) + BUR + sh('M134 271Q151 267 168 271Q166 290 151 290Q136 290 134 271Z', OGIZ) + sh('M140 286Q142 276 151 275Q160 276 162 286Q157 290 151 290Q145 290 140 286Z', TIL), 'katta'), .88, 110)
        + pufak(222, 182, 66, 46, 1, OQ, ch('M-22 3Q-17 -13 -12 0Q-7 13 -2 0Q3 -13 8 0Q13 13 21 -4', 4.600, NASTARIN2)),
    'p_tantrum2': kichik(TANA + bosh(yonoq(1.6, 3) + kozlar(0, 1) + qosh(218, 226, 239, 4.600) + BUR + tishlar(), 'katta') + yeng('M92 354Q78 342 76 330') + musht(74, 312, 1, 1.05) + yeng('M210 354Q224 342 226 330') + musht(228, 312, -1, 1.05), .9, 130) + bulut(226, 166, gur(chaqmoq, 0, 14)),
    'p_xavotir': kichik(TANA + bosh(kozlar(0, 0, 1.14) + qosh(229, 217, 213, 3.2) + BUR + ch('M136 279Q141 273 146 279Q151 285 156 279Q161 273 166 279', 3.2, LAB), 'katta', 0) + yeng('M94 352Q88 336 98 326', 27) + yeng('M208 352Q214 336 204 326', 27) + panja(104, 306, -72, .84) + panja(198, 306, -108, .84), .94, 150)
        + ch('M66 214Q60 221 66 228Q72 235 66 242M54 220Q49 226 54 232Q59 238 54 244M236 214Q242 221 236 228Q230 235 236 242M248 220Q253 226 248 232Q243 238 248 244', 3.600, NASTARIN2),
    'p_tik': '<path d="M78 380C78 334 100 306 134 298L170 294C196 284 222 288 228 312C234 336 232 356 232 380Z" class="blt"/><path d="M128 298Q151 316 174 294" style="stroke:var(--bh)" fill="none" stroke-linecap="round" stroke-width="7"/>'
        + bosh(ch('M137 241L116 249L136 256', 3.4) + koz(176) + ch('M113 234Q124 232 135 237', 3, QOSH) + ch('M168 226Q178 221 188 227', 3, QOSH) + BUR + ch('M140 278Q149 281 161 275', 3, LAB), 'katta', -7) + ch('M222 268L230 257M236 276L248 267M242 292L256 288', 4.200, NASTARIN2),
    'p_yolgon': kichik(TANA + bosh(kozlar(-5, 0) + ch('M114 229Q124 223 134 227M168 220Q178 214 188 222', 3, QOSH) + BUR + ch('M137 277Q152 286 166 272', 3.2, LAB) + ushoq, 'katta', -4), .94, 120) + pechenye(222, 304) + qol('M200 356Q206 344 210 338', 214, 326, -62, .86, 27),
    'p_bulling': kichik(TANA + bosh(kozlar(0, 4, 1, .3) + qosh(235, 227, 223) + BUR + GAMGIN + tomchi(110, 262), 'katta', -3), .8, 150)
        + pufak(76, 176, 60, 44, 1, TUMAN, ch('M-18 5L-9 -7L0 6L9 -7L18 5', 4.200, '#F1EAFF')) + pufak(226, 176, 60, 44, -1, TUMAN, ch('M-18 5L-9 -7L0 6L9 -7L18 5', 4.200, '#F1EAFF')),
    'p_maktab_istamaslik': kichik(TANA + bosh(kozlar(-4, 2) + qosh(227, 227, 231, 3.2) + BUR + ch('M140 280Q151 273 162 280', 3.2, LAB), 'katta', -8), .92, 110) + ryukzak(212, 314, 1),
    'p_chokish': f'<defs>{ikat()}</defs>' + kichik(TANA + bosh(kozlar(4, 4) + qosh(226, 220, 225) + BUR + ch('M141 275Q151 282 161 275', 3, LAB), 'bola', 4), .88, 120)
        + yoy('M20 352Q50 352 76 341', 42, 'url(#ok)') + yoy('M71 325L84 352', 5, 'var(--oh)') + panja(96, 335, -18, 1.08) + togora(),
    # Shoshilinch mavzular (egasi, 2026-12-30)
    'p_yiqilish': kichik(TANA + bosh(yonoq(1.3, 1) + kozlar(-2, 1) + qosh(234, 226, 221, 3.2) + BUR + GAMGIN + tomchi(110, 262) + tomchi(192, 262), 'bola', -5)
        + sh('M166 190C160 164 176 150 192 156C207 162 208 180 196 196C186 188 176 187 166 190Z', '#F0867F') + ch('M177 169Q182 163 189 165', 4, '#FBD5CE'), .88, 130) + ch('M178 156L174 147M197 157L203 148M207 171L217 166', 4.4, '#E5806E'),
    'p_kuyish': kichik(TANA + bosh(yonoq(1.4, 2) + qis() + qosh(232, 226, 236, 3.2) + BUR + baqir() + tomchi(107, 262), 'bola', 5), .88, 100) + yeng('M84 350Q66 338 64 318', 25) + panja(62, 292, -96, .9)
        + '<ellipse cx="62" cy="287" rx="12" ry="14" fill="#E0564B" opacity=".55"/><ellipse cx="62" cy="288" rx="7" ry="8.500" fill="#D2453A" opacity=".6"/>' + piyola(214, 320, .92),
    'p_zahar': kichik(TANA + bosh(yonoq(1.2, 1) + qis() + qosh(232, 226, 236, 3.2) + BUR + sh('M130 282Q151 266 172 282Q168 290 151 290Q134 290 130 282Z', OGIZ) + sh('M141 281Q151 277 161 281V295Q161 305 151 305Q141 305 141 295Z', TIL) + ch('M151 285V296', 2, '#C96C68'), 'bola', 6), .88, 100) + dori(214, 300, .92),
    # yonboshlab, qattiq polda, yostiq va koʻrpasiz: javobdagi birinchi yordam holati
    'p_tutqanoq': f'<ellipse cx="150" cy="328" rx="110" ry="24" fill="{YASHIL}"/>' + yoy('M204 306Q226 294 240 312', 25, SHIM2) + yoy('M204 306Q226 294 240 312', 21, SHIM) + paypoq(243, 320, 64)
        + yoy('M200 318Q222 322 226 334', 26, SHIM2) + yoy('M200 318Q222 322 226 334', 22, SHIM) + paypoq(230, 341, 84)
        + '<path d="M118 292C136 268 176 266 200 284C222 300 222 330 200 336C168 344 136 340 118 326Z" class="blt"/><path d="M150 274Q176 268 200 284C222 300 222 330 200 336" class="bl2" stroke-width="2.6"/>'
        + gur(gur(bosh(koz(126, 0, -3, 1, .6) + koz(176, 0, -3, 1, .6) + qosh(229, 225, 230) + BUR + ch('M142 278H160', 3, LAB), 'bola', 0), -150, -240), 98, 290, -80, .74) + qol('M150 300Q158 326 134 330', 126, 330, 176, .72, 22)
        + soat(212, 178, 1.05) + ch('M168 238Q161 245 168 252M184 236Q177 243 184 250M54 226Q47 233 54 240M44 236Q37 243 44 250', 3.8, NASTARIN2),
    'p_ich_ketish': kichik(TANA + bosh(yonoq(1.2, 1) + kozlar(-2, 3, 1, .35) + qosh(235, 227, 224, 3.2) + BUR + ch('M138 279Q143 274 148 279Q153 284 158 279Q161 276 164 277', 3.2, LAB), 'bola', -6) + qol('M94 330Q92 356 120 352', 134, 344, -12, .9, 28), .8, 90) + qogoz(220, 300, .95),
    'p_toshma': TANA + bosh(kozlar(0, 1) + qosh(234, 226, 223, 3.2) + BUR + GAMGIN + dogcha((112, 262, 5), (124, 276, 4), (104, 246, 3.6), (134, 288, 3.6), (184, 264, 4.6), (196, 250, 4), (176, 280, 3.8), (192, 278, 3.4), (150, 222, 4), (164, 230, 3.2), (138, 232, 3.2), (151, 292, 3)), 'bola', 3),
    'p_yotal': kichik(TANA + bosh(yonoq(1.3, 1) + qis() + qosh(230, 226, 234, 3.2) + BUR + sh('M140 281Q140 269 151 269Q162 269 162 281Q162 291 151 291Q140 291 140 281Z', OGIZ), 'bola', 9), .92, 100) + yeng('M200 356Q208 342 186 326', 27) + musht(172, 306, -1, .95)
        + pif(218, 262, 1) + pif(238, 230, .62),
    'p_yol': kreslo() + kichik(TANA + kamar() + bosh(kozlar(0, -1) + qosh(227, 221, 226) + BUR + TABASSUM, 'katta', 0), .86, 151),
}
# Sargʻaygan teri: faqat shu rasmda teri ranglari almashadi
CSS = {'p_sariq': 'svg{--t:#F1D38A;--t3:#F9E5B4;--t2:#D8AF60;--y:#E8925F}'}
# Koʻz pirpirashi va koʻz yoshi: alohida uslub, kam harakat sozlamasida ilova uni olib tashlaydi (ilova/src/qahramon.ts)
HARAKAT = ('<style class="h">@keyframes q{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}@keyframes m{0%{transform:translateY(-3px);opacity:0}20%,80%{opacity:1}100%{transform:translateY(18px);opacity:0}}'
           '.q{animation:q 5s infinite}.tom{animation:m 2.6s infinite ease-in}</style>')


def yuz_svg(kalit):
    """Tayyor SVG matni."""
    ich = RASM[kalit]
    uslub_, defs = uslub(ich)
    uslub_ = uslub_.replace('/*k*/', CSS.get(kalit, '') + '/*k*/', 1)
    ich = re.sub(r'(\d+\.\d{3,})', lambda m: f'{float(m[1]):.2f}'.rstrip('0').rstrip('.'), uslub_ + HARAKAT + defs + ich)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 138 220 214">{ich}</svg>\n'
