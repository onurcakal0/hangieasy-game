"""Az testi olan kategorilere eklenen 30 hazır test.

yeni_modlar.VARSAYILAN_TESTLER listesine eklenir (açılışta eksikse oluşturulur, içeriği değiştiyse güncellenir).
BOLUMLER, test_rehberleri.BOLUMLER ile birleşir (test sayfasındaki bilgi bölümleri).

Soru satırı biçimi:  soru | doğru cevap | yanlış | yanlış | yanlış | açıklama
Olay satırı biçimi:  yıl | emoji | olay
Emoji satırı biçimi: emojiler | cevap | açıklama
"""

TESTLER = []
BOLUMLER = {}


def _satirlar(metin, alan):
    satirlar = [[p.strip() for p in s.split('|')] for s in metin.strip().splitlines() if s.strip()]
    for s in satirlar:
        if len(s) != alan or not all(s):
            raise ValueError('Hatalı satır: %r' % (s,))
    return satirlar


def _ekle(mod, baslik, kategori, kapak, aciklama, icerik, bolum, paragraflar):
    TESTLER.append({'baslik': baslik, 'oyun_modu': mod, 'kategori': kategori, 'aciklama': aciklama,
                    'resim': '/static/img/modlar/yeni/%s.jpg' % kapak, 'icerik': icerik})
    BOLUMLER[baslik] = [(bolum, paragraflar)]


def _secmeli(baslik, kategori, kapak, aciklama, tanitim, sorular, bolum, paragraflar, sure=20):
    liste = [{'soru': s[0], 'dogru': s[1], 'secenekler': s[1:5], 'not': s[5]} for s in _satirlar(sorular, 6)]
    _ekle('coktan_secmeli', baslik, kategori, kapak, aciklama,
          {'sure': sure, 'sorular': liste, 'tanitim': tanitim}, bolum, paragraflar)


def _cizelge(baslik, kategori, kapak, aciklama, tanitim, olaylar, bolum, paragraflar):
    liste = [{'yil': int(o[0]), 'emoji': o[1], 'ad': o[2]} for o in _satirlar(olaylar, 3)]
    _ekle('zaman_cizelgesi', baslik, kategori, kapak, aciklama,
          {'can': 3, 'ogeler': liste, 'tanitim': tanitim}, bolum, paragraflar)


def _emoji(baslik, kategori, kapak, aciklama, tanitim, sorular, yedek, bolum, paragraflar):
    liste = [{'emoji': s[0], 'cevap': s[1], 'not': s[2]} for s in _satirlar(sorular, 3)]
    _ekle('emojiden_bil', baslik, kategori, kapak, aciklama,
          {'sorular': liste, 'yedek': yedek, 'tanitim': tanitim}, bolum, paragraflar)


def _kisilik(baslik, kapak, aciklama, tanitim, sonuclar, sorular, bolum, paragraflar):
    """sorular: soru | 1. sonucun cevabı | 2. | 3. | 4. (sonuclar sözlüğünün sırasıyla)"""
    anahtarlar = list(sonuclar)
    liste = [{'metin': s[0], 'secenekler': [{'metin': m, 'sonuc': k} for k, m in zip(anahtarlar, s[1:])]}
             for s in _satirlar(sorular, 5)]
    _ekle('kisilik_testi', baslik, 'Kişilik Testi', kapak, aciklama,
          {'sonuclar': {k: {'ad': v[0], 'emoji': v[1], 'aciklama': v[2]} for k, v in sonuclar.items()},
           'sorular': liste, 'tanitim': tanitim}, bolum, paragraflar)


# ---------------------------------------------------------------------------
# SPOR
# ---------------------------------------------------------------------------
_secmeli('Türk Futbol Tarihi: 10/10 Zor', 'Spor', 'turk_futbol',
         'Süper Lig, Avrupa geceleri ve millî takım: 10 soruda Türk futbolunun hafızası sınanıyor.',
         'Kulüplerin ve millî takımın unutulmaz anlarından seçilmiş, taraftar hafızası isteyen 10 soru.', '''
Hakan Şükür 2002 Dünya Kupası üçüncülük maçında golünü kaçıncı saniyede attı? | 11. saniye | 25. saniye | 38. saniye | 52. saniye | Güney Kore'ye atılan bu gol, Dünya Kupası tarihinin en hızlı golüdür.
Galatasaray 2000 UEFA Kupası'nı hangi şehirde kaldırdı? | Kopenhag | Monako | Rotterdam | Lizbon | Arsenal'i penaltılarda 4-1 yendi.
Galatasaray'ın 2000 Süper Kupa finalinde Real Madrid'e attığı iki golün sahibi kim? | Mário Jardel | Hakan Şükür | Gheorghe Hagi | Ümit Davala | İkinci gol altın goldü ve maçı 2-1 bitirdi.
Beşiktaş hangi sezonda ligi hiç yenilmeden şampiyon bitirdi? | 1991-92 | 1989-90 | 1994-95 | 2002-03 | Takımın başında İngiliz teknik direktör Gordon Milne vardı.
Bursaspor 2009-10 sezonunda şampiyon olurken takımı kim çalıştırıyordu? | Ertuğrul Sağlam | Samet Aybaba | Bülent Korkmaz | Hikmet Karaman | Bursaspor, şampiyon olan beşinci kulüp oldu.
Süper Lig'de bir sezonda 39 gol atarak rekor kıran futbolcu kim? | Tanju Çolak | Metin Oktay | Hakan Şükür | Mario Gomez | Rekor 1987-88 sezonunda Galatasaray formasıyla geldi.
Euro 2008 çeyrek finalinde Hırvatistan'a 120+2. dakikada golü kim attı? | Semih Şentürk | Nihat Kahveci | Arda Turan | Tuncay Şanlı | Maç 1-1 bitti, Türkiye penaltılarla yarı finale çıktı.
2002 Dünya Kupası çeyrek finalinde Senegal'e altın golü kim attı? | İlhan Mansız | Hasan Şaş | Ümit Davala | Emre Belözoğlu | Gol 94. dakikada geldi ve Türkiye yarı finale yükseldi.
Fenerbahçe 2007-08 Şampiyonlar Ligi'nde son 16 turunda kimi eledi? | Sevilla | Chelsea | Inter | PSV Eindhoven | Sevilla'yı deplasmanda penaltılarla eledi; çeyrek finalde Chelsea'ye elendi.
Trabzonspor ilk lig şampiyonluğunu hangi sezonda kazandı? | 1975-76 | 1971-72 | 1979-80 | 1983-84 | Şampiyonluğu İstanbul dışına götüren ilk takım oldu.
''', 'Türk futbolunun dönüm noktaları', [
             "Türk futbolunun en parlak dönemi 2000'lerin başıdır. Galatasaray 2000'de UEFA Kupası'nı ve Süper Kupa'yı kazandı, millî takım da iki yıl sonra Dünya Kupası üçüncüsü oldu.",
             "Ligde şampiyonluk uzun süre İstanbul'da kaldı. Trabzonspor 1976'da bu düzeni bozdu; Bursaspor 2010'da, Başakşehir 2020'de şampiyonlar listesine katıldı."])


# ---------------------------------------------------------------------------
# ARABA & MOTOR SPORLARI
# ---------------------------------------------------------------------------
ARABA = 'Araba & Motor Sporları'

_secmeli('Araba Markaları Hangi Ülkeden?', ARABA, 'araba_marka',
         'Volvo, Škoda, Dacia, BYD... 12 otomobil markasının doğduğu ülkeyi bulabilir misin?',
         'Yolda her gün gördüğün markaların nerede doğduğunu biliyor musun? Bu testte 12 otomobil markasının '
         'kurulduğu ülkeyi soruyoruz. Markanın bugünkü sahibi değil, kökeni önemli.', '''
Volvo hangi ülkenin otomobil markasıdır? | İsveç | Norveç | Almanya | Finlandiya | Volvo ilk otomobilini 1927'de Göteborg'da üretti. Otomobil bölümü 2010'dan beri Çinli Geely'ye ait, ama merkezi hâlâ İsveç'te.
Škoda hangi ülkenin otomobil markasıdır? | Çekya | Polonya | Macaristan | Avusturya | Marka, 1895'te Mladá Boleslav'da kurulan Laurin & Klement firmasının devamıdır. Bugün Volkswagen Grubu'na bağlıdır.
Dacia hangi ülkenin otomobil markasıdır? | Romanya | Bulgaristan | Fransa | Sırbistan | Adını, bugünkü Romanya topraklarında yer alan antik Daçya bölgesinden alır. 1999'dan beri Renault Grubu'nun parçasıdır.
SEAT hangi ülkenin otomobil markasıdır? | İspanya | İtalya | Portekiz | Fransa | 1950'de kurulan SEAT'ın modellerinin çoğu adını İspanya'daki yerlerden alır: Ibiza, Leon, Toledo gibi.
Hyundai hangi ülkenin otomobil markasıdır? | Güney Kore | Japonya | Çin | Tayvan | Hyundai Motor 1967'de Seul'de kuruldu. Markanın İzmit'te de fabrikası vardır.
Peugeot hangi ülkenin otomobil markasıdır? | Fransa | Belçika | İtalya | İsviçre | Peugeot ailesi otomobilden önce testere ve kahve değirmeni üretiyordu; markanın aslan logosu o dönemden kalmadır.
Alfa Romeo hangi ülkenin otomobil markasıdır? | İtalya | İspanya | Fransa | Romanya | 1910'da Milano'da kuruldu. Logosundaki haç ve yılan figürü Milano'nun tarihî sembolleridir.
Jaguar hangi ülkede kurulmuş bir otomobil markasıdır? | İngiltere | ABD | Almanya | Hindistan | Marka İngiltere'de doğdu; 2008'den beri Hint Tata Motors'un sahibi olduğu Jaguar Land Rover'ın parçasıdır.
Subaru hangi ülkenin otomobil markasıdır? | Japonya | Güney Kore | Çin | Malezya | Subaru, Ülker (Pleiades) yıldız kümesinin Japonca adıdır; logodaki yıldızlar da bu kümeyi gösterir.
Tata hangi ülkenin otomobil markasıdır? | Hindistan | Pakistan | Endonezya | İran | Tata Motors'un merkezi Mumbai'dedir ve ağır ticari araçlarda da büyük bir üreticidir.
BYD hangi ülkenin otomobil markasıdır? | Çin | Japonya | Güney Kore | Singapur | Shenzhen merkezli BYD, otomobilden önce şarj edilebilir pil üreterek büyüdü.
Cadillac hangi ülkenin otomobil markasıdır? | ABD | Kanada | Fransa | İngiltere | 1902'de Detroit'te kuruldu. Adını, Detroit'in kurucusu Fransız kâşif Antoine de la Mothe Cadillac'tan alır.
''', 'Marka kökeni ile marka sahibi neden farklı?', [
    'Otomobil dünyasında bir markanın doğduğu ülke ile bugün bağlı olduğu şirketin ülkesi çoğu zaman aynı değildir. '
    'İsveçli Volvo Cars Çinli Geely\'ye, İngiliz Jaguar Hint Tata Motors\'a, Çek Škoda ve İspanyol SEAT ise Alman '
    'Volkswagen Grubu\'na bağlıdır. Bu testte her zaman markanın kurulduğu ülkeyi soruyoruz.',
    'Emin olmadığın markalarda isme bakmak işe yarar. Dacia antik bir bölgenin, SEAT modelleri İspanyol şehirlerinin, '
    'Subaru ise bir yıldız kümesinin Japonca adını taşır. Türkiye\'nin elektrikli otomobil markası Togg\'un adı da '
    '"Türkiye\'nin Otomobili Girişim Grubu" ifadesinin kısaltmasıdır.'])

_secmeli('Otomobil Bilgisi Testi: Kaputun Altı', ARABA, 'araba_bilgi',
         'ABS ne işe yarar, turbo gücünü nereden alır? Arabaların nasıl çalıştığını ne kadar biliyorsun?',
         'Araba kullanmak ayrı, arabanın nasıl çalıştığını bilmek ayrı. Bu test motor, fren, lastik ve güvenlik '
         'sistemleri hakkında 12 temel soru içeriyor. Teknik eğitim gerekmiyor; cevapların altında kısa açıklamalar var.', '''
ABS fren sistemi ne işe yarar? | Sert frende tekerleklerin kilitlenmesini önler | Fren balatasını soğutur | Yokuşta aracı sabit tutar | Lastik basıncını ayarlar | Kilitlenmeyen tekerlek yön değiştirebilir; bu yüzden ABS'li araçta sert fren yaparken direksiyonla engelden kaçabilirsin.
Turbo, havayı sıkıştırmak için gereken enerjiyi nereden alır? | Egzoz gazlarından | Aküden | Fren sisteminden | Klima kompresöründen | Egzoz gazı bir türbini döndürür, türbin de motora daha fazla hava basar.
Dizel motorda yakıt nasıl ateşlenir? | Sıkıştırılan havanın ısısıyla | Buji kıvılcımıyla | Akü akımıyla | Egzoz ısısıyla | Dizel motorda ateşleme bujisi yoktur. Kızdırma bujisi yalnızca soğuk çalıştırmaya yardım eder.
Dört zamanlı bir motorda zamanların doğru sırası hangisidir? | Emme, sıkıştırma, ateşleme, egzoz | Sıkıştırma, emme, egzoz, ateşleme | Emme, ateşleme, sıkıştırma, egzoz | Egzoz, sıkıştırma, emme, ateşleme | Bu dört adım, krank milinin iki tam turunda tamamlanır.
Diferansiyelin temel görevi nedir? | Virajda tekerleklerin farklı hızda dönmesini sağlamak | Vites geçişini yumuşatmak | Motoru soğutmak | Yakıtı motora püskürtmek | Virajda dıştaki tekerlek daha uzun yol alır, bu yüzden içtekinden hızlı dönmesi gerekir.
205/55 R16 yazan bir lastikte 16 neyi gösterir? | Jant çapını (inç) | Lastik genişliğini (santimetre) | Üretim yılını | Önerilen hava basıncını | 205 milimetre cinsinden genişlik, 55 ise yanak yüksekliğinin genişliğe oranıdır (yüzde).
Motor çalışırken aküyü şarj eden parça hangisidir? | Alternatör | Marş motoru | Radyatör | Karbüratör | Marş motoru aküden enerji alıp motoru ilk kez döndürür; alternatör ise harcanan enerjiyi geri doldurur.
Katalitik konvertör ne yapar? | Egzozdaki zararlı gazları azaltır | Motor sesini kısar | Yakıtı ısıtır | Motor yağını süzer | Karbonmonoksit ve azot oksit gibi gazları daha az zararlı maddelere çevirir. Sesi azaltan parça susturucudur.
Elektrikli ve hibrit araçlardaki rejeneratif frenleme nedir? | Yavaşlarken enerjiyi bataryaya geri kazandırmak | Frenleri otomatik değiştirmek | Fren mesafesini ekranda göstermek | Frene basınca motoru kapatmak | Elektrik motoru yavaşlama sırasında jeneratör gibi çalışır; balatalar da daha az aşınır.
ESP (elektronik denge programı) hangi durumda devreye girer? | Araç savrulmaya başladığında | Yakıt azaldığında | Araç park edildiğinde | Motor ısındığında | Sistem tekerlekleri ayrı ayrı frenleyerek aracı sürücünün istediği yöne döndürmeye çalışır.
Suda kızaklama (aquaplaning) ne demektir? | Lastiğin su tabakası üzerinde yol tutuşunu kaybetmesi | Motora su kaçması | Frenlerin buz tutması | Camların buğulanması | Lastik dişleri suyu boşaltamadığında olur. Yavaşlamak ve diş derinliğini kontrol etmek riski azaltır.
Motor yağının asıl görevi nedir? | Hareketli parçalar arasındaki sürtünmeyi azaltmak | Yakıtın yanmasını hızlandırmak | Camları temizlemek | Lastikleri yumuşatmak | Yağ aynı zamanda ısının taşınmasına ve metal parçacıkların filtreye gitmesine yardım eder.
''', 'Güvenlik sistemlerini karıştırma', [
    'ABS ve ESP sık karıştırılır. ABS fren sırasında tekerleğin kilitlenmesini önler; ESP ise araç savrulduğunda '
    'tekerlekleri ayrı ayrı frenleyip dengeyi geri kazandırmaya çalışır. İkisi de fizik kurallarını değiştirmez: '
    'ıslak ve buzlu yolda takip mesafesini artırmak hâlâ en etkili önlemdir.',
    'Lastik üzerindeki kodları okumak da pratik bir beceridir. 205/55 R16 ölçüsünde ilk sayı milimetre cinsinden '
    'genişlik, ikinci sayı yanak oranı, son sayı inç cinsinden jant çapıdır. Bu test genel bilgi amaçlıdır; aracının '
    'bakımı için üreticinin kullanım kılavuzunu esas al.'], sure=25)

