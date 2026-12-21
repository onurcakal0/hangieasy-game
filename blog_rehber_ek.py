"""İkinci rehber dalgası: blog_rehber.REHBERLER'e eklenir (aynı uygula() ile yazılır)."""

EK_REHBERLER = [
    dict(
        slug='haftalik-lig-he-coin-ve-seri-rehberi',
        baslik="Haftalık Lig, HE-Coin ve Seri: HangiEasy'de Puan Sistemi Nasıl İşler?",
        ozet="Deneyim puanı nasıl kazanılır, lig atlamak için haftada ne kadar oynamalısın, HE-Coin ne işe yarar ve serini nasıl korursun? Puan sisteminin tamamı.",
        resim_url='/static/img/blog/haftalik_lig.jpg',
        icerik="""<p>HangiEasy'de oyunları üye olmadan da oynayabilirsin. Üye olduğunda ise çözdüğün her test ve bulmaca üç ayrı sisteme katkı sağlar: haftalık ligde yarıştığın <strong>deneyim puanı (XP)</strong>, mağazada harcayabileceğin <strong>HE-Coin</strong> ve her gün oynadıkça büyüyen <strong>seri</strong>. Bu rehberde üçünün nasıl çalıştığını ve birbirine nasıl bağlandığını anlatıyoruz.</p>

<h2>Haftalık lig nedir?</h2>
<p><a href="/lig">Haftalık lig</a>, aynı seviyedeki oyuncularla bir hafta boyunca XP topladığın bir sıralamadır. Beş lig vardır: Bronz, Gümüş, Altın, Safir ve Elmas. Herkes Bronz ligde başlar. Hafta Pazartesi gece yarısı (Türkiye saatiyle) kapanır; o anda ligin üst sıralarındaki oyuncular bir üst lige çıkar, alt sıralardakiler bir alt lige düşer. Bütün hafta hiç oynamayan oyuncular da bir lig düşer.</p>

<h2>XP nasıl kazanılır?</h2>
<ul>
<li><strong>Test bitirmek:</strong> Her bitirdiğin test 10 XP, ayrıca her doğru cevap için 1 XP kazandırır.</li>
<li><strong>Günlük bulmacalar:</strong> Günün Futbolcusu, Dörtlü Gruplar ve Günün Ülkesi gibi günlük bulmacalar, sonucuna göre 20 ile 30 XP arasında kazandırır.</li>
<li><strong>Kim HE-Coin'er Olmak İster?:</strong> Yarışma 5 XP, ayrıca doğru bildiğin her soru için 2 XP verir.</li>
</ul>
<p>İki sınır vardır: aynı testi aynı gün tekrar çözmek ek XP getirmez ve bir günde en fazla 250 XP toplanabilir. Bu sınırlar, ligi aynı testi defalarca tekrar eden kişilerin değil, düzenli ve çeşitli oynayanların kazanmasını sağlar.</p>

<h2>Lig atlamak için strateji</h2>
<p>Günlük 250 XP sınırı olduğu için ligde öne geçmenin yolu tek bir günde çok oynamak değil, haftanın her günü oynamaktır. Her gün üç günlük bulmacayı çözmek tek başına 60 ile 90 XP arası kazandırır. Buna birkaç test ve bir Milyoner yarışması eklendiğinde günlük sınıra yaklaşmak kolaydır. Hafta sonuna doğru sıralamaya bakıp üst lige çıkma çizgisine ne kadar uzak olduğunu kontrol etmek, son günlerde ne kadar oynaman gerektiğini gösterir.</p>

<h2>Lig ödülleri</h2>
<p>Her ligin ilk üç oyuncusu hafta sonunda HE-Coin kazanır. Bronz ligde ödüller birinci, ikinci ve üçüncü için 300, 200 ve 100 HE-Coin'dir; her üst ligde bu ödüller lig sırasıyla katlanır, yani Elmas ligde ilk üçe giren beş kat ödül alır.</p>

<h2>HE-Coin ne işe yarar?</h2>
<p>HE-Coin, sitede kazandığın bir puan birimidir; gerçek paraya çevrilemez ve satın alınamaz. Test çözerek, lig ödülleriyle ve günün ilk Milyoner yarışmasında kazandığın puanın yüzde biri kadar HE-Coin elde edersin. Kazandığın HE-Coin'leri <a href="/magaza">mağazada</a> profil çerçevesi ve ünvan gibi kozmetik öğeler ile seri dondurucu için harcayabilirsin. Satın aldığın çerçeve ve ünvanlar profilinde, sıralamalarda ve yorumlarda görünür.</p>

<h2>Seri nasıl çalışır?</h2>
<p>Her gün en az bir test ya da bulmaca bitirdiğinde serin bir gün uzar. Bir günü atlarsan seri sıfırlanır. Uzun seriler profilinde rozet olarak görünür ve rozetlerin bir kısmı yalnızca belirli seri uzunluklarına ulaşınca açılır.</p>
<h3>Seri dondurucu</h3>
<p>Seri dondurucu, oynamayı unuttuğun bir günde serini korur. Mağazada 400 HE-Coin'e satın alınır ve aynı anda en fazla 2 tane taşıyabilirsin. Dondurucuyu ayrıca etkinleştirmen gerekmez: bir günü kaçırdığında kendiliğinden kullanılır. Tatile çıkmadan ya da yoğun bir haftaya girmeden önce iki dondurucu almak, aylardır süren bir seriyi tek bir unutkanlıkla kaybetmeni önler.</p>

<h2>Üç sistem birlikte nasıl çalışır?</h2>
<p>Her gün oynamak serini büyütür; aynı oyunlar sana XP kazandırıp ligde yükseltir; ligdeki başarın ve çözdüğün testler HE-Coin getirir; HE-Coin ile de serini koruyan dondurucuyu alırsın. Bu döngü, günde birkaç dakika oynayan birinin de uzun vadede ilerleyebilmesi için tasarlanmıştır.</p>

<h2>Sık sorulan sorular</h2>
<h3>Üye olmadan oynarsam puanım kaybolur mu?</h3>
<p>Üye olmadan oynadığın oyunlar sonuç ekranında puanını gösterir ama XP, HE-Coin ve seri yalnızca üyeler için kaydedilir.</p>
<h3>Hangi lige düşeceğimi nasıl bilirim?</h3>
<p><a href="/lig">Lig sayfasında</a> hafta boyunca anlık sıranı, haftanın bitimine kalan süreyi ve lig kurallarını görebilirsin.</p>""",
    ),

    dict(
        slug='piksel-avcisi-ve-ses-parcasi-puan-taktikleri',
        baslik="Piksel Avcısı ve Ses Parçası: Hız ve Puan Arasındaki Denge",
        ozet="Bulanık görselden ya da 1 saniyelik ses parçasından tahmin yapan oyunlarda puan nasıl hesaplanır, ne zaman cevap vermelisin?",
        resim_url='/static/img/blog/piksel_ses.jpg',
        icerik="""<p>Bazı oyunlar yalnızca doğru cevabı değil, doğru cevaba ne kadar hızlı ulaştığını da ölçer. HangiEasy'deki Piksel Avcısı ve Ses Parçası bu türün iki örneğidir: birinde görsel yavaş yavaş netleşir, diğerinde şarkı her seferinde biraz daha uzun çalar. İkisinde de erken cevap veren daha çok puan alır ama erken cevap yanılma riskini artırır. Bu rehberde puanların nasıl hesaplandığını ve riskle ödülü nasıl dengeleyeceğini anlatıyoruz.</p>

<h2>Piksel Avcısı nasıl çalışır?</h2>
<p><a href="/oyun/6">Piksel Avcısı</a> testlerinde ekrana çok bulanık bir görsel gelir. Süre ilerledikçe bulanıklık azalır ve görsel netleşir. Altındaki seçeneklerden doğru olanı seçtiğinde, o anda kalan süre oranına göre puan kazanırsın: kalan süre yüzdesinin on katı kadar puan alırsın. Yani sürenin yarısı dolmadan doğru cevap verirsen yaklaşık 500 puan, son anda verirsen birkaç puan kazanırsın. Yanlış cevap ya da sürenin bitmesi o sorudan puan getirmez.</p>

<h3>Bulanık görseli okumak</h3>
<ul>
<li><strong>Renklere bak:</strong> Bulanıklıkta ayrıntılar kaybolur ama baskın renkler kalır. Bir futbol armasında kulüp renkleri, bir film afişinde hâkim ton ilk saniyelerde fark edilir.</li>
<li><strong>Şekli düşün:</strong> Yuvarlak bir arma, dikey bir afiş ya da yüz portresi gibi genel kompozisyon, seçenekleri daraltmaya yeter.</li>
<li><strong>Seçeneklerden geriye çalış:</strong> Görsele bakmadan önce dört seçeneği oku. Her seçeneğin görselinin hangi renkleri içereceğini düşünüp bulanık görüntüyle karşılaştır.</li>
</ul>

<h2>Ses Parçası nasıl çalışır?</h2>
<p><a href="/oyun/32">Sesli Quiz</a> testlerinin zor modu olan Ses Parçası'nda her şarkı önce yalnızca 1 saniye çalar. Bilemezsen dinleme süresini sırasıyla 2, 4, 8 ve 16 saniyeye uzatabilirsin. 1 saniyede bilirsen 100, 2 saniyede 80, 4 saniyede 60, 8 saniyede 40, 16 saniyede 20 puan alırsın.</p>

<h3>1 saniyede ne duyulur?</h3>
<p>İlk saniye çoğu zaman şarkının girişidir: bir enstrüman, bir davul kalıbı ya da sanatçının sesinin ilk hecesi. Bir sanatçıyı ses renginden tanıyorsan seçenekler arasında o sanatçının şarkılarını öne al. Sadece enstrüman duyuyorsan tempoya ve türe odaklan; hızlı bir rap ritmi ile yavaş bir balad giriş saniyesinde bile ayırt edilir.</p>

<h2>Risk ve ödül: ne zaman cevap vermeli?</h2>
<p>İki oyunda da aynı soruyu sorman gerekir: şu an cevap verirsem doğru bilme ihtimalim nedir? Ses Parçası'nda 1 saniyede tahmin yapıp yanılırsan sıfır puan alırsın; 2 saniyeyi bekleyip doğru bilirsen 80 puan alırsın. Eğer 1 saniyede yalnızca yarı yarıya eminsen, beklenen puanın 50'dir. Bu durumda bir aşama daha dinleyip neredeyse kesin olarak 80 puan almak daha kârlıdır. Kural basittir: emin olma ihtimalin bir sonraki aşamanın puanının mevcut aşamanın puanına oranından düşükse bekle. Ses Parçası'nda bu oran ilk aşamalarda %80 civarındadır; yani 1 saniyede %80'den az eminsen bir aşama daha dinle.</p>
<p>Piksel Avcısı'nda puan sürekli azaldığı için hesap biraz farklıdır ama mantık aynıdır. Görsel netleştikçe her saniye birkaç puan kaybedersin; yanlış cevap ise o sorunun tamamını kaybettirir. Seçenekler arasında ikiye indiğinde ve renkler bunlardan birini açıkça işaret ettiğinde cevap ver; dört seçenek hâlâ olasıysa biraz daha bekle.</p>

<h2>Daha iyi olmak için</h2>
<ul>
<li>Aynı kategorideki testleri art arda oyna; kulüp armalarının ya da bir sanatçının şarkılarının ayırt edici özellikleri zamanla zihnine yerleşir.</li>
<li>Kulaklıkla oyna. Ses Parçası'nda ilk saniyedeki ince ayrıntılar telefon hoparlöründe kaybolabilir.</li>
<li>Sonuç ekranında hangi sorularda geç kaldığına bak; genellikle aynı türdeki görseller ya da şarkılar seni yavaşlatıyordur.</li>
</ul>""",
    ),

    dict(
        slug='kor-siralama-stratejisi-bilinmeyeni-yerlestirmek',
        baslik="Kör Sıralama Stratejisi: Sıradaki Öğeyi Bilmeden Doğru Yere Koymak",
        ozet="Kör Sıralama'da ilk öğeyi nereye koymalısın? Belirsizlik altında sıralama yapmanın basit kuralları ve sık yapılan hatalar.",
        resim_url='/static/img/blog/kor_siralama.jpg',
        icerik="""<p>Kör Sıralama, öğeleri tek tek gördüğün ve her birini hemen bir sıraya yerleştirdiğin bir oyundur. İşin zorluğu, bir öğeyi yerleştirirken sıradaki öğelerin ne olduğunu bilmemendir. En sevdiğin takımı 1. sıraya koyduktan sonra ondan daha iyisi gelirse, artık yerini değiştiremezsin. Bu rehberde belirsizlik altında nasıl karar vereceğini ve sık yapılan hataları anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p><a href="/oyun/7">Kör Sıralama</a> testlerinde ekrana bir öğe gelir ve onu boş sıralardan birine yerleştirirsin. Yerleştirdiğin öğe o sırada kalır; sonra bir sonraki öğe gelir. Bütün sıralar dolduğunda sıralaman tamamlanır ve sonucunu paylaşabilirsin. Doğru ya da yanlış bir cevap yoktur; ama kendi gerçek sıralamana ne kadar yaklaşabildiğin, oyunun asıl meydan okumasıdır.</p>

<h2>Temel fikir: öğeyi yüzdelik dilimine koy</h2>
<p>Kör Sıralama'da en sık yapılan hata, iyi bir öğeyi hemen 1. sıraya koymaktır. Daha iyi bir yaklaşım, her öğeyi "bu, tüm olası öğeler arasında yüzde kaçlık dilimde?" sorusuyla değerlendirmektir. Örneğin Süper Lig takımlarını sıralıyorsan ve ilk gelen takım ligin orta sıralarında bir takımsa, onu 10 sıralık listenin ortasına, yani 5. ya da 6. sıraya koymak mantıklıdır. Ligin en güçlü takımlarından biri gelirse 1. ya da 2. sıraya, en zayıflarından biri gelirse son sıralara koyarsın.</p>
<p>Bu yöntemin işe yaramasının nedeni, sıradaki öğelerin kalan boş sıralara dağılabilmesine izin vermesidir. Uçlara koyduğun her öğe, sonraki öğeler için seçeneklerini daraltır.</p>

<h2>Uçları korumak</h2>
<p>1. ve son sıra, listenin en değerli yerleridir çünkü yalnızca gerçekten en iyi ve en kötü öğeler oraya aittir. Oyunun başında bu iki sırayı boş bırakmak, sonradan gelecek uç örnekler için yer tutmak anlamına gelir. Ancak bir öğenin listedeki en iyi öğe olduğundan neredeyse eminsen (örneğin bir listede açık ara en sevdiğin film gelirse), onu doğrudan 1. sıraya koymaktan çekinme.</p>

<h2>Oyunun sonuna doğru</h2>
<p>Boş sıra sayısı azaldıkça karar vermek kolaylaşır çünkü geriye kalan öğe sayısı da azalır. Son üç dört öğede, kalan boş sıraların yerini ve kalan öğelerin ne olabileceğini birlikte düşün. Örneğin 2. ve 9. sıra boşsa ve gelen öğe ortalama biriyse, onu hangisine koyacağın sonraki öğenin uç bir örnek olma ihtimaline bağlıdır. Genellikle ortalama bir öğeyi ortaya en yakın boş sıraya koymak, en az hata yapmanı sağlar.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li><strong>İlk öğeyi uca koymak:</strong> Oyunun başında bir öğeyi 1. ya da son sıraya koymak, ondan daha uç bir öğe geldiğinde yer bırakmaz.</li>
<li><strong>Sıraları eşit doldurmayı unutmak:</strong> Bütün iyi öğeleri üst sıralara yığmak, oyunun sonunda kötü bir öğeyi üst sıraya koymak zorunda bırakabilir.</li>
<li><strong>Duygusal karar vermek:</strong> Sevdiğin bir takımı, oyuncuyu ya da filmi gördüğünde hemen 1. sıraya koymak doğal bir tepkidir ama listenin geri kalanını düşünmeden verilen bu karar sıralamayı bozabilir.</li>
</ul>

<h2>Sıralamanı başkalarıyla karşılaştır</h2>
<p>Oyun sonunda sıralamanı WhatsApp ya da X üzerinden paylaşabilirsin. Aynı listeyi arkadaşlarına gönderip onların nasıl sıraladığını görmek, Kör Sıralama'yı sohbete dönüştürmenin en kolay yoludur. Aynı öğeler farklı sırayla geldiğinde sıralamanın ne kadar değiştiğini görmek için testi birkaç kez oynamak da ilginç bir deneydir.</p>
<p>Kendi listeni oluşturmak istersen <a href="/test-olustur">test oluşturma</a> sayfasında Kör Sıralama modunu seçip istediğin konuda bir liste hazırlayabilirsin.</p>""",
    ),

    dict(
        slug='zaman-cizelgesi-oyunu-tarihleri-dogru-siralama',
        baslik="Zaman Çizelgesi Oyunu: Olayları Tarih Bilmeden Doğru Sıraya Koymak",
        ozet="Tam yılı bilmesen de olayları doğru sıraya koyabilirsin. Çapa tarihler, dönem ipuçları ve mantık yürütmeyle Zaman Çizelgesi'nde daha çok kart yerleştir.",
        resim_url='/static/img/blog/zaman_cizelgesi.jpg',
        icerik="""<p>Zaman Çizelgesi oyununda sana bir olay gösterilir ve onu çizelgedeki doğru yere yerleştirmen istenir. Yılı tam olarak bilmek gerekmez; olayın, çizelgedeki diğer olaylardan önce mi sonra mı gerçekleştiğini bilmek yeterlidir. Bu rehberde tarih bilgin sınırlı olsa bile daha çok kartı doğru yerleştirmeni sağlayacak yöntemleri anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p>Çizelgede başlangıçta bir olay ve yılı yer alır. Her turda yeni bir olay kartı gelir ve onu mevcut olayların arasında doğru boşluğa koyarsın. Doğru yerleştirdiğin kart yılıyla birlikte çizelgeye eklenir ve sonraki kartlar için yeni bir referans olur. Yanlış yerleştirirsen bir canın gider; 3 canın vardır. Canların bitince ya da bütün kartları yerleştirince oyun biter. HangiEasy'de <a href="/oyun/61">teknoloji tarihi</a>, <a href="/oyun/62">Türkiye tarihi</a> ve Dünya Kupası tarihi gibi farklı konularda zaman çizelgeleri bulunur.</p>

<h2>Çapa tarihleri kullan</h2>
<p>Her konuda kesin olarak bildiğin birkaç tarih vardır. Bunlara çapa diyebiliriz. Teknoloji tarihi için Google'ın 1998'de, Facebook'un 2004'te, YouTube'un 2005'te, ilk iPhone'un 2007'de tanıtıldığını ve ChatGPT'nin 2022'de yayımlandığını bilmek, çoğu kartı yerleştirmek için yeterli bir iskelet sağlar. Türkiye tarihi için Malazgirt Savaşı (1071), İstanbul'un fethi (1453), Cumhuriyet'in ilanı (1923) ve Harf Devrimi (1928) güçlü çapalardır. Yeni bir kart geldiğinde onu önce en yakın çapaya göre konumlandır.</p>

<h2>Neden-sonuç ilişkisi kur</h2>
<p>Bazı olaylar diğerleri olmadan gerçekleşemez. Akıllı telefon uygulamalarıyla ilgili bir olay, akıllı telefonların yaygınlaşmasından sonra gelmelidir. Bir anlaşmanın imzalanması, o anlaşmayla sonuçlanan savaştan sonra olur. Tam yılı bilmediğin bir olayı, hangi olayların ön koşulu olduğunu düşünerek yerleştirebilirsin.</p>

<h2>Dönem ipuçlarını oku</h2>
<ul>
<li><strong>Teknoloji:</strong> Bir ürünün ya da hizmetin hangi cihazda kullanıldığını düşün. Masaüstü bilgisayar dönemine mi, akıllı telefon dönemine mi ait?</li>
<li><strong>Siyasi tarih:</strong> Olayda geçen devlet adı ya da unvan (padişah, sadrazam, cumhurbaşkanı) hangi döneme ait olduğunu gösterir.</li>
<li><strong>Spor:</strong> Turnuva formatları ve katılan takım sayıları zamanla değişmiştir; bir olayın hangi dönemin formatına uyduğu, sıralamada ipucu verir.</li>
</ul>

<h2>Örnek bir tur</h2>
<p>Teknoloji tarihi çizelgesinde ilk iPhone'un tanıtılması (2007) ve ChatGPT'nin yayımlanması (2022) yer alsın. Sana "WhatsApp kuruldu" kartı geldi. Tam yılını bilmesen de WhatsApp'ın akıllı telefonlarla birlikte yaygınlaştığını düşünürsün; bu yüzden onu iPhone'dan sonra, ChatGPT'den önceye koyarsın. Doğru: WhatsApp 2009'da kuruldu. Sonraki kart "Instagram yayımlandı" olsun. Artık 2007, 2009 ve 2022 arasında iki boşluk var. Instagram da akıllı telefon kameralarıyla büyüyen bir uygulama olduğu için erken akıllı telefon dönemine aittir; WhatsApp'tan hemen sonraya koymak mantıklıdır. Instagram 2010'da yayımlandı. Görüldüğü gibi, tek bir kesin yıl bilmeden yalnızca dönem ve neden-sonuç ilişkisiyle iki kart doğru yerleşti.</p>

<h2>Boşluklar daraldıkça dikkat</h2>
<p>Oyunun başında çizelgede az olay olduğu için boşluklar geniştir ve kartları yerleştirmek kolaydır. Kart sayısı arttıkça boşluklar daralır ve birbirine yakın yıllardaki olayları ayırt etmen gerekir. Bu noktada iki yakın olay arasında kaldığında, hangisinin diğerinin ön koşulu olabileceğini düşün. Emin olamıyorsan, olayın daha uzun süreli bir sürecin başı mı yoksa sonu mu olduğunu değerlendir.</p>

<h2>Canlarını akıllıca kullan</h2>
<p>3 can, oyunun başında rahatlık hissi verir ama boşluklar daraldıkça her hata daha pahalı hale gelir. İlk kartlarda acele etme; erken bir hata, çizelgenin en kolay bölümünde boşa harcanmış bir candır. Oyun bittiğinde doğru sıralama gösterilir; yanlış yerleştirdiğin olayların gerçek yıllarını not etmek, bir sonraki oyunda yeni çapalar kazanmanı sağlar.</p>

<h2>Neden faydalı?</h2>
<p>Tarihleri ezberlemek yerine olayların sırasını ve aralarındaki ilişkileri düşünmek, tarihi daha kalıcı öğrenmenin yoludur. Zaman Çizelgesi oyunu bunu eğlenceli bir hale getirir: her doğru yerleştirdiğin kart, zihnindeki zaman çizgisine yeni bir nokta ekler.</p>""",
    ),

    dict(
        slug='dunya-baskentleri-ezberleme-karistirilan-baskentler',
        baslik="Dünya Başkentleri: En Çok Karıştırılan Başkentler ve Ezberleme Yolları",
        ozet="Avustralya'nın başkenti neden Sidney değil? En büyük şehri başkent olmayan ülkeler, birden fazla başkenti olanlar ve başkentleri kalıcı ezberlemenin yöntemleri.",
        resim_url='/static/img/blog/baskentler.jpg',
        icerik="""<p>Başkent soruları bilgi yarışmalarının vazgeçilmezidir ve en çok yanlış cevap verilen soru türlerinden biridir. Bunun en büyük nedeni, pek çok ülkenin en büyük ve en tanınmış şehrinin başkent olmamasıdır. Bu rehberde en sık karıştırılan başkentleri, birden fazla başkenti olan ülkeleri ve başkentleri kalıcı olarak ezberlemenin yollarını anlatıyoruz.</p>

<h2>En büyük şehri başkent olmayan ülkeler</h2>
<p>Bilgi yarışmalarında en çok düşülen tuzak budur. Aşağıdaki ülkelerde en bilinen şehir başkent değildir:</p>
<ul>
<li><strong>Türkiye:</strong> Başkent Ankara'dır, İstanbul değil.</li>
<li><strong>Avustralya:</strong> Başkent Kanberra'dır. Sidney ve Melbourne arasındaki rekabet nedeniyle başkent olarak ikisinin arasında yeni bir şehir kurulmuştur.</li>
<li><strong>Kanada:</strong> Başkent Ottawa'dır, Toronto ya da Montreal değil.</li>
<li><strong>ABD:</strong> Başkent Washington'dır, New York değil.</li>
<li><strong>Brezilya:</strong> Başkent, 1960'ta başkent yapılmak üzere planlanan Brasília'dır; Rio de Janeiro ya da São Paulo değil.</li>
<li><strong>Nijerya:</strong> Başkent Abuja'dır, en kalabalık şehir Lagos değil.</li>
<li><strong>Pakistan:</strong> Başkent İslamabad'dır, Karaçi değil.</li>
<li><strong>Kazakistan:</strong> Başkent Astana'dır, Almatı değil.</li>
<li><strong>Fas:</strong> Başkent Rabat'tır, Kazablanka değil.</li>
<li><strong>Yeni Zelanda:</strong> Başkent Wellington'dır, Auckland değil.</li>
<li><strong>Tanzanya:</strong> Resmî başkent Dodoma'dır; en büyük şehir Darüsselam'dır.</li>
<li><strong>İsviçre:</strong> Hükümetin bulunduğu şehir Bern'dir, Zürih ya da Cenevre değil.</li>
</ul>

<h2>Adı birbirine benzeyen ülkeler</h2>
<p>Bazı hatalar başkentten değil, ülke adlarının benzerliğinden kaynaklanır:</p>
<ul>
<li><strong>Slovakya ve Slovenya:</strong> Slovakya'nın başkenti Bratislava, Slovenya'nınki Ljubljana'dır.</li>
<li><strong>Avusturya ve Avustralya:</strong> Avusturya'nın başkenti Viyana, Avustralya'nınki Kanberra'dır.</li>
<li><strong>Nijer ve Nijerya:</strong> Nijer'in başkenti Niamey, Nijerya'nınki Abuja'dır.</li>
<li><strong>İki Kongo:</strong> Kongo Cumhuriyeti'nin başkenti Brazzaville, Kongo Demokratik Cumhuriyeti'nin başkenti Kinşasa'dır. İki başkent, Kongo Nehri'nin karşılıklı kıyılarında yer alır.</li>
<li><strong>Gine, Gine-Bissau ve Ekvator Ginesi:</strong> Başkentleri sırasıyla Konakri, Bissau ve Malabo'dur.</li>
</ul>
<p>Bu çiftleri birlikte çalışmak, birini hatırladığında diğerini de doğru hatırlamanı sağlar.</p>

<h2>Birden fazla başkenti olan ülkeler</h2>
<p>Bazı ülkelerde başkentlik görevleri birden fazla şehre dağıtılmıştır:</p>
<ul>
<li><strong>Güney Afrika:</strong> Üç başkenti vardır: yürütmenin bulunduğu Pretoria, yasamanın bulunduğu Cape Town ve yargının bulunduğu Bloemfontein.</li>
<li><strong>Bolivya:</strong> Anayasal başkent Sucre, hükümetin bulunduğu şehir La Paz'dır.</li>
<li><strong>Hollanda:</strong> Anayasal başkent Amsterdam'dır ama hükümet ve parlamento Lahey'dedir.</li>
<li><strong>Malezya:</strong> Başkent Kuala Lumpur'dur; hükümet işlerinin büyük kısmı Putrajaya'ya taşınmıştır.</li>
</ul>
<p>Bilgi yarışmalarında bu ülkeler sorulduğunda, sorunun "başkent" mi yoksa "hükümetin bulunduğu şehir" mi dediğine dikkat et.</p>

<h2>Ezberlemenin yolları</h2>
<h3>Kıta kıta çalış</h3>
<p>Bütün başkentleri bir anda ezberlemeye çalışmak yerine her gün bir kıtaya odaklan. Avrupa başkentleri genellikle tanıdıktır; Afrika ve Orta Asya'daki başkentler daha çok tekrar gerektirir.</p>
<h3>İstisnaları ayrı listele</h3>
<p>Yukarıdaki "en büyük şehri başkent olmayan" ülkeler listesini ayrı bir kart olarak tut. Bu kısa liste, bilgi yarışmalarındaki başkent hatalarının büyük bölümünü önler.</p>
<h3>Hikâye kur</h3>
<p>Bir başkentin neden o şehir olduğunu öğrenmek ezberi kalıcı yapar. Kanberra'nın iki büyük şehrin rekabetinden doğması ya da Brasília'nın ülkenin iç bölgelerini kalkındırmak için planlanması gibi hikâyeler, ismi hatırlamanı kolaylaştırır.</p>
<h3>Aralıklı tekrar</h3>
<p>Yanlış bildiğin başkentleri birkaç gün arayla tekrar et. Bildiğin başkentleri sürekli tekrar etmek yerine zayıf olduğun ülkelere odaklanmak, aynı sürede çok daha fazla ilerleme sağlar.</p>

<h2>Oyunlarla pekiştir</h2>
<p>HangiEasy'deki <a href="/oyun/79">Günün Ülkesi</a> bulmacasında son iki ipucu başkentin baş harfi ve başkentin kendisidir; başkent bilgisi bu bulmacada çoğu zaman cevaba giden son adımdır. Coğrafya bilgini genişletmek istersen <a href="/blog/en-zor-bayrak-testi-dunya-bayraklarini-ezberleme">bayrak ezberleme rehberimize</a> ve <a href="/guess-world">ülke tahmin oyununa</a> da göz atabilirsin.</p>""",
    ),

    dict(
        slug='iyi-bir-quiz-nasil-hazirlanir-soru-yazma-rehberi',
        baslik="İyi Bir Quiz Nasıl Hazırlanır? Soru Yazmanın 8 Kuralı",
        ozet="Oyuncuların sonuna kadar çözdüğü ve paylaştığı bir test hazırlamak için soru seçimi, şık yazımı, zorluk dengesi ve konu seçimi üzerine pratik rehber.",
        resim_url='/static/img/blog/quiz_yazma.jpg',
        icerik="""<p>Bir testi iyi yapan şey yalnızca soruların doğru olması değildir. İyi bir test, oyuncuyu ilk sorudan yakalar, sonuna kadar oynatır ve bitirdiğinde sonucunu paylaşma isteği uyandırır. Bu rehberde HangiEasy'de kendi testini hazırlarken işine yarayacak soru yazma kurallarını anlatıyoruz. Kurallar okul sınavından televizyon yarışmasına kadar her türlü quiz için geçerlidir.</p>

<h2>1. Konuyu dar tut</h2>
<p>"Genel kültür" geniş bir konudur ve oyuncuya neyle karşılaşacağına dair fikir vermez. "90'lar Türk pop şarkıları" ya da "Süper Lig'de forma giymiş Brezilyalı futbolcular" gibi dar bir konu, hem doğru kitleyi çeker hem de oyuncuya testi bitirebileceği hissini verir. Dar konular paylaşılmaya da daha yatkındır: bir arkadaş grubunun ortak ilgi alanına hitap eder.</p>

<h2>2. Kolaydan zora sırala</h2>
<p>İlk sorular oyuncuyu ısıtmalıdır. Daha ilk soruda bilinmeyen bir ayrıntı soran testler, oyuncuların erken ayrılmasına yol açar. İlk üç soruyu konuya ilgi duyan herkesin bilebileceği düzeyde tut; zorluğu yavaşça artır ve en zor soruları sona bırak.</p>

<h2>3. Tek doğru cevap olsun</h2>
<p>Bir sorunun birden fazla savunulabilir cevabı varsa oyuncular haklı olarak itiraz eder. "En iyi" ya da "en önemli" gibi öznel ifadeler yerine ölçülebilir ifadeler kullan: "en çok gol atan", "ilk kez yayımlanan", "en kalabalık". Cevabın tarihe göre değişebileceği sorularda ("en pahalı transfer" gibi) bir tarih belirt.</p>

<h2>4. Çeldiricileri inandırıcı yap</h2>
<p>Çoktan seçmeli bir soruda yanlış şıklar, yani çeldiriciler, sorunun kalitesini belirler. Açıkça saçma şıklar soruyu kolaylaştırır ve oyuncuyu sıkar. İyi bir çeldirici, doğru cevapla aynı kategoridedir ve konuyu yarım bilen birini yanıltabilir. Örneğin bir başkent sorusunda şıkların hepsi o ülkenin büyük şehirleri olmalıdır.</p>

<h2>5. Şık uzunluklarını dengele</h2>
<p>Doğru cevabın diğer şıklardan belirgin şekilde uzun ya da ayrıntılı olması, cevabı ele veren yaygın bir hatadır. Şıkları benzer uzunlukta ve aynı dil yapısında yaz. "Hepsi" ve "hiçbiri" gibi şıkları ise yalnızca gerçekten gerekliyse kullan.</p>

<h2>6. Soru metnini kısa ve açık yaz</h2>
<p>Soru tek bir şeyi sormalı ve olabildiğince kısa olmalıdır. Olumsuz ifadeler ("hangisi değildir") oyuncunun dikkatini dağıtır; kullanman gerekiyorsa olumsuz kelimeyi vurgula. Telefon ekranında okunduğunu unutma: iki satırı geçen sorular mobilde yorucudur.</p>

<h2>7. Bilgiyi doğrula</h2>
<p>Her cevabı en az bir güvenilir kaynaktan kontrol et. Yanlış bir cevap, testin geri kalanı ne kadar iyi olursa olsun oyuncunun güvenini kaybettirir. Özellikle sayılar, tarihler ve rekorlar sık değişir; testi hazırladığın tarihteki bilgiyi kullandığından emin ol.</p>

<h2>8. Uzunluğu doğru ayarla</h2>
<p>Çoğu oyuncu bir testi birkaç dakikada bitirmek ister. 10 ile 20 soru arası, hem anlamlı bir meydan okuma hem de bitirilebilir bir süre sunar. Çok kısa testler tatmin etmez; çok uzun testler ise yarıda bırakılır.</p>

<h2>Doğru formatı seç</h2>
<p>Her konu çoktan seçmeli soruya uygun değildir. HangiEasy'de <a href="/test-olustur">test oluştururken</a> konuna en uygun formatı seçebilirsin:</p>
<ul>
<li><strong>Klasik test:</strong> Bilgi ölçen, tek doğru cevaplı sorular için.</li>
<li><strong>O mu Bu mu ve Turnuva:</strong> Doğru cevabı olmayan, zevk ve tercih üzerine kapışmalar için.</li>
<li><strong>Kör Sıralama:</strong> Bir listeyi kendi sıralamana göre dizmek için.</li>
<li><strong>Piksel Avcısı ve Sesli Quiz:</strong> Görsel ya da işitsel tanıma üzerine testler için.</li>
<li><strong>Listeyi Tamamla ve Zaman Çizelgesi:</strong> Bir listeyi saymak ya da olayları sıralamak için.</li>
<li><strong>Kişilik testi:</strong> "Hangi ... sin?" tarzı, sonucu kişiliğe göre değişen testler için.</li>
</ul>
<p>Test oluşturmak için e-posta adresini doğrulamış bir üye olman gerekir. Testini yayımladıktan sonra arkadaşlarınla paylaşabilir ve oyuncuların nasıl sonuç aldığını takip edebilirsin.</p>""",
    ),

    dict(
        slug='genel-kulturu-gelistirmenin-yollari',
        baslik="Genel Kültürü Geliştirmenin 9 Pratik Yolu",
        ozet="Bilgi yarışmalarında daha çok soru bilmek için ezberden fazlası gerekir. Günlük alışkanlıklar, aktif hatırlama ve merakla genel kültürünü kalıcı olarak geliştirmenin yolları.",
        resim_url='/static/img/blog/genel_kultur.jpg',
        icerik="""<p>Genel kültür, bir anda öğrenilen bir şey değil; yıllar içinde biriken merakın sonucudur. Ama bu birikimi hızlandırmak mümkündür. Bilgi yarışmalarında daha çok soru bilen kişiler genellikle daha çok kitap okuyanlar değil, öğrendiklerini düzenli olarak hatırlayan ve farklı alanları birbirine bağlayanlardır. Bu rehberde genel kültürünü kalıcı olarak geliştirmenin pratik yollarını anlatıyoruz.</p>

<h2>1. Her gün az ama düzenli</h2>
<p>Haftada bir kez iki saat çalışmak yerine her gün on beş dakika ayırmak çok daha etkilidir. Beyin, aralıklarla tekrar edilen bilgiyi daha kalıcı biçimde saklar. Günlük bir bulmaca çözmek ya da kısa bir test oynamak bu alışkanlığı kurmanın en kolay yoludur.</p>

<h2>2. Aktif hatırlama</h2>
<p>Bir metni tekrar tekrar okumak, onu bildiğin hissini verir ama gerçek öğrenme bilgiyi hatırlamaya çalıştığında olur. Okuduğun bir konuyu kapatıp ana noktalarını kendi kendine anlatmak ya da konuyla ilgili bir test çözmek, okumaya göre çok daha kalıcı öğrenme sağlar. Bilgi yarışmaları bu yüzden yalnızca bilgiyi ölçmez, aynı zamanda öğretir.</p>

<h2>3. Yanlışlarından öğren</h2>
<p>Bir testte yanlış cevap verdiğin soruların doğrusunu okumak, en verimli öğrenme anıdır. Yanıldığın an merak en yüksek seviyededir ve doğru cevap bu yüzden akılda daha iyi kalır. Yanlış yaptığın soruları küçük bir defterde ya da telefon notunda toplamak ve haftada bir göz atmak, zayıf alanlarını görmeni sağlar.</p>

<h2>4. Bilgileri birbirine bağla</h2>
<p>Tek başına duran bilgiler kolay unutulur; birbirine bağlı bilgiler ise ağ gibi birbirini taşır. Bir ülkenin başkentini öğrendiğinde bayrağına, ünlü bir kişisine ve tarihindeki önemli bir olaya da göz at. Bir sonraki karşılaşmanda bu bilgilerden biri diğerlerini hatırlatır.</p>

<h2>5. Haritayla çalış</h2>
<p>Coğrafya, tarih ve güncel olaylar haritada birleşir. Bir haberde adı geçen bir şehri haritada bulmak, o bilgiyi mekâna bağlar ve kalıcı yapar. Coğrafya bilgisini oyunla geliştirmek için <a href="/guess-world">ülke tahmin oyunu</a> ve <a href="/oyun/57">81 ili sayma</a> testi iyi başlangıç noktalarıdır.</p>

<h2>6. Farklı alanlara açık ol</h2>
<p>Çoğumuz ilgi duyduğumuz birkaç alanda çok bilgili, diğerlerinde zayıfızdır. Bilgi yarışmalarında puan kaybettiren de genellikle bu zayıf alanlardır. Bilmediğin bir kategoride test çözmek başta zor gelir ama kısa sürede o alanın temel kavramlarını öğrenirsin.</p>

<h2>7. Merak ettiğin soruyu hemen araştır</h2>
<p>Bir dizide, maçta ya da sohbette aklına takılan bir soruyu o anda araştırmak, öğrenmenin en doğal yoludur. Merakla öğrenilen bilgi, zorunlulukla öğrenilenden çok daha uzun süre akılda kalır.</p>

<h2>8. Başkalarına anlat</h2>
<p>Yeni öğrendiğin bir bilgiyi bir arkadaşına anlatmak, onu pekiştirmenin en etkili yollarından biridir. Bir testi bitirdikten sonra arkadaşlarına meydan okumak da aynı etkiyi yaratır: sonuçlar üzerine konuşurken sorular ve cevaplar yeniden hatırlanır.</p>

<h2>9. Oyunu alışkanlığa çevir</h2>
<p>Her gün yenilenen bulmacalar, düzenli öğrenme alışkanlığı kurmak için idealdir. <a href="/oyun/60">Günün Futbolcusu</a>, <a href="/oyun/64">Dörtlü Gruplar</a> ve <a href="/oyun/79">Günün Ülkesi</a> birkaç dakikada çözülür ve her gün farklı bir alandan bilgi getirir. Daha uzun bir meydan okuma istediğinde <a href="/kim-he-coiner-olmak-ister">Kim HE-Coin'er Olmak İster?</a> yarışması, farklı kategorilerden 15 soruyla genel kültürünü test eder.</p>

<h2>Sonuç</h2>
<p>Genel kültürü geliştirmenin sırrı, öğrenmeyi bir göreve değil, günlük bir alışkanlığa dönüştürmektir. Her gün biraz merak, biraz tekrar ve öğrendiklerini başka bilgilerle bağlamak, birkaç ay içinde fark edilir bir ilerleme sağlar.</p>""",
    ),
]
