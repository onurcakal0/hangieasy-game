"""Goodbye 2026 kataloğu: yılın enleri turnuvaları ve 2026 bilgi testleri (/goodbye-2026).

yeni_modlar.VARSAYILAN_TESTLER listesine eklenir; BOLUMLER, test_rehberleri.BOLUMLER ile birleşir.
Bütün bilgiler Aralık 2026'da kaynaklardan denetlendi. Siyaset, savaş ve afetler bilerek dışarıda bırakıldı.

Aday satırı biçimi:  emoji | ad | alt satır | bir cümlelik bilgi
"""
from yeni_testler import _satirlar

KATEGORI = 'Goodbye 2026'
TESTLER = []
BOLUMLER = {}


def _ekle(mod, baslik, kapak, aciklama, icerik, bolum, paragraflar):
    TESTLER.append({'baslik': baslik, 'oyun_modu': mod, 'kategori': KATEGORI, 'aciklama': aciklama,
                    'resim': '/static/img/modlar/yeni/g26_%s.jpg' % kapak, 'icerik': icerik})
    BOLUMLER[baslik] = [(bolum, paragraflar)]


def _turnuva(baslik, kapak, aciklama, soru, tanitim, adaylar, bolum, paragraflar):
    liste = [{'emoji': a[0], 'ad': a[1], 'alt': a[2], 'bilgi': a[3]} for a in _satirlar(adaylar, 4)]
    if len(liste) not in (16, 32) or len({a['ad'] for a in liste}) != len(liste):
        raise ValueError('%s: aday sayısı 16 ya da 32 olmalı, adlar tekrar etmemeli (%d)' % (baslik, len(liste)))
    _ekle('turnuva_agaci', baslik, kapak, aciklama, {'soru': soru, 'adaylar': liste, 'tanitim': tanitim}, bolum, paragraflar)


# ---------------------------------------------------------------------------
# TURNUVALAR
# ---------------------------------------------------------------------------
_turnuva('2026\'nın Türkiye Anı', 'turkiye',
         'Kosova gecesinden Filenin Sultanları\'na, baklavanın UNESCO\'ya girişinden 5G\'ye: yılın en güzel Türkiye anını sen seç.',
         'Hangisi daha unutulmazdı?',
         'Gurur duyduğumuz, sevindiğimiz, birbirimize anlattığımız 32 an tek ağaçta. Her turda iki andan birini seç, '
         'sona kalan senin 2026 anın olsun.', '''
⚽ | Dünya Kupası'na dönüş | Kosova 0-1 Türkiye | A Milli Takım play-off finalini kazandı ve 2002'den sonra ilk kez Dünya Kupası'na gitti.
🏐 | Avrupa şampiyonu Sultanlar | Türkiye 3-2 İtalya | Filenin Sultanları İstanbul'daki finali kazanıp üst üste ikinci kez Avrupa şampiyonu oldu.
🥇 | Milletler Ligi zaferi | Türkiye 3-1 Brezilya | Kadın voleybol takımı Makau'daki finalle 2023'ten sonra ikinci kez Milletler Ligi'ni kazandı.
🎇 | ABD galibiyeti | Türkiye 3-2 ABD | Milliler Dünya Kupası'na ev sahibini yenerek veda etti; gruptan çıkmaya yetmedi ama gece unutulmadı.
🏊 | Emre Sakçı'nın altını | 50 metre kurbağalama | Türkiye, büyükler kategorisinde yüzmedeki ilk dünya şampiyonluğunu kısa kulvarda onunla kazandı.
🤼 | Rıza Kayaalp'in 13. şampiyonluğu | Grekoromen 130 kilo | Tiran'daki altınla Aleksandr Karelin'in Avrupa şampiyonluğu rekorunu geçti.
♟️ | Yağız Kaan'ın 2700'ü | 14 yaşında dünya rekoru | Yağız Kaan Erdoğmuş, 2700 ELO'ya ulaşan en genç satranç oyuncusu oldu.
🏍️ | Toprak MotoGP'de | Tayland Grand Prix'si | Toprak Razgatlıoğlu, MotoGP'de yarışan ilk Türk pilot olarak tarihe geçti.
🎾 | Zeynep Sönmez'in üçüncü turu | Avustralya Açık | Turnuvanın teklerinde üçüncü tura çıkan ilk Türk tenisçi oldu.
🏀 | Alperen yine All-Star | Dünya Takımı | Alperen Şengün, NBA All-Star'da üst üste iki yıl yer alan ilk Türk basketbolcu oldu.
🟡 | Galatasaray'ın 26. şampiyonluğu | Üst üste dördüncü | Sarı-kırmızılılar bitime bir hafta kala Antalyaspor'u 4-2 yenip kupaya uzandı.
💛 | Fenerbahçe'nin Süper Kupası | Fenerbahçe 2-0 Galatasaray | Sarı-lacivertliler 2014'ten beri kazanamadığı kupayı Atatürk Olimpiyat Stadyumu'nda aldı.
🏆 | Trabzonspor'un kupası | Trabzonspor 2-1 Konyaspor | Türkiye Kupası finalinde iki golü de Paul Onuachu attı.
👑 | Fenerbahçe Opet Avrupa'nın zirvesinde | Final: 68-55 | Kadınlar EuroLeague finalinde iki Türk takımı karşılaştı; kupa Fenerbahçe Opet'in oldu.
🦁 | Galatasaray Daikin'in CEV Kupası | İlk Avrupa kupası | Kulüp voleyboldaki ilk Avrupa kupasını İtalyan Chieri 76'yı iki maçta da yenerek kazandı.
🌍 | VakıfBank Avrupa'nın kraliçesi | Yedinci şampiyonluk | Şampiyonlar Ligi finalinde Eczacıbaşı Dynavit'i 3-1 yendi.
🪐 | VakıfBank dünya şampiyonu | Beşinci kez | Sao Paulo'daki Kulüpler Dünya Şampiyonası finalinde Eczacıbaşı'nı 3-0 geçti.
🏅 | Akdeniz Oyunları'nda 111 madalya | Taranto 2026 | Türkiye 41 altınla oyunları İtalya'nın ardından ikinci sırada bitirdi.
🤺 | İlke Özyüksel'in ilki | Modern pentatlon | İstanbul'da, büyükler kategorisinde Türkiye'nin bu branştaki ilk Avrupa şampiyonluğunu kazandı.
🎯 | Şevval İlayda Tarhan dünya şampiyonu | 50 metre tabanca | Doha'daki dünya şampiyonasından altın madalyayla döndü.
🥊 | Boksta dört altın | Avrupa Şampiyonası, Sofya | Hatice Akbaş, Busenaz Sürmeneli, Havvanur Kethüda ve Emrah Yaşar şampiyon oldu.
🏋️ | Abdullah Kayapınar'ın 180 kilosu | Para halter | Avrupa rekoru kırarak üst üste ikinci kez dünya şampiyonu oldu.
⛹️ | 12 Dev Adam sekizde sekiz | 2027 Dünya Kupası bileti | Basketbol takımı elemelerdeki sekiz maçını da kazanıp Dünya Kupası'nı garantiledi.
🐎 | 100. Gazi Koşusu | Bay Nalçakan | 1927'den beri koşulan yarışın yüzüncüsünü Halis Karataş'ın bindiği Bay Nalçakan kazandı.
🧢 | Sergen Yalçın dönemi | A Milli Takım | Futbolculuğunda milli formayı giyen Sergen Yalçın, takımın teknik direktörü oldu.
🌟 | Kenan Yıldız'ın ödülü | Serie A | İtalya'da 2025-26 sezonunun 23 yaş altı en iyi oyuncusu seçildi.
🏟️ | Avrupa Ligi finali İstanbul'da | Aston Villa 3-0 Freiburg | 20 Mayıs'taki final Beşiktaş'ın stadında oynandı; kupayı Aston Villa kaldırdı.
🧪 | Bilim olimpiyatlarında rekor | 78 madalya | Öğrencilerimiz uluslararası bilim olimpiyatlarında tarihin en yüksek madalya sayısına ulaştı.
🥮 | Baklava UNESCO'da | Azerbaycan ile ortak dosya | Baklava yapımı, Somut Olmayan Kültürel Miras Temsilî Listesi'ne girdi.
🥛 | Yoğurt UNESCO'da | Bulgaristan ve Romanya ile | Geleneksel yoğurt yapımı da aynı toplantıda kültürel miras listesine alındı.
🏺 | Kekova'daki batık | Yaklaşık 4.700 yıllık | Antalya kıyısındaki Erken Tunç Çağı batığı, dünyanın en eski batığı olarak duyuruldu.
📶 | 5G dönemi | 1 Nisan | 5G, 81 ilin merkezinde aynı gün kullanıma açıldı; kapsama alanı kademeli olarak genişliyor.
''', 'Bu 32 anı nasıl seçtik?', [
    'Listede spor ağırlıkta, çünkü 2026 gerçekten bir spor yılıydı: futbolda 24 yıllık Dünya Kupası hasreti bitti, kadın '
    'voleybol takımı aynı yıl hem Milletler Ligi\'ni hem Avrupa Şampiyonası\'nı kazandı. Yanlarına kültürden, bilimden ve '
    'günlük hayattan anlar ekledik.',
    'Amaç yılın güzel yanlarını hatırlamak. Bu yüzden siyaset, savaş, kaza ve afet haberlerini listeye almadık. Yılı ne kadar '
    'takip ettiğini ölçmek istersen katalogdaki 2026 bilgi testini de çöz.'])

