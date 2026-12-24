# -*- coding: utf-8 -*-
"""Ortak .cip dugme bileseni + tema ikonlari (tek kaynak)."""

CSS = '''
/* =====================================================================
   .cip — SİTE GENELİ DÜĞME STANDARDI (23.12)
   Tek kural: aynı ızgarada her düğme aynı yükseklikte, aynı genişlikte,
   aralıklar eşit. auto-FILL kullanılır (auto-fit değil): son satırda
   eksik varsa kalanlar esnemez, hepsi aynı boyda kalır.
   ===================================================================== */
.cip-gr{display:grid;gap:var(--s2);
  grid-template-columns:repeat(auto-fill,minmax(var(--cip-en,152px),1fr));}
.cip-gr.dar{--cip-en:122px;}
.cip-gr.genis{--cip-en:176px;}

.cip{display:flex;align-items:center;justify-content:center;gap:7px;
  height:var(--cip-y,44px);min-width:0;padding:0 var(--s3);
  border:1px solid var(--line-strong);border-radius:999px;background:var(--surface);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9), var(--shadow);
  font:inherit;font-size:13.5px;font-weight:600;color:var(--ink);
  cursor:pointer;text-align:center;line-height:1;
  transition:background .15s ease,border-color .15s ease,
             transform .15s ease,box-shadow .15s ease,color .15s ease;}
.cip > .ad{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.cip > .ic{width:17px;height:17px;flex:0 0 auto;display:block;}
.cip > .ic svg{width:17px;height:17px;display:block;stroke:currentColor;
  stroke-width:1.5;fill:none;stroke-linecap:round;stroke-linejoin:round;}
.cip > .sy{flex:0 0 auto;font-size:11.5px;font-weight:700;color:var(--muted);
  font-variant-numeric:tabular-nums;}

.cip:hover{background:var(--violet-wash);border-color:#C6B9E2;
  transform:translateY(-1px);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.9), var(--shadow-hover);}
.cip:active{transform:none;box-shadow:var(--shadow-press);}
.cip:focus-visible{outline:2px solid var(--violet);outline-offset:2px;}

.cip.on,.cip[aria-pressed="true"]{background:var(--violet);border-color:var(--violet);
  color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.22), var(--shadow);}
.cip.on .sy,.cip[aria-pressed="true"] .sy{color:rgba(255,255,255,.82);}
.cip.on:hover,.cip[aria-pressed="true"]:hover{background:var(--violet-deep);
  border-color:var(--violet-deep);}

@media (max-width:520px){
  .cip-gr{--cip-en:132px;gap:var(--s1) var(--s2);}
  .cip-gr.dar{--cip-en:108px;}
  .cip{font-size:12.5px;--cip-y:42px;padding:0 var(--s2);gap:5px;}
}
'''

# tema ikonlari — anasayfa kartlariyla ayni cizim
IKON = {
 'hepsi':'<rect x="3.6" y="3.6" width="7.2" height="7.2" rx="2"/><rect x="13.2" y="3.6" width="7.2" height="7.2" rx="2"/><rect x="3.6" y="13.2" width="7.2" height="7.2" rx="2"/><rect x="13.2" y="13.2" width="7.2" height="7.2" rx="2"/>',
 'hayvan':'<path d="M5.5 11.5c0-3.3 2.9-6 6.5-6s6.5 2.7 6.5 6c0 2.4-1.4 4-3 5.2-1 .8-1.4 1.6-1.5 2.8h-4c-.1-1.2-.5-2-1.5-2.8-1.6-1.2-3-2.8-3-5.2z"/><path d="M8 5.2L6.4 3M16 5.2L17.6 3"/>',
 'cicek':'<circle cx="12" cy="10.5" r="2.4"/><path d="M12 8.1c0-2.4 1.2-4.1 2.8-4.1 1.3 0 2 1.1 2 2.4 0 2-1.9 3.3-4.8 4.1"/><path d="M12 8.1c0-2.4-1.2-4.1-2.8-4.1-1.3 0-2 1.1-2 2.4 0 2 1.9 3.3 4.8 4.1"/><path d="M12 12.9v7.5"/>',
 'renkli':'<circle cx="12" cy="12" r="8.2"/><path d="M12 3.8a8.2 8.2 0 0 1 0 16.4"/><circle cx="9.4" cy="9.6" r="1.1"/><circle cx="9.4" cy="14.4" r="1.1"/><circle cx="13.6" cy="12" r="1.1"/>',
 'portre':'<circle cx="12" cy="8.8" r="3.9"/><path d="M4.6 20c0-4 3.3-6.5 7.4-6.5s7.4 2.5 7.4 6.5"/>',
 'semboller':'<path d="M12 3.8l7 4v5.2c0 3.6-2.9 6.2-7 7.2-4.1-1-7-3.6-7-7.2V7.8z"/><path d="M9.4 12.2l1.9 1.9 3.4-3.6"/>',
 'kapatma':'<path d="M4.6 15.4l6-6a3.4 3.4 0 0 1 4.8 0l4 4"/><rect x="3.4" y="4.4" width="17.2" height="15.2" rx="2.8"/><circle cx="9" cy="9" r="1.4"/>',
 'kafatasi':'<path d="M12 3.4c4 0 7 3 7 6.8 0 2.4-1 3.8-1 5.2v1.4H6v-1.4c0-1.4-1-2.8-1-5.2 0-3.8 3-6.8 7-6.8z"/><circle cx="9.4" cy="10.6" r="1.5"/><circle cx="14.6" cy="10.6" r="1.5"/><path d="M9.4 20.6v-3.8M12 20.6v-3.8M14.6 20.6v-3.8"/>',
 'yazi':'<path d="M5 18.5c2.4-1.6 4.1-4 5-7.1.9 3.1 2.6 5.5 5 7.1"/><path d="M4.5 12.5h15"/><path d="M8 6.5h8"/>',
 'minimal':'<circle cx="12" cy="12" r="7.6"/><path d="M12 8.6v6.8"/>',
 'mitoloji':'<path d="M7.5 9.8a4.5 4.5 0 0 1 9 0c0 2-1 3-1 4.4v1.3h-7v-1.3c0-1.4-1-2.4-1-4.4z"/><path d="M9.5 18.5h5M10 20.8h4"/><circle cx="10" cy="10" r=".9"/><circle cx="14" cy="10" r=".9"/>',
 'japon':'<circle cx="12" cy="12" r="8.2"/><path d="M12 3.8c-2.6 2.4-2.6 13.4 0 16.4"/><path d="M4.4 9.4h15.2M4.4 14.6h15.2"/>',
 'manzara':'<path d="M3.4 17.8l5-6.4 3.4 4.2 2.6-3.2 6.2 5.4z"/><circle cx="7.6" cy="7.2" r="2"/><rect x="3.4" y="4.4" width="17.2" height="15.2" rx="2.6"/>',
 'video':'<rect x="3.4" y="5.4" width="17.2" height="13.2" rx="3"/><path d="M10.4 9.6l4.6 2.4-4.6 2.4z"/>',
}

