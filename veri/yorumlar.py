# -*- coding: utf-8 -*-
"""
MEDUSSA TATTOO — Google yorumlari (kaynak dosya)
Cekilme: 23.12.2026 · Google Haritalar · MEDUSSA TATTOO AND PIERCING STUDIO ALANYA
Profil: 4,7 / 119 yorum · 77'si metinli, 42'si yalniz puan.

Her kayit:  ad, puan, tarih, sira (siralama anahtari), dil (orijinal dil kodu),
            o  = musterinin kendi yazdigi metin (orijinal, degistirilmemis)
            tr = Turkce
            en = Ingilizce
Yorumlar filtrelenmez: dusuk puanlilar da listededir.
"""

TOPLAM_YORUM = 119
ORTALAMA     = "4,7"
CEKILME      = "23 Aralık 2026"

# dil kodu -> (Turkce ad, Ingilizce ad, Turkce ayrilma hali)
# TDK: dil adlarina gelen ekler kesme isaretiyle AYRILMAZ -> "Ingilizceden"
DILLER = {
    "tr": ("Türkçe",     "Turkish",   "Türkçeden"),
    "en": ("İngilizce",  "English",   "İngilizceden"),
    "de": ("Almanca",    "German",    "Almancadan"),
    "nl": ("Felemenkçe", "Dutch",     "Felemenkçeden"),
    "ru": ("Rusça",      "Russian",   "Rusçadan"),
    "da": ("Danca",      "Danish",    "Dancadan"),
    "no": ("Norveççe",   "Norwegian", "Norveççeden"),
    "sv": ("İsveççe",    "Swedish",   "İsveççeden"),
    "pl": ("Lehçe",      "Polish",    "Lehçeden"),
    "cs": ("Çekçe",      "Czech",     "Çekçeden"),
    "uk": ("Ukraynaca",  "Ukrainian", "Ukraynacadan"),
}

