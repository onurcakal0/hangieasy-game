"""Kıraathane masaları (Socket.IO, namespace '/kiraathane').

    /kiraathane, /pisti, /101-okey   tanıtım ve masa kurma sayfaları
    /kiraathane/<kod>                masa

Kurallar yalnızca sunucudadır ve herkese kendi görebileceği hâl yollanır; başkasının eli hiçbir zaman gitmez.
Koltuklar sunucuda sabittir, oyuncuya kendisi 0 olacak şekilde döndürülerek gider. Boş koltukta ve masadan
kalkanın, bağlantısı kopanın, süresini kaçıranın yerine bot oynar. Masa düz bir sözlüktür: bellekte yaşar,
değiştikçe kiraathane_masasi tablosuna yazılır; site yeniden başlarsa oyun kaldığı yerden sürer.
"""
import json
import random
import re
import secrets
import threading
import time
from datetime import datetime, timedelta

from flask import redirect, render_template, request, session

from .okey import EL_SECENEK, Okey, Uyari
from .pisti import HEDEFLER, Hata, Pisti

ALAN = '/kiraathane'
OYUNLAR = {
    'pisti': {'ad': 'Pişti', 'yol': '/pisti', 'kisa': 'Valeyi sakla, yerdekini vur', 'kisi': '2 ya da 4 kişi'},
    'okey': {'ad': '101 Okey', 'yol': '/101-okey', 'kisa': 'Barajı geç, elini aç, işlek atma', 'kisi': '4 kişi'}}
AYARLAR = {'pisti': {'kisi': (2, 4), 'hedef': HEDEFLER},
           'okey': {'el': EL_SECENEK, 'esli': (False, True), 'yardim': (True, False), 'katlama': (False, True)}}
VARSAYILAN = {'pisti': {'kisi': 2, 'hedef': 101}, 'okey': {'el': 5, 'esli': False, 'yardim': True, 'katlama': False}}
TUR_SURESI = {'pisti': 30, 'okey': 75}      # sn: özel odada sıradaki oyuncunun süresi; tek başına oynarken süre yoktur
EL_ARASI = 40                # sn: herkes hazır demezse sıradaki el yine de başlar
KOPMA_PAYI = 20              # sn: kopan oyuncunun yerine bot bundan sonra oynar
BOT_ADLARI = ('Elif', 'Kemal', 'Murat')
LAF_SAYISI = 16              # istemcideki hazır laf sayısı
IKRAMLAR = ('round',)
BELLEK_OMRU = 15 * 60        # sn: kimsenin olmadığı masa bellekten düşer (veritabanında kalır)
KAYIT_OMRU = 3               # gün
EN_COK_MASA = 600


def temiz_ad(ad):
    ad = re.sub(r'[\x00-\x1f\x7f<>]', '', ad) if isinstance(ad, str) else ''
    return re.sub(r'\s+', ' ', ad).strip()[:14]


# ---------------------------------------------------------------------- masa
def yeni_masa(kod, oyun, tek):
    return {'kod': kod, 'oyun': oyun, 'tek': tek, 'ayar': {o: dict(v) for o, v in VARSAYILAN.items()}, 'sahip': None, 'insan': {}, 'atilan': [],
            'koltuk': [None] * 4, 'bot': [None] * 4, 'evre': 'lobi', 'm': None, 'hazir': [], 'vade': None, 'bitis': None, 'vekil': None, 'no': 0}


def koltuk_sayisi(masa):
    return 4 if masa['oyun'] == 'okey' else masa['ayar']['pisti']['kisi']


def oturan(masa, k):
    """Koltuktaki insan; bot oturuyorsa None."""
    return masa['insan'].get(masa['koltuk'][k])


def yeri(masa, pid):
    return masa['koltuk'].index(pid)


def bagli(masa):
    return [p for p in masa['insan'].values() if p['bagli']]


def koltuk_adi(masa, k):
    p = oturan(masa, k)
    return p['ad'] if p else masa['bot'][k]


