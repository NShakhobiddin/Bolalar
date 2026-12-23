"""Yangi rasmlar: polaponning uch holati, polaponni quchgan bola, yoʻl manzaralari. Rang lugʻati quchoq.py dan."""
from quchoq import R, gul, shox, bola_boshi, koz, TERI, TERI2, BSOCH, BSOCH2
from jojo import defs, KOK
R['s']=dict(R['n'],kiyim='#F2A184',kiyim2='#DB7F62',naqsh='#FFF1E8',naqsh2='#B4523C',gul='#FBD27A',gul2='#E8AE3C',markaz='#8A5A2A')   # nastarin fonda shaftoli koʻylak
def polapon(p,h):
    tana='<path d="M110 28C152 28 170 58 172 92C174 116 184 130 180 154C176 182 146 194 110 194C74 194 44 182 40 154C36 130 46 116 48 92C50 58 68 28 110 28Z" fill="url(#%st)"/><ellipse cx="110" cy="158" rx="42" ry="29" fill="#FFF0B8" opacity=".78"/><path d="M96 150l4 4 4-4M116 150l4 4 4-4M106 164l4 4 4-4" stroke="#F0C45A" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'%p
    yonoq=f'<ellipse cx="70" cy="102" rx="16" ry="11" fill="url(#{p}y)"/><ellipse cx="150" cy="102" rx="16" ry="11" fill="url(#{p}y)"/>'
    yumuq='<path d="M75 88Q85 77 95 88M125 88Q135 77 145 88" stroke="#33211B" stroke-width="4.6" fill="none" stroke-linecap="round"/>'
    ochiq='<circle cx="86" cy="86" r="7" fill="#33211B"/><circle cx="134" cy="86" r="7" fill="#33211B"/><circle cx="83.800" cy="83.500" r="2.300" fill="#FFF"/><circle cx="131.800" cy="83.500" r="2.300" fill="#FFF"/>'
    qiya='<circle cx="87" cy="87" r="7" fill="#33211B"/><circle cx="133" cy="87" r="7" fill="#33211B"/><circle cx="88.500" cy="90" r="2.300" fill="#FFF"/><circle cx="131.500" cy="90" r="2.300" fill="#FFF"/>'
    tum='<path d="M98 95Q110 84 122 95Q119 99 110 99.500Q101 99 98 95Z" fill="#F08A3C"/><path d="M100.500 98Q110 102 119.500 98Q116 109 110 109Q104 109 100.500 98Z" fill="#D86A28"/>'
    oyoq='<path d="M90 184V202M90 202l-10 3M90 202l9 3M130 184V202M130 202l-9 3M130 202l10 3" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/>'
    chap='<path d="M44 116C24 122 20 146 34 160C46 156 52 142 50 124Z" fill="#F3B437"/>'; ong='<path d="M176 116C196 122 200 146 186 160C174 156 168 142 170 124Z" fill="#F3B437"/>'
    soya='<ellipse cx="110" cy="207" rx="46" ry="6" fill="#3B2A55" opacity=".14"/>'; kok=KOK.format(110,34,1.05)
    if h=='quchoq':   # yurakchani bagʻriga bosgan
        yurak='<path d="M110 178C92 166 84 156 86 146C88 137 101 135 110 145C119 135 132 137 134 146C136 156 128 166 110 178Z" fill="#F08C7B"/><path d="M94 148Q96 142 102 143" stroke="#FFF" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>'
        q='<path d="M46 118C34 132 44 158 72 166C86 170 98 166 98 159C98 152 86 152 76 146C64 139 60 128 56 118Z" fill="#F3B437"/><path d="M174 118C186 132 176 158 148 166C134 170 122 166 122 159C122 152 134 152 144 146C156 139 160 128 164 118Z" fill="#F3B437"/>'
        return defs(p)+soya+oyoq+kok+tana.split('<path d="M96 150')[0]+yurak+q+yonoq+yumuq+tum
    if h=='burun':   # oʻng qanoti tumshugʻida
        q='<path d="M176 118C188 134 176 152 156 146C140 141 128 126 120 112C116 104 124 100 130 106C140 118 152 122 164 112Z" fill="#F3B437" stroke="#FFD25A" stroke-width="2"/>'
        return defs(p)+soya+oyoq+kok+chap+tana+yonoq+qiya+tum+q
    # yurish: bir oyogʻi koʻtarilgan, qanotlari muvozanatda
    o='<path d="M94 184L86 202M86 202l-11 2M86 202l8 5" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M130 182L146 193M146 193l12-4M146 193l10 6" stroke="#E8833A" stroke-width="6" stroke-linecap="round" fill="none"/>'
    q='<path d="M50 112C30 104 12 110 8 124C22 134 40 134 52 128ZM170 112C190 104 208 110 212 124C198 134 180 134 168 128Z" fill="#F3B437"/>'
    return defs(p)+'<ellipse cx="98" cy="209" rx="42" ry="5" fill="#3B2A55" opacity=".14"/>'+f'<g transform="rotate(5 110 200)">{o}{kok}{q}{tana}{yonoq}{ochiq}{tum}</g>'