_cizelge('Otomobil Tarihi Zaman Çizelgesi', ARABA, 'araba_tarih',
         'İlk otomobilden Togg\'a: otomobil tarihinin önemli anlarını doğru sıraya koyabilir misin?',
         'Karl Benz\'in üç tekerlekli aracından elektrikli otomobillere uzanan yaklaşık 140 yıllık bir yolculuk. Her '
         'turda yeni bir olay kartı çekip çizelgede doğru yere yerleştiriyorsun. Üç hata hakkın var.', '''
1886 | 🛞 | Karl Benz ilk otomobilinin patentini aldı
1903 | 🏢 | Ford Motor Company kuruldu
1908 | 🚗 | Ford Model T tanıtıldı
1913 | 🏭 | Ford hareketli montaj hattına geçti
1927 | 🇸🇪 | Volvo ilk otomobilini üretti
1947 | 🐎 | Ferrari adını taşıyan ilk otomobil üretildi
1950 | 🏁 | Formula 1 Dünya Şampiyonası başladı
1959 | 💺 | Volvo üç noktalı emniyet kemerini tanıttı
1961 | 🇹🇷 | Devrim otomobili Eskişehir'de yapıldı
1966 | 🦌 | Anadol'un üretimine başlandı
1974 | ⛳ | İlk Volkswagen Golf üretildi
1997 | 🔋 | Toyota Prius Japonya'da satışa çıktı
2003 | ⚡ | Tesla kuruldu
2023 | 🚙 | Togg T10X'in ilk teslimatları yapıldı
''', 'Atölyeden montaj hattına, benzinden elektriğe', [
    'Otomobilin tarihi genellikle Karl Benz\'in 1886\'da patentini aldığı üç tekerlekli araçla başlatılır. Otomobili '
    'geniş kitlelere ulaştıran ise Ford Model T oldu: 1913\'te kurulan hareketli montaj hattı, bir şasinin montaj '
    'süresini yaklaşık 12 saatten bir buçuk saate indirdi.',
    'Türkiye\'nin hikâyesinde iki isim öne çıkar. Devrim, 1961\'de Eskişehir\'deki demiryolu fabrikasında yaklaşık dört '
    'buçuk ayda yapıldı ama seri üretime geçmedi. 1966\'da üretilmeye başlanan fiberglas gövdeli Anadol ise yollarda '
    'yıllarca görüldü. Kart yerleştirirken 1950 (Formula 1) ve 1997 (Prius) yıllarını çapa olarak kullanabilirsin.'])

_secmeli('Motor Sporları Testi: F1, MotoGP ve Ralli', ARABA, 'motor_sporlari',
         'Bayraklar, efsane pilotlar, ünlü pistler: motor sporlarında ne kadar iyisin?',
         'Formula 1\'den MotoGP\'ye, Le Mans\'tan Dakar\'a 12 soruluk bir motor sporları testi. Türk motosikletçilerin '
         'başarıları da soruların arasında.', '''
Le Mans 24 Saat yarışı hangi ülkede yapılır? | Fransa | Belçika | İtalya | Almanya | 1923'ten beri düzenlenen yarışta her aracı dönüşümlü olarak birden fazla pilot kullanır.
Formula 1'de İstanbul Park'taki ilk yarış hangi yıl yapıldı? | 2005 | 1999 | 2002 | 2010 | İlk Türkiye Grand Prix'sini McLaren pilotu Kimi Räikkönen kazandı.
Toprak Razgatlıoğlu ilk Dünya Superbike şampiyonluğunu hangi yıl kazandı? | 2021 | 2015 | 2018 | 2019 | Yamaha ile şampiyon olan Razgatlıoğlu, bu seride dünya şampiyonu olan ilk Türk sporcudur.
Kenan Sofuoğlu beş dünya şampiyonluğunu hangi seride kazandı? | Dünya Supersport | MotoGP | Dünya Ralli Şampiyonası | Motokros | Sofuoğlu 2007, 2010, 2012, 2015 ve 2016 yıllarında şampiyon oldu.
Yarışın bittiğini gösteren bayrak hangisidir? | Siyah beyaz damalı | Kırmızı | Sarı | Mavi | Damalı bayrak hem Formula 1'de hem de birçok başka seride bitişi gösterir.
Formula 1'de bir pilota sallanan mavi bayrak ne anlama gelir? | Arkandan gelen hızlı araca yol ver | Yarış durduruldu | Pist ıslak | Pit yolu kapalı | Yarışta mavi bayrak, tur bindirilmek üzere olan pilota gösterilir.
Michael Schumacher kaç kez Formula 1 dünya şampiyonu oldu? | 7 | 5 | 6 | 8 | İki kez Benetton, beş kez Ferrari ile kazandı. Lewis Hamilton 2020'de bu sayıya ulaştı.
Valentino Rossi kariyeri boyunca hangi numarayla özdeşleşti? | 46 | 27 | 93 | 7 | Rossi bu numarayı babası Graziano Rossi'nin yarış numarasından esinlenerek seçti. 93, Marc Márquez'in numarasıdır.
Dakar Rallisi 2020'den beri hangi ülkede düzenleniyor? | Suudi Arabistan | Senegal | Arjantin | Fas | Yarış başlangıçta Paris'ten Senegal'in başkenti Dakar'a gidiyordu; 2009-2019 arasında Güney Amerika'da yapıldı.
WRC kısaltması hangi spor dalının dünya şampiyonasıdır? | Ralli | Karting | Drag yarışı | Kamyon yarışı | World Rally Championship'in kısaltmasıdır. Fransız Sébastien Loeb bu seride dokuz şampiyonluk kazandı.
Sokaklarda yapılan Monaco Grand Prix'si nerede koşulur? | Monte Carlo | Nice | Cannes | Marsilya | Dar sokak pistinde geçiş yapmak çok zor olduğu için sıralama turları burada ayrı bir önem taşır.
Pole pozisyonu ne demektir? | Yarışa ilk sıradan başlamak | En hızlı turu atmak | Yarışı lider bitirmek | Pit stopu ilk yapmak | Pole pozisyonu genellikle sıralama turlarında en iyi dereceyi yapan pilota verilir.
''', 'Motor sporlarının farklı dünyaları', [
    'Motor sporları tek bir yarış türünden ibaret değildir. Formula 1\'de tek kişilik açık tekerlekli araçlar pistte, '
    'rallide ise üretim modellerinden geliştirilen otomobiller trafiğe kapatılmış yollarda zamana karşı yarışır. Le Mans '
    'gibi dayanıklılık yarışlarında amaç, belirlenen sürede en uzun mesafeyi kat etmektir.',
    'Türkiye\'nin en büyük başarıları iki tekerlek üzerinde geldi: Kenan Sofuoğlu Dünya Supersport\'ta beş kez şampiyon '
    'oldu, Toprak Razgatlıoğlu ise Dünya Superbike şampiyonluğunu kazanan ilk Türk sporcu oldu. Formula 1 hakkında daha '
    'zor sorular için <a href="/oyun/20">Formula 1 Dehası mısın?</a> testini deneyebilirsin.'])

# ---------------------------------------------------------------------------
# TARİH
# ---------------------------------------------------------------------------
_secmeli('Osmanlı Tarihi Testi', 'Tarih', 'osmanli',
         'Kuruluştan son padişaha: 12 soruda Osmanlı tarihini ne kadar biliyorsun?',
         'Altı yüzyılı aşan Osmanlı tarihinden 12 soru: savaşlar, antlaşmalar, padişahlar ve mimari. Her cevabın altında '
         'olayı bağlamına oturtan kısa bir açıklama var.', '''
Osmanlı Beyliği'nin kurucusu kimdir? | Osman Bey | Ertuğrul Bey | Orhan Bey | I. Murad | Devlet adını Osman Bey'den alır. Kuruluş için geleneksel olarak 1299 yılı kabul edilir.
1402 Ankara Savaşı'nda Yıldırım Bayezid'i kim yendi? | Timur | Şah İsmail | Uzun Hasan | Cengiz Han | Yenilginin ardından Fetret Devri başladı ve şehzadeler 1413'e kadar taht için mücadele etti.
İstanbul'u 1453'te fetheden padişah kimdir? | II. Mehmed | II. Murad | II. Bayezid | I. Selim | II. Mehmed, fetihten sonra Fatih unvanıyla anıldı ve şehri başkent yaptı.
1514 Çaldıran Savaşı Osmanlılar ile hangi devlet arasında yapıldı? | Safeviler | Memlükler | Akkoyunlular | Venedik | Yavuz Sultan Selim, Şah İsmail'i yendi. Memlüklere karşı kazandığı savaşlar ise Mercidabık ve Ridaniye'dir.
Osmanlı tahtında en uzun kalan padişah kimdir? | I. Süleyman (Kanuni) | II. Abdülhamid | IV. Mehmed | Fatih Sultan Mehmed | Kanuni 1520'den 1566'ya kadar yaklaşık 46 yıl hüküm sürdü.
1538 Preveze Deniz Zaferi'ni kazanan Osmanlı denizcisi kimdir? | Barbaros Hayreddin Paşa | Turgut Reis | Piri Reis | Kılıç Ali Paşa | Andrea Doria komutasındaki Haçlı donanması yenildi. Zaferin yıl dönümü 27 Eylül, Deniz Kuvvetleri Günü olarak kutlanır.
Mimar Sinan'ın "ustalık eserim" dediği aktarılan yapı hangisidir? | Selimiye Camii | Süleymaniye Camii | Şehzade Camii | Sultanahmet Camii | Edirne'deki Selimiye, 2011'de UNESCO Dünya Mirası Listesi'ne girdi. Çıraklık eseri Şehzade, kalfalık eseri Süleymaniye olarak anılır.
Osmanlı'nın ilk büyük toprak kayıplarını kabul ettiği 1699 tarihli antlaşma hangisidir? | Karlofça | Küçük Kaynarca | Pasarofça | Kasr-ı Şirin | II. Viyana Kuşatması'nın ardından gelen uzun savaşları bitirdi ve Gerileme Dönemi'nin başlangıcı sayılır.
İbrahim Müteferrika'nın matbaası hangi dönemde kuruldu? | Lale Devri | Tanzimat Dönemi | Fetret Devri | II. Meşrutiyet Dönemi | Matbaa 1727'de izin aldı; ilk basılan kitap 1729 tarihli Vankulu Lügati oldu.
Yeniçeri Ocağı'nı 1826'da kaldıran padişah kimdir? | II. Mahmud | III. Selim | I. Abdülhamid | Abdülaziz | Olay Vaka-i Hayriye olarak anılır. III. Selim daha önce Nizam-ı Cedid ordusunu kurmuştu.
Tanzimat Fermanı 1839'da hangi padişah döneminde ilan edildi? | Abdülmecid | II. Mahmud | Abdülaziz | II. Abdülhamid | Fermanı Gülhane'de Mustafa Reşid Paşa okudu; bu yüzden Gülhane Hatt-ı Hümayunu da denir.
Son Osmanlı padişahı kimdir? | VI. Mehmed (Vahdettin) | V. Mehmed (Reşad) | II. Abdülhamid | V. Murad | Saltanat 1 Kasım 1922'de kaldırıldı. Abdülmecid Efendi ise padişah değil, son halifedir.
''', 'Osmanlı tarihini dönemlere ayırmak', [
    'Okul kitaplarında Osmanlı tarihi genellikle beş döneme ayrılır: Kuruluş (1299-1453), Yükselme (1453-1579), '
    'Duraklama (1579-1699), Gerileme (1699-1792) ve Dağılma (1792-1922). Dönemlerin sınırlarını oluşturan olayları '
    'bilmek, tek tek tarih ezberlemekten daha kullanışlıdır. Tarihçilerin bir bölümü bu ayrımı fazla basit bulur, ama '
    'sınavlarda ve bilgi yarışmalarında hâlâ en yaygın çerçeve budur.',
    'En sık karıştırılan konu aynı adı taşıyan hükümdarlardır. Birinci Murad ile İkinci Murad, Abdülmecid ile son halife '
    'Abdülmecid Efendi farklı kişilerdir. Olayları sıralamayı denemek istersen '
    '<a href="/oyun/62">Türkiye Tarihi Zaman Çizelgesi</a> iyi bir devam testi.'])

