"""Yılbaşı Ağacı: herkes kendi ağacını kurar, linkini paylaşır, arkadaşları dilek asar.

Dilekler 1 Ocak 2027 00.00'a (Türkiye saati) kadar mühürlüdür. Mühür sunucudadır: o ana kadar
dilek metni ağaç sahibi dahil hiç kimseye gönderilmez. Açıldıktan sonra da yalnızca sahibi okur.

    /yilbasi                    tanıtım sayfası
    /yilbasi/kur                ağaç kurma / düzenleme (üyelik ister)
    /yilbasi/<kod>              ağacın kendisi (linki bilen herkes dilek asabilir)
    2026'dan Son Mektup: açılıştan sonra sahibi ağacını ve dilekleri PDF indirir (static/js/yilbasi_mektup.js)
    /og/yilbasi/<kod>.png       link önizlemesi (1200x630)
    /og/yilbasi/<kod>-hikaye.png  Instagram/WhatsApp hikâyesi (1080x1920)

Ağacın çizimi (dallar, süs yerleri) buradaki geometriden üretilir; sayfa SVG'yi, paylaşım
görseli Pillow çizimini aynı noktalardan yapar.
"""
import hashlib
import io
import random
import re
import secrets
import threading
import time
from datetime import datetime, timedelta

from flask import abort, g, jsonify, redirect, render_template, request, session, url_for
from markupsafe import Markup

# Bütün tarihler UTC (veritabanındaki diğer tarihler gibi). Türkiye saati = UTC + 3.
ACILIS = datetime(2026, 12, 31, 21, 0, 0)        # 1 Ocak 2027 00.00
KAPANIS = datetime(2027, 1, 10, 21, 0, 0)        # bundan sonra yeni ağaç ve dilek alınmaz
TEMA_BASLANGIC = datetime(2026, 11, 30, 21, 0, 0)
TEMA_BITIS = datetime(2027, 1, 10, 21, 0, 0)     # site süslemeleri kendiliğinden kalkar

DILEK_UZUNLUK = 400
AGAC_SINIR = 500          # bir ağaca en fazla dilek
KISI_SINIR = 3            # aynı kişi aynı ağaca en fazla
SAYFA_BOYU = 28           # bir ekranda görünen süs

TEMALAR = {
    'klasik': ('Klasik', ((20, 92, 66), (39, 138, 92), (92, 196, 132))),
    'karli': ('Karlı', ((44, 98, 122), (92, 160, 182), (222, 242, 250))),
    'gece': ('Gece Partisi', ((74, 36, 140), (128, 66, 208), (255, 110, 190))),
    'altin': ('Altın', ((112, 74, 22), (182, 128, 44), (255, 218, 128))),
}
TEPELER = {'yildiz': 'Yıldız', 'kalp': 'Kalp', 'kar': 'Kar tanesi', 'top': 'Futbol topu'}
SUSLER = {
    'top_kirmizi': 'Kırmızı top', 'top_mavi': 'Mavi top', 'can': 'Çan', 'baston': 'Baston şeker',
    'yildiz': 'Yıldız', 'kalp': 'Kalp', 'kar': 'Kar tanesi', 'corap': 'Çorap',
    'kardanadam': 'Kardan adam', 'kurabiye': 'Zencefil kurabiye', 'hediye': 'Hediye', 'futbol': 'Futbol topu',
}
# Her ağaca bir kez asılan ekip notu; ağaç numarasına göre sırayla seçilir. Ağaç sahibi silebilir, silinen geri gelmez.
EKIP_ADI = 'HangiEasy Yönetim Ekibi'
EKIP_NOTLARI = [
    ('yildiz', 'Bu ağacı kurduğun için teşekkürler! 2027’de bildiğin sorular bilmediklerinden, güldüğün günler üzüldüklerinden çok olsun.'),
    ('hediye', 'Yeni yılda şıkların hep belli, cevapların hep doğru olsun. İyi ki buradasın!'),
    ('kalp', '2027 sana sağlık, huzur ve bol bol kahkaha getirsin. Bu yıl da birlikte oynayalım!'),
    ('can', 'Yeni yılın en güzel sorusu: Hangisi daha güzel, geçen yıl mı 2027 mi? Umarız cevabın her gün 2027 olur.'),
    ('kar', 'Dilek ağacın hiç boş kalmasın, etrafında seni düşünen insanlar hiç eksilmesin. Mutlu yıllar!'),
    ('kurabiye', 'Serin hiç bozulmasın, moralin hiç düşmesin. 2027’de aklındaki o şeyi yapacağına inanıyoruz.'),
    ('kardanadam', 'Yeni yıl sana erimeyen dostluklar, sıcacık sofralar ve güzel sürprizler getirsin.'),
    ('top_kirmizi', '2027’de joker hakkın bol, süren uzun, yolun açık olsun. Bizimle olduğun için teşekkür ederiz!'),
]
# (gereken dilek, ad, açıklama)
ASAMALAR = [
    (1, 'Işıklar yanar', '💡'), (5, 'Altına hediyeler gelir', '🎁'), (10, 'Kardan adam gelir', '⛄'),
    (20, 'Kuzey ışıkları başlar', '🌌'), (40, 'Efsane ağaç olur', '👑'),
]

