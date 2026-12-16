"""Günlük bulmacalar: sonuç kaydı, seri (streak), rozetler, günlük sıralama ve arşiv.

app.py iki adımda bağlar:
    modelleri_tanimla(db, Kullanici)          -> db.create_all()'dan ÖNCE
    rotalari_kur(app, db, Kullanici, Oyun, limiter, ...)  -> rotalar
"""
from datetime import datetime, timedelta, timezone

from flask import jsonify, request, session, render_template, abort, g as istek

# Günlük sonuç kaydedilen modlar
GUNLUK_MODLAR = ('kariyer_yolu', 'dortlu_gruplar', 'gunun_ulkesi')
TAHMIN_MODLARI = ('kariyer_yolu', 'gunun_ulkesi')  # deneme sayısıyla puanlanan günlükler
TR_SAAT = timezone(timedelta(hours=3))

GunlukSonuc = None  # modelleri_tanimla() doldurur


def bugun_no():
    """İstemcideki heGunNo() ile aynı: Türkiye saatiyle 1970'ten beri gün sayısı."""
    simdi = datetime.now(TR_SAAT)
    return (datetime(simdi.year, simdi.month, simdi.day, tzinfo=timezone.utc)
            - datetime(1970, 1, 1, tzinfo=timezone.utc)).days


def gun_tarihi(gun):
    return (datetime(1970, 1, 1) + timedelta(days=gun)).date()


AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
AYLAR_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
            'November', 'December']


def gun_metni(gun, dil=None):
    t = gun_tarihi(gun)
    dil = dil or getattr(istek, "he_dil", "tr")
    if dil == 'en':
        return '%s %d, %d' % (AYLAR_EN[t.month - 1], t.day, t.year)
    return '%d %s %d' % (t.day, AYLAR[t.month - 1], t.year)


