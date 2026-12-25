"""Pişti ve 101 kural testleri. Çalıştırma: python -m unittest kiraathane.test_kurallar"""
import json
import time
import unittest

from . import okey as O
from . import pisti as P


def k(renk, deger):
    return 'SKHM'.index(renk) * 13 + deger - 1      # sinek, karo, kupa, maça


def t(renk, n, kopya=0):
    return 'ksmy'.index(renk) * 26 + (n - 1) * 2 + kopya      # kırmızı, siyah, mavi, sarı


OKEY = t('k', 5) // 2
JOKER, JOKER2, SAHTE = t('k', 5), t('k', 5, 1), 104


class PistiTest(unittest.TestCase):
    def kur(self, yer, dagitim):
        on = yer + dagitim
        o = P.Pisti(2, 101, baslayan=0)
        o.yeni_el([c for c in range(52) if c not in on] + on[::-1])
        return o

    def test_alma_turleri(self):
        d = [k('M', 9), k('H', 2), k('M', 2), k('H', 11), k('M', 11), k('H', 7), k('S', 11), k('H', 8)]
        o = self.kur([k('S', 3), k('S', 4), k('S', 5), k('H', 9)], d)
        self.assertEqual(o.gorunum(0)['yer'], [None, None, None, k('H', 9)])
        self.assertEqual([o.at(i % 2, c)[0]['al'] for i, c in enumerate(d)], ['normal', None, 'pisti', None, 'vale', None, 'normal', None])
        self.assertEqual((o.pisti, o.vale), ([1, 0], [1, 0]))
        self.assertEqual([len(e) for e in o.eller], [4, 4])     # yeni dağıtım kendiliğinden gelir

    def test_hatali_hamle(self):
        o = P.Pisti(2, 101, baslayan=0)
        o.yeni_el()
        with self.assertRaises(P.Hata):
            o.at(1, o.eller[1][0])
        with self.assertRaises(P.Hata):
            o.at(0, o.eller[1][0])

    def test_tam_oyunlar(self):
        for kisi in (2, 4):
            for hedef in P.HEDEFLER:
                for oyun_no in range(40):
                    o = P.Pisti(kisi, hedef, oyun_no % kisi)
                    while not o.oyun_bitti:
                        o.yeni_el()
                        while not o.el_bitti:
                            olaylar = o.bot_oyna(o.sira)
                            hepsi = o.deste + o.yer + sum(o.eller, []) + sum(o.alinan, [])
                            self.assertEqual(sorted(hepsi), list(range(52)))
                            self.assertTrue(all(P.Pisti.sure(x) > 0 for x in olaylar))
                        s = o.sonuc
                        if o.son_alan is not None:
                            self.assertEqual(sum(x['toplam'] for x in s), 13 + 10 * sum(o.pisti) + 20 * sum(o.vale) + 3 * any(x['cok'] for x in s))
                        o = P.Pisti.yukle(json.loads(json.dumps(o.sakla())))
                    self.assertGreaterEqual(o.toplam[o.kazanan], hedef)

    def test_gizlilik(self):
        o = P.Pisti(4, 101, 0)
        for olay in o.yeni_el():
            for s in range(4):
                metin = json.dumps(o.kisisel(olay, s))
                self.assertNotIn('eller', metin)
        g = o.gorunum(2)
        self.assertEqual(g['el'], o.eller[2])
        self.assertEqual(g['yer'][:3], [None] * 3)


