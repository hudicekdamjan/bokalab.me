/* Samsung Internet sam prefarbava sajtove u tamnom modu: učitaj zaštitu dizajna samo za njega */
if (/SamsungBrowser/i.test(navigator.userAgent)) {
  const me = document.currentScript, sx = document.createElement('script');
  sx.src = (me ? me.src : 'assets/js/main.js').replace(/main\.js(\?.*)?$/, 'samsung-fix.js$1');
  document.head.appendChild(sx);
}

/* BokaLab.me: skripta sajta
   ===== PODEŠAVANJA KONTAKTA ===== */
const PHONE = '38269848832';          // samo cifre, bez + (za WhatsApp i Viber)
const EMAIL = 'bokalab.me@gmail.com';
const TZ = 'Europe/Podgorica';
// Radno vrijeme: dan u sedmici (0 = nedjelja) -> [od, do] u satima
const HOURS = {1: [9, 16], 2: [9, 16], 3: [9, 16], 4: [9, 16], 5: [9, 16], 6: [9, 12]};

{
  const EN = (document.documentElement.lang || '').startsWith('en');
  const S = EN ? {
    open: 'Open now', closed: 'Closed now', reply: 'We accept enquiries any time. We reply ', today: 'today', tomorrow: 'tomorrow', on: 'on ', at: ' at ',
    days: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
    greet: 'Hello,', about: 'I am contacting you regarding a free quote for: ', aboutGeneric: 'I would like to request a free quote for your services.',
    callMe: 'Please contact me to discuss the details.', details: 'My contact details:', lName: 'Name: ', lPhone: 'Phone: ', lCity: 'City: ',
    thanks: 'Thank you in advance for your reply.', regards: 'Kind regards,',
    subj: 'Free quote request', needName: 'Please enter your full name.', needPhone: 'Please choose your country code and enter a valid phone number, e.g. 7700 900123.',
    viberOk: 'Your message has been copied. Paste it into the Viber chat and press send.', viberNo: 'Opening Viber. If it does not open, our number is +382 69 848 832.',
    waOk: 'Opening WhatsApp with your message.', mailOk: 'Opening your email with the message ready. Just press "Send".'
  } : {
    open: 'Otvoreno sada', closed: 'Sada zatvoreno', reply: 'Upite primamo uvijek. Odgovaramo ', today: 'danas', tomorrow: 'sjutra', on: 'u ', at: ' u ',
    days: ['nedjelju', 'ponedjeljak', 'utorak', 'srijedu', 'četvrtak', 'petak', 'subotu'],
    greet: 'Poštovani,', about: 'obraćam vam se u vezi sa besplatnom ponudom za uslugu: ', aboutGeneric: 'zanima me besplatna ponuda za vaše usluge.',
    callMe: 'Molim vas da me kontaktirate radi dogovora oko detalja.', details: 'Moji kontakt podaci:', lName: 'Ime i prezime: ', lPhone: 'Telefon: ', lCity: 'Grad: ',
    thanks: 'Unaprijed hvala na odgovoru.', regards: 'Srdačan pozdrav,',
    subj: 'Upit za besplatnu ponudu', needName: 'Upišite ime i prezime.', needPhone: 'Izaberite pozivni broj zemlje i upišite ispravan broj telefona, npr. 67 123 456.',
    viberOk: 'Poruka je kopirana. Zalijepite je u Viber razgovor i pošaljite.', viberNo: 'Otvaramo Viber. Ako se ne otvori, naš broj je +382 69 848 832.',
    waOk: 'Otvaramo WhatsApp sa vašom porukom.', mailOk: 'Otvaramo email sa pripremljenom porukom. Samo kliknite "Pošalji".'
  };

  /* ---------- radno vrijeme ---------- */
  const now = () => {
    const p = new Intl.DateTimeFormat('en-GB', {timeZone: TZ, weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23'}).formatToParts(new Date());
    const g = t => p.find(x => x.type === t).value;
    return {day: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(g('weekday')), h: +g('hour') + +g('minute') / 60};
  };
  const nextOpen = (day, h) => {
    for (let i = 0; i < 8; i++) {
      const d = (day + i) % 7, r = HOURS[d];
      if (r && (i > 0 || h < r[0])) return (i === 0 ? S.today : i === 1 ? S.tomorrow : S.on + S.days[d]) + S.at + r[0] + 'h';
    }
    return '';
  };
  document.querySelectorAll('[data-hours]').forEach(box => {
    try {
      const {day, h} = now(), r = HOURS[day], open = r && h >= r[0] && h < r[1];
      box.querySelectorAll('[data-d]').forEach(row => row.classList.toggle('today', row.dataset.d.split(',').includes(String(day))));
      const st = box.querySelector('[data-status]');
      st.className = 'st ' + (open ? 'open' : 'closed');
      st.textContent = open ? S.open : S.closed;
      if (!open) st.title = S.reply + nextOpen(day, h) + '.';
    } catch (_) {}
  });

  /* ---------- padajući meni "Usluge" (dodir) ---------- */
  document.querySelectorAll('.ddb').forEach(b => b.addEventListener('click', () => {
    const dd = b.closest('.dd'), o = dd.classList.toggle('open');
    b.setAttribute('aria-expanded', o);
  }));
  document.addEventListener('click', e => { if (!e.target.closest('.dd')) document.querySelectorAll('.dd.open').forEach(d => d.classList.remove('open')); });

  /* ---------- mobilni: duži tekstovi zatvoreni ---------- */
  if (matchMedia('(max-width:700px)').matches) document.querySelectorAll('details.mfold').forEach(d => d.open = false);

  /* ---------- mobilni meni ---------- */
  const burger = document.querySelector('.burger'), mnav = document.getElementById('mnav');
  const setMenu = open => { if (!burger || !mnav) return; mnav.hidden = !open; burger.setAttribute('aria-expanded', open); document.body.classList.toggle('menu-open', open); };
  if (burger) burger.addEventListener('click', () => setMenu(mnav.hidden));
  if (mnav) mnav.addEventListener('click', e => { if (e.target.closest('a, [data-ponuda]')) setMenu(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
  document.addEventListener('click', e => { if (mnav && !mnav.hidden && !e.target.closest('header')) setMenu(false); });

  /* ---------- prozor "Besplatna ponuda" ---------- */
  const dlg = document.getElementById('ponuda');
  document.querySelectorAll('[data-ponuda]').forEach(b => b.addEventListener('click', () => {
    if (!dlg) return;
    const sel = dlg.querySelector('select[name=usluga]');
    const usl = b.dataset.usluga || document.body.dataset.usluga;
    if (usl && sel) sel.value = usl;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }));
  if (dlg) dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });

  /* ---------- sastavljanje poruke ---------- */
  const scopeOf = el => el.closest('dialog, .compose') || document.createElement('div');
  const read = scope => {
    const box = scope.querySelector('[data-composer]');
    const v = n => { const f = box && box.querySelector(`[name=${n}]`); return f ? f.value.trim() : ''; };
    return {box, ime: v('ime'), grad: v('grad'), pozivni: v('pozivni'), telefon: v('telefon'), usluga: v('usluga'), budzet: v('budzet'), poruka: v('poruka')};
  };
  /* Profesionalna poruka: obraćanje, usluga, poruka klijenta, kontakt podaci i potpis */
  const compose = d => {
    const L = [S.greet, '', d.usluga ? S.about + d.usluga + '.' : S.aboutGeneric];
    if (d.poruka) L.push('', d.poruka);
    else L.push('', S.callMe);
    if (d.ime || d.telefon || d.grad) {
      L.push('', S.details);
      if (d.ime) L.push(S.lName + d.ime);
      if (d.telefon) L.push(S.lPhone + d.telefon);
      if (d.grad) L.push(S.lCity + d.grad);
    }
    L.push('', S.thanks);
    if (d.ime) L.push('', S.regards, d.ime);
    return L.join('\n');
  };
  /* Telefon: pozivni broj iz liste + broj. Početna nula se uklanja (067 -> 67).
     Ako je broj upisan sa + ili 00, koristi se takav kakav je. Vraća lijepo formatiran broj ili ''. */
  const phoneOk = (code, raw) => {
    let local = raw.trim();
    let full;
    if (/^(\+|00)/.test(local)) full = local.replace(/^00/, '+');
    else {
      if (!code) return '';
      local = local.replace(/^0+/, '');
      full = code + ' ' + local;
    }
    const digits = full.replace(/\D/g, '');
    if (!/^\+?[\d\s().\/-]+$/.test(full) || digits.length < 8 || digits.length > 15 || full.replace(/\s/g, '')[0] !== '+') return '';
    return full.replace(/\s+/g, ' ');
  };
  const toast = (scope, msg, err) => {
    const t = scope.querySelector && scope.querySelector('[data-toast]');
    if (!t) return;
    t.innerHTML = '';
    const d = document.createElement('div');
    if (err) d.className = 'e';
    d.textContent = msg;
    t.appendChild(d);
  };
  const copy = async text => { try { await navigator.clipboard.writeText(text); return true; } catch (_) { return false; } };

  const mark = (box, name, bad) => {
    const f = box.querySelector(`[name=${name}]`);
    if (!f) return;
    f.classList.toggle('err', bad);
    f.setAttribute('aria-invalid', bad ? 'true' : 'false');
    const h = f.closest('label, .lblw') && f.closest('label, .lblw').querySelector('.fhint');
    if (h) h.classList.toggle('e', bad);
    if (bad) f.focus();
  };

  /* Klik na kanal. U formi su ime i telefon obavezni; van forme (plutajuće dugme, sekcija sa kanalima) šalje se kratka, ljubazna poruka. */
  document.addEventListener('click', async e => {
    const el = e.target.closest('[data-ch]');
    if (!el) return;
    const scope = scopeOf(el), d = read(scope), ch = el.dataset.ch;
    if (!d.usluga && el.dataset.usluga) d.usluga = el.dataset.usluga;
    if (d.box) {
      const okName = d.ime.length >= 2, ph = phoneOk(d.pozivni, d.telefon);
      mark(d.box, 'telefon', !ph && okName);
      mark(d.box, 'ime', !okName);
      if (!okName) { e.preventDefault(); return toast(scope, S.needName, true); }
      if (!ph) { e.preventDefault(); return toast(scope, S.needPhone, true); }
      d.telefon = ph;
    }
    const text = compose(d);
    const subj = S.subj + (d.usluga ? ': ' + d.usluga : '') + (d.ime ? ' – ' + d.ime : '');
    let url = '';
    if (ch === 'wa') url = 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(text);
    if (ch === 'viber') {
      const ok = await copy(text);
      url = 'viber://chat?number=%2B' + PHONE;
      toast(scope, ok ? S.viberOk : S.viberNo);
    }
    if (ch === 'gmail') url = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + EMAIL + '&su=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(text);
    if (ch === 'mailto') url = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(text);
    if (!url) return;
    e.preventDefault();
    if (ch === 'wa' || ch === 'gmail') window.open(url, '_blank', 'noopener');
    else location.href = url;
    if (ch !== 'viber') toast(scope, ch === 'wa' ? S.waOk : S.mailOk);
  });
}
