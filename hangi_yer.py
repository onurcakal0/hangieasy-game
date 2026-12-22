"""Hangi Yer? oyun modu: fotoğrafa bak, haritaya iğne bırak, yılı seç.

Fotoğraf paketleri sitenin normal testleridir (Oyun.oyun_modu='hangi_yer', içerik Oyun.icerik JSON'unda):
  {'ayar': 'ikisi'|'konum'|'yil', 'bolge': 'dunya'|'turkiye', 'tema': '...', 'yil_soru': '...', 'yil_aralik': [ilk, son],
   'fotolar': [{'no': 1, 'img': url, 'ad': ..., 'yer': ..., 'lat': .., 'lng': .., 'yil': .., 'bilgi': .., 'kredi': .., 'lisans': .., 'kaynak': ..}]}

Cevaplar tarayıcıya hiç gönderilmez: puanı sunucu hesaplar, turun durumu imzalı bir jetonda taşınır.
"""
import io
import json
import math
import os
import random
import time
import uuid

from flask import jsonify, render_template, request
from itsdangerous import BadSignature, URLSafeTimedSerializer

MOD = 'hangi_yer'
KATEGORI = 'Hangi Yer?'
TUR = 5
SURE = 120
TUR_PUANI = 1000
HIZ_PAYI = .1                                   # puanın en çok %10'u hızdan gelir
AYARLAR = {'ikisi': 'Konum ve yıl', 'konum': 'Yalnızca konum', 'yil': 'Yalnızca yıl'}
OLCEK = {'dunya': (15, 1500), 'turkiye': (5, 220)}   # (tam puan sayılan km, puanın e'de birine düştüğü km)

TEMALAR = [('gezi', '🧭', 'Gezi'), ('tarih', '📜', 'Tarih'), ('turkiye', '🇹🇷', 'Türkiye'), ('mimarlik', '🏛️', 'Mimarlık'),
           ('doga', '🏔️', 'Doğa'), ('spor', '🏟️', 'Spor'), ('yemek', '🍜', 'Yemek'), ('uzay', '🛰️', 'Uzay'),
           ('teknoloji', '🎮', 'Oyun ve teknoloji'), ('diger', '✨', 'Diğer')]


# ------------------------------------------------------------------ hazır paketler
def _paketleri_oku():
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hangi_yer_paketleri.json')
    with open(yol, encoding='utf-8') as f:
        return json.load(f)


PAKETLER = _paketleri_oku()
TESTLER = [{'baslik': p['baslik'], 'oyun_modu': MOD, 'kategori': KATEGORI, 'aciklama': p['aciklama'],
            'resim': p['kapak'], 'icerik': p['icerik']} for p in PAKETLER]
BOLUMLER = {p['baslik']: [tuple(p['bolum'])] for p in PAKETLER}


# ------------------------------------------------------------------ puan
def mesafe_km(a_lat, a_lng, b_lat, b_lng):
    """İki nokta arasındaki kuş uçuşu mesafe."""
    f1, f2 = math.radians(a_lat), math.radians(b_lat)
    h = (math.sin((f2 - f1) / 2) ** 2
         + math.cos(f1) * math.cos(f2) * math.sin(math.radians(b_lng - a_lng) / 2) ** 2)
    return 12742.0176 * math.asin(math.sqrt(min(1, h)))


def tur_puani(icerik, foto, ayar, lat, lng, yil, sure):
    """Bir turun puanı. Verilmeyen tahmin (None) sıfır sayılır."""
    pay = {'ikisi': (.5, .5), 'konum': (1, 0), 'yil': (0, 1)}[ayar]
    s = {'konum': 0, 'yil': 0, 'hiz': 0, 'mesafe': None, 'yil_fark': None}
    konum = yil_d = 0
    if pay[0] and lat is not None and lng is not None:
        tam, olcek = OLCEK.get(icerik.get('bolge'), OLCEK['dunya'])
        tam = max(tam, foto.get('capi') or 0)      # göl, ada, çöl gibi geniş yerlerde tolerans
        km = mesafe_km(lat, lng, foto['lat'], foto['lng'])
        s['mesafe'] = round(km, 1) if km < 10 else round(km)
        konum = math.exp(-max(0, km - tam) / olcek)
    if pay[1] and yil is not None:
        ilk, son = yil_araligi(icerik)
        s['yil_fark'] = abs(yil - foto['yil'])
        yil_d = math.exp(-s['yil_fark'] / max(4, (son - ilk) / 11))
    ana = TUR_PUANI * (1 - HIZ_PAYI)
    s['konum'], s['yil'] = round(ana * pay[0] * konum), round(ana * pay[1] * yil_d)
    kalan = max(0, SURE - sure) / SURE
    s['hiz'] = round(TUR_PUANI * HIZ_PAYI * (pay[0] * konum + pay[1] * yil_d) * min(1, kalan * 1.15))
    s['puan'] = s['konum'] + s['yil'] + s['hiz']
    return s


