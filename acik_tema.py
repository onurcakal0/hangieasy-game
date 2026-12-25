"""Açık (gündüz) tema: sayfa tarayıcıya gitmeden renkleri görevine göre çevirir.

Şablonlar koyu tema için yazılı ve yüzlerce sabit renk içeriyor. Ayrı bir açık stil dosyası tutmak
yerine, `he_tema=acik` çerezi olan ziyaretçiye giden HTML ve CSS'teki renkler burada çevrilir:

    zemin  (background, fill)     koyu mor -> açık lila / beyaz; canlı renkler (turuncu düğme) aynen kalır
    yazı   (color)                açık -> koyu; canlı renkler okunana kadar koyulaşır (en az 4.6:1)
    çizgi  (border, outline)      koyu çizgi -> açık lila
    gölge  (box/text-shadow)      siyah gölge -> hafif mor

Canlı renkli bir zeminle aynı kuraldaki yazı rengi değişmez (turuncu düğmenin yazısı gibi).
CSS değişkenleri üç göreve ayrılır: --x (zemin), --x--t (yazı), --x--l (çizgi).
Otomatik kuralın yetmediği yerler static/css/acik_ek.css'te elle düzeltilir.
Koyu temada bu dosyanın hiçbir etkisi yoktur.
"""
import hashlib
import math
import os
import re
from functools import lru_cache

from flask import Response, abort, g, request
from markupsafe import Markup

CEREZ = 'he_tema'
ZEMIN_ORNEK = (233, 224, 246)      # yazı kontrastı bu zemine göre hesaplanır (en koyu açık yüzey)
# Kendi markası / tam ekran görsel deneyimi olan sayfalar koyu kalır
HARIC_UC = {'komplike_futbol', 'hangi_hikaye', 'web_hikaye', 'kiraathane_masasi'}
HARIC_YOL = ('/komplike', '/eposta')
# Rengi çizimin kendisi olan kurallar: hiç dokunulmaz
KORU_SECICI = re.compile(r'cerceve-(?:frame|siber|cehennem)|he-av-harf|\.ya-|\.yt-|\.yb-(?:zarf|yazi|isimlik|havai|sahne)|'
                         r'\.slide-(?:katman|baslik|aciklama)|\.hk(?![-\w])|\.hk-ust|\.(?:my-)?amblem|\.joker|#yg-|hh-promo|kf-(?:wrap|kart|promo)|sidebar-link-(?:hh|kf)|komplike-minimal')

RENK = re.compile(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b|(?:rgba?|hsla?)\(\s*[-\d.][^()]*\)|'
                  r'(?<![-\w#.])(?:white|black|gray|grey|silver|lightgray|darkgray|red|green|orange|gold|yellow|cyan)(?![-\w(])', re.I)
ADLAR = {'white': (255, 255, 255), 'black': (0, 0, 0), 'gray': (128, 128, 128), 'grey': (128, 128, 128),
         'silver': (192, 192, 192), 'lightgray': (211, 211, 211), 'darkgray': (169, 169, 169), 'red': (255, 0, 0),
         'green': (0, 128, 0), 'orange': (255, 165, 0), 'gold': (255, 215, 0), 'yellow': (255, 255, 0), 'cyan': (0, 255, 255)}


# ------------------------------------------------------------------ renk hesabı
def _coz(s):
    s = s.strip().lower()
    if s in ADLAR:
        return ADLAR[s] + (1.0,)
    if s[0] == '#':
        h = s[1:]
        if len(h) in (3, 4):
            h = ''.join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (int(h[6:8], 16) / 255 if len(h) == 8 else 1.0,)
    p = re.split(r'[\s,/]+', s[s.index('(') + 1:-1].strip())
    try:
        a = 1.0 if len(p) < 4 else (float(p[3][:-1]) / 100 if p[3].endswith('%') else float(p[3]))
        if s.startswith('hsl'):
            import colorsys
            h = float(re.sub(r'deg$', '', p[0])) / 360 % 1
            r = colorsys.hls_to_rgb(h, float(p[2].strip('%')) / 100, float(p[1].strip('%')) / 100)
            return tuple(round(x * 255) for x in r) + (a,)
        return tuple(round(float(x[:-1]) * 2.55 if x.endswith('%') else float(x)) for x in p[:3]) + (a,)
    except (ValueError, IndexError):
        return None


