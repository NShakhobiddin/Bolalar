"""6–9 oylikdan boshlanadigan oʻyinlar: t_agdar, t_pol, a_sayr, a_tushir, a_rasmkitob, q_kayfiyat,
q_kozgu, j_navbat, j_ism. Bu yoshda bola koʻpincha suyanib oʻtiradi: u tizzada, yostiqqa
suyangan, qorni bilan yoki chalqancha yotgan, qoʻlda yoki stulchada chiziladi."""
from ..asos import *
from ..joylashuv import *
from ..narsalar import *
from ..odamlar import *
from ..royxat import sahna
from .y02_06 import kitob_ochiq


# ---------------- t_agdar: Agʻdarilishga undash ----------------

AG_OYIN = (270, 146)       # oʻyinchoq (yaqin koʻrinishda, adyol ustida)


def _shiqildoq(x, y, style='', burchak=-30):
    return narsa('shiqildoq', x, y, 46, style=style, burchak=burchak)


@sahna('t_agdar', 1)
def t_agdar_1():
    s = Sahna(5.6)
    bola, fon = yaqin(s)
    tut = (AG_OYIN[0] + 14, AG_OYIN[1] + 8)
    chet = (372, 182)
    qol = bilak(0, 0, -72, 1.3, s.yur(tut, {0: chet, 6: chet, 30: tut, 40: tut, 56: chet, 100: chet}))
    oy_qolda = f'<g {s.korin((0, 40), kalit=False)}><g {s.yur(tut, {0: chet, 6: chet, 30: tut, 100: tut})}>{_shiqildoq(-14, -8)}</g></g>'
    silkin = s.harakat(T('none'), {0: T('none'), 42: T('none'), 47: T('rotate(-8deg)'), 52: T('rotate(7deg)'), 57: T('none'), 100: T('none')})
    oy_yerda = f'<g {s.korin((40, 100))}>{_shiqildoq(*AG_OYIN, style=silkin)}</g>'
    yet = (38, -68)
    bola.qol('ong', yet, {0: 'dam', 44: 'dam', 54: yet, 66: (35, -64), 76: yet, 90: 'dam', 100: 'dam'})
    bola.qara(4, -1, {0: (0, 0), 34: (0, 0), 42: (4, -1), 100: (4, -1)}).qatlam('ogiz_o', (50, 86)).qis(20)
    tepish(bola, sekin=True, boshi=44)
    return s.svg(fon + oy_yerda + bola.chiz() + oy_qolda + qol)


@sahna('t_agdar', 2)
def t_agdar_2():
    s = Sahna(7.2)
    bola, fon = yaqin(s)
    # 1-urinish (10–30): oyoqlar yonga, tana qiyshayadi va qaytadi; 2-urinish (34–44): agʻdariladi
    markaz = (165, 160)
    yot = s.harakat(T('rotate(10deg)'), {0: T('none'), 10: T('none'), 20: T('rotate(10deg)'), 28: T('none'), 34: T('none'), 40: T('rotate(14deg)'),
                                          44: T('translate(16px,0) scaleX(0.45)'), 60: T('translate(16px,0) scaleX(0.45)'), 60.01: T('none'), 100: T('none')}, nuqta=markaz)
    # sikl oxirida biri yoʻqolib, keyin ikkinchisi chiqadi (ikki bola ustma-ust koʻrinmaydi)
    yot_kor = s.harakat(O(1), {0: O(1), 44: O(1), 44.01: O(0), 96: O(0), 99.5: O(1), 100: O(1)}, ease='linear')
    for yon, z in (('ch', -1), ('ong', 1)):
        d = bola.tovon_dam(yon)
        sur = (z * 4 + 18, -14)
        bola.oyoq(yon, sur, {0: d, 10: d, 20: sur, 28: d, 34: d, 41: sur, 60: sur, 66: d, 100: d})
    bola.qol('ong', (38, -68), {0: 'dam', 4: (38, -68), 60: (38, -68), 66: 'dam', 100: 'dam'})
    bola.qol('ch', (14, -54), {0: 'dam', 10: 'dam', 20: (14, -54), 28: 'dam', 34: 'dam', 41: (16, -56), 60: (16, -56), 66: 'dam', 100: 'dam'})
    bola.qara(4, -1).qatlam('qosh_baland', (34, 44))
    # qorni bilan (tepadan: tananing orqasi, boshini koʻtarib yuqoriga qaraydi)
    qx = 200
    qor = Chaqaloq(s, qx, 228, k=1.5, holat='tik', orqa_tana=True).qara(2, -2).kul(72, 92)
    yet = qor.mahalliy(AG_OYIN[0] - 8, AG_OYIN[1] + 6)
    dam = (27, -80)
    qor.qol('ong', dam, {0: dam, 56: dam, 70: yet, 86: yet, 92: dam, 100: dam}).qol('ch', (-27, -80), tomon='past')
    qor_st = s.harakat(T('none'), {0: T('scaleX(0.45)'), 44: T('scaleX(0.45)'), 54: T('none'), 100: T('none')}, nuqta=(qx, 160))
    qor_kor = s.harakat(O(0), {0: O(0), 44: O(0), 44.01: O(1), 92.5: O(1), 96: O(0), 100: O(0)}, ease='linear')
    silkin = s.harakat(T('none'), {0: T('none'), 70: T('none'), 75: T('rotate(-8deg)'), 80: T('rotate(7deg)'), 85: T('none'), 100: T('none')})
    oy = _shiqildoq(*AG_OYIN, style=silkin)
    return s.svg(fon + oy + f'<g {yot_kor}><g {yot}>{bola.chiz()}</g></g>' + f'<g {qor_kor}><g {qor_st}>{qor.chiz()}</g></g>'
                 + kutish(s, 58, 56, 6, 40, kalit=True) + chaqna(s, [(282, 112, 0.9), (236, 118, 0.7)], 72, 92))