_secmeli('Antik Uygarlıklar Testi', 'Tarih', 'antik',
         'Hititler, Sümerler, İnkalar, Mısır: 12 soruda eski dünyanın izini sür.',
         'Anadolu\'dan And Dağları\'na uzanan 12 soruluk bir yolculuk. Soruların yarısından fazlası bugünkü Türkiye '
         'topraklarında yaşamış uygarlıklar ve burada bulunan yerleşimlerle ilgili.', '''
Hitit İmparatorluğu'nun başkenti neresiydi? | Hattuşa | Gordion | Sardes | Truva | Hattuşa'nın kalıntıları Çorum'un Boğazkale ilçesindedir ve UNESCO Dünya Mirası Listesi'ndedir.
Kadeş Antlaşması hangi iki devlet arasında yapıldı? | Hititler ve Mısır | Sümerler ve Akadlar | Lidyalılar ve Persler | Frigler ve Asurlular | MÖ 13. yüzyıla ait antlaşma, metni günümüze ulaşan en eski barış antlaşmalarından biridir.
Çivi yazısını geliştiren uygarlık hangisidir? | Sümerler | Fenikeliler | Mısırlılar | Romalılar | Yazı, Mezopotamya'da MÖ 4. binyılın sonlarında kayıt tutmak için ortaya çıktı.
Göbeklitepe hangi ilimizdedir? | Şanlıurfa | Diyarbakır | Mardin | Gaziantep | Anıtsal taş yapıları MÖ 10. binyıla tarihlenir; bu, Stonehenge'den binlerce yıl daha eskidir.
Neolitik yerleşim Çatalhöyük hangi ilimizdedir? | Konya | Aksaray | Kayseri | Karaman | Evlere çatıdaki açıklıktan girilen bu yerleşim 2012'de UNESCO Dünya Mirası Listesi'ne alındı.
Tarihte ilk madenî parayı bastığı kabul edilen uygarlık hangisidir? | Lidyalılar | Frigler | Urartular | İyonyalılar | MÖ 7. yüzyıla ait ilk sikkeler, altın ve gümüş karışımı elektrumdan yapılıyordu.
Dünyanın yedi harikasından Artemis Tapınağı hangi antik kentteydi? | Efes | Bergama | Milet | Halikarnas | Efes, İzmir'in Selçuk ilçesindedir. Halikarnas'ta (Bodrum) ise bir başka harika, Mausoleum vardı.
Machu Picchu'yu hangi uygarlık inşa etti? | İnkalar | Aztekler | Mayalar | Olmekler | Kent 15. yüzyılda bugünkü Peru'da, yaklaşık 2.400 metre yükseklikte kuruldu.
Atina'daki Parthenon Tapınağı hangi tanrıçaya adanmıştı? | Athena | Hera | Afrodit | Demeter | Tapınak MÖ 5. yüzyılda, Perikles döneminde yapıldı.
Gize'deki Büyük Piramit hangi firavun için yapıldı? | Keops (Khufu) | Tutankhamun | II. Ramses | Kefren | Yedi harikadan günümüze ulaşan tek yapıdır. Kefren'in piramidi hemen yanındadır.
Gordion hangi uygarlığın başkentiydi? | Frigler | Lidyalılar | Hititler | Urartular | Ankara'nın Polatlı ilçesindeki kent, Kral Midas ve Gordion düğümü efsaneleriyle ünlüdür.
Ünlü yasalarıyla tanınan Hammurabi hangi devletin kralıydı? | Babil | Asur | Mısır | Pers | MÖ 18. yüzyıla ait yasaların yazılı olduğu dikili taş bugün Paris'teki Louvre Müzesi'ndedir.
''', 'Anadolu\'nun başkentleri', [
    'Anadolu\'da kurulan uygarlıkları başkentleriyle eşleştirmek, bu konudaki soruların büyük bölümünü çözer: '
    'Hititlerin Hattuşa (Çorum), Friglerin Gordion (Ankara), Lidyalıların Sardes (Manisa), Urartuların Tuşpa (Van). '
    'Her birinin akılda kalan bir özelliği de vardır: Hititler antlaşmalarıyla, Lidyalılar parayla, Frigler Kral '
    'Midas\'la, Urartular kaleleri ve sulama kanallarıyla bilinir.',
    'Milattan önceki tarihlerde sayı büyüdükçe geriye gidildiğini unutma: MÖ 3000, MÖ 1200\'den daha eskidir. Bu yüzden '
    'MÖ 10. binyıla uzanan Göbeklitepe, Mısır piramitlerinden yaklaşık yedi bin yıl daha eskidir.'])

_cizelge('Dünya Tarihi Zaman Çizelgesi', 'Tarih', 'dunya_tarih',
         'Magna Carta mı önce, Kolomb mu? Dünya tarihinin dönüm noktalarını sıraya diz.',
         'Batı Roma\'nın yıkılışından euroya kadar dünya tarihinin 17 dönüm noktası. Kartları doğru aralığa yerleştir; '
         'her doğru yerleştirme çizelgeyi uzatır ve sonraki kartı zorlaştırır.', '''
476 | 🏛️ | Batı Roma İmparatorluğu yıkıldı
1215 | 📜 | İngiltere'de Magna Carta kabul edildi
1492 | ⛵ | Kolomb Amerika'ya ulaştı
1517 | ⛪ | Luther 95 Tez'ini yayımladı
1776 | 🗽 | ABD bağımsızlığını ilan etti
1789 | 🥖 | Fransız Devrimi başladı
1804 | 👑 | Napolyon imparator oldu
1869 | 🚢 | Süveyş Kanalı açıldı
1912 | 🧊 | Titanik battı
1914 | ⚔️ | Birinci Dünya Savaşı başladı
1917 | 🚩 | Rusya'da Ekim Devrimi yaşandı
1929 | 📉 | Büyük Buhran başladı
1939 | 💣 | İkinci Dünya Savaşı başladı
1945 | 🕊️ | Birleşmiş Milletler kuruldu
1961 | 🧱 | Berlin Duvarı inşa edildi
1989 | 🔨 | Berlin Duvarı yıkıldı
2002 | 💶 | Euro banknotları kullanıma girdi
''', 'Neden sonuç ilişkisiyle sıralamak', [
    'Tarihleri ezberlemek yerine olayları birbirine bağlamak daha kolaydır. Amerikan Bağımsızlık Bildirgesi Fransız '
    'Devrimi\'nden önce gelir; Fransa\'nın Amerikan savaşına verdiği destek ülkenin borçlarını artırmış ve devrimin yolunu '
    'açan krizlerden biri olmuştur. Napolyon da devrimin ortaya çıkardığı düzenin içinden yükselmiştir.',
    '20. yüzyıl kartları birbirine çok yakındır. Titanik, Birinci Dünya Savaşı\'ndan iki yıl önce battı. Ekim Devrimi savaş '
    'sürerken gerçekleşti. Büyük Buhran iki savaşın arasında, Birleşmiş Milletler ise ikincisinin hemen sonunda yer alır. '
    'Yöntemin ayrıntıları <a href="/blog/zaman-cizelgesi-oyunu-tarihleri-dogru-siralama">zaman çizelgesi rehberimizde</a>.'])

_secmeli('Kurtuluş Savaşı ve Cumhuriyet Testi', 'Tarih', 'kurtulus',
         'Samsun\'dan Harf Devrimi\'ne: Millî Mücadele ve Cumhuriyet\'in ilk yılları hakkında 12 soru.',
         'Bu test Millî Mücadele\'nin önemli adımlarını ve Cumhuriyet\'in ilk yıllarındaki değişimleri kapsıyor. '
         'Ortaokul ve lise tarih derslerini hatırlamak için de kullanabilirsin.', '''
Mustafa Kemal Paşa Samsun'a hangi tarihte çıktı? | 19 Mayıs 1919 | 23 Nisan 1920 | 30 Ağustos 1922 | 15 Mayıs 1919 | 19 Mayıs bugün Atatürk'ü Anma, Gençlik ve Spor Bayramı'dır. 15 Mayıs 1919 ise İzmir'in işgal edildiği tarihtir.
"Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır" ifadesi hangi belgede yer alır? | Amasya Genelgesi | Misak-ı Millî | Lozan Antlaşması | Kanun-i Esasi | Haziran 1919 tarihli genelge, Millî Mücadele'nin amacını ve yöntemini ortaya koydu.
Eylül 1919'da toplanan ve ulusal cemiyetleri tek çatı altında birleştiren kongre hangisidir? | Sivas Kongresi | Erzurum Kongresi | Balıkesir Kongresi | Alaşehir Kongresi | Cemiyetler, Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti adıyla birleşti. Erzurum Kongresi iki ay önce toplanmıştı.
Türkiye Büyük Millet Meclisi hangi tarihte açıldı? | 23 Nisan 1920 | 29 Ekim 1923 | 13 Ekim 1923 | 20 Ocak 1921 | 20 Ocak 1921 ilk anayasanın (Teşkilât-ı Esasiye) kabul edildiği tarihtir.
İstiklal Marşı'nın sözlerini kim yazdı? | Mehmet Akif Ersoy | Namık Kemal | Ziya Gökalp | Tevfik Fikret | Marş 12 Mart 1921'de kabul edildi. Bugünkü bestesi Osman Zeki Üngör'e aittir.
Mustafa Kemal Paşa'ya hangi savaştan sonra gazi unvanı ve mareşal rütbesi verildi? | Sakarya Meydan Muharebesi | I. İnönü Muharebesi | II. İnönü Muharebesi | Çanakkale Savaşı | Savaş 22 gün 22 gece sürdü; unvan Eylül 1921'de Meclis tarafından verildi.
Büyük Taarruz hangi tarihte başladı? | 26 Ağustos 1922 | 9 Eylül 1922 | 30 Ağustos 1922 | 11 Ekim 1922 | 30 Ağustos'ta Başkomutanlık Meydan Muharebesi kazanıldı, 9 Eylül'de İzmir kurtuldu.
Savaşın silahlı bölümünü bitiren Ekim 1922 tarihli ateşkes hangisidir? | Mudanya | Mondros | Moskova | Gümrü | Mudanya ile Doğu Trakya savaşılmadan geri alındı. Mondros ise 1918'deki Birinci Dünya Savaşı ateşkesidir.
Lozan görüşmelerinde Türk heyetine kim başkanlık etti? | İsmet Paşa | Kâzım Karabekir | Rauf Bey | Fevzi Paşa | Lozan Barış Antlaşması 24 Temmuz 1923'te imzalandı.
Ankara hangi tarihte başkent oldu? | 13 Ekim 1923 | 29 Ekim 1923 | 23 Nisan 1920 | 3 Mart 1924 | Başkent kararı Cumhuriyet'in ilanından 16 gün önce alındı.
Yeni Türk harfleri hangi yıl kabul edildi? | 1928 | 1924 | 1926 | 1934 | Kanun 1 Kasım 1928'de kabul edildi. Yeni harfleri öğretmek için Millet Mektepleri açıldı.
Türkiye'de kadınlar milletvekili seçme ve seçilme hakkını hangi yıl kazandı? | 1934 | 1923 | 1930 | 1946 | Hak 5 Aralık 1934'te tanındı. 1930'da ise belediye seçimlerine katılma hakkı verilmişti.
''', 'Tarihleri birbirine bağlamak', [
    'Millî Mücadele\'nin hazırlık dönemi 1919\'da hızla ilerler: mayısta Samsun\'a çıkış, haziranda Amasya Genelgesi, '
    'temmuzda Erzurum Kongresi, eylülde Sivas Kongresi. Sırayı bir yolculuk gibi düşünmek işe yarar: Samsun, Amasya, '
    'Erzurum, Sivas ve ardından 27 Aralık 1919\'da Ankara.',
    'En çok karıştırılan çiftler benzer isimli belgelerdir. Mondros 1918\'de Osmanlı\'nın imzaladığı, Mudanya ise 1922\'de '
    'Ankara hükümetinin imzaladığı ateşkestir. Sevr uygulanmamış, onun yerini Lozan almıştır. Bu ayrımları oturttuğunda '
    'testteki soruların önemli bir bölümü kendiliğinden çözülür.'])

# ---------------------------------------------------------------------------
# BİLİM & TEKNOLOJİ
# ---------------------------------------------------------------------------
BILIM = 'Bilim & Teknoloji'

_secmeli('İnsan Vücudu Testi', BILIM, 'vucut',
         'En küçük kemik nerede, insülini hangi organ üretir? Vücudunu ne kadar tanıyorsun?',
         'Her gün kullandığın ama belki de az tanıdığın bir makine: kendi vücudun. Kemiklerden hormonlara 12 soruluk '
         'bu test, okul biyolojisini hatırlatacak kısa açıklamalar içeriyor.', '''
İnsan vücudunun en büyük organı hangisidir? | Deri | Karaciğer | Akciğer | Kalın bağırsak | Yetişkinlerde yüzeyi yaklaşık iki metrekareye ulaşır. En büyük iç organ karaciğerdir.
Yetişkin bir insanda genellikle kaç kemik bulunur? | 206 | 186 | 226 | 270 | Bebekler daha fazla kemikle doğar; büyüdükçe bazı kemikler kaynaşır.
Vücudun en küçük kemiği olan üzengi kemiği nerededir? | Kulakta | Burunda | El bileğinde | Ayak parmağında | Orta kulaktaki üzengi yaklaşık 3 milimetredir ve ses titreşimlerini iç kulağa iletir.
Vücudun en uzun kemiği hangisidir? | Uyluk kemiği | Kaval kemiği | Pazu kemiği | Omurga | Uyluk kemiği (femur) aynı zamanda en güçlü kemiklerden biridir. Omurga tek bir kemik değildir.
İnsülin hormonunu hangi organ üretir? | Pankreas | Karaciğer | Dalak | Böbrek | İnsülin, kandaki şekerin hücrelere girmesine yardım eder.
Kanı süzerek idrar oluşturan organ hangisidir? | Böbrek | Mesane | Karaciğer | Pankreas | Mesane idrarı yalnızca depolar; süzme işi böbreklerde yapılır.
Akciğerlerde oksijen ve karbondioksit değişimi nerede olur? | Alveollerde | Bronşlarda | Soluk borusunda | Diyaframda | Alveoller, çevresi kılcal damarlarla sarılı küçük hava kesecikleridir.
İnsan kalbinde kaç odacık vardır? | 4 | 2 | 3 | 6 | İki kulakçık kanı toplar, iki karıncık kanı pompalar.
Kanda oksijeni taşıyan hücreler hangileridir? | Alyuvarlar | Akyuvarlar | Trombositler | Sinir hücreleri | Alyuvarlardaki hemoglobin oksijeni bağlar ve kana kırmızı rengini verir.
Dengeyi ve kas uyumunu sağlayan beyin bölümü hangisidir? | Beyincik | Omurilik soğanı | Hipofiz | Hipotalamus | Omurilik soğanı ise solunum ve kalp atışı gibi istemsiz işleri düzenler.
Cildin güneş ışığıyla ürettiği vitamin hangisidir? | D vitamini | C vitamini | A vitamini | K vitamini | D vitamini kalsiyum emilimine yardım eder ve kemik sağlığı için gereklidir.
Safrayı üreten organ hangisidir? | Karaciğer | Safra kesesi | Mide | İnce bağırsak | Safra kesesi safrayı üretmez, depolar. Safra yağların sindirimine yardım eder.
''', 'Sık karıştırılan görevler', [
    'İnsan vücuduyla ilgili sorularda en çok "üreten" ile "depolayan" organlar karışır. Safrayı karaciğer üretir, safra '
    'kesesi depolar. İdrarı böbrekler oluşturur, mesane biriktirir. Soruda geçen fiile dikkat etmek, doğru cevabı bulmanın '
    'en kısa yoludur.',
    'Bir başka tuzak da "en büyük" ve "en ağır" gibi sıfatlardır. En büyük organ deri, en büyük iç organ karaciğerdir. '
    'Buradaki bilgiler genel kültür amaçlıdır ve tıbbi tavsiye değildir; sağlığınla ilgili bir sorun varsa bir hekime '
    'danışmalısın.'])

