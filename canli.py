"""Canlı yarışmalar: yüzlerce kişi aynı soruyu aynı anda çözer (Socket.IO, namespace '/canli').

Canlı oda    yayıncı 4 haneli kodla oda kurar, izleyiciler telefondan katılır, soruları o ilerletir
    /canli-oda, /en/live-room       kurma sayfası          /canli/<kod>    oda
Hype Saati   her akşam 21.00'de (Türkiye) herkese açık eleme: yanlış bilen ve doğru bilenlerin en yavaş %20'si
             elenir, son kalan 24 saat Günün Şampiyonu olur
    /hype-saati, /en/hype-hour

Odalar bellektedir; site yeniden başlarsa açık odalar kapanır (Hype lobisi kendiliğinden yeniden kurulur).
Doğru şık, soru kapanmadan hiçbir tarayıcıya gönderilmez.
"""
import math
import random
import re
import secrets
import threading
import time
from collections import Counter
from datetime import datetime, timedelta

from flask import g, jsonify, redirect, render_template, request, session
from flask_socketio import emit, join_room
from sqlalchemy.exc import IntegrityError

import adlar
import gunluk
import kosu
import lig
import soru_havuzu
import yuk

ALAN = '/canli'
EN_COK_ODA, EN_COK_OYUNCU, IP_SINIR = 150, 1500, 100
HYPE_SAAT, HYPE_LOBI_DK = 21, 10
HYPE_SURE, HYPE_SORU, HYPE_ODUL = 12, 20, 500
ELEME = .2
GECIKME = 1.2            # sn: son anda verilen cevap ağ gecikmesi yüzünden yanmasın


def hype_anlari(gun):
    """O günün lobi ve başlama anı (epoch saniye)."""
    bas = (lig.gun_utc(gun) - datetime(1970, 1, 1)).total_seconds() + HYPE_SAAT * 3600
    return bas - HYPE_LOBI_DK * 60, bas


def modelleri_tanimla(db):
    class HypeSonuc(db.Model):
        __tablename__ = 'hype_sonuc'
        gun = db.Column(db.Integer, primary_key=True, autoincrement=False)
        isim = db.Column(db.String(24), nullable=False)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), index=True)
        ulke = db.Column(db.String(2))
        oyuncu = db.Column(db.Integer, nullable=False)
        soru = db.Column(db.Integer, nullable=False)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return HypeSonuc


def havuz_sorusu(anahtar):
    """İki dilli soru: şık sırası iki dilde de aynıdır."""
    tohum = secrets.token_hex(3)
    s = {'d': None}
    for dil in ('tr', 'en'):
        m, s['d'] = kosu.soru_metni(anahtar, dil, tohum)
        c = kosu.cevap_metni(anahtar, dil)
        s[dil] = dict(m, emoji='', aciklama=c['aciklama'], kunye=[c['kredi'], c['lisans'], c['kaynak']])
    return s


def test_sorusu(x):
    siklar = random.sample(x['secenekler'], len(x['secenekler']))
    m = dict(soru=x['soru'], resim=x['resim'], emoji=x['emoji'], secenekler=siklar, aciklama=x['not'], kunye=None)
    return {'tr': m, 'en': m, 'd': siklar.index(x['dogru'])}


def rastgele_sorular(n):
    testler = random.sample(sorted(kosu.TESTLER), min(n, len(kosu.TESTLER)))
    sirali = sorted(testler, key=lambda t: (0 if t in kosu.KOLAY else 2 if t in kosu.ZOR else 1) + random.random())
    return [havuz_sorusu(random.choice(kosu.TESTLER[t])) for t in sirali]


