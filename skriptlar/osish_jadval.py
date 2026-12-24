#!/usr/bin/env python3
"""Mutaxassislar uchun jadval: «Oʻsish» savollari va natija qoidasi (docs/tekshiruv/osish-savollari.xlsx).

Ishga tushirish (repozitoriy ildizidan): python3 skriptlar/osish_jadval.py
Matnlar ilova paketidan, manbadagi asl matn bazadan olinadi. Shu yerda faqat mutaxassisga savollar yoziladi.
Qoida: ilova/src/osish-qoida.ts, uni ilova/sinov/qoidalar.test.mjs tekshiradi.
Diqqat: qayta yasalganda fayl boʻsh holatda yoziladi. Toʻldirilgan nusxani boshqa nom bilan saqlang.
"""
import json
import re
import subprocess

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from metod_jadval import (ILDIZ, KULRANG, MATN, QAYMOQ, RAMKA, SARIQ, SARIQ_TOQ, SARLAVHA, SIYOH_OQ, SUT, TUN,
                          Boshlash, f, oqilgani, satrlar, yoz)
from savol_jadval import RANG, RANG_FON

CHIQISH = ILDIZ / 'docs/tekshiruv/osish-savollari.xlsx'
SOHA = {'tana': 'Tana', 'aql': 'Aql', 'qalb': 'Qalb', 'jamiyat': 'Jamiyat'}

JS = """
import { json, bazaniOqi, KONTENT } from './skriptlar/baza.mjs'
import { yoshPaketi } from './skriptlar/yigish.mjs'
import { lotinChuqur } from './skriptlar/yozuv.mjs'
const b = bazaniOqi(), matn = json(`${KONTENT}/uz/interfeys.json`)
const yoshlar = json(`${KONTENT}/yoshlar.json`), bosqich = json(`${KONTENT}/uz/bosqichlar.json`).yozuvlar
const nuqta = []
for (const y of yoshlar.filter((y) => y.oy <= 60)) {
  const p = yoshPaketi('uz', y.oy), xom = json(`${KONTENT}/uz/konikmalar/${y.oy}oy.json`).kartalar
  for (const soha of ['tana', 'aql', 'qalb', 'jamiyat']) {
    const karta = b.karta.get(`${y.oy}oy_${soha}`), k = p.sohalar[soha]
    k.konikmalar.forEach((x, i) => {
      const asl = karta.normal_holat[Number(xom[karta.id][i].manba_maydon.match(/normal_holat\\[(\\d+)\\]$/)[1])]
      Object.assign(x, { asl: asl.asl_matn, bazaSoha: asl.soha, url: karta.manbalar.find((m) => m.id === x.m[0]).url })
    })
    const s = karta.svetofor
    k.qoidaManba = { yashil: s.yashil.manba, sariq: s.sariq.manba, qizil: s.qizil.manba }
  }
  nuqta.push({ oy: y.oy, nom: y.nom.uz, bosqich: bosqich[y.oy]?.nomi, sohalar: p.sohalar })
}
const manba = Object.fromEntries([...b.manbalar].map(([id, m]) => [id, lotinChuqur(m)]))
console.log(JSON.stringify({ nuqta, manba, matn }))
"""

# Bazada yoʻq, faqat savollarda ishlatilgan sahifa.
MANBA2 = {
    'CDC-1': ('CDC: Milestone Tracker ilovasi haqida', 'CDC ilovasi muddatidan oldin tugʻilgan bolaning yoshini tuzatib hisoblaydi', 'https://www.cdc.gov/act-early/milestones-app/index.html'),
}
OQILDI = {
    'S02': 'Annotatsiyasi oʻqilgan (PubMed, 2026-12-24)',
    'S25': 'Roʻyxati toʻliq qayta oʻqilgan (2026-12-24)',
    'S28': 'Savolga oid qismi qayta oʻqilgan (2026-12-24)',
    'S31': 'Savolga oid qismi qayta oʻqilgan (2026-12-24)',
}