_secmeli('Element Sembolleri Testi', BILIM, 'element',
         'Au altın, peki Sb ne? 12 kimyasal sembolün hangi elemente ait olduğunu bul.',
         'Periyodik tablodaki bazı semboller elementin adına hiç benzemez, çünkü Latince adlarından gelir. Bu testte tam '
         'da o sembolleri soruyoruz. Açıklamalarda her sembolün kökenini bulacaksın.', '''
Au hangi elementin sembolüdür? | Altın | Gümüş | Alüminyum | Argon | Latince aurum kelimesinden gelir.
Ag hangi elementin sembolüdür? | Gümüş | Altın | Magnezyum | Argon | Latince argentum kelimesinden gelir. Arjantin'in adı da aynı köktendir.
Fe hangi elementin sembolüdür? | Demir | Flor | Fermiyum | Fosfor | Latince ferrum kelimesinden gelir. Florun sembolü F, fermiyumun Fm'dir.
Na hangi elementin sembolüdür? | Sodyum | Azot | Neon | Nikel | Latince natrium kelimesinden gelir. Sofra tuzu sodyum klorürdür (NaCl).
K hangi elementin sembolüdür? | Potasyum | Kalsiyum | Kripton | Karbon | Latince kalium kelimesinden gelir. Kalsiyum Ca, karbon C ile gösterilir.
Pb hangi elementin sembolüdür? | Kurşun | Platin | Fosfor | Polonyum | Latince plumbum kelimesinden gelir; Romalılar su borularında kurşun kullanıyordu.
Hg hangi elementin sembolüdür? | Cıva | Helyum | Hidrojen | Hafniyum | "Sıvı gümüş" anlamına gelen hydrargyrum kelimesinden gelir. Cıva oda sıcaklığında sıvı olan tek metaldir.
W hangi elementin sembolüdür? | Tungsten | Vanadyum | Uranyum | Ksenon | Elementin diğer adı olan wolframdan gelir. Bilinen metaller içinde erime noktası en yüksek olandır.
Sn hangi elementin sembolüdür? | Kalay | Kükürt | Selenyum | Silisyum | Latince stannum kelimesinden gelir. Kalay ile bakır karıştırıldığında tunç elde edilir.
Cu hangi elementin sembolüdür? | Bakır | Krom | Kobalt | Sezyum | Latince cuprum kelimesinden gelir ve Kıbrıs adasının adıyla bağlantılıdır.
He hangi elementin sembolüdür? | Helyum | Hidrojen | Cıva | Holmiyum | Adını Yunanca Güneş anlamına gelen helios'tan alır; önce Güneş ışığının incelenmesiyle fark edildi.
Sb hangi elementin sembolüdür? | Antimon | Kükürt | Stronsiyum | Kalay | Latince stibium kelimesinden gelir. Stronsiyumun sembolü Sr'dir.
''', 'Semboller neden Türkçe adlara benzemiyor?', [
    'Bugün kullanılan bir veya iki harfli semboller, İsveçli kimyager Jöns Jacob Berzelius\'un 19. yüzyılın başında '
    'önerdiği sisteme dayanır. Berzelius elementlerin Latince adlarının baş harflerini kullandı. Bu yüzden eski çağlardan '
    'beri bilinen metallerin sembolleri modern dillerdeki adlarına benzemez: altın Au, gümüş Ag, demir Fe, kurşun Pb.',
    'Yazım kuralı da önemlidir: ilk harf büyük, varsa ikinci harf küçük yazılır. Co kobaltı gösterirken CO karbonmonoksit '
    'bileşiğidir. Testte takıldığın sembolü Latince köküyle ezberlemek, düz ezberden çok daha kalıcıdır.'], sure=15)

_secmeli('Bilgisayar ve İnternet Testi', BILIM, 'bilgisayar',
         '1 bayt kaç bit, Linux\'u kim başlattı? Dijital dünyanın temelleri hakkında 12 soru.',
         'Her gün kullandığın teknolojinin temel kavramlarını ne kadar biliyorsun? Donanım, yazılım, internet tarihi ve '
         'güvenlik üzerine 12 soru.', '''
World Wide Web'i kim geliştirdi? | Tim Berners-Lee | Bill Gates | Steve Jobs | Mark Zuckerberg | Berners-Lee web'i 1989'da CERN'de önerdi. İnternet ağı ise daha eskidir; web onun üzerinde çalışan bir hizmettir.
1 bayt kaç bittir? | 8 | 4 | 10 | 16 | 8 bit ile 256 farklı değer gösterilebilir.
Bilgisayar kapanınca içindeki veriler silinen bellek hangisidir? | RAM | SSD | Sabit disk | ROM | RAM, çalışan programların verisini geçici olarak tutar; bu yüzden kaydetmediğin dosya elektrik kesilince kaybolur.
HTTPS adresindeki S harfi neyi ifade eder? | Güvenli (Secure) | Hızlı (Speed) | Sunucu (Server) | Sistem (System) | Tarayıcı ile site arasındaki trafiğin şifrelendiğini gösterir. Sitenin dürüst olduğunu tek başına kanıtlamaz.
İkili sayı sistemindeki 1010, onluk sistemde kaçtır? | 10 | 8 | 5 | 12 | 8 + 0 + 2 + 0 = 10.
Linux çekirdeğini 1991'de kim başlattı? | Linus Torvalds | Richard Stallman | Dennis Ritchie | Ken Thompson | Torvalds o sırada Helsinki Üniversitesi'nde öğrenciydi. Android de Linux çekirdeğini kullanır.
Python programlama dilini kim geliştirdi? | Guido van Rossum | James Gosling | Bjarne Stroustrup | Brendan Eich | Adını yılandan değil, Monty Python komedi grubundan alır. Gosling Java'nın, Eich JavaScript'in yaratıcısıdır.
Sahte e-posta veya siteyle kişisel bilgileri çalmaya ne denir? | Oltalama (phishing) | Önbellekleme | Sıkıştırma | Yedekleme | Şüpheli bağlantıya tıklamak yerine sitenin adresini elle yazmak iyi bir korunma yoludur.
QR kod ilk olarak hangi ülkede geliştirildi? | Japonya | ABD | Güney Kore | Almanya | 1994'te Denso Wave tarafından otomobil parçalarını takip etmek için geliştirildi.
Bilgisayarın işlemleri yürüten merkezî işlem biriminin kısaltması hangisidir? | CPU | GPU | USB | BIOS | GPU ise grafik işlemleri için özelleşmiş işlemcidir.
Türkiye'nin ilk internet bağlantısı hangi üniversitede kuruldu? | ODTÜ | Boğaziçi Üniversitesi | İTÜ | Ege Üniversitesi | Bağlantı 12 Nisan 1993'te ODTÜ ile ABD arasında kuruldu.
Alan adlarını IP adreslerine çeviren sistem hangisidir? | DNS | VPN | FTP | HTML | DNS sayesinde sayılardan oluşan adresleri ezberlemek yerine site adlarını yazarsın.
''', 'İnternet ile web aynı şey değil', [
    'Günlük dilde aynı anlamda kullanılsalar da internet ve web farklıdır. İnternet, bilgisayarları birbirine bağlayan '
    'ağdır ve kökleri 1969\'daki ARPANET\'e uzanır. Web ise bu ağ üzerinde çalışan, birbirine bağlantılarla bağlı sayfalardan '
    'oluşan bir hizmettir. E-posta da internet üzerinde çalışır ama web\'in parçası olmak zorunda değildir.',
    'Güvenlik sorularında akılda tutulması gereken nokta şudur: adres çubuğundaki kilit simgesi bağlantının şifreli '
    'olduğunu gösterir, sitenin güvenilir olduğunu garanti etmez. Teknoloji şirketlerinin kuruluş sırasını denemek '
    'istersen <a href="/oyun/61">Teknoloji Tarihi Zaman Çizelgesi</a> seni bekliyor.'])

_cizelge('Uzay Keşfi Zaman Çizelgesi', BILIM, 'uzay',
         'Sputnik\'ten James Webb\'e: insanlığın uzay yolculuğunu doğru sıraya koy.',
         'İlk yapay uydudan ilk Türk astronota kadar uzay tarihinin 15 önemli anı. Kartları çizelgeye yerleştirirken '
         'üç hata hakkın var.', '''
1957 | 🛰️ | Sputnik 1 uzaya fırlatıldı
1961 | 👨‍🚀 | Yuri Gagarin uzaya çıkan ilk insan oldu
1963 | 👩‍🚀 | Valentina Tereşkova uzaya çıkan ilk kadın oldu
1965 | 🧑‍🚀 | İlk uzay yürüyüşü yapıldı
1969 | 🌕 | Apollo 11 ile Ay'a ilk kez insan indi
1971 | 🏠 | İlk uzay istasyonu Salyut 1 fırlatıldı
1977 | 📀 | Voyager 1 fırlatıldı
1981 | 🚀 | İlk uzay mekiği uçuşu yapıldı
1986 | 🔧 | Mir uzay istasyonunun ilk modülü fırlatıldı
1990 | 🔭 | Hubble Uzay Teleskobu fırlatıldı
1998 | 🌍 | Uluslararası Uzay İstasyonu'nun ilk modülü fırlatıldı
2012 | 🤖 | Curiosity aracı Mars'a indi
2015 | 🪐 | New Horizons Plüton'un yanından geçti
2021 | ✨ | James Webb Uzay Teleskobu fırlatıldı
2024 | 🇹🇷 | Alper Gezeravcı uzaya giden ilk Türk astronot oldu
''', 'Uzay yarışından ortak istasyona', [
    'Uzay tarihinin ilk dönemi Sovyetler Birliği ile ABD arasındaki yarışla şekillendi. İlk uydu, uzaydaki ilk insan, ilk '
    'kadın ve ilk uzay yürüyüşü Sovyetler\'in başarısıydı. ABD ise 1969\'da Ay\'a ilk insanı indirdi. Bu yüzden 1957-1965 '
    'arasındaki "ilk"leri art arda, Ay\'a inişi de hemen ardından düşünmek kartları yerleştirmeyi kolaylaştırır.',
    'Sonraki dönemde uzun süreli istasyonlar, teleskoplar ve robotik araçlar öne çıktı. 1977\'de fırlatılan Voyager 1 bugün '
    'Dünya\'dan en uzak insan yapımı araçtır. Astronomi bilgini <a href="/oyun/53">Kozmosun Sırları</a> testinde '
    'derinleştirebilirsin.'])

# ---------------------------------------------------------------------------
# KÜLTÜR & EĞLENCE
# ---------------------------------------------------------------------------
KULTUR = 'Kültür & Eğlence'

_secmeli('Dünya Mutfakları Testi: Hangi Yemek Nereden?', KULTUR, 'mutfak',
         'Paella, pho, poutine... 12 ünlü yemeğin hangi ülkeyle özdeşleştiğini bulabilir misin?',
         'Dünyanın dört bir yanından 12 yemek ve tek soru: hangi ülkeyle özdeşleşti? Açıklamalarda her yemeğin nasıl '
         'yapıldığını da kısaca anlattık.', '''
Paella hangi ülkenin yemeğidir? | İspanya | Portekiz | İtalya | Meksika | Valensiya bölgesinden çıkan, geniş ve yassı tavada pişen safranlı pilavdır.
Kimchi hangi ülkenin yemeğidir? | Güney Kore | Japonya | Tayland | Moğolistan | Genellikle lahana ve turpun acı biberle fermente edilmesiyle yapılır.
Pho hangi ülkenin yemeğidir? | Vietnam | Filipinler | Çin | Malezya | Pirinç eriştesi, et suyu ve taze otlarla hazırlanan bir çorbadır.
Ceviche en çok hangi ülkeyle özdeşleşir? | Peru | Küba | Yunanistan | Fas | Çiğ balık misket limonu suyunda bekletilir; asit balığın dokusunu pişmiş gibi değiştirir.
Gulaş hangi ülkenin yemeğidir? | Macaristan | İsveç | Hollanda | İrlanda | Adı Macarca "sığırtmaç" anlamına gelen gulyás kelimesinden gelir; ana baharatı kırmızı biberdir.
Peynir fondüsü hangi ülkenin yemeğidir? | İsviçre | Danimarka | Norveç | Yunanistan | Eritilmiş peynire ekmek batırılarak yenir; tencere sofranın ortasında sıcak tutulur.
Pad Thai hangi ülkenin yemeğidir? | Tayland | Hindistan | Endonezya | Güney Kore | Pirinç eriştesi, yumurta, demirhindi sosu ve yer fıstığıyla tavada yapılır.
Pierogi hangi ülkenin yemeğidir? | Polonya | İspanya | Norveç | Portekiz | Patates, peynir, et ya da meyveyle doldurulan, mantıyı andıran bir hamur işidir.
Feijoada hangi ülkenin ulusal yemeği sayılır? | Brezilya | Şili | Bolivya | Kolombiya | Siyah fasulye ve etle yapılan bir yahnidir; pilav ve portakalla servis edilir.
Haçapuri hangi ülkenin yemeğidir? | Gürcistan | İran | Ukrayna | Kazakistan | Peynirli bir hamur işidir. Acara bölgesindeki türü tekne biçimindedir ve üzerine yumurta kırılır.
Tajin (tagine) en çok hangi ülkeyle özdeşleşir? | Fas | Nijerya | Suriye | Kenya | Yemek, adını içinde pişirildiği konik kapaklı toprak kaptan alır.
Poutine hangi ülkenin yemeğidir? | Kanada | Fransa | Belçika | Avustralya | Québec'te ortaya çıkan, peynir parçaları ve et sosu dökülmüş patates kızartmasıdır.
''', 'Yemeklerin adındaki ipuçları', [
    'Birçok yemek adını pişirildiği kaptan alır: paella Valensiya dilinde tava, tajin ise konik kapaklı toprak kap demektir. '
    'Bizdeki güveç de aynı mantıkla adlandırılmıştır. Gulaş gibi bazı yemekler ise onu ilk pişirenlerin mesleğini hatırlatır.',
    'Bazı yemeklerin kökeni birden çok ülke arasında tartışmalıdır. Bu testte tartışmalı eşleşmelerden kaçındık; ceviche ve '
    'tajin gibi komşu ülkelerde de yapılan yemeklerde "en çok özdeşleştiği" ülkeyi sorduk ve şıklara diğer adayları '
    'koymadık. Mutfağa kişilik testi tarafından bakmak istersen <a href="/oyun/56">Hangi Türk Yemeğisin?</a> testini dene.'])

