// Yılbaşı ağacının 3D sahnesi. Kütüphane kullanmaz, doğrudan WebGL2 ile çizer; yalnızca 3D görünüm açılınca yüklenir.
//   Yilbasi3B(kap, { tema, tepe, susler: [{sus, ad, yeni}], asama: dilek sayısı, giris, sakin, tikla(i), bozuldu() })
// WebGL2 yoksa null döner; sayfa 2D çizimde kalır.
(function () {
    'use strict';
    var TAU = Math.PI * 2, ALTIN_ACI = 2.39996;
    var TEMA = {   // gölge, koyu, orta, açık, uç · kar miktarı
        klasik: ['#031a10', '#0a4a2b', '#14723f', '#249a55', '#7fd48c', .13],
        karli: ['#123548', '#2c6b84', '#5fa9c2', '#a4d8ea', '#ffffff', .85],
        gece: ['#1d0a45', '#4d2499', '#8344d6', '#b06bff', '#ff8fd0', .08],
        altin: ['#3a2206', '#80540f', '#c48a26', '#efb94c', '#fff0bd', .08]
    };
    var ISIK = [[1, .74, .25], [1, .22, .2], [.18, .75, 1], [1, .28, .68], [.35, 1, .5]];

    // ------------------------------------------------------------ yardımcılar
    function zar(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    function hex(h) { return [1, 3, 5].map(function (i) { return parseInt(h.substr(i, 2), 16) / 255; }); }
    function sik(x, a, b) { return x < a ? a : x > b ? b : x; }
    function yum(a, b, x) { x = sik((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }
    function yay(x) { x = sik(x, 0, 1); return x === 1 ? 1 : 1 - Math.pow(2, -9 * x) * Math.cos(x * 9.5); }   // hafif zıplayan geçiş
    function capraz(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
    function birim(a) { var u = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / u, a[1] / u, a[2] / u]; }
    function carp4(a, b) { var o = new Float32Array(16); for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; }
    // Konum + y ekseninde dönüş + sallanma + ölçek; oy: askı noktasından aşağı kayma
    function model(x, y, z, a, r, s, oy) {
        var ca = Math.cos(a), sa = Math.sin(a), cr = Math.cos(r), sr = Math.sin(r), Y = [-ca * sr, cr, sa * sr]; oy = oy || 0;
        return new Float32Array([ca * cr * s, sr * s, -sa * cr * s, 0, Y[0] * s, Y[1] * s, Y[2] * s, 0, sa * s, 0, ca * s, 0, x + Y[0] * oy, y + Y[1] * oy, z + Y[2] * oy, 1]);
    }

    // Ağacın dış çizgisi: y yüksekliğindeki yarıçap
    var ALT = .42, UST = 3.16;
    function dis(y) { return 1.26 * Math.pow(sik(1 - (y - ALT) / (UST - ALT), 0, 1), .88) + .07; }
    function tepeBicim(r, a) {   // zemin yüksekliği: ağacın çevresi düz, uzaklar tepelik
        return yum(3, 11, r) * (.55 + .5 * Math.sin(a * 3 + 1) + .35 * Math.sin(a * 7 + r * .3)) * (1 + r * .02) - yum(6, 9, r) * .3;
    }

    // ------------------------------------------------------------ örgü (mesh) kurucu
    // Her köşe: konum 3, normal 3, renk 3, malzeme 3 (parlaklık, ışıma, desen), uv 2
    function Orgu() { this.v = []; this.i = []; this.T = null; }
    Orgu.prototype = {
        yer: function (x, y, z, s, ry, rz) {
            var ca = Math.cos(ry || 0), sa = Math.sin(ry || 0), cr = Math.cos(rz || 0), sr = Math.sin(rz || 0); s = s === undefined ? 1 : s;
            this.T = function (p) { var X = (p[0] * cr - p[1] * sr) * s, Y = (p[0] * sr + p[1] * cr) * s, Z = p[2] * s; return [x + X * ca + Z * sa, y + Y, z - X * sa + Z * ca]; };
            return this;
        },
        yuzey: function (nu, nv, f, renk, mat, duz) {
            var T = this.T, g = T ? function (u, v) { return T(f(u, v)); } : f, ilk = this.v.length / 14, e = .0015;
            for (var j = 0; j <= nv; j++) for (var i = 0; i <= nu; i++) {
                var u = i / nu, v = j / nv, V = sik(v, .003, .997), p = g(u, v), a = g(u + e, V), b = g(u - e, V), c = g(u, V + e), d = g(u, V - e);
                var n = birim(capraz([a[0] - b[0], a[1] - b[1], a[2] - b[2]], [c[0] - d[0], c[1] - d[1], c[2] - d[2]])), r = typeof renk === 'function' ? renk(u, v) : renk;
                this.v.push(p[0], p[1], p[2], n[0], n[1], n[2], r[0], r[1], r[2], mat[0], mat[1], mat[2] || 0, u, v);
            }
            for (j = 0; j < nv; j++) for (i = 0; i < nu; i++) { var k = ilk + j * (nu + 1) + i; this.i.push(k, k + 1, k + nu + 1, k + 1, k + nu + 2, k + nu + 1); }
            return this;
        },
        kure: function (c, r, renk, mat, n) {
            if (!r.length) r = [r, r, r]; n = n || 18;
            return this.yuzey(n, Math.round(n * .7), function (u, v) { var a = u * TAU, b = v * Math.PI, s = Math.sin(b); return [c[0] + r[0] * s * Math.sin(a), c[1] - r[1] * Math.cos(b), c[2] + r[2] * s * Math.cos(a)]; }, renk, mat);
        },
        torna: function (P, renk, mat, n, c) {   // [yarıçap, y] profilini döndürür
            c = c || [0, 0, 0]; var m = P.length - 1;
            return this.yuzey(n || 20, m * 3, function (u, v) { var x = sik(v, 0, 1) * m, k = Math.min(m - 1, Math.floor(x)), t = x - k, r = P[k][0] + (P[k + 1][0] - P[k][0]) * t, a = u * TAU; return [c[0] + r * Math.sin(a), c[1] + P[k][1] + (P[k + 1][1] - P[k][1]) * t, c[2] + r * Math.cos(a)]; }, renk, mat);
        },
        tup: function (yol, r, renk, mat, n, m) {
            return this.yuzey(m || 7, n || 16, function (u, v) {
                v = sik(v, 0, 1); var p = yol(v), a = yol(v + .004), b = yol(v - .004), t = birim([a[0] - b[0], a[1] - b[1], a[2] - b[2]]);
                var x = birim(capraz(t, Math.abs(t[2]) > .9 ? [0, 1, 0] : [0, 0, 1])), y = capraz(t, x), c = Math.cos(u * TAU) * r, s = Math.sin(u * TAU) * r;
                return [p[0] + x[0] * c + y[0] * s, p[1] + x[1] * c + y[1] * s, p[2] + x[2] * c + y[2] * s];
            }, renk, mat);
        },
        cubuk: function (a, b, r, renk, mat) { return this.tup(function (t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }, r, renk, mat, 1); },
        halka: function (c, R, r, renk, mat, dik, n) { return this.tup(function (t) { var a = t * TAU; return dik ? [c[0] + R * Math.cos(a), c[1] + R * Math.sin(a), c[2]] : [c[0] + R * Math.sin(a), c[1], c[2] + R * Math.cos(a)]; }, r, renk, mat, n || 22); },
        kutu: function (c, h, renk, mat) {
            var o = this;
            [[0, 1, 2], [1, 2, 0], [2, 0, 1]].forEach(function (e) { [-1, 1].forEach(function (y) {
                o.yuzey(1, 1, function (u, v) { var p = [0, 0, 0]; p[e[0]] = (u * 2 - 1) * h[e[0]]; p[e[1]] = (v * 2 - 1) * h[e[1]]; p[e[2]] = y * h[e[2]]; return [p[0] + c[0], p[1] + c[1], p[2] + c[2]]; }, renk, mat);
            }); });
            return o;
        },
        // Düz bir çizgiyi (outline) şişirip kabartma yapar. bicim: 0 yastık, 1 yontulmuş, 2 kurabiye
        kabar: function (P, m, k, bicim, renk, mat, zz) {
            var n = P.length; zz = zz || 0;
            return this.yuzey(bicim === 1 ? n : Math.max(n, 40), bicim === 1 ? 2 : 14, function (u, v) {
                var x = ((u % 1) + 1) % 1 * n, i = Math.floor(x) % n, t = x - Math.floor(x), q = P[(i + 1) % n], p = P[i], w = sik(v, 0, 1) * 2 - 1, a = Math.abs(w), f;
                if (bicim === 1) f = a; else if (bicim === 2) { a = a * a; f = Math.sqrt(1 - Math.pow(1 - Math.min(1, a * 7), 2)); } else { a = Math.pow(a, 1.5); f = Math.sqrt(1 - Math.pow(1 - a, 2.2)); }
                return [m[0] + (p[0] + (q[0] - p[0]) * t - m[0]) * (1 - a), m[1] + (p[1] + (q[1] - p[1]) * t - m[1]) * (1 - a), zz + (w < 0 ? -1 : 1) * k * f];
            }, renk, mat);
        }
    };

    var K = { altin: hex('#f29a14'), kirmizi: hex('#e0142f'), mavi: hex('#1667e8'), beyaz: [1, 1, 1], kar: [.95, .97, 1], pembe: hex('#ff2f7f'), koyu: hex('#1b1236'), turuncu: hex('#ff8a1c'), yesil: hex('#18a35c'), kahve: hex('#b4692e'), mor: hex('#7c3aed'), buz: hex('#bfe9ff'), odun: hex('#6b4128') };
    var METAL = [2, 0], CAM = [1, 0], MAT = [.12, 0], PARLAK = [.6, 0];
    function yildizCizgi(n, R, r) { var P = []; for (var i = 0; i < n * 2; i++) { var a = i * Math.PI / n, q = i % 2 ? r : R; P.push([Math.sin(a) * q, Math.cos(a) * q]); } return P; }
    function kalpCizgi() { var P = []; for (var i = 0; i < 56; i++) { var t = i / 56 * TAU, s = Math.sin(t); P.push([s * s * s, (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) / 16 + .1]); } return P; }
    function adamCizgi() {   // kapsüllerin birleşimi: baş, gövde, kollar, bacaklar
        var H = [[0, .5, 0, .5, .36], [0, .15, 0, -.3, .3], [0, .06, .62, .12, .17], [0, .06, -.62, .12, .17], [0, -.2, .34, -.76, .2], [0, -.2, -.34, -.76, .2]], P = [];
        function icinde(x, y) { return H.some(function (h) { var a = h[2] - h[0], b = h[3] - h[1], t = sik(((x - h[0]) * a + (y - h[1]) * b) / (a * a + b * b || 1), 0, 1); return Math.hypot(x - h[0] - a * t, y - h[1] - b * t) < h[4]; }); }
        for (var i = 0; i < 120; i++) { var q = i / 120 * TAU, r = 0; while (r < 1.3 && icinde(Math.sin(q) * r, Math.cos(q) * r)) r += .01; P.push([Math.sin(q) * r, Math.cos(q) * r]); }
        return P;
    }
    function kardanadam(o) {
        o.kure([0, -.5, 0], .56, K.kar, MAT, 22).kure([0, .28, 0], .4, K.kar, MAT, 22);
        o.torna([[0, .55], [.46, .55], [.46, .61], [.3, .62], [.29, 1.02], [0, 1.03]], K.koyu, PARLAK, 20).torna([[.305, .62], [.305, .74]], K.kirmizi, MAT, 20);
        o.torna([[.075, 0], [.05, .2], [0, .42]], K.turuncu, MAT, 8, [0, 0, 0]);
        // havuç burnu öne yatır
        var v = o.v, k = v.length - 14 * 9 * 7; for (var i = k; i < v.length; i += 14) { var y = v[i + 1], z = v[i + 2]; v[i + 1] = .27 - z; v[i + 2] = .36 + y; y = v[i + 4]; v[i + 4] = -v[i + 5]; v[i + 5] = y; }
        [[-.14, .38, .37], [.14, .38, .37], [0, -.3, .53], [0, -.5, .57], [0, -.7, .53]].forEach(function (p) { o.kure(p, .048, K.koyu, CAM, 8); });
        o.halka([0, -.02, 0], .37, .1, K.pembe, MAT).cubuk([.2, -.05, .36], [.27, -.5, .52], .085, K.pembe, MAT);
        o.cubuk([.45, -.35, 0], [.95, .12, .1], .03, K.odun, MAT).cubuk([-.45, -.35, 0], [-.95, .05, .1], .03, K.odun, MAT);
    }
    function hediye(o, a, b) {
        o.kutu([0, -.12, 0], [.7, .62, .7], a, PARLAK).kutu([0, .5, 0], [.77, .13, .77], a, PARLAK);
        o.kutu([0, .02, 0], [.16, .775, .782], b, METAL).kutu([0, .02, 0], [.782, .775, .16], b, METAL).kutu([0, .5, 0], [.17, .145, .79], b, METAL).kutu([0, .5, 0], [.79, .145, .17], b, METAL);
        [-1, 1].forEach(function (y) { o.tup(function (t) { var q = t * TAU, r = .34 * Math.sin(q / 2); return [y * (r * 1.25), .66 + Math.sin(q) * .2 + r * .55, .06 * Math.cos(q)]; }, .07, b, METAL, 18); });
        o.kure([0, .72, 0], .12, b, METAL, 10);
    }
    var SUS = {
        top_kirmizi: function (o) { o.kure([0, 0, 0], .92, K.kirmizi, [1, 0, 2], 30); kapak(o); },
        top_mavi: function (o) { o.kure([0, 0, 0], .92, K.mavi, [1, 0, 3], 30); kapak(o); },
        futbol: function (o) { o.kure([0, 0, 0], .92, K.beyaz, [.55, 0, 1], 30); kapak(o); },
        can: function (o) {
            o.torna([[0, .82], [.3, .78], [.46, .5], [.52, .1], [.62, -.3], [.9, -.62], [.93, -.72], [.8, -.72], [.55, -.3], [0, .3]], K.altin, METAL, 26).kure([0, -.72, 0], .2, K.altin, METAL, 12);
            [-1, 1].forEach(function (y) { o.kure([y * .33, .86, .12], [.32, .19, .13], K.kirmizi, PARLAK, 12); }); o.kure([0, .86, .16], .12, K.kirmizi, PARLAK, 10);
        },
        baston: function (o) { o.tup(function (t) { var L = 1.25, y = t * (L + 1.35); if (y < L) return [-.32, -.95 + y, 0]; var a = (y - L) / .42; return [-.32 + .42 - .42 * Math.cos(a), -.95 + L + .42 * Math.sin(a), 0]; }, .17, K.beyaz, [.9, 0, 4], 44, 12); },
        yildiz: function (o) { o.kabar(yildizCizgi(5, 1.05, .46), [0, 0], .34, 1, K.altin, [2, .1, 6]); },
        kalp: function (o) { o.kabar(kalpCizgi(), [0, .05], .42, 0, K.pembe, [1, .04]); },
        kar: function (o) {
            for (var i = 0; i < 6; i++) { var a = i * TAU / 6, s = Math.sin(a), c = Math.cos(a), g = function (r, y) { return [s * r + c * y, c * r - s * y, 0]; }; o.cubuk([0, 0, 0], g(1, 0), .07, K.buz, [1, .3]); [[.42, .3], [.68, .22]].forEach(function (d) { o.cubuk(g(d[0], 0), g(d[0] + d[1], d[1]), .055, K.buz, [1, .3]).cubuk(g(d[0], 0), g(d[0] + d[1], -d[1]), .055, K.buz, [1, .3]); }); o.kure(g(1, 0), .09, K.beyaz, [1, .4], 8); }
            o.kure([0, 0, 0], .17, K.beyaz, [1, .4], 12);
        },
        corap: function (o) {
            o.kabar([[-.3, .7], [.3, .7], [.31, .1], [.33, -.25], [.6, -.36], [.82, -.55], [.8, -.8], [.55, -.93], [.1, -.95], [-.2, -.88], [-.34, -.62], [-.32, -.1]], [.02, -.52], .27, 0, function (u, v) { return K.kirmizi; }, MAT);
            o.kure([.62, -.7, 0], [.25, .25, .24], K.yesil, MAT, 14).kure([-.12, -.72, 0], [.24, .24, .25], K.yesil, MAT, 14).torna([[0, .56], [.4, .58], [.44, .72], [.4, .88], [0, .9]], K.kar, MAT, 18);
        },
        kardanadam: kardanadam,
        kurabiye: function (o) {
            o.kabar(adamCizgi(), [0, 0], .15, 2, K.kahve, [.25, 0]);
            var z = .17, B = [.25, 0]; [[-.13, .58], [.13, .58]].forEach(function (p) { o.kure([p[0], p[1], z], .05, K.koyu, CAM, 8); });
            o.tup(function (t) { var a = -.9 + t * 1.8; return [Math.sin(a) * .19, .56 - Math.cos(a) * .19, z]; }, .025, K.beyaz, B, 10, 5);
            [[0, .08, K.kirmizi], [0, -.14, K.yesil], [0, -.36, K.kirmizi]].forEach(function (p) { o.kure([p[0], p[1], z], .065, p[2], CAM, 10); });
            [[.5, .1, 0], [-.5, .1, 0], [.29, -.66, 1], [-.29, -.66, 1]].forEach(function (p) { o.tup(function (t) { var q = (t - .5) * .28, w = Math.sin(t * 15) * .035; return p[2] ? [p[0] + q, p[1] + w, z] : [p[0] + w, p[1] + q, z]; }, .024, K.beyaz, B, 14, 5); });
        },
        hediye: function (o) { hediye(o, K.mor, K.altin); }
    };
    function kapak(o) { o.torna([[0, 1.08], [.2, 1.08], [.22, .86]], K.altin, METAL, 14); }

    // Uzaktaki sahne: kulübeler, çamlar, ray
    function kulube(o, x, z, yon, s, duvar) {
        o.yer(x, tepeBicim(Math.hypot(x, z), Math.atan2(x, z)) - .05, z, s, yon);
        o.kutu([0, .5, 0], [.9, .55, .7], duvar, [.05, 0, 5]);
        [-1, 1].forEach(function (y) {
            o.yuzey(1, 1, function (u, v) { return [y * v * 1.12, 1.78 - v * .92, (u * 2 - 1) * .92]; }, K.kar, [.1, 0]);
            o.yuzey(1, 1, function (u, v) { return [y * v * 1.08, 1.66 - v * .88, (u * 2 - 1) * .9]; }, K.odun, [.05, 0]);
            o.yuzey(1, 1, function (u, v) { return [(u * 2 - 1) * .9 * (1 - v), 1.05 + v * .68, y * .7]; }, duvar, [.05, 0, 5]);
            o.kutu([y * .47, .62, .71], [.19, .21, .02], hex('#ffcf6b'), [0, 1]).kutu([y * .47, .62, .725], [.02, .21, .015], K.odun, MAT).kutu([y * .47, .62, .725], [.19, .02, .015], K.odun, MAT).kutu([y * .47, .39, .76], [.24, .035, .07], K.kar, MAT);
            o.kutu([y * .91, .62, .1], [.02, .2, .22], hex('#ffcf6b'), [0, 1]);
        });
        o.kutu([0, .4, .71], [.17, .42, .03], hex('#8a2435'), MAT).halka([0, .6, .76], .1, .035, K.yesil, MAT, true, 12).kutu([.5, 1.65, -.2], [.13, .35, .13], hex('#7b4a3c'), MAT).kutu([.5, 2.02, -.2], [.16, .05, .16], K.kar, MAT);
        o.kure([0, 1.25, .72], .1, hex('#ffcf6b'), [0, 1], 10);
        o.T = null;
    }
    function cam(o, x, z, s, r) {
        var y = tepeBicim(Math.hypot(x, z), Math.atan2(x, z)) - .08, f = r() * 9, yesil = [hex('#123f3a'), hex('#0f4a37'), hex('#1b3d52')][Math.floor(r() * 3)]; o.yer(x, y, z, s);
        o.torna([[.09, 0], [.08, .5]], K.odun, MAT, 5);
        for (var k = 0; k < 4; k++) (function (k) {
            var a = .35 + k * .52, R = .78 - k * .17, h = .86;
            o.yuzey(14, 4, function (u, v) { var q = u * TAU, w = 1 + .13 * Math.sin(q * 5 + f + k * 2) * (1 - v), rr = R * (1 - v) * w; return [Math.sin(q) * rr, a + v * h - .06 * Math.cos(q * 5 + f + k * 2) * (1 - v), Math.cos(q) * rr]; }, function (u, v) { var q = v < .1 ? .05 : v < .5 ? .28 + .3 * Math.sin(u * 47 + k) : .95; return yesil.map(function (c) { return c + (.9 - c) * sik(q, 0, 1); }); }, MAT);
        })(k);
        o.T = null;
    }
    function geyik(o, x, burun) {
        var c = hex('#a8693c'); o.kure([x, 0, 0], [.26, .14, .12], c, MAT, 10).cubuk([x + .2, .05, 0], [x + .34, .3, 0], .06, c, MAT).kure([x + .4, .34, 0], [.13, .08, .07], c, MAT, 8).kure([x + .53, .33, 0], .035, burun ? K.kirmizi : K.koyu, [.5, burun ? 1 : 0], 6);
        [[.17, .3], [.13, .18], [-.17, -.05], [-.2, -.34]].forEach(function (b, i) { o.cubuk([x + b[0], -.06, i % 2 ? .06 : -.06], [x + b[1], -.34, i % 2 ? .06 : -.06], .025, c, MAT); });
        [-1, 1].forEach(function (y) { o.cubuk([x + .36, .4, .03 * y], [x + .3, .62, .13 * y], .014, hex('#e8c79a'), MAT).cubuk([x + .33, .5, .08 * y], [x + .42, .6, .13 * y], .012, hex('#e8c79a'), MAT); });
    }

    // ------------------------------------------------------------ gölgelendiriciler
    var BAS = '#version 300 es\nprecision highp float;\n';
    var ORTAK = 'uniform mat4 u_vp; uniform vec3 u_goz; uniform float u_t;\nconst vec3 AY=vec3(.52,.42,-.744); const vec3 AYD=vec3(-.1,.147,-.984); const vec3 SIS=vec3(.235,.2,.475);\n' +
        'vec3 ton(vec3 x){ x=clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); return pow(x,vec3(.4545)); }\n' +
        'float h1(vec2 p){ p=fract(p*vec2(.1031,.1103)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.13); }\n' +
        'float gur(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y); }\n';
    var S_ORGU_V = BAS + ORTAK + 'layout(location=0) in vec3 a_p; layout(location=1) in vec3 a_n; layout(location=2) in vec3 a_c; layout(location=3) in vec3 a_m; layout(location=4) in vec2 a_u; uniform mat4 u_m;\n' +
        'out vec3 v_p,v_n,v_c,v_o; flat out vec3 v_m; out vec2 v_u;\nvoid main(){ vec4 w=u_m*vec4(a_p,1.); v_p=w.xyz; v_n=mat3(u_m)*a_n; v_c=pow(a_c,vec3(2.2)); v_m=a_m; v_u=a_u; v_o=a_p; gl_Position=u_vp*w; }';
    var S_ORGU_F = BAS + ORTAK + 'in vec3 v_p,v_n,v_c,v_o; flat in vec3 v_m; in vec2 v_u; uniform float u_yan; uniform vec3 u_isi; uniform vec3 u_yuz[32]; out vec4 renk;\n' +
        'vec3 cevre(vec3 r,float p){ vec3 c=mix(vec3(.34,.36,.62),vec3(.05,.05,.17),smoothstep(-.25,.2,r.y));\n' +
        ' c+=vec3(3.2,2.7,2.1)*smoothstep(.93-.1*p,.975,dot(r,normalize(vec3(u_goz.x*.8-u_goz.z*.45,u_goz.y+4.5,u_goz.z*.8+u_goz.x*.45))));\n' +
        ' vec2 q=vec2(atan(r.x,r.z)*3.2,r.y*5.); vec2 i=floor(q); float k=h1(i+7.); c+=(.5+.5*cos(6.28*(k+vec3(0.,.33,.67))))*smoothstep(.34,.1,length(fract(q)-.5))*(.25+u_yan)*step(.35,k); return c; }\n' +
        'void main(){ vec3 n=normalize(v_n), v=normalize(u_goz-v_p), a=v_c; float par=v_m.x, des=v_m.z, metal=step(1.5,par), isima=v_m.y; par=min(par,1.); float uz=length(u_goz-v_p);\n' +
        ' if(des>5.5&&des<6.5) n=normalize(cross(dFdx(v_p),dFdy(v_p)));\n if(dot(n,v)<0.) n=-n;\n vec3 o=normalize(v_o);\n' +
        ' if(des>.5&&des<1.5){ float b=0.,s=0.; int bi=0; for(int i=0;i<32;i++){ float d=dot(o,u_yuz[i])*(i<12?1.:.984); if(d>b){s=b;b=d;bi=i;} else s=max(s,d);} a=bi<12?vec3(.012,.008,.03):vec3(.9); a*=mix(.12,1.,smoothstep(.004,.014,b-s)); }\n' +
        ' else if(des>1.5&&des<2.5){ float y=v_o.y+.07*sin(atan(o.x,o.z)*8.); float b=smoothstep(.02,.0,abs(y)-.17); a=mix(a,vec3(1.,.78,.4),b); float p=smoothstep(.05,.03,length(vec2(fract(atan(o.x,o.z)*8./6.283)-.5,(v_o.y)*1.9)*.55)); a=mix(a,vec3(.75,.01,.04),p*b); }\n' +
        ' else if(des>2.5&&des<3.5){ vec2 q=vec2(atan(o.x,o.z)/6.283*10.,v_o.y*3.4); q.x+=.5*mod(floor(q.y),2.); float s=smoothstep(.2,.15,length(fract(q)-.5)); a=mix(a,vec3(.95),s*step(abs(v_o.y),.62)); }\n' +
        ' else if(des>3.5&&des<4.5){ float s=fract(v_u.y*7.+v_u.x); a=mix(vec3(.9),vec3(.75,.005,.03),smoothstep(.0,.05,s)*smoothstep(.55,.5,s)); }\n' +
        ' else if(des>4.5&&des<5.5){ float s=fract(v_o.y*4.5+fract(v_p.y)*0.); a*=.55+.6*sin(3.14*fract(v_u.y*6.)); }\n' +
        ' float yakin=exp(-dot(v_p.xz,v_p.xz)*.03); vec3 isik; float nv=max(dot(n,v),0.);\n' +
        ' if(des>8.5){ float r=length(v_p.xz); vec2 g=vec2(gur(v_p.xz*2.3)-gur(v_p.xz*2.3+vec2(.12,0.)),gur(v_p.xz*2.3)-gur(v_p.xz*2.3+vec2(0.,.12))); n=normalize(n+vec3(g.x,0.,g.y)*1.5); a=vec3(.78,.84,1.);\n' +
        '  isik=vec3(.32,.4,.78)*max(dot(n,AY),0.)*1.3+vec3(.13,.14,.33); float go=smoothstep(.1,1.75,r); isik*=.22+.78*go; isik+=u_isi*vec3(1.2,.95,.75)*u_yan*(1.9*exp(-r*r*.24)*(.35+.65*go)+.12*exp(-r*.35)); isik+=vec3(.9,.6,.4)*.18*exp(-r*r*.12)*go;\n' +
        '  float raylar=smoothstep(.17,.1,abs(r-1.66)); isik*=1.-.35*raylar; float k=h1(floor(v_p.xz*70.)); isik+=vec3(1.4)*step(.9965,k)*pow(.5+.5*sin(k*900.+u_t*2.+u_goz.x*4.),8.)*exp(-uz*.09); }\n' +
        ' else { isik=vec3(.5,.58,1.)*max(dot(n,AY),0.)*.9+mix(vec3(.25,.27,.5),vec3(.17,.18,.42),n.y*.5+.5)*.8; isik+=vec3(1.,.87,.72)*(.25+.75*nv)*1.15*yakin; isik+=u_isi*u_yan*.35*yakin; }\n' +
        ' vec3 c=a*isik*(1.-metal*.72); if(par>.15){ vec3 r=reflect(-v,n); float f=mix(.05+.13*par,1.,pow(1.-nv,5.)); vec3 e=cevre(r,1.-par); c+=mix(e*f*par,e*a*1.7+a*.12,metal); }\n' +
        ' c+=a*isima*1.6; c=ton(c); float s=1.-exp(-pow(max(uz-9.,0.)*.052,1.5)); renk=vec4(mix(c,SIS,s*(1.-.6*step(.95,isima))),1.); }';
    var S_IGNE_V = BAS + ORTAK + 'layout(location=0) in vec2 a_k; layout(location=1) in vec3 a_p; layout(location=2) in vec3 a_d; layout(location=3) in vec4 a_e; layout(location=4) in vec4 a_l;\n' +
        'uniform vec3 u_r[5]; uniform float u_kar,u_gen,u_buyu,u_sars,u_yan,u_cephe,u_g[5]; out vec3 v_c;\n' +
        'void main(){ float h=a_p.y/3.3, g=clamp(u_buyu*1.6-h*.6,0.,1.); g=g>=1.?1.:1.-pow(2.,-8.*g)*cos(g*8.); vec3 p=a_p; float r=length(p.xz); p.xz*=g; p.y*=mix(g,1.,.25*g);\n' +
        ' float f=a_e.y*6.28; p.x+=(sin(u_t*.9+p.y*1.4+a_p.z*2.)*.012+sin(u_t*34.+a_p.y*9.)*.05*u_sars)*r; p.z+=cos(u_t*.75+p.y*1.7+a_p.x*2.)*.01*r; p.y+=(sin(u_t*1.1+a_p.x*3.+a_p.z*2.)*.008+sin(u_t*29.+a_p.x*8.)*.04*u_sars)*r;\n' +
        ' vec3 d=a_d*g*(1.+u_kar*.12), v=normalize(u_goz-p); vec3 w=p+d*a_k.y+normalize(cross(a_d,v))*a_k.x*u_gen*g*(1.+u_kar*.35*a_e.z);\n' +
        ' float ao=a_e.x; vec3 c=mix(u_r[0],u_r[1],smoothstep(0.,.45,ao)); c=mix(c,u_r[2],smoothstep(.3,.8,ao+a_e.y*.25-.12)); c=mix(c,u_r[3],smoothstep(.62,1.05,ao+a_e.y*.4-.2)); c=mix(c,u_r[4],a_k.y*ao*(.06+.5*step(.86,a_e.y)));\n' +
        ' c=mix(c,vec3(.93,.96,1.),clamp(a_e.z*u_kar*1.25,0.,1.));\n' +
        ' vec3 n=normalize(normalize(vec3(a_p.x,r*.45+.02,a_p.z))+normalize(a_d)*.75); vec3 o=normalize(vec3(u_goz.x,1.6,u_goz.z));\n' +
        ' vec3 s=vec3(.55,.68,.95)*(max(dot(n,AY),0.)*1.+pow(max(1.-abs(dot(n,v)),0.),3.)*.35)+vec3(.2,.23,.42)*(.6+.4*n.y)+vec3(1.,.9,.74)*max(dot(n,o),0.)*.85;\n' +
        ' float ac=u_yan*smoothstep(0.,.12,u_cephe-h); vec3 l=pow(a_l.rgb,vec3(1.5))*u_g[int(a_l.a*4.+.5)]*ac; v_c=ton(c*s*(.08+1.*ao*ao)+l*(c*2.6+.13)*(.35+.65*ao)); gl_Position=u_vp*vec4(w,1.); }';
    var S_IGNE_F = BAS + 'in vec3 v_c; out vec4 renk; void main(){ renk=vec4(v_c,1.); }';
    var S_NOKTA_V = BAS + ORTAK + 'layout(location=0) in vec3 a_p; layout(location=1) in vec4 a_c; layout(location=2) in vec2 a_b; uniform float u_px,u_enb,u_yan,u_cephe,u_g[5],u_ampul,u_buyu; out vec4 v_c; out float v_k;\n' +
        'void main(){ vec3 p=a_p; float s=1.; v_k=0.; if(u_ampul>.5){ int g=int(a_b.y+.5); float a=u_yan*smoothstep(0.,.05,u_cephe-p.y/3.3); s=mix(.1,.45+.75*u_g[g],a)*step(.98,u_buyu); v_k=1.; } vec4 q=u_vp*vec4(p,1.); gl_Position=q; gl_PointSize=min(u_enb,a_b.x*u_px/q.w)*(u_ampul>.5?mix(.6,1.,min(s,1.)):1.); v_c=vec4(a_c.rgb,a_c.a*s); }';
    var S_NOKTA_F = BAS + 'in vec4 v_c; in float v_k; out vec4 renk; void main(){ float d=length(gl_PointCoord-.5)*2.; if(d>1.) discard; float k=1.-d; float h=k*k*k*.55+exp(-d*d*9.)*.35; float c=smoothstep(.2,.1,d); vec3 r=v_c.rgb*h*v_c.a+(v_k>.5?mix(v_c.rgb,vec3(1.),.72)*c*min(1.,v_c.a+.12):mix(v_c.rgb,vec3(1.),.5)*exp(-d*d*50.)*v_c.a*.7); renk=vec4(r,1.); }';
    var S_KAR_V = BAS + ORTAK + 'layout(location=0) in vec4 a_r; uniform float u_px,u_sars; out float v_a;\n' +
        'void main(){ float hiz=.035+.05*a_r.w; vec3 p=vec3(a_r.x-.5,fract(a_r.y-u_t*hiz),a_r.z-.5)*vec3(15.,6.5,15.); p.x+=sin(u_t*.7+a_r.w*40.)*.22; p.z+=cos(u_t*.55+a_r.w*70.)*.22; vec4 q=u_vp*vec4(p,1.); gl_Position=q; gl_PointSize=clamp((.028+.04*a_r.w)*u_px/q.w,1.,26.); v_a=smoothstep(.6,2.2,q.w)*smoothstep(6.5,5.6,p.y)*(.35+.6*a_r.w); }';
    var S_KAR_F = BAS + 'in float v_a; out vec4 renk; void main(){ float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,.25,d)*v_a; renk=vec4(vec3(.93,.96,1.)*a,1.); }';
    var S_GOK_V = '#version 300 es\nprecision highp float; layout(location=0) in vec2 a_p; uniform vec3 u_x,u_y,u_z; out vec3 v_d; void main(){ v_d=u_x*a_p.x+u_y*a_p.y+u_z; gl_Position=vec4(a_p,1.,1.); }';
    var S_GOK_F = BAS + ORTAK + 'in vec3 v_d; uniform float u_kuzey; out vec4 renk;\n' +
        'float dag(float a,float f,float b){ vec2 p=vec2(cos(a),sin(a))*f; return abs(gur(p+b)-.5)*1.1+abs(gur(p*2.3+b)-.5)*.5+gur(p*7.+b)*.14; }\n' +
        'void main(){ vec3 d=normalize(v_d); float e=d.y, az=atan(d.x,d.z); vec3 c=mix(vec3(.29,.225,.55),vec3(.036,.034,.135),pow(clamp(e*1.9+.02,0.,1.),.55)); c+=vec3(.42,.1,.3)*exp(-abs(e-.03)*8.)*.38;\n' +
        ' vec3 q=d*46.; vec3 i=floor(q); float k=h1(i.xy+i.z*17.3); vec3 m=vec3(k,fract(k*17.),fract(k*53.))*.6+.2; float y=smoothstep(.13,.0,length(q-i-m))*step(.8,k)*(.55+.45*sin(u_t*(1.+k*3.)+k*90.)); c+=vec3(.95,.95,1.)*y*smoothstep(.02,.1,e);\n' +
        ' float ay=dot(d,AYD); c+=vec3(.55,.55,.95)*(pow(max(ay,0.),900.)*.6+pow(max(ay,0.),60.)*.2); float dk=smoothstep(.99935,.99952,ay); c=mix(c,vec3(1.,.965,.86)*(.84+.18*gur(d.xy*70.)),dk);\n' +
        ' if(u_kuzey>.01&&e>.04){ vec2 p=d.xz/(e+.42)*2.4; float t=u_t*.05; float w=gur(p*1.3+t)*1.6; float b1=pow(1.-abs(sin(p.x*1.7+p.y*1.1+w*2.2+t*3.)),3.), b2=pow(1.-abs(sin(p.y*2.1-p.x*.8+w*2.6-t*2.)),4.); float is=.65+.35*gur(vec2(az*26.,t*9.)); vec3 r=mix(vec3(.1,.95,.55),vec3(.45,.3,1.),smoothstep(.12,.62,e)); c+=(r*b1+mix(r,vec3(.1,.75,1.),.6)*b2*.7)*is*smoothstep(.05,.15,e)*smoothstep(1.,.45,e)*.7*u_kuzey; }\n' +
        ' float h2=dag(az,3.1,4.)*.2+.035, h3=dag(az,4.3,21.)*.12+.005; if(e<h2){ float s=smoothstep(.04,.12,e+gur(vec2(az*30.,e*40.))*.05); float g=dag(az+.02,3.1,4.)-dag(az-.02,3.1,4.); c=mix(vec3(.2,.17,.42),mix(vec3(.33,.31,.64),vec3(.6,.63,.93),smoothstep(-.07,.07,g)),s*.8); c=mix(SIS,c,smoothstep(-.02,.16,e)); }\n' +
        ' if(e<h3){ c=mix(vec3(.13,.115,.31),SIS,smoothstep(.09,-.01,e)); } renk=vec4(c+(h1(gl_FragCoord.xy)-.5)*.012,1.); }';

    // ------------------------------------------------------------ sahne
    window.Yilbasi3B = function (kap, A) {
        var tuval = document.createElement('canvas'), gl;
        try { gl = tuval.getContext('webgl2', { antialias: true, alpha: false, powerPreference: 'high-performance' }); } catch (e) { gl = null; }
        if (!gl) return null;
        var kaba = matchMedia('(pointer: coarse)').matches, sakin = !!A.sakin, S = zar(2027);
        tuval.className = 'ya-3tuval'; tuval.setAttribute('role', 'img'); tuval.setAttribute('aria-label', 'Üç boyutlu yılbaşı ağacı. Döndürmek için sürükle.');
        kap.insertBefore(tuval, kap.firstChild);
        var etiketler = document.createElement('div'); etiketler.className = 'ya-3adlar'; etiketler.setAttribute('aria-hidden', 'true'); kap.appendChild(etiketler);

        function prog(v, f) {
            var p = gl.createProgram(); [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(s)); gl.attachShader(p, s); });
            gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw new Error(gl.getProgramInfoLog(p));
            var u = {}; return { p: p, u: function (ad) { return ad in u ? u[ad] : (u[ad] = gl.getUniformLocation(p, ad)); } };
        }
        function tampon(veri, tur, kullanim) { var b = gl.createBuffer(); gl.bindBuffer(tur || gl.ARRAY_BUFFER, b); gl.bufferData(tur || gl.ARRAY_BUFFER, veri, kullanim || gl.STATIC_DRAW); return b; }
        function alan(no, n, tur, norm, adim, kay, bol) { gl.enableVertexAttribArray(no); gl.vertexAttribPointer(no, n, tur, norm, adim, kay); if (bol) gl.vertexAttribDivisor(no, bol); }
        function yukle(o) {
            var vao = gl.createVertexArray(); gl.bindVertexArray(vao); tampon(new Float32Array(o.v)); [[3, 0], [3, 12], [3, 24], [3, 36], [2, 48]].forEach(function (a, i) { alan(i, a[0], gl.FLOAT, false, 56, a[1]); });
            tampon(new Uint32Array(o.i), gl.ELEMENT_ARRAY_BUFFER); gl.bindVertexArray(null); return { vao: vao, n: o.i.length };
        }
        var P;
        try { P = { orgu: prog(S_ORGU_V, S_ORGU_F), igne: prog(S_IGNE_V, S_IGNE_F), nokta: prog(S_NOKTA_V, S_NOKTA_F), kar: prog(S_KAR_V, S_KAR_F), gok: prog(S_GOK_V, S_GOK_F) }; }
        catch (e) { if (window.console) console.warn('3D ağaç açılamadı:', e.message); tuval.remove(); etiketler.remove(); return null; }

        // --- ampuller: ağacı saran ışık teli
        var ampul = [], telYol = [];
        (function () {
            var tur = 8.5, N = 1400, biriken = 0, once = null;
            for (var i = 0; i <= N; i++) {
                var t = i / N, y = 2.98 - Math.pow(t, .82) * 2.5, a = t * tur * TAU, r = dis(y + .06) * .97 + .015, p = [Math.sin(a) * r, y - .03 * Math.abs(Math.sin(a * 4)), Math.cos(a) * r];
                if (once) biriken += Math.hypot(p[0] - once[0], p[1] - once[1], p[2] - once[2]); once = p; telYol.push(p);
                if (biriken > .2) { biriken = 0; ampul.push([p[0] * 1.02, p[1] - .02, p[2] * 1.02, ampul.length % 5]); }
            }
        })();

        // --- iğneler
        var IGNE = kaba ? 52000 : 88000, igneVao = gl.createVertexArray();
        (function () {
            var F = [], kat = 31, k, b, toplam = 0;
            for (k = 0; k < kat; k++) {
                var t = k / (kat - 1), y0 = ALT + .06 + t * (UST - ALT - .1), n = Math.round(7 + 12 * (1 - t)), fark = k % 3 === 0 ? 1.03 : k % 3 === 1 ? .93 : .98;
                for (b = 0; b < n; b++) { var L = dis(y0) * fark * (.9 + S() * .15), a = b / n * TAU + k * ALTIN_ACI + (S() - .5) * .2; F.push([y0 + (S() - .5) * .07, L, a, t]); toplam += L * (.55 + L); }
            }
            var buf = new ArrayBuffer(IGNE * 32), f = new Float32Array(buf), u8 = new Uint8Array(buf), sira = new Uint32Array(IGNE), i, j; for (i = 0; i < IGNE; i++) sira[i] = i;
            for (i = IGNE - 1; i > 0; i--) { j = Math.floor(S() * (i + 1)); k = sira[i]; sira[i] = sira[j]; sira[j] = k; }
            var no = 0;
            F.forEach(function (d, di) {
                var y0 = d[0], L = d[1], a = d[2], adet = di === F.length - 1 ? IGNE - no : Math.round(IGNE * L * (.55 + L) / toplam), ca = Math.cos(a), sa = Math.sin(a), yan = Math.max(3, Math.round(L * 9));
                for (var q = 0; q < adet && no < IGNE; q++) {
                    // dal boyunca s, yandaki ince dal boyunca w
                    var s = .1 + .9 * Math.pow(S(), .62), taraf = 0, w = 0;
                    if (S() < .8) { s = (Math.floor(S() * yan) + .5) / yan * .86 + .12; taraf = S() < .5 ? -1 : 1; w = S() * (.1 + .34 * L * (1.02 - s)); }
                    var r = L * s + w * .72, x = taraf * w * .78, y = y0 + L * ((.02 + .5 * d[3]) * s - (.34 + .2 * d[3]) * s * s + .16 * s * s * s) - w * .12 + (S() - .5) * .012;
                    var ek = birim([taraf * .75, -.05, .8]), e = birim([S() - .5, S() - .42, S() - .5]), dx = ek[0] * .75 + e[0], dy = ek[1] + e[1] * .95 + .12, dr = ek[2] * .75 + e[2], b1 = (.055 + S() * .05) * (.75 + .25 * L), u = b1 / Math.hypot(dx, dy, dr);
                    var X = sa * r + ca * x, Z = ca * r - sa * x, dX = (sa * dr + ca * dx) * u, dZ = (ca * dr - sa * dx) * u, dY = dy * u, o = sira[no++] * 8, R = Math.hypot(X, Z), oran = R / dis(y + .1);
                    f[o] = X; f[o + 1] = y; f[o + 2] = Z; f[o + 3] = dX; f[o + 4] = dY; f[o + 5] = dZ;
                    var ao = sik(yum(.38, 1.02, oran) * .95 + (dY > 0 ? .08 : -.12) + (S() - .5) * .12, .02, 1), B = o * 4 + 24;
                    u8[B] = ao * 255; u8[B + 1] = S() * 255; u8[B + 2] = dY > -.01 && oran > .5 ? (.35 + .65 * S()) * yum(.5, .95, oran) * 255 : 0; u8[B + 3] = 0;
                    // yakındaki ampullerin rengi iğneye işlenir
                    var c0 = 0, c1 = 0, c2 = 0, enk = 0, gr = 0;
                    for (var m = 0; m < ampul.length; m++) { var A1 = ampul[m], my = A1[1] - y; if (my > .3 || my < -.3) continue; var mx = A1[0] - X - dX, mz = A1[2] - Z - dZ, uz = mx * mx + my * my + mz * mz; if (uz > .09) continue; var g = Math.pow(1 - uz / .09, 2) / (1 + uz * 90), rn = ISIK[A1[3]]; c0 += rn[0] * g; c1 += rn[1] * g; c2 += rn[2] * g; if (g > enk) { enk = g; gr = A1[3]; } }
                    u8[B + 4] = Math.min(255, c0 * 330); u8[B + 5] = Math.min(255, c1 * 330); u8[B + 6] = Math.min(255, c2 * 330); u8[B + 7] = Math.round(gr / 4 * 255);
                }
            });
            gl.bindVertexArray(igneVao); tampon(new Float32Array([-1, 0, 1, 0, 0, 1])); alan(0, 2, gl.FLOAT, false, 0, 0);
            tampon(buf); alan(1, 3, gl.FLOAT, false, 32, 0, 1); alan(2, 3, gl.FLOAT, false, 32, 12, 1); alan(3, 4, gl.UNSIGNED_BYTE, true, 32, 24, 1); alan(4, 4, gl.UNSIGNED_BYTE, true, 32, 28, 1); gl.bindVertexArray(null);
        })();

        // --- sabit sahne
        var O = {}, isikli = [];
        (function () {
            var o = new Orgu();
            o.yuzey(72, 46, function (u, v) { var r = Math.pow(v, 1.9) * 48, a = u * TAU; return [Math.sin(a) * r, tepeBicim(r, a), Math.cos(a) * r]; }, K.kar, [0, 0, 9]);
            var ev = [[-3.6, -11.5, .35, 1.5, '#8a5230'], [5.4, -13, -.45, 1.7, '#7a4630'], [13, 2.5, -1.5, 1.7, '#8a5230'], [7.5, 11.5, -2.5, 1.5, '#6f4a3a'], [-6.5, 12, 2.6, 1.7, '#8a5230'], [-13, 1.5, 1.5, 1.6, '#7a4630']];
            ev.forEach(function (e) { kulube(o, e[0], e[1], e[2], e[3], hex(e[4])); isikli.push([e[0], e[1], e[2], e[3]]); });
            var r = zar(11), n = 0, dene = 0;
            while (n < (kaba ? 58 : 84) && dene++ < 900) { var a = r() * TAU, R = 10.8 + r() * 11.5, x = Math.sin(a) * R, z = Math.cos(a) * R; if (ev.some(function (e) { var m = Math.hypot(e[0], e[1]), yan = Math.abs(x * e[1] - z * e[0]) / m; return Math.hypot(x - e[0], z - e[1]) < 2.6 || (yan < 1.6 && R < m && x * e[0] + z * e[1] > 0); })) continue; cam(o, x, z, .62 + r() * .75, r); n++; }
            O.uzak = yukle(o);
            // gövde, iç karanlık, ışık teli, ray
            o = new Orgu();
            o.torna([[.17, -.02], [.12, .12], [.1, .5], [.05, 1.6], [.01, 3.1]], K.odun, MAT, 12); O.govde = yukle(o);
            Object.keys(TEMA).forEach(function (k) { o = new Orgu(); o.torna([[0, .5], [.62, .52], [.5, 1], [.33, 1.7], [.16, 2.4], [.02, 2.95]], hex(TEMA[k][0]).map(function (c, i) { return c * .5 + hex(TEMA[k][1])[i] * .3; }), [0, 0], 24); O['ic_' + k] = yukle(o); });
            o = new Orgu(); [1.58, 1.74].forEach(function (R) { o.halka([0, .05, 0], R, .013, hex('#e3b04b'), METAL, false, 110); });
            for (var i = 0; i < 72; i++) { o.yer(0, 0, 0, 1, i / 72 * TAU); o.kutu([0, .022, 1.66], [.022, .014, .13], K.odun, MAT); } o.T = null; O.ray = yukle(o);
            o = new Orgu(); o.tup(function (t) { var x = sik(t, 0, 1) * (telYol.length - 1), k = Math.min(telYol.length - 2, Math.floor(x)), f = x - k, p = telYol[k], q = telYol[k + 1]; return [p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, p[2] + (q[2] - p[2]) * f]; }, .0035, [.02, .12, .07], [0, 0], 620, 3); O.tel = yukle(o);
            // tren: burun +x yönünde
            o = new Orgu(); o.kutu([0, .1, 0], [.2, .035, .085], K.koyu, PARLAK).yer(.05, .2, 0, 1, 0, -Math.PI / 2).torna([[0, -.13], [.075, -.13], [.075, .13], [.05, .15], [0, .15]], K.kirmizi, CAM, 16).yer(0, 0, 0);
            o.kutu([-.12, .22, 0], [.075, .11, .085], K.kirmizi, PARLAK).kutu([-.12, .35, 0], [.095, .014, .1], K.altin, METAL).kutu([-.12, .26, 0], [.045, .04, .088], hex('#ffcf6b'), [0, .8]).torna([[.02, 0], [.022, .09], [.035, .13], [0, .13]], K.koyu, PARLAK, 10, [.13, .26, 0]).kure([.03, .29, 0], .028, K.altin, METAL, 10).kure([.21, .2, 0], .024, hex('#fff2b0'), [0, 1], 8);
            teker(o, [-.13, 0, .13]); O.lok = yukle(o);
            [[K.yesil, K.kirmizi, K.altin], [K.mavi, K.pembe, K.beyaz], [K.mor, K.altin, K.kirmizi]].forEach(function (c, i) {
                o = new Orgu(); o.kutu([0, .12, 0], [.15, .05, .085], c[0], PARLAK).kutu([0, .17, 0], [.157, .012, .092], K.altin, METAL); teker(o, [-.09, .09]);
                o.yer(-.065, .235, 0, .075, .2); hediye(o, c[1], c[2]); o.yer(.075, .225, .01, .06, .7); hediye(o, c[2], c[1]); o.T = null; O['vagon' + i] = yukle(o);
            });
            function teker(o, X) { X.forEach(function (x) { [-1, 1].forEach(function (y) { o.halka([x, .065, y * .085], .035, .012, K.altin, METAL, true, 12); }); }); }
            // kızak ve geyikler
            o = new Orgu(); o.kabar([[-.5, .28], [-.42, -.02], [-.2, -.16], [.25, -.16], [.42, .02], [.5, .3], [.36, .2], [.2, .06], [-.1, .06], [-.3, .16]], [0, -.05], .17, 2, K.kirmizi, PARLAK);
            [-1, 1].forEach(function (y) { o.tup(function (t) { return [-.55 + t * 1.15, -.28 + Math.pow(Math.max(0, t - .75) * 4, 2) * .2, y * .14]; }, .016, K.altin, METAL, 10, 5); });
            o.kure([.02, .2, 0], [.17, .2, .15], K.kirmizi, MAT, 12).kure([.05, .46, 0], .1, hex('#ffd3b6'), MAT, 10).kure([.09, .39, 0], [.09, .11, .1], K.kar, MAT, 10).torna([[.11, 0], [.06, .13], [0, .24]], K.kirmizi, MAT, 10, [.02, .52, 0]).kure([.02, .77, 0], .035, K.kar, MAT, 8).kure([-.28, .22, 0], [.19, .24, .17], K.odun, MAT, 12);
            geyik(o, .95); geyik(o, 1.75); geyik(o, 2.55, true); o.cubuk([.35, .1, 0], [2.7, .12, 0], .01, K.altin, METAL); O.kizak = yukle(o);
            Object.keys(SUS).forEach(function (k) {
                o = new Orgu(); SUS[k](o); O['tepe_' + k] = yukle(o);
                if (k !== 'baston') o.halka([0, k === 'hediye' ? .98 : 1.1, 0], .09, .025, K.altin, METAL, true, 12); o.cubuk([0, 1.15, 0], [0, 1.6, 0], .012, K.altin, METAL); O[k] = yukle(o);
            });
            [[K.kirmizi, K.altin], [K.mor, K.altin], [K.yesil, K.kirmizi], [K.mavi, K.beyaz], [K.pembe, K.altin]].forEach(function (c, i) { o = new Orgu(); hediye(o, c[0], c[1]); O['kutu' + i] = yukle(o); });
        })();

        // --- süs yerleri: ilk 12 yer ağacın ön yüzünde, sonrakiler çevresinde; hepsi birbirinden uzak
        var YER = [];
        (function () {
            var r = zar(5);
            for (var i = 0; i < 60; i++) {
                var eniyi = null, puan = -1;
                for (var j = 0; j < 160; j++) {
                    var y = .56 + 2.16 * (1 - Math.sqrt(1 - r() * .97)), a = i < 12 ? (r() * 2 - 1) * 1.05 : r() * TAU, R = dis(y + .08) + .03, p = [Math.sin(a) * R, y, Math.cos(a) * R], en = 9;
                    for (var k = 0; k < YER.length; k++) en = Math.min(en, Math.hypot(p[0] - YER[k].p[0], (p[1] - YER[k].p[1]) * 1.15, p[2] - YER[k].p[2]));
                    if (en > puan) { puan = en; eniyi = { p: p, a: a }; }
                }
                YER.push(eniyi);
            }
        })();
        var HEDIYE = [[.35, 1.12, .2], [-.55, 1.2, .17], [-.1, 1.28, .13], [1.5, 1.1, .2], [2.4, 1.18, .18], [3.3, 1.12, .2], [4.1, 1.16, .16], [5.05, 1.1, .19], [.85, 1.25, .13]];

        // --- nokta tamponları
        function noktaVao(boy) { var v = gl.createVertexArray(), b; gl.bindVertexArray(v); b = tampon(boy, gl.ARRAY_BUFFER, typeof boy === 'number' ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW); alan(0, 3, gl.FLOAT, false, 36, 0); alan(1, 4, gl.FLOAT, false, 36, 12); alan(2, 2, gl.FLOAT, false, 36, 28); gl.bindVertexArray(null); return { v: v, b: b }; }
        var ampulV = []; ampul.forEach(function (a) { var c = ISIK[a[3]]; ampulV.push(a[0], a[1], a[2], c[0], c[1], c[2], .85, .21, a[3]); });
        var ampulT = noktaVao(new Float32Array(ampulV)), ENCOK = 1200, parcaV = new Float32Array(ENCOK * 9), parcaT = noktaVao(parcaV.byteLength), parca = [];
        var KAR = kaba ? 700 : 1100, karVao = gl.createVertexArray(); (function () { var k = new Float32Array(KAR * 4); for (var i = 0; i < k.length; i++) k[i] = S(); gl.bindVertexArray(karVao); tampon(k); alan(0, 4, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null); })();
        var gokVao = gl.createVertexArray(); gl.bindVertexArray(gokVao); tampon(new Float32Array([-1, -1, 3, -1, -1, 3])); alan(0, 2, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null);
        var YUZ = []; (function () { var f = (1 + Math.sqrt(5)) / 2, g = 1 / f, i; [-1, 1].forEach(function (a) { [-1, 1].forEach(function (b) { YUZ.push(birim([0, a, b * f]), birim([a, b * f, 0]), birim([b * f, 0, a])); }); }); var U = []; [-1, 1].forEach(function (a) { [-1, 1].forEach(function (b) { U.push(birim([0, a * f, b * g]), birim([a * f, b * g, 0]), birim([b * g, 0, a * f])); [-1, 1].forEach(function (c) { U.push(birim([a, b, c])); }); }); }); YUZ = [].concat.apply([], YUZ.concat(U)); })();
        // Futbol topu: 12 beşgen ve 20 altıgen merkezi (ikosahedronun köşeleri ve yüzleri)

        // ------------------------------------------------------------ durum
        var tema = A.tema || 'klasik', tepe = A.tepe || 'yildiz', susler = [], G = 0, Y = 0, px = 1, dpr = Math.min(window.devicePixelRatio || 1, 2), igne = IGNE, enbuyukNokta = gl.getParameter(gl.ALIASED_POINT_SIZE_RANGE)[1];
        var t = 0, once = 0, calis = false, gorunur = true, acik = true, kare = 0, yoket = false, kirli = 2;
        var aci = 0, egim = .1, yakin = 1, hiz = 0, boslukta = 99, gt = A.giris && !sakin ? 0 : 99, sars = 0, parlama = 0, sayi = A.asama || 0, yan = 0, kuzey = 0, hed = 0, kar = 0, kd = [0, 0, 0], izle = 0, izle2 = 0, duman = 0;
        var VP = new Float32Array(16), goz = [0, 0, 8];
        var sure = [], uyum = 0;

        function boyut() { var r = kap.getBoundingClientRect(); G = Math.round(r.width); Y = Math.round(r.height); if (!G || !Y) return; tuval.width = Math.round(G * dpr); tuval.height = Math.round(Y * dpr); kirli = 2; }
        function sus(liste, yeni) {
            var eski = susler; susler = liste.slice(0, 60).map(function (d, i) { return { sus: O[d.sus] ? d.sus : 'top_kirmizi', ad: d.ad, isaret: d.isaret, i: i, dus: yeni === i && !sakin ? 0 : eski[i] && eski[i].dus !== undefined ? eski[i].dus : 99, don: 0, faz: i * 1.7 }; });
            etiketler.textContent = '';
            susler.forEach(function (s) { if (!s.ad) return; var e = document.createElement('button'); e.type = 'button'; e.tabIndex = -1; e.className = 'ya-3ad' + (s.isaret ? ' isaretli' : ''); e.textContent = s.ad; e.dataset.i = s.i; etiketler.appendChild(e); s.e = e; });
            if (yeni >= 0 && susler[yeni]) { var a = YER[yeni].a; aci += Math.atan2(Math.sin(a * .7 - aci), Math.cos(a * .7 - aci)); boslukta = -3; }
            kirli = 2;
        }
        function dogur(x, y, z, vx, vy, vz, c, b, omur, agir) { if (parca.length < ENCOK) parca.push([x, y, z, vx, vy, vz, c, b, omur, omur, agir || 0]); }
        function patlat(p, n, g) { for (var i = 0; i < n; i++) { var a = Math.random() * TAU, u = Math.random() * 2 - 1, q = Math.sqrt(1 - u * u), h = g * (.4 + Math.random()); dogur(p[0], p[1], p[2], Math.cos(a) * q * h, u * h + g * .4, Math.sin(a) * q * h, i % 3 ? [1, .8, .4] : ISIK[i % 5], .05 + Math.random() * .07, .7 + Math.random() * .8, 1.4); } }
        function silkele() { if (sakin) return; sars = 1; for (var i = 0; i < 130; i++) { var y = .5 + Math.random() * 2.4, a = Math.random() * TAU, r = dis(y) * (.8 + Math.random() * .3); dogur(Math.sin(a) * r, y, Math.cos(a) * r, Math.sin(a) * .35, .2 + Math.random() * .3, Math.cos(a) * .35, [.8, .88, 1], .05 + Math.random() * .05, 1 + Math.random(), 1.1); } }

        // ------------------------------------------------------------ kare
        function guncelle(dt) {
            t += dt; gt += dt; var giriste = gt < 6;
            // giriş: ağaç büyür, ışıklar alttan yanar, yıldız iner, süsler sırayla takılır
            var h = sayi >= 1 ? 1 : 0; yan += (h - yan) * Math.min(1, dt * 3); kuzey += ((sayi >= 20 ? 1 : 0) - kuzey) * Math.min(1, dt); hed += ((sayi >= 5 ? 1 : 0) - hed) * Math.min(1, dt * 4); kar += ((sayi >= 10 ? 1 : 0) - kar) * Math.min(1, dt * 4);
            if (gt >= 2.5 && gt - dt < 2.5) { parlama = 1.6; patlat([0, 3.5, 0], 70, 1.5); }
            sars *= Math.exp(-dt * 2.6); parlama *= Math.exp(-dt * 1.6);
            if (!tutulan) { boslukta += dt; aci += hiz * dt; hiz *= Math.exp(-dt * 2.2); if (boslukta > 1.2 && !sakin && !giriste) { if (susler.length < 13) { var n = Math.atan2(Math.sin(aci), Math.cos(aci)); hizH = (Math.sin(t * .22) * .62 - n) * .5; } else hizH = .13; oto += (hizH - oto) * Math.min(1, dt * .8); aci += oto * dt; } else oto *= Math.exp(-dt * 5); }
            susler.forEach(function (s) { s.dus += dt; if (s.dus < 90 && s.dus >= .75 && s.dus - dt < .75) patlat(YER[s.i].p, 34, 1.1); s.don *= Math.exp(-dt * 1.3); });
            // kuyruklu ışıltı ağacı sararak yükselir; efsane ağaçta üç tane
            if (!sakin && gt > 1.4) {
                izle += dt * 85; var kac = sayi >= 40 ? 3 : 1;
                while (izle > 1) { izle -= 1; for (var c = 0; c < kac; c++) { var s = (t * .085 + c / 3) % 1, y = .35 + s * 3, a1 = s * TAU * 3.2 + c * 2 + 1, r = dis(y) * 1.1 + .2; dogur(Math.sin(a1) * r + (Math.random() - .5) * .07, y + (Math.random() - .5) * .07, Math.cos(a1) * r + (Math.random() - .5) * .07, (Math.random() - .5) * .07, -.03 - Math.random() * .08, (Math.random() - .5) * .07, [1, .62, .2], .025 + Math.random() * Math.random() * .1, 1 + Math.random() * 1.7); } }
                izle2 += dt * 40; while (izle2 > 1) { izle2--; var k = kizakYeri(); dogur(k[0] - Math.cos(k[3]) * .6, k[1] - .2, k[2] + Math.sin(k[3]) * .6, (Math.random() - .5) * .2, -.15, (Math.random() - .5) * .2, [1, .8, .45], .06 + Math.random() * .1, 1.4 + Math.random()); }
                duman += dt * 5; while (duman > 1) { duman--; var e = isikli[Math.floor(Math.random() * isikli.length)], q = [.5, 2.1, -.2]; dogur(e[0] + (q[0] * Math.cos(e[2]) + q[2] * Math.sin(e[2])) * e[3], tepeBicim(Math.hypot(e[0], e[1]), Math.atan2(e[0], e[1])) + q[1] * e[3], e[1] + (-q[0] * Math.sin(e[2]) + q[2] * Math.cos(e[2])) * e[3], .1, .38, 0, [.16, .16, .24], .75, 4); }
            }
            parca = parca.filter(function (p) { p[9] -= dt; if (p[9] <= 0) return false; p[4] -= p[10] * dt; p[0] += p[3] * dt; p[1] += p[4] * dt; p[2] += p[5] * dt; if (p[1] < .02) { p[1] = .02; p[4] = 0; } return true; });
        }
        var oto = 0, hizH = 0, tutulan = null;
        function kizakYeri() { var a = t * .16 + 2.2; return [Math.sin(a) * 11, 5 + Math.sin(t * .5) * .35, Math.cos(a) * 11, a]; }

        function kamera() {
            var tn = Math.tan(17 * Math.PI / 180), en = G / Y, u = Math.max(1.98 / (tn * en), 2.5 / tn), g = yum(0, 1, gt / 4.2), a = aci - (1 - g) * 2.6, e = egim + (1 - g) * .22; 
            if (u > 8.3) { tn *= u / 8.3; u = 8.3; }   // dar ekranda uzaklaşmak yerine açı genişler, kamera ormana girmez
            u = Math.min(9.2, u * yakin * (1 + (1 - g) * .22));
            var h = [0, 1.62 - (1 - yakin) * .1, 0], ce = Math.cos(e); goz = [Math.sin(a) * ce * u, Math.max(.35, h[1] + Math.sin(e) * u), Math.cos(a) * ce * u];
            var z = birim([goz[0], goz[1] - h[1], goz[2]]), x = birim(capraz([0, 1, 0], z)), y = capraz(z, x), nd = function (v) { return -(v[0] * goz[0] + v[1] * goz[1] + v[2] * goz[2]); };
            var gor = new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, nd(x), nd(y), nd(z), 1]), n = .3, f = 80;
            VP = carp4(new Float32Array([1 / (tn * en), 0, 0, 0, 0, 1 / tn, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]), gor);
            px = Y * dpr / (2 * tn); return { x: x.map(function (v) { return v * tn * en; }), y: y.map(function (v) { return v * tn; }), z: z.map(function (v) { return -v; }), a: a };
        }
        function izdus(p) { var w = VP[3] * p[0] + VP[7] * p[1] + VP[11] * p[2] + VP[15]; return [((VP[0] * p[0] + VP[4] * p[1] + VP[8] * p[2] + VP[12]) / w * .5 + .5) * G, (.5 - (VP[1] * p[0] + VP[5] * p[1] + VP[9] * p[2] + VP[13]) / w * .5) * Y, w]; }
        function kullan(p) { gl.useProgram(p.p); gl.uniformMatrix4fv(p.u('u_vp'), false, VP); gl.uniform3fv(p.u('u_goz'), goz); gl.uniform1f(p.u('u_t'), t); return p; }

        function ciz() {
            var km = kamera(), g5 = [], T = TEMA[tema] || TEMA.klasik, buyu = sik(gt / 1.9, 0, 1), cephe = gt > 8 ? 9 : (gt - 1.5) * .95, i, isi = [0, 0, 0], ort = 0;
            for (i = 0; i < 5; i++) { g5.push(sakin ? .85 : .62 + .38 * Math.sin(t * 1.9 + i * 1.257)); for (var c = 0; c < 3; c++) isi[c] += ISIK[i][c] * g5[i] / 5; } ort = yan * sik(cephe, 0, 1);
            gl.viewport(0, 0, tuval.width, tuval.height); gl.depthMask(true); gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.clear(gl.DEPTH_BUFFER_BIT);
            // iğneler
            var p = kullan(P.igne), r = []; for (i = 0; i < 5; i++) hex(T[i]).forEach(function (v) { r.push(Math.pow(v, 2.2)); });
            gl.uniform3fv(p.u('u_r'), r); gl.uniform1f(p.u('u_kar'), T[5]); gl.uniform1f(p.u('u_gen'), Math.max(.0046 * Math.sqrt(88000 / igne), .62 * Math.hypot(goz[0], goz[2]) / px)); gl.uniform1f(p.u('u_buyu'), buyu); gl.uniform1f(p.u('u_sars'), sars); gl.uniform1f(p.u('u_yan'), yan * (1 + parlama * .5)); gl.uniform1f(p.u('u_cephe'), cephe); gl.uniform1fv(p.u('u_g'), g5);
            gl.bindVertexArray(igneVao); gl.drawArraysInstanced(gl.TRIANGLES, 0, 3, igne);
            // katı nesneler
            p = kullan(P.orgu); gl.uniform1f(p.u('u_yan'), ort * .9 + parlama * .5); gl.uniform3fv(p.u('u_isi'), isi); gl.uniform3fv(p.u('u_yuz'), YUZ);
            var mu = p.u('u_m'), koy = function (o, m) { gl.uniformMatrix4fv(mu, false, m); gl.bindVertexArray(o.vao); gl.drawElements(gl.TRIANGLES, o.n, gl.UNSIGNED_INT, 0); }, bir = model(0, 0, 0, 0, 0, 1);
            var bb = yay(buyu), bm = model(0, 0, 0, 0, 0, Math.max(.001, bb)); koy(O.govde, bm); koy(O['ic_' + tema] || O.ic_klasik, bm); if (buyu >= 1) koy(O.tel, bir);
            susler.forEach(function (s, n) {
                var y = YER[n], g = gt - 2.7 - Math.min(n * .08, 2.6 * n / susler.length + .01), b = yay(g / .9), ek = 0; s.gor = false; if (g <= 0) return;
                if (s.dus < .75) { var q = 1 - s.dus / .75; ek = q * q * 2.6; b = 1 + q * 1.1; }
                var fark = Math.atan2(Math.sin(km.a - y.a), Math.cos(km.a - y.a)), yon = y.a + sik(fark, -1.1, 1.1) * .6 + s.don * 9 + (g < 1.2 && gt < 9 ? (1 - g / 1.2) * 5 : 0), sal = sakin ? 0 : Math.sin(t * 1.5 + s.faz) * .05 - (hiz + oto) * .05 + Math.sin(t * 24 + s.faz) * sars * .35;
                koy(O[s.sus], model(y.p[0], y.p[1] + ek, y.p[2], yon, sal, .134 * b, -.154 * b)); s.gor = Math.cos(fark) > .3; s.yer = [y.p[0], y.p[1] - .16, y.p[2]]; s.on = Math.cos(fark);
            });
            var tg = yay((gt - 1.9) / .9), ty = 3.42 + (1 - sik((gt - 1.9) / .6, 0, 1)) * 2.4; if (gt > 1.9) koy(O['tepe_' + ({ yildiz: 'yildiz', kalp: 'kalp', kar: 'kar', top: 'futbol' }[tepe] || 'yildiz')], model(0, ty, 0, sakin ? 0 : t * .7 + (1 - tg) * 6, 0, .27));
            koy(O.ray, bir);
            for (i = 0; i < 4; i++) { var a = (sakin ? .9 : t * .32) - i * .265 + (i ? -.03 : 0); koy(i ? O['vagon' + (i - 1)] : O.lok, model(Math.sin(a) * 1.66, .035, Math.cos(a) * 1.66, a, 0, 1)); if (!i) lok = a; }
            if (hed > .01) HEDIYE.forEach(function (h, n) { var q = yay(hed * 1.3 - n * .03) * h[2]; koy(O['kutu' + n % 5], model(Math.sin(h[0]) * h[1], q * .74, Math.cos(h[0]) * h[1], h[0] + n, 0, Math.max(.001, q))); });
            if (kar > .01) koy(O.tepe_kardanadam, model(Math.sin(.8) * 1.98, .31 * yay(kar), Math.cos(.8) * 1.98, .5 + (sakin ? 0 : Math.sin(t * .8) * .12), sakin ? 0 : Math.sin(t * 1.6) * .025, .3 * Math.max(.001, yay(kar))));
            var kz = kizakYeri(); if (!sakin) koy(O.kizak, model(kz[0], kz[1], kz[2], kz[3], Math.sin(t * 1.3) * .06, .62));
            koy(O.uzak, bir);
            // gök
            p = kullan(P.gok); gl.uniform3fv(p.u('u_x'), km.x); gl.uniform3fv(p.u('u_y'), km.y); gl.uniform3fv(p.u('u_z'), km.z); gl.uniform1f(p.u('u_kuzey'), kuzey); gl.bindVertexArray(gokVao); gl.drawArrays(gl.TRIANGLES, 0, 3);
            // ışıltılar
            gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false);
            p = kullan(P.nokta); gl.uniform1f(p.u('u_px'), px); gl.uniform1f(p.u('u_enb'), enbuyukNokta); gl.uniform1f(p.u('u_yan'), yan); gl.uniform1f(p.u('u_cephe'), cephe); gl.uniform1fv(p.u('u_g'), g5); gl.uniform1f(p.u('u_buyu'), buyu);
            gl.uniform1f(p.u('u_ampul'), 1); gl.bindVertexArray(ampulT.v); gl.drawArrays(gl.POINTS, 0, ampul.length);
            var n = 0, ekle = function (x, y, z, c, al, b) { if (n >= ENCOK) return; parcaV.set([x, y, z, c[0], c[1], c[2], al, b, 0], n++ * 9); };
            if (gt > 1.9) { var tr = { kalp: [1, .3, .6], kar: [.5, .8, 1], top: [.8, .8, 1] }[tepe] || [1, .72, .28]; ekle(goz[0] * .045, ty + .02, goz[2] * .045, tr, .55 + parlama * .8 + (sakin ? 0 : Math.sin(t * 2.3) * .08), 1.5 + parlama); }
            isikli.forEach(function (e) { var y = tepeBicim(Math.hypot(e[0], e[1]), Math.atan2(e[0], e[1])); [-.47, .47].forEach(function (x) { ekle(e[0] + (x * Math.cos(e[2]) + .8 * Math.sin(e[2])) * e[3], y + .55 * e[3], e[1] + (-x * Math.sin(e[2]) + .8 * Math.cos(e[2])) * e[3], [1, .6, .22], .5, 1.7); }); });
            if (lok !== null) ekle(Math.sin(lok) * 1.66 + Math.cos(lok) * .24, .24, Math.cos(lok) * 1.66 - Math.sin(lok) * .24, [1, .85, .5], .6, .4);
            for (i = 0; i < parca.length; i++) { var q = parca[i], o = q[9] / q[8], dmn = q[7] > .7; ekle(q[0], q[1], q[2], q[6], dmn ? o * (1 - o) * 1.6 : Math.min(.75, o * 1.2), dmn ? q[7] * (2 - o) : q[7]); }
            gl.uniform1f(p.u('u_ampul'), 0); gl.bindVertexArray(parcaT.v); gl.bindBuffer(gl.ARRAY_BUFFER, parcaT.b); gl.bufferSubData(gl.ARRAY_BUFFER, 0, parcaV, 0, n * 9); gl.drawArrays(gl.POINTS, 0, n);
            p = kullan(P.kar); gl.uniform1f(p.u('u_px'), px); gl.bindVertexArray(karVao); gl.drawArrays(gl.POINTS, 0, KAR); gl.bindVertexArray(null);
            adlar();
        }
        var lok = null;
        function adlar() {   // süs adları: öne bakanlar görünür, kalabalıkta en öndekiler; üst üste binen gizlenir
            var dolu = []; susler.filter(function (s) { return s.e; }).sort(function (a, b) { return (b.on || 0) - (a.on || 0); }).forEach(function (s) {
                var g = s.gor && s.on > (susler.length > 24 ? .6 : .34) && gt > 3.2, q = g && izdus(s.yer); if (g) {
                    s.en = s.en || s.e.offsetWidth || 50; var x = sik(q[0], s.en / 2 + 4, G - s.en / 2 - 4), y = q[1] + .15 * px / dpr / q[2];
                    if (dolu.some(function (d) { return Math.abs(d[0] - x) < (d[2] + s.en) / 2 + 2 && Math.abs(d[1] - y) < 21; })) g = false; else { dolu.push([x, y, s.en]); s.e.style.transform = 'translate(' + (x - s.en / 2).toFixed(1) + 'px,' + y.toFixed(1) + 'px)'; }
                }
                if (s.acik !== g) { s.acik = g; s.e.classList.toggle('acik', g); }
            });
        }
        function dongu(z) {
            kare = 0; if (yoket || !calis) return; var dt = Math.min(.05, (z - once) / 1000 || .016), ham = z - once; once = z;
            if (sakin && !tutulan && !kirli && !parca.length && Math.abs(hiz) < .01) { kare = requestAnimationFrame(dongu); return; } if (kirli) kirli--;
            guncelle(dt); if (G && Y) ciz();
            // cihaz yetişemiyorsa önce çözünürlük, sonra iğne sayısı düşer
            if (gt > 1 && ham < 400) { sure.push(ham); if (sure.length === 45) { sure.sort(function (a, b) { return a - b; }); var o = sure[22]; sure = []; if (o > 24 && uyum < 5) { uyum++; if (dpr > 1.3) { dpr = Math.max(1.25, dpr - .4); boyut(); } else if (igne > 24000) igne = Math.max(24000, Math.round(igne * .65)); else if (dpr > .8) { dpr = .8; boyut(); } } } }
            kare = requestAnimationFrame(dongu);
        }
        function ayarla() { var c = gorunur && acik && !document.hidden && !yoket; if (c && !calis) { calis = true; once = performance.now(); sure = []; if (!kare) kare = requestAnimationFrame(dongu); } else if (!c) calis = false; }

        // ------------------------------------------------------------ dokunma: sürükle döndür, iki parmak yakınlaştır, dokun seç
        var parmak = {}, ilk = null, mesafe = 0;
        function konum(o) { var r = kap.getBoundingClientRect(); return [o.clientX - r.left, o.clientY - r.top]; }
        function bas(o) {
            if (o.button || (o.target.closest && o.target.closest('[data-3b-dugme]'))) return; parmak[o.pointerId] = [o.clientX, o.clientY]; var k = Object.keys(parmak);
            if (k.length === 2) { mesafe = Math.hypot(parmak[k[0]][0] - parmak[k[1]][0], parmak[k[0]][1] - parmak[k[1]][1]); ilk = null; tutulan = 'iki'; }
            else { ilk = { x: o.clientX, y: o.clientY, k: konum(o), e: o.target.closest && o.target.closest('.ya-3ad'), z: performance.now() }; }
        }
        function oyna(o) {
            var e = parmak[o.pointerId]; if (!e) return; var dx = o.clientX - e[0], dy = o.clientY - e[1]; parmak[o.pointerId] = [o.clientX, o.clientY]; var k = Object.keys(parmak);
            if (k.length === 2) { var m = Math.hypot(parmak[k[0]][0] - parmak[k[1]][0], parmak[k[0]][1] - parmak[k[1]][1]); if (mesafe > 0 && m > 0) yakin = sik(yakin * mesafe / m, .5, 1.2); mesafe = m; kirli = 2; return; }
            if (ilk && Math.hypot(o.clientX - ilk.x, o.clientY - ilk.y) > 7) { ilk = null; tutulan = o.pointerId; try { kap.setPointerCapture(o.pointerId); } catch (x) {} kap.classList.add('suruklu'); }
            if (tutulan === o.pointerId) { aci -= dx * .0085; hiz = hiz * .6 - dx * .0085 * 60 * .4 * .5; if (o.pointerType === 'mouse' || kap.classList.contains('tam')) egim = sik(egim + dy * .004, -.04, .62); boslukta = 0; kirli = 2; }
        }
        function birak(o) {
            if (!parmak[o.pointerId]) return; delete parmak[o.pointerId]; if (ilk && o.type === 'pointerup' && performance.now() - ilk.z < 600) dokun(ilk); ilk = null;
            if (!Object.keys(parmak).length || tutulan === o.pointerId) { tutulan = null; boslukta = 0; kap.classList.remove('suruklu'); }
        }
        function dokun(b) {
            var en = 30, bul = null; if (b.e) bul = susler[+b.e.dataset.i];
            else susler.forEach(function (s) { if (!s.gor) return; var q = izdus(s.yer), u = Math.hypot(q[0] - b.k[0], q[1] - b.k[1]); if (u < en) { en = u; bul = s; } });
            boslukta = -1; kirli = 2;
            if (bul) { if (!sakin) { bul.don = 1; patlat(bul.yer || YER[bul.i].p, 22, .8); } if (A.tikla) A.tikla(bul.i); }
            else if (Math.abs(b.k[0] - G / 2) < G * .32 && b.k[1] > Y * .1 && b.k[1] < Y * .9) silkele();
        }
        function teker(o) { if (!o.ctrlKey && !kap.classList.contains('tam')) return; o.preventDefault(); yakin = sik(yakin * Math.exp(o.deltaY * (o.ctrlKey ? .01 : .0014)), .5, 1.2); kirli = 2; }
        function gorunurluk() { ayarla(); }
        function koptu(o) { o.preventDefault(); if (!yoket) { sahne.kapat(); if (A.bozuldu) A.bozuldu(); } }
        kap.addEventListener('pointerdown', bas); kap.addEventListener('pointermove', oyna); kap.addEventListener('pointerup', birak); kap.addEventListener('pointercancel', birak); kap.addEventListener('wheel', teker, { passive: false });
        document.addEventListener('visibilitychange', gorunurluk); tuval.addEventListener('webglcontextlost', koptu);
        var gz = window.ResizeObserver ? new ResizeObserver(boyut) : null, gi = window.IntersectionObserver ? new IntersectionObserver(function (g) { gorunur = g[g.length - 1].isIntersecting; ayarla(); }) : null; if (gz) gz.observe(kap); if (gi) gi.observe(kap);

        var sahne = {
            susler: sus,
            asama: function (n) { sayi = n; kirli = 60; },
            tema: function (x) { tema = x; kirli = 2; }, tepe: function (x) { if (x !== tepe && !sakin) patlat([0, 3.45, 0], 40, 1.2); tepe = x; kirli = 2; },
            bastan: function () { gt = 0; yan = 0; hed = 0; kar = 0; parca = []; aci = 0; hiz = 0; egim = .1; yakin = 1; boslukta = 0; kirli = 2; },
            silkele: silkele, dur: function (d) { acik = !d; ayarla(); }, yakinlas: function (k) { yakin = sik(yakin * k, .5, 1.2); kirli = 2; },
            bilgi: function () { return { dpr: dpr, igne: igne, parca: parca.length, gt: gt }; },
            kapat: function () { yoket = true; calis = false; cancelAnimationFrame(kare); document.removeEventListener('visibilitychange', gorunurluk); kap.removeEventListener('pointerdown', bas); kap.removeEventListener('pointermove', oyna); kap.removeEventListener('pointerup', birak); kap.removeEventListener('pointercancel', birak); kap.removeEventListener('wheel', teker); if (gz) gz.disconnect(); if (gi) gi.disconnect(); tuval.remove(); etiketler.remove(); var l = gl.getExtension('WEBGL_lose_context'); if (l) l.loseContext(); }
        };
        if (gt > 90) { yan = sayi >= 1 ? 1 : 0; hed = sayi >= 5 ? 1 : 0; kar = sayi >= 10 ? 1 : 0; kuzey = sayi >= 20 ? 1 : 0; }
        boyut(); sus(A.susler || []); ayarla(); return sahne;
    };
})();
