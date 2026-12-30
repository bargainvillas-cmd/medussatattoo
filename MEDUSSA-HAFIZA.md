# MEDUSSA — ÇALIŞMA HAFIZASI

> Bu dosya her oturumun **başında okunur**, **sonunda bir satır eklenir**.
> Amaç: aynı hatayı iki kez yapmamak ve aynı komutu iki kez yazmamak.
> Uzun anlatım `DEVIR-NOTU-*.md` dosyasında; burada yalnız **davranış değiştiren** şeyler var.

---

## A. ÖNCE BUNLARI OKU (tuzaklar)

Her biri bu projede **gerçekten yaşandı**. Sıra, tekrarlanma ihtimaline göre.

### A1 · Boru hattını eksik çalıştırma — 24.12'de İKİ KEZ oldu
Türkçe kaynağa dokunduysan **üçü de** çalışacak: `ceviri.py` → `uret.py` (9 dil) → `seo.py`.
`uret.py` yalnız anasayfadaki yorum şeridini basar; sayfaları **`ceviri.py`** üretir.
Birini atlarsan düzeltme Türkçede görünür, 8 dilde görünmez.
**Çözüm:** elle yazma, `python3 yap.py` çalıştır. Sırayı o biliyor.

### A2 · Ölçmeyen kalite kapısı — en tehlikelisi
`page.evaluate` **TEK argüman** geçirir. `(A, B) =>` yazarsan B tanımsız kalır,
karşılaştırmalar sessizce `false` döner, kapı "SORUN: 0" der ve hiçbir şeye bakmaz.
Diziyi **açarak** al: `([A, B, C]) =>`.
**Kural:** yeni denetim, bile bile bozulmuş durumlara karşı sınanmadan kullanılmaz.
`kk_mobil.py` bunu kendi içinde yapar; geçemezse sonuç vermeyi reddeder.

### A3 · Programatik tıklama fareyi hareket ettirmez
`click()` imleci yürütmez. Hover'a bağlı her şey `page.mouse.move()` ile **adım adım**
denetlenir (`denet_fare.py`). Menünün 6 px ölü bölgesi tam bu yüzden kaçmıştı.

### A4 · Görünmez örtü dokunuşu yutar — bu projede İKİ KEZ
1. Dil şeridi (`z-index:60`) açık mobil menünün (`40`) son maddelerini örttü → 40 bulgu.
2. Menü köprüsü `.malt::before` medya sorgusuna alınmadı → mobilde iki bağlantıyı yuttu.
**Kural:** `position:fixed` veya negatif kenarlı `::before/::after` eklediysen,
aynı ekranda açılan her panelle katman çakışmasını ÖLÇ. Göz göremez.

### A5 · `getBoundingClientRect` sözde öğeyi görmez
Dokunma alanı `::after` ile büyütüldüyse öge hâlâ küçük ölçer. Araç kör olabilir,
düzeltme gerçek olabilir. Ölçüm aracına güvenmeden önce **aracı doğrula**.

### A6 · Anahtarı elle yazma
546 çeviri için `(ad, sıra)` anahtarlarını elle yazdım, 10'un 8'i yanlıştı.
Anahtar her zaman **kaynak dosyadan üretilir**. `yorum_dil.py` böyle üretilir.

### A7 · PowerShell'e çok satırlı `if/else` yapıştırılmaz
Blok kapanınca çalışır, sonraki satırdaki `else` ayrı komut sanılır.
Koşul **tek satırda** yazılır. Yarım blokta terminal `>>` bekler; boş satırda Enter kapatır.

### A8 · Seçici fazla geniş olunca sahte alarm
`[class*="-gr"]` etiket+ızgara kaplarını da yakaladı, her sayfada sahte uyarı verdi.
Denetim yalnız **gerçekten tekrar eden kardeşleri** karşılaştırmalı.

### A9 · `min-height` + `aspect-ratio` çarpışır
Tarayıcı yükseklikten genişlik türetir. 390 px'te 234 px taşma yarattı.

