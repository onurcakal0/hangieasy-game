"""Günlük bulmacalar: sonuç kaydı, seri (streak), rozetler, günlük sıralama ve arşiv.

app.py iki adımda bağlar:
    modelleri_tanimla(db, Kullanici)          -> db.create_all()'dan ÖNCE
    rotalari_kur(app, db, Kullanici, Oyun, limiter, ...)  -> rotalar
"""
from datetime import datetime, timedelta, timezone

from flask import jsonify, request, session, render_template, abort, g as istek

import kozmetik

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
    # --- Seri
    ('seri_3', 'Isınma Turu', '3 gün üst üste oyna', '🔥', ('Warming Up', 'Play 3 days in a row')),
    ('seri_7', 'Haftanın Yıldızı', '7 gün üst üste oyna', '⭐', ('Star of the Week', 'Play 7 days in a row')),
    ('seri_14', 'İki Hafta', '14 gün üst üste oyna', '🌙', ('Fortnight', 'Play 14 days in a row')),
    ('seri_30', 'Bağımlı', '30 gün üst üste oyna', '🏅', ('Hooked', 'Play 30 days in a row')),
    ('seri_60', 'Demir İrade', '60 gün üst üste oyna', '🛡️', ('Iron Will', 'Play 60 days in a row')),
    ('seri_100', 'Yüzler Kulübü', '100 gün üst üste oyna', '🏆', ('Century Club', 'Play 100 days in a row')),
    # --- Testler
    ('test_1', 'Merhaba Dünya', 'İlk testini bitir', '🎮', ('Hello World', 'Finish your first quiz')),
    ('test_10', 'Meraklı', '10 test bitir', '🧩', ('Curious', 'Finish 10 quizzes')),
    ('test_50', 'Quiz Kurdu', '50 test bitir', '🐛', ('Quiz Worm', 'Finish 50 quizzes')),
    ('test_200', 'Ansiklopedi', '200 test bitir', '📚', ('Encyclopedia', 'Finish 200 quizzes')),
    ('tam_1', 'Mükemmeliyetçi', 'Bir testi tam puanla bitir', '💯', ('Perfectionist', 'Get a perfect score')),
    ('tam_10', 'Hatasız Makine', '10 testi tam puanla bitir', '🤖', ('Flawless Machine', 'Get 10 perfect scores')),
    ('kasif', 'Kâşif', '5 farklı oyun türünde test bitir', '🧭', ('Explorer', 'Finish quizzes in 5 different modes')),
    ('gece', 'Gece Kuşu', 'Gece 00:00–05:00 arası test bitir', '🦉', ('Night Owl', 'Finish a quiz between 00:00 and 05:00')),
    ('erken', 'Erkenci', 'Sabah 05:00–08:00 arası test bitir', '🌅', ('Early Bird', 'Finish a quiz between 05:00 and 08:00')),
    # --- Günlük bulmacalar
    ('ilk_adim', 'İlk Adım', 'İlk günlük bulmacanı çöz', '🌱', ('First Step', 'Solve your first daily puzzle')),
    ('ilk_denemede', 'Keskin Nişancı', 'Günün futbolcusunu ya da ülkesini ilk tahminde bil', '🎯',
     ('Sharpshooter', 'Guess the daily footballer or country on the first try')),
    ('kusursuz', 'Kusursuz', 'Dörtlü Gruplar\'ı hiç hata yapmadan çöz', '💎',
     ('Flawless', 'Solve the daily groups with no mistakes')),
    ('hizli', 'Şimşek', 'Bir günlük bulmacayı 60 saniyenin altında çöz', '⚡',
     ('Lightning', 'Solve a daily puzzle in under 60 seconds')),
    ('gunluk_10', 'Müdavim', '10 günlük bulmaca çöz', '📅', ('Regular', 'Solve 10 daily puzzles')),
    ('gunluk_50', 'Efsane', '50 günlük bulmaca çöz', '👑', ('Legend', 'Solve 50 daily puzzles')),
    # --- Topluluk ve ekonomi
    ('yaratici', 'Yaratıcı', 'İlk testini oluştur', '✍️', ('Creator', 'Create your first quiz')),
    ('yapimci', 'Yapımcı', '5 test oluştur', '🎬', ('Producer', 'Create 5 quizzes')),
    ('yorumcu', 'Sohbet Ustası', 'İlk yorumunu yaz', '💬', ('Chatterbox', 'Write your first comment')),
    ('kalpli', 'Kalpli', 'Bir teste beğeni bırak', '❤️', ('Big Heart', 'Like a quiz')),
    ('populer', 'Popüler', '10 takipçiye ulaş', '🌟', ('Popular', 'Reach 10 followers')),
    ('kumbara', 'Kumbara', '1000 HE-Coin biriktir', '🪙', ('Piggy Bank', 'Save up 1000 HE-Coins')),
    ('koleksiyoncu', 'Koleksiyoncu', 'Mağazadan 3 kozmetik al', '🎨', ('Collector', 'Buy 3 cosmetics')),
]

# app.py doldurur: kullanici_id -> {sonuclar, modlar, olusturulan, yorum, begeni, takipci, coin, kozmetik}
EK_VERI = None
# lig.py doldurur: (kullanici_id, oynanan_gunler, bugun) -> dondurulmuş günler kümesi (seri dondurucu)
SERI_KORUMA = None


