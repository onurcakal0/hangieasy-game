"""Gündem testleri ve IndexNow.

Gündem: admin bir testi "gündemde" işaretler (derbi, dizi finali, Survivor...). Test 14 gün boyunca ana sayfa
vitrininin başında ve /gundem sayfasında öne çıkar; sitemap'te taze lastmod ile yer alır.

IndexNow: Bing, Yandex, Seznam ve Naver'a "bu sayfa yeni/değişti" bildirimi. Google desteklemez; Google için
sitemap yeterli. Yalnızca INDEXNOW_KEY tanımlıysa çalışır (8-128 karakter, harf/rakam/tire).
    /indexnow.txt                   anahtar dosyası (IndexNow doğrulaması)
    POST /api/indexnow/gunluk       her sabah cron: günün cevap sayfaları, gündem ve yeni testler
"""
import hmac
import os
import re
import threading
from datetime import datetime, timedelta

import requests
from flask import abort, g, jsonify, redirect, render_template, request, url_for

SITE = 'https://www.hangieasy.com'
GUNDEM_GUN = 14
_ANAHTAR_DESENI = re.compile(r'^[A-Za-z0-9-]{8,128}$')


def indexnow_anahtari():
    k = os.environ.get('INDEXNOW_KEY', '').strip()
    return k if _ANAHTAR_DESENI.match(k) else ''


def indexnow_gonder(yollar, arka_planda=True):
    """yollar: ['/oyun/5', ...]. Anahtar yoksa hiçbir şey yapmaz. Dönen: gönderilen adres sayısı."""
    anahtar = indexnow_anahtari()
    adresler = sorted({SITE + y for y in yollar if y and y.startswith('/')})[:10000]
    if not anahtar or not adresler:
        return 0

    def gonder():
        try:
            requests.post('https://api.indexnow.org/indexnow', timeout=10, json={
                'host': 'www.hangieasy.com', 'key': anahtar, 'keyLocation': SITE + '/indexnow.txt', 'urlList': adresler})
        except requests.RequestException:
            pass

    if arka_planda:
        threading.Thread(target=gonder, daemon=True).start()
    else:
        gonder()
    return len(adresler)


def rotalari_kur(app, db, csrf, Oyun, admin_gerekli, cevap_adresleri):
    """cevap_adresleri() -> bugün ve dünün cevap sayfası yolları"""

    def gundem_sorgusu(dil='tr'):
        sinir = datetime.utcnow() - timedelta(days=GUNDEM_GUN)
        q = Oyun.query.filter(Oyun.gundem.is_(True), Oyun.gundem_tarihi >= sinir)
        q = q.filter(Oyun.dil == 'en') if dil == 'en' else q.filter(db.or_(Oyun.dil.is_(None), Oyun.dil != 'en'))
        return q.order_by(Oyun.gundem_tarihi.desc())

    def gundem_testleri(dil='tr', adet=3):
        """Ana sayfa vitrini için son 14 günün gündem testleri."""
        try:
            return gundem_sorgusu(dil).limit(adet).all()
        except Exception:      # sütun henüz yoksa (ilk açılış) vitrin bozulmasın
            db.session.rollback()
            return []

    app.jinja_env.globals['gundem_testleri'] = gundem_testleri

    @app.route('/gundem')
    def gundem_sayfasi():
        g.he_dil = 'tr'
        guncel = gundem_sorgusu('tr').all()
        eski = (Oyun.query.filter(Oyun.gundem.is_(True), Oyun.id.notin_([o.id for o in guncel] or [0]),
                                  db.or_(Oyun.dil.is_(None), Oyun.dil != 'en'))
                .order_by(Oyun.gundem_tarihi.desc()).limit(30).all())
        return render_template('gundem.html', guncel=guncel, eski=eski)

    @app.route('/admin-gundem/<int:oyun_id>', methods=['POST'])
    @admin_gerekli
    def admin_gundem(oyun_id):
        oyun = db.session.get(Oyun, oyun_id) or abort(404)
        oyun.gundem = not oyun.gundem
        if oyun.gundem:
            oyun.gundem_tarihi = datetime.utcnow()
        db.session.commit()
        if oyun.gundem:
            indexnow_gonder(['/oyun/%d' % oyun.id, '/gundem', '/'])
        return redirect(url_for('god_mode') + '#b-test')

    @app.route('/indexnow.txt')
    def indexnow_dosyasi():
        anahtar = indexnow_anahtari()
        if not anahtar:
            abort(404)
        return anahtar, 200, {'Content-Type': 'text/plain; charset=utf-8'}

    @app.route('/api/indexnow/gunluk', methods=['POST'])
    @csrf.exempt
    def indexnow_gunluk():
        beklenen = os.environ.get('BILDIRIM_CRON_TOKEN', '')
        if not (beklenen and hmac.compare_digest(request.headers.get('X-Cron-Token', ''), beklenen)):
            return jsonify(hata='Yetkisiz.'), 403
        if not indexnow_anahtari():
            return jsonify(hata='INDEXNOW_KEY tanımlı değil.'), 503
        yeni = [o.id for o in Oyun.query.filter(db.or_(Oyun.kategori.is_(None), Oyun.kategori != 'Topluluk')).with_entities(Oyun.id).order_by(Oyun.id.desc()).limit(20).all()]
        yollar = (cevap_adresleri() + ['/', '/en', '/gundem', '/gunun-cevabi', '/en/daily-answers',
                                       '/turkiye-ne-kadar-biliyor', '/en/how-much-do-people-know']
                  + ['/oyun/%d' % i for i in yeni] + ['/oyun/%d' % o.id for o in gundem_sorgusu('tr').all()])
        return jsonify(gonderilen=indexnow_gonder(yollar, arka_planda=False))

    return dict(gundem_testleri=gundem_testleri, gundem_sorgusu=gundem_sorgusu)
