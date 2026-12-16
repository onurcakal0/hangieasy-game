"""Eski "Hangisi?" bölümündeki testleri normal testlere (oyun_modu='coktan_secmeli') taşır.

Sunucu açılışında çalışır ve tekrar çalıştırılması güvenlidir: taşınan her test, içeriğinde
kaynak kimliğini ("hangisi_id") tutar; aynı kimlikli test varsa yeniden oluşturulmaz.
"Kim HE-Coin'er Olmak İster?" taşınmaz; o artık ayrı oyun modudur (milyoner.py).
"""
import json
import re

MILYONER_ISARETI = "Kim HE-Coin'er Olmak İster"

KATEGORI_ANAHTARLARI = [
    ('Spor', ('lig', 'futbol', 'logo', 'forma', 'takım', 'kulüp', 'basketbol', 'nba', 'şampiyon')),
    ('Sinema', ('film', 'sinema', 'dizi', 'afiş', 'oyuncu')),
    ('Oyun', ('oyun', 'karakter', 'game', 'valorant', 'lol')),
    ('Coğrafya', ('bayrak', 'ülke', 'başkent', 'harita', 'şehir')),
    ('Müzik', ('şarkı', 'sanatçı', 'rap', 'pop', 'müzik', 'albüm')),
    ('Bulmaca', ('işlem', 'matematik', 'hesap', 'zeka')),
]


def kategori_tahmin(baslik, aciklama=''):
    metin = ('%s %s' % (baslik or '', aciklama or '')).replace('İ', 'i').replace('I', 'ı').lower()
    for kategori, kelimeler in KATEGORI_ANAHTARLARI:
        if any(k in metin for k in kelimeler):
            return kategori
    return 'Genel Kültür'


def sure_tahmin(baslik, aciklama=''):
    """Eski sayfadaki kural: 4 işlem testi 10 sn, diğerleri 20 sn; açıklamada 'N saniye' varsa o."""
    if '4 İşlem' in (baslik or ''):
        return 10
    m = re.search(r'(\d{1,2})\s*saniye', aciklama or '', re.I)
    return int(m.group(1)) if m else 20


def tanitim_yaz(baslik, aciklama, soru_sayisi, sure):
    """Test sayfasının "hakkında" bölümü için kısa tanıtım."""
    giris = (aciklama or '').strip()
    if giris and giris[-1] not in '.!?':
        giris += '.'
    return ('%s "%s" %d sorudan oluşan çoktan seçmeli bir test. Her soru için %d saniyen var ve dört şıktan '
            'doğru olanı seçmen gerekiyor. Hızlı cevaplar daha çok puan getirir; sonunda skorunu paylaşıp '
            'arkadaşlarına meydan okuyabilirsin.' % (giris, baslik, soru_sayisi, sure)).strip()


def tasinmis_oyun(Oyun, hangisi_id):
    """Taşınmış normal testi bulur (yönlendirme için)."""
    for o in Oyun.query.filter_by(oyun_modu='coktan_secmeli').all():
        try:
            if json.loads(o.icerik or '{}').get('hangisi_id') == hangisi_id:
                return o
        except ValueError:
            continue
    return None


def tasi(db, Oyun, HangisiOyun, HangisiSoru):
    tasinan = 0
    mevcut = set()
    for o in Oyun.query.filter_by(oyun_modu='coktan_secmeli').all():
        try:
            mevcut.add(json.loads(o.icerik or '{}').get('hangisi_id'))
        except ValueError:
            pass
    for h in HangisiOyun.query.order_by(HangisiOyun.id).all():
        if h.id in mevcut or MILYONER_ISARETI in (h.baslik or ''):
            continue
        sorular = []
        for s in HangisiSoru.query.filter_by(oyun_id=h.id).order_by(HangisiSoru.id).all():
            secenekler = [x.strip() for x in (s.secenek_a, s.secenek_b, s.secenek_c, s.secenek_d) if x and x.strip()]
            dogru = getattr(s, 'secenek_' + (s.dogru_cevap or 'a').strip().lower()[:1], None)
            if len(secenekler) < 2 or not dogru or not dogru.strip():
                continue
            sorular.append(dict(soru=s.soru_metni, resim=s.resim_url or None, secenekler=secenekler, dogru=dogru.strip()))
        if not sorular:
            continue
        db.session.add(Oyun(
            baslik=(h.baslik or 'Bilgi Testi')[:100], aciklama=(h.aciklama or '')[:200], resim_url=h.resim_url,
            kategori=kategori_tahmin(h.baslik, h.aciklama), oyun_modu='coktan_secmeli', olusturan_id=None,
            oynanma_sayisi=h.oynanma_sayisi or 0, dil='tr',
            icerik=json.dumps(dict(hangisi_id=h.id, sure=sure_tahmin(h.baslik, h.aciklama), sorular=sorular,
                                   tanitim=tanitim_yaz(h.baslik, h.aciklama, len(sorular), sure_tahmin(h.baslik, h.aciklama))),
                              ensure_ascii=False)))
        tasinan += 1
    if tasinan:
        db.session.commit()
    return tasinan
