"""Testlerden 20 saniyelik dikey video (1080x1920) üretir: iki soru çözülür, üçüncüsünün cevabı sitede kalır.

    python3 scripts/video_uret.py            hepsi (buyume.VIDEOLAR ve VIDEOLAR_EN)
    python3 scripts/video_uret.py v1 e3      yalnızca bunlar

Çıktı: videolar/ (git'e girmez). Gerekenler: Google Chrome, ffmpeg, Pillow, numpy, websocket-client, internet (yazı tipi).
"""
import base64
import html
import io
import json
import os
import random
import subprocess
import sys
import tempfile
import time
import urllib.request
import wave
from multiprocessing import Pool

import numpy as np
import websocket
from PIL import Image, ImageDraw

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
CIKTI = os.path.join(KOK, 'videolar')
KROM = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
W, H, FPS = 1080, 1920, 30
# (başlangıç, cevap anı, bitiş): üçüncü sorunun cevabı gösterilmez
SORULAR = [(0, 4.2, 5.6), (5.6, 9.8, 11.2), (11.2, None, 15.6)]
SON = 20
CUBUK = (90, 1492, 990, 1512)
SECIM = {'Türk Futbol Tarihi: 10/10 Zor': (1, 5, 0)}        # elle seçilen sorular; ötekilerde sıra lisansa göre

STIL = '''<meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Instrument+Sans:wght@400..700&display=block" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;position:relative;color:#fff4ec;font-family:'Instrument Sans';background:radial-gradient(70% 40% at 0 0,#7a0b56,transparent),radial-gradient(70% 40% at 100% 100%,#14506a,transparent),#1a1033}
.k{position:absolute;left:90px;right:90px;top:170px;height:200px;display:grid;place-items:center;text-align:center;font:900 76px/1.08 Archivo;text-wrap:balance}
.o{position:absolute;left:90px;right:90px;top:400px;height:600px;border-radius:36px;overflow:hidden;background:#150d2b;display:grid;place-items:center}
.o img{width:100%;height:600px;object-fit:contain}.o.e{font-size:190px;letter-spacing:12px}.o.m{padding:50px;font:800 62px/1.25 Archivo;text-align:center;background:#261847;border:3px solid #4a3580}
.t{position:absolute;left:90px;right:90px;top:1005px;font-size:24px;color:#a897cc;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.s{position:absolute;left:90px;right:90px;top:1042px;height:64px;text-align:center;font-weight:700;font-size:40px;color:#c9bbe6;white-space:nowrap}
.c{position:absolute;left:90px;right:90px;top:1124px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.c div{height:160px;padding:12px 24px;border-radius:28px;background:#261847;border:4px solid #4a3580;display:grid;place-items:center;text-align:center;font-weight:700;font-size:40px;line-height:1.12}
.c .d{background:#14503a;border-color:#3ddc97}.c .y{opacity:.35}.b{position:absolute;left:0;right:0;top:1545px;text-align:center;font:900 44px Archivo;color:#ff9f1c}
.f{position:absolute;left:80px;right:80px;top:430px;text-align:center}.f h1{font:900 104px/1.05 Archivo;text-wrap:balance}.f p{margin:44px 0 60px;font-size:50px;line-height:1.35;color:#c9bbe6;text-wrap:balance}
.f b{display:inline-block;padding:44px 56px;border-radius:44px;background:#ff9f1c;color:#2a1300;font:900 82px/1 Archivo;white-space:nowrap}.f small{display:block;margin-top:44px;font-size:42px;color:#3de0ff;font-weight:700}
</style>'''
SIGDIR = '''document.querySelectorAll('.k,.o.m,.s,.c div,.f b').forEach(e=>{let n=parseFloat(getComputedStyle(e).fontSize);while((e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2||(e.tagName=='B'&&e.offsetWidth>920))&&n>22)e.style.fontSize=(n-=2)+'px'})'''


def testler():
    import yeni_modlar
    return {t['baslik']: t for t in yeni_modlar.VARSAYILAN_TESTLER}


