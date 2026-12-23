"""Test sayfalarına teste özel, elle yazılmış bilgi bölümleri ve soru açıklamaları.

- BOLUMLER: test başlığı -> [(ara başlık, [paragraflar])]. Başlıkla eşleşir; ortamlar arası id farkından etkilenmez.
- NOTLAR: soru metni -> kısa açıklama. "Cevaplar ve açıklamalar" bölümünde cevabın altına yazılır.
- SORU_DUZELTMELERI: canlı veritabanındaki hatalı/belirsiz soruları açılışta düzeltir (tekrar çalıştırmak güvenli).
"""

SORU_DUZELTMELERI = [
    # (eski soru metni, yeni soru metni, yeni doğru cevap ya da None)
    ("Bir yarış hafta sonunda En Hızlı Turu (Fastest Lap) atıp yarışı ilk 10'da bitiren pilota kaç ekstra puan verilir?",
     "2025 sezonundan itibaren Formula 1'de yarışın en hızlı turunu atan pilota kaç ekstra puan verilir?",
     "Ekstra puan verilmez"),
    ("Soğuk Savaş terimini ilk kez kullanan yazar/devlet adamı kimdir?",
     "'Soğuk Savaş' terimini 1947'deki bir konuşmasıyla ABD siyasetinde yaygınlaştıran devlet adamı kimdir?",
     None),
    ("Kristof Kolomb'un Amerika'ya ulaştığı ilk geminin adı nedir?",
     "Kristof Kolomb'un 1492'deki ilk Amerika seferinde komuta ettiği amiral gemisinin adı nedir?",
     None),
    ("Çin Seddi'nin inşasını başlatan imparator kimdir?",
     "Daha önceki surları birleştirerek ilk büyük Çin Seddi'ni inşa ettiren imparator kimdir?",
     None),
    ("Büyük Sahra Çölü'nden sonra dünyanın en büyük çölü hangisidir?",
     "Kutup çölleri hariç tutulduğunda, Büyük Sahra'dan sonra dünyanın en büyük çölü hangisidir?",
     None),
    ("Dünya'nın en uzun nehri hangisidir?",
     "Geleneksel ölçümlere göre dünyanın en uzun nehri kabul edilen nehir hangisidir?",
     None),
]


def sorulari_duzelt(db, Soru):
    """Hatalı soruları düzeltir; değişen kayıt sayısını döndürür."""
    degisen = 0
    for eski, yeni, cevap in SORU_DUZELTMELERI:
        for s in Soru.query.filter(Soru.resim_url == eski).all():
            s.resim_url = yeni
            if cevap:
                s.dogru_cevap = cevap
            degisen += 1
    if degisen:
        db.session.commit()
    return degisen


