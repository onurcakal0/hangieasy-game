"""Parti oyunlarının desteleri: Sessiz Sinema, Yasaklı Kelime, 5 Saniye, Ben Kimim?

Desteler {kod: (ad, [kartlar])} biçimindedir. Siyaset, savaş ve felaket içeren kart yoktur.
"""


def _liste(metin):
    return [s.strip() for s in metin.replace('\n', '|').split('|') if s.strip()]


SESSIZ = {
    'film': ('Film ve dizi', _liste("""
Hababam Sınıfı|Süt Kardeşler|Tosun Paşa|Neşeli Günler|Selvi Boylum Al Yazmalım|Kibar Feyzo|Çöpçüler Kralı|Şabanoğlu Şaban
Gülen Gözler|Aile Arasında|G.O.R.A.|A.R.O.G|Yahşi Batı|Organize İşler|Vizontele|Eşkıya|Babam ve Oğlum|Ayla|Düğün Dernek|Kolpaçino
Recep İvedik|Issız Adam|Mucize|Dağ|Her Şey Çok Güzel Olacak|Kış Uykusu|Av Mevsimi|Titanik|Aslan Kral|Buz Devri|Karayip Korsanları
Yüzüklerin Efendisi|Harry Potter|Örümcek Adam|Evde Tek Başına|Jurassic Park|Geleceğe Dönüş|Kayıp Balık Nemo|Yukarı Bak|Oyuncak Hikâyesi
Karlar Ülkesi|Hızlı ve Öfkeli|Görevimiz Tehlike|Matrix|Avatar|Yıldız Savaşları|Forrest Gump|Yeşil Yol|Esaretin Bedeli|Başlangıç
Yıldızlararası|Kara Şövalye|Gladyatör|Rocky|Testere|Alacakaranlık|Açlık Oyunları|Kung Fu Panda|Şrek|Ratatuy
Avrupa Yakası|Leyla ile Mecnun|Çocuklar Duymasın|Yaprak Dökümü|Kuzey Güney|Ezel|Bizimkiler|Yabancı Damat|Seksenler|Gibi
La Casa de Papel|Sherlock|Arkadaşlar|Kiralık Aşk|Sihirli Annem|Bez Bebek
""")),
    'deyim': ('Atasözü ve deyim', _liste("""
Etekleri zil çalmak|Ağzı kulaklarına varmak|Pireyi deve yapmak|İpe un sermek|Kulak misafiri olmak|Dört gözle beklemek|Gözden düşmek
Burnu havada olmak|Küplere binmek|Etliye sütlüye karışmamak|Çam devirmek|Kaş yapayım derken göz çıkarmak|Baltayı taşa vurmak
Diken üstünde oturmak|Ayaklarına kara su inmek|Dilinde tüy bitmek|Saman altından su yürütmek|Suya sabuna dokunmamak|Göz boyamak
Parmak ısırmak|Kafa patlatmak|Taş gibi uyumak|Tavşan uykusu|El elden üstündür|Damlaya damlaya göl olur|Ayağını yorganına göre uzat
Sakla samanı gelir zamanı|Bir elin nesi var, iki elin sesi var|Üzüm üzüme baka baka kararır|Armut dibine düşer|Dost acı söyler
Balık baştan kokar|Körle yatan şaşı kalkar|Komşu komşunun külüne muhtaçtır|Gülme komşuna gelir başına|Mum dibine ışık vermez
Havlayan köpek ısırmaz|Sütten ağzı yanan yoğurdu üfleyerek yer|Terzi kendi söküğünü dikemez|İki karpuz bir koltuğa sığmaz
Ateş olmayan yerden duman çıkmaz|Görünen köy kılavuz istemez|Tatlı dil yılanı deliğinden çıkarır|Ağaç yaşken eğilir
Acele işe şeytan karışır|Kedi olalı bir fare tuttu|Dereyi görmeden paçaları sıvamak|Eli kulağında olmak|Yüreği ağzına gelmek
""")),
    'durum': ('Hareket ve durum', _liste("""
Otobüsü kaçırmak|Kumandayı aramak|Sıcak çorbayla ağzını yakmak|Kapıda kalmak|Selfie çekmek|Çivi çakmak|Halı silkelemek|Araba itmek
Bebeği uyutmak|Kavanoz kapağı açmak|Yokuşta bisiklet sürmek|Salıncakta sallanmak|Sınavda kopya çekmek|Asansörde kalmak|Balık tutmak
Kar topu oynamak|Uçurtma uçurmak|Diş çektirmek|Araba yıkamak|Pazarda pazarlık yapmak|Hıçkırık tutması|Buzda kaymak|Soğan doğramak
Hamur yoğurmak|Telefonu suya düşürmek|Çorapta delik olması|Yanlış kişiye mesaj atmak|Kına gecesi|Asker uğurlaması|El öpüp harçlık almak
Fal bakmak|Mangal yakmak|Halay çekmek|Zeybek oynamak|Metroda ayakta uyumak|Valiz kapatmaya çalışmak|Çadır kurmak|Fotoğrafta gözü kapalı çıkmak
Taksi çevirmek|Kedi yıkamak|Çay tepsisiyle dengede yürümek|Bardağı kırıp saklamak|Sivrisinek kovalamak|Üç boyutlu gözlükle film izlemek
Yeni ayakkabının vurması|Alarmı ertelemek|Mobilya monte etmek|Kaybolan gözlüğü başında bulmak
""")),
    'yilbasi': ('Yılbaşı gecesi', _liste("""
Yılbaşı ağacı süslemek|Geri sayım yapmak|Hediye paketi açmak|Kardan adam yapmak|Tombala çekmek|Hindi doldurmak|Mandalina soymak
Havai fişek izlemek|Noel Baba|Ren geyiği|Piyango bileti almak|Kestane pişirmek|Beğenmediği hediyeye sevinmek|Kızak kaymak
Çam ağacının devrilmesi|Yeni yıl kararı almak|Kırmızı çorap giymek|Fazla yemekten kalkamamak|On ikiyi beklerken uyuyakalmak
Işıkların düğüm olması|Kar küresi|Eldivenle telefon kullanmak|Konfeti patlatmak|Nar kırmak|Sevdiğini gece yarısı aramak
""")),
}