# ------------------------------------------------------------------ geometri (600 x 760)
KATLAR = [(96 + i * 86, 96 + i * 86 + 172, 86 + i * 37) for i in range(6)]   # (üst y, alt y, yarı genişlik)
ORTA = 300


def _kat_yari(kat, y):
    ust, alt, yari = kat
    t = min(1.0, max(0.0, (y - ust) / (alt - ust)))
    return yari * (0.10 * (1 - t) + t ** 1.25)


def _yari_genislik(y):
    return max([_kat_yari(k, y) for k in KATLAR if k[0] <= y <= k[1]] or [0])


def _sus_yerleri():
    """28 süs yeri; dolarken ağacın her yanına dağılsın diye karışık sırada."""
    satirlar = [(206, 2), (268, 3), (334, 3), (400, 4), (468, 5), (536, 5), (604, 6)]
    yerler = []
    for y, n in satirlar:
        yari = _yari_genislik(y) - 34
        for j in range(n):
            x = ORTA + (0 if n == 1 else -yari + 2 * yari * j / (n - 1))
            yerler.append((round(x, 1), round(y + (9 if j % 2 else -7), 1)))
    random.Random(2027).shuffle(yerler)
    return yerler


SUS_YERLERI = _sus_yerleri()


def _kat_yolu(kat):
    ust, alt, yari = kat
    n = 5 + (yari - 86) // 37
    d = 'M%d %d Q%.0f %.0f %.0f %d' % (ORTA, ust, ORTA - yari * .28, ust + (alt - ust) * .62, ORTA - yari, alt - 14)
    adim = 2 * yari / n
    for i in range(n):
        x = ORTA - yari + adim * i
        d += ' Q%.0f %.0f %.0f %d' % (x + adim / 2, alt + 26, x + adim, alt - 14 if i == n - 1 else alt - 4)
    return d + ' Q%.0f %.0f %d %d Z' % (ORTA + yari * .28, ust + (alt - ust) * .62, ORTA, ust)


def _igneler():
    """Her kat için dal iğneleri: (koyu yol, açık yol)."""
    r = random.Random(7)
    sonuc = []
    for kat in KATLAR:
        ust, alt, yari = kat
        yollar = ['', '']
        for i in range(int(70 + yari * .5)):
            y = ust + (alt - ust) * (0.12 + 0.86 * r.random() ** .7)
            x = (r.random() * 2 - 1) * _kat_yari(kat, y) * .94
            boy = 9 + r.random() * 11
            yollar[i % 2] += 'M%.0f %.0fl%.0f %.0f' % (ORTA + x, y, x / yari * boy * 1.1 + r.random() * 4 - 2, boy)
        sonuc.append(yollar)
    return sonuc


def _isik_zincirleri():
    """Katların üstünden sarkan ışık telleri: [(tel yolu, [(x, y), ...])]."""
    zincir = []
    for i, (ust, alt, yari) in enumerate(KATLAR):
        y0 = alt - 44
        w = _yari_genislik(y0) * .92
        x1, x2, sark = ORTA - w, ORTA + w, 30 + i * 3
        egim = 12 if i % 2 else -12
        n = 5 + i * 2
        noktalar = []
        for j in range(n):
            t = (j + .5) / n
            noktalar.append((round(x1 + (x2 - x1) * t, 1),
                             round((1 - t) ** 2 * (y0 - egim) + 2 * t * (1 - t) * (y0 + sark) + t * t * (y0 + egim), 1)))
        zincir.append(('M%.0f %.0f Q%d %.0f %.0f %.0f' % (x1, y0 - egim, ORTA, y0 + sark, x2, y0 + egim), noktalar))
    return zincir


CIZIM = {'katlar': [_kat_yolu(k) for k in KATLAR], 'igneler': _igneler(), 'zincirler': _isik_zincirleri(),
         'yerler': SUS_YERLERI}


# ------------------------------------------------------------------ zaman
def simdi():
    return datetime.utcnow()


def acildi_mi():
    return simdi() >= ACILIS


def kabul_acik():
    return simdi() < KAPANIS


def tema_acik():
    return TEMA_BASLANGIC <= simdi() < TEMA_BITIS


def _ms(t):
    return int((t - datetime(1970, 1, 1)).total_seconds() * 1000)


