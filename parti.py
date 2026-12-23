"""Parti Oyunları: herkesin kendi telefonundan oynadığı masa oyunları.

    /parti-oyunlari                 vitrin
    /tombala, /isim-sehir-hayvan…   oyunların tanıtım ve masa kurma sayfaları
    /parti/<kod>                    masa (Socket.IO, namespace '/parti')

Bir masa (oda) düz bir sözlüktür: bellekte yaşar, değiştikçe parti_odasi tablosuna yazılır; site yeniden
başlarsa oyun kaldığı yerden sürer. Kurallar yalnızca sunucudadır. Her oyuncuya kendi görebileceği hâl
yollanır: kendi kimliğini (Ben Kimim?) ya da yasaklı kartı görmemesi gereken kimseye o bilgi gitmez.

Her oyun üç fonksiyondur:   basla(oda)   hamle(oda, oyuncu, tur, veri)   sure(oda)  (süre dolunca)
ve bir görünüm fonksiyonu:  gorunum(oda, oyuncu)
"""
import json
import random
import re
import secrets
import threading
import time
from collections import Counter
from datetime import datetime, timedelta

from flask import redirect, render_template, request, session
from flask_socketio import emit

import kosu
import parti_icerik as icerik
import yapay_zeka

AD_ALANI = '/parti'
EN_COK_OYUNCU = 20
RENK_SAYISI = 10
SAHIP_BEKLEME = 25          # sn: masa sahibi bu kadar süre yoksa masa sıradakine geçer
BELLEK_OMRU = 30 * 60       # sn: kimsenin olmadığı masa bellekten düşer (veritabanında kalır)
KAYIT_OMRU = 3              # gün

OYUNLAR = {
    'tombala': {
        'ad': 'Tombala', 'yol': '/tombala', 'kisa': 'Torbadan sayılar çıkar, kartını ilk dolduran bağırır', 'en_az': 2,
        'ayar': {'hiz': ('Sayı çekme', [('4', 'Hızlı'), ('6', 'Normal'), ('9', 'Yavaş'), ('0', 'Elle')], '6')}},
    'isim-sehir': {
        'ad': 'İsim Şehir Hayvan', 'yol': '/isim-sehir-hayvan', 'kisa': 'Harf gelir, herkes aynı anda yazar', 'en_az': 2,
        'ayar': {'baslik': ('Başlıklar', [('3', 'İsim, şehir, hayvan'), ('5', '+ bitki, eşya'), ('7', '+ ülke, yemek')], '3'),
                 'tur': ('Tur', [('3', '3'), ('5', '5'), ('8', '8')], '5'),
                 'sure': ('Süre', [('45', '45 sn'), ('60', '60 sn'), ('90', '90 sn')], '60')}},
    'sessiz-sinema': {
        'ad': 'Sessiz Sinema', 'yol': '/sessiz-sinema', 'kisa': 'Konuşmak yok, yalnızca hareketlerinle anlat', 'en_az': 3,
        'ayar': {'mod': ('Takım', [('takim', 'İki takım'), ('tek', 'Herkes tek')], 'takim'),
                 'deste': ('Deste', [('hepsi', 'Karışık')] + [(k, v[0]) for k, v in icerik.SESSIZ.items()], 'hepsi'),
                 'sure': ('Süre', [('60', '60 sn'), ('90', '90 sn'), ('120', '120 sn')], '90'),
                 'tur': ('Kişi başı sıra', [('1', '1'), ('2', '2'), ('3', '3')], '1')}},
    'bes-saniye': {
        'ad': '5 Saniye', 'yol': '/5-saniye', 'kisa': 'Beş saniyede üç tane say, masa karar versin', 'en_az': 2,
        'ayar': {'deste': ('Deste', [('hepsi', 'Karışık')] + [(k, v[0]) for k, v in icerik.BES_SANIYE.items()], 'hepsi'),
                 'tur': ('Kişi başı kart', [('3', '3'), ('5', '5'), ('8', '8')], '3')}},
    'ben-kimim': {
        'ad': 'Ben Kimim?', 'yol': '/ben-kimim', 'kisa': 'Alnındaki ismi herkes görür, bir tek sen göremezsin', 'en_az': 2,
        'ayar': {'deste': ('Deste', [('hepsi', 'Karışık')] + [(k, v[0]) for k, v in icerik.BEN_KIMIM.items()], 'hepsi')}},
    'yasakli-kelime': {
        'ad': 'Yasaklı Kelime', 'yol': '/yasakli-kelime', 'kisa': 'Beş yasak kelimeye basmadan anlat', 'en_az': 3,
        'ayar': {'mod': ('Takım', [('takim', 'İki takım'), ('tek', 'Herkes tek')], 'takim'),
                 'sure': ('Süre', [('60', '60 sn'), ('75', '75 sn'), ('90', '90 sn')], '60'),
                 'tur': ('Kişi başı sıra', [('1', '1'), ('2', '2'), ('3', '3')], '1')}},
    'sabotaj': {
        'ad': 'Sabotaj', 'yol': '/sabotaj', 'kisa': 'Üç doğru üst üste yap, rakibinin ekranını boz', 'en_az': 2,
        'ayar': {'tur': ('Soru', [('8', '8'), ('12', '12'), ('16', '16')], '12'),
                 'sure': ('Süre', [('10', '10 sn'), ('15', '15 sn'), ('20', '20 sn')], '15')}},
    'tersine-turing': {
        'ad': 'Tersine Turing', 'yol': '/tersine-turing', 'kisa': 'Aranızda bir yapay zekâ var, cevabından yakala', 'en_az': 3,
        'ayar': {'tur': ('Tur', [('3', '3'), ('5', '5'), ('7', '7')], '5'),
                 'sure': ('Yazma süresi', [('15', '15 sn'), ('30', '30 sn'), ('45', '45 sn')], '15')}},
}
if not yapay_zeka.acik():       # anahtar yoksa gizli oyuncu gelemez: oyun hiç görünmez
    del OYUNLAR['tersine-turing']
BASLIKLAR = ['İsim', 'Şehir', 'Hayvan', 'Bitki', 'Eşya', 'Ülke', 'Yemek']
HARFLER = 'ABCÇDEFGHIİKLMNOÖPRSŞTUÜVYZ'


# ---------------------------------------------------------------------- yardımcılar
def buyuk(s):
    return s.replace('i', 'İ').replace('ı', 'I').upper()


def kucuk(s):
    return s.replace('İ', 'i').replace('I', 'ı').lower().replace('i̇', 'i')


def sade(s):
    """Karşılaştırma için: küçük harf, Türkçe harfsiz, yalnızca harf ve rakam."""
    s = kucuk(str(s)).translate(str.maketrans('çğıöşüâîûéè', 'cgiosuaiuee'))
    return re.sub(r'[^a-z0-9]', '', s)


def benzer(a, b):
    """Küçük yazım hatasını kabul eder: 6 harfte bir hata."""
    if a == b:
        return True
    pay = max(len(a), len(b)) // 6
    if not pay or abs(len(a) - len(b)) > pay:
        return False
    onceki = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        satir = [i]
        for j, y in enumerate(b, 1):
            satir.append(min(onceki[j] + 1, satir[-1] + 1, onceki[j - 1] + (x != y)))
        onceki = satir
    return onceki[-1] <= pay


def metin(x, sinir):
    return re.sub(r'\s+', ' ', re.sub(r'[\x00-\x1f\x7f\u200b-\u200f\u202a-\u202e\u2066-\u2069]', ' ', x if isinstance(x, str) else '')).strip()[:sinir]


def bagli(oda):
    return [p for p in oda['oyuncular'] if p['bagli']]


