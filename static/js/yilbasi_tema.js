// Yılbaşı süslemesi: ışık dizisi, hafif kar, geniş ekranda kenar figürleri, oturumda bir kez geçen kızak.
// Oyun sayfalarında yalnızca kenarlarda çok seyrek kar olur; oyunun üstüne bir şey binmez.
(function () {
    if (window.__yt) return; window.__yt = 1;
    var kok = document.documentElement, yol = location.pathname, EN = kok.lang === 'en';
    var oyun = /^\/(oyun|guess-|passaparola|kim-he-coiner|world-cup|duello|yayin|canli|test-olustur|boss)/.test(yol);
    var sahne = document.body.dataset.yilbasi === 'sahne';
    var sakin = matchMedia('(prefers-reduced-motion: reduce)').matches, kapali = false;
    try { kapali = localStorage.getItem('he_kar') === '0'; } catch (e) {}

    function ekle(sinif, html, etiket) {
        var e = document.createElement(etiket || 'div'); e.className = sinif; e.innerHTML = html || '';
        if (!etiket) e.setAttribute('aria-hidden', 'true');
        document.body.appendChild(e); return e;
    }

    // --- ışık dizisi (sayfanın en üstünde, kaydırınca gider)
    var G = Math.max(screen.width, innerWidth), R = ['#ffd166', '#ff6b6b', '#3de0ff', '#ff7abe', '#96f0aa'], tel = 'M0 0', am = '', n = 0;
    for (var x = 0; x < G; x += 120) {
        tel += 'Q' + (x + 60) + ' 22 ' + (x + 120) + ' 0';
        [.25, .5, .75].forEach(function (t) { am += '<circle cx="' + (x + 120 * t) + '" cy="' + (2 * t * (1 - t) * 22 + 5) + '" r="3.6" fill="' + R[n++ % 5] + '"/>'; });
    }
    if (getComputedStyle(document.body).position === 'static') document.body.style.position = 'relative';
    ekle('yt-isik', '<svg width="' + G + '" height="26"><path d="' + tel + '" fill="none" stroke="#0f5a3f" stroke-width="2.5"/>' + am + '</svg>');

    // --- logoya şapka
    var logo = document.querySelector('header .logo, nav .logo, .ust .logo, .navbar .logo');
    if (logo && !logo.querySelector('svg')) {
        logo.style.position = 'relative'; logo.style.overflow = 'visible';
        logo.insertAdjacentHTML('beforeend', '<svg class="yt-sapka" viewBox="0 0 52 44" aria-hidden="true"><path d="M8 34C10 14 24 4 40 8c5 1 8 6 7 12-4-4-8-4-10-2 3 5 5 10 5 16z" fill="#e5394e"/><rect x="3" y="31" width="42" height="10" rx="5" fill="#fff"/><circle cx="46" cy="22" r="5.500" fill="#fff"/></svg>');
    }

    // --- kenar figürleri
    if (!oyun && !sahne) {
        ekle('yt-kose sol', '<svg viewBox="0 0 200 270"><ellipse cx="100" cy="262" rx="110" ry="18" fill="#dfe9fb"/><path d="M90 215h22v36H90z" fill="#6b4531"/>' +
            '<path d="M100 122 22 226q20 14 39 3 19 12 39 1 20 11 39-1 20 11 39-3z" fill="#15603f"/><path d="M100 72 36 166q16 12 32 3 16 11 32 1 16 10 32-1 16 9 32-3z" fill="#1c7a50"/><path d="M100 28 52 106q12 10 24 2 12 10 24 1 12 9 24-1 12 8 24-2z" fill="#26935f"/>' +
            '<path d="m100 4 6.500 14 15.500 2-11.500 10.500 3 15.500L100 38.500 86.500 46l3-15.500L78 20l15.500-2z" fill="#ffcf5a"/>' +
            '<g><circle cx="84" cy="90" r="6" fill="#ff6b6b"/><circle cx="114" cy="84" r="5" fill="#ffd166"/><circle cx="68" cy="146" r="7" fill="#3de0ff"/><circle cx="104" cy="140" r="6" fill="#ff7abe"/><circle cx="136" cy="150" r="7" fill="#ffd166"/><circle cx="52" cy="208" r="7" fill="#ffd166"/><circle cx="92" cy="200" r="7" fill="#ff6b6b"/><circle cx="128" cy="208" r="7" fill="#96f0aa"/><circle cx="155" cy="212" r="6" fill="#ff7abe"/></g>' +
            '<rect x="16" y="226" width="42" height="32" rx="4" fill="#ff3d9a"/><path d="M33 226h8v32h-8z" fill="#ffe3b0"/><path d="M37 226c-4-12-18-10-15-3 2 4 9 4 15 3 6 1 13 1 15-3 3-7-11-9-15 3z" fill="#ffe3b0"/>' +
            '<rect x="138" y="232" width="34" height="27" rx="4" fill="#8b5cf6"/><path d="M151 232h8v27h-8z" fill="#ffd166"/></svg>');
        ekle('yt-kose sag', '<svg viewBox="0 0 200 250"><ellipse cx="100" cy="243" rx="108" ry="17" fill="#dfe9fb"/>' +
            '<path d="M128 118c40-10 62 30 56 82-2 24-14 36-34 36h-30z" fill="#8a5636"/><path d="M128 118c12-8 26-6 32 4l-8 10-26-4z" fill="#6b3f25"/>' +
            '<path d="M58 206h28v30H52c-2-10 2-14 6-16zM94 206h28v14c5 2 8 6 7 16H94z" fill="#2a1a3d"/>' +
            '<path d="M44 204c0-52 12-86 46-86s46 34 46 86c0 10-92 10-92 0z" fill="#d92b45"/><path d="M82 120h16v90H82z" fill="#fff6f0"/><path d="M45 176h90l1 15H44z" fill="#2a1a3d"/><rect x="79" y="173" width="22" height="21" rx="4" fill="none" stroke="#ffcf5a" stroke-width="5"/>' +
            '<path d="M52 136c-22 10-30 28-28 46l16 2c0-14 8-22 20-26z" fill="#c02038"/><circle cx="31" cy="188" r="11" fill="#2f8f5b"/><path d="M126 134c14 4 22 0 28-10l12 10c-10 18-26 24-40 20z" fill="#c02038"/><circle cx="160" cy="124" r="11" fill="#2f8f5b"/>' +
            '<circle cx="90" cy="88" r="32" fill="#ffd3b6"/><path d="M56 88c-4 46 14 66 34 66s38-20 34-66c-6 14-18 12-34 12s-28 2-34-12z" fill="#fff"/><path d="M66 100c8-10 18-8 24-2 6-6 16-8 24 2-8 8-18 8-24 3-6 5-16 5-24-3z" fill="#eef3ff"/><path d="M83 110q7 6 14 0" stroke="#c0455a" stroke-width="3" fill="none" stroke-linecap="round"/>' +
            '<circle cx="79" cy="84" r="3.500" fill="#2a1a3d"/><circle cx="101" cy="84" r="3.500" fill="#2a1a3d"/><circle cx="90" cy="93" r="6" fill="#ff9d86"/><circle cx="69" cy="94" r="5" fill="#ffb09c"/><circle cx="111" cy="94" r="5" fill="#ffb09c"/>' +
            '<path d="M58 70c2-36 34-54 60-40 14 8 18 22 14 38-6-10-10-14-14-14 4 6 5 11 4 16z" fill="#d92b45"/><rect x="52" y="62" width="76" height="16" rx="8" fill="#fff"/><circle cx="132" cy="70" r="9" fill="#fff"/></svg>');
    }

    // --- kar: hafif, seyrek, saniyede 30 kare; sekme gizliyken durur
    if (!sakin) {
        var c = ekle('yt-kar', '', 'canvas'), k = c.getContext('2d'), W, H, P = [], son = 0;
        c.setAttribute('aria-hidden', 'true');
        var boyutla = function () {
            W = c.width = innerWidth; H = c.height = innerHeight;
            var adet = Math.round(Math.min(sahne ? 90 : 64, W / (sahne ? 13 : 20)) * (oyun ? .5 : 1));
            while (P.length < adet) P.push({ x: Math.random(), y: Math.random() * H, r: .9 + Math.random() * 2.1, v: .35 + Math.random() * .75, f: Math.random() * 6 });
            P.length = adet;
        };
        boyutla(); addEventListener('resize', boyutla);
        requestAnimationFrame(function kare(t) {
            requestAnimationFrame(kare);
            if (kapali || document.hidden || t - son < 32) return;
            son = t; k.clearRect(0, 0, W, H); k.fillStyle = kok.dataset.tema === 'acik' ? '#a78fd6' : '#fff';
            P.forEach(function (p) {
                p.y += p.v * 1.6; if (p.y > H + 4) { p.y = -4; p.x = Math.random(); }
                var X = p.x * W + Math.sin(t / 2400 + p.f) * 16, kenar = Math.abs(p.x - .5) * 2;   // 0 orta, 1 kenar
                k.globalAlpha = sahne ? .55 : oyun ? (kenar > .74 ? .4 : 0) : .22 + .43 * kenar * kenar;
                if (k.globalAlpha) { k.beginPath(); k.arc(X, p.y, p.r, 0, 6.3); k.fill(); }
            });
        });

        // --- düğme: karı kapat / aç (tercih saklanır)
        var d = ekle('yt-dugme', '❄', 'button'); d.type = 'button';
        var uygula = function () { kok.classList.toggle('yt-kapali', kapali); d.setAttribute('aria-pressed', String(!kapali)); d.title = kapali ? (EN ? 'Turn snow on' : 'Karı aç') : (EN ? 'Turn snow off' : 'Karı kapat'); d.setAttribute('aria-label', d.title); };
        d.onclick = function () { kapali = !kapali; try { localStorage.setItem('he_kar', kapali ? '0' : '1'); } catch (e) {} if (kapali) k.clearRect(0, 0, W, H); uygula(); };
        uygula();

        // --- kızak: ana sayfada, oturumda bir kez
        var gordu = true; try { gordu = sessionStorage.getItem('he_kizak'); } catch (e) {}
        if ((yol === '/' || yol === '/dashboard' || yol === '/yilbasi') && !gordu) setTimeout(function () {
            if (kapali || document.hidden) return;
            try { sessionStorage.setItem('he_kizak', '1'); } catch (e) {}
            var geyik = function (x, burun) { return '<g transform="translate(' + x + ' 0)"><path d="M10 44c0-8 6-12 16-12h14l8-14 8 2 4 7-8 4-6 14-4 5 3 14h-4l-6-13H20l-7 13H9l4-14z" fill="#a8693c"/><path d="M50 19c-6-4-7-10-5-15M54 18c0-6 4-9 8-11M47 10l-6-3M57 12l6 1" stroke="#e8c79a" stroke-width="2.400" fill="none" stroke-linecap="round"/><circle cx="61" cy="26" r="' + (burun ? 3.4 : 1.8) + '" fill="' + (burun ? '#ff3d4f' : '#3b2036') + '"/></g>'; };
            var z = ekle('yt-kizak', '<svg viewBox="0 0 270 80"><path d="M70 44h150" stroke="#ffcf5a" stroke-width="1.800"/>' + geyik(125) + geyik(200, 1) +
                '<path d="M8 28c2 22 10 32 26 32h40c12 0 16-10 14-20-8 6-20 8-32 6-14-2-20-22-48-18z" fill="#d92b45"/><path d="M12 72h72c10 0 14-6 12-12M30 60v12M70 60v12" stroke="#ffcf5a" stroke-width="3" fill="none"/><path d="M10 32c-4-14 10-24 22-16 8 6 6 18 2 24z" fill="#8a5636"/><path d="M46 48c-2-16 4-24 14-24s16 10 14 24z" fill="#e5394e"/><circle cx="61" cy="19" r="8" fill="#ffd3b6"/><path d="M53 20c0 12 4 15 9 15s8-4 8-13c-4 3-12 3-17-2z" fill="#fff"/><path d="M52 16c0-12 14-14 20-4l4 6-8-2z" fill="#d92b45"/></svg>');
            z.addEventListener('animationend', function () { z.remove(); });
        }, 6000);
    }
})();
