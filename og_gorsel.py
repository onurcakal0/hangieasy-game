"""Paylaşım önizleme görselleri (Open Graph, 1200x630 PNG).

WhatsApp / X / Discord'a yapıştırılan meydan okuma linki, testin genel kapağı yerine
"onur 12/15 yaptı. Geçebilir misin?" yazan bir kart gösterir. Kart sunucuda Pillow ile çizilir.

    GET /og/meydan/<oyun_id>.png?m=<token>     test meydan okuması
    GET /og/milyoner.png?r=<token>             Kim HE-Coin'er Olmak İster? sonucu

Token'lar imzalıdır (bkz. app._meydan_coz, milyoner.sonuc_coz); sahte skorla görsel üretilemez.
Font: DejaVu Sans (static/fonts, serbest lisans), Türkçe harfleri destekler.
"""
import io
import os
from collections import OrderedDict

from flask import abort, request, send_file

GEN, YUK = 1200, 630
KOYU = (26, 16, 51)
TURUNCU = (255, 159, 28)
PEMBE = (255, 61, 154)
ALTIN = (255, 207, 90)
BEYAZ = (255, 244, 236)
SOLUK = (201, 187, 230)
_ONBELLEK = OrderedDict()
_ONBELLEK_SINIR = 200


def _font(kalin, boyut):
    from PIL import ImageFont
    ad = 'DejaVuSans-Bold.ttf' if kalin else 'DejaVuSans.ttf'
    return ImageFont.truetype(os.path.join(os.path.dirname(__file__), 'static', 'fonts', ad), boyut)


def _satirlara_bol(cizim, metin, font, genislik, en_fazla=2):
    kelimeler, satirlar, satir = (metin or '').split(), [], ''
    for k in kelimeler:
        dene = (satir + ' ' + k).strip()
        if cizim.textlength(dene, font=font) <= genislik:
            satir = dene
        else:
            if satir:
                satirlar.append(satir)
            satir = k
        if len(satirlar) == en_fazla:
            break
    if satir and len(satirlar) < en_fazla:
        satirlar.append(satir)
    if len(satirlar) == en_fazla and ' '.join(satirlar) != ' '.join(kelimeler):
        son = satirlar[-1]
        while son and cizim.textlength(son + '…', font=font) > genislik:
            son = son[:-1]
        satirlar[-1] = son.rstrip() + '…'
    return satirlar


def _arka_plan(ust_renk, alt_renk):
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.new('RGB', (GEN, YUK), KOYU)
    katman = Image.new('RGB', (GEN, YUK), KOYU)
    d = ImageDraw.Draw(katman)
    d.ellipse((-260, -320, 620, 420), fill=ust_renk)
    d.ellipse((760, 300, 1500, 980), fill=alt_renk)
    katman = katman.filter(ImageFilter.GaussianBlur(160))
    return Image.blend(im, katman, 0.55)


def _kapak_ekle(im, yol, merkez, cap):
    """Yerel kapak görselini (static/...) daire içinde ekler; bulunamazsa sessizce geçer."""
    from PIL import Image, ImageDraw, ImageOps
    if not yol or not yol.startswith('/static/'):
        return
    dosya = os.path.join(os.path.dirname(__file__), yol.lstrip('/').split('?')[0])
    if not os.path.isfile(dosya):
        return
    try:
        ham = Image.open(dosya).convert('RGBA')
        zemin = Image.new('RGBA', ham.size, (42, 27, 82, 255))
        kapak = ImageOps.fit(Image.alpha_composite(zemin, ham).convert('RGB'), (cap, cap))
    except Exception:
        return
    maske = Image.new('L', (cap, cap), 0)
    ImageDraw.Draw(maske).ellipse((0, 0, cap, cap), fill=255)
    x, y = merkez[0] - cap // 2, merkez[1] - cap // 2
    halka = ImageDraw.Draw(im)
    halka.ellipse((x - 10, y - 10, x + cap + 10, y + cap + 10), fill=TURUNCU)
    halka.ellipse((x - 4, y - 4, x + cap + 4, y + cap + 4), fill=KOYU)
    im.paste(kapak, (x, y), maske)


