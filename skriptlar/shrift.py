#!/usr/bin/env python3
"""Oʻzbek ʻ (U+02BB) va ʼ (U+02BC) belgilari uchun kichik shrift fayllarini yaratadi.

Sabab: Nunito shriftida U+02BB belgisining eni 0,50em (atrofi boʻsh), natijada «oʻ» va «gʻ»
harflarida soʻz oʻrtasida ochiq joy koʻrinadi. Xuddi shu shakldagi ‘ (U+2018) belgisining eni
0,27em. Bu skript ‘ va ’ shakllarini U+02BB va U+02BC ga bogʻlab, faqat shu ikki belgidan iborat
shrift chiqaradi. Matnning oʻzi oʻzgarmaydi: ekranda ham, nusxa olinganda ham U+02BB / U+02BC qoladi.

Nunito: SIL Open Font License 1.1 (dizayn/shrift/OFL.txt). Oʻzgartirilgan nusxa boshqa nom bilan
(«Polapon Tutuq») va oʻsha litsenziya ostida tarqatiladi.

Ishga tushirish (ilova/ da `npm install` dan keyin):
    pip install fonttools brotli
    python3 skriptlar/shrift.py
"""

from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ILDIZ = Path(__file__).resolve().parent.parent
MANBA = ILDIZ / "ilova" / "node_modules" / "@fontsource" / "nunito"
CHIQISH = ILDIZ / "dizayn" / "shrift"
VAZNLAR = [600, 700, 800, 900]
NOM = "Polapon Tutuq"


def yarat(vazn: int) -> int:
    shrift = TTFont(MANBA / "files" / f"nunito-latin-{vazn}-normal.woff2")
    xarita = shrift.getBestCmap()
    chap, ong = xarita[0x2018], xarita[0x2019]

    sozlama = subset.Options()
    sozlama.layout_features = []
    sozlama.name_IDs = [1, 2, 4, 6]
    sozlama.notdef_outline = True
    kesuvchi = subset.Subsetter(sozlama)
    kesuvchi.populate(glyphs=[chap, ong])
    kesuvchi.subset(shrift)

    for jadval in shrift["cmap"].tables:
        jadval.cmap = {0x02BB: chap, 0x02BC: ong}

    for yozuv in shrift["name"].names:
        if yozuv.nameID in (1, 4):
            yozuv.string = NOM
        elif yozuv.nameID == 6:
            yozuv.string = NOM.replace(" ", "")

    CHIQISH.mkdir(parents=True, exist_ok=True)
    yol = CHIQISH / f"tutuq-{vazn}.woff2"
    shrift.flavor = "woff2"
    shrift.save(yol)
    return yol.stat().st_size


def main() -> None:
    for vazn in VAZNLAR:
        print(f"tutuq-{vazn}.woff2: {yarat(vazn)} bayt")
    (CHIQISH / "OFL.txt").write_text((MANBA / "LICENSE").read_text(encoding="utf-8"), encoding="utf-8")


if __name__ == "__main__":
    main()
