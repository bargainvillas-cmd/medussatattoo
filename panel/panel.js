/* =====================================================================
   MEDUSSA PANEL — ortak menü ve davranış
   Menü tek yerden yönetilir; aktif sayfa dosya adından bulunur.
   Laravel'e geçince resources/views/partials/sidebar.blade.php olur.
   ===================================================================== */
var MENU = [
 {
  "grup": "Günlük",
  "ogeler": [
   {
    "ad": "Bölümler",
    "sayfa": "bolumler.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><path d=\"M4 11l8-7 8 7\"/><path d=\"M6.5 9.8V20h11V9.8\"/></svg>"
   },
   {
    "ad": "Bugün",
    "sayfa": "bugun.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><rect x=\"3.6\" y=\"5.4\" width=\"16.8\" height=\"15\" rx=\"3.4\"/><path d=\"M3.6 10.2h16.8\"/><path d=\"M8.3 3.6v3.5M15.7 3.6v3.5\"/></svg>"
   },
   {
    "ad": "Hızlı Kayıt",
    "sayfa": "hizli-kayit.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><circle cx=\"12\" cy=\"12\" r=\"8\"/><path d=\"M12 8.5v7M8.5 12h7\"/></svg>"
   },
   {
    "ad": "Lead",
    "sayfa": "lead.html",
    "tag": "4",
    "ikon": "<svg viewBox=\"0 0 24 24\"><g transform=\"translate(0.0 -0.25)\"><path d=\"M20 15.2a1.8 1.8 0 0 1-1.8 1.8H8L4 20.5V5.8A1.8 1.8 0 0 1 5.8 4h12.4A1.8 1.8 0 0 1 20 5.8z\"/></g></svg>"
   }
  ]
 },
 {
  "grup": "Operasyon",
  "ogeler": [
   {
    "ad": "Randevular",
    "sayfa": "randevular.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><rect x=\"3.6\" y=\"5.4\" width=\"16.8\" height=\"15\" rx=\"3.4\"/><path d=\"M3.6 10.2h16.8\"/><path d=\"M8.3 3.6v3.5M15.7 3.6v3.5\"/><circle cx=\"8.4\" cy=\"14.4\" r=\"1.15\"/><path d=\"M11.8 14.4h4.6\"/></svg>"
   },
   {
    "ad": "İşlemler",
    "sayfa": "islemler.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><path d=\"M5 6.5h14M5 12h14M5 17.5h9\"/><circle cx=\"18.2\" cy=\"17.5\" r=\"2.3\"/></svg>"
   },
   {
    "ad": "Müşteriler",
    "sayfa": "musteriler.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><g transform=\"translate(0.0 -0.5)\"><circle cx=\"9.5\" cy=\"8.5\" r=\"3.5\"/><path d=\"M4 20c0-3.3 2.5-5.6 5.5-5.6s5.5 2.3 5.5 5.6\"/><path d=\"M17 11h3M18.5 9.5v3\"/></g></svg>"
   },
   {
    "ad": "Ödemeler",
    "sayfa": "odemeler.html",
    "tag": "2",
    "ikon": "<svg viewBox=\"0 0 24 24\"><rect x=\"4\" y=\"6\" width=\"16\" height=\"12\" rx=\"2\"/><path d=\"M4 10.5h16M7.5 14.5h3.5\"/></svg>"
   },
   {
    "ad": "Artistler",
    "sayfa": "artistler.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><g transform=\"translate(0.0 -0.5)\"><circle cx=\"12\" cy=\"8.3\" r=\"3.8\"/><path d=\"M4.4 20c0-3.9 3.3-6.3 7.6-6.3s7.6 2.4 7.6 6.3\"/></g></svg>"
   },
   {
    "ad": "Hizmet & Fiyat",
    "sayfa": "hizmet-fiyat.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><path d=\"M4.6 10.4V6.2A1.6 1.6 0 0 1 6.2 4.6h4.2l8.4 8.4a1.6 1.6 0 0 1 0 2.3l-4.1 4.1a1.6 1.6 0 0 1-2.3 0z\"/><circle cx=\"8.6\" cy=\"8.6\" r=\"1.3\"/></svg>"
   }
  ]
 },
 {
  "grup": "Takip",
  "ogeler": [
   {
    "ad": "Muvafakat",
    "sayfa": "muvafakat.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><path d=\"M14 4v4.5h4.5\"/><path d=\"M14 4H6.5A1.5 1.5 0 0 0 5 5.5v13A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V8.5z\"/><path d=\"M8.5 13.5h7M8.5 16.5h4.5\"/></svg>"
   },
   {
    "ad": "Aftercare",
    "sayfa": "aftercare.html",
    "tag": "3",
    "ikon": "<svg viewBox=\"0 0 24 24\"><g transform=\"translate(0.0 -0.65)\"><path d=\"M12 19.8s-7-4.5-7-9.3A3.8 3.8 0 0 1 12 7.6a3.8 3.8 0 0 1 7 2.9c0 4.8-7 9.3-7 9.3z\"/></g></svg>"
   },
   {
    "ad": "Yorumlar",
    "sayfa": "yorumlar.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><g transform=\"translate(0.0 0.35)\"><path d=\"M12 4.3l2.4 4.85 5.35.78-3.87 3.77.91 5.33L12 16.5l-4.79 2.53.91-5.33L4.25 9.93l5.35-.78z\"/></g></svg>"
   },
   {
    "ad": "Medya / Portfolyo",
    "sayfa": "medya.html",
    "tag": "6",
    "ikon": "<svg viewBox=\"0 0 24 24\"><rect x=\"3.4\" y=\"4.6\" width=\"17.2\" height=\"14.8\" rx=\"3\"/><circle cx=\"8.8\" cy=\"9.6\" r=\"1.9\"/><path d=\"M3.4 16.2l4.6-4.1 3.4 3 3.3-2.8 5.3 4.6\"/></svg>"
   },
   {
    "ad": "Raporlar",
    "sayfa": "raporlar.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><g transform=\"translate(0.0 -0.25)\"><path d=\"M4.5 20V6A1.5 1.5 0 0 1 6 4.5h12A1.5 1.5 0 0 1 19.5 6v14\"/><path d=\"M4.5 20l4.8-4.8 3.8 2.9 2.9-2.9 3.5 4.8\"/></g></svg>"
   },
   {
    "ad": "Ayarlar & Yetkiler",
    "sayfa": "ayarlar.html",
    "tag": null,
    "ikon": "<svg viewBox=\"0 0 24 24\"><rect x=\"5\" y=\"10.4\" width=\"14\" height=\"9\" rx=\"2.2\"/><path d=\"M8.4 10.4V7.8a3.6 3.6 0 0 1 7.2 0v2.6\"/><circle cx=\"12\" cy=\"14.9\" r=\"1.3\"/></svg>"
   }
  ]
 }
];

