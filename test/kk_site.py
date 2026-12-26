# -*- coding: utf-8 -*-
"""KALİTE KAPISI — site. 12 sayfa × 9 dil = 108 sayfa.
Statik ölçüm + SEO öğeleri + erişilebilirlik tek geçişte."""
import asyncio, json, re, os
from playwright.async_api import async_playwright
KOK='/home/claude/medussa/onizleme'
DIL=['tr','en','sv','no','da','fi','ru','de','pl']
HREF={'tr':'tr','en':'en','sv':'sv','no':'nb','da':'da','fi':'fi','ru':'ru','de':'de','pl':'pl'}
SAYFA=['anasayfa','portfolyo','hijyen','randevu','hakkimizda','sss','bakim',
       'piercing','stiller','gecici-dovme','artistler','iletisim']
GEN=[1440,1024,768,600,414,390,360]

OLC = """() => {
  const r={kayma:0,gorsel:[],idCift:[],altYok:[],baslikSira:[],odak:0,tasma:[]};
  r.kayma = document.documentElement.scrollWidth - document.documentElement.clientWidth;
  for (const i of document.images){
    if (i.complete && i.naturalWidth===0) r.gorsel.push(i.getAttribute('src'));
    if (!i.hasAttribute('alt')) r.altYok.push(i.getAttribute('src'));
  }
  const gor={};
  for (const el of document.querySelectorAll('[id]')){
    gor[el.id]=(gor[el.id]||0)+1; }
  for (const k in gor) if (gor[k]>1) r.idCift.push(k);
  let onceki=0;
  for (const h of document.querySelectorAll('h1,h2,h3,h4')){
    if (!h.offsetParent) continue;
    const d=+h.tagName[1];
    if (onceki && d>onceki+1) r.baslikSira.push(h.tagName+' > h'+onceki+': '+h.textContent.trim().slice(0,30));
    onceki=d; }
  for (const el of document.querySelectorAll('main *, header *')){
    if (el.scrollWidth-el.clientWidth>2 && getComputedStyle(el).overflowX==='visible')
      r.tasma.push((el.className||el.tagName).toString().slice(0,24)); }
  return r;
}"""

KONTRAST = """() => {
  function parse(c){const m=c.match(/[\\d.]+/g); return m?m.map(Number):null;}
  function uste(f,b){const a=f.length>3?f[3]:1; return [0,1,2].map(i=>f[i]*a+b[i]*(1-a));}
  function lum(c){const s=c.map(v=>{v/=255; return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);});
    return 0.2126*s[0]+0.7152*s[1]+0.0722*s[2];}
  function zemin(el){let n=el,y=[];
    while(n&&n!==document.documentElement){const bg=parse(getComputedStyle(n).backgroundColor);
      if(bg&&(bg.length<4||bg[3]>0)) y.push(bg); n=n.parentElement;}
    y.push([255,255,255]); let r=y[y.length-1];
    for(let i=y.length-2;i>=0;i--) r=uste(y[i],r); return r;}
  const kotu=[];
  for(const el of document.querySelectorAll('body *')){
    if(!el.offsetParent && getComputedStyle(el).position!=='fixed') continue;
    if(![...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1)) continue;
    const cs=getComputedStyle(el), zm=zemin(el), fg=uste(parse(cs.color),zm);
    const l1=lum(fg), l2=lum(zm);
    const o=(Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
    const px=parseFloat(cs.fontSize), kalin=parseInt(cs.fontWeight)>=700;
    const esik=(px>=24||(px>=18.66&&kalin))?3.0:4.5;
    if(o<esik) kotu.push({s:(el.className||el.tagName).toString().slice(0,22),o:+o.toFixed(2),esik,px,
                          t:el.textContent.trim().slice(0,26)});
  } return kotu.slice(0,6);
}"""