def bul(oda, pid):
    return next((p for p in oda['oyuncular'] if p['id'] == pid), None)


def kart_cek(oda, desteler, secim):
    """Aynı masada daha önce çıkmamış kart verir; deste biterse baştan karar."""
    havuz = [(k, i) for k in (desteler if secim == 'hepsi' else [secim]) for i in range(len(desteler[k][1]))]
    cikan = oda['cikan'].setdefault(oda['oyun'], [])
    kalan = [x for x in havuz if '%s:%d' % x not in cikan]
    if not kalan:
        cikan[:] = [c for c in cikan if c.split(':')[0] not in {k for k, _ in havuz}]
        kalan = havuz
    # Karışıkta her destenin çıkma şansı eşit olsun
    k = random.choice(sorted({x[0] for x in kalan}))
    k, i = random.choice([x for x in kalan if x[0] == k])
    cikan.append('%s:%d' % (k, i))
    return desteler[k][1][i]


def evre(oda, ad, saniye=None):
    oda['evre'] = ad
    oda['bitis'] = time.time() + saniye if saniye else None


def bitir(oda, gece=None):
    """Oyun sonu. gece verilmezse ilk üçe 3, 2, 1 gece puanı yazılır (0 puan alan sayılmaz)."""
    if gece is None:
        puanlar = sorted({p['puan'] for p in oda['oyuncular'] if p['puan'] > 0}, reverse=True)
        gece = {p['id']: 3 - puanlar.index(p['puan']) for p in oda['oyuncular'] if p['puan'] in puanlar[:3]}
    for p in oda['oyuncular']:
        p['kazanc'] = gece.get(p['id'], 0)
        p['gece'] += p['kazanc']
    oda['el'] += 1
    evre(oda, 'son')


# ---------------------------------------------------------------------- Tombala
CINKO = ['Çinko', 'İkinci çinko', 'Tombala']


def tombala_karti():
    """3 satır × 9 sütun, her satırda 5 sayı, boş sütun yok; sütunlar onluklara göre, yukarıdan aşağı artar."""
    while True:
        satirlar = [set(random.sample(range(9), 5)) for _ in range(3)]
        if set.union(*satirlar) == set(range(9)):
            break
    kart = [[0] * 9 for _ in range(3)]
    for s in range(9):
        aralik = range(1, 10) if s == 0 else range(80, 91) if s == 8 else range(s * 10, s * 10 + 10)
        dolu = [r for r in range(3) if s in satirlar[r]]
        for r, sayi in zip(dolu, sorted(random.sample(aralik, len(dolu)))):
            kart[r][s] = sayi
    return kart


class Tombala:
    @staticmethod
    def basla(oda):
        oda['o'] = {'torba': random.sample(range(1, 91), 90), 'n': 0, 'kart': {}, 'im': {}, 'asama': 0, 'duyuru': None,
                    'kazanan': []}
        for p in oda['oyuncular']:
            Tombala.kart_ver(oda, p)
        evre(oda, 'oyun', 4)

    @staticmethod
    def kart_ver(oda, p):
        oda['o']['kart'][p['id']], oda['o']['im'][p['id']] = tombala_karti(), []

    @staticmethod
    def katildi(oda, p):
        if oda['evre'] == 'oyun' and p['id'] not in oda['o']['kart']:
            Tombala.kart_ver(oda, p)

    @staticmethod
    def dolu(o, pid):
        im = set(o['im'].get(pid, []))
        return sum(all(x in im for x in satir if x) for satir in o['kart'].get(pid, []))

    @staticmethod
    def cek(oda):
        o = oda['o']
        if o['n'] >= 90:
            bitir(oda, {})
            return
        o['n'] += 1
        hiz = int(oda['ayar']['hiz'])
        oda['bitis'] = time.time() + (15 if o['n'] >= 90 else hiz) if hiz or o['n'] >= 90 else None

    @staticmethod
    def sure(oda):
        o = oda['o']
        if o['duyuru']:
            o['duyuru'] = None
            o['asama'] += 1
            if o['asama'] == 3:
                bitir(oda, {p['id']: p['puan'] for p in oda['oyuncular']})
                return
            oda['bitis'] = time.time() + 2 if int(oda['ayar']['hiz']) else None
            return
        Tombala.cek(oda)

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid = oda['o'], p['id']
        if tur == 'isaretle':
            sayi = veri.get('sayi')
            im = o['im'].get(pid)
            if im is None or sayi not in o['torba'][:o['n']] or sayi in im or not any(sayi in s for s in o['kart'][pid]):
                return 'yok'
            im.append(sayi)
            return 'sessiz'
        if tur == 'bagir':
            hedef = o['duyuru']['asama'] if o['duyuru'] else o['asama']
            if Tombala.dolu(o, pid) < hedef + 1 or (o['duyuru'] and pid in o['duyuru']['kim']):
                return 'yok'
            if not o['duyuru']:
                o['duyuru'] = {'asama': hedef, 'kim': []}
                o['kazanan'].append(o['duyuru']['kim'])
                oda['bitis'] = time.time() + 7
            o['duyuru']['kim'].append(pid)
            if o['kazanan'][-1] is not o['duyuru']['kim']:      # yeniden başlatma sonrası iki ayrı liste olur
                o['kazanan'][-1] = o['duyuru']['kim']
            p['puan'] += hedef + 1
            return 'tamam'
        if tur == 'cek' and pid == oda['sahip'] and not o['duyuru'] and not int(oda['ayar']['hiz']):
            Tombala.cek(oda)
            return 'tamam'

    @staticmethod
    def gorunum(oda, p):
        o = oda['o']
        durum = {}
        for q in oda['oyuncular']:
            im = set(o['im'].get(q['id'], []))
            eksik = sorted(sum(1 for x in s if x and x not in im) for s in o['kart'].get(q['id'], []))
            if eksik:
                durum[q['id']] = sum(eksik[:min(o['asama'], 2) + 1])
        return {'kart': o['kart'].get(p['id']), 'im': o['im'].get(p['id'], []), 'cikan': o['torba'][:o['n']],
                'asama': o['asama'], 'duyuru': o['duyuru'], 'kazanan': o['kazanan'], 'eksik': durum,
                'bagirabilir': Tombala.dolu(o, p['id']) > (o['duyuru'] or o)['asama']
                and p['id'] not in (o['duyuru'] or {}).get('kim', []),
                'elle': not int(oda['ayar']['hiz'])}


