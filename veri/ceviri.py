# -*- coding: utf-8 -*-
"""
Dil sürümü üretici.

Türkçe sayfalar tek kaynaktır. Her dil, sadece bir sözlük dosyasıdır:
  SOZLUK['en'] = {'Türkçe metin': 'English text', ...}

uret_dil('en') çağrıldığında:
  onizleme/*.html  ->  onizleme/en/*.html
Sözlükte karşılığı olmayan metin Türkçe kalır (bozulmaz, sadece çevrilmemiş görünür).
Rapor, hangi metnin çevrilmediğini satır satır yazar.
"""
import os, re, html

KAYNAK = '/home/claude/medussa/onizleme'
SAYI_BIRIM = {'en':'Pieces','sv':'Verk','no':'Verk','da':'Værker','fi':'kpl','ru':'работ','de':'Arbeiten','pl':'Prac'}
SAYFALAR = ['anasayfa.html', 'portfolyo.html', 'hijyen.html', 'randevu.html', 'hakkimizda.html', 'sss.html', 'bakim.html',
         'piercing.html', 'stiller.html', 'gecici-dovme.html',
         'artistler.html', 'iletisim.html']

# dil kodu -> (HTML lang, görünen ad, yön)
DILLER = {
    'tr': ('tr', 'Türkçe',  'ltr'),
    'en': ('en', 'English', 'ltr'),
    'sv': ('sv', 'Svenska', 'ltr'),
    'no': ('nb', 'Norsk',   'ltr'),
    'da': ('da', 'Dansk',   'ltr'),
    'fi': ('fi', 'Suomi',   'ltr'),
    'ru': ('ru', 'Русский', 'ltr'),
    'de': ('de', 'Deutsch', 'ltr'),
    'pl': ('pl', 'Polski',  'ltr'),
}


def _uzundan_kisaya(d):
    """Uzun metinleri önce değiştir: kısa bir metin uzununun içinde geçebilir."""
    return sorted(d.items(), key=lambda kv: -len(kv[0]))


def uret_dil(kod, sozluk, rapor=True):
    cikti = os.path.join(KAYNAK, kod)
    os.makedirs(cikti, exist_ok=True)
    lang, _ad, _yon = DILLER[kod]
    ciftler = _uzundan_kisaya(sozluk)

    toplam_eksik = []
    for sayfa in SAYFALAR:
        s = open(os.path.join(KAYNAK, sayfa), encoding='utf-8').read()

        # 1) dil etiketi
        s = re.sub(r'<html[^>]*lang="[^"]*"', '<html lang="%s"' % lang, s, count=1)
        if '<html' not in s[:400]:
            pass  # iskelet dışarıdaysa dokunma

        # 2) ortak dosyalar bir üst klasörde
        s = re.sub(r'href="(site\.css(?:\?v=\w+)?)"', r'href="../\1"', s)
        s = re.sub(r'src="((?:site|talep-karti)\.js(?:\?v=\w+)?)"', r'src="../\1"', s)
        s = s.replace('src="foto/',      'src="../foto/')
        s = s.replace('href="foto/',     'href="../foto/')

        # 3) metinler — YALNIZ tam metin düğümü / tam öznitelik değeri değişir.
        #    Düz s.replace() Türkçe eklerin içine giriyordu:
        #    "Randevunu" -> "Bookingnu", "Fiyatı" -> "Pricesı".  (23.12 hatası)
        for tr, ceviri in ciftler:
            # Kaçışlı kesme işareti ("3 cm\\'e kadar") yüzünden metin burada
            # elenip hiç çevrilmiyordu; iki biçimi de dene. (23.12 hatası)
            if tr not in s and tr.replace("'", "\\'") not in s:
                continue
            e = re.escape(tr)
            # Değiştirme hep lambda ile yapılır: çeviri rakamla başlarsa
            # "\1\2" + "24 yıl..." ifadesi \22 grup başvurusu sanılıyordu.
            s = re.sub(r'(>)(\s*)' + e + r'(\s*)(<)',
                       lambda m, c=ceviri: m.group(1) + m.group(2) + c + m.group(3) + m.group(4), s)
            # Tırnak içine giren çeviride kesme işareti kodu bozuyordu:
            # '...' içinde "That's" -> sözdizimi hatası. Kaçırarak yaz.
            s = re.sub(r'(?<=")' + e + r'(?=")',
                       lambda m, c=ceviri: c.replace('"', '\\"'), s)
            s = re.sub(r"(?<=')" + e + r"(?=')",
                       lambda m, c=ceviri: c.replace("'", "\\'"), s)
            # kaynakta kaçırılmış kesme işareti varsa (Instagram\'dan) onu da yakala
            e2 = re.escape(tr.replace("'", "\\'"))
            if e2 != e:
                s = re.sub(r"(?<=')" + e2 + r"(?=')",
                           lambda m, c=ceviri: c.replace("'", "\\'"), s)

        # çok satıra sarılmış paragraflar: boşluk farkını yok sayarak dene
        # 24.12: eşik 40'tı; ", Atılır." / "Artist Ellerini" gibi satır arasına
        # bölünmüş kısa parçalar hiç çevrilmiyordu. (>)...(<) çapası tam metin
        # düğümü şartı koyduğu için kısa metinde de güvenli.
        for tr, ceviri in ciftler:
            if len(tr) < 3 or tr in s or '\n' not in s:
                continue
            kalip = r'(>)(\s*)' + r'\s+'.join(re.escape(p) for p in tr.split()) + r'(\s*)(<)'
            s = re.sub(kalip,
                       lambda m, c=ceviri: m.group(1) + m.group(2) + c + m.group(3) + m.group(4), s)

        # sayı + birim kalıbı
        if kod != 'tr':
            birim = SAYI_BIRIM.get(kod)
            if birim:
                s = re.sub(r'(>\s*\d+)\s+İş(\s*<)',
                           lambda m, bi=birim: m.group(1) + ' ' + bi + m.group(2), s)

        # 3b) son rötuş — kaçırılmış tırnak ya da iç içe bağlam yüzünden
        #     yukarıdaki sınırlı kalıplara takılmayan, körlemesine değiştirilmesi
        #     güvenli olan birkaç metin.
        for tr, ceviri in ciftler:
            if len(tr) < 20:
                continue
            if tr in s:
                s = s.replace(tr, ceviri)
            # kaynakta kaçırılmış kesme işareti: 'Instagram\'dan yükleniyor'
            kacik = tr.replace("'", "\\'")
            if kacik != tr and kacik in s:
                s = s.replace(kacik, ceviri.replace("'", "\\'"))

        # 28.12: Turkcede buyuk harf icin konan lang=en, ceviri baska dile donunce kalmasin
        if kod != 'tr':
            s = re.sub(r'<b lang="en">(?!Piercing<)', '<b>', s)

        if kod == 'en':
            s = re.sub(r'(>\s*)4,7(?=\s*(<|·))', lambda m: m.group(1) + '4.7', s)

        # 4) aktif dil göstergesi
        s = s.replace('<span id="langKod">TR</span>',
                      '<span id="langKod">%s</span>' % kod.upper(), 1)
        s = s.replace('data-kod="tr" aria-current="true"', 'data-kod="tr"', 1)
        s = s.replace('data-kod="%s"' % kod, 'data-kod="%s" aria-current="true"' % kod, 1)


        # 4b) düğmedeki bayrak da o dilin bayrağı olsun
        bayrak = re.search(r'data-kod="%s"[^>]*><span class="bayrak">(<svg.*?</svg>)</span>' % kod, s, re.S)
        if bayrak:
            s = re.sub(r'(<button class="lang"[^>]*>\s*<span class="bayrak">)<svg.*?</svg>',
                       lambda m, b=bayrak.group(1): m.group(1) + b, s, count=1, flags=re.S)

        open(os.path.join(cikti, sayfa), 'w', encoding='utf-8').write(s)

    if rapor:
        print('%s: %d sayfa üretildi -> %s/' % (kod, len(SAYFALAR), cikti))
    return toplam_eksik


