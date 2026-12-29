#!/usr/bin/env python3
"""Mutaxassislar uchun jadval: «Savol»dagi 22 metod hukmi (docs/tekshiruv/metod-hukmlari.xlsx).

Ishga tushirish (repozitoriy ildizidan): python3 skriptlar/metod_jadval.py
Matnlar bazadan va kontent/uz/metodlar.json dan olinadi, faqat «Alohida savol» shu yerda yoziladi.
Formulalar qiymati Excel ochilganda hisoblanadi.
Diqqat: qayta yasalganda fayl boʻsh holatda yoziladi. Toʻldirilgan nusxani boshqa nom bilan saqlang.
"""
import json
import math
import subprocess
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ILDIZ = Path(__file__).resolve().parent.parent
CHIQISH = ILDIZ / 'docs/tekshiruv/metod-hukmlari.xlsx'

# Ilova koʻradigan matnning oʻzi: yigʻuvchi (yigish.mjs) paketidan, lotin yozuvi bilan.
JS = """
import { savollarPaketi } from './skriptlar/yigish.mjs'
import { bazaniOqi } from './skriptlar/baza.mjs'
import { lotinChuqur } from './skriptlar/yozuv.mjs'
const p = savollarPaketi('uz'), b = bazaniOqi(), manba = {}
for (const m of p.metodlar) for (const id of m.m) manba[id] = lotinChuqur(b.manbalar.get(id))
console.log(JSON.stringify({ metodlar: p.metodlar, manba }))
"""

HUKM = {
    'tavsiya_etilmaydi': 'Tavsiya etilmaydi',
    'ehtiyotkorlik': 'Ehtiyotkorlik bilan',
    'tavsiya_etiladi': 'Tavsiya etiladi',
}

