"""Komplike Futbol paneli: üyeler formları doldurur, Mac'teki worker videoyu üretir.

Mac'e dışarıdan bağlanılmaz; worker bu siteyi yoklar (Bearer token).
Tablolar yenidir (komplike_*), mevcut tablolara dokunulmaz.
"""
import hmac
import json
import os
import re
import urllib.request
from datetime import datetime, timedelta
from functools import wraps
from pathlib import Path

from flask import Response, abort, jsonify, redirect, request, session, url_for

BASE = Path(__file__).parent / 'komplike'
STALE = timedelta(minutes=30)  # 'uretiliyor' bu süreden eskiyse yeniden verilir
MAX_BODY = 300_000
ROL_ADI = 'Analist&Bahisçi'  # sitedeki görünen rol adı (iç değer: editor)


def surum():
    """Önbellek aşımı: css/js değişince adres de değişir (Cloudflare eski dosyayı tutmasın)."""
    try:
        return str(int(max((BASE / 'web' / f).stat().st_mtime for f in ('style.css', 'ui.js'))))
    except OSError:
        return '0'


def norm(s):
    s = (s or '').lower()
    for a, b in (('ş', 's'), ('ç', 'c'), ('ğ', 'g'), ('ı', 'i'), ('ö', 'o'), ('ü', 'u')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z]', '', s)


def versiyon(h):
    v = surum()
    return h.replace('/komplike/style.css"', f'/komplike/style.css?v={v}"').replace('/komplike/ui.js"', f'/komplike/ui.js?v={v}"')


