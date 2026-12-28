/* 28.12 — betiğin yazdığı metinler sayfa dilinde */
var MS_METIN = {
  tr:['Geçişi Başlat','Geçişi Durdur','Kısalt','Devamını Oku'],
  en:['Start Slideshow','Pause Slideshow','Show Less','Read More'],
  sv:['Starta Bildspelet','Pausa Bildspelet','Visa Mindre','Läs Mer'],
  nb:['Start Lysbildefremvisning','Sett Lysbildefremvisning På Pause','Vis Mindre','Les Mer'],
  da:['Start Diasshow','Sæt Diasshow På Pause','Vis Mindre','Læs Mere'],
  fi:['Käynnistä Diaesitys','Keskeytä Diaesitys','Näytä Vähemmän','Lue Lisää'],
  ru:['Запустить Слайд-шоу','Остановить Слайд-шоу','Свернуть','Читать Далее'],
  de:['Diashow Starten','Diashow Anhalten','Weniger Anzeigen','Mehr Lesen'],
  pl:['Uruchom Pokaz','Wstrzymaj Pokaz','Zwiń','Czytaj Więcej'],
};
function msM(i){ return (MS_METIN[document.documentElement.lang] || MS_METIN.en)[i]; }

/* =====================================================================
   MEDUSSA WEB — ortak davranış
   Dil menüsü, mobil menü, slider. Elemanı olmayan sayfada sessizce durur.
   ===================================================================== */
(function(){
  "use strict";
  var slides=[].slice.call(document.querySelectorAll('.slide'));
  var dotsBox=document.getElementById('dots');
  var pauseBtn=document.getElementById('pause');
  var picon=document.getElementById('picon');
  var slider=document.getElementById('slider');
  /* slider olmayan sayfada sessizce çık */
  if(!slider || !dotsBox || !slides.length) return;

  var i=0, timer=null, raf=null, basla=0, duruk=false;
  var azalt=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  slides.forEach(function(_,n){
    var b=document.createElement('button');
    b.className='dot'+(n===0?' on':'');
    /* 23.12: etiket JS'te sabit Türkçeydi, hiçbir dile çevrilemiyordu.
       Şablon artık raydan okunuyor: data-gorsel="%s. görsele git" */
    var sbl = (b.closest('[data-gorsel]') || document.querySelector('[data-gorsel]'));
    sbl = sbl ? sbl.getAttribute('data-gorsel') : '%s';
    b.setAttribute('aria-label', sbl.replace('%s', (n + 1)));
    b.innerHTML='<i></i>';
    b.addEventListener('click',function(){ git(n); });
    dotsBox.appendChild(b);
  });
  var dots=[].slice.call(dotsBox.children);

  function sure(){ return parseInt(slides[i].getAttribute('data-sure'),10)||6000; }

  function cizgi(){
    cancelAnimationFrame(raf);
    dots.forEach(function(d){ d.querySelector('i').style.width='0'; });
    if(azalt||duruk) return;
    basla=performance.now();
    (function adim(t){
      var o=Math.min((t-basla)/sure(),1);
      dots[i].querySelector('i').style.width=(o*100)+'%';
      if(o<1) raf=requestAnimationFrame(adim);
    })(basla);
  }

  function goster(n){
    slides[i].classList.remove('on');
    dots[i].classList.remove('on');
    i=n;
    slides[i].classList.add('on');
    dots[i].classList.add('on');
    cizgi();
  }

  function git(n){ goster(n); kur(); }
  function sonraki(){ goster((i+1)%slides.length); }

  function kur(){
    clearInterval(timer);
    if(duruk||azalt) return;
    timer=setInterval(function(){ sonraki(); kur(); }, sure());
  }

  function durdur(d){
    duruk=d;
    picon.innerHTML = d ? '<path d="M8.5 5.5l9 6.5-9 6.5z"/>' : '<path d="M9.5 5.5v13M14.5 5.5v13"/>';
    pauseBtn.setAttribute('aria-label', msM(d ? 0 : 1));
    if(d){ clearInterval(timer); cancelAnimationFrame(raf); }
    else { kur(); cizgi(); }
  }

  pauseBtn.addEventListener('click',function(){ durdur(!duruk); });

  /* Yalnız klavyeyle gezilirken durur. Fare üzerindeyken DURMAZ —
     23.12: fare slider üstündeyken akmıyor sanılıyordu. */
  slider.addEventListener('focusin',function(){ if(!duruk) clearInterval(timer); });
  slider.addEventListener('focusout',function(){ if(!duruk) kur(); });

  /* parmakla kaydırma */
  var x0=null;
  slider.addEventListener('touchstart',function(e){ x0=e.touches[0].clientX; },{passive:true});
  slider.addEventListener('touchend',function(e){
    if(x0===null) return;
    var f=e.changedTouches[0].clientX-x0;
    if(Math.abs(f)>45) git(f<0 ? (i+1)%slides.length : (i-1+slides.length)%slides.length);
    x0=null;
  },{passive:true});

  cizgi(); kur();
})();


