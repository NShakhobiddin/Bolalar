"""Koʻp takrorlanadigan joylashuvlar: ona chaqaloqni quchoqlagan, polda yotgan chaqaloq yonida,
yaqindan (tepadan) koʻrinish. Har biri qahramonlarni qaytaradi; sahna harakatni oʻzi qoʻshadi."""
from .asos import QALB, YER, soya
from .narsalar import gilam
from .odamlar import Chaqaloq, Ona, Yorgak


def quchoq(s, x=165, k=1.3, bir_qol=False, oyna=False, yorgak=True):
    """Ona tizzada, chaqaloqni quchoqlagan. oyna=True: chaqaloq boshi oʻng tomonda.
    bir_qol=True: oʻng (oynada chap) qoʻl boʻsh, narsa koʻrsatish uchun.
    yorgak=False: yoʻrgaksiz, kombinezondagi chaqaloq (2 oydan katta)."""
    z = -1 if oyna else 1
    ona = Ona(s, x, k=k).qara(-2.5 * z, 3).bosh(-9 * z)
    if yorgak:
        bola = Yorgak(s, 8 * z, -47, k=0.86, burilish=-58 * z, tashqi_k=k).qara(1.5 * z, -1.5)
    else:
        bola = Chaqaloq(s, 16 * z, -42, k=0.6, holat='tik', burilish=-62 * z, tashqi_k=k).qara(1.5 * z, -1.5)
    ushlar, boshqa = ('ch', 'ong') if not oyna else ('ong', 'ch')
    ona.qol(ushlar, (-10 * z, -50))
    if not bir_qol:
        ona.qol(boshqa, (2 * z, -44))
    ona.orqa_qol = (ushlar,)
    return ona, bola


def quchoq_chiz(ona, bola, qolsiz=()):
    return soya(ona.x, 55 * ona.k) + ona.chiz(quchoq=bola.chiz(), orqa_qol=ona.orqa_qol, qolsiz=qolsiz)


def ichki(ona, bola, nom='koz'):
    """Ona quchogʻidagi bola yuzining sahnadagi nuqtasi."""
    return ona.sahnaga(*bola.sahnaga(*bola.yuz_nuqta(nom)))


def polda(s, kiyim='kombinezon', bosh='ch', egil=0, ona_x=86, bola_x=None, k=1.0, bk=0.9):
    """Ona tizzada (chapda), chaqaloq yonida adyolda chalqancha yotibdi (tepadan koʻrinish).
    bosh: chaqaloq boshi qaysi tomonda — 'ch' (onaga yaqin) yoki 'ong'."""
    ona = Ona(s, ona_x, k=k).qara(3.5, 3)
    if egil:
        ona.egil(egil)
    if bosh == 'ch':
        bola = Chaqaloq(s, bola_x or 250, 244, k=bk, holat='tik', burilish=-90, kiyim=kiyim)
    else:
        bola = Chaqaloq(s, bola_x or 150, 244, k=bk, holat='tik', burilish=90, kiyim=kiyim)
    return ona, bola


def polda_chiz(ona, bola, rang=QALB, qolsiz=(), ustida=''):
    """Adyol (yerda, tepadan), ona, chaqaloq, keyin ustidan chiziladigan narsalar."""
    return (soya(ona.x, 55 * ona.k) + gilam(214, 244, 214, 66, rang) + ona.chiz(qolsiz=qolsiz) + bola.chiz() + ustida)


def yaqin(s, kiyim='kombinezon', rang=QALB):
    """Yaqindan: chaqaloq chalqancha yotibdi, tepadan koʻrinadi; ona qoʻllari kadr chetidan kiradi."""
    bola = Chaqaloq(s, 165, 228, k=1.5, holat='tik', kiyim=kiyim)
    return bola, gilam(165, 148, 254, 232, rang)


def tepish(bola, sekin=False, boshi=0):
    """Chalqancha yotgan chaqaloq oyoqlarini navbatma-navbat bukib-yozadi."""
    d = 50 if sekin else 25
    for yon, z, kech in (('ch', -1, 0), ('ong', 1, d / 2)):
        dam = bola.tovon_dam(yon)
        buk = (z * 15, -15)
        yol = {0: dam}
        t = boshi + kech
        while t + d <= 100:
            yol[t], yol[t + d * 0.4] = dam, buk
            yol[min(t + d * 0.8, 100)] = dam
            t += d
        yol[100] = dam
        bola.oyoq(yon, 'dam', dict(sorted(yol.items())))
    return bola


def siljit(nuqta, dx, dy):
    return nuqta[0] + dx, nuqta[1] + dy


def oraliq(a, b, chet=12):
    """Ikki nuqta orasidagi kesma, har uchidan `chet` px qisqartirilgan: (x1, y1, x2, y2)."""
    import math
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    return a[0] + ux * chet, a[1] + uy * chet, b[0] - ux * chet, b[1] - uy * chet


