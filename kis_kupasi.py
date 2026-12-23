"""Kış Kupası: 1-31 Ocak 2027 (Türkiye saati) süren mevsimlik etkinlik.

Görevler oyuncunun zaten kaydedilen sonuçlarından hesaplanır; ayrı sayaç tutulmaz.
    GET  /kis-kupasi             sayfa
    POST /api/kis-kupasi/odul    {odul}
"""
from collections import Counter
from datetime import datetime

from flask import g, jsonify, render_template, request
from sqlalchemy.exc import IntegrityError

import gunluk
import kozmetik
import yuk

KOD = 'kis-2027'
BAS, SON = (datetime(2027, 1, 1) - datetime(1970, 1, 1)).days, (datetime(2027, 2, 1) - datetime(1970, 1, 1)).days    # [BAS, SON)
VITRIN_BAS = BAS - 3
GOREVLER = [
    ('isin', '🔥', 'Isınma turu', '5 farklı test bitir', 5),
    ('kasif', '🧭', 'Kar kâşifi', '5 farklı kategoriden test bitir', 5),
    ('bulmaca', '🧩', 'Buz kıran', '7 farklı gün günlük bulmaca çöz', 7),
    ('keskin', '🎯', 'Keskin nişancı', 'En az 8 soruluk bir testi hatasız bitir', 1),
    ('milyoner', '💰', 'Zirve tırmanışı', 'Milyoner yarışmasında 5 soru geç', 5),
    ('gezgin', '📍', 'Kutup gezgini', '3 kez Hangi Yer? oyna', 3),
    ('sadik', '📅', 'Ayaza dayanıklı', '10 farklı gün oyna', 10),
    ('maraton', '🏔️', 'Kış maratonu', '25 farklı test bitir', 25),
]
ODULLER = [
    ('coin', 3, '🪙', '300 HE-Coin'),
    ('unvan', 5, '❄️', 'Kış Şampiyonu ünvanı'),
    ('cerceve', 8, '🌨️', 'Kar Fırtınası çerçevesi'),
]


def durum(gun=None):
    gun = gunluk.bugun_no() if gun is None else gun
    return 'once' if gun < BAS else 'sonra' if gun >= SON else 'acik'


