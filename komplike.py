"""Komplike Futbol paneli: üyeler formları doldurur, Mac'teki worker videoyu üretir.

Mac'e dışarıdan bağlanılmaz; worker bu siteyi yoklar (Bearer token).
Tablolar yenidir (komplike_*), mevcut tablolara dokunulmaz.
"""
import hmac
import json
import os
import re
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

    def admins():
        return {x.strip() for x in os.getenv('KOMPLIKE_ADMINS', 'onur').split(',') if x.strip()}

    ROL = 'analist&bahisçi'

    def roller(rol_metni):
        return [r.strip().lower() for r in (rol_metni or '').split(',') if r.strip()]

    def uye_mi(rol_metni):
        return ROL in roller(rol_metni)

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
        return None

    def uyeler_sirali():
        """Kupon girecek herkes: yönetici önce, sonra siteye kayıt sırasıyla Analist&Bahisçi'ler."""
        rows = db.session.execute(db.text('select id, kullanici_adi, rol from kullanici order by id')).all()
        adm = admins()
        liste = [r[1] for r in rows if r[1] in adm or uye_mi(r[2])]
        return sorted(liste, key=lambda k: (k not in adm,))  # sort kararlı: kayıt sırası korunur

    @app.context_processor
    def komplike_sekme():
        return {'komplike_uye': current() is not None}

    def gerekli(admin_only=False):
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
                return f(me, *a, **kw)
            return w
        return deco

    # ---------- sayfalar
    def sayfa(dosya, me):
        h = (BASE / 'web' / dosya).read_text(encoding='utf-8')
        h = h.replace("'/api/", "'/komplike/api/").replace('href="/style.css"', 'href="/komplike/style.css"')
        h = h.replace('href="/tahmin"', 'href="/komplike/tahmin"').replace('href="/"', 'href="/komplike/analiz"')
        h = re.sub(r"<script>fetch\('/komplike/api/me'\).*?</script>\s*", '', h, flags=re.S)
        from flask_wtf.csrf import generate_csrf
        h = h.replace('src="/ui.js"', 'src="/komplike/ui.js"')
        v = surum()
        h = h.replace('href="/komplike/style.css"', f'href="/komplike/style.css?v={v}"').replace('src="/komplike/ui.js"', f'src="/komplike/ui.js?v={v}"')
        if dosya == 'predictions.html':  # editör: tek tahminci (kendisi), hafta kimliği otomatik
            ad = me['kadi'].replace('"', '').replace("'", '').replace('<', '').capitalize()
            h = h.replace("else { addPredictor(); addPredictor(); addPick(); }", "else { addPredictor({name: '%s'}); addPick(); }" % ad)
            h = h.replace('<span class="hint">(1-3)</span>', '<span class="hint">(sen)</span>')
            h = h.replace('</head>', '<style>button[onclick="addPredictor()"],div:has(> #vid){display:none!important}</style></head>', 1)
        h = h.replace('<head>', f'<head><meta name="csrf-token" content="{generate_csrf()}">', 1)
        h = h.replace('</body>', SNIPPET + '</body>', 1)
        return Response(h, mimetype='text/html')

    @app.route('/komplike')
    @gerekli()
    def komplike_panel(me):
        from flask_wtf.csrf import generate_csrf
        return Response(versiyon(PANEL.replace('__ME__', json.dumps(me)).replace('__CSRF__', generate_csrf())), mimetype='text/html')

    @app.route('/komplike/analiz')
    @gerekli()
    def komplike_analiz(me):
        return sayfa('form.html', me)

    @app.route('/komplike/tahmin')
    @gerekli()
    def komplike_tahmin(me):
        return sayfa('predictions.html', me)

    @app.route('/komplike/ui.js')
    def komplike_js():
        return Response((BASE / 'web' / 'ui.js').read_text(encoding='utf-8'), mimetype='text/javascript', headers={'Cache-Control': 'public, max-age=300'})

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
    @gerekli()
    def k_save(me):
        d = body()
        mac = d.get('mac') or {}
        ev, dep = find_team(str(mac.get('ev', ''))), find_team(str(mac.get('deplasman', '')))
        tarih = str(mac.get('tarih', ''))[:10]
        if not ev or not dep or not re.match(r'^\d{4}-\d{2}-\d{2}$', tarih):
            return jsonify(errors=['Ev sahibi, deplasman (listeden) ve tarih zorunlu']), 422
        eksik = []
        for alan, ad in (('macin_adami', 'Maçın adamı'), ('hayal_kirikligi', 'Hayal kırıklığı')):
            for t, tad in (('ev', 'ev sahibi'), ('dep', 'deplasman')):
                v = (d.get(alan) or {}).get(t) or {}
                if not isinstance(v.get('oyuncu'), int):
                    eksik.append(f'{ad} ({tad}): oyuncu seç')
                if not isinstance(v.get('puan'), (int, float)) or isinstance(v.get('puan'), bool):
                    eksik.append(f'{ad} ({tad}): puan yaz')
                if not isinstance(v.get('istatistik'), list) or len(v['istatistik']) < 2:
                    eksik.append(f'{ad} ({tad}): en az 2 istatistik satırı doldur (etiket ve değer)')
        if eksik:
            return jsonify(errors=eksik), 422
        anahtar = f"{ev['short'].lower()}-{dep['short'].lower()}-{tarih}"
        row, err = kaydet('mac', anahtar, me, d)
        if err:
            return jsonify(errors=[err]), 409
        db.session.commit()
        return jsonify(id=anahtar, mesaj='Gönderildi. Bilgisayar açıkken video otomatik üretilir; durum aşağıda görünür.')

    @app.route('/komplike/api/pred/save', methods=['POST'])
    @gerekli()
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

    # ---------- yönetici: eklenen kuponları gör / düzenle
    @app.route('/komplike/kuponlar')
    @gerekli()
    def k_kuponlar_sayfa(me):
        from flask_wtf.csrf import generate_csrf
        return Response(versiyon(KUPONLAR.replace('__CSRF__', generate_csrf()).replace('__ADMIN__', 'true' if me['rol'] == 'admin' else 'false')), mimetype='text/html')

    @app.route('/komplike/api/kuponlar')
    @gerekli()
    def k_kuponlar(me):
        out = []
        for r in KomplikeKayit.query.filter_by(tur='tahmin').order_by(KomplikeKayit.guncelleme.desc()).all():
            if me['rol'] != 'admin' and r.sahip != me['kadi']:
                continue
            try:
                v = json.loads(r.veri)
            except ValueError:
                continue
            out.append({'id': r.id, 'hafta': r.anahtar, 'sahip': r.sahip, 'durum': r.durum, 'zaman': r.guncelleme.isoformat() + 'Z', 'veri': v})
        return jsonify(out)

    @app.route('/komplike/api/kupon/<int:kid>', methods=['DELETE'])
    @gerekli()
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
    @gerekli()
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
            temiz.append(yeni)
        eski['picks'] = temiz
        row.veri = json.dumps(eski, ensure_ascii=False)
        row.guncelleme = datetime.utcnow()
        db.session.commit()
        return jsonify(ok=True, mesaj='Kaydedildi. Video zaten üretildiyse "Yeniden üret" ile yenile.')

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
<nav><a href="/">← HangiEasy</a><a class="on" href="/komplike">Panel</a><a href="/komplike/analiz">Maç analizi</a><a href="/komplike/tahmin">Tahminler</a><a id="kup" href="/komplike/kuponlar">Kuponlarım</a><a id="yon" href="/komplike/yonetim" style="display:none">Yönetim</a></nav>
<div class="hero"><span class="who" id="kim"></span><h1>Komplike Futbol Paneli</h1><p class="sub" style="margin:0">Analizini ya da haftalık tahminini gir; bilgisayar açıkken video otomatik hazırlanır.</p></div>
<div class="tiles">
  <a class="tile t1" href="/komplike/analiz"><span class="big">📊</span><b>Maç analizi gir</b><span class="d">İlk 11, şutlar, istatistikler, maçın adamı. Her maç ayrı video olur.</span></a>
  <a class="tile t2" href="/komplike/tahmin"><span class="big">🎯</span><b>İddia tahmini gir</b><span class="d">Kuponunu hazırla. Herkes gönderince tek videoda sırayla gösterilir.</span></a>
