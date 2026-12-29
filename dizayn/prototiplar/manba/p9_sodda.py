"""9-toʻplam (2026-12-29): «oson, sodda, tushunarli, qiziq», 5 prototip. Natija: chiqish4/.
1 Bitta narsa, 2 Bola gapiradi, 3 Hozir qanday?, 4 Komiks, 5 Rostmi?
Matnlar kontent/uz va bilim-bazasi dan (auditdan keyingi holat, 9 oy). Rasmlar: dizayn/oyinlar (harakatli) va yuzlar.py."""
import os, json, re, shutil, datetime
os.environ['CHIQ']='chiqish4'
from yasa import dc, PR, JOY
import yuzlar
ILDIZ=JOY+'/../../../'
SHR='family=Inter+Tight:wght@400;500;600;700'
C=dict(siyoh='#17131F',matn='#3A3346',kul='#635C70',bg='#EFEEF2',urgu='#C29BFB',nm='#6F38C4',och='#EEE4FE',chip='#E2E0E8',yf='#DDF1E6',sf='#FCEFC9',qf='#F9DAD6',shaf='#FBE3DB')
def r(t):
    for k,v in C.items(): t=re.sub(r'\$'+k+r'\b',v,t)
    return t
KF='''@keyframes kir{from{opacity:0;transform:translateY(14px)}}
@keyframes sakra{0%{transform:scale(.92)}60%{transform:scale(1.03)}}
@media (prefers-reduced-motion: reduce){*{transition:none!important;animation:none!important}}'''
CSS=r('''
.ekran{position: relative; width: 390px; height: 844px; box-sizing: border-box; overflow: hidden; background: $bg; color: $siyoh; font-family: 'Inter Tight', 'Helvetica Neue', Arial, system-ui, sans-serif; -webkit-font-smoothing: antialiased}
.ich{position: absolute; inset: 0; scrollbar-width: none; overflow-x: hidden; overflow-y: auto; padding: 18px 16px 124px; box-sizing: border-box}
.qora{display: flex; align-items: center; justify-content: center; gap: 10px; height: 60px; border: 0; border-radius: 30px; background: $siyoh; color: #FFFFFF; font-family: inherit; font-size: 19px; font-weight: 600; letter-spacing: -.3px; cursor: pointer; padding: 0 26px}
.oq{display: flex; align-items: center; justify-content: center; gap: 8px; height: 56px; border: 0; border-radius: 28px; background: #FFFFFF; color: $siyoh; font-family: inherit; font-size: 18px; font-weight: 600; letter-spacing: -.3px; cursor: pointer; padding: 0 20px}
.dum{display: flex; align-items: center; justify-content: center; width: 48px; height: 48px; border: 0; border-radius: 50%; background: #FFFFFF; color: $siyoh; cursor: pointer; padding: 0; flex: none}
.karta{background: #FFFFFF; border-radius: 26px; box-shadow: 0 10px 28px rgba(40,24,72,.06)}
.h1{margin: 0; font-weight: 600; letter-spacing: -1.1px; text-wrap: balance}
.kich{margin: 0; font-size: 14px; line-height: 19px; color: $kul}
.p{margin: 0; font-size: 17px; line-height: 24px; color: $matn}
.menyu{position: absolute; left: 24px; right: 24px; bottom: 18px; height: 68px; border-radius: 34px; background: rgba(255,255,255,.95); box-shadow: 0 0 0 1px rgba(40,24,72,.05), 0 12px 32px rgba(40,24,72,.14); display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); z-index: 5}
.mb{border: 0; background: transparent; font-family: inherit; font-size: 13px; font-weight: 500; cursor: pointer; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; padding: 0}
''')
B=lambda d,n=22,w=2,f='none': f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" fill="{f}" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none">{d}</svg>'
ONG='<path d="M5 12h14M13 6l6 6-6 6"></path>'; CHAP='<path d="M19 12H5M11 6l-6 6 6 6"></path>'; XOCH='<path d="M6 6l12 12M18 6L6 18"></path>'; HA='<path d="M5 12.500l4.500 4.500L19 7.500"></path>'
QALQ='<path d="M12 3.500 19 6v5.500c0 4.300-2.900 7.400-7 9-4.100-1.600-7-4.700-7-9V6z"></path><path d="m9 12 2.200 2.200L15.200 10"></path>'
QAYT='<path d="M4 11a8 8 0 1 1 2.300 5.700M4 11V5.500M4 11h5.500"></path>'
MB=[('uy','Bugun','<path d="M4 11.500 12 5l8 6.500V19a1.500 1.500 0 0 1-1.500 1.500h-13A1.500 1.500 0 0 1 4 19z"></path><path d="M9.800 20.500V15h4.400v5.500"></path>'),
 ('oyin','Oʻyin','<rect x="8" y="3.500" width="8" height="8" rx="2"></rect><rect x="3.500" y="12.500" width="8" height="8" rx="2"></rect><rect x="12.500" y="12.500" width="8" height="8" rx="2"></rect>'),
 ('savol','Savol','<path d="M12 4c5 0 8.500 3.200 8.500 7.500S17 19 12 19c-1 0-2-.1-2.900-.4L5 20.500l.7-3.600C4.300 15.500 3.500 13.600 3.500 11.500 3.500 7.200 7 4 12 4z"></path><path d="M10 9.800a2 2 0 1 1 2.900 1.800c-.6.300-.9.700-.9 1.400M12 15.300v.1"></path>'),
 ('osish','Oʻsish','<path d="M12 20.500V12M12 13C12 9 9 7 4.500 7 4.500 11 7.500 13 12 13zM12 11c0-3.500 2.500-6 7.500-6 0 4.500-3 6.500-7.500 6"></path>')]