_turnuva('2026\'nın Dünya Anı', 'dunya',
         'Ay\'ın arkasına giden astronotlar, iki saatin altında koşulan maraton, tam güneş tutulması... Yılın dünya anı hangisi?',
         'Dünya en çok hangisini konuştu?',
         'İnsanlık 2026\'da Ay\'ın arkasını dolaştı, maratonda iki saat duvarını yıktı ve yeni bir kedi türü buldu. '
         '16 andan biri senin favorin olacak.', '''
🌕 | Artemis II | Nisan | Dört kişilik ekip Ay'ın arkasını dolaştı ve 406.771 kilometreyle Dünya'dan en uzağa giden insanlar oldu.
🏃 | İki saatin altında maraton | Sabastian Sawe, 1:59:30 | Londra Maratonu'nu, resmî bir yarışta iki saatin altında koşan ilk kişi olarak kazandı.
🌑 | Tam güneş tutulması | 12 Ağustos | Grönland, İzlanda ve kuzey İspanya'dan izlendi; Kıta Avrupası'nda 1999'dan beri ilkti.
🏆 | İspanya dünya şampiyonu | İspanya 1-0 Arjantin | Uzatmada Ferran Torres'in golü, 2010'dan sonra ikinci kupayı getirdi.
🎤 | Bulgaristan'ın ilk Eurovision'u | DARA, Bangaranga | Hem jüri hem halk oylamasını kazanarak ülkesine ilk birinciliği getirdi.
⛪ | Sagrada Família'nın en yüksek kulesi | Barselona | Mimar Antoni Gaudí'nin ölümünden tam 100 yıl sonra, 10 Haziran'da açıldı.
🏎️ | En genç Formula 1 şampiyonu | Kimi Antonelli | 20 yaşında, Mercedes'le tarihin en genç dünya şampiyonu oldu.
🔭 | Roman Uzay Teleskobu | 30 Ağustos | NASA'nın yeni teleskobu, Hubble'dan en az 100 kat geniş bir görüş alanıyla uzaya gönderildi.
📡 | Voyager 1 bir ışık günü uzakta | 18 Kasım | Dünya'dan bir ışık günü uzağa giden ilk insan yapımı araç oldu.
🎮 | GTA VI çıktı | 19 Kasım | Serinin 2013'ten beri ilk yeni ana oyunu, eğlence tarihinin en büyük çıkışlarından birini yaptı.
🐆 | Yeni bir kedi türü | Leopardus tilcayo | Bolivya'da yaşayan bu yabani kedi, 1923'ten beri tanımlanan ilk yeni kedi türü olarak duyuruldu.
⛷️ | Kış Olimpiyatları | Milano Cortina | 6-22 Şubat'ta İtalya'da yapıldı; dağ kayağı ilk kez kış olimpiyatı sporu oldu.
🏀 | Knicks'in şampiyonluğu | 1973'ten beri ilk | New York Knicks finalde San Antonio Spurs'ü 4-1 geçti, Jalen Brunson finallerin en iyisi seçildi.
🏅 | Harry Kane'in Ballon d'Or'u | Londra, 26 Ekim | Michael Owen'dan (2001) sonra ödülü alan ilk İngiliz oldu.
🏈 | Bad Bunny'nin devre arası şovu | Super Bowl LX | Neredeyse tamamı İspanyolca olan ilk devre arası gösterisini yaptı.
🚀 | Starship'in kuleyle yakalanması | 14 Kasım | Yörünge uçuşundan dönen araç, fırlatma kulesinin kollarıyla yakalandı.
''', 'Uzaydan stadyuma bir yıl', [
    'Artemis II, 1972\'deki Apollo 17\'den sonra alçak Dünya yörüngesinin ötesine geçen ilk insanlı uçuştu. Aynı yıl Voyager 1, '
    '49 yıllık yolculuğunda bir ışık gününü doldurdu: oradan gönderilen bir sinyal bize ancak 24 saatte ulaşıyor.',
    'Seçerken kendine şu soruyu sorabilirsin: On yıl sonra 2026 denince aklına ilk hangisi gelecek? Turnuva bitince diğer '
    'oyuncuların hangi anı seçtiğini de görürsün.'])

_turnuva('2026\'nın En İyi Türkçe Şarkısı', 'turkce_sarki',
         'Hileli mi, Sebebi Yar mı, Ha Leylim mi? Yıl boyu dilimizden düşmeyen 32 Türkçe şarkı eleme usulü karşı karşıya.',
         'Hangisini bir daha açarsın?',
         'Listelerin zirvesindekiler, yaz boyunca her yerde çalanlar ve sessizce favori olanlar. 32 şarkıdan yılın şarkısını sen seç.', '''
🃏 | Hileli | manifest & Ajda Pekkan | Spotify'da ve fizy'de Türkiye'nin 2026'da en çok dinlenen şarkısı oldu.
🙏 | KUSURA BAKMA | BLOK3 | Kasım 2025'te çıktı, 2026'yı Spotify Türkiye'nin en çok dinlenen ikinci şarkısı olarak kapattı.
💘 | Sebebi Yar | BLOK3 | Spotify Türkiye'nin yıl listesinde üçüncü sırada.
☯️ | YIN YANG | Motive | Şubatta yayımlandı, yılı Spotify Türkiye'de dördüncü bitirdi.
👐 | Eller Üzer | Serkan Nişancı | Hem Spotify'ın hem fizy'nin yıl listesinde ilk beşe girdi.
🖤 | Kayıp Kalp | BLOK3 | Spotify Türkiye'nin 2026 listesinde ilk 10'da.
😊 | Çok Güzel Gülüyorsun | BLOK3 & Poizi | İki ismin haziran ayındaki ortak şarkısı yıl listesinde ilk 10'a girdi.
✨ | Daha İyi | manifest | Nisanda çıktı, Spotify Türkiye'nin yıl listesinde ilk 10'da yer aldı.
🌸 | Toz Pembe | manifest | Grubun temmuz şarkısı, yılın ilk 10'unda ve Google'ın en çok aranan şarkı sözlerinde.
🚧 | Çıkmaz Bir Sokakta | Semicenk & Büken | Ekim 2025'te çıktı, 2026'da fizy'nin en çok dinlenen dördüncü şarkısı oldu.
📞 | Ara Beni | Hadise | 8 Mayıs'ta yayımlandı ve yaz listelerinin değişmezi oldu.
💔 | Kırgınım | BLOK3 | Yazın öne çıkan şarkılarından biri, haziranda dinleyiciyle buluştu.
🔥 | Yangın Yeri | Elif Buse Doğan | Mayısta çıktı, yaz boyunca en çok dinlenenler arasında kaldı.
🎻 | Ha Leylim | Mabel Matiz | Google'da Türkiye'nin 2026'da sözlerini en çok aradığı şarkı oldu.
🤷 | Umrumdışı | Mabel Matiz | 26 Haziran'da yayımlandı.
😄 | Bir Güldün | Emre Fel & Funktakl | fizy'nin 2026'da en çok dinlenen beşinci şarkısı.
🌊 | Bana Ne Bu Sevdalardan | Ezhel | 10 Temmuz'da yayımlandı.
⏳ | Geçmiş Geçmişte | Emir Can İğrek | Haziranda çıkan şarkı yaz listelerinde yer buldu.
👁️ | Şahidim | Eypio | Sonbaharın dikkat çeken şarkılarından, 2 Ekim'de çıktı.
🥀 | Sana Rağmen | Eypio | Şubat ayında yayımlandı.
🫶 | KIYAMAM | Sibel Can & Eypio | İkilinin 2024'teki "Diken Mi Gül Mü?" sonrası yeni ortak şarkısı.
🔁 | Yine Seni Severdim | Sefo | 17 Nisan'da yayımlandı.
🌼 | Ah Be Manolya | Burak Bulut | Ağustosta çıktı.
🛤️ | Gidişat | Tan Taşçı | Haziranda çıktı, ağustosta ikinci bir sürümü daha yayımlandı.
😴 | UYUYAMADIN DİMİ? | Poizi | Yılın en çok dinlenen 10 sanatçısından Poizi'nin nisan şarkısı.
🎯 | Vur Beni | Semicenk & Büken | "Çıkmaz Bir Sokakta"nın ardından ikili nisanda bu şarkıyla döndü.
🌇 | Akşamüstü | Yalın | Yalın'ın haziranda çıkan şarkısı.
🌅 | Aşkın Ertesi | Bahadır Tatlıöz | 30 Ocak'ta yayımlandı.
🎧 | Ou | UZI & Motive | Yılın en çok dinlenen iki sanatçısının ocak ayındaki ortak şarkısı.
🌬️ | en baba rüzgarda yanar ateş | Yung Ouzo & Tanerman | 24 Nisan'da yayımlandı.
🎤 | Halef Selef | Wegh | Şubatta çıktı; Wegh yılı en çok dinlenen 10 sanatçı arasında kapattı.
🎶 | TRALALA | manifest | Grubun ilk İngilizce şarkısı, ekimde yayımlandı.
''', 'Listeye giren şarkılar', [
    'Adaylar 2026\'da yayımlanan ya da yılı dinlenme listelerinde geçiren şarkılardan seçildi. Birkaçı 2025\'in son aylarında '
    'çıktı ama asıl yılını 2026\'da yaşadı: "KUSURA BAKMA" ve "Çıkmaz Bir Sokakta" gibi.',
    'Dinlenme bilgileri Spotify ve fizy\'nin 2026 özetlerinden, arama bilgisi Google\'ın yıl raporundan. Burada ise tek ölçü '
    'senin zevkin. 32 şarkı uzun gelirse başlangıçta 16 ya da 8 adaylı kısa turnuvayı seçebilirsin.'])