def yil_araligi(icerik):
    a = icerik.get('yil_aralik') or []
    return (int(a[0]), int(a[1])) if len(a) == 2 else (1860, time.gmtime().tm_year)


def ayarlar(icerik):
    """Bu pakette oynanabilen ayarlar. Yalnızca konum paketi yıl sormaz, tersi de öyle."""
    return ['ikisi', 'konum', 'yil'] if icerik.get('ayar', 'ikisi') == 'ikisi' else [icerik['ayar']]


def sayfa_icerigi(icerik):
    """Oyun sayfasına yazılabilecek, cevap içermeyen bölüm."""
    fotolar = icerik.get('fotolar') or []
    if not fotolar:
        return {}
    ilk, son = yil_araligi(icerik)
    return {'ayar': icerik.get('ayar', 'ikisi'), 'ayarlar': ayarlar(icerik), 'bolge': icerik.get('bolge', 'dunya'),
            'yil_soru': icerik.get('yil_soru') or 'Fotoğraf hangi yıl çekildi?', 'yil_aralik': [ilk, son],
            'foto_sayisi': len(fotolar), 'tur': min(TUR, len(fotolar)), 'sure': SURE, 'tur_puani': TUR_PUANI}


# ------------------------------------------------------------------ kullanıcı paketleri
def icerik_dogrula(veri, metin, adet):
    """Düzenleyiciden gelen paket. metin/adet: yeni_modlar'daki denetleyiciler."""
    ayar = veri.get('ayar') if veri.get('ayar') in AYARLAR else 'ikisi'
    bolge = veri.get('bolge') if veri.get('bolge') in OLCEK else 'dunya'
    bu_yil = time.gmtime().tm_year
    fotolar, gorulen = [], set()
    for i, f in enumerate(adet(veri.get('fotolar'), 'fotoğraf', TUR, 40), 1):
        if not isinstance(f, dict):
            raise ValueError('%d. fotoğraf bozuk.' % i)
        img = str(f.get('img') or '')
        if not _yuklenen_mi(img):
            raise ValueError('%d. fotoğraf yüklenmemiş.' % i)
        if img in gorulen:
            raise ValueError('%d. fotoğraf iki kez eklenmiş.' % i)
        gorulen.add(img)
        yeni = {'no': i, 'img': img, 'ad': metin(f.get('ad'), '%d. fotoğrafın adı' % i, 1, 80),
                'bilgi': metin(f.get('bilgi'), 'Bilgi', 0, 240), 'kredi': metin(f.get('kredi'), 'Fotoğraf sahibi', 0, 80)}
        if ayar != 'yil':
            lat, lng = _sayi(f.get('lat'), 90), _sayi(f.get('lng'), 180)
            if lat is None or lng is None:
                raise ValueError('%d. fotoğrafın yerini haritada işaretle.' % i)
            yeni.update(lat=round(lat, 5), lng=round(lng, 5))
        if ayar != 'konum':
            yil = f.get('yil')
            try:
                yil = int(yil)
            except (TypeError, ValueError, OverflowError):
                yil = 0
            if not 1800 <= yil <= bu_yil:
                raise ValueError('%d. fotoğrafın yılı 1800 ile %d arasında olmalı.' % (i, bu_yil))
            yeni['yil'] = yil
        fotolar.append(yeni)
    temiz = {'ayar': ayar, 'bolge': bolge, 'tema': 'turkiye' if bolge == 'turkiye' else 'diger', 'fotolar': fotolar,
             'yil_soru': metin(veri.get('yil_soru'), 'Yıl sorusu', 0, 60)}
    if ayar != 'konum':
        ilk = min(f['yil'] for f in fotolar)
        temiz['yil_aralik'] = [min(1860, ilk) if ilk < 1950 else 1950, bu_yil]
    return temiz


