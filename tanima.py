"""'Beni ne kadar tanıyorsun?' testi. Üyelik gerekmez.

    GET  /beni-ne-kadar-taniyorsun     testi hazırla
    POST /api/tani/kur                 {isim, sorular: [{soru, secenekler, dogru}]} -> {kod, anahtar}
    GET  /tani/<kod>                   arkadaş çözer (cevaplar sayfaya yazılmaz)
    POST /api/tani/<kod>/cevap         {isim, cevaplar: [0-3]}
    GET  /tani/<kod>/sonuclar?a=...    testin sahibi: kim kaç bildi
    POST /api/tani/<kod>/sil           {a, cevap_id?}  cevap_id yoksa bütün test silinir

Sahiplik: üyeyse hesabı, değilse yalnızca kurana verilen gizli anahtar.
"""
import json
import re
import secrets
from datetime import datetime

from flask import abort, g, jsonify, render_template, request, session

EN_AZ, EN_COK = 5, 15
CEVAP_SINIRI = 500
HARFLER = 'abcdefghjkmnpqrstuvwxyz23456789'
LINK = re.compile(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|xyz|link|site|online|shop|bet|ly|io|me)\b', re.I)

# (kurana sorulan, arkadaşa sorulan, şıklar)
SORULAR = [
    ('En sevdiğin mevsim hangisi?', 'En sevdiği mevsim hangisi?', ['İlkbahar', 'Yaz', 'Sonbahar', 'Kış']),
    ('Boş bir günde ilk ne yaparsın?', 'Boş bir günde ilk ne yapar?', ['Uyur', 'Dışarı çıkar', 'Dizi açar', 'Oyun oynar']),
    ('Çay mı, kahve mi?', 'Ne içer?', ['Çay', 'Türk kahvesi', 'Filtre kahve', 'İkisi de değil']),
    ('En çok neye sinirlenirsin?', 'En çok neye sinirlenir?', ['Bekletilmeye', 'Yalana', 'Gürültüye', 'Telefonuna bakılmasına']),
    ('Hayalindeki tatil nasıl?', 'Hayalindeki tatil nasıl?', ['Deniz ve kum', 'Dağ evi', 'Yeni bir şehir', 'Kamp']),
    ('En sevdiğin yemek türü?', 'En sevdiği yemek türü hangisi?', ['Ev yemeği', 'Kebap', 'Pizza ve burger', 'Deniz ürünü']),
    ('Hangi süper gücü seçerdin?', 'Hangi süper gücü seçerdi?', ['Görünmezlik', 'Uçmak', 'Zihin okumak', 'Zamanı durdurmak']),
    ('Mesajlara nasıl cevap verirsin?', 'Mesajlara nasıl cevap verir?', ['Hemen', 'Görür, unutur', 'Ses kaydıyla', 'Tek kelimeyle']),
    ('Sabah insanı mısın?', 'Uyku düzeni nasıldır?', ['Erken kalkar', 'Gece kuşudur', 'Her gün değişir', 'Hep uykuludur']),
    ('En büyük korkun hangisi?', 'En büyük korkusu hangisi?', ['Yükseklik', 'Böcekler', 'Karanlık', 'Yalnız kalmak']),
    ('Piyangodan büyük para çıksa ilk ne alırsın?', 'Piyangodan büyük para çıksa ilk ne alır?', ['Ev', 'Araba', 'Dünya turu', 'Bankaya koyar']),
    ('En çok hangi tür film izlersin?', 'En çok hangi tür film izler?', ['Komedi', 'Korku', 'Aksiyon', 'Romantik']),
    ('Evcil hayvanın olsa hangisi olurdu?', 'Evcil hayvanı olsa hangisi olurdu?', ['Kedi', 'Köpek', 'Kuş', 'Hiçbiri']),
    ('Kavga edince ne yaparsın?', 'Kavga edince ne yapar?', ['Hemen barışır', 'Susar', 'Konuşup çözer', 'Karşıdan bekler']),
    ('Telefonunda en çok hangi uygulama açık?', 'Telefonunda en çok ne açık?', ['Instagram', 'TikTok', 'YouTube', 'WhatsApp']),
    ('Tatlı mı, tuzlu mu?', 'Canı en çok ne çeker?', ['Çikolata', 'Cips', 'Meyve', 'Sütlü tatlı']),
    ('Arkadaş grubunda rolün ne?', 'Arkadaş grubundaki rolü ne?', ['Komik olan', 'Plan yapan', 'Dert dinleyen', 'Hep geç kalan']),
    ('Okulda en sevdiğin ders hangisiydi?', 'Okulda en sevdiği ders hangisiydi?', ['Matematik', 'Edebiyat', 'Beden eğitimi', 'Resim ve müzik']),
    ('En çok hangi rengi giyersin?', 'En çok hangi rengi giyer?', ['Siyah', 'Beyaz', 'Mavi', 'Canlı renkler']),
    ('Issız adaya ne götürürdün?', 'Issız adaya ne götürürdü?', ['Telefon', 'Kitap', 'Çakmak', 'En yakın arkadaşını']),
    ('Doğum gününü nasıl kutlarsın?', 'Doğum gününü nasıl kutlar?', ['Büyük parti', 'Birkaç yakın arkadaş', 'Ailesiyle', 'Sıradan bir gün gibi']),
    ('Neyi asla paylaşmazsın?', 'Neyi asla paylaşmaz?', ['Yemeğini', 'Şarjını', 'Yatağını', 'Sırrını']),
    ('Karaokede ne söylersin?', 'Karaokede ne söyler?', ['Arabesk', 'Türkçe pop', 'Yabancı şarkı', 'Sahneye çıkmaz']),
    ('En çok neye para harcarsın?', 'En çok neye para harcar?', ['Kıyafet', 'Yemek', 'Oyun ve teknoloji', 'Gezmek']),
    ('Hangi çağda yaşamak isterdin?', 'Hangi çağda yaşamak isterdi?', ['Antik çağ', 'Osmanlı dönemi', "80'ler", 'Gelecek']),
    ('Moralin bozukken ne yaparsın?', 'Morali bozukken ne yapar?', ['Müzik dinler', 'Yemek yer', 'Yalnız kalır', 'Arkadaşını arar']),
    ('Yağmur yağınca ne hissedersin?', 'Yağmur yağınca ne yapar?', ['Yürüyüşe çıkar', 'Camdan izler', 'Söylenir', 'Uyur']),
    ('En iyi yaptığın yemek ne?', 'En iyi yaptığı yemek ne?', ['Makarna', 'Menemen', 'Kek', 'Sipariş verir']),
]