def botlari_yerlestir(masa):
    """Boş koltuklara bot adı verir. Oturan botun adı değişmez; herkesin alışık olduğu bir yeri vardır."""
    n = koltuk_sayisi(masa)
    for k in range(4):
        if k >= n or masa['koltuk'][k]:
            masa['bot'][k] = None
    for k in range(n):
        if not masa['koltuk'][k] and not masa['bot'][k]:
            tercih = 'Kemal' if n == 2 else BOT_ADLARI[k - 1] if k else 'Elif'
            masa['bot'][k] = next(a for a in (tercih,) + BOT_ADLARI if a not in masa['bot'])


def oynatan_bot(masa, k):
    p = oturan(masa, k)
    return p is None or p['uzak'] or masa['vekil'] == k


def sureyi_kur(masa, bekle, simdi):
    """Sıradaki oyuncu bot ise ne zaman oynayacağını, insan ise süresinin ne zaman biteceğini yazar."""
    masa['vade'] = masa['bitis'] = None
    if masa['evre'] == 'oyun':
        k = masa['m'].sira
        if oynatan_bot(masa, k):
            masa['vade'] = simdi + bekle + masa['m'].bot_bekle(k)
        elif not masa['tek']:
            masa['bitis'] = simdi + bekle + TUR_SURESI[masa['oyun']]
    elif masa['evre'] == 'elsonu' and not masa['tek']:
        masa['bitis'] = simdi + bekle + EL_ARASI


def isle(masa, olaylar, onceki, simdi):
    """Oyunun olaylarından sonra evreyi ve süreleri günceller. `onceki`: hamleden önceki (sıra, evre)."""
    m = masa['m']
    masa['no'] += 1
    sure = sum(m.sure(o) for o in olaylar)
    if m.sonuc is not None:
        masa.update(evre='son' if m.oyun_bitti else 'elsonu', hazir=[], vekil=None)
    elif m.sira != onceki[0]:
        masa['vekil'] = None
    # Aynı oyuncunun turu sürüyorsa süresi baştan başlamaz.
    if masa['evre'] == 'oyun' and masa['bitis'] and m.sira == onceki[0] and not oynatan_bot(masa, m.sira):
        masa['bitis'] += sure
    else:
        sureyi_kur(masa, sure, simdi)
    return olaylar


def el_baslat(masa, simdi):
    masa.update(evre='oyun', hazir=[], vekil=None, bitis=None)
    return isle(masa, masa['m'].yeni_el(), (None, None), simdi)


def oyun_baslat(masa, simdi):
    a = masa['ayar'][masa['oyun']]
    masa['m'] = Pisti(a['kisi'], a['hedef']) if masa['oyun'] == 'pisti' else Okey(a['el'], a['esli'], a['yardim'], a['katlama'])
    for p in masa['insan'].values():
        p.update(uzak=False, kacan=0)
    botlari_yerlestir(masa)
    return el_baslat(masa, simdi)


def bot_adimi(masa, simdi):
    m = masa['m']
    onceki = (m.sira, getattr(m, 'evre', None))
    return isle(masa, m.bot_oyna(m.sira), onceki, simdi)


def lobiye_don(masa):
    masa.update(evre='lobi', m=None, hazir=[], vade=None, bitis=None, vekil=None)
    masa['no'] += 1
    botlari_yerlestir(masa)


def koltuktan_kaldir(masa, pid):
    """Oyuncu gider; oyun sürüyorsa eli botla devam eder."""
    masa['koltuk'][yeri(masa, pid)] = None
    masa['insan'].pop(pid)
    masa['hazir'] = [h for h in masa['hazir'] if h != pid]
    if masa['sahip'] == pid:
        masa['sahip'] = next((p['id'] for p in bagli(masa) or masa['insan'].values()), None)
    botlari_yerlestir(masa)


def bos_koltuk(masa):
    """Yeni gelenin oturacağı koltuk; ikili pişti lobisinde üçüncü kişi gelirse masa dörtlüye çıkar."""
    n = koltuk_sayisi(masa)
    if masa['evre'] == 'lobi' and n == 2 and all(masa['koltuk'][:2]):
        masa['ayar']['pisti']['kisi'] = n = 4
    return next((k for k in ((0, 2, 1, 3) if n == 4 else (0, 1)) if not masa['koltuk'][k]), None)


