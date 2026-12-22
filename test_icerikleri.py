# -*- coding: utf-8 -*-
"""Test sayfalarının altındaki "Bu test hakkında" bölümünün metinleri.

MOD_REHBERLERI: her oyun modunun nasıl oynandığını anlatır (tüm testlerde ortak).
TEST_YAZILARI: canlı veritabanındaki test id'sine göre, o teste özel tanıtım yazısı.
Yeni bir test eklenince buraya id'siyle bir yazı eklemek yeterli; yazı yoksa bölüm
yalnızca testin kendi açıklamasını, mod rehberini ve benzer testleri gösterir.
"""

MOD_REHBERLERI = {
    'klasik_test': {
        'ad': 'Klasik Test',
        'adimlar': [
            'Her soruda dört seçenek görürsün; yalnızca biri doğrudur.',
            'Doğru cevabı seçtiğinde bir sonraki soruya geçersin, yanlış cevapta doğru şık gösterilir.',
            'Test bitince kaç soruyu bildiğini ve skorunu görürsün.',
            'Sonucunu paylaşıp arkadaşlarını aynı testte seni geçmeye davet edebilirsin.',
        ],
        'ipucu': 'Emin olmadığın sorularda önce kesin yanlış olan şıkları ele. Dörtten ikiye inmek bile doğru tahmin şansını iki katına çıkarır.',
    },
    'omu_bumu': {
        'ad': 'O mu Bu mu?',
        'adimlar': [
            'Ekranda iki aday karşı karşıya gelir; tercih ettiğine tıklarsın.',
            'Seçtiğin aday bir sonraki tura geçer, diğeri elenir.',
            'Turlar ilerledikçe kalan adaylar birbirleriyle eşleşir ve sonunda tek bir şampiyon kalır.',
            'Şampiyonun belirlenince diğer oyuncuların en çok hangi adayı seçtiğini istatistik sayfasında görebilirsin.',
        ],
        'ipucu': 'Doğru ya da yanlış cevap yok; amaç kendi zevkini ortaya koymak. Aynı testi tekrar oynadığında eşleşmeler değişebilir, farklı bir şampiyon çıkması da mümkün.',
    },
    'turnuva': {
        'ad': 'Turnuva Ağacı',
        'adimlar': [
            'Adaylar bir eleme ağacına yerleştirilir ve ikişerli eşleşir.',
            'Her eşleşmede favorini seçersin; kazanan bir üst tura çıkar.',
            'Çeyrek final, yarı final ve finalden sonra şampiyon belirlenir.',
        ],
        'ipucu': 'Final eşleşmesi çoğu zaman en zor seçimdir. İlk turlarda hızlı karar verip enerjini son turlara saklayabilirsin.',
    },
    'kor_siralama': {
        'ad': 'Kör Sıralama',
        'adimlar': [
            'Adaylar teker teker ekrana gelir; bir sonrakinin ne olacağını bilmezsin.',
            'Gelen adayı listedeki boş sıralardan birine yerleştirirsin.',
            'Bir sıraya yerleştirdiğin adayı sonradan değiştiremezsin.',
            'Bütün sıralar dolunca ortaya çıkan listeni paylaşabilirsin.',
        ],
        'ipucu': 'İlk sıraları erken doldurma. Çok sevdiğin bir aday daha sonra gelebilir; üst sıraları gerçekten emin olduğun adaylara sakla.',
    },
    'piksel_avcisi': {
        'ad': 'Piksel Avcısı',
        'adimlar': [
            'Bulanık, pikselli bir görsel ekrana gelir.',
            'Süre ilerledikçe görsel yavaş yavaş netleşir.',
            'Görseldeki cevabı ne kadar erken bilirsen o kadar çok puan alırsın.',
        ],
        'ipucu': 'Ayrıntı yerine renklere ve genel şekle bak. Logolarda renk düzeni, oyuncularda saç ve forma rengi çoğu zaman ilk saniyelerde ele verir.',
    },
    'sesli_quiz': {
        'ad': 'Sesli Quiz (5 Saniye Challenge)',
        'adimlar': [
            'Bir şarkının yalnızca birkaç saniyelik kısmı çalınır.',
            'Seçenekler arasından şarkıyı bulursun.',
            'Kaç şarkıyı doğru bildiğin test sonunda skor olarak gösterilir.',
        ],
        'ipucu': 'Kulaklıkla oynamak ritim ve vokal ayrıntılarını duymayı kolaylaştırır. Sözlere değil, girişteki melodi ve ritme odaklan.',
    },
    'casus_kim': {
        'ad': 'Casus Kim?',
        'adimlar': [
            'Her soruda dört seçenek görürsün.',
            'Bunlardan üçü ortak bir özelliği paylaşır; biri gruba ait değildir.',
            'Aralarına sızan “casus” seçeneği bulursun.',
        ],
        'ipucu': 'Önce üç seçeneği birleştiren ortak noktayı bul. Ortak nokta netleşince dışarıda kalan seçenek kendiliğinden ortaya çıkar.',
    },
    'kim_populer': {
        'ad': 'Kim Daha Popüler?',
        'adimlar': [
            'İki seçenek ve bir ölçüt görürsün (örneğin aynı anda oynayan kişi sayısı).',
            'Hangisinin daha yüksek değere sahip olduğunu tahmin edersin.',
            'Doğru tahminde seri devam eder, yanlışta oyun biter.',
        ],
        'ipucu': 'Yeni çıkan ve popülerliği hızlı yükselen içerikler çoğu zaman beklenenden yüksek sayılara ulaşır. Sadece ünlü olana değil, zamanlamaya da bak.',
    },
    'butce_savasi': {
        'ad': 'Bütçe Savaşı',
        'adimlar': [
            'Sınırlı bir bütçeyle başlarsın.',
            'Her adayın bir fiyatı vardır; bütçeni aşmadan kendi ekibini kurarsın.',
            'Ekibin tamamlanınca seçtiğin kadroyu paylaşabilirsin.',
        ],
        'ipucu': 'Bütün parayı bir iki pahalı adaya harcamak ekibin geri kalanını zayıflatır. Dengeli bir kadro kurmayı dene.',
    },
    'surat_yarisi': {
        'ad': 'Sürat Yarışı',
        'adimlar': [
            'Sorular süreye karşı gelir.',
            'Hızlı ve doğru cevaplar daha fazla puan kazandırır.',
            'Süre bitince toplam puanın hesaplanır.',
        ],
        'ipucu': 'Bir soruda takılırsan zaman kaybetme; hız bu modda doğruluk kadar önemlidir.',
    },
    'normal': {
        'ad': 'Quiz',
        'adimlar': [
            'Soruları sırayla cevaplarsın.',
            'Doğru cevaplar puanına eklenir.',
            'Test sonunda skorunu görüp paylaşabilirsin.',
        ],
        'ipucu': 'Acele etme, her soruyu dikkatlice oku.',
    },
    'kisilik_testi': {
        'ad': 'Kişilik Testi',
        'adimlar': [
            'Her soruda sana en yakın gelen seçeneği işaretlersin; doğru ya da yanlış cevap yoktur.',
            'Her seçim, sonuçlardan birine puan ekler.',
            'Son soruyu cevaplayınca en çok puan toplayan sonuç senin sonucun olur.',
            'Sonucunu paylaşınca arkadaşların aynı testi çözüp ne çıktıklarını karşılaştırabilir.',
        ],
        'ipucu': 'Uzun uzun düşünme; ilk aklına gelen cevap genelde seni en iyi anlatan cevaptır.',
    },
    'listeyi_tamamla': {
        'ad': 'Listeyi Tamamla',
        'adimlar': [
            'Başlat dediğinde süre işlemeye başlar.',
            'Aklına gelen cevabı kutuya yazarsın; doğruysa Enter\'a basmana gerek kalmadan listede yerine oturur.',
            'Türkçe karakter kullanmasan da olur, bilinen kısa adlar da kabul edilir.',
            'Süre bitince ya da pes edince kaçırdığın cevaplar gösterilir.',
        ],
        'ipucu': 'Rastgele düşünmek yerine bir sıra izle: harita üzerinde bölge bölge ya da alfabetik gitmek çok daha fazla cevap hatırlatır.',
    },
    'kariyer_yolu': {
        'ad': 'Kariyer Yolu',
        'adimlar': [
            'Günün futbolcusunun oynadığı kulüpleri sırasıyla görürsün.',
            'Futbolcunun adını yazıp tahmin edersin; 6 deneme hakkın vardır.',
            'İkinci yanlış tahminde uyruk, dördüncüde mevki ipucu açılır.',
            'Her gün yeni bir futbolcu gelir; sonucunu cevabı ele vermeden paylaşabilirsin.',
        ],
        'ipucu': 'Önce kariyerin ortasındaki büyük kulüplere bak; bir oyuncuyu en çok onlar ele verir.',
    },
    'zaman_cizelgesi': {
        'ad': 'Zaman Çizelgesi',
        'adimlar': [
            'Çizelgede yılıyla birlikte bir başlangıç kartı durur.',
            'Her turda yeni bir olay çekilir; onu çizelgede doğru araya yerleştirirsin.',
            'Doğru yerleştirince kartın yılı açılır. Yanlışta bir can kaybedersin ve kart doğru yerine gider.',
            'Canların bitene ya da kartlar tükenene kadar devam edersin.',
        ],
        'ipucu': 'Emin olmadığın kartta en yakın bildiğin olayı referans al ve "ondan önce mi sonra mı?" diye sor.',
    },
    'dortlu_gruplar': {
        'ad': 'Dörtlü Gruplar',
        'adimlar': [
            '16 kelimenin arasından ortak bir noktası olan dördünü seçersin.',
            'Doğru grubu bulunca grup adıyla birlikte açılır.',
            'Yanlış seçimde bir hata hakkın gider; toplam 4 hata hakkın vardır.',
            'Her gün yeni bir bulmaca gelir; sonucunu renkli kutularla paylaşabilirsin.',
        ],
        'ipucu': 'Bazı kelimeler birden fazla gruba uyar gibi görünür. Önce sadece tek bir gruba uyabilecek kelimeleri bul.',
    },
    'emojiden_bil': {
        'ad': 'Emojiden Bil',
        'adimlar': [
            'Her soruda emojilerle anlatılan bir film, atasözü ya da kavram görürsün.',
            'Dört şıktan doğru olanı seçersin.',
            'Ne kadar hızlı cevap verirsen o kadar çok puan alırsın.',
            'Test sonunda skorunu paylaşıp arkadaşlarına meydan okuyabilirsin.',
        ],
        'ipucu': 'Emojileri tek tek değil bir cümle gibi oku; çoğu zaman sıralamaları da bir ipucudur.',
    },
    'coktan_secmeli': {
        'ad': 'Çoktan Seçmeli',
        'adimlar': [
            'Her soruda dört şık görürsün; bazı sorularda bir görsel de vardır.',
            'Süre bitmeden doğru şıkkı seçersin.',
            'Ne kadar hızlı cevap verirsen o kadar çok puan alırsın.',
            'Test sonunda skorunu paylaşıp arkadaşlarına meydan okuyabilirsin.',
        ],
        'ipucu': 'Emin olmadığın soruda önce kesin yanlış olan şıkları ele; kalan ikisi arasında seçmek çok daha kolay.',
    },
    'turnuva_agaci': {
        'ad': 'Turnuva Ağacı',
        'adimlar': [
            'Kaç adayla oynayacağını seçersin; kısa turnuvada adaylar kura ile belirlenir.',
            'Her eşleşmede iki adaydan birini seçersin, seçtiğin bir üst tura çıkar.',
            'Yanlış dokunursan "Geri al" ile son seçimini değiştirebilirsin.',
            'Finalden sonra ilk dördünü, diğer oyuncuların şampiyonlarını görür ve sonucunu paylaşırsın.',
        ],
        'ipucu': 'Doğru ya da yanlış cevap yok. Kararsız kaldığında kartın altındaki kısa bilgiyi oku.',
    },
    'hangi_yer': {
        'ad': 'Hangi Yer?',
        'adimlar': [
            'Her turda gerçek bir fotoğraf görürsün; büyütüp ayrıntılarına bakabilirsin.',
            'Çekildiği yeri düşündüğün noktada haritaya dokunup iğneyi bırakırsın.',
            'Paket yıl da soruyorsa kaydırıcıdan yılı seçersin.',
            'Sunucu mesafeyi ve yıl farkını hesaplar; 5 turun sonunda bütün iğnelerini aynı haritada görürsün.',
        ],
        'ipucu': 'Önce kıtayı bul: bitki örtüsü, tabelaların alfabesi ve çatıların biçimi çoğu zaman yeter. Sonra yakınlaştır.',
    },
    'gunun_ulkesi': {
        'ad': 'Günün Ülkesi',
        'adimlar': [
            'Oyun ilk ipucuyla, ülkenin bulunduğu kıtayla başlar.',
            'Ülkenin adını yazıp tahmin edersin; 6 deneme hakkın vardır.',
            'Her yanlış tahminde yeni bir ipucu açılır: nüfus, bayrak renkleri, ünlü olduğu şey, başkentin baş harfi ve başkent.',
            'Her gün yeni bir ülke gelir; sonucunu cevabı ele vermeden paylaşabilirsin.',
        ],
        'ipucu': 'İlk tahmini rastgele yapma; kıtadaki büyük ülkelerden birini seçersen nüfus ipucuyla çok şey elersin.',
    },
    'ses_parcasi': {
        'ad': 'Ses Parçası',
        'adimlar': [
            'Şarkının ilk 1 saniyesini dinlersin.',
            'Bilemezsen "Biraz daha" diyerek 2, 4, 8 ve 16 saniyeye kadar uzatabilirsin.',
            'Ne kadar kısa dinleyip bilirsen o kadar çok puan alırsın.',
            'Yanlış şıkta o soruyu kaybedersin ve doğru cevap gösterilir.',
        ],
        'ipucu': 'İlk saniyede şarkının tınısına odaklan: giriş enstrümanı çoğu zaman şarkıyı ele verir.',
    },
}

