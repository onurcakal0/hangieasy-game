/* Ortak arayüz: tema anahtarı, başlık ikonları, kaydırma çubuğu */
(() => {
  const root = document.documentElement;
  const saved = localStorage.getItem('kf-theme');
  if (saved) root.dataset.theme = saved;

  const bar = document.createElement('div'); bar.id = 'kf-progress'; document.body.appendChild(bar);
  const upd = () => { const h = document.documentElement; const m = h.scrollHeight - h.clientHeight; bar.style.width = (m > 0 ? (h.scrollTop / m) * 100 : 0) + '%'; };
  addEventListener('scroll', upd, {passive: true}); upd();

  const nav = document.querySelector('nav');
  if (nav) {
    const b = document.createElement('button'); b.id = 'kf-theme'; b.type = 'button'; b.title = 'Açık/koyu tema';
    const set = () => (b.textContent = root.dataset.theme === 'light' ? '🌙' : '☀️');
    b.onclick = () => { root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light'; localStorage.setItem('kf-theme', root.dataset.theme); set(); };
    set(); nav.appendChild(b);
  }

  const ICONS = [['maç', '🏟️'], ['hücum', '🎯'], ['takım ist', '📊'], ['oyuncu ist', '🧮'], ['adamı', '⭐'], ['hayal', '💔'], ['kapan', '🏁'], ['video', '🎬'],
    ['tahminci', '🧑‍💼'], ['tahmin', '🔮'], ['ev sahibi', '🏠'], ['deplasman', '✈️'], ['ilk 11', '👕'], ['hafta', '📅']];
  const decorate = () => document.querySelectorAll('h2').forEach((h) => {
    if (h.querySelector('.ic')) return;
    const t = h.textContent.toLowerCase();
    const hit = ICONS.find(([k]) => t.includes(k));
    const ic = document.createElement('span'); ic.className = 'ic'; ic.textContent = hit ? hit[1] : '⚽';
    h.prepend(ic);
  });
  decorate(); new MutationObserver(decorate).observe(document.body, {childList: true, subtree: true});
})();