_turnuva('2026\'nın En İyi Yabancı Şarkısı', 'yabanci_sarki',
         'Ella Langley, BTS, Taylor Swift, Shakira, Bruno Mars... 2026\'nın 32 yabancı hitinden hangisi yılın şarkısı?',
         'Hangisi listende kalır?',
         'Billboard\'un zirvesine çıkanlar, Eurovision birincisi ve Dünya Kupası yazının şarkısı aynı ağaçta. '
         'Kulaklığını tak, seç.', '''
🤠 | Choosin' Texas | Ella Langley | 30 hafta zirvede kalarak Billboard Hot 100 tarihinin en uzun süre bir numarada kalan şarkısı oldu.
🕺 | I Just Might | Bruno Mars | Ocakta çıktı, Hot 100'ün zirvesine yerleşti ve yılı üçüncü bitirdi.
📷 | Aperture | Harry Styles | Şubat başında hem Hot 100'de hem Global 200'de bir numaraydı.
📸 | DTMF | Bad Bunny | Super Bowl gösterisinin ardından Hot 100'de zirveye çıktı.
💎 | Opalite | Taylor Swift | 2025 albümünden gelen şarkı, 2026'nın şubat ayında Hot 100'de bir numara oldu.
🏊 | SWIM | BTS | Grubun "Arirang" albümünün çıkış şarkısı, Global 200'de dört hafta üst üste zirvede kaldı.
💧 | drop dead | Olivia Rodrigo | Nisanda çıktı ve Hot 100'e bir numara oldu.
🧊 | Janice STFU | Drake | "Iceman" albümünden çıkan şarkı Hot 100'de iki hafta zirvede kaldı.
💞 | hate that i made you love me | Ariana Grande | Haziranda hem ABD'de hem dünya listesinde zirveye çıktı.
🧸 | I Knew It, I Knew You | Taylor Swift | Oyuncak Hikâyesi 5 için yazıldı; bir Pixar filminden çıkan ilk Hot 100 birincisi.
🩺 | Patient Zero | Taylor Swift | Sanatçının 2026'da Hot 100 zirvesine çıkan dördüncü şarkısı.
👑 | The Fate of Ophelia | Taylor Swift | 2025'in sonunda çıktı, 2026'ya Hot 100 zirvesinde girdi.
🎲 | Risk It All | Bruno Mars | Mart ayında Global 200'ün bir numarasıydı.
👧 | American Girls | Harry Styles | Mart ayında iki küresel listede birden zirveye çıktı.
💃 | Stateside | PinkPantheress & Zara Larsson | İkiliye ilk Global 200 birinciliğini getirdi.
🏟️ | Dai Dai | Shakira & Burna Boy | Dünya Kupası yazına damga vurdu, Global 200'de yedi hafta zirvede kaldı.
💚 | BbY WOW | KAROL G, Judeline & rusowsky | "Dai Dai" ile birlikte Global 200'ün 2026'da en uzun süre zirvede kalan şarkısı.
🙃 | stupid song | Olivia Rodrigo | Haziran sonunda Global 200'de bir numaraya çıktı.
🧛 | Dracula | Tame Impala & JENNIE | JENNIE'li sürümü şubatta geldi; şarkı Billboard'un yıl listesinde sekizinci oldu.
🌹 | Man I Need | Olivia Dean | Billboard'un 2026 yıl sonu listesinde ikinci sırada.
🍃 | So Easy (To Fall in Love) | Olivia Dean | Sanatçının yıl sonu listesinde ilk beşe giren iki şarkısından biri.
🎆 | Bangaranga | DARA | Bulgaristan'a ilk Eurovision birinciliğini getiren şarkı.
💊 | the cure | Olivia Rodrigo | Mayısta çıktı, Billboard'un yıl listesinde ilk 40'a girdi.
🌟 | Golden | HUNTR/X | Animasyon filminden çıkan şarkı 2026'nın yıl sonu listesinde de altıncı oldu.
🌞 | Midnight Sun | Zara Larsson | Billboard'un 2026 yıl sonu listesinde 18. sırada.
🛻 | Be By You | Luke Combs | "The Way I Am" albümünden, yıl sonu listesinde 21. sırada.
🎸 | I Can't Love You Anymore | Ella Langley & Morgan Wallen | İki country yıldızının düeti yılı 16. sırada kapattı.
🏔️ | The Great Divide | Noah Kahan | 30 Ocak'ta yayımlandı.
🏚️ | Homewrecker | sombr | Şubat ayının başında yayımlandı.
🌡️ | FEVER DREAM | Alex Warren | "Ordinary"nin sahibinin şubat ayında çıkan şarkısı.
⛽ | E85 | Don Toliver | Ocak ayının sonunda yayımlandı.
🤍 | Ordinary | Alex Warren | 2025'ten gelen şarkı 2026'nın yıl sonu listesinde de yedinci sırada.
''', 'Zirvenin 2026 hikâyesi', [
    'Yılın rakamlardaki galibi belli: Ella Langley\'nin "Choosin\' Texas"ı 30 haftayla, Mariah Carey\'nin yılbaşı klasiğini geçip '
    'Billboard Hot 100 rekorunu kırdı. Taylor Swift ise 2026\'da dört ayrı şarkıyla zirveye çıktı.',
    'Hot 100 yalnızca ABD\'yi, Global 200 ise 200\'den fazla ülke ve bölgeyi ölçer. "Dai Dai" ve "BbY WOW" gibi şarkıların dünya '
    'listesinde daha güçlü olması bu yüzden. Senin listende zirvede kim var?'])

