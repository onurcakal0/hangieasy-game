"""Yanlışlarım: yanlış bilinen sorular birikir, doğru bilinince listeden çıkar. Yalnızca üyeler için.

    POST /api/yanlislar            {oyun_id, yanlis: [kimlik], dogru: [kimlik]}   test bitince
    GET  /yanlislarim              tekrar sayfası
    POST /api/yanlis-cevap         {id, secim}
    POST /api/yanlis-sil           {id} ya da {hepsi: true}
"""
import random
from datetime import datetime

from flask import g, jsonify, render_template, request

import soru_havuzu

SINIR = 300          # kullanıcı başına en fazla soru; aşınca en eskiler düşer
TUR = 20             # bir seferde çalışılacak soru


def modelleri_tanimla(db):
    class YanlisSoru(db.Model):
        __tablename__ = 'yanlis_soru'
        __table_args__ = (db.UniqueConstraint('kullanici_id', 'oyun_id', 'anahtar'),)
        id = db.Column(db.Integer, primary_key=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False, index=True)
        anahtar = db.Column(db.String(16), nullable=False)
        kere = db.Column(db.Integer, default=1)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return YanlisSoru


def rotalari_kur(app, db, limiter, YanlisSoru, Oyun, Soru, oyun_icerigi, aktif_kullanici_getir):
    def kimlikler(x):
        return {str(i) for i in x[:500] if isinstance(i, (int, str))} if isinstance(x, list) else set()

    def soru_bul(y):
        oyun = db.session.get(Oyun, y.oyun_id)
        if not oyun:
            return None, None
        return oyun, next((s for s in soru_havuzu.sorular(oyun, oyun_icerigi(oyun), Soru) if s['anahtar'] == y.anahtar), None)

    @app.route('/api/yanlislar', methods=['POST'])
    @limiter.limit('120 per hour')
    def yanlislari_kaydet():
        k = aktif_kullanici_getir()
        if not k:
            return jsonify(hata='Giriş gerekli.'), 401
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        oyun_id = v.get('oyun_id')
        oyun = db.session.get(Oyun, oyun_id) if type(oyun_id) is int and 0 < oyun_id < 2 ** 31 else None
        if not oyun or oyun.oyun_modu not in soru_havuzu.MODLAR:
            return jsonify(hata='Bu testte yok.'), 404
        harita = soru_havuzu.istemci_anahtarlari(oyun, oyun_icerigi(oyun), Soru)
        yanlis = {harita[i] for i in kimlikler(v.get('yanlis')) if i in harita}
        dogru = {harita[i] for i in kimlikler(v.get('dogru')) if i in harita} - yanlis
        kayitli = {y.anahtar: y for y in YanlisSoru.query.filter_by(kullanici_id=k.id, oyun_id=oyun.id).all()}
        for a in dogru & set(kayitli):
            db.session.delete(kayitli[a])
        for a in yanlis:
            if a in kayitli:
                kayitli[a].kere, kayitli[a].tarih = (kayitli[a].kere or 0) + 1, datetime.utcnow()
            else:
                db.session.add(YanlisSoru(kullanici_id=k.id, oyun_id=oyun.id, anahtar=a))
        db.session.flush()
        fazla = YanlisSoru.query.filter_by(kullanici_id=k.id).order_by(YanlisSoru.tarih.desc(), YanlisSoru.id.desc()).offset(SINIR).all()
        for y in fazla:
            db.session.delete(y)
        db.session.commit()
        return jsonify(tamam=True, toplam=YanlisSoru.query.filter_by(kullanici_id=k.id).count())

    @app.route('/yanlislarim')
    def yanlislarim():
        g.he_dil = 'tr'
        k = aktif_kullanici_getir()
        sorular, toplam, konular = [], 0, []
        if k:
            satirlar = YanlisSoru.query.filter_by(kullanici_id=k.id).order_by(YanlisSoru.tarih.desc()).all()
            oyunlar = {o.id: o for o in Oyun.query.filter(Oyun.id.in_({y.oyun_id for y in satirlar})).all()} if satirlar else {}
            havuz = {oid: {s['anahtar']: s for s in soru_havuzu.sorular(o, oyun_icerigi(o), Soru)} for oid, o in oyunlar.items()}
            gecerli, sayim, eskiyen = [], {}, False
            for y in satirlar:
                s = havuz.get(y.oyun_id, {}).get(y.anahtar)
                if not s:                      # test düzenlendi: soru artık yok
                    db.session.delete(y)
                    eskiyen = True
                    continue
                gecerli.append((y, s))
                sayim[y.oyun_id] = sayim.get(y.oyun_id, 0) + 1
            if eskiyen:
                db.session.commit()
            toplam = len(gecerli)
            konular = [dict(id=i, baslik=oyunlar[i].baslik, n=n) for i, n in sorted(sayim.items(), key=lambda t: -t[1])]
            secili = request.args.get('test', type=int)
            if secili in sayim:
                gecerli = [(y, s) for y, s in gecerli if y.oyun_id == secili]
            for y, s in random.sample(gecerli, min(TUR, len(gecerli))):
                secenekler = random.sample(s['secenekler'], len(s['secenekler']))
                sorular.append(dict(id=y.id, soru=s['soru'], resim=s['resim'], emoji=s['emoji'], secenekler=secenekler,
                                    test=oyunlar[y.oyun_id].baslik, oyun_id=y.oyun_id))
        return render_template('ozellik/yanlislarim.html', girisli=k is not None, sorular=sorular, toplam=toplam, konular=konular)

    @app.route('/api/yanlis-cevap', methods=['POST'])
    @limiter.limit('600 per hour')
    def yanlis_cevapla():
        k = aktif_kullanici_getir()
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        y = db.session.get(YanlisSoru, v['id']) if k and type(v.get('id')) is int else None
        if not y or y.kullanici_id != k.id:
            return jsonify(hata='Soru bulunamadı.'), 404
        _, s = soru_bul(y)
        if not s:
            db.session.delete(y)
            db.session.commit()
            return jsonify(hata='Bu soru testten kaldırılmış.'), 410
        bildi = v.get('secim') == s['dogru']
        if bildi:
            db.session.delete(y)
        else:
            y.kere, y.tarih = (y.kere or 0) + 1, datetime.utcnow()
        db.session.commit()
        return jsonify(bildi=bildi, dogru=s['dogru'], aciklama=s['not'], kalan=YanlisSoru.query.filter_by(kullanici_id=k.id).count())

    @app.route('/api/yanlis-sil', methods=['POST'])
    def yanlis_sil():
        k = aktif_kullanici_getir()
        if not k:
            return jsonify(hata='Giriş gerekli.'), 401
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        q = YanlisSoru.query.filter_by(kullanici_id=k.id)
        if v.get('hepsi') is not True:
            q = q.filter_by(id=v.get('id') if type(v.get('id')) is int else 0)
        q.delete()
        db.session.commit()
        return jsonify(tamam=True)

    app.jinja_env.globals['YANLIS_MODLARI'] = soru_havuzu.MODLAR
    app.jinja_env.globals['yanlis_sayisi'] = lambda kid: YanlisSoru.query.filter_by(kullanici_id=kid).count() if kid else 0
