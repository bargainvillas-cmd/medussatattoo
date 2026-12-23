# Medussa Tattoo — medussatattoo.com

Alanya'daki Medussa Tattoo stüdyosunun web sitesi ve yönetim paneli.
Bu depo **staging** (test) sürümünü barındırıyor — gerçek veri yok, örnek kayıtlar var.

## İçindekiler

| Yol | Ne |
|---|---|
| `index.html` | Önizleme girişi — üç ekranı açar |
| `anasayfa.html` | Müşteriye görünen web sitesi ana sayfası |
| `panel/bolumler.html` | Yönetim paneli girişi |
| `panel/bugun.html` | Günün randevu akışı |
| `panel/hizli-kayit.html` | Walk-in müşteri kaydı |
| `panel/randevular.html` | Artist sütunlu gün takvimi |
| `panel/musteriler.html` | Müşteri arama ve kartı |
| `form.html` | İşletme bilgi formu |

Kalan yedi panel bölümü (Lead, Ödemeler, Artistler, Muvafakat, Aftercare,
Yorumlar, Raporlar) iskelet olarak duruyor — menüde hiçbir bağlantı kırık değil.

## Teknik

- Tek sayfa başına bir HTML dosyası, ortak `panel/panel.css` ve `panel/panel.js`
- Dış bağımlılık yalnız Google Fonts (Montserrat)
- Tasarım sistemi kilitli: mor palet, Chrome ışık efekti, piksel ölçüm kapısı
- 8 dil: TR · SV · NO · DA · FI · RU · EN · DE

Sonraki aşamada Laravel / PHP + MySQL'e taşınacak. Veritabanı şeması hazır:
47 tablo, 620 sütun, 87 bağlantı.

## Değiştirilemez kurallar

1. Kapora her zaman tam alınır; indirim yalnız kalan bakiyeden düşer
2. Aftercare her zaman yorum isteğinden önce gider
3. Yorum kapısı (review gating) yasak
4. Hizmet bölgesi yalnız Alanya/Antalya

---
Fotoğraflar geçici — stüdyonun kendi arşiviyle değişecek.
