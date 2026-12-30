#!/usr/bin/env python3
"""Mutaxassislar uchun jadval: «Savol»dagi 55 javob (docs/tekshiruv/savol-javoblari.xlsx).

Ishga tushirish (repozitoriy ildizidan): python3 skriptlar/savol_jadval.py
Matnlar ilova paketidan olinadi, shu yerda faqat mutaxassisga savollar yoziladi.
Savoldagi har raqam yo kartaning oʻzidan, yo MANBA2 dagi AAP sahifasidan (2026-12-24 da oʻqildi).
Diqqat: qayta yasalganda fayl boʻsh holatda yoziladi. Toʻldirilgan nusxani boshqa nom bilan saqlang.
"""
import json
import subprocess

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from metod_jadval import (ILDIZ, KULRANG, MATN, QAYMOQ, RAMKA, SARIQ, SARIQ_TOQ, SARLAVHA, SIYOH_OQ, SUT, TUN,
                          Boshlash, f, oqilgani, satrlar, yoz)

CHIQISH = ILDIZ / 'docs/tekshiruv/savol-javoblari.xlsx'

JS = """
import { readFileSync } from 'node:fs'
import { savollarPaketi } from './skriptlar/yigish.mjs'
import { bazaniOqi } from './skriptlar/baza.mjs'
import { lotinChuqur } from './skriptlar/yozuv.mjs'
const p = savollarPaketi('uz'), b = bazaniOqi(), manba = {}
const nuqtalar = JSON.parse(readFileSync('kontent/yoshlar.json', 'utf8')).map((y) => y.oy)
for (const x of p.yozuvlar) for (const id of x.m) manba[id] = lotinChuqur(b.manbalar.get(id))
console.log(JSON.stringify({ yozuvlar: p.yozuvlar, manba, nuqtalar }))
"""

# Svetofor: shakl va soʻz birga, faqat rang bilan emas (docs/dizayn.md).
RANG = {'yashil': '● Yashil', 'sariq': '▲ Sariq', 'qizil': '■ Qizil'}
RANG_FON = {'yashil': 'DDF1E6', 'sariq': 'FCEFC9', 'qizil': 'F9DAD6'}

# Bazada yoʻq, faqat savollarda ishlatilgan sahifalar.
AAP = 'https://www.healthychildren.org/English/'
MANBA2 = {
    'AAP-1': ('AAP HealthyChildren: Fever: When to Call the Pediatrician (2022)', 'Isitmada harorat past boʻlsa ham darhol shifokorga aytiladigan belgilar', f'{AAP}health-issues/conditions/fever/Pages/When-to-Call-the-Pediatrician.aspx'),
    'AAP-2': ('AAP HealthyChildren: Understanding Motherhood and Mood (2022)', 'Tugʻruqdan keyingi tushkunlik; oʻziga yoki bolaga zarar yetkazish fikri', f'{AAP}ages-stages/prenatal/delivery-beyond/Pages/Understanding-Motherhood-and-Mood-Baby-Blues-and-Beyond.aspx'),
    'AAP-3': ('AAP HealthyChildren: Warning Signs of Vision Problems (2024)', 'Koʻz qiyshayishi va koʻrish muammosi belgilari', f'{AAP}health-issues/conditions/eyes/Pages/Warning-Signs-of-Vison-Problems-in-Children.aspx'),
    'AAP-4': ('AAP HealthyChildren: Teething: 4 to 7 Months (2024)', 'Tish chiqishi va isitma chegarasi', f'{AAP}ages-stages/baby/teething-tooth-care/Pages/Teething-4-to-7-Months.aspx'),
}
QAYTA_OQILDI = {'S28', 'S29', 'S31'}  # 2026-12-24 da savolga oid qismi qayta oʻqildi
BOSH_SAHIFA = {'S14'}  # havola aniq maqolaga emas, saytning bosh sahifasiga olib boradi

