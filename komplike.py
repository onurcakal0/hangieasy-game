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


def norm(s):
    s = (s or '').lower()
    for a, b in (('ş', 's'), ('ç', 'c'), ('ğ', 'g'), ('ı', 'i'), ('ö', 'o'), ('ü', 'u')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z]', '', s)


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
        h = h.replace('<head>', f'<head><meta name="csrf-token" content="{generate_csrf()}">', 1)
        h = h.replace('</body>', SNIPPET + '</body>', 1)
        return Response(h, mimetype='text/html')

    @app.route('/komplike')
    @gerekli()
    def komplike_panel(me):
        from flask_wtf.csrf import generate_csrf
        return Response(PANEL.replace('__ME__', json.dumps(me)).replace('__CSRF__', generate_csrf()), mimetype='text/html')

    @app.route('/komplike/analiz')
    @gerekli()
    def komplike_analiz(me):
        return sayfa('form.html', me)

    @app.route('/komplike/tahmin')
    @gerekli()
    def komplike_tahmin(me):
        return sayfa('predictions.html', me)

    @app.route('/komplike/style.css')
    def komplike_css():
        return Response((BASE / 'web' / 'style.css').read_text(encoding='utf-8'), mimetype='text/css')

    # ---------- form API
    @app.route('/komplike/api/me')
    @gerekli()
    def k_me(me):
        return jsonify(name=me['kadi'], role=me['rol'], rol_adi=ROL_ADI, takim=me['takim'])

    @app.route('/komplike/api/teams')
    @gerekli()
    def k_teams(me):
        return jsonify([{'name': t['name'], 'short': t['short']} for t in teams])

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
        if me['rol'] != 'admin' and not me['takim']:
            return jsonify(errors=['Takımın henüz atanmamış. Yöneticiden takım ataması iste.']), 403
        if me['takim']:
            mine = find_team(me['takim'])
            if not mine or mine['short'] not in (ev['short'], dep['short']):
                return jsonify(errors=[f"Sadece {me['takim']} maçlarını gönderebilirsin."]), 403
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
        hafta = str(d.get('id', ''))
        if not re.match(r'^[a-z0-9-]{3,60}$', hafta):
            return jsonify(errors=['Hafta kimliği: küçük harf, rakam, tire (örn hafta-15)']), 422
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
        return jsonify(id=hafta, mesaj=durum_metni_hafta(hafta, bekliyor))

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
            item = {'tur': r.tur, 'anahtar': r.anahtar, 'sahip': r.sahip, 'durum': r.durum, 'mesaj': r.mesaj, 'cikti': r.cikti, 'zaman': r.guncelleme.isoformat() + 'Z'}
            if r.tur == 'tahmin':
                item['sayi'] = KomplikeKayit.query.filter_by(tur='tahmin', anahtar=r.anahtar).count()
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
        return Response(YONETIM.replace('__CSRF__', generate_csrf()), mimetype='text/html')

    # ---------- worker API (Mac): Bearer token, CSRF dışı
    def worker_ok():
        tok = os.getenv('KOMPLIKE_WORKER_TOKEN', '')
        got = request.headers.get('Authorization', '').removeprefix('Bearer ').strip()
        ok = bool(tok) and len(tok) >= 24 and hmac.compare_digest(tok, got)
        if not ok:  # GEÇİCİ TEŞHİS: yalnızca uzunluklar döner, token değeri asla
            app.logger.warning('komplike worker 401: sunucu_uzunluk=%s gelen_uzunluk=%s', len(tok), len(got))
            abort(Response(json.dumps({'hata': 'yetkisiz', 'sunucu_token_uzunlugu': len(tok), 'gelen_token_uzunlugu': len(got)}), 401, mimetype='application/json'))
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
    for (const id of ['makeBtn', 'tts', 'vid', 'video', 'out']) document.getElementById(id)?.remove();
    const b = document.createElement('div');
    b.style.cssText = 'position:fixed;top:6px;right:10px;font:12px system-ui;color:#8b93a1;z-index:9';
    b.innerHTML = (m.name + (m.takim ? ' · ' + m.takim : '')) + ' · <a href="/komplike" style="color:#00f5a0">panel</a>';
    document.body.appendChild(b);
  });
})();
</script>
"""

PANEL = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Komplike Futbol Paneli</title>
<link rel="stylesheet" href="/komplike/style.css"><body><main style="max-width:720px;margin:30px auto;padding:0 16px">
<h1>Komplike Futbol</h1><p class="hint" id="kim"></p>
<p><a class="pri" href="/komplike/analiz" style="display:inline-block;padding:12px 18px;border-radius:10px;background:#00f5a0;color:#000;font-weight:700;text-decoration:none;margin-right:8px">Maç analizi gir</a>
<a href="/komplike/tahmin" style="display:inline-block;padding:12px 18px;border-radius:10px;background:#ffd23f;color:#000;font-weight:700;text-decoration:none">İddia tahmini gir</a>
<a id="yon" href="/komplike/yonetim" style="display:none;margin-left:12px;color:#8b93a1">Yönetim</a></p>
<h2>Durum</h2><div id="d">yükleniyor…</div></main>
<script>
const me = __ME__; document.getElementById('kim').textContent = me.kadi + (me.takim ? ' · ' + me.takim : '') + ' · ' + (me.rol === 'admin' ? 'Yönetici' : 'Analist&Bahisçi');
if (me.rol === 'admin') document.getElementById('yon').style.display = 'inline';
const TR = {gonderildi: 'diğer kuponlar bekleniyor', bekliyor: 'sırada (bilgisayar açılınca üretilir)', uretiliyor: 'üretiliyor…', hazir: 'hazır ✔', hata: 'hata ✖'};
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
async function yenile() {
  const r = await (await fetch('/komplike/api/durum')).json();
  document.getElementById('d').innerHTML = r.length ? r.map(x => `<div style="padding:10px;border:1px solid #2a3140;border-radius:10px;margin:8px 0">
    <b>${x.tur === 'mac' ? 'Analiz' : 'Tahmin'} · ${esc(x.anahtar)}</b> <span class="hint">(${esc(x.sahip)})</span><br>${TR[x.durum] ?? x.durum}${x.tur === 'tahmin' ? ` · ${x.sayi}/${x.gerekli} kupon` : ''}
    ${x.mesaj ? `<pre style="white-space:pre-wrap;color:#ff8aa6">${esc(x.mesaj)}</pre>` : ''}
    ${me.rol === 'admin' && x.tur === 'tahmin' && x.durum === 'gonderildi' ? `<button onclick="zorla('${esc(x.anahtar)}')">Eksik olsa da üret</button>` : ''}</div>`).join('') : '<p class="hint">Henüz kayıt yok.</p>';
}
async function zorla(h) { await fetch('/komplike/api/hafta/' + h + '/uret', {method: 'POST', headers: {'X-CSRFToken': CSRF}}); yenile(); }
const CSRF = '__CSRF__';
yenile(); setInterval(yenile, 10000);
</script>"""

