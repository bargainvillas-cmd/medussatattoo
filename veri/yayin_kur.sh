#!/usr/bin/env bash
# Sunucuda çalışır: yönlendirme kurallarını ekler, canlıyı kontrol eder, bozulursa eski hale döner.
set -u
W="$HOME/domains/medussatattoo.com/public_html"
K="$(cd "$(dirname "$0")" && pwd)"
U="https://medussatattoo.com"
mkdir -p "$HOME/yedek"
Y="$HOME/yedek/htaccess-$(date +%Y%m%d-%H%M%S)"
touch "$W/.htaccess" && cp "$W/.htaccess" "$Y" || { echo "DURDU: .htaccess yedeklenemedi"; exit 1; }
{ cat "$K/htaccess_medussa.txt"; sed '/# MEDUSSA-SEO:BAS/,/# MEDUSSA-SEO:SON/d' "$Y"; } > "$W/.htaccess"
kod() { curl -s -o /dev/null -w '%{http_code}' --max-time 20 "$1"; }
hata=0
for p in "/" "/en/" "/de/" "/sv/" "/en/piercing.html" "/robots.txt" "/sitemap.xml" "/yorum/en"; do
  c="$(kod "$U$p")"; echo "$p $c"
  case "$p:$c" in /yorum/en:200|/yorum/en:301) ;; *:200) ;; *) hata=1;; esac
done
for p in "$U/anasayfa.html" "$U/en/anasayfa.html" "https://www.medussatattoo.com/en/" "http://medussatattoo.com/"; do
  c="$(kod "$p")"; echo "$p $c"
  [ "$c" = "301" ] || echo "  UYARI: 301 bekleniyordu"
done
if [ "$hata" = "1" ]; then cp "$Y" "$W/.htaccess"; echo "HATA: yonlendirme kurallari geri alindi."; exit 1; fi
if curl -s --max-time 20 "$U/en/" | grep -qi 'content="noindex'; then echo "HATA: ana sayfa hala noindex"; exit 1; fi
echo "TAMAM (canli, Google'a acik)"