# Birinchi boʻlib koʻriladiganlar: xavfsizlikka oid. Qolgani bola yoshi boʻyicha.
AVVAL = {
    'p_isitma3': ('Pediatr', '«Qoʻltiqda oʻlchaganda chegara pastroq boʻlishi mumkin» deb qoʻshdik (S28), lekin raqam yozmadik. Ona qoʻltiqda oʻlchasa, qaysi raqamni yozaylik?'),
    'p_isitma': ('Pediatr', 'AAP roʻyxati (AAP-1) qoʻshildi: ogʻir belgilar «Darhol» qatorida, isitmaning davomiyligi «Shifokorga qachon?»da. «Darhol» qatori toʻgʻri va yetarlimi?'),
    'p_ona': ('Pediatr, psixolog', '«Oʻziga yoki chaqalogʻiga zarar yetkazish fikri kelsa: 103 yoki 112» deb qoʻshdik (AAP-2). Shu raqam toʻgʻrimi? Oʻzbekistonda onani yana qayerga yuboraylik? Ona «depressiya» deb qidirsa ham shu sariq karta chiqadi: toʻgʻrimi?'),
    'p_sariq': ('Pediatr', 'AAP boʻyicha qoʻshildi (S29): birinchi 24 soatda sargʻaysa, «Darhol»; sunʼiy ovqatda 2 haftadan, ona sutida 4 haftadan oshsa, shifokorga. Oʻzbekistonda ham shu tartib toʻgʻrimi?'),
    'p_bogilish': ('Pediatr', 'Karta endi oldini olish maslahati bilan ochiladi, qizil yozuvi «Nafas ololmasa, darhol 103». Birinchi yordam yozilmagan. Qoʻshaylikmi, qaysi qoʻllanmadan?'),
    'p_chokish': ('Pediatr', 'Qizil yozuv endi «Suvga choʻksa, darhol 103». Bola nafas olmayotgan boʻlsa nima qilish yozilmagan. Birinchi yordamni qoʻshaylikmi, qaysi qoʻllanmadan?'),
    'p_yol': ('Pediatr', 'Karta asosan oldini olish haqida, lekin rangi qizil, yozuvi «Avariyadan keyin, albatta, shifokorga». Rang toʻgʻrimi? «13 yoshgacha orqa oʻrindiq» Oʻzbekiston uchun ham toʻgʻrimi?'),
    'p_vazn': ('Pediatr', '3 haftadan (21 kun) boshlab sariq «Shifokorga koʻrsating» chiqadi. Chegara toʻgʻrimi? Kattaroq bola vazn yoʻqotsa, nima yozaylik?'),
    'p_kozqiy': ('Pediatr, koʻz shifokori', 'Endi 2 oydan sariq «Davom etsa, shifokorga ayting», 4 oydan sariq «Shifokorga koʻrsating» chiqadi. AAP ning ikki sahifasida chegara har xil: 2–3 oy (S31) va 4 oydan keyin (AAP-3). Shunday qoldiraylikmi?'),
    'p_kolika': ('Pediatr', '3 oygacha isitma boshqa kartada qizil, bu yerda esa sariq «kuzating» ostida boshqa belgilar bilan birga turibdi. Isitmani alohida «kutmasdan shifokorga» deb yozaylikmi? Yana qaysi belgi kutib turilmaydi?'),
    'p_hushyor': ('Pediatr', '«Uygʻotish qiyin» va «toʻsatdan juda sust» endi «Darhol» qatorida. «Yaxshi emmaydi» sariqda qolsinmi?'),
    'p_tungi': ('Pediatr, psixolog', 'Tortishish va qotib qolish sariq «kuzating» ostida turibdi. Ular uchun alohida qizil yozuv kerakmi?'),
    'p_xurrak': ('Pediatr, LOR', 'Uyquda nafas toʻxtashi sariq «eʼtibor bering» ostida turibdi. Qanchalik shoshilinch: shu haftami yoki keyingi koʻrikdami? «Nima qilay?» boʻsh: nima yozaylik?'),
    'p_tish': ('Pediatr', 'Hamma joyda 38,3°C qoldirildi (AAP-4), S28 da esa 38°C. Toʻgʻrimi? Isitma kartasida 6 oydan keyin 39,4°C deyilgan: onani chalgʻitmaydimi?'),
    'p_autizm': ('Pediatr, psixolog', 'Karta endi 15 oydan chiqadi (oldin 9 oydan). Toʻgʻrimi? Skrining Oʻzbekistonda qayerda qilinadi?'),
    # Shoshilinch mavzular (2026-12-30): manbalar oʻzaro toʻgʻri kelmagan joylar
    'p_yiqilish': ('Pediatr', '1) Uxlagan bolani uygʻotish: AAP sahifalari turlicha. Belgilar sahifasi «2 soatdan keyin uygʻoting» deydi, chaqaloqlar sahifasi (2024) «shifokor aytmasa, shart emas» deydi. Qaysi biri qolsin? 2) AAP ning bosh jarohati maqolasi 2 yoshgacha bolalar uchun yozilmagan. 1–2 yosh uchun «kuzating» yetarlimi yoki darhol koʻrsatilsinmi?'),
    'p_kuyish': ('Pediatr', '1) Necha daqiqa sovutish: JSST va AAP belgilar sahifasi 20 daqiqa, AAP ning boshqa sahifalari 5 va 10 daqiqa deydi. JSST «aniq muddat hali bahsli» deb yozgan. 20 daqiqa toʻgʻrimi? Chaqaloq sovqotib qolmasligi uchun kamroq kerakmi? 2) Kichik yopiq pufak (12 mm gacha) uyda davolansa boʻladi, deydi AAP. Biz soddalik uchun har qanday pufakni shifokorga yubordik. Maʼqulmi?'),
    'p_zahar': ('Pediatr', '1) AAP AQSh dagi zaharlanish markaziga qoʻngʻiroq qilishni aytadi. Oʻzbekiston uchun 103 va 112 yozdik. Alohida toksikologiya raqami bormi? 2) Batareya yutilganda AAP 1 yoshdan katta bolaga yoʻlda asal berishni aytadi (2 choy qoshiq, 10 daqiqa oraliq bilan 6 martagacha). Hozir ilova matniga qoʻymadik. Qoʻshilsinmi?'),
    'p_tutqanoq': ('Pediatr', 'AAP ning bir sahifasi «birinchi tutqanoqda tez yordam», ikkinchisi «shifokorga, 5 daqiqadan oshsa tez yordam» deydi. Ehtiyotkorini oldik. Maʼqulmi?'),
    'p_ich_ketish': ('Pediatr', '1) ORS: AAP yengil holatda shart emas deydi, JSST ich ketishida ORS beradi. Oʻzbekistonda qaysi mahsulot va qancha miqdor yozilsin? 2) Rux (sink) dozasini yozmadik: «shifokor aytadi» dedik. Maʼqulmi?'),
    'p_toshma': ('Pediatr', '1) Bu matn badanga yoyilgan toshma haqida. Taglik ostidagi va chaqaloqlardagi mayda toshmalar uchun alohida mavzu kerakmi? 2) «Dogʻni barmoq bilan bosib koʻrish» onalarga tushunarlimi yoki shisha stakan usulini yozaylikmi?'),
    'p_yotal': ('Pediatr', '1) Yoʻtal necha kundan keyin koʻrsatilsin: AAP ning bir sahifasi 10 kun, ikkinchisi 3 hafta deydi. Ehtiyotkorini (10 kun) oldik. Maʼqulmi? 2) Asal miqdori AAP dan olindi (1 yoshdan ½–1 choy qoshiq). Qolsinmi yoki faqat «1 yoshgacha asal bermang» yetarlimi?'),
}
KEYIN = {
    'p_jilmay': ('Pediatr', '2 oyda hali jilmaymagan har bir bolani shifokorga yuborish toʻgʻrimi? Muddatidan oldin tugʻilgan bola uchun izoh kerakmi?'),
    'p_eshitish': ('Pediatr, LOR', 'Karta endi 2 oydan 3 yoshgacha chiqadi. Eshitish tekshiruvi Oʻzbekistonda qayerda qilinadi?'),
    'p_refleks': ('Pediatr, nevrolog', 'Yoshlar qoʻshildi: Moro taxminan 2 oydan keyin, ogʻzi bilan qidirishi 4 oyda, kaft bilan ushlashi 5–6 oyda yoʻqoladi (S189). Ona refleksni uyda oʻzi baholay oladimi? Karta qolsinmi yoki olib tashlansinmi?'),
    'p_ekran': ('Pediatr', 'Bizda: 18 oygacha ekran yoʻq, 2 yoshdan 1 soatgacha. JSST (S04) 2 yoshgacha tavsiya etmaydi, AAP 2026 (S166) aniq yosh bermaydi. Qaysi chegara qolsin? 18–24 oy uchun nima deymiz?'),
    'p_emakla': ('Pediatr', '«Umuman siljimasa yoki tanasining bir tomonini kam ishlatsa, shifokorga» deb qoʻshdik (AAP). Yetarlimi, yana qaysi harakat belgisini qoʻshaylik?'),
    'p_ovqatrad': ('Pediatr', '6 oylik (birinchi qoʻshimcha ovqat) va 5 yoshli bolaga bir xil javob chiqadi. Yoshga qarab ajrataylikmi?'),
    'p_ajralish': ('Psixolog', '3 yoshdan keyin ham yashil. Bogʻchaga moslashish qancha choʻzilsa, mutaxassis kerak?'),
    'p_ism': ('Pediatr', '9 oyda sariq chiqadi, «Shifokorga qachon?» da esa 12 oy deyilgan. 9 oyda yashil, 12 oyda sariq boʻlsinmi?'),
    'p_ikkitil': ('Logoped', '«Ikkala tilni qoʻshib hisoblash»ni ona uyda qanday qiladi? Oddiyroq qoida bormi?'),
    'p_yurish': ('Pediatr', '15 oydan sariq «Shifokorga aytib qoʻying» (CDC), 18 oydan sariq «Shifokor bilan gaplashing» (JSST: 17,6 oygacha meʼyor). Shu ikki bosqich toʻgʻrimi?'),
    'p_soz12': ('Logoped, pediatr', '12 oyda yashil, 15 oydan sariq. Chegara toʻgʻrimi?'),
    'p_tantrum': ('Psixolog', 'Xavfli belgilar (oʻziga zarar, 25 daqiqadan uzoq) yashil karta ichida turibdi. 3 yoshdan 5 yoshgacha ikkita jahl kartasi chiqadi: bu yashil, «Jahli juda kuchli» sariq. Birlashtiraylikmi?'),
    'p_nutq': ('Logoped', 'Endi har yosh uchun bitta aniq belgi bor: 15, 18 oy, 2, 2,5, 3 va 4 yosh. Belgilar CDC dan olingan. Oʻzbek va rus tillarida gapiradigan bolaga ham mosmi?'),
    'p_hojat': ('Pediatr', '4 yoshgacha yashil, 4 yoshdan sariq qilindi. Toʻgʻrimi?'),
    'p_duduq': ('Logoped', '6–12 oy kutish toʻgʻrimi yoki darrov logopedga borsinmi?'),
    'p_vazn_bmi': ('Pediatr', 'Ona «egri chiziqdan keskin chiqish»ni uyda koʻra olmaydi. Oʻrniga qaysi oddiy belgini yozaylik?'),
    'p_ekran2': ('Psixolog, pediatr', '3 yoshdan 5 yoshgacha ikkita ekran kartasi birga chiqadi. Birlashtiraylikmi?'),
    'p_xavotir': ('Psixolog', 'Kognitiv-xulq terapiyasi Oʻzbekistonda bormi, onani qayerga yuboraylik?'),
    'p_tantrum2': ('Psixolog', 'Raqamlar (25 daqiqa, oyiga 10–20 marta, kuniga 5 martadan koʻp) toʻgʻrimi? Onaga raqam foydalimi yoki soʻz bilan aytaylikmi?'),
    'p_yolgon': ('Psixolog', '3 yoshda ham, 5 yoshda ham yashil. Chegara kerakmi?'),
    'p_korish': ('Koʻz shifokori, pediatr', '2,5 yoshdan 3 yoshgacha koʻrish kartasi yoʻq. Qorachiqdagi oq dogʻ va koʻz titrashi kichik yoshdagi kartaga qoʻshildi (AAP-3). Shu yerga ham qoʻshaylikmi?'),
    'p_sdvg': ('Psixolog, pediatr', '4 yoshdan sariq chiqadi. Faol bolaning onasini bekorga choʻchitmaydimi? Necha yoshdan chiqsin?'),
    'p_disleksiya': ('Logoped', 'Karta endi 5 yoshdan chiqadi (oldin 4 yoshdan). Hali harf oʻrganmagan bolaning onasini choʻchitmaydimi? Belgilar oʻzbek tilida oʻqishni oʻrganayotgan bolaga mosmi?'),
    'p_dostsizlik': ('Psixolog', '4 yoshda doʻsti yoʻqligi ham sariqmi? Necha yoshdan eʼtibor berish kerak?'),
    'p_talaffuz': ('Logoped', 'Manba 27 til boʻyicha umumiy sharh (S51). Oʻzbek va rus tillarida ham shu tovushlar kech chiqadimi? «Oʻ», «gʻ», «q», «ng» ni ham yozaylikmi?'),
    'p_enkoprez': ('Pediatr', '4 yoshdan kichik bolada ich qotishi uchun karta yoʻq. Kerakmi? Necha yoshdan?'),
    'p_barmoq': ('Bolalar stomatologi', 'Soʻrgʻich haqida ham shu yerda yozaylikmi? 4 yoshda sariq toʻgʻrimi yoki doimiy tish chiqquncha yashil boʻlsinmi?'),
    'p_eshitish2': ('LOR, pediatr', 'Quloq ogʻrigʻi va oqishi faqat shu yerda, 4 yoshdan. Kichik bolada javob yoʻq. Ularga alohida, tezroq javob kerakmi?'),
    'p_tik': ('Psixolog, nevrolog', 'Matn endi «koʻp bolada vaqt oʻtib yengillashadi, lekin har doim ham butunlay yoʻqolmaydi» deydi (S57), rang sariq. Toʻgʻrimi?'),
    'p_enurez': ('Pediatr', '7 yoshgacha yashil, 7 yoshdan sariq qilindi: kartaning oʻzidagi shifokor chegarasi shunday edi. Toʻgʻrimi? Koʻp chanqash va ogʻriq alohida, tezroq holatmi?'),
    'p_maktab_istamaslik': ('Psixolog', '«Bir necha hafta» toʻgʻri muddatmi? Ertalabki ogʻriqni avval pediatr koʻrsinmi?'),
    'p_bulling': ('Psixolog', 'Bola oʻziga zarar yetkazish haqida gapirsa nima qilish yozilmagan. Qoʻshaylikmi, qanday soʻz bilan?'),
    'p_balogat': ('Pediatr, endokrinolog', 'Ilova 6 yoshgacha, bu karta faqat qidiruvda chiqadi. 6 yoshdan kichik bolada shu belgilar koʻrinsa, javob shoshilinchroq boʻlsinmi?'),
}

