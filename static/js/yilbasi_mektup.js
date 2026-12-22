// "2026'dan Son Mektup": ağacın görseli ve bütün dilekler, tarayıcıda hazırlanan bir A4 PDF olarak.
// Sayfalar canvas'a çizilir (dileklerdeki emojiler ve Türkçe harfler cihazın yazı tipiyle doğru çıkar), sunucuya yük binmez.
//   ybMektup({ ad, kisi, dilekler: [{isim, metin, sus, tarih, kendim}], yerler, logo, ilerleme(i, n) }) -> Promise<Blob>
window.ybMektup = async function (A) {
    var G = 1240, Y = 1754, KENAR = 130, UST = 210, ALT = 1590;
    var GOVDE = '500 31px "Instrument Sans", sans-serif', SATIR = 47, BASLIK = '800 33px Archivo, sans-serif';
    var ORNEK = 'ABCabcğüşıöçĞÜŞİÖÇ0123';
    var fontlar = [GOVDE, BASLIK, '900 80px Archivo, sans-serif', '700 24px "Instrument Sans", sans-serif'];
    await Promise.all(fontlar.map(function (f) { return document.fonts.load(f, ORNEK).catch(function () {}); }));

    var tuval = document.createElement('canvas'), c = tuval.getContext('2d');
    var bol = window.Intl && Intl.Segmenter ? new Intl.Segmenter('tr', { granularity: 'grapheme' }) : null;
    function harfler(s) { return bol ? Array.from(bol.segment(s), function (x) { return x.segment; }) : Array.from(s); }

    function satirla(metin, font, en) {
        c.font = font;
        var son = [];
        String(metin).split('\n').forEach(function (p) {
            var satir = '', kelimeler = [];
            p.split(/\s+/).filter(Boolean).forEach(function (k) {      // sondaki emoji tek başına alt satıra düşmesin
                var j = kelimeler.length - 1;
                if (j >= 0 && k.length <= 8 && !/[\p{L}\p{N}]/u.test(k) && kelimeler[j].length < 24) kelimeler[j] += ' ' + k; else kelimeler.push(k);
            });
            kelimeler.forEach(function (k) {
                var dene = satir ? satir + ' ' + k : k;
                if (c.measureText(dene).width <= en) { satir = dene; return; }
                if (satir) son.push(satir);
                satir = k;
                if (c.measureText(k).width > en) {          // satıra sığmayan tek kelime harf harf bölünür
                    satir = '';
                    harfler(k).forEach(function (h) { if (c.measureText(satir + h).width > en) { son.push(satir); satir = h; } else satir += h; });
                }
            });
            son.push(satir);
        });
        return son;
    }
    function kisalt(s, font, en) {
        c.font = font;
        if (c.measureText(s).width <= en) return s;
        var h = harfler(s);
        while (h.length && c.measureText(h.join('') + '…').width > en) h.pop();
        return h.join('') + '…';
    }

    function resim(url) { return new Promise(function (tamam, hata) { var i = new Image(); i.onload = function () { tamam(i); }; i.onerror = hata; i.src = url; }); }
    function svgResim(g, y, kutu, sinif, ic, stil) {
        return resim('data:image/svg+xml;charset=utf-8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="' + g + '" height="' + y + '" viewBox="' + kutu + '" class="' + sinif + '"><style>' + (stil || '').replace(/[<&]/g, '') + '</style>' + ic + '</svg>'));
    }
    var yazici = new XMLSerializer(), sembolKok = document.getElementById('ys-kalp').closest('svg');
    function sembol(adlar) { return Array.from(sembolKok.children).filter(function (e) { return e.tagName === 'defs' || adlar.indexOf(e.id) >= 0; }).map(function (e) { return yazici.serializeToString(e); }).join(''); }

    function agacResmi() {
        // Sayfadaki 2D ağacın kendisi; renk kuralları sayfanın stil dosyasından alınır
        var stil = '';
        Array.from(document.styleSheets).forEach(function (s) {
            var k; try { k = s.cssRules; } catch (e) { return; }      // başka sitenin stil dosyası okunamaz
            Array.from(k || []).forEach(function (r) { if (r.selectorText && r.selectorText.indexOf('.ya-') >= 0 && r.selectorText.indexOf('.ya-3') < 0 && r.selectorText.indexOf('.ya-ana') < 0) stil += r.cssText; });
        });
        stil += '*{animation:none!important;transition:none!important}.ya-svg{position:static;filter:none!important}';
        var n = A.dilekler.length, sinif = 'yanik' + (n >= 5 ? ' hediyeli' : '');
        var susler = A.dilekler.slice(0, A.yerler.length).map(function (d, i) {
            return '<svg x="' + (A.yerler[i][0] - 29) + '" y="' + (A.yerler[i][1] - 20) + '" width="58" height="58" viewBox="0 0 64 64"><use href="#ys-' + d.sus + '" xlink:href="#ys-' + d.sus + '"/></svg>';
        }).join('');
        if (n >= 10) susler += '<svg x="474" y="630" width="114" height="114" viewBox="0 0 64 64"><use href="#ys-kardanadam" xlink:href="#ys-kardanadam"/></svg>';
        var adlar = A.dilekler.map(function (d) { return 'ys-' + d.sus; }).concat('ys-hediye', 'ys-futbol', 'ys-kardanadam');
        var agac = document.querySelector('#ya .ya-svg').cloneNode(true);
        agac.setAttribute('width', 600); agac.setAttribute('height', 760);
        return svgResim(1500, 1950, '0 -20 600 780', sinif, sembol(adlar) + yazici.serializeToString(agac) + susler, stil);
    }

    // ------------------------------------------------------------ yerleşim
    var sira = A.dilekler.filter(function (d) { return !d.kendim; }).concat(A.dilekler.filter(function (d) { return d.kendim; }));
    var EN = G - 2 * KENAR, sayfalar = [[]], y = UST;
    function yeniSayfa() { sayfalar.push([]); y = UST; }
    function koy(o, boy) { o.y = y; sayfalar[sayfalar.length - 1].push(o); y += boy; }
    koy({ tur: 'selam', yazi: kisalt('Sevgili ' + A.kisi + ',', '900 50px Archivo, sans-serif', EN) }, 84);
    satirla('2026 biterken ağacına ' + sira.length + ' dilek asıldı. Süsler kutusuna kalkacak, ışıklar sönecek ama yazılanlar burada kalacak. Ne zaman özlersen aç, yeniden oku.', GOVDE, EN)
        .forEach(function (s) { koy({ tur: 'satir', yazi: s, x: KENAR }, SATIR); });
    y += 44;
    sira.forEach(function (d) {
        var satirlar = satirla(d.metin, GOVDE, EN - 104);
        if (y + 58 + SATIR * Math.min(3, satirlar.length) > ALT) yeniSayfa();
        koy({ tur: 'isim', sus: d.sus, yazi: kisalt(d.kendim ? 'Geçen yılki senden' : d.isim, BASLIK, EN - 300), tarih: d.tarih }, 58);
        satirlar.forEach(function (s) { if (y + SATIR > ALT) yeniSayfa(); koy({ tur: 'satir', yazi: s, x: KENAR + 104 }, SATIR); });
        y += 52;
    });
    if (y + 150 > ALT) yeniSayfa();
    y += 10;
    koy({ tur: 'son' }, 150);

    // ------------------------------------------------------------ çizim
    var toplam = sayfalar.length + 1, k = toplam > 30 ? 1 : 1.35;      // çok uzun mektupta dosya şişmesin
    tuval.width = Math.round(G * k); tuval.height = Math.round(Y * k);
    var simgeler = {}, adlar = Array.from(new Set(sira.map(function (d) { return d.sus; })));
    var hazir = await Promise.all([agacResmi(), resim(A.logo)].concat(adlar.map(function (s) {
        return svgResim(192, 192, '0 0 64 64', '', sembol(['ys-' + s]) + '<use href="#ys-' + s + '" xlink:href="#ys-' + s + '"/>');
    })));
    adlar.forEach(function (s, i) { simgeler[s] = hazir[i + 2]; });

    function yaz(s, x, yy, font, renk, hiza) { c.font = font; c.fillStyle = renk; c.textAlign = hiza || 'left'; c.textBaseline = 'alphabetic'; c.fillText(s, x, yy); }
    function logo(x, yy, boy, orta) {
        var f = '900 ' + boy + 'px Archivo, sans-serif', im = boy * 1.25; c.font = f;
        var a = c.measureText('Hangi').width, b = c.measureText('Easy').width;
        if (orta) x -= (im + boy * .3 + a + b) / 2;
        c.drawImage(hazir[1], x, yy - boy * .98, im, im); x += im + boy * .3;
        yaz('Hangi', x, yy, f, '#ff9f1c'); yaz('Easy', x + a, yy, f, '#ff2f8e');
    }
    function kapak() {
        var g = c.createLinearGradient(0, 0, 0, Y); g.addColorStop(0, '#2a1257'); g.addColorStop(.55, '#1b1040'); g.addColorStop(1, '#2b3f86');
        c.fillStyle = g; c.fillRect(0, 0, G, Y);
        [[80, 60, 720, '190, 22, 120'], [1180, 620, 760, '44, 98, 190']].forEach(function (l) {
            var r = c.createRadialGradient(l[0], l[1], 0, l[0], l[1], l[2]); r.addColorStop(0, 'rgba(' + l[3] + ', .55)'); r.addColorStop(1, 'rgba(' + l[3] + ', 0)');
            c.fillStyle = r; c.fillRect(0, 0, G, Y);
        });
        var t = 2027; function rast() { t = (t * 16807) % 2147483647; return t / 2147483647; }
        for (var i = 0; i < 150; i++) { c.globalAlpha = .25 + rast() * .6; c.fillStyle = '#fff'; c.beginPath(); c.arc(rast() * G, rast() * 1450, 1 + rast() * 3, 0, 7); c.fill(); }
        c.globalAlpha = 1;
        c.fillStyle = '#eef4ff'; c.beginPath(); c.moveTo(0, 1510); c.quadraticCurveTo(G * .3, 1405, G * .62, 1475); c.quadraticCurveTo(G * .85, 1522, G, 1450); c.lineTo(G, Y); c.lineTo(0, Y); c.fill();
        logo(G / 2, 128, 46, true);
        yaz('2026’dan Son Mektup', G / 2, 262, '900 88px Archivo, sans-serif', '#fff4ec', 'center');
        yaz(kisalt(A.ad, '800 42px Archivo, sans-serif', G - 200), G / 2, 336, '800 42px Archivo, sans-serif', '#ffcf5a', 'center');
        c.drawImage(hazir[0], 154, 341, 932, 1211.6);
        yaz(sira.length + ' dilek, tek mektup', G / 2, 1640, '800 40px Archivo, sans-serif', '#35214f', 'center');
        yaz('1 Ocak 2027', G / 2, 1692, '700 28px "Instrument Sans", sans-serif', '#6b5a8c', 'center');
    }
    function ic(ogeler, no) {
        c.fillStyle = '#fffaf0'; c.fillRect(0, 0, G, Y);
        c.strokeStyle = '#e8d3a8'; c.lineWidth = 3; c.strokeRect(44, 44, G - 88, Y - 88); c.lineWidth = 1; c.strokeRect(54, 54, G - 108, Y - 108);
        logo(KENAR, 128, 30); yaz('2026’dan Son Mektup', G - KENAR, 128, '700 25px "Instrument Sans", sans-serif', '#8d7da8', 'right');
        yaz(no + ' / ' + toplam, G / 2, Y - 84, '700 24px "Instrument Sans", sans-serif', '#8d7da8', 'center');
        ogeler.forEach(function (o) {
            if (o.tur === 'selam') yaz(o.yazi, KENAR, o.y + 46, '900 50px Archivo, sans-serif', '#35214f');
            else if (o.tur === 'satir') yaz(o.yazi, o.x, o.y + 34, GOVDE, '#35214f');
            else if (o.tur === 'isim') {
                c.fillStyle = '#35214f'; c.beginPath(); c.arc(KENAR + 38, o.y + 36, 38, 0, 7); c.fill();
                c.drawImage(simgeler[o.sus], KENAR + 11, o.y + 9, 54, 54);
                yaz(o.yazi, KENAR + 104, o.y + 34, BASLIK, '#b3174a');
                yaz(o.tarih || '', G - KENAR, o.y + 33, '700 23px "Instrument Sans", sans-serif', '#8d7da8', 'right');
            } else {
                c.strokeStyle = '#e8d3a8'; c.lineWidth = 2; c.beginPath(); c.moveTo(G / 2 - 120, o.y); c.lineTo(G / 2 + 120, o.y); c.stroke();
                yaz('Hoşça kal 2026, hoş geldin 2027.', G / 2, o.y + 66, '800 36px Archivo, sans-serif', '#35214f', 'center');
                yaz('hangieasy.com', G / 2, o.y + 112, '700 25px "Instrument Sans", sans-serif', '#8d7da8', 'center');
            }
        });
    }

    var sonuc = [];
    for (var i = 0; i < toplam; i++) {
        c.setTransform(k, 0, 0, k, 0, 0);
        i ? ic(sayfalar[i - 1], i + 1) : kapak();
        var b = await new Promise(function (t) { tuval.toBlob(t, 'image/jpeg', k > 1 ? .9 : .82); });
        if (!b) throw new Error('sayfa çizilemedi');
        sonuc.push(new Uint8Array(await b.arrayBuffer()));
        if (A.ilerleme) A.ilerleme(i + 1, toplam);
    }

    // ------------------------------------------------------------ PDF: her sayfa tek bir JPEG
    var parca = [], konum = [], boy = 0, kod = new TextEncoder();
    function ekle(x) { var u = typeof x === 'string' ? kod.encode(x) : x; parca.push(u); boy += u.length; }
    function nesne(n, bas, veri) { konum[n] = boy; ekle(n + ' 0 obj\n' + bas); if (veri) { ekle('\nstream\n'); ekle(veri); ekle('\nendstream'); } ekle('\nendobj\n'); }
    function onalti(s) { var h = 'FEFF'; for (var j = 0; j < s.length; j++) h += ('000' + s.charCodeAt(j).toString(16)).slice(-4).toUpperCase(); return '<' + h + '>'; }
    ekle('%PDF-1.4\n'); ekle(new Uint8Array([37, 226, 227, 207, 211, 10]));
    nesne(1, '<< /Type /Catalog /Pages 2 0 R /Lang (tr) >>');
    nesne(2, '<< /Type /Pages /Count ' + toplam + ' /Kids [' + sonuc.map(function (_, j) { return (4 + j * 3) + ' 0 R'; }).join(' ') + '] >>');
    nesne(3, '<< /Title ' + onalti('2026’dan Son Mektup: ' + A.ad) + ' /Creator (HangiEasy) >>');
    sonuc.forEach(function (jpg, j) {
        var n = 4 + j * 3, is = kod.encode('q 595 0 0 842 0 0 cm /R Do Q');
        nesne(n, '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /XObject << /R ' + (n + 2) + ' 0 R >> >> /Contents ' + (n + 1) + ' 0 R >>');
        nesne(n + 1, '<< /Length ' + is.length + ' >>', is);
        nesne(n + 2, '<< /Type /XObject /Subtype /Image /Width ' + tuval.width + ' /Height ' + tuval.height + ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + jpg.length + ' >>', jpg);
    });
    var bas = boy, adet = 4 + toplam * 3;
    ekle('xref\n0 ' + adet + '\n0000000000 65535 f \n');
    for (i = 1; i < adet; i++) ekle(('000000000' + konum[i]).slice(-10) + ' 00000 n \n');
    ekle('trailer\n<< /Size ' + adet + ' /Root 1 0 R /Info 3 0 R >>\nstartxref\n' + bas + '\n%%EOF\n');
    tuval.width = tuval.height = 0;      // telefonda belleği hemen bırak
    return new Blob(parca, { type: 'application/pdf' });
};