def sorulari_sec(test):
    ic, r = test['icerik'], random.Random(test['baslik'])
    if test['oyun_modu'] == 'emojiden_bil':
        havuz = list(dict.fromkeys([s['cevap'] for s in ic['sorular']] + list(ic.get('yedek') or [])))
        liste = [dict(soru='', emoji=s['emoji'], dogru=s['cevap'], secenekler=[s['cevap']] + r.sample([h for h in havuz if h != s['cevap']], 3))
                 for s in ic['sorular'][:3]]
    else:
        s = ic['sorular']
        # Paylaşım şartı olmayan lisanslar (kamu malı, CC0, CC BY) önce gelir
        sira = SECIM.get(test['baslik']) or sorted(range(len(s)), key=lambda i: ('SA' in s[i].get('lisans', ''), i))[:3]
        liste = [dict(s[i]) for i in sira]
    for s in liste:
        s['secenekler'] = r.sample(list(s['secenekler']), 4)
    return liste


def kare_html(kanca, s, cevap, en=False):
    k = html.escape
    if s.get('emoji'):
        orta = '<div class="o e">%s</div>' % k(s['emoji'])
    elif s.get('resim'):
        orta = '<div class="o"><img src="file://%s"></div><div class="t">%s</div>' % (
            KOK + s['resim'], k(('Photo' if en else 'Foto') + ': %s · %s · Wikimedia Commons' % (s.get('kredi', '')[:60], 'Public domain' if en and s.get('lisans') == 'Kamu malı' else s.get('lisans', ''))))
    else:
        orta = '<div class="o m">%s</div>' % k(s['soru'])
    soru = s['soru'] if s.get('resim') else ''
    sik = ''.join('<div class="%s">%s</div>' % (('d' if c == s['dogru'] else 'y') if cevap else '', k(c)) for c in s['secenekler'])
    return STIL + '<div class=k>%s</div>%s<div class=s>%s</div><div class=c>%s</div><div class=b>HangiEasy</div>' % (k(kanca), orta, k(soru), sik)


def son_html(kod, n, en):
    return STIL + '<div class=f><h1>%s</h1><p>%s</p><b>hangieasy.com/%s</b><small>%s</small></div>' % (
        ('What’s the answer?', 'Play the rest and send me your score', kod, '%d questions · free · no sign-up' % n) if en else
        ('Sence cevap ne?', 'Doğrusu sitede. Skorunu yorumlara yaz', kod, '%d soru · ücretsiz · üyelik yok' % n))