### A10 · Izgarada `grid-auto-rows:1fr` yoksa satırlar eşitlenmez
Kartlar iki satıra düştüğünde her satır kendi içeriğine göre boyutlanır.
Rusça 1024 px'te hizmet kartları 73/75 çıktı. **Telefonda görünmez** —
orada kartlar tek sütun. Tablet denetimi eklenince çıktı.

### A11 · Alta sabit şerit sayfanın sonunu kalıcı örter
Dil şeridi 153 px ve `position:fixed`. `body`'de alt dolgu yoksa sayfanın son
153 pikseli kaydırılsa da kurtarılamaz. Çözüm: şerit açıkken `padding-bottom`.
**Kural:** alta sabit her çubuk, yüksekliği kadar alt dolgu ister.

### A12 · Denetim kendi bıraktığı izi temizlemeli
Dil kutusunu açıp kapatmadım; sonraki ölçümler listenin altında kalıp
17 sahte uyarı üretti. Bir denetim durumu değiştirdiyse geri alır.

### A13 · Görünür örtü ile görünmez örtü aynı şey değil
Yapışkan süzgeç çubuğu "Takip Et"in üst 3 pikselini yiyor — kullanıcı çubuğu
görür, kaydırır, sorun değil. Ama şeffaf bir `::before` aynı şeyi yaparsa
kullanıcı bağlantıyı görür, dokunur, hiçbir şey olmaz. Denetim ikisini ayırır:
görünmez örtü her zaman hata; görünür öge yalnız **ortayı** örtüyorsa hata.

### A14 · Bozuk durum senaryosu da yanlış olabilir
"Görünür örtü" senaryosunu sabit konumda öğenin o anki yerine koydum; denetim
öğeyi ortaya kaydırınca örtünün altından çıktı ve senaryo kendi kendine kaçtı.
Ekran geneli etkileyen senaryo **tam ekran** olmalı.

### A15 · Yorum bloğu kapatılmadan kod yazılmaz
`*/` koymadan açıklama sürdürdüm, kapı `SyntaxError: Unexpected identifier` ile
çöktü. `yap.py` yakaladı ve depoya yazmayı reddetti.

### A16 · device_commit_files yalnız outputs altından okur
`stagedPath must be a file under /mnt/user-data/outputs/` — çalışma dizininden
doğrudan yazılamaz, önce kopyalanır.

### A17 · Türkçe harf denetimi yanlış ölçüt
ö, ü, ç İsveççe/Almanca/Fince metinde de var. Türkçeye özgü olan: **ı İ ğ Ğ ş Ş**.

### A18 · Sunucu betiğinde parola ekranda görünebilir
`artisan` parola sorusu sunucuda girişi gizleyemedi; "görünmez" denildi, ekran görüntüsüne düştü.
**Kural:** gizleneceği denenmemiş bir giriş için "görünmez" deme; parola sonrası ekran görüntüsü isteme.

### A19 · SSH penceresinde sağ tık boş yapıştırabilir
Veritabanı bağlantısı "using password: NO" verdi. **Kural:** parolayı Gökhan elle yazar;
önce veritabanının panelde gerçekten oluşturulduğu kontrol edilir.

---

## B. SABİT KURALLAR

| Konu | Kural |
|---|---|
| Yazım | **Title Case** — görünen her kelimenin baş harfi büyük |
| Depo | `bargainvillas-cmd/medussatattoo` — **herkese açık**. Müşteri verisi, anahtar, parola konmaz |
| Artist adları | Sitede geçmez, yalnız panelde. Gerçek Google yorumlarındaki adlar istisna (yorum tahrif edilmez) |
| Yorumlar | Birebir alıntı. Düşük puanlılar da gösterilir, yumuşatılmaz |
| Adres | Çevrilmez — tabelada okunacak, Haritalar'a yazılacak |
| Push komutu | Kendi sonucunu kontrol etmeli (`$LASTEXITCODE`), tek satır `if/else` |
| Dosya teslimi | Masaüstü **ve** `G:\Drive'ım\Medussa-Tattoo` — ofis ayrı makine |
| Randevu | Artist seçimi YOK (24.12 kararı). Müşteri stüdyoyla muhatap, artisti stüdyo atar |
| Fiyat | Sitede yok. Stüdyoda, model ve ölçü görüldükten sonra |

