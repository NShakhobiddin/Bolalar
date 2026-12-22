"""Mavjud oʻyin rasmini yangi uslubga oʻtkazadi: qora kontur oʻrniga oʻz rangining toʻq soyasi, yangi palitra."""
import re, colorsys, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','oyinlar','')
INK='#141B34'
def rgb(h): h=h.lstrip('#'); return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def hx(c): return '#%02X%02X%02X'%tuple(round(max(0,min(1,v))*255) for v in c)
def soya(h,k=.86):
    r=rgb(h); H,L,Q=colorsys.rgb_to_hls(*r); return hx(colorsys.hls_to_rgb(H,L*k,min(1,Q*1.0)))
def atr(tag,nom):
    m=re.search(r'\s'+re.escape(nom)+r'="([^"]*)"',tag); return m.group(1) if m else None
def qoy(tag,nom,v):
    if atr(tag,nom) is None: return tag
    return re.sub(r'(\s'+re.escape(nom)+r')="[^"]*"',(r'\1="%s"'%v) if v is not None else '',tag,count=1)
def yangila(nom,pal,siyoh,soch,kontur=1.2,pre='',anim=True,soyasiz=False):
    t=open(P+nom+'.svg',encoding='utf-8').read()
    f=lambda c: pal.get(c.upper(),c) if c and c.startswith('#') else c
    tags=re.split(r'(<[^>]+>)',t)
    for i,g in enumerate(tags):
        if not g.startswith('<') or g.startswith('</') or g.startswith('<style'): continue
        fill,st=atr(g,'fill'),atr(g,'stroke')
        if fill and fill.upper()==INK:
            op=atr(g,'opacity')
            if op and float(op)<=.12 and g.startswith('<ellipse'):
                g=qoy(g,'fill',siyoh if not soyasiz else 'none')
            else: g=qoy(g,'fill',soch)
        elif fill and fill.startswith('#'): g=qoy(g,'fill',f(fill))
        if st and st.upper()==INK:
            w=float(atr(g,'stroke-width') or 1)
            if fill and fill.startswith('#') and fill.upper()!=INK:
                if kontur: g=qoy(qoy(g,'stroke',soya(f(fill))),'stroke-width','%.2f'%min(w,kontur))
                else: g=qoy(qoy(g,'stroke',None),'stroke-width',None)
            else:
                d=atr(g,'d'); nx=None
                for j in range(i+1,min(i+90,len(tags))):
                    if tags[j].startswith('<path') and atr(tags[j],'d')==d and d: nx=tags[j];break
                if nx and atr(nx,'stroke') and atr(nx,'stroke').upper()!=INK:
                    w2=float(atr(nx,'stroke-width') or 1); g=qoy(qoy(g,'stroke',soya(f(atr(nx,'stroke')))),'stroke-width','%.2f'%(w2+2*kontur*.8))
                else:
                    pv=None
                    for j in range(i-1,max(-1,i-5),-1):
                        if tags[j].startswith('<path') and d and (atr(tags[j],'d') or '')[:14]==d[:14] and (atr(tags[j],'fill') or '').startswith('#'): pv=tags[j];break
                    if pv: g=qoy(qoy(g,'stroke',soya(atr(pv,'fill'))),'stroke-width','%.2f'%min(w,kontur))
                    else: g=qoy(g,'stroke',siyoh)
        elif st and st.startswith('#'): g=qoy(g,'stroke',f(st))
        tags[i]=g
    t=''.join(tags)
    if not anim: t=re.sub(r'<style>.*?</style>','',t,flags=re.S); t=re.sub(r';?animation:[^;"]*','',t)
    if pre:
        t=re.sub(r'@keyframes (\w+)',lambda m:f'@keyframes {pre}{m[1]}',t); t=re.sub(r'animation:(\w+)',lambda m:f'animation:{pre}{m[1]}',t)
        t=re.sub(r'id="(\w+)"',lambda m:f'id="{pre}{m[1]}"',t); t=t.replace('url(#',f'url(#{pre}')
    return t