def _marka(d):
    d.text((70, 58), 'Hangi', font=_font(True, 40), fill=TURUNCU)
    d.text((70 + d.textlength('Hangi', font=_font(True, 40)), 58), 'Easy', font=_font(True, 40), fill=PEMBE)
    d.text((GEN - 70, 70), 'hangieasy.com', font=_font(False, 26), fill=SOLUK, anchor='ra')


def kart_ciz(ust_etiket, buyuk_metin, baslik, alt_metin, kapak=None, renkler=(PEMBE, TURUNCU), vurgu=ALTIN):
    from PIL import ImageDraw
    im = _arka_plan(*renkler)
    d = ImageDraw.Draw(im)
    _marka(d)
    sol_gen = 700 if kapak else GEN - 140
    d.text((70, 150), ust_etiket, font=_font(True, 30), fill=SOLUK)
    boyut = 150
    while boyut > 60 and d.textlength(buyuk_metin, font=_font(True, boyut)) > sol_gen:
        boyut -= 6
    d.text((66, 190), buyuk_metin, font=_font(True, boyut), fill=vurgu)
    y = 200 + boyut + 20
    for satir in _satirlara_bol(d, baslik, _font(True, 44), sol_gen):
        d.text((70, y), satir, font=_font(True, 44), fill=BEYAZ)
        y += 56
    d.rounded_rectangle((70, YUK - 110, 70 + d.textlength(alt_metin, font=_font(True, 30)) + 56, YUK - 50),
                        radius=30, fill=TURUNCU)
    d.text((98, YUK - 80), alt_metin, font=_font(True, 30), fill=(27, 13, 0), anchor='lm')
    if kapak:
        _kapak_ekle(im, kapak, (GEN - 250, YUK // 2 + 20), 300)
    tampon = io.BytesIO()
    im.save(tampon, 'PNG', optimize=True)
    return tampon.getvalue()


def _gonder(anahtar, uret):
    veri = _ONBELLEK.get(anahtar)
    if veri is None:
        veri = uret()
        _ONBELLEK[anahtar] = veri
        if len(_ONBELLEK) > _ONBELLEK_SINIR:
            _ONBELLEK.popitem(last=False)
    else:
        _ONBELLEK.move_to_end(anahtar)
    yanit = send_file(io.BytesIO(veri), mimetype='image/png', max_age=86400)
    yanit.headers['Cache-Control'] = 'public, max-age=86400'
    return yanit


def rotalari_kur(app, db, Oyun, limiter, meydan_coz, milyoner_sonuc_coz):

    @app.route('/og/meydan/<int:oyun_id>.png')
    @limiter.limit('120 per minute')
    def og_meydan(oyun_id):
        oyun = db.session.get(Oyun, oyun_id)
        token = request.args.get('m', '')
        meydan = meydan_coz(token, oyun_id) if oyun else None
        if not meydan:
            abort(404)
        en = (oyun.dil or 'tr') == 'en'
        if meydan['birim'] in ('sonuc', 'metin'):
            skor = meydan['metin']
        elif meydan['toplam']:
            skor = '%d/%d' % (meydan['dogru'], meydan['toplam'])
        else:
            skor = '{:,}'.format(meydan['skor']).replace(',', '.' if not en else ',')
        if meydan['birim'] == 'sonuc':
            ust = ('%s got' if en else '%s bu testte') % meydan['isim']
            alt = 'What will you get?' if en else 'Sen ne çıkacaksın?'
        else:
            ust = ('%s scored' if en else '%s bu testte') % meydan['isim']
            alt = 'Can you beat it? ⚔' if en else 'Geçebilir misin? ⚔'
        return _gonder(('m', oyun_id, token),
                       lambda: kart_ciz(ust, skor, oyun.baslik, alt, kapak=oyun.resim_url))

    @app.route('/og/milyoner.png')
    @limiter.limit('120 per minute')
    def og_milyoner():
        token = request.args.get('r', '')
        s = milyoner_sonuc_coz(token)
        if not s:
            abort(404)
        tutar = '{:,}'.format(s['kazanc']).replace(',', '.')
        return _gonder(('y', token), lambda: kart_ciz(
            '%s · %d/15 soru' % (s['isim'], s['seviye']), tutar, "Kim HE-Coin'er Olmak İster?",
            'Sen kaç soru gidebilirsin?', renkler=((70, 90, 255), (140, 60, 255))))