class Yayin:
    """Bütün odalar, bağlantılar ve saat. Değişiklikler tek kilit altındadır."""

    def __init__(self, io, hype_bitti):
        self.io, self.hype_bitti = io, hype_bitti
        self.odalar, self.baglar, self.sayac = {}, {}, {}      # kod -> oda, sid -> (kod, pid, ip), sid -> [sn, adet]
        self.kilit = threading.RLock()
        self.calisiyor = False

    # --- oda
    def kur(self, kod, tur, sorular, sure, baslik, **ek):
        oda = dict(dict(kod=kod, tur=tur, sorular=sorular, sure=sure, baslik=baslik, evre='lobi', i=-1, bitis=None, bas=0, p={}, cevap={}, sahip=None,
                        dil='tr', oto=True, gizle=False, kirli=False, son={}, atilan=set(), acilis=time.time(), hareket=time.time(), kazanan=None, elenen=0, basladi=0), **ek)
        self.odalar[kod] = oda
        if not self.calisiyor:
            self.calisiyor = True
            self.io.start_background_task(self.saat)
        return oda

    def yeni_kod(self):
        for _ in range(200):
            kod = str(random.randint(1000, 9999))
            if kod not in self.odalar:
                return kod
        return None

    def hype(self):
        """Lobi açıksa bugünün Hype odası; değilse None."""
        gun = gunluk.bugun_no()
        lobi, bas = hype_anlari(gun)
        kod = 'hype-%d' % gun
        oda = self.odalar.get(kod)
        simdi = time.time()
        if not oda and lobi <= simdi < bas:
            oda = self.kur(kod, 'hype', rastgele_sorular(HYPE_SORU), HYPE_SURE, 'Hype Saati', gun=gun, bitis=bas)
        return oda

    # --- görünüm
    @staticmethod
    def bagli(oda):
        return [x for x in oda['p'].values() if x['sidler']]

    @staticmethod
    def siralama(oda):
        return sorted((x for x in oda['p'].values() if x['puan'] > 0), key=lambda x: (-x['puan'], x['ms']))

    def ad(self, oda, x):
        return x['ad'] if not oda['gizle'] or x['id'] == oda['sahip'] else 'Oyuncu %d' % x['no'] if oda['dil'] == 'tr' else 'Player %d' % x['no']

    def durum(self, oda, dil):
        d = dict(evre=oda['evre'], tur=oda['tur'], kod=oda['kod'], i=oda['i'], n=len(oda['sorular']), sayi=len(self.bagli(oda)), cevap=len(oda['cevap']), baslik=oda['baslik'],
                 kalan=None if oda['bitis'] is None else max(0, round((oda['bitis'] - time.time()) * 1000)), oto=oda['oto'], gizle=oda['gizle'], sure=oda['sure'])
        if oda['tur'] == 'hype':
            d.update(ayakta=sum(x['canli'] for x in oda['p'].values()), basladi=oda['basladi'], elenen=oda['elenen'], kazanan=oda['kazanan'])
        elif oda['evre'] == 'lobi':
            d['adlar'] = [[x['id'], self.ad(oda, x)] for x in list(self.bagli(oda))[-60:]]
        if oda['evre'] in ('soru', 'cevap'):
            s = oda['sorular'][oda['i']]
            m = s[dil]
            d['soru'] = {k: m[k] for k in ('soru', 'resim', 'emoji', 'secenekler')}
            if oda['evre'] == 'cevap':
                say = Counter(c[0] for c in oda['cevap'].values())
                d.update(dogru=s['d'], dagilim=[say[j] for j in range(len(m['secenekler']))], aciklama=m['aciklama'], kunye=m['kunye'])
        if oda['evre'] in ('cevap', 'son'):
            d['ilk'] = [[x['id'], self.ad(oda, x), x['puan'], x['ulke']] for x in self.siralama(oda)[:10]]
        return d

    def yay(self, oda):
        oda['kirli'] = False
        for dil in ('tr', 'en') if oda['tur'] == 'hype' else (oda['dil'],):
            self.io.emit('durum', self.durum(oda, dil), to='%s:%s' % (oda['kod'], dil), namespace=ALAN)

    def benim(self, oda, x, sira=None):
        if sira is None:
            sira = next((n for n, y in enumerate(self.siralama(oda), 1) if y is x), None)
        return dict(id=x['id'], ad=x['ad'], puan=x['puan'], sira=sira, canli=x['canli'], son=oda['son'].get(x['id']), sahip=x['id'] == oda['sahip'],
                    secim=(oda['cevap'].get(x['id']) or [None])[0], i=oda['i'], evre=oda['evre'])

    def herkese_kendi(self, oda):
        sira = {x['id']: n for n, x in enumerate(self.siralama(oda), 1)}
        for x in oda['p'].values():
            if x['sidler']:
                veri = self.benim(oda, x, sira.get(x['id'], 0))
                for sid in x['sidler']:
                    self.io.emit('ben', veri, to=sid, namespace=ALAN)

    # --- akış
    def evre(self, oda, ad, saniye):
        oda['evre'], oda['bitis'], oda['hareket'] = ad, time.time() + saniye if saniye else None, time.time()

    def basla(self, oda):
        for x in oda['p'].values():
            x.update(puan=0, ms=0, canli=bool(x['sidler']))
        oda.update(i=-1, cevap={}, son={}, elenen=0, kazanan=None, basladi=len(self.bagli(oda)))
        self.evre(oda, 'hazir', 4)

    def sonraki(self, oda):
        if oda['i'] + 1 >= len(oda['sorular']):
            return self.bitir(oda)
        oda['i'] += 1
        oda.update(cevap={}, son={}, bas=time.time())
        self.evre(oda, 'soru', oda['sure'] + .3)

    def kapat(self, oda):
        """Soruyu kapatır: puan verir, Hype'ta eler."""
        d, sure = oda['sorular'][oda['i']]['d'], oda['sure']
        dogrular = []
        for x in oda['p'].values():
            c = oda['cevap'].get(x['id'])
            bildi = bool(c) and c[0] == d
            kazanc = kosu.hiz_puani(bildi, c[1], sure) if bildi else 0
            x['puan'] += kazanc
            x['ms'] += c[1] if c else sure * 1000
            oda['son'][x['id']] = dict(bildi=bildi, kazanc=kazanc, cevap=bool(c), neden=None)
            if bildi and x['canli']:
                dogrular.append((c[1], x))
        if oda['tur'] == 'hype' and dogrular:          # herkes yanlış bildiyse kimse elenmez
            dogrular.sort(key=lambda t: t[0])
            yavas = dogrular[-math.ceil(len(dogrular) * ELEME):] if len(dogrular) > 1 else []
            yavaslar, bilenler = {x['id'] for _, x in yavas}, {x['id'] for _, x in dogrular}
            oda['elenen'] = 0
            for x in oda['p'].values():
                if x['canli'] and (x['id'] in yavaslar or x['id'] not in bilenler):
                    x['canli'] = False
                    oda['elenen'] += 1
                    oda['son'][x['id']]['neden'] = 'yavas' if x['id'] in yavaslar else 'yanlis' if oda['son'][x['id']]['cevap'] else 'sure'
        elif oda['tur'] == 'hype':
            oda['elenen'] = 0
        self.evre(oda, 'cevap', 7 if oda['tur'] == 'hype' or oda['oto'] else None)

    def bitir(self, oda):
        if oda['tur'] == 'hype':
            ayakta = sorted((x for x in oda['p'].values() if x['canli']), key=lambda x: (-x['puan'], x['ms']))
            if ayakta and ayakta[0]['puan'] > 0:
                k = ayakta[0]
                for x in ayakta[1:]:
                    x['canli'] = False
                oda['kazanan'] = dict(id=k['id'], isim=k['ad'], ulke=k['ulke'], uye=bool(k['uye']))
                self.io.start_background_task(self.hype_bitti, oda['gun'], k['ad'], k['uye'], k['ulke'], oda['basladi'], oda['i'] + 1)
        self.evre(oda, 'son', None)

    def adim(self, oda):
        """Evrenin süresi doldu."""
        e = oda['evre']
        if e == 'lobi' and oda['tur'] == 'hype':
            if len(self.bagli(oda)) < 2:
                self.evre(oda, 'iptal', None)
            else:
                self.basla(oda)
        elif e == 'hazir':
            self.sonraki(oda)
        elif e == 'soru':
            self.kapat(oda)
        elif e == 'cevap':
            if oda['tur'] == 'hype' and (sum(x['canli'] for x in oda['p'].values()) <= 1 or not self.bagli(oda)):
                self.bitir(oda)
            else:
                self.sonraki(oda)

    def saat(self):
        tik = 0
        while True:
            self.io.sleep(.2)
            tik += 1
            for kod in list(self.odalar):
                try:
                    self.tik(kod, tik)
                except Exception as e:           # tek odanın hatası saati durdurmasın
                    print(f'⚠️ Canlı oda {kod}: {e!r}')
                    self.odalar.pop(kod, None)

    def tik(self, kod, tik):
        with self.kilit:
            oda = self.odalar.get(kod)
            if not oda:
                return
            simdi = time.time()
            if oda['bitis'] and simdi >= oda['bitis']:
                self.adim(oda)
                self.yay(oda)
                self.herkese_kendi(oda)
            elif oda['kirli'] and tik % 4 == 0:
                self.yay(oda)
            if oda['tur'] == 'hype':
                kapanis = simdi > hype_anlari(oda['gun'])[1] + 3 * 3600
            else:
                kapanis = simdi - oda['acilis'] > 4 * 3600 or simdi - oda['hareket'] > (1800 if self.bagli(oda) else 600)
            if kapanis:
                self.io.emit('kapandi', {}, to='%s:%s' % (kod, oda['dil']), namespace=ALAN)
                self.odalar.pop(kod)

    def yogun(self, sid):
        s, simdi = self.sayac.setdefault(sid, [0, 0]), int(time.time())
        if s[0] != simdi:
            s[:] = [simdi, 0]
        s[1] += 1
        return s[1] > 12


