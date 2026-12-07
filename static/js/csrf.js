// Aynı siteye giden POST/PUT/PATCH/DELETE fetch isteklerine CSRF token ekler.
// Token, sayfanın <head> kısmındaki <meta name="csrf-token"> etiketinden okunur.
(function () {
    var meta = document.querySelector('meta[name="csrf-token"]');
    if (!meta || !window.fetch) return;
    var token = meta.getAttribute('content');
    var asilFetch = window.fetch.bind(window);

    function ayniSiteMi(url) {
        try {
            return new URL(url, window.location.href).origin === window.location.origin;
        } catch (e) {
            return false;
        }
    }

    window.fetch = function (girdi, ayarlar) {
        ayarlar = ayarlar || {};
        var url = typeof girdi === 'string' ? girdi : (girdi && girdi.url) || '';
        var metod = (ayarlar.method || (girdi && girdi.method) || 'GET').toUpperCase();
        if (metod !== 'GET' && metod !== 'HEAD' && ayniSiteMi(url)) {
            var basliklar = new Headers(ayarlar.headers || (girdi && girdi.headers) || {});
            if (!basliklar.has('X-CSRFToken')) basliklar.set('X-CSRFToken', token);
            ayarlar = Object.assign({}, ayarlar, { headers: basliklar });
        }
        return asilFetch(girdi, ayarlar);
    };
})();