@sahna('t_agdar', 3)
def t_agdar_3():
    s = Sahna(5)
    ona, bola = qorinda(s, ona_x=82, bola_x=228, k=1.05, bk=1.3)
    ona.qara(4, 2).kul(14, 96).gapir(20, 84, qadam=10)
    chapak(ona, 16, 70, marta=4, y=-80)
    tep, past = (24, -40), (20, -30)
    bola.qol('ong', tep, {0: past, 10: tep, 20: past, 30: tep, 40: past, 50: tep, 60: past, 70: tep, 100: tep})
    bola.qara(-3, -1).kul(10, 96).ogiz(30, 80)
    oy = bola.kaftda('ong', _shiqildoq(0, 0, burchak=-150), siljish=(2, -10))
    return s.svg(qorinda_chiz(ona, bola, eni=210, toshak_x=226, ustida=oy) + gap(ona, 1, style=s.mayin((20, 86)))
                 + chaqna(s, [(214, 120, 0.9), (290, 150, 0.8), (150, 96, 0.7)], 20, 80, kalit=True)
                 + yurak(168, 128, 1.1, s.suz(40, 96, dx=6, dy=-24)))


# ---------------- t_pol: Pol vaqti ----------------

def _otish(s, ona, nishonlar, yon='ong'):
    """Ona oʻyinchoqlarni birma-bir yerga otadi. nishonlar: [(vaqt, (x, y), svg (0, 0) atrofida)].
    Qaytaradi: oʻyinchoqlar SVG si (har biri qoʻldan nishonga yoy boʻylab uchadi)."""
    kot, ot = (34, -100), (48, -78)
    yol = {0: 'dam'}
    nat = ''
    for t, nishon, ich in nishonlar:
        yol[t - 6], yol[t], yol[t + 5], yol[t + 10] = 'dam', kot, ot, 'dam'
        qol = ona.sahnaga(*ot)
        tepa = ((qol[0] + nishon[0]) / 2, min(qol[1], nishon[1]) - 30)
        st = s.yur(nishon, {0: qol, t + 5: qol, t + 10: tepa, t + 15: nishon, 100: nishon})
        nat += f'<g {s.korin((t + 5, 97))}><g {st}>{ich}</g></g>'
    yol[100] = 'dam'
    ona.qol(yon, 'dam', yol)
    return nat


@sahna('t_pol', 1)
def t_pol_1():
    s = Sahna(6)
    ona = Ona(s, 72, k=1.0).qara(4, 2).kul(44, 96).gapir(50, 80, qadam=10)
    ona.qol('ong', 'dam', {0: 'dam', 4: (50, -70), 16: (50, -70), 24: 'dam', 100: 'dam'})
    # adyol oʻraladi: chap chetidan ochiladi, oʻralgan uchi oʻngga dumalaydi
    ochil = s.harakat(T('none'), {0: T('scaleX(0.04)'), 4: T('scaleX(0.04)'), 24: T('none'), 100: T('none')}, nuqta=(112, YER))
    adyol = f'<g {ochil}>{toshak(216, 208, rang=QALB)}</g>'
    orama = f'<g {s.korin((0, 24), kalit=False)}><g {s.sur((0, 0), {0: (0, 0), 4: (0, 0), 24: (196, 0), 100: (196, 0)})}>' \
            f'<circle cx="122" cy="{YER - 9}" r="9" fill="{QALB}" stroke="{SIYOH}" stroke-width="{KONTUR}"/><circle cx="122" cy="{YER - 9}" r="3.5" fill="none" stroke="{SIYOH}" stroke-width="1.8"/></g></g>'
    toylar = (f'<g {s.pop(26, 96)}>{top(298, YER - 27, 15)}</g>'
              f'<g {s.pop(32, 96)}>{kubik(146, YER - 10, 24, AQL, "uchburchak")}</g>')
    bola = Chaqaloq(s, 206, YER - 10, k=1.2, holat='qorinda').qara(-3, -1).kul(56, 90)
    bola.bosh(-5, {0: 0, 50: 0, 60: -5, 74: 4, 88: -5, 100: 0})
    bola.qol('ch', (-24, -8), {0: 'dam', 56: 'dam', 66: (-24, -8), 80: (-24, -8), 90: 'dam', 100: 'dam'})
    bola_kor = s.harakat(O(1), {0: O(0), 40: O(0), 46: O(1), 94: O(1), 99: O(0), 100: O(0)}, ease='linear')
    return s.svg(soya(72, 55) + adyol + orama + ona.chiz() + toylar + f'<g {bola_kor}>{bola.chiz()}</g>'
                 + chaqna(s, [(244, 150, 0.9)], 44, 60) + gap(ona, 1, style=s.mayin((50, 82))))


