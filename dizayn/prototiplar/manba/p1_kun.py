from yasa import *
F='family=Commissioner:wght,FLAR,VOLM@400..800,0..100,0..100'
css='''
.ildiz{position:relative;width:390px;height:844px;overflow:hidden;box-sizing:border-box;font-family:'Commissioner','Trebuchet MS',sans-serif;-webkit-font-smoothing:antialiased}
.osmon{position:absolute;inset:0;transition:background-color .7s ease}
.quyosh{position:absolute;width:54px;height:54px;border-radius:50%;transition:left .7s ease,top .7s ease,background-color .7s ease;box-shadow:0 0 0 22px rgba(255,255,255,.22),0 0 0 52px rgba(255,255,255,.16),0 0 0 92px rgba(255,255,255,.10)}
.bosh{position:absolute;left:24px;right:12px;top:14px;display:flex;justify-content:space-between;align-items:center;height:44px;z-index:3}
.ism{font-size:17px;font-weight:700}
.payt{position:absolute;width:64px;height:52px;border:0;background:transparent;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:6px;font-family:inherit;font-size:13px;cursor:pointer;z-index:3}
.nuqta{width:10px;height:10px;border-radius:50%;background:currentColor;display:block}
.sahna{position:absolute;left:0;top:178px;width:390px;height:360px;display:block}
.panel{position:absolute;left:0;right:0;bottom:0;height:307px;padding:20px 24px 74px;box-sizing:border-box;display:flex;flex-direction:column;transition:background-color .7s ease,color .7s ease}
.yorliq{font-size:15px;font-weight:600;margin:0 0 8px}
.gap{font-size:25px;line-height:31px;font-weight:700;margin:0;letter-spacing:-.2px;font-variation-settings:'FLAR' 100,'VOLM' 100;text-wrap:pretty}
.tugma{height:54px;border:0;border-radius:27px;font-family:inherit;font-size:17px;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0 26px;color:#2E1A1E}
.qator{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:auto}
.izoh{font-size:14px;font-weight:500;line-height:19px;margin:0}
.menyu{position:absolute;left:0;right:0;bottom:0;height:66px;display:flex;padding:0 16px 8px;box-sizing:border-box;z-index:4}
.band{flex:1;border:0;background:transparent;font-family:inherit;font-size:14px;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:0}
.x{width:44px;height:44px;border:0;background:rgba(255,255,255,.55);border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;color:#2E1A1E}
.varaq{position:absolute;inset:0;padding:74px 24px 90px;box-sizing:border-box;overflow-y:auto;overflow-x:hidden;scrollbar-width:none}
.h1{font-size:33px;line-height:38px;font-weight:700;letter-spacing:-.4px;margin:0;font-variation-settings:'FLAR' 100,'VOLM' 100;text-wrap:balance}
.savol{width:100%;min-height:62px;border:0;border-radius:20px;font-family:inherit;font-size:18px;font-weight:600;color:#12324A;display:flex;align-items:center;justify-content:space-between;padding:0 20px;cursor:pointer;text-align:left}
'''
MB='''<nav class="menyu" aria-label="Asosiy menyu">
<button class="band" onClick="{{ kun }}" style="color: {{ siyoh }}; font-weight: {{ w1 }}; opacity: {{ o1 }}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 17h18M6 17a6 6 0 0 1 12 0M12 7V4M5 10 3.4 8.4M19 10l1.6-1.6M8 21h8"></path></svg>Kun</button>
<button class="band" onClick="{{ savollar }}" style="color: {{ siyoh }}; font-weight: {{ w2 }}; opacity: {{ o2 }}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H11l-5 4v-4H4z"></path><path d="M9.8 9a2.2 2.2 0 1 1 2.9 2.1c-.5.2-.7.5-.7 1"></path></svg>Savol</button>
<button class="band" onClick="{{ ali }}" style="color: {{ siyoh }}; font-weight: {{ w3 }}; opacity: {{ o3 }}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19 9 8l4 6 3-4 5 9z"></path></svg>Ali</button>
</nav>'''
tpl=f'''
<div class="ildiz">
<sc-if value="{{{{ bKun }}}}" hint-placeholder-val="{{{{ true }}}}">
<div class="osmon" style="background-color: {{{{ osmon }}}}"></div>
<div class="quyosh" style="left: {{{{ qx }}}}px; top: {{{{ qy }}}}px; background-color: {{{{ quyosh }}}}"></div>
<header class="bosh" style="color: {{{{ ust }}}}"><span class="ism">Ali, 15 oylik</span></header>
<sc-for list="{{{{ paytlar }}}}" as="p" hint-placeholder-count="5"><button class="payt" onClick="{{{{ p.tanla }}}}" aria-label="{{{{ p.nom }}}}" aria-pressed="{{{{ p.shu }}}}" style="left: {{{{ p.x }}}}px; top: {{{{ p.y }}}}px; color: {{{{ ust }}}}; font-weight: {{{{ p.w }}}}"><span class="nuqta" style="opacity: {{{{ p.n }}}}"></span><span>{{{{ p.nom }}}}</span></button></sc-for>
<img class="sahna" src="{{{{ rasm }}}}" alt="{{{{ alt }}}}">
<section class="panel" style="background-color: {{{{ panel }}}}; color: {{{{ siyoh }}}}">
<p class="yorliq">{{{{ yorliq }}}}</p>
<h1 class="gap">{{{{ gap }}}}</h1>
<div class="qator"><p class="izoh">{{{{ izoh }}}}</p><button class="tugma" onClick="{{{{ boshla }}}}" style="background: {{{{ tugma }}}}">Qanday qilinadi</button></div>
</section>
</sc-if>

<sc-if value="{{{{ bOyin }}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="osmon" style="background-color: {{{{ osmon }}}}"></div>
<div class="quyosh" style="left: {{{{ ox }}}}px; top: {{{{ oy }}}}px; background-color: {{{{ quyosh }}}}"></div>
<header class="bosh" style="color: {{{{ ust }}}}"><span class="ism">{{{{ qSar }}}}</span><button class="x" onClick="{{{{ kun }}}}" aria-label="Yopish"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15"></path></svg></button></header>
<img class="sahna" src="{{{{ qRasm }}}}" alt="">
<section class="panel" style="background-color: {{{{ panel }}}}; color: {{{{ vSiyoh }}}}; padding-bottom: 24px">
<p class="yorliq">{{{{ qNom }}}}</p>
<h1 class="gap" style="font-size: 28px; line-height: 35px">{{{{ qGap }}}}</h1>
<p class="izoh" style="margin-top: 12px">{{{{ qIzoh }}}}</p>
<div class="qator"><button class="tugma" onClick="{{{{ orqa }}}}" style="background: transparent; color: {{{{ vSiyoh }}}}; padding: 0 8px">Orqaga</button><button class="tugma" onClick="{{{{ oldin }}}}" style="background: {{{{ tugma }}}}; min-width: 170px">{{{{ qTugma }}}}</button></div>
</section>
</sc-if>

<sc-if value="{{{{ bSavol }}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="osmon" style="background-color: #BFE3F2"></div>
<img src="./img/kun-manzara.svg" alt="" style="position: absolute; left: 0; bottom: 0; width: 390px; height: 220px">
<div class="varaq" style="color: #12324A; display: flex; flex-direction: column">
<h1 class="h1">Hozir nima boʻlyapti?</h1>
<label style="display: flex; align-items: center; gap: 10px; height: 54px; margin: 22px 0 22px; padding: 0 18px; border-radius: 27px; background: #FFFFFF"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#12324A" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="9.5" cy="9.5" r="6.5"></circle><path d="m15 15 4.5 4.5"></path></svg><input type="text" aria-label="Savolingizni yozing" placeholder="Savolingizni yozing" style="border: 0; outline: 0; font-family: inherit; font-size: 17px; width: 100%; background: transparent; color: #12324A"></label>
<p class="yorliq" style="margin-bottom: 10px">15 oylik uchun savollar</p>
<div style="display: flex; flex-direction: column; gap: 8px"><sc-for list="{{{{ savolList }}}}" as="q" hint-placeholder-count="5"><button class="savol" onClick="{{{{ q.och }}}}" style="background: {{{{ q.fon }}}}"><span>{{{{ q.y }}}}</span><svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="#12324A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 3 6 6-6 6"></path></svg></button></sc-for></div>
</div>
</sc-if>

<sc-if value="{{{{ bJavob }}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="osmon" style="background-color: {{{{ jFon }}}}"></div>
<div data-scr="1" class="varaq" style="color: #1E2B33; padding-top: 14px">
<div style="display: flex; justify-content: space-between; align-items: center; margin-right: -12px"><span class="ism">{{{{ j.y }}}}</span><button class="x" onClick="{{{{ savollar }}}}" aria-label="Yopish"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15"></path></svg></button></div>
<div style="display: flex; align-items: center; gap: 14px; margin: 34px 0 16px"><svg width="58" height="58" viewBox="0 0 58 58" aria-hidden="true"><sc-if value="{{{{ jy }}}}"><circle cx="29" cy="29" r="27" fill="#1E7F53"></circle></sc-if><sc-if value="{{{{ js }}}}"><path d="M29 5 56 53H2z" fill="#E9A400" stroke="#E9A400" stroke-width="4" stroke-linejoin="round"></path></sc-if><sc-if value="{{{{ jq }}}}"><rect x="4" y="4" width="50" height="50" rx="4" fill="#C8301F"></rect></sc-if></svg><span style="font-size: 17px; font-weight: 700; line-height: 22px">{{{{ j.h }}}}</span></div>
<h1 class="gap" style="font-size: 27px; line-height: 34px">{{{{ j.j }}}}</h1>
<sc-if value="{{{{ borQ }}}}"><div style="background: #FFFFFF; border-radius: 24px; padding: 20px 20px 8px; margin-top: 26px"><h2 style="font-size: 17px; margin: 0 0 6px">Nima qilay?</h2><sc-for list="{{{{ j.q }}}}" as="n" hint-placeholder-count="3"><p style="font-size: 16px; line-height: 23px; margin: 0; padding: 10px 0">{{{{ n }}}}</p></sc-for></div></sc-if>
<div style="background: rgba(255,255,255,.6); border-radius: 24px; padding: 18px 20px; margin-top: 12px"><h2 style="font-size: 17px; margin: 0 0 6px">Shifokorga qachon?</h2><p style="font-size: 16px; line-height: 23px; margin: 0">{{{{ j.d }}}}</p></div>
<p class="izoh" style="margin: 16px 0 10px">Qoralama: shifokor hali tekshirmagan.</p>
</div>
</sc-if>

<sc-if value="{{{{ bAli }}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="osmon" style="background-color: #FFE08F"></div>
<svg width="390" height="250" viewBox="0 0 390 250" style="position: absolute; left: 0; top: 0" aria-hidden="true"><circle cx="292" cy="96" r="92" fill="#FFE9AE"></circle><circle cx="292" cy="96" r="56" fill="#FFF1C9"></circle><circle cx="292" cy="96" r="28" fill="#FF9E2C"></circle><path d="M0 214 60 150l44 34 66-78 60 74 44-34 60 58 56-34v66H0z" fill="#EFC873"></path><path d="M0 238 70 192l60 30 62-44 70 48 56-30 72 34v20H0z" fill="#7FA05A"></path></svg>
<div data-scr="1" class="varaq" style="color: #3A2B10; padding: 74px 0 66px; display: flex; flex-direction: column">
<h1 class="h1" style="padding: 0 24px">Ali<br>15 oylik</h1>
<div style="margin-top: 92px; background: #FFF8E3; padding: 22px 24px 24px; flex: 1 0 auto">
<h2 style="font-size: 19px; margin: 0 0 14px">Oʻgʻil bola, 15 oy: odatda shu oraliqda</h2>
<div style="display: flex; gap: 12px"><div style="flex: 1; background: #FFE08F; border-radius: 18px; padding: 14px 16px"><p class="izoh">Vazni</p><p style="font-size: 23px; font-weight: 800; margin: 4px 0 0">8,3–12,8 kg</p></div><div style="flex: 1; background: #FFE08F; border-radius: 18px; padding: 14px 16px"><p class="izoh">Boʻyi</p><p style="font-size: 23px; font-weight: 800; margin: 4px 0 0">74–84 sm</p></div></div>
<h2 style="font-size: 19px; margin: 26px 0 4px">Shu yoshda odatda</h2>
<sc-for list="{{{{ kon }}}}" as="k" hint-placeholder-count="4"><div style="display: flex; align-items: center; gap: 12px; min-height: 62px; border-bottom: 1px solid #EAD9A4"><span style="flex: 1; font-size: 16px; line-height: 21px; font-weight: 500">{{{{ k.s }}}}</span><button onClick="{{{{ k.bos }}}}" aria-pressed="{{{{ k.ha }}}}" style="display: flex; align-items: center; justify-content: center; gap: 6px; width: 78px; height: 44px; border: 0; border-radius: 22px; font-family: inherit; font-size: 15px; font-weight: 700; cursor: pointer; background: {{{{ k.fon }}}}; color: {{{{ k.rang }}}}"><sc-if value="{{{{ k.ha }}}}" hint-placeholder-val="{{{{ false }}}}"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m2.5 8.5 3.6 3.6L13.5 4.5"></path></svg></sc-if>{{{{ k.m }}}}</button></div></sc-for>
<p class="izoh" style="margin-top: 14px">CDC va JSST maʼlumoti asosida. Qoralama.</p>
</div></div>
</sc-if>
<sc-if value="{{{{ menyu }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="position: absolute; left: 0; right: 0; bottom: 0; height: 66px; background: {{{{ mFon }}}}"></div>{MB}</sc-if>
</div>
'''
js='''
const SAVOL='''+SAVOL+''';
const KON='''+KON+''';
const QADAM={
tong:['Bola nimaga qarayotganini payqang va oʻsha narsani nomlang.','Ishni ovoz chiqarib tasvirlang: «Endi paypogʻingni kiyamiz — bitta, ikkita».','Tovush chiqarsa, javob bering va jim turib uning navbatini kuting.'],
tush:['Bola qarayotgan yoki koʻrsatgan narsaga siz ham qarang.','Narsani aniq va qisqa nomlang: «Bu — mushuk».','U tovush chiqarsa, kuting va javob bering — navbatma-navbat.','Kundalik ishlarni sharhlab boring: «Endi qoʻlni yuvamiz».'],
sayr:['Bir qoʻlidan ushlab, zinadan sekin chiqing va sanang: «Bir, ikki, uch».','Pastga orqasi bilan emaklab yoki qoʻlingizni ushlab tushsin.','Tezligini emas, harakatini maqtang.'],
oqshom:['Oʻz burningizga tegib ayting: «Mening burnim!»','Bolaning burniga tegib ayting: «Sening burning!»','Soʻrang: «Burning qani?» va kuting.'],
uyqu:['Bolani tizzangizga oʻtqazing.','Rasmni koʻrsatib nomlang va tovushini chiqaring: «Mushuk — miyov».','Koʻrsatsa yoki tovush chiqarsa, javob bering va soʻzni kengaytiring.','Oxirigacha oʻqish shart emas — qiziqishiga ergashing.']};
const XAVF={sayr:'Siz doim bolaning pastki tomonida turing.'};
const NOM={tong:'Suhbat',tush:'Nomini ayt',sayr:'Zinapoyada',oqshom:'Burning qani?',uyqu:'Birga kitob'};
const VAQT=[
{nom:'Tong',yorliq:'Tong, uygʻonganda',gap:'Bola nimaga qarasa, oʻsha narsani nomlang.',izoh:'Kun davomida',osmon:'#FCD9C4',quyosh:'#FF9F5A',panel:'#FFEEE6',siyoh:'#3A2233',ust:'#3A2233',tugma:'#FF9F5A',r:'tong',alt:'Ona bola qarayotgan ayiqchani nomlayapti'},
{nom:'Tush',yorliq:'Tush, qoʻl yuvganda',gap:'Ishni aytib boring: «Endi qoʻlni yuvamiz».',izoh:'Kun davomida',osmon:'#BFE3F2',quyosh:'#FFC93C',panel:'#E9F6FB',siyoh:'#12324A',ust:'#12324A',tugma:'#FFC93C',r:'tush',alt:'Ona bolaning qoʻliga suv quyyapti'},
{nom:'Sayr',yorliq:'Sayr, zinapoyada',gap:'Qoʻlidan ushlab, sanab chiqing: «Bir, ikki, uch».',izoh:'5 daqiqa',osmon:'#FFE08F',quyosh:'#FF9E2C',panel:'#FFF4D6',siyoh:'#3F2E12',ust:'#3F2E12',tugma:'#FF9E2C',r:'sayr',alt:'Ona bolani zinaga yetaklab chiqyapti'},
{nom:'Oqshom',yorliq:'Oqshom, oʻyin vaqti',gap:'Burniga tegib nomlang, soʻng soʻrang: «Burning qani?»',izoh:'3 daqiqa',osmon:'#F2937E',quyosh:'#FFC46B',panel:'#3F2A54',siyoh:'#FFEFE4',ust:'#3A1B2B',tugma:'#FFC46B',r:'oqshom',alt:'Ona bolaning burniga tegib oʻynayapti'},
{nom:'Uyqu',yorliq:'Uyqu oldidan, kitob',gap:'Rasmni nomlang va tovushini ayting: «Mushuk — miyov».',izoh:'10 daqiqa',osmon:'#1C2757',quyosh:'#FFE9B0',panel:'#121A3F',siyoh:'#EAF0FF',ust:'#EAF0FF',tugma:'#FFE9B0',r:'uyqu',alt:'Ona bola bilan kitob koʻryapti'}
];
const X=[8,86,163,240,318],Y=[92,66,56,66,92];
class Component extends DCLogic {
constructor(p){super(p);this.state={ha:(p&&p.screen==='ali')?{1:true,5:true}:{},s:(p&&p.screen)||'kun',v:p&&p.payt!=null?+p.payt:3,q:p&&p.qadam!=null?+p.qadam:0,j:(p&&p.savol)||'jahl'};}
renderVals(){
const t=this.state,go=(o)=>()=>this.setState(o),v=VAQT[t.v],j=SAVOL.find(x=>x.id===t.j)||SAVOL[0],s=t.s;
const n=QADAM[v.r].length;
const m={kun:'kun',savol:'savol',javob:'savol',ali:'ali'}[s];
return {...v,bKun:s==='kun',bOyin:s==='oyin',bSavol:s==='savol',bJavob:s==='javob',bAli:s==='ali',menyu:s!=='oyin',
siyoh:s==='kun'?v.siyoh:s==='ali'?'#3A2B10':s==='savol'?'#FFFFFF':'#12324A',mFon:s==='kun'?v.panel:s==='ali'?'#FFF8E3':s==='savol'?'#2F6B50':this.fon(j.r),
kun:go({s:'kun'}),savollar:go({s:'savol'}),ali:go({s:'ali'}),
w1:m==='kun'?800:500,w2:m==='savol'?800:500,w3:m==='ali'?800:500,o1:m==='kun'?1:.82,o2:m==='savol'?1:.82,o3:m==='ali'?1:.82,
paytlar:VAQT.map((p,i)=>({nom:p.nom,x:X[i],y:Y[i],w:i===t.v?800:500,n:i===t.v?0:.7,shu:i===t.v,tanla:go({v:i})})),
qx:X[t.v]+5,qy:Y[t.v]-24,rasm:'./img/kun-'+v.r+'.svg',
boshla:go({s:'oyin',q:0}),
vSiyoh:v.siyoh,qSar:NOM[v.r],ox:40+t.q*(256/(n-1)),oy:92-34*Math.sin(Math.PI*t.q/(n-1)),qRasm:'./img/kun-'+v.r+'-'+(t.q+1)+'.svg',qNom:(t.q+1)+'-qadam, jami '+n,qGap:QADAM[v.r][t.q],
qIzoh:XAVF[v.r]||(v.r==='oqshom'&&t.q===2?'Har necha kunda yangi aʼzo qoʻshing: koʻz, quloq, qoʻl, oyoq.':'Hech narsa kerak emas.'),
qTugma:t.q===n-1?'Tugatish':'Keyingi',orqa:()=>t.q?this.setState({q:t.q-1}):this.setState({s:'kun'}),oldin:()=>t.q<n-1?this.setState({q:t.q+1}):this.setState({s:'kun'}),
savolList:SAVOL.map((x,i)=>({y:x.y,fon:['#E3F3FA','#E3F3FA','#E3F3FA','#E3F3FA','#E3F3FA'][i],och:go({s:'javob',j:x.id})})),
j,jy:j.r==='yashil',js:j.r==='sariq',jq:j.r==='qizil',jFon:this.fon(j.r),borQ:j.q.length>0,
kon:KON.slice(0,6).map((k,i)=>({s:k.s,ha:!!t.ha[i],m:'Ha',fon:t.ha[i]?'#4F7638':'#F4E3AE',rang:t.ha[i]?'#FFFFFF':'#3A2B10',bos:()=>this.setState({ha:{...t.ha,[i]:!t.ha[i]}})}))};
}
fon(r){return {yashil:'#CFEBDB',sariq:'#FFEBB3',qizil:'#FBD5CD'}[r];}
}
'''
dc('Main.dc.html','1. Kun',F,css,tpl,js,{'screen':{'editor':None,'default':'kun'},'payt':{'editor':None},'qadam':{'editor':None},'savol':{'editor':None}},rasmlar={'rasm':['kun-'+p for p in('tong','tush','sayr','oqshom','uyqu')],'qRasm':[f'kun-{p}-{i}' for p,n in(('tong',3),('tush',4),('sayr',3),('oqshom',3),('uyqu',4)) for i in range(1,n+1)]})
nusxa('Kun-tong.dc.html','Main','Kun: tong',{'screen':'kun','payt':'0'},F)
nusxa('Kun-uyqu.dc.html','Main','Kun: uyqu oldidan',{'screen':'kun','payt':'4'},F)
nusxa('Kun-oyin.dc.html','Main','Kun: oʻyin qadami',{'screen':'oyin','qadam':'1'},F)
nusxa('Kun-savol.dc.html','Main','Kun: savollar',{'screen':'savol'},F)
nusxa('Kun-javob.dc.html','Main','Kun: javob',{'screen':'javob','savol':'jahl'},F)
nusxa('Kun-ali.dc.html','Main','Kun: Ali',{'screen':'ali'},F)
