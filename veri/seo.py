# -*- coding: utf-8 -*-
"""Medussa Tattoo — SEO head üreticisi.

ceviri.py ve uret.py'den SONRA çalışır; 9 dil x 5 sayfanın <head> bloğuna
yerellestirilmis title/description, canonical, hreflang kumesi, Open Graph,
Twitter Card ve TattooParlor JSON-LD yazar. Ayrica sitemap.xml, robots.txt
ve site.webmanifest uretir.

Anahtar kelimeler UYDURULMADI; proje belgesindeki dogrulanmis Ahrefs
verisinden alindi (TR lokasyonu, aylik hacim):
    alanya dövmeci 90  (KD 0, %97 mobil, Commercial+Transactional+Local)
    alanya piercing 60 (%97 mobil)
    alanya tattoo   50 (%75 mobil)
    tattoo alanya   30 (KD 0)
    alanya dövme    20 · alanya dövme fiyatları 20 · alanya geçici dövme 10
Yabanci kaynak ulkelerde hacim olcum esiginin altinda; o diller donusum
dili olarak yereltirilir (P2 de/ru, P3 sv/no/da/fi/pl).
"""
import io, os, re, json

KOK   = '/home/claude/medussa/onizleme'
ALAN  = 'https://medussatattoo.com'          # canonical kök

# Site bugun GitHub Pages'te (bargainvillas-cmd.github.io/medussatattoo/).
# Hazirlik kopyasi Google'a girerse gercek alan adiyla ayni icerik iki yerde
# gorunur ve ikisi birbirini zayiflatir. Bu yuzden hazirlikta noindex.
# medussatattoo.com yayina alindiginda BU SATIR False yapilip seo.py yeniden
# calistirilir; baska hicbir sey degismez.
HAZIRLIK = False      # 26.12 23:20 Gökhan: site Google'a açıldı
SAYFA = ['anasayfa.html', 'portfolyo.html', 'hijyen.html', 'randevu.html', 'hakkimizda.html', 'sss.html', 'bakim.html',
         'piercing.html', 'stiller.html', 'gecici-dovme.html',
         'artistler.html', 'iletisim.html']
DIL   = ['tr', 'en', 'sv', 'no', 'da', 'fi', 'ru', 'de', 'pl']

# dil kodu -> (hreflang, og:locale)
YEREL = {'tr': ('tr', 'tr_TR'), 'en': ('en', 'en_GB'), 'sv': ('sv', 'sv_SE'),
         'no': ('nb', 'nb_NO'), 'da': ('da', 'da_DK'), 'fi': ('fi', 'fi_FI'),
         'ru': ('ru', 'ru_RU'), 'de': ('de', 'de_DE'), 'pl': ('pl', 'pl_PL')}

