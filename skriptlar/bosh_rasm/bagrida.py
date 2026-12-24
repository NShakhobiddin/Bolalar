"""Oʻtirgan bola polaponni bagʻriga bosgan (300x330)."""
from .quchoq import R, bola_boshi, koz, TERI, TERI2
from .polapon import KOK, defs, polapon
def bola_ochiq(pre,tr=''):
    s=bola_boshi(pre,tr); a=koz(126,247,10.5,'#43241D',.9,3)+koz(176,247,10.5,'#43241D',.9,-3); assert a in s
    k=''.join(f'<ellipse cx="{x}" cy="248" rx="7.400" ry="8.400" fill="#3A221C"/><circle cx="{x-2.4}" cy="245" r="2.700" fill="#FFF"/>' for x in (126,176))
    s=s.replace(a,k); g='<path d="M138 273Q151 286 164 273" stroke="#C4574F" stroke-width="3" fill="none" stroke-linecap="round"/>'; assert g in s
    return s.replace(g,'<path d="M137 270Q151 275 165 270C164 283 158 289 151 289C144 289 138 283 137 270Z" fill="#B9473F"/><path d="M144 285Q151 280 158 285Q155 289 151 289Q147 289 144 285Z" fill="#F29A8E"/>')
def bagrida(pre='b'):
    """Oʻtirgan bola polaponni bagʻriga bosgan. 300x330."""
    c=R; d=f'<defs><radialGradient id="{pre}y"><stop offset="0" stop-color="#EE7E6A" stop-opacity=".62"/><stop offset="1" stop-color="#EE7E6A" stop-opacity="0"/></radialGradient><linearGradient id="{pre}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAD6BC"/><stop offset="1" stop-color="{TERI}"/></linearGradient><linearGradient id="{pre}k" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["kiyim"]}"/><stop offset="1" stop-color="{c["kiyim2"]}"/></linearGradient></defs>'
    s=d+'<ellipse cx="150" cy="312" rx="112" ry="11" fill="#3B2A55" opacity=".13"/>'
    s+=f'<path d="M92 170C76 206 70 252 80 290C96 312 204 312 220 290C230 252 224 206 208 170C190 152 110 152 92 170Z" fill="url(#{pre}k)"/><path d="M116 162Q150 186 184 162" stroke="{c["naqsh"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    for t in (-1,1): s+=f'<g transform="translate(150 0) scale({t} 1)"><path d="M58 262C84 262 104 272 112 284" stroke="url(#{pre}k)" stroke-width="42" fill="none" stroke-linecap="round"/><ellipse cx="118" cy="284" rx="19" ry="25" fill="{TERI}" transform="rotate(-18 118 284)"/><path d="M110 268Q114 262 120 262" stroke="{TERI2}" stroke-width="2.4" fill="none" stroke-linecap="round"/><ellipse cx="119" cy="289" rx="9" ry="12" fill="{TERI2}" opacity=".5" transform="rotate(-18 119 289)"/></g>'
    s+=f'<g transform="translate(-1 -112)">{bola_ochiq(pre,"rotate(-5 150 240)")}</g>'
    s+=f'<g transform="translate(84 172) scale(.6)">{polapon(pre+"j","quchoq").split("<path d=\"M110 178C92")[0]}<ellipse cx="70" cy="102" rx="16" ry="11" fill="url(#{pre}jy)"/><ellipse cx="150" cy="102" rx="16" ry="11" fill="url(#{pre}jy)"/><path d="M75 88Q85 77 95 88M125 88Q135 77 145 88" stroke="#33211B" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M98 95Q110 84 122 95Q119 99 110 99.500Q101 99 98 95Z" fill="#F08A3C"/><path d="M100.500 98Q110 102 119.500 98Q116 109 110 109Q104 109 100.500 98Z" fill="#D86A28"/></g>'
    for t in (-1,1): s+=f'<g transform="translate(150 0) scale({t} 1)"><path d="M62 190C84 214 78 246 40 258" stroke="{c["kiyim2"]}" stroke-width="35" fill="none" stroke-linecap="round"/><path d="M61 189C82 213 76 244 40 256" stroke="{c["kiyim"]}" stroke-width="31" fill="none" stroke-linecap="round"/><path d="M44 240C30 238 14 244 12 254C10 266 26 274 44 271Z" fill="{TERI}"/><path d="M45 239L44 273" stroke="{c["naqsh"]}" stroke-width="5" stroke-linecap="round"/></g>'
    return s