def modelleri_tanimla(db, Kullanici):
    global GunlukSonuc

    class GunlukSonucModel(db.Model):
        __tablename__ = 'gunluk_sonuc'
        __table_args__ = (db.UniqueConstraint('kullanici_id', 'oyun_id', 'gun_no', name='uq_gunluk_kisi_oyun_gun'),)
        id = db.Column(db.Integer, primary_key=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        oyun_id = db.Column(db.Integer, nullable=False, index=True)
        gun_no = db.Column(db.Integer, nullable=False, index=True)
        bildi = db.Column(db.Boolean, default=False)
        deneme = db.Column(db.Integer, default=0)   # kariyer: kaçıncı tahminde; dörtlü: hata sayısı
        sure_sn = db.Column(db.Integer, default=0)
        skor = db.Column(db.Integer, default=0)     # sıralama için: büyük olan önde
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    GunlukSonuc = GunlukSonucModel
    return GunlukSonucModel


# ---------------------------------------------------------------------------
# Seri ve rozetler
# ---------------------------------------------------------------------------
def seri_hesapla(gunler, bugun):
    """gunler: kullanıcının en az bir günlük bulmaca çözdüğü gün numaraları.
    Döner: (mevcut_seri, en_uzun_seri). Bugün henüz oynamadıysa dünkü seri sürüyor sayılır."""
    if not gunler:
        return 0, 0
    kume = set(gunler)
    sirali = sorted(kume)
    en_uzun = uzun = 1
    for once, sonra in zip(sirali, sirali[1:]):
        uzun = uzun + 1 if sonra == once + 1 else 1
        en_uzun = max(en_uzun, uzun)
    bas = bugun if bugun in kume else bugun - 1
    mevcut = 0
    while bas in kume:
        mevcut += 1
        bas -= 1
    return mevcut, en_uzun


ROZETLER = [
    # anahtar, ad, açıklama, emoji, (İngilizce ad, açıklama)
    ('ilk_adim', 'İlk Adım', 'İlk günlük bulmacanı çöz', '🌱', ('First Step', 'Solve your first daily puzzle')),
    ('seri_3', 'Isınma Turu', '3 gün üst üste oyna', '🔥', ('Warming Up', 'Play 3 days in a row')),
    ('seri_7', 'Haftanın Yıldızı', '7 gün üst üste oyna', '⭐', ('Star of the Week', 'Play 7 days in a row')),
    ('seri_30', 'Bağımlı', '30 gün üst üste oyna', '🏅', ('Hooked', 'Play 30 days in a row')),
    ('ilk_denemede', 'Keskin Nişancı', 'Günün futbolcusunu ya da ülkesini ilk tahminde bil', '🎯',
     ('Sharpshooter', 'Guess the daily footballer or country on the first try')),
    ('kusursuz', 'Kusursuz', 'Dörtlü Gruplar\'ı hiç hata yapmadan çöz', '💎',
     ('Flawless', 'Solve the daily groups with no mistakes')),
    ('hizli', 'Şimşek', 'Bir günlük bulmacayı 60 saniyenin altında çöz', '⚡',
     ('Lightning', 'Solve a daily puzzle in under 60 seconds')),
    ('gunluk_10', 'Müdavim', '10 günlük bulmaca çöz', '📅', ('Regular', 'Solve 10 daily puzzles')),
    ('gunluk_50', 'Efsane', '50 günlük bulmaca çöz', '👑', ('Legend', 'Solve 50 daily puzzles')),
]


def kullanici_ozeti(kullanici_id, Oyun, dil='tr'):
    """Profil ve sonuç ekranı için: seri, en uzun seri, rozet listesi."""
    satirlar = GunlukSonuc.query.filter_by(kullanici_id=kullanici_id).all()
    bugun = bugun_no()
    mevcut, en_uzun = seri_hesapla([s.gun_no for s in satirlar], bugun)
    modlar = {}
    if satirlar:
        idler = {s.oyun_id for s in satirlar}
        modlar = {o.id: o.oyun_modu for o in Oyun.query.filter(Oyun.id.in_(idler)).all()}
    cozulen = [s for s in satirlar if s.bildi]
    kazanilan = set()
    if cozulen:
        kazanilan.add('ilk_adim')
    for esik in (3, 7, 30):
        if en_uzun >= esik:
            kazanilan.add('seri_%d' % esik)
    for s in cozulen:
        mod = modlar.get(s.oyun_id)
        if mod in TAHMIN_MODLARI and s.deneme == 1:
            kazanilan.add('ilk_denemede')
        if mod == 'dortlu_gruplar' and s.deneme == 0:
            kazanilan.add('kusursuz')
        if 0 < (s.sure_sn or 0) < 60:
            kazanilan.add('hizli')
    if len(cozulen) >= 10:
        kazanilan.add('gunluk_10')
    if len(cozulen) >= 50:
        kazanilan.add('gunluk_50')
    rozetler = [dict(anahtar=a, ad=en[0] if dil == 'en' else ad, aciklama=en[1] if dil == 'en' else ac,
                     emoji=e, var=a in kazanilan) for a, ad, ac, e, en in ROZETLER]
    return dict(seri=mevcut, en_uzun=en_uzun, cozulen=len(cozulen), oynanan=len(satirlar),
                rozetler=rozetler, rozet_sayisi=len(kazanilan), bugun_oynadi=any(s.gun_no == bugun for s in satirlar))


def _siralama(oyun_id, gun, Kullanici, limit=10):
    sorgu = (GunlukSonuc.query.filter_by(oyun_id=oyun_id, gun_no=gun)
             .order_by(GunlukSonuc.skor.desc(), GunlukSonuc.sure_sn.asc(), GunlukSonuc.tarih.asc()))
    toplam = sorgu.count()
    ust = sorgu.limit(limit).all()
    isimler = {}
    if ust:
        isimler = {k.id: k.kullanici_adi for k in
                   Kullanici.query.filter(Kullanici.id.in_([s.kullanici_id for s in ust])).all()}
    liste = [dict(sira=i + 1, isim=isimler.get(s.kullanici_id, '?'), bildi=s.bildi, deneme=s.deneme,
                  sure=s.sure_sn) for i, s in enumerate(ust)]
    return liste, toplam


def _sira_bul(oyun_id, gun, kayit):
    if not kayit:
        return None
    from sqlalchemy import or_, and_
    onde = GunlukSonuc.query.filter(
        GunlukSonuc.oyun_id == oyun_id, GunlukSonuc.gun_no == gun,
        or_(GunlukSonuc.skor > kayit.skor,
            and_(GunlukSonuc.skor == kayit.skor, GunlukSonuc.sure_sn < kayit.sure_sn))).count()
    return onde + 1


# ---------------------------------------------------------------------------
# Rotalar
# ---------------------------------------------------------------------------
def rotalari_kur(app, db, Kullanici, Oyun, limiter, oyun_icerigi):
    app.jinja_env.globals['gunluk_tarih'] = gun_metni

    def aktif_kullanici():
        kadi = session.get('kullanici_adi')
        if not kadi or kadi.startswith('Misafir_'):
            return None
        return Kullanici.query.filter_by(kullanici_adi=kadi).first()

    @app.route('/api/gunluk-sonuc', methods=['POST'])
    @limiter.limit("60 per hour")
    def gunluk_sonuc_kaydet():
        veri = request.get_json(silent=True) or {}
        try:
            oyun_id = int(veri.get('oyun_id'))
            gun = int(veri.get('gun'))
            deneme = max(0, min(int(veri.get('deneme', 0)), 20))
            sure = max(0, min(int(veri.get('sure', 0)), 24 * 3600))
            bildi = bool(veri.get('bildi'))
        except (TypeError, ValueError):
            return jsonify(hata='Geçersiz veri'), 400
        oyun = Oyun.query.get(oyun_id)
        if not oyun or oyun.oyun_modu not in GUNLUK_MODLAR:
            return jsonify(hata='Günlük bulmaca değil'), 400
        if gun != bugun_no():
            return jsonify(hata='Yalnızca bugünün bulmacası sıralamaya girer'), 400
        kullanici = aktif_kullanici()
        if not kullanici:
            return jsonify(misafir=True)

        # Skor: bilenler önde; kariyerde az deneme, dörtlüde az hata daha iyi
        if oyun.oyun_modu in TAHMIN_MODLARI:
            skor = (100 - deneme * 10) if bildi else 0
        else:
            skor = (100 - deneme * 15) if bildi else max(0, 4 - deneme)  # kaybedende: bulduğu grup sayısı
        kayit = GunlukSonuc.query.filter_by(kullanici_id=kullanici.id, oyun_id=oyun_id, gun_no=gun).first()
        yeni = kayit is None
        dil = oyun.dil or 'tr'
        once = kullanici_ozeti(kullanici.id, Oyun, dil) if yeni else None
        if yeni:  # ilk sonuç geçerli; tekrar gönderim sıralamayı değiştirmez
            kayit = GunlukSonuc(kullanici_id=kullanici.id, oyun_id=oyun_id, gun_no=gun, bildi=bildi,
                                deneme=deneme, sure_sn=sure, skor=skor)
            db.session.add(kayit)
            db.session.commit()
        ozet = kullanici_ozeti(kullanici.id, Oyun, dil)
        yeni_rozetler = []
        if once:
            eski = {r['anahtar'] for r in once['rozetler'] if r['var']}
            yeni_rozetler = [r for r in ozet['rozetler'] if r['var'] and r['anahtar'] not in eski]
        liste, toplam = _siralama(oyun_id, gun, Kullanici)
        return jsonify(seri=ozet['seri'], en_uzun=ozet['en_uzun'], yeni_rozetler=yeni_rozetler,
                       sira=_sira_bul(oyun_id, gun, kayit), toplam=toplam, liste=liste)

    @app.route('/api/gunluk-siralama/<int:oyun_id>')
    def gunluk_siralama(oyun_id):
        gun = request.args.get('gun', type=int) or bugun_no()
        liste, toplam = _siralama(oyun_id, gun, Kullanici)
        kullanici = aktif_kullanici()
        benim = seri = en_uzun = None
        if kullanici:
            kayit = GunlukSonuc.query.filter_by(kullanici_id=kullanici.id, oyun_id=oyun_id, gun_no=gun).first()
            benim = _sira_bul(oyun_id, gun, kayit)
            ozet = kullanici_ozeti(kullanici.id, Oyun)
            seri, en_uzun = ozet['seri'], ozet['en_uzun']
        return jsonify(liste=liste, toplam=toplam, sira=benim, seri=seri, en_uzun=en_uzun)

    @app.route('/gunluk/<int:oyun_id>/arsiv')
    def gunluk_arsiv(oyun_id):
        oyun = Oyun.query.get_or_404(oyun_id)
        if oyun.oyun_modu not in GUNLUK_MODLAR:
            abort(404)
        istek.he_dil = oyun.dil or 'tr'
        icerik = oyun_icerigi(oyun)
        adet = len(icerik.get('bulmacalar') or [])
        if adet < 2:
            abort(404)
        bugun = bugun_no()
        # Bulmacalar döngüsel: son (adet-1) gün, her bulmacayı bir kez listeler
        gunler = [dict(gun=g, no=g % 1000) for g in range(bugun - 1, bugun - adet, -1)]
        katilim = {}
        if gunler:
            from sqlalchemy import func
            katilim = dict(db.session.query(GunlukSonuc.gun_no, func.count(GunlukSonuc.id))
                           .filter(GunlukSonuc.oyun_id == oyun_id, GunlukSonuc.gun_no.in_([g['gun'] for g in gunler]))
                           .group_by(GunlukSonuc.gun_no).all())
        for g in gunler:
            g['katilim'] = katilim.get(g['gun'], 0)
        return render_template('modlar/arsiv.html', oyun=oyun, gunler=gunler, bugun=bugun)

    def arsiv_gunu(oyun):
        """/oyun/<id>?gun=N ile oynanan geçmiş gün; geçersizse None (bugün oynanır)."""
        if oyun.oyun_modu not in GUNLUK_MODLAR:
            return None
        gun = request.args.get('gun', type=int)
        adet = len(oyun_icerigi(oyun).get('bulmacalar') or [])
        bugun = bugun_no()
        if gun is None or adet < 2 or not (bugun - adet < gun < bugun):
            return None
        return gun

    return dict(arsiv_gunu=arsiv_gunu, aktif_kullanici=aktif_kullanici,
                kullanici_ozeti=lambda kid: kullanici_ozeti(kid, Oyun))
