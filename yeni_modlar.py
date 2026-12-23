"""Yeni oyun modlarının hazır testleri.

Her deploy'da app.py açılışta varsayilan_testleri_esitle() çağırır:
- Test yoksa eklenir.
- Varsa ve içerik/açıklama/kapak değiştiyse güncellenir (oynanma sayısı korunur).

Testler başlık + oyun modu ikilisiyle eşleşir; başlığı değiştirirsen yeni test olarak eklenir.
"""
import json

KAPAK = '/static/img/modlar/{}.png'


def _il(ad, *kabul):
    return {'ad': ad, 'kabul': list(kabul)}


# ---------------------------------------------------------------------------
# 1) KİŞİLİK TESTİ — doğru cevap yok, seçimler bir sonuca götürür
# ---------------------------------------------------------------------------
MEVKI_TESTI = {
    'tanitim': ('Sahada hangi mevkide oynardın? Bu kişilik testinde futbolla ilgili ve ilgisiz sekiz soruya '
                'içinden geldiği gibi cevap veriyorsun; seçimlerin seni kaleci, defans, orta saha ya da forvet '
                'sonucuna götürüyor. Doğru ya da yanlış cevap yok. Sonucunu paylaş, arkadaşların hangi mevkide '
                'çıkacak gör; bir maçlık kadro bile kurabilirsiniz.'),
    'sonuclar': {
        'kaleci': {'ad': 'Kaleci', 'emoji': '🧤',
                   'aciklama': 'Sakin, soğukkanlı ve güvenilirsin. Herkes panik yaparken son çizgiyi sen tutarsın; '
                               'arkadaş grubunun "bir şey olursa onu ararız" dediği kişi sensin.'},
        'defans': {'ad': 'Defans', 'emoji': '🛡️',
                   'aciklama': 'Sadık, disiplinli ve koruyucusun. Gösterişi sevmezsin ama sen olmadan hiçbir plan '
                               'ayakta kalmaz. Sevdiklerin için her topa kafa atarsın.'},
        'ortasaha': {'ad': 'Orta Saha', 'emoji': '🧠',
                     'aciklama': 'Oyunu okuyan, herkesi birbirine bağlayan sensin. Plan yapmayı, organize etmeyi ve '
                                 'doğru anda doğru pası vermeyi seversin.'},
        'forvet': {'ad': 'Forvet', 'emoji': '⚡',
                   'aciklama': 'Cesur, hırslı ve sahnenin ortasındasın. Risk almaktan korkmazsın; son sözü sen söylemek, '
                               'golü sen atmak istersin.'},
    },
    'sorular': [
        {'metin': 'Cumartesi akşamı planın ne?', 'secenekler': [
            {'metin': 'Evde film, battaniye, sessizlik', 'sonuc': 'kaleci'},
            {'metin': 'Yakın arkadaşlarla sakin bir sofra', 'sonuc': 'defans'},
            {'metin': 'Herkesi toplayıp bir plan kurarım', 'sonuc': 'ortasaha'},
            {'metin': 'Nerede eğlence varsa oradayım', 'sonuc': 'forvet'}]},
        {'metin': 'Grup ödevinde hangi rolü alırsın?', 'secenekler': [
            {'metin': 'Son kontrolü yapan, hataları yakalayan', 'sonuc': 'kaleci'},
            {'metin': 'En sıkıcı kısmı üstlenen', 'sonuc': 'defans'},
            {'metin': 'İş bölümünü yapan', 'sonuc': 'ortasaha'},
            {'metin': 'Sunumu yapan', 'sonuc': 'forvet'}]},
        {'metin': 'Bir tartışmada genelde ne yaparsın?', 'secenekler': [
            {'metin': 'Dinlerim, son anda tek cümle söylerim', 'sonuc': 'kaleci'},
            {'metin': 'Haklı olanın yanında dururum', 'sonuc': 'defans'},
            {'metin': 'Ortayı bulmaya çalışırım', 'sonuc': 'ortasaha'},
            {'metin': 'Sonuna kadar kendi fikrimi savunurum', 'sonuc': 'forvet'}]},
        {'metin': 'Seni en iyi anlatan hayvan hangisi?', 'secenekler': [
            {'metin': 'Baykuş', 'sonuc': 'kaleci'},
            {'metin': 'Ayı', 'sonuc': 'defans'},
            {'metin': 'Yunus', 'sonuc': 'ortasaha'},
            {'metin': 'Çita', 'sonuc': 'forvet'}]},
        {'metin': 'Bir oyunda en çok neyden keyif alırsın?', 'secenekler': [
            {'metin': 'Rakibin hamlesini boşa çıkarmaktan', 'sonuc': 'kaleci'},
            {'metin': 'Takımı ayakta tutmaktan', 'sonuc': 'defans'},
            {'metin': 'Strateji kurmaktan', 'sonuc': 'ortasaha'},
            {'metin': 'Kazandıran hamleyi yapmaktan', 'sonuc': 'forvet'}]},
        {'metin': 'Telefonunda en çok ne var?', 'secenekler': [
            {'metin': 'Notlar ve hatırlatıcılar', 'sonuc': 'kaleci'},
            {'metin': 'Aile ve arkadaş fotoğrafları', 'sonuc': 'defans'},
            {'metin': 'Takvim ve grup sohbetleri', 'sonuc': 'ortasaha'},
            {'metin': 'Kendi videoların ve hikâyelerin', 'sonuc': 'forvet'}]},
        {'metin': 'Son dakika, maç berabere. Ne hissedersin?', 'secenekler': [
            {'metin': 'Odaklanırım, hiçbir şey kaçmaz', 'sonuc': 'kaleci'},
            {'metin': 'Ne olursa olsun yenilmeyiz', 'sonuc': 'defans'},
            {'metin': 'Son pası kime atacağımı düşünürüm', 'sonuc': 'ortasaha'},
            {'metin': 'Topu bana verin!', 'sonuc': 'forvet'}]},
        {'metin': 'Arkadaşların seni nasıl tarif eder?', 'secenekler': [
            {'metin': 'Güvenilir', 'sonuc': 'kaleci'},
            {'metin': 'Sadık', 'sonuc': 'defans'},
            {'metin': 'Akıllı', 'sonuc': 'ortasaha'},
            {'metin': 'Enerjik', 'sonuc': 'forvet'}]},
    ],
}

YEMEK_TESTI = {
    'tanitim': ('Mutfağımızın en sevilen lezzetlerinden hangisi senin karakterini anlatıyor? Bu kişilik testinde '
                'gündelik hayattan sekiz soruya cevap veriyorsun; seçimlerin seni lahmacun, mantı, baklava ya da '
                'menemen sonucuna götürüyor. Doğru cevap yok, sadece sen varsın. Sonucunu paylaş ve arkadaş '
                'grubunun sofrasını tamamla.'),
    'sonuclar': {
        'lahmacun': {'ad': 'Lahmacun', 'emoji': '🌯',
                     'aciklama': 'Pratik, sosyal ve her ortama uyumlusun. Planı son dakikada yaparsın ama yine de '
                                 'herkesin aklında kalan sen olursun.'},
        'manti': {'ad': 'Mantı', 'emoji': '🥟',
                  'aciklama': 'Sabırlı, detaycı ve emek verensin. Küçük şeylere özen gösterirsin; '
                              'senin hazırladığın her şeyde bir parça ruh vardır.'},
        'baklava': {'ad': 'Baklava', 'emoji': '🍯',
                    'aciklama': 'Tatlı, cömert ve biraz da gösterişlisin. Özel günlerin vazgeçilmezisin; '
                                'insanları mutlu etmek seni de mutlu eder.'},
        'menemen': {'ad': 'Menemen', 'emoji': '🍳',
                    'aciklama': 'Samimi, doğal ve ev gibisin. Gösterişe ihtiyacın yok; '
                                'yanında herkes kendini rahat hisseder. (Soğanlı mı soğansız mı, o da ayrı konu.)'},
    },
    'sorular': [
        {'metin': 'Sabah ilk iş ne yaparsın?', 'secenekler': [
            {'metin': 'Telefonu kontrol edip çıkarım', 'sonuc': 'lahmacun'},
            {'metin': 'Günün planını yaparım', 'sonuc': 'manti'},
            {'metin': 'Kendime güzel bir kahve hazırlarım', 'sonuc': 'baklava'},
            {'metin': 'Uzun ve tembel bir kahvaltı', 'sonuc': 'menemen'}]},
        {'metin': 'Tatil tercihin?', 'secenekler': [
            {'metin': 'Şehir şehir gezerim', 'sonuc': 'lahmacun'},
            {'metin': 'Her şeyi önceden planlanmış bir rota', 'sonuc': 'manti'},
            {'metin': 'Lüks bir otel', 'sonuc': 'baklava'},
            {'metin': 'Köy evi, bahçe, sessizlik', 'sonuc': 'menemen'}]},
        {'metin': 'Bir arkadaşın doğum günü yaklaşıyor. Ne yaparsın?', 'secenekler': [
            {'metin': 'Herkesi toplayıp sürpriz yaparım', 'sonuc': 'lahmacun'},
            {'metin': 'Elimle bir hediye hazırlarım', 'sonuc': 'manti'},
            {'metin': 'Şık bir hediye alırım', 'sonuc': 'baklava'},
            {'metin': 'Evde onun sevdiği yemekleri pişiririm', 'sonuc': 'menemen'}]},
        {'metin': 'En sevdiğin mevsim?', 'secenekler': [
            {'metin': 'Yaz', 'sonuc': 'lahmacun'},
            {'metin': 'Sonbahar', 'sonuc': 'manti'},
            {'metin': 'Kış', 'sonuc': 'baklava'},
            {'metin': 'İlkbahar', 'sonuc': 'menemen'}]},
        {'metin': 'Bir sorunla karşılaşınca ilk tepkin?', 'secenekler': [
            {'metin': 'Hemen pratik bir çözüm bulurum', 'sonuc': 'lahmacun'},
            {'metin': 'Adım adım analiz ederim', 'sonuc': 'manti'},
            {'metin': 'Biraz dram yapar, sonra hallederim', 'sonuc': 'baklava'},
            {'metin': 'Sakin kalırım, zamanla çözülür', 'sonuc': 'menemen'}]},
        {'metin': 'Hangi kelime seni anlatır?', 'secenekler': [
            {'metin': 'Hızlı', 'sonuc': 'lahmacun'},
            {'metin': 'Titiz', 'sonuc': 'manti'},
            {'metin': 'Cömert', 'sonuc': 'baklava'},
            {'metin': 'Sıcak', 'sonuc': 'menemen'}]},
        {'metin': 'Akşam yemeği için hangisi?', 'secenekler': [
            {'metin': 'Dışarıda, ayaküstü bir şeyler', 'sonuc': 'lahmacun'},
            {'metin': 'Saatlerce emek verilmiş bir yemek', 'sonuc': 'manti'},
            {'metin': 'Güzel bir restoranda rezervasyon', 'sonuc': 'baklava'},
            {'metin': 'Ne varsa tavaya at, ekmeği banarız', 'sonuc': 'menemen'}]},
        {'metin': 'Bir filmde hangi karakter olurdun?', 'secenekler': [
            {'metin': 'Herkesi güldüren yan karakter', 'sonuc': 'lahmacun'},
            {'metin': 'Planı kuran dahi', 'sonuc': 'manti'},
            {'metin': 'Başrol', 'sonuc': 'baklava'},
            {'metin': 'Herkesin sırdaşı', 'sonuc': 'menemen'}]},
    ],
}

# ---------------------------------------------------------------------------
# 2) LİSTEYİ TAMAMLA — süre bitmeden listedeki her şeyi yaz
# ---------------------------------------------------------------------------
ILLER = [
    _il('Adana'), _il('Adıyaman'), _il('Afyonkarahisar', 'Afyon'), _il('Ağrı'), _il('Amasya'), _il('Ankara'),
    _il('Antalya'), _il('Artvin'), _il('Aydın'), _il('Balıkesir'), _il('Bilecik'), _il('Bingöl'), _il('Bitlis'),
    _il('Bolu'), _il('Burdur'), _il('Bursa'), _il('Çanakkale'), _il('Çankırı'), _il('Çorum'), _il('Denizli'),
    _il('Diyarbakır'), _il('Edirne'), _il('Elazığ'), _il('Erzincan'), _il('Erzurum'), _il('Eskişehir'),
    _il('Gaziantep', 'Antep'), _il('Giresun'), _il('Gümüşhane'), _il('Hakkari', 'Hakkâri'), _il('Hatay', 'Antakya'),
    _il('Isparta'), _il('Mersin', 'İçel'), _il('İstanbul'), _il('İzmir'), _il('Kars'), _il('Kastamonu'),
    _il('Kayseri'), _il('Kırklareli'), _il('Kırşehir'), _il('Kocaeli', 'İzmit'), _il('Konya'), _il('Kütahya'),
    _il('Malatya'), _il('Manisa'), _il('Kahramanmaraş', 'Maraş'), _il('Mardin'), _il('Muğla'), _il('Muş'),
    _il('Nevşehir'), _il('Niğde'), _il('Ordu'), _il('Rize'), _il('Sakarya', 'Adapazarı'), _il('Samsun'),
    _il('Siirt'), _il('Sinop'), _il('Sivas'), _il('Tekirdağ'), _il('Tokat'), _il('Trabzon'), _il('Tunceli'),
    _il('Şanlıurfa', 'Urfa'), _il('Uşak'), _il('Van'), _il('Yozgat'), _il('Zonguldak'), _il('Aksaray'),
    _il('Bayburt'), _il('Karaman'), _il('Kırıkkale'), _il('Batman'), _il('Şırnak'), _il('Bartın'),
    _il('Ardahan'), _il('Iğdır'), _il('Yalova'), _il('Karabük'), _il('Kilis'), _il('Osmaniye'), _il('Düzce'),
]
for _no, _oge in enumerate(ILLER, 1):
    _oge['etiket'] = f'{_no:02d}'