def bola_ochiq(pre,tr=''):
    s=bola_boshi(pre,tr); a=koz(126,247,10.5,'#43241D',.9,3)+koz(176,247,10.5,'#43241D',.9,-3); assert a in s
    k=''.join(f'<ellipse cx="{x}" cy="248" rx="7.400" ry="8.400" fill="#3A221C"/><circle cx="{x-2.4}" cy="245" r="2.700" fill="#FFF"/>' for x in (126,176))
    s=s.replace(a,k); g='<path d="M138 273Q151 286 164 273" stroke="#C4574F" stroke-width="3" fill="none" stroke-linecap="round"/>'; assert g in s
    return s.replace(g,'<path d="M137 270Q151 275 165 270C164 283 158 289 151 289C144 289 138 283 137 270Z" fill="#B9473F"/><path d="M144 285Q151 280 158 285Q155 289 151 289Q147 289 144 285Z" fill="#F29A8E"/>')
def bagrida(p,pre):
    """Oʻtirgan bola polaponni bagʻriga bosgan. 300x330."""
    c=R[p]; d=f'<defs><radialGradient id="{pre}y"><stop offset="0" stop-color="#EE7E6A" stop-opacity=".62"/><stop offset="1" stop-color="#EE7E6A" stop-opacity="0"/></radialGradient><linearGradient id="{pre}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAD6BC"/><stop offset="1" stop-color="{TERI}"/></linearGradient><linearGradient id="{pre}k" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["kiyim"]}"/><stop offset="1" stop-color="{c["kiyim2"]}"/></linearGradient></defs>'
    s=d+'<ellipse cx="150" cy="312" rx="112" ry="11" fill="#3B2A55" opacity=".13"/>'
    s+=f'<path d="M92 170C76 206 70 252 80 290C96 312 204 312 220 290C230 252 224 206 208 170C190 152 110 152 92 170Z" fill="url(#{pre}k)"/><path d="M116 162Q150 186 184 162" stroke="{c["naqsh"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    for t in (-1,1): s+=f'<g transform="translate(150 0) scale({t} 1)"><path d="M58 262C84 262 104 272 112 284" stroke="url(#{pre}k)" stroke-width="42" fill="none" stroke-linecap="round"/><ellipse cx="118" cy="284" rx="19" ry="25" fill="{TERI}" transform="rotate(-18 118 284)"/><path d="M110 268Q114 262 120 262" stroke="{TERI2}" stroke-width="2.4" fill="none" stroke-linecap="round"/><ellipse cx="119" cy="289" rx="9" ry="12" fill="{TERI2}" opacity=".5" transform="rotate(-18 119 289)"/></g>'
    s+=f'<g transform="translate(-1 -112)">{bola_ochiq(pre,"rotate(-5 150 240)")}</g>'
    s+=f'<g transform="translate(84 172) scale(.6)">{polapon(pre+"j","quchoq").split("<path d=\"M110 178C92")[0]}<ellipse cx="70" cy="102" rx="16" ry="11" fill="url(#{pre}jy)"/><ellipse cx="150" cy="102" rx="16" ry="11" fill="url(#{pre}jy)"/><path d="M75 88Q85 77 95 88M125 88Q135 77 145 88" stroke="#33211B" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M98 95Q110 84 122 95Q119 99 110 99.500Q101 99 98 95Z" fill="#F08A3C"/><path d="M100.500 98Q110 102 119.500 98Q116 109 110 109Q104 109 100.500 98Z" fill="#D86A28"/></g>'
    for t in (-1,1): s+=f'<g transform="translate(150 0) scale({t} 1)"><path d="M62 190C84 214 78 246 40 258" stroke="{c["kiyim2"]}" stroke-width="35" fill="none" stroke-linecap="round"/><path d="M61 189C82 213 76 244 40 256" stroke="{c["kiyim"]}" stroke-width="31" fill="none" stroke-linecap="round"/><path d="M44 240C30 238 14 244 12 254C10 266 26 274 44 271Z" fill="{TERI}"/><path d="M45 239L44 273" stroke="{c["naqsh"]}" stroke-width="5" stroke-linecap="round"/></g>'
    return s
