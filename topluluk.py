"""Topluluk ve analiz özellikleri.

- OyunSonuc: her bitirilen oyunun skoru (meydan_okuma.html içindeki heSonuc gönderir)
- /test/<id>/istatistik: test sahibine ve admine istatistik sayfası
- Yorum ve beğeni: test sayfalarının altında
- /embed/<id>: testi başka sitelere iframe ile gömme
- /god-mode/analiz: admin analiz paneli
"""
import re
from collections import Counter
from datetime import datetime, timedelta

import kozmetik
from flask import abort, g, jsonify, render_template, request, session

import gunluk
from gunluk import GUNLUK_MODLAR

GUN = timedelta(days=1)
YUZDELIK_ALT_SINIR = 10   # bu kadar sonuç birikmeden yüzdelik gösterilmez
YORUM_UZUNLUK = 500
_REKLAM_DESENLERI = [
    re.compile(r'<script[^>]*pagead2\.googlesyndication\.com[^>]*>\s*</script>', re.I),
    re.compile(r'<ins[^>]*class="adsbygoogle"[^>]*>.*?</ins>', re.I | re.S),
    re.compile(r'<script>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\(\{\}\);?\s*</script>', re.I),
]


def modelleri_tanimla(db):
    class OyunSonuc(db.Model):
        __tablename__ = 'oyun_sonuc'
        id = db.Column(db.Integer, primary_key=True)
        oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False, index=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=True, index=True)
        skor = db.Column(db.Integer, default=0)
        dogru = db.Column(db.Integer, nullable=True)
        toplam = db.Column(db.Integer, nullable=True)
        birim = db.Column(db.String(10), default='puan')
        metin = db.Column(db.String(40), nullable=True)   # kişilik testi sonucu, "3/6" gibi metinler
        gomulu = db.Column(db.Boolean, default=False)     # başka siteye gömülü oynandı mı
        tarih = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    class OyunSure(db.Model):                             # toplam cevap süresi; ayrı tabloda, çünkü oyun_sonuc'a sonradan eklendi
        __tablename__ = 'oyun_sure'
        sonuc_id = db.Column(db.Integer, primary_key=True, autoincrement=False)
        oyun_id = db.Column(db.Integer, nullable=False, index=True)
        sure_ms = db.Column(db.Integer, nullable=False)
    OyunSonuc.Sure = OyunSure

    class Yorum(db.Model):
        __tablename__ = 'yorum'
        id = db.Column(db.Integer, primary_key=True)
        oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False, index=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        metin = db.Column(db.String(YORUM_UZUNLUK), nullable=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    class Begeni(db.Model):
        __tablename__ = 'begeni'
        id = db.Column(db.Integer, primary_key=True)
        oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False, index=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
        __table_args__ = (db.UniqueConstraint('kullanici_id', 'oyun_id', name='uq_begeni'),)

    return OyunSonuc, Yorum, Begeni


def _gunluk_seri(sorgu_sonucu, gun_sayisi):
    """[(tarih, adet)] -> son gun_sayisi gün için [{'gun': 'GG.AA', 'adet': n}] (eksik günler 0)."""
    sayim = Counter()
    for tarih, adet in sorgu_sonucu:
        if tarih is not None:
            gun = tarih if isinstance(tarih, str) else tarih.strftime('%Y-%m-%d')
            sayim[gun[:10]] += adet
    bugun = datetime.utcnow().date()
    return [{'gun': (bugun - GUN * i).strftime('%d.%m'), 'adet': sayim.get((bugun - GUN * i).isoformat(), 0)}
            for i in range(gun_sayisi - 1, -1, -1)]


def rotalari_kur(app, db, csrf, limiter, Kullanici, Oyun, OyunSonuc, Yorum, Begeni,
                 aktif_kullanici_getir, admin_gerekli, admin_adi, oyun_sayfasi, ek_modeller):
    """ek_modeller: {'GunlukSonuc': ..., 'BildirimAbonelik': ...} admin paneli için."""

    def yetkili_mi(oyun, kullanici):
        return kullanici is not None and (kullanici.kullanici_adi == admin_adi or oyun.olusturan_id == kullanici.id)

    # ---------------------------------------------------------------- sonuç kaydı
    @app.route('/api/oyun-sonuc/<int:oyun_id>', methods=['POST'])
    @csrf.exempt          # yalnızca istatistik toplar; hesap ya da coin değiştirmez
    @limiter.limit('120 per hour')
    def oyun_sonuc_kaydet(oyun_id):
        if not db.session.get(Oyun, oyun_id):
            return jsonify(hata='Test yok'), 404
        v = request.get_json(silent=True) or {}

        def sayi(x, ust=10 ** 7):
            try:
                n = int(float(x))
            except (TypeError, ValueError):
                return None
            return max(0, min(n, ust))

        birim = v.get('birim') if v.get('birim') in ('puan', 'seri', 'sonuc', 'metin') else 'puan'
        toplam = sayi(v.get('toplam'), 1000)
        dogru = sayi(v.get('dogru'), 1000) if toplam else None
        if toplam and dogru is not None and dogru > toplam:
            dogru = toplam
        kullanici = aktif_kullanici_getir()
        skor, metin = sayi(v.get('skor')) or 0, str(v.get('metin') or '')[:40] or None
        once = None
        if kullanici:
            try:
                once = {r['anahtar'] for r in gunluk.kullanici_ozeti(kullanici.id, Oyun)['rozetler'] if r['var']}
            except Exception as e:
                db.session.rollback()
                print(f"⚠️ Rozet özeti alınamadı: {e!r}")
        sonuc = OyunSonuc(oyun_id=oyun_id, kullanici_id=kullanici.id if kullanici else None,
                          skor=skor, dogru=dogru, toplam=toplam or None, birim=birim,
                          metin=metin, gomulu=bool(v.get('gomulu')))
        db.session.add(sonuc)
        sure = sayi(v.get('sure'), 36 * 10 ** 5)
        if sure and toplam and sure >= toplam * 150:       # soru başına 0,15 saniyenin altı gerçek olamaz
            db.session.flush()
            db.session.add(OyunSonuc.Sure(sonuc_id=sonuc.id, oyun_id=oyun_id, sure_ms=sure))
        else:
            sure = None
        db.session.commit()
        cevap = dict(tamam=True, yuzdelik=yuzdelik_hesapla(oyun_id, birim, skor, dogru, toplam, metin, sure))
        if once is not None:
            try:
                ozet = gunluk.kullanici_ozeti(kullanici.id, Oyun, g.get('he_dil') or 'tr')
                cevap.update(seri=ozet['seri'],
                             yeni_rozetler=[r for r in ozet['rozetler'] if r['var'] and r['anahtar'] not in once])
            except Exception as e:
                db.session.rollback()
                print(f"⚠️ Rozet özeti alınamadı: {e!r}")
        return jsonify(cevap)

    @app.route('/api/oyun-yuzdelik/<int:oyun_id>')
    @limiter.limit('120 per hour')
    def oyun_yuzdelik(oyun_id):
        """Kaydetmeden yüzdelik (günlük bulmacada sonucu önceden kaydedilmiş oyuncu için)."""
        a = request.args
        birim = a.get('birim') if a.get('birim') in ('puan', 'seri', 'sonuc', 'metin') else 'puan'
        toplam = a.get('toplam', type=int)
        return jsonify(yuzdelik=yuzdelik_hesapla(oyun_id, birim, a.get('skor', 0, type=int), a.get('dogru', type=int),
                                                 toplam if toplam and toplam > 0 else None, (a.get('metin') or '')[:40]))

    def yuzdelik_hesapla(oyun_id, birim, skor, dogru, toplam, metin, sure=None):
        """Oyuncunun bu testteki yeri. Yeterli veri yoksa None.
        skor/oran: {'tur': 'skor', 'ust': ilk %X, 'gecti': geçtiği oyuncu %, 'n': oyuncu sayısı, 'sira', 'hizli': yavaş kalanların %}
                   az veri varsa {'tur': 'sira', 'sira', 'n'}
        kişilik:   {'tur': 'sonuc', 'oran': aynı sonucu alanların %, 'n': ...}"""
        oyun = db.session.get(Oyun, oyun_id)
        if not oyun:
            return None
        q = OyunSonuc.query.filter(OyunSonuc.oyun_id == oyun_id, OyunSonuc.birim == birim)
        if oyun.oyun_modu in GUNLUK_MODLAR:   # günlük bulmaca her gün değişir: son 24 saat
            q = q.filter(OyunSonuc.tarih >= datetime.utcnow() - GUN)
        if birim == 'sonuc':
            n = q.count()
            if n < YUZDELIK_ALT_SINIR or not metin:
                return None
            return {'tur': 'sonuc', 'oran': round(100 * q.filter(OyunSonuc.metin == metin).count() / n), 'n': n}
        if toplam:
            q = q.filter(OyunSonuc.toplam > 0, OyunSonuc.dogru.isnot(None))
            deger, benim = OyunSonuc.dogru * 1.0 / OyunSonuc.toplam, (dogru or 0) / toplam
            ust_kosul, alt_kosul = deger > benim + 1e-9, deger < benim - 1e-9
        else:
            ust_kosul, alt_kosul = OyunSonuc.skor > skor, OyunSonuc.skor < skor
        n = q.count()
        daha_iyi, daha_kotu = q.filter(ust_kosul).count(), q.filter(alt_kosul).count()
        S, sira, hizli = OyunSonuc.Sure, daha_iyi + 1, None
        if sure:
            sureli = q.join(S, S.sonuc_id == OyunSonuc.id)
            sira += sureli.filter(~ust_kosul, ~alt_kosul, S.sure_ms < sure).count()      # eşit doğruda hızlı olan önde
            sureli_n = sureli.count()
            if sureli_n >= YUZDELIK_ALT_SINIR:
                hizli = round(100 * sureli.filter(S.sure_ms > sure).count() / sureli_n)
        if n < YUZDELIK_ALT_SINIR:
            return {'tur': 'sira', 'sira': sira, 'n': n} if n > 1 else None
        return {'tur': 'skor', 'sira': sira, 'hizli': hizli, 'ust': max(1, -(-100 * (daha_iyi + 1) // n)), 'gecti': round(100 * daha_kotu / n), 'n': n}

    # ---------------------------------------------------------------- istatistik
    @app.route('/test/<int:oyun_id>/istatistik')
    def test_istatistik(oyun_id):
        oyun = db.session.get(Oyun, oyun_id) or abort(404)
        if not yetkili_mi(oyun, aktif_kullanici_getir()):
            abort(403)
        sonuclar = OyunSonuc.query.filter_by(oyun_id=oyun_id)
        bitiren = sonuclar.count()
        yuzdeler = [round(100 * s.dogru / s.toplam) for s in sonuclar.filter(OyunSonuc.toplam > 0).all()
                    if s.dogru is not None]
        dagilim = [0] * 5  # %0-20, 20-40, 40-60, 60-80, 80-100
        for y in yuzdeler:
            dagilim[min(4, y // 20)] += 1
        metinler = Counter(s.metin for s in sonuclar.filter(OyunSonuc.birim.in_(('sonuc', 'metin'))).all() if s.metin)
        skorlar = [s.skor for s in sonuclar.filter(OyunSonuc.birim.in_(('puan', 'seri'))).all()]
        sinir = datetime.utcnow() - GUN * 29
        gunluk = (db.session.query(db.func.date(OyunSonuc.tarih), db.func.count(OyunSonuc.id))
                  .filter(OyunSonuc.oyun_id == oyun_id, OyunSonuc.tarih >= sinir)
                  .group_by(db.func.date(OyunSonuc.tarih)).all())
        veri = {
            'oynanma': oyun.oynanma_sayisi or 0,
            'bitiren': bitiren,
            'bitirme_orani': min(100, round(100 * bitiren / oyun.oynanma_sayisi)) if oyun.oynanma_sayisi else 0,
            'ortalama_yuzde': round(sum(yuzdeler) / len(yuzdeler)) if yuzdeler else None,
            'ortalama_skor': round(sum(skorlar) / len(skorlar)) if skorlar else None,
            'en_yuksek_skor': max(skorlar) if skorlar else None,
            'dagilim': dagilim,
            'metinler': metinler.most_common(10),
            'gomulu': sonuclar.filter_by(gomulu=True).count(),
            'begeni': Begeni.query.filter_by(oyun_id=oyun_id).count(),
            'yorum': Yorum.query.filter_by(oyun_id=oyun_id).count(),
            'gunluk': _gunluk_seri(gunluk, 30),
        }
        g.he_dil = oyun.dil or 'tr'
        return render_template('test_istatistik.html', oyun=oyun, v=veri)

    # ---------------------------------------------------------------- yorum ve beğeni
    def yorum_json(y, k, ben, sahip_id):
        kim = kozmetik.kimlik(k)
        return {'id': y.id, 'metin': y.metin, 'kullanici': k.kullanici_adi if k else '?',
                'resim': kim['resim'], 'cerceve': kim['cerceve'], 'unvan': kim['unvan'],
                'tarih': y.tarih.strftime('%d.%m.%Y'),
                'silebilir': bool(ben and (ben.id == y.kullanici_id or ben.id == sahip_id
                                           or ben.kullanici_adi == admin_adi))}

    @app.route('/api/yorumlar/<int:oyun_id>')
    def yorumlari_getir(oyun_id):
        oyun = db.session.get(Oyun, oyun_id) or abort(404)
        ben = aktif_kullanici_getir()
        satirlar = (db.session.query(Yorum, Kullanici).outerjoin(Kullanici, Kullanici.id == Yorum.kullanici_id)
                    .filter(Yorum.oyun_id == oyun_id).order_by(Yorum.tarih.desc()).limit(100).all())
        return jsonify(
            yorumlar=[yorum_json(y, k, ben, oyun.olusturan_id) for y, k in satirlar],
            begeni=Begeni.query.filter_by(oyun_id=oyun_id).count(),
            begendim=bool(ben and Begeni.query.filter_by(oyun_id=oyun_id, kullanici_id=ben.id).first()),
            girisli=ben is not None)

    @app.route('/api/yorum/<int:oyun_id>', methods=['POST'])
    @limiter.limit('10 per hour')
    def yorum_yaz(oyun_id):
        oyun = db.session.get(Oyun, oyun_id) or abort(404)
        ben = aktif_kullanici_getir()
        if not ben:
            return jsonify(hata='Yorum yazmak için giriş yap.'), 401
        metin = ' '.join(str((request.get_json(silent=True) or {}).get('metin') or '').split())
        if len(metin) < 2:
            return jsonify(hata='Yorum çok kısa.'), 400
        if len(metin) > YORUM_UZUNLUK:
            return jsonify(hata='Yorum en fazla %d karakter olabilir.' % YORUM_UZUNLUK), 400
        if re.search(r'https?://|www\.', metin, re.I):
            return jsonify(hata='Yorumlarda link paylaşılamaz.'), 400
        son = Yorum.query.filter_by(kullanici_id=ben.id).order_by(Yorum.tarih.desc()).first()
        if son and datetime.utcnow() - son.tarih < timedelta(seconds=30):
            return jsonify(hata='Biraz yavaş: 30 saniyede bir yorum yazabilirsin.'), 429
        y = Yorum(oyun_id=oyun_id, kullanici_id=ben.id, metin=metin)
        db.session.add(y)
        db.session.commit()
        return jsonify(yorum=yorum_json(y, ben, ben, oyun.olusturan_id))

    @app.route('/api/yorum-sil/<int:yorum_id>', methods=['POST'])
    @limiter.limit('60 per hour')
    def yorum_sil(yorum_id):
        y = db.session.get(Yorum, yorum_id) or abort(404)
        ben = aktif_kullanici_getir()
        oyun = db.session.get(Oyun, y.oyun_id)
        if not ben or not (ben.id == y.kullanici_id or ben.kullanici_adi == admin_adi
                           or (oyun and oyun.olusturan_id == ben.id)):
            return jsonify(hata='Bu yorumu silemezsin.'), 403
        db.session.delete(y)
        db.session.commit()
        return jsonify(tamam=True)

    @app.route('/api/begeni/<int:oyun_id>', methods=['POST'])
    @limiter.limit('60 per hour')
    def begeni_degistir(oyun_id):
        db.session.get(Oyun, oyun_id) or abort(404)
        ben = aktif_kullanici_getir()
        if not ben:
            return jsonify(hata='Beğenmek için giriş yap.'), 401
        var = Begeni.query.filter_by(oyun_id=oyun_id, kullanici_id=ben.id).first()
        if var:
            db.session.delete(var)
        else:
            db.session.add(Begeni(oyun_id=oyun_id, kullanici_id=ben.id))
        db.session.commit()
        return jsonify(begendim=not var, begeni=Begeni.query.filter_by(oyun_id=oyun_id).count())

    # ---------------------------------------------------------------- gömme (embed)
    @app.route('/embed/<int:oyun_id>')
    def oyun_gom(oyun_id):
        g.he_embed = True
        return oyun_sayfasi(oyun_id)

    app.jinja_env.globals['he_embed'] = lambda: bool(getattr(g, 'he_embed', False))

    @app.after_request
    def gomulu_sayfa(yanit):
        if not getattr(g, 'he_embed', False):
            return yanit
        yanit.headers['X-Robots-Tag'] = 'noindex, follow'
        yanit.headers.pop('X-Frame-Options', None)
        yanit.headers['Content-Security-Policy'] = 'frame-ancestors *'
        if yanit.mimetype == 'text/html' and not yanit.direct_passthrough:
            html = yanit.get_data(as_text=True)
            for desen in _REKLAM_DESENLERI:   # gömülü sayfada reklam yüklenmez
                html = desen.sub('', html)
            yanit.set_data(html)
        return yanit

    # ---------------------------------------------------------------- admin analiz
    @app.route('/god-mode/analiz')
    @admin_gerekli
    def admin_analiz():
        GunlukSonuc = ek_modeller['GunlukSonuc']
        BildirimAbonelik = ek_modeller['BildirimAbonelik']
        simdi = datetime.utcnow()
        sinir30, sinir7, sinir1 = simdi - GUN * 29, simdi - GUN * 7, simdi - GUN
        tarih = db.func.date(OyunSonuc.tarih)
        oyun_gunluk = (db.session.query(tarih, db.func.count(OyunSonuc.id))
                       .filter(OyunSonuc.tarih >= sinir30).group_by(tarih).all())
        aktif_gunluk = (db.session.query(tarih, db.func.count(db.distinct(OyunSonuc.kullanici_id)))
                        .filter(OyunSonuc.tarih >= sinir30, OyunSonuc.kullanici_id.isnot(None)).group_by(tarih).all())

        def aktif(sinir):
            idler = {i for (i,) in db.session.query(OyunSonuc.kullanici_id)
                     .filter(OyunSonuc.tarih >= sinir, OyunSonuc.kullanici_id.isnot(None)).distinct()}
            idler |= {i for (i,) in db.session.query(GunlukSonuc.kullanici_id)
                      .filter(GunlukSonuc.tarih >= sinir).distinct()}
            return len(idler)

        populer7 = (db.session.query(Oyun, db.func.count(OyunSonuc.id).label('n'))
                    .join(OyunSonuc, OyunSonuc.oyun_id == Oyun.id).filter(OyunSonuc.tarih >= sinir7)
                    .group_by(Oyun.id).order_by(db.desc('n')).limit(10).all())
        bitis = dict(db.session.query(OyunSonuc.oyun_id, db.func.count(OyunSonuc.id)).group_by(OyunSonuc.oyun_id).all())
        terk = sorted(((o, bitis.get(o.id, 0)) for o in Oyun.query.filter(Oyun.oynanma_sayisi >= 30).all()),
                      key=lambda x: x[1] / (x[0].oynanma_sayisi or 1))[:10]
        begenilen = (db.session.query(Oyun, db.func.count(Begeni.id).label('n'))
                     .join(Begeni, Begeni.oyun_id == Oyun.id).group_by(Oyun.id).order_by(db.desc('n')).limit(10).all())
        veri = {
            'kullanici': Kullanici.query.count(),
            'test': Oyun.query.count(),
            'kullanici_testi': Oyun.query.filter(Oyun.olusturan_id.isnot(None)).count(),
            'oynanma': db.session.query(db.func.coalesce(db.func.sum(Oyun.oynanma_sayisi), 0)).scalar(),
            'bitirme': OyunSonuc.query.count(),
            'gomulu': OyunSonuc.query.filter_by(gomulu=True).count(),
            'yorum': Yorum.query.count(),
            'begeni': Begeni.query.count(),
            'abone': BildirimAbonelik.query.count(),
            'haftalik_eposta': Kullanici.query.filter_by(haftalik_eposta=True).count()
            if hasattr(Kullanici, 'haftalik_eposta') else 0,
            'gau': aktif(sinir1), 'hau': aktif(sinir7), 'aau': aktif(sinir30),
            'gunluk_bulmaca_bugun': GunlukSonuc.query.filter(GunlukSonuc.tarih >= sinir1).count(),
            'oyun_gunluk': _gunluk_seri(oyun_gunluk, 30),
            'aktif_gunluk': _gunluk_seri(aktif_gunluk, 30),
            'populer7': populer7, 'terk': terk, 'begenilen': begenilen,
        }
        return render_template('admin_analiz.html', v=veri)

    return {'yetkili_mi': yetkili_mi}
