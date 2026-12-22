from yasa import PR; from rasm import yangila, P; import re
PAL={'#7CC2B4':'#C4475A','#FFC21A':'#F5B546','#F4C9A6':'#EDB98F','#FFF0BF':'#FCE8C8','#FF9A8B':'#E98973','#E66F8A':'#C94A5E','#FF4A3D':'#C9402F','#6495E6':'#4A78B8','#D8E9E1':'#D9A07C','#34A59A':'#3C8C86','#9AB7E4':'#8FB4D6','#E1E6EF':'#EAF0F4'}
RM='<style>@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>'
def ich(nom,x,y,w,pal=PAL,ink='#4A2A33',soch='#33202B',pre=None,**k):
    t=yangila(nom,pal,ink,soch,pre=pre or nom.replace('-','_'),**k); h=w*290/330
    return re.sub(r'<svg [^>]*>',f'<svg x="{x}" y="{y}" width="{w}" height="{h:.1f}" viewBox="0 0 330 290" overflow="visible">',t,count=1)
def terak(x,y,h,c): return f'<ellipse cx="{x}" cy="{y-h/2}" rx="{h*.095:.1f}" ry="{h/2}" fill="{c}"/><rect x="{x-1.5}" y="{y-h*.2}" width="3" height="{h*.24}" fill="{c}"/>'
def gilam(y,c1,c2,c3,x0=22,x1=368):
    s=f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="16" fill="{c1}"/>'; n=14; w=(x1-x0)/n
    for i in range(n): a=x0+i*w; s+=f'<path d="M{a:.1f} {y+16} L{a+w/2:.1f} {y+3} L{a+w:.1f} {y+16} Z" fill="{c2}"/><path d="M{a+w*.28:.1f} {y+16} L{a+w/2:.1f} {y+8.5} L{a+w*.72:.1f} {y+16} Z" fill="{c3}"/>'
    return s
V={'tong':('a_3t-1',52,('#F0B9AE','#DE9A98','#7C9A83','#5E7F6C','#A85A45','#8C4636')),
'tush':('a_nomla-4',34,('#A4CBE0','#82B0CE','#5C9A78','#417F63','#B0614A','#944C3A')),
'sayr':('t_zina-1',0,('#EFC873','#DDAE5B','#7FA05A','#5F8646','#B0614A','#944C3A')),
'oqshom':('a_burun-2',58,('#C9707F','#9E5578','#5C4470','#48345E','#7E3F4E','#66313F')),
'uyqu':('a_kitob12-2',40,('#2E3B7A','#263169','#1D2756','#182049','#5B3350','#472640'))}
for k,(nom,dx,(t1,t2,d1,d2,s1,s2)) in V.items():
    W,H=390,360
    b=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{RM}'
    b+=f'<path d="M0 190 L52 120 L84 150 L128 84 L166 134 L196 108 L246 172 L286 128 L330 176 L390 138 L390 260 L0 260 Z" fill="{t1}"/>'
    b+=f'<path d="M0 224 L46 178 L92 210 L150 164 L204 214 L262 182 L312 220 L352 192 L390 216 L390 270 L0 270 Z" fill="{t2}"/>'
    for x,h in ((18,92),(38,116),(57,84),(338,104),(358,128),(379,96)): b+=terak(x,268,h,d1)
    b+=f'<path d="M0 252 Q90 232 200 246 T390 244 L390 360 L0 360 Z" fill="{d1}"/><path d="M0 286 Q120 268 240 282 T390 278 L390 360 L0 360 Z" fill="{d2}"/>'
    b+=f'<rect x="22" y="316" width="346" height="44" fill="{s1}"/>'+gilam(316,s2,'#F2B84B' if k!='uyqu' else '#A9743F','#FFF1DC' if k!='uyqu' else '#D9B98C')
    b+=ich(nom,28+dx*.1 if k!='sayr' else 34,42 if k!='sayr' else 46,330)
    if k=='uyqu':
        for x,y,r in ((60,24,1.6),(130,50,1.2),(212,20,1.8),(300,52,1.3),(350,18,1.6),(92,78,1.1)): b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF1C9"/>'
    b+='</svg>'; open(PR+f'img/kun-{k}.svg','w').write(b)

def manzara(k,qosh='',supa=True):
    nom,dx,(t1,t2,d1,d2,s1,s2)=V[k]; W,H=390,360
    b=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{RM}'
    b+=f'<path d="M0 190 L52 120 L84 150 L128 84 L166 134 L196 108 L246 172 L286 128 L330 176 L390 138 L390 260 L0 260 Z" fill="{t1}"/><path d="M0 224 L46 178 L92 210 L150 164 L204 214 L262 182 L312 220 L352 192 L390 216 L390 270 L0 270 Z" fill="{t2}"/>'
    for x,h in ((18,92),(38,116),(57,84),(338,104),(358,128),(379,96)): b+=terak(x,268,h,d1)
    b+=f'<path d="M0 252 Q90 232 200 246 T390 244 L390 360 L0 360 Z" fill="{d1}"/><path d="M0 286 Q120 268 240 282 T390 278 L390 360 L0 360 Z" fill="{d2}"/>'
    if supa: b+=f'<rect x="22" y="316" width="346" height="44" fill="{s1}"/>'+gilam(316,s2,'#F2B84B' if k!='uyqu' else '#A9743F','#FFF1DC' if k!='uyqu' else '#D9B98C')
    return b+qosh+'</svg>'
import os
for k,o,n in (('tong','a_3t',3),('tush','a_nomla',4),('sayr','t_zina',3),('oqshom','a_burun',3),('uyqu','a_kitob12',4)):
    for i in range(1,n+1):
        if os.path.exists(f'{P}{o}-{i}.svg'): open(PR+f'img/kun-{k}-{i}.svg','w').write(manzara(k,ich(f'{o}-{i}',30,42,330)))
        else: print('yoʻq',o,i)
open(PR+'img/kun-manzara.svg','w').write(manzara('tush',supa=False).replace('viewBox="0 0 390 360"','viewBox="0 78 390 220"'))