# (yosh, soha, tartib) → alohida savol. Tartib: manbadan torayganlar, eshitish, xavfsizlik, sharoit va til.
ALOHIDA = {
    (18, 'aql', 0): 'Manbada «uch va undan koʻp soʻz aytishga urinadi», savolda «uchta soʻz aytadi»: qattiqroq. «Uchta soʻz aytishga urinadi» deb oʻzgartiraylikmi? Chala aytilgan soʻz va «av-av» kabi tovush ham sanaladimi?',
    (24, 'tana', 2): 'Manbada «yordam bilan yoki yordamsiz», savolda bu yoʻq. Ona bolasi ushlab chiqsa, «Hali yoʻq» deyishi mumkin. «Zinaga yurib chiqadi, ushlab tursangiz ham» boʻlsinmi?',
    (24, 'aql', 4): 'Manbada: bir qoʻlida ushlab, ikkinchisi bilan ish qilish, idish qopqogʻi esa misol. Savol faqat misolni soʻraydi. «Bir qoʻlida ushlab, ikkinchisi bilan ish qiladi» boʻlsinmi?',
    (60, 'jamiyat', 0): 'Manbada «qoidaga amal qiladi yoki navbat kutadi»: biri yetarli. Savolda faqat qoida. «Oʻyinda qoidaga amal qiladi yoki navbat kutadi» boʻlsinmi?',
    (48, 'tana', 1): 'Manbada «ovqat suzadi yoki suv quyadi»: biri yetarli. Savolda vergul turibdi, ona ikkalasi ham kerak deb oʻylashi mumkin. «Yoki» deb yozaylikmi?',
    (0, 'aql', 4): 'Shu narsa ikki marta soʻraladi: bu yerda «Hali yoʻq» sariq va «keyingi koʻrikda», qizil belgilar orasidagi «Baland tovushga umuman javob bermaydi» esa qizil. Bittasi qolsinmi, qaysi rang bilan?',
    (2, 'aql', 1): '«Hali yoʻq» deyilsa, sariq chiqadi, eshitish tekshiruvi aytilmaydi. Shu javobning oʻzi eshitishni tekshirtirish uchun yetarlimi?',
    (4, 'aql', 2): '«Hali yoʻq» deyilsa, sariq chiqadi, eshitish tekshiruvi aytilmaydi. Shu javobning oʻzi eshitishni tekshirtirish uchun yetarlimi?',
    (9, 'jamiyat', 0): '«Oʻsish»da 9 oyda «kutib turmang», «Savol»da esa «12 oyda ham ismiga qaramasa — shifokorga». Qaysi biri toʻgʻri? Eshitish tekshiruvini shu yerda ham aytaylikmi?',
    (15, 'tana', 0): '«Hali yoʻq» deyilsa, sariq chiqadi (S01). «Savol»da esa 17,6 oygacha yurmaslik meʼyor, yashil (S03). 15–17 oylik bola uchun qaysi rang qolsin?',
    (0, 'tana', 2): 'Ona buni sinash uchun chaqaloqni qorniga yotqizadi. Savol yonida «uygʻoq va yoningizda boʻlganda» deb yozaylikmi?',
    (2, 'tana', 0): 'Ona buni sinash uchun chaqaloqni qorniga yotqizadi. Savol yonida «uygʻoq va yoningizda boʻlganda» deb yozaylikmi?',
    (36, 'aql', 6): 'Ona buni ataylab sinab koʻrmasligi kerak. Izoh qoʻshaylikmi yoki savolni olib tashlaylikmi? «Ha» degan ona ehtiyotni kamaytirmaydimi?',
    (48, 'qalb', 1): '«Ha» degan ona bolani nazoratsiz qoldirmasligi uchun izoh kerakmi? Yoki savolni olib tashlaylikmi?',
    (6, 'aql', 5): 'Qoʻshimcha ovqat hali boshlanmagan boʻlsa, ona nima deb javob bersin? Koʻkrakdan yuz oʻgirish ham sanaladimi?',
    (9, 'qalb', 0): 'Begonadan tortinmaydigan bola ham bor. Shu bitta «Hali yoʻq» shifokorga yuborish uchun yetarlimi?',
    (15, 'jamiyat', 0): 'Boshqa bolalar bilan oʻynamaydigan bolaning onasi nima deb javob bersin? Aka-opasini yoki kattalarni takrorlashi ham sanaladimi?',
    (36, 'qalb', 0): 'Bogʻchaga bormaydigan, onasidan ajralmagan bolada buni qanday bilish mumkin? Buvisiga qoldirish ham sanaladimi?',
    (36, 'jamiyat', 2): 'Uyda sanchqi berilmasa, ona «Hali yoʻq» deydi va sariq chiqadi. «Qoshiq yoki sanchqi» boʻlsinmi?',
    (12, 'aql', 1): 'Uyda «oyi», «ada», «aya» deyilsa ham hisob. Savolda shularni misol qilaylikmi?',
    (30, 'aql', 0): 'Ikki tilda gapiradigan bolada ikkala tildagi soʻzlar birga sanaladimi? Ona 50 tani qanday sanasin: roʻyxat tuzsinmi yoki taxminan aytsinmi?',
    (30, 'aql', 3): 'Oʻzbekchada «men» koʻpincha tushib qoladi: bola «boraman» desa, kimligi feʼl oxiridan bilinadi. Shu ham sanaladimi? Savolni qanday yozaylik?',
    (36, 'aql', 4): '«Boshqalar» kim: begona odammi yoki kam koʻradigan qarindosh ham? Ona buni oʻzi toʻgʻri baholay oladimi?',
    (60, 'aql', 8): 'Uyda ham, bogʻchada ham harf oʻrgatilmagan boʻlsa, «Hali yoʻq» onani bekorga choʻchitmaydimi? Savol qolsinmi?',
    (60, 'aql', 9): 'Uyda ham, bogʻchada ham harf oʻrgatilmagan boʻlsa, «Hali yoʻq» onani bekorga choʻchitmaydimi? Savol qolsinmi?',
}