def rotalari_kur(app, db, socketio, limiter, HypeSonuc, Kullanici, Oyun, Soru, oyun_icerigi, aktif_kullanici_getir, istemci_ip, site):
    onbellek = yuk.Onbellek(30)

    def hype_bitti(gun, isim, uye, ulke, oyuncu, soru):
        with app.app_context():
            try:
                db.session.add(HypeSonuc(gun=gun, isim=isim[:24], kullanici_id=uye, ulke=ulke, oyuncu=oyuncu, soru=soru))
                db.session.flush()
                if uye:
                    Kullanici.query.filter_by(id=uye).update({Kullanici.he_coin: db.func.coalesce(Kullanici.he_coin, 0) + HYPE_ODUL}, synchronize_session=False)
                db.session.commit()
            except IntegrityError:               # aynı gün ikinci kez yazılmaz
                db.session.rollback()
            except Exception as e:
                db.session.rollback()
                print(f'⚠️ Hype sonucu kaydedilemedi: {e!r}')
        onbellek.temizle()

    Y = Yayin(socketio, hype_bitti)

    def sampiyonlar(n=7):
        satirlar = HypeSonuc.query.order_by(HypeSonuc.gun.desc()).limit(n).all()
        kisi = {k.id: k.kullanici_adi for k in Kullanici.query.filter(Kullanici.id.in_([s.kullanici_id for s in satirlar if s.kullanici_id])).all()} if satirlar else {}
        return [dict(gun=s.gun, isim=kisi.get(s.kullanici_id, s.isim), uye=s.kullanici_id in kisi, ulke=s.ulke, oyuncu=s.oyuncu, soru=s.soru,
                     tarih=datetime(1970, 1, 1) + timedelta(days=s.gun), taze=s.tarih > datetime.utcnow() - timedelta(hours=24)) for s in satirlar]

    def hype_bilgi():
        """Ana sayfa bandı ve Hype sayfası: sıradaki yarış ve son şampiyon."""
        gun, simdi = gunluk.bugun_no(), time.time()
        lobi, bas = hype_anlari(gun)
        oda = Y.odalar.get('hype-%d' % gun)
        if oda and oda['evre'] in ('hazir', 'soru', 'cevap'):
            durum = 'canli'
        elif simdi < lobi:
            durum = 'once'
        elif simdi < bas or oda and oda['evre'] == 'lobi':
            durum = 'lobi'
        else:
            durum, (lobi, bas) = 'once', hype_anlari(gun + 1)
        liste = onbellek.al('sampiyon', sampiyonlar)
        return dict(durum=durum, lobi=int(lobi * 1000), bas=int(bas * 1000), sampiyon=liste[0] if liste and liste[0]['taze'] else None, liste=liste)

    def dil_ayarla():
        g.he_dil = 'en' if request.path.startswith('/en/') else 'tr'
        return g.he_dil

    # --- sayfalar
    @app.route('/hype-saati')
    @app.route('/en/hype-hour', endpoint='hype_hour')
    def hype_saati():
        dil_ayarla()
        return render_template('ozellik/hype.html', hype=hype_bilgi(), odul=HYPE_ODUL, url=site + request.path)

    @app.route('/canli-oda')
    @app.route('/en/live-room', endpoint='live_room')
    def canli_oda():
        dil, k = dil_ayarla(), aktif_kullanici_getir()

        def testler():
            q = Oyun.query.filter(Oyun.oyun_modu.in_(soru_havuzu.MODLAR), db.or_(Oyun.kategori.is_(None), Oyun.kategori != 'Topluluk'), Oyun.olusturan_id.is_(None))
            q = q.filter(Oyun.dil == 'en') if dil == 'en' else q.filter(db.or_(Oyun.dil.is_(None), Oyun.dil != 'en'))
            return [(o.kategori or 'Diğer', o.id, o.baslik) for o in q.with_entities(Oyun.id, Oyun.baslik, Oyun.kategori).order_by(Oyun.kategori, Oyun.baslik).all()]
        secili = db.session.get(Oyun, request.args.get('test', type=int) or 0)
        benim = Oyun.query.filter(Oyun.olusturan_id == k.id, Oyun.oyun_modu.in_(soru_havuzu.MODLAR)).with_entities(Oyun.id, Oyun.baslik).all() if k else []
        return render_template('ozellik/canli_kur.html', testler=onbellek.al('test-' + dil, testler), benim=benim, yok=request.args.get('yok'), uye_adi=k.kullanici_adi if k else '',
                               secili=secili if secili and secili.oyun_modu in soru_havuzu.MODLAR else None)

    @app.route('/canli-oda/kur', methods=['POST'])
    @limiter.limit('10 per minute;60 per hour')
    def canli_oda_kur():
        en = request.form.get('dil') == 'en'
        geri = '/en/live-room' if en else '/canli-oda'
        try:
            n, sure = int(request.form.get('n') or 10), int(request.form.get('sure') or 15)
        except ValueError:
            return redirect(geri)
        n, sure = max(5, min(30, n)), sure if sure in (10, 15, 20, 30) else 15
        k = aktif_kullanici_getir()
        ad = k.kullanici_adi if k else adlar.temizle(request.form.get('ad'), 20) or ('Host' if en else 'Yayıncı')
        oyun = db.session.get(Oyun, request.form.get('test', type=int) or 0)
        if oyun and oyun.oyun_modu in soru_havuzu.MODLAR:
            liste = [s for s in soru_havuzu.sorular(oyun, oyun_icerigi(oyun), Soru) if 2 <= len(s['secenekler'])]
            sorular = [test_sorusu(dict(s, secenekler=[s['dogru']] + random.sample([x for x in s['secenekler'] if x != s['dogru']], min(5, len(s['secenekler']) - 1))))
                       for s in random.sample(liste, min(n, len(liste)))]
            baslik, dil = oyun.baslik, 'en' if oyun.dil == 'en' else 'tr'
        else:
            sorular, dil = rastgele_sorular(min(n, 20)), 'en' if en else 'tr'
            baslik = 'Mixed photo quiz' if en else 'Karışık fotoğraflar'
        with Y.kilit:
            kod = Y.yeni_kod() if len(Y.odalar) < EN_COK_ODA else None
            if not kod or not sorular:
                return redirect(geri + '?yok=dolu')
            jeton = secrets.token_urlsafe(16)
            Y.kur(kod, 'yayin', sorular, sure, baslik, dil=dil, sahip_jeton=jeton, sahip_ad=ad)
        odalarim = [x for x in session.get('canli', []) if isinstance(x, list)][-4:]
        session['canli'] = odalarim + [[kod, jeton]]
        return redirect('/canli/' + kod, code=303)

    @app.route('/canli')
    @limiter.limit('40 per minute')
    def canli_gir():
        kod = re.sub(r'\D', '', request.args.get('kod', ''))[:4]
        return redirect('/canli/' + kod if kod in Y.odalar else '/canli-oda' + ('?yok=kod#katil' if kod else '#katil'))

    @app.route('/canli/<kod>')
    @limiter.limit('120 per minute')
    def canli_sayfa(kod):
        oda = Y.odalar.get(kod) if re.fullmatch(r'\d{4}', kod) else None
        if not oda:
            return redirect('/canli-oda?yok=kod#katil')
        g.he_dil = oda['dil']
        jeton = next((x[1] for x in session.get('canli', []) if isinstance(x, list) and x[0] == kod), None)
        sahip = bool(jeton) and jeton == oda['sahip_jeton']
        k = aktif_kullanici_getir()
        yanit = app.make_response(render_template('ozellik/canli.html', kod=kod, sahip=sahip, sahip_jeton=jeton if sahip else None, sahip_ad=oda['sahip_ad'], oda_baslik=oda['baslik'],
                                                  uye_adi=k.kullanici_adi if k else '', site=site))
        yanit.headers['Cache-Control'] = 'no-store'
        return yanit

    @app.route('/api/hype')
    def api_hype():
        h = hype_bilgi()
        return jsonify(durum=h['durum'], lobi=h['lobi'], bas=h['bas'])

    # --- soket
    @socketio.on('katil', namespace=ALAN)
    def katil(v):
        v = v if isinstance(v, dict) else {}
        en = v.get('dil') == 'en'
        T = lambda tr, eng: eng if en else tr
        if Y.yogun(request.sid):
            return {'hata': T('Çok hızlısın, biraz bekle.', 'Slow down a little.')}
        uye, uye_adi = None, session.get('kullanici_adi') or ''
        if uye_adi and not uye_adi.startswith('Misafir_'):
            kisi = Kullanici.query.filter_by(kullanici_adi=uye_adi).first()
            uye = kisi.id if kisi else None
        ulke, ip = kosu.ulke_kodu(), istemci_ip()
        db.session.remove()
        with Y.kilit:
            hype = v.get('kod') == 'hype'
            oda = Y.hype() if hype else Y.odalar.get(str(v.get('kod')))
            if not oda or not hype and oda['tur'] == 'hype':
                return {'hata': T('Bu oda kapandı.', 'This room is closed.'), 'bitti': True}
            jeton = v.get('jeton') if isinstance(v.get('jeton'), str) else None
            sahip = not hype and v.get('sahip') and v['sahip'] == oda['sahip_jeton']
            x = next((y for y in oda['p'].values() if jeton and y['jeton'] == jeton), None)
            x = x or (next((y for y in oda['p'].values() if uye and y['uye'] == uye), None))
            if jeton and jeton in oda['atilan']:
                return {'hata': T('Bu odadan çıkarıldın.', 'You were removed from this room.'), 'bitti': True}
            if not x:
                ad = uye_adi if uye else oda['sahip_ad'] if sahip else v.get('ad')
                if not ad:
                    return {'ad_gerek': True}
                if not uye and not sahip:
                    ad = adlar.temizle(ad, 16)
                    if not ad:
                        return {'hata': T('Başka bir ad yaz (en az 2 harf).', 'Choose another name (at least 2 letters).'), 'ad_gerek': True}
                    alinan, aday, n = {y['ad'].casefold() for y in oda['p'].values()}, ad, 2
                    while aday.casefold() in alinan:
                        aday, n = '%s %d' % (ad[:12], n), n + 1
                    ad = aday
                if len(oda['p']) >= EN_COK_OYUNCU or sum(b[0] == oda['kod'] and b[2] == ip for b in Y.baglar.values()) >= IP_SINIR:
                    return {'hata': T('Oda dolu.', 'The room is full.'), 'bitti': True}
                x = dict(id=secrets.token_hex(4), jeton=secrets.token_urlsafe(16), ad=ad[:24], uye=uye, ulke=ulke, puan=0, ms=0, sidler=set(), no=len(oda['p']) + 1,
                         canli=oda['tur'] != 'hype' or oda['evre'] == 'lobi')
                oda['p'][x['id']] = x
            if sahip:
                oda['sahip'] = x['id']
            x['sidler'].add(request.sid)
            Y.baglar[request.sid] = (oda['kod'], x['id'], ip)
            dil = ('en' if en else 'tr') if oda['tur'] == 'hype' else oda['dil']
            join_room('%s:%s' % (oda['kod'], dil))
            oda['kirli'] = True
            oda['hareket'] = time.time()
            emit('durum', Y.durum(oda, dil))
            emit('ben', Y.benim(oda, x))
            return {'jeton': x['jeton']}

    def bul(sid):
        kod, pid, _ = Y.baglar.get(sid, (None, None, None))
        oda = Y.odalar.get(kod)
        return oda, oda['p'].get(pid) if oda else None

    @socketio.on('disconnect', namespace=ALAN)
    def koptu(*_):
        with Y.kilit:
            oda, x = bul(request.sid)
            Y.baglar.pop(request.sid, None)
            Y.sayac.pop(request.sid, None)
            if x:
                x['sidler'].discard(request.sid)
                oda['kirli'] = True
                if not x['sidler'] and oda['evre'] == 'lobi' and x['id'] != oda['sahip']:
                    pass          # jetonuyla geri dönebilir; bağlı olmayan sayılmaz

    @socketio.on('cevap', namespace=ALAN)
    def cevap(v):
        v = v if isinstance(v, dict) else {}
        with Y.kilit:
            oda, x = bul(request.sid)
            if not x or Y.yogun(request.sid) or oda['evre'] != 'soru' or v.get('i') != oda['i'] or not x['canli'] or x['id'] in oda['cevap']:
                return {'yok': True}
            gecen, secim = time.time() - oda['bas'], v.get('secim')
            if type(secim) is not int or not 0 <= secim < len(oda['sorular'][oda['i']]['tr']['secenekler']) or gecen > oda['sure'] + GECIKME:
                return {'yok': True}
            oda['cevap'][x['id']] = [secim, min(oda['sure'] * 1000, round(gecen * 1000))]
            oda['kirli'] = True
            if all(y['id'] in oda['cevap'] for y in Y.bagli(oda) if y['canli']):
                oda['bitis'] = min(oda['bitis'], time.time() + .5)
            return {'tamam': True}

    @socketio.on('yonet', namespace=ALAN)
    def yonet(v):
        v = v if isinstance(v, dict) else {}
        with Y.kilit:
            oda, x = bul(request.sid)
            if not x or oda['tur'] != 'yayin' or x['id'] != oda['sahip'] or Y.yogun(request.sid):
                return {'yok': True}
            t = v.get('t')
            oda['hareket'] = time.time()
            if t == 'basla' and oda['evre'] in ('lobi', 'son'):
                Y.basla(oda)
            elif t == 'ilerle' and oda['evre'] in ('soru', 'cevap'):
                Y.adim(oda)
            elif t == 'bitir' and oda['evre'] in ('hazir', 'soru', 'cevap'):
                Y.bitir(oda)
            elif t == 'oto':
                oda['oto'] = bool(v.get('deger'))
                if oda['evre'] == 'cevap':
                    oda['bitis'] = time.time() + 4 if oda['oto'] else None
            elif t == 'gizle':
                oda['gizle'] = bool(v.get('deger'))
            elif t == 'cikar' and v.get('kim') in oda['p'] and v['kim'] != oda['sahip']:
                y = oda['p'].pop(v['kim'])
                oda['atilan'].add(y['jeton'])
                for sid in y['sidler']:
                    Y.baglar.pop(sid, None)
                    socketio.emit('cikarildin', {}, to=sid, namespace=ALAN)
            elif t == 'kapat':
                socketio.emit('kapandi', {}, to='%s:%s' % (oda['kod'], oda['dil']), namespace=ALAN)
                Y.odalar.pop(oda['kod'], None)
                return {'tamam': True}
            else:
                return {'yok': True}
            Y.yay(oda)
            if t not in ('oto', 'gizle'):
                Y.herkese_kendi(oda)
            return {'tamam': True}

    app.jinja_env.globals['hype_bilgi'] = hype_bilgi

    def kullanici_sil(kid):
        HypeSonuc.query.filter_by(kullanici_id=kid).update({'kullanici_id': None, 'isim': 'Silinen üye'})
        onbellek.temizle()
    return dict(yayin=Y, kullanici_sil=kullanici_sil, oda_var=lambda kod: bool(re.fullmatch(r'\d{4}', kod or '')) and kod in Y.odalar)