MENYU='<nav class="menyu" aria-label="Menyu">'+''.join(f'<button class="mb" onClick="{{{{ m_{i} }}}}" aria-pressed="{{{{ ma_{i} }}}}" style="color: {{{{ mc_{i} }}}}">{B(d,24,1.8)}<span>{n}</span></button>' for i,n,d in MB)+'</nav>'
IF=lambda k,t,on=False: f'<sc-if value="{{{{ {k} }}}}" hint-placeholder-val="{{{{ {"true" if on else "false"} }}}}">{t}</sc-if>'
IMG=lambda f,alt,st: f'<img src="./img/{f}.svg" alt="{alt}" style="{st}">'
DOI=lambda n,f,st='',fon='$och': f'<span style="display: block; width: {n}px; height: {n}px; border-radius: 50%; overflow: hidden; background: {fon}; flex: none; {st}"><img src="./img/{f}.svg" alt="" style="display: block; width: {n}px; height: {n}px"></span>'
BOSH=lambda ong='',rang='$siyoh': f'<div style="display: flex; align-items: center; justify-content: space-between; height: 48px"><span style="display: flex; align-items: center; gap: 11px">{DOI(46,"yuz-oddiy","","rgba(255,255,255,.7)")}<span style="font-size: 17px; font-weight: 600; letter-spacing: -.3px; color: {rang}">Ali, 9 oy</span></span>{ong}</div>'
QCH='<span style="font-size: 14px; line-height: 18px; font-weight: 500; color: $matn; background: rgba(255,255,255,.72); border-radius: 15px; padding: 6px 12px">Qoralama</span>'
QOR='<p class="kich" style="margin: 16px 6px 0">Qoralama: shifokor hali tekshirmagan.</p>'
SHAKL=lambda h,n: {'yashil':f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" aria-hidden="true" style="flex: none"><circle cx="12" cy="12" r="10" fill="#2F9E6B"></circle></svg>','sariq':f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" aria-hidden="true" style="flex: none"><path d="M10.300 3.500 1.700 18.500A2 2 0 0 0 3.400 21.500h17.200a2 2 0 0 0 1.700-3L13.700 3.500a2 2 0 0 0-3.400 0z" fill="#F0AE2C"></path></svg>','qizil':f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" aria-hidden="true" style="flex: none"><rect x="2.500" y="2.500" width="19" height="19" rx="4" fill="#D2453A"></rect></svg>'}[h]
# ---- maʼlumot (manba: kontent/uz/*.json va baza) ----
QADAM=[('a_yashir-1','Bola koʻrib turganda oʻyinchoqni roʻmol bilan yoping.'),('a_yashir-2','«Qani oʻyinchoq?» deb soʻrang va kuting.'),('a_yashir-3','Topsa, quvonib nomlang: «Mana, ayiqcha!»')]
SAVOL=[
 dict(id='ajr',f='yuz-tortin',y='Mendan ajralmaydi',h='yashil',ht='Bu meʼyoriy holat',j='9 oyda begonalardan uyalish, siz ketganda yigʻlash meʼyoriy.',q=['Qisqa va quvnoq xayrlashing; aldab, bildirmay ketmang.','Qaytib kelishingizni ayting.','Qaytgach, quchoqlab tinchlantiring.'],d='3 yoshda ham ajralganda uzoq tinchlana olmasa, koʻrikda ayting.'),
 dict(id='isi',f='yuz-isitma',y='Isitmasi bor',h='sariq',ht='Kuzating, shifokorga xabar bering',j='Isitma odatda tana infeksiyaga qarshi kurashayotganining belgisi.',q=['Yetarli suyuqlik bering.','Ogʻir kasallik belgilarini kuzatib boring.'],d='39,4°C va undan yuqori boʻlsa yoki 24 soatdan uzoq davom etsa. Isitma tushgandan keyin ham bola kasal koʻrinsa yoki ahvoli ogʻirlashsa.',
  s=['juda kasal koʻrinsa yoki odatdan tashqari uyquchan boʻlsa','boʻyni qotsa','nafasi qiyinlashsa','sababsiz toshma chiqsa','takror-takror qussa yoki ichi ketsa','tutqanoq tutsa','harorat qayta-qayta 40°C dan oshsa']),
 dict(id='tis',f='yuz-tish',y='Tishi chiqyapti',h='sariq',ht='38,3°C dan yuqori: shifokorga',j='Yengil injiqlik, koʻp soʻlak, qattiq narsani tishlash istagi va milk shishishi boʻladi.',q=['Milkini toza barmoq bilan sekin silang.','Qattiq rezina tishlagich bering, muzlatilganini emas.','Ogʻriqsizlantiruvchi gel va kahrabo marjon ishlatmang.'],d='38,3°C dan yuqori isitma: bu tish emas, boshqa sabab.'),
 dict(id='ovq',f='yuz-ovqat',y='Yangi ovqatni yemaydi',h='yashil',ht='Bu odatiy holat',j='Yangi ovqatni bir necha marta rad etish odatiy.',q=['Rad etsa ham, keyingi kunlari yana taklif qiling.'],d='Vazn olmasa, yutishda qiynalsa yoki juda oz turdagi ovqat yesa.'),
 dict(id='ism',f='yuz-qiziq',y='Ismiga qaramaydi',h='sariq',ht='Kuzating, shifokorga ayting',j='Ismini aytganda qarash 9 oylikda kutiladigan koʻnikma.',q=['Oʻyin paytida ismini aytib chaqiring.','Qarasa, jilmayib, quvonch bilan javob bering.','Turli tomondan, turli masofadan chaqiring.'],d='12 oyda ham ismiga qaramasa: eshitish va rivojlanish skriningi.'),
]
FON={'yashil':'$yf','sariq':'$sf','qizil':'$qf'}
# ---- umumiy ekranlar ----
def XAVF(t): return f'<p style="margin: 0; display: flex; gap: 10px; align-items: flex-start; font-size: 15px; line-height: 20px; color: $matn"><span style="color: $nm; display: flex">{B(QALQ,20,1.9)}</span><span>{t}</span></p>'
OYIN='<div class="ekran" style="background: linear-gradient(#F3EBFF, #DCC9FD 520px, #D3BBFC)"><div class="ich" style="overflow: hidden">'+BOSH()+'''
<h1 class="h1" style="font-size: 32px; line-height: 36px; margin: 20px 6px 0">Qayerda yashirindi?</h1><p class="kich" style="margin: 6px 6px 0; font-size: 16px; color: $matn">5 daqiqa · ayiqcha va roʻmol</p>
<div class="karta" style="margin-top: 16px; padding: 14px 14px 18px; border-radius: 32px"><div style="height: 268px; border-radius: 22px; overflow: hidden; background: #F6F1FE; position: relative">'''+''.join(IF(f'q{i}',IMG(f,t.replace('"',''),'position: absolute; left: 14px; top: -8px; width: 302px; height: 266px'),i==0) for i,(f,t) in enumerate(QADAM))+'''</div>
<p style="margin: 16px 6px 0; font-size: 22px; line-height: 27px; font-weight: 600; letter-spacing: -.5px; min-height: 81px">{{ qmatn }}</p></div>
<div style="display: flex; gap: 10px; margin-top: 14px"><button class="dum" onClick="{{ qorqaga }}" aria-label="Oldingi qadam" style="width: 60px; height: 60px">'''+B(CHAP,24)+'''</button><button class="qora" onClick="{{ qkeyin }}" style="flex: 1">{{ qtugma }}</button></div>
<div style="margin: 14px 8px 0">'''+XAVF('Roʻmolni bolaning boshiga yopmang.')+'</div></div>'+MENYU+'</div>'
def qator(s): return f'<button onClick="{{{{ s_{s["id"]} }}}}" class="karta" style="display: flex; align-items: center; gap: 14px; width: 100%; height: 88px; border: 0; padding: 0 18px 0 12px; font-family: inherit; text-align: left; cursor: pointer; color: $siyoh">{DOI(64,s["f"])}<span style="flex: 1; font-size: 20px; line-height: 24px; font-weight: 600; letter-spacing: -.4px">{s["y"]}</span><span style="color: $kul; display: flex">{B(ONG,20)}</span></button>'
SAVOLR='<div class="ekran"><div class="ich">'+BOSH()+'<h1 class="h1" style="font-size: 32px; line-height: 36px; margin: 20px 6px 18px">Nima bezovta qilyapti?</h1><div style="display: flex; flex-direction: column; gap: 10px">'+''.join(qator(s) for s in SAVOL)+'</div></div>'+MENYU+'</div>'
def javob(s,orqa='savolga'):
    yig=f'''<div style="background: {FON[s["h"]]}; padding: 18px 16px 0; height: 298px; box-sizing: border-box; position: relative; overflow: hidden"><button class="dum" onClick="{{{{ {orqa} }}}}" aria-label="Orqaga">{B(CHAP,24)}</button>
<p style="position: absolute; left: 22px; top: 84px; width: 176px; margin: 0; font-size: 28px; line-height: 31px; font-weight: 600; letter-spacing: -.8px">{s["y"]}</p>{IMG(s["f"],"","position: absolute; right: -14px; bottom: 0; width: 236px; height: 236px")}</div>'''
    t=yig+f'''<div style="position: relative; margin-top: -30px; background: $bg; border-radius: 34px 34px 0 0; padding: 14px 16px 0"><div class="karta" style="padding: 18px 20px"><p style="margin: 0; display: flex; align-items: center; gap: 11px; font-size: 19px; line-height: 23px; font-weight: 600; letter-spacing: -.3px">{SHAKL(s["h"],26)}<span>{s["ht"]}</span></p><p class="p" style="margin-top: 10px">{s["j"]}</p></div>'''
    if 's' in s: t+=f'<div style="background: $qf; border-radius: 26px; padding: 18px 20px; margin-top: 10px"><p style="margin: 0 0 8px; display: flex; align-items: center; gap: 11px; font-size: 19px; line-height: 23px; font-weight: 600; letter-spacing: -.3px">{SHAKL("qizil",24)}<span>Darhol 103 yoki 112, agar:</span></p>'+''.join(f'<p style="margin: 0; padding: 5px 0 5px 16px; position: relative; font-size: 17px; line-height: 22px; color: $siyoh"><span style="position: absolute; left: 2px; top: 13px; width: 6px; height: 6px; border-radius: 50%; background: #D2453A"></span>{x}</p>' for x in s['s'])+'</div>'
    t+='<div class="karta" style="padding: 18px 20px; margin-top: 10px"><h2 style="margin: 0 0 6px; font-size: 19px; line-height: 23px; font-weight: 600; letter-spacing: -.3px">Nima qilay?</h2>'+''.join(f'<p class="p" style="display: flex; gap: 12px; padding: 7px 0"><span style="width: 26px; height: 26px; border-radius: 50%; background: $och; color: $nm; font-size: 15px; font-weight: 600; display: flex; align-items: center; justify-content: center; flex: none">{i+1}</span><span>{x}</span></p>' for i,x in enumerate(s['q']))+'</div>'
    t+=f'<div class="karta" style="padding: 18px 20px; margin-top: 10px"><h2 style="margin: 0 0 6px; font-size: 19px; line-height: 23px; font-weight: 600; letter-spacing: -.3px">Shifokorga qachon?</h2><p class="p">{s["d"]}</p></div>{QOR}</div>'
    return t
JAVOB='<div class="ekran"><div class="ich" data-scr="1" style="padding: 0 0 124px">'+''.join(IF('j_'+s['id'],'<div>'+javob(s)+'</div>') for s in SAVOL)+'</div>'+MENYU+'</div>'
def osish(savol,rasm,ha,yoq,fon='linear-gradient(#F3EBFF, #DCC9FD 520px, #D3BBFC)'):
    return f'<div class="ekran" style="background: {fon}"><div class="ich" style="overflow: hidden">'+BOSH()+f'''<h1 class="h1" style="font-size: 34px; line-height: 38px; margin: 22px 6px 0; min-height: 114px">{savol}</h1>{rasm}</div>
<div style="position: absolute; left: 16px; right: 16px; bottom: 108px"><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">'''+IF('ojavobyoq',f'<button class="oq" onClick="{{{{ oha }}}}" style="height: 64px">{ha}</button><button class="oq" onClick="{{{{ oyoq }}}}" style="height: 64px">{yoq}</button>',True)+'</div>'+IF('ojha','<div class="karta" style="padding: 18px 20px; display: flex; gap: 12px; animation: kir .35s">'+SHAKL('yashil',26)+'<p class="p" style="color: $siyoh">Yaxshi. Boshqa xavotiringiz boʻlsa, kutmang, shifokor bilan gaplashing.</p></div>')+IF('ojyoq','<div class="karta" style="padding: 18px 20px; display: flex; gap: 12px; animation: kir .35s">'+SHAKL('sariq',26)+'<p class="p" style="color: $siyoh">Bu tashxis emas. Shifokorga ayting va rivojlanishini tekshirishni soʻrang.</p></div>')+'</div>'+MENYU+'</div>'
OSISH=osish('Ismi bilan chaqirsangiz, qaraydimi?',IMG('j_ism-2','Ona bolasini chaqiryapti, bola qarab kulyapti','position: absolute; left: -34px; top: 236px; width: 452px; height: 397px'),'Ha','Hali yoʻq')

# ---------- 1. Bitta narsa ----------
def bosqich1(k,matn,rasm,tugma,on=False,xavf=False):
    return IF(k,f'<div style="position: absolute; inset: 0; animation: kir .4s">{rasm}<h1 class="h1" style="position: absolute; left: 22px; right: 22px; top: 88px; font-size: 38px; line-height: 41px; letter-spacing: -1.5px">{matn}</h1>'+('<div style="position: absolute; left: 24px; right: 24px; bottom: 186px">'+XAVF('Roʻmolni bolaning boshiga yopmang.')+'</div>' if xavf else '')+f'<button class="qora" onClick="{{{{ keyin1 }}}}" style="position: absolute; left: 16px; right: 16px; bottom: 106px; height: 66px; border-radius: 33px; font-size: 21px">{tugma} {B(ONG,24)}</button></div>',on)
KR=lambda f,alt,x=-40,y=240,w=462: IMG(f,alt,f'position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {round(w*290/330)}px')
UY1='''<div class="ekran" style="background: linear-gradient(#F3EBFF, #E2D2FE 460px, #D3BBFC)">'''+\
 bosqich1('b0','9 oyda bola tushib, koʻrinmay qolgan narsani izlaydi.',KR('a_yashir-2','Bola roʻmol ostidagi oʻyinchoqni izlayapti'),'Nima qilay?',True)+\
 bosqich1('b1','Koʻrib turganda oʻyinchoqni roʻmol bilan yoping.',KR('a_yashir-1','Ona oʻyinchoqni roʻmol bilan yopyapti',y=222),'Keyin-chi?',False,True)+\
 bosqich1('b2','«Qani oʻyinchoq?» deb soʻrang va kuting.',KR('a_yashir-2','Ona bolaga savol beryapti'),'Topsa-chi?')+\
 bosqich1('b3','Quvonib nomlang: «Mana, ayiqcha!»',KR('a_yashir-3','Bola ayiqchani topdi, ona quvonyapti'),'Tushundim')+\
 IF('b4','<div style="position: absolute; inset: 0; animation: kir .4s">'+IMG('polapon-quchoq','Polapon','position: absolute; left: 55px; top: 262px; width: 280px; height: 272px')+'<h1 class="h1" style="position: absolute; left: 22px; right: 22px; top: 88px; font-size: 46px; line-height: 48px; letter-spacing: -1.900px">Bugunga shu. Ertaga yangisi.</h1><div style="position: absolute; left: 16px; right: 16px; bottom: 106px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px"><button class="oq" onClick="{{ boshidan }}" style="height: 64px">Boshidan</button><button class="oq" onClick="{{ m_savol }}" style="height: 64px">Savolim bor</button></div></div>')+\
 '<div style="position: absolute; left: 16px; right: 16px; top: 18px">'+IF('b0',BOSH(QCH),True)+IF('bor',f'<button class="dum" onClick="{{{{ orqa1 }}}}" aria-label="Orqaga">{B(CHAP,24)}</button>')+'</div>'+MENYU+'</div>'
# ---------- 2. Bola gapiradi ----------
PUF=lambda k,t,ost='',on=False: IF(k,f'<div style="animation: sakra .35s"><p style="margin: 0; font-size: 31px; line-height: 35px; font-weight: 600; letter-spacing: -1px; text-wrap: balance">{t}</p>{ost}</div>',on)
def pufak(ich,h=178): return f'<div style="position: absolute; left: 16px; right: 16px; top: 80px; background: #FFFFFF; border-radius: 36px; padding: 24px 24px; min-height: {h}px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: center; box-shadow: 0 14px 34px rgba(120,60,40,.1)">{ich}<svg width="54" height="34" viewBox="0 0 54 34" aria-hidden="true" style="position: absolute; left: 168px; bottom: -32px"><path d="M0 0H48C46 14 34 28 12 33C22 24 18 10 0 0Z" fill="#FFFFFF"></path></svg></div>'
YUZ2=lambda f,alt: IMG(f+'-tik',alt,'position: absolute; left: -27px; top: 276px; width: 444px; height: 512px')
CHP=lambda i,t: f'<button onClick="{{{{ g{i} }}}}" aria-pressed="{{{{ ga{i} }}}}" style="height: 52px; border: 0; border-radius: 26px; padding: 0 19px; background: {{{{ gf{i} }}}}; color: {{{{ gr{i} }}}}; font-family: inherit; font-size: 17px; font-weight: 600; letter-spacing: -.3px; cursor: pointer; white-space: nowrap; box-shadow: 0 8px 22px rgba(120,60,40,.14)">{t}</button>'
FON2='linear-gradient(#FDEBE2, #FAD3C4 560px, #F6BFAB)'
UY2=f'<div class="ekran" style="background: {FON2}"><div style="position: absolute; left: 16px; right: 16px; top: 18px">'+BOSH(QCH)+'</div>'+\
 IF('y0',YUZ2('yuz-tortin','Bola tortinib turibdi'),True)+IF('y1',YUZ2('yuz-oddiy','Bola jilmayib turibdi'))+IF('y2',YUZ2('yuz-kulgi','Bola kulyapti'))+IF('y3',YUZ2('yuz-oddiy','Bola jilmayib turibdi'))+\
 pufak(PUF('y0','Begonadan tortinaman, sizga yopishib olaman.','',True)+PUF('y1','Chunki yaqinlarimni boshqalardan ajrata boshladim.')+PUF('y2','Qisqa va quvnoq xayrlashing, qaytishingizni ayting. Aldab ketmang.')+PUF('y3','Ha. Siz ketganda yigʻlashim ham 9 oyda odatiy.',f'<p style="margin: 14px 0 0; display: flex; align-items: center; gap: 10px; font-size: 17px; line-height: 22px; color: $matn">{SHAKL("yashil",22)}<span>Bu meʼyoriy holat</span></p>'))+\
 '<div style="position: absolute; left: 12px; right: 12px; bottom: 104px; display: flex; flex-wrap: wrap; justify-content: center; gap: 8px">'+CHP(1,'Nega tortinasan?')+CHP(2,'Nima qilay?')+CHP(3,'Bu odatiymi?')+'</div>'+MENYU+'</div>'
OSISH2=f'<div class="ekran" style="background: {FON2}"><div style="position: absolute; left: 16px; right: 16px; top: 18px">'+BOSH('<span class="kich" style="font-size: 15px; color: $matn">Nimalar qila olaman?</span>')+'</div>'+\
 IF('ojavobyoq',YUZ2('yuz-qiziq','Bola qiziqib qarab turibdi'),True)+IF('ojha',YUZ2('yuz-kulgi','Bola kulyapti'))+IF('ojyoq',YUZ2('yuz-oddiy','Bola jilmayib turibdi'))+\
 pufak(PUF('ojavobyoq','Ismimni aytsangiz, qarayman. Toʻgʻrimi?','',True)+PUF('ojha','Yana boshqa koʻnikmalarim ham bor!')+PUF('ojyoq','Buni shifokorga ayting.','<p class="p" style="margin-top: 10px; font-size: 16px; line-height: 22px">Bu tashxis emas. Rivojlanishini tekshirishni soʻrang.</p>'))+\
 '<div style="position: absolute; left: 16px; right: 16px; bottom: 106px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px"><button class="oq" onClick="{{ oha }}" style="height: 62px">Ha, qaraydi</button><button class="oq" onClick="{{ oyoq }}" style="height: 62px">Hali yoʻq</button></div>'+MENYU+'</div>'
# ---------- 3. Hozir qanday? ----------
def plit(id,f,t,on): return f'<button onClick="{{{{ {on} }}}}" style="position: relative; height: 206px; border: 0; border-radius: 30px; background: #FFFFFF; box-shadow: 0 10px 28px rgba(40,24,72,.06); color: $siyoh; font-family: inherit; padding: 0; cursor: pointer; overflow: hidden; text-align: center"><span style="position: absolute; left: 0; right: 0; top: 0; height: 150px; background: $och; overflow: hidden; display: block">{IMG(f,"","position: absolute; left: 8px; top: 4px; width: 158px; height: 158px")}</span><span style="position: absolute; left: 6px; right: 6px; top: 150px; height: 56px; display: flex; align-items: center; justify-content: center; font-size: 18px; line-height: 20px; font-weight: 600; letter-spacing: -.4px">{t}</span></button>'
UY3='<div class="ekran"><div class="ich" style="overflow: hidden"><div style="display: flex; align-items: center; justify-content: space-between; margin: 4px 6px 16px"><h1 class="h1" style="font-size: 34px; line-height: 38px; letter-spacing: -1.3px">Ali hozir qanday?</h1>'+QCH+'</div><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">'+\
 plit('q','yuz-kulgi','Quvnoq','m_oyin')+plit('a','yuz-tortin','Mendan ajralmaydi','s_ajr')+plit('o','yuz-ovqat','Yangi ovqatni yemaydi','s_ovq')+plit('t','yuz-tish','Tishi chiqyapti','s_tis')+plit('i','yuz-isitma','Isitmasi bor','s_isi')+plit('m','yuz-qiziq','Ismiga qaramaydi','s_ism')+'</div></div>'+MENYU+'</div>'
# ---------- 4. Komiks ----------
def gap(t,st,dum,n=20): return f'<span style="position: absolute; {st}; background: #FFFFFF; border-radius: 22px; padding: 10px 15px; font-size: {n}px; line-height: {n+4}px; font-weight: 700; letter-spacing: -.4px; color: $siyoh">{t}<svg width="22" height="20" viewBox="0 0 22 20" aria-hidden="true" style="position: absolute; {dum}"><path d="M0 0H20C18 8 12 16 2 20C7 13 6 6 0 0Z" fill="#FFFFFF"></path></svg></span>'
def izoh4(t,b=12): return f'<span style="position: absolute; left: 12px; bottom: {b}px; background: $siyoh; color: #FFFFFF; border-radius: 17px; padding: 6px 14px 7px; font-size: 16px; line-height: 20px; font-weight: 600; letter-spacing: -.2px; text-align: left">{t}</span>'
def panel(st,rasm,ich,fon,kes): return f'<div style="position: absolute; {st}; background: {fon}; border-radius: 22px; overflow: hidden; clip-path: polygon({kes})">{rasm}{ich}</div>'
UY4='<div class="ekran" style="background: #FFFFFF"><div style="position: absolute; left: 16px; right: 16px; top: 18px">'+BOSH(QCH.replace('rgba(255,255,255,.72)','$bg'))+'</div><h1 class="h1" style="position: absolute; left: 18px; top: 76px; font-size: 38px; line-height: 40px; letter-spacing: -1.600px">Qani ayiqcha?</h1>'+\
 panel('left: 12px; top: 130px; width: 366px; height: 196px',IMG('a_yashir-1k','Ona ayiqchani roʻmol bilan yopyapti','position: absolute; left: 4px; top: -72px; width: 342px; height: 301px'),'<span style="position: absolute; right: 12px; top: 12px; background: $siyoh; color: #FFFFFF; border-radius: 17px; padding: 6px 14px 7px; font-size: 16px; line-height: 20px; font-weight: 600; letter-spacing: -.2px">Koʻrib turganda yoping</span>','#E9DDFD','0 0, 100% 0, 100% 87%, 0 100%')+\
 panel('left: 12px; top: 309px; width: 188px; height: 210px',IMG('a_yashir-2k','Ona soʻrayapti','position: absolute; left: -34px; top: -62px; width: 420px; height: 369px'),gap('Qani?','left: 100px; top: 26px','left: -8px; bottom: -8px',19)+izoh4('Soʻrang'),'#FBE3DB','0 12%, 100% 0, 89% 100%, 0 100%')+\
 panel('left: 188px; top: 298px; width: 190px; height: 221px',IMG('a_yashir-2k','Bola oʻylayapti','position: absolute; left: -210px; top: -106px; width: 440px; height: 387px'),gap('Hmm…','left: 34px; top: 26px','left: 34px; bottom: -14px',19)+'<span style="position: absolute; right: 12px; bottom: 12px; background: $siyoh; color: #FFFFFF; border-radius: 17px; padding: 6px 14px 7px; font-size: 16px; line-height: 20px; font-weight: 600">Kuting</span>','#FCEFC4','12% 8%, 100% 0, 100% 100%, 0 100%')+\
 panel('left: 12px; top: 529px; width: 366px; height: 218px',IMG('a_yashir-3k','Bola ayiqchani topdi','position: absolute; left: -10px; top: -92px; width: 400px; height: 352px'),gap('Mana, ayiqcha!','right: 12px; top: 12px','left: 14px; bottom: -13px',19)+izoh4('Topsa, quvoning'),'#DFF1E7','0 0, 100% 0, 100% 100%, 0 100%')+\
 '<button class="dum" onClick="{{ nega }}" aria-label="Bu nega kerak?" style="position: absolute; right: 16px; top: 72px; background: $och; color: $nm; font-family: inherit; font-size: 22px; font-weight: 700">?</button>'+\
 IF('negaoch','<div class="karta" role="dialog" aria-label="Nega kerak" style="position: absolute; left: 12px; right: 12px; bottom: 98px; padding: 22px; border-radius: 30px; box-shadow: 0 -10px 60px rgba(40,24,72,.35); z-index: 4; animation: kir .3s"><p style="margin: 0; font-size: 22px; line-height: 27px; font-weight: 600; letter-spacing: -.5px">9 oyda bola tushib, koʻrinmay qolgan narsani izlaydi.</p><div style="margin: 14px 0 16px">'+XAVF('Roʻmolni bolaning boshiga yopmang; oʻyindan keyin olib qoʻying.')+'</div><button class="qora" onClick="{{ nega }}" style="width: 100%">Tushundim</button></div>')+MENYU+'</div>'
KJ=[s for s in SAVOL if s['id']=='ism'][0]
SAVOL4='<div class="ekran" style="background: #FFFFFF"><div style="position: absolute; left: 16px; right: 16px; top: 18px; display: flex; align-items: center; gap: 12px"><button class="dum" onClick="{{ savolga }}" aria-label="Orqaga" style="background: $bg">'+B(CHAP,24)+'</button><h1 class="h1" style="font-size: 27px; line-height: 30px; letter-spacing: -.9px">Ismiga qaramaydi</h1></div><div style="position: absolute; left: 12px; right: 12px; top: 80px; background: $sf; border-radius: 22px; padding: 13px 16px; display: flex; gap: 12px; align-items: center">'+SHAKL('sariq',28)+'<span><span style="display: block; font-size: 18px; line-height: 22px; font-weight: 600; letter-spacing: -.3px">Kuzating, shifokorga ayting</span><span style="display: block; margin-top: 2px; font-size: 15px; line-height: 19px; color: $matn">Bu 9 oylikda kutiladigan koʻnikma.</span></span></div>'+\
 panel('left: 12px; top: 164px; width: 366px; height: 204px',IMG('j_ism-1k','Ona bolasini ismi bilan chaqiryapti','position: absolute; left: -26px; top: -110px; width: 420px; height: 369px'),gap('Ali!','left: 176px; top: 18px','left: -6px; bottom: -8px',24)+izoh4('Ismini aytib chaqiring',28),'#E9DDFD','0 0, 100% 0, 100% 88%, 0 100%')+\
 panel('left: 12px; top: 352px; width: 366px; height: 196px',IMG('j_ism-2k','Bola qaradi, ona quvonyapti','position: absolute; left: -26px; top: -112px; width: 420px; height: 369px'),gap('Barakalla!','left: 172px; top: 34px','left: -6px; bottom: -8px',19)+izoh4('Qarasa, quvoning'),'#FBE3DB','0 13%, 100% 0, 100% 100%, 0 100%')+\
 '<div style="position: absolute; left: 12px; right: 12px; top: 560px; background: $bg; border-radius: 22px; padding: 16px 18px"><p style="margin: 0; font-size: 19px; line-height: 23px; font-weight: 600; letter-spacing: -.3px">12 oyda ham qaramasa</p><p class="p" style="margin-top: 5px; font-size: 16px; line-height: 22px">Shifokorga: eshitish va rivojlanish tekshiruvi (skrining).</p></div><p class="kich" style="position: absolute; left: 28px; top: 676px">Qoralama: shifokor hali tekshirmagan.</p>'+MENYU+'</div>'
# ---------- 5. Rostmi? ----------
R5=[('Yurgich (xodunok) yurishni tezlashtiradi','yoq','Tezlashtirmaydi, hatto kechiktirishi mumkin. Yiqilish va kuyish xavfi bor.','yurgich'),
 ('9 oyda begonadan qoʻrqish odatiy','ha','Bu meʼyoriy koʻnikma: bola yaqinlarini boshqalardan ajrata boshlagan.','begona'),
 ('Tish chiqqanda yuqori isitma boʻladi','yoq','38,3°C dan yuqori isitma tish chiqishidan emas: shifokorga murojaat qiling.','tish')]
RAS5=[IMG('t_divan-2','Bola divan boʻylab yuryapti','position: absolute; left: -44px; top: 4px; width: 420px; height: 369px'),IMG('yuz-tortin','Bola tortinib turibdi','position: absolute; left: 28px; top: 18px; width: 300px; height: 300px'),IMG('yuz-tish','Bolaning tishi chiqyapti','position: absolute; left: 28px; top: 18px; width: 300px; height: 300px')]
FON5=['#E9DDFD','#FBE3DB','#FCEFC4']
def karta5(i):
    t,tj,iz,_=R5[i]
    old=f'<div style="position: absolute; inset: 0; background: #FFFFFF; border-radius: 40px; overflow: hidden; animation: sakra .35s"><div style="position: absolute; left: 0; right: 0; bottom: 0; height: 318px; background: {FON5[i]}; border-radius: 40px 40px 0 0; overflow: hidden">{RAS5[i]}</div><p style="margin: 26px 26px 0; font-size: 17px; line-height: 21px; font-weight: 600; color: $nm">Rostmi?</p><h1 class="h1" style="font-size: 34px; line-height: 37px; margin: 6px 26px 0">«{t}»</h1></div>'
    jr='Yoʻq' if tj=='yoq' else 'Rost'
    ort=f'<div style="position: absolute; inset: 0; background: #17131F; color: #FFFFFF; border-radius: 40px; overflow: hidden; animation: sakra .35s; padding: 30px 26px; box-sizing: border-box; display: flex; flex-direction: column"><span style="width: 66px; height: 66px; border-radius: 50%; background: $urgu; color: $siyoh; display: flex; align-items: center; justify-content: center">{B(XOCH if tj=="yoq" else HA,34,2.6)}</span><p style="margin: 18px 0 0; font-size: 72px; line-height: 72px; font-weight: 700; letter-spacing: -3.500px">{jr}</p><p style="margin: 16px 0 0; font-size: 28px; line-height: 34px; font-weight: 500; letter-spacing: -.7px; text-wrap: pretty">{iz}</p><p style="margin: auto 0 0; font-size: 15px; line-height: 20px; color: #CFC6DD">Qoralama: shifokor hali tekshirmagan.</p></div>'
    return IF(f'r{i}s',old,i==0)+IF(f'r{i}j',ort)
UY5='<div class="ekran" style="background: linear-gradient(#C9A8FC, #A872F5)"><div style="position: absolute; left: 16px; right: 16px; top: 18px">'+BOSH(QCH)+'</div><div aria-hidden="true" style="position: absolute; left: 44px; right: 44px; top: 100px; height: 520px; border-radius: 40px; background: rgba(255,255,255,.34)"></div><div aria-hidden="true" style="position: absolute; left: 30px; right: 30px; top: 92px; height: 520px; border-radius: 40px; background: rgba(255,255,255,.55)"></div><div style="position: absolute; left: 16px; right: 16px; top: 82px; height: 520px">'+''.join(karta5(i) for i in range(3))+'</div><div style="position: absolute; left: 16px; right: 16px; bottom: 112px">'+\
 IF('r5s','<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px"><button class="oq" onClick="{{ top5 }}" style="height: 72px; border-radius: 36px; font-size: 23px">Rost</button><button class="oq" onClick="{{ top5 }}" style="height: 72px; border-radius: 36px; font-size: 23px">Yoʻq</button></div>',True)+\
 IF('r5y','<div style="display: flex; gap: 10px"><button class="oq" onClick="{{ orniga }}" style="flex: 1; height: 64px">Oʻrniga nima qilay?</button><button class="dum" onClick="{{ keyin5 }}" aria-label="Keyingi savol" style="width: 64px; height: 64px">'+B(ONG,26)+'</button></div>')+\
 IF('r5k','<button class="oq" onClick="{{ keyin5 }}" style="width: 100%; height: 64px">Keyingisi '+B(ONG,24)+'</button>')+'</div>'+MENYU+'</div>'
ORN5='<div class="ekran" style="background: linear-gradient(#C9A8FC, #A872F5)"><div style="position: absolute; left: 16px; right: 16px; top: 18px"><button class="dum" onClick="{{ m_uy }}" aria-label="Orqaga">'+B(CHAP,24)+'</button></div><div style="position: absolute; left: 16px; right: 16px; top: 82px; height: 624px; background: #FFFFFF; border-radius: 40px; overflow: hidden"><div style="position: absolute; left: 0; right: 0; top: 0; height: 300px; background: #E9DDFD; overflow: hidden">'+IMG('t_divan-3','Bola divanni ushlab, oʻyinchoqqa yetdi','position: absolute; left: -44px; top: -30px; width: 420px; height: 369px')+'</div><div style="position: absolute; left: 26px; right: 24px; top: 324px"><p style="margin: 0; font-size: 17px; line-height: 21px; font-weight: 600; color: $nm">Yurgich oʻrniga</p><h1 class="h1" style="font-size: 34px; line-height: 37px; margin: 6px 0 0">Divan boʻylab yursin</h1><p class="p" style="margin-top: 12px; font-size: 19px; line-height: 26px">Bola divanni ushlab turganda oʻyinchoqni sal nariroqqa qoʻying: yonlab yurib yetsin.</p><div style="margin-top: 18px">'+XAVF('Mebel devorga mahkamlangan boʻlsin. Stolning oʻtkir burchaklarini yoping.')+'</div></div></div>'+MENYU+'</div>'

JS=r('''class Component extends DCLogic {
state = { e: this.props.ekran ?? '@e', q: Number(this.props.qadam ?? 0), b: Number(this.props.bosqich ?? 0), y: Number(this.props.gap ?? 0), s: this.props.savol ?? 'ajr', o: '', r: 0, rj: this.props.javob === 'ha', n: false };
renderVals() {
const S = this.state, B = (o) => () => this.setState(o), r = {};
const Q = @Q;
for (const m of ['uy', 'oyin', 'savol', 'osish']) { const on = S.e === m || (m === 'savol' && S.e === 'javob') || (m === 'uy' && S.e === 'orn'); r['m_' + m] = B({ e: m, q: 0, o: '', n: false }); r['ma_' + m] = on ? 'true' : 'false'; r['mc_' + m] = on ? '$nm' : '$matn'; r['e_' + m] = S.e === m; }
r.e_javob = S.e === 'javob'; r.e_orn = S.e === 'orn';
for (let i = 0; i < 3; i++) r['q' + i] = S.q === i;
r.qmatn = Q[S.q]; r.qtugma = S.q < 2 ? 'Keyingi qadam' : 'Boshidan'; r.qkeyin = B({ q: (S.q + 1) % 3 }); r.qorqaga = B({ q: Math.max(0, S.q - 1) });
for (const i of @SID) { r['s_' + i] = B({ e: 'javob', s: i }); r['j_' + i] = S.s === i; }
r.savolga = B({ e: @ORQA });
r.ojavobyoq = !S.o; r.ojha = S.o === 'ha'; r.ojyoq = S.o === 'yoq'; r.oha = B({ o: 'ha' }); r.oyoq = B({ o: 'yoq' });
for (let i = 0; i < 5; i++) r['b' + i] = S.b === i;
r.bor = S.b > 0; r.keyin1 = B({ b: Math.min(4, S.b + 1) }); r.orqa1 = B({ b: Math.max(0, S.b - 1) }); r.boshidan = B({ b: 0 });
for (let i = 0; i < 4; i++) { const on = S.y === i; r['y' + i] = on; r['g' + i] = B({ y: on ? 0 : i }); r['ga' + i] = on ? 'true' : 'false'; r['gf' + i] = on ? '$siyoh' : '#FFFFFF'; r['gr' + i] = on ? '#FFFFFF' : '$siyoh'; }
r.negaoch = S.n; r.nega = B({ n: !S.n });
for (let i = 0; i < 3; i++) { r['r' + i + 's'] = S.r === i && !S.rj; r['r' + i + 'j'] = S.r === i && S.rj; }
r.r5s = !S.rj; r.r5y = S.rj && S.r === 0; r.r5k = S.rj && S.r > 0; r.top5 = B({ rj: true }); r.keyin5 = B({ rj: false, r: (S.r + 1) % 3 }); r.orniga = B({ e: 'orn' });
return r;
}
}''')
def ekranlar(d,bosh): return '<div style="width: 390px; height: 844px">'+''.join(IF('e_'+k,v,k==bosh) for k,v in d.items())+'</div>'
def asos(uy,**k):
    d=dict(uy=uy,oyin=OYIN,savol=SAVOLR,javob=JAVOB,osish=OSISH); d.update(k); return d
J4=JAVOB.replace(IF('j_ism','<div>'+javob(KJ)+'</div>'),'')
P=[('Bitta','1. Bitta narsa',asos(UY1),[('2-qadam',dict(bosqich=1)),('3-tugadi',dict(bosqich=4))]),
 ('Bola','2. Bola gapiradi',asos(UY2,osish=OSISH2),[('2-javob',dict(gap=2)),('3-osish',dict(ekran='osish'))]),
 ('Hozir','3. Hozir qanday?',asos(UY3),[('2-ajralmaydi',dict(ekran='javob',savol='ajr')),('3-isitma',dict(ekran='javob',savol='isi'))]),
 ('Komiks','4. Komiks',asos(UY4,javob='@@'),[('2-nega',dict(nega='ha')),('3-savol',dict(ekran='javob',savol='ism'))]),
 ('Rostmi','5. Rostmi?',asos(UY5,orn=ORN5),[('2-javob',dict(javob='ha')),('3-orniga',dict(ekran='orn'))])]
NOM={'2-qadam':'Keyingi qadam','3-tugadi':'Tugadi','2-javob':'Javob','3-osish':'Oʻsish','2-ajralmaydi':'Yashil javob','3-isitma':'Sariq javob','2-nega':'Nega kerak?','3-savol':'Savol javobi','3-orniga':'Oʻrniga'}
def js(orqa,ust):
    t=JS.replace('@Q',json.dumps([m for _,m in QADAM],ensure_ascii=False)).replace('@SID',json.dumps([s['id'] for s in SAVOL])).replace('@ORQA',orqa)
    d=dict(ekran='uy',qadam=0,bosqich=0,gap=0,savol='ajr',javob='yoq',nega='yoq'); d.update(ust)
    for k in d: t=t.replace(f'this.props.{k} ?? ',f'this.props.{k} ?? '); 
    t=re.sub(r"this\.props\.(\w+) \?\? ('[^']*'|\d+)",lambda m: json.dumps(str(d[m[1]]),ensure_ascii=False).replace('"',"'") if m[1] in d else m[0],t)
    return t.replace("this.props.javob === 'ha'",'true' if d['javob']=='ha' else 'false').replace('n: false };',f"n: {'true' if d['nega']=='ha' else 'false'} }};",1)
if __name__=='__main__':
    shutil.rmtree(PR,ignore_errors=True); os.makedirs(PR+'img')
    for n in yuzlar.IF:
        t=yuzlar.yuz(n); open(PR+f'img/yuz-{n}.svg','w',encoding='utf-8').write(t); open(PR+f'img/yuz-{n}-tik.svg','w',encoding='utf-8').write(t.replace('viewBox="47 140 208 208"','viewBox="47 140 208 240"'))
    b,o,nt={},[],{}
    for c,(f,nom,e,q) in enumerate(P):
        if f=='Komiks': e['javob']=IF('j_ism',SAVOL4)+IF('jboshqa',J4)
        orqa="'uy'" if f=='Hozir' else "'savol'"
        nt[f'n{c+1}']={"x":c*470,"y":-190,"text":nom,"kind":"title1","maxW":390}
        for i,(s,u) in enumerate([('',{})]+q):
            ff=(f if c or i else 'Main')+('-'+s if s else ''); w=js(orqa,u)
            if f=='Komiks': w=w.replace('return r;',"r.jboshqa = S.s !== 'ism'; return r;")
            dc(ff+'.dc.html',nom+(' (bosib koʻring)' if not s else ': '+NOM[s]),SHR,CSS,r(ekranlar(e,u.get('ekran','uy'))),w,kf=KF)
            b[ff+'.dc.html']={"x":c*470,"y":i*960,"w":390,"h":844,"title":nom+' (bosib koʻring)' if not s else NOM[s],"is_interactive":True}
    o=[k for i in range(3) for k in list(b)[i::3]]
    json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Polaponim: sodda va qiziq, 5 prototip","launch":{"view":"canvas"},"pages":[],"boards":b,"order":o,"notes":nt,"designSystems":[]},open(PR+'canvas.json','w'),ensure_ascii=False,indent=1)
    for f in sorted(set(re.findall(r'\./img/([\w-]+)\.svg',''.join(open(PR+x).read() for x in b)))):
        if f.startswith('yuz-'): continue
        if f.endswith('k') and os.path.exists(ILDIZ+f'dizayn/oyinlar/{f[:-1]}.svg'):   # komiks: xona foni olib tashlanadi
            t=open(ILDIZ+f'dizayn/oyinlar/{f[:-1]}.svg',encoding='utf-8').read(); q=t.index('</defs>')+7; assert t.startswith('<g><path d="M0 262V118',q); z=t.index('</g></g>',q)+8
            open(PR+f'img/{f}.svg','w',encoding='utf-8').write(t[:q]+t[z:]); continue
        for d in ('oyinlar','rasmlar'):
            if os.path.exists(ILDIZ+f'dizayn/{d}/{f}.svg'): shutil.copy(ILDIZ+f'dizayn/{d}/{f}.svg',PR+f'img/{f}.svg'); break
        else: raise SystemExit('rasm yoʻq: '+f)
    kerak=set(re.findall(r'\./img/([\w-]+\.svg)',''.join(open(PR+x).read() for x in b)))
    for f in os.listdir(PR+'img'):
        if f not in kerak: os.remove(PR+'img/'+f)
    shutil.copy(JOY+'/support-mahalliy.js',PR+'support.js')