def _dog(c):
    c /= 255
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4


def _oklch(rgb):
    r, gr, b = map(_dog, rgb)
    l = (.4122214708 * r + .5363325363 * gr + .0514459929 * b) ** (1 / 3)
    m = (.2119034982 * r + .6806995451 * gr + .1073969566 * b) ** (1 / 3)
    s = (.0883024619 * r + .2817188376 * gr + .6299787005 * b) ** (1 / 3)
    L = .2104542553 * l + .7936177850 * m - .0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + .4505937099 * s
    B = .0259040371 * l + .7827717662 * m - .8086757660 * s
    return L, math.hypot(A, B), math.atan2(B, A)


def _rgb(L, C, h):
    """oklch -> rgb; ekran dışına taşan canlılık kısılır."""
    for _ in range(30):
        A, B = C * math.cos(h), C * math.sin(h)
        l = (L + .3963377774 * A + .2158037573 * B) ** 3
        m = (L - .1055613458 * A - .0638541728 * B) ** 3
        s = (L - .0894841775 * A - 1.2914855480 * B) ** 3
        v = (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s,
             -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
             -.0041960863 * l - .7034186147 * m + 1.7076147010 * s)
        if all(-.0005 <= x <= 1.0005 for x in v):
            break
        C *= .92
    return tuple(max(0, min(255, round(255 * (12.92 * x if x <= .0031308 else 1.055 * max(x, 0) ** (1 / 2.4) - .055)))) for x in v)


def _isik(rgb):
    r, gr, b = map(_dog, rgb)
    return .2126 * r + .7152 * gr + .0722 * b


def kontrast(a, b):
    x, y = sorted((_isik(a), _isik(b)))
    return (y + .05) / (x + .05)


def _yaz(rgb, a=1.0):
    return '#%02x%02x%02x' % tuple(rgb) if a >= .995 else 'rgba(%d, %d, %d, %s)' % (*rgb, ('%.3f' % a).rstrip('0').rstrip('.') or '0')


MOR = 5.13       # sitenin mor tonu (radyan)


@lru_cache(8192)
def yazi_rengi(s, oran=4.6):
    c = _coz(s)
    if not c or c[3] == 0:
        return s
    rgb, a = c[:3], c[3]
    L, C, h = _oklch(rgb)
    if kontrast(rgb, ZEMIN_ORNEK) >= oran:
        return s
    if C < .085:                                   # nötr yazı: açıklık sırası korunarak ters çevrilir
        yeni = _rgb(max(.25, min(.5, 1.14 - .88 * L)), .07 if L > .7 else .05, MOR)
        a = 1.0 if a >= .995 else min(1.0, .55 + a * .5)
    else:
        yeni, a = rgb, max(a, .9)
        while kontrast(yeni, ZEMIN_ORNEK) < oran and L > .2:
            L -= .012
            yeni = _rgb(L, C, h)
    return _yaz(yeni, a)


def _canli_kalir(rgb, a):
    """Bu zemin açık temada da aynen kalır mı? (canlı düğmeler, açık renkli rozetler)"""
    L, C, _ = _oklch(rgb)
    return a >= .6 and (L >= .62 or (C >= .1 and L >= .43) or (C >= .15 and L >= .37))


