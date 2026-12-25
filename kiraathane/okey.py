"""101 Okey'in kuralları, el çözücüsü ve botu. Ekran, ağ ve süre bilmez; bütün durum JSON'a yazılabilir.

Taş 0-105: 0-103 renkli (yüz = taş // 2, yani renk * 13 + sayı - 1), 104-105 sahte okey.
Per: (tür, taşlar, sayılar); tür 'seri', 'grup' ya da 'cift'. Kurallar Mac sürümündeki OkeyEngine.swift ile aynıdır.
"""
import random
from functools import lru_cache

from .pisti import Hata

EL_SECENEK = (3, 5, 7, 9, 11)
BARAJ, CIFT_BARAJ, CEZA, ACMADI = 101, 5, 101, 202
_rastgele = random.SystemRandom()


def yuz(tas, okey):
    """Taşın gerçek yüzü; sahte okey, okey taşının yerine geçer."""
    return okey if tas >= 104 else tas // 2


def okey_mi(tas, okey):
    return tas < 104 and tas // 2 == okey


def sayi(tas, okey):
    return yuz(tas, okey) % 13 + 1


# ---------------------------------------------------------------------- perler
def _sirali_seri(taslar, okey):
    """Taşlar verildikleri sırada seri mi? 13'ten sonra 1 gelmez."""
    i0 = next((i for i, t in enumerate(taslar) if not okey_mi(t, okey)), None)
    if i0 is None:
        return None
    renk, ilk = yuz(taslar[i0], okey) // 13, sayi(taslar[i0], okey) - i0
    if ilk < 1 or ilk + len(taslar) - 1 > 13:
        return None
    if any(not okey_mi(t, okey) and yuz(t, okey) != renk * 13 + ilk + i - 1 for i, t in enumerate(taslar)):
        return None
    return ('seri', tuple(taslar), tuple(range(ilk, ilk + len(taslar))))


def _karisik_seri(taslar, okey):
    """Karışık verilen taşları sıralar; okeyler önce boşlukları, sonra üst ucu, sonra alt ucu doldurur."""
    joker = [t for t in taslar if okey_mi(t, okey)]
    dogal = sorted((t for t in taslar if not okey_mi(t, okey)), key=lambda t: sayi(t, okey))
    if not dogal:
        return None
    ilk, sira = sayi(dogal[0], okey), [dogal[0]]
    for t in dogal[1:]:
        while ilk + len(sira) < sayi(t, okey) and joker:
            sira.append(joker.pop())
        if ilk + len(sira) != sayi(t, okey):
            return None
        sira.append(t)
    while joker:
        if ilk + len(sira) <= 13:
            sira.append(joker.pop())
        else:
            sira.insert(0, joker.pop())
    return _sirali_seri(sira, okey)


def _grup(taslar, okey):
    yuzler = [yuz(t, okey) for t in taslar if not okey_mi(t, okey)]
    if len(taslar) not in (3, 4) or not yuzler or len({y % 13 for y in yuzler}) > 1 or len(set(yuzler)) != len(yuzler):
        return None
    return ('grup', tuple(taslar), (yuzler[0] % 13 + 1,) * len(taslar))


def seri(taslar, okey):
    """Seri ya da grup. Birden çok yorum varsa puanı yüksek olan seçilir."""
    if len(taslar) < 3:
        return None
    adaylar = [p for p in (_sirali_seri(taslar, okey) or _karisik_seri(taslar, okey), _grup(taslar, okey)) if p]
    return max(adaylar, key=puani) if adaylar else None


def cift(taslar, okey):
    if len(taslar) != 2:
        return None
    yuzler = {yuz(t, okey) for t in taslar if not okey_mi(t, okey)}
    if len(yuzler) > 1:
        return None
    n = (yuzler.pop() if yuzler else okey) % 13 + 1
    return ('cift', tuple(taslar), (n, n))


def puani(per):
    return sum(per[2])