_turnuva('2026\'nın En İyi Filmi', 'film',
         'Örümcek-Adam, Odysseia, Dune, 2 Aile Arasında... 2026\'nın 32 filmi karşı karşıya. Yılın filmi hangisi?',
         'Hangisini tekrar izlersin?',
         'Gişe rekortmenleri, uzun beklenen devam filmleri ve yılın sürprizleri. İzlemediğin film gelirse merak ettiğini seç: '
         'belki yeni bir izleme listen olur.', '''
🕷️ | Örümcek-Adam: Yepyeni Bir Gün | Destin Daniel Cretton | 2,5 milyar doları aşan hasılatla 2026'nın en çok kazanan filmi.
⛵ | The Odyssey | Christopher Nolan | 1,8 milyar dolarla Nolan'ın en çok hasılat yapan filmi oldu.
🤠 | Oyuncak Hikâyesi 5 | Andrew Stanton | Woody, Buzz ve Jessie bu kez Bonnie'nin yeni gözdesi bir tabletle rekabet ediyor.
🕴️ | Michael | Antoine Fuqua | Michael Jackson'ı yeğeni Jaafar Jackson oynuyor; 1 milyar doları geçen ilk biyografi filmi.
⭐ | Super Mario Galaksi Filmi | Aaron Horvath & Michael Jelenic | 1 milyar doları geçti; tarihin en çok kazanan ikinci oyun uyarlaması.
🦸 | Avengers: Doomsday | Anthony & Joe Russo | Robert Downey Jr. bu kez Doktor Doom olarak döndü; 18 Aralık'ta gösterime girdi.
👠 | Şeytan Marka Giyer 2 | David Frankel | Meryl Streep, Anne Hathaway, Emily Blunt ve Stanley Tucci 20 yıl sonra aynı kadroda.
🧑‍🚀 | Project Hail Mary | Phil Lord & Christopher Miller | Ryan Gosling, uzay gemisinde hafızasını kaybetmiş uyanan bir öğretmeni oynuyor.
🏎️ | Pegasus 3 | Han Han | Çin yapımı yarış komedisi, tarihin en çok hasılat yapan spor filmi oldu.
🏹 | Açlık Oyunları: Hasatta Gündoğumu | Francis Lawrence | Serinin yeni halkası kasımda geldi ve yılın ilk 10'una girdi.
🏜️ | Dune: Çöl Gezegeni Bölüm Üç | Denis Villeneuve | Timothée Chalamet'li üçlemenin son filmi aralıkta vizyona girdi.
🍌 | Minions & Monsters | Pierre Coffin | Minyonlar 1927'de, sessiz filmden sesliye geçen sinema dünyasında.
🌺 | Moana | Thomas Kail | 2016'daki animasyonun canlı çekim uyarlaması; Dwayne Johnson yine Maui.
💫 | Supergirl | Craig Gillespie | Milly Alcock'lu Kara, köpeği Krypto'ya zarar veren düşmanın peşinde galaksiyi dolaşıyor.
🪖 | Star Wars: Mandalorian ve Grogu | Jon Favreau | Dizinin ikilisi hikâyesini sinema perdesinde sürdürdü.
🌫️ | Wuthering Heights | Emerald Fennell | Emily Brontë'nin Uğultulu Tepeler'i, Margot Robbie ve Jacob Elordi ile.
🔪 | Scream 7 | Kevin Williamson | Neve Campbell, Sidney rolüyle seriye geri döndü.
🚪 | Backrooms | Kane Parsons | İnternet efsanesinden doğan YouTube serisi, yaratıcısının ilk uzun filmine dönüştü.
🦫 | Hoppers | Daniel Chong | Pixar'da bir üniversite öğrencisi zihnini robot bir kunduza aktarıyor.
👽 | Disclosure Day | Steven Spielberg | Emily Blunt ve Josh O'Connor, uzaylıların varlığını dünyaya duyurmaya çalışıyor.
🛢️ | Digger | Alejandro González Iñárritu | Tom Cruise, sondajı bir çevre felaketi başlatan yaşlı bir petrol patronunu oynuyor.
⚔️ | Masters of the Universe | Travis Knight | He-Man'i Nicholas Galitzine, Skeletor'u Jared Leto canlandırıyor.
🐉 | Mortal Kombat II | Simon McQuoid | Karl Urban'ın katıldığı kadro turnuvaya geri döndü.
👊 | Street Fighter | Kitao Sakurai | Chun-Li, Ryu ve Ken, M. Bison'a karşı aynı turnuvada.
🧟 | Resident Evil | Zach Cregger | Bir kurye, canavarların bastığı Raccoon City'den kurtulmaya çalışıyor.
👨‍👩‍👧 | Focker In-Law | John Hamburg | Robert De Niro ve Ben Stiller'lı aileye bu kez Ariana Grande katıldı.
📱 | The Social Reckoning | Aaron Sorkin | The Social Network'ün devamı niteliğinde, 2021'deki Facebook sızıntısını anlatıyor.
🐺 | Coyote vs. Acme | Dave Green | Çakal Wile E. Coyote, bozuk ürünleri yüzünden Acme şirketine dava açıyor.
🦴 | 28 Yıl Sonra: Kemik Tapınağı | Nia DaCosta | Ralph Fiennes'li korku filmi, 28 Yıl Sonra'nın doğrudan devamı.
🔮 | Practical Magic 2 | Susanne Bier | Sandra Bullock ve Nicole Kidman, 1998'deki cadı kardeşler olarak döndü.
📖 | Verity | Michael Showalter | Colleen Hoover romanından; Anne Hathaway ve Dakota Johnson başrolde.
💍 | 2 Aile Arasında | Ozan Açıktan | Gülse Birsel'in yazdığı devam filmi 4 Aralık'ta girdi, yılın en çok izlenen yerli filmi oldu.
''', '2026 sinemada neye benziyordu?', [
    'Yılın gişesine devam filmleri ve tanıdık dünyalar yön verdi: Örümcek-Adam, Oyuncak Hikâyesi, Mario ve Avengers. Buna karşın '
    'Homeros\'un binlerce yıllık destanından uyarlanan The Odyssey, 1,8 milyar dolarla yılın ikinci filmi oldu.',
    'Türkiye\'de ise 2017\'deki Aile Arasında\'nın devamı aralık ayında salonları doldurdu. "2026\'nın En Beklenen Filmi" '
    'turnuvasını oynadıysan <a href="/oyun/47">oradaki favorinle</a> buradaki şampiyonunu karşılaştır: beklediğine değdi mi?'])

