"""Bosh rasm: ona va bola quchoqda, va bola portreti (dumaloq belgi). Qora kontur yoʻq.

Soch, koʻylak, bola jinsi va kiyimi — oʻyin rasmlaridagi koʻrinishning oʻzi (oyin_rasm/korinish.py):
sinflar va CSS oʻzgaruvchilari. Hamma soch turi rasmda bor, ilova profilda tanlanganini koʻrsatadi.
"""
GUL, GUL2, GUL3, MARKAZ = '#F2A48C', '#E07F66', '#FBE3D9', '#8A4A3A'
BARG, BARG2 = '#A9BBA4', '#8BA287'
KIPRIK, BURUN, LAB, BANT, BANT2, SIRGA = '#43241D', '#D98F70', '#C4574F', '#DC5F56', '#C24A45', '#F8C758'


def chiziq(d, w, sinf='', rang='', op=''):
    """Yumaloq uchli chiziq: rangi sinfdan yoki toʻgʻridan-toʻgʻri."""
    r = f'class="{sinf}"' if sinf else f'stroke="{rang}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{d}" {r} stroke-width="{w}"' + (f' opacity="{op}"' if op else '') + '/>'


def yoy(d, w, tola):
    """Qalin chiziq bilan chizilgan qoʻl yoki barmoq (tola: var(--x) yoki url(#x))."""
    return f'<path d="{d}" style="fill:none;stroke:{tola};stroke-width:{w};stroke-linecap:round;stroke-linejoin:round"/>'


def gul(x, y, r, c, c2, m, b=0):
    s = f'<g transform="translate({x} {y}) rotate({b})">'
    for i in range(5):
        s += (f'<path d="M0 0C{-r * .62:.1f} {-r * .35:.1f} {-r * .58:.1f} {-r * 1.02:.1f} {-r * .1:.1f} {-r:.1f}Q0 {-r * .86:.1f} {r * .1:.1f} {-r:.1f}C{r * .58:.1f} {-r * 1.02:.1f} {r * .62:.1f} {-r * .35:.1f} 0 0Z" fill="{c}" transform="rotate({i * 72})"/>'
              f'<path d="M0 {-r * .2:.1f}V{-r * .55:.1f}" stroke="{c2}" stroke-width="{r * .06:.2f}" stroke-linecap="round" transform="rotate({i * 72})"/>')
    s += f'<circle r="{r * .17:.1f}" fill="{m}"/>'
    s += ''.join(f'<circle cx="0" cy="{-r * .33:.1f}" r="{r * .045:.2f}" fill="{m}" transform="rotate({36 + i * 72})"/>' for i in range(5))
    return s + '</g>'


def shox(x, y, h, c, c2, b=0, n=5):
    s = f'<g transform="translate({x} {y}) rotate({b})"><path d="M0 0Q{h * .06:.1f} {-h * .5:.1f} 0 {-h}" stroke="{c2}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    for i in range(n):
        yy = -h * (.16 + .17 * i)
        L = h * (.30 - .03 * i)
        for t in (-1, 1):
            s += f'<path d="M0 0C{L * .3:.1f} {-L * .42:.1f} {L * .8:.1f} {-L * .36:.1f} {L:.1f} 0C{L * .7:.1f} {L * .2:.1f} {L * .28:.1f} {L * .2:.1f} 0 0Z" fill="{c if t > 0 else c2}" transform="translate({h * .03:.1f} {yy:.1f}) scale({t} 1) rotate(-46)"/>'
    return s + f'<path d="M0 0C{-h * .07:.1f} {-h * .08:.1f} {-h * .05:.1f} {-h * .18:.1f} 0 {-h * .24:.1f}C{h * .05:.1f} {-h * .18:.1f} {h * .07:.1f} {-h * .08:.1f} 0 0Z" fill="{c}" transform="translate(0 {-h * .96:.1f})"/></g>'


