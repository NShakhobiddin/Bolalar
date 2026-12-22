from yasa import *; from rasm import yangila; import math
F='family=Alegreya:ital,wght@0,500;0,700;0,800;1,500'
PAL={'#7CC2B4':'#D9573F','#FFC21A':'#F7C262','#F4C9A6':'#EFBE98','#FFF0BF':'#FFF3DC','#FF9A8B':'#E58D78','#E66F8A':'#C9485A','#FF4A3D':'#B93A2C','#6495E6':'#3F7F8C','#9AB7E4':'#8CC0C4','#E0793E':'#C9672F','#C0ACE3':'#B79CC4','#E6A3B0':'#E7A08F'}
D='''<defs><filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="5.5" flood-color="#081A22" flood-opacity=".42"/></filter><filter id="k" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="2.6" flood-color="#081A22" flood-opacity=".38"/></filter><filter id="q" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .05  0 0 0 0 .1  0 0 0 0 .13  0 0 0 .9 -.42"/></filter></defs>'''
def ich(nom,x,y,w,f='s'):
    t=yangila(nom,PAL,'#43282B','#2A2230',pre=nom.replace('-','_'),anim=False,soyasiz=True); h=w*290/330
    return f'<g filter="url(#{f})">'+re.sub(r'<svg [^>]*>',f'<svg x="{x}" y="{y}" width="{w}" height="{h:.1f}" viewBox="0 0 330 290" overflow="visible">',t,count=1)+'</g>'
def ravoq(cx,top,w,ost,c):   # sharqona ravoq teshigi boʻlgan varaq
    h=w*.62; l,r=cx-w/2,cx+w/2
    return f'<path filter="url(#s)" fill-rule="evenodd" fill="{c}" d="M-60 -60 H450 V{ost+80} H-60 Z M{l} {ost+90} V{top+h} C{l} {top+h*.45} {cx-w*.16} {top+h*.30} {cx} {top} C{cx+w*.16} {top+h*.30} {r} {top+h*.45} {r} {top+h} V{ost+90} Z"/>'
def barg(x,y,l,b,c,n=5):   # qogʻoz shox: poya va juft barglar
    s=f'<g transform="translate({x} {y}) rotate({b})" filter="url(#k)"><path d="M0 0 Q{l*.06} {-l*.5} 0 {-l}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    for i in range(n):
        yy=-l*(.22+.17*i); k=l*(.30-.035*i)
        for z in (-1,1): s+=f'<path d="M0 {yy:.1f} q{z*k*.35:.1f} {-k*.62:.1f} {z*k:.1f} {-k*.55:.1f} q{-z*k*.25:.1f} {k*.62:.1f} {-z*k:.1f} {k*.55:.1f} Z" fill="{c}"/>'
    return s+f'<path d="M0 {-l*.92} q{-l*.09} {-l*.12} 0 {-l*.24} q{l*.09} {l*.12} 0 {l*.24} Z" fill="{c}"/></g>'
def toʻlqin(y,a,c,seed=0,f='s'): 
    d=f'M-30 {y}'; x=-30; i=seed
    while x<420: x+=75; i+=1; d+=f' q37 {a if i%2 else -a} 75 {0}'
    return f'<path d="{d} V900 H-30 Z" fill="{c}" filter="url(#{f})"/>'
