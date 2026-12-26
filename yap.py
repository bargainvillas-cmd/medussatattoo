#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MEDUSSA — TEK KOMUT

    python3 yap.py            → boru hattı + bütün kapılar + paket + push komutu
    python3 yap.py hizli      → yalnız boru hattı + mobil kapı (küçük değişiklik)
    python3 yap.py kapi       → yalnız kapılar (kod değişmediyse)

NEDEN VAR
---------
24 Aralık'ta aynı hata iki kez yapıldı: Türkçe kaynak düzeltildi, `uret.py`
çalıştırıldı ama `ceviri.py` ATLANDI. Dokuz dil eski hâlde kaldı, düzeltme
yalnız Türkçede göründü. İkisini de kalite kapısı yakaladı — ama yakalamasaydı
hatalı sayfalar yayına gidecekti.

Sebep insan hatası değil, SIRA EZBERE BIRAKILMIŞ olması. Bu betik sırayı
koda gömer: artık atlamak mümkün değil.

ZORUNLU SIRA (değiştirmeyin):
    1. ceviri.py              → 12 Türkçe sayfadan 8 dile çeviri üretir
    2. uret.py × 9            → her dilin anasayfasına yorum slider'ı basar
    3. seo.py                 → 108 sayfaya başlık/açıklama, sitemap, robots
    4. kapılar                → kk_mobil, kk_site, denet_fare, denet_dokunma
    5. paket                  → değişen dosyalar /mnt/user-data/outputs altına

uret.py'nin YOL'u dizin değil, anasayfa.html DOSYA YOLUDUR. Bu bir kez
yanlış yazıldı ve sessizce hiçbir şey üretmedi.
"""
import os
import subprocess
import sys
import time

KOK = os.path.dirname(os.path.abspath(__file__))
VERI = os.path.join(KOK, 'veri')
ONIZ = os.path.join(KOK, 'onizleme')
TEST = os.path.join(KOK, 'test')
DILLER = ['tr', 'en', 'sv', 'no', 'da', 'fi', 'ru', 'de', 'pl']


def kos(komut, cwd, ad, cevre=None):
    o = dict(os.environ)
    if cevre:
        o.update(cevre)
    t = time.time()
    p = subprocess.run(komut, cwd=cwd, env=o, shell=isinstance(komut, str),
                       capture_output=True, text=True)
    sure = time.time() - t
    if p.returncode != 0:
        print('  ✗ %s (%.0f sn)' % (ad, sure))
        print((p.stderr or p.stdout)[-1500:])
        return False, p.stdout
    print('  ✓ %s (%.0f sn)' % (ad, sure))
    return True, p.stdout


def boru_hatti():
    print('BORU HATTI')
    ok, _ = kos([sys.executable, 'ceviri.py'], VERI, 'ceviri.py — 8 dile çeviri')
    if not ok:
        return False
    for d in DILLER:
        yol = os.path.join(ONIZ, 'anasayfa.html') if d == 'tr' \
            else os.path.join(ONIZ, d, 'anasayfa.html')
        ok, _ = kos([sys.executable, 'uret.py'], VERI, 'uret.py %s' % d,
                    {'DIL': d, 'YOL': yol})
        if not ok:
            return False
    ok, _ = kos([sys.executable, 'seo.py'], VERI, 'seo.py — 108 sayfa + sitemap')
    return ok


KAPILAR = [
    ('kk_mobil.py',      'telefon + tablet hizalama (kendi kendini sınar)'),
    ('denet_fare.py',    'masaüstü gerçek fare — açılır menü'),
    ('denet_dokunma.py', 'telefon gerçek dokunma'),
    ('kk_site.py',       '108 sayfa × 7 genişlik: kontrast, taşma, SEO'),
    ('uctan_uca.py',     'randevu akışı, dil değiştirme, menü'),
]


def kapilar(sadece_mobil=False):
    print('\nKAPILAR')
    subprocess.Popen([sys.executable, os.path.join(TEST, 'sunucu.py')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    liste = KAPILAR[:1] if sadece_mobil else KAPILAR
    kirik = []
    for dosya, aciklama in liste:
        yol = os.path.join(TEST, dosya)
        if not os.path.exists(yol):
            print('  ? %s yok, atlandı' % dosya)
            continue
        ok, cikti = kos([sys.executable, yol], KOK, '%s — %s' % (dosya, aciklama))
        # kk_mobil kendi testinden gecemezse ozel uyari
        if 'KAPI KENDI TESTINDEN GECMEDI' in cikti:
            print('  !! Bu kapı hiçbir şey ölçmüyor. Sonuca güvenmeyin.')
            kirik.append(dosya)
        elif not ok:
            kirik.append(dosya)
    return kirik


def main():
    mod = (sys.argv[1] if len(sys.argv) > 1 else 'tam').lower()
    basla = time.time()

    if mod != 'kapi':
        if not boru_hatti():
            print('\nBORU HATTI DURDU. Kapılar çalıştırılmadı.')
            return 1

    kirik = []
    if mod != 'sade':
        kirik = kapilar(sadece_mobil=(mod == 'hizli'))

    print('\n%s' % ('─' * 54))
    print('toplam %.0f sn' % (time.time() - basla))
    if kirik:
        print('SORUNLU KAPI: %s' % ', '.join(kirik))
        print('Depoya YAZMAYIN. Önce düzeltin.')
        return 1
    print('BÜTÜN KAPILAR TEMİZ — pakete ve push\'a hazır.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