YASAKLI = {'hepsi': ('Karışık deste', [
    (k.strip(), [y.strip() for y in v.split(',')]) for k, v in (s.split(':') for s in _liste("""
Simit:Susam,Halka,Fırın,Çay,Gevrek|Çay:Bardak,Demlik,Sıcak,Rize,İçmek|Lahmacun:Kıyma,Hamur,Limon,Maydanoz,Pide
Baklava:Tatlı,Fıstık,Gaziantep,Şerbet,Yufka|Ayran:Yoğurt,Tuz,Su,Köpük,İçecek|Dondurma:Külah,Soğuk,Yaz,Top,Maraş
Künefe:Peynir,Hatay,Şerbet,Kadayıf,Tatlı|Menemen:Yumurta,Domates,Biber,Kahvaltı,Soğan|Pizza:İtalya,Dilim,Peynir,Hamur,Kutu
Kestane:Soba,Kabuk,Kış,Bursa,Şeker|Turşu:Salatalık,Kavanoz,Sirke,Ekşi,Lahana|Çikolata:Kakao,Tatlı,Süt,Kahverengi,Bitter
Karpuz:Yaz,Çekirdek,Kırmızı,Yeşil,Diyarbakır|Makarna:Haşlamak,Sos,Su,İtalya,Spagetti|Çorba:Kaşık,Sıcak,Mercimek,Kâse,Başlangıç
Telefon:Aramak,Ekran,Şarj,Cep,Konuşmak|Şarj:Pil,Telefon,Kablo,Priz,Bitmek|İnternet:Wi-Fi,Bağlanmak,Site,Modem,Bilgisayar
Şifre:Gizli,Giriş,Unutmak,Hesap,Karakter|Klavye:Tuş,Yazmak,Bilgisayar,Harf,Fare|Selfie:Telefon,Fotoğraf,Kendi,Ön kamera,Çekmek
Emoji:Gülen,Yüz,Mesaj,Sarı,Klavye|Robot:Metal,Makine,Yapay,İnsan,Gelecek|Yapay zekâ:Robot,Bilgisayar,Sohbet,Akıllı,Teknoloji
Kulaklık:Müzik,Ses,Dinlemek,Kablosuz,Takmak|Drone:Uçmak,Kamera,Kumanda,Pervane,Çekim|Uydu:Uzay,Çanak,Dünya,Yayın,Ay
Futbol:Top,Gol,Maç,Kale,Takım|Penaltı:Kaleci,Gol,Faul,Hakem,On bir|Ofsayt:Hakem,Çizgi,Bayrak,Gol,Savunma
Basketbol:Pota,Smaç,Top,Uzun,Üçlük|Voleybol:File,Smaç,Sultanlar,Servis,Top|Olimpiyat:Halka,Meşale,Madalya,Spor,Dört
Satranç:Şah,Mat,Tahta,Piyon,Vezir|Tavla:Zar,Pul,Kapı,Düşeş,Kahvehane|Yüzme:Havuz,Deniz,Su,Kulaç,Mayo
Maraton:Koşmak,Kilometre,İstanbul,Uzun,Yarış|Kaleci:Eldiven,Gol,Futbol,Kurtarmak,Direk|Hakem:Düdük,Kart,Maç,Siyah,Karar
İstanbul:Boğaz,Şehir,Kalabalık,Köprü,Fatih|Kapadokya:Balon,Peribacası,Nevşehir,Taş,Göreme|Pamukkale:Beyaz,Denizli,Traverten,Su,Termal
Ankara:Başkent,Kedi,Anıtkabir,Kale,Şehir|Antalya:Deniz,Tatil,Turist,Otel,Güneş|Everest:Dağ,Yüksek,Tırmanmak,Nepal,Zirve
Paris:Fransa,Eyfel,Kule,Aşk,Başkent|Piramit:Mısır,Firavun,Üçgen,Çöl,Mezar|Ada:Deniz,Su,Kara,Issız,Çevrili
Çöl:Kum,Deve,Sıcak,Su,Sahra|Şelale:Su,Dökülmek,Nehir,Yüksek,Akmak|Volkan:Lav,Dağ,Patlamak,Sıcak,Yanardağ
Kedi:Miyav,Tüy,Köpek,Mama,Tırmalamak|Penguen:Kutup,Siyah,Beyaz,Buz,Yürümek|Zürafa:Boyun,Uzun,Afrika,Benek,Sarı
Fil:Hortum,Büyük,Gri,Afrika,Diş|Kaplumbağa:Kabuk,Yavaş,Ev,Tavşan,Uzun ömür|Papağan:Konuşmak,Kuş,Renkli,Tekrar,Kafes
Bukalemun:Renk,Değişmek,Sürüngen,Kamuflaj,Dil|Arı:Bal,Kovan,Sokmak,Çiçek,Vızıltı|Yunus:Deniz,Balık,Akıllı,Zıplamak,Memeli
Köpek balığı:Deniz,Diş,Tehlikeli,Yüzgeç,Film|Baykuş:Gece,Kuş,Göz,Bilge,Harry Potter|Kelebek:Tırtıl,Kanat,Koza,Renkli,Uçmak
Güneş:Sıcak,Sarı,Yıldız,Gündüz,Işık|Ay:Gece,Dolunay,Dünya,Uydu,Hilal|Gökkuşağı:Yağmur,Renk,Yedi,Güneş,Gökyüzü
Kar:Beyaz,Kış,Soğuk,Yağmak,Top|Şemsiye:Yağmur,Islanmak,Açmak,Plaj,Tutmak|Rüzgâr:Esmek,Hava,Fırtına,Uçmak,Yelken
Öğretmen:Okul,Öğrenci,Ders,Sınıf,Tahta|Doktor:Hastane,Hasta,İlaç,Beyaz,Muayene|İtfaiyeci:Yangın,Su,Kırmızı,Hortum,Söndürmek
Berber:Saç,Kesmek,Tıraş,Sakal,Makas|Astronot:Uzay,Ay,Roket,Kıyafet,NASA|Garson:Restoran,Sipariş,Tepsi,Yemek,Bahşiş
Pilot:Uçak,Uçurmak,Kaptan,Hava,Kokpit|Sihirbaz:Şapka,Tavşan,Numara,Değnek,Kart|Palyaço:Kırmızı,Burun,Sirk,Gülmek,Makyaj
Dedektif:Suç,İpucu,Sherlock,Büyüteç,Polis|Sınav:Not,Soru,Okul,Çalışmak,Kâğıt|Karne:Not,Okul,Tatil,Zayıf,Dönem
Teneffüs:Okul,Zil,Ders,Ara,Bahçe|Ödev:Ev,Okul,Öğretmen,Yapmak,Ders|Kütüphane:Kitap,Sessiz,Okumak,Raf,Ödünç
Düğün:Gelin,Damat,Evlenmek,Takı,Salon|Kına gecesi:Gelin,El,Düğün,Ağlamak,Yakmak|Bayram:Şeker,El öpmek,Harçlık,Ramazan,Ziyaret
Doğum günü:Pasta,Mum,Yaş,Kutlamak,Hediye|Piknik:Mangal,Örtü,Sepet,Orman,Yemek|Halay:Davul,Zurna,Düğün,Mendil,Oynamak
Nazar boncuğu:Mavi,Göz,Takmak,Korumak,Cam|Hamam:Kese,Köpük,Sıcak,Tellak,Yıkanmak|Türk kahvesi:Fal,Fincan,Köpük,Cezve,Telve
Yılbaşı:Ocak,Ağaç,Hediye,Gece,Yeni|Noel Baba:Kırmızı,Sakal,Hediye,Geyik,Baca|Tombala:Torba,Sayı,Çinko,Kart,Yılbaşı
Kardan adam:Havuç,Kar,Kış,Burun,Erimek|Havai fişek:Gökyüzü,Patlamak,Kutlama,Renkli,Gece|Geri sayım:On,Yılbaşı,Saat,Saniye,Sıfır
Piyango:Bilet,Büyük ikramiye,Çekiliş,Şans,Para|Hediye:Paket,Vermek,Doğum günü,Kurdele,Almak|Ren geyiği:Noel,Kızak,Boynuz,Burun,Hayvan
Asansör:Kat,Bina,Merdiven,Düğme,Çıkmak|Merdiven:Basamak,Çıkmak,Kat,Asansör,İnmek|Buzdolabı:Soğuk,Mutfak,Yemek,Kapı,Dondurucu
Çamaşır makinesi:Yıkamak,Deterjan,Kirli,Banyo,Dönmek|Süpürge:Temizlik,Toz,Yer,Elektrikli,Cadı|Yastık:Baş,Uyumak,Yatak,Kılıf,Yumuşak
Ayna:Yansıma,Bakmak,Cam,Yüz,Banyo|Gözlük:Göz,Cam,Görmek,Takmak,Numara|Anahtar:Kapı,Kilit,Açmak,Çilingir,Ev
Saat:Zaman,Kol,Dakika,Akrep,Yelkovan|Makas:Kesmek,Kâğıt,Keskin,Terzi,Taş|Balon:Hava,Şişirmek,Patlamak,Uçan,Parti
Diş fırçası:Macun,Ağız,Fırçalamak,Beyaz,Sabah|Battaniye:Örtmek,Sıcak,Yatak,Üşümek,Yorgan|Mikrodalga:Isıtmak,Yemek,Mutfak,Dönmek,Fırın
Trafik:Araba,Yol,Işık,Sıkışık,Kırmızı|Metro:Yer altı,Tren,İstasyon,Ray,Ulaşım|Dolmuş:Minibüs,Yolcu,Durak,Şoför,Sarı
Bisiklet:Pedal,İki,Tekerlek,Sürmek,Zincir|Vapur:Deniz,Martı,Boğaz,İskele,Simit|Uçak:Uçmak,Pilot,Kanat,Hava,Havalimanı
Pasaport:Yurt dışı,Vize,Ülke,Kimlik,Damga|Valiz:Tatil,Eşya,Tekerlek,Bavul,Toplamak|Navigasyon:Yol,Harita,Telefon,Sağ,Kaybolmak
Gitar:Tel,Çalmak,Müzik,Akor,Penâ|Davul:Vurmak,Tokmak,Ramazan,Zurna,Ses|Karaoke:Şarkı,Söylemek,Mikrofon,Ekran,Söz
Konser:Müzik,Sahne,Şarkıcı,Bilet,Kalabalık|Sinema:Film,Mısır,Bilet,Perde,Salon|Dizi:Bölüm,Televizyon,İzlemek,Sezon,Oyuncu
Patlamış mısır:Sinema,Tuz,Film,Tencere,Yağ|Komedi:Gülmek,Film,Komik,Şaka,Tür|Dublör:Film,Tehlikeli,Oyuncu,Yerine,Sahne
Vampir:Kan,Diş,Gece,Sarımsak,Tabut|Süper kahraman:Pelerin,Güç,Kurtarmak,Marvel,Uçmak|Denizkızı:Kuyruk,Balık,Deniz,Masal,Ariel
Dinozor:Soy,Fosil,Büyük,Jurassic,Eski|Ejderha:Ateş,Kanat,Uçmak,Efsane,Çin|Hayalet:Beyaz,Korku,Ruh,Ev,Çarşaf
Hıçkırık:Su,Nefes,Tutmak,Ses,Korkutmak|Gıdıklanmak:Gülmek,Ayak,El,Koltuk altı,Dokunmak|Rüya:Uyku,Gece,Görmek,Kâbus,Uyanmak
Horlamak:Uyku,Ses,Gece,Burun,Rahatsız|Esnemek:Uyku,Ağız,Açmak,Yorgun,Bulaşıcı|Dedikodu:Konuşmak,Arkasından,Komşu,Anlatmak,Laf
Kıskanmak:Sevgili,Aşk,Başkası,İstemek,Duygu|Utanmak:Kırmızı,Yanak,Yüz,Çekingen,Kızarmak|Pazarlık:Fiyat,İndirim,Pazar,Satıcı,Ucuz
"""))])}