# Umumiy taqsimotdan (`kim`) farq qiladiganlar: eshitish va xavfsizlikka oid savollar.
KIM = {(2, 'aql', 1): 'Pediatr, LOR', (4, 'aql', 2): 'Pediatr, LOR', (9, 'jamiyat', 0): 'Pediatr, LOR',
       (36, 'aql', 6): 'Pediatr, psixolog', (48, 'qalb', 1): 'Pediatr, psixolog'}

# (savol, nega soʻrayapmiz). Muhimi oldinda. {koʻp} — bir yoshdagi eng koʻp savol, {hammasi} — oldingi yosh va belgilar bilan.
QOIDA = [
    ('Qizil qoida juda qattiq emasmi? Hozirgi yoshdan bitta va oldingi yoshdan bitta «Hali yoʻq» bir sohada boʻlsa, qizil chiqadi.',
     'Ikki koʻnikma bir-biriga bogʻliq boʻlmasligi mumkin. Masalan, 4 yoshli bola yordam berishni yoqtirmasa va sanchqi ishlatmasa, onaga «Kutmasdan shifokorga boring, mutaxassisga yoʻllanma soʻrang» chiqadi. CDC sahifasida sariq va qizilga ajratish yoʻq (S01): avval shifokor bilan gaplashish, xavotir qolsa, yoʻllanma soʻrash aytilgan. Ajratishni biz kiritganmiz.'),
    ('«Avval qila olgan narsasini qila olmay qoldi» savolini birinchi qoʻyaylikmi? «Ha, bor» deyilsa, natija darhol chiqsinmi?',
     'Hozir u eng oxirida turadi, natija esa hamma savolga javob berilgandan keyin chiqadi (eng koʻpi {hammasi} ta savol). Ona yarmida toʻxtasa, qizil javobni koʻrmaydi.'),
    ('Yangi tugʻilgan chaqaloq uchun qizil belgilar yetarlimi? Yana nimani qoʻshish kerak?',
     'Hozir toʻrtta belgi bor («Natijalar» varagʻi). Isitma faqat yigʻi bilan birga aytilgan, «Savol» boʻlimida esa bu yoshda 38°C va undan yuqori isitmaning oʻzi qizil (S28).'),
    ('Eshitish tekshiruvi qachon aytilsin?',
     'Hozir u «Aql» sohasining qizil matnida turadi va qaysi savol ekaniga qaramaydi: 5 yoshda sanash, 4 yoshda rasm chizish yoʻq boʻlsa ham aytiladi. Qizil belgilardan biriga «Ha» deyilsa ham chiqadi, masalan, chaqaloq isitmalab yigʻlasa. Sariqda esa bola baland tovushga javob bermasa ham aytilmaydi.'),
    ('Bitta «Hali yoʻq» ham sariq boʻlsinmi yoki ikkitadan boshlansinmi?',
     'Har koʻnikmani shu yoshdagi bolalarning kamida 75% i qiladi (S01, S02), yaʼni qolganlari hali qilmasligi mumkin. Bir yoshda {koʻp} tagacha savol bor. CDC esa bitta koʻnikma yoʻq boʻlsa ham kutmasdan shifokor bilan gaplashishni aytadi.'),
    ('«Hali yoʻq» koʻp boʻlsa, qizil chiqsinmi? Nechtadan?',
     'Hozir soni hisobga olinmaydi: 5 yoshda «Aql» sohasidagi 10 ta savolning hammasiga «Hali yoʻq» deyilsa ham, 4 yoshdagilari bor boʻlsa, sariq chiqadi.'),
    ('Uchinchi javob kerakmi: «Bilmayman, sinab koʻrmadim»?',
     'Hozir faqat «Ha» va «Hali yoʻq» bor. Bola hali munchoq tizib koʻrmagan yoki zinaga chiqmagan boʻlsa, ona «Hali yoʻq» deydi va sariq chiqadi.'),
    ('Muddatidan oldin tugʻilgan bolaning yoshini tuzatib hisoblaylikmi? Necha yoshgacha?',
     'Ilova tugʻilgan kundan hisoblaydi. Tuzatilgan yosh haqidagi izoh 2 oylikdan 2 yoshgacha savollarning «Batafsil»ida bor, natija yonida yoʻq. CDC ilovasi tuzatilgan yosh bilan hisoblaydi (CDC-1).'),
    ('Yangi tugʻilgan chaqaloq savollarini birinchi kundan beraylikmi yoki 1 oydan?',
     'Savollar tugʻilgandan 2 oygacha chiqadi. Manbada (S25) esa 1 oylik chaqaloq tasvirlangan. Bir haftalik chaqaloqda bitta «Hali yoʻq» boʻlsa ham sariq chiqadi.'),
    ('Yangi tugʻilgan chaqaloqda soʻralmaydigan 12 belgidan birortasini savolga aylantirish kerakmi?',
     'Ona ularni faqat oʻqiydi: refleks, musht, vazn, eshitish va boshqalar. Ular «Savollar» varagʻining oxirida turibdi. 2 oydan 5 yoshgacha CDC roʻyxatidagi hamma koʻnikma soʻraladi.'),
    ('Yashil natija yonida «Baribir tashvishingiz boʻlsa, shifokorga ayting» deb yozaylikmi?',
     'Hozir «Hammasi joyida» va «Mashgʻulotlarni davom ettiring» chiqadi, xolos. CDC koʻnikmalar joyida boʻlsa ham, boshqa xavotir boʻlsa, shifokor bilan gaplashishni aytadi (S01).'),
    ('«Rivojlanish skriningi» Oʻzbekistonda qayerda va kimda qilinadi? Onaga qanday soʻz bilan aytaylik?',
     'Sariq natija onaga shu skrining haqida soʻrashni aytadi, qayerga borishni aytmaydi.'),
]