AB_ULKELERI = [
    _il('Almanya'), _il('Avusturya'), _il('Belçika'), _il('Bulgaristan'), _il('Çekya', 'Çek Cumhuriyeti', 'Çekya Cumhuriyeti'),
    _il('Danimarka'), _il('Estonya'), _il('Finlandiya'), _il('Fransa'), _il('Hırvatistan'), _il('Hollanda'),
    _il('İrlanda'), _il('İspanya'), _il('İsveç'), _il('İtalya'), _il('Kıbrıs', 'GKRY', 'Güney Kıbrıs'),
    _il('Letonya'), _il('Litvanya'), _il('Lüksemburg'), _il('Macaristan'), _il('Malta'), _il('Polonya'),
    _il('Portekiz'), _il('Romanya'), _il('Slovakya'), _il('Slovenya'), _il('Yunanistan'),
]

SUPER_LIG_SAMPIYONLARI = [
    _il('Galatasaray', 'GS', 'Cimbom'), _il('Fenerbahçe', 'FB', 'Fener'), _il('Beşiktaş', 'BJK'),
    _il('Trabzonspor', 'TS'), _il('Bursaspor'), _il('Başakşehir', 'İstanbul Başakşehir', 'Medipol Başakşehir'),
]

# ---------------------------------------------------------------------------
# 3) KARİYER YOLU — günlük: kulüp geçmişinden futbolcuyu bul
# ---------------------------------------------------------------------------
def _kariyer(cevap, ulke, mevki, kulupler, *kabul):
    return {'cevap': cevap, 'ulke': ulke, 'mevki': mevki, 'kulupler': kulupler, 'kabul': [cevap, *kabul]}


KARIYERLER = [
    _kariyer('Hakan Şükür', 'Türkiye', 'Forvet',
             ['Sakaryaspor', 'Bursaspor', 'Galatasaray', 'Torino', 'Galatasaray', 'Inter', 'Parma',
              'Blackburn Rovers', 'Galatasaray'], 'Hakan Sukur'),
    _kariyer('Gheorghe Hagi', 'Romanya', 'Orta saha',
             ['Farul Constanța', 'Sportul Studențesc', 'Steaua Bükreş', 'Real Madrid', 'Brescia', 'Barcelona',
              'Galatasaray'], 'Hagi'),
    _kariyer('Arda Turan', 'Türkiye', 'Orta saha',
             ['Galatasaray', 'Manisaspor', 'Galatasaray', 'Atlético Madrid', 'Barcelona', 'Başakşehir', 'Galatasaray'],
             'Arda'),
    _kariyer('Zlatan Ibrahimović', 'İsveç', 'Forvet',
             ['Malmö FF', 'Ajax', 'Juventus', 'Inter', 'Barcelona', 'AC Milan', 'Paris Saint-Germain',
              'Manchester United', 'LA Galaxy', 'AC Milan'], 'Zlatan', 'Ibrahimovic', 'İbrahimoviç'),
    _kariyer('Emre Belözoğlu', 'Türkiye', 'Orta saha',
             ['Galatasaray', 'Inter', 'Newcastle United', 'Fenerbahçe', 'Atlético Madrid', 'Fenerbahçe',
              'Başakşehir', 'Fenerbahçe'], 'Emre', 'Belözoğlu'),
    _kariyer('Wesley Sneijder', 'Hollanda', 'Orta saha',
             ['Ajax', 'Real Madrid', 'Inter', 'Galatasaray', 'Nice', 'Al-Gharafa'], 'Sneijder'),
    _kariyer('Mesut Özil', 'Almanya', 'Orta saha',
             ['Schalke 04', 'Werder Bremen', 'Real Madrid', 'Arsenal', 'Fenerbahçe', 'Başakşehir'], 'Özil', 'Ozil'),
    _kariyer('Didier Drogba', 'Fildişi Sahili', 'Forvet',
             ['Le Mans', 'Guingamp', 'Marseille', 'Chelsea', 'Shanghai Shenhua', 'Galatasaray', 'Chelsea',
              'Montreal Impact', 'Phoenix Rising'], 'Drogba'),
    _kariyer('Nihat Kahveci', 'Türkiye', 'Forvet',
             ['Beşiktaş', 'Real Sociedad', 'Villarreal', 'Beşiktaş'], 'Nihat'),
    _kariyer('Luis Suárez', 'Uruguay', 'Forvet',
             ['Nacional', 'Groningen', 'Ajax', 'Liverpool', 'Barcelona', 'Atlético Madrid', 'Nacional', 'Grêmio',
              'Inter Miami'], 'Suarez', 'Suárez'),
    _kariyer('Robin van Persie', 'Hollanda', 'Forvet',
             ['Feyenoord', 'Arsenal', 'Manchester United', 'Fenerbahçe', 'Feyenoord'], 'Van Persie', 'RVP'),
    _kariyer('Hamit Altıntop', 'Türkiye', 'Orta saha',
             ['Wattenscheid 09', 'Schalke 04', 'Bayern Münih', 'Real Madrid', 'Galatasaray', 'Darmstadt 98'],
             'Hamit', 'Altıntop'),
    _kariyer('Cristiano Ronaldo', 'Portekiz', 'Forvet',
             ['Sporting CP', 'Manchester United', 'Real Madrid', 'Juventus', 'Manchester United', 'Al-Nassr'],
             'Ronaldo', 'CR7'),
    _kariyer('Ricardo Quaresma', 'Portekiz', 'Kanat',
             ['Sporting CP', 'Barcelona', 'Porto', 'Inter', 'Chelsea', 'Beşiktaş', 'Al-Ahli', 'Porto', 'Beşiktaş',
              'Kasımpaşa', 'Vitória Guimarães'], 'Quaresma'),
    _kariyer('Rüştü Reçber', 'Türkiye', 'Kaleci',
             ['Antalyaspor', 'Fenerbahçe', 'Barcelona', 'Fenerbahçe', 'Beşiktaş'], 'Rüştü', 'Rustu'),
    _kariyer('Ronaldinho', 'Brezilya', 'Orta saha',
             ['Grêmio', 'Paris Saint-Germain', 'Barcelona', 'AC Milan', 'Flamengo', 'Atlético Mineiro', 'Querétaro',
              'Fluminense'], 'Ronaldinho Gaúcho'),
    _kariyer('Nuri Şahin', 'Türkiye', 'Orta saha',
             ['Borussia Dortmund', 'Feyenoord', 'Borussia Dortmund', 'Real Madrid', 'Liverpool', 'Borussia Dortmund',
              'Werder Bremen', 'Antalyaspor'], 'Nuri', 'Nuri Sahin'),
    _kariyer('Mauro Icardi', 'Arjantin', 'Forvet',
             ['Sampdoria', 'Inter', 'Paris Saint-Germain', 'Galatasaray'], 'Icardi', 'İcardi'),
    _kariyer('Arjen Robben', 'Hollanda', 'Kanat',
             ['Groningen', 'PSV', 'Chelsea', 'Real Madrid', 'Bayern Münih', 'Groningen'], 'Robben'),
    _kariyer("Samuel Eto'o", 'Kamerun', 'Forvet',
             ['Real Madrid', 'Mallorca', 'Barcelona', 'Inter', 'Anzhi', 'Chelsea', 'Everton', 'Sampdoria',
              'Antalyaspor', 'Konyaspor', 'Qatar SC'], 'Etoo', "Eto'o"),
    _kariyer('Thierry Henry', 'Fransa', 'Forvet',
             ['Monaco', 'Juventus', 'Arsenal', 'Barcelona', 'New York Red Bulls', 'Arsenal', 'New York Red Bulls'],
             'Henry'),
    _kariyer('Dries Mertens', 'Belçika', 'Forvet',
             ['AGOVV Apeldoorn', 'Utrecht', 'PSV', 'Napoli', 'Galatasaray'], 'Mertens'),
    _kariyer('Kaká', 'Brezilya', 'Orta saha',
             ['São Paulo', 'AC Milan', 'Real Madrid', 'AC Milan', 'Orlando City', 'São Paulo', 'Orlando City'], 'Kaka'),
    _kariyer('Zinedine Zidane', 'Fransa', 'Orta saha',
             ['Cannes', 'Bordeaux', 'Juventus', 'Real Madrid'], 'Zidane', 'Zizou'),
    _kariyer('Gianluigi Buffon', 'İtalya', 'Kaleci',
             ['Parma', 'Juventus', 'Paris Saint-Germain', 'Juventus', 'Parma'], 'Buffon', 'Gigi Buffon'),
    _kariyer('Andrea Pirlo', 'İtalya', 'Orta saha',
             ['Brescia', 'Inter', 'Reggina', 'Brescia', 'AC Milan', 'Juventus', 'New York City FC'], 'Pirlo'),
]

# ---------------------------------------------------------------------------
# 4) ZAMAN ÇİZELGESİ — kartları doğru yıla yerleştir
# ---------------------------------------------------------------------------
def _olay(ad, yil, emoji):
    return {'ad': ad, 'yil': yil, 'emoji': emoji}


TEKNOLOJI_TARIHI = [
    _olay('Microsoft kuruldu', 1975, '🪟'), _olay('Apple kuruldu', 1976, '🍎'),
    _olay('İlk web sitesi yayına girdi', 1991, '🌐'), _olay('İlk PlayStation Japonya\'da satışa çıktı', 1994, '🎮'),
    _olay('Windows 95 çıktı', 1995, '💾'), _olay('Netflix kuruldu', 1997, '🎬'), _olay('Google kuruldu', 1998, '🔍'),
    _olay('Wikipedia yayına girdi', 2001, '📚'), _olay('Facebook kuruldu', 2004, '👍'), _olay('YouTube kuruldu', 2005, '▶️'),
    _olay('Twitter kuruldu', 2006, '🐦'), _olay('İlk iPhone tanıtıldı', 2007, '📱'),
    _olay('İlk Android telefon satışa çıktı', 2008, '🤖'), _olay('WhatsApp kuruldu', 2009, '💬'),
    _olay('Instagram yayınlandı', 2010, '📸'), _olay('ChatGPT yayınlandı', 2022, '🧠'),
]

TURKIYE_TARIHI = [
    _olay('Malazgirt Meydan Muharebesi', 1071, '⚔️'), _olay('Osmanlı Devleti\'nin kuruluşu', 1299, '🏰'),
    _olay('İstanbul\'un Fethi', 1453, '🕌'), _olay('Lale Devri başladı', 1718, '🌷'),
    _olay('Tanzimat Fermanı ilan edildi', 1839, '📜'), _olay('I. Meşrutiyet ilan edildi', 1876, '🏛️'),
    _olay('Çanakkale Deniz Zaferi', 1915, '⚓'), _olay('TBMM açıldı', 1920, '🇹🇷'),
    _olay('Cumhuriyet ilan edildi', 1923, '🎉'), _olay('Harf Devrimi', 1928, '🔤'),
    _olay('Kadınlara milletvekili seçme ve seçilme hakkı', 1934, '🗳️'), _olay('Atatürk\'ün vefatı', 1938, '🖤'),
    _olay('Türkiye NATO\'ya katıldı', 1952, '🤝'), _olay('Boğaziçi Köprüsü açıldı', 1973, '🌉'),
    _olay('Türkiye Eurovision\'u kazandı', 2003, '🎤'), _olay('Marmaray açıldı', 2013, '🚆'),
]

TURK_FUTBOLU_TARIHI = [
    _olay('Beşiktaş kuruldu', 1903, '🦅'), _olay('Galatasaray kuruldu', 1905, '🦁'),
    _olay('Fenerbahçe kuruldu', 1907, '🐤'), _olay('Türkiye ilk kez Dünya Kupası\'nda', 1954, '🌍'),
    _olay('Milli Lig (bugünkü Süper Lig) başladı', 1959, '🏟️'), _olay('Trabzonspor kuruldu', 1967, '🌊'),
    _olay('Trabzonspor ilk şampiyonluğunu kazandı', 1976, '🏆'), _olay('Galatasaray UEFA Kupası\'nı kazandı', 2000, '🥇'),
    _olay('Türkiye Dünya Kupası\'nda üçüncü oldu', 2002, '🥉'), _olay('Türkiye EURO 2008\'de yarı finale çıktı', 2008, '🇪🇺'),
    _olay('Bursaspor şampiyon oldu', 2010, '🐊'), _olay('Başakşehir şampiyon oldu', 2020, '🦉'),
]

# ---------------------------------------------------------------------------
# 5) DÖRTLÜ GRUPLAR — günlük: 16 kelimeyi gizli bağlantılarına göre 4 gruba ayır
# ---------------------------------------------------------------------------
def _grup(ad, *ogeler):
    return {'ad': ad, 'ogeler': list(ogeler)}