---

## C. HIZLI BAŞLANGIÇ

```bash
python3 yap.py          # boru hattı + bütün kapılar  (~25 dk)
python3 yap.py hizli    # boru hattı + mobil kapı      (~8 dk)
python3 yap.py kapi     # yalnız kapılar, kod değişmediyse
```

Kapı temiz çıkmadan depoya yazılmaz.

---

## D. DEVİR SATIRLARI

Biçim: `TARİH SAAT · ALAN · NE YAPILDI · ÖLÇÜM · SIRADAKİ`
Sorun veya bekleyen karar varsa satır ⚠️ ile başlar. **Var olan satırlara dokunulmaz.**

2026-12-24 06:20 · yedek · veri/ + test/ + devir notu depoya alındı · 27 dosya · kalite düzeltmeleri
2026-12-24 06:40 · menü · açılır menüde 6 px ölü bölge kapatıldı (köprü + 220 ms gecikme) · 27 grup × 9 dil, sorun 0 · yorum çevirisi
2026-12-24 06:45 · yorum · 78 yorum × 7 dil = 546 çeviri; "Orijinalini Gör" Google bağlantısı oldu · 9 dilde İngilizce kalan 0 · mobil kontrol
2026-12-24 17:50 · mobil · dil şeridi menünün son maddelerini örtüyordu, menü açıkken gizlenir · 40 bulgu → 0 · Gökhan'ın ekran görüntüleri
2026-12-24 19:00 · hiza · telefon kutusu eşitlendi, dil listesi ortalandı, 28 ikon 16,00 birime alındı, form uyarıları canlı temizlenir, 52 dokunma hedefi 44'e çıkarıldı · kk_mobil 90 ölçüm → 0 · artist kararı
2026-12-24 19:35 · randevu · artist seçimi akıştan çıkarıldı (uydurma puanlar da gitti); müşteri stüdyoyla muhatap · JS hatası 0 · tablet denetimi
2026-12-24 19:40 · kapı · kk_mobil'e tablet (768/820/1024) eklendi, dokunma eşiği cihaza göre ayrıldı · 165 ölçüm, 1 bulgu: Rusça 1024'te kart 2 px farklı · ızgara düzeltildi
2026-12-24 19:55 · ızgara · .cip-gr'a grid-auto-rows:1fr — satırlar eşitlendi · tablet 0 · tek komut denemesi
2026-12-24 20:05 · araç · yap.py yazıldı: boru hattı + 5 kapı tek komutta, sıra koda gömüldü · 618 sn, hepsi temiz · yetenek önerisi
2026-12-24 21:10 · örtü · görünmez örtü denetimi sayfanın tamamına yayıldı; dil şeridi alt dolgusu (153 px) eklendi; görünür/görünmez ayrımı yapıldı · 5 kapı temiz, kendi testi 9 senaryo · Enis formu
2026-12-25 11:25 · piercing · 5 Pexels görseli 9 dilde yerleştirildi, alt metinleri sözlüklere eklendi · 3 dil × 5 genişlik: taşma 0, kırık görsel 0, axe (main) 0; ceviri.py çıktısı aynı; yap.py kapıları çalıştırılmadı · Gökhan onayı ve push
⚠️ 2026-12-25 11:25 · geçici dövme · 3 Pexels görseli kartlara 9 dilde yerleştirildi · TR/EN/RU/DE 360–1440 taşma 0, kırık 0, ceviri.py çıktısı aynı; yap.py kapıları çalıştırılmadı; eskiden kalan: mobilde karşılaştırma tablosu kesiliyor, boş th axe uyarısı · push ve tablo düzeltme kararı
⚠️ 2026-12-25 11:21 · sözlükler · 11:18’de başka oturum veri/sozluk_*.py dosyalarını piercing alt metinleri olmadan yazdı; piercing + geçici dövme alt metinleri sona yeniden eklendi (harita satırları korundu) · ceviri.py denemesi 8 dil aynı · iki sohbet aynı anda bu depoda çalışmasın
2026-12-25 11:30 · geçici dövme tablo · telefonda (≤760px) satır başlığı üstte, iki değer yan yana · 9 dil × 320–1440: kesilen 0, taşma 0; yap.py kapıları çalıştırılmadı · push
2026-12-25 11:35 · Site+Panel · Piercing düğmeleri beyaz, gölgeli, eşit ve kartlar arası hizalı (subgrid); Instagram simgesi her yerde Gökhan'ın instagram.png dosyası (alt bilgi, portfolyo, iletişim, panel) · 9 dil × 6 genişlik: taşma 0, hiza farkı 0, sığmayan etiket 0; yap.py kapıları çalıştırılmadı · Push bekliyor
⚠️ 2026-12-26 01:25 · Panel+yedek · panel ayrı hosting'e kuruldu, tam yedek ve devir notu alındı · 55 tablo, giriş sayfası 200; SSL ve ilk giriş denenmedi · Enis A kaydı ekleyecek, sonra SSL ve giriş kontrolü
2026-12-26 12:30 · Site mobil · 11 ekran notu + randevu fiyat ipuçları, artist adları ve "Bu Artistle Randevu Al" düğmesi kaldırıldı; slider rozeti, alt bilgi, tablo, gri yazılar düzeltildi (9 dil) · 5 kapı temiz, 9 dil 360/390 px taşma 0 · Gökhan push edecek, sonra telefondan kontrol
2026-12-26 13:20 · Site mobil 2. tur · Malzeme kartı ikon+rozet ortalı, randevuda seçim sonrası otomatik kayma, bakım kartları ortalı, doktor kutusu ve artist etiketleri beyaz, telefonda noktalı İ hatası giderildi · 5 kapı temiz · Gökhan push edip telefondan kontrol edecek. Kalıcı kural: her değişiklikte ÖNCE/SONRA görselleri zip olarak masaüstüne
2026-12-26 13:40 · Randevu piercing · Piercing seçilince bölgeler Kulak, Burun, Dudak, Kaş, Göbek (9 dil) · kapılar temiz · Gökhan push edecek
2026-12-26 15:10 · Randevu: piercing secilince Boy sorusu ve ozetteki Boyut satiri gizli (9 dil, sure sabit) · 5 kapi temiz · SIRADAKI: panelde ilk giris
2026-12-26 16:05 · SITE · WhatsApp dugmesi, yol tarifi ikonu, Hakkimizda menude ve studyo fotograflari, stil fotograflari, hijyen karti ortalama, doktor kutusu kalkti, yaz saatleri, takvimde gecmis gun kapali, dil degisince konum korunuyor · 5 kapi temiz · SIRADAKI: push + Hostinger guncelleme; mikrofon/dikte Gokhan komut verince; dis cephe ve orijinal fotograflar beklenecek
2026-12-26 16:25 · Randevu: sesle yazma (9 dil, sayfa dilinde) ve talep WhatsApp'tan studyoya hazir metinle gidiyor; 'Randevunuz Alindi / e-posta gonderildi' metni duzeltildi, islevsiz Takvime Ekle ve Yol Tarifi kaldirildi · 5 kapi temiz, 9 dil x 3 genislik sapma 0; gercek mikrofon/WhatsApp denenmedi · SIRADAKI: push + sunucu guncelleme + telefondan deneme; ⚠️ takvim ornek veri, yalniz Aralik 2026
2026-12-26 16:30 · SITE · Birlestirme: 16:09 yuklemesi 16:05 surumunun randevu sayfalari ve sozluklerinin ustune yazmisti; iki calisma birlestirildi (takvim gercek tarih + sesle yazma + WhatsApp). 16:25 satirindaki takvim uyarisi gecersiz. · SIRADAKI: push + sunucu guncelleme + telefondan deneme
2026-12-26 17:10 · SEO · 8 dilde ana sayfa H1 ceviri, artistler aciklamasi (9 dil), hakkimizda Turkce kalinti, ic vitrindeki fiyat karti kaldirildi · bes kapi · siradaki: sunucudaki en/fiyat.html tasinacak
2026-12-26 17:40 · SITE · Son Kontrol adimi onayli gorunum (9 dil) ve /yorum Google yorum davet sayfasi eklendi · 5 kapi temiz; Gokhan mikrofonu TR ve EN denedi · SIRADAKI: canli kontrol, telefondan WhatsApp ve yorum dugmesi denemesi, sonra davet karti gonderimi
2026-12-26 23:42 · SEO · SEO-ANA-TALIMAT A, B, C, E, D (title+H1) ve F uygulandı; Google'a açılış (HAZIRLIK=False), x-default en, ana sayfa '/', dil menüsü bağlantı; çalışma saati şemaya yazılmadı (Google 11:30–22:00, sayfada yalnız yaz) · 5 kapı temiz, 108 sayfa noindex 0, kırık 0 · sıradaki: push + yayin_kur.sh, sonra Search Console