_turnuva('2026\'nın En İyi Oyunu', 'oyun',
         'GTA VI favori ama işi kolay değil: Resident Evil, Zelda, Forza, 007... 32 oyundan yılın oyununu sen seç.',
         'Hangisine daha çok saat verirsin?',
         'The Game Awards jürisi kararını verdi, şimdi sıra sende. Dev yapımlar ile küçük ekiplerin sürprizleri aynı ağaçta.', '''
🌴 | Grand Theft Auto VI | Rockstar Games | 19 Kasım'da çıktı, The Game Awards'ta Yılın Oyunu dahil sekiz ödül aldı.
🧟 | Resident Evil Requiem | Capcom | Serinin dokuzuncu ana oyunu; Grace Ashcroft ile Leon arasında gidip geliyor.
🏔️ | Crimson Desert | Pearl Abyss | 19 Mart'ta çıktı, ilk haftasında üç milyon kopya sattı.
🐺 | Marvel's Wolverine | Insomniac Games | Marvel's Spider-Man'in stüdyosundan, PlayStation 5'e özel bir Logan hikâyesi.
🍸 | 007 First Light | IO Interactive | Hitman'in stüdyosu, James Bond'un 00 unvanını kazanmadan önceki günlerini anlatıyor.
🗡️ | Phantom Blade Zero | S-Game | Yaşayacak 66 günü kalan suikastçı Soul'un hikâyesi.
🗾 | Forza Horizon 6 | Playground Games | Yarış festivali bu kez Japonya'da; haritada Tokyo da var.
🧝 | The Legend of Zelda: Ocarina of Time | Nintendo | 1998 klasiği, Nintendo Switch 2 için baştan yapıldı.
🟣 | Pokémon Pokopia | Game Freak & Omega Force | İnsan kılığına giren bir Ditto olarak yeni bir dünya kuruyorsun.
👹 | Nioh 3 | Team Ninja | Serinin üçüncü oyunu 6 Şubat'ta çıktı.
🌘 | Saros | Housemarque | Carcosa gezegeninde kaybolan koloniyi araştırdığın PS5 aksiyonu.
🤖 | Pragmata | Capcom | Uzay yolcusu Hugh ile android Diana, Ay'daki bir üsten kaçmaya çalışıyor.
⛩️ | Onimusha: Way of the Sword | Capcom | Seri 20 yıl sonra yeni bir ana oyunla döndü ve iki milyonu geçti.
🔺 | Control Resonant | Remedy | 2019'daki Control'ün devamında kahraman bu kez Dylan Faden.
🃏 | Slay the Spire II | Mega Crit | Deste kurma klasiğinin devamı, dört kişiye kadar birlikte oynanabiliyor.
🐠 | Subnautica 2 | Unknown Worlds | Okyanus altında hayatta kalma serisi 14 Mayıs'ta erken erişime açıldı.
🐭 | Mina the Hollower | Yacht Club Games | Game Boy ruhunu taşıyan macera, eleştirmenlerden çok yüksek not aldı.
🐱 | Mewgenics | Edmund McMillen & Tyler Glaiel | 2012'de duyurulan kedi yetiştirme stratejisi sonunda çıktı.
🦎 | Meccha Chameleon | Lemorion_1224 & Haganeiro | Kendini boyayıp çevreye karıştığın, küçük ekip işi bir saklambaç.
🥾 | Big Walk | House House | Untitled Goose Game'in ekibinden, arkadaşlarla yürüyüş ve bulmaca oyunu.
⚽ | EA Sports FC 27 | EA Sports | Kapağında Kylian Mbappé'nin olduğu futbol oyunu 25 Eylül'de çıktı.
🎖️ | Call of Duty: Modern Warfare 4 | Infinity Ward | Serinin 23. oyunu 23 Ekim'de geldi.
⚙️ | Gears of War: E-Day | The Coalition & People Can Fly | Marcus ve Dom ile her şeyin başladığı güne, ilk oyunun 14 yıl öncesine dönüyor.
🪐 | Halo: Campaign Evolved | Halo Studios | İlk Halo'nun hikâyesi 25. yılında yeniden yapıldı; ilk kez PlayStation'da.
🏴‍☠️ | Assassin's Creed Black Flag Resynced | Ubisoft | 2013'ün korsan macerası temmuzda yeniden yapım olarak döndü.
🦇 | Lego Batman: Legacy of the Dark Knight | Traveller's Tales | Batman'in çizgi roman ve filmlerinden ilham alan yeni Lego macerası.
🧛 | The Blood of Dawnwalker | Rebel Wolves | Gündüz insan gece vampir olan Coen'in ailesini kurtarmak için 30 günü var.
🥚 | Yoshi and the Mysterious Book | Good-Feel & Nintendo | Yoshi, canlı bir ansiklopedinin sayfalarında tuhaf yaratıkları keşfediyor.
🦑 | Splatoon Raiders | Nintendo | Serinin tamamen tek kişilik ve hikâye odaklı ilk oyunu.
🐑 | Reanimal | Tarsier Studios | İki kardeş, sular altındaki adalarında arkadaşlarını arıyor.
📼 | Mixtape | Beethoven & Dinosaur | Liseli arkadaşların son günü, özenle seçilmiş şarkılar eşliğinde.
🧀 | Mouse: P.I. for Hire | Fumi Games | 1930'ların çizgi film havasında, fare dedektifli bir nişancı oyunu.
''', 'Jüri mi haklı, sen mi?', [
    'The Game Awards 2026\'da gecenin galibi GTA VI oldu: dokuz adaylıktan sekiz ödül. Törenin kuralına göre 20 Kasım\'a kadar '
    'çıkan oyunlar aday olabiliyordu; GTA VI son günden bir gün önce yetişti.',
    'Listede yalnızca 2026\'da oynanabilen oyunlar var. Fable ve The Duskbloods 2027\'ye kaldığı için burada yoklar. '
    'Erken erişimde çıkan Subnautica 2 ve Slay the Spire II ise listede.'])

_turnuva('2026\'nın En İyi Türk Dizisi', 'turk_dizi',
         'Taşacak Bu Deniz, Uzak Şehir, Yeraltı, Masumiyet Müzesi... 2026\'da ekran başına kilitleyen 16 diziden favorini seç.',
         'Hangisinin yeni bölümünü beklersin?',
         'Reyting rekortmenleri, final yapanlar, yılın yeni dizileri ve dijital yapımlar. Hangisi senin yılının dizisiydi?', '''
🌊 | Taşacak Bu Deniz | TRT 1 | 12,88 ortalamayla 2026'nın en yüksek reytingli dizisi; Trabzon'da çekiliyor.
🏜️ | Uzak Şehir | Kanal D | 12,17 ortalamayla yılın ikincisi; 10 puanı geçebilen iki diziden biri.
🕳️ | Yeraltı | Yeni dizi | 28 Ocak'ta başladı, reytingde üçüncü oldu ve Google'ın dizi aramalarında zirveye yerleşti.
💌 | Sevdiğim Sensin | Yeni dizi | 12 Şubat'ta başlayan Ay Yapım dizisi yılı reytingde dördüncü sırada geçirdi.
🔥 | Sevdan Bir Ateş | 7,39 ortalama | 2026'nın reyting ortalamalarında beşinci sırada yer aldı.
🎒 | Daha 17 | Yaz dizisi | 31 Mayıs'ta başlayan gençlik dramında Nesrin Cavadzade ve Çağan Efe Ak var.
🌹 | Güller ve Günahlar | Murat Yıldırım & Cemre Baysel | Ekim 2025'te başladı, 2026'yı 6,85 ortalamayla geçirdi.
👨‍👦 | A.B.İ. | Aile Bir İmtihandır | 13 Ocak'ta başlayan OGM Pictures dizisi yılı 6,84 ortalamayla geçirdi.
🌉 | Altı Üstü İstanbul | Feyyaz Duman & Nehir Erdoğan | 15 Haziran'da başladı ve 6,50 ortalamaya ulaştı.
🍷 | Kızılcık Şerbeti | 2022'den beri | Uzun soluklu aile dramı 2026'da da ilk 10'da kaldı.
🎼 | Eşref Rüya | Çağatay Ulusoy & Demet Özdemir | 10 Haziran'da 47. bölümüyle final yaptı.
🌾 | Halef: Köklerin Çağrısı | İlhan Şen & Aybüke Pusat | 2026'yı 6,28 reyting ortalamasıyla geçirdi.
🏛️ | Masumiyet Müzesi | Netflix | Orhan Pamuk'un romanı, Selahattin Paşalı ve Eylül Lize Kandemir ile dokuz bölümlük dizi oldu.
🏹 | Kuruluş Orhan | Bozdağ Film | Osmanlı'nın ikinci hükümdarının hikâyesi, Mehmet Bozdağ'ın senaryosuyla.
💘 | Muhtemel Aşk | Ayça Ayşin Turan & Ekin Koç | 18 Haziran'da başlayan romantik komedi 17 Aralık'ta final yaptı.
🔎 | Mezarlık | Netflix | Birce Akalay'lı polisiye, üçüncü sezonuyla 28 Ağustos'ta döndü.
''', 'Yılın dizi karnesi', [
    'Reyting bilgileri, 1 Ocak 2026\'dan itibaren yayınlanan bölümlerin ortalamasına dayanır. İki Karadeniz ve Mardin hikâyesi '
    'açık ara öndeydi: Taşacak Bu Deniz ile Uzak Şehir dışında hiçbir dizi 10 puanı geçemedi.',
    'Dijital platformlar reyting açıklamadığı için Masumiyet Müzesi ve Mezarlık bu tabloda görünmez. Turnuvanın güzelliği de '
    'burada: rakamı değil, seni ekrana bağlayanı seçiyorsun.'])