_secmeli('Türk Halk Kültürü Testi', KULTUR, 'halk_kultur',
         'Karagöz, Kırkpınar, ebru, horon: geleneklerimizi ne kadar tanıyorsun?',
         'Gölge oyunundan yağlı güreşe, halk oyunlarından el sanatlarına Türkiye\'nin kültürel mirası üzerine 12 soru.', '''
Kırkpınar Yağlı Güreşleri hangi ilde yapılır? | Edirne | Bursa | Balıkesir | Antalya | Güreşler 2010'da UNESCO Somut Olmayan Kültürel Miras Listesi'ne girdi.
Karagöz ve Hacivat hangi sanat türünün kahramanlarıdır? | Gölge oyunu | Ortaoyunu | Kukla | Meddahlık | Deriden kesilen boyalı figürler, arkadan aydınlatılan perdeye yansıtılır.
Ortaoyununun iki ana kişisi kimlerdir? | Kavuklu ve Pişekâr | Karagöz ve Hacivat | Keloğlan ve Dev | Ferhat ile Şirin | Ortaoyunu, seyircilerin çevrelediği boş bir alanda doğaçlama oynanır.
Nasreddin Hoca'nın türbesi nerededir? | Akşehir | Beypazarı | Ürgüp | Safranbolu | Konya'nın Akşehir ilçesinde her yıl temmuzda Nasreddin Hoca Şenliği düzenlenir.
Horon hangi bölgenin halk oyunudur? | Karadeniz | Ege | İç Anadolu | Akdeniz | Genellikle kemençe ya da tulum eşliğinde, el ele tutuşarak hızlı adımlarla oynanır.
Zeybek hangi bölgeyle özdeşleşmiştir? | Ege | Karadeniz | Doğu Anadolu | Güneydoğu Anadolu | Ağır ve gösterişli hareketleriyle bilinir; Harmandalı en tanınmış örneklerindendir.
Şeb-i Arûs törenleri hangi ilde düzenlenir? | Konya | Kayseri | Bursa | Nevşehir | Aralık ayındaki törenler Mevlânâ'nın ölüm yıl dönümünde yapılır; ifade "düğün gecesi" anlamına gelir.
Ebru sanatında desenler ilk olarak nerede oluşturulur? | Yoğunlaştırılmış su yüzeyinde | Islak kil üzerinde | Cam üzerinde | Ahşap üzerinde | Boyalar kitreli su üzerine serpilir, ardından desen kâğıda aktarılır.
Hıdırellez hangi günlerde kutlanır? | 5-6 Mayıs | 21-22 Mart | 1-2 Haziran | 15-16 Ağustos | Baharın gelişini kutlayan gelenekte dilekler gül ağacına bağlanır. 21 Mart ise Nevruz'dur.
16. yüzyılda Osmanlı çiniciliğinin en ünlü merkezi neresiydi? | İznik | Çanakkale | Avanos | Tokat | İznik çinileri Süleymaniye, Rüstem Paşa ve Sultanahmet camilerini süsler.
Âşık Veysel hangi ilimizde doğdu? | Sivas | Erzurum | Kars | Tokat | Şarkışla'nın Sivrialan köyünde doğdu. "Uzun İnce Bir Yoldayım" en bilinen eserlerindendir.
Lületaşı işçiliğiyle ünlü ilimiz hangisidir? | Eskişehir | Erzurum | Kütahya | Afyonkarahisar | Hafif ve beyaz olan bu taştan özellikle pipo yapılır. Erzurum ise siyah Oltu taşıyla bilinir.
''', 'Yaşayan miras', [
    'UNESCO, yalnızca binaları değil, kuşaktan kuşağa aktarılan gelenekleri de listeler. Türkiye\'den Mevlevi Sema Törenleri, '
    'Âşıklık Geleneği, Karagöz, Kırkpınar Yağlı Güreşleri, ebru ve Türk kahvesi kültürü bu listede yer alan örneklerdendir. '
    'Bu miraslar müzede korunmaz; ustalar ve topluluklar uygulamaya devam ettiği sürece yaşar.',
    'Testte en çok karıştırılan iki tür Karagöz ile ortaoyunudur. Karagöz perdede oynatılan figürlerle, ortaoyunu ise gerçek '
    'oyuncularla sahnelenir. İki çiftin karakterleri birbirine benzer: Karagöz ile Kavuklu halkın dilini konuşur, Hacivat ile '
    'Pişekâr ise daha eğitimli ve ölçülüdür. Söz varlığımızı denemek için <a href="/oyun/66">Emojilerle Atasözü Bil</a> '
    'testine de bakabilirsin.'])

_secmeli('Mitoloji Testi: Tanrılar ve Kahramanlar', KULTUR, 'mitoloji',
         'Zeus, Thor, Anubis, Umay: dünya mitolojilerinden 12 soru.',
         'Yunan, Roma, İskandinav, Mısır ve Türk mitolojilerinden tanrılar, kahramanlar ve efsaneler. Film ve oyunlardan '
         'tanıdığın isimlerin asıl hikâyelerini biliyor musun?', '''
Yunan mitolojisinde denizlerin tanrısı kimdir? | Poseidon | Hades | Ares | Hermes | Simgesi üç dişli yabadır. Hades yeraltı dünyasının, Ares savaşın tanrısıdır.
Zeus'un Roma mitolojisindeki karşılığı kimdir? | Jüpiter | Mars | Neptün | Merkür | Güneş sistemindeki birçok gezegen adını Roma tanrılarından alır.
Athena neyin tanrıçasıdır? | Bilgelik | Aşk | Av | Tarım | Atina kenti adını ondan alır. Simgeleri baykuş ve zeytin ağacıdır.
Bakanı taşa çeviren yılan saçlı Medusa'yı kim öldürdü? | Perseus | Herakles | Theseus | Akhilleus | Perseus, doğrudan bakmamak için parlak kalkanındaki yansımayı kullandı.
Akhilleus'un tek zayıf noktası neresiydi? | Topuğu | Gözü | Kalbi | Saçı | Annesi onu Styks Nehri'ne topuğundan tutarak batırmıştı. "Aşil topuğu" deyimi buradan gelir.
Truva Atı fikri hangi kahramana atfedilir? | Odysseus | Hektor | Paris | Agamemnon | Truva'nın kalıntıları Çanakkale'dedir. Odysseus'un eve dönüşü Odysseia destanında anlatılır.
Herakles'e kaç görev verilmişti? | 12 | 7 | 9 | 24 | Görevler arasında Nemea aslanını yenmek ve Kerberos'u yeraltından çıkarmak vardır.
Thor'un çekicinin adı nedir? | Mjölnir | Gungnir | Excalibur | Fenrir | Gungnir Odin'in mızrağı, Fenrir ise dev bir kurttur.
Bilgelik uğruna bir gözünü feda eden İskandinav tanrısı kimdir? | Odin | Loki | Balder | Freyr | Odin, gözünü Mimir'in bilgelik kuyusundan içebilmek için verdi.
Mısır mitolojisinde çakal başlı tanrı hangisidir? | Anubis | Horus | Ra | Osiris | Mumyalama ve ölülerin yolculuğuyla ilişkilidir. Horus şahin başlıdır.
Türk mitolojisinde çocukların ve doğumun koruyucusu kimdir? | Umay Ana | Erlik Han | Ülgen | Asena | Adı Orhun Yazıtları'nda da geçer. Erlik ise yeraltının hükümdarıdır.
Dokunduğu her şeyin altına dönüştüğü anlatılan kral kimdir? | Midas | Krezüs | Priamos | Minos | Midas aynı zamanda gerçek bir Frig kralının adıdır. Krezüs ise zenginliğiyle ünlü Lidya kralıdır.
''', 'Mitolojileri birbirine karıştırmamak', [
    'Yunan ve Roma mitolojileri büyük ölçüde örtüşür, ama adlar değişir: Zeus Jüpiter, Poseidon Neptün, Ares Mars, Afrodit '
    'Venüs, Hermes Merkür olur. Gezegen adlarını bilmek bu eşleştirmeleri hatırlamayı kolaylaştırır.',
    'Anadolu, bu hikâyelerin pek çoğunun geçtiği yerdir. Truva Çanakkale\'de, Kral Midas\'ın ülkesi Frigya Ankara ve Eskişehir '
    'çevresindedir. İskandinav mitolojisini filmlerden tanıyorsan dikkatli ol: filmlerde Thor ile Loki kardeş gibi büyür, eski '
    'metinlerde ise Loki, Odin\'in kan kardeşidir.'])

# ---------------------------------------------------------------------------
# E-SPOR & YAYINCI
# ---------------------------------------------------------------------------
ESPOR = 'E-Spor & Yayıncı'

_secmeli('E-Spor Bilgi Testi', ESPOR, 'espor',
         'Worlds, The International, VCT, Evo: e-spor sahnesini ne kadar takip ediyorsun?',
         'League of Legends, Valorant, Dota 2, Rocket League ve dövüş oyunları... E-sporun büyük turnuvaları ve temel '
         'kuralları hakkında 12 soru.', '''
League of Legends'ta bir takım sahaya kaç oyuncuyla çıkar? | 5 | 4 | 6 | 3 | Klasik roller üst koridor, ormancı, orta koridor, nişancı ve destektir.
The International hangi oyunun büyük turnuvasıdır? | Dota 2 | League of Legends | Counter-Strike | Overwatch | Valve'ın düzenlediği turnuva ilk kez 2011'de Köln'de yapıldı.
VCT kısaltması hangi oyunun turnuva serisidir? | Valorant | Fortnite | PUBG | Rocket League | Valorant Champions Tour'un kısaltmasıdır.
League of Legends Dünya Şampiyonası kupasının adı nedir? | Sihirdar Kupası (Summoner's Cup) | Aegis | Champions Trophy | Altın Joystick | Aegis, The International şampiyonuna verilen kalkandır.
"Faker" takma adlı oyuncu hangi oyunla ünlüdür? | League of Legends | StarCraft II | Dota 2 | Valorant | Lee Sang-hyeok, T1 takımıyla birden çok dünya şampiyonluğu kazandı.
Valorant'ta standart bir haritayı kazanmak için en az kaç raunt almak gerekir? | 13 | 10 | 16 | 20 | 12-12 eşitlikte uzatmalara gidilir ve rekabetçi modda iki raunt fark aranır.
Rekabetçi nişancı oyunlarında "ace" ne demektir? | Bir oyuncunun rakip takımın tamamını elemesi | Rauntu hiç hasar almadan bitirmek | Rauntu süre dolarak kazanmak | Kendi takım arkadaşını vurmak | Beş kişilik takımlarda bu, genellikle tek rauntta beş eleme demektir.
Evo turnuvası hangi oyun türüyle bilinir? | Dövüş oyunları | Yarış oyunları | Strateji oyunları | Spor oyunları | Evolution Championship Series, Street Fighter ve Tekken gibi serilerin oyuncularını bir araya getirir.
Rocket League'in başlıca e-spor turnuvalarında takımlar kaç kişiyle oynar? | 3 | 2 | 4 | 5 | Oyuncular roketli arabalarla dev bir topu rakip kaleye sokmaya çalışır.
League of Legends'ta kesen takıma güçlendirme veren mor renkli dev solucan hangisidir? | Baron Nashor | Roshan | Vadi'nin Alameti | Ejder | Güçlendirme, takımın minyonlarını da kuvvetlendirir. Roshan ise Dota 2'nin güçlü tarafsız yaratığıdır.
MOBA kısaltması hangi oyun türünü anlatır? | Çok oyunculu çevrim içi savaş arenası | Mobil bulmaca oyunu | Çok oyunculu yarış oyunu | Masaüstü savaş oyunu | Multiplayer Online Battle Arena ifadesinin kısaltmasıdır. LoL ve Dota 2 bu türdedir.
Çevrim içi değil, oyuncuların aynı mekânda yerel ağ üzerinden yarıştığı turnuvaya ne denir? | LAN | VOD | BO3 | PvE | BO3 "üç oyunluk seri" demektir: iki oyunu alan taraf seriyi kazanır.
''', 'E-sporu takip etmeye nereden başlamalı?', [
    'E-spor tek bir spor değildir; her oyunun kendi ligi, takvimi ve kuralları vardır. League of Legends\'ta sezonun zirvesi '
    'dünya şampiyonasıdır, Valorant\'ta Champions, Dota 2\'de The International. Yeni başlayanlar için en kolay yol, zaten '
    'oynadığın ya da kurallarını bildiğin oyunun büyük turnuvasını izlemektir.',
    'Yayınlarda sık geçen BO1, BO3 ve BO5 ifadeleri serinin en fazla kaç oyun süreceğini anlatır. BO5\'te üç oyun kazanan seriyi '
    'alır. Oyun içi terimler sana yabancıysa Yayıncı ve Oyuncu Sözlüğü testimizle başlayabilir, ajanları tanımak için '
    '<a href="/oyun/16">Valorant Ajanları: Piksel Avcısı</a> oyununu deneyebilirsin.'])

_cizelge('E-Spor ve Yayıncılık Zaman Çizelgesi', ESPOR, 'espor_tarih',
         'İlk oyun turnuvasından Kick\'e: e-spor ve canlı yayın tarihini sıraya diz.',
         'E-spor sandığından çok daha eski. Üniversite laboratuvarındaki ilk yarışmadan dev arenalara uzanan 14 olayı '
         'doğru sıraya koymaya çalış.', '''
1972 | 🖥️ | Stanford'da Spacewar! turnuvası düzenlendi
1980 | 👾 | Atari'nin Space Invaders şampiyonası yapıldı
1990 | 🍄 | Nintendo World Championships düzenlendi
1997 | 🏎️ | Quake turnuvası Red Annihilation'da ödül olarak Ferrari verildi
1999 | 💣 | Counter-Strike'ın ilk beta sürümü yayımlandı
2009 | 🧙 | League of Legends yayımlandı
2011 | 🟣 | Twitch yayına başladı
2013 | 🏆 | Faker ilk dünya şampiyonluğunu kazandı
2014 | 📦 | Amazon, Twitch'i satın aldı
2019 | 🏝️ | Fortnite World Cup finali New York'ta oynandı
2020 | 🔫 | Valorant yayımlandı
2022 | 🟢 | Yayın platformu Kick kuruldu
2023 | 💥 | Counter-Strike 2 yayımlandı
2024 | 🌐 | İlk Esports World Cup Riyad'da yapıldı
''', 'Laboratuvardan arenaya', [
    'Bilinen ilk video oyunu turnuvalarından biri 1972\'de Stanford Üniversitesi\'nde yapıldı. Spacewar! oynanan yarışmanın '
    'büyük ödülü Rolling Stone dergisinin bir yıllık aboneliğiydi. 1997\'de ise Quake turnuvası Red Annihilation\'ı kazanan '
    'Dennis "Thresh" Fong, oyunun yaratıcılarından John Carmack\'in Ferrari\'sini eve götürdü.',
    'E-sporun bugünkü büyüklüğünde canlı yayının payı büyüktür. Twitch, 2011\'de Justin.tv sitesinin oyun bölümü olarak '
    'ayrıldı ve üç yıl sonra Amazon tarafından satın alındı. Kart yerleştirirken Twitch\'in açılışını çapa olarak kullan: '
    'modern lig ve arenaların çoğu ondan sonra gelir.'])