def modelleri_tanimla(db):
    class YilbasiAgac(db.Model):
        __tablename__ = 'yilbasi_agac'
        id = db.Column(db.Integer, primary_key=True)
        kod = db.Column(db.String(12), unique=True, nullable=False, index=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), unique=True, nullable=False)
        ad = db.Column(db.String(40), nullable=False)
        mesaj = db.Column(db.String(140), default='')
        tema = db.Column(db.String(12), default='klasik')
        tepe = db.Column(db.String(12), default='yildiz')
        acik = db.Column(db.Boolean, default=True)          # sahibi dilek kabulünü durdurabilir
        bildirildi = db.Column(db.Boolean, default=False)   # "mektupların açıldı" bildirimi gitti mi
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    class YilbasiDilek(db.Model):
        __tablename__ = 'yilbasi_dilek'
        id = db.Column(db.Integer, primary_key=True)
        agac_id = db.Column(db.Integer, db.ForeignKey('yilbasi_agac.id'), nullable=False, index=True)
        yazan_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=True, index=True)
        isim = db.Column(db.String(30), nullable=False)
        metin = db.Column(db.String(DILEK_UZUNLUK), nullable=False)
        sus = db.Column(db.String(16), nullable=False)
        okundu = db.Column(db.Boolean, default=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    class YilbasiEkipNotu(db.Model):
        """Ekip notu asılmış ağaçlar: sahibi notu silerse yeniden asılmasın."""
        __tablename__ = 'yilbasi_ekip_notu'
        agac_id = db.Column(db.Integer, primary_key=True, autoincrement=False)

    YilbasiAgac.EkipNotu = YilbasiEkipNotu
    return YilbasiAgac, YilbasiDilek


def _temiz(x, sinir):
    """Boşlukları sadeleştirir, görünmez/yön değiştiren karakterleri atar."""
    x = re.sub(r'[\u0000-\u0008\u000b-\u001f\u007f\u200b\u200e\u200f\u202a-\u202e\u2066-\u2069]', '', str(x or ''))
    return x.strip()[:sinir]


def varsayilan_ad(isim):
    """'onur' -> 'onur’un Yılbaşı Ağacı' (ünlü uyumuyla)."""
    isim = isim[:20]
    unluler = [h for h in isim.replace('I', 'ı').replace('İ', 'i').lower() if h in 'aıoueiöü']
    if not unluler or not isim[-1].isalpha():
        return isim + ' Yılbaşı Ağacı'
    ek = {'a': 'ın', 'ı': 'ın', 'o': 'un', 'u': 'un', 'e': 'in', 'i': 'in', 'ö': 'ün', 'ü': 'ün'}[unluler[-1]]
    return isim + '’' + ('n' if isim[-1].lower() in 'aıoueiöüİI' else '') + ek + ' Yılbaşı Ağacı'


LINK = re.compile(r'https?://|www\.|\b[\w-]+\.(?:com|net|org|xyz|link|site|online|shop|bet|ly|io|me)\b', re.I)


def rotalari_kur(app, db, csrf, limiter, Kullanici, Bildirim, BildirimAbonelik, YilbasiAgac, YilbasiDilek,
                 aktif_kullanici_getir, kanonik):

    # -------------------------------------------------------------- site geneli süsleme
    TEMASIZ = {'komplike_futbol', 'hangi_hikaye', 'web_hikaye'}

    def yilbasi_head():
        """Süsleme dosyaları; seo_head ve pwa_head içinden çağrılır, sayfada bir kez basılır."""
        if (getattr(g, 'yilbasi_basildi', False) or getattr(g, 'he_embed', False) or not tema_acik()
                or request.endpoint in TEMASIZ or request.path.startswith(('/komplike', '/god-mode'))):
            return ''
        g.yilbasi_basildi = True
        return Markup('<link rel="stylesheet" href="%s">\n<script src="%s" defer></script>') % (
            url_for('static', filename='css/yilbasi_tema.css'), url_for('static', filename='js/yilbasi_tema.js'))

    def agacim():
        k = aktif_kullanici_getir()
        return YilbasiAgac.query.filter_by(kullanici_id=k.id).first() if k else None

    def ekip_notu_as(agac):
        """Ağaca ekip notunu asar (commit etmez); ağacın id'si belli olmalı."""
        sus, metin = EKIP_NOTLARI[agac.id % len(EKIP_NOTLARI)]
        db.session.add(YilbasiAgac.EkipNotu(agac_id=agac.id))
        db.session.add(YilbasiDilek(agac_id=agac.id, isim=EKIP_ADI, metin=metin, sus=sus))

    def eksik_ekip_notlari():
        """Bu özellikten önce kurulmuş ağaçlar için; açılışta çalışır, ikinci kez asmaz."""
        asili = db.session.query(YilbasiAgac.EkipNotu.agac_id)
        for agac in YilbasiAgac.query.filter(YilbasiAgac.id.notin_(asili)).all():
            ekip_notu_as(agac)
        db.session.commit()

    def dilek_sayisi(agac):
        return YilbasiDilek.query.filter_by(agac_id=agac.id).count()

    def vitrin():
        """Ana sayfadaki yılbaşı şeridi için bilgiler; dönem dışında None."""
        if not tema_acik():
            return None
        agac = agacim()
        # Kendi ağacı varsa dallarında gerçekten asılmış süsler, yoksa örnek bir ağaç görünür
        susler = ([x for (x,) in db.session.query(YilbasiDilek.sus).filter_by(agac_id=agac.id)
                   .order_by(YilbasiDilek.id).limit(26)] if agac else [list(SUSLER)[i * 5 % 12] for i in range(24)])
        return {'agac': agac, 'sayi': dilek_sayisi(agac) if agac else 0, 'acilis': _ms(ACILIS), 'simdi': _ms(simdi()),
                'acildi': acildi_mi(), 'susler': susler, 'cizim': CIZIM, 'tepeler': TEPELER,
                'link': kanonik + '/yilbasi/' + agac.kod if agac else ''}

    app.jinja_env.globals.update(yilbasi_head=yilbasi_head, yilbasi_vitrin=vitrin)

    def ortak():
        return dict(cizim=CIZIM, temalar=TEMALAR, tepeler=TEPELER, susler=SUSLER, asamalar=ASAMALAR,
                    acilis=_ms(ACILIS), simdi=_ms(simdi()), acildi=acildi_mi(), kabul=kabul_acik())

    # -------------------------------------------------------------- sayfalar
    @app.route('/yilbasi')
    def yilbasi():
        return render_template('yilbasi.html', benim=agacim(), dilek_toplam=YilbasiDilek.query.filter(YilbasiDilek.isim != EKIP_ADI).count(),
                               agac_toplam=YilbasiAgac.query.count(), **ortak())

    @app.route('/yilbasi/kur')
    def yilbasi_kur():
        k = aktif_kullanici_getir()
        if not k:
            session['sonra'] = '/yilbasi/kur'      # giriş / kayıt bitince buraya dönülür
            return redirect('/giris' if request.args.get('giris') else '/kayit')
        session.pop('sonra', None)
        benim = agacim()
        if not benim and not kabul_acik():
            return redirect(url_for('yilbasi'))
        return render_template('yilbasi_kur.html', benim=benim, k=k, onerilen=varsayilan_ad(k.kullanici_adi), **ortak())

    @app.route('/yilbasi/<kod>')
    def yilbasi_agac(kod):
        agac = YilbasiAgac.query.filter_by(kod=kod).first() or abort(404)
        k = aktif_kullanici_getir()
        sahip = bool(k and k.id == agac.kullanici_id)
        surum = hashlib.md5(('v2|%s|%s|%s' % (agac.ad, agac.tema, agac.tepe)).encode()).hexdigest()[:8]
        yanit = app.make_response(render_template(
            'yilbasi_agac.html', agac=agac, sahip=sahip, k=k, veri=agac_verisi(agac, sahip), surum=surum,
            link=kanonik + '/yilbasi/' + agac.kod, benim=agac if sahip else agacim(), sayfa_boyu=SAYFA_BOYU,
            kalan=KISI_SINIR - session.get('yd', {}).get(agac.kod, 0), **ortak()))
        yanit.headers['X-Robots-Tag'] = 'noindex, follow'     # kişisel sayfa: aramada çıkmasın
        yanit.headers['Cache-Control'] = 'private, no-store'
        return yanit

    def agac_verisi(agac, sahip):
        """Ziyaretçi yalnızca süsleri görür. Sahibi isimleri de görür; metni ise ancak açılıştan sonra."""
        acildi = acildi_mi()
        satirlar = YilbasiDilek.query.filter_by(agac_id=agac.id).order_by(YilbasiDilek.id).all()
        dilekler = []
        for d in satirlar:
            o = {'sus': d.sus}
            if sahip:
                o.update(id=d.id, isim=d.isim, kendim=d.yazan_id == agac.kullanici_id)
                if acildi:
                    o.update(metin=d.metin, okundu=bool(d.okundu),
                             tarih=(d.tarih + timedelta(hours=3)).strftime('%d.%m.%Y'))
            dilekler.append(o)
        return {'dilekler': dilekler, 'acildi': acildi, 'simdi': _ms(simdi()), 'acik': bool(agac.acik)}

    # -------------------------------------------------------------- API
    @app.route('/api/yilbasi/agac/<kod>')
    @limiter.limit('60 per minute')
    def yilbasi_veri(kod):
        agac = YilbasiAgac.query.filter_by(kod=kod).first() or abort(404)
        k = aktif_kullanici_getir()
        yanit = jsonify(agac_verisi(agac, bool(k and k.id == agac.kullanici_id)))
        yanit.headers['Cache-Control'] = 'private, no-store'
        return yanit

    @app.route('/api/yilbasi/kaydet', methods=['POST'])
    @limiter.limit('40 per hour')
    def yilbasi_kaydet():
        k = aktif_kullanici_getir()
        if not k:
            return jsonify(hata='Önce giriş yapmalısın.'), 401
        v = request.get_json(silent=True) or {}
        ad = ' '.join(_temiz(v.get('ad'), 40).split())
        mesaj = ' '.join(_temiz(v.get('mesaj'), 140).split())
        if len(ad) < 2:
            return jsonify(hata='Ağacına en az 2 harfli bir ad ver.'), 400
        if LINK.search(ad) or LINK.search(mesaj):
            return jsonify(hata='Ağaç adına ve mesaja link yazılamaz.'), 400
        agac = agacim()
        if not agac:
            if not kabul_acik():
                return jsonify(hata='Bu yılın ağaçları kapandı. Seneye görüşürüz!'), 403
            agac = YilbasiAgac(kullanici_id=k.id, kod=yeni_kod())
            db.session.add(agac)
        agac.ad, agac.mesaj = ad, mesaj
        agac.tema = v.get('tema') if v.get('tema') in TEMALAR else 'klasik'
        agac.tepe = v.get('tepe') if v.get('tepe') in TEPELER else 'yildiz'
        try:
            if agac.id is None:
                db.session.flush()
                ekip_notu_as(agac)
            db.session.commit()
        except Exception:            # çift tıklama: ağaç az önce açılmış
            db.session.rollback()
            agac = YilbasiAgac.query.filter_by(kullanici_id=k.id).first()
            if not agac:
                raise
        return jsonify(adres='/yilbasi/' + agac.kod)

    def yeni_kod():
        harfler = 'abcdefghjkmnpqrstuvwxyz23456789'     # l/1/o/0 karışmasın
        while True:
            kod = ''.join(secrets.choice(harfler) for _ in range(8))
            if not YilbasiAgac.query.filter_by(kod=kod).first():
                return kod

    @app.route('/api/yilbasi/dilek/<kod>', methods=['POST'])
    @limiter.limit('30 per hour')
    def yilbasi_dilek(kod):
        agac = YilbasiAgac.query.filter_by(kod=kod).first() or abort(404)
        v = request.get_json(silent=True) or {}
        if v.get('site'):                               # bot tuzağı: insanlar bu alanı görmez
            return jsonify(tamam=True, kalan=0)
        if not kabul_acik():
            return jsonify(hata='Bu yılın ağaçları kapandı. Seneye görüşürüz!'), 403
        k = aktif_kullanici_getir()
        sahip = bool(k and k.id == agac.kullanici_id)
        if not agac.acik and not sahip:
            return jsonify(hata='Bu ağaç şu an yeni dilek almıyor.'), 403
        isim = 'Ben' if sahip else ' '.join(_temiz(v.get('isim'), 30).split())
        metin = re.sub(r'\n{3,}', '\n\n', _temiz(v.get('metin'), DILEK_UZUNLUK + 1))
        if len(isim) < 2:
            return jsonify(hata='Adını yaz ki dileğin kimden geldiği belli olsun.'), 400
        if not sahip and re.search(r'hang[iıİ]\W*easy', isim, re.I):      # ekip notu taklit edilemesin
            return jsonify(hata='Bu adı yalnızca HangiEasy ekibi kullanabilir. Kendi adını yaz.'), 400
        if len(metin) < 3:
            return jsonify(hata='Dileğin çok kısa.'), 400
        if len(metin) > DILEK_UZUNLUK:
            return jsonify(hata='Dilek en fazla %d karakter olabilir.' % DILEK_UZUNLUK), 400
        if LINK.search(isim) or LINK.search(metin):
            return jsonify(hata='Dileklere link yazılamaz.'), 400
        sus = v.get('sus') if v.get('sus') in SUSLER else 'top_kirmizi'
        sayac = dict(session.get('yd', {}))
        benden = sayac.get(kod, 0)
        if k:
            benden = max(benden, YilbasiDilek.query.filter_by(agac_id=agac.id, yazan_id=k.id).count())
        if benden >= KISI_SINIR:
            return jsonify(hata='Bu ağaca en fazla %d dilek asabilirsin.' % KISI_SINIR), 429
        toplam = dilek_sayisi(agac)
        if toplam >= AGAC_SINIR:
            return jsonify(hata='Bu ağaç tamamen doldu!'), 403
        if YilbasiDilek.query.filter_by(agac_id=agac.id, metin=metin).first():
            return jsonify(hata='Bu dilek ağaçta zaten asılı.'), 409
        db.session.add(YilbasiDilek(agac_id=agac.id, yazan_id=k.id if k else None, isim=isim, metin=metin, sus=sus))
        if not sahip:
            _dilek_bildirimi(agac)
        db.session.commit()
        sayac[kod] = benden + 1
        session['yd'] = dict(list(sayac.items())[-40:])  # çerez büyümesin
        return jsonify(tamam=True, kalan=KISI_SINIR - benden - 1, veri=agac_verisi(agac, sahip))

    def _dilek_bildirimi(agac):
        """Okunmamış dilek bildirimi varsa yenisi eklenmez; 50 dilek 50 bildirim olmasın."""
        on_ek = '🎄 Yılbaşı ağacına yeni dilek asıldı'
        var = (Bildirim.query.filter_by(kullanici_id=agac.kullanici_id, okundu=False)
               .filter(Bildirim.mesaj.like(on_ek + '%')).first())
        if not var:
            db.session.add(Bildirim(kullanici_id=agac.kullanici_id, mesaj=on_ek + '! 1 Ocak 00.00’da açılacak.'
                                    if not acildi_mi() else on_ek + '!'))

    def _sahip_agaci():
        return agacim() or abort(403)

    @app.route('/api/yilbasi/dilek-sil/<int:dilek_id>', methods=['POST'])
    @limiter.limit('200 per hour')
    def yilbasi_dilek_sil(dilek_id):
        agac = _sahip_agaci()
        d = YilbasiDilek.query.filter_by(id=dilek_id, agac_id=agac.id).first() or abort(404)
        db.session.delete(d)
        db.session.commit()
        return jsonify(veri=agac_verisi(agac, True))

    @app.route('/api/yilbasi/okundu/<int:dilek_id>', methods=['POST'])
    @limiter.limit('1000 per hour')
    def yilbasi_okundu(dilek_id):
        agac = _sahip_agaci()
        if not acildi_mi():
            abort(403)
        YilbasiDilek.query.filter_by(id=dilek_id, agac_id=agac.id).update({'okundu': True})
        db.session.commit()
        return jsonify(tamam=True)

    @app.route('/api/yilbasi/kabul', methods=['POST'])
    @limiter.limit('60 per hour')
    def yilbasi_kabul():
        agac = _sahip_agaci()
        agac.acik = bool((request.get_json(silent=True) or {}).get('acik'))
        db.session.commit()
        return jsonify(acik=agac.acik)

    @app.route('/api/yilbasi/agac-sil', methods=['POST'])
    @limiter.limit('10 per hour')
    def yilbasi_agac_sil():
        _agaci_sil(_sahip_agaci())
        db.session.commit()
        return jsonify(tamam=True)

    def _agaci_sil(agac):
        YilbasiDilek.query.filter_by(agac_id=agac.id).delete()
        YilbasiAgac.EkipNotu.query.filter_by(agac_id=agac.id).delete()
        db.session.delete(agac)

    def kullanici_verisini_sil(kullanici_id):
        """Hesap silinirken: ağacı ve başkalarının ağaçlarına astığı dilekler de gider (commit etmez)."""
        YilbasiDilek.query.filter_by(yazan_id=kullanici_id).delete()
        agac = YilbasiAgac.query.filter_by(kullanici_id=kullanici_id).first()
        if agac:
            _agaci_sil(agac)
        db.session.flush()

    # -------------------------------------------------------------- paylaşım görselleri
    import og_gorsel

    @app.route('/og/yilbasi/<kod>.png')
    @limiter.limit('120 per minute')
    def og_yilbasi(kod):
        hikaye = kod.endswith('-hikaye')
        agac = YilbasiAgac.query.filter_by(kod=kod[:-7] if hikaye else kod).first() or abort(404)
        anahtar = ('yb', hikaye, agac.kod, agac.ad, agac.tema, agac.tepe)
        return og_gorsel._gonder(anahtar, lambda: gorsel_ciz(agac.ad, agac.tema, agac.tepe, hikaye))

    @app.route('/og/yilbasi.png')
    @limiter.limit('120 per minute')
    def og_yilbasi_genel():
        return og_gorsel._gonder(('yb-genel',), lambda: gorsel_ciz('Yılbaşı Ağacı', 'klasik', 'yildiz', False))

    # -------------------------------------------------------------- gece yarısı bildirimi
    def acilis_bildirimleri():
        """Dileği olan her ağacın sahibine site içi bildirim, izin verdiyse tarayıcı bildirimi."""
        import json
        import os
        gizli, eposta = os.environ.get('VAPID_PRIVATE_KEY', ''), os.environ.get('VAPID_EMAIL', '')
        try:
            from pywebpush import webpush
        except ImportError:
            webpush = None
        for (agac_id,) in db.session.query(YilbasiAgac.id).filter(YilbasiAgac.bildirildi.isnot(True)).all():
            # Önce işaretle, sonra gönder: yeniden başlatmada aynı kişiye ikinci kez gitmesin
            if not YilbasiAgac.query.filter_by(id=agac_id, bildirildi=False).update({'bildirildi': True}):
                continue
            agac = db.session.get(YilbasiAgac, agac_id)
            n = dilek_sayisi(agac)
            if n:
                db.session.add(Bildirim(kullanici_id=agac.kullanici_id,
                                        mesaj='🎆 Mutlu yıllar! Ağacındaki %d dilek açıldı. Hepsini PDF mektup olarak da saklayabilirsin.' % n))
            db.session.commit()
            if not (n and webpush and gizli and eposta):
                continue
            yuk = json.dumps({'baslik': '🎆 Mutlu yıllar!', 'govde': 'Ağacındaki %d dilek açıldı. Oku!' % n,
                              'url': '/yilbasi/' + agac.kod}, ensure_ascii=False)
            for a in BildirimAbonelik.query.filter_by(kullanici_id=agac.kullanici_id).all():
                try:
                    webpush(subscription_info={'endpoint': a.endpoint, 'keys': {'p256dh': a.p256dh, 'auth': a.auth}},
                            data=yuk, vapid_private_key=gizli, vapid_claims={'sub': eposta}, ttl=12 * 3600, timeout=10)
                except Exception as e:
                    print(f"⚠️ Yılbaşı bildirimi gönderilemedi: {e!r}")

    def _bekle():
        while simdi() < ACILIS:
            time.sleep(min(600, max(1, (ACILIS - simdi()).total_seconds())))
        if simdi() < ACILIS + timedelta(days=2):
            with app.app_context():
                try:
                    acilis_bildirimleri()
                except Exception as e:
                    db.session.rollback()
                    print(f"⚠️ Yılbaşı bildirimleri: {e!r}")

    with app.app_context():
        try:
            eksik_ekip_notlari()
        except Exception as e:
            db.session.rollback()
            print(f"⚠️ Yılbaşı ekip notları: {e!r}")

    threading.Thread(target=_bekle, daemon=True).start()
    return {'kullanici_verisini_sil': kullanici_verisini_sil, 'acilis_bildirimleri': acilis_bildirimleri}


# ------------------------------------------------------------------ Pillow çizimi
def _agac_ciz(tema, tepe):
    """Şeffaf zeminde 1200x1560 ağaç (sayfadaki SVG ile aynı geometri, 2 kat)."""
    from PIL import Image, ImageDraw, ImageFilter
    koyu, orta, acik = TEMALAR.get(tema, TEMALAR['klasik'])[1]
    im = Image.new('RGBA', (1200, 1560), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((548, 1330, 652, 1500), 14, fill=(92, 58, 40))
    r = random.Random(3)
    for kat in reversed(KATLAR):
        ust, alt, yari = kat
        ys = [ust + (alt - 14 - ust) * i / 24 for i in range(25)]
        sol = [(ORTA - _kat_yari(kat, y), y) for y in ys]
        n = 5 + (yari - 86) // 37
        etek = []
        for i in range(n * 8 + 1):
            t = i / 8 % 1
            etek.append((ORTA - yari + 2 * yari * i / (n * 8), alt - 10 + 4 * t * (1 - t) * 15))
        sag = [(2 * ORTA - x, y) for x, y in reversed(sol)]
        nokta = [(x * 2, y * 2) for x, y in sol + etek + sag]
        d.polygon([(x, y + 10) for x, y in nokta], fill=tuple(int(c * .55) for c in koyu))
        d.polygon(nokta, fill=koyu)
        for i in range(int(260 + yari * 2)):
            y = ust + (alt - ust) * (.06 + .9 * r.random() ** .7)
            x = (r.random() * 2 - 1) * _kat_yari(kat, y) * .95
            boy = 9 + r.random() * 11
            d.line((2 * (ORTA + x), 2 * y, 2 * (ORTA + x + x / yari * boy), 2 * (y + boy)),
                   fill=acik if i % 5 == 0 else orta, width=4)
    parlak = Image.new('RGBA', im.size, (0, 0, 0, 0))
    p = ImageDraw.Draw(parlak)
    renkler = [(255, 209, 102), (255, 107, 107), (61, 224, 255), (255, 122, 190), (150, 240, 170)]
    noktalar = [n for _, z in CIZIM['zincirler'] for n in z]
    for i, (x, y) in enumerate(noktalar):
        p.ellipse((2 * x - 20, 2 * y - 20, 2 * x + 20, 2 * y + 20), fill=renkler[i % 5] + (170,))
    im = Image.alpha_composite(im, parlak.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(noktalar):
        d.ellipse((2 * x - 7, 2 * y - 7, 2 * x + 7, 2 * y + 7), fill=renkler[i % 5])
    toplar = [(229, 57, 78), (255, 200, 70), (70, 150, 255), (255, 110, 180)]
    for i, (x, y) in enumerate(SUS_YERLERI[:18]):
        X, Y = 2 * x, 2 * y
        renk = toplar[i % 4]
        d.rectangle((X - 7, Y - 44, X + 7, Y - 30), fill=(230, 190, 90))
        d.ellipse((X - 36, Y - 34, X + 36, Y + 38), fill=tuple(int(c * .72) for c in renk))
        d.ellipse((X - 34, Y - 34, X + 28, Y + 30), fill=renk)
        d.ellipse((X - 20, Y - 22, X - 4, Y - 8), fill=tuple(min(255, c + 90) for c in renk))
    _tepe_ciz(im, tepe)
    return im


def _tepe_ciz(im, tepe):
    import math
    from PIL import Image, ImageDraw, ImageFilter
    cx, cy = 600, 176
    hale = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(hale).ellipse((cx - 130, cy - 130, cx + 130, cy + 130), fill=(255, 214, 110, 130))
    im.alpha_composite(hale.filter(ImageFilter.GaussianBlur(45)))
    d = ImageDraw.Draw(im)
    if tepe == 'kalp':
        pts = []
        for i in range(60):
            t = 2 * math.pi * i / 60
            pts.append((cx + 5 * 16 * math.sin(t) ** 3,
                        cy - 5 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))
        d.polygon(pts, fill=(255, 77, 125))
    elif tepe == 'kar':
        for i in range(6):
            a = math.pi / 3 * i
            x, y = cx + 88 * math.sin(a), cy - 88 * math.cos(a)
            d.line((cx, cy, x, y), fill=(225, 245, 255), width=13)
            ox, oy = cx + 54 * math.sin(a), cy - 54 * math.cos(a)
            for s in (-.7, .7):
                d.line((ox, oy, ox + 34 * math.sin(a + s), oy - 34 * math.cos(a + s)), fill=(225, 245, 255), width=10)
    elif tepe == 'top':
        d.ellipse((cx - 78, cy - 78, cx + 78, cy + 78), fill=(250, 250, 255))
        bes = lambda x, y, r, k: [(x + r * math.sin(k + 2 * math.pi * i / 5), y - r * math.cos(k + 2 * math.pi * i / 5))
                                  for i in range(5)]
        d.polygon(bes(cx, cy, 30, 0), fill=(35, 25, 60))
        for i in range(5):
            a = 2 * math.pi * i / 5
            x, y = cx + 64 * math.sin(a), cy - 64 * math.cos(a)
            d.line((cx + 28 * math.sin(a), cy - 28 * math.cos(a), x, y), fill=(35, 25, 60), width=5)
            d.polygon(bes(x, y, 15, math.pi + a), fill=(35, 25, 60))
    else:
        pts = [(cx + (96 if i % 2 == 0 else 42) * math.sin(math.pi * i / 5),
                cy - (96 if i % 2 == 0 else 42) * math.cos(math.pi * i / 5)) for i in range(10)]
        d.polygon(pts, fill=(255, 207, 74))
        for i in range(5):
            d.polygon([(cx, cy), pts[2 * i], pts[(2 * i + 1) % 10]], fill=(255, 232, 150))


def gorsel_ciz(ad, tema, tepe, hikaye):
    from PIL import Image, ImageDraw, ImageFilter
    from og_gorsel import ALTIN, BEYAZ, PEMBE, SOLUK, TURUNCU, _font, _satirlara_bol
    G, Y = (1080, 1920) if hikaye else (1200, 630)
    im = Image.new('RGB', (G, Y), (22, 13, 48))
    isik = Image.new('RGB', (G, Y), (22, 13, 48))
    d = ImageDraw.Draw(isik)
    if hikaye:
        d.ellipse((-300, -250, 800, 700), fill=(120, 18, 92))
        d.ellipse((400, 700, 1500, 1800), fill=(34, 76, 150))
    else:
        d.ellipse((-300, -300, 600, 450), fill=(120, 18, 92))
        d.ellipse((650, 0, 1400, 750), fill=(34, 76, 150))
    im = Image.blend(im, isik.filter(ImageFilter.GaussianBlur(170)), .8)
    d = ImageDraw.Draw(im)
    r = random.Random(11)
    for _ in range(170 if hikaye else 90):
        x, y, b = r.random() * G, r.random() * Y, r.choice((2, 2, 3, 4, 6))
        c = r.randint(120, 235)
        d.ellipse((x, y, x + b, y + b), fill=(c, c, min(255, c + 20)))
    agac = _agac_ciz(tema, tepe)

    def marka(x, y, boy, orta=False):
        f = _font(True, boy)
        w = d.textlength('HangiEasy', font=f)
        x = x - w / 2 if orta else x
        d.text((x, y), 'Hangi', font=f, fill=TURUNCU)
        d.text((x + d.textlength('Hangi', font=f), y), 'Easy', font=f, fill=PEMBE)

    if hikaye:
        d.ellipse((-260, 1420, 1340, 2200), fill=(226, 236, 250))
        a = agac.resize((830, 1079), Image.LANCZOS)
        im.paste(a, (125, 440), a)
        marka(540, 150, 46, True)
        y = 230
        for s in _satirlara_bol(d, ad, _font(True, 76), 940):
            d.text((540, y), s, font=_font(True, 76), fill=BEYAZ, anchor='ma')
            y += 90
        d.text((540, y + 12), 'Ağacıma bir dilek as', font=_font(True, 44), fill=ALTIN, anchor='ma')
        # Adres yazılmaz: bağlantıyı kişi hikâyesine link çıkartmasıyla kendisi ekler, altta ona yer kalır
        d.text((540, 1560), 'Dilekler 1 Ocak 00.00’a kadar mühürlü', font=_font(True, 40), fill=(66, 44, 110), anchor='ma')
    else:
        d.ellipse((520, 530, 1500, 900), fill=(226, 236, 250))
        a = agac.resize((470, 611), Image.LANCZOS)
        im.paste(a, (690, -8), a)
        marka(70, 58, 40)
        d.text((70, 160), 'YILBAŞI 2027', font=_font(True, 28), fill=ALTIN)
        y = 205
        for s in _satirlara_bol(d, ad, _font(True, 62), 610):
            d.text((70, y), s, font=_font(True, 62), fill=BEYAZ)
            y += 76
        d.text((70, y + 16), 'Bir süs seç, dileğini as.', font=_font(False, 31), fill=SOLUK)
        d.text((70, y + 58), 'Mektuplar 1 Ocak 00.00’da açılır.', font=_font(False, 31), fill=SOLUK)
        d.rounded_rectangle((70, 520, 70 + d.textlength('Dilek as', font=_font(True, 30)) + 56, 580), 30, fill=TURUNCU)
        d.text((98, 550), 'Dilek as', font=_font(True, 30), fill=(27, 13, 0), anchor='lm')
    tampon = io.BytesIO()
    im.save(tampon, 'PNG', optimize=not hikaye)
    return tampon.getvalue()
