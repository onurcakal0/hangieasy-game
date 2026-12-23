"""Sınıf modu: öğretmen bir testten sınıf açar, öğrenciler 6 haneli kodla üyeliksiz girer, sonuçlar tabloya düşer.

    GET  /sinif                      tanıtım + kod girme + (üyeyse) sınıflarım ve yeni sınıf
    POST /sinif/ac                   yeni sınıf (üye)
    GET  /sinif/<kod>                öğrenci sayfası
    POST /api/sinif/<kod>/gir        {isim}
    POST /api/sinif/<kod>/bitir      {cevaplar: ["seçilen metin" | null]}
    GET  /sinif/<kod>/panel          öğretmen: canlı tablo      /api/sinif/<kod>/durum  tablo verisi
    GET  /sinif/<kod>/indir          Excel'in açtığı CSV
    POST /api/sinif/<kod>/ayar       {acik} | {sil: true} | {ogrenci_sil: id}

Öğrenci adları kişisel veridir: sınıf, açıldıktan SAKLAMA gün sonra bütün sonuçlarıyla kendiliğinden silinir.
"""
import csv
import io
import json
import random
import re
import secrets
from datetime import datetime, timedelta

from flask import Response, abort, flash, jsonify, redirect, render_template, request, session, url_for
from sqlalchemy.exc import IntegrityError

import soru_havuzu
from tanima import LINK, metin

SAKLAMA = 30
OGRENCI_SINIRI = 120
SINIF_SINIRI = 30


def modelleri_tanimla(db):
    class Sinif(db.Model):
        __tablename__ = 'sinif'
        id = db.Column(db.Integer, primary_key=True)
        kod = db.Column(db.String(6), unique=True, nullable=False)
        ogretmen_id = db.Column(db.Integer, nullable=False, index=True)
        ad = db.Column(db.String(40), default='')
        test = db.Column(db.String(100), nullable=False)
        sorular = db.Column(db.Text, nullable=False)      # test sonradan değişse de sınıfın soruları sabit kalır
        cevap_goster = db.Column(db.Boolean, default=True)
        acik = db.Column(db.Boolean, default=True)
        tarih = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    class SinifOgrenci(db.Model):
        __tablename__ = 'sinif_ogrenci'
        __table_args__ = (db.UniqueConstraint('sinif_id', 'isim_anahtar'),)
        id = db.Column(db.Integer, primary_key=True)
        sinif_id = db.Column(db.Integer, db.ForeignKey('sinif.id'), nullable=False, index=True)
        isim = db.Column(db.String(30), nullable=False)
        isim_anahtar = db.Column(db.String(30), nullable=False)
        dogru = db.Column(db.Integer, nullable=True)       # boş: henüz bitirmedi
        isaretler = db.Column(db.Text, default='')         # soru sırasıyla 1/0/- ; ör. "110-1"
        sure_sn = db.Column(db.Integer, nullable=True)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return Sinif, SinifOgrenci


