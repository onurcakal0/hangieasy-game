"""Kozmetikler: profil çerçeveleri ve ünvanlar.

Mağazada HE-Coin ile alınır, envantere eklenir; kullanıcı envanterinden birini kuşanır ya da çıkarır.
Kuşanılan çerçeve/ünvan profilde, günlük sıralamada ve yorumlarda görünür.

    POST /api/kusan   {"tip": "cerceve"|"unvan", "id": "<kimlik>" | ""}   ("" = çıkar)
"""
from flask import jsonify, request

# (kimlik, ad, fiyat, açıklama, önizleme emojisi)
CERCEVELER = [
    ('frame-sakura', 'Sakura', 1000, 'Pembe kiraz çiçeği tonlarında yumuşak bir ışıltı.', '🌸'),
    ('frame-toxic', 'Zehirli Duman', 1200, 'Toksik yeşil aurasıyla rakiplerini boğan çerçeve.', '🧪'),
    ('frame-neon', 'Siber Komuta', 1500, 'Neon mavi parıltısıyla teknolojinin zirvesi.', '😎'),
    ('frame-ice', 'Mutlak Sıfır', 1800, 'Buzdan yapılmış, dondurucu saf çerçeve.', '❄️'),
    ('frame-fire', 'Cehennem Ateşi', 2000, 'Alev alev yanan, korku salan görünüm.', '🔥'),
    ('frame-matrix', 'Matrix', 2500, 'Yeşil kod yağmuru gibi kesik kesik akan çerçeve.', '🕶️'),
    ('frame-gold', 'Altın Taç', 3000, 'Saf altın parıltısı. Zengin olduğunu herkes bilsin.', '👑'),
    ('frame-rainbow', 'Gökkuşağı', 4000, 'Sürekli renk değiştiren canlı halka.', '🌈'),
    ('frame-boss', 'Patronun İmzası', 5000, 'Yalnızca elit oyuncuların taşıdığı pembe VIP çerçeve.', '😈'),
    ('frame-galaxy', 'Galaksi', 6000, 'Mor ve pembe yıldız tozuyla dönen kozmik halka.', '🌌'),
]

# Mağazada satılmaz, etkinlik ödülü olarak verilir
OZEL_CERCEVELER = [('frame-kis', 'Kar Fırtınası', 0, 'Kış Kupası 2027 görevlerinin hepsini bitirenlere özel.', '🌨️')]
OZEL_UNVANLAR = [('Kış Şampiyonu', 0, 'efsanevi', '❄️')]

# nadirlik: (ad, renk)
NADIRLIK = {
    'siradan': ('Sıradan', '#c9bbe6'),
    'nadir': ('Nadir', '#3de0ff'),
    'epik': ('Epik', '#c58cff'),
    'efsanevi': ('Efsanevi', '#ffb84d'),
}

# (ad = kimlik, fiyat, nadirlik, emoji). Eski satın alımlar adla tutulduğu için kimlik addır.
UNVANLAR = [
    ('Çaylak', 100, 'siradan', '🐣'),
    ('Meraklı Kedi', 150, 'siradan', '🐱'),
    ('Quiz Sever', 200, 'siradan', '🧩'),
    ('Kahve Bağımlısı', 250, 'siradan', '☕'),
    ('Gece Kuşu', 300, 'siradan', '🦉'),
    ('Şanslı', 350, 'siradan', '🍀'),
    ('Tahminci', 400, 'siradan', '🔮'),
    ('Çay Ustası', 450, 'siradan', '🫖'),
    ('Bilgi Avcısı', 500, 'siradan', '🏹'),
    ('Gizli Ajan', 600, 'nadir', '🕵️'),
    ('Ezber Bozan', 700, 'nadir', '💥'),
    ('Siber Korsan', 800, 'nadir', '💻'),
    ('Strateji Uzmanı', 900, 'nadir', '♟️'),
    ('Futbol Gurusu', 1000, 'nadir', '⚽'),
    ('Sinefil', 1100, 'nadir', '🎬'),
    ('Tarih Kurdu', 1200, 'nadir', '📜'),
    ('Harita Ustası', 1300, 'nadir', '🗺️'),
    ('Kelime Cambazı', 1400, 'nadir', '🔤'),
    ('Zihin Okuyucu', 1500, 'nadir', '🧠'),
    ('Hız Treni', 1700, 'nadir', '🚄'),
    ('Sınav Canavarı', 2000, 'nadir', '👹'),
    ('Şirket Sahibi', 2500, 'epik', '💼'),
    ('Profesör', 3000, 'epik', '🎓'),
    ('Dâhi', 3500, 'epik', '💡'),
    ('Bilge', 4000, 'epik', '🧙'),
    ('Ansiklopedi', 4500, 'epik', '📚'),
    ('Kral', 5000, 'epik', '🤴'),
    ('Kraliçe', 5000, 'epik', '👸'),
    ('Satranç Ustası', 6000, 'epik', '♛'),
    ('Efsane Avcısı', 7000, 'epik', '🐉'),
    ('Gölge Lord', 8000, 'epik', '🌑'),
    ('Yaşayan Efsane', 10000, 'efsanevi', '🔥'),
    ('Bilgi Tanrısı', 15000, 'efsanevi', '⚡'),
    ('Ölümsüz', 20000, 'efsanevi', '♾️'),
    ('Oyunun İlahı', 25000, 'efsanevi', '🌟'),
    ('HangiEasy Efsanesi', 30000, 'efsanevi', '🏆'),
]