@lru_cache(8192)
def zemin_rengi(s):
    c = _coz(s)
    if not c or c[3] == 0:
        return s
    rgb, a = c[:3], c[3]
    if _canli_kalir(rgb, a):
        return s
    L, C, h = _oklch(rgb)
    if L > .8 and C < .06:                         # beyaz cam -> mor dokunuş
        return _yaz((88, 40, 160), min(.22, a * .85))
    if L >= .43 and C >= .06:                      # canlı renkli hafif dolgu
        return _yaz(rgb, min(.5, a * 1.15))
    if a < .6 and C < .03:                         # siyah gölge dolgu -> çok hafif mor
        return _yaz((88, 40, 160), a * .16)
    if C < .025 and L > .3:                        # gri dolgu
        return _yaz(_rgb(.905, .02, MOR), a)
    if C < .025:                                   # siyah / siyaha yakın
        return _yaz(_rgb(.955 if L < .22 else .965, .014, MOR), a if a >= .995 else max(a, .8))
    if C >= .1 and L > .3:                         # koyu ama canlı -> kendi tonunun pasteli
        return _yaz(_rgb(.93, .045, h), max(a, .85))
    yeni = _rgb(max(.945, min(1.0, .957 + (L - .21) * .5)), min(.022, C * .22), MOR if C < .1 else h)
    return _yaz(yeni, a if a >= .995 else max(a, .8))


@lru_cache(8192)
def cizgi_rengi(s):
    c = _coz(s)
    if not c or c[3] == 0:
        return s
    rgb, a = c[:3], c[3]
    L, C, h = _oklch(rgb)
    if L > .8 and C < .06:
        return s if a > .7 else _yaz((88, 40, 160), min(.36, a * 1.35))
    if L < .52 and C < .17:
        return _yaz(_rgb(.868 if L < .4 else .8, .045 if C > .02 else .025, MOR if C < .1 else h), a) if C > .012 or L > .2 \
            else _yaz((88, 40, 160), min(.3, a * .5))
    return s if a >= .6 else _yaz(rgb, min(1.0, a * 1.4))


@lru_cache(8192)
def golge_rengi(s):
    c = _coz(s)
    if not c:
        return s
    L, C, _ = _oklch(c[:3])
    if L < .4:
        return _yaz((74, 38, 130), c[3] * .3)
    return s if C < .05 else _yaz(c[:3], c[3] * .55)


# ------------------------------------------------------------------ CSS dönüşümü
YAZI = {'color', '-webkit-text-fill-color', 'caret-color', 'text-decoration-color', 'text-decoration'}
CIZGI = re.compile(r'^(?:border(?!-radius|-image|-spacing|-collapse)|outline|column-rule|stroke|-webkit-text-stroke|scrollbar-color)')
ZEMIN = {'background', 'background-color', 'background-image', 'fill', 'accent-color', 'stop-color'}
DEG = re.compile(r'var\(\s*(--[\w-]+)')


def _cevir(deger, fn):
    if 'url(' not in deger:
        return RENK.sub(lambda m: fn(m[0]), deger)
    return ''.join(p if p.startswith('url(') else RENK.sub(lambda m: fn(m[0]), p)
                   for p in re.split(r'(url\((?:"[^"]*"|\'[^\']*\'|[^)]*)\))', deger))


def _rol(deger, ek):
    """var(--x) -> var(--x--t, var(--x)): değişkenin bu görevdeki karşılığı."""
    cikti, i = '', 0
    for m in DEG.finditer(deger):
        if m.start() < i:
            continue
        d, j = 0, m.start() + 3
        while j < len(deger):
            d += {'(': 1, ')': -1}.get(deger[j], 0)
            j += 1
            if d == 0:
                break
        ic = deger[m.end():j - 1]                     # ", yedek" kısmı
        if ic.strip().startswith(','):
            yedek = ic.strip()[1:].strip()
            fn = yazi_rengi if ek == '--t' else cizgi_rengi
            kopya = 'var(%s%s, var(%s, %s))' % (m[1], ek, m[1], _rol(_cevir(yedek, fn), ek))
        else:
            kopya = 'var(%s%s, var(%s))' % (m[1], ek, m[1])
        cikti += deger[i:m.start()] + kopya
        i = j
    return cikti + deger[i:]


