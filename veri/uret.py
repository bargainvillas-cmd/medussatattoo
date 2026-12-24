# -*- coding: utf-8 -*-
"""Yorum slider'ini uretir ve anasayfa.html'e yerlestirir."""
import re, sys, json, html
sys.path.insert(0, '/home/claude/medussa/veri')
from yorumlar import Y, DILLER, TOPLAM_YORUM, ORTALAMA
from yorum_dil import CEV, denetim as _dil_denetim

import os
DIL = os.environ.get('DIL', 'tr')
YOL = os.environ.get('YOL', '/home/claude/medussa/onizleme/anasayfa.html')

AY = {
 'da': ['januar','februar','marts','april','maj','juni','juli','august','september','oktober','november','december'],
 'ru': ['января','февраля','марта','апреля','мая','июня','июля','августа','сентября','октября','ноября','декабря'],
 'de': ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'],
 'sv': ['januari','februari','mars','april','maj','juni','juli','augusti','september','oktober','november','december'],
 'no': ['januar','februar','mars','april','mai','juni','juli','august','september','oktober','november','desember'],
 'fi': ['tammikuu','helmikuu','maaliskuu','huhtikuu','toukokuu','kesäkuu','heinäkuu','elokuu','syyskuu','lokakuu','marraskuu','joulukuu'],
 'tr': ['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],
 'en': ['January','February','March','April','May','June','July','August','September','October','November','December'],
 'pl': ['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia'],
}
def tarih_cevir(t):
    """'Kasım 2026' -> 'November 2026'; yalniz yil ise dokunma."""
    if DIL == 'tr': return t
    for i, a in enumerate(AY['tr']):
        if t.startswith(a):
            return t.replace(a, AY.get(DIL, AY['en'])[i], 1)
    return t

# Çevirisi olmayan dilde: o dilde yazılmış yorum ASLIYLA, diğerleri İngilizce.
# Böylece Danimarkalı müşteri Danca yorumları müşterinin kendi kaleminden okur.
DIL_AD = {
 'da':{'tr':'tyrkisk','en':'engelsk','de':'tysk','nl':'hollandsk','ru':'russisk','da':'dansk',
       'no':'norsk','sv':'svensk','pl':'polsk','cs':'tjekkisk','uk':'ukrainsk'},
 'ru':{'tr':'турецкого','en':'английского','de':'немецкого','nl':'нидерландского','ru':'русского',
       'da':'датского','no':'норвежского','sv':'шведского','pl':'польского','cs':'чешского','uk':'украинского'},
 'de':{'tr':'Türkischen','en':'Englischen','de':'Deutschen','nl':'Niederländischen','ru':'Russischen',
       'da':'Dänischen','no':'Norwegischen','sv':'Schwedischen','pl':'Polnischen','cs':'Tschechischen','uk':'Ukrainischen'},
 'sv':{'tr':'turkiska','en':'engelska','de':'tyska','nl':'nederländska','ru':'ryska','da':'danska',
       'no':'norska','sv':'svenska','pl':'polska','cs':'tjeckiska','uk':'ukrainska'},
 'no':{'tr':'tyrkisk','en':'engelsk','de':'tysk','nl':'nederlandsk','ru':'russisk','da':'dansk',
       'no':'norsk','sv':'svensk','pl':'polsk','cs':'tsjekkisk','uk':'ukrainsk'},
 'pl':{'tr':'tureckiego','en':'angielskiego','de':'niemieckiego','nl':'niderlandzkiego','ru':'rosyjskiego',
       'da':'duńskiego','no':'norweskiego','sv':'szwedzkiego','pl':'polskiego','cs':'czeskiego','uk':'ukraińskiego'},
 'fi':{'tr':'turkista','en':'englannista','de':'saksasta','nl':'hollannista','ru':'venäjästä',
       'da':'tanskasta','no':'norjasta','sv':'ruotsista','pl':'puolasta','cs':'tšekistä','uk':'ukrainasta'},
}

DEVAM = {'tr':'Devamını oku','en':'Read more','da':'Læs mere','ru':'Читать далее',
         'de':'Mehr lesen','sv':'Läs mer','no':'Les mer','fi':'Lue lisää','pl':'Czytaj dalej'}

def yorum_metni(y):
    """Yorumun SAYFANIN DİLİNDEKİ metni.

    24.12 — önceden kayıtlarda yalnız o/tr/en vardı; sv, no, da, fi, ru, de, pl
    sayfalarında bu işlev son satıra düşüyor ve 78 yorumun neredeyse hepsi
    o dillerde İngilizce görünüyordu. yorum_dil.CEV eksik 7 dili tamamlar.
    Sıra önemli: yorum o dilde yazıldıysa müşterinin KENDİ cümlesi gösterilir,
    çeviri değil.
    """
    if y['dil'] == DIL and y['o'].strip():
        return y['o']                                   # müşterinin kendi kaleminden
    if DIL in y and y[DIL].strip():
        return y[DIL]                                   # tr, en
    c = CEV.get((y['ad'], y['sira']), {}).get(DIL, '')
    if c.strip():
        return c                                        # sv, no, da, fi, ru, de, pl
    return y['en']                                      # olmazsa İngilizce

SOZ = {
 'tr': dict(baslik="Müşterilerimiz Ne Diyor?",
            alt="Google'daki %d yorumun tamamı burada — düzenlenmeden, filtrelenmeden." % TOPLAM_YORUM,
            yorum="Google Yorumu", gor="Google'da Gör", onceki="Önceki yorum", sonraki="Sonraki yorum",
            cevrildi="%s çevrildi", orjAc="Orijinali göster", orjKapa="Orijinali gizle",
            puanlama="Puan",
            yildiz='%d / 5 Yıldız'),
 'en': dict(baslik="What Our Clients Say",
            alt="All %d Google reviews are here — unedited and unfiltered." % TOPLAM_YORUM,
            yorum="Google Reviews", gor="View on Google", onceki="Previous review", sonraki="Next review",
            cevrildi="Translated from %s", orjAc="Show original", orjKapa="Hide original",
            puanlama="Rating",
            yildiz='%d Out of 5 Stars'),
 'da': dict(baslik="Hvad Vores Kunder Siger",
            alt="Alle %d Google-anmeldelser står her — uredigerede og ufiltrerede." % TOPLAM_YORUM,
            yorum="Google-anmeldelser", gor="Se på Google", onceki="Forrige anmeldelse",
            sonraki="Næste anmeldelse", cevrildi="Oversat fra %s", orjAc="Vis original",
            orjKapa="Skjul original", puanlama="Vurdering",
            yildiz='%d ud af 5 Stjerner'),
 'ru': dict(baslik="Что Говорят Наши Клиенты",
            alt="Здесь все %d отзывов из Google — без правок и без фильтров." % TOPLAM_YORUM,
            yorum="отзывов в Google", gor="Смотреть в Google", onceki="Предыдущий отзыв",
            sonraki="Следующий отзыв", cevrildi="Перевод с %s", orjAc="Показать оригинал",
            orjKapa="Скрыть оригинал", puanlama="Оценка",
            yildiz='%d из 5 звёзд'),
 'de': dict(baslik="Was Unsere Kunden Sagen",
            alt="Alle %d Google-Bewertungen stehen hier — unbearbeitet und ungefiltert." % TOPLAM_YORUM,
            yorum="Google-Bewertungen", gor="Bei Google ansehen", onceki="Vorherige Bewertung",
            sonraki="Nächste Bewertung", cevrildi="Übersetzt aus dem %s", orjAc="Original anzeigen",
            orjKapa="Original ausblenden", puanlama="Bewertung",
            yildiz='%d von 5 Sternen'),
 'sv': dict(baslik="Vad Våra Kunder Säger",
            alt="Alla %d Google-omdömen finns här — oredigerade och ofiltrerade." % TOPLAM_YORUM,
            yorum="Google-omdömen", gor="Se på Google", onceki="Föregående omdöme",
            sonraki="Nästa omdöme", cevrildi="Översatt från %s", orjAc="Visa original",
            orjKapa="Dölj original", puanlama="Betyg",
            yildiz='%d av 5 Stjärnor'),
 'no': dict(baslik="Hva Kundene Våre Sier",
            alt="Alle %d Google-anmeldelsene står her — uredigert og ufiltrert." % TOPLAM_YORUM,
            yorum="Google-anmeldelser", gor="Se på Google", onceki="Forrige anmeldelse",
            sonraki="Neste anmeldelse", cevrildi="Oversatt fra %s", orjAc="Vis original",
            orjKapa="Skjul original", puanlama="Vurdering",
            yildiz='%d av 5 Stjerner'),
 'pl': dict(baslik="Co Mówią Nasi Klienci?",
            alt="Wszystkie %d Opinii z Google — bez Edycji i bez Filtrowania." % TOPLAM_YORUM,
            yorum="Opinii Google", gor="Zobacz w Google", onceki="Poprzednia Opinia",
            sonraki="Następna Opinia", cevrildi="Przetłumaczone z %s", orjAc="Pokaż Oryginał",
            orjKapa="Ukryj Oryginał", puanlama="Ocena",
            yildiz='%d na 5 Gwiazdek'),
 'fi': dict(baslik="Mitä Asiakkaamme Sanovat",
            alt="Kaikki %d Google-arvostelua ovat tässä — muokkaamattomina ja suodattamattomina." % TOPLAM_YORUM,
            yorum="Google-arvostelua", gor="Katso Googlessa", onceki="Edellinen arvostelu",
            sonraki="Seuraava arvostelu", cevrildi="Käännetty kielestä %s", orjAc="Näytä alkuperäinen",
            orjKapa="Piilota alkuperäinen", puanlama="Arvosana",
            yildiz='%d / 5 Tähteä'),
}[DIL]

# Stüdyonun Google yorum listesi. kart() bunu kullandığı için ONDAN ÖNCE
# tanımlı olmak zorunda. Google yorum başına kalıcı adres vermiyor; bu
# bağlantı 119 yorumun tamamını açar.
GOOGLE = ("https://www.google.com/search?q=medussa+tattoo+alanya&amp;uds="
          "AE2AFgZ2jEs7pfCtrwfpxOWhzAe2PX1j6m5AEJvj8EDYIo32elT_xksmYHzI8-2Oo7MGuRILHG1hyCD5Z9VMcpn-wD3HBgRsFQUM80Ev27SC8IqdNS5UON166JDb7MoGsy_-8NVQTuJv")


def yildiz(p):
    """5 SVG yildiz — p tanesi dolu."""
    # 24.12: etiket sabit Türkçeydi; ceviri.py bu dosyadan ÖNCE çalıştığı için
    # hiçbir dilde çevrilmiyordu. Artık o dilin SOZ kalıbından gelir.
    s = ['<span class="yz" aria-label="%s" role="img">'
         % (SOZ.get('yildiz', '%d / 5') % p)]
    for i in range(1, 6):
        d = 'dolu' if i <= p else 'bos'
        s.append('<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">'
                 '<path d="M12 2.6l2.95 5.98 6.6.96-4.78 4.66 1.13 6.57L12 17.67l-5.9 3.1 1.13-6.57L2.45 9.54l6.6-.96z"/>'
                 '</svg>' % d)
    s.append('</span>')
    return ''.join(s)

def kart(y, i):
    k = html.escape
    metin = yorum_metni(y)
    cev = y['dil'] != DIL and y['o'].strip() != metin.strip()
    uzun = len(yorum_metni(y)) > 170
    p = ['<article class="yk%s" data-i="%d">' % (' uzun' if uzun else '', i)]
    p.append(yildiz(y['puan']))
    p.append('<blockquote class="yk-m"><p>%s</p></blockquote>' % k(metin))
    if uzun:
        p.append('<button type="button" class="yk-dev" aria-expanded="false">%s</button>'
                 % DEVAM.get(DIL, 'Read more'))
    if cev:
        # 24.12: kartta iki şey yazıyordu — "İngilizceden çevrildi" etiketi ve
        # ayrıca "Orijinali göster" düğmesi. Tek link yeter: yorum zaten
        # sayfanın dilinde, altında tek bir "Orijinalini Gör" bağlantısı durur.
        # Hangi dilden çevrildiği bilgisi linkin aria-label'ında kalır:
        # ekranda yer kaplamaz ama ekran okuyucu ve arama motoru görür.
        # 24.12: bu bir <button> idi, orijinal metni sayfa içinde açıp kapatıyordu.
        # Gökhan'ın istediği: Google'daki gerçek yoruma gitsin. Artık bağlantı.
        # Google yorum başına kalıcı adres vermiyor; bağlantı stüdyonun yorum
        # listesini açar. Hangi dilden çevrildiği aria-label'da kalır.
        dilad = DILLER[y['dil']][2] if DIL == 'tr' else DIL_AD.get(DIL, {}).get(y['dil'], DILLER[y['dil']][1])
        p.append('<div class="yk-cev">'
                 '<a class="yk-ac" href="%s" target="_blank" rel="noopener" aria-label="%s">'
                 '<svg viewBox="0 0 24 24" aria-hidden="true">'
                 '<path d="M14 4h6v6M20 4l-8.5 8.5"/>'
                 '<path d="M18 13.5V19a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19V7.5A1.5 1.5 0 0 1 5 6h5.5"/>'
                 '</svg>%s</a>'
                 '</div>' % (GOOGLE, k('%s — %s' % (SOZ['cevrildi'] % dilad, SOZ['orjAc'])),
                             k(SOZ['orjAc'])))
    p.append('<footer class="yk-kim"><b>%s</b><span>%s</span></footer>'
             % (k(y['ad']), k(tarih_cevir(y['tarih']))))
    p.append('</article>')
    return ''.join(p)

sirali = sorted(Y, key=lambda y: -y['sira'])
kartlar = '\n        '.join(kart(y, i) for i, y in enumerate(sirali))

BOLUM = '''
<!-- MÜŞTERİ YORUMLARI -->
<section class="sec yorumlar" id="yorumlar">
  <div class="wrap">
    <div class="sec-head">
      <h2>{baslik}</h2>
      <p>{alt}</p>
    </div>

    <div class="yrm">

      <aside class="yrm-ozet">
        <span class="yo-puan">{ortalama}</span>
        {yildizlar}
        <span class="yo-adet">{toplam} {yorumkel}</span>
        <a class="btn white yo-btn" href="{google}" target="_blank" rel="noopener">
          <span class="ic"><svg viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-8.5 8.5"/><path d="M18 13.5V19a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19V7.5A1.5 1.5 0 0 1 5 6h5.5"/></svg></span>
          {gor}
        </a>
      </aside>

      <div class="yrm-sag">
        <div class="yrm-ray" id="yrmRay" tabindex="0" role="region" aria-label="{baslik}">
        {kartlar}
        </div>
        <div class="yrm-alt">
          <button type="button" class="yrm-ok" id="yrmGeri" aria-label="{onceki}">
            <svg viewBox="0 0 24 24"><path d="M14.5 5.5L8 12l6.5 6.5"/></svg>
          </button>
          <span class="yrm-say" id="yrmSay" aria-live="polite">1 / {metinli}</span>
          <button type="button" class="yrm-ok" id="yrmIleri" aria-label="{sonraki}">
            <svg viewBox="0 0 24 24"><path d="M9.5 5.5L16 12l-6.5 6.5"/></svg>
          </button>
        </div>
      </div>

    </div>
  </div>
</section>
'''.format(baslik=SOZ['baslik'], alt=SOZ['alt'], ortalama=ORTALAMA,
           yildizlar=yildiz(5), toplam=TOPLAM_YORUM, yorumkel=SOZ['yorum'],
           google=GOOGLE, gor=SOZ['gor'], kartlar=kartlar,
           onceki=SOZ['onceki'], sonraki=SOZ['sonraki'], metinli=len(sirali))

s = open(YOL, encoding='utf-8').read()
# eskisi varsa degistir, yoksa GÜVEN bolumunun onune koy
if 'id="yorumlar"' in s:
    s = re.sub(r'\n<!-- MÜŞTERİ YORUMLARI -->.*?</section>\n', BOLUM, s, flags=re.S)
else:
    anahtar = '<!-- GÜVEN -->'
    assert anahtar in s, 'GÜVEN bölümü bulunamadı'
    s = s.replace(anahtar, BOLUM.strip() + '\n\n' + anahtar, 1)
open(YOL, 'w', encoding='utf-8').write(s)

print('yorum bolumu yerlestirildi:', len(sirali), 'kart')
print('dil dagilimi:', json.dumps({DILLER[d][0]: sum(1 for y in sirali if y['dil']==d)
                                   for d in sorted({y['dil'] for y in sirali})},
                                  ensure_ascii=False))
print('puan dagilimi:', json.dumps({str(p): sum(1 for y in sirali if y['puan']==p)
                                    for p in sorted({y['puan'] for y in sirali}, reverse=True)}))
