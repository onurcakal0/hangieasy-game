"""Google Web Stories (AMP hikâye) sayfaları.

Her uygun test için otomatik "Bunu biliyor musun?" hikâyesi: kapak, soru/cevap sayfaları, oyuncu istatistiği
ve testi çözmeye çağıran son sayfa. Google Discover ve görsel aramada dikey kart olarak çıkabilir.

    /hikaye/<id>     AMP hikâye (dil: testin dili)
    /hikayeler       tüm hikâyelerin listesi (normal sayfa)
"""
import json
import os
import random
import time

from flask import abort, g, render_template, url_for

# Günlük bulmacalar hikâyeye girmez: cevapları sıralamayı bozar
HIKAYE_MODLARI = ('emojiden_bil', 'zaman_cizelgesi', 'listeyi_tamamla', 'kisilik_testi')
SORU_ADEDI = 5
POSTER_KLASORU = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'img', 'hikaye')


def _icerik(oyun):
    try:
        return json.loads(oyun.icerik) if oyun.icerik else {}
    except (TypeError, ValueError):
        return {}


def sayfalari_uret(oyun, en):
    """[{'tur': 'soru'|'cevap'|'bilgi', 'ust', 'buyuk', 'alt'}] ; yetersiz içerikte []"""
    ic, rnd = _icerik(oyun), random.Random(oyun.id)
    T = (lambda tr, e: e) if en else (lambda tr, e: tr)
    sayfalar = []

    def cift(soru_ust, soru_buyuk, cevap):
        sayfalar.append(dict(tur='soru', ust=soru_ust, buyuk=soru_buyuk, alt=T('Cevap bir sonraki sayfada 👉', 'Answer on the next page 👉')))
        sayfalar.append(dict(tur='cevap', ust=T('CEVAP', 'ANSWER'), buyuk=cevap, alt=soru_buyuk))

    mod = oyun.oyun_modu
    if mod == 'emojiden_bil':
        for s in rnd.sample(ic.get('sorular') or [], min(SORU_ADEDI, len(ic.get('sorular') or []))):
            cift(T('Emojilerden bil', 'Guess from the emojis'), s.get('emoji', ''), s.get('cevap', ''))
    elif mod == 'zaman_cizelgesi':
        for o in rnd.sample(ic.get('ogeler') or [], min(SORU_ADEDI, len(ic.get('ogeler') or []))):
            cift(T('Hangi yılda oldu?', 'What year was it?'), '%s %s' % (o.get('emoji', ''), o.get('ad', '')), str(o.get('yil', '')))
    elif mod == 'listeyi_tamamla':
        ogeler = ic.get('ogeler') or []
        if ogeler:
            sayfalar.append(dict(tur='bilgi', ust=T('MEYDAN OKUMA', 'CHALLENGE'),
                                 buyuk=T('%d maddenin kaçını sayabilirsin?' % len(ogeler), 'How many of %d can you name?' % len(ogeler)),
                                 alt=T('Süre: %d dakika' % (ic.get('sure', 600) // 60), 'Time: %d minutes' % (ic.get('sure', 600) // 60))))
            etiketli = [o for o in ogeler if o.get('etiket')]
            for o in rnd.sample(etiketli, min(SORU_ADEDI - 1, len(etiketli))):
                cift(T('Bu hangisi?', 'Which one is it?'), o['etiket'], o.get('ad', ''))
            if not etiketli:
                # Etiketsiz liste: "X harfiyle başlayan N tane var, bil bakalım" soruları
                harfler = {}
                for o in ogeler:
                    if o.get('ad'):
                        harfler.setdefault(o['ad'][0].upper(), []).append(o['ad'])
                uygun = sorted((h for h, l in harfler.items() if 2 <= len(l) <= 4), key=lambda h: rnd.random())
                for h in uygun[:SORU_ADEDI - 1]:
                    cift(T('Bil bakalım', 'Can you name them?'),
                         T('"%s" ile başlayan %d tane var' % (h, len(harfler[h])), '%d start with "%s"' % (len(harfler[h]), h)),
                         ', '.join(harfler[h]))
    elif mod == 'kisilik_testi':
        sonuclar = ic.get('sonuclar') or {}
        sonuclar = list(sonuclar.values()) if isinstance(sonuclar, dict) else sonuclar
        sorular = ic.get('sorular') or []
        if sorular:
            s = sorular[0]
            secenekler = [c.get('metin', c) if isinstance(c, dict) else str(c) for c in (s.get('secenekler') or s.get('cevaplar') or [])][:4]
            sayfalar.append(dict(tur='soru', ust=T('İLK SORU', 'FIRST QUESTION'), buyuk=s.get('soru', s.get('metin', '')),
                                 alt=' · '.join(secenekler)))
        for r in sonuclar[:6]:
            sayfalar.append(dict(tur='cevap', ust=T('OLASI SONUÇ', 'POSSIBLE RESULT'),
                                 buyuk='%s %s' % (r.get('emoji', ''), r.get('ad', '')), alt=(r.get('aciklama') or '')[:140]))
    return sayfalar if len(sayfalar) >= 4 else []


def rotalari_kur(app, db, Oyun):

    def poster(oyun):
        """3:4 poster varsa onu, yoksa kapak görseli."""
        ad = os.path.splitext(os.path.basename(oyun.resim_url or ''))[0] + '.jpg'
        if ad != '.jpg' and os.path.exists(os.path.join(POSTER_KLASORU, ad)):
            return url_for('static', filename='img/hikaye/' + ad)
        return oyun.resim_url or url_for('static', filename='img/favicon.png')

    def mutlak(adres):
        return adres if adres.startswith('http') else 'https://www.hangieasy.com' + adres

    @app.route('/hikaye/<int:oyun_id>')
    def web_hikaye(oyun_id):
        oyun = db.session.get(Oyun, oyun_id) or abort(404)
        if oyun.oyun_modu not in HIKAYE_MODLARI:
            abort(404)
        en = oyun.dil == 'en'
        sayfalar = sayfalari_uret(oyun, en)
        if not sayfalar:
            abort(404)
        g.he_dil = 'en' if en else 'tr'
        ozet = app.jinja_env.globals['test_veri_ozeti'](oyun)
        return render_template('web_hikaye.html', oyun=oyun, sayfalar=sayfalar, ozet=ozet,
                               poster=mutlak(poster(oyun)))

    def hikayeli_oyunlar(dil=None):
        q = Oyun.query.filter(Oyun.oyun_modu.in_(HIKAYE_MODLARI), Oyun.icerik.isnot(None),
                              db.or_(Oyun.kategori.is_(None), Oyun.kategori != 'Topluluk'))
        return [o for o in q.order_by(Oyun.id.desc()).all() if sayfalari_uret(o, o.dil == 'en')]

    @app.route('/hikayeler')
    def hikayeler():
        g.he_dil = 'tr'
        hepsi = hikayeli_oyunlar()
        return render_template('hikayeler.html',
                               oyunlar=[o for o in hepsi if o.dil != 'en'],
                               en_oyunlar=[o for o in hepsi if o.dil == 'en'])

    _onbellek = {}

    def hikaye_listesi(dil='tr', adet=12):
        """Ana sayfadaki hikâye halkaları için hafif liste (5 dk önbellek)."""
        anahtar = (dil, adet)
        kayit = _onbellek.get(anahtar)
        if kayit and time.time() - kayit[0] < 300:
            return kayit[1]
        try:
            liste = [dict(id=o.id, baslik=o.baslik, poster=poster(o))
                     for o in hikayeli_oyunlar() if (o.dil == 'en') == (dil == 'en')][:adet]
        except Exception as e:
            db.session.rollback()
            print(f"⚠️ Hikâye listesi alınamadı: {e!r}")
            liste = []
        _onbellek[anahtar] = (time.time(), liste)
        return liste

    def hikaye_var_mi(oyun):
        return bool(oyun is not None and oyun.oyun_modu in HIKAYE_MODLARI and sayfalari_uret(oyun, oyun.dil == 'en'))

    app.jinja_env.globals['hikaye_var_mi'] = hikaye_var_mi
    app.jinja_env.globals['hikaye_listesi'] = hikaye_listesi
    app.jinja_env.globals['hikaye_posteri'] = poster
    return dict(sitemap_adresleri=lambda: ['/hikaye/%d' % o.id for o in hikayeli_oyunlar()])