# Metod → (kim koʻrgani maʼqul, alohida savol). Tartib: avval xavfi koʻproq boʻlganlar.
SAVOL = {
    'mt_doman': ('Pediatr, psixolog', 'Rivojlanishida qiyinchilik bor bolaning onasi uchun ohang yetarlicha muloyimmi? Sinov Doman toʻplamining oʻzini emas, shunga oʻxshashini tekshirgan: hukm uchun shu yetarlimi?'),
    'mt_ibuka': ('Pediatr, psixolog', '«Kech emas» jumlasi rivojlanishi kechikayotgan bolaning onasini kutib turishga undamaydimi? Kitobning oʻzini oʻqimaganmiz, gʻoyasi qidiruv natijasidan olingan.'),
    'mt_zaitsev': ('Logoped, psixolog', 'Kubiklarni tekshirgan tadqiqot topilmadi, hukm oʻqishni erta boshlash haqidagi tadqiqotga tayanadi. «Tavsiya etilmaydi» toʻgʻrimi yoki «Ehtiyotkorlik bilan» boʻlsinmi?'),
    'mt_massaj': ('Pediatr', 'Shifokor tayinlagan massaj haqidagi jumla toʻgʻrimi? Uyda silash uchun yana qanday ehtiyot chorasi kerak?'),
    'mt_imo': ('Logoped, pediatr', 'Kar yoki yaxshi eshitmaydigan bola haqidagi izoh AAP sahifasi asosida yozildi. Izoh toʻgʻri va yetarlimi? Ota-onani shifokordan tashqari yana kimga yuborish kerak?'),
    'mt_waldorf': ('Pediatr, psixolog', 'Emlash haqidagi ogohlantirish shu yerda kerakmi va ohangi toʻgʻrimi?'),
    'mt_dagal_oyin': ('Psixolog, pediatr', 'Xavfsizlik qoidalari yetarlimi (qoʻlidan tortmaslik, koʻtarmaslik endi bor)? Bunday oʻyin qaysi bolaga toʻgʻri kelmaydi?'),
    'mt_erkin_oyin': ('Psixolog, pediatr', '3 yoshli bola uchun «aralashmasdan kuzating» maslahati xavfsizmi yoki quyi yosh kattaroq boʻlsinmi? Greyning maqolasidan faqat sarlavhasi koʻrilgan.'),
    'mt_voskobovich': ('Psixolog, pediatr', 'Karta 2 yoshdan boshlanadi, ehtiyot qatorida mayda detallar 3 yoshgacha xavfli deyilgan, ip va choʻp bilan faqat birga oʻynash qoʻshildi. Quyi yosh 3 boʻlsinmi? Oʻyin tavsifi qidiruv natijasidan olingan: toʻgʻrimi?'),
    'mt_barmoq': ('Logoped', 'Barmoq oʻyini nutqni oʻstirishini tekshirgan ishonchli tadqiqotni bilasizmi? Biz topmadik.'),
    'mt_nikitin': ('Psixolog', 'Yosh chegarasi manbalarda har xil: shu oraliq toʻgʻrimi? Oʻyin tavsifi qidiruv natijasidan olingan.'),
    'mt_manipulyativ': ('Psixolog', 'Yosh oraligʻi toʻgʻrimi? Asosiy tahlil (Carbonneau 2013) toʻliq oʻqilmagan, xulosasi qidiruv natijasidan olingan.'),
    'mt_musiqa': ('Psixolog', 'Quyi yosh 0 ga tushirildi: birga kuylash CDC boʻyicha tugʻilgandan foydali. Yuqori chegara (12 oy) bitta sinovga qarab olingan. Kattaroq bolaga ham shu maslahat toʻgʻri keladimi?'),
    'mt_montessori': ('Psixolog', 'Tadqiqotlar bogʻcha dasturi haqida, uydagi mashgʻulot haqida emas. «Ehtiyotkorlik bilan» toʻgʻrimi yoki juda qattiqmi? Suv, javon va mayda detallar haqida ehtiyot qatori qoʻshildi: yetarlimi?'),
    'mt_siegel': ('Psixolog', 'Kartada xavf aytilmagan, faqat kam sinalgani yozilgan. «Ehtiyotkorlik bilan» yorligʻi onani bekorga choʻchitmaydimi?'),
    'mt_faber': ('Psixolog', 'Kartada xavf aytilmagan, faqat kam sinalgani yozilgan. «Ehtiyotkorlik bilan» yorligʻi onani bekorga choʻchitmaydimi?'),
    'mt_faol_tinglash': ('Psixolog', 'Kartada xavf aytilmagan, faqat kam sinalgani yozilgan. «Ehtiyotkorlik bilan» yorligʻi onani bekorga choʻchitmaydimi?'),
    'mt_3t': ('Logoped', 'Dasturning oʻz sinovi kichik. «Tavsiya etiladi» uchun shu yetarlimi?'),
    'mt_ccd': ('Pediatr', '102 sinov tahlili faqat shu dastur haqida emas. «Tavsiya etiladi» uchun shu yetarlimi?'),
    'mt_kazdin': ('Psixolog', ''),
    'mt_yonaltirilgan_oyin': ('Psixolog', ''),
    'mt_oyinchoq_aap': ('Pediatr, logoped', ''),
}


def oqilgani(holat):
    """Bazadagi `holat` izohidan: manba qay darajada oʻqilgan."""
    for belgi, matn in [
        ('toʻliq oʻqildi', 'Toʻliq oʻqilgan'),
        ('PDF matni tekshirildi', 'Toʻliq oʻqilgan'),
        ('qidiruv parchasi', 'Oʻqilmagan: faqat qidiruv natijasidagi parcha'),
        ('faqat sarlavha', 'Oʻqilmagan: faqat sarlavha koʻrilgan'),
        ('annotatsiyasi oʻqildi', 'Annotatsiyasi oʻqilgan'),
        ('PubMed tekshirildi', 'PubMed yozuvi tekshirilgan'),
        ('DOI tekshirildi', 'Havolasi tekshirilgan, qancha oʻqilgani yozilmagan'),
    ]:
        if belgi in holat:
            return matn
    return 'Qancha oʻqilgani yozilmagan'


def yosh(oylar):
    if oylar < 1:
        return 'Yangi tugʻilgan'
    if oylar < 12:
        return f'{oylar} oy'
    y, o = divmod(oylar, 12)
    return f'{y} yosh {o} oy' if o else f'{y} yosh'


