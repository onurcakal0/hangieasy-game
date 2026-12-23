"""Büyüme araçları: gerçek ziyaretçi ölçümü, tek tıkla oyna vitrini, misafir skorunu sahiplenme, test sıralaması, video adresleri.

    POST /api/olc                   tarayıcıdan gelen isimsiz sayaç (static/js/olcum.js)
    GET  /oyun/<id>/siralama        testin üye sıralaması
    GET  /v1 ... /v30, /e1 ... /e10 kısa videolarda yazan adres; ilgili teste götürür
    POST /api/reklam-odulu          ödüllü reklamı tamamlayan üyeye HE-Coin

Ölçümde kişi, IP ya da çerez kaydı tutulmaz; yalnızca "bugün, bu kaynaktan, bu olay kaç kez oldu" sayılır.
"""
import json
import os
import re
from datetime import datetime, timedelta

from flask import abort, g, jsonify, redirect, render_template, request, session, url_for
from sqlalchemy.exc import IntegrityError

BOT = re.compile(r'bot|crawl|spider|slurp|preview|headless|lighthouse|pagespeed|facebookexternalhit|whatsapp/|mediapartners|adsbot|'
                 r'google-inspection|googleother|python|curl|wget|go-http|java/|okhttp|axios|node-fetch|scrapy|httpclient|'
                 r'monitor|uptime|pingdom|scan|censys|zgrab|headers|feed|archive|gptbot|claude|bytespider|ahrefs|semrush', re.I)
OLAYLAR = {'insan', 'test', 'oyna', 'bitir', 'paylas', 'google'}
KAYNAKLAR = {'dogrudan', 'google', 'arama', 'tiktok', 'instagram', 'youtube', 'x', 'whatsapp', 'telegram', 'reddit', 'discord',
             'facebook', 'video', 'meydan', 'diger'}

# Ana sayfanın en üstündeki üç test: (başlık, kısa çağrı)
VITRIN = [
    ('Türk Futbol Tarihi: 10/10 Zor', 'Kendine güvenen futbolcu buraya'),
    ('Filmlerin Efsane Arabaları', 'Arabayı gör, filmini bil'),
    ('Bu Oyun Konsolunun Adı Ne?', 'Kaçını elinde tuttun?'),
]

# Kısa video sırası: /v1 ilk satırdır. Yayımlanan videoda adres yazdığı için sıra değiştirilmez, yenisi sona eklenir.
VIDEOLAR = [
    ('Türk Futbol Tarihi: 10/10 Zor', 'Türk futbolunu gerçekten biliyor musun?'),
    ('Filmlerin Efsane Arabaları', 'Bu araba hangi filmden?'),
    ('Bu Oyun Konsolunun Adı Ne?', 'Bu konsolun adını bilen var mı?'),
    ('Kamuflaj Ustaları: Fotoğrafta Kim Saklanıyor?', 'Fotoğrafta saklanan hayvanı bul'),
    ('Bu Ünlü Yapı Hangi Ülkede?', 'Bu yapı hangi ülkede?'),
    ('Efsane Arabaları Tanı', 'Bu arabaları tanıyor musun?'),
    ('Yakından Çekim: Bu Ne?', 'Bu kadar yakından tanıyabilir misin?'),
    ('Türkiye Yollarının Arabaları', 'Türkiye bu arabalarla büyüdü'),
    ('Bu Köpeğin Irkı Ne?', 'Bu köpeğin ırkını bil'),
    ('Emojilerle Film Bil', 'Emojiden filmi bul'),
    ('Bu Yer Türkiye\'nin Hangi İlinde?', 'Türkiye\'yi ne kadar tanıyorsun?'),
    ('Mikroskop Altında: Bu Ne?', 'Mikroskopta bu ne?'),
    ('Oyunların Geçtiği Gerçek Yerler', 'Bu yer hangi oyunda var?'),
    ('Bu Olimpiyat Stadyumu Hangi Şehirde?', 'Bu stadyum hangi şehirde?'),
    ('Sokak Lezzetlerini Tanı', 'Bu sokak lezzetinin adı ne?'),
    ('Emojilerle Atasözü Bil', 'Emojiden atasözünü bul'),
    ('Bu Eski Eşya Ne İşe Yarıyordu?', 'Bu eski eşya ne işe yarıyordu?'),
    ('Bu Yarış Pisti Hangi Ülkede?', 'Bu yarış pisti hangi ülkede?'),
    ('İlginç Hayvanlar: Bu Hayvanın Adı Ne?', 'Bu hayvanın adı ne?'),
    ('Dizilerin Unutulmaz Arabaları', 'Bu araba hangi diziden?'),
    ('Kuş Bakışı Bulmaca: Yukarıdan Bakınca Ne Görüyorsun?', 'Yukarıdan bakınca bu ne?'),
    ('Bu Hangi El Konsolu ya da Oyun Kolu?', 'Bununla oynadıysan çocukluğun güzeldi'),
    ('Dünya Mutfakları Testi: Hangi Yemek Nereden?', 'Bu yemek hangi ülkeden?'),
    ('Bu Alet Ne İşe Yarar?', 'Bu alet ne işe yarar?'),
    ('Emojilerle Animasyon Filmi Bil', 'Emojiden animasyon filmini bul'),
    ('Tarihin Ünlü Yüzleri: Bu Kim?', 'Bu ünlü yüz kim?'),
    ('Egzotik Meyveleri Tanı', 'Bu meyvenin adı ne?'),
    ('Mantık Bulmacaları Testi', 'Zekâna güveniyor musun?'),
    ('Bu Araba Parçasının Adı Ne?', 'Arabadan anlıyorum diyen gelsin'),
    ('Bu Şehir Hangisi? Silüetinden Tanı', 'Bu şehir hangisi?'),
]