# ---------------------------------------------------------------- BASLIKLAR
# title 60 karakteri, description 155 karakteri gecmemeli: Google ustunu keser.
# TR ve EN birincil ticari dil (P1) — en guclu sorgu basa yazilir.
META = {
 'tr': {
  'anasayfa':  ('Alanya Dövmeci | Medussa Tattoo — Since 2002',
                'Alanya merkezde 24 yıldır aynı yerde. Üç artist, tek kullanımlık malzeme, otoklav sterilizasyonu. Dövme, piercing, kapatma. Randevu ücretsiz.'),
  'portfolyo': ('Dövme Modelleri ve Yapılmış İşler | Medussa Tattoo Alanya',
                'Stüdyomuzda gerçekten yapılmış dövmeler: realistik, fine line, renkli, kapatma. Temaya göre süzün, beğendiğinizi randevu alırken artistinize gösterin.'),
  'hijyen':    ('Dövme Hijyeni ve Sterilizasyon | Medussa Tattoo Alanya',
                'Her ambalaj önünüzde açılır, 134°C otoklav, tek kullanımlık iğne ve nitril eldiven. 24 yıldır sıfır enfeksiyon. Adım adım ne yaptığımızı okuyun.'),
  'randevu':   ('Dövme Randevusu Al | Medussa Tattoo Alanya',
                'Dört adımda, iki dakikada randevu. Ücretsizdir, onayınız olmadan işlem başlamaz. Fiyatı artistiniz stüdyoda, model ve ölçü netleşince söyler.'),
  'hakkimizda': ('Hakkımızda | Alanya Dövme Stüdyosu Medussa Tattoo',
                "2002'den beri Alanya'nın merkezinde, aynı sokakta. Üç artist, dokuz dil, tek kullanımlık malzeme. Nasıl çalıştığımızı ve kimlerin geldiğini anlatıyoruz."),
  'sss':       ('Dövme Hakkında Sık Sorulan Sorular | Medussa Tattoo Alanya',
                'Dövme ne kadar tutuyor, acıtır mı, ne kadar sürer, kaç yaşından itibaren? Alanya stüdyomuzda en çok sorulan on soruya açık cevap.'),
  'bakim':     ('Dövme Sonrası Bakım Rehberi | Medussa Tattoo Alanya',
                'Gün gün dövme bakımı: ilk yıkama, kabuklanma, kaşıntı, 30. gün rötuş kararı ve ömür boyu güneş koruması. Stüdyoda verdiğimiz talimatın aynısı.'),
  'piercing':  ('Alanya Piercing | Medussa Tattoo — Kulak, Yüz, Vücut',
                'Alanya piercing: kulak, yüz ve vücut. Steril tek kullanımlık iğne, 134°C otoklav, belediye ruhsatlı stüdyo. Bölge bölge iyileşme süreleri ve bakım.'),
  'stiller':   ('Dövme Stilleri | Medussa Tattoo Alanya',
                'Realistik, fine line, Japon, blackwork, geometrik, renkli, yazı ve kapatma. Her stilin ne olduğu, neye yakıştığı ve yıllar içinde nasıl durduğu.'),
  'gecici-dovme':('Alanya Geçici Dövme | 1–2 Hafta Kalır | Medussa Tattoo',
                'Alanya geçici dövme: iğne yok, iz yok, 1–2 hafta kalır. Kalıcıya karar vermeden denemek ya da tatil boyunca taşımak için. Farkı ve bakımı.'),
  'artistler': ('Artistlerimiz | Medussa Tattoo Alanya',
                'Medussa Tattoo Alanya artistleri: realistik ve kapatma, fine line ve yazı, piercing. Her stil için ayrı usta — size uygun artisti stüdyo yönlendirir.'),
  'iletisim':  ('İletişim | Medussa Tattoo Alanya — Şekerhane, Merkez',
                'Medussa Tattoo Alanya iletişim: adres, harita, yol tarifi ve WhatsApp. Şekerhane Mahallesi, Alanya merkez. Yedi gün açığız, dokuz dilde hizmet.'),
 },
 'en': {
  'anasayfa':  ('Tattoo Alanya | Medussa Tattoo Studio — Since 2002',
                'Central Alanya, same street since 2002. Three artists, single-use equipment, 134°C autoclave. Tattoos, piercing, cover-ups. Booking is free.'),
  'portfolyo': ('Tattoo Designs and Finished Work | Medussa Tattoo Alanya',
                'Real pieces done in our Alanya studio: realism, fine line, colour and cover-up work. Filter by theme and show your artist what you like when you book.'),
  'hijyen':    ('Tattoo Hygiene and Sterilisation | Medussa Tattoo Alanya',
                'Every package opened in front of you, 134°C autoclave, single-use needles, nitrile gloves. Zero infections in 24 years. Every step explained.'),
  'randevu':   ('Book a Tattoo Appointment | Medussa Tattoo Alanya',
                'Four steps, two minutes. Booking is free and nothing starts without your approval. Your artist gives you the price at the studio.'),
  'hakkimizda': ('About Us | Alanya Tattoo Studio Medussa Tattoo',
                'On the same street in central Alanya since 2002. Three artists, nine languages, single-use equipment. How we work and who walks through our door.'),
  'sss':       ('Tattoo FAQ | Medussa Tattoo Alanya',
                'How much does a tattoo cost, does it hurt, how long does it take, what is the minimum age? Clear answers to the ten questions we hear most in Alanya.'),
  'bakim':     ('Tattoo Aftercare Guide | Medussa Tattoo Alanya',
                'Day-by-day aftercare: the first wash, scabbing, itching, the day-30 touch-up decision and lifelong sun protection. The same instruction we hand out.'),
  'piercing':  ('Piercing in Alanya | Medussa Tattoo — Ear, Face, Body',
                'Piercing in Alanya: ear, face and body. Sterile single-use needles, 134°C autoclave, licensed studio. Healing times area by area, plus aftercare.'),
  'stiller':   ('Tattoo Styles | Medussa Tattoo Alanya',
                'Realism, fine line, Japanese, blackwork, geometric, colour, lettering and cover-ups. What each style is, what it flatters and how it ages.'),
  'gecici-dovme':('Temporary Tattoo Alanya | Lasts 1–2 Weeks | Medussa Tattoo',
                'Temporary tattoo in Alanya: no needle, no trace, lasts 1–2 weeks. To try before you commit, or just for the holiday. How it differs and how to care for it.'),
  'artistler': ('Our Artists | Medussa Tattoo Alanya',
                'The artists at Medussa Tattoo Alanya: realism and cover-ups, fine line and lettering, piercing. A specialist for each style — the studio matches you with the right one.'),
  'iletisim':  ('Contact | Medussa Tattoo Alanya — Şekerhane, City Centre',
                'Contact Medussa Tattoo Alanya: address, map, directions and WhatsApp. Şekerhane, central Alanya. Open seven days a week, nine languages.'),
 },
 'sv': {
  'anasayfa':  ('Tatuering Alanya | Medussa Tattoo Studio — Sedan 2002',
                'Mitt i Alanya, samma adress sedan 2002. Tre tatuerare, engångsmaterial, autoklav 134°C. Tatueringar, piercing, cover-up. Gratis bokning.'),
  'portfolyo': ('Tatueringsmotiv och Färdiga Arbeten | Medussa Tattoo Alanya',
                'Riktiga arbeten från vår studio i Alanya: realism, fine line, färg och cover-up. Filtrera på tema och visa din tatuerare vad du gillar när du bokar.'),
  'hijyen':    ('Hygien och Sterilisering | Medussa Tattoo Alanya',
                'Varje förpackning öppnas framför dig, autoklav vid 134°C, engångsnålar och nitrilhandskar. Noll infektioner på 24 år. Vi beskriver varje steg.'),
  'randevu':   ('Boka Tatuering | Medussa Tattoo Alanya',
                'Fyra steg, två minuter. Bokningen är kostnadsfri och ingenting börjar utan ditt godkännande. Priset får du av tatueraren i studion.'),
  'hakkimizda': ('Om Oss | Tatueringsstudio i Alanya Medussa Tattoo',
                'På samma gata i centrala Alanya sedan 2002. Tre tatuerare, nio språk och engångsmaterial. Så arbetar vi och så här ser våra kunder ut.'),
  'sss':       ('Vanliga Frågor om Tatuering | Medussa Tattoo Alanya',
                'Vad kostar en tatuering, gör det ont, hur lång tid tar det, vilken åldersgräns gäller? Tydliga svar på de tio frågor vi får oftast i Alanya.'),
  'bakim':     ('Eftervård för Tatuering | Medussa Tattoo Alanya',
                'Eftervård dag för dag: första tvätten, sårskorpor, klåda, retuschbeslutet dag 30 och solskydd för livet. Samma instruktion som vi ger i studion.'),
  'piercing':  ('Piercing i Alanya | Medussa Tattoo — Öra, Ansikte, Kropp',
                'Piercing i Alanya: öra, ansikte och kropp. Sterila engångsnålar, 134°C autoklav, studio med tillstånd. Läketider ställe för ställe och eftervård.'),
  'stiller':   ('Tatueringsstilar | Medussa Tattoo Alanya',
                'Realism, fine line, japanskt, blackwork, geometriskt, färg, text och täckningar. Vad varje stil är, vad den klär och hur den åldras.'),
  'gecici-dovme':('Temporär Tatuering Alanya | Medussa Tattoo',
                'Temporär tatuering i Alanya: ingen nål, inget spår, håller 1–2 veckor. För att testa innan du bestämmer dig eller bara för semestern.'),
  'artistler': ('Våra Artister | Medussa Tattoo Alanya',
                'Artisterna på Medussa Tattoo Alanya: realism och täckningar, fine line och text, piercing. En specialist för varje stil — studion matchar dig med rätt tatuerare.'),
  'iletisim':  ('Kontakt | Medussa Tattoo Alanya — Şekerhane, Centrum',
                'Kontakta Medussa Tattoo Alanya: adress, karta, vägbeskrivning och WhatsApp. Şekerhane, centrala Alanya. Öppet sju dagar i veckan, nio språk.'),
 },
 'no': {
  'anasayfa':  ('Tatovering Alanya | Medussa Tattoo Studio — Siden 2002',
                'Midt i Alanya, samme adresse siden 2002. Tre tatovører, engangsutstyr og autoklav ved 134°C. Tatoveringer, piercing og cover-up. Timebestilling er gratis.'),
  'portfolyo': ('Tatoveringsmotiver og Ferdige Arbeider | Medussa Tattoo Alanya',
                'Ekte arbeider fra studioet vårt i Alanya: realisme, fine line, farge og cover-up. Filtrer på tema og vis tatovøren hva du liker når du bestiller.'),
  'hijyen':    ('Hygiene og Sterilisering | Medussa Tattoo Alanya',
                'Hver pakke åpnes foran deg, autoklav ved 134°C, engangsnåler og nitrilhansker. Null infeksjoner på 24 år. Vi forklarer hvert eneste steg.'),
  'randevu':   ('Bestill Tatovering | Medussa Tattoo Alanya',
                'Fire steg, to minutter. Timebestilling er gratis, og ingenting starter uten din godkjenning. Prisen får du av tatovøren i studioet.'),
  'hakkimizda': ('Om Oss | Tatoveringsstudio i Alanya Medussa Tattoo',
                'I samme gate i sentrum av Alanya siden 2002. Tre tatovører, ni språk og engangsutstyr. Slik jobber vi, og slik ser kundene våre ut.'),
  'sss':       ('Ofte Stilte Spørsmål om Tatovering | Medussa Tattoo Alanya',
                'Hva koster en tatovering, gjør det vondt, hvor lang tid tar det, hvilken aldersgrense gjelder? Klare svar på de ti vanligste spørsmålene i Alanya.'),
  'bakim':     ('Ettervern for Tatovering | Medussa Tattoo Alanya',
                'Ettervern dag for dag: første vask, sårskorper, kløe, retusjvalget dag 30 og solbeskyttelse for livet. Samme instruksjon som vi gir i studioet.'),
  'piercing':  ('Piercing i Alanya | Medussa Tattoo — Øre, Ansikt, Kropp',
                'Piercing i Alanya: øre, ansikt og kropp. Sterile engangsnåler, 134°C autoklav, studio med bevilling. Grotider sted for sted og ettervern.'),
  'stiller':   ('Tatoveringsstiler | Medussa Tattoo Alanya',
                'Realisme, fine line, japansk, blackwork, geometrisk, farge, tekst og overdekking. Hva hver stil er, hva den kler og hvordan den eldes.'),
  'gecici-dovme':('Midlertidig Tatovering Alanya | Medussa Tattoo',
                'Midlertidig tatovering i Alanya: ingen nål, ingen spor, holder 1–2 uker. For å prøve før du bestemmer deg, eller bare for ferien.'),
  'artistler': ('Våre Artister | Medussa Tattoo Alanya',
                'Artistene hos Medussa Tattoo Alanya: realisme og overdekking, fine line og tekst, piercing. En spesialist for hver stil — studioet finner den rette for deg.'),
  'iletisim':  ('Kontakt | Medussa Tattoo Alanya — Şekerhane, Sentrum',
                'Kontakt Medussa Tattoo Alanya: adresse, kart, veibeskrivelse og WhatsApp. Şekerhane, Alanya sentrum. Åpent sju dager i uken, ni språk.'),
 },
 'da': {
  'anasayfa':  ('Tatovering Alanya | Medussa Tattoo Studio — Siden 2002',
                'Midt i Alanya, samme adresse siden 2002. Tre tatovører, engangsudstyr og autoklave ved 134°C. Tatoveringer, piercing og cover-up. Booking er gratis.'),
  'portfolyo': ('Tatoveringsmotiver og Færdige Arbejder | Medussa Tattoo Alanya',
                'Rigtige arbejder fra vores studie i Alanya: realisme, fine line, farve og cover-up. Filtrér på tema, og vis din tatovør hvad du kan lide, når du booker.'),
  'hijyen':    ('Hygiejne og Sterilisation | Medussa Tattoo Alanya',
                'Hver pakke åbnes foran dig, autoklave ved 134°C, engangsnåle og nitrilhandsker. Nul infektioner på 24 år. Vi forklarer hvert enkelt trin.'),
  'randevu':   ('Book Tatovering | Medussa Tattoo Alanya',
                'Fire trin, to minutter. Booking er gratis, og intet starter uden din godkendelse. Prisen får du af din tatovør i studiet.'),
  'hakkimizda': ('Om Os | Tatoveringsstudie i Alanya Medussa Tattoo',
                'På samme gade i det centrale Alanya siden 2002. Tre tatovører, ni sprog og engangsudstyr. Sådan arbejder vi, og sådan ser vores kunder ud.'),
  'sss':       ('Ofte Stillede Spørgsmål om Tatovering | Medussa Tattoo Alanya',
                'Hvad koster en tatovering, gør det ondt, hvor lang tid tager det, hvilken aldersgrænse gælder? Klare svar på de ti mest stillede spørgsmål i Alanya.'),
  'bakim':     ('Eftervejledning til Tatovering | Medussa Tattoo Alanya',
                'Eftervejledning dag for dag: første vask, skorper, kløe, retouchevalget dag 30 og solbeskyttelse hele livet. Samme vejledning som i studiet.'),
  'piercing':  ('Piercing i Alanya | Medussa Tattoo — Øre, Ansigt, Krop',
                'Piercing i Alanya: øre, ansigt og krop. Sterile engangsnåle, 134°C autoklave, studie med bevilling. Helingstider sted for sted og eftervejledning.'),
  'stiller':   ('Tatoveringsstilarter | Medussa Tattoo Alanya',
                'Realisme, fine line, japansk, blackwork, geometrisk, farve, tekst og dækninger. Hvad hver stil er, hvad den klæder, og hvordan den ældes.'),
  'gecici-dovme':('Midlertidig Tatovering Alanya | Medussa Tattoo',
                'Midlertidig tatovering i Alanya: ingen nål, intet spor, holder 1–2 uger. Til at prøve af, før du binder dig, eller bare til ferien.'),
  'artistler': ('Vores Artister | Medussa Tattoo Alanya',
                'Artisterne hos Medussa Tattoo Alanya: realisme og dækninger, fine line og tekst, piercing. En specialist til hver stil — studiet finder den rette til dig.'),
  'iletisim':  ('Kontakt | Medussa Tattoo Alanya — Şekerhane, Centrum',
                'Kontakt Medussa Tattoo Alanya: adresse, kort, rutevejledning og WhatsApp. Şekerhane, Alanya centrum. Åbent syv dage om ugen, ni sprog.'),
 },
 'fi': {
  'anasayfa':  ('Tatuointi Alanya | Medussa Tattoo Studio — Vuodesta 2002',
                'Alanyan keskustassa, samassa osoitteessa vuodesta 2002. Kolme taiteilijaa, kertakäyttövälineet ja 134°C autoklaavi. Tatuoinnit, lävistykset ja peittotyöt.'),
  'portfolyo': ('Tatuointimallit ja Tehdyt Työt | Medussa Tattoo Alanya',
                'Aitoja töitä studiostamme Alanyassa: realismi, fine line, väri ja peittotyöt. Suodata teeman mukaan ja näytä taiteilijalle varatessasi, mistä pidät.'),
  'hijyen':    ('Hygienia ja Sterilointi | Medussa Tattoo Alanya',
                'Jokainen pakkaus avataan edessäsi, 134°C autoklaavi, kertakäyttöneulat ja nitriilikäsineet. Nolla tulehdusta 24 vuodessa. Kerromme jokaisen vaiheen.'),
  'randevu':   ('Varaa Tatuointiaika | Medussa Tattoo Alanya',
                'Neljä vaihetta, kaksi minuuttia. Varaus on maksuton, eikä mitään aloiteta ilman suostumustasi. Hinnan kertoo taiteilija studiolla.'),
  'hakkimizda': ('Tietoa Meistä | Tatuointistudio Alanyassa Medussa Tattoo',
                'Samalla kadulla Alanyan keskustassa vuodesta 2002. Kolme taiteilijaa, yhdeksän kieltä, kertakäyttövälineet. Näin me työskentelemme.'),
  'sss':       ('Usein Kysytyt Kysymykset Tatuoinnista | Medussa Tattoo Alanya',
                'Paljonko tatuointi maksaa, sattuuko se, kauanko se kestää, mikä on ikäraja? Selkeät vastaukset kymmeneen kysytyimpään kysymykseen Alanyassa.'),
  'bakim':     ('Tatuoinnin Jälkihoito-Ohje | Medussa Tattoo Alanya',
                'Jälkihoito päivä päivältä: ensimmäinen pesu, karstat, kutina, korjauspäätös 30. päivänä ja aurinkosuoja koko eliniäksi. Sama ohje kuin studiolla.'),
  'piercing':  ('Lävistykset Alanyassa | Medussa Tattoo — Korva, Kasvot',
                'Lävistykset Alanyassa: korva, kasvot ja vartalo. Steriilit kertakäyttöneulat, 134 °C autoklaavi, luvanvarainen studio. Paranemisajat ja jälkihoito.'),
  'stiller':   ('Tatuointityylit | Medussa Tattoo Alanya',
                'Realismi, fine line, japanilainen, blackwork, geometrinen, väri, teksti ja peittotyöt. Mitä kukin tyyli on, mille se sopii ja miten se vanhenee.'),
  'gecici-dovme':('Väliaikainen Tatuointi Alanya | Medussa Tattoo',
                'Väliaikainen tatuointi Alanyassa: ei neulaa, ei jälkeä, kestää 1–2 viikkoa. Kokeiluun ennen päätöstä tai vain loman ajaksi.'),
  'artistler': ('Artistimme | Medussa Tattoo Alanya',
                'Medussa Tattoo Alanyan artistit: realismi ja peittotyöt, fine line ja teksti, lävistykset. Jokaiselle tyylille oma osaaja — studio ohjaa sinulle sopivan.'),
  'iletisim':  ('Yhteystiedot | Medussa Tattoo Alanya — Şekerhane',
                'Medussa Tattoo Alanyan yhteystiedot: osoite, kartta, reittiohjeet ja WhatsApp. Şekerhane, Alanyan keskusta. Avoinna seitsemänä päivänä, yhdeksän kieltä.'),
 },
 'ru': {
  'anasayfa':  ('Тату Аланья | Тату-салон Medussa Tattoo — с 2002 года',
                'В центре Аланьи, на одной улице с 2002 года. Три мастера, одноразовые материалы, автоклав 134°C. Тату, пирсинг и перекрытие старых тату. Запись бесплатна.'),
  'portfolyo': ('Эскизы тату и готовые работы | Medussa Tattoo Аланья',
                'Настоящие работы из нашего салона в Аланье: реализм, fine line, цвет, перекрытие. Отфильтруйте по теме и покажите мастеру при записи то, что понравилось.'),
  'hijyen':    ('Гигиена и стерилизация тату | Medussa Tattoo Аланья',
                'Упаковка вскрывается при вас, автоклав 134°C, одноразовые иглы и перчатки. 24 года без заражений. Рассказываем каждый шаг.'),
  'randevu':   ('Записаться на тату | Medussa Tattoo Аланья',
                'Четыре шага, две минуты. Запись бесплатна, без вашего согласия ничего не начинается. Цену мастер назовёт в салоне.'),
  'hakkimizda': ('О нас | Тату-салон в Аланье Medussa Tattoo',
                'С 2002 года на одной и той же улице в центре Аланьи. Три мастера, девять языков, одноразовые материалы. Как мы работаем и кто к нам приходит.'),
  'sss':       ('Частые вопросы о тату | Medussa Tattoo Alanya',
                'Сколько стоит тату, больно ли, сколько занимает, с какого возраста? Понятные ответы на десять вопросов, которые нам задают чаще всего в Аланье.'),
  'bakim':     ('Уход за тату: руководство | Medussa Tattoo Alanya',
                'Уход день за днём: первое мытьё, корочки, зуд, решение о коррекции на 30-й день и защита от солнца на всю жизнь. Та же памятка, что и в студии.'),
  'piercing':  ('Пирсинг в Аланье | Medussa Tattoo — ухо, лицо, тело',
                'Пирсинг в Аланье: ухо, лицо и тело. Стерильные одноразовые иглы, автоклав 134°C, студия с разрешением. Сроки заживления по зонам и уход.'),
  'stiller':   ('Стили тату | Medussa Tattoo Alanya',
                'Реализм, fine line, японский, блэкворк, геометрия, цвет, надписи и перекрытия. Что представляет собой каждый стиль, кому идёт и как стареет.'),
  'gecici-dovme':('Временная тату Аланья | держится 1–2 недели | Medussa',
                'Временная тату в Аланье: без иглы, без следа, держится 1–2 недели. Попробовать до решения или просто на время отпуска. Отличия и уход.'),
  'artistler': ('Наши мастера | Medussa Tattoo Alanya',
                'Мастера Medussa Tattoo Alanya: реализм и перекрытия, fine line и надписи, пирсинг. Для каждого стиля свой мастер — студия подберёт подходящего.'),
  'iletisim':  ('Контакты | Medussa Tattoo Alanya — Шекерхане, центр',
                'Контакты Medussa Tattoo Alanya: адрес, карта, маршрут и WhatsApp. Шекерхане, центр Аланьи. Открыты семь дней в неделю, девять языков.'),
 },
 'de': {
  'anasayfa':  ('Tattoo Alanya | Medussa Tattoo Studio — Seit 2002',
                'Mitten in Alanya, seit 2002 am selben Ort. Drei Tätowierer, Einwegmaterial, Autoklav 134°C. Tattoos, Piercing, Cover-ups. Buchung kostenlos.'),
  'portfolyo': ('Tattoo-Motive und Fertige Arbeiten | Medussa Tattoo Alanya',
                'Echte Arbeiten aus unserem Studio in Alanya: Realistik, Fine Line, Farbe und Cover-up. Nach Thema filtern und Ihrem Tätowierer bei der Buchung zeigen.'),
  'hijyen':    ('Tattoo-Hygiene und Sterilisation | Medussa Tattoo Alanya',
                'Jede Verpackung vor Ihnen geöffnet, Autoklav 134°C, Einwegnadeln, Nitrilhandschuhe. 24 Jahre ohne Infektion. Schritt für Schritt erklärt.'),
  'randevu':   ('Tattoo-Termin Buchen | Medussa Tattoo Alanya',
                'Vier Schritte, zwei Minuten. Buchung kostenlos, ohne Ihre Zustimmung beginnt nichts. Den Preis nennt Ihr Tätowierer im Studio.'),
  'hakkimizda': ('Über Uns | Tattoo Studio Alanya Medussa Tattoo',
                'Seit 2002 in derselben Straße im Zentrum von Alanya. Drei Tätowierer, neun Sprachen, Einwegmaterial. Wie wir arbeiten und wer zu uns kommt.'),
  'sss':       ('Häufige Fragen zum Tattoo | Medussa Tattoo Alanya',
                'Was kostet ein Tattoo, tut es weh, wie lange dauert es, ab welchem Alter? Klare Antworten auf die zehn häufigsten Fragen in Alanya.'),
  'bakim':     ('Tattoo-Pflegeanleitung | Medussa Tattoo Alanya',
                'Pflege Tag für Tag: erstes Waschen, Krusten, Juckreiz, die Entscheidung zum Nachstechen am 30. Tag und lebenslanger Sonnenschutz.'),
  'piercing':  ('Piercing in Alanya | Medussa Tattoo — Ohr, Gesicht, Körper',
                'Piercing in Alanya: Ohr, Gesicht und Körper. Sterile Einwegnadeln, 134°C Autoklav, konzessioniertes Studio. Heilungszeiten je Stelle und Pflege.'),
  'stiller':   ('Tattoo-Stile | Medussa Tattoo Alanya',
                'Realismus, Fine Line, Japanisch, Blackwork, Geometrisch, Farbe, Schrift und Cover-ups. Was jeder Stil ist, wem er steht und wie er altert.'),
  'gecici-dovme':('Temporäres Tattoo Alanya | Hält 1–2 Wochen | Medussa',
                'Temporäres Tattoo in Alanya: keine Nadel, keine Spur, hält 1–2 Wochen. Zum Ausprobieren vor der Entscheidung oder einfach für den Urlaub.'),
  'artistler': ('Unsere Tätowierer | Medussa Tattoo Alanya',
                'Die Tätowierer von Medussa Tattoo Alanya: Realismus und Cover-ups, Fine Line und Schrift, Piercing. Für jeden Stil ein Fachmann — das Studio wählt den passenden für Sie.'),
  'iletisim':  ('Kontakt | Medussa Tattoo Alanya — Şekerhane, Zentrum',
                'Kontakt zu Medussa Tattoo Alanya: Adresse, Karte, Route und WhatsApp. Şekerhane, Zentrum von Alanya. Sieben Tage die Woche geöffnet, neun Sprachen.'),
 },
 'pl': {
  'anasayfa':  ('Tatuaż Alanya | Studio Medussa Tattoo — od 2002 roku',
                'W centrum Alanyi od 2002 roku. Trzech artystów, jednorazowe materiały, autoklaw 134°C. Tatuaże, piercing, cover up. Zgłoszenie bezpłatne.'),
  'portfolyo': ('Wzory Tatuaży i Wykonane Prace | Medussa Tattoo Alanya',
                'Prawdziwe prace z naszego studia w Alanyi: realizm, fine line, kolor, cover up. Filtruj według tematu i pokaż artyście przy rezerwacji.'),
  'hijyen':    ('Higiena i Sterylizacja Tatuażu | Medussa Tattoo Alanya',
                'Każde opakowanie otwieramy przy Tobie, autoklaw 134°C, jednorazowe igły i rękawice nitrylowe. Zero zakażeń od 24 lat. Opisujemy każdy krok po kolei.'),
  'randevu':   ('Umów Wizytę na Tatuaż | Medussa Tattoo Alanya',
                'Cztery kroki, dwie minuty. Zgłoszenie jest bezpłatne, a bez Twojej zgody nic się nie zaczyna. Cenę poda artysta w studiu, gdy ustalicie wzór i rozmiar.'),
  'hakkimizda': ('O Nas | Studio Tatuażu w Alanyi Medussa Tattoo',
                'Przy tej samej ulicy w centrum Alanyi od 2002 roku. Trzech artystów, dziewięć języków i jednorazowe materiały. Jak pracujemy i kto do nas przychodzi.'),
  'sss':       ('Najczęstsze Pytania o Tatuaż | Medussa Tattoo Alanya',
                'Ile kosztuje tatuaż, czy boli, ile trwa, od jakiego wieku? Jasne odpowiedzi na dziesięć pytań, które najczęściej słyszymy w Alanyi.'),
  'bakim':     ('Pielęgnacja Tatuażu: Poradnik | Medussa Tattoo Alanya',
                'Pielęgnacja dzień po dniu: pierwsze mycie, strupki, swędzenie, decyzja o poprawce 30. dnia i ochrona przed słońcem na całe życie.'),
  'piercing':  ('Piercing w Alanyi | Medussa Tattoo — Ucho, Twarz, Ciało',
                'Piercing w Alanyi: ucho, twarz i ciało. Sterylne igły jednorazowe, autoklaw 134°C, studio z zezwoleniem. Czasy gojenia miejsce po miejscu i pielęgnacja.'),
  'stiller':   ('Style Tatuażu | Medussa Tattoo Alanya',
                'Realizm, fine line, japoński, blackwork, geometria, kolor, napisy i przykrycia. Czym jest każdy styl, komu służy i jak się starzeje.'),
  'gecici-dovme':('Tatuaż Tymczasowy Alanya | Medussa Tattoo',
                'Tatuaż tymczasowy w Alanyi: bez igły, bez śladu, trzyma 1–2 tygodnie. Żeby spróbować przed decyzją albo po prostu na urlop. Różnice i pielęgnacja.'),
  'artistler': ('Nasi Artyści | Medussa Tattoo Alanya',
                'Artyści Medussa Tattoo Alanya: realizm i przykrycia, fine line i napisy, piercing. Do każdego stylu osobny specjalista — studio dobiera właściwego.'),
  'iletisim':  ('Kontakt | Medussa Tattoo Alanya — Şekerhane, Centrum',
                'Kontakt z Medussa Tattoo Alanya: adres, mapa, trasa i WhatsApp. Şekerhane, centrum Alanyi. Otwarte siedem dni w tygodniu, dziewięć języków.'),
 },
}
# ---------------------------------------------------------------- 26.12 SEO ANA TALIMATI
ANA = {
 'en': ('Medussa Tattoo Studio In Alanya | Tattoo & Piercing', 'Tattoo Studio In Alanya Since 2002. Custom Tattoos, Fine Line, Cover-Up And Piercing. Single-Use Needles, 134°C Autoclave. Free Booking.'),
 'sv': ('Medussa Tattoo Alanya | Tatueringsstudio & Piercing', 'Tatueringsstudio I Alanya Sedan 2002. Tatuering, Fine Line, Cover-Up Och Piercing. Engångsnålar Och Autoklav 134°C. Gratis Bokning.'),
 'no': ('Medussa Tattoo Alanya | Tatoveringsstudio & Piercing', 'Tatovering I Alanya Siden 2002. Fine Line, Cover-Up Og Piercing. Engangsnåler Og Autoklav Ved 134°C. Gratis Timebestilling.'),
 'da': ('Medussa Tattoo Alanya | Tatoveringsstudie & Piercing', 'Tatovering I Alanya Siden 2002. Fine Line, Cover-Up Og Piercing. Engangsnåle Og Autoklave Ved 134°C. Gratis Booking.'),
 'fi': ('Medussa Tattoo Alanya | Tatuointistudio & Lävistykset', 'Tatuointistudio Alanyassa Vuodesta 2002. Tatuoinnit, Fine Line, Peittotyöt Ja Lävistykset. Kertakäyttöneulat, Autoklaavi 134°C.'),
 'ru': ('Тату-Салон В Аланье Medussa | Тату И Пирсинг', 'Тату-Салон В Аланье С 2002 Года. Тату, Fine Line, Перекрытие И Пирсинг. Одноразовые Иглы, Автоклав 134°C. Бесплатная Запись.'),
 'de': ('Medussa Tattoo Studio In Alanya | Tattoo & Piercing', 'Tattoo Studio In Alanya Seit 2002. Tattoos, Fine Line, Cover-Up Und Piercing. Einwegnadeln, Autoklav 134°C. Kostenlose Buchung.'),
 'pl': ('Medussa Tattoo Alanya | Studio Tatuażu I Piercing', 'Studio Tatuażu W Alanyi Od 2002 Roku. Tatuaże, Fine Line, Cover Up I Piercing. Jednorazowe Igły, Autoklaw 134°C. Darmowa Rezerwacja.'),
 'tr': ('Alanya Dövmeci | Medussa Tattoo & Piercing Stüdyosu', 'Alanya Dövme Stüdyosu, 2002’den Beri. Dövme, Fine Line, Kapatma Ve Piercing. Tek Kullanımlık İğne, 134°C Otoklav. Randevu Ücretsiz.'),
}
for _d, _v in ANA.items():
    META[_d]['anasayfa'] = _v