def koz(x, y, w, k=1, b=0):
    """Yumuq koʻz: pastga egilgan qovoq va toʻrt kiprik."""
    s = f'<g transform="translate({x} {y}) rotate({b})">' + chiziq(f'M{-w} 0Q0 {w * .75:.1f} {w} 0', f'{2.6 * k:.2f}', rang=KIPRIK)
    d = ''
    for t, dx, dy in ((-.72, -2.6, 3.2), (-.25, -1.2, 4.4), (.3, 1.2, 4.4), (.75, 2.8, 3.2)):
        d += f'M{t * w:.1f} {w * .375 * (1 - t * t):.1f}l{dx * k:.1f} {dy * k:.1f}'
    return s + chiziq(d, f'{1.7 * k:.1f}', rang=KIPRIK) + '</g>'


def ikat():
    """Koʻylak naqshi (id="ok"): abr, chetlari pogʻonali romb. Ranglari tanlangan koʻylakniki."""
    romb = ''.join(
        f'<g transform="translate({x} {y})"><path d="M0-25l4 6-1 3 5 5-1 4 4 7-4 7 1 4-5 5 1 3-4 6-4-6 1-3-5-5 1-4-4-7 4-7-1-4 5-5-1-3z" style="fill:var(--on1)" opacity=".8"/>'
        '<path d="M0-13l3 5 0 3 3 5-3 5 0 3-3 5-3-5 0-3-3-5 3-5 0-3z" style="fill:var(--on2)"/><path d="M0-4l2.4 4L0 4l-2.4-4z" style="fill:var(--on1)"/></g>'
        for x, y in ((14, 18.5), (42, 55.5), (14, 92.5), (42, -18.5)))
    return ('<pattern id="ok" width="56" height="74" patternUnits="userSpaceOnUse" patternTransform="rotate(8)">'
            f'<rect width="56" height="74" style="fill:var(--ol)"/><g style="opacity:var(--onk)">{romb}</g></pattern>')


def panja(x, y, burchak, k=1, bosh=0, ortdan=False):
    """Qoʻl panjasi: kaft va toʻrt barmoq +x tomonga. bosh: bosh barmoq tomoni (-1 yuqorida, 1 pastda, 0 koʻrinmaydi).
    ortdan: qoʻl gavda ortidan aylanib chiqqan, bilagi koʻrinmaydi (kaft orqasi yumaloq)."""
    kaft = ('M2 -14.500C-7 -14 -11 -7 -11 0C-11 7 -7 14 2 14.500L13 13.500L13 -13.500Z' if ortdan else
            'M-15 -13C-6 -16.500 6 -16 13 -13.500L13 13.500C6 16 -6 16.500 -15 13Z')
    barmoq = [(-10.4, 15, -1.2), (-3.5, 19.5, -.4), (3.4, 19, .4), (10.2, 14, 1.2)]
    B = [f'M4 {a}L{8 + u} {a + e}' for a, u, e in barmoq]
    if bosh:
        B.append(f'M-6 {bosh * 11}Q2 {bosh * 20} 13 {bosh * 20.500}')
    ost = ''.join(yoy(d, 10.2, 'var(--t2)') for d in B)
    ust = ''.join(yoy(d, 7.8, 'var(--t)') for d in B)
    ajr = 'M10 -7L21 -7.200M11 0L25 0M10 6.900L21 7.300'
    return (f'<g transform="translate({x} {y}) rotate({burchak}) scale({k})">{ost}<path d="{kaft}" class="tc" stroke-width="2.4"/>'
            f'<path d="{kaft}" class="tt"/>{ust}{chiziq(ajr, 1.5, "tc")}</g>')


# ---------------- Bola boshi (portret, quchoq va bagʻrida uchun bitta) ----------------

def _bant(x, y, z, k=1):
    """Kokil bogʻichi."""
    return (f'<g transform="translate({x} {y}) scale({z * k} {k})"><path d="M0 0C-9 -13 -1 -23 5 -17C9 -13 6 -5 0 0C11 -10 24 -10 24 -1C24 8 10 7 0 0C5 9 3 19 -5 17C-12 15 -7 5 0 0Z" fill="{BANT}"/>'
            f'<circle r="5.400" fill="{BANT2}"/></g>')