</div>
<a id="kup2" class="tile" href="/komplike/kuponlar" style="margin-bottom:14px"><b id="kb">📝 Kuponlarım</b><span class="d" id="kd">Gönderdiğin kuponu düzenle ya da tamamen sil.</span></a>
<section><h2><span class="ic">⏱️</span>Durum</h2><div id="d"><div class="empty">Yükleniyor…</div></div></section>
</main>
<script>
const me = __ME__; const CSRF = '__CSRF__';
document.getElementById('kim').textContent = '👋 ' + me.kadi + (me.takim ? ' · ' + me.takim : '') + ' · ' + (me.rol === 'admin' ? 'Yönetici' : 'Analist&Bahisçi');
if (me.rol === 'admin') { document.getElementById('yon').style.display = ''; document.getElementById('kup').textContent = 'Eklenen kuponlar'; document.getElementById('kb').textContent = '🔒 Eklenen kuponları gör'; document.getElementById('kd').textContent = 'Sadece yönetici: sistemdeki tüm tahmin kuponlarını gör ve düzenle.'; }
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

YONETIM = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Üyeler</title>
<link rel="stylesheet" href="/komplike/style.css"></head><body><main>
<nav><a href="/komplike">← Panel</a><a class="on" href="/komplike/yonetim">Yönetim</a></nav>
<h1>Komplike üyeleri</h1><p class="sub">Üyeler site yönetiminden "analist&amp;bahisçi" rolüyle gelir. Sıra, videodaki tahmin sırasıdır.</p>
<section><h2><span class="ic">🧑‍💼</span>Üyeler</h2><div id="l"></div></section>
<section><h2><span class="ic">🏷️</span>Takım ata (isteğe bağlı)</h2><p class="hint">Şu an takım kısıtı yok: her Analist&amp;Bahisçi her maçı girebilir. Bu liste sadece bilgi içindir.</p>
<div class="g g3"><div><label>Site kullanıcı adı</label><input id="k" placeholder="mert"></div><div><label>Takım</label><input id="t" placeholder="Galatasaray"></div><div style="align-self:end"><button class="pri" onclick="ekle()">Kaydet</button></div></div>
<pre id="e" style="display:block;color:var(--red);background:none;border:0;padding:6px 0"></pre></section></main>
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
</script><script src="/komplike/ui.js"></script></body></html>"""


KUPONLAR = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kuponlar</title>
<link rel="stylesheet" href="/komplike/style.css"></head><body><main>
<nav><a href="/komplike">← Panel</a><a class="on" href="/komplike/kuponlar">Kuponlar</a></nav>
<h1>Kuponlar</h1><p class="sub">Kuponu düzenle, maç ekle ya da kuponu tamamen sil. Video önceden üretildiyse yönetici "Yeniden üret" ile yeniler.</p>
<div id="l"><div class="empty">Yükleniyor…</div></div></main>
<datalist id="bl"></datalist>
<script>
const CSRF = '__CSRF__'; const ADMIN = __ADMIN__;
const H = {'Content-Type': 'application/json', 'X-CSRFToken': CSRF};
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const TR = {gonderildi: 'Diğer kuponlar bekleniyor', bekliyor: 'Sırada', uretiliyor: 'Üretiliyor', hazir: 'Hazır ✔', hata: 'Hata'};
let DATA = [], BETS = [], EDIT = null, DRAFT = null;
const kupon = id => DATA.find(x => x.id === id);

function toplam(picks) { return picks.reduce((a, p) => a * (Number(p.odds) || 1), 1); }

function gorunum(k) {
  const v = k.veri, pr = (v.predictors && v.predictors[0] && v.predictors[0].name) || k.sahip;
  const rows = (v.picks || []).map(p => `<div style="padding:8px 0;border-top:1px solid var(--line,#2a2f3a)"><b>${esc(p.match.home)} - ${esc(p.match.away)}</b> <span class="pill hazir">${Number(p.odds).toFixed(2)}</span>
    <div class="hint">${(p.badges || []).map(b => esc(b.label)).join(' · ')}${p.reason ? ' · ' + esc(p.reason) : ''}</div></div>`).join('');
  return `<div class="job"><div class="h"><b>🎯 ${esc(k.hafta)} · ${esc(pr)} <span class="hint">(${esc(k.sahip)})</span></b><span class="pill ${k.durum}">${TR[k.durum] ?? k.durum}</span></div>
    ${rows}<div class="hint" style="margin-top:8px">Toplam oran: <b>${toplam(v.picks || []).toFixed(2)}</b></div>
    <div style="margin-top:10px"><button class="sec" onclick="duzenle(${k.id})">Düzenle</button> ${ADMIN ? `<button class="sec" onclick="uret('${esc(k.hafta)}')">Yeniden üret</button> ` : ''}<button class="x" onclick="kuponSil(${k.id})">Kuponu sil</button></div></div>`;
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