NOTLAR = {
    # --- Zorlu Genel Kültür Maratonu ---
    "Hangi gezegen Güneş Sistemi'ndeki en büyük gezegendir?": "Jüpiter, Güneş Sistemi'ndeki diğer tüm gezegenlerin toplamından iki kattan daha fazla kütleye sahip bir gaz devidir.",
    "'Mona Lisa' tablosu hangi ünlü ressama aittir?": "Leonardo da Vinci tabloyu 1500'lerin başında yaptı; eser bugün Paris'teki Louvre Müzesi'nde sergileniyor.",
    "Geleneksel ölçümlere göre dünyanın en uzun nehri kabul edilen nehir hangisidir?": "Nil yaklaşık 6.650 km ile geleneksel olarak en uzun nehir kabul edilir. Bazı araştırmacılar kaynağın nereden ölçüldüğüne bağlı olarak Amazon'un daha uzun olduğunu savunur.",
    "Hangi elementin kimyasal sembolü 'O' harfidir?": "O, oksijenin simgesidir. Altının simgesi Au (Latince aurum), demirinki Fe (ferrum), karbonunki C'dir.",
    "İnsan vücudundaki en büyük organ hangisidir?": "Deri, bir yetişkinde yaklaşık 2 metrekarelik yüzey alanıyla vücudun en büyük organıdır. İç organlar arasında en büyüğü karaciğerdir.",
    "Türkiye Cumhuriyeti hangi yıl kurulmuştur?": "Cumhuriyet 29 Ekim 1923'te ilan edildi. 1920, TBMM'nin açıldığı yıldır.",
    "'Sefiller' adlı ünlü romanın yazarı kimdir?": "Victor Hugo'nun 1862'de yayımlanan romanı, Jean Valjean'ın hikâyesi üzerinden 19. yüzyıl Fransa'sını anlatır.",
    "Hangi kıta dünyanın en soğuk kıtasıdır?": "Yeryüzünde ölçülen en düşük hava sıcaklıkları Antarktika'da kaydedilmiştir; kıta aynı zamanda en kuru ve en rüzgârlı kıtadır.",
    "Telefonu icat eden kişi kimdir?": "Alexander Graham Bell telefon patentini 1876'da aldı. İtalyan mucit Antonio Meucci'nin daha önceki çalışmaları da tarihte tartışılır.",
    "İstanbul'un fethi hangi padişah döneminde gerçekleşmiştir?": "İstanbul, 29 Mayıs 1453'te II. Mehmed (Fatih Sultan Mehmet) tarafından fethedildi.",
    "Hangi okyanus dünyanın en büyük okyanusudur?": "Pasifik Okyanusu, dünyadaki tüm kara yüzeyinin toplamından daha büyük bir alanı kaplar.",
    "DNA'nın açılımı nedir?": "DNA, deoksiribonükleik asit anlamına gelir ve canlıların kalıtsal bilgisini taşır.",
    "'Romeo ve Juliet' adlı eserin yazarı kimdir?": "William Shakespeare'in trajedisi 1590'ların ortasında yazıldı ve İtalya'nın Verona şehrinde geçer.",
    "Hangi ülke 'Doğan Güneşin Ülkesi' olarak bilinir?": "Japonca'da ülkenin adı olan Nihon, kabaca 'güneşin kaynağı' anlamına gelir.",
    "Bir gün tam olarak kaç dakikadır?": "24 saat × 60 dakika = 1.440 dakika.",
    "Hangi hayvan memelidir ancak uçar?": "Yarasalar, gerçek anlamda uçabilen tek memeli grubudur.",
    "İlk Nobel ödülünü kazanan kadın bilim insanı kimdir?": "Marie Curie 1903'te Fizik Nobel'ini kazandı; 1911'de Kimya Nobel'iyle iki farklı bilim dalında ödül alan ilk kişi oldu.",
    "Hangi renk ışığın ana renklerinden biri değildir?": "Işıkta (ekranlarda) ana renkler kırmızı, yeşil ve mavidir. Sarı, kırmızı ve yeşil ışığın karışımıyla elde edilir; boyalarda ise ana renklerdendir.",
    "Olimpiyat oyunları ilk kez hangi ülkede düzenlenmiştir?": "Antik Olimpiyatlar MÖ 776'da Yunanistan'daki Olympia'da başladı; ilk modern Olimpiyatlar da 1896'da Atina'da yapıldı.",
    "Matbaayı kim icat etmiştir?": "Johannes Gutenberg 1440'lı yıllarda Avrupa'da hareketli metal harfli matbaayı geliştirdi. Çin ve Kore'de daha önce farklı baskı teknikleri kullanılıyordu.",

    # --- Kozmosun Sırları ---
    "Güneş sistemimizde uydusu olmayan iki gezegen hangileridir?": "Merkür ve Venüs'ün doğal uydusu yoktur. Mars'ın iki küçük uydusu (Phobos ve Deimos) vardır.",
    "Güneş sistemindeki en büyük yanardağ olan Olympus Mons hangi gezegendedir?": "Mars'taki Olympus Mons, yaklaşık 22 km yüksekliğiyle Everest'in iki buçuk katından daha yüksektir.",
    "Işık yılı neyin ölçü birimidir?": "Adında 'yıl' geçse de ışık yılı bir mesafe birimidir: ışığın bir yılda aldığı yol, yaklaşık 9,46 trilyon km.",
    "Uzaya giden ilk insan kimdir?": "Sovyet kozmonot Yuri Gagarin, 12 Nisan 1961'de Vostok 1 ile Dünya'nın çevresinde bir tur attı.",
    "Samanyolu Galaksisine en yakın sarmal galaksi hangisidir?": "Andromeda, yaklaşık 2,5 milyon ışık yılı uzaklıktaki en yakın büyük sarmal galaksidir. Macellan Bulutları daha yakındır ama sarmal değil, düzensiz cüce galaksilerdir.",
    "Kara deliklerin çevresindeki, ışığın bile kaçamadığı o sınıra ne ad verilir?": "Olay ufkunun içinden hiçbir şey, ışık bile, dışarı çıkamaz.",
    "Güneşin yapısında en çok bulunan element hangisidir?": "Güneş'in kütlesinin yaklaşık dörtte üçü hidrojen, geri kalanının büyük kısmı helyumdur.",
    "Güneş'e en uzak gezegen (cüce gezegenler hariç) hangisidir?": "Neptün, Güneş'e ortalama 4,5 milyar km uzaklıktadır. Plüton 2006'dan beri cüce gezegen sayılır.",
    "Plüton hangi yıl gezegen statüsünden çıkarılarak 'cüce gezegen' sınıfına alınmıştır?": "Uluslararası Astronomi Birliği 2006'da gezegen tanımını değiştirdi ve Plüton cüce gezegen sınıfına alındı.",
    "Uluslararası Uzay İstasyonu (ISS) dünyanın etrafında bir turunu yaklaşık ne kadar sürede tamamlar?": "ISS saatte yaklaşık 28.000 km hızla döner ve bir turu yaklaşık 90 dakikada tamamlar; bu yüzden günde 15-16 kez gün doğumu görür.",

    # --- Formula 1 Dehası mısın? ---
    "Tarihte en fazla Formula 1 Dünya Şampiyonluğu (7 kez) kazanan pilotlar kimlerdir?": "Michael Schumacher (1994, 1995, 2000-2004) ve Lewis Hamilton (2008, 2014, 2015, 2017-2020) yedişer pilotlar şampiyonluğuyla rekoru paylaşır.",
    "Bir sezonda en çok yarış kazanma rekoruna sahip olan (19 galibiyet) Formula 1 pilotu kimdir?": "Max Verstappen 2023 sezonunda 22 yarışın 19'unu kazandı.",
    "Formula 1 tarihinde en fazla Grand Prix'ye katılan (400'e yaklaşan) 'Emektar' pilot kimdir?": "Fernando Alonso 2001'de başladığı F1 kariyerinde en çok yarışa çıkan pilot rekorunu elinde tutar.",
    "Scuderia Ferrari takımının ikonik rengi ve logosundaki efsanevi sembol nedir?": "Ferrari'nin 'Cavallino Rampante' (şahlanan at) sembolü, Birinci Dünya Savaşı pilotu Francesco Baracca'nın uçağındaki armadan gelir.",
    "Hangi efsanevi Brezilyalı F1 pilotu, 1994 Imola (San Marino) Grand Prix'sindeki kazada hayatını kaybetmiştir?": "Üç kez dünya şampiyonu olan Ayrton Senna'nın ölümü, F1'de güvenlik önlemlerinin köklü biçimde değişmesine yol açtı.",
    "Formula 1 takvimine eklenen ve tarihinde tamamen 'Gece Yarışı' olarak koşulan ilk Grand Prix hangisidir?": "Singapur Grand Prix 2008'de projektör ışıkları altında koşulan ilk F1 yarışı oldu.",
    "Monako GP, Indy 500 ve Le Mans 24 Saat yarışlarını kazanarak tarihte 'Triple Crown' unvanını alan TEK pilot kimdir?": "Graham Hill, motor sporlarının 'Üçlü Taç'ını tamamlayan tek pilottur.",
    "Sadece 18 yaşındayken İspanya Grand Prix'sini kazanarak F1 tarihinin 'En Genç Yarış Kazanan Pilotu' olan isim kimdir?": "Max Verstappen 2016 İspanya Grand Prix'sini 18 yaşında kazandı.",
    "V6 Turbo Hibrit çağına damga vurup, 2014-2021 yılları arasında üst üste 8 kez Takımlar Şampiyonu olan takım hangisidir?": "Mercedes, 2014'te başlayan hibrit motor döneminde sekiz yıl üst üste takımlar şampiyonu oldu.",
    "Formula 1 araçlarındaki DRS (Drag Reduction System) sisteminin temel amacı nedir?": "DRS, belirli bölgelerde arka kanadın bir kanadını açarak hava direncini azaltır ve sollamayı kolaylaştırır.",
    "Uzun düzlükleri nedeniyle dünya çapında 'Hız Tapınağı' (Temple of Speed) olarak bilinen ikonik pist hangisidir?": "İtalya'daki Monza, takvimin en yüksek ortalama hızlarına sahne olan pistidir.",
    "Pilotların kafasını koruyan ve 2018 yılında tartışmalarla birlikte zorunlu hale getirilen güvenlik aparatının adı nedir?": "Halo, kokpitin üzerindeki titanyum koruma çemberidir; sonraki yıllarda birçok kazada pilotların hayatını kurtardığı kabul edilir.",
    "Modern bir Formula 1 aracının 0'dan 100 km/s hıza ulaşması ortalama ne kadar sürer?": "Modern F1 araçları 0-100 km/s hızlanmayı yaklaşık 2,5 saniyede tamamlar; asıl farkı virajlardaki yol tutuşta ve fren performansında yaratırlar.",
    "F1 tarihinde en fazla yarışa ilk sıradan (Pole Pozisyonu) başlayan ve 100 barajını geçen ilk pilot kimdir?": "Lewis Hamilton 2021'de 100. pole pozisyonunu aldı.",
    "2025 sezonundan itibaren Formula 1'de yarışın en hızlı turunu atan pilota kaç ekstra puan verilir?": "2019-2024 arasında en hızlı turu atıp ilk 10'da bitiren pilot 1 ekstra puan alıyordu; bu kural 2025 sezonunda kaldırıldı.",

    # --- Sınırları Zorlayan Genel Kültür ---
    "Tarihte bilinen ilk yazılı antlaşma olan Kadeş Antlaşması, hangi iki uygarlık arasında imzalanmıştır?": "MÖ 1259 civarında Hitit Kralı III. Hattuşili ile Mısır Firavunu II. Ramses arasında imzalanan antlaşmanın bir kopyası İstanbul Arkeoloji Müzeleri'nde bulunur.",
    "Periyodik tablodaki 'W' sembolü hangi elemente aittir?": "W simgesi, tungstenin Almanca adı Wolfram'dan gelir. Tungsten, metaller arasında en yüksek erime noktasına sahiptir.",
    "İnsan vücudundaki en küçük kemik olan 'üzengi kemiği' (stapes) nerede bulunur?": "Üzengi kemiği orta kulakta, ses titreşimlerini iç kulağa ileten üç küçük kemikten biridir.",
    "Edebiyat tarihinin en uzun romanı olarak bilinen ve 7 cilt, yaklaşık 1.2 milyon kelimeden oluşan 'Kayıp Zamanın İzinde' adlı eserin yazarı kimdir?": "Marcel Proust'un eseri 1913-1927 arasında yayımlandı.",
    "Güneş sistemindeki en sıcak gezegen hangisidir?": "Merkür Güneş'e daha yakın olsa da Venüs'ün yoğun karbondioksit atmosferi sera etkisi yaratır ve yüzeyini 460 °C'nin üzerine çıkarır.",
    "1911 yılında Mona Lisa tablosunu Louvre Müzesi'nden çalan İtalyan hırsız kimdir?": "Vincenzo Peruggia tabloyu iki yılı aşkın süre sakladı; eser 1913'te Floransa'da bulundu ve bu olay tabloyu dünya çapında daha da ünlü yaptı.",
    "Matematikte 'Altın Oran' hangi Yunan harfi ile ifade edilir?": "Altın oran yaklaşık 1,618'dir ve Fi (Φ) harfiyle gösterilir.",
    "Dünya üzerinde aynı anda hem Ekvator'dan hem de Başlangıç Meridyeni'nden (Greenwich) geçen tek kıta hangisidir?": "Ekvator ile Başlangıç Meridyeni, Afrika'nın batısında, Gine Körfezi'nde kesişir.",
    "Felsefede 'Cogito, ergo sum' (Düşünüyorum, öyleyse varım) sözü hangi filozofa aittir?": "René Descartes bu ifadeyi 17. yüzyılda, şüphe edilemeyecek ilk bilgiyi ararken ortaya koydu.",
    "Okyanusların en derin noktası olan Mariana Çukuru'nun en dibine verilen isim nedir?": "Challenger Çukuru yaklaşık 10.900 metre derinliktedir; adını 19. yüzyılda bölgeyi inceleyen HMS Challenger gemisinden alır.",

    # --- Coğrafya Dehası ---
    "Asya ile Afrika kıtalarını birbirinden ayıran kanal hangisidir?": "1869'da açılan Süveyş Kanalı Akdeniz'i Kızıldeniz'e bağlar.",
    "Dünyanın en derin çukuru olan Mariana Çukuru hangi okyanustadır?": "Mariana Çukuru, Batı Pasifik'te Mariana Adaları'nın doğusunda yer alır.",
    "Yüzölçümü bakımından dünyanın en küçük ikinci ülkesi hangisidir?": "En küçük ülke Vatikan'dır (yaklaşık 0,44 km²); Monako yaklaşık 2 km² ile ikinci sıradadır.",
    "Afrika kıtasının en yüksek dağı hangisidir?": "Tanzanya'daki Kilimanjaro, yaklaşık 5.895 metre ile Afrika'nın en yüksek noktasıdır. Elbrus Avrupa'nın, Aconcagua Güney Amerika'nın zirvesidir.",
    "Hangi ülke hem ekvator çizgisinin hem de başlangıç meridyeninin üzerinden geçmez?": "Ekvator Brezilya, Endonezya ve Kenya'dan geçer; Hindistan ise iki çizgiye de uzaktır.",
    "Güney Amerika'da denize kıyısı olmayan iki ülke hangileridir?": "Bolivya ve Paraguay, Güney Amerika'nın denize kıyısı olmayan iki ülkesidir.",
    "Kutup çölleri hariç tutulduğunda, Büyük Sahra'dan sonra dünyanın en büyük çölü hangisidir?": "Yağış miktarına göre Antarktika ve Arktik de çöl sayılır ve en büyükleri onlardır. Kutup çölleri hariç tutulunca sıralama Sahra ve ardından Arap Çölü şeklindedir.",
    "Dünyada en çok komşusu olan ülke hangisidir?": "Çin ve Rusya'nın her birinin 14 kara komşusu vardır.",
    "'Horn of Africa' (Afrika Boynuzu) olarak adlandırılan bölgede hangi ülke yer almaz?": "Afrika Boynuzu; Somali, Etiyopya, Eritre ve Cibuti'yi kapsar. Mısır kıtanın kuzeydoğusundadır.",
    "Volga nehri hangi denize dökülür?": "Avrupa'nın en uzun nehri olan Volga, Rusya'dan geçerek Hazar Denizi'ne dökülür.",

    # --- Mitokondrinin Ötesi: İleri Bilim ---
    "İnsan vücudunda en çok bulunan element hangisidir?": "Kütle bakımından vücudun yaklaşık %65'i oksijendir; bunun büyük kısmı sudan gelir. Atom sayısı bakımından ise hidrojen birinci sıradadır.",
    "Periyodik tabloda simgesi 'W' olan elementin adı nedir?": "W simgesi, elementin diğer adı olan Volfram'dan gelir.",
    "Kuantum mekaniğinde belirsizlik ilkesini ortaya koyan fizikçi kimdir?": "Werner Heisenberg 1927'de, bir parçacığın konumu ve momentumunun aynı anda kesin olarak ölçülemeyeceğini gösterdi.",
    "DNA'nın çift sarmal yapısını çözen bilim insanları kimlerdir?": "James Watson ve Francis Crick modeli 1953'te yayımladı; Rosalind Franklin'in X-ışını görüntüleri bu keşifte kritik rol oynadı.",
    "Işığın boşluktaki hızı yaklaşık olarak saniyede kaç kilometredir?": "Işık hızı tam olarak saniyede 299.792,458 km'dir; metrenin tanımı bu değere dayanır.",
    "Evrendeki en soğuk teorik sıcaklık olan 'Mutlak Sıfır' kaç santigrat derecedir?": "Mutlak sıfır 0 Kelvin, yani -273,15 °C'dir.",
    "Radyoaktiviteyi keşfeden bilim insanı kimdir?": "Henri Becquerel radyoaktiviteyi 1896'da uranyum tuzlarıyla keşfetti ve 1903 Nobel Fizik Ödülü'nü Marie ve Pierre Curie ile paylaştı.",
    "Hücre zarı hangi temel yapıdan oluşur?": "Hücre zarı çift katlı fosfolipit tabakadan oluşur; aralarına yerleşmiş proteinler madde geçişini düzenler.",
    "Termodinamiğin ikinci yasası hangi kavramla doğrudan ilişkilidir?": "İkinci yasaya göre yalıtılmış bir sistemin entropisi, yani düzensizliği, zamanla azalmaz.",
    "Büyük Hadron Çarpıştırıcısı (LHC) nerede bulunmaktadır?": "CERN'in 27 km'lik çarpıştırıcısı İsviçre-Fransa sınırında, yerin yaklaşık 100 metre altındadır; Higgs bozonu 2012'de burada keşfedildi.",

    # --- Dünya Tarihi Uzmanı ---
    "Tarihte bilinen ilk yazılı antlaşma olan Kadeş Antlaşması hangi iki devlet arasında imzalanmıştır?": "Kadeş Savaşı'ndan yaklaşık 15 yıl sonra imzalanan antlaşma, bilinen en eski yazılı barış antlaşması kabul edilir.",
    "Magna Carta Libertatum hangi yıl imzalanmıştır?": "İngiltere Kralı John 1215'te Magna Carta'yı kabul etti; belge kralın yetkilerini yasayla sınırlayan ilk metinlerden biridir.",
    "Roma İmparatorluğu'nu MS 395 yılında ikiye bölen imparator kimdir?": "I. Theodosius 395'te ölünce imparatorluk oğulları Arcadius (Doğu) ve Honorius (Batı) arasında kalıcı olarak bölündü.",
    "Yüz Yıl Savaşları hangi iki ülke arasında gerçekleşmiştir?": "Savaşlar 1337-1453 arasında aralıklarla sürdü, yani aslında 116 yıl.",
    "1914'te I. Dünya Savaşı'nın başlamasına neden olan suikast nerede gerçekleşmiştir?": "Avusturya-Macaristan veliahdı Franz Ferdinand, 28 Haziran 1914'te Saraybosna'da öldürüldü.",
    "'Soğuk Savaş' terimini 1947'deki bir konuşmasıyla ABD siyasetinde yaygınlaştıran devlet adamı kimdir?": "Terimi modern anlamıyla ilk kullananlardan biri 1945'teki bir makalesiyle George Orwell'dır; ABD siyasetinde ise Bernard Baruch'un 1947'deki konuşmasıyla yaygınlaştı.",
    "Kristof Kolomb'un 1492'deki ilk Amerika seferinde komuta ettiği amiral gemisinin adı nedir?": "Seferde üç gemi vardı: Santa Maria, Pinta ve Niña. Kolomb'un amiral gemisi Santa Maria'ydı.",
    "Daha önceki surları birleştirerek ilk büyük Çin Seddi'ni inşa ettiren imparator kimdir?": "Çin'i MÖ 221'de birleştiren Qin Shi Huang, önceki devletlerin surlarını birleştirdi. Bugün görülen surların çoğu çok daha sonra, Ming hanedanı döneminde yapıldı.",
    "Fransız İhtilali'nin sembolü olan Bastille Baskını hangi tarihte gerçekleşmiştir?": "14 Temmuz bugün Fransa'nın ulusal bayramıdır.",
    "Sovyetler Birliği'nin çöküşünü hazırlayan 'Perestroyka' ve 'Glasnost' politikalarını kim başlatmıştır?": "Mihail Gorbaçov 1985'te iktidara geldikten sonra ekonomik yeniden yapılanma (perestroyka) ve açıklık (glasnost) politikalarını başlattı.",

    # --- Sanat ve Edebiyatın Derinlikleri ---
    "Don Kişot adlı eserin yazarı Miguel de Cervantes hangi ülkenin vatandaşıdır?": "Don Kişot'un iki cildi 1605 ve 1615'te yayımlandı ve ilk modern romanlardan biri kabul edilir.",
    "'Guernica' adlı ünlü tablo hangi ressama aittir?": "Picasso tabloyu, İspanya İç Savaşı sırasında Guernica kasabasının bombalanmasının ardından 1937'de yaptı.",
    "Nobel Edebiyat Ödülü'nü kazanan ilk yazar kimdir? (1901)": "Fransız şair Sully Prudhomme, 1901'de verilen ilk Nobel Edebiyat Ödülü'nün sahibidir.",
    "Rönesans'ın kalbi olarak bilinen İtalya şehri hangisidir?": "Floransa, Medici ailesinin desteğiyle 15. yüzyılda Rönesans sanatının merkezi oldu.",
    "İlahi Komedya (Divina Commedia) eserinin yazarı Dante Alighieri hangi dilde yazmıştır?": "Dante eseri, dönemin bilim dili Latince yerine Toskana lehçesinde yazdı ve bu, modern İtalyancanın temellerinden biri oldu.",
    "'İnci Küpeli Kız' tablosu ile tanınan Hollandalı ressam kimdir?": "Johannes Vermeer'in tablosu 1665 civarında yapıldı ve Lahey'deki Mauritshuis Müzesi'nde sergileniyor.",
    "William Shakespeare'in 'Olmak ya da olmamak, işte bütün mesele bu' sözü hangi eserinde geçer?": "Söz, Hamlet'in üçüncü perdesindeki ünlü iç konuşmanın ilk cümlesidir.",
    "Yüzyıllık Yalnızlık eserinin 'Büyülü Gerçekçilik' akımıyla yazan Kolombiyalı yazar kimdir?": "Gabriel García Márquez'in 1967'de yayımlanan romanı, Macondo kasabasında Buendía ailesinin yedi kuşağını anlatır. Yazar 1982'de Nobel aldı.",
    "Mona Lisa tablosu şu an hangi müzede sergilenmektedir?": "Mona Lisa, Paris'teki Louvre Müzesi'nde kurşun geçirmez camın arkasında sergilenir.",
    "Türkiye'de Nobel Edebiyat Ödülü'nü alan tek yazar kimdir?": "Orhan Pamuk 2006'da Nobel Edebiyat Ödülü'nü aldı.",

    # --- Kafa Karıştıran 4 İşlem Testi ---
    "35 + 48 - 12 = ?": "Toplama ve çıkarma soldan sağa yapılır: 35 + 48 = 83, 83 - 12 = 71.",
    "12 x 5 + 15 = ?": "Önce çarpma: 12 × 5 = 60, sonra 60 + 15 = 75.",
    "(18 + 14) x 2 = ?": "Önce parantez: 18 + 14 = 32, sonra 32 × 2 = 64.",
    "150 ÷ 5 + 45 = ?": "Önce bölme: 150 ÷ 5 = 30, sonra 30 + 45 = 75.",
    "120 - (45 + 25) = ?": "Önce parantez: 45 + 25 = 70, sonra 120 - 70 = 50.",
    "14 x 6 - 24 = ?": "Önce çarpma: 14 × 6 = 84, sonra 84 - 24 = 60.",
    "(65 + 35) ÷ 4 = ?": "Önce parantez: 65 + 35 = 100, sonra 100 ÷ 4 = 25.",
    "180 ÷ (12 - 3) = ?": "Önce parantez: 12 - 3 = 9, sonra 180 ÷ 9 = 20.",
    "25 x 4 + 15 x 3 = ?": "İki çarpma önce yapılır: 25 × 4 = 100 ve 15 × 3 = 45; sonra 100 + 45 = 145.",
    "320 ÷ 8 + 45 x 2 = ?": "Önce bölme ve çarpma: 320 ÷ 8 = 40, 45 × 2 = 90; sonra 40 + 90 = 130.",
    "85 - (15 x 4) + 20 = ?": "Önce parantez: 15 × 4 = 60; sonra soldan sağa 85 - 60 = 25, 25 + 20 = 45.",
    "16 x 5 - 120 ÷ 3 = ?": "Önce çarpma ve bölme: 16 × 5 = 80, 120 ÷ 3 = 40; sonra 80 - 40 = 40.",
    "23 x 14 = ?": "23 × 14 = 23 × 10 + 23 × 4 = 230 + 92 = 322.",
    "125 + 85 - 45 x 2 = ?": "Önce çarpma: 45 × 2 = 90; sonra 125 + 85 = 210, 210 - 90 = 120.",
    "(340 ÷ 17) + 85 = ?": "Önce parantez: 340 ÷ 17 = 20, sonra 20 + 85 = 105.",
    "15 x (12 - 4) + 110 = ?": "Önce parantez: 12 - 4 = 8; sonra 15 × 8 = 120, 120 + 110 = 230.",

    # --- Emojilerle Atasözü Bil (atasözlerinin anlamları) ---
    "Damlaya damlaya göl olur": "Küçük birikimler zamanla büyük bir varlığa dönüşür; tutumluluğu ve sabrı öğütler.",
    "Bir elin nesi var, iki elin sesi var": "Tek başına yapılamayan işler, birlikte çalışınca başarılır.",
    "Demir tavında dövülür": "Her işin en uygun bir zamanı vardır; fırsat kaçırılmadan değerlendirilmelidir.",
    "Armut dibine düşer": "Çocuklar çoğunlukla anne ve babalarına benzer.",
    "Balık baştan kokar": "Bir toplulukta bozulma önce yöneticilerden başlar.",
    "Sakla samanı, gelir zamanı": "Değersiz görünen bir şey bile bir gün işe yarayabilir; elindekini hor görme.",
    "Tatlı dil yılanı deliğinden çıkarır": "Güzel ve yumuşak sözle en zor işler bile çözülebilir.",
    "Acele işe şeytan karışır": "Aceleyle yapılan işlerde hata yapma olasılığı artar.",
    "Dost acı söyler": "Gerçek dost, hoşa gitmese de doğruyu söyler.",
    "Ayağını yorganına göre uzat": "Harcamalarını gelirine göre ayarla.",
    "Üzüm üzüme baka baka kararır": "İnsanlar birlikte vakit geçirdikleri kişilerden etkilenir.",
    "Komşu komşunun külüne muhtaçtır": "İnsanlar en küçük konularda bile birbirlerine ihtiyaç duyar; komşuluk ilişkileri önemlidir.",
}


