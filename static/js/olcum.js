/* İsimsiz ölçüm: gerçek insan ziyaretini botlardan ayırır. Kimlik, IP ya da çerez göndermez; yalnızca olay adı, geldiği yer ve test numarası gider. */
(function () {
    'use strict';
    if (navigator.webdriver || !navigator.sendBeacon) return;
    var test = +((location.pathname.match(/^\/oyun\/(\d+)$/) || [])[1] || 0), giden = {}, hamle = 0;

    function kaynakBul() {
        var p = new URLSearchParams(location.search), k = (p.get('kaynak') || p.get('utm_source') || '').toLowerCase(), h = '';
        if (k) return k;
        if (p.get('m')) return 'meydan';
        try { h = new URL(document.referrer).hostname; } catch (e) {}
        if (!h || h === location.hostname) return 'dogrudan';
        var eslesme = [['google', /(^|\.)google\./], ['arama', /bing\.|yandex\.|duckduckgo|yahoo\./], ['tiktok', /tiktok/], ['instagram', /instagram/],
            ['youtube', /youtu/], ['x', /^t\.co$|twitter|(^|\.)x\.com$/], ['whatsapp', /whatsapp/], ['telegram', /telegram|^t\.me$/],
            ['reddit', /reddit/], ['discord', /discord/], ['facebook', /facebook|^fb\./]];
        for (var i = 0; i < eslesme.length; i++) if (eslesme[i][1].test(h)) return eslesme[i][0];
        return 'diger';
    }
    var kaynak;
    try { kaynak = sessionStorage.getItem('heKaynak'); if (!kaynak) sessionStorage.setItem('heKaynak', kaynak = kaynakBul()); } catch (e) { kaynak = kaynakBul(); }

    window.heOlc = function (olay) {        // sayfa başına her olay bir kez
        if (giden[olay]) return;
        giden[olay] = 1;
        try { navigator.sendBeacon('/api/olc', JSON.stringify({ o: olay, k: kaynak, t: test })); } catch (e) {}
    };
    function insan() {
        var gun = new Date(Date.now() + 108e5).toISOString().slice(0, 10);
        try { if (localStorage.getItem('heGun') !== gun) { localStorage.setItem('heGun', gun); window.heOlc('insan'); } } catch (e) { window.heOlc('insan'); }
        if (test) window.heOlc('test');
    }
    ['pointerdown', 'touchstart', 'keydown', 'wheel'].forEach(function (ad) {
        addEventListener(ad, function dinle(e) { if (!e.isTrusted) return; removeEventListener(ad, dinle, true); insan(); }, { capture: true, passive: true });
    });
    // Sayfada ikinci hamlesini yapan ziyaretçi oynuyor sayılır (bağlantılar ve menüler hariç)
    if (test) ['click', 'keydown'].forEach(function (ad) {
        addEventListener(ad, function (e) {
            if (!e.isTrusted || (e.target.closest && e.target.closest('a, header, nav, .mo-perde, #hakkinda'))) return;
            if (++hamle === 2) window.heOlc('oyna');
        }, true);
    });
})();
