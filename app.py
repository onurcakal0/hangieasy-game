import gevent.monkey
gevent.monkey.patch_all()

import os
import time
import uuid
import random
import secrets
from types import SimpleNamespace
from test_icerikleri import MOD_REHBERLERI, MOD_REHBERLERI_EN, TEST_YAZILARI, adaylari_cikar
import re
import string
import threading
from datetime import date

# --- FLASK VE EKLENTİLER ---
from markupsafe import Markup
from flask import Flask, render_template, jsonify, request, redirect, url_for, session, flash, send_from_directory, g
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from flask_socketio import SocketIO, emit, join_room
from flask_cors import CORS
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import requests
import json

# --- GÜVENLİK VE ARAÇLAR ---
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from itsdangerous import URLSafeTimedSerializer, URLSafeSerializer, SignatureExpired, BadSignature
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

# --- DIŞ SERVİSLER ---
from supabase import create_client, Client
import stripe

# 🛡️ 1. GİZLİ KASAYI AÇ (.env dosyasını okur)
load_dotenv()

# 🚀 2. MOTORU ÇALIŞTIR
app = Flask(__name__)


@app.url_defaults
def _statik_surum(endpoint, values):
    """url_for('static', ...) adreslerine dosya değişim zamanını ekler (?v=...).
    Dosya güncellenince adres değişir; tarayıcı/Cloudflare eski kopyayı kullanmaz."""
    if endpoint != 'static' or 'v' in values or not values.get('filename'):
        return
    try:
        values['v'] = int(os.stat(os.path.join(app.static_folder, values['filename'])).st_mtime)
    except OSError:
        pass

# --- 🔐 GÜVENLİK VE UYGULAMA AYARLARI ---
# İki farklı secret key vardı, onları kasadan çekip tek bir mühürde birleştirdik.
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.secret_key = app.config['SECRET_KEY']

# Oturum çerezleri güvenliği (Session Cookie Security)
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# CSRF Koruması
csrf = CSRFProtect(app)

# Rate Limiting (Kaba Kuvvet Koruması - sadece belirtilen rotalara uygulanır)
def istemci_ip():
    """Ziyaretçinin gerçek IP'si. Site Cloudflare + nginx arkasında: uygulamaya her istek 127.0.0.1'den
    gelir; o adres kullanılırsa istek limitleri kişi başı değil bütün site için ortak olur."""
    ip = get_remote_address()
    if ip in ('127.0.0.1', '::1'):
        vekil = request.headers.get('CF-Connecting-IP') or request.headers.get('X-Forwarded-For', '').split(',')[-1]
        return vekil.strip()[:64] or ip
    return ip


limiter = Limiter(
    istemci_ip,
    app=app,
    default_limits=[],
    storage_uri="memory://"
)
# --- 📧 HANGIEASY POSTACI (RESEND API) ---
def eposta_hazirla(baslik, paragraflar, dipnot, simge='👋', kod=None, odul=None, buton=None, onizleme=''):
    """Üyelere giden e-postaların ortak tasarımı. Döner: (html, düz metin)."""
    site = 'https://www.hangieasy.com'
    # render_template değil: bağlam işleyicileri veritabanına gider, e-posta beklerken bağlantı tutulmasın
    html = app.jinja_env.get_template('eposta.html').render(
        baslik=baslik, paragraflar=paragraflar, dipnot=dipnot, simge=simge, kod=kod, odul=odul, buton=buton,
        onizleme=onizleme or paragraflar[0], site=site)
    satirlar = [baslik, *paragraflar, kod, odul, buton and '%s: %s' % buton, dipnot, site]
    return html, '\n\n'.join(x for x in satirlar if x)


def onay_epostasi(kullanici_adi, kod, yeni=False):
    """Onay kodu e-postası: (konu, html, düz metin)."""
    html, metin = eposta_hazirla(
        'Yeni kodun hazır' if yeni else 'Aramıza hoş geldin, %s!' % kullanici_adi,
        ['Merhaba %s, hesabını onaylamak için bu kodu siteye yaz.' % kullanici_adi if yeni
         else 'Hesabını onaylamak için bu kodu siteye yaz.'],
        'Bu kod sana özel, kimseyle paylaşma. Kaydı sen yapmadıysan bu e-postayı yok sayabilirsin.',
        simge='🔑' if yeni else '🎉', kod=kod, odul='Onaylayınca 100 HE-Coin hesabında.',
        onizleme='Onay kodun: %s' % kod)
    return '%s HangiEasy onay kodun' % kod, html, metin


def send_email_via_resend(to_email, subject, html_content, metin=None):
    api_key = os.getenv('RESEND_API_KEY')
    if not api_key:
        print("❌ RESEND_API_KEY bulunamadı! Lütfen Vercel veya .env'ye ekleyin.")
        return False, "Sistemde API anahtarı eksik."
        
    url = "https://api.resend.com/emails"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "from": "HangiEasy <noreply@hangieasy.com>",
        "to": [to_email],
        "subject": subject,
        "html": html_content
    }
    if metin:
        data["text"] = metin
    
    try:
        for deneme in range(3):
            response = requests.post(url, headers=headers, json=data, timeout=10)
            # Aynı saniyede çok kayıt gelirse Resend 429 döner; günlük kota dolduysa beklemek işe yaramaz
            if response.status_code != 429 or 'quota' in response.text or deneme == 2:
                break
            time.sleep(1 + random.random())
        response.raise_for_status()
        print(f"✅ Resend API ile e-posta gönderildi: {to_email}")
        return True, "E-posta başarıyla gönderildi."
    except requests.exceptions.RequestException as e:
        error_detail = ""
        if hasattr(e, 'response') and e.response is not None:
            error_detail = e.response.text
        print(f"❌ Resend API Hatası: {e} - {error_detail}")
        return False, f"Resend API Hatası: {error_detail}"
# --- 💾 YEREL VERİTABANI (SQLITE) VE KLASÖR AYARLARI ---
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif', 'mp3', 'wav', 'ogg'}
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# 🚀 3. EKLENTİLERİ MOTORA BAĞLA

# Mail config removed
CORS(app)
s = URLSafeTimedSerializer(app.config['SECRET_KEY'])
socketio = SocketIO(app, cors_allowed_origins="*")

# --- 🥷 4. SUPABASE BULUT DEPOLAMA AYARLARI ---
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# --- 💳 5. STRIPE GLOBAL ÖDEME ALTYAPISI ---
STRIPE_PUBLIC_KEY = os.getenv('STRIPE_PUBLIC_KEY')
stripe.api_key = os.getenv('STRIPE_SECRET_KEY')

# --- BUNDAN SONRASI SENİN MODELLERİNLE (class Kullanici) DEVAM EDİYOR ---
import yuk
yuk.veritabanini_serbest_birak(app)
yuk.yazma_sirasi_kur(app)
db = SQLAlchemy(app)

# --- MODELLER ---
# --- MODELLER ---
takipciler = db.Table('takipciler',
    db.Column('takip_eden_id', db.Integer, db.ForeignKey('kullanici.id')),
    db.Column('takip_edilen_id', db.Integer, db.ForeignKey('kullanici.id'))
)

