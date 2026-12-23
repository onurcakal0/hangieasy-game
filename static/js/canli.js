/* Canlı oda ve Hype Saati istemcisi (canli.py). CanliOda({kod, alan, sahip, sahipJeton, uye}) */
function CanliOda(a) {
    const alan = a.alan, hype = a.kod === 'hype', ANAHTAR = 'canli:' + (hype ? 'hype-' + new Date().toISOString().slice(0, 10) : a.kod);
    let D = null, B = null, bitis = 0, toplam = 1, sahne = '', secim = null, kapali = false, soket = null;
    const sn = () => Math.max(0, Math.ceil((bitis - performance.now()) / 1000));
    const yonet = (t, v) => soket.emit('yonet', Object.assign({ t }, v || {}));
    const bitti = (yazi) => { kapali = true; if (soket) soket.close(); alan.innerHTML = `<div class="oz-kart oz-orta"><h2>${kacis(yazi)}</h2><br><a class="oz-btn" href="${L('/', '/en')}">${L('Ana sayfa', 'Home')}</a></div>`; };

    function adSor(hata) {
        sahne = 'ad';
        alan.innerHTML = `<form class="oz-kart"><h2>${hype ? L('Yarışa gir', 'Join the race') : L('Odaya katıl', 'Join the room')}</h2><label class="oz-alan"><span>${L('Adın', 'Your name')}</span><input class="oz-girdi" maxlength="16" required autocomplete="nickname" value="${kacis(depo.al('he_isim') || '')}"></label>${hata ? `<p class="oz-uyari" role="alert">${kacis(hata)}</p>` : ''}<button class="oz-btn tam">${L('Katıl', 'Join')}</button><p class="oz-orta oz-kucuk" style="margin-top:10px">${L('Üye olman gerekmez.', 'No account needed.')}</p></form>`;
        $('form', alan).onsubmit = e => { e.preventDefault(); const ad = $('input', alan).value.trim(); depo.yaz('he_isim', ad); katil(ad); };
    }
    function katil(ad) {
        soket.emit('katil', { kod: a.kod, dil: HE_EN ? 'en' : 'tr', jeton: depo.al(ANAHTAR), sahip: a.sahipJeton, ad: ad || (depo.al(ANAHTAR) ? depo.al('he_isim') : '') }, c => {
            if (c.jeton) return depo.yaz(ANAHTAR, c.jeton);
            if (c.bitti) return bitti(c.hata);
            adSor(ad ? c.hata : '');
        });
    }
    /* ------------------------------------------------------------ çizim */
    const sira = () => (D.ilk || []).map(([id, ad, puan, ulke], i) => `<li class="${B && id === B.id ? 'ben' : ''}"><span class="s">${i + 1}</span><span class="i">${ulke ? bayrak(ulke) + ' ' : ''}${kacis(ad)}</span><span class="p">${sayiYaz(puan)}</span></li>`).join('');
    const ust = () => `<div class="oz-ustbilgi"><span>${L('Soru', 'Question')} ${D.i + 1} / ${D.n}</span><span id="cn-say"></span><span id="cn-sn"></span></div><div class="oz-cubuk"><i id="cn-cubuk"></i></div>`;
    const yonetim = () => !a.sahip ? '' : `<div class="oz-kart cn-yonet"><div class="oz-sira">${D.evre === 'soru' ? `<button class="oz-btn" data-y="ilerle">${L('Cevabı göster', 'Show answer')}</button>` : D.evre === 'cevap' ? `<button class="oz-btn" data-y="ilerle">${L('Sıradaki soru', 'Next question')}</button>` : ''}
        ${/soru|cevap|hazir/.test(D.evre) ? `<button class="oz-btn tehlike" data-y="bitir">${L('Oyunu bitir', 'End game')}</button>` : ''}</div>
        <label class="oz-onay"><input type="checkbox" data-a="oto" ${D.oto ? 'checked' : ''}> ${L('Sorular kendiliğinden ilerlesin', 'Move on automatically')}</label><label class="oz-onay" style="margin:0"><input type="checkbox" data-a="gizle" ${D.gizle ? 'checked' : ''}> ${L('Yayında izleyici adlarını gizle', 'Hide viewer names on stream')}</label></div>`;
    function benSerit() {
        if (!B) return '';
        if (hype) return `<p class="oz-orta cn-ben">${B.canli ? L('Hâlâ yarıştasın', 'You are still in') : D.evre === 'lobi' ? '' : L('Elendin, izliyorsun', 'You are out, watching')}</p>`;
        return `<p class="oz-orta cn-ben">${kacis(B.ad)} · <b>${sayiYaz(B.puan)}</b> ${L('puan', 'points')}${B.sira ? ` · #${B.sira}` : ''}</p>`;
    }
    const CIZ = {
        lobi() {
            if (hype) return `<div class="oz-kart oz-orta"><p>${L('Başlamasına', 'Starts in')}</p><div class="oz-buyuk" id="cn-geri">–</div><p><b id="cn-say"></b></p><br><p>${L('Bu sayfayı açık tut. Yarış başlayınca soru burada görünür.', 'Keep this page open. The first question will appear here.')}</p></div>`;
            return `<div class="oz-kart oz-orta">${a.sahip ? `<p>${L('İzleyiciler <b>hangieasy.com/canli</b> adresine girip bu kodu yazsın', 'Viewers go to <b>hangieasy.com/canli</b> and type this code')}</p><div class="oz-kod">${D.kod}</div><br><div class="oz-sira"><button class="oz-btn" data-y="basla">${L('Başlat', 'Start')}</button><button class="oz-btn ikincil" id="cn-link">${L('Linki kopyala', 'Copy link')}</button></div>` : `<h2>${L('Odadasın', 'You are in')}</h2><p>${L('Yayıncı başlatınca sorular burada görünecek.', 'Questions will appear here when the host starts.')}</p>`}
                <p style="margin-top:14px"><b id="cn-say"></b></p></div><div class="oz-kart"><h2>${kacis(D.baslik)}</h2><p>${D.n} ${L('soru', 'questions')} · ${D.sure} ${L('saniye', 'seconds')}</p><div class="cn-adlar" id="cn-adlar"></div></div>${yonetim()}`;
        },
        hazir: () => `<div class="oz-kart oz-orta"><p>${L('Hazır ol', 'Get ready')}</p><div class="oz-buyuk" id="cn-geri">3</div></div>${yonetim()}`,
        soru: () => `<div class="oz-kart">${ust()}${soruHtml(D.soru)}<p class="oz-not" id="cn-not"></p></div>${benSerit()}${yonetim()}`,
        cevap() {
            const t = Math.max(1, D.dagilim.reduce((x, y) => x + y, 0)), s = B && B.son, k = D.kunye;
            let ozet = '';
            if (s) ozet = hype && s.neden ? { yavas: L('Doğru bildin ama en yavaşlar arasındaydın. Elendin.', 'Correct, but you were among the slowest. You are out.'), yanlis: L('Yanlış cevap. Elendin.', 'Wrong answer. You are out.'), sure: L('Cevap yok. Elendin.', 'No answer. You are out.') }[s.neden] : s.bildi ? `${L('Doğru', 'Correct')} +${s.kazanc}` : s.cevap ? L('Yanlış', 'Wrong') : hype && !B.canli ? '' : L('Cevap vermedin', 'No answer');
            return `<div class="oz-kart">${ust()}${soruHtml(D.soru)}<div class="cn-dag">${D.dagilim.map((n, i) => `<div class="${i === D.dogru ? 'd' : ''}"><i style="width:${100 * n / t}%"></i><span>${'ABCDEF'[i]}</span><b>${n}</b></div>`).join('')}</div>
                <p class="oz-not"><b>${ozet}</b></p><p class="oz-orta">${kacis(D.aciklama || '')}</p>${k && k[2] ? `<p class="oz-orta oz-kucuk">${L('Fotoğraf', 'Photo')}: <a href="${kacis(k[2])}" target="_blank" rel="noopener nofollow">${kacis(k[0] || 'Wikimedia Commons')}</a>${k[1] ? ', ' + kacis(k[1]) : ''}</p>` : ''}
                ${hype ? `<p class="oz-orta" style="margin-top:10px"><b>${sayiYaz(D.elenen)}</b> ${L('kişi elendi', 'eliminated')}, <b>${sayiYaz(D.ayakta)}</b> ${L('kişi kaldı', 'left')}</p>` : ''}</div>${benSerit()}${yonetim()}${hype ? '' : `<div class="oz-kart"><h2>${L('İlk 10', 'Top 10')}</h2><ol class="oz-liste">${sira()}</ol></div>`}`;
        },
        son() {
            const k = D.kazanan, ben = k && B && k.id === B.id;
            if (hype) return `<div class="oz-kart oz-orta"><div class="oz-buyuk">👑</div><h2 style="font-size:28px">${k ? kacis(k.isim) + (k.ulke ? ' ' + bayrak(k.ulke) : '') : L('Bugün kazanan çıkmadı', 'No winner today')}</h2><p>${k ? ben ? L('Günün Şampiyonu sensin! Adın 24 saat ana sayfada.', 'You are the Champion of the Day! Your name stays on the home page for 24 hours.') : L(`${sayiYaz(D.basladi)} kişi arasından son kalan oldu.`, `Last one standing out of ${sayiYaz(D.basladi)} players.`) : ''}</p>${ben ? paylasDugmeleri() : ''}<br><a class="oz-btn ikincil" href="${location.pathname}">${L('Yarınki yarış', 'Next race')}</a></div>`;
            return `<div class="oz-kart"><h2 class="oz-orta">${L('Sonuçlar', 'Results')}</h2><ol class="oz-liste">${sira() || `<p class="oz-bos">${L('Kimse puan alamadı.', 'Nobody scored.')}</p>`}</ol></div>${benSerit()}${a.sahip ? `<div class="oz-sira"><button class="oz-btn" data-y="basla">${L('Aynı sorularla tekrar', 'Play again')}</button><a class="oz-btn ikincil" href="${L('/canli-oda', '/en/live-room')}">${L('Yeni oda', 'New room')}</a></div>` : `<p class="oz-orta"><a class="oz-btn" href="${L('/canli-oda', '/en/live-room')}">${L('Kendi odanı kur', 'Host your own room')}</a></p>`}`;
        },
        iptal: () => `<div class="oz-kart oz-orta"><h2>${L('Bugün yeterli oyuncu gelmedi', 'Not enough players today')}</h2><p>${L('Yarış en az 2 kişiyle başlar. Yarın 21.00’de tekrar buradayız.', 'The race needs at least 2 players. We are back tomorrow at 21:00 Türkiye time.')}</p></div>`
    };
    function ciz() {
        if (!D || kapali) return;
        const yeni = `${D.evre}-${D.i}-${D.evre === 'soru' ? '' : JSON.stringify(D.ilk || '')}-${D.evre === 'soru' ? '' : B && JSON.stringify([B.puan, B.son, B.canli, B.sira])}`;
        if (yeni !== sahne) {
            const onceki = sahne.split('-').slice(0, 2).join(); sahne = yeni;
            alan.innerHTML = CIZ[D.evre]();
            if (onceki !== yeni.split('-').slice(0, 2).join()) scrollTo({ top: 0, behavior: 'smooth' });
            if (D.evre === 'soru' || D.evre === 'cevap') {
                $$('.oz-sik', alan).forEach(b => { b.disabled = D.evre !== 'soru' || !B || !B.canli || secim !== null; b.classList.toggle('secili', secim === +b.dataset.i); b.onclick = () => cevapla(+b.dataset.i); });
                if (D.evre === 'cevap') sikBoya(alan, secim, D.dogru);
            }
            $$('[data-y]', alan).forEach(b => b.onclick = () => { if (b.dataset.y !== 'bitir' || confirm(L('Oyun herkes için bitsin mi?', 'End the game for everyone?'))) yonet(b.dataset.y); });
            $$('[data-a]', alan).forEach(b => b.onchange = () => yonet(b.dataset.a, { deger: b.checked }));
            if ($('#cn-link', alan)) $('#cn-link').onclick = () => kopyala(a.link);
            if (D.evre === 'son' && hype && $('[data-paylas]', alan)) paylasBagla(alan, () => ({ metin: L(`HangiEasy Hype Saati’nde ${D.basladi} kişi arasından Günün Şampiyonu oldum! 👑`, `I won Hype Hour on HangiEasy against ${D.basladi} players! 👑`), url: a.link }));
        }
        const say = $('#cn-say', alan);
        if (say) say.textContent = D.evre === 'soru' ? L(`${sayiYaz(D.cevap)} cevap`, `${sayiYaz(D.cevap)} answers`) : hype && D.evre === 'cevap' ? L(`${sayiYaz(D.ayakta)} kişi kaldı`, `${sayiYaz(D.ayakta)} left`) : L(`${sayiYaz(D.sayi)} kişi`, `${sayiYaz(D.sayi)} players`);
        const l = $('#cn-adlar', alan);
        if (l && D.adlar) { l.innerHTML = D.adlar.map(([id, ad]) => a.sahip && B && id !== B.id ? `<button type="button" data-kim="${id}" title="${L('Odadan çıkar', 'Remove')}">${kacis(ad)} ×</button>` : `<span>${kacis(ad)}</span>`).join(''); $$('[data-kim]', l).forEach(b => b.onclick = () => { if (confirm(L('Bu kişi odadan çıkarılsın mı?', 'Remove this player?'))) yonet('cikar', { kim: b.dataset.kim }); }); }
        const n = $('#cn-not', alan);
        if (n) n.textContent = hype && B && !B.canli ? L('İzliyorsun', 'Watching') : secim !== null ? L('Cevabın gitti', 'Answer locked in') : '';
    }
    function cevapla(i) {
        if (secim !== null || D.evre !== 'soru') return;
        secim = i; $$('.oz-sik', alan).forEach(b => { b.disabled = true; b.classList.toggle('secili', +b.dataset.i === i); }); ciz();
        soket.emit('cevap', { i: D.i, secim: i }, c => { if (!c || !c.tamam) { secim = null; $('#cn-not', alan) && ($('#cn-not', alan).textContent = L('Cevap yetişmedi', 'Too late')); } });
    }
    setInterval(() => {
        if (!D || !D.kalan_var) return;
        const kalan = Math.max(0, bitis - performance.now());
        if ($('#cn-sn', alan)) $('#cn-sn').textContent = D.evre === 'soru' ? Math.min(D.sure, sn()) + L(' sn', ' s') : '';
        if ($('#cn-cubuk', alan)) $('#cn-cubuk').style.transform = `scaleX(${Math.min(1, kalan / toplam)})`;
        if ($('#cn-geri', alan)) $('#cn-geri').textContent = D.evre === 'lobi' ? sureYaz(sn()) : Math.max(1, sn() - 1);
    }, 100);

    return {
        baslat() {
            soket = io('/canli', { reconnectionDelayMax: 5000 });
            soket.on('connect', () => { if (!kapali) katil(''); });
            soket.on('disconnect', () => { if (!kapali) bilgi(L('Bağlantı koptu, yeniden bağlanıyor…', 'Connection lost, reconnecting…')); });
            soket.on('durum', d => {
                if (kapali) return; const yeniSoru = !D || D.i !== d.i || D.evre !== d.evre && d.evre !== 'cevap';
                if (yeniSoru && d.evre === 'soru' || d.evre === 'hazir') secim = B && B.evre === 'soru' && B.i === d.i ? B.secim : null;
                if (!D || D.evre !== d.evre || D.i !== d.i) toplam = d.evre === 'soru' ? d.sure * 1000 : Math.max(1, d.kalan || 1);
                D = d; D.kalan_var = d.kalan !== null; bitis = performance.now() + (d.kalan || 0); if (B || d.evre !== 'soru') ciz();
            });
            soket.on('ben', b => { B = b; if (b.evre === 'soru' && D && D.i === b.i && b.secim !== null) secim = b.secim; if (D && D.evre === 'soru' && secim === null) sahne = ''; ciz(); });
            soket.on('cikarildin', () => bitti(L('Odadan çıkarıldın.', 'You were removed from the room.')));
            soket.on('kapandi', () => bitti(L('Oda kapandı.', 'The room is closed.')));
            if (navigator.wakeLock) navigator.wakeLock.request('screen').catch(() => {});
        }
    };
}