def modelleri_tanimla(db):
    class TaniTest(db.Model):
        __tablename__ = 'tani_test'
        id = db.Column(db.Integer, primary_key=True)
        kod = db.Column(db.String(10), unique=True, nullable=False)
        anahtar = db.Column(db.String(32), nullable=False)
        isim = db.Column(db.String(24), nullable=False)
        kullanici_id = db.Column(db.Integer, nullable=True, index=True)
        sorular = db.Column(db.Text, nullable=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    class TaniCevap(db.Model):
        __tablename__ = 'tani_cevap'
        id = db.Column(db.Integer, primary_key=True)
        test_id = db.Column(db.Integer, db.ForeignKey('tani_test.id'), nullable=False, index=True)
        isim = db.Column(db.String(24), nullable=False)
        dogru = db.Column(db.Integer, nullable=False)
        cevaplar = db.Column(db.String(80), default='[]')
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return TaniTest, TaniCevap


def metin(x, sinir):
    """Tek satırlık kullanıcı metni: görünmez karakterler ve fazla boşluk atılır."""
    x = re.sub(r'[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]', ' ', x) if isinstance(x, str) else ''
    return ' '.join(x.split())[:sinir]


def rotalari_kur(app, db, limiter, TaniTest, TaniCevap, aktif_kullanici_getir, kanonik):
    def bul(kod):
        return TaniTest.query.filter_by(kod=kod.lower()[:10]).first() or abort(404)

    def sahibi_mi(t, anahtar):
        k = aktif_kullanici_getir()
        return bool((k and t.kullanici_id == k.id) or (anahtar and secrets.compare_digest(str(anahtar).encode(), t.anahtar.encode())))

    def siralama(t):
        toplam = len(json.loads(t.sorular))
        return [dict(id=c.id, isim=c.isim, dogru=c.dogru, yuzde=round(100 * c.dogru / toplam)) for c in
                TaniCevap.query.filter_by(test_id=t.id).order_by(TaniCevap.dogru.desc(), TaniCevap.id).limit(100).all()]

    @app.route('/beni-ne-kadar-taniyorsun')
    def tani_kur_sayfasi():
        k = aktif_kullanici_getir()
        benim = TaniTest.query.filter_by(kullanici_id=k.id).order_by(TaniTest.id.desc()).limit(10).all() if k else []
        return render_template('ozellik/tani_kur.html', bankam=[dict(sen=a, o=b, s=c) for a, b, c in SORULAR],
                               isim=k.kullanici_adi if k else '', benim=benim, kanonik=kanonik)

    @app.route('/api/tani/kur', methods=['POST'])
    @limiter.limit('15 per hour')
    def tani_kur():
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        isim, ham = metin(v.get('isim'), 24), v.get('sorular')
        if len(isim) < 2 or LINK.search(isim):
            return jsonify(hata='Adını yaz (en az 2 harf).'), 400
        if not isinstance(ham, list) or not EN_AZ <= len(ham) <= EN_COK:
            return jsonify(hata='En az %d soru cevapla.' % EN_AZ), 400
        temiz = []
        for s in ham:
            s = s if isinstance(s, dict) else {}
            soru = metin(s.get('soru'), 120)
            sik = [metin(x, 50) for x in s['secenekler']] if isinstance(s.get('secenekler'), list) else []
            if len(soru) < 3 or not 2 <= len(sik) <= 4 or not all(sik) or len(set(sik)) != len(sik) \
                    or type(s.get('dogru')) is not int or not 0 <= s['dogru'] < len(sik):
                return jsonify(hata='Sorulardan biri eksik: soru, birbirinden farklı şıklar ve cevap gerekli.'), 400
            if any(LINK.search(x) for x in [soru] + sik):
                return jsonify(hata='Sorularda link kullanılamaz.'), 400
            temiz.append(dict(soru=soru, secenekler=sik, dogru=s['dogru']))
        k = aktif_kullanici_getir()
        kod = ''.join(secrets.choice(HARFLER) for _ in range(8))
        t = TaniTest(kod=kod, anahtar=secrets.token_urlsafe(18), isim=isim, kullanici_id=k.id if k else None,
                     sorular=json.dumps(temiz, ensure_ascii=False))
        db.session.add(t)
        db.session.commit()
        return jsonify(kod=t.kod, anahtar=t.anahtar, link='%s/tani/%s' % (kanonik, t.kod))

    @app.route('/tani/<kod>')
    def tani_coz(kod):
        t = bul(kod)
        onceki = (session.get('tani') or {}).get(t.kod)
        c = db.session.get(TaniCevap, onceki) if onceki else None
        if c and c.test_id != t.id:
            c = None
        sorular = [dict(soru=s['soru'], secenekler=s['secenekler']) for s in json.loads(t.sorular)]
        return render_template('ozellik/tani_coz.html', t=t, sorular=sorular, cozdu=c, liste=siralama(t) if c else [],
                               adim=getattr(aktif_kullanici_getir(), 'kullanici_adi', ''), link='%s/tani/%s' % (kanonik, t.kod))

    @app.route('/api/tani/<kod>/cevap', methods=['POST'])
    @limiter.limit('40 per hour')
    def tani_cevapla(kod):
        t = bul(kod)
        if t.kod in (session.get('tani') or {}):
            return jsonify(hata='Bu testi zaten çözdün.'), 409
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        sorular, isim, cevaplar = json.loads(t.sorular), metin(v.get('isim'), 24), v.get('cevaplar')
        if len(isim) < 2 or LINK.search(isim):
            return jsonify(hata='Adını yaz (en az 2 harf).'), 400
        if not isinstance(cevaplar, list) or len(cevaplar) != len(sorular) or any(type(c) is not int or not 0 <= c < 4 for c in cevaplar):
            return jsonify(hata='Bütün soruları cevapla.'), 400
        if TaniCevap.query.filter_by(test_id=t.id).count() >= CEVAP_SINIRI:
            return jsonify(hata='Bu test en fazla kişi sayısına ulaştı.'), 409
        dogru = sum(c == s['dogru'] for c, s in zip(cevaplar, sorular))
        c = TaniCevap(test_id=t.id, isim=isim, dogru=dogru, cevaplar=json.dumps(cevaplar))
        db.session.add(c)
        db.session.commit()
        session['tani'] = dict(list((session.get('tani') or {}).items())[-19:] + [(t.kod, c.id)])
        return jsonify(id=c.id, dogru=dogru, toplam=len(sorular), dogrular=[s['dogru'] for s in sorular], liste=siralama(t))

    @app.route('/tani/<kod>/sonuclar')
    def tani_sonuclar(kod):
        t = bul(kod)
        if not sahibi_mi(t, request.args.get('a')):
            abort(403)
        return render_template('ozellik/tani_sonuclar.html', t=t, liste=siralama(t), toplam=len(json.loads(t.sorular)),
                               sorular=json.loads(t.sorular), a=request.args.get('a', ''), link='%s/tani/%s' % (kanonik, t.kod))

    @app.route('/api/tani/<kod>/sil', methods=['POST'])
    def tani_sil(kod):
        t = bul(kod)
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        if not sahibi_mi(t, v.get('a')):
            return jsonify(hata='Bu test sana ait değil.'), 403
        q = TaniCevap.query.filter_by(test_id=t.id)
        if v.get('cevap_id') is not None:
            q.filter_by(id=v['cevap_id'] if type(v['cevap_id']) is int else 0).delete()
        else:
            q.delete()
            db.session.delete(t)
        db.session.commit()
        return jsonify(tamam=True)

    def kullanici_verisini_sil(kid):
        idler = [i for (i,) in TaniTest.query.filter_by(kullanici_id=kid).with_entities(TaniTest.id).all()]
        if idler:
            TaniCevap.query.filter(TaniCevap.test_id.in_(idler)).delete(synchronize_session=False)
            TaniTest.query.filter(TaniTest.id.in_(idler)).delete(synchronize_session=False)
    return dict(kullanici_verisini_sil=kullanici_verisini_sil)