def kim(oy, k):
    """Savolni kim koʻrgani maʼqul: bazadagi `soha` va ilovadagi yoʻnalish boʻyicha."""
    if k['bazaSoha'] == 'Eshitish':
        return 'Pediatr, LOR'
    if k['yonalish'] == 'nutq':
        return 'Logoped' if oy >= 12 else 'Pediatr, logoped'
    if k['yonalish'] == 'harakat' or oy == 0:
        return 'Pediatr'
    return 'Psixolog' if oy >= 12 else 'Pediatr, psixolog'


def sarlavhalar(ws, q, ustunlar, toldir, eni=True):
    """Ustun nomlari: `toldir` dan boshlab mutaxassis toʻldiradi (sariq)."""
    for n, (nom, en) in enumerate(ustunlar, 1):
        h, sariq = get_column_letter(n), n >= toldir
        if eni:
            ws.column_dimensions[h].width = en
        yoz(ws, f'{h}{q}', nom, f(bold=True, color=TUN if sariq else SIYOH_OQ), SARIQ_TOQ if sariq else TUN, True, 'center')


def chop(ws, qogoz=9, sarlavha=None):
    ws.page_setup.orientation, ws.page_setup.paperSize = 'landscape', qogoz  # 9: A4, 8: A3
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    if sarlavha:
        ws.print_title_rows = sarlavha


def tanlov(ws, joy, royxat):
    dv = DataValidation(type='list', formula1=f'"{royxat}"', allow_blank=True, showErrorMessage=True, errorTitle='Roʻyxatdan tanlang', error='Izohni oxirgi ustunga yozing.')
    ws.add_data_validation(dv)
    dv.add(joy)


def izoh_kerak(ws, izoh, tanlangan, birinchi, oxirgi, javoblar):
    """Eʼtiroz tanlanib, izoh yozilmasa, izoh katagi ajralib turadi."""
    shart = ','.join(f'${tanlangan}{birinchi}="{j}"' for j in javoblar)
    ws.conditional_formatting.add(f'{izoh}{birinchi}:{izoh}{oxirgi}', FormulaRule(
        formula=[f'AND(OR({shart}),${izoh}{birinchi}="")'], fill=PatternFill('solid', bgColor='FF9A8B')))