BES_SANIYE = {
    'kolay': ('Kolay', _liste("""
kahvaltıda yenen şey|kırmızı meyve veya sebze|evcil hayvan|okulda bulunan eşya|spor dalı|içecek|renk|dondurma çeşidi|mutfak eşyası
buzdolabında duran şey|çizgi film karakteri|uçan şey|denizde yaşayan canlı|kışın giyilen şey|müzik aleti|tekerleği olan şey|çiçek
Avrupa ülkesi|Türkiye'de deniz kıyısında il|dört ayaklı hayvan|yuvarlak şey|tatlı|çorba|banyoda bulunan şey|pizzaya konan malzeme
çantada taşınan şey|meslek|kardeşlerin kavga sebebi|telefonda her gün açılan uygulama|yeşil şey|çocuk oyunu|kuruyemiş|baharat
sabah yapılan ilk iş|plaja götürülen şey|sinemada yenen şey|kedilerin sevdiği şey|soğuk şey|gürültü çıkaran şey|kuş
""")),
    'zor': ('Zor', _liste("""
K harfiyle başlayan il|Z ile başlayan kelime|iki heceli hayvan|Güney Amerika ülkesi|başkent|Türk filmi|beş harfli erkek adı|M ile başlayan yemek
ters giyilebilen şey|asla ödünç verilmeyen eşya|iki kişilik oyun|adında renk geçen yer|telli çalgı|Dünya Kupası kazanmış ülke|gezegen
Akdeniz'e kıyısı olan ülke|Ege ilçesi|masal kahramanı|suda batmayan şey|S ile başlayan şarkıcı|bozulunca eve usta çağırtan şey|üç kenarlı şey
Afrika ülkesi|kaleci|kemik adı|Karadeniz yemeği|nehir|gökdelen olan şehir|Osmanlı padişahı|roman kahramanı|element
kulüp renklerinde sarı olan takım|dağ|İ ile başlayan meslek|yapışkan şey|şeffaf şey|kapağı olan şey|ada|dans türü|peynir çeşidi
""")),
    'komik': ('Komik', _liste("""
eski sevgiliye atılmayacak mesaj|geç kalınca söylenen bahane|misafir gidince yapılan şey|annelerin en çok söylediği söz|yanlışlıkla bozulan şey
diyeti bozduran yiyecek|asansörde yapılmayacak hareket|düğünde kavga çıkaran sebep|ilk buluşmada söylenmeyecek cümle|babaların değişmez lafı
toplu taşımada sinir eden davranış|yalan olduğu belli bahane|kedinin gece üçte yaptığı şey|aynaya bakıp söylenen söz|marketten istemeden alınan şey
sınavdan çıkınca söylenen söz|arkadaş grubunda herkesin tanıdığı tip|patronun önünde yapılmayacak şey|komşudan istenen şey|telefon kapanınca yapılan şey
yatağın altından çıkan şey|gülmemen gereken yer|bayram ziyaretinde sorulan soru|uyumadan önce akla gelen saçma düşünce|spor salonuna gitmeme sebebi
grup sohbetinde susmayan kişi tipi|hediye olarak alınmayacak şey|kuaförde pişman eden cümle|adını unuttuğun birine söylenen söz|dolapta yıllardır duran şey
""")),
    'yilbasi': ('Yılbaşı', _liste("""
yılbaşı sofrasında olan yemek|yılbaşı ağacına asılan süs|kışın yapılan spor|2026'da ilk kez yaptığın şey|yeni yıl kararı|tutulmayan yeni yıl kararı
yılbaşı gecesi oynanan oyun|kırmızı kıyafet|kar yağınca yapılan şey|kış meyvesi|gece yarısı aranan kişi|yılbaşı hediyesi|sıcak içecek
geri sayım bitince yapılan şey|kardan adam yaparken gereken şey|2027'de gitmek istediğin yer|televizyonda yılbaşı gecesi çıkan şey|soğuk ülke
kestane dışında sobada pişen şey|Aralık ayını hatırlatan koku
""")),
}

