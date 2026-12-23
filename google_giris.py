"""Google ile giriş (OAuth 2.0 yetkilendirme kodu akışı).

Çalışması için sunucudaki .env dosyasında GOOGLE_CLIENT_ID ve GOOGLE_CLIENT_SECRET olmalı; yoksa düğme hiç görünmez.
Google konsolunda izin verilen dönüş adresi: https://www.hangieasy.com/giris/google/donus

    GET      /giris/google          Google'a yönlendir
    GET      /giris/google/donus    dönüş: hesabı bul, bağla ya da yeni üyelik adımına geç
    GET/POST /giris/google/tamamla  yeni üye: kullanıcı adı, doğum tarihi, sözleşme onayı
"""
import base64
import hashlib
import os
import re
import secrets
from datetime import date, datetime
from urllib.parse import urlencode

import requests
from flask import flash, g, redirect, render_template, request, session, url_for
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash

YETKI = 'https://accounts.google.com/o/oauth2/v2/auth'
JETON = 'https://oauth2.googleapis.com/token'
BILGI = 'https://openidconnect.googleapis.com/v1/userinfo'
KADI = re.compile(r'^[A-Za-z0-9_.çğıöşüÇĞİÖŞÜ]{3,20}$')


def acik():
    return bool(os.environ.get('GOOGLE_CLIENT_ID', '').strip() and os.environ.get('GOOGLE_CLIENT_SECRET', '').strip())


def modelleri_tanimla(db):
    class GoogleHesap(db.Model):
        __tablename__ = 'google_hesap'
        sub = db.Column(db.String(64), primary_key=True)        # Google'ın değişmeyen kullanıcı kimliği
        kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False, unique=True)
        tarih = db.Column(db.DateTime, default=datetime.utcnow)
    return GoogleHesap


