"""Gerçek fotoğraflı testler (18 kategoriye beşer test; "Hangi Yer?" paketleri hangi_yer_paketleri.json içinde).

Sorular ve fotoğraf künyeleri resimli_testler.json dosyasındadır. Fotoğraflar Wikimedia Commons'tan alınmış, serbest
lisanslı görsellerdir; fotoğrafçı, lisans ve kaynak her testin sayfasında "Fotoğraf kaynakları" altında gösterilir.
yeni_modlar.VARSAYILAN_TESTLER listesine eklenir; BOLUMLER, test_rehberleri.BOLUMLER ile birleşir.
"""
import json
import os

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resimli_testler.json'), encoding='utf-8') as _f:
    _PAKETLER = json.load(_f)

TESTLER = [{k: p[k] for k in ('baslik', 'oyun_modu', 'kategori', 'aciklama', 'resim', 'icerik')} for p in _PAKETLER]
BOLUMLER = {p['baslik']: [tuple(p['bolum'])] for p in _PAKETLER}


def kaynaklar(icerik):
    """Testteki fotoğrafların künyeleri. Aynı fotoğraf bir kez yazılır."""
    ogeler = list(icerik.get('sorular') or [])
    if isinstance(icerik.get('sonuclar'), dict):
        ogeler = list(icerik['sonuclar'].values()) + ogeler
    return list({o['kaynak']: {'ad': o.get('dogru') or o.get('ad') or o.get('metin'), 'kredi': o.get('kredi'),
                               'lisans': o.get('lisans'), 'kaynak': o['kaynak']}
                 for o in ogeler if isinstance(o, dict) and o.get('kaynak')}.values())
