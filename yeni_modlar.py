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


def _oge_sayisi(mod, icerik):
    if mod == 'kisilik_testi':
        return len(icerik.get('sorular', []))
    if mod in ('listeyi_tamamla', 'zaman_cizelgesi'):
        return len(icerik.get('ogeler', []))
    if mod == 'emojiden_bil':
        return len(icerik.get('sorular', []))
    return 0


def varsayilan_testleri_esitle(db, Oyun):
    eklenen = guncellenen = 0
    for t in VARSAYILAN_TESTLER:
        icerik = dict(t['icerik'])
        icerik['oge_sayisi'] = _oge_sayisi(t['oyun_modu'], icerik)
        icerik_json = json.dumps(icerik, ensure_ascii=False, sort_keys=True)
        resim = KAPAK.format(t['kapak'])
        oyun = Oyun.query.filter_by(baslik=t['baslik'], oyun_modu=t['oyun_modu']).first()
        if not oyun:
            db.session.add(Oyun(baslik=t['baslik'], aciklama=t['aciklama'], kategori=t['kategori'],
                                oyun_modu=t['oyun_modu'], resim_url=resim, icerik=icerik_json,
                                oynanma_sayisi=0, bitirilme_sayisi=0))
            eklenen += 1
        elif (oyun.icerik != icerik_json or oyun.aciklama != t['aciklama']
              or oyun.resim_url != resim or oyun.kategori != t['kategori']):
            oyun.icerik, oyun.aciklama, oyun.resim_url, oyun.kategori = icerik_json, t['aciklama'], resim, t['kategori']
            guncellenen += 1
    if eklenen or guncellenen:
        db.session.commit()
    print(f"✅ Yeni mod testleri: {eklenen} eklendi, {guncellenen} güncellendi.")