def rotalari_kur(app, db, limiter, Kullanici, GoogleHesap, kanonik_site, sonraki_sayfa):
    app.jinja_env.globals['google_giris_acik'] = acik

    def donus_adresi():
        yerel = request.host.split(':')[0] in ('localhost', '127.0.0.1')
        return url_for('google_donus', _external=True) if yerel else kanonik_site + '/giris/google/donus'

    def olmadi(mesaj='Google ile giriş tamamlanamadı. Tekrar dene.'):
        flash(mesaj, 'error')
        return redirect(url_for('giris'))

    def oturum_ac(k):
        session.pop('google_yeni', None)
        session.pop('onay_bekleyen_eposta', None)
        session['kullanici_adi'], session['onayli_mi'], session['rol'] = k.kullanici_adi, bool(k.onayli_mi), k.rol or 'uye'
        return redirect(sonraki_sayfa() or url_for('dashboard'))

    @app.route('/giris/google')
    @limiter.limit('20 per minute')
    def google_giris():
        if not acik():
            return redirect(url_for('giris'))
        dogrulayici = secrets.token_urlsafe(48)
        session['google_durum'], session['google_pkce'] = secrets.token_urlsafe(24), dogrulayici
        ozet = base64.urlsafe_b64encode(hashlib.sha256(dogrulayici.encode()).digest()).rstrip(b'=').decode()
        return redirect(YETKI + '?' + urlencode(dict(
            client_id=os.environ['GOOGLE_CLIENT_ID'].strip(), redirect_uri=donus_adresi(), response_type='code',
            scope='openid email profile', state=session['google_durum'], code_challenge=ozet, code_challenge_method='S256',
            prompt='select_account')))

    @app.route('/giris/google/donus')
    @limiter.limit('20 per minute')
    def google_donus():
        durum, dogrulayici = session.pop('google_durum', None), session.pop('google_pkce', None)
        if not acik() or not durum or not secrets.compare_digest(durum.encode(), request.args.get('state', '').encode()):
            return olmadi()
        if request.args.get('error') or not request.args.get('code'):
            return olmadi('Google ile giriş iptal edildi.')
        try:
            j = requests.post(JETON, timeout=10, data=dict(
                code=request.args['code'], client_id=os.environ['GOOGLE_CLIENT_ID'].strip(),
                client_secret=os.environ['GOOGLE_CLIENT_SECRET'].strip(), redirect_uri=donus_adresi(),
                grant_type='authorization_code', code_verifier=dogrulayici)).json()
            b = requests.get(BILGI, timeout=10, headers={'Authorization': 'Bearer ' + j['access_token']}).json()
            sub, eposta = str(b['sub'])[:64], str(b['email']).strip().lower()
        except (requests.RequestException, ValueError, KeyError, TypeError) as e:
            print(f"⚠️ Google girişi: {type(e).__name__}")
            return olmadi()
        if b.get('email_verified') is not True:
            return olmadi('Google hesabındaki e-posta doğrulanmamış.')
        bag = db.session.get(GoogleHesap, sub)
        if bag:
            k = db.session.get(Kullanici, bag.kullanici_id)
            if k:
                return oturum_ac(k)
            db.session.delete(bag)
            db.session.commit()
        k = Kullanici.query.filter(db.func.lower(Kullanici.eposta) == eposta).first()
        if k:
            if GoogleHesap.query.filter_by(kullanici_id=k.id).first():
                return olmadi('Bu e-posta başka bir Google hesabına bağlı. Şifrenle giriş yap.')
            if not k.onayli_mi:
                # E-posta hiç doğrulanmamıştı: hesabı başkası açmış olabilir. Asıl sahibi geldi, eski şifre geçersiz olur.
                k.sifre_hash = generate_password_hash(secrets.token_urlsafe(32), method='pbkdf2:sha256')
                k.onayli_mi, k.onay_kodu = True, None
                k.he_coin = (k.he_coin or 0) + 100
            db.session.add(GoogleHesap(sub=sub, kullanici_id=k.id))
            db.session.commit()
            return oturum_ac(k)
        session['google_yeni'] = dict(sub=sub, eposta=eposta[:120], ad=' '.join(str(b.get('name') or '').split())[:100])
        return redirect(url_for('google_tamamla'))

    @app.route('/giris/google/tamamla', methods=['GET', 'POST'])
    @limiter.limit('10 per minute', methods=['POST'])
    def google_tamamla():
        yeni = session.get('google_yeni')
        if not yeni:
            return redirect(url_for('giris'))
        g.he_dil = 'en' if session.get('giris_dil') == 'en' else 'tr'
        L = lambda tr, en: en if g.he_dil == 'en' else tr
        hata, kadi = None, (request.form.get('kullanici_adi') or '').strip()
        if request.method == 'POST':
            try:
                dogum = date.fromisoformat(request.form.get('dogum_tarihi') or '')
            except ValueError:
                dogum = None
            bugun = date.today()
            if not KADI.match(kadi) or kadi.lower().startswith('misafir_'):
                hata = L('Kullanıcı adı 3-20 karakter olmalı; harf, rakam, nokta ve alt çizgi kullanabilirsin.', 'Use 3-20 characters: letters, numbers, dots and underscores.')
            elif not dogum or dogum.year < 1900 or bugun.year - dogum.year - ((bugun.month, bugun.day) < (dogum.month, dogum.day)) < 13:
                hata = L('Üye olmak için en az 13 yaşında olmalısın.', 'You must be at least 13 to sign up.')
            elif not request.form.get('sartlar_kabul'):
                hata = L('Devam etmek için sözleşmeyi onaylamalısın.', 'Please accept the terms to continue.')
            elif Kullanici.query.filter(db.func.lower(Kullanici.kullanici_adi) == kadi.lower()).first():
                hata = L('Bu kullanıcı adı alınmış. Başka bir tane dene.', 'That username is taken. Try another one.')
            else:
                k = Kullanici(ad_soyad=yeni['ad'] or kadi, kullanici_adi=kadi, eposta=yeni['eposta'], dogum_tarihi=dogum.isoformat(),
                              sifre_hash=generate_password_hash(secrets.token_urlsafe(32), method='pbkdf2:sha256'),
                              onayli_mi=True, he_coin=150)       # e-posta doğrulaması ödülü (100) dahil
                try:
                    db.session.add(k)
                    db.session.flush()
                    db.session.add(GoogleHesap(sub=yeni['sub'], kullanici_id=k.id))
                    db.session.commit()
                    return oturum_ac(k)
                except IntegrityError:
                    db.session.rollback()
                    hata = L('Bu e-posta ya da kullanıcı adı az önce alındı. Tekrar dene.', 'That email or username was just taken. Try again.')
        return render_template('ozellik/google_tamamla.html', yeni=yeni, hata=hata, kadi=kadi)
