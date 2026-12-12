"""Sahnalar roʻyxati: har oʻyin qadami qaysi funksiya bilan chizilishini saqlaydi."""

SAHNALAR = {}   # fayl nomi -> funksiya
QADAMLAR = {}   # oʻyin id -> {qadam raqami: fayl nomi}


def sahna(oyin, *qadamlar):
    """Dekorator: funksiya shu oʻyinning berilgan qadam(lar)i rasmini qaytaradi (SVG matni).
    Bir nechta qadam berilsa, ular bitta rasmni ishlatadi (masalan, maslahat qadami)."""
    def ora(f):
        nom = f'{oyin}-{qadamlar[0]}'
        assert nom not in SAHNALAR, f'{nom} ikki marta'
        SAHNALAR[nom] = f
        for q in qadamlar:
            assert q not in QADAMLAR.setdefault(oyin, {}), f'{oyin} {q}-qadam ikki marta'
            QADAMLAR[oyin][q] = nom
        return f
    return ora


def bogla(oyin, qadam, nom):
    """Qadamni boshqa (oldin chizilgan) rasmga bogʻlash."""
    assert nom in SAHNALAR, nom
    QADAMLAR.setdefault(oyin, {})[qadam] = nom
