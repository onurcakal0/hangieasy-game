/* Hangi Yer? dünya haritası.
   Vektör harita: OpenFreeMap (OpenStreetMap verisi). Uydu: NASA Blue Marble. Taban: Natural Earth ülke sınırları
   (kendi sunucumuzda; harita sunucusuna ulaşılamasa da kıtalar ve ülkeler görünür).
   WebGL açılamayan cihazlarda aynı arayüzle düz bir dünya resmi çalışır.

   const h = await HYHarita.kur(kutu, { bolge, stil, kure, tikla(lat, lng), donen })
   h.igne(lat, lng) · h.sonuc(tahmin, dogru, {ad, aninda}) · h.ozet(turlar) · h.sifirla() · h.stil(ad) · h.kure(bool) · h.dolgu({...}) */
(function () {
    'use strict';
    const KOK = '/static/harita/';
    const AD = ['coalesce', ['get', 'name:tr'], ['get', 'name:latin'], ['get', 'name']];
    const RENKLER = {
        acik: { deniz: '#8ecdf0', kara: '#f4efdf', kara2: '#ece5cf', orman: '#bfe0a8', ot: '#d9ebbd', kum: '#f6e4b4', buz: '#ffffff', sehir: '#e6dccb',
                sinir: '#9a7fb0', il: '#c9b8d3', yol: '#ffffff', otoyol: '#ffc45c', su: '#2b6f9e', yazi: '#3a2a52', yaziAlt: '#6a5a80', hale: 'rgba(255,255,255,.9)', bina: '#d9cdb9' },
        koyu: { deniz: '#120b2b', kara: '#31215c', kara2: '#2b1c52', orman: '#2f3a63', ot: '#35305f', kum: '#46345f', buz: '#5b4c86', sehir: '#3f2c70',
                sinir: '#ff9f1c', il: '#6a4fa3', yol: '#5a4390', otoyol: '#8a63d6', su: '#8d86d8', yazi: '#fff4ec', yaziAlt: '#c9bbe6', hale: 'rgba(18,11,43,.9)', bina: '#4a3580' },
        uydu: { sinir: '#ffe08a', il: 'rgba(255,255,255,.35)', yol: 'rgba(255,255,255,.55)', otoyol: 'rgba(255,196,92,.9)', su: '#d7f0ff', yazi: '#ffffff', yaziAlt: '#f0f0f0', hale: 'rgba(6,14,32,.85)' }
    };

    function stilYap(ad, yazisiz) {
        const c = RENKLER[ad] || RENKLER.acik, uydu = ad === 'uydu', ofm = { source: 'ofm' };
        const z = (...d) => ['interpolate', ['linear'], ['zoom'], ...d];
        const sinif = (...s) => ['match', ['get', 'class'], s, true, false];
        const yazi = (id, katman, filtre, boyut, ek) => Object.assign({
            id, type: 'symbol', ...ofm, 'source-layer': katman, filter: filtre,
            layout: Object.assign({ 'text-field': AD, 'text-font': ['Noto Sans Bold'], 'text-size': boyut, 'text-max-width': 8 }, (ek || {}).duzen),
            paint: Object.assign({ 'text-color': c.yazi, 'text-halo-color': c.hale, 'text-halo-width': 1.4 }, (ek || {}).boya)
        }, (ek || {}).ust);
        const zemin = uydu ? [
            { id: 'zemin', type: 'background', paint: { 'background-color': '#04122b' } },
            { id: 'uydu', type: 'raster', source: 'uydu', paint: { 'raster-saturation': .12, 'raster-contrast': .08, 'raster-brightness-min': .03 } }
        ] : [
            { id: 'zemin', type: 'background', paint: { 'background-color': c.deniz } },
            { id: 'ulke-taban', type: 'fill', source: 'ulkeler', paint: { 'fill-color': c.kara } },
            { id: 'ulke-taban-cizgi', type: 'line', source: 'ulkeler', paint: { 'line-color': c.sinir, 'line-width': .5, 'line-opacity': .45 } },
        ];
        /* Vektör katmanları. İlk karo gelince zemin kara rengine döner, taban gizlenir (vektorGeldi) */
        const dolgu = uydu ? [] : [
            { id: 'orman', type: 'fill', ...ofm, 'source-layer': 'landcover', filter: sinif('wood', 'forest'), paint: { 'fill-color': c.orman, 'fill-opacity': .75, 'fill-antialias': false } },
            { id: 'ot', type: 'fill', ...ofm, 'source-layer': 'landcover', filter: sinif('grass', 'farmland', 'wetland'), paint: { 'fill-color': c.ot, 'fill-opacity': .6, 'fill-antialias': false } },
            { id: 'kum', type: 'fill', ...ofm, 'source-layer': 'landcover', filter: sinif('sand', 'rock'), paint: { 'fill-color': c.kum, 'fill-opacity': .8, 'fill-antialias': false } },
            { id: 'buz', type: 'fill', ...ofm, 'source-layer': 'landcover', filter: sinif('ice'), paint: { 'fill-color': c.buz, 'fill-opacity': .9, 'fill-antialias': false } },
            { id: 'yerlesim', type: 'fill', ...ofm, 'source-layer': 'landuse', filter: sinif('residential', 'commercial', 'industrial', 'suburb'), paint: { 'fill-color': c.sehir, 'fill-opacity': .8 } },
            { id: 'park', type: 'fill', ...ofm, 'source-layer': 'park', minzoom: 7, paint: { 'fill-color': c.orman, 'fill-opacity': .35 } },
            { id: 'akarsu', type: 'line', ...ofm, 'source-layer': 'waterway', paint: { 'line-color': c.deniz, 'line-width': z(6, .6, 12, 2.4) } },
            { id: 'su', type: 'fill', ...ofm, 'source-layer': 'water', paint: { 'fill-color': c.deniz } },
            { id: 'bina', type: 'fill', ...ofm, 'source-layer': 'building', minzoom: 14, paint: { 'fill-color': c.bina, 'fill-opacity': .8 } }
        ];
        return {
            version: 8, glyphs: 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',
            sources: Object.assign({
                ofm: { type: 'vector', url: 'https://tiles.openfreemap.org/planet',
                       attribution: '<a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a> © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>' },
                iz: { type: 'geojson', data: bos() }
            }, uydu ? { uydu: { type: 'raster', tileSize: 256, maxzoom: 8, attribution: 'NASA Blue Marble',
                tiles: ['https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_ShadedRelief_Bathymetry/default/2004-08-01/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg'] } }
                : { ulkeler: { type: 'geojson', data: KOK + 'ulkeler.json' } }),
            layers: [...zemin, ...dolgu,
                { id: 'yol', type: 'line', ...ofm, 'source-layer': 'transportation', minzoom: 9, filter: sinif('primary', 'secondary', 'tertiary', 'minor'), paint: { 'line-color': c.yol, 'line-width': z(9, .4, 13, 2, 16, 7) } },
                { id: 'otoyol', type: 'line', ...ofm, 'source-layer': 'transportation', minzoom: 5, filter: sinif('motorway', 'trunk'), paint: { 'line-color': c.otoyol, 'line-width': z(5, .5, 10, 2, 16, 9) } },
                { id: 'sinir-il', type: 'line', ...ofm, 'source-layer': 'boundary', minzoom: 3, filter: ['all', ['==', ['get', 'admin_level'], 4], ['!=', ['get', 'maritime'], 1]], paint: { 'line-color': c.il, 'line-width': .8, 'line-dasharray': [3, 2] } },
                { id: 'sinir', type: 'line', ...ofm, 'source-layer': 'boundary', filter: ['all', ['==', ['get', 'admin_level'], 2], ['!=', ['get', 'maritime'], 1]], paint: { 'line-color': c.sinir, 'line-width': z(1, .6, 6, 1.6, 10, 2.4), 'line-opacity': .85 } },
                yazi('su-ad', 'water_name', ['all', ['has', 'name:tr'], ['match', ['geometry-type'], ['Point', 'MultiPoint'], true, false]], z(1, 10, 6, 14), { duzen: { 'text-font': ['Noto Sans Italic'] }, boya: { 'text-color': c.su, 'text-halo-width': .8 } }),
                yazi('koy', 'place', sinif('village', 'suburb', 'neighbourhood'), z(10, 10, 14, 13), { ust: { minzoom: 10 }, duzen: { 'text-font': ['Noto Sans Regular'] }, boya: { 'text-color': c.yaziAlt } }),
                yazi('kasaba', 'place', sinif('town'), z(7, 10, 12, 15), { ust: { minzoom: 7 }, duzen: { 'text-font': ['Noto Sans Regular'] } }),
                yazi('sehir', 'place', sinif('city'), z(3, 10, 7, 14, 11, 20), { ust: { minzoom: 3 }, duzen: { 'symbol-sort-key': ['to-number', ['get', 'rank'], 99], 'text-padding': 6 } }),
                yazi('ulke', 'place', sinif('country'), z(1, 10, 3, 13, 6, 20), { ust: { maxzoom: 8 }, duzen: { 'text-transform': 'uppercase', 'text-letter-spacing': .06, 'symbol-sort-key': ['to-number', ['get', 'rank'], 99] } }),
                { id: 'iz-hale', type: 'line', source: 'iz', layout: { 'line-cap': 'round' }, paint: { 'line-color': '#1a1033', 'line-width': 6, 'line-opacity': .55 } },
                { id: 'iz', type: 'line', source: 'iz', layout: { 'line-cap': 'round' }, paint: { 'line-color': '#ffd166', 'line-width': 3, 'line-dasharray': [.2, 1.8] } }
            ].filter(k => !yazisiz || k.type !== 'symbol')
        };
    }

    function bos() { return { type: 'FeatureCollection', features: [] }; }
    const R = Math.PI / 180;
    /* Büyük daire üzerinde noktalar; boylam sürekli kalır (180. meridyende harita boydan boya çizilmez) */
    function yay(a, b, n) {
        const v = (p) => [Math.cos(p.lat * R) * Math.cos(p.lng * R), Math.cos(p.lat * R) * Math.sin(p.lng * R), Math.sin(p.lat * R)];
        const A = v(a), B = v(b), w = Math.acos(Math.max(-1, Math.min(1, A[0] * B[0] + A[1] * B[1] + A[2] * B[2])));
        const cikti = []; let once = a.lng;
        for (let i = 0; i <= n; i++) {
            const t = i / n;
            let p = A;
            if (w > 1e-9 && Math.sin(w) > 1e-9) { const x = Math.sin((1 - t) * w) / Math.sin(w), y = Math.sin(t * w) / Math.sin(w); p = [0, 1, 2].map(k => A[k] * x + B[k] * y); }
            else if (t > .5) p = B;
            let lng = Math.atan2(p[1], p[0]) / R;
            while (lng - once > 180) lng -= 360;
            while (lng - once < -180) lng += 360;
            once = lng;
            cikti.push([lng, Math.atan2(p[2], Math.hypot(p[0], p[1])) / R]);
        }
        return cikti;
    }
    function km(a, b) {
        const h = Math.sin((b.lat - a.lat) * R / 2) ** 2 + Math.cos(a.lat * R) * Math.cos(b.lat * R) * Math.sin((b.lng - a.lng) * R / 2) ** 2;
        return 12742.0176 * Math.asin(Math.sqrt(Math.min(1, h)));
    }
    function igneEl(tur, yazi) {
        const d = document.createElement('div');
        d.className = 'hy-igne hy-igne-' + tur;
        d.innerHTML = tur === 'tahmin'
            ? '<svg viewBox="0 0 34 44" width="34" height="44"><path d="M17 43C17 43 32 26.5 32 16.5A15 15 0 0 0 2 16.5C2 26.5 17 43 17 43Z" fill="#ff007a" stroke="#fff" stroke-width="2.5"/><circle cx="17" cy="16.5" r="5.5" fill="#fff"/></svg>'
            : '<svg viewBox="0 0 38 48" width="38" height="48"><path d="M19 47C19 47 36 29 36 18.5A17 17 0 0 0 2 18.5C2 29 19 47 19 47Z" fill="#12a873" stroke="#fff" stroke-width="2.5"/><path d="M11.5 18.8l5.2 5.2 9.8-10.4" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
        if (yazi) { const b = document.createElement('b'); b.textContent = yazi; d.appendChild(b); }
        return d;
    }
    const azHareket = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

    let yukleniyor = null;
    function kitaplik() {
        if (window.maplibregl) return Promise.resolve();
        if (!yukleniyor) yukleniyor = new Promise((ol, olma) => {
            const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = KOK + 'maplibre-gl.css'; document.head.prepend(l);
            const s = document.createElement('script'); s.src = KOK + 'maplibre-gl.js'; s.onload = ol;
            s.onerror = () => { yukleniyor = null; s.remove(); olma(new Error('harita kitaplığı')); };
            document.head.appendChild(s);
        });
        return yukleniyor;
    }
    function webgl() {
        try { const c = document.createElement('canvas').getContext('webgl2'); if (!c) return false; const x = c.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); return true; } catch (e) { return false; }
    }

    const MERKEZ = { dunya: { center: [22, 24], zoom: 1.35 }, turkiye: { center: [35.2, 39], zoom: 4.9 } };

    async function kur(kutu, s) {
        s = s || {};
        if (webgl()) {
            try { await kitaplik(); return glHarita(kutu, s); } catch (e) { console.warn('Harita açılamadı, düz haritaya geçildi:', e); kutu.textContent = ''; }
        }
        return duzHarita(kutu, s);
    }

    function glHarita(kutu, s) {
        const M = window.maplibregl;
        let kureAcik = s.kure !== false && s.bolge !== 'turkiye', dolguDeger = { top: 0, bottom: 0, left: 0, right: 0 };
        let isaret = [], tahminM = null, kare = 0, izSon = null, stilAdi = s.stil || 'acik', olu = false;
        const dar = kutu.clientWidth < 700, ev = MERKEZ[s.bolge] || MERKEZ.dunya;
        const evZoom = () => ev.zoom - (kutu.clientWidth < 700 ? (s.bolge === 'turkiye' ? .9 : .75) : 0);
        const map = new M.Map({
            container: kutu, style: stilYap(stilAdi, s.donen), center: ev.center, zoom: evZoom(), minZoom: dar ? 0 : .6, maxZoom: 17,
            attributionControl: false, dragRotate: false, pitchWithRotate: false, touchPitch: false, renderWorldCopies: true,
            interactive: !s.donen, fadeDuration: 150,
            locale: { 'NavigationControl.ZoomIn': 'Yakınlaş', 'NavigationControl.ZoomOut': 'Uzaklaş', 'AttributionControl.ToggleAttribution': 'Harita kaynakları', 'Map.Title': 'Dünya haritası', 'Marker.Title': 'Harita iğnesi' }
        });
        map.addControl(new M.AttributionControl({ compact: true }), s.donen ? 'bottom-left' : 'bottom-right');
        if (!s.donen) { map.touchZoomRotate.disableRotation(); map.keyboard.disableRotation(); }
        let izdusumKure = kureAcik;
        const izdusum = (kure) => { izdusumKure = kure; try { map.setProjection({ type: kure ? 'globe' : 'mercator' }); } catch (e) {} };
        let vektor = false;
        map.on('style.load', () => { vektor = false; izdusum(izdusumKure); if (izSon) izYaz(izSon); });
        map.on('sourcedata', (e) => {     // vektorGeldi: denizler artık karolardan çiziliyor
            if (vektor || stilAdi === 'uydu' || e.sourceId !== 'ofm' || !e.tile || !map.getLayer('ulke-taban')) return;
            vektor = true;
            map.setPaintProperty('zemin', 'background-color', (RENKLER[stilAdi] || RENKLER.acik).kara);
            ['ulke-taban', 'ulke-taban-cizgi'].forEach(k => map.setLayoutProperty(k, 'visibility', 'none'));
        });
        map.on('error', () => {});      // eksik karo oyunu durdurmasın: taban harita görünmeye devam eder
        if (s.tikla) map.on('click', (e) => {
            const g = map.project(e.lngLat);      // kürenin dışına (boşluğa) dokunuş iğne bırakmaz
            if (izdusumKure && Math.hypot(g.x - e.point.x, g.y - e.point.y) > 6) return;
            const p = e.lngLat.wrap(); s.tikla(p.lat, p.lng);
        });
        /* Açılış görünümü: Türkiye paketinde ülkenin tamamı, fotoğrafın kapatmadığı alana sığar */
        let elDegmedi = true;
        map.on('movestart', e => { if (e.originalEvent) elDegmedi = false; });
        const evKamera = () => (s.bolge === 'turkiye' && map.cameraForBounds([[25.6, 35.7], [45, 42.2]], { padding: 10 })) || { center: ev.center, zoom: evZoom() };

        function izYaz(cizgiler) {
            izSon = cizgiler;
            const k = map.getSource('iz');
            if (k) k.setData({ type: 'FeatureCollection', features: cizgiler.map(c => ({ type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: c } })) });
        }
        function isaretKoy(lat, lng, tur, yazi) {
            const m = new M.Marker({ element: igneEl(tur, yazi), anchor: 'bottom', opacityWhenCovered: '0' }).setLngLat([lng, lat]).addTo(map);
            isaret.push(m); return m;
        }
        function temizle() { cancelAnimationFrame(kare); isaret.forEach(m => m.remove()); isaret = []; tahminM = null; izYaz([]); }
        function sigdir(noktalar, enYakin, sure) {
            const b = new M.LngLatBounds(); noktalar.forEach(n => b.extend(n));
            const p = 56, k = { top: p + 14, bottom: p, left: p, right: p + 28 };
            // Dolgu, ekranın yarısından çoğunu kaplarsa kitaplık sığdıramaz: payı küçült
            const w = kutu.clientWidth - dolguDeger.left - dolguDeger.right, h = kutu.clientHeight - dolguDeger.top - dolguDeger.bottom;
            if (w < 260) k.left = k.right = 30; if (h < 260) { k.top = 52; k.bottom = 14; }
            const kamera = map.cameraForBounds(b, { padding: k, maxZoom: enYakin });
            if (kamera) map.easeTo({ center: kamera.center, zoom: Math.max(map.getMinZoom(), kamera.zoom), duration: azHareket() ? 0 : sure });
        }
        let dongu = 0;
        if (s.donen && !azHareket()) {
            let son = 0, gorunur = true;
            new IntersectionObserver(g => { gorunur = g[0].isIntersecting; }).observe(kutu);
            const don = (t) => { if (olu) return; if (gorunur && !document.hidden && son) { const c = map.getCenter(); map.jumpTo({ center: [c.lng - Math.min(60, t - son) * .006, c.lat] }); } son = t; dongu = requestAnimationFrame(don); };
            map.once('load', () => { dongu = requestAnimationFrame(don); });
        }
        return {
            tur: 'gl', map,
            igne(lat, lng) {
                if (!tahminM) tahminM = isaretKoy(lat, lng, 'tahmin'); else tahminM.setLngLat([lng, lat]);
                const e = tahminM.getElement().firstElementChild; e.style.animation = 'none'; void e.getBoundingClientRect(); e.style.animation = '';
            },
            sonuc(t, d, a) {
                a = a || {}; elDegmedi = false;
                temizle();
                const uzak = t ? km(t, d) : 0;
                if (uzak > 8000) izdusum(false);      // kürenin iki yüzü aynı anda görünmez
                if (t) isaretKoy(t.lat, t.lng, 'tahmin', a.tahminAd || '');
                const yol = t ? yay(t, d, 90) : [[d.lng, d.lat]], son = yol[yol.length - 1];
                sigdir(t ? yol : [son], t ? 11 : 6, 1300);
                const bitir = () => { if (!olu) isaretKoy(son[1], son[0], 'dogru', a.ad || ''); };
                if (!t || a.aninda || azHareket()) { if (t) izYaz([yol]); bitir(); return; }
                const bas = performance.now();
                const adim = (z) => {
                    const o = Math.min(1, Math.max(0, (z - bas - 350) / 1100)), n = Math.max(2, Math.round((1 - (1 - o) ** 3) * yol.length));
                    izYaz([yol.slice(0, n)]);
                    if (o < 1) kare = requestAnimationFrame(adim); else bitir();
                };
                kare = requestAnimationFrame(adim);
            },
            ozet(turlar) {
                temizle(); izdusum(false); elDegmedi = false;
                const hepsi = [], cizgi = [];
                turlar.forEach((x, i) => {
                    const y = x.tahmin ? yay(x.tahmin, x.dogru, 60) : [[x.dogru.lng, x.dogru.lat]], son = y[y.length - 1];
                    if (x.tahmin) { cizgi.push(y); isaretKoy(x.tahmin.lat, x.tahmin.lng, 'tahmin'); }
                    isaretKoy(son[1], son[0], 'dogru', String(i + 1)); hepsi.push(...y);
                });
                izYaz(cizgi); sigdir(hepsi, 9, 1200);
            },
            sifirla() { temizle(); izdusum(kureAcik); elDegmedi = true; const k = evKamera(); map.easeTo({ center: k.center, zoom: k.zoom, duration: azHareket() ? 0 : 700 }); },
            stil(ad) { stilAdi = ad; map.setStyle(stilYap(ad), { diff: false }); },
            kure(acik) { kureAcik = acik; izdusum(acik); },
            dolgu(d) { dolguDeger = Object.assign({ top: 0, bottom: 0, left: 0, right: 0 }, d); map.setPadding(dolguDeger); if (elDegmedi && s.bolge === 'turkiye') { const k = evKamera(); map.jumpTo({ center: k.center, zoom: k.zoom }); } },
            yakinlas(n) { map.zoomTo(map.getZoom() + n, { duration: 250 }); },
            git(lat, lng, zoom) { map.easeTo({ center: [lng, lat], zoom: zoom || 8, duration: azHareket() ? 0 : 800 }); },
            boyut() { map.resize(); },
            kaldir() { olu = true; cancelAnimationFrame(dongu); cancelAnimationFrame(kare); map.remove(); }
        };
    }

    /* ---- WebGL olmayan cihazlar: NASA dünya resmi, kaydırma ve yakınlaştırma ---- */
    function duzHarita(kutu, s) {
        const ev = s.bolge === 'turkiye' ? { lat: 39, lng: 35.2, z: 9 } : { lat: 24, lng: 15, z: 1 };
        kutu.classList.add('hy-duz');
        kutu.innerHTML = '<div class="hy-duz-ic"><img src="' + KOK + 'dunya.webp" alt="Dünya haritası" draggable="false"><svg viewBox="0 0 360 180" preserveAspectRatio="none"></svg></div><small class="hy-duz-kaynak">NASA Blue Marble</small>';
        const ic = kutu.firstElementChild, svg = ic.querySelector('svg');
        let d = Object.assign({}, ev), dolgu = { top: 0, bottom: 0, left: 0, right: 0 }, isaret = [], tahminEl = null;
        const taban = () => Math.max(kutu.clientWidth - dolgu.left - dolgu.right, (kutu.clientHeight - dolgu.top - dolgu.bottom) * 2, 200);
        function ciz() {
            const w = taban() * d.z, h = w / 2, mx = dolgu.left + (kutu.clientWidth - dolgu.left - dolgu.right) / 2, my = dolgu.top + (kutu.clientHeight - dolgu.top - dolgu.bottom) / 2;
            ic.style.cssText = `width:${w}px;height:${h}px;left:${mx - (d.lng + 180) / 360 * w}px;top:${my - (90 - d.lat) / 180 * h}px`;
        }
        function koy(lat, lng, tur, yazi) {
            const e = igneEl(tur, yazi); e.style.left = (lng + 180) / 3.6 + '%'; e.style.top = (90 - lat) / 1.8 + '%'; ic.appendChild(e); isaret.push(e); return e;
        }
        function temizle() { isaret.forEach(e => e.remove()); isaret = []; tahminEl = null; svg.innerHTML = ''; }
        function cizgi(t, e) {
            const p = yay(t, e, 60).map(([x, y]) => `${(x + 180).toFixed(2)},${(90 - y).toFixed(2)}`).join(' ');
            svg.insertAdjacentHTML('beforeend', `<polyline points="${p}" fill="none" stroke="#ffd166" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round" vector-effect="non-scaling-stroke"/>`);
        }
        function sigdir(n) {
            const la = n.map(p => p.lat), lo = n.map(p => p.lng), w = taban();
            const gx = Math.max(6, Math.max(...lo) - Math.min(...lo)), gy = Math.max(4, Math.max(...la) - Math.min(...la));
            const W = kutu.clientWidth - dolgu.left - dolgu.right, H = kutu.clientHeight - dolgu.top - dolgu.bottom;
            d = { lat: (Math.max(...la) + Math.min(...la)) / 2, lng: (Math.max(...lo) + Math.min(...lo)) / 2, z: Math.max(1, Math.min(12, .65 * Math.min(W / (gx / 360 * w), H / (gy / 360 * w)))) };
            ciz();
        }
        const yakin = (n) => { d.z = Math.max(1, Math.min(14, d.z * (n > 0 ? 1.7 : 1 / 1.7))); ciz(); };
        let tut = null;
        kutu.addEventListener('pointerdown', e => { if (s.donen || e.target.closest('button,a')) return; tut = { x: e.clientX, y: e.clientY, lat: d.lat, lng: d.lng, oynadi: false }; kutu.setPointerCapture(e.pointerId); });
        kutu.addEventListener('pointermove', e => {
            if (!tut) return;
            const dx = e.clientX - tut.x, dy = e.clientY - tut.y;
            if (Math.hypot(dx, dy) > 6) tut.oynadi = true;
            if (tut.oynadi) { const w = taban() * d.z; d.lng = Math.max(-180, Math.min(180, tut.lng - dx / w * 360)); d.lat = Math.max(-85, Math.min(85, tut.lat + dy / w * 360)); ciz(); }
        });
        kutu.addEventListener('pointerup', e => {
            if (tut && !tut.oynadi && s.tikla) {
                const r = ic.getBoundingClientRect(), lng = (e.clientX - r.left) / r.width * 360 - 180, lat = 90 - (e.clientY - r.top) / r.height * 180;
                if (Math.abs(lng) <= 180 && Math.abs(lat) <= 90) s.tikla(lat, lng);
            }
            tut = null;
        });
        kutu.addEventListener('wheel', e => { if (!s.donen) { e.preventDefault(); yakin(e.deltaY < 0 ? 1 : -1); } }, { passive: false });
        addEventListener('resize', ciz);
        ciz();
        return {
            tur: 'duz',
            igne(lat, lng) { if (tahminEl) { tahminEl.style.left = (lng + 180) / 3.6 + '%'; tahminEl.style.top = (90 - lat) / 1.8 + '%'; } else tahminEl = koy(lat, lng, 'tahmin'); },
            sonuc(t, e, a) { temizle(); if (t) { koy(t.lat, t.lng, 'tahmin'); cizgi(t, e); } koy(e.lat, e.lng, 'dogru', (a || {}).ad || ''); sigdir(t ? [t, e] : [e]); },
            ozet(tr) { temizle(); const n = []; tr.forEach((x, i) => { if (x.tahmin) { cizgi(x.tahmin, x.dogru); koy(x.tahmin.lat, x.tahmin.lng, 'tahmin'); n.push(x.tahmin); } koy(x.dogru.lat, x.dogru.lng, 'dogru', String(i + 1)); n.push(x.dogru); }); sigdir(n); },
            sifirla() { temizle(); d = Object.assign({}, ev); ciz(); },
            stil() {}, kure() {}, dolgu(x) { dolgu = Object.assign({ top: 0, bottom: 0, left: 0, right: 0 }, x); ciz(); },
            yakinlas: yakin, git(lat, lng, z) { d = { lat, lng, z: Math.min(14, (z || 6)) }; ciz(); }, boyut: ciz, kaldir() { removeEventListener('resize', ciz); kutu.textContent = ''; }
        };
    }

    window.HYHarita = { kur, km };
})();