var CIKIS_IKON = '<svg viewBox="0 0 24 24"><path d="M14.5 16.5L19 12l-4.5-4.5"/><path d="M19 12H9.5"/><path d="M12 19.5H6.5A1.5 1.5 0 0 1 5 18V6a1.5 1.5 0 0 1 1.5-1.5H12"/></svg>';

/* --- sol menüyü kur --- */
function menuKur(){
  var yan=document.querySelector('.side'); if(!yan) return;
  var buSayfa=(location.pathname.split('/').pop()||'bolumler.html').toLowerCase();
  var h='';
  MENU.forEach(function(g){
    h+='<div class="navgroup"><p>'+g.grup+'</p>';
    g.ogeler.forEach(function(o){
      var aktif = o.sayfa.toLowerCase()===buSayfa ? ' on' : '';
      h+='<a class="nav'+aktif+'" href="'+o.sayfa+'">'
       + '<span class="ic">'+o.ikon+'</span><span class="t">'+o.ad+'</span>'
       + (o.tag?'<span class="tag">'+o.tag+'</span>':'') + '</a>';
    });
    h+='</div>';
  });
  h+='<div class="side-foot"><p class="last">Son giriş: <span id="lastLogin">—</span></p>'
   + '<button class="out"><span class="ic">'+CIKIS_IKON+'</span><span>Çıkış</span></button></div>';
  yan.insertAdjacentHTML('beforeend', h);
}