# ---------------------------------------------------------------------- İsim Şehir Hayvan
class IsimSehir:
    @staticmethod
    def basla(oda):
        oda['o'] = {'tur': 0, 'harfler': []}
        IsimSehir.yeni_tur(oda)

    @staticmethod
    def yeni_tur(oda):
        o = oda['o']
        o['tur'] += 1
        harf = random.choice([h for h in HARFLER if h not in o['harfler']])
        o['harfler'].append(harf)
        o.update(cevap={}, itiraz={}, puan={}, hazir=[], bitiren=None)
        evre(oda, 'harf', 3.5)

    @staticmethod
    def basliklar(oda):
        return BASLIKLAR[:int(oda['ayar']['baslik'])]

    @staticmethod
    def gecerli(o, cevap):
        return len(cevap) > 1 and buyuk(cevap)[0] == o['harfler'][-1]

    @staticmethod
    def reddedildi(oda, anahtar):
        yazar = anahtar.split(':')[0]
        jurisayi = len([p for p in bagli(oda) if p['id'] != yazar])
        return len(oda['o']['itiraz'].get(anahtar, [])) > jurisayi // 2 if jurisayi else False

    @staticmethod
    def puanla(oda):
        o = oda['o']
        for i in range(len(IsimSehir.basliklar(oda))):
            tamam = {pid: sade(c[i]) for pid, c in o['cevap'].items()
                     if IsimSehir.gecerli(o, c[i]) and not IsimSehir.reddedildi(oda, '%s:%d' % (pid, i))}
            adet = Counter(tamam.values())
            for pid in o['cevap']:
                puan = 0 if pid not in tamam else 5 if adet[tamam[pid]] > 1 else 20 if len(tamam) == 1 else 10
                o['puan']['%s:%d' % (pid, i)] = puan
                if bul(oda, pid):
                    bul(oda, pid)['puan'] += puan
        evre(oda, 'tursonu', 14)

    @staticmethod
    def sure(oda):
        if oda['evre'] == 'harf':
            evre(oda, 'yaz', int(oda['ayar']['sure']))
        elif oda['evre'] == 'yaz':
            evre(oda, 'oyla', 60)
        elif oda['evre'] == 'oyla':
            IsimSehir.puanla(oda)
        elif oda['evre'] == 'tursonu':
            if oda['o']['tur'] >= int(oda['ayar']['tur']):
                bitir(oda)
            else:
                IsimSehir.yeni_tur(oda)

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid, n = oda['o'], p['id'], len(IsimSehir.basliklar(oda))
        if tur == 'yaz' and oda['evre'] == 'yaz':
            gelen = veri.get('cevap')
            if not isinstance(gelen, list) or len(gelen) != n:
                return 'yok'
            o['cevap'][pid] = [metin(c, 30) for c in gelen]
            return 'sessiz'
        if tur == 'bitti' and oda['evre'] == 'yaz' and not o['bitiren']:
            if not all(IsimSehir.gecerli(o, c) for c in o['cevap'].get(pid, [''])):
                return 'yok'
            o['bitiren'] = pid
            oda['bitis'] = min(oda['bitis'], time.time() + 10)
            return 'tamam'
        if tur == 'itiraz' and oda['evre'] == 'oyla':
            anahtar = str(veri.get('kime'))
            yazar, _, i = anahtar.partition(':')
            if yazar == pid or yazar not in o['cevap'] or not i.isdigit() or int(i) >= n:
                return 'yok'
            liste = o['itiraz'].setdefault(anahtar, [])
            liste.remove(pid) if pid in liste else liste.append(pid)
            return 'tamam'
        if tur == 'hazir' and oda['evre'] in ('oyla', 'tursonu'):
            if oda['evre'] == 'tursonu':
                if pid == oda['sahip']:
                    IsimSehir.sure(oda)
                return 'tamam'
            if pid not in o['hazir']:
                o['hazir'].append(pid)
            if all(q['id'] in o['hazir'] for q in bagli(oda)):
                IsimSehir.puanla(oda)
            return 'tamam'

    @staticmethod
    def gorunum(oda, p):
        o, ev = oda['o'], oda['evre']
        v = {'tur': o['tur'], 'turlar': int(oda['ayar']['tur']), 'harf': o['harfler'][-1], 'basliklar': IsimSehir.basliklar(oda),
             'bitiren': o['bitiren'], 'hazir': o['hazir'], 'benim': o['cevap'].get(p['id'])}
        if ev == 'yaz':
            v['yazilan'] = {pid: sum(IsimSehir.gecerli(o, x) for x in c) for pid, c in o['cevap'].items()}
        else:
            v['cevap'] = {pid: c for pid, c in o['cevap'].items() if bul(oda, pid)}
            v['gecersiz'] = ['%s:%d' % (pid, i) for pid, c in o['cevap'].items() for i, x in enumerate(c) if not IsimSehir.gecerli(o, x)]
            v['itiraz'] = o['itiraz']
            v['red'] = [k for k in o['itiraz'] if IsimSehir.reddedildi(oda, k)]
            v['puan'] = o['puan']
        return v


# ---------------------------------------------------------------------- Sessiz Sinema ve Yasaklı Kelime
class Anlat:
    PAS = 3

    @staticmethod
    def takimli(oda):
        return oda['ayar']['mod'] == 'takim'

    @staticmethod
    def engel(oda):
        if Anlat.takimli(oda) and any(len([p for p in bagli(oda) if p['takim'] == t]) < 2 for t in (0, 1)):
            return 'Her takımda en az 2 kişi olmalı. Daha az kişiyseniz "Herkes tek" seçin.'

    @staticmethod
    def basla(oda):
        n = int(oda['ayar']['tur'])
        if Anlat.takimli(oda):
            a, b = (random.sample(x, len(x)) for x in ([p['id'] for p in bagli(oda) if p['takim'] == t] for t in (0, 1)))
            uzun = max(len(a), len(b)) * n
            sira = [x for i in range(uzun) for x in (a[i % len(a)], b[i % len(b)])]
        else:
            kisiler = [p['id'] for p in bagli(oda)]
            sira = random.sample(kisiler, len(kisiler)) * n
        oda['o'] = {'sira': sira, 'i': -1, 'takim': [0, 0], 'kart': None, 'k': 0, 'gecen': [], 'pas': 0}
        Anlat.siradaki(oda)

    @staticmethod
    def siradaki(oda):
        o = oda['o']
        o['i'] += 1
        while o['i'] < len(o['sira']) and not bul(oda, o['sira'][o['i']]):
            o['i'] += 1
        if o['i'] >= len(o['sira']):
            if Anlat.takimli(oda):
                a, b = o['takim']
                bitir(oda, {p['id']: 3 for p in oda['oyuncular'] if a != b and p['takim'] == (0 if a > b else 1) or a == b and a > 0})
            else:
                bitir(oda)
            return
        o.update(gecen=[], pas=Anlat.PAS, kart=None)
        evre(oda, 'hazir', 45)

    @staticmethod
    def yeni_kart(oda):
        o = oda['o']
        o['kart'] = kart_cek(oda, icerik.YASAKLI, 'hepsi') if oda['oyun'] == 'yasakli-kelime' else \
            kart_cek(oda, icerik.SESSIZ, oda['ayar']['deste'])
        o['k'] += 1

    @staticmethod
    def sure(oda):
        if oda['evre'] == 'anlat':
            oda['o']['gecen'].append([Anlat.kelime(oda), 'sure', None])
            evre(oda, 'sonuc', 12)
        else:
            Anlat.siradaki(oda)

    @staticmethod
    def kelime(oda):
        kart = oda['o']['kart']
        return kart if isinstance(kart, str) else kart[0]

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid = oda['o'], p['id']
        anlatan = o['sira'][o['i']]
        if oda['evre'] == 'hazir' and tur == 'baslat' and pid == anlatan:
            Anlat.yeni_kart(oda)
            evre(oda, 'anlat', int(oda['ayar']['sure']))
            return 'tamam'
        if oda['evre'] == 'sonuc' and tur == 'gec' and pid in (anlatan, oda['sahip']):
            Anlat.siradaki(oda)
            return 'tamam'
        if oda['evre'] != 'anlat' or veri.get('k') != o['k']:      # k: çift dokunuş sonraki kartı harcamasın
            return 'yok'
        takim = (bul(oda, anlatan) or {}).get('takim', 0)
        if tur == 'yasak' and oda['oyun'] == 'yasakli-kelime' and \
                (pid == anlatan or Anlat.takimli(oda) and p['takim'] != takim):
            if Anlat.takimli(oda):
                o['takim'][takim] -= 1
            else:
                bul(oda, anlatan)['puan'] -= 1
            o['gecen'].append([Anlat.kelime(oda), 'yasak', None])
        elif pid != anlatan:
            return 'yok'
        elif tur == 'pas' and o['pas'] > 0:
            o['pas'] -= 1
            o['gecen'].append([Anlat.kelime(oda), 'pas', None])
        elif tur == 'bildi':
            kim = None
            if Anlat.takimli(oda):
                o['takim'][takim] += 1
                p['puan'] += 1
            else:
                kim = veri.get('kim')
                bilen = bul(oda, kim)
                if not bilen or kim == pid:
                    return 'yok'
                p['puan'] += 1
                bilen['puan'] += 1
            o['gecen'].append([Anlat.kelime(oda), 'bildi', kim])
        else:
            return 'yok'
        Anlat.yeni_kart(oda)
        return 'tamam'

    @staticmethod
    def gorunum(oda, p):
        o = oda['o']
        anlatan = bul(oda, o['sira'][min(o['i'], len(o['sira']) - 1)]) or {}
        gorur = p['id'] == anlatan.get('id') or Anlat.takimli(oda) and p['takim'] != anlatan.get('takim')
        kart = o['kart'] if gorur and oda['evre'] == 'anlat' else None
        return {'anlatan': anlatan.get('id'), 'takimli': Anlat.takimli(oda), 'takim': o['takim'], 'k': o['k'], 'pas': o['pas'],
                'kart': {'kelime': kart, 'yasak': []} if isinstance(kart, str) else
                        {'kelime': kart[0], 'yasak': kart[1]} if kart else None,
                'gecen': o['gecen'], 'sira': o['i'] + 1, 'toplam': len(o['sira']), 'saniye': int(oda['ayar']['sure'])}