DORTLU_BULMACALAR = [
    [_grup('İstanbul ilçeleri', 'Kadıköy', 'Sarıyer', 'Fatih', 'Beşiktaş'),
     _grup('Süper Lig kulüpleri', 'Galatasaray', 'Trabzonspor', 'Konyaspor', 'Kasımpaşa'),
     _grup('Gezegenler', 'Merkür', 'Venüs', 'Mars', 'Satürn'),
     _grup('Türk tatlıları', 'Baklava', 'Künefe', 'Sütlaç', 'Aşure')],
    [_grup('Meyveler', 'Elma', 'Armut', 'Ayva', 'Kiraz'),
     _grup('Telefon markaları', 'Apple', 'Samsung', 'Xiaomi', 'Huawei'),
     _grup('Renkler', 'Mor', 'Turuncu', 'Lacivert', 'Bordo'),
     _grup('Türk müzik aletleri', 'Bağlama', 'Ney', 'Kanun', 'Darbuka')],
    [_grup('Satranç taşları', 'Şah', 'Vezir', 'Fil', 'At'),
     _grup('Vahşi hayvanlar', 'Aslan', 'Kaplan', 'Zürafa', 'Kurt'),
     _grup('Kâğıt oyunları', 'Batak', 'Pişti', 'Poker', 'Blackjack'),
     _grup('Futbol mevkileri', 'Kaleci', 'Stoper', 'Bek', 'Forvet')],
    [_grup('Burçlar', 'Koç', 'Boğa', 'Yengeç', 'Akrep'),
     _grup('Evcil hayvanlar', 'Kedi', 'Köpek', 'Tavşan', 'Muhabbet kuşu'),
     _grup('Mevsimler', 'İlkbahar', 'Yaz', 'Sonbahar', 'Kış'),
     _grup('Yönler', 'Kuzey', 'Güney', 'Doğu', 'Batı')],
    [_grup('Kahve çeşitleri', 'Espresso', 'Latte', 'Americano', 'Cappuccino'),
     _grup('İtalyan şehirleri', 'Roma', 'Milano', 'Napoli', 'Torino'),
     _grup('Makarna türleri', 'Spagetti', 'Penne', 'Lazanya', 'Fettuccine'),
     _grup('Ressamlar', 'Da Vinci', 'Picasso', 'Van Gogh', 'Dalí')],
    [_grup('Türkiye\'yi çevreleyen denizler', 'Karadeniz', 'Akdeniz', 'Ege', 'Marmara'),
     _grup('Göller', 'Van', 'Tuz', 'Eğirdir', 'Beyşehir'),
     _grup('Dağlar', 'Ağrı', 'Erciyes', 'Uludağ', 'Palandöken'),
     _grup('Nehirler', 'Fırat', 'Dicle', 'Kızılırmak', 'Sakarya')],
    [_grup('Müzik türleri', 'Rock', 'Caz', 'Rap', 'Pop'),
     _grup('Takım sporları', 'Basketbol', 'Voleybol', 'Hentbol', 'Su topu'),
     _grup('Değerli taşlar', 'Elmas', 'Yakut', 'Zümrüt', 'Safir'),
     _grup('Para birimleri', 'Dolar', 'Euro', 'Yen', 'Sterlin')],
    [_grup('Organlar', 'Kalp', 'Akciğer', 'Böbrek', 'Karaciğer'),
     _grup('İskambil renkleri', 'Kupa', 'Maça', 'Karo', 'Sinek'),
     _grup('Böcekler', 'Arı', 'Karınca', 'Kelebek', 'Uğur böceği'),
     _grup('Mutfak eşyaları', 'Tencere', 'Tava', 'Kepçe', 'Rende')],
    [_grup('Türk şarkıcılar', 'Tarkan', 'Sezen Aksu', 'Ajda Pekkan', 'Barış Manço'),
     _grup('Türk rapçiler', 'Ezhel', 'Ceza', 'Sagopa Kajmer', 'Ben Fero'),
     _grup('Türk futbolcular', 'Arda Turan', 'Hakan Şükür', 'Rüştü Reçber', 'Nihat Kahveci'),
     _grup('Yönetmenler', 'Nuri Bilge Ceylan', 'Fatih Akın', 'Ferzan Özpetek', 'Çağan Irmak')],
    [_grup('Metaller', 'Demir', 'Bakır', 'Çinko', 'Kalay'),
     _grup('Hafta içi günler', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe'),
     _grup('Yılın ilk ayları', 'Ocak', 'Şubat', 'Mart', 'Nisan'),
     _grup('Dev gezegenler', 'Jüpiter', 'Satürn', 'Uranüs', 'Neptün')],
]

# ---------------------------------------------------------------------------
# 6) EMOJİDEN BİL — emojilere bakıp doğru cevabı seç
# ---------------------------------------------------------------------------
def _emoji(emoji, cevap):
    return {'emoji': emoji, 'cevap': cevap}


EMOJI_FILMLER = [
    _emoji('🚢🧊💔', 'Titanik'), _emoji('🦁👑', 'Aslan Kral'), _emoji('🧙‍♂️⚡👓', 'Harry Potter'),
    _emoji('🕷️🧑', 'Örümcek Adam'), _emoji('🦖🏝️🚙', 'Jurassic Park'), _emoji('🧸🤠🚀', 'Oyuncak Hikayesi'),
    _emoji('🐠🔍🌊', 'Kayıp Balık Nemo'), _emoji('❄️👸⛄', 'Karlar Ülkesi'), _emoji('🦇🃏🌃', 'Kara Şövalye'),
    _emoji('💍🌋🧝', 'Yüzüklerin Efendisi'), _emoji('👻🚫🔫', 'Hayalet Avcıları'),
    _emoji('🍫🏭🎩', 'Charlie\'nin Çikolata Fabrikası'),
]
EMOJI_FILMLER_YEDEK = ['Avatar', 'Matrix', 'Shrek', 'Yıldız Savaşları', 'Gladyatör', 'Baba', 'Başlangıç', 'Joker']

EMOJI_ATASOZLERI = [
    _emoji('💧💧➡️🌊', 'Damlaya damlaya göl olur'), _emoji('👋 vs 👋👋🔊', 'Bir elin nesi var, iki elin sesi var'),
    _emoji('🔥🔨⚙️', 'Demir tavında dövülür'), _emoji('🍐⬇️🌳', 'Armut dibine düşer'),
    _emoji('🐟👃', 'Balık baştan kokar'), _emoji('🌾🙈⏳', 'Sakla samanı, gelir zamanı'),
    _emoji('👅🍯🐍🕳️', 'Tatlı dil yılanı deliğinden çıkarır'), _emoji('🏃💨😈', 'Acele işe şeytan karışır'),
    _emoji('🤝🌶️🗣️', 'Dost acı söyler'), _emoji('🦶🛏️📏', 'Ayağını yorganına göre uzat'),
    _emoji('🍇👀🍇', 'Üzüm üzüme baka baka kararır'), _emoji('🏠🔥🏠', 'Komşu komşunun külüne muhtaçtır'),
]
EMOJI_ATASOZLERI_YEDEK = ['Sabreden derviş muradına ermiş', 'Ak akçe kara gün içindir',
                          'Gülü seven dikenine katlanır', 'Su uyur, düşman uyumaz']


# ---------------------------------------------------------------------------
# TEST LİSTESİ
# ---------------------------------------------------------------------------
VARSAYILAN_TESTLER = [
    {'baslik': 'Sahada Hangi Mevkisin?', 'oyun_modu': 'kisilik_testi', 'kategori': 'Kişilik Testi',
     'aciklama': 'Sekiz soruya cevap ver: kaleci mi, defans mı, orta saha mı, forvet mi? Sonucunu paylaş, kadronu kur.',
     'kapak': 'mevki', 'icerik': MEVKI_TESTI},
    {'baslik': 'Hangi Türk Yemeğisin?', 'oyun_modu': 'kisilik_testi', 'kategori': 'Kişilik Testi',
     'aciklama': 'Lahmacun mu, mantı mı, baklava mı, menemen mi? Karakterine en uygun lezzeti bul.',
     'kapak': 'yemek', 'icerik': YEMEK_TESTI},

    {'baslik': '81 İli Say', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Coğrafya',
     'aciklama': '10 dakikada Türkiye\'nin 81 ilinin kaçını yazabilirsin? Plaka sırasıyla yerleşiyor.',
     'kapak': 'iller',
     'icerik': {'sure': 600, 'yonerge': 'Bir il adı yaz', 'ogeler': ILLER,
                'tanitim': ('Türkiye\'nin 81 ilinin kaçını hatırlıyorsun? Bu testte 10 dakika içinde aklına gelen her '
                            'ili yazıyorsun; doğru yazdığın il plaka numarasının yanındaki yerine oturuyor. Afyon, '
                            'Antep, Urfa, Maraş, İzmit gibi bilinen kısa adlar da kabul ediliyor, Türkçe karakter '
                            'kullanmasan da olur. Süre bitince kaçırdığın iller gösterilir.')}},
    {'baslik': 'Avrupa Birliği Ülkelerini Say', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Coğrafya',
     'aciklama': 'Avrupa Birliği\'nin 27 üye ülkesinin hepsini 5 dakikada sayabilir misin?',
     'kapak': 'ab',
     'icerik': {'sure': 300, 'yonerge': 'Bir AB ülkesi yaz', 'ogeler': AB_ULKELERI,
                'tanitim': ('Avrupa Birliği\'nin 27 üye ülkesini sayabilir misin? 5 dakikan var. Almanya ve Fransa '
                            'kolay; asıl zorluk Baltık ülkeleri, Slovakya ile Slovenya ve küçük ada ülkelerinde. '
                            'Birleşik Krallık 2020\'de birlikten ayrıldığı için listede yok.')}},
    {'baslik': 'Süper Lig Şampiyonlarını Say', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Spor',
     'aciklama': 'Süper Lig tarihinde şampiyon olmuş 6 takımın hepsini 2 dakikada bulabilir misin?',
     'kapak': 'sampiyonlar',
     'icerik': {'sure': 120, 'yonerge': 'Bir takım adı yaz', 'ogeler': SUPER_LIG_SAMPIYONLARI,
                'tanitim': ('1959\'dan bu yana Süper Lig\'de şampiyonluk yaşamış kulüplerin hepsini biliyor musun? '
                            'Dört büyükler kolay; geri kalanları hatırlamak futbol hafızanı sınar. 2 dakikan var.')}},

    {'baslik': 'Kariyer Yolu: Günün Futbolcusu', 'oyun_modu': 'kariyer_yolu', 'kategori': 'Spor',
     'aciklama': 'Kulüp geçmişine bakıp futbolcuyu 6 denemede bul. Her gün yeni bir futbolcu!',
     'kapak': 'kariyer',
     'icerik': {'bulmacalar': KARIYERLER,
                'tanitim': ('Kariyer Yolu her gün yeni bir futbolcu soruyor. Oyuncunun forma giydiği kulüpleri sırasıyla '
                            'görüyorsun ve 6 denemede kim olduğunu bulmaya çalışıyorsun. Yanlış tahminlerde uyruk ve '
                            'mevki ipucu açılıyor. Herkes aynı gün aynı futbolcuyu görür; sonucunu cevabı ele '
                            'vermeyen renkli kutularla paylaşabilirsin.')}},

    {'baslik': 'Teknoloji Tarihi Zaman Çizelgesi', 'oyun_modu': 'zaman_cizelgesi', 'kategori': 'Bilim & Teknoloji',
     'aciklama': 'iPhone mu önce, YouTube mu? Teknoloji tarihini doğru sıraya diz.',
     'kapak': 'teknoloji', 'icerik': {'ogeler': TEKNOLOJI_TARIHI, 'can': 3,
                                      'tanitim': ('Google, YouTube, iPhone, WhatsApp, ChatGPT... Hangisi önce geldi? Her '
                                                  'turda yeni bir kart çekiyor ve onu zaman çizelgesinde doğru yere '
                                                  'koyuyorsun. Üç hata hakkın var; ne kadar uzun dayanırsan skorun o '
                                                  'kadar yüksek.')}},
    {'baslik': 'Türkiye Tarihi Zaman Çizelgesi', 'oyun_modu': 'zaman_cizelgesi', 'kategori': 'Tarih',
     'aciklama': 'Malazgirt\'ten Marmaray\'a: Türkiye tarihinin önemli anlarını doğru sıraya koy.',
     'kapak': 'tarih', 'icerik': {'ogeler': TURKIYE_TARIHI, 'can': 3,
                                  'tanitim': ('Malazgirt\'ten Cumhuriyet\'e, Boğaziçi Köprüsü\'nden Marmaray\'a; '
                                              'Türkiye tarihinin dönüm noktalarını zaman çizelgesine yerleştir. Tarih '
                                              'bilgini eğlenceli bir şekilde tazelemenin en hızlı yolu.')}},
    {'baslik': 'Türk Futbolu Zaman Çizelgesi', 'oyun_modu': 'zaman_cizelgesi', 'kategori': 'Spor',
     'aciklama': 'Kuruluşlar, şampiyonluklar, Avrupa zaferleri: Türk futbol tarihini sıraya diz.',
     'kapak': 'futbol_tarihi', 'icerik': {'ogeler': TURK_FUTBOLU_TARIHI, 'can': 3,
                                          'tanitim': ('Üç büyüklerin kuruluşundan UEFA Kupası\'na, 2002 Dünya Kupası '
                                                      'üçüncülüğünden sürpriz şampiyonluklara Türk futbol tarihini '
                                                      'ne kadar iyi biliyorsun? Olayları doğru sıraya yerleştir.')}},

    {'baslik': 'Dörtlü Gruplar: Günün Bulmacası', 'oyun_modu': 'dortlu_gruplar', 'kategori': 'Bulmaca',
     'aciklama': '16 kelimeyi gizli bağlantılarına göre 4 gruba ayır. 4 hata hakkın var, her gün yeni bulmaca!',
     'kapak': 'dortlu',
     'icerik': {'bulmacalar': DORTLU_BULMACALAR,
                'tanitim': ('Dörtlü Gruplar her gün 16 kelimeden oluşan yeni bir bulmaca sunar. Kelimeleri ortak '
                            'noktalarına göre dörderli gruplara ayırıyorsun; ama dikkat, bazı kelimeler birden fazla '
                            'gruba uyuyormuş gibi görünür. 4 hata hakkın var. Herkes aynı gün aynı bulmacayı çözer.')}},

    {'baslik': 'Emojilerle Film Bil', 'oyun_modu': 'emojiden_bil', 'kategori': 'Sinema',
     'aciklama': 'Emojilere bak, filmi bil! 12 ünlü film, 4 şık.',
     'kapak': 'emoji_film', 'icerik': {'sorular': EMOJI_FILMLER, 'yedek': EMOJI_FILMLER_YEDEK,
                                       'tanitim': ('Üç dört emojiyle anlatılan ünlü filmleri tanıyabilecek misin? '
                                                   'Her soruda emojilere bakıp dört şıktan doğru filmi seçiyorsun. '
                                                   'Hızlı ol: ne kadar çabuk cevap verirsen o kadar çok puan alırsın.')}},
    {'baslik': 'Emojilerle Atasözü Bil', 'oyun_modu': 'emojiden_bil', 'kategori': 'Genel Kültür',
     'aciklama': 'Emojilerle anlatılan 12 atasözünü bulabilir misin?',
     'kapak': 'emoji_atasozu', 'icerik': {'sorular': EMOJI_ATASOZLERI, 'yedek': EMOJI_ATASOZLERI_YEDEK,
                                          'tanitim': ('Damlaya damlaya göl olur, armut dibine düşer... Emojilerle '
                                                      'anlatılan atasözlerini tanıyabilecek misin? Türkçenin en sevilen '
                                                      'atasözlerinden oluşan bu testte dört şıktan doğrusunu seç.')}},
]



# ---------------------------------------------------------------------------
# DÜNYA KUPASI PAKETİ — /world-cup-2026 sayfasında listelenir (kategori 'World Cup 2026').
# 2026 turnuvasının sonuçlarına dayanan içerik yok; şampiyonlar listesi 1930–2022'yi kapsar.
# ---------------------------------------------------------------------------
DK_KATEGORI = 'World Cup 2026'

DK_SEHIRLER = [
    {'ad': 'New York / New Jersey', 'kabul': ['New York', 'New Jersey', 'NY', 'NYNJ', 'East Rutherford'], 'etiket': '🇺🇸'},
    {'ad': 'Los Angeles', 'kabul': ['LA', 'L.A.'], 'etiket': '🇺🇸'},
    {'ad': 'Dallas', 'kabul': ['Arlington'], 'etiket': '🇺🇸'},
    {'ad': 'Houston', 'kabul': [], 'etiket': '🇺🇸'},
    {'ad': 'Atlanta', 'kabul': [], 'etiket': '🇺🇸'},
    {'ad': 'Miami', 'kabul': [], 'etiket': '🇺🇸'},
    {'ad': 'Seattle', 'kabul': [], 'etiket': '🇺🇸'},
    {'ad': 'San Francisco', 'kabul': ['SF', 'Bay Area', 'San Francisco Bay Area', 'Santa Clara'], 'etiket': '🇺🇸'},
    {'ad': 'Boston', 'kabul': ['Foxborough'], 'etiket': '🇺🇸'},
    {'ad': 'Philadelphia', 'kabul': ['Philly', 'Filadelfiya'], 'etiket': '🇺🇸'},
    {'ad': 'Kansas City', 'kabul': ['Kansas'], 'etiket': '🇺🇸'},
    {'ad': 'Toronto', 'kabul': [], 'etiket': '🇨🇦'},
    {'ad': 'Vancouver', 'kabul': [], 'etiket': '🇨🇦'},
    {'ad': 'Mexico City', 'kabul': ['Meksiko', 'Meksiko City', 'Meksika Şehri', 'Ciudad de Mexico', 'Mexico'], 'etiket': '🇲🇽'},
    {'ad': 'Guadalajara', 'kabul': [], 'etiket': '🇲🇽'},
    {'ad': 'Monterrey', 'kabul': ['Monterey'], 'etiket': '🇲🇽'},
]

DK_SAMPIYONLAR = [
    {'ad': 'Brezilya', 'kabul': ['Brazil', 'Brasil'], 'etiket': '5×'},
    {'ad': 'Almanya', 'kabul': ['Germany', 'Batı Almanya', 'Bati Almanya'], 'etiket': '4×'},
    {'ad': 'İtalya', 'kabul': ['Italya', 'Italy'], 'etiket': '4×'},
    {'ad': 'Arjantin', 'kabul': ['Argentina'], 'etiket': '3×'},
    {'ad': 'Fransa', 'kabul': ['France'], 'etiket': '2×'},
    {'ad': 'Uruguay', 'kabul': [], 'etiket': '2×'},
    {'ad': 'İngiltere', 'kabul': ['Ingiltere', 'England'], 'etiket': '1×'},
    {'ad': 'İspanya', 'kabul': ['Ispanya', 'Spain'], 'etiket': '1×'},
]

DK_TARIH = [
    _olay('İlk Dünya Kupası Uruguay\'da oynandı', 1930, '🏆'),
    _olay('Uruguay, Maracanã\'da Brezilya\'yı yenip şampiyon oldu', 1950, '😱'),
    _olay('Türkiye ilk kez Dünya Kupası\'nda sahaya çıktı', 1954, '🇹🇷'),
    _olay('17 yaşındaki Pelé ilk Dünya Kupası\'nı kazandı', 1958, '👑'),
    _olay('İngiltere evinde şampiyon oldu', 1966, '🦁'),
    _olay('Brezilya üçüncü kupasını kazandı', 1970, '🇧🇷'),
    _olay('Maradona\'nın "Tanrı\'nın Eli" golü', 1986, '✋'),
    _olay('Fransa ilk Dünya Kupası şampiyonluğunu kazandı', 1998, '🇫🇷'),
    _olay('Türkiye Dünya Kupası\'nı üçüncü bitirdi', 2002, '🥉'),
    _olay('Afrika kıtasında ilk Dünya Kupası (Güney Afrika)', 2010, '🌍'),
    _olay('Almanya yarı finalde Brezilya\'yı 7-1 yendi', 2014, '😵'),
    _olay('VAR ilk kez Dünya Kupası\'nda kullanıldı', 2018, '📺'),
    _olay('Messi Katar\'da Dünya Kupası\'nı kaldırdı', 2022, '🐐'),
    _olay('48 takımlı ilk Dünya Kupası (ABD, Kanada, Meksika)', 2026, '🌎'),
]

DK_EFSANE_TESTI = {
    'tanitim': ('Pelé\'nin zarafeti mi, Maradona\'nın dehası mı, Zidane\'ın soğukkanlılığı mı, Messi\'nin '
                'sabrı mı? Sekiz soruya içinden geldiği gibi cevap ver, karakterine en yakın Dünya Kupası '
                'efsanesini bul. Doğru ya da yanlış cevap yok; sonucunu paylaş, arkadaşların kim çıkacak gör.'),
    'sonuclar': {
        'pele': {'ad': 'Pelé', 'emoji': '👑',
                 'aciklama': 'Doğal bir lidersin; başarı sana kolay geliyor gibi görünür ama arkasında disiplin var. '
                             'Üç Dünya Kupası kazanan tek oyuncu gibi, sen de zirveyi alışkanlık hâline getirirsin.'},
        'maradona': {'ad': 'Maradona', 'emoji': '🔥',
                     'aciklama': 'Tutkulu, cesur ve biraz asisin. Kurallara değil içgüdülerine güvenirsin; '
                                 'tek başına bir maçı çevirebilecek o kıvılcım sende var.'},
        'zidane': {'ad': 'Zidane', 'emoji': '🎩',
                   'aciklama': 'Sakin, zarif ve büyük anların adamısın. Az konuşur, çok şey yaparsın; '
                               'final gecesi herkes heyecanlanırken sen topu ayağının altına alırsın.'},
        'messi': {'ad': 'Messi', 'emoji': '🐐',
                  'aciklama': 'Sabırlı ve inatçısın; düşsen de vazgeçmezsin. Yeteneğini gösterişle değil '
                              'istikrarla konuşturursun ve sonunda hak ettiğin kupayı kaldırırsın.'},
    },
    'sorular': [
        {'metin': 'Maçtan önce soyunma odasında ne yaparsın?', 'secenekler': [
            {'metin': 'Takıma kısa bir moral konuşması yaparım', 'sonuc': 'pele'},
            {'metin': 'Müziği açar, ortamı coştururum', 'sonuc': 'maradona'},
            {'metin': 'Sessizce kendi ritüelimi yaparım', 'sonuc': 'zidane'},
            {'metin': 'Kulaklığımı takar, maçı kafamda oynarım', 'sonuc': 'messi'}]},
        {'metin': 'Takımın 1-0 geride, son 10 dakika.', 'secenekler': [
            {'metin': 'Takımı toplar, herkese görev veririm', 'sonuc': 'pele'},
            {'metin': 'Topu alır, beş kişiyi tek başıma geçerim', 'sonuc': 'maradona'},
            {'metin': 'Panik yapmam, doğru anı beklerim', 'sonuc': 'zidane'},
            {'metin': 'Defalarca denerim, bir tanesi mutlaka girer', 'sonuc': 'messi'}]},
        {'metin': 'Hafta sonu planın?', 'secenekler': [
            {'metin': 'Kalabalık bir sofra, herkes davetli', 'sonuc': 'pele'},
            {'metin': 'Plan yok, nereye çekerse', 'sonuc': 'maradona'},
            {'metin': 'Şık bir akşam yemeği, az ama öz', 'sonuc': 'zidane'},
            {'metin': 'Ailemle evde, sakin bir gün', 'sonuc': 'messi'}]},
        {'metin': 'Bir tartışmada genelde...', 'secenekler': [
            {'metin': 'Arabulucu olurum', 'sonuc': 'pele'},
            {'metin': 'Sesim en çok çıkan olur', 'sonuc': 'maradona'},
            {'metin': 'Az konuşur, tek cümleyle bitiririm', 'sonuc': 'zidane'},
            {'metin': 'Dinlerim, sonra işimle cevap veririm', 'sonuc': 'messi'}]},
        {'metin': 'En sevdiğin gol türü?', 'secenekler': [
            {'metin': 'Takım oyunuyla gelen pas pas gol', 'sonuc': 'pele'},
            {'metin': 'Orta sahadan başlayan solo çalım golü', 'sonuc': 'maradona'},
            {'metin': 'Finalde kafa golü', 'sonuc': 'zidane'},
            {'metin': 'Ceza sahası dışından kıvrılan şut', 'sonuc': 'messi'}]},
        {'metin': 'Seni en çok ne motive eder?', 'secenekler': [
            {'metin': 'Kazanmak ve tarihe geçmek', 'sonuc': 'pele'},
            {'metin': 'Taraftarın sevgisi', 'sonuc': 'maradona'},
            {'metin': 'İşi kusursuz yapmak', 'sonuc': 'zidane'},
            {'metin': 'Eksik kalan o son hedef', 'sonuc': 'messi'}]},
        {'metin': 'Hangi kelime seni en iyi anlatır?', 'secenekler': [
            {'metin': 'Karizma', 'sonuc': 'pele'},
            {'metin': 'Tutku', 'sonuc': 'maradona'},
            {'metin': 'Zarafet', 'sonuc': 'zidane'},
            {'metin': 'Azim', 'sonuc': 'messi'}]},
        {'metin': 'Kupayı kaldırdın! İlk ne yaparsın?', 'secenekler': [
            {'metin': 'Takım arkadaşlarımı omuzlarıma alırım', 'sonuc': 'pele'},
            {'metin': 'Tribüne koşar, taraftarla kutlarım', 'sonuc': 'maradona'},
            {'metin': 'Gülümser, anın tadını sessizce çıkarırım', 'sonuc': 'zidane'},
            {'metin': 'Gözlerim dolar, ailemi ararım', 'sonuc': 'messi'}]},
    ],
}

DK_ULKELER = [
    _emoji('🍁🏒', 'Kanada'), _emoji('🌮🌵', 'Meksika'), _emoji('🗽🍔', 'ABD'), _emoji('🗼🥐', 'Fransa'),
    _emoji('🍕🍝', 'İtalya'), _emoji('🥨🏰', 'Almanya'), _emoji('🌷🚲', 'Hollanda'), _emoji('🦘🏄', 'Avustralya'),
    _emoji('🍣🗻', 'Japonya'), _emoji('🥁🏖️☀️', 'Brezilya'), _emoji('💃🐂', 'İspanya'), _emoji('🥩🧉', 'Arjantin'),
]
DK_ULKELER_YEDEK = ['Portekiz', 'Belçika', 'Hırvatistan', 'Uruguay', 'Kolombiya', 'Fas', 'Güney Kore', 'İsviçre']

VARSAYILAN_TESTLER += [
    {'baslik': '2026 Dünya Kupası Ev Sahibi Şehirlerini Say', 'oyun_modu': 'listeyi_tamamla', 'kategori': DK_KATEGORI,
     'aciklama': 'ABD, Kanada ve Meksika\'daki 16 ev sahibi şehrin kaçını 3 dakikada sayabilirsin?',
     'kapak': 'dk_sehirler',
     'icerik': {'sure': 180, 'yonerge': 'Bir ev sahibi şehir yaz', 'ogeler': DK_SEHIRLER,
                'tanitim': ('2026 Dünya Kupası üç ülkede, 16 şehirde oynandı: 11\'i ABD\'de, 2\'si Kanada\'da, '
                            '3\'ü Meksika\'da. 3 dakika içinde kaçını sayabilirsin? New York, LA gibi kısa '
                            'yazımlar da kabul edilir; kutulardaki bayraklar şehrin ülkesini gösterir.')}},
    {'baslik': 'Dünya Kupası Şampiyonlarını Say (1930–2022)', 'oyun_modu': 'listeyi_tamamla', 'kategori': DK_KATEGORI,
     'aciklama': '1930\'dan 2022\'ye Dünya Kupası kazanan 8 ülkenin hepsini 90 saniyede bulabilir misin?',
     'kapak': 'dk_sampiyonlar',
     'icerik': {'sure': 90, 'yonerge': 'Şampiyon bir ülke yaz', 'ogeler': DK_SAMPIYONLAR,
                'tanitim': ('1930\'daki ilk turnuvadan 2022 Katar\'a kadar Dünya Kupası\'nı yalnızca 8 ülke '
                            'kazandı. Hepsini 90 saniyede yazabilir misin? Kutulardaki sayı, o ülkenin 2022\'ye '
                            'kadar kaç kez şampiyon olduğunu gösterir. Batı Almanya da Almanya olarak sayılır.')}},
    {'baslik': 'Dünya Kupası Tarihi Zaman Çizelgesi', 'oyun_modu': 'zaman_cizelgesi', 'kategori': DK_KATEGORI,
     'aciklama': 'Maracanazo\'dan Tanrı\'nın Eli\'ne, Türkiye\'nin üçüncülüğünden 48 takıma: doğru sıraya koy.',
     'kapak': 'dk_tarih',
     'icerik': {'ogeler': DK_TARIH, 'can': 3,
                'tanitim': ('Dünya Kupası\'nın yaklaşık yüz yıllık tarihindeki unutulmaz anları doğru sıraya '
                            'koyabilir misin? Her kartı zaman çizelgesindeki doğru boşluğa yerleştir; üç yanlışta '
                            'oyun biter. Türkiye\'nin ilk katılımı ve 2002 üçüncülüğü de destede.')}},
    {'baslik': 'Hangi Dünya Kupası Efsanesisin?', 'oyun_modu': 'kisilik_testi', 'kategori': DK_KATEGORI,
     'aciklama': 'Pelé mi, Maradona mı, Zidane mı, Messi mi? Sekiz soruda karakterine en yakın efsaneyi bul.',
     'kapak': 'dk_efsane', 'icerik': DK_EFSANE_TESTI},
    {'baslik': 'Emojilerle Futbol Ülkeleri', 'oyun_modu': 'emojiden_bil', 'kategori': DK_KATEGORI,
     'aciklama': 'Emojilere bak, futbol ülkesini bil! 12 soru, 4 şık.',
     'kapak': 'dk_ulkeler', 'icerik': {'sorular': DK_ULKELER, 'yedek': DK_ULKELER_YEDEK,
                                       'tanitim': ('Akçaağaç yaprağı ve hokey sopası hangi ülke? Emojilerle anlatılan '
                                                   'futbol ülkelerini tanıyabilecek misin? Hızlı cevap daha çok puan getirir.')}},
]



# ---------------------------------------------------------------------------
# ENGLISH — /en sayfasında listelenir; testler 'dil': 'en' ile işaretlenir
# ---------------------------------------------------------------------------
_EN_ULKE = {'Türkiye': 'Turkey', 'Romanya': 'Romania', 'İsveç': 'Sweden', 'Hollanda': 'Netherlands',
            'Almanya': 'Germany', 'Fildişi Sahili': 'Ivory Coast', 'Uruguay': 'Uruguay', 'Portekiz': 'Portugal',
            'Brezilya': 'Brazil', 'Arjantin': 'Argentina', 'Kamerun': 'Cameroon', 'Fransa': 'France',
            'Belçika': 'Belgium', 'İtalya': 'Italy'}
_EN_MEVKI = {'Forvet': 'Forward', 'Orta saha': 'Midfielder', 'Kanat': 'Winger', 'Kaleci': 'Goalkeeper'}
_EN_KULUP = {'Steaua Bükreş': 'Steaua Bucharest', 'Bayern Münih': 'Bayern Munich'}
EN_KARIYERLER = [dict(k, ulke=_EN_ULKE.get(k['ulke'], k['ulke']), mevki=_EN_MEVKI.get(k['mevki'], k['mevki']),
                      kulupler=[_EN_KULUP.get(c, c) for c in k['kulupler']]) for k in KARIYERLER]

EN_DORTLU = [
    [_grup('Planets', 'Mercury', 'Venus', 'Mars', 'Saturn'),
     _grup('Coffee drinks', 'Latte', 'Mocha', 'Espresso', 'Americano'),
     _grup('Card games', 'Poker', 'Bridge', 'Rummy', 'Blackjack'),
     _grup('Chess pieces', 'King', 'Queen', 'Bishop', 'Rook')],
    [_grup('Fruits', 'Apple', 'Mango', 'Cherry', 'Peach'),
     _grup('Phone brands', 'Samsung', 'Nokia', 'Xiaomi', 'Huawei'),
     _grup('Colours', 'Purple', 'Orange', 'Navy', 'Maroon'),
     _grup('Instruments', 'Guitar', 'Violin', 'Flute', 'Drums')],
    [_grup('Weather', 'Rain', 'Snow', 'Fog', 'Hail'),
     _grup('Seasons', 'Spring', 'Summer', 'Autumn', 'Winter'),
     _grup('Directions', 'North', 'South', 'East', 'West'),
     _grup('Zodiac signs', 'Aries', 'Taurus', 'Cancer', 'Leo')],
    [_grup('Italian cities', 'Rome', 'Milan', 'Naples', 'Turin'),
     _grup('Pasta', 'Penne', 'Lasagna', 'Fusilli', 'Ravioli'),
     _grup('Painters', 'Picasso', 'Monet', 'Dalí', 'Rembrandt'),
     _grup('English football clubs', 'Arsenal', 'Chelsea', 'Liverpool', 'Everton')],
    [_grup('Gemstones', 'Diamond', 'Ruby', 'Emerald', 'Sapphire'),
     _grup('Currencies', 'Dollar', 'Euro', 'Yen', 'Pound'),
     _grup('Card suits', 'Hearts', 'Spades', 'Clubs', 'Diamonds'),
     _grup('Team sports', 'Basketball', 'Volleyball', 'Handball', 'Rugby')],
    [_grup('Organs', 'Heart', 'Lung', 'Kidney', 'Liver'),
     _grup('Insects', 'Bee', 'Ant', 'Butterfly', 'Beetle'),
     _grup('Kitchen tools', 'Pan', 'Ladle', 'Grater', 'Whisk'),
     _grup('Metals', 'Iron', 'Copper', 'Zinc', 'Tin')],
]

EN_AB = [_il(*x) for x in [
    ('Austria',), ('Belgium',), ('Bulgaria',), ('Croatia',), ('Cyprus',), ('Czechia', 'Czech Republic'),
    ('Denmark',), ('Estonia',), ('Finland',), ('France',), ('Germany',), ('Greece',), ('Hungary',),
    ('Ireland', 'Republic of Ireland'), ('Italy',), ('Latvia',), ('Lithuania',), ('Luxembourg',), ('Malta',),
    ('Netherlands', 'Holland', 'The Netherlands'), ('Poland',), ('Portugal',), ('Romania',), ('Slovakia',),
    ('Slovenia',), ('Spain',), ('Sweden',)]]

EN_SAMPIYONLAR = [
    {'ad': 'Brazil', 'kabul': ['Brasil'], 'etiket': '5×'},
    {'ad': 'Germany', 'kabul': ['West Germany'], 'etiket': '4×'},
    {'ad': 'Italy', 'kabul': [], 'etiket': '4×'},
    {'ad': 'Argentina', 'kabul': [], 'etiket': '3×'},
    {'ad': 'France', 'kabul': [], 'etiket': '2×'},
    {'ad': 'Uruguay', 'kabul': [], 'etiket': '2×'},
    {'ad': 'England', 'kabul': [], 'etiket': '1×'},
    {'ad': 'Spain', 'kabul': [], 'etiket': '1×'},
]

EN_TEKNOLOJI = [
    _olay('Microsoft is founded', 1975, '🪟'), _olay('Apple is founded', 1976, '🍎'),
    _olay('The first website goes live', 1991, '🌐'), _olay('The first PlayStation launches in Japan', 1994, '🎮'),
    _olay('Windows 95 is released', 1995, '💾'), _olay('Netflix is founded', 1997, '🎬'), _olay('Google is founded', 1998, '🔍'),
    _olay('Wikipedia goes live', 2001, '📚'), _olay('Facebook is founded', 2004, '👍'), _olay('YouTube is founded', 2005, '▶️'),
    _olay('Twitter is founded', 2006, '🐦'), _olay('The first iPhone is unveiled', 2007, '📱'),
    _olay('The first Android phone goes on sale', 2008, '🤖'), _olay('WhatsApp is founded', 2009, '💬'),
    _olay('Instagram launches', 2010, '📸'), _olay('ChatGPT is released', 2022, '🧠'),
]

EN_FILMLER = [
    _emoji('🚢🧊💔', 'Titanic'), _emoji('🦁👑', 'The Lion King'), _emoji('🧙‍♂️⚡👓', 'Harry Potter'),
    _emoji('🕷️🧑', 'Spider-Man'), _emoji('🦖🏝️🚙', 'Jurassic Park'), _emoji('🧸🤠🚀', 'Toy Story'),
    _emoji('🐠🔍🌊', 'Finding Nemo'), _emoji('❄️👸⛄', 'Frozen'), _emoji('🦇🃏🌃', 'The Dark Knight'),
    _emoji('💍🌋🧝', 'The Lord of the Rings'), _emoji('👻🚫🔫', 'Ghostbusters'),
    _emoji('🍫🏭🎩', 'Charlie and the Chocolate Factory'),
]
EN_FILMLER_YEDEK = ['Avatar', 'The Matrix', 'Shrek', 'Star Wars', 'Gladiator', 'The Godfather', 'Inception', 'Joker']

EN_MEVKI_TESTI = {
    'tanitim': ('Where would you play on the pitch? Answer eight quick questions, football and otherwise, and '
                'find out whether you are a goalkeeper, a defender, a midfielder or a striker. There are no right '
                'or wrong answers. Share your result and build a five-a-side team with your friends.'),
    'sonuclar': {
        'kaleci': {'ad': 'Goalkeeper', 'emoji': '🧤',
                   'aciklama': 'Calm, cool and reliable. When everyone panics, you hold the line; you are the '
                               'friend people call when something goes wrong.'},
        'defans': {'ad': 'Defender', 'emoji': '🛡️',
                   'aciklama': 'Loyal and protective. You read trouble before it happens and you never leave '
                               'a teammate alone.'},
        'ortasaha': {'ad': 'Midfielder', 'emoji': '🧠',
                     'aciklama': 'The brain of the group. You connect people, plan ahead and make everyone '
                                 'around you play better.'},
        'forvet': {'ad': 'Striker', 'emoji': '⚡',
                   'aciklama': 'Bold and hungry. You love the spotlight, you take your chances and you live for '
                               'the big moments.'},
    },
    'sorular': [
        {'metin': 'Your plan for Saturday night?', 'secenekler': [
            {'metin': 'A film and a blanket at home', 'sonuc': 'kaleci'},
            {'metin': 'Dinner with close friends', 'sonuc': 'defans'},
            {'metin': 'I organise the whole group', 'sonuc': 'ortasaha'},
            {'metin': 'Wherever the party is', 'sonuc': 'forvet'}]},
        {'metin': 'In a group project you are...', 'secenekler': [
            {'metin': 'The one who double-checks everything', 'sonuc': 'kaleci'},
            {'metin': 'The one who protects the deadline', 'sonuc': 'defans'},
            {'metin': 'The one who splits the tasks', 'sonuc': 'ortasaha'},
            {'metin': 'The one who presents it', 'sonuc': 'forvet'}]},
        {'metin': 'Pick a superpower.', 'secenekler': [
            {'metin': 'Seeing the future', 'sonuc': 'kaleci'},
            {'metin': 'Being unbreakable', 'sonuc': 'defans'},
            {'metin': 'Reading minds', 'sonuc': 'ortasaha'},
            {'metin': 'Super speed', 'sonuc': 'forvet'}]},
        {'metin': 'A penalty in the last minute. You...', 'secenekler': [
            {'metin': 'Want to be the one saving it', 'sonuc': 'kaleci'},
            {'metin': 'Get ready for the rebound', 'sonuc': 'defans'},
            {'metin': 'Calm the team down', 'sonuc': 'ortasaha'},
            {'metin': 'Grab the ball and take it', 'sonuc': 'forvet'}]},
        {'metin': 'Your friends describe you as...', 'secenekler': [
            {'metin': 'Steady', 'sonuc': 'kaleci'},
            {'metin': 'Loyal', 'sonuc': 'defans'},
            {'metin': 'Smart', 'sonuc': 'ortasaha'},
            {'metin': 'Fearless', 'sonuc': 'forvet'}]},
        {'metin': 'Your favourite type of video game?', 'secenekler': [
            {'metin': 'Puzzle', 'sonuc': 'kaleci'},
            {'metin': 'Survival', 'sonuc': 'defans'},
            {'metin': 'Strategy', 'sonuc': 'ortasaha'},
            {'metin': 'Racing', 'sonuc': 'forvet'}]},
        {'metin': 'What do you do first in a new city?', 'secenekler': [
            {'metin': 'Find the hotel and rest', 'sonuc': 'kaleci'},
            {'metin': 'Make sure everyone is together', 'sonuc': 'defans'},
            {'metin': 'Open the map and plan the route', 'sonuc': 'ortasaha'},
            {'metin': 'Get lost on purpose', 'sonuc': 'forvet'}]},
        {'metin': 'Which feels best?', 'secenekler': [
            {'metin': 'A clean sheet', 'sonuc': 'kaleci'},
            {'metin': 'A perfect tackle', 'sonuc': 'defans'},
            {'metin': 'A defence-splitting pass', 'sonuc': 'ortasaha'},
            {'metin': 'The winning goal', 'sonuc': 'forvet'}]},
    ],
}

VARSAYILAN_TESTLER += [
    {'baslik': 'Career Path: Daily Footballer', 'oyun_modu': 'kariyer_yolu', 'kategori': 'Sports', 'dil': 'en',
     'aciklama': 'Guess the footballer from their career path in 6 tries. A new player every day!',
     'kapak': 'en_kariyer',
     'icerik': {'bulmacalar': EN_KARIYERLER,
                'tanitim': ('You see the clubs a footballer played for, in order. Guess who it is in six tries. '
                            'The second wrong guess reveals the nationality, the fourth reveals the position. '
                            'Everyone gets the same player each day, so compare your result with friends.')}},
    {'baslik': 'Daily Groups: Find the Four Connections', 'oyun_modu': 'dortlu_gruplar', 'kategori': 'Puzzle', 'dil': 'en',
     'aciklama': 'Sort 16 words into 4 hidden groups. 4 mistakes allowed, a new puzzle every day!',
     'kapak': 'en_dortlu',
     'icerik': {'bulmacalar': EN_DORTLU,
                'tanitim': ('Sixteen words, four secret groups of four. Pick four words you think belong together '
                            'and submit. Some words look like they fit more than one group, so watch out. You can '
                            'make four mistakes. Everyone solves the same puzzle each day.')}},
    {'baslik': 'Which Football Position Are You?', 'oyun_modu': 'kisilik_testi', 'kategori': 'Personality', 'dil': 'en',
     'aciklama': 'Goalkeeper, defender, midfielder or striker? Eight questions to find your spot on the pitch.',
     'kapak': 'en_mevki', 'icerik': EN_MEVKI_TESTI},
    {'baslik': 'Name All 27 EU Countries', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Geography', 'dil': 'en',
     'aciklama': 'Can you name every member of the European Union in 5 minutes?',
     'kapak': 'en_ab',
     'icerik': {'sure': 300, 'yonerge': 'Type an EU country', 'ogeler': EN_AB,
                'tanitim': ('The European Union has 27 member states. How many can you name in five minutes? '
                            'Germany and France are easy; the Baltics, Slovakia and Slovenia, and the small island '
                            'nations are where it gets hard. The UK left in 2020, so it does not count.')}},
    {'baslik': 'Name Every World Cup Winner (1930–2022)', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Sports', 'dil': 'en',
     'aciklama': 'Only 8 countries won the World Cup from 1930 to 2022. Name them all in 90 seconds.',
     'kapak': 'en_wc',
     'icerik': {'sure': 90, 'yonerge': 'Type a winning country', 'ogeler': EN_SAMPIYONLAR,
                'tanitim': ('From the first tournament in 1930 to Qatar 2022, only eight countries lifted the '
                            'World Cup. Name all of them in 90 seconds. The number on each box shows how many '
                            'titles that country had won by 2022. West Germany counts as Germany.')}},
    {'baslik': 'Tech History Timeline', 'oyun_modu': 'zaman_cizelgesi', 'kategori': 'Tech', 'dil': 'en',
     'aciklama': 'iPhone or YouTube first? Put tech history in the right order. 3 lives.',
     'kapak': 'en_tech',
     'icerik': {'ogeler': EN_TEKNOLOJI, 'can': 3,
                'tanitim': ('Was Google founded before Netflix? Did the iPhone come before Android? Place each '
                            'card in the right spot on the timeline. Three wrong placements and the game is over.')}},
    {'baslik': 'Guess the Movie from Emojis', 'oyun_modu': 'emojiden_bil', 'kategori': 'Movies', 'dil': 'en',
     'aciklama': 'Look at the emojis, name the movie! 12 famous films, 4 options.',
     'kapak': 'en_emoji', 'icerik': {'sorular': EN_FILMLER, 'yedek': EN_FILMLER_YEDEK,
                                     'tanitim': ('Can you recognise famous films told in three or four emojis? Pick '
                                                 'the right title out of four. Faster answers score more points.')}},
]



# ---------------------------------------------------------------------------
# GÜNÜN ÜLKESİ — günlük: her yanlış tahminde yeni bir ipucu açılır (6 hak)
# ---------------------------------------------------------------------------
_KITA = {'AV': ('Avrupa', 'Europe'), 'AS': ('Asya', 'Asia'), 'AF': ('Afrika', 'Africa'),
         'KA': ('Kuzey Amerika', 'North America'), 'GA': ('Güney Amerika', 'South America'),
         'OK': ('Okyanusya', 'Oceania')}

# (Türkçe ad, İngilizce ad, kıta, nüfus (milyon, yaklaşık), bayrak renkleri,
#  başkent TR, başkent EN, ünlü TR, ünlü EN, ek kabul edilen yazımlar)
ULKELER = [
    ('Japonya', 'Japan', 'AS', 124, '⬜🔴', 'Tokyo', 'Tokyo', 'Suşi ve anime', 'Sushi and anime', ()),
    ('Brezilya', 'Brazil', 'GA', 216, '🟩🟨🔵', 'Brasília', 'Brasília', 'Rio Karnavalı', 'Rio Carnival', ('Brasil',)),
    ('Mısır', 'Egypt', 'AF', 113, '🟥⬜⬛', 'Kahire', 'Cairo', 'Piramitler', 'The pyramids', ()),
    ('Kanada', 'Canada', 'KA', 40, '🟥⬜🍁', 'Ottawa', 'Ottawa', 'Akçaağaç şurubu', 'Maple syrup', ()),
    ('Avustralya', 'Australia', 'OK', 27, '🟦⬜🟥⭐', 'Canberra', 'Canberra', 'Kanguru', 'Kangaroos', ()),
    ('İtalya', 'Italy', 'AV', 59, '🟩⬜🟥', 'Roma', 'Rome', 'Pizza', 'Pizza', ()),
    ('Meksika', 'Mexico', 'KA', 129, '🟩⬜🟥🦅', 'Meksiko', 'Mexico City', 'Taco', 'Tacos', ()),
    ('Hindistan', 'India', 'AS', 1430, '🟧⬜🟩', 'Yeni Delhi', 'New Delhi', 'Tac Mahal', 'The Taj Mahal', ()),
    ('Norveç', 'Norway', 'AV', 5.5, '🟥🟦⬜', 'Oslo', 'Oslo', 'Fiyortlar', 'Fjords', ()),
    ('Arjantin', 'Argentina', 'GA', 46, '🟦⬜☀️', 'Buenos Aires', 'Buenos Aires', 'Tango', 'Tango', ()),
    ('Kenya', 'Kenya', 'AF', 55, '⬛🟥🟩⬜', 'Nairobi', 'Nairobi', 'Safari', 'Safaris', ()),
    ('Yunanistan', 'Greece', 'AV', 10, '🟦⬜', 'Atina', 'Athens', 'Akropolis', 'The Acropolis', ()),
    ('Güney Kore', 'South Korea', 'AS', 52, '⬜🔴🔵⬛', 'Seul', 'Seoul', 'K-pop', 'K-pop', ('Kore', 'Korea')),
    ('Peru', 'Peru', 'GA', 34, '🟥⬜', 'Lima', 'Lima', 'Machu Picchu', 'Machu Picchu', ()),
    ('Fas', 'Morocco', 'AF', 37, '🟥🟩⭐', 'Rabat', 'Rabat', 'Marakeş çarşıları', 'Marrakesh markets', ()),
    ('İsveç', 'Sweden', 'AV', 10.5, '🟦🟨', 'Stokholm', 'Stockholm', 'IKEA', 'IKEA', ()),
    ('Tayland', 'Thailand', 'AS', 72, '🟥⬜🟦', 'Bangkok', 'Bangkok', 'Pad thai', 'Pad thai', ()),
    ('Yeni Zelanda', 'New Zealand', 'OK', 5.2, '🟦🟥⬜⭐', 'Wellington', 'Wellington', 'Kivi kuşu', 'The kiwi bird', ()),
    ('Portekiz', 'Portugal', 'AV', 10.4, '🟩🟥🟨', 'Lizbon', 'Lisbon', 'Fado müziği', 'Fado music', ()),
    ('Nijerya', 'Nigeria', 'AF', 224, '🟩⬜', 'Abuja', 'Abuja', 'Nollywood', 'Nollywood', ()),
    ('Küba', 'Cuba', 'KA', 11, '🟦⬜🟥⭐', 'Havana', 'Havana', 'Purolar', 'Cigars', ()),
    ('Vietnam', 'Vietnam', 'AS', 99, '🟥⭐', 'Hanoi', 'Hanoi', 'Pho çorbası', 'Pho soup', ()),
    ('İzlanda', 'Iceland', 'AV', 0.4, '🟦⬜🟥', 'Reykjavik', 'Reykjavik', 'Gayzerler', 'Geysers', ()),
    ('Şili', 'Chile', 'GA', 19.6, '🟥⬜🟦⭐', 'Santiago', 'Santiago', 'Paskalya Adası heykelleri', 'Easter Island statues', ()),
    ('Güney Afrika', 'South Africa', 'AF', 62, '🟩🟨⬛🟥🟦⬜', 'Pretoria', 'Pretoria', 'Masa Dağı', 'Table Mountain', ()),
    ('Hollanda', 'Netherlands', 'AV', 18, '🟥⬜🟦', 'Amsterdam', 'Amsterdam', 'Laleler ve bisikletler', 'Tulips and bicycles', ('Holland', 'The Netherlands')),
    ('Endonezya', 'Indonesia', 'AS', 278, '🟥⬜', 'Cakarta', 'Jakarta', 'Bali adası', 'Bali', ()),
    ('Kolombiya', 'Colombia', 'GA', 52, '🟨🟦🟥', 'Bogota', 'Bogotá', 'Kahve', 'Coffee', ()),
    ('İrlanda', 'Ireland', 'AV', 5.3, '🟩⬜🟧', 'Dublin', 'Dublin', 'Aziz Patrick Günü', "St Patrick's Day", ()),
    ('Etiyopya', 'Ethiopia', 'AF', 127, '🟩🟨🟥🔵', 'Addis Ababa', 'Addis Ababa', 'Kahvenin anavatanı', 'The birthplace of coffee', ()),
    ('İsviçre', 'Switzerland', 'AV', 8.9, '🟥⬜➕', 'Bern', 'Bern', 'Çikolata ve saatler', 'Chocolate and watches', ()),
    ('Çin', 'China', 'AS', 1410, '🟥⭐', 'Pekin', 'Beijing', 'Çin Seddi', 'The Great Wall', ()),
    ('Jamaika', 'Jamaica', 'KA', 2.8, '🟩🟨⬛', 'Kingston', 'Kingston', 'Reggae', 'Reggae', ()),
    ('Polonya', 'Poland', 'AV', 37, '⬜🟥', 'Varşova', 'Warsaw', 'Pierogi', 'Pierogi', ()),
    ('Finlandiya', 'Finland', 'AV', 5.6, '⬜🟦', 'Helsinki', 'Helsinki', 'Sauna', 'Saunas', ()),
    ('Suudi Arabistan', 'Saudi Arabia', 'AS', 33, '🟩⬜⚔️', 'Riyad', 'Riyadh', 'Mekke', 'Mecca', ()),
    ('Fransa', 'France', 'AV', 68, '🟦⬜🟥', 'Paris', 'Paris', 'Eyfel Kulesi', 'The Eiffel Tower', ()),
    ('Almanya', 'Germany', 'AV', 84, '⬛🟥🟨', 'Berlin', 'Berlin', 'Oktoberfest', 'Oktoberfest', ()),
    ('İspanya', 'Spain', 'AV', 48, '🟥🟨', 'Madrid', 'Madrid', 'Flamenko', 'Flamenco', ()),
    ('Amerika Birleşik Devletleri', 'United States', 'KA', 335, '🟥⬜🟦⭐', 'Washington', 'Washington, D.C.', 'Hollywood', 'Hollywood', ('ABD', 'Amerika', 'USA', 'US', 'America')),
    ('Gürcistan', 'Georgia', 'AS', 3.7, '⬜🟥➕', 'Tiflis', 'Tbilisi', 'Haçapuri', 'Khachapuri', ()),
    ('Azerbaycan', 'Azerbaijan', 'AS', 10, '🟦🟥🟩🌙', 'Bakü', 'Baku', 'Ateşler Ülkesi', 'The Land of Fire', ()),
    ('Hırvatistan', 'Croatia', 'AV', 3.9, '🟥⬜🟦', 'Zagreb', 'Zagreb', 'Dubrovnik', 'Dubrovnik', ()),
    ('Madagaskar', 'Madagascar', 'AF', 30, '⬜🟥🟩', 'Antananarivo', 'Antananarivo', 'Lemurlar', 'Lemurs', ()),
    ('Nepal', 'Nepal', 'AS', 30, '🟥🟦', 'Katmandu', 'Kathmandu', 'Everest Dağı', 'Mount Everest', ()),
]

# Tahmin kutusunda cevabı ele vermemek için listeye eklenen diğer ülkeler
ULKE_YEDEK_TR = ['Türkiye', 'Rusya', 'Ukrayna', 'Belçika', 'Avusturya', 'Danimarka', 'Macaristan', 'Romanya',
                 'Bulgaristan', 'Sırbistan', 'İran', 'Irak', 'Suriye', 'Pakistan', 'Afganistan', 'Bangladeş',
                 'Filipinler', 'Malezya', 'Singapur', 'Kazakistan', 'Özbekistan', 'Moğolistan', 'Tunus', 'Cezayir',
                 'Libya', 'Gana', 'Senegal', 'Kamerun', 'Tanzanya', 'Uganda', 'Venezuela', 'Ekvador', 'Bolivya',
                 'Paraguay', 'Uruguay', 'Panama', 'Kosta Rika', 'İngiltere', 'Çekya', 'Slovakya', 'Slovenya',
                 'Litvanya', 'Letonya', 'Estonya', 'İsrail', 'Ürdün', 'Lübnan', 'Katar', 'Birleşik Arap Emirlikleri',
                 'Kuveyt', 'Umman', 'Sri Lanka', 'Myanmar', 'Kamboçya', 'Fiji', 'Papua Yeni Gine']
ULKE_YEDEK_EN = ['Turkey', 'Russia', 'Ukraine', 'Belgium', 'Austria', 'Denmark', 'Hungary', 'Romania', 'Bulgaria',
                 'Serbia', 'Iran', 'Iraq', 'Syria', 'Pakistan', 'Afghanistan', 'Bangladesh', 'Philippines', 'Malaysia',
                 'Singapore', 'Kazakhstan', 'Uzbekistan', 'Mongolia', 'Tunisia', 'Algeria', 'Libya', 'Ghana', 'Senegal',
                 'Cameroon', 'Tanzania', 'Uganda', 'Venezuela', 'Ecuador', 'Bolivia', 'Paraguay', 'Uruguay', 'Panama',
                 'Costa Rica', 'United Kingdom', 'Czechia', 'Slovakia', 'Slovenia', 'Lithuania', 'Latvia', 'Estonia',
                 'Israel', 'Jordan', 'Lebanon', 'Qatar', 'United Arab Emirates', 'Kuwait', 'Oman', 'Sri Lanka',
                 'Myanmar', 'Cambodia', 'Fiji', 'Papua New Guinea']


def _nufus_metni(n, dil):
    if n >= 1000:
        return ('~%.1f milyar' % (n / 1000)).replace('.', ',') if dil == 'tr' else '~%.1f billion' % (n / 1000)
    if n < 1:
        return ('~%d bin' % round(n * 1000)) if dil == 'tr' else '~%d thousand' % round(n * 1000)
    m = ('%g' % n)
    return ('~%s milyon' % m.replace('.', ',')) if dil == 'tr' else '~%s million' % m


def ulke_bulmacalari(dil):
    tr = dil == 'tr'
    sonuc = []
    for ad_tr, ad_en, kita, nufus, bayrak, bas_tr, bas_en, unlu_tr, unlu_en, ek in ULKELER:
        ad, baskent = (ad_tr, bas_tr) if tr else (ad_en, bas_en)
        sonuc.append({
            'cevap': ad,
            'kabul': list(dict.fromkeys([ad, ad_tr, ad_en, *ek])),
            'ipuclari': [
                {'e': '🌍', 'ad': 'Kıta' if tr else 'Continent', 'deger': _KITA[kita][0 if tr else 1]},
                {'e': '👥', 'ad': 'Nüfus' if tr else 'Population', 'deger': _nufus_metni(nufus, dil)},
                {'e': '🏳️', 'ad': 'Bayrak renkleri' if tr else 'Flag colours', 'deger': bayrak},
                {'e': '⭐', 'ad': 'Ünlü' if tr else 'Famous for', 'deger': unlu_tr if tr else unlu_en},
                {'e': '🔤', 'ad': 'Başkentin baş harfi' if tr else 'Capital starts with', 'deger': baskent[0] + '…'},
                {'e': '🏛️', 'ad': 'Başkent' if tr else 'Capital', 'deger': baskent},
            ],
        })
    return sonuc


def ulke_secenekleri(dil):
    adlar = [u[0] if dil == 'tr' else u[1] for u in ULKELER] + (ULKE_YEDEK_TR if dil == 'tr' else ULKE_YEDEK_EN)
    return sorted(set(adlar))


VARSAYILAN_TESTLER += [
    {'baslik': 'Günün Ülkesi: İpuçlarıyla Ülkeyi Bul', 'oyun_modu': 'gunun_ulkesi', 'kategori': 'Coğrafya',
     'aciklama': 'Her yanlış tahminde yeni bir ipucu açılır. 6 hakta günün ülkesini bul, her gün yeni ülke!',
     'kapak': 'gunun_ulkesi',
     'icerik': {'bulmacalar': ulke_bulmacalari('tr'), 'secenekler': ulke_secenekleri('tr'),
                'tanitim': ('Her gün gizli bir ülke seçilir. İlk ipucu kıtadır; her yanlış tahminde nüfus, bayrak '
                            'renkleri, ülkenin ünlü olduğu şey, başkentin baş harfi ve sonunda başkentin kendisi '
                            'açılır. Altı tahmin hakkın var. Herkes aynı gün aynı ülkeyi çözer; sonucunu cevabı ele '
                            'vermeden paylaşabilirsin.')}},
    {'baslik': 'Daily Country: Guess It from the Clues', 'oyun_modu': 'gunun_ulkesi', 'kategori': 'Geography',
     'dil': 'en',
     'aciklama': 'Every wrong guess reveals a new clue. Find the country of the day in 6 tries!',
     'kapak': 'en_ulke',
     'icerik': {'bulmacalar': ulke_bulmacalari('en'), 'secenekler': ulke_secenekleri('en'),
                'tanitim': ('A secret country is picked every day. The first clue is the continent; each wrong guess '
                            'reveals the population, the flag colours, what the country is famous for, the first '
                            'letter of the capital and finally the capital itself. You have six guesses.')}},
]



# ---------------------------------------------------------------------------
# ENGLISH — ek testler (/en)
# ---------------------------------------------------------------------------
EN_UCL = [
    {'ad': 'Real Madrid', 'kabul': ['Real', 'Madrid'], 'etiket': '9×'},
    {'ad': 'Barcelona', 'kabul': ['Barca', 'Barça', 'FC Barcelona'], 'etiket': '4×'},
    {'ad': 'Bayern Munich', 'kabul': ['Bayern', 'Bayern München', 'FC Bayern'], 'etiket': '3×'},
    {'ad': 'AC Milan', 'kabul': ['Milan'], 'etiket': '2×'},
    {'ad': 'Liverpool', 'kabul': [], 'etiket': '2×'},
    {'ad': 'Chelsea', 'kabul': [], 'etiket': '2×'},
    {'ad': 'Porto', 'kabul': ['FC Porto'], 'etiket': '1×'},
    {'ad': 'Manchester United', 'kabul': ['Man Utd', 'Man United'], 'etiket': '1×'},
    {'ad': 'Inter', 'kabul': ['Inter Milan', 'Internazionale'], 'etiket': '1×'},
    {'ad': 'Manchester City', 'kabul': ['Man City'], 'etiket': '1×'},
    {'ad': 'Paris Saint-Germain', 'kabul': ['PSG', 'Paris'], 'etiket': '1×'},
]

EN_ABD_EYALET = [_il(*x) for x in [
    ('Alabama', 'AL'), ('Alaska', 'AK'), ('Arizona', 'AZ'), ('Arkansas', 'AR'), ('California', 'CA'), ('Colorado', 'CO'),
    ('Connecticut', 'CT'), ('Delaware', 'DE'), ('Florida', 'FL'), ('Georgia', 'GA'), ('Hawaii', 'HI'), ('Idaho', 'ID'),
    ('Illinois', 'IL'), ('Indiana', 'IN'), ('Iowa', 'IA'), ('Kansas', 'KS'), ('Kentucky', 'KY'), ('Louisiana', 'LA'),
    ('Maine', 'ME'), ('Maryland', 'MD'), ('Massachusetts', 'MA'), ('Michigan', 'MI'), ('Minnesota', 'MN'),
    ('Mississippi', 'MS'), ('Missouri', 'MO'), ('Montana', 'MT'), ('Nebraska', 'NE'), ('Nevada', 'NV'),
    ('New Hampshire', 'NH'), ('New Jersey', 'NJ'), ('New Mexico', 'NM'), ('New York', 'NY'), ('North Carolina', 'NC'),
    ('North Dakota', 'ND'), ('Ohio', 'OH'), ('Oklahoma', 'OK'), ('Oregon', 'OR'), ('Pennsylvania', 'PA'),
    ('Rhode Island', 'RI'), ('South Carolina', 'SC'), ('South Dakota', 'SD'), ('Tennessee', 'TN'), ('Texas', 'TX'),
    ('Utah', 'UT'), ('Vermont', 'VT'), ('Virginia', 'VA'), ('Washington', 'WA'), ('West Virginia', 'WV'),
    ('Wisconsin', 'WI'), ('Wyoming', 'WY')]]

EN_FUTBOL_TARIHI = [
    _olay('The Football Association is founded in London', 1863, '📜'), _olay('FIFA is founded', 1904, '🌐'),
    _olay('The first World Cup is played in Uruguay', 1930, '🏆'), _olay('The European Cup is launched', 1955, '🇪🇺'),
    _olay('A 17-year-old Pelé wins his first World Cup', 1958, '👑'), _olay('Maradona’s “Hand of God” goal', 1986, '✋'),
    _olay('The first Premier League season kicks off', 1992, '🦁'), _olay('The Bosman ruling changes transfers', 1995, '⚖️'),
    _olay('Manchester United win the treble', 1999, '🔴'), _olay('Liverpool’s comeback in Istanbul', 2005, '🔥'),
    _olay('Barcelona win six trophies in one year', 2009, '🔵'), _olay('Spain win their first World Cup', 2010, '🇪🇸'),
    _olay('Germany beat Brazil 7–1', 2014, '😱'), _olay('Leicester City win the Premier League', 2016, '🦊'),
    _olay('Argentina win the World Cup in Qatar', 2022, '🇦🇷'),
]

EN_DIZILER = [
    _emoji('🐉👑❄️', 'Game of Thrones'), _emoji('🧪💊🚐', 'Breaking Bad'), _emoji('👽🚲🔦', 'Stranger Things'),
    _emoji('☕👫🛋️', 'Friends'), _emoji('🦑💰🎮', 'Squid Game'), _emoji('🏢📎😐', 'The Office'),
    _emoji('🟡👨‍👩‍👧‍👦🍩', 'The Simpsons'), _emoji('🔍🕵️‍♂️🎻', 'Sherlock'), _emoji('👑🇬🇧', 'The Crown'),
    _emoji('🎭💵🏦', 'Money Heist'), _emoji('🧢🪒🥃', 'Peaky Blinders'), _emoji('🧟‍♂️🚶‍♂️🔫', 'The Walking Dead'),
]
EN_DIZILER_YEDEK = ['Lost', 'Dexter', 'Suits', 'Narcos', 'The Witcher', 'Black Mirror', 'The Mandalorian', 'The Boys']

EN_VALORANT_ROLU = {
    'tanitim': ('Duelist, initiator, controller or sentinel? Answer eight questions about how you play and how you '
                'think, and find the Valorant role that fits you best. There are no wrong answers; share your role '
                'and build a full five-stack with your friends.'),
    'sonuclar': {
        'duelist': {'ad': 'Duelist', 'emoji': '⚔️',
                    'aciklama': 'You entry first and ask questions later. Confident, fast and hungry for frags, '
                                'you create space so your team can follow.'},
        'initiator': {'ad': 'Initiator', 'emoji': '🦉',
                      'aciklama': 'Information is your weapon. You set up fights, reveal enemies and make sure '
                                  'your team never walks in blind.'},
        'controller': {'ad': 'Controller', 'emoji': '🌫️',
                       'aciklama': 'The calm strategist. You shape the map with smokes, call the plays and see the '
                                   'round three steps ahead.'},
        'sentinel': {'ad': 'Sentinel', 'emoji': '🛡️',
                     'aciklama': 'Patient and reliable. You lock down your site, watch the flank and win the rounds '
                                 'nobody else notices.'},
    },
    'sorular': [
        {'metin': 'The round starts. What do you do first?', 'secenekler': [
            {'metin': 'Rush to the site', 'sonuc': 'duelist'}, {'metin': 'Check for enemies with a scan', 'sonuc': 'initiator'},
            {'metin': 'Plan the smokes', 'sonuc': 'controller'}, {'metin': 'Set my traps', 'sonuc': 'sentinel'}]},
        {'metin': 'Your favourite part of a match?', 'secenekler': [
            {'metin': 'A four-kill round', 'sonuc': 'duelist'}, {'metin': 'The perfect assist', 'sonuc': 'initiator'},
            {'metin': 'A retake that I called', 'sonuc': 'controller'}, {'metin': 'Stopping a flank alone', 'sonuc': 'sentinel'}]},
        {'metin': 'In a group chat you are...', 'secenekler': [
            {'metin': 'The loudest one', 'sonuc': 'duelist'}, {'metin': 'The one who shares the news', 'sonuc': 'initiator'},
            {'metin': 'The one who makes the plans', 'sonuc': 'controller'}, {'metin': 'The one who reads everything', 'sonuc': 'sentinel'}]},
        {'metin': 'Pick a superpower.', 'secenekler': [
            {'metin': 'Teleporting', 'sonuc': 'duelist'}, {'metin': 'Seeing through walls', 'sonuc': 'initiator'},
            {'metin': 'Controlling the weather', 'sonuc': 'controller'}, {'metin': 'An unbreakable shield', 'sonuc': 'sentinel'}]},
        {'metin': 'Your team is losing 2–8. You...', 'secenekler': [
            {'metin': 'Try to carry with aim', 'sonuc': 'duelist'}, {'metin': 'Find out what they are doing', 'sonuc': 'initiator'},
            {'metin': 'Change the strategy', 'sonuc': 'controller'}, {'metin': 'Keep everyone calm', 'sonuc': 'sentinel'}]},
        {'metin': 'Your weekend plan?', 'secenekler': [
            {'metin': 'Something spontaneous', 'sonuc': 'duelist'}, {'metin': 'Trying something new', 'sonuc': 'initiator'},
            {'metin': 'A plan with a schedule', 'sonuc': 'controller'}, {'metin': 'A cosy night in', 'sonuc': 'sentinel'}]},
        {'metin': 'Favourite weapon?', 'secenekler': [
            {'metin': 'Jett-style Operator flicks', 'sonuc': 'duelist'}, {'metin': 'Spectre on the move', 'sonuc': 'initiator'},
            {'metin': 'A steady Vandal', 'sonuc': 'controller'}, {'metin': 'Judge in a corner', 'sonuc': 'sentinel'}]},
        {'metin': 'What do teammates say about you?', 'secenekler': [
            {'metin': '“Insane aim”', 'sonuc': 'duelist'}, {'metin': '“Great info”', 'sonuc': 'initiator'},
            {'metin': '“Good calls”', 'sonuc': 'controller'}, {'metin': '“Always has my back”', 'sonuc': 'sentinel'}]},
    ],
}

VARSAYILAN_TESTLER += [
    {'baslik': 'Name Every Champions League Winner (2000–2025)', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Sports',
     'dil': 'en', 'aciklama': '11 clubs won the Champions League from 2000 to 2025. Can you name them all in 2 minutes?',
     'kapak': 'en_ucl',
     'icerik': {'sure': 120, 'yonerge': 'Type a winning club', 'ogeler': EN_UCL,
                'tanitim': ('Between 2000 and 2025, eleven different clubs lifted the Champions League trophy. Real '
                            'Madrid alone won it nine times in that period. Name every winner in two minutes; the '
                            'number on each box is how many titles that club won between 2000 and 2025.')}},
    {'baslik': 'Name All 50 US States', 'oyun_modu': 'listeyi_tamamla', 'kategori': 'Geography', 'dil': 'en',
     'aciklama': 'The classic geography challenge: name all 50 US states in 10 minutes.',
     'kapak': 'en_eyalet',
     'icerik': {'sure': 600, 'yonerge': 'Type a US state', 'ogeler': EN_ABD_EYALET,
                'tanitim': ('Fifty states, ten minutes. Two-letter postal codes like TX or NY count too. Tip: go '
                            'region by region, coast to coast, and the last few states will come back to you.')}},
    {'baslik': 'Football History Timeline', 'oyun_modu': 'zaman_cizelgesi', 'kategori': 'Sports', 'dil': 'en',
     'aciklama': 'From 1863 to Qatar 2022: put football’s biggest moments in order. 3 lives.',
     'kapak': 'en_futbol',
     'icerik': {'ogeler': EN_FUTBOL_TARIHI, 'can': 3,
                'tanitim': ('Did the Bosman ruling come before the Premier League? Was Leicester’s miracle before '
                            'Germany’s 7–1? Place each moment on the timeline. Three wrong placements and you are out.')}},
    {'baslik': 'Guess the TV Show from Emojis', 'oyun_modu': 'emojiden_bil', 'kategori': 'TV', 'dil': 'en',
     'aciklama': 'Look at the emojis, name the series! 12 famous TV shows, 4 options each.',
     'kapak': 'en_dizi',
     'icerik': {'sorular': EN_DIZILER, 'yedek': EN_DIZILER_YEDEK,
                'tanitim': ('Twelve hit TV series told in three emojis each. Pick the right title out of four; the '
                            'faster you answer, the more points you score.')}},
    {'baslik': 'Which Valorant Role Are You?', 'oyun_modu': 'kisilik_testi', 'kategori': 'Gaming', 'dil': 'en',
     'aciklama': 'Duelist, initiator, controller or sentinel? Eight questions to find your Valorant role.',
     'kapak': 'en_valorant', 'icerik': EN_VALORANT_ROLU},
]


def _oge_sayisi(mod, icerik):
    if mod == 'kisilik_testi':
        return len(icerik.get('sorular', []))
    if mod in ('listeyi_tamamla', 'zaman_cizelgesi'):
        return len(icerik.get('ogeler', []))
    if mod in ('emojiden_bil', 'coktan_secmeli'):
        return len(icerik.get('sorular', []))
    if mod == 'turnuva_agaci':
        return len(icerik.get('adaylar', []))
    if mod == 'hangi_yer':
        return len(icerik.get('fotolar', []))
    return 0


# Az testi olan kategorilere eklenen 30 test (içerikleri ayrı dosyada)
from yeni_testler import TESTLER as _YENI_TESTLER
VARSAYILAN_TESTLER += _YENI_TESTLER

# Goodbye 2026 kataloğu (/goodbye-2026)
from goodbye_2026 import TESTLER as _GOODBYE_TESTLER
VARSAYILAN_TESTLER += _GOODBYE_TESTLER


# Gerçek fotoğraflı testler: her kategoriye beş test
from resimli_testler import TESTLER as _RESIMLI_TESTLER
VARSAYILAN_TESTLER += _RESIMLI_TESTLER

# Fotoğraflı testlerin İngilizceleri (/en)
from ingilizce_testler import TESTLER as _INGILIZCE_TESTLER
VARSAYILAN_TESTLER += _INGILIZCE_TESTLER

# Hangi Yer? fotoğraf paketleri (/hangi-yer)
import hangi_yer
VARSAYILAN_TESTLER += hangi_yer.TESTLER


def varsayilan_testleri_esitle(db, Oyun):
    eklenen = guncellenen = 0
    for t in VARSAYILAN_TESTLER:
        icerik = dict(t['icerik'])
        icerik['oge_sayisi'] = _oge_sayisi(t['oyun_modu'], icerik)
        icerik_json = json.dumps(icerik, ensure_ascii=False, sort_keys=True)
        resim = t.get('resim') or KAPAK.format(t['kapak'])
        oyun = Oyun.query.filter_by(baslik=t['baslik'], oyun_modu=t['oyun_modu']).first()
        if not oyun:
            db.session.add(Oyun(baslik=t['baslik'], aciklama=t['aciklama'], kategori=t['kategori'],
                                oyun_modu=t['oyun_modu'], resim_url=resim, icerik=icerik_json,
                                oynanma_sayisi=0, bitirilme_sayisi=0, dil=t.get('dil', 'tr')))
            eklenen += 1
        elif (oyun.icerik != icerik_json or oyun.aciklama != t['aciklama'] or oyun.resim_url != resim
              or oyun.kategori != t['kategori'] or (oyun.dil or 'tr') != t.get('dil', 'tr')):
            oyun.icerik, oyun.aciklama, oyun.resim_url, oyun.kategori = icerik_json, t['aciklama'], resim, t['kategori']
            oyun.dil = t.get('dil', 'tr')
            guncellenen += 1
    if eklenen or guncellenen:
        db.session.commit()
    print(f"✅ Yeni mod testleri: {eklenen} eklendi, {guncellenen} güncellendi.")


# ---------------------------------------------------------------------------
# Kullanıcıların kendi testleri: test oluşturucudan gelen içeriği doğrula
# ---------------------------------------------------------------------------
DUZENLENEBILIR_MODLAR = ('kisilik_testi', 'listeyi_tamamla', 'zaman_cizelgesi', 'emojiden_bil', 'hangi_yer')


def _bas_harf(alan):
    return alan[:1].upper() + alan[1:]


def _metin(deger, alan, en_az=1, en_cok=100):
    m = ' '.join(str(deger or '').split())
    if len(m) < en_az:
        raise ValueError('%s boş olamaz.' % _bas_harf(alan))
    if len(m) > en_cok:
        raise ValueError('%s en fazla %d karakter olabilir.' % (_bas_harf(alan), en_cok))
    return m


def _adet(liste, alan, en_az, en_cok):
    if not isinstance(liste, list):
        raise ValueError('%s listesi bozuk.' % _bas_harf(alan))
    if len(liste) < en_az:
        raise ValueError('En az %d %s gerekli.' % (en_az, alan))
    if len(liste) > en_cok:
        raise ValueError('En fazla %d %s eklenebilir.' % (en_cok, alan))
    return liste


def icerik_dogrula(mod, veri):
    """Kullanıcının gönderdiği içeriği temizler; sorun varsa ValueError (Türkçe mesaj)."""
    if mod not in DUZENLENEBILIR_MODLAR or not isinstance(veri, dict):
        raise ValueError('Bu mod düzenlenemiyor.')
    temiz = {}
    if veri.get('tanitim'):
        temiz['tanitim'] = _metin(veri['tanitim'], 'Tanıtım', 0, 600)

    if mod == 'kisilik_testi':
        sonuclar = {}
        for i, s in enumerate(_adet(veri.get('sonuclar'), 'sonuç', 2, 8)):
            anahtar = 's%d' % (i + 1)
            sonuclar[anahtar] = {'ad': _metin(s.get('ad'), 'Sonuç adı', 1, 40),
                                 'emoji': _metin(s.get('emoji'), 'Emoji', 0, 8) or '✨',
                                 'aciklama': _metin(s.get('aciklama'), 'Sonuç açıklaması', 0, 300)}
        sira = list(sonuclar)
        sorular = []
        for s in _adet(veri.get('sorular'), 'soru', 3, 20):
            secenekler = []
            for c in _adet(s.get('secenekler'), 'seçenek (her soruda)', 2, 6):
                try:
                    hedef = sira[int(c.get('sonuc'))]
                except (TypeError, ValueError, IndexError):
                    raise ValueError('Her seçeneğin bir sonuca bağlanması gerekli.')
                secenekler.append({'metin': _metin(c.get('metin'), 'Seçenek', 1, 80), 'sonuc': hedef})
            sorular.append({'metin': _metin(s.get('metin'), 'Soru', 1, 150), 'secenekler': secenekler})
        temiz.update(sonuclar=sonuclar, sorular=sorular)

    elif mod == 'listeyi_tamamla':
        try:
            sure = int(veri.get('sure') or 300)
        except (TypeError, ValueError):
            raise ValueError('Süre sayı olmalı.')
        ogeler, gorulen = [], set()
        for o in _adet(veri.get('ogeler'), 'cevap', 3, 300):
            ad = _metin(o.get('ad'), 'Cevap', 1, 60)
            if ad.lower() in gorulen:
                raise ValueError('"%s" iki kez yazılmış.' % ad)
            gorulen.add(ad.lower())
            kabul = [_metin(k, 'Alternatif yazım', 1, 60) for k in (o.get('kabul') or [])[:5] if str(k).strip()]
            oge = {'ad': ad, 'kabul': [ad] + kabul}
            if o.get('etiket'):
                oge['etiket'] = _metin(o['etiket'], 'Etiket', 0, 10)
            ogeler.append(oge)
        temiz.update(sure=max(30, min(sure, 1800)), ogeler=ogeler,
                     yonerge=_metin(veri.get('yonerge') or 'Cevabı yaz…', 'Yönerge', 1, 100))

    elif mod == 'zaman_cizelgesi':
        ogeler = []
        for o in _adet(veri.get('ogeler'), 'olay', 4, 60):
            try:
                yil = int(o.get('yil'))
            except (TypeError, ValueError):
                raise ValueError('Her olayın yılı sayı olmalı.')
            if not -5000 <= yil <= 2100:
                raise ValueError('Yıl -5000 ile 2100 arasında olmalı.')
            ogeler.append({'ad': _metin(o.get('ad'), 'Olay', 1, 80), 'yil': yil,
                           'emoji': _metin(o.get('emoji'), 'Emoji', 0, 8) or '📌'})
        temiz.update(ogeler=ogeler, can=3)

    elif mod == 'emojiden_bil':
        sorular, gorulen = [], set()
        for s in _adet(veri.get('sorular'), 'soru', 4, 40):
            cevap = _metin(s.get('cevap'), 'Cevap', 1, 60)
            if cevap.lower() in gorulen:
                raise ValueError('"%s" cevabı iki kez yazılmış.' % cevap)
            gorulen.add(cevap.lower())
            sorular.append({'emoji': _metin(s.get('emoji'), 'Emoji', 1, 20), 'cevap': cevap})
        yedek = [_metin(y, 'Yanlış şık', 1, 60) for y in (veri.get('yedek') or [])[:40] if str(y).strip()]
        temiz.update(sorular=sorular, yedek=yedek)

    elif mod == 'hangi_yer':
        temiz.update(hangi_yer.icerik_dogrula(veri, _metin, _adet))

    temiz['oge_sayisi'] = _oge_sayisi(mod, temiz)
    return temiz