_SIRA = ['portfolyo', 'artistler', 'stiller', 'piercing', 'gecici-dovme', 'hakkimizda', 'hijyen', 'sss', 'bakim', 'iletisim', 'randevu']
# (title, H1) — sıra _SIRA ile aynı
IC = {
 'en': [('Tattoo Designs In Alanya | Medussa Tattoo Work','Our Tattoo Work In Alanya'),('Tattoo Artists In Alanya | Medussa Tattoo','Tattoo Artists In Alanya'),('Tattoo Styles In Alanya: Realism, Fine Line, Cover-Up','Tattoo Styles In Alanya'),('Piercing Alanya | Ear, Nose & Body | Medussa Tattoo','Piercing In Alanya'),('Temporary Tattoo In Alanya | Medussa Tattoo','Temporary Tattoo In Alanya'),('About Medussa Tattoo | Tattoo Studio In Alanya','About Medussa Tattoo Alanya'),('Tattoo Hygiene In Alanya | Medussa Tattoo','Tattoo Hygiene And Safety'),('Tattoo In Alanya: Questions & Answers | Medussa','Tattoo Questions Answered'),('Tattoo Aftercare Guide | Medussa Tattoo Alanya','Tattoo Aftercare Guide'),('Contact Medussa Tattoo Studio In Alanya','Contact Our Tattoo Studio In Alanya'),('Book A Tattoo In Alanya | Medussa Tattoo','Book A Tattoo In Alanya')],
 'sv': [('Tatueringsmotiv I Alanya | Medussa Tattoo','Våra Tatueringar I Alanya'),('Tatuerare I Alanya | Medussa Tattoo','Tatuerare I Alanya'),('Tatueringsstilar I Alanya: Realism, Fine Line, Cover-Up','Tatueringsstilar I Alanya'),('Piercing Alanya | Öra, Näsa & Kropp | Medussa Tattoo','Piercing I Alanya'),('Tillfällig Tatuering I Alanya | Medussa Tattoo','Tillfällig Tatuering I Alanya'),('Om Medussa Tattoo | Tatueringsstudio I Alanya','Om Medussa Tattoo Alanya'),('Hygien Vid Tatuering I Alanya | Medussa Tattoo','Hygien Och Säkerhet Vid Tatuering'),('Tatuering I Alanya: Frågor Och Svar | Medussa','Svar På Frågor Om Tatuering'),('Skötselråd Efter Tatuering | Medussa Tattoo Alanya','Skötselråd Efter Tatuering'),('Kontakta Medussa Tattoo Studio I Alanya','Kontakta Vår Tatueringsstudio I Alanya'),('Boka Tatuering I Alanya | Medussa Tattoo','Boka Tatuering I Alanya')],
 'no': [('Tatoveringsmotiver I Alanya | Medussa Tattoo','Våre Tatoveringer I Alanya'),('Tatovører I Alanya | Medussa Tattoo','Tatovører I Alanya'),('Tatoveringsstiler I Alanya: Realisme, Fine Line','Tatoveringsstiler I Alanya'),('Piercing Alanya | Øre, Nese & Kropp | Medussa Tattoo','Piercing I Alanya'),('Midlertidig Tatovering I Alanya | Medussa Tattoo','Midlertidig Tatovering I Alanya'),('Om Medussa Tattoo | Tatoveringsstudio I Alanya','Om Medussa Tattoo Alanya'),('Hygiene Ved Tatovering I Alanya | Medussa Tattoo','Hygiene Og Sikkerhet Ved Tatovering'),('Tatovering I Alanya: Spørsmål Og Svar | Medussa','Svar På Spørsmål Om Tatovering'),('Etterbehandling Av Tatovering | Medussa Tattoo Alanya','Etterbehandling Av Tatovering'),('Kontakt Medussa Tattoo Studio I Alanya','Kontakt Vårt Tatoveringsstudio I Alanya'),('Bestill Tatovering I Alanya | Medussa Tattoo','Bestill Tatovering I Alanya')],
 'da': [('Tatoveringsmotiver I Alanya | Medussa Tattoo','Vores Tatoveringer I Alanya'),('Tatovører I Alanya | Medussa Tattoo','Tatovører I Alanya'),('Tatoveringsstile I Alanya: Realisme, Fine Line','Tatoveringsstile I Alanya'),('Piercing Alanya | Øre, Næse & Krop | Medussa Tattoo','Piercing I Alanya'),('Midlertidig Tatovering I Alanya | Medussa Tattoo','Midlertidig Tatovering I Alanya'),('Om Medussa Tattoo | Tatoveringsstudie I Alanya','Om Medussa Tattoo Alanya'),('Hygiejne Ved Tatovering I Alanya | Medussa Tattoo','Hygiejne Og Sikkerhed Ved Tatovering'),('Tatovering I Alanya: Spørgsmål Og Svar | Medussa','Svar På Spørgsmål Om Tatovering'),('Efterbehandling Af Tatovering | Medussa Tattoo Alanya','Efterbehandling Af Tatovering'),('Kontakt Medussa Tattoo Studie I Alanya','Kontakt Vores Tatoveringsstudie I Alanya'),('Book Tatovering I Alanya | Medussa Tattoo','Book Tatovering I Alanya')],
 'fi': [('Tatuointimallit Alanyassa | Medussa Tattoo','Tatuointityömme Alanyassa'),('Tatuoijat Alanyassa | Medussa Tattoo','Tatuoijat Alanyassa'),('Tatuointityylit Alanyassa: Realismi, Fine Line','Tatuointityylit Alanyassa'),('Lävistys Alanya | Korva, Nenä & Keho | Medussa Tattoo','Lävistykset Alanyassa'),('Väliaikainen Tatuointi Alanyassa | Medussa Tattoo','Väliaikainen Tatuointi Alanyassa'),('Medussa Tattoo | Tatuointistudio Alanyassa','Tietoa Medussa Tattoo Alanyasta'),('Tatuoinnin Hygienia Alanyassa | Medussa Tattoo','Tatuoinnin Hygienia Ja Turvallisuus'),('Tatuointi Alanyassa: Kysymykset Ja Vastaukset','Vastauksia Tatuointikysymyksiin'),('Tatuoinnin Hoito-Ohje | Medussa Tattoo Alanya','Tatuoinnin Hoito-Ohje'),('Ota Yhteyttä: Medussa Tattoo Studio Alanyassa','Ota Yhteyttä Tatuointistudioomme Alanyassa'),('Varaa Tatuointi Alanyassa | Medussa Tattoo','Varaa Tatuointi Alanyassa')],
 'ru': [('Эскизы Тату В Аланье | Работы Medussa Tattoo','Наши Тату В Аланье'),('Тату-Мастера В Аланье | Medussa Tattoo','Тату-Мастера В Аланье'),('Стили Тату В Аланье: Реализм, Fine Line, Перекрытие','Стили Тату В Аланье'),('Пирсинг Аланья | Уши, Нос И Тело | Medussa Tattoo','Пирсинг В Аланье'),('Временная Тату В Аланье | Medussa Tattoo','Временная Тату В Аланье'),('О Medussa Tattoo | Тату-Салон В Аланье','О Салоне Medussa Tattoo В Аланье'),('Гигиена Тату В Аланье | Medussa Tattoo','Гигиена И Безопасность Тату'),('Тату В Аланье: Вопросы И Ответы | Medussa','Ответы На Вопросы О Тату'),('Уход За Тату: Памятка | Medussa Tattoo Аланья','Уход За Тату'),('Контакты Тату-Салона Medussa В Аланье','Свяжитесь С Нашим Тату-Салоном В Аланье'),('Записаться На Тату В Аланье | Medussa Tattoo','Записаться На Тату В Аланье')],
 'de': [('Tattoo Motive Und Arbeiten | Medussa Tattoo Alanya','Tattoo Motive Aus Unserem Studio In Alanya'),('Unsere Tätowierer In Alanya | Medussa Tattoo','Unsere Tätowierer In Alanya'),('Tattoo Stile: Fine Line Bis Realismus | Medussa Alanya','Tattoo Stile In Unserem Studio In Alanya'),('Piercing In Alanya: Ohr, Gesicht, Körper | Medussa','Piercing In Alanya'),('Temporäres Tattoo Alanya: 1–2 Wochen | Medussa','Temporäres Tattoo In Alanya'),('Tattoo Studio Alanya Seit 2002 | Über Medussa','Über Medussa Tattoo In Alanya'),('Tattoo Hygiene Und Sterilisation | Medussa Alanya','Hygiene Und Sicherheit In Unserem Tattoo Studio'),('Tattoo In Der Türkei: Häufige Fragen | Medussa','Häufige Fragen Zum Tattoo In Der Türkei'),('Tattoo Pflege Bei Sonne Und Meer | Medussa Alanya','Tattoo Pflege: So Heilt Es Auch Im Urlaub Gut'),('Medussa Tattoo Alanya: Adresse Und Öffnungszeiten','Kontakt Und Anfahrt: Tattoo Studio In Alanya'),('Tattoo Termin In Alanya Buchen | Medussa Tattoo','Tattoo Termin In Alanya Buchen')],
 'pl': [('Wzory Tatuaży W Alanyi | Prace Medussa Tattoo','Nasze Tatuaże W Alanyi'),('Tatuażyści W Alanyi | Medussa Tattoo','Tatuażyści W Alanyi'),('Style Tatuażu W Alanyi: Realizm, Fine Line, Cover-Up','Style Tatuażu W Alanyi'),('Piercing Alanya | Ucho, Nos I Ciało | Medussa Tattoo','Piercing W Alanyi'),('Tatuaż Tymczasowy W Alanyi | Medussa Tattoo','Tatuaż Tymczasowy W Alanyi'),('O Medussa Tattoo | Studio Tatuażu W Alanyi','O Medussa Tattoo W Alanyi'),('Higiena Tatuażu W Alanyi | Medussa Tattoo','Higiena I Bezpieczeństwo Tatuażu'),('Tatuaż W Alanyi: Pytania I Odpowiedzi | Medussa','Odpowiedzi Na Pytania O Tatuaż'),('Pielęgnacja Tatuażu: Poradnik | Medussa Tattoo','Pielęgnacja Tatuażu'),('Kontakt Ze Studiem Medussa Tattoo W Alanyi','Skontaktuj Się Z Naszym Studiem W Alanyi'),('Umów Tatuaż W Alanyi | Medussa Tattoo','Umów Tatuaż W Alanyi')],
}
H1_IC = {}
for _d, _l in IC.items():
    assert len(_l) == len(_SIRA), _d
    for _ad, (_t, _h) in zip(_SIRA, _l):
        META[_d][_ad] = (_t, META[_d][_ad][1])
        H1_IC.setdefault(_d, {})[_ad] = _h

