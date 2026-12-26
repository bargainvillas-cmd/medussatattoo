# -*- coding: utf-8 -*-
"""Google yorum daveti karti: /yorum (dil otomatik) + /yorum/<dil> (sabit dil).

python3 veri/yorum_uret.py                 -> onizleme (link bossa dugme pasif)
python3 veri/yorum_uret.py --cikti <klasor>

YORUM_LINKI: Isletme Profili > "Yorum iste" linki. UYDURULMAZ.
Link bosken depoya (site kokune) yazmayi reddeder.
"""
import argparse, html, json, os, sys

YORUM_LINKI = "https://search.google.com/local/writereview?placeid=ChIJxUszy3CY3BQRp5Zh-h6ioTs"
ALAN = "https://medussatattoo.com"
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = "https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&display=swap"

# baslik, metin, dugme, kopyala, kopyalandi, dil etiketi, yildiz aciklamasi
D = {
 "tr": ("Türkçe", "tr_TR", "Bizi Tercih Ettiğiniz İçin Teşekkürler", "Deneyiminizi Google'da Paylaşırsanız Çok Mutlu Oluruz.", "Google'da Yorum Yaz", "Linki Kopyala", "Link Kopyalandı", "Dil", "5 Yıldız"),
 "sv": ("Svenska", "sv_SE", "Tack för Ditt Besök", "Vi Blir Jätteglada om Du Delar Din Upplevelse på Google.", "Skriv en Recension på Google", "Kopiera Länken", "Länken Är Kopierad", "Språk", "5 Stjärnor"),
 "no": ("Norsk", "nb_NO", "Takk for Besøket", "Vi Blir Veldig Glade om Du Deler Opplevelsen Din på Google.", "Skriv en Anmeldelse på Google", "Kopier Lenken", "Lenken Er Kopiert", "Språk", "5 Stjerner"),
 "da": ("Dansk", "da_DK", "Tak for Dit Besøg", "Vi Bliver Rigtig Glade, Hvis Du Deler Din Oplevelse på Google.", "Skriv en Anmeldelse på Google", "Kopiér Linket", "Linket Er Kopieret", "Sprog", "5 Stjerner"),
 "fi": ("Suomi", "fi_FI", "Kiitos Käynnistäsi", "Ilahdumme Kovasti, Jos Jaat Kokemuksesi Googlessa.", "Kirjoita Arvostelu Googleen", "Kopioi Linkki", "Linkki Kopioitu", "Kieli", "5 Tähteä"),
 "ru": ("Русский", "ru_RU", "Спасибо, Что Заглянули к Нам", "Будем Очень Рады, Если Вы Поделитесь Впечатлениями в Google.", "Написать Отзыв в Google", "Скопировать Ссылку", "Ссылка Скопирована", "Язык", "5 Звёзд"),
 "en": ("English", "en_GB", "Thank You for Visiting Us", "We Would Be Very Happy If You Shared Your Experience on Google.", "Write a Google Review", "Copy Link", "Link Copied", "Language", "5 Stars"),
 "de": ("Deutsch", "de_DE", "Danke für Ihren Besuch", "Wir Freuen Uns Sehr, Wenn Sie Ihre Erfahrung bei Google Teilen.", "Google-Bewertung Schreiben", "Link Kopieren", "Link Kopiert", "Sprache", "5 Sterne"),
 "pl": ("Polski", "pl_PL", "Dziękujemy za Wizytę", "Będzie Nam Bardzo Miło, Jeśli Podzielisz Się Wrażeniami w Google.", "Napisz Opinię w Google", "Kopiuj Link", "Link Skopiowany", "Język", "5 Gwiazdek"),
}
AD = ("ad", "locale", "baslik", "metin", "dugme", "kopyala", "kopyalandi", "dil", "yildiz")