VITRIN_EN = [
    ('Legendary Movie Cars', 'See the car, name the movie'),
    ('Name That Game Console', 'How many did you own?'),
    ('What Breed Is This Dog?', 'Only true dog people get 12/12'),
]
# İngilizce kısa videolar: /e1 ilk satırdır
VIDEOLAR_EN = [
    ('Legendary Movie Cars', 'Which movie made this car famous?'),
    ('Name That Game Console', 'Can you name this console?'),
    ('What Breed Is This Dog?', 'Name the breed'),
    ('Masters of Camouflage: Who Is Hiding?', 'Find the animal hiding here'),
    ('Which Country Is This Landmark In?', 'Which country is this in?'),
    ('Name That Classic Car', 'Can you name this classic?'),
    ('Extreme Close-Up: What Is It?', 'What is this, up close?'),
    ('Guess the Movie from Emojis', 'Guess the movie'),
    ('Who Painted This Famous Painting?', 'Who painted this?'),
    ('Name This Unusual Animal', 'What is this animal called?'),
]
REKLAM_GUNLUK = 5         # üye başına günde en çok bu kadar reklam ödülü


def bot_mu():
    ua = request.headers.get('User-Agent', '')
    return len(ua) < 20 or bool(BOT.search(ua))


def bugun():
    return (datetime.utcnow() + timedelta(hours=3)).date().isoformat()      # Türkiye günü


def modelleri_tanimla(db):
    class OlcumSayac(db.Model):
        """Günlük toplamlar. oyun_id 0: belirli bir teste ait değil."""
        __tablename__ = 'olcum_sayac'
        gun = db.Column(db.String(10), primary_key=True)
        olay = db.Column(db.String(10), primary_key=True)
        kaynak = db.Column(db.String(12), primary_key=True)
        oyun_id = db.Column(db.Integer, primary_key=True, autoincrement=False)
        adet = db.Column(db.Integer, nullable=False, default=0)

    class ReklamOdul(db.Model):
        __tablename__ = 'reklam_odul'
        kullanici_id = db.Column(db.Integer, primary_key=True, autoincrement=False)
        gun = db.Column(db.String(10), primary_key=True)
        adet = db.Column(db.Integer, nullable=False, default=0)
    OlcumSayac.ReklamOdul = ReklamOdul
    return OlcumSayac