_CERCEVE = {c[0]: c for c in CERCEVELER + OZEL_CERCEVELER}
_UNVAN = {u[0]: u for u in UNVANLAR + OZEL_UNVANLAR}


def magaza_fiyatlari():
    """MAGAZA_URUNLERI'ne eklenecek (kimlik, tip) -> fiyat eşlemesi."""
    fiyat = {(c[0], 'cerceve'): c[2] for c in CERCEVELER}
    fiyat.update({(u[0], 'unvan'): u[1] for u in UNVANLAR})
    return fiyat


def _liste(metin):
    return [x for x in (metin or '').split(',') if x]


def unvan_bilgi(ad):
    """Ünvan için görünüm bilgisi; bilinmeyen ünvanda sade varsayılan."""
    if not ad:
        return None
    u = _UNVAN.get(ad)
    if not u:
        return dict(ad=ad, emoji='🏷️', nadirlik='siradan', renk=NADIRLIK['siradan'][1])
    return dict(ad=u[0], emoji=u[3], nadirlik=u[2], renk=NADIRLIK[u[2]][1])


def gecerli_cerceve(k):
    c = getattr(k, 'profil_cercevesi', None)
    return c if c and c != 'standart' and c in _CERCEVE else None


def kimlik(k):
    """Sıralama / yorum satırı için: resim, çerçeve, ünvan."""
    if not k:
        return dict(resim=None, cerceve=None, unvan=None)
    u = unvan_bilgi(getattr(k, 'aktif_unvan', None))
    return dict(resim=k.profil_resmi or None, cerceve=gecerli_cerceve(k),
                unvan=u and dict(ad=u['ad'], emoji=u['emoji'], renk=u['renk']))


def envanter(k):
    sahip_c, sahip_u = set(_liste(k.sahip_olunan_cerceveler)), set(_liste(k.sahip_olunan_unvanlar))
    cerceveler = [dict(id=c[0], ad=c[1], emoji=c[4]) for c in CERCEVELER + OZEL_CERCEVELER if c[0] in sahip_c]
    unvanlar = [dict(unvan_bilgi(u), id=u) for u in sahip_u]
    sira = {u[0]: i for i, u in enumerate(UNVANLAR + OZEL_UNVANLAR)}
    unvanlar.sort(key=lambda x: sira.get(x['id'], -1), reverse=True)
    return dict(cerceveler=cerceveler, unvanlar=unvanlar,
                aktif_cerceve=gecerli_cerceve(k), aktif_unvan=getattr(k, 'aktif_unvan', None))


def rotalari_kur(app, db, aktif_kullanici_getir):
    app.jinja_env.globals.update(KOZMETIK_CERCEVELER=CERCEVELER, KOZMETIK_UNVANLAR=UNVANLAR,
                                 KOZMETIK_NADIRLIK=NADIRLIK, unvan_bilgi=unvan_bilgi,
                                 kozmetik_envanter=envanter, gecerli_cerceve=gecerli_cerceve)

    @app.route('/api/kusan', methods=['POST'])
    def kozmetik_kusan():
        k = aktif_kullanici_getir()
        if not k:
            return jsonify(hata='Giriş yapmalısın.'), 401
        veri = request.get_json(silent=True) or {}
        tip, kimlik_id = veri.get('tip'), (veri.get('id') or '').strip()
        if tip == 'cerceve':
            if kimlik_id and (kimlik_id not in _CERCEVE or kimlik_id not in _liste(k.sahip_olunan_cerceveler)):
                return jsonify(hata='Bu çerçeve envanterinde yok.'), 400
            k.profil_cercevesi = kimlik_id or 'standart'
        elif tip == 'unvan':
            if kimlik_id and kimlik_id not in _liste(k.sahip_olunan_unvanlar):
                return jsonify(hata='Bu ünvan envanterinde yok.'), 400
            k.aktif_unvan = kimlik_id or None
        else:
            return jsonify(hata='Geçersiz istek.'), 400
        db.session.commit()
        return jsonify(tamam=True, cerceve=gecerli_cerceve(k), unvan=k.aktif_unvan)
