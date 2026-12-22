/* Hangi Yer? oyun akışı. Sayfa: templates/modlar/hangi_yer.html · Sunucu: hangi_yer.py */
(function () {
    'use strict';
    const $ = (id) => document.getElementById(id), kok = $('hy');
    if (!kok) return;
    const SURE = ICERIK.sure, [YIL_ILK, YIL_SON] = ICERIK.yil_aralik, TUR_PUANI = ICERIK.tur_puani;
    const sayi = (n) => Number(n).toLocaleString('tr-TR');
    const depo = { al(k, v) { try { const x = localStorage.getItem(k); return x === null ? v : JSON.parse(x); } catch (e) { return v; } }, koy(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
    const mobil = () => matchMedia('(max-width: 760px)').matches && !matchMedia('(max-height: 520px) and (min-width: 561px)').matches;
    let harita = null, ayar = 'ikisi', jeton = null, fotolar = [], tur = 0, skor = 0, tahmin = null, yil = null;
    let basladi = 0, sayac = 0, asama = 'kapali', turlar = [], sonTik = 0, boy = 1, oyunNo = 0;
    const konumlu = () => ayar !== 'yil', yilli = () => ayar !== 'konum';

    /* ---------- Ses ---------- */
    let ses = depo.al('heHySes', true), ac = null;
    function nota(f, bas, sure, guc, tip) {
        if (!ses) return;
        try {
            ac = ac || new (window.AudioContext || window.webkitAudioContext)();
            const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + bas;
            o.type = tip || 'sine'; o.frequency.setValueAtTime(f, t);
            g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(guc, t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + sure);
            o.connect(g).connect(ac.destination); o.start(t); o.stop(t + sure + .02);
        } catch (e) {}
    }
    function sesDugmesi() {
        $('hy-ses').innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 19V5L7.500 9.500z"/>'.replace(/\.500/g, '.5') + (ses ? '<path d="M15.5 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg>'.replace('6.500', '6.5') : '<path d="M16 9.5l5 5M21 9.5l-5 5"/></svg>');
        $('hy-ses').setAttribute('aria-pressed', ses);
    }
    $('hy-ses').onclick = () => { ses = !ses; depo.koy('heHySes', ses); sesDugmesi(); if (ses) nota(660, 0, .15, .1); };
    sesDugmesi();

    /* ---------- Yardımcılar ---------- */
    let bantZ = 0;
    function bant(m, sn) { const b = $('hy-bant'); b.textContent = m; b.hidden = false; clearTimeout(bantZ); bantZ = setTimeout(() => { b.hidden = true; }, (sn || 3) * 1000); }
    async function iste(yol, veri) {
        const k = new AbortController(), z = setTimeout(() => k.abort(), 15000);
        try {
            const r = await fetch(yol, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(veri), signal: k.signal });
            const v = await r.json().catch(() => ({}));
            if (!r.ok) throw Object.assign(new Error(v.hata || (r.status === 429 ? 'Çok hızlı gidiyorsun, bir dakika sonra tekrar dene.' : 'Sunucuya ulaşılamadı, tekrar dene.')), { bizden: true, kod: r.status });
            return v;
        } catch (e) { throw e.bizden ? e : new Error('Bağlantı koptu. İnternetini kontrol edip tekrar dene.'); }
        finally { clearTimeout(z); }
    }
    const mesafeMetni = (km) => km === null || km === undefined ? '—' : km < 1 ? sayi(Math.round(km * 1000)) + ' m' : sayi(km) + ' km';
    /* Alttaki yapışkan reklam oyun düğmelerini örtmesin */
    function reklamPayi() {
        const r = document.querySelector('ins.adsbygoogle[data-anchor-status="displayed"]');
        const k = r && r.getBoundingClientRect(), pay = k && k.height > 20 && k.bottom >= innerHeight - 4 && k.top > innerHeight / 2 ? k.height : Number(kok.dataset.altPay) || 0;   // altPay: gömülü sayfadaki "HangiEasy'de oyna" bağlantısı
        if (kok.dataset.reklam !== String(pay)) { kok.dataset.reklam = pay; kok.style.setProperty('--hy-reklam', pay + 'px'); dolgu(); }
    }

    /* ---------- Yerleşim ---------- */
    function dolgu() {
        if (!harita) return;
        const reklam = +kok.dataset.reklam || 0;
        if (asama === 'sonuc') {
            const s = $('hy-sonuc');
            harita.dolgu(mobil() ? { top: 60, bottom: s.offsetHeight + 12 + reklam } : { left: s.offsetWidth + 20, top: 60, bottom: reklam }); return;
        }
        if (asama === 'ozet') { const o = $('hy-ozet'); harita.dolgu(mobil() ? { bottom: o.offsetHeight + 12 } : { right: o.offsetWidth + 20 }); return; }
        const sol = $('hy-sol').getBoundingClientRect();
        if (mobil()) harita.dolgu({ top: kok.classList.contains('hy-kucuk') ? 60 : Math.min(innerHeight * .5, sol.top + kok.querySelector('.hy-foto').offsetHeight), bottom: (yilli() ? 200 : 76) + reklam });
        else harita.dolgu({ left: sol.right + 6, bottom: 70 + reklam, top: 50 });
    }
    const BOYLAR = ['min(26vw, 400px)', 'min(40vw, 640px)', 'min(56vw, 940px)'];
    $('hy-boy').onclick = () => {
        if (mobil()) kok.classList.toggle('hy-kucuk');
        else { boy = (boy + 1) % 3; kok.style.setProperty('--hy-en', BOYLAR[boy]); }
        setTimeout(dolgu, 270);
    };
    let boyutZ = 0;
    addEventListener('resize', () => { clearTimeout(boyutZ); boyutZ = setTimeout(() => { if (asama !== 'kapali') { if (harita) harita.boyut(); dolgu(); cetvel(); } }, 160); });

    /* ---------- Yıl ---------- */
    const surgu = $('hy-surgu');
    function yilYaz(y) {
        yil = Math.max(YIL_ILK, Math.min(YIL_SON, y)); surgu.value = yil;
        const o = $('hy-yil'); o.textContent = yil; o.classList.remove('bos'); surgu.setAttribute('aria-valuetext', String(yil)); dugme();
    }
    surgu.addEventListener('input', () => yilYaz(+surgu.value));
    surgu.addEventListener('pointerup', () => yilYaz(+surgu.value));
    const orta = Math.round((YIL_ILK + YIL_SON) / 2);
    [['hy-eksi', -1], ['hy-arti', 1]].forEach(([id, n]) => {      // basılı tutunca hızlanır
        let z = 0, basili = false; const b = $(id);
        const dur = () => { clearTimeout(z); basili = false; };
        b.addEventListener('pointerdown', (e) => { if (e.button) return; basili = true; let bek = 380; const git = () => { if (!basili) return; yilYaz((yil || orta) + n); z = setTimeout(git, bek); bek = Math.max(45, bek * .72); }; git(); });
        ['pointerup', 'pointerleave', 'pointercancel'].forEach(t => b.addEventListener(t, dur));
        b.addEventListener('click', (e) => { if (e.detail === 0) yilYaz((yil || orta) + n); });
        b.addEventListener('contextmenu', (e) => e.preventDefault());
    });
    function cetvel() {
        const en = $('hy-cetvel').clientWidth || 300, aralik = YIL_SON - YIL_ILK;
        const adim = [5, 10, 20, 25, 50].find(a => aralik / a * 44 < en) || 50, y = [YIL_ILK];
        for (let i = Math.ceil((YIL_ILK + 1) / adim) * adim; i < YIL_SON; i += adim) if ((i - YIL_ILK) / aralik * en > 40 && (YIL_SON - i) / aralik * en > 40) y.push(i);
        y.push(YIL_SON);
        $('hy-cetvel').innerHTML = y.map(i => `<span style="left:${(i - YIL_ILK) / aralik * 100}%">${i}</span>`).join('');
    }

    /* ---------- Tahmin düğmesi ---------- */
    function dugme() {
        const b = $('hy-tahmin'), k = !konumlu() || tahmin, y = !yilli() || yil !== null;
        b.disabled = !(k && y) || asama !== 'tahmin';
        b.textContent = asama === 'gonder' ? 'Hesaplanıyor…' : !k && !y ? 'İğneyi bırak ve yılı seç' : !k ? 'Haritaya iğne bırak' : !y ? 'Yılı seç' : 'Tahmin et';
    }

    /* ---------- Tur ---------- */
    async function basla() {
        const d = $('hy-basla'), no = ++oyunNo; d.disabled = true; d.textContent = 'Hazırlanıyor…';
        const s = document.querySelector('input[name="hy-ayar"]:checked'); ayar = s ? s.value : ICERIK.ayar;
        const anahtar = 'heHyGorulen' + OYUN_ID;
        try {
            const v = await iste('/api/hangi-yer/basla', { oyun_id: OYUN_ID, ayar, gorulen: depo.al(anahtar, []) });
            jeton = v.jeton; fotolar = v.fotolar; ayar = v.ayar;
        } catch (e) { d.disabled = false; d.textContent = 'Oyuna başla'; let n = d.parentNode.querySelector('.hyb-hata'); if (!n) { n = document.createElement('p'); n.className = 'hyb-alt hyb-hata'; n.setAttribute('role', 'alert'); d.after(n); } n.textContent = e.message; return; }
        depo.koy(anahtar, depo.al(anahtar, []).filter(n => !fotolar.some(f => f.no === n)).concat(fotolar.map(f => f.no)).slice(-200));
        tur = skor = 0; turlar = [];
        kok.hidden = false; document.body.classList.add('hy-acik');
        kok.classList.toggle('hy-yilli', !konumlu()); kok.classList.toggle('hy-konumlu', !yilli());
        $('hy-yil-panel').hidden = !yilli(); $('hy-harita').hidden = !konumlu();
        if (!(history.state || {}).hy) history.pushState({ hy: 1 }, '');
        cetvel(); kok.tabIndex = -1; kok.focus({ preventScroll: true });
        fotolar.slice(1).forEach(f => { new Image().src = f.img; });
        asama = 'yukle';
        if (konumlu() && !harita) {
            harita = await HYHarita.kur($('hy-harita'), { bolge: ICERIK.bolge, stil: depo.al('heHyStil', 'acik'), kure: depo.al('heHyKure', false), tikla: haritaTik });
            if (harita.tur === 'duz') kok.querySelectorAll('.hy-harita-arac').forEach(b => { b.hidden = true; });
        }
        if (no === oyunNo && asama !== 'kapali') turAc();
    }
    function haritaTik(lat, lng) {
        if (asama !== 'tahmin') return;
        tahmin = { lat, lng }; harita.igne(lat, lng); nota(520, 0, .09, .12, 'triangle'); nota(780, .05, .1, .08, 'triangle');
        if (navigator.vibrate) try { navigator.vibrate(12); } catch (e) {}
        dugme();
    }
    function turAc() {
        const f = fotolar[tur], no = oyunNo, t = tur;
        asama = 'yukle'; tahmin = null; yil = null; surgu.value = orta;
        $('hy-yil').textContent = '?'; $('hy-yil').classList.add('bos');
        $('hy-sonuc').hidden = $('hy-ozet').hidden = true; kok.classList.remove('hy-bitis', 'hy-son', 'hy-az');
        $('hy-tur').textContent = (tur + 1) + '/' + fotolar.length; $('hy-skor').textContent = sayi(skor); sureYaz(SURE); dugme();
        if (harita) { dolgu(); harita.sifirla(); }
        const im = $('hy-img'); im.classList.remove('geldi'); $('hy-yukle').hidden = false; $('hy-yukle').textContent = 'Fotoğraf geliyor…';
        let hazirMi = false;
        const hazir = () => { if (hazirMi || no !== oyunNo || t !== tur || asama !== 'yukle') return; hazirMi = true; asama = 'tahmin'; basladi = performance.now(); sonTik = 0; dugme(); clearInterval(sayac); sayac = setInterval(tik, 200); };
        im.onload = () => { im.classList.add('geldi'); $('hy-yukle').hidden = true; $('hy-bulanik').style.backgroundImage = `url("${f.img}")`; hazir(); };
        im.onerror = () => { if (im.dataset.dene === f.img) { $('hy-yukle').textContent = 'Fotoğraf yüklenemedi'; hazir(); } else { im.dataset.dene = f.img; setTimeout(() => { if (t === tur) im.src = f.img + '?d=1'; }, 700); } };
        im.src = f.img;
        setTimeout(hazir, 9000);          // çok yavaş bağlantıda oyun takılıp kalmasın
    }
    function sureYaz(k) { $('hy-saniye').textContent = Math.floor(k / 60) + ':' + String(Math.floor(k % 60)).padStart(2, '0'); $('hy-halka').style.strokeDashoffset = 100 - k / SURE * 100; }
    function tik() {
        if (asama !== 'tahmin') return;
        const k = Math.max(0, SURE - (performance.now() - basladi) / 1000);
        sureYaz(Math.ceil(k)); reklamPayi(); kok.classList.toggle('hy-az', k <= 10);
        if (k <= 5 && k > 0 && Math.ceil(k) !== sonTik) { sonTik = Math.ceil(k); nota(880, 0, .07, .09, 'square'); }
        if (k <= 0) gonder(true);
    }
    async function gonder(sureDoldu) {
        if (asama !== 'tahmin') return;
        const gecen = Math.min(SURE, (performance.now() - basladi) / 1000), no = oyunNo;
        asama = 'gonder'; clearInterval(sayac); dugme(); $('hy-buyuk').hidden = true;
        let v;
        try { v = await iste('/api/hangi-yer/tahmin', { jeton, lat: tahmin ? tahmin.lat : null, lng: tahmin ? tahmin.lng : null, yil: yilli() ? yil : null, sure: gecen }); }
        catch (e) {
            if (no !== oyunNo) return;
            bant(e.message, 5);
            asama = 'tahmin'; dugme();
            if (e.kod === 400) { $('hy-tahmin').disabled = true; return; }
            // Süre bağlantı koptuğu anda durur; düğme her durumda yeniden denemeye izin verir
            $('hy-tahmin').disabled = false; $('hy-tahmin').textContent = 'Tekrar gönder';
            basladi = performance.now() - gecen * 1000; return;
        }
        if (no !== oyunNo) return;
        jeton = v.jeton; skor = v.toplam; turlar.push({ foto: fotolar[tur], tahmin, yil, sonuc: v });
        asama = 'sonuc'; kok.classList.remove('hy-az'); kok.classList.add('hy-bitis');
        sonucCiz(v, sureDoldu);
    }

    /* ---------- Tur sonucu ---------- */
    function say(el, hedef, sure) {
        if (matchMedia('(prefers-reduced-motion: reduce)').matches) { el.textContent = sayi(hedef); return; }
        const b = performance.now(); (function a(t) { const o = Math.min(1, Math.max(0, (t - b) / sure)); el.textContent = sayi(Math.round(hedef * (1 - (1 - o) ** 3))); if (o < 1) requestAnimationFrame(a); })(b);
        setTimeout(() => { el.textContent = sayi(hedef); }, sure + 150);
    }
    function krediYaz(d) {
        if (!d.kredi && !d.lisans) return '';
        const kim = heKacis(d.kredi || 'Bilinmiyor'), l = d.lisans ? ' · ' + heKacis(d.lisans) : '';
        return `<p class="hy-s-kredi">Fotoğraf: ${d.kaynak && /^https:\/\//.test(d.kaynak) ? `<a href="${heKacis(d.kaynak)}" target="_blank" rel="noopener">${kim}${l}</a>` : kim + l}</p>`;
    }
    function sonucCiz(v, sureDoldu) {
        const d = v.dogru, s = $('hy-sonuc'), ana = TUR_PUANI * .9, son = v.bitti, k = konumlu(), y = yilli();
        const tavan = (k && y) ? ana / 2 : ana;
        const cubuk = (ad, p, t, r) => `<div class="hy-s-satir"><span>${ad}</span><i style="--p:${Math.max(p ? 3 : 0, p / t * 100)}%;--r:${r}"></i><em>${sayi(p)}</em></div>`;
        s.innerHTML = `<div class="hy-s-ust"><img src="${heKacis(fotolar[tur].img)}" alt="" id="hy-s-img"><div><h2>${heKacis(d.ad)}</h2><p>${[d.yer, y ? d.yil : ''].filter(Boolean).map(heKacis).join(' · ')}</p></div></div>
            <div class="hy-s-puan"><b id="hy-s-toplam">0</b><span>/ ${sayi(TUR_PUANI)} puan${sureDoldu ? ' · süre doldu' : ''}</span></div>
            ${k ? cubuk('Konum', v.konum, tavan, '#3de0ff') : ''}${y ? cubuk('Yıl', v.yil, tavan, '#ff9f1c') : ''}${cubuk('Hız', v.hiz, TUR_PUANI * .1, '#ff4d9d')}
            <div class="hy-s-fark">${k ? `<div><b>${v.mesafe === null ? 'İğne yok' : mesafeMetni(v.mesafe)}</b>${v.mesafe === null ? 'tahmin gelmedi' : 'uzağa düştü'}</div>` : ''}${y ? `<div><b>${v.yil_fark === null ? 'Yıl yok' : v.yil_fark === 0 ? 'Tam isabet!' : v.yil_fark + ' yıl'}</b>${v.yil_fark === null ? 'tahmin gelmedi' : v.yil_fark === 0 ? 'yılı bildin' : `fark · sen ${turlar[tur].yil} dedin`}</div>` : ''}</div>
            ${d.bilgi ? `<p class="hy-s-bilgi">${heKacis(d.bilgi)}</p>` : ''}${krediYaz(d)}
            <button type="button" class="hy-btn" id="hy-ileri">${son ? 'Sonuçları gör' : 'Sonraki tur'}</button>`;
        s.hidden = false; s.scrollTop = 0;
        say($('hy-s-toplam'), v.puan, 900); $('hy-skor').textContent = sayi(skor);
        $('hy-ileri').onclick = ileri; $('hy-ileri').focus({ preventScroll: true });
        $('hy-s-img').onclick = () => buyut(fotolar[tur].img);
        const iyi = v.puan >= TUR_PUANI * .7;
        (iyi ? [523, 659, 784, 1047] : v.puan >= TUR_PUANI * .35 ? [440, 554] : [294, 247]).forEach((f, i) => nota(f, .1 * i, .25, .1, 'triangle'));
        if (harita) { dolgu(); harita.sonuc(tahmin, { lat: d.lat, lng: d.lng }, { ad: d.ad }); }
        if (!son) return;
        if (HE_GIRISLI) heOdulAl(10 + Math.round(40 * skor / (TUR_PUANI * fotolar.length)));
        if (typeof heSonuc === 'function') heSonuc({ skor, acma: true, izgara: turlar.map(t => t.sonuc.puan >= TUR_PUANI * .8 ? '🟩' : t.sonuc.puan >= TUR_PUANI * .4 ? '🟨' : '🟥').join('') });
    }
    function ileri() { if (asama !== 'sonuc') return; if (tur + 1 < fotolar.length) { tur++; turAc(); } else ozetCiz(); }

    /* ---------- Oyun sonu ---------- */
    function unvan(o) {
        return o >= .9 ? ['Dünya avucunda', 'Bu kadar isabetli tahmin yapana az rastlanır.'] : o >= .75 ? ['Usta gezgin', 'Haritayı da tarihi de iyi okuyorsun.']
            : o >= .55 ? ['İyi iz sürücü', 'Doğru bölgeleri buluyorsun, biraz daha ayrıntıya bak.'] : o >= .3 ? ['Yola çıktın', 'Tabelalar, bitki örtüsü ve mimari en iyi ipuçların.'] : ['Pusula biraz şaştı', 'Bir tur daha oyna, kareler tekrar etmeden yenileri gelir.'];
    }
    function ozetCiz() {
        asama = 'ozet'; const ust = TUR_PUANI * fotolar.length, u = unvan(skor / ust), o = $('hy-ozet');
        const rekorK = 'heHyRekor' + OYUN_ID + ayar, eski = depo.al(rekorK, 0), rekor = skor > eski; if (rekor) depo.koy(rekorK, skor);
        $('hy-sonuc').hidden = true; kok.classList.add('hy-son');
        o.innerHTML = `<h2>${u[0]}</h2><div class="hy-o-puan"><span id="hy-o-skor">0</span> <small>/ ${sayi(ust)}</small></div>
            <p class="hy-o-alt">${rekor && eski ? `Yeni rekorun! Önceki en iyin ${sayi(eski)} puandı.` : u[1] + (eski > skor ? ` Rekorun ${sayi(eski)}.` : '')}</p>
            <ol class="hy-o-liste">${turlar.map((t, i) => `<li><img src="${heKacis(t.foto.img)}" alt="" data-i="${i}"><div><strong>${i + 1}. ${heKacis(t.sonuc.dogru.ad)}</strong><small>${[konumlu() ? (t.sonuc.mesafe === null ? 'iğne yok' : mesafeMetni(t.sonuc.mesafe)) : '', yilli() ? (t.sonuc.yil_fark === null ? 'yıl yok' : t.sonuc.yil_fark === 0 ? 'yıl tam isabet' : t.sonuc.yil_fark + ' yıl fark') : ''].filter(Boolean).join(' · ')}</small></div><em>${sayi(t.sonuc.puan)}</em></li>`).join('')}</ol>
            <div class="hy-o-dugme"><button type="button" class="hy-btn" id="hy-tekrar">Yeni fotoğraflarla oyna</button><button type="button" class="hy-btn iki" id="hy-paylas">Sonucunu paylaş, meydan oku</button><a class="hy-btn iki" href="/hangi-yer">Başka paket seç</a></div>`;
        o.hidden = false; o.scrollTop = 0; say($('hy-o-skor'), skor, 1200);
        o.querySelectorAll('img').forEach(im => { im.onclick = () => buyut(im.src); });
        $('hy-tekrar').onclick = () => { asama = 'kapali'; location.replace('/oyun/' + OYUN_ID + '?oyna=' + ayar); };
        $('hy-paylas').onclick = () => { if (typeof heSonucAc === 'function') heSonucAc(); };
        $('hy-tekrar').focus({ preventScroll: true });
        if (harita) { dolgu(); harita.ozet(turlar.map(t => ({ tahmin: t.tahmin, dogru: { lat: t.sonuc.dogru.lat, lng: t.sonuc.dogru.lng } }))); }
    }

    /* ---------- Fotoğraf inceleme: tekerlek, sürükleme, iki parmak, çift dokunma ---------- */
    const B = $('hy-buyuk'), bi = $('hy-buyuk-img'); let g = { o: 1, x: 0, y: 0 }, parmak = new Map(), ilk = null, sonDok = 0;
    const uygula = () => { const mx = innerWidth * (g.o - 1) / 2, my = innerHeight * (g.o - 1) / 2; g.x = Math.max(-mx, Math.min(mx, g.x)); g.y = Math.max(-my, Math.min(my, g.y)); bi.style.transform = `translate(${g.x}px,${g.y}px) scale(${g.o})`; };
    function olcekle(yeni, cx, cy) { yeni = Math.max(1, Math.min(6, yeni)); const r = yeni / g.o, ox = cx - innerWidth / 2, oy = cy - innerHeight / 2; g.x = ox - (ox - g.x) * r; g.y = oy - (oy - g.y) * r; g.o = yeni; uygula(); }
    function buyut(src) { bi.src = src; g = { o: 1, x: 0, y: 0 }; parmak.clear(); uygula(); B.hidden = false; $('hy-buyuk-kapat').focus({ preventScroll: true }); }
    $('hy-bak').onclick = $('hy-img').onclick = () => { if (asama === 'tahmin') buyut($('hy-img').src); };
    $('hy-buyuk-kapat').onclick = () => { B.hidden = true; };
    B.addEventListener('wheel', (e) => { e.preventDefault(); olcekle(g.o * (e.deltaY < 0 ? 1.18 : 1 / 1.18), e.clientX, e.clientY); }, { passive: false });
    B.addEventListener('pointerdown', (e) => {
        if (e.target.closest('button')) return;
        B.setPointerCapture(e.pointerId); parmak.set(e.pointerId, { x: e.clientX, y: e.clientY });
        const p = [...parmak.values()]; ilk = p.length === 2 ? { d: Math.hypot(p[0].x - p[1].x, p[0].y - p[1].y), o: g.o } : { oynadi: false };
    });
    B.addEventListener('pointermove', (e) => {
        const p0 = parmak.get(e.pointerId); if (!p0) return;
        const dx = e.clientX - p0.x, dy = e.clientY - p0.y; parmak.set(e.pointerId, { x: e.clientX, y: e.clientY });
        const p = [...parmak.values()];
        if (p.length === 2 && ilk && ilk.d) olcekle(ilk.o * Math.hypot(p[0].x - p[1].x, p[0].y - p[1].y) / ilk.d, (p[0].x + p[1].x) / 2, (p[0].y + p[1].y) / 2);
        else if (p.length === 1) { if (ilk && Math.hypot(dx, dy) > 3) ilk.oynadi = true; g.x += dx; g.y += dy; uygula(); }
    });
    const birak = (e) => {
        if (!parmak.delete(e.pointerId) || e.type !== 'pointerup' || parmak.size || !ilk || ilk.oynadi || ilk.d) return;
        const t = performance.now(); if (t - sonDok < 320) { olcekle(g.o > 1.2 ? 1 : 2.6, e.clientX, e.clientY); sonDok = 0; } else sonDok = t;
    };
    B.addEventListener('pointerup', birak); B.addEventListener('pointercancel', birak);

    /* ---------- Araçlar ---------- */
    const STILLER = [['acik', 'Renkli harita'], ['uydu', 'Uydu görünümü'], ['koyu', 'Gece haritası']];
    $('hy-stil').onclick = () => { if (!harita) return; const i = (STILLER.findIndex(s => s[0] === depo.al('heHyStil', 'acik')) + 1) % 3; depo.koy('heHyStil', STILLER[i][0]); harita.stil(STILLER[i][0]); bant(STILLER[i][1], 1.6); };
    $('hy-kure').onclick = () => { if (!harita) return; const k = !depo.al('heHyKure', false); depo.koy('heHyKure', k); harita.kure(k); bant(k ? 'Küre görünümü' : 'Düz harita', 1.6); };
    $('hy-yakin').onclick = () => harita && harita.yakinlas(1); $('hy-uzak').onclick = () => harita && harita.yakinlas(-1);
    const tamAc = kok.requestFullscreen || kok.webkitRequestFullscreen;
    if (!tamAc) $('hy-tam').hidden = true;
    $('hy-tam').onclick = () => { if (document.fullscreenElement || document.webkitFullscreenElement) (document.exitFullscreen || document.webkitExitFullscreen).call(document); else { const p = tamAc.call(document.documentElement); if (p && p.catch) p.catch(() => {}); } };
    $('hy-tahmin').onclick = () => gonder(false);
    $('hy-basla').onclick = basla;

    /* ---------- Çıkış ve klavye ---------- */
    function kapat() {
        oyunNo++; asama = 'kapali'; clearInterval(sayac); kok.hidden = true; $('hy-soru').hidden = $('hy-buyuk').hidden = true;
        document.body.classList.remove('hy-acik'); $('hy-basla').disabled = false; $('hy-basla').textContent = 'Oyuna başla'; $('hy-basla').focus({ preventScroll: true });
        if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {});
    }
    const cikIste = () => { if (asama === 'ozet') history.back(); else { $('hy-soru').hidden = false; $('hy-cik-hayir').focus(); } };
    $('hy-cik').onclick = cikIste;
    $('hy-cik-hayir').onclick = () => { $('hy-soru').hidden = true; };
    $('hy-cik-evet').onclick = () => { if ((history.state || {}).hy) history.back(); else kapat(); };
    addEventListener('popstate', () => { if (asama !== 'kapali') kapat(); });
    addEventListener('keydown', (e) => {
        if (asama === 'kapali' || e.defaultPrevented) return;
        if (document.getElementById('mo-perde') && document.getElementById('mo-perde').classList.contains('acik')) return;
        if (e.key === 'Escape') { if (!B.hidden) B.hidden = true; else if (!$('hy-soru').hidden) $('hy-soru').hidden = true; else if (!document.fullscreenElement) cikIste(); return; }
        if (!$('hy-soru').hidden || !B.hidden) return;
        if (e.key === 'Enter' && !/^(BUTTON|A)$/.test(document.activeElement.tagName) && asama === 'tahmin' && !$('hy-tahmin').disabled) gonder(false);
        if (e.key === 'Tab') {                    // odak oyun penceresinden çıkmasın
            const h = [...kok.querySelectorAll('button, a[href], input, canvas[tabindex]')].filter(x => !x.disabled && x.offsetParent !== null);
            if (!h.length) return;
            if (e.shiftKey && document.activeElement === h[0]) { e.preventDefault(); h[h.length - 1].focus(); } else if (!e.shiftKey && document.activeElement === h[h.length - 1]) { e.preventDefault(); h[0].focus(); }
        }
    });

    // Tekrar oyna: sayfa yenilenir (sonuç kartı sıfırlanır) ve oyun kendiliğinden başlar
    const oto = new URLSearchParams(location.search).get('oyna');
    if (oto) {
        const r = document.querySelector(`input[name="hy-ayar"][value="${CSS.escape(oto)}"]`); if (r) r.checked = true;
        const u = new URL(location.href); u.searchParams.delete('oyna'); history.replaceState(null, '', u);
        basla();
    }
})();
