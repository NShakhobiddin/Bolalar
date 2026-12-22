from yasa import *; from rasm import yangila; import math
F='family=Montserrat+Alternates:wght@500;600;700'
SI,XU,YA,OQ='#1E3A2B','#F0592B','#DDE8C9','#FFFFFF'
def fayl(n,w,h,t): open(PR+f'img/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{t}</svg>')
# beshik: yarim doira kosa, adras yoʻllari, bola boshi, dasta
def beshik():
    s='<defs><clipPath id="k"><path d="M40 150H280A120 120 0 0 1 40 150Z"/></clipPath></defs>'
    s+=f'<path d="M52 150C52 40 104 22 160 22S268 40 268 150" fill="none" stroke="{SI}" stroke-width="11" stroke-linecap="round"/>'
    for x,l,c,sh in ((112,34,XU,'c'),(160,44,'#F6B73C','t'),(208,34,'#6FA57C','q')):
        y=22+(10 if x!=160 else 0)
        s+=f'<path d="M{x} {y}v{l}" stroke="{SI}" stroke-width="3"/>'
        if sh=='c': s+=f'<circle cx="{x}" cy="{y+l+9}" r="10" fill="{c}"/>'
        elif sh=='t': s+=f'<path d="M{x} {y+l-3}l13 22h-26z" fill="{c}"/>'
        else: s+=f'<rect x="{x-9}" y="{y+l}" width="18" height="18" rx="2" fill="{c}"/>'
    # yostiq, bosh, koʻrpa
    s+='<ellipse cx="112" cy="146" rx="60" ry="26" fill="#FFFFFF"/><circle cx="120" cy="124" r="36" fill="#EDBE98"/><circle cx="86" cy="130" r="7" fill="#EDBE98"/><circle cx="154" cy="130" r="7" fill="#EDBE98"/>'
    s+=f'<path d="M112 90 q8 -16 18 -6 q-6 2 -4 8z" fill="{SI}"/><path d="M102 126q6 6 12 0M126 126q6 6 12 0M114 140q6 5 12 0" fill="none" stroke="{SI}" stroke-width="3" stroke-linecap="round"/><circle cx="99" cy="137" r="5" fill="#EF9A84"/><circle cx="141" cy="137" r="5" fill="#EF9A84"/>'
    s+='<path d="M146 152c10-34 44-44 78-40 26 3 46 18 50 40z" fill="#F6B73C"/><path d="M176 121c10 6 14 18 12 31M206 112c12 8 16 24 14 40M238 116c10 8 14 22 12 36" stroke="#DE9420" stroke-width="4" fill="none" stroke-linecap="round"/>'
    s+=f'<path d="M40 150H280A120 120 0 0 1 40 150Z" fill="{XU}"/><g clip-path="url(#k)">'
    for i in range(9):   # adras: toʻlqinli uchli dogʻlar
        x=52+i*27
        s+=f'<path d="M{x} 160c14 18 14 34 0 52-14-18-14-34 0-52z" fill="{["#FFFFFF","#F6B73C","#1E3A2B"][i%3]}"/><path d="M{x} 170c8 12 8 20 0 32-8-12-8-20 0-32z" fill="{XU}"/>'
    s+=f'</g><rect x="30" y="142" width="260" height="16" rx="8" fill="{SI}"/>'
    return s