def varaq(nom,w,h,ich_): open(PR+f'img/{nom}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{D}{ich_}<rect width="{w}" height="{h}" filter="url(#q)" opacity=".20"/></svg>')
doira=lambda x,y,r,c,f='s': f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" filter="url(#{f})"/>'
def gul(x,y,r,c,m,n=7):
    return f'<g transform="translate({x} {y})" filter="url(#k)">'+''.join(f'<ellipse cx="0" cy="{-r*.62}" rx="{r*.26}" ry="{r*.42}" fill="{c}" transform="rotate({360/n*i:.1f})"/>' for i in range(n))+f'<circle r="{r*.27}" fill="{m}"/></g>'
# 1 muqova
c=['#0E3F4C','#17586A','#23788A','#4FA3AC','#9CCFCB']
varaq('kit-0',390,844,'<rect width="390" height="844" fill="#FFE1B8"/>'+doira(195,330,96,'#FFF3DC')+toʻlqin(560,-26,'#F2B56B')+toʻlqin(610,22,'#E68F55')+ich('a_kitob12-1',45,318,320)
 +ravoq(195,196,262,844,c[3])+ravoq(195,158,306,844,c[2])+ravoq(195,116,350,844,c[1])+barg(18,640,150,16,'#2F8C74')+barg(372,650,170,-14,'#2F8C74')+barg(52,700,120,30,'#F08A5D')+barg(340,706,120,-30,'#F7C262')
 +toʻlqin(640,18,c[0])+gul(40,640,34,'#F6E3C4','#E0633F')+gul(352,652,40,'#E0633F','#F7C262')+gul(318,626,22,'#F6E3C4','#E0633F'))
# ichki sahifalar: 390x590 rasm, ostida matn qogʻozi
def sahifa(n,fon,q1,q2,q3,rasm,pan,bezak=''):
    varaq(n,390,844,f'<rect width="390" height="844" fill="{fon}"/>'+bezak+toʻlqin(340,30,q1)+toʻlqin(420,-24,q2,1)+rasm+toʻlqin(556,16,pan,0))
sahifa('kit-1','#FFD08A','#F9B262','#F0954A','', ich('a_topib-3',14,206,376),'#FFF4E2',doira(92,150,64,'#FFF0D0')+doira(92,150,40,'#FFFFFF','k')+barg(372,330,210,-16,'#2F7F6E',6)+barg(330,356,150,-34,'#4F9E83')+barg(10,350,120,20,'#D9573F'))
sahifa('kit-2','#8CC8CC','#5FAAB1','#3E8792','', ich('a_burun-1',2,198,386),'#E9F6F4',doira(318,120,54,'#FFF0D0')+barg(14,340,200,14,'#1F5F68',6)+barg(58,360,130,34,'#F7C262')+barg(380,360,130,-18,'#D9573F'))
sahifa('kit-3','#F2A08A','#E2796A','#C95A55','', ich('a_burun-2',2,198,386),'#FFEFE9',doira(80,128,54,'#FFE1D4')+barg(376,340,210,-12,'#8E3546',6)+barg(330,362,130,-32,'#F7C262')+barg(8,360,140,18,'#3F7F8C'))
sahifa('kit-4','#B9CF8F','#93B46A','#6E9550','', ich('a_burun-3',2,198,386),'#F3F8E6',doira(196,104,54,'#FBFBE0')+barg(14,340,200,14,'#3F6B3A',6)+barg(380,346,190,-14,'#D9573F',6)+barg(336,366,110,-34,'#F7C262'))
sahifa('kit-5','#6C5B94','#57487E','#443768','', ich('q_nomla-1',20,196,368),'#EFEAF8',doira(300,112,56,'#FFE9B8')+f'<circle cx="322" cy="100" r="48" fill="#6C5B94"/>'+barg(12,340,190,14,'#362B55',6)+barg(378,350,160,-16,'#8E7BB8',6)+''.join(doira(x,y,3,'#FFE9B8','k') for x,y in ((60,70),(120,130),(190,60),(230,150),(40,170))))
# javon muqovalari
def muqova(n,fon,ich_): varaq(n,163,214,f'<rect width="163" height="214" fill="{fon}"/>'+ich_)
muqova('muq-bugun','#23788A',doira(82,104,46,'#FFE1B8','k')+doira(82,104,28,'#F7C262','k')+f'<g transform="translate(0 86) scale(.42)">{toʻlqin(130,26,"#17586A")}{toʻlqin(190,-22,"#0E3F4C")}</g>')
muqova('muq-oyin','#E2796A',f'<g transform="translate(-6 18)">{ich("a_burun-2",0,10,176,"k")}</g>'+f'<g transform="scale(.42)">{toʻlqin(430,18,"#C95A55")}</g>')
muqova('muq-savol','#6C5B94','<path filter="url(#k)" d="M58 84 a26 26 0 1 1 37 24 c-9 5-11 10-11 20" fill="none" stroke="#FFE9B8" stroke-width="15" stroke-linecap="round"/>'+doira(84,154,9,'#FFE9B8','k')+f'<g transform="scale(.42)">{toʻlqin(440,-18,"#443768")}</g>')
muqova('muq-ali','#93B46A',barg(82,176,120,0,'#3F6B3A',5)+gul(82,48,26,'#FFF3DC','#E0633F')+f'<g transform="scale(.42)">{toʻlqin(420,18,"#6E9550")}</g>')
# Ali: boʻy oʻlchagich
def chizgich():
    y=lambda sm: 530-sm*4.2
    s='<rect width="390" height="620" fill="#B9CF8F"/>'+toʻlqin(440,20,'#93B46A')
    s+=f'<rect x="34" y="92" width="92" height="450" rx="6" fill="#FFF6E2" filter="url(#s)"/><rect x="34" y="{y(84.2):.1f}" width="92" height="{y(74.1)-y(84.2):.1f}" fill="#F7C262"/>'
    for sm in range(0,105,2):
        L=34 if sm%10==0 else 20 if sm%10==5 else 11
        if y(sm)>98: s+=f'<rect x="{126-L}" y="{y(sm)-.8:.1f}" width="{L}" height="1.6" fill="#5B4632"/>'
        if sm%10==0 and y(sm)>98: s+=f'<text x="46" y="{y(sm)+6:.1f}" font-family="Georgia,serif" font-size="18" font-weight="700" fill="#5B4632">{sm}</text>'
    return s+toʻlqin(528,-14,'#6E9550')
t=yangila('a_nomla-3',PAL,'#43282B','#2A2230',pre='al',anim=False,soyasiz=True)
varaq('kit-ali',390,620,chizgich()+barg(372,540,170,-12,'#3F6B3A',6))
X='<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h5v14H4zM11 4h5v14h-5zM17.5 5l2.5 12"></path></svg>'
css='''
.ildiz{position:relative;width:390px;height:844px;overflow:hidden;box-sizing:border-box;font-family:'Alegreya',Georgia,serif;-webkit-font-smoothing:antialiased}
.rasm{position:absolute;left:0;top:0;width:390px;height:844px;display:block}
.matn{position:absolute;left:30px;right:30px;top:584px;margin:0;font-size:28px;line-height:32px;font-weight:700;text-wrap:balance;text-align:center}
.oyoq{position:absolute;left:0;right:0;bottom:0;height:78px;display:flex;align-items:center;justify-content:space-between;padding:0 14px 8px;box-sizing:border-box}
.tug{min-width:56px;height:52px;border:0;border-radius:26px;background:transparent;font-family:inherit;font-size:18px;font-weight:700;color:inherit;display:flex;align-items:center;justify-content:center;gap:8px;padding:0 16px;cursor:pointer}
.kitob{border:0;padding:0;background:transparent;font-family:inherit;text-align:left;color:#3A2A1E;cursor:pointer;width:163px}
.muqova{display:block;width:163px;height:214px;border-radius:4px 10px 10px 4px;box-shadow:0 14px 22px -8px rgba(30,20,10,.5),inset 6px 0 8px -4px rgba(0,0,0,.45)}
.h1{font-size:40px;line-height:42px;font-weight:800;margin:0;letter-spacing:-.3px;text-wrap:balance}
.p{font-size:20px;line-height:27px;font-weight:500;margin:0;text-wrap:pretty}
.h2{font-size:23px;line-height:28px;font-weight:800;margin:0}
'''
OLD='<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 4 7 7-7 7"></path></svg>'
ORT=OLD.replace('m8 4 7 7-7 7','m14 4-7 7 7 7')
tpl=f'''
<div class="ildiz">
<sc-if value="{{{{ bMuq }}}}" hint-placeholder-val="{{{{ true }}}}"><img class="rasm" src="./img/kit-0.svg" alt="Ona bola bilan kitob koʻryapti">
<div style="position: absolute; left: 24px; right: 24px; top: 34px; text-align: center; color: #FFF3DC"><h1 class="h1" style="font-size: 46px; line-height: 46px">Ali, 15 oylik</h1></div>
<div style="position: absolute; left: 24px; right: 24px; bottom: 24px; display: flex; flex-direction: column; gap: 6px; align-items: center; color: #FFF3DC"><p class="p" style="font-size: 21px">Bugungi kitob, 5 sahifa</p><div style="display: flex; gap: 10px; width: 100%; margin-top: 8px"><button class="tug" onClick="{{{{ javon }}}}" aria-label="Kitob javoni" style="background: #17586A; height: 60px; border-radius: 30px; width: 60px; padding: 0">{X}</button><button class="tug" onClick="{{{{ och }}}}" style="flex: 1; height: 60px; border-radius: 30px; background: #F7C262; color: #3A2414; font-size: 22px">Ochish</button></div></div></sc-if>

<sc-if value="{{{{ bSah }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="color: {{{{ sSiyoh }}}}"><img class="rasm" src="{{{{ sRasm }}}}" alt="">
<p class="matn">{{{{ sMatn }}}}</p>
<div class="oyoq"><button class="tug" onClick="{{{{ oldingi }}}}" aria-label="Oldingi sahifa">{ORT}</button><button class="tug" onClick="{{{{ javon }}}}" aria-label="Kitob javoni">{X}<span>{{{{ sHisob }}}}</span></button><button class="tug" onClick="{{{{ keyingi }}}}" aria-label="Keyingi sahifa" style="background: {{{{ sTug }}}}; color: #FFFFFF; width: 64px">{OLD}</button></div></div></sc-if>

<sc-if value="{{{{ bJavon }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; inset: 0; background: #D98F5C; color: #3A2414">
<h1 class="h1" style="padding: 48px 24px 0">Ali uchun kitoblar</h1>
<div style="position: absolute; left: 0; right: 0; top: 390px; height: 20px; background: #A65F35; box-shadow: 0 12px 16px -4px rgba(60,25,5,.5)"></div>
<div style="position: absolute; left: 0; right: 0; top: 716px; height: 20px; background: #A65F35; box-shadow: 0 12px 16px -4px rgba(60,25,5,.5)"></div>
<div style="position: absolute; left: 24px; top: 176px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 16px; row-gap: 112px"><sc-for list="{{{{ kitoblar }}}}" as="k" hint-placeholder-count="4"><button class="kitob" onClick="{{{{ k.och }}}}" style="position: relative"><img class="muqova" src="{{{{ k.r }}}}" alt=""><span style="position: absolute; left: 0; right: 0; top: 240px; font-size: 22px; font-weight: 800; text-align: center">{{{{ k.n }}}}</span></button></sc-for></div></div></sc-if>

<sc-if value="{{{{ bSavol }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; inset: 0; background: #57487E; color: #FFF3DC"><img src="./img/kit-savol.svg" alt="" class="rasm">
<div style="position: absolute; left: 28px; right: 28px; top: 40px"><h1 class="h1">Nima bezovta qilyapti?</h1>
<div style="margin-top: 26px; display: flex; flex-direction: column"><sc-for list="{{{{ savollar }}}}" as="q" hint-placeholder-count="5"><button onClick="{{{{ q.och }}}}" style="border: 0; border-bottom: 1.5px solid rgba(255,243,220,.28); background: transparent; color: inherit; font-family: inherit; font-size: 27px; font-weight: 700; text-align: left; height: 72px; padding: 0; cursor: pointer">{{{{ q.y }}}}</button></sc-for></div></div>
<div class="oyoq"><button class="tug" onClick="{{{{ javon }}}}">{X}Javon</button></div></div></sc-if>

<sc-if value="{{{{ bJavob }}}}" hint-placeholder-val="{{{{ false }}}}"><div data-scr="1" style="position: absolute; inset: 0; overflow-y: auto; overflow-x: hidden; scrollbar-width: none; background: {{{{ jFon }}}}; color: #2B2118">
<svg width="390" height="200" viewBox="0 0 390 200" aria-hidden="true" style="position: absolute; left: 0; top: 0; filter: drop-shadow(0 5px 6px rgba(30,20,10,.28))"><path d="M0 0H390V128q-34 26-78 6t-78 4-78-4-78 6T0 130z" fill="{{{{ jT1 }}}}"></path></svg><svg width="390" height="120" viewBox="0 0 390 120" aria-hidden="true" style="position: absolute; left: 0; top: 0; filter: drop-shadow(0 5px 6px rgba(30,20,10,.28))"><path d="M0 0H390V66q-40 22-78 2t-78 6-78-8-78 8T0 62z" fill="{{{{ jT2 }}}}"></path></svg><div style="position: relative; padding: 34px 28px 100px"><svg width="150" height="150" viewBox="0 0 150 150" style="display: block; margin: 0 auto; filter: drop-shadow(0 9px 10px rgba(30,20,10,.38))" aria-hidden="true"><sc-if value="{{{{ jy }}}}"><circle cx="75" cy="75" r="66" fill="#2C7A4B"></circle><circle cx="75" cy="75" r="50" fill="#3F9161"></circle></sc-if><sc-if value="{{{{ js }}}}"><path d="M75 12 143 132H7z" fill="#E39A12" stroke="#E39A12" stroke-width="8" stroke-linejoin="round"></path><path d="M75 48 112 114H38z" fill="#F4BE4B"></path></sc-if><sc-if value="{{{{ jq }}}}"><rect x="13" y="13" width="124" height="124" rx="4" fill="#B2281B"></rect><rect x="31" y="31" width="88" height="88" fill="#CE4334"></rect></sc-if></svg>
<p class="p" style="text-align: center; font-weight: 700; margin-top: 18px">{{{{ j.h }}}}</p><h1 style="font-size: 29px; line-height: 34px; font-weight: 700; margin: 14px 0 0; text-align: center; text-wrap: balance">{{{{ j.j }}}}</h1>
<sc-if value="{{{{ borQ }}}}" hint-placeholder-val="{{{{ true }}}}"><h2 class="h2" style="margin-top: 32px">Nima qilay?</h2><sc-for list="{{{{ j.q }}}}" as="n" hint-placeholder-count="3"><p class="p" style="margin-top: 10px">{{{{ n }}}}</p></sc-for></sc-if>
<h2 class="h2" style="margin-top: 26px">Shifokorga qachon?</h2><p class="p" style="margin-top: 8px">{{{{ j.d }}}}</p>
<p style="font-size: 16px; font-style: italic; margin: 22px 0 0">Qoralama: shifokor hali tekshirmagan.</p></div></div>
<div class="oyoq" style="background: {{{{ jFon }}}}; color: #2B2118"><button class="tug" onClick="{{{{ savolga }}}}">{ORT}Savollar</button></div></sc-if>

<sc-if value="{{{{ bAli }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; inset: 0; background: #F3F8E6; color: #2B3A1E"><img src="./img/kit-ali.svg" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 620px"><img src="./img/kit-ali-bola.svg" alt="" style="position: absolute; left: 152px; top: 192px; width: 186px; height: 338px">
<div style="position: absolute; left: 150px; right: 14px; top: 30px"><p class="p" style="font-size: 18px">Oʻgʻil bola, 15 oy: boʻyi</p><h1 class="h1" style="white-space: nowrap">74–84 sm</h1><p class="p" style="margin-top: 4px">vazni 8,3–12,8 kg</p></div>
<div style="position: absolute; left: 0; right: 0; top: 560px; bottom: 0; background: #F3F8E6; border-radius: 26px 26px 0 0; padding: 24px 28px 0; box-shadow: 0 -6px 14px rgba(20,40,10,.28)"><p style="font-size: 17px; font-style: italic; margin: 0">Shu yoshda odatda</p><h2 style="font-size: 28px; line-height: 32px; font-weight: 700; margin: 6px 0 0; text-wrap: balance">{{{{ kGap }}}}</h2>
<div style="display: flex; gap: 10px; margin-top: 16px"><button class="tug" onClick="{{{{ kBos }}}}" style="flex: 1; height: 56px; background: #3F6B3A; color: #FFFFFF; font-size: 20px">Ha</button><button class="tug" onClick="{{{{ kBos }}}}" style="flex: 1; height: 56px; background: #DCE8C2; font-size: 20px">Hali yoʻq</button></div></div>
<div class="oyoq"><button class="tug" onClick="{{{{ javon }}}}">{X}Javon</button><span style="font-size: 16px; font-weight: 700; padding-right: 16px">{{{{ kHisob }}}}</span></div></div></sc-if>
</div>
'''
varaq('kit-savol',390,844,'<rect width="390" height="844" fill="#57487E"/>'+doira(338,64,40,'#FFE9B8')+'<circle cx="354" cy="54" r="34" fill="#57487E"/>'+barg(392,560,190,-22,'#443768',6)+toʻlqin(640,24,'#443768')+toʻlqin(716,-20,'#362B55')+barg(300,790,150,-10,'#8E7BB8',5)+barg(346,800,120,-28,'#E0633F',5)+gul(262,742,28,'#FFE9B8','#E0633F'))
bola=re.sub(r'<svg [^>]*>','<svg xmlns="http://www.w3.org/2000/svg" viewBox="185 122 78 142">'+D+'<g filter="url(#k)">',t,count=1).replace('</svg>','</g></svg>'); open(PR+'img/kit-ali-bola.svg','w').write(bola)
js='const SAVOL='+SAVOL+';\nconst KON='+KON+''';
const SAH=[
{m:'15 oyda: qoʻl uzatib «oʻyinchoqni ber» desangiz, beradi.',r:1,c:'#7A3A14',t:'#B4531B'},
{m:'Oʻz burningizga tegib ayting: «Mening burnim!»',r:2,c:'#123F49',t:'#1F6572'},
{m:'Bolaning burniga tegib ayting: «Sening burning!»',r:3,c:'#5E1F2B',t:'#A83E3C'},
{m:'Soʻrang: «Burning qani?» va kuting.',r:4,c:'#2B4A1F',t:'#4A6E34'},
{m:'Jahl qilish yomon tarbiya belgisi emas. 1–3 yoshda bu odatiy.',r:5,c:'#362B55',t:'#57487E'}];
class Component extends DCLogic {
constructor(p){super(p);this.state={s:(p&&p.screen)||'muqova',n:p&&p.sahifa!=null?+p.sahifa:0,j:(p&&p.savol)||'jahl',k:0};}
renderVals(){
const t=this.state,go=(o)=>()=>this.setState(o),p=SAH[t.n],j=SAVOL.find(x=>x.id===t.j)||SAVOL[0];
return {bMuq:t.s==='muqova',bSah:t.s==='sahifa',bJavon:t.s==='javon',bSavol:t.s==='savol',bJavob:t.s==='javob',bAli:t.s==='ali',
javon:go({s:'javon'}),och:go({s:'sahifa',n:0}),savolga:go({s:'savol'}),
sRasm:'./img/kit-'+p.r+'.svg',sMatn:p.m,sSiyoh:p.c,sTug:p.t,sHisob:(t.n+1)+' / '+SAH.length,
oldingi:()=>t.n?this.setState({n:t.n-1}):this.setState({s:'muqova'}),keyingi:()=>t.n<SAH.length-1?this.setState({n:t.n+1}):this.setState({s:'javon'}),
kitoblar:[{n:'Bugun',r:'bugun',o:{s:'muqova'}},{n:'Oʻyin',r:'oyin',o:{s:'sahifa',n:1}},{n:'Savollar',r:'savol',o:{s:'savol'}},{n:'Ali',r:'ali',o:{s:'ali'}}].map(x=>({n:x.n,R:{['muq_'+x.r]:true},och:go(x.o)})),
savollar:SAVOL.map(x=>({y:x.y,och:go({s:'javob',j:x.id})})),
j,jy:j.r==='yashil',js:j.r==='sariq',jq:j.r==='qizil',jFon:{yashil:'#DDEEDC',sariq:'#FCEBC2',qizil:'#F9D9D0'}[j.r],jT1:{yashil:'#A9D3B0',sariq:'#F6CC78',qizil:'#EFA593'}[j.r],jT2:{yashil:'#7DB98C',sariq:'#EDB04A',qizil:'#DD7F6B'}[j.r],borQ:j.q.length>0,
kGap:KON[t.k].s,kHisob:(t.k+1)+' / '+KON.length,kBos:()=>this.setState({k:(t.k+1)%KON.length})};
}
}
'''
dc('Kitob.dc.html','3. Kitob',F,css,tpl,js,{'screen':{'editor':None},'sahifa':{'editor':None},'savol':{'editor':None}},rasmlar={'sRasm':[f'kit-{i}' for i in range(1,6)],'k.r':['muq-bugun','muq-oyin','muq-savol','muq-ali']})
for f,s,a in (('Kitob-sahifa','Kitob: sahifa',{'screen':'sahifa','sahifa':'0'}),('Kitob-oyin','Kitob: oʻyin',{'screen':'sahifa','sahifa':'2'}),('Kitob-javon','Kitob: javon',{'screen':'javon'}),('Kitob-savol','Kitob: savollar',{'screen':'savol'}),('Kitob-javob','Kitob: javob',{'screen':'javob','savol':'jahl'}),('Kitob-ali','Kitob: Ali',{'screen':'ali'})): nusxa(f+'.dc.html','Kitob',s,a,F)