# (savol, nega soʻrayapmiz). {n} — «Kuzating, kerak boʻlsa shifokorga» yozuvi bor kartalar soni.
UMUMIY = [
    ('Ilovada bu mavzular yoʻq: qusish, allergiya, emlash, emizish, sovqotish yoki issiq urishi, hayvon tishlashi. Qaysilari eng zarur?',
     'Ona shu soʻzlarni yozsa, «Topilmadi» chiqadi: tashvish boʻlsa, shifokorga; hushsizlik, nafas qiyinlashishi yoki tutqanoqda 103 yoki 112.'),
    ('Birinchi yordam koʻrsatmasini (tiqilib qolish, choʻkish) ilovaga qoʻshaylikmi? Qaysi rasmiy qoʻllanmadan olaylik?',
     'Kuyish, zaharlanish, tutqanoq va bosh jarohatida birinchi qadamlar bor. Boʻgʻilish va choʻkishda esa faqat oldini olish va tez yordam raqami: yordam kelguncha nima qilish yozilmagan.'),
    ('Qaysi raqamni yozaylik: 103, 112 yoki ikkalasini?',
     'Hozir matnlarda ikkalasi, qisqa yozuvda (boʻgʻilish, choʻkish, zaharlanish, tutqanoq) faqat 103.'),
    ('Bola yoshi kartadagidan katta yoki kichik boʻlsa, nima koʻrsataylik? Rang chiqmasin, faqat «shifokor bilan gaplashing» desak boʻladimi?',
     'Yoshga mos karta topilmasa, qidiruv boshqa yoshdagisini beradi. Masalan, 2 yoshli bola uchun «ozib ketdi» deb yozilsa, yangi tugʻilgan chaqaloq kartasi chiqadi: yashil, «Dastlabki kunlarda odatiy».'),
    ('«Kuzating, kerak boʻlsa shifokorga» degan yozuv onaga yetarlicha aniqmi? Oʻrniga muddat yozaylikmi: bugun, shu hafta, keyingi koʻrikda?',
     '{jami} javobdan {n} tasida shu yozuv turibdi.'),
    ('Muddatidan oldin tugʻilgan bolaning yoshini qanday hisoblaylik va necha yoshgacha?',
     '«Savol» kartalarida yosh tugʻilgan kundan hisoblanadi, toʻgʻrilangan yosh haqida izoh yoʻq.'),
    ('3 yoshdan 4 yoshgacha eshitish va 2,5 yoshdan 3 yoshgacha koʻrish uchun alohida karta kerakmi?',
     'Eshitish kartalari 2 oydan 3 yoshgacha va 4 yoshdan, koʻz kartalari 2,5 yoshgacha va 3 yoshdan chiqadi. Oraliq boʻsh.'),
    ('Oʻzbekistonda onani kimga yuboraylik: oilaviy shifokor, patronaj hamshirasi, logoped, bolalar psixologi, eshitish tekshiruvi?',
     'Kartalarda koʻpincha faqat «shifokorga» deyilgan: qaysi shifokor va qayerda ekani yozilmagan.'),
    ('Shu {jami} tadan qaysi biri keraksiz? Yana nima qoʻshish kerak?', ''),
]