def gorunum(masa, pid, simdi, olaylar=()):
    k, n, m = yeri(masa, pid), koltuk_sayisi(masa), masa['m']
    koltuklar = []
    for i in range(n):
        y = (k + i) % n
        p = oturan(masa, y)
        koltuklar.append({'yer': y, 'ad': koltuk_adi(masa, y), 'bot': p is None, 'sahip': bool(p) and p['id'] == masa['sahip'],
                          'bagli': p is None or p['bagli'], 'uzak': bool(p) and p['uzak'], 'hazir': bool(p) and p['id'] in masa['hazir']})
    return {'no': masa['no'], 'kod': masa['kod'], 'oyun': masa['oyun'], 'tek': masa['tek'], 'evre': masa['evre'], 'ayar': masa['ayar'][masa['oyun']],
            'sahip': pid == masa['sahip'], 'koltuklar': koltuklar, 'kalan': None if masa['bitis'] is None else max(0, round(1000 * (masa['bitis'] - simdi))),
            'm': m.gorunum(k) if m else None, 'olay': [m.kisisel(o, k) for o in olaylar]}


def sakla(masa):
    return json.dumps(dict(masa, m=masa['m'] and masa['m'].sakla()), ensure_ascii=False)


def yukle(veri):
    masa = json.loads(veri)
    masa['m'] = masa['m'] and (Pisti if masa['oyun'] == 'pisti' else Okey).yukle(masa['m'])
    for p in masa['insan'].values():
        p.update(bagli=False, koptu=time.time())
    return masa


# ---------------------------------------------------------------------- hamleler
def masa_hamlesi(masa, p, tur, v, simdi):
    """Her oyunda ortak işler. Döner: olay listesi; hamle oyuna aitse None. Kurala aykırıysa Hata."""
    pid = p['id']
    if tur == 'devam' and masa['evre'] == 'elsonu':
        if pid not in masa['hazir']:
            masa['hazir'].append(pid)
        return el_baslat(masa, simdi) if hepsi_hazir(masa) else []
    if tur == 'otur' and masa['evre'] == 'lobi':
        yeni, eski = v.get('yer'), yeri(masa, pid)
        if type(yeni) is not int or not 0 <= yeni < koltuk_sayisi(masa):
            raise Hata('Olmadı.')
        if masa['koltuk'][yeni] and pid != masa['sahip']:
            raise Hata('O sandalye dolu.')
        masa['koltuk'][eski], masa['koltuk'][yeni] = masa['koltuk'][yeni], pid
        masa['bot'] = [None] * 4
        botlari_yerlestir(masa)
        return []
    if tur not in ('basla', 'lobi', 'ayar', 'cikar'):
        return None
    if pid != masa['sahip']:
        raise Hata('Bunu yalnızca masayı kuran yapabilir.')
    if tur == 'basla' and masa['evre'] in ('lobi', 'son'):
        return oyun_baslat(masa, simdi)
    if tur == 'lobi':
        lobiye_don(masa)
    elif tur == 'ayar' and masa['evre'] == 'lobi':
        ad, deger = v.get('ad'), v.get('deger')
        kisi = len(masa['insan'])
        if ad == 'oyun' and deger in OYUNLAR:
            masa['oyun'] = deger
            if kisi > 2:
                masa['ayar']['pisti']['kisi'] = 4
        elif isinstance(ad, str) and any(type(deger) is type(x) and deger == x for x in AYARLAR[masa['oyun']].get(ad, ())):
            if ad == 'kisi' and deger < kisi:
                raise Hata('Masada %d kişi var, ikili oynanmaz.' % kisi)
            masa['ayar'][masa['oyun']][ad] = deger
        else:
            raise Hata('Olmadı.')
        n = koltuk_sayisi(masa)
        for k in range(n, 4):          # ikiliye inince arkada kalan öne geçer
            if masa['koltuk'][k]:
                masa['koltuk'][masa['koltuk'].index(None)], masa['koltuk'][k] = masa['koltuk'][k], None
        masa['bot'] = [None] * 4
        botlari_yerlestir(masa)
    elif tur == 'cikar':
        yer = v.get('yer')
        q = oturan(masa, yer) if type(yer) is int and 0 <= yer < 4 else None
        if not q or q['id'] == pid:
            raise Hata('Olmadı.')
        masa['atilan'].append(q['jeton'])
        koltuktan_kaldir(masa, q['id'])
    return []


