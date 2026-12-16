// HangiEasy service worker: çevrimdışı sayfa + günlük bulmaca bildirimleri.
const SURUM = '{{ surum }}';
const ONBELLEK = 'hangieasy-' + SURUM;
const ON_YUKLE = ['/cevrimdisi', '/static/img/pwa/ikon-192.png', '/static/css/theme.css'];

self.addEventListener('install', (e) => {
    e.waitUntil(caches.open(ONBELLEK).then((c) => c.addAll(ON_YUKLE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
    e.waitUntil(caches.keys()
        .then((adlar) => Promise.all(adlar.filter((a) => a.startsWith('hangieasy-') && a !== ONBELLEK).map((a) => caches.delete(a))))
        .then(() => self.clients.claim()));
});

// Sayfalar: önce ağ, ağ yoksa çevrimdışı sayfası. API ve diğer istekler hiç önbelleğe alınmaz.
self.addEventListener('fetch', (e) => {
    const r = e.request;
    if (r.method !== 'GET' || r.mode !== 'navigate') return;
    e.respondWith(fetch(r).catch(() => caches.match('/cevrimdisi')));
});

self.addEventListener('push', (e) => {
    let v = {};
    try { v = e.data ? e.data.json() : {}; } catch (err) { v = { govde: e.data && e.data.text() }; }
    e.waitUntil(self.registration.showNotification(v.baslik || 'HangiEasy', {
        body: v.govde || '',
        icon: '/static/img/pwa/ikon-192.png',
        badge: '/static/img/pwa/ikon-maskable-192.png',
        tag: 'gunluk-bulmaca',
        data: { url: v.url || '/' },
    }));
});

self.addEventListener('notificationclick', (e) => {
    e.notification.close();
    const url = (e.notification.data && e.notification.data.url) || '/';
    e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then((pencereler) => {
        for (const p of pencereler) {
            if (new URL(p.url).pathname === new URL(url, self.location.origin).pathname && 'focus' in p) return p.focus();
        }
        return self.clients.openWindow(url);
    }));
});