def _ozgun(deger):
    """Rengi korunan kurallarda değişkenin koyu temadaki asıl değeri kullanılır."""
    if 'var(' not in deger:
        return deger
    deger = re.sub(r'var\(\s*(--[\w-]+)\s*\)', r'var(\1--o, var(\1))', deger)
    return re.sub(r'var\(\s*(--[\w-]+?)\s*,(?! var\(\1\))', r'var(\1--o,', deger)


def _bol(govde):
    """Bildirimleri ; ile böler (parantez ve tırnak içi hariç)."""
    parca, d, t, son = [], 0, None, 0
    for i, c in enumerate(govde):
        if t:
            t = None if c == t else t
        elif c in '"\'':
            t = c
        elif c == '(':
            d += 1
        elif c == ')':
            d -= 1
        elif c == ';' and d <= 0:
            parca.append(govde[son:i])
            son = i + 1
    parca.append(govde[son:])
    return parca


def _cozum(deger, degiskenler, derin=0):
    """var(--x) yerine bilinen değerini koyar (yalnızca karar vermek için)."""
    if derin > 4 or 'var(' not in deger:
        return deger
    return _cozum(re.sub(r'var\(\s*(--[\w-]+)\s*(?:,([^()]*(?:\([^()]*\))?[^()]*))?\)',
                         lambda m: degiskenler.get(m[1], m[2] or ''), deger), degiskenler, derin + 1)


def _zemin_kalir(deger, degiskenler):
    renkler = [_coz(x) for x in RENK.findall(_cozum(deger, degiskenler))]
    dolu = [c for c in renkler if c and c[3] >= .6]
    if not dolu:
        return False
    kalan = [c for c in dolu if _canli_kalir(c[:3], c[3])]
    if len(kalan) == len(dolu):
        return True
    # canlı bir gradyanın koyu ucu: bütün geçiş aynen kalsın
    return 'linear-gradient' in deger and len(kalan) * 2 >= len(dolu) and all(_oklch(c[:3])[1] >= .07 for c in dolu)


KOYU_MUREKKEP = (31, 16, 48)


def _duraklar(deger, degiskenler):
    return [c[:3] for c in map(_coz, RENK.findall(_cozum(deger, degiskenler))) if c and c[3] >= .6]


def _murekkep(deger, zemin, degiskenler):
    """Rengi korunan parlak zeminde yazı: asıl renk seçilmiyorsa koyu mürekkep daha iyiyse o kullanılır."""
    c = _duraklar(deger, degiskenler)
    if not c or not zemin:
        return None
    asil, koyu = (min(kontrast(x, z) for z in zemin) for x in (c[0], KOYU_MUREKKEP))
    return _yaz(KOYU_MUREKKEP) if asil < 3.2 and koyu > asil else None


