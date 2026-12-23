"""Soruları sunucunun verdiği ve puanladığı tek kişilik oyunlar. Cevap tarayıcıya ancak soru bitince gider.

    global   Günün Global Oyunu: herkese aynı 5 bulanık fotoğraf, günde bir hak
    allin    All-In: konuyu ve zorluğu gör, puanını yatır
    rank     Rank: aynı seviyeden bir oyuncunun kayıtlı maçına karşı 7 soru; Elo, haftalık sezon, ülke ligi

Sorular ingilizce_testler.IKI_DILLI havuzundan gelir; herkes kendi dilinde aynı soruyu görür.

    POST /api/kosu/basla  {tur, dil, isim}
    POST /api/kosu/soru   {k, oran?}      sorunun süresini başlatır (tekrar istenirse süre baştan başlamaz)
    POST /api/kosu/cevap  {k, secim}      secim: şık numarası ya da null
    POST /api/kosu/isim   {k, isim}       misafirin sıralamadaki adı
"""
import hashlib
import json
import random
import re
import secrets
import time
from datetime import datetime, timedelta

from flask import g, jsonify, redirect, render_template, request, session
from sqlalchemy import and_, func, or_
from sqlalchemy.exc import IntegrityError

import adlar
import gunluk
import kozmetik
import lig
import yuk
from ingilizce_testler import IKI_DILLI

TURLER = {
    'global': dict(soru=5, sure=15),
    'allin': dict(soru=10, sure=15),
    'rank': dict(soru=7, sure=12),
}
GECIKME_PAYI = 2500        # ms: ağ gecikmesi yüzünden son anda verilen cevap yanmasın
ALLIN_BAS = 1000
ALLIN_ORAN = (25, 50, 100)
YUZDE_ALT_SINIR = 10
ELO_BAS, ELO_TABAN, ELO_K, ELO_K_BOT = 1000, 800, 32, 16
KADEMELER = [      # alt sınır, kod, TR, EN, emoji, hafta sonu ödülü
    (1600, 'efsane', 'Efsane', 'Legend', '👑', 600),
    (1450, 'elmas', 'Elmas', 'Diamond', '💎', 400),
    (1300, 'platin', 'Platin', 'Platinum', '💠', 250),
    (1200, 'altin', 'Altın', 'Gold', '🥇', 150),
    (1100, 'gumus', 'Gümüş', 'Silver', '🥈', 80),
    (0, 'bronz', 'Bronz', 'Bronze', '🥉', 0),
]
ZORLUK = {1: ('Kolay', 'Easy'), 2: ('Orta', 'Medium'), 3: ('Zor', 'Hard')}
# Yeterli cevap birikene kadar testin genel zorluğu
KOLAY = {'Fotoğraftaki Spor Dalı Hangisi?', 'Bu Masa Oyununun Adı Ne?', 'Filmlerin Efsane Arabaları', 'Bu Hayvan Hangi Filmin Yıldızı?',
         'Yakından Çekim: Bu Ne?', 'Bu Ünlü Yapı Hangi Ülkede?', 'Bu Şehir Hangisi? Silüetinden Tanı', 'Bu Gök Cismi Hangisi?'}
ZOR = {'Bu Olimpiyat Stadyumu Hangi Şehirde?', 'Bu Hangi El Konsolu ya da Oyun Kolu?', 'Bu Dizi Nerede Çekildi?', 'Bu Doğa Harikası Hangi Ülkede?',
       'Bu Film Nerede Çekildi?', 'Bu Element Hangisi? Gerçek Örnekler', 'Film Setindeki Bu Alet Nedir?', 'Laboratuvar Malzemelerini Tanı'}


def _anahtar(s):
    return hashlib.sha1((s['test'] + '|' + s['resim']).encode()).hexdigest()[:10]


HAVUZ = {_anahtar(s): s for s in IKI_DILLI}
TESTLER = {}
for _k, _s in HAVUZ.items():
    TESTLER.setdefault(_s['test'], []).append(_k)