def init_komplike(app, db, csrf):
    katalog = json.loads((BASE / 'katalog.json').read_text(encoding='utf-8'))
    teams = katalog['teams']
    bet_keys = {b['key'] for b in katalog['bets']} | {'CUSTOM'}

    def find_team(name):
        n = norm(name)
        for t in teams:
            if norm(t['short']) == n or norm(t['name']) == n:
                return t
        for t in teams:
            if any(a in n for a in t['aliases']) or norm(t['name']) in n:
                return t
        return None

    class KomplikeUye(db.Model):
        __tablename__ = 'komplike_uye'
        id = db.Column(db.Integer, primary_key=True)
        kullanici_adi = db.Column(db.String(50), unique=True, nullable=False)
        takim = db.Column(db.String(60))  # editörün takımı (boş: takım kısıtı yok)
        rol = db.Column(db.String(10), default='editor')  # editor | admin
        aktif = db.Column(db.Boolean, default=True)

    class KomplikeKayit(db.Model):
        __tablename__ = 'komplike_kayit'
        __table_args__ = (db.UniqueConstraint('tur', 'anahtar', 'sahip', name='uq_komplike_kayit'),)
        id = db.Column(db.Integer, primary_key=True)
        tur = db.Column(db.String(10), nullable=False)  # mac | tahmin
        anahtar = db.Column(db.String(80), nullable=False)  # mac: gs-fb-2026-12-06, tahmin: hafta kimliği
        sahip = db.Column(db.String(50), nullable=False)
        veri = db.Column(db.Text, nullable=False)
        durum = db.Column(db.String(12), default='bekliyor')  # gonderildi | bekliyor | uretiliyor | hazir | hata
        mesaj = db.Column(db.Text)
        cikti = db.Column(db.String(200))
        guncelleme = db.Column(db.DateTime, default=datetime.utcnow)
        aldi = db.Column(db.DateTime)

    class KomplikeVideo(db.Model):
        __tablename__ = 'komplike_video'
        id = db.Column(db.Integer, primary_key=True)
        video_id = db.Column(db.String(16), unique=True, nullable=False)
        baslik = db.Column(db.String(300))
        yayin = db.Column(db.DateTime)
        izlenme = db.Column(db.Integer, default=0)
        sahip = db.Column(db.String(50))  # eski tek atama; yeni atamalar komplike_video_sahip tablosunda
        guncelleme = db.Column(db.DateTime, default=datetime.utcnow)

    class KomplikeVideoSahip(db.Model):
        __tablename__ = 'komplike_video_sahip'
        video_id = db.Column(db.String(16), primary_key=True)
        sahip = db.Column(db.String(50), primary_key=True)  # videoyu yapanlar (yönetici atar)

    class KomplikeSonuc(db.Model):
        """Maç bazlı ✅/❌ sonuçları. Kuponun kendisinden ayrıdır: kupon silinse ya da yeniden gönderilse de kalır."""
        __tablename__ = 'komplike_sonuc'
        __table_args__ = (db.UniqueConstraint('hafta', 'sahip', 'mac_key', name='uq_komplike_sonuc'),)
        id = db.Column(db.Integer, primary_key=True)
        hafta = db.Column(db.String(80), nullable=False)
        sahip = db.Column(db.String(50), nullable=False)
        mac_key = db.Column(db.String(160), nullable=False)
        sira = db.Column(db.Integer, default=0)
        sonuc = db.Column(db.String(10))  # tuttu | tutmadi | boş: sonuç bekleniyor

    class KomplikeVideoBegeni(db.Model):
        __tablename__ = 'komplike_video_begeni'
        video_id = db.Column(db.String(16), primary_key=True)
        begeni = db.Column(db.Integer, nullable=False)

    YT_HANDLE = 'KomplikeFutbol'
    VID = re.compile(r'^[A-Za-z0-9_-]{11}$')
    yt_durum = {'kanal': None, 'son': None, 'hata': None}

    def yt_get(url):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'tr'})
        with urllib.request.urlopen(req, timeout=12) as r:
            return r.read(3_000_000).decode('utf-8', 'replace')

    def begeni_yaz(vid, bulunan):
        """bulunan: regex eşleşmesi ya da None. YouTube beğeniyi vermezse eski değer kalır."""
        if not bulunan:
            return
        r = db.session.get(KomplikeVideoBegeni, vid)
        if r:
            r.begeni = int(bulunan.group(1))
        else:
            db.session.add(KomplikeVideoBegeni(video_id=vid, begeni=int(bulunan.group(1))))

    def begeniler():
        return {r.video_id: r.begeni for r in KomplikeVideoBegeni.query.all()}

    def yt_senkron(zorla=False):
        """Kanalın son videolarını (RSS) ve atanmış eski videoların izlenmesini çeker. En çok 10 dk'da bir."""
        simdi = datetime.utcnow()
        if not zorla and yt_durum['son'] and simdi - yt_durum['son'] < timedelta(minutes=10):
            return
        yt_durum['son'] = simdi
        try:
            if not yt_durum['kanal']:
                m = re.search(r'channel_id=(UC[A-Za-z0-9_-]{20,})', yt_get(f'https://www.youtube.com/@{YT_HANDLE}'))
                if not m:
                    raise ValueError('Kanal bulunamadı')
                yt_durum['kanal'] = m.group(1)
            xml = yt_get(f"https://www.youtube.com/feeds/videos.xml?channel_id={yt_durum['kanal']}")
            gorulen = set()
            for e in re.findall(r'<entry>(.*?)</entry>', xml, re.S):
                vid = re.search(r'<yt:videoId>([^<]+)<', e)
                if not vid or not VID.match(vid.group(1)):
                    continue
                vid = vid.group(1)
                gorulen.add(vid)
                baslik = re.search(r'<title>([^<]*)<', e)
                yayin = re.search(r'<published>([^<]+)<', e)
                izl = re.search(r'<media:statistics[^>]*views="(\d+)"', e)
                v = KomplikeVideo.query.filter_by(video_id=vid).first() or KomplikeVideo(video_id=vid)
                if not v.id:
                    db.session.add(v)
                import html as _h
                v.baslik = _h.unescape(baslik.group(1))[:300] if baslik else vid
                try:
                    v.yayin = datetime.strptime(yayin.group(1)[:19], '%Y-%m-%dT%H:%M:%S') if yayin else None
                except ValueError:
                    pass
                v.izlenme = int(izl.group(1)) if izl else (v.izlenme or 0)
                v.guncelleme = simdi
                begeni_yaz(vid, re.search(r'<media:starRating count="(\d+)"', e))  # starRating sayısı = beğeni
            # RSS'te artık görünmeyen ama atanmış videolar: izlenmeyi izleme sayfasından al
            atananlar = atamalar()
            for v in KomplikeVideo.query.filter(KomplikeVideo.video_id.in_(list(atananlar))).limit(60).all():
                if v.video_id in gorulen:
                    continue
                h = yt_get(f'https://www.youtube.com/watch?v={v.video_id}')
                begeni_yaz(v.video_id, re.search(r'"likeCount":"(\d+)"', h))
                m = re.search(r'"viewCount":"(\d+)"', h)
                if m:
                    v.izlenme, v.guncelleme = int(m.group(1)), simdi
            db.session.commit()
            yt_durum['hata'] = None
        except Exception as ex:  # ağ/ayrıştırma hatası siteyi düşürmesin; eski veri gösterilir
            db.session.rollback()
            yt_durum['hata'] = str(ex)[:120]

    def atamalar():
        """{video_id: [kullanıcılar]}. Tabloda satır yoksa eski tek atama (sahip) geçerli."""
        out = {}
        for r in KomplikeVideoSahip.query.order_by(KomplikeVideoSahip.sahip).all():
            out.setdefault(r.video_id, []).append(r.sahip)
        for v in KomplikeVideo.query.filter(KomplikeVideo.sahip.isnot(None)).all():
            out.setdefault(v.video_id, [v.sahip])
        return out

    def video_json(v, atama, begeni):
        return {'id': v.video_id, 'baslik': v.baslik, 'yayin': v.yayin.isoformat() + 'Z' if v.yayin else None, 'izlenme': v.izlenme or 0, 'sahipler': atama.get(v.video_id, []), 'begeni': begeni.get(v.video_id)}

    def admins():
        return {x.strip() for x in os.getenv('KOMPLIKE_ADMINS', 'onur').split(',') if x.strip()}

    ROL = 'analist&bahisçi'
    CO_ADMIN_ROL = 'co-admin'

    def roller(rol_metni):
        return [r.strip().lower() for r in (rol_metni or '').split(',') if r.strip()]

    def uye_mi(rol_metni):
        return ROL in roller(rol_metni)

    def co_admin_mi(rol_metni):
        return CO_ADMIN_ROL in roller(rol_metni)

    def current():
        kadi = session.get('kullanici_adi')
        if not kadi or kadi.startswith('Misafir_'):
            return None
        row = db.session.execute(db.text('select rol from kullanici where kullanici_adi=:k'), {'k': kadi}).first()
        if not row:
            return None
        u = KomplikeUye.query.filter_by(kullanici_adi=kadi, aktif=True).first()
        takim = u.takim if u else None
        if kadi in admins():
            return {'kadi': kadi, 'rol': 'admin', 'takim': None}
        if uye_mi(row[0]):
            return {'kadi': kadi, 'rol': 'editor', 'takim': takim}
        if co_admin_mi(row[0]):
            return {'kadi': kadi, 'rol': 'viewer', 'takim': None}
        return None

    def uyeler_sirali():
        """Kupon girecek herkes: yönetici önce, sonra siteye kayıt sırasıyla Analist&Bahisçi'ler."""
        rows = db.session.execute(db.text('select id, kullanici_adi, rol from kullanici order by id')).all()
        adm = admins()
        liste = [r[1] for r in rows if r[1] in adm or uye_mi(r[2])]
        return sorted(liste, key=lambda k: (k not in adm,))  # sort kararlı: kayıt sırası korunur

    @app.context_processor
    def komplike_sekme():
        me = current()
        return {'komplike_uye': me is not None, 'komplike_rol': me['rol'] if me else None}

    def gerekli(admin_only=False, write=False):
        def deco(f):
            @wraps(f)
            def w(*a, **kw):
                me = current()
                if not me:
                    if request.path.startswith('/komplike/api/'):
                        return jsonify(errors=['Giriş gerekli ya da bu bölüme yetkin yok']), 401
                    return redirect(url_for('giris'))
                if admin_only and me['rol'] != 'admin':
                    return jsonify(errors=['Sadece yönetici']), 403
                if write and me['rol'] == 'viewer':
                    if request.path.startswith('/komplike/api/'):
                        return jsonify(errors=['Co-Admin sadece görüntüleyebilir; işlem yetkisi Analist&Bahisçi ve Yöneticiye aittir.']), 403
                    return redirect(url_for('komplike_panel'))
                return f(me, *a, **kw)
            return w
        return deco

    # ---------- sayfalar
    def sayfa(dosya, me):
        h = (BASE / 'web' / dosya).read_text(encoding='utf-8')
        h = h.replace("'/leagues/", "'/komplike/leagues/").replace("'/api/", "'/komplike/api/").replace('href="/style.css"', 'href="/komplike/style.css"')
        h = h.replace('href="/tahmin"', 'href="/komplike/tahmin"').replace('href="/"', 'href="/komplike/analiz"')
        h = re.sub(r"<script>fetch\('/komplike/api/me'\).*?</script>\s*", '', h, flags=re.S)
        from flask_wtf.csrf import generate_csrf
        h = h.replace('src="/ui.js"', 'src="/komplike/ui.js"')
        v = surum()
        h = h.replace('href="/komplike/style.css"', f'href="/komplike/style.css?v={v}"').replace('src="/komplike/ui.js"', f'src="/komplike/ui.js?v={v}"')
        if dosya == 'predictions.html':  # editör: tek tahminci (kendisi), hafta kimliği otomatik
            ad = re.sub(r'[\\"\'<>&]', '', me['kadi']).capitalize()
            h = h.replace('</head>', '<script>window.KF_SINGLE="%s"</script></head>' % ad, 1)
        h = h.replace('<head>', f'<head><meta name="csrf-token" content="{generate_csrf()}">', 1)
        h = h.replace('</body>', SNIPPET + '</body>', 1)
        return Response(h, mimetype='text/html')

    @app.route('/komplike')
    @gerekli()
    def komplike_panel(me):
        from flask_wtf.csrf import generate_csrf
        return Response(versiyon(PANEL.replace('__ME__', json.dumps(me)).replace('__CSRF__', generate_csrf())), mimetype='text/html')

    @app.route('/komplike/analiz')
    @gerekli(write=True)
    def komplike_analiz(me):
        return sayfa('form.html', me)

    @app.route('/komplike/tahmin')
    @gerekli(write=True)
    def komplike_tahmin(me):
        return sayfa('predictions.html', me)

    @app.route('/komplike/ui.js')
    def komplike_js():
        return Response((BASE / 'web' / 'ui.js').read_text(encoding='utf-8'), mimetype='text/javascript', headers={'Cache-Control': 'public, max-age=300'})

    @app.route('/komplike/leagues/<lig>.png')
    def komplike_lig_logo(lig):
        if lig not in ('superlig', 'ucl', 'uel', 'uecl'):
            abort(404)
        return Response((BASE / 'web' / 'leagues' / f'{lig}.png').read_bytes(), mimetype='image/png', headers={'Cache-Control': 'public, max-age=86400'})

    @app.route('/komplike/style.css')
    def komplike_css():
        return Response((BASE / 'web' / 'style.css').read_text(encoding='utf-8'), mimetype='text/css', headers={'Cache-Control': 'public, max-age=300'})

    # ---------- form API
    @app.route('/komplike/api/me')
    @gerekli()
    def k_me(me):
        return jsonify(name=me['kadi'], role=me['rol'], rol_adi=ROL_ADI, takim=me['takim'])

    @app.route('/komplike/api/teams')
    @gerekli()
    def k_teams(me):
        return jsonify([{'name': t['name'], 'short': t['short']} for t in teams])

    @app.route('/komplike/api/squads')
    @gerekli()
    def k_squads(me):
        return jsonify(katalog.get('squads', {}))

    @app.route('/komplike/api/bets')
    @gerekli()
    def k_bets(me):
        return jsonify(bets=katalog['bets'], groups=katalog['groups'], colors=katalog['colors'])

    @app.route('/komplike/api/sample')
    @gerekli()
    def k_sample(me):
        return Response((BASE / 'ornek_mac.json').read_text(encoding='utf-8'), mimetype='application/json')

    @app.route('/komplike/api/pred/sample')
    @gerekli()
    def k_pred_sample(me):
        return Response((BASE / 'ornek_tahmin.json').read_text(encoding='utf-8'), mimetype='application/json')

    def body():
        raw = request.get_data(cache=False)
        if len(raw) > MAX_BODY:
            abort(413)
        try:
            d = json.loads(raw)
        except ValueError:
            abort(400)
        if not isinstance(d, dict):
            abort(400)
        return d

    def mac_anahtarlari(picks):
        """Kuponun her maçı için kararlı anahtar (ev|deplasman). Aynı maç iki kez varsa #2, #3 eklenir."""
        gorulen, out = {}, []
        for p in picks:
            m = (p or {}).get('match') or {}
            k = f"{norm(m.get('home', ''))}|{norm(m.get('away', ''))}"[:150]
            gorulen[k] = gorulen.get(k, 0) + 1
            out.append(k if gorulen[k] == 1 else f'{k}#{gorulen[k]}')
        return out

    def sonuc_esitle(row):
        """Kuponun maç listesini sonuç tablosuna yansıtır; mevcut ✅/❌ korunur.
        Eski kuponlardaki gömülü 'sonuc' ilk eşitlemede tabloya taşınır. Kupon SİLİNİNCE bu çağrılmaz: satırlar kalır."""
        try:
            picks = json.loads(row.veri).get('picks') or []
        except ValueError:
            return
        keys = mac_anahtarlari(picks)
        mevcut = {r.mac_key: r for r in KomplikeSonuc.query.filter_by(hafta=row.anahtar, sahip=row.sahip).all()}
        for i, (k, p) in enumerate(zip(keys, picks)):
            r = mevcut.pop(k, None)
            gomulu = p.get('sonuc') if p.get('sonuc') in ('tuttu', 'tutmadi') else None
            if r:
                r.sira = i
                if r.sonuc is None and gomulu:
                    r.sonuc = gomulu
            else:
                db.session.add(KomplikeSonuc(hafta=row.anahtar, sahip=row.sahip, mac_key=k, sira=i, sonuc=gomulu))
        for r in mevcut.values():  # kuponda artık olmayan maçlar
            db.session.delete(r)

    def esitle_ve_kaydet(rows):
        """Okuma uçlarında toplu eşitleme. İki istek aynı anda ilk eşitlemeyi yaparsa biri sessizce geri alınır."""
        for r in rows:
            sonuc_esitle(r)
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()

    def sonuclar_json(row):
        """Kuponun maçları için {mac_key: sonuc}. Tablo yetkilidir; eski gömülü sonuç yedek olarak kullanılır."""
        return {r.mac_key: r.sonuc for r in KomplikeSonuc.query.filter_by(hafta=row.anahtar, sahip=row.sahip).all() if r.sonuc}

    def kaydet(tur, anahtar, me, veri, takim=None):
        row = KomplikeKayit.query.filter_by(tur=tur, anahtar=anahtar, sahip=me['kadi']).first()
        if tur == 'mac':
            baska = KomplikeKayit.query.filter(KomplikeKayit.tur == 'mac', KomplikeKayit.anahtar == anahtar, KomplikeKayit.sahip != me['kadi']).first()
            if baska and me['rol'] != 'admin':
                return None, f'Bu maçı {baska.sahip} zaten girdi. Değişiklik için ona ya da yöneticiye haber ver.'
            if baska:  # yönetici ezer
                row = baska
        if not row:
            row = KomplikeKayit(tur=tur, anahtar=anahtar, sahip=me['kadi'])
            db.session.add(row)
        if row.durum == 'uretiliyor' and row.aldi and datetime.utcnow() - row.aldi < STALE:
            return None, 'Video şu an üretiliyor, bitince tekrar gönder.'
        row.veri = json.dumps(veri, ensure_ascii=False)
        row.guncelleme = datetime.utcnow()
        row.mesaj = None
        row.cikti = None
        row.durum = 'bekliyor' if tur == 'mac' else 'gonderildi'
        return row, None

    @app.route('/komplike/api/save', methods=['POST'])
    @gerekli(write=True)
    def k_save(me):
        d = body()
        mac = d.get('mac') or {}
        lig = mac.get('lig_id') or 'superlig'
        if lig not in ('superlig', 'ucl', 'uel', 'uecl'):
            return jsonify(errors=['Geçersiz lig']), 422
        ev_ad, dep_ad = str(mac.get('ev', '')).strip(), str(mac.get('deplasman', '')).strip()
        ev, dep = find_team(ev_ad), find_team(dep_ad)
        tarih = str(mac.get('tarih', ''))[:10]
        if lig == 'superlig':
            gecerli = bool(ev and dep)
        else:  # Avrupa kupaları: rakip yabancı olabilir (elle yazılır), en az bir takım Türk takımı olmalı
            gecerli = bool(ev_ad and dep_ad and (ev or dep))
        if not gecerli or not re.match(r'^\d{4}-\d{2}-\d{2}$', tarih):
            return jsonify(errors=['Ev sahibi, deplasman ' + ('(listeden)' if lig == 'superlig' else '(en az biri Türk takımı)') + ' ve tarih zorunlu']), 422
        eksik = []
        mv = d.get('macin_adami') or {}
        mvler = [('Maçın adamı', mv)] if 'takim' in mv or not ('ev' in mv or 'dep' in mv) else [(f'Maçın adamı ({"ev sahibi" if t == "ev" else "deplasman"})', mv.get(t) or {}) for t in ('ev', 'dep')]
        for ad, v in mvler:
            if not isinstance(v.get('oyuncu'), int):
                eksik.append(f'{ad}: oyuncu seç')
            if not isinstance(v.get('puan'), (int, float)) or isinstance(v.get('puan'), bool):
                eksik.append(f'{ad}: puan yaz')
            if not isinstance(v.get('istatistik'), list) or len(v['istatistik']) < 2:
                eksik.append(f'{ad}: en az 2 istatistik satırı doldur (etiket ve değer)')
        if eksik:
            return jsonify(errors=eksik), 422
        kisa = lambda t, ad: (t['short'] if t else (norm(ad)[:6] or 'x')).lower()
        anahtar = f"{kisa(ev, ev_ad)}-{kisa(dep, dep_ad)}-{tarih}"
        row, err = kaydet('mac', anahtar, me, d)
        if err:
            return jsonify(errors=[err]), 409
        db.session.commit()
        return jsonify(id=anahtar, mesaj='Gönderildi. Bilgisayar açıkken video otomatik üretilir; durum aşağıda görünür.')

    @app.route('/komplike/api/pred/save', methods=['POST'])
    @gerekli(write=True)
    def k_pred_save(me):
        d = body()
        try:
            hno = int(d.get('week'))
        except (TypeError, ValueError):
            hno = 0
        if not 1 <= hno <= 60:
            return jsonify(errors=['Hafta numarasını yaz (1-60). Herkes aynı hafta numarasını yazmalı.']), 422
        hafta = f'hafta-{hno}-{datetime.utcnow().year}'  # kimliği sunucu üretir: herkes aynı gruba düşer
        d['id'] = hafta
        picks = d.get('picks')
        if not isinstance(picks, list) or not picks:
            return jsonify(errors=['En az bir tahmin ekle']), 422
        if not isinstance(d.get('predictors'), list) or len(d['predictors']) != 1:
            return jsonify(errors=['Tam olarak 1 tahminci (sen) olmalı']), 422
        for p in picks:
            for b in (p or {}).get('badges', []):
                if b.get('type') not in bet_keys:
                    return jsonify(errors=[f"Bilinmeyen tahmin türü: {b.get('type')}"]), 422
        row, err = kaydet('tahmin', hafta, me, d)
        if err:
            return jsonify(errors=[err]), 409
        db.session.flush()
        sonuc_esitle(row)
        bekliyor = degerlendir_hafta(hafta)
        db.session.commit()
        return jsonify(id=hafta, mesaj=f'Hafta {hno}: ' + durum_metni_hafta(hafta, bekliyor))

    def gerekli_sayi():
        n = os.getenv('KOMPLIKE_TAHMINCI_SAYISI')
        if n and n.isdigit():
            return int(n)
        isimler = set(uyeler_sirali())
        return max(1, len(isimler))

    def degerlendir_hafta(hafta, zorla=False):
        rows = KomplikeKayit.query.filter_by(tur='tahmin', anahtar=hafta).all()
        if not zorla and len({r.sahip for r in rows}) < gerekli_sayi():
            return False
        for r in rows:
            if r.durum in ('gonderildi', 'hata', 'hazir'):
                r.durum, r.mesaj, r.cikti = 'bekliyor', None, None
        return True

    def durum_metni_hafta(hafta, tamam):
        n = KomplikeKayit.query.filter_by(tur='tahmin', anahtar=hafta).count()
        if tamam:
            return f'Tahminin alındı. {n}/{gerekli_sayi()} kupon tamam: video üretim sırasına girdi.'
        return f'Tahminin alındı. {n}/{gerekli_sayi()} kupon tamam; hepsi gelince video otomatik üretilir.'

    @app.route('/komplike/api/durum')
    @gerekli()
    def k_durum(me):
        q = KomplikeKayit.query.order_by(KomplikeKayit.guncelleme.desc()).limit(60)
        out = []
        for r in q.all():
            if me['rol'] != 'admin' and r.sahip != me['kadi']:
                continue
            item = {'id': r.id, 'tur': r.tur, 'anahtar': r.anahtar, 'sahip': r.sahip, 'durum': r.durum, 'mesaj': r.mesaj, 'cikti': r.cikti, 'zaman': r.guncelleme.isoformat() + 'Z'}
            if r.tur == 'tahmin':
                gonderen = [x.sahip for x in KomplikeKayit.query.filter_by(tur='tahmin', anahtar=r.anahtar).all()]
                item['sayi'] = len(gonderen)
                item['gonderenler'] = gonderen
                item['gerekli'] = gerekli_sayi()
            out.append(item)
        return jsonify(out)

    @app.route('/komplike/api/hafta/<hafta>/uret', methods=['POST'])
    @gerekli(admin_only=True)
    def k_zorla(me, hafta):
        if not degerlendir_hafta(hafta, zorla=True):
            return jsonify(errors=['Hafta bulunamadı']), 404
        db.session.commit()
        return jsonify(ok=True)

    @app.route('/komplike/api/hafta/<hafta>', methods=['DELETE'])
    @gerekli(admin_only=True)
    def k_hafta_sil(me, hafta):
        n = KomplikeKayit.query.filter_by(tur='tahmin', anahtar=hafta).delete()
        db.session.commit()
        return jsonify(silinen=n)

    @app.route('/komplike/api/kayit/<int:kid>', methods=['DELETE'])
    @gerekli(admin_only=True)
    def k_kayit_sil(me, kid):
        n = KomplikeKayit.query.filter_by(id=kid).delete()
        db.session.commit()
        return jsonify(silinen=n)

    @app.route('/komplike/api/uyeler', methods=['GET', 'POST', 'DELETE'])
    @gerekli(admin_only=True)
    def k_uyeler(me):
        takimlar = {u.kullanici_adi: u.takim for u in KomplikeUye.query.all()}
        if request.method == 'GET':
            adm = admins()
            return jsonify([{'kullanici_adi': k, 'takim': takimlar.get(k), 'rol': 'admin' if k in adm else 'editor'} for k in uyeler_sirali()])
        d = body()
        kadi = str(d.get('kullanici_adi', '')).strip()
        if kadi not in uyeler_sirali():
            return jsonify(errors=['Bu kullanıcıda Analist&Bahisçi rolü yok (site yönetiminden rol ver).']), 404
        u = KomplikeUye.query.filter_by(kullanici_adi=kadi).first()
        if request.method == 'DELETE':
            if u:
                db.session.delete(u)
                db.session.commit()
            return jsonify(ok=True)
        takim = str(d.get('takim', '')).strip() or None
        if takim and not find_team(takim):
            return jsonify(errors=['Takım listede yok']), 422
        if not u:
            u = KomplikeUye(kullanici_adi=kadi)
            db.session.add(u)
        u.takim, u.rol, u.aktif = takim, 'editor', True
        db.session.commit()
        return jsonify(ok=True)

    @app.route('/komplike/yonetim')
    @gerekli(admin_only=True)
    def k_yonetim(me):
        from flask_wtf.csrf import generate_csrf
        return Response(versiyon(YONETIM.replace('__CSRF__', generate_csrf())), mimetype='text/html')

    # ---------- yönetici / co-admin: eklenen kuponları gör (sadece admin/editor düzenler)
    @app.route('/komplike/kuponlar')
    @gerekli()
    def k_kuponlar_sayfa(me):
        from flask_wtf.csrf import generate_csrf
        return Response(
            versiyon(
                KUPONLAR
                .replace('__CSRF__', generate_csrf())
                .replace('__ADMIN__', 'true' if me['rol'] == 'admin' else 'false')
                .replace('__READONLY__', 'true' if me['rol'] == 'viewer' else 'false')
            ),
            mimetype='text/html'
        )

    @app.route('/komplike/api/kuponlar')
    @gerekli()
    def k_kuponlar(me):
        out = []
        tum = KomplikeKayit.query.filter_by(tur='tahmin').order_by(KomplikeKayit.guncelleme.desc()).all()
        esitle_ve_kaydet(tum)
        for r in tum:
            if me['rol'] not in ('admin', 'viewer') and r.sahip != me['kadi']:
                continue
            try:
                v = json.loads(r.veri)
            except ValueError:
                continue
            sn = sonuclar_json(r)
            picks = v.get('picks') or []
            for p, k in zip(picks, mac_anahtarlari(picks)):
                p.pop('sonuc', None)
                if sn.get(k):
                    p['sonuc'] = sn[k]
            out.append({'id': r.id, 'hafta': r.anahtar, 'sahip': r.sahip, 'durum': r.durum, 'zaman': r.guncelleme.isoformat() + 'Z', 'veri': v})
        return jsonify(out)

    @app.route('/komplike/api/form')
    @gerekli()
    def k_form(me):
        """Üye başına hafta hafta form: her maç ✅/❌, kupon yoksa 'yok' (➖). Üye yalnız kendini, yönetici/co-admin herkesi görür."""
        esitle_ve_kaydet(KomplikeKayit.query.filter_by(tur='tahmin').all())  # eski kuponlar tabloya taşınır
        tablo = KomplikeSonuc.query.order_by(KomplikeSonuc.sira).all()
        hafta_no = lambda a: (lambda m: (int(m.group(2)), int(m.group(1))) if m else (0, 0))(re.match(r'hafta-(\d+)-(\d+)', a))
        haftalar = sorted({r.hafta for r in tablo}, key=hafta_no)
        kisiler = uyeler_sirali() if me['rol'] in ('admin', 'viewer') else [me['kadi']]
        out = []
        for k in kisiler:
            hl = []
            for h in haftalar:
                sn = [r.sonuc for r in tablo if r.hafta == h and r.sahip == k]
                durum = 'yok' if not sn else 'tutmadi' if 'tutmadi' in sn else 'tuttu' if all(x == 'tuttu' for x in sn) else 'bekliyor'
                hl.append({'hafta': h, 'etiket': f'{hafta_no(h)[1]}. hafta', 'durum': durum, 'maclar': sn})
            out.append({'kadi': k, 'haftalar': hl})
        return jsonify(out)

    @app.route('/komplike/api/kupon/<int:kid>', methods=['DELETE'])
    @gerekli(write=True)
    def k_kupon_sil(me, kid):
        row = KomplikeKayit.query.filter_by(id=kid, tur='tahmin').first()
        if not row or (me['rol'] != 'admin' and row.sahip != me['kadi']):
            return jsonify(errors=['Kupon bulunamadı']), 404
        if row.durum == 'uretiliyor' and row.aldi and datetime.utcnow() - row.aldi < STALE:
            return jsonify(errors=['Video şu an üretiliyor, bitince sil.']), 409
        db.session.delete(row)
        db.session.commit()
        return jsonify(ok=True)

    @app.route('/komplike/api/kupon/<int:kid>', methods=['PUT'])
    @gerekli(write=True)
    def k_kupon_duzenle(me, kid):
        row = KomplikeKayit.query.filter_by(id=kid, tur='tahmin').first()
        if row and me['rol'] != 'admin' and row.sahip != me['kadi']:
            row = None
        if not row:
            return jsonify(errors=['Kupon bulunamadı']), 404
        if row.durum == 'uretiliyor' and row.aldi and datetime.utcnow() - row.aldi < STALE:
            return jsonify(errors=['Video şu an üretiliyor, bitince düzenle.']), 409
        d = body()
        picks = d.get('picks')
        if not isinstance(picks, list) or not picks:
            return jsonify(errors=['En az bir tahmin olmalı']), 422
        eski = json.loads(row.veri)
        pid = ((eski.get('predictors') or [{}])[0]).get('id')
        temiz = []
        for p in picks:
            m = (p or {}).get('match') or {}
            home, away = str(m.get('home', '')).strip(), str(m.get('away', '')).strip()
            try:
                odds = float(p.get('odds'))
            except (TypeError, ValueError):
                odds = 0
            if not home or not away or not 1.01 <= odds <= 1000:
                return jsonify(errors=['Her tahminde ev sahibi, deplasman ve oran (1.01 - 1000) olmalı']), 422
            badges = [b for b in (p.get('badges') or []) if isinstance(b, dict)]
            for b in badges:
                if b.get('type') not in bet_keys:
                    return jsonify(errors=[f"Bilinmeyen tahmin türü: {b.get('type')}"]), 422
            if not badges:
                return jsonify(errors=['Her tahminde en az bir tahmin türü olmalı']), 422
            yeni = {'predictorId': pid, 'match': {'home': home, 'away': away}, 'odds': odds,
                    'badges': [{'type': b['type'], 'label': str(b.get('label', ''))[:60]} for b in badges], 'reason': str(p.get('reason', ''))[:140]}
            if m.get('kickoff'):
                yeni['match']['kickoff'] = str(m['kickoff'])[:40]
            temiz.append(yeni)  # ✅/❌ sonuçları ayrı tabloda; yalnız /sonuc ucuyla değişir
        eski['picks'] = temiz
        row.veri = json.dumps(eski, ensure_ascii=False)
        row.guncelleme = datetime.utcnow()
        db.session.flush()
        sonuc_esitle(row)
        db.session.commit()
        return jsonify(ok=True, mesaj='Kaydedildi. Video zaten üretildiyse "Yeniden üret" ile yenile.')

    @app.route('/komplike/api/kupon/<int:kid>/sonuc', methods=['POST'])
    @gerekli(admin_only=True)
    def k_kupon_sonuc(me, kid):
        """Maç bazlı sonuç: tuttu | tutmadi | null. Videoyu yeniden kuyruğa almaz."""
        row = KomplikeKayit.query.filter_by(id=kid, tur='tahmin').first()
        if not row:
            return jsonify(errors=['Kupon bulunamadı']), 404
        d = body()
        sn = d.get('sonuc')
        picks = json.loads(row.veri).get('picks') or []
        i = d.get('i')
        if not isinstance(i, int) or isinstance(i, bool) or not 0 <= i < len(picks) or sn not in ('tuttu', 'tutmadi', None):
            return jsonify(errors=['Geçersiz maç ya da sonuç']), 422
        sonuc_esitle(row)
        db.session.flush()
        r = KomplikeSonuc.query.filter_by(hafta=row.anahtar, sahip=row.sahip, mac_key=mac_anahtarlari(picks)[i]).first()
        r.sonuc = sn  # kupon kaydına ve video durumuna dokunulmaz
        db.session.commit()
        return jsonify(ok=True)

    # ---------- varlığım: kişinin videoları, izlenmeleri, analizleri, kupon formu
    @app.route('/komplike/varlik')
    @gerekli()
    def k_varlik_sayfa(me):
        from flask_wtf.csrf import generate_csrf
        return Response(versiyon(VARLIK.replace('__CSRF__', generate_csrf()).replace('__ME__', json.dumps(me, ensure_ascii=False))), mimetype='text/html')

    @app.route('/komplike/api/varlik')
    @gerekli()
    def k_varlik(me):
        yt_senkron()
        atama = atamalar()
        if me['rol'] == 'viewer':
            vs = KomplikeVideo.query.order_by(KomplikeVideo.yayin.desc()).limit(50).all()
            analiz = [{'anahtar': f"{r.anahtar} ({r.sahip})", 'durum': r.durum, 'zaman': r.guncelleme.isoformat() + 'Z'} for r in KomplikeKayit.query.filter_by(tur='mac').order_by(KomplikeKayit.guncelleme.desc()).limit(50).all()]
        else:
            benim = [vid for vid, kisiler in atama.items() if me['kadi'] in kisiler]
            vs = KomplikeVideo.query.filter(KomplikeVideo.video_id.in_(benim)).order_by(KomplikeVideo.yayin.desc()).all()
            analiz = [{'anahtar': r.anahtar, 'durum': r.durum, 'zaman': r.guncelleme.isoformat() + 'Z'} for r in KomplikeKayit.query.filter_by(tur='mac', sahip=me['kadi']).order_by(KomplikeKayit.guncelleme.desc()).limit(50).all()]
        begeni = begeniler()
        return jsonify(videolar=[video_json(v, atama, begeni) for v in vs], analizler=analiz, hata=yt_durum['hata'], son=yt_durum['son'].isoformat() + 'Z' if yt_durum['son'] else None)

    @app.route('/komplike/api/yt', methods=['GET'])
    @gerekli(admin_only=True)
    def k_yt(me):
        yt_senkron()
        vs = KomplikeVideo.query.order_by(KomplikeVideo.yayin.desc()).all()
        atama = atamalar()
        begeni = begeniler()
        return jsonify(videolar=[video_json(v, atama, begeni) for v in vs], uyeler=uyeler_sirali(), hata=yt_durum['hata'], son=yt_durum['son'].isoformat() + 'Z' if yt_durum['son'] else None)

    @app.route('/komplike/api/yt/yenile', methods=['POST'])
    @gerekli(admin_only=True)
    def k_yt_yenile(me):
        yt_senkron(zorla=True)
        return jsonify(ok=yt_durum['hata'] is None, hata=yt_durum['hata'])

    @app.route('/komplike/api/yt/ata', methods=['POST'])
    @gerekli(admin_only=True)
    def k_yt_ata(me):
        d = body()
        v = KomplikeVideo.query.filter_by(video_id=str(d.get('video_id', ''))).first()
        sahipler = d.get('sahipler')
        if not v:
            return jsonify(errors=['Video bulunamadı']), 404
        if not isinstance(sahipler, list) or not all(isinstance(x, str) for x in sahipler):
            return jsonify(errors=['Geçersiz istek, sayfayı yenile']), 422
        sahipler = sorted(set(sahipler))
        if set(sahipler) - set(uyeler_sirali()):
            return jsonify(errors=['Bu kullanıcı listede yok']), 422
        KomplikeVideoSahip.query.filter_by(video_id=v.video_id).delete()
        for x in sahipler:
            db.session.add(KomplikeVideoSahip(video_id=v.video_id, sahip=x))
        v.sahip = None
        db.session.commit()
        return jsonify(ok=True)

    @app.route('/komplike/api/yt/ekle', methods=['POST'])
    @gerekli(admin_only=True)
    def k_yt_ekle(me):
        """RSS'te görünmeyen eski bir videoyu bağlantısından ekle."""
        u = str(body().get('url', '')).strip()
        m = re.search(r'(?:v=|shorts/|youtu\.be/|^)([A-Za-z0-9_-]{11})(?:[?&/#]|$)', u)
        if not m:
            return jsonify(errors=['Geçerli bir YouTube bağlantısı yapıştır']), 422
        vid = m.group(1)
        if KomplikeVideo.query.filter_by(video_id=vid).first():
            return jsonify(errors=['Bu video zaten listede']), 409
        try:
            h = yt_get(f'https://www.youtube.com/watch?v={vid}')
        except Exception:
            return jsonify(errors=['YouTube\'a ulaşılamadı, biraz sonra dene']), 502
        kanal = re.search(r'"channelId":"(UC[A-Za-z0-9_-]+)"', h)
        if not yt_durum['kanal'] or not kanal or kanal.group(1) != yt_durum['kanal']:
            return jsonify(errors=['Bu video Komplike Futbol kanalına ait değil']), 422
        t = re.search(r'<title>(.*?)(?: - YouTube)?</title>', h, re.S)
        iz = re.search(r'"viewCount":"(\d+)"', h)
        import html as _h
        pdm = re.search(r'"publishDate":"(\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\d)', h)
        pd = datetime.strptime(pdm.group(1), '%Y-%m-%dT%H:%M:%S') if pdm else datetime.utcnow()
        begeni_yaz(vid, re.search(r'"likeCount":"(\d+)"', h))
        db.session.add(KomplikeVideo(video_id=vid, baslik=_h.unescape(t.group(1)).strip()[:300] if t else vid, izlenme=int(iz.group(1)) if iz else 0, yayin=pd))
        db.session.commit()
        return jsonify(ok=True)

    # ---------- worker API (Mac): Bearer token, CSRF dışı
    def worker_ok():
        tok = os.getenv('KOMPLIKE_WORKER_TOKEN', '')
        got = request.headers.get('Authorization', '').removeprefix('Bearer ').strip()
        if not (tok and len(tok) >= 24 and hmac.compare_digest(tok, got)):
            abort(401)
        return True

    @app.route('/komplike/worker/al', methods=['POST'])
    @csrf.exempt
    def w_al():
        if not worker_ok():
            abort(401)
        now = datetime.utcnow()
        bayat = KomplikeKayit.durum == 'uretiliyor'
        kosul = db.or_(KomplikeKayit.durum == 'bekliyor', db.and_(bayat, KomplikeKayit.aldi < now - STALE))
        r = KomplikeKayit.query.filter(kosul).order_by(KomplikeKayit.guncelleme).first()
        if not r:
            return jsonify({'is': None})
        if r.tur == 'mac':
            rows = [r]
        else:
            rows = KomplikeKayit.query.filter_by(tur='tahmin', anahtar=r.anahtar).all()
            sira = {k: i for i, k in enumerate(uyeler_sirali())}
            rows.sort(key=lambda x: (sira.get(x.sahip, 999), x.id))
        for x in rows:
            x.durum, x.aldi = 'uretiliyor', now
        db.session.commit()
        return jsonify({'is': {'tur': r.tur, 'anahtar': r.anahtar, 'kayitlar': [{'sahip': x.sahip, 'veri': json.loads(x.veri)} for x in rows]}})

    @app.route('/komplike/worker/sifirla', methods=['POST'])
    @csrf.exempt
    def w_sifirla():
        """Worker yeniden başlarken: yarım kalan 'uretiliyor' işleri sıraya geri al (tek worker var)."""
        if not worker_ok():
            abort(401)
        n = KomplikeKayit.query.filter_by(durum='uretiliyor').update({'durum': 'bekliyor', 'aldi': None})
        if (request.get_json(silent=True) or {}).get('hata'):  # yalnız maç analizleri; tahminler haftalık gruplanır
            n += KomplikeKayit.query.filter_by(durum='hata', tur='mac').update({'durum': 'bekliyor', 'aldi': None, 'mesaj': None})
        db.session.commit()
        return jsonify(geri_alinan=n)

    @app.route('/komplike/worker/bitir', methods=['POST'])
    @csrf.exempt
    def w_bitir():
        if not worker_ok():
            abort(401)
        d = body()
        if d.get('durum') not in ('hazir', 'hata') or d.get('tur') not in ('mac', 'tahmin'):
            abort(400)
        for r in KomplikeKayit.query.filter_by(tur=d['tur'], anahtar=str(d.get('anahtar', ''))).all():
            r.durum, r.mesaj, r.cikti, r.guncelleme = d['durum'], str(d.get('mesaj') or '')[:2000] or None, str(d.get('cikti') or '')[:200] or None, datetime.utcnow()
        db.session.commit()
        return jsonify(ok=True)

    return KomplikeUye, KomplikeKayit