class Krom:
    def __init__(self):
        self.klasor = tempfile.mkdtemp(prefix='hevideo')
        self.p = subprocess.Popen([KROM, '--headless=new', '--remote-debugging-port=9499', '--remote-allow-origins=*', '--user-data-dir=' + self.klasor,
                                   '--allow-file-access-from-files', 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                sayfa = next(x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9499/json')) if x['type'] == 'page')
                break
            except (OSError, StopIteration):
                time.sleep(.2)
        self.w, self.n = websocket.create_connection(sayfa['webSocketDebuggerUrl'], timeout=60), 0
        self.y('Emulation.setDeviceMetricsOverride', width=W, height=H, deviceScaleFactor=1, mobile=False)

    def y(self, m, **p):
        self.n += 1
        self.w.send(json.dumps(dict(id=self.n, method=m, params=p)))
        while True:
            r = json.loads(self.w.recv())
            if r.get('id') == self.n:
                return r.get('result', {})

    def js(self, e):
        return self.y('Runtime.evaluate', expression=e, awaitPromise=True, returnByValue=True).get('result', {}).get('value')

    def kare(self, metin):
        yol = os.path.join(self.klasor, 'k.html')
        open(yol, 'w', encoding='utf8').write(metin)
        self.y('Page.navigate', url='file://' + yol)
        for _ in range(200):
            if self.js("location.protocol=='file:'&&document.readyState=='complete'"):
                break
            time.sleep(.05)
        self.js('document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))))')
        if not self.js("document.fonts.check('900 20px Archivo')&&[...document.images].every(i=>i.naturalWidth)"):
            raise RuntimeError('yazı tipi ya da fotoğraf yüklenmedi')
        self.js(SIGDIR)
        return base64.b64decode(self.y('Page.captureScreenshot', format='png')['data'])


def ses(yol):
    """Saniye tıkları, doğru cevap çanı ve geçiş sesi; tamamı burada üretilir, telifli müzik yok."""
    hz = 44100
    d = np.zeros(SON * hz)

    def ekle(t, frekans, sure, guc):
        x = np.arange(int(sure * hz)) / hz
        i = int(t * hz)
        d[i:i + len(x)] += guc * np.sin(2 * np.pi * frekans * x) * np.exp(-x * 5 / sure)
    for bas, cevap, bit in SORULAR:
        for i in range(int((cevap or bit) - bas)):
            ekle(bas + i, 900, .06, .25)
        if cevap:
            for j, f in enumerate((660, 880, 1320)):
                ekle(cevap + j * .07, f, .45, .3)
    for j, f in enumerate((440, 554, 659, 880)):
        ekle(15.6 + j * .09, f, .7, .28)
    with wave.open(yol, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz)
        w.writeframes((np.clip(d, -1, 1) * 32000).astype('<i2').tobytes())


def kodla(is_):
    kod, kareler, wav = is_
    g = [Image.open(io.BytesIO(k)).convert('RGB') for k in kareler]        # s1, s1c, s2, s2c, s3, son
    zaman = [(0, g[0]), (4.2, g[1]), (5.6, g[2]), (9.8, g[3]), (11.2, g[4]), (15.6, g[5])]
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '2', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                          '-movflags', '+faststart', '-shortest', os.path.join(CIKTI, kod + '.mp4')], stdin=subprocess.PIPE)
    hazir = {id(x): x.tobytes() for x in g}
    for n in range(SON * FPS):
        t = n / FPS
        i = max(j for j, (b, _) in enumerate(zaman) if b <= t)
        kare, gecen = zaman[i][1], t - zaman[i][0]
        sayim = next(((bas, c or bit) for bas, c, bit in SORULAR if bas <= t < (c or bit)), None)
        gecis = i and i % 2 == 0 or i == 5
        if not (gecis and gecen < .25) and not sayim:
            p.stdin.write(hazir[id(kare)])
            continue
        if gecis and gecen < .25:                   # yeni soru sağdan kayarak gelir
            x = int(W * (1 - gecen / .25) ** 3)
            yeni = Image.new('RGB', (W, H))
            yeni.paste(zaman[i - 1][1], (x - W, 0))
            yeni.paste(kare, (x, 0))
        else:
            yeni = kare.copy()
        if sayim and not (gecis and gecen < .25):
            ciz, oran = ImageDraw.Draw(yeni), 1 - (t - sayim[0]) / (sayim[1] - sayim[0])
            ciz.rounded_rectangle(CUBUK, 10, fill='#150d2b')
            en = (CUBUK[2] - CUBUK[0]) * oran
            if en > 20:
                ciz.rounded_rectangle((CUBUK[0], CUBUK[1], CUBUK[0] + en, CUBUK[3]), 10, fill='#ff4d8d' if oran < .3 else '#ff9f1c')
        p.stdin.write(yeni.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(kod + ': ffmpeg hatası')
    return kod


def ana(istenen):
    import buyume
    os.makedirs(CIKTI, exist_ok=True)
    hepsi = [('v%d' % i, b, k, False) for i, (b, k) in enumerate(buyume.VIDEOLAR, 1)] + [('e%d' % i, b, k, True) for i, (b, k) in enumerate(buyume.VIDEOLAR_EN, 1)]
    secilen = [x for x in hepsi if not istenen or x[0] in istenen]
    T, krom = testler(), Krom()
    wav = os.path.join(krom.klasor, 'ses.wav')
    ses(wav)
    try:
        with Pool(3) as havuz:
            sonuc = []
            for kod, baslik, kanca, en in secilen:
                s = sorulari_sec(T[baslik])
                k = [krom.kare(kare_html(kanca, s[0], False, en)), krom.kare(kare_html(kanca, s[0], True, en)), krom.kare(kare_html(kanca, s[1], False, en)),
                     krom.kare(kare_html(kanca, s[1], True, en)), krom.kare(kare_html(kanca, s[2], False, en)), krom.kare(son_html(kod, len(T[baslik]['icerik']['sorular']), en))]
                sonuc.append(havuz.apply_async(kodla, ((kod, k, wav),)))
            for r in sonuc:
                print('tamam', r.get(), flush=True)
    finally:
        krom.p.terminate()


if __name__ == '__main__':
    ana(sys.argv[1:])