CSS = """
:root{--violet:#5313AE;--ink:#1F1B2E;--line:#E3DCF0;--line-strong:#D3C8E8;--bg-soft:#FAF8FD;--surface:#FFFFFF;--gold:#F2A20C;
--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--r:12px;--tap:48px;
--shadow:0 1px 1px rgba(31,27,46,.04),0 1px 3px rgba(31,27,46,.07);--shadow-hover:0 1px 2px rgba(31,27,46,.05),0 4px 10px rgba(31,27,46,.10);
--shadow-press:0 1px 1px rgba(31,27,46,.06);--shadow-up:0 2px 4px rgba(31,27,46,.05),0 8px 20px rgba(31,27,46,.12);}
*{box-sizing:border-box;margin:0;padding:0;}
html{-webkit-text-size-adjust:100%;}
body{font-family:Montserrat,system-ui,-apple-system,sans-serif;font-weight:500;font-size:15px;line-height:1.55;color:var(--ink);background:var(--bg-soft);
min-height:100vh;min-height:100dvh;display:flex;align-items:center;justify-content:center;
padding:var(--s5) var(--s4);padding-bottom:calc(var(--s5) + env(safe-area-inset-bottom));
-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;overflow-wrap:break-word;}
.kart{width:100%;max-width:440px;background:var(--surface);border:1px solid var(--line-strong);border-radius:var(--r);box-shadow:var(--shadow-up);padding:var(--s6) var(--s5);text-align:center;}
.logo{display:block;width:112px;height:112px;margin:0 auto var(--s5);}
h1{font-size:23px;line-height:1.3;font-weight:700;letter-spacing:-.01em;text-wrap:balance;}
.metin{margin:var(--s3) auto 0;max-width:34ch;text-wrap:balance;}
.yildiz{display:flex;justify-content:center;gap:var(--s2);margin:var(--s5) 0;}
.yildiz svg{display:block;width:32px;height:32px;fill:var(--gold);}
.dugme{display:flex;align-items:center;justify-content:center;width:100%;min-height:var(--tap);padding:var(--s3) var(--s4);border-radius:10px;border:1px solid var(--line-strong);
background:var(--surface);color:var(--violet);font-family:inherit;font-size:15px;font-weight:700;line-height:20px;text-decoration:none;cursor:pointer;box-shadow:var(--shadow);transition:box-shadow .15s,transform .15s;}
.dugme svg{display:block;flex:0 0 auto;width:18px;height:18px;margin-right:var(--s2);fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;}
.dugme:hover{box-shadow:var(--shadow-hover);transform:translateY(-1px);}
.dugme:active{box-shadow:var(--shadow-press);transform:none;}
.dugme:focus-visible,select:focus-visible{outline:2px solid var(--violet);outline-offset:2px;}
.ana{min-height:56px;color:#fff;border-color:#431099;background:linear-gradient(180deg,#6A2BC8 0%,#5313AE 55%,#431099 100%);box-shadow:var(--shadow),inset 0 1px 0 rgba(255,255,255,.22);}
.ana:hover{filter:brightness(.96);}
.paylas{margin-top:var(--s5);padding-top:var(--s5);border-top:1px solid var(--line);}
.adres{display:flex;align-items:center;justify-content:center;min-height:var(--tap);padding:var(--s2) var(--s3);margin-bottom:var(--s3);border:1px solid var(--line);border-radius:10px;font-size:14px;font-weight:600;user-select:all;-webkit-user-select:all;overflow-wrap:anywhere;}
.dil{margin-top:var(--s4);}
select{width:100%;min-height:var(--tap);padding:0 var(--s7);-webkit-appearance:none;appearance:none;background:var(--surface) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231F1B2E' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E") no-repeat right 16px center/16px;border:1px solid var(--line);border-radius:10px;color:var(--ink);font-family:inherit;font-size:16px;font-weight:600;text-align:center;text-align-last:center;cursor:pointer;}
.gizli{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;}
@media (max-width:359px){.kart{padding:var(--s5) var(--s4);}}
@media (prefers-reduced-motion:reduce){.dugme{transition:none;}.dugme:hover{transform:none;}}
"""

YILDIZ = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.4l-5.8 3.1 1.1-6.5L2.6 9.4l6.5-.9z"/></svg>'
I_YAZ = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>'
I_KOPYA = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1"/></svg>'


