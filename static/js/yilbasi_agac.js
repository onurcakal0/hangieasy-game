// Ağaç sayfası: süsleri dizer, dilek gönderir, gece yarısı mektupları açar.
(function () {
    var A = JSON.parse(document.getElementById('yb-veri').textContent), V = A.veri, sayfa = 0, G = null;
    var kok = document.querySelector('.yb-agac-kol'), ya = document.getElementById('ya'), $ = function (i) { return document.getElementById(i); };
    var sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;

    function sus(ad) {
        var s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), u = document.createElementNS('http://www.w3.org/2000/svg', 'use');
        s.setAttribute('viewBox', '0 0 64 64'); s.setAttribute('aria-hidden', 'true'); u.setAttribute('href', '#ys-' + ad); s.appendChild(u); return s;
    }
    function toast(m) { var t = $('yb-toast'); t.textContent = m; t.classList.add('acik'); clearTimeout(t.z); t.z = setTimeout(function () { t.classList.remove('acik'); }, 2600); }
    function gonder(yol, govde) {
        return fetch(yol, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(govde || {}) }).then(function (r) {
            return r.json().catch(function () { return {}; }).then(function (j) {
                if (!r.ok) throw new Error(j.hata || (r.status === 429 ? 'Çok hızlı gidiyorsun, biraz sonra tekrar dene.' : 'Bir sorun oldu, tekrar dene.'));
                return j;
            });
        });
    }

    // ------------------------------------------------------------ çizim
    function boy() { return G && G.uc() ? 60 : A.boy; }      // 3D ağacın çevresine daha çok süs sığar
    function ciz(yeniVar) {
        var D = V.dilekler, n = D.length, son = Math.max(0, Math.ceil(n / boy()) - 1);
        if (yeniVar) sayfa = son;
        sayfa = Math.min(sayfa, son);
        ya.querySelectorAll('.ya-sus').forEach(function (e) { e.remove(); });
        if (G) G.yenile(yeniVar ? n - 1 - sayfa * boy() : -1);
        if (!(G && G.uc())) D.slice(sayfa * A.boy, (sayfa + 1) * A.boy).forEach(function (d, j) {
            var i = sayfa * A.boy + j, e = document.createElement(A.sahip ? 'button' : 'span');
            e.className = 'ya-sus' + (yeniVar && i === n - 1 ? ' yeni' : '') + (V.acildi && A.sahip && !d.okundu ? ' acilmadi' : '');
            e.style.left = A.yerler[j][0] / 6 + '%'; e.style.top = A.yerler[j][1] / 7.6 + '%';
            e.appendChild(sus(d.sus));
            if (A.sahip) {
                e.type = 'button';
                e.setAttribute('aria-label', d.kendim ? 'Kendine yazdığın mektup' : d.isim + ' adlı kişinin dileği');
                e.addEventListener('click', function () { susSec(i); });
            }
            ya.appendChild(e);
        });
        var sy = $('yb-sayfala');
        sy.hidden = son === 0; sy.querySelector('span').textContent = (sayfa + 1) + ' / ' + (son + 1);
        sy.children[0].disabled = sayfa === 0; sy.children[2].disabled = sayfa === son;

        var c = document.body.classList;
        c.toggle('yanik', n >= 1); c.toggle('hediyeli', n >= 5); c.toggle('kardanadamli', n >= 10); c.toggle('kuzeyli', n >= 20); c.toggle('efsane', n >= 40);
        document.querySelectorAll('[data-sayi]').forEach(function (e) { e.textContent = n; });
        var onceki = 0, sonraki = null;
        document.querySelectorAll('.yb-asama i').forEach(function (e, i) {
            var h = A.asamalar[i][0];
            e.style.setProperty('--d', Math.max(0, Math.min(100, 100 * (n - onceki) / (h - onceki))) + '%');
            if (n < h && !sonraki) sonraki = A.asamalar[i];
            onceki = h;
        });
        document.querySelectorAll('[data-asama]').forEach(function (e) {
            e.textContent = sonraki ? sonraki[2] + ' ' + (sonraki[0] - n) + ' dilek daha: ' + sonraki[1].toLocaleLowerCase('tr') : '👑 Efsane ağaç! Bütün aşamalar tamam.';
        });
        if (A.sahip) liste();
    }
    function susSec(i) { var d = V.dilekler[i]; V.acildi ? mektupAc(i) : toast((d.kendim ? '💌 Kendine mektubun' : '🔒 ' + d.isim) + ' · 1 Ocak 00.00’da açılır'); }
    $('yb-sayfala').children[0].onclick = function () { sayfa--; ciz(); };
    $('yb-sayfala').children[2].onclick = function () { sayfa++; ciz(); };

    function liste() {
        var ul = $('yb-liste'); if (!ul) return;
        ul.textContent = ''; $('yb-liste-kart').hidden = !V.dilekler.length;
        V.dilekler.forEach(function (d, i) {
            var li = document.createElement('li'), ad = document.createElement('span'), b = document.createElement('button');
            ad.textContent = d.kendim ? 'Kendime mektup' : d.isim;
            li.appendChild(sus(d.sus)); li.appendChild(ad);
            if (V.acildi) { var o = document.createElement('button'); o.type = 'button'; o.textContent = d.okundu ? 'Tekrar oku' : 'Aç'; o.onclick = function () { mektupAc(i); }; li.appendChild(o); }
            b.type = 'button'; b.textContent = 'Sil';
            b.onclick = function () {
                if (!confirm((d.kendim ? 'Kendine yazdığın mektup' : d.isim + ' adlı kişinin dileği') + ' kalıcı olarak silinsin mi?')) return;
                gonder('/api/yilbasi/dilek-sil/' + d.id).then(function (j) { V = j.veri; ciz(); durum(); }).catch(function (e) { toast(e.message); });
            };
            li.appendChild(b); ul.appendChild(li);
        });
    }

    function durum() {
        document.querySelectorAll('[data-once]').forEach(function (e) { e.hidden = V.acildi; });
        document.querySelectorAll('[data-sonra]').forEach(function (e) { e.hidden = !V.acildi; });
        if (!A.sahip) return;
        var kalan = V.dilekler.filter(function (d) { return !d.okundu; }).length, b = $('yb-ac');
        b.hidden = !V.dilekler.length;
        b.textContent = kalan ? '💌 ' + (kalan === V.dilekler.length ? 'Mektupları aç' : kalan + ' mektup daha var') + '' : 'Mektupları tekrar oku';
        $('yb-son-mektup').hidden = V.acildi && !V.dilekler.length;
        $('yb-kabul').textContent = V.acik ? 'Yeni dilek kabulünü durdur' : 'Dilek kabulünü yeniden aç';
    }

    // ------------------------------------------------------------ paylaşım
    function kopyala() {
        var tamam = function () { toast('Link kopyalandı 🎄'); };
        if (navigator.clipboard) navigator.clipboard.writeText(A.link).then(tamam, function () { $('yb-adres').select(); });
        else { $('yb-adres').select(); document.execCommand('copy'); tamam(); }
    }
    if ($('yb-kopya')) $('yb-kopya').onclick = kopyala;
    document.querySelectorAll('[data-hikaye]').forEach(function (b) {
        b.onclick = function () {
            b.disabled = true;
            fetch(A.hikaye).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (bl) {
                var f = new File([bl], 'yilbasi-agacim.png', { type: 'image/png' });
                if (matchMedia('(pointer: coarse)').matches && navigator.canShare && navigator.canShare({ files: [f] })) return navigator.share({ files: [f] }).catch(function () {});
                var a = document.createElement('a'); a.href = URL.createObjectURL(bl); a.download = f.name; a.click();
                setTimeout(function () { URL.revokeObjectURL(a.href); }, 5000); toast('Görsel indirildi. Linki de hikâyene ekle!');
            }).catch(function () { toast('Görsel hazırlanamadı, tekrar dene.'); }).then(function () { b.disabled = false; });
        };
    });
    if ($('yb-diger')) {
        if (!navigator.share) $('yb-diger').hidden = true;
        $('yb-diger').onclick = function () { navigator.share({ title: A.ad, text: A.metin, url: A.link }).catch(function () {}); };
    }

    // ------------------------------------------------------------ 2026'dan Son Mektup (PDF)
    if ($('yb-pdf')) $('yb-pdf').onclick = function () {
        var b = this, p = $('yb-pdf-paylas'), eski = 'PDF’i indir';
        b.disabled = true; p.hidden = true; b.textContent = 'Mektubun hazırlanıyor…';
        new Promise(function (tamam, hata) {      // çizim kodu yalnızca istenince iner
            if (window.ybMektup) return tamam();
            var s = document.createElement('script'); s.src = A.mektup; s.onload = tamam; s.onerror = function () { s.remove(); hata(); }; document.head.appendChild(s);
        }).then(function () {
            return ybMektup({ ad: A.ad, kisi: A.kisi, dilekler: V.dilekler, yerler: A.yerler, logo: A.logo, ilerleme: function (i, n) { b.textContent = 'Hazırlanıyor: ' + i + ' / ' + n + ' sayfa'; } });
        }).then(function (bl) {
            var f = new File([bl], '2026dan-son-mektup.pdf', { type: 'application/pdf' }), a = document.createElement('a');
            a.href = URL.createObjectURL(f); a.download = f.name; document.body.appendChild(a); a.click(); a.remove();
            setTimeout(function () { URL.revokeObjectURL(a.href); }, 60000);
            toast('Mektubun indirildi 📜'); eski = 'Tekrar indir';
            if (navigator.canShare && navigator.canShare({ files: [f] })) { p.hidden = false; p.onclick = function () { navigator.share({ files: [f] }).catch(function () {}); }; }
        }).catch(function () { toast('PDF hazırlanamadı, tekrar dene.'); }).then(function () { b.disabled = false; b.textContent = eski; });
    };

    // ------------------------------------------------------------ dilek yazma
    var dp = $('yb-dilek'), form = $('yb-form');
    document.querySelectorAll('[data-dilek-ac]').forEach(function (b) { b.onclick = function () { dp.showModal(); }; });
    document.querySelectorAll('.yb-kapat').forEach(function (b) { b.onclick = function () { b.closest('dialog').close(); }; });
    document.querySelectorAll('dialog').forEach(function (d) { d.addEventListener('click', function (e) { if (e.target === d && d !== dp) d.close(); }); });
    if (form) {
        var ta = form.metin, say = function () { $('yb-harf').textContent = ta.value.length + ' / ' + ta.maxLength; }, sira = Math.floor(Math.random() * A.ilham.length);
        ta.addEventListener('input', say);
        $('yb-ilham').onclick = function () { ta.value = A.ilham[sira++ % A.ilham.length]; say(); ta.focus(); };
        form.addEventListener('submit', function (e) {
            e.preventDefault();
            var h = $('yb-hata'), b = form.querySelector('[type=submit]'); h.hidden = true; b.disabled = true;
            gonder('/api/yilbasi/dilek/' + A.kod, { isim: form.isim ? form.isim.value : '', metin: ta.value, sus: form.sus.value, site: form.site.value }).then(function (j) {
                dp.close(); ta.value = ''; say();
                if (j.veri) V = j.veri;
                ciz(true); durum();
                kok.scrollIntoView({ behavior: sakin ? 'auto' : 'smooth', block: 'start' });
                if (!A.sahip) { $('yb-tesekkur').hidden = false; $('yb-davet').hidden = true; if (j.kalan <= 0) $('yb-bir-daha').hidden = true; }
                toast(A.sahip ? 'Mektubun mühürlendi 💌' : 'Dileğin ağaca asıldı 🎄');
            }).catch(function (e) { h.textContent = e.message; h.hidden = false; }).then(function () { b.disabled = false; });
        });
    }

    // ------------------------------------------------------------ mektup okuma
    var mp = $('yb-mektup'), acikNo = 0;
    function mektupAc(i) {
        acikNo = i; var d = V.dilekler[i];
        mp.classList.remove('acik');
        $('yb-kimden').textContent = d.kendim ? 'Geçen yılki senden' : d.isim + ' sana yazdı';
        $('yb-metin').textContent = d.metin; $('yb-imza').textContent = d.kendim ? 'Ben' : d.isim; $('yb-tarih').textContent = d.tarih;
        $('yb-kacinci').textContent = (i + 1) + ' / ' + V.dilekler.length;
        $('yb-once').disabled = i === 0; $('yb-sonra').disabled = i === V.dilekler.length - 1;
        if (!mp.open) mp.showModal();
        if (d.okundu) mp.classList.add('acik');
    }
    if (mp) {
        $('yb-zarf').onclick = function () {
            var d = V.dilekler[acikNo]; if (mp.classList.contains('acik')) return;
            mp.classList.add('acik');
            if (!d.okundu) { d.okundu = true; gonder('/api/yilbasi/okundu/' + d.id).catch(function () {}); ciz(); durum(); }
        };
        $('yb-once').onclick = function () { mektupAc(acikNo - 1); };
        $('yb-sonra').onclick = function () { mektupAc(acikNo + 1); };
        $('yb-ac').onclick = function () { var i = V.dilekler.findIndex(function (d) { return !d.okundu; }); mektupAc(i < 0 ? 0 : i); };
        $('yb-kabul').onclick = function () { gonder('/api/yilbasi/kabul', { acik: !V.acik }).then(function (j) { V.acik = j.acik; durum(); toast(j.acik ? 'Ağacın yeni dileklere açık.' : 'Yeni dilek kabulü durdu.'); }).catch(function (e) { toast(e.message); }); };
        $('yb-sil').onclick = function () {
            if (!confirm('Ağacın ve üstündeki ' + V.dilekler.length + ' dilek kalıcı olarak silinecek. Bu geri alınamaz. Silinsin mi?')) return;
            gonder('/api/yilbasi/agac-sil').then(function () { location.href = '/yilbasi'; }).catch(function (e) { toast(e.message); });
        };
    }

    // ------------------------------------------------------------ havai fişek
    function havai() {
        if (sakin) return;
        var c = document.createElement('canvas'), x = c.getContext('2d'), p = [], t0 = performance.now(), sonraki = 0;
        c.className = 'yb-havai'; document.body.appendChild(c); c.width = innerWidth; c.height = innerHeight;
        var renk = ['#ffcf5a', '#ff3d9a', '#3de0ff', '#3ddc97', '#fff4ec', '#ff9f1c'], once = t0;
        (function kare(t) {
            var dt = Math.min(40, t - once) / 16; once = t;
            if (t - t0 > sonraki && t - t0 < 7000) {
                sonraki += 480; var X = c.width * (.12 + .76 * Math.random()), Y = c.height * (.12 + .35 * Math.random()), r = renk[Math.floor(Math.random() * 6)];
                for (var i = 0; i < 54; i++) { var a = Math.PI * 2 * i / 54, h = 2 + Math.random() * 4.5; p.push({ x: X, y: Y, a: Math.cos(a) * h, b: Math.sin(a) * h, o: 1, r: r }); }
            }
            x.clearRect(0, 0, c.width, c.height);
            p = p.filter(function (q) { q.x += q.a * dt; q.y += q.b * dt; q.b += .05 * dt; q.a *= .985; q.o -= .012 * dt; if (q.o <= 0) return false; x.globalAlpha = q.o; x.fillStyle = q.r; x.fillRect(q.x, q.y, 3, 3); return true; });
            if (t - t0 < 7000 || p.length) requestAnimationFrame(kare); else c.remove();
        })(t0);
    }

    // ------------------------------------------------------------ canlı yenileme ve gece yarısı
    function yenile() {
        return fetch('/api/yilbasi/agac/' + A.kod).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (v) {
            var arti = v.dilekler.length > V.dilekler.length, acildi = v.acildi && !V.acildi;
            var fark = arti || acildi || v.dilekler.length !== V.dilekler.length;
            V = v; if (fark) { ciz(arti); durum(); }
            if (arti && A.sahip) toast('Ağacına yeni bir dilek asıldı 🎄');
            if (acildi) havai();
            return v;
        });
    }
    setInterval(function () { if (!document.hidden && !document.querySelector('dialog[open]')) yenile().catch(function () {}); }, 45000);
    function geceYarisi() {   // herkes aynı saniyede sormasın diye 25 saniyeye dağıtılır
        setTimeout(function dene() { yenile().then(function (v) { if (!v.acildi) setTimeout(dene, 2000 + Math.random() * 3000); }).catch(function () { setTimeout(dene, 4000 + Math.random() * 6000); }); }, Math.random() * 25000);
        toast('🎆 Mutlu yıllar! Mektuplar birazdan açılıyor');
    }
    ybSayac(A.acilis, V.simdi, geceYarisi);
    ciz(); durum();
    if (window.ybGorunum) G = ybGorunum(kok.querySelector('.yb-sahne'), {
        motor: A.motor, tema: A.tema, tepe: A.tepe, giris: true, sayi: function () { return V.dilekler.length; },
        susler: function () { return V.dilekler.slice(sayfa * 60, (sayfa + 1) * 60).map(function (d) { return { sus: d.sus, ad: A.sahip ? (d.kendim ? 'Ben' : d.isim) : '', isaret: V.acildi && A.sahip && !d.okundu }; }); },
        tikla: function (i) { if (A.sahip) susSec(sayfa * 60 + i); }, degisti: function () { sayfa = 0; if (G) ciz(); }
    });
    if (V.acildi && A.sahip && V.dilekler.some(function (d) { return !d.okundu; })) havai();
})();