def daraxt(x,y,h,c,c2): return f'<path d="M{x} {y}V{y-h*.55:.0f}" stroke="#A98BD8" stroke-width="{h*.07:.1f}" stroke-linecap="round"/><ellipse cx="{x}" cy="{y-h*.66:.0f}" rx="{h*.29:.0f}" ry="{h*.36:.0f}" fill="{c}"/><path d="M{x} {y-h*.4:.0f}V{y-h*.78:.0f}M{x} {y-h*.52:.0f}l{h*.1:.0f} {-h*.1:.0f}M{x} {y-h*.6:.0f}l{-h*.1:.0f} {-h*.1:.0f}" stroke="{c2}" stroke-width="{max(1.6,h*.03):.1f}" stroke-linecap="round" fill="none"/>'
def bulut(x,y,k): return f'<path d="M0 0C-14 0-16-18-2-20C0-36 26-38 32-24C44-30 58-20 54-8C54-2 50 0 46 0Z" fill="#FFFFFF" opacity=".75" transform="translate({x} {y}) scale({k})"/>'
def manzara(yol,h,daraxtlar,gullar,tepa):
    s=f'<defs><linearGradient id="yo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3EBFF"/><stop offset="1" stop-color="#E4D4FD"/></linearGradient></defs><rect width="390" height="{h}" fill="url(#yo)"/>'
    s+=bulut(30,tepa-26,.9)+bulut(286,tepa-6,.75)
    s+=f'<path d="M0 {tepa+46}Q70 {tepa-10} 150 {tepa+26}T300 {tepa+10}T390 {tepa+34}V{h}H0Z" fill="#DCC8FB"/><path d="M0 {tepa+150}Q100 {tepa+90} 210 {tepa+136}T390 {tepa+118}V{h}H0Z" fill="#D2EADB"/><path d="M0 {tepa+290}Q120 {tepa+236} 230 {tepa+280}T390 {tepa+256}V{h}H0Z" fill="#C4E2D0"/><path d="M0 {tepa+420}Q90 {tepa+372} 200 {tepa+412}T390 {tepa+392}V{h}H0Z" fill="#B7D9C5"/>'
    s+=''.join(daraxt(*t) for t in daraxtlar)
    s+=f'<path d="{yol}" stroke="#B69BE0" stroke-opacity=".35" stroke-width="56" fill="none" stroke-linecap="round" transform="translate(0 5)"/><path d="{yol}" stroke="#FFFBF4" stroke-width="50" fill="none" stroke-linecap="round"/><path d="{yol}" stroke="#E6D8C6" stroke-width="3" fill="none" stroke-linecap="round" stroke-dasharray="2 15"/>'
    return s+''.join(gul(x,y,r,c,c2,'#8A4A3A',b) for x,y,r,c,c2,b in gullar)
