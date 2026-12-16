"""Günün cevabı sayfaları: her günlük bulmaca için tarihli ipucu + cevap sayfası.

İnsanlar "günün futbolcusu cevabı", "daily country answer" diye arıyor; bu sayfalar o aramaları karşılar.
Bugünün sayfasında yalnızca ipuçları vardır (sıralama bozulmasın); cevap ertesi gün açılır.

    /gunun-cevabi                              Türkçe merkez sayfa
    /gunun-cevabi/<slug>/<YYYY-MM-DD>          Türkçe günlük sayfa
    /en/daily-answers                          İngilizce merkez sayfa
    /en/daily-answer/<slug>/<YYYY-MM-DD>       İngilizce günlük sayfa
"""
from datetime import date, datetime, timedelta

from flask import abort, g, redirect, render_template, url_for

import gunluk

# slug -> (oyun_modu, dil)
SLUGLAR = {
    'gunun-futbolcusu': ('kariyer_yolu', 'tr'),
    'dortlu-gruplar': ('dortlu_gruplar', 'tr'),
    'gunun-ulkesi': ('gunun_ulkesi', 'tr'),
    'daily-footballer': ('kariyer_yolu', 'en'),
    'daily-groups': ('dortlu_gruplar', 'en'),
    'daily-country': ('gunun_ulkesi', 'en'),
}
ADLAR = {
    ('kariyer_yolu', 'tr'): ('Günün Futbolcusu', '⚽'),
    ('dortlu_gruplar', 'tr'): ('Dörtlü Gruplar', '🧩'),
    ('gunun_ulkesi', 'tr'): ('Günün Ülkesi', '🗺️'),
    ('kariyer_yolu', 'en'): ('Daily Footballer', '⚽'),
    ('dortlu_gruplar', 'en'): ('Daily Groups', '🧩'),
    ('gunun_ulkesi', 'en'): ('Daily Country', '🗺️'),
}
GERI_GUN = 365        # bu kadar eski tarih sayfası açılır
SITEMAP_GUN = 30      # sitemap'e giren son gün sayısı
DORTLU_RENK = ['🟨', '🟩', '🟦', '🟪']
_EPOCH = date(1970, 1, 1)


def tarih_gun(tarih_metni):
    try:
        return (date.fromisoformat(tarih_metni) - _EPOCH).days
    except (TypeError, ValueError):
        return None


def gun_tarih_metni(gun):
    return (_EPOCH + timedelta(days=gun)).isoformat()


def slug_bul(mod, dil):
    for slug, (m, d) in SLUGLAR.items():
        if m == mod and d == dil:
            return slug
    return None


def _ipucu_ve_cevap(mod, dil, b):
    """Bulmacadan (ipuçları, cevap) üretir. cevap = {'baslik': str, 'satirlar': [str]}"""
    en = dil == 'en'
    if mod == 'kariyer_yolu':
        kulupler = b.get('kulupler') or []
        ad = b.get('cevap', '')
        bas_harfler = ' '.join(p[:1] + '.' for p in ad.split())
        ipuclari = [
            dict(e='🌍', ad='Nationality' if en else 'Milliyeti', deger=b.get('ulke', '?')),
            dict(e='🎯', ad='Position' if en else 'Mevkisi', deger=b.get('mevki', '?')),
            dict(e='🔢', ad='Number of clubs' if en else 'Kariyerindeki kulüp sayısı', deger=str(len(kulupler))),
            dict(e='🏁', ad='First club' if en else 'İlk kulübü', deger=kulupler[0] if kulupler else '?'),
            dict(e='🏆', ad='Last club' if en else 'Son kulübü', deger=kulupler[-1] if kulupler else '?'),
            dict(e='🔤', ad='Initials' if en else 'Baş harfleri', deger=bas_harfler),
        ]
        return ipuclari, dict(baslik=ad, satirlar=[('Career: ' if en else 'Kariyeri: ') + ' → '.join(kulupler)])
    if mod == 'gunun_ulkesi':
        ip = b.get('ipuclari') or []
        baskent = ip[-1]['deger'] if ip else ''
        return ip[:-1], dict(baslik=b.get('cevap', ''),
                             satirlar=[('Capital: ' if en else 'Başkenti: ') + baskent] if baskent else [])
    if mod == 'dortlu_gruplar':
        gruplar = b if isinstance(b, list) else []
        ipuclari = [dict(e=DORTLU_RENK[i % 4], ad=('Group %d theme' if en else '%d. grubun konusu') % (i + 1),
                         deger=gr.get('ad', '?')) for i, gr in enumerate(gruplar)]
        return ipuclari, dict(baslik='4 groups' if en else '4 grup',
                              satirlar=['%s %s: %s' % (DORTLU_RENK[i % 4], gr.get('ad', ''), ', '.join(gr.get('ogeler') or []))
                                        for i, gr in enumerate(gruplar)])
    return [], dict(baslik='', satirlar=[])