# Ana sayfa: görünen H1 ve iki anahtar kelimeli H2
ANA_H = {
 'tr': ('Alanya Dövme Stüdyosu', "Alanya'da Yaptığımız Dövme Stilleri", "Alanya'daki Dövme İşlerimiz"),
 'en': ('Tattoo Studio In Alanya', 'Tattoo Styles We Do In Alanya', 'Our Tattoo Work In Alanya'),
 'sv': ('Tatueringsstudio I Alanya', 'Tatueringsstilar Vi Gör I Alanya', 'Våra Tatueringar I Alanya'),
 'no': ('Tatoveringsstudio I Alanya', 'Tatoveringsstiler Vi Lager I Alanya', 'Våre Tatoveringer I Alanya'),
 'da': ('Tatoveringsstudie I Alanya', 'Tatoveringsstile Vi Laver I Alanya', 'Vores Tatoveringer I Alanya'),
 'fi': ('Tatuointistudio Alanyassa', 'Tatuointityylit, Joita Teemme Alanyassa', 'Tatuointityömme Alanyassa'),
 'ru': ('Тату-Салон В Аланье', 'Стили Тату, Которые Мы Делаем В Аланье', 'Наши Тату-Работы В Аланье'),
 'de': ('Tattoo Studio In Alanya', 'Tattoo Stile, Die Wir In Alanya Stechen', 'Unsere Tattoo Arbeiten In Alanya'),
 'pl': ('Studio Tatuażu W Alanyi', 'Style Tatuażu, Które Robimy W Alanyi', 'Nasze Tatuaże W Alanyi'),
}
HIZMET = {
 'tr': ['Dövme', 'Piercing', 'Dövme Kapatma', 'Dövme Rötuşu'], 'en': ['Tattoo', 'Piercing', 'Tattoo Cover-Up', 'Tattoo Touch-Up'],
 'sv': ['Tatuering', 'Piercing', 'Cover-Up', 'Uppfräschning Av Tatuering'], 'no': ['Tatovering', 'Piercing', 'Cover-Up', 'Oppfriskning Av Tatovering'],
 'da': ['Tatovering', 'Piercing', 'Cover-Up', 'Opfriskning Af Tatovering'], 'fi': ['Tatuointi', 'Lävistys', 'Peittotatuointi', 'Tatuoinnin Korjaus'],
 'ru': ['Тату', 'Пирсинг', 'Перекрытие Тату', 'Коррекция Тату'], 'de': ['Tattoo', 'Piercing', 'Cover-Up', 'Tattoo Nachstechen'],
 'pl': ['Tatuaż', 'Piercing', 'Cover Up', 'Poprawka Tatuażu'],
}