# Takma adlar "=" ile ayrılır; tahminde hepsi kabul edilir
BEN_KIMIM = {
    'karakter': ('Kurgu karakter', _liste("""
Harry Potter|Keloğlan|Nasreddin Hoca=nasrettin hoca|Örümcek Adam=spiderman=spider man|Batman|Süpermen=superman|Külkedisi=sindirella
Pamuk Prenses|Kırmızı Başlıklı Kız|Pinokyo|Şirine|Şirin Baba|Garfield|Tom=tom ve jerry|Bugs Bunny|Mickey Fare=mickey mouse=miki fare
Donald Duck=donald amca|SpongeBob=sünger bob|Patrick=patrick yıldız|Pikachu|Super Mario=mario|Sonic|Shrek=şrek|Elsa|Simba|Nemo
Buzz Lightyear=buzz|Woody|Minyon=minion|Sherlock Holmes=sherlock|Dracula=drakula|Tarzan|Zorro|Robin Hood|Peter Pan|Aladdin=alaaddin
Hulk=yeşil dev|Demir Adam=iron man|Wonder Woman|Darth Vader|Gandalf|Jack Sparrow=kaptan jack sparrow|Kung Fu Panda=po|Red Kit
Asteriks|Temel Reis=popeye|Barbie|Joker|Hacivat|Karagöz|Noel Baba|Heidi|Polat Alemdar|Behzat Ç=behzat ç.
""")),
    'unlu': ('Tarih, bilim ve sanat', _liste("""
Albert Einstein=einstein|Isaac Newton=newton|Leonardo da Vinci=da vinci=leonardo|Mimar Sinan|Mevlana|Yunus Emre|Evliya Çelebi|Piri Reis
Fatih Sultan Mehmet=fatih|Kleopatra|Napolyon=napolyon bonapart|William Shakespeare=shakespeare|Mozart=wolfgang amadeus mozart|Beethoven=ludwig van beethoven
Van Gogh=vincent van gogh|Pablo Picasso=picasso|Frida Kahlo=frida|Marie Curie|Nikola Tesla=tesla|Thomas Edison=edison|Charles Darwin=darwin
Galileo=galileo galilei|Kristof Kolomb=kolomb|Neil Armstrong=armstrong|Barış Manço|Kemal Sunal|Zeki Müren|Aşık Veysel|Neşet Ertaş|Adile Naşit
Charlie Chaplin=şarlo|Michael Jackson|Elvis Presley=elvis|Marilyn Monroe|Bruce Lee|Pele|Diego Maradona=maradona|Naim Süleymanoğlu|Aziz Sancar
Nazım Hikmet|Yaşar Kemal|Orhan Pamuk|Agatha Christie|Aristoteles=aristo|Sokrates|Sabiha Gökçen|Cahit Arf|Steve Jobs|Muhammed Ali=muhammad ali
""")),
    'gunumuz': ('Günümüzün yıldızları', _liste("""
Tarkan|Sezen Aksu|Ajda Pekkan|Cem Yılmaz|Şener Şen|Haluk Bilginer|Kıvanç Tatlıtuğ|Beren Saat|Acun Ilıcalı=acun|Müslüm Gürses
Hadise|Sertab Erener|Kenan Doğulu|Şahan Gökbakar|Ata Demirer|Arda Güler|Hakan Çalhanoğlu|Kenan Yıldız|Fatih Terim|Vargas=melissa vargas
Eda Erdem|Alperen Şengün|Hidayet Türkoğlu=hedo|Lionel Messi=messi|Cristiano Ronaldo=ronaldo|Neymar|Kylian Mbappe=mbappe|LeBron James=lebron
Serena Williams|Usain Bolt|Rihanna|Beyonce|Taylor Swift|Adele|Shakira|Eminem|Lady Gaga|Ed Sheeran|Leonardo DiCaprio=dicaprio
Johnny Depp|Tom Cruise|Brad Pitt|Will Smith|Keanu Reeves|Scarlett Johansson|Jackie Chan|Rowan Atkinson=mr bean|Zendaya|Dua Lipa
""")),
    'esya': ('Hayvan, meslek, eşya', _liste("""
Zürafa|Penguen|Ahtapot|Kanguru|Kirpi|Deve|Papağan|Timsah|Koala|Kaplumbağa|Baykuş|Zebra|Fil|Maymun|Hamsi
İtfaiyeci|Astronot|Palyaço|Dalgıç|Kuaför=berber|Diş hekimi=dişçi=diş doktoru|Pilot|Aşçı|Garson|Kaptan|Balıkçı|Postacı|Hakem
Şemsiye|Buzdolabı|Diş fırçası|Çaydanlık|Süpürge=elektrikli süpürge|Kumanda|Yastık|Ayna|Terlik|Simit|Döner|Karpuz|Lahmacun|Çay|Kestane
Yılbaşı ağacı=çam ağacı|Kardan adam|Kar küresi|Uçurtma|Nazar boncuğu|Bisiklet|Vapur|Kız Kulesi|Eyfel Kulesi|Galata Kulesi|Peribacası
""")),
}