⚠️ 2026-12-28 12:33 · Web denetimi 2. tur · Safari+Chrome telefon/tablet ölçümü, haftalık kampanya, zıplama, hizalar, güvenlik kuralı (kopyada; gönderilmedi) · 5 kapı temiz, çakışma 0/864 · SIRADAKİ: Gökhan onayı, aydınlatma metni. TUZAK A21: ölçüm temizken görselleri gözle de bak; min-height sabit kutuda yazı bindirir.
2026-12-28 14:30 · WEB · Hakkımızda: ofis fotoğrafları işlendi, 10 Polaroid kart, 9 dil · 81 görünümde hizalama hatası 0 · SIRADAKİ: canlıya alınca ölç
2026-12-28 15:17 · WEB · Hakkımızda: kart fare üzerine gelince kalkıyor, Randevu Al adres düğmesiyle aynı hizada; alt bilgideki örnek tasarım yazısı 9 dilden kaldırıldı · 81 görünümde hata 0, 5 kapı temiz · SIRADAKİ: canlıya alınca ölç
2026-12-28 18:08 · WEB · Hakkımızda: 3 ofis fotoğrafı yenilendi, tabletli 2 katalog görseli 'Yakında' yazısıyla alta eklendi, 9 dil · 99 görünümde hata 0, 5 kapı temiz · SIRADAKİ: onay, canlıya alınca ölç

