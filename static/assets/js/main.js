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
    hi: 'Hello BokaLab! 👋', want: 'I would like a free quote.', name: '👤 Name: ', phone: '📞 Phone: ', svc: '🌐 Service: ', budget: '💶 Budget: ', msg: '📝 Message:',
    generic: 'Hello BokaLab! 👋 I would like a free quote', for: ' for: ',
    mHi: 'Hello,', mWant: 'I would like a free quote for: ', mDefault: 'a website', mName: 'Name: ', mPhone: 'Phone: ', mBudget: 'Budget: ', mSent: 'Sent from bokalab.me',
    subj: 'Free quote request', needName: 'Please enter at least your name, then choose a channel.',
    viberOk: 'Message copied. Just paste it in Viber and send.', viberNo: 'Opening Viber. If it does not open, our number is +382 69 848 832.',
    waOk: 'Opening WhatsApp with your message.', mailOk: 'Opening email with your message. Just press "Send".'
  } : {
    open: 'Otvoreno sada', closed: 'Sada zatvoreno', reply: 'Upite primamo uvijek. Odgovaramo ', today: 'danas', tomorrow: 'sjutra', on: 'u ', at: ' u ',
    days: ['nedjelju', 'ponedjeljak', 'utorak', 'srijedu', 'četvrtak', 'petak', 'subotu'],
    hi: 'Zdravo BokaLab! 👋', want: 'Želim besplatnu ponudu.', name: '👤 Ime: ', phone: '📞 Telefon: ', svc: '🌐 Usluga: ', budget: '💶 Budžet: ', msg: '📝 Poruka:',
    generic: 'Zdravo BokaLab! 👋 Zanima me besplatna ponuda', for: ' za: ',
    mHi: 'Zdravo,', mWant: 'želim besplatnu ponudu za: ', mDefault: 'izradu sajta', mName: 'Ime i prezime: ', mPhone: 'Telefon: ', mBudget: 'Budžet: ', mSent: 'Poslato sa sajta bokalab.me',
    subj: 'Upit za besplatnu ponudu', needName: 'Upišite bar ime, pa izaberite kanal.',
    viberOk: 'Poruka je kopirana. U Viberu je samo zalijepite i pošaljite.', viberNo: 'Otvaramo Viber. Ako se ne otvori, broj je +382 69 848 832.',
    waOk: 'Otvaramo WhatsApp sa vašom porukom.', mailOk: 'Otvaramo email sa vašom porukom. Samo kliknite "Pošalji".'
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

  /* ---------- prozor "Besplatna ponuda" ---------- */
  const dlg = document.getElementById('ponuda');
  document.querySelectorAll('[data-ponuda]').forEach(b => b.addEventListener('click', () => {
    if (!dlg) return;
    const sel = dlg.querySelector('select[name=usluga]');
    if (b.dataset.usluga && sel) sel.value = b.dataset.usluga;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }));
  if (dlg) dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });

  /* ---------- sastavljanje poruke ---------- */
  const scopeOf = el => el.closest('dialog, .compose') || document.createElement('div');
  const read = scope => {
    const box = scope.querySelector('[data-composer]');
    const v = n => { const f = box && box.querySelector(`[name=${n}]`); return f ? f.value.trim() : ''; };
    return {box, ime: v('ime'), telefon: v('telefon'), usluga: v('usluga'), budzet: v('budzet'), poruka: v('poruka')};
  };
  const compose = d => {
    const L = [S.hi, S.want, ''];
    if (d.ime) L.push(S.name + d.ime);
    if (d.telefon) L.push(S.phone + d.telefon);
    if (d.usluga) L.push(S.svc + d.usluga);
    if (d.budzet) L.push(S.budget + d.budzet);
    if (d.poruka) L.push('', S.msg, d.poruka);
    return L.join('\n');
  };
  const composeMail = d => {
    const L = [S.mHi, '', S.mWant + (d.usluga || S.mDefault) + '.', ''];
    if (d.poruka) L.push(d.poruka, '');
    L.push('------------------------------');
    if (d.ime) L.push(S.mName + d.ime);
    if (d.telefon) L.push(S.mPhone + d.telefon);
    L.push('------------------------------', '', S.mSent);
    return L.join('\n');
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

  /* Klik na kanal: popunjena forma -> poruka ide već napisana; inače otvara chat sa kratkom porukom (i uslugom stranice) */
  document.addEventListener('click', async e => {
    const el = e.target.closest('[data-ch]');
    if (!el) return;
    const scope = scopeOf(el), d = read(scope), ch = el.dataset.ch;
    if (!d.usluga && el.dataset.usluga) d.usluga = el.dataset.usluga;
    const filled = !!(d.ime || d.poruka || d.telefon);
    if (d.box && el.tagName === 'BUTTON' && !d.ime) {
      const i = d.box.querySelector('[name=ime]');
      if (i) { i.classList.add('err'); i.focus(); }
      return toast(scope, S.needName, true);
    }
    if (d.box) { const i = d.box.querySelector('[name=ime]'); if (i) i.classList.remove('err'); }
    const text = filled ? compose(d) : S.generic + (d.usluga ? S.for + d.usluga : '') + '.';
    const subj = S.subj + (d.usluga ? ': ' + d.usluga : '') + (d.ime ? ' – ' + d.ime : '');
    const mailBody = filled ? composeMail(d) : S.mHi + '\n\n' + S.mWant + (d.usluga || S.mDefault) + '.\n\n';
    let url = '';
    if (ch === 'wa') url = 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(text);
    if (ch === 'viber') {
      const ok = await copy(text);
      url = 'viber://chat?number=%2B' + PHONE;
      toast(scope, ok ? S.viberOk : S.viberNo);
    }
    if (ch === 'gmail') url = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + EMAIL + '&su=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(mailBody);
    if (ch === 'mailto') url = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(mailBody);
    if (!url) return;
    e.preventDefault();
    if (ch === 'wa' || ch === 'gmail') window.open(url, '_blank', 'noopener');
    else location.href = url;
    if (ch !== 'viber') toast(scope, ch === 'wa' ? S.waOk : S.mailOk);
  });
}