/* ------------------------------------------------------------------
   DİL YOLU (24.12)
   Hem başlıktaki dil seçici hem de dil şeridi aynı hesabı kullanıyor.
   ESKİ HATA: çevrili sayfalar dört isimle sayılıyordu; sayfa sayısı
   12'ye çıkınca sss, bakim, piercing, stiller, gecici-dovme, artistler,
   iletisim, hakkimizda sayfalarında dil değiştirmek kullanıcıyı ana
   sayfaya atıyordu. Liste tersine çevrildi: dil sürümü OLMAYAN üç sayfa
   sayılıyor, gerisi adıyla taşınıyor — yeni sayfa eklendiğinde burayı
   güncellemek gerekmiyor.
------------------------------------------------------------------ */
window.medussaDilYolu = function(yeni){
  var HAZIR = ['tr','en','sv','no','da','fi','ru','de','pl'];
  var CEVRILMEYEN = ['index.html','form.html','fiyat.html',''];
  if(HAZIR.indexOf(yeni) === -1) return null;
  var yol = location.pathname.split('/'),
      dosya = yol.pop(),
      mevcut = yol[yol.length-1];
  if(HAZIR.indexOf(mevcut) > -1) yol.pop();
  if(CEVRILMEYEN.indexOf(dosya) > -1) dosya = 'anasayfa.html';
  if(yeni !== 'tr') yol.push(yeni);
  return yol.join('/') + '/' + (dosya === 'anasayfa.html' ? '' : dosya);
};

/* 26.12: dil degisince sayfanin ayni yerinden devam edilir. Dil surumleri
   ayni yapida oldugu icin ekrandaki blogun sira numarasi saklanir. */
(function(){
  var SEC = 'main section, main article, main h1, main h2, main h3, main figure, footer';
  var AD = 'medussa-yer';
  window.medussaYerYaz = function(){
    var l = document.querySelectorAll(SEC), i = -1, f = 0;
    for(var k = 0; k < l.length; k++){
      var t = l[k].getBoundingClientRect().top;
      if(t <= 90){ i = k; f = t; }
    }
    try{
      sessionStorage.setItem(AD, JSON.stringify({d: location.pathname.split('/').pop(), i: i, f: f, y: window.pageYOffset}));
      if(window.medussaDurumYaz) window.medussaDurumYaz();
    }catch(e){}
  };
  var v; try{ v = JSON.parse(sessionStorage.getItem(AD)); sessionStorage.removeItem(AD); }catch(e){}
  if(!v || v.d !== location.pathname.split('/').pop() || v.y < 40) return;
  function git(){
    var el = document.querySelectorAll(SEC)[v.i];
    var y = el ? el.getBoundingClientRect().top + window.pageYOffset - v.f : v.y;
    window.scrollTo({top: y, behavior: 'instant'});
  }
  window.addEventListener('load', function(){ git(); setTimeout(git, 250); });
})();

