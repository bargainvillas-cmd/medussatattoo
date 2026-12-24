# -*- coding: utf-8 -*-
"""
MEDUSSA TATTOO — yorumlarin 7 ek dildeki cevirileri (24.12.2026)

NEDEN: yorumlar.py'deki kayitlarda yalniz o/tr/en vardi. Site 9 dilde
yayinlaniyor; sv, no, da, fi, ru, de, pl sayfalarinda uret.py
"return y['en']" satirina dusuyor, yani 78 yorumun neredeyse hepsi o
sayfalarda INGILIZCE goruniyordu. Bu dosya eksik 7 dili tamamlar.

ANAHTAR: (ad, sira). Dizin degil — Y listesine yeni yorum eklenince
dizinler kayar, (ad, sira) sabit kalir. Bu dosya ELLE YAZILMAZ,
arac/yorum_dil_uret.py ile uretilir: anahtarlar yorumlar.py'den
okunur, boylece yanlis eslesme imkansizdir.

KURAL: yorumlar filtrelenmez, yumusatilmaz. Dusuk puanlilar da
(Natalia Woronkiewicz, Emmson, Fatih Ilyasoglu) aynen cevrilmistir.
Musterinin yazdigi artist adlari oldugu gibi kalir: yorum metnini
degistirmek yorumu tahrif etmek olur.

UYUM DENETIMI: denetim() eksik/fazla kaydi bildirir.
"""