SNIPPET = r"""<script>
(() => {
  const tok = document.querySelector('meta[name=csrf-token]').content;
  const f0 = window.fetch;
  window.fetch = (u, o = {}) => { if ((o.method ?? 'GET') !== 'GET') o.headers = {...(o.headers || {}), 'X-CSRFToken': tok, 'Content-Type': 'application/json'}; return f0(u, o); };
  fetch('/komplike/api/me').then(r => r.json()).then(m => {
    for (const id of ['makeBtn', 'tts', 'vid', 'video', 'out']) { const e = document.getElementById(id); if (e && e.tagName !== 'INPUT') e.remove(); }
    const b = document.createElement('div');
    b.className = 'kf-user';
    const esc = t => String(t).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
    b.innerHTML = '<span class="av">' + esc((m.name || '?').charAt(0).toUpperCase()) + '</span><span class="nm">' + esc(m.name) + (m.takim ? ' <span class="tk">· ' + esc(m.takim) + '</span>' : '') + '</span><a href="/komplike">Panel <i>→</i></a>';
    document.body.appendChild(b);
  });
})();
</script>
"""

PANEL = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Komplike Futbol Paneli</title>
<link rel="stylesheet" href="/komplike/style.css"></head><body><main>
<nav><a href="/">← HangiEasy</a><a class="on" href="/komplike">Panel</a><a id="navAn" href="/komplike/analiz">Maç analizi</a><a id="navTh" href="/komplike/tahmin">Tahminler</a><a href="/komplike/varlik">Varlık &amp; Form</a><a id="kup" href="/komplike/kuponlar">Kuponlarım</a><a id="yon" href="/komplike/yonetim" style="display:none">Yönetim</a></nav>
<div class="hero"><span class="who" id="kim"></span><h1>Komplike Futbol Paneli</h1><p class="sub" id="heroSub" style="margin:0">Analizini ya da haftalık tahminini gir; bilgisayar açıkken video otomatik hazırlanır.</p></div>
<div class="tiles" id="writeTiles">
  <a class="tile t1" href="/komplike/analiz"><span class="big">📊</span><b>Maç analizi gir</b><span class="d">İlk 11, şutlar, istatistikler, maçın adamı. Her maç ayrı video olur.</span></a>
  <a class="tile t2" href="/komplike/tahmin"><span class="big">🎯</span><b>İddia tahmini gir</b><span class="d">Kuponunu hazırla. Herkes gönderince tek videoda sırayla gösterilir.</span></a>