TEST_YAZILARI = {
    6: "Galatasaray’ın 2025/26 sezonu kadrosundaki futbolcular bu testte pikselli fotoğraflarla karşına çıkıyor. "
       "Görsel her saniye biraz daha netleşiyor; oyuncuyu ne kadar erken tanırsan puanın o kadar yüksek oluyor. "
       "Kadroyu yakından takip eden bir taraftarsan yüzleri ilk bakışta yakalamak zor olmayacak. Yeni transferler ise "
       "işi zorlaştırabilir. Testi bitirdikten sonra skorunu arkadaşlarınla karşılaştırıp kimin daha iyi Galatasaray "
       "bildiğini görebilirsin.",
    7: "Süper Lig 2025/26 sezonunun takımlarını kör sıralama formatında en iyiden en kötüye diziyorsun. Takımlar sırayla geliyor "
       "ve bir sonraki takımın hangisi olduğunu bilmiyorsun. Bu yüzden her yerleştirme küçük bir risk taşıyor: "
       "favorini erken bir sıraya koyarsan daha sonra gelen büyük bir rakibe yer kalmayabilir. Sonunda oluşan liste "
       "tamamen senin futbol zevkini ve takım tercihlerini yansıtır.",
    8: "Süper Lig 2025/2026 sezonunda mücadele eden kulüplerin logoları bu testte pikselli olarak gösteriliyor. "
       "Logo yavaş yavaş netleşirken renklerden, armanın şeklinden ve küçük ayrıntılardan yola çıkarak takımı "
       "tahmin ediyorsun. Ligi yeni takip etmeye başlayanlar için kulüp armalarını öğrenmenin de eğlenceli bir yolu.",
    9: "Süper Lig 2025/26 takımlarını ikişerli eşleşmelerle karşılaştırıyorsun. Her turda tercih ettiğin kulübü "
       "seçiyorsun ve sonunda tek bir favori kalıyor. Doğru ya da yanlış yok; amaç hangi kulübü daha çok sevdiğini "
       "ya da hangisinin bu sezon daha iyi olduğunu düşündüğünü ortaya koymak. Diğer oyuncuların seçimlerini "
       "istatistiklerde görebilirsin.",
    10: "Formula 1 tarihinin ve bugünün ikonik pilotları bu testte karşı karşıya geliyor. Farklı dönemlerde yarışmış "
        "şampiyonları birbiriyle kıyaslamak kolay değil: araçlar, kurallar ve rakipler her dönemde değişti. Bu yüzden "
        "seçimin hem istatistiklere hem de pilotların sende bıraktığı izlenime dayanıyor. Sonunda kalan pilot, senin "
        "gözünde pistin gerçek hakimi.",
    12: "Video oyunu dünyasının efsane oyunları, karakterleri ve konsolları bu O mu Bu mu testinde eşleşiyor. Her turda "
        "iki seçenekten birini seçiyor ve favorini bir üst tura taşıyorsun. Farklı türlerden ve dönemlerden yapımlar "
        "aynı eşleşmeye düşebiliyor; bu da seçimi daha ilginç hale getiriyor.",
    14: "Tarih, bilim, coğrafya ve sanat konularından oluşan 20 soruluk bir genel kültür testi. Sorular tek bir alana "
        "odaklanmadığı için geniş bir bilgi birikimi isteniyor. Her soruda dört şık var ve yalnızca biri doğru. "
        "Testi bitirince kaç soruyu bildiğini görüyor, sonucunu paylaşarak arkadaşlarını aynı soruları çözmeye "
        "davet edebiliyorsun.",
    15: "Marvel Sinematik Evreni filmlerini kör sıralama formatında 1’den 10’a diziyorsun. Filmler teker teker geliyor "
        "ve sıradaki filmi bilmeden yerleştirme yapıyorsun. En sevdiğin filmi erken bir sıraya koyarsan daha sonra "
        "gelen başka bir favoriye yer kalmayabilir. Sonuç listen, MCU zevkini gösteren kişisel bir sıralama olur.",
    16: "Valorant ajanlarının görselleri bu testte bulanıklaştırılmış olarak geliyor. Görsel netleşmeden ajanı "
        "tanımaya çalışıyorsun; erken tahmin daha çok puan demek. Ajanların renk paletleri, kıyafetleri ve siluetleri "
        "en büyük ipucun. Valorant oynayanlar için kendi bilgisini test etmenin hızlı bir yolu.",
    18: "Bu Casus Kim testinde her soruda dört oyun görüyorsun. Bunlardan üçü aynı stüdyo tarafından geliştirildi, "
        "biri ise farklı bir stüdyoya ait. Senin işin, aralarına sızan oyunu bulmak. Hangi oyunu hangi stüdyonun "
        "yaptığını bilen oyuncular için keyifli bir bilgi testi.",
    19: "Hangi oyunun aynı anda daha fazla oyuncu tarafından oynandığını tahmin ediyorsun. Karşılaştırmalar Steam’deki "
        "eşzamanlı oyuncu rekorlarına dayanıyor. Bazı sonuçlar şaşırtıcı olabilir: her zaman en çok konuşulan oyun en "
        "yüksek rekoru kırmış olmuyor. Doğru tahminlerle serini uzat ve en yüksek skoru hedefle.",
    20: "Formula 1 tarihi, kuralları, aerodinamiği ve efsane pilotları hakkında 15 soruluk bir test. Sorular hem eski "
        "dönemleri hem de günümüz yarışlarını kapsıyor. F1’i düzenli izleyenler için bile zorlayıcı sorular var. "
        "Testin sonunda skorunu görüp diğer F1 meraklılarıyla kıyaslayabilirsin.",
    22: "2026 Dünya Kupası’nın favori ülkeleri bu testte ikişerli eşleşiyor. Her turda şampiyon olmasını beklediğin "
        "takımı seçiyor ve favorini finale kadar taşıyorsun. Sonunda kalan ülke, senin şampiyonluk tahminin. "
        "Diğer oyuncuların en çok hangi ülkeyi seçtiğini istatistiklerde görebilirsin.",
    23: "2026 Dünya Kupası’na katılan ülkelerin bayrakları bu testte bulanık olarak gösteriliyor. Bayrak yavaş yavaş "
        "netleşirken renklerden ve desenlerden yola çıkarak ülkeyi tahmin ediyorsun. Benzer renkli bayraklar işi "
        "zorlaştırıyor; özellikle aynı renk düzenini paylaşan ülkelere dikkat et.",
    24: "2026 Dünya Kupası formaları bu testte tasarımlarıyla yarışıyor. Her eşleşmede daha şık bulduğun formayı "
        "seçiyorsun. Renkler, desenler ve ülkelerin geleneksel forma çizgileri seçimini etkileyebilir. Sonunda kalan "
        "forma, senin gözünde turnuvanın en iyi tasarımı.",
    25: "Dünya Kupası tarihinde büyük şaşkınlık yaratan sonuçlar bu testte karşı karşıya geliyor. Her turda hangi "
        "sürprizin daha inanılmaz olduğunu seçiyorsun. Favorilerin beklenmedik şekilde elendiği maçlar ve küçük "
        "takımların tarihi zaferleri arasında karar vermek her zaman kolay değil.",
    26: "Dünya Kupası tarihine damga vurmuş efsane futbolcular bu testte eşleşiyor. Farklı dönemlerde oynamış "
        "yıldızları birbiriyle kıyaslamak futbolseverlerin en sevdiği tartışmalardan biri. Her turda bir efsaneyi "
        "seçiyor ve sonunda kendi gözündeki en büyük ismi belirliyorsun.",
    27: "Futbola gelen yeni kurallar ve kural önerileri bu testte karşılaştırılıyor. Her eşleşmede oyuna daha çok katkı "
        "sağlayacağını düşündüğün kuralı seçiyorsun. Sonunda kalan kural, senin gözünde futbolu en iyi şekilde "
        "değiştirecek olan.",
    28: "IMDb’nin en yüksek puanlı filmleri bu testte ikişerli eşleşiyor. Her turda daha iyi bulduğun filmi seçiyor "
        "ve kendi en iyi filmini belirliyorsun. Listede farklı türlerden ve dönemlerden klasikler olduğu için bazı "
        "eşleşmeler gerçekten zor olabilir.",
    29: "Dünyanın en sevilen dizilerinden hangisinin daha çok izlendiğini tahmin ediyorsun. Karşılaştırmalar TMDB "
        "verilerine dayanıyor. Doğru tahminle serini uzatıyor, yanlışta oyunu bitiriyorsun. Popülerlik ile kalite her "
        "zaman aynı şey değil; bazı sonuçlar seni şaşırtabilir.",
    30: "Issız bir adaya düştüğünü ve hayatta kalmak için Kick Türkiye yayıncılarından bir ekip kurman gerektiğini "
        "düşün. Bütçen 15 dolar ve her yayıncının bir fiyatı var. Bütçeyi aşmadan en iyi ekibi kurmaya çalışıyorsun. "
        "Kurduğun kadroyu paylaşıp arkadaşlarının ekibiyle karşılaştırabilirsin.",
    31: "Bu Casus Kim testinde her soruda dört oyun karakteri görüyorsun. Üçü aynı oyundan, biri farklı bir oyundan. "
        "Aralarındaki casusu bulmak için karakterlerin hangi oyuna ait olduğunu bilmen gerekiyor. Oyun kültürüne "
        "hakim olanlar için hızlı ve eğlenceli bir test.",
    32: "Türkçe rap şarkılarının yalnızca birkaç saniyelik bölümünü dinleyip şarkıyı bulmaya çalışıyorsun. Liste "
        "farklı dönemlerden ve farklı sanatçılardan tanınmış parçalardan oluşuyor. Türkçe rapi uzun süredir "
        "dinleyenler için bile kısa bir giriş parçasından şarkıyı tanımak zorlayıcı olabilir.",
    33: "Türkçe pop şarkılarının kısa bölümlerini dinleyerek şarkıyı tahmin ettiğin bir müzik testi. Liste sevilen "
        "ve çok dinlenen parçalardan oluşuyor. Birkaç saniyelik bir giriş melodisinden şarkıyı tanıyıp "
        "tanıyamayacağını görmek için kulaklığını tak ve başla.",
    34: "Motive’nin şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda şarkının kısa bir bölümü "
        "çalınıyor ve seçenekler arasından doğru parçayı buluyorsun. Sanatçıyı düzenli dinleyenler için bile kısa "
        "bir bölümden şarkıyı ayırt etmek zor olabilir.",
    35: "Ezhel’in şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda bir parçanın birkaç saniyelik "
        "bölümü çalınıyor, sen de doğru şarkıyı seçiyorsun. Gerçek bir Ezhel dinleyicisi olup olmadığını skorunla "
        "kanıtlayabilirsin.",
    36: "Ceza’nın şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda bir parçanın kısa bir bölümü "
        "çalınıyor ve seçenekler arasından doğru şarkıyı buluyorsun. Türkçe rapin uzun yıllardır bilinen isimlerinden "
        "birinin şarkılarını ne kadar hatırladığını test et.",
    37: "Sagopa Kajmer’in şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda şarkının kısa bir "
        "bölümünü dinliyor ve doğru parçayı seçiyorsun. Sanatçının farklı dönemlerinden şarkıları ayırt etmek "
        "dikkatli bir kulak istiyor.",
    38: "Blok3’ün şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda bir parçanın birkaç saniyelik "
        "bölümü çalınıyor, sen de seçenekler arasından doğru şarkıyı buluyorsun. Skorunu paylaşıp diğer "
        "dinleyicilerle kıyaslayabilirsin.",
    39: "UZI’nin şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda bir şarkının kısa bir bölümünü "
        "dinliyor ve doğru parçayı seçiyorsun. Sadece birkaç saniyeden şarkıyı tanımak, sanatçıyı ne kadar yakından "
        "takip ettiğini gösterir.",
    40: "Ati242’nin şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda bir parçanın kısa bir "
        "bölümü çalınıyor ve seçenekler arasından doğru şarkıyı buluyorsun. Gerçek bir dinleyici olup olmadığını "
        "skorunla göster.",
    41: "Lvbel C5’in şarkılarını ne kadar iyi tanıdığını ölçen bir sesli test. Her soruda şarkının birkaç saniyelik "
        "bölümü çalınıyor, sen de doğru parçayı seçiyorsun. Skorunu paylaşarak arkadaşlarını da teste davet "
        "edebilirsin.",
    42: "IMDb’nin en yüksek puanlı dizileri bu testte eşleşmelerle yarışıyor. Her turda daha iyi bulduğun diziyi "
        "seçiyor ve sonunda kendi gözündeki en iyi diziyi belirliyorsun. Farklı türlerden ve dönemlerden dizilerin "
        "aynı eşleşmeye düşmesi seçimleri zorlaştırıyor.",
    43: "IMDb’nin en efsanevi filmleri bu testte karşı karşıya geliyor. Her eşleşmede daha iyi bulduğun filmi seçiyor, "
        "turlar ilerledikçe kendi en iyi filmine ulaşıyorsun. Sinema tarihinin klasikleri arasında yalnızca birini "
        "seçmek kolay değil.",
    45: "Zorluk seviyesi yüksek sorulardan oluşan bir genel kültür testi. Sorular farklı alanlardan geliyor ve "
        "ezbere değil, gerçek bilgi birikimine dayanıyor. Her soruda dört şık var ve yalnızca biri doğru. Hepsini "
        "bilmek çok zor; skorunu paylaşıp arkadaşlarının ne kadar yapabildiğini gör.",
    46: "Oyun dünyasının en sevilmeyen ve en sinir bozucu karakterleri bu testte karşı karşıya geliyor. Her turda "
        "daha çok gıcık olduğun karakteri seçiyorsun. Sonunda kalan karakter, senin gözünde oyun tarihinin en "
        "sevilmeyen ismi.",
    47: "2026’da vizyona girmesi beklenen filmler bu testte eşleşiyor. Her turda daha çok beklediğin filmi seçiyor ve "
        "sonunda yılın en çok merak ettiğin yapımını belirliyorsun. Diğer oyuncuların seçimlerini istatistiklerde "
        "görebilirsin.",
    48: "Gece acıktığında yenilecek en iyi yemek hangisi? Bu testte sevilen gece atıştırmalıkları ve yemekler "
        "ikişerli eşleşiyor. Her turda canının daha çok çektiğini seçiyor ve sonunda kendi gece yemeği favorini "
        "buluyorsun.",
    49: "Farklı dönemlerden ve bölgelerden sorularla hazırlanmış zor seviye bir dünya tarihi testi. Antik çağdan "
        "yakın tarihe uzanan olaylar, savaşlar ve önemli kişiler hakkında sorular var. Her soruda dört şık var ve "
        "yalnızca biri doğru.",
    50: "Fizik, kimya ve biyolojiden ileri seviye sorulardan oluşan bir bilim testi. Okulda öğrenilen temel "
        "bilgilerin ötesine geçen sorularla bilim bilgini sınıyorsun. Her soruda dört şık var ve yalnızca biri doğru.",
    51: "Harita bilgini zorlayan ileri seviye bir coğrafya testi. Başkentler, sınırlar, doğal oluşumlar ve az bilinen "
        "lokasyonlar hakkında sorular var. Her soruda dört şık var ve yalnızca biri doğru.",
    52: "Dünya edebiyatı klasikleri ve sanat tarihi üzerine hazırlanmış zorlu bir test. Yazarlar, eserler, ressamlar "
        "ve sanat akımları hakkında sorularla bilgini ölçüyorsun. Her soruda dört şık var ve yalnızca biri doğru.",
    53: "Gezegenler, yıldızlar, galaksiler ve evrenin işleyişi hakkında sorulardan oluşan bir astronomi testi. "
        "Uzay meraklıları için temel bilgilerin ötesine geçen sorular var. Her soruda dört şık var ve yalnızca biri "
        "doğru.",
    54: "Türkiye’de en çok dinlenen 50 şarkıyı birkaç saniyelik bölümlerinden tanımaya çalıştığın bir müzik testi. "
        "Liste farklı türlerden popüler parçalardan oluşuyor. Kulaklığını tak, şarkının kısa girişini dinle ve doğru "
        "parçayı seç.",
}