@sahna('t_pol', 2)
def t_pol_2():
    s = Sahna(7)
    k = 1.08
    orqa, old = aravacha(84, YER, k)
    ich = Chaqaloq(s, 78, YER - 33 * k, k=0.6).qara(1, 0).qatlam('qosh_xafa', (34, 50)).qatlam('ogiz_xafa', (34, 50)).kul(0, 18).qis(26)
    ich_kor = s.yashirin((50, 97), kalit=False)
    soat_ = soat_bolak(s, 84, 58, 30, (15, 15, 15, 15), (4, 14, 24, 34))
    yol = nuqtali(150, 150, 206, 200, strelka='bir', style=s.mayin((46, 62), kalit=False))
    bola = Chaqaloq(s, 236, YER - 10, k=1.2, holat='qorinda').qara(-2, -1).kul(56, 94)
    bola.qol('ch', (-22, -10), {0: 'dam', 64: 'dam', 72: (-22, -10), 84: (-22, -10), 92: 'dam', 100: 'dam'})
    bola_kor = s.harakat(O(1), {0: O(0), 50: O(0), 54: O(1), 94: O(1), 98: O(0), 100: O(0)}, ease='linear')
    return s.svg(soya(84, 48 * k) + orqa + f'<g {ich_kor}>{ich.chiz()}</g>' + old + soat_ + yol
                 + toshak(244, 150) + top(170, YER - 25, 14) + f'<g {bola_kor}>{bola.chiz()}</g>'
                 + chaqna(s, [(230, 150, 0.9), (290, 170, 0.7)], 54, 74, kalit=True))


@sahna('t_pol', 3)
def t_pol_3():
    s = Sahna(7)
    ona = Ona(s, 66, k=1.0).qara(4, 2).kul(30, 98).gapir(56, 80, qadam=12)
    toylar = _otish(s, ona, [(8, (298, YER - 23), top(0, 0, 13)), (20, (252, YER - 10), kubik(0, 0, 22, AQL, 'romb')),
                             (32, (140, YER - 23), _shiqildoq(0, 0, burchak=-70))])
    bola = Chaqaloq(s, 200, YER - 10, k=1.2, holat='qorinda').qara(-3, 0).qis(30)
    yet = (-33, -7)
    bola.qol('ch', 'dam', {0: 'dam', 44: 'dam', 54: (-28, -9), 60: 'dam', 66: 'dam', 78: yet, 90: yet, 96: 'dam', 100: 'dam'})
    bola.qism('butun', s.sur((0, 0), {0: (0, 0), 62: (0, 0), 78: (-8, 0), 92: (-8, 0), 100: (0, 0)}))
    bola.bosh(-6, {0: 0, 40: 0, 48: -6, 100: -6}).kul(80, 96)
    return s.svg(soya(66, 55) + toshak(212, 236) + ona.chiz() + bola.chiz() + toylar
                 + chaqna(s, [(126, 196, 0.9)], 80, 96))


# ---------------- a_sayr: Sayrda nomla ----------------

SAYR = {'mashina': (180, 236), 'daraxt': (284, 168), 'mushuk': (238, 224)}
SAYR_YULDUZ = {'mashina': (206, 206), 'daraxt': (306, 140), 'mushuk': (262, 186)}


def _sayr(s, x=100):
    ona, bola = qolda_tik(s, x)
    return ona, bola


def _sayr_fon(s, mushuk_st='', miyov=None, kalit_ch=()):
    return (soya(284, 28, 7) + daraxt(284, YER, 0.76) + soya(180, 30, 6) + narsa('mashina', 180, 240, 58)
            + soya(238, 22, 6) + mushuk(s, 238, YER, 0.74, style=mushuk_st, miyov=miyov))


def _korsat(ona, nuqta, uzun=60):
    """Oʻng qoʻl bilan sahnadagi nuqtani koʻrsatish: kaft yelkadan nuqta tomon `uzun` masofada."""
    import math
    yx, yy = ona.yelka('ong')
    tx, ty = ona.mahalliy(*nuqta)
    d = math.hypot(tx - yx, ty - yy) or 1
    return (yx + (tx - yx) / d * uzun, yy + (ty - yy) / d * uzun)


@sahna('a_sayr', 1)
def a_sayr_1():
    s = Sahna(7.2)
    ona, bola = _sayr(s)
    oraliq = {'mashina': (6, 30), 'daraxt': (38, 62), 'mushuk': (70, 94)}
    yol = {0: 'dam'}
    for nom, (a, b) in oraliq.items():
        q = _korsat(ona, SAYR[nom])
        yol[a], yol[a + 6], yol[b - 4], yol[b + 2] = 'dam', q, q, 'dam'
    yol[100] = 'dam'
    ona.qol('ong', _korsat(ona, SAYR['mushuk']), yol, tomon='past')
    ona.qara(3, 1, {0: (1, 2), 6: (3, 1), 38: (3, -1), 70: (3, 2), 96: (1, 2), 100: (1, 2)})
    for a, b in oraliq.values():
        ona.gapir(a + 6, b - 2, qadam=8, kalit=(a == 70))
    bola.qara(3, 1, {0: (1, 1), 8: (3, 0), 40: (3, -2), 72: (3, 1), 96: (1, 1), 100: (1, 1)}).qis(50)
    yulduz = ''.join(chaqna(s, [SAYR_YULDUZ[nom] + (0.85,)], a + 6, b, kalit=(nom == 'mushuk')) for nom, (a, b) in oraliq.items())
    gaplar = ''.join(gap(ona, 1, style=s.mayin((a + 6, b), kalit=(a == 70)), k=0.7) for a, b in oraliq.values())
    return s.svg(_sayr_fon(s) + qolda_tik_chiz(ona, bola) + gaplar + yulduz)


