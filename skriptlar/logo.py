"""Polaponim logosi: belgi (dizayn/logo/polaponim-belgi.svg) va Nunito 900 harflaridan
yozuvli logo fayllarini yasaydi. Harflar konturga aylantiriladi, shrift kerak boʻlmaydi.
Belgi fayli manba hisoblanadi: skript uni oʻzgartirmaydi.

    pip install fonttools brotli
    python3 skriptlar/logo.py
"""
from pathlib import Path
import re

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ILDIZ = Path(__file__).resolve().parent.parent
LOGO = ILDIZ / "dizayn" / "logo"
SHRIFT = ILDIZ / "ilova" / "node_modules" / "@fontsource" / "nunito" / "files" / "nunito-latin-900-normal.woff2"

SIYOH = "#141B34"
QUYOSH = "#FFC21A"
QUYOSH_OCH = "#FFF0BF"
OLCHAM = 100.0  # harf oʻlchami (1 em)
ZICHLIK = -1.0  # harflar orasi

font = TTFont(SHRIFT)
glyphlar = font.getGlyphSet()
cmap = font.getBestCmap()
M = OLCHAM / font["head"].unitsPerEm
X_BALANDLIK = font["OS/2"].sxHeight * M
BOSH_BALANDLIK = font["OS/2"].sCapHeight * M

belgi_ichi = re.search(r"<svg[^>]*>(.*)</svg>", (LOGO / "polaponim-belgi.svg").read_text(encoding="utf-8"), re.S).group(1)
# Belgining chegarasi (200 lik maydonda): tana doirasi va poʻchoq.
BELGI = {"chap": 31.5, "ong": 168.5, "tepa": 17.0, "past": 182.5}


def konturlar(nom):
    """Glif konturlarini alohida-alohida qaytaradi (i harfining nuqtasini ajratish uchun)."""
    yozuv = RecordingPen()
    glyphlar[nom].draw(yozuv)
    hammasi, joriy = [], []
    for amal in yozuv.value:
        joriy.append(amal)
        if amal[0] in ("closePath", "endPath"):
            hammasi.append(joriy)
            joriy = []
    return hammasi


def chegara(kontur):
    qalam = BoundsPen(glyphlar)
    for nomi, nuqtalar in kontur:
        getattr(qalam, nomi)(*nuqtalar)
    return qalam.bounds


def yol(kontur_royxati, x, taglik):
    """Konturlarni SVG yoʻliga aylantiradi: (x, taglik) — harfning chap pastki nuqtasi."""
    svg = SVGPathPen(glyphlar, lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    qalam = TransformPen(svg, (M, 0, 0, -M, x, taglik))
    for kontur in kontur_royxati:
        for nomi, nuqtalar in kontur:
            getattr(qalam, nomi)(*nuqtalar)
    return svg.getCommands()


def yozuv(matn, x, taglik, sariq_nuqta=False):
    """Matnni teradi. Qaytaradi: (svg bolaklari, oxirgi x)."""
    harflar, qoshimcha = [], []
    for belgi in matn:
        nom = cmap[ord(belgi)]
        k = konturlar(nom)
        if belgi == "i" and sariq_nuqta:
            nuqta = max(k, key=lambda q: chegara(q)[1])
            k = [q for q in k if q is not nuqta]
            x0, y0, x1, y1 = chegara(nuqta)
            r = (x1 - x0) / 2 * M * 1.22
            qoshimcha.append(
                f'<circle cx="{x + (x0 + x1) / 2 * M:.2f}" cy="{taglik - (y0 + y1) / 2 * M - 1.2:.2f}" r="{r:.2f}" '
                f'fill="{QUYOSH}" stroke="{SIYOH}" stroke-width="2.4"/>'
            )
        harflar.append(yol(k, x, taglik))
        x += glyphlar[nom].width * M + ZICHLIK
    bolak = f'<path class="yozuv" fill="{SIYOH}" d="{"".join(harflar)}"/>' + "".join(qoshimcha)
    return bolak, x - ZICHLIK


def belgi(x, y, masshtab):
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({masshtab:.4f})">{belgi_ichi}</g>'


def svg(nomi, eni, boyi, ichi):
    matn = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {eni:.1f} {boyi:.1f}">{ichi}</svg>\n'
    (LOGO / nomi).write_text(matn, encoding="utf-8")
    print(nomi, f"{eni:.0f}x{boyi:.0f}")


CHET = 6.0
TAGLIK = CHET + 84.0  # l harfining tepasi va poʻchoq sigʻadi
BOYI = TAGLIK + 26.0 + CHET  # p harfining dumi
MATN = "polaponim"  # kichik harf, i ning nuqtasi sariq (egasi tanlagan, 2026-12-10)
TUN_HARF = "#F4EFE7"

# Yotiq logo: belgi + yozuv
m = 104.0 / (BELGI["past"] - BELGI["tepa"])
belgi_eni = (BELGI["ong"] - BELGI["chap"]) * m
b = belgi(CHET - BELGI["chap"] * m, TAGLIK + 14.0 - BELGI["past"] * m, m)
y, oxiri = yozuv(MATN, CHET + belgi_eni + 16.0, TAGLIK, True)
svg("polaponim-logo.svg", oxiri + CHET, BOYI, b + y)
svg("polaponim-logo-tun.svg", oxiri + CHET, BOYI, b + y.replace(f'fill="{SIYOH}" d=', f'fill="{TUN_HARF}" d='))

# Faqat yozuv
y, oxiri = yozuv(MATN, CHET, TAGLIK, True)
svg("polaponim-yozuv.svg", oxiri + CHET, BOYI, y)
yozuv_eni = oxiri + CHET

# Tik logo: belgi yozuv ustida
m = 150.0 / (BELGI["past"] - BELGI["tepa"])
belgi_eni = (BELGI["ong"] - BELGI["chap"]) * m
b = belgi(yozuv_eni / 2 - (BELGI["chap"] + BELGI["ong"]) / 2 * m, CHET - BELGI["tepa"] * m, m)
y, _ = yozuv(MATN, CHET, CHET + 150.0 + 6.0 + 84.0, True)
svg("polaponim-logo-tik.svg", yozuv_eni, CHET + 150.0 + 6.0 + 84.0 + 26.0 + CHET, b + y)

# Telegram avatari (640x640; Telegram doira qilib kesadi)
svg("polaponim-avatar.svg", 640, 640, f'<rect width="640" height="640" fill="{QUYOSH_OCH}"/>' + belgi(320 - 100 * 2.7, 320 - 100 * 2.7, 2.7))