# ---------------------------------------------------------------------- 5 Saniye
class BesSaniye:
    @staticmethod
    def basla(oda):
        kisiler = [p['id'] for p in bagli(oda)]
        oda['o'] = {'sira': random.sample(kisiler, len(kisiler)) * int(oda['ayar']['tur']), 'i': -1}
        BesSaniye.siradaki(oda)

    @staticmethod
    def siradaki(oda):
        o = oda['o']
        o['i'] += 1
        while o['i'] < len(o['sira']) and not (bul(oda, o['sira'][o['i']]) or {}).get('bagli'):
            o['i'] += 1
        if o['i'] >= len(o['sira']):
            bitir(oda)
            return
        o.update(kart=kart_cek(oda, icerik.BES_SANIYE, oda['ayar']['deste']), oy={}, sonuc=None)
        evre(oda, 'hazir', 30)

    @staticmethod
    def sure(oda):
        if oda['evre'] == 'say':
            evre(oda, 'oyla', 15)
        elif oda['evre'] == 'oyla':
            BesSaniye.say(oda)
        else:
            BesSaniye.siradaki(oda)

    @staticmethod
    def say(oda):
        o = oda['o']
        evet = sum(o['oy'].values())
        o['sonuc'] = evet * 2 >= len(o['oy'])       # eşitlik oyuncunun lehine
        if o['sonuc'] and bul(oda, o['sira'][o['i']]):
            bul(oda, o['sira'][o['i']])['puan'] += 1
        evre(oda, 'sonuc', 4)

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid = oda['o'], p['id']
        oynayan = o['sira'][o['i']]
        if tur == 'ac' and oda['evre'] == 'hazir' and pid == oynayan:
            evre(oda, 'say', 5.4)
            return 'tamam'
        if tur == 'oy' and oda['evre'] in ('say', 'oyla') and pid != oynayan:
            o['oy'][pid] = bool(veri.get('evet'))
            if oda['evre'] == 'oyla' and all(q['id'] in o['oy'] for q in bagli(oda) if q['id'] != oynayan):
                BesSaniye.say(oda)
            return 'tamam'
        return 'yok'

    @staticmethod
    def gorunum(oda, p):
        o = oda['o']
        i = min(o['i'], len(o['sira']) - 1)
        return {'oynayan': o['sira'][i], 'kart': o['kart'] if oda['evre'] != 'hazir' else None, 'oy': o['oy'],
                'sonuc': o['sonuc'], 'sira': i + 1, 'toplam': len(o['sira']),
                'sonraki': next((x for x in o['sira'][i + 1:] if bul(oda, x)), None)}


# ---------------------------------------------------------------------- Ben Kimim?
class BenKimim:
    @staticmethod
    def basla(oda):
        kisiler = [p['id'] for p in bagli(oda)]
        random.shuffle(kisiler)
        oda['o'] = {'sira': kisiler, 'i': -1, 'tur': 0, 'bulan': [], 'gecmis': {k: [] for k in kisiler},
                    'kimlik': {k: kart_cek(oda, icerik.BEN_KIMIM, oda['ayar']['deste']) for k in kisiler}}
        BenKimim.siradaki(oda)

    @staticmethod
    def siradaki(oda):
        o = oda['o']
        bekleyen = [k for k in o['sira'] if k not in o['bulan'] and bul(oda, k)]
        if not bekleyen or len(bekleyen) == 1 and len(o['bulan']) > 1:
            bitir(oda)
            return
        for _ in range(len(o['sira'])):
            o['i'] += 1
            if o['i'] >= len(o['sira']):
                o['i'] = 0
                o['tur'] += 1
            k = o['sira'][o['i']]
            if k in bekleyen and (bul(oda, k)['bagli'] or not any(bul(oda, b)['bagli'] for b in bekleyen)):
                break
        if o['tur'] >= 15:
            bitir(oda)
            return
        o.update(soru=None, oy={}, cevap=None)
        evre(oda, 'sira', 75)

    @staticmethod
    def say(oda):
        o = oda['o']
        adet = Counter(o['oy'].values())
        o['cevap'] = 'evet' if adet['e'] > adet['h'] else 'hayir' if adet['h'] else 'belirsiz'
        o['gecmis'][o['sira'][o['i']]].append([o['soru'], o['cevap']])
        evre(oda, 'cevap', 3.5)

    @staticmethod
    def sure(oda):
        o = oda['o']
        if oda['evre'] == 'oy':
            BenKimim.say(oda)
        elif oda['evre'] == 'cevap' and o['cevap'] in ('evet', 'belirsiz'):     # "evet" alan sormaya devam eder
            o.update(soru=None, oy={}, cevap=None)
            evre(oda, 'sira', 75)
        else:
            BenKimim.siradaki(oda)

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid = oda['o'], p['id']
        aktif = o['sira'][o['i']]
        if tur == 'oy' and oda['evre'] == 'oy' and pid != aktif and veri.get('oy') in ('e', 'h', 'b'):
            o['oy'][pid] = veri['oy']
            if all(q['id'] in o['oy'] for q in bagli(oda) if q['id'] != aktif):
                BenKimim.say(oda)
            return 'tamam'
        if oda['evre'] != 'sira' or pid != aktif:
            return 'yok'
        if tur == 'sor':
            o.update(soru=metin(veri.get('soru'), 80), oy={})
            evre(oda, 'oy', 25)
            return 'tamam'
        if tur == 'gec':
            BenKimim.siradaki(oda)
            return 'tamam'
        if tur == 'tahmin':
            t = metin(veri.get('ad'), 40)
            if len(sade(t)) < 2:
                return 'yok'
            dogru = any(benzer(sade(t), sade(a)) for a in o['kimlik'][pid].split('='))
            o.update(soru=t, cevap='bildi' if dogru else 'yanlis')
            o['gecmis'][pid].append([t, o['cevap']])
            if dogru:
                o['bulan'].append(pid)
                p['puan'] += max(1, 6 - len(o['bulan']))
            evre(oda, 'cevap', 5)
            return 'tamam'

    @staticmethod
    def gorunum(oda, p):
        o = oda['o']
        acik = oda['evre'] == 'son'
        return {'aktif': o['sira'][o['i']], 'soru': o['soru'], 'cevap': o['cevap'], 'oy': o['oy'], 'bulan': o['bulan'],
                'kimlik': {k: v.split('=')[0] if acik or k != p['id'] or k in o['bulan'] else None
                           for k, v in o['kimlik'].items() if bul(oda, k)},
                'gecmis': o['gecmis'].get(p['id'], [])}