def _sayi(x, sinir):
    """Sonlu ve ±sinir içinde bir sayı ya da None."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return None
    try:
        x = float(x)
    except OverflowError:
        return None
    return x if math.isfinite(x) and abs(x) <= sinir else None


_DEPO = {'onek': None}


def _yuklenen_mi(url):
    """Yalnızca bu sitenin deposuna Hangi Yer? düzenleyicisinden yüklenen görseller."""
    onek = _DEPO['onek']
    return bool(onek and url.startswith(onek) and len(url) < 400 and not set(url) & set(' "\'<>\\'))


# ------------------------------------------------------------------ rotalar
def rotalari_kur(app, db, Oyun, limiter, icerik_getir, duzenleyebilir_mi, depo_getir, kimlik):
    imzaci = URLSafeTimedSerializer(app.config['SECRET_KEY'] or 'gelistirme', salt='hangi-yer')

    def paket(oyun_id):
        if type(oyun_id) is not int or not 0 < oyun_id < 2 ** 31:
            return None, None
        oyun = db.session.get(Oyun, oyun_id)
        if not oyun or oyun.oyun_modu != MOD:
            return None, None
        return oyun, icerik_getir(oyun)

    def veri_al():
        v = request.get_json(silent=True)
        return v if isinstance(v, dict) else {}

    @app.route('/hangi-yer')
    def hangi_yer():
        paketler = []
        for o in Oyun.query.filter_by(oyun_modu=MOD).order_by(Oyun.id.desc()).all():
            i = icerik_getir(o)
            n = len(i.get('fotolar') or [])
            if n < TUR:
                continue
            paketler.append({'id': o.id, 'baslik': o.baslik, 'aciklama': o.aciklama or '', 'resim': o.resim_url or i['fotolar'][0]['img'],
                             'oynanma': o.oynanma_sayisi or 0, 'n': n, 'tema': i.get('tema', 'diger'), 'ayar': i.get('ayar', 'ikisi'),
                             'secki': o.olusturan_id is None,
                             'yapan': o.olusturan.kullanici_adi if o.olusturan else 'HangiEasy'})
        paketler.sort(key=lambda p: (-p['oynanma'], p['id']))
        ilk = next((p for p in paketler if p['secki'] and p['tema'] == 'gezi'), paketler[0] if paketler else None)
        kullanilan = {p['tema'] for p in paketler}
        return render_template('hangi_yer.html', paketler=paketler, ilk=ilk, ayar_adlari=AYARLAR,
                               temalar=[t for t in TEMALAR if t[0] in kullanilan],
                               liste_ld=[{'@type': 'ListItem', 'position': i, 'name': p['baslik'], 'url': 'https://www.hangieasy.com/oyun/%d' % p['id']}
                                         for i, p in enumerate((p for p in paketler if p['secki']), 1)])

    @app.route('/hangi-yer/kaynaklar')
    def hangi_yer_kaynaklar():
        return render_template('hangi_yer_kaynaklar.html', paketler=PAKETLER)

    @app.route('/api/hangi-yer/basla', methods=['POST'])
    @limiter.limit('30 per minute;400 per hour', key_func=kimlik)
    def hangi_yer_basla():
        v = veri_al()
        oyun, icerik = paket(v.get('oyun_id'))
        fotolar = (icerik or {}).get('fotolar') or []
        if not oyun or not fotolar:
            return jsonify(hata='Bu paket bulunamadı.'), 404
        ayar = v.get('ayar') if v.get('ayar') in ayarlar(icerik) else ayarlar(icerik)[0]
        # Son oyunlarda görülen kareler mümkün oldukça tekrar gelmesin
        gorulen = [n for n in v['gorulen'][-200:] if type(n) is int] if isinstance(v.get('gorulen'), list) else []
        sira = {n: i for i, n in enumerate(gorulen)}
        karisik = random.sample(fotolar, len(fotolar))
        karisik.sort(key=lambda f: sira.get(f['no'], -1))
        secilen = karisik[:TUR]
        random.shuffle(secilen)
        jeton = imzaci.dumps({'o': oyun.id, 'a': ayar, 'f': [f['no'] for f in secilen], 't': 0, 's': 0})
        return jsonify(jeton=jeton, ayar=ayar, fotolar=[{'no': f['no'], 'img': f['img']} for f in secilen])

    @app.route('/api/hangi-yer/tahmin', methods=['POST'])
    @limiter.limit('60 per minute;1500 per hour', key_func=kimlik)
    def hangi_yer_tahmin():
        v = veri_al()
        try:
            j, basladi = imzaci.loads(str(v.get('jeton') or '')[:600], max_age=6 * 3600, return_timestamp=True)
        except BadSignature:
            return jsonify(hata='Oyunun süresi dolmuş. Yeniden başlatman gerekiyor.'), 400
        oyun, icerik = paket(j['o'])
        foto = next((f for f in (icerik or {}).get('fotolar') or [] if j['t'] < len(j['f']) and f['no'] == j['f'][j['t']]), None)
        if not foto:
            return jsonify(hata='Bu paket değişmiş. Yeniden başlatman gerekiyor.'), 400
        lat, lng = _sayi(v.get('lat'), 90), _sayi(v.get('lng'), 100000)
        if lng is not None:
            lng = (lng + 180) % 360 - 180
        yil = v.get('yil') if type(v.get('yil')) is int and 0 < v['yil'] < 3000 else None
        sure = _sayi(v.get('sure'), 1e6)
        s = tur_puani(icerik, foto, j['a'], lat, lng, yil, SURE if sure is None or sure < 0 else sure)
        j['t'] += 1
        j['s'] += s['puan']
        bitti = j['t'] >= len(j['f'])
        dogru = {k: foto.get(k) for k in ('ad', 'yer', 'lat', 'lng', 'yil', 'bilgi', 'kredi', 'lisans', 'kaynak') if foto.get(k) is not None}
        if j['a'] == 'konum' and icerik.get('ayar') != 'ikisi':
            dogru.pop('yil', None)
        return jsonify(jeton=None if bitti else imzaci.dumps(j), bitti=bitti, toplam=j['s'], dogru=dogru, **s)

    @app.route('/api/hangi-yer/foto/<int:oyun_id>', methods=['POST'])
    @limiter.limit('150 per hour', key_func=kimlik)
    def hangi_yer_foto(oyun_id):
        """Düzenleyiciden fotoğraf yükleme: küçültür, WebP yapar, konum ve cihaz bilgisini (EXIF) siler."""
        oyun, _ = paket(oyun_id)
        if not oyun or not duzenleyebilir_mi(oyun):
            return jsonify(hata='Bu testi düzenleme yetkin yok.'), 403
        dosya = request.files.get('foto')
        ham = dosya.read(15 * 1024 * 1024 + 1) if dosya else b''
        if not ham:
            return jsonify(hata='Fotoğraf seçilmedi.'), 400
        if len(ham) > 15 * 1024 * 1024:
            return jsonify(hata='Fotoğraf en fazla 15 MB olabilir.'), 400
        try:
            from PIL import Image, ImageOps
            im = Image.open(io.BytesIO(ham), formats=('JPEG', 'PNG', 'WEBP'))
            if im.width * im.height > 60_000_000:
                return jsonify(hata='Fotoğrafın çözünürlüğü çok yüksek.'), 400
            if min(im.size) < 300:
                return jsonify(hata='Fotoğraf çok küçük: kısa kenarı en az 300 piksel olmalı.'), 400
            im = ImageOps.exif_transpose(im).convert('RGB')
            im.thumbnail((1400, 1400))
            cikti = io.BytesIO()
            im.save(cikti, 'WEBP', quality=78)
        except Exception:
            return jsonify(hata='Bu dosya açılamadı. JPG, PNG ya da WebP yükle.'), 400
        depo = depo_getir()
        ad = 'hy_%s.webp' % uuid.uuid4().hex
        for deneme in range(3):
            try:
                depo.upload(ad, cikti.getvalue(), {'content-type': 'image/webp', 'x-upsert': 'true'})
                return jsonify(img=depo.get_public_url(ad).rstrip('?'))
            except Exception as e:
                print(f"⚠️ Hangi Yer? fotoğrafı yüklenemedi ({deneme + 1}/3): {e!r}")
                time.sleep(.6)
        return jsonify(hata='Fotoğraf şu anda yüklenemedi, biraz sonra tekrar dene.'), 502

    try:
        _DEPO['onek'] = depo_getir().get_public_url('hy_').rstrip('?')
    except Exception as e:
        print(f"⚠️ Hangi Yer? deposu hazırlanamadı: {e!r}")