def govde_cevir(govde, degiskenler, secici=''):
    parcalar, bilgi = _bol(govde), []
    kalir, kirpik = False, False
    for p in parcalar:
        ad, _, deger = p.partition(':')
        ad = ad.strip().lower()
        bilgi.append((ad, deger))
        if ad in ('background', 'background-color', 'background-image') and _zemin_kalir(deger, degiskenler):
            kalir = True
        if ad.endswith('background-clip') and 'text' in deger:
            kirpik = True
    if kirpik:
        kalir = False
    zemin = [z for ad, dg in bilgi if ad in ('background', 'background-color', 'background-image')
             for z in _duraklar(dg, degiskenler)] if kalir else []
    cikti = []
    for p, (ad, deger) in zip(parcalar, bilgi):
        if not deger:
            cikti.append(p)
            continue
        bas = p[:p.index(':') + 1]
        if ad.startswith('--'):
            if RENK.search(deger) or 'var(' in deger:
                cikti.append(bas + _cevir(deger, zemin_rengi))
                cikti.append('%s--o:%s' % (ad, _ozgun(deger)))
                cikti.append('%s--t:%s' % (ad, _rol(_cevir(deger, yazi_rengi), '--t')))
                cikti.append('%s--l:%s' % (ad, _rol(_cevir(deger, cizgi_rengi), '--l')))
            else:
                cikti.append(p)
        elif ad in YAZI:
            koyu = _murekkep(deger, zemin, degiskenler) if kalir and ad != 'caret-color' else None
            cikti.append(bas + koyu + (' !important' if '!important' in deger else '') if koyu else
                         _ozgun(p) if kalir else bas + _rol(_cevir(deger, yazi_rengi), '--t'))
        elif ad in ZEMIN:
            if kirpik:                                 # degrade yazı: başlık boyunda, 3.2:1 yeter
                cikti.append(bas + _rol(_cevir(deger, lambda s: yazi_rengi(s, 3.2)), '--t'))
            else:
                cikti.append(_ozgun(p) if kalir and ad != 'fill' else bas + _cevir(deger, zemin_rengi))
        elif ad == 'text-shadow':
            cikti.append(p if kalir else bas + (' none !important' if '!important' in deger else ' none'))
        elif ad.endswith('box-shadow'):
            cikti.append(bas + _cevir(deger, golge_rengi))
        elif CIZGI.match(ad):
            cikti.append(bas + _rol(_cevir(deger, cizgi_rengi), '--l'))
        else:
            cikti.append(p)
    # koyu tonlu canlı zemin, yazı rengi yazılmamış: koyu temada beyaz devralınıyordu
    if zemin and not any(ad == 'color' for ad, _ in bilgi) \
            and min(kontrast((255, 255, 255), z) for z in zemin) > min(kontrast(KOYU_MUREKKEP, z) for z in zemin):
        cikti.append('color:#fff')
    return ';'.join(cikti)


KURAL = re.compile(r'([^{}]*)\{([^{}]*)\}')
TANIM = re.compile(r'(--[\w-]+)\s*:\s*([^;{}]+)')


def css_cevir(css, degiskenler=None):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    degiskenler = dict(degiskenler or {}, **{m[1]: m[2].strip() for m in TANIM.finditer(css)})
    return KURAL.sub(lambda m: _ozgun(m[0]) if KORU_SECICI.search(m[1]) else
                     '%s{%s}' % (m[1], govde_cevir(m[2], degiskenler, m[1])), css)


_stil_onbellek = {}


def _stil(css, degiskenler):
    anahtar = hashlib.md5((css + repr(sorted(degiskenler.items()))).encode()).digest()
    if anahtar not in _stil_onbellek:
        if len(_stil_onbellek) > 600:
            _stil_onbellek.clear()
        _stil_onbellek[anahtar] = css_cevir(css, degiskenler)
    return _stil_onbellek[anahtar]


@lru_cache(4096)
def _satir_ici(govde):
    yeni = govde_cevir(govde, _ORTAK)
    # style="background:#333": yazı rengi sınıftan beyaz geliyordu; zemin açıldıysa yazı da koyulaşsın
    z = re.search(r'(?:^|;)\s*background(?:-color)?\s*:([^;]+)', govde)
    c = _coz(RENK.search(z[1])[0]) if z and RENK.search(z[1]) else None
    if c and c[3] >= .9 and _oklch(c[:3])[0] < .5 and not _zemin_kalir(z[1], _ORTAK) \
            and not re.search(r'(?:^|;)\s*color\s*:', govde):
        yeni = yeni.rstrip('; ') + ';color:#2c2148'
    return yeni


_ORTAK = {}
_STIL = re.compile(r'(<style[^>]*>)(.*?)(</style>)', re.S | re.I)
_ATTR = re.compile(r'(\bstyle=)(\\?["\'])(.*?)(\2)', re.S)
_JS = re.compile(r'(\.style\.(color|background|backgroundColor|borderColor)\s*=\s*)([^;\n]+)')
_LINK = re.compile(r'/static/css/([\w-]+)\.css(\?v=\w+)?')


