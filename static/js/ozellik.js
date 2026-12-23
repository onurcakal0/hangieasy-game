/* Özellik sayfalarının ortak araçları */
const L = (tr, en) => HE_EN ? en : tr;
const $ = (s, k) => (k || document).querySelector(s), $$ = (s, k) => [...(k || document).querySelectorAll(s)];
const kacis = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const karistir = d => { d = d.slice(); for (let i = d.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [d[i], d[j]] = [d[j], d[i]]; } return d; };
const depo = { al(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, yaz(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }, sil(k) { try { localStorage.removeItem(k); } catch (e) {} } };
function bilgi(yazi) {
    const e = $('#oz-bilgi'); e.textContent = yazi; e.classList.add('acik');
    clearTimeout(bilgi.z); bilgi.z = setTimeout(() => e.classList.remove('acik'), 3200);
}
async function yolla(url, veri) {
    let r, v = {};
    try { r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(veri || {}) }); }
    catch (e) { throw new Error(L('Bağlantı yok. İnternetini kontrol edip tekrar dene.', 'No connection. Check your internet and try again.')); }
    try { v = await r.json(); } catch (e) {}
    if (!r.ok) { const h = new Error(v.hata || (r.status === 429 ? L('Çok sık denedin. Biraz bekle.', 'Too many tries. Wait a little.') : L('Bir sorun oldu. Tekrar dene.', 'Something went wrong. Try again.'))); h.kod = r.status; h.veri = v; throw h; }
    return v;
}
async function kopyala(yazi, mesaj) {
    try { await navigator.clipboard.writeText(yazi); bilgi(mesaj || L('Kopyalandı.', 'Copied.')); }
    catch (e) { prompt(L('Kopyala:', 'Copy:'), yazi); }
}
async function paylas(metin, url, baslik) {
    if (navigator.share) { try { await navigator.share({ title: baslik || 'HangiEasy', text: metin, url }); } catch (e) {} return; }
    kopyala(metin + (url ? '\n' + url : ''), L('Metin ve link kopyalandı.', 'Text and link copied.'));
}
/* Paylaş satırı: data-paylas düğmeleri; metin ve url işlevden gelir */
function paylasDugmeleri() {
    return `<div class="oz-paylas"><button type="button" class="oz-btn" data-paylas="genel">${L('Paylaş', 'Share')}</button>
        <button type="button" class="oz-btn ikincil" data-paylas="wa">WhatsApp</button><button type="button" class="oz-btn ikincil" data-paylas="x">X</button>
        <button type="button" class="oz-btn ikincil" data-paylas="kopya">${L('Kopyala', 'Copy')}</button></div>`;
}
function paylasBagla(kok, al) {
    $$('[data-paylas]', kok).forEach(b => b.onclick = () => {
        const { metin, url } = al(), tur = b.dataset.paylas;
        if (tur === 'wa') open('https://api.whatsapp.com/send?text=' + encodeURIComponent(metin + '\n' + url), '_blank', 'noopener');
        else if (tur === 'x') open('https://twitter.com/intent/tweet?text=' + encodeURIComponent(metin) + '&url=' + encodeURIComponent(url), '_blank', 'noopener');
        else if (tur === 'kopya') kopyala(metin + '\n' + url); else paylas(metin, url);
    });
}
/* Soru kartı: s = {soru, resim, emoji, secenekler}. secildi(i) */
function soruHtml(s, ek) {
    return `${s.resim ? `<img class="oz-foto" src="${kacis(s.resim)}" alt="" onerror="this.remove()">` : ''}${s.emoji ? `<div class="oz-emoji">${kacis(s.emoji)}</div>` : ''}
        <h2 class="oz-soru">${kacis(s.soru)}</h2><div class="oz-siklar">${s.secenekler.map((c, i) => `<button type="button" class="oz-sik" data-i="${i}"><i>${'ABCDEF'[i]}</i><span>${kacis(c)}</span></button>`).join('')}</div>${ek || ''}`;
}
function sikBoya(kok, secim, dogru) {
    $$('.oz-sik', kok).forEach(b => { const i = +b.dataset.i; b.disabled = true; b.classList.toggle('dogru', i === dogru); b.classList.toggle('yanlis', i === secim && i !== dogru); });
}
const sureYaz = sn => { sn = Math.max(0, Math.floor(sn)); const g = Math.floor(sn / 86400), s = Math.floor(sn % 86400 / 3600), d = Math.floor(sn % 3600 / 60), n = sn % 60, i = x => String(x).padStart(2, '0'); return (g ? g + L(' gün ', 'd ') : '') + (g || s ? i(s) + ':' : '') + i(d) + ':' + i(n); };
document.addEventListener('error', e => { if (e.target.matches && e.target.matches('img[data-gizle]')) e.target.remove(); }, true);
const sayiYaz = n => Number(n).toLocaleString(HE_EN ? 'en-US' : 'tr-TR');
const saniye = ms => (ms / 1000).toLocaleString(HE_EN ? 'en-US' : 'tr-TR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
const bayrak = u => u ? String.fromCodePoint(...[...u].map(c => 127397 + c.charCodeAt(0))) : '🌍';
const avatar = o => `<span class="he-av he-av-md">${o.resim ? `<img src="${kacis(o.resim)}" alt="">` : `<span class="he-av-harf">${kacis((o.isim || '?').charAt(0))}</span>`}${o.cerceve ? `<i class="cerceve-ring cerceve-${kacis(o.cerceve)}"></i>` : ''}</span>`;
const tabloHtml = (t, ben) => t.length ? `<ol class="oz-liste">${t.map((l, i) => `<li class="${l.id === ben ? 'ben' : ''}"><span class="s">${i + 1}</span>${avatar(l)}<span class="i">${l.uye ? `<a href="/profil/${encodeURIComponent(l.isim)}">${kacis(l.isim)}</a>` : kacis(l.isim)}</span><span>${bayrak(l.ulke)}</span><span class="p">${sayiYaz(l.puan)}</span></li>`).join('')}</ol>` : `<p class="oz-bos">${L('Bugün henüz kimse oynamadı.', 'Nobody has played today yet.')}</p>`;
const ulkeAdi = u => { try { return new Intl.DisplayNames([HE_EN ? 'en' : 'tr'], { type: 'region' }).of(u); } catch (e) { return u; } };
/* Yer cümlesi: yüzde yalnızca sunucu yeterli oyuncu gördüyse gelir */
function yerHtml(y, ne) {
    let h = `<div class="oz-sayilar"><div><b>#${sayiYaz(y.sira)}</b><span>${L('Dünya sıralaman', 'World rank')} / ${sayiYaz(y.n)}</span></div>`;
    if (y.ulke) h += `<div><b>#${sayiYaz(y.ulke_sira)}</b><span>${bayrak(y.ulke)} ${kacis(ulkeAdi(y.ulke))} / ${sayiYaz(y.ulke_n)}</span></div>`;
    h += '</div>';
    if (y.gecti != null) h += `<p class="oz-orta"><b>${y.hizli > y.gecti ? L(`Oyuncuların %${y.hizli} kadarından daha hızlısın`, `Faster than ${y.hizli}% of players`) : L(`Oyuncuların %${y.gecti} kadarını geçtin`, `You beat ${y.gecti}% of players`)}</b></p>`;
    return h;
}
