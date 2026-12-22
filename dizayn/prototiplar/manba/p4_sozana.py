from yasa import *; from rasm import yangila; import math
F='family=Cormorant+Infant:wght@600;700&family=Ysabeau+Infant:wght@500;700;800'
A,TOQ,QZ,ZF,FR,PU,BG,OQ='#7A1431','#4E0A1F','#D23A4E','#F0A52B','#35A79C','#F4B5BE','#4C9163','#FFFFFF'
def fayl(n,w,h,t): open(PR+f'img/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{t}</svg>')
def ip(d,c,w=3,dash='6 1.6',o=0): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-dashoffset="{o}" stroke-linecap="butt" stroke-linejoin="round"/>'
def tikma(shakl,k,ranglar,q=3.0):
    """shakl(m): m — ichkariga qancha px; har qator alohida ip"""
    s=''
    for i in range(k):
        d=shakl(i*q)
        if d: s+=ip(d,ranglar[min(i,len(ranglar)-1)],q+.35,'5.5 1.1',i*2.7)
    return s
def aylana(cx,cy,r): return f'M{cx-r:.1f} {cy:.1f} a{r:.1f} {r:.1f} 0 1 1 {2*r:.1f} 0 a{r:.1f} {r:.1f} 0 1 1 {-2*r:.1f} 0 Z'
def doira(cx,cy,r,rang,ich=0): return tikma(lambda m: aylana(cx,cy,r-m) if r-m>max(ich,.8) else '',int((r-ich)/3),rang)
def bargcha(l,w):   # uchi tashqarida (yuqoriga), 0,0 — tubi
    def f(m):
        L,W=l-2.3*m,w-m*1.0
        if L<6 or W<1.2: return ''
        y=-m*1.0
        return f'M0 {y:.1f} C{-W*1.25:.1f} {y-L*.30:.1f} {-W*.95:.1f} {y-L*.78:.1f} 0 {y-L:.1f} C{W*.95:.1f} {y-L*.78:.1f} {W*1.25:.1f} {y-L*.30:.1f} 0 {y:.1f} Z'
    return f
