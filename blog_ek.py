"""Arama trafiği için ek blog yazıları (uzun kuyruklu sorgular).

Sunucu açılışında eklenir; slug zaten varsa dokunulmaz, tekrar çalıştırmak güvenlidir.
"""

YAZILAR = [
    dict(
        slug='kim-milyoner-olmak-ister-tarzi-bilgi-yarismasi-taktikleri',
        baslik="Kim Milyoner Olmak İster Tarzı Bilgi Yarışmasında Kazanmanın 7 Taktiği",
        ozet="Jokerleri ne zaman kullanmalı, barajlarda nasıl düşünmeli, ne zaman çekilmeli? Bilgi yarışmalarında daha ileri gitmenin pratik yolları.",
        resim_url='/static/img/trophy.png',
        icerik="""<h2>Bilgi yarışması yalnızca bilgi ölçmez</h2>
<p>15 soruluk klasik bilgi yarışması formatında en çok elenilen yer, bilinmeyen sorular değil; aceleyle verilen cevaplar ve yanlış zamanda harcanan jokerlerdir. Aşağıdaki taktikler HangiEasy'deki <a href="/kim-he-coiner-olmak-ister">Kim HE-Coin'er Olmak İster?</a> yarışmasında da birebir işe yarar.</p>
<h3>1. İlk beş soruda joker harcama</h3>
<p>İlk sorular bilerek kolay seçilir. Burada joker kullanmak, 10. sorudan sonra en çok ihtiyaç duyacağın anda elini boş bırakır. Emin değilsen önce şıkları ele.</p>
<h3>2. Önce kesin yanlışları ele</h3>
<p>Dört şıktan ikisi çoğu zaman açıkça yanlıştır. Kalan iki şık arasında seçim yapmak, yarı yarıya jokerini harcamadan aynı etkiyi verir.</p>
<h3>3. Seyirci kolay sorularda güvenilirdir</h3>
<p>Seyirci jokeri orta zorluktaki sorularda çok isabetlidir; en zor sorularda ise oylar dağılır. Grafikte bir şık açık ara öndeyse güven, oylar birbirine yakınsa başka bir joker düşün.</p>
<h3>4. Telefonun "ne kadar eminim" cümlesini dinle</h3>
<p>Arkadaşın %90 eminim diyorsa büyük ihtimalle doğrudur; %50 civarındaysa tahmin yürütüyordur. Bu durumda cevabı kendi elemenle birleştir.</p>
<h3>5. Barajı geçince risk hesabı değişir</h3>
<p>5. soruyu geçtiğinde en kötü ihtimalle baraj ödülünü alırsın. Bu yüzden 6-9 arası sorularda daha cesur oynayabilirsin; 10. barajdan sonra ise her yanlış büyük kayıptır.</p>
<h3>6. Emin değilsen çekilmek de bir kazanmaktır</h3>
<p>11. sorudan sonra ödül her adımda ikiye katlanır ama yanlış cevap seni 32.000'e düşürür. İki şık arasında kaldıysan ve jokerin yoksa çekilmek çoğu zaman en kârlı karardır.</p>
<h3>7. Her gün bir yarışma oyna</h3>
<p>Soru bankası her yarışmada rastgele karıştığı için her gün oynamak genel kültürünü hızla geliştirir. Günün ilk yarışması üyelere HE-Coin de kazandırır.</p>
<p>Hazırsan <a href="/kim-he-coiner-olmak-ister">yarışmaya şimdi başla</a> ve sonucunu arkadaşlarınla paylaş.</p>""",
    ),
    dict(
        slug='gunluk-bulmaca-oyunlari-wordle-benzeri-turkce',
        baslik="Wordle Benzeri Türkçe Günlük Bulmaca Oyunları: Her Gün Yeni Bir Meydan Okuma",
        ozet="Günün futbolcusu, günün ülkesi ve dörtlü gruplar: herkesin aynı bulmacayı çözdüğü, sonucun emoji ızgarasıyla paylaşıldığı günlük oyunlar.",
        resim_url='/static/img/football_cover.png',
        icerik="""<h2>Neden herkes günlük bulmacalara bağlanıyor?</h2>
<p>Wordle'ın dünya çapında yayılmasının sırrı basitti: herkes aynı gün aynı bulmacayı çözer, sonucunu harfleri göstermeden renkli karelerle paylaşır. Bu küçük ritüel hem merak hem de arkadaşlar arasında tatlı bir rekabet yaratır.</p>
<h3>HangiEasy'deki günlük oyunlar</h3>
<ul>
<li><a href="/gunun-cevabi">Günün Futbolcusu</a>: kulüp geçmişine bakarak futbolcuyu en fazla 6 denemede bul.</li>
<li>Günün Ülkesi: her yanlış tahminde yeni bir ipucu açılır; bayrak, başkent, nüfus ve daha fazlası.</li>
<li>Dörtlü Gruplar: 16 kelimeyi ortak noktalarına göre dört gruba ayır; dört hata hakkın var.</li>
</ul>
<h3>Seri tutmak motivasyonu artırır</h3>
<p>Her gün en az bir bulmaca ya da test bitirdiğinde serin bir gün uzar. Profilindeki alev, gece yarısına kalan süreyi gösterir; serini kaybetmemek için kısa bir oyun yeter.</p>
<h3>Sonucunu spoiler vermeden paylaş</h3>
<p>Bulmacayı bitirdiğinde 🟩🟥⬛ karelerinden oluşan sonuç ızgaran hazırlanır. Arkadaşların cevabı görmeden kaç denemede bildiğini anlar ve aynı bulmacayı çözmeye gelir.</p>
<h3>Takıldıysan ipuçları sayfası</h3>
<p>Bugünün bulmacasında takıldıysan <a href="/gunun-cevabi">günün cevabı</a> sayfasında cevabı vermeden ipuçlarını görebilirsin; dünün cevabı ise ertesi gün açılır.</p>
<p>English speaker? The same puzzles are available as <a href="/en/daily-answers">Daily Footballer, Daily Country and Daily Groups</a>.</p>""",
    ),
    dict(
        slug='en-zor-bayrak-testi-dunya-bayraklarini-ezberleme',
        baslik="En Zor Bayrak Testi: Dünya Bayraklarını Kolayca Ezberlemenin Yolları",
        ozet="Birbirine benzeyen bayrakları ayırt etmenin ipuçları, renk ve sembol hileleri ve bayrak bilgini sınayabileceğin ücretsiz testler.",
        resim_url='/static/img/trophy.png',
        icerik="""<h2>Dünyada kaç bayrak var?</h2>
<p>Birleşmiş Milletler'e üye 193 ülkenin her birinin kendine ait bir bayrağı vardır. Bunların önemli bir kısmı aynı renkleri kullandığı için bayrak testleri, coğrafya oyunlarının en çok yanılan kategorisidir.</p>
<h3>Birbirine en çok karışan bayraklar</h3>
<ul>
<li><b>Çad ve Romanya:</b> neredeyse aynıdır; Çad'ın mavisi biraz daha koyudur.</li>
<li><b>Endonezya ve Monako:</b> kırmızı-beyaz yatay iki şerit; fark yalnızca en-boy oranındadır.</li>
<li><b>İrlanda ve Fildişi Sahili:</b> renkler aynı, sıra ters: İrlanda'da yeşil direk tarafındadır.</li>
<li><b>Avustralya ve Yeni Zelanda:</b> Yeni Zelanda'nın yıldızları kırmızıdır ve sayıca azdır.</li>
</ul>
<h3>Ezber için üç pratik yöntem</h3>
<p><b>Bölgelere ayır:</b> Pan-Afrika renkleri (yeşil, sarı, kırmızı), İskandinav haçı ve Pan-Arap renkleri (siyah, beyaz, yeşil, kırmızı) gibi aileleri birlikte çalış.</p>
<p><b>Sembole odaklan:</b> Kanada'nın akçaağaç yaprağı, Lübnan'ın sedir ağacı, Kıbrıs'ın ada haritası gibi tek bir ayırt edici öğe çoğu zaman yeter.</p>
<p><b>Süreli test çöz:</b> Zaman baskısı altında tekrar etmek, görsel hafızayı ezberden çok daha hızlı güçlendirir.</p>
<h3>Bilgini sına</h3>
<p>HangiEasy'deki Dünya Bayrakları Sınavı kolaydan zora 35 ülke içerir; her soruda 20 saniyen var. <a href="/">Testlere göz at</a> ya da her gün yeni bir ülkenin ipuçlarla sorulduğu Günün Ülkesi bulmacasını dene.</p>""",
    ),
]


def ekle(db, BlogMakale):
    mevcut = {m.slug for m in BlogMakale.query.with_entities(BlogMakale.slug).all()}
    eklenen = 0
    for y in YAZILAR:
        if y['slug'] in mevcut:
            continue
        db.session.add(BlogMakale(**y))
        eklenen += 1
    if eklenen:
        db.session.commit()
    return eklenen