def eksikleri_bul(kod, sozluk):
    """Üretilen sayfalarda hâlâ Türkçe kalan metinleri listeler (kaba tarama)."""
    # 24.12: ö, ü, ç İsveççe/Almanca/Fince/Danca metinde de geçiyordu; denetim
    # doğru çeviriyi "çevrilmemiş" sanıyordu (sv 249, de 213 sahte alarm).
    # Dokuz dil içinde yalnız Türkçede bulunan harfler: ı İ ğ Ğ ş Ş.
    tr_harf = re.compile(r'[ığşİĞŞ]')
    bulunan = []
    for sayfa in SAYFALAR:
        yol = os.path.join(KAYNAK, kod, sayfa)
        if not os.path.exists(yol):
            continue
        s = open(yol, encoding='utf-8').read()
        govde = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', s, flags=re.S)
        for m in re.finditer(r'>([^<>{}]{4,})<', govde):
            t = m.group(1).strip()
            if t and tr_harf.search(t):
                bulunan.append((sayfa, t[:70]))
    return bulunan


# ---------------------------------------------------------------------------
# ÇALIŞTIRICI (23.12 eklendi)
# Bu blok yoktu: "python3 ceviri.py" hiçbir şey yapmadan çıkıyordu, bu yüzden
# dil sürümleri sessizce eski kalıyordu. Artık tek komutla hepsi üretilir.
#   python3 ceviri.py          -> yedi dilin hepsi
#   python3 ceviri.py sv de    -> yalnız o diller
# ---------------------------------------------------------------------------
def _sozluk_yukle(kod):
    import importlib.util
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sozluk_%s.py' % kod)
    sp = importlib.util.spec_from_file_location('sozluk_' + kod, yol)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    ad = kod.upper()
    if hasattr(m, ad):
        return getattr(m, ad)
    for v in vars(m).values():
        if isinstance(v, dict) and len(v) > 50:
            return v
    raise SystemExit('%s: sözlük bulunamadı' % kod)


if __name__ == '__main__':
    import sys
    kodlar = [k for k in sys.argv[1:] if k in DILLER and k != 'tr'] \
             or [k for k in DILLER if k != 'tr']
    toplam = 0
    for kod in kodlar:
        soz = _sozluk_yukle(kod)
        uret_dil(kod, soz, rapor=False)
        eksik = eksikleri_bul(kod, soz)
        toplam += len(eksik)
        print('%-3s %d sayfa  sözlük %d kayıt  çevrilmemiş %d'
              % (kod, len(SAYFALAR), len(soz), len(eksik)))
        for sayfa, metin in eksik[:6]:
            print('      %-16s %s' % (sayfa, metin))
    print('\nTOPLAM çevrilmemiş:', toplam)
