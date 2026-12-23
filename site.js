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
    b.setAttribute('aria-label',(n+1)+'. görsele git');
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
    pauseBtn.setAttribute('aria-label', d ? 'Geçişi başlat' : 'Geçişi durdur');
    if(d){ clearInterval(timer); cancelAnimationFrame(raf); }
    else { kur(); cizgi(); }
  }

  pauseBtn.addEventListener('click',function(){ durdur(!duruk); });

  /* fare üzerindeyken ve odaklanınca durur */
  slider.addEventListener('mouseenter',function(){ if(!duruk){ clearInterval(timer); cancelAnimationFrame(raf);} });
  slider.addEventListener('mouseleave',function(){ if(!duruk){ kur(); cizgi(); } });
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

/* ---------- Dil seçimi ---------- */
(function(){
  var btn=document.getElementById('langBtn'),
      list=document.getElementById('langList'),
      kod=document.getElementById('langKod');
  if(!btn||!list) return;
  function kapat(){ list.classList.remove('acik'); btn.setAttribute('aria-expanded','false'); }
  btn.addEventListener('click',function(e){
    e.stopPropagation();
    var acik=list.classList.toggle('acik');
    btn.setAttribute('aria-expanded', acik?'true':'false');
  });
  list.addEventListener('click',function(e){
    var b=e.target.closest('button[data-kod]'); if(!b) return;
    list.querySelectorAll('button[data-kod]').forEach(function(x){ x.removeAttribute('aria-current'); });
    b.setAttribute('aria-current','true');
    var bay=b.querySelector('.bayrak');
    if(bay) btn.querySelector('.bayrak').innerHTML=bay.innerHTML;
    kod.textContent=b.querySelector('.kod').textContent;
    kapat();
  });
  document.addEventListener('click',kapat);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') kapat(); });
})();