YONETIM = """<!doctype html><meta charset="utf-8"><title>Üyeler</title><link rel="stylesheet" href="/komplike/style.css">
<body><main style="max-width:720px;margin:30px auto;padding:0 16px"><h1>Komplike üyeleri</h1><p><a href="/komplike">← panel</a></p>
<div id="l"></div><h2>Takım ata</h2><p class="hint">Üyeler site yönetiminden "analist&amp;bahisçi" rolüyle gelir. Buradan sadece takımlarını atarsın.</p>
<input id="k" placeholder="Site kullanıcı adı"> <input id="t" placeholder="Takım (örn Galatasaray, boş = kısıt yok)">
<button onclick="ekle()">Kaydet</button><pre id="e" style="color:#ff8aa6"></pre></main>
<script>
const CSRF = '__CSRF__';
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
async function liste() { const u = await (await fetch('/komplike/api/uyeler')).json();
  document.getElementById('l').innerHTML = u.map(x => `<div>${esc(x.kullanici_adi)} · ${esc(x.takim ?? 'her takım')} · ${x.rol === 'admin' ? 'yönetici' : 'Analist&Bahisçi'} <button onclick="sil('${esc(x.kullanici_adi)}')">takımı sil</button></div>`).join('') || '<p class="hint">Analist&amp;Bahisçi rolünde üye yok</p>'; }
const H = {'Content-Type': 'application/json', 'X-CSRFToken': CSRF};
async function ekle() { const r = await fetch('/komplike/api/uyeler', {method: 'POST', headers: H, body: JSON.stringify({kullanici_adi: k.value, takim: t.value, rol: 'editor'})});
  const j = await r.json(); document.getElementById('e').textContent = r.ok ? '' : (j.errors ?? []).join('\\n'); liste(); }
async function sil(n) { await fetch('/komplike/api/uyeler', {method: 'DELETE', headers: H, body: JSON.stringify({kullanici_adi: n})}); liste(); }
liste();
</script>"""
