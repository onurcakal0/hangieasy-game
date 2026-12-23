/* Ödüllü reklam (Google Ad Placement API). Düğme yalnızca elde reklam varsa çıkar; ödül yalnızca reklam tamamlanınca verilir.
   heOdullu(ad, { goster(izle), gizle(), odul(), duraklat(), devam() }) */
(function () {
    'use strict';
    window.adsbygoogle = window.adsbygoogle || [];
    var adBreak = function (o) { window.adsbygoogle.push(o); };
    adBreak({ preloadAdBreaks: 'on', sound: 'off' });
    window.heOdullu = function (ad, s) {
        var durdu = false, bekci = null;
        function dur() { if (!durdu) { durdu = true; if (s.duraklat) s.duraklat(); } }
        function surdur() { clearTimeout(bekci); if (durdu) { durdu = false; if (s.devam) s.devam(); } }
        adBreak({
            type: 'reward', name: ad,
            beforeReward: function (reklamiAc) {
                s.goster(function () { dur(); bekci = setTimeout(surdur, 6000); reklamiAc(); });   // reklam açılmazsa oyun 6 sn sonra sürer
            },
            beforeAd: function () { clearTimeout(bekci); dur(); },
            afterAd: function () {},
            adDismissed: function () {},
            adViewed: function () { s.odul(); },
            adBreakDone: function () { if (s.gizle) s.gizle(); surdur(); }
        });
    };
})();
