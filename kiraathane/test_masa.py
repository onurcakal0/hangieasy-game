"""Oda testleri: gerçek Socket.IO olayları, ayrı bellek içi veritabanı. Çalıştırma: python -m unittest kiraathane.test_masa"""
import json
import time
import unittest

from flask import Flask
from flask_limiter import Limiter
from flask_socketio import SocketIO
from flask_sqlalchemy import SQLAlchemy

from . import masa as M


def kur():
    app = Flask(__name__)
    app.config.update(SECRET_KEY='deneme', SQLALCHEMY_DATABASE_URI='sqlite://', TESTING=True)
    db, io = SQLAlchemy(app), SocketIO(app, async_mode='threading')
    io.start_background_task = lambda *a: None          # saati test elle işletir
    Model = M.modelleri_tanimla(db)
    with app.app_context():
        db.create_all()
    k = M.rotalari_kur(app, db, io, Limiter(lambda: 'x', app=app, enabled=False), Model, 'https://ornek')
    return app, io, k['masalar']


class Oyuncu:
    def __init__(self, test, ad, kod, jeton=None):
        self.b = test.io.test_client(test.app, namespace=M.ALAN)
        self.kod, self.durum, self.olaylar, self.anlar, self.cikti = kod, None, [], [], False
        self.cevap = self.b.emit('katil', {'kod': kod, 'ad': ad, 'jeton': jeton}, namespace=M.ALAN, callback=True)
        self.jeton = self.cevap.get('jeton')
        self.al()

    def al(self):
        for m in self.b.get_received(M.ALAN):
            if m['name'] == 'durum':
                self.durum = m['args'][0]
                self.olaylar += self.durum['olay']
            elif m['name'] == 'an':
                self.anlar.append(m['args'][0])
            elif m['name'] == 'cikarildin':
                self.cikti = True
        return self.durum

    def yap(self, t, **v):
        return self.b.emit('hamle', dict(v, t=t), namespace=M.ALAN, callback=True)

    def kop(self):
        self.b.disconnect(M.ALAN)