# ---------------------------------------------------------------------- Tersine Turing
AI = 'ai'
AI_ISTE = None              # rotalari_kur bağlar: (kod, el, sorular) -> cevapları arka planda ister


class Turing:
    """Her turda herkes aynı soruya yazar; gizli yapay zekânın cevabı da aralarındadır. Cevaplar kod adıyla görünür."""

    @staticmethod
    def basla(oda):
        cikan = oda['cikan'].setdefault('tersine-turing', [])
        n = int(oda['ayar']['tur'])
        kalan = [i for i in range(len(icerik.TURING)) if i not in cikan]
        if len(kalan) < n:
            cikan.clear()
            kalan = list(range(len(icerik.TURING)))
        secilen = random.sample(kalan, n)
        cikan += secilen
        oda['o'] = {'sorular': [icerik.TURING[i] for i in secilen], 'ai': None, 'tur': 0, 'cevap': {}, 'oy': {}, 'ad': {}, 'sira': [],
                    'ai_puan': 0, 'sonuc': None, 'is': secrets.token_hex(4)}
        evre(oda, 'bekle', 25)
        AI_ISTE(oda['kod'], oda['o']['is'], oda['o']['sorular'])

    @staticmethod
    def ai_geldi(oda, cevaplar):
        """Arka plandaki istek bitti. cevaplar None ise oyun lobiye döner."""
        if not cevaplar:
            lobiye_don(oda)
            oda['duyuru'] = 'Yapay zekâ masaya gelemedi. Biraz sonra yeniden başlatın.'
            return
        oda['o']['ai'] = cevaplar
        Turing.yeni_tur(oda)

    @staticmethod
    def yeni_tur(oda):
        o = oda['o']
        o['tur'] += 1
        o.update(cevap={}, oy={}, sonuc=None)
        evre(oda, 'yaz', int(oda['ayar']['sure']))

    @staticmethod
    def oylamaya_gec(oda):
        """Sıra ve kod adları her tur yeniden karışır, kimse yazışma tarzından önce adından tanınmasın."""
        o = oda['o']
        yazan = [p['id'] for p in oda['oyuncular'] if o['cevap'].get(p['id'])]
        if len(yazan) < 2:           # iki insan cevabı bile yoksa oylamanın anlamı yok
            o['sonuc'] = {'bos': True}
            evre(oda, 'sonuc', 6)
            return
        o['cevap'][AI] = o['ai'][o['tur'] - 1]
        o['sira'] = random.sample(yazan + [AI], len(yazan) + 1)
        o['ad'] = dict(zip(o['sira'], random.sample(icerik.KOD_ADLARI, len(o['sira']))))
        evre(oda, 'oyla', 40)

    @staticmethod
    def say(oda):
        o = oda['o']
        oy = Counter(v for k, v in o['oy'].items() if bul(oda, k))
        en_cok = max(oy.values(), default=0)
        yakalandi = oy[AI] > 0 and oy[AI] == en_cok and sum(v == en_cok for v in oy.values()) == 1
        kazanc = {}
        for p in oda['oyuncular']:
            pid = p['id']
            kazanc[pid] = (2 if o['oy'].get(pid) == AI else 0) + (oy[pid] if pid in o['sira'] else 0)
            p['puan'] += kazanc[pid]
        o['ai_puan'] += not yakalandi
        o['sonuc'] = {'yakalandi': yakalandi, 'kazanc': kazanc}
        evre(oda, 'sonuc', 12)

    @staticmethod
    def sure(oda):
        o = oda['o']
        if oda['evre'] == 'bekle':
            Turing.ai_geldi(oda, None)
        elif oda['evre'] == 'yaz':
            Turing.oylamaya_gec(oda)
        elif oda['evre'] == 'oyla':
            Turing.say(oda)
        elif o['tur'] >= len(o['sorular']):
            bitir(oda)
        else:
            Turing.yeni_tur(oda)

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid = oda['o'], p['id']
        if tur == 'cevap' and oda['evre'] == 'yaz':
            c = metin(veri.get('metin'), 80)
            if not c:
                return 'yok'
            o['cevap'][pid] = c
            if all(q['id'] in o['cevap'] for q in bagli(oda)):
                Turing.oylamaya_gec(oda)
            return 'tamam'
        if tur == 'suphe' and oda['evre'] == 'oyla':
            hedef = next((k for k, ad in o['ad'].items() if ad == veri.get('ad') and k in o['sira']), None)
            if not hedef or hedef == pid:
                return 'yok'
            o['oy'][pid] = hedef
            if all(q['id'] in o['oy'] for q in bagli(oda)):
                Turing.say(oda)
            return 'tamam'
        if tur == 'devam' and oda['evre'] == 'sonuc' and pid == oda['sahip']:
            Turing.sure(oda)
            return 'tamam'
        return 'yok'

    @staticmethod
    def gorunum(oda, p):
        o, pid = oda['o'], p['id']
        d = {'tur': o['tur'], 'toplam': len(o['sorular']), 'soru': o['sorular'][max(0, o['tur'] - 1)] if oda['evre'] != 'bekle' else None,
             'ben_yazdim': o['cevap'].get(pid), 'yazan': [k for k in o['cevap'] if k != AI], 'oylayan': list(o['oy']), 'ai_puan': o['ai_puan']}
        if oda['evre'] == 'oyla':        # kimin hangi cevabı yazdığı oylama bitene kadar gizlidir
            d.update(cevaplar=[[o['ad'][k], o['cevap'][k], k == pid] for k in o['sira']], oyum=o['ad'].get(o['oy'].get(pid)))
        elif oda['evre'] in ('sonuc', 'son') and o['sonuc'] and not o['sonuc'].get('bos'):
            d.update(cevaplar=[[o['ad'][k], o['cevap'][k], k, [x for x, h in o['oy'].items() if h == k]] for k in o['sira']], sonuc=o['sonuc'])
        elif o['sonuc']:
            d['sonuc'] = o['sonuc']
        return d


# ---------------------------------------------------------------------- Sabotaj
SABOTAJLAR = ('bulanik', 'karistir', 'yari')