BOLUMLER = {
    "Günün Ülkesi: İpuçlarıyla Ülkeyi Bul": [
        ("İpuçları neden bu sırayla açılıyor?", [
            "Bulmacada ilk ipucu kıtadır ve her yanlış tahminde daha belirleyici bir ipucu açılır: nüfus, bayrak renkleri, ülkeden ünlü bir kişi, başkentin baş harfi ve başkent. Sıralama, genel bilgiden özele doğru ilerler. Kıta ve nüfus seni bir bölgeye ve büyüklük sınıfına götürür; bayrak renkleri ve ünlü kişi aynı bölgedeki ülkeleri birbirinden ayırır; başkent ipuçları ise son adımda cevabı neredeyse kesinleştirir.",
            "Bu yüzden ilk tahminin mutlaka en olası ülke olması gerekmez. Kıtanın orta büyüklükte bir ülkesini yazmak, yanlış olsa bile nüfus ipucunu yorumlamanı kolaylaştırır. Bulmacayı nasıl daha az tahminde çözeceğine dair ayrıntılı yöntemleri <a href=\"/blog/gunun-ulkesi-ipuclariyla-ulke-bulma-rehberi\">Günün Ülkesi rehberimizde</a>, en çok karıştırılan başkentleri ise <a href=\"/blog/dunya-baskentleri-ezberleme-karistirilan-baskentler\">başkentler rehberinde</a> bulabilirsin.",
        ]),
    ],
    "Kariyer Yolu: Günün Futbolcusu": [
        ("Kulüp geçmişi neden bu kadar ele verir?", [
            "Bir futbolcunun kariyerindeki kulüp sırası çoğu zaman parmak izi kadar benzersizdir. Aynı iki büyük kulüpte oynamış oyuncu sayısı azdır; üç kulüp art arda geldiğinde aday listesi genellikle tek bir isme iner. Kariyer genellikle oyuncunun kendi ülkesindeki bir altyapıda başlar, bu yüzden ilk kulüp çoğu zaman milliyeti de ele verir.",
            "Her yanlış tahminde sırayla milliyet, mevki, kulüp sayısı, ilk kulüp, son kulüp ve baş harfler açılır. İpuçlarını nasıl birleştireceğini ve örnek bir çözümü <a href=\"/blog/gunun-futbolcusu-nasil-cozulur-kariyer-yolu-rehberi\">Günün Futbolcusu rehberimizde</a> anlattık.",
        ]),
    ],
    "Dörtlü Gruplar: Günün Bulmacası": [
        ("Bulmacayı zorlaştıran ne?", [
            "Dörtlü Gruplar'da zorluk, gizli bağlantıyı bulmaktan çok, birden fazla gruba uyabilen kelimelerden gelir. Bir kelime hem bir il hem bir göl, hem bir dağ hem bir il olabilir. Her bulmacada genellikle beş kelimenin uyduğu bir kategori vardır; fazladan olan kelime, başka bir grubun anahtarıdır.",
            "En güvenli strateji, hiçbir kelimesi başka bir gruba uymayan grubu önce göndermektir. Böylece ekranda kalan kelimeler azalır ve diğer bağlantılar belirginleşir. Tuzak kelimeleri tanıma yöntemlerini ve örnek bir çözüm sürecini <a href=\"/blog/dortlu-gruplar-bulmaca-stratejisi\">Dörtlü Gruplar rehberimizde</a> bulabilirsin.",
        ]),
    ],
    "Dünya Kupası 2026: Bulanık Bayrak Avı": [
        ("Bayrakları bulanıkken tanımanın yolu", [
            "Görsel bulanıkken ayrıntılar kaybolur ama renklerin oranı ve yerleşimi korunur. Dikey üç şeritli bir bayrak ile yatay üç şeritli bir bayrak ilk saniyelerde bile ayırt edilir. Avrupa'da kırmızı, beyaz ve mavi; Afrika'da yeşil, sarı ve kırmızı; Arap ülkelerinde kırmızı, beyaz, siyah ve yeşil sık kullanılır. Bu renk aileleri, seçenekleri hızla daraltmanı sağlar.",
            "2026 Dünya Kupası ilk kez 48 takımla, ABD, Kanada ve Meksika'nın ortak ev sahipliğinde düzenlendi. Takım sayısının artması, kupada daha önce hiç görmediğimiz bayrakların da yer alması anlamına geliyordu. Bayrakları gruplar halinde öğrenmenin yollarını <a href=\"/blog/en-zor-bayrak-testi-dunya-bayraklarini-ezberleme\">bayrak ezberleme rehberimizde</a> anlattık.",
        ]),
    ],
    "Dünya Kupası 2026: Hangi Ülke Şampiyon Olur?": [
        ("48 takımlı ilk Dünya Kupası", [
            "2026 Dünya Kupası, turnuva tarihinde ilk kez 48 takımla oynandı. Takımlar dörderli 12 gruba ayrıldı; her grubun ilk iki takımı ile en iyi sekiz üçüncü, ilk kez düzenlenen 32'li son tura yükseldi. Ev sahipliğini ilk kez üç ülke, ABD, Kanada ve Meksika birlikte üstlendi ve maçlar 16 şehirde oynandı.",
            "Dünya Kupası tarihinde şampiyonluk yalnızca sekiz ülkeye nasip oldu: Brezilya (5), Almanya (4), İtalya (4), Arjantin (3), Fransa (2), Uruguay (2), İngiltere (1) ve İspanya (1). Bu testte favorini seçerken geçmiş başarıların mı, yoksa güncel kadroların mı ağır bastığına karar vermen gerekiyor. Şampiyonların hepsini sayabildiğini düşünüyorsan <a href=\"/oyun/68\">Dünya Kupası Şampiyonlarını Say</a> testini dene.",
        ]),
    ],
    "Süper Lig 25/26 Kör Sıralama": [
        ("Süper Lig'i kör sıralamanın püf noktası", [
            "Süper Lig, Türkiye'nin en üst futbol ligidir ve 1959'da Milli Lig adıyla başladı. Ligin tarihinde şampiyonluk yalnızca altı kulübe nasip oldu: Galatasaray, Fenerbahçe, Beşiktaş, Trabzonspor, Bursaspor ve Başakşehir. Bu tablo, sıralamanın üst kısmının genellikle birkaç büyük kulüp arasında belirlendiğini gösterir.",
            "Kör Sıralama'da bir sonraki takımı bilmediğin için ilk gelen takımı hemen 1. sıraya koymak risklidir. Takımı, ligdeki olası yerine göre listenin uygun yüzdelik dilimine yerleştirmek ve uçları gerçekten en iyi ve en zayıf takımlara saklamak en tutarlı sonucu verir. Yöntemi ayrıntılı olarak <a href=\"/blog/kor-siralama-stratejisi-bilinmeyeni-yerlestirmek\">Kör Sıralama rehberimizde</a> anlattık.",
        ]),
    ],
    "Süper Lig 25/26 O mu Bu mu?": [
        ("Tercihin neye dayanıyor?", [
            "O mu Bu mu kapışmalarında doğru ya da yanlış cevap yoktur; her eşleşmede iki takımdan hangisini daha çok sevdiğini, hangisinin futbolunu daha çok beğendiğini seçersin. Seçtiğin takım bir sonraki tura geçer ve turnuva sonunda kendi şampiyonun belirlenir.",
            "Süper Lig'in köklü rekabetleri bu tür kapışmalarda seçimleri belirgin biçimde etkiler. Beşiktaş 1903'te, Galatasaray 1905'te, Fenerbahçe 1907'de kuruldu; Trabzonspor ise 1967'de kuruldu ve 1976'da şampiyon olarak İstanbul dışından şampiyonluk kazanan ilk kulüp oldu. Türk futbolunun kilometre taşlarını sıralamak istersen <a href=\"/oyun/63\">Türk Futbolu Zaman Çizelgesi</a> testine göz at.",
        ]),
    ],
    "Zorlu Genel Kültür Maratonu": [
        ("Bu testte hangi alanlar var?", [
            "Maraton; astronomi, sanat, coğrafya, kimya, biyoloji, Türkiye tarihi, edebiyat ve icatlar gibi genel kültürün temel alanlarından 20 soru içerir. Soruların çoğu okulda karşılaştığımız ama zamanla unuttuğumuz bilgilerdir. Bu yüzden test, genel kültürünün hangi alanlarda güçlü, hangilerinde zayıf olduğunu görmek için iyi bir başlangıç noktasıdır.",
            "Testi bitirdikten sonra aşağıdaki cevapları ve açıklamaları okumak, yanlış yaptığın konuları pekiştirmenin en hızlı yoludur. Genel kültürünü düzenli olarak geliştirmenin yollarını <a href=\"/blog/genel-kulturu-gelistirmenin-yollari\">bu rehberde</a> topladık.",
        ]),
    ],
    "Kozmosun Sırları: Astronomi ve Uzay": [
        ("Astronomiye kısa bir giriş", [
            "Güneş Sistemi'nde sekiz gezegen vardır: Güneş'e yakından uzağa Merkür, Venüs, Dünya, Mars, Jüpiter, Satürn, Uranüs ve Neptün. İlk dördü kayalık 'karasal' gezegenlerdir; Jüpiter ve Satürn gaz devleri, Uranüs ve Neptün ise buz devleri olarak sınıflandırılır. Plüton 2006'dan beri cüce gezegen sayılır.",
            "Astronomide mesafeler o kadar büyüktür ki kilometre yetersiz kalır. Güneş Sistemi içinde astronomik birim (Dünya ile Güneş arası ortalama mesafe, yaklaşık 150 milyon km), yıldızlar ve galaksiler arasında ise ışık yılı kullanılır. Bu testteki sorular gezegenlerden kara deliklere ve uzay istasyonuna kadar bu temel kavramları yokluyor.",
        ]),
    ],
    "Formula 1 Dehası mısın?": [
        ("Formula 1 hakkında bilinmesi gerekenler", [
            "Formula 1 Dünya Şampiyonası 1950'de başladı. Her sezon dünyanın farklı ülkelerindeki pistlerde koşulan Grand Prix yarışlarından oluşur ve iki şampiyonluk verilir: pilotlar şampiyonluğu ve takımlar (konstrüktörler) şampiyonluğu. Takımlar kendi araçlarını tasarlar; bu yüzden F1'de başarı, pilot yeteneği kadar mühendisliğe de bağlıdır.",
            "Kurallar sık değişir. 2014'te V6 turbo hibrit motorlar, 2018'de Halo koruma çemberi zorunlu hale geldi. 2019-2024 arasında en hızlı tur için verilen bonus puan 2025'te kaldırıldı. Bu testteki sorular rekorlardan efsanevi pistlere, güvenlik teknolojilerinden takım tarihine kadar uzanıyor.",
        ]),
    ],
    "Sınırları Zorlayan Genel Kültür": [
        ("Neden zor?", [
            "Bu test, ilk akla gelen cevabın genellikle yanlış olduğu sorulardan oluşur. Güneş'e en yakın gezegen en sıcak gezegen değildir; en büyük şehir her zaman başkent değildir; tungstenin simgesi T değil W'dir. Soruların her biri, bilinen bir bilginin arkasındaki daha az bilinen ayrıntıyı sorar.",
            "Tarih, kimya, anatomi, edebiyat, sanat tarihi, matematik ve felsefeden gelen sorular, geniş bir genel kültür gerektirir. Bu tarz sorularda en iyi yöntem, şıkları elemek ve sorudaki kelimelere dikkat etmektir. Aşağıdaki açıklamalar, her sorunun arkasındaki hikâyeyi kısaca anlatıyor.",
        ]),
    ],
    "Coğrafya Dehası: Zorlu Lokasyonlar": [
        ("Coğrafya sorularında sık düşülen tuzaklar", [
            "Coğrafya sorularında en çok yapılan hata, sıralamalarda neyin ölçüldüğünü gözden kaçırmaktır. 'En büyük çöl' sorusunda kutup çöllerinin dahil olup olmadığı, 'en uzun nehir' sorusunda ölçümün kaynağın neresinden yapıldığı cevabı değiştirir. Bu yüzden sorunun tam olarak neyi sorduğunu okumak, coğrafya bilgisi kadar önemlidir.",
            "Bu test kanallar, okyanus çukurları, dağlar, çöller ve sınır komşulukları gibi farklı konuları kapsar. Coğrafya bilgini oyunla geliştirmek istersen <a href=\"/guess-world\">ülke tahmin oyununu</a> ve her gün yenilenen <a href=\"/oyun/79\">Günün Ülkesi</a> bulmacasını deneyebilirsin.",
        ]),
    ],
    "Mitokondrinin Ötesi: İleri Bilim": [
        ("Bilimin temel taşları", [
            "Bu test fizik, kimya ve biyolojinin temel keşiflerini yokluyor: ışık hızından mutlak sıfıra, DNA'nın yapısından hücre zarına, radyoaktivitenin keşfinden kuantum mekaniğinin belirsizlik ilkesine kadar. Bu keşiflerin çoğu 19. yüzyılın sonu ile 20. yüzyılın ortası arasında yapıldı ve modern bilimin temelini oluşturdu.",
            "Bilim sorularında sık karıştırılan kavramlar vardır: entropi ile entalpi, radyoaktivite ile X-ışınları, kütlece en bol element ile atom sayısınca en bol element. Aşağıdaki açıklamalar, her sorunun cevabını kısa bir bağlamla birlikte veriyor.",
        ]),
    ],
    "Dünya Tarihi Uzmanı (Zor Seviye)": [
        ("Antik çağdan Soğuk Savaş'a", [
            "Bu test, insanlık tarihinin dönüm noktalarını kronolojik olarak geniş bir yelpazede tarar: Hititler ile Mısır arasındaki Kadeş Antlaşması, Roma İmparatorluğu'nun bölünmesi, Magna Carta, Yüz Yıl Savaşları, Kolomb'un seferi, Fransız İhtilali, I. Dünya Savaşı ve Sovyetler Birliği'nin son yılları.",
            "Tarih sorularında yılı tam olarak bilmesen bile olayları dönemlerine göre sıralayabilmek cevaba ulaşmanı kolaylaştırır. Bu beceriyi geliştirmek için <a href=\"/oyun/62\">Türkiye Tarihi Zaman Çizelgesi</a> testini ve <a href=\"/blog/zaman-cizelgesi-oyunu-tarihleri-dogru-siralama\">zaman çizelgesi rehberimizi</a> öneririz.",
        ]),
    ],
    "Sanat ve Edebiyatın Derinlikleri": [
        ("Eserler ve yaratıcıları", [
            "Sanat ve edebiyat soruları genellikle bir eseri yaratıcısıyla, bir akımı döneminin şehriyle ya da bir sözü kaynağıyla eşleştirmeni ister. Bu testte Rönesans Floransa'sından Hollanda altın çağı resmine, İspanyol edebiyatından Latin Amerika'nın büyülü gerçekçiliğine ve Türkiye'nin Nobel ödüllü yazarına kadar geniş bir alan var.",
            "Eserleri hatırlamanın en iyi yolu, onları bir hikâyeye bağlamaktır: Guernica'nın bir bombardımana tepki olarak yapılması ya da Dante'nin Latince yerine halkın konuştuğu dilde yazması gibi. Aşağıdaki açıklamalar her eserin arkasındaki kısa hikâyeyi veriyor.",
        ]),
    ],
    "Dünya Bayrakları Sınavı": [
        ("Kolaydan zora 35 bayrak", [
            "Sınav, herkesin tanıdığı bayraklarla başlar ve giderek daha az bilinen ülkelere ilerler: Bhutan'ın ejderhalı bayrağı, dünyada dikdörtgen olmayan tek ulusal bayrak olan Nepal bayrağı, Mozambik'in tüfek içeren arması ya da Lübnan'ın sedir ağacı. Her soruda 20 saniyen vardır.",
            "Bayrakları tek tek ezberlemek yerine renk ve desen ailelerine göre öğrenmek çok daha etkilidir. İskandinav haçı, Pan-Afrika renkleri ve hilal-yıldız gibi aileleri ve en çok karıştırılan bayrak çiftlerini <a href=\"/blog/en-zor-bayrak-testi-dunya-bayraklarini-ezberleme\">bayrak ezberleme rehberimizde</a> anlattık.",
        ]),
    ],
    "Kafa Karıştıran 4 İşlem Testi": [
        ("İşlem önceliği kuralı", [
            "Bu testteki soruların çoğu basit görünür ama işlem önceliğini bilmeyi gerektirir. Kural şöyledir: önce parantez içindeki işlemler yapılır; ardından çarpma ve bölme soldan sağa; en son toplama ve çıkarma soldan sağa yapılır. Örneğin 12 × 5 + 15 işleminde önce 12 × 5 = 60 hesaplanır, sonra 15 eklenir ve sonuç 75 olur.",
            "En sık yapılan hata, işlemleri yalnızca soldan sağa yapmaktır. 125 + 85 - 45 × 2 işlemini soldan sağa yaparsan 330 bulursun; doğru cevap ise önce 45 × 2 = 90 hesaplandığı için 120'dir. Aşağıdaki açıklamalar her sorunun adım adım çözümünü gösteriyor.",
        ]),
    ],
    "81 İli Say": [
        ("Plaka kodlarıyla 81 il", [
            "Türkiye'de plaka kodlarının ilk 67'si büyük ölçüde illerin alfabetik sırasına göre verilmiştir: 01 Adana ile başlar, 67 Zonguldak ile biter. 68 ile 81 arasındaki kodlar ise sonradan il statüsü kazanan şehirlere sırayla verilmiştir: Aksaray, Bayburt, Karaman, Kırıkkale, Batman, Şırnak, Bartın, Ardahan, Iğdır, Yalova, Karabük, Kilis, Osmaniye ve Düzce.",
            "Oyunda yazdığın iller plaka sırasına göre kutulara yerleşir; boş kalan kutular hangi illeri atladığını gösterir. En çok unutulan iller genellikle sonradan il olan şehirler ve nüfusu az olan illerdir. Ezber yöntemlerini <a href=\"/blog/81-ili-ezberlemenin-yollari-plaka-kodlari\">81 il rehberimizde</a> anlattık.",
        ]),
    ],
    "Avrupa Birliği Ülkelerini Say": [
        ("Avrupa Birliği'nin 27 üyesi", [
            "Avrupa Birliği'nin temeli 1957'de Roma Antlaşması'yla altı ülke tarafından atıldı: Almanya (Batı Almanya), Fransa, İtalya, Belçika, Hollanda ve Lüksemburg. Birlik sonraki on yıllarda genişledi; en büyük genişleme 2004'te on yeni üyenin katılmasıyla oldu. En son katılan ülke 2013'te Hırvatistan'dır. Birleşik Krallık 2020'de birlikten ayrılınca üye sayısı 27'ye indi.",
            "27 ülkeyi saymanın kolay yolu, birliği bölgelere ayırmaktır: kurucu altılar, İskandinav ve Baltık ülkeleri (Danimarka, İsveç, Finlandiya, Estonya, Letonya, Litvanya), Akdeniz ülkeleri (İspanya, Portekiz, Yunanistan, Malta, Kıbrıs), Orta Avrupa (Avusturya, Polonya, Çekya, Slovakya, Macaristan, Slovenya) ve Balkanlar ile Doğu Avrupa (Hırvatistan, Romanya, Bulgaristan) ve İrlanda. En sık unutulanlar genellikle Malta, Kıbrıs, Slovenya ve Baltık ülkeleridir.",
        ]),
    ],
    "Dünya Kupası Şampiyonlarını Say (1930–2022)": [
        ("Sekiz şampiyon, 22 turnuva", [
            "1930'dan 2022'ye kadar oynanan 22 Dünya Kupası'nın şampiyonları yalnızca sekiz ülkedir. Brezilya beş şampiyonlukla (1958, 1962, 1970, 1994, 2002) zirvededir. Almanya ve İtalya dörder, Arjantin üç (1978, 1986, 2022), Fransa ve Uruguay ikişer, İngiltere ve İspanya birer kez şampiyon olmuştur.",
            "Listeyi hatırlamanın kolay yolu kıtalara ayırmaktır: Güney Amerika'dan Brezilya, Arjantin ve Uruguay; Avrupa'dan Almanya, İtalya, Fransa, İngiltere ve İspanya. Hollanda üç finale çıkmasına rağmen hiç şampiyon olamadığı için oyuncuların sık yazdığı ama listede olmayan bir ülkedir. Kupanın tarihindeki kırılma anlarını <a href=\"/oyun/69\">Dünya Kupası Tarihi Zaman Çizelgesi</a> testinde sıralayabilirsin.",
        ]),
    ],
    "2026 Dünya Kupası Ev Sahibi Şehirlerini Say": [
        ("Üç ülke, 16 şehir", [
            "2026 Dünya Kupası, tarihte ilk kez üç ülkenin ortak ev sahipliğinde oynandı. Maçlar 16 şehirde yapıldı: ABD'den 11, Kanada'dan 2 ve Meksika'dan 3 şehir. ABD şehirleri New York/New Jersey, Los Angeles, Dallas, Houston, Atlanta, Miami, Seattle, San Francisco, Boston, Philadelphia ve Kansas City; Kanada şehirleri Toronto ve Vancouver; Meksika şehirleri ise Mexico City, Guadalajara ve Monterrey'dir.",
            "Mexico City'deki Azteca Stadı, üç farklı Dünya Kupası'nda (1970, 1986 ve 2026) maç ağırlayan ilk stadyum oldu. Şehirleri saymanın kolay yolu ülke ülke ve ABD içinde kıyılara göre ilerlemektir: doğu kıyısı, güney, batı kıyısı ve orta batı.",
        ]),
    ],
    "Süper Lig Şampiyonlarını Say": [
        ("Süper Lig'in altı şampiyonu", [
            "1959'da Milli Lig adıyla başlayan Süper Lig'de bugüne kadar yalnızca altı kulüp şampiyon olabildi. İstanbul'un üç büyükleri Galatasaray, Fenerbahçe ve Beşiktaş, şampiyonlukların büyük çoğunluğunu paylaşır. Trabzonspor 1976'da şampiyon olarak bu tekeli kıran ilk kulüp oldu.",
            "Listenin son iki ismi sürpriz şampiyonlardır: Bursaspor 2009-10 sezonunda, Başakşehir ise 2019-20 sezonunda şampiyon oldu. Oyuncuların en sık unuttuğu isimler genellikle bu ikisidir. Türk futbolunun önemli anlarını sıralamak istersen <a href=\"/oyun/63\">Türk Futbolu Zaman Çizelgesi</a> testini dene.",
        ]),
    ],
    "Türkiye Tarihi Zaman Çizelgesi": [
        ("Malazgirt'ten Marmaray'a", [
            "Bu zaman çizelgesi, Anadolu'nun kapılarının Türklere açıldığı 1071 Malazgirt Meydan Muharebesi'nden 2013'te açılan Marmaray'a kadar yaklaşık bin yıllık bir dönemi kapsar. Olaylar Selçuklu, Osmanlı ve Cumhuriyet dönemlerine yayılır.",
            "Kartları doğru yerleştirmenin yolu birkaç çapa tarihi bilmektir: 1453 İstanbul'un fethi, 1923 Cumhuriyet'in ilanı ve 1938 Atatürk'ün vefatı. Osmanlı'nın modernleşme dönemine ait olaylar (Lale Devri, Tanzimat, I. Meşrutiyet) 1453 ile 1915 arasına; Cumhuriyet'in ilk reformları ise 1923 ile 1938 arasına düşer. Yöntemi <a href=\"/blog/zaman-cizelgesi-oyunu-tarihleri-dogru-siralama\">zaman çizelgesi rehberimizde</a> ayrıntılı olarak anlattık.",
        ]),
    ],
    "Teknoloji Tarihi Zaman Çizelgesi": [
        ("Kişisel bilgisayardan yapay zekâya", [
            "Bu çizelge, kişisel bilgisayar şirketlerinin kurulduğu 1970'lerin ortasından yapay zekâ sohbet araçlarının yaygınlaştığı 2020'lere kadar uzanır. Olaylar kabaca üç döneme ayrılır: kişisel bilgisayar dönemi (Microsoft, Apple, Windows 95), internet dönemi (ilk web sitesi, Google, Wikipedia, Facebook, YouTube) ve akıllı telefon dönemi (iPhone, Android, WhatsApp, Instagram).",
            "Bir olayın hangi döneme ait olduğunu bilmek, yılını bilmesen bile onu doğru yere koymanı sağlar. Örneğin akıllı telefon uygulamalarıyla büyüyen bir hizmet büyük ihtimalle 2007'den sonraya aittir. Örnek bir turu <a href=\"/blog/zaman-cizelgesi-oyunu-tarihleri-dogru-siralama\">zaman çizelgesi rehberimizde</a> adım adım çözdük.",
        ]),
    ],
    "Türk Futbolu Zaman Çizelgesi": [
        ("Kuruluşlardan Avrupa başarılarına", [
            "Türk futbolunun tarihi, 20. yüzyılın başında İstanbul'da kurulan kulüplerle başlar: Beşiktaş 1903'te, Galatasaray 1905'te, Fenerbahçe 1907'de kuruldu. Ulusal lig ise 1959'da Milli Lig adıyla başladı. Milli takım ilk kez 1954'te Dünya Kupası'na katıldı.",
            "Türk futbolunun uluslararası alandaki en parlak dönemi 2000'lerin başıdır: Galatasaray 2000'de UEFA Kupası'nı kazandı, milli takım 2002 Dünya Kupası'nda üçüncü oldu ve EURO 2008'de yarı finale yükseldi. Lig tarihinin sürpriz şampiyonları Bursaspor (2010) ve Başakşehir (2020) ise çizelgenin son kartlarındandır.",
        ]),
    ],
    "Dünya Kupası Tarihi Zaman Çizelgesi": [
        ("1930'dan 2026'ya Dünya Kupası", [
            "İlk Dünya Kupası 1930'da Uruguay'da oynandı ve ev sahibi Uruguay şampiyon oldu. Turnuva, İkinci Dünya Savaşı nedeniyle 1942 ve 1946'da düzenlenemedi. Sonraki on yıllarda Pelé'nin 17 yaşında kazandığı 1958 kupası, İngiltere'nin evinde kazandığı 1966 kupası ve Maradona'nın 1986'daki unutulmaz golleri turnuvanın efsanelerini oluşturdu.",
            "Yakın tarihin dönüm noktaları da çizelgede yer alır: Afrika kıtasında oynanan ilk Dünya Kupası (2010), Almanya'nın yarı finalde Brezilya'yı 7-1 yendiği maç (2014), VAR'ın ilk kez kullanılması (2018), Messi'nin kupayı kaldırdığı Katar finali (2022) ve 48 takımla oynanan ilk Dünya Kupası (2026).",
        ]),
    ],
    "Emojilerle Atasözü Bil": [
        ("Atasözleri neden emojiyle anlatılabilir?", [
            "Atasözleri, kuşaklar boyunca biriken deneyimi kısa ve akılda kalıcı cümlelerle anlatır. Çoğu somut bir imgeye dayanır: damlalar, armut ağacı, demir, yorgan, üzüm. Bu imgeler emojiyle kolayca gösterilebildiği için atasözlerini emojiden tahmin etmek hem eğlenceli hem de öğreticidir.",
            "Bir atasözünü bilmek, yalnızca kelimelerini değil anlamını da bilmektir. Aşağıdaki cevaplar bölümünde testteki her atasözünün ne anlama geldiğini kısaca açıkladık.",
        ]),
    ],
}