class Kullanici(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    
    # --- 🔒 TEMEL KİMLİK BİLGİLERİ (BUNLAR EKSİKTİ, EKLENDİ) ---
    ad_soyad = db.Column(db.String(100), nullable=False)
    kullanici_adi = db.Column(db.String(50), unique=True, nullable=False)
    eposta = db.Column(db.String(120), unique=True, nullable=False)
    dogum_tarihi = db.Column(db.String(20), nullable=False)
    sifre_hash = db.Column(db.String(255), nullable=False) # Postgres için sınırı 255 yaptık
    onayli_mi = db.Column(db.Boolean, default=False) # E-posta onayı için şart!
    onay_kodu = db.Column(db.String(10), nullable=True)
    profil_resmi = db.Column(db.String(300), nullable=True)
    # --- 💰 EKONOMİ VE OYUN SİSTEMİ ---
    he_coin = db.Column(db.Integer, default=50) 
    oyunlar = db.relationship('Oyun', backref='olusturan', lazy=True)
    
    # --- 🚀 YENİ EKLENEN VİZYONER ÖZELLİKLER ---
    rol = db.Column(db.String(80), default="uye") # Özel Rol Sistemi (Örn: uye, analist&bahisçi, admin,analist&bahisçi)
    rutbe = db.Column(db.String(50), default="Stajyer") # Rütbe Sistemi (Stajyer, Müdür, CEO)

    def has_role(self, target_role):
        roles = [r.strip().lower() for r in (self.rol or "uye").split(",") if r.strip()]
        return target_role.strip().lower() in roles
    referans_kodu = db.Column(db.String(10), unique=True) # Referans Sistemi (Arkadaşını getir)
    cozulen_test_sayisi = db.Column(db.Integer, default=0) # Görevler ve Rütbe atlamak için sayaç
    profil_cercevesi = db.Column(db.String(50), default="standart") # Mağazadan alınacak kozmetikler
    son_gorev_tarihi = db.Column(db.String(20), default="")
    gunluk_test_sayaci = db.Column(db.Integer, default=0)
    gunluk_odul_alindi = db.Column(db.Boolean, default=False)
    boss_bileti_alindi = db.Column(db.Boolean, default=False)  # Boss Arenası bilet kontrolü
    haftalik_eposta = db.Column(db.Boolean, default=False)  # Haftalık özet e-postası (yalnızca onay verirse)
    son_haftalik_eposta = db.Column(db.String(10), nullable=True)  # Son gönderilen haftanın tarihi (YYYY-AA-GG)

    takip_ettikleri = db.relationship(
        'Kullanici', secondary=takipciler,
        primaryjoin=(takipciler.c.takip_eden_id == id),
        secondaryjoin=(takipciler.c.takip_edilen_id == id),
        backref=db.backref('takipcileri', lazy='dynamic'), lazy='dynamic')
    
    bildirimler = db.relationship('Bildirim', backref='kullanici', lazy=True)
    
    # --- MAĞAZA ENVANTERİ ---
    sahip_olunan_cerceveler = db.Column(db.Text, default="") # Örn: "siber_komuta,cehennem_atesi"
    sahip_olunan_unvanlar = db.Column(db.Text, default="") # Örn: "siber_korsan,ceo"
    aktif_unvan = db.Column(db.String(60), nullable=True)  # Envanterden kuşanılan ünvan (boş: yok)
class Oyun(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    baslik = db.Column(db.String(100), nullable=False)
    aciklama = db.Column(db.String(200))
    resim_url = db.Column(db.String(300))
    kategori = db.Column(db.String(50))
    oyun_modu = db.Column(db.String(50), nullable=False, default='normal') 
    olusturan_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'))
    sorular = db.relationship('Soru', backref='oyun', lazy=True)
    oynanma_sayisi = db.Column(db.Integer, default=0)
    bitirilme_sayisi = db.Column(db.Integer, default=0)
    # Yeni modların (kişilik testi, listeyi tamamla, kariyer yolu ...) içeriği: JSON metni
    icerik = db.Column(db.Text, nullable=True)
    # Testin dili: 'tr' (ana site) ya da 'en' (/en sayfası)
    dil = db.Column(db.String(5), nullable=True, default='tr')
    # Gündem testi: admin işaretler; 14 gün ana sayfa vitrininde ve /gundem'de öne çıkar
    gundem = db.Column(db.Boolean, default=False)
    gundem_tarihi = db.Column(db.DateTime, nullable=True)

class Soru(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False)
    resim_url = db.Column(db.String(500)) 
    resim_url_2 = db.Column(db.String(300), nullable=True) 
    secenekler = db.Column(db.String(500))
    dogru_cevap = db.Column(db.String(100))

class Istatistik(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False)
    secenek_ismi = db.Column(db.String(100), nullable=False)
    sampiyonluk_sayisi = db.Column(db.Integer, default=1)

class Bildirim(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanici.id'), nullable=False)
    mesaj = db.Column(db.String(255), nullable=False)
    okundu = db.Column(db.Boolean, default=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

class HaritaSkor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oyun_turu = db.Column(db.String(50), nullable=False) # 'tr_map' or 'world_map'
    kullanici_adi = db.Column(db.String(100), nullable=False)
    bulunan_sehir_sayisi = db.Column(db.Integer, nullable=False)
    gecen_sure_saniye = db.Column(db.Integer, nullable=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

class BossAbone(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    eposta = db.Column(db.String(120), nullable=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

class HangisiOyun(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    baslik = db.Column(db.String(200), nullable=False)
    aciklama = db.Column(db.Text, nullable=True)
    resim_url = db.Column(db.String(500), nullable=True)
    olusturan_id = db.Column(db.Integer, nullable=True) # Admin for now
    olusturan_adi = db.Column(db.String(100), default="HangiEasy")
    oynanma_sayisi = db.Column(db.Integer, default=0)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

class HangisiSoru(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oyun_id = db.Column(db.Integer, db.ForeignKey('hangisi_oyun.id'), nullable=False)
    soru_metni = db.Column(db.Text, nullable=False)
    resim_url = db.Column(db.String(500), nullable=True)
    secenek_a = db.Column(db.String(200), nullable=False)
    secenek_b = db.Column(db.String(200), nullable=False)
    secenek_c = db.Column(db.String(200), nullable=False)
    secenek_d = db.Column(db.String(200), nullable=False)
    dogru_cevap = db.Column(db.String(1), nullable=False) # A, B, C or D
    zorluk_derecesi = db.Column(db.String(20), default="Orta")

class DuelloOdasi(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oda_kodu = db.Column(db.String(20), unique=True, nullable=False)
    oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False)
    veri = db.Column(db.Text, default='{"oyuncular": [], "skorlar": {}, "bitenler": []}')
    olusturulma = db.Column(db.DateTime, default=datetime.utcnow)

class YayinOdasi(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    yayin_kodu = db.Column(db.String(20), unique=True, nullable=False)
    oyun_id = db.Column(db.Integer, db.ForeignKey('oyun.id'), nullable=False)
    yayinci = db.Column(db.String(100), nullable=False)
    veri = db.Column(db.Text, default='{"izleyiciler": {}, "aktif_soru_index": 0}')
    olusturulma = db.Column(db.DateTime, default=datetime.utcnow)
    soru_metni = db.Column(db.Text, nullable=False)
    resim_url = db.Column(db.String(500), nullable=True)
    secenek_a = db.Column(db.String(200), nullable=False)
    secenek_b = db.Column(db.String(200), nullable=False)
    secenek_c = db.Column(db.String(200), nullable=False)
    secenek_d = db.Column(db.String(200), nullable=False)
    dogru_cevap = db.Column(db.String(1), nullable=False) # A, B, C or D
    zorluk_derecesi = db.Column(db.String(20), default="Orta")

class HangisiSkor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oyun_id = db.Column(db.Integer, db.ForeignKey('hangisi_oyun.id'), nullable=False)
    kullanici_adi = db.Column(db.String(100), nullable=False)
    puan = db.Column(db.Integer, nullable=False)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

class HangisiTepki(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    oyun_id = db.Column(db.Integer, db.ForeignKey('hangisi_oyun.id'), nullable=False)
    kullanici_adi = db.Column(db.String(100), nullable=False)
    tepki = db.Column(db.String(50), nullable=False) # e.g. 'ates', 'beyin', 'gulme'
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

class BlogMakale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    baslik = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), unique=True, nullable=False)
    ozet = db.Column(db.Text, nullable=False)
    icerik = db.Column(db.Text, nullable=False)
    resim_url = db.Column(db.String(500), nullable=True)
    goruntulenme = db.Column(db.Integer, default=0)
    tarih = db.Column(db.DateTime, default=datetime.utcnow)

    # AdSense "düşük değerli içerik": kısa yazılar listeden, sitemap'ten ve dizinden çıkar (silinmez).
    YETERLI_KELIME = 450

    @property
    def kelime_sayisi(self):
        import re as _re
        return len(_re.sub(r'<[^>]+>', ' ', self.icerik or '').split())

    @property
    def yeterli(self):
        return self.kelime_sayisi >= self.YETERLI_KELIME

# --- Komplike Futbol paneli (komplike.py): yeni tablolar komplike_uye / komplike_kayit ---
try:
    from komplike import init_komplike
    init_komplike(app, db, csrf)
except Exception as _komplike_hata:  # panel bozulsa bile site açılmaya devam eder
    print(f"⚠️ Komplike paneli yüklenemedi: {_komplike_hata!r}")

# --- Günlük bulmacalar: sonuç / seri / rozet tablosu (gunluk.py) ---
import gunluk
gunluk.modelleri_tanimla(db, Kullanici)
import bildirim
BildirimAbonelik = bildirim.modelleri_tanimla(db)
import topluluk
OyunSonuc, Yorum, Begeni = topluluk.modelleri_tanimla(db)
OyunSure = OyunSonuc.Sure
import buyume
OlcumSayac = buyume.modelleri_tanimla(db)
import milyoner
MilyonerSonuc, MilyonerAktif = milyoner.modelleri_tanimla(db)
import lig
LigUye, LigHafta, LigSonuc = lig.modelleri_tanimla(db)
import yilbasi as yilbasi_modulu
YilbasiAgac, YilbasiDilek = yilbasi_modulu.modelleri_tanimla(db)
import parti
PartiOdasi = parti.modelleri_tanimla(db)
import kiraathane
KiraathaneMasasi = kiraathane.modelleri_tanimla(db)
import hata_bildir
SoruHata = hata_bildir.modelleri_tanimla(db)
import yanlislar
YanlisSoru = yanlislar.modelleri_tanimla(db)
import google_giris
GoogleHesap = google_giris.modelleri_tanimla(db)
import kosu
import tanima
import canli
TaniTest, TaniCevap = tanima.modelleri_tanimla(db)
Kosu, SoruOran, RankPuan = kosu.modelleri_tanimla(db)
HypeSonuc = canli.modelleri_tanimla(db)
import sinif
Sinif, SinifOgrenci = sinif.modelleri_tanimla(db)
import kis_kupasi
EtkinlikOdul = kis_kupasi.modelleri_tanimla(db)

# Veritabanını kuran kodun (Burası doğru, kalsın)
with app.app_context():
    db.create_all()

    # Eğer blog tablosu az sayıda makale barındırıyorsa (AdSense onayı için ekstra makaleler eklenecek)
    if BlogMakale.query.count() < 15:
        # Mevcut makalelerin slug'larını alalım
        mevcut_slugs = [m.slug for m in BlogMakale.query.all()]
        
        yeni_makaleler = [
            BlogMakale(
                baslik="E-Spor Dünyasının Yükselişi ve Dijital Turnuvalar",
                slug="e-spor-dunyasi-yukselisi",
                ozet="E-sporun tarihçesi, dünya çapındaki dev turnuvaların evrimi ve HangiEasy'nin dijital rekabete sunduğu katkılar.",
                icerik="""<h2>Geleneksel Spordan Dijital Arenaya</h2>
                <p>E-spor, son on yılda sadece bir eğlence aracı olmaktan çıkıp milyarlarca dolarlık bir endüstriye dönüştü. Profesyonel oyuncular, büyük stadyumları dolduran taraftarlar ve canlı yayın platformları sayesinde, dijital turnuvalar geleneksel sporlarla yarışır hale geldi.</p>
                <h3>Turnuva Ağacı (Bracket) Mantığı</h3>
                <p>HangiEasy'nin sunduğu 'World Cup 2026' gibi turnuva ağacı yapılı testler, tam olarak e-spor rekabetinin köklerinden ilham alır. Elemeli sistemde ilerleyerek finale ulaşmak, kullanıcıda yüksek dopamin salınımı yaratır.</p>
                <p>Dijital rekabet artık sadece reflekslere değil, bilgi birikimine de dayanıyor. Kendini kanıtlamak isteyen herkes, global sıralama (leaderboard) sistemimizde yerini alabilir.</p>""",
                resim_url="https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Coğrafya Bilgisi Hayatımızı Nasıl Şekillendirir?",
                slug="cografya-bilgisi-hayatimiz",
                ozet="Türkiye ve Dünya haritası oyunlarıyla hem eğlenmenin hem de stratejik coğrafya bilgisini artırmanın yolları.",
                icerik="""<h2>Sınırların Ötesini Keşfetmek</h2>
                <p>Coğrafya bilgisi, sadece harita üzerindeki yerleri ezberlemek değil, o bölgenin kültürünü, tarihini ve jeopolitik önemini kavramaktır. Harita oyunları, bu bağlamda en etkili öğrenme araçlarından biridir.</p>
                <h3>Harita Oyunları ve Görsel Hafıza</h3>
                <p>HangiEasy'deki 'Türkiye Şehirlerini Tahmin Et' (Guess Turkey) veya 'Dünya Ülkeleri' oyunları, görsel hafızanızı doğrudan tetikler. Saniyeler içinde doğru konumu bulmaya çalışırken beyniniz, nöronal bağlarını güçlendirir.</p>
                <p>Oyunlaştırılmış eğitim modeli sayesinde sıkıcı ders kitapları yerine, adrenalin dolu bir zaman karşı yarış deneyimi yaşayarak dünyayı öğrenebilirsiniz.</p>""",
                resim_url="https://images.unsplash.com/photo-1524661135-423995f22d0b?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Oyunlaştırma (Gamification) Pazarlamanın Geleceği mi?",
                slug="oyunlastirma-pazarlama-gelecegi",
                ozet="HE Coin ekonomisi ve kullanıcı ödüllendirme sistemlerinin, sadakat oluşturmadaki psikolojik etkileri.",
                icerik="""<h2>Kullanıcı Sadakatinde Devrim</h2>
                <p>Günümüzde markalar, kullanıcıları ellerinde tutmak için klasik yöntemlerin ötesine geçmek zorundalar. Oyunlaştırma (gamification), bu noktada devreye girerek kullanıcıya bir amaç, bir hedef ve bir ödül sunar.</p>
                <h3>Sanal Ekonominin Gücü: HE Coin</h3>
                <p>HangiEasy sisteminde entegre edilmiş HE Coin, sadece bir puan değil, bir prestij sembolüdür. Kullanıcılar soruları bildikçe veya popüler testler oluşturdukça bu coini kazanır ve Kozmetik Mağazası'nda harcarlar.</p>
                <p>Sanal kimliklerini süsleme (profil çerçevesi, özel unvanlar) arzusu, platform içi etkileşimi organik olarak %400'e kadar artırmaktadır. Bu, modern web uygulamalarının mihenk taşıdır.</p>""",
                resim_url="https://images.unsplash.com/photo-1531403009284-440f080d1e12?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Popüler Kültür Testlerinin Sosyolojik Analizi",
                slug="populer-kultur-testleri-sosyoloji",
                ozet="Kim Milyoner tarzı testlerin ve 'O mu, Bu mu' ikilemlerinin toplumun kültürel nabzını nasıl tuttuğuna dair inceleme.",
                icerik="""<h2>Toplumun Aynası: İstatistikler</h2>
                <p>Web üzerindeki anketler ve bilgi testleri, sadece kişisel bir eğlence aracı değildir; aynı zamanda büyük bir veri madenciliği (data mining) örneğidir. Yüz binlerce insanın aynı sorulara verdiği cevaplar, kültürel eğilimleri net şekilde gösterir.</p>
                <h3>Hızlı Karar Verme ve Sezgiler</h3>
                <p>'O mu, Bu mu' tarzı ikilemli oyunlar, mantıktan ziyade sezgilere ve aidiyet duygusuna hitap eder. Hangi aktörün daha sevildiği veya hangi yemeğin daha popüler olduğu gibi masum sorular bile toplumsal dinamikleri yansıtır.</p>
                <p>HangiEasy'nin sunduğu anlık global istatistikler, her kullanıcının kendini toplumun geneliyle kıyaslamasına ve "acaba yalnız mıyım?" sorusuna eğlenceli bir cevap bulmasına olanak tanır.</p>""",
                resim_url="https://images.unsplash.com/photo-1517048676732-d65bc937f952?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Kullanıcı Sözleşmeleri ve Veri Gizliliği Neden Önemlidir?",
                slug="kullanici-sozlesmeleri-veri-gizliligi",
                ozet="İnternette ayak izimizi korumak ve güvenli bir platform inşa etmek için uygulanan güvenlik politikaları.",
                icerik="""<h2>Siber Güvenlikte Son Kale: Veri İzolasyonu</h2>
                <p>Gelişen web teknolojileriyle birlikte, kullanıcı verilerinin güvenliği en kritik konu haline gelmiştir. GDPR ve KVKK gibi standartlar, platformların verileri nasıl işlemesi gerektiğini kati kurallarla belirler.</p>
                <h3>Şeffaf Aydınlatma Metinleri</h3>
                <p>Bir web sitesine kayıt olurken kabul edilen sözleşmeler, genellikle okunmadan geçilir. Ancak HangiEasy gibi vizyoner platformlar, kullanıcılarına verilerinin (e-posta, şifre hashleri, oyun skorları) nasıl şifrelendiğini açıkça beyan eder.</p>
                <p>Biz, veri minimizasyonu ilkesini benimsiyoruz. Sadece platform deneyimini artıracak temel istatistikleri anonimleştirerek saklıyor ve kullanıcılarımıza 'Hesabımı Kalıcı Olarak Sil' opsiyonunu kayıtsız şartsız sunuyoruz.</p>""",
                resim_url="https://images.unsplash.com/photo-1563986768494-4dee2763ff3f?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Kelime Oyunlarının Beyin Egzersizi Olarak Faydaları",
                slug="kelime-oyunlari-beyin-egzersizi",
                ozet="Kelime bulmaca (Wordle tarzı) oyunların hafıza güçlendirme ve Alzheimer gibi hastalıklara karşı önleyici etkisi.",
                icerik="""<h2>Kelimelerin Büyülü Dünyası</h2>
                <p>Sadece 5 harfli bir kelimeyi tahmin etmek, dışarıdan basit bir eylem gibi görünebilir. Ancak beynin dil merkezini ve problem çözme (frontal lob) alanlarını aynı anda senkronize çalıştıran muazzam bir egzersizdir.</p>
                <h3>Nöroplastisite ve Hafıza</h3>
                <p>Düzenli olarak kelime tahmini ve harf kombinasyonu oyunları oynamak, beynin yeni nöral bağlar kurmasını (nöroplastisite) destekler. HangiEasy bünyesinde yer alan "Kelimeyi Tahmin Et" konsepti, sadece kelime dağarcığınızı zorlamakla kalmaz, aynı zamanda olasılık hesaplama yeteneğinizi artırır.</p>
                <p>Bu tarz zihinsel jimnastiklerin, yaşa bağlı bilişsel gerilemeyi yavaşlattığı bilimsel olarak kanıtlanmıştır. Günde sadece 10 dakika oynamak bile zihninizi keskin tutar.</p>""",
                resim_url="https://images.unsplash.com/photo-1543002588-bfa74002ed7e?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Modern Web Mimarisi: Flask ve WebSocket Entegrasyonu",
                slug="flask-ve-websocket-mimarisi",
                ozet="Python tabanlı Flask frameworkünün gerçek zamanlı uygulamalarda (real-time apps) nasıl bir performans sunduğu.",
                icerik="""<h2>Gerçek Zamanlı Veri Akışı</h2>
                <p>Eskiden web siteleri, sadece kullanıcı sayfayı yenilediğinde güncellenirdi. Günümüzde ise WebSocket teknolojisi sayesinde sunucu ile tarayıcı arasında sürekli, çift yönlü bir iletişim kanalı açık tutulur.</p>
                <h3>Flask'ın Esnekliği</h3>
                <p>HangiEasy, gücünü Python'un minimalist ama son derece yetenekli web framework'ü olan Flask'tan alır. Veritabanı yönetiminde SQLAlchemy (ORM) kullanarak SQL enjeksiyon (SQL Injection) gibi güvenlik açıklarını sıfıra indirir.</p>
                <p>Oyun esnasında rakiplerin skorlarının saniyeler içinde ekrana düşmesi, arka planda çalışan SocketIO asenkron eventleri sayesinde gerçekleşir. Bu, modern interaktif web uygulamalarının olmazsa olmazıdır.</p>""",
                resim_url="https://images.unsplash.com/photo-1555949963-aa79dcee981c?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Boss Arenası: Tek Kişiye Karşı Tüm Topluluk",
                slug="boss-arenasi-mekanigi",
                ozet="Asimetrik çok oyunculu (asymmetrical multiplayer) kavramının web tabanlı oyunlara uyarlanması ve Boss Arenası mantığı.",
                icerik="""<h2>Asimetrik Rekabet Nedir?</h2>
                <p>Genellikle oyunlar 1v1 veya eşit takımlar (5v5) üzerinden tasarlanır. Ancak "Asimetrik Tasarım", bir tarafa inanılmaz bir güç verirken, diğer tarafın kalabalık olmasını ve işbirliği yapmasını gerektirir.</p>
                <h3>Kendi Testinin 'Patronu' Olmak</h3>
                <p>Platformumuzdaki Boss Arenası, tam olarak bu felsefeyle oluşturulmuştur. Bir kullanıcı, yüksek zorluk derecesine sahip özel bir test hazırlar ve "Boss" (Patron) unvanını alır. Diğer tüm kullanıcılar, bu testi hatasız geçmeye çalışarak Patron'u devirmeye çalışır.</p>
                <p>Patron, testini geçemeyen her kurbandan HE Coin kazanır. Bu risk/ödül mekaniği, oyun teorisinin (game theory) en saf ve en zevkli hallerinden biridir.</p>""",
                resim_url="https://images.unsplash.com/photo-1552820728-8b83bb6b773f?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Karanlık Mod (Dark Mode) Göz Sağlığı İçin Neden Gerekli?",
                slug="karanlik-mod-ve-goz-sagligi",
                ozet="Siberpunk tasarımların ve koyu temaların sadece estetik değil, aynı zamanda medikal olarak faydaları.",
                icerik="""<h2>Dijital Yorgunluğa Son</h2>
                <p>Günde ortalama 7 saatimizi ekranlara bakarak geçiriyoruz. Beyaz ve parlak arka planlar, yaydıkları mavi ışık (blue light) sebebiyle sirkadiyen ritmimizi bozabilir ve göz kuruluğuna yol açabilir.</p>
                <h3>Siberpunk Estetiği ve Fonksiyonellik</h3>
                <p>HangiEasy'nin koyu renkli, neon detaylı arayüzü (UI) sadece "havalı" görünmek için tasarlanmadı. #0b0c10 kodlu arka plan rengimiz, kontrast oranını gözü yormayacak şekilde dengeler.</p>
                <p>Açık renkli metinler (beyaz ve açık gri) ile neon butonlar, okunabilirliği artırırken uzun süreli oyun seanslarında bile kullanıcının konforunu maksimize eder. Karanlık mod, modern web tasarımının lüksü değil, standardıdır.</p>""",
                resim_url="https://images.unsplash.com/photo-1547394765-185e1e68f34e?auto=format&fit=crop&q=80&w=800"
            ),
            BlogMakale(
                baslik="Bağımsız Geliştirici (Indie Developer) Olmanın Zorlukları",
                slug="bagimsiz-gelistirici-olmak",
                ozet="Büyük stüdyolara karşı tek başına veya küçük ekiplerle devasa projeler inşa etmenin arkasındaki tutku.",
                icerik="""<h2>Sıfırdan Bir Ekosistem Yaratmak</h2>
                <p>Silikon Vadisi devleri binlerce mühendis ve devasa sunucu çiftlikleriyle çalışırken, bağımsız geliştiriciler (indie developers) yaratıcılıkları, esneklikleri ve tutkularıyla hayatta kalır.</p>
                <h3>Tutku Odaklı Kodlama</h3>
                <p>HangiEasy projesi, ticari kaygılardan ziyade "Daha iyi bir interaktif deneyim nasıl sunulur?" sorusuna verilmiş bir cevaptır. Ortaya çıkan bu yapı, kodların sadece bir iş değil, bir sanat formu olduğunu kanıtlar.</p>
                <p>Sabahlara kadar süren debug (hata ayıklama) süreçleri, kullanıcı geri bildirimleriyle şekillenen arayüzler ve her gün eklenen yeni özellikler, bu platformu soğuk bir şirket ürününden ziyade, yaşayan ve nefes alan bir organizma haline getiriyor.</p>""",
                resim_url="https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&q=80&w=800"
            )
        ]
        
        for makale in yeni_makaleler:
            if makale.slug not in mevcut_slugs:
                db.session.add(makale)
                
        db.session.commit()
        print("✅ AdSense onayı için ekstra 10 SEO bloğu veritabanına eklendi.")

    # --- GÜVENLİ MIGRATION: Eksik kolonları PostgreSQL'e ekle ---
    # db.create_all() mevcut tablolara yeni kolon EKLEMEZ.
    # Bu blok her deploy'da çalışır, IF NOT EXISTS sayesinde güvenlidir.
    from sqlalchemy import text
    migrasyonlar = [
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS boss_bileti_alindi BOOLEAN DEFAULT FALSE",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS onayli_mi BOOLEAN DEFAULT FALSE",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS profil_resmi VARCHAR(300)",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS rutbe VARCHAR(50) DEFAULT 'Stajyer'",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS referans_kodu VARCHAR(10)",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS cozulen_test_sayisi INTEGER DEFAULT 0",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS profil_cercevesi VARCHAR(50) DEFAULT 'standart'",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS son_gorev_tarihi VARCHAR(20) DEFAULT ''",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS gunluk_test_sayaci INTEGER DEFAULT 0",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS gunluk_odul_alindi BOOLEAN DEFAULT FALSE",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS sahip_olunan_cerceveler TEXT DEFAULT ''",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS sahip_olunan_unvanlar TEXT DEFAULT ''",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS aktif_unvan VARCHAR(60)",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS onay_kodu VARCHAR(10)",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS rol VARCHAR(80) DEFAULT 'uye'",
        "ALTER TABLE oyun ADD COLUMN IF NOT EXISTS icerik TEXT",
        "ALTER TABLE oyun ADD COLUMN IF NOT EXISTS dil VARCHAR(5) DEFAULT 'tr'",
        "ALTER TABLE oyun ADD COLUMN IF NOT EXISTS gundem BOOLEAN DEFAULT FALSE",
        "ALTER TABLE oyun ADD COLUMN IF NOT EXISTS gundem_tarihi TIMESTAMP",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS haftalik_eposta BOOLEAN DEFAULT FALSE",
        "ALTER TABLE kullanici ADD COLUMN IF NOT EXISTS son_haftalik_eposta VARCHAR(10)"
    ]
    with db.engine.connect() as conn:
        for sql in migrasyonlar:
            try:
                conn.execute(text(sql))
            except Exception as mig_err:
                print(f"Migration atlandı (zaten var): {mig_err}")
        conn.commit()
    print("✅ Migration tamamlandı.")

    # Yeni oyun modlarının hazır testleri: eksikse eklenir, içerik değiştiyse güncellenir
    try:
        from yeni_modlar import varsayilan_testleri_esitle
        varsayilan_testleri_esitle(db, Oyun)
    except Exception as mod_err:
        db.session.rollback()
        print(f"Yeni mod testleri eklenemedi: {mod_err}")

# --- 🔐 YETKİ YARDIMCILARI ---
from functools import wraps

ADMIN_KULLANICI = "onur"

def aktif_kullanici_getir():
    """Oturumdaki gerçek (misafir olmayan) kullanıcıyı döndürür, yoksa None."""
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'):
        return None
    return Kullanici.query.filter_by(kullanici_adi=kadi).first()

def admin_gerekli(f):
    @wraps(f)
    def sarmal(*args, **kwargs):
        if session.get('kullanici_adi') != ADMIN_KULLANICI:
            return "Bu sayfaya erişim yetkiniz yok.", 403
        return f(*args, **kwargs)
    return sarmal

def _oturum_veya_ip():
    return session.get('kullanici_adi') or istemci_ip()

# Mağaza fiyatları sunucuda tutulur; istemciden gelen fiyat dikkate alınmaz.
MAGAZA_URUNLERI = {
    ('frame-neon', 'cerceve'): 1500,
    ('frame-fire', 'cerceve'): 2000,
    ('frame-boss', 'cerceve'): 5000,
    ('frame-toxic', 'cerceve'): 1200,
    ('frame-ice', 'cerceve'): 1800,
    ('Siber Korsan', 'unvan'): 800,
    ('Şirket Sahibi', 'unvan'): 2500,
    ('Yaşayan Efsane', 'unvan'): 10000,
    ('Gizli Ajan', 'unvan'): 600,
    ('Oyunun İlahı', 'unvan'): 25000,
    ('haftalik_turnuva', 'bilet'): 500,
    ('boss_arena', 'boss_bileti'): 250,
}
import kozmetik
MAGAZA_URUNLERI.update(kozmetik.magaza_fiyatlari())
MAGAZA_URUNLERI[lig.DONDURUCU_URUN] = lig.DONDURUCU_FIYAT

ODUL_UST_SINIR = 81          # Tek oyun sonu ödülü (Türkiye haritası: il başına 1)
IZINLI_GORSEL_UZANTILARI = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
IZINLI_MEDYA_UZANTILARI = IZINLI_GORSEL_UZANTILARI | {'mp3', 'wav', 'ogg', 'm4a'}

def dosya_uzantisi(dosya_adi):
    return dosya_adi.rsplit('.', 1)[-1].lower() if '.' in dosya_adi else ''

# --- GLOBAL VERİLER ---
SOZLUK = {
    'tr': {
        'yeni_test': '+ Test Oluştur', 'studyo': '👤 Stüdyom', 'cikis': 'Çıkış Yap',
        'giris': 'Giriş Yap', 'kayit': 'Kayıt Ol', 'oyna': 'Testi Çöz'
    },
    'en': {
        'yeni_test': '+ Create Quiz', 'studyo': '👤 My Studio', 'cikis': 'Logout',
        'giris': 'Login', 'kayit': 'Sign Up', 'oyna': 'Play Now'
    }
}

# --- 🔎 SEO: tek adres, canonical, noindex ---
# Google'ın tanıdığı adres www; çıplak alan adı ve http buraya kalıcı yönlenir.
KANONIK_SITE = "https://www.hangieasy.com"
CIPLAK_HOST = "hangieasy.com"
KANONIK_HOST = "www.hangieasy.com"
YONLENDIRME_HARIC = ('/api/', '/socket.io', '/komplike/')

# Arama sonuçlarında görünmemesi gereken sayfalar (X-Robots-Tag: noindex)
NOINDEX_ENDPOINTLER = {
    'giris', 'kayit', 'dogrula', 'yeniden_dogrula', 'sifremi_unuttum', 'sifreyi_yenile',
    'test_olustur', 'soru_ekle', 'mod_duzenle', 'magaza', 'profil', 'god_mode', 'boss_arenasi',
    'baska_profil', 'duello_kur', 'duello_lobisi', 'canli_yayin_izle', 'yayin_baslat',
    'yayinci_odasi', 'istatistikler_sayfasi', 'gizli_oda', 'cikis', 'oyun_gom', 'test_istatistik',
    'admin_analiz', 'cevrimdisi', 'hangi_yer_kaynaklar', 'haftalik_eposta_iptal', 'haftalik_eposta_onizleme',
    'parti_masasi', 'parti_gir', 'kiraathane_masasi', 'kiraathane_gir', 'yanlislarim', 'google_giris', 'google_donus', 'google_tamamla', 'tani_coz', 'tani_sonuclar',
    'sinif_ogrenci', 'sinif_panel', 'sinif_indir', 'admin_hatalar', 'canli_sayfa', 'canli_gir',
    'video_adresi', 'video_adresi_en', 'oyun_siralama',
}


@app.before_request
def kanonik_adrese_yonlendir():
    # ads.txt, AdSense tarayıcısı için çıplak alan adında da yönlendirmesiz açılır
    if (request.method not in ('GET', 'HEAD') or request.path in ('/komplike', '/ads.txt')
            or request.path.startswith(YONLENDIRME_HARIC)):
        return None
    host = request.host.split(':')[0].lower()
    if host not in (CIPLAK_HOST, KANONIK_HOST):
        return None  # localhost, test ortamları vb. dokunma
    # Cloudflare ziyaretçinin gerçek şemasını CF-Visitor başlığında yollar
    http_ile = '"scheme":"http"' in request.headers.get('CF-Visitor', '').replace(' ', '')
    if host == CIPLAK_HOST or http_ile:
        hedef = KANONIK_SITE + request.path
        if request.query_string:
            hedef += '?' + request.query_string.decode('utf-8', 'ignore')
        return redirect(hedef, code=301)
    return None


# Açık tema (çerez he_tema=acik): renkleri giden HTML/CSS'te çevirir
import acik_tema
acik_tema.kur(app)


@app.after_request
def noindex_basligi(response):
    if request.endpoint in NOINDEX_ENDPOINTLER:
        response.headers['X-Robots-Tag'] = 'noindex, follow'
    return response


SEO_ACIKLAMALARI = {
    'hype_saati': "Hype Saati: her akşam 21.00'de canlı eleme yarışı. Herkes aynı soruda; yanlış bilen ve yavaş kalan elenir, son kalan Günün Şampiyonu olur.",
    'hype_hour': "Hype Hour: a live knockout quiz every evening at 21:00 Türkiye time. Wrong or slow and you are out. The last one is Champion of the Day.",
    'canli_oda': "Yayıncılar için canlı bilgi yarışması: 4 haneli kodla oda kur, izleyicilerin telefondan katılsın, aynı soruyu hep birlikte çözün. Üyelik gerekmez.",
    'live_room': "Host a live quiz room for your stream: show a 4-digit code, viewers join from their phones and everyone answers together. Free, no sign-up.",
    'gunun_global_oyunu': "Günün Global Oyunu: dünyadaki herkes bugün aynı 5 bulanık fotoğrafı görüyor. Netleşmeden bil, dünya sıralamasındaki yerini gör, sonucunu paylaş.",
    'global_daily': "Global Daily: everyone in the world gets the same 5 blurry photos today. Guess before they clear, see your world rank and share your card.",
    'all_in': "All-In bilgi yarışması: soruyu görmeden konusuna ve zorluğuna bak, puanını yatır. 10 soruda kasanı büyüt, günün sıralamasına gir.",
    'all_in_en': "All-In trivia: see only the topic and difficulty, place your stake, then answer. Grow your bank over 10 questions and top the daily board.",
    'rank': "Rank: seviyendeki oyuncuların kayıtlı maçlarına karşı 7 soruluk bilgi düellosu. Bronz'dan Efsane'ye çık, ülkenin liginde yarış.",
    'rank_en': "Ranked trivia: 7 questions against players at your level. Climb from Bronze to Legend and compete in your country's ladder.",
    'dashboard': "Ücretsiz online quiz ve bilgi yarışması oyunları: futbol, dizi-film, müzik ve coğrafya testleri, "
                 "Passaparola, Guess oyunları ve arkadaşlarınla canlı düellolar. HangiEasy'da oyna, HE-Coin kazan.",
    'passaparola': "Türkçe Passaparola oyunu: her harf için tanımı oku, kelimeyi bil, süre bitmeden tüm harfleri "
                   "tamamla. Ücretsiz, tarayıcıdan hemen oyna.",
    'guess_valorant': "Guess the Valorant Agent: ipuçlarına bakarak gizli Valorant ajanını en az tahminle bul. "
                      "Ücretsiz Valorant tahmin oyunu.",
    'guess_lol': "Guess the LoL Champion: ipuçlarıyla gizli League of Legends şampiyonunu tahmin et. "
                 "Ücretsiz LoL tahmin oyunu.",
    'guess_turkey': "Boş Türkiye haritasında 81 ili 10 dakikada bul. İl adını yaz, haritada boyansın; bölge bölge liste ve plaka ipuçlarıyla.",
    'guess_world': "Boş dünya haritasında ülkeleri 30 dakikada bul. Türkçe ya da İngilizce adını yaz, haritada boyansın. Ücretsiz coğrafya oyunu.",
    'guess_word': "Kelime tahmin oyunu: gizli kelimeyi sınırlı denemede bul. Ücretsiz Türkçe kelime oyunu.",
    'world_cup_2026': "2026 Dünya Kupası testleri: bayraklar, futbolcular, takımlar ve stadyumlar hakkında quizler. "
                      "Dünya Kupası bilgini HangiEasy'da sına.",
    'goodbye_2026': "2026'nın en iyi şarkısı, filmi, dizisi, oyunu ve anı hangisiydi? Goodbye 2026 turnuvalarında yılın "
                    "enlerini sen seç, 2026 bilgi testleriyle hafızanı sına.",
    'hangi_yer': "Fotoğraf nerede çekildi? Gerçek fotoğraflara bak, yerini dünya haritasında işaretle, yılını tahmin et. "
                 "Ücretsiz Türkçe konum tahmin oyunu: 5 tur, 120 saniye.",
    'oyun_secenekleri': "HangiEasy oyun modları: Hangi Yer?, günlük bulmacalar, kişilik testleri, listeyi tamamla, zaman çizelgesi, "
                        "emojiden bil, turnuva ağacı ve daha fazlası.",
    'hangi_yer_kaynaklar': "Hangi Yer? oyunundaki fotoğrafların kaynakları, fotoğrafçıları ve lisansları.",
    'kiraathane': "Ev Kıraathanesi: online Pişti ve 101 Okey. Tek başına botlara karşı ya da özel oda kurup arkadaşlarınla oyna. "
                  "3D masa, sesli rakipler, kantin. Ücretsiz, üyeliksiz.",
    'kiraathane_pisti': "Online Pişti oyna: 3D masada tek başına ya da linkini gönderip arkadaşlarınla, 2 veya 4 kişi. "
                        "Ücretsiz, üyeliksiz, indirmeden.",
    'kiraathane_okey': "Online 101 Okey oyna: arkadaşlarınla özel oda kur ya da botlara karşı otur. Eşli, katlamalı, yardımlı "
                       "seçenekleri var. Ücretsiz, üyeliksiz.",
    'parti_oyunlari': "Tombala, İsim Şehir Hayvan, Sessiz Sinema, 5 Saniye, Ben Kimim ve Yasaklı Kelime: masanı kur, linkini gönder, "
                      "herkes kendi telefonundan oynasın. Ücretsiz, üyeliksiz.",
    'parti_tombala': "Online tombala: masanı kur, linkini gönder, 20 kişiye kadar telefondan oynayın. Kartlar ve sayılar hazır. "
                     "Ücretsiz, üyeliksiz.",
    'parti_isim_sehir': "Online İsim Şehir Hayvan: harf herkese aynı anda gelir, puanı site hesaplar. Arkadaşlarınla telefondan "
                        "ücretsiz oyna.",
    'parti_sessiz_sinema': "Sessiz sinema kelimeleri hazır: film, deyim ve yılbaşı desteleriyle takım kurun, telefondan oynayın. "
                           "Ücretsiz, üyeliksiz.",
    'parti_sabotaj': "Sabotaj: arkadaşlarınla canlı fotoğraflı bilgi yarışı. Üç doğru üst üste yap, rakibinin ekranını bulandır, şıklarını karıştır ya da süresini yarıla.",
    'parti_bes_saniye': "5 Saniye oyunu: kart açılır, beş saniyede üç tane sayarsın, masa karar verir. Kolay, zor ve komik "
                        "kartlarla ücretsiz oyna.",
    'parti_ben_kimim': "Ben Kimim oyunu: alnındaki ismi herkes görür, bir tek sen göremezsin. Evet hayır sorularıyla bul. "
                       "Telefondan ücretsiz oyna.",
    'parti_yasakli_kelime': "Yasaklı Kelime oyunu: beş yasak kelimeyi söylemeden anlat, karşı takım yakalasın. 150 hazır kart, "
                            "telefondan ücretsiz.",
    'tani_kur_sayfasi': "Beni ne kadar tanıyorsun testi: kendin hakkında soruları cevapla, linkini gönder, seni en iyi tanıyan "
                        "arkadaşını bul. Ücretsiz, üyeliksiz.",
    'sinif_ana': "Öğretmenler için ücretsiz sınıf modu: bir test seç, kodu tahtaya yaz, öğrenciler üyeliksiz çözsün, sonuçlar "
                 "tabloya düşsün.",
    'kis_kupasi': "HangiEasy Kış Kupası 2027: Ocak boyunca 8 görev, kış ünvanı ve Kar Fırtınası çerçevesi.",
    'milyoner_sayfasi': "Kim HE-Coin'er Olmak İster? 15 soru, 3 joker, 1.000.000 puan. Ücretsiz bilgi yarışması.",
    'blog_index': "HangiEasy Blog: quiz ipuçları, bilgi yarışması stratejileri, HE-Coin rehberleri ve yayıncılar için "
                  "kullanım kılavuzları.",
    'veri_gizlilik': "HangiEasy veri ve gizlilik politikası: hangi verileri topladığımız ve nasıl koruduğumuz.",
    'kullanici_sozlesmesi': "HangiEasy kullanıcı sözleşmesi ve kullanım koşulları.",
    'aydinlatma_metni': "HangiEasy KVKK aydınlatma metni.",
}


@app.context_processor
def seo_verisi():
    yol = '/' if request.endpoint == 'dashboard' else request.path
    if request.endpoint == 'oyun_gom':  # gömülü sürümün kanonik adresi testin kendi sayfası
        yol = yol.replace('/embed/', '/oyun/', 1)
    return dict(seo_canonical=KANONIK_SITE + yol,
                seo_varsayilan_aciklama=SEO_ACIKLAMALARI.get(request.endpoint, ''),
                seo_alternatifler=_seo_alternatifler())


_GUNLUK_ESLER = {'zaman': 0, 'esler': {}}


def _gunluk_esler():
    """Günlük bulmacaların TR/EN eşleri: {oyun_id: {'tr': id, 'en': id}} (10 dk önbellek)."""
    if time.time() - _GUNLUK_ESLER['zaman'] > 600:
        esler, mod_dil = {}, {}
        try:
            for o in Oyun.query.with_entities(Oyun.id, Oyun.oyun_modu, Oyun.dil)\
                    .filter(Oyun.oyun_modu.in_(gunluk.GUNLUK_MODLAR)).order_by(Oyun.id).all():
                mod_dil.setdefault(o.oyun_modu, {}).setdefault('en' if o.dil == 'en' else 'tr', o.id)
            for diller in mod_dil.values():
                if len(diller) == 2:
                    for oid in diller.values():
                        esler[oid] = diller
        except Exception:
            db.session.rollback()
        _GUNLUK_ESLER.update(zaman=time.time(), esler=esler)
    return _GUNLUK_ESLER['esler']


IKI_DILLI_SAYFALAR = {}
for _tr, _en, _yollar in (('gunun_global_oyunu', 'global_daily', ('/gunun-global-oyunu', '/en/global-daily')),
                          ('all_in', 'all_in_en', ('/all-in', '/en/all-in')), ('rank', 'rank_en', ('/rank', '/en/rank')),
                          ('hype_saati', 'hype_hour', ('/hype-saati', '/en/hype-hour')), ('canli_oda', 'live_room', ('/canli-oda', '/en/live-room'))):
    IKI_DILLI_SAYFALAR[_tr] = IKI_DILLI_SAYFALAR[_en] = _yollar


def _seo_alternatifler():
    """hreflang için [(dil, adres)]: yalnızca gerçekten çevirisi olan sayfalarda dolu."""
    try:
        if request.endpoint == 'oyun_sayfasi':
            diller = _gunluk_esler().get((request.view_args or {}).get('oyun_id'))
            if diller:
                return [(d, KANONIK_SITE + '/oyun/%d' % i) for d, i in sorted(diller.items(), reverse=True)]
        if request.endpoint in IKI_DILLI_SAYFALAR:
            return [(d, KANONIK_SITE + yol) for d, yol in zip(('tr', 'en'), IKI_DILLI_SAYFALAR[request.endpoint])]
        if request.endpoint in ('gunun_cevabi', 'gunun_cevabi_en'):
            slug, tarih = request.view_args.get('slug'), request.view_args.get('tarih')
            mod_dil = cevaplar.SLUGLAR.get(slug)
            if mod_dil:
                es = cevaplar.slug_bul(mod_dil[0], 'en' if mod_dil[1] == 'tr' else 'tr')
                if es:
                    tr_slug, en_slug = (slug, es) if mod_dil[1] == 'tr' else (es, slug)
                    return [('tr', '%s/gunun-cevabi/%s/%s' % (KANONIK_SITE, tr_slug, tarih)),
                            ('en', '%s/en/daily-answer/%s/%s' % (KANONIK_SITE, en_slug, tarih))]
    except Exception:
        pass
    return []


def he_dil():
    """Sayfanın dili: oyun sayfalarında testin dili, /en'de 'en', diğer her yerde 'tr'."""
    return getattr(g, 'he_dil', 'tr')


def L(tr, en):
    """Şablonlarda iki dilli metin: {{ L('Türkçe', 'English') }}"""
    return en if he_dil() == 'en' else tr


app.jinja_env.globals.update(L=L, he_dil=he_dil)


@app.context_processor
def inject_global_data():
    aktif_dil = session.get('dil', 'tr')
    bakiye = 0
    if 'kullanici_adi' in session and not session['kullanici_adi'].startswith('Misafir_'):
        kullanici = Kullanici.query.filter_by(kullanici_adi=session['kullanici_adi']).first()
        if kullanici:
            bakiye = kullanici.he_coin
    return dict(aktif_dil=aktif_dil, t=SOZLUK[aktif_dil], bakiye=bakiye)

# --- 💰 EKONOMİ & 🚀 RÜTBE & GÖREV YAPAY ZEKASI ---
# --- 💰 EKONOMİ YAPAY ZEKASI ---
# --- 💰 EKONOMİ YAPAY ZEKASI ---
@app.route('/api/odul_al', methods=['POST'])
@limiter.limit("30 per hour", key_func=_oturum_veya_ip)
def odul_al():
    # Adam misafirse veya giriş yapmamışsa 0 coin ver, çökme!
    if 'kullanici_adi' not in session or session['kullanici_adi'].startswith('Misafir_'): 
        return jsonify({"status": "error", "kazanc": 0, "yeni_bakiye": 0}), 401
    
    # JSON bozuk gelirse diye güvenlik önlemi
    data = request.json or {}
    try:
        kazanc = int(data.get('miktar', 10))
    except (TypeError, ValueError):
        kazanc = 0
    kazanc = max(0, min(kazanc, ODUL_UST_SINIR))
    
    # 🚀 CTO MOTORU DEVREDE! (Fişi prize taktık)
    # Bu fonksiyon hem parayı ekler, hem sayacı artırır, hem de rütbeyi günceller!
    motor_calisti_mi = ilerleme_kaydet(session['kullanici_adi'], kazanilan_puan=kazanc)
    
    if motor_calisti_mi:
        # Motordan sonra en güncel bakiyeyi ekrana yansıtmak için kasaya son bir kez bakıyoruz
        kullanici = Kullanici.query.filter_by(kullanici_adi=session['kullanici_adi']).first()
        return jsonify({"status": "success", "kazanc": kazanc, "yeni_bakiye": kullanici.he_coin})
        
    return jsonify({"status": "error", "kazanc": 0}), 400
@app.route('/api/gorev_odulu_al', methods=['POST'])
def gorev_odulu_al():
    kullanici = aktif_kullanici_getir()
    if not kullanici:
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401

    if kullanici.gunluk_test_sayaci >= 3 and not kullanici.gunluk_odul_alindi:
        kullanici.he_coin += 100 # Görev Başarılı! 100 Coin ateşle.
        kullanici.gunluk_odul_alindi = True
        db.session.commit()
        return jsonify({"status": "success", "yeni_bakiye": kullanici.he_coin})
        
    return jsonify({"status": "error"})

@app.route('/profil')
def profil():
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'): 
        return redirect(url_for('giris'))
        
    aktif = Kullanici.query.filter_by(kullanici_adi=kadi).first()
    
    if aktif is None:
        session.clear() 
        return redirect(url_for('giris'))

    # 🚀 CTO OTO-TAMİR SİSTEMİ (Self-Healing)
    # Eğer adamın kodu None ise, ona hemen fiyakalı bir şirket kodu üret!
    if not aktif.referans_kodu:
        # Kullanıcı adının ilk 3 harfini alıp büyüt, yanına 4 haneli şifre ekle. (Örn: ONU5829)
        isim_kismi = aktif.kullanici_adi[:3].upper()
        # Eğer kullanıcı adı 3 harften kısaysa yanına X ekle
        if len(isim_kismi) < 3:
            isim_kismi = isim_kismi.ljust(3, 'X')
            
        rastgele_sayi = str(random.randint(1000, 9999))
        aktif.referans_kodu = f"{isim_kismi}{rastgele_sayi}"
        db.session.commit() # Kasaya kaydet ki bir daha None olmasın!

    # 🔄 GÜNLÜK SIFIRLAMA KONTROLÜ — Her profil ziyaretinde günü kontrol et
    bugun = datetime.now().strftime('%Y-%m-%d')
    if aktif.son_gorev_tarihi != bugun:
        aktif.gunluk_test_sayaci = 0
        aktif.gunluk_odul_alindi = False
        aktif.son_gorev_tarihi = bugun
        db.session.commit()

    kullanicinin_oyunlari = Oyun.query.filter_by(olusturan_id=aktif.id).all()
    
    aktif_test_sayisi = len(kullanicinin_oyunlari)
    global_etkilesim = sum((getattr(oyun, 'oynanma_sayisi', 0) or 0) for oyun in kullanicinin_oyunlari)
    
    try:
        taclanan_sampiyon = Skor.query.join(Oyun).filter(Oyun.olusturan_id == aktif.id).count()
    except Exception:
        taclanan_sampiyon = sum((getattr(oyun, 'bitirilme_sayisi', 0) or 0) for oyun in kullanicinin_oyunlari)

    return render_template('profil.html', 
        kullanici=aktif,
        oyunlar=kullanicinin_oyunlari,
        aktif_test_sayisi=aktif_test_sayisi,
        global_etkilesim=global_etkilesim,
        taclanan_sampiyon=taclanan_sampiyon,
        takip_edilen=aktif.takip_ettikleri.count(),
        takipci_sayisi=aktif.takipcileri.count(),
        kendi_profili_mi=True,
        rutbe_bilgisi=get_rutbe_bilgisi(aktif.cozulen_test_sayisi),
        gunluk_ozet=GUNLUK['kullanici_ozeti'](aktif.id)
    )

@app.route('/profil/<kullanici_adi>')
def baska_profil(kullanici_adi):
    if session.get('kullanici_adi') == kullanici_adi:
        return redirect(url_for('profil'))
        
    hedef_kullanici = Kullanici.query.filter_by(kullanici_adi=kullanici_adi).first_or_404()
    
    kullanicinin_oyunlari = Oyun.query.filter_by(olusturan_id=hedef_kullanici.id).all()
    aktif_test_sayisi = len(kullanicinin_oyunlari)
    global_etkilesim = sum((getattr(oyun, 'oynanma_sayisi', 0) or 0) for oyun in kullanicinin_oyunlari)
    
    try:
        taclanan_sampiyon = Skor.query.join(Oyun).filter(Oyun.olusturan_id == hedef_kullanici.id).count()
    except Exception:
        taclanan_sampiyon = sum((getattr(oyun, 'bitirilme_sayisi', 0) or 0) for oyun in kullanicinin_oyunlari)
        
    aktif_kullanici = None
    takip_ediyor_mu = False
    
    if 'kullanici_adi' in session and not session['kullanici_adi'].startswith('Misafir_'):
        aktif_kullanici = Kullanici.query.filter_by(kullanici_adi=session['kullanici_adi']).first()
        if aktif_kullanici:
            takip_ediyor_mu = aktif_kullanici.takip_ettikleri.filter(takipciler.c.takip_edilen_id == hedef_kullanici.id).count() > 0

    return render_template('profil.html',
        kullanici=hedef_kullanici,
        oyunlar=kullanicinin_oyunlari,
        aktif_test_sayisi=aktif_test_sayisi,
        global_etkilesim=global_etkilesim,
        taclanan_sampiyon=taclanan_sampiyon,
        takip_edilen=hedef_kullanici.takip_ettikleri.count(),
        takipci_sayisi=hedef_kullanici.takipcileri.count(),
        kendi_profili_mi=False,
        takip_ediyor_mu=takip_ediyor_mu,
        rutbe_bilgisi=get_rutbe_bilgisi(hedef_kullanici.cozulen_test_sayisi),
        gunluk_ozet=GUNLUK['kullanici_ozeti'](hedef_kullanici.id)
    )

@app.route('/api/takip/<kullanici_adi>', methods=['POST'])
def takip_et(kullanici_adi):
    if 'kullanici_adi' not in session or session['kullanici_adi'].startswith('Misafir_'):
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401
        
    aktif_kullanici = Kullanici.query.filter_by(kullanici_adi=session['kullanici_adi']).first()
    hedef_kullanici = Kullanici.query.filter_by(kullanici_adi=kullanici_adi).first_or_404()
    
    if aktif_kullanici.id == hedef_kullanici.id:
        return jsonify({"status": "error", "mesaj": "Kendinizi takip edemezsiniz!"}), 400
        
    takip_ediyor = aktif_kullanici.takip_ettikleri.filter(takipciler.c.takip_edilen_id == hedef_kullanici.id).count() > 0
    
    if takip_ediyor:
        aktif_kullanici.takip_ettikleri.remove(hedef_kullanici)
        durum = "takipten_cikarildi"
    else:
        aktif_kullanici.takip_ettikleri.append(hedef_kullanici)
        durum = "takip_edildi"
        # Bildirim oluştur
        bildirim = Bildirim(
            kullanici_id=hedef_kullanici.id,
            mesaj=f"@{aktif_kullanici.kullanici_adi} seni takip etmeye başladı!"
        )
        db.session.add(bildirim)
        
    db.session.commit()
    return jsonify({
        "status": "success", 
        "durum": durum, 
        "takipci_sayisi": hedef_kullanici.takipcileri.count()
    })

@app.route('/api/bildirimler')
def bildirimleri_getir():
    if 'kullanici_adi' not in session or session['kullanici_adi'].startswith('Misafir_'):
        return jsonify({"bildirimler": []})
        
    aktif_kullanici = Kullanici.query.filter_by(kullanici_adi=session['kullanici_adi']).first()
    if not aktif_kullanici:
         return jsonify({"bildirimler": []})
         
    okunmamislar = Bildirim.query.filter_by(kullanici_id=aktif_kullanici.id, okundu=False).all()
    
    sonuclar = [{"id": b.id, "mesaj": b.mesaj} for b in okunmamislar]
    
    # Görüntülenenleri okundu yap
    for b in okunmamislar:
        b.okundu = True
    db.session.commit()
    
    return jsonify({"bildirimler": sonuclar})

@app.route('/api/ai_analiz', methods=['POST'])
def ai_analiz():
    data = request.json
    secimler = data.get('secimler', [])
    if not secimler: return jsonify({"analiz": "Seçim yapmadığın için analiz edemedim patron."})
    
    secim_metni = ", ".join(secimler)
    analizler = [
        f"Seçimlerin ({secim_metni}) gösteriyor ki risk almayı seviyorsun ama her zaman bir B planın var. Tam bir patronsun!",
        f"Zevklerin oldukça rafine. Herkesin seçtiğini değil, en kalitelisini istiyorsun. Bu kadroyla piyasada taş bırakmazsın!",
        f"Sen bir duygu insanısın. Kararların sadece güç değil, estetik ve vizyon barındırıyor."
    ]
    return jsonify({"analiz": random.choice(analizler)})

# --- ⚔️ CANLI DÜELLO (MİSAFİR DESTEKLİ) ---
def duello_sirasi(f):
    """Aynı odanın olayları sırayla işlenir: iki oyuncunun skoru birbirinin üstüne yazılmasın."""
    @wraps(f)
    def sarmal(data):
        with yuk.sirayla('duello:%s' % (data or {}).get('oda')):
            return f(data)
    return sarmal

aktif_odalar = {}

@app.route('/duello-kur/<int:oyun_id>')
def duello_kur(oyun_id):
    if 'kullanici_adi' not in session:
        session['kullanici_adi'] = f"Misafir_{random.randint(1000, 9999)}"
        
    oda_kodu = str(random.randint(10000, 99999))
    
    # Veritabanına kaydet
    yeni_oda = DuelloOdasi(
        oda_kodu=oda_kodu,
        oyun_id=oyun_id,
        veri=json.dumps({'oyuncular': [], 'skorlar': {}, 'bitenler': []})
    )
    db.session.add(yeni_oda)
    db.session.commit()
    
    return redirect(url_for('duello_lobisi', oda_kodu=oda_kodu))

@app.route('/duello/<oda_kodu>')
def duello_lobisi(oda_kodu):
    if 'kullanici_adi' not in session:
        session['kullanici_adi'] = f"Misafir_{random.randint(1000, 9999)}"
        
    oda = DuelloOdasi.query.filter_by(oda_kodu=oda_kodu).first()
    if not oda:
        return "Böyle bir düello odası yok, maç bitmiş olabilir."
    
    oyun = Oyun.query.get_or_404(oda.oyun_id)
    return render_template('duello.html', oda_kodu=oda_kodu, oyun=oyun)

@app.route('/odaya-katil', methods=['POST'])
def odaya_katil():
    oda_kodu = request.form.get('oda_kodu', '').strip()

    # ⚔️ 1. ÖNCE DÜELLO ODASI MI?
    if DuelloOdasi.query.filter_by(oda_kodu=oda_kodu).first():
        if 'kullanici_adi' not in session:
            session['kullanici_adi'] = f"Misafir_{random.randint(1000, 9999)}"
        return redirect(url_for('duello_lobisi', oda_kodu=oda_kodu))

    # 🎥 2. SONRA YAYIN ODASI MI?
    if YayinOdasi.query.filter_by(yayin_kodu=oda_kodu).first():
        return redirect(url_for('canli_yayin_izle', oda_kodu=oda_kodu))

    # 🎉 3. PARTİ MASASI MI?
    if PARTI['masalar'].getir(oda_kodu):
        return redirect('/parti/' + oda_kodu)
    masa = KIRAATHANE['masalar'].getir(oda_kodu)
    if masa and not masa['tek']:
        return redirect('/kiraathane/' + oda_kodu)

    # 📺 4. CANLI ODA MI?
    if CANLI['oda_var'](oda_kodu):
        return redirect('/canli/' + oda_kodu)

    # ❌ HİÇBİRİ DEĞİLSE
    flash("Böyle bir oda bulunamadı veya sona ermiş! Kodu kontrol et.", "error")
    return redirect(url_for('dashboard'))
@app.route('/canli-izle/<oda_kodu>')
def canli_yayin_izle(oda_kodu):
    oda = YayinOdasi.query.filter_by(yayin_kodu=oda_kodu).first()
    if not oda:
        return redirect(url_for('dashboard'))
        
    oyun = Oyun.query.get(oda.oyun_id) # Veritabanından oyunu çek
    
    # İŞTE BURASI: Hazırladığın o neon tasarımlı izleyici HTML'ini çağırıyoruz!
    # (Parantez içine o HTML dosyasının adını tam olarak yaz, örn: 'izleyici_ekrani.html')
    return render_template('izleyici_ekrani.html', yayin_kodu=oda_kodu, oyun=oyun)
@socketio.on('odaya_katil')
@duello_sirasi
def socket_odaya_katil(data):
    """Düello lobisine socket bağlantısı. 2 oyuncu dolunca maçı başlatır."""
    oda = data.get('oda')
    oyuncu = session.get('kullanici_adi') or f"Misafir_{random.randint(1000,9999)}"

    oda_db = DuelloOdasi.query.filter_by(oda_kodu=oda).first()
    if not oda_db:
        return

    join_room(oda)

    veri = json.loads(oda_db.veri)
    oyuncular = veri.get('oyuncular', [])
    
    if oyuncu not in oyuncular:
        oyuncular.append(oyuncu)
        veri['oyuncular'] = oyuncular
        oda_db.veri = json.dumps(veri)
        db.session.commit()

    # Lobi güncellemesi — kim geldi haber ver
    emit('lobi_guncelle', {'oyuncular': oyuncular}, room=oda)

    # İki oyuncu doldu → MAÇI BAŞLAT!
    if len(oyuncular) >= 2:
        emit('maci_baslat', {}, room=oda)


@socketio.on('cevap_yolla')
@duello_sirasi
def cevap_yolla(data):
    oda    = data.get('oda')
    oyuncu = data.get('oyuncu') or session.get('kullanici_adi', 'Bilinmeyen')
    puan   = data.get('puan', 0)

    oda_db = DuelloOdasi.query.filter_by(oda_kodu=oda).first()
    if not oda_db:
        return

    veri = json.loads(oda_db.veri)
    if 'skorlar' not in veri:
        veri['skorlar'] = {}
        
    veri['skorlar'][oyuncu] = puan
    oda_db.veri = json.dumps(veri)
    db.session.commit()
    
    emit('skor_guncelle', veri['skorlar'], room=oda)


@socketio.on('oyun_bitti')
@duello_sirasi
def oyun_bitti_handler(data):
    """Bir oyuncu tüm soruları bitirince çağrılır. İkisi de bitince mac_bitti."""
    oda    = data.get('oda')
    oyuncu = data.get('oyuncu') or session.get('kullanici_adi', 'Bilinmeyen')
    puan   = data.get('puan', 0)
    cevaplar = data.get('cevaplar', [])

    oda_db = DuelloOdasi.query.filter_by(oda_kodu=oda).first()
    if not oda_db:
        return

    veri = json.loads(oda_db.veri)
    if 'skorlar' not in veri:
        veri['skorlar'] = {}
    if 'cevaplar' not in veri:
        veri['cevaplar'] = {}
        
    veri['skorlar'][oyuncu] = puan
    veri['cevaplar'][oyuncu] = cevaplar

    if 'bitenler' not in veri:
        veri['bitenler'] = []
    if oyuncu not in veri['bitenler']:
        veri['bitenler'].append(oyuncu)
        
    oda_db.veri = json.dumps(veri)
    db.session.commit()

    # İki oyuncu da bitirdiyse maç sonu
    if len(veri['bitenler']) >= 2:
        emit('mac_bitti', {'skorlar': veri['skorlar'], 'cevaplar': veri['cevaplar']}, room=oda)



# --- 🎥 YAYINCI (STREAMER) MODU ---
aktif_yayinlar = {}

@app.route('/yayin-baslat/<int:oyun_id>')
def yayin_baslat(oyun_id):
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'):
        return "Yayın başlatmak için gerçek bir hesapla giriş yapmalısın patron!"
        
    yayin_kodu = str(random.randint(100000, 999999))
    oyun = Oyun.query.get_or_404(oyun_id)
    aktif_yayinlar[yayin_kodu] = {
        'oyun_id': oyun_id,
        'oyun_modu': oyun.oyun_modu,
        'yayinci': kadi,
        'izleyiciler': {},       # { isim: oy_sayisi }
        'aktif_soru_index': 0
    }
    return redirect(url_for('yayinci_odasi', yayin_kodu=yayin_kodu))

@app.route('/yayin/<yayin_kodu>')
def yayinci_odasi(yayin_kodu):
    if yayin_kodu not in aktif_yayinlar:
        return "Yayın bitmiş veya böyle bir oda yok. Başka kapıya!"
        
    oyun = Oyun.query.get_or_404(aktif_yayinlar[yayin_kodu]['oyun_id'])
    yayinci = aktif_yayinlar[yayin_kodu]['yayinci']
    
    kadi = session.get('kullanici_adi')
    if not kadi:
        kadi = f"Misafir_{random.randint(1000,9999)}"
        session['kullanici_adi'] = kadi
    
    if kadi == yayinci:
        return render_template('yayinci_paneli.html', yayin_kodu=yayin_kodu, oyun=oyun)
    else:
        return render_template('izleyici_ekrani.html', yayin_kodu=yayin_kodu, oyun=oyun)

@socketio.on('yayina_katil')
def yayina_katil(data):
    oda = data.get('yayin_kodu')
    
    # 🚀 CTO HACK: Artık adamın o neon ekranda kendi elleriyle yazdığı ismi yakalıyoruz!
    # Eğer boş gelirse (hata olursa) session'dan alır, o da yoksa Misafir deriz.
    oyuncu = data.get('oyuncu_adi') or session.get('kullanici_adi') or "GizemliOyuncu"
    
    if oda in aktif_yayinlar:
        join_room(oda)
        
        # Adamı yayıncının listesine ekle
        if oyuncu != aktif_yayinlar[oda]['yayinci'] and oyuncu not in aktif_yayinlar[oda]['izleyiciler']:
            aktif_yayinlar[oda]['izleyiciler'][oyuncu] = 0
            
        emit('izleyici_listesi_guncelle', aktif_yayinlar[oda]['izleyiciler'], room=oda)
@socketio.on('yayin_hareketi')
def yayin_hareketi(data):
    oda = data.get('yayin_kodu')
    yayinci = session.get('kullanici_adi')
    aksiyon = data.get('aksiyon')

    if oda not in aktif_yayinlar:
        return
    if aktif_yayinlar[oda]['yayinci'] != yayinci:
        return

    if aksiyon == 'baslat':
        # İlk soruya geç, index sıfırda kalır
        aktif_yayinlar[oda]['aktif_soru_index'] = 0
    elif aksiyon == 'siradaki_soru':
        aktif_yayinlar[oda]['aktif_soru_index'] += 1
    elif aksiyon == 'bitir':
        # Yayını sonlandır
        pass

    emit('yayinci_emri', {
        'aksiyon': aksiyon,
        'index': aktif_yayinlar[oda]['aktif_soru_index']
    }, room=oda)

@socketio.on('izleyici_cevap_gonder')
def izleyici_cevap_gonder(data):
    oda = data.get('yayin_kodu')
    # Oyuncu adını data'dan al (isim-ekranında girilen ad)
    oyuncu = data.get('oyuncu_adi') or session.get('kullanici_adi') or 'Anonim'
    puan = data.get('puan', 0)

    if oda in aktif_yayinlar:
        aktif_yayinlar[oda]['izleyiciler'][oyuncu] = puan
        emit('canli_skor_guncelle', aktif_yayinlar[oda]['izleyiciler'], room=oda)

@socketio.on('kapisma_oy_gonder')
def kapisma_oy_gonder(data):
    """Omu Bumu / Turnuva modlarında seçenek oyunu yayıncıya ilet."""
    oda   = data.get('yayin_kodu')
    secim = data.get('secim')
    if oda in aktif_yayinlar and secim:
        # Yayıncı paneline özel oy event'i gönder
        emit('kapisma_oy', {'secim': secim}, room=oda)

def get_rutbe_bilgisi(cozulen_test_sayisi):
    rutbeler = [
        (0, "Stajyer"),
        (10, "Asistan"),
        (25, "Uzman"),
        (50, "Müdür"),
        (100, "Direktör"),
        (250, "Başkan Yardımcısı"),
        (500, "CEO")
    ]
    
    mevcut_rutbe = "Stajyer"
    siradaki_rutbe = "Zirve"
    hedef = 500
    onceki_hedef = 0
    
    for i, (sinir, isim) in enumerate(rutbeler):
        if cozulen_test_sayisi >= sinir:
            mevcut_rutbe = isim
            onceki_hedef = sinir
            if i + 1 < len(rutbeler):
                hedef = rutbeler[i+1][0]
                siradaki_rutbe = rutbeler[i+1][1]
            else:
                hedef = sinir
                siradaki_rutbe = "Zirve"
        else:
            break
            
    if siradaki_rutbe == "Zirve":
        kalan = 0
        yuzde = 100
    else:
        kalan = hedef - cozulen_test_sayisi
        yuzde = ((cozulen_test_sayisi - onceki_hedef) / (hedef - onceki_hedef)) * 100
        
    return {
        "mevcut": mevcut_rutbe,
        "siradaki": siradaki_rutbe,
        "hedef": hedef,
        "kalan": kalan,
        "yuzde": min(100, max(0, yuzde))
    }

# --- DIŞARIDAN GELENLER İÇİN YENİ ANA SAYFA ---
# --- 🌍 HANGIEASY ANA SAYFA (LANSMAN BİTTİ, SİSTEM CANLI!) ---
# ANA SAYFA MOTORU
# --- 🌍 DIŞARIDAN GELENLER İÇİN ANA SAYFA ---
_ana_sayfa_onbellek = yuk.Onbellek(60)


def _ana_sayfa_verisi():
    """Ana sayfanın test ve yazı listesi, 60 saniye hafızada. Oturumdan bağımsız düz kopyalar döner."""
    def kopya(satir):
        return SimpleNamespace(**{c.key: getattr(satir, c.key) for c in db.inspect(satir).mapper.column_attrs})

    def uret():
        # En popüler üstte; İngilizce testler /en'de
        oyunlar = []
        for o in (Oyun.query.options(db.joinedload(Oyun.olusturan))
                  .filter(db.or_(Oyun.dil.is_(None), Oyun.dil != 'en')).order_by(Oyun.oynanma_sayisi.desc()).all()):
            k = kopya(o)
            k.olusturan = SimpleNamespace(kullanici_adi=o.olusturan.kullanici_adi) if o.olusturan else None
            oyunlar.append(k)
        makaleler = [m for m in BlogMakale.query.order_by(BlogMakale.tarih.desc()).all() if m.yeterli][:4]
        return oyunlar, [SimpleNamespace(slug=m.slug, baslik=m.baslik, ozet=m.ozet, resim_url=m.resim_url) for m in makaleler]

    return _ana_sayfa_onbellek.al('tr', uret)


@app.route('/')
@app.route('/dashboard')
def dashboard():
    oyunlar, son_makaleler = _ana_sayfa_verisi()

    kullanici = None
    kadi = session.get('kullanici_adi')
    if kadi and not kadi.startswith('Misafir_'):
        kullanici = Kullanici.query.filter_by(kullanici_adi=kadi).first()
        
    return render_template('dashboard.html', oyunlar=oyunlar, kullanici=kullanici, son_makaleler=son_makaleler)

@app.route('/en')
def ingilizce_ana_sayfa():
    """English landing page: yalnızca dil='en' testler."""
    g.he_dil = 'en'
    oyunlar = Oyun.query.filter(Oyun.dil == 'en').order_by(Oyun.id).all()
    return render_template('en.html', oyunlar=oyunlar)


@app.route('/world-cup-2026')
def world_cup_2026():
    # Sadece World Cup 2026 kategorisindeki veya başlığındaki oyunları filtrele
    oyunlar = Oyun.query.filter(Oyun.kategori == 'World Cup 2026').all()
    return render_template('world_cup_2026.html', oyunlar=oyunlar)

@app.route('/goodbye-2026')
def goodbye_2026():
    import goodbye_2026 as katalog
    sira = {t['baslik']: i for i, t in enumerate(katalog.TESTLER)}
    oyunlar = sorted((o for o in Oyun.query.filter_by(kategori=katalog.KATEGORI, olusturan_id=None).all() if o.baslik in sira),
                     key=lambda o: sira[o.baslik])
    return render_template('goodbye_2026.html', turnuvalar=[o for o in oyunlar if o.oyun_modu == 'turnuva_agaci'],
                           testler=[o for o in oyunlar if o.oyun_modu != 'turnuva_agaci'],
                           liste_ld=[{'@type': 'ListItem', 'position': i, 'name': o.baslik, 'url': f'{KANONIK_SITE}/oyun/{o.id}'}
                                     for i, o in enumerate(oyunlar, 1)])


# Oyun Seçeneklerimiz sayfasındaki sıra: (mod, emoji, ad, açıklama)
OYUN_SECENEKLERI = [
    ('gunluk', '📅', 'Günlük bulmacalar', 'Her gün yeni bir ülke, futbolcu ve dört gizli grup. Herkes aynı bulmacayı çözer, seri yapanlar sıralamaya girer.'),
    ('hangi_yer', '📍', 'Hangi Yer?', 'Gerçek bir fotoğraf gelir; çekildiği yeri dünya haritasında işaretler, yılını tahmin edersin.'),
    ('kisilik_testi', '✨', 'Kişilik testleri', 'Soruları içinden geldiği gibi cevapla, sana en yakın sonucu öğren.'),
    ('listeyi_tamamla', '📝', 'Listeyi tamamla', 'Süre bitmeden aklına gelen bütün cevapları yaz, boş kutu bırakma.'),
    ('zaman_cizelgesi', '⏳', 'Zaman çizelgesi', 'Olayları doğru tarih sırasına yerleştir. Üç hata hakkın var.'),
    ('emojiden_bil', '😎', 'Emojiden bil', 'Filmler, diziler ve atasözleri emojilere saklandı. Dört şıktan doğrusunu bul.'),
    ('turnuva_agaci', '🏆', 'Turnuva ağacı', 'Adaylar ikişer ikişer gelir, sen seçersin. Finale kalan senin şampiyonun olur.'),
    ('coktan_secmeli', '🧠', 'Çoktan seçmeli', 'Klasik bilgi yarışması: dört şık, bir doğru, hızlıya daha çok puan.'),
]


@app.route('/oyun-secenekleri')
def oyun_secenekleri():
    oyunlar = [o for o in _ana_sayfa_verisi()[0] if o.olusturan_id is None and o.kategori != 'World Cup 2026']
    bolumler = []
    for kod, emoji, ad, yazi in OYUN_SECENEKLERI:
        modlar = gunluk.GUNLUK_MODLAR if kod == 'gunluk' else (kod,)
        secilen = [o for o in oyunlar if o.oyun_modu in modlar]
        # Animasyonlu kartı olan (ilk) testler başta, kalanlar oynanma sırasıyla
        secilen.sort(key=lambda o: '/modlar/yeni/' in (o.resim_url or ''))
        if secilen:
            bolumler.append({'kod': kod, 'emoji': emoji, 'ad': ad, 'yazi': yazi, 'oyunlar': secilen})
    return render_template('oyun_secenekleri.html', bolumler=bolumler)


@app.route('/gizli-test-odasi')
def gizli_oda():
    return redirect(url_for('dashboard'))

@app.route('/guess-valorant')
def guess_valorant():
    return render_template('guess_valorant.html')

@app.route('/guess-lol')
def guess_lol():
    return render_template('guess_lol.html')

@app.route('/guess-turkey')
def guess_turkey():
    return render_template('guess_turkey.html')

@app.route('/guess-world')
def guess_world():
    return render_template('guess_world.html')

@app.route('/guess-word')
def guess_word():
    return render_template('guess_word.html')

@app.route('/passaparola')
@app.route('/parolla')
def passaparola():
    return render_template('passaparola.html')


# --- 🎬 YOUTUBE KANALLARI OTOMATİK SENKRONİZASYON ---
YOUTUBE_CHANNELS = {
    "hangi_hikaye": {
        "channel_name": "Hangi Hikaye",
        "channel_id": "UCtsJsiBVIv3mZsfO1q-WHfA",
        "handle": "@HangiHikaye0",
        "channel_url": "https://www.youtube.com/@HangiHikaye0",
        "default_desc": 'Burada "ya olsaydı?" dedirten özgün animasyon hikâyeleri, sürükleyici bilim kurgu ve psikolojik gerilim serileri paylaşıyoruz.',
        "default_joined": "3 Ara 2026"
    },
    "komplike_futbol": {
        "channel_name": "Komplike Futbol",
        "channel_id": "UCllycPrV2rKyoy4n3HhGs-w",
        "handle": "@KomplikeFutbol",
        "channel_url": "https://www.youtube.com/@KomplikeFutbol",
        "default_desc": "Hakem son düdüğü çalar, Komplike Futbol sahaya iner! Süper Lig maç sonu hızlı analizleri, dinamik saha animasyonları, görsel şut haritaları ve keskin istatistik beklentileri.",
        "default_joined": "4 Ara 2026"
    }
}
_YT_CHANNEL_CACHE = {
    "hangi_hikaye": {"data": None, "updated_at": 0},
    "komplike_futbol": {"data": None, "updated_at": 0}
}
_YT_CACHE_TTL = 60  # 1 dakikada bir otomatik güncelleme


def _parse_tr_count(text):
    """'7 abone', '1,2 B abone', '198 görüntüleme' gibi metinlerden sayısal değer çıkarır."""
    import re
    if not text:
        return 0
    cleaned = text.strip().lower()
    m = re.search(r'([\d.,]+)\s*(b|k|mn|m)?', cleaned)
    if not m:
        return 0
    num_str = m.group(1)
    suffix = m.group(2) or ''
    if suffix in ('b', 'k', 'mn', 'm'):
        num_str = num_str.replace(',', '.')
    else:
        num_str = num_str.replace('.', '').replace(',', '')
    try:
        val = float(num_str)
    except ValueError:
        return 0
    if suffix in ('b', 'k'):
        val *= 1000
    elif suffix in ('mn', 'm'):
        val *= 1000000
    return int(val)


def _format_tr_date(iso_str):
    """ISO tarihini okunabilir Türkçe tarihe çevirir."""
    aylar = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara']
    try:
        dt = datetime.fromisoformat(iso_str.replace('Z', '+00:00'))
        now = datetime.now(dt.tzinfo)
        diff_days = (now.date() - dt.date()).days
        tarih_str = f"{dt.day} {aylar[dt.month - 1]} {dt.year}"
        if diff_days == 0:
            goreli = "Bugün"
        elif diff_days == 1:
            goreli = "Dün"
        elif diff_days < 7:
            goreli = f"{diff_days} gün önce"
        elif diff_days < 30:
            goreli = f"{diff_days // 7} hafta önce"
        else:
            goreli = tarih_str
        return tarih_str, goreli
    except Exception:
        return "", "Yeni"


def get_youtube_channel_data(channel_key="hangi_hikaye", force_refresh=False):
    import re
    import xml.etree.ElementTree as ET

    cfg = YOUTUBE_CHANNELS[channel_key]
    cache_slot = _YT_CHANNEL_CACHE[channel_key]
    channel_id = cfg["channel_id"]
    handle = cfg["handle"]
    channel_url = cfg["channel_url"]

    now = time.time()
    cached = cache_slot["data"]
    age = now - cache_slot["updated_at"]

    if cached and not force_refresh and age < _YT_CACHE_TTL:
        return cached
    if cached and force_refresh and age < 5:
        return cached

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
        "Cookie": "CONSENT=YES+cb.20210328-17-p0.en+FX+667"
    }

    videos = []
    total_rss_views = 0

    # 1) YouTube RSS akışından tüm yeni videoları otomatik çek
    try:
        rss_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
        resp = requests.get(rss_url, headers=headers, timeout=8)
        if resp.status_code == 200 and resp.text:
            root = ET.fromstring(resp.text)
            ns = {
                'atom': 'http://www.w3.org/2005/Atom',
                'yt': 'http://www.youtube.com/xml/schemas/2015',
                'media': 'http://search.yahoo.com/mrss/'
            }
            for entry in root.findall('atom:entry', ns):
                vid_el = entry.find('yt:videoId', ns)
                title_el = entry.find('atom:title', ns)
                pub_el = entry.find('atom:published', ns)
                link_el = entry.find("atom:link[@rel='alternate']", ns)
                desc_el = entry.find('.//media:description', ns)
                stats_el = entry.find('.//media:statistics', ns)

                if vid_el is None or not vid_el.text:
                    continue
                vid = vid_el.text.strip()
                title = (title_el.text or "Yeni Hikaye").strip() if title_el is not None else "Yeni Hikaye"
                pub_raw = (pub_el.text or "").strip() if pub_el is not None else ""
                link_href = link_el.attrib.get('href', f"https://www.youtube.com/watch?v={vid}") if link_el is not None else f"https://www.youtube.com/watch?v={vid}"
                desc = (desc_el.text or "").strip() if desc_el is not None else ""
                views = int(stats_el.attrib.get('views', '0')) if stats_el is not None else 0
                total_rss_views += views
                tarih_str, goreli = _format_tr_date(pub_raw)
                is_short = '/shorts/' in link_href

                videos.append({
                    "id": vid,
                    "title": title,
                    "description": desc,
                    "published": pub_raw,
                    "date_display": tarih_str,
                    "relative_date": goreli,
                    "views": views,
                    "is_short": is_short,
                    "url": link_href,
                    "embed_url": f"https://www.youtube.com/embed/{vid}?autoplay=1&rel=0",
                    "thumbnail": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                    "thumbnail_hd": f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
                })
    except Exception as e:
        print(f"⚠️ Hangi Hikaye RSS hatası: {e}")

    # 1.5) InnerTube Shorts + Videolar sekmelerinden GECİKMESİZ (anlık) videoları çekip birleştir
    rss_by_id = {v["id"]: v for v in videos}
    instant_new_videos = []
    it_headers = {"User-Agent": headers["User-Agent"], "Accept-Language": "tr-TR,tr;q=0.9"}

    def _walk_innertube_videos(obj, is_shorts_tab):
        if isinstance(obj, dict):
            # Shorts kartı (shortsLockupViewModel)
            if "shortsLockupViewModel" in obj:
                vm = obj["shortsLockupViewModel"]
                eid = vm.get("entityId", "")
                vid = eid.replace("shorts-shelf-item-", "") if eid.startswith("shorts-shelf-item-") else ""
                if not vid:
                    vid = vm.get("onTap", {}).get("innertubeCommand", {}).get("reelWatchEndpoint", {}).get("videoId", "")
                if vid and len(vid) == 11:
                    overlay = vm.get("overlayMetadata", {})
                    title = overlay.get("primaryText", {}).get("content", "")
                    views_txt = overlay.get("secondaryText", {}).get("content", "")
                    acc = vm.get("accessibilityText", "")
                    if not title and acc:
                        title = acc.split(",")[0].strip()
                    views_num = _parse_tr_count(views_txt or acc)
                    if vid in rss_by_id:
                        if views_num > rss_by_id[vid]["views"]:
                            rss_by_id[vid]["views"] = views_num
                        rss_by_id[vid]["is_short"] = True
                    elif not any(x["id"] == vid for x in instant_new_videos):
                        instant_new_videos.append({
                            "id": vid,
                            "title": title or "Yeni Shorts Hikayesi",
                            "description": "Yeni bölüm yayında! Hemen site içinden kesintisiz izle.",
                            "published": "",
                            "date_display": "Bugün",
                            "relative_date": "Az önce",
                            "views": views_num,
                            "is_short": True,
                            "url": f"https://www.youtube.com/shorts/{vid}",
                            "embed_url": f"https://www.youtube.com/embed/{vid}?autoplay=1&rel=0",
                            "thumbnail": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                            "thumbnail_hd": f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
                        })
            # Uzun video kartı (videoRenderer)
            if "videoRenderer" in obj:
                vr = obj["videoRenderer"]
                vid = vr.get("videoId", "")
                if vid and len(vid) == 11:
                    title = "".join(r.get("text", "") for r in vr.get("title", {}).get("runs", []))
                    views_txt = vr.get("viewCountText", {}).get("simpleText", "") or vr.get("shortViewCountText", {}).get("simpleText", "")
                    pub_txt = vr.get("publishedTimeText", {}).get("simpleText", "") or "Yeni"
                    views_num = _parse_tr_count(views_txt)
                    if vid in rss_by_id:
                        if views_num > rss_by_id[vid]["views"]:
                            rss_by_id[vid]["views"] = views_num
                    elif not any(x["id"] == vid for x in instant_new_videos):
                        instant_new_videos.append({
                            "id": vid,
                            "title": title or "Yeni Hikaye",
                            "description": "Yeni bölüm yayında! Hemen site içinden kesintisiz izle.",
                            "published": "",
                            "date_display": pub_txt,
                            "relative_date": pub_txt,
                            "views": views_num,
                            "is_short": is_shorts_tab,
                            "url": f"https://www.youtube.com/watch?v={vid}",
                            "embed_url": f"https://www.youtube.com/embed/{vid}?autoplay=1&rel=0",
                            "thumbnail": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
                            "thumbnail_hd": f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
                        })
            for v in obj.values():
                _walk_innertube_videos(v, is_shorts_tab)
        elif isinstance(obj, list):
            for v in obj:
                _walk_innertube_videos(v, is_shorts_tab)

    for is_shorts_tab, tab_params in [(True, "EgZzaG9ydHPyBgUKA5oBAA=="), (False, "EgZ2aWRlb3PyBgQKAjoA")]:
        try:
            tab_payload = {
                "context": {
                    "client": {
                        "clientName": "WEB",
                        "clientVersion": "2.20240726.00.00",
                        "hl": "tr",
                        "gl": "TR"
                    }
                },
                "browseId": channel_id,
                "params": tab_params
            }
            tr_resp = requests.post("https://www.youtube.com/youtubei/v1/browse", json=tab_payload, headers=it_headers, timeout=8)
            if tr_resp.status_code == 200:
                _walk_innertube_videos(tr_resp.json(), is_shorts_tab)
        except Exception as e:
            print(f"⚠️ Hangi Hikaye InnerTube sekme hatası: {e}")

    if instant_new_videos:
        videos = instant_new_videos + videos

    total_rss_views = sum(v.get("views", 0) for v in videos)

    # 2) Canlı abone, video ve görüntülenme verilerini çek (3 katmanlı: API -> InnerTube JSON -> HTML SOCS)
    subscriber_text = "Canlı"
    subscriber_num = 0
    video_count_text = f"{len(videos)} video"
    video_count_num = len(videos)
    view_count_num = total_rss_views
    channel_desc = cfg["default_desc"]
    joined_date = cfg["default_joined"]

    def _extract_stats_from_text(raw_text):
        nonlocal subscriber_text, subscriber_num, video_count_text, video_count_num, view_count_num, joined_date, channel_desc
        if not raw_text:
            return
        # Abone sayısı (hem aboutChannelViewModel hem metadataParts formatı)
        sub_m = (
            re.search(r'"subscriberCountText"\s*:\s*"([^"]+)"', raw_text)
            or re.search(r'"content"\s*:\s*"(\d[\d.,\s]*(?:B|K|Mn|M)?\s*(?:abone|subscribers?))"', raw_text, re.I)
            or re.search(r'"subscriberCountText"\s*:\s*\{"simpleText"\s*:\s*"([^"]+)"', raw_text)
        )
        if sub_m:
            subscriber_text = sub_m.group(1)
            subscriber_num = _parse_tr_count(subscriber_text)

        vid_m = (
            re.search(r'"videoCountText"\s*:\s*"([^"]+)"', raw_text)
            or re.search(r'"content"\s*:\s*"(\d[\d.,\s]*(?:B|K)?\s*videos?)"', raw_text, re.I)
        )
        if vid_m:
            video_count_text = vid_m.group(1)
            video_count_num = max(_parse_tr_count(video_count_text), len(videos))

        view_m = re.search(r'"viewCountText"\s*:\s*"([^"]+)"', raw_text)
        if view_m:
            parsed_views = _parse_tr_count(view_m.group(1))
            if parsed_views > view_count_num:
                view_count_num = parsed_views

        join_m = re.search(r'"joinedDateText"\s*:\s*\{"content"\s*:\s*"([^"]+)"', raw_text)
        if join_m:
            joined_date = join_m.group(1)

        desc_m = re.search(r'"aboutChannelViewModel"\s*:\s*\{"description"\s*:\s*"((?:[^"\\]|\\.)*)"', raw_text)
        if desc_m:
            try:
                channel_desc = json.loads(f'"{desc_m.group(1)}"')
            except Exception:
                pass

    # Katman 1: Eğer YOUTUBE_API_KEY tanımlıysa resmi YouTube Data API v3 kullan
    yt_api_key = os.getenv('YOUTUBE_API_KEY')
    if yt_api_key:
        try:
            api_url = f"https://www.googleapis.com/youtube/v3/channels?part=statistics,snippet&id={channel_id}&key={yt_api_key}"
            api_resp = requests.get(api_url, timeout=8)
            if api_resp.status_code == 200:
                items = api_resp.json().get("items", [])
                if items:
                    st = items[0].get("statistics", {})
                    sn = items[0].get("snippet", {})
                    subscriber_num = int(st.get("subscriberCount", 0))
                    subscriber_text = f"{subscriber_num:,}".replace(",", ".") + " abone"
                    video_count_num = max(int(st.get("videoCount", 0)), len(videos))
                    video_count_text = f"{video_count_num} video"
                    view_count_num = max(int(st.get("viewCount", 0)), view_count_num)
                    if sn.get("description"):
                        channel_desc = sn["description"]
        except Exception as e:
            print(f"⚠️ Hangi Hikaye YouTube API hatası: {e}")

    # Katman 2: YouTube InnerTube JSON API (Avrupa/GDPR onay duvarına takılmaz!)
    if subscriber_num == 0:
        try:
            innertube_payload = {
                "context": {
                    "client": {
                        "clientName": "WEB",
                        "clientVersion": "2.20240726.00.00",
                        "hl": "tr",
                        "gl": "TR"
                    }
                },
                "browseId": channel_id,
                "params": "EgVhYm91dPIGBAoCEgA%3D"
            }
            it_resp = requests.post(
                "https://www.youtube.com/youtubei/v1/browse",
                json=innertube_payload,
                headers={"User-Agent": headers["User-Agent"], "Accept-Language": "tr-TR,tr;q=0.9"},
                timeout=8
            )
            if it_resp.status_code == 200 and it_resp.text:
                _extract_stats_from_text(it_resp.text)
        except Exception as e:
            print(f"⚠️ Hangi Hikaye InnerTube hatası: {e}")

    # Katman 3: Modern SOCS çerezli HTML fallback
    if subscriber_num == 0:
        try:
            socs_headers = dict(headers)
            socs_headers["Cookie"] = "SOCS=CAISNQgDEitib3FfaWRlbnRpdHlmcm9udGVuZHVpc2VydmVyXzIwMjMwODI5LjA3X3AxGgJlbiACGgYIgJnOlwY; CONSENT=YES+cb.20210328-17-p0.en+FX+667"
            about_resp = requests.get(f"https://www.youtube.com/channel/{channel_id}/about?hl=tr", headers=socs_headers, timeout=8)
            if about_resp.status_code == 200 and about_resp.text:
                _extract_stats_from_text(about_resp.text)
        except Exception as e:
            print(f"⚠️ Hangi Hikaye HTML fallback hatası: {e}")

    # Eğer abone çekilemediyse ve eski cache'te geçerli abone sayısı varsa koru
    if subscriber_num == 0 and cached and cached.get("subscriber_count", 0) > 0:
        subscriber_num = cached["subscriber_count"]
        subscriber_text = cached["subscriber_text"]

    # Eğer ağ hatası yüzünden boş geldiyse ve eski cache varsa eskisini koru
    if not videos and cached:
        return cached

    tr_now = datetime.utcnow() + timedelta(hours=3)

    data = {
        "channel_name": cfg["channel_name"],
        "handle": handle,
        "channel_id": channel_id,
        "channel_url": channel_url,
        "subscribe_url": f"{channel_url}?sub_confirmation=1",
        "description": channel_desc,
        "joined_date": joined_date,
        "subscriber_text": subscriber_text,
        "subscriber_count": subscriber_num,
        "video_count_text": video_count_text,
        "video_count": video_count_num,
        "total_views": view_count_num,
        "videos": videos,
        "latest_video": videos[0] if videos else None,
        "synced_at": tr_now.strftime("%H:%M")
    }

    cache_slot["data"] = data
    cache_slot["updated_at"] = now
    return data


def get_hangi_hikaye_data(force_refresh=False):
    return get_youtube_channel_data("hangi_hikaye", force_refresh=force_refresh)


def get_komplike_futbol_data(force_refresh=False):
    return get_youtube_channel_data("komplike_futbol", force_refresh=force_refresh)


@app.route('/hangi-hikaye')
def hangi_hikaye():
    kanal = get_hangi_hikaye_data()
    return render_template('hangi_hikaye.html', kanal=kanal)


@app.route('/api/hangi-hikaye')
def api_hangi_hikaye():
    force = request.args.get('refresh') == '1'
    kanal = get_hangi_hikaye_data(force_refresh=force)
    return jsonify(kanal)


@app.route('/komplike-futbol')
def komplike_futbol():
    kanal = get_komplike_futbol_data()
    return render_template('komplike_futbol.html', kanal=kanal)


@app.route('/api/komplike-futbol')
def api_komplike_futbol():
    force = request.args.get('refresh') == '1'
    kanal = get_komplike_futbol_data(force_refresh=force)
    return jsonify(kanal)




@app.route('/test-olustur', methods=['GET', 'POST'])
def test_olustur():
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'): return redirect(url_for('giris'))
    
    if request.method == 'POST':
        aktif = Kullanici.query.filter_by(kullanici_adi=kadi).first()
        if not aktif:
            session.clear()
            return redirect(url_for('giris'))
        f = request.files.get('kapak_resmi')
        resim_url = ""
        
        # 🚀 Kapak resmi buluta gidiyor (Zırhlı ve Çökmez Versiyon)
        if f and f.filename != '':
            # Orijinal isimdeki boşluk veya bozuk karakterleri es geçmek için sadece uzantıyı alıyoruz
            uzanti = dosya_uzantisi(f.filename)
            if uzanti not in IZINLI_GORSEL_UZANTILARI:
                flash("Kapak resmi PNG, JPG, GIF veya WEBP olmalı.", "error")
                return redirect(url_for('test_olustur'))
            dosya_adi = f"{uuid.uuid4().hex}.{uzanti}"
            
            # x-upsert: "true" ile Supabase'e "Çökme, gerekirse üstüne yaz!" emri veriyoruz
            supabase.storage.from_("medya").upload(
                path=dosya_adi, 
                file=f.read(), 
                file_options={"content-type": f.content_type, "x-upsert": "true"}
            )
            
            # Herkese açık (Public) bulut linkini alıyoruz
            resim_url = supabase.storage.from_("medya").get_public_url(dosya_adi)
            
        yeni = Oyun(baslik=request.form['baslik'], aciklama=request.form['aciklama'],
                    resim_url=resim_url, kategori=request.form['kategori'],
                    oyun_modu=request.form['oyun_modu'], olusturan_id=aktif.id)
        db.session.add(yeni)
        db.session.commit()

        # Yeni modlar (kişilik testi, liste, zaman çizelgesi, emoji) kendi düzenleyicisinde hazırlanır
        if yeni.oyun_modu in DUZENLENEBILIR_MODLAR:
            return redirect(url_for('mod_duzenle', oyun_id=yeni.id))
        return redirect(url_for('soru_ekle', oyun_id=yeni.id))
        
    return render_template('test_olustur.html')
import time
import uuid

@app.route('/soru-ekle/<int:oyun_id>', methods=['GET', 'POST'])
def soru_ekle(oyun_id):
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'): return redirect(url_for('giris'))
    oyun = Oyun.query.get_or_404(oyun_id)
    aktif = aktif_kullanici_getir()
    if not aktif or (oyun.olusturan_id != aktif.id and kadi != ADMIN_KULLANICI):
        return "Bu teste soru ekleme yetkiniz yok!", 403
    if oyun.oyun_modu in DUZENLENEBILIR_MODLAR:
        return redirect(url_for('mod_duzenle', oyun_id=oyun.id))

    if request.method == 'POST':
        
        # 🚀 CTO ÖZEL SİLAHI: Tüm oyun modlarına hizmet eden inatçı yükleyici ajan!
        def guvenli_yukle(dosya):
            if not dosya or dosya.filename == '':
                return ""
            
            uzanti = dosya_uzantisi(dosya.filename)
            if uzanti not in IZINLI_MEDYA_UZANTILARI:
                return ""
            dosya_adi = f"{uuid.uuid4().hex}.{uzanti}"
            dosya_verisi = dosya.read() # Hafızaya al ki bağlantı koparsa tekrar gönderebilelim
            
            # 3 Kere İnatla Dene (Errno 35 Katili)
            for deneme in range(3):
                try:
                    supabase.storage.from_("medya").upload(
                        dosya_adi, 
                        dosya_verisi, 
                        {"content-type": dosya.content_type, "x-upsert": "true"}
                    )
                    break # Başarılı olursa döngüyü kır!
                except Exception as e:
                    print(f"⚠️ Yükleme Hatası ({deneme+1}/3): {e}")
                    time.sleep(1.5) # 1.5 saniye soluklan, tekrar saldır
                    
            # URL'yi oluşturup tertemiz geri ver
            return supabase.storage.from_("medya").get_public_url(dosya_adi)

        # ==========================================
        # 🎮 OYUN MODLARI (Zırhlı Ajan Kullanılarak)
        # ==========================================

        if oyun.oyun_modu == 'butce_savasi':
            resim_url = guvenli_yukle(request.files.get('soru_resmi'))
            secenekler_verisi = f"{request.form.get('secenek_1')},{request.form.get('secenek_2')}"
            yeni = Soru(oyun_id=oyun.id, resim_url=resim_url, secenekler=secenekler_verisi, dogru_cevap=request.form.get('dogru_cevap'))
            db.session.add(yeni)
            
        elif oyun.oyun_modu == 'casus_kim':
            yollar = []
            for i in range(1, 5):
                url = guvenli_yukle(request.files.get(f'resim_{i}'))
                if url: yollar.append(url)
            yeni = Soru(oyun_id=oyun.id, resim_url=",".join(yollar), secenekler=request.form.get('secenekler'), dogru_cevap=request.form.get('dogru_cevap'))
            db.session.add(yeni)
            
        elif oyun.oyun_modu == 'sesli_quiz':
            ses_url = guvenli_yukle(request.files.get('soru_sesi'))
            yeni = Soru(oyun_id=oyun.id, resim_url=ses_url, secenekler=request.form.get('secenekler'), dogru_cevap=request.form.get('dogru_cevap'))
            db.session.add(yeni)
            
        elif oyun.oyun_modu in ['omu_bumu', 'surat_yarisi', 'kim_populer']:
            is1 = request.form.get('secenek_1', 'İsimsiz 1')
            is2 = request.form.get('secenek_2', 'İsimsiz 2')
            birlesik_isimler = f"{is1},{is2}"
            
            resim_yollari = []
            for alan in ['resim_1', 'resim_2']:
                url = guvenli_yukle(request.files.get(alan))
                if url: resim_yollari.append(url)
            
            # Resim yoksa veya 1 tane geldiyse yedekleme yap
            if len(resim_yollari) == 1: 
                resim_yollari.append(resim_yollari[0])
            
            birlesik_resimler = ",".join(resim_yollari)
            yeni = Soru(oyun_id=oyun.id, resim_url=birlesik_resimler, secenekler=birlesik_isimler, dogru_cevap="Farketmez")
            db.session.add(yeni)

        elif oyun.oyun_modu in ['kor_siralama', 'turnuva']:
            resimler = request.files.getlist('soru_resmi')
            isimler = request.form.getlist('secenekler')
            for i in range(len(resimler)):
                url = guvenli_yukle(resimler[i])
                if url: # Sadece resim başarıyla yüklendiyse veritabanına yaz
                    yeni = Soru(oyun_id=oyun.id, resim_url=url, secenekler=isimler[i], dogru_cevap="Farketmez")
                    db.session.add(yeni)
                    
        elif oyun.oyun_modu == 'klasik_test':
            soru_metni = request.form.get('soru_metni', 'Metin yok')
            # resim_url alanını soru metnini tutmak için kullanıyoruz
            yeni = Soru(oyun_id=oyun.id, resim_url=soru_metni, secenekler=request.form.get('secenekler'), dogru_cevap=request.form.get('dogru_cevap'))
            db.session.add(yeni)

        else: # Normal Test
            resim_url = guvenli_yukle(request.files.get('soru_resmi'))
            yeni = Soru(oyun_id=oyun.id, resim_url=resim_url, secenekler=request.form.get('secenekler'), dogru_cevap=request.form.get('dogru_cevap'))
            db.session.add(yeni)

        # Değişiklikleri Kaydet ve Yönlendir
        db.session.commit()
        if request.form.get('aksiyon') == 'devam': 
            return redirect(url_for('soru_ekle', oyun_id=oyun.id))
        return redirect(url_for('dashboard'))
        
    return render_template('soru_ekle.html', oyun=oyun, soru_sayisi=Soru.query.filter_by(oyun_id=oyun.id).count() + 1)
@app.route('/oyun/<int:oyun_id>')
def oyun_sayfasi(oyun_id):
    oyun = Oyun.query.get_or_404(oyun_id)
    sablonlar = {
        'omu_bumu': 'omu_bumu.html',
        'kor_siralama': 'kor_siralama.html',
        'turnuva': 'turnuva.html',
        'surat_yarisi': 'surat_yarisi.html', 
        'kim_populer': 'kim_populer.html',
        'butce_savasi': 'butce_savasi.html',
        'piksel_avcisi': 'piksel_avcisi.html',
        'casus_kim': 'casus_kim.html',
        'sesli_quiz': 'sesli_quiz.html',
        'klasik_test': 'klasik_test.html',
        'kisilik_testi': 'modlar/kisilik_testi.html',
        'listeyi_tamamla': 'modlar/listeyi_tamamla.html',
        'kariyer_yolu': 'modlar/kariyer_yolu.html',
        'gunun_ulkesi': 'modlar/gunun_ulkesi.html',
        'zaman_cizelgesi': 'modlar/zaman_cizelgesi.html',
        'dortlu_gruplar': 'modlar/dortlu_gruplar.html',
        'emojiden_bil': 'modlar/emojiden_bil.html',
        'coktan_secmeli': 'modlar/coktan_secmeli.html',
        'turnuva_agaci': 'modlar/turnuva_agaci.html',
        'hangi_yer': 'modlar/hangi_yer.html',
    }
    if buyume.bot_mu():
        BUYUME['say']('bot')          # botlar oynanma sayısına girmez
    else:
        oyun.oynanma_sayisi = db.func.coalesce(Oyun.oynanma_sayisi, 0) + 1   # sayımı veritabanı yapar: aynı anda girenler kaybolmaz
        db.session.commit()
    g.he_dil = oyun.dil or 'tr'
    icerik = _oyun_icerigi(oyun)
    if oyun.oyun_modu == hangi_yer.MOD:      # cevaplar (konum, yıl) sayfaya yazılmaz
        icerik = hangi_yer.sayfa_icerigi(icerik)
    return render_template(sablonlar.get(oyun.oyun_modu, 'index.html'), aktif_oyun=oyun_id, oyun_basligi=oyun.baslik,
                           oyun=oyun, test_bilgisi=_test_bilgisi(oyun), icerik=icerik,
                           meydan=_meydan_coz(request.args.get('m'), oyun.id),
                           arsiv_gun=GUNLUK['arsiv_gunu'](oyun))


def _oyun_icerigi(oyun):
    try:
        return json.loads(oyun.icerik) if oyun.icerik else {}
    except (ValueError, TypeError):
        return {}


def _turnuva_sonuclari(oyun, adlar):
    """Turnuva ağacındaki şampiyonluk sayıları: çoktan aza [{ad, oy}] ve toplam."""
    satirlar = (db.session.query(Istatistik.secenek_ismi, db.func.sum(Istatistik.sampiyonluk_sayisi))
                .filter(Istatistik.oyun_id == oyun.id).group_by(Istatistik.secenek_ismi).all())
    liste = sorted(({'ad': ad, 'oy': int(oy or 0)} for ad, oy in satirlar if ad in adlar), key=lambda s: (-s['oy'], s['ad']))
    return {'liste': liste, 'toplam': sum(s['oy'] for s in liste)}


@app.route('/api/turnuva-oy', methods=['POST'])
@limiter.limit("30 per minute;300 per hour")   # mobil operatörlerde birçok kişi aynı IP'yi paylaşır
def turnuva_oy():
    """Turnuva ağacının şampiyonunu sayar. Aynı tarayıcının o testteki ilk oyu geçerlidir."""
    veri = request.get_json(silent=True)
    veri = veri if isinstance(veri, dict) else {}
    oyun_id, kazanan = veri.get('oyun_id'), veri.get('kazanan')
    if type(oyun_id) is not int or not 0 < oyun_id < 2 ** 31 or not isinstance(kazanan, str):
        return jsonify({'status': 'error'}), 400
    oyun = db.session.get(Oyun, oyun_id)
    if not oyun or oyun.oyun_modu not in ('turnuva_agaci', 'turnuva'):
        return jsonify({'status': 'error'}), 404
    if oyun.oyun_modu == 'turnuva':     # kullanıcıların eski tip turnuvaları: her soru satırı bir aday
        adlar = {(s.secenekler or '').strip()[:100] for s in Soru.query.filter_by(oyun_id=oyun.id).all()} - {''}
        kazanan = kazanan.strip()[:100]
    else:
        adlar = {a.get('ad') for a in _oyun_icerigi(oyun).get('adaylar', [])}
    if kazanan not in adlar:
        return jsonify({'status': 'error'}), 400
    oylar = session.get('turnuva_oy') or []
    if oyun.id not in oylar:
        ilk = (db.session.query(db.func.min(Istatistik.id))
               .filter_by(oyun_id=oyun.id, secenek_ismi=kazanan).scalar())
        if ilk:   # artışı veritabanı yapar: aynı anda gelen oylar kaybolmaz
            Istatistik.query.filter_by(id=ilk).update(
                {'sampiyonluk_sayisi': db.func.coalesce(Istatistik.sampiyonluk_sayisi, 0) + 1}, synchronize_session=False)
        else:
            db.session.add(Istatistik(oyun_id=oyun.id, secenek_ismi=kazanan, sampiyonluk_sayisi=1))
        db.session.commit()
        session['turnuva_oy'] = (oylar + [oyun.id])[-60:]
    return jsonify({'status': 'success', **_turnuva_sonuclari(oyun, adlar)})


# Günlük sonuç / sıralama / arşiv rotaları
GUNLUK = gunluk.rotalari_kur(app, db, Kullanici, Oyun, limiter, _oyun_icerigi)


def _gunluk_bildirim_url(dil):
    """Bildirime tıklayınca açılacak sayfa: o dildeki Kariyer Yolu, yoksa ana sayfa."""
    try:
        filtre = (Oyun.dil == 'en') if dil == 'en' else db.or_(Oyun.dil.is_(None), Oyun.dil != 'en')
        oyun = Oyun.query.filter(Oyun.oyun_modu == 'kariyer_yolu', filtre).first()
        if oyun:
            return f'/oyun/{oyun.id}?kaynak=bildirim'
    except Exception as e:
        print(f"⚠️ Bildirim adresi bulunamadı: {e!r}")
    return '/en' if dil == 'en' else '/'


def _gunluk_oyun_listesi(dil):
    """Telegram paylaşımı için o dildeki günlük bulmacalar: [(mod, başlık, adres)]."""
    filtre = (Oyun.dil == 'en') if dil == 'en' else db.or_(Oyun.dil.is_(None), Oyun.dil != 'en')
    oyunlar = (Oyun.query.filter(Oyun.oyun_modu.in_(gunluk.GUNLUK_MODLAR), filtre)
               .order_by(Oyun.id).all())
    return [(o.oyun_modu, o.baslik, f'{KANONIK_SITE}/oyun/{o.id}?kaynak=telegram') for o in oyunlar]


bildirim.rotalari_kur(app, db, BildirimAbonelik, limiter, csrf, _gunluk_bildirim_url, _gunluk_oyun_listesi)
BUYUME = buyume.rotalari_kur(app, db, csrf, limiter, ADMIN_KULLANICI, ODUL_UST_SINIR, OlcumSayac, Oyun, OyunSonuc, Kullanici, aktif_kullanici_getir)
TOPLULUK = topluluk.rotalari_kur(app, db, csrf, limiter, Kullanici, Oyun, OyunSonuc, Yorum, Begeni,
                                 aktif_kullanici_getir, admin_gerekli, ADMIN_KULLANICI, oyun_sayfasi,
                                 {'GunlukSonuc': gunluk.GunlukSonuc, 'BildirimAbonelik': BildirimAbonelik, 'olcum_ozeti': BUYUME['ozet']})
import haftalik
haftalik.rotalari_kur(app, db, csrf, limiter, Kullanici, Oyun, OyunSonuc, gunluk.GunlukSonuc, gunluk.kullanici_ozeti,
                      aktif_kullanici_getir, send_email_via_resend)
import cevaplar
CEVAPLAR = cevaplar.rotalari_kur(app, db, Oyun, OyunSonuc, _oyun_icerigi)
import veri
veri.rotalari_kur(app, db, Oyun, OyunSonuc)
import gundem
GUNDEM = gundem.rotalari_kur(app, db, csrf, Oyun, admin_gerekli, CEVAPLAR['gunluk_adresleri'])
import hikaye
HIKAYE = hikaye.rotalari_kur(app, db, Oyun)
kozmetik.rotalari_kur(app, db, aktif_kullanici_getir)
LIG = lig.rotalari_kur(app, db, Kullanici, OyunSonuc, MilyonerSonuc, LigUye, LigHafta, LigSonuc, aktif_kullanici_getir)
MILYONER = milyoner.rotalari_kur(app, db, csrf, limiter, Kullanici, MilyonerSonuc, MilyonerAktif,
                                 aktif_kullanici_getir, KANONIK_SITE)
YILBASI = yilbasi_modulu.rotalari_kur(app, db, csrf, limiter, Kullanici, Bildirim, BildirimAbonelik,
                                      YilbasiAgac, YilbasiDilek, aktif_kullanici_getir, KANONIK_SITE)
PARTI = parti.rotalari_kur(app, db, socketio, limiter, PartiOdasi, KANONIK_SITE,
                           kod_dolu=lambda kod: DuelloOdasi.query.filter_by(oda_kodu=kod).first() is not None)
KIRAATHANE = kiraathane.rotalari_kur(app, db, socketio, limiter, KiraathaneMasasi, KANONIK_SITE, kod_dolu=lambda kod: (
    PARTI['masalar'].getir(kod) is not None or DuelloOdasi.query.filter_by(oda_kodu=kod).first() is not None))
hata_bildir.rotalari_kur(app, db, limiter, SoruHata, Oyun, aktif_kullanici_getir, admin_gerekli)
yanlislar.rotalari_kur(app, db, limiter, YanlisSoru, Oyun, Soru, _oyun_icerigi, aktif_kullanici_getir)
google_giris.rotalari_kur(app, db, limiter, Kullanici, GoogleHesap, KANONIK_SITE, lambda: _sonraki_sayfa())
TANIMA = tanima.rotalari_kur(app, db, limiter, TaniTest, TaniCevap, aktif_kullanici_getir, KANONIK_SITE)
SINIF = sinif.rotalari_kur(app, db, limiter, Sinif, SinifOgrenci, Oyun, Soru, _oyun_icerigi, aktif_kullanici_getir)
kis_kupasi.rotalari_kur(app, db, EtkinlikOdul, Kullanici, Oyun, OyunSonuc, MilyonerSonuc, aktif_kullanici_getir,
                        LIG['aralik_xp'], lig.gun_utc)
KOSU = kosu.rotalari_kur(app, db, limiter, Kosu, SoruOran, RankPuan, Kullanici, aktif_kullanici_getir, KANONIK_SITE)
CANLI = canli.rotalari_kur(app, db, socketio, limiter, HypeSonuc, Kullanici, Oyun, Soru, _oyun_icerigi, aktif_kullanici_getir, istemci_ip, KANONIK_SITE)
import hangisi_tasi
with app.app_context():
    try:
        _tasinan = hangisi_tasi.tasi(db, Oyun, HangisiOyun, HangisiSoru)
        if _tasinan:
            print(f"✅ {_tasinan} Hangisi testi normal testlere taşındı.")
    except Exception as e:
        db.session.rollback()
        print(f"⚠️ Hangisi testleri taşınamadı: {e!r}")
    try:
        import blog_ek
        if blog_ek.ekle(db, BlogMakale):
            print("✅ Yeni blog yazıları eklendi.")
    except Exception as e:
        db.session.rollback()
        print(f"⚠️ Blog yazıları eklenemedi: {e!r}")
    try:
        import test_rehberleri as _tr
        _d = _tr.sorulari_duzelt(db, Soru)
        if _d:
            print(f"✅ {_d} test sorusu düzeltildi.")
    except Exception as e:
        db.session.rollback()
        print(f"⚠️ Test soruları düzeltilemedi: {e!r}")
    try:
        # Eski yazılarda kalan şirket ibaresini veritabanından da temizle
        for _m in BlogMakale.query.filter(BlogMakale.icerik.contains('Onur Çakal A.Ş.')).all():
            _m.icerik = (_m.icerik.replace('Onur Çakal A.Ş. vizyonuyla ortaya çıkan bu yapı', 'Ortaya çıkan bu yapı')
                         .replace('Onur Çakal A.Ş.', 'HangiEasy'))
        db.session.commit()
        import blog_rehber
        _r = blog_rehber.uygula(db, BlogMakale)
        if _r:
            print(f"✅ {_r} uzun rehber yazısı eklendi/güncellendi.")
    except Exception as e:
        db.session.rollback()
        print(f"⚠️ Rehber yazıları eklenemedi: {e!r}")


def _rozet_verisi(kullanici_id):
    """Günlük bulmaca dışındaki rozetler ve seri için kullanıcının genel etkinliği."""
    k = db.session.get(Kullanici, kullanici_id)
    sonuclar = (OyunSonuc.query.filter_by(kullanici_id=kullanici_id)
                .with_entities(OyunSonuc.oyun_id, OyunSonuc.dogru, OyunSonuc.toplam, OyunSonuc.birim, OyunSonuc.tarih).all())
    modlar = set()
    if sonuclar:
        idler = list({s.oyun_id for s in sonuclar})
        modlar = {m for (m,) in Oyun.query.filter(Oyun.id.in_(idler)).with_entities(Oyun.oyun_modu).all()}
    takipci = 0
    try:
        takipci = k.takipcileri.count() if k else 0
    except Exception:
        db.session.rollback()
    return dict(
        sonuclar=sonuclar, modlar=modlar,
        olusturulan=Oyun.query.filter_by(olusturan_id=kullanici_id).count(),
        yorum=Yorum.query.filter_by(kullanici_id=kullanici_id).count(),
        begeni=Begeni.query.filter_by(kullanici_id=kullanici_id).count(),
        takipci=takipci, coin=(k.he_coin or 0) if k else 0,
        kozmetik=len([x for x in ((k.sahip_olunan_cerceveler or '') + ',' + (k.sahip_olunan_unvanlar or '')).split(',') if x]) if k else 0,
    )


gunluk.EK_VERI = _rozet_verisi


# --- Kullanıcıların yeni mod testleri: içerik düzenleyici ---
from yeni_modlar import DUZENLENEBILIR_MODLAR, icerik_dogrula
import hangi_yer


def _duzenleyebilir_mi(oyun):
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'):
        return False
    aktif = aktif_kullanici_getir()
    return bool(aktif and (oyun.olusturan_id == aktif.id or kadi == ADMIN_KULLANICI))


@app.route('/mod-duzenle/<int:oyun_id>')
def mod_duzenle(oyun_id):
    oyun = Oyun.query.get_or_404(oyun_id)
    if oyun.oyun_modu not in DUZENLENEBILIR_MODLAR:
        return redirect(url_for('soru_ekle', oyun_id=oyun.id))
    if not _duzenleyebilir_mi(oyun):
        return redirect(url_for('giris'))
    return render_template('modlar/duzenle.html', oyun=oyun, icerik=_oyun_icerigi(oyun))


@app.route('/api/mod-icerik/<int:oyun_id>', methods=['POST'])
@limiter.limit("60 per hour")
def mod_icerik_kaydet(oyun_id):
    oyun = Oyun.query.get_or_404(oyun_id)
    if oyun.oyun_modu not in DUZENLENEBILIR_MODLAR or not _duzenleyebilir_mi(oyun):
        return jsonify(hata='Bu testi düzenleme yetkin yok.'), 403
    try:
        temiz = icerik_dogrula(oyun.oyun_modu, request.get_json(silent=True) or {})
    except ValueError as e:
        return jsonify(hata=str(e)), 400
    oyun.icerik = json.dumps(temiz, ensure_ascii=False)
    db.session.commit()
    return jsonify(tamam=True, url=url_for('oyun_sayfasi', oyun_id=oyun.id))


# Hangi Yer?: fotoğrafı dünya haritasında bul (/hangi-yer)
hangi_yer.rotalari_kur(app, db, Oyun, limiter, _oyun_icerigi, _duzenleyebilir_mi,
                       lambda: supabase.storage.from_("medya"), _oturum_veya_ip)


@app.route('/oyun/<int:oyun_id>/ses-parcasi')
def ses_parcasi(oyun_id):
    """Sesli quiz testlerinin zor modu: şarkı 1, 2, 4, 8 ve 16 saniyelik parçalarla açılır."""
    oyun = Oyun.query.get_or_404(oyun_id)
    if oyun.oyun_modu != 'sesli_quiz':
        return redirect(url_for('oyun_sayfasi', oyun_id=oyun_id))
    return render_template('modlar/ses_parcasi.html', aktif_oyun=oyun_id, oyun_basligi=oyun.baslik,
                           oyun=oyun, test_bilgisi=_test_bilgisi(oyun, mod='ses_parcasi'), icerik={},
                           meydan=_meydan_coz(request.args.get('m'), oyun.id))


# --- Meydan okuma: "X bu testte 8/10 yaptı, geçebilir misin?" linki ---
# Skor imzalı bir token içinde taşınır; veritabanı gerekmez, sonradan değiştirilemez.
MEYDAN_BIRIMLERI = {'puan', 'seri', 'sonuc', 'metin'}
meydan_imzaci = URLSafeSerializer(app.config['SECRET_KEY'] or 'gelistirme', salt='meydan-okuma')


def _meydan_isim_temizle(isim):
    isim = re.sub(r'[<>"\'`\\]', '', (isim or '')).strip()
    isim = re.sub(r'\s+', ' ', isim)[:20]
    return isim or 'Bir arkadaşın'


def _meydan_metin_temizle(metin):
    metin = re.sub(r'[<>"`\\]', '', str(metin or '')).strip()
    return re.sub(r'\s+', ' ', metin)[:40]


def _meydan_coz(token, oyun_id):
    """Geçerli bir meydan okuma tokenını sözlüğe çevirir; geçersizse None."""
    if not token or len(token) > 400:
        return None
    try:
        v = meydan_imzaci.loads(token)
        if int(v.get('o')) != oyun_id:
            return None
        meydan = {'isim': _meydan_isim_temizle(v.get('i')), 'skor': int(v.get('s', 0)),
                  'metin': _meydan_metin_temizle(v.get('r')),
                  'dogru': v.get('d'), 'toplam': v.get('t'),
                  'birim': v.get('b') if v.get('b') in MEYDAN_BIRIMLERI else 'puan', 'sure': int(v.get('z') or 0) or None}
        if meydan['toplam'] is not None:
            meydan['toplam'] = int(meydan['toplam'])
            meydan['dogru'] = int(meydan['dogru'] or 0)
        return meydan
    except (BadSignature, ValueError, TypeError, AttributeError):
        return None


# Paylaşım önizleme görselleri (meydan okuma ve milyoner sonucu)
import og_gorsel
og_gorsel.rotalari_kur(app, db, Oyun, limiter, _meydan_coz, MILYONER['sonuc_coz'])


@app.route('/api/meydan-okuma', methods=['POST'])
@limiter.limit("60 per hour")
def meydan_okuma_olustur():
    veri = request.get_json(silent=True) or {}
    try:
        oyun = db.session.get(Oyun, int(veri.get('oyun_id')))
        skor = max(0, min(int(veri.get('skor', 0)), 10_000_000))
        toplam = veri.get('toplam')
        dogru = veri.get('dogru')
        if toplam is not None:
            toplam = max(0, min(int(toplam), 1000))
            dogru = max(0, min(int(dogru or 0), toplam))
    except (TypeError, ValueError):
        return jsonify({'hata': 'Geçersiz veri'}), 400
    if not oyun:
        return jsonify({'hata': 'Test bulunamadı'}), 404

    kadi = session.get('kullanici_adi')
    if kadi and not kadi.startswith('Misafir_'):
        isim = kadi
    else:
        isim = veri.get('isim')
    isim = _meydan_isim_temizle(isim)
    birim = veri.get('birim') if veri.get('birim') in MEYDAN_BIRIMLERI else 'puan'

    veri_token = {'o': oyun.id, 'i': isim, 's': skor, 'd': dogru, 't': toplam, 'b': birim}
    if type(veri.get('sure')) in (int, float) and 0 < veri['sure'] < 36e5:      # toplam cevap süresi (ms): eşit doğruda hız kazandırır
        veri_token['z'] = int(veri['sure'])
    if birim in ('sonuc', 'metin'):
        veri_token['r'] = _meydan_metin_temizle(veri.get('metin'))
        if not veri_token['r']:
            return jsonify({'hata': 'Sonuç metni eksik'}), 400
    token = meydan_imzaci.dumps(veri_token)
    if veri.get('mod') == 'ses_parcasi' and oyun.oyun_modu == 'sesli_quiz':
        yol = url_for('ses_parcasi', oyun_id=oyun.id)
    else:
        yol = url_for('oyun_sayfasi', oyun_id=oyun.id)
    url = KANONIK_SITE + yol + '?m=' + token
    return jsonify({'url': url, 'isim': isim})


import resimli_testler
import test_rehberleri


def _test_bilgisi(oyun, mod=None):
    """Test sayfasının altındaki "Bu test hakkında" bölümü için sunucuda üretilen içerik."""
    mod = mod or oyun.oyun_modu
    try:
        icerik = _oyun_icerigi(oyun)
        sorular = Soru.query.filter_by(oyun_id=oyun.id).all()
        en = (oyun.dil or 'tr') == 'en'
        ayni_dil = (Oyun.dil == 'en') if en else db.or_(Oyun.dil.is_(None), Oyun.dil != 'en')
        benzerler = (Oyun.query.filter(Oyun.kategori == oyun.kategori, Oyun.id != oyun.id, ayni_dil)
                     .order_by(Oyun.oynanma_sayisi.desc()).limit(6).all())
        if len(benzerler) < 4:
            haric = [oyun.id] + [b.id for b in benzerler]
            benzerler += (Oyun.query.filter(~Oyun.id.in_(haric), ayni_dil)
                          .order_by(Oyun.oynanma_sayisi.desc()).limit(6 - len(benzerler)).all())
        rehber = (MOD_REHBERLERI_EN.get(mod) if en else None) or MOD_REHBERLERI.get(mod) or MOD_REHBERLERI['normal']
        return {
            # Taşınan çoktan seçmeli testlerin yazısı kendi içeriğinde (TEST_YAZILARI kimlikleri eski testlere ait)
            'yazi': icerik.get('tanitim', '') if (en or mod == 'coktan_secmeli')
                    else (TEST_YAZILARI.get(oyun.id, '') or icerik.get('tanitim', '')),
            'rehber': rehber,
            'soru_sayisi': len(sorular) or icerik.get('oge_sayisi', 0),
            'adaylar': ([a['ad'] for a in icerik.get('adaylar', [])] if mod == 'turnuva_agaci'
                        else adaylari_cikar(mod, sorular)),
            'benzerler': benzerler,
            'hazirlayan': oyun.olusturan.kullanici_adi if getattr(oyun, 'olusturan', None) else 'HangiEasy',
            # Teste özel elle yazılmış bilgi bölümleri ve testin kendi verisinden cevap/açıklama listesi
            'bolumler': [] if en else test_rehberleri.BOLUMLER.get((oyun.baslik or '').strip(), []),
            'cevaplar': test_rehberleri.cevap_anahtari(mod, sorular, icerik, en=en),
            'foto_kaynaklari': resimli_testler.kaynaklar(icerik),
        }
    except Exception as e:  # içerik bölümü bozulsa bile oyun açılmaya devam eder
        print(f"⚠️ Test bilgisi üretilemedi ({oyun.id}): {e!r}")
        return None
@app.route('/api/harita_skor_kaydet', methods=['POST'])
def harita_skor_kaydet():
    data = request.json
    try:
        yeni_skor = HaritaSkor(
            oyun_turu=data['oyun_turu'],
            kullanici_adi=data['kullanici_adi'],
            bulunan_sehir_sayisi=int(data['bulunan_sehir_sayisi']),
            gecen_sure_saniye=int(data['gecen_sure_saniye'])
        )
        db.session.add(yeni_skor)
        db.session.commit()
        return jsonify({'status': 'success'})
    except Exception:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': 'Skor kaydedilemedi.'}), 400

@app.route('/api/harita_liderlik_tablosu/<oyun_turu>')
def harita_liderlik_tablosu(oyun_turu):
    skorlar = HaritaSkor.query.filter_by(oyun_turu=oyun_turu)\
        .order_by(HaritaSkor.bulunan_sehir_sayisi.desc(), HaritaSkor.gecen_sure_saniye.asc())\
        .limit(10).all()
    
    sonuclar = []
    for s in skorlar:
        sonuclar.append({
            'kullanici_adi': s.kullanici_adi,
            'bulunan_sehir_sayisi': s.bulunan_sehir_sayisi,
            'gecen_sure_saniye': s.gecen_sure_saniye,
            'tarih': s.tarih.strftime('%d.%m.%Y')
        })
    return jsonify(sonuclar)

@app.route('/api/sorular/<int:oyun_id>')
def api_sorular(oyun_id):
    sorular = Soru.query.filter_by(oyun_id=oyun_id).all()
    # 🚀 VİTRİNE GİDEN KARGO: Artık doğru cevap (casus) da paketin içinde!
    return jsonify([{
        "id": s.id,
        "secenekler": str(s.secenekler), 
        "resim_url": str(s.resim_url),
        "dogru_cevap": str(s.dogru_cevap) # <-- SİSTEMİ ÇÖKERTEN EKSİK BUYDU!
    } for s in sorular])
# --- 🛒 MAĞAZA & SATIN ALMA SİSTEMİ ---
# (flash zaten yukarıda import edildi)

# ==========================================
# 🛒 MAĞAZA VE ÖDEME SİSTEMLERİ (GEÇİCİ OLARAK ASKIYA ALINDI)
# Şirket stratejisi gereği ödeme altyapısı onaylanana kadar uyku modundalar.
# ==========================================

@app.route('/magaza')
def magaza():
    if 'kullanici_adi' not in session or session['kullanici_adi'].startswith('Misafir_'):
        return redirect(url_for('giris'))
    kullanici = Kullanici.query.filter_by(kullanici_adi=session['kullanici_adi']).first()
    return render_template('magaza.html', kullanici=kullanici)

@app.route('/api/satin_al', methods=['POST'])
def satin_al():
    if 'kullanici_adi' not in session or session['kullanici_adi'].startswith('Misafir_'):
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401
        
    data = request.json or {}
    urun_id = data.get('urun_id')
    urun_tipi = data.get('urun_tipi') # 'cerceve', 'unvan', 'bilet' vb.

    fiyat = MAGAZA_URUNLERI.get((urun_id, urun_tipi))
    if fiyat is None:
        return jsonify({"status": "error", "mesaj": "Geçersiz ürün!"}), 400

    kullanici = aktif_kullanici_getir()
    if not kullanici:
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401

    if kullanici.he_coin < fiyat:
        return jsonify({"status": "error", "mesaj": "Yetersiz HE-Coin bakiyesi!"}), 400
        
    # Eğer bu ürüne zaten sahipse engelle (Biletler hariç, biletler tekrar alınabilir)
    if urun_tipi == 'cerceve':
        envanter = kullanici.sahip_olunan_cerceveler.split(',') if kullanici.sahip_olunan_cerceveler else []
        if urun_id in envanter:
            return jsonify({"status": "error", "mesaj": "Bu çerçeveye zaten sahipsiniz!"}), 400
        envanter.append(urun_id)
        kullanici.sahip_olunan_cerceveler = ','.join(envanter)
        kullanici.profil_cercevesi = urun_id # Otomatik kuşan
        
    elif urun_tipi == 'unvan':
        envanter = kullanici.sahip_olunan_unvanlar.split(',') if kullanici.sahip_olunan_unvanlar else []
        if urun_id in envanter:
            return jsonify({"status": "error", "mesaj": "Bu unvana zaten sahipsiniz!"}), 400
        envanter.append(urun_id)
        kullanici.sahip_olunan_unvanlar = ','.join(envanter)
        kullanici.aktif_unvan = urun_id # Otomatik kuşan (rütbe ayrı sistem, ona dokunma)
        
    elif urun_tipi == 'guclendirici':
        tamam, mesaj = LIG['dondurucu_ekle'](kullanici)
        if not tamam:
            db.session.rollback()
            return jsonify({"status": "error", "mesaj": mesaj}), 400

    elif urun_tipi == 'boss_bileti':
        if kullanici.boss_bileti_alindi:
             return jsonify({"status": "error", "mesaj": "Zaten aktif bir Boss Arenası biletin var!"}), 400
        kullanici.boss_bileti_alindi = True
    
    # Parayı düş
    kullanici.he_coin -= fiyat
    
    # Bildirim oluştur
    bildirim = Bildirim(
        kullanici_id=kullanici.id,
        mesaj=f"Sistem: {fiyat} 🪙 karşılığında yeni eşya aldın. Envanterini kontrol et!"
    )
    db.session.add(bildirim)
    
    db.session.commit()
    return jsonify({"status": "success", "mesaj": "Satın alma başarılı!", "kalan_coin": kullanici.he_coin})

@app.route('/api/bilet_kullan', methods=['POST'])
def bilet_kullan():
    if 'kullanici_adi' not in session or session['kullanici_adi'].startswith('Misafir_'):
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401
    
    kullanici = aktif_kullanici_getir()
    if not kullanici:
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401

    data = request.json or {}
    tip = data.get('tip', 'boss')
    
    if tip == 'boss':
        if not kullanici.boss_bileti_alindi:
            return jsonify({"status": "error", "mesaj": "Aktif bir Boss biletin yok!"}), 400
        kullanici.boss_bileti_alindi = False
        db.session.commit()
        return jsonify({"status": "success", "mesaj": "Boss bileti kullanıldı!"})
    
    return jsonify({"status": "error", "mesaj": "Geçersiz bilet tipi!"}), 400


# --- 💳 STRIPE GERÇEK ÖDEME AKIŞI ---
# @app.route('/odeme-baslat/<paket>')
# def odeme_baslat(paket):
#     ... (Buradaki tüm kodlar yorum satırında kalacak) ...

# @app.route('/odeme-basarili/<int:miktar>')
# def odeme_basarili(miktar):
#     ... (Buradaki tüm kodlar yorum satırında kalacak) ...

# --- 💎 KOZMETİK MAĞAZASI YAPAY ZEKASI ---
# @app.route('/api/cerceve_al/<cerceve_id>', methods=['POST'])
# def cerceve_al(cerceve_id):
#     ... (Buradaki tüm kodlar yorum satırında kalacak) ...
@app.route('/istatistikler/<int:oyun_id>')
def istatistikler_sayfasi(oyun_id):
    # 1. Oyunu bul
    oyun = Oyun.query.get_or_404(oyun_id)
    
    # 🚀 İŞTE MOTOR BURADA ÇALIŞACAK!
    ist_listesi = Istatistik.query.filter_by(oyun_id=oyun_id).order_by(Istatistik.sampiyonluk_sayisi.desc()).all()
    
    # 3. Toplam oyu hesapla
    toplam = sum(ist.sampiyonluk_sayisi for ist in ist_listesi)
    
    # 4. Paketi HTML'e teslim et
    return render_template('istatistikler.html', 
                           oyun=oyun, 
                           istatistikler=ist_listesi, 
                           toplam_oy=toplam)
@app.route('/boss-arenasi')
def boss_arenasi():
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'):
        return redirect(url_for('giris'))

    kullanici = Kullanici.query.filter_by(kullanici_adi=kadi).first()
    if not kullanici:
        session.clear()
        return redirect(url_for('giris'))
    return render_template('boss_arenasi.html',
                           bakiye=kullanici.he_coin,
                           bilet_alindi=kullanici.boss_bileti_alindi)
@app.route('/api/boss_abone', methods=['POST'])
@limiter.limit("3 per hour")
def boss_abone():
    data = request.json or {}
    eposta = data.get('eposta', '').strip()
    if not eposta or '@' not in eposta:
        return jsonify({'status': 'error', 'message': 'Geçersiz e-posta'}), 400
    
    # Check if already subscribed
    mevcut = BossAbone.query.filter_by(eposta=eposta).first()
    if mevcut:
        return jsonify({'status': 'success', 'message': 'Zaten kayıtlı'})
    
    yeni_abone = BossAbone(eposta=eposta)
    db.session.add(yeni_abone)
    db.session.commit()
    
    html, metin = eposta_hazirla(
        'Boss radarı açık', ['Boss Arenası açıldığında sana buradan haber vereceğiz.'],
        'Bu e-postayı Boss Arenası bildirimine adresini yazdığın için aldın.', simge='🎯')
    send_email_via_resend(eposta, 'Boss uyanınca ilk sen öğreneceksin', html, metin)
    
    return jsonify({'status': 'success'})

@app.route('/api/boss_giris', methods=['POST'])
def boss_giris():
    kullanici = aktif_kullanici_getir()
    if not kullanici:
        return jsonify({"status": "error", "mesaj": "Giriş yapmanız gerekiyor!"}), 401
    giris_ucreti = 250

    # — Zaten bilet almış mı?
    if kullanici.boss_bileti_alindi:
        return jsonify({"status": "error", "mesaj": "Zaten bir bileting var patron! Etkinlik başlayana kadar bekle."}), 400

    if kullanici.he_coin >= giris_ucreti:
        kullanici.he_coin -= giris_ucreti
        kullanici.boss_bileti_alindi = True   # Bir daha alamaz
        db.session.commit()
        return jsonify({"status": "success", "yeni_bakiye": kullanici.he_coin, "mesaj": "Arenaya giriş bileti alındı!"})
    else:
        return jsonify({"status": "error", "mesaj": "Fakirler giremez! Mağazadan coin al patron."}), 400

@app.route('/oyun-sil/<int:oyun_id>', methods=['POST'])
def oyun_sil(oyun_id):
    kadi = session.get('kullanici_adi')
    if not kadi or kadi.startswith('Misafir_'):
        return redirect(url_for('giris'))
    
    oyun = Oyun.query.get_or_404(oyun_id)
    kullanici = aktif_kullanici_getir()
    if not kullanici or oyun.olusturan_id != kullanici.id:
        return "Bu testi silme yetkiniz yok!", 403

    _oyunu_tamamen_sil(oyun)
    db.session.commit()
    return redirect(url_for('profil'))


def _oyunu_tamamen_sil(oyun):
    """Oyunu ve ona bağlı tüm satırları siler (commit etmez)."""
    Soru.query.filter_by(oyun_id=oyun.id).delete()
    Istatistik.query.filter_by(oyun_id=oyun.id).delete()
    gunluk.GunlukSonuc.query.filter_by(oyun_id=oyun.id).delete()
    OlcumSayac.query.filter_by(oyun_id=oyun.id).delete(synchronize_session=False)
    for model in (OyunSure, OyunSonuc, Yorum, Begeni, YanlisSoru):
        model.query.filter_by(oyun_id=oyun.id).delete()
    DuelloOdasi.query.filter_by(oyun_id=oyun.id).delete()
    YayinOdasi.query.filter_by(oyun_id=oyun.id).delete()
    db.session.delete(oyun)

def _sonraki_sayfa():
    """Girişten önce açılmak istenen sayfa (oturumda saklanır). Yalnızca bilinen iç adresler kabul edilir."""
    adres = session.pop('sonra', None)
    return adres if adres and re.fullmatch(r'/yilbasi/kur|/oyun/\d{1,9}/siralama', adres) else None


@app.route('/kayit', methods=['GET', 'POST'])
@limiter.limit("5 per minute", methods=['POST'])
def kayit():
    # Misafir olarak skor kaydedip gelenleri yakala
    if request.args.get('hangisi_oyun_id') and request.args.get('hangisi_skor'):
        session['pending_hangisi_oyun_id'] = request.args.get('hangisi_oyun_id')
        session['pending_hangisi_skor'] = request.args.get('hangisi_skor')

    if request.method == 'POST':
        ad_soyad = request.form.get('ad_soyad')
        kullanici_adi = request.form.get('kullanici_adi')
        eposta = request.form.get('eposta')
        dogum_tarihi = request.form.get('dogum_tarihi')
        sifre = request.form.get('sifre')

        mevcut_kullanici = Kullanici.query.filter((Kullanici.eposta == eposta) | (Kullanici.kullanici_adi == kullanici_adi)).first()
        if mevcut_kullanici:
            flash("Bu e-posta veya kullanıcı adı zaten kullanımda! Lütfen giriş yapın veya başka bir tane deneyin.", "error")
            return redirect(url_for('kayit'))

        hashed_sifre = generate_password_hash(sifre, method='pbkdf2:sha256')
        rastgele_kod = f"{secrets.randbelow(900000) + 100000}"

        yeni_kullanici = Kullanici(
            ad_soyad=ad_soyad,
            kullanici_adi=kullanici_adi,
            eposta=eposta,
            dogum_tarihi=dogum_tarihi,
            sifre_hash=hashed_sifre, 
            onayli_mi=False,
            onay_kodu=rastgele_kod
        )
        
        db.session.add(yeni_kullanici)
        try:
            db.session.commit()
        except IntegrityError:      # aynı ad ya da e-posta aynı anda iki kez gönderildi
            db.session.rollback()
            flash("Bu e-posta veya kullanıcı adı zaten kullanımda! Lütfen giriş yapın veya başka bir tane deneyin.", "error")
            return redirect(url_for('kayit'))

        # Onaysız hesap /giris'te de girebiliyor: kod gecikse ya da hiç gelmese de üye yoluna devam eder
        session['kullanici_adi'] = kullanici_adi
        session['onayli_mi'] = False
        session['rol'] = 'uye'

        gitti, _ = send_email_via_resend(eposta, *onay_epostasi(kullanici_adi, rastgele_kod))
        session['kod_gitmedi'] = not gitti
        session['onay_bekleyen_eposta'] = eposta
        return redirect(url_for('dogrula'))

    return render_template('kayit.html')

@app.route('/dogrula', methods=['GET', 'POST'])
@limiter.limit("10 per minute", methods=['POST'])
def dogrula():
    eposta = session.get('onay_bekleyen_eposta')
    if not eposta:
        flash("Önce giriş yapmalısınız veya kayıt olmalısınız.", "error")
        return redirect(url_for('giris'))
        
    kullanici = Kullanici.query.filter_by(eposta=eposta).first()
    if not kullanici:
        session.pop('onay_bekleyen_eposta', None)
        return redirect(url_for('giris'))
        
    if kullanici.onayli_mi:
        session.pop('onay_bekleyen_eposta', None)
        return render_template('dogrulama_basarili.html', sonra=_sonraki_sayfa())

    if request.method == 'POST':
        girilen_kod = request.form.get('kod')
        
        if girilen_kod and girilen_kod.strip() == kullanici.onay_kodu:
            kullanici.onayli_mi = True
            kullanici.onay_kodu = None
            kullanici.he_coin += 100
            db.session.commit()
            
            session.pop('onay_bekleyen_eposta', None)
            session['kullanici_adi'] = kullanici.kullanici_adi
            session['onayli_mi'] = True
            
            # --- MİSAFİR TRIVIA SKOR KAYDI KONTROLÜ ---
            pending_oyun = session.get('pending_hangisi_oyun_id')
            pending_skor = session.get('pending_hangisi_skor')
            if pending_oyun and pending_skor:
                try:
                    yeni_skor = HangisiSkor(
                        oyun_id=int(pending_oyun),
                        kullanici_adi=kullanici.kullanici_adi,
                        puan=int(pending_skor)
                    )
                    db.session.add(yeni_skor)
                    db.session.commit()
                    # Temizle
                    session.pop('pending_hangisi_oyun_id', None)
                    session.pop('pending_hangisi_skor', None)
                except Exception as e:
                    pass
            # ------------------------------------------
            
            return render_template('dogrulama_basarili.html', sonra=_sonraki_sayfa())
        else:
            flash("Hatalı kod girdiniz! Lütfen e-postanızı kontrol edin.", "error")
            
    return render_template('dogrula.html', eposta=eposta, kod_gitmedi=session.get('kod_gitmedi'),
                           agac_kuracak=session.get('sonra') == '/yilbasi/kur')
@app.route('/giris', methods=['GET', 'POST'])
@limiter.limit("5 per minute", methods=['POST'])
def giris():
    hata = None
    if request.method == 'POST':
        kullanici = Kullanici.query.filter_by(kullanici_adi=request.form['kullanici_adi']).first()
        if kullanici and check_password_hash(kullanici.sifre_hash, request.form['sifre']):
            # Onaylı olsun olmasın girişe izin ver
            session['kullanici_adi'] = kullanici.kullanici_adi
            session['onayli_mi'] = kullanici.onayli_mi  # Profile banner için
            session['rol'] = kullanici.rol or 'uye'
            return redirect(_sonraki_sayfa() or url_for('dashboard'))
        else:
            hata = "Kullanıcı adı veya şifre hatalı!"
    return render_template('giris.html', hata=hata)
@app.route('/cikis')
def cikis():
    session.clear()
    return redirect(url_for('dashboard'))

@app.route('/sifremi-unuttum', methods=['GET', 'POST'])
@limiter.limit("5 per minute", methods=['POST'])
def sifremi_unuttum():
    if request.method == 'POST':
        eposta = request.form.get('eposta')
        kullanici = Kullanici.query.filter_by(eposta=eposta).first()
        
        if kullanici:
            token = s.dumps(eposta, salt='sifre-sifirlama')
            site_url = os.getenv('SITE_URL', 'https://hangieasy.com').rstrip('/')
            sifirlama_linki = f"{site_url}/sifreyi-yenile/{token}"
            
            html, metin = eposta_hazirla(
                'Şifreni yenile', ['Merhaba %s, yeni şifre belirlemek için düğmeye bas.' % kullanici.kullanici_adi],
                'Bağlantı 1 saat geçerli. Bu isteği sen yapmadıysan bu e-postayı yok say, şifren değişmez.',
                simge='🔒', buton=('Yeni şifre belirle', sifirlama_linki))
            db.session.commit()     # e-posta beklenirken veritabanı bağlantısı tutulmasın

            success, _ = send_email_via_resend(eposta, 'HangiEasy şifreni yenile', html, metin)
            if not success:
                flash("E-posta şu an gönderilemedi. Lütfen biraz sonra tekrar dene.", "error")
                return redirect(url_for('sifremi_unuttum'))
            
        flash("Eğer bu e-posta adresi sistemimizde kayıtlıysa, şifre sıfırlama bağlantısı gönderdik.", "success")
        return redirect(url_for('sifremi_unuttum'))
        
    return render_template('sifremi_unuttum.html')

@app.route('/sifreyi-yenile/<token>', methods=['GET', 'POST'])
def sifreyi_yenile(token):
    try:
        eposta = s.loads(token, salt='sifre-sifirlama', max_age=3600)
    except SignatureExpired:
        flash("Şifre sıfırlama linkinin süresi dolmuş. Lütfen tekrar istek gönderin.", "error")
        return redirect(url_for('sifremi_unuttum'))
    except Exception:
        flash("Geçersiz şifre sıfırlama linki.", "error")
        return redirect(url_for('sifremi_unuttum'))
        
    if request.method == 'POST':
        sifre = request.form.get('sifre')
        sifre_tekrar = request.form.get('sifre_tekrar')
        
        if sifre != sifre_tekrar:
            flash("Şifreler eşleşmiyor!", "error")
            return redirect(url_for('sifreyi_yenile', token=token))
            
        kullanici = Kullanici.query.filter_by(eposta=eposta).first()
        if not kullanici:
            flash("Kullanıcı bulunamadı.", "error")
            return redirect(url_for('giris'))
            
        hashed_sifre = generate_password_hash(sifre, method='pbkdf2:sha256')
        kullanici.sifre_hash = hashed_sifre
        db.session.commit()
        
        flash("Şifreniz başarıyla güncellendi. Şimdi giriş yapabilirsiniz.", "success")
        return redirect(url_for('giris'))
        
    return render_template('sifreyi_yenile.html')


@app.route('/yeniden-dogrula')
def yeniden_dogrula():
    kadi = session.get('kullanici_adi')
    eposta = session.get('onay_bekleyen_eposta')
    
    kullanici = None
    if kadi and not kadi.startswith('Misafir_'):
        kullanici = Kullanici.query.filter_by(kullanici_adi=kadi).first()
    elif eposta:
        kullanici = Kullanici.query.filter_by(eposta=eposta).first()
        
    if not kullanici:
        return redirect(url_for('giris'))

    if kullanici.onayli_mi:
        flash("✅ Hesabın zaten onaylanmış!", "success")
        return redirect(url_for('profil'))

    rastgele_kod = f"{secrets.randbelow(900000) + 100000}"
    adres, ad = kullanici.eposta, kullanici.kullanici_adi
    kullanici.onay_kodu = rastgele_kod
    db.session.commit()

    success, _ = send_email_via_resend(adres, *onay_epostasi(ad, rastgele_kod, yeni=True))
    session['onay_bekleyen_eposta'] = adres
    session['kod_gitmedi'] = not success
    if success:
        flash("Yeni kod e-posta adresine gönderildi.", "success")
    return redirect(url_for('dogrula'))

@app.route('/god-mode')
@admin_gerekli
def god_mode():
    # ... geri kalan kodlar ...
    toplam_kullanici = Kullanici.query.count()
    toplam_test = Oyun.query.count() + HangisiOyun.query.count()
    tum_kullanicilar = Kullanici.query.order_by(Kullanici.he_coin.desc()).all() 
    tum_oyunlar = Oyun.query.all()
    tum_hangisi_oyunlar = HangisiOyun.query.all()
    
    return render_template('admin.html', 
                           tk=toplam_kullanici, 
                           tt=toplam_test, 
                           kullanicilar=tum_kullanicilar,
                           oyunlar=tum_oyunlar,
                           hangisi_oyunlar=tum_hangisi_oyunlar)
# 🚀 CEO İNFAZ MOTORU: KULLANICI BANLAMA
# 🚀 CEO İNFAZ MOTORU: KULLANICI BANLAMA (SQLAlchemy Versiyonu)
@app.route('/admin-kullanici-sil/<int:id>', methods=['POST'])
@admin_gerekli
def kullanici_sil(id):
    silinecek_kullanici = Kullanici.query.get_or_404(id)
    _kullaniciyi_tamamen_sil(silinecek_kullanici)
    db.session.commit()
    
    # İşlem bitince hemen CEO paneline geri dön
    return redirect(url_for('god_mode'))


# 🚀 CEO İNFAZ MOTORU: KULLANICI DÜZENLEME (HE COIN, RÜTBE, ONAY)
@app.route('/admin-kullanici-duzenle/<int:id>', methods=['POST'])
@admin_gerekli
def kullanici_duzenle(id):
    kullanici = Kullanici.query.get_or_404(id)
    he_coin = request.form.get('he_coin', type=int)
    rutbe = request.form.get('rutbe')
    rol = request.form.get('rol')
    onayli_mi = request.form.get('onayli_mi') == 'on'
    
    if he_coin is not None:
        kullanici.he_coin = he_coin
    if rutbe:
        kullanici.rutbe = rutbe
    if rol is not None and rol.strip():
        kullanici.rol = rol.strip()
    kullanici.onayli_mi = onayli_mi
    
    db.session.commit()
    flash(f"Patron, {kullanici.kullanici_adi} adlı üyenin verileri güncellendi!", "success")
    return redirect(url_for('god_mode'))

# 🚀 CEO İNFAZ MOTORU: TEST SİLME (SQLAlchemy Versiyonu)
@app.route('/admin-test-sil/<int:id>', methods=['POST'])
@admin_gerekli
def test_sil(id):
    silinecek_test = Oyun.query.get_or_404(id)
    _oyunu_tamamen_sil(silinecek_test)
    db.session.commit()
    
    # İşlem bitince hemen CEO paneline geri dön
    return redirect(url_for('god_mode'))

# 🚀 CEO İNFAZ MOTORU: HANGİSİ TEST SİLME
@app.route('/admin-hangisi-test-sil/<int:id>', methods=['POST'])
@admin_gerekli
def hangisi_test_sil(id):
    silinecek_test = HangisiOyun.query.get_or_404(id)
    
    # Teste bağlı soruları, skorları ve tepkileri temizle
    HangisiSoru.query.filter_by(oyun_id=id).delete()
    HangisiSkor.query.filter_by(oyun_id=id).delete()
    HangisiTepki.query.filter_by(oyun_id=id).delete()
    
    db.session.delete(silinecek_test)
    db.session.commit()
    
    return redirect(url_for('god_mode'))

@app.route('/aydinlatma-metni') # Bak burada tire (-) var!
def aydinlatma_metni():
    return render_template('aydinlatma_metni.html') # Burada alt çizgi (_) var çünkü dosya adı böyle.

@app.route('/api/takip_listesi/<kadi>/<tip>', methods=['GET'])
def takip_listesi(kadi, tip):
    # kadi: profili görüntülenen kişi
    # tip: 'takipciler' veya 'takip_edilenler'
    hedef = Kullanici.query.filter_by(kullanici_adi=kadi).first_or_404()
    oturum_kadi = session.get('kullanici_adi')
    aktif_kullanici = Kullanici.query.filter_by(kullanici_adi=oturum_kadi).first() if oturum_kadi and not oturum_kadi.startswith('Misafir_') else None

    if tip == 'takipciler':
        liste = hedef.takipcileri.all()
    elif tip == 'takip_edilenler':
        liste = hedef.takip_ettikleri.all()
    else:
        return jsonify({"hata": "Geçersiz tip"}), 400

    sonuc = []
    for k in liste:
        takip_ediyor_mu = False
        if aktif_kullanici and aktif_kullanici.id != k.id:
            takip_ediyor_mu = aktif_kullanici.takip_ettikleri.filter(takipciler.c.takip_edilen_id == k.id).count() > 0
        
        avatar = k.profil_resmi if k.profil_resmi else '/static/default-avatar.png'
        sonuc.append({
            "kullanici_adi": k.kullanici_adi,
            "avatar_url": avatar,
            "takip_ediyor_mu": takip_ediyor_mu,
            "kendisi_mi": (aktif_kullanici and aktif_kullanici.id == k.id)
        })

    return jsonify({"kullanicilar": sonuc})

@app.route('/kullanici-sozlesmesi')
def kullanici_sozlesmesi():
    return render_template('kullanici_sozlesmesi.html')

@app.route('/pp-guncelle', methods=['POST'])
def pp_guncelle():
    kullanici = aktif_kullanici_getir()
    if not kullanici: return redirect(url_for('giris'))

    dosya = request.files.get('profil_fotografi')
    if dosya and dosya.filename != '':
        uzanti = dosya_uzantisi(dosya.filename)
        if uzanti not in IZINLI_GORSEL_UZANTILARI:
            flash("Sadece PNG, JPG, GIF veya WEBP yükleyebilirsin.", "error")
            return redirect(url_for('profil'))
        dosya_adi = f"pp_{kullanici.id}_{uuid.uuid4().hex}.{uzanti}"
        
        # Supabase'e fırlatıyoruz!
        supabase.storage.from_("medya").upload(
            path=dosya_adi, 
            file=dosya.read(), 
            file_options={"content-type": dosya.content_type, "x-upsert": "true"}
        )
        
        # Resmin herkese açık URL'ini çek ve kasaya kaydet
        resim_url = supabase.storage.from_("medya").get_public_url(dosya_adi)

        kullanici.profil_resmi = resim_url
        db.session.commit()
        
    return redirect(url_for('profil'))

@app.route('/veri-gizlilik')
def veri_gizlilik():
    return render_template('veri_gizlilik.html')
from datetime import datetime

# 🚀 CTO DOKUNUŞU: HangiEasy Rütbe ve İlerleme Motoru
def ilerleme_kaydet(kullanici_adi, kazanilan_puan=0):
    kullanici = Kullanici.query.filter_by(kullanici_adi=kullanici_adi).first()
    
    if not kullanici:
        return False # Eğer misafirse ilerleme kaydetme
        
    bugun = datetime.now().strftime('%Y-%m-%d')

    # 1. Günlük Sıfırlama Kontrolü (Yeni bir gün mü?)
    if kullanici.son_gorev_tarihi != bugun:
        kullanici.gunluk_test_sayaci = 0
        kullanici.gunluk_odul_alindi = False
        kullanici.son_gorev_tarihi = bugun

    # 2. İlerlemeyi Yaz (Skor Ekle ve Sayaçları Artır)
    kullanici.he_coin += kazanilan_puan # Oyundan kazandığı puanı coin'e veya puana dönüştür
    kullanici.cozulen_test_sayisi += 1
    kullanici.gunluk_test_sayaci += 1

    # 3. RÜTBE ALGORİTMASI (Şirket Hiyerarşisi)
    rutbe_bilgisi = get_rutbe_bilgisi(kullanici.cozulen_test_sayisi)
    kullanici.rutbe = rutbe_bilgisi['mevcut']

    # Kasayı Kilitle
    db.session.commit()
    return True


# --- 📱 MOBİL UYGULAMA API UÇ NOKTALARI (PHASE 1) ---

@app.route('/api/auth/register', methods=['POST'])
@limiter.limit("5 per minute")
def api_auth_register():
    data = request.get_json()
    if not data:
        return jsonify({'success': False, 'message': 'Veri alınamadı.'}), 400
    
    ad_soyad = data.get('ad_soyad')
    kullanici_adi = data.get('kullanici_adi')
    eposta = data.get('eposta')
    sifre = data.get('sifre')
    
    if not all([ad_soyad, kullanici_adi, eposta, sifre]):
        return jsonify({'success': False, 'message': 'Lütfen tüm alanları doldurun.'}), 400
        
    mevcut_kullanici = Kullanici.query.filter((Kullanici.eposta == eposta) | (Kullanici.kullanici_adi == kullanici_adi)).first()
    if mevcut_kullanici:
        return jsonify({'success': False, 'message': 'Bu e-posta veya kullanıcı adı zaten kullanımda.'}), 409
        
    hashed_sifre = generate_password_hash(sifre, method='pbkdf2:sha256')
    yeni_kullanici = Kullanici(
        ad_soyad=ad_soyad,
        kullanici_adi=kullanici_adi,
        eposta=eposta,
        dogum_tarihi="",
        sifre_hash=hashed_sifre,
        onayli_mi=True  # Mobil için otomatik onay
    )
    db.session.add(yeni_kullanici)
    db.session.commit()
    
    token = s.dumps({'kullanici_adi': kullanici_adi}, salt='mobil-api-token')
    return jsonify({'success': True, 'message': 'Kayıt başarılı.', 'token': token}), 201

@app.route('/api/auth/login', methods=['POST'])
@limiter.limit("5 per minute")
def api_auth_login():
    data = request.get_json()
    if not data:
        return jsonify({'success': False, 'message': 'Veri alınamadı.'}), 400
        
    kullanici_adi = data.get('kullanici_adi')
    sifre = data.get('sifre')
    
    kullanici = Kullanici.query.filter_by(kullanici_adi=kullanici_adi).first()
    if kullanici and check_password_hash(kullanici.sifre_hash, sifre):
        token = s.dumps({'kullanici_adi': kullanici.kullanici_adi}, salt='mobil-api-token')
        return jsonify({
            'success': True, 
            'token': token,
            'user': {
                'kullanici_adi': kullanici.kullanici_adi,
                'ad_soyad': kullanici.ad_soyad,
                'he_coin': kullanici.he_coin,
                'rutbe': kullanici.rutbe
            }
        }), 200
    
    return jsonify({'success': False, 'message': 'Kullanıcı adı veya şifre hatalı.'}), 401

@app.route('/api/user/profile', methods=['GET'])
def api_user_profile():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({'success': False, 'message': 'Token bulunamadı.'}), 401
        
    token = auth_header.split(' ')[1]
    try:
        data = s.loads(token, salt='mobil-api-token', max_age=86400 * 30) # 30 gün geçerli token
        kullanici_adi = data.get('kullanici_adi')
    except Exception:
        return jsonify({'success': False, 'message': 'Geçersiz veya süresi dolmuş token.'}), 401
        
    kullanici = Kullanici.query.filter_by(kullanici_adi=kullanici_adi).first()
    if not kullanici:
        return jsonify({'success': False, 'message': 'Kullanıcı bulunamadı.'}), 404
        
    return jsonify({
        'success': True,
        'profile': {
            'ad_soyad': kullanici.ad_soyad,
            'kullanici_adi': kullanici.kullanici_adi,
            'he_coin': kullanici.he_coin,
            'rutbe': kullanici.rutbe,
            'cozulen_test_sayisi': kullanici.cozulen_test_sayisi,
            'profil_resmi': kullanici.profil_resmi
        }
    }), 200

@app.route('/api/games', methods=['GET'])
def api_games():
    oyunlar = Oyun.query.all()
    oyun_listesi = []
    for oyun in oyunlar:
        oyun_listesi.append({
            'id': oyun.id,
            'baslik': oyun.baslik,
            'kategori': oyun.kategori,
            'oyun_modu': oyun.oyun_modu,
            'oynanma_sayisi': oyun.oynanma_sayisi
        })
    return jsonify({'success': True, 'games': oyun_listesi}), 200

@app.route('/api/shop/items', methods=['GET'])
def api_shop_items():
    items = [
        {'id': 'cerceve_standart', 'name': 'Standart', 'price': 0, 'type': 'frame'},
        {'id': 'cerceve_siber', 'name': 'Siber Komuta', 'price': 500, 'type': 'frame'},
        {'id': 'unvan_korsan', 'name': 'Siber Korsan', 'price': 1000, 'type': 'title'}
    ]
    return jsonify({'success': True, 'items': items}), 200
# ==========================================
# 🚀 HANGISI (QUIZEI TARZI) TRIVIA SİSTEMİ
# ==========================================

# --- Eski "Hangisi?" bölümü kaldırıldı: testler normal testlere taşındı (hangisi_tasi.py),
# "Kim HE-Coin'er Olmak İster?" ayrı oyun modu oldu (milyoner.py). Eski adresler kalıcı yönlenir.
@app.route('/hangisi')
def hangisi_panel():
    return redirect('/', code=301)


@app.route('/hangisi/<int:id>')
def hangisi_oyun_sayfasi(id):
    eski = db.session.get(HangisiOyun, id)
    if eski and hangisi_tasi.MILYONER_ISARETI in (eski.baslik or ''):
        return redirect(url_for('milyoner_sayfasi'), code=301)
    yeni = hangisi_tasi.tasinmis_oyun(Oyun, id)
    return redirect(url_for('oyun_sayfasi', oyun_id=yeni.id) if yeni else '/', code=301)


@app.route('/ads.txt')
def serve_ads_txt():
    return send_from_directory('static', 'ads.txt')

@app.route('/sitemap.xml')
def serve_sitemap_xml():
    """Veritabanındaki tüm testler, Hangisi oyunları ve blog yazılarıyla güncel sitemap."""
    from xml.sax.saxutils import escape as xml_escape
    sabit = ['/', '/en', '/passaparola', '/guess-valorant', '/guess-lol', '/guess-turkey',
             '/guess-world', '/guess-word', '/hangi-yer', '/oyun-secenekleri', '/goodbye-2026', '/world-cup-2026', '/kim-he-coiner-olmak-ister', '/yilbasi', '/beni-ne-kadar-taniyorsun', '/sinif', '/kis-kupasi', '/gunun-global-oyunu', '/en/global-daily', '/all-in', '/en/all-in', '/rank', '/en/rank', '/hype-saati', '/en/hype-hour', '/canli-oda', '/en/live-room', '/blog', '/kiraathane', '/pisti', '/101-okey', '/parti-oyunlari',
             '/tombala', '/isim-sehir-hayvan', '/sessiz-sinema', '/5-saniye', '/ben-kimim', '/yasakli-kelime', '/sabotaj',
             '/turkiye-ne-kadar-biliyor', '/en/how-much-do-people-know',
             '/hangi-hikaye', '/komplike-futbol', '/hakkimizda', '/iletisim',
             '/veri-gizlilik', '/kullanici-sozlesmesi', '/aydinlatma-metni']
    adresler = [(yol, datetime(2026, 12, 22) if yol in ('/yilbasi', '/goodbye-2026', '/hangi-yer', '/oyun-secenekleri', '/parti-oyunlari') or yol in PARTI['yollar']
                       else datetime(2026, 12, 25) if yol in KIRAATHANE['yollar'] else None) for yol in sabit]
    adresler += [('/oyun/%d' % o.id, o.gundem_tarihi if o.gundem else None) for o in
                 Oyun.query.with_entities(Oyun.id, Oyun.gundem, Oyun.gundem_tarihi).order_by(Oyun.id).all()]
    # Otomatik üretilen ince sayfalar (günün cevabı, web hikâyeleri, arşivler) noindex: sitemap'e girmez.
    adresler += [('/blog/%s' % m.slug, m.tarih) for m in BlogMakale.query.all() if m.yeterli]
    satirlar = ['<?xml version="1.0" encoding="UTF-8"?>',
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for yol, tarih in adresler:
        satir = '<url><loc>%s</loc>' % xml_escape(KANONIK_SITE + yol)
        if tarih:
            satir += '<lastmod>%s</lastmod>' % tarih.strftime('%Y-%m-%d')
        satirlar.append(satir + '</url>')
    satirlar.append('</urlset>')
    return '\n'.join(satirlar), 200, {'Content-Type': 'application/xml; charset=utf-8'}

@app.route('/hesabi-sil', methods=['POST'])
def hesabi_sil():
    kullanici = aktif_kullanici_getir()
    if not kullanici:
        return redirect(url_for('giris'))

    _kullaniciyi_tamamen_sil(kullanici)
    db.session.commit()

    session.clear()
    flash("Hesabın ve tüm verilerin kalıcı olarak silindi. Seni özleyeceğiz!", "success")
    return redirect(url_for('dashboard'))


def _kullaniciyi_tamamen_sil(kullanici):
    """Kullanıcıyı ve ona bağlı tüm verileri siler (commit etmez)."""
    YILBASI['kullanici_verisini_sil'](kullanici.id)
    TANIMA['kullanici_verisini_sil'](kullanici.id)
    SINIF['kullanici_verisini_sil'](kullanici.id)
    KOSU['kullanici_sil'](kullanici.id)
    CANLI['kullanici_sil'](kullanici.id)
    gunluk.GunlukSonuc.query.filter_by(kullanici_id=kullanici.id).delete()
    BildirimAbonelik.query.filter_by(kullanici_id=kullanici.id).delete()
    SoruHata.query.filter_by(kullanici_id=kullanici.id).update({'kullanici_id': None})
    for model in (Yorum, Begeni, YanlisSoru, GoogleHesap, EtkinlikOdul):
        model.query.filter_by(kullanici_id=kullanici.id).delete()
    OyunSonuc.query.filter_by(kullanici_id=kullanici.id).update({'kullanici_id': None})
    for oyun in Oyun.query.filter_by(olusturan_id=kullanici.id).all():
        _oyunu_tamamen_sil(oyun)

    for h_oyun in HangisiOyun.query.filter_by(olusturan_id=kullanici.id).all():
        HangisiSoru.query.filter_by(oyun_id=h_oyun.id).delete()
        HangisiSkor.query.filter_by(oyun_id=h_oyun.id).delete()
        HangisiTepki.query.filter_by(oyun_id=h_oyun.id).delete()
        db.session.delete(h_oyun)

    HangisiSkor.query.filter_by(kullanici_adi=kullanici.kullanici_adi).delete()
    HangisiTepki.query.filter_by(kullanici_adi=kullanici.kullanici_adi).delete()
    Bildirim.query.filter_by(kullanici_id=kullanici.id).delete()
    db.session.execute(takipciler.delete().where(
        (takipciler.c.takip_eden_id == kullanici.id) | (takipciler.c.takip_edilen_id == kullanici.id)
    ))
    db.session.delete(kullanici)

@app.route('/blog')
def blog_index():
    kullanici_adi = session.get('kullanici_adi')
    makaleler = [m for m in BlogMakale.query.order_by(BlogMakale.tarih.desc()).all() if m.yeterli]
    return render_template('blog.html', makaleler=makaleler, kullanici_adi=kullanici_adi)

@app.route('/blog/<slug>')
def blog_detay(slug):
    kullanici_adi = session.get('kullanici_adi')
    makale = BlogMakale.query.filter_by(slug=slug).first_or_404()
    
    # Görüntülenme sayısını artır
    makale.goruntulenme = db.func.coalesce(BlogMakale.goruntulenme, 0) + 1
    db.session.commit()
    
    return render_template('blog_detay.html', makale=makale, kullanici_adi=kullanici_adi)

@app.route('/hakkimizda')
def hakkimizda():
    kullanici_adi = session.get('kullanici_adi')
    return render_template('hakkimizda.html', kullanici_adi=kullanici_adi)

@app.route('/iletisim')
def iletisim():
    kullanici_adi = session.get('kullanici_adi')
    return render_template('iletisim.html', kullanici_adi=kullanici_adi, form_ts=int(time.time()))

@app.route('/iletisim-gonder', methods=['POST'])
@limiter.limit("5 per hour")
def iletisim_gonder():
    import re
    from markupsafe import escape

    # 1) Honeypot bot tuzağı: gerçek kullanıcı bu alanı görmez/doldurmaz
    if request.form.get('website', '').strip():
        flash("Mesajınız başarıyla gönderildi. En kısa sürede dönüş yapacağız.", "success")
        return redirect(url_for('iletisim'))

    # 2) Hız kontrolü: 3 saniyeden hızlı gönderen botları sessizce ele
    try:
        form_ts = int(request.form.get('form_ts', '0'))
    except ValueError:
        form_ts = 0
    if form_ts <= 0 or (int(time.time()) - form_ts) < 3:
        flash("Mesajınız başarıyla gönderildi. En kısa sürede dönüş yapacağız.", "success")
        return redirect(url_for('iletisim'))

    raw_adsoyad = request.form.get('adsoyad', '').strip()
    raw_eposta = request.form.get('eposta', '').strip()
    raw_konu = request.form.get('konu', '').strip()
    raw_mesaj = request.form.get('mesaj', '').strip()

    # 3) Spam / URL / bot içerik filtresi
    birlesik = f"{raw_adsoyad} {raw_eposta} {raw_konu} {raw_mesaj}".lower()
    url_var = bool(re.search(r'(https?://|www\.|\.[a-z]{2,4}/)', birlesik))
    spam_kelimeler = (
        'scam service', 'merepost.com', 'outreach4u', 'unsubscribe.php',
        'new clients outside your area', 'seo service', 'backlinks', 'casino', 'viagra'
    )
    if url_var or any(k in birlesik for k in spam_kelimeler) or len(raw_mesaj) < 10:
        flash("Mesajınız başarıyla gönderildi. En kısa sürede dönüş yapacağız.", "success")
        return redirect(url_for('iletisim'))

    adsoyad = escape(raw_adsoyad)
    eposta = escape(raw_eposta)
    konu = escape(raw_konu)
    mesaj = escape(raw_mesaj).replace('\n', Markup('<br>'))
    
    html_content = f"""
    <div style="font-family: sans-serif; padding: 20px; background: #f9f9f9; border-radius: 10px;">
        <h2 style="color: #333;">Yeni İletişim Formu Mesajı</h2>
        <p><strong>Ad Soyad:</strong> {adsoyad}</p>
        <p><strong>E-Posta:</strong> {eposta}</p>
        <p><strong>Konu:</strong> {konu}</p>
        <div style="background: #fff; padding: 15px; border-left: 4px solid #f39c12; margin-top: 15px;">
            <p style="margin: 0;"><strong>Mesaj:</strong><br>{mesaj}</p>
        </div>
    </div>
    """
    
    success, err = send_email_via_resend('hangieasy@gmail.com', f"İletişim Formu: {konu}", html_content)
    
    if success:
        flash("Mesajınız başarıyla gönderildi. En kısa sürede dönüş yapacağız.", "success")
    else:
        flash("Mesaj gönderilirken bir hata oluştu. Lütfen daha sonra tekrar deneyin.", "danger")
        
    return redirect(url_for('iletisim'))

@app.route('/robots.txt')
def robots_txt():
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /api/\n"
        "Disallow: /god-mode\n"
        "Disallow: /komplike$\n"
        "Disallow: /komplike/\n"
        "Disallow: /duello-kur/\n"
        "Disallow: /yayin-baslat/\n"
        "Disallow: /canli-izle/\n"
        "Disallow: /parti/gir\n"
        "Disallow: /kiraathane/gir\n"
        "\n"
        "Sitemap: " + KANONIK_SITE + "/sitemap.xml\n"
    )
    return content, 200, {'Content-Type': 'text/plain'}



if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=True)