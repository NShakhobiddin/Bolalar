"""Bolaning holat yuzlari (9-toʻplam): ilovadagi bola yuzi (dizayn/rasmlar/bola.svg) asosida, ifodasi har xil."""
import os, re
ILDIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')
S=open(os.path.join(ILDIZ,'dizayn/rasmlar/bola.svg'),encoding='utf-8').read()
K='stroke-linecap="round" stroke-linejoin="round" fill="none"'
QORA='#43241D'
def koz(x,y,qx=0,qy=0,yarim=False):
    ust=f'<path d="M-11 -5Q0 -15.500 11 -5" stroke="{QORA}" stroke-width="2.800" {K}/>'
    q=f'<g class="q"><ellipse rx="8.600" ry="10.400" fill="{QORA}"/><circle cx="-2.800" cy="-3.600" r="3.300" fill="#FFF"/><circle cx="3.200" cy="3.800" r="1.600" fill="#FFF" opacity=".85"/></g>'
    p='<path d="M-9.500 -11Q0 -14 9.500 -11V-2Q0 -5.500 -9.500 -2Z" fill="#F8D0B5"/><path d="M-11 -2Q0 -5.500 11 -2" stroke="#43241D" stroke-width="2.800" '+K+'/>' if yarim else ''
    return f'<g transform="translate({x} {y})"><g transform="translate({qx} {qy})">{q}</g>{p or ust}</g>'
yumuq=lambda x,y,b=1: f'<path d="M{x-10.5} {y+3*b}Q{x} {y-9*b} {x+10.5} {y+3*b}" stroke="{QORA}" stroke-width="3" {K}/>'
qosh=lambda a,b,c,d,e,f: f'<path d="M{114} {a}Q124 {b} 134 {c}M168 {d}Q178 {e} 188 {f}" stroke="#94604A" stroke-width="3" {K}/>'
BUR=f'<path d="M146 259Q151 264 156 259" stroke="#D98F70" stroke-width="2.600" {K}/>'
def og(d,t='#8E3A3A'): return f'<path d="{d}" fill="{t}"/>'
KULGI=og('M132 270Q151 276 170 270Q167 293 151 293Q135 293 132 270Z')+'<path d="M140 287Q151 278 162 287Q157 293 151 293Q145 293 140 287Z" fill="#E98B86"/><path d="M145 272.500h12v3.500q-6 2-12 0z" fill="#FFF"/>'
chiz=lambda d,w=3: f'<path d="{d}" stroke="#C4574F" stroke-width="{w}" {K}/>'
tomchi=lambda x,y,c='#9CC7EE': f'<path class="tom" d="M{x} {y}c-5 7 -6 9.500 -6 12.500a6 6 0 0 0 12 0c0 -3 -1 -5.500 -6 -12.500z" fill="{c}"/>'
IF={
 'oddiy': koz(126,247)+koz(176,247)+qosh(230,225,229,229,225,230)+BUR+chiz('M137 273Q151 287 165 273'),
 'kulgi': yumuq(126,248)+yumuq(176,248)+qosh(228,222,227,227,222,228)+BUR+KULGI,
 'qiziq': koz(126,247,1.5,-1)+koz(176,247,1.5,-1)+qosh(226,219,226,226,219,226)+BUR+'<ellipse cx="151" cy="278" rx="6.500" ry="7.500" fill="#8E3A3A"/>',
 'tortin': koz(126,248,3,2)+koz(176,248,3,2)+qosh(231,225,222,222,225,231)+BUR+chiz('M141 279Q151 272 161 279'),
 'yigi': yumuq(126,249,-.8)+yumuq(176,249,-.8)+qosh(233,227,223,223,227,233)+BUR+og('M133 290Q135 271 151 271Q167 271 169 290Q160 284 151 284Q142 284 133 290Z')+tomchi(112,256)+tomchi(191,256),
 'isitma': koz(126,249,0,2,True)+koz(176,249,0,2,True)+qosh(233,228,226,226,228,233)+BUR+chiz('M139 277Q145 273 151 277Q157 281 163 277')
   +'<ellipse cx="112" cy="266" rx="25" ry="20" class="y"/><ellipse cx="190" cy="266" rx="25" ry="20" class="y"/><ellipse cx="112" cy="266" rx="22" ry="17" class="y"/><ellipse cx="190" cy="266" rx="22" ry="17" class="y"/>'
   +'<g transform="translate(196 176) rotate(28)"><rect x="-7" y="-26" width="14" height="50" rx="7" fill="#FFF"/><circle cy="24" r="10" fill="#FFF"/><circle cy="24" r="6.500" fill="#D2453A"/><rect x="-2.500" y="-12" width="5" height="34" rx="2.500" fill="#D2453A"/></g>',
 'tish': koz(126,247)+koz(176,247)+qosh(231,226,224,224,226,231)+BUR+og('M134 271Q151 267 168 271Q166 288 151 288Q136 288 134 271Z')+'<path d="M146 288v-7q5 -3 10 0v7z" fill="#FFF"/>'
   +'<path d="M166 284c2 6 3 9 3 11.500a4 4 0 0 1 -8 0c0 -2.500 2 -6 5 -11.500z" fill="#BFDDF5"/>'
   +'<g transform="translate(192 300)"><circle r="19" fill="none" stroke="#8FC7A6" stroke-width="10"/><circle cx="-13" cy="-14" r="6" fill="#B7E0C8"/><circle cx="14" cy="-13" r="6" fill="#B7E0C8"/></g>',
 'ovqat': koz(126,247,-3,1)+koz(176,247,-3,1)+qosh(226,224,230,230,224,226)+BUR+chiz('M142 276H160',3.4)
   +'<g transform="translate(208 286) rotate(-14)"><rect x="4" y="-3.500" width="52" height="7" rx="3.500" fill="#B79BEA"/><ellipse rx="17" ry="11" fill="#C9B4F2"/><path d="M-13 -3Q-8 -15 1 -12Q10 -14 13 -3Q0 3 -13 -3Z" fill="#F2B45C"/></g>',
}
def yuz(nom,pir=True):
    # koʻz, qosh, burun va ogʻiz olib tashlanadi, oʻrniga ifoda qoʻyiladi
    t=re.sub(r'<g transform="translate\(126 247\).*?(?=<g class="j-ogil">)','@@',S,flags=re.S); assert '@@' in t
    t=t.replace('@@',IF[nom]).replace('viewBox="55 144 192 192"','viewBox="47 140 208 208"')
    st='.q{animation:q 5s infinite}@keyframes q{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}.tom{animation:t 2.4s infinite ease-in}@keyframes t{0%{transform:translateY(-3px);opacity:0}20%{opacity:1}80%{opacity:1}100%{transform:translateY(20px);opacity:0}}@media (prefers-reduced-motion:reduce){.q,.tom{animation:none}}'
    return t.replace('/*k*/',st+'/*k*/',1)
if __name__=='__main__':
    import sys
    for n in IF: open(f'{sys.argv[1]}/yuz-{n}.svg','w',encoding='utf-8').write(yuz(n))