ILOVA_OXIRI = 72  # ilova 6 yoshga toʻlguncha


def oy(n):
    """Kartalardagi kabi: 2 yoshgacha oyda, keyin yoshda."""
    y, o = divmod(n, 12)
    return f'{n} oy' if n < 24 else f'{y} yosh {o} oy' if o else f'{y} yosh'


def oraliq(a, b, nuqtalar):
    """Karta ilovada qachon koʻrinadi. Bola yoshi oʻtgan yosh nuqtasiga yaxlitlanadi, shuning uchun
    «0–2 oy» kartasi keyingi nuqtagacha, yaʼni 4 oygacha chiqadi (ilova/src/yosh.ts, yoshNuqtasi)."""
    if a >= ILOVA_OXIRI:
        return 'Faqat qidiruvda'
    oxir = min([n for n in nuqtalar if n > b] + [ILOVA_OXIRI])
    return f"{'Tugʻilgandan' if a == 0 else oy(a) + 'dan'} {oy(min(oxir, ILOVA_OXIRI))}gacha"


def bosqichli(x, maydon):
    """`yosh_boyicha` boʻlsa, har yosh uchun alohida satr: «12 oy: …», «18 oydan: …»."""
    keyin = [k for k in x.get('yosh_boyicha') or [] if k.get(maydon)]
    if not keyin:
        return x[maydon]
    return '\n\n'.join([f"{oy(keyin[0]['dan'])}gacha:\n{x[maydon]}", *(f"{oy(k['dan'])}dan:\n{k[maydon]}" for k in keyin)])


