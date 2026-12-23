"""Herkese açık yerlerde görünen misafir adlarının denetimi (sıralama, canlı oda, günün şampiyonu)."""
import re

_KOK = ('amcik amcık orospu orosbu yarrak yarak sikis sikiş siktir sikerim sikeyim sokayim sokayım pezevenk kahpe gavat ibne götveren gotveren '
        'amına amina amınako aminako anani ananı ananisk piç pic oç oc serefsiz şerefsiz kaltak yavsak yavşak fuck shit bitch cunt nigger nigga faggot whore '
        'rape hitler nazi porn porno penis vagina dick cock pussy slut').split()
_TAM = {'pic', 'oc', 'dick', 'cock', 'rape', 'nazi', 'shit', 'amina', 'anani', 'sik', 'am', 'got', 'mal', 'gay', 'isis', 'pkk'}      # kısa kökler yalnızca tek başına
_CEVIR = str.maketrans('çğıöşüâîû013457@$!', 'cgiosuaiuoieastasi')


def _sade(s):
    return s.replace('İ', 'i').replace('I', 'i').lower().replace('i̇', 'i').translate(_CEVIR)


_KOKLER = {_sade(k) for k in _KOK} - _TAM


def temizle(ad, sinir=20):
    """Boşluk, denetim karakteri ve linkleri ayıklar. Uygunsuzsa None döner."""
    ad = re.sub(r'[<>"\'`\\\x00-\x1f\x7f\u200b-\u200f\u202a-\u202e\u2066-\u2069]', '', ad if isinstance(ad, str) else '')
    ad = re.sub(r'\s+', ' ', ad).strip()[:sinir].strip()
    return ad if uygun(ad) else None


def uygun(ad):
    if len(re.sub(r'\W', '', ad)) < 2 or re.search(r'https?:|www\.|\.(com|net|org|io)\b', ad, re.I):
        return False
    s = _sade(ad)
    birlesik = re.sub(r'(.)\1+', r'\1', re.sub(r'[^a-z]', '', s))
    return not (set(re.findall('[a-z]+', s)) & _TAM or any(re.sub(r'(.)\1+', r'\1', k) in birlesik for k in _KOKLER))