def kademe(elo):
    return next(k for k in KADEMELER if elo >= k[0])


def soru_metni(anahtar, dil, tohum):
    """Sorunun oyuncuya giden hâli (cevapsız) ve doğru şıkkın sırası. Şık düzeni tohuma bağlıdır."""
    s = HAVUZ[anahtar]
    m = s['en' if dil == 'en' else 'tr']
    sira = list(range(len(m['secenekler'])))
    random.Random('%s-%s' % (tohum, anahtar)).shuffle(sira)
    siklar = [m['secenekler'][i] for i in sira]
    return dict(soru=m['soru'], resim=s['resim'], secenekler=siklar), siklar.index(m['dogru'])


def cevap_metni(anahtar, dil):
    m = HAVUZ[anahtar]['en' if dil == 'en' else 'tr']
    return {'aciklama': m.get('not', ''), 'cevap': m['dogru'], 'kredi': m.get('kredi', ''), 'lisans': m.get('lisans', ''), 'kaynak': m.get('kaynak', '')}


def konu(anahtar, dil):
    return HAVUZ[anahtar]['kategori_en' if dil == 'en' else 'kategori']


def gunun_sorulari(gun, tohum='global', n=5):
    """O gün herkese çıkan sorular. Havuzun tamamı bitmeden soru tekrarlanmaz; bir günün soruları ayrı testlerdendir."""
    tur, i = divmod(gun, len(HAVUZ) // n)
    rast = random.Random('%s-%d' % (tohum, tur))
    testler = rast.sample(sorted(TESTLER), len(TESTLER))
    gruplar = {t: rast.sample(sorted(TESTLER[t]), len(TESTLER[t])) for t in testler}
    sirali = [gruplar[t][k] for k in range(max(map(len, gruplar.values()))) for t in testler if k < len(gruplar[t])]
    return sirali[i * n:(i + 1) * n]


def hiz_puani(dogru, ms, sure):
    return 100 + round(100 * max(0, 1 - ms / (sure * 1000))) if dogru else 0


def ulke_kodu():
    """Cloudflare'in bildirdiği ülke; bilinmiyorsa None."""
    k = (request.headers.get('CF-IPCountry') or '').upper()
    return k if re.fullmatch('[A-Z]{2}', k) and k != 'XX' else None


def modelleri_tanimla(db):
    class Kosu(db.Model):
        __tablename__ = 'oyun_kosu'
        id = db.Column(db.Integer, primary_key=True)
        kod = db.Column(db.String(24), unique=True, nullable=False)
        tur = db.Column(db.String(10), nullable=False, index=True)
        gun = db.Column(db.Integer, nullable=False, index=True)              # Türkiye günü
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), index=True)
        isim = db.Column(db.String(24))                                      # misafirin yazdığı ad
        ulke = db.Column(db.String(2))
        veri = db.Column(db.Text, nullable=False)
        puan = db.Column(db.Integer, nullable=False, default=0)
        sure_ms = db.Column(db.Integer, nullable=False, default=0)
        elo = db.Column(db.Integer)                                          # rank: maça girerkenki puan
        bitti = db.Column(db.Boolean, nullable=False, default=False, index=True)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    class SoruOran(db.Model):
        __tablename__ = 'soru_oran'
        anahtar = db.Column(db.String(12), primary_key=True)
        dogru = db.Column(db.Integer, nullable=False, default=0)
        toplam = db.Column(db.Integer, nullable=False, default=0)

    class RankPuan(db.Model):
        __tablename__ = 'rank_puan'
        __table_args__ = (db.UniqueConstraint('kullanici_id', 'hafta'),)
        id = db.Column(db.Integer, primary_key=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, index=True)
        hafta = db.Column(db.Integer, nullable=False, index=True)
        elo = db.Column(db.Integer, nullable=False, default=ELO_BAS)
        mac = db.Column(db.Integer, nullable=False, default=0)
        galibiyet = db.Column(db.Integer, nullable=False, default=0)
        ulke = db.Column(db.String(2))
        odul = db.Column(db.Boolean, nullable=False, default=False)
    return Kosu, SoruOran, RankPuan