@sahna('a_sayr', 2)
def a_sayr_2():
    s = Sahna(6.4)
    ona, bola = _sayr(s)
    # bola mushukni koʻrib qoladi va qoʻlini choʻzadi; ona uning nigohiga ergashib nomlaydi
    bola.qara(4, 1, {0: (1, 1), 8: (4, 1), 100: (4, 1)}).qatlam('qosh_baland', (8, 40)).qatlam('ogiz_o', (12, 36)).kul(66, 94)
    choz = (36, -54)
    bola.qol('ong', choz, {0: 'dam', 12: 'dam', 22: choz, 60: choz, 70: 'dam', 100: 'dam'})
    ona.qara(-2, 2, {0: (1, 2), 16: (1, 2), 22: (-2, 2), 38: (-2, 2), 44: (3, 2), 100: (3, 2)}).gapir(48, 80, qadam=8).kul(84, 98)
    q = _korsat(ona, SAYR['mushuk'])
    ona.qol('ong', q, {0: 'dam', 44: 'dam', 52: q, 82: q, 90: 'dam', 100: 'dam'}, tomon='past')
    return s.svg(_sayr_fon(s) + qolda_tik_chiz(ona, bola) + gap(ona, 1, style=s.mayin((48, 82)), k=0.7)
                 + chaqna(s, [SAYR_YULDUZ['mushuk'] + (0.85,)], 48, 86, kalit=True))


@sahna('a_sayr', 3)
def a_sayr_3():
    s = Sahna(6)
    ona, bola = _sayr(s)
    q = _korsat(ona, SAYR['mushuk'])
    ona.qol('ong', q, tomon='past').qara(3, 2).qatlam('ogiz_o', (8, 18), (24, 34)).qatlam('qosh_baland', (8, 34)).kul(70, 96)
    bola.qara(3, 1).kul(66, 96).ogiz(70, 92).qatlam('ogiz_o', (40, 60))
    mx, my = SAYR['mushuk']
    mushuk_ov = ovoz(mx + 22, my - 40, 1, s.mayin((44, 66), kalit=False), k=0.6)
    return s.svg(_sayr_fon(s, miyov=(46, 64)) + qolda_tik_chiz(ona, bola) + gap(ona, 1, style=s.mayin((6, 36)), k=0.7)
                 + mushuk_ov + chaqna(s, [(150, 108, 0.8), (64, 120, 0.7)], 68, 94))


# ---------------- a_tushir: Tushir — qaytar ----------------

ST_X, ST_K, ONA_TX = 100, 1.04, 232


def _orqaga(ona, p, burchak):
    """Sahna nuqtasi -> ona ichidagi nuqta, tana `burchak` ga egilgan paytda."""
    eski = ona._egil
    ona._egil = burchak
    r = ona.mahalliy(*p)
    ona._egil = eski
    return r


def _tushir(s, sikllar, kalit='qaytar'):
    """Bola stulchadan oʻyinchoqni tashlaydi, ona egilib oladi va stolchaga qaytaradi.
    sikllar: [(t0, t1)]. kalit: harakatsiz kadr — 'qaytar' (ona qaytarib qoʻyyapti) yoki 'tushdi'.
    Qaytaradi: (sahna SVG si, ona, bola, vaqtlar roʻyxati)."""
    orqa, old = baland_stul(ST_X, YER, ST_K)
    bola = Chaqaloq(s, ST_X, YER - 92 * ST_K, k=0.72)
    ona = Ona(s, ONA_TX, k=1.1)
    stol = (ST_X + 16, YER - 118 * ST_K - 10)
    chet = (ST_X + 44, stol[1] - 1)
    yer1, sakra, yer = (146, YER - 10), (153, YER - 30), (160, YER - 10)
    QS = 9                                     # kaftdan toʻp markazigacha
    qolda = lambda p, b: (lambda v: (v[0], v[1] - QS))(_orqaga(ona, p, b))
    toy_yol, egil, qol, bqol, qolda_vaqt, vaqtlar = {0: stol}, {0: 0}, {0: 'dam'}, {0: 'dam'}, [], []
    for t0, t1 in sikllar:
        f = lambda x: round(t0 + (t1 - t0) * x, 2)
        toy_yol.update({f(0.06): stol, f(0.14): chet, f(0.22): yer1, f(0.27): sakra, f(0.32): yer, f(0.5): yer, f(0.74): stol})
        egil.update({f(0.34): 0, f(0.46): -32, f(0.54): -32, f(0.64): -14, f(0.74): -6, f(0.86): 0})
        qol.update({f(0.36): 'dam', f(0.5): qolda(yer, -32), f(0.64): qolda((164, 186), -14), f(0.74): qolda(stol, -6), f(0.86): 'dam'})
        bqol.update({f(0.0): 'dam', f(0.04): (8, -48), f(0.12): (34, -46), f(0.2): 'dam'})
        qolda_vaqt.append((f(0.5), f(0.74)))
        vaqtlar.append(dict(tush=f(0.14), yer=f(0.32), ol=f(0.5), qayt=f(0.74)))
    for d in (toy_yol, egil, qol, bqol):
        d[100] = d[0]
    q = kalit == 'qaytar'
    ona.egil(-6 if q else 0, egil)
    ona.qol('ch', qolda(stol, -6) if q else 'dam', qol)
    ona.qara(-3, 3)
    bola.qol('ong', 'dam', bqol).qara(1, 2 if q else 4)
    toy = top(0, 0, 10)
    yerda = f'<g {s.yashirin(*qolda_vaqt, kalit=q)}><g {s.yur(yer if not q else stol, toy_yol)}>{toy}</g></g>'
    ichida = f'<g {s.korin(*qolda_vaqt, kalit=q)}>{ona.kaftda("ch", toy, ichki=True, siljish=(0, QS))}</g>'
    chiz = lambda: orqa + bola.chiz() + old + yerda + soya(ONA_TX, 55 * 1.1) + ona.chiz(quchoq=ichida)
    return chiz, ona, bola, vaqtlar