# Adayları listelenebilen (cevabı olmayan, oylama/sıralama tabanlı) modlar
ADAY_LISTELENEN_MODLAR = {'omu_bumu', 'turnuva', 'kor_siralama', 'butce_savasi', 'kim_populer'}


def adaylari_cikar(oyun_modu, sorular):
    """Oylama/sıralama modlarında sayfada listelenecek aday isimlerini döndürür."""
    if oyun_modu not in ADAY_LISTELENEN_MODLAR:
        return []
    adaylar = []
    for s in sorular:
        parcalar = [p.strip() for p in str(s.secenekler or '').split(',') if p.strip()]
        if oyun_modu == 'butce_savasi':
            parcalar = parcalar[:1]
        elif oyun_modu == 'kim_populer':
            parcalar = [p.split('=')[0].strip() for p in parcalar]
        for p in parcalar:
            if p and p not in adaylar and p.lower() != 'none':
                adaylar.append(p)
    return adaylar[:60]


# İngilizce testler için oyun rehberleri (/en sayfasındaki testler)
MOD_REHBERLERI_EN = {
    'kisilik_testi': {
        'ad': 'Personality Quiz',
        'adimlar': [
            'Pick the answer that feels most like you; there are no right or wrong answers.',
            'Each answer adds a point to one of the results.',
            'After the last question, the result with the most points is yours.',
            'Share it and your friends can take the same quiz to compare.',
        ],
        'ipucu': 'Do not overthink it; your first instinct usually describes you best.',
    },
    'listeyi_tamamla': {
        'ad': 'Name Them All',
        'adimlar': [
            'The timer starts when you press Start.',
            'Type an answer; if it is correct it drops into the list without pressing Enter.',
            'Accents are optional and common short names are accepted.',
            'When time runs out or you give up, the missed answers are shown.',
        ],
        'ipucu': 'Follow an order instead of guessing at random: go region by region on a map, or alphabetically.',
    },
    'kariyer_yolu': {
        'ad': 'Career Path',
        'adimlar': [
            'You see the clubs the daily footballer played for, in order.',
            'Type a name to guess; you have 6 tries.',
            'The second miss reveals the nationality, the fourth reveals the position.',
            'A new player arrives every day; share your result without spoiling the answer.',
        ],
        'ipucu': 'Look at the big clubs in the middle of the career first; they give a player away most often.',
    },
    'zaman_cizelgesi': {
        'ad': 'Timeline',
        'adimlar': [
            'The timeline starts with one card and its year.',
            'Each turn you draw a new event and place it in the right gap.',
            'A correct placement reveals the year. A wrong one costs a life and the card moves to its place.',
            'Keep going until you run out of lives or cards.',
        ],
        'ipucu': 'When unsure, pick the closest event you know and ask: before or after?',
    },
    'dortlu_gruplar': {
        'ad': 'Daily Groups',
        'adimlar': [
            'Pick four of the 16 words that share something in common.',
            'A correct group is revealed with its name.',
            'A wrong pick costs a mistake; you have 4 in total.',
            'A new puzzle arrives every day; share your result as coloured squares.',
        ],
        'ipucu': 'Some words seem to fit more than one group. Find the words that can only fit one group first.',
    },
    'gunun_ulkesi': {
        'ad': 'Daily Country',
        'adimlar': [
            'The game starts with one clue: the continent.',
            'Type a country to guess; you have 6 tries.',
            'Each wrong guess reveals a new clue: population, flag colours, what it is famous for, the capital’s first letter and the capital.',
            'A new country arrives every day; share your result without spoiling the answer.',
        ],
        'ipucu': 'Make your first guess a big country on that continent; the population clue then rules out a lot.',
    },
    'emojiden_bil': {
        'ad': 'Emoji Quiz',
        'adimlar': [
            'Each question shows a film or phrase told in emojis.',
            'Pick the right answer out of four.',
            'The faster you answer, the more points you score.',
            'At the end, share your score and challenge your friends.',
        ],
        'ipucu': 'Read the emojis like a sentence, not one by one; their order is often a clue.',
    },
}