</div>
<a class="tile" href="/komplike/varlik" style="margin-bottom:14px"><b id="vb">💼 Varlığım</b><span class="d" id="vd">Videolarının izlenmesi, kupon formun ve analizlerin.</span></a>
<a id="kup2" class="tile" href="/komplike/kuponlar" style="margin-bottom:14px"><b id="kb">📝 Kuponlarım</b><span class="d" id="kd">Gönderdiğin kuponu düzenle ya da tamamen sil.</span></a>
<section><h2><span class="ic">⏱️</span>Durum</h2><div id="d"><div class="empty">Yükleniyor…</div></div></section>
</main>
<script>
const me = __ME__; const CSRF = '__CSRF__';
const rolEtiket = me.rol === 'admin' ? 'Yönetici' : (me.rol === 'viewer' ? 'Co-Admin · Sadece Görüntüleme' : 'Analist&Bahisçi');
document.getElementById('kim').textContent = '👋 ' + me.kadi + (me.takim ? ' · ' + me.takim : '') + ' · ' + rolEtiket;
if (me.rol === 'admin') { document.getElementById('yon').style.display = ''; document.getElementById('kup').textContent = 'Eklenen kuponlar'; document.getElementById('kb').textContent = '🔒 Eklenen kuponları gör'; document.getElementById('kd').textContent = 'Sadece yönetici: sistemdeki tüm tahmin kuponlarını gör ve düzenle.'; }
if (me.rol === 'viewer') { document.getElementById('navAn').style.display = 'none'; document.getElementById('navTh').style.display = 'none'; document.getElementById('writeTiles').style.display = 'none'; document.getElementById('heroSub').textContent = 'Co-Admin salt okunur görünüm: Komplike Futbol içeriklerini, kuponları, formları ve video durumlarını izleyebilirsin.'; document.getElementById('vb').textContent = '👁️ Tüm Videolar, Form & Analizler'; document.getElementById('vd').textContent = 'Kanal videoları, ekip kupon formları ve tüm analiz kayıtları (salt okunur).'; document.getElementById('kup').textContent = 'Eklenen kuponlar'; document.getElementById('kb').textContent = '👁️ Eklenen kuponları izle'; document.getElementById('kd').textContent = 'Sistemdeki tüm tahmin kuponlarını sadece görüntüleyebilirsin.'; }
const TR = {gonderildi: 'Diğer kuponlar bekleniyor', bekliyor: 'Sırada · bilgisayar açılınca üretilir', uretiliyor: 'Üretiliyor', hazir: 'Hazır ✔', hata: 'Hata'};
const STEP = {gonderildi: 0, bekliyor: 1, uretiliyor: 2, hazir: 3, hata: 3};
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
async function yenile() {
  let r = await (await fetch('/komplike/api/durum')).json();
  const seen = new Set();  // haftalık tahmin: kişi başı satır yerine hafta başına tek kart
  r = r.filter(x => { if (x.tur !== 'tahmin') return true; if (seen.has(x.anahtar)) return false; seen.add(x.anahtar); return true; });
  document.getElementById('d').innerHTML = r.length ? r.map(x => {
    const n = STEP[x.durum] ?? 0;
    const steps = [0, 1, 2].map(i => `<i class="${i < n ? 'on' : (i === n && x.durum === 'uretiliyor' ? 'run' : '')}"></i>`).join('');
    const pr = x.tur === 'tahmin' ? `<div class="prog"><i style="width:${Math.min(100, Math.round(100 * x.sayi / Math.max(1, x.gerekli)))}%"></i></div><div class="hint" style="margin-top:4px">${x.sayi}/${x.gerekli} kupon geldi · gönderenler: ${esc((x.gonderenler || []).join(', '))}</div>` : '';
    return `<div class="job"><div class="h"><b>${x.tur === 'mac' ? '📊 Analiz' : '🎯 Tahmin'} · ${esc(x.anahtar)} <span class="hint">(${esc(x.sahip)})</span></b><span class="pill ${x.durum}">${TR[x.durum] ?? x.durum}</span></div>
      ${x.tur === 'tahmin' ? pr : `<div class="steps">${steps}</div>`}
      ${x.mesaj ? `<pre style="display:block;margin-top:10px;color:var(--red)">${esc(x.mesaj)}</pre>` : ''}
      ${me.rol === 'admin' ? `<button class="x" style="margin-top:10px;margin-left:8px" onclick="sil('${x.tur}','${esc(x.anahtar)}',${x.id})">Sil</button>` : ''}
      ${me.rol === 'admin' && x.tur === 'tahmin' && x.durum === 'gonderildi' ? `<button class="sec" style="margin-top:10px" onclick="zorla('${esc(x.anahtar)}')">Eksik olsa da üret</button>` : ''}</div>`;
  }).join('') : '<div class="empty">Henüz kayıt yok. Yukarıdan bir analiz ya da tahmin gir. 🚀</div>';
}
async function sil(tur, anahtar, id) { if (!confirm(anahtar + ' silinsin mi?')) return;
  await fetch(tur === 'tahmin' ? '/komplike/api/hafta/' + anahtar : '/komplike/api/kayit/' + id, {method: 'DELETE', headers: {'X-CSRFToken': CSRF}}); yenile(); }
