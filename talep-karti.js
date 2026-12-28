/* ---------- Talep karti: telefonda canvas ile 1080 px JPEG (sunucuya yuk yok). Kartta telefon ve e-posta YOK. ---------- */
(function(){
  var foto = null;
  var F = 'Montserrat, Arial, sans-serif';
  var sec = document.getElementById('fotoSec'), gir = document.getElementById('foto'),
      kutu = document.getElementById('fotoKutu'), img = document.getElementById('fotoOn'),
      sil = document.getElementById('fotoSil'),
      alan = document.getElementById('kartAlan'), on = document.getElementById('kartOn');
  sec.addEventListener('click', function(){ gir.click(); });
  gir.addEventListener('change', function(){
    var f = gir.files && gir.files[0]; if(!f || !/^image\//.test(f.type)) return;
    var u = URL.createObjectURL(f), i = new Image();
    i.onload = function(){ foto = i; img.src = u; kutu.hidden = false; sec.hidden = true; };
    i.onerror = function(){ URL.revokeObjectURL(u); gir.value = ''; };
    i.src = u;
  });
  sil.addEventListener('click', function(){ foto = null; gir.value = ''; img.removeAttribute('src'); kutu.hidden = true; sec.hidden = false; });

  function yazi(s){ var e = document.querySelector(s); return e ? e.textContent.trim() : ''; }
  function veri(){
    var alanlar = [];
    ['ozIslem','ozBoyut','ozBolge','ozRenk','ozTarih'].forEach(function(id){
      var v = document.getElementById(id), r = v.closest('.oz-sat');
      if(r.hidden || v.classList.contains('bos') || v.textContent.trim() === '—') return;
      alanlar.push({l: r.querySelector('.l').textContent.trim(), v: v.textContent.trim()});
    });
    var fk = document.getElementById('fikir'), ad = document.getElementById('ad');
    return { baslik: alan.dataset.baslik, ref: yazi('#refNo'), ad: ad.value.trim(), adL: ad.closest('.al').querySelector('label').textContent.trim(),
             fikir: fk.value.trim(), fikirL: fk.closest('.al').querySelector('label').textContent.trim(), alanlar: alanlar };
  }
  function satirlar(x, metin, en){
    var out = [];
    metin.split(/\n+/).forEach(function(p){
      var s = '';
      p.split(/\s+/).filter(Boolean).forEach(function(k){
        var d = s ? s + ' ' + k : k;
        if(x.measureText(d).width <= en){ s = d; return; }
        if(s) out.push(s);
        s = '';
        for(var i = 0; i < k.length; i++){ if(x.measureText(s + k[i]).width > en){ out.push(s); s = ''; } s += k[i]; }
      });
      if(s) out.push(s);
    });
    return out;
  }
  function yuvar(x, l, t, w, h, r){ x.beginPath(); x.moveTo(l+r,t); x.arcTo(l+w,t,l+w,t+h,r); x.arcTo(l+w,t+h,l,t+h,r); x.arcTo(l,t+h,l,t,r); x.arcTo(l,t,l+w,t,r); x.closePath(); }
  /* yaziyi boyali sinirina gore tam ortalar */
  function orta(x, t, cx, cy){
    var m = x.measureText(t);
    x.textAlign = 'left'; x.textBaseline = 'alphabetic';
    x.fillText(t, cx - (m.actualBoundingBoxRight - m.actualBoundingBoxLeft) / 2, cy + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
  }
  function sigdir(x, t, en, boy, kalin){ do { x.font = kalin + ' ' + boy + 'px ' + F; boy--; } while(x.measureText(t).width > en && boy > 18); }

  function kartCiz(v){
    var logo = new Image();
    var yuk = new Promise(function(ok){ logo.onload = logo.onerror = ok; logo.src = document.querySelector('.logo img').src; });
    var fy = (document.fonts && document.fonts.load) ? Promise.all(['500','600','700'].map(function(w){ return document.fonts.load(w + ' 32px Montserrat', v.fikir + v.ad + 'ığşİ').catch(function(){}); })) : Promise.resolve();
    return Promise.all([yuk, fy]).then(function(){ return new Promise(function(ok, hata){
      var W = 1080, M = 48, IW = W - 2*M, C = W/2;
      var c = document.createElement('canvas'), x = c.getContext('2d');
      x.font = '500 34px ' + F;
      var fs = v.fikir ? satirlar(x, v.fikir, IW - 80) : [];
      if(fs.length > 12){ fs = fs.slice(0, 12); fs[11] = fs[11].replace(/.{3}$/, '') + '…'; }
      var fotoH = foto ? Math.round(Math.min(Math.max(foto.naturalHeight / foto.naturalWidth, 0.6), 1.1) * IW) : 0;
      var fikirH = fs.length ? 100 + fs.length * 50 : 0;
      var n = v.alanlar.length, sira = Math.ceil(n / 2), alanH = sira * 132 + (sira - 1) * 20;
      var H = 330 + (fotoH ? fotoH + 32 : 0) + (fikirH ? fikirH + 32 : 0) + alanH + 150;
      c.width = W; c.height = H;
      x.fillStyle = '#FFFFFF'; x.fillRect(0, 0, W, H);
      if(logo.naturalWidth){ var lw = 120, lh = lw * logo.naturalHeight / logo.naturalWidth; x.drawImage(logo, C - lw/2, 40, lw, lh); }
      x.fillStyle = '#2E109B'; x.font = '700 40px ' + F; orta(x, 'MEDUSSA TATTOO', C, 202);
      x.fillStyle = '#1F1B2E'; sigdir(x, v.baslik + ' · ' + v.ref, IW, 30, '600'); orta(x, v.baslik + ' · ' + v.ref, C, 254);
      if(v.ad){ sigdir(x, v.ad, IW, 30, '500'); orta(x, v.ad, C, 298); }
      var y = 330;
      if(fotoH){
        x.save(); yuvar(x, M, y, IW, fotoH, 24); x.clip();
        x.fillStyle = '#F3F0F9'; x.fillRect(M, y, IW, fotoH);
        var o = Math.min(IW / foto.naturalWidth, fotoH / foto.naturalHeight), fw = foto.naturalWidth*o, fh = foto.naturalHeight*o;
        x.drawImage(foto, C - fw/2, y + (fotoH - fh)/2, fw, fh); x.restore();
        y += fotoH + 32;
      }
      if(fikirH){
        x.fillStyle = '#F3F0F9'; yuvar(x, M, y, IW, fikirH, 24); x.fill();
        x.fillStyle = '#5313AE'; sigdir(x, v.fikirL, IW - 80, 28, '700'); orta(x, v.fikirL, C, y + 46);
        x.fillStyle = '#1F1B2E'; x.font = '500 34px ' + F;
        fs.forEach(function(s, i){ orta(x, s, C, y + 108 + i*50); });
        y += fikirH + 32;
      }
      var kw = (IW - 20) / 2;
      v.alanlar.forEach(function(a, i){
        var tek = (i === n - 1 && n % 2 === 1);
        var l = M + (tek ? 0 : (i % 2) * (kw + 20)), t = y + Math.floor(i/2) * 152, w = tek ? IW : kw;
        x.fillStyle = '#FFFFFF'; yuvar(x, l, t, w, 132, 24); x.fill(); x.lineWidth = 2; x.strokeStyle = '#D3C8E8'; x.stroke();
        x.fillStyle = '#5313AE'; sigdir(x, a.l, w - 40, 26, '700'); orta(x, a.l, l + w/2, t + 42);
        x.fillStyle = '#1F1B2E'; sigdir(x, a.v, w - 40, 34, '600'); orta(x, a.v, l + w/2, t + 90);
      });
      y += alanH + 48;
      x.fillStyle = '#2E109B'; x.fillRect(0, y, W, H - y);
      x.fillStyle = '#FFFFFF'; x.font = '600 28px ' + F; orta(x, 'Alanya · Since 2002 · medussatattoo.com', C, y + (H - y)/2);
      try { c.toBlob(function(b){ b ? ok(b) : hata(new Error('bos')); }, 'image/jpeg', 0.92); } catch(e){ hata(e); }
    }); });
  }

  /* sohbet on izlemesi: 1200x630 (WhatsApp baglanti resmi) */
  function onCiz(v){
    return new Promise(function(ok, hata){
      var W = 1200, H = 630, c = document.createElement('canvas'), x = c.getContext('2d');
      c.width = W; c.height = H;
      x.fillStyle = '#FFFFFF'; x.fillRect(0, 0, W, H);
      var sol = 0;
      if(foto){
        sol = 480; x.fillStyle = '#F3F0F9'; x.fillRect(0, 0, sol, H - 80);
        var o = Math.min((sol - 40) / foto.naturalWidth, (H - 120) / foto.naturalHeight), fw = foto.naturalWidth*o, fh = foto.naturalHeight*o;
        x.drawImage(foto, (sol - fw)/2, (H - 80 - fh)/2, fw, fh);
      }
      var cx = sol + (W - sol)/2, en = W - sol - 80;
      var sat = v.alanlar.map(function(a){ return a.v; });
      var y = (H - 80 - (130 + sat.length * 58)) / 2 + 40;
      x.fillStyle = '#2E109B'; sigdir(x, 'MEDUSSA TATTOO', en, 52, '700'); orta(x, 'MEDUSSA TATTOO', cx, y);
      x.fillStyle = '#1F1B2E'; sigdir(x, v.ref + (v.ad ? ' · ' + v.ad : ''), en, 32, '600'); orta(x, v.ref + (v.ad ? ' · ' + v.ad : ''), cx, y + 62);
      sat.forEach(function(t, i){ x.fillStyle = '#1F1B2E'; sigdir(x, t, en, 38, '600'); orta(x, t, cx, y + 140 + i*58); });
      x.fillStyle = '#2E109B'; x.fillRect(0, H - 80, W, 80);
      x.fillStyle = '#FFFFFF'; x.font = '600 28px ' + F; orta(x, 'Alanya · Since 2002 · medussatattoo.com', W/2, H - 40);
      c.toBlob(function(b){ b ? ok(b) : hata(new Error('bos')); }, 'image/jpeg', 0.9);
    });
  }

  /* karti cizer, siteye yukler; baglantiyi dondurur, olmazsa bos */
  window.kartYukle = function(){
    var v = veri(); alan.hidden = true;
    var is = kartCiz(v).then(function(k){
      if(on.src) URL.revokeObjectURL(on.src); on.src = URL.createObjectURL(k); alan.hidden = false;
      return onCiz(v).then(function(o){
        var f = new FormData();
        f.append('kart', k, 'kart.jpg'); f.append('on', o, 'on.jpg'); f.append('ref', v.ref);
        return fetch('/kart.php', {method: 'POST', body: f}).then(function(r){ return r.ok ? r.json() : {}; });
      });
    }).then(function(j){ return (j && j.url) || ''; }).catch(function(){ return ''; });
    return Promise.race([is, new Promise(function(ok){ setTimeout(function(){ ok(''); }, 8000); })]);
  };
})();