/* ---------- Dil seçimi ---------- */
(function(){
  var btn=document.getElementById('langBtn'),
      list=document.getElementById('langList'),
      kod=document.getElementById('langKod');
  if(!btn||!list) return;
  if(kod && btn.getAttribute('aria-label')) btn.setAttribute('aria-label', kod.textContent.trim() + ' – ' + btn.getAttribute('aria-label'));
  function kapat(){ list.classList.remove('acik'); btn.setAttribute('aria-expanded','false'); }
  btn.addEventListener('click',function(e){
    e.stopPropagation();
    var acik=list.classList.toggle('acik');
    btn.setAttribute('aria-expanded', acik?'true':'false');
  });
  list.addEventListener('click',function(e){
    var b=e.target.closest('[data-kod]'); if(!b) return;
    e.preventDefault();
    list.querySelectorAll('[data-kod]').forEach(function(x){ x.removeAttribute('aria-current'); });
    b.setAttribute('aria-current','true');
    var bay=b.querySelector('.bayrak');
    if(bay) btn.querySelector('.bayrak').innerHTML=bay.innerHTML;
    kod.textContent=b.querySelector('.kod').textContent;
    kapat();
    /* o dilin sürümüne git. Türkçe kökte, diğerleri /<kod>/ altında.
       Hazır olmayan dil için sayfa değişmez; seçim görsel kalır. */
    var hedef = window.medussaDilYolu(b.dataset.kod);
    if(hedef){ window.medussaYerYaz(); location.href = hedef; }
  });
  document.addEventListener('click',kapat);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') kapat(); });
})();

/* ------------------------------------------------------------------
   MÜŞTERİ YORUMLARI — kaydırmalı ray
   Ray'in kendisi native scroller: JS olmasa da parmakla kaydırılır.
   ------------------------------------------------------------------ */
(function(){
  var ray = document.getElementById('yrmRay');
  if(!ray) return;
  var kartlar = [].slice.call(ray.querySelectorAll('.yk'));
  if(!kartlar.length) return;
  var geri = document.getElementById('yrmGeri'),
      ileri = document.getElementById('yrmIleri'),
      say  = document.getElementById('yrmSay'),
      duruk = window.matchMedia('(prefers-reduced-motion: reduce)').matches,
      zaman = null;

  function etkin(){
    var sol = ray.scrollLeft, en = 1e9, k = 0;
    for(var i=0;i<kartlar.length;i++){
      var f = Math.abs(kartlar[i].offsetLeft - ray.offsetLeft - sol);
      if(f < en){ en = f; k = i; }
    }
    return k;
  }
  function yaz(){
    var i = etkin();
    if(say) say.textContent = (i+1) + ' / ' + kartlar.length;
    var son = ray.scrollLeft >= ray.scrollWidth - ray.clientWidth - 2;
    if(geri)  geri.disabled  = ray.scrollLeft <= 2;
    if(ileri) ileri.disabled = son;
  }
  function git(yon){
    var i = Math.min(kartlar.length-1, Math.max(0, etkin() + yon));
    ray.scrollTo({left: kartlar[i].offsetLeft - ray.offsetLeft,
                  behavior: duruk ? 'auto' : 'smooth'});
  }
  if(geri)  geri.addEventListener('click',  function(){ git(-1); dur(); });
  if(ileri) ileri.addEventListener('click', function(){ git(1);  dur(); });
  ray.addEventListener('scroll', function(){
    clearTimeout(ray._t); ray._t = setTimeout(yaz, 90);
  });
  ray.addEventListener('keydown', function(e){
    if(e.key === 'ArrowRight'){ e.preventDefault(); git(1);  dur(); }
    if(e.key === 'ArrowLeft'){  e.preventDefault(); git(-1); dur(); }
  });

  /* uzun yorumu aç/kapa */
  ray.addEventListener('click', function(e){
    var v = e.target.closest ? e.target.closest('.yk-dev') : null;
    if(!v) return;
    var kart = v.closest('.yk'), acik = kart.classList.toggle('acik');
    v.setAttribute('aria-expanded', String(acik));
    v.textContent = msM(acik ? 2 : 3);
    dur();
  });

  /* 24.12 — "Orijinali Göster" açıp kapatan düğme buradan kaldırıldı.
     Artık .yk-ac bir bağlantı: Google'daki yorum listesini yeni sekmede
     açar. Tıklanınca kayan şerit dursun, dönen slider okuyanı kaçırmasın. */
  ray.addEventListener('click', function(e){
    if(e.target.closest && e.target.closest('.yk-ac')) dur();
  });

  /* 6 saniyede bir ilerler; sona gelince başa döner.
     Kullanıcı dokununca durur — okuyan birini kaçırmamak için. */
  function kur(){
    if(duruk) return;
    zaman = setInterval(function(){
      var son = ray.scrollLeft >= ray.scrollWidth - ray.clientWidth - 2;
      if(son) ray.scrollTo({left:0, behavior:'smooth'});
      else git(1);
    }, 6000);
  }
  function dur(){ clearInterval(zaman); zaman = null; }
  ray.addEventListener('pointerdown', dur);
  ray.addEventListener('focusin', dur);

  yaz();
  /* görünür olunca başlat, ekrandan çıkınca durdur */
  if('IntersectionObserver' in window){
    new IntersectionObserver(function(g){
      g.forEach(function(x){ if(x.isIntersecting){ if(!zaman) kur(); } else dur(); });
    }, {threshold:.25}).observe(ray);
  } else kur();
})();

