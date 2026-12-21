"""Uzun, özgün oyun rehberleri (AdSense "düşük değerli içerik" düzeltmesi).

Kısa blog yazıları (450 kelimenin altı) listeden, sitemap'ten ve dizinden çıkarıldı.
Bu dosyadaki rehberler sunucu açılışında eklenir; slug varsa başlık, özet ve içerik
buradaki sürümle güncellenir. Tekrar çalıştırmak güvenlidir.
"""

REHBERLER = [
    dict(
        slug='kim-milyoner-olmak-ister-tarzi-bilgi-yarismasi-taktikleri',
        baslik="Kim Milyoner Olmak İster Tarzı Bilgi Yarışmasında Kazanmanın 7 Taktiği",
        ozet="Jokerleri ne zaman kullanmalı, barajlarda nasıl düşünmeli, ne zaman çekilmeli? 15 soruluk bilgi yarışmasında daha ileri gitmenin pratik ve matematiksel yolları.",
        resim_url='/static/img/blog/milyoner.jpg',
        icerik="""<p>15 soruluk klasik bilgi yarışması formatında en çok elenilen yer, bilinmeyen sorular değildir. Asıl kayıplar aceleyle verilen cevaplardan, yanlış zamanda harcanan jokerlerden ve "bir soru daha" hırsından gelir. Bu rehberde HangiEasy'deki <a href="/kim-he-coiner-olmak-ister">Kim HE-Coin'er Olmak İster?</a> yarışmasının kurallarını temel alarak, hangi aşamada nasıl düşünmen gerektiğini adım adım anlatıyoruz. Taktiklerin çoğu televizyondaki benzer yarışmalar için de geçerlidir.</p>

<h2>Önce kuralları netleştirelim</h2>
<p>Yarışmada 15 soru vardır ve sorular gittikçe zorlaşır. Ödül merdiveni 100 puanla başlar; 5. soruda 1.000, 10. soruda 32.000 puana ulaşırsın ve 15. sorunun ödülü 1.000.000 puandır. 5. ve 10. sorular <strong>baraj</strong>dır: bir barajı geçtikten sonra yanlış cevap verirsen ödülün sıfırlanmaz, son geçtiğin baraja düşersin. İlk beş soruda 30 saniye, 6 ile 10. sorular arasında 60 saniye düşünme süren vardır; 11. sorudan sonra süre sınırı kalkar. Üç jokerin vardır: <strong>yarı yarıya</strong> iki yanlış şıkkı siler, <strong>seyirci</strong> şıkların oy dağılımını gösterir, <strong>telefon</strong> ise bir arkadaşının tahminini ve ne kadar emin olduğunu söyler. İstediğin an çekilip o ana kadar kazandığın ödülü alabilirsin.</p>

<h2>1. İlk beş soruda joker harcama</h2>
<p>İlk sorular bilerek kolay seçilir; amaç yarışmacıyı ısındırmaktır. Burada joker kullanmak, 10. sorudan sonra en çok ihtiyaç duyacağın anda elini boş bırakır. Bir şıktan emin değilsen önce mantık yürüt: soru metnindeki ipucu kelimelerini oku, şıkların birbirine benzeyip benzemediğine bak. 30 saniye düşünmek için yeterli bir süredir.</p>

<h2>2. Önce kesin yanlışları ele</h2>
<p>Dört şıktan ikisi çoğu zaman açıkça yanlıştır. Kalan iki şık arasında seçim yapmak, yarı yarıya jokerini harcamadan aynı etkiyi yaratır. Eleme yaparken şu işaretlere dikkat et: soruyla aynı kategoride olmayan şıklar (örneğin bir şehir sorusunda ülke adı), tarih sorularında dönemle uyuşmayan yıllar ve sayısal sorularda uç değerler genellikle çeldiricidir. Eğer kendi elemenle iki şıkka inebiliyorsan, yarı yarıya jokerini sakla; onu dört şıktan hiçbirini tanımadığın bir soru için kullanmak çok daha verimlidir.</p>

<h2>3. Seyirci jokerini doğru okumayı öğren</h2>
<p>Seyirci jokeri orta zorluktaki sorularda çok isabetlidir çünkü sorunun cevabını bilen kişi oranı yüksektir. En zor sorularda ise oylar dağılır ve seyirci de tahmin yürütür. Kabaca şöyle düşünebilirsin: bir şık açık ara öndeyse (örneğin %60 ve üzeri) güvenebilirsin; iki şık birbirine yakınsa seyirci de kararsızdır. Bu yüzden seyirciyi 6 ile 10. sorular arasında kullanmak, ödülün en çok arttığı bölümde güvenilir bir destek sağlar.</p>

<h2>4. Telefonun "ne kadar eminim" cümlesini dinle</h2>
<p>Telefon jokerinde verilen cevaptan çok, verilen emin olma oranı önemlidir. Arkadaşın %90 eminim diyorsa büyük ihtimalle doğrudur; %50 civarındaysa o da tahmin yürütüyordur. Böyle bir durumda telefonun cevabını kendi elemenle birleştir: kendi kafanda iki şık arasında kaldıysan ve telefon bunlardan birini söylüyorsa, o şıkkın lehine bir veri daha kazanmış olursun.</p>

<h2>5. Barajı geçince risk hesabı değişir</h2>
<p>Barajlar oyunun matematiğini tamamen değiştirir. 5. soruyu geçtiğinde en kötü ihtimalle 1.000 puan alırsın. Bu yüzden 6 ile 9. sorular arasında daha cesur oynayabilirsin: yanlış cevabın maliyeti sınırlıdır, doğru cevabın getirisi ise her adımda iki katına yakındır. 10. barajı geçtikten sonra durum tersine döner. Artık 32.000 puanın güvencededir ama her yanlış cevap seni o seviyeye geri götürür. Örneğin cebinde 125.000 puan varken 250.000'lik soruda yanlış cevap verirsen 32.000'e düşersin; yani elindeki 93.000 puanı kaybedersin.</p>

<h2>6. Emin değilsen çekilmek de kazanmaktır</h2>
<p>Basit bir beklenen değer hesabı kararı netleştirir. Diyelim ki 12. sorudasın, cebinde 64.000 puan var ve iki şık arasında kaldın. Doğru cevap 125.000 getirir, yanlış cevap seni 32.000'e düşürür. Yarı yarıya ihtimalle tahmin yaparsan beklenen değerin (125.000 + 32.000) / 2 = 78.500 olur; bu, çekilip garanti 64.000 almaktan biraz yüksektir. Ama dört şıktan hiçbirini bilmiyorsan doğru tahmin ihtimalin yalnızca %25'tir ve beklenen değer yaklaşık 55.000'e düşer. Bu durumda çekilmek daha kârlıdır. Kısacası: jokerin bittiyse ve iki şıktan fazlasında kararsızsan, çekil.</p>

<h2>7. Her gün bir yarışma oyna</h2>
<p>Soru bankası her yarışmada karıştığı için düzenli oynamak genel kültürünü hızla geliştirir. Yanlış cevap verdiğin sorunun doğrusunu not al; aynı konu başka bir soruda karşına çıktığında hatırlaman kolaylaşır. Günün ilk yarışması üyelere kazandıkları puanın yüzde biri kadar HE-Coin de kazandırır ve sonucun haftalık lig puanına eklenir.</p>

<h2>Sık yapılan hatalar</h2>
<ul>
<li><strong>Süreyi boşa harcamak:</strong> 6 ile 10. sorularda 60 saniyen var; ilk 10 saniyede cevaplamak zorunda değilsin. Soruyu iki kez oku.</li>
<li><strong>Bütün jokerleri aynı soruda kullanmak:</strong> Bir soruda üç jokeri birden harcamak, sonraki zor sorularda tamamen savunmasız kalmak demektir.</li>
<li><strong>Gerekçesiz cevap değiştirmek:</strong> Sınavlar üzerine yapılan araştırmalar, düşünerek yapılan cevap değişikliklerinin çoğu zaman yanlıştan doğruya gittiğini gösteriyor. Yani ilk cevabına körü körüne bağlı kalma; ama değişikliği yalnızca somut bir gerekçen varsa yap, panikle değil.</li>
<li><strong>Barajı hesaba katmamak:</strong> 10. sorudan sonra her yanlış büyük kayıptır; risk almadan önce hangi seviyeye düşeceğini hatırla.</li>
</ul>

<h2>Sonuç</h2>
<p>Bilgi yarışması yalnızca bilgi ölçmez; sakin kalmayı, olasılıkları tartmayı ve doğru anda durmayı da ölçer. Jokerlerini zor sorulara sakla, barajların risk hesabını nasıl değiştirdiğini bil ve emin olmadığında çekilmekten çekinme. Hazırsan <a href="/kim-he-coiner-olmak-ister">yarışmaya şimdi başla</a> ve sonucunu arkadaşlarınla paylaş.</p>""",
    ),

    dict(
        slug='gunun-futbolcusu-nasil-cozulur-kariyer-yolu-rehberi',
        baslik="Günün Futbolcusu Nasıl Çözülür? Kariyer Yolu Bulmacası İçin Rehber",
        ozet="Kulüp geçmişinden futbolcuyu bulmak için ipuçlarını hangi sırayla değerlendirmelisin? Kariyer Yolu bulmacasında daha az tahminde çözmenin yöntemleri.",
        resim_url='/static/img/blog/gunun_futbolcusu.jpg',
        icerik="""<p>Kariyer Yolu, bir futbolcunun oynadığı kulüpleri sırayla gördüğün ve kim olduğunu tahmin ettiğin günlük bir bulmacadır. HangiEasy'de her gün yeni bir futbolcu sorulur ve herkes aynı gün aynı bulmacayı çözer. Bu rehberde ipuçlarını nasıl okuyacağını, ilk tahmini nasıl seçeceğini ve kulüp geçmişinden futbolcuyu daraltmanın pratik yollarını anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p><a href="/oyun/60">Günün Futbolcusu</a> bulmacasında ekranda futbolcunun kariyerindeki kulüpler sırayla yer alır. Toplam 6 tahmin hakkın vardır. Her yanlış tahminde yeni bir ipucu açılır: önce futbolcunun milliyeti, ardından mevkisi, kariyerindeki kulüp sayısı, ilk kulübü, son kulübü ve en sonunda adının baş harfleri. Ne kadar az tahminde bulursan sıralamada o kadar öne geçersin. Bulmacayı bitirdiğinde sonucunu harfleri ele vermeyen kare ızgarayla paylaşabilirsin.</p>

<h2>İlk bakışta kulüp listesini oku</h2>
<p>Kulüp listesi en değerli bilgidir ve tahmin yapmadan önce dikkatle incelenmelidir. Şu sorulara cevap ara:</p>
<ul>
<li><strong>Kariyer hangi ülkede başlamış?</strong> Futbolcuların çoğu kariyerine kendi ülkesindeki bir kulüpte başlar. Ajax, PSV veya Feyenoord ile başlayan bir kariyer büyük ihtimalle Hollandalı bir oyuncuya, Sporting veya Benfica ile başlayan bir kariyer Portekizli bir oyuncuya işaret eder.</li>
<li><strong>Hangi dönemde oynamış?</strong> Bazı kulüpler belirli dönemlerde yıldız transfer etmesiyle bilinir. Örneğin Orta Doğu ve Amerika liglerine giden oyuncular çoğunlukla kariyerinin son yıllarındadır.</li>
<li><strong>Büyük kulüplerin sırası ne?</strong> Bir oyuncunun Real Madrid'den sonra Inter'e, oradan Galatasaray'a gitmesi gibi sıralamalar çok azdır. Birkaç büyük kulübün art arda gelmesi, sayıyı çok küçük bir isim grubuna indirir.</li>
</ul>

<h2>İlk tahmin: en olası ismi seç, deneme yapma</h2>
<p>Wordle tarzı oyunlarda ilk tahminle bilgi toplamak mantıklıdır; Kariyer Yolu'nda ise her yanlış tahmin zaten yeni bir ipucu açtığı için ilk tahminin doğrudan en güçlü adayın olmalıdır. Kulüp listesinden aklına gelen ilk ismi hemen yazma; listeyi baştan sona okuyup aynı sırayla bu kulüplerde oynamış kaç oyuncu bildiğini düşün. Eğer tek bir isim geliyorsa onu dene. Birden fazla isim varsa, en uzun süre büyük kulüplerde oynayanı seç; bulmacalar genellikle geniş kitlenin tanıdığı oyunculardan seçilir.</p>

<h2>İpuçlarını doğru sırayla kullan</h2>
<h3>Milliyet</h3>
<p>İlk yanlış tahminden sonra gelen milliyet ipucu, aday listesini genellikle yarıdan fazla küçültür. Kulüp listesiyle birleştirildiğinde çoğu zaman iki üç isme inersin.</p>
<h3>Mevki</h3>
<p>Kaleci, defans, orta saha ve forvet ayrımı özellikle aynı kulüplerde oynamış takım arkadaşlarını ayırt etmeye yarar. Aynı yıllarda aynı takımda oynamış iki oyuncu arasında kaldıysan mevki ipucu kararı verir.</p>
<h3>Kulüp sayısı, ilk ve son kulüp</h3>
<p>Kulüp sayısı ekranda gördüğün listenin tamamının bu olup olmadığını teyit eder. İlk kulüp çoğu zaman oyuncunun altyapısını, son kulüp ise kariyerini nerede bitirdiğini gösterir. Bu iki ipucu özellikle aktif oyuncularla emekli oyuncuları ayırmada işe yarar.</p>
<h3>Baş harfler</h3>
<p>Son ipucu olan baş harfler neredeyse cevabı verir. Bu noktaya geldiysen acele etme: baş harfleri kulüp listesiyle eşleştir, yazım hatası yapmamaya dikkat et.</p>

<h2>Örnek bir çözüm</h2>
<p>Diyelim ki kulüp listesi şöyle: Ajax, Real Madrid, Inter, Galatasaray, Nice, Al-Gharafa. Ajax ile başlayan kariyer Hollanda'yı akla getirir. Real Madrid ve Inter'den sonra Galatasaray'a gelen Hollandalı bir orta saha oyuncusu sayısı çok azdır. Bu bilgilerle ilk tahminde Wesley Sneijder'i yazmak mantıklıdır; nitekim bu kulüp sırası onun kariyeridir. Eğer emin olamasaydın, ilk ipucu (milliyet: Hollanda) ve ikinci ipucu (mevki: orta saha) cevabı neredeyse kesinleştirirdi.</p>

<h2>Daha iyi olmak için alışkanlıklar</h2>
<ul>
<li><strong>Transfer haberlerini takip et:</strong> Yaz ve kış transfer dönemlerindeki büyük hareketler, ileride bulmacada karşına çıkacak kariyerleri oluşturur.</li>
<li><strong>Arşivi oyna:</strong> Geçmiş günlerin bulmacalarını oynamak, farklı liglerden kariyer kalıplarını tanımana yardım eder.</li>
<li><strong>Serini koru:</strong> Her gün oynamak hem serini büyütür hem de haftalık ligde puan kazandırır. Bir günü kaçıracaksan seri dondurucu serini korur.</li>
</ul>

<h2>Sık sorulan sorular</h2>
<h3>Yeni bulmaca ne zaman gelir?</h3>
<p>Bulmaca her gün Türkiye saatiyle gece yarısı yenilenir ve o gün herkes aynı futbolcuyu tahmin eder.</p>
<h3>Cevabı paylaşırsam başkalarının bulmacası bozulur mu?</h3>
<p>Paylaşım ekranı yalnızca kaç tahminde bulduğunu gösteren renkli kareleri içerir; futbolcunun adı paylaşılmaz.</p>

<p>Hazırsan <a href="/oyun/60">bugünün futbolcusunu bulmaya</a> başla ve sonucunu arkadaşlarınla karşılaştır.</p>""",
    ),

    dict(
        slug='dortlu-gruplar-bulmaca-stratejisi',
        baslik="Dörtlü Gruplar Bulmacası: 16 Kelimeyi 4 Gruba Ayırmanın Stratejisi",
        ozet="Dörtlü Gruplar'da tuzak kelimeleri nasıl fark edersin, hangi grubu önce kurmalısın? Dört hata hakkını korumanın pratik yöntemleri.",
        resim_url='/static/img/blog/dortlu_gruplar.jpg',
        icerik="""<p>Dörtlü Gruplar, 16 kelimeyi gizli bağlantılarına göre dört gruba ayırdığın günlük bir kelime bulmacasıdır. Kural basittir ama bulmacanın zorluğu, bazı kelimelerin birden fazla gruba uyuyormuş gibi görünmesinden gelir. Bu rehberde tuzakları nasıl tanıyacağını, hangi sırayla ilerleyeceğini ve dört hata hakkını nasıl koruyacağını anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p><a href="/oyun/64">Dörtlü Gruplar</a> bulmacasında ekranda 16 kelime vardır. Ortak bir özelliği olan dört kelimeyi seçip gönderirsin. Doğruysa grup çözülür ve kelimeler ekrandan kalkar; yanlışsa bir hata hakkın gider. Toplam 4 hata hakkın vardır. Dört grubu da bulduğunda bulmaca biter. Her gün yeni bir bulmaca gelir ve herkes aynı bulmacayı çözer.</p>

<h2>Bağlantı türlerini tanı</h2>
<p>Gruplar genellikle birkaç tipik bağlantı türünden birine dayanır. Bunları bilmek, kelimelere bakarken aklındaki soruları netleştirir:</p>
<ul>
<li><strong>Aynı kategori:</strong> Nehirler, dağlar, göller, denizler gibi doğrudan bir sınıf. Örneğin Dicle, Fırat, Kızılırmak ve Sakarya Türkiye'deki nehirlerdir.</li>
<li><strong>Coğrafi bağlantı:</strong> Aynı bölgede bulunan yerler ya da aynı ülkeye ait şehirler.</li>
<li><strong>Kelime oyunu:</strong> Aynı harfle başlayan, birlikte bir kelime oluşturan ya da başına veya sonuna aynı ek getirilebilen kelimeler.</li>
<li><strong>Kültürel bağlantı:</strong> Aynı takımda oynamış futbolcular, aynı yönetmenin filmleri, aynı grubun şarkıları.</li>
</ul>

<h2>Tuzak kelimeleri bul</h2>
<p>Bulmacayı zorlaştıran, en az iki gruba uyabilen kelimelerdir. Örneğin Van hem bir il hem de bir göldür; Ağrı hem bir il hem de bir dağdır; Ege hem bir deniz hem de bir bölgedir. Böyle bir kelime gördüğünde onu hemen bir gruba koyma. Önce hangi gruplara aday olabileceğini not et. Genellikle tam beş kelimenin uyduğu bir kategori görürsün; o beşinci kelime başka bir gruba aittir ve bulmacanın anahtarıdır.</p>

<h3>Beş aday kuralı</h3>
<p>Bir kategoriye beş veya daha fazla kelime uyuyorsa, o grubu henüz gönderme. Önce fazladan olan kelimenin başka hangi gruba gidebileceğini bul. Bu basit kural, hataların çoğunu önler.</p>

<h2>Hangi grubu önce kurmalısın?</h2>
<p>En güvenli yaklaşım, yalnızca dört adayı olan ve hiçbir kelimesi başka bir gruba uymayan grubu önce göndermektir. Bu grup çözülünce ekranda 12 kelime kalır ve diğer bağlantılar belirginleşir. Birbirinden çok farklı görünen dört kelimeyi birleştiren "kelime oyunu" tipindeki grup genellikle en zorudur ve en sona kalması doğaldır; diğer üç grup çözülünce geriye kalan dört kelime zaten o gruptur.</p>

<h2>Dört hatayı koru</h2>
<ul>
<li><strong>Karıştır düğmesini kullan:</strong> Kelimelerin yerini değiştirmek, beynin aynı satırdaki kelimeleri otomatik olarak birleştirmesini engeller ve yeni bağlantılar görmeni sağlar.</li>
<li><strong>"Üçü tamam, dördüncü belirsiz" durumunda bekle:</strong> Bir gruptan üç kelimede eminsen ama dördüncüsü iki aday arasındaysa, önce başka bir grubu çöz. Adaylardan biri o gruba gidince belirsizlik kendiliğinden kalkar.</li>
<li><strong>Son hakkını kumar için kullanma:</strong> Tek hakkın kaldığında yalnızca tamamen emin olduğun grubu gönder.</li>
</ul>

<h2>Örnek düşünme süreci</h2>
<p>Ekranda şu kelimeler olsun: Dicle, Erciyes, Palandöken, Sakarya, Tuz, Kızılırmak, Eğirdir, Ağrı, Fırat, Van, Uludağ, Ege, Karadeniz, Akdeniz, Marmara, Beyşehir. İlk bakışta dört kategori görünür: nehirler, dağlar, göller ve denizler. Ama Van ve Tuz göl, Ağrı dağ, Ege ve Marmara deniz olarak düşünülebilir; aynı zamanda Van ve Ağrı birer ildir. Denizler grubunda Ege, Karadeniz, Akdeniz ve Marmara dört kelimedir ve başka bir gruba uymaz; önce bu grubu göndermek güvenlidir. Ardından nehirler (Dicle, Sakarya, Kızılırmak, Fırat) gelir. Geriye Erciyes, Palandöken, Ağrı, Uludağ dağları ile Tuz, Eğirdir, Van, Beyşehir gölleri kalır.</p>

<h2>Sonucu paylaşmak</h2>
<p>Bulmacayı bitirdiğinde sonucun, hangi sırayla ve kaç hatayla çözdüğünü gösteren renkli karelerle paylaşılabilir. Kelimeler paylaşılmadığı için arkadaşlarının bulmacası bozulmaz.</p>

<p>Bugünün bulmacası seni bekliyor: <a href="/oyun/64">Dörtlü Gruplar'ı oyna</a> ve hiç hata yapmadan çözmeyi dene.</p>""",
    ),

    dict(
        slug='gunun-ulkesi-ipuclariyla-ulke-bulma-rehberi',
        baslik="Günün Ülkesi: İpuçlarından Ülkeyi Bulmanın Yolları",
        ozet="Kıta, nüfus, bayrak renkleri, ünlü kişi ve başkent ipuçlarıyla ülkeyi en az tahminde bulmak için coğrafya stratejileri.",
        resim_url='/static/img/blog/gunun_ulkesi.jpg',
        icerik="""<p>Günün Ülkesi, her gün sorulan tek bir ülkeyi ipuçlarından yola çıkarak bulduğun bir coğrafya bulmacasıdır. İlk ipucu her zaman açıktır, diğerleri yanlış tahmin yaptıkça açılır. Bu rehberde her ipucunun aday listesini nasıl daralttığını ve ilk tahmini nasıl seçmen gerektiğini anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p><a href="/oyun/79">Günün Ülkesi</a> bulmacasında 6 tahmin hakkın vardır. Başlangıçta ülkenin bulunduğu kıta gösterilir. Her yanlış tahminde sırayla yeni bir ipucu açılır: nüfus, bayrak renkleri, o ülkeden ünlü bir kişi, başkentin baş harfi ve son olarak başkentin kendisi. Ülkeyi ne kadar az tahminde bulursan sıralamada o kadar yükselirsin.</p>

<h2>Kıta ipucuyla başla</h2>
<p>Dünyada yaklaşık 195 ülke vardır ve bunların büyük kısmı Afrika, Asya ve Avrupa'dadır. Kıta ipucu tek başına aday sayısını birkaç düzine ülkeye indirir. İlk tahminini yaparken o kıtanın en büyük ya da en tanınmış ülkesini seçmek yerine, ipucu dağılımına göre düşün: ilk tahmin yanlış çıksa bile sana nüfus ipucunu açacaktır. Bu yüzden ilk tahminin, kıtanın "ortalama" bir ülkesi olması, uç bir örnek olmasından daha az bilgi kaybettirir.</p>

<h2>Nüfus ipucunu yorumlamak</h2>
<p>Nüfus, ülkeleri büyüklük sınıflarına ayırmanın en hızlı yoludur. Kabaca şu grupları akılda tutmak yeterlidir:</p>
<ul>
<li><strong>100 milyonun üzeri:</strong> Çin, Hindistan, ABD, Endonezya, Pakistan, Nijerya, Brezilya, Bangladeş, Rusya, Meksika, Etiyopya, Japonya, Filipinler, Mısır gibi az sayıda ülke.</li>
<li><strong>50–100 milyon:</strong> Türkiye, Almanya, İran, Tayland, Fransa, Birleşik Krallık, İtalya gibi büyük orta ölçekli ülkeler.</li>
<li><strong>10 milyonun altı:</strong> Avrupa'daki pek çok küçük ülke, Körfez ülkeleri ve ada devletleri.</li>
</ul>
<p>Kıta ile nüfus birleştiğinde aday listesi çoğu zaman beş altı ülkeye iner.</p>

<h2>Bayrak renkleri</h2>
<p>Bayrak renkleri özellikle aynı bölgedeki ülkeleri ayırt etmeye yarar. Kırmızı, beyaz ve mavi Avrupa'da çok yaygındır; yeşil, sarı ve kırmızı (Pan-Afrika renkleri) Afrika'da sık görülür; kırmızı, beyaz, siyah ve yeşil (Pan-Arap renkleri) Orta Doğu'da yaygındır. Bayrak renklerini bilmek için <a href="/blog/en-zor-bayrak-testi-dunya-bayraklarini-ezberleme">bayrak ezberleme rehberimize</a> göz atabilirsin.</p>

<h2>Ünlü kişi ipucu</h2>
<p>Ünlü kişi ipucu genellikle bir sporcu, sanatçı, bilim insanı ya da tarihî bir figürdür. Bu ipucu, coğrafya bilgisi zayıf olsa bile genel kültürle çözüme ulaşmanın yoludur. İsmi tanımasan bile adın yazılışı (örneğin dil ailesine özgü ekler) bir bölgeye işaret edebilir.</p>

<h2>Başkentin baş harfi ve başkent</h2>
<p>Son iki ipucu neredeyse cevabı verir. Başkentin baş harfine geldiysen, aday listende kalan ülkelerin başkentlerini sırayla düşün. Burada sık yapılan bir hata, ülkenin en büyük şehrini başkent sanmaktır: Türkiye'nin başkenti İstanbul değil Ankara, Avustralya'nın başkenti Sidney değil Kanberra, Kanada'nınki Toronto değil Ottawa'dır.</p>

<h2>Örnek düşünme süreci</h2>
<p>Kıta ipucu Avrupa olsun. İlk tahmin olarak orta ölçekli bir ülke, örneğin Polonya yazdın ve yanlış çıktı. Nüfus ipucu yaklaşık 10 milyon diyor. Avrupa'da bu nüfusa yakın ülkeler arasında Portekiz, Yunanistan, Çekya, İsveç, Macaristan ve Belçika gibi seçenekler kalır. Bayrak renkleri mavi ve beyaz diyorsa aday Yunanistan'a iner. İkinci tahminde doğru cevaba ulaşmış olursun.</p>

<h2>Daha iyi olmak için</h2>
<ul>
<li>Her kıtadan nüfusu en yüksek beş ülkeyi ezberle; nüfus ipucunu yorumlamak kolaylaşır.</li>
<li>Başkentleri kıta kıta çalış; özellikle en büyük şehri başkent olmayan ülkeleri ayrı bir listede tut.</li>
<li>Arşivdeki geçmiş günleri oynayarak farklı kıtalardan ülkelerle pratik yap.</li>
</ul>

<p>Hazırsan <a href="/oyun/79">bugünün ülkesini bul</a> ve kaç tahminde çözdüğünü paylaş.</p>""",
    ),

    dict(
        slug='en-zor-bayrak-testi-dunya-bayraklarini-ezberleme',
        baslik="En Zor Bayrak Testi: Dünya Bayraklarını Kolayca Ezberlemenin Yolları",
        ozet="Birbirine benzeyen bayrakları ayırt etmenin, renk ve sembol gruplarıyla ezberlemenin pratik yöntemleri. Bayrak testlerinde hızlanmak için rehber.",
        resim_url='/static/img/blog/bayraklar.jpg',
        icerik="""<p>Dünyada 190'dan fazla ülke bayrağı vardır ve bunların önemli bir kısmı aynı renklerden ya da benzer desenlerden oluşur. Bayrak testlerini zorlaştıran şey, bayrakları tek tek ezberlemeye çalışmaktır. Bu rehberde bayrakları gruplar halinde öğrenmenin, birbirine benzeyenleri ayırt etmenin ve testlerde hızlanmanın yollarını anlatıyoruz.</p>

<h2>Neden gruplarla öğrenmeliyiz?</h2>
<p>Beyin, birbirinden bağımsız 190 bilgiyi tutmakta zorlanır ama birkaç kural ve istisnayı kolayca hatırlar. Bayraklar da tarihî ve bölgesel nedenlerle aileler halinde tasarlanmıştır. Bu aileleri öğrenmek, bir bayrağı gördüğünde önce hangi bölgeye ait olduğunu, sonra o bölgedeki hangi ülke olduğunu düşünmeni sağlar.</p>

<h2>Bayrak aileleri</h2>
<h3>Pan-Afrika renkleri: yeşil, sarı, kırmızı</h3>
<p>Etiyopya bayrağından ilham alan bu renkler Gana, Senegal, Mali, Gine, Kamerun ve Benin gibi pek çok Afrika ülkesinde görülür. Bu ülkeleri ayırmanın yolu düzene bakmaktır: dikey üç şerit mi, yatay mı, ortada yıldız var mı? Örneğin Mali ve Gine'nin bayrakları aynı üç rengi dikey şeritlerle kullanır ama renk sırası terstir.</p>
<h3>Pan-Arap renkleri: kırmızı, beyaz, siyah, yeşil</h3>
<p>Mısır, Irak, Suriye, Yemen, Ürdün, Filistin, Sudan ve Birleşik Arap Emirlikleri bu renkleri kullanır. Mısır ve Yemen'in bayrakları kırmızı-beyaz-siyah yatay şeritlerdir; Mısır'ınkinde ortada bir kartal vardır, Yemen'inki düzdür.</p>
<h3>İskandinav haçı</h3>
<p>Danimarka, Norveç, İsveç, Finlandiya ve İzlanda bayraklarında sola kaydırılmış bir haç bulunur. Renkleri ezberlemek kolaydır: Danimarka kırmızı zemin beyaz haç, İsveç mavi zemin sarı haç, Finlandiya beyaz zemin mavi haç, Norveç ve İzlanda ise üç renkli haç kullanır (Norveç kırmızı zeminli, İzlanda mavi zeminli).</p>
<h3>Hilal ve yıldız</h3>
<p>Türkiye, Tunus, Cezayir, Pakistan, Azerbaycan, Malezya ve Moritanya gibi ülkelerin bayraklarında hilal bulunur. Türkiye ile Tunus'u ayırmak için şuna bakabilirsin: Tunus bayrağında hilal ve yıldız beyaz bir dairenin içindedir.</p>

<h2>Birbirine en çok karıştırılan bayraklar</h2>
<ul>
<li><strong>Çad ve Romanya:</strong> İkisi de mavi-sarı-kırmızı dikey şeritlerden oluşur; renk tonları neredeyse aynıdır. Testlerde bu ikisini ayırmak için genellikle tonlara değil, sorunun bağlamına bakmak gerekir.</li>
<li><strong>Endonezya ve Monako:</strong> İkisi de üstte kırmızı, altta beyaz iki yatay şerittir; yalnızca oranları farklıdır. Polonya ise tersidir: üstte beyaz, altta kırmızı.</li>
<li><strong>İrlanda ve Fildişi Sahili:</strong> Yeşil, beyaz ve turuncu dikey şeritler; sıra terstir. İrlanda'da yeşil direğe yakındır.</li>
<li><strong>Hollanda ve Lüksemburg:</strong> Kırmızı-beyaz-mavi yatay şeritler; Lüksemburg'un mavisi daha açıktır.</li>
<li><strong>Avustralya ve Yeni Zelanda:</strong> İkisi de lacivert zeminde Birleşik Krallık bayrağı ve Güney Haçı taşır. Avustralya'nın yıldızları beyaz, Yeni Zelanda'nınkiler kırmızı ve beyaz kenarlıdır.</li>
</ul>

<h2>Ezber için pratik yöntemler</h2>
<ol>
<li><strong>Bölge bölge çalış:</strong> Her gün tek bir bölgenin bayraklarını çalış ve ertesi gün önceki bölgeyi tekrar et.</li>
<li><strong>Hikâye kur:</strong> Bir bayraktaki sembolün anlamını öğrenmek ezberi kalıcı hale getirir. Örneğin Kanada bayrağındaki akçaağaç yaprağı ya da Lübnan'daki sedir ağacı ülkenin doğasına işaret eder.</li>
<li><strong>Aralıklı tekrar:</strong> Yanlış bildiğin bayrakları ayrı bir listeye al ve onları birkaç gün arayla tekrar et.</li>
<li><strong>Zamana karşı test çöz:</strong> Süreli testler hem tanıma hızını artırır hem de hangi bayraklarda tereddüt ettiğini gösterir.</li>
</ol>

<h2>Bayrak bilgisini oyunlarla pekiştir</h2>
<p>HangiEasy'deki <a href="/oyun/88">Dünya Bayrakları Sınavı</a> kolaydan zora sıralanmış ülkeleri içerir ve her soruda 20 saniyen vardır. Bulanık görselden bayrağı tahmin ettiğin <a href="/oyun/23">Bulanık Bayrak Avı</a> ise ayrıntılar yerine genel desene bakmayı öğretir. Her gün ipuçlarıyla bir ülke bulduğun <a href="/oyun/79">Günün Ülkesi</a> bulmacasında da bayrak renkleri ipuçlarından biridir.</p>

<p>Bayrakları gruplarla öğrenmeye başladığında, testlerdeki karıştırma hatalarının hızla azaldığını göreceksin.</p>""",
    ),

    dict(
        slug='gunluk-bulmaca-oyunlari-wordle-benzeri-turkce',
        baslik="Wordle Benzeri Türkçe Kelime Oyunu: Daha Az Tahminde Çözmenin Yolları",
        ozet="Türkçe kelime tahmin oyunlarında ilk kelime nasıl seçilir, renkler nasıl okunur, Türkçeye özgü tuzaklar nelerdir? Guess The Word için strateji rehberi.",
        resim_url='/static/img/blog/kelime_oyunu.jpg',
        icerik="""<p>Wordle'ın dünya çapında yayılmasının sırrı basitti: herkes aynı kelimeyi tahmin eder ve sonucunu harfleri göstermeden renkli karelerle paylaşır. Türkçe kelime tahmin oyunları aynı mantıkla çalışır ama Türkçenin harf yapısı ve ekleri işleri biraz farklılaştırır. Bu rehberde HangiEasy'deki <a href="/guess-word">Guess The Word</a> oyunu üzerinden ilk kelime seçimini, renklerin nasıl okunacağını ve Türkçeye özgü tuzakları anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p>Guess The Word'de 4, 5 veya 6 harfli kelime modlarından birini seçersin ve gizli kelimeyi bulmak için 6 tahmin hakkın vardır. Her tahminden sonra harfler renklenir: yeşil harf doğru yerde, sarı harf kelimede var ama başka yerde, gri harf ise kelimede yok demektir. Ekrandaki Türkçe klavye, kullandığın harflerin durumunu da renklerle gösterir.</p>

<h2>İlk kelime: en çok bilgiyi toplamak</h2>
<p>İlk tahminin amacı kelimeyi bulmak değil, olabildiğince çok harfi test etmektir. Bunun için:</p>
<ul>
<li><strong>Farklı harfler kullan:</strong> Aynı harfi iki kez içeren bir kelime, bir tahmin hakkını daha az bilgiyle harcar.</li>
<li><strong>Sık kullanılan harfleri seç:</strong> Türkçe metinlerde en sık görülen harflerin başında A, E, İ, N, R, L ve K gelir. Bu harflerden birkaçını içeren bir ilk kelime, çoğu zaman en az bir iki sarı veya yeşil harf verir.</li>
<li><strong>Ünlü ve ünsüzü dengele:</strong> Türkçe kelimelerde ünlüler ve ünsüzler genellikle sırayla gelir. İki farklı ünlü içeren bir ilk kelime, kelimenin ünlü yapısını hızla ortaya çıkarır.</li>
</ul>

<h2>İkinci kelime: yeni harfleri dene</h2>
<p>İlk tahmin az sonuç verdiyse, ikinci tahminde ilk kelimede kullanmadığın sık harfleri dene. Bu yaklaşım iki tahminde on harfe yakın farklı harfi test etmeni sağlar. Eğer ilk tahminde birkaç sarı harf geldiyse, ikinci tahminde bu harfleri farklı konumlara yerleştirerek hem yerlerini hem de yeni harfleri aynı anda test et.</p>

<h2>Renkleri doğru okumak</h2>
<h3>Sarı harf bir konumu da eler</h3>
<p>Sarı bir harf yalnızca "kelimede var" demez, aynı zamanda "bu konumda değil" de der. Sonraki tahminlerde o harfi aynı yere koymak bir hakkı boşa harcar.</p>
<h3>Tekrarlanan harflere dikkat</h3>
<p>Türkçede "anne", "dede", "kalem" gibi aynı ünlünün tekrarlandığı kelimeler çok yaygındır. Bir harf yeşil geldiyse, aynı harfin kelimede ikinci kez bulunma ihtimalini göz ardı etme.</p>

<h2>Türkçeye özgü tuzaklar</h2>
<ul>
<li><strong>Noktalı ve noktasız harfler:</strong> I ile İ, O ile Ö, U ile Ü, S ile Ş, C ile Ç ve G ile Ğ farklı harflerdir. Gri gelen bir I harfi, İ'nin de kelimede olmadığı anlamına gelmez.</li>
<li><strong>Ğ ile başlayan kelime yoktur:</strong> Türkçede Ğ kelime başında bulunmaz. Bu kural, ilk harf için aday listesini küçültür.</li>
<li><strong>Ünlü uyumu:</strong> Türkçe kökenli kelimelerde kalın ünlüler (a, ı, o, u) ve ince ünlüler (e, i, ö, ü) genellikle bir arada kullanılmaz. İlk ünlüyü bulduğunda, diğer ünlülerin büyük ihtimalle aynı gruptan olduğunu düşünebilirsin. Ancak "kitap" ve "kalem" gibi alıntı kelimeler bu kurala uymayabilir.</li>
<li><strong>Kelime sonları:</strong> -lık/-lik, -cı/-ci gibi yapım ekleri 5 ve 6 harfli kelimelerde sık görülür. Sona yakın yeşil harfler bu eklerden birine işaret edebilir.</li>
</ul>

<h2>Örnek bir oyun</h2>
<p>5 harfli modda ilk tahmin olarak "KALEM" yazdığını düşün. A yeşil, E sarı, diğerleri gri gelsin. Artık ikinci harfin A olduğunu, E'nin kelimede olduğunu ama dördüncü sırada olmadığını, K, L ve M'nin ise kelimede bulunmadığını biliyorsun. İkinci tahminde yeni ve sık ünsüzleri (örneğin R, N, T, S) deneyen ve E'yi farklı bir konuma koyan bir kelime seçmek en verimli yoldur.</p>

<h2>Günlük bulmacaların sosyal tarafı</h2>
<p>Herkesin aynı gün aynı bulmacayı çözmesi, oyunu küçük bir sohbet konusuna dönüştürür. Sonuç paylaşırken yalnızca renkli kareler gönderilir, böylece arkadaşlarının bulmacası bozulmaz. HangiEasy'de kelime oyununun yanı sıra <a href="/oyun/64">Dörtlü Gruplar</a>, <a href="/oyun/60">Günün Futbolcusu</a> ve <a href="/oyun/79">Günün Ülkesi</a> gibi günlük bulmacalar da her gün yenilenir; hepsini oynayarak serini büyütebilirsin.</p>

<p>Hazırsan <a href="/guess-word">Guess The Word'ü oyna</a> ve kelimeyi kaç tahminde bulduğunu dene.</p>""",
    ),

    dict(
        slug='passaparola-nasil-oynanir-taktikler',
        baslik="Passaparola Nasıl Oynanır? 3 Dakikada Daha Çok Harf Bilmenin Taktikleri",
        ozet="Passaparola'da süreyi nasıl yönetirsin, ne zaman pas demelisin? Harf çarkını tamamlamak için tanım okuma ve kelime bulma taktikleri.",
        resim_url='/static/img/blog/passaparola.jpg',
        icerik="""<p>Passaparola, her harf için verilen tanımdan kelimeyi bulmaya çalıştığın, televizyondan tanıdığımız bir kelime yarışmasıdır. A'dan Z'ye dizilmiş harf çarkını sınırlı sürede tamamlamak hem kelime bilgisi hem de soğukkanlılık ister. Bu rehberde HangiEasy'deki <a href="/passaparola">Passaparola</a> oyununun kurallarını ve daha çok harf bilmeni sağlayacak taktikleri anlatıyoruz.</p>

<h2>Oyunun kuralları</h2>
<p>Oyun A harfinden başlar ve harfler alfabe sırasıyla gelir. Çarkta Ğ dışındaki 28 harf vardır; her harf için bir tanım okunur ve cevap o harfle başlayan bir kelimedir. Toplam süren 3 dakikadır. Bildiğin kelimeyi yazıp cevaplarsın; emin değilsen <strong>pas</strong> diyerek harfi atlarsın. Pas geçtiğin harfler tur bittikten sonra tekrar karşına gelir. Doğru cevaplar yeşil, yanlışlar kırmızı olur ve doğru sayın puanını belirler.</p>

<h2>Süre yönetimi: 3 dakikada 28 harf</h2>
<p>3 dakikalık sürede 28 harfin her birine ortalama 6 saniyeden biraz fazla zaman düşer. Bu, uzun düşünmeye çok az yer olduğu anlamına gelir. Temel kural şudur: tanımı okuduktan sonra cevap birkaç saniye içinde aklına gelmiyorsa pas de. İlk turda bildiğin kolay harfleri hızla toplamak, ikinci turda zor harflere daha fazla süre ayırmanı sağlar.</p>

<h2>Pas demek bir stratejidir</h2>
<p>Birçok oyuncu pas demeyi kayıp gibi görür ama aslında süre kazandırır. Pas geçtiğin bir tanım, sonraki harflerle uğraşırken bilinçaltında çalışmaya devam eder; ikinci turda geri döndüğünde cevabın aklına gelmiş olabilir. Yanlış cevap ise harfi tamamen kaybettirir. Bu yüzden emin olmadığın bir cevabı yazmak yerine pas demek, uzun vadede daha çok doğru getirir.</p>

<h2>Tanımı doğru okumak</h2>
<ul>
<li><strong>Anahtar kelimeyi bul:</strong> Tanımın içinde cevabın türünü belirten bir kelime vardır: "bir hayvan", "bir şehir", "bir duygu" gibi. Önce bunu bul, sonra o kategoride harfle başlayan kelimeleri düşün.</li>
<li><strong>Tanımdaki ayrıntıyı kaçırma:</strong> "Kırmızı kabuklu", "halk arasındaki adı" gibi nitelemeler, aynı anlama gelen birkaç kelime arasından doğrusunu seçmeni sağlar.</li>
<li><strong>Eş anlamlıları düşün:</strong> Tanım bir kelimenin anlamını verdiğinde, aklına gelen ilk kelime başka bir harfle başlıyorsa, aynı anlamdaki diğer kelimeleri tara.</li>
</ul>

<h2>Zor harfler için hazırlık</h2>
<p>J, F, V, Ö ve Ü gibi harflerle başlayan Türkçe kelime sayısı azdır ve bu harflerdeki cevapların önemli bir kısmı yabancı kökenli kelimelerdir (jeton, fasulye, vazo gibi). Kelime havuzu dar olduğu için bu harflerin tanımları genellikle tanıdık kelimelere çıkar. Az kelimeli harflerde aklına gelen ilk kelimeyi tanımla karşılaştır; çoğu zaman doğru cevap odur.</p>

<h2>Yazım hatalarına dikkat</h2>
<p>Doğru kelimeyi bulup yanlış yazmak en can sıkıcı kayıptır. Türkçe karakterleri (ç, ş, ğ, ı, ö, ü) doğru kullanmaya özen göster ve cevabı göndermeden önce kelimeye kısa bir bakış at. Telefondan oynuyorsan klavyenin otomatik düzeltmesinin kelimeyi değiştirmediğinden emin ol.</p>

<h2>Kelime dağarcığını geliştirmek</h2>
<ul>
<li><strong>Düzenli oyna:</strong> Passaparola tanımları sözlük tanımlarına benzer; düzenli oynamak hem kelime dağarcığını hem de tanımdan kelime bulma hızını artırır.</li>
<li><strong>Bilmediğin kelimeleri not al:</strong> Oyun sonunda yanlış yaptığın ya da pas geçtiğin harflerin cevaplarını oku; bir sonraki oyunda benzer bir tanım geldiğinde hatırlarsın.</li>
<li><strong>Diğer kelime oyunlarıyla destekle:</strong> <a href="/guess-word">Guess The Word</a> harf düzenini, <a href="/oyun/64">Dörtlü Gruplar</a> ise kelimeler arasındaki bağlantıları görmeyi geliştirir.</li>
</ul>

<h2>Sonuç</h2>
<p>Passaparola'da kazanmanın yolu her harfi bilmek değil, süreyi akıllıca kullanmaktır. Kolay harfleri hızla topla, emin olmadığında pas de ve ikinci turda zor harflere dön. Hazırsan <a href="/passaparola">Passaparola'yı oyna</a> ve 3 dakikada kaç harf bilebildiğini gör.</p>""",
    ),

    dict(
        slug='81-ili-ezberlemenin-yollari-plaka-kodlari',
        baslik="Türkiye'nin 81 İlini Ezberlemenin En Kolay Yolları (Plaka Kodlarıyla)",
        ozet="81 ili ve plaka kodlarını aklında tutmak için alfabetik sıra, bölgeler ve sonradan il olan şehirler üzerinden pratik bir ezber yöntemi.",
        resim_url='/static/img/blog/iller.jpg',
        icerik="""<p>"81 ilin hepsini sayabilir misin?" sorusu kulağa kolay gelir ama birkaç dakika içinde hepsini hatırlamak çoğu kişi için zordur. Genellikle büyük şehirler hemen akla gelir, birkaç küçük il ise unutulur. Bu rehberde 81 ili ve plaka kodlarını aklında tutmanın sistemli yollarını anlatıyoruz.</p>

<h2>Plaka kodlarının mantığı</h2>
<p>Türkiye'de plaka kodlarının büyük bölümü illerin alfabetik sırasına göre verilmiştir. 01 Adana, 02 Adıyaman, 03 Afyonkarahisar, 04 Ağrı, 05 Amasya, 06 Ankara, 07 Antalya, 08 Artvin, 09 Aydın ve 10 Balıkesir diye devam eder. Bu sıralama, illeri baş harflerine göre gruplayarak saymanı kolaylaştırır: A ile başlayan iller ilk sıralarda, Z ile başlayan Zonguldak ise alfabetik listenin sonundadır.</p>

<h3>Sonradan il olan şehirler</h3>
<p>Alfabetik düzenin istisnası, sonradan il statüsü kazanan şehirlerdir. Bu iller listeye eklendikçe sırayla yeni kodlar aldı. 68 Aksaray, 69 Bayburt, 70 Karaman, 71 Kırıkkale, 72 Batman, 73 Şırnak, 74 Bartın, 75 Ardahan, 76 Iğdır, 77 Yalova, 78 Karabük, 79 Kilis, 80 Osmaniye ve 81 Düzce bu gruptadır. Bu 14 ili ayrı bir liste olarak ezberlemek, unutulan illerin çoğunu kurtarır çünkü insanlar en çok bu illeri atlar.</p>

<h2>Yöntem 1: Alfabetik sayma</h2>
<p>İlk 67 il büyük ölçüde alfabetiktir. Harf harf ilerleyerek saymak, hangi harfte kaç il olduğunu fark etmeni sağlar. Örneğin A ile başlayan çok sayıda il vardır (Adana, Adıyaman, Afyonkarahisar, Ağrı, Amasya, Ankara, Antalya, Artvin, Aydın ve sonradan eklenen Aksaray ile Ardahan). Ş, Z ve Y gibi harflerde ise yalnızca birkaç il bulunur. Saymaya alfabetik başlayıp sona sonradan il olanları eklemek, en sistemli yöntemdir.</p>

<h2>Yöntem 2: Bölge bölge sayma</h2>
<p>Türkiye yedi coğrafi bölgeye ayrılır: Marmara, Ege, Akdeniz, İç Anadolu, Karadeniz, Doğu Anadolu ve Güneydoğu Anadolu. Haritayı zihninde canlandırıp bölge bölge ilerlemek, görsel hafızası güçlü olanlar için daha kolaydır. Karadeniz kıyısındaki illeri batıdan doğuya doğru, Akdeniz kıyısındakileri de batıdan doğuya doğru saymak gibi yönlü bir sıra izlemek, bir ili atlamanı zorlaştırır.</p>

<h2>Yöntem 3: Komşuluk zinciri</h2>
<p>Bir ilden başlayıp komşu illere geçerek ilerlemek de etkili bir yöntemdir. Örneğin Ankara'dan başlayıp çevresindeki illere, oradan da onların komşularına geçebilirsin. Bu yöntemde haritayı tanımak gerekir ama bir kez alıştığında unuttuğun iller kendiliğinden ortaya çıkar.</p>

<h2>En çok unutulan iller</h2>
<p>İl sayma oyunlarında oyuncuların en sık atladığı iller genellikle nüfusu az olan ya da sonradan il olan şehirlerdir. Kilis, Bayburt, Ardahan, Iğdır, Bartın, Karabük, Yalova, Düzce, Kırıkkale, Kırşehir, Nevşehir, Bilecik, Tunceli ve Gümüşhane bu listede sık görülür. Bu illeri ayrı bir kısa listede tutmak ve sayarken sona doğru kontrol etmek, 81'e ulaşmanın en kolay yoludur.</p>

<h2>Karıştırılan isimler</h2>
<ul>
<li><strong>Kırıkkale, Kırşehir ve Kırklareli:</strong> Üçü de "Kır" ile başlar ama farklı bölgelerdedir; Kırklareli Marmara'da, diğer ikisi İç Anadolu'dadır.</li>
<li><strong>Afyonkarahisar:</strong> Günlük dilde "Afyon" denir ama resmî adı Afyonkarahisar'dır.</li>
<li><strong>Kahramanmaraş ve Şanlıurfa:</strong> Kısaca Maraş ve Urfa olarak da bilinirler; sayarken iki kez yazmamaya dikkat et.</li>
</ul>

<h2>Pratik yap</h2>
<p>HangiEasy'deki <a href="/oyun/57">81 İli Say</a> oyununda 10 dakika içinde illeri yazarsın ve yazdığın iller plaka sırasına göre yerleşir. Boş kalan kutular hangi plaka kodlarını atladığını gösterir; bu da hangi illerde eksiğin olduğunu görmenin en hızlı yoludur. Birkaç kez oynadığında, alfabetik sıra ve sonradan il olan 14 şehir kalıbının kafana yerleştiğini göreceksin.</p>

<p>Türkiye bilgini daha da test etmek istersen <a href="/turkiye-ne-kadar-biliyor">Türkiye Ne Kadar Biliyor?</a> sayfasındaki sonuçlara ve sorulara göz atabilirsin.</p>""",
    ),
]


from blog_rehber_ek import EK_REHBERLER
REHBERLER = REHBERLER + EK_REHBERLER


def uygula(db, BlogMakale):
    """Rehberleri ekle; slug varsa içeriği bu sürümle güncelle. Değişen kayıt sayısını döndürür."""
    degisen = 0
    for r in REHBERLER:
        m = BlogMakale.query.filter_by(slug=r['slug']).first()
        if m is None:
            db.session.add(BlogMakale(**r))
            degisen += 1
        elif (m.icerik, m.baslik, m.ozet, m.resim_url) != (r['icerik'], r['baslik'], r['ozet'], r['resim_url']):
            m.icerik, m.baslik, m.ozet, m.resim_url = r['icerik'], r['baslik'], r['ozet'], r['resim_url']
            degisen += 1
    if degisen:
        db.session.commit()
    return degisen

from blog_yilbasi import YILBASI_REHBERLERI
REHBERLER = REHBERLER + YILBASI_REHBERLERI