def tizzada(s, x=140, k=1.25, bk=0.66):
    """Ona tizzada, chaqaloq uning tizzasida (suyab) oʻtiribdi; onaning chap qoʻli bolani quchoqlagan."""
    ona = Ona(s, x, k=k).qara(2, 3)
    bola = Chaqaloq(s, 0, -8, k=bk, tashqi_k=k).qara(2, 1)
    ona.qol('ch', (-6, -34))
    return ona, bola


def tizzada_chiz(ona, bola, qolsiz=(), ichida='', ustida=''):
    """ichida: bola qoʻllaridagi narsa (bola koordinatasida)."""
    return soya(ona.x, 55 * ona.k) + ona.chiz(quchoq=bola.chiz(quchoq=ichida), qolsiz=qolsiz) + ustida


def qorinda(s, ona_x=70, bola_x=238, k=1.0, bk=1.3):
    """Chaqaloq toʻshakda qorni bilan yotibdi, ona yonida tizzada."""
    ona = Ona(s, ona_x, k=k).qara(3.5, 2.5)
    bola = Chaqaloq(s, bola_x, YER - 9, k=bk, holat='qorinda')
    return ona, bola


def qorinda_chiz(ona, bola, eni=170, qolsiz=(), orada='', ustida='', toshak_x=None):
    """orada: ona va bola orasidagi narsalar (ona ustida, bola ortida)."""
    from .narsalar import toshak
    return soya(ona.x, 55 * ona.k) + toshak(toshak_x or bola.x, eni) + ona.chiz(qolsiz=qolsiz) + orada + bola.chiz() + ustida


def kotar(s, x=165, k=1.15, bk=0.85, tizza=0):
    """Ona tizzada, chaqaloqni qoʻltigʻidan ushlab oldida tik turgʻizgan. tizza: oyoqlari yerdan shuncha baland
    (ona tizzasida); 0 — yerda."""
    ona = Ona(s, x, k=k).qara(0, 3)
    bola = Chaqaloq(s, x, YER - tizza, k=bk, holat='tik')
    bola.qol('ch', (-30, -46), tomon='past').qol('ong', (30, -46), tomon='past')
    return ona, bola


def kotar_chiz(ona, bola, ustida=''):
    return soya(ona.x, 55 * ona.k) + ona.chiz(qolsiz=('ch', 'ong')) + bola.chiz() + ona.qol_svg('ch') + ona.qol_svg('ong') + ustida


def gap(odam, yon=1, ota=None, k=0.8, style='', burchak=0, past=0.35):
    """Ovoz belgisi (uchta yoy) gapirayotgan odam boshining yonida, yuz tashqarisida.
    yon: +1 oʻngga, -1 chapga (sahnada; bosh qiyshaygan boʻlsa ham). ota: odam boshqa
    qahramon quchogʻida chizilgan boʻlsa."""
    from .asos import ovoz
    x, y = odam.sahnaga(*odam.yuz_nuqta('koz'))
    if ota is not None:
        x, y = ota.sahnaga(x, y)
    r = (odam.YUZ_ENI + 8) * odam.BOSH_K * odam.sk
    return ovoz(x + yon * r, y + past * r, yon, style, k=k, burchak=burchak)


def emakla_vaqt(a, b, sikl=2):
    """Emaklashdagi yarim qadamlar chegarasi: tana shu vaqtlar orasida oldinga siljiydi."""
    h = (b - a) / (2 * sikl)
    return [a + i * h for i in range(2 * sikl + 1)]