/* --- canlı tarih --- */
var GUNLER=['Pazar','Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi'];
var AYLAR=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
function tarihYaz(){
  var d=new Date(), e=document.getElementById('bugun');
  if(e) e.textContent=d.getDate()+' '+AYLAR[d.getMonth()]+' '+GUNLER[d.getDay()];
  var l=document.getElementById('lastLogin');
  if(l){ var o=new Date(d.getTime()-16*3600*1000);
    l.textContent=('0'+o.getDate()).slice(-2)+'.'+('0'+(o.getMonth()+1)).slice(-2)+'.'+o.getFullYear()
      +' '+('0'+o.getHours()).slice(-2)+':'+('0'+o.getMinutes()).slice(-2); }
}

/* --- menü daraltma (tercih tarayıcıda saklanır) --- */
function daraltmaKur(){
  var d=document.getElementById('tog');
  if(!d) return;
  try{ if(localStorage.getItem('medussa_menu')==='dar') document.body.classList.add('min'); }catch(e){}
  d.addEventListener('click',function(){
    var dar=document.body.classList.toggle('min');
    try{ localStorage.setItem('medussa_menu', dar?'dar':'genis'); }catch(e){}
    d.setAttribute('aria-label', dar?'Menüyü genişlet':'Menüyü daralt');
  });
}

/* --- mobil menü: düğme, perde, Esc --- */
function mobilMenuKur(){
  var ust=document.querySelector('.topbar'); if(!ust) return;
  if(!document.querySelector('.menu-dugme')){
    ust.insertAdjacentHTML('afterbegin',
      '<button class="menu-dugme" id="menuDugme" aria-label="Menüyü aç" aria-expanded="false">'
      + '<svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>');
  }
  if(!document.querySelector('.perde-menu')){
    document.body.insertAdjacentHTML('beforeend',
      '<button class="perde-menu" id="perdeMenu" aria-label="Menüyü kapat" tabindex="-1"></button>');
  }
  /* 24.12: varlık SINIFLA kontrol ediliyordu ama arama ID ileydi. Ekranda elle
     yazılmış, id'siz bir .menu-dugme varsa enjeksiyon atlanıyor, getElementById
     null dönüyor ve mobil menü o ekranda hiç açılmıyordu. Sınıfla ara, id'yi
     eksikse kendimiz koy. */
  var d=document.querySelector('.menu-dugme'), perde=document.querySelector('.perde-menu');
  if(!d || !perde) return;
  if(!d.id) d.id='menuDugme';
  if(!perde.id) perde.id='perdeMenu';
  function ac(a){
    document.body.classList.toggle('menu-acik', a);
    d.setAttribute('aria-expanded', a?'true':'false');
    d.setAttribute('aria-label', a?'Menüyü kapat':'Menüyü aç');
    perde.tabIndex = a?0:-1;
  }
  d.addEventListener('click', function(){ ac(!document.body.classList.contains('menu-acik')); });
  perde.addEventListener('click', function(){ ac(false); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape') ac(false); });
  /* menüden bir yere gidilince kapansın */
  var yan=document.querySelector('.side');
  if(yan) yan.addEventListener('click', function(e){ if(e.target.closest('.nav')) ac(false); });
  /* masaüstüne dönülünce temizle */
  window.addEventListener('resize', function(){
    if(window.innerWidth>991) ac(false);
  });
}

document.addEventListener('DOMContentLoaded', function(){
  menuKur(); tarihYaz(); daraltmaKur(); mobilMenuKur();
});