# gorunmez h1 — sayfanin gercek konusu, her dilde ana sorgu
H1 = {
 'tr': {'anasayfa':'Alanya Dövmeci — Medussa Tattoo Stüdyosu', 'sss':'Sık Sorulan Sorular', 'bakim':'Bakım Rehberi', 'piercing':'Alanya Piercing', 'stiller':'Dövme Stilleri', 'gecici-dovme':'Geçici Dövme', 'artistler':'Artistlerimiz', 'iletisim':'İletişim'},
 'en': {'anasayfa':'Tattoo Alanya — Medussa Tattoo Studio', 'sss':'Tattoo FAQ', 'bakim':'Tattoo Aftercare Guide', 'piercing':'Piercing in Alanya', 'stiller':'Tattoo Styles', 'gecici-dovme':'Temporary Tattoo', 'artistler':'Our Artists', 'iletisim':'Contact'},
 'de': {'anasayfa':'Tattoo Alanya — Medussa Tattoo Studio', 'sss':'Häufige Fragen', 'bakim':'Tattoo-Pflegeanleitung', 'piercing':'Piercing in Alanya', 'stiller':'Tattoo-Stile', 'gecici-dovme':'Temporäres Tattoo', 'artistler':'Unsere Tätowierer', 'iletisim':'Kontakt'},
 'ru': {'anasayfa':'Тату Аланья — тату-салон Medussa Tattoo', 'sss':'Частые вопросы', 'bakim':'Уход за тату', 'piercing':'Пирсинг в Аланье', 'stiller':'Стили тату', 'gecici-dovme':'Временная тату', 'artistler':'Наши мастера', 'iletisim':'Контакты'},
 'sv': {'anasayfa':'Tatuering Alanya — Medussa Tattoo Studio', 'sss':'Vanliga Frågor', 'bakim':'Eftervård för Tatuering', 'piercing':'Piercing i Alanya', 'stiller':'Tatueringsstilar', 'gecici-dovme':'Temporär Tatuering', 'artistler':'Våra Artister', 'iletisim':'Kontakt'},
 'no': {'anasayfa':'Tatovering Alanya — Medussa Tattoo Studio', 'sss':'Ofte Stilte Spørsmål', 'bakim':'Ettervern for Tatovering', 'piercing':'Piercing i Alanya', 'stiller':'Tatoveringsstiler', 'gecici-dovme':'Midlertidig Tatovering', 'artistler':'Våre Artister', 'iletisim':'Kontakt'},
 'da': {'anasayfa':'Tatovering Alanya — Medussa Tattoo Studio', 'sss':'Ofte Stillede Spørgsmål', 'bakim':'Eftervejledning til Tatovering', 'piercing':'Piercing i Alanya', 'stiller':'Tatoveringsstilarter', 'gecici-dovme':'Midlertidig Tatovering', 'artistler':'Vores Artister', 'iletisim':'Kontakt'},
 'fi': {'anasayfa':'Tatuointi Alanya — Medussa Tattoo Studio', 'sss':'Usein Kysytyt Kysymykset', 'bakim':'Tatuoinnin Jälkihoito', 'piercing':'Lävistykset Alanyassa', 'stiller':'Tatuointityylit', 'gecici-dovme':'Väliaikainen Tatuointi', 'artistler':'Artistimme', 'iletisim':'Yhteystiedot'},
 'pl': {'anasayfa':'Tatuaż Alanya — Studio Medussa Tattoo', 'sss':'Najczęstsze Pytania', 'bakim':'Pielęgnacja Tatuażu', 'piercing':'Piercing w Alanyi', 'stiller':'Style Tatuażu', 'gecici-dovme':'Tatuaż Tymczasowy', 'artistler':'Nasi Artyści', 'iletisim':'Kontakt'},
}