class Sabotaj:
    """Herkes aynı soruyu aynı anda çözer. Üç doğru üst üste sabotaj kartı verir; kart soru arasında rakibe oynanır."""

    @staticmethod
    def basla(oda):
        n = int(oda['ayar']['tur'])
        testler = random.sample(sorted(kosu.TESTLER), n)
        cikan = oda['cikan'].setdefault('sabotaj', [])
        sorular = []
        for t in testler:
            havuz = [a for a in kosu.TESTLER[t] if a not in cikan] or kosu.TESTLER[t]
            sorular.append(random.choice(havuz))
        cikan += sorular
        del cikan[:-150]
        oda['o'] = {'sorular': sorular, 'i': -1, 'cevap': {}, 'seri': {}, 'kart': {}, 'etki': {}, 'yeni_etki': {}, 'bas': 0, 'son': {}, 'tohum': secrets.token_hex(4)}
        Sabotaj.siradaki(oda)

    @staticmethod
    def siradaki(oda):
        o = oda['o']
        o['i'] += 1
        if o['i'] >= len(o['sorular']):
            bitir(oda)
            return
        o.update(cevap={}, etki=o['yeni_etki'], yeni_etki={}, son={}, bas=time.time())
        evre(oda, 'soru', int(oda['ayar']['sure']))

    @staticmethod
    def sinir(oda, pid):
        """Oyuncunun cevap süresi (sn); süresi yarılanan için yarısı."""
        s = int(oda['ayar']['sure'])
        return s / 2 if oda['o']['etki'].get(pid, [None])[0] == 'yari' else s

    @staticmethod
    def kapat(oda):
        o = oda['o']
        _, dogru = kosu.soru_metni(o['sorular'][o['i']], 'tr', o['tohum'])
        for p in oda['oyuncular']:
            pid = p['id']
            c = o['cevap'].get(pid)
            bildi = bool(c) and c[0] == dogru
            kazanc = kosu.hiz_puani(bildi, c[1] * 1000, int(oda['ayar']['sure'])) if bildi else 0
            p['puan'] += kazanc
            o['seri'][pid] = o['seri'].get(pid, 0) + 1 if bildi else 0
            kart = False
            if bildi and o['seri'][pid] % 3 == 0 and o['kart'].get(pid, 0) < 2:
                o['kart'][pid] = o['kart'].get(pid, 0) + 1
                kart = True
            o['son'][pid] = {'c': c[0] if c else None, 'd': bildi, 'p': kazanc, 'kart': kart}
        son_soru = o['i'] + 1 >= len(o['sorular'])
        evre(oda, 'cevap', 5 if son_soru else 11 if any(o['kart'].get(q['id']) for q in bagli(oda)) else 6)

    @staticmethod
    def sure(oda):
        Sabotaj.kapat(oda) if oda['evre'] == 'soru' else Sabotaj.siradaki(oda)

    @staticmethod
    def hamle(oda, p, tur, veri):
        o, pid = oda['o'], p['id']
        if tur == 'sec' and oda['evre'] == 'soru':
            gecen = time.time() - o['bas']
            if pid in o['cevap'] or type(veri.get('i')) is not int or not 0 <= veri['i'] < 4 or gecen > Sabotaj.sinir(oda, pid) + 1.2:
                return 'yok'
            o['cevap'][pid] = [veri['i'], round(min(gecen, Sabotaj.sinir(oda, pid)), 2)]
            if all(q['id'] in o['cevap'] for q in bagli(oda)):
                Sabotaj.kapat(oda)
            return 'tamam'
        if tur == 'sabote' and oda['evre'] == 'cevap' and o['i'] + 1 < len(o['sorular']):
            kim = veri.get('kim')
            if not o['kart'].get(pid) or kim == pid or not bul(oda, kim) or kim in o['yeni_etki'] or veri.get('tip') not in SABOTAJLAR:
                return 'yok'
            o['kart'][pid] -= 1
            o['yeni_etki'][kim] = [veri['tip'], pid]
            return 'tamam'
        if tur == 'devam' and oda['evre'] == 'cevap' and pid == oda['sahip']:
            Sabotaj.siradaki(oda)
            return 'tamam'
        return 'yok'

    @staticmethod
    def gorunum(oda, p):
        o, pid = oda['o'], p['id']
        i = min(o['i'], len(o['sorular']) - 1)
        s, dogru = kosu.soru_metni(o['sorular'][i], 'tr', o['tohum'])
        d = dict(s, sira=i + 1, toplam=len(o['sorular']), secim=(o['cevap'].get(pid) or [None])[0], cevaplayan=list(o['cevap']), seri=o['seri'],
                 kart=o['kart'], etki=o['etki'].get(pid), etkilenen=list(o['etki']), yarim=int(oda['ayar']['sure']) / 2)
        if oda['evre'] != 'soru':
            c = kosu.cevap_metni(o['sorular'][i], 'tr')
            d.update(dogru=dogru, sonuc=o['son'], not_=c['aciklama'], kunye=[c['kredi'], c['lisans'], c['kaynak']], yeni_etki=o['yeni_etki'], bitti=i + 1 >= len(o['sorular']))
        return d


MOTOR = {'sabotaj': Sabotaj, 'tersine-turing': Turing, 'tombala': Tombala, 'isim-sehir': IsimSehir, 'sessiz-sinema': Anlat, 'yasakli-kelime': Anlat,
         'bes-saniye': BesSaniye, 'ben-kimim': BenKimim}


def ornek_kartlar(oyun):
    """Tanıtım sayfasında gösterilen örnek kartlar: (başlık, [(kart, alt yazı)])"""
    if oyun == 'sessiz-sinema':
        return 'Desteden örnek kelimeler', [(x, v[0]) for v in icerik.SESSIZ.values() for x in v[1][3:11]]
    if oyun == 'yasakli-kelime':
        return 'Desteden örnek kartlar', [(k, ', '.join(y)) for k, y in icerik.YASAKLI['hepsi'][1][::9]]
    if oyun == 'tersine-turing':
        return 'Örnek sorular', [(x, 'Tek cümleyle cevapla') for x in icerik.TURING[::7][:8]]
    if oyun == 'bes-saniye':
        return 'Örnek kartlar: üç tane say', [(x[0].replace('i', 'İ').upper() + x[1:], v[0]) for v in icerik.BES_SANIYE.values() for x in v[1][2:8]]


# ---------------------------------------------------------------------- masa
def yeni_oda(kod, oyun):
    return {'kod': kod, 'oyun': oyun, 'sahip': None, 'oyuncular': [], 'evre': 'lobi', 'bitis': None, 'o': {}, 'el': 0,
            'ayar': varsayilan_ayar(oyun), 'cikan': {}, 'atilan': []}


def varsayilan_ayar(oyun):
    return {k: v[2] for k, v in OYUNLAR[oyun]['ayar'].items()}


def lobiye_don(oda):
    evre(oda, 'lobi')
    oda['o'] = {}
    for p in oda['oyuncular']:
        p['puan'] = p['kazanc'] = 0


def gorunum(oda, p):
    simdi = time.time()
    return {
        'kod': oda['kod'], 'oyun': oda['oyun'], 'evre': oda['evre'], 'sahip': oda['sahip'], 'ben': p['id'], 'el': oda['el'],
        'kalan': None if oda['bitis'] is None else max(0, round((oda['bitis'] - simdi) * 1000)), 'ayar': oda['ayar'],
        'duyuru': oda.get('duyuru') if oda['evre'] == 'lobi' else None,
        'oyuncular': [{k: q[k] for k in ('id', 'ad', 'renk', 'takim', 'puan', 'gece', 'bagli', 'kazanc')} for q in oda['oyuncular']],
        'o': MOTOR[oda['oyun']].gorunum(oda, p) if oda['o'] else None}


def modelleri_tanimla(db):
    class PartiOdasi(db.Model):
        __tablename__ = 'parti_odasi'
        kod = db.Column(db.String(8), primary_key=True)
        veri = db.Column(db.Text, nullable=False)
        guncellendi = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    return PartiOdasi