def _kokil(z):
    """Bitta kokil (kelib chiqishi: bogʻich)."""
    return (f'<g transform="translate({151 + z * 57} 208) scale({z * .88} .88)"><path d="M-8 -9C12 -27 38 -13 39 14C39.500 32 32 45 18 51C21 36 17 22 4 11Z" class="bs"/>'
            f'<path d="M7 -8C22 -9 30 4 28 24M4 3C14 9 20 18 22 32" class="bsc" stroke-width="2.6" opacity=".75"/></g>')


def bola_boshi(tr, ochiq=False, ong_kokil=True):
    """Bola boshi. ochiq: koʻzi ochiq, kulib turibdi; aks holda koʻzi yumuq. ong_kokil: qizning oʻng kokili
    (quchoqda u ona yuzini toʻsardi, shuning uchun chizilmaydi)."""
    o = [f'<g transform="{tr}">']
    a = o.append
    a(f'<g class="j-qiz">{_kokil(-1)}{_kokil(1) if ong_kokil else ""}</g>')
    a('<ellipse cx="91" cy="252" rx="11" ry="14" class="t2"/><ellipse cx="93" cy="252" rx="6" ry="8" class="tt"/>')
    a('<path d="M92 236C92 200 118 180 151 180C184 180 210 200 210 236C210 276 186 300 151 300C116 300 92 276 92 236Z" class="t"/>')
    a('<ellipse cx="112" cy="266" rx="17" ry="14" class="y"/><ellipse cx="190" cy="266" rx="17" ry="14" class="y"/>')
    if ochiq:
        a(''.join(f'<ellipse cx="{x}" cy="248" rx="7.4" ry="8.4" fill="#3A221C"/><circle cx="{x - 2.4}" cy="245" r="2.7" fill="#FFF"/>' for x in (126, 176)))
    else:
        a(koz(126, 247, 10.5, .9, 3) + koz(176, 247, 10.5, .9, -3))
    a(chiziq('M115 230Q124 225 133 229M169 229Q178 225 187 230', 2.8, 'bsc'))
    a(chiziq('M146 258Q151 263 156 258', 2.6, rang=BURUN))
    if ochiq:
        a('<path d="M137 270Q151 275 165 270C164 283 158 289 151 289C144 289 138 283 137 270Z" fill="#B9473F"/><path d="M144 285Q151 280 158 285Q155 289 151 289Q147 289 144 285Z" fill="#F29A8E"/>')
    else:
        a(chiziq('M138 273Q151 286 164 273', 3, rang=LAB))
    a('<g class="j-ogil"><path d="M150 170C146 152 158 144 168 150C160 152 158 160 162 170Z" class="bs"/>'
      '<path d="M89 240C84 192 114 164 154 166C194 166 220 196 213 240C208 224 200 214 188 208C176 216 150 216 138 204C128 216 100 216 89 240Z" class="bs"/>'
      '<path d="M106 200C114 186 130 178 146 178M170 180C186 184 198 194 203 208" class="bsc" stroke-width="3" opacity=".8"/></g>')
    a('<g class="j-qiz"><path d="M88 240C83 190 113 165 151 165C190 165 219 190 214 240C210 226 202 213 186 203C176 211 164 214 151 214C138 214 126 211 117 203C100 213 92 226 88 240Z" class="bs"/>'
      '<path d="M151 166V188M106 196C114 183 128 176 142 175M160 175C176 176 190 184 197 197" class="bsc" stroke-width="2.8" opacity=".8"/>'
      f'{_bant(94, 206, -1)}{_bant(208, 206, 1) if ong_kokil else ""}</g>')
    a('</g>')
    return ''.join(o)


def portret():
    return ('<path d="M84 380C84 320 112 292 150 292C190 292 218 320 218 380Z" class="blt"/>' + chiziq('M126 296Q151 315 176 296', 7, rang='var(--bh)').replace('stroke="var(--bh)"', 'style="stroke:var(--bh)"')
            + bola_boshi('rotate(4 150 240)'))


# ---------------- Ona sochi ----------------
BOSH_TR = 'translate(-14 15) rotate(-14 246 146)'