/* ------------------------------------------------------------------
   TELEFON MENÜSÜ (23.12) — 767 px altında linkleri açar/kapatır
------------------------------------------------------------------ */
(function(){
  var ac = document.getElementById('navAc');
  var seri = document.querySelector('.nav');
  if(!ac || !seri) return;
  var AD_AC = ac.getAttribute('data-ac') || 'Menu';
  var AD_KAPAT = ac.getAttribute('data-kapat') || 'Close';
  /* 24.12 akşamı — TELEFONDA MENÜNÜN SON MADDELERİNE BASILAMIYORDU.
     Dil karşılama şeridi alta sabit ve z-index:60; açık mobil menü ise
     z-index:40. 360 ve 390 px'te menü ekranın altına kadar uzadığı için
     son maddeler (İletişim, Bakım Rehberi, Hakkımızda) şeridin altında
     kalıyor, dokunuş şeride gidiyordu. Ölçümle bulundu: 40 bulgu, tek sebep.
     Menü açıkken şerit gizlenir — şerit pasif bir öneri, menü aktif işlem.
     Menü kapanınca şerit kendiliğinden geri gelir (sınıf kalkar). */
  function seritGizle(gizle){
    var ds = document.querySelector('.dil-serit');
    if(ds) ds.classList.toggle('menu-acik', !!gizle);
  }
  function kapat(){ seri.classList.remove('acik'); ac.setAttribute('aria-expanded','false');
                    ac.setAttribute('aria-label', AD_AC); seritGizle(false); }
  ac.addEventListener('click', function(e){
    e.stopPropagation();
    var acik = seri.classList.toggle('acik');
    ac.setAttribute('aria-expanded', acik ? 'true' : 'false');
    ac.setAttribute('aria-label', acik ? AD_KAPAT : AD_AC);
    seritGizle(acik);
  });
  document.addEventListener('click', function(e){
    if(seri.classList.contains('acik') && !seri.contains(e.target)) kapat();
  });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape') kapat(); });
  var m = document.getElementById('anaMenu');
  if(m) m.addEventListener('click', function(e){ if(e.target.tagName === 'A') kapat(); });
})();

