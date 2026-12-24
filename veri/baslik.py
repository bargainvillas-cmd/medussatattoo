# -*- coding: utf-8 -*-
"""
Türkçeye uygun Title Case.  (Gökhan ana kuralı, 23.12)

Kurallar
  - Her kelimenin baş harfi büyük.
  - Türkçe harf eşlemesi: i -> İ,  ı -> I  (str.title() bunu yanlış yapar).
  - Bağlaçlar küçük kalır (Medussa tasarım kuralı: "ve" küçük).
  - Zaten BÜYÜK yazılmış kelimeler (MEDUSSA, QR, AB) bozulmaz.
  - @kullanıcı, e-posta, URL, ölçü ve kod parçalarına dokunulmaz.
  - Cümle başındaki bağlaç yine büyük yazılır.
"""
import re

KUCUK = {'ve', 'ile', 'veya', 'ya', 'ki', 'da', 'de', 'mi', 'mı', 'mu', 'mü',
         'ise', 'ama', 'fakat', 'için'}

_BUYUK = {'i': 'İ', 'ı': 'I', 'ş': 'Ş', 'ğ': 'Ğ', 'ü': 'Ü', 'ö': 'Ö', 'ç': 'Ç'}

# %s gibi yer tutucular, @kullanıcı, e-posta, URL, ölçü ve kod parçaları
DOKUNMA = re.compile(r'^(?:@|https?://|mailto:|tel:)|@[\w.]+\.\w'
                     r'|^[\d.,:/%°+\-–—]+$|%[sd]|\|')


def _buyut(h):
    return _BUYUK.get(h, h.upper())


def _kelime(k, ilk):
    if not k:
        return k
    if DOKUNMA.search(k):
        return k
    # zaten tamamı büyükse dokunma (MEDUSSA, QR, AB, 134°C)
    harfler = [c for c in k if c.isalpha()]
    if harfler and all(c == _buyut(c) for c in harfler):
        return k
    sade = re.sub(r'[^\wçğışöüÇĞİŞÖÜ]', '', k).lower()
    if not ilk and sade in KUCUK:
        return k.lower()
    # ilk harfi bul, büyüt
    for i, c in enumerate(k):
        if c.isalpha():
            return k[:i] + _buyut(c) + k[i + 1:]
    return k


def baslik_yap(metin):
    """Bir metni Title Case'e çevirir. Boşluk ve noktalama korunur."""
    if not metin or not metin.strip():
        return metin
    parcalar = re.split(r'(\s+)', metin)
    cikti = []
    yeni_cumle = True
    for p in parcalar:
        if p.isspace():
            cikti.append(p)
            continue
        cikti.append(_kelime(p, yeni_cumle))
        yeni_cumle = bool(re.search(r'[.!?:—–]$', p))
    return ''.join(cikti)


if __name__ == '__main__':
    ornek = [
        'Randevunu takip et, bakım hatırlatmalarını al, artistinle yazış.',
        'Fiyat burada verilmez. Modeli ve ölçüyü stüdyoda netleştirdikten sonra artistiniz söyler.',
        "Alanya'nın merkezinde, 24 yıldır aynı yerde. Üç artist, sekiz dil.",
        'MEDUSSA TATTOO ALANYA',
        '@medussatattooalanya',
        '134°C otoklav',
        'ışık ve iğne',
    ]
    for o in ornek:
        print(' ', o)
        print('->', baslik_yap(o))
        print()
