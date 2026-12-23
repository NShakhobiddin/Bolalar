import re, json, os, sys
JOY=os.path.dirname(os.path.abspath(__file__))
PR=JOY+'/'+os.environ.get('CHIQ','chiqish')+'/'   # yasalgan sahifalar (gitga kirmaydi)
os.makedirs(PR+'img',exist_ok=True)
def uslub(css): return {m[1]:re.sub(r'\s*\n\s*',' ',m[2]).strip().rstrip(';') for m in re.finditer(r'\.([\w-]+)\s*\{([^}]*)\}',css)}
def singdir(t,css):
    U=uslub(css)
    def tag(m):
        g=m[0]; c=re.search(r'\sclass="([^"]*)"',g)
        if not c: return g
        st=[]
        for x in c[1].split():
            if x not in U: raise SystemExit('uslub yoʻq: '+x)
            st.append(U[x])
        o=re.search(r'\sstyle="([^"]*)"',g); g=g.replace(c[0],'')
        if o: st.append(o[1]); g=g.replace(o[0],'')
        s='; '.join(x for x in st if x).replace(':',': ',0)
        return re.sub(r'^<([\w-]+)',lambda k:f'<{k[1]} style="{s}"',g,count=1)
    return re.sub(r'<[a-zA-Z][^<>]*\sclass="[^"]*"[^<>]*>',tag,t)
def yoy(tpl,js,rasmlar):
    # Sahifa dinamik src ni topa olmaydi: har rasm oʻz <sc-if> ida, yoʻli harfma-harf yoziladi
    tushuncha=[]
    for hole,fl in rasmlar.items():
        old='R.'+hole if '.' not in hole else hole.split('.')[0]+'.R'
        if '.' not in hole: tushuncha.append(hole)
        def al(m):
            g=m.group(0)
            return ''.join('<sc-if value="{{ '+old+'.'+f.replace('-','_')+' }}" hint-placeholder-val="{{ false }}">'+g.replace('{{ '+hole+' }}','./img/'+f+'.svg')+'</sc-if>' for f in fl)
        tpl,n=re.subn(r'<img [^>]*src="\{\{ '+re.escape(hole)+r' \}\}"[^>]*>',al,tpl); assert n,hole
    if tushuncha:
        js=js.replace('renderVals(){','renderVals(){const v=this.qiymat();v.R={};for(const h of '+json.dumps(tushuncha)+"){const m=/img\\/(.*)\\.svg/.exec(v[h]||'');v.R[h]={};if(m)v.R[h][m[1].replace(/-/g,'_')]=true;}return v;}\nqiymat(){",1)
    return tpl,js
def dc(fayl,sarlavha,shrift,css,tpl,js,props=None,w=390,h=844,kf='',rasmlar=None):
    if rasmlar: tpl,js=yoy(tpl,js,rasmlar)
    p=dict(props or {}); p['$preview']={'width':w,'height':h}
    link=f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{shrift}&display=swap">' if shrift else ''
    t=f'''<!doctype html>
<html lang="uz">
<head>
<meta charset="utf-8">
<title>{sarlavha}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{link}
<style>
body{{margin:0}}
{kf}
</style>
</helmet>
{singdir(tpl.strip(),css)}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(p,ensure_ascii=False).replace("'","&#39;")}'>
{js.strip()}
</script>
</body>
</html>
'''
    open(PR+fayl,'w',encoding='utf-8').write(t); print(fayl,len(t)//1024,'KB')
def nusxa(fayl,asos,sarlavha,attrs,shrift):
    a=' '.join(f'{k}="{v}"' for k,v in attrs.items())
    dc(fayl,sarlavha,shrift,'',f'<div style="width: 390px; height: 844px; overflow: hidden"><dc-import name="{asos}" {a} hint-size="390px,844px"></dc-import></div>','class Component extends DCLogic { renderVals() { return {}; } }')
SAVOL='''[
{id:'jahl',y:'Jahl qiladi',r:'yashil',h:'1–3 yoshda odatiy',j:'Jahl 1–3 yoshda odatiy; 18 oydan 3 yoshgacha 2–15 daqiqa davom etadi, keyin kamayadi.',q:['Xotirjam turing, bolaning xavfsizligini taʼminlang.','Jahl orqali xohlaganini bermang, tinchlangach quchoqlang.','Yaxshi xulqini darhol maqtang.'],d:'Xavfli tajovuz, oʻziga zarar, tinchlana olmaslik, 25 daqiqadan uzoq yoki juda tez-tez boʻlsa.'},
{id:'yurish',y:'Hali yurmaydi',r:'yashil',h:'17,6 oygacha meʼyor',j:'Bola 8,2–17,6 oy oraligʻida mustaqil yura boshlashi meʼyor.',q:['Bola turib olgach, itariladigan oʻyinchoq bering.','Yoʻlni boʻsh va xavfsiz qiling.','Yurgich (xodunok) ishlatmang.'],d:'18 oyda hech narsani ushlamay yurmasa, shifokor bilan gaplashing.'},
{id:'tish',y:'Tishi chiqyapti',r:'sariq',h:'38,3°C dan yuqori — shifokorga',j:'Tish chiqayotganda yengil injiqlik, koʻp soʻlak, qattiq narsani tishlash istagi va milk shishishi boʻladi.',q:[],d:'38,3°C dan yuqori isitma — bu tish emas, boshqa sabab; shifokorga.'},
{id:'ovqat',y:'Yangi ovqatni yemaydi',r:'yashil',h:'Bu odatiy holat',j:'Yangi ovqatni bir necha marta rad etish odatiy.',q:['Rad etsa ham, keyingi kunlari yana taklif qiling.'],d:'Vazn olmasa, yutishda qiynalsa yoki juda oz turdagi ovqat yesa.'},
{id:'bogilish',y:'Boʻgʻilish xavfi',r:'qizil',h:'Xavfli, darhol tez yordam',j:'Nafas ololmasa, ovozi chiqmasa, koʻkarsa — darhol tez yordam (103).',q:['Butun uzum, yongʻoq, xom sabzini bermang yoki juda mayda toʻgʻrang.','Tanga, shar, mayda qismli oʻyinchoqni qoʻl yetmas joyga olib qoʻying.','Ovqat paytida bola oʻtirsin, siz kuzatib turing.'],d:'Nafas ololmasa, ovozi chiqmasa, koʻkarsa — darhol tez yordam (103).'}
]'''
KON='''[
{s:'Yordamsiz bir necha qadam tashlaydi'},{s:'Nomi aytilgan tanish narsaga qaraydi'},{s:'Soʻrash uchun barmogʻi bilan koʻrsatadi'},{s:'Kamida ikkita narsani ustma-ust qoʻyadi'},{s:'Hayajonlansa, qarsak chaladi'},{s:'Sizni quchoqlaydi yoki oʻpadi'},{s:'Ayrim ovqatni barmoqlari bilan yeydi'}
]'''
QAD='''[
{t:'Oʻz burningizga tegib ayting: «Mening burnim!»'},{t:'Bolaning burniga tegib ayting: «Sening burning!»'},{t:'Soʻrang: «Burning qani?» va kuting.'}
]'''