def _kuzat(bola, v, kalit=(1, 2)):
    """Bola oʻyinchoq ortidan qaraydi: tushganda pastga, qaytganda stolchaga."""
    yol = {0: (1, 2)}
    for x in v:
        yol.update({x['tush'] - 2: (1, 2), x['tush'] + 4: (4, 5), x['ol'] + 4: (4, 5), x['qayt'] - 6: (3, 1), x['qayt']: (1, 3)})
    yol[100] = (1, 2)
    return bola.qara(*kalit, yol)


@sahna('a_tushir', 1)
def a_tushir_1():
    s = Sahna(6)
    chiz, ona, bola, v = _tushir(s, [(0, 100)])
    _kuzat(bola, v).qatlam('ogiz_o', (16, 34)).kul(72, 96)
    ona.kul(72, 94)
    return s.svg(chiz() + chaqna(s, [(ST_X + 40, 112, 0.8)], 74, 92, kalit=True))


@sahna('a_tushir', 2)
def a_tushir_2():
    s = Sahna(6.4)
    chiz, ona, bola, v = _tushir(s, [(0, 100)], kalit='tushdi')
    x = v[0]
    _kuzat(bola, v, kalit=(4, 5)).qatlam('ogiz_o', (16, 34)).kul(78, 96)
    ona.qara(-4, 4, {0: (-3, 3), 14: (-4, 5), 46: (-4, 5), 64: (-3, 2), 100: (-3, 3)})
    ona.gapir(x['yer'] - 6, x['ol'] - 4, qadam=8, kalit=True).gapir(x['qayt'] - 6, x['qayt'] + 12, qadam=8, kalit=False)
    gaplar = (gap(ona, -1, style=s.mayin((x['yer'] - 6, x['ol']))) + gap(ona, -1, style=s.mayin((x['qayt'] - 6, x['qayt'] + 14), kalit=False)))
    return s.svg(chiz() + gaplar)


@sahna('a_tushir', 3)
def a_tushir_3():
    s = Sahna(9)
    chiz, ona, bola, v = _tushir(s, [(0, 50), (50, 100)])
    _kuzat(bola, v).kul(36, 48).kul(86, 98)
    ona.kul(30, 50).kul(80, 99)
    return s.svg(chiz() + yurak(ONA_TX + 34, 96, 1.0, s.suz(36, 60, dx=4, dy=-20)) + yurak(ONA_TX + 34, 96, 1.0, s.suz(86, 99, dx=4, dy=-20))
                 + chaqna(s, [(ST_X + 40, 112, 0.8)], 37, 49, kalit=True) + chaqna(s, [(ST_X + 40, 112, 0.8)], 87, 99))


# ---------------- a_rasmkitob: Rasmli kitob ----------------

def _rasmkitob(s, varaq=''):
    ona, bola = tizzada(s, x=136, k=1.25, bk=0.74)
    bola.qara(2, 4)
    bx, by = ona.sahnaga(12, 4)
    return ona, bola, (bx, by), kitob_ochiq(bx, by, 92, varaq=varaq)


@sahna('a_rasmkitob', 1)
def a_rasmkitob_1():
    s = Sahna(6.4)
    varaq = s.harakat(T('scaleX(1)'), {0: T('scaleX(1)'), 52: T('scaleX(1)'), 62: T('scaleX(-1)'), 96: T('scaleX(-1)'), 100: T('scaleX(1)')}, nuqta=(0, 0))
    ona, bola, (bx, by), kitob = _rasmkitob(s, varaq)
    # bola kitobga kaftlari bilan uradi
    for yon, z in (('ch', -1), ('ong', 1)):
        teg = (z * 14, -14)
        tep = (z * 16, -28)
        bola.qol(yon, teg, {0: tep, 8: teg, 14: tep, 20: teg, 26: tep, 32: teg, 40: 'dam', 100: 'dam'})
    bola.kul(6, 36).ogiz(8, 34)
    # ona varaqni ochadi
    a, b, c = ona.mahalliy(bx + 40, by - 30), ona.mahalliy(bx + 4, by - 52), ona.mahalliy(bx - 38, by - 30)
    ona.qol('ong', a, {0: 'dam', 44: 'dam', 52: a, 57: b, 62: c, 70: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(1, 4).kul(66, 96).gapir(66, 92, qadam=12)
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + ona.qol_svg('ong')) + chaqna(s, [(bx + 30, by - 70, 0.8), (bx - 34, by - 66, 0.7)], 62, 86))


@sahna('a_rasmkitob', 2)
def a_rasmkitob_2():
    s = Sahna(6)
    ona, bola, (bx, by), kitob = _rasmkitob(s)
    rasm1, rasm2 = (bx - 23, by - 30), (bx + 21, by - 22)
    q1, q2 = ona.mahalliy(rasm1[0] - 4, rasm1[1] - 4), ona.mahalliy(rasm2[0] + 4, rasm2[1] - 4)
    quch = (-6, -34)
    ona.qol('ch', quch, {0: quch, 6: q1, 40: q1, 48: quch, 100: quch}, tomon='past')
    ona.qol('ong', q2, {0: 'dam', 46: 'dam', 54: q2, 88: q2, 96: 'dam', 100: 'dam'}, tomon='past')
    ona.qara(1, 4).gapir(10, 40, qadam=10).gapir(54, 88, qadam=10)
    bola.qara(-1, 4, {0: (1, 4), 6: (-1, 4), 46: (-1, 4), 52: (2, 4), 100: (2, 4)}).kul(30, 42).kul(76, 90)
    belgi = lambda p, a, b, kalit: f'<circle cx="{p[0]}" cy="{p[1]}" r="15" fill="none" stroke="{QUYOSH}" stroke-width="4" {s.mayin((a, b), kalit=kalit)}/>'
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + belgi(rasm1, 8, 44, False) + belgi(rasm2, 54, 92, True) + ona.qol_svg('ong'))
                 + gap(ona, 1, style=s.mayin((10, 42), (54, 90))))