def rotalari_kur(app, db, csrf, limiter, admin_adi, ust_sinir, OlcumSayac, Oyun, OyunSonuc, Kullanici, aktif_kullanici_getir):

    def say(olay, kaynak='dogrudan', oyun_id=0):
        anahtar = dict(gun=bugun(), olay=olay, kaynak=kaynak, oyun_id=oyun_id)
        for _ in range(2):
            n = OlcumSayac.query.filter_by(**anahtar).update({'adet': OlcumSayac.adet + 1}, synchronize_session=False)
            if not n:
                db.session.add(OlcumSayac(adet=1, **anahtar))
            try:
                db.session.commit()
                return
            except IntegrityError:          # aynı satırı aynı anda başka istek açtı: ikinci turda artırılır
                db.session.rollback()

    @app.route('/api/olc', methods=['POST'])
    @csrf.exempt          # isimsiz sayaç; hesap ya da puan değiştirmez
    @limiter.limit('60 per minute')
    def olc():
        if bot_mu() or request.headers.get('Sec-Fetch-Site', 'same-origin') != 'same-origin' or (request.content_length or 0) > 300:
            return '', 204
        try:
            v = json.loads(request.get_data(as_text=True) or '{}')
            olay, kaynak, oyun_id = v.get('o'), v.get('k'), int(v.get('t') or 0)
        except (ValueError, TypeError, AttributeError):
            return '', 204
        if olay not in OLAYLAR or (oyun_id and not db.session.get(Oyun, oyun_id)):
            return '', 204
        say(olay, kaynak if kaynak in KAYNAKLAR else 'diger', oyun_id)
        return '', 204

    @app.after_request
    def olcum_ekle(yanit):
        """Ölçüm betiğini bütün herkese açık HTML sayfalara koyar (şablonların ortak bir iskeleti yok)."""
        if (yanit.status_code == 200 and yanit.mimetype == 'text/html' and not yanit.direct_passthrough and not yanit.is_streamed
                and not getattr(g, 'he_embed', False) and not request.path.startswith(('/god-mode', '/komplike', '/admin'))):
            html = yanit.get_data(as_text=True)
            yer = html.rfind('</body>')
            if yer > 0:
                yanit.set_data(html[:yer] + '<script src="%s" defer></script>' % url_for('static', filename='js/olcum.js') + html[yer:])
        return yanit

    # ---------------------------------------------------------------- misafir skoru
    @app.before_request
    def misafir_skorunu_sahiplen():
        """Giriş yapmadan bitirilen testler, aynı tarayıcıda giriş yapılınca hesaba yazılır."""
        if request.endpoint in ('giris', 'kayit', 'google_giris') and request.args.get('oyun', '').isdigit():
            oyun = db.session.get(Oyun, int(request.args['oyun'][:9]))
            if oyun:
                session['sonra'], session['giris_dil'] = '/oyun/%d/siralama' % oyun.id, oyun.dil or 'tr'
        if request.endpoint == 'static' or not session.get('misafir_sonuc'):
            return
        k = aktif_kullanici_getir()
        if not k:
            return
        idler = [i for i in session.pop('misafir_sonuc') if isinstance(i, int)]
        (OyunSonuc.query.filter(OyunSonuc.id.in_(idler), OyunSonuc.kullanici_id.is_(None),
                                OyunSonuc.tarih >= datetime.utcnow() - timedelta(days=1))
         .update({'kullanici_id': k.id}, synchronize_session=False))
        db.session.commit()

    # ---------------------------------------------------------------- test sıralaması
    @app.route('/oyun/<int:oyun_id>/siralama')
    def oyun_siralama(oyun_id):
        oyun = db.session.get(Oyun, oyun_id) or abort(404)
        g.he_dil = oyun.dil or 'tr'
        oran = db.case((OyunSonuc.toplam > 0, OyunSonuc.dogru * 1.0 / OyunSonuc.toplam), else_=0)
        satirlar = (db.session.query(OyunSonuc, Kullanici.kullanici_adi)
                    .join(Kullanici, Kullanici.id == OyunSonuc.kullanici_id)
                    .filter(OyunSonuc.oyun_id == oyun_id, OyunSonuc.birim.in_(('puan', 'seri')))
                    .order_by(oran.desc(), OyunSonuc.skor.desc(), OyunSonuc.id).limit(1000).all())
        ben, gorulen, liste = aktif_kullanici_getir(), set(), []
        for s, ad in satirlar:                   # her üyenin yalnızca en iyi sonucu
            if s.kullanici_id in gorulen:
                continue
            gorulen.add(s.kullanici_id)
            liste.append({'sira': len(liste) + 1, 'ad': ad, 'skor': s.skor, 'dogru': s.dogru, 'toplam': s.toplam,
                          'ben': bool(ben and ben.id == s.kullanici_id)})
        benim = next((x for x in liste if x['ben']), None)
        return render_template('ozellik/test_siralama.html', oyun=oyun, liste=liste[:50], benim=benim, n=len(liste))

    # ---------------------------------------------------------------- ödüllü reklam
    def odullu_reklam():
        """.env ODULLU_REKLAM: acik (herkese), test (yalnızca yöneticiye, deneme reklamı); başka her değer kapalıdır.
        Google'ın H5 Games Ads onayı gelmeden 'acik' yapılmaz. HE-Coin parayla satılmaya başlarsa coin ödülü kaldırılmalı."""
        mod = os.environ.get('ODULLU_REKLAM', '').strip()
        if getattr(g, 'he_embed', False) or (mod == 'test' and session.get('kullanici_adi') != admin_adi):
            return ''
        return mod if mod in ('acik', 'test') else ''
    app.jinja_env.globals['odullu_reklam'] = odullu_reklam

    @app.route('/api/reklam-odulu', methods=['POST'])
    @limiter.limit('20 per hour')
    def reklam_odulu():
        k, R = aktif_kullanici_getir(), OlcumSayac.ReklamOdul
        if not k or not odullu_reklam():
            return jsonify(kazanc=0), 403
        try:
            miktar = max(1, min(int((request.get_json(silent=True) or {}).get('miktar', 10)), ust_sinir))
        except (TypeError, ValueError, AttributeError):
            miktar = 10
        kid, gun = k.id, bugun()
        if not db.session.get(R, (kid, gun)):
            db.session.add(R(kullanici_id=kid, gun=gun, adet=0))
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
        n = (R.query.filter(R.kullanici_id == kid, R.gun == gun, R.adet < REKLAM_GUNLUK)
             .update({'adet': R.adet + 1}, synchronize_session=False))
        if n:
            Kullanici.query.filter_by(id=kid).update({'he_coin': db.func.coalesce(Kullanici.he_coin, 0) + miktar}, synchronize_session=False)
        db.session.commit()
        return jsonify(kazanc=miktar if n else 0)

    # ---------------------------------------------------------------- vitrin ve video adresleri
    def basliktan(basliklar):
        return {o.baslik: o for o in Oyun.query.filter(Oyun.baslik.in_(basliklar), Oyun.olusturan_id.is_(None)).all()}

    def vitrin(dil='tr'):
        liste = VITRIN_EN if dil == 'en' else VITRIN
        bulunan = basliktan([b for b, _ in liste])
        return [{'id': bulunan[b].id, 'baslik': b, 'cagri': c, 'resim': bulunan[b].resim_url} for b, c in liste if b in bulunan]
    app.jinja_env.globals['vitrin_testleri'] = vitrin

    @app.route('/v<int:no>')
    @app.route('/e<int:no>', endpoint='video_adresi_en')
    def video_adresi(no):
        liste = VIDEOLAR_EN if request.endpoint == 'video_adresi_en' else VIDEOLAR
        if not 1 <= no <= len(liste):
            abort(404)
        kaynak = request.args.get('kaynak', '')
        oyun = basliktan([liste[no - 1][0]]).get(liste[no - 1][0])
        return redirect(url_for('oyun_sayfasi', oyun_id=oyun.id, kaynak=kaynak if kaynak in KAYNAKLAR else 'video') + '#basla' if oyun else '/')

    # ---------------------------------------------------------------- admin özeti
    def ozet(gun_sayisi=14):
        ilk = (datetime.utcnow() + timedelta(hours=3) - timedelta(days=gun_sayisi - 1)).date()
        gunler = [(ilk + timedelta(days=i)).isoformat() for i in range(gun_sayisi)]
        bos = lambda: dict.fromkeys(('bot', 'insan', 'test', 'oyna', 'bitir', 'paylas', 'google'), 0)
        gunluk, kaynak, test = {x: bos() for x in gunler}, {}, {}
        for s in OlcumSayac.query.filter(OlcumSayac.gun >= gunler[0]).all():
            if s.gun not in gunluk or s.olay not in gunluk[s.gun]:
                continue
            gunluk[s.gun][s.olay] += s.adet
            if s.olay != 'bot':
                kaynak.setdefault(s.kaynak, bos())[s.olay] += s.adet
                if s.oyun_id:
                    test.setdefault(s.oyun_id, bos())[s.olay] += s.adet
        toplam = {k: sum(v[k] for v in gunluk.values()) for k in bos()}
        adlar = dict(db.session.query(Oyun.id, Oyun.baslik).filter(Oyun.id.in_(list(test))).all()) if test else {}
        return {'gunler': [dict(gun=x[8:] + '.' + x[5:7], **gunluk[x]) for x in reversed(gunler)], 'toplam': toplam,
                'kaynaklar': sorted(kaynak.items(), key=lambda t: -t[1]['insan']),
                'testler': [dict(id=i, ad=adlar[i], **v) for i, v in sorted(test.items(), key=lambda t: -t[1]['test'])[:15] if i in adlar]}

    return {'say': say, 'ozet': ozet}