# Tersine Turing: herkesin kendi hayatından tek cümleyle cevaplayabileceği açık uçlu sorular
TURING = _liste("""
Sabah ilk iş ne yaparsın?|En son ne zaman yalan söyledin?|Issız adaya bir şey götürsen ne olurdu?|Buzdolabında şu an ne var?|Seni en çok ne sinirlendirir?
Çocukken en çok neden korkardın?|Piyango çıksa ilk ne alırdın?|En saçma huyun ne?|Telefonunun şarjı %1, ne yaparsın?|Pazar günü nasıl geçer?
En son neye güldün?|Hangi yemeği asla yemezsin?|Okulda en sevmediğin ders neydi?|Arabada müziği kim seçmeli?|Gece ikide aklına ne gelir?
Komşunun en garip huyu ne?|Bir günlüğüne görünmez olsan ne yapardın?|En son hangi filme ağladın?|Otobüste yanına biri oturunca ne yaparsın?|Kahve mi çay mı, neden?
Annenin en çok kurduğu cümle ne?|Hayatındaki en kötü saç kesimi nasıldı?|Misafir gitmiyorsa ne yaparsın?|En gereksiz satın aldığın şey ne?|Yağmurda şemsiyen yoksa ne yaparsın?
Bir süper gücün olsa ne olurdu?|Uçakta mı otobüste mi yolculuk, neden?|En son kime kızdın?|Hangi hayvan senin karakterin?|Zaman makinesi olsa nereye giderdin?
Kahvaltıda olmazsa olmazın ne?|Alarmı kaç kere ertelersin?|En iyi yaptığın yemek ne?|Asansörde biri konuşmaya başlarsa ne yaparsın?|Bugün canını ne sıktı?
En sevdiğin mevsim hangisi, neden?|Kaybettiğin en değerli şey neydi?|İlk işinde ne kadar kazandın?|Evde tek kalınca ne yaparsın?|Hangi şarkı modunu hemen değiştirir?
Toplu taşımada seni en çok ne rahatsız eder?|Doğum gününde ne istersin?|Rüyanda en son ne gördün?|Bir kuralı kaldırsan hangisi olurdu?|Sınavdan önce ne yaparsın?
Bayramda en sevdiğin şey ne?|Diyet yaparken ilk neyi bozarsın?|Trafikte ne yaparsın?|En utandığın an neydi?|Tatil: deniz mi dağ mı, neden?
""")
KOD_ADLARI = ['Tilki', 'Baykuş', 'Kirpi', 'Yunus', 'Panda', 'Kartal', 'Kaplumbağa', 'Zürafa', 'Koala', 'Penguen', 'Sincap', 'Kurt', 'Flamingo', 'Ahtapot',
              'Bukalemun', 'Kunduz', 'Leylek', 'Vaşak', 'Porsuk', 'Ceylan', 'Lama', 'Serçe', 'Fok', 'Tapir']