def _url(d, sayfa):
    """Canonical adres. Türkçe kökte, digerleri /xx/ altinda. Ana sayfa "/" ve "/xx/"."""
    return '%s/%s%s' % (ALAN, '' if d == 'tr' else d + '/', '' if sayfa == 'anasayfa.html' else sayfa)


def _jsonld(d):
    """TattooParlor. Kendi puanımız yazılmaz (Google göstermez). Çalışma saati yazılmaz:
    sayfada yalnız yaz saati var, kış saati teyit edilmedi."""
    return {
      "@context": "https://schema.org",
      "@type": "TattooParlor",
      "@id": ALAN + "/#studyo",
      "name": "Medussa Tattoo Alanya",
      "url": _url(d, 'anasayfa.html'),
      "image": ALAN + "/foto/og-medussa-tattoo-alanya.jpg",
      "logo": ALAN + "/foto/medussa-tattoo-logo.png",
      "foundingDate": "2002",
      "priceRange": "$$",
      "currenciesAccepted": "TRY, EUR",
      "paymentAccepted": "Nakit, Kredi Kartı, Havale",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Şekerhane Mahallesi, Müftüler Sokak No: 9/1",
        "addressLocality": "Alanya",
        "addressRegion": "Antalya",
        "postalCode": "07400",
        "addressCountry": "TR"
      },
      "areaServed": [{"@type": "City", "name": "Alanya"},
                     {"@type": "AdministrativeArea", "name": "Antalya"}],
      "sameAs": ["https://www.instagram.com/medussatattooalanya/"],
      "knowsLanguage": [YEREL[k][0] for k in DIL],
      "telephone": "+905333608956",
      "geo": {"@type": "GeoCoordinates", "latitude": 36.5416787, "longitude": 31.9986397},
      "hasMap": "https://www.google.com/maps/search/?api=1&query=Medussa+Tattoo+Alanya&query_place_id=ChIJxUszy3CY3BQRp5Zh-h6ioTs",
      "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in HIZMET[d]]
    }