SHRIFT = 'Arial'
# Ranglar dizayn/tokens.json dan. Mutaxassis toʻldiradigan kataklar sariq: qolganidan darhol ajralsin.
TUN, SIYOH_OQ, SUT, QAYMOQ, SARIQ, KULRANG = '17131F', 'FFFFFF', 'F7F5FA', 'EEE4FE', 'FCEFC4', '635C70'
MATN, SARIQ_TOQ = '3A3346', 'F8C758'
chiziq = Side(style='thin', color='CFC8DB')
RAMKA = Border(left=chiziq, right=chiziq, top=chiziq, bottom=chiziq)


def f(**k):
    return Font(name=SHRIFT, size=k.pop('size', 10), **k)


def fon(rang):
    return PatternFill('solid', fgColor=rang)


def yoz(ws, joy, matn, shrift=None, rang=None, ramka=False, tik='top', yon='left'):
    c = ws[joy]
    c.value = matn
    c.font = shrift or f()
    c.alignment = Alignment(wrap_text=True, vertical=tik, horizontal=yon)
    if rang:
        c.fill = fon(rang)
    if ramka:
        c.border = RAMKA
    return c


def satrlar(matn, eni, belgi_eni=1.08):
    """Shu kenglikdagi katakda matn necha satr egallaydi (Arial 10, zaxira bilan)."""
    sigim = max(1, eni / belgi_eni)
    return sum(max(1, math.ceil(len(q) / sigim)) for q in str(matn or '').split('\n'))


SARLAVHA = f(size=13, bold=True, color=TUN)


class Boshlash:
    """Birinchi varaq: tanishtiruv, qadamlar, ism kataklari. savol_jadval.py ham ishlatadi."""

    def __init__(self, ws, nom, nima, qadamlar):
        self.ws, self.q = ws, 1
        ws.sheet_view.showGridLines = False
        for h, eni in zip('ABCDEF', [3, 26, 24, 24, 22, 50]):
            ws.column_dimensions[h].width = eni
        ws.page_setup.orientation, ws.page_setup.paperSize = 'landscape', 9
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        self.qator(nom, f(size=18, bold=True, color=TUN), 34)
        self.qator(f'Polaponim — 0–6 yoshli bolalar onalari uchun Telegram ilova. {nima} '
                   'Bu matnlarni sunʼiy intellekt yordamida tadqiqotlar asosida tayyorladik. Hali birorta mutaxassis tekshirmagan, ilovada esa «qoralama» deb turibdi.')
        self.q += 1
        self.qator('Sizdan nima kerak', SARLAVHA, 22)
        for n, s in enumerate(qadamlar, 1):
            self.qator(f'{n}. {s}')
        self.q += 1
        self.ism()

    def qator(self, matn, shrift=None, balandlik=None, rang=None):
        self.ws.merge_cells(f'B{self.q}:F{self.q}')
        yoz(self.ws, f'B{self.q}', matn, shrift or f(size=11), rang, tik='center')
        self.ws.row_dimensions[self.q].height = balandlik or 15 * satrlar(matn, 146, 1.12) + 5
        self.q += 1

    def ism(self):
        ws = self.ws
        for nom in ['Ism va familiya', 'Mutaxassislik', 'Sana']:
            q = self.q
            yoz(ws, f'B{q}', nom, f(size=11, bold=True), QAYMOQ, True, 'center')
            ws.merge_cells(f'C{q}:D{q}')
            yoz(ws, f'C{q}', None, f(size=11), SARIQ, True, 'center')
            ws[f'D{q}'].border = RAMKA
            if nom == 'Mutaxassislik':
                dv = DataValidation(type='list', formula1='"Pediatr,Bolalar psixologi,Logoped,Boshqa"', allow_blank=True, showErrorMessage=False)
                ws.add_data_validation(dv)
                dv.add(f'C{q}')
            if nom == 'Sana':
                ws[f'C{q}'].number_format = 'DD.MM.YYYY'
            ws.row_dimensions[q].height = 22
            self.q += 1
        self.q += 1