Y = [
 dict(ad="Nazli Hannan", puan=5, tarih="Ağustos 2026", sira=202608, dil="tr",
   o="Türkiye'ye her geldiğimde uğradığım ve gönül rahatlığıyla tercih ettiğim bir stüdyo. Yaptıkları iş gerçekten çok kaliteli, ilgileri, samimiyetleri ve müşteri memnuniyetine verdikleri önem ayrı bir seviyede. Her seferinde aynı özen ve profesyonellikle karşılanmak çok güzel. Kesinlikle tavsiye ediyorum.",
   tr="Türkiye'ye her geldiğimde uğradığım ve gönül rahatlığıyla tercih ettiğim bir stüdyo. Yaptıkları iş gerçekten çok kaliteli, ilgileri, samimiyetleri ve müşteri memnuniyetine verdikleri önem ayrı bir seviyede. Her seferinde aynı özen ve profesyonellikle karşılanmak çok güzel. Kesinlikle tavsiye ediyorum.",
   en="A studio I visit every time I'm in Turkey and always choose with complete confidence. The quality of their work is truly amazing, and their approach to customer service, friendliness, and attention to detail really stands out. It's great to receive the same level of care and professionalism every time. Highly recommended!"),

 dict(ad="Rana Cezirioğlu", puan=5, tarih="Haziran 2026", sira=202606, dil="tr",
   o="Gerçekten hem işçilik, hem ortam, hem de ilgi alaka olarak aşırı kaliteli bir yer. Dövme olsun piercing olsun her şey profesyonelce yapılıyor. Hijyen konusunda da çok dikkatli olunması ekstra güven veriyor. Teşekürler.",
   tr="Gerçekten hem işçilik, hem ortam, hem de ilgi alaka olarak aşırı kaliteli bir yer. Dövme olsun piercing olsun her şey profesyonelce yapılıyor. Hijyen konusunda da çok dikkatli olunması ekstra güven veriyor. Teşekürler.",
   en="A seriously high-quality place — the craftsmanship, the atmosphere and the attention you get. Tattoo or piercing, everything is done professionally. The care they take with hygiene gives extra confidence. Thank you."),

 dict(ad="Rachel Watts", puan=5, tarih="Kasım 2026", sira=202611, dil="en",
   o="Incredible tattoo experience. The shop is clean and well decorated, and the artist I had is WONDERFUL! So pleased with my souvenir ink!!",
   tr="İnanılmaz bir dövme deneyimi. Stüdyo temiz ve güzel döşenmiş, bana bakan artist ise HARİKA! Hatıra dövmemden çok memnunum!!",
   en="Incredible tattoo experience. The shop is clean and well decorated, and the artist I had is WONDERFUL! So pleased with my souvenir ink!!"),

 dict(ad="Mario F", puan=5, tarih="Ekim 2026", sira=202610, dil="de",
   o="Sehr schön, Studio ist Top.",
   tr="Çok güzel, stüdyo birinci sınıf.",
   en="Very nice — the studio is top class."),

 dict(ad="Ashley p", puan=5, tarih="Ekim 2026", sira=202610, dil="en",
   o="Very happy with the result :)",
   tr="Sonuçtan çok memnunum :)",
   en="Very happy with the result :)"),

 dict(ad="Charifa Cezirioğlu", puan=5, tarih="Ekim 2026", sira=202610, dil="en",
   o="Perfect and clean work. I recommend this place if you want to get a tattoo in Alanya. Thank you Medussa tattoo studio. See you next time..",
   tr="Kusursuz ve temiz bir iş. Alanya'da dövme yaptırmak isteyene burayı tavsiye ederim. Teşekkürler Medussa Tattoo. Bir dahaki sefere görüşmek üzere..",
   en="Perfect and clean work. I recommend this place if you want to get a tattoo in Alanya. Thank you Medussa tattoo studio. See you next time.."),

 dict(ad="Moniek Blankestijn", puan=5, tarih="Eylül 2026", sira=202609, dil="nl",
   o="Mijn dochter en ik hebben beiden fineline tattoo's laten zetten door Karina. Wat zijn ze mooi en strak en wat een lieve vrouw is Karina! Absolute aanrader als je weg wilt van de schreeuwerige toeristenshops.",
   tr="Kızım ve ben, ikimiz de Karina'ya ince çizgi dövme yaptırdık. Ne kadar güzel ve temiz çıktılar, Karina da ne tatlı bir insan! Gürültülü turist dükkânlarından uzaklaşmak isteyene kesinlikle tavsiye ederim.",
   en="My daughter and I both had fineline tattoos done by Karina. They're so beautiful and crisp, and what a lovely woman Karina is! An absolute recommendation if you want to get away from the loud tourist shops."),

 dict(ad="Camilla Svärd", puan=5, tarih="Eylül 2026", sira=202609, dil="sv",
   o="", tr="", en=""),

 dict(ad="Pil Wittendorff Thomasen", puan=5, tarih="Temmuz 2026", sira=202607, dil="en",
   o="So professional staff. My tattoo artist Karina was amazing, she made me laugh and made me feel comfortable! I also got a nipple piercing from Ümit and he was kind, sweet and fast. I can absolutely recommend this place!",
   tr="Çok profesyonel bir ekip. Artistim Karina harikaydı, beni güldürdü ve rahat hissettirdi! Ümit'ten de piercing yaptırdım; nazik, tatlı ve hızlıydı. Burayı gönül rahatlığıyla tavsiye ederim!",
   en="So professional staff. My tattoo artist Karina was amazing, she made me laugh and made me feel comfortable! I also got a nipple piercing from Ümit and he was kind, sweet and fast. I can absolutely recommend this place!"),

 dict(ad="Olga Vasilenko", puan=5, tarih="Temmuz 2026", sira=202607, dil="ru",
   o="Замечательная и уютная студия! Очень доброжелательные мастера и администраторы. Всё на высшем уровне, чисто и стерильно. Хочу отметить мастера Дарью, она настоящий профессионал в своей сфере.",
   tr="Harika ve sıcak bir stüdyo! Artistler ve resepsiyon çok güler yüzlü. Her şey birinci sınıf, temiz ve steril. Özellikle Daria'yı ayırmak isterim, işinin gerçek bir profesyoneli.",
   en="A wonderful, welcoming studio! Very friendly artists and reception staff. Everything is first class, clean and sterile. I'd especially like to mention Daria — a true professional in her field."),

 dict(ad="Anders Pedersen", puan=5, tarih="Temmuz 2026", sira=202607, dil="en",
   o="Service is perfect, results are amazing!",
   tr="Hizmet kusursuz, sonuçlar muhteşem!",
   en="Service is perfect, results are amazing!"),

 dict(ad="Frederikke Bibi", puan=5, tarih="Temmuz 2026", sira=202607, dil="da",
   o="Super god og rigtig professionelt og rent.",
   tr="Çok iyi, gerçekten profesyonel ve temiz.",
   en="Really good, truly professional and clean."),

 dict(ad="Emma Laerke", puan=5, tarih="Temmuz 2026", sira=202607, dil="da",
   o="De var mega søde og virkelig grundige.",
   tr="Çok tatlıydılar ve gerçekten titiz çalıştılar.",
   en="They were super sweet and really thorough."),

 dict(ad="Adrian Jamsen", puan=5, tarih="Temmuz 2026", sira=202607, dil="en",
   o="Really nice service and tattoo looks real good.",
   tr="Gerçekten güzel bir hizmet, dövme de çok iyi duruyor.",
   en="Really nice service and tattoo looks real good."),

 dict(ad="Marian Botezatu", puan=5, tarih="Temmuz 2026", sira=202607, dil="en",
   o="Very good staff and service. Everything is very organized and sterile.",
   tr="Çok iyi bir ekip ve hizmet. Her şey son derece düzenli ve steril.",
   en="Very good staff and service. Everything is very organized and sterile."),

 dict(ad="Laura Rasmussen", puan=5, tarih="Temmuz 2026", sira=202607, dil="da",
   o="Meget imødekomne, gode forslag og MEGET dygtige tatovører. Kan meget anbefales.",
   tr="Çok sıcakkanlılar, önerileri iyi ve ÇOK yetenekli artistler. Şiddetle tavsiye edilir.",
   en="Very welcoming, good suggestions and VERY skilled tattooists. Highly recommended."),

 dict(ad="Zuzana Kunčová", puan=5, tarih="Ağustos 2026", sira=202608, dil="cs",
   o="Potřebovala jsem jen vyměnit náušnici v tragusu. Pán mi pomohl najít správnou velikost a sterilně mi piercing nasadil. Studio je čisté a profesionální a ceny příznivé.",
   tr="Sadece tragus küpemi değiştirmem gerekiyordu. Beyefendi doğru ölçüyü bulmama yardım etti ve piercingi steril şekilde taktı. Stüdyo temiz ve profesyonel, fiyatlar da uygun.",
   en="I only needed to change the earring in my tragus. The gentleman helped me find the right size and fitted the piercing sterilely. The studio is clean and professional, and the prices are fair."),

 dict(ad="Naomi Hendriks", puan=5, tarih="Ağustos 2026", sira=202608, dil="nl",
   o="We zijn heel goed geholpen en het was heel schoon en mooi!",
   tr="Bize çok iyi yardımcı oldular, her yer çok temiz ve güzeldi!",
   en="We were helped really well and it was very clean and beautiful!"),

 dict(ad="Lennon Mark", puan=5, tarih="Ağustos 2026", sira=202608, dil="en",
   o="Nice shop and staff would recommend. Good pricing compared to most other countries.",
   tr="Güzel bir dükkân ve güzel bir ekip, tavsiye ederim. Çoğu ülkeye göre fiyatlar iyi.",
   en="Nice shop and staff would recommend. Good pricing compared to most other countries."),

 dict(ad="Chantal", puan=5, tarih="Haziran 2026", sira=202606, dil="nl",
   o="Hier geweest en door Karina getatoeëerd :) Ze heeft een handgeschreven tekst prachtig gezet en ze was ook super aardig! De shop was heel hygiënisch en heel steriel!! Ik raad deze shop zeker aan!",
   tr="Buraya gittim ve Karina bana dövme yaptı :) El yazısı bir metni muhteşem işledi, üstelik çok da tatlıydı! Dükkân son derece hijyenik ve sterildi!! Burayı kesinlikle tavsiye ederim!",
   en="Went here and got tattooed by Karina :) She did a handwritten text beautifully and she was super kind too! The shop was very hygienic and very sterile!! I definitely recommend this shop!"),

 dict(ad="эми микровейв", puan=5, tarih="2025", sira=202500, dil="ru",
   o="Светлая студия, всегда очень чисто, приезжаю уже третий год, каждый раз бью несколько татуировок. В этом году билась у двух мастериц — у Мили и Дарьи. Качество работы на высоте, это международный уровень, а цены значительно ниже, чем в Европе. И сами девушки замечательные, следят за состоянием клиента, часто спрашивают про самочувствие.",
   tr="Aydınlık bir stüdyo, her zaman çok temiz. Üçüncü yıldır geliyorum, her gelişimde birkaç dövme yaptırıyorum. Bu yıl iki artistle çalıştım — Milya ve Daria. İşin kalitesi çok yüksek, uluslararası seviyede; fiyatlar ise Avrupa'dan belirgin şekilde düşük. Kızların kendisi de harika, müşterinin durumunu takip ediyor, sık sık nasıl hissettiğini soruyorlar.",
   en="A bright studio, always very clean. This is my third year coming here, and each time I get several tattoos. This year I was with two artists — Milya and Daria. The quality of the work is excellent, international level, and the prices are considerably lower than in Europe. The girls themselves are wonderful too — they watch how the client is doing and often ask how you feel."),

 dict(ad="Kent Stenersen", puan=5, tarih="2025", sira=202500, dil="no",
   o="Veldig trygt, rent og gode artister. Veldig fornøyd som alltid hos Medussa tattoo.",
   tr="Çok güvenli, temiz ve iyi artistler. Medussa'da her zamanki gibi çok memnun kaldım.",
   en="Very safe, clean and good artists. Very satisfied as always at Medussa tattoo."),

 dict(ad="Daniel Larsen", puan=5, tarih="2025", sira=202500, dil="da",
   o="Har brugt Medussa tattoo op til flere gange og fået en mega god service, folk er flinke og har aldrig haft noget at klage over hvad angår de tatoveringer jeg har fået.",
   tr="Medussa'yı birkaç kez kullandım, her seferinde çok iyi hizmet aldım. İnsanlar kibar ve yaptırdığım dövmelerle ilgili şikâyet edecek hiçbir şeyim olmadı.",
   en="I've used Medussa tattoo several times and had really good service. The people are friendly and I've never had anything to complain about with the tattoos I've had."),

 dict(ad="Thea Øie Baumann", puan=5, tarih="2025", sira=202500, dil="en",
   o="Very nice place, good service, really nice people and great tattoo artist.",
   tr="Çok güzel bir yer, iyi hizmet, gerçekten hoş insanlar ve harika bir artist.",
   en="Very nice place, good service, really nice people and great tattoo artist."),

 dict(ad="Дарья Письменная", puan=5, tarih="2025", sira=202500, dil="ru",
   o="Спасибо большое за такую профессиональную работу всех мастеров студии! Очень хорошая студия! И отличный персонал! Цены доступнее, чем в Европе, а качество лучше!",
   tr="Stüdyodaki bütün artistlerin bu profesyonel işi için çok teşekkür ederim! Çok iyi bir stüdyo! Ekip de mükemmel! Fiyatlar Avrupa'dan uygun, kalite ise daha iyi!",
   en="Thank you so much for such professional work from all the artists in the studio! A very good studio! And excellent staff! The prices are more affordable than in Europe, and the quality is better!"),

 dict(ad="Виктория Писаренко", puan=5, tarih="2025", sira=202500, dil="ru",
   o="Супер мега замечательное место, очень приятные ребята, спасибо огромное коллективу и мастеру Дарья. Процветания и много клиентов.",
   tr="Süper, muhteşem bir yer, çok hoş insanlar; ekibe ve artist Daria'ya çok teşekkürler. Bol kazanç ve bol müşteri dilerim.",
   en="A super, wonderful place, very pleasant people — many thanks to the team and to Daria. Wishing you prosperity and lots of clients."),

 dict(ad="Malwina Duda", puan=5, tarih="2025", sira=202500, dil="pl",
   o="Serdecznie polecam to studio! A w szczególności pracę Kariny, która robi to z wielką pasją i przede wszystkim profesjonalnie. Wraz z mężem dziękujemy.",
   tr="Bu stüdyoyu içtenlikle tavsiye ediyorum! Özellikle Karina'nın işini — büyük bir tutkuyla ve her şeyden önce profesyonelce yapıyor. Eşimle birlikte teşekkür ederiz.",
   en="I warmly recommend this studio! And especially Karina's work — she does it with great passion and, above all, professionally. My husband and I thank you."),

 dict(ad="Daniel Heesen", puan=4, tarih="2025", sira=202500, dil="nl",
   o="Erg professioneel. Ze namen echt de tijd om niet alleen de tatoe te creëren, maar ook keer op keer aan te passen tot het naar wens was. We hadden twee verschillende tatoes te zetten. Voor elk kwam een andere artist die gespecialiseerd was in die discipline.",
   tr="Çok profesyoneller. Dövmeyi sadece yapmakla kalmadılar, istediğimiz gibi olana kadar tekrar tekrar düzelterek gerçekten zaman ayırdılar. İki farklı dövmemiz vardı. Her biri için o alanda uzmanlaşmış ayrı bir artist geldi.",
   en="Very professional. They really took the time not just to create the tattoo, but to adjust it again and again until it was right. We had two different tattoos done. For each one a different artist came, specialised in that discipline."),

 dict(ad="Mette", puan=5, tarih="2025", sira=202500, dil="da",
   o="Stille og rolig atmosfære. Flinke ansatte.",
   tr="Sakin ve huzurlu bir ortam. İyi çalışanlar.",
   en="Quiet, calm atmosphere. Good staff."),

 dict(ad="Katie", puan=5, tarih="2025", sira=202500, dil="uk",
   o="Все пройшло добре, мені сподобалось.",
   tr="Her şey yolunda gitti, beğendim.",
   en="Everything went well, I liked it."),

 dict(ad="Maria Marazevich", puan=5, tarih="2025", sira=202500, dil="en",
   o="Never hurts, the best service I swear.",
   tr="Hiç acıtmıyor, yemin ederim en iyi hizmet.",
   en="Never hurts, the best service I swear."),

 dict(ad="Thomas Poulsen", puan=5, tarih="2025", sira=202500, dil="en",
   o="Always good.", tr="Her zaman iyi.", en="Always good."),

 dict(ad="Mahdiar Hajjarha", puan=5, tarih="2025", sira=202500, dil="en",
   o="Good tattoo, inshallah.", tr="Güzel dövme, inşallah.", en="Good tattoo, inshallah."),

 dict(ad="Dani", puan=5, tarih="2024", sira=202400, dil="en",
   o="Me and my friends were walking around and found this tattoo place so we wanted to check it out since we wanted to get new tattoos/piercings. The employees welcomed us really well and we always had nice conversations. Two of my friends got tattoos done and they were really satisfied with the results. All my friends also had their ears pierced. I wanted a lip piercing and the healing process has been painless and easy!! They know what they are doing and are very talented.",
   tr="Arkadaşlarımla dolaşırken burayı bulduk ve yeni dövme/piercing istediğimiz için bakmak istedik. Çalışanlar bizi çok güzel karşıladı, hep keyifli sohbetler ettik. İki arkadaşım dövme yaptırdı ve sonuçtan çok memnun kaldılar. Arkadaşlarımın hepsi kulaklarını da deldirdi. Ben dudak piercingi istedim; iyileşme süreci ağrısız ve kolay geçti!! Ne yaptıklarını biliyorlar ve çok yetenekliler.",
   en="Me and my friends were walking around and found this tattoo place so we wanted to check it out since we wanted to get new tattoos/piercings. The employees welcomed us really well and we always had nice conversations. Two of my friends got tattoos done and they were really satisfied with the results. All my friends also had their ears pierced. I wanted a lip piercing and the healing process has been painless and easy!! They know what they are doing and are very talented."),

 dict(ad="Alina", puan=5, tarih="2024", sira=202400, dil="en",
   o="Nicest people ever. The employees were so nice and funny and talkative, which made me and my friends come only to them to make piercings and tattoos during our vacation 5/5. The studio was very nice. The person who tattooed me and my friend did an amazing job in less than 30 mins. Will definitely come back next year.",
   tr="Şimdiye kadar tanıdığım en iyi insanlar. Çalışanlar o kadar hoş, esprili ve sohbetliydi ki, tatil boyunca piercing ve dövme için sadece onlara gittik, 5/5. Stüdyo çok güzeldi. Bana ve arkadaşıma dövme yapan kişi 30 dakikadan kısa sürede harika bir iş çıkardı. Seneye kesinlikle yine geleceğim.",
   en="Nicest people ever. The employees were so nice and funny and talkative, which made me and my friends come only to them to make piercings and tattoos during our vacation 5/5. The studio was very nice. The person who tattooed me and my friend did an amazing job in less than 30 mins. Will definitely come back next year."),

 dict(ad="Murat Bulan", puan=5, tarih="2024", sira=202400, dil="tr",
   o="Gerçekten inanılmaz bir yer ve her şey oldukça steril. Aynı zamanda güler yüzlü hizmet ve inanılmaz misafirperverlik için stüdyoya teşekkür ederim. Alanya'da dövme yaptırmak istiyorsanız ve hâlâ karar veremediyseniz, gidebileceğiniz en iyi adres.",
   tr="Gerçekten inanılmaz bir yer ve her şey oldukça steril. Aynı zamanda güler yüzlü hizmet ve inanılmaz misafirperverlik için stüdyoya teşekkür ederim. Alanya'da dövme yaptırmak istiyorsanız ve hâlâ karar veremediyseniz, gidebileceğiniz en iyi adres.",
   en="Truly an incredible place, and everything is thoroughly sterile. I also want to thank the studio for the warm service and remarkable hospitality. If you want a tattoo in Alanya and still haven't decided, this is the best address you can go to."),

 dict(ad="Mehmet Özkeçecigil", puan=5, tarih="2024", sira=202400, dil="tr",
   o="Alanya'da göreceğiniz en iyi studio, çünkü herkes güler yüzlü ve iyi bir hizmet. Mutlu olmak istiyorsanız gideceğiniz tek yer Medussa Tattoo.",
   tr="Alanya'da göreceğiniz en iyi studio, çünkü herkes güler yüzlü ve iyi bir hizmet. Mutlu olmak istiyorsanız gideceğiniz tek yer Medussa Tattoo.",
   en="The best studio you'll find in Alanya, because everyone is warm and the service is good. If you want to walk out happy, Medussa Tattoo is the only place to go."),

 dict(ad="Ulusky Academy", puan=5, tarih="2024", sira=202400, dil="tr",
   o="Çok eski ve köklü bir firma, mükemmel işçilik.",
   tr="Çok eski ve köklü bir firma, mükemmel işçilik.",
   en="A long-established, deep-rooted studio with excellent craftsmanship."),

 dict(ad="Liia Järvsoo-Jürgenson", puan=5, tarih="2024", sira=202400, dil="en",
   o="Best place in Alanya!",
   tr="Alanya'daki en iyi yer!",
   en="Best place in Alanya!"),

 dict(ad="Ümit Arslan", puan=5, tarih="2024", sira=202400, dil="en",
   o="Best studio in town... sterile studio, perfect work and amazing service...",
   tr="Şehrin en iyi stüdyosu... steril stüdyo, kusursuz işçilik ve muhteşem hizmet...",
   en="Best studio in town... sterile studio, perfect work and amazing service..."),

 dict(ad="Фёдор Емельяненко", puan=5, tarih="2024", sira=202400, dil="ru",
   o="Классно всё, мастер Александр знает своё дело.",
   tr="Her şey harika, artist Alexander işini biliyor.",
   en="Everything's great — Alexander knows his craft."),

 dict(ad="Astrid Reijs", puan=5, tarih="2024", sira=202400, dil="nl",
   o="Zeer mooie cover tattoo laten zetten tegen een mooie prijs.",
   tr="Çok güzel bir kapatma dövmesi yaptırdım, fiyatı da güzeldi.",
   en="Had a very beautiful cover-up tattoo done at a good price."),

 dict(ad="Natalia Woronkiewicz", puan=1, tarih="2024", sira=202400, dil="pl",
   o="Niestety nie polecam. Aktualnie szukam kogoś w Polsce, kto mi poprawi to krzywe arcydzieło.",
   tr="Maalesef tavsiye etmiyorum. Şu anda Polonya'da bu eğri büğrü şaheseri düzeltecek birini arıyorum.",
   en="Unfortunately I don't recommend it. I'm currently looking for someone in Poland to fix this crooked masterpiece."),

 dict(ad="Fırat", puan=5, tarih="2023", sira=202300, dil="tr",
   o="Alanya'nın en eski dövmecisi, muazzam bir işlik. İlgi, alaka, hijyen 10 numara. 5 yıldızı fazlasıyla hak ediyor.",
   tr="Alanya'nın en eski dövmecisi, muazzam bir işlik. İlgi, alaka, hijyen 10 numara. 5 yıldızı fazlasıyla hak ediyor.",
   en="The oldest tattoo studio in Alanya and a magnificent workshop. The attention, the care, the hygiene — all top marks. It deserves the five stars and more."),

 dict(ad="Adrian Istrate", puan=5, tarih="2023", sira=202300, dil="en",
   o="Thank you so much!!! The artists are great, fast and very talented. The prices are also advantageous. The place is awesome and the rest of the staff is friendly. The experience was great — in the time that I had to wait I felt like I was part of the family. The owner is also very helpful, he even helped us with recommendations and helpful tips for the rest of the vacation.",
   tr="Çok teşekkürler!!! Artistler harika, hızlı ve çok yetenekli. Fiyatlar da avantajlı. Mekân muhteşem, ekibin geri kalanı da cana yakın. Deneyim harikaydı — beklediğim süre boyunca kendimi ailenin bir parçası gibi hissettim. İşletme sahibi de çok yardımsever; tatilin geri kalanı için bize öneriler ve ipuçları bile verdi.",
   en="Thank you so much!!! The artists are great, fast and very talented. The prices are also advantageous. The place is awesome and the rest of the staff is friendly. The experience was great — in the time that I had to wait I felt like I was part of the family. The owner is also very helpful, he even helped us with recommendations and helpful tips for the rest of the vacation."),

 dict(ad="Anastasia", puan=5, tarih="2023", sira=202300, dil="en",
   o="Yesterday we went to the salon and had our navel and nipple pierced. My sister and I are incredibly happy and grateful to the professionalism of the master who gave us these punctures. Absolutely painless, fast, high quality and clean. If you want a piercing, come only here, rating 10/10. Thanks a lot.",
   tr="Dün stüdyoya gittik ve göbek ile meme ucu piercingi yaptırdık. Kız kardeşimle birlikte, bu işlemi yapan ustanın profesyonelliğine inanılmaz derecede memnun ve minnettarız. Tamamen ağrısız, hızlı, kaliteli ve temizdi. Piercing yaptıracaksanız sadece buraya gelin, 10/10. Çok teşekkürler.",
   en="Yesterday we went to the salon and had our navel and nipple pierced. My sister and I are incredibly happy and grateful to the professionalism of the master who gave us these punctures. Absolutely painless, fast, high quality and clean. If you want a piercing, come only here, rating 10/10. Thanks a lot."),

 dict(ad="Caroline Hegrenes", puan=5, tarih="2023", sira=202300, dil="en",
   o="Best tattoo and piercing studio! Everyone is helpful and very professional. Would recommend this place 10/10.",
   tr="En iyi dövme ve piercing stüdyosu! Herkes yardımsever ve çok profesyonel. Burayı 10/10 tavsiye ederim.",
   en="Best tattoo and piercing studio! Everyone is helpful and very professional. Would recommend this place 10/10."),

 dict(ad="Diana Jurczyk", puan=5, tarih="2024", sira=202400, dil="en",
   o="Very good experience. They were very sweet and patient. Would recommend this place for sure!!",
   tr="Çok iyi bir deneyimdi. Çok tatlı ve sabırlılardı. Burayı kesinlikle tavsiye ederim!!",
   en="Very good experience. They were very sweet and patient. Would recommend this place for sure!!"),

 dict(ad="Anette Pedersen", puan=5, tarih="2023", sira=202300, dil="da",
   o="Er blevet tatoveret der 2 gange og skal for 3. gang i næste uge. Skal ned og aftale i dag. 100 % i orden.",
   tr="Orada iki kez dövme yaptırdım, önümüzdeki hafta üçüncüsü için gidiyorum. Bugün randevuyu almaya gideceğim. %100 sorunsuz.",
   en="I've been tattooed there twice and I'm going for the third time next week. I'm going down today to arrange it. 100% all right."),

 dict(ad="Katy Vasileva", puan=5, tarih="2023", sira=202300, dil="ru",
   o="Проколи ухо дочке. Очень чистое место, приветливый персонал. Сделали быстро и безболезненно.",
   tr="Kızımın kulağını deldirdim. Çok temiz bir yer, güler yüzlü ekip. Hızlı ve ağrısız yaptılar.",
   en="Had my daughter's ear pierced. A very clean place with friendly staff. They did it quickly and painlessly."),

 dict(ad="Per Olav Kjæmperud", puan=5, tarih="2024", sira=202400, dil="en",
   o="Took my first tattoo there last year in September. My impressions of the studio are amazing! Top service from the staff and a great tattoo artist did my sleeve! I have had many compliments for it.",
   tr="İlk dövmemi geçen yıl eylülde orada yaptırdım. Stüdyo hakkındaki izlenimlerim muhteşem! Ekipten birinci sınıf hizmet aldım ve harika bir artist kol dövmemi yaptı! Bunun için çok iltifat aldım.",
   en="Took my first tattoo there last year in September. My impressions of the studio are amazing! Top service from the staff and a great tattoo artist did my sleeve! I have had many compliments for it."),

 dict(ad="Emmson", puan=1, tarih="2023", sira=202300, dil="en",
   o="Honestly the worst tattoo place in Alanya, I wouldn't even have given one star if possible. The tattoo artists are inexperienced and the work that they show around the shop is definitely not what they've done before. I went to about 3 different ones while on my stay and this one has to be the worst one yet. Would recommend to ask around first.",
   tr="Açıkçası Alanya'daki en kötü dövme yeri; mümkün olsa bir yıldız bile vermezdim. Artistler deneyimsiz ve dükkânda gösterdikleri işler kesinlikle daha önce kendi yaptıkları işler değil. Kaldığım süre boyunca üç ayrı yere gittim ve burası şimdiye kadarki en kötüsü. Önce etrafa sormanızı tavsiye ederim.",
   en="Honestly the worst tattoo place in Alanya, I wouldn't even have given one star if possible. The tattoo artists are inexperienced and the work that they show around the shop is definitely not what they've done before. I went to about 3 different ones while on my stay and this one has to be the worst one yet. Would recommend to ask around first."),

 dict(ad="Jeanette Jensen", puan=5, tarih="2022", sira=202200, dil="en",
   o="Happy customers. We got two very nice and professionally done tattoos. Nice and clean studio and helpful personnel.",
   tr="Mutlu müşterileriz. Çok güzel ve profesyonelce yapılmış iki dövme yaptırdık. Hoş ve temiz bir stüdyo, yardımsever bir ekip.",
   en="Happy customers. We got two very nice and professionally done tattoos. Nice and clean studio and helpful personnel."),

 dict(ad="Marieke Hoogland", puan=5, tarih="2022", sira=202200, dil="nl",
   o="Professioneel en vriendelijk personeel. Zeer schone zaak, zou zeker nog een keer terug komen.",
   tr="Profesyonel ve güler yüzlü bir ekip. Çok temiz bir yer, kesinlikle tekrar gelirim.",
   en="Professional and friendly staff. A very clean place — I would definitely come back again."),

 dict(ad="Ewa Pützfeld", puan=5, tarih="2022", sira=202200, dil="de",
   o="Wenn man in Alanya ist, unbedingt dahin gehen! Bestes Tattoostudio in Alanya!",
   tr="Alanya'daysanız mutlaka gidin! Alanya'nın en iyi dövme stüdyosu!",
   en="If you're in Alanya, you absolutely have to go there! Best tattoo studio in Alanya!"),

 dict(ad="UCAN Pijama", puan=5, tarih="2021", sira=202100, dil="tr",
   o="Kalite ve güvenin tek adresi.",
   tr="Kalite ve güvenin tek adresi.",
   en="The one address for quality and trust."),

 dict(ad="Klaus Nussel", puan=5, tarih="2019", sira=201900, dil="de",
   o="Weil ich sehr zufrieden mit dem Team bin. Und das seit 15 Jahren. Ich habe dort Freunde gefunden und werde immer wieder kommen und sie besuchen.",
   tr="Çünkü ekipten çok memnunum. Hem de 15 yıldır. Orada arkadaşlar edindim ve tekrar tekrar gelip onları ziyaret edeceğim.",
   en="Because I'm very happy with the team. And have been for 15 years. I found friends there and I'll keep coming back to visit them."),

 dict(ad="Christopher Müller", puan=5, tarih="2019", sira=201900, dil="de",
   o="Sehr gutes Tattoostudio. Rund um sauber und hochwertige Arbeit!",
   tr="Çok iyi bir dövme stüdyosu. Baştan sona temiz ve kaliteli iş!",
   en="A very good tattoo studio. Clean throughout and high-quality work!"),

 dict(ad="Ally Åkesson", puan=5, tarih="2019", sira=201900, dil="sv",
   o="Stället du ska till om du ska tatuera/pierca dig!! Extremt professionella och trevliga, rekommenderar!",
   tr="Dövme ya da piercing yaptıracaksanız gidilecek yer burası!! Son derece profesyonel ve hoşlar, tavsiye ederim!",
   en="The place to go if you're getting tattooed or pierced!! Extremely professional and pleasant — I recommend it!"),

 dict(ad="Robert", puan=5, tarih="2019", sira=201900, dil="no",
   o="Fordi de er dyktige til å lage tatoveringer.",
   tr="Çünkü dövme yapmakta çok iyiler.",
   en="Because they're skilled at making tattoos."),

 dict(ad="Vedat Odabaşı", puan=3, tarih="2019", sira=201900, dil="tr",
   o="Güzel dövmeler yapıyorlar.",
   tr="Güzel dövmeler yapıyorlar.",
   en="They do nice tattoos."),

 dict(ad="Haydar Coşan", puan=5, tarih="2018", sira=201800, dil="tr",
   o="Dövme yaptırmak için çok güzel bir mekân. Hijyenik bir yer. Uygun fiyat. Kibar, yabancı dili olan elemanlarla hizmet sunuluyor.",
   tr="Dövme yaptırmak için çok güzel bir mekân. Hijyenik bir yer. Uygun fiyat. Kibar, yabancı dili olan elemanlarla hizmet sunuluyor.",
   en="A great place to get a tattoo. Hygienic, fairly priced, and the service comes from polite staff who speak foreign languages."),

 dict(ad="Nebi Kağan Nebioğlu", puan=5, tarih="2018", sira=201800, dil="tr",
   o="Bu salonda 3 defa dövme yaptırdım. Hijyen, ilgi, alaka, istediğim modelin çizimi süper...",
   tr="Bu salonda 3 defa dövme yaptırdım. Hijyen, ilgi, alaka, istediğim modelin çizimi süper...",
   en="I've been tattooed at this studio three times. The hygiene, the attention, the care, the drawing of the design I wanted — all superb..."),

 dict(ad="Mehmet Candan", puan=5, tarih="2018", sira=201800, dil="tr",
   o="Dövme ve piercing için doğru adres.",
   tr="Dövme ve piercing için doğru adres.",
   en="The right address for tattoos and piercings."),

 dict(ad="Andreas Hunwartsen", puan=5, tarih="2018", sira=201800, dil="sv",
   o="Grymt bra artister, mycket ren och fräsch studio! Supertrevlig personal! Riktigt nöjd med min tatuering.",
   tr="Çok iyi artistler, son derece temiz ve ferah bir stüdyo! Süper hoş bir ekip! Dövmemden gerçekten memnunum.",
   en="Terrific artists, a very clean and fresh studio! Super friendly staff! Really pleased with my tattoo."),

 dict(ad="Anja Hunwartsen", puan=5, tarih="2018", sira=201800, dil="sv",
   o="Superduktiga!! Jättenöjd!!",
   tr="Çok yetenekliler!! Çok memnunum!!",
   en="Super skilled!! Really pleased!!"),

 dict(ad="Savi Orlando", puan=5, tarih="2018", sira=201800, dil="en",
   o="Very nice atmosphere, the best tattoo studio in Alanya — clean, fast and professional. Thank you Alex for your professional work, see you again.",
   tr="Çok güzel bir ortam, Alanya'nın en iyi dövme stüdyosu — temiz, hızlı ve profesyonel. Profesyonel işin için teşekkürler Alex, yine görüşürüz.",
   en="Very nice atmosphere, the best tattoo studio in Alanya — clean, fast and professional. Thank you Alex for your professional work, see you again."),

 dict(ad="- Fischer -", puan=5, tarih="2018", sira=201800, dil="da",
   o="Perfekt og super god behandling :) Det er bare stedet til at få lavet en flot tatovering i Alanya!",
   tr="Kusursuz ve çok iyi bir ilgi :) Alanya'da güzel bir dövme yaptırmak için tam yeri!",
   en="Perfect and really good treatment :) It's simply the place to get a beautiful tattoo in Alanya!"),

 dict(ad="Karin Kirsten", puan=5, tarih="2018", sira=201800, dil="de",
   o="Schnell.... Sauber.... Gute Arbeit!!!!!! DANKE ALEX",
   tr="Hızlı.... Temiz.... İyi iş!!!!!! TEŞEKKÜRLER ALEX",
   en="Fast.... Clean.... Good work!!!!!! THANK YOU ALEX"),

 dict(ad="Beate Wandt", puan=5, tarih="2018", sira=201800, dil="de",
   o="Super. Sauber und steril.",
   tr="Süper. Temiz ve steril.",
   en="Super. Clean and sterile."),

 dict(ad="Anıl Arar", puan=5, tarih="2018", sira=201800, dil="en",
   o="Best one. Very good prices and very good service.",
   tr="En iyisi. Çok iyi fiyatlar ve çok iyi hizmet.",
   en="Best one. Very good prices and very good service."),

 dict(ad="Fatih Özdemir", puan=4, tarih="2018", sira=201800, dil="tr",
   o="İyi.", tr="İyi.", en="Good."),

 dict(ad="ik justme", puan=5, tarih="2017", sira=201700, dil="nl",
   o="Beste van heel Alanya, schoon en goede prijzen.",
   tr="Bütün Alanya'nın en iyisi, temiz ve fiyatları iyi.",
   en="The best in all of Alanya — clean and good prices."),

 dict(ad="Герман", puan=5, tarih="2020", sira=202000, dil="ru",
   o="Хороший салон, с хорошим мастером (Карина).",
   tr="İyi bir salon, iyi bir artistle (Karina).",
   en="A good studio, with a good artist (Karina)."),

 dict(ad="Ceyhun", puan=5, tarih="2016", sira=201600, dil="en",
   o="They are really professional and friendly. Best or nothing! They are the best in town.",
   tr="Gerçekten profesyonel ve cana yakınlar. Ya en iyisi ya hiç! Şehrin en iyileri onlar.",
   en="They are really professional and friendly. Best or nothing! They are the best in town."),

 dict(ad="Fatih İlyasoğlu", puan=5, tarih="2016", sira=201600, dil="en",
   o="Cool.", tr="Havalı.", en="Cool."),

 dict(ad="Alexander Halvorsen", puan=1, tarih="2016", sira=201600, dil="en",
   o="Not professional.",
   tr="Profesyonel değil.",
   en="Not professional."),

 dict(ad="Nebil Djaziri", puan=5, tarih="2013", sira=201300, dil="en",
   o="This is the professional tattoo studio in Alanya town. They are friendly and very helpful people...",
   tr="Alanya'nın profesyonel dövme stüdyosu burası. Cana yakın ve çok yardımsever insanlar...",
   en="This is the professional tattoo studio in Alanya town. They are friendly and very helpful people..."),

 dict(ad="Ahmet Bulan", puan=5, tarih="2013", sira=201300, dil="en",
   o="Really good job. Thanks for nice tattoo.",
   tr="Gerçekten güzel iş. Güzel dövme için teşekkürler.",
   en="Really good job. Thanks for nice tattoo."),
]

# metni olmayanlar slider'a girmez
Y = [y for y in Y if y["o"].strip()]
