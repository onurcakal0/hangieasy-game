/* Hangi Yer? paket düzenleyicisi: fotoğraf yükle, haritada işaretle, yıl yaz. templates/modlar/duzenle.html kullanır. */
window.HYDuzenle = function (ed, V, OYUN_ID, durumYaz) {
    'use strict';
    const k = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    let fotolar = (V.fotolar || []).map(f => Object.assign({}, f)), harita = null, secili = -1, bekleyen = 0;
    const sec = (ad, liste, deger) => `<select id="${ad}">${liste.map(([v, t]) => `<option value="${v}" ${v === deger ? 'selected' : ''}>${t}</option>`).join('')}</select>`;
    ed.innerHTML = `<section class="kart"><h2>Paket ayarları</h2>
        <label for="hyd-ayar">Oyuncu neyi tahmin edecek?</label>${sec('hyd-ayar', [['ikisi', 'Konum ve yıl'], ['konum', 'Yalnızca konum'], ['yil', 'Yalnızca yıl']], V.ayar || 'konum')}
        <label for="hyd-bolge">Harita nereden başlasın?</label>${sec('hyd-bolge', [['dunya', 'Dünya'], ['turkiye', 'Türkiye (puan ölçeği daha dar)']], V.bolge || 'dunya')}
        <div id="hyd-soru-kutu"><label for="hyd-soru">Yıl sorusu</label><input id="hyd-soru" maxlength="60" value="${k(V.yil_soru || '')}" placeholder="Fotoğraf hangi yıl çekildi?"></div>
    </section>
    <section class="kart"><h2>Fotoğraflar (5-40)</h2>
        <p class="ipucu">Her oyunda rastgele 5 tanesi gelir. Yalnızca kendi çektiğin ya da kullanma iznin olan fotoğrafları yükle.</p>
        <label class="hyd-yukle"><input type="file" id="hyd-dosya" accept="image/jpeg,image/png,image/webp" multiple>Fotoğraf seç<small>JPG, PNG ya da WebP, en fazla 15 MB. Gizli konum ve cihaz bilgisi yüklerken silinir.</small></label>
        <div id="hyd-liste"></div>
    </section>
    <div class="hyd-pencere" id="hyd-pencere" role="dialog" aria-modal="true" aria-label="Haritada işaretle" hidden><div class="hyd-harita" id="hyd-harita"></div>
        <div class="hyd-ust"><img id="hyd-p-img" alt=""><span>Çekildiği yere dokun</span><button type="button" class="md-btn" id="hyd-tamam">Tamam</button></div></div>`;
    const $ = id => document.getElementById(id), konumlu = () => $('hyd-ayar').value !== 'yil', yilli = () => $('hyd-ayar').value !== 'konum';

    function oku() {
        ed.querySelectorAll('.hyd-foto').forEach((r, i) => {
            const f = fotolar[i], a = s => { const e = r.querySelector(s); return e ? e.value : undefined; };
            f.ad = a('.ad'); f.bilgi = a('.bilgi'); f.kredi = a('.kredi'); if (r.querySelector('.yil')) f.yil = parseInt(a('.yil'), 10) || null;
        });
    }
    function ciz() {
        $('hyd-soru-kutu').hidden = !yilli();
        $('hyd-liste').innerHTML = fotolar.map((f, i) => `<div class="hyd-foto"><img src="${k(f.img)}" alt="${i + 1}. fotoğraf">
            <div class="hyd-alan"><input class="ad ${yilli() ? '' : 'tam'}" maxlength="80" value="${k(f.ad)}" placeholder="Neresi? (cevapta görünür)" aria-label="${i + 1}. fotoğrafın adı">
                ${yilli() ? `<input class="yil" type="number" inputmode="numeric" min="1800" max="2100" value="${k(f.yil)}" placeholder="Yıl" aria-label="Yıl">` : ''}
                ${konumlu() ? `<button type="button" class="hyd-yer tam ${f.lat == null ? '' : 'var'}" data-yer="${i}">${f.lat == null ? '📍 Haritada işaretle' : `✓ ${f.lat.toFixed(3)}, ${f.lng.toFixed(3)} · değiştir`}</button>` : ''}
                <input class="bilgi tam" maxlength="240" value="${k(f.bilgi)}" placeholder="Kısa bilgi (isteğe bağlı)" aria-label="Kısa bilgi"><input class="kredi tam" maxlength="80" value="${k(f.kredi)}" placeholder="Fotoğrafı çeken (isteğe bağlı)" aria-label="Fotoğrafı çeken"></div>
            <button type="button" class="sil" data-sil="${i}" aria-label="${i + 1}. fotoğrafı sil">✕</button></div>`).join('');
    }
    ['hyd-ayar'].forEach(id => $(id).addEventListener('change', () => { oku(); ciz(); }));
    ed.addEventListener('click', async e => {
        const b = e.target.closest('button'); if (!b) return;
        if (b.dataset.sil) { oku(); fotolar.splice(+b.dataset.sil, 1); ciz(); }
        else if (b.dataset.yer) {
            oku(); secili = +b.dataset.yer; const f = fotolar[secili];
            $('hyd-p-img').src = f.img; $('hyd-pencere').hidden = false; document.body.style.overflow = 'hidden';
            if (!harita) harita = await HYHarita.kur($('hyd-harita'), { bolge: $('hyd-bolge').value, tikla(lat, lng) { if (secili < 0) return; fotolar[secili].lat = Math.round(lat * 1e5) / 1e5; fotolar[secili].lng = Math.round(lng * 1e5) / 1e5; harita.igne(lat, lng); } });
            else harita.sifirla();
            if (f.lat != null) { harita.igne(f.lat, f.lng); harita.git(f.lat, f.lng, 9); }
            $('hyd-tamam').focus();
        }
        else if (b.id === 'hyd-tamam') { $('hyd-pencere').hidden = true; document.body.style.overflow = ''; const i = secili; secili = -1; ciz(); const d = ed.querySelector(`[data-yer="${i}"]`); if (d) d.focus(); }
    });
    $('hyd-dosya').addEventListener('change', async e => {
        const dosyalar = [...e.target.files]; e.target.value = '';
        for (const d of dosyalar) {
            if (fotolar.length >= 40) { durumYaz('En fazla 40 fotoğraf eklenebilir.', true); break; }
            bekleyen++; durumYaz(`Yükleniyor: ${d.name}`);
            try {
                const f = new FormData(); f.append('foto', d);
                const r = await fetch('/api/hangi-yer/foto/' + OYUN_ID, { method: 'POST', body: f }), v = await r.json().catch(() => ({}));
                if (!r.ok) throw new Error(v.hata || 'Fotoğraf yüklenemedi.');
                oku(); fotolar.push({ img: v.img, ad: '', bilgi: '', kredi: '', yil: null, lat: null, lng: null }); ciz(); durumYaz('');
            } catch (h) { durumYaz(`${d.name}: ${h.message || 'yüklenemedi'}`, true); }
            bekleyen--;
        }
    });
    ciz();
    return () => { oku(); return { ayar: $('hyd-ayar').value, bolge: $('hyd-bolge').value, yil_soru: $('hyd-soru').value, fotolar }; };
};