def rotalari_kur(app, db, limiter, Sinif, SinifOgrenci, Oyun, Soru, oyun_icerigi, aktif_kullanici_getir):
    def tamamen_sil(siniflar):
        for s in siniflar:
            SinifOgrenci.query.filter_by(sinif_id=s.id).delete()
            db.session.delete(s)

    def eskileri_sil():
        eski = Sinif.query.filter(Sinif.tarih < datetime.utcnow() - timedelta(days=SAKLAMA)).limit(50).all()
        if eski:
            tamamen_sil(eski)
            db.session.commit()

    def bul(kod):
        s = Sinif.query.filter_by(kod=str(kod)[:6]).first()
        if not s or s.tarih < datetime.utcnow() - timedelta(days=SAKLAMA):
            abort(404)
        return s

    def ogretmenin(kod):
        s, k = bul(kod), aktif_kullanici_getir()
        if not k or s.ogretmen_id != k.id:
            abort(403)
        return s

    def ogrencim(s):
        oid = (session.get('sinif') or {}).get(s.kod)
        o = db.session.get(SinifOgrenci, oid) if oid else None
        return o if o and o.sinif_id == s.id else None

    @app.route('/sinif')
    def sinif_ana():
        k = aktif_kullanici_getir()
        eskileri_sil()
        siniflar, testler = [], []
        if k:
            sayilar = dict(db.session.query(SinifOgrenci.sinif_id, db.func.count(SinifOgrenci.id)).group_by(SinifOgrenci.sinif_id).all())
            siniflar = [dict(kod=s.kod, ad=s.ad or s.test, test=s.test, acik=s.acik, n=sayilar.get(s.id, 0), tarih=s.tarih)
                        for s in Sinif.query.filter_by(ogretmen_id=k.id).order_by(Sinif.id.desc()).all()]
            testler = (Oyun.query.filter(Oyun.oyun_modu.in_(soru_havuzu.MODLAR), db.or_(Oyun.kategori.is_(None), Oyun.kategori != 'Topluluk', Oyun.olusturan_id == k.id))
                       .with_entities(Oyun.id, Oyun.baslik, Oyun.kategori, Oyun.olusturan_id)
                       .order_by(Oyun.kategori, Oyun.baslik).all())
            testler = [dict(id=o.id, baslik=o.baslik, kategori=o.kategori or 'Diğer', olusturan_id=o.olusturan_id) for o in testler]
        return render_template('ozellik/sinif.html', girisli=k is not None, benim_id=k.id if k else None, siniflar=siniflar, testler=testler,
                               secili=request.args.get('test', type=int), saklama=SAKLAMA)

    @app.route('/sinif/gir', methods=['POST'])
    @limiter.limit('30 per minute')
    def sinif_gir_form():
        kod = re.sub(r'\D', '', request.form.get('kod', ''))[:6]
        if Sinif.query.filter_by(kod=kod).first():
            return redirect(url_for('sinif_ogrenci', kod=kod))
        flash('Bu kodla açık bir sınıf yok. Kodu kontrol et.', 'error')
        return redirect(url_for('sinif_ana'))

    @app.route('/sinif/ac', methods=['POST'])
    @limiter.limit('20 per hour')
    def sinif_ac():
        k = aktif_kullanici_getir()
        if not k:
            return redirect(url_for('giris'))
        oyun = db.session.get(Oyun, request.form.get('test', type=int) or 0)
        havuz = soru_havuzu.sorular(oyun, oyun_icerigi(oyun), Soru) if oyun and oyun.oyun_modu in soru_havuzu.MODLAR else []
        if len(havuz) < 3:
            flash('Bu testte sınıfta kullanılacak yeterli soru yok. Başka bir test seç.', 'error')
            return redirect(url_for('sinif_ana'))
        if Sinif.query.filter_by(ogretmen_id=k.id).count() >= SINIF_SINIRI:
            flash('En fazla %d sınıfın olabilir. Eskilerden birini sil.' % SINIF_SINIRI, 'error')
            return redirect(url_for('sinif_ana'))
        n = request.form.get('sayi', type=int) or 0
        secilen = random.sample(havuz, min(n if 3 <= n <= 50 else 50, len(havuz)))
        for s in secilen:
            s['secenekler'] = random.sample(s['secenekler'], len(s['secenekler']))
        while True:
            kod = '%06d' % secrets.randbelow(10 ** 6)
            if not Sinif.query.filter_by(kod=kod).first():
                break
        db.session.add(Sinif(kod=kod, ogretmen_id=k.id, ad=metin(request.form.get('ad'), 40), test=oyun.baslik,
                             sorular=json.dumps(secilen, ensure_ascii=False), cevap_goster=bool(request.form.get('cevap_goster'))))
        db.session.commit()
        return redirect(url_for('sinif_panel', kod=kod))

    @app.route('/sinif/<kod>')
    def sinif_ogrenci(kod):
        s = bul(kod)
        o = ogrencim(s)
        sorular = [{a: x[a] for a in ('soru', 'resim', 'emoji', 'secenekler')} for x in json.loads(s.sorular)]
        return render_template('ozellik/sinif_ogrenci.html', s=s, o=o, n=len(sorular), sorular=sorular if o and o.dogru is None and s.acik else [])

    @app.route('/api/sinif/<kod>/gir', methods=['POST'])
    @limiter.limit('300 per hour')      # bütün sınıf okulun tek IP'sinden girer
    def sinif_gir(kod):
        s = bul(kod)
        if ogrencim(s):
            return jsonify(tamam=True)
        if not s.acik:
            return jsonify(hata='Öğretmenin bu sınıfı kapattı.'), 409
        v = request.get_json(silent=True)
        isim = metin((v if isinstance(v, dict) else {}).get('isim'), 30)
        if len(isim) < 2 or LINK.search(isim):
            return jsonify(hata='Adını yaz (en az 2 harf).'), 400
        if SinifOgrenci.query.filter_by(sinif_id=s.id).count() >= OGRENCI_SINIRI:
            return jsonify(hata='Sınıf dolu.'), 409
        o = SinifOgrenci(sinif_id=s.id, isim=isim, isim_anahtar=isim.replace('İ', 'i').replace('I', 'ı').lower()[:30])
        db.session.add(o)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return jsonify(hata='Bu isim alındı. Sonuna soyadının ilk harfini ekle.'), 409
        session['sinif'] = dict(list((session.get('sinif') or {}).items())[-9:] + [(s.kod, o.id)])
        return jsonify(tamam=True)

    @app.route('/api/sinif/<kod>/bitir', methods=['POST'])
    @limiter.limit('300 per hour')
    def sinif_bitir(kod):
        s = bul(kod)
        o = ogrencim(s)
        if not o:
            return jsonify(hata='Önce adınla gir.'), 403
        sorular = json.loads(s.sorular)
        if o.dogru is None:
            if not s.acik:
                return jsonify(hata='Öğretmenin bu sınıfı kapattı.'), 409
            v = request.get_json(silent=True)
            c = (v if isinstance(v, dict) else {}).get('cevaplar')
            if not isinstance(c, list) or len(c) != len(sorular):
                return jsonify(hata='Cevaplar eksik geldi, tekrar gönder.'), 400
            o.isaretler = ''.join('-' if x is None else '1' if x == q['dogru'] else '0' for x, q in zip(c, sorular))
            o.dogru = o.isaretler.count('1')
            o.sure_sn = int((datetime.utcnow() - o.tarih).total_seconds())
            db.session.commit()
        cevaplar = [dict(soru=q['emoji'] or q['soru'], resim=q['resim'], dogru=q['dogru'], aciklama=q['not'], bildi=i == '1')
                    for q, i in zip(sorular, o.isaretler)] if s.cevap_goster else []
        return jsonify(dogru=o.dogru, toplam=len(sorular), cevaplar=cevaplar)

    def tablo(s):
        sorular = json.loads(s.sorular)
        ogr = SinifOgrenci.query.filter_by(sinif_id=s.id).all()
        ogr.sort(key=lambda o: (o.dogru is None, -(o.dogru or 0), o.sure_sn or 0))
        biten = [o for o in ogr if o.dogru is not None]
        soru_oran = [round(100 * sum(o.isaretler[i:i + 1] == '1' for o in biten) / len(biten)) if biten else None for i in range(len(sorular))]
        return dict(acik=s.acik, toplam=len(sorular), biten=len(biten), ortalama=round(sum(o.dogru for o in biten) / len(biten), 1) if biten else None,
                    ogrenciler=[dict(id=o.id, isim=o.isim, dogru=o.dogru, isaretler=o.isaretler, sure=o.sure_sn) for o in ogr],
                    sorular=[dict(soru=q['emoji'] or q['soru'], resim=q['resim'], dogru=q['dogru'], oran=r) for q, r in zip(sorular, soru_oran)])

    @app.route('/sinif/<kod>/panel')
    def sinif_panel(kod):
        s = ogretmenin(kod)
        return render_template('ozellik/sinif_panel.html', s=s, veri=tablo(s), saklama=SAKLAMA, silinme=s.tarih + timedelta(days=SAKLAMA))

    @app.route('/api/sinif/<kod>/durum')
    def sinif_durum(kod):
        return jsonify(tablo(ogretmenin(kod)))

    @app.route('/sinif/<kod>/indir')
    def sinif_indir(kod):
        s = ogretmenin(kod)
        t, cikti = tablo(s), io.StringIO()
        y = csv.writer(cikti, delimiter=';')
        guvenli = lambda x: "'" + x if x[:1] in '=+-@\t' else x          # Excel formül sanmasın
        y.writerow(['Öğrenci', 'Doğru', 'Toplam', 'Yüzde', 'Süre (sn)'] + ['Soru %d' % i for i in range(1, t['toplam'] + 1)])
        for o in t['ogrenciler']:
            if o['dogru'] is None:
                y.writerow([guvenli(o['isim']), 'bitirmedi'])
            else:
                y.writerow([guvenli(o['isim']), o['dogru'], t['toplam'], round(100 * o['dogru'] / t['toplam']), o['sure']]
                           + [{'1': 'doğru', '0': 'yanlış'}.get(i, 'boş') for i in o['isaretler']])
        y.writerow([])
        for i, q in enumerate(t['sorular'], 1):
            y.writerow(['Soru %d' % i, guvenli(q['soru']), 'Cevap: ' + q['dogru'], '' if q['oran'] is None else '%%%d bildi' % q['oran']])
        return Response('\ufeff' + cikti.getvalue(), mimetype='text/csv; charset=utf-8',
                        headers={'Content-Disposition': 'attachment; filename="sinif-%s.csv"' % s.kod})

    @app.route('/api/sinif/<kod>/ayar', methods=['POST'])
    def sinif_ayar(kod):
        s = ogretmenin(kod)
        v = request.get_json(silent=True)
        v = v if isinstance(v, dict) else {}
        if v.get('sil') is True:
            tamamen_sil([s])
        elif type(v.get('ogrenci_sil')) is int:
            SinifOgrenci.query.filter_by(sinif_id=s.id, id=v['ogrenci_sil']).delete()
        elif isinstance(v.get('acik'), bool):
            s.acik = v['acik']
        db.session.commit()
        return jsonify(tamam=True)

    return dict(kullanici_verisini_sil=lambda kid: tamamen_sil(Sinif.query.filter_by(ogretmen_id=kid).all()))
