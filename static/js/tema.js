// Koyu / açık tema düğmesi. Tercih çerezde durur; sayfa sunucudan doğru renklerle gelir, parlama olmaz.
(function () {
    if (window.__tema) return; window.__tema = 1;
    var kok = document.documentElement, acik = kok.dataset.tema === 'acik', EN = kok.lang === 'en';
    var oyun = /^\/(oyun|guess-|passaparola|kim-he-coiner|duello|yayin|canli|test-olustur|soru-ekle|mod-duzenle|yilbasi\/kur)/.test(location.pathname), basladi = false;
    if (oyun) ['pointerdown', 'keydown'].forEach(function (t) {
        addEventListener(t, function (e) { if (!e.target.closest || !e.target.closest('.tm-dugme')) basladi = true; }, true);
    });
    function degistir() {
        if (basladi && !confirm(EN ? 'The page will reload and your progress here will be lost. Switch theme?' : 'Sayfa yenilenecek, buradaki ilerlemen sıfırlanacak. Tema değişsin mi?')) return;
        document.cookie = 'he_tema=' + (acik ? 'koyu' : 'acik') + ';path=/;max-age=31536000;samesite=lax' + (location.protocol === 'https:' ? ';secure' : '');
        location.reload();
    }
    var ad = acik ? (EN ? 'Dark mode' : 'Koyu tema') : (EN ? 'Light mode' : 'Açık tema');
    var ay = '<path d="M20 14.500A8.500 8.500 0 1 1 9.500 4a7 7 0 0 0 10.500 10.500z"/>', gunes = '<circle cx="12" cy="12" r="4.500"/><path d="M12 2v2.500M12 19.500V22M2 12h2.500M19.500 12H22M4.900 4.900l1.800 1.800M17.300 17.300l1.800 1.800M4.900 19.100l1.800-1.800M17.300 6.700l1.800-1.800"/>';
    function doldur(b) {
        b.type = 'button'; b.title = ad; b.setAttribute('aria-label', ad);
        b.innerHTML = '<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (acik ? ay : gunes) + '</svg>';
        b.addEventListener('click', degistir);
    }
    var st = document.createElement('style');
    st.textContent = '.tm-dugme{display:grid;place-items:center;width:40px;height:40px;padding:0;border-radius:50%;cursor:pointer;flex:none;' +
        (acik ? 'background:#fff;color:#4a2c86;border:1px solid #d9c9f0;box-shadow:0 4px 14px rgba(74,38,130,.16)' : 'background:#2a1b52;color:#ffcf5a;border:1px solid rgba(255,255,255,.2)') + '}' +
        '.tm-dugme:hover{border-color:#ff9f1c}.tm-yuzen{position:fixed;left:12px;bottom:60px;z-index:96}@media print{.tm-dugme{display:none}}' +
        '@media(min-width:861px){.tm-var .tm-yuzen{display:none}}@media(max-width:860px){.tm-dugme:not(.tm-yuzen){display:none}}';
    document.head.appendChild(st);
    var yer = document.querySelectorAll('[data-tema-dugme]');
    yer.forEach(function (b) { b.classList.add('tm-dugme'); b.hidden = false; doldur(b); });
    if (yer.length) kok.classList.add('tm-var');
    var y = document.createElement('button'); y.className = 'tm-dugme tm-yuzen'; doldur(y); document.body.appendChild(y);
})();