async function zorla(h) { await fetch('/komplike/api/hafta/' + h + '/uret', {method: 'POST', headers: {'X-CSRFToken': CSRF}}); yenile(); }
yenile(); setInterval(yenile, 10000);
</script><script src="/komplike/ui.js"></script></body></html>"""

VARLIK = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Varlığım</title>
<link rel="stylesheet" href="/komplike/style.css">
<style>.valt{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-top:10px}
.vsay{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.ytbtn,.ytbtn:visited{display:inline-flex;align-items:center;gap:8px;padding:10px 18px;border-radius:999px;background:linear-gradient(135deg,#ff2d3f,#c4001a);color:#fff;font-weight:700;font-size:14px;text-decoration:none;box-shadow:0 6px 18px rgba(255,0,40,.28);transition:transform .15s,box-shadow .15s}
.ytbtn:hover{transform:translateY(-1px);box-shadow:0 10px 24px rgba(255,0,40,.42)}</style></head><body><main>
<nav><a href="/komplike">← Panel</a><a class="on" href="/komplike/varlik">Varlığım</a><a href="/komplike/kuponlar">Kuponlarım</a></nav>
<div class="hero"><span class="who" id="kim"></span><h1>Varlığım</h1><p class="sub" style="margin:0">Yaptığın videolar, izlenmeleri, kupon formun ve analizlerin.</p></div>
<section><h2><span class="ic">▶️</span>Videolarım</h2><div id="vid"><div class="empty">Yükleniyor…</div></div></section>
<section><h2><span class="ic">📈</span>Form durumu</h2><div id="form"><div class="empty">Yükleniyor…</div></div></section>
<section><h2><span class="ic">📊</span>Analizlerim</h2><div id="an"><div class="empty">Yükleniyor…</div></div></section>
</main>
<script>
const me = __ME__; const CSRF = '__CSRF__';
document.getElementById('kim').textContent = '👋 ' + me.kadi + (me.rol === 'admin' ? ' · Yönetici' : (me.rol === 'viewer' ? ' · Co-Admin (Sadece Görüntüleme)' : ''));
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const sayi = n => Number(n || 0).toLocaleString('tr-TR');
const tarih = z => z ? new Date(z).toLocaleDateString('tr-TR', {day: 'numeric', month: 'long', year: 'numeric'}) : '';
const TR = {gonderildi: 'Diğer kuponlar bekleniyor', bekliyor: 'Sırada', uretiliyor: 'Üretiliyor', hazir: 'Hazır ✔', hata: 'Hata'};
async function varlik() {
  const r = await fetch('/komplike/api/varlik'); if (!r.ok) return;
  const d = await r.json(), top = d.videolar.reduce((a, v) => a + v.izlenme, 0);
  const begTop = d.videolar.reduce((a, v) => a + (v.begeni || 0), 0), begVar = d.videolar.some(v => v.begeni != null);
  document.getElementById('vid').innerHTML = (d.videolar.length ? `<div class="job"><div class="h"><b>Toplam izlenme</b><span style="font-size:28px;font-weight:800">${sayi(top)} 👁</span></div><div class="hint">${d.videolar.length} video${begVar ? ' · ' + sayi(begTop) + ' beğeni 👍' : ''}</div></div>` +
    d.videolar.map(v => `<div class="job"><div class="h"><b>${esc(v.baslik)}</b></div>
      <div class="hint">${tarih(v.yayin)}</div>
      <div class="valt"><span class="vsay"><span class="pill hazir">${sayi(v.izlenme)} 👁 izlenme</span>${v.begeni != null ? `<span class="pill hazir">${sayi(v.begeni)} 👍 beğeni</span>` : ''}</span>
      <a class="ytbtn" href="https://www.youtube.com/shorts/${esc(v.id)}" target="_blank" rel="noopener"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M8 5v14l11-7z"/></svg>YouTube'da aç</a></div></div>`).join('')
    : '<div class="empty">Sana atanmış video yok. Yönetici video yaptığında buraya atar.</div>') + (d.hata ? `<div class="hint">YouTube verisi şu an güncellenemedi (eski veri gösteriliyor).</div>` : '');
  document.getElementById('an').innerHTML = d.analizler.length ? d.analizler.map(a => `<div class="job"><div class="h"><b>📊 ${esc(a.anahtar)}</b><span class="pill ${esc(a.durum)}">${TR[a.durum] ?? esc(a.durum)}</span></div></div>`).join('') : '<div class="empty">Henüz analiz girmedin.</div>';
}
// Form durumu: maç maç ✅/❌ (hafta sırasıyla, eskiden yeniye), kupon bazında özet.
async function formYukle() {
  const r = await fetch('/komplike/api/form'); if (!r.ok) return;
  const L = await r.json();
  const E = {tuttu: '✅', tutmadi: '❌', yok: '➖', bekliyor: '⏳'};
  document.getElementById('form').innerHTML = L.map(u => {
    const seq = u.haftalar.flatMap(h => h.durum === 'yok' ? ['➖'] : h.maclar.filter(x => x).map(x => x === 'tuttu' ? '✅' : '❌'));
    const ms = u.haftalar.flatMap(h => h.maclar).filter(x => x);
    const kt = u.haftalar.filter(h => h.durum === 'tuttu').length, kn = u.haftalar.filter(h => h.durum === 'tutmadi').length, ky = u.haftalar.filter(h => h.durum === 'yok').length;
    return `<div class="job"><div class="h"><b>${esc(u.kadi)}</b><span class="hint">Maç: ${ms.filter(x => x === 'tuttu').length}/${ms.length} tuttu · Kupon: ${kt} ✅ ${kn} ❌ ${ky} ➖</span></div>
      <div style="font-size:26px;letter-spacing:2px;margin-top:6px">${seq.slice(-12).join(' ') || '<span class="hint">Henüz sonuçlanan maç yok</span>'}</div>
      <div class="hint" style="margin-top:6px">${u.haftalar.map(h => esc(h.etiket) + ' ' + E[h.durum]).join(' · ')}</div></div>`;
  }).join('') || '<div class="empty">Henüz kupon yok.</div>';
}
formYukle(); setInterval(formYukle, 30000);

varlik();
</script><script src="/komplike/ui.js"></script></body></html>"""