def modelleri_tanimla(db):
    class EtkinlikOdul(db.Model):
        __tablename__ = 'etkinlik_odul'
        __table_args__ = (db.UniqueConstraint('kullanici_id', 'etkinlik', 'odul'),)
        id = db.Column(db.Integer, primary_key=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        etkinlik = db.Column(db.String(20), nullable=False)
        odul = db.Column(db.String(20), nullable=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return EtkinlikOdul


def rotalari_kur(app, db, EtkinlikOdul, Kullanici, Oyun, OyunSonuc, MilyonerSonuc, aktif_kullanici_getir, lig_araligi, gun_utc):
    onbellek = yuk.Onbellek(60)

    def ilerleme(kid):
        a, b = gun_utc(BAS), gun_utc(SON)
        sonuclar = (OyunSonuc.query.filter(OyunSonuc.kullanici_id == kid, OyunSonuc.tarih >= a, OyunSonuc.tarih < b)
                    .with_entities(OyunSonuc.oyun_id, OyunSonuc.dogru, OyunSonuc.toplam, OyunSonuc.tarih).all())
        idler = {s.oyun_id for s in sonuclar}
        oyunlar = {o.id: o for o in Oyun.query.filter(Oyun.id.in_(idler)).with_entities(Oyun.id, Oyun.kategori, Oyun.oyun_modu).all()} if idler else {}
        gunluk_gunler = {n for (n,) in gunluk.GunlukSonuc.query.filter(
            gunluk.GunlukSonuc.kullanici_id == kid, gunluk.GunlukSonuc.gun_no >= BAS, gunluk.GunlukSonuc.gun_no < SON)
            .with_entities(gunluk.GunlukSonuc.gun_no).all()}
        mily = (MilyonerSonuc.query.filter(MilyonerSonuc.kullanici_id == kid, MilyonerSonuc.tarih >= a, MilyonerSonuc.tarih < b)
                .with_entities(MilyonerSonuc.seviye, MilyonerSonuc.tarih).all())
        gunler = {gunluk._tr_gun(s.tarih)[0] for s in sonuclar} | gunluk_gunler | {gunluk._tr_gun(m.tarih)[0] for m in mily}
        return dict(isin=len(idler), maraton=len(idler), kasif=len({o.kategori for o in oyunlar.values()}), bulmaca=len(gunluk_gunler),
                    keskin=int(any((s.toplam or 0) >= 8 and s.dogru == s.toplam for s in sonuclar)),
                    milyoner=max([m.seviye or 0 for m in mily], default=0), sadik=len(gunler),
                    gezgin=Counter(oyunlar[s.oyun_id].oyun_modu for s in sonuclar if s.oyun_id in oyunlar)['hangi_yer'])

    def gorev_listesi(kid):
        v = ilerleme(kid) if kid else {}
        return [dict(kod=k, emoji=e, ad=ad, aciklama=ac, hedef=h, n=min(v.get(k, 0), h), bitti=v.get(k, 0) >= h) for k, e, ad, ac, h in GOREVLER]

    def liderler():
        xp = lig_araligi(BAS, SON)
        sira = sorted(xp.items(), key=lambda t: (-t[1], t[0]))[:20]
        kisi = {k.id: k for k in Kullanici.query.filter(Kullanici.id.in_([i for i, _ in sira])).all()} if sira else {}
        return [dict(sira=n, isim=kisi[i].kullanici_adi, xp=x, **kozmetik.kimlik(kisi[i])) for n, (i, x) in enumerate(sira, 1) if i in kisi]

    def ms(t):
        return int((t - datetime(1970, 1, 1)).total_seconds() * 1000)

    @app.route('/kis-kupasi')
    def kis_kupasi():
        g.he_dil = 'tr'
        k, d = aktif_kullanici_getir(), durum()
        gorevler = gorev_listesi(k.id if k else None)
        alinan = {o.odul for o in EtkinlikOdul.query.filter_by(kullanici_id=k.id, etkinlik=KOD).all()} if k else set()
        biten = sum(x['bitti'] for x in gorevler)
        return render_template('ozellik/kis_kupasi.html', durum=d, girisli=k is not None, gorevler=gorevler, biten=biten,
                               oduller=[dict(kod=c, esik=n, emoji=e, ad=ad, hazir=biten >= n, alindi=c in alinan) for c, n, e, ad in ODULLER],
                               liderler=onbellek.al('lider', liderler) if d != 'once' else [], bas=ms(gun_utc(BAS)),
                               son=ms(gun_utc(SON)))

    @app.route('/api/kis-kupasi/odul', methods=['POST'])
    def kis_kupasi_odul():
        k = aktif_kullanici_getir()
        if not k:
            return jsonify(hata='Giriş yapmalısın.'), 401
        v = request.get_json(silent=True)
        kod = (v if isinstance(v, dict) else {}).get('odul')
        odul = next((o for o in ODULLER if o[0] == kod), None)
        if not odul or durum() == 'once' or sum(x['bitti'] for x in gorev_listesi(k.id)) < odul[1]:
            return jsonify(hata='Bu ödül henüz açılmadı.'), 400
        db.session.add(EtkinlikOdul(kullanici_id=k.id, etkinlik=KOD, odul=kod))
        try:
            db.session.flush()
        except IntegrityError:
            db.session.rollback()
            return jsonify(hata='Bu ödülü zaten aldın.'), 409
        if kod == 'coin':
            k.he_coin = (k.he_coin or 0) + 300
        elif kod == 'unvan':
            k.sahip_olunan_unvanlar = ','.join(dict.fromkeys(kozmetik._liste(k.sahip_olunan_unvanlar) + ['Kış Şampiyonu']))
        else:
            k.sahip_olunan_cerceveler = ','.join(dict.fromkeys(kozmetik._liste(k.sahip_olunan_cerceveler) + ['frame-kis']))
        db.session.commit()
        return jsonify(tamam=True)

    app.jinja_env.globals['kis_kupasi_durum'] = lambda: durum() if VITRIN_BAS <= gunluk.bugun_no() < SON else None