class Masalar:
    """Bellekteki masalar, bağlantılar ve saat. Bütün değişiklikler tek kilit altında yapılır (işler çok kısadır)."""

    def __init__(self, app, db, socketio, PartiOdasi):
        self.app, self.db, self.io, self.Model = app, db, socketio, PartiOdasi
        self.odalar, self.baglar, self.sayac = {}, {}, {}       # kod -> oda, sid -> (kod, pid), sid -> [saniye, adet]
        self.canli = {}                                          # kod -> {'yay', 'kaydet', 'son'} (kaydedilmez)
        self.kilit = threading.RLock()
        self.calisiyor = False

    # --- veritabanı
    def getir(self, kod):
        with self.kilit:
            if kod in self.odalar:
                return self.odalar[kod]
        kayit = self.db.session.get(self.Model, kod) if re.fullmatch(r'\d{5}', kod or '') else None
        if not kayit or kayit.guncellendi < datetime.utcnow() - timedelta(days=KAYIT_OMRU):
            return None
        oda = json.loads(kayit.veri)
        if oda['oyun'] not in OYUNLAR:
            return None
        for p in oda['oyuncular']:
            p['bagli'], p['koptu'] = False, time.time()
        with self.kilit:
            return self.ekle(self.odalar.get(kod) or oda)

    def ekle(self, oda):
        self.odalar[oda['kod']] = oda
        self.canli.setdefault(oda['kod'], {'yay': False, 'kaydet': False, 'son': time.time()})
        if not self.calisiyor:
            self.calisiyor = True
            self.io.start_background_task(self.saat)
        return oda

    def kaydet(self, kodlar):
        with self.kilit:
            veriler = [(k, json.dumps(self.odalar[k], ensure_ascii=False)) for k in kodlar if k in self.odalar]
        with self.app.app_context():
            try:
                for kod, veri in veriler:
                    kayit = self.db.session.get(self.Model, kod) or self.Model(kod=kod)
                    kayit.veri, kayit.guncellendi = veri, datetime.utcnow()
                    self.db.session.add(kayit)
                self.db.session.commit()
            except Exception as e:
                self.db.session.rollback()
                print(f"⚠️ Parti masaları kaydedilemedi: {e!r}")

    def temizle(self):
        with self.app.app_context():
            try:
                self.Model.query.filter(self.Model.guncellendi < datetime.utcnow() - timedelta(days=KAYIT_OMRU)).delete()
                self.db.session.commit()
            except Exception:
                self.db.session.rollback()

    # --- yayın
    def yay(self, oda, yalniz=None):
        """Masadaki herkese (ya da tek bağlantıya) kendi görünümünü yollar."""
        if not yalniz:
            self.canli[oda['kod']].update(yay=False, kaydet=True)
        for sid, (kod, pid) in list(self.baglar.items()):
            if kod == oda['kod'] and (not yalniz or sid == yalniz):
                p = bul(oda, pid)
                if p:
                    self.io.emit('durum', gorunum(oda, p), to=sid, namespace=AD_ALANI)

    # --- saat: süreleri işletir, biriken yayınları ve kayıtları yapar
    def saat(self):
        tik = 0
        while True:
            self.io.sleep(.2)
            tik += 1
            try:
                self.tik(tik)
            except Exception as e:      # tek masanın hatası saati durdurmasın
                print(f"⚠️ Parti saati: {e!r}")

    def tik(self, tik):
        simdi = time.time()
        kaydedilecek = []
        for kod in list(self.odalar):
            with self.kilit:
                oda, c = self.odalar.get(kod), self.canli.get(kod)
                if not oda:
                    continue
                if any(p['bagli'] for p in oda['oyuncular']):
                    c['son'] = simdi
                    degisti = self.sahip_denetle(oda, simdi)
                    if oda['bitis'] and simdi >= oda['bitis']:
                        try:
                            MOTOR[oda['oyun']].sure(oda)
                        except Exception as e:
                            print(f"⚠️ Parti masası {kod} ({oda['oyun']}) lobiye döndü: {e!r}")
                            lobiye_don(oda)
                        degisti = True
                    if degisti or c['yay'] and tik % 4 == 0:
                        self.yay(oda)
                elif simdi - c['son'] > BELLEK_OMRU and not c['kaydet']:
                    self.odalar.pop(kod), self.canli.pop(kod)
                    continue
                if c['kaydet'] and tik % 25 == 0:
                    c['kaydet'] = False
                    kaydedilecek.append(kod)
        if kaydedilecek:
            self.kaydet(kaydedilecek)
        if tik % 18000 == 50:
            self.temizle()

    def sahip_denetle(self, oda, simdi):
        s = bul(oda, oda['sahip'])
        if s and (s['bagli'] or simdi - s.get('koptu', 0) < SAHIP_BEKLEME):
            return False
        oda['sahip'] = bagli(oda)[0]['id']
        return True

    def yogun(self, sid):
        """Bir bağlantı saniyede 25 olaydan fazlasını yollayamaz."""
        s, simdi = self.sayac.setdefault(sid, [0, 0]), int(time.time())
        if s[0] != simdi:
            s[:] = [simdi, 0]
        s[1] += 1
        return s[1] > 25