fayl('tov-beshik',320,280,beshik()); SI='#6E9A80'; fayl('tov-beshik-tun',320,280,beshik()); SI='#1E3A2B'
PAL={'#7CC2B4':'#F0592B','#FFC21A':'#F6B73C','#F4C9A6':'#EDBE98','#FFF0BF':'#FFE8C8','#FF9A8B':'#EF9A84','#E66F8A':'#D9452A','#FF4A3D':'#D9452A','#6495E6':'#3F7F5C'}
for i in (1,2,3): open(PR+f'img/tov-{i}.svg','w').write(yangila(f'a_burun-{i}',PAL,'#1E3A2B','#1E2A22',pre=f't{i}'))
css='''
.ildiz{position:relative;width:390px;height:844px;overflow:hidden;box-sizing:border-box;font-family:'Montserrat Alternates','Segoe UI',sans-serif;-webkit-font-smoothing:antialiased;transition:background-color .5s,color .5s}
.dum{width:64px;height:64px;border:0;border-radius:32px;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;background:transparent;color:inherit}
.band{flex:1;border:0;background:transparent;font-family:inherit;font-size:16px;height:56px;cursor:pointer;padding:0;color:inherit}
.hozir{font-size:28px;line-height:36px;font-weight:700;letter-spacing:-.6px;margin:0;text-wrap:balance}
.keyin{font-size:17px;line-height:24px;font-weight:500;margin:14px 0 0;text-wrap:pretty}
'''
W2='width="30" height="30" viewBox="0 0 30 30" fill="currentColor" aria-hidden="true"'
OLDIN=f'<svg {W2}><path d="M6 5.5v19L19 15zM21 5h4v20h-4z"></path></svg>'; ORQA=f'<svg {W2}><path d="M24 5.5v19L11 15zM5 5h4v20H5z"></path></svg>'
tpl=f'''
<div class="ildiz" style="background: {{{{ fon }}}}; color: {{{{ siyoh }}}}">
<div style="position: absolute; left: 24px; right: 12px; top: 12px; height: 48px; display: flex; align-items: center; justify-content: space-between"><span style="font-size: 17px; font-weight: 700">{{{{ nom }}}}</span><button class="dum" style="width: 48px; height: 48px" onClick="{{{{ tunAlmash }}}}" aria-label="{{{{ tunNom }}}}"><svg width="26" height="26" viewBox="0 0 26 26" fill="currentColor" aria-hidden="true"><path d="M20.5 16.6A9 9 0 0 1 9.4 5.5 9 9 0 1 0 20.5 16.6z"></path></svg></button></div>

<sc-if value="{{{{ bPleyer }}}}" hint-placeholder-val="{{{{ true }}}}"><div>
<div style="position: absolute; left: 0; top: 60px; width: 390px; height: 382px; overflow: hidden" aria-hidden="true">
<sc-for list="{{{{ yoylar }}}}" as="y" hint-placeholder-count="4"><div style="position: absolute; box-sizing: border-box; left: {{{{ y.l }}}}px; top: {{{{ y.t }}}}px; width: {{{{ y.d }}}}px; height: {{{{ y.d }}}}px; border-radius: 50%; border: 9px solid {{{{ y.c }}}}; clip-path: polygon(50% 50%, 8% 100%, 92% 100%); transition: border-color .5s"></div></sc-for>
<sc-if value="{{{{ bBeshik }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="position: absolute; left: 35px; top: 0; width: 320px; height: 280px; transform-origin: 160px 150px; animation: tebran 3.6s ease-in-out infinite; animation-play-state: {{{{ ps }}}}"><img src="{{{{ beshik }}}}" alt="" style="width: 320px; height: 280px; display: block"></div></sc-if>
<sc-if value="{{{{ bRasm }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; left: 55px; top: 0; width: 280px; height: 280px; border-radius: 50%; background: {{{{ doira }}}}; overflow: hidden"><img src="{{{{ rasmi }}}}" alt="" style="position: absolute; left: 0; top: 14px; width: 280px; height: 246px"></div></sc-if>
<sc-if value="{{{{ bShakl }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; left: 95px; top: 28px; width: 200px; height: 200px"><img src="{{{{ shakl }}}}" alt="" style="width: 200px; height: 200px; display: block"></div></sc-if>
</div>
<div style="position: absolute; left: 24px; right: 24px; top: 446px; height: 220px; overflow: hidden" aria-live="polite"><sc-if value="{{{{ bShakl }}}}" hint-placeholder-val="{{{{ false }}}}"><p style="font-size: 17px; line-height: 22px; font-weight: 700; margin: 0 0 8px">{{{{ holat }}}}</p></sc-if><p class="hozir">{{{{ hozir }}}}</p><p class="keyin" style="color: {{{{ xira }}}}">{{{{ keyin }}}}</p></div>
<div style="position: absolute; left: 0; right: 0; bottom: 78px; display: flex; align-items: center; justify-content: center; gap: 26px"><button class="dum" onClick="{{{{ oldingi }}}}" aria-label="Oldingi jumla">{ORQA}</button><button onClick="{{{{ almash }}}}" aria-label="{{{{ tugNom }}}}" style="width: 100px; height: 100px; border: 0; border-radius: 50px; background: {XU}; color: {SI}; display: flex; align-items: center; justify-content: center; cursor: pointer; padding: 0"><sc-if value="{{{{ toxtab }}}}" hint-placeholder-val="{{{{ true }}}}"><svg width="44" height="44" viewBox="0 0 44 44" fill="currentColor" aria-hidden="true"><path d="M13 6.5v31L38 22z"></path></svg></sc-if><sc-if value="{{{{ yuribdi }}}}" hint-placeholder-val="{{{{ false }}}}"><svg width="44" height="44" viewBox="0 0 44 44" fill="currentColor" aria-hidden="true"><path d="M10 7h8v30h-8zM26 7h8v30h-8z"></path></svg></sc-if></button><button class="dum" onClick="{{{{ keyingi }}}}" aria-label="Keyingi jumla">{OLDIN}</button></div></div></sc-if>

<sc-if value="{{{{ bSavol }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; left: 24px; right: 24px; top: 84px"><h1 class="hozir" style="font-size: 36px; line-height: 42px; letter-spacing: -1.2px">Nima bezovta qilyapti?</h1>
<div style="margin-top: 22px"><sc-for list="{{{{ savollar }}}}" as="q" hint-placeholder-count="5"><button onClick="{{{{ q.och }}}}" style="display: flex; align-items: center; gap: 16px; width: 100%; height: 84px; border: 0; background: transparent; color: inherit; font-family: inherit; font-size: 21px; font-weight: 700; letter-spacing: -.4px; text-align: left; padding: 0; cursor: pointer"><span style="width: 56px; height: 56px; border-radius: 28px; background: {XU}; color: {SI}; display: flex; align-items: center; justify-content: center; flex: none"><svg width="26" height="26" viewBox="0 0 44 44" fill="currentColor" aria-hidden="true"><path d="M13 6.5v31L38 22z"></path></svg></span><span>{{{{ q.y }}}}</span></button></sc-for></div></div></sc-if>

<sc-if value="{{{{ bQizil }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position: absolute; inset: 0; background: #C5291C; color: #FFFFFF; padding: 20px 24px; box-sizing: border-box; display: flex; flex-direction: column"><button class="dum" onClick="{{{{ savolga }}}}" aria-label="Yopish" style="width: 48px; height: 48px; background: rgba(0,0,0,.18); align-self: flex-end"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15"></path></svg></button><div style="width: 92px; height: 92px; background: #FFFFFF; margin-top: 20px" aria-hidden="true"></div><p style="font-size: 19px; font-weight: 600; margin: 26px 0 0">Boʻgʻilish xavfi: xavfli</p><h1 class="hozir" style="font-size: 33px; line-height: 41px; margin-top: 10px">Nafas ololmasa, ovozi chiqmasa, koʻkarsa — darhol tez yordam (103).</h1><a href="tel:103" style="margin-top: auto; height: 100px; border-radius: 50px; background: #FFFFFF; color: #A81F1C; font-size: 24px; font-weight: 700; display: flex; align-items: center; justify-content: center; text-decoration: none">103 ga qoʻngʻiroq</a><p style="font-size: 15px; font-weight: 500; margin: 18px 0 6px; text-align: center">Qoralama: shifokor hali tekshirmagan.</p></div></sc-if>

<sc-if value="{{{{ menyu }}}}" hint-placeholder-val="{{{{ true }}}}"><nav aria-label="Asosiy menyu" style="position: absolute; left: 10px; right: 10px; bottom: 8px; display: flex"><sc-for list="{{{{ bandlar }}}}" as="b" hint-placeholder-count="4"><button class="band" onClick="{{{{ b.och }}}}" style="font-weight: {{{{ b.w }}}}"><span>{{{{ b.n }}}}</span><span style="display: block; width: 7px; height: 7px; border-radius: 50%; margin: 5px auto 0; background: {{{{ b.c }}}}"></span></button></sc-for></nav></sc-if>
</div>
'''
sh=lambda n,t: fayl(n,200,200,t)
sh('tov-yashil','<circle cx="100" cy="100" r="96" fill="#1F7A4D"/>'); sh('tov-sariq','<path d="M100 14 190 176H10z" fill="#F6B73C" stroke="#F6B73C" stroke-width="14" stroke-linejoin="round"/>')
js='const SAVOL='+SAVOL+';\nconst QAD='+QAD+''';
const DAS={
bugun:['Ali 15 oylik. Shu yoshda odatda yordamsiz bir necha qadam tashlaydi.','Oʻz burningizga tegib ayting: «Mening burnim!»','Bolaning burniga tegib ayting: «Sening burning!»','Jahl qilish yomon tarbiya belgisi emas. 1–3 yoshda bu odatiy.'],
oyin:QAD.map(x=>x.t),
ali:['15 oyda oʻgʻil bolaning vazni odatda 8,3–12,8 kg.','Boʻyi odatda 74–84 sm.','Muhimi bitta raqam emas, oʻsib borishi.']};
class Component extends DCLogic {
constructor(p){super(p);this.state={s:(p&&p.screen)||'bugun',n:p&&p.jumla!=null?+p.jumla:0,j:(p&&p.savol)||'jahl',y:!!(p&&p.yursin),tun:!!(p&&p.tun)};}
matnlar(t){if(t.s!=='javob')return DAS[t.s]||[];const j=SAVOL.find(x=>x.id===t.j);return [j.j].concat(j.q,[j.d]);}
componentDidMount(){if(this.props&&this.props.tinch)return;this.vaqt=setInterval(()=>{const t=this.state;if(!t.y)return;const m=this.matnlar(t);if(t.n<m.length-1)this.setState({n:t.n+1});else this.setState({y:false});},3600);}
componentWillUnmount(){clearInterval(this.vaqt);}
renderVals(){
const t=this.state,go=(o)=>()=>this.setState(o),m=this.matnlar(t),j=SAVOL.find(x=>x.id===t.j)||SAVOL[0],qz=t.s==='javob'&&j.r==='qizil';
const fon=t.tun?'#12211A':'#DDE8C9',siyoh=t.tun?'#E4EDD4':'#1E3A2B',och=t.tun?'#2A4235':'#BACDA0';
const bs={bugun:'Bugun',oyin:'Oʻyin',savol:'Savol',ali:'Ali'};
return {fon,siyoh,xira:t.tun?'#A3B79A':'#48634F',doira:t.tun?'#2A4235':'#FFFFFF',
nom:{bugun:'Bugun, 3 daqiqa',oyin:'Burning qani?',savol:'Savol',ali:'Ali, 15 oylik',javob:j.y}[t.s],
bPleyer:t.s!=='savol'&&!qz,bBeshik:t.s==='bugun'||t.s==='ali',bRasm:t.s==='oyin',bShakl:t.s==='javob',bSavol:t.s==='savol',bQizil:qz,menyu:!qz,
beshik:'./img/tov-beshik'+(t.tun?'-tun':'')+'.svg',rasmi:'./img/tov-'+(t.s==='oyin'?Math.min(t.n,2)+1:1)+'.svg',shakl:'./img/tov-'+(j.r==='sariq'?'sariq':'yashil')+'.svg',holat:j.h,
yoylar:m.map((x,i)=>{const d=326+i*34;return {d,l:195-d/2,t:148-d/2,c:i<=t.n?'#F0592B':och};}),
ps:t.y?'running':'paused',toxtab:!t.y,yuribdi:t.y,tugNom:t.y?'Toʻxtatish':'Tinglash',
hozir:m[t.n]||'',keyin:m[t.n+1]||(t.s==='javob'?'Qoralama: shifokor hali tekshirmagan.':t.s==='ali'?'JSST jadvallari asosida. Qoralama.':''),
almash:()=>this.setState(t.y?{y:false}:{y:true,n:t.n>=m.length-1?0:t.n}),oldingi:()=>this.setState({n:Math.max(0,t.n-1)}),keyingi:()=>this.setState({n:Math.min(m.length-1,t.n+1)}),
tunAlmash:go({tun:!t.tun}),tunNom:t.tun?'Kunduzgi rang':'Tungi rang',savolga:go({s:'savol',y:false}),
savollar:SAVOL.map(x=>({y:x.y,och:go({s:'javob',j:x.id,n:0,y:x.r!=='qizil'})})),
bandlar:Object.keys(bs).map(k=>{const shu=t.s===k||(k==='savol'&&t.s==='javob');return {n:bs[k],w:shu?700:500,c:shu?'#F0592B':'transparent',och:go({s:k,n:0,y:false})};})};
}
}
'''
KF='@keyframes tebran{0%,50%,100%{transform:rotate(0deg)}25%{transform:rotate(-7deg)}75%{transform:rotate(7deg)}}@media (prefers-reduced-motion: reduce){*{animation:none!important}}'
E={'editor':None}
dc('Tovush.dc.html','5. Tovush',F,css,tpl,js,{'screen':E,'jumla':E,'savol':E,'yursin':E,'tun':E,'tinch':E},kf=KF,rasmlar={'beshik':['tov-beshik','tov-beshik-tun'],'rasmi':['tov-1','tov-2','tov-3'],'shakl':['tov-yashil','tov-sariq']})
for f,s,a in (('Tovush-oyin','Tovush: oʻyin',{'screen':'oyin','jumla':'1','tinch':'1'}),('Tovush-savol','Tovush: savollar',{'screen':'savol'}),('Tovush-javob','Tovush: javob',{'screen':'javob','savol':'jahl','jumla':'1','tinch':'1'}),('Tovush-qizil','Tovush: tez yordam',{'screen':'javob','savol':'bogilish'}),('Tovush-tun','Tovush: tungi',{'screen':'bugun','jumla':'3','tun':'1','tinch':'1'})): nusxa(f+'.dc.html','Tovush',s,a,F)
