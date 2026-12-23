/* Parti masası: sunucudan gelen hâli çizer, dokunuşları yollar. Kurallar parti.py'dedir. */
(function () {
    'use strict';
    var M = window.PARTI, kok = document.getElementById('masa'), D = null, onceki = null, bitis = 0, sure0 = 0, bagli = false, kapali = false;
    var ANAHTAR = 'parti:' + M.kod, soket = io('/parti', { reconnectionDelayMax: 4000 });

    // ---------------------------------------------------------------- küçük araçlar
    function depo(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
    function k(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
    function kisi(id) { return D.oyuncular.find(function (p) { return p.id === id; }) || { ad: 'Ayrılan oyuncu', renk: 0, puan: 0, gece: 0 }; }
    function ben() { return kisi(D.ben); }
    function sahip() { return D.sahip === D.ben; }
    function adi(id) { return id === D.ben ? 'Sen' : k(kisi(id).ad); }
    function yuz(p, ek) { return '<span class="po-yuz r' + p.renk + ' ' + (ek || '') + '" aria-hidden="true">' + k((p.ad || '?').trim().charAt(0).toLocaleUpperCase('tr')) + '</span>'; }
    function dugme(yazi, t, veri, sinif) { return '<button type="button" class="po-btn ' + (sinif || '') + '" data-t="' + t + '"' + (veri ? " data-v='" + k(JSON.stringify(veri)) + "'" : '') + '>' + yazi + '</button>'; }
    function sure(sinif) { return '<div class="po-sure ' + (sinif || '') + '" data-koru role="timer"><i></i><b></b></div>'; }
    function bilgi(yazi) {
        var e = document.getElementById('po-bilgi'); e.textContent = yazi; e.classList.add('acik');
        clearTimeout(bilgi.z); bilgi.z = setTimeout(function () { e.classList.remove('acik'); }, 2600);
    }
    function yolla(t, veri, bitince) {
        soket.emit('hamle', Object.assign({ t: t }, veri || {}), function (c) {
            if (c && c.hata) bilgi(c.hata);
            if (c && c.yeniden) katil();
            if (bitince) bitince(c || {});
        });
    }

    // Yeni çizimi eskisinin üstüne işler: yazılan kutular, odak ve süren animasyonlar bozulmaz
    function yama(e, y) {
        if (e.nodeType === 3) { if (e.nodeValue !== y.nodeValue) e.nodeValue = y.nodeValue; return; }
        [].slice.call(e.attributes).forEach(function (a) { if (!y.hasAttribute(a.name) && a.name !== 'open') e.removeAttribute(a.name); });
        [].slice.call(y.attributes).forEach(function (a) { if (e.getAttribute(a.name) !== a.value) e.setAttribute(a.name, a.value); });
        if (e.hasAttribute('data-koru')) return;
        var i = 0, ec = e.childNodes, yc = [].slice.call(y.childNodes);
        yc.forEach(function (c) {
            var m = ec[i];
            if (m && m.nodeName === c.nodeName && (m.nodeType === 3 || m.getAttribute('data-k') === c.getAttribute('data-k') && m.hasAttribute('data-koru') === c.hasAttribute('data-koru'))) yama(m, c);
            else if (m) e.replaceChild(c, m);
            else e.appendChild(c);
            i++;
        });
        while (ec.length > i) e.removeChild(ec[i]);
    }
    function ciz(html) { var y = document.createElement('div'); y.innerHTML = html; var h = kok.cloneNode(false); while (y.firstChild) h.appendChild(y.firstChild); yama(kok, h); }

    // ---------------------------------------------------------------- ses
    var sesAcik = depo('parti:ses') !== '0', okuma = depo('parti:oku'), ses = null;
    function nota(dizi, tip) {
        if (!sesAcik) return;
        try {
            ses = ses || new (window.AudioContext || window.webkitAudioContext)();
            if (ses.state === 'suspended') ses.resume();
            dizi.forEach(function (n) {
                var o = ses.createOscillator(), g = ses.createGain(), t = ses.currentTime + n[1];
                o.type = tip || 'triangle'; o.frequency.value = n[0]; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.16, t + .015);
                g.gain.exponentialRampToValueAtTime(.0001, t + n[2]); o.connect(g); g.connect(ses.destination); o.start(t); o.stop(t + n[2] + .05);
            });
        } catch (e) {}
    }
    var SES = {
        tik: function () { nota([[880, 0, .06]]); }, gel: function () { nota([[520, 0, .1], [780, .08, .14]]); },
        iyi: function () { nota([[523, 0, .12], [659, .1, .12], [784, .2, .12], [1047, .3, .3]]); }, kotu: function () { nota([[220, 0, .16], [165, .13, .3]], 'sawtooth'); },
        bitti: function () { nota([[660, 0, .15], [440, .16, .35]], 'square'); }
    };
    function oku(yazi) {
        if (!okur() || !window.speechSynthesis) return;
        var u = new SpeechSynthesisUtterance(yazi); u.lang = 'tr-TR'; u.rate = .95; speechSynthesis.cancel(); speechSynthesis.speak(u);
    }
    function okur() { return okuma === null ? sahip() : okuma === '1'; }

    // ---------------------------------------------------------------- süre
    var sonTik = -1;
    setInterval(function () {
        if (!D || !D.bitis) return;
        var kalan = Math.max(0, bitis - Date.now()), sn = Math.ceil(kalan / 1000);
        kok.querySelectorAll('.po-sure').forEach(function (e) {
            e.style.setProperty('--o', Math.min(1, kalan / sure0));
            e.lastChild.textContent = D.evre === 'say' ? (kalan / 1000).toFixed(1).replace('.', ',') : sn;
            e.classList.toggle('az', kalan < 10500 && sure0 > 15000 || D.evre === 'say' && kalan < 2000);
        });
        if (sn !== sonTik && sn > 0 && (sn <= 5 && /yaz|anlat|say|soru/.test(D.evre))) SES.tik();
        sonTik = sn;
    }, 100);

    // ---------------------------------------------------------------- lobi
    function lobi() {
        var B = M.oyunlar[D.oyun], h = '', s = sahip();
        h += '<section class="po-davet"><div><small>Masa kodu</small><b class="po-kod">' + D.kod.slice(0, 2) + ' ' + D.kod.slice(2) + '</b></div><div class="po-davet-d">' +
            '<a class="po-btn wa" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent(B.ad + ' masası kurdum, gel oyna: ' + M.link) + '">WhatsApp’tan çağır</a>' +
            '<button type="button" class="po-btn iki" data-is="paylas">Linki paylaş</button></div></section>';
        if (D.duyuru) h += '<p class="po-uyari" role="alert">' + k(D.duyuru) + '</p>';
        h += '<section class="po-kutu"><h2>Oyun</h2><div class="po-secim" role="group" aria-label="Oyun seç">' + Object.keys(M.oyunlar).map(function (o) {
            return '<button type="button" data-t="oyun_sec" data-v=\'{"oyun":"' + o + '"}\' aria-pressed="' + (o === D.oyun) + '"' + (s ? '' : ' disabled') + '><img src="' + M.oyunlar[o].img + '" alt="" width="72" height="72"><span>' + k(M.oyunlar[o].ad) + '</span></button>';
        }).join('') + '</div><div class="po-ayarlar">' + B.ayar.map(function (y) {
            var a = y[0], x = y[1];
            return '<div class="po-ayar"><span>' + k(x[0]) + '</span><div class="po-sec">' + x[1].map(function (d) {
                return '<button type="button" data-t="ayar" data-v=\'' + JSON.stringify({ ad: a, deger: d[0] }) + '\' aria-pressed="' + (D.ayar[a] === d[0]) + '"' + (s ? '' : ' disabled') + '>' + k(d[1]) + '</button>';
            }).join('') + '</div></div>';
        }).join('') + '</div></section>';
        h += '<section class="po-kutu"><h2>Masadakiler <em>' + D.oyuncular.length + '</em></h2>';
        if (D.ayar.mod === 'takim') {
            h += '<div class="po-takimlar">' + [0, 1].map(function (t) {
                return '<div class="po-takim t' + t + '"><h3>' + TAKIM[t] + '</h3>' + D.oyuncular.filter(function (p) { return p.takim === t; }).map(uye).join('') +
                    (ben().takim !== t ? dugme('Bu takıma geç', 'takim', { takim: t }, 'iki kucuk') : '') + '</div>';
            }).join('') + '</div>' + (s ? dugme('Takımları karıştır', 'karistir', null, 'iki kucuk') : '');
        } else h += '<div class="po-uyeler">' + D.oyuncular.map(uye).join('') + '</div>';
        h += '</section>';
        h += '<details class="po-kutu po-kural"><summary>Nasıl oynanır?</summary><ol>' + B.nasil.map(function (x) { return '<li>' + k(x) + '</li>'; }).join('') + '</ol></details>';
        var n = D.oyuncular.filter(function (p) { return p.bagli; }).length, eksik = B.en_az - n;
        h += '<div class="po-alt">' + (s ? '<button type="button" class="po-btn buyuk" data-t="basla"' + (eksik > 0 ? ' disabled' : '') + '>' + (eksik > 0 ? eksik + ' kişi daha gerekiyor' : 'Oyunu başlat') + '</button>'
            : '<p class="po-bekle">' + k(kisi(D.sahip).ad) + ' oyunu başlatınca buradan devam eder.</p>') + '</div>';
        return h;
    }
    var TAKIM = ['Turuncu takım', 'Pembe takım'];
    function uye(p) {
        return '<div class="po-uye' + (p.bagli ? '' : ' yok') + '" data-k="' + p.id + '">' + yuz(p) + '<span>' + k(p.ad) + (p.id === D.ben ? ' <i>(sen)</i>' : '') + '<small>' + (p.id === D.sahip ? 'Masayı kuran' : p.bagli ? 'Hazır' : 'Bağlantısı koptu') +
            (p.gece ? ' · ' + p.gece + ' gece puanı' : '') + '</small></span>' + (sahip() && p.id !== D.ben ? '<button type="button" class="po-x" data-is="cikar" data-kim="' + p.id + '" aria-label="' + k(p.ad) + ' masadan çıkar">×</button>' : '') + '</div>';
    }

    // ---------------------------------------------------------------- oyun sırasında oyuncu şeridi
    function serit(yazi, sinif) {
        return '<div class="po-serit">' + D.oyuncular.map(function (p) {
            return '<div class="po-kisi ' + (p.bagli ? '' : 'yok ') + ((sinif && sinif(p)) || '') + '" data-k="' + p.id + '">' + yuz(p) + '<span>' + (p.id === D.ben ? 'Sen' : k(p.ad)) + '</span><small>' + yazi(p) + '</small></div>';
        }).join('') + '</div>';
    }
    function puanli(p) { return p.puan + ' puan'; }

    // ---------------------------------------------------------------- Tombala
    var CINKO = ['ÇİNKO!', 'İKİNCİ ÇİNKO!', 'TOMBALA!'], CINKO_AD = ['Çinko', 'İkinci çinko', 'Tombala'];
    function tombala() {
        var o = D.o, son = o.cikan[o.cikan.length - 1], h = '';
        h += '<section class="po-torba"><div class="po-top' + (son ? '' : ' bos') + '" data-k="t' + o.cikan.length + '"><b>' + (son || '?') + '</b></div><div class="po-torba-yan"><div class="po-toplar">' +
            o.cikan.slice(-6, -1).reverse().map(function (x) { return '<span data-k="' + x + '">' + x + '</span>'; }).join('') + '</div><p>' + (o.cikan.length ? o.cikan.length + ' / 90 sayı çıktı' : 'Torba karışıyor, kartına bak') +
            '</p><div class="po-asama">' + CINKO_AD.map(function (a, i) { return '<span class="' + (i < o.asama || o.duyuru && i === o.asama ? 'bitti' : i === o.asama ? 'simdi' : '') + '">' + a + ' <b>+' + (i + 1) + '</b></span>'; }).join('') + '</div></div></section>';
        if (o.duyuru) h += '<div class="po-duyuru" data-k="d' + o.duyuru.asama + '"><b>' + CINKO[o.duyuru.asama] + '</b><span>' + o.duyuru.kim.map(adi).join(', ') + ' · +' + (o.duyuru.asama + 1) + ' puan</span></div>';
        if (o.kart) {
            h += '<div class="po-kart" role="group" aria-label="Tombala kartın">' + o.kart.map(function (s) {
                return s.map(function (x) {
                    if (!x) return '<i></i>';
                    var im = o.im.indexOf(x) > -1;
                    return '<button type="button" data-is="isaretle" data-sayi="' + x + '" aria-pressed="' + im + '">' + x + '</button>';
                }).join('');
            }).join('') + '</div>';
        }
        h += '<div class="po-bagir">' + (o.bagirabilir ? dugme(o.duyuru ? 'Ben de!' : CINKO[o.asama], 'bagir', null, 'buyuk parla') : o.duyuru ? '' : '<p class="po-ipucu">Çıkan sayı kartında varsa üstüne dokun. ' + ['Bir satırı', 'İki satırı', 'Bütün kartı'][Math.min(2, o.asama)] + ' doldur, düğme burada çıkar.</p>') +
            (o.elle && sahip() ? dugme('Torbadan çek', 'cek', null, 'iki') : '') + '</div>';
        h += serit(function (p) { var e = o.eksik[p.id]; return p.puan + ' puan' + (e === undefined ? '' : e ? ' · ' + e + ' kaldı' : ' · dolu'); }, function (p) { return o.eksik[p.id] === 1 ? 'yakin' : ''; });
        h += '<details class="po-kutu po-tahta"><summary>Çıkan bütün sayılar</summary><div>' + Array.from({ length: 90 }, function (_, i) { return '<span class="' + (o.cikan.indexOf(i + 1) > -1 ? 'v' : '') + '">' + (i + 1) + '</span>'; }).join('') + '</div></details>';
        return h;
    }

    // ---------------------------------------------------------------- İsim Şehir Hayvan
    function isimSehir() {
        var o = D.o, h = '<div class="po-ust-satir"><span>Tur ' + o.tur + ' / ' + o.turlar + '</span>' + (D.evre === 'harf' ? '' : sure()) + '</div>';
        if (D.evre === 'harf') return h + '<div class="po-harf dev" data-k="h' + o.tur + '"><small>Bu turun harfi</small><b>' + o.harf + '</b><p>Hazır ol!</p></div>';
        if (D.evre === 'yaz') {
            h += '<div class="po-harf" data-k="y' + o.tur + '"><b>' + o.harf + '</b></div>';
            if (o.bitiren) h += '<div class="po-uyari" role="status">' + adi(o.bitiren) + ' bitirdi! Son 10 saniye.</div>';
            h += '<form class="po-form" data-k="f' + o.tur + '" autocomplete="off">' + o.basliklar.map(function (b, i) {
                return '<label><span>' + b + '</span><input name="c' + i + '" maxlength="30" placeholder="' + o.harf + '…" autocapitalize="words" autocorrect="off" spellcheck="false" enterkeyhint="' + (i < o.basliklar.length - 1 ? 'next' : 'done') + '" value="' + k((o.benim || [])[i]) + '"></label>';
            }).join('') + (o.bitiren ? '' : '<button class="po-btn buyuk" type="submit">Bitirdim!</button>') + '</form>';
            return h + serit(function (p) { return (o.yazilan[p.id] || 0) + ' / ' + o.basliklar.length; });
        }
        var oyla = D.evre === 'oyla';
        h += '<div class="po-baslik"><h2><b class="po-harfcik">' + o.harf + '</b> ' + (oyla ? 'Cevaplara bakın' : 'Bu turun puanları') + '</h2>' + (oyla ? '<p>Yanlış bulduğun cevaba “Olmaz” de. Çoğunluk derse puan gitmez.</p>' : '') + '</div>';
        o.basliklar.forEach(function (b, i) {
            h += '<section class="po-kutu po-cevaplar"><h3>' + b + '</h3>' + D.oyuncular.filter(function (p) { return o.cevap[p.id]; }).map(function (p) {
                var a = p.id + ':' + i, c = o.cevap[p.id][i], g = o.gecersiz.indexOf(a) > -1, r = o.red.indexOf(a) > -1, itiraz = o.itiraz[a] || [];
                return '<div class="' + (g || r ? 'olmadi' : '') + '" data-k="' + a + '">' + yuz(p, 'mini') + '<span><b>' + (c ? k(c) : '—') + '</b><small>' + k(p.ad) + (c && g ? ' · ' + o.harf + ' ile başlamıyor' : '') + '</small></span>' +
                    (!oyla ? '<em>+' + (o.puan[a] || 0) + '</em>' : g ? '' : p.id === D.ben ? (itiraz.length ? '<small>' + itiraz.length + ' itiraz</small>' : '') :
                        '<button type="button" class="po-itiraz" data-t="itiraz" data-v=\'{"kime":"' + a + '"}\' aria-pressed="' + (itiraz.indexOf(D.ben) > -1) + '">Olmaz' + (itiraz.length ? ' ' + itiraz.length : '') + '</button>') + '</div>';
            }).join('') + '</section>';
        });
        if (oyla) h += '<div class="po-alt">' + (o.hazir.indexOf(D.ben) > -1 ? '<p class="po-bekle">Diğerleri bakıyor (' + o.hazir.length + ' / ' + D.oyuncular.filter(function (p) { return p.bagli; }).length + ')</p>' : dugme('Baktım, tamam', 'hazir', null, 'buyuk')) + '</div>';
        else h += serit(puanli) + (sahip() ? '<div class="po-alt">' + dugme(o.tur < o.turlar ? 'Sıradaki harf' : 'Sonuçlar', 'hazir', null, 'buyuk') + '</div>' : '');
        return h;
    }

    // ---------------------------------------------------------------- Sessiz Sinema, Yasaklı Kelime
    var DURUM = { bildi: '✓', pas: 'Pas', yasak: 'Yasak', sure: 'Süre bitti' };
    function anlat() {
        var o = D.o, yk = D.oyun === 'yasakli-kelime', a = kisi(o.anlatan), benAnlat = o.anlatan === D.ben, ayni = o.takimli && a.takim === ben().takim, h = '';
        h += '<div class="po-ust-satir"><span>Sıra ' + o.sira + ' / ' + o.toplam + '</span>' + (D.evre === 'anlat' ? sure() : '') + '</div>';
        if (o.takimli) h += '<div class="po-skor">' + [0, 1].map(function (t) { return '<div class="t' + t + (a.takim === t ? ' simdi' : '') + '"><span>' + TAKIM[t] + '</span><b>' + o.takim[t] + '</b></div>'; }).join('') + '</div>';
        if (D.evre === 'hazir') {
            h += '<div class="po-sahne">' + yuz(a, 'dev') + '<h2>' + (benAnlat ? 'Sıra sende' : k(a.ad) + ' anlatacak') + '</h2><p>' +
                (benAnlat ? (yk ? 'Kartı yalnızca sen' + (o.takimli ? ' ve karşı takım' : '') + ' göreceksin. Yasaklı kelimeleri, köklerini ve heceleri söyleme.' : 'Ayağa kalk, telefonu masadakilerden sakla. Ses ve dudak oynatmak yok.')
                    : o.takimli ? (ayni ? 'Senin takımın tahmin edecek.' : 'Karşı takım oynuyor. Kartı sen de göreceksin' + (yk ? ', yasak kelimeyi yakala.' : ', çaktırma.')) : 'Bilen puan alır, anlatan da.') + '</p>' +
                (benAnlat ? dugme('Başla: ' + o.saniye + ' saniye', 'baslat', null, 'buyuk') : '<p class="po-bekle">Hazır olunca başlatacak.</p>') + '</div>';
        } else if (D.evre === 'anlat') {
            if (o.kart) {
                h += '<div class="po-kelime' + (yk ? ' yasakli' : '') + '" data-k="k' + o.k + '"><b>' + k(o.kart.kelime) + '</b>' + (yk ? '<ul>' + o.kart.yasak.map(function (y) { return '<li>' + k(y) + '</li>'; }).join('') + '</ul>' : '') + '</div>';
                if (benAnlat) {
                    if (o.takimli) h += '<div class="po-ikili">' + dugme('Pas (' + o.pas + ')', 'pas', { k: o.k }, 'iki' + (o.pas ? '' : ' kapali')) + dugme('Bildiler!', 'bildi', { k: o.k }, 'yesil') + '</div>';
                    else h += '<div class="po-kim"><p>Kim bildi?</p><div>' + D.oyuncular.filter(function (p) { return p.id !== D.ben && p.bagli; }).map(function (p) { return '<button type="button" data-t="bildi" data-v=\'' + JSON.stringify({ k: o.k, kim: p.id }) + '\'>' + yuz(p, 'mini') + k(p.ad) + '</button>'; }).join('') + '</div></div>' + dugme('Pas (' + o.pas + ')', 'pas', { k: o.k }, 'iki' + (o.pas ? '' : ' kapali'));
                    if (yk) h += dugme('Ağzımdan kaçtı (−1)', 'yasak', { k: o.k }, 'yazi');
                } else h += yk ? dugme('YASAK! (−1)', 'yasak', { k: o.k }, 'kirmizi buyuk') : '<p class="po-ipucu">Kelimeyi belli etme, ' + k(a.ad) + ' konuşursa uyar.</p>';
            } else h += '<div class="po-sahne">' + yuz(a, 'dev') + '<h2>' + k(a.ad) + (yk ? ' anlatıyor' : ' oynuyor') + '</h2><p>Bildiğini yüksek sesle söyle!</p></div>';
        } else {
            var bildi = o.gecen.filter(function (g) { return g[1] === 'bildi'; }).length;
            h += '<div class="po-baslik"><h2>' + (benAnlat ? 'Süren bitti' : k(a.ad) + ' için süre bitti') + '</h2><p>' + (bildi ? bildi + ' kelime bilindi.' : 'Bu sefer olmadı.') + '</p></div>';
        }
        if (o.gecen.length && (D.evre === 'sonuc' || !o.kart)) h += '<ul class="po-gecen">' + o.gecen.map(function (g, i) { return '<li class="' + g[1] + '" data-k="g' + i + '"><b>' + k(g[0]) + '</b><span>' + (g[2] ? adi(g[2]) + ' bildi' : DURUM[g[1]]) + '</span></li>'; }).join('') + '</ul>';
        if (D.evre === 'sonuc' && (benAnlat || sahip())) h += '<div class="po-alt">' + dugme(o.sira < o.toplam ? 'Sıradaki' : 'Sonuçlar', 'gec', null, 'buyuk') + '</div>';
        return h + (o.takimli ? '' : serit(puanli, function (p) { return p.id === o.anlatan ? 'simdi' : ''; }));
    }

    // ---------------------------------------------------------------- 5 Saniye
    function besSaniye() {
        var o = D.o, p = kisi(o.oynayan), b = o.oynayan === D.ben, h = '<div class="po-ust-satir"><span>Kart ' + o.sira + ' / ' + o.toplam + '</span></div>';
        if (D.evre === 'hazir') h += '<div class="po-sahne">' + yuz(p, 'dev') + '<h2>' + (b ? 'Sıra sende' : 'Sıra: ' + k(p.ad)) + '</h2><p>' + (b ? 'Kart açılınca süre başlar. Beş saniyede üç tane say.' : 'Kart açılınca siz de göreceksiniz. Üçünü de sayarsa onay verin.') + '</p>' + (b ? dugme('Kartı aç', 'ac', null, 'buyuk') : '') + '</div>';
        else {
            h += '<div class="po-soru" data-k="s' + o.sira + '"><small>Üç tane</small><b>' + k(o.kart) + '</b><small>say!</small></div>';
            if (D.evre === 'say') h += sure('dev');
            if (D.evre === 'sonuc') h += '<div class="po-karar ' + (o.sonuc ? 'iyi' : 'kotu') + '"><b>' + (o.sonuc ? 'Saydı! +1' : 'Sayamadı') + '</b></div>';
            else if (b) h += '<p class="po-ipucu">' + (D.evre === 'say' ? 'Yüksek sesle say!' : 'Masa karar veriyor…') + '</p>';
            else {
                var oy = o.oy[D.ben];
                h += '<div class="po-ikili"><button type="button" class="po-btn kirmizi" data-t="oy" data-v=\'{"evet":false}\' aria-pressed="' + (oy === false) + '">Sayamadı</button><button type="button" class="po-btn yesil" data-t="oy" data-v=\'{"evet":true}\' aria-pressed="' + (oy === true) + '">Üçünü saydı</button></div>';
            }
        }
        return h + serit(puanli, function (q) { return q.id === o.oynayan ? 'simdi' : q.id === o.sonraki ? 'sonraki' : ''; });
    }

    // ---------------------------------------------------------------- Ben Kimim?
    var CEVAP = { evet: 'Evet', hayir: 'Hayır', belirsiz: 'Belli değil', bildi: 'Bildi!', yanlis: 'Değil' };
    function benKimim() {
        var o = D.o, a = kisi(o.aktif), b = o.aktif === D.ben, buldum = o.bulan.indexOf(D.ben) > -1, h = '';
        h += '<div class="po-ust-satir"><span>' + (b ? 'Sıra sende' : 'Sıra: ' + k(a.ad)) + '</span>' + (D.evre === 'cevap' ? '' : sure()) + '</div>';
        if (D.evre === 'cevap') h += '<div class="po-karar ' + (/evet|bildi/.test(o.cevap) ? 'iyi' : o.cevap === 'belirsiz' ? '' : 'kotu') + '" data-k="c"><small>' + (o.soru ? k(o.soru) : 'Sesli soru') + '</small><b>' + CEVAP[o.cevap] + '</b>' +
            (o.cevap === 'bildi' ? '<span>' + adi(o.aktif) + ': ' + k(o.kimlik[o.aktif] || o.soru) + '</span>' : o.cevap === 'evet' ? '<span>' + (b ? 'Sormaya devam et.' : k(a.ad) + ' sormaya devam ediyor.') + '</span>' : '') + '</div>';
        else if (b && D.evre === 'sira') {
            h += '<form class="po-form po-sor" data-k="sor' + o.gecmis.length + '" data-is="sor" autocomplete="off"><label><span>Cevabı evet ya da hayır olan bir soru sor</span><input name="soru" maxlength="80" placeholder="Sesli soracaksan boş bırak" enterkeyhint="send"></label><button class="po-btn buyuk" type="submit">Soruyu sor</button></form>' +
                '<form class="po-form po-sor" data-k="tah' + o.gecmis.length + '" data-is="tahmin" autocomplete="off"><label><span>Buldun mu?</span><div class="po-yan"><input name="ad" maxlength="40" placeholder="Ben kimim?" autocorrect="off" spellcheck="false" enterkeyhint="done"><button class="po-btn iki" type="submit">Tahmin et</button></div></label></form>' + dugme('Sıramı geç', 'gec', null, 'yazi');
        } else if (D.evre === 'oy') {
            h += '<div class="po-soru" data-k="o"><small>' + adi(o.aktif) + (b ? ' sordun' : ' soruyor') + '</small><b>' + (o.soru ? k(o.soru) : 'Sesli soru') + '</b></div>';
            h += b ? '<p class="po-ipucu">Masa cevaplıyor: ' + Object.keys(o.oy).length + ' cevap geldi.</p>' : '<div class="po-uclu">' + [['h', 'Hayır', 'kirmizi'], ['b', 'Bilmem', 'iki'], ['e', 'Evet', 'yesil']].map(function (x) { return '<button type="button" class="po-btn ' + x[2] + '" data-t="oy" data-v=\'{"oy":"' + x[0] + '"}\' aria-pressed="' + (o.oy[D.ben] === x[0]) + '">' + x[1] + '</button>'; }).join('') + '</div>';
        } else h += '<p class="po-ipucu">' + k(a.ad) + ' sorusunu düşünüyor.</p>';
        h += '<div class="po-kimlikler">' + D.oyuncular.filter(function (p) { return p.id in o.kimlik; }).map(function (p) {
            var kim = o.kimlik[p.id];
            return '<div class="' + (p.id === D.ben ? 'ben ' : '') + (p.id === o.aktif ? 'simdi ' : '') + (o.bulan.indexOf(p.id) > -1 ? 'buldu' : '') + '" data-k="' + p.id + '"><b>' + (kim ? k(kim) : '?') + '</b>' + yuz(p) + '<span>' + (p.id === D.ben ? 'Sen' : k(p.ad)) + '</span><small>' + (o.bulan.indexOf(p.id) > -1 ? 'Buldu · ' : '') + p.puan + ' puan</small></div>';
        }).join('') + '</div>';
        if (o.gecmis.length && !buldum) h += '<section class="po-kutu po-notlar"><h3>Şimdiye kadar öğrendiklerin</h3>' + o.gecmis.map(function (g, i) { return '<div class="' + g[1] + '" data-k="n' + i + '"><span>' + (k(g[0]) || 'Sesli soru') + '</span><b>' + CEVAP[g[1]] + '</b></div>'; }).join('') + '</section>';
        return h;
    }

    // ---------------------------------------------------------------- Tersine Turing
    function turing() {
        var o = D.o, h = '<div class="po-ust-satir"><span>' + (o.tur ? 'Tur ' + o.tur + ' / ' + o.toplam : 'Hazırlanıyor') + '</span>' + (D.evre === 'yaz' || D.evre === 'oyla' ? sure() : '') + '</div>';
        if (D.evre === 'bekle') return h + '<div class="po-sahne"><h2>Yapay zekâ masaya oturuyor</h2><p>Birazdan aranızda olacak. Onu yazdıklarından bulacaksınız.</p></div>' + serit(puanli);
        h += '<div class="po-soru" data-k="q' + o.tur + '"><small>Tek cümleyle cevapla</small><b>' + k(o.soru) + '</b></div>';
        if (D.evre === 'yaz') {
            h += '<form class="po-form" data-k="f' + o.tur + '" data-is="turing" autocomplete="off"><label><span>' + (o.ben_yazdim ? 'Cevabın gitti, süre bitene kadar değiştirebilirsin' : 'Cevabın') + '</span><input name="metin" maxlength="80" enterkeyhint="send" placeholder="Aklına ilk geleni yaz"></label><button class="po-btn buyuk" type="submit">' + (o.ben_yazdim ? 'Değiştir' : 'Gönder') + '</button></form>' +
                '<p class="po-ipucu">' + o.yazan.length + ' kişi yazdı.</p>';
            return h + serit(puanli, function (p) { return o.yazan.indexOf(p.id) > -1 ? 'simdi' : ''; });
        }
        if (D.evre === 'oyla') {
            h += '<p class="po-ipucu">Hangisi yapay zekâ? ' + o.oylayan.length + ' oy geldi.</p><div class="po-cvp">' + o.cevaplar.map(function (c) {
                return '<button type="button" data-k="' + k(c[0]) + '" data-t="suphe" data-v="' + k(JSON.stringify({ ad: c[0] })) + '" aria-pressed="' + (o.oyum === c[0]) + '"' + (c[2] ? ' disabled' : '') + '><small>' + k(c[0]) + (c[2] ? ' (sen)' : '') + '</small><b>' + k(c[1]) + '</b></button>';
            }).join('') + '</div>';
            return h + serit(puanli, function (p) { return o.oylayan.indexOf(p.id) > -1 ? 'simdi' : ''; });
        }
        if (!o.cevaplar) h += '<div class="po-karar"><b>Bu tur boş geçti</b><span>Oylama için en az iki kişi yazmalı.</span></div>';
        else {
            var kz = o.sonuc.kazanc[D.ben] || 0;
            h += '<div class="po-karar ' + (o.sonuc.yakalandi ? 'iyi' : 'kotu') + '" data-k="s' + o.tur + '"><b>' + (o.sonuc.yakalandi ? 'Yakalandı!' : 'Yapay zekâ saklandı') + '</b><span>Sen: +' + kz + ' puan</span></div><div class="po-cvp">' + o.cevaplar.map(function (c) {
                return '<div class="' + (c[2] === 'ai' ? 'ai' : '') + '" data-k="' + k(c[0]) + '"><small>' + (c[2] === 'ai' ? 'Yapay zekâ' : adi(c[2])) + '</small><b>' + k(c[1]) + '</b>' + (c[3].length ? '<em>Şüphelenen: ' + c[3].map(adi).join(', ') + '</em>' : '') + '</div>';
            }).join('') + '</div>';
        }
        return h + (sahip() ? dugme(o.tur < o.toplam ? 'Sıradaki soru' : 'Sonucu gör', 'devam', null, 'buyuk') : '') + serit(puanli);
    }

    // ---------------------------------------------------------------- Sabotaj
    var SBT = { bulanik: ['Bulandır', 'ekranını 5 saniye bulandırdı'], karistir: ['Karıştır', 'şıklarını karıştırıyor'], yari: ['Süreyi yarıla', 'süreni yarıya indirdi'] }, sbtSira = [0, 1, 2, 3], sbtSoru = '', sbtBas = 0;
    function sabotaj() {
        var o = D.o, soruda = D.evre === 'soru', no = D.el + '-' + o.sira;
        if (sbtSoru !== no) { sbtSoru = no; sbtSira = [0, 1, 2, 3]; sbtBas = Date.now() - Math.max(0, +D.ayar.sure * 1000 - (D.kalan || 0)); }
        var gecen = Date.now() - sbtBas, tip = soruda && o.etki ? o.etki[0] : '', kapali_ = o.secim !== null || !soruda || tip === 'yari' && gecen > o.yarim * 1000;
        var bulanik = tip === 'bulanik' && o.secim === null && gecen < 5000 ? ' po-sbt-bulanik' : '';
        var h = '<div class="po-ust-satir"><span>Soru ' + o.sira + ' / ' + o.toplam + '</span>' + (soruda ? sure() : '') + '</div>';
        if (soruda && o.etki) h += '<p class="po-etki" role="alert">' + adi(o.etki[1]) + ' ' + SBT[o.etki[0]][1] + '!</p>';
        h += '<div class="po-sbt" data-k="r' + no + '"><img class="' + bulanik + '" src="' + k(o.resim) + '" alt=""></div><h2 class="po-sbt-soru' + bulanik + '">' + k(o.soru) + '</h2>';
        h += '<div class="po-sbt-siklar' + bulanik + '">' + (soruda ? sbtSira : [0, 1, 2, 3]).map(function (i) {
            var s = !soruda && i === o.dogru ? 'dogru' : !soruda && i === o.secim ? 'yanlis' : i === o.secim ? 'secili' : '';
            return '<button type="button" class="' + s + '" data-t="sec" data-v=\'{"i":' + i + '}\'' + (kapali_ ? ' disabled' : '') + '>' + k(o.secenekler[i]) + '</button>';
        }).join('') + '</div>';
        if (soruda) h += '<p class="po-ipucu">' + (o.secim !== null ? 'Cevabın gitti. ' + o.cevaplayan.length + ' kişi cevapladı.' : kapali_ ? 'Süren yarıya inmişti, bu soru geçti.' : o.cevaplayan.length + ' kişi cevapladı.') + '</p>';
        else {
            var b = o.sonuc[D.ben] || {};
            h += '<div class="po-karar ' + (b.d ? 'iyi' : 'kotu') + '" data-k="c' + no + '"><b>' + (b.d ? '+' + b.p : b.c == null ? 'Cevap yok' : 'Yanlış') + '</b><span>' + (b.kart ? 'Üç doğru üst üste: sabotaj kartı kazandın!' : k(o.not_)) + '</span></div>';
            if (!o.bitti && o.kart[D.ben]) h += '<section class="po-kutu"><h3>Sabotaj kartın var (' + o.kart[D.ben] + '). Kime?</h3><div class="po-kart-sec">' + D.oyuncular.filter(function (p) { return p.id !== D.ben && p.bagli; }).map(function (p) {
                var e = o.yeni_etki[p.id];
                return '<div data-k="' + p.id + '">' + yuz(p) + '<span>' + k(p.ad) + '</span>' + (e ? '<small>' + adi(e[1]) + ' saldırdı: ' + SBT[e[0]][0].toLowerCase() + '</small>' : Object.keys(SBT).map(function (t) { return '<button type="button" data-t="sabote" data-v=\'' + JSON.stringify({ kim: p.id, tip: t }) + '\'>' + SBT[t][0] + '</button>'; }).join('')) + '</div>';
            }).join('') + '</div></section>';
            if (o.kunye[2]) h += '<p class="po-kunye">Fotoğraf: <a href="' + k(o.kunye[2]) + '" target="_blank" rel="noopener nofollow">' + k(o.kunye[0] || 'Wikimedia Commons') + '</a>' + (o.kunye[1] ? ', ' + k(o.kunye[1]) : '') + '</p>';
            if (sahip()) h += dugme(o.bitti ? 'Sonucu gör' : 'Sıradaki soru', 'devam', null, 'yazi');
        }
        return h + serit(function (p) { return p.puan + (o.kart[p.id] ? ' · ' + o.kart[p.id] + ' kart' : o.seri[p.id] ? ' · seri ' + o.seri[p.id] : ''); }, function (p) { return soruda && o.cevaplayan.indexOf(p.id) > -1 ? 'simdi' : ''; });
    }
    // Karıştırma ve bulanıklık yalnızca ekranda olur; süre yarılama sunucuda da uygulanır
    setInterval(function () {
        if (!D || D.oyun !== 'sabotaj' || D.evre !== 'soru' || !D.o || !D.o.etki || D.o.secim !== null) return;
        var g = Date.now() - sbtBas;
        if (D.o.etki[0] === 'karistir' && Math.floor(g / 2200) !== Math.floor((g - 400) / 2200)) sbtSira = sbtSira.slice().sort(function () { return Math.random() - .5; });
        goster();
    }, 400);

    // ---------------------------------------------------------------- sonuç
    function son() {
        var takim = D.o && D.o.takimli, l = D.oyuncular.slice().sort(function (a, b) { return takim ? b.kazanc - a.kazanc || b.puan - a.puan : b.puan - a.puan; }), h = '', ust = l[0];
        var berabere = l.filter(function (p) { return p.puan === ust.puan; });
        var baslik = takim ? (D.o.takim[0] === D.o.takim[1] ? 'Berabere!' : TAKIM[D.o.takim[0] > D.o.takim[1] ? 0 : 1] + ' kazandı!') : !ust || ust.puan <= 0 ? 'El bitti' : berabere.length > 1 ? 'Berabere: ' + berabere.map(function (p) { return k(p.ad); }).join(' ve ') : (ust.id === D.ben ? 'Kazandın!' : k(ust.ad) + ' kazandı!');
        h += '<div class="po-son"><img src="' + M.oyunlar[D.oyun].img + '" alt="" width="96" height="96"><h1>' + baslik + '</h1>' + (takim ? '<p class="po-son-skor">' + D.o.takim[0] + ' – ' + D.o.takim[1] + '</p>' : '') + '</div>';
        if (D.oyun === 'tersine-turing' && D.o) h += '<p class="po-ipucu">Yapay zekâ ' + D.o.toplam + ' turun ' + D.o.ai_puan + ' tanesinde saklandı. ' + (D.o.ai_puan * 2 > D.o.toplam ? 'Bu el onun.' : 'İnsanlık kazandı.') + '</p>';
        h += '<ol class="po-tablo">' + l.map(function (p, i) { return '<li data-k="' + p.id + '" style="--i:' + i + '"' + (p.id === D.ben ? ' class="ben"' : '') + '><em>' + (l.findIndex(function (q) { return q.puan === p.puan; }) + 1) + '</em>' + yuz(p) + '<span>' + k(p.ad) + (D.oyun === 'ben-kimim' && D.o && D.o.kimlik[p.id] ? '<small>' + k(D.o.kimlik[p.id]) + '</small>' : '') + '</span><b>' + p.puan + ' puan</b></li>'; }).join('') + '</ol>';
        h += '<section class="po-kutu"><h2>Gecenin sıralaması</h2><p class="po-ipucu sol">Aynı masada oynadığınız bütün oyunların puanı burada birikir.</p><div class="po-gece">' + D.oyuncular.slice().sort(function (a, b) { return b.gece - a.gece; }).map(function (p) { return '<div data-k="' + p.id + '">' + yuz(p, 'mini') + '<span>' + k(p.ad) + '</span>' + (p.kazanc ? '<em>+' + p.kazanc + '</em>' : '') + '<b>' + p.gece + '</b></div>'; }).join('') + '</div></section>';
        h += '<div class="po-alt">' + (sahip() ? '<div class="po-ikili">' + dugme('Başka oyun seç', 'lobi', null, 'iki') + dugme('Bir el daha', 'basla') + '</div>' : '<p class="po-bekle">' + k(kisi(D.sahip).ad) + ' yeni eli başlatabilir ya da başka oyun seçebilir.</p>') + '</div>';
        return h;
    }

    var CIZ = { 'tombala': tombala, 'isim-sehir': isimSehir, 'sessiz-sinema': anlat, 'yasakli-kelime': anlat, 'bes-saniye': besSaniye, 'ben-kimim': benKimim, 'sabotaj': sabotaj, 'tersine-turing': turing };
    function goster() {
        document.body.className = 'po po-masa po-oda o-' + D.oyun + ' e-' + D.evre;
        document.title = M.oyunlar[D.oyun].ad + ' · Masa ' + D.kod + ' | HangiEasy';
        document.getElementById('po-ust-ad').textContent = M.oyunlar[D.oyun].ad;
        document.getElementById('po-bitir').hidden = !(sahip() && D.evre !== 'lobi' && D.evre !== 'son');
        document.getElementById('po-oku').hidden = D.oyun !== 'tombala' || !window.speechSynthesis;
        document.getElementById('po-oku').setAttribute('aria-pressed', okur());
        ciz(D.evre === 'lobi' ? lobi() : D.evre === 'son' ? son() : CIZ[D.oyun]());
    }

    function duyur() {
        var o = D.o, e = onceki, eo = e && e.o;
        if (!e || e.oyun !== D.oyun) return;
        if (D.evre === 'lobi' && D.oyuncular.length > e.oyuncular.length) SES.gel();
        if (D.evre !== e.evre) {
            window.scrollTo({ top: 0, behavior: 'smooth' });
            if (D.evre === 'son') { SES.iyi(); konfeti(90); }
            else if (/oyla|sonuc/.test(D.evre) && /yaz|anlat|say/.test(e.evre)) SES.bitti();
            else if (D.evre === 'cevap' && o.sonuc) { o.sonuc[D.ben] && o.sonuc[D.ben].d ? SES.iyi() : SES.kotu(); if (o.sonuc[D.ben] && o.sonuc[D.ben].kart) konfeti(40); }
            else if (D.evre === 'sonuc') o.sonuc && o.sonuc.yakalandi !== false ? SES.iyi() : SES.kotu();
            else if (D.evre === 'cevap') { /evet|bildi/.test(o.cevap) ? SES.iyi() : SES.kotu(); if (o.cevap === 'bildi') konfeti(50); }
            else if (/harf|hazir|sira/.test(D.evre)) SES.gel();
            if (navigator.vibrate && o && (o.anlatan === D.ben && D.evre === 'hazir' || o.oynayan === D.ben && D.evre === 'hazir' || o.aktif === D.ben && D.evre === 'sira')) navigator.vibrate(120);
        }
        if (!o || !eo) return;
        if (D.oyun === 'tombala' && D.evre === 'oyun') {
            if (o.cikan.length > eo.cikan.length) { SES.tik(); oku(String(o.cikan[o.cikan.length - 1])); }
            if (o.duyuru && !eo.duyuru) { SES.iyi(); konfeti(60); oku(kisi(o.duyuru.kim[0]).ad + ', ' + CINKO_AD[o.duyuru.asama]); }
        }
        if (o.gecen && eo.gecen && o.gecen.length > eo.gecen.length && D.evre === 'anlat') o.gecen[o.gecen.length - 1][1] === 'bildi' ? SES.gel() : SES.kotu();
        if (o.bitiren && !eo.bitiren) SES.bitti();
    }
    function konfeti(n) {
        if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
        var e = document.createElement('div'); e.className = 'po-konfeti'; e.setAttribute('aria-hidden', 'true');
        for (var i = 0; i < n; i++) e.innerHTML += '<i class="r' + i % 10 + '" style="left:' + Math.random() * 100 + '%;animation-delay:' + Math.random() * .5 + 's;--d:' + (Math.random() * 2 - 1).toFixed(2) + '"></i>';
        document.body.appendChild(e); setTimeout(function () { e.remove(); }, 3800);
    }

    // ---------------------------------------------------------------- dokunuşlar
    document.addEventListener('click', function (e) {
        var b = e.target.closest('button, a'); if (!b) return;
        if (b.dataset.t) { b.classList.contains('kapali') || yolla(b.dataset.t, b.dataset.v ? JSON.parse(b.dataset.v) : null); return; }
        var is = b.dataset.is;
        if (is === 'isaretle') {
            if (b.getAttribute('aria-pressed') === 'true') return;
            yolla('isaretle', { sayi: +b.dataset.sayi }, function (c) { if (c.tamam) { SES.tik(); return; } b.classList.remove('salla'); void b.offsetWidth; b.classList.add('salla'); bilgi(b.dataset.sayi + ' daha çıkmadı.'); });
        } else if (is === 'paylas') {
            var v = { title: M.oyunlar[D.oyun].ad, text: M.oyunlar[D.oyun].ad + ' masası kurdum, gel oyna!', url: M.link };
            if (navigator.share) navigator.share(v).catch(function () {}); else kopyala();
        } else if (is === 'kopyala') kopyala();
        else if (is === 'cikar') { if (confirm(kisi(b.dataset.kim).ad + ' masadan çıkarılsın mı?')) yolla('cikar', { kim: b.dataset.kim }); }
        else if (is === 'ses') { sesAcik = !sesAcik; depo('parti:ses', sesAcik ? '1' : '0'); b.setAttribute('aria-pressed', sesAcik); if (sesAcik) SES.gel(); }
        else if (is === 'oku') { okuma = okur() ? '0' : '1'; depo('parti:oku', okuma); b.setAttribute('aria-pressed', okur()); bilgi(okur() ? 'Çıkan sayılar bu telefondan okunacak.' : 'Sesli okuma kapandı.'); }
        else if (is === 'bitir') { if (confirm('Oyun herkes için bitsin mi?')) yolla('bitir'); }
        else if (is === 'ayril') { if (!D || confirm('Masadan kalkmak istiyor musun?')) { kapali = true; if (D) yolla('ayril', null, git); else git(); } }
    });
    function git() { try { localStorage.removeItem(ANAHTAR); } catch (e) {} location.href = '/parti-oyunlari'; }
    function kopyala() {
        var ok = function () { bilgi('Link kopyalandı.'); }, olmadi = function () { prompt('Linki kopyala:', M.link); };
        navigator.clipboard ? navigator.clipboard.writeText(M.link).then(ok, olmadi) : olmadi();
    }
    var yaz = 0;
    function cevaplar() { return [].map.call(kok.querySelectorAll('.po-form input[name^=c]'), function (i) { return i.value; }); }
    document.addEventListener('input', function (e) {
        if (!/^c\d$/.test(e.target.name)) return;
        clearTimeout(yaz); yaz = setTimeout(function () { yolla('yaz', { cevap: cevaplar() }); }, 180);
    });
    document.addEventListener('keydown', function (e) {
        if (e.key !== 'Enter' || !/^c\d$/.test(e.target.name)) return;
        var l = [].slice.call(kok.querySelectorAll('.po-form input')), s = l[l.indexOf(e.target) + 1];
        if (s) { e.preventDefault(); s.focus(); }
    });
    document.addEventListener('submit', function (e) {
        var f = e.target; if (!f.closest('.po-masa')) return;
        e.preventDefault();
        if (f.id === 'po-gir') { var ad = f.ad.value.trim(); if (!ad) return f.ad.focus(); depo('parti:ad', ad); katil(ad); return; }
        if (f.dataset.is === 'turing') { if (!f.metin.value.trim()) return f.metin.focus(); f.metin.blur(); return yolla('cevap', { metin: f.metin.value }); }
        if (f.dataset.is === 'sor') return yolla('sor', { soru: f.soru.value });
        if (f.dataset.is === 'tahmin') { if (f.ad.value.trim().length < 2) return f.ad.focus(); return yolla('tahmin', { ad: f.ad.value }); }
        clearTimeout(yaz);
        yolla('yaz', { cevap: cevaplar() }, function () { yolla('bitti', null, function (c) { if (c.yok) bilgi('Önce bütün başlıkları ' + D.o.harf + ' ile başlayan kelimelerle doldur.'); }); });
    });

    // ---------------------------------------------------------------- bağlantı
    function adSor(hata) {
        ciz('<form id="po-gir" class="po-gir" data-k="gir"><img src="' + M.oyunlar[M.oyun].img + '" alt="" width="112" height="112"><h1>' + (M.sahip ? k(M.sahip) + ' seni ' + k(M.oyunlar[M.oyun].ad) + ' masasına çağırıyor' : k(M.oyunlar[M.oyun].ad) + ' masası') + '</h1>' +
            '<label><span>Adın</span><input name="ad" maxlength="16" placeholder="Masada görünecek adın" autocomplete="nickname" value="' + k(depo('parti:ad') || M.uye) + '" required></label>' + (hata ? '<p class="po-uyari" role="alert">' + k(hata) + '</p>' : '') +
            '<button class="po-btn buyuk" type="submit">Masaya otur</button><p class="po-ipucu">Üyelik ya da uygulama gerekmez.</p></form>');
    }
    function katil(ad) {
        soket.emit('katil', { kod: M.kod, jeton: depo(ANAHTAR), ad: ad }, function (c) {
            if (c.jeton) { depo(ANAHTAR, c.jeton); uyanikTut(); return; }
            if (c.bitti) { kapali = true; ciz('<div class="po-gir"><h1>' + k(c.hata) + '</h1><a class="po-btn buyuk" href="/parti-oyunlari">Parti oyunlarına dön</a></div>'); return; }
            if (!ad && M.kuran && depo('parti:ad')) return katil(depo('parti:ad'));
            adSor(ad ? c.hata : '');
        });
    }
    soket.on('connect', function () { bagli = true; document.getElementById('po-kopuk').hidden = true; if (!kapali) katil(); });
    soket.on('disconnect', function () { bagli = false; setTimeout(function () { if (!bagli && !kapali) document.getElementById('po-kopuk').hidden = false; }, 1200); });
    soket.on('cikarildin', function () { if (kapali) return; kapali = true; D = null; ciz('<div class="po-gir"><h1>Masadan çıkarıldın</h1><a class="po-btn buyuk" href="/parti-oyunlari">Parti oyunlarına dön</a></div>'); });
    soket.on('durum', function (d) {
        if (kapali) return;
        onceki = D; D = d; D.bitis = d.kalan !== null;
        var yeni = Date.now() + (d.kalan || 0);
        if (!onceki || onceki.evre !== d.evre || Math.abs(yeni - bitis) > 1500) sure0 = d.kalan || 1;
        bitis = yeni;
        goster(); duyur();
    });
    document.querySelector('[data-is=ses]').setAttribute('aria-pressed', sesAcik);
    try { history.replaceState(null, '', '/parti/' + M.kod); } catch (e) {}

    // Oyun sırasında ekran kapanmasın
    function uyanikTut() { if (navigator.wakeLock && document.visibilityState === 'visible') navigator.wakeLock.request('screen').catch(function () {}); }
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') { uyanikTut(); if (!soket.connected) soket.connect(); } });
})();
