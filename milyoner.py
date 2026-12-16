"""Kim HE-Coin'er Olmak İster? — ayrı oyun modu.

Yarışma sunucuda yürür: doğru cevaplar tarayıcıya gönderilmez, her cevap ve joker sunucuda kontrol edilir.
Durum veritabanında (milyoner_aktif) tutulur; oturum çerezinde yalnızca rastgele anahtar vardır
(çerez imzalı ama okunabilir olduğu için soru sırası oraya konmaz).

    GET  /kim-he-coiner-olmak-ister       oyun sayfası
    POST /api/milyoner/basla               yeni yarışma, ilk soru
    POST /api/milyoner/cevap  {secim}      cevabı kontrol et (secim -1: süre doldu)
    POST /api/milyoner/joker  {tip}        yari | seyirci | telefon
    POST /api/milyoner/cekil               mevcut ödülle çekil

Ödül: basamak puanı / 100 HE-Coin, kullanıcı başına Türkiye günü içinde yalnızca ilk yarışmada.
"""
import json
import random
import secrets
import time
from datetime import datetime, timedelta, timezone

from flask import jsonify, render_template, request, session, g
from itsdangerous import URLSafeSerializer, BadSignature

from milyoner_sorular import KATMANLAR

TR_SAAT = timezone(timedelta(hours=3))

# 15 basamak: (ödül puanı, baraj mı)
BASAMAKLAR = [
    (100, False), (200, False), (300, False), (500, False), (1000, True),
    (2000, False), (4000, False), (8000, False), (16000, False), (32000, True),
    (64000, False), (125000, False), (250000, False), (500000, False), (1000000, False),
]
COIN_BOLEN = 100            # 1.000.000 puan → 10.000 HE-Coin
SURE = {1: 30, 2: 30, 3: 30, 4: 30, 5: 30, 6: 60, 7: 60, 8: 60, 9: 60, 10: 60}  # 11-15: süresiz
SURE_TOLERANS = 4           # ağ gecikmesi payı (sn)
OTURUM = 'milyoner'


def katman(seviye):
    """seviye: 1-15 → soru bankası katmanı 0-4"""
    if seviye <= 3:
        return 0
    if seviye <= 5:
        return 1
    if seviye <= 8:
        return 2
    if seviye <= 11:
        return 3
    return 4


def guvenli_odul(cevaplanan):
    """Yanlış cevapta kalan ödül: geçilen son baraj."""
    odul = 0
    for i in range(cevaplanan):
        if BASAMAKLAR[i][1]:
            odul = BASAMAKLAR[i][0]
    return odul


def _soru_sec():
    """15 basamak için (katman, indeks) listesi; aynı yarışmada tekrar yok."""
    secilen, kullanilan = [], set()
    for seviye in range(1, 16):
        k = katman(seviye)
        adaylar = [i for i in range(len(KATMANLAR[k])) if (k, i) not in kullanilan]
        i = random.choice(adaylar)
        kullanilan.add((k, i))
        secilen.append([k, i, random.sample(range(4), 4)])  # son eleman: şık sırası
    return secilen


def _soru_json(durum):
    k, i, sira = durum['sorular'][durum['seviye']]
    s = KATMANLAR[k][i]
    seviye = durum['seviye'] + 1
    return dict(seviye=seviye, soru=s[0], secenekler=[s[1 + j] for j in sira],
                odul=BASAMAKLAR[seviye - 1][0], sure=SURE.get(seviye))


def _dogru_index(durum):
    """Karıştırılmış sırada doğru şıkkın yeri (bankada doğru cevap hep 0. eleman)."""
    return durum['sorular'][durum['seviye']][2].index(0)


def _tr_gun_baslangici():
    simdi = datetime.now(TR_SAAT)
    yarin_degil = datetime(simdi.year, simdi.month, simdi.day, tzinfo=TR_SAAT)
    return yarin_degil.astimezone(timezone.utc).replace(tzinfo=None)


