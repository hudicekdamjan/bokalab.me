/* BokaLab redizajn: ulazna animacija, prekidač mjesečno/godišnje, filter radova, ulazak sekcija pri skrolu */
(() => {
  const root = document.documentElement;
  requestAnimationFrame(() => requestAnimationFrame(() => root.classList.add('ready')));

  // Mjesečno / godišnje: dugme mijenja data-bill na najbližem [data-bill] bloku
  document.querySelectorAll('.x-bill').forEach(sw => sw.addEventListener('click', e => {
    const b = e.target.closest('button[data-v]');
    if (!b) return;
    const box = sw.closest('[data-bill]');
    if (box) box.dataset.bill = b.dataset.v;
    sw.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
  }));

  // Redovi koji se listaju prstom moraju biti dostupni i tastaturom
  document.querySelectorAll('.swipe, .x-pk, .x-shore').forEach(e => { if (e.scrollWidth > e.clientWidth + 1 && !e.querySelector('a, button, summary')) e.tabIndex = 0; });

  // Filter radova po kategoriji
  document.querySelectorAll('.x-filter').forEach(f => f.addEventListener('click', e => {
    const b = e.target.closest('button[data-f]');
    if (!b) return;
    f.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    document.querySelectorAll('[data-cat]').forEach(c => { c.hidden = b.dataset.f !== '*' && !c.dataset.cat.split(' ').includes(b.dataset.f); });
  }));

  // Sekcije ulaze jednom; bez IntersectionObserver ili uz smanjeno kretanje sve je odmah vidljivo
  const items = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) { items.forEach(i => i.classList.add('in')); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  items.forEach(i => io.observe(i));
})();
