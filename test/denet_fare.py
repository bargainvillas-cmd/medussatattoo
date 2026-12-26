# -*- coding: utf-8 -*-
"""
MEDUSSA — GERCEK FARE DENETIMI

NEDEN BU DOSYA VAR
------------------
24.12.2026'da site yayindayken su hata bulundu: ust menudeki acilir
gruplarin baglantilarina TIKLANAMIYORDU. Baslik 49 px'te bitiyor, liste
55 px'te basliyordu; aradaki 6 px'lik olu bolgede mouseleave tetikleniyor,
menu kapaniyordu.

Mevcut denet_menu.py ve uctan_uca.py bunu KACIRDI, cunku ikisi de
page.click() / element.click() kullaniyordu. Programatik tiklama fareyi
hareket ettirmez: imlec hic olu bolgeden gecmedi, test yesil yandi, site
bozuktu.

Bu betik page.mouse.move() ile GERCEK imleci adim adim yurutur. Hover
ile acilan, hover ile kapanan her sey yalniz boyle denetlenir.

KURAL: hover'a bagli bir sey eklendiginde testi buraya yaz, click() ile
yazilan bir teste guvenme.

CALISTIRMA:  python3 test/denet_fare.py
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).resolve().parent.parent / 'onizleme'
DILLER = ['tr', 'en', 'sv', 'no', 'da', 'fi', 'ru', 'de', 'pl']
ADIM = 2          # imleci kac piksellik adimlarla yurutelim
BEKLE = 12        # her adimdan sonra ms


def yol(dil, sayfa='anasayfa.html'):
    p = KOK / sayfa if dil == 'tr' else KOK / dil / sayfa
    return 'http://127.0.0.1:8765/' + str(p.relative_to(KOK))


def imleci_yurut(pg, x, y0, y1):
    """Imleci y0'dan y1'e ADIM ADIM indir. Tek siframa olu bolgeyi atlar."""
    adim = ADIM if y1 > y0 else -ADIM
    for y in range(int(y0), int(y1), adim):
        pg.mouse.move(x, y)
        pg.wait_for_timeout(BEKLE)
    pg.mouse.move(x, y1)
    pg.wait_for_timeout(BEKLE)


def menuyu_dene(pg, dil, sorun):
    """Her acilir grupta: hover ile ac, imleci listeye indir, baglantiya tikla."""
    pg.goto(yol(dil))
    pg.wait_for_timeout(250)
    adet = pg.evaluate("()=>document.querySelectorAll('.mgrup').length")
    if not adet:
        sorun.append('%s: acilir grup yok' % dil)
        return
    for gi in range(adet):
        pg.goto(yol(dil))
        pg.wait_for_timeout(250)
        bas = pg.query_selector_all('.mgrup')[gi].query_selector('.mbas')
        ad = (bas.inner_text() or '?').strip().split('\n')[0]
        B = bas.bounding_box()
        orta = B['x'] + B['width'] / 2

        # 1) imleci basligin uzerine getir
        pg.mouse.move(orta, B['y'] + B['height'] / 2)
        pg.wait_for_timeout(120)
        if not pg.evaluate("i=>document.querySelectorAll('.mgrup')[i].classList.contains('acik')", gi):
            sorun.append('%s/%s: hover ile acilmadi' % (dil, ad))
            continue

        # 2) imleci OLU BOLGEDEN gecirerek listeye indir
        imleci_yurut(pg, orta, B['y'] + B['height'], B['y'] + B['height'] + 36)
        if not pg.evaluate("i=>document.querySelectorAll('.mgrup')[i].classList.contains('acik')", gi):
            sorun.append('%s/%s: imlec listeye inerken KAPANDI (olu bolge)' % (dil, ad))
            continue

        # 3) gercek fareyle baglantiya tikla, gercekten gidiyor mu
        lnk = pg.query_selector_all('.mgrup')[gi].query_selector('.malt a')
        hedef = (lnk.get_attribute('href') or '').split('/')[-1]
        L = lnk.bounding_box()
        pg.mouse.move(L['x'] + L['width'] / 2, L['y'] + L['height'] / 2)
        pg.wait_for_timeout(80)
        try:
            with pg.expect_navigation(timeout=5000):
                pg.mouse.click(L['x'] + L['width'] / 2, L['y'] + L['height'] / 2)
        except Exception:
            sorun.append('%s/%s: baglantiya tiklanamadi' % (dil, ad))
            continue
        if hedef and hedef not in pg.url:
            sorun.append('%s/%s: %s yerine %s' % (dil, ad, hedef, pg.url.split('/')[-1]))


def yorum_baglantisi(pg, dil, sorun):
    """Yorum kartindaki 'Orijinalini Gor' gercek Google baglantisi mi."""
    pg.goto(yol(dil))
    pg.wait_for_timeout(250)
    r = pg.evaluate("""()=>{
      const a = [...document.querySelectorAll('.yk-ac')];
      if(!a.length) return {yok:true};
      return {adet:a.length,
              etiket:[...new Set(a.map(x=>x.tagName))],
              googlesiz:a.filter(x=>!(x.getAttribute('href')||'').includes('google.com')).length,
              hedefsiz:a.filter(x=>x.getAttribute('target')!=='_blank').length,
              korumasiz:a.filter(x=>!(x.getAttribute('rel')||'').includes('noopener')).length};
    }""")
    if r.get('yok'):
        sorun.append('%s: yorum baglantisi yok' % dil); return
    if r['etiket'] != ['A']:
        sorun.append('%s: yorum baglantisi <a> degil (%s)' % (dil, r['etiket']))
    for alan, mesaj in (('googlesiz', 'google.com disina gidiyor'),
                        ('hedefsiz', 'yeni sekmede acilmiyor'),
                        ('korumasiz', 'rel=noopener yok')):
        if r[alan]:
            sorun.append('%s: %d yorum baglantisi %s' % (dil, r[alan], mesaj))


def main():
    sorun = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 1280, 'height': 900})
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: sorun.append('JS hatasi: %s' % e))
        for dil in DILLER:
            menuyu_dene(pg, dil, sorun)
            yorum_baglantisi(pg, dil, sorun)
            print('  %s denetlendi' % dil)
        b.close()

    print('\nSORUN: %d' % len(sorun))
    for s in sorun:
        print(' -', s)
    return 1 if sorun else 0


if __name__ == '__main__':
    sys.exit(main())
