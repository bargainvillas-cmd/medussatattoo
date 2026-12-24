# MEDUSSA TATTOO — DEVİR NOTU
**24 Aralık 2026** · Bu not, projeyi devralan yeni bir sohbetin sıfırdan devam edebilmesi için yazıldı.

---

## 1. Projenin bugünkü hâli

**Müşteriye açık web sitesi bitti.** 12 sayfa × 9 dil = 108 sayfa yayına hazır.
Katalog sayfası hariç — o Enis'ten tasarım dosyaları gelmeden yapılamıyor.

| Sayfa | Dosya | Not |
|---|---|---|
| Ana Sayfa | `anasayfa.html` | Slider, yorum karuseli, QR, uygulama banner'ı |
| İşlerimiz | `portfolyo.html` | Instagram gömmeleri, 13 tema süzgeci |
| Hijyen | `hijyen.html` | Sterilizasyon zinciri, adım adım |
| Randevu | `randevu.html` | 4 adım. **Fiyat yok** (23 Ara kararı) |
| Hakkımızda | `hakkimizda.html` | 9 bayrak, Google puanı, canlı harita |
| Sık Sorulan Sorular | `sss.html` | 10 soru, akordeon |
| Bakım Rehberi | `bakim.html` | Gün gün zaman çizgisi, yapma listesi, hekim uyarısı |
| Piercing | `piercing.html` | 13 bölge iyileşme tablosu |
| Stiller | `stiller.html` | 8 stil, portfolyo süzgecine bağlı |
| Geçici Dövme | `gecici-dovme.html` | 1–2 hafta, kalıcıyla karşılaştırma |
| Artistlerimiz | `artistler.html` | Mert, Deniz, Ayça |
| İletişim | `iletisim.html` | Adres, saatler, harita, 4 eylem düğmesi |

**Panel bitti.** 19 ekran: Bölümler, Bugün, Hızlı Kayıt, Randevular, Müşteriler, Lead,
Ödemeler, İşlemler, Hizmet & Fiyat, Artistler, Muvafakat, Aftercare, Yorumlar, Medya,
İş Detayı, Raporlar, Ayarlar, Giriş, Artist Günü (mobil).

**Veritabanı yazılmadı.** Gökhan 24 Aralık'ta bilerek beklettti (bkz. bölüm 3).

---

## 2. EN ÖNEMLİSİ: boru hattı nasıl çalışıyor

Türkçe sayfalar **tek kaynak**. Diğer sekiz dil onlardan ÜRETİLİYOR — elle düzenlenmiyor.
`/xx/` klasöründeki bir dosyayı elle değiştirirseniz ilk üretimde silinir.

### Zorunlu sıra — üçü de, bu sırayla

```bash
cd veri
python3 ceviri.py                      # Türkçe -> 8 dil, /onizleme/xx/ altına yazar
for d in tr en sv no da fi ru de pl; do # yorum karuselini doldurur (yalnız anasayfa)
  if [ "$d" = "tr" ]; then Y=../onizleme/anasayfa.html; else Y=../onizleme/$d/anasayfa.html; fi
  DIL=$d YOL=$Y python3 uret.py
done
python3 seo.py                         # 108 sayfanın <head>'i + sitemap + robots + manifest
```

**Neden bu sıra:** `ceviri.py` sayfayı baştan üretir, `uret.py`'nin doldurduğu yorumları
siler. `seo.py` en sonda çalışır çünkü başlıkları o yazar. Sıra bozulursa dil sayfaları
eskir, slider Türkçeye döner, SEO başlıkları kaybolur.

### Dosyalar

| Dosya | İşi |
|---|---|
| `veri/ceviri.py` | Sözlükle metin değiştirme. `SAYFALAR` listesi burada |
| `veri/uret.py` | Yorum karuseli, yıldızlar, tarih biçimi |
| `veri/seo.py` | title/description/canonical/hreflang/og/JSON-LD/sitemap. `HAZIRLIK` bayrağı burada |
| `veri/yorumlar.py` | 119 Google yorumu, dil dil çevrilmiş |
| `veri/sozluk_XX.py` | 8 sözlük. en 696, sv/no/da/fi/ru/de 634, pl 619 kayıt |

