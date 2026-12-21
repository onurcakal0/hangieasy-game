// Geri sayım: [data-yb-sayac] kutularını doldurur. Saat, ziyaretçinin değil sunucunun saatidir.
(function () {
    window.ybSayac = function (acilis, simdi, bitince) {
        var fark = simdi - Date.now(), bitti = simdi >= acilis;
        function iki(n) { return n < 10 ? '0' + n : '' + n; }
        function ciz() {
            var k = Math.max(0, Math.floor((acilis - Date.now() - fark) / 1000));
            var v = { gun: Math.floor(k / 86400), saat: Math.floor(k / 3600) % 24, dk: Math.floor(k / 60) % 60, sn: k % 60 };
            document.querySelectorAll('[data-yb]').forEach(function (e) { e.textContent = iki(v[e.dataset.yb]); });
            if (k === 0 && !bitti) { bitti = true; clearInterval(t); if (bitince) bitince(); }
        }
        var t = setInterval(ciz, 1000); ciz();
    };
})();
