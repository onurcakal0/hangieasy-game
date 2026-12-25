"""Piştinin kuralları ve botu. Ekran, ağ ve süre bilmez; bütün durum JSON'a yazılabilir.

Kart 0-51: renk * 13 + değer - 1 (sinek, karo, kupa, maça). Kurallar Mac sürümündeki Engine.swift ile aynıdır.
"""
import random

VALE = 11
SINEK_IKI, KARO_ON = 1, 13 + 9
HEDEFLER = (51, 101, 151, 201)
ODUL = {'normal': 0, 'pisti': 10, 'vale': 20}
_rastgele = random.SystemRandom()


class Hata(Exception):
    """Kurala aykırı hamle; metni oyuncuya gösterilir."""


def deger(kart):
    return kart % 13 + 1


def puan(kart):
    """As 1, vale 1, sinek ikili 2, karo onlu 3."""
    return {SINEK_IKI: 2, KARO_ON: 3}.get(kart, 1 if deger(kart) in (1, VALE) else 0)


class Pisti:
    ALANLAR = ('kisi', 'hedef', 'toplam', 'el_no', 'baslayan', 'sira', 'deste', 'yer', 'eller', 'alinan', 'pisti', 'vale', 'son_alan', 'gecmis', 'sonuc', 'vurus')

    def __init__(self, kisi=2, hedef=101, baslayan=None):
        self.kisi, self.hedef = kisi, hedef
        self.toplam, self.el_no, self.gecmis, self.sonuc = [0] * kisi, 0, [], None
        self.vurus = [[0, 0] for _ in range(kisi)]      # oyun boyunca vurulan [pişti, valeli pişti]
        self.baslayan = _rastgele.randrange(kisi) if baslayan is None else baslayan
        self._sifirla([])

    def _sifirla(self, deste):
        n = self.kisi
        self.sira, self.deste, self.yer, self.son_alan = self.baslayan, deste, [], None
        self.eller, self.alinan = [[] for _ in range(n)], [[] for _ in range(n)]
        self.pisti, self.vale = [0] * n, [0] * n

    def sakla(self):
        return {a: getattr(self, a) for a in self.ALANLAR}

    @classmethod
    def yukle(cls, veri):
        oyun = cls(veri['kisi'], veri['hedef'], 0)
        for a in cls.ALANLAR:
            setattr(oyun, a, veri[a])
        return oyun

    @property
    def el_bitti(self):
        return not self.deste and not any(self.eller)

    @property
    def kazanan(self):
        """Hedefi geçenlerin en yükseği; tepede eşitlik varsa None, bir el daha oynanır."""
        en = max(self.toplam)
        return self.toplam.index(en) if en >= self.hedef and self.toplam.count(en) == 1 else None

    @property
    def oyun_bitti(self):
        return self.sonuc is not None and self.kazanan is not None

    # --- akış; her fonksiyon masada olanları olay listesi olarak döndürür
    def yeni_el(self, deste=None):
        if self.el_no:
            self.baslayan = (self.baslayan + 1) % self.kisi
        self.el_no += 1
        self.sonuc = None
        if deste is None:
            deste = list(range(52))
            _rastgele.shuffle(deste)
        self._sifirla(list(deste))
        self.yer = [self.deste.pop() for _ in range(4)]        # ilk üçü kapalı durur
        return [{'t': 'el', 'no': self.el_no, 'acik': self.yer[-1]}] + self._dagit()

    def _dagit(self):
        verilen = [[] for _ in range(self.kisi)]
        for _ in range(4):
            for i in range(self.kisi):
                k = (self.baslayan + i) % self.kisi
                verilen[k].append(self.deste.pop())
        for k, kartlar in enumerate(verilen):
            self.eller[k] += kartlar
        return [{'t': 'dagit', 'ilk': self.baslayan, 'eller': verilen}]

    def at(self, k, kart):
        if self.sonuc is not None or k != self.sira:
            raise Hata('Şimdi sırası değil.')
        if kart not in self.eller[k]:
            raise Hata('O kart sende değil.')
        self.eller[k].remove(kart)
        self.sira = (k + 1) % self.kisi
        ust = self.yer[-1] if self.yer else None
        al = None
        if ust is not None and (deger(ust) == deger(kart) or deger(kart) == VALE):
            tam = len(self.yer) == 1 and deger(ust) == deger(kart)
            al = 'normal' if not tam else 'vale' if deger(kart) == VALE else 'pisti'
        self.yer.append(kart)
        olaylar = [{'t': 'at', 'k': k, 'c': kart, 'al': al, 'n': len(self.yer)}]
        if al:
            self.alinan[k] += self.yer
            self.yer, self.son_alan = [], k
            self.pisti[k] += al == 'pisti'
            self.vale[k] += al == 'vale'
            self.vurus[k][0] += al == 'pisti'
            self.vurus[k][1] += al == 'vale'
        if not any(self.eller):
            olaylar += self._dagit() if self.deste else self._bitir()
        return olaylar

    def _bitir(self):
        artan = len(self.yer)
        if self.son_alan is not None:
            self.alinan[self.son_alan] += self.yer
        self.yer = []
        adet = [len(a) for a in self.alinan]
        en = max(adet)
        puanlar = []
        for k, kartlar in enumerate(self.alinan):
            p = {'as': sum(deger(c) == 1 for c in kartlar), 'vale': sum(deger(c) == VALE for c in kartlar), 'sinek': SINEK_IKI in kartlar,
                 'karo': KARO_ON in kartlar, 'pisti': self.pisti[k], 'vpisti': self.vale[k], 'kart': adet[k],
                 'cok': en > 0 and adet[k] == en and adet.count(en) == 1}      # eşitlikte +3 kimseye yazılmaz
            p['toplam'] = sum(map(puan, kartlar)) + 10 * p['pisti'] + 20 * p['vpisti'] + 3 * p['cok']
            puanlar.append(p)
        self.toplam = [t + p['toplam'] for t, p in zip(self.toplam, puanlar)]
        self.gecmis.append([p['toplam'] for p in puanlar])
        self.sonuc = puanlar
        return [{'t': 'elsonu', 'k': self.son_alan, 'artan': artan}]

    def oyna(self, k, tur, veri):
        if tur != 'at' or type(veri.get('c')) is not int:
            raise Hata('Olmadı.')
        return self.at(k, veri['c'])

    # --- bot
    def bot_oyna(self, k):
        return self.at(k, bot_sec(self.eller[k], self.yer[-1] if self.yer else None, len(self.yer), _rastgele))

    # --- oyuncunun görebildiği
    def gorunum(self, k):
        n = self.kisi
        don = lambda dizi: [dizi[(k + i) % n] for i in range(n)]
        suruyor = self.sonuc is None
        return {
            'hedef': self.hedef, 'el_no': self.el_no, 'sira': (self.sira - k) % n if suruyor else None, 'deste': len(self.deste),
            'yer': [None] * min(3, len(self.yer)) + self.yer[3:] if self._kapali() else self.yer, 'el': self.eller[k],
            'adet': [len(e) for e in don(self.eller)], 'alinan': [len(a) for a in don(self.alinan)],
            'simdi': [10 * p + 20 * v for p, v in zip(don(self.pisti), don(self.vale))] if suruyor else None,
            'toplam': don(self.toplam), 'gecmis': [don(g) for g in self.gecmis], 'sonuc': None if suruyor else don(self.sonuc),
            'bahsis': self.vurus[k], 'kazanan': [(self.kazanan - k) % n] if self.oyun_bitti else []}

    def _kapali(self):
        """El başında yere kapalı konan üç kart hâlâ yerde mi (kimse almadıysa oradadır)."""
        return self.son_alan is None

    def kisisel(self, olay, k):
        """Olayın bu oyuncuya gidecek hâli: koltuklar ona göre döner, başkasının kartı gitmez."""
        o = dict(olay)
        for alan in ('k', 'ilk'):
            if o.get(alan) is not None:
                o[alan] = (o[alan] - k) % self.kisi
        if 'eller' in o:
            o['el'] = o.pop('eller')[k]
        return o

    @staticmethod
    def sure(olay):
        """Olayın ekranda süreceği zaman (sn); sıradaki hamle bunu bekler."""
        if olay['t'] == 'at':
            return {None: .35, 'normal': 1.5, 'pisti': 2.9, 'vale': 3.1}[olay['al']]
        return {'el': 3.0, 'dagit': .4 + .085 * 4 * len(olay.get('eller', ())), 'elsonu': 1.4}[olay['t']]

    def bot_bekle(self, k):
        return random.uniform(.65, 1.2)


def bot_sec(el, ust, yerdeki, rng):
    """Bot yalnızca kendi elini, yerdeki açık kartı ve yerdeki kart sayısını bilir."""
    if ust is not None:
        esler = [c for c in el if deger(c) == deger(ust)]
        if esler:
            return max(esler, key=puan)
        vale = next((c for c in el if deger(c) == VALE), None)
        if vale is not None:
            istek = (.85 if yerdeki >= 4 else (.05, .05, .25, .5)[yerdeki]) + (.35 if puan(ust) else 0)
            if rng.random() < istek:
                return vale

    def bedel(c):
        b = rng.random()
        if deger(c) == VALE:
            return b + 100
        esi = sum(deger(x) == deger(c) for x in el) - 1       # eşi bendeyse rakibin tutturması zor
        return b + puan(c) * 2.5 * (1 + .1 * yerdeki) - esi * (1.2 if yerdeki else 2)
    return min(el, key=bedel)
