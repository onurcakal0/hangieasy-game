/* Sunucunun puanladığı tek kişilik oyunların istemcisi (kosu.py).
   Kosu({tur, alan, kart(kart, sor), bitti(sonuc, canli), cevaplandi(v), resimStil(oran)})
   kart: soru gelmeden çağrılır; sor(oran) soruyu açar. */
function Kosu(a) {
    const alan = a.alan; let k = null, dongu = null, kilit = false;
    const hata = (h, tekrar) => { alan.innerHTML = `<p class="oz-bos">${kacis(h.message)}</p><div class="oz-sira"><button class="oz-btn" id="kosu-tekrar">${L('Tekrar dene', 'Try again')}</button></div>`; $('#kosu-tekrar').onclick = tekrar; };
    async function basla() {
        alan.innerHTML = `<p class="oz-bos">${L('Hazırlanıyor…', 'Getting ready…')}</p>`;
        try {
            const v = await yolla('/api/kosu/basla', { tur: a.tur, dil: HE_EN ? 'en' : 'tr' });
            if (v.bitti) return a.bitti(v, false);
            k = v.k; if (a.basladi) a.basladi(v); a.kart(v.kart, sor);
        } catch (h) { hata(h, basla); }
    }
    async function sor(oran) {
        let s; try { s = await yolla('/api/kosu/soru', { k, oran, dil: HE_EN ? 'en' : 'tr' }); } catch (h) { return hata(h, () => sor(oran)); }
        if (s.bitti) return a.bitti(s, false);
        // Fotoğraf yüklenmeden soru görünmesin (en fazla 2,5 sn beklenir)
        if (s.resim) await new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = s.resim; setTimeout(r, 2500); });
        kilit = false; const bas = performance.now(), toplam = s.sure * 1000; let kalan = s.kalan;
        alan.innerHTML = `<div class="oz-ustbilgi"><span>${s.no + 1} / ${s.toplam}</span><span id="kosu-ek"></span><span id="kosu-sn"></span></div><div class="oz-cubuk"><i id="kosu-cubuk"></i></div><div class="kosu-soru">${soruHtml(s)}</div><div id="kosu-alt" class="oz-not" aria-live="polite"></div>`;
        if (a.soruAcildi) a.soruAcildi(s);
        const foto = $('.oz-foto', alan);
        const tik = () => {
            const kl = Math.max(0, kalan - (performance.now() - bas)), o = kl / toplam;
            $('#kosu-cubuk').style.transform = `scaleX(${o})`; $('#kosu-sn').textContent = Math.ceil(kl / 1000) + L(' sn', ' s');
            if (foto && a.resimStil) a.resimStil(foto, 1 - o);
            if (kl <= 0) return cevapla(null, s); dongu = requestAnimationFrame(tik);
        };
        $$('.oz-sik', alan).forEach(b => b.onclick = () => cevapla(+b.dataset.i, s));
        const arka = setInterval(() => { if (kilit || !alan.contains(foto || $('#kosu-cubuk'))) return clearInterval(arka); if (performance.now() - bas > kalan) cevapla(null, s); }, 500);    // sekme arkadayken rAF durur
        tik();
    }
    async function cevapla(i, s) {
        if (kilit) return; kilit = true; cancelAnimationFrame(dongu);
        $$('.oz-sik', alan).forEach(b => { b.disabled = true; b.classList.toggle('secili', +b.dataset.i === i); });
        let v; try { v = await yolla('/api/kosu/cevap', { k, secim: i, dil: HE_EN ? 'en' : 'tr' }); }
        catch (h) { if (h.kod === 409) return basla(); $('#kosu-alt').innerHTML = `${kacis(h.message)}<br><button class="oz-btn" id="kosu-yine">${L('Tekrar dene', 'Try again')}</button>`; $('#kosu-yine').onclick = () => { kilit = false; cevapla(i, s); }; return; }
        const foto = $('.oz-foto', alan); if (foto) { foto.style.filter = 'none'; foto.style.transform = 'none'; }
        sikBoya(alan, i, v.dogru);
        const kunye = v.kaynak ? `<small class="oz-kucuk">${L('Fotoğraf', 'Photo')}: <a href="${kacis(v.kaynak)}" target="_blank" rel="noopener nofollow">${kacis(v.kredi || 'Wikimedia Commons')}</a>${v.lisans ? ', ' + kacis(v.lisans) : ''}</small>` : '';
        $('#kosu-alt').innerHTML = `<p><b>${a.sonucYazi ? a.sonucYazi(v, i) : v.bildi ? `${L('Doğru', 'Correct')} +${v.puan}` : i == null ? L('Süre doldu', 'Time is up') : L('Yanlış', 'Wrong')}</b></p><p>${kacis(v.aciklama)}</p>${kunye}<div style="margin-top:12px"><button class="oz-btn" id="kosu-ileri">${v.son ? L('Sonucu gör', 'See result') : L('Devam', 'Next')}</button></div>`;
        if (a.cevaplandi) a.cevaplandi(v);
        $('#kosu-ileri').onclick = () => v.son ? a.bitti(v.son, true) : a.kart(v.kart, sor); $('#kosu-ileri').focus({ preventScroll: true });
        $('#kosu-ileri').scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }
    return { basla };
}
/* Misafir sıralamaya adını yazsın */
function isimKutusu(kok, kod, bitince) {
    kok.innerHTML = `<form class="oz-kart"><h3>${L('Sıralamada görün', 'Get on the leaderboard')}</h3><p>${L('Üye olman gerekmez, bir ad yaz.', 'No account needed. Just type a name.')}</p><br><div class="oz-sira"><input class="oz-girdi" style="flex:1;min-width:150px" maxlength="20" placeholder="${L('Adın', 'Your name')}" autocomplete="nickname" aria-label="${L('Adın', 'Your name')}" value="${kacis(depo.al('he_isim') || '')}"><button class="oz-btn">${L('Kaydet', 'Save')}</button></div></form>`;
    $('form', kok).onsubmit = async e => { e.preventDefault(); const i = $('input', kok).value.trim(); try { const v = await yolla('/api/kosu/isim', { k: kod, isim: i }); depo.yaz('he_isim', i); kok.innerHTML = ''; bitince(v.tablo); } catch (h) { bilgi(h.message); } };
}
