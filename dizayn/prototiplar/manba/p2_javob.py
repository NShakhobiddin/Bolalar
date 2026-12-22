from yasa import *
F='family=Onest:wght@400..800'
I='#0F1B3D'; K='#2743D9'
css='''
.ildiz{position:relative;width:390px;height:844px;overflow:hidden;box-sizing:border-box;font-family:'Onest','Segoe UI',sans-serif;background:#FFFFFF;color:#0F1B3D;-webkit-font-smoothing:antialiased}
.ekran{position:absolute;inset:0;overflow-y:auto;overflow-x:hidden;scrollbar-width:none}
.h1{font-size:42px;line-height:43px;font-weight:700;letter-spacing:-1.4px;margin:0;text-wrap:balance}
.kichik{font-size:15px;line-height:20px;font-weight:500;margin:0;color:#4A5678}
.pil{height:48px;padding:0 18px;border:0;border-radius:24px;background:#EBEFFC;color:#0F1B3D;font-family:inherit;font-size:17px;font-weight:600;cursor:pointer;white-space:nowrap}
.dumaloq{width:48px;height:48px;border:0;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.katta{height:60px;border:0;border-radius:18px;font-family:inherit;font-size:18px;font-weight:700;cursor:pointer;flex:1}
.h2{font-size:20px;line-height:26px;font-weight:700;margin:0;letter-spacing:-.3px}
.p{font-size:18px;line-height:26px;margin:0;font-weight:400;text-wrap:pretty}
'''
def yuz(x,y,r,teri,soch,ona,burun='#FF6B4A',kul=True,halqa=None):
    s=''
    if ona: s+=f'<circle cx="{x}" cy="{y-r*1.12}" r="{r*.34}" fill="{soch}"/><circle cx="{x}" cy="{y}" r="{r*1.08}" fill="{soch}"/>'
    s+=f'<circle cx="{x-r}" cy="{y+r*.12}" r="{r*.17}" fill="{teri}"/><circle cx="{x+r}" cy="{y+r*.12}" r="{r*.17}" fill="{teri}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{teri}"/>'
    if ona: s+=f'<path d="M{x-r*1.0} {y-r*.12} A{r} {r} 0 0 1 {x+r*1.0} {y-r*.12} A{r*1.5} {r*1.5} 0 0 0 {x-r*1.0} {y-r*.12} Z" fill="{soch}"/>'
    else: s+=f'<path d="M{x-r*.2} {y-r*.97} L{x+r*.04} {y-r*1.36} L{x+r*.22} {y-r*.96} Z" fill="{soch}"/>'
    s+=f'<circle cx="{x-r*.4}" cy="{y+r*.02}" r="{r*.09}" fill="{I}"/><circle cx="{x+r*.4}" cy="{y+r*.02}" r="{r*.09}" fill="{I}"/>'
    s+=f'<circle cx="{x-r*.56}" cy="{y+r*.34}" r="{r*.14}" fill="#FF9FA8" opacity=".75"/><circle cx="{x+r*.56}" cy="{y+r*.34}" r="{r*.14}" fill="#FF9FA8" opacity=".75"/>'
    s+=f'<g class="b"><path d="M{x} {y+r*.08} L{x+r*.13} {y+r*.32} L{x-r*.13} {y+r*.32} Z" fill="{burun}" stroke="{burun}" stroke-width="{r*.05}" stroke-linejoin="round"/></g>'
    s+=f'<path d="M{x-r*.27} {y+r*.5} H{x+r*.27} A{r*.27} {r*.27} 0 0 1 {x-r*.27} {y+r*.5} Z" fill="{I}"/>'
    return s
