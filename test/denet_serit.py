# -*- coding: utf-8 -*-
"""Dil şeridi: tarayıcı dili taklit edilerek dokuz dilde denenir."""
import asyncio
from playwright.async_api import async_playwright
KOK='file:///home/claude/medussa/onizleme/'
# (tarayıcı dili, açılan sayfa, beklenen şerit dili ya da None)
SENARYO = [
 ('sv-SE', '',        'sv'),   # İsveçli Türkçe sayfada -> İsveççe öneri
 ('de-DE', '',        'de'),
 ('ru-RU', 'en/',     'ru'),
 ('nb-NO', '',        'no'),   # nb -> no eşleşmeli
 ('nn-NO', '',        'no'),
 ('pl-PL', 'de/',     'pl'),
 ('fi-FI', '',        'fi'),
 ('da-DK', '',        'da'),
 ('tr-TR', '',        None),   # zaten doğru dilde -> şerit yok
 ('en-GB', 'en/',     None),   # zaten doğru dilde
 ('fr-FR', '',        None),   # desteklenmeyen dil -> şerit yok
 ('sv-SE', 'sv/',     None),   # zaten İsveççe
]
async def main():
    kotu=[]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for dil, on, bekle in SENARYO:
            c = await b.new_context(locale=dil)
            pg = await c.new_page()
            await pg.goto(KOK + on + 'sss.html', wait_until='load')
            await pg.wait_for_timeout(250)
            r = await pg.evaluate("""() => {const s=document.querySelector('.dil-serit');
              if(!s) return null;
              const a=s.querySelector('.gec'); const k=s.querySelector('.kapat');
              const kt=s.getBoundingClientRect();
              return {dil:s.lang, metin:s.querySelector('p').textContent,
                      dugme:a.textContent, hedef:a.getAttribute('href'),
                      bayrak:!!s.querySelector('.bayrak svg'),
                      gorunur:getComputedStyle(s).display!=='none' && kt.height>0,
                      ekranda: kt.left>=-1 && kt.right<=innerWidth+1 && kt.bottom<=innerHeight+1,
                      dokunmaA:Math.round(a.getBoundingClientRect().height),
                      dokunmaK:Math.round(k.getBoundingClientRect().height),
                      kapatEt:k.getAttribute('aria-label')};}""")
            if bekle is None:
                if r: kotu.append(('şerit çıkmamalıydı', dil, on, r))
            else:
                bk = 'nb' if bekle=='no' else bekle
                if not r: kotu.append(('şerit çıkmalıydı', dil, on, None))
                elif not(r['dil']==bk and r['gorunur'] and r['bayrak'] and r['ekranda']
                         and r['dokunmaA']>=40 and r['dokunmaK']>=40
                         and ('/'+bekle+'/' in r['hedef'] if bekle!='tr' else True)
                         and r['hedef'].endswith('sss.html')):
                    kotu.append(('yanlış', dil, on, r))
            await c.close()
        # kapatınca bir daha çıkmamalı
        c = await b.new_context(locale='sv-SE'); pg = await c.new_page()
        await pg.goto(KOK+'sss.html', wait_until='load'); await pg.wait_for_timeout(200)
        await pg.click('.dil-serit .kapat'); await pg.wait_for_timeout(100)
        await pg.goto(KOK+'bakim.html', wait_until='load'); await pg.wait_for_timeout(250)
        tekrar = await pg.evaluate("()=>!!document.querySelector('.dil-serit')")
        if tekrar: kotu.append(('kapattıktan sonra tekrar çıktı', 'sv', 'bakim', None))
        # "geç" tıklayınca doğru sayfaya gitmeli
        c2 = await b.new_context(locale='de-DE'); pg2 = await c2.new_page()
        await pg2.goto(KOK+'piercing.html', wait_until='load'); await pg2.wait_for_timeout(200)
        await pg2.click('.dil-serit .gec'); await pg2.wait_for_load_state('load')
        varilan = pg2.url
        if not varilan.endswith('/de/piercing.html'):
            kotu.append(('geç düğmesi yanlış sayfaya gitti', varilan, '', None))
        await b.close()
    print('senaryo:', len(SENARYO)+2, '· sorun:', len(kotu))
    for x in kotu[:4]: print(' ', x)
    if not kotu:
        print('dil şeridi TEMİZ — 9 dil eşleşmesi, nb/nn eşlemesi, desteklenmeyen dilde')
        print('sessizlik, aynı dilde sessizlik, kapatma hatırlanıyor, geçiş doğru sayfaya')
asyncio.run(main())