def emakla(s, bola, a, b, sikl=2, qadam=16, kalit_sur=None, qoshimcha=None):
    """Emaklayotgan bola (holat='emaklash') a..b foiz oraligʻida `sikl` marta qadam tashlaydi:
    diagonal juftlar (yaqin qoʻl + uzoq oyoq, uzoq qoʻl + yaqin oyoq) navbat bilan oldinga.
    Qaytaradi: bolani oʻrab turadigan guruh uchun siljish uslubi (sahnada chapga yuradi).
    Yerdagi qoʻl va tizza sahnada joyida qoladi: tana bilan bir xil vaqtda va bir xil egri chiziqda.
    qoshimcha: {('qol' yoki 'oyoq', yon): {foiz: nuqta}} — emaklashdan keyingi harakat (masalan,
    oʻyinchoqqa qoʻl choʻzish); b dan keyingi kadrlar shu bilan almashtiriladi."""
    vaqt = emakla_vaqt(a, b, sikl)
    juft = {'A': (('qol', 'ong'), ('oyoq', 'ch')), 'B': (('qol', 'ch'), ('oyoq', 'ong'))}
    yollar = {}
    for nom, a_lar in juft.items():
        for tur, yon in a_lar:
            d = bola.kaft_dam(yon) if tur == 'qol' else bola.tovon_dam(yon)
            kot = 5 if tur == 'qol' else 3
            # A juft boshida orqada (+), B oldinda (-)
            x = qadam / 4 if nom == 'A' else -qadam / 4
            yol = {0: d, max(a - 4, 0): d, a: (d[0] + x, d[1])}
            for i in range(2 * sikl):
                t0, t1 = vaqt[i], vaqt[i + 1]
                if x > 0:      # havoda oldinga
                    yol[(t0 + t1) / 2] = (d[0], d[1] - kot)
                    x = -qadam / 4
                else:          # yerda: tana oldinga ketadi, qoʻl orqaga suriladi
                    x = qadam / 4
                yol[t1] = (d[0] + x, d[1])
            qosh = (qoshimcha or {}).get((tur, yon))
            if qosh:
                yol.update({p: (d if v == 'dam' else v) for p, v in qosh.items()})
            else:
                yol[min(b + 4, 100)] = d
            yol.setdefault(100, d)
            getattr(bola, tur)(yon, 'dam', dict(sorted(yol.items())), tomon='ong' if tur == 'qol' else 'past')
    yur = {0: (0, 0), a: (0, 0)}
    for i, t in enumerate(vaqt[1:], 1):
        yur[t] = (-i * qadam / 2 * bola.k, 0)
    yur[100] = yur[vaqt[-1]]
    return s.yur(kalit_sur or (0, 0), yur)


def navbatma(yol, ishlar, kotar=3, yaqin=4):
    """Ketma-ket ishlarda qoʻl ikki joyga birdan intilmasin. ishlar: [(olish, qoʻyish)]; yol da har ish
    `olish - yaqin` da narsa ustiga keladi, `qoʻyish + kotar` da koʻtariladi. Ikki ish orasi bunga tor boʻlsa,
    koʻtarilish va yaqinlashish shu oraliqqa teng boʻlinadi; juda tor boʻlsa, kaft toʻgʻri keyingisiga boradi."""
    ishlar = sorted(ishlar)
    for (_, b), (a, _) in zip(ishlar, ishlar[1:]):
        if b + kotar < a - yaqin - 0.5:
            continue
        k1, k2 = min(yol, key=lambda t: abs(t - b - kotar)), min(yol, key=lambda t: abs(t - a + yaqin))
        v1, v2 = yol.pop(k1), yol.pop(k2)
        if a - b >= 3:
            yol[b + (a - b) * 0.25], yol[a - (a - b) * 0.25] = v1, v2
    return yol


def chapak(odam, a, b, marta=3, y=-76, kalit_birga=False):
    """Qarsak: a..b oraligʻida qoʻllar `marta` marta uchrashadi (koʻkrak oldida, y balandlikda).
    Oraliqdan tashqarida qoʻllar dam holatida."""
    d = (b - a) / marta
    for yon in ('ch', 'ong'):
        och, birga = odam.chapak_nuqta(yon, y)
        yol = {0: 'dam', max(a - 6, 0): 'dam', a: och}
        for i in range(marta):
            yol[a + d * i + d * 0.5] = birga
            yol[a + d * (i + 1)] = och
        yol[min(b + 6, 100)] = 'dam'
        yol[100] = 'dam'
        odam.qol(yon, birga if kalit_birga else och, yol)
    return odam


def qolda_tik(s, x, k=0.95, bk=0.68, y=YER):
    """Ona tik turib, bolani chap biqinida koʻtarib turibdi: chap qoʻl bola ortidan oʻtib,
    bilagi bolaning ostidan oldinga chiqadi. Oʻng qoʻl boʻsh (koʻrsatish, silkitish uchun)."""
    ona = Ona(s, x, y, k=k, holat='tik').qara(1, 2)
    bola = Chaqaloq(s, -22, -44, k=bk, tashqi_k=k).qara(1, 1)
    ona.qol('ch', (-37, -38), tomon='tashqi')
    return ona, bola


def qolda_tik_chiz(ona, bola, qolsiz=(), ustida=''):
    from .shakl import bolak, kaft, yol
    # Bola ostidagi bilak: yengi koʻylak rangida, kaft oldinda
    bilak_old = (f'<g transform="translate(-38 -45) rotate(-80)">{yol(bolak(0, 0, 25, 13, 11.5), ona.libos, 0.95 / ona.sk)}'
                 f'{kaft(0, 35, 8, 1, ona.sk)}<path d="M-5.2 25Q0 26.6 5.2 25" class="ohc" stroke-width="2.600"/></g>')
    return soya(ona.x, 40 * ona.k) + ona.chiz(quchoq=bola.chiz() + bilak_old, orqa_qol=('ch',), qolsiz=qolsiz) + ustida