def _kirinti(d, sayfa):
    ad = sayfa.replace('.html', '')
    son = H1_IC.get(d, {}).get(ad) or H1[d].get(ad) or META[d][ad][0].split('|')[0].strip()
    ev = {'tr':'Ana Sayfa','en':'Home','sv':'Hem','no':'Hjem','da':'Forside','fi':'Etusivu','ru':'Главная','de':'Startseite','pl':'Strona Główna'}[d]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": ev, "item": _url(d, 'anasayfa.html')},
        {"@type": "ListItem", "position": 2, "name": son, "item": _url(d, sayfa)}]}


def _bas(d, sayfa):
    """Bir sayfanin head blogu."""
    ad = sayfa.replace('.html', '')
    baslik, aciklama = META[d][ad]
    hl, loc = YEREL[d]
    u = _url(d, sayfa)
    on = '' if d == 'tr' else '../'          # dil klasorlerinden bir ust

    kural = ('noindex, nofollow' if HAZIRLIK else
             'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1')
    p = ['<title>%s</title>' % baslik,
         '<meta name="description" content="%s">' % aciklama,
         '<meta name="robots" content="%s">' % kural,
         '<link rel="canonical" href="%s">' % u]

    # hreflang kumesi — her sayfa kendisi dahil 9 dili ve x-default'u gosterir
    for k in DIL:
        p.append('<link rel="alternate" hreflang="%s" href="%s">' % (YEREL[k][0], _url(k, sayfa)))
    p.append('<link rel="alternate" hreflang="x-default" href="%s">' % _url('en', sayfa))

    p += ['<meta property="og:type" content="website">',
          '<meta property="og:site_name" content="Medussa Tattoo Alanya">',
          '<meta property="og:locale" content="%s">' % loc,
          '<meta property="og:title" content="%s">' % baslik,
          '<meta property="og:description" content="%s">' % aciklama,
          '<meta property="og:url" content="%s">' % u,
          '<meta property="og:image" content="%s/foto/og-medussa-tattoo-alanya.jpg">' % ALAN,
          '<meta property="og:image:width" content="1200">',
          '<meta property="og:image:height" content="630">',
          '<meta property="og:image:alt" content="%s">' % baslik]
    for k in DIL:
        if k != d:
            p.append('<meta property="og:locale:alternate" content="%s">' % YEREL[k][1])
    p += ['<meta name="twitter:card" content="summary_large_image">',
          '<meta name="twitter:title" content="%s">' % baslik,
          '<meta name="twitter:description" content="%s">' % aciklama,
          '<meta name="twitter:image" content="%s/foto/og-medussa-tattoo-alanya.jpg">' % ALAN,
          '<meta name="theme-color" content="#5313AE">',
          '<link rel="icon" href="%sfoto/favicon-32.png" sizes="32x32" type="image/png">' % on,
          '<link rel="icon" href="%sfoto/favicon-192.png" sizes="192x192" type="image/png">' % on,
          '<link rel="apple-touch-icon" href="%sfoto/apple-touch-icon.png">' % on,
          '<link rel="manifest" href="%ssite.webmanifest">' % on,
          '<script type="application/ld+json">%s</script>'
          % json.dumps(_jsonld(d), ensure_ascii=False, separators=(',', ':'))]
    if sayfa != 'anasayfa.html':
        p.append('<script type="application/ld+json">%s</script>'
                 % json.dumps(_kirinti(d, sayfa), ensure_ascii=False, separators=(',', ':')))
    return '\n'.join(p)


