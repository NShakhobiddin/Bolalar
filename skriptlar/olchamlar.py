"""JSST oʻsish jadvallaridan `bilim-bazasi/kartalar/kutubxona/olchamlar.json` dagi raqamlarni yigʻadi.

Ishlatish (jadvallar repozitoriyda saqlanmaydi, JSST saytidan yuklanadi):

    python3 -m skriptlar.olchamlar --yukla PAPKA   # xlsx fayllarni PAPKA ga yuklaydi
    python3 -m skriptlar.olchamlar PAPKA           # yigʻadi, tekshiradi, bazaga yozadi
    python3 -m skriptlar.olchamlar PAPKA --tekshir # faqat solishtiradi, yozmaydi

Oraliq: −2 SD dan +2 SD gacha, oʻrtada mediana. Raqamlar qoʻlda kiritilmaydi va oʻzgartirilmaydi:
JSST jadvalidagi ustunlar olinadi (5 yoshgacha JSST ning oʻzi 1 xonagacha yaxlitlagan, 5 yoshdan
keyin 3 xonali jadval shu yerda 1 xonagacha yaxlitlanadi). Har qator L, M, S dan qayta hisoblab
tekshiriladi; farq yaxlitlash xatosidan katta boʻlsa, skript toʻxtaydi.

Matnlar (`izohlar`) va `holat` shu fayldan emas, bazadagi JSON ning oʻzidan saqlanib qoladi.
"""

import argparse
import json
import re
import sys
import urllib.request
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
CHIQISH = ILDIZ / 'bilim-bazasi/kartalar/kutubxona/olchamlar.json'

STANDART = 'https://www.who.int/tools/child-growth-standards/standards'
MALUMOTNOMA = 'https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators'
SAHIFALAR = [
    f'{STANDART}/weight-for-age',
    f'{STANDART}/length-height-for-age',
    f'{STANDART}/head-circumference-for-age',
    f'{MALUMOTNOMA}/weight-for-age-5to10-years',
    f'{MALUMOTNOMA}/height-for-age',
]

JINSLAR = {'qiz': 'girls', 'ogil': 'boys'}
# Jadval 107 oygacha: ilovada oʻsib 6 yoshdan oshgan bolalar uchun ham kerak.
# Yangi bola chegarasi alohida, 71 oy (ilova/src/yosh.ts: ENG_KATTA_OY).
ENG_KATTA_OY = 107
# Bosh aylanasi 2 yoshgacha kuzatiladi (manbalar.json: S163, S164); JSST jadvali 5 yoshgacha bor.
BOSH_OXIRGI_OY = 24
HAFTALAR = range(0, 14)

# (oʻlcham, davr) → (fayl nomi naqshi, olinadigan oraliq)
JADVALLAR = {
    ('vazn', 'hafta'): [('wfa_{j}_0-to-13-weeks_zscores', HAFTALAR)],
    ('boy', 'hafta'): [('lhfa_{j}_0-to-13-weeks_zscores', HAFTALAR)],
    ('bosh', 'hafta'): [('hcfa-{j}-0-13-zscores', HAFTALAR)],
    ('vazn', 'oy'): [
        ('wfa_{j}_0-to-5-years_zscores', range(0, 61)),
        ('wfa510-{j}-z', range(61, ENG_KATTA_OY + 1)),
    ],
    # 2 yoshgacha yotqizib, 2 yoshdan tik oʻlchangan boʻy: 24-oy ikkinchi jadvaldan.
    ('boy', 'oy'): [
        ('lhfa_{j}_0-to-2-years_zscores', range(0, 24)),
        ('lhfa_{j}_2-to-5-years_zscores', range(24, 61)),
        ('hfa-{j}-z-who-2007-exp', range(61, ENG_KATTA_OY + 1)),
    ],
    ('bosh', 'oy'): [('hcfa-{j}-0-5-zscores', range(0, BOSH_OXIRGI_OY + 1))],
}


