"""Farklı modlardaki dört şıklı soruları tek biçime getirir (Yanlışlarım ve Sınıf modu kullanır).

sorular(oyun, icerik, Soru) -> [{anahtar, soru, resim, emoji, secenekler, dogru, not}]
anahtar: istemcinin soruyu bildirirken kullandığı kısa kimlik; içerik değişirse değişir.
"""
import hashlib
import random

MODLAR = ('coktan_secmeli', 'emojiden_bil', 'klasik_test', 'normal')


def _anahtar(*parcalar):
    return hashlib.sha1('|'.join(str(p or '') for p in parcalar).encode('utf-8')).hexdigest()[:16]


def sorular(oyun, icerik, Soru):
    liste, en = [], (oyun.dil or 'tr') == 'en'
    if oyun.oyun_modu == 'coktan_secmeli':
        for s in icerik.get('sorular') or []:
            secenekler = [str(x) for x in s.get('secenekler') or []]
            if s.get('dogru') in secenekler:
                liste.append(dict(anahtar=_anahtar(s.get('soru'), s.get('resim'), s['dogru']), soru=s.get('soru') or '',
                                  resim=s.get('resim') or '', emoji='', secenekler=secenekler, dogru=s['dogru'], **{'not': s.get('not') or ''}))
    elif oyun.oyun_modu == 'emojiden_bil':
        ham = icerik.get('sorular') or []
        cevaplar = list(dict.fromkeys([s.get('cevap') for s in ham if s.get('cevap')] + list(icerik.get('yedek') or [])))
        for s in ham:
            if not s.get('cevap') or not s.get('emoji'):
                continue
            k = _anahtar(s['emoji'], s['cevap'])
            rnd = random.Random(k)          # yanlış şıklar aynı soruda hep aynı kalır
            digerleri = [c for c in cevaplar if c != s['cevap']]
            secenekler = [s['cevap']] + rnd.sample(digerleri, min(3, len(digerleri)))
            rnd.shuffle(secenekler)
            liste.append(dict(anahtar=k, soru='Which one is it?' if en else 'Bu emojiler neyi anlatıyor?', resim='', emoji=s['emoji'],
                              secenekler=secenekler, dogru=s['cevap'], **{'not': ''}))
    elif oyun.oyun_modu in ('klasik_test', 'normal'):
        for s in Soru.query.filter_by(oyun_id=oyun.id).order_by(Soru.id).all():
            secenekler = list(dict.fromkeys(p.strip() for p in str(s.secenekler or '').split(',') if p.strip()))
            dogru = (s.dogru_cevap or '').strip()
            if dogru not in secenekler or len(secenekler) < 2:
                continue
            metin = oyun.oyun_modu == 'klasik_test'
            liste.append(dict(anahtar=_anahtar('s', s.id), soru=(s.resim_url or '') if metin else oyun.baslik,
                              resim='' if metin else (s.resim_url or '').split(',')[0], emoji='', secenekler=secenekler, dogru=dogru, **{'not': ''}))
    return liste


def istemci_anahtarlari(oyun, icerik, Soru):
    """Oyun sayfasının bildirdiği kimlik -> havuzdaki anahtar. İçerikli modlarda soru sırası, diğerlerinde Soru.id."""
    if oyun.oyun_modu == 'coktan_secmeli':
        return {str(i): _anahtar(s.get('soru'), s.get('resim'), s.get('dogru')) for i, s in enumerate(icerik.get('sorular') or [])}
    if oyun.oyun_modu == 'emojiden_bil':
        return {str(i): _anahtar(s.get('emoji'), s.get('cevap')) for i, s in enumerate(icerik.get('sorular') or [])}
    return {str(i): _anahtar('s', i) for (i,) in Soru.query.filter_by(oyun_id=oyun.id).with_entities(Soru.id).all()}
