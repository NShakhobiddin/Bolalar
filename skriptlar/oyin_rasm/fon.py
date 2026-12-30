"""Orqa fon: xona yoki hovli. Faqat oq va yarim shaffof shakllar: yorugʻ kartada ham, tungi rejimda ham bir xil ishlaydi.
Past kontrast: harakatni toʻsmaydi, lekin qahramon havoda osilib turmaydi.
class="fon": bosh ekran fonni yashiradi va odamlarni yaqinlashtiradi (skriptlar/qirqim.mjs, HarakatliRasm.tsx)."""

import re

_DERAZA = (
            '<g opacity=".95"><rect x="212" y="48" width="74" height="84" rx="12" fill="#fff" opacity=".9"/><rect x="218" y="54" width="62" height="72" rx="8" fill="#CFE0FA" opacity=".75"/>'
            '<circle cx="264" cy="72" r="8" fill="#F8C758" opacity=".7"/><path d="M218 112Q232 96 246 108Q262 94 280 108V118Q280 126 272 126H226Q218 126 218 118Z" fill="#8CCBB2" opacity=".6"/>'
            '<path d="M249 54V126M218 90H280" stroke="#fff" stroke-width="4"/><path d="M206 134H292" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>'
)


def uy(deraza=True):
    d = _DERAZA if deraza else ''
    return ('<g class="fon"><path d="M0 262V118C0 56 44 18 106 16H224C286 18 330 56 330 118V262Z" fill="#fff" style="opacity:var(--fo)"/>'
            '<path d="M0 244H330V264C330 274 324 280 314 280H16C6 280 0 274 0 264Z" fill="#B79BE6" opacity=".22"/>'
            + d + '</g>')


def hovli():
    return ('<g class="fon"><path d="M0 262V118C0 56 44 18 106 16H224C286 18 330 56 330 118V262Z" fill="#DDEBFB" style="opacity:var(--fo)"/>'
            '<path d="M0 216Q64 176 130 206Q196 168 254 200Q296 184 330 206V256H0Z" fill="#8CCBB2" opacity=".3"/>'
            '<path d="M0 246Q90 224 170 238Q250 226 330 244V264C330 274 324 280 314 280H16C6 280 0 274 0 264Z" fill="#8CCBB2" opacity=".5"/>'
            '<g fill="#fff" opacity=".9"><path d="M84 74h44a10 10 0 0 0 0-20 16 16 0 0 0-30-5 12 12 0 0 0-14 25z"/><path d="M186 96h34a8 8 0 0 0 0-16 13 13 0 0 0-24-4 9 9 0 0 0-10 20z" opacity=".75"/></g></g>')


def tepa():
    return '<circle class="fon" cx="165" cy="145" r="150" fill="#fff" style="opacity:var(--fo)"/>'


def fon_tanla(ich):
    """Quyosh tepada tursa hovli; yaqindan (tepadan) koʻrinishda doira; oʻz derazasi bor sahnada derazasiz xona;
    'yoq' — fonsiz (bosh rasm: fonni ekran beradi); qolganida xona."""
    from . import asos
    tur = asos.FON_TURI
    if tur in (None, 'uy') and re.search(r'<circle cx="30\d" cy="[34]\d" r="1[3-6]" fill="#F8C758"', ich):
        tur = 'hovli'
    return {'yoq': str, 'hovli': hovli, 'derazasiz': lambda: uy(False), 'tepa': tepa}.get(tur, uy)()