_turnuva('2026\'nın En İyi Yabancı Dizisi', 'yabanci_dizi',
         'House of the Dragon, The Boys, The Pitt, Widow\'s Bay... 2026\'da izlediğimiz 32 yabancı diziden en iyisi hangisi?',
         'Hangisini bir gecede bitirirsin?',
         'Bu yıl çok veda vardı: The Boys, The Bear, Euphoria, Hacks ve Outlander bitti. Yerlerine yenileri geldi. '
         '32 diziden yılın dizisini seç.', '''
🐉 | House of the Dragon | 3. sezon, HBO | Targaryen iç savaşı 21 Haziran - 9 Ağustos arasında sürdü.
🩸 | The Boys | Final sezonu, Prime Video | Beşinci ve son sezon 8 Nisan'da başladı.
💜 | Euphoria | Final sezonu, HBO | Üçüncü ve son sezonuyla 12 Nisan'da geri döndü.
🎩 | Bridgerton | 4. sezon, Netflix | Ocak ve şubatta iki parça halinde yayımlandı.
🏴‍☠️ | One Piece | 2. sezon, Netflix | Hasır Şapkalar 10 Mart'ta Grand Line'a yelken açtı.
🩺 | The Pitt | 2. sezon, HBO Max | Emmy'de ikinci kez En İyi Drama Dizisi seçildi.
👻 | Widow's Bay | 1. sezon, Apple TV | Korku komedisi, altı ödülle Emmy gecesinin en çok kazananı oldu.
🛡️ | A Knight of the Seven Kingdoms | 1. sezon, HBO | Game of Thrones evreninin gezgin şövalyesi 18 Ocak'ta başladı.
💚 | Lanterns | 1. sezon, HBO | Green Lantern'lar Hal Jordan ile John Stewart, ağustostan ekime ekrandaydı.
🕸️ | Spider-Noir | MGM+ ve Prime Video | Örümcek-Adam'ın karanlık yorumu 25 Mayıs'ta sekiz bölümle geldi.
🎬 | Wonder Man | Disney+ | Marvel'in Simon Williams'ı 27 Ocak'ta tek seferde yayımlandı.
😈 | Daredevil: Born Again | 2. sezon, Disney+ | Hell's Kitchen'ın avukatı mart-mayıs arasında geri döndü.
⚽ | Ted Lasso | 4. sezon, Apple TV | Futbol komedisi uzun aranın ardından 5 Ağustos'ta döndü.
🏚️ | Silo | 3. sezon, Apple TV | Yer altındaki şehrin sırları 3 Temmuz'da kaldığı yerden sürdü.
🚗 | Beef | 2. sezon, Netflix | Sekiz Emmy'li antoloji 16 Nisan'da yeni bir hikâyeyle döndü.
🍳 | The Bear | Final sezonu | Beşinci ve son sezonun sekiz bölümü 25 Haziran'da birden yayımlandı.
🎙️ | Hacks | Final sezonu, HBO Max | Komedi, beş sezon ve 47 bölümün ardından 28 Mayıs'ta bitti.
☢️ | Fallout | 2. sezon, Prime Video | Sezonun son bölümü şubat başında yayımlandı.
🦸 | Invincible | 4. sezon, Prime Video | Animasyon mart ve nisanda ekrandaydı.
👦 | Malcolm in the Middle: Life's Still Unfair | Mini dizi | 2000'lerin sitcom ailesi 10 Nisan'da geri döndü.
🕰️ | Outlander | Final sezonu | Sekiz sezon ve 101 bölümlük zaman yolculuğu mayısta sona erdi.
🔱 | Percy Jackson ve Olimposlular | 3. sezon, Disney+ | Titan'ın Laneti kitabını anlatan sezon 20 Kasım'da başladı.
🌬️ | Avatar: Son Hava Bükücü | 2. sezon, Netflix | Canlı çekim uyarlamanın yeni sezonu 25 Haziran'da geldi.
💍 | Güç Yüzükleri | 3. sezon, Prime Video | Orta Dünya'nın İkinci Çağı kasımda devam etti.
📕 | The Testaments | 1. sezon, Hulu | Margaret Atwood'un romanından uyarlanan dizi 8 Nisan'da başladı.
👊 | Reacher | 4. sezon, Prime Video | Lee Child'ın gezgin kahramanı 12 Ağustos'ta döndü.
🎖️ | The Gentlemen | 2. sezon, Netflix | Guy Ritchie'nin suç komedisi 3 Eylül'de devam etti.
🏘️ | Paradise | 2. sezon | Sterling K. Brown'lı gerilim 23 Şubat'ta yeni sezonuna başladı.
🏒 | Off Campus | 1. sezon, Prime Video | Üniversite romantizmi 13 Mayıs'ta başladı ve ikinci sezon onayını önceden aldı.
👛 | Elle | 1. sezon, Prime Video | Legally Blonde'un Elle Woods'unun gençliğini anlatan dizi 1 Temmuz'da geldi.
😱 | Cape Fear | Mini dizi, Apple TV | Korku Burnu'nun hikâyesi 5 Haziran'da dizi olarak döndü.
💼 | Industry | 4. sezon, HBO | Londra finans dünyasının hırslı gençleri 2026'da yeni sezonla döndü.
''', 'Vedalar ve yeni başlangıçlar', [
    '2026 televizyonda bir finaller yılıydı. The Boys, Euphoria, The Bear, Hacks ve Outlander aynı yıl içinde hikâyelerini '
    'tamamladı. Emmy gecesinin yıldızı ise henüz ilk sezonundaki Widow\'s Bay oldu.',
    'Yayın bilgisi dizinin özgün platformuna göre verildi; Türkiye\'de farklı bir platformda yayımlanmış olabilir. '
    'Listedeki bütün sezonların en az bir bölümü 2026 içinde yayımlandı.'])

_turnuva('2026\'nın En İyi Türk Müzik Yıldızı', 'yildiz',
         'Motive, manifest, BLOK3, Sezen Aksu, Tarkan... Yılın en çok konuşulan 16 isminden senin yıldızın hangisi?',
         'Konserine hangisi için gidersin?',
         'Yılın en çok dinlenen isimleri ile kuşaklar boyu sahnede kalanlar karşı karşıya. Biletin tek: kime gidersin?', '''
🎤 | Motive | Rap | Spotify'da Türkiye'nin 2026'da en çok dinlenen sanatçısı oldu.
🔥 | UZI | Rap | Yılı Spotify Türkiye'nin en çok dinlenen ikinci sanatçısı olarak bitirdi.
🧩 | BLOK3 | Rap ve pop | fizy'de yılın en çok dinlenen sanatçısı, Spotify'da ise üçüncü sırada.
💃 | manifest | Pop | "Hileli" ile yılın şarkısına imza atan altı kişilik grup, Spotify'da dördüncü sırada.
😎 | Lvbel C5 | Rap | Spotify Türkiye'nin 2026 sanatçı listesinde beşinci.
🎧 | Ati242 | Rap | Yılın en çok dinlenen sanatçıları arasında altıncı sırada.
🚀 | Wegh | Rap | "Halef Selef" ile girdiği yılı Spotify'da ilk 10'da kapattı.
🎸 | Yalın | Pop | Yılı en çok dinlenen 10 sanatçı arasında bitirdi, haziranda "Akşamüstü"nü yayımladı.
👑 | Sezen Aksu | Pop | 2017'den beri her yıl olduğu gibi yine en çok dinlenen kadın solo sanatçı oldu.
🌙 | Poizi | Rap ve pop | Spotify Türkiye'nin 2026 listesinde ilk 10'un son basamağında.
🎹 | Semicenk | Pop | fizy'de yılın en çok dinlenen ikinci sanatçısı.
⭐ | Tarkan | Pop | fizy'nin yıl listesinde dördüncü oldu.
💋 | Hadise | Pop | "Ara Beni" ile yaz listelerine girdi, Spotify'da ilk 10 kadın sanatçı arasında yer aldı.
🎻 | Mabel Matiz | Alternatif pop | "Ha Leylim" Google'da sözleri en çok aranan şarkı oldu.
💎 | Ajda Pekkan | Pop | manifest'le söylediği "Hileli" yılın en çok dinlenen şarkısı oldu.
🌹 | Ebru Gündeş | Arabesk pop | Spotify'da yılın en çok dinlenen ikinci kadın sanatçısı.
''', 'İki liste, iki farklı birinci', [
    'Yılın en çok dinleneni kim sorusunun iki cevabı var: Spotify\'da Motive, fizy\'de BLOK3. Platformların dinleyici kitlesi '
    'farklı olduğu için sıralamalar da değişiyor. Şarkıda ise ikisi de aynı adı verdi: "Hileli".',
    'Listede bir ilginç buluşma var: grubu 2025\'te kurulan manifest ile altmış yılı aşkın süredir sahnede olan Ajda Pekkan. '
    'Turnuvada karşına ikisi birden çıkarsa işin zor.'])

