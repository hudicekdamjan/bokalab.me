/* BokaLab.me: zaštita dizajna u Samsung Internet browseru.
   Samsung Internet u tamnom modu / uštedi energije sam prefarbava boje sajtova (pozadine, prelive,
   SVG i tekst), ali ne dira <canvas>. Ova skripta se pokreće SAMO u Samsung Internetu: originalne
   boje elemenata (koje getComputedStyle i dalje vraća netaknute) crta na canvas ispod sadržaja,
   pa sajt izgleda isto kao na iPhone-u i u Chrome-u. Ostali browseri ovu skriptu ni ne učitavaju. */
(() => {
  const DPR = Math.min(window.devicePixelRatio || 1, 3);
  const root = document.documentElement;
  root.classList.add('sx');

  /* ---------- parsiranje CSS boja i prelaza (computed vrijednosti su u rgb()/rgba()) ---------- */
  const splitTop = s => { const out = []; let d = 0, cur = ''; for (const ch of s) { if (ch === '(') d++; if (ch === ')') d--; if (ch === ',' && d === 0) { out.push(cur.trim()); cur = ''; } else cur += ch; } if (cur.trim()) out.push(cur.trim()); return out; };
  const isTransparent = c => !c || c === 'transparent' || /rgba\([^)]*,\s*0\)$/.test(c);
  function parseStops(parts) {
    const stops = parts.map(p => { const m = p.match(/(rgba?\([^)]*\))\s*([\d.]+%)?/); return m ? {c: m[1], p: m[2] ? parseFloat(m[2]) / 100 : null} : null; }).filter(Boolean);
    stops.forEach((s, i) => { if (s.p === null) s.p = stops.length === 1 ? 0 : i / (stops.length - 1); });
    return stops;
  }
  function paintGradient(ctx, g, w, h) {
    const m = g.match(/^(linear|radial)-gradient\((.*)\)$/s); if (!m) return;
    const parts = splitTop(m[2]); let grad;
    if (m[1] === 'linear') {
      let ang = 180;
      if (/^-?[\d.]+deg$/.test(parts[0])) ang = parseFloat(parts.shift());
      else if (/^to /.test(parts[0])) { const t = parts.shift(); ang = {'to top': 0, 'to right': 90, 'to bottom': 180, 'to left': 270}[t] ?? 180; }
      const a = (ang - 90) * Math.PI / 180, cx = w / 2, cy = h / 2;
      const len = Math.abs(w * Math.cos(a)) + Math.abs(h * Math.sin(a));
      grad = ctx.createLinearGradient(cx - Math.cos(a) * len / 2, cy - Math.sin(a) * len / 2, cx + Math.cos(a) * len / 2, cy + Math.sin(a) * len / 2);
    } else {
      let x = .5, y = .5;
      if (!/^rgba?\(/.test(parts[0])) { const at = parts.shift().match(/at\s+([\d.]+)%\s+([\d.]+)%/); if (at) { x = at[1] / 100; y = at[2] / 100; } }
      const cx = x * w, cy = y * h, r = Math.max(Math.hypot(cx, cy), Math.hypot(w - cx, cy), Math.hypot(cx, h - cy), Math.hypot(w - cx, h - cy));
      grad = ctx.createRadialGradient(cx, cy, 0, cx, cy, r);
    }
    parseStops(parts).forEach(s => { try { grad.addColorStop(Math.min(1, Math.max(0, s.p)), s.c); } catch (_) {} });
    ctx.fillStyle = grad; ctx.fillRect(0, 0, w, h);
  }
  const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.moveTo(x + r[0], y); ctx.arcTo(x + w, y, x + w, y + h, r[1]); ctx.arcTo(x + w, y + h, x, y + h, r[2]); ctx.arcTo(x, y + h, x, y, r[3]); ctx.arcTo(x, y, x + w, y, r[0]); ctx.closePath(); };

  /* ---------- crtanje pozadine elementa na canvas ispod njegovog sadržaja ---------- */
  const painted = new Map();
  function paintBox(el) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none') return;
    const w = el.offsetWidth, h = el.offsetHeight; if (!w || !h) return;
    let cv = painted.get(el);
    const bg = cs.backgroundColor, bi = cs.backgroundImage, bw = parseFloat(cs.borderTopWidth) || 0, bc = cs.borderTopColor;
    if (!cv) {
      if (isTransparent(bg) && (bi === 'none' || !bi) && !(bw && !isTransparent(bc))) return;
      el.dataset.sxBg = bg; el.dataset.sxBi = bi; el.dataset.sxBc = bw ? bc : '';
      cv = document.createElement('canvas'); cv.className = 'sx-cv'; cv.setAttribute('aria-hidden', 'true');
      if (cs.position === 'static') el.style.position = 'relative';
      el.style.isolation = 'isolate';
      el.insertBefore(cv, el.firstChild); painted.set(el, cv);
      el.classList.add('sx-p');
    }
    cv.width = Math.round(w * DPR); cv.height = Math.round(h * DPR);
    cv.style.width = w + 'px'; cv.style.height = h + 'px';
    cv.style.left = -(bw) + 'px'; cv.style.top = -(parseFloat(cs.borderTopWidth) || 0) + 'px';
    const ctx = cv.getContext('2d'); ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, w, h);
    const r = [cs.borderTopLeftRadius, cs.borderTopRightRadius, cs.borderBottomRightRadius, cs.borderBottomLeftRadius].map(v => Math.min(parseFloat(v) || 0, w / 2, h / 2));
    ctx.save(); rr(ctx, 0, 0, w, h, r); ctx.clip();
    const B = el.dataset.sxBg, I = el.dataset.sxBi, C = el.dataset.sxBc;
    if (!isTransparent(B)) { ctx.fillStyle = B; ctx.fillRect(0, 0, w, h); }
    if (I && I !== 'none') splitTop(I).reverse().forEach(g => paintGradient(ctx, g, w, h));
    ctx.restore();
    if (C && !isTransparent(C)) { ctx.lineWidth = bw; ctx.strokeStyle = C; rr(ctx, bw / 2, bw / 2, w - bw, h - bw, r.map(x => Math.max(0, x - bw / 2))); ctx.stroke(); }
    if (el.matches(TEXT)) { ctx.setTransform(DPR, 0, 0, DPR, 0, 0); paintText(el, cv); }
  }


  /* ---------- tekst i ikonice na svijetlim dugmadima: Samsung bi tamni tekst na silu posvijetlio ---------- */
  const TEXT = '.btn.p,.btn.wa,.btn.ml,.wa-btn,.ch.wa,.ch.ml,.promo,.pill,.tbc-ring';
  function paintText(el, cv) {
    const ctx = cv.getContext('2d'); const er = el.getBoundingClientRect();
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {acceptNode: n => n.nodeValue.trim() && !n.parentElement.closest('svg,canvas') ? 1 : 2});
    let n;
    while ((n = walker.nextNode())) {
      const pe = n.parentElement, cs = getComputedStyle(pe);
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const col = pe.dataset.sxCol || cs.color; pe.dataset.sxCol = col;
      ctx.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; ctx.fillStyle = col; ctx.textBaseline = 'alphabetic';
      const deco = cs.textDecorationLine || '';
      const txt = n.nodeValue, re = /\S+/g; let m;
      while ((m = re.exec(txt))) {
        const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        const rc = r.getClientRects()[0]; if (!rc || !rc.width) continue;
        const mt = ctx.measureText(m[0]); const asc = mt.fontBoundingBoxAscent || parseFloat(cs.fontSize) * .8, desc = mt.fontBoundingBoxDescent || parseFloat(cs.fontSize) * .2;
        const x = rc.left - er.left, y = rc.top - er.top + (rc.height - asc - desc) / 2 + asc;
        ctx.fillText(m[0], x, y);
        if (/underline/.test(deco)) ctx.fillRect(x, y + 2, rc.width, 1.5);
        if (/line-through/.test(deco)) ctx.fillRect(x, y - asc * .32, rc.width, 1.5);
      }
    }
    el.querySelectorAll('svg').forEach(svg => {
      const sr = svg.getBoundingClientRect(); if (!sr.width) return;
      const col = svg.dataset.sxCol || getComputedStyle(svg).color; svg.dataset.sxCol = col;
      const clone = svg.cloneNode(true); clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg'); clone.setAttribute('width', sr.width); clone.setAttribute('height', sr.height);
      const img = new Image();
      img.onload = () => ctx.drawImage(img, sr.left - er.left, sr.top - er.top, sr.width, sr.height);
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(clone).replace(/currentColor/g, col));
    });
    el.classList.add('sx-t');
  }

  /* ---------- slike i SVG ilustracije -> canvas ---------- */
  const defs = (document.querySelector('body > svg[width="0"]') || {}).innerHTML || '';
  function svgToCanvas(svg) {
    if (svg.dataset.sx) return; svg.dataset.sx = 1;
    const w = svg.clientWidth || svg.getBoundingClientRect().width, h = svg.clientHeight || svg.getBoundingClientRect().height; if (!w || !h) { delete svg.dataset.sx; return; }
    svg.querySelectorAll('*').forEach(n => { if (getComputedStyle(n).display === 'none') n.setAttribute('data-sxhide', ''); });
    const clone = svg.cloneNode(true); clone.querySelectorAll('[data-sxhide]').forEach(n => n.remove()); clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg'); clone.setAttribute('width', w); clone.setAttribute('height', h);
    clone.querySelectorAll('[class]').forEach(n => n.removeAttribute('class'));
    clone.insertAdjacentHTML('afterbegin', '<style>text{font-family:Montserrat,Inter,sans-serif}</style>' + defs);
    const img = new Image(), cv = document.createElement('canvas');
    cv.width = Math.round(w * DPR); cv.height = Math.round(h * DPR); cv.style.cssText = getComputedStyle(svg).position === 'absolute' ? 'position:absolute;inset:0;width:100%;height:100%' : `width:${w}px;height:${h}px;display:block;max-width:100%`;
    cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', svg.getAttribute('aria-label') || '');
    img.onload = () => { const c = cv.getContext('2d'); c.scale(DPR, DPR); c.drawImage(img, 0, 0, w, h); svg.replaceWith(cv); };
    img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(clone));
  }
  function imgToCanvas(im) {
    if (im.dataset.sx) return;
    if (im.dataset.sxWait) return;
    const go = () => {
      if (im.dataset.sx || !im.isConnected) return;
      const w = im.clientWidth, h = im.clientHeight; if (!w || !h) return; im.dataset.sx = 1;
      const fit = getComputedStyle(im).objectFit, pos = getComputedStyle(im).objectPosition;
      const src = new Image(); // pravi pikseli slike (bez srcset korekcije)
      src.onload = () => {
        const cv = document.createElement('canvas'); cv.width = Math.round(w * DPR); cv.height = Math.round(h * DPR);
        cv.className = im.className; cv.style.cssText = `width:${w}px;height:${h}px;display:block;max-width:100%`;
        cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', im.alt || '');
        const c = cv.getContext('2d'); c.scale(DPR, DPR); const nw = src.naturalWidth, nh = src.naturalHeight;
        if (fit === 'cover') { const s = Math.max(w / nw, h / nh), sw = w / s, sh = h / s; const top = /top|0%/.test(pos.split(' ')[1] || pos); c.drawImage(src, (nw - sw) / 2, top ? 0 : (nh - sh) / 2, sw, sh, 0, 0, w, h); }
        else if (fit === 'contain') { const s = Math.min(w / nw, h / nh); c.drawImage(src, (w - nw * s) / 2, (h - nh * s) / 2, nw * s, nh * s); }
        else c.drawImage(src, 0, 0, w, h);
        if (!im.isConnected) return;
        (im.parentElement && im.parentElement.tagName === 'PICTURE' ? im.parentElement : im).replaceWith(cv);
      };
      src.src = im.currentSrc || im.src;
    };
    if (im.complete && im.naturalWidth) go(); else { im.dataset.sxWait = 1; im.addEventListener('load', () => { delete im.dataset.sxWait; go(); }, {once: true}); }
  }

  /* ---------- pozadina cijele stranice ---------- */
  const page = document.createElement('canvas'); page.className = 'sx-page'; page.setAttribute('aria-hidden', 'true'); document.body.prepend(page);
  function paintPage() { const w = innerWidth, h = innerHeight; page.width = w * DPR; page.height = h * DPR; const c = page.getContext('2d'); c.fillStyle = '#1B222B'; c.fillRect(0, 0, page.width, page.height); }

  const BOX = '.regions>div,.scene-cards>div,.scene-cards .sl i,.scene-cards .dot,.tbc-ring,.shot .bar i,.promo,header,.band.alt,.band.lang,.top,.trust,footer,.card,.btn,.wa-btn,.ch,.ic,.di,.pill,.badge,.lang-sw,.burger,.tabbar,.fab,.hours,.plan,.lcard,.lg,.cta,.proj,.shot .bar,.tags span,.mqg a,.mchips a,.cities span,.tech li,.notebox,.chips label,.st,.mnav,.ddp,dialog,.mclose button,.toast div,.n,.k,.today dt';
  const IMGS = '.brand img,.ft img,.shot img,.ov img';
  const SVGS = '.scene svg,.illw svg,.portrait svg';
  function wrapStar() {
    document.querySelectorAll('.tabbar .tbc > svg').forEach(svg => { const r = document.createElement('span'); r.className = 'tbc-ring'; svg.replaceWith(r); r.appendChild(svg); });
  }
  function run() {
    wrapStar();
    paintPage();
    document.querySelectorAll(BOX).forEach(paintBox);
    document.querySelectorAll(IMGS).forEach(imgToCanvas);
    document.querySelectorAll(SVGS).forEach(svgToCanvas);
  }
  const start = () => (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(run);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  let t; const again = () => { clearTimeout(t); t = setTimeout(run, 120); };
  addEventListener('resize', again); addEventListener('orientationchange', again);
  // prozor za ponudu, mobilni meni, padajući meni i poruke: crtaj kad se pojave
  new MutationObserver(again).observe(document.body, {subtree: true, attributes: true, attributeFilter: ['open', 'hidden', 'class']});
  document.addEventListener('click', () => setTimeout(run, 60), true);
})();
