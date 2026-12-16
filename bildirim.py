"""PWA (manifest, service worker) ve günlük bulmaca bildirimleri (Web Push).

Gerekli ortam değişkenleri (sunucudaki .env, asla repoya koyma):
    VAPID_PUBLIC_KEY      tarayıcıya verilen açık anahtar (base64url)
    VAPID_PRIVATE_KEY     gizli anahtar (base64url ya da PEM)
    VAPID_EMAIL           iletişim adresi, örn. mailto:destek@hangieasy.com
    BILDIRIM_CRON_TOKEN   /api/bildirim/gunluk-gonder çağrısını koruyan gizli değer
    TELEGRAM_BOT_TOKEN    (isteğe bağlı) günlük bulmacaları kanala paylaşan botun anahtarı
    TELEGRAM_KANAL_ID     (isteğe bağlı) Türkçe kanal, örn. @hangieasy
    TELEGRAM_KANAL_EN_ID  (isteğe bağlı) İngilizce kanal
    TELEGRAM_KANAL_URL    (isteğe bağlı) sitede gösterilecek kanal linki, örn. https://t.me/hangieasy
Anahtarlar yoksa abonelik düğmesi hiç görünmez; site normal çalışmaya devam eder.
"""
import hmac
from html import escape
import json
import os
from datetime import datetime

import requests
from flask import Response, jsonify, render_template, request, session, url_for

SW_SURUM = 'he-v1'

BILDIRIM_METINLERI = {
    'tr': ('🧩 Günün bulmacaları hazır!', 'Günün futbolcusu, dörtlü gruplar ve günün ülkesi seni bekliyor. Serini bozma 🔥'),
    'en': ('🧩 Today’s puzzles are live!', 'A new footballer, a fresh groups puzzle and a new country are waiting. Keep your streak 🔥'),
}


def modelleri_tanimla(db):
    class BildirimAbonelik(db.Model):
        __tablename__ = 'bildirim_abonelik'
        id = db.Column(db.Integer, primary_key=True)
        endpoint = db.Column(db.String(600), unique=True, nullable=False)
        p256dh = db.Column(db.String(200), nullable=False)
        auth = db.Column(db.String(100), nullable=False)
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=True, index=True)
        dil = db.Column(db.String(5), default='tr')
        tarih = db.Column(db.DateTime, default=datetime.utcnow)

    return BildirimAbonelik


def _anahtar():
    return os.environ.get('VAPID_PUBLIC_KEY', '').strip()


TELEGRAM_BASLIK = {
    'tr': '🧩 <b>Günün bulmacaları hazır!</b>\nSerini bozma 🔥',
    'en': '🧩 <b>Today’s puzzles are live!</b>\nKeep your streak 🔥',
}
TELEGRAM_EMOJI = {'kariyer_yolu': '⚽', 'dortlu_gruplar': '🧩', 'gunun_ulkesi': '🗺️'}


def _cron_yetkili():
    beklenen = os.environ.get('BILDIRIM_CRON_TOKEN', '')
    return bool(beklenen) and hmac.compare_digest(request.headers.get('X-Cron-Token', ''), beklenen)