@sahna('a_rasmkitob', 3)
def a_rasmkitob_3():
    s = Sahna(5.8)
    ona, bola, (bx, by), kitob = _rasmkitob(s)
    ona.qol('ong', ona.mahalliy(bx + 22, by - 20), tomon='past')
    ona.qara(-1, 3, {0: (1, 4), 24: (1, 4), 30: (-1, 3), 100: (-1, 3)}).gapir(56, 84, qadam=7.5).kul(86, 98, kalit=False)
    ona.qatlam('qosh_baland', (30, 54), kalit=False)
    bola.qara(0, -1, {0: (2, 4), 20: (2, 4), 26: (0, -1), 100: (0, -1)}).gapir(26, 50, qadam=7).kul(86, 98, kalit=False)
    return s.svg(tizzada_chiz(ona, bola, qolsiz=('ong',), ustida=kitob + ona.qol_svg('ong'))
                 + gap(bola, 1, ona, k=0.62, style=s.mayin((26, 52))) + gap(ona, 1, style=s.mayin((56, 86), kalit=False))
                 + kutish(s, 226, 92, 52, 58, kalit=False))


# ---------------- q_kayfiyat: Kayfiyatni sez ----------------

@sahna('q_kayfiyat', 1)
def q_kayfiyat_1():
    s = Sahna(7)
    ona, bola = qorinda(s, ona_x=80, bola_x=226, k=1.05, bk=1.25)
    ona.qara(4, 2).qatlam('qosh_baland', (52, 88)).kul(8, 40)
    bola.qara(-2, 1).kul(6, 40).ogiz(10, 36).qatlam('qosh_xafa', (52, 90)).qatlam('ogiz_xafa', (52, 90))
    bola.bosh(-4, {0: 0, 10: -5, 18: 4, 26: -5, 34: 0, 100: 0})
    toy = top(0, 0, 14, aylanish=s.harakat(T('rotate(-110deg)'), {0: T('none'), 42: T('none'), 52: T('rotate(-110deg)'), 94: T('rotate(-110deg)'), 100: T('none')}))
    yur = s.yur((150, YER - 23), {0: (176, YER - 23), 42: (176, YER - 23), 52: (150, YER - 23), 94: (150, YER - 23), 100: (176, YER - 23)})
    bx, by = bola.yuz_sahnada('tepa')
    bez = bezovta(bx + 24, by + 16, 1.0, s.korin((54, 90), kalit=False)) + bezovta(bx - 24, by + 16, 1.0, s.korin((54, 90), kalit=False), yon=-1)
    return s.svg(qorinda_chiz(ona, bola, eni=200, toshak_x=210, orada=f'<g {yur}>{toy}</g>') + bez
                 + chaqna(s, [(bx + 30, by - 4, 0.8)], 8, 36))


@sahna('q_kayfiyat', 2)
def q_kayfiyat_2():
    s = Sahna(7)
    ona, bola = quchoq(s, yorgak=False)
    ona.egil(0, {0: 0, 12: -4, 24: 4, 36: -4, 48: 4, 60: -4, 72: 4, 84: -4, 96: 0, 100: 0})
    ona.gapir(14, 60, qadam=12).kul(64, 98).qara(-2.5, 3)
    bola.qatlam('qosh_xafa', (0, 36)).qatlam('ogiz_xafa', (0, 36)).qatlam('koz_yumuq', (60, 98)).kul(40, 58)
    bx, by = ichki(ona, bola, 'tepa')
    bez = bezovta(bx + 18, by + 2, 0.9, s.korin((0, 36), kalit=False)) + bezovta(bx - 22, by + 6, 0.9, s.korin((0, 36), kalit=False), yon=-1)
    return s.svg(quchoq_chiz(ona, bola) + bez + gap(ona, -1, style=s.mayin((14, 62)), k=0.7)
                 + yurak(232, 118, 1.1, s.suz(44, 92, dx=6, dy=-24)) + yurak(96, 108, 0.9, s.suz(60, 99, dx=-4, dy=-20, kalit=False)))


@sahna('q_kayfiyat', 3)
def q_kayfiyat_3():
    s = Sahna(5)
    ona, bola = tizzada(s, x=150, k=1.3, bk=0.72)
    ona.kul(6, 96).ogiz(10, 90).qara(2, 3)
    ona.egil(0, {0: 0, 14: -4, 34: 4, 54: -4, 74: 4, 94: 0, 100: 0})
    ona.qol('ong', (8, -36), tomon='past')
    bola.kul(6, 96).ogiz(10, 92)
    chapak(bola, 10, 90, marta=5, y=-44)
    return s.svg(tizzada_chiz(ona, bola) + chaqna(s, [(70, 120, 0.9), (240, 110, 0.9), (262, 180, 0.7)], 10, 90, kalit=True)
                 + nota(56, 80, 1.1, s.suz(10, 60, dx=-6, dy=-24), rang=QUYOSH) + nota(262, 70, 1.0, s.suz(46, 96, dx=6, dy=-24, kalit=False), juft=True))


# ---------------- q_kozgu: Koʻzgudagi men ----------------

KZ_X, KZ_ENI, KZ_BOYI = 260, 116, 176