def seo_dosya(d, s):
    yol = '%s/%s%s.html' % (KOK, '' if d=='tr' else d+'/', s)
    t = open(yol, encoding='utf-8').read()
    o = {}
    m = re.search(r'<title>([^<]*)</title>', t);            o['title'] = m.group(1) if m else ''
    m = re.search(r'<meta name="description" content="([^"]*)"', t); o['desc'] = m.group(1) if m else ''
    m = re.search(r'<link rel="canonical" href="([^"]*)"', t);o['canonical'] = m.group(1) if m else ''
    o['hreflang'] = dict(re.findall(r'rel="alternate" hreflang="([^"]+)" href="([^"]+)"', t))
    m = re.search(r'<html lang="([^"]+)"', t);               o['lang'] = m.group(1) if m else ''
    o['og'] = bool(re.search(r'og:title', t)) and bool(re.search(r'og:image', t))
    o['tw'] = bool(re.search(r'name="twitter:card"', t))
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    o['jsonld'] = None
    if m:
        try: o['jsonld'] = json.loads(m.group(1))
        except Exception as e: o['jsonld'] = 'BOZUK: %s' % e
    o['h1'] = re.findall(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    return o

async def main():
    rapor = {'kayma':[], 'gorsel':[], 'idCift':[], 'altYok':[], 'baslikSira':[],
             'tasma':[], 'kontrast':[], 'js':[], 'seo':[], 'hreflang':[], 'h1':[],
             'baslikTekrar':[], 'olcum':0}
    jsh=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        pg.on('pageerror', lambda e: jsh.append(str(e)[:120]))
        for d in DIL:
            on = '' if d=='tr' else d+'/'
            for s in SAYFA:
                yol = 'http://127.0.0.1:8765/%s%s.html' % (on, s)
                for g in GEN:
                    await pg.set_viewport_size({'width':g,'height':900})
                    await pg.goto(yol, wait_until='load')
                    r = await pg.evaluate(OLC); rapor['olcum'] += 1
                    et = (d, s, g)
                    if r['kayma']>0:      rapor['kayma'].append(et+(r['kayma'],))
                    if r['gorsel']:       rapor['gorsel'].append(et+(r['gorsel'][:2],))
                    if r['idCift']:       rapor['idCift'].append(et+(r['idCift'][:3],))
                    if r['altYok']:       rapor['altYok'].append(et+(r['altYok'][:2],))
                    if r['baslikSira']:   rapor['baslikSira'].append(et+(r['baslikSira'][:2],))
                    if r['tasma'] and s!='randevu': rapor['tasma'].append(et+(r['tasma'][:2],))
                # kontrast yalnız masaüstü ve telefonda
                for g in (1440, 390):
                    await pg.set_viewport_size({'width':g,'height':900})
                    await pg.goto(yol, wait_until='load')
                    k = await pg.evaluate(KONTRAST)
                    if k: rapor['kontrast'].append((d,s,g,k))
        await b.close()
    rapor['js'] = jsh
    # --- SEO ve hreflang karşılıklılığı (dosyadan, tarayıcısız) ---
    basliklar = {}
    for d in DIL:
        for s in SAYFA:
            o = seo_dosya(d, s); yer = '%s/%s' % (d, s)
            if not o['title'] or len(o['title'])>65:  rapor['seo'].append((yer,'title', len(o['title'])))
            if not o['desc'] or len(o['desc'])>160:   rapor['seo'].append((yer,'description', len(o['desc'])))
            if not o['canonical']:                    rapor['seo'].append((yer,'canonical yok',''))
            if not o['og']:                           rapor['seo'].append((yer,'og eksik',''))
            if not o['tw']:                           rapor['seo'].append((yer,'twitter eksik',''))
            if not isinstance(o['jsonld'], dict):     rapor['seo'].append((yer,'jsonld', str(o['jsonld'])[:40]))
            if o['lang'] != HREF[d]:                  rapor['seo'].append((yer,'html lang', o['lang']))
            if len(o['h1']) != 1:                     rapor['h1'].append((yer, len(o['h1'])))
            # hreflang: 9 dil + x-default, hepsi bu sayfanın adını göstermeli
            bek = set(HREF.values()) | {'x-default'}
            if set(o['hreflang']) != bek:
                rapor['hreflang'].append((yer,'etiket kümesi', sorted(set(o['hreflang'])^bek)))
            else:
                for hl, url in o['hreflang'].items():
                    if not url.endswith('/%s.html' % s):
                        rapor['hreflang'].append((yer,'yanlış hedef', hl, url)); break
            basliklar.setdefault(o['title'], []).append(yer)
    for t, yerler in basliklar.items():
        if len(yerler) > 1: rapor['baslikTekrar'].append((t[:50], yerler))
    json.dump(rapor, open('kk_site.json','w'), ensure_ascii=False)
    print('KALİTE KAPISI — SİTE')
    print('  ölçüm            :', rapor['olcum'])
    for k, ad in [('kayma','yatay kayma'),('gorsel','kırık görsel'),('idCift','tekrar eden id'),
                  ('altYok','alt metni olmayan görsel'),('baslikSira','başlık sırası atlaması'),
                  ('tasma','iç taşma'),('kontrast','AA kontrast ihlali'),('js','JS hatası'),
                  ('seo','SEO öğesi'),('hreflang','hreflang'),('h1','h1 sayısı'),
                  ('baslikTekrar','tekrar eden title')]:
        v = rapor[k]
        print('  %-17s: %s' % (ad, 'temiz' if not v else '%d  %s' % (len(v), str(v[:2])[:150])))
asyncio.run(main())
