// Ağacın 2D / 3D düğmesi. 3D motoru (yilbasi_3b.js) yalnızca 3D seçiliyken indirilir; seçim bu cihazda hatırlanır.
//   ybGorunum(sahne, { motor, tema, tepe, giris, susler(), sayi(), tikla(i), degisti(uc) })
window.ybGorunum = function (sahne, A) {
    var ANAHTAR = 'ybGorunum', kap = null, S = null, uc = false, yukleniyor = false;
    var sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var ag = navigator.connection || {}, bar = document.createElement('div');
    if (!window.WebGL2RenderingContext) return { uc: function () { return false; }, yenile: function () {}, ayarla: function () {} };
    var secim; try { secim = localStorage.getItem(ANAHTAR); } catch (e) {}

    bar.className = 'ya-3bar'; bar.dataset.duz = ''; bar.setAttribute('data-3b-dugme', '');
    bar.innerHTML = '<div class="ya-3sec" role="group" aria-label="Ağacın görünümü"><button type="button">2D</button><button type="button">3D</button></div>';
    sahne.insertBefore(bar, sahne.firstChild);
    var tus = bar.querySelectorAll('button');
    tus[0].onclick = function () { sec(false); }; tus[1].onclick = function () { sec(true); };
    function sec(x) { if (x === uc || yukleniyor) return; try { localStorage.setItem(ANAHTAR, x ? '3' : '2'); } catch (e) {} x ? ac() : kapa(); }
    function isaretle() { tus[0].setAttribute('aria-pressed', !uc); tus[1].setAttribute('aria-pressed', uc); }

    function simge(ad, sinif, yol, is) { var b = document.createElement('button'); b.type = 'button'; b.className = 'ya-3tus ' + sinif; b.title = ad; b.setAttribute('aria-label', ad); b.setAttribute('data-3b-dugme', ''); b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + yol + '"/></svg>'; b.onclick = is; kap.appendChild(b); return b; }
    function ac() {
        if (!window.Yilbasi3B) {
            yukleniyor = true; var s = document.createElement('script'); s.src = A.motor;
            s.onload = function () { yukleniyor = false; ac(); }; s.onerror = function () { yukleniyor = false; s.remove(); };
            document.head.appendChild(s); return;
        }
        kap = document.createElement('div'); kap.className = 'ya-3kap'; sahne.insertBefore(kap, bar.nextSibling); sahne.classList.add('uc');
        S = Yilbasi3B(kap, { tema: A.tema, tepe: A.tepe, giris: A.giris, sakin: sakin, asama: A.sayi(), susler: A.susler(), tikla: A.tikla, bozuldu: function () { S = null; kapa(); } });
        if (!S) { kap.remove(); kap = null; sahne.classList.remove('uc'); bar.remove(); return; }   // cihaz 3D çizemiyor
        uc = true; kap.appendChild(bar); delete bar.dataset.duz; isaretle();
        if (!sakin) simge('Baştan izle', 'bastan', 'M4 12a8 8 0 1 0 2.6-5.9M4 4v4.500h4.500', function () { S.bastan(); });
        var b = simge('Tam ekran', 'buyut', 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5', function () { tamEkran(!kap.classList.contains('tam')); }); if (sakin) b.style.left = '12px';
        var ip = document.createElement('div'); ip.className = 'ya-3ipucu'; ip.textContent = '↔ Sürükle, ağacın etrafında dön'; kap.appendChild(ip);
        var gizle = function () { ip.classList.add('gitti'); }; setTimeout(gizle, 9000); kap.addEventListener('pointerdown', gizle, { once: true });
        if (A.degisti) A.degisti(true);
    }
    function tamEkran(x) {
        if (!kap) return; kap.classList.toggle('tam', x); document.documentElement.classList.toggle('ya-3tamda', x);
        var b = kap.querySelector('.buyut'), ad = x ? 'Tam ekrandan çık' : 'Tam ekran'; if (b) { b.title = ad; b.setAttribute('aria-label', ad); b.querySelector('path').setAttribute('d', x ? 'M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5' : 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5'); }
    }
    function kapa() {
        tamEkran(false); uc = false; bar.dataset.duz = ''; sahne.insertBefore(bar, sahne.firstChild); if (S) S.kapat(); S = null; if (kap) kap.remove(); kap = null;
        sahne.classList.remove('uc'); isaretle(); if (A.degisti) A.degisti(false);
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && kap && kap.classList.contains('tam') && !document.querySelector('dialog[open]')) tamEkran(false); });
    // Pencere açıkken sahne durur: telefon ısınmasın
    document.querySelectorAll('dialog').forEach(function (d) { new MutationObserver(function () { if (S) S.dur(!!document.querySelector('dialog[open]')); }).observe(d, { attributes: true, attributeFilter: ['open'] }); });
    isaretle();
    if (secim === '3' || (secim !== '2' && !sakin && !ag.saveData)) ac();
    return {
        uc: function () { return uc; },
        yenile: function (yeni) { if (S) { S.asama(A.sayi()); S.susler(A.susler(), yeni); } },
        ayarla: function (o) { if (o.tema) { A.tema = o.tema; if (S) S.tema(o.tema); } if (o.tepe) { A.tepe = o.tepe; if (S) S.tepe(o.tepe); } },
        kucult: function () { tamEkran(false); }
    };
};