def hepsi_hazir(masa):
    return all(p['id'] in masa['hazir'] for p in bagli(masa) if not p['uzak'])


def oyun_hamlesi(masa, p, tur, v, simdi):
    if masa['evre'] != 'oyun':
        raise Hata('Şimdi sırası değil.')
    m = masa['m']
    onceki = (m.sira, getattr(m, 'evre', None))
    olaylar = m.oyna(yeri(masa, p['id']), tur, v)
    p['kacan'] = 0
    return isle(masa, olaylar, onceki, simdi)


def dondu(masa, p, simdi):
    """Uzaktaki oyuncu masaya döndü: elini bottan geri alır."""
    if not p['uzak']:
        return False
    p.update(uzak=False, kacan=0)
    if masa['evre'] == 'oyun' and masa['m'].sira == yeri(masa, p['id']):
        masa['vekil'] = None
        sureyi_kur(masa, 0, simdi)
    return True


def zaman(masa, simdi):
    """Saatin her vuruşunda: süresi gelen işi yapar. Döner: olaylar; bir şey olmadıysa None."""
    if masa['evre'] == 'oyun':
        k = masa['m'].sira
        p = oturan(masa, k)
        if p and not oynatan_bot(masa, k):
            koptu = not p['bagli'] and simdi - p['koptu'] > KOPMA_PAYI
            if koptu or masa['bitis'] and simdi >= masa['bitis']:
                p['kacan'] += 1
                p['uzak'] = koptu or p['kacan'] >= 2
                masa.update(vekil=k, vade=simdi, bitis=None)
        if masa['vade'] is None and oynatan_bot(masa, k):      # oyuncu sırası gelmişken kalktı
            masa['vade'] = simdi + 1
        if masa['vade'] is not None and simdi >= masa['vade']:
            return bot_adimi(masa, simdi)
    elif masa['evre'] == 'elsonu' and (masa['bitis'] and simdi >= masa['bitis'] or masa['hazir'] and hepsi_hazir(masa)):
        return el_baslat(masa, simdi)
    return None


def modelleri_tanimla(db):
    class KiraathaneMasasi(db.Model):
        __tablename__ = 'kiraathane_masasi'
        kod = db.Column(db.String(8), primary_key=True)
        veri = db.Column(db.Text, nullable=False)
        guncellendi = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    return KiraathaneMasasi