def rotalari_kur(app, db, limiter, Kosu, SoruOran, RankPuan, Kullanici, aktif_kullanici_getir, site):
    onbellek = yuk.Onbellek(20)
    simdi_ms = lambda: int(time.time() * 1000)

    def dil_ayarla():
        g.he_dil = 'en' if request.path.startswith('/en/') else 'tr'
        return g.he_dil

    def T(tr, en):
        return en if '/en/' in (request.referrer or '') or istek().get('dil') == 'en' else tr

    def isim_temizle(x):
        return adlar.temizle(x, 20)

    # --- zorluk ---------------------------------------------------------------
    def oranlar():
        return onbellek.al('oran', lambda: {s.anahtar: s.dogru / s.toplam for s in SoruOran.query.filter(SoruOran.toplam >= 20).all()})

    def zorluk(anahtar):
        o = oranlar().get(anahtar)
        if o is not None:
            return 1 if o >= .7 else 3 if o < .45 else 2
        t = HAVUZ[anahtar]['test']
        return 1 if t in KOLAY else 3 if t in ZOR else 2

    def oran_yaz(anahtar, dogru):
        """Commit'i çağıran yapar."""
        n = SoruOran.query.filter_by(anahtar=anahtar).update({SoruOran.dogru: SoruOran.dogru + int(dogru), SoruOran.toplam: SoruOran.toplam + 1})
        if not n:
            try:
                with db.session.begin_nested():
                    db.session.add(SoruOran(anahtar=anahtar, dogru=int(dogru), toplam=1))
            except IntegrityError:
                pass

    # --- sıralama -------------------------------------------------------------
    def onde(k):
        return or_(Kosu.puan > k.puan, and_(Kosu.puan == k.puan, Kosu.sure_ms < k.sure_ms))

    def gunluk_q(tur, gun):
        return Kosu.query.filter_by(tur=tur, gun=gun, bitti=True)

    def yer(k):
        """Oyuncunun o günkü yeri; yüzde yalnızca yeterli oyuncu varsa verilir."""
        q = gunluk_q(k.tur, k.gun)
        n, sira = q.count(), q.filter(onde(k)).count() + 1
        v = dict(sira=sira, n=n)
        if n >= YUZDE_ALT_SINIR:
            v['gecti'] = min(99, round(100 * q.filter(or_(Kosu.puan < k.puan, and_(Kosu.puan == k.puan, Kosu.sure_ms > k.sure_ms))).count() / (n - 1)))
            v['hizli'] = min(99, round(100 * q.filter(Kosu.sure_ms > k.sure_ms).count() / (n - 1)))
        if k.ulke:
            q = q.filter_by(ulke=k.ulke)
            v.update(ulke=k.ulke, ulke_sira=q.filter(onde(k)).count() + 1, ulke_n=q.count())
        return v

    def tablo(tur, gun, dil):
        """Günün ilk 20'si. Üyenin yalnızca en iyi sonucu görünür."""
        def uret():
            satirlar, gorulen = [], set()
            q = gunluk_q(tur, gun).filter(or_(Kosu.kullanici_id.isnot(None), Kosu.isim.isnot(None)), Kosu.puan > 0)
            kosular = q.order_by(Kosu.puan.desc(), Kosu.sure_ms, Kosu.id).limit(120).all()
            kisi = {k.id: k for k in Kullanici.query.filter(Kullanici.id.in_({k.kullanici_id for k in kosular if k.kullanici_id})).all()} if kosular else {}
            for k in kosular:
                u = kisi.get(k.kullanici_id)
                anahtar = ('u', k.kullanici_id) if u else ('m', k.id)
                if anahtar in gorulen or (k.kullanici_id and not u):
                    continue
                gorulen.add(anahtar)
                satirlar.append(dict(id=k.id, isim=u.kullanici_adi if u else k.isim, uye=bool(u), ulke=k.ulke, puan=k.puan,
                                     sure=round(k.sure_ms / 1000, 1), **kozmetik.kimlik(u)))
                if len(satirlar) == 20:
                    break
            return satirlar
        return onbellek.al('tablo-%s-%d' % (tur, gun), uret)

    # --- koşu -----------------------------------------------------------------
    def yeni(tur, sorular, uye, dil, **ek):
        k = Kosu(kod=secrets.token_urlsafe(12)[:16], tur=tur, gun=gunluk.bugun_no(), kullanici_id=uye.id if uye else None,
                 ulke=ulke_kodu(), veri=json.dumps(dict(dict(dil=dil, sorular=sorular, tohum=secrets.token_hex(4), basi=None, cevaplar=[]), **ek)))
        db.session.add(k)
        return k

    def kart(k, v):
        """Sıradaki sorunun görünür bilgisi (All-In'de sorudan önce yalnızca bu görünür)."""
        no = len(v['cevaplar'])
        d = dict(no=no, toplam=len(v['sorular']), sure=TURLER[k.tur]['sure'])
        if k.tur == 'allin':
            a = v['sorular'][no]
            d.update(kategori=konu(a, v['dil']), zorluk=zorluk(a), zorluk_ad=ZORLUK[zorluk(a)][v['dil'] == 'en'], puan=v['kasa'])
        if k.tur == 'rank':
            d.update(rakip=dict(v['rakip'], cevaplar=v['golge'][:no]))
        return d

    def sonuc(k, v):
        d = dict(bitti=True, kod=k.kod, puan=k.puan, sure=k.sure_ms, cevaplar=[dict(d=c['d'], ms=c['ms'], p=c.get('p', 0)) for c in v['cevaplar']], gun=k.gun)
        if k.tur in ('global', 'allin'):
            d.update(yer=yer(k), isimli=bool(k.kullanici_id or k.isim))
        if k.tur == 'rank':
            d.update(v['mac'], rakip=dict(v['rakip'], cevaplar=v['golge']))
        return d

    def getir(kod):
        k = Kosu.query.filter_by(kod=str(kod or '')[:24]).first()
        if not k or (k.kullanici_id and (aktif_kullanici_getir() is None or aktif_kullanici_getir().id != k.kullanici_id)):
            return None, None
        return k, json.loads(k.veri)

    def rank_satiri(uye, hafta=None, olustur=False):
        hafta = lig.hafta_no() if hafta is None else hafta
        r = RankPuan.query.filter_by(kullanici_id=uye.id, hafta=hafta).first()
        if not r and olustur:
            onceki = RankPuan.query.filter_by(kullanici_id=uye.id).order_by(RankPuan.hafta.desc()).first()
            r = RankPuan(kullanici_id=uye.id, hafta=hafta, elo=ELO_BAS, mac=0, galibiyet=0, ulke=(onceki.ulke if onceki else None) or ulke_kodu(), odul=False)
            db.session.add(r)
            db.session.flush()
        return r

    def rank_bitir(k, v, uye):
        r = rank_satiri(uye, olustur=True)
        ben, o = k.puan, sum(c['p'] for c in v['golge'])
        s = 1 if ben > o else .5 if ben == o else 0
        beklenen = 1 / (1 + 10 ** ((v['rakip']['elo'] - r.elo) / 400))
        eski = r.elo
        fark = round((ELO_K_BOT if v['rakip']['bot'] else ELO_K) * (s - beklenen))
        r.elo = max(ELO_TABAN, r.elo + fark)
        r.mac += 1
        r.galibiyet += s == 1
        v['mac'] = dict(durum='gecti' if s == 1 else 'esit' if s == .5 else 'geride', rakip_puan=o, elo=r.elo, fark=r.elo - eski,
                        kademe=kademe(r.elo)[1], eski_kademe=kademe(eski)[1])

    def rakip_bul(uye, elo):
        """Benzer puanlı bir oyuncunun son iki haftadaki kayıtlı maçı; yoksa bot."""
        oynanan = {json.loads(x.veri).get('golge_id') for x in Kosu.query.filter_by(tur='rank', kullanici_id=uye.id).with_entities(Kosu.veri).all()}
        temel = Kosu.query.filter(Kosu.tur == 'rank', Kosu.bitti.is_(True), Kosu.kullanici_id != uye.id, Kosu.sure_ms > 0,
                                  Kosu.tarih > datetime.utcnow() - timedelta(days=14))
        for aralik in (75, 200, 500):
            adaylar = [k for k in temel.filter(Kosu.elo.between(elo - aralik, elo + aralik)).order_by(Kosu.id.desc()).limit(80).all() if k.id not in oynanan]
            random.shuffle(adaylar)
            for k in adaylar:
                kisi = db.session.get(Kullanici, k.kullanici_id)
                v = json.loads(k.veri)
                if kisi and all(a in HAVUZ for a in v['sorular']):
                    return dict(sorular=v['sorular'], tohum=v['tohum'], golge_id=k.id, golge=[dict(d=c['d'], ms=c['ms'], p=c['p']) for c in v['cevaplar']],
                                rakip=dict(isim=kisi.kullanici_adi, elo=k.elo, ulke=k.ulke, bot=False, resim=kisi.profil_resmi))
        sure = TURLER['rank']['sure']
        testler = random.sample(sorted(TESTLER), TURLER['rank']['soru'])
        sorular = [random.choice(TESTLER[t]) for t in testler]
        bilme = min(.9, max(.35, .55 + (elo - 1000) / 1600))
        golge = []
        for a in sorular:
            d = random.random() < bilme + (.12 if zorluk(a) == 1 else -.12 if zorluk(a) == 3 else 0)
            ms = random.randint(2200, 8500)
            golge.append(dict(d=d, ms=ms, p=hiz_puani(d, ms, sure)))
        return dict(sorular=sorular, golge_id=None, golge=golge, rakip=dict(isim='HangiEasy Bot', elo=elo, ulke=None, bot=True, resim=None))

    def istek():
        v = request.get_json(silent=True)
        return v if isinstance(v, dict) else {}

    @app.route('/api/kosu/basla', methods=['POST'])
    @limiter.limit('20 per minute')
    def kosu_basla():
        v = istek()
        tur, dil = v.get('tur'), 'en' if v.get('dil') == 'en' else 'tr'
        g.he_dil = dil
        if tur not in TURLER:
            return jsonify(hata=T('Oyun bulunamadı.', 'Game not found.')), 400
        uye, gun = aktif_kullanici_getir(), gunluk.bugun_no()
        if random.random() < .02:       # eski kayıtları ara sıra temizle
            Kosu.query.filter(or_(Kosu.gun < gun - 30, and_(Kosu.bitti.is_(False), Kosu.gun < gun - 2))).delete()
        if tur == 'global':
            k = bugunku(uye)
            if not k:
                sorular = gunun_sorulari(gun)
                k = yeni('global', sorular, uye, dil)
                w = json.loads(k.veri); w['tohum'] = 'g%d' % gun
                k.veri = json.dumps(w)
                session['global_kosu'] = [gun, k.kod]
        elif tur == 'allin':
            testler = random.sample(sorted(TESTLER), 10)
            sorular = sorted((random.choice(TESTLER[t]) for t in testler), key=lambda a: zorluk(a) + random.random() * 1.6)
            k = yeni('allin', sorular, uye, dil, kasa=ALLIN_BAS)
        else:
            if not uye:
                return jsonify(hata=T('Rank için giriş yapmalısın.', 'Sign in to play Rank.')), 401
            with yuk.sirayla('rank:%d' % uye.id):
                yarim = Kosu.query.filter_by(tur='rank', kullanici_id=uye.id, bitti=False).order_by(Kosu.id.desc()).first()
                if yarim and not all(a in HAVUZ for a in json.loads(yarim.veri)['sorular']):      # soru havuzdan çıkarılmış
                    db.session.delete(yarim)
                    yarim = None
                if yarim:                # yarım bırakılan maç kaldığı yerden sürer; kaçarak puan korunmaz
                    k = yarim
                else:
                    r = rank_satiri(uye, olustur=True)
                    mac = rakip_bul(uye, r.elo)
                    k = yeni('rank', mac.pop('sorular'), uye, dil, **mac)
                    k.elo, k.ulke = r.elo, r.ulke
        w = json.loads(k.veri)
        db.session.commit()
        if k.bitti:
            return jsonify(sonuc(k, w))
        return jsonify(k=k.kod, kart=kart(k, w), cevaplar=[dict(d=c['d'], ms=c['ms'], p=c.get('p', 0)) for c in w['cevaplar']])

    def bugunku(uye):
        """Bugünün global koşusu: üyede hesaba, misafirde oturuma bağlı."""
        gun = gunluk.bugun_no()
        k = Kosu.query.filter_by(tur='global', gun=gun, kullanici_id=uye.id).first() if uye else None
        s = session.get('global_kosu')
        if not k and isinstance(s, list) and len(s) == 2 and s[0] == gun:
            k = Kosu.query.filter_by(kod=s[1], tur='global').first()
            if k and uye and k.kullanici_id is None:       # misafirken oynadı, sonra giriş yaptı
                k.kullanici_id = uye.id
                db.session.commit()
            elif k and k.kullanici_id and (not uye or uye.id != k.kullanici_id):
                k = None
        return k

    @app.route('/api/kosu/soru', methods=['POST'])
    @limiter.limit('120 per minute')
    def kosu_soru():
        v = istek()
        with yuk.sirayla('kosu:%s' % str(v.get('k'))[:24]):
            k, w = getir(v.get('k'))
            if not k:
                return jsonify(hata=T('Oyun bulunamadı.', 'Game not found.')), 404
            if k.bitti:
                return jsonify(sonuc(k, w))
            no, sure = len(w['cevaplar']), TURLER[k.tur]['sure']
            if not w['basi']:
                if k.tur == 'allin':
                    if v.get('oran') not in ALLIN_ORAN:
                        return jsonify(hata=T('Önce puanını yatır.', 'Place your stake first.')), 400
                    w['bahis'] = w['kasa'] if v['oran'] == 100 else max(1, w['kasa'] * v['oran'] // 100)
                w['basi'] = simdi_ms()
                k.veri = json.dumps(w)
                db.session.commit()
            s, _ = soru_metni(w['sorular'][no], w['dil'], w['tohum'])
            return jsonify(dict(s, no=no, toplam=len(w['sorular']), sure=sure, bahis=w.get('bahis'),
                                kalan=max(0, sure * 1000 - (simdi_ms() - w['basi']))))

    @app.route('/api/kosu/cevap', methods=['POST'])
    @limiter.limit('120 per minute')
    def kosu_cevap():
        v = istek()
        with yuk.sirayla('kosu:%s' % str(v.get('k'))[:24]):
            k, w = getir(v.get('k'))
            if not k or k.bitti or not w['basi']:
                return jsonify(hata=T('Bu soru kapandı.', 'This question is closed.')), 409
            no, sure = len(w['cevaplar']), TURLER[k.tur]['sure']
            a = w['sorular'][no]
            _, dogru_i = soru_metni(a, w['dil'], w['tohum'])
            gecen = simdi_ms() - w['basi']
            secim = v.get('secim') if type(v.get('secim')) is int and gecen <= sure * 1000 + GECIKME_PAYI else None
            ms, bildi = min(sure * 1000, max(0, gecen)), secim == dogru_i
            c = dict(d=bildi, ms=ms, p=hiz_puani(bildi, ms, sure))
            if k.tur == 'allin':
                w['kasa'] += w['bahis'] if bildi else -w['bahis']
                c['p'] = w['bahis'] if bildi else -w['bahis']
            w['cevaplar'].append(c)
            w['basi'] = None
            k.sure_ms = (k.sure_ms or 0) + ms
            k.puan = w['kasa'] if k.tur == 'allin' else (k.puan or 0) + c['p']
            oran_yaz(a, bildi)
            if len(w['cevaplar']) == len(w['sorular']) or (k.tur == 'allin' and w['kasa'] <= 0):
                k.bitti = True
                if k.tur == 'rank':
                    rank_bitir(k, w, aktif_kullanici_getir())
            k.veri = json.dumps(w)
            db.session.commit()
            cevap = dict(cevap_metni(a, w['dil']), dogru=dogru_i, bildi=bildi, ms=ms, puan=c['p'], toplam_puan=k.puan)
            if k.tur == 'rank':
                cevap['rakip'] = w['golge'][no]
            cevap['son' if k.bitti else 'kart'] = sonuc(k, w) if k.bitti else kart(k, w)
            return jsonify(cevap)

    @app.route('/api/kosu/isim', methods=['POST'])
    @limiter.limit('10 per minute')
    def kosu_isim():
        v = istek()
        k, w = getir(v.get('k'))
        isim = isim_temizle(v.get('isim'))
        if not k or not k.bitti or k.kullanici_id or k.tur == 'rank':
            return jsonify(hata=T('Oyun bulunamadı.', 'Game not found.')), 404
        if not isim or len(isim) < 2:
            return jsonify(hata=T('En az 2 harf yaz.', 'Type at least 2 letters.')), 400
        k.isim = isim
        db.session.commit()
        onbellek.sil('tablo-%s-%d' % (k.tur, k.gun))
        return jsonify(tamam=True, tablo=tablo(k.tur, k.gun, w['dil']))

    @app.route('/api/kosu/tablo/<tur>')
    def kosu_tablo(tur):
        if tur not in ('global', 'allin'):
            return jsonify(hata='Yok'), 404
        return jsonify(tablo(tur, gunluk.bugun_no(), 'tr'))

    # --- sayfalar -------------------------------------------------------------
    @app.route('/gunun-global-oyunu')
    @app.route('/en/global-daily', endpoint='global_daily')
    def gunun_global_oyunu():
        dil, gun = dil_ayarla(), gunluk.bugun_no()
        k = bugunku(aktif_kullanici_getir())
        return render_template('ozellik/global_gun.html', numara=gun - 20810, son=gunluk_sonu(gun), tablo=tablo('global', gun, dil),
                               oynayan=gunluk_q('global', gun).count(), bitti=bool(k and k.bitti), url=site + request.path)

    @app.route('/all-in')
    @app.route('/en/all-in', endpoint='all_in_en')
    def all_in():
        dil, gun = dil_ayarla(), gunluk.bugun_no()
        return render_template('ozellik/all_in.html', tablo=tablo('allin', gun, dil), bas=ALLIN_BAS, url=site + request.path)

    @app.route('/rank')
    @app.route('/en/rank', endpoint='rank_en')
    def rank():
        dil, uye, hafta = dil_ayarla(), aktif_kullanici_getir(), lig.hafta_no()
        r = rank_satiri(uye) if uye else None
        gecen = rank_satiri(uye, hafta - 1) if uye else None
        benim = (r.ulke if r else None) or ulke_kodu()
        secili = (request.args.get('ulke') or '').upper()
        secili = secili if re.fullmatch('[A-Z]{2}', secili) else None

        def liste(ulke):
            q = RankPuan.query.filter(RankPuan.hafta == hafta, RankPuan.mac > 0)
            q = q.filter_by(ulke=ulke) if ulke else q
            satirlar = q.order_by(RankPuan.elo.desc(), RankPuan.galibiyet.desc(), RankPuan.id).limit(50).all()
            kisi = {k.id: k for k in Kullanici.query.filter(Kullanici.id.in_([s.kullanici_id for s in satirlar])).all()} if satirlar else {}
            return [dict(isim=kisi[s.kullanici_id].kullanici_adi, elo=s.elo, mac=s.mac, galibiyet=s.galibiyet, ulke=s.ulke, kademe=kademe(s.elo),
                         **kozmetik.kimlik(kisi[s.kullanici_id])) for s in satirlar if s.kullanici_id in kisi]

        def ulkeler():
            grup = {}
            for u, e in RankPuan.query.filter(RankPuan.hafta == hafta, RankPuan.mac > 0, RankPuan.ulke.isnot(None)).with_entities(RankPuan.ulke, RankPuan.elo).all():
                grup.setdefault(u, []).append(e)
            return sorted((dict(ulke=u, n=len(e), ort=round(sum(sorted(e, reverse=True)[:10]) / min(10, len(e)))) for u, e in grup.items()),
                          key=lambda x: (-x['ort'], -x['n']))[:30]
        sira = None
        if r and r.mac:
            sira = RankPuan.query.filter(RankPuan.hafta == hafta, RankPuan.mac > 0, RankPuan.elo > r.elo).count() + 1
        odul = None
        if gecen and gecen.mac and not gecen.odul and kademe(gecen.elo)[5]:
            odul = dict(kademe=kademe(gecen.elo), coin=kademe(gecen.elo)[5])
        return render_template('ozellik/rank.html', r=r, kademeler=KADEMELER, benim_kademe=kademe(r.elo if r else ELO_BAS), sira=sira, benim_ulke=benim,
                               secili=secili, liste=onbellek.al('rank-%s' % secili, lambda: liste(secili)), ulkeler=onbellek.al('ulkeler', ulkeler),
                               kalan=lig.kalan_saniye(), girisli=uye is not None, odul=odul, dict_kademe={k[1]: (k[3] if dil == 'en' else k[2], k[4]) for k in KADEMELER}, url=site + request.path, elo_bas=ELO_BAS)

    @app.route('/api/rank/ulke', methods=['POST'])
    @limiter.limit('10 per hour')
    def rank_ulke():
        uye, u = aktif_kullanici_getir(), str(istek().get('ulke') or '').upper()
        if not uye:
            return jsonify(hata=T('Giriş yapmalısın.', 'Please sign in.')), 401
        if not re.fullmatch('[A-Z]{2}', u):
            return jsonify(hata=T('Ülke seç.', 'Choose a country.')), 400
        rank_satiri(uye, olustur=True).ulke = u
        db.session.commit()
        onbellek.temizle()
        return jsonify(tamam=True)

    @app.route('/api/rank/odul', methods=['POST'])
    def rank_odul():
        uye = aktif_kullanici_getir()
        gecen = rank_satiri(uye, lig.hafta_no() - 1) if uye else None
        coin = kademe(gecen.elo)[5] if gecen and gecen.mac else 0
        if not coin or not RankPuan.query.filter_by(id=gecen.id, odul=False).update({'odul': True}):
            db.session.rollback()
            return jsonify(hata=T('Alınacak ödül yok.', 'No reward to claim.')), 400
        uye.he_coin = (uye.he_coin or 0) + coin
        db.session.commit()
        return jsonify(tamam=True, coin=coin)

    def gunluk_sonu(gun):
        return int((lig.gun_utc(gun + 1) - datetime(1970, 1, 1)).total_seconds() * 1000)

    app.jinja_env.globals.update(bayrak=lambda u: ''.join(chr(127397 + ord(c)) for c in u) if u else '🌍')

    def kullanici_sil(kid):
        Kosu.query.filter_by(kullanici_id=kid).delete()
        RankPuan.query.filter_by(kullanici_id=kid).delete()
    return dict(kullanici_sil=kullanici_sil)
