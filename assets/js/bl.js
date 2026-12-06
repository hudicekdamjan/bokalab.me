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

  // Cjenovnik na telefonu: dugme bira koji se paket prikazuje
  document.querySelectorAll('.pl-tabs').forEach(t => t.addEventListener('click', e => {
    const b = e.target.closest('button[data-i]');
    if (!b) return;
    t.closest('.pl').dataset.on = b.dataset.i;
    t.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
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

  // Zatvaranje prozora "Besplatna ponuda"
  document.querySelectorAll('[data-close]').forEach(b => b.addEventListener('click', () => b.closest('dialog').close()));

  // WebMCP: AI agent popuni postojeću formu; poruku šalje isključivo čovjek, izborom kanala
  const mc = document.modelContext || navigator.modelContext, dlg = document.getElementById('ponuda');
  if (mc && mc.registerTool && dlg) {
    const services = [...dlg.querySelectorAll('[name=usluga] option')].map(o => o.textContent);
    const text = description => ({ type: 'string', description });
    Promise.resolve().then(() => mc.registerTool({
      name: 'prepare_inquiry',
      description: 'Opens the BokaLab quote form (web design, websites, QR menus, SEO) and fills it in. It does not send anything: the person reviews the message and sends it via WhatsApp, Viber or email.',
      inputSchema: { type: 'object', required: ['name', 'phone', 'message'], properties: {
        name: text('Full name of the person asking'), phone: text('Phone number in international format, e.g. +382 67 123 456'),
        email: text('Email address, added to the message'), city: text('City or town'),
        service: { ...text('Service needed'), enum: services }, message: text('Short description of the project') } },
      async execute(a) {
        const set = (n, v) => { dlg.querySelector(`[name=${n}]`).value = String(v || '').slice(0, 1500); };
        if (!dlg.open) dlg.showModal();
        set('ime', a.name); set('telefon', a.phone); set('grad', a.city);
        if (services.includes(a.service)) set('usluga', a.service);
        set('poruka', [a.message, a.email && 'Email: ' + a.email].filter(Boolean).join('\n'));
        return { content: [{ type: 'text', text: 'The form is open and filled in. Nothing has been sent. Ask the person to review it and choose WhatsApp, Viber or email.' }] };
      }
    })).catch(() => {});
  }

  // Sekcije ulaze jednom; bez IntersectionObserver ili uz smanjeno kretanje sve je odmah vidljivo
  const items = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) { items.forEach(i => i.classList.add('in')); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  items.forEach(i => io.observe(i));
})();