class Masalar:
    """Bellekteki masalar, bağlantılar ve saat. Bütün değişiklikler tek kilit altında yapılır (işler çok kısadır)."""

    def __init__(self, app, db, socketio, Model):
        self.app, self.db, self.io, self.Model = app, db, socketio, Model
        self.hepsi, self.baglar, self.sayac = {}, {}, {}      # kod -> masa, sid -> (kod, pid), sid -> [saniye, adet]
        self.son, self.degisen = {}, set()                    # kod -> son hareket, kaydedilecek kodlar
        self.kilit = threading.RLock()
        self.calisiyor = False

    def getir(self, kod):
        with self.kilit:
            if kod in self.hepsi:
                return self.hepsi[kod]
        kayit = self.db.session.get(self.Model, kod) if re.fullmatch(r'\d{5}', kod or '') else None
        if not kayit or kayit.guncellendi < datetime.utcnow() - timedelta(days=KAYIT_OMRU):
            return None
        try:
            masa = yukle(kayit.veri)
        except (KeyError, ValueError, TypeError) as e:        # eski sürümden kalma kayıt
            print(f"⚠️ Kıraathane masası {kod} açılamadı: {e!r}")
            return None
        with self.kilit:
            return self.ekle(self.hepsi.get(kod) or masa)

    def ekle(self, masa):
        self.hepsi[masa['kod']] = masa
        self.son[masa['kod']] = time.time()
        if not self.calisiyor:
            self.calisiyor = True
            self.io.start_background_task(self.saat)
        return masa

    def kaydet(self, kodlar):
        with self.kilit:
            veriler = [(k, sakla(self.hepsi[k])) for k in kodlar if k in self.hepsi]
        with self.app.app_context():
            try:
                for kod, veri in veriler:
                    kayit = self.db.session.get(self.Model, kod) or self.Model(kod=kod)
                    kayit.veri, kayit.guncellendi = veri, datetime.utcnow()
                    self.db.session.add(kayit)
                self.db.session.commit()
            except Exception as e:
                self.db.session.rollback()
                print(f"⚠️ Kıraathane masaları kaydedilemedi: {e!r}")

    def temizle(self):
        with self.app.app_context():
            try:
                self.Model.query.filter(self.Model.guncellendi < datetime.utcnow() - timedelta(days=KAYIT_OMRU)).delete()
                self.db.session.commit()
            except Exception:
                self.db.session.rollback()

    def yay(self, masa, olaylar=(), yalniz=None):
        """Masadakilere (ya da tek bağlantıya) kendi görünümünü ve son olayları yollar."""
        self.degisen.add(masa['kod'])
        simdi = time.time()
        for sid, (kod, pid) in list(self.baglar.items()):
            if kod == masa['kod'] and (not yalniz or sid == yalniz) and pid in masa['insan']:
                self.io.emit('durum', gorunum(masa, pid, simdi, olaylar), to=sid, namespace=ALAN)

    def saat(self):
        tik = 0
        while True:
            self.io.sleep(.2)
            tik += 1
            try:
                self.tik(tik)
            except Exception as e:      # tek masanın hatası saati durdurmasın
                print(f"⚠️ Kıraathane saati: {e!r}")

    def tik(self, tik):
        simdi = time.time()
        for kod in list(self.hepsi):
            with self.kilit:
                masa = self.hepsi.get(kod)
                if not masa:
                    continue
                if not bagli(masa):         # kimse yokken oyun durur
                    if simdi - self.son[kod] > BELLEK_OMRU and kod not in self.degisen:
                        self.hepsi.pop(kod), self.son.pop(kod)
                    continue
                self.son[kod] = simdi
                degisti = self.sahip_denetle(masa, simdi)
                try:
                    olaylar = zaman(masa, simdi)
                except Exception as e:
                    print(f"⚠️ Kıraathane masası {kod} ({masa['oyun']}) lobiye döndü: {e!r}")
                    lobiye_don(masa)
                    olaylar = []
                if degisti or olaylar is not None:
                    self.yay(masa, olaylar or ())
            self.io.sleep(0)                # uzun masa listesi siteyi bekletmesin
        if tik % 50 == 0 and self.degisen:
            kodlar, self.degisen = self.degisen, set()
            self.kaydet(kodlar)
        if tik % 18000 == 50:
            self.temizle()

    def sahip_denetle(self, masa, simdi):
        s = masa['insan'].get(masa['sahip'])
        if s and (s['bagli'] or simdi - s['koptu'] < KOPMA_PAYI):
            return False
        masa['sahip'] = bagli(masa)[0]['id']
        return True

    def yogun(self, sid):
        """Bir bağlantı saniyede 20 olaydan fazlasını yollayamaz."""
        s, simdi = self.sayac.setdefault(sid, [0, 0]), int(time.time())
        if s[0] != simdi:
            s[:] = [simdi, 0]
        s[1] += 1
        return s[1] > 20