/* ------------------------------------------------------------------
   MENÜ YÜKSEKLİĞİ (23.12)
   Yapışkan ikinci çubuklar (portfolyo süzgeci) menünün tam altına
   otursun diye yüksekliği ölçüp --menu-y değişkenine yazıyoruz.
   Sabit 57px yazılıydı, menü 65px'ti: aradaki boşluktan içerik sızıyordu.
------------------------------------------------------------------ */
(function(){
  var nav = document.querySelector('.nav');
  if(!nav) return;
  function olc(){
    document.documentElement.style.setProperty(
      '--menu-y', Math.round(nav.getBoundingClientRect().height) + 'px');
  }
  olc();
  window.addEventListener('resize', olc);
  if(window.ResizeObserver) new ResizeObserver(olc).observe(nav);
  window.addEventListener('load', olc);
})();


/* ------------------------------------------------------------------
   AÇILIR GRUPLU MENÜ (24.12)
   Masaüstünde tıkla-aç; üzerine gelince de açılır (yalnız gerçek
   imleci olan cihazlarda — dokunmatikte hover "yapışır"). Escape ve
   dışarı tıklama kapatır. 959 px altında gruplar düz listedir, bu
   yüzden orada hiçbir şey bağlanmaz.
------------------------------------------------------------------ */
(function(){
  var gruplar = [].slice.call(document.querySelectorAll('.mgrup'));
  if(!gruplar.length) return;
  var genis = window.matchMedia('(min-width:960px)');
  var hoverli = window.matchMedia('(hover:hover) and (pointer:fine)');

  function hepsiniKapat(haric){
    gruplar.forEach(function(g){
      if(g !== haric){ g.classList.remove('acik');
        var d = g.querySelector('.mbas'); if(d) d.setAttribute('aria-expanded','false'); }
    });
  }
  gruplar.forEach(function(g){
    var dug = g.querySelector('.mbas');
    if(!dug) return;
    // grup içinde aktif sayfa varsa başlığı işaretle
    if(g.querySelector('a[aria-current="page"]')) g.classList.add('secili');
    dug.addEventListener('click', function(e){
      if(!genis.matches) return;          // telefonda grup düz liste
      e.stopPropagation();
      var acik = !g.classList.contains('acik');
      hepsiniKapat(g);
      g.classList.toggle('acik', acik);
      dug.setAttribute('aria-expanded', acik ? 'true' : 'false');
    });
    dug.addEventListener('keydown', function(e){
      if(!genis.matches) return;
      if(e.key === 'ArrowDown'){
        e.preventDefault(); hepsiniKapat(g); g.classList.add('acik');
        dug.setAttribute('aria-expanded','true');
        var ilk = g.querySelector('.malt a'); if(ilk) ilk.focus();
      }
    });
    // 24.12: kapanma gecikmeli. Fare başlıktan listeye inerken bir an
    // ikisinin de dışında kalabiliyor (çapraz hareket). Anında kapatmak
    // bağlantıyı tıklanamaz yapıyordu; 220 ms bekleyip fare geri gelirse
    // iptal ediyoruz. CSS'teki .malt::before köprüsüyle birlikte çalışır.
    var sayac = null;
    function kapatmayiIptal(){ if(sayac){ clearTimeout(sayac); sayac = null; } }
    g.addEventListener('mouseenter', function(){
      kapatmayiIptal();
      if(genis.matches && hoverli.matches){ hepsiniKapat(g); g.classList.add('acik');
        dug.setAttribute('aria-expanded','true'); }
    });
    g.addEventListener('mouseleave', function(){
      if(genis.matches && hoverli.matches){
        kapatmayiIptal();
        sayac = setTimeout(function(){
          g.classList.remove('acik'); dug.setAttribute('aria-expanded','false');
        }, 220);
      }
    });
    g.addEventListener('focusout', function(e){
      if(genis.matches && !g.contains(e.relatedTarget)){
        g.classList.remove('acik'); dug.setAttribute('aria-expanded','false'); }
    });
  });
  document.addEventListener('click', function(e){
    if(!e.target.closest || !e.target.closest('.mgrup')) hepsiniKapat(null);
  });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape'){
      var acik = document.querySelector('.mgrup.acik');
      hepsiniKapat(null);
      if(acik){ var d = acik.querySelector('.mbas'); if(d) d.focus(); }
    }
  });
  // genişlikten dara geçilince açık grup kalmasın
  genis.addEventListener('change', function(){ hepsiniKapat(null); });
})();