def _soch_orqa():
    """Tana ortidagi soch: uzun sochning yelkadan tushgani."""
    return ('<g class="s-uzun" transform="translate(-14 15)"><path d="M214 58C276 26 336 66 338 140C340 190 352 214 366 262C382 318 372 380 344 430C330 456 300 470 286 470L210 470C190 400 176 330 176 250C160 180 166 92 214 58Z" class="s"/>'
            '<path d="M322 132C326 200 352 250 352 320C352 366 340 400 322 436M306 120C308 196 332 250 330 330" class="sc" stroke-width="3" opacity=".45"/></g>')


def _bosh_orqa():
    """Yuz ortidagi qatlam: turmak va ensa sochi yoki roʻmol."""
    turmak = ('<g class="s-turmak"><g transform="translate(17 11) scale(.95)"><path d="M258 62C250 34 268 12 294 12C322 12 336 36 328 62C320 84 270 86 258 62Z" class="s"/>'
              '<path d="M266 54C264 34 282 20 300 24M276 58C276 42 290 32 306 36C316 39 320 48 318 58M288 60C290 52 298 48 306 50" class="sc" stroke-width="2.8" opacity=".75"/></g>'
              '<path d="M180 132C178 40 316 40 315 130C315 146 312 158 307 168L190 168C183 156 180 146 180 132Z" class="s"/></g>')
    romol = ('<g class="s-romol"><path d="M174 134C168 34 324 34 319 134C322 176 314 208 304 232L188 232C178 208 170 176 174 134Z" class="rl"/></g>')
    return turmak + romol


def _romol_etak():
    """Roʻmolning iyak ostidan oʻtib, yelkaga tushgan qismi (koʻylak ustida)."""
    return ('<g class="s-romol"><path d="M182 214C180 246 176 262 160 284C190 316 236 330 284 322C318 316 340 300 344 288C326 268 312 240 306 204C288 236 220 244 182 214Z" class="rl"/>'
            '<path d="M160 284C190 316 236 330 284 322C318 316 340 300 344 288" style="fill:none;stroke:var(--rl3);stroke-width:4.5;stroke-linecap:round"/>'
            '<path d="M196 238C226 262 276 260 306 230M190 262C226 290 286 288 322 262" class="rc" stroke-width="3" opacity=".9"/></g>')


def _soch_old(gullar):
    """Peshona ustidagi soch yoki roʻmol cheti."""
    g = gul(300, 92, 19, GUL, GUL2, MARKAZ, 10) + gul(317, 116, 13, GUL3, GUL2, MARKAZ, 40) if gullar else ''
    g2 = gul(298, 84, 18, GUL, GUL2, MARKAZ, 10) + gul(314, 106, 12, GUL3, GUL2, MARKAZ, 40) if gullar else ''
    uzun = ('<g class="s-uzun"><path d="M238 58C204 58 178 86 178 128C178 160 184 184 190 200C188 176 190 160 196 146C206 122 230 104 242 78C254 104 284 116 296 144C303 160 304 176 303 196C316 176 322 150 318 120C312 78 276 54 238 58Z" class="s"/>'
            f'<path d="M232 72C212 82 194 104 190 134M252 72C276 82 300 104 306 138" class="sc" stroke-width="2.6" opacity=".6"/>{g}</g>')
    turmak = ('<g class="s-turmak"><path d="M185 158C170 74 210 52 248 52C292 52 324 76 308 156C309 118 292 98 270 86C250 106 202 104 185 158Z" class="s"/>'
              '<path d="M198 108C210 86 232 72 262 72M208 118C226 98 246 92 262 80M278 74C294 82 304 98 308 118" class="sc" stroke-width="2.7" opacity=".7"/>'
              f'{g2}</g>')
    romol = ('<g class="s-romol"><path d="M187 152C168 64 208 44 247 44C286 44 326 64 306 152C304 110 284 84 247 84C210 84 189 110 187 152Z" class="rl"/>'
             '<path d="M187 152C189 110 210 84 247 84C284 84 304 110 306 152" style="fill:none;stroke:var(--rl3);stroke-width:5;stroke-linecap:round"/>'
             '<path d="M188 110C196 78 220 60 250 60M202 88C220 72 262 66 288 84" class="rc" stroke-width="3" opacity=".8"/></g>')
    return uzun + turmak + romol