class MasaTest(unittest.TestCase):
    def setUp(self):
        self.app, self.io, self.masalar = kur()
        self.simdi = time.time()
        self.asil, M.time.time = M.time.time, lambda: self.simdi

    def tearDown(self):
        M.time.time = self.asil

    def ac(self, oyun='pisti', tek=False, kod='12345'):
        return self.masalar.ekle(M.yeni_masa(kod, oyun, tek))

    def ilerle(self, sn, adim=.2):
        son = self.simdi + sn
        while self.simdi < son:
            self.simdi += adim
            with self.app.app_context():
                self.masalar.tik(1)

    def oyna(self, m, oyuncular, tur_siniri=20000):
        """Sırası gelen insan botun yapacağı hamleyi yapar; el ya da oyun bitene kadar sürer."""
        for _ in range(tur_siniri):
            if m['evre'] != 'oyun':
                return
            p = M.oturan(m, m['m'].sira)
            if p is None or M.oynatan_bot(m, m['m'].sira):
                self.ilerle(1, 1)
                continue
            o = next(x for x in oyuncular if x.jeton == p['jeton'])
            kopya = type(m['m']).yukle(json.loads(json.dumps(m['m'].sakla())))
            olay = kopya.bot_oyna(kopya.sira)[0]
            t = olay['t']
            v = {'at': lambda: {'c': olay['c'], 'emin': True}, 'cek': dict, 'al': lambda: {'emin': True}, 'geri': dict,
                 'isle': lambda: {'c': olay['c'], 'per': olay['per']}, 'ac': lambda: {'perler': olay['perler']}}[t]()
            self.assertEqual(o.yap(t, **v), {'tamam': True}, (t, v))
            self.simdi += 1
        self.fail('el bitmedi')

    def test_ikili_pisti_bastan_sona(self):
        m = self.ac()
        a, b = Oyuncu(self, 'Onur', '12345'), Oyuncu(self, 'Ayşe', '12345')
        self.assertEqual([k['ad'] for k in b.durum['koltuklar']], ['Ayşe', 'Onur'])
        self.assertTrue(a.al()['sahip'] and not b.durum['sahip'])
        self.assertIn('kuran', b.yap('basla')['hata'])
        self.assertIn('kuran', b.yap('ayar', ad='hedef', deger=51)['hata'])
        self.assertIn('Olmadı', a.yap('ayar', ad='hedef', deger=52)['hata'])
        a.yap('ayar', ad='hedef', deger=51)
        self.assertEqual(a.yap('basla'), {'tamam': True})
        while m['evre'] != 'son':
            self.oyna(m, [a, b])
            if m['evre'] == 'elsonu':
                a.yap('devam')
                self.assertEqual(m['evre'], 'elsonu')       # herkes hazır olmadan başlamaz
                once = a.al()['no']
                b.yap('devam')
                self.assertEqual(m['evre'], 'oyun')
                self.assertEqual((a.al()['no'], a.durum['olay'][0]['t']), (once + 1, 'el'))     # numara atlarsa dağıtım oynatılmaz
        da, db_ = a.al(), b.al()
        self.assertEqual(da['m']['toplam'], db_['m']['toplam'][::-1])
        self.assertEqual({da['m']['kazanan'][0], db_['m']['kazanan'][0]}, {0, 1})
        self.assertEqual(a.yap('basla'), {'tamam': True})     # rövanş
        self.assertEqual(a.al()['m']['toplam'], [0, 0])

    def test_dortlu_okey_iki_insan_iki_bot(self):
        m = self.ac('okey')
        a, b = Oyuncu(self, 'Onur', '12345'), Oyuncu(self, 'Ayşe', '12345')
        a.yap('ayar', ad='el', deger=3)
        a.yap('ayar', ad='esli', deger=True)
        self.assertEqual([k['bot'] for k in a.al()['koltuklar']], [False, True, False, True])    # arkadaş karşıya oturur
        a.yap('basla')
        while m['evre'] != 'son':
            self.oyna(m, [a, b])
            a.yap('devam'), b.yap('devam')
        a.al()
        self.assertEqual(m['m'].el_no, 3)
        for o in (a, b):
            for olay in o.olaylar:
                self.assertNotIn('eller', olay)
                self.assertNotIn('gizli', olay)
                if olay['t'] == 'cek' and olay['k']:
                    self.assertNotIn('c', olay)

    def test_ucuncu_kisi_masayi_buyutur(self):
        m = self.ac()
        o = [Oyuncu(self, 'Kemal', '12345') for _ in range(4)]
        self.assertEqual(m['ayar']['pisti']['kisi'], 4)
        adlar = [k['ad'] for k in o[0].al()['koltuklar']]
        self.assertEqual(len(set(adlar)), 4)
        self.assertNotIn('Kemal', adlar)                     # bot adı insana verilmez
        self.assertEqual(Oyuncu(self, 'Fazla', '12345').cevap['hata'], 'Masa dolu.')
        self.assertIn('kişi var', o[0].yap('ayar', ad='kisi', deger=2)['hata'])

    def test_sure_dolunca_bot_oynar_sonra_uzak_sayilir(self):
        m = self.ac()
        a, b = Oyuncu(self, 'Onur', '12345'), Oyuncu(self, 'Ayşe', '12345')
        a.yap('basla')
        ilk = m['m'].sira
        kisi = M.oturan(m, ilk)
        self.ilerle(4 + M.TUR_SURESI['pisti'] - 4)
        self.assertEqual(m['m'].sira, ilk)
        self.ilerle(8)
        self.assertNotEqual(m['m'].sira, ilk)
        self.assertFalse(kisi['uzak'])
        self.ilerle(2 * M.TUR_SURESI['pisti'] + 10)
        self.assertTrue(kisi['uzak'])
        o = a if a.jeton == kisi['jeton'] else b
        o.yap('buradayim')
        self.assertFalse(kisi['uzak'])

    def test_okeyde_sure_yandan_alinmis_tasla_dolarsa(self):
        m = self.ac('okey')
        a, b = Oyuncu(self, 'Onur', '12345'), Oyuncu(self, 'Ayşe', '12345')
        a.yap('basla')
        for _ in range(400):
            k = m['m'].sira
            p = M.oturan(m, k)
            if p and m['m'].evre == 'cek' and not m['m'].bot_alir(k):
                break
            if p and not M.oynatan_bot(m, k):
                self.simdi = m['bitis'] + .1
            self.ilerle(1, 1)
            for o in (a, b):
                o.yap('buradayim')
        o = a if a.jeton == p['jeton'] else b
        self.assertIn('Bu taşla açamazsın', o.yap('al').get('uyari', ''))
        self.assertEqual(o.yap('al', emin=True), {'tamam': True})
        self.ilerle(M.TUR_SURESI['okey'] + 20)
        self.assertNotEqual(m['m'].sira, k)
        self.assertEqual(m['m'].ceza[k], 101)

    def test_kopma_geri_donus_ve_durma(self):
        m = self.ac('pisti')
        a, b = Oyuncu(self, 'Onur', '12345'), Oyuncu(self, 'Ayşe', '12345')
        a.yap('basla')
        self.ilerle(5)
        b.kop()
        self.assertFalse(a.al()['koltuklar'][1]['bagli'])
        a.kop()
        once = json.dumps(m['m'].sakla())
        self.ilerle(300, 5)
        self.assertEqual(once, json.dumps(m['m'].sakla()))     # kimse yokken oyun durur
        a2 = Oyuncu(self, '', '12345', a.jeton)
        self.assertEqual((a2.durum['koltuklar'][0]['ad'], a2.durum['m']['el']), ('Onur', m['m'].eller[M.yeri(m, next(p['id'] for p in m['insan'].values() if p['ad'] == 'Onur'))]))
        for _ in range(3):
            self.ilerle(40)
            a2.yap('buradayim')
        self.assertTrue(next(p for p in m['insan'].values() if p['ad'] == 'Ayşe')['uzak'])

    def test_kalkanin_yerine_bot_ve_yeni_gelen(self):
        m = self.ac('okey')
        a, b = Oyuncu(self, 'Onur', '12345'), Oyuncu(self, 'Ayşe', '12345')
        a.yap('basla')
        a.yap('ayril')
        a.al(), b.al()
        self.assertTrue(a.cikti and b.durum['sahip'])
        self.assertEqual(sum(k['bot'] for k in b.durum['koltuklar']), 3)
        self.assertEqual(a.yap('at', c=1), {'yeniden': True})
        self.ilerle(30)
        c = Oyuncu(self, 'Can', '12345')                       # oyun sürerken botun yerine oturur
        self.assertEqual(len(c.durum['m']['el']), c.durum['m']['adet'][0])
        self.assertIsNone(b.yap('cikar', yer=c.durum['koltuklar'][0]['yer']).get('hata'))
        c.al()
        self.assertTrue(c.cikti)
        self.assertIn('kaldırıldın', Oyuncu(self, 'Can', '12345', c.jeton).cevap['hata'])

    def test_tek_kisilik(self):
        m = self.ac('okey', tek=True)
        a = Oyuncu(self, 'Onur', '12345')
        self.assertIn('tek kişilik', Oyuncu(self, 'Ayşe', '12345').cevap['hata'])
        a.yap('basla')
        while M.oturan(m, m['m'].sira) is None:
            self.ilerle(1, 1)
        self.ilerle(500, 5)
        self.assertIsNone(a.al()['kalan'])                     # süre yok
        self.assertIsNotNone(M.oturan(m, m['m'].sira))

    def test_kayit_ve_yeniden_baslama(self):
        m = self.ac('okey')
        a = Oyuncu(self, 'Onur', '12345')
        a.yap('basla')
        self.ilerle(20)
        with self.app.app_context():
            self.masalar.kaydet(['12345'])
            once = json.dumps(m['m'].sakla())
            self.masalar.hepsi.clear()
            m2 = self.masalar.getir('12345')
        self.assertEqual(once, json.dumps(m2['m'].sakla()))
        a2 = Oyuncu(self, '', '12345', a.jeton)
        self.assertEqual(a2.durum['koltuklar'][0]['ad'], 'Onur')
        for _ in range(12):
            self.ilerle(30)
            a2.yap('buradayim')
        self.assertNotEqual(once, json.dumps(m2['m'].sakla()))

    def test_oyun_ve_yer_degistirme(self):
        m = self.ac('okey')
        a, b, c = [Oyuncu(self, ad, '12345') for ad in ('Onur', 'Ayşe', 'Can')]
        self.assertIn('dolu', b.yap('otur', yer=0)['hata'])
        self.assertEqual(b.yap('otur', yer=3), {'tamam': True})
        a.yap('otur', yer=3)                                   # masayı kuran yer değiştirtebilir
        self.assertEqual(M.koltuk_adi(m, 0), 'Ayşe')
        a.yap('ayar', ad='oyun', deger='pisti')
        self.assertEqual((M.koltuk_sayisi(m), a.al()['oyun'], a.durum['ayar']['kisi']), (4, 'pisti', 4))
        c.yap('ayril')
        self.assertEqual(a.yap('ayar', ad='kisi', deger=2), {'tamam': True})
        self.assertEqual(sorted(k['ad'] for k in a.al()['koltuklar']), ['Ayşe', 'Onur'])
        self.assertEqual(a.yap('basla'), {'tamam': True})

    def test_laf_ikram_ve_bozuk_istek(self):
        m = self.ac()
        a, b = Oyuncu(self, '<b>Onur\n</b>', '12345'), Oyuncu(self, 'Ayşe', '12345')
        self.assertNotIn('<', M.koltuk_adi(m, 0))
        self.assertEqual(a.yap('laf', i=3), {'tamam': True})
        b.al()
        self.assertEqual(b.anlar, [{'t': 'laf', 'k': 1, 'i': 3, 'u': None}])
        self.assertIn('hata', a.yap('laf', i=3))
        for v in ({'t': 'laf', 'i': 99}, {'t': 'laf', 'i': True}, {'t': 'ikram', 'u': 'x'}, {'t': 'cikar', 'yer': 'x'}, {'t': 'otur', 'yer': 9}, {'t': 'ayar'},
                  {'t': 'ayar', 'ad': ['x'], 'deger': 1}, {'t': 'ayar', 'ad': 'kisi', 'deger': True}, {'t': None}, {}, {'t': 'at', 'c': 1}):
            self.assertIn('hata', a.b.emit('hamle', v, namespace=M.ALAN, callback=True), v)
        for v in ('x', None, 5, ['a']):
            self.assertIn('hata', a.b.emit('hamle', v, namespace=M.ALAN, callback=True))
            a.b.emit('katil', v, namespace=M.ALAN, callback=True)


if __name__ == '__main__':
    unittest.main()
