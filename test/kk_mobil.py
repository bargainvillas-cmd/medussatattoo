# -*- coding: utf-8 -*-
"""
MEDUSSA — MOBIL HIZALAMA KALITE KAPISI

NEDEN BU DOSYA VAR
------------------
kk_site.py mobil genislikleri olcuyordu (tasma, kontrast, kirik gorsel).
denet_dokunma.py dokunmayi olcuyor. Ikisi de HIZA olcmuyordu. 24.12 aksami
Gokhan telefondan bakip dort sey buldu, hicbirini makine yakalamamisti:

1. Telefon alaninda ulke kutusu 46 px, numara kutusu 44 px — 2 px kacik.
2. Dil listesi dugmeye sagdan yasliydi, 89 px sola tasiyordu.
3. Bolge ikonlarinin cizim kutulari 14-17.4 birim arasinda degisiyordu;
   cip icinde ortalandiklari icin her satirda yazi baska yerden basliyordu.
4. Gecerli ad yazilsa bile hata yazisi ekranda kaliyordu (mantik hatasi).

Bu betik 1-3'u olcer. 4 gibi mantik hatalari denet_dokunma.py'ye yazilir.

OLCTUKLERI
----------
A. Tekrar eden kart/cip gruplari: esit yukseklik, esit bosluk, sutun hizasi
B. Ayni gruptaki ikonlar: boyali yukseklikleri esit mi (optik buyukluk)
C. Ikon ile yanindaki yazi: dikey merkez farki <= 0,5 px
D. Yan yana duran form kutulari: esit yukseklik, hizali alt kenar
E. Dokunma hedefi: >= 44 px
F. Acilan kutu (dil listesi) tetikleyicisine gore ortali mi

ESIK: 0,5 px. Tasarim kuralindan geliyor (medussa-tasarim, bolum 5).

CALISTIRMA:  python3 test/kk_mobil.py
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

KOK = pathlib.Path(__file__).resolve().parent.parent / 'onizleme'
ESIK = 0.5
TAP = 44

SAYFA = ['anasayfa.html', 'portfolyo.html', 'hijyen.html', 'randevu.html',
         'hakkimizda.html', 'sss.html', 'bakim.html', 'piercing.html',
         'stiller.html', 'gecici-dovme.html', 'artistler.html', 'iletisim.html']

# Telefon, TABLET ve masaustu. 24.12 aksami Gokhan sordu: "tablette?"
# Kapi yalniz 360/390/412'ye bakiyordu — tablet acikta kalmisti.
# 768 ve 1024 kritik: menu kirilimi 959 px, yani 768 mobil duzen,
# 1024 masaustu duzen. Ikisi de denetlenir.
PLAN = [(360, 'tr'), (390, 'tr'), (412, 'tr'),       # telefon
        (768, 'tr'), (820, 'tr'), (1024, 'tr'),      # tablet (dikey/yatay)
        (390, 'ru'), (390, 'de'), (390, 'pl'),       # uzun kelimeli diller, telefon
        (768, 'de'), (1024, 'ru')]                   # uzun kelimeli diller, tablet


def yol(dil, sayfa):
    p = KOK / sayfa if dil == 'tr' else KOK / dil / sayfa
    return 'http://127.0.0.1:8765/' + str(p.relative_to(KOK))


#  DIKKAT — page.evaluate TEK argüman geçirir. Burada bir kez
#  "(ESIK, TAP) =>" yazıldı; ESIK diziyi aldı, TAP tanımsız kaldı ve
#  her karşılaştırma sessizce false döndü. Kapı 90 ölçümde "SORUN: 0"
#  dedi, oysa hiçbir şeye bakmıyordu. Diziyi AÇARAK alın.
#  Kuralı: yeni bir denetim yazınca önce kendi_testi() ile bile bile
#  bozulmuş durumlara karşı deneyin. Yakalamıyorsa kapı yoktur.
JS = r"""
([ESIK, TAP, GEN]) => {
  const cik = [];
  const gor = e => { const r = e.getBoundingClientRect();
                     return r.width > 0 && r.height > 0 &&
                            getComputedStyle(e).visibility !== 'hidden'; };
  const yuvarla = n => Math.round(n * 100) / 100;

  /* ---------- A. tekrar eden kart/cip gruplari ----------
     ONEMLI: ilk surum [class*="-gr"] diyordu ve ".sec-grup" gibi
     ETIKET + IZGARA kaplarini da yakaliyordu. Etiket 19 px, izgara 248 px
     oldugu icin her sayfada sahte "kartlar esit degil" aliyorduk.
     Artik yalniz GERCEKTEN tekrar eden kardesler olculur: ayni etiket adi,
     ayni ilk sinif, en az iki tane, hepsi ayni kapta. */
  const kaplar = new Set();
  document.querySelectorAll('.cip-gr, .kart-gr, .sc-gr, .yrm-ray, .liste').forEach(k => kaplar.add(k));
  document.querySelectorAll('.cip, .sc, .kart').forEach(e => { if (e.parentElement) kaplar.add(e.parentElement); });
  kaplar.forEach(k => {
    const c = [...k.children].filter(gor);
    if (c.length < 2) return;
    const imza = e => e.tagName + '.' + String(e.className||'').trim().split(/\s+/)[0];
    const sayim = {};
    c.forEach(e => { const i = imza(e); sayim[i] = (sayim[i]||0) + 1; });
    const baskin = Object.keys(sayim).sort((a,b)=>sayim[b]-sayim[a])[0];
    if (sayim[baskin] < 2) return;
    /* karisik kap (etiket + izgara gibi): olcme */
    if (sayim[baskin] !== c.length) return;
    const h = c.map(e => e.getBoundingClientRect().height);
    const fark = Math.max(...h) - Math.min(...h);
    if (fark > ESIK)
      cik.push('grup "' + baskin.slice(0,26) + '": kart yukseklikleri ' +
               yuvarla(fark) + ' px farkli (' + yuvarla(Math.min(...h)) + '-' + yuvarla(Math.max(...h)) + ')');
    /* Ayni satirdakilerin ust kenarlari hizali mi.
       Satirlar DIKEY ORTUSME ile bulunur, top degerini yuvarlayarak degil:
       yuvarlama ile 9 px kayan bir kart "baska satir" sayilip denetimden
       kaciyordu (24.12 kendi_testi'nde yakalandi). */
    const kutu = c.map(e => e.getBoundingClientRect())
                  .sort((a,b) => a.top - b.top);
    const satirlar = [];
    kutu.forEach(r => {
      const s = satirlar.find(g => {
        const ort = Math.min(g[0].bottom, r.bottom) - Math.max(g[0].top, r.top);
        return ort > Math.min(g[0].height, r.height) * 0.5;
      });
      if (s) s.push(r); else satirlar.push([r]);
    });
    satirlar.forEach(g => {
      if (g.length < 2) return;
      const f = Math.max(...g.map(r=>r.top)) - Math.min(...g.map(r=>r.top));
      if (f > ESIK) cik.push('grup "' + baskin.slice(0,26) + '": satirdaki ust kenarlar ' + yuvarla(f) + ' px kacik');
    });
  });

  /* ---------- B + C. ikonlar ---------- */
  const ikonKap = new Map();
  document.querySelectorAll('.cip, .sc, .mbas, .btn, .ar, li, .kart').forEach(p => {
    const s = p.querySelector(':scope > .ic > svg, :scope > svg, :scope > .ic svg');
    if (!s || !gor(s)) return;
    /* 24.12: anahtar yalniz className idi; sayfadaki TUM .cip ogeleri tek
       gruba giriyordu. Randevuda bolge cipleri (16.00 birim) ile baska bir
       kumedeki cipler karsilastirilip sahte uyari uretiyordu. Ayni KAPTA
       olanlar bir gruptur — karsilastirma oraya ait. */
    const kap = p.parentElement;
    const anahtar = (kap ? (kap.id || kap.className || kap.tagName) + '>' : '') +
                    (p.className || p.tagName);
    if (!ikonKap.has(anahtar)) ikonKap.set(anahtar, []);
    ikonKap.get(anahtar).push({p, s});
  });
  ikonKap.forEach((liste, anahtar) => {
    if (liste.length < 2) return;
    /* B: boyali yukseklikler esit mi */
    const yuk = [];
    for (const {s} of liste) {
      let b = null; try { b = s.getBBox(); } catch (e) {}
      if (b && b.height) yuk.push(b.height);
    }
    if (yuk.length >= 2) {
      const f = Math.max(...yuk) - Math.min(...yuk);
      if (f > ESIK)
        cik.push('ikon grubu "' + String(anahtar).slice(0,26) + '": cizim yukseklikleri ' +
                 yuvarla(f) + ' birim farkli (' + yuvarla(Math.min(...yuk)) + '-' + yuvarla(Math.max(...yuk)) + ')');
    }
    /* C: ikon ile yazi dikey merkez */
    for (const {p, s} of liste) {
      const y = p.querySelector('.ad, b, span:not(.ic)');
      if (!y || !gor(y)) continue;
      const S = s.getBoundingClientRect(), Y = y.getBoundingClientRect();
      const d = Math.abs((S.top+S.bottom)/2 - (Y.top+Y.bottom)/2);
      if (d > ESIK)
        cik.push('"' + (y.textContent||'').trim().slice(0,20) + '": ikon-yazi merkezi ' + yuvarla(d) + ' px kacik');
    }
  });

  /* ---------- D. yan yana form kutulari ---------- */
  document.querySelectorAll('.tel-sar, .al > .satir, .ikili').forEach(k => {
    const c = [...k.children].filter(gor);
    if (c.length < 2) return;
    const r = c.map(e => e.getBoundingClientRect());
    const hf = Math.max(...r.map(x=>x.height)) - Math.min(...r.map(x=>x.height));
    const af = Math.max(...r.map(x=>x.bottom)) - Math.min(...r.map(x=>x.bottom));
    if (hf > ESIK) cik.push('"' + (k.className||'').slice(0,20) + '": yan yana kutu yukseklikleri ' + yuvarla(hf) + ' px farkli');
    if (af > ESIK) cik.push('"' + (k.className||'').slice(0,20) + '": alt kenarlar ' + yuvarla(af) + ' px kacik');
  });

  /* ---------- E. dokunma hedefi ----------
     getBoundingClientRect SOZDE OGEYI gormez. Kucuk bir rozetin dokunma
     alani ::after ile buyutulduyse (konum absolute + negatif kenarlar)
     oge hala 31x26 olcer ama parmak 44'u bulur. 24.12: "Takip Et"
     rozetinde tam bu oldu, duzeltme gercekti, kapi kordu.
     Artik ::after'in negatif kenarlari etkin alana eklenir. */
  const etkinKutu = e => {
    const r = e.getBoundingClientRect();
    let en = r.width, boy = r.height;
    for (const sp of ['::after', '::before']) {
      const c = getComputedStyle(e, sp);
      if (!c || c.content === 'none' || c.position !== 'absolute') continue;
      const s = v => { const n = parseFloat(v); return isNaN(n) ? 0 : n; };
      const yatay = -(s(c.left) + s(c.right)), dikey = -(s(c.top) + s(c.bottom));
      if (yatay > 0) en = Math.max(en, r.width + yatay);
      if (dikey > 0) boy = Math.max(boy, r.height + dikey);
    }
    return {width: en, height: boy};
  };
  document.querySelectorAll('a, button, summary, input[type=checkbox]').forEach(e => {
    if (!gor(e)) return;
    const r = etkinKutu(e);
    if (r.height < TAP - 0.5 && r.width < TAP - 0.5) {
      const t = (e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,20);
      if (t) cik.push('"' + t + '": dokunma hedefi ' + yuvarla(r.width) + 'x' + yuvarla(r.height) + ' (en az ' + TAP + ')');
    }
  });

  /* ---------- G. GORUNMEZ ORTU — SAYFANIN TAMAMINDA ----------
     24.12'de iki kez bir sey dokunusu yuttu ve ikisi de GOZLE GORUNMEZDI:
       1. Dil seridi (fixed, z-index 60) acik menunun son maddelerini ortu.
       2. .malt::before koprusu medya sorgusuna alinmayinca mobilde
          "Ana Sayfa" ve "Hijyen" baglantilarinin alt kenarini yuttu.
     O sirada ortu denetimi YALNIZ acik menude calisiyordu; ikisi de
     onun disindaydi. Artik sayfadaki her tiklanabilir ogenin uc noktasi
     (ust kenar, orta, alt kenar) denetlenir — parmak hepsine denk gelir.
     Kendi ::before/::after'ini ortu sayma: oge kendi alanini genisletiyor.

     ONEMLI: once oge EKRANIN ORTASINA kaydirilir. Alta sabit bir serit
     o an ekranin altindaki her seyi ortuyor gorunur — bu normaldir,
     kullanici kaydirip kurtarir. Gercek sorun, oge ORTADAYKEN bile
     ortuluyse vardir. Ilk surum bunu yapmadi ve her sayfada 8 sahte
     uyari uretti. */
  const tiklanabilir = [...document.querySelectorAll('a[href], button, summary')]
    .filter(gor).slice(0, 120);
  for (const e of tiklanabilir) {
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r = e.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const x = r.left + r.width / 2;
    for (const [ad, y] of [['üst', r.top + 2], ['orta', r.top + r.height / 2], ['alt', r.bottom - 2]]) {
      if (x < 0 || x > innerWidth || y < 0 || y > innerHeight) continue;
      const u = document.elementFromPoint(x, y);
      if (!u || u === e || e.contains(u) || u.contains(e)) continue;
      const t = (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 22);
      if (!t) continue;

      /* GORUNUR mu, GORUNMEZ mi? Ayrim onemli:
         - Gorunmez ortu (seffaf zemin, kenarligi yok): kullanici baglantiyi
           goruyor, dokunuyor, hicbir sey olmuyor. HER ZAMAN hata.
           24.12'deki .malt::before koprusu tam buydu.
         - Gorunur oge (yapiskan suzgec cubugu gibi): kullanici ustundekini
           gorur, kaydirir. Yalnizca ogenin ORTASINI ortuyorsa hata;
           kenarindan 2-3 px yemesi normaldir.
         Bu ayrim olmadan yapiskan her cubuk sahte uyari uretiyordu. */
      const uc = getComputedStyle(u);
      const zemin = uc.backgroundColor || '';
      const saydam = (zemin === 'transparent' || /rgba\(.*,\s*0\)$/.test(zemin)) &&
                     uc.borderStyle === 'none' &&
                     (!u.textContent || !u.textContent.trim());
      if (!saydam && ad !== 'orta') continue;

      cik.push('"' + t + '" ' + ad + ' kenarını ' +
               u.tagName + '.' + String(u.className).slice(0, 22) +
               (saydam ? ' (görünmez) ' : ' ') + 'örtüyor');
    }
  }

  /* ---------- F. yatay tasma ----------
     innerWidth'e BAKILMAZ: mobil taslamada icerik genisleyince tarayici
     yerlesim gorunumunu de buyutuyor, innerWidth icerikle birlikte artiyor
     ve tasma hic gorunmuyor. Olcut CIHAZ genisligi (GEN). */
  if (document.documentElement.scrollWidth > GEN + 1)
    cik.push('yatay kayma: ' + yuvarla(document.documentElement.scrollWidth - GEN) + ' px');

  return [...new Set(cik)];
}
"""


def dil_kutusu(pg, sorun, et):
    """F: acilan dil listesi dugmesine gore ortali mi, ekran disina tasiyor mu."""
    if not pg.query_selector('#langBtn'):
        return
    pg.evaluate("()=>document.getElementById('langBtn').click()")
    pg.wait_for_timeout(250)
    r = pg.evaluate("""()=>{
      const b=document.getElementById('langBtn'), l=document.getElementById('langList');
      if(!l || getComputedStyle(l).display==='none') return null;
      const B=b.getBoundingClientRect(), L=l.getBoundingClientRect();
      return {orta:((L.left+L.right)/2)-((B.left+B.right)/2), sol:L.left, sag:L.right, en:innerWidth};
    }""")
    if not r:
        return
    if abs(r['orta']) > ESIK:
        sorun.append('%s: dil listesi düğmeye göre %.2f px kaçık' % (et, r['orta']))
    if r['sol'] < 8 or r['sag'] > r['en'] - 8:
        sorun.append('%s: dil listesi ekran kenarına taşıyor (sol %.0f, sağ %.0f / %d)'
                     % (et, r['sol'], r['sag'], r['en']))
    # 24.12: KAPATMAYI UNUTMA. Acik birakilinca randevunun sonraki
    # adimlarinda listenin altindaki her baglantiyi "ortulu" sanip
    # 17 sahte uyari urettik. Denetim kendi biraktigi izi temizler.
    pg.evaluate("()=>{const l=document.getElementById('langList');"
                "if(l) l.classList.remove('acik');}")
    pg.wait_for_timeout(120)


BOZUK = [
    # (ad, randevu adimi, bozma kodu, beklenen uyari deseni)
    ("telefon 2 px kacik", 3, "()=>{document.getElementById('ulkeAc').style.height='46px';}", "yukseklik|alt kenar"),
    ("ikon cizimi kucuk",  1, "()=>{const s=document.querySelector('#bolgeler .cip svg g'); if(s) s.setAttribute('transform','scale(0.6)');}", "cizim yukseklik"),
    ("ikon yaziya gore kaydi", 1, "()=>{const s=document.querySelector('#bolgeler .cip .ic'); if(s) s.style.transform='translateY(6px)';}", "merkezi"),
    ("dokunma hedefi kucuk", 1, "()=>{const b=document.querySelector('.cip'); if(b){b.style.height='20px';b.style.width='20px';b.style.minWidth='20px';}}", "dokunma hedefi"),
    ("cip yuksekligi farkli", 1, "()=>{const c=document.querySelector('#bolgeler .cip'); if(c) c.style.height='70px';}", "kart yukseklikleri"),
    ("satir kacik", 1, "()=>{const c=document.querySelector('#bolgeler .cip'); if(c) c.style.marginTop='9px';}", "ust kenarlar|kart yukseklikleri"),
    ("yatay tasma", 1, "()=>{document.body.style.minWidth='900px';}", "yatay kayma"),
    ("gorunmez ortu", 1, "()=>{const d=document.createElement('div');"
     "d.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:99';"
     "document.body.appendChild(d);}", "görünmez"),
    # Ortu senaryolari TAM EKRAN olmali: denetim ogeyi ortaya kaydiriyor,
    # sabit konumlu kucuk bir ortu kaydirmadan sonra altindan cikiyor.
    # Ilk surumde bu yuzden "gorunur ortu" senaryosu kendi kendine kacti.
    ("gorunur ortu", 1, "()=>{const d=document.createElement('div');"
     "d.style.cssText='position:fixed;inset:0;background:#fff;border:1px solid #000;z-index:99';"
     "d.textContent='.';document.body.appendChild(d);}", "örtüyor"),
]


def kendi_testi(pg):
    """Kapi gercekten olcuyor mu? Bile bile bozup yakaliyor mu diye bakar.

    24.12: ilk surum page.evaluate'e iki argiman gecirmeye calisti
    ((ESIK, TAP) =>). Playwright TEK argiman gecirir; TAP tanimsiz kaldi,
    her karsilastirma sessizce false dondu ve kapi 90 olcumde "SORUN: 0"
    dedi. Hicbir seye bakmiyordu. Bu testten gecmeyen kapiya guvenilmez.
    """
    import re as _re
    kacan = []
    for ad, adim, boz, bekle in BOZUK:
        pg.goto(yol('tr', 'randevu.html')); pg.wait_for_timeout(350)
        pg.evaluate("n=>git(n)", adim); pg.wait_for_timeout(250)
        once = pg.evaluate(JS, [ESIK, TAP, 390])
        pg.evaluate(boz); pg.wait_for_timeout(200)
        yeni = [x for x in pg.evaluate(JS, [ESIK, TAP, 390]) if x not in once]
        if not [x for x in yeni if _re.search(bekle, x)]:
            kacan.append(ad)
    return kacan


def main():
    sorun = []
    olcum = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        # once kapinin kendisi denetlenir
        kctx = b.new_context(viewport={'width': 390, 'height': 844},
                             has_touch=True, is_mobile=True)
        kacan = kendi_testi(kctx.new_page())
        kctx.close()
        if kacan:
            print('!! KAPI KENDI TESTINDEN GECMEDI — su durumlari yakalayamadi:')
            for x in kacan:
                print('   -', x)
            print('   Kapi duzeltilmeden sonuca guvenilmez.')
            b.close()
            return 2
        print('  kapi kendi testinden gecti (%d bozuk durum yakalandi)' % len(BOZUK))

        for g, dil in PLAN:
            # 768 px ve ustu tablet/masaustu: dokunmatik taklidi KAPATILIR,
            # yoksa hover kurallari devreye girmez ve denetim gercegi yansitmaz.
            dokunmatik = g < 768
            ctx = b.new_context(viewport={'width': g, 'height': 1180 if g >= 768 else 844},
                                has_touch=dokunmatik, is_mobile=dokunmatik)
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: sorun.append('JS hatası: %s' % e))
            for sf in SAYFA:
                pg.goto(yol(dil, sf)); pg.wait_for_timeout(300)
                olcum += 1
                et = '%dpx/%s/%s' % (g, dil, sf.replace('.html', ''))
                esik_tap = TAP if g < 768 else 32
                for x in pg.evaluate(JS, [ESIK, esik_tap, g]):
                    sorun.append('%s: %s' % (et, x))
                dil_kutusu(pg, sorun, et)
                # randevu akisinin her adimi ayri olculur
                if sf == 'randevu.html':
                    for adim in (2, 3, 4):
                        pg.evaluate("n=>git(n)", adim); pg.wait_for_timeout(250)
                        olcum += 1
                        for x in pg.evaluate(JS, [ESIK, esik_tap, g]):
                            sorun.append('%s adım%d: %s' % (et, adim, x))
            print('  %dpx/%s tamam' % (g, dil))
            ctx.close()
        b.close()

    print('\nölçüm: %d' % olcum)
    print('SORUN: %d' % len(sorun))
    for s in sorun:
        print(' -', s)
    return 1 if sorun else 0


if __name__ == '__main__':
    sys.exit(main())