def modelleri_tanimla(db):
    class MilyonerSonuc(db.Model):
        __tablename__ = 'milyoner_sonuc'
        id = db.Column(db.Integer, primary_key=True)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=True, index=True)
        seviye = db.Column(db.Integer, default=0)          # doğru cevaplanan soru sayısı
        kazanc = db.Column(db.Integer, default=0)          # ödül puanı
        coin = db.Column(db.Integer, default=0)            # hesaba eklenen HE-Coin
        odullu = db.Column(db.Boolean, default=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    class MilyonerAktif(db.Model):
        __tablename__ = 'milyoner_aktif'
        anahtar = db.Column(db.String(48), primary_key=True)
        durum = db.Column(db.Text, nullable=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    return MilyonerSonuc, MilyonerAktif


def rotalari_kur(app, db, csrf, limiter, Kullanici, MilyonerSonuc, MilyonerAktif, aktif_kullanici_getir,
                 kanonik_site='https://www.hangieasy.com'):
    imzaci = URLSafeSerializer(app.config.get('SECRET_KEY') or 'gelistirme', salt='milyoner-sonuc')

    def sonuc_token(isim, seviye, kazanc):
        return imzaci.dumps({'i': (isim or '')[:20], 's': int(seviye), 'k': int(kazanc)})

    def sonuc_coz(token):
        """Paylaşılan sonuç linkindeki imzalı token → {'isim', 'seviye', 'kazanc'}; geçersizse None."""
        if not token or len(token) > 300:
            return None
        try:
            v = imzaci.loads(token)
            return dict(isim=str(v.get('i') or 'Bir yarışmacı')[:20], seviye=max(0, min(int(v['s']), 15)),
                        kazanc=max(0, min(int(v['k']), BASAMAKLAR[-1][0])))
        except (BadSignature, KeyError, TypeError, ValueError):
            return None

    def durum_kaydet(durum):
        anahtar = session.get(OTURUM)
        kayit = db.session.get(MilyonerAktif, anahtar) if anahtar else None
        if not kayit:
            anahtar = secrets.token_urlsafe(24)
            kayit = MilyonerAktif(anahtar=anahtar, durum='{}')
            db.session.add(kayit)
            session[OTURUM] = anahtar
        kayit.durum = json.dumps(durum)
        kayit.tarih = datetime.utcnow()
        db.session.commit()

    def durum_sil():
        anahtar = session.pop(OTURUM, None)
        if anahtar:
            MilyonerAktif.query.filter_by(anahtar=anahtar).delete()
        # 1 günden eski yarım kalmış yarışmaları temizle
        MilyonerAktif.query.filter(MilyonerAktif.tarih < datetime.utcnow() - timedelta(days=1)).delete()

    def odul_hakki_var(k):
        if not k:
            return False
        return not MilyonerSonuc.query.filter(MilyonerSonuc.kullanici_id == k.id, MilyonerSonuc.odullu.is_(True),
                                              MilyonerSonuc.tarih >= _tr_gun_baslangici()).first()

    def liderler(gun_sayisi=7, adet=10):
        sinir = datetime.utcnow() - timedelta(days=gun_sayisi)
        satirlar = (db.session.query(MilyonerSonuc, Kullanici)
                    .join(Kullanici, Kullanici.id == MilyonerSonuc.kullanici_id)
                    .filter(MilyonerSonuc.tarih >= sinir, MilyonerSonuc.kazanc > 0)
                    .order_by(MilyonerSonuc.kazanc.desc(), MilyonerSonuc.tarih.asc()).limit(adet * 3).all())
        gorulen, liste = set(), []
        for s, k in satirlar:  # kişi başına en iyi sonuç
            if k.id in gorulen:
                continue
            gorulen.add(k.id)
            liste.append(dict(isim=k.kullanici_adi, kazanc=s.kazanc, seviye=s.seviye,
                              resim=k.profil_resmi, cerceve=k.profil_cercevesi if k.profil_cercevesi not in (None, '', 'standart') else None))
            if len(liste) >= adet:
                break
        return liste

    def bitir(durum, kazanc, sebep):
        """Yarışmayı kapatır, sonucu kaydeder, ödül hakkı varsa coin ekler."""
        durum_sil()
        k = aktif_kullanici_getir()
        coin = 0
        if k:
            # Ödüllü yarışmanın kaydı başlarken açılır (yarıda bırakmak hakkı geri getirmez)
            kayit = db.session.get(MilyonerSonuc, durum['kayit_id']) if durum.get('kayit_id') else None
            if kayit and kayit.kullanici_id == k.id and kayit.odullu:
                coin = kazanc // COIN_BOLEN
                k.he_coin = (k.he_coin or 0) + coin
            else:
                kayit = MilyonerSonuc(kullanici_id=k.id, odullu=False)
                db.session.add(kayit)
            kayit.seviye, kayit.kazanc, kayit.coin = durum['seviye'], kazanc, coin
        db.session.commit()
        token = sonuc_token(k.kullanici_adi if k else 'Bir yarışmacı', durum['seviye'], kazanc)
        return dict(bitti=True, sebep=sebep, kazanc=kazanc, coin=coin, seviye=durum['seviye'],
                    bakiye=k.he_coin if k else None,
                    paylas_url=kanonik_site + '/kim-he-coiner-olmak-ister?r=' + token)

    def aktif_durum():
        anahtar = session.get(OTURUM)
        kayit = db.session.get(MilyonerAktif, anahtar) if anahtar else None
        if not kayit:
            return None
        try:
            return json.loads(kayit.durum)
        except ValueError:
            return None

    @app.route('/kim-he-coiner-olmak-ister')
    def milyoner_sayfasi():
        g.he_dil = 'tr'
        k = aktif_kullanici_getir()
        try:
            haftalik = liderler(7)
        except Exception as e:
            db.session.rollback()
            print(f"⚠️ Milyoner liderleri alınamadı: {e!r}")
            haftalik = []
        paylasim = sonuc_coz(request.args.get('r'))
        return render_template('milyoner.html', basamaklar=BASAMAKLAR, liderler=haftalik,
                               odul_hakki=odul_hakki_var(k), girisli=k is not None, coin_bolen=COIN_BOLEN,
                               paylasim=paylasim, paylasim_token=request.args.get('r') if paylasim else None,
                               seo_aciklama_hazir=True)

    @app.route('/api/milyoner/basla', methods=['POST'])
    @limiter.limit('30 per hour')
    def milyoner_basla():
        k = aktif_kullanici_getir()
        durum = dict(sorular=_soru_sec(), seviye=0, jokerler=['yari', 'seyirci', 'telefon'], gizli=[],
                     odullu=odul_hakki_var(k), soru_bas=time.time())
        if durum['odullu']:
            kayit = MilyonerSonuc(kullanici_id=k.id, odullu=True)
            db.session.add(kayit)
            db.session.flush()
            durum['kayit_id'] = kayit.id
        durum_kaydet(durum)
        return jsonify(soru=_soru_json(durum), jokerler=durum['jokerler'], odullu=durum['odullu'])

    @app.route('/api/milyoner/cevap', methods=['POST'])
    @limiter.limit('200 per hour')
    def milyoner_cevap():
        durum = aktif_durum()
        if not durum:
            return jsonify(hata='Aktif yarışma yok.'), 400
        try:
            secim = int((request.get_json(silent=True) or {}).get('secim', -1))
        except (TypeError, ValueError):
            secim = -1
        seviye = durum['seviye'] + 1
        dogru = _dogru_index(durum)
        sure = SURE.get(seviye)
        sure_doldu = sure is not None and time.time() - durum['soru_bas'] > sure + SURE_TOLERANS
        if secim == dogru and not sure_doldu:
            durum['seviye'] = seviye
            durum['gizli'] = []
            if seviye == 15:
                sonuc = bitir(durum, BASAMAKLAR[14][0], 'kazandi')
                return jsonify(dogru=True, dogru_index=dogru, **sonuc)
            durum['soru_bas'] = time.time()
            durum_kaydet(durum)
            return jsonify(dogru=True, dogru_index=dogru, kazanilan=BASAMAKLAR[seviye - 1][0],
                           soru=_soru_json(durum))
        sonuc = bitir(durum, guvenli_odul(durum['seviye']), 'sure' if (secim == -1 or sure_doldu) else 'yanlis')
        return jsonify(dogru=False, dogru_index=dogru, **sonuc)

    @app.route('/api/milyoner/joker', methods=['POST'])
    @limiter.limit('100 per hour')
    def milyoner_joker():
        durum = aktif_durum()
        if not durum:
            return jsonify(hata='Aktif yarışma yok.'), 400
        tip = (request.get_json(silent=True) or {}).get('tip')
        if tip not in durum['jokerler']:
            return jsonify(hata='Bu jokeri kullandın.'), 400
        durum['jokerler'].remove(tip)
        dogru = _dogru_index(durum)
        seviye = durum['seviye'] + 1
        acik = [i for i in range(4) if i not in durum['gizli']]
        cevap = dict(tip=tip, jokerler=durum['jokerler'])
        if tip == 'yari':
            yanlislar = [i for i in acik if i != dogru]
            durum['gizli'] = random.sample(yanlislar, min(2, len(yanlislar)))
            cevap['gizle'] = durum['gizli']
            acik = [i for i in range(4) if i not in durum['gizli']]
        elif tip == 'seyirci':
            # Kolay sorularda seyirci çoğunlukla bilir, zorlaştıkça kararsızlaşır
            isabet = [0.92, 0.85, 0.72, 0.58, 0.45][katman(seviye)]
            hedef = dogru if random.random() < isabet else random.choice([i for i in acik if i != dogru] or [dogru])
            agirlik = {i: random.uniform(4, 18) for i in acik}
            agirlik[hedef] += random.uniform(35, 60)
            toplam = sum(agirlik.values())
            oran = {i: round(agirlik[i] / toplam * 100) for i in acik}
            fark = 100 - sum(oran.values())
            oran[hedef] += fark
            cevap['oranlar'] = [oran.get(i, 0) for i in range(4)]
        elif tip == 'telefon':
            isabet = [0.95, 0.88, 0.75, 0.6, 0.45][katman(seviye)]
            bildi = random.random() < isabet
            tahmin = dogru if bildi else random.choice([i for i in acik if i != dogru] or [dogru])
            emin = random.randint(75, 95) if bildi else random.randint(40, 65)
            cevap.update(tahmin=tahmin, emin=emin,
                         arkadas=random.choice(['Ayşe Öğretmen', 'Mehmet Abi', 'Kuzen Can', 'Profesör Selim', 'Zeynep', 'Dedem']))
        durum_kaydet(durum)
        return jsonify(cevap)

    @app.route('/api/milyoner/cekil', methods=['POST'])
    def milyoner_cekil():
        durum = aktif_durum()
        if not durum:
            return jsonify(hata='Aktif yarışma yok.'), 400
        kazanc = BASAMAKLAR[durum['seviye'] - 1][0] if durum['seviye'] else 0
        dogru = _dogru_index(durum)
        sonuc = bitir(durum, kazanc, 'cekildi')
        return jsonify(dogru_index=dogru, **sonuc)

    return dict(liderler=liderler, sonuc_coz=sonuc_coz)