CEV = {

("Nazli Hannan", 202608): {   # tr
 'sv': "En studio jag besöker varje gång jag är i Turkiet och alltid väljer med fullt förtroende. Kvaliteten på deras arbete är verkligen fantastisk, och deras bemötande, vänlighet och öga för detaljer sticker verkligen ut. Det är härligt att mötas av samma omsorg och professionalism varje gång. Varmt rekommenderat!",
 'no': "En studio jeg besøker hver gang jeg er i Tyrkia, og alltid velger med full tillit. Kvaliteten på arbeidet deres er virkelig fantastisk, og måten de møter kundene på, vennligheten og sansen for detaljer skiller seg virkelig ut. Det er flott å bli møtt med samme omsorg og profesjonalitet hver gang. Anbefales varmt!",
 'da': "En studio jeg besøger hver gang jeg er i Tyrkiet, og altid vælger med fuld tillid. Kvaliteten af deres arbejde er virkelig fantastisk, og deres måde at møde kunderne på, venligheden og sansen for detaljer skiller sig virkelig ud. Det er dejligt at blive mødt med samme omsorg og professionalisme hver gang. Kan varmt anbefales!",
 'fi': "Studio, jossa käyn joka kerta kun olen Turkissa, ja jonka valitsen aina täysin luottavaisin mielin. Heidän työnsä laatu on todella upeaa, ja heidän tapansa kohdata asiakas, ystävällisyys ja tarkkuus yksityiskohdissa erottuvat selvästi. On hienoa saada sama huolenpito ja ammattitaito joka kerta. Lämpimästi suositeltava!",
 'ru': "Студия, в которую я захожу каждый раз, когда бываю в Турции, и всегда выбираю её с полным спокойствием. Качество их работы действительно превосходное, а внимание к клиенту, искренность и забота о деталях заметно выделяются. Приятно, что каждый раз встречают с той же заботой и профессионализмом. Очень рекомендую!",
 'de': "Ein Studio, das ich bei jedem Türkei-Aufenthalt besuche und immer mit vollem Vertrauen wähle. Die Qualität ihrer Arbeit ist wirklich großartig, und ihr Umgang mit den Kunden, die Freundlichkeit und der Blick fürs Detail stechen deutlich hervor. Es ist schön, jedes Mal mit derselben Sorgfalt und Professionalität empfangen zu werden. Sehr zu empfehlen!",
 'pl': "Studio, do którego zaglądam za każdym razem, gdy jestem w Turcji, i które zawsze wybieram z pełnym zaufaniem. Jakość ich pracy jest naprawdę znakomita, a podejście do klienta, życzliwość i dbałość o szczegóły wyraźnie się wyróżniają. Miło, że za każdym razem spotyka mnie ta sama troska i profesjonalizm. Gorąco polecam!",
},

("Rana Cezirioğlu", 202606): {   # tr
 'sv': "Ett genomgående högklassigt ställe — hantverket, atmosfären och uppmärksamheten man får. Tatuering eller piercing, allt görs professionellt. Omsorgen om hygienen ger extra trygghet. Tack.",
 'no': "Et gjennomgående høyklasses sted — håndverket, atmosfæren og oppmerksomheten man får. Tatovering eller piercing, alt gjøres profesjonelt. Omsorgen for hygienen gir ekstra trygghet. Takk.",
 'da': "Et gennemgående højklasses sted — håndværket, atmosfæren og den opmærksomhed man får. Tatovering eller piercing, alt bliver gjort professionelt. Omhuen med hygiejnen giver ekstra tryghed. Tak.",
 'fi': "Läpeensä korkealuokkainen paikka — käsityö, tunnelma ja se huomio, jonka saa. Tatuointi tai lävistys, kaikki tehdään ammattitaidolla. Hygieniasta huolehtiminen tuo lisää turvaa. Kiitos.",
 'ru': "По-настоящему качественное место — и работа, и атмосфера, и внимание к тебе. Татуировка или пирсинг, всё делается профессионально. Забота о гигиене добавляет уверенности. Спасибо.",
 'de': "Ein durchweg hochwertiger Ort — das Handwerk, die Atmosphäre und die Aufmerksamkeit, die man bekommt. Tattoo oder Piercing, alles wird professionell gemacht. Die Sorgfalt bei der Hygiene gibt zusätzliche Sicherheit. Danke.",
 'pl': "Miejsce na naprawdę wysokim poziomie — rzemiosło, atmosfera i uwaga, jaką się otrzymuje. Tatuaż czy kolczyk, wszystko robione jest profesjonalnie. Dbałość o higienę daje dodatkową pewność. Dziękuję.",
},

("Rachel Watts", 202611): {   # en
 'sv': "En otrolig tatueringsupplevelse. Salongen är ren och fint inredd, och tatueraren jag hade är UNDERBAR! Så nöjd med mitt souvenirbläck!!",
 'no': "En utrolig tatoveringsopplevelse. Salongen er ren og fint innredet, og tatovøren jeg hadde er HERLIG! Så fornøyd med souvenirblekket mitt!!",
 'da': "En utrolig tatoveringsoplevelse. Salonen er ren og flot indrettet, og tatovøren jeg havde er VIDUNDERLIG! Så glad for mit souvenirblæk!!",
 'fi': "Uskomaton tatuointikokemus. Liike on siisti ja kauniisti sisustettu, ja tatuoija, jonka sain, on IHANA! Olen niin tyytyväinen matkamuistomusteeseeni!!",
 'ru': "Невероятный опыт с татуировкой. Салон чистый и красиво оформленный, а мастер, который меня делал, — ПРЕЛЕСТЬ! Я в таком восторге от своего сувенира!!",
 'de': "Ein unglaubliches Tattoo-Erlebnis. Das Studio ist sauber und schön eingerichtet, und die Tätowiererin, die ich hatte, ist WUNDERBAR! So glücklich mit meiner Souvenir-Tinte!!",
 'pl': "Niesamowite doświadczenie z tatuażem. Salon jest czysty i ładnie urządzony, a tatuażystka, która mnie obsługiwała, jest CUDOWNA! Tak bardzo cieszę się z mojej pamiątki!!",
},

("Mario F", 202610): {   # de
 'sv': "Mycket fint — studion är toppklass.",
 'no': "Veldig fint — studioet er toppklasse.",
 'da': "Meget flot — studiet er topklasse.",
 'fi': "Todella hieno — studio on huippuluokkaa.",
 'ru': "Очень приятно — студия высшего класса.",
 'de': "Sehr schön — das Studio ist erstklassig.",
 'pl': "Bardzo ładnie — studio jest pierwsza klasa.",
},

("Ashley p", 202610): {   # en
 'sv': "Mycket nöjd med resultatet :)",
 'no': "Veldig fornøyd med resultatet :)",
 'da': "Meget tilfreds med resultatet :)",
 'fi': "Todella tyytyväinen lopputulokseen :)",
 'ru': "Очень довольна результатом :)",
 'de': "Sehr zufrieden mit dem Ergebnis :)",
 'pl': "Bardzo zadowolona z efektu :)",
},

("Charifa Cezirioğlu", 202610): {   # en
 'sv': "Perfekt och rent arbete. Jag rekommenderar det här stället om du vill tatuera dig i Alanya. Tack Medussa tattoo studio. Vi ses nästa gång..",
 'no': "Perfekt og rent arbeid. Jeg anbefaler dette stedet hvis du vil tatovere deg i Alanya. Takk Medussa tattoo studio. Vi ses neste gang..",
 'da': "Perfekt og rent arbejde. Jeg anbefaler dette sted, hvis du vil tatoveres i Alanya. Tak Medussa tattoo studio. Vi ses næste gang..",
 'fi': "Täydellistä ja siistiä työtä. Suosittelen tätä paikkaa, jos haluat tatuoinnin Alanyassa. Kiitos Medussa tattoo studio. Nähdään ensi kerralla..",
 'ru': "Идеальная и чистая работа. Рекомендую это место, если хотите сделать татуировку в Аланье. Спасибо, Medussa tattoo studio. До следующего раза..",
 'de': "Perfekte und saubere Arbeit. Ich empfehle diesen Ort, wenn ihr euch in Alanya tätowieren lassen wollt. Danke, Medussa tattoo studio. Bis zum nächsten Mal..",
 'pl': "Perfekcyjna i czysta robota. Polecam to miejsce, jeśli chcecie zrobić tatuaż w Alanyi. Dziękuję, Medussa tattoo studio. Do następnego razu..",
},

("Moniek Blankestijn", 202609): {   # nl
 'sv': "Min dotter och jag fick båda fineline-tatueringar gjorda av Karina. De är så vackra och skarpa, och vilken härlig kvinna Karina är! En absolut rekommendation om du vill komma bort från de högljudda turistbutikerna.",
 'no': "Datteren min og jeg fikk begge fineline-tatoveringer av Karina. De er så vakre og skarpe, og for en herlig kvinne Karina er! En absolutt anbefaling hvis du vil bort fra de høylytte turistbutikkene.",
 'da': "Min datter og jeg fik begge fineline-tatoveringer af Karina. De er så smukke og skarpe, og sikke en dejlig kvinde Karina er! En absolut anbefaling, hvis du vil væk fra de larmende turistbutikker.",
 'fi': "Tyttäreni ja minä saimme molemmat fineline-tatuoinnit Karinalta. Ne ovat niin kauniita ja tarkkoja, ja millainen ihana ihminen Karina onkaan! Ehdoton suositus, jos haluat pois meluisista turistiliikkeistä.",
 'ru': "Мы с дочерью обе сделали fineline-татуировки у Карины. Они такие красивые и чёткие, а какая Карина чудесная! Безусловно рекомендую, если хотите уйти от шумных туристических салонов.",
 'de': "Meine Tochter und ich haben beide Fineline-Tattoos von Karina machen lassen. Sie sind so schön und klar, und was für eine liebe Frau Karina ist! Eine absolute Empfehlung, wenn man den lauten Touristenläden entkommen möchte.",
 'pl': "Moja córka i ja zrobiłyśmy u Kariny tatuaże fineline. Są tak piękne i wyraźne, a Karina to cudowna kobieta! Absolutnie polecam, jeśli chcecie uciec od głośnych turystycznych salonów.",
},

("Pil Wittendorff Thomasen", 202607): {   # en
 'sv': "Så professionell personal. Min tatuerare Karina var fantastisk, hon fick mig att skratta och kände mig trygg! Jag tog också en bröstvårtspiercing hos Ümit och han var snäll, rar och snabb. Jag kan absolut rekommendera det här stället!",
 'no': "Så profesjonelt personale. Tatovøren min Karina var fantastisk, hun fikk meg til å le og føle meg trygg! Jeg tok også en brystvortepiercing hos Ümit, og han var snill, hyggelig og rask. Jeg kan absolutt anbefale dette stedet!",
 'da': "Så professionelt personale. Min tatovør Karina var fantastisk, hun fik mig til at grine og føle mig tryg! Jeg fik også en brystvortepiercing hos Ümit, og han var sød, rar og hurtig. Jeg kan absolut anbefale dette sted!",
 'fi': "Niin ammattitaitoinen henkilökunta. Tatuoijani Karina oli mahtava, hän sai minut nauramaan ja tuntemaan oloni turvalliseksi! Otin myös nännilävistyksen Ümitiltä, ja hän oli ystävällinen, mukava ja nopea. Voin ehdottomasti suositella tätä paikkaa!",
 'ru': "Какой профессиональный персонал. Моя мастер Карина была великолепна, она меня смешила и я чувствовала себя спокойно! Ещё я сделала пирсинг соска у Умита — он был добрый, милый и быстрый. Однозначно рекомендую это место!",
 'de': "So professionelles Personal. Meine Tätowiererin Karina war fantastisch, sie hat mich zum Lachen gebracht und mir ein gutes Gefühl gegeben! Ich habe außerdem ein Nippelpiercing bei Ümit machen lassen, und er war freundlich, nett und schnell. Ich kann diesen Ort absolut empfehlen!",
 'pl': "Jak profesjonalny personel. Moja tatuażystka Karina była wspaniała, rozśmieszała mnie i sprawiła, że czułam się swobodnie! Zrobiłam też kolczyk w brodawce u Ümita — był miły, sympatyczny i szybki. Absolutnie polecam to miejsce!",
},

("Olga Vasilenko", 202607): {   # ru
 'sv': "En underbar, välkomnande studio! Väldigt trevliga artister och personal i receptionen. Allt är förstklassigt, rent och sterilt. Jag vill särskilt nämna Daria — en riktig proffs i sitt yrke.",
 'no': "Et nydelig, imøtekommende studio! Svært hyggelige artister og personale i resepsjonen. Alt er førsteklasses, rent og sterilt. Jeg vil spesielt nevne Daria — en ekte fagperson.",
 'da': "En dejlig, imødekommende studio! Meget venlige kunstnere og personale i receptionen. Alt er førsteklasses, rent og sterilt. Jeg vil især fremhæve Daria — en ægte professionel i sit fag.",
 'fi': "Ihana, vieraanvarainen studio! Erittäin ystävälliset taiteilijat ja vastaanoton väki. Kaikki on ensiluokkaista, puhdasta ja steriiliä. Haluan erityisesti mainita Darian — todellinen ammattilainen alallaan.",
 'ru': "Чудесная, гостеприимная студия! Очень приветливые мастера и администраторы. Всё по высшему классу, чисто и стерильно. Особенно хочу отметить Дарью — настоящий профессионал своего дела.",
 'de': "Ein wunderbares, herzliches Studio! Sehr freundliche Artists und Empfangspersonal. Alles erstklassig, sauber und steril. Besonders erwähnen möchte ich Daria — eine echte Profi in ihrem Fach.",
 'pl': "Cudowne, gościnne studio! Bardzo sympatyczni artyści i obsługa recepcji. Wszystko pierwszorzędne, czyste i sterylne. Szczególnie chcę wyróżnić Darię — prawdziwa profesjonalistka w swoim fachu.",
},

("Anders Pedersen", 202607): {   # en
 'sv': "Servicen är perfekt, resultatet är fantastiskt!",
 'no': "Servicen er perfekt, resultatet er fantastisk!",
 'da': "Servicen er perfekt, resultatet er fantastisk!",
 'fi': "Palvelu on täydellistä, lopputulos on mahtava!",
 'ru': "Обслуживание идеальное, результат потрясающий!",
 'de': "Der Service ist perfekt, das Ergebnis ist fantastisch!",
 'pl': "Obsługa perfekcyjna, efekt rewelacyjny!",
},

("Frederikke Bibi", 202607): {   # da
 'sv': "Riktigt bra, verkligen professionellt och rent.",
 'no': "Virkelig bra, ordentlig profesjonelt og rent.",
 'da': "Rigtig godt, virkelig professionelt og rent.",
 'fi': "Todella hyvää, aidosti ammattimaista ja siistiä.",
 'ru': "Очень хорошо, по-настоящему профессионально и чисто.",
 'de': "Wirklich gut, echt professionell und sauber.",
 'pl': "Naprawdę dobrze, prawdziwie profesjonalnie i czysto.",
},

("Emma Laerke", 202607): {   # da
 'sv': "De var jättesöta och verkligen noggranna.",
 'no': "De var kjempesøte og veldig grundige.",
 'da': "De var supersøde og virkelig grundige.",
 'fi': "He olivat tosi ihania ja todella huolellisia.",
 'ru': "Они были очень милыми и действительно внимательными к деталям.",
 'de': "Sie waren super lieb und wirklich gründlich.",
 'pl': "Byli przesympatyczni i naprawdę dokładni.",
},

("Adrian Jamsen", 202607): {   # en
 'sv': "Riktigt trevlig service och tatueringen ser riktigt bra ut.",
 'no': "Virkelig hyggelig service, og tatoveringen ser skikkelig bra ut.",
 'da': "Rigtig rar service, og tatoveringen ser virkelig godt ud.",
 'fi': "Todella mukava palvelu ja tatuointi näyttää tosi hyvältä.",
 'ru': "Очень приятное обслуживание, и татуировка выглядит отлично.",
 'de': "Wirklich netter Service und das Tattoo sieht richtig gut aus.",
 'pl': "Naprawdę miła obsługa, a tatuaż wygląda świetnie.",
},

("Marian Botezatu", 202607): {   # en
 'sv': "Mycket bra personal och service. Allt är väldigt organiserat och sterilt.",
 'no': "Veldig godt personale og service. Alt er svært organisert og sterilt.",
 'da': "Meget godt personale og service. Alt er meget organiseret og sterilt.",
 'fi': "Erittäin hyvä henkilökunta ja palvelu. Kaikki on hyvin järjestelmällistä ja steriiliä.",
 'ru': "Очень хороший персонал и сервис. Всё очень организованно и стерильно.",
 'de': "Sehr gutes Personal und guter Service. Alles ist sehr organisiert und steril.",
 'pl': "Bardzo dobry personel i obsługa. Wszystko jest bardzo zorganizowane i sterylne.",
},

("Laura Rasmussen", 202607): {   # da
 'sv': "Mycket välkomnande, bra förslag och MYCKET skickliga tatuerare. Varmt rekommenderat.",
 'no': "Veldig imøtekommende, gode forslag og VELDIG dyktige tatovører. Anbefales varmt.",
 'da': "Meget imødekommende, gode forslag og MEGET dygtige tatovører. Kan varmt anbefales.",
 'fi': "Hyvin vieraanvarainen, hyviä ehdotuksia ja TODELLA taitavia tatuoijia. Lämpimästi suositeltava.",
 'ru': "Очень радушно встречают, дают хорошие советы, и мастера ОЧЕНЬ умелые. Горячо рекомендую.",
 'de': "Sehr herzlich, gute Vorschläge und SEHR fähige Tätowierer. Wärmstens zu empfehlen.",
 'pl': "Bardzo życzliwe przyjęcie, dobre propozycje i BARDZO zdolni tatuażyści. Gorąco polecam.",
},

("Zuzana Kunčová", 202608): {   # cs
 'sv': "Jag behövde bara byta örhänget i min tragus. Herrn hjälpte mig att hitta rätt storlek och satte in piercingen sterilt. Studion är ren och professionell, och priserna är rimliga.",
 'no': "Jeg trengte bare å bytte ringen i tragus. Mannen hjalp meg å finne riktig størrelse og satte inn piercingen sterilt. Studioet er rent og profesjonelt, og prisene er rimelige.",
 'da': "Jeg skulle bare skifte ringen i min tragus. Manden hjalp mig med at finde den rigtige størrelse og satte piercingen i sterilt. Studiet er rent og professionelt, og priserne er rimelige.",
 'fi': "Minun piti vain vaihtaa koru traguksestani. Herra auttoi löytämään oikean koon ja asetti lävistyksen steriilisti. Studio on siisti ja ammattimainen, ja hinnat ovat kohtuulliset.",
 'ru': "Мне нужно было только поменять серёжку в трагусе. Мастер помог подобрать нужный размер и стерильно установил украшение. Студия чистая и профессиональная, цены адекватные.",
 'de': "Ich musste nur den Ohrring in meinem Tragus wechseln. Der Herr half mir, die richtige Größe zu finden, und setzte das Piercing steril ein. Das Studio ist sauber und professionell, und die Preise sind fair.",
 'pl': "Musiałam tylko wymienić kolczyk w traguście. Pan pomógł mi dobrać właściwy rozmiar i sterylnie założył kolczyk. Studio jest czyste i profesjonalne, a ceny uczciwe.",
},

("Naomi Hendriks", 202608): {   # nl
 'sv': "Vi fick riktigt bra hjälp och det var väldigt rent och fint!",
 'no': "Vi fikk virkelig god hjelp, og det var veldig rent og fint!",
 'da': "Vi fik rigtig god hjælp, og der var meget rent og flot!",
 'fi': "Meitä autettiin todella hyvin ja paikka oli hyvin siisti ja kaunis!",
 'ru': "Нам очень хорошо помогли, и было очень чисто и красиво!",
 'de': "Uns wurde wirklich gut geholfen und es war sehr sauber und schön!",
 'pl': "Zostaliśmy bardzo dobrze obsłużeni, było bardzo czysto i ładnie!",
},

("Lennon Mark", 202608): {   # en
 'sv': "Trevlig salong och personal, rekommenderas. Bra priser jämfört med de flesta andra länder.",
 'no': "Hyggelig salong og personale, anbefales. Gode priser sammenlignet med de fleste andre land.",
 'da': "Rar salon og personale, kan anbefales. Gode priser sammenlignet med de fleste andre lande.",
 'fi': "Mukava liike ja henkilökunta, suosittelen. Hyvät hinnat useimpiin muihin maihin verrattuna.",
 'ru': "Приятный салон и персонал, рекомендую. Цены хорошие по сравнению с большинством других стран.",
 'de': "Netter Laden und nettes Personal, empfehlenswert. Gute Preise im Vergleich zu den meisten anderen Ländern.",
 'pl': "Sympatyczny salon i personel, polecam. Dobre ceny w porównaniu z większością innych krajów.",
},

("Chantal", 202606): {   # nl
 'sv': "Var här och blev tatuerad av Karina :) Hon gjorde en handskriven text jättefint och hon var superrar också! Salongen var mycket hygienisk och väldigt steril!! Jag rekommenderar definitivt den här salongen!",
 'no': "Var her og ble tatovert av Karina :) Hun lagde en håndskrevet tekst kjempefint, og hun var supersnill også! Salongen var veldig hygienisk og svært steril!! Jeg anbefaler definitivt denne salongen!",
 'da': "Var her og blev tatoveret af Karina :) Hun lavede en håndskrevet tekst super flot, og hun var også megasød! Salonen var meget hygiejnisk og rigtig steril!! Jeg anbefaler bestemt denne salon!",
 'fi': "Kävin täällä ja Karina tatuoi minut :) Hän teki käsinkirjoitetun tekstin upeasti ja oli myös tosi ystävällinen! Liike oli erittäin hygieeninen ja hyvin steriili!! Suosittelen tätä liikettä ehdottomasti!",
 'ru': "Была здесь, татуировку делала Карина :) Она прекрасно выполнила рукописный текст и была очень доброй! В салоне было очень гигиенично и стерильно!! Однозначно рекомендую этот салон!",
 'de': "War hier und wurde von Karina tätowiert :) Sie hat einen handgeschriebenen Schriftzug wunderschön gemacht und war außerdem super lieb! Der Laden war sehr hygienisch und sehr steril!! Ich empfehle diesen Laden auf jeden Fall!",
 'pl': "Byłam tutaj i tatuowała mnie Karina :) Pięknie wykonała odręczny napis i była przy tym bardzo miła! Salon był bardzo higieniczny i naprawdę sterylny!! Zdecydowanie polecam to miejsce!",
},

("эми микровейв", 202500): {   # ru
 'sv': "En ljus studio, alltid väldigt ren. Det här är tredje året jag kommer hit, och varje gång gör jag flera tatueringar. I år var jag hos två artister — Milya och Daria. Kvaliteten på arbetet är utmärkt, internationell nivå, och priserna är betydligt lägre än i Europa. Tjejerna själva är också underbara — de håller koll på hur kunden mår och frågar ofta hur man känner sig.",
 'no': "Et lyst studio, alltid veldig rent. Dette er tredje året jeg kommer hit, og hver gang tar jeg flere tatoveringer. I år var jeg hos to artister — Milya og Daria. Kvaliteten på arbeidet er utmerket, internasjonalt nivå, og prisene er betydelig lavere enn i Europa. Jentene selv er også fantastiske — de følger med på hvordan kunden har det og spør ofte hvordan man føler seg.",
 'da': "Et lyst studie, altid meget rent. Det er tredje år jeg kommer her, og hver gang får jeg flere tatoveringer. I år var jeg hos to kunstnere — Milya og Daria. Kvaliteten af arbejdet er fremragende, internationalt niveau, og priserne er betydeligt lavere end i Europa. Pigerne selv er også vidunderlige — de holder øje med, hvordan kunden har det, og spørger ofte, hvordan man føler sig.",
 'fi': "Valoisa studio, aina hyvin siisti. Tämä on kolmas vuoteni täällä, ja joka kerta otan useamman tatuoinnin. Tänä vuonna kävin kahden taiteilijan luona — Milya ja Daria. Työn laatu on erinomaista, kansainvälistä tasoa, ja hinnat ovat huomattavasti Eurooppaa edullisemmat. Tytöt itse ovat myös ihania — he seuraavat asiakkaan vointia ja kysyvät usein, miltä tuntuu.",
 'ru': "Светлая студия, всегда очень чисто. Приезжаю сюда третий год, и каждый раз делаю по несколько татуировок. В этом году была у двух мастеров — Мили и Дарьи. Качество работы отличное, международного уровня, а цены заметно ниже европейских. Сами девушки тоже замечательные — следят за состоянием клиента и часто спрашивают, как ты себя чувствуешь.",
 'de': "Ein helles Studio, immer sehr sauber. Das ist mein drittes Jahr hier, und jedes Mal lasse ich mir mehrere Tattoos machen. Dieses Jahr war ich bei zwei Artists — Milya und Daria. Die Qualität der Arbeit ist ausgezeichnet, internationales Niveau, und die Preise sind deutlich niedriger als in Europa. Die Mädels selbst sind auch wunderbar — sie achten darauf, wie es dem Kunden geht, und fragen oft, wie man sich fühlt.",
 'pl': "Jasne studio, zawsze bardzo czyste. To mój trzeci rok tutaj i za każdym razem robię po kilka tatuaży. W tym roku byłam u dwóch artystek — Milyi i Darii. Jakość pracy jest doskonała, na międzynarodowym poziomie, a ceny znacznie niższe niż w Europie. Same dziewczyny też są cudowne — pilnują, jak się czuje klient, i często pytają o samopoczucie.",
},

("Kent Stenersen", 202500): {   # no
 'sv': "Mycket tryggt, rent och bra artister. Nöjd som alltid hos Medussa tattoo.",
 'no': "Veldig trygt, rent og gode artister. Veldig fornøyd som alltid hos Medussa tattoo.",
 'da': "Meget trygt, rent og gode kunstnere. Meget tilfreds som altid hos Medussa tattoo.",
 'fi': "Hyvin turvallista, siistiä ja hyvät taiteilijat. Tyytyväinen kuten aina Medussa tattoolla.",
 'ru': "Очень безопасно, чисто и хорошие мастера. Доволен, как всегда в Medussa tattoo.",
 'de': "Sehr sicher, sauber und gute Artists. Wie immer sehr zufrieden bei Medussa tattoo.",
 'pl': "Bardzo bezpiecznie, czysto i dobrzy artyści. Jak zawsze zadowolony z Medussa tattoo.",
},

("Daniel Larsen", 202500): {   # da
 'sv': "Jag har använt Medussa tattoo flera gånger och fått riktigt bra service. Folket är vänligt, och jag har aldrig haft något att klaga på med de tatueringar jag gjort.",
 'no': "Jeg har brukt Medussa tattoo flere ganger og fått virkelig god service. Folkene er hyggelige, og jeg har aldri hatt noe å klage på med tatoveringene jeg har tatt.",
 'da': "Jeg har brugt Medussa tattoo flere gange og fået rigtig god service. Folkene er venlige, og jeg har aldrig haft noget at klage over med de tatoveringer, jeg har fået.",
 'fi': "Olen käyttänyt Medussa tattoota useita kertoja ja saanut todella hyvää palvelua. Väki on ystävällistä, enkä ole koskaan voinut valittaa ottamistani tatuoinneista.",
 'ru': "Обращался в Medussa tattoo несколько раз и всегда получал отличный сервис. Люди приветливые, и ни к одной из сделанных татуировок у меня не было претензий.",
 'de': "Ich war schon mehrmals bei Medussa tattoo und hatte wirklich guten Service. Die Leute sind freundlich, und an den Tattoos, die ich machen ließ, hatte ich nie etwas auszusetzen.",
 'pl': "Korzystałem z Medussa tattoo wiele razy i zawsze miałem naprawdę dobrą obsługę. Ludzie są mili, a do żadnego z moich tatuaży nie miałem zastrzeżeń.",
},

("Thea Øie Baumann", 202500): {   # en
 'sv': "Mycket trevligt ställe, bra service, riktigt trevliga människor och en fantastisk tatuerare.",
 'no': "Veldig hyggelig sted, god service, virkelig hyggelige folk og en flott tatovør.",
 'da': "Meget rart sted, god service, rigtig søde mennesker og en fantastisk tatovør.",
 'fi': "Todella mukava paikka, hyvä palvelu, tosi mukavia ihmisiä ja mahtava tatuoija.",
 'ru': "Очень приятное место, хороший сервис, действительно милые люди и отличный мастер.",
 'de': "Sehr schöner Ort, guter Service, wirklich nette Leute und ein großartiger Tätowierer.",
 'pl': "Bardzo przyjemne miejsce, dobra obsługa, naprawdę sympatyczni ludzie i świetny tatuażysta.",
},

("Дарья Письменная", 202500): {   # ru
 'sv': "Tack så mycket för ett så professionellt arbete från alla artister i studion! En mycket bra studio! Och utmärkt personal! Priserna är mer överkomliga än i Europa, och kvaliteten är bättre!",
 'no': "Tusen takk for så profesjonelt arbeid fra alle artistene i studioet! Et veldig godt studio! Og utmerket personale! Prisene er rimeligere enn i Europa, og kvaliteten er bedre!",
 'da': "Mange tak for så professionelt arbejde fra alle kunstnerne i studiet! Et meget godt studie! Og fremragende personale! Priserne er mere overkommelige end i Europa, og kvaliteten er bedre!",
 'fi': "Suurkiitos näin ammattimaisesta työstä kaikilta studion taiteilijoilta! Erittäin hyvä studio! Ja loistava henkilökunta! Hinnat ovat edullisemmat kuin Euroopassa, ja laatu on parempi!",
 'ru': "Огромное спасибо за такую профессиональную работу всем мастерам студии! Очень хорошая студия! И прекрасный персонал! Цены доступнее, чем в Европе, а качество лучше!",
 'de': "Vielen Dank für die so professionelle Arbeit von allen Artists im Studio! Ein sehr gutes Studio! Und ausgezeichnetes Personal! Die Preise sind günstiger als in Europa, und die Qualität ist besser!",
 'pl': "Wielkie dzięki za tak profesjonalną pracę wszystkim artystom w studiu! Bardzo dobre studio! I świetny personel! Ceny są przystępniejsze niż w Europie, a jakość lepsza!",
},

("Виктория Писаренко", 202500): {   # ru
 'sv': "Ett toppenställe, underbart, väldigt trevliga människor — stort tack till teamet och till Daria. Önskar er framgång och många kunder.",
 'no': "Et supert, nydelig sted, veldig hyggelige folk — tusen takk til teamet og til Daria. Ønsker dere fremgang og mange kunder.",
 'da': "Et super, dejligt sted, meget rare mennesker — mange tak til teamet og til Daria. Ønsker jer fremgang og mange kunder.",
 'fi': "Mahtava, ihana paikka, todella mukavia ihmisiä — suuret kiitokset tiimille ja Darialle. Toivotan teille menestystä ja paljon asiakkaita.",
 'ru': "Супер, замечательное место, очень приятные люди — огромное спасибо команде и Дарье. Желаю процветания и много клиентов.",
 'de': "Ein super, wunderbarer Ort, sehr angenehme Menschen — vielen Dank an das Team und an Daria. Ich wünsche euch viel Erfolg und viele Kunden.",
 'pl': "Super, cudowne miejsce, bardzo sympatyczni ludzie — wielkie podziękowania dla zespołu i dla Darii. Życzę rozwoju i wielu klientów.",
},

("Malwina Duda", 202500): {   # pl
 'sv': "Jag rekommenderar den här studion varmt! Och särskilt Karinas arbete — hon gör det med stor passion och framför allt professionellt. Min man och jag tackar er.",
 'no': "Jeg anbefaler dette studioet varmt! Og spesielt Karinas arbeid — hun gjør det med stor lidenskap og framfor alt profesjonelt. Mannen min og jeg takker dere.",
 'da': "Jeg kan varmt anbefale dette studie! Og især Karinas arbejde — hun gør det med stor passion og frem for alt professionelt. Min mand og jeg takker jer.",
 'fi': "Suosittelen tätä studiota lämpimästi! Ja erityisesti Karinan työtä — hän tekee sitä suurella intohimolla ja ennen kaikkea ammattitaidolla. Mieheni ja minä kiitämme teitä.",
 'ru': "От души рекомендую эту студию! И особенно работу Карины — она делает это с большой страстью и, главное, профессионально. Мы с мужем благодарим вас.",
 'de': "Ich empfehle dieses Studio wärmstens! Und besonders Karinas Arbeit — sie macht es mit großer Leidenschaft und vor allem professionell. Mein Mann und ich danken euch.",
 'pl': "Gorąco polecam to studio! A szczególnie pracę Kariny — robi to z ogromną pasją i przede wszystkim profesjonalnie. Wraz z mężem dziękujemy.",
},

("Daniel Heesen", 202500): {   # nl
 'sv': "Mycket professionellt. De tog verkligen sig tid, inte bara för att skapa tatueringen, utan för att justera den om och om igen tills den satt rätt. Vi gjorde två olika tatueringar. Till varje kom en annan artist, specialiserad på just den disciplinen.",
 'no': "Veldig profesjonelt. De tok seg virkelig tid, ikke bare til å lage tatoveringen, men til å justere den om og om igjen til den satt. Vi tok to forskjellige tatoveringer. Til hver av dem kom en egen artist, spesialisert på nettopp den disiplinen.",
 'da': "Meget professionelt. De tog sig virkelig tid, ikke bare til at lave tatoveringen, men til at justere den igen og igen, indtil den sad rigtigt. Vi fik to forskellige tatoveringer. Til hver kom en ny kunstner, specialiseret i netop den disciplin.",
 'fi': "Hyvin ammattimaista. He käyttivät todella aikaa, eivät vain tatuoinnin tekemiseen vaan sen hiomiseen yhä uudelleen, kunnes se oli kohdallaan. Otimme kaksi eri tatuointia. Kumpaankin tuli eri taiteilija, juuri sen tyylin erikoisosaaja.",
 'ru': "Очень профессионально. Они действительно не пожалели времени — не только на то, чтобы сделать татуировку, но и на то, чтобы доводить эскиз снова и снова, пока он не стал точным. Мы сделали две разные татуировки. К каждой приходил свой мастер, специалист именно в этом направлении.",
 'de': "Sehr professionell. Sie haben sich wirklich Zeit genommen, nicht nur um das Tattoo zu gestalten, sondern um es immer wieder anzupassen, bis es stimmte. Wir haben zwei verschiedene Tattoos machen lassen. Für jedes kam ein anderer Artist, spezialisiert auf genau diese Richtung.",
 'pl': "Bardzo profesjonalnie. Naprawdę poświęcili czas, nie tylko na stworzenie tatuażu, ale na poprawianie go raz za razem, aż był idealny. Zrobiliśmy dwa różne tatuaże. Do każdego przychodził inny artysta, wyspecjalizowany właśnie w tej dziedzinie.",
},

("Mette", 202500): {   # da
 'sv': "Lugn, stillsam atmosfär. Bra personal.",
 'no': "Rolig, stille atmosfære. Godt personale.",
 'da': "Rolig, stille atmosfære. Godt personale.",
 'fi': "Rauhallinen, tyyni tunnelma. Hyvä henkilökunta.",
 'ru': "Тихая, спокойная атмосфера. Хороший персонал.",
 'de': "Ruhige, entspannte Atmosphäre. Gutes Personal.",
 'pl': "Cicha, spokojna atmosfera. Dobry personel.",
},

("Katie", 202500): {   # uk
 'sv': "Allt gick bra, jag gillade det.",
 'no': "Alt gikk bra, jeg likte det.",
 'da': "Alt gik godt, jeg kunne lide det.",
 'fi': "Kaikki meni hyvin, pidin siitä.",
 'ru': "Всё прошло хорошо, мне понравилось.",
 'de': "Alles lief gut, es hat mir gefallen.",
 'pl': "Wszystko poszło dobrze, podobało mi się.",
},

("Maria Marazevich", 202500): {   # en
 'sv': "Gör aldrig ont, bästa servicen jag svär.",
 'no': "Gjør aldri vondt, beste servicen jeg sverger.",
 'da': "Gør aldrig ondt, bedste service jeg sværger.",
 'fi': "Ei koskaan satu, paras palvelu vannon.",
 'ru': "Никогда не больно, честное слово — лучший сервис.",
 'de': "Tut nie weh, bester Service, ich schwöre.",
 'pl': "Nigdy nie boli, najlepsza obsługa, przysięgam.",
},

("Thomas Poulsen", 202500): {   # en
 'sv': "Alltid bra.",
 'no': "Alltid bra.",
 'da': "Altid godt.",
 'fi': "Aina hyvää.",
 'ru': "Всегда хорошо.",
 'de': "Immer gut.",
 'pl': "Zawsze dobrze.",
},

("Mahdiar Hajjarha", 202500): {   # en
 'sv': "Bra tatuering, inshallah.",
 'no': "Bra tatovering, inshallah.",
 'da': "God tatovering, inshallah.",
 'fi': "Hyvä tatuointi, inshallah.",
 'ru': "Хорошая татуировка, иншаллах.",
 'de': "Gutes Tattoo, inshallah.",
 'pl': "Dobry tatuaż, inszallah.",
},

("Dani", 202400): {   # en
 'sv': "Jag och mina vänner gick runt och hittade det här tatueringsstället, så vi ville kolla in det eftersom vi ville göra nya tatueringar och piercingar. De anställda tog emot oss jättebra och vi hade alltid trevliga samtal. Två av mina vänner gjorde tatueringar och de var riktigt nöjda med resultaten. Alla mina vänner tog också hål i öronen. Jag ville ha en läpppiercing och läkningen har varit smärtfri och enkel!! De vet vad de gör och är väldigt begåvade.",
 'no': "Jeg og vennene mine gikk rundt og fant dette tatoveringsstedet, så vi ville sjekke det ut siden vi ville ta nye tatoveringer og piercinger. De ansatte tok imot oss kjempebra, og vi hadde alltid hyggelige samtaler. To av vennene mine tok tatoveringer og var virkelig fornøyde med resultatene. Alle vennene mine tok også hull i ørene. Jeg ville ha en leppepiercing, og tilhelingen har vært smertefri og enkel!! De vet hva de gjør og er svært talentfulle.",
 'da': "Mig og mine venner gik rundt og fandt dette tatoveringssted, så vi ville kigge ind, siden vi gerne ville have nye tatoveringer og piercinger. De ansatte tog rigtig godt imod os, og vi havde altid hyggelige samtaler. To af mine venner fik tatoveringer og var virkelig tilfredse med resultaterne. Alle mine venner fik også huller i ørerne. Jeg ville have en læbepiercing, og helingen har været smertefri og nem!! De ved, hvad de laver, og er meget dygtige.",
 'fi': "Minä ja ystäväni kuljeskelimme ja löysimme tämän tatuointiliikkeen, joten halusimme käydä katsomassa, koska halusimme uusia tatuointeja ja lävistyksiä. Työntekijät ottivat meidät todella hyvin vastaan ja juttelimme aina mukavasti. Kaksi ystävääni otti tatuoinnit ja olivat tosi tyytyväisiä tuloksiin. Kaikki ystäväni ottivat myös korvalävistykset. Minä halusin huulilävistyksen, ja paraneminen on ollut kivutonta ja helppoa!! He tietävät mitä tekevät ja ovat hyvin lahjakkaita.",
 'ru': "Мы с друзьями гуляли и наткнулись на этот тату-салон, решили зайти, потому что хотели новые татуировки и пирсинг. Сотрудники встретили нас очень тепло, и разговоры всегда были приятными. Двое моих друзей сделали татуировки и остались очень довольны результатом. Все мои друзья ещё проколол�� уши. Я хотела пирсинг губы, и заживление прошло безболезненно и легко!! Они знают своё дело и очень талантливы.",
 'de': "Meine Freunde und ich sind herumgelaufen und haben dieses Tattoo-Studio gefunden, also wollten wir es uns ansehen, weil wir neue Tattoos und Piercings wollten. Die Mitarbeiter haben uns sehr herzlich empfangen und wir hatten immer nette Gespräche. Zwei meiner Freunde haben sich tätowieren lassen und waren mit den Ergebnissen wirklich zufrieden. Alle meine Freunde haben sich außerdem die Ohren stechen lassen. Ich wollte ein Lippenpiercing, und die Heilung war schmerzfrei und unkompliziert!! Sie wissen, was sie tun, und sind sehr talentiert.",
 'pl': "Chodziliśmy z przyjaciółmi po okolicy i znaleźliśmy to studio tatuażu, więc chcieliśmy je sprawdzić, bo mieliśmy ochotę na nowe tatuaże i kolczyki. Pracownicy przyjęli nas bardzo serdecznie i zawsze mieliśmy miłe rozmowy. Dwoje moich znajomych zrobiło tatuaże i byli naprawdę zadowoleni z efektów. Wszyscy moi znajomi przekłuli też uszy. Ja chciałam kolczyk w wardze i gojenie było bezbolesne i łatwe!! Oni wiedzą, co robią, i są bardzo utalentowani.",
},

("Alina", 202400): {   # en
 'sv': "De trevligaste människorna någonsin. De anställda var så snälla och roliga och pratsamma, vilket gjorde att jag och mina vänner bara gick till dem för piercingar och tatueringar under vår semester 5/5. Studion var mycket fin. Personen som tatuerade mig och min vän gjorde ett fantastiskt jobb på under 30 minuter. Kommer definitivt tillbaka nästa år.",
 'no': "De hyggeligste menneskene noensinne. De ansatte var så snille og morsomme og pratsomme, så jeg og vennene mine gikk bare til dem for piercinger og tatoveringer i ferien 5/5. Studioet var veldig fint. Personen som tatoverte meg og vennen min gjorde en fantastisk jobb på under 30 minutter. Kommer definitivt tilbake neste år.",
 'da': "De sødeste mennesker nogensinde. De ansatte var så søde og sjove og snaksalige, så jeg og mine venner gik kun til dem efter piercinger og tatoveringer i ferien 5/5. Studiet var meget flot. Personen, der tatoverede mig og min ven, lavede et fantastisk stykke arbejde på under 30 minutter. Kommer helt sikkert igen til næste år.",
 'fi': "Mukavimpia ihmisiä ikinä. Työntekijät olivat niin kivoja, hauskoja ja juttelevia, että minä ja ystäväni kävimme lomalla vain heillä lävistyksissä ja tatuoinneissa 5/5. Studio oli hyvin siisti. Henkilö, joka tatuoi minut ja ystäväni, teki mahtavaa työtä alle 30 minuutissa. Tulemme ehdottomasti takaisin ensi vuonna.",
 'ru': "Самые приятные люди на свете. Сотрудники были такие милые, весёлые и общительные, что мы с друзьями за весь отпуск ходили за пирсингом и татуировками только к ним, 5/5. Студия очень красивая. Мастер, который делал татуировки мне и моей подруге, справился великолепно меньше чем за 30 минут. В следующем году обязательно вернёмся.",
 'de': "Die nettesten Menschen überhaupt. Die Mitarbeiter waren so freundlich, lustig und gesprächig, dass meine Freunde und ich im Urlaub für Piercings und Tattoos nur zu ihnen gegangen sind, 5/5. Das Studio war sehr schön. Die Person, die mich und meine Freundin tätowiert hat, hat in unter 30 Minuten großartige Arbeit geleistet. Kommen nächstes Jahr auf jeden Fall wieder.",
 'pl': "Najmilsi ludzie, jakich spotkałam. Pracownicy byli tak sympatyczni, zabawni i rozmowni, że przez cały urlop chodziliśmy z przyjaciółmi po kolczyki i tatuaże tylko do nich, 5/5. Studio było bardzo ładne. Osoba, która tatuowała mnie i moją przyjaciółkę, wykonała świetną pracę w niecałe 30 minut. Na pewno wrócimy w przyszłym roku.",
},

("Murat Bulan", 202400): {   # tr
 'sv': "Verkligen ett otroligt ställe, och allt är grundligt sterilt. Jag vill också tacka studion för den varma servicen och den anmärkningsvärda gästfriheten. Om du vill ha en tatuering i Alanya och fortfarande inte bestämt dig, är det här den bästa adressen du kan gå till.",
 'no': "Virkelig et utrolig sted, og alt er grundig sterilt. Jeg vil også takke studioet for den varme servicen og den bemerkelsesverdige gjestfriheten. Hvis du vil ha en tatovering i Alanya og fortsatt ikke har bestemt deg, er dette den beste adressen du kan oppsøke.",
 'da': "Virkelig et utroligt sted, og alt er grundigt sterilt. Jeg vil også takke studiet for den varme service og den bemærkelsesværdige gæstfrihed. Hvis du vil have en tatovering i Alanya og stadig ikke har besluttet dig, er dette den bedste adresse, du kan gå til.",
 'fi': "Todella uskomaton paikka, ja kaikki on perusteellisen steriiliä. Haluan myös kiittää studiota lämpimästä palvelusta ja huomattavasta vieraanvaraisuudesta. Jos haluat tatuoinnin Alanyassa etkä ole vielä päättänyt, tämä on paras osoite, johon voit mennä.",
 'ru': "Поистине невероятное место, и всё тщательно стерильно. Хочу также поблагодарить студию за тёплое обслуживание и редкое гостеприимство. Если вы хотите татуировку в Аланье и ещё не определились — это лучший адрес.",
 'de': "Wirklich ein unglaublicher Ort, und alles ist gründlich steril. Ich möchte dem Studio auch für den herzlichen Service und die bemerkenswerte Gastfreundschaft danken. Wenn du in Alanya ein Tattoo möchtest und dich noch nicht entschieden hast, ist das die beste Adresse.",
 'pl': "Naprawdę niesamowite miejsce, a wszystko jest dokładnie sterylne. Chcę też podziękować studiu za serdeczną obsługę i wyjątkową gościnność. Jeśli chcesz tatuaż w Alanyi i wciąż się wahasz, to najlepszy adres, pod jaki możesz trafić.",
},

("Mehmet Özkeçecigil", 202400): {   # tr
 'sv': "Den bästa studion du hittar i Alanya, för alla är varma och servicen är bra. Vill du gå därifrån nöjd är Medussa Tattoo det enda stället att gå till.",
 'no': "Det beste studioet du finner i Alanya, for alle er varme og servicen er god. Vil du gå derfra fornøyd, er Medussa Tattoo det eneste stedet å gå.",
 'da': "Det bedste studie du finder i Alanya, for alle er varme og servicen er god. Vil du gå derfra glad, er Medussa Tattoo det eneste sted at gå hen.",
 'fi': "Paras studio, jonka Alanyasta löydät, koska kaikki ovat lämpimiä ja palvelu on hyvää. Jos haluat lähteä tyytyväisenä, Medussa Tattoo on ainoa paikka.",
 'ru': "Лучшая студия, какую найдёте в Аланье, потому что все здесь радушные и сервис хороший. Если хотите уйти довольным — Medussa Tattoo единственный адрес.",
 'de': "Das beste Studio, das du in Alanya findest, denn alle sind herzlich und der Service ist gut. Wenn du zufrieden hinausgehen willst, ist Medussa Tattoo die einzige Adresse.",
 'pl': "Najlepsze studio, jakie znajdziesz w Alanyi, bo wszyscy są serdeczni, a obsługa dobra. Jeśli chcesz wyjść zadowolony, Medussa Tattoo to jedyne miejsce.",
},

("Ulusky Academy", 202400): {   # tr
 'sv': "En väletablerad studio med djupa rötter och utmärkt hantverk.",
 'no': "Et veletablert studio med dype røtter og utmerket håndverk.",
 'da': "Et veletableret studie med dybe rødder og fremragende håndværk.",
 'fi': "Vakiintunut, pitkät perinteet omaava studio ja erinomaista käsityötä.",
 'ru': "Давно работающая студия с серьёзной школой и отличным мастерством.",
 'de': "Ein alteingesessenes Studio mit tiefen Wurzeln und ausgezeichnetem Handwerk.",
 'pl': "Studio z długą tradycją i głębokimi korzeniami, doskonałe rzemiosło.",
},

("Liia Järvsoo-Jürgenson", 202400): {   # en
 'sv': "Bästa stället i Alanya!",
 'no': "Beste stedet i Alanya!",
 'da': "Bedste sted i Alanya!",
 'fi': "Alanyan paras paikka!",
 'ru': "Лучшее место в Аланье!",
 'de': "Bester Ort in Alanya!",
 'pl': "Najlepsze miejsce w Alanyi!",
},

("Ümit Arslan", 202400): {   # en
 'sv': "Bästa studion i stan... steril studio, perfekt arbete och fantastisk service...",
 'no': "Beste studioet i byen... sterilt studio, perfekt arbeid og fantastisk service...",
 'da': "Byens bedste studie... sterilt studie, perfekt arbejde og fantastisk service...",
 'fi': "Kaupungin paras studio... steriili studio, täydellistä työtä ja mahtava palvelu...",
 'ru': "Лучшая студия в городе... стерильная студия, идеальная работа и отличный сервис...",
 'de': "Bestes Studio der Stadt... steriles Studio, perfekte Arbeit und fantastischer Service...",
 'pl': "Najlepsze studio w mieście... sterylne studio, perfekcyjna praca i świetna obsługa...",
},

("Фёдор Емельяненко", 202400): {   # ru
 'sv': "Allt är toppen — Alexander kan sitt yrke.",
 'no': "Alt er topp — Alexander kan faget sitt.",
 'da': "Alt er fint — Alexander kan sit fag.",
 'fi': "Kaikki on huippua — Alexander osaa ammattinsa.",
 'ru': "Всё отлично — Александр знает своё дело.",
 'de': "Alles super — Alexander versteht sein Handwerk.",
 'pl': "Wszystko świetnie — Alexander zna się na swoim fachu.",
},

("Astrid Reijs", 202400): {   # nl
 'sv': "Fick en mycket vacker cover-up-tatuering gjord till ett bra pris.",
 'no': "Fikk en veldig vakker cover-up-tatovering til en god pris.",
 'da': "Fik en meget smuk cover-up-tatovering lavet til en god pris.",
 'fi': "Sain todella kauniin cover up -tatuoinnin hyvään hintaan.",
 'ru': "Сделала очень красивое перекрытие старой татуировки по хорошей цене.",
 'de': "Habe ein sehr schönes Cover-up-Tattoo zu einem guten Preis machen lassen.",
 'pl': "Zrobiłam bardzo ładny cover-up w dobrej cenie.",
},

("Natalia Woronkiewicz", 202400): {   # pl
 'sv': "Tyvärr rekommenderar jag det inte. Jag letar just nu efter någon i Polen som kan rätta till det här sneda mästerverket.",
 'no': "Dessverre anbefaler jeg det ikke. Jeg leter akkurat nå etter noen i Polen som kan rette opp dette skjeve mesterverket.",
 'da': "Desværre kan jeg ikke anbefale det. Jeg leder lige nu efter nogen i Polen, der kan rette dette skæve mesterværk op.",
 'fi': "Valitettavasti en suosittele. Etsin parhaillaan Puolasta jotakuta, joka korjaisi tämän vinon mestariteoksen.",
 'ru': "К сожалению, не рекомендую. Сейчас ищу в Польше кого-нибудь, кто исправит этот кривой шедевр.",
 'de': "Leider kann ich es nicht empfehlen. Ich suche gerade jemanden in Polen, der dieses schiefe Meisterwerk korrigieren kann.",
 'pl': "Niestety nie polecam. Obecnie szukam kogoś w Polsce, kto poprawi to krzywe arcydzieło.",
},

("Fırat", 202300): {   # tr
 'sv': "Alanyas äldsta tatueringsstudio och en storartad verkstad. Uppmärksamheten, omsorgen, hygienen — högsta betyg på allt. Den förtjänar de fem stjärnorna och mer därtill.",
 'no': "Alanyas eldste tatoveringsstudio og et storartet verksted. Oppmerksomheten, omsorgen, hygienen — toppkarakter på alt. Det fortjener de fem stjernene og vel så det.",
 'da': "Alanyas ældste tatoveringsstudie og et storslået værksted. Opmærksomheden, omhuen, hygiejnen — topkarakter hele vejen. Det fortjener de fem stjerner og mere til.",
 'fi': "Alanyan vanhin tatuointistudio ja upea työpaja. Huomaavaisuus, huolellisuus, hygienia — täydet pisteet kaikesta. Ansaitsee viisi tähteä ja enemmänkin.",
 'ru': "Старейшая тату-студия Аланьи и великолепная мастерская. Внимание, забота, гигиена — везде высший балл. Заслуживает пяти звёзд и даже больше.",
 'de': "Das älteste Tattoo-Studio in Alanya und eine großartige Werkstatt. Die Aufmerksamkeit, die Sorgfalt, die Hygiene — überall Bestnoten. Es verdient die fünf Sterne und mehr.",
 'pl': "Najstarsze studio tatuażu w Alanyi i wspaniały warsztat. Uwaga, staranność, higiena — wszędzie najwyższe noty. Zasługuje na pięć gwiazdek i więcej.",
},

("Adrian Istrate", 202300): {   # en
 'sv': "Tack så mycket!!! Artisterna är fantastiska, snabba och väldigt begåvade. Priserna är också fördelaktiga. Stället är grymt och resten av personalen är vänlig. Upplevelsen var jättebra — under tiden jag fick vänta kändes det som att jag var en del av familjen. Ägaren är också mycket hjälpsam, han hjälpte oss till och med med rekommendationer och bra tips för resten av semestern.",
 'no': "Tusen takk!!! Artistene er fantastiske, raske og veldig talentfulle. Prisene er også gunstige. Stedet er råbra, og resten av personalet er vennlig. Opplevelsen var flott — mens jeg ventet, føltes det som om jeg var en del av familien. Eieren er også svært hjelpsom, han hjalp oss til og med med anbefalinger og gode tips for resten av ferien.",
 'da': "Mange tak!!! Kunstnerne er fantastiske, hurtige og meget talentfulde. Priserne er også fordelagtige. Stedet er fedt, og resten af personalet er venligt. Oplevelsen var super — mens jeg ventede, følte jeg mig som en del af familien. Ejeren er også meget hjælpsom, han hjalp os endda med anbefalinger og gode tips til resten af ferien.",
 'fi': "Suurkiitos!!! Taiteilijat ovat mahtavia, nopeita ja hyvin lahjakkaita. Hinnatkin ovat edulliset. Paikka on upea ja muu henkilökunta ystävällistä. Kokemus oli hieno — odotellessani tuntui kuin olisin ollut osa perhettä. Omistaja on myös hyvin avulias, hän auttoi meitä jopa suosituksilla ja hyvillä vinkeillä loman loppuosaa varten.",
 'ru': "Огромное спасибо!!! Мастера прекрасные, быстрые и очень талантливые. Цены тоже выгодные. Место отличное, и остальной персонал приветливый. Впечатления замечательные — пока я ждал, чувствовал себя частью семьи. Владелец тоже очень отзывчивый, он даже помог нам советами и подсказками на оставшуюся часть отпуска.",
 'de': "Vielen Dank!!! Die Artists sind großartig, schnell und sehr talentiert. Die Preise sind auch günstig. Der Laden ist klasse und das übrige Personal freundlich. Das Erlebnis war super — während ich warten musste, fühlte ich mich wie ein Teil der Familie. Der Inhaber ist ebenfalls sehr hilfsbereit, er hat uns sogar mit Empfehlungen und guten Tipps für den Rest des Urlaubs geholfen.",
 'pl': "Wielkie dzięki!!! Artyści są świetni, szybcy i bardzo utalentowani. Ceny też korzystne. Miejsce jest super, a reszta personelu życzliwa. Doświadczenie było wspaniałe — w czasie oczekiwania czułem się jak część rodziny. Właściciel jest również bardzo pomocny, pomógł nam nawet polecając miejsca i dając dobre wskazówki na resztę wakacji.",
},

("Anastasia", 202300): {   # en
 'sv': "Igår gick vi till salongen och tog navel- och bröstvårtspiercing. Min syster och jag är otroligt glada och tacksamma för professionalismen hos mästaren som gjorde hålen. Helt smärtfritt, snabbt, högkvalitativt och rent. Vill du ha en piercing, kom bara hit, betyg 10/10. Tack så mycket.",
 'no': "I går dro vi til salongen og tok navle- og brystvortepiercing. Søsteren min og jeg er utrolig glade og takknemlige for profesjonaliteten til mesteren som gjorde hullene. Helt smertefritt, raskt, av høy kvalitet og rent. Vil du ha en piercing, kom bare hit, karakter 10/10. Tusen takk.",
 'da': "I går tog vi til salonen og fik navle- og brystvortepiercing. Min søster og jeg er utroligt glade og taknemmelige for professionalismen hos den mester, der lavede hullerne. Helt smertefrit, hurtigt, høj kvalitet og rent. Vil du have en piercing, så kom kun her, karakter 10/10. Mange tak.",
 'fi': "Eilen menimme liikkeeseen ja otimme napa- ja nännilävistykset. Siskoni ja minä olemme uskomattoman iloisia ja kiitollisia lävistykset tehneen mestarin ammattitaidosta. Täysin kivutonta, nopeaa, laadukasta ja siistiä. Jos haluat lävistyksen, tule vain tänne, arvosana 10/10. Kiitos paljon.",
 'ru': "Вчера мы пришли в салон и сделали проколы пупка и соска. Мы с сестрой невероятно рады и благодарны за профессионализм мастера, который нас проколол. Абсолютно безболезненно, быстро, качественно и чисто. Хотите пирсинг — идите только сюда, оценка 10/10. Большое спасибо.",
 'de': "Gestern waren wir im Salon und haben uns Bauchnabel und Brustwarze piercen lassen. Meine Schwester und ich sind unglaublich froh und dankbar für die Professionalität des Meisters, der die Stiche gesetzt hat. Völlig schmerzfrei, schnell, hochwertig und sauber. Wer ein Piercing will, kommt nur hierher, Bewertung 10/10. Vielen Dank.",
 'pl': "Wczoraj poszłyśmy do salonu i zrobiłyśmy kolczyk w pępku i w brodawce. Moja siostra i ja jesteśmy niesamowicie zadowolone i wdzięczne za profesjonalizm mistrza, który wykonał przekłucia. Zupełnie bezboleśnie, szybko, wysokiej jakości i czysto. Jeśli chcesz kolczyk, przychodź tylko tutaj, ocena 10/10. Wielkie dzięki.",
},

("Caroline Hegrenes", 202300): {   # en
 'sv': "Bästa tatuerings- och piercingstudion! Alla är hjälpsamma och mycket professionella. Skulle rekommendera det här stället 10/10.",
 'no': "Beste tatoverings- og piercingstudio! Alle er hjelpsomme og svært profesjonelle. Jeg vil anbefale dette stedet 10/10.",
 'da': "Bedste tatoverings- og piercingstudie! Alle er hjælpsomme og meget professionelle. Vil anbefale dette sted 10/10.",
 'fi': "Paras tatuointi- ja lävistysstudio! Kaikki ovat avuliaita ja hyvin ammattitaitoisia. Suosittelisin tätä paikkaa 10/10.",
 'ru': "Лучшая тату- и пирсинг-студия! Все отзывчивые и очень профессиональные. Рекомендую это место 10/10.",
 'de': "Bestes Tattoo- und Piercingstudio! Alle sind hilfsbereit und sehr professionell. Würde diesen Ort mit 10/10 empfehlen.",
 'pl': "Najlepsze studio tatuażu i piercingu! Wszyscy są pomocni i bardzo profesjonalni. Poleciłabym to miejsce 10/10.",
},

("Diana Jurczyk", 202400): {   # en
 'sv': "Mycket bra upplevelse. De var väldigt rara och tålmodiga. Skulle definitivt rekommendera det här stället!!",
 'no': "Veldig god opplevelse. De var svært hyggelige og tålmodige. Vil absolutt anbefale dette stedet!!",
 'da': "Meget god oplevelse. De var meget søde og tålmodige. Vil bestemt anbefale dette sted!!",
 'fi': "Todella hyvä kokemus. He olivat hyvin mukavia ja kärsivällisiä. Suosittelisin tätä paikkaa ehdottomasti!!",
 'ru': "Очень хороший опыт. Они были очень милыми и терпеливыми. Однозначно рекомендую это место!!",
 'de': "Sehr gute Erfahrung. Sie waren sehr nett und geduldig. Würde diesen Ort auf jeden Fall empfehlen!!",
 'pl': "Bardzo dobre doświadczenie. Byli bardzo mili i cierpliwi. Zdecydowanie polecam to miejsce!!",
},

("Anette Pedersen", 202300): {   # da
 'sv': "Jag har blivit tatuerad där två gånger och går dit för tredje gången nästa vecka. Jag går ner idag för att ordna det. 100 % i sin ordning.",
 'no': "Jeg har blitt tatovert der to ganger og drar dit for tredje gang neste uke. Jeg går ned i dag for å avtale det. 100 % i orden.",
 'da': "Jeg er blevet tatoveret der to gange og skal dertil for tredje gang i næste uge. Jeg går derned i dag for at aftale det. 100 % i orden.",
 'fi': "Minut on tatuoitu siellä kahdesti ja menen kolmannen kerran ensi viikolla. Käyn tänään sopimassa siitä. 100 % kunnossa.",
 'ru': "Я делала там татуировку дважды и на следующей неделе иду в третий раз. Сегодня зайду договориться. 100 % всё в порядке.",
 'de': "Ich habe mich dort zweimal tätowieren lassen und gehe nächste Woche zum dritten Mal hin. Heute gehe ich runter, um es auszumachen. 100 % in Ordnung.",
 'pl': "Robiłam tam tatuaż dwa razy, a w przyszłym tygodniu idę po raz trzeci. Dziś schodzę, żeby to ustalić. 100 % w porządku.",
},

("Katy Vasileva", 202300): {   # ru
 'sv': "Lät ta hål i min dotters öron. Ett mycket rent ställe med vänlig personal. De gjorde det snabbt och smärtfritt.",
 'no': "Fikk tatt hull i ørene til datteren min. Et veldig rent sted med vennlig personale. De gjorde det raskt og smertefritt.",
 'da': "Fik taget hul i min datters ører. Et meget rent sted med venligt personale. De gjorde det hurtigt og smertefrit.",
 'fi': "Teetin tyttäreni korvakorvien lävistykset. Hyvin siisti paikka ja ystävällinen henkilökunta. He tekivät sen nopeasti ja kivuttomasti.",
 'ru': "Прокалывали уши дочери. Очень чистое место с приветливым персоналом. Сделали быстро и безболезненно.",
 'de': "Habe meiner Tochter die Ohren stechen lassen. Ein sehr sauberer Ort mit freundlichem Personal. Sie haben es schnell und schmerzfrei gemacht.",
 'pl': "Przekłuwaliśmy córce uszy. Bardzo czyste miejsce z życzliwym personelem. Zrobili to szybko i bezboleśnie.",
},

("Per Olav Kjæmperud", 202400): {   # en
 'sv': "Tog min första tatuering där i september förra året. Mina intryck av studion är fantastiska! Toppservice från personalen och en grym tatuerare gjorde min sleeve! Jag har fått många komplimanger för den.",
 'no': "Tok min første tatovering der i september i fjor. Inntrykkene mine av studioet er fantastiske! Toppservice fra personalet, og en knallgod tatovør laget sleeven min! Jeg har fått mange komplimenter for den.",
 'da': "Fik min første tatovering der i september sidste år. Mine indtryk af studiet er fantastiske! Topservice fra personalet, og en skidegod tatovør lavede min sleeve! Jeg har fået mange komplimenter for den.",
 'fi': "Otin ensimmäisen tatuointini siellä viime vuoden syyskuussa. Vaikutelmani studiosta ovat mahtavat! Huippupalvelu henkilökunnalta ja loistava tatuoija teki hihani! Olen saanut siitä paljon kehuja.",
 'ru': "Сделал там свою первую татуировку в сентябре прошлого года. Впечатления от студии потрясающие! Отличный сервис от персонала, а рукав мне делал прекрасный мастер! Мне не раз делали комплименты за него.",
 'de': "Habe mein erstes Tattoo dort im September letzten Jahres machen lassen. Meine Eindrücke vom Studio sind großartig! Top-Service vom Personal, und ein super Tätowierer hat meinen Sleeve gemacht! Ich habe schon viele Komplimente dafür bekommen.",
 'pl': "Zrobiłem tam swój pierwszy tatuaż we wrześniu zeszłego roku. Moje wrażenia ze studia są świetne! Topowa obsługa personelu, a rękaw robił mi znakomity tatuażysta! Dostałem za niego wiele komplementów.",
},

("Emmson", 202300): {   # en
 'sv': "Ärligt talat det sämsta tatueringsstället i Alanya, jag skulle inte ens gett en stjärna om det gick. Tatuerarna är oerfarna och arbetet de visar upp i salongen är definitivt inte något de gjort tidigare. Jag besökte ungefär 3 olika under min vistelse och det här måste vara det sämsta hittills. Rekommenderar att fråga runt först.",
 'no': "Ærlig talt det dårligste tatoveringsstedet i Alanya, jeg ville ikke engang gitt én stjerne om det gikk an. Tatovørene er uerfarne, og arbeidet de viser fram i salongen er definitivt ikke noe de har laget før. Jeg var innom rundt 3 forskjellige i løpet av oppholdet, og dette må være det dårligste så langt. Anbefaler å høre seg rundt først.",
 'da': "Ærligt talt det dårligste tatoveringssted i Alanya, jeg ville ikke engang have givet én stjerne, hvis det var muligt. Tatovørerne er uerfarne, og det arbejde, de viser frem i salonen, er bestemt ikke noget, de har lavet før. Jeg var omkring 3 forskellige steder under mit ophold, og dette må være det dårligste indtil videre. Anbefaler at spørge sig for først.",
 'fi': "Rehellisesti sanoen Alanyan huonoin tatuointipaikka, en olisi antanut edes yhtä tähteä, jos se olisi mahdollista. Tatuoijat ovat kokemattomia, eikä liikkeessä esillä oleva työ ole varmasti heidän tekemäänsä. Kävin lomani aikana noin kolmessa eri paikassa, ja tämä on toistaiseksi huonoin. Suosittelen kyselemään ensin muilta.",
 'ru': "Честно говоря, худшее тату-место в Аланье, я бы и одной звезды не поставил, если бы было можно. Мастера неопытные, а работы, которые висят по салону, точно сделаны не ими. За поездку я зашёл примерно в три разных салона, и этот пока худший. Советую сначала поспрашивать.",
 'de': "Ehrlich gesagt der schlechteste Tattoo-Laden in Alanya, ich hätte nicht einmal einen Stern gegeben, wenn das ginge. Die Tätowierer sind unerfahren, und die Arbeiten, die im Laden hängen, haben sie mit Sicherheit nicht gemacht. Ich war während meines Aufenthalts in etwa 3 verschiedenen, und das hier ist bisher das schlechteste. Ich empfehle, sich vorher umzuhören.",
 'pl': "Szczerze mówiąc najgorsze miejsce na tatuaż w Alanyi, nie dałbym nawet jednej gwiazdki, gdyby się dało. Tatuażyści są niedoświadczeni, a prace, które wiszą w salonie, na pewno nie są ich autorstwa. W czasie pobytu byłem w około 3 różnych i to jak dotąd najgorsze. Radzę najpierw popytać.",
},

("Jeanette Jensen", 202200): {   # en
 'sv': "Nöjda kunder. Vi fick två mycket fina och professionellt gjorda tatueringar. Trevlig och ren studio och hjälpsam personal.",
 'no': "Fornøyde kunder. Vi fikk to veldig fine og profesjonelt utførte tatoveringer. Hyggelig og rent studio og hjelpsomt personale.",
 'da': "Tilfredse kunder. Vi fik to meget flotte og professionelt udførte tatoveringer. Rart og rent studie og hjælpsomt personale.",
 'fi': "Tyytyväisiä asiakkaita. Saimme kaksi todella hienoa ja ammattimaisesti tehtyä tatuointia. Mukava ja siisti studio sekä avulias henkilökunta.",
 'ru': "Довольные клиенты. Мы сделали две очень красивые и профессионально выполненные татуировки. Приятная и чистая студия и отзывчивый персонал.",
 'de': "Zufriedene Kunden. Wir haben zwei sehr schöne und professionell gemachte Tattoos bekommen. Schönes und sauberes Studio und hilfsbereites Personal.",
 'pl': "Zadowoleni klienci. Zrobiliśmy dwa bardzo ładne i profesjonalnie wykonane tatuaże. Przyjemne i czyste studio oraz pomocny personel.",
},

("Marieke Hoogland", 202200): {   # nl
 'sv': "Professionell och vänlig personal. Ett mycket rent ställe — jag skulle definitivt komma tillbaka igen.",
 'no': "Profesjonelt og vennlig personale. Et veldig rent sted — jeg ville definitivt kommet tilbake igjen.",
 'da': "Professionelt og venligt personale. Et meget rent sted — jeg ville bestemt komme igen.",
 'fi': "Ammattitaitoinen ja ystävällinen henkilökunta. Hyvin siisti paikka — tulisin ehdottomasti uudelleen.",
 'ru': "Профессиональный и приветливый персонал. Очень чистое место — я бы точно пришла снова.",
 'de': "Professionelles und freundliches Personal. Ein sehr sauberer Ort — ich würde auf jeden Fall wiederkommen.",
 'pl': "Profesjonalny i życzliwy personel. Bardzo czyste miejsce — na pewno przyszłabym ponownie.",
},

("Ewa Pützfeld", 202200): {   # de
 'sv': "Är du i Alanya måste du absolut gå dit! Bästa tatueringsstudion i Alanya!",
 'no': "Er du i Alanya, må du absolutt dra dit! Beste tatoveringsstudio i Alanya!",
 'da': "Er du i Alanya, skal du absolut tage derhen! Bedste tatoveringsstudie i Alanya!",
 'fi': "Jos olet Alanyassa, sinne on ehdottomasti mentävä! Alanyan paras tatuointistudio!",
 'ru': "Если вы в Аланье, туда обязательно нужно зайти! Лучшая тату-студия Аланьи!",
 'de': "Wenn du in Alanya bist, musst du unbedingt hingehen! Bestes Tattoo-Studio in Alanya!",
 'pl': "Jeśli jesteś w Alanyi, koniecznie musisz tam pójść! Najlepsze studio tatuażu w Alanyi!",
},

("UCAN Pijama", 202100): {   # tr
 'sv': "Den enda adressen för kvalitet och förtroende.",
 'no': "Den ene adressen for kvalitet og tillit.",
 'da': "Den eneste adresse for kvalitet og tillid.",
 'fi': "Ainoa osoite laadulle ja luottamukselle.",
 'ru': "Единственный адрес, где качество и доверие.",
 'de': "Die eine Adresse für Qualität und Vertrauen.",
 'pl': "Jedyny adres dla jakości i zaufania.",
},

("Klaus Nussel", 201900): {   # de
 'sv': "För att jag är mycket nöjd med teamet. Och har varit det i 15 år. Jag hittade vänner där och jag kommer att fortsätta besöka dem.",
 'no': "Fordi jeg er veldig fornøyd med teamet. Og har vært det i 15 år. Jeg fant venner der, og jeg kommer til å fortsette å besøke dem.",
 'da': "Fordi jeg er meget tilfreds med teamet. Og har været det i 15 år. Jeg fandt venner der, og jeg bliver ved med at besøge dem.",
 'fi': "Koska olen hyvin tyytyväinen tiimiin. Ja olen ollut 15 vuotta. Löysin sieltä ystäviä ja käyn heidän luonaan jatkossakin.",
 'ru': "Потому что я очень доволен командой. И так уже 15 лет. Я нашёл там друзей и буду продолжать к ним приезжать.",
 'de': "Weil ich mit dem Team sehr zufrieden bin. Und das seit 15 Jahren. Ich habe dort Freunde gefunden und werde sie weiterhin besuchen.",
 'pl': "Bo jestem bardzo zadowolony z zespołu. I to od 15 lat. Znalazłem tam przyjaciół i nadal będę ich odwiedzać.",
},

("Christopher Müller", 201900): {   # de
 'sv': "En mycket bra tatueringsstudio. Rent rakt igenom och högkvalitativt arbete!",
 'no': "Et veldig godt tatoveringsstudio. Rent hele veien og arbeid av høy kvalitet!",
 'da': "Et meget godt tatoveringsstudie. Rent hele vejen igennem og arbejde af høj kvalitet!",
 'fi': "Erittäin hyvä tatuointistudio. Puhdasta läpeensä ja laadukasta työtä!",
 'ru': "Очень хорошая тату-студия. Всюду чисто и работа качественная!",
 'de': "Ein sehr gutes Tattoo-Studio. Durchweg sauber und hochwertige Arbeit!",
 'pl': "Bardzo dobre studio tatuażu. Wszędzie czysto i wysokiej jakości praca!",
},

("Ally Åkesson", 201900): {   # sv
 'sv': "Stället att gå till om du ska tatuera eller pierca dig!! Oerhört professionellt och trevligt — jag rekommenderar det!",
 'no': "Stedet å dra til hvis du skal tatovere eller pierce deg!! Ekstremt profesjonelt og hyggelig — jeg anbefaler det!",
 'da': "Stedet at tage hen, hvis du skal tatoveres eller piercet!! Yderst professionelt og rart — jeg anbefaler det!",
 'fi': "Se paikka, johon mennä, jos otat tatuoinnin tai lävistyksen!! Äärimmäisen ammattimaista ja mukavaa — suosittelen!",
 'ru': "То самое место, если собираетесь сделать татуировку или пирсинг!! Крайне профессионально и приятно — рекомендую!",
 'de': "Die Adresse, wenn du dich tätowieren oder piercen lassen willst!! Äußerst professionell und angenehm — ich empfehle es!",
 'pl': "To miejsce, do którego trzeba iść po tatuaż albo kolczyk!! Niezwykle profesjonalnie i przyjemnie — polecam!",
},

("Robert", 201900): {   # no
 'sv': "För att de är skickliga på att göra tatueringar.",
 'no': "Fordi de er dyktige til å lage tatoveringer.",
 'da': "Fordi de er dygtige til at lave tatoveringer.",
 'fi': "Koska he ovat taitavia tekemään tatuointeja.",
 'ru': "Потому что они умеют делать татуировки.",
 'de': "Weil sie gut darin sind, Tattoos zu machen.",
 'pl': "Bo są dobrzy w robieniu tatuaży.",
},

("Vedat Odabaşı", 201900): {   # tr
 'sv': "De gör fina tatueringar.",
 'no': "De lager fine tatoveringer.",
 'da': "De laver flotte tatoveringer.",
 'fi': "He tekevät hienoja tatuointeja.",
 'ru': "Они делают хорошие татуировки.",
 'de': "Sie machen schöne Tattoos.",
 'pl': "Robią ładne tatuaże.",
},

("Haydar Coşan", 201800): {   # tr
 'sv': "Ett utmärkt ställe att tatuera sig på. Hygieniskt, rimligt prissatt, och servicen kommer från artig personal som talar främmande språk.",
 'no': "Et utmerket sted å ta tatovering. Hygienisk, rimelig priset, og servicen kommer fra høflig personale som snakker fremmedspråk.",
 'da': "Et fremragende sted at blive tatoveret. Hygiejnisk, rimeligt prissat, og servicen kommer fra høfligt personale, der taler fremmedsprog.",
 'fi': "Erinomainen paikka ottaa tatuointi. Hygieeninen, kohtuuhintainen, ja palvelun antaa kohtelias, vieraita kieliä puhuva henkilökunta.",
 'ru': "Отличное место, чтобы сделать татуировку. Гигиенично, цены адекватные, а обслуживает вежливый персонал, владеющий иностранными языками.",
 'de': "Ein ausgezeichneter Ort, um sich tätowieren zu lassen. Hygienisch, fair im Preis, und der Service kommt von höflichem Personal, das Fremdsprachen spricht.",
 'pl': "Doskonałe miejsce na tatuaż. Higienicznie, w rozsądnych cenach, a obsługuje uprzejmy personel mówiący w językach obcych.",
},

("Nebi Kağan Nebioğlu", 201800): {   # tr
 'sv': "Jag har blivit tatuerad i den här studion tre gånger. Hygienen, uppmärksamheten, omsorgen, hur motivet jag ville ha ritades upp — allt förstklassigt...",
 'no': "Jeg har blitt tatovert i dette studioet tre ganger. Hygienen, oppmerksomheten, omsorgen, måten motivet jeg ønsket ble tegnet opp på — alt førsteklasses...",
 'da': "Jeg er blevet tatoveret i dette studie tre gange. Hygiejnen, opmærksomheden, omhuen, måden motivet jeg ønskede blev tegnet op på — alt i topklasse...",
 'fi': "Minut on tatuoitu tässä studiossa kolme kertaa. Hygienia, huomaavaisuus, huolellisuus, se miten haluamani kuvio piirrettiin — kaikki ensiluokkaista...",
 'ru': "Меня татуировали в этой студии трижды. Гигиена, внимание, забота, то, как отрисовали нужный мне эскиз — всё на высшем уровне...",
 'de': "Ich wurde in diesem Studio dreimal tätowiert. Die Hygiene, die Aufmerksamkeit, die Sorgfalt, wie das gewünschte Motiv gezeichnet wurde — alles erstklassig...",
 'pl': "Tatuowałem się w tym studiu trzy razy. Higiena, uwaga, staranność, sposób narysowania wzoru, o który prosiłem — wszystko znakomite...",
},

("Mehmet Candan", 201800): {   # tr
 'sv': "Rätt adress för tatueringar och piercingar.",
 'no': "Riktig adresse for tatoveringer og piercinger.",
 'da': "Den rigtige adresse til tatoveringer og piercinger.",
 'fi': "Oikea osoite tatuoinneille ja lävistyksille.",
 'ru': "Правильный адрес для татуировок и пирсинга.",
 'de': "Die richtige Adresse für Tattoos und Piercings.",
 'pl': "Właściwy adres na tatuaże i kolczyki.",
},

("Andreas Hunwartsen", 201800): {   # sv
 'sv': "Jätteduktiga artister, en väldigt ren och fräsch studio! Superhärlig personal! Riktigt nöjd med min tatuering.",
 'no': "Kjempeflinke artister, et veldig rent og friskt studio! Supertrivelig personale! Virkelig fornøyd med tatoveringen min.",
 'da': "Virkelig dygtige kunstnere, et meget rent og friskt studie! Superrar personale! Rigtig glad for min tatovering.",
 'fi': "Mahtavia taiteilijoita, hyvin siisti ja raikas studio! Supermukava henkilökunta! Todella tyytyväinen tatuointiini.",
 'ru': "Потрясающие мастера, очень чистая и свежая студия! Суперприветливый персонал! Очень довольна своей татуировкой.",
 'de': "Großartige Artists, ein sehr sauberes und frisches Studio! Superfreundliches Personal! Wirklich zufrieden mit meinem Tattoo.",
 'pl': "Świetni artyści, bardzo czyste i świeże studio! Superprzyjazny personel! Naprawdę zadowolona z mojego tatuażu.",
},

("Anja Hunwartsen", 201800): {   # sv
 'sv': "Superskickliga!! Riktigt nöjd!!",
 'no': "Superdyktige!! Virkelig fornøyd!!",
 'da': "Superdygtige!! Rigtig tilfreds!!",
 'fi': "Supertaitavia!! Todella tyytyväinen!!",
 'ru': "Супермастера!! Очень довольна!!",
 'de': "Superfähig!! Wirklich zufrieden!!",
 'pl': "Superzdolni!! Naprawdę zadowolona!!",
},

("Savi Orlando", 201800): {   # en
 'sv': "Väldigt trevlig atmosfär, den bästa tatueringsstudion i Alanya — ren, snabb och professionell. Tack Alex för ditt professionella arbete, vi ses igen.",
 'no': "Veldig hyggelig atmosfære, det beste tatoveringsstudioet i Alanya — rent, raskt og profesjonelt. Takk Alex for det profesjonelle arbeidet ditt, vi ses igjen.",
 'da': "Meget rar atmosfære, det bedste tatoveringsstudie i Alanya — rent, hurtigt og professionelt. Tak Alex for dit professionelle arbejde, vi ses igen.",
 'fi': "Hyvin mukava tunnelma, Alanyan paras tatuointistudio — siisti, nopea ja ammattimainen. Kiitos Alex ammattitaitoisesta työstäsi, nähdään taas.",
 'ru': "Очень приятная атмосфера, лучшая тату-студия в Аланье — чисто, быстро и профессионально. Спасибо, Алекс, за профессиональную работу, до новой встречи.",
 'de': "Sehr angenehme Atmosphäre, das beste Tattoo-Studio in Alanya — sauber, schnell und professionell. Danke Alex für deine professionelle Arbeit, bis zum nächsten Mal.",
 'pl': "Bardzo przyjemna atmosfera, najlepsze studio tatuażu w Alanyi — czysto, szybko i profesjonalnie. Dziękuję Alex za profesjonalną pracę, do zobaczenia.",
},

("- Fischer -", 201800): {   # da
 'sv': "Perfekt och riktigt bra behandling :) Det är helt enkelt stället att få en vacker tatuering i Alanya!",
 'no': "Perfekt og virkelig god behandling :) Det er rett og slett stedet å få en vakker tatovering i Alanya!",
 'da': "Perfekt og rigtig god behandling :) Det er simpelthen stedet at få en smuk tatovering i Alanya!",
 'fi': "Täydellinen ja todella hyvä kohtelu :) Tämä on yksinkertaisesti se paikka, josta saa kauniin tatuoinnin Alanyassa!",
 'ru': "Идеальное и по-настоящему хорошее обслуживание :) Это просто то самое место, где в Аланье делают красивую татуировку!",
 'de': "Perfekte und wirklich gute Behandlung :) Es ist schlicht der Ort, an dem man in Alanya ein schönes Tattoo bekommt!",
 'pl': "Perfekcyjna i naprawdę dobra obsługa :) To po prostu miejsce, gdzie w Alanyi robi się piękny tatuaż!",
},

("Karin Kirsten", 201800): {   # de
 'sv': "Snabbt.... Rent.... Bra jobbat!!!!!! TACK ALEX",
 'no': "Raskt.... Rent.... Godt arbeid!!!!!! TAKK ALEX",
 'da': "Hurtigt.... Rent.... Godt arbejde!!!!!! TAK ALEX",
 'fi': "Nopeaa.... Siistiä.... Hyvää työtä!!!!!! KIITOS ALEX",
 'ru': "Быстро.... Чисто.... Хорошая работа!!!!!! СПАСИБО АЛЕКС",
 'de': "Schnell.... Sauber.... Gute Arbeit!!!!!! DANKE ALEX",
 'pl': "Szybko.... Czysto.... Dobra robota!!!!!! DZIĘKUJĘ ALEX",
},

("Beate Wandt", 201800): {   # de
 'sv': "Super. Rent och sterilt.",
 'no': "Super. Rent og sterilt.",
 'da': "Super. Rent og sterilt.",
 'fi': "Mahtavaa. Puhdasta ja steriiliä.",
 'ru': "Супер. Чисто и стерильно.",
 'de': "Super. Sauber und steril.",
 'pl': "Super. Czysto i sterylnie.",
},

("Anıl Arar", 201800): {   # en
 'sv': "Bäst. Mycket bra priser och mycket bra service.",
 'no': "Best. Veldig gode priser og veldig god service.",
 'da': "Bedst. Meget gode priser og meget god service.",
 'fi': "Paras. Erittäin hyvät hinnat ja erittäin hyvä palvelu.",
 'ru': "Лучшие. Очень хорошие цены и очень хороший сервис.",
 'de': "Die Besten. Sehr gute Preise und sehr guter Service.",
 'pl': "Najlepsi. Bardzo dobre ceny i bardzo dobra obsługa.",
},

("Fatih Özdemir", 201800): {   # tr
 'sv': "Bra.",
 'no': "Bra.",
 'da': "Godt.",
 'fi': "Hyvä.",
 'ru': "Хорошо.",
 'de': "Gut.",
 'pl': "Dobrze.",
},

("ik justme", 201700): {   # nl
 'sv': "Bäst i hela Alanya — rent och bra priser.",
 'no': "Best i hele Alanya — rent og gode priser.",
 'da': "Bedst i hele Alanya — rent og gode priser.",
 'fi': "Paras koko Alanyassa — siistiä ja hyvät hinnat.",
 'ru': "Лучшие во всей Аланье — чисто и цены хорошие.",
 'de': "Die Besten in ganz Alanya — sauber und gute Preise.",
 'pl': "Najlepsi w całej Alanyi — czysto i dobre ceny.",
},

("Герман", 202000): {   # ru
 'sv': "En bra studio, med en bra artist (Karina).",
 'no': "Et godt studio, med en god artist (Karina).",
 'da': "Et godt studie, med en god kunstner (Karina).",
 'fi': "Hyvä studio ja hyvä taiteilija (Karina).",
 'ru': "Хорошая студия, с хорошим мастером (Карина).",
 'de': "Ein gutes Studio, mit einer guten Artistin (Karina).",
 'pl': "Dobre studio, z dobrą artystką (Karina).",
},

("Ceyhun", 201600): {   # en
 'sv': "De är verkligen professionella och vänliga. Bäst eller inget! De är bäst i stan.",
 'no': "De er virkelig profesjonelle og vennlige. Best eller ingenting! De er best i byen.",
 'da': "De er virkelig professionelle og venlige. Bedst eller intet! De er de bedste i byen.",
 'fi': "He ovat todella ammattitaitoisia ja ystävällisiä. Paras tai ei mitään! He ovat kaupungin parhaita.",
 'ru': "Они действительно профессиональны и приветливы. Лучшее или ничего! Они лучшие в городе.",
 'de': "Sie sind wirklich professionell und freundlich. Das Beste oder nichts! Sie sind die Besten der Stadt.",
 'pl': "Są naprawdę profesjonalni i życzliwi. Najlepsze albo nic! Są najlepsi w mieście.",
},

("Fatih İlyasoğlu", 201600): {   # en
 'sv': "Coolt.",
 'no': "Kult.",
 'da': "Fedt.",
 'fi': "Siistiä.",
 'ru': "Круто.",
 'de': "Cool.",
 'pl': "Super.",
},

("Alexander Halvorsen", 201600): {   # en
 'sv': "Inte professionellt.",
 'no': "Ikke profesjonelt.",
 'da': "Ikke professionelt.",
 'fi': "Ei ammattimaista.",
 'ru': "Непрофессионально.",
 'de': "Nicht professionell.",
 'pl': "Nieprofesjonalnie.",
},

("Nebil Djaziri", 201300): {   # en
 'sv': "Det här är den professionella tatueringsstudion i Alanya. De är vänliga och mycket hjälpsamma människor...",
 'no': "Dette er den profesjonelle tatoveringsstudioen i Alanya. De er vennlige og svært hjelpsomme mennesker...",
 'da': "Dette er den professionelle tatoveringsstudie i Alanya. De er venlige og meget hjælpsomme mennesker...",
 'fi': "Tämä on Alanyan ammattimainen tatuointistudio. He ovat ystävällisiä ja hyvin avuliaita ihmisiä...",
 'ru': "Это и есть профессиональная тату-студия Аланьи. Люди здесь приветливые и очень отзывчивые...",
 'de': "Das ist das professionelle Tattoo-Studio in Alanya. Es sind freundliche und sehr hilfsbereite Menschen...",
 'pl': "To jest profesjonalne studio tatuażu w Alanyi. To życzliwi i bardzo pomocni ludzie...",
},

("Ahmet Bulan", 201300): {   # en
 'sv': "Riktigt bra jobbat. Tack för en fin tatuering.",
 'no': "Virkelig godt arbeid. Takk for en fin tatovering.",
 'da': "Virkelig godt arbejde. Tak for en flot tatovering.",
 'fi': "Todella hyvää työtä. Kiitos hienosta tatuoinnista.",
 'ru': "Действительно хорошая работа. Спасибо за красивую татуировку.",
 'de': "Wirklich gute Arbeit. Danke für das schöne Tattoo.",
 'pl': "Naprawdę dobra robota. Dziękuję za ładny tatuaż.",
},

}


def denetim(Y):
    """Y listesindeki her kaydin cevirisi var mi? Fazla ceviri kaldi mi?"""
    anahtar = {(y["ad"], y["sira"]) for y in Y}
    return {"cevirisi_yok": sorted(anahtar - set(CEV)),
            "karsiligi_yok": sorted(set(CEV) - anahtar)}