_turnuva('2026 Dünya Kupası\'nın Yıldızı', 'kupa',
         'Messi, Mbappé, Rodri, Vozinha, Arda Güler... 2026 Dünya Kupası\'nın en parlak yıldızı hangisiydi?',
         'Turnuvaya hangisi damga vurdu?',
         'Altın Top Rodri\'ye gitti ama yıldız denince herkesin aklına başka bir isim geliyor. 16 futbolcudan seninkini seç.', '''
🧠 | Rodri | İspanya | Kupayı kaptan olarak kaldırdı ve turnuvanın en iyi oyuncusuna verilen Altın Top'u aldı.
🐐 | Lionel Messi | Arjantin | 8 gol ve 4 asistle takımını finale taşıdı, Gümüş Top'u kazandı.
👟 | Kylian Mbappé | Fransa | 10 golle gol kralı oldu, Bronz Top'un da sahibi.
🔔 | Jude Bellingham | İngiltere | 7 golle Bronz Ayakkabı'yı aldı, taraftarların seçtiği ilk 11'e girdi.
🤖 | Erling Haaland | Norveç | Turnuvayı 7 golle tamamladı.
🦁 | Harry Kane | İngiltere | 6 gol attı, kaptanı olduğu İngiltere'yi üçüncülüğe taşıdı.
⚡ | Ousmane Dembélé | Fransa | Dördüncü olan Fransa'da 6 gol attı.
🎯 | Mikel Oyarzabal | İspanya | Şampiyon takımın 5 gollü forveti.
🧤 | Unai Simón | İspanya | Turnuvanın en iyi kalecisine verilen Altın Eldiven'i kazandı.
🌱 | Pau Cubarsí | İspanya | En İyi Genç Oyuncu ödülünü alan savunmacı.
🧱 | Vozinha | Yeşil Burun Adaları | 40 yaşında, İspanya'ya gol yedirmediği maçla dünyanın sevgilisi oldu.
🏆 | Ferran Torres | İspanya | Finalde uzatmada attığı golle kupayı getirdi ve maçın adamı seçildi.
🚀 | Sidny Lopes Cabral | Yeşil Burun Adaları | Arjantin'e uzatmada attığı gol, turnuvanın en güzel golü seçildi.
🖐️ | Emiliano Martínez | Arjantin | Finaldeki 11 kurtarışıyla Dünya Kupası finali rekorunu kırdı.
🌙 | Arda Güler | Türkiye | Türkiye'nin 24 yıl sonraki ilk Dünya Kupası golünü, 3-2 kazandığımız ABD maçında attı.
🎨 | Michael Olise | Fransa | Taraftarların oylarıyla kurulan turnuvanın ilk 11'inde orta sahada yer aldı.
''', 'Kupadan akılda kalanlar', [
    'İspanya finalde Arjantin\'i uzatmada 1-0 yendi; Arjantin normal sürede tek şut bile çekemedi. Buna rağmen gecenin en çok '
    'konuşulanlarından biri, 11 kurtarış yapan Arjantin kalecisi Emiliano Martínez\'di.',
    'Turnuvanın masalı ise ilk kez katılan Yeşil Burun Adaları\'ydı: 40 yaşındaki kaleci Vozinha\'yla İspanya\'dan puan aldılar, '
    'gruptan çıktılar ve Arjantin\'i uzatmaya götürdüler. Daha fazlası için <a href="/world-cup-2026">Dünya Kupası paketine</a> bak.'])


# ---------------------------------------------------------------------------
# BİLGİ TESTLERİ
# ---------------------------------------------------------------------------
_sorular = '''
2026 Dünya Kupası'nın şampiyonu hangi ülke oldu? | İspanya | Arjantin | Fransa | İngiltere | Finalde Arjantin'i uzatmada Ferran Torres'in golüyle 1-0 yendi.
A Milli Takım, Dünya Kupası biletini hangi takımı yenerek aldı? | Kosova | Romanya | Slovakya | İzlanda | Play-off finalini deplasmanda 1-0 kazandık ve 2002'den sonra ilk kez kupaya gittik.
2026 Dünya Kupası'nın gol kralı kim oldu? | Kylian Mbappé | Lionel Messi | Erling Haaland | Harry Kane | Mbappé turnuvayı 10 golle bitirdi, Messi 8 golde kaldı.
Spotify'da Türkiye'nin 2026'da en çok dinlenen şarkısı hangisiydi? | Hileli | Sebebi Yar | YIN YANG | Ha Leylim | manifest ile Ajda Pekkan'ın ortak şarkısı fizy'de de birinci oldu.
Artemis II görevinde astronotlar ne yaptı? | Ay'ın arkasını dolaştı | Ay'a ayak bastı | Mars'a uçtu | Uluslararası Uzay İstasyonu'na taşındı | Ekip iniş yapmadı ama insanlığın Dünya'dan en uzağa gitme rekorunu kırdı.
2026 Eurovision Şarkı Yarışması'nı hangi ülke kazandı? | Bulgaristan | Avusturya | İsveç | Finlandiya | DARA, "Bangaranga" ile Bulgaristan'a ilk birinciliğini getirdi. Yarışma Viyana'da yapıldı.
2026'da UNESCO kültürel miras listesine hangi tatlımızın yapımı girdi? | Baklava | Künefe | Lokum | Aşure | Dosya Azerbaycan'la ortak hazırlandı. Yoğurt ve keçe yapımı da aynı yıl listeye girdi.
The Game Awards 2026'da Yılın Oyunu hangisi seçildi? | Grand Theft Auto VI | Resident Evil Requiem | Crimson Desert | Forza Horizon 6 | GTA VI dokuz adaylıktan sekizini ödüle çevirdi.
2026'nın dünyada en çok hasılat yapan filmi hangisi? | Örümcek-Adam: Yepyeni Bir Gün | The Odyssey | Avengers: Doomsday | Oyuncak Hikâyesi 5 | Film 2,5 milyar doları aştı. İkinci sırada Christopher Nolan'ın The Odyssey'si var.
Emre Sakçı 2026'da hangi dalda dünya şampiyonu oldu? | 50 metre kurbağalama | 100 metre serbest | 200 metre kelebek | 50 metre sırtüstü | Türkiye'nin büyüklerde yüzmedeki ilk dünya şampiyonluğu, kısa kulvarda geldi.
Filenin Sultanları 2026 Avrupa Şampiyonası finalinde hangi takımı yendi? | İtalya | Sırbistan | Polonya | Hollanda | İstanbul'daki final 3-2 bitti. Aynı yaz Milletler Ligi finalinde de Brezilya'yı yenmiştik.
En genç Formula 1 dünya şampiyonu kim oldu? | Kimi Antonelli | Oscar Piastri | Lando Norris | Oliver Bearman | Mercedes'in İtalyan pilotu, şampiyonluğunu Meksika'da 20 yaşında ilan etti.
Maratonu resmî bir yarışta iki saatin altında koşan ilk kişi kim? | Sabastian Sawe | Eliud Kipchoge | Jacob Kiplimo | Kelvin Kiptum | Londra'da 1:59:30 koştu. Kipchoge'nin 2019'daki koşusu resmî yarış sayılmıyordu.
2025 yapımı filmlerin yarıştığı 98. Oscar'larda En İyi Film hangisi oldu? | One Battle After Another | Sinners | Hamnet | Marty Supreme | Film gecenin en çok ödül alanıydı: altı Oscar. Sinners ise 16 adaylıkla rekor kırdı.
2026 Ballon d'Or'u hangi futbolcu kazandı? | Harry Kane | Kylian Mbappé | Lamine Yamal | Rodri | Ödülü alan son İngiliz 2001'de Michael Owen'dı.
12 Ağustos 2026'da gökyüzünde ne yaşandı? | Tam güneş tutulması | Halley kuyruklu yıldızının geçişi | Merkür'ün Güneş önünden geçişi | Tam ay tutulması | İspanya'nın kuzeyi, İzlanda ve Grönland tam tutulmayı gördü.
Billboard Hot 100'de en uzun süre bir numarada kalma rekorunu 2026'da hangi şarkı kırdı? | Choosin' Texas | The Fate of Ophelia | I Just Might | Drop Dead | Ella Langley'nin şarkısı toplam 30 hafta zirvede kaldı.
Yağız Kaan Erdoğmuş 2026'da satrançta hangi rekoru kırdı? | 2700 ELO'ya ulaşan en genç oyuncu | En genç dünya şampiyonu | En hızlı mat | En uzun yenilmezlik serisi | Bunu 14 yaşındayken başardı.
Süper Lig'i 2025-26 sezonunda hangi takım şampiyon bitirdi? | Galatasaray | Fenerbahçe | Trabzonspor | Beşiktaş | Üst üste dördüncü, toplamda 26. şampiyonluk oldu. Türkiye Kupası ise Trabzonspor'a gitti.
Barselona'da 2026'da en yüksek kulesi açılan ünlü yapı hangisi? | Sagrada Família | Casa Batlló | Park Güell | Camp Nou | Kule, mimar Antoni Gaudí'nin ölümünün tam 100. yılında, 10 Haziran'da açıldı.
'''
_ekle('coktan_secmeli', '2026\'yı Ne Kadar Hatırlıyorsun?', 'bilgi',
      'Spor, müzik, sinema, uzay ve oyun: 2026 hakkında 20 soru. Yılı gerçekten takip ettin mi?',
      {'sure': 20, 'sorular': [{'soru': s[0], 'dogru': s[1], 'secenekler': s[1:5], 'not': s[5]} for s in _satirlar(_sorular, 6)],
       'tanitim': 'Yıl bitmeden küçük bir sınav: 2026\'da olanları gerçekten hatırlıyor musun? Dünya Kupası\'ndan Eurovision\'a, '
                  'uzaydan mutfağa 20 soru ve her cevabın altında kısa bir açıklama var.'},
      'Karıştırması kolay olanlar', [
          'En çok karıştırılan soru Oscar sorusu: 2026 mart ayındaki tören 2025 filmlerini ödüllendirdi. 2026 filmlerinin Oscar\'ı '
          '2027\'de verilecek. Benzer şekilde Ballon d\'Or da takvim yılına değil 2025-26 sezonuna göre verildi.',
          'Maraton sorusunda da küçük bir tuzak var. Eliud Kipchoge 2019\'da iki saatin altına inmişti ama o koşu özel koşullarda '
          'yapıldığı için resmî sayılmadı. Sabastian Sawe ise bunu Londra Maratonu\'nda başardı.'])