def rotalari_kur(app, db, socketio, limiter, Model, kanonik, kod_dolu=lambda kod: False):
    masalar = Masalar(app, db, socketio, Model)
    app.jinja_env.globals['KIRAATHANE_OYUNLARI'] = OYUNLAR

    def uye_adi():
        ad = session.get('kullanici_adi') or ''
        return '' if ad.startswith('Misafir_') else temiz_ad(ad)

    # ------------------------------------------------------------------ sayfalar
    @app.route('/kiraathane')
    def kiraathane():
        return render_template('kiraathane/vitrin.html', bulunamadi=request.args.get('masa'), uye_adi=uye_adi(), kanonik=kanonik)

    def tanitim(oyun):
        return lambda: render_template('kiraathane/tanitim.html', kod=oyun, bilgi=OYUNLAR[oyun], uye_adi=uye_adi(), kanonik=kanonik)

    for _oyun, _b in OYUNLAR.items():
        app.add_url_rule(_b['yol'], 'kiraathane_' + _oyun, tanitim(_oyun))

    @app.route('/kiraathane/kur', methods=['POST'])
    @limiter.limit('20 per minute;200 per hour')
    def kiraathane_kur():
        oyun = request.form.get('oyun')
        if oyun not in OYUNLAR:
            return redirect('/kiraathane')
        if len(masalar.hepsi) >= EN_COK_MASA:
            return redirect('/kiraathane?masa=dolu')
        while True:
            kod = str(random.randint(10000, 99999))
            if not masalar.getir(kod) and not kod_dolu(kod):
                break
        with masalar.kilit:
            masalar.ekle(yeni_masa(kod, oyun, request.form.get('tur') == 'tek'))
        masalar.kaydet([kod])
        return redirect('/kiraathane/%s?kuran=1' % kod, code=303)

    @app.route('/kiraathane/gir')
    @limiter.limit('40 per minute')
    def kiraathane_gir():
        kod = re.sub(r'\D', '', request.args.get('kod', ''))[:5]
        masa = masalar.getir(kod)
        return redirect('/kiraathane/' + kod if masa and not masa['tek'] else '/kiraathane?masa=yok#kod')

    @app.route('/kiraathane/<kod>')
    @limiter.limit('120 per minute')
    def kiraathane_masasi(kod):
        masa = masalar.getir(kod)
        if not masa:
            return redirect('/kiraathane?masa=yok#kod')
        sahip = masa['insan'].get(masa['sahip'])
        yanit = app.make_response(render_template('kiraathane/masa.html', kod=kod, oyun_kodu=masa['oyun'], bilgi=OYUNLAR[masa['oyun']], tek=masa['tek'],
                                                  sahip=sahip['ad'] if sahip else '', uye_adi=uye_adi(), kanonik=kanonik))
        yanit.headers['Cache-Control'] = 'no-store'
        return yanit

    # ------------------------------------------------------------------ canlı bağlantı
    def ad_ayarla(masa, ad):
        ad = temiz_ad(ad) or 'Misafir'
        alinan = {p['ad'].casefold() for p in masa['insan'].values()} | {b.casefold() for b in BOT_ADLARI}
        aday, n = ad, 2
        while aday.casefold() in alinan:
            aday, n = '%s %d' % (ad[:11], n), n + 1
        return aday

    @socketio.on('katil', namespace=ALAN)
    def kiraathane_katil(veri):
        veri = veri if isinstance(veri, dict) else {}
        masa = masalar.getir(str(veri.get('kod')))
        if not masa:
            return {'hata': 'Bu masa kapanmış.', 'bitti': True}
        with masalar.kilit:
            jeton, simdi = veri.get('jeton'), time.time()
            p = next((q for q in masa['insan'].values() if jeton and q['jeton'] == jeton), None)
            if not p:
                if jeton and jeton in masa['atilan']:
                    return {'hata': 'Bu masadan kaldırıldın.', 'bitti': True}
                if masa['tek'] and masa['insan']:
                    return {'hata': 'Bu masa tek kişilik. Birlikte oynamak için özel oda kurun.', 'bitti': True}
                if not temiz_ad(veri.get('ad')):
                    return {'hata': 'Adını yaz.', 'ad_gerek': True}
                k = bos_koltuk(masa)
                if k is None:       # lobide iki dakikadır kopuk duranın yeri verilir
                    eski = next((q for q in masa['insan'].values() if not q['bagli'] and simdi - q['koptu'] > 120), None)
                    if not eski or masa['evre'] != 'lobi':
                        return {'hata': 'Masa dolu.', 'bitti': True}
                    k = yeri(masa, eski['id'])
                    koltuktan_kaldir(masa, eski['id'])
                p = {'id': secrets.token_hex(3), 'jeton': secrets.token_urlsafe(18), 'ad': ad_ayarla(masa, veri['ad']), 'bagli': True, 'koptu': 0,
                     'uzak': False, 'kacan': 0}
                masa['insan'][p['id']] = p
                masa['koltuk'][k] = p['id']
                botlari_yerlestir(masa)
            durmustu = not bagli(masa)
            p['bagli'] = True
            masa['sahip'] = masa['sahip'] or p['id']
            dondu(masa, p, simdi)
            if durmustu or (masa['evre'] == 'oyun' and masa['m'].sira == yeri(masa, p['id'])):
                sureyi_kur(masa, 1.5, simdi)        # oyun beklerken geçen zaman kimseye yazılmaz
            masalar.baglar[request.sid] = (masa['kod'], p['id'])
            masalar.yay(masa)
            return {'jeton': p['jeton']}

    @socketio.on('disconnect', namespace=ALAN)
    def kiraathane_koptu(*_):
        with masalar.kilit:
            masalar.sayac.pop(request.sid, None)
            kod, pid = masalar.baglar.pop(request.sid, (None, None))
            masa = masalar.hepsi.get(kod)
            p = masa and masa['insan'].get(pid)
            if p and (kod, pid) not in masalar.baglar.values():     # aynı kişi iki sekmede açık olabilir
                p['bagli'], p['koptu'] = False, time.time()
                masalar.yay(masa)

    def baglari_kes(masa):
        """Masadan kalkan ya da kaldırılan oyuncuların bağlantısını çözer."""
        for sid, (kod, pid) in list(masalar.baglar.items()):
            if kod == masa['kod'] and pid not in masa['insan']:
                masalar.baglar.pop(sid)
                socketio.emit('cikarildin', {}, to=sid, namespace=ALAN)

    @socketio.on('hamle', namespace=ALAN)
    def kiraathane_hamle(veri):
        if not isinstance(veri, dict) or masalar.yogun(request.sid):
            return {'hata': 'Çok hızlısın, biraz yavaşla.'}
        with masalar.kilit:
            kod, pid = masalar.baglar.get(request.sid, (None, None))
            masa = masalar.hepsi.get(kod)
            p = masa and masa['insan'].get(pid)
            if not p:
                return {'yeniden': True}
            tur, simdi = veri.get('t'), time.time()
            geldi = dondu(masa, p, simdi)
            try:
                if tur == 'ayril':
                    koltuktan_kaldir(masa, pid)
                    olaylar = []
                elif tur == 'buradayim':
                    olaylar = []
                elif tur in ('laf', 'ikram'):
                    return an(masa, p, tur, veri, simdi)
                else:
                    olaylar = masa_hamlesi(masa, p, tur, veri, simdi)
                    if olaylar is None:
                        olaylar = oyun_hamlesi(masa, p, tur, veri, simdi)
            except Uyari as e:
                return {'uyari': str(e)}
            except Hata as e:
                if geldi:
                    masalar.yay(masa)
                return {'hata': str(e)}
            baglari_kes(masa)
            masalar.yay(masa, olaylar)
            return {'tamam': True}

    def an(masa, p, tur, veri, simdi):
        """Oyunu değiştirmeyen anlar: hazır laf ve masaya ısmarlanan çay."""
        if tur == 'laf' and (type(veri.get('i')) is not int or not 0 <= veri['i'] < LAF_SAYISI) or tur == 'ikram' and veri.get('u') not in IKRAMLAR:
            return {'hata': 'Olmadı.'}
        if simdi - p.get('laf', 0) < 2:
            return {'hata': 'Biraz soluklan.'}
        p['laf'] = simdi
        k, n = yeri(masa, p['id']), koltuk_sayisi(masa)
        for sid, (kod, pid) in list(masalar.baglar.items()):
            if kod == masa['kod'] and pid in masa['insan']:
                socketio.emit('an', {'t': tur, 'k': (k - yeri(masa, pid)) % n, 'i': veri.get('i'), 'u': veri.get('u')}, to=sid, namespace=ALAN)
        return {'tamam': True}

    return {'masalar': masalar, 'yollar': ['/kiraathane'] + [b['yol'] for b in OYUNLAR.values()]}
