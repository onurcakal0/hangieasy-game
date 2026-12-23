"""'Soruda hata var' bildirimleri.

    POST /api/hata-bildir            {oyun_id?, konu, neden, not}
    GET  /god-mode/hatalar           admin listesi
    POST /god-mode/hatalar/<id>      çözüldü işaretle
"""
from datetime import datetime, timedelta

from flask import jsonify, redirect, render_template, request, url_for

NEDENLER = {
    'cevap': 'Doğru cevap yanlış', 'fotograf': 'Fotoğraf yanlış ya da açılmıyor', 'yazim': 'Yazım hatası',
    'guncel': 'Bilgi eski kalmış', 'uygunsuz': 'Uygunsuz içerik', 'diger': 'Başka bir sorun',
}

NEDENLER_EN = {
    'cevap': 'The correct answer is wrong', 'fotograf': 'Photo is wrong or does not load', 'yazim': 'Typo',
    'guncel': 'Outdated information', 'uygunsuz': 'Inappropriate content', 'diger': 'Something else',
}


def modelleri_tanimla(db):
    class SoruHata(db.Model):
        __tablename__ = 'soru_hata'
        id = db.Column(db.Integer, primary_key=True)
        oyun_id = db.Column(db.Integer, nullable=True, index=True)      # test silinse de bildirim kalsın diye yabancı anahtar değil
        konu = db.Column(db.String(300), default='')
        neden = db.Column(db.String(20), nullable=False)
        aciklama = db.Column(db.String(500), default='')
        kullanici_id = db.Column(db.Integer, nullable=True, index=True)
        cozuldu = db.Column(db.Boolean, default=False, index=True)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return SoruHata


def rotalari_kur(app, db, limiter, SoruHata, Oyun, aktif_kullanici_getir, admin_gerekli):
    def duz(x, sinir):
        return ' '.join(str(x or '').split())[:sinir]

    @app.route('/api/hata-bildir', methods=['POST'])
    @limiter.limit('12 per hour')
    def hata_bildir_kaydet():
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        oyun_id = v.get('oyun_id')
        if v.get('neden') not in NEDENLER:
            return jsonify(hata='Bir neden seç.'), 400
        if oyun_id is not None and (type(oyun_id) is not int or not 0 < oyun_id < 2 ** 31 or not db.session.get(Oyun, oyun_id)):
            return jsonify(hata='Test bulunamadı.'), 404
        konu, aciklama = duz(v.get('konu'), 300), duz(v.get('not'), 500)
        if not konu and not aciklama:
            return jsonify(hata='Hangi soru olduğunu yaz.'), 400
        k = aktif_kullanici_getir()
        # Aynı soru için kısa sürede gelen aynı bildirim ikinci kez yazılmaz
        var = SoruHata.query.filter(SoruHata.oyun_id == oyun_id, SoruHata.konu == konu, SoruHata.neden == v['neden'], SoruHata.aciklama == aciklama,
                                    SoruHata.cozuldu.is_(False), SoruHata.tarih >= datetime.utcnow() - timedelta(days=1)).first()
        if not var:
            db.session.add(SoruHata(oyun_id=oyun_id, konu=konu, neden=v['neden'], aciklama=aciklama, kullanici_id=k.id if k else None))
            db.session.commit()
        return jsonify(tamam=True)

    @app.route('/god-mode/hatalar')
    @admin_gerekli
    def admin_hatalar():
        satirlar = SoruHata.query.order_by(SoruHata.cozuldu, SoruHata.id.desc()).limit(300).all()
        idler = {s.oyun_id for s in satirlar if s.oyun_id}
        oyunlar = {o.id: o.baslik for o in Oyun.query.filter(Oyun.id.in_(idler)).with_entities(Oyun.id, Oyun.baslik).all()} if idler else {}
        return render_template('ozellik/admin_hatalar.html', satirlar=satirlar, oyunlar=oyunlar, nedenler=NEDENLER)

    @app.route('/god-mode/hatalar/<int:hata_id>', methods=['POST'])
    @admin_gerekli
    def admin_hata_cozuldu(hata_id):
        s = db.session.get(SoruHata, hata_id)
        if s:
            s.cozuldu = not s.cozuldu
            db.session.commit()
        return redirect(url_for('admin_hatalar'))

    app.jinja_env.globals['HATA_NEDENLERI'] = NEDENLER
    app.jinja_env.globals['HATA_NEDENLERI_EN'] = NEDENLER_EN
    app.jinja_env.globals['acik_hata_sayisi'] = lambda: SoruHata.query.filter_by(cozuldu=False).count()
