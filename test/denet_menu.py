# -*- coding: utf-8 -*-
import asyncio
from playwright.async_api import async_playwright
DIL=['tr','en','sv','no','da','fi','ru','de','pl']
async def main():
    kotu=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for d in DIL:
            on='' if d=='tr' else d+'/'
            url='file:///home/claude/medussa/onizleme/%sanasayfa.html'%on
            # --- masaüstü: tıkla-aç ---
            await pg.set_viewport_size({'width':1440,'height':900})
            await pg.goto(url, wait_until='load')
            r = await pg.evaluate("""async () => {
              const g=[...document.querySelectorAll('.mgrup')];
              const dug=g.map(x=>x.querySelector('.mbas'));
              const out={grup:g.length, bosBaslik:dug.filter(x=>!x.textContent.trim()).length};
              // ilkini aç
              dug[0].click(); await new Promise(r=>setTimeout(r,60));
              out.acildi = g[0].classList.contains('acik');
              out.aria = dug[0].getAttribute('aria-expanded');
              const bag=[...g[0].querySelectorAll('.malt a')];
              out.gorunur = bag.every(a=>a.offsetParent!==null);
              const kutu=g[0].querySelector('.malt').getBoundingClientRect();
              out.ekranda = kutu.left>=0 && kutu.right<=innerWidth && kutu.top>=0;
              // ikinciyi aç -> ilki kapanmalı
              dug[1].click(); await new Promise(r=>setTimeout(r,60));
              out.teklikKurali = !g[0].classList.contains('acik') && g[1].classList.contains('acik');
              // Escape
              document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));
              await new Promise(r=>setTimeout(r,60));
              out.escKapatti = !g.some(x=>x.classList.contains('acik'));
              // dışarı tıklama
              dug[0].click(); await new Promise(r=>setTimeout(r,60));
              document.body.click(); await new Promise(r=>setTimeout(r,60));
              out.disKapatti = !g.some(x=>x.classList.contains('acik'));
              return out;}""")
            if not(r['grup']==3 and r['acildi'] and r['aria']=='true' and r['gorunur']
                   and r['ekranda'] and r['teklikKurali'] and r['escKapatti']
                   and r['disKapatti'] and not r['bosBaslik']):
                kotu.append(('masaüstü', d, r))
            # --- telefon: açılır menüde düz liste ---
            await pg.set_viewport_size({'width':390,'height':844})
            await pg.goto(url, wait_until='load')
            await pg.click('#navAc')
            r2 = await pg.evaluate("""() => {
              const m=document.getElementById('anaMenu');
              const bag=[...m.querySelectorAll('a')].filter(a=>a.offsetParent);
              const bas=[...m.querySelectorAll('.mbas')].filter(x=>x.offsetParent);
              return {bag:bag.length, basGorunur:bas.length,
                      dokunma:bag.every(a=>a.getBoundingClientRect().height>=44),
                      tasma:bag.some(a=>{const r=a.getBoundingClientRect();
                                         return r.right>innerWidth+1||r.left<-1;}),
                      icIceAcilir:[...m.querySelectorAll('.malt')].some(
                        x=>getComputedStyle(x).position==='absolute')};}""")
            if not(r2['bag']==11 and r2['basGorunur']==3 and r2['dokunma']
                   and not r2['tasma'] and not r2['icIceAcilir']):
                kotu.append(('telefon', d, r2))
        await b.close()
    print('sorun:', len(kotu))
    for x in kotu[:4]: print(' ', x)
    if not kotu: print('9 dil × masaüstü/telefon: açılır menü TEMİZ (3 grup, 9 bağlantı, tek açık kuralı, Esc, dış tıklama, 44px dokunma)')
asyncio.run(main())