def _kozgu_aks(s, ona, bola, ich_qara=(-3, 3)):
    """Koʻzgudagi aks: ona va bola kichikroq, yuz ifodalari asl qahramonlardan olinadi."""
    oa, ba = tizzada(s, x=KZ_X, k=0.7, bk=0.72)
    oa.y = YER - 9
    for asl, aks in ((ona, oa), (bola, ba)):
        aks._q = dict(asl._q)
    oa.qara(*ich_qara)
    ba.qara(-2, 2)
    return oa, ba


def _kozgu6(s):
    ona, bola = tizzada(s, x=110, k=1.22, bk=0.72)
    ona.qara(4, 2)
    bola.qara(4, 0)
    return ona, bola


def _kozgu_chiz(s, ona, bola, qolsiz=(), ustida=''):
    oa, ba = _kozgu_aks(s, ona, bola)
    ba.qol('ch', 'dam')
    ich = tizzada_chiz(oa, ba)
    return (soya(KZ_X, 50) + kozgu(KZ_X, YER, KZ_ENI, KZ_BOYI, ich=ich)
            + tizzada_chiz(ona, bola, qolsiz=qolsiz, ustida=ustida))


@sahna('q_kozgu', 1)
def q_kozgu_1():
    s = Sahna(6)
    ona, bola = _kozgu6(s)
    teg = (40, -54)
    bola.qol('ong', teg, {0: 'dam', 16: 'dam', 30: teg, 50: teg, 62: 'dam', 100: 'dam'}).kul(30, 96).ogiz(36, 60)
    ona.kul(40, 96)
    return s.svg(_kozgu_chiz(s, ona, bola) + chaqna(s, [(KZ_X + 30, 120, 0.8), (KZ_X - 26, 104, 0.7)], 34, 70))


@sahna('q_kozgu', 2)
def q_kozgu_2():
    s = Sahna(6.4)
    ona, bola = _kozgu6(s)
    aks = (KZ_X - 6, YER - 70)
    q1 = ona.mahalliy(aks[0] - 30, aks[1] + 4)
    q2 = (14, -40)
    ona.qol('ong', q1, {0: 'dam', 6: q1, 44: q1, 56: q2, 88: q2, 96: 'dam', 100: 'dam'})
    ona.gapir(10, 42, qadam=9).gapir(58, 88, qadam=9).qara(4, 2, {0: (4, 2), 48: (4, 2), 54: (2, 4), 100: (2, 4)}).kul(90, 99, kalit=False)
    bola.qara(4, 0, {0: (4, 0), 50: (4, 0), 56: (0, -2), 100: (0, -2)}).kul(60, 96)
    return s.svg(_kozgu_chiz(s, ona, bola) + gap(ona, -1, style=s.mayin((10, 44), (58, 90)))
                 + chaqna(s, [(KZ_X + 34, 150, 0.85)], 10, 44, kalit=True))


@sahna('q_kozgu', 3)
def q_kozgu_3():
    s = Sahna(6.4)
    ona, bola = _kozgu6(s)
    ona.kul(4, 26).ogiz(4, 26).qatlam('ogiz_o', (50, 74)).qatlam('qosh_baland', (50, 74))
    bola.kul(16, 40).ogiz(18, 38).qatlam('ogiz_o', (62, 86)).qatlam('qosh_baland', (62, 86))
    return s.svg(_kozgu_chiz(s, ona, bola) + chaqna(s, [(KZ_X + 30, 110, 0.8)], 10, 40, kalit=True))


# ---------------- j_navbat: Navbatma-navbat oʻyin ----------------

NV_M = (166, 190)          # qoʻldan qoʻlga oʻtadigan joy


def _navbat6(s):
    """Ona chapda tizzada; bola oʻngda yostiqqa suyanib oʻtiribdi."""
    ona = Ona(s, 78, k=1.08).qara(4, 2)
    bola = Chaqaloq(s, 236, k=1.0).qara(-3, 0)
    fon = soya(78, 58) + soya(236, 44) + yostiqcha(252, YER - 42, 74, 58, JAMIYAT)
    return ona, bola, fon


def _uzat(s, ona, bola, oraliqlar):
    """Oʻyinchoq qoʻldan qoʻlga: oraliqlar — [(kimdan, boshi, oxiri)], kimdan: 'ona' yoki 'bola'.
    Har oraliqda kimdan qoʻlini NV_M ga choʻzadi, ikkinchisi ham choʻzib oladi."""
    q_ona = ona.mahalliy(NV_M[0] - 9, NV_M[1] + 6)
    q_bola = bola.mahalliy(NV_M[0] + 9, NV_M[1] + 4)
    yo, yb = {0: 'dam'}, {0: 'dam'}
    egasi = []        # (kim, boshi, oxiri)
    kim = oraliqlar[0][0]
    t_old = 0
    for kimdan, a, b in oraliqlar:
        m = (a + b) / 2
        yo.update({a: 'dam', m - 4: q_ona, m + 4: q_ona, b: 'dam'})
        yb.update({a: 'dam', m - 4: q_bola, m + 4: q_bola, b: 'dam'})
        egasi.append((kimdan, t_old, m))
        t_old = m
        kim = 'bola' if kimdan == 'ona' else 'ona'
    egasi.append((kim, t_old, 100))
    yo[100], yb[100] = 'dam', 'dam'
    ona.qol('ong', 'dam', yo, tomon='past')
    bola.qol('ch', 'dam', yb, tomon='past')
    toy = _shiqildoq(0, 0, burchak=-20)
    nat = ''
    for kim, a, b in egasi:
        st = s.korin((a, b), kalit=(a <= 50 < b))
        if kim == 'ona':
            nat += f'<g {st}>{ona.kaftda("ong", toy, siljish=(9, -6))}</g>'
        else:
            nat += f'<g {st}>{bola.kaftda("ch", toy, siljish=(-9, -6))}</g>'
    return nat


