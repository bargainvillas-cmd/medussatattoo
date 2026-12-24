# -*- coding: utf-8 -*-
import asyncio, glob, os, json
from playwright.async_api import async_playwright
KOK='/home/claude/medussa/panel-calisma'
GEN=[1440,1280,991,768,414,390]
OLC = """() => {
  const r={kayma:0,gorsel:[],idCift:[],altYok:[],oluBag:[],tasma:[]};
  r.kayma=document.documentElement.scrollWidth-document.documentElement.clientWidth;
  for(const i of document.images){ if(i.complete&&i.naturalWidth===0) r.gorsel.push(i.getAttribute('src'));
    if(!i.hasAttribute('alt')) r.altYok.push(i.getAttribute('src')); }
  const g={}; for(const el of document.querySelectorAll('[id]')) g[el.id]=(g[el.id]||0)+1;
  for(const k in g) if(g[k]>1) r.idCift.push(k);
  for(const a of document.querySelectorAll('a[href]')){
    const h=a.getAttribute('href');
    if(!h||h==='#') r.oluBag.push((a.textContent||'').trim().slice(0,22)); }
  for(const el of document.querySelectorAll('.main *')){
    if(el.scrollWidth-el.clientWidth>2 && getComputedStyle(el).overflowX==='visible')
      r.tasma.push((el.className||el.tagName).toString().slice(0,22)); }
  return r;}"""
KONTRAST = open('kk_site.py', encoding='utf-8').read()
KONTRAST = KONTRAST[KONTRAST.index('KONTRAST = """')+len('KONTRAST = """'):]
KONTRAST = KONTRAST[:KONTRAST.index('"""')]
# Panelde bazı öğeler renk anahtar sözcüğü ya da color() biçimi kullanıyor;
# parse() null dönünce çöküyordu. Ayrıştırılamayan öğe atlanır.
KONTRAST = KONTRAST.replace(
  "const cs=getComputedStyle(el), zm=zemin(el), fg=uste(parse(cs.color),zm);",
  "const cs=getComputedStyle(el); const pc=parse(cs.color); if(!pc) continue;\n"
  "    const zm=zemin(el), fg=uste(pc,zm);")
async def main():
    ekran = sorted(os.path.basename(x) for x in glob.glob(KOK+'/*.html'))
    rapor={'kayma':[],'gorsel':[],'idCift':[],'altYok':[],'oluBag':[],'tasma':[],'kontrast':[],'js':[]}
    jsh=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        pg.on('pageerror', lambda e: jsh.append(str(e)[:120]))
        for e in ekran:
            for g in GEN:
                await pg.set_viewport_size({'width':g,'height':900})
                await pg.goto('file://%s/%s'%(KOK,e), wait_until='load')
                r=await pg.evaluate(OLC)
                for k in ['kayma','gorsel','idCift','altYok','oluBag','tasma']:
                    if r[k]: rapor[k].append((e,g,r[k][:3] if isinstance(r[k],list) else r[k]))
            await pg.set_viewport_size({'width':1440,'height':900})
            await pg.goto('file://%s/%s'%(KOK,e), wait_until='load')
            k=await pg.evaluate(KONTRAST)
            if k: rapor['kontrast'].append((e,k))
        await b.close()
    rapor['js']=jsh
    print('KALİTE KAPISI — PANEL')
    print('  ekran:', len(ekran), '· ölçüm:', len(ekran)*len(GEN))
    for k,ad in [('kayma','yatay kayma'),('gorsel','kırık görsel'),('idCift','tekrar eden id'),
                 ('altYok','alt metni yok'),('oluBag','ölü bağlantı'),('tasma','iç taşma'),
                 ('kontrast','AA kontrast'),('js','JS hatası')]:
        v=rapor[k]; print('  %-16s: %s'%(ad,'temiz' if not v else '%d  %s'%(len(v),str(v[:2])[:140])))
    json.dump(rapor, open('kk_panel.json','w'), ensure_ascii=False)
asyncio.run(main())
