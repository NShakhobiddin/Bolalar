"""Bosh rasm: ona va bola quchoqda. Rang lugʻati bilan chaqiriladi, qora kontur yoʻq."""
R={'n':dict(kiyim='#A77BEA',kiyim2='#8B5BD6',naqsh='#F6EDFF',naqsh2='#5E35A8',bola='#FFF6EA',bola2='#F0DFCB',gul='#F2A48C',gul2='#E07F66',barg='#A9BBA4',barg2='#8BA287',markaz='#8A4A3A'),
   'i':dict(kiyim='#E58A66',kiyim2='#CC6E4C',naqsh='#FFF1DC',naqsh2='#9C4630',bola='#F6FAF4',bola2='#D5E6DB',gul='#F6C453',gul2='#E3A62B',barg='#9FBF9E',barg2='#7FA684',markaz='#8A5A2A')}
SOCH,SOCH2,SOCH3='#4A2A22','#38201A','#6E4232'
TERI,TERI2='#F6CBAE','#EBB292'
BSOCH,BSOCH2='#6B3F2C','#824F37'
def gul(x,y,r,c,c2,m,b=0):
    s=f'<g transform="translate({x} {y}) rotate({b})">'
    for i in range(5): s+=f'<path d="M0 0C{-r*.62:.1f} {-r*.35:.1f} {-r*.58:.1f} {-r*1.02:.1f} {-r*.1:.1f} {-r:.1f}Q0 {-r*.86:.1f} {r*.1:.1f} {-r:.1f}C{r*.58:.1f} {-r*1.02:.1f} {r*.62:.1f} {-r*.35:.1f} 0 0Z" fill="{c}" transform="rotate({i*72})"/><path d="M0 {-r*.2:.1f}V{-r*.55:.1f}" stroke="{c2}" stroke-width="{r*.06:.2f}" stroke-linecap="round" transform="rotate({i*72})"/>'
    s+=f'<circle r="{r*.17:.1f}" fill="{m}"/>'
    for i in range(5): s+=f'<circle cx="0" cy="{-r*.33:.1f}" r="{r*.045:.2f}" fill="{m}" transform="rotate({36+i*72})"/>'
    return s+'</g>'
def shox(x,y,h,c,c2,b=0,n=5):
    s=f'<g transform="translate({x} {y}) rotate({b})"><path d="M0 0Q{h*.06:.1f} {-h*.5:.1f} 0 {-h}" stroke="{c2}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    for i in range(n):
        yy=-h*(.16+.17*i); L=h*(.30-.03*i)
        for t in (-1,1): s+=f'<path d="M0 0C{L*.3:.1f} {-L*.42:.1f} {L*.8:.1f} {-L*.36:.1f} {L:.1f} 0C{L*.7:.1f} {L*.2:.1f} {L*.28:.1f} {L*.2:.1f} 0 0Z" fill="{c if t>0 else c2}" transform="translate({h*.03:.1f} {yy:.1f}) scale({t} 1) rotate(-46)"/>'
    return s+f'<path d="M0 0C{-h*.07:.1f} {-h*.08:.1f} {-h*.05:.1f} {-h*.18:.1f} 0 {-h*.24:.1f}C{h*.05:.1f} {-h*.18:.1f} {h*.07:.1f} {-h*.08:.1f} 0 0Z" fill="{c}" transform="translate(0 {-h*.96:.1f})"/></g>'
def koz(x,y,w,c,k=1,b=0):
    s=f'<g transform="translate({x} {y}) rotate({b})"><path d="M{-w} 0Q0 {w*.75:.1f} {w} 0" stroke="{c}" stroke-width="{2.6*k}" fill="none" stroke-linecap="round"/>'
    for t,dx,dy in ((-.72,-2.6,3.2),(-.25,-1.2,4.4),(.3,1.2,4.4),(.75,2.8,3.2)):
        yy=w*.375*(1-t*t); s+=f'<path d="M{t*w:.1f} {yy:.1f}l{dx*k:.1f} {dy*k:.1f}" stroke="{c}" stroke-width="{1.7*k:.1f}" stroke-linecap="round"/>'
    return s+'</g>'
def ikat(pid,c,n1,n2):
    # abr naqshi: chetlari pogʻonali romb
    return f'<pattern id="{pid}" width="56" height="74" patternUnits="userSpaceOnUse" patternTransform="rotate(8)"><rect width="56" height="74" fill="{c}"/>'+''.join(f'<g transform="translate({x} {y})"><path d="M0-25l4 6-1 3 5 5-1 4 4 7-4 7 1 4-5 5 1 3-4 6-4-6 1-3-5-5 1-4-4-7 4-7-1-4 5-5-1-3z" fill="{n1}" opacity=".5"/><path d="M0-13l3 5 0 3 3 5-3 5 0 3-3 5-3-5 0-3-3-5 3-5 0-3z" fill="{n2}" opacity=".75"/><path d="M0-4l2.4 4L0 4l-2.4-4z" fill="{n1}"/></g>' for x,y in ((14,18.5),(42,55.5),(14,92.5),(42,-18.5)))+'</pattern>'
