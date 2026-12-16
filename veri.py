"""Veri sayfası: "Türkiye ne kadar biliyor?"

Bitirilen oyunlardan (OyunSonuc) anonim, toplu istatistik üretir; her test için paylaşılabilir manşetler çıkarır.
Haber siteleri ve sosyal medya için kaynak gösterilebilir veri sayfasıdır.

    /turkiye-ne-kadar-biliyor     Türkçe testler
    /en/how-much-do-people-know   İngilizce testler
"""
import time
from datetime import datetime
from collections import defaultdict

from flask import g, render_template

from gunluk import TR_SAAT

ALT_SINIR = 30          # bir test için en az bu kadar bitirme olmadan veri gösterilmez
ONBELLEK_SN = 600
_onbellek = {}


def rotalari_kur(app, db, Oyun, OyunSonuc):

    def hesapla(dil):
        f = db.func
        oran = OyunSonuc.dogru * 1.0 / OyunSonuc.toplam
        satirlar = (db.session.query(
            OyunSonuc.oyun_id, f.count(OyunSonuc.id), f.avg(oran), f.avg(OyunSonuc.dogru), f.max(OyunSonuc.toplam),
            f.sum(db.case((OyunSonuc.dogru >= OyunSonuc.toplam, 1), else_=0)),
            f.sum(db.case((oran < 0.5, 1), else_=0)),
            f.sum(db.case((oran >= 0.8, 1), else_=0)))
            .filter(OyunSonuc.toplam > 0, OyunSonuc.dogru.isnot(None), OyunSonuc.gomulu.isnot(True))
            .group_by(OyunSonuc.oyun_id).having(f.count(OyunSonuc.id) >= ALT_SINIR).all())
        kisilik = (db.session.query(OyunSonuc.oyun_id, OyunSonuc.metin, f.count(OyunSonuc.id))
                   .filter(OyunSonuc.birim == 'sonuc', OyunSonuc.metin.isnot(None))
                   .group_by(OyunSonuc.oyun_id, OyunSonuc.metin).all())
        kimlikler = {r[0] for r in satirlar} | {r[0] for r in kisilik}
        # Önbellekte ORM nesnesi tutulmaz: istekten sonra oturumdan kopar
        oyunlar = {o.id: dict(id=o.id, baslik=o.baslik, oyun_modu=o.oyun_modu, dil=o.dil, resim_url=o.resim_url)
                   for o in Oyun.query.filter(Oyun.id.in_(kimlikler)).all()} if kimlikler else {}

        def dil_uygun(o):
            return o is not None and (o['dil'] == 'en') == (dil == 'en')

        testler = []
        for oid, n, ort, ort_dogru, toplam, tam, yarim_alti, iyi in satirlar:
            o = oyunlar.get(oid)
            if not dil_uygun(o):
                continue
            testler.append(dict(oyun=o, n=n, ort=round(100 * (ort or 0)), ort_dogru=round(ort_dogru or 0),
                                toplam=toplam or 0, tam=round(100 * (tam or 0) / n),
                                yarim_alti=round(100 * (yarim_alti or 0) / n), iyi=round(100 * (iyi or 0) / n)))
        for t in testler:
            t['manset'] = manset(t, dil)

        dagilim = defaultdict(list)
        for oid, metin, adet in kisilik:
            if dil_uygun(oyunlar.get(oid)):
                dagilim[oid].append((metin, adet))
        kisilikler = []
        for oid, liste in dagilim.items():
            n = sum(a for _, a in liste)
            if n < ALT_SINIR:
                continue
            liste.sort(key=lambda x: -x[1])
            kisilikler.append(dict(oyun=oyunlar[oid], n=n,
                                   sonuclar=[dict(ad=m, oran=round(100 * a / n)) for m, a in liste[:6]]))
        kisilikler.sort(key=lambda k: -k['n'])

        # Manşetler: en "şaşırtıcı" (tamamını bilen az) ve çok oynananlar önce
        mansetler = sorted(testler, key=lambda t: (t['tam'], -t['n']))[:6]
        testler.sort(key=lambda t: -t['n'])
        return dict(testler=testler, mansetler=mansetler, kisilikler=kisilikler,
                    toplam_bitirme=sum(t['n'] for t in testler) + sum(k['n'] for k in kisilikler),
                    guncelleme=datetime.now(TR_SAAT).strftime('%d.%m.%Y %H:%M'))

    def manset(t, dil):
        o, en = t['oyun'], dil == 'en'
        tam = t['tam']
        if en:
            son = ('Nobody got them all.' if tam == 0 else 'Only %d%% got them all.' % tam if tam < 25
                   else '%d%% got them all.' % tam)
            if o['oyun_modu'] == 'listeyi_tamamla' and t['toplam']:
                return 'The average player named %d of %d. %s' % (t['ort_dogru'], t['toplam'], son)
            return 'Players averaged %d%%. %s' % (t['ort'], son)
        son = ('Tamamını bilen çıkmadı.' if tam == 0 else 'Tamamını bilen yalnızca %%%d.' % tam if tam < 25
               else 'Tamamını bilenler %%%d.' % tam)
        if o['oyun_modu'] == 'listeyi_tamamla' and t['toplam']:
            return 'Ortalama oyuncu %d maddenin %d tanesini bildi. %s' % (t['toplam'], t['ort_dogru'], son)
        return 'Oyuncuların doğru ortalaması %%%d. %s' % (t['ort'], son)

    def veri(dil):
        k = (dil, int(time.time() // ONBELLEK_SN))
        if k not in _onbellek:
            _onbellek.clear()
            _onbellek[k] = hesapla(dil)
        return _onbellek[k]

    @app.route('/turkiye-ne-kadar-biliyor')
    def veri_raporu():
        g.he_dil = 'tr'
        return render_template('veri_raporu.html', v=veri('tr'), alt_sinir=ALT_SINIR)

    @app.route('/en/how-much-do-people-know')
    def veri_raporu_en():
        g.he_dil = 'en'
        return render_template('veri_raporu.html', v=veri('en'), alt_sinir=ALT_SINIR)

    def test_ozeti(oyun):
        """Test sayfası için: yeterli veri varsa {'n', 'ort', 'tam'}."""
        dil = 'en' if oyun.dil == 'en' else 'tr'
        for t in veri(dil)['testler']:
            if t['oyun']['id'] == oyun.id:
                return t
        return None

    app.jinja_env.globals['test_veri_ozeti'] = test_ozeti
