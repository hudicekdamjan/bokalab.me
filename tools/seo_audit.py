#!/usr/bin/env python3
"""SEO provjera izgrađenog sajta (public/). Pokretanje: python3 tools/seo_audit.py
Provjerava: naslove, opise, H1 i redoslijed naslova, ALT, interne linkove, kanonske URL-ove,
hreflang (recipročnost), JSON-LD (parsiranje i obavezna polja), sitemap i duplikate."""
import os, re, json, sys, html
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
SITE = 'https://bokalab.me/'

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.h = []; self.imgs = []; self.links = []; self.meta = {}; self.title = ''; self._t = False
        self.ld = []; self._ld = False; self.canon = None; self.alts = {}; self.lang = None; self.ids = set(); self._hcap = None; self.htext = []
    def handle_starttag(self, tag, a):
        a = dict(a)
        if 'id' in a: self.ids.add(a['id'])
        if tag == 'html': self.lang = a.get('lang')
        if tag == 'title': self._t = True
        if re.fullmatch(r'h[1-6]', tag): self.h.append(int(tag[1])); self._hcap = tag; self.htext.append('')
        if tag == 'img': self.imgs.append(a)
        if tag == 'a' and 'href' in a: self.links.append(a['href'])
        if tag == 'meta':
            k = a.get('name') or a.get('property')
            if k: self.meta[k] = a.get('content', '')
        if tag == 'link':
            if a.get('rel') == 'canonical': self.canon = a.get('href')
            if a.get('rel') == 'alternate' and a.get('hreflang'): self.alts[a['hreflang']] = a['href']
            if a.get('rel') in ('stylesheet', 'icon', 'apple-touch-icon', 'manifest', 'preload'): self.links.append(a.get('href'))
        if tag == 'script':
            if a.get('type') == 'application/ld+json': self._ld = True; self.ld.append('')
            elif a.get('src'): self.links.append(a['src'])
        if tag == 'source' and a.get('srcset'): self.links += [x.strip().split(' ')[0] for x in a['srcset'].split(',')]
    def handle_endtag(self, tag):
        if tag == 'title': self._t = False
        if tag == 'script': self._ld = False
        if tag == self._hcap: self._hcap = None
    def handle_data(self, d):
        if self._t: self.title += d
        if self._ld: self.ld[-1] += d
        if self._hcap: self.htext[-1] += d

pages = {}
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if f.endswith('.html'):
            full = os.path.join(dp, f); rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
            url = SITE + (rel[:-10] if rel.endswith('index.html') else rel)
            p = P(); p.feed(open(full, encoding='utf-8').read()); pages[url] = (full, p)

errors, warns = [], []
E = lambda u, m: errors.append(f'{u}: {m}')
W = lambda u, m: warns.append(f'{u}: {m}')
titles, descs = {}, {}

def exists(base_file, href):
    if href.startswith(('http', 'mailto:', 'tel:', 'viber:', 'data:')): return True
    href = href.split('#')[0].split('?')[0]
    if href == '': return True
    if href.startswith('/'): path = os.path.join(ROOT, href.lstrip('/'))
    else: path = os.path.normpath(os.path.join(os.path.dirname(base_file), href))
    if os.path.isdir(path): path = os.path.join(path, 'index.html')
    return os.path.exists(path)

for url, (full, p) in sorted(pages.items()):
    is404 = url.endswith('404.html')
    t = html.unescape(p.title.strip()); d = p.meta.get('description', '')
    if not t: E(url, 'nema <title>')
    elif not 25 <= len(t) <= 65: W(url, f'dužina naslova {len(t)} (preporuka 30-60): {t}')
    if not d: E(url, 'nema meta description')
    elif not 70 <= len(d) <= 165: W(url, f'dužina opisa {len(d)} (preporuka 120-160)')
    titles.setdefault(t, []).append(url); descs.setdefault(d, []).append(url)
    if p.h.count(1) != 1: E(url, f'broj H1 = {p.h.count(1)}')
    for a, b in zip(p.h, p.h[1:]):
        if b > a + 1: W(url, f'preskočen nivo naslova h{a} -> h{b}'); break
    for im in p.imgs:
        if im.get('alt') is None: E(url, f'slika bez alt: {im.get("src")}')
        if not im.get('width') or not im.get('height'): W(url, f'slika bez width/height: {im.get("src")}')
    for l in p.links:
        if l and not exists(full, l): E(url, f'pokvaren link: {l}')
    if is404:
        if 'noindex' not in p.meta.get('robots', ''): E(url, '404 bez noindex')
        continue
    if p.canon != url: E(url, f'canonical {p.canon} != {url}')
    if not p.meta.get('og:title') or not p.meta.get('og:image'): E(url, 'nedostaje Open Graph')
    for hl, href in p.alts.items():
        if href not in pages: E(url, f'hreflang {hl} vodi na nepostojeću stranicu {href}')
        elif href != url and url not in pages[href][1].alts.values(): E(url, f'hreflang {hl} nije recipročan sa {href}')
    if p.alts and url not in p.alts.values(): E(url, 'hreflang ne sadrži samu stranicu')
    if not p.ld: E(url, 'nema JSON-LD')
    for raw in p.ld:
        try: data = json.loads(raw)
        except Exception as ex: E(url, f'JSON-LD greška: {ex}'); continue
        types = [n.get('@type') for n in data.get('@graph', [data])]
        for need in ('ProfessionalService', 'WebSite'):
            if need not in types: E(url, f'JSON-LD nema {need}')
        for n in data.get('@graph', []):
            if n.get('@type') == 'BreadcrumbList':
                for it in n['itemListElement']:
                    if it['item'] not in pages: E(url, f'breadcrumb vodi na nepostojeću {it["item"]}')
            if n.get('@type') == 'FAQPage':
                vis = open(full, encoding='utf-8').read()
                for q in n['mainEntity']:
                    if html.escape(q['name'], quote=True) not in vis and q['name'] not in vis: E(url, f'FAQ pitanje nije vidljivo na stranici: {q["name"][:40]}')
            if n.get('@type') in ('AggregateRating', 'Review') or 'aggregateRating' in n or 'review' in n: E(url, 'lažne ocjene nijesu dozvoljene')

for t, us in titles.items():
    if len(us) > 1: E(us[0], f'duplikat naslova na {len(us)} stranica')
for d, us in descs.items():
    if len(us) > 1 and d: E(us[0], f'duplikat opisa na {len(us)} stranica')

sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
locs = set(re.findall(r'<loc>(.*?)</loc>', sm))
indexable = {u for u in pages if not u.endswith('404.html')}
for u in indexable - locs: E(u, 'nije u sitemapu')
for u in locs - indexable: E(u, 'u sitemapu, a ne postoji')
rb = open(os.path.join(ROOT, 'robots.txt')).read()
if 'Sitemap: ' + SITE + 'sitemap.xml' not in rb: E('robots.txt', 'nema Sitemap linije')

print(f'Stranica: {len(pages)} | u sitemapu: {len(locs)}')
print(f'GREŠKE: {len(errors)}'); [print('  ✗', e) for e in errors]
print(f'UPOZORENJA: {len(warns)}'); [print('  !', w) for w in warns]
sys.exit(1 if errors else 0)