def _ona_boshi(gullar):
    quloq = ('<g class="s-turmak"><ellipse cx="303" cy="154" rx="10" ry="15" class="t2"/><ellipse cx="302" cy="154" rx="5" ry="9" class="tt"/></g>'
             f'<circle cx="305" cy="174" r="5" fill="{SIRGA}" class="s-turmak"/>')
    return (f'<g transform="{BOSH_TR}">{_bosh_orqa()}{quloq}'
            '<path d="M190 128C188 84 214 62 246 62C282 62 304 88 302 130C300 176 280 214 247 215C214 214 192 172 190 128Z" class="t"/>'
            '<ellipse cx="212" cy="170" rx="19" ry="15" class="y"/><ellipse cx="280" cy="170" rx="19" ry="15" class="y"/>'
            + koz(221, 146, 13, 1, 4) + koz(271, 146, 13, 1, -4)
            + '<path d="M206 122Q219 113 233 119M260 119Q274 113 287 122" class="sc" style="stroke:var(--s)" stroke-width="3.6"/>'
            + chiziq('M247 146C249 156 252 162 249 166Q246 169 242 167', 2.4, rang=BURUN)
            + '<path d="M233 182Q247 196 262 181Q247 188 233 182Z" class="l" style="stroke:var(--l)" stroke-width="2.6" stroke-linejoin="round"/>'
            + _soch_old(gullar) + '</g>')


def quchoq(gullar=True):
    o = []
    a = o.append
    a(f'<defs>{ikat()}<linearGradient id="om" x1="0" y1="0" x2="1" y2="0"><stop offset="0" style="stop-color:var(--ol2);stop-opacity:0"/><stop offset="1" style="stop-color:var(--ol2);stop-opacity:.55"/></linearGradient></defs>')
    if gullar:
        a(shox(40, 452, 170, BARG, BARG2, -10) + shox(84, 470, 120, BARG, BARG2, -24, 4) + shox(372, 452, 180, BARG, BARG2, 12) + shox(338, 474, 120, BARG, BARG2, 30, 4))
    a(_soch_orqa())
    # boʻyin va koʻylak
    a('<path d="M204 200L210 262C214 292 270 296 274 262L270 196Z" class="t2"/>')
    d = 'M96 474C98 400 128 318 204 270C222 300 266 300 284 262C340 282 372 350 376 474Z'
    a(f'<path d="{d}" fill="url(#ok)"/><path d="{d}" fill="url(#om)"/>')
    a('<path d="M203 270C222 302 268 302 285 262" style="fill:none;stroke:var(--oh);stroke-width:5;stroke-linecap:round"/>')
    a(_romol_etak())
    a(_ona_boshi(gullar))
    # bola tanasi va ona boʻynidagi qoʻli
    a('<path d="M104 306C84 340 78 400 96 440C108 462 204 466 222 440C236 400 226 330 196 296Z" class="bl"/>')
    a(chiziq('M112 392Q152 408 214 384', 3, 'bl2', op='.7'))
    a(yoy('M176 326C200 316 222 300 238 276', 42, 'var(--bl2)') + yoy('M176 324C200 314 221 298 237 275', 37.5, 'var(--bl)'))
    a(panja(246, 262, -44, .82))
    a(yoy('M224 263L249 290', 6, 'var(--bh)'))
    a(bola_boshi('translate(-1 -3) rotate(13 150 240)', ong_kokil=False))
    # ona qoʻllari: oʻng bilak bolaning ostidan, chap panja belida
    a(yoy('M346 344C380 420 346 452 286 450L196 446', 66, 'var(--ol2)') + yoy('M346 342C378 418 344 449 286 447L198 443', 61, 'url(#ok)'))
    a(panja(172, 444, 182, 1.62, 1) + yoy('M200 416V473', 6, 'var(--oh)'))
    a(panja(90, 366, 8, 1.3, ortdan=True))
    if gullar:
        a(gul(58, 440, 34, GUL, GUL2, MARKAZ, -8) + gul(356, 446, 30, GUL, GUL2, MARKAZ, 14) + gul(28, 330, 18, GUL, GUL2, MARKAZ, 20) + gul(384, 330, 16, GUL, GUL2, MARKAZ, -20))
    return ''.join(o)
