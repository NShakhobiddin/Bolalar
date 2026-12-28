"""Xavfsiz uyqu: chaqaloq chalqancha, qattiq va tekis yotoqda, yonida yostiq ham, oʻyinchoq ham yoʻq (tepadan)."""
from ..oyin_rasm import asos
from ..oyin_rasm.asos import MUHIT, OQ, SIYOH, Sahna, uyqu
from ..oyin_rasm.joylashuv import yaqin
from ..oyin_rasm.uslub import yumshat


def chalqancha():
    s = Sahna(4.8)
    bola, _ = yaqin(s)
    bola.uxla()
    nafas = s.harakat('transform:none', {0: 'transform:none', 50: 'transform:scale(1.012)', 100: 'transform:none'})
    z = lambda a, b: s.harakat('opacity:1', {0: 'opacity:0', a: 'opacity:0', b: 'opacity:1', 92: 'opacity:1', 100: 'opacity:0'})
    yotoq = (f'<rect x="38" y="6" width="254" height="276" rx="34" fill="{MUHIT}" stroke="{SIYOH}" stroke-width="2"/>'
             f'<rect x="52" y="20" width="226" height="248" rx="24" fill="{OQ}"/>')
    asos.FON_TURI = 'yoq'
    return yumshat(s.svg(yotoq, f'<g {nafas}>{bola.chiz()}</g>', uyqu(232, 74, 1.5, z(8, 20)), uyqu(251, 52, 1.05, z(24, 36))))
