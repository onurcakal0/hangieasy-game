"""Haftalık özet e-postası.

Yalnızca profilinden açıkça onay veren (haftalik_eposta = True) ve e-postasını doğrulamış üyelere gider.
Her e-postada tek tıkla abonelikten çıkma linki vardır.
Gönderim: GitHub Actions her pazartesi /api/eposta/haftalik-gonder adresini X-Cron-Token ile çağırır;
her çağrı en fazla PARTI kişiye gönderir, 'kalan' sıfırlanana kadar tekrar çağrılır.
"""
import hmac
import os
import time
from datetime import datetime, timedelta

from flask import jsonify, render_template, request
from itsdangerous import BadSignature, URLSafeSerializer

PARTI = 40
SITE = 'https://www.hangieasy.com'


def _bu_hafta():
    """Türkiye saatine göre bu haftanın pazartesisi (YYYY-AA-GG)."""
    tr = datetime.utcnow() + timedelta(hours=3)
    return (tr - timedelta(days=tr.weekday())).strftime('%Y-%m-%d')


def rotalari_kur(app, db, csrf, limiter, Kullanici, Oyun, OyunSonuc, GunlukSonuc, kullanici_ozeti,
                 aktif_kullanici_getir, eposta_gonder):
    imzaci = URLSafeSerializer(app.config['SECRET_KEY'] or 'yerel', salt='haftalik-eposta-iptal')

    @app.route('/api/haftalik-eposta', methods=['POST'])
    @limiter.limit('30 per hour')
    def haftalik_eposta_tercih():
        ben = aktif_kullanici_getir()
        if not ben:
            return jsonify(hata='Giriş yap.'), 401
        ben.haftalik_eposta = bool((request.get_json(silent=True) or {}).get('acik'))
        db.session.commit()
        return jsonify(acik=ben.haftalik_eposta)

    @app.route('/eposta/iptal/<token>')
    def haftalik_eposta_iptal(token):
        try:
            kid = imzaci.loads(token)
        except BadSignature:
            return render_template('eposta_iptal.html', tamam=False), 400
        k = db.session.get(Kullanici, kid)
        if k:
            k.haftalik_eposta = False
            db.session.commit()
        return render_template('eposta_iptal.html', tamam=True)

    def gunluk_oyunlar():
        return (Oyun.query.filter(Oyun.oyun_modu.in_(('kariyer_yolu', 'dortlu_gruplar', 'gunun_ulkesi')),
                                  db.or_(Oyun.dil.is_(None), Oyun.dil != 'en'))
                .order_by(Oyun.id).all())

    def populer_testler(n=3):
        sinir = datetime.utcnow() - timedelta(days=7)
        return (db.session.query(Oyun).join(OyunSonuc, OyunSonuc.oyun_id == Oyun.id)
                .filter(OyunSonuc.tarih >= sinir, db.or_(Oyun.dil.is_(None), Oyun.dil != 'en'))
                .group_by(Oyun.id).order_by(db.func.count(OyunSonuc.id).desc()).limit(n).all())

    def eposta_html(k, gunlukler, populer):
        ozet = kullanici_ozeti(k.id, Oyun)
        sinir = datetime.utcnow() - timedelta(days=7)
        hafta_cozulen = GunlukSonuc.query.filter(GunlukSonuc.kullanici_id == k.id, GunlukSonuc.tarih >= sinir,
                                                 GunlukSonuc.bildi.is_(True)).count()
        iptal = SITE + '/eposta/iptal/' + imzaci.dumps(k.id)
        return render_template('eposta_haftalik.html', k=k, ozet=ozet, hafta_cozulen=hafta_cozulen,
                               gunlukler=gunlukler, populer=populer, iptal=iptal, site=SITE), iptal

    @app.route('/api/eposta/haftalik-gonder', methods=['POST'])
    @csrf.exempt
    @limiter.limit('60 per hour')
    def haftalik_eposta_gonder():
        beklenen = os.environ.get('BILDIRIM_CRON_TOKEN', '')
        if not beklenen or not hmac.compare_digest(request.headers.get('X-Cron-Token', ''), beklenen):
            return jsonify(hata='Yetkisiz.'), 403
        hafta = _bu_hafta()
        bekleyen = Kullanici.query.filter(
            Kullanici.haftalik_eposta.is_(True), Kullanici.onayli_mi.is_(True),
            db.or_(Kullanici.son_haftalik_eposta.is_(None), Kullanici.son_haftalik_eposta != hafta))
        toplam_bekleyen = bekleyen.count()
        gunlukler, populer = gunluk_oyunlar(), populer_testler()
        gonderilen = hatali = 0
        for k in bekleyen.order_by(Kullanici.id).limit(PARTI).all():
            html, _ = eposta_html(k, gunlukler, populer)
            tamam, _mesaj = eposta_gonder(k.eposta, f'🔥 {k.kullanici_adi}, haftalık HangiEasy özetin', html)
            k.son_haftalik_eposta = hafta  # hata olsa da bu hafta tekrar denenmez (spam riskine karşı)
            db.session.commit()
            gonderilen += 1 if tamam else 0
            hatali += 0 if tamam else 1
            time.sleep(0.6)  # Resend: saniyede en fazla 2 istek
        return jsonify(gonderilen=gonderilen, hatali=hatali, kalan=max(0, toplam_bekleyen - gonderilen - hatali))

    @app.route('/eposta/onizleme')
    def haftalik_eposta_onizleme():
        """Giriş yapmış kullanıcı kendi haftalık e-postasının önizlemesini görür."""
        ben = aktif_kullanici_getir()
        if not ben:
            return 'Giriş yap.', 401
        html, _ = eposta_html(ben, gunluk_oyunlar(), populer_testler())
        return html
