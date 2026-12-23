"""Haftalık lig ve seri dondurucu.

Haftalık lig
    Her hafta (Pazartesi 00:00 – Pazar 23:59, Türkiye saati) oynadıkça XP toplanır.
    Herkes kendi ligindeki oyuncularla yarışır: Bronz → Gümüş → Altın → Safir → Elmas.
    Hafta bitince her ligin üst sırası bir üst lige çıkar, alt sırası düşer, ilk 3 HE-Coin kazanır.
    Hafta kapanışı ilk istekte (tembel) bir kez işlenir; lig_hafta tablosundaki kayıt tekrarı önler.

    XP kaynakları (gün başına en fazla GUNLUK_XP_SINIRI):
        test bitirme   : 10 + doğru sayısı (en fazla 20)   — aynı test aynı gün bir kez sayılır
        günlük bulmaca : 20, bilindiyse +10
        milyoner       : 5 + 2 × geçilen soru

Seri dondurucu
    Mağazadan alınır (en fazla DONDURUCU_SINIR adet). Oynanmayan gün seriyi bozacakken kendiliğinden
    kullanılır ve o gün "dondurulmuş" sayılır. Satın alınmadan önce kaçırılan günleri kurtarmaz.

    GET  /lig                 lig sayfası
    POST /api/lig/goruldu     hafta sonucu penceresini kapat
"""
from datetime import datetime, timedelta, timezone

from flask import g, jsonify, render_template, request

import gunluk
import kozmetik

TR_SAAT = timezone(timedelta(hours=3))
LIGLER = {
    1: ('Bronz', '🥉', '#d08a54'),
    2: ('Gümüş', '🥈', '#c9d3e6'),
    3: ('Altın', '🥇', '#ffcf5a'),
    4: ('Safir', '💠', '#3de0ff'),
    5: ('Elmas', '💎', '#c58cff'),
}
EN_UST = max(LIGLER)
ODULLER = [300, 200, 100]          # hafta sonu ilk 3'e, lig numarasıyla çarpılır
GUNLUK_XP_SINIRI = 250
DONDURUCU_SINIR = 2
DONDURUCU_FIYAT = 400
DONDURUCU_URUN = ('seri_dondurucu', 'guclendirici')


# ---------------------------------------------------------------------------
# Hafta hesapları (gun: gunluk.bugun_no() ile aynı Türkiye günü numarası)
# ---------------------------------------------------------------------------
def hafta_no(gun=None):
    """1970-01-01 Perşembe; Pazartesi başlayan hafta numarası."""
    gun = gunluk.bugun_no() if gun is None else gun
    return (gun - 4) // 7


def hafta_gunleri(hafta):
    bas = hafta * 7 + 4
    return bas, bas + 7          # [bas, son)


def gun_utc(gun):
    """Türkiye günü başlangıcının UTC zamanı (naive)."""
    return datetime(1970, 1, 1) + timedelta(days=gun) - timedelta(hours=3)


def kalan_saniye():
    _, son = hafta_gunleri(hafta_no())
    return max(0, int((gun_utc(son) - datetime.utcnow()).total_seconds()))