_olaylar = '''
101 | 1 Oca | 💶 | Bulgaristan euroya geçti
208 | 8 Şub | 🏈 | Bad Bunny, Super Bowl devre arasında sahne aldı
222 | 22 Şub | ⛷️ | Milano Cortina Kış Olimpiyatları sona erdi
315 | 15 Mar | 🎬 | 98. Oscar Ödülleri dağıtıldı
406 | 6 Nis | 🌕 | Artemis II ekibi Dünya'dan en uzağa gitme rekorunu kırdı
426 | 26 Nis | 🏃 | Sabastian Sawe maratonu iki saatin altında koştu
516 | 16 May | 🎤 | Bulgaristan Eurovision'u kazandı
610 | 10 Haz | ⛪ | Sagrada Família'nın en yüksek kulesi açıldı
719 | 19 Tem | 🏆 | İspanya dünya şampiyonu oldu
812 | 12 Ağu | 🌑 | Tam güneş tutulması İspanya'dan izlendi
906 | 6 Eyl | 🏐 | Filenin Sultanları Avrupa şampiyonu oldu
1026 | 26 Eki | 🏅 | Harry Kane Ballon d'Or'u kazandı
1119 | 19 Kas | 🎮 | GTA VI çıktı
1202 | 2 Ara | 🥮 | Baklava UNESCO listesine girdi
'''
_ekle('zaman_cizelgesi', '2026\'da Hangisi Önce Oldu?', 'cizelge',
      'Artemis II mi önceydi, Oscar mı? 2026\'nın 14 olayını gün gün doğru sıraya diz.',
      {'can': 3, 'ogeler': [{'yil': int(o[0]), 'tarih': o[1], 'emoji': o[2], 'ad': o[3]} for o in _satirlar(_olaylar, 4)],
       'tanitim': 'Bu çizelgede yıllar değil aylar var: bütün olaylar 2026\'da oldu. Her turda bir kart çekip doğru yere '
                  'yerleştiriyorsun. Üç hata hakkın var.'},
      'Yılı mevsimlere bölerek hatırla', [
          'İşin sırrı çapa noktaları. Kış Olimpiyatları şubatta, Eurovision mayısta, Dünya Kupası finali temmuzda, GTA VI kasımda. '
          'Yeni kart gelince önce hangi mevsimde olduğunu düşün, sonra bu dört çapaya göre yerleştir.',
          'Aynı aya düşen iki olay var: Artemis II\'nin rekoru 6 Nisan\'da, Sabastian Sawe\'nin Londra Maratonu 26 Nisan\'da. '
          'İkisini karıştırmamak için uzaydakini önce hatırla.'])

_emojiler = '''
🕷️🆕🌅 | Örümcek-Adam: Yepyeni Bir Gün | 2026'nın dünyada en çok hasılat yapan filmi.
😈👠2️⃣ | Şeytan Marka Giyer 2 | İlk filmden 20 yıl sonra Miranda Priestly geri döndü.
🚗🌴💰6️⃣ | Grand Theft Auto VI | 19 Kasım'da çıktı ve Yılın Oyunu seçildi.
🌊🏠💦 | Taşacak Bu Deniz | 2026'nın reyting ortalaması en yüksek dizisi.
🤠🚀🧸5️⃣ | Oyuncak Hikâyesi 5 | Oyuncakların bu seferki rakibi bir tablet.
👨‍👩‍👧↔️👨‍👩‍👦2️⃣ | 2 Aile Arasında | Senaryosunu Gülse Birsel yazdı.
🏛️😇❤️ | Masumiyet Müzesi | Orhan Pamuk'un romanından uyarlanan Netflix dizisi.
🍄⭐🌌 | Super Mario Galaksi Filmi | 2023'teki ilk filmin devamı.
🏹🔥🍽️ | Açlık Oyunları: Hasatta Gündoğumu | Serinin yeni filmi kasımda gösterime girdi.
🏜️🪱3️⃣ | Dune: Çöl Gezegeni Bölüm Üç | Denis Villeneuve'ün üçlemesinin son filmi.
🏙️📏😢 | Uzak Şehir | Yılın reytingde ikinci sıradaki dizisi.
🌸🎀🎶 | Toz Pembe | manifest'in temmuzda çıkan şarkısı.
'''
_ekle('emojiden_bil', 'Emojilerle 2026', 'emoji',
      'Yılın filmleri, dizileri, oyunları ve şarkıları emojilere saklandı. 12 sorunun kaçını çözersin?',
      {'sorular': [{'emoji': s[0], 'cevap': s[1], 'not': s[2]} for s in _satirlar(_emojiler, 3)],
       'yedek': ['Avengers: Doomsday', 'Project Hail Mary', 'Kızılcık Şerbeti', 'Hileli', 'Forza Horizon 6', 'Yeraltı',
                 'Supergirl', 'Kayıp Kalp'],
       'tanitim': '2026\'da izlediğimiz, oynadığımız ve dinlediğimiz 12 yapım birkaç emojiyle anlatıldı. Dört şıktan doğru olanı '
                  'seç; hızlı cevap daha çok puan getirir.'},
      'Emojileri okuma rehberi', [
          'Sayı emojisi çoğu zaman devam filmini anlatır: 2, 3, 5 ya da 6 görüyorsan serinin kaçıncı halkası olduğunu düşün. '
          'Geri kalan emojiler ya başlıktaki kelimeleri tek tek gösterir ya da hikâyenin en bilinen nesnesini.',
          'Bu testte film, dizi, oyun ve şarkı karışık geliyor. Takıldığında önce türü bulmaya çalış: nota varsa şarkı, araba ve '
          'para yan yanaysa büyük ihtimalle bir oyun.'])