YONETIM = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Üyeler</title>
<link rel="stylesheet" href="/komplike/style.css"></head><body><main>
<nav><a href="/komplike">← Panel</a><a href="/komplike/varlik">Varlığım</a><a class="on" href="/komplike/yonetim">Yönetim</a></nav>
<h1>Komplike üyeleri</h1><p class="sub">Üyeler site yönetiminden "analist&amp;bahisçi" rolüyle gelir. Sıra, videodaki tahmin sırasıdır.</p>
<section><h2><span class="ic">🧑‍💼</span>Üyeler</h2><div id="l"></div></section>
<section><h2><span class="ic">🏷️</span>Takım ata (isteğe bağlı)</h2><p class="hint">Şu an takım kısıtı yok: her Analist&amp;Bahisçi her maçı girebilir. Bu liste sadece bilgi içindir.</p>
<div class="g g3"><div><label>Site kullanıcı adı</label><input id="k" placeholder="mert"></div><div><label>Takım</label><input id="t" placeholder="Galatasaray"></div><div style="align-self:end"><button class="pri" onclick="ekle()">Kaydet</button></div></div>
<pre id="e" style="display:block;color:var(--red);background:none;border:0;padding:6px 0"></pre></section>
<section><h2><span class="ic">▶️</span>YouTube videoları</h2><p class="hint">Kanaldaki videolar. Her videoyu yapanlara ata (birden fazla kişi seçebilirsin); seçilen herkes izlenmeyi kendi "Varlığım" sayfasında görür.</p>
<div style="display:flex;gap:8px;flex-wrap:wrap;margin:8px 0"><button class="sec" onclick="ytYenile()">⟳ YouTube'dan yenile</button><input id="yu" placeholder="Eski video bağlantısı ekle" style="flex:1;min-width:200px"><button class="sec" onclick="ytEkle()">+ Ekle</button></div>
<div id="yh" class="hint" style="color:var(--red)"></div><div id="yl"><div class="empty">Yükleniyor…</div></div></section></main>
<script>
const CSRF = '__CSRF__';
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
async function liste() { const u = await (await fetch('/komplike/api/uyeler')).json();
  document.getElementById('l').innerHTML = u.map((x, i) => `<div class="job"><div class="h"><b>${i + 1}. ${esc(x.kullanici_adi)}</b><span>${esc(x.takim ?? 'her takım')} <span class="pill ${x.rol === 'admin' ? 'bekliyor' : 'hazir'}">${x.rol === 'admin' ? 'Yönetici' : 'Analist&amp;Bahisçi'}</span> <button class="x" onclick="sil('${esc(x.kullanici_adi)}')">takımı sil</button></span></div></div>`).join('') || '<div class="empty">Analist&amp;Bahisçi rolünde üye yok</div>'; }