from yeni_testler import BOLUMLER as _YENI_BOLUMLER
BOLUMLER.update(_YENI_BOLUMLER)
from goodbye_2026 import BOLUMLER as _GOODBYE_BOLUMLER
BOLUMLER.update(_GOODBYE_BOLUMLER)
from resimli_testler import BOLUMLER as _RESIMLI_BOLUMLER
BOLUMLER.update(_RESIMLI_BOLUMLER)
from ingilizce_testler import BOLUMLER as _INGILIZCE_BOLUMLER
BOLUMLER.update(_INGILIZCE_BOLUMLER)
from hangi_yer import BOLUMLER as _YER_BOLUMLERI
BOLUMLER.update(_YER_BOLUMLERI)


def cevap_anahtari(mod, sorular, icerik, en=False):
    """Testin kendi verisinden 'Cevaplar' bölümü üretir. Uygun değilse None döner."""
    satirlar = []
    if mod == 'klasik_test':
        for s in sorular:
            if s.resim_url and s.dogru_cevap and not s.resim_url.startswith(('/', 'http')):
                satirlar.append(dict(soru=s.resim_url, cevap=s.dogru_cevap, not_=NOTLAR.get(s.resim_url)))
        tur = 'soru'
    elif mod == 'coktan_secmeli':
        for s in icerik.get('sorular') or []:
            if s.get('soru') and s.get('dogru'):
                satirlar.append(dict(soru=s['soru'], cevap=s['dogru'], not_=s.get('not') or NOTLAR.get(s['soru']), resim=s.get('resim') if s.get('kaynak') else None))
        tur = 'soru'
        if satirlar and all(r['resim'] for r in satirlar):    # fotoğraflı test: soru metni yerine fotoğrafın kendisi
            for r in satirlar:
                r['soru'] = ''
            return dict(tur='soru', baslik=('Answers and explanations' if en else 'Cevaplar ve açıklamalar'), satirlar=satirlar)
        # Hep aynı soru metni (ör. "Bu bayrak hangi ülkeye ait?"): yalnızca cevapları listele
        if satirlar and len({r['soru'] for r in satirlar}) == 1:
            return dict(tur='liste', baslik=('Answers in this quiz' if en else 'Bu testteki cevaplar'),
                        ogeler=[r['cevap'] for r in satirlar])
    elif mod == 'emojiden_bil':
        for s in icerik.get('sorular') or []:
            if s.get('cevap'):
                satirlar.append(dict(soru=s.get('emoji', ''), cevap=s['cevap'], not_=s.get('not') or NOTLAR.get(s['cevap'])))
        tur = 'soru'
    elif mod == 'kisilik_testi':
        satirlar = [dict(soru=r.get('emoji', ''), cevap=r['ad'], not_=r.get('aciklama'), resim=r.get('resim'))
                    for r in (icerik.get('sonuclar') or {}).values() if r.get('ad')]
        return dict(tur='soru', baslik=('Possible results' if en else 'Olası sonuçlar'), satirlar=satirlar) if satirlar else None
    elif mod == 'listeyi_tamamla':
        ogeler = [(o.get('etiket') + ' ' if o.get('etiket') else '') + o['ad'] for o in icerik.get('ogeler') or [] if o.get('ad')]
        if ogeler:
            return dict(tur='liste', baslik=('The full list' if en else 'Listenin tamamı'), ogeler=ogeler)
        return None
    elif mod == 'zaman_cizelgesi':
        ogeler = sorted((o for o in icerik.get('ogeler') or [] if o.get('ad') and o.get('yil')), key=lambda o: o['yil'])
        if ogeler:
            return dict(tur='liste', baslik=('Correct order' if en else 'Doğru kronolojik sıra'),
                        ogeler=['%s — %s' % (o.get('tarih') or o['yil'], o['ad']) for o in ogeler])
        return None
    elif mod == 'turnuva_agaci':
        satirlar = [dict(soru=a.get('emoji', ''), cevap=a['ad'], not_=a.get('bilgi')) for a in icerik.get('adaylar') or []]
        return dict(tur='soru', baslik='Adaylar ve 2026 hikâyeleri', ozet='Göster', satirlar=satirlar) if satirlar else None
    else:
        return None
    if not satirlar:
        return None
    return dict(tur=tur, baslik=('Answers and explanations' if en else 'Cevaplar ve açıklamalar'), satirlar=satirlar)