_secmeli('Yayıncı ve Oyuncu Sözlüğü Testi', ESPOR, 'sozluk',
         'Clutch, nerf, smurf, raid: yayınlarda duyduğun terimlerin anlamını biliyor musun?',
         'Yayın izlerken herkesin güldüğü şakayı anlamadığın oldu mu? Oyun ve yayın dünyasında en sık kullanılan 12 terimi '
         'bu testte öğrenebilirsin.', '''
"Clutch" yapmak ne demektir? | Dezavantajlı durumda rauntu kazandırmak | Oyundan erken çıkmak | Silahını takım arkadaşına vermek | Haritayı ezberlemek | Genellikle takımın son oyuncusunun birden çok rakibe karşı rauntu almasını anlatır.
Bir karakterin "nerf" yemesi ne anlama gelir? | Güncellemeyle zayıflatılması | Oyundan silinmesi | Yeni kostüm alması | Güçlendirilmesi | Terim, sünger mermi atan Nerf oyuncak silahlarından gelir. Tersi, yani güçlendirme "buff"tır.
"Smurf" hesap nedir? | İyi bir oyuncunun düşük seviyede oynadığı ikinci hesap | Yapay zekâyla oynayan hesap | Süresi dolmuş hesap | Yayıncının resmî hesabı | Eşleşmelerin adaletini bozduğu için birçok oyun geliştiricisi buna karşı önlem alır.
"AFK" ne demektir? | Klavye başında değil | Hemen saldır | Ateş etmeyi kes | Yeni oyuncu | Away From Keyboard ifadesinin kısaltmasıdır.
Oyun sonunda yazılan "GG" ne anlama gelir? | İyi oyundu | Gitme geliyorum | Güçlü giriş | Geri git | Good Game ifadesinin kısaltmasıdır ve bir nezaket göstergesi sayılır.
"Meta" bir oyunda neyi anlatır? | O dönem en etkili kabul edilen strateji ve seçimleri | Oyunun hikâyesini | Oyunun fiyatını | Sunucunun konumunu | Meta, güncellemeler ve oyuncuların buluşlarıyla sürekli değişir.
Yayıncının yayın sonunda izleyicilerini başka bir kanala göndermesine ne denir? | Raid | Ban | Clip | Drop | Yayıncılar arasında destek ve tanışma aracı olarak kullanılır.
Yayıncıların sık kullandığı OBS nedir? | Ücretsiz yayın ve kayıt programı | Bir mikrofon markası | Bir oyun türü | Bir internet hız birimi | Open Broadcaster Software'in kısaltmasıdır ve açık kaynaklıdır.
Yayında "bitrate" neyi ifade eder? | Saniyede aktarılan veri miktarını | İzleyici sayısını | Yayın süresini | Kameranın açısını | Bitrate arttıkça görüntü iyileşebilir, ama daha güçlü bir yükleme hızı gerekir.
"Speedrun" ne demektir? | Oyunu olabildiğince kısa sürede bitirmek | Oyunu hiç ölmeden oynamak | Koşu temalı oyun | Oyunu hızlı indirmek | Speedrun toplulukları, kuralları belirlenmiş kategorilerde rekorları kaydeder.
Oyunda "ping" değerinin yüksek olması neye yol açar? | Gecikmeye | Daha iyi görüntüye | Daha çok puana | Daha az veri kullanımına | Ping, verinin sunucuya gidip dönme süresidir ve milisaniyeyle ölçülür.
Ekran ayarlarındaki "FPS" neyin kısaltmasıdır? | Saniyedeki kare sayısı | Ses kalitesi | Dosya boyutu | Fare hassasiyeti | Frames Per Second demektir. Oyun türü olarak kullanıldığında ise birinci şahıs nişancı (First-Person Shooter) anlamına gelir.
''', 'Aynı kısaltma, farklı anlam', [
    'Oyun dilinde bazı kısaltmaların anlamı bağlama göre değişir. "FPS 144" dendiğinde kare hızı, "FPS oynuyorum" dendiğinde '
    'birinci şahıs nişancı oyunu kastedilir. "Ping atmak" ise bazı oyunlarda haritada bir yeri işaretlemek anlamına gelir; '
    '"pingim yüksek" cümlesindeki ping ise gecikmedir.',
    'Bu terimleri bilmek yayınları daha keyifli kılar, ama her izleyici bilmek zorunda değil. Sohbette bilmediğin bir kelimeyi '
    'sormak gayet normaldir. Terimleri öğrendikten sonra e-spor bilgi testimizde turnuva bilgini sınayabilirsin.'])

# ---------------------------------------------------------------------------
# KİŞİLİK TESTLERİ
# ---------------------------------------------------------------------------
_kisilik('Türkiye\'nin Hangi Şehrisin?', 'sehir',
         'İstanbul mu, İzmir mi, Trabzon mu, Eskişehir mi? Sekiz soruda ruhunun şehrini bul.',
         'Her şehrin bir temposu ve karakteri vardır. Sekiz soruya içinden geldiği gibi cevap ver; seçimlerin seni '
         'İstanbul, İzmir, Trabzon ya da Eskişehir\'e götürsün. Doğru ya da yanlış cevap yok, eğlencesine hazırlandı.', {
             'istanbul': ('İstanbul', '🌉', 'Hareketli, hırslı ve çok yönlüsün. Aynı güne beş plan sığdırırsın; bazen '
                                            'yorulursun ama sakinlikten daha çabuk sıkılırsın.'),
             'izmir': ('İzmir', '🌅', 'Rahat, açık fikirli ve keyfine düşkünsün. Acele işe karışmazsın; iyi bir sohbet ve '
                                      'deniz kenarı çoğu sorununu çözer.'),
             'trabzon': ('Trabzon', '🌲', 'Enerjik, tutkulu ve sözünü esirgemeyen birisin. Çabuk parlarsın ama kalbin '
                                          'temizdir; sevdiğin şeyi sonuna kadar savunursun.'),
             'eskisehir': ('Eskişehir', '🎓', 'Meraklı, yaratıcı ve genç ruhlusun. Yeni fikirlere açıksın; kalabalıkta '
                                              'kaybolmadan kendi düzenini kurmayı bilirsin.')}, '''
İdeal bir pazar günü nasıl geçer? | Üç farklı semtte üç farklı planla | Uzun bir kahvaltı ve sahilde yürüyüşle | Doğada, yüksek bir yerde | Bir atölyede ya da kitapçıda
Arkadaşların bir sorunla gelince ne yaparsın? | Hemen birkaç çözüm ve kişi bulurum | Çay koyar, sakince dinlerim | Onun yerine ben sinirlenirim | Farklı bir bakış açısı sunarım
Hangi manzara seni en çok etkiler? | Işıl ışıl bir şehir silueti | Denizde gün batımı | Sisli yeşil dağlar | Nehir kenarında bir kafe
Trafikte sıkıştın. İlk tepkin ne olur? | Alternatif yol ararım | Müziği açıp keyfime bakarım | Söylenmeye başlarım | Podcast dinleyip bir şey öğrenirim
Bir işe başlarken en çok neye güvenirsin? | Hızıma | Sakinliğime | Tutkuma | Merakıma
Yeni bir şehirde ilk nereye gidersin? | En kalabalık meydana | Sahile ya da parka | Yerel yemek yapan bir lokantaya | Müzeye ya da öğrenci mahallesine
Hangi ses sana iyi gelir? | Vapur düdüğü ve kalabalık uğultusu | Hafif esen rüzgâr | Kemençe ve yağmur | Sokakta çalınan gitar
Tatil bütçeni en çok neye harcarsın? | Etkinlik ve konsere | İyi yemek ve dinlenmeye | Yolculuğun kendisine | Kursa, kitaba, hobiye
''', 'Sonuçlar neye göre çıkıyor?', [
    'Testteki her cevap dört şehirden birine bir puan ekler. Son sorudan sonra en çok puanı toplayan şehir sonucun olur; '
    'eşitlik varsa eşit olanlardan biri rastgele seçilir. Sonuç ekranındaki yüzdeler cevaplarının şehirlere nasıl dağıldığını '
    'gösterir. Yüzdeler birbirine yakınsa karakterin birkaç şehrin karışımı demektir.',
    'Şehirlerin tanımları bilimsel bir ölçüme değil, bu şehirlerle ilgili yaygın izlenimlere dayanır: İstanbul\'un temposu, '
    'İzmir\'in rahatlığı, Karadeniz\'in enerjisi ve Eskişehir\'in öğrenci şehri kimliği. Şehirleri gerçekten ne kadar '
    'tanıdığını görmek için <a href="/oyun/57">81 İli Say</a> testini deneyebilirsin.'])

_kisilik('Hangi Tatil Tipisin?', 'tatil',
         'Kâşif mi, dinlenmeci mi, gurme mi, maceracı mı? Sekiz soruda tatil tarzını öğren.',
         'Tatilde sabah altıda müze kuyruğunda mısın, yoksa öğlene kadar uyuyor musun? Sekiz soruluk bu kişilik testi '
         'seni dört tatil tipinden biriyle eşleştiriyor. Yol arkadaşınla çözüp sonuçları karşılaştırmak ayrı eğlenceli.', {
             'kasif': ('Kültür Kâşifi', '🗺️', 'Gezdiğin yerin hikâyesini bilmek istersin. Müzeler, eski sokaklar ve '
                                               'rehberli turlar senin alanın; tatilden notlarla dönersin.'),
             'dinlenmeci': ('Usta Dinlenmeci', '🏖️', 'Tatil senin için durmaktır. Şezlong, kitap ve plansız günlerle '
                                                      'gerçekten şarj olursun; bunu yapabilmek de bir yetenek.'),
             'gurme': ('Lezzet Avcısı', '🍜', 'Rotanı yemeklere göre çizersin. Pazarları, küçük lokantaları ve yerel '
                                              'tatları bulmakta üstüne yok; masadaki herkes sana güvenir.'),
             'maceraci': ('Macera Tutkunu', '🧗', 'Hareket yoksa tatil sayılmaz. Yürüyüş parkuru, dalış ya da kamp; yeni '
                                                  'bir şey denemeden eve dönmezsin.')}, '''
Tatile çıkmadan önce ilk ne yaparsın? | Gezilecek yerleri listelerim | İşi gücü kapatırım, yeter | Yenecek yemekleri araştırırım | Yapılacak aktiviteleri seçerim
Bavulunda mutlaka ne olur? | Rehber kitap ya da not defteri | Güneş gözlüğü ve roman | Boş saklama kabı | Yürüyüş ayakkabısı
Otelde nelere dikkat edersin? | Tarihî merkeze yakınlığına | Yatağın rahatlığına | Kahvaltısına ve çevredeki lokantalara | Zaten pek otelde kalmam
Sabah kaçta uyanırsın? | Müze açılmadan önce | Uyanınca uyanırım | Kahvaltı bitmeden | Gün doğumundan önce
Yağmur yağdı, plan bozuldu. Ne yaparsın? | Kapalı bir müze bulurum | Odada uyurum, harika | Bir lokantaya sığınırım | Yağmurda yürürüm
Telefonunda en çok hangi fotoğraflar olur? | Binalar ve bilgi tabelaları | Deniz ve ayak ucum | Tabaklar | Zirveler ve patikalar
Yol arkadaşından en çok ne beklersin? | Merak | Sessizlik | İştah | Cesaret
Dönüşte arkadaşlarına ne anlatırsın? | Öğrendiğim bir hikâyeyi | Ne kadar iyi uyuduğumu | Yediğim en iyi yemeği | Başıma gelen macerayı
''', 'Farklı tiplerle tatile çıkmak', [
    'Birlikte tatile çıkan arkadaşların en sık yaşadığı sorun, tatilden farklı şeyler beklemeleridir. Biri dinlenmek isterken '
    'diğeri günde beş yer görmek ister. Yola çıkmadan önce bu testi birlikte çözmek, beklentileri konuşmak için eğlenceli bir '
    'bahane olabilir.',
    'Farklı sonuçlar çıkarsa basit bir yöntem işe yarar: günü ikiye bölün. Sabah kâşifin ya da maceracının planı, öğleden sonra '
    'dinlenmecinin saati, akşam yemeği de gurmenin seçimi olsun. Test eğlence amaçlıdır; çoğu insan dört tipten de biraz '
    'taşır ve bu denge her tatilde değişebilir.'])

_kisilik('Hangi Hayvanın Karakterine Sahipsin?', 'hayvan',
         'Kurt, yunus, kedi ya da baykuş: sekiz soruda karakterine en yakın hayvanı bul.',
         'Kararlarını nasıl verirsin, kalabalıkta nasıl davranırsın? Sekiz soruya verdiğin cevaplar seni kurt, yunus, kedi '
         'ya da baykuşla eşleştiriyor. Sonuç sayfasında cevaplarının dağılımını da görebilirsin.', {
             'kurt': ('Kurt', '🐺', 'Sadık ve kararlısın. Güvendiğin küçük bir ekibin var ve onlar için her şeyi yaparsın; '
                                    'zor anda sorumluluk almaktan kaçmazsın.'),
             'yunus': ('Yunus', '🐬', 'Neşeli, sosyal ve yardımseversin. Girdiğin ortamın havasını yumuşatır, insanları '
                                      'birbirine yaklaştırırsın.'),
             'kedi': ('Kedi', '🐈', 'Bağımsız ve seçicisin. Sevgini herkese göstermezsin ama gösterdiğinde gerçektir; '
                                    'kendi alanın senin için kutsaldır.'),
             'baykus': ('Baykuş', '🦉', 'Dikkatli ve düşüncelisin. Az konuşur, çok gözlemlersin; başkalarının kaçırdığı '
                                        'ayrıntıyı ilk sen fark edersin.')}, '''
Kalabalık bir partide neredesin? | Kendi ekibimle bir köşede | Herkesle tanışıyorum | Yarım saat sonra evdeyim | Kenardan izliyorum
Zor bir karar vermen gerekiyor. Ne yaparsın? | Ekibime danışır, sorumluluğu alırım | Konuşa konuşa çözerim | İçgüdüme güvenirim | Artı ve eksileri yazarım
Seni en çok ne kızdırır? | Sadakatsizlik | Somurtkanlık | Özel alanıma girilmesi | Düşünmeden konuşulması
Boş bir akşamda ne yaparsın? | Yakın arkadaşlarımla buluşurum | Kalabalık bir şeye katılırım | Kendi köşemde keyif yaparım | Okur ya da belgesel izlerim
Takım çalışmasında rolün nedir? | Yön veren | Moral veren | Kendi parçasını tek başına bitiren | Hataları yakalayan
Yeni biriyle tanışınca nasılsın? | Önce güvenebilir miyim diye bakarım | Beş dakikada arkadaş olurum | O bana gelsin, beklerim | Sorular sorup dinlerim
Günün hangi saatinde en verimlisin? | Ekibim ne zaman hazırsa | Gün ortasında, insanlar varken | Canım istediğinde | Gece, herkes uyurken
Hangi iltifat seni en çok mutlu eder? | Sana güveniyorum | Seninle çok eğleniyorum | Kimseye benzemiyorsun | Çok zekice düşünmüşsün
''', 'Bu hayvanlar gerçekte nasıl yaşar?', [
    'Testteki karakterler hayvanların gerçek davranışlarından esinlendi. Kurt sürüleri çoğunlukla bir anne baba çifti ile '
    'yavrularından oluşan ailelerdir ve birlikte avlanır. Yunuslar gruplar halinde yaşar; şişe burunlu yunusların birbirini '
    'kendine özgü ıslıklarla tanıdığı biliniyor.',
    'Ev kedileri çoğunlukla tek başına avlanır, ama insanlarla ve başka kedilerle bağ kurabilir. Baykuşların çoğu gece avlanır; '
    'gözlerini yuvalarında döndüremedikleri için başlarını yaklaşık 270 dereceye kadar çevirirler. Testin kendisi eğlence '
    'amaçlıdır ve psikolojik bir değerlendirme değildir.'])