def main():
    r = subprocess.run(['node', '--input-type=module', '-e', JS], cwd=ILDIZ, capture_output=True, text=True, check=True)
    d = json.loads(r.stdout.replace('\u2060', ''))
    metod = {m['id']: m for m in d['metodlar']}
    if set(metod) != set(SAVOL):
        raise SystemExit(f'SAVOL bazaga mos emas: {set(metod) ^ set(SAVOL)}')
    tartib = sorted(SAVOL, key=lambda i: list(HUKM).index(metod[i]['hukm']))
    birinchi, oxirgi = 4, 3 + len(tartib)

    wb = Workbook()
    yq, ws, mb = wb.active, wb.create_sheet('Tekshiruv'), wb.create_sheet('Manbalar')
    yq.title = 'Boshlash'

    # ---------- Tekshiruv ----------
    ustunlar = [
        ('№', 5), ('Metod', 22), ('Kim koʻrgani maʼqul', 13), ('Hozirgi hukm', 15), ('Yosh', 14),
        ('Metodning gʻoyasi', 28), ('Ona koʻradigan javob', 30), ('«Nima qilay?» maslahatlari', 38),
        ('Ehtiyot qatori', 28), ('Nima maʼlum', 48), ('Dalil', 8), ('Manbalar', 40), ('Sizga alohida savol', 38),
        ('Hukm toʻgʻrimi?', 15), ('Notoʻgʻri boʻlsa, qaysi hukm?', 19), ('Javob matni toʻgʻrimi?', 16),
        ('Izoh, tuzatilgan matn yoki manba', 46),
    ]
    TOLDIR = 14  # birinchi toʻldiriladigan ustun (N)
    for n, (nom, eni) in enumerate(ustunlar, 1):
        h = get_column_letter(n)
        ws.column_dimensions[h].width = eni
        sariq = n >= TOLDIR
        yoz(ws, f'{h}3', nom, f(bold=True, color=TUN if sariq else SIYOH_OQ), SARIQ_TOQ if sariq else TUN, True, 'center')
    ws.row_dimensions[3].height = 34
    ws.merge_cells('A1:E1')
    yoz(ws, 'A1', 'Metod hukmlari tekshiruvi', f(size=16, bold=True, color=TUN), tik='center')
    ws.row_dimensions[1].height = 28
    for a, b, matn, rang in [('A2', 'E2', 'Metod', QAYMOQ), ('F2', 'I2', 'Ilovada hozir shunday chiqadi', QAYMOQ), ('J2', 'M2', 'Hukm nimaga tayanadi', QAYMOQ), ('N2', 'Q2', 'Siz toʻldirasiz', SARIQ)]:
        ws.merge_cells(f'{a}:{b}')
        yoz(ws, a, matn, f(bold=True, color=TUN), rang, tik='center')
    ws.row_dimensions[2].height = 20

    for n, i in enumerate(tartib, 1):
        m, q = metod[i], birinchi + n - 1
        kim, savol = SAVOL[i]
        oraliq = f"{yosh(m['yosh'][0])} – {yosh(m['yosh'][1])}"
        if m['hukm'] == 'tavsiya_etilmaydi':
            oraliq += '\n(ilovada koʻrsatilmaydi)'
        qiymat = [
            n, m['nomi'] if m['nomi'] == m['yorliq'] else f"{m['yorliq']}\n{m['nomi']}", kim, HUKM[m['hukm']], oraliq, m['goya'], m['javob'],
            '\n'.join(f'• {x}' for x in m['qadamlar']), m.get('ehtiyot') or '—', m['dalil_izoh'], m['dalil'],
            '\n'.join(f"{s}: {d['manba'][s]['nomi']}" for s in m['m']), savol or '—', None, None, None, None,
        ]
        for k, v in enumerate(qiymat, 1):
            sariq = k >= TOLDIR
            qalin = k in (2, 4, 7)
            yoz(ws, f'{get_column_letter(k)}{q}', v, f(bold=qalin, color=TUN if qalin else MATN), SARIQ if sariq else None, True, yon='center' if k in (1, 11) else 'left')
        ws.row_dimensions[q].height = max(60, 12.75 * max(satrlar(v, ustunlar[k][1], 1.12 if k in (1, 6) else 1.03) for k, v in enumerate(qiymat)) + 4)

    ws.freeze_panes = 'C4'
    ws.auto_filter.ref = f'A3:Q{oxirgi}'
    for ustun, royxat in [('N', 'Ha,Yoʻq,Sohamga kirmaydi'), ('O', ','.join([*HUKM.values(), 'Ilovadan olinsin'])), ('P', 'Ha,Tuzatish kerak,Sohamga kirmaydi')]:
        dv = DataValidation(type='list', formula1=f'"{royxat}"', allow_blank=True, showErrorMessage=True, errorTitle='Roʻyxatdan tanlang', error='Izohni oxirgi ustunga yozing.')
        ws.add_data_validation(dv)
        dv.add(f'{ustun}{birinchi}:{ustun}{oxirgi}')
    # «Yoʻq» deyilib, yangi hukm tanlanmasa yoki «Tuzatish kerak» deyilib, izoh boʻlmasa, katak ajralib turadi.
    ogoh = PatternFill('solid', bgColor='FF9A8B')
    ws.conditional_formatting.add(f'O{birinchi}:O{oxirgi}', FormulaRule(formula=[f'AND($N{birinchi}="Yoʻq",$O{birinchi}="")'], fill=ogoh))
    ws.conditional_formatting.add(f'Q{birinchi}:Q{oxirgi}', FormulaRule(formula=[f'AND($P{birinchi}="Tuzatish kerak",$Q{birinchi}="")'], fill=ogoh))
    ws.merge_cells('N1:Q1')
    yoz(ws, 'N1', f'="Javob berildi: "&COUNTA(N{birinchi}:N{oxirgi})&" / "&COUNTA(B{birinchi}:B{oxirgi})', f(bold=True, color=TUN), tik='center')
    ws.page_setup.orientation, ws.page_setup.paperSize = 'landscape', 8  # A3
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = '2:3'
    ws.sheet_view.zoomScale = 90

    # ---------- Manbalar ----------
    for n, (nom, eni) in enumerate([('Belgi', 8), ('Manba', 48), ('Nima aniqlangan', 60), ('Qay darajada oʻqilgan', 30), ('Qaysi metodlarda', 30), ('Havola', 62)], 1):
        h = get_column_letter(n)
        mb.column_dimensions[h].width = eni
        yoz(mb, f'{h}1', nom, f(bold=True, color=SIYOH_OQ), TUN, True, 'center')
    idlar = sorted(d['manba'], key=lambda s: int(s[1:]))
    for q, s in enumerate(idlar, 2):
        x = d['manba'][s]
        oq = oqilgani(x.get('holat') or '')
        qayerda = ', '.join(metod[i]['yorliq'] for i in tartib if s in metod[i]['m'])
        for h, v in zip('ABCDEF', [s, x['nomi'], x['nima'], oq, qayerda, x.get('url')]):
            yoz(mb, f'{h}{q}', v, f(bold=h == 'A', color=MATN), QAYMOQ if h == 'D' and oq.startswith('Oʻqilmagan') else None, True)
        if x.get('url'):
            mb[f'F{q}'].hyperlink = x['url']
            mb[f'F{q}'].font = f(color='6F38C4', underline='single')
        mb.row_dimensions[q].height = 12.75 * max(satrlar(x['nomi'], 48), satrlar(x['nima'], 60), satrlar(oq, 30), satrlar(qayerda, 30), satrlar(x.get('url'), 62)) + 4
    mb.freeze_panes = 'B2'
    mb.auto_filter.ref = f'A1:F{len(idlar) + 1}'
    mb.page_setup.orientation, mb.page_setup.paperSize = 'landscape', 9
    mb.page_setup.fitToWidth, mb.page_setup.fitToHeight = 1, 0
    mb.sheet_properties.pageSetUpPr.fitToPage = True
    mb.print_title_rows = '1:1'

    # ---------- Boshlash ----------
    v = Boshlash(yq, 'Polaponim: mashhur metodlar hukmini tekshirish',
                 'Ona «Savol» boʻlimida metod nomini yozsa, unga hukm, bitta jumla va maslahat chiqadi.', [
        'Pastdagi sariq kataklarga ismingiz, mutaxassisligingiz va sanani yozing.',
        '«Tekshiruv» varagʻini oching. Faqat sariq ustunlarni toʻldiring (N–Q), boshqa kataklarni oʻzgartirmang.',
        'Vaqtingiz kam boʻlsa, birinchi 7 qatordan boshlang: ular eng nozik joylar. Sohangizga kirmasa, «Sohamga kirmaydi» ni tanlang.',
        'Jumlani tuzatsangiz, toʻgʻri matnni oxirgi ustunga yozing. Manba bilsangiz, havolasini ham qoʻshing.',
        'Faylni saqlab, sizga yuborgan odamga qaytaring.',
    ])
    qator = v.qator
    qator('Hukmlar', SARLAVHA, 22)
    izoh = {
        'tavsiya_etilmaydi': 'Vaʼdasi tasdiqlanmagan. Kartada oʻrniga nima qilish yozilgan.',
        'ehtiyotkorlik': 'Foydali tomoni bor, lekin kam sinalgan, vaʼdasi oshirilgan yoki xavfsizlik sharti bor.',
        'tavsiya_etiladi': 'Rasmiy tavsiya yoki tadqiqotlarga mos.',
    }
    for k, nom in HUKM.items():
        yoz(yq, f'B{v.q}', nom, f(size=11, bold=True), QAYMOQ, True, 'center')
        yoz(yq, f'C{v.q}', f'=COUNTIF(Tekshiruv!D{birinchi}:D{oxirgi},B{v.q})', f(size=11), None, True, 'center')
        yq[f'C{v.q}'].number_format = '0" ta metod"'
        yq.merge_cells(f'D{v.q}:F{v.q}')
        yoz(yq, f'D{v.q}', izoh[k], f(size=11), None, True, 'center')
        for h in 'EF':
            yq[f'{h}{v.q}'].border = RAMKA
        yq.row_dimensions[v.q].height = 22
        v.q += 1
    v.q += 1
    qator('«Dalil» ustuni', SARLAVHA, 22)
    qator('A — rasmiy tavsiya yoki tadqiqotlar tahlili; B — alohida tadqiqot yoki aralash natijalar; C — kitob yoki ekspert fikri. '
          'Harf metod yaxshiligini emas, xulosa tayangan dalil kuchini bildiradi: Domandagi «A» uning vaʼdasini rad etgan dalil kuchli degani.')
    qator('«Manbalar» varagʻida har manba qay darajada oʻqilgani ochiq yozilgan. Baʼzilarining faqat annotatsiyasi yoki qidiruv natijasi koʻrilgan.')
    v.q += 1
    qator('Namuna (toʻldirish koʻrinishi, haqiqiy fikr emas)', SARLAVHA, 22)
    for h, nom in zip('BCDEF', ['Metod', *[u[0] for u in ustunlar[TOLDIR - 1:]]]):
        yoz(yq, f'{h}{v.q}', nom, f(bold=True, color=TUN), SARIQ_TOQ if h != 'B' else QAYMOQ, True, 'center')
    yq.row_dimensions[v.q].height = 32
    v.q += 1
    for h, x in zip('BCDEF', ['Namuna metodi', 'Yoʻq', 'Ehtiyotkorlik bilan', 'Tuzatish kerak', '«Tuzatilgan jumla shu yerga yoziladi.» Sababi: … Manba: havola']):
        yoz(yq, f'{h}{v.q}', x, f(italic=True, color=KULRANG), SUT, True, 'center')
    yq.row_dimensions[v.q].height = 32

    wb.properties.creator, wb.properties.title = 'Polaponim', 'Metod hukmlari tekshiruvi'
    wb.calculation.fullCalcOnLoad = True
    CHIQISH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(CHIQISH)
    print(f'{CHIQISH.relative_to(ILDIZ)}: {len(tartib)} metod, {len(idlar)} manba')


if __name__ == '__main__':
    main()