def rotalari_kur(app, db, BildirimAbonelik, limiter, csrf, oyun_url_bul, gunluk_oyunlari=None):
    """oyun_url_bul(dil) -> bildirime tıklayınca açılacak adres (günün bulmacası).
    gunluk_oyunlari(dil) -> [(oyun_modu, baslik, adres)] Telegram paylaşımı için."""

    app.jinja_env.globals['vapid_acik_anahtar'] = _anahtar
    app.jinja_env.globals['telegram_kanal_url'] = lambda: os.environ.get('TELEGRAM_KANAL_URL', '').strip()

    @app.route('/api/telegram/gunluk-paylas', methods=['POST'])
    @csrf.exempt
    @limiter.limit('6 per hour')
    def telegram_gunluk_paylas():
        if not _cron_yetkili():
            return jsonify({'hata': 'Yetkisiz.'}), 403
        token = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
        if not token or gunluk_oyunlari is None:
            return jsonify({'hata': 'TELEGRAM_BOT_TOKEN tanımlı değil.'}), 503
        sonuc = {}
        for dil, ortam in (('tr', 'TELEGRAM_KANAL_ID'), ('en', 'TELEGRAM_KANAL_EN_ID')):
            kanal = os.environ.get(ortam, '').strip()
            oyunlar = gunluk_oyunlari(dil)
            if not kanal or not oyunlar:
                continue
            satirlar = [TELEGRAM_BASLIK[dil], '']
            satirlar += ['%s <a href="%s">%s</a>' % (TELEGRAM_EMOJI.get(mod, '🎮'), adres, escape(baslik))
                         for mod, baslik, adres in oyunlar]
            try:
                r = requests.post(f'https://api.telegram.org/bot{token}/sendMessage', timeout=10, json={
                    'chat_id': kanal, 'text': '\n'.join(satirlar), 'parse_mode': 'HTML',
                    'disable_web_page_preview': True})
                sonuc[dil] = r.status_code
                if not r.ok:
                    print(f"⚠️ Telegram ({dil}): {r.status_code} {r.text[:200]}")
            except requests.RequestException as e:
                print(f"⚠️ Telegram ({dil}) gönderilemedi: {e!r}")
                sonuc[dil] = 'hata'
        return jsonify({'gonderilen': sonuc})

    @app.route('/manifest.webmanifest')
    def pwa_manifest():
        veri = {
            'name': 'HangiEasy: Günlük Bulmacalar ve Testler',
            'short_name': 'HangiEasy',
            'description': 'Günün futbolcusu, dörtlü gruplar, kişilik testleri ve daha fazlası.',
            'start_url': '/?kaynak=pwa',
            'scope': '/',
            'display': 'standalone',
            'background_color': '#1a1033',
            'theme_color': '#1a1033',
            'lang': 'tr',
            'icons': [
                {'src': '/static/img/pwa/ikon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                {'src': '/static/img/pwa/ikon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                {'src': '/static/img/pwa/ikon-maskable-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'maskable'},
                {'src': '/static/img/pwa/ikon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
            ],
            'shortcuts': [
                {'name': 'English', 'url': '/en', 'icons': [{'src': '/static/img/pwa/ikon-192.png', 'sizes': '192x192'}]},
            ],
        }
        return Response(json.dumps(veri, ensure_ascii=False), mimetype='application/manifest+json',
                         headers={'Cache-Control': 'public, max-age=86400'})

    @app.route('/sw.js')
    def service_worker():
        js = render_template('sw.js', surum=SW_SURUM)
        return Response(js, mimetype='application/javascript',
                        headers={'Cache-Control': 'no-cache', 'Service-Worker-Allowed': '/'})

    @app.route('/cevrimdisi')
    def cevrimdisi():
        return render_template('cevrimdisi.html')

    @app.route('/api/bildirim/anahtar')
    def bildirim_anahtar():
        return jsonify({'anahtar': _anahtar() or None})

    @app.route('/api/bildirim/abone', methods=['POST'])
    @limiter.limit('20 per hour')
    def bildirim_abone():
        veri = request.get_json(silent=True) or {}
        abonelik = veri.get('abonelik') or {}
        endpoint = str(abonelik.get('endpoint') or '')
        anahtarlar = abonelik.get('keys') or {}
        p256dh, auth = str(anahtarlar.get('p256dh') or ''), str(anahtarlar.get('auth') or '')
        if not endpoint.startswith('https://') or len(endpoint) > 600 or not p256dh or not auth \
                or len(p256dh) > 200 or len(auth) > 100:
            return jsonify({'hata': 'Geçersiz abonelik.'}), 400
        dil = 'en' if veri.get('dil') == 'en' else 'tr'
        kayit = BildirimAbonelik.query.filter_by(endpoint=endpoint).first()
        if not kayit:
            kayit = BildirimAbonelik(endpoint=endpoint)
            db.session.add(kayit)
        kayit.p256dh, kayit.auth, kayit.dil = p256dh, auth, dil
        kayit.kullanici_id = session.get('user_id') or kayit.kullanici_id
        db.session.commit()
        return jsonify({'tamam': True})

    @app.route('/api/bildirim/iptal', methods=['POST'])
    @limiter.limit('20 per hour')
    def bildirim_iptal():
        endpoint = str((request.get_json(silent=True) or {}).get('endpoint') or '')
        if endpoint:
            BildirimAbonelik.query.filter_by(endpoint=endpoint).delete()
            db.session.commit()
        return jsonify({'tamam': True})

    @app.route('/api/bildirim/gunluk-gonder', methods=['POST'])
    @csrf.exempt
    @limiter.limit('6 per hour')
    def bildirim_gunluk_gonder():
        if not _cron_yetkili():
            return jsonify({'hata': 'Yetkisiz.'}), 403
        gizli, eposta = os.environ.get('VAPID_PRIVATE_KEY', ''), os.environ.get('VAPID_EMAIL', '')
        if not gizli or not eposta:
            return jsonify({'hata': 'VAPID anahtarları tanımlı değil.'}), 503
        try:
            from pywebpush import webpush, WebPushException
        except ImportError:
            return jsonify({'hata': 'pywebpush kurulu değil.'}), 503

        gonderilen = silinen = hatali = 0
        for kayit in BildirimAbonelik.query.all():
            baslik, govde = BILDIRIM_METINLERI.get(kayit.dil or 'tr', BILDIRIM_METINLERI['tr'])
            yuk = json.dumps({'baslik': baslik, 'govde': govde, 'url': oyun_url_bul(kayit.dil or 'tr')},
                             ensure_ascii=False)
            try:
                webpush(subscription_info={'endpoint': kayit.endpoint,
                                           'keys': {'p256dh': kayit.p256dh, 'auth': kayit.auth}},
                        data=yuk, vapid_private_key=gizli, vapid_claims={'sub': eposta}, ttl=12 * 3600)
                gonderilen += 1
            except WebPushException as e:
                kod = getattr(getattr(e, 'response', None), 'status_code', None)
                if kod in (404, 410):  # abonelik artık geçersiz
                    db.session.delete(kayit)
                    silinen += 1
                else:
                    hatali += 1
            except Exception as e:  # tek bir kötü kayıt tüm gönderimi durdurmasın
                print(f"⚠️ Bildirim gönderilemedi: {e!r}")
                hatali += 1
        db.session.commit()
        print(f"🔔 Günlük bildirim: {gonderilen} gönderildi, {silinen} silindi, {hatali} hata.")
        return jsonify({'gonderilen': gonderilen, 'silinen': silinen, 'hatali': hatali})