def rotalari_kur(app, db, socketio, limiter, PartiOdasi, kanonik, kod_dolu=lambda kod: False):
    masalar = Masalar(app, db, socketio, PartiOdasi)

    def ai_iste(kod, is_no, sorular):
        def calis():
            try:
                cevaplar = yapay_zeka.turing_cevaplari(sorular)
            except (yapay_zeka.Kapali, yapay_zeka.Uygunsuz):
                cevaplar = None
            with masalar.kilit:
                oda = masalar.odalar.get(kod)
                if oda and oda['oyun'] == 'tersine-turing' and oda['evre'] == 'bekle' and oda['o'].get('is') == is_no:
                    Turing.ai_geldi(oda, cevaplar)
                    masalar.yay(oda)
        socketio.start_background_task(calis)
    global AI_ISTE
    AI_ISTE = ai_iste
    app.jinja_env.globals['PARTI_OYUNLARI'] = OYUNLAR

    def uye_adi():
        ad = session.get('kullanici_adi') or ''
        return '' if ad.startswith('Misafir_') else ad

    @app.route('/parti-oyunlari')
    def parti_oyunlari():
        return render_template('parti/vitrin.html', bulunamadi=request.args.get('masa') == 'yok', uye_adi=uye_adi())

    def sayfa(oyun):
        def goster():
            return render_template('parti/tanitim.html', kod=oyun, oyun=None, bilgi=OYUNLAR[oyun], uye_adi=uye_adi(), kanonik=kanonik,
                                   ornekler=ornek_kartlar(oyun))
        return goster

    for _kod, _b in OYUNLAR.items():
        app.add_url_rule(_b['yol'], 'parti_' + _kod.replace('-', '_'), sayfa(_kod))

    @app.route('/parti/kur', methods=['POST'])
    @limiter.limit('20 per minute;200 per hour')
    def parti_kur():
        oyun = request.form.get('oyun')
        if oyun not in OYUNLAR:
            return redirect('/parti-oyunlari')
        while True:
            kod = str(random.randint(10000, 99999))
            if not masalar.getir(kod) and not kod_dolu(kod):
                break
        with masalar.kilit:
            masalar.ekle(yeni_oda(kod, oyun))
        masalar.kaydet([kod])
        return redirect('/parti/%s?kuran=1' % kod, code=303)

    @app.route('/parti/gir')
    @limiter.limit('40 per minute')
    def parti_gir():
        kod = re.sub(r'\D', '', request.args.get('kod', ''))[:5]
        return redirect('/parti/' + kod if masalar.getir(kod) else '/parti-oyunlari?masa=yok#kod')

    @app.route('/parti/<kod>')
    @limiter.limit('120 per minute')
    def parti_masasi(kod):
        oda = masalar.getir(kod)
        if not oda:
            return redirect('/parti-oyunlari?masa=yok#kod')
        sahip = bul(oda, oda['sahip'])
        yanit = app.make_response(render_template(
            'parti/masa.html', kod=kod, oyun=None, oyun_kodu=oda['oyun'], bilgi=OYUNLAR[oda['oyun']], sahip=sahip['ad'] if sahip else '',
            uye_adi=uye_adi(), kanonik=kanonik))
        yanit.headers['Cache-Control'] = 'no-store'
        return yanit

    # ------------------------------------------------------------------ canlı bağlantı
    def ad_ayarla(oda, ad, haric=None):
        ad = metin(ad, 16) or 'Oyuncu'
        alinan = {kucuk(p['ad']) for p in oda['oyuncular'] if p['id'] != haric}
        aday, n = ad, 2
        while kucuk(aday) in alinan:
            aday, n = '%s %d' % (ad[:13], n), n + 1
        return aday

    @socketio.on('katil', namespace=AD_ALANI)
    def katil(veri):
        veri = veri if isinstance(veri, dict) else {}
        oda = masalar.getir(str(veri.get('kod')))
        if not oda:
            return {'hata': 'Bu masa kapanmış.', 'bitti': True}
        with masalar.kilit:
            jeton = veri.get('jeton')
            p = next((q for q in oda['oyuncular'] if jeton and q['jeton'] == jeton), None)
            if not p:
                if not veri.get('ad'):
                    return {'hata': 'Adını yaz.', 'ad_gerek': True}
                if jeton and jeton in oda['atilan']:
                    return {'hata': 'Bu masadan çıkarıldın.', 'bitti': True}
                if len(oda['oyuncular']) >= EN_COK_OYUNCU:
                    yer = next((q for q in oda['oyuncular'] if not q['bagli'] and time.time() - q.get('koptu', 0) > 120), None)
                    if not yer or oda['evre'] != 'lobi':
                        return {'hata': 'Masa dolu: en fazla %d kişi oynayabilir.' % EN_COK_OYUNCU, 'ad_gerek': True}
                    oda['oyuncular'].remove(yer)
                renkler = Counter(q['renk'] for q in oda['oyuncular'])
                takimlar = Counter(q['takim'] for q in oda['oyuncular'])
                p = {'id': secrets.token_hex(3), 'jeton': secrets.token_urlsafe(18), 'ad': ad_ayarla(oda, veri['ad']),
                     'renk': min(range(RENK_SAYISI), key=lambda r: renkler[r]), 'takim': 0 if takimlar[0] <= takimlar[1] else 1,
                     'puan': 0, 'gece': 0, 'kazanc': 0, 'bagli': True}
                oda['oyuncular'].append(p)
            p['bagli'] = True
            oda['sahip'] = oda['sahip'] or p['id']
            if hasattr(MOTOR[oda['oyun']], 'katildi'):
                MOTOR[oda['oyun']].katildi(oda, p)
            masalar.baglar[request.sid] = (oda['kod'], p['id'])
            masalar.yay(oda)
            return {'jeton': p['jeton']}

    @socketio.on('disconnect', namespace=AD_ALANI)
    def koptu(*_):
        with masalar.kilit:
            masalar.sayac.pop(request.sid, None)
            kod, pid = masalar.baglar.pop(request.sid, (None, None))
            oda = masalar.odalar.get(kod)
            p = oda and bul(oda, pid)
            if p and (kod, pid) not in masalar.baglar.values():     # aynı kişi iki sekmede açık olabilir
                p['bagli'], p['koptu'] = False, time.time()
                masalar.yay(oda)

    def oyuncu_cikar(oda, pid):
        oda['oyuncular'] = [q for q in oda['oyuncular'] if q['id'] != pid]
        for sid, (kod, x) in list(masalar.baglar.items()):
            if kod == oda['kod'] and x == pid:
                masalar.baglar.pop(sid)
                socketio.emit('cikarildin', {}, to=sid, namespace=AD_ALANI)
        if oda['sahip'] == pid:
            oda['sahip'] = next((q['id'] for q in bagli(oda)), None)

    def masa_hamlesi(oda, p, tur, veri):
        """Her oyunda ortak işler: ayarlar, takım, başlat, bitir. Yapılanı döndürür; None ise hamle oyuna aittir."""
        sahip, lobi = p['id'] == oda['sahip'], oda['evre'] in ('lobi', 'son')
        if tur == 'takim' and oda['evre'] == 'lobi':
            p['takim'] = 1 if veri.get('takim') == 1 else 0
        elif tur == 'ad' and oda['evre'] == 'lobi':
            p['ad'] = ad_ayarla(oda, veri.get('ad'), p['id'])
        elif tur == 'ayril':
            oyuncu_cikar(oda, p['id'])
        elif tur in ('oyun_sec', 'ayar', 'karistir', 'basla', 'lobi', 'bitir', 'cikar'):
            if not sahip:
                return {'hata': 'Bunu yalnızca masayı kuran yapabilir.'}
            if tur == 'oyun_sec' and lobi and veri.get('oyun') in OYUNLAR:
                oda['oyun'] = veri['oyun']
                oda['ayar'] = varsayilan_ayar(oda['oyun'])
                lobiye_don(oda)
            elif tur == 'ayar' and oda['evre'] == 'lobi':
                secenek = OYUNLAR[oda['oyun']]['ayar'].get(str(veri.get('ad')))
                if secenek and veri.get('deger') in [d for d, _ in secenek[1]]:
                    oda['ayar'][veri['ad']] = veri['deger']
            elif tur == 'karistir' and oda['evre'] == 'lobi':
                for i, q in enumerate(random.sample(oda['oyuncular'], len(oda['oyuncular']))):
                    q['takim'] = i % 2
            elif tur == 'basla' and lobi:
                motor, en_az = MOTOR[oda['oyun']], OYUNLAR[oda['oyun']]['en_az']
                if len(bagli(oda)) < en_az:
                    return {'hata': 'Bu oyun en az %d kişiyle oynanır.' % en_az}
                engel = motor.engel(oda) if hasattr(motor, 'engel') else None
                if engel:
                    return {'hata': engel}
                lobiye_don(oda)
                oda.pop('duyuru', None)
                motor.basla(oda)
            elif tur == 'lobi':
                lobiye_don(oda)
            elif tur == 'bitir' and not lobi:
                bitir(oda, {q['id']: q['puan'] for q in oda['oyuncular']} if oda['oyun'] == 'tombala' else None)
            elif tur == 'cikar' and veri.get('kim') != p['id']:
                q = bul(oda, veri.get('kim'))
                if q:
                    oda['atilan'].append(q['jeton'])
                    oyuncu_cikar(oda, q['id'])
        else:
            return None
        return {'tamam': True}

    @socketio.on('hamle', namespace=AD_ALANI)
    def hamle(veri):
        if not isinstance(veri, dict) or masalar.yogun(request.sid):
            return {'hata': 'Çok hızlısın, biraz yavaşla.'}
        with masalar.kilit:
            kod, pid = masalar.baglar.get(request.sid, (None, None))
            oda = masalar.odalar.get(kod)
            p = oda and bul(oda, pid)
            if not p:
                return {'yeniden': True}
            tur = veri.get('t')
            sonuc = masa_hamlesi(oda, p, tur, veri)
            if sonuc is None:
                if oda['evre'] in ('lobi', 'son'):
                    return {'yok': True}
                sonuc = MOTOR[oda['oyun']].hamle(oda, p, tur, veri)
                if sonuc == 'sessiz':       # sık gelen küçük değişiklik: kendine hemen, masaya toplu gider
                    masalar.canli[kod].update(yay=True, kaydet=True)
                    masalar.yay(oda, request.sid)
                    return {'tamam': True}
                if sonuc != 'tamam':
                    return {'yok': True}
                sonuc = {'tamam': True}
            if 'hata' not in sonuc:
                masalar.yay(oda)
            return sonuc

    return {'masalar': masalar, 'yollar': [b['yol'] for b in OYUNLAR.values()]}