def qizil_bolaklar(x):
    """Javobdagi ikki qizil boʻlak: ona ularni «Nima qilay?»dan oldin koʻradi."""
    satr = [f'{nom}:\n' + '\n'.join(f'• {m.strip()}' for m in x[k].split(';')) for k, nom in (('tez_yordam', '103 yoki 112'), ('darhol', 'Kutmasdan shifokorga')) if x.get(k)]
    return '\n\n'.join(satr) or '— (yoʻq)'


def main():
    r = subprocess.run(['node', '--input-type=module', '-e', JS], cwd=ILDIZ, capture_output=True, text=True, check=True)
    d = json.loads(r.stdout.replace('\u2060', ''))
    karta = {x['id']: x for x in d['yozuvlar']}
    savol = {**AVVAL, **KEYIN}
    if set(karta) != set(savol) or set(AVVAL) & set(KEYIN):
        raise SystemExit(f'Savollar bazaga mos emas: {set(karta) ^ set(savol)} {set(AVVAL) & set(KEYIN)}')
    tartib = [*AVVAL, *sorted(KEYIN, key=lambda i: karta[i]['yosh'])]
    birinchi, oxirgi = 4, 3 + len(tartib)

    wb = Workbook()
    yq, ws, um, mb = wb.active, wb.create_sheet('Tekshiruv'), wb.create_sheet('Umumiy savollar'), wb.create_sheet('Manbalar')
    yq.title = 'Boshlash'

    # ---------- Tekshiruv ----------
    ustunlar = [
        ('№', 5), ('Navbat', 9), ('Tashvish', 22), ('Kim koʻrgani maʼqul', 13), ('Qaysi yoshda chiqadi', 15), ('Rang', 12), ('Rang yonidagi yozuv', 20),
        ('Ona koʻradigan javob', 34), ('Qizil boʻlaklar: «103 yoki 112» va «Kutmasdan shifokorga»', 46), ('«Nima qilay?»', 38), ('«Shifokorga qachon?»', 42), ('Manbalar', 10), ('Sizga alohida savol', 50),
        ('Rang toʻgʻrimi?', 13), ('Notoʻgʻri boʻlsa, qaysi rang?', 14), ('Matn toʻgʻrimi?', 14), ('Izoh, tuzatilgan matn yoki manba', 50),
    ]
    TOLDIR = 14  # birinchi toʻldiriladigan ustun (N)
    for n, (nom, eni) in enumerate(ustunlar, 1):
        h = get_column_letter(n)
        ws.column_dimensions[h].width = eni
        sariq = n >= TOLDIR
        yoz(ws, f'{h}3', nom, f(bold=True, color=TUN if sariq else SIYOH_OQ), SARIQ_TOQ if sariq else TUN, True, 'center')
    ws.row_dimensions[3].height = 34
    ws.merge_cells('A1:G1')
    yoz(ws, 'A1', '«Savol» javoblarini tekshirish', f(size=16, bold=True, color=TUN), tik='center')
    ws.row_dimensions[1].height = 28
    for a, b, matn, rang in [('A2', 'E2', 'Tashvish', QAYMOQ), ('F2', 'L2', 'Ilovada hozir shunday chiqadi', QAYMOQ), ('M2', 'M2', 'Biz ikkilangan joy', QAYMOQ), ('N2', 'Q2', 'Siz toʻldirasiz', SARIQ)]:
        if a != b:
            ws.merge_cells(f'{a}:{b}')
        yoz(ws, a, matn, f(bold=True, color=TUN), rang, tik='center')
    ws.row_dimensions[2].height = 20

    for n, i in enumerate(tartib, 1):
        x, q = karta[i], birinchi + n - 1
        kim, alohida = savol[i]
        keyin = x.get('yosh_boyicha') or []
        ranglar = [x['rang'], *(k['rang'] for k in keyin)]
        qiymat = [
            n, 'Avval' if i in AVVAL else 'Keyin', x['yorliq'] if x['yorliq'] == x['nomi'] else f"{x['yorliq']}\n({x['nomi']})", kim, oraliq(*x['yosh'], d['nuqtalar']),
            bosqichli({**x, 'rang': RANG[x['rang']], 'yosh_boyicha': [{**k, 'rang': RANG[k['rang']]} for k in keyin]}, 'rang'),
            bosqichli(x, 'holat_matni'), bosqichli(x, 'javob'), qizil_bolaklar(x), '\n'.join(f'• {m}' for m in x['nima_qilay']) or '— (boʻsh)', x['qachon_shifokorga'],
            '\n'.join(x['m']), alohida, None, None, None, None,
        ]
        for k, v in enumerate(qiymat, 1):
            qalin = k in (3, 8)
            fon = SARIQ if k >= TOLDIR else RANG_FON[ranglar[0]] if k == 6 and len(set(ranglar)) == 1 else None
            yoz(ws, f'{get_column_letter(k)}{q}', v, f(bold=qalin, color=TUN if qalin or k == 6 else MATN), fon, True, yon='center' if k == 1 else 'left')
        ws.row_dimensions[q].height = max(60, 12.75 * max(satrlar(v, ustunlar[k][1], 1.14 if k in (2, 7) else 1.05) for k, v in enumerate(qiymat)) + 6)

    ws.freeze_panes = 'D4'
    ws.auto_filter.ref = f'A3:Q{oxirgi}'
    for ustun, royxat in [('N', 'Ha,Yoʻq,Sohamga kirmaydi'), ('O', 'Yashil,Sariq,Qizil,Ilovadan olinsin'), ('P', 'Ha,Tuzatish kerak,Sohamga kirmaydi')]:
        dv = DataValidation(type='list', formula1=f'"{royxat}"', allow_blank=True, showErrorMessage=True, errorTitle='Roʻyxatdan tanlang', error='Izohni oxirgi ustunga yozing.')
        ws.add_data_validation(dv)
        dv.add(f'{ustun}{birinchi}:{ustun}{oxirgi}')
    # «Yoʻq» deyilib, rang tanlanmasa yoki «Tuzatish kerak» deyilib, izoh boʻlmasa, katak ajralib turadi.
    ogoh = PatternFill('solid', bgColor='FF9A8B')
    ws.conditional_formatting.add(f'O{birinchi}:O{oxirgi}', FormulaRule(formula=[f'AND($N{birinchi}="Yoʻq",$O{birinchi}="")'], fill=ogoh))
    ws.conditional_formatting.add(f'Q{birinchi}:Q{oxirgi}', FormulaRule(formula=[f'AND($P{birinchi}="Tuzatish kerak",$Q{birinchi}="")'], fill=ogoh))
    ws.merge_cells('N1:Q1')
    yoz(ws, 'N1', f'="Javob berildi: "&COUNTA(N{birinchi}:N{oxirgi})&" / "&COUNTA(C{birinchi}:C{oxirgi})', f(bold=True, color=TUN), tik='center')
    ws.page_setup.orientation, ws.page_setup.paperSize = 'landscape', 8  # A3
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = '2:3'
    ws.sheet_view.zoomScale = 90

    # ---------- Umumiy savollar ----------
    noaniq = sum(x['holat_matni'] == 'Kuzating, kerak boʻlsa shifokorga' for x in karta.values())
    enlar = [('№', 5), ('Savol', 58), ('Nega soʻrayapmiz', 58), ('Javobingiz', 66)]
    for n, (nom, eni) in enumerate(enlar, 1):
        h = get_column_letter(n)
        um.column_dimensions[h].width = eni
        yoz(um, f'{h}1', nom, f(bold=True, color=TUN if n == 4 else SIYOH_OQ), SARIQ_TOQ if n == 4 else TUN, True, 'center')
    um.row_dimensions[1].height = 24
    for q, (s, nega) in enumerate(UMUMIY, 2):
        nega, s = nega.format(n=noaniq, jami=len(tartib)), s.format(jami=len(tartib))
        for h, v in zip('ABCD', [q - 1, s, nega or '—', None]):
            yoz(um, f'{h}{q}', v, f(size=11, bold=h == 'B', color=TUN if h == 'B' else MATN), SARIQ if h == 'D' else None, True, yon='center' if h == 'A' else 'left')
        um.row_dimensions[q].height = max(62, 14.5 * max(satrlar(s, 58, 1.26), satrlar(nega, 58, 1.16)) + 8)
    um.freeze_panes = 'A2'
    um.page_setup.orientation, um.page_setup.paperSize = 'landscape', 9
    um.page_setup.fitToWidth, um.page_setup.fitToHeight = 1, 0
    um.sheet_properties.pageSetUpPr.fitToPage = True

    # ---------- Manbalar ----------
    for n, (nom, eni) in enumerate([('Belgi', 9), ('Manba', 52), ('Nima aniqlangan', 52), ('Qay darajada oʻqilgan', 34), ('Qaysi javoblarda', 44), ('Havola', 62)], 1):
        h = get_column_letter(n)
        mb.column_dimensions[h].width = eni
        yoz(mb, f'{h}1', nom, f(bold=True, color=SIYOH_OQ), TUN, True, 'center')
    satr = []
    for s, (nom, nima, url) in MANBA2.items():
        satr.append((s, nom, nima, 'Savolga oid qismi oʻqilgan (2026-12-24)', [i for i in tartib if s in savol[i][1]], url, True))
    for s in sorted(d['manba'], key=lambda s: int(s[1:])):
        m = d['manba'][s]
        oq = 'Savolga oid qismi qayta oʻqilgan (2026-12-24)' if s in QAYTA_OQILDI else oqilgani(m.get('holat') or '')
        if s in BOSH_SAHIFA:
            oq += '. Havola aniq maqolaga emas, bosh sahifaga olib boradi'
        satr.append((s, m['nomi'], m['nima'], oq, [i for i in tartib if s in karta[i]['m']], m.get('url'), s in QAYTA_OQILDI))
    for q, (s, nom, nima, oq, qayerda, url, oqildi) in enumerate(satr, 2):
        qayerda = ', '.join(karta[i]['yorliq'] for i in qayerda) + (' (faqat savolda, ilovada yoʻq)' if s in MANBA2 else '')
        for h, v in zip('ABCDEF', [s, nom, nima, oq, qayerda, url]):
            yoz(mb, f'{h}{q}', v, f(bold=h == 'A', color=MATN), QAYMOQ if h == 'D' and not oqildi else None, True)
        if url:
            mb[f'F{q}'].hyperlink = url
            mb[f'F{q}'].font = f(color='6F38C4', underline='single')
        mb.row_dimensions[q].height = 12.75 * max(satrlar(nom, 52), satrlar(nima, 52), satrlar(oq, 34), satrlar(qayerda, 44), satrlar(url, 62)) + 4
    mb.freeze_panes = 'B2'
    mb.auto_filter.ref = f'A1:F{len(satr) + 1}'
    mb.page_setup.orientation, mb.page_setup.paperSize = 'landscape', 9
    mb.page_setup.fitToWidth, mb.page_setup.fitToHeight = 1, 0
    mb.sheet_properties.pageSetUpPr.fitToPage = True
    mb.print_title_rows = '1:1'

    # ---------- Boshlash ----------
    v = Boshlash(yq, 'Polaponim: «Savol» javoblarini tekshirish',
                 'Ona «Savol» boʻlimida tashvishini tanlasa, unga svetofor rangi, bitta jumla, «Nima qilay?» va «Shifokorga qachon?» chiqadi.', [
        'Pastdagi sariq kataklarga ismingiz, mutaxassisligingiz va sanani yozing.',
        f'«Tekshiruv» varagʻini oching. Faqat sariq ustunlarni toʻldiring (N–Q). Vaqtingiz kam boʻlsa, birinchi {len(AVVAL)} qatorni koʻring: ular xavfsizlikka oid.',
        '«Kim koʻrgani maʼqul» ustunidan oʻz sohangizni ajratib olishingiz mumkin. Sohangizga kirmasa, «Sohamga kirmaydi» ni tanlang.',
        'Jumlani tuzatsangiz, toʻgʻri matnni oxirgi ustunga yozing. Manba bilsangiz, havolasini ham qoʻshing.',
        f'Oxirida «Umumiy savollar» varagʻidagi {len(UMUMIY)} savolga javob bering va faylni sizga yuborgan odamga qaytaring.',
    ])
    v.qator('Ranglar', SARLAVHA, 22)
    izoh = {
        'yashil': 'Shu yoshda odatiy. Shifokorga qachon borish baribir yozilgan.',
        'sariq': 'Kuzatish, shifokor yoki boshqa mutaxassis bilan gaplashish kerak.',
        'qizil': 'Kutmasdan shifokorga yoki tez yordamga.',
    }
    # Yoshga qarab rangi oʻzgaradigan kartalar boshlangʻich rangi bilan sanaladi.
    for k, nom in RANG.items():
        yoz(yq, f'B{v.q}', nom, f(size=11, bold=True), RANG_FON[k], True, 'center')
        yoz(yq, f'C{v.q}', sum(x['rang'] == k for x in karta.values()), f(size=11), None, True, 'center')
        yq[f'C{v.q}'].number_format = '0" ta javob"'
        yq.merge_cells(f'D{v.q}:F{v.q}')
        yoz(yq, f'D{v.q}', izoh[k], f(size=11), None, True, 'center')
        for h in 'EF':
            yq[f'{h}{v.q}'].border = RAMKA
        yq.row_dimensions[v.q].height = 22
        v.q += 1
    ozgaruvchan = [x['yorliq'] for x in karta.values() if x.get('yosh_boyicha')]
    v.qator(f'{len(ozgaruvchan)} javobning rangi yoki yozuvi bola yoshiga qarab oʻzgaradi: ' + ', '.join(f'«{y}»' for y in ozgaruvchan) + '. Ilova tashxis qoʻymaydi.')
    v.q += 1
    v.qator('Manbalar haqida', SARLAVHA, 22)
    v.qator('«Manbalar» varagʻida har manba qay darajada oʻqilgani ochiq yozilgan. «AAP-1» kabi belgilar ilovada hali yoʻq, faqat sizga savol berish uchun oʻqilgan sahifalar.')
    v.q += 1
    v.qator('Namuna (toʻldirish koʻrinishi, haqiqiy fikr emas)', SARLAVHA, 22)
    for h, nom in zip('BCDEF', ['Tashvish', *[u[0] for u in ustunlar[TOLDIR - 1:]]]):
        yoz(yq, f'{h}{v.q}', nom, f(bold=True, color=TUN), SARIQ_TOQ if h != 'B' else QAYMOQ, True, 'center')
    yq.row_dimensions[v.q].height = 32
    v.q += 1
    for h, x in zip('BCDEF', ['Namuna tashvish', 'Yoʻq', 'Sariq', 'Tuzatish kerak', '«Tuzatilgan jumla shu yerga yoziladi.» Sababi: … Manba: havola']):
        yoz(yq, f'{h}{v.q}', x, f(italic=True, color=KULRANG), SUT, True, 'center')
    yq.row_dimensions[v.q].height = 32

    wb.properties.creator, wb.properties.title = 'Polaponim', '«Savol» javoblarini tekshirish'
    wb.calculation.fullCalcOnLoad = True
    CHIQISH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(CHIQISH)
    print(f'{CHIQISH.relative_to(ILDIZ)}: {len(tartib)} javob ({len(AVVAL)} tasi avval), {len(UMUMIY)} umumiy savol, {len(satr)} manba')


if __name__ == '__main__':
    main()