const H = {'Content-Type': 'application/json', 'X-CSRFToken': CSRF};
async function ekle() { const r = await fetch('/komplike/api/uyeler', {method: 'POST', headers: H, body: JSON.stringify({kullanici_adi: k.value, takim: t.value, rol: 'editor'})});
  const j = await r.json(); document.getElementById('e').textContent = r.ok ? '' : (j.errors ?? []).join('\\n'); liste(); }
async function sil(n) { await fetch('/komplike/api/uyeler', {method: 'DELETE', headers: H, body: JSON.stringify({kullanici_adi: n})}); liste(); }
liste();
const sayi = n => Number(n || 0).toLocaleString('tr-TR');
async function yt() { const r = await fetch('/komplike/api/yt'); if (!r.ok) return; const d = await r.json();
  document.getElementById('yh').textContent = d.hata ? 'YouTube verisi güncellenemedi: ' + d.hata : '';
  document.getElementById('yl').innerHTML = d.videolar.map(v => `<div class="job"><div class="h"><b>${esc(v.baslik)}</b><span class="pill hazir">${sayi(v.izlenme)} 👁</span></div>
    <div class="hint"><a href="https://www.youtube.com/shorts/${esc(v.id)}" target="_blank" rel="noopener">aç</a> · ${v.yayin ? new Date(v.yayin).toLocaleDateString('tr-TR') : ''}</div>
    <div data-v="${esc(v.id)}" style="display:flex;gap:6px;flex-wrap:wrap;margin-top:8px">${d.uyeler.map(u => `<button type="button" class="${v.sahipler.includes(u) ? 'pri' : 'sec'}" aria-pressed="${v.sahipler.includes(u)}" data-u="${esc(u)}" onclick="ata(this)">${v.sahipler.includes(u) ? '✓ ' : ''}${esc(u)}</button>`).join('')}</div></div>`).join('') || '<div class="empty">Video bulunamadı. Yenile ye bas.</div>'; }
function isaretle(b, secili) { b.className = secili ? 'pri' : 'sec'; b.setAttribute('aria-pressed', secili); b.textContent = (secili ? '✓ ' : '') + b.dataset.u; }
async function ata(btn) { const kutu = btn.parentElement; isaretle(btn, btn.getAttribute('aria-pressed') !== 'true');
  const sahipler = [...kutu.querySelectorAll('button[aria-pressed="true"]')].map(b => b.dataset.u);
  const r = await fetch('/komplike/api/yt/ata', {method: 'POST', headers: H, body: JSON.stringify({video_id: kutu.dataset.v, sahipler})});
  if (!r.ok) { alert(((await r.json().catch(() => ({}))).errors || ['Kaydedilemedi']).join(' / ')); yt(); } }