def main():
    r = subprocess.run(['node', '--input-type=module', '-e', JS], cwd=ILDIZ, capture_output=True, text=True, check=True)
    d = json.loads(r.stdout.replace('\u2060', ''))
    nuqta, t = d['nuqta'], d['matn']
    nomi = {n['oy']: n['nom'] for n in nuqta}
    nomi[72] = '6 yosh'
    keyingi = dict(zip(nomi, [*list(nomi)[1:], None]))
    qator = [(n['oy'], s, i, k) for n in nuqta for s in SOHA for i, k in enumerate(n['sohalar'][s]['konikmalar'])]
    soraladi = {q[:3]: q for q in qator if q[3].get('savol')}
    if set(ALOHIDA) - set(soraladi):
        raise SystemExit(f'ALOHIDA bazaga mos emas: {set(ALOHIDA) - set(soraladi)}')
    soni = {n: sum(k[0] == n for k in soraladi) for n in nomi}
    oldingi = {o: n for n, o in keyingi.items() if o}
    hammasi = max(soni[n] + soni.get(oldingi.get(n), 0) + 1 for n in soni if n < 72)
    if sum(k[0] == 60 and k[1] == 'aql' for k in soraladi) != 10 or len(qator) - len(soraladi) != 12:
        raise SystemExit('QOIDA matnidagi sonlar eskirgan: 5 yosh «Aql» savollari yoki soʻralmaydigan belgilar')
    tartib = [*(soraladi[k] for k in ALOHIDA), *(q for k, q in soraladi.items() if k not in ALOHIDA), *(q for q in qator if not q[3].get('savol'))]

    wb = Workbook()
    yq, qo, na, ws, yo, mb = wb.active, *(wb.create_sheet(n) for n in ['Qoida', 'Natijalar', 'Savollar', 'Yoshlar', 'Manbalar'])
    yq.title = 'Boshlash'

    # ---------- Qoida ----------
    sarlavhalar(qo, 1, [('№', 5), ('Savol', 52), ('Nega soʻrayapmiz', 72), ('Javobingiz', 66)], 4)
    qo.row_dimensions[1].height = 24
    for q, (s, nega) in enumerate(QOIDA, 2):
        nega = nega.replace('{koʻp}', str(max(soni.values()))).replace('{hammasi}', str(hammasi))
        for h, v in zip('ABCD', [q - 1, s, nega, None]):
            yoz(qo, f'{h}{q}', v, f(size=11, bold=h == 'B', color=TUN if h == 'B' else MATN), SARIQ if h == 'D' else None, True, yon='center' if h == 'A' else 'left')
        qo.row_dimensions[q].height = max(62, 14.5 * max(satrlar(s, 52, 1.26), satrlar(nega, 72, 1.16)) + 8)
    qo.freeze_panes = 'A2'
    chop(qo, sarlavha='1:1')

    # ---------- Natijalar ----------
    sarlavhalar(na, 1, [('Natija', 22), ('Qaysi yoshda', 24), ('Qachon chiqadi', 50), ('Ona koʻradigan yozuv', 56), ('Manba', 10), ('Toʻgʻrimi?', 16), ('Izoh yoki tuzatilgan matn', 50)], 6)
    na.row_dimensions[1].height = 24
    guruh = {}
    for n in nuqta:
        for s in SOHA:
            k = n['sohalar'][s]
            if not k['konikmalar']:
                continue  # 12 oylik «Qalb»: koʻnikma yoʻq, matni ham chiqmaydi
            for rang in RANG:
                matn = re.sub(r'(?<=davom ettiring, )[\d,]+ (oy|oylik|yosh) roʻyxat', 'keyingi yosh roʻyxat', k['natija'][rang])
                g = guruh.setdefault((list(RANG).index(rang), n['oy'] > 0, matn), {'rang': rang, 'oy': set(), 'soha': set(), 'manba': set()})
                g['oy'].add(n['oy']), g['soha'].add(s), g['manba'].update(k['qoidaManba'][rang])
    satr = []
    for (_, katta, matn), g in sorted(guruh.items(), key=lambda x: (x[0][0], x[0][1], x[1]['soha'] != set(SOHA), x[0][2])):
        qoida = {
            'yashil': 'Hamma savolga «Ha», xavotirli belgiga «Yoʻq» deyilsa.',
            'sariq': 'Kamida bitta «Hali yoʻq» boʻlsa.',
            'qizil': ('Bir sohada hozirgi yoshdan ham, oldingi yoshdan ham «Hali yoʻq» boʻlsa. ' if katta else '') + 'Xavotirli belgilardan biriga «Ha, bor» deyilsa.',
        }[g['rang']]
        if g['rang'] == 'qizil':
            qoida += f"\nSoha: {', '.join(SOHA[s] for s in SOHA if s in g['soha'])}. Belgiga «Ha, bor» deyilsa, hamma sohaning yozuvi birga chiqadi."
        satr.append((g['rang'], '2 oydan 6 yoshgacha' if katta else 'Tugʻilgandan 2 oygacha', qoida, f"{t['osish.natija_' + g['rang']]}\n{matn}", sorted(g['manba'])))
    belgi = {}
    for n in nuqta:
        k = [n['sohalar'][s]['qizil'] for s in SOHA]
        royxat = [t['osish.orqaga']] * any(x['standart'] for x in k) + list(dict.fromkeys(b for x in k for b in x['belgilar']))
        g = belgi.setdefault(tuple(royxat), {'oy': [], 'manba': set()})
        g['oy'].append(n['oy'])
        for s in SOHA:
            if n['sohalar'][s]['konikmalar']:
                g['manba'].update(n['sohalar'][s]['qoidaManba']['qizil'])
    for royxat, g in belgi.items():
        a, b = g['oy'][0], keyingi[g['oy'][-1]]
        satr.append(('belgi', f"{'Tugʻilgandan' if a == 0 else nomi[a] + 'dan'} {nomi[b]}gacha", 'Oxirgi savol: ona roʻyxatni oʻqib, bitta javob beradi.',
                     f"{t['osish.belgilar']}\n" + '\n'.join(f'• {x}' for x in royxat), sorted(g['manba'])))
    for q, (rang, yosh, qoida, matn, manba) in enumerate(satr, 2):
        for h, v in zip('ABCDEFG', [RANG.get(rang, 'Xavotirli belgilar'), yosh, qoida, matn, '\n'.join(manba), None, None]):
            yoz(na, f'{h}{q}', v, f(bold=h in 'AD', color=TUN if h in 'AD' else MATN), SARIQ if h in 'FG' else RANG_FON.get(rang, QAYMOQ) if h == 'A' else None, True)
        na.row_dimensions[q].height = max(44, 12.75 * max(satrlar(qoida, 50), satrlar(matn, 56, 1.14), len(manba)) + 6)
    oxir = len(satr) + 1
    tanlov(na, f'F2:F{oxir}', 'Ha,Tuzatish kerak,Sohamga kirmaydi')
    izoh_kerak(na, 'G', 'F', 2, oxir, ['Tuzatish kerak'])
    na.freeze_panes = 'A2'
    chop(na, sarlavha='1:1')

    # ---------- Savollar ----------
    ustunlar = [
        ('№', 5), ('Navbat', 12), ('Yosh', 12), ('Soha', 9), ('Yoʻnalish', 13), ('Kim koʻrgani maʼqul', 13), ('Ona koʻradigan savol', 32),
        ('«Batafsil»dagi toʻliq matn', 40), ('Manbadagi asl matn', 40), ('Manba', 8), ('Sizga alohida savol', 50),
        ('Savol toʻgʻri va tushunarlimi?', 17), ('Yoshi toʻgʻrimi?', 14), ('Izoh yoki tuzatilgan savol', 48),
    ]
    birinchi, alohida_oxiri, soralgan_oxiri, oxirgi = 4, 3 + len(ALOHIDA), 3 + len(soraladi), 3 + len(tartib)
    sarlavhalar(ws, 3, ustunlar, 12)
    ws.row_dimensions[3].height = 34
    ws.merge_cells('A1:G1')
    yoz(ws, 'A1', '«Oʻsish» savollarini tekshirish', f(size=16, bold=True, color=TUN), tik='center')
    ws.row_dimensions[1].height = 28
    for a, b, matn, rang in [('A2', 'F2', 'Koʻnikma', QAYMOQ), ('G2', 'H2', 'Ilovada hozir shunday chiqadi', QAYMOQ), ('I2', 'J2', 'Nimaga tayanadi', QAYMOQ), ('K2', 'K2', 'Biz ikkilangan joy', QAYMOQ), ('L2', 'N2', 'Siz toʻldirasiz', SARIQ)]:
        if a != b:
            ws.merge_cells(f'{a}:{b}')
        yoz(ws, a, matn, f(bold=True, color=TUN), rang, tik='center')
    ws.row_dimensions[2].height = 20
    for n, (oy, s, i, k) in enumerate(tartib, 1):
        q, kalit = birinchi + n - 1, (oy, s, i)
        savol = t['osish.savol_matni'].replace('{matn}', k['savol']) if k.get('savol') else '— (soʻralmaydi, faqat oʻqish uchun)'
        qiymat = [
            n, 'Avval' if kalit in ALOHIDA else 'Keyin' if k.get('savol') else 'Soʻralmaydi', nomi[oy], SOHA[s], t[f"yonalish.{k['yonalish']}"], KIM.get(kalit) or kim(oy, k),
            savol, k['matn'], k['asl'], '\n'.join(k['m']), ALOHIDA.get(kalit, '—'), None, None, None,
        ]
        for u, v in enumerate(qiymat, 1):
            fon = SARIQ if u >= 12 else SUT if not k.get('savol') else None
            yoz(ws, f'{get_column_letter(u)}{q}', v, f(bold=u == 7, color=TUN if u == 7 else MATN), fon, True, yon='center' if u == 1 else 'left')
        ws[f'J{q}'].hyperlink = k['url']
        ws[f'J{q}'].font = f(color='6F38C4', underline='single')
        ws.row_dimensions[q].height = max(34, 12.75 * max(satrlar(v, ustunlar[u][1], 1.16 if u == 6 else 1.05) for u, v in enumerate(qiymat)) + 5)
    ws.freeze_panes = 'H4'
    ws.auto_filter.ref = f'A3:N{oxirgi}'
    tanlov(ws, f'L{birinchi}:L{oxirgi}', 'Ha,Tuzatish kerak,Olib tashlansin,Sohamga kirmaydi')
    tanlov(ws, f'M{birinchi}:M{oxirgi}', 'Ha,Bu yoshda erta,Bu yoshda kech')
    izoh_kerak(ws, 'N', 'L', birinchi, oxirgi, ['Tuzatish kerak', 'Olib tashlansin'])
    ws.merge_cells('L1:N1')
    yoz(ws, 'L1', f'="Avval koʻriladiganlardan javob berildi: "&COUNTA(L{birinchi}:L{alohida_oxiri})&" / {len(ALOHIDA)}"', f(bold=True, color=TUN), tik='center')
    chop(ws, 8, '2:3')
    ws.sheet_view.zoomScale = 90

    # ---------- Yoshlar ----------
    sarlavhalar(yo, 1, [('Yosh', 16), ('Qachon chiqadi', 26), ('Nechta savol', 12), ('Bosqich nomi (ilovada)', 24), ('Nom qaysi koʻnikmadan', 46),
                        ('Shu yosh savollarini koʻrib chiqdingizmi?', 22), ('Nom yaxshimi?', 18), ('Yetishmayotgan savol yoki yangi nom', 56)], 6)
    yo.row_dimensions[1].height = 34
    bosqich = json.loads((ILDIZ / 'kontent/uz/bosqichlar.json').read_text())['yozuvlar']
    for q, n in enumerate(nuqta, 2):
        a = n['oy']
        soha, i = re.search(r'oy_(\w+)\.normal_holat\[(\d+)\]', bosqich[str(a)]['manba_maydon']).groups()
        asos = n['sohalar'][soha]['konikmalar'][int(i)]['matn']
        qiymat = [nomi[a], f"{'Tugʻilgandan' if a == 0 else nomi[a] + 'dan'} {nomi[keyingi[a]]}gacha", soni[a], n['bosqich'], asos, None, None, None]
        for h, v in zip('ABCDEFGH', qiymat):
            yoz(yo, f'{h}{q}', v, f(bold=h in 'AD', color=TUN if h in 'AD' else MATN), SARIQ if h in 'FGH' else None, True, 'center', 'center' if h == 'C' else 'left')
        yo.row_dimensions[q].height = max(32, 12.75 * satrlar(asos, 46) + 6)
    oxir = len(nuqta) + 1
    tanlov(yo, f'F2:F{oxir}', 'Ha,Bir qismini,Yoʻq')
    tanlov(yo, f'G2:G{oxir}', 'Ha,Tashvish uygʻotadi,Tushunarsiz')
    izoh_kerak(yo, 'H', 'G', 2, oxir, ['Tashvish uygʻotadi', 'Tushunarsiz'])
    yo.freeze_panes = 'B2'
    chop(yo, sarlavha='1:1')

    # ---------- Manbalar ----------
    sarlavhalar(mb, 1, [('Belgi', 9), ('Manba', 52), ('Nima aniqlangan', 50), ('Qay darajada oʻqilgan', 40), ('Qayerda ishlatilgan', 40), ('Havola', 62)], 7)
    qayerda, sahifa = {}, {}
    for oy, s, i, k in qator:
        for m in k['m']:
            qayerda.setdefault(m, set()).add('savollar')
        if 'S01' in k['m']:
            sahifa[oy] = k['url']
    for _, _, _, _, manba in satr:
        for m in manba:
            qayerda.setdefault(m, set()).add('natija qoidasi')
    for m in re.findall(r'\bS\d+\b', ' '.join([*ALOHIDA.values(), *(x for s in QOIDA for x in s)])):
        qayerda.setdefault(m, set()).add('alohida savollar')
    mr = [('S01', f"{d['manba']['S01']['nomi']}: {nomi[oy]}", 'Shu yosh koʻnikmalari, «kutmang» qoidasi', 'Roʻyxati toʻliq solishtirilgan (2026-12-24)', f'savollar: {nomi[oy]}, natija qoidasi', url, True) for oy, url in sahifa.items()]
    mr += [(s, *x[:2], 'Savolga oid qismi oʻqilgan (2026-12-24)', 'faqat alohida savollarda, ilovada yoʻq', x[2], True) for s, x in MANBA2.items()]
    for s in sorted(set(qayerda) - {'S01'}, key=lambda s: int(s[1:])):
        m = d['manba'][s]
        oq = OQILDI.get(s) or oqilgani(m.get('holat') or '')
        if s == 'S14':
            oq += '. Havola aniq maqolaga emas, bosh sahifaga olib boradi'
        mr.append((s, m['nomi'], m['nima'], oq, ', '.join(sorted(qayerda[s])), m.get('url'), s in OQILDI))
    for q, (*qiymat, oqildi) in enumerate(mr, 2):
        for h, v in zip('ABCDEF', qiymat):
            yoz(mb, f'{h}{q}', v, f(bold=h == 'A', color=MATN), QAYMOQ if h == 'D' and not oqildi else None, True)
        mb[f'F{q}'].hyperlink = qiymat[5]
        mb[f'F{q}'].font = f(color='6F38C4', underline='single')
        mb.row_dimensions[q].height = 12.75 * max(satrlar(v, en) for v, en in zip(qiymat[1:], [52, 50, 40, 40, 62])) + 4
    mb.freeze_panes = 'B2'
    chop(mb, sarlavha='1:1')

    # ---------- Boshlash ----------
    v = Boshlash(yq, 'Polaponim: «Oʻsish» savollari va natija qoidasini tekshirish',
                 'Ona «Oʻsish» boʻlimida bolasi haqidagi savollarga «Ha» yoki «Hali yoʻq» deb javob beradi va svetofor rangidagi natijani oladi.', [
        'Pastdagi sariq kataklarga ismingiz, mutaxassisligingiz va sanani yozing. Keyin ham faqat sariq kataklarni toʻldiring.',
        f'«Qoida» varagʻidagi {len(QOIDA)} savolga javob bering: rang qachon oʻzgarishi shu yerda hal boʻladi. Vaqtingiz kam boʻlsa, shuning oʻzi ham katta yordam.',
        '«Natijalar» varagʻida ona oxirida koʻradigan yozuvlarni tekshiring.',
        f'«Savollar» varagʻidagi birinchi {len(ALOHIDA)} qatorda alohida savolimiz bor, shularga javob bering. Qolgan {len(soraladi) - len(ALOHIDA)} tasida faqat eʼtirozingiz bor qatorni toʻldiring.',
        '«Yoshlar» varagʻida qaysi yosh savollarini koʻrib chiqqaningizni belgilang: boʻsh qator «eʼtirozim yoʻq»mi yoki «koʻrmadim»mi, shundan bilamiz.',
        'Faylni saqlab, sizga yuborgan odamga qaytaring.',
    ])
    v.qator('Natija qanday chiqadi', SARLAVHA, 22)
    for rang, matn in {
        'yashil': 'Hamma savolga «Ha» va xavotirli belgiga «Yoʻq» deyilsa.',
        'sariq': 'Kamida bitta «Hali yoʻq» boʻlsa.',
        'qizil': 'Oldingi yosh koʻnikmasi ham yoʻq boʻlsa (bir sohada) yoki xavotirli belgiga «Ha, bor» deyilsa.',
    }.items():
        q = v.q
        yoz(yq, f'B{q}', RANG[rang], f(size=11, bold=True), RANG_FON[rang], True, 'center')
        yq.merge_cells(f'C{q}:F{q}')
        yoz(yq, f'C{q}', f"«{t['osish.natija_' + rang]}». {matn}", f(size=11), None, True, 'center')
        for h in 'DEF':
            yq[f'{h}{q}'].border = RAMKA
        yq.row_dimensions[q].height = 22
        v.q += 1
    v.qator('«Hali yoʻq» deyilgan sohada (Tana, Aql, Qalb, Jamiyat) oldingi yosh savollari ham beriladi. Oxirida xavotirli belgilar soʻraladi. Natija hamma savolga javob berilgandan keyin chiqadi. Ilova tashxis qoʻymaydi.')
    v.q += 1
    v.qator('Savollar qayerdan olingan', SARLAVHA, 22)
    cdc = sum('S01' in q[3]['m'] for q in soraladi.values())
    v.qator(f'2 oydan 5 yoshgacha {cdc} ta savol CDC roʻyxatidan, yangi tugʻilgan chaqaloq haqidagi {len(soraladi) - cdc} tasi AAP sahifalaridan. Bu CDC ning rasmiy tarjimasi emas, mazmuni oʻz soʻzimiz bilan yozilgan. Asl inglizcha matn har savol yonida turibdi.')
    v.q += 1
    v.qator('Namuna (toʻldirish koʻrinishi, haqiqiy fikr emas)', SARLAVHA, 22)
    for h, nom in zip('BCDEF', ['Savol', *[u[0] for u in ustunlar[11:13]], '', ustunlar[13][0]]):
        yoz(yq, f'{h}{v.q}', nom, f(bold=True, color=TUN), SARIQ_TOQ if h != 'B' else QAYMOQ, True, 'center')
    yq.row_dimensions[v.q].height = 32
    yq.merge_cells(f'D{v.q}:E{v.q}')
    v.q += 1
    for h, x in zip('BCDEF', ['Namuna savoli', 'Tuzatish kerak', 'Bu yoshda erta', None, '«Tuzatilgan savol shu yerga yoziladi.» Sababi: … Manba: havola']):
        yoz(yq, f'{h}{v.q}', x, f(italic=True, color=KULRANG), SUT, True, 'center')
    yq.merge_cells(f'D{v.q}:E{v.q}')
    yq.row_dimensions[v.q].height = 32

    wb.properties.creator, wb.properties.title = 'Polaponim', '«Oʻsish» savollarini tekshirish'
    wb.calculation.fullCalcOnLoad = True
    CHIQISH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(CHIQISH)
    print(f'{CHIQISH.relative_to(ILDIZ)}: {len(soraladi)} savol ({len(ALOHIDA)} tasi avval), {len(tartib) - len(soraladi)} soʻralmaydigan, {len(QOIDA)} qoida savoli, {len(satr)} natija, eng koʻpi {max(soni.values())}/{hammasi}, {len(mr)} manba')


if __name__ == '__main__':
    main()
