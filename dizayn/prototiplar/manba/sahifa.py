"""canvas.json: 5 yoʻnalish, har biri bitta qatorda. Avval kun_san.py va p1..p5 ishga tushiriladi."""
import json,re,datetime
from yasa import PR
QATOR=[('Main','1. Kun',['Kun-tong','Kun-uyqu','Kun-oyin','Kun-savol','Kun-javob','Kun-ali']),
('Javob','2. Javob',['Javob-yashil','Javob-sariq','Javob-qizil','Javob-oyin','Javob-ali']),
('Kitob','3. Kitob',['Kitob-sahifa','Kitob-oyin','Kitob-javon','Kitob-savol','Kitob-javob','Kitob-ali']),
('Sozana','4. Soʻzana',['Sozana-9oy','Sozana-oyin','Sozana-savol','Sozana-javob','Sozana-olcham']),
('Tovush','5. Tovush',['Tovush-oyin','Tovush-savol','Tovush-javob','Tovush-qizil','Tovush-tun'])]
nom=lambda f: re.search(r'<title>(.*?)</title>',open(PR+f+'.dc.html').read())[1]
b,o,n={},[],{}
for r,(m,t,l) in enumerate(QATOR):
    y=r*1240; n[f'n{r+1}']={"x":0,"y":y-300,"text":t,"kind":"title1","maxW":1840}
    for i,f in enumerate([m]+l):
        b[f+'.dc.html']={"x":i*470,"y":y,"w":390,"h":844,"title":nom(f) if i else t+' (bosib koʻring)',**({} if i else {"is_interactive":True})}; o.append(f+'.dc.html')
json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Polaponim: 5 ta yangi dizayn","launch":{"view":"canvas"},"pages":[],"boards":b,"order":o,"notes":n,"designSystems":[]},open(PR+'canvas.json','w'),ensure_ascii=False,indent=1)