ST='<style>.b{transform-box:fill-box;transform-origin:center;animation:b 1.6s ease-in-out infinite}@keyframes b{0%,100%{transform:scale(1)}50%{transform:scale(1.35)}}@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>'
def fayl(n,w,h,t): open(PR+f'img/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{ST}{t}</svg>')
qol=lambda x,y,b,c,cuff: f'<g transform="translate({x} {y}) rotate({b})"><rect x="-34" y="26" width="68" height="260" fill="{cuff}"/><circle cx="0" cy="22" r="36" fill="{c}"/><rect x="-10" y="-34" width="20" height="60" rx="10" fill="{c}"/></g>'
fayl('jav-1',390,470,f'<path d="M195 300 L370 470 H20 Z" fill="#9DB2FF"/>'+yuz(195,215,120,'#FFD9C7',I,True)+qol(238,286,-45,'#FFD9C7','#9DB2FF'))
fayl('jav-2',390,470,f'<circle cx="195" cy="520" r="170" fill="#FFC9D3"/>'+yuz(195,240,142,'#FFD9C7',I,False)+qol(242,316,-45,'#FFC9B0','#9DB2FF'))
fayl('jav-3',390,470,f'<circle cx="195" cy="520" r="170" fill="#FFC9D3"/>'+yuz(195,240,142,'#FFD9C7',I,False,burun='#F0A98C')+f'<text x="318" y="96" font-family="Arial" font-size="0">?</text><path d="M292 40 a30 30 0 1 1 42 30 c-9 5-12 9-12 19" fill="none" stroke="#FFFFFF" stroke-width="16" stroke-linecap="round"/><circle cx="322" cy="116" r="10" fill="#FFFFFF"/>')
# bosh ekran: ona (uchburchak) va bola (doira), faqat koʻk oilasi
fayl('jav-bosh',390,250,f'<circle cx="306" cy="92" r="66" fill="#DDE5FF"/><path d="M150 96 L262 250 H38 Z" fill="{K}"/><g transform="translate(150 78) scale(.5)">'+yuz(0,0,96,'#FFD9C7',I,True,burun='#F0A98C')+f'</g><path d="M176 250 a62 62 0 0 1 124 0 Z" fill="#9DB2FF"/><g transform="translate(238 164) scale(.42)">'+yuz(0,0,104,'#FFD9C7',I,False,burun='#F0A98C')+'</g><rect x="316" y="202" width="48" height="48" fill="#FFC9D3"/><rect x="328" y="160" width="42" height="42" fill="#9DB2FF" transform="rotate(8 349 181)"/>')
fayl('jav-ali',390,150,f'<circle cx="300" cy="30" r="22" fill="#FFDDE3"/><circle cx="195" cy="232" r="120" fill="#9DB2FF"/>'+yuz(195,86,58,'#FFD9C7',I,False,burun='#F0A98C'))
X='<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15"></path></svg>'
tpl=f'''
<div class="ildiz">
<sc-if value="{{{{ bUy }}}}" hint-placeholder-val="{{{{ true }}}}"><div class="ekran" style="display: flex; flex-direction: column">
<img src="./img/jav-bosh.svg" alt="Ona va bola" style="width: 390px; height: 250px; display: block; margin-top: 18px">
<div style="background: {K}; height: 4px"></div>
<div style="padding: 26px 22px 0">
<h1 class="h1">Nima bezovta qilyapti?</h1>
<div style="display: flex; align-items: center; height: 62px; border-radius: 31px; background: #FFFFFF; box-shadow: inset 0 0 0 2px {I}; margin: 20px 0 16px; padding: 0 7px 0 22px"><input type="text" aria-label="Savolingizni yozing" placeholder="Savolingizni yozing" style="flex: 1; min-width: 0; border: 0; outline: 0; background: transparent; font-family: inherit; font-size: 18px; color: {I}"><button class="dumaloq" aria-label="Javobni koʻrish" onClick="{{{{ birinchi }}}}" style="background: {K}; color: #FFFFFF"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11h14M12 5l6 6-6 6"></path></svg></button></div>
<div style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{{{ savollar }}}}" as="q" hint-placeholder-count="5"><button class="pil" onClick="{{{{ q.och }}}}">{{{{ q.y }}}}</button></sc-for></div>
</div>
<div style="margin-top: auto; display: flex; padding: 0 22px 22px; gap: 10px">
<button onClick="{{{{ oyin }}}}" style="flex: 1.45; height: 84px; border: 0; border-radius: 22px; background: {K}; color: #FFFFFF; font-family: inherit; text-align: left; padding: 0 20px; cursor: pointer"><span style="display: block; font-size: 14px; font-weight: 500">Bugun 3 daqiqa</span><span style="display: block; font-size: 20px; font-weight: 700; margin-top: 3px">Burning qani?</span></button>
<button onClick="{{{{ ali }}}}" style="flex: 1; height: 84px; border: 0; border-radius: 22px; background: #FFC9D3; color: {I}; font-family: inherit; text-align: left; padding: 0 20px; cursor: pointer"><span style="display: block; font-size: 14px; font-weight: 500">15 oylik</span><span style="display: block; font-size: 20px; font-weight: 700; margin-top: 3px">Ali</span></button>
</div></div></sc-if>

<sc-if value="{{{{ bJavob }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="ekran" data-scr="1" style="background: {{{{ fon }}}}">
<div style="position: relative; height: 356px">
<svg width="390" height="356" viewBox="0 0 390 356" style="position: absolute; left: 0; top: 0" aria-hidden="true"><sc-if value="{{{{ jy }}}}"><circle cx="195" cy="140" r="208" fill="#13794B"></circle></sc-if><sc-if value="{{{{ js }}}}"><path d="M195 22 408 338H-18z" fill="#FFBE1A" stroke="#FFBE1A" stroke-width="12" stroke-linejoin="round"></path></sc-if><sc-if value="{{{{ jq }}}}"><rect x="0" y="0" width="390" height="340" fill="#C9281C"></rect></sc-if></svg>
<div style="position: absolute; left: 20px; right: 12px; top: 14px; display: flex; justify-content: space-between; align-items: center; color: {{{{ ust }}}}"><span style="font-size: 17px; font-weight: 600">{{{{ yuqori }}}}</span><button class="dumaloq" onClick="{{{{ uy }}}}" aria-label="Yopish" style="background: rgba(255,255,255,.22); color: {{{{ ust }}}}">{X}</button></div>
<div style="position: absolute; left: {{{{ jChap }}}}px; right: {{{{ jChap }}}}px; top: {{{{ jTop }}}}px; text-align: center; color: {{{{ jRang }}}}"><p style="margin: 0; font-size: 18px; font-weight: 600; line-height: 24px">{{{{ j.y }}}}</p><p style="margin: 8px 0 0; font-size: {{{{ jOl }}}}px; line-height: 1.08; font-weight: 800; letter-spacing: -1px; text-wrap: balance">{{{{ j.h }}}}</p></div>
</div>
<div style="padding: 22px 22px 26px">
<p style="font-size: 22px; line-height: 30px; font-weight: 600; margin: 0; letter-spacing: -.3px; text-wrap: pretty">{{{{ j.j }}}}</p>
<sc-if value="{{{{ borQ }}}}" hint-placeholder-val="{{{{ true }}}}"><h2 class="h2" style="margin-top: 28px">Nima qilay?</h2>
<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 12px"><sc-for list="{{{{ j.q }}}}" as="n" hint-placeholder-count="3"><p class="p">{{{{ n }}}}</p></sc-for></div></sc-if>
<sc-if value="{{{{ borD }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="background: #FFFFFF; border-radius: 22px; padding: 20px; margin-top: 26px"><h2 class="h2">Shifokorga qachon?</h2><p class="p" style="margin-top: 8px">{{{{ j.d }}}}</p></div></sc-if>
<sc-if value="{{{{ jq }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="tel:103" style="display: flex; align-items: center; justify-content: center; height: 62px; border-radius: 18px; background: #C9281C; color: #FFFFFF; font-size: 20px; font-weight: 700; text-decoration: none; margin-top: 24px">103 ga qoʻngʻiroq</a></sc-if>
<p class="kichik" style="margin-top: 18px; color: #35425F">Qoralama: shifokor hali tekshirmagan.</p>
</div></div></sc-if>

<sc-if value="{{{{ bOyin }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="ekran" style="background: {K}; color: #FFFFFF; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 14px 12px 0 22px"><span style="font-size: 17px; font-weight: 600">Burning qani?</span><button class="dumaloq" onClick="{{{{ uy }}}}" aria-label="Yopish" style="background: rgba(255,255,255,.18); color: #FFFFFF">{X}</button></div>
<img src="{{{{ qRasm }}}}" alt="" style="width: 390px; height: 470px; display: block">
<div style="flex: 1; background: #FFFFFF; color: {I}; padding: 24px 22px 22px; display: flex; flex-direction: column">
<p class="kichik">{{{{ qNom }}}}</p><h1 style="font-size: 27px; line-height: 33px; letter-spacing: -.7px; margin: 6px 0 0; font-weight: 700; text-wrap: balance">{{{{ qGap }}}}</h1>
<div style="display: flex; gap: 10px; margin-top: auto"><button class="katta" onClick="{{{{ orqa }}}}" style="background: #EBEFFC; color: {I}; flex: .7">Orqaga</button><button class="katta" onClick="{{{{ oldin }}}}" style="background: {K}; color: #FFFFFF">{{{{ qTugma }}}}</button></div></div></div></sc-if>

<sc-if value="{{{{ bAli }}}}" hint-placeholder-val="{{{{ false }}}}"><div class="ekran" data-scr="1">
<div style="background: #FFC9D3; padding: 14px 12px 0 22px"><div style="display: flex; justify-content: space-between; align-items: center"><span style="font-size: 17px; font-weight: 600">Ali, 15 oylik</span><button class="dumaloq" onClick="{{{{ uy }}}}" aria-label="Yopish" style="background: rgba(255,255,255,.5); color: {I}">{X}</button></div>
<p style="font-size: 15px; font-weight: 500; margin: 14px 0 6px">{{{{ kNom }}}}</p>
<h1 style="font-size: 31px; line-height: 37px; letter-spacing: -.9px; font-weight: 700; margin: 0 10px 0 0; min-height: 74px; text-wrap: balance">{{{{ kGap }}}}</h1>
<div style="display: flex; gap: 10px; margin: 18px 10px 0 0"><button class="katta" onClick="{{{{ ha }}}}" style="background: {I}; color: #FFFFFF">Ha</button><button class="katta" onClick="{{{{ yoq }}}}" style="background: #FFFFFF; color: {I}">Hali yoʻq</button></div><img src="./img/jav-ali.svg" alt="" style="display: block; width: 390px; height: 150px; margin: 14px 0 0 -22px"></div>
<div style="padding: 22px 22px 22px">
<h2 class="h2">Vazni nechchi?</h2>
<div style="display: flex; align-items: center; gap: 14px; margin: 14px 0 4px"><div><p style="font-size: 30px; font-weight: 800; letter-spacing: -1px; margin: 0; line-height: 34px">{{{{ vazn }}}} kg</p><p class="kichik" style="color: {I}">{{{{ vMatn }}}}</p></div></div>
<div style="position: relative; height: 56px"><div style="position: absolute; left: 0; right: 0; top: 22px; height: 12px; border-radius: 6px; background: #EBEFFC"></div><div style="position: absolute; left: 23%; width: 45%; top: 22px; height: 12px; background: #9DB2FF"></div><input type="range" min="6" max="16" step="0.1" value="{{{{ vNum }}}}" onChange="{{{{ vSur }}}}" aria-label="Vazn, kg" style="position: absolute; left: 0; top: 0; width: 100%; height: 56px; margin: 0; background: transparent; accent-color: {K}; opacity: .98"></div>
<div style="display: flex; justify-content: space-between"><p class="kichik">Oʻgʻil bola, 15 oy</p><p class="kichik">odatda 8,3–12,8 kg</p></div>
<p class="p" style="margin-top: 18px; font-size: 16px; line-height: 23px">Muhimi bitta raqam emas, oʻsib borishi.</p>
<p class="kichik" style="margin-top: 12px">CDC va JSST maʼlumoti asosida. Qoralama.</p>
</div></div></sc-if>
</div>
'''
js='const SAVOL='+SAVOL+';\nconst KON='+KON+';\nconst QAD='+QAD+''';
class Component extends DCLogic {
constructor(p){super(p);this.state={s:(p&&p.screen)||'uy',q:p&&p.qadam!=null?+p.qadam:0,j:(p&&p.savol)||'jahl',k:0,v:10.3};}
renderVals(){
const t=this.state,go=(o)=>()=>this.setState(o),j=SAVOL.find(x=>x.id===t.j)||SAVOL[0],r=j.r,ich=t.v>=8.3&&t.v<=12.8;
const kn=()=>this.setState({k:(t.k+1)%KON.length});
return {bUy:t.s==='uy',bJavob:t.s==='javob',bOyin:t.s==='oyin',bAli:t.s==='ali',uy:go({s:'uy'}),oyin:go({s:'oyin',q:0}),ali:go({s:'ali'}),birinchi:go({s:'javob',j:'jahl'}),
savollar:SAVOL.map(x=>({y:x.y,och:go({s:'javob',j:x.id})})),
j,jy:r==='yashil',js:r==='sariq',jq:r==='qizil',fon:{yashil:'#E3F4EA',sariq:'#FFF3D1',qizil:'#FFE6E1'}[r],ust:r==='sariq'?'#0F1B3D':'#FFFFFF',yuqori:'',
jRang:r==='sariq'?'#0F1B3D':'#FFFFFF',jChap:r==='sariq'?74:52,jTop:{yashil:108,sariq:178,qizil:104}[r],jOl:{yashil:40,sariq:28,qizil:42}[r],borQ:j.q.length>0,borD:r!=='qizil',
qRasm:'./img/jav-'+(t.q+1)+'.svg',qNom:(t.q+1)+'-qadam, jami 3',qGap:QAD[t.q].t,qTugma:t.q===2?'Tugatish':'Keyingi',
orqa:()=>t.q?this.setState({q:t.q-1}):this.setState({s:'uy'}),oldin:()=>t.q<2?this.setState({q:t.q+1}):this.setState({s:'uy'}),
kNom:(t.k+1)+'-savol, jami '+KON.length,kGap:KON[t.k].s+'mi?',ha:kn,yoq:kn,
vNum:t.v,vazn:t.v.toFixed(1).replace('.',','),vMatn:ich?'Belgilangan qism: 15 oyda odatdagi oraliq':'Oraliqdan tashqarida: shifokorga koʻrsating',vSur:(e)=>this.setState({v:+e.target.value})};
}
}
'''
KF='input[type=range]{-webkit-appearance:none;appearance:none}input[type=range]::-webkit-slider-runnable-track{height:56px;background:transparent}input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:34px;height:34px;margin-top:11px;border-radius:50%;background:#2743D9;border:4px solid #FFFFFF;box-shadow:0 2px 8px rgba(15,27,61,.3)}input[type=range]::-moz-range-thumb{width:28px;height:28px;border-radius:50%;background:#2743D9;border:4px solid #FFFFFF}'
dc('Javob.dc.html','2. Javob',F,css,tpl,js,{'screen':{'editor':None},'qadam':{'editor':None},'savol':{'editor':None}},kf=KF,rasmlar={'qRasm':['jav-1','jav-2','jav-3']})
for f,s,a in (('Javob-yashil','Javob: odatiy',{'screen':'javob','savol':'jahl'}),('Javob-sariq','Javob: kuzating',{'screen':'javob','savol':'tish'}),('Javob-qizil','Javob: tez yordam',{'screen':'javob','savol':'bogilish'}),('Javob-oyin','Javob: oʻyin',{'screen':'oyin','qadam':'1'}),('Javob-ali','Javob: Ali',{'screen':'ali'})): nusxa(f+'.dc.html','Javob',s,a,F)