def fayl_nomi(url):
    """JSST vazn (5–10 yosh) fayllarini ham «hfa-…» deb atagan: adashmaslik uchun qayta nomlanadi."""
    nom = url.split('?')[0].rsplit('/', 1)[-1]
    if 'weight-for-age-(5-10-years)' in url:
        jins = 'girls' if 'girls' in nom else 'boys'
        return f'wfa510-{jins}-{"z" if "-z-" in nom else "p"}.xlsx'
    return nom


def yukla(papka):
    papka.mkdir(parents=True, exist_ok=True)

    def ol(url):
        sorov = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(sorov, timeout=60) as javob:
            return javob.read()

    for sahifa in SAHIFALAR:
        for url in sorted(set(re.findall(r'https?://[^" ]+\.xlsx[^" ]*', ol(sahifa).decode('utf-8', 'ignore')))):
            fayl = papka / fayl_nomi(url)
            fayl.write_bytes(ol(url))
            print(fayl.name)


def jadval(papka, nom):
    import openpyxl

    qatorlar = list(openpyxl.load_workbook(papka / f'{nom}.xlsx', data_only=True).worksheets[0].iter_rows(values_only=True))
    ustun = {str(n).strip(): i for i, n in enumerate(qatorlar[0]) if n is not None}
    return {
        int(q[0]): {k: q[ustun[k]] for k in ('L', 'M', 'S', 'SD2neg', 'SD0', 'SD2')}
        for q in qatorlar[1:]
        if q[0] is not None
    }


def bir_xona(x):
    return float(Decimal(str(x)).quantize(Decimal('0.1'), ROUND_HALF_UP))


def lms(q, z):
    """JSST formulasi: |z| ≤ 3 da M·(1 + L·S·z)^(1/L)."""
    return q['M'] * (1 + q['L'] * q['S'] * z) ** (1 / q['L'])


def yig(papka):
    natija = {'hafta': {}, 'oy': {}}
    eng_katta_farq = 0
    for (olcham, davr), qismlar in JADVALLAR.items():
        for jins, inglizcha in JINSLAR.items():
            royxat = []
            for naqsh, oraliq in qismlar:
                j = jadval(papka, naqsh.format(j=inglizcha))
                for n in oraliq:
                    q = j[n]
                    uchlik = [bir_xona(q['SD2neg']), bir_xona(q['SD0']), bir_xona(q['SD2'])]
                    for z, jadvaldagi in zip((-2, 0, 2), uchlik):
                        farq = abs(lms(q, z) - jadvaldagi)
                        eng_katta_farq = max(eng_katta_farq, farq)
                        if farq > 0.0515:
                            sys.exit(f'{olcham}/{davr}/{jins}/{n}: jadvalda {jadvaldagi}, L-M-S dan {lms(q, z):.3f}')
                    royxat.append(uchlik)
            natija[davr].setdefault(jins, {})[olcham] = royxat
    print(f'L-M-S bilan solishtirildi, eng katta farq {eng_katta_farq:.4f} (yaxlitlash chegarasi 0,05)')
    return natija


def matn(baza):
    """Uchlik bitta qatorda turadi: diffda bitta oy bitta qator."""
    s = json.dumps(baza, ensure_ascii=False, indent=1)
    return re.sub(r'\[\s+(-?[\d.]+),\s+(-?[\d.]+),\s+(-?[\d.]+)\s+\]', r'[\1, \2, \3]', s) + '\n'


def asosiy():
    a = argparse.ArgumentParser()
    a.add_argument('papka', type=Path)
    a.add_argument('--yukla', action='store_true')
    a.add_argument('--tekshir', action='store_true')
    p = a.parse_args()
    if p.yukla:
        return yukla(p.papka)
    yangi = yig(p.papka)
    baza = json.loads(CHIQISH.read_text()) if CHIQISH.exists() else {}
    if p.tekshir:
        sys.exit(0 if all(baza.get(k) == yangi[k] for k in yangi) else 'olchamlar.json JSST jadvallaridan farq qiladi')
    baza.update(yangi)
    CHIQISH.write_text(matn(baza))
    print('Yozildi:', CHIQISH.relative_to(ILDIZ))


if __name__ == '__main__':
    asosiy()