def html_cevir(html, surum):
    degiskenler = dict(_ORTAK)
    for m in _STIL.finditer(html):
        degiskenler.update((d[1], d[2].strip()) for d in TANIM.finditer(m[2]))
    parca, son = [], 0
    for m in _STIL.finditer(html):
        parca += [_govde(html[son:m.start()]), m[1], _stil(m[2], degiskenler), m[3]]
        son = m.end()
    parca.append(_govde(html[son:]))
    html = ''.join(parca)
    html = _LINK.sub(lambda m: '/acik-tema/%s.css?v=%s' % (m[1], surum), html)
    html = re.sub(r'<html\b', '<html data-tema="acik"', html, count=1)
    html = re.sub(r'(<meta name="theme-color" content=")[^"]*', r'\1#f6f0fd', html)
    return html.replace('</head>', '<link rel="stylesheet" href="/acik-tema/ek.css?v=%s">\n</head>' % surum, 1)


def _govde(html):
    def js(m):
        # hemen ardından yazıya kırpılıyorsa bu bir zemin değil, yazı rengidir
        if m[2] == 'background' and re.search(r'ackgroundClip\s*=\s*["\']text', html[m.end():m.end() + 160]):
            return m[1] + _cevir(m[3], yazi_rengi)
        fn = {'color': yazi_rengi, 'borderColor': cizgi_rengi}.get(m[2], zemin_rengi)
        return m[1] + (m[3] if m[2].startswith('background') and _zemin_kalir(m[3], _ORTAK) else _cevir(m[3], fn))
    html = _ATTR.sub(lambda m: m[1] + m[2] + (_satir_ici(m[3]) if RENK.search(m[3]) or 'var(' in m[3] else m[3]) + m[4], html)
    return _JS.sub(js, html)


# ------------------------------------------------------------------ Flask bağlantısı
def kur(app):
    klasor = os.path.join(app.static_folder, 'css')
    with open(os.path.join(klasor, 'theme.css'), encoding='utf-8') as f:
        _ORTAK.update((m[1], m[2].strip()) for m in TANIM.finditer(f.read()))
    ozet = hashlib.md5()
    for yol in [__file__] + sorted(os.path.join(klasor, d) for d in os.listdir(klasor) if d.endswith('.css')):
        with open(yol, 'rb') as f:
            ozet.update(f.read())
    surum = ozet.hexdigest()[:10]

    def uygun():
        return not (getattr(g, 'he_embed', False) or request.endpoint in HARIC_UC or request.path.startswith(HARIC_YOL))

    def acik_mi():
        return request.cookies.get(CEREZ) == 'acik' and uygun()

    def tema_head():
        """Tema düğmesi; seo_head ve pwa_head içinden çağrılır, sayfada bir kez basılır."""
        if getattr(g, 'tema_basildi', False) or not uygun():
            return ''
        g.tema_basildi = True
        from flask import url_for
        return Markup('<script src="%s" defer></script>') % url_for('static', filename='js/tema.js')

    app.jinja_env.globals.update(tema_head=tema_head, acik_tema=acik_mi)

    @app.route('/acik-tema/<dosya>.css')
    def acik_tema_css(dosya):
        ad = 'acik_ek' if dosya == 'ek' else dosya
        yol = os.path.join(klasor, ad + '.css')
        if not re.fullmatch(r'[\w-]+', dosya) or not os.path.isfile(yol):
            abort(404)
        with open(yol, encoding='utf-8') as f:
            css = f.read()
        yanit = Response(css if dosya == 'ek' else _stil(css, _ORTAK), mimetype='text/css')
        yanit.headers['Cache-Control'] = 'public, max-age=31536000' if request.args.get('v') == surum else 'no-cache'
        return yanit

    @app.after_request
    def acik_tema_uygula(yanit):
        if yanit.mimetype != 'text/html' or yanit.direct_passthrough:
            return yanit
        yanit.vary.add('Cookie')
        if acik_mi():
            html = yanit.get_data(as_text=True)
            try:
                yanit.set_data(html_cevir(html, surum))
            except Exception as e:           # tema yüzünden sayfa asla düşmesin: koyu hâli gider
                print(f"⚠️ Açık tema uygulanamadı ({request.path}): {e!r}")
        return yanit
