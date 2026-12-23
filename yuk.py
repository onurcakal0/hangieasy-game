"""Yoğun trafik ayarları.

Site tek gunicorn işlemiyle (gevent) çalışır. psycopg2 varsayılan haliyle beklerken bütün işlemi durdurur:
bir ziyaretçinin sorgusu sürerken herkes bekler. veritabanini_serbest_birak() bu beklemeyi gevent'e devreder.

İstekler artık sorgu sırasında iç içe geçebildiği için "oku, değiştir, yaz" yapan yerler sıraya alınır:
    aynı üyenin yazma istekleri   → yazma_sirasi_kur (coin, görev ödülü, satın alma, milyoner)
    aynı düello odasının olayları → sirayla('duello:<oda>')
"""
import threading
import time
from contextlib import contextmanager

from flask import g, request, session

BEKLEME_SINIRI = 20     # sn: kilit bundan uzun sürede açılmazsa istek yine de işlenir


def veritabanini_serbest_birak(app):
    """Postgres'te sorgu beklerken diğer istekler çalışsın. SQLite'ta (yerel) etkisizdir."""
    if not (app.config.get('SQLALCHEMY_DATABASE_URI') or '').startswith('postgres'):
        return
    from gevent.socket import wait_read, wait_write
    from psycopg2 import OperationalError, extensions

    def bekle(baglanti, timeout=None):
        while True:
            durum = baglanti.poll()
            if durum == extensions.POLL_OK:
                return
            if durum == extensions.POLL_READ:
                wait_read(baglanti.fileno(), timeout=timeout)
            elif durum == extensions.POLL_WRITE:
                wait_write(baglanti.fileno(), timeout=timeout)
            else:
                raise OperationalError('Beklenmeyen bağlantı durumu: %r' % durum)

    extensions.set_wait_callback(bekle)
    # Supabase havuzu küçük: toplam 15 bağlantı aşılmaz. Boşta kopan bağlantı kullanılmadan önce yenilenir.
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = dict(pool_size=10, max_overflow=5, pool_timeout=20,
                                                   pool_recycle=300, pool_pre_ping=True, pool_use_lifo=True)


# ---------------------------------------------------------------------- kilitler
_kilitler = {}          # anahtar -> [kilit, kullanan sayısı]
_kilit_defteri = threading.Lock()


def _al(anahtar):
    with _kilit_defteri:
        kayit = _kilitler.setdefault(anahtar, [threading.Lock(), 0])
        kayit[1] += 1
    return anahtar, kayit, kayit[0].acquire(timeout=BEKLEME_SINIRI)


def _birak(alinan):
    anahtar, kayit, tuttu = alinan
    if tuttu:
        kayit[0].release()
    with _kilit_defteri:
        kayit[1] -= 1
        if not kayit[1]:
            _kilitler.pop(anahtar, None)


@contextmanager
def sirayla(anahtar):
    alinan = _al(anahtar)
    try:
        yield
    finally:
        _birak(alinan)


def yazma_sirasi_kur(app):
    @app.before_request
    def _yazma_kilidi_al():
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return
        if request.path.startswith('/komplike'):
            anahtar = 'komplike'
        elif session.get('kullanici_adi'):
            anahtar = 'uye:' + session['kullanici_adi']
        else:
            return
        g._yazma_kilidi = _al(anahtar)

    @app.teardown_request
    def _yazma_kilidi_birak(_hata=None):
        alinan = g.pop('_yazma_kilidi', None)
        if alinan:
            _birak(alinan)


# ---------------------------------------------------------------------- kısa süreli önbellek
class Onbellek:
    """Değeri `sure` saniye hafızada tutar. Süre dolunca tek istek yeniler, diğerleri eskisini alır."""

    def __init__(self, sure):
        self.sure, self._veri, self._kilit = sure, {}, threading.Lock()

    def al(self, anahtar, uret):
        kayit = self._veri.get(anahtar)
        if kayit and time.monotonic() - kayit[0] < self.sure:
            return kayit[1]
        if not self._kilit.acquire(blocking=kayit is None):
            return kayit[1]
        try:
            yeni = self._veri.get(anahtar)
            if yeni and yeni is not kayit:      # beklerken başka istek doldurdu
                return yeni[1]
            deger = uret()
            self._veri[anahtar] = (time.monotonic(), deger)
            return deger
        except Exception:
            if kayit:                            # yenileme başarısız: eldeki veri sayfayı ayakta tutar
                return kayit[1]
            raise
        finally:
            self._kilit.release()

    def sil(self, anahtar):
        self._veri.pop(anahtar, None)

    def temizle(self):
        self._veri.clear()