/* ------------------------------------------------------------------
   DİL ŞERİDİ (24.12)
   Metinler burada duruyor, sözlükten gelmiyor: şerit ziyaretçinin
   tarayıcı diline göre yazılır, sayfanın diline göre değil. Bir İsveçli
   Türkçe sayfaya düştüğünde öneriyi İSVEÇÇE görmeli, yoksa anlamaz.
   Bayrak işaretleri baştaki dil menüsünden kopyalanıyor — ikinci bir
   kopya tutulmuyor.
------------------------------------------------------------------ */
(function(){
  var SOZ = {
    tr: ['Bu sayfa Türkçe olarak da var.',        'Türkçeye Geç',        'Kapat'],
    en: ['This page is also available in English.','Switch to English',  'Close'],
    sv: ['Den här sidan finns även på svenska.',  'Byt till svenska',    'Stäng'],
    no: ['Denne siden finnes også på norsk.',     'Bytt til norsk',      'Lukk'],
    da: ['Denne side findes også på dansk.',      'Skift til dansk',     'Luk'],
    fi: ['Tämä sivu on saatavilla myös suomeksi.','Vaihda suomeksi',     'Sulje'],
    ru: ['Эта страница также доступна на русском.','Перейти на русский', 'Закрыть'],
    de: ['Diese Seite gibt es auch auf Deutsch.', 'Auf Deutsch wechseln','Schließen'],
    pl: ['Ta strona jest dostępna także po polsku.','Przełącz na polski','Zamknij']
  };
  /* sayfanın <html lang> değeri: Norveççe sayfalar nb yazıyor */
  var SAYFA_KOD = {tr:'tr', en:'en', sv:'sv', nb:'no', no:'no',
                   da:'da', fi:'fi', ru:'ru', de:'de', pl:'pl'};
  var ANAHTAR = 'medussa-dil';

  function tercih(){
    try { return localStorage.getItem(ANAHTAR); } catch(e){ return null; }
  }
  function tercihYaz(v){
    try { localStorage.setItem(ANAHTAR, v); } catch(e){}
  }
  /* tarayıcının istediği ilk desteklenen dil */
  function tarayiciDili(){
    var liste = navigator.languages && navigator.languages.length
                ? navigator.languages : [navigator.language || ''];
    for(var i=0;i<liste.length;i++){
      var k = String(liste[i]).toLowerCase().split('-')[0];
      if(k === 'nb' || k === 'nn') k = 'no';
      if(SOZ[k]) return k;
    }
    return null;
  }

  function kur(){
    if(tercih()) return;                       /* bir kez karar verdi */
    var sayfa = SAYFA_KOD[(document.documentElement.lang || 'tr').toLowerCase()] || 'tr';
    var istenen = tarayiciDili();
    if(!istenen || istenen === sayfa) return;  /* zaten doğru dilde */
    var hedef = window.medussaDilYolu && window.medussaDilYolu(istenen);
    if(!hedef) return;

    var metin = SOZ[istenen];
    var serit = document.createElement('div');
    serit.className = 'dil-serit';
    serit.setAttribute('role','region');
    serit.setAttribute('aria-label', metin[0]);
    serit.lang = istenen === 'no' ? 'nb' : istenen;

    var bay = document.createElement('span');
    bay.className = 'bayrak';
    var kaynak = document.querySelector('#langList [data-kod="' + istenen + '"] .bayrak');
    if(kaynak) bay.innerHTML = kaynak.innerHTML;

    var p = document.createElement('p'); p.textContent = metin[0];
    var a = document.createElement('a');
    a.className = 'gec'; a.href = hedef; a.textContent = metin[1];
    a.addEventListener('click', function(){ tercihYaz(istenen); window.medussaYerYaz(); });

    var kapat = document.createElement('button');
    kapat.type = 'button'; kapat.className = 'kapat';
    kapat.setAttribute('aria-label', metin[2]);
    kapat.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' +
                      '<path d="M6.4 6.4l11.2 11.2M17.6 6.4L6.4 17.6"/></svg>';
    kapat.addEventListener('click', function(){
      tercihYaz(sayfa);                        /* bu dilde kalmayı seçti */
      serit.classList.remove('acik'); document.body.classList.remove('serit-var');
      setTimeout(function(){ serit.remove(); document.body.classList.remove('serit-var'); }, 0);
    });

    serit.appendChild(bay); serit.appendChild(p);
    serit.appendChild(a);   serit.appendChild(kapat);
    document.body.appendChild(serit);
    serit.classList.add('acik');
    // :has desteklemeyen motorlar icin yedek: body'ye sinif ekle.
    // CSS tarafi body:has(.dil-serit.acik) ile ayni dolguyu verir.
    document.body.classList.add('serit-var');
    // 28.12: serit, randevu "Devam" dugmesini ortuyordu. Seridin gercek
    // yuksekligi CSS'e verilir; alta yapisik dugmeler onun ustune cikar.
    var olc = function(){
      if(serit.offsetHeight) document.documentElement.style.setProperty('--serit-h', serit.offsetHeight + 'px');
    };
    olc(); window.addEventListener('resize', olc);
    kapat.addEventListener('click', function(){
      window.removeEventListener('resize', olc);
      document.documentElement.style.removeProperty('--serit-h');
    });
  }
  if(document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', kur);
  else kur();
})();

/* 28.12 — eksik kalan son satır ortalanır (telefon, tablet) */
(function(){
  var SEC = '.pr-izgara,#isler.izgara,.ar-izgara,.belgeler,.gc-kim,.haklar,.st-izgara,.bk-yapma ul,#bolgeler';
  function diz(){
    document.querySelectorAll(SEC).forEach(function(g){
      [].forEach.call(g.children, function(c){ c.style.translate = ''; });
      var cs = getComputedStyle(g);
      if(innerWidth >= 1200 || cs.display !== 'grid') return;
      var k = [].filter.call(g.children, function(c){ return c.offsetParent !== null; });
      var kol = cs.gridTemplateColumns.split(' ').filter(function(x){ return parseFloat(x) > 0; });
      var r = k.length % kol.length;
      if(kol.length < 2 || !r) return;
      var kay = (kol.length - r) * (parseFloat(kol[0]) + (parseFloat(cs.columnGap) || 0)) / 2;
      k.slice(-r).forEach(function(c){ c.style.translate = kay + 'px 0'; });
    });
  }
  var bekle;
  function sonra(){ clearTimeout(bekle); bekle = setTimeout(diz, 60); }
  addEventListener('load', diz); addEventListener('resize', sonra);
  document.addEventListener('click', sonra);
  if(window.MutationObserver) new MutationObserver(sonra).observe(document.body, {childList:true, subtree:true});
  diz();
})();

/* 28.12: telefonda alt alta iki dugmenin ikonlari ayni dikey cizgide (yazilar oynamaz) */
(function ikonHizala(){
  function uygula(){
    document.querySelectorAll('.slide .acts').forEach(function(a){
      var ik = a.querySelectorAll('a.btn > .ic'); if(ik.length < 2) return;
      ik[1].style.position = 'relative'; ik[1].style.left = '0px';
      if(innerWidth > 600) return;
      ik[1].style.left = (ik[0].offsetLeft - ik[1].offsetLeft) + 'px';
    });
  }
  uygula(); addEventListener('resize', uygula);
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(uygula);
})();