def yukselen_sayisi(n):
    return min(10, max(1, n // 3)) if n else 0


def dusen_sayisi(n):
    return min(5, n // 5)


def modelleri_tanimla(db):
    class LigUye(db.Model):
        __tablename__ = 'lig_uye'
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), primary_key=True)
        lig = db.Column(db.Integer, default=1, nullable=False)
        dondurucu = db.Column(db.Integer, default=0, nullable=False)
        dondurucu_gun = db.Column(db.Integer, nullable=True)     # son satın alma günü
        donmus_gunler = db.Column(db.Text, default='')           # "20400,20401"

    class LigHafta(db.Model):
        __tablename__ = 'lig_hafta'
        hafta = db.Column(db.Integer, primary_key=True)
        islendi = db.Column(db.DateTime, default=datetime.utcnow)

    class LigSonuc(db.Model):
        __tablename__ = 'lig_sonuc'
        id = db.Column(db.Integer, primary_key=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        hafta = db.Column(db.Integer, nullable=False, index=True)
        eski_lig = db.Column(db.Integer, nullable=False)
        yeni_lig = db.Column(db.Integer, nullable=False)
        sira = db.Column(db.Integer, nullable=True)
        xp = db.Column(db.Integer, default=0)
        coin = db.Column(db.Integer, default=0)
        goruldu = db.Column(db.Boolean, default=False)

    return LigUye, LigHafta, LigSonuc


def _donmus(uye):
    try:
        return {int(x) for x in (uye.donmus_gunler or '').split(',') if x.strip()}
    except ValueError:
        return set()


def rotalari_kur(app, db, Kullanici, OyunSonuc, MilyonerSonuc, LigUye, LigHafta, LigSonuc, aktif_kullanici_getir):

    # ------------------------------------------------------------------ XP
    def haftalik_xp(hafta):
        """{kullanici_id: xp} — o haftanın etkinliğinden hesaplanır."""
        return aralik_xp(*hafta_gunleri(hafta))

    def aralik_xp(bas, son):
        """[bas, son) günleri arasındaki XP (Kış Kupası da kullanır)."""
        bas_utc, son_utc = gun_utc(bas), gun_utc(son)
        gunluk_xp = {}       # (kid, gun) -> xp

        def ekle(kid, gun, xp):
            if kid:
                gunluk_xp[(kid, gun)] = gunluk_xp.get((kid, gun), 0) + xp

        sayilan = set()
        for s in (OyunSonuc.query.with_entities(OyunSonuc.kullanici_id, OyunSonuc.oyun_id, OyunSonuc.dogru, OyunSonuc.tarih)
                  .filter(OyunSonuc.kullanici_id.isnot(None), OyunSonuc.tarih >= bas_utc, OyunSonuc.tarih < son_utc).all()):
            gun, _ = gunluk._tr_gun(s.tarih)
            if (s.kullanici_id, s.oyun_id, gun) in sayilan:
                continue
            sayilan.add((s.kullanici_id, s.oyun_id, gun))
            ekle(s.kullanici_id, gun, 10 + min(max(s.dogru or 0, 0), 20))
        G = gunluk.GunlukSonuc
        for s in (G.query.with_entities(G.kullanici_id, G.gun_no, G.bildi)
                  .filter(G.gun_no >= bas, G.gun_no < son).all()):
            ekle(s.kullanici_id, s.gun_no, 30 if s.bildi else 20)
        for s in (MilyonerSonuc.query.with_entities(MilyonerSonuc.kullanici_id, MilyonerSonuc.seviye, MilyonerSonuc.tarih)
                  .filter(MilyonerSonuc.kullanici_id.isnot(None), MilyonerSonuc.tarih >= bas_utc,
                          MilyonerSonuc.tarih < son_utc).all()):
            gun, _ = gunluk._tr_gun(s.tarih)
            ekle(s.kullanici_id, gun, 5 + 2 * (s.seviye or 0))
        toplam = {}
        for (kid, _), xp in gunluk_xp.items():
            toplam[kid] = toplam.get(kid, 0) + min(xp, GUNLUK_XP_SINIRI)
        return toplam

    def ligler(idler):
        if not idler:
            return {}
        return {u.kullanici_id: u.lig for u in LigUye.query.filter(LigUye.kullanici_id.in_(list(idler))).all()}

    def siralama(xp, lig_map, lig_no):
        """Bir ligin bu haftaki sırası: [(kid, xp)] çoktan aza (eşitlikte önce kayıtlı olan önde)."""
        uyeler = [(kid, x) for kid, x in xp.items() if x > 0 and lig_map.get(kid, 1) == lig_no]
        return sorted(uyeler, key=lambda t: (-t[1], t[0]))

    def uye_getir(kid, olustur=True):
        u = db.session.get(LigUye, kid)
        if not u and olustur:
            u = LigUye(kullanici_id=kid, lig=1, dondurucu=0, donmus_gunler='')
            db.session.add(u)
        return u

    # ------------------------------------------------------------------ hafta kapanışı
    def hafta_kapat():
        """Biten son haftayı bir kez işler: terfi, düşme, ödül. Yeni hafta ilk istekte çağrılır."""
        onceki = hafta_no() - 1
        if db.session.get(LigHafta, onceki):
            return
        try:
            db.session.add(LigHafta(hafta=onceki))
            db.session.flush()
        except Exception:
            db.session.rollback()
            return
        try:
            xp = haftalik_xp(onceki)
            tum_uyeler = {u.kullanici_id: u for u in LigUye.query.all()}
            lig_map = {kid: u.lig for kid, u in tum_uyeler.items()}
            for lig_no in LIGLER:
                sira = siralama(xp, lig_map, lig_no)
                n = len(sira)
                yuk, dus = (yukselen_sayisi(n) if lig_no < EN_UST else 0), (dusen_sayisi(n) if lig_no > 1 else 0)
                for i, (kid, x) in enumerate(sira, 1):
                    yeni = lig_no + 1 if i <= yuk else (lig_no - 1 if i > n - dus else lig_no)
                    coin = ODULLER[i - 1] * lig_no if i <= len(ODULLER) else 0
                    if coin:
                        k = db.session.get(Kullanici, kid)
                        if k:
                            k.he_coin = (k.he_coin or 0) + coin
                    u = tum_uyeler.get(kid) or uye_getir(kid)
                    u.lig = yeni
                    db.session.add(LigSonuc(kullanici_id=kid, hafta=onceki, eski_lig=lig_no, yeni_lig=yeni,
                                            sira=i, xp=x, coin=coin))
            # Hiç oynamayanlar bir lig aşağı (Bronz hariç)
            for kid, u in tum_uyeler.items():
                if xp.get(kid, 0) <= 0 and u.lig > 1:
                    db.session.add(LigSonuc(kullanici_id=kid, hafta=onceki, eski_lig=u.lig, yeni_lig=u.lig - 1, xp=0))
                    u.lig -= 1
            db.session.commit()
            print(f"🏆 Lig haftası {onceki} kapandı.")
        except Exception as e:
            db.session.rollback()
            print(f"⚠️ Lig haftası kapatılamadı: {e!r}")

    # ------------------------------------------------------------------ seri dondurucu
    def seri_koruma(kid, gunler, bugun):
        """Kaçan günler seriyi bozacaksa elde dondurucu varsa kullanır. Döner: dondurulmuş günler kümesi."""
        u = db.session.get(LigUye, kid)
        if not u:
            return set()
        donmus = _donmus(u)
        tum = set(gunler) | donmus
        if not u.dondurucu or bugun in tum or (bugun - 1) in tum:
            return donmus
        bosluk, gun = [], bugun - 1
        while gun not in tum and len(bosluk) <= DONDURUCU_SINIR:
            bosluk.append(gun)
            gun -= 1
        if gun not in tum or len(bosluk) > u.dondurucu:        # seri yok ya da dondurucu yetmiyor
            return donmus
        if u.dondurucu_gun is not None and min(bosluk) < u.dondurucu_gun:   # satın almadan önce kaçmış
            return donmus
        donmus |= set(bosluk)
        u.dondurucu -= len(bosluk)
        u.donmus_gunler = ','.join(str(x) for x in sorted(d for d in donmus if d > bugun - 400))
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            return donmus - set(bosluk)
        return donmus

    def dondurucu_ekle(kullanici):
        """Satın alma: (tamam, mesaj). Commit satın alan rota tarafından yapılır."""
        u = uye_getir(kullanici.id)
        if (u.dondurucu or 0) >= DONDURUCU_SINIR:
            return False, 'En fazla %d seri dondurucu taşıyabilirsin.' % DONDURUCU_SINIR
        u.dondurucu = (u.dondurucu or 0) + 1
        u.dondurucu_gun = gunluk.bugun_no()
        return True, ''

    def durum(kid):
        """Şablonlar için: {'lig', 'ad', 'emoji', 'renk', 'dondurucu'}"""
        u = db.session.get(LigUye, kid) if kid else None
        lig_no = u.lig if u else 1
        ad, emoji, renk = LIGLER.get(lig_no, LIGLER[1])
        return dict(lig=lig_no, ad=ad, emoji=emoji, renk=renk, dondurucu=(u.dondurucu if u else 0) or 0,
                    sinir=DONDURUCU_SINIR, fiyat=DONDURUCU_FIYAT)

    gunluk.SERI_KORUMA = seri_koruma
    app.jinja_env.globals['lig_durum'] = durum
    app.jinja_env.globals['LIGLER'] = LIGLER

    # ------------------------------------------------------------------ rotalar
    @app.route('/lig')
    def lig_sayfasi():
        g.he_dil = 'tr'
        hafta_kapat()
        k = aktif_kullanici_getir()
        hafta = hafta_no()
        benim = durum(k.id) if k else durum(None)
        lig_no = benim['lig']
        xp = haftalik_xp(hafta)
        lig_map = ligler(set(xp) | ({k.id} if k else set()))
        sira = siralama(xp, lig_map, lig_no)
        if k and not any(kid == k.id for kid, _ in sira):
            sira.append((k.id, 0))
        n = len([1 for _, x in sira if x > 0])
        kisiler = {u.id: u for u in Kullanici.query.filter(Kullanici.id.in_([kid for kid, _ in sira])).all()} if sira else {}
        liste = []
        for i, (kid, x) in enumerate(sira, 1):
            u = kisiler.get(kid)
            if not u:
                continue
            liste.append(dict(sira=i, isim=u.kullanici_adi, xp=x, ben=bool(k and kid == k.id), **kozmetik.kimlik(u)))
        sonuc = None
        if k:
            sonuc = (LigSonuc.query.filter_by(kullanici_id=k.id, goruldu=False)
                     .order_by(LigSonuc.hafta.desc()).first())
        return render_template('lig.html', liste=liste, benim=benim, lig_no=lig_no, ligler=LIGLER,
                               yukselen=yukselen_sayisi(n) if lig_no < EN_UST else 0,
                               dusen=dusen_sayisi(n) if lig_no > 1 else 0, aktif=n,
                               kalan=kalan_saniye(), girisli=k is not None, sonuc=sonuc,
                               benim_xp=xp.get(k.id, 0) if k else 0, oduller=ODULLER,
                               gunluk_sinir=GUNLUK_XP_SINIRI, seo_aciklama_hazir=True)

    @app.route('/api/lig/goruldu', methods=['POST'])
    def lig_goruldu():
        k = aktif_kullanici_getir()
        if k:
            LigSonuc.query.filter_by(kullanici_id=k.id, goruldu=False).update({'goruldu': True})
            db.session.commit()
        return jsonify(tamam=True)

    return dict(dondurucu_ekle=dondurucu_ekle, durum=durum, hafta_kapat=hafta_kapat, haftalik_xp=haftalik_xp, aralik_xp=aralik_xp)