def gulbarglar(n,r0,l,w,rl,kel=0):
    s=''
    for i in range(n):
        s+=f'<g transform="rotate({360/n*i+kel:.2f}) translate(0 {-r0})">'+tikma(bargcha(l,w),int(w/1.0)//3+2,rl[i%len(rl)])+'</g>'
    return s
R1=[QZ,QZ,ZF,ZF,OQ]; R2=[PU,PU,OQ,QZ,QZ]
# 15 gulbarg: 15 oy. Bitta sikl toq, shuning uchun uch xil gulbarg almashadi
P3=[[ZF,ZF,QZ,QZ,PU],[PU,PU,QZ,QZ,ZF],[OQ,OQ,FR,FR,ZF]]
gul=doira(0,0,46,[OQ,OQ,FR,FR,ZF,ZF,QZ,QZ,QZ,ZF,ZF,OQ,OQ,QZ])+gulbarglar(15,54,96,16,P3)
fayl('soz-gul',400,400,f'<g transform="translate(200 200)">{gul}</g>')
# tashqi halqa: qimirlamaydi
hal=doira(0,0,197,[ZF,OQ,ZF],188)
for i in range(30): hal+=f'<g transform="rotate({12*i+6}) translate(0 -160)">'+tikma(bargcha(24,6),2,[BG,FR])+'</g>'
fayl('soz-halqa',400,400,f'<g transform="translate(200 200)">{hal}</g>')
# mato toʻqimasi
# jiyak: gorizontal tikma hoshiya
def jiyak(n,y=0):
    s=ip('M0 5H390',QZ,4,'6 1.4')+ip('M0 10H390',ZF,3,'6 1.4',3)+ip('M0 62H390',ZF,3,'6 1.4',3)+ip('M0 67H390',QZ,4,'6 1.4')
    for i in range(7):
        x=28+i*56
        s+=f'<g transform="translate({x} 36) scale(.94)">'+gulbarglar(8,5,15,4.6,[[QZ,ZF],[FR,OQ if n else ZF]])+doira(0,0,6,[ZF,QZ])+'</g>'
        if i<6: s+=f'<g transform="translate({x+28} 48)">'+tikma(bargcha(24,6),2,[BG,FR])+'</g>'
    return s
fayl('soz-jiyak',390,72,jiyak(0))
# medalyon: oʻyin rasmi atrofida
med=doira(0,0,176,[QZ,QZ,ZF,OQ,QZ],162)
for i in range(36): med+=f'<g transform="rotate({10*i}) translate(0 -181)">'+tikma(bargcha(18,6),2,[[QZ,ZF],[FR,ZF],[ZF,QZ]][i%3])+'</g>'
fayl('soz-medal',410,410,f'<g transform="translate(205 205)"><circle r="162" fill="#FBE3E4"/>{med}</g>')
PAL={'#7CC2B4':'#35877F','#FFC21A':'#F0A52B','#F4C9A6':'#EDBC98','#FFF0BF':'#FCE3B5','#FF9A8B':'#E88A7C','#E66F8A':'#D23A4E','#FF4A3D':'#C23145','#6495E6':'#3C6FA0'}
for i in (1,2,3): open(PR+f'img/soz-{i}.svg','w').write(yangila(f'a_burun-{i}',PAL,'#4A2030','#2E1420',pre=f'z{i}'))
# svetofor: gul, tumor, chorsi — ip bilan
def uch(m):
    r=78-m*2; 
    if r<6: return ''
    return 'M'+' L'.join(f'{r*math.sin(a):.1f} {-r*math.cos(a)+14:.1f}' for a in (0,2*math.pi/3,4*math.pi/3))+' Z'
def tor(m):
    r=62-m
    return f'M{-r} {-r} H{r} V{r} H{-r} Z' if r>2 else ''
Y=['#1F6B47','#1F6B47','#2F8A5D','#2F8A5D','#1F6B47','#8CC7A3','#2F8A5D']; Sr=['#C97B00','#E89B12','#F2B63C','#F2B63C','#C97B00']; Qr=['#A81F1C','#A81F1C','#CB3A32','#CB3A32','#A81F1C','#F0B5AC']
def takror(r,k): return [r[i%len(r)] for i in range(k)]
fayl('soz-yashil',180,180,f'<g transform="translate(90 90)">{doira(0,0,72,takror(Y,26))}</g>')
s='';
for i in range(14): s+=ip(uch(i*2.9),takror(Sr,14)[i],3.4,'5.5 1.1',i*2.3) if uch(i*2.9) else ''
fayl('soz-sariq',180,180,f'<g transform="translate(90 90)">{s}'+''.join(f'<g transform="translate({x} 56)">{ip("M0 0V22",z,3.4,"5 1.2")}{doira(0,25,4,[z])}</g>' for x,z in ((-44,'#C97B00'),(-15,QZ),(15,'#C97B00'),(44,QZ)))+'</g>')
fayl('soz-qizil',180,180,'<g transform="translate(90 90)">'+tikma(tor,21,takror(Qr,21))+'</g>')
# pastki menyu belgilari
MOT={'gul':gulbarglar(8,4,10,3.4,[[ZF],[PU]])+doira(0,0,4,[OQ]),'oyin':doira(0,0,11,[PU,ZF,OQ]),'savol':'','olcham':''}
css='''
.ildiz{position:relative;width:390px;height:844px;overflow:hidden;box-sizing:border-box;font-family:'Ysabeau Infant','Segoe UI',sans-serif;-webkit-font-smoothing:antialiased;background:#7A1431;color:#FFFFFF}
.mato{position:absolute;inset:0;background-image:repeating-linear-gradient(0deg,rgba(255,255,255,.05) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(0,0,0,.08) 0 1px,transparent 1px 3px)}
.sarlavha{font-family:'Cormorant Infant','Times New Roman',serif;font-weight:700;letter-spacing:-.4px;margin:0;text-wrap:balance}
.yosh{width:50px;height:50px;border-radius:25px;border:0;font-family:inherit;font-size:20px;font-weight:800;cursor:pointer;padding:0}
.menyu{position:absolute;left:0;right:0;bottom:0;height:70px;display:flex;padding:0 10px 8px;box-sizing:border-box}
.band{flex:1;border:0;background:transparent;font-family:inherit;font-size:17px;cursor:pointer;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.tugma{height:56px;border:0;border-radius:28px;font-family:inherit;font-size:20px;font-weight:800;cursor:pointer;padding:0 26px;background:#F0A52B;color:#3B0716}
.paxta{position:absolute;inset:0;background-color:#FFFFFF;color:#3B0716}
.p{font-size:19px;line-height:26px;font-weight:500;margin:0;text-wrap:pretty}
.h2{font-size:20px;font-weight:800;margin:0}
'''
def menyu(rang,oq): 
    b=''
    for k,n,h in (('mGul','Ali','gul'),('mOyin','Oʻyin','oyin'),('mSavol','Savol','savol'),('mOl','Oʻlcham','olcham')):
        b+=f'<button class="band" onClick="{{{{ {h} }}}}" style="color: {rang}; font-weight: {{{{ {k} }}}}"><span style="display: block; width: 28px; height: 4px; border-radius: 2px; background: {{{{ {k}c }}}}"></span>{n}</button>'
    return f'<nav class="menyu" aria-label="Asosiy menyu">{b}</nav>'
X='<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15"></path></svg>'
tpl=f'''
<div class="ildiz">
<sc-if value="{{{{ bGul }}}}" hint-placeholder-val="{{{{ true }}}}"><div class="mato"></div>
<img src="./img/soz-halqa.svg" alt="" style="position: absolute; left: -15px; top: 14px; width: 420px; height: 420px">
<img src="./img/soz-gul.svg" alt="15 gulbargli soʻzana: har gulbarg bir oy" style="position: absolute; left: -15px; top: 14px; width: 420px; height: 420px; transform: rotate({{{{ bur }}}}deg); transition: transform .9s cubic-bezier(.3,.9,.3,1)">
<svg width="26" height="22" viewBox="0 0 26 22" aria-hidden="true" style="position: absolute; left: 182px; top: 48px"><path d="M13 21 2 2h22z" fill="#FFFFFF"></path></svg>
<div style="position: absolute; left: 0; right: 0; top: 450px; display: flex; justify-content: center; gap: 8px"><sc-for list="{{{{ yoshlar }}}}" as="y" hint-placeholder-count="6"><button class="yosh" onClick="{{{{ y.tanla }}}}" aria-label="{{{{ y.a }}}}" aria-pressed="{{{{ y.shu }}}}" style="background: {{{{ y.fon }}}}; color: {{{{ y.rang }}}}">{{{{ y.n }}}}</button></sc-for></div>
<div style="position: absolute; left: 26px; right: 26px; top: 520px; text-align: center"><p style="margin: 0; font-size: 19px; font-weight: 700; color: #F9CDD3">{{{{ ost }}}}</p><h1 class="sarlavha" style="font-size: 33px; line-height: 36px; margin-top: 6px">{{{{ gap }}}}</h1></div>
<div style="position: absolute; left: 26px; right: 26px; bottom: 86px; display: flex; align-items: center; justify-content: space-between"><span style="font-size: 19px; font-weight: 500; line-height: 23px">Bugun, 3 daqiqa</span><button class="tugma" onClick="{{{{ oyin }}}}">Burning qani?</button></div>
{menyu('#FFFFFF',0)}</sc-if>

<sc-if value="{{{{ bOyin }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="paxta" style="background-image: repeating-linear-gradient(0deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px), repeating-linear-gradient(90deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px)">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 12px 0 24px"><span class="h2">Burning qani?</span><button onClick="{{{{ gul }}}}" aria-label="Yopish" style="width: 48px; height: 48px; border: 0; border-radius: 24px; background: #FBE3E4; color: #7A1431; display: flex; align-items: center; justify-content: center; cursor: pointer; padding: 0">{X}</button></div>
<div style="position: absolute; left: 0; top: 70px; width: 390px; height: 390px"><img src="./img/soz-medal.svg" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 390px"><img src="{{{{ qRasm }}}}" alt="" style="position: absolute; left: 48px; top: 56px; width: 294px; height: 258px"></div>
<div style="position: absolute; left: 28px; right: 28px; top: 486px; text-align: center"><p style="margin: 0; font-size: 19px; font-weight: 700; color: #9A2742">{{{{ qNom }}}}</p><h1 class="sarlavha" style="font-size: 36px; line-height: 39px; margin-top: 8px">{{{{ qGap }}}}</h1></div>
<div style="position: absolute; left: 26px; right: 26px; bottom: 28px; display: flex; gap: 10px"><button class="tugma" onClick="{{{{ orqa }}}}" style="background: #FBE3E4; flex: .7">Orqaga</button><button class="tugma" onClick="{{{{ oldin }}}}" style="background: #7A1431; color: #FFFFFF; flex: 1">{{{{ qTugma }}}}</button></div></div></sc-if>

<sc-if value="{{{{ bSavol }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="paxta" style="background-image: repeating-linear-gradient(0deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px), repeating-linear-gradient(90deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px)"><img src="./img/soz-jiyak.svg" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 72px">
<div style="padding: 100px 26px 0"><h1 class="sarlavha" style="font-size: 46px; line-height: 46px">Nima bezovta qilyapti?</h1>
<label style="display: flex; align-items: center; height: 56px; border-radius: 28px; background: #FBE3E4; padding: 0 22px; margin: 22px 0 14px"><input type="text" aria-label="Savolingizni yozing" placeholder="Savolingizni yozing" style="border: 0; outline: 0; background: transparent; font-family: inherit; font-size: 20px; font-weight: 500; width: 100%; color: #3B0716"></label>
<sc-for list="{{{{ savollar }}}}" as="q" hint-placeholder-count="5"><button onClick="{{{{ q.och }}}}" style="display: flex; align-items: center; gap: 16px; width: 100%; height: 66px; border: 0; background: transparent; font-family: inherit; font-size: 22px; font-weight: 700; color: #3B0716; text-align: left; padding: 0; cursor: pointer; border-bottom: 2.5px dashed #E9A3AD"><span>{{{{ q.y }}}}</span></button></sc-for></div>
{menyu('#7A1431',1)}</div></sc-if>

<sc-if value="{{{{ bJavob }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="paxta" data-scr="1" style="background-image: repeating-linear-gradient(0deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px), repeating-linear-gradient(90deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px); overflow-y: auto; overflow-x: hidden; scrollbar-width: none">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 12px 0 24px"><span class="h2">{{{{ j.y }}}}</span><button onClick="{{{{ savol }}}}" aria-label="Yopish" style="width: 48px; height: 48px; border: 0; border-radius: 24px; background: #FBE3E4; color: #7A1431; display: flex; align-items: center; justify-content: center; cursor: pointer; padding: 0">{X}</button></div>
<div style="padding: 0 26px 30px"><img src="{{{{ jRasm }}}}" alt="" style="display: block; width: 176px; height: 176px; margin: 0 auto"><p style="text-align: center; font-size: 21px; font-weight: 800; margin: 6px 0 0">{{{{ j.h }}}}</p>
<h1 class="sarlavha" style="font-size: 33px; line-height: 36px; margin-top: 12px; text-align: center">{{{{ j.j }}}}</h1>
<sc-if value="{{{{ borQ }}}}" hint-placeholder-val="{{{{ true }}}}"><h2 class="h2" style="margin-top: 26px">Nima qilay?</h2><sc-for list="{{{{ j.q }}}}" as="n" hint-placeholder-count="3"><p class="p" style="margin-top: 8px">{{{{ n }}}}</p></sc-for></sc-if>
<div style="border: 2.5px dashed #D23A4E; border-radius: 18px; padding: 16px 18px; margin-top: 22px"><h2 class="h2">Shifokorga qachon?</h2><p class="p" style="margin-top: 6px">{{{{ j.d }}}}</p></div><p style="font-size: 16px; font-weight: 500; margin: 16px 0 0; color: #6B3A48">Qoralama: shifokor hali tekshirmagan.</p></div></div></sc-if>

<sc-if value="{{{{ bOl }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="paxta" style="background-image: repeating-linear-gradient(0deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px), repeating-linear-gradient(90deg, rgba(78,10,31,.028) 0 1px, transparent 1px 3px)"><img src="./img/soz-jiyak.svg" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 72px">
<div style="padding: 98px 26px 0"><h1 class="sarlavha" style="font-size: 44px; line-height: 44px">15 oyda odatda</h1><p class="p" style="margin-top: 6px">Oʻgʻil bola</p>
<sc-for list="{{{{ olchamlar }}}}" as="o" hint-placeholder-count="3"><div style="margin-top: 26px"><div style="display: flex; justify-content: space-between; align-items: baseline"><span class="h2">{{{{ o.n }}}}</span><span class="sarlavha" style="font-size: 32px; line-height: 34px">{{{{ o.q }}}}</span></div>
<svg width="338" height="30" viewBox="0 0 338 30" style="display: block; margin-top: 8px" aria-hidden="true"><path d="M2 15H336" stroke="#EBC3CA" stroke-width="3" stroke-dasharray="7 4"></path><path d="M70 7H268M70 11H268M70 15H268M70 19H268M70 23H268" stroke="#D23A4E" stroke-width="3.6" stroke-dasharray="6 1.4"></path><path d="M70 15H268" stroke="#F0A52B" stroke-width="3.8" stroke-dasharray="6 1.4"></path></svg></div></sc-for>
<p class="p" style="margin-top: 28px">Meʼyorida oʻsayotgan bola odatda shu oraliqda. Muhimi bitta raqam emas, oʻsib borishi.</p><p style="font-size: 16px; font-weight: 500; margin: 16px 0 0; color: #6B3A48">JSST jadvallari asosida. Qoralama.</p></div>
{menyu('#7A1431',1)}</div></sc-if>
</div>
'''
js='const SAVOL='+SAVOL+';\nconst QAD='+QAD+''';
const BOS=[{o:2,g:'Gapirsangiz yoki qoʻlingizga olsangiz, tinchlanadi.'},{o:4,g:'Kaftiga qoʻyilgan oʻyinchoqni ushlab turadi.'},{o:6,g:'Siz bilan gal almashib tovush chiqaradi.'},{o:9,g:'Hech narsaga suyanmasdan oʻtiradi.'},{o:12,g:'Qoʻlini silkitib xayrlashadi.'},{o:15,g:'Sizni quchoqlab, mehrini bildiradi.'}];
class Component extends DCLogic {
constructor(p){super(p);this.state={s:(p&&p.screen)||'gul',b:p&&p.bosqich!=null?+p.bosqich:5,q:p&&p.qadam!=null?+p.qadam:0,j:(p&&p.savol)||'jahl'};}
renderVals(){
const t=this.state,go=(o)=>()=>this.setState(o),b=BOS[t.b],j=SAVOL.find(x=>x.id===t.j)||SAVOL[0],oqi=t.s==='gul'?'#F0A52B':'#D23A4E';
const m=(k)=>t.s===k?800:500,c=(k)=>t.s===k?oqi:'transparent';
return {bGul:t.s==='gul',bOyin:t.s==='oyin',bSavol:t.s==='savol',bJavob:t.s==='javob',bOl:t.s==='olcham',
gul:go({s:'gul'}),oyin:go({s:'oyin',q:0}),savol:go({s:'savol'}),olcham:go({s:'olcham'}),
mGul:m('gul'),mOyin:m('oyin'),mSavol:m('savol'),mOl:m('olcham'),mGulc:c('gul'),mOyinc:c('oyin'),mSavolc:c('savol'),mOlc:c('olcham'),
bur:(15-b.o)*24,ost:t.b===5?'Ali 15 oylik: 15 gulbarg':b.o+' oylikda odatda',gap:b.g,
yoshlar:BOS.map((x,i)=>({n:x.o,a:x.o+' oy',shu:i===t.b,fon:i===t.b?'#FFFFFF':'rgba(255,255,255,.14)',rang:i===t.b?'#7A1431':'#FFFFFF',tanla:go({b:i})})),
qRasm:'./img/soz-'+(t.q+1)+'.svg',qNom:(t.q+1)+'-qadam, jami 3',qGap:QAD[t.q].t,qTugma:t.q===2?'Tugatish':'Keyingi',
orqa:()=>t.q?this.setState({q:t.q-1}):this.setState({s:'gul'}),oldin:()=>t.q<2?this.setState({q:t.q+1}):this.setState({s:'gul'}),
savollar:SAVOL.map(x=>({y:x.y,och:go({s:'javob',j:x.id})})),j,jRasm:'./img/soz-'+j.r+'.svg',borQ:j.q.length>0,
olchamlar:[{n:'Vazni',q:'8,3–12,8 kg'},{n:'Boʻyi',q:'74–84 sm'},{n:'Bosh aylanasi',q:'44–49 sm'}]};
}
}
'''
dc('Sozana.dc.html','4. Soʻzana',F,css,tpl,js,{'screen':{'editor':None},'bosqich':{'editor':None},'qadam':{'editor':None},'savol':{'editor':None}},rasmlar={'qRasm':['soz-1','soz-2','soz-3'],'jRasm':['soz-yashil','soz-sariq','soz-qizil']})
for f,s,a in (('Sozana-9oy','Soʻzana: 9 oylikda',{'screen':'gul','bosqich':'3'}),('Sozana-oyin','Soʻzana: oʻyin',{'screen':'oyin','qadam':'1'}),('Sozana-savol','Soʻzana: savollar',{'screen':'savol'}),('Sozana-javob','Soʻzana: javob',{'screen':'javob','savol':'jahl'}),('Sozana-olcham','Soʻzana: oʻlcham',{'screen':'olcham'})): nusxa(f+'.dc.html','Sozana',s,a,F)