## 29.12 birleşik yükleme (randevu + telefon/tablet)
- Telefon/tablet denetimi, WhatsApp talep kartı, telefonda son adım (özet üstte, gönder düğmesi altta sabit) tek pakette.
- Randevu tasarımı KİLİTLİ: claude/KILITLI-RANDEVU-29-ARALIK-2026.md
- TUZAK: css/js yolu "?v=" alınca ceviri.py dil klasörlerine "../" eklemiyordu; artık ekliyor. Yeni ortak .js dosyası eklenirse ceviri.py'ye yazılmalı.
- Elle yalnız dil sayfasını değiştirme: metin sözlüğe girmezse yeniden üretimde Türkçeye döner.
2026-12-29 01:45 · SITE · Randevu formu: telefonda ilk 3 adimda ozet gizli, otomatik doldurmada cift ulke kodu duzeltildi, ziyaretcinin ulkesi secili ve listede basta, 1-2 harfle arama, secenek araligi 12 px, fotograf dugmelerine ikon (9 dil). 5 kapi temiz. · SIRADAKI: push + sunucu + gercek telefon denemesi

2026-12-30 10:05 · RANDEVU SAYFASI · Tek sayfa akış kilitlendi: alt bölüm, menü ve Book Now yok (yalnız logo + dil); bilgiler otomatik dolunca tasarım kutusuna kayar; son adım yalnız özet (isim + bayrak) + gönder + geri · 9 dil, 5 kapı temiz · SIRADAKİ: gerçek telefonda deneme; aydınlatma metni sayfası yok (Privacy Notice ana sayfaya gidiyor)