async function ytYenile() { document.getElementById('yh').textContent = 'Yenileniyor…'; await fetch('/komplike/api/yt/yenile', {method: 'POST', headers: H}); yt(); }
async function ytEkle() { const r = await fetch('/komplike/api/yt/ekle', {method: 'POST', headers: H, body: JSON.stringify({url: yu.value})}); const j = await r.json(); if (!r.ok) return alert((j.errors || ['Hata']).join(' / ')); yu.value = ''; yt(); }
yt();
</script><script src="/komplike/ui.js"></script></body></html>"""


KUPONLAR = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kuponlar</title>
<link rel="stylesheet" href="/komplike/style.css"></head><body><main>
<nav><a href="/komplike">← Panel</a><a class="on" href="/komplike/kuponlar">Kuponlar</a></nav>
<h1>Kuponlar</h1><p class="sub">Kuponu düzenle, maç ekle ya da kuponu tamamen sil. Video önceden üretildiyse yönetici "Yeniden üret" ile yeniler.</p>
<div id="l"><div class="empty">Yükleniyor…</div></div></main>
<datalist id="bl"></datalist>
<script>
const CSRF = '__CSRF__'; const ADMIN = __ADMIN__; const READONLY = __READONLY__;
if (READONLY) { const sub = document.querySelector('p.sub'); if (sub) sub.textContent = 'Co-Admin salt okunur görünüm: Tüm tahmin kuponlarını inceleyebilirsin (düzenleme ve silme sadece Analist&Bahisçi ve Yöneticiye açıktır).'; }
const H = {'Content-Type': 'application/json', 'X-CSRFToken': CSRF};
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const TR = {gonderildi: 'Diğer kuponlar bekleniyor', bekliyor: 'Sırada', uretiliyor: 'Üretiliyor', hazir: 'Hazır ✔', hata: 'Hata'};
let DATA = [], BETS = [], EDIT = null, DRAFT = null;
const kupon = id => DATA.find(x => x.id === id);

function toplam(picks) { return picks.reduce((a, p) => a * (Number(p.odds) || 1), 1); }
// Kupon sonucu: tek maç bile tutmadıysa kupon tutmadı; hepsi tuttuysa tuttu; yoksa sürüyor.
function kuponSonuc(picks) {
  if (picks.some(p => p.sonuc === 'tutmadi')) return 'tutmadi';
  return picks.length && picks.every(p => p.sonuc === 'tuttu') ? 'tuttu' : 'bekliyor';
}
const KS = {tuttu: '✅ Kupon tuttu', tutmadi: '❌ Kupon tutmadı', bekliyor: '⏳ Sonuç bekleniyor'};
const KC = {tuttu: '#16a34a', tutmadi: '#dc2626', bekliyor: '#a16207'};
async function sonuc(id, i, sn) {
  const k = kupon(id), p = k.veri.picks[i], yeni = p.sonuc === sn ? null : sn;
  const r = await fetch('/komplike/api/kupon/' + id + '/sonuc', {method: 'POST', headers: H, body: JSON.stringify({i, sonuc: yeni})});
  if (!r.ok) { const j = await r.json(); return alert((j.errors || ['Hata']).join(' / ')); }
  if (yeni) p.sonuc = yeni; else delete p.sonuc; ciz();
}

function gorunum(k) {
  const v = k.veri, pr = (v.predictors && v.predictors[0] && v.predictors[0].name) || k.sahip;
  const rows = (v.picks || []).map((p, i) => `<div style="padding:8px 0;border-top:1px solid var(--line,#2a2f3a)"><b>${esc(p.match.home)} - ${esc(p.match.away)}</b> <span class="pill hazir">${Number(p.odds).toFixed(2)}</span> ${p.sonuc === 'tuttu' ? '✅' : p.sonuc === 'tutmadi' ? '❌' : ''}
    <div class="hint">${(p.badges || []).map(b => esc(b.label)).join(' · ')}${p.reason ? ' · ' + esc(p.reason) : ''}</div>
    ${ADMIN ? `<div style="margin-top:6px;display:flex;gap:8px"><button class="sec" style="${p.sonuc === 'tuttu' ? 'outline:3px solid #16a34a' : ''}" onclick="sonuc(${k.id},${i},'tuttu')">✅ Tuttu</button><button class="sec" style="${p.sonuc === 'tutmadi' ? 'outline:3px solid #dc2626' : ''}" onclick="sonuc(${k.id},${i},'tutmadi')">❌ Tutmadı</button></div>` : ''}</div>`).join('');
  const ks = kuponSonuc(v.picks || []);
  return `<div class="job"><div class="h"><b>🎯 ${esc(k.hafta)} · ${esc(pr)} <span class="hint">(${esc(k.sahip)})</span></b><span class="pill ${k.durum}">${TR[k.durum] ?? k.durum}</span></div>
    ${rows}<div class="hint" style="margin-top:8px">Toplam oran: <b>${toplam(v.picks || []).toFixed(2)}</b> · <b style="color:${KC[ks]}">${KS[ks]}</b></div>
    ${READONLY ? '' : `<div style="margin-top:10px"><button class="sec" onclick="duzenle(${k.id})">Düzenle</button> ${ADMIN ? `<button class="sec" onclick="uret('${esc(k.hafta)}')">Yeniden üret</button> ` : ''}<button class="x" onclick="kuponSil(${k.id})">Kuponu sil</button></div>`}</div>`;
}

function duzenleGorunum(k) {
  const d = DRAFT;
  const rows = d.map((p, i) => `<div style="padding:10px 0;border-top:1px solid var(--line,#2a2f3a)">
    <div class="g g3"><div><label>Ev sahibi</label><input value="${esc(p.match.home)}" oninput="DRAFT[${i}].match.home=this.value"></div>
    <div><label>Deplasman</label><input value="${esc(p.match.away)}" oninput="DRAFT[${i}].match.away=this.value"></div>
    <div><label>Oran</label><input inputmode="decimal" value="${esc(p.odds)}" oninput="DRAFT[${i}].odds=this.value.replace(',', '.')"></div></div>
    <div style="margin-top:8px;display:flex;flex-wrap:wrap;gap:6px">${(p.badges || []).map((b, j) => `<span class="pill hazir">${esc(b.label)} <a href="#" onclick="rozetSil(${i},${j});return false">✕</a></span>`).join('')}</div>
    <div class="g g2" style="margin-top:8px"><div><input list="bl" id="ara${i}" placeholder="Tahmin türü ekle: 2.5 üst, İY/MS…"></div>
    <div style="display:flex;gap:8px"><button class="sec" onclick="rozetEkle(${i})">+ Ekle</button><input id="oz${i}" placeholder="Özel: örn. Skor 2-1" style="flex:1"><button class="sec" onclick="ozelEkle(${i})">+ Özel</button></div></div>
    <div style="margin-top:8px"><label>Gerekçe</label><textarea rows="2" maxlength="140" oninput="DRAFT[${i}].reason=this.value">${esc(p.reason)}</textarea></div>
    <button class="x" style="margin-top:8px" onclick="tahminSil(${i})">Bu maçı kupondan sil</button></div>`).join('');
  return `<div class="job"><div class="h"><b>✏️ ${esc(k.hafta)} · ${esc(k.sahip)}</b></div>${rows}
    <div id="hata" class="hint" style="color:var(--red)"></div>
    <div style="margin-top:10px"><button class="sec" onclick="macEkle()">+ Maç ekle</button> <button class="pri" onclick="kaydet(${k.id})">Kaydet</button> <button class="sec" onclick="iptal()">Vazgeç</button></div></div>`;
}

function ciz() {
  document.getElementById('l').innerHTML = DATA.length ? DATA.map(k => EDIT === k.id ? duzenleGorunum(k) : gorunum(k)).join('') : '<div class="empty">Henüz kupon yok.</div>';
}
function duzenle(id) { EDIT = id; DRAFT = JSON.parse(JSON.stringify(kupon(id).veri.picks || [])); ciz(); }
function iptal() { EDIT = null; DRAFT = null; ciz(); }
function macEkle() { DRAFT.push({match: {home: '', away: ''}, odds: '', badges: [], reason: ''}); ciz(); }
async function kuponSil(id) { const k = kupon(id); if (!confirm(k.hafta + ' kuponu tamamen silinsin mi? Geri alınamaz.')) return;
  const r = await fetch('/komplike/api/kupon/' + id, {method: 'DELETE', headers: H}); if (!r.ok) { const j = await r.json(); return alert((j.errors || ['Hata']).join(' / ')); } yukle(); }
function rozetSil(i, j) { DRAFT[i].badges.splice(j, 1); ciz(); }
function tahminSil(i) { if (!confirm('Bu maç kupondan silinsin mi?')) return; DRAFT.splice(i, 1); ciz(); }
function rozetEkle(i) {
  const v = document.getElementById('ara' + i).value.trim();
  const b = BETS.find(x => x.group + ' · ' + x.label === v) || BETS.find(x => x.label.toLowerCase() === v.toLowerCase());
  if (!b || b.key === 'CUSTOM') return alert('Listeden bir tahmin türü seç');
  DRAFT[i].badges.push({type: b.key, label: b.label}); ciz();
}
function ozelEkle(i) { const v = document.getElementById('oz' + i).value.trim(); if (!v) return; DRAFT[i].badges.push({type: 'CUSTOM', label: v}); ciz(); }
async function kaydet(id) {
  const r = await fetch('/komplike/api/kupon/' + id, {method: 'PUT', headers: H, body: JSON.stringify({picks: DRAFT})});
  const j = await r.json();
  if (!r.ok) { document.getElementById('hata').textContent = (j.errors || ['Hata']).join(' / '); return; }
  EDIT = null; DRAFT = null; await yukle();
}
async function uret(h) { if (!confirm(h + ' videosu yeniden üretilsin mi?')) return; await fetch('/komplike/api/hafta/' + h + '/uret', {method: 'POST', headers: H}); yukle(); }
async function yukle() { DATA = await (await fetch('/komplike/api/kuponlar')).json(); ciz(); }
(async () => {
  const b = await (await fetch('/komplike/api/bets')).json(); BETS = b.bets;
  document.getElementById('bl').innerHTML = BETS.filter(x => x.key !== 'CUSTOM').map(x => `<option value="${esc(x.group)} · ${esc(x.label)}">`).join('');
  yukle();
})();
</script><script src="/komplike/ui.js"></script></body></html>"""