def bola_boshi(pre,tr='translate(-1 -3) rotate(13 150 240)'):
    o=[]; a=o.append
    a(f'<g transform="{tr}">')
    a(f'<ellipse cx="91" cy="252" rx="11" ry="14" fill="{TERI2}"/><ellipse cx="93" cy="252" rx="6" ry="8" fill="{TERI}"/>')
    a(f'<path d="M92 236C92 200 118 180 151 180C184 180 210 200 210 236C210 276 186 300 151 300C116 300 92 276 92 236Z" fill="url(#{pre}t)"/>')
    a(f'<ellipse cx="112" cy="266" rx="17" ry="14" fill="url(#{pre}y)"/><ellipse cx="190" cy="266" rx="17" ry="14" fill="url(#{pre}y)"/>')
    a(koz(126,247,10.5,'#43241D',.9,3)+koz(176,247,10.5,'#43241D',.9,-3))
    a(f'<path d="M115 230Q124 225 133 229M169 229Q178 225 187 230" stroke="{BSOCH2}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
    a(f'<path d="M146 258Q151 263 156 258" stroke="#D98F70" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M138 273Q151 286 164 273" stroke="#C4574F" stroke-width="3" fill="none" stroke-linecap="round"/>')
    a(f'<path d="M89 240C84 192 114 164 154 166C194 166 220 196 213 240C208 224 200 214 188 208C176 216 150 216 138 204C128 216 100 216 89 240Z" fill="{BSOCH}"/><path d="M150 168C146 152 158 144 168 150C160 152 158 160 162 168Z" fill="{BSOCH}"/><path d="M106 200C114 186 130 178 146 178M170 180C186 184 198 194 203 208" stroke="{BSOCH2}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    a('</g>'); return ''.join(o)
def portret(p,pre):
    c=R[p]
    return f'<defs><radialGradient id="{pre}y"><stop offset="0" stop-color="#EE7E6A" stop-opacity=".62"/><stop offset="1" stop-color="#EE7E6A" stop-opacity="0"/></radialGradient><linearGradient id="{pre}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAD6BC"/><stop offset="1" stop-color="{TERI}"/></linearGradient></defs><path d="M84 380C84 320 112 292 150 292C190 292 218 320 218 380Z" fill="{c["bola"]}"/><path d="M128 294Q151 312 174 294" stroke="{c["bola2"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'+bola_boshi(pre,'rotate(4 150 240)')
def quchoq(p,gullar=True,pre='q',soya=True):
    c=R[p]; o=[]
    a=o.append
    a(f'<defs>{ikat(pre+"k",c["kiyim"],c["naqsh"],c["naqsh2"])}<radialGradient id="{pre}y"><stop offset="0" stop-color="#EE7E6A" stop-opacity=".62"/><stop offset="1" stop-color="#EE7E6A" stop-opacity="0"/></radialGradient><linearGradient id="{pre}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{SOCH3}"/><stop offset=".5" stop-color="{SOCH}"/><stop offset="1" stop-color="{SOCH2}"/></linearGradient><linearGradient id="{pre}t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAD6BC"/><stop offset="1" stop-color="{TERI}"/></linearGradient><linearGradient id="{pre}b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bola"]}"/><stop offset="1" stop-color="{c["bola2"]}"/></linearGradient><linearGradient id="{pre}m" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["kiyim2"]}" stop-opacity="0"/><stop offset="1" stop-color="{c["kiyim2"]}" stop-opacity=".55"/></linearGradient></defs>')
    if gullar:
        a(shox(40,452,170,c['barg'],c['barg2'],-10)); a(shox(84,470,120,c['barg'],c['barg2'],-24,4)); a(shox(372,452,180,c['barg'],c['barg2'],12)); a(shox(338,474,120,c['barg'],c['barg2'],30,4))
    # orqa soch
    a('<g transform="translate(-14 15)">')
    a(f'<path d="M214 58C276 26 336 66 338 140C340 190 352 214 366 262C382 318 372 380 344 430C330 456 300 470 286 470L210 470C190 400 176 330 176 250C160 180 166 92 214 58Z" fill="url(#{pre}s)"/>')
    a(f'<path d="M322 132C326 200 352 250 352 320C352 366 340 400 322 436M306 120C308 196 332 250 330 330" stroke="{SOCH3}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".55"/>')
    a('</g>')
    # boʻyin va koʻylak
    a(f'<path d="M204 200L210 262C214 292 270 296 274 262L270 196Z" fill="{TERI2}"/>')
    d='M96 474C98 400 128 318 204 270C222 300 266 300 284 262C340 282 372 350 376 474Z'
    a(f'<path d="{d}" fill="url(#{pre}k)"/><path d="{d}" fill="url(#{pre}m)"/>')
    a(f'<path d="M203 270C222 302 268 302 285 262" stroke="{c["naqsh"]}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # ona boshi
    a('<g transform="translate(-14 15) rotate(-14 246 146)">')
    a(f'<ellipse cx="304" cy="152" rx="10" ry="15" fill="{TERI2}"/>')
    a(f'<path d="M190 128C188 84 214 62 246 62C282 62 304 88 302 130C300 176 280 214 247 215C214 214 192 172 190 128Z" fill="url(#{pre}t)"/>')
    a(f'<ellipse cx="212" cy="170" rx="19" ry="15" fill="url(#{pre}y)"/><ellipse cx="280" cy="170" rx="19" ry="15" fill="url(#{pre}y)"/>')
    a(koz(221,146,13,'#43241D',1,4)+koz(271,146,13,'#43241D',1,-4))
    a(f'<path d="M206 122Q219 113 233 119M260 119Q274 113 287 122" stroke="{SOCH}" stroke-width="3.6" fill="none" stroke-linecap="round"/>')
    a(f'<path d="M247 146C249 156 252 162 249 166Q246 169 242 167" stroke="#D98F70" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    a(f'<path d="M233 182Q247 196 262 181Q247 188 233 182Z" fill="#CC5A55" stroke="#CC5A55" stroke-width="2.6" stroke-linejoin="round"/>')
    # oldingi soch: oʻrtadan ajralgan
    a(f'<path d="M238 58C204 58 178 86 178 128C178 160 184 184 190 200C188 176 190 160 196 146C206 122 230 104 242 78C254 104 284 116 296 144C303 160 304 176 303 196C316 176 322 150 318 120C312 78 276 54 238 58Z" fill="url(#{pre}s)"/>')
    a(f'<path d="M232 72C212 82 194 104 190 134M252 72C276 82 300 104 306 138" stroke="{SOCH3}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/>')
    if gullar: a(gul(300,92,19,c['gul'],c['gul2'],c['markaz'],10)+gul(317,116,13,'#FFFFFF' if p=='i' else '#FBE3D9',c['gul2'],c['markaz'],40))
    a('</g>')
    # chap qoʻl (bola orqasidan) — barmoqlar oldinda keyin chiziladi
    # bola tanasi
    a(f'<path d="M104 306C84 340 78 400 96 440C108 462 204 466 222 440C236 400 226 330 196 296Z" fill="url(#{pre}b)"/>')
    a(f'<path d="M112 392Q152 408 214 384" stroke="{c["bola2"]}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # bola qoʻli ona boʻynida
    a(f'<path d="M176 326C200 316 222 300 238 276" stroke="{c["bola2"]}" stroke-width="42" fill="none" stroke-linecap="round"/><path d="M176 324C200 314 221 298 237 275" stroke="{c["bola"]}" stroke-width="37" fill="none" stroke-linecap="round"/>')
    a(f'<path d="M236 252C246 244 262 246 266 256C270 268 260 280 248 280C236 280 226 264 236 252Z" fill="{TERI}"/><path d="M252 247Q256 254 253 261M260 250Q263 256 260 263" stroke="{TERI2}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    # bola boshi
    a(bola_boshi(pre))
    # ona qoʻllari: oʻng bilak pastdan, chap kaft bola belida
    a(f'<path d="M346 344C380 420 346 452 286 450L196 446" stroke="{c["kiyim2"]}" stroke-width="66" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M346 342C378 418 344 449 286 447L198 443" stroke="url(#{pre}k)" stroke-width="61" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    a(f'<path d="M200 418C176 414 140 416 122 424C110 430 114 440 124 440C112 444 112 456 124 456C118 462 124 470 134 470L200 472Z" fill="{TERI}"/><path d="M126 440Q146 438 160 440M126 456Q146 454 160 456" stroke="{TERI2}" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M200 413V474" stroke="{c["naqsh"]}" stroke-width="5"/>')
    a(f'<path d="M82 352C70 344 74 332 86 336L118 348C126 352 124 362 116 362C124 366 122 376 113 375C119 380 115 389 107 387C110 393 104 400 96 396C84 392 76 372 82 352Z" fill="{TERI}"/><path d="M116 362L100 358M113 375L98 371M107 387L96 382" stroke="{TERI2}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    if gullar: a(gul(58,440,34,c['gul'],c['gul2'],c['markaz'],-8)+gul(356,446,30,c['gul'],c['gul2'],c['markaz'],14)+gul(28,330,18,c['gul'],c['gul2'],c['markaz'],20)+gul(384,330,16,c['gul'],c['gul2'],c['markaz'],-20))
    return ''.join(o)