def ekle(per, tas, okey):
    """Yerdeki pere bir taş işler; uymuyorsa None. Çifte taş işlenmez."""
    tur, taslar, sayilar = per
    if tur == 'cift':
        return None
    if tur == 'grup':
        return _grup(tuple(taslar) + (tas,), okey) if len(taslar) < 4 else None
    renk = next((yuz(t, okey) // 13 for t in taslar if not okey_mi(t, okey)), None)
    if renk is None:
        return None
    joker, y = okey_mi(tas, okey), yuz(tas, okey)
    if sayilar[-1] < 13 and (joker or y == renk * 13 + sayilar[-1]):
        return ('seri', tuple(taslar) + (tas,), tuple(sayilar) + (sayilar[-1] + 1,))
    if sayilar[0] > 1 and (joker or y == renk * 13 + sayilar[0] - 2):
        return ('seri', (tas,) + tuple(taslar), (sayilar[0] - 1,) + tuple(sayilar))
    return None


def hedef_per(tas, yerdeki, okey):
    """Taşın işlenebileceği ilk perin sırası."""
    return next((i for i, p in enumerate(yerdeki) if ekle(p, tas, okey)), None)


# ---------------------------------------------------------------------- elden per çıkarma
def _dizi(uzunluk, ilk, renk):
    return tuple(renk * 13 + ilk - 1 + i for i in range(uzunluk))


_SERILER = [('seri', _dizi(u, i, r), tuple(range(i, i + u))) for r in range(4) for u in (3, 4, 5) for i in range(1, 15 - u)]
_GRUPLAR = [('grup', tuple(r * 13 + n - 1 for r in range(4) if r != haric), (n,) * (4 if haric is None else 3))
            for n in range(1, 14) for haric in (None, 0, 1, 2, 3)]


@lru_cache(maxsize=2048)
def _coz(el, okey, gerekli, kapsam):
    """Taşları çakışmayan en iyi per kümesi (tam arama). 3-5'lik seriler yeter; uzunlar bunların birleşimidir."""
    dogal, joker = [t for t in el if not okey_mi(t, okey)], [t for t in el if okey_mi(t, okey)]
    taslar = dogal + joker                      # okeyler sonda: her adayın en düşük biti gerçek taştır
    yerler = {}
    for i, t in enumerate(dogal):
        yerler.setdefault(yuz(t, okey), []).append(i)
    ilk_joker, joker_sayisi = len(dogal), len(joker)
    adaylar = [[] for _ in taslar]
    for tur, istenen, sayilar in _SERILER + _GRUPLAR:
        eksik = sum(y not in yerler for y in istenen)
        if eksik > joker_sayisi or eksik == len(istenen):
            continue
        secim, j = [()], ilk_joker
        for y in istenen:
            if y in yerler:
                secim = [s + (i,) for s in secim for i in yerler[y]]
            else:
                secim, j = [s + (j,) for s in secim], j + 1
        taban = sum(sayilar) * 10 - eksik + (10_000 * len(istenen) if kapsam else 0)       # eşitlikte az okey harcayan kazanır
        for s in secim:
            maske = 0
            for i in s:
                maske |= 1 << i
            p = taban + (1_000_000 if gerekli is not None and any(taslar[i] == gerekli for i in s) else 0)
            adaylar[(maske & -maske).bit_length() - 1].append((maske, p, (tur, s, sayilar)))

    bilinen = {0: (0, None)}

    def en_iyi(maske):
        if maske in bilinen:
            return bilinen[maske][0]
        en, secilen = en_iyi(maske & (maske - 1)), None
        for aday in adaylar[(maske & -maske).bit_length() - 1]:
            if not aday[0] & ~maske:
                p = aday[1] + en_iyi(maske & ~aday[0])
                if p > en:
                    en, secilen = p, aday
        bilinen[maske] = (en, secilen)
        return en

    maske = (1 << len(taslar)) - 1
    en_iyi(maske)
    perler = []
    while maske:
        aday = bilinen[maske][1]
        if aday:
            tur, s, sayilar = aday[2]
            perler.append((tur, tuple(taslar[i] for i in s), sayilar))
            maske &= ~aday[0]
        else:
            maske &= maske - 1
    return tuple(perler)


def en_iyi_seriler(el, okey, gerekli=None, kapsam=False):
    return list(_coz(tuple(sorted(el)), okey, gerekli, kapsam))


def en_iyi_ciftler(el, okey, gerekli=None):
    """Eşler ve okeyle tamamlanan çiftler; okeyler en yüksek tek taşlara verilir."""
    joker = [t for t in el if okey_mi(t, okey)]
    kume = {}
    for t in sorted(t for t in el if not okey_mi(t, okey)):
        kume.setdefault(yuz(t, okey), []).append(t)
    ciftler, tekler = [], []
    for esler in kume.values():
        while len(esler) >= 2:
            ciftler.append((esler.pop(0), esler.pop(0)))
        tekler += esler
    tekler.sort(key=lambda t: (t != gerekli, -sayi(t, okey), -t))
    while joker and tekler:
        ciftler.append((tekler.pop(0), joker.pop()))
    if len(joker) == 2:
        ciftler.append(tuple(joker))
    return sorted((cift(c, okey) for c in ciftler), key=lambda p: (-puani(p), -p[1][0]))


# ---------------------------------------------------------------------- oyun
class Okey:
    ALANLAR = ('el_sayisi', 'esli', 'yardim', 'katlama', 'toplam', 'el_no', 'baslayan', 'sira', 'evre', 'deste', 'gosterge', 'eller', 'atilan', 'yer',
               'actigi', 'baraj', 'cift_baraj', 'alinan', 'biten', 'okeyle', 'elden', 'ceza', 'bu_tur_acti', 'geri_koydu', 'gecmis', 'sonuc')
    kisi = 4

    def __init__(self, el_sayisi=5, esli=False, yardim=True, katlama=False, baslayan=None):
        self.el_sayisi, self.esli, self.yardim, self.katlama = el_sayisi, esli, yardim, katlama
        self.toplam, self.el_no, self.gecmis = [0] * 4, 0, []
        self.baslayan = _rastgele.randrange(4) if baslayan is None else baslayan
        self._sifirla([])

    def _sifirla(self, deste):
        self.sira, self.evre, self.deste, self.gosterge = self.baslayan, 'bitti', deste, 0       # evre: 'cek', 'oyna', 'bitti'
        self.eller, self.atilan, self.yer = [[] for _ in range(4)], [[] for _ in range(4)], []     # yer: [sahip, tür, taşlar, sayılar]
        self.actigi, self.baraj, self.cift_baraj = [None] * 4, BARAJ, CIFT_BARAJ
        self.alinan = self.biten = self.sonuc = None
        self.okeyle = self.elden = self.bu_tur_acti = self.geri_koydu = False
        self.ceza = [0] * 4

    def sakla(self):
        return {a: getattr(self, a) for a in self.ALANLAR}

    @classmethod
    def yukle(cls, veri):
        oyun = cls(baslayan=0)
        for a in cls.ALANLAR:
            setattr(oyun, a, veri[a])
        return oyun

    @property
    def okey(self):
        """Göstergenin bir üstü; 13'ün üstü 1'dir."""
        y = self.gosterge // 2
        return y // 13 * 13 + (y % 13 + 1) % 13

    @property
    def perler(self):
        return [(t, tuple(taslar), tuple(sayilar)) for _, t, taslar, sayilar in self.yer]

    @property
    def el_bitti(self):
        return self.evre == 'bitti'

    @property
    def oyun_bitti(self):
        return self.sonuc is not None and self.el_no >= self.el_sayisi

    @property
    def taraflar(self):
        return [[0, 2], [1, 3]] if self.esli else [[0], [1], [2], [3]]

    @property
    def onde(self):
        """En az cezalı taraf(lar)ın oyuncuları; eşitlikte birden çok taraf."""
        t = [sum(self.toplam[k] for k in s) for s in self.taraflar]
        return [s for s, x in zip(self.taraflar, t) if x == min(t)]

    # --- akış
    def yeni_el(self, taslar=None):
        if self.el_no:
            self.baslayan = (self.baslayan + 1) % 4
        self.el_no += 1
        if taslar is None:
            taslar = list(range(106))
            _rastgele.shuffle(taslar)
        self._sifirla(list(taslar))
        # Sahte okey gösterge olamaz; üstteki ilk renkli taş gösterge olur.
        self.gosterge = self.deste.pop(max(i for i, t in enumerate(self.deste) if t < 104))
        for i in range(85):
            self.eller[(self.baslayan + i) % 4].append(self.deste.pop())
        self.evre = 'oyna'      # başlayan 22 taşla oturur, çekmeden atar
        return [{'t': 'el', 'no': self.el_no, 'ilk': self.baslayan, 'gosterge': self.gosterge, 'eller': [list(e) for e in self.eller]}]

    def _denetle(self, k, evre):
        if k != self.sira or self.evre != evre:
            raise Hata('Şimdi sırası değil.')

    def ortadan_cek(self, k):
        self._denetle(k, 'cek')
        if not self.deste:
            raise Hata('Ortada taş kalmadı.')
        tas = self.deste.pop()
        self.eller[k].append(tas)
        self.evre = 'oyna'
        return [{'t': 'cek', 'k': k, 'gizli': tas}]

    def yandan_al(self, k):
        self._denetle(k, 'cek')
        yan = self.atilan[(k + 3) % 4]
        if self.geri_koydu or not yan:
            raise Hata('Yanda alacak taş yok.')
        self.alinan = yan.pop()
        self.eller[k].append(self.alinan)
        self.evre = 'oyna'
        return [{'t': 'al', 'k': k, 'c': self.alinan}]

    def geri_koy(self, k):
        """Yandan alınan taş kullanılamadı: yerine döner, 101 ceza yazılır, oyuncu ortadan çeker."""
        self._denetle(k, 'oyna')
        if self.alinan is None:
            raise Hata('Şimdi sırası değil.')
        tas, self.alinan = self.alinan, None
        self.eller[k].remove(tas)
        self.atilan[(k + 3) % 4].append(tas)
        self.geri_koydu, self.evre = True, 'cek'
        self.ceza[k] += CEZA
        return [{'t': 'geri', 'k': k, 'c': tas}]

    def ac(self, k, gruplar):
        """Eli açar ya da açılmış ele yeni perler ekler. Perler burada yeniden doğrulanır."""
        self._denetle(k, 'oyna')
        if not gruplar:
            raise Hata('Istakada açacak bir şey yok.')
        okey = self.okey
        tur = 'cift' if len(gruplar[0]) == 2 else 'seri'
        perler = [(cift if tur == 'cift' else seri)(g, okey) for g in gruplar]
        if not all(perler):
            raise Hata('Istakada açacak bir şey yok.')
        kullanilan = [t for p in perler for t in p[1]]
        if len(set(kullanilan)) != len(kullanilan) or not set(kullanilan) <= set(self.eller[k]):
            raise Hata('O taş sende değil.')
        toplam = len(perler) if tur == 'cift' else sum(map(puani, perler))
        ilk = self.actigi[k] is None
        if not ilk and self.actigi[k] != tur:
            raise Hata('Seriden açan seri, çiftten açan çift indirir.')
        if ilk:
            if tur == 'seri' and toplam < self.baraj:
                raise Hata('Olmadı, baraj %d. Perlerin tutmuyor.' % self.baraj)
            if tur == 'cift' and toplam < self.cift_baraj:
                raise Hata('Çifte gidiyorsan en az %d çift lazım.' % self.cift_baraj)
            if self.alinan is not None and self.alinan not in kullanilan:
                raise Hata('Yandan aldığını ya kullan ya geri koy.')
        if len(self.eller[k]) <= len(kullanilan):
            raise Hata('Hepsini indirme, atacak bir taş kalsın.')
        if ilk:
            self.actigi[k], self.bu_tur_acti = tur, True
            if self.katlama and tur == 'seri':
                self.baraj = toplam + 1
            elif self.katlama:
                self.cift_baraj = toplam + 1
        self.eller[k] = [t for t in self.eller[k] if t not in kullanilan]
        if self.alinan in kullanilan:
            self.alinan = None
        self.yer += [[k, p[0], list(p[1]), list(p[2])] for p in perler]
        return [{'t': 'ac', 'k': k, 'perler': [list(p[1]) for p in perler], 'tur': tur, 'deger': toplam if ilk else None}]

    def isle(self, k, tas, per):
        self._denetle(k, 'oyna')
        if self.actigi[k] is None:
            raise Hata('Önce elini aç, sonra işlersin.')
        if tas not in self.eller[k]:
            raise Hata('O taş sende değil.')
        yeni = ekle(self.perler[per], tas, self.okey) if 0 <= per < len(self.yer) else None
        if not yeni:
            raise Hata('O taş oraya gitmez.')
        if len(self.eller[k]) < 2:
            raise Hata('Hepsini indirme, atacak bir taş kalsın.')
        self.yer[per][1:] = [yeni[0], list(yeni[1]), list(yeni[2])]
        self.eller[k].remove(tas)
        if self.alinan == tas:
            self.alinan = None
        return [{'t': 'isle', 'k': k, 'c': tas, 'per': per}]

    def islek(self, tas):
        """Masadaki bir perin ucuna eklenebilen taş. Okey her yere uyduğu için burada sayılmaz."""
        return not okey_mi(tas, self.okey) and hedef_per(tas, self.perler, self.okey) is not None

    def at(self, k, tas):
        self._denetle(k, 'oyna')
        if self.alinan is not None:
            raise Hata('Yandan aldığını ya kullan ya geri koy.')
        if tas not in self.eller[k]:
            raise Hata('O taş sende değil.')
        self.eller[k].remove(tas)
        self.atilan[k].append(tas)
        olay = {'t': 'at', 'k': k, 'c': tas, 'ceza': None}
        if not self.eller[k]:
            self.biten, self.okeyle, self.elden = k, okey_mi(tas, self.okey), self.bu_tur_acti
            return [olay, {'t': 'bitti', 'k': k, 'okeyle': self.okeyle, 'elden': self.elden, 'cift': self.actigi[k] == 'cift'}] + self._bitir()
        if okey_mi(tas, self.okey) or self.islek(tas):
            self.ceza[k] += CEZA
            olay['ceza'] = 'okey' if okey_mi(tas, self.okey) else 'islek'
        if not self.deste:
            return [olay, {'t': 'tukendi'}] + self._bitir()
        self.sira, self.evre = (k + 1) % 4, 'cek'
        self.bu_tur_acti = self.geri_koydu = False
        return [olay]

    def _bitir(self):
        """Bitiren -101 alır; elden, okeyle ve çiftten bitiş ayrı ayrı ikiye katlar. Açmayan 202, açan elinde kalanı
        (çift açmışsa iki katı) yer; elden ve okeyle bitiş bunu da katlar. Eldeki okey ve anlık cezalar katlanmaz."""
        self.evre = 'bitti'
        okey, kat = self.okey, (2 if self.elden else 1) * (2 if self.okeyle else 1)
        self.sonuc = []
        for k in range(4):
            cifti = 2 if self.actigi[k] == 'cift' else 1
            if k == self.biten:
                s = {'biten': True, 'acti': True, 'taban': -CEZA * kat * cifti, 'okey': 0}
            else:
                kalan = sum(sayi(t, okey) for t in self.eller[k] if not okey_mi(t, okey))
                s = {'biten': False, 'acti': self.actigi[k] is not None, 'taban': (kalan * cifti if self.actigi[k] else ACMADI) * kat,
                     'okey': CEZA * sum(okey_mi(t, okey) for t in self.eller[k])}
            s.update(ceza=self.ceza[k], cift=cifti == 2)
            s['toplam'] = s['taban'] + s['okey'] + s['ceza']
            self.sonuc.append(s)
        self.toplam = [t + s['toplam'] for t, s in zip(self.toplam, self.sonuc)]
        self.gecmis.append([s['toplam'] for s in self.sonuc])
        return [{'t': 'elsonu'}]

    def oyna(self, k, tur, v):
        """Oyuncunun hamlesi. Yardımlı oyunda cezalı hamle önce uyarı döndürür; `emin` ile tekrarlanınca yapılır."""
        uyar = self.yardim and not v.get('emin') and k == self.sira
        if tur == 'cek':
            return self.ortadan_cek(k)
        if tur == 'al':
            if uyar and self.evre == 'cek' and not self.geri_koydu and self.atilan[(k + 3) % 4] and not self.bot_alir(k):
                raise Uyari('Bu taşla açamazsın, geri koyarsan 101 yersin. Yine de alacaksan bir daha dokun.')
            return self.yandan_al(k)
        if tur == 'geri':
            return self.geri_koy(k)
        if tur == 'ac':
            g = v.get('perler')
            if not isinstance(g, list) or len(g) > 11 or not all(isinstance(x, list) and 2 <= len(x) <= 13 and all(type(t) is int for t in x) for x in g):
                raise Hata('Istakada açacak bir şey yok.')
            return self.ac(k, g)
        if tur == 'isle' and type(v.get('c')) is int and type(v.get('per')) is int:
            return self.isle(k, v['c'], v['per'])
        if tur == 'at' and type(v.get('c')) is int:
            tas = v['c']
            if uyar and self.evre == 'oyna' and self.alinan is None and tas in self.eller[k] and len(self.eller[k]) > 1:
                if okey_mi(tas, self.okey):
                    raise Uyari('Okey atıyorsun, 101 yersin. Eminsen bir daha at.')
                if self.islek(tas):
                    raise Uyari('Bu taş işlek, 101 yersin. Eminsen bir daha at.')
            return self.at(k, tas)
        raise Hata('Olmadı.')

    # --- bot: kendi taşlarından ve masadaki açık bilgilerden başka bir şey kullanmaz
    def bot_alir(self, k):
        """Yandaki taşı ancak hemen kullanabilecekse alır; aksi 101 cezadır."""
        yan = self.atilan[(k + 3) % 4]
        if not yan or self.geri_koydu:
            return False
        if self.actigi[k] and hedef_per(yan[-1], self.perler, self.okey) is not None:
            return True
        return any(yan[-1] in p[1] for p in self._acma_plani(k, self.eller[k] + [yan[-1]], yan[-1]))

    def bot_oyna(self, k):
        """Botun sıradaki tek adımı; masa değiştiği için her adımda yeniden düşünür."""
        if self.evre == 'cek':
            return self.yandan_al(k) if self.bot_alir(k) else self.ortadan_cek(k)
        el, okey = self.eller[k], self.okey
        adim = self._bitirme(k)
        if adim:
            return adim
        plan = self._acma_plani(k, el, self.alinan)
        # Yandan alınan taş yeni bir pere girecekse o per, taşları işlemeye harcanmadan önce indirilir.
        if self.alinan is not None and hedef_per(self.alinan, self.perler, okey) is None and plan:
            return self.ac(k, [list(p[1]) for p in plan])
        if self.actigi[k] and len(el) > 1:
            sirali = ([self.alinan] if self.alinan is not None else []) + sorted((t for t in el if not okey_mi(t, okey)), key=lambda t: -sayi(t, okey))
            for t in sirali:
                per = hedef_per(t, self.perler, okey)
                if per is not None:
                    return self.isle(k, t, per)
        if plan:
            return self.ac(k, [list(p[1]) for p in plan])
        if self.alinan is not None:         # süresi dolan oyuncunun yerine oynarken: kullanılamayan taş geri konur
            return self.geri_koy(k)
        return self.at(k, self._atilacak(k))

    def _yeter(self, k, perler, tur, gerekli):
        if self.actigi[k]:
            return bool(perler) and self.actigi[k] == tur
        if gerekli is not None and not any(gerekli in p[1] for p in perler):
            return False
        return sum(map(puani, perler)) >= self.baraj if tur == 'seri' else len(perler) >= self.cift_baraj

    def _acma_plani(self, k, el, gerekli):
        for tur, bul in (('seri', en_iyi_seriler), ('cift', en_iyi_ciftler)):
            if self.actigi[k] in (None, tur):
                perler = self._bir_tas_birak(k, bul(el, self.okey, gerekli), el, tur, gerekli)
                if perler:
                    return perler
        return []

    def _bir_tas_birak(self, k, perler, el, tur, gerekli):
        """Atacak taş kalmıyorsa uzun bir perden uç taşı, olmazsa bir peri elde tutar."""
        if not self._yeter(k, perler, tur, gerekli):
            return None
        if sum(len(p[1]) for p in perler) < len(el):
            return perler
        for i, p in enumerate(perler):
            if len(p[1]) > 3:
                for kisa in (seri(p[1][1:], self.okey), seri(p[1][:-1], self.okey)):
                    deneme = perler[:i] + [kisa] + perler[i + 1:]
                    if kisa and self._yeter(k, deneme, tur, gerekli):
                        return deneme
        for i in sorted(range(len(perler)), key=lambda i: puani(perler[i])):
            deneme = perler[:i] + perler[i + 1:]
            if gerekli not in perler[i][1] and self._yeter(k, deneme, tur, gerekli):
                return deneme
        return None

    def _bitirme(self, k):
        """Bu tur bitebiliyorsa ilk adım. Son taş olarak önce okey denenir (okey vurma)."""
        el, okey = self.eller[k], self.okey
        if len(el) == 1:
            return self.at(k, el[0]) if self.alinan is None else None
        # Pahalı aramaya girmeden: perlere ve masaya sığabilecek taş sayısı yetmiyorsa bitemez.
        kapanan = max(sum(len(p[1]) for p in en_iyi_seriler(el, okey, kapsam=True)), 2 * len(en_iyi_ciftler(el, okey)))
        if kapanan + self._masaya_sigan(el) < len(el) - 1:
            return None
        sonlar = [t for t in el if okey_mi(t, okey)][:1] + sorted((t for t in el if not okey_mi(t, okey) and t != self.alinan), key=lambda t: -sayi(t, okey))
        denenen = set()
        for son in sonlar:
            y = -1 if okey_mi(son, okey) else yuz(son, okey)
            if y in denenen:
                continue
            denenen.add(y)
            adim = self._bosalt(k, [t for t in el if t != son])
            if adim:
                return adim
        return None

    def _masaya_sigan(self, el):
        """Yerdeki perlere zincirleme işlenebilecek taş sayısının üst sınırı."""
        okey = self.okey
        joker = sum(okey_mi(t, okey) for t in el)
        yuzler = {yuz(t, okey) for t in el if not okey_mi(t, okey)}
        girer = set()
        for tur, taslar, sayilar in self.perler:
            if tur == 'seri':
                renk = next((yuz(t, okey) // 13 for t in taslar if not okey_mi(t, okey)), None)
                for adim, n in ((1, sayilar[-1] + 1), (-1, sayilar[0] - 1)):
                    bos = joker
                    while 1 <= n <= 13 and renk is not None:
                        y = renk * 13 + n - 1
                        if y not in yuzler:
                            if not bos:
                                break
                            bos -= 1
                        girer.add(y)
                        n += adim
            elif tur == 'grup' and len(taslar) < 4:
                girer |= {r * 13 + sayilar[0] - 1 for r in range(4)}
        return sum(okey_mi(t, okey) or yuz(t, okey) in girer for t in el) if self.yer else 0

    def _bosalt(self, k, taslar):
        """Taşların hepsi bu tur masaya inebiliyorsa ilk adımı yapar."""
        okey, yerdeki = self.okey, self.perler
        for tur, bul in (('seri', lambda e: en_iyi_seriler(e, okey, kapsam=True)), ('cift', lambda e: en_iyi_ciftler(e, okey))):
            if self.actigi[k] not in (None, tur):
                continue
            perler = bul(taslar)
            kalan = [t for t in taslar if not any(t in p[1] for p in perler)]
            if perler and self._yeter(k, perler, tur, self.alinan) and _isle_bitir(kalan, yerdeki + perler, okey)[1] == []:
                return self.ac(k, [list(p[1]) for p in perler])
            if self.actigi[k]:
                sira, kalan = _isle_bitir(taslar, yerdeki, okey)
                if sira and not [t for t in kalan if not any(t in p[1] for p in bul(kalan))]:
                    return self.isle(k, *sira[0])
        return None

    def _atilacak(self, k):
        """İşlek olmayan en gereksiz taş. Yalnızca işlek kaldıysa mecburen onu atar; okeyi en sona bırakır."""
        el, okey, perler = self.eller[k], self.okey, self.perler
        dogal = [t for t in el if not okey_mi(t, okey)]
        if not dogal:
            return el[0]
        serbest = [t for t in dogal if hedef_per(t, perler, okey) is None] or dogal
        seriler, ciftler = en_iyi_seriler(el, okey), en_iyi_ciftler(el, okey)
        perde, ciftte = {t for p in seriler for t in p[1]}, {t for p in ciftler for t in p[1]}
        cifte = self.actigi[k] == 'cift' or (self.actigi[k] is None and len(ciftler) >= 4 and sum(map(puani, seriler)) < 60)
        gorulen = [yuz(t, okey) for a in self.atilan for t in a] + [yuz(t, okey) for p in perler for t in p[1]]

        def degeri(t):
            y, d = yuz(t, okey), _rastgele.random() * .8
            if cifte:
                d += 40 * (t in ciftte) - 6 * gorulen.count(y)
            else:
                d += 40 * (t in perde)
                for x in dogal:
                    if x != t:
                        o = yuz(x, okey)
                        if o // 13 == y // 13:
                            d += {1: 3, 2: 2}.get(abs(o - y), 0)
                        elif o % 13 == y % 13:
                            d += 2.5
            return d + (y % 13 + 1) * (.22 if self.actigi[k] is None else -1)      # açmış oyuncu büyük taştan kurtulur
        return min(serbest, key=degeri)

    # --- oyuncunun görebildiği
    def gorunum(self, k):
        don = lambda dizi: [dizi[(k + i) % 4] for i in range(4)]
        bitti = self.sonuc is not None
        taraf = [[(o - k) % 4 for o in t] for t in self.taraflar]
        sirala = lambda dizi: sorted(dizi, key=min)
        return {
            'el_sayisi': self.el_sayisi, 'esli': self.esli, 'yardim': self.yardim, 'katlama': self.katlama, 'el_no': self.el_no,
            'sira': None if self.el_bitti else (self.sira - k) % 4, 'evre': self.evre, 'deste': len(self.deste), 'gosterge': self.gosterge,
            'el': self.eller[k], 'adet': [len(e) for e in don(self.eller)], 'atilan': don(self.atilan),
            'yer': [[(s - k) % 4, t, a, b] for s, t, a, b in self.yer], 'actigi': don(self.actigi), 'baraj': self.baraj, 'cift_baraj': self.cift_baraj,
            'alinan': self.alinan if k == self.sira else None, 'geri_koydu': self.geri_koydu and k == self.sira, 'ceza': don(self.ceza),
            'toplam': don(self.toplam), 'gecmis': [don(g) for g in self.gecmis], 'sonuc': don(self.sonuc) if bitti else None,
            'taraflar': sirala(sorted(t) for t in taraf), 'biten': None if self.biten is None else (self.biten - k) % 4, 'elden': self.elden, 'okeyle': self.okeyle,
            'onde': sirala(sorted((o - k) % 4 for o in t) for t in self.onde) if self.oyun_bitti else []}

    def kisisel(self, olay, k):
        """Olayın bu oyuncuya gidecek hâli: koltuklar ona göre döner, ortadan çekilen taşı yalnızca çeken görür."""
        o = dict(olay)
        for alan in ('k', 'ilk'):
            if alan in o:
                o[alan] = (o[alan] - k) % 4
        if 'eller' in o:
            o['el'] = o.pop('eller')[k]
        if 'gizli' in o:
            tas = o.pop('gizli')
            if olay['k'] == k:
                o['c'] = tas
        return o

    @staticmethod
    def sure(olay):
        """Olayın ekranda süreceği zaman (sn); sıradaki hamle bunu bekler."""
        if olay['t'] == 'ac':
            return .5 * len(olay['perler'])
        return {'el': 5.0, 'at': .45, 'bitti': 2.6, 'tukendi': 1.2, 'elsonu': .2}.get(olay['t'], .3)

    def bot_bekle(self, k):
        """Gerçek bir rakip gibi: çekerken kısa, elini toparlarken uzun düşünür."""
        if self.evre == 'cek':
            return random.uniform(.9, 1.9)
        if self.actigi[k] is None and not self.bu_tur_acti:
            return random.uniform(1.6, 3.6)
        return random.uniform(.8, 1.7)


class Uyari(Hata):
    """Yapılabilen ama cezası olan hamle; oyuncu tekrar ederse yapılır."""


def _isle_bitir(taslar, perler, okey):
    """Taşları perlere sırayla işler. Döner: ([(taş, per sırası)], işlenemeyenler)"""
    masa, kalan, sira = list(perler), list(taslar), []
    suruyor = True
    while suruyor:
        suruyor = False
        for t in kalan:
            per = hedef_per(t, masa, okey)
            if per is not None:
                masa[per] = ekle(masa[per], t, okey)
                kalan.remove(t)
                sira.append((t, per))
                suruyor = True
                break
    return sira, kalan