def sayfa(dil, otomatik):
    t = dict(zip(AD, D[dil])); e = html.escape
    geri = "../" if otomatik else "../../"          # site kokune
    yorum = "" if otomatik else "../"               # /yorum klasorune
    kisa = ALAN + "/yorum" + ("" if otomatik else "/" + dil)
    baslik_og = "Medussa Tattoo Alanya · " + t["baslik"]
    secenek = "".join('<option value="%s"%s>%s</option>' % (k, " selected" if k == dil else "", v[0]) for k, v in D.items())
    if YORUM_LINKI:
        hedef = ' href="%s" target="_blank" rel="noopener"' % e(YORUM_LINKI)
    else:
        hedef = ' href="#" aria-disabled="true" data-link-bekliyor onclick="return false"'
    sozluk = json.dumps({k: dict(zip(AD, v)) for k, v in D.items()}, ensure_ascii=False) if otomatik else "null"
    return f"""<!DOCTYPE html>
<html lang="{'nb' if dil == 'no' else dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(baslik_og)}</title>
<meta name="description" content="{e(t['metin'])}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#5313AE">
<link rel="canonical" href="{kisa}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Medussa Tattoo Alanya">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:title" content="{e(baslik_og)}">
<meta property="og:description" content="{e(t['metin'])}">
<meta property="og:url" content="{kisa}">
<meta property="og:image" content="{ALAN}/foto/og-medussa-yorum.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Medussa Tattoo Alanya">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{geri}foto/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{geri}foto/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONT}" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<main class="kart">
<img class="logo" src="{geri}foto/medussa-tattoo-logo.png" alt="Medussa Tattoo" width="112" height="112">
<h1 data-t="baslik">{e(t['baslik'])}</h1>
<p class="metin" data-t="metin">{e(t['metin'])}</p>
<div class="yildiz" role="img" aria-label="{e(t['yildiz'])}">{YILDIZ * 5}</div>
<a class="dugme ana" id="yorum"{hedef}>{I_YAZ}<span data-t="dugme">{e(t['dugme'])}</span></a>
<div class="paylas">
<p class="adres" id="adres">{kisa.replace('https://', '')}</p>
<button type="button" class="dugme" id="kopyala" data-url="{kisa}">{I_KOPYA}<span data-t="kopyala">{e(t['kopyala'])}</span></button>
<div class="dil"><label class="gizli" for="dil" data-t="dil">{e(t['dil'])}</label><select id="dil">{secenek}</select></div>
</div>
<p class="gizli" role="status" id="durum"></p>
</main>
<script>
(function(){{
var S={sozluk}, su="{dil}", kok="{yorum}";
var $=function(q){{return document.querySelector(q)}};
if(S){{
  var l=(navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||"en"]);
  for(var i=0;i<l.length;i++){{
    var k=l[i].slice(0,2).toLowerCase(); if(k==="nb"||k==="nn")k="no";
    if(S[k]){{su=k;break;}}
  }}
  var t=S[su];
  document.documentElement.lang=su==="no"?"nb":su;
  document.title="Medussa Tattoo Alanya · "+t.baslik;
  document.querySelectorAll("[data-t]").forEach(function(x){{x.textContent=t[x.getAttribute("data-t")]}});
  $(".yildiz").setAttribute("aria-label",t.yildiz);
  $("#dil").value=su;
}}
var metin={json.dumps({k: [v[5], v[6]] for k, v in D.items()}, ensure_ascii=False)};
$("#dil").addEventListener("change",function(){{
  location.href=kok+this.value+"/"+(location.protocol==="file:"?"index.html":"");
}});
var b=$("#kopyala"), yazi=b.querySelector("span"), zaman;
function oldu(){{
  yazi.textContent=metin[su][1]; $("#durum").textContent=metin[su][1];
  clearTimeout(zaman); zaman=setTimeout(function(){{yazi.textContent=metin[su][0];$("#durum").textContent=""}},2200);
}}
function yedek(){{
  var a=document.createElement("textarea"); a.value=b.dataset.url; a.setAttribute("readonly","");
  a.style.cssText="position:fixed;top:0;left:0;opacity:0"; document.body.appendChild(a); a.select();
  var tamam=false; try{{tamam=document.execCommand("copy")}}catch(e){{}} a.remove();
  if(tamam)oldu(); else{{var r=document.createRange();r.selectNodeContents($("#adres"));var s=getSelection();s.removeAllRanges();s.addRange(r);}}
}}
b.addEventListener("click",function(){{
  if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(b.dataset.url).then(oldu,yedek); else yedek();
}});
}})();
</script>
</body>
</html>
"""


def yaz(kok):
    for dil, otomatik, yol in [("en", True, "yorum")] + [(k, False, "yorum/" + k) for k in D]:
        os.makedirs(os.path.join(kok, yol), exist_ok=True)
        with open(os.path.join(kok, yol, "index.html"), "w", encoding="utf-8") as f:
            f.write(sayfa(dil, otomatik))


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--cikti", default=KOK); a = p.parse_args()
    if not YORUM_LINKI and os.path.abspath(a.cikti) == KOK:
        sys.exit("DUR: YORUM_LINKI bos. Depoya yazilmadi; onizleme icin --cikti kullanin.")
    yaz(a.cikti)
    print("10 sayfa:", a.cikti, "| link:", YORUM_LINKI or "BEKLIYOR")