# head icinde bizim yazdigimiz blogu isaretle: her calismada yenisiyle degissin
AC, KAP = '<!-- SEO:BAS -->', '<!-- SEO:SON -->'


def govde(s, d, sayfa):
    """Gövdede yapılan her şey tekrar çalıştırmaya dayanıklıdır (ceviri.py Türkçe çıktıyı kopyalar)."""
    ad = sayfa.replace('.html', '')
    if ad == 'anasayfa':
        s = re.sub(r'\n?<h1 class="seo-h1">[^<]*</h1>', '', s)
        h1, h2a, h2b = ANA_H[d]
        for desen, metin in ((r'(<h1 class="sl-h1">)[^<]*(</h1>)', h1), (r'(<h2 data-seo="stil">)[^<]*(</h2>)', h2a),
                             (r'(<h2 data-seo="isler">)[^<]*(</h2>)', h2b)):
            s, n = re.subn(desen, lambda m, t=metin: m.group(1) + t + m.group(2), s)
            assert n == 1, (d, desen, n)
    elif ad in H1_IC.get(d, {}):
        s, n = re.subn(r'<h1>[^<]*</h1>', lambda m: '<h1>%s</h1>' % H1_IC[d][ad].replace('&', '&amp;'), s, count=1)
        assert n == 1, (d, ad)

    # Ana sayfa bağlantıları "/" ve "/xx/" olur.
    ev = '/' if d == 'tr' else '/%s/' % d
    s = re.sub(r'href="(?:/(?:(?:en|sv|no|da|fi|ru|de|pl)/)?|(?:\.\./)?anasayfa\.html)(#[^"]*)?"(?![^<>]*data-kod)',
               lambda m: 'href="%s%s"' % (ev, m.group(1) or ''), s)

    # Dil menüsü gerçek bağlantı.
    def dil_bag(m):
        k, ic = m.group(1), m.group(2)
        if ad == 'anasayfa':
            h = '/' if k == 'tr' else '/%s/' % k
        else:
            h = ('' if d == 'tr' else '../') + ('' if k == 'tr' else k + '/') + sayfa
        return '<a href="%s" hreflang="%s" data-kod="%s"%s>%s</a>' % (
            h, YEREL[k][0], k, ' aria-current="true"' if k == d else '', ic)

    a = s.find('id="langList"')
    if a > -1:
        b = s.find('</div>', a)
        menu = re.sub(r'<(?:button type="button"|a href="[^"]*" hreflang="[^"]*") data-kod="(\w\w)"(?: aria-current="true")?>(.*?)</(?:button|a)>',
                      dil_bag, s[a:b], flags=re.S)
        s = s[:a] + menu + s[b:]
        s = re.sub(r'(<span id="langKod">)\w\w(</span>)', lambda m: m.group(1) + d.upper() + m.group(2), s)
    return s


def yaz(d, sayfa):
    yol = os.path.join(KOK, '' if d == 'tr' else d, sayfa)
    if not os.path.exists(yol):
        return False
    s = io.open(yol, encoding='utf-8').read()
    blok = '%s\n%s\n%s' % (AC, _bas(d, sayfa), KAP)

    if AC in s:                                   # eskisini degistir
        s = re.sub(re.escape(AC) + r'.*?' + re.escape(KAP), lambda m: blok, s, flags=re.S)
    else:
        # mevcut title/description/favicon satirlarini blok devraliyor, onlari at
        s = re.sub(r'[ \t]*<title>.*?</title>\n?', '', s, flags=re.S, count=1)
        s = re.sub(r'[ \t]*<meta\s+name="description"[^>]*>\n?', '', s)
        s = re.sub(r'[ \t]*<link\s+rel="(?:shortcut )?icon"[^>]*>\n?', '', s)
        s = s.replace('</head>', blok + '\n</head>', 1)

    s = govde(s, d, sayfa)

    io.open(yol, 'w', encoding='utf-8').write(s)
    return True


def sitemap():
    """hreflang alternatifli sitemap — her URL kendi kumesini tasir."""
    p = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemap.org/schemas/sitemap/0.9"'.replace('sitemap.org', 'sitemaps.org'),
         '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    oncelik = {'anasayfa.html': '1.0', 'portfolyo.html': '0.9', 'randevu.html': '0.9',
               'hijyen.html': '0.8', 'hakkimizda.html': '0.7',
               # 24.12: SSS arama hacmini doğrudan karşılıyor ("alanya dövme
               # fiyatları" 20/ay) — hakkımızdan yüksek. Bakım rehberi işlem
               # sonrası okunur, aramadan az gelir.
               'sss.html': '0.8', 'bakim.html': '0.6',
               # 24.12: piercing Ahrefs'te 60+10/ay ile ana sayfadan sonra
               # en çok aranan; stiller uzun kuyruk; geçici dövme 10/ay.
               'piercing.html': '0.9', 'stiller.html': '0.8',
               'gecici-dovme.html': '0.7',
               # 24.12: iletişim yerel aramada ve Google işletme
               # profilinde karşılık buluyor; artistler uzun kuyruk.
               'artistler.html': '0.7', 'iletisim.html': '0.8'}
    for sayfa in SAYFA:
        for d in DIL:
            if not os.path.exists(os.path.join(KOK, '' if d == 'tr' else d, sayfa)):
                continue
            p.append('  <url>')
            p.append('    <loc>%s</loc>' % _url(d, sayfa))
            for k in DIL:
                p.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>'
                         % (YEREL[k][0], _url(k, sayfa)))
            p.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>'
                     % _url('en', sayfa))
            p.append('    <changefreq>weekly</changefreq>')
            p.append('    <priority>%s</priority>' % oncelik[sayfa])
            p.append('  </url>')
    p.append('</urlset>')
    io.open(os.path.join(KOK, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(p) + '\n')


def robots():
    if HAZIRLIK:
        g = ('# HAZIRLIK KOPYASI — bu site medussatattoo.com degil.\n'
             '# Yayina gecince seo.py icindeki HAZIRLIK = False yapilir.\n'
             'User-agent: *\n'
             'Disallow: /\n')
    else:
        g = ('User-agent: *\n'
             'Allow: /\n'
             'Disallow: /panel/\n'
             'Disallow: /form.html\n'
             'Disallow: /index.html\n'     # ic onizleme sayfasi, musteriye acik degil
             # 24.12: boru hatti ve test betikleri yedek icin depoya kondu.
             # Gizli bir sey yok ama arama sonuclarinda gorunmemeliler.
             'Disallow: /veri/\n'
             'Disallow: /test/\n'
             # Enis gorusme formu: musteriye acik degil, yalniz linki olan acar.
             # Sayfanin kendisinde de noindex var; bu ikinci bir kemer.
             'Disallow: /form/\n'
             '\n'
             'Sitemap: %s/sitemap.xml\n' % ALAN)
    io.open(os.path.join(KOK, 'robots.txt'), 'w', encoding='utf-8').write(g)


def manifest():
    io.open(os.path.join(KOK, 'site.webmanifest'), 'w', encoding='utf-8').write(
        json.dumps({
            "name": "Medussa Tattoo Alanya",
            "short_name": "Medussa",
            "start_url": "/",
            "display": "standalone",
            "background_color": "#FFFFFF",
            "theme_color": "#5313AE",
            "icons": [
                {"src": "/foto/favicon-192.png", "sizes": "192x192", "type": "image/png"},
                {"src": "/foto/favicon-512.png", "sizes": "512x512", "type": "image/png",
                 "purpose": "any maskable"}
            ]
        }, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    n = 0
    for d in DIL:
        for sayfa in SAYFA:
            if yaz(d, sayfa):
                n += 1
    sitemap(); robots(); manifest()
    print('%d sayfaya SEO başlığı yazıldı · sitemap.xml, robots.txt, site.webmanifest üretildi' % n)