# ---------------------------------------------------------------------------
# BULMACA
# ---------------------------------------------------------------------------
_secmeli('Sayı Dizileri: Sıradaki Sayı Kaç?', 'Bulmaca', 'sayi_dizisi',
         'Kuralı bul, diziyi tamamla! Kolaydan zora 12 sayı dizisi, soru başına 40 saniye.',
         'Her soruda belli bir kurala göre ilerleyen bir sayı dizisi var. Kuralı bulup sıradaki sayıyı seçiyorsun. '
         'Çözümlerde her dizinin kuralını tek tek açıkladık.', '''
2, 4, 8, 16, ? | 32 | 24 | 20 | 28 | Her sayı bir öncekinin iki katıdır.
100, 93, 86, 79, ? | 72 | 71 | 73 | 70 | Her adımda 7 azalır.
1, 4, 9, 16, 25, ? | 36 | 35 | 34 | 49 | Sırasıyla 1, 2, 3, 4, 5 ve 6'nın kareleridir.
1, 1, 2, 3, 5, 8, ? | 13 | 11 | 12 | 16 | Fibonacci dizisi: her sayı kendinden önceki ikisinin toplamıdır.
81, 27, 9, 3, ? | 1 | 0 | 2 | 6 | Her sayı bir öncekinin üçte biridir.
2, 3, 5, 7, 11, ? | 13 | 12 | 15 | 14 | Asal sayılar sırayla yazılmıştır.
1, 3, 6, 10, 15, ? | 21 | 20 | 18 | 25 | Farklar 2, 3, 4, 5 diye artar; sıradaki fark 6'dır. Bunlara üçgensel sayılar denir.
1, 2, 6, 24, ? | 120 | 48 | 96 | 72 | Önce 2, sonra 3, sonra 4 ile çarpılır; sıradaki çarpan 5'tir. Bunlar faktöriyellerdir.
3, 6, 11, 18, 27, ? | 38 | 36 | 37 | 40 | Farklar 3, 5, 7, 9 diye gider; sıradaki fark 11'dir.
1, 8, 27, 64, ? | 125 | 100 | 81 | 128 | Sırasıyla 1, 2, 3, 4 ve 5'in küpleridir.
2, 6, 12, 20, 30, ? | 42 | 40 | 36 | 44 | Kural 1x2, 2x3, 3x4, 4x5, 5x6 şeklindedir; sıradaki 6x7'dir.
5, 10, 9, 18, 17, 34, ? | 33 | 68 | 35 | 36 | Sırayla 2 ile çarpılır ve 1 çıkarılır.
''', 'Dizi sorularını çözmenin yöntemi', [
    'Önce ardışık sayıların farkına bak. Fark sabitse toplama ya da çıkarma dizisidir. Farklar düzenli artıyorsa (3, 5, 7, 9 '
    'gibi) sıradaki farkı bulup eklemen yeterlidir. Sayılar çok hızlı büyüyorsa bölmeyi dene: oran sabitse çarpma dizisidir.',
    'Bu ikisi işe yaramazsa bilinen dizileri düşün: kareler, küpler, asal sayılar, Fibonacci ve faktöriyeller. Sayılar bir artıp '
    'bir azalıyorsa muhtemelen iki kural dönüşümlü uygulanıyordur. Kısa bir sayı dizisi kuramsal olarak birden çok kurala '
    'uyabilir; burada beklenen cevap her zaman en basit kuraldır. İşlem hızını denemek için '
    '<a href="/oyun/90">Kafa Karıştıran 4 İşlem Testi</a> de var.'], sure=40)

_secmeli('Mantık Bulmacaları Testi', 'Bulmaca', 'mantik',
         'İlk aklına gelen cevap büyük ihtimalle yanlış! 12 klasik mantık sorusu.',
         'Bu sorular basit görünür ama acele edeni tuzağa düşürür. Soru başına 60 saniyen var; hesap yapmaktan çok dikkatli '
         'okumak gerekiyor. Çözümleri sayfanın altında bulabilirsin.', '''
Bir raket ve bir top toplam 110 lira. Raket toptan 100 lira pahalı. Top kaç lira? | 5 | 10 | 15 | 1 | Top 5, raket 105 liradır. Top 10 lira olsaydı raket 110, toplam 120 lira ederdi.
5 makine 5 ürünü 5 dakikada yapıyor. 100 makine 100 ürünü kaç dakikada yapar? | 5 | 100 | 20 | 50 | Her makine bir ürünü 5 dakikada yapar; 100 makine aynı anda çalışınca süre değişmez.
Her gün iki katına çıkan nilüferler gölü 48 günde kaplıyor. Gölün yarısı kaçıncı günde kaplanır? | 47 | 24 | 12 | 46 | Bir gün sonra iki katına çıkacağı için yarısı bir gün önce kaplanmıştır.
Bir koşuda ikinci sıradaki koşucuyu geçtin. Şimdi kaçıncısın? | İkinci | Birinci | Üçüncü | Sonuncu | İkincinin yerini aldın; birinci hâlâ önünde.
Bir çiftçinin 17 koyunu vardı. 9'u hariç hepsi kaçtı. Kaç koyunu kaldı? | 9 | 8 | 17 | 0 | "9'u hariç" ifadesi, kaçmayanların 9 koyun olduğunu söyler.
Çekmecede 10 siyah ve 10 beyaz çorap karışık duruyor. Bakmadan en az kaç tane alırsan aynı renkten bir çiftin kesin olur? | 3 | 2 | 10 | 11 | İki renk olduğu için üçüncü çorap mutlaka öncekilerden birinin rengindedir.
Ayşe'nin 3 erkek kardeşi var. Her erkek kardeşin 2 kız kardeşi var. Ailede kaç çocuk vardır? | 5 | 6 | 8 | 9 | Üç erkek ile Ayşe ve bir kız daha: kız kardeşler hepsi için ortaktır.
Bugün salıysa 100 gün sonra hangi gündür? | Perşembe | Çarşamba | Salı | Cuma | 100'ün 7'ye bölümünden kalan 2'dir; salıdan iki gün sonrası perşembedir.
Saat tam 3.30'da akrep ile yelkovan arasındaki dar açı kaç derecedir? | 75 | 90 | 60 | 105 | Yelkovan 180, akrep 3 ile 4'ün ortasında olduğu için 105 derecededir.
10 metrelik kuyudaki salyangoz gündüz 3 metre çıkıp gece 2 metre kayıyor. Kuyudan kaçıncı gün çıkar? | 8 | 10 | 7 | 9 | Yedi günün sonunda 7 metrededir; sekizinci gün 3 metre daha çıkıp kenara ulaşır.
6 kişi birbiriyle birer kez tokalaşıyor. Toplam kaç tokalaşma olur? | 15 | 30 | 36 | 12 | 6 kişinin her biri 5 kişiyle tokalaşır; her tokalaşma iki kez sayıldığı için 30 ikiye bölünür.
Bütün güller çiçektir. Bazı çiçekler çabuk solar. Buna göre hangisi kesin doğrudur? | Bazı çiçekler çabuk solar, güller hakkında kesin bir şey söylenemez | Bütün güller çabuk solar | Bazı güller çabuk solar | Hiçbir gül solmaz | Çabuk solan çiçeklerin arasında gül olup olmadığı verilmemiştir.
''', 'Neden ilk cevap yanıltır?', [
    'Raket ve top, makineler ve nilüfer soruları, psikolog Shane Frederick\'in 2005\'te yayımladığı Bilişsel Yansıma Testi\'nin '
    'soruları olarak tanınır. Bu sorularda akla hemen gelen ama yanlış olan bir cevap vardır. Testin ölçtüğü şey, ilk cevabı '
    'durup kontrol etme eğilimidir.',
    'Pratik bir yöntem: bulduğun cevabı soruya geri koy. Top 10 lira ise raket 110 lira olur ve toplam 120 eder; demek ki cevap '
    'yanlıştır. Bu birkaç saniyelik kontrol, mantık sorularındaki hataların büyük bölümünü yakalar. Kelime tarafında da aynı '
    'dikkati isteyen <a href="/oyun/64">Dörtlü Gruplar</a> bulmacamız her gün yenileniyor.'], sure=60)

_emoji('Emojilerle Deyim Bil', 'Bulmaca', 'emoji_deyim',
       'Emojilerle anlatılan 12 deyimi bulabilir misin? Anlamları da cevaplarda.',
       'Etekleri zil çalan mı dersin, pireyi deve yapan mı? Emojilerle anlattığımız 12 deyimi dört şıktan bulmaya çalış. '
       'Testin sonunda her deyimin ne anlama geldiğini cevaplar bölümünden okuyabilirsin.', '''
👗🔔🎶 | Etekleri zil çalmak | Çok sevinmek, sevincini gizleyememek.
🦟➡️🐫 | Pireyi deve yapmak | Küçük bir olayı gereğinden fazla büyütmek.
👂💎 | Kulağına küpe olmak | Yaşanan ya da duyulan bir şeyden ders almak, onu unutmamak.
👄🫘💧 | Ağzında bakla ıslanmamak | Sır saklayamamak, duyduğunu hemen anlatmak.
👃☁️ | Burnu havada olmak | Kibirli davranmak, kimseyi beğenmemek.
🪨❤️ | Taş kalpli olmak | Acımasız, merhametsiz olmak.
🦶🦶👞 | İki ayağını bir pabuca sokmak | Birini acele ettirip sıkıştırmak.
🌾💦🤫 | Saman altından su yürütmek | Bir işi gizlice, kimseye sezdirmeden yapmak.
🪨🐦🐦 | Bir taşla iki kuş vurmak | Tek bir davranışla iki iyi sonuç elde etmek.
🐫👂🤏 | Devede kulak | Bütünün yanında çok küçük kalan miktar.
👁️⬇️💔 | Gözden düşmek | Eski değerini ve ilgiyi kaybetmek.
🐟🌳⏳ | Balık kavağa çıkınca | Hiçbir zaman olmayacak işler için söylenir.
''', ['Küplere binmek', 'İpe un sermek', 'Dili tutulmak', 'Kılı kırk yarmak', 'Suya sabuna dokunmamak',
      'Ateş püskürmek', 'Baltayı taşa vurmak', 'Göz boyamak'],
       'Deyim ile atasözü arasındaki fark', [
    'Deyimler bir durumu ya da duyguyu etkili anlatan kalıplaşmış sözlerdir; atasözleri ise genel bir öğüt ya da yargı bildirir. '
    '"Etekleri zil çalmak" bir sevinci anlatır, öğüt vermez; bu yüzden deyimdir. "Damlaya damlaya göl olur" ise genel bir ders '
    'verdiği için atasözüdür.',
    'Deyimlerin çoğu gerçek anlamının dışında kullanılır ve kelimeleri değiştirilemez. "Pireyi fil yapmak" dersen anlam '
    'anlaşılır ama kalıp bozulur. Emoji sorularında önce nesneleri tek tek adlandır, sonra içinde o kelimelerin geçtiği bir '
    'kalıp ara. Atasözleriyle devam etmek istersen <a href="/oyun/66">Emojilerle Atasözü Bil</a> testi hazır.'])

# ---------------------------------------------------------------------------
# SİNEMA
# ---------------------------------------------------------------------------
_secmeli('Yönetmenini Bil: Bu Film Kimin?', 'Sinema', 'yonetmen',
         'Nolan, Kubrick, Nuri Bilge Ceylan: 12 ünlü filmin yönetmenini bulabilir misin?',
         'Oyuncuları herkes hatırlar, peki ya kameranın arkasındaki ismi? Dünya ve Türk sinemasından 12 filmin yönetmenini '
         'soruyoruz.', '''
Başlangıç (Inception) filminin yönetmeni kimdir? | Christopher Nolan | David Fincher | Ridley Scott | Denis Villeneuve | 2010 yapımı film, rüya içinde rüya fikrini bir soygun hikâyesiyle anlatır.
Schindler'in Listesi filminin yönetmeni kimdir? | Steven Spielberg | Roman Polanski | Martin Scorsese | Clint Eastwood | Büyük bölümü siyah beyaz çekilen film Spielberg'e ilk En İyi Yönetmen Oscar'ını kazandırdı.
Ucuz Roman (Pulp Fiction) filminin yönetmeni kimdir? | Quentin Tarantino | Guy Ritchie | Joel Coen | Brian De Palma | Olayları kronolojik sırayla anlatmayan film 1994'te Altın Palmiye kazandı.
Baba (The Godfather) filminin yönetmeni kimdir? | Francis Ford Coppola | Martin Scorsese | Sergio Leone | Sidney Lumet | Mario Puzo'nun romanından uyarlanan 1972 yapımı film En İyi Film Oscar'ını aldı.
Titanik (1997) filminin yönetmeni kimdir? | James Cameron | Steven Spielberg | Ron Howard | Peter Jackson | Film 11 Oscar kazandı. Cameron, Avatar ve Terminatör'ün de yönetmenidir.
Sapık (Psycho) filminin yönetmeni kimdir? | Alfred Hitchcock | Orson Welles | Billy Wilder | Stanley Kubrick | 1960 yapımı filmin duş sahnesi sinema tarihinin en çok incelenen sahnelerindendir.
Cinnet (The Shining) filminin yönetmeni kimdir? | Stanley Kubrick | John Carpenter | Wes Craven | David Lynch | Stephen King'in romanından uyarlandı; King, uyarlamayı beğenmediğini birçok kez söyledi.
Yüzüklerin Efendisi üçlemesinin yönetmeni kimdir? | Peter Jackson | Guillermo del Toro | Chris Columbus | Sam Raimi | Üç film Yeni Zelanda'da art arda çekildi. Üçüncü film 11 Oscar kazandı.
Parazit (2019) filminin yönetmeni kimdir? | Bong Joon-ho | Park Chan-wook | Wong Kar-wai | Hirokazu Kore-eda | İngilizce dışında bir dilde çekilip En İyi Film Oscar'ını kazanan ilk yapımdır.
Kış Uykusu filminin yönetmeni kimdir? | Nuri Bilge Ceylan | Zeki Demirkubuz | Semih Kaplanoğlu | Fatih Akın | Kapadokya'da geçen film 2014'te Cannes'da Altın Palmiye kazandı.
Eşkıya (1996) filminin yönetmeni kimdir? | Yavuz Turgul | Ömer Vargı | Sinan Çetin | Ertem Eğilmez | Başrollerinde Şener Şen ve Uğur Yücel oynar. Film, 90'larda seyirciyi yeniden yerli sinemaya çeken yapımlardandır.
Babam ve Oğlum filminin yönetmeni kimdir? | Çağan Irmak | Yılmaz Erdoğan | Ferzan Özpetek | Reha Erdem | 2005 yapımı filmde Çetin Tekindor ve Fikret Kuşkan bir baba oğulu canlandırır.
''', 'Bir yönetmenin imzasını tanımak', [
    'Yönetmenlerin çoğu tekrar eden tercihlerle tanınır. Nolan zamanla oynar, Tarantino uzun diyaloglar ve bölümlere ayrılmış '
    'anlatımlar kurar, Hitchcock seyirciye karakterin bilmediği bir şeyi göstererek gerilim yaratır. Nuri Bilge Ceylan\'ın '
    'filmlerinde ise uzun planlar ve taşra manzaraları öne çıkar.',
    'Altın Palmiye kazanan Türk filmleri sık sorulur: Kış Uykusu\'ndan önce 1982\'de, senaryosunu Yılmaz Güney\'in yazdığı ve '
    'Şerif Gören\'in yönettiği Yol bu ödülü kazanmıştı. Filmleri görüntüsünden tanımayı denemek istersen '
    '<a href="/oyun/86">Resimdeki Filmi Tahmin Edebilir Misin?</a> testine geçebilirsin.'])

