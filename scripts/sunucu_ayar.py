"""Sunucu ayarları; .github/workflows/sunucu-ayar.yml bunu sunucuda çalıştırır.

    python3 scripts/sunucu_ayar.py env          Google giriş anahtarlarını ortamdan .env dosyasına yazar
    sudo python3 scripts/sunucu_ayar.py nginx   Nginx'te WebSocket'i açar; sorun çıkarsa yedeğe döner

Anahtarların değeri hiçbir zaman ekrana yazılmaz.
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import time

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANAHTARLAR = {'GOOGLE_CLIENT_ID': r'[\w.-]+\.apps\.googleusercontent\.com', 'GOOGLE_CLIENT_SECRET': r'[\w-]{10,200}'}
HEDEF = re.compile(r'proxy_pass\s+http://(127\.0\.0\.1|localhost):5000\b')
ESLEME = "map $http_upgrade $he_baglanti { default upgrade; '' close; }\n"


def env_yaz(yol, degerler):
    for ad, kalip in ANAHTARLAR.items():
        if not re.fullmatch(kalip, degerler.get(ad, '').strip()):
            sys.exit(f'{ad} eksik ya da biçimi yanlış. GitHub kasasındaki değeri kontrol et. Hiçbir şey değişmedi.')
    satirlar = open(yol, encoding='utf8').read().splitlines()      # dosya yoksa burada durur, yenisini açmaz
    satirlar = [s for s in satirlar if not re.match(r'\s*(export\s+)?(%s)\s*=' % '|'.join(ANAHTARLAR), s)]
    satirlar += [f'{ad}={degerler[ad].strip()}' for ad in ANAHTARLAR]
    if degerler.get('ODULLU_REKLAM') in ('kapali', 'test', 'acik'):          # verilmezse eski değer kalır
        satirlar = [s for s in satirlar if not re.match(r'\s*(export\s+)?ODULLU_REKLAM\s*=', s)] + ['ODULLU_REKLAM=' + degerler['ODULLU_REKLAM']]
    gecici = yol + '.yeni'
    shutil.copy2(yol, gecici)                                       # izinler aynı kalsın
    with open(gecici, 'w', encoding='utf8') as f:
        f.write('\n'.join(satirlar) + '\n')
    os.replace(gecici, yol)


def duzelt(metin):
    """Uygulamaya giden location bloklarına WebSocket satırlarını ekler. Değişiklik gerekmiyorsa aynı metni döndürür."""
    parcalar, son = [], 0
    for m in re.finditer(r'^[ \t]*location\b[^{\n]*\{', metin, re.M):
        if m.start() < son:
            continue
        i, derinlik = m.end(), 1
        while derinlik and i < len(metin):
            derinlik += {'{': 1, '}': -1}.get(metin[i], 0)
            i += 1
        govde = metin[m.end():i - 1]
        etkin = re.sub(r'#.*', '', govde)
        if not HEDEF.search(etkin) or re.search(r'proxy_set_header\s+Upgrade\b', etkin, re.I):
            continue
        if '{' in etkin:
            raise ValueError('iç içe location bloğu')
        if not re.search(r'proxy_set_header\b', etkin) and re.search(r'proxy_set_header\b', re.sub(r'#.*', '', metin)):
            raise ValueError('başlıklar location dışında tanımlı')     # eklenen başlık onları geçersiz kılardı
        govde = re.sub(r'^[ \t]*(proxy_http_version|proxy_set_header\s+Connection|proxy_read_timeout)\b[^;\n]*;[^\n]*\n?', '', govde, flags=re.M | re.I)
        ek = ('proxy_http_version 1.1;', 'proxy_set_header Upgrade $http_upgrade;', 'proxy_set_header Connection $he_baglanti;', 'proxy_read_timeout 120s;')
        parcalar += [metin[son:m.end()], '\n' + ''.join(f'        {s}\n' for s in ek) + govde.lstrip('\n')]
        son = i - 1
    if not parcalar:
        return metin
    yeni = ''.join(parcalar) + metin[son:]
    return yeni if '$he_baglanti {' in yeni else ESLEME + yeni


def durum():
    """Sitenin sunucu içinden verdiği cevap kodları (http, https)."""
    return [subprocess.run(['curl', '-sk', '-m', '10', '-o', '/dev/null', '-w', '%{http_code}', '--resolve', f'www.hangieasy.com:{p}:127.0.0.1',
                            f'{s}://www.hangieasy.com/giris'], capture_output=True, text=True).stdout for s, p in (('http', 80), ('https', 443))]


def saglikli(kodlar):
    return any(k[0] in '23' for k in kodlar) and not any(k[0] == '5' for k in kodlar)


def nginx():
    yollar = sorted({os.path.realpath(y) for k in ('sites-enabled/*', 'conf.d/*.conf') for y in glob.glob('/etc/nginx/' + k) if os.path.isfile(y)})
    eski = {y: open(y, encoding='utf8').read() for y in yollar}
    if not any(HEDEF.search(re.sub(r'#.*', '', m)) for m in eski.values()):
        sys.exit('Nginx dosyalarında uygulamaya giden ayar bulunamadı. Hiçbir şey değişmedi.')
    try:
        yeni = {y: duzelt(m) for y, m in eski.items()}
    except ValueError as e:
        sys.exit(f'Nginx ayarı beklenenden farklı ({e}). Hiçbir şey değişmedi.')
    degisen = [y for y in yollar if yeni[y] != eski[y]]
    if not degisen:
        print('Nginx: WebSocket zaten açık.')
        return
    for _ in range(30):                     # uygulama yeni başlamış olabilir
        once = durum()
        if saglikli(once):
            break
        time.sleep(2)
    else:
        sys.exit(f'Site Nginx üzerinden cevap vermiyor {once}. Nginx ayarına dokunulmadı.')
    yedek = '/var/backups/hangieasy-nginx-' + time.strftime('%Y%m%d-%H%M%S')
    os.makedirs(yedek)
    for y in degisen:
        shutil.copy2(y, yedek)

    def geri_al(neden):
        for y in degisen:
            open(y, 'w', encoding='utf8').write(eski[y])
        subprocess.run(['systemctl', 'reload', 'nginx'])
        sys.exit(f'Nginx: {neden}. Eski ayara dönüldü.')
    for i, y in enumerate(degisen):
        # map tanımı bütün dosyalarda bir kez geçmeli
        open(y, 'w', encoding='utf8').write(yeni[y] if i == 0 else yeni[y].replace(ESLEME, '', 1))
    t = subprocess.run(['nginx', '-t'], capture_output=True, text=True)
    if t.returncode:
        geri_al('ayar sınamadan geçmedi')
    if subprocess.run(['systemctl', 'reload', 'nginx']).returncode:
        geri_al('yeniden yüklenemedi')
    for _ in range(10):
        time.sleep(2)
        if durum() == once:
            print('Nginx: WebSocket açıldı. Yedek:', yedek)
            return
    geri_al('site ayardan sonra farklı cevap verdi')


if __name__ == '__main__':
    if sys.argv[1:] == ['env']:
        env_yaz(os.path.join(KOK, '.env'), os.environ)
        print('Google anahtarları .env dosyasına yazıldı.')
    elif sys.argv[1:] == ['nginx']:
        nginx()
    else:
        sys.exit(__doc__)