# vucut bolgesi ikonlari — randevu sayfasi
BOLGE_IKON = {
 'Kol':'<path d="M9 3.6h3.4a2 2 0 0 1 2 2v4.2l2.2 3.4a3 3 0 0 1 .4 1.5v4.3a2 2 0 0 1-2 2h-6a2 2 0 0 1-2-2V5.6a2 2 0 0 1 2-2z"/>',
 'Ön Kol':'<path d="M8.4 3.8h4.2v6.4l3.4 4.6a2.6 2.6 0 0 1 .5 1.5v3.9H8.4z"/><path d="M8.4 12.6h4.2"/>',
 'Omuz':'<path d="M4.4 19.4c0-4.6 3.4-8 7.6-8s7.6 3.4 7.6 8"/><circle cx="12" cy="6.6" r="3"/>',
 'Sırt (Üst)':'<rect x="5.4" y="4.4" width="13.2" height="15.2" rx="3"/><path d="M5.4 11h13.2"/><path d="M12 4.4v6.6"/>',
 'Sırt (Alt)':'<rect x="5.4" y="4.4" width="13.2" height="15.2" rx="3"/><path d="M5.4 13h13.2"/><path d="M12 13v6.6"/>',
 'Göğüs':'<path d="M4.6 8.4c0-2 1.6-3.6 3.6-3.6 1.5 0 2.8.9 3.4 2.2.6-1.3 1.9-2.2 3.4-2.2 2 0 3.6 1.6 3.6 3.6 0 4.6-5.2 8.2-7 10.4-1.8-2.2-7-5.8-7-10.4z"/>',
 'Kaburga':'<path d="M12 3.8v16.4"/><path d="M12 7.2c2.6 0 4.6 1 5.8 2.6M12 7.2c-2.6 0-4.6 1-5.8 2.6"/><path d="M12 12c2.6 0 4.6 1 5.8 2.6M12 12c-2.6 0-4.6 1-5.8 2.6"/>',
 'Bacak':'<path d="M9 3.8h5.4v6.4l1.6 5.2a2.4 2.4 0 0 1-.3 2l-1.5 2.2H10l-1.4-2.2a2.4 2.4 0 0 1-.3-2L9 10.2z"/>',
 'Baldır':'<path d="M9.6 3.8h4.8v4.6c0 3.2 1.8 4.6 1.8 7.4 0 2.4-1.8 4.4-4.2 4.4s-4.2-2-4.2-4.4c0-2.8 1.8-4.2 1.8-7.4z"/>',
 'Ayak Bileği':'<path d="M9.4 3.8h4.4v8.6l3.4 3.6v3.6H9.4z"/><path d="M9.4 15.4h8"/>',
 'Bilek':'<rect x="7.6" y="3.8" width="8.8" height="7" rx="2.4"/><path d="M8.4 10.8h7.2l1.4 9H7z"/>',
 'El':'<path d="M8 11.4V5.8a1.5 1.5 0 0 1 3 0v5M11 10.4V4.6a1.5 1.5 0 0 1 3 0v5.8M14 10.8V6.4a1.5 1.5 0 0 1 3 0v7.4c0 3.6-2.2 6.4-5.4 6.4-3 0-4.6-1.8-5.6-4.2L5 12.6a1.5 1.5 0 0 1 2.6-1.4z"/>',
 'Boyun':'<path d="M8.4 3.8v4.4c0 1.6-1.2 2.4-2.6 3.2v8.8h12.4v-8.8c-1.4-.8-2.6-1.6-2.6-3.2V3.8"/>',
 'Ense':'<path d="M6 20.2v-7.4c0-3.8 2.6-6.6 6-6.6s6 2.8 6 6.6v7.4"/><path d="M8.6 11.6h6.8"/>',
}