_cizelge('Sinema Tarihi Zaman Çizelgesi', 'Sinema', 'sinema_tarih',
         'Lumière Kardeşler\'den Parazit\'e: sinema tarihinin dönüm noktalarını sırala.',
         'Sessiz filmlerden bilgisayar animasyonuna sinemanın 125 yılı. Yeşilçam\'dan ve Cannes\'dan kartlar da destede. '
         'Üç hata hakkınla kaç kart yerleştirebilirsin?', '''
1895 | 🎞️ | Lumière Kardeşler Paris'te ilk ücretli film gösterimini yaptı
1902 | 🌛 | Georges Méliès, Aya Seyahat'i çekti
1927 | 🎤 | Sesli sinemanın öncüsü Caz Şarkıcısı gösterime girdi
1929 | 🏆 | İlk Oscar töreni yapıldı
1937 | 🍎 | Disney'in Pamuk Prenses filmi gösterime girdi
1946 | 🌴 | İlk Cannes Film Festivali düzenlendi
1960 | 🚿 | Hitchcock'un Sapık filmi gösterime girdi
1964 | 🍊 | İlk Antalya Altın Portakal Film Festivali yapıldı
1972 | 🌹 | Baba filmi gösterime girdi
1975 | 🔔 | İlk Hababam Sınıfı filmi gösterime girdi
1977 | ⚔️ | İlk Yıldız Savaşları filmi gösterime girdi
1982 | 🐎 | Yol, Altın Palmiye kazandı
1995 | 🤠 | Oyuncak Hikayesi gösterime girdi
2009 | 🔵 | Avatar gösterime girdi
2014 | ❄️ | Kış Uykusu, Altın Palmiye kazandı
2020 | 🪨 | Parazit, En İyi Film Oscar'ını kazandı
''', 'Sesten bilgisayar animasyonuna', [
    'Sinemanın doğuşu için genellikle 28 Aralık 1895 kabul edilir; o gün Lumière Kardeşler Paris\'te seyirciden para alarak '
    'kısa filmler gösterdi. İlk otuz yıl boyunca filmler sessizdi. 1927\'de gösterime giren Caz Şarkıcısı, eş zamanlı konuşma ve '
    'şarkı içeren sahneleriyle sesli döneme geçişi hızlandırdı.',
    'Animasyonda iki çapa tarih vardır: Disney\'in ilk uzun metrajlı filmi Pamuk Prenses (1937) ve tamamı bilgisayarla yapılan '
    'ilk uzun metrajlı film Oyuncak Hikayesi (1995). Türk sinemasında ise 1964\'te başlayan Altın Portakal ve Altın Palmiye '
    'kazanan iki film (1982 ve 2014) yerleştirmeyi kolaylaştırır.'])

_emoji('Emojilerle Animasyon Filmi Bil', 'Sinema', 'emoji_animasyon',
       'Balonlu ev, dövüşen panda, aşçı fare: 12 animasyon filmini emojilerden tanı!',
       'Küçükken izlediğin ya da çocuklarınla tekrar izlediğin animasyon filmlerini emojilerden bulabilir misin? 12 soru, '
       'dört şık ve hızlı cevaba bol puan.', '''
🐀👨‍🍳🇫🇷 | Ratatuy | 2007 yapımı Pixar filmi, Paris'te aşçı olmak isteyen fare Remy'yi anlatır.
🎈🏠👴 | Yukarı Bak | Carl Fredricksen, evini binlerce balonla uçurarak Güney Amerika'ya gider (2009).
👹🧅🫏 | Shrek | 2002'de ilk kez verilen En İyi Animasyon Oscar'ını kazandı.
😀😢😡🧠 | Ters Yüz | Riley'nin duygularını Neşe, Üzüntü, Öfke, Korku ve Tiksinti canlandırır (2015).
🦣🦥🐿️🌰 | Buz Devri | Palamutunun peşindeki Scrat, serinin simgesi oldu (2002).
🏎️🏁⚡ | Arabalar | Yarış otomobili Şimşek McQueen'in Radyatör Kasabası macerası (2006).
🐼🥋🥟 | Kung Fu Panda | Erişte dükkânında çalışan Po, Ejderha Savaşçısı seçilir (2008).
🤖🌱🌍 | WALL-E | Dünya'yı temizleyen son robotun hikâyesinde ilk bölüm neredeyse diyalogsuzdur (2008).
🍌👓💛🌙 | Çılgın Hırsız | Minyonlar ilk kez bu filmde, Ay'ı çalmaya çalışan Gru ile göründü (2010).
🌊⛵🌺👧 | Moana | Polinezya kültüründen esinlenen film 2016'da gösterime girdi.
💀🎸🌼 | Coco | Meksika'daki Ölüler Günü geleneğini konu alır (2017).
🦁🦓🦒🦛🏝️ | Madagaskar | New York'taki hayvanat bahçesinden çıkan dört arkadaşın hikâyesidir (2005).
''', ['Küçük Deniz Kızı', 'Aladdin', 'Mulan', 'Bambi', 'İnanılmaz Aile', 'Zootropolis', 'Sevimli Canavarlar', 'Pinokyo'],
       'Animasyon stüdyolarını ayırt etmek', [
    'Testteki filmler birkaç büyük stüdyodan çıktı. Ratatuy, Yukarı Bak, WALL-E, Ters Yüz, Arabalar ve Coco Pixar\'ın; Shrek, '
    'Madagaskar ve Kung Fu Panda DreamWorks\'ün filmleridir. Moana Walt Disney Animasyon Stüdyoları\'na, Buz Devri Blue Sky\'a, '
    'Çılgın Hırsız ise Illumination\'a aittir.',
    'En İyi Animasyon dalında Oscar 2002\'den beri veriliyor ve ilk kazanan Shrek oldu. Bu yüzden 1990\'ların sevilen '
    'animasyonları bu ödülü hiç alamadı. Daha fazla film için <a href="/oyun/65">Emojilerle Film Bil</a> '
    'testini oynayabilirsin.'])

# ---------------------------------------------------------------------------
# OYUN
# ---------------------------------------------------------------------------
_cizelge('Video Oyunu Tarihi Zaman Çizelgesi', 'Oyun', 'oyun_tarih',
         'Pong mu önce, Pac-Man mi? 50 yıllık oyun tarihini doğru sıraya koy.',
         'Atari salonlarından battle royale dönemine video oyunlarının 16 dönüm noktası. Kartları çizelgeye yerleştir, üç '
         'canın bitmeden desteyi tüketmeye çalış.', '''
1972 | 🏓 | Pong çıktı
1978 | 👾 | Space Invaders çıktı
1980 | 🟡 | Pac-Man çıktı
1985 | 🍄 | Super Mario Bros. çıktı
1989 | 🔋 | Game Boy satışa çıktı
1991 | 🦔 | Sonic the Hedgehog çıktı
1993 | 👹 | Doom çıktı
1996 | ⚡ | İlk Pokémon oyunları Japonya'da çıktı
1998 | 🔬 | Half-Life çıktı
2000 | 🏡 | The Sims çıktı
2004 | 🐉 | World of Warcraft çıktı
2006 | 🎾 | Nintendo Wii satışa çıktı
2009 | 🐦 | Angry Birds çıktı
2011 | ⛏️ | Minecraft'ın tam sürümü çıktı
2013 | 🚁 | Grand Theft Auto V çıktı
2017 | 🏝️ | Fortnite çıktı
''', 'Oyun tarihinin dönemleri', [
    'Video oyunlarının ilk dönemi salon makineleriyle başlar: Pong (1972), Space Invaders (1978) ve Pac-Man (1980). 1980\'lerin '
    'ortasında Nintendo\'nun konsolu oyunu eve taşıdı, Game Boy ise cebe soktu. 1990\'larda bilgisayarların güçlenmesiyle Doom '
    've Half-Life birinci şahıs nişancı türünü şekillendirdi.',
    '2000\'lerde çevrim içi dünyalar ve hareket algılamalı konsollar, sonrasında akıllı telefon oyunları yeni oyuncular '
    'kazandırdı. Minecraft\'ın iki farklı tarihi olduğuna dikkat: ilk açık sürümü 2009\'da, tam sürümü 2011\'de yayımlandı. '
    'Kartta bu yüzden "tam sürüm" yazıyor.'])

_secmeli('Video Oyunları Bilgi Testi', 'Oyun', 'oyun_bilgi',
         'GTA\'yı kim yaptı, Tetris nereden çıktı? Oyun dünyası hakkında 12 soru.',
         'Oynadığın oyunların arkasındaki stüdyoları ve hikâyeleri biliyor musun? Türkiye\'den çıkan bir dünya markası da '
         'soruların arasında.', '''
Grand Theft Auto serisini hangi şirket yayımlıyor? | Rockstar Games | Ubisoft | Electronic Arts | Activision | Seri, İskoçya'daki DMA Design stüdyosunda doğdu; stüdyo daha sonra Rockstar North adını aldı.
The Witcher 3'ü geliştiren CD Projekt Red hangi ülkenin stüdyosudur? | Polonya | Çekya | Ukrayna | Almanya | Oyunlar, Polonyalı yazar Andrzej Sapkowski'nin kitaplarından uyarlandı.
Mount & Blade serisini geliştiren TaleWorlds'ün merkezi hangi şehirdedir? | Ankara | İstanbul | İzmir | Eskişehir | Stüdyo ODTÜ Teknokent'te büyüdü; serinin ikinci oyunu Bannerlord'dur.
Tetris'i kim tasarladı? | Aleksey Pajitnov | Şigeru Miyamoto | Hideo Kojima | Nolan Bushnell | Pajitnov oyunu 1980'lerin ortasında Moskova'daki Bilimler Akademisi'nde çalışırken geliştirdi.
Elden Ring'i hangi stüdyo geliştirdi? | FromSoftware | Capcom | Square Enix | Konami | Dünyasının oluşturulmasına yazar George R. R. Martin de katkı verdi.
The Legend of Zelda serisinde oynadığımız kahramanın adı nedir? | Link | Zelda | Ganon | Epona | Zelda, serinin prensesidir. Epona ise Link'in atıdır.
Pac-Man'de kaç hayalet vardır? | 4 | 3 | 5 | 6 | İngilizce adları Blinky, Pinky, Inky ve Clyde'dır; her biri farklı bir kovalama davranışına sahiptir.
Minecraft'ı geliştiren Mojang'ı 2014'te hangi şirket satın aldı? | Microsoft | Sony | Google | Nintendo | Oyunu İsveçli Markus Persson başlattı. Minecraft dünyanın en çok satan video oyunudur.
The Last of Us'ı hangi stüdyo geliştirdi? | Naughty Dog | Insomniac Games | Santa Monica Studio | Guerrilla Games | Stüdyo, Crash Bandicoot ve Uncharted serileriyle de bilinir.
Fortnite'ı hangi şirket geliştirdi? | Epic Games | Riot Games | Valve | Blizzard | Epic aynı zamanda birçok oyunda kullanılan Unreal Engine'in geliştiricisidir.
Super Mario'nun mesleği genellikle nedir? | Tesisatçı | Aşçı | İtfaiyeci | Şoför | Karakter ilk kez 1981'de Donkey Kong'da göründü ve o zaman marangoz olarak tanıtılmıştı.
Assassin's Creed serisini hangi şirket yayımlıyor? | Ubisoft | Rockstar Games | Bethesda | Capcom | Serinin 2011 tarihli Revelations oyunu büyük ölçüde İstanbul'da geçer.
''', 'Geliştirici ile yayıncı farkı', [
    'Oyun dünyasında geliştirici oyunu yapan, yayıncı ise finansman, dağıtım ve tanıtımı üstlenen taraftır. Bazen ikisi aynı '
    'şirkettir: Epic Games, Fortnite\'ı hem geliştirir hem yayımlar. Bazen de ayrılır: Elden Ring\'i FromSoftware geliştirdi, '
    'Japonya dışında Bandai Namco yayımladı. Soruda hangisinin istendiğine dikkat et.',
    'Türkiye\'nin oyun tarihindeki önemli isimlerden biri Mount & Blade\'dir. Seri, Armağan Yavuz ile İpek Yavuz\'un küçük '
    'projesi olarak başladı ve dünya çapında bir topluluk kazandı. Karakterleri görselden tanımayı denemek için '
    '<a href="/oyun/87">Karaktere Göre Oyunu Tahmin Et!</a> testine bakabilirsin.'])

# ---------------------------------------------------------------------------
# COĞRAFYA
# ---------------------------------------------------------------------------
_ekle('listeyi_tamamla', 'Güney Amerika Ülkelerini Say', 'Coğrafya', 'guney_amerika',
      'Kıtadaki 12 bağımsız ülkenin hepsini 3 dakikada yazabilir misin?',
      {'sure': 180, 'yonerge': 'Bir ülke adı yaz',
       'ogeler': [{'ad': ad, 'kabul': kabul} for ad, kabul in (
           ('Arjantin', ['Argentina']), ('Bolivya', ['Bolivia']), ('Brezilya', ['Brasil', 'Brazil']), ('Ekvador', ['Ecuador']),
           ('Guyana', []), ('Kolombiya', ['Colombia']), ('Paraguay', []), ('Peru', []), ('Surinam', ['Suriname']),
           ('Şili', ['Chile']), ('Uruguay', []), ('Venezuela', ['Venezüella']))],
       'tanitim': 'Brezilya ve Arjantin kolay, peki ya geri kalan on ülke? Güney Amerika\'da 12 bağımsız ülke var ve hepsini '
                  'yazmak için 3 dakikan bulunuyor. Doğru yazdığın ülke kendiliğinden listeye eklenir.'},
      'On iki ülke ve bir istisna', [
    'Güney Amerika\'daki 12 bağımsız ülkenin dokuzunda İspanyolca resmî dildir. Brezilya\'da Portekizce, Guyana\'da İngilizce, '
    'Surinam\'da ise Felemenkçe konuşulur. Kuzeydoğudaki Fransız Guyanası bağımsız bir ülke değil, Fransa\'nın denizaşırı '
    'bölgesidir; bu yüzden listede yer almaz.',
    'Hepsini hatırlamak için kıtayı çevreleyerek ilerle: kuzeyde Kolombiya, Venezuela, Guyana ve Surinam; batı kıyısında '
    'Ekvador, Peru ve Şili; güneyde Arjantin ve Uruguay; doğuda Brezilya. Geriye denize kıyısı olmayan iki ülke kalır: Bolivya '
    've Paraguay. Avrupa\'da devam etmek istersen <a href="/oyun/58">Avrupa Birliği Ülkelerini Say</a> testini dene.'])
