# Test betikleri

Playwright gerekir: `pip install playwright && playwright install chromium`

| Betik | Ne yapar |
|---|---|
| `kk_site.py` | 108 sayfa × 7 genişlik: kayma, kırık görsel, tekrar eden id, alt metni, başlık sırası, iç taşma, AA kontrast, JS hatası, SEO öğeleri, hreflang, h1 sayısı |
| `kk_panel.py` | 19 panel ekranı × 6 genişlik, aynı ölçüler |
| `uctan_uca.py` | Gerçek kullanıcı akışı: randevu, dil değiştirme, menü bağlantıları, portfolyo süzgeçleri, SSS klavye, telefon menüsü |
| `denet_serit.py` | Dil şeridi, 14 senaryo (tarayıcı dili taklit edilerek) |
| `denet_menu.py` | Açılır menü, 9 dil × masaüstü/telefon |

Betiklerin içindeki `KOK` değişkeni `/home/claude/medussa/onizleme` yazıyor —
kendi makinenizde çalıştırırken kendi yolunuza çevirin.

**Ölçüm tuzakları** (hepsi bu projede yaşandı):
- `offsetParent` sabit konumlu öğelerde daima null; görünürlük için
  `getComputedStyle().display` ve gerçek yükseklik kullanın.
- `evaluate` içinden tıklamak gezinmeyi beklemez; `expect_navigation` kullanın.
- Renk mesafesiyle kurulan maskeler antialias yüzünden sahte sapma verir;
  "beyaz olmayan" maskesi doğru sonuç verdi.
- Kontrast aracı `background-image` ve fotoğraf zeminleri okuyamaz. Şüpheli bir
  sonuçta ekran görüntüsü alıp gerçek pikselden ölçün — bu projede hem yanlış
  alarmı hem gerçek hatayı o yöntem ayırt etti.