def _tr_gun(dt):
    """UTC kayıt zamanından Türkiye günü numarası ve saati."""
    if dt is None:
        return None, None
    tr = (dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt).astimezone(TR_SAAT)
    return (datetime(tr.year, tr.month, tr.day, tzinfo=timezone.utc)
            - datetime(1970, 1, 1, tzinfo=timezone.utc)).days, tr.hour


def kullanici_ozeti(kullanici_id, Oyun, dil='tr'):
    """Profil ve sonuç ekranı için: canlı seri, en uzun seri, son 14 gün, rozet listesi.
    Seri: günlük bulmaca ya da herhangi bir test bitirilen her gün sayılır."""
    satirlar = GunlukSonuc.query.filter_by(kullanici_id=kullanici_id).all()
    bugun = bugun_no()
    ek = {}
    if EK_VERI:
        try:
            ek = EK_VERI(kullanici_id) or {}
        except Exception as e:  # rozet verisi alınamasa da profil açılsın
            print(f"⚠️ Rozet verisi alınamadı: {e!r}")
            ek = {}
    sonuclar = ek.get('sonuclar') or []
    gunler = {s.gun_no for s in satirlar}
    saatler = []
    for s in sonuclar:
        gn, saat = _tr_gun(s.tarih)
        if gn is not None:
            gunler.add(gn)
            saatler.append(saat)
    donmus = set()
    if SERI_KORUMA:
        try:
            donmus = SERI_KORUMA(kullanici_id, gunler, bugun) or set()
        except Exception as e:  # dondurucu bozulsa da seri hesaplansın
            print(f"⚠️ Seri dondurucu uygulanamadı: {e!r}")
    mevcut, en_uzun = seri_hesapla(list(gunler | donmus), bugun)

    modlar = {}
    if satirlar:
        idler = {s.oyun_id for s in satirlar}
        modlar = {o.id: o.oyun_modu for o in Oyun.query.filter(Oyun.id.in_(idler)).all()}
    cozulen = [s for s in satirlar if s.bildi]
    kazanilan = set()
    if cozulen:
        kazanilan.add('ilk_adim')
    for esik in (3, 7, 14, 30, 60, 100):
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

    biten = len(sonuclar) + len(satirlar)
    for esik in (1, 10, 50, 200):
        if biten >= esik:
            kazanilan.add('test_%d' % esik)
    tam = sum(1 for s in sonuclar if s.birim != 'sonuc' and s.toplam and s.dogru is not None and s.dogru >= s.toplam)
    if tam >= 1:
        kazanilan.add('tam_1')
    if tam >= 10:
        kazanilan.add('tam_10')
    tum_modlar = set(ek.get('modlar') or set()) | set(modlar.values())
    if len(tum_modlar) >= 5:
        kazanilan.add('kasif')
    if any(h is not None and 0 <= h < 5 for h in saatler):
        kazanilan.add('gece')
    if any(h is not None and 5 <= h < 8 for h in saatler):
        kazanilan.add('erken')
    for anahtar, alan, esik in (('yaratici', 'olusturulan', 1), ('yapimci', 'olusturulan', 5),
                                ('yorumcu', 'yorum', 1), ('kalpli', 'begeni', 1), ('populer', 'takipci', 10),
                                ('kumbara', 'coin', 1000), ('koleksiyoncu', 'kozmetik', 3)):
        if (ek.get(alan) or 0) >= esik:
            kazanilan.add(anahtar)

    rozetler = [dict(anahtar=a, ad=en[0] if dil == 'en' else ad, aciklama=en[1] if dil == 'en' else ac,
                     emoji=e, var=a in kazanilan) for a, ad, ac, e, en in ROZETLER]
    rozetler.sort(key=lambda r: not r['var'])  # kazanılanlar önde
    son_gunler = [(bugun - i) in gunler for i in range(13, -1, -1)]
    donmus_gunler = [(bugun - i) in donmus and (bugun - i) not in gunler for i in range(13, -1, -1)]
    return dict(seri=mevcut, en_uzun=en_uzun, cozulen=len(cozulen), oynanan=len(satirlar), biten=biten,
                rozetler=rozetler, rozet_sayisi=len(kazanilan), bugun_oynadi=bugun in gunler,
                son_gunler=son_gunler, donmus_gunler=donmus_gunler)


def _siralama(oyun_id, gun, Kullanici, limit=10):
    sorgu = (GunlukSonuc.query.filter_by(oyun_id=oyun_id, gun_no=gun)
             .order_by(GunlukSonuc.skor.desc(), GunlukSonuc.sure_sn.asc(), GunlukSonuc.tarih.asc()))
    toplam = sorgu.count()
    ust = sorgu.limit(limit).all()
    kisiler = {}
    if ust:
        kisiler = {k.id: k for k in Kullanici.query.filter(Kullanici.id.in_([s.kullanici_id for s in ust])).all()}
    liste = []
    for i, s in enumerate(ust):
        k = kisiler.get(s.kullanici_id)
        liste.append(dict(sira=i + 1, isim=k.kullanici_adi if k else '?', bildi=s.bildi, deneme=s.deneme,
                          sure=s.sure_sn, **kozmetik.kimlik(k)))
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