def rotalari_kur(app, db, Oyun, OyunSonuc, oyun_icerigi):

    def gunluk_oyun(mod, dil):
        q = Oyun.query.filter(Oyun.oyun_modu == mod)
        q = q.filter(Oyun.dil == 'en') if dil == 'en' else q.filter(db.or_(Oyun.dil.is_(None), Oyun.dil != 'en'))
        return q.order_by(Oyun.id).first()

    def gun_istatistigi(oyun, gun):
        """O gün (Türkiye saatiyle) bitirilen oyunlardan: oynayan, bilen %, ortalama deneme/hata."""
        bas = datetime(1970, 1, 1) + timedelta(days=gun) - timedelta(hours=3)   # TR 00:00 -> UTC
        satirlar = (OyunSonuc.query.with_entities(OyunSonuc.skor)
                    .filter(OyunSonuc.oyun_id == oyun.id, OyunSonuc.tarih >= bas, OyunSonuc.tarih < bas + timedelta(days=1))
                    .all())
        n = len(satirlar)
        if not n:
            return None
        dortlu = oyun.oyun_modu == 'dortlu_gruplar'
        bilen = [s for (s,) in satirlar if (s or 0) >= (6 if dortlu else 1)]
        ort = None
        if bilen:   # kariyer/ülke: skor = 7 - deneme; dörtlü: skor = 10 - hata
            ort = round(sum((10 if dortlu else 7) - s for s in bilen) / len(bilen), 1)
        return dict(n=n, oran=round(100 * len(bilen) / n), ort=ort, dortlu=dortlu)

    def sayfa_verisi(slug, gun):
        mod, dil = SLUGLAR[slug]
        oyun = gunluk_oyun(mod, dil)
        if not oyun:
            return None
        havuz = oyun_icerigi(oyun).get('bulmacalar') or []
        if not havuz:
            return None
        ipuclari, cevap = _ipucu_ve_cevap(mod, dil, havuz[gun % len(havuz)])
        return dict(slug=slug, mod=mod, dil=dil, oyun=oyun, gun=gun, no=gun % 1000, tarih=gun_tarih_metni(gun),
                    ad=ADLAR[(mod, dil)][0], emoji=ADLAR[(mod, dil)][1], ipuclari=ipuclari, cevap=cevap)

    def adres(slug, gun):
        dil = SLUGLAR[slug][1]
        return url_for('gunun_cevabi_en' if dil == 'en' else 'gunun_cevabi', slug=slug, tarih=gun_tarih_metni(gun))

    def dunun_cevap_adresi(oyun):
        slug = slug_bul(oyun.oyun_modu, 'en' if oyun.dil == 'en' else 'tr')
        return adres(slug, gunluk.bugun_no() - 1) if slug else None

    app.jinja_env.globals['dunun_cevap_adresi'] = dunun_cevap_adresi

    def gun_sayfasi(slug, tarih, dil):
        if slug not in SLUGLAR or SLUGLAR[slug][1] != dil:
            abort(404)
        gun, bugun = tarih_gun(tarih), gunluk.bugun_no()
        if gun is None or gun > bugun or gun < bugun - GERI_GUN:
            abort(404)
        if tarih != gun_tarih_metni(gun):     # 2026-1-5 gibi yazımları tek adrese topla
            return redirect(adres(slug, gun), 301)
        v = sayfa_verisi(slug, gun)
        if not v:
            abort(404)
        g.he_dil = dil
        v.update(bugun_mu=gun == bugun, istatistik=gun_istatistigi(v['oyun'], gun),
                 onceki=adres(slug, gun - 1) if gun - 1 >= bugun - GERI_GUN else None,
                 sonraki=adres(slug, gun + 1) if gun < bugun else None,
                 tarih_metni=gunluk.gun_metni(gun, dil),
                 digerleri=[dict(ad=ADLAR[(m, d)][0], emoji=ADLAR[(m, d)][1], url=adres(s, gun))
                            for s, (m, d) in SLUGLAR.items() if d == dil and s != slug],
                 merkez=url_for('cevap_merkezi_en' if dil == 'en' else 'cevap_merkezi'))
        return render_template('gunun_cevabi.html', v=v)

    @app.route('/gunun-cevabi/<slug>/<tarih>')
    def gunun_cevabi(slug, tarih):
        return gun_sayfasi(slug, tarih, 'tr')

    @app.route('/en/daily-answer/<slug>/<tarih>')
    def gunun_cevabi_en(slug, tarih):
        return gun_sayfasi(slug, tarih, 'en')

    @app.route('/gunun-cevabi/<slug>')
    @app.route('/en/daily-answer/<slug>')
    def gunun_cevabi_bugun(slug):
        if slug not in SLUGLAR:
            abort(404)
        return redirect(adres(slug, gunluk.bugun_no()))

    def merkez(dil):
        g.he_dil = dil
        bugun = gunluk.bugun_no()
        oyunlar = []
        for slug, (mod, d) in SLUGLAR.items():
            if d != dil or not gunluk_oyun(mod, dil):
                continue
            oyunlar.append(dict(slug=slug, ad=ADLAR[(mod, d)][0], emoji=ADLAR[(mod, d)][1],
                                bugun=adres(slug, bugun),
                                gecmis=[dict(url=adres(slug, gun), metin=gunluk.gun_metni(gun, dil), no=gun % 1000)
                                        for gun in range(bugun - 1, bugun - 15, -1)]))
        return render_template('gunun_cevabi_merkez.html', oyunlar=oyunlar, bugun_metni=gunluk.gun_metni(bugun, dil),
                               bugun_no=bugun % 1000)

    @app.route('/gunun-cevabi')
    def cevap_merkezi():
        return merkez('tr')

    @app.route('/en/daily-answers')
    def cevap_merkezi_en():
        return merkez('en')

    def sitemap_adresleri():
        bugun = gunluk.bugun_no()
        liste = []
        for slug, (mod, dil) in SLUGLAR.items():
            if gunluk_oyun(mod, dil):
                liste += [adres(slug, gun) for gun in range(bugun, bugun - SITEMAP_GUN, -1)]
        return liste

    def gunluk_adresleri():
        bugun = gunluk.bugun_no()
        return [adres(slug, gun) for slug, (mod, dil) in SLUGLAR.items() if gunluk_oyun(mod, dil)
                for gun in (bugun, bugun - 1)]

    return dict(sitemap_adresleri=sitemap_adresleri, gunluk_adresleri=gunluk_adresleri, adres=adres, slug_bul=slug_bul)