class OkeyTest(unittest.TestCase):
    YUKSEK = [[t('m', n) for n in range(10, 14)], [t('s', n) for n in range(10, 14)], [t('y', n) for n in (1, 2, 3)], [t('y', n) for n in (4, 5, 6)]]     # 113
    DOLGU = [t('s', 1), t('s', 3), t('k', 1), t('k', 7), t('m', 2), t('m', 5), t('k', 11), JOKER]
    SERILER = [[t('m', n) for n in range(1, 8)], [t('s', n) for n in range(7, 14)], [t('y', n) for n in range(7, 14)]]

    def kur(self, el, sonraki=(), **ayar):
        """Oyuncu 0 başlar ve `el` (22 taş) ile oturur; gösterge kırmızı 4."""
        self.assertEqual(len(set(el)), 22)
        kalan = [x for x in range(106) if x not in el and x not in sonraki and x != t('k', 4)]
        el, sonraki, sira = list(el), list(sonraki), []
        for i in range(85):
            sira.append(el.pop(0) if i % 4 == 0 else sonraki.pop(0) if i % 4 == 1 and sonraki else kalan.pop(0))
        o = O.Okey(3, baslayan=0, yardim=False, **ayar)
        o.yeni_el(kalan + sira[::-1] + [t('k', 4)])
        self.assertEqual(o.okey, OKEY)
        return o

    def hata(self, parca, is_, *a):
        with self.assertRaises(O.Hata) as h:
            is_(*a)
        self.assertIn(parca, str(h.exception))

    def test_perler(self):
        sayilar = lambda p: p and p[2]
        self.assertEqual(sayilar(O.seri([t('m', 4), t('m', 3), t('m', 5)], OKEY)), (3, 4, 5))
        self.assertIsNone(O.seri([t('m', 12), t('m', 13), t('m', 1)], OKEY))
        self.assertIsNone(O.seri([t('m', 3), t('s', 4), t('m', 5)], OKEY))
        self.assertEqual(O.puani(O.seri([t(r, 9) for r in 'kmsy'], OKEY)), 36)
        self.assertIsNone(O.seri([t('k', 9), t('m', 9), t('m', 9, 1)], OKEY))
        self.assertEqual(sayilar(O.seri([t('m', 3), JOKER, t('m', 5)], OKEY)), (3, 4, 5))
        self.assertEqual(sayilar(O.seri([t('m', 12), t('m', 13), JOKER], OKEY)), (11, 12, 13))
        self.assertEqual(O.puani(O.seri([JOKER, t('m', 13), JOKER2], OKEY)), 39)
        self.assertEqual(O.puani(O.seri([SAHTE, t('k', 6), t('k', 7)], OKEY)), 18)
        self.assertTrue(O.cift([t('m', 3), JOKER], OKEY))
        self.assertIsNone(O.cift([t('m', 3), t('k', 3)], OKEY))

    def test_isleme(self):
        p = O.seri([t('m', 3), t('m', 4), t('m', 5)], OKEY)
        self.assertEqual(O.ekle(p, t('m', 6), OKEY)[2], (3, 4, 5, 6))
        self.assertEqual(O.ekle(p, t('m', 2), OKEY)[2], (2, 3, 4, 5))
        self.assertIsNone(O.ekle(p, t('m', 7), OKEY))
        g = O.seri([t('k', 9), t('m', 9), JOKER], OKEY)
        self.assertTrue(O.ekle(g, t('s', 9), OKEY))
        self.assertIsNone(O.ekle(g, t('k', 9, 1), OKEY))
        self.assertIsNone(O.ekle(O.cift([t('m', 3), t('m', 3, 1)], OKEY), JOKER, OKEY))

    def test_acma_ve_sira(self):
        o = self.kur(sum(self.YUKSEK, []) + self.DOLGU)
        self.assertEqual(([len(e) for e in o.eller], len(o.deste), o.evre), ([22, 21, 21, 21], 20, 'oyna'))
        self.hata('sırası değil', o.ortadan_cek, 0)
        self.hata('sırası değil', o.at, 1, o.eller[1][0])
        self.hata('baraj 101', o.ac, 0, self.YUKSEK[:3])
        self.hata('Önce elini aç', o.isle, 0, JOKER, 0)
        self.hata('en az 5 çift', o.ac, 0, [[t('s', 1), JOKER]])
        self.hata('sende değil', o.ac, 0, self.SERILER)
        o.ac(0, self.YUKSEK)
        self.assertEqual((len(o.eller[0]), len(o.yer), o.baraj), (8, 4, 101))
        self.hata('Seriden açan', o.ac, 0, [[t('s', 1), JOKER]])
        self.hata('oraya gitmez', o.isle, 0, t('k', 7), 0)
        self.hata('oraya gitmez', o.isle, 0, t('k', 7), 99)
        o.at(0, t('k', 11))
        o.yandan_al(1)
        self.hata('ya kullan ya geri', o.at, 1, o.eller[1][0])
        o.geri_koy(1)
        self.assertEqual((o.evre, o.atilan[0][-1], len(o.eller[1]), o.ceza), ('cek', t('k', 11), 21, [0, 101, 0, 0]))
        self.hata('Yanda alacak', o.yandan_al, 1)
        o.ortadan_cek(1)

    def test_katlama(self):
        ikinci = [t('m', n, 1) for n in range(10, 14)] + [t('s', n, 1) for n in range(10, 14)] + [t('y', n, 1) for n in (6, 7, 8)]
        o = self.kur(sum(self.YUKSEK, []) + self.DOLGU, ikinci, katlama=True)
        o.ac(0, self.YUKSEK)
        o.at(0, t('k', 11))
        o.ortadan_cek(1)
        self.hata('baraj 114', o.ac, 1, [ikinci[:4], ikinci[4:8], ikinci[8:]])

    def test_elden_okey_vurma(self):
        o = self.kur(sum(self.SERILER, []) + [JOKER])
        o.bot_oyna(0)
        o.bot_oyna(0)
        self.assertEqual((o.biten, o.elden, o.okeyle, o.sonuc[0]['toplam']), (0, True, True, -404))
        self.assertTrue(all(s['taban'] == 808 for s in o.sonuc[1:]))

    def test_elden(self):
        o = self.kur(sum(self.SERILER, []) + [t('k', 9)])
        o.ac(0, self.SERILER)
        o.at(0, t('k', 9))
        self.assertEqual((o.sonuc[0]['toplam'], o.sonuc[1]['taban']), (-202, 404))

    def test_anlik_cezalar_ve_uyari(self):
        o = self.kur(sum(self.YUKSEK, []) + self.DOLGU)
        o.yardim = True
        o.ac(0, self.YUKSEK)
        with self.assertRaises(O.Uyari):
            o.oyna(0, 'at', {'c': JOKER})
        olay = o.oyna(0, 'at', {'c': JOKER, 'emin': True})[0]
        self.assertEqual((olay['ceza'], o.ceza[0]), ('okey', 101))
        o.ortadan_cek(1)
        islek = next(x for x in o.eller[1] if o.islek(x))
        self.assertEqual(o.at(1, islek)[0]['ceza'], 'islek')

    def test_bozuk_istekler(self):
        o = self.kur(sum(self.YUKSEK, []) + self.DOLGU)
        for tur, v in [('ac', {}), ('ac', {'perler': 'x'}), ('ac', {'perler': [[1]]}), ('ac', {'perler': [[1, 'a', 3]]}), ('isle', {'c': 1}), ('at', {'c': None}),
                       ('at', {'c': True}), ('yok', {}), (None, {}), ('ac', {'perler': [[t('m', 10)] * 3]}), ('ac', {'perler': [[9999, 9998, 9997]]}), ('ac', {'perler': [[-1, -2, -3]]})]:
            with self.assertRaises(O.Hata, msg=(tur, v)):
                o.oyna(0, tur, v)

    def test_tam_oyunlar(self):
        en_uzun, toplam, adim, biten = 0, 0, 0, 0
        for esli, katlama in ((False, False), (True, False), (False, True), (True, True)):
            for oyun_no in range(12):
                o = O.Okey(3, esli, False, katlama, oyun_no % 4)
                while not o.oyun_bitti:
                    o.yeni_el()
                    self.assertEqual(sum(map(len, o.eller)), 85)
                    while not o.el_bitti:
                        s, el = o.sira, list(o.eller[o.sira])
                        b = time.perf_counter()
                        olaylar = o.bot_oyna(s)
                        b = time.perf_counter() - b
                        en_uzun, toplam, adim = max(en_uzun, b), toplam + b, adim + 1
                        for olay in olaylar:
                            self.assertNotEqual(olay['t'], 'geri')
                            if olay['t'] == 'at' and olay['ceza'] == 'islek':
                                self.assertTrue(all(o.islek(x) or O.okey_mi(x, o.okey) for x in el))
                            for kim in range(4):
                                g = o.kisisel(olay, kim)
                                self.assertFalse(olay['t'] == 'cek' and kim != olay['k'] and 'c' in g)
                        hepsi = o.deste + [o.gosterge] + sum(o.eller, []) + sum(o.atilan, []) + [x for y in o.yer for x in y[2]]
                        self.assertEqual(sorted(hepsi), list(range(106)))
                    for _, tur, taslar, _s in o.yer:
                        self.assertTrue((O.cift if tur == 'cift' else O.seri)(taslar, o.okey))
                    biten += o.biten is not None
                    if o.biten is not None:
                        kat = sum([o.okeyle, o.elden, o.actigi[o.biten] == 'cift'])
                        self.assertEqual(o.sonuc[o.biten]['taban'], -101 << kat)
                    o = O.Okey.yukle(json.loads(json.dumps(o.sakla())))
                self.assertEqual(o.toplam, [sum(g[i] for g in o.gecmis) for i in range(4)])
        print('\n%d el, %d biten; bot adımı ort. %.2f ms, en uzun %.1f ms' % (4 * 12 * 3, biten, 1000 * toplam / adim, 1000 * en_uzun))
        self.assertGreater(biten, 30)

    def test_gorunum(self):
        o = O.Okey(3, baslayan=1)
        o.yeni_el()
        for s in range(4):
            g = o.gorunum(s)
            self.assertEqual(g['el'], o.eller[s])
            metin = json.dumps({a: b for a, b in g.items() if a != 'el'})
            self.assertNotIn('eller', metin)
            self.assertEqual(g['sira'], (1 - s) % 4)
            self.assertEqual([len(e) for e in o.eller][s], g['adet'][0])


if __name__ == '__main__':
    unittest.main()
