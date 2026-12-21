"""Yılbaşı rehberleri: blog_rehber.REHBERLER'e eklenir (aynı uygula() ile yazılır)."""


def _mesajlar(*m):
    return '<ul>\n' + '\n'.join('<li>%s</li>' % x for x in m) + '\n</ul>'


YILBASI_REHBERLERI = [
    dict(
        slug='yilbasi-mesajlari-2027',
        baslik="Yılbaşı Mesajları 2027: Kısa, Komik ve Anlamlı Yeni Yıl Mesajları",
        ozet="Sevgiliye, arkadaşa, aileye, öğretmene ve iş arkadaşına 2027 yılbaşı mesajları. Kopyala gönder ya da online yılbaşı ağacına dilek olarak as.",
        resim_url='/static/img/blog/yilbasi_mesajlari.jpg',
        icerik="""<p>Yılbaşı gecesi herkese aynı "mutlu yıllar" mesajını atmak kolay, ama akılda kalan mesaj kişiye özel olandır. Aşağıda kime yazdığına göre ayrılmış, hepsi HangiEasy için yazılmış yeni yıl mesajları var. Beğendiğini kopyala, içine ikinizin bildiği küçük bir ayrıntı ekle ve gönder.</p>
<p>Mesajını sohbetin içinde kaybolmasın istiyorsan <a href="/yilbasi">online yılbaşı ağacına</a> dilek olarak da asabilirsin: mektup 1 Ocak 2027 saat 00.00'a kadar mühürlü kalır, ağacın sahibi gece yarısı açar.</p>

<h2>Kısa yılbaşı mesajları</h2>
""" + _mesajlar(
            '2027 sana iyi gelsin.',
            'Yeni yılın ilk günü kadar umutlu bir yıl olsun.',
            'Sağlık, huzur ve bol kahkaha. Mutlu yıllar!',
            'Bu yıl biter, dostluğumuz bitmez. İyi seneler!',
            'Dileğin neyse yolun oraya çıksın.',
            'Yeni yılda da iyi ki varsın.',
            '365 yeni sayfa. Güzel yaz!') + """

<h2>Sevgiliye yılbaşı mesajları</h2>
""" + _mesajlar(
            'Yeni yıldan tek isteğim var: her geri sayımda elim senin elinde olsun.',
            'Bu yılın en güzel günlerini saydım, hepsinde sen vardın. 2027’de sayıyı artıralım.',
            'Saat 00.00’da ilk seni düşüneceğim. Zaten 23.59’da da seni düşünüyor olacağım.',
            'Seninle geçen bir yıl kısa geliyor. Bir tane daha alalım, sonra bir tane daha.',
            'Yeni yıl herkese yeni bir başlangıç. Benim içinse seninle devam etmek demek.',
            'Takvim değişsin, şehir değişsin, biz değişmeyelim.') + """

<h2>Arkadaşa yılbaşı mesajları</h2>
""" + _mesajlar(
            'Bu yıl en çok seninle güldüm. 2027’de rekoru kıralım.',
            'Gruptaki sessize aldığım bütün mesajlar için özür dilerim. Yeni yılda da devam edeceğim. Seni seviyorum!',
            'Ertelediğimiz o buluşmayı 2027’de gerçekten yapıyoruz. Bu bir tehdittir.',
            'Kötü günümde aradığım ilk kişi olduğun için teşekkürler. Yeni yılda iyi günlerde de arayacağım.',
            'Aynı saçmalıklara gülecek birini bulmak zor. İyi ki buldum. Mutlu yıllar!',
            'Aramızda kilometreler var ama gece yarısı aynı dakikada aynı şeyi dileyeceğiz.') + """

<h2>Aileye yılbaşı mesajları</h2>
""" + _mesajlar(
            'Sofranız kalabalık, sağlığınız yerinde, kahkahanız bol olsun. İyi ki varsınız.',
            'Annem, babam: bu yıl söylemeyi unuttuğum bütün teşekkürler burada. Mutlu yıllar!',
            'Ev dediğim yer sizin olduğunuz yer. Yeni yılda da hep birlikte olalım.',
            'Kardeşim, yeni yılda da kumandayı sana vermiyorum. Ama bütün iyi dileklerim senin.',
            'Büyüklerimizin ellerinden, küçüklerimizin gözlerinden öpüyorum. Hepimize sağlıklı bir yıl.') + """

<h2>Komik yılbaşı mesajları</h2>
""" + _mesajlar(
            'Yeni yıl kararlarım geçen yılla aynı, çünkü hiç kullanılmamış durumdalar.',
            '2027’de şarjın hiç bitmesin, çayın hiç soğumasın, wifi hep çeksin.',
            'Bu yıl spora başlıyorum. Bunu 2024’te de, 2025’te de, 2026’da da söylemiştim, tutarlıyım.',
            'Yeni yılda gülmekten karnın ağrısın, başka hiçbir yerin ağrımasın.',
            'Tombalada bana yine çinko bile çıkmazsa seneye oynamıyorum.',
            'Seneye görüşürüz! (Bu şakayı yapmasam olmazdı.)') + """

<h2>İş arkadaşına ve müşteriye yılbaşı mesajları</h2>
""" + _mesajlar(
            '2027’de toplantıların kısa, tatillerin uzun, kahven hep sıcak olsun.',
            'Birlikte çalışmanın keyifli olduğu bir yıl geçirdik. Yeni yılda da başarılar dilerim.',
            'Emeğiniz ve iş birliğiniz için teşekkür eder, size ve ailenize sağlıklı bir yıl dilerim.',
            'Yeni yılın size huzur, işlerinize bereket getirmesini dileriz.') + """

<h2>Öğretmene ve öğrenciye yılbaşı mesajları</h2>
""" + _mesajlar(
            'Öğretmenim, bu yıl bana öğrettiğiniz her şey için teşekkür ederim. Mutlu ve sağlıklı yıllar dilerim.',
            'Sınava hazırlanan arkadaşım: çalıştığın yerden çıksın, çıkmayanı da şans tamamlasın.',
            'Sevgili öğrencilerim, yeni yılda merakınız hiç eksilmesin.') + """

<h2>İyi bir yılbaşı mesajı nasıl yazılır?</h2>
<h3>1. Ortak bir anıyla başla</h3>
<p>"Mutlu yıllar" herkese yazılır, "o yağmurda otobüs beklediğimiz günü unutmadım" yalnızca bir kişiye. Tek bir ayrıntı, mesajı kopyalanmış olmaktan çıkarır.</p>
<h3>2. Genel değil, ona ait bir şey dile</h3>
<p>Sınava girecekse sınavı, taşınacaksa yeni evi, iş arıyorsa o işi dile. Karşındaki kişi dinlendiğini hisseder.</p>
<h3>3. Kısa tut</h3>
<p>Yılbaşı gecesi insanlara çok mesaj gelir. İki üç cümle, uzun bir paragraftan daha çok okunur.</p>
<h3>4. Gece yarısını bekleme</h3>
<p>Saat 00.00'da hatlar yoğundur ve mesajın diğerlerinin arasında kalır. Dileğini önceden <a href="/yilbasi">yılbaşı ağacına</a> asarsan tam gece yarısında açılır, sen o sırada geri sayımda olursun.</p>

<h2>Sık sorulan sorular</h2>
<h3>Yılbaşı mesajı ne zaman gönderilir?</h3>
<p>En yaygın zaman 31 Aralık akşamı ile 1 Ocak günü arasıdır. İş mesajlarını son iş gününde göndermek daha uygundur, çünkü çoğu kişi yılbaşında tatildedir.</p>
<h3>Mesajımı gece yarısı açılacak şekilde bırakabilir miyim?</h3>
<p>Evet. Arkadaşın <a href="/yilbasi">HangiEasy Yılbaşı Ağacı</a> kurduysa linkine girip üye olmadan dilek asabilirsin. Dilek 1 Ocak 2027 saat 00.00'da açılır ve sitede onu yalnızca ağacın sahibi okur.</p>
<h3>Buradaki mesajları kullanabilir miyim?</h3>
<p>Evet, istediğin mesajı kopyalayıp gönderebilir ya da kendine göre değiştirebilirsin.</p>""",
    ),

    dict(
        slug='yilbasi-agaci-nasil-suslenir-ne-zaman-kurulur',
        baslik="Yılbaşı Ağacı Nasıl Süslenir, Ne Zaman Kurulur? Noel Ağacından Farkı",
        ozet="Yılbaşı ağacı süsleme sırası, kaç top ve ne kadar ışık gerektiği, ağacın ne zaman kurulup kaldırıldığı ve evde yeri olmayanlar için online yılbaşı ağacı.",
        resim_url='/static/img/blog/yilbasi_agaci.jpg',
        icerik="""<p>Yılbaşı ağacı süslemenin püf noktası pahalı süsler değil, doğru sıradır. Önce ışık, sonra büyük süsler, en son küçükler ve tepe süsü gelir. Bu rehberde ağacı adım adım süslemeyi, ne kadar malzeme gerektiğini ve en çok sorulan soruların cevaplarını bulacaksın. Evinde ağaç için yer yoksa sonda bir seçenek daha var: arkadaşlarının süslediği <a href="/yilbasi">online yılbaşı ağacı</a>.</p>

<h2>Yılbaşı ağacı ne zaman kurulur, ne zaman kaldırılır?</h2>
<p>Kesin bir tarihi yoktur. Türkiye'de ağaçlar genellikle kasım sonu ile aralık ortası arasında kurulur ve ocak ayının ilk haftasında kaldırılır. Gerçek bir ağaç kullanıyorsan iğneleri zamanla kurur, bu yüzden onu çok erken kurmamak iyi olur. Yapay ağaçta böyle bir sınır yoktur.</p>

<h2>Yılbaşı ağacı adım adım nasıl süslenir?</h2>
<h3>1. Dalları aç</h3>
<p>Yapay ağaç kutudan yassı çıkar. Dalları alttan başlayarak tek tek aç, uçlarını farklı yönlere bük. Aradaki boşluklar bu aşamada kapanır, süsle kapatmaya çalışma.</p>
<h3>2. Önce ışıkları dola</h3>
<p>Işıkları süslerden önce tak. Takmadan önce prize takıp hepsinin yandığını kontrol et. Kabloyu yalnızca dış uçlara değil, gövdeye doğru da geçirirsen ağaç içten aydınlanır ve daha dolgun görünür.</p>
<h3>3. Şerit ve zincirleri ekle</h3>
<p>Tepeden aşağı doğru, geniş kavislerle dola. Aralıkları aşağı indikçe biraz açmak daha doğal durur.</p>
<h3>4. Büyük süslerden başla</h3>
<p>Büyük topları önce ve ağaca eşit dağıtarak as. Bir kısmını dalların iç tarafına yerleştirmek derinlik verir. Ağır süsleri alt ve kalın dallara, hafifleri uçlara koy.</p>
<h3>5. Küçük süslerle boşlukları doldur</h3>
<p>Birkaç adım geri çekil, gözlerini kıs ve boş görünen yerleri bul. Küçük topları ve özel süsleri buralara as.</p>
<h3>6. Tepe süsünü en son tak</h3>
<p>Yıldız ya da başka bir tepe süsünü en sona bırak. Alt tarafa ağaç eteği ve hediyeleri koyunca ağaç tamamlanır.</p>

<h2>Kaç süs ve ne kadar ışık gerekir?</h2>
<p>Bu tamamen zevk işidir, ama başlangıç için yaklaşık değerler işini kolaylaştırır:</p>
<ul>
<li><strong>120 cm ağaç:</strong> yaklaşık 25-40 süs, 100-150 ampul</li>
<li><strong>150 cm ağaç:</strong> yaklaşık 40-60 süs, 150-250 ampul</li>
<li><strong>180 cm ağaç:</strong> yaklaşık 60-90 süs, 250-400 ampul</li>
</ul>
<p>Az süsle dolu bir görünüm için iki ya da üç renkte kal ve farklı boylarda top kullan.</p>

<h2>Renk seçimi</h2>
<ul>
<li><strong>Kırmızı ve altın:</strong> klasik ve sıcak görünür.</li>
<li><strong>Beyaz ve gümüş:</strong> karlı bir hava verir, sade evlere uyar.</li>
<li><strong>Pembe, mor ve mavi:</strong> daha eğlenceli ve modern durur.</li>
<li><strong>Doğal süsler:</strong> kozalak, kurutulmuş portakal dilimi ve tarçın çubuğu hem ucuz hem güzel kokuludur.</li>
</ul>

<h2>Güvenlik için dikkat et</h2>
<ul>
<li>Ağacı soba, ısıtıcı ve mumdan uzak tut.</li>
<li>Kablosu soyulmuş ya da ezilmiş ışıkları kullanma.</li>
<li>Evden çıkarken ve uyurken ışıkları kapat.</li>
<li>Evde küçük çocuk ya da kedi varsa cam süsleri alt dallara asma.</li>
</ul>

<h2>Yılbaşı ağacı ile Noel ağacı aynı şey mi?</h2>
<p>Görünüşleri aynıdır, kutlanan gün farklıdır. Noel, Hristiyanların Hz. İsa'nın doğumunu kutladığı dini bayramdır ve çoğu ülkede 25 Aralık'tadır. Yılbaşı ise 31 Aralık'ı 1 Ocak'a bağlayan gecede yeni takvim yılının kutlanmasıdır. Süslü ağaç geleneği Avrupa'da Noel ile yaygınlaşmıştır. Türkiye'de ise ağaç çoğunlukla yeni yıl kutlamasının süsü olarak kurulur, bu yüzden "yılbaşı ağacı" denir.</p>

<h2>Evde yer yoksa: online yılbaşı ağacı</h2>
<p>Yurtta kalıyorsan, evin küçükse ya da arkadaşların uzaktaysa ağacını internette de kurabilirsin. <a href="/yilbasi">HangiEasy Yılbaşı Ağacı</a> ücretsizdir ve şöyle çalışır:</p>
<ul>
<li>Ağacının rengini, tepe süsünü ve adını seçersin.</li>
<li>Linkini arkadaşlarına gönderirsin. Onlar üye olmadan bir süs seçip dilek asar.</li>
<li>Dilekler mühürlü kalır. 1 Ocak 2027 saat 00.00'da hepsini tek tek açarsın.</li>
<li>Dilek geldikçe ağacın büyür: ışıklar yanar, altına hediyeler gelir, kardan adam belirir.</li>
</ul>
<p>Arkadaşının ağacına ne yazacağını bilmiyorsan <a href="/blog/yilbasi-mesajlari-2027">yılbaşı mesajları</a> listemizden fikir alabilirsin.</p>

<h2>Sık sorulan sorular</h2>
<h3>Ağaç süslemeye yukarıdan mı aşağıdan mı başlanır?</h3>
<p>Işık ve şeritlerde yukarıdan aşağı inmek kolaydır. Toplarda önce büyükleri bütün ağaca dağıt, sonra boşlukları küçüklerle doldur.</p>
<h3>Önce ışık mı süs mü takılır?</h3>
<p>Önce ışık. Süslerden sonra kablo dolamak hem zordur hem süsleri düşürür.</p>
<h3>Online yılbaşı ağacı kurmak ücretli mi?</h3>
<p>Hayır, ücretsizdir. Ağaç kurmak için ücretsiz üyelik gerekir, dilek asmak için gerekmez.</p>""",
    ),
]
