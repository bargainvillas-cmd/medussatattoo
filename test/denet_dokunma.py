# -*- coding: utf-8 -*-
"""
MEDUSSA — MOBIL DOKUNMA DENETIMI

NEDEN BU DOSYA VAR
------------------
kk_site.py mobil GENISLIKLERI olcer (360/390/412/768): tasma, kontrast,
kirik gorsel, baslik sirasi. Ama hicbiri DOKUNMA degil. 24.12'de iki hata
tam buradan cikti:

1. Masaustunde acilir menunun olu bolgesi (denet_fare.py onu yakalar).
2. O hatanin DUZELTMESI mobilde yeni hata dogurdu: .malt::before kopru
   kurali medya sorgusuna alinmamisti, mobilde .mgrup'un 7 px ustune
   binip "Ana Sayfa" ve "Hijyen" baglantilarinin alt kenarindaki
   dokunuslari yutuyordu. Gozle gorunmez, olcumle gorunur.

Ders: parmak fareden kalin ve imprecise. Gorunmez bir seridin birkac
pikseli bile "bazen calismiyor" demektir. Her dokunmali seyi burada test et.

has_touch=True + is_mobile=True sart: pointer:coarse olmadan hover
kurallari devreye girer ve test gercegi yansitmaz.

CALISTIRMA:  python3 test/denet_dokunma.py
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).resolve().parent.parent / 'onizleme'
DILLER = ['tr', 'en', 'ru', 'de', 'pl']      # en uzun kelimeli diller
OLCU = [(360, 740), (390, 844), (412, 915)]


def yol(dil, sayfa='anasayfa.html'):
    p = KOK / sayfa if dil == 'tr' else KOK / dil / sayfa
    return 'http://127.0.0.1:8765/' + str(p.relative_to(KOK))


def ortu_denetimi(pg, sorun, etiket):
    """Her baglantinin/dugmenin ortasina ve KENARLARINA baska bir sey
       biniyor mu. Gorunmez ortuler boyle yakalanir."""
    r = pg.evaluate("""()=>{
      const kotu=[];
      const hedef=[...document.querySelectorAll('.links a, .mbas, .malt a, .cta-top')]
        .filter(e=>e.getBoundingClientRect().width>0);
      for(const e of hedef){
        const r=e.getBoundingClientRect();
        const x=r.left+r.width/2;
        // ust kenar, orta, alt kenar - parmak hepsine denk gelebilir
        for(const [ad,y] of [['ust',r.top+3],['orta',r.top+r.height/2],['alt',r.bottom-3]]){
          const u=document.elementFromPoint(x,y);
          if(!u) continue;
          if(u!==e && !e.contains(u) && !u.contains(e)){
            kotu.push({yazi:e.textContent.trim().slice(0,22), nokta:ad,
                       engel:u.tagName+'.'+String(u.className).slice(0,20)});
          }
        }
      }
      return kotu;
    }""")
    for x in r:
        sorun.append('%s: "%s" %s kenarini %s ortuyor' % (etiket, x['yazi'], x['nokta'], x['engel']))


def main():
    sorun = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for g, y in OLCU:
            ctx = b.new_context(viewport={'width': g, 'height': y},
                                has_touch=True, is_mobile=True)
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: sorun.append('JS hatasi: %s' % e))
            for dil in DILLER:
                et = '%dpx/%s' % (g, dil)
                pg.goto(yol(dil)); pg.wait_for_timeout(300)

                # 1) menu dokunusla aciliyor mu
                pg.tap('.nav-ac'); pg.wait_for_timeout(350)
                if not pg.eval_on_selector('.nav', 'n=>n.classList.contains("acik")'):
                    sorun.append('%s: menu dokunusla acilmadi' % et); continue

                # 2) acik menude hicbir seyin uzerinde gorunmez orty var mi
                ortu_denetimi(pg, sorun, et)

                # 3) menudeki HER baglantiya gercekten dokunulup gidiliyor mu
                adet = pg.evaluate("()=>document.querySelectorAll('.links a, .malt a').length")
                for i in range(adet):
                    pg.goto(yol(dil)); pg.wait_for_timeout(250)
                    pg.tap('.nav-ac'); pg.wait_for_timeout(300)
                    el = pg.query_selector_all('.links a, .malt a')[i]
                    hedef = (el.get_attribute('href') or '').split('/')[-1]
                    yazi = (el.inner_text() or '?').strip()[:20]
                    if not hedef or hedef.startswith('#') or hedef.startswith('http'):
                        continue
                    try:
                        with pg.expect_navigation(timeout=4000):
                            el.tap()
                    except Exception:
                        sorun.append('%s: "%s" dokunusa cevap vermedi' % (et, yazi)); continue
                    if hedef not in pg.url:
                        sorun.append('%s: "%s" -> %s yerine %s'
                                     % (et, yazi, hedef, pg.url.split('/')[-1]))

                # 4) yorum slider'i: ok dugmeleri ve kaydirma
                pg.goto(yol(dil)); pg.wait_for_timeout(300)
                v = pg.evaluate("""()=>{
                  const r=document.getElementById('yrmRay');
                  if(!r) return {yok:true};
                  const once=r.scrollLeft;
                  const i=document.getElementById('yrmIleri');
                  if(i) i.click();
                  return {yok:false, once, kaydirilabilir:r.scrollWidth>r.clientWidth+10};
                }""")
                if v.get('yok'):
                    sorun.append('%s: yorum slideri yok' % et)
                else:
                    pg.wait_for_timeout(450)
                    sonra = pg.evaluate("()=>document.getElementById('yrmRay').scrollLeft")
                    if v['kaydirilabilir'] and sonra == v['once']:
                        sorun.append('%s: yorum slideri ileri okuna cevap vermedi' % et)

                # 5) SSS akordeonu dokunusla aciliyor mu
                pg.goto(yol(dil, 'sss.html')); pg.wait_for_timeout(300)
                if pg.query_selector('details.ss'):
                    pg.tap('details.ss summary'); pg.wait_for_timeout(250)
                    if not pg.eval_on_selector('details.ss', 'd=>d.open'):
                        sorun.append('%s: SSS akordeonu dokunusla acilmadi' % et)

                print('  %s tamam' % et)
            ctx.close()
        b.close()

    print('\nSORUN: %d' % len(sorun))
    for s in sorun:
        print(' -', s)
    return 1 if sorun else 0


if __name__ == '__main__':
    sys.exit(main())
