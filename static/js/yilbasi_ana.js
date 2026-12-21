// Ana sayfadaki yılbaşı sahnesi: ağacı silkeleme, süslere dokunma, link paylaşma.
(function () {
    var S = document.getElementById('ya-ana'); if (!S) return;
    var A = S.querySelector('.ya-ana-agac'), B = S.querySelector('.ya-ana-balon');
    var sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var RENK = ['#ffd166', '#ff6b6b', '#3de0ff', '#ff7abe', '#96f0aa', '#fff'];
    var LAF = ['Hoop, tuttum seni!', 'Gıdıklanıyorum 😄', 'Süslerim düşecek!', 'Bir daha, bir daha!', 'Dileğini tuttun mu?', 'Üşüdüm, sarıl bana', 'Kar yağıyooor ❄️', 'Hediyelere dokunma 🤫', 'Mutlu yıllar 🎉'], n = 0;

    // Patlayan parçacıklar: x, y sahneye göre
    function patlat(x, y, adet, guc) {
        if (sakin || !S.animate) return;
        for (var i = 0; i < adet; i++) {
            var p = document.createElement('i'), a = Math.random() * 6.3, u = guc * (.4 + Math.random()), b = 6 + Math.random() * 8;
            p.className = 'ya-ana-parca';
            p.style.cssText = 'left:' + x + 'px;top:' + y + 'px;width:' + b + 'px;height:' + (i % 3 ? b : b / 2) + 'px;background:' + RENK[i % 6] + ';border-radius:' + (i % 3 ? '50%' : '2px');
            S.appendChild(p);
            var dx = Math.cos(a) * u, dy = Math.sin(a) * u;
            p.animate([{ transform: 'none', opacity: 1 }, { transform: 'translate(' + dx + 'px,' + (dy - 30) + 'px) rotate(300deg)', opacity: 1, offset: .5, easing: 'ease-in' },
                { transform: 'translate(' + dx * 1.2 + 'px,' + (dy + 150) + 'px) rotate(700deg)', opacity: 0 }], { duration: 1100 + Math.random() * 700, easing: 'ease-out' }).onfinish = p.remove.bind(p);
        }
    }
    function yeniden(e, sinif) { e.classList.remove(sinif); void e.offsetWidth; e.classList.add(sinif); }

    A.addEventListener('click', function (o) {
        var s = S.getBoundingClientRect(), r = A.getBoundingClientRect(), sus = o.target.closest('.ya-sus');
        B.textContent = LAF[n++ % LAF.length];
        if (sus) {
            yeniden(sus, 'dondu');
            var q = sus.getBoundingClientRect(); patlat(q.left - s.left + q.width / 2, q.top - s.top + q.height / 2, 14, 85);
        } else {
            yeniden(A, 'silkele'); patlat(r.left - s.left + r.width / 2, r.top - s.top + r.height * .42, 46, 220);
        }
    });
    A.addEventListener('animationend', function (o) { if (o.target === A) A.classList.remove('silkele'); });

    var P = S.querySelector('[data-paylas]');
    if (P) P.addEventListener('click', function () {
        var link = P.dataset.paylas, eski = P.textContent;
        if (navigator.share && matchMedia('(pointer: coarse)').matches) return navigator.share({ text: 'Yılbaşı ağacıma bir dilek as 🎄', url: link }).catch(function () {});
        if (!navigator.clipboard) { location.href = link; return; }
        navigator.clipboard.writeText(link).then(function () { P.textContent = 'Link kopyalandı ✓'; setTimeout(function () { P.textContent = eski; }, 2200); }, function () { location.href = link; });
    });

    var sn = S.querySelector('[data-yb=sn]');
    if (sn && window.MutationObserver) new MutationObserver(function () { yeniden(sn, 'tik'); }).observe(sn, { childList: true });
    if (window.IntersectionObserver) new IntersectionObserver(function (g) {
        var v = g[0].isIntersecting; S.classList.toggle('ya-dur', !v); document.documentElement.classList.toggle('ya-ana-gorunur', v);
    }).observe(S);
})();