### Yeni sayfa eklerken
1. `onizleme/xx.html` yaz (kabuğu `hakkimizda.html`'den al)
2. `ceviri.py` ve `seo.py` içindeki `SAYFALAR` / `SAYFA` listesine ekle
3. `seo.py`'ye 9 dil için META (title ≤62, description ≤158), H1 ve öncelik ekle
4. Yeni metinleri 8 sözlüğe ekle
5. Menüyü 12+ sayfada güncelle
6. Boru hattını çalıştır, denetle

---

## 3. Gökhan'ın 24 Aralık'ta verdiği YENİ SIRA

Veritabanı şimdilik **başlamayacak**. Sıra:

1. Enis hazırlanan logolardan birini seçsin ya da kendi tasarlasın → **kilitlensin**
2. Enis web arayüzünü detaylı incelesin, eksik varsa söylesin
3. Müşteriye açık kısımların tamamı bitsin
4. Panelin bütün iş akışı uçtan uca, bütüncül analiz edilsin
5. **Ancak ondan sonra** veritabanı kodlansın

Bu, 23 Aralık'taki "veritabanı Enis beklenmeden başlayabilir" kararını geçersiz kılar.

---

## 4. Enis'ten bekleyenler

| Konu | Neden lazım | Şu an ne yapıldı |
|---|---|---|
| İş bilgi formu | 8 Eylül'de gitti, 3,5 ay cevap yok | Gökhan ilk paketi kendisi gönderecek |
| Logo seçimi | Arayüz kilitlenmeden önce | Sitede eski logo duruyor |
| Yaz/kış çalışma saatleri | Üç farklı bilgi var, hiçbiri teyitli değil | JSON-LD'ye saat YAZILMADI; site "yaz ve kış farklı" diyor |
| Alexander dövmeci mi | Artistler sayfasında yok ama bir yorum onu övüyor | 3 artistle yapıldı |
| Piercing takı malzemesi | Titanyum/cerrahi çelik iddiası | Sayfada iddia EDİLMEDİ |
| Geçici dövme yöntemi | Jagua/kına/transfer | Yalnız "1–2 hafta" yazıldı |
| Katalog tasarım dosyaları | Katalog sayfası buna bağlı | Sayfa yapılmadı |

**Kural:** teyit edilmemiş hiçbir şey siteye yazılmadı. Bu bilinçli.

---

## 5. Gökhan'ın kararı bekleyenler

- **Fiyat çelişkisi.** Randevudan fiyat kaldırıldı ama `fiyat.html` hâlâ aralık ve kapora gösteriyor. İkisi çelişiyor.
- **Ana sayfa kök taşıması.** Ana sayfa `anasayfa.html`; yayında `/` olmalı. Kökteki `index.html` iç önizleme, müşteriye açık olmamalı. Taşıma bütün iç bağlantıları ve dil geçiş mantığını etkiler.
- **Artist puanları.** Randevu akışında 4,9 / 4,8 / 4,9 yazıyor. **Bu rakamlar uydurma** — Google kişi bazında puan vermiyor, panelde de toplanmıyor. Artistler sayfasına taşınmadı; randevudan da kaldırılmalı mı?
- **Takma ad çelişkisi.** Site Mert/Deniz/Ayça gösteriyor ama ana sayfadaki gerçek Google yorumlarında "Karina" ve "Alexander" geçiyor. Takma adlar kimseyi gizlemiyor.

---

## 6. Yayın öncesi zorunlu adımlar

1. **`veri/seo.py` içinde `HAZIRLIK = False` yap ve `python3 seo.py` çalıştır.**
   Şu an bütün site `noindex` — bu adım atlanırsa site yayında olsa bile Google'a girmez.
2. `test.medussatattoo.com` için alan adı sağlayıcıda CNAME (sağlayıcı teyitli değil, ekran görüntüsünden Hostinger göründü)
3. Laravel/PHP kodlaması + hosting. Şu ana kadar her şey statik HTML.
4. Ana sayfanın köke taşınması (bkz. bölüm 5)

---

## 7. Sonraki işler

- **Katalog** sayfası (Enis'in tasarım dosyaları gelince)
- **Stüdyo içi tablet, 7 ekran:** karşılama, katalog, tasarım detayı, müşteri formu, dijital muvafakat, aftercare gösterimi, review QR
- **Tablet → PSD özelliği.** Gökhan'ın 24 Aralık notu: müşteri tablette model beğenip "tasarıma gönder"e basınca, model panelin yeni iş girişine **katmanlı PSD** olarak düşmeli (Enis her şeyi Photoshop'ta yapıyor).
  *Teknik durum:* mümkün ama kataloğun ne sakladığına bağlı. Katalogda artistlerin orijinal PSD'leri varsa doğrudan aktarılır. Düz JPG ise katmanları biz oluştururuz (model, bölge fotoğrafı, ölçü cetveli, boş çizim katmanı) — model tek parça kalır. Düz görseli otomatik katmanlara ayırmak güvenilmez, önerilmiyor.
  PHP'nin PSD yazıcısı yok; Node.js + `ag-psd` gerekir. Yazılan metin katmanları eksik destekleniyor, müşteri notu metin katmanı YAPILMAMALI. PSD'ler 20–60 MB; her basışta değil, panelde "PSD olarak aç" düğmesine basınca üretilmeli.
- **Veritabanı** (yeni sıraya göre en sonda)

---

## 8. Bilinmesi gereken kurallar

- **Title Case:** görünen her kelimenin baş harfi büyük — başlık, altyazı, kart metni, paragraf.
- **Depo herkese açık** (`bargainvillas-cmd/medussatattoo`). Müşteri verisi, API anahtarı, parola konmaz. Stüdyonun kendi WhatsApp numarası alt bilgide var, o kasıtlı.
- **Artist gerçek adları sitede geçmez**, yalnız panelde. Karina→Mert, Daria→Deniz, Milya→Ayça. Ümit sitede hiç yok (dövme yapmıyor).
- **Adres çevrilmez.** Sokak adı her dilde aynı kalmalı — tabelada okunacak, Haritalar'a yazılacak. Denetim bunu "çevrilmemiş" işaretler, yanlış alarm.
- **Yorumlar birebir alıntı.** Değiştirilmez, düşük puanlılar da gösterilir.
- **Push komutu kendi sonucunu kontrol etmeli.** Çıplak `Write-Host "Yuklendi"` bir keresinde başarısız push'tan sonra "başarılı" yazdı ve hatayı bir paket boyunca gizledi.

---

## 9. Tekrarlamamak için: bu projede yaşanan hatalar

1. **Ölçüm aracının kendisi yanılıyor.** Üç kez oldu. Renk mesafesiyle kurulan maskeler antialias yüzünden 0,5–1,2 px sahte sapma gösterdi; "beyaz olmayan" maskesiyle gerçek sapma 0,00 çıktı. Araca güvenmeden önce aracı doğrulayın.
2. **`offsetParent` sabit konumlu öğelerde daima null.** Dil şeridi "görünmüyor" sanıldı.
3. **`evaluate` içinden tıklamak gezinmeyi beklemez.** Playwright'ta `expect_navigation` kullanın, yoksa her bağlantı "çalışmıyor" görünür.
4. **`min-height` + `aspect-ratio` birlikte:** tarayıcı yükseklikten genişlik türetir. 390 px ekranda 234 px taşma yarattı.
5. **CSS seçici fazla geniş.** `.ar .bas span` harf dairesini de yakaladı ve sonra geldiği için ezdi.
6. **`src` taşıyan `<script>` etiketinin içindeki kod sessizce yok sayılır.** İki kez yaşandı, hata bile vermiyor.
7. **Dil değiştirici eski sayfa listesine bağlıydı.** Site 4 sayfadan 12'ye çıkınca 8 sayfada kullanıcıyı ana sayfaya atıyordu. Listeler tersine çevrilmeli: istisnayı sayın, kuralı değil.
8. **PowerShell'e çok satırlı `if/else` yapıştırılmaz.** Blok kapandığı anda
   çalışır, bir sonraki satırdaki `else` ayrı komut sanılır ve
   "The term 'else' is not recognized" hatası verir. Koşul **tek satırda**
   yazılmalı:
   `if ($LASTEXITCODE -eq 0) { Write-Host "TAMAM" } else { Write-Host "HATA" }`
   Yarım kalan blokta terminal `>>` ile bekler; boş satırda Enter kapatır.
9. **Programatik tıklama fareyi hareket ettirmez — en pahalı hata.** 24 Aralık'ta
   üst menünün açılır gruplarına TIKLANAMIYORDU: başlık 49 px'te bitiyor, liste
   55 px'te başlıyordu, aradaki **6 px ölü bölgede** `mouseleave` tetiklenip menü
   kapanıyordu. `denet_menu.py` ve `uctan_uca.py` bunu kaçırdı, çünkü ikisi de
   `click()` kullanıyordu: imleç ölü bölgeden hiç geçmedi, test yeşil yandı, site
   bozuktu. **Hover'a bağlı her şey `page.mouse.move()` ile, adım adım denetlenir.**
   Bunun için `test/denet_fare.py` yazıldı; hover'lı bir şey eklendiğinde testi
   oraya yazın. Düzeltme: `.malt::before` görünmez köprü + 220 ms kapanma gecikmesi.
10. **Türkçe harf denetimi yanlış ölçüt.** ö, ü, ç İsveççe/Almanca/Fince metinde de var; denetim doğru çeviriyi "çevrilmemiş" sanıyordu. Yalnız ı İ ğ Ğ ş Ş Türkçeye özgü.

---

## 10. Nerede ne var

| Ne | Nerede |
|---|---|
| Yayın deposu (git) | `C:\Users\Pc\Desktop\Medussa\medussatattoo` |
| Canlı hazırlık sitesi | https://bargainvillas-cmd.github.io/medussatattoo/ |
| Drive yedeği | `G:\Drive'ım\Medussa-Tattoo` |
| Bu yedek paketi | `veri/` + `onizleme/` + `panel/` + `test/` |

**`veri/` klasörü depoda YOK.** Boru hattı ve sekiz sözlük yalnız bu yedekte duruyor.
Kaybolursa yeniden yazmak günler alır. Depoya da koymayı düşünün — içinde gizli bir şey yok.

---

## 11. Yorumlar artık 9 dilde — 24 Aralık 2026

`yorumlar.py`'deki kayıtlarda yalnız üç metin vardı: `o` (orijinal), `tr`, `en`.
Site 9 dilde yayınlanıyor, dolayısıyla **sv, no, da, fi, ru, de, pl sayfalarında
78 yorumun neredeyse hepsi İngilizce görünüyordu** — `uret.py` `return y['en']`
satırına düşüyordu. Gökhan bunu beş pakette üst üste söylemişti.

Çözüm: **`veri/yorum_dil.py`** — 78 yorum × 7 dil = **546 çeviri**.

| Nokta | Karar |
|---|---|
| Anahtar | `(ad, sıra)` ikilisi, dizin değil. Yeni yorum eklenince dizinler kayar, bu kaymaz. |
| Üretim | Dosya **elle yazılmaz**. Anahtarlar `yorumlar.py`'den okunur, yanlış eşleşme imkânsız. |
| Denetim | `yorum_dil.denetim(Y)` eksik ve fazla kaydı bildirir; ikisi de boş olmalı. |
| Sıra | Yorum o dilde yazıldıysa **müşterinin kendi cümlesi** gösterilir, çeviri değil. |
| Negatifler | Filtrelenmedi, yumuşatılmadı. Üç düşük puanlı yorum da aynen çevrildi. |
| Artist adları | Müşterinin yazdığı adlar (Karina, Daria, Milya, Ümit, Alexander) korundu. Yorum metnini değiştirmek yorumu tahrif etmek olur. |

**"Orijinalini Gör"** artık `<button>` değil, Google'ın yorum listesine giden
`<a target="_blank" rel="noopener">`. **Sınır:** Google yorum başına kalıcı adres
vermiyor; bağlantı stüdyonun 119 yorumunun tamamını açar, o tek yorumu değil.

### Açık kalan çelişki
Site artistleri **Mert / Deniz / Ayça** takma adlarıyla gösteriyor, ama gerçek
Google yorumlarında **Karina, Daria, Milya, Ümit, Alexander** geçiyor ve bu adlar
artık 9 dilde sayfada duruyor. Enis'in kararı gerekiyor: ya takma adlar bırakılır,
ya yorumlardaki adlar olduğu gibi kabul edilir. Yorumları değiştirmek seçenek değil.

---

## 12. Kalite kapısı sonucu — 24 Aralık 2026

Bu yedek alınırken çalıştırılan tam kontrol. Betikler `test/` klasöründe.

### Site — 108 sayfa × 7 genişlik = 756 ölçüm

| Ne ölçüldü | Sonuç |
|---|---|
| Yatay kayma | temiz |
| Kırık görsel | temiz |
| Tekrar eden id | temiz |
| Alt metni olmayan görsel | temiz |
| Başlık sırası atlaması (h1→h3) | temiz |
| İç taşma | temiz |
| AA kontrast (alfa bindirmeli) | temiz |
| JS hatası | temiz |
| SEO öğeleri (title, description, canonical, og, twitter, JSON-LD, html lang) | temiz |
| hreflang (9 dil + x-default, karşılıklı) | temiz |
| Sayfa başına tek h1 | temiz |

### Panel — 19 ekran × 6 genişlik = 114 ölçüm
Yatay kayma, kırık görsel, tekrar eden id, alt metni, ölü bağlantı, iç taşma,
AA kontrast, JS hatası — **hepsi temiz**.

### Uçtan uca akış
Randevu akışı · 12 sayfada dil değiştirme · 11 menü bağlantısı × 2 dil ·
portfolyo süzgeçleri ve çapası · SSS klavye erişimi · dış bağlantı güvenliği
(`rel="noopener"`) · telefon menüsü · dil şeridi 14 senaryo — **hepsi geçti**.

### Bu turda bulunup düzeltilen gerçek hatalar

1. **"Randevu Al" düğmesi Hakkımızda'da okunmuyordu.** Temel `.btn` fotoğraf
   üstü için yapılmış (yarı saydam beyaz zemin, beyaz yazı); açık zeminli
   sayfada beyaz yazı beyaz zeminde kalıyordu. **Pikselden ölçüldü: 1,06:1.**
   `.btn.mor` varyantı eklendi.
2. **Portfolyoda "Takip Et" yazısı mor zeminde gri.** `site.css`'deki `.is span`
   kuralı kartın içindeki düğme yazısını da yakalıyordu. Ölçülen 1,89:1.
3. **Yedi sayfada çift h1.** `seo.py` gizli SEO başlığını yalnız "seo-h1 var mı"
   diye bakarak ekliyordu; koşul "`<h1` var mı" olarak düzeltildi.
4. **WhatsApp düğmesi 3,10:1.** Marka yeşili `#1DA851` üzerinde beyaz yazı AA'yı
   geçmiyor. Aynı ton korunarak `#178841`'e indirildi: 4,53:1.
5. **Piercing sayfasında başlık sırası atlaması** (h1 → h3). Bölüm başlığı eklendi.
6. **Panelde beş ayrı taşma:** bugün.html uzun kelime (panel.css'e
   `overflow-wrap`), hizmet-fiyat.html eksi kenar boşluğu ızgara hücresinden
   taşıyordu, medya.html tablosu kaba sığmıyordu, musteriler/muvafakat'ta isim
   sütunu 390 px'te 21 px'e sıkışıyordu, raporlar.html'de `1fr` yerine
   `minmax(0,1fr)` gerekiyordu.

### Yanlış alarm (düzeltilmedi, doğrusu bu)
- **Tekrar eden title (3).** `sv/da/pl` İletişim sayfaları aynı başlığı taşıyor
  çünkü "Kontakt" üç dilde de aynı kelime; `no/da` ana sayfada "Tatovering" aynı.
  hreflang doğru olduğu sürece dil sürümlerinin aynı başlığı taşıması sorun değil.
- **Adres satırları "çevrilmemiş" görünür.** Bilinçli: sokak adı her dilde aynı
  kalmalı. "Şekerhane" içindeki ş harfi Türkçe denetimini tetikler.