@sahna('j_navbat', 1)
def j_navbat_1():
    s = Sahna(5.6)
    ona, bola, fon = _navbat6(s)
    toy = _uzat(s, ona, bola, [('ona', 14, 70)])
    ona.gapir(16, 40, qadam=8).kul(50, 96)
    bola.qara(-3, 1).qatlam('ogiz_o', (24, 40)).kul(56, 96)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + toy + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + gap(ona, 1, style=s.mayin((16, 42)), k=0.7) + chaqna(s, [(250, 120, 0.8)], 56, 80))


@sahna('j_navbat', 2)
def j_navbat_2():
    s = Sahna(5.6)
    ona, bola, fon = _navbat6(s)
    toy = _uzat(s, ona, bola, [('bola', 20, 76)])
    ona.gapir(10, 34, qadam=8).kul(54, 96)
    bola.kul(60, 96)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + toy + ona.qol_svg('ong') + bola.qol_svg('ch')
                 + gap(ona, 1, style=s.mayin((10, 36)), k=0.7) + yurak(120, 118, 1.0, s.suz(56, 92, dx=-4, dy=-20)))


@sahna('j_navbat', 3)
def j_navbat_3():
    s = Sahna(8)
    ona, bola, fon = _navbat6(s)
    toy = _uzat(s, ona, bola, [('ona', 4, 30), ('bola', 36, 62), ('ona', 68, 94)])
    ona.gapir(4, 16, qadam=6).gapir(36, 48, qadam=6).gapir(68, 80, qadam=6).kul(20, 34).kul(84, 98)
    bola.kul(22, 34).kul(84, 98)
    gaplar = gap(ona, 1, style=s.mayin((4, 18), (36, 50), (68, 82)), k=0.7)
    return s.svg(fon + ona.chiz(qolsiz=('ong',)) + bola.chiz(qolsiz=('ch',)) + toy + ona.qol_svg('ong') + bola.qol_svg('ch') + gaplar)


# ---------------- j_ism: Ismini ayt ----------------

def _ism_bola(s, x=214):
    bola = Chaqaloq(s, x, YER - 10, k=1.25, holat='qorinda')
    toy = kubik(x - 50, YER - 10, 24, AQL, 'doira')
    return bola, toshak(x + 8, 190) + toy


@sahna('j_ism', 1)
def j_ism_1():
    s = Sahna(6)
    ona = Ona(s, 70, k=1.02).qara(4, 2).gapir(30, 54, qadam=8)
    bola, fon = _ism_bola(s)
    bola.bosh(-8, {0: 6, 40: 6, 52: -8, 100: -8}).qara(-5, -1, {0: (-2, 3), 44: (-2, 3), 54: (-5, -1), 100: (-5, -1)}).qis(80)
    bola.qol('ch', 'dam', {0: (-20, -6), 10: (-24, -8), 20: (-20, -6), 30: (-24, -8), 40: 'dam', 100: 'dam'})
    return s.svg(soya(70, 56) + fon + ona.chiz() + bola.chiz() + gap(ona, 1, style=s.mayin((30, 56)))
                 + chaqna(s, [(bola.yuz_sahnada('tepa')[0] + 26, 150, 0.8)], 54, 72))


@sahna('j_ism', 2)
def j_ism_2():
    s = Sahna(5.4)
    ona = Ona(s, 70, k=1.02).qara(4, 2).kul(20, 96).ogiz(24, 60)
    bola, fon = _ism_bola(s)
    bola.bosh(-8).qara(-5, -1).kul(30, 96)
    return s.svg(soya(70, 56) + fon + ona.chiz() + bola.chiz() + gap(ona, 1, style=s.mayin((24, 62)))
                 + yurak(144, 126, 1.1, s.suz(30, 80, dx=4, dy=-24)) + yurak(176, 110, 0.9, s.suz(50, 98, dx=6, dy=-20, kalit=False))
                 + chaqna(s, [(250, 150, 0.8), (110, 90, 0.8)], 30, 70, kalit=True))


@sahna('j_ism', 3)
def j_ism_3():
    s = Sahna(9)
    bola, fon = _ism_bola(s, x=168)
    pol = YER - 76
    joylar = [(50, YER, 0.88, (0, 30)), (288, YER, 0.88, (34, 64)), (252, pol + 6, 0.56, (68, 98))]
    nat = f'<rect class="fon" x="0" y="{pol}" width="{ENI}" height="{BOYI - pol}" fill="{SIYOH}" opacity="0.05"/>'
    for x, y, k, (a, b) in joylar:
        ona = Ona(s, x, y, k=k, holat='tik').qara(3 if x < 168 else -3, 2).gapir(a + 6, a + 18, qadam=6)
        ona.qol('ong' if x < 168 else 'ch', (31 if x < 168 else -31, -118), tomon='tashqi')
        ov = gap(ona, 1 if x < 168 else -1, style=s.mayin((a + 6, a + 22), kalit=(a == 0)), k=0.7)
        nat += f'<g {s.mayin((a, b), kalit=(a == 0), otish=3)}>{soya(x, 40 * k, 9 * k, y)}{ona.chiz()}{ov}</g>'
    bola.qara(-5, -1, {0: (-5, -1), 34: (-5, -1), 42: (5, -1), 68: (5, -1), 76: (4, -4), 100: (4, -4)})
    bola.bosh(-8, {0: -8, 34: -8, 42: 8, 68: 8, 76: 4, 96: 4, 100: -8})
    return s.svg(nat + fon + bola.chiz())
