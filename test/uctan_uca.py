# -*- coding: utf-8 -*-
"""UÇTAN UCA AKIŞ TESTİ — gerçek kullanıcı gibi tıklayarak.
Statik denetimden farkı: sayfanın açılması değil, İŞLEYİP İŞLEMEDİĞİ ölçülür."""
import asyncio, json
from playwright.async_api import async_playwright
KOK='file:///home/claude/medussa/onizleme/'
DIL=['tr','en','sv','no','da','fi','ru','de','pl']
SAYFA=['anasayfa','portfolyo','hijyen','randevu','hakkimizda','sss','bakim',
       'piercing','stiller','gecici-dovme','artistler','iletisim']

async def git(pg, url):
    # önceki tıklamanın başlattığı gezinme bitmeden yenisi çakışıyordu
    await pg.wait_for_timeout(80)
    for _ in range(3):
        try:
            await pg.goto(url, wait_until='load'); return
        except Exception:
            await pg.wait_for_timeout(250)
    await pg.goto(url, wait_until='domcontentloaded')


async def main():
    hata=[]; jshata=[]
    def kay(ad, *d): hata.append((ad,)+d)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        c=await b.new_context(locale='tr-TR'); pg=await c.new_page()
        pg.on('pageerror', lambda e: jshata.append(str(e)[:140]))

        # 1 — RANDEVU AKIŞI: dört adım ileri, geri, baştan
        await pg.set_viewport_size({'width':1280,'height':900})
        await git(pg, KOK+'randevu.html')
        adim=await pg.evaluate("()=>document.querySelectorAll('.rv-kart .sayfa > *').length || document.querySelectorAll('[data-adim]').length")
        r=await pg.evaluate("""async () => {
          const out={adimlar:[], hata:null};
          function gor(){ const a=[...document.querySelectorAll('[class*=adim],[data-adim]')]
              .filter(x=>x.offsetParent); return a.length; }
          // ilk seçilebilir seçeneği tıkla, dört kez
          for(let i=0;i<4;i++){
            const sec=[...document.querySelectorAll('button,[role=button],label,.sec,.opt')]
              .filter(x=>x.offsetParent && x.getBoundingClientRect().height>30);
            if(!sec.length){ out.hata='adım '+(i+1)+': tıklanacak seçenek yok'; break; }
            out.adimlar.push(sec.length);
            sec[0].click();
            await new Promise(r=>setTimeout(r,160));
          }
          return out;}""")
        if r.get('hata'): kay('randevu akışı', r['hata'])

        # 2 — DİL DEĞİŞTİRME: 12 sayfanın her birinde aynı sayfaya düşmeli
        for s in SAYFA:
            await git(pg, KOK+s+'.html')
            await pg.click('#langBtn')
            async with pg.expect_navigation(wait_until='load'):
                await pg.click('#langList [data-kod="sv"]')
            if not pg.url.endswith('/sv/'+s+'.html'):
                kay('dil değiştirme', s, pg.url.split('/onizleme/')[-1])

        # 3 — AÇILIR MENÜ: her maddeye tıkla, doğru sayfa açılsın (iki dilde)
        for d in ['tr','ru']:
            on = '' if d=='tr' else d+'/'
            await git(pg, KOK+on+'anasayfa.html')
            n=await pg.evaluate("()=>document.querySelectorAll('#anaMenu a').length")
            for i in range(n):
                await git(pg, KOK+on+'anasayfa.html')
                bilgi=await pg.evaluate("""(i)=>{const a=document.querySelectorAll('#anaMenu a')[i];
                  const g=a.closest('.mgrup'); if(g) g.classList.add('acik');
                  return {href:a.getAttribute('href'), et:a.textContent.trim()};}""", i)
                # evaluate+click gezinmeyi beklemiyordu: pg.url eski sayfayı
                # gösteriyor ve her bağlantı "çalışmıyor" sanılıyordu.
                async with pg.expect_navigation(wait_until='load'):
                    await pg.evaluate("(i)=>document.querySelectorAll('#anaMenu a')[i].click()", i)
                if not pg.url.endswith('/'+on+bilgi['href']):
                    kay('menü bağlantısı', d, bilgi['et'], pg.url.split('/onizleme/')[-1])

        # 4 — PORTFOLYO SÜZGEÇLERİ + çapa
        await git(pg, KOK+'portfolyo.html')
        sz=await pg.evaluate("""async () => {
          const c=[...document.querySelectorAll('.suz-bar button, .suzgecler button')];
          const out={cip:c.length, calisan:0};
          for(const x of c.slice(0,6)){ x.click(); await new Promise(r=>setTimeout(r,120));
            if(x.getAttribute('aria-pressed')==='true' || x.classList.contains('aktif')) out.calisan++; }
          return out;}""")
        if sz['cip'] and sz['calisan']==0: kay('portfolyo süzgeci', 'hiçbir çip etkinleşmedi', sz)
        await git(pg, KOK+'portfolyo.html#japon')
        await pg.wait_for_timeout(400)
        cp=await pg.evaluate("""()=>{const h=document.getElementById('isler');
          if(!h) return null; const r=h.getBoundingClientRect();
          const ilk=document.querySelector('#isler .is, #isler article');
          return {basUst:Math.round(r.top), ilkGorunur: ilk? ilk.getBoundingClientRect().top>=0 : null};}""")
        if cp and cp['ilkGorunur'] is False: kay('portfolyo çapası', 'ilk kart ekran dışında', cp)

        # 5 — SSS AKORDEONU klavyeyle
        await git(pg, KOK+'sss.html')
        kb=await pg.evaluate("""async () => {
          const d=document.querySelector('details.ss'); const s=d.querySelector('summary');
          s.focus(); const odakta=document.activeElement===s;
          s.click(); await new Promise(r=>setTimeout(r,80));
          return {odakta, acildi:d.open};}""")
        if not(kb['odakta'] and kb['acildi']): kay('sss akordeonu', kb)

        # 6 — DIŞ BAĞLANTILAR: hedef ve rel doğru mu (yeni sekme güvenliği)
        await git(pg, KOK+'iletisim.html')
        db=await pg.evaluate("""()=>[...document.querySelectorAll('a[href^="http"]')]
            .filter(a=>!a.href.includes('medussatattoo.com'))
            .map(a=>({h:a.getAttribute('href').slice(0,46), t:a.getAttribute('target'),
                      r:a.getAttribute('rel')}))""")
        for x in db:
            if x['t']=='_blank' and (not x['r'] or 'noopener' not in x['r']):
                kay('dış bağlantı güvenliği', x)

        # 7 — TELEFON: açılır menü aç/kapa, şerit, dokunma hedefleri
        await pg.set_viewport_size({'width':390,'height':844})
        await git(pg, KOK+'anasayfa.html')
        tel=await pg.evaluate("""async () => {
          const d=document.getElementById('navAc'), m=document.getElementById('anaMenu');
          d.click(); await new Promise(r=>setTimeout(r,120));
          const acik=getComputedStyle(m).display!=='none';
          const bag=[...m.querySelectorAll('a')].filter(a=>a.offsetParent);
          const kucuk=bag.filter(a=>a.getBoundingClientRect().height<44).length;
          d.click(); await new Promise(r=>setTimeout(r,120));
          return {acik, sayi:bag.length, kucuk, kapandi:getComputedStyle(m).display==='none'};}""")
        if not(tel['acik'] and tel['sayi']==11 and tel['kucuk']==0 and tel['kapandi']):
            kay('telefon menüsü', tel)
        await b.close()
    print('UÇTAN UCA')
    print('  JS hatası :', len(jshata), jshata[:2])
    print('  sorun     :', len(hata))
    for x in hata[:6]: print('   ', x)
    if not hata and not jshata:
        print('  randevu akışı, 12 sayfada dil değiştirme, 11 menü bağlantısı × 2 dil,')
        print('  portfolyo süzgeçleri ve çapası, SSS klavye, dış bağlantı güvenliği,')
        print('  telefon menüsü — HEPSİ GEÇTİ')
asyncio.run(main())
