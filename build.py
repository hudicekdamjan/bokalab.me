#!/usr/bin/env python3
"""BokaLab.me: generator statičkog sajta (samo standardna Python biblioteka).

    python3 build.py            -> gradi sajt u folder public/ (za objavu)
    python3 build.py --preview  -> gradi pregled u preview/ (linkovi na index.html, za lokalni pregled bez servera)

Sadržaj je u content/ (usluge, blog). Sitemap, robots.txt i hreflang se generišu automatski
za svaku stranicu, pa se nove stranice i članci sami pojavljuju u sitemapu.
"""
import json, os, re, shutil, sys, html
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content'))
from services import SERVICES
from blog import POSTS
from scene import DEFS, SCENE

# ───────────────────────── PODEŠAVANJA ─────────────────────────
SITE = 'https://bokalab.me/'          # glavna adresa sajta (sa / na kraju)
PHONE = '+38269848832'
PHONE_DIGITS = '38269848832'
PHONE_NICE = '+382 69 848 832'
EMAIL = 'bokalab.me@gmail.com'
GA4_ID = ''                           # npr. 'G-XXXXXXXXXX' iz Google Analytics 4 (prazno = bez analitike)
GSC_VERIFICATION = ''                 # sadržaj meta taga iz Google Search Console (prazno = ne dodaje se)
CNAME = ''                            # npr. 'bokalab.me' ako GitHub Pages objavljujete iz grane (ne treba za Actions/Render)
BUILD_DATE = date.today().isoformat()

ROOT = os.path.dirname(os.path.abspath(__file__))
PREVIEW = '--preview' in sys.argv
OUT = os.path.join(ROOT, 'preview' if PREVIEW else 'public')
esc = lambda s: html.escape(s, quote=True)

# ───────────────────────── PREVODI ─────────────────────────
T = {
 'me': dict(locale='sr_ME', hl='sr', html='sr-Latn-ME', home='Početna', services='Usluge', qr='QR meniji', work='Radovi', blog='Blog', about='O nama', contact='Kontakt',
   cta='Besplatna ponuda', cta_long='Zatraži besplatnu ponudu', skip='Preskoči na sadržaj', other='EN', other_label='English version',
   promo='<b>Akcija:</b> prvi dodatni jezik na sajtu besplatno, svaki sljedeći <s>20 €</s> 15 € <span>Saznaj više</span>',
   hours='Radno vrijeme', mf='Ponedjeljak – Petak', sat='Subota', sun='Nedjelja', closed='Neradna', closed_note='(primamo upite)',
   wa_sub='Pišite nam poruku', vb_sub='Poruka ili poziv', call='Pozovite', email='Email',
   send_via='Pošaljite upit preko:', modal_title='Besplatna ponuda', modal_sub='Popunite par polja i izaberite kako želite da pošaljete upit. Ponuda je besplatna i bez obaveze.',
   f_name='Ime i prezime', f_phone='Telefon', f_opt='(nije obavezno)', f_need='Šta vam treba?', f_msg='Kratka poruka', f_budget='Okvirni budžet',
   f_ph='Npr. imamo restoran u Kotoru i treba nam QR meni na crnogorskom, engleskom i ruskom.',
   mail_hint='Email otvara Gmail sa već napisanom porukom.', mail_other='Koristite drugu email aplikaciju?', close='Zatvori',
   budgets=['Još ne znam', 'Do 500 €', '500 – 1.000 €', '1.000 – 2.000 €', 'Preko 2.000 €'],
   other_opt='Nešto drugo', online='Online', wip='U izradi', visit='Posjeti sajt', preview='Pogledaj pregled',
   foot_about='Kreativni digitalni studio iz Boke Kotorske: web sajtovi, QR meniji, SEO i brending za firme u Crnoj Gori i regionu.',
   foot_pages='Stranice', foot_services='Usluge', foot_hours=['Pon – Pet: 9 – 16 h', 'Subota: 9 – 12 h', 'Nedjelja: neradna, primamo upite'],
   copy='© 2026 BokaLab · Izrada sajtova i web dizajn, Crna Gora', faq='Česta pitanja', related='Povezane usluge', includes='Šta je uključeno', benefits='Šta dobijate',
   examples='Primjeri naših radova', process='Kako radimo', read_more='Saznaj više', min_read='min čitanja', crumbs='Putanja',
   contact_band_t='Zatražite besplatnu ponudu', contact_band_p='Pišite nam gdje vam je najlakše. Odgovaramo brzo, a ponuda je besplatna i bez obaveze.',
   loc='Boka Kotorska, Crna Gora'),
 'en': dict(locale='en_GB', hl='en', html='en', home='Home', services='Services', qr='QR menus', work='Work', blog='', about='About', contact='Contact',
   cta='Free quote', cta_long='Get a free quote', skip='Skip to content', other='ME', other_label='Crnogorska verzija',
   promo='<b>Offer:</b> first extra website language free, each further one <s>€20</s> €15 <span>Learn more</span>',
   hours='Opening hours', mf='Monday – Friday', sat='Saturday', sun='Sunday', closed='Closed', closed_note='(enquiries welcome)',
   wa_sub='Send us a message', vb_sub='Message or call', call='Call us', email='Email',
   send_via='Send your enquiry via:', modal_title='Free quote', modal_sub='Fill in a few fields and choose how to send your enquiry. The quote is free and without obligation.',
   f_name='Full name', f_phone='Phone', f_opt='(optional)', f_need='What do you need?', f_msg='Short message', f_budget='Budget',
   f_ph='E.g. we run a restaurant in Kotor and need a QR menu in English, Montenegrin and Russian.',
   mail_hint='Email opens Gmail with your message ready.', mail_other='Prefer another email app?', close='Close',
   budgets=['Not sure yet', 'Up to €500', '€500 – 1,000', '€1,000 – 2,000', 'Over €2,000'],
   other_opt='Something else', online='Live', wip='In development', visit='Visit site', preview='See preview',
   foot_about='Creative digital studio from the Bay of Kotor: websites, QR menus, SEO and branding for businesses in Montenegro.',
   foot_pages='Pages', foot_services='Services', foot_hours=['Mon – Fri: 9am – 4pm', 'Saturday: 9am – 12pm', 'Sunday: closed, enquiries welcome'],
   copy='© 2026 BokaLab · Web design and development, Montenegro', faq='Frequently asked questions', related='Related services', includes='What is included', benefits='What you get',
   examples='Examples of our work', process='How we work', read_more='Learn more', min_read='min read', crumbs='Breadcrumb',
   contact_band_t='Get a free quote', contact_band_p='Message us wherever suits you. We reply quickly, and the quote is free and without obligation.',
   loc='Bay of Kotor, Montenegro'),
}
BASE = {'me': {'home': '', 'services': 'usluge/', 'work': 'radovi/', 'about': 'o-nama/', 'contact': 'kontakt/', 'blog': 'blog/', 'svc': 'usluge/'},
        'en': {'home': 'en/', 'services': 'en/services/', 'work': 'en/work/', 'about': 'en/about/', 'contact': 'en/contact/', 'svc': 'en/services/'}}
SVC = {s['id']: s for s in SERVICES}
def svc_path(sid, lang): return BASE[lang]['svc'] + SVC[sid][lang]['slug'] + '/'

PROJ = {
 'autouvoz': dict(name='Autouvoz.me', url='https://autouvoz.me', host='autouvoz.me', live=True, img='autouvoz-me-sajt-uvoz-automobila',
   me=dict(kind='Uvoz automobila · Crna Gora', desc='Sajt za uvoz automobila iz Evrope u Crnu Goru: jasno objašnjena usluga, proces u četiri koraka, cjenovnik, uvezena vozila i brz kontakt preko poziva i WhatsApp-a.', tags=['Poslovni sajt', 'Upit za ponudu', 'WhatsApp i poziv', 'SEO']),
   en=dict(kind='Car import · Montenegro', desc='Website for a company importing cars from Europe to Montenegro: a clear service explanation, four-step process, price list, delivered cars and quick contact by phone and WhatsApp.', tags=['Business website', 'Quote requests', 'WhatsApp & phone', 'SEO'])),
 'bokaseafood': dict(name='Boka Seafood', url='https://bokaseafood.com', host='bokaseafood.com', live=True, img='boka-seafood-sajt-restorana',
   me=dict(kind='Restoran i farma školjki · Risan, Perast', desc='Sajt za restoran sa sopstvenom farmom dagnji i ostriga u Boki: fotografije koje prodaju ambijent, online meni, obilazak farme i provjera slobodnih termina, na tri jezika.', tags=['Restoran', 'EN · ME · RU', 'Online meni', 'Rezervacije']),
   en=dict(kind='Restaurant & shellfish farm · Risan, Perast', desc='Website for a restaurant with its own mussel and oyster farm in the Bay of Kotor: atmospheric photography, online menu, farm tours and availability checks, in three languages.', tags=['Restaurant', 'EN · ME · RU', 'Online menu', 'Bookings'])),
 'redtaxi': dict(name='Red Taxi Kotor i Tivat', url='https://redtaxikotorme.onrender.com/me/', host='redtaxikotorme.onrender.com', live=False, img='red-taxi-kotor-sajt-taxi-sluzbe',
   me=dict(kind='Taxi i aerodromski transferi · Kotor, Tivat', desc='Sajt za taxi službu sa aerodromskim transferima, cjenovnikom popularnih relacija, izletima po Crnoj Gori i rezervacijom transfera. Poziv, Viber i WhatsApp na jedan klik.', tags=['Transferi', 'ME · EN', 'Rezervacija', 'Cjenovnik']),
   en=dict(kind='Taxi & airport transfers · Kotor, Tivat', desc='Website for a taxi service with airport transfers, popular route prices, excursions around Montenegro and transfer booking. Phone, Viber and WhatsApp in one tap.', tags=['Transfers', 'ME · EN', 'Booking', 'Price list'])),
 'dovero': dict(name='Dovero Group', url='https://doverogroup.onrender.com/en/', host='doverogroup.onrender.com', live=False, img='dovero-group-sajt-servis-jahti',
   me=dict(kind='Servis jahti · Bokokotorski zaliv', desc='Premium sajt za održavanje jahti i plovila: poliranje, popravke fiberglasa i gelkouta, servis i zimski smještaj u Tivtu, Kotoru, Herceg Novom i Budvi.', tags=['Nautika', 'EN · ME', 'Usluge', 'Upit za ponudu']),
   en=dict(kind='Yacht services · Bay of Kotor', desc='Premium website for yacht care: detailing and polishing, fiberglass and gelcoat repairs, maintenance and winter storage in Tivat, Kotor, Herceg Novi and Budva.', tags=['Marine', 'EN · ME', 'Services', 'Quote requests'])),
}

# ───────────────────────── IKONICE ─────────────────────────
IC = {
 'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 # Viber: oblačić za razgovor sa slušalicom i talasima (prepoznatljiv oblik Viber logotipa)
 'viber': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2.5c-4.6 0-8.3 1.6-8.8 6.3-.3 2.6-.2 5 .6 7 .6 1.6 1.9 2.6 3.5 3.1V22l2.6-2.4c.7.1 1.4.1 2.1.1 4.6 0 8.3-1.6 8.8-6.3.3-2.6.3-5-.4-7-.9-2.6-4-3.9-8.4-3.9z"/><path d="M8.6 7.2c.3-.3.8-.3 1.1 0l1.1 1.4c.3.3.2.8-.1 1.1l-.5.4c.5 1.2 1.4 2.1 2.6 2.7l.4-.5c.3-.3.8-.4 1.1-.1l1.4 1c.4.3.4.8.1 1.1-.6.7-1.4 1.2-2.3.9-2.6-.9-4.5-2.8-5.4-5.4-.3-.9.2-1.9.5-2.6z" fill="currentColor" stroke="none"/><path d="M12.6 6.4a4.2 4.2 0 0 1 3.7 3.7M12.7 8.3a2.2 2.2 0 0 1 1.8 1.8"/></svg>',
 'tel': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>',
 'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>',
 'chev': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
}
SI = {  # ikonice usluga (bijele, na gradijentu)
 'web': '<path d="M3 5h18v12H3zM8 21h8M12 17v4"/>',
 'design': '<path d="M12 3a9 9 0 1 0 0 18c1 0 1.5-.7 1.5-1.5 0-.4-.2-.8-.4-1.1-.3-.3-.4-.6-.4-1 0-.8.7-1.5 1.5-1.5H16a5 5 0 0 0 5-5c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10" cy="7" r="1.2"/><circle cx="15" cy="7.5" r="1.2"/>',
 'redesign': '<path d="M21 12a9 9 0 0 1-15.5 6.3M3 12A9 9 0 0 1 18.5 5.7M18 2v4h-4M6 22v-4h4"/>',
 'restaurant': '<path d="M7 2v9M4 2v5a3 3 0 0 0 6 0V2M7 11v11M17 2c-2 1.5-3 4-3 7v4h3v9"/>',
 'hotel': '<path d="M3 20V7M21 20v-6a3 3 0 0 0-3-3h-8v6M3 15h18"/><circle cx="7" cy="11" r="2"/>',
 'tourism': '<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 'qr': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
 'menu': '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M9 7h6M9 11h6M9 15h4"/>',
 'seo': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.5-4.5"/>',
 'logo': '<path d="M12 3l2.6 5.6L20 9.4l-4 4 1 5.6-5-2.8-5 2.8 1-5.6-4-4 5.4-.8z"/>',
 'photo': '<path d="M3 8a2 2 0 0 1 2-2h2.5l1.5-2h6l1.5 2H19a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="3.5"/>',
 'shop': '<path d="M3 4h2l2.4 11h11L21 7H6"/><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/>',
 'app': '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
 'care': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
}
def sicon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SI[k]}</svg>'
GRAD = {'web': 'sea', 'design': 'sun', 'redesign': 'mag', 'restaurant': 'sun', 'hotel': 'sea', 'tourism': 'mag', 'qr': 'sun', 'menu': 'mag', 'seo': 'sea', 'logo': 'sun', 'photo': 'mag'}

QR_RECTS = open(os.path.join(ROOT, 'content', 'qr_matrix.txt')).read().split('\n', 1)

# ───────────────────────── ILUSTRACIJE ─────────────────────────
def qr_block(x, y, size, fg='#0B1E33', bg='#fff', logo=False):
    n = int(QR_RECTS[0]); s = size / (n + 4)
    out = f'<g transform="translate({x} {y})"><rect width="{size}" height="{size}" rx="{size*.08:.1f}" fill="{bg}"/><g transform="translate({2*s:.2f} {2*s:.2f}) scale({s:.3f})" fill="{fg}" shape-rendering="crispEdges">{QR_RECTS[1]}</g>'
    if logo:
        c = size / 2; r = size * .13
        out += f'<rect x="{c-r}" y="{c-r}" width="{2*r}" height="{2*r}" rx="{r*.3:.1f}" fill="{bg}"/><path d="M{c-r*.45:.1f} {c-r*.55:.1f}V{c+r*.35:.1f}H{c+r*.55:.1f}Z" fill="#FF5A1F"/>'
    return out + '</g>'

def illus(kind, lang):
    L = lambda me, en: me if lang == 'me' else en
    W = '<svg viewBox="0 0 600 440" role="img" aria-label="{}" class="ill">'.format
    base = '<rect width="600" height="440" rx="24" fill="#141B22"/><circle cx="520" cy="70" r="120" fill="#0057FF" opacity=".12"/><circle cx="60" cy="420" r="140" fill="#FF5A1F" opacity=".10"/>'
    browser = lambda x, y, w, h, inner, url='bokalab.me': f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="14" fill="#F4F7FA"/><rect width="{w}" height="30" rx="14" fill="#E3E9EF"/><rect y="16" width="{w}" height="14" fill="#E3E9EF"/><circle cx="18" cy="15" r="5" fill="#FF5A1F"/><circle cx="34" cy="15" r="5" fill="#FFB627"/><circle cx="50" cy="15" r="5" fill="#2EC4B6"/><rect x="70" y="8" width="{min(220,w-90)}" height="14" rx="7" fill="#fff"/><text x="82" y="19" font-size="9" fill="#5B7083" font-family="Inter,sans-serif">{url}</text><g transform="translate(0 30)">{inner}</g></g>'
    phone = lambda x, y, inner, w=150, h=300: f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="24" fill="#0B1E33"/><rect x="7" y="7" width="{w-14}" height="{h-14}" rx="18" fill="#fff"/><rect x="{w/2-22}" y="12" width="44" height="7" rx="3.5" fill="#0B1E33"/><g transform="translate(7 26)">{inner}</g></g>'
    bars = lambda x, y, ws, c='#C9D4DF', h=8, gap=14: ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>' for i, w in enumerate(ws))
    if kind == 'web':
        inner = f'<rect x="20" y="20" width="200" height="16" rx="5" fill="#0B1E33"/><rect x="20" y="42" width="160" height="16" rx="5" fill="#0B1E33"/>{bars(20, 72, [210, 180, 150])}<rect x="20" y="120" width="110" height="30" rx="10" fill="#FF5A1F"/><rect x="250" y="16" width="160" height="140" rx="14" fill="url(#sea)"/><circle cx="370" cy="52" r="16" fill="#FFE14D"/><path d="M250 140 L300 95 L330 120 L360 98 L410 140 V142 Q410 156 396 156 H264 Q250 156 250 142 Z" fill="#0B3B7A" opacity=".6"/>' + ''.join(f'<rect x="{20+i*134}" y="176" width="122" height="66" rx="10" fill="#E3E9EF"/><rect x="{32+i*134}" y="188" width="30" height="30" rx="8" fill="{c}"/>' for i, c in enumerate(['#0057FF', '#FF5A1F', '#2EC4B6']))
        ph = f'<rect x="10" y="6" width="110" height="10" rx="4" fill="#0B1E33"/><rect x="10" y="22" width="80" height="10" rx="4" fill="#0B1E33"/><rect x="10" y="42" width="116" height="80" rx="10" fill="url(#sea)"/>{bars(10, 132, [110, 90, 100], h=6, gap=12)}<rect x="10" y="176" width="116" height="26" rx="9" fill="#25D366"/><rect x="10" y="208" width="116" height="26" rx="9" fill="#FF5A1F"/>'
        return W(L('Ilustracija: web sajt na računaru i telefonu', 'Illustration: website on desktop and phone')) + base + browser(36, 60, 430, 300, inner) + phone(410, 110, ph, 140, 280) + '</svg>'
    if kind == 'design':
        sw = ''.join(f'<rect x="{40+i*58}" y="300" width="48" height="48" rx="12" fill="{c}"/>' for i, c in enumerate(['#0B1E33', '#0057FF', '#2EF2FF', '#FF5A1F', '#FFE14D']))
        return W(L('Ilustracija: web dizajn, paleta boja i raspored stranice', 'Illustration: web design with colour palette and layout')) + base + browser(40, 50, 300, 220, f'<rect x="16" y="16" width="268" height="80" rx="10" fill="url(#sea)"/>{bars(16, 110, [180, 140], c="#0B1E33", h=10, gap=18)}<rect x="16" y="150" width="84" height="26" rx="9" fill="#FF5A1F"/>') + sw + '<g transform="translate(370 50)"><rect width="190" height="300" rx="18" fill="#232C36" stroke="#38434F"/><text x="24" y="88" font-family="Montserrat,sans-serif" font-weight="800" font-size="64" fill="#fff">Aa</text><text x="24" y="118" font-family="Inter,sans-serif" font-size="13" fill="#A9B7C6">Montserrat · Inter</text>' + bars(24, 146, [140, 110, 126], c='#38434F') + '<rect x="24" y="200" width="142" height="36" rx="12" fill="url(#sun)"/><rect x="24" y="246" width="142" height="36" rx="12" fill="none" stroke="#38434F" stroke-width="2"/></g></svg>'
    if kind == 'redesign':
        old = f'<rect x="12" y="12" width="236" height="22" fill="#B9B9B9"/><rect x="12" y="42" width="70" height="150" fill="#D6D6D6"/>{bars(92, 46, [150, 140, 156, 120, 150, 130, 100], c="#C4C4C4", h=6, gap=12)}<rect x="92" y="140" width="80" height="50" fill="#BDBDBD"/>'
        new = f'<rect x="14" y="14" width="150" height="14" rx="5" fill="#0B1E33"/><rect x="14" y="34" width="110" height="14" rx="5" fill="#0B1E33"/><rect x="14" y="60" width="74" height="22" rx="8" fill="#FF5A1F"/><rect x="14" y="94" width="232" height="96" rx="12" fill="url(#sea)"/><circle cx="214" cy="120" r="12" fill="#FFE14D"/>'
        return W(L('Ilustracija: stari i novi izgled sajta nakon redizajna', 'Illustration: old and new website after redesign')) + base + '<g opacity=".85">' + browser(30, 90, 260, 230, old, 'stari-sajt.me') + '</g>' + browser(310, 70, 260, 250, new, 'novi-sajt.me') + f'<text x="160" y="360" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="700" font-size="16" fill="#A9B7C6">{L("Prije", "Before")}</text><text x="440" y="360" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="16" fill="#FFB627">{L("Poslije", "After")}</text><path d="M276 210 h28" stroke="#FFB627" stroke-width="4" stroke-linecap="round"/><path d="M296 200 l10 10 -10 10" fill="none" stroke="#FFB627" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    if kind == 'restaurant':
        inner = f'<rect width="430" height="150" fill="#8A3B12"/><circle cx="330" cy="80" r="46" fill="#F4E6D0"/><circle cx="330" cy="80" r="30" fill="#E07A3F"/><circle cx="318" cy="70" r="7" fill="#7BAF4A"/><circle cx="340" cy="88" r="6" fill="#C0392B"/><rect x="24" y="40" width="190" height="18" rx="5" fill="#fff"/><rect x="24" y="66" width="140" height="18" rx="5" fill="#fff"/><rect x="24" y="100" width="100" height="28" rx="10" fill="#FFB627"/>' + ''.join(f'<rect x="{20+i*136}" y="168" width="122" height="74" rx="10" fill="#F4E6D0"/><circle cx="{50+i*136}" cy="196" r="16" fill="#E07A3F"/>{bars(74+i*136, 186, [54, 40], c="#C9B79F", h=6, gap=12)}' for i in range(3))
        ph = '<rect x="10" y="4" width="70" height="10" rx="4" fill="#8A3B12"/>' + ''.join(f'<rect x="10" y="{24+i*46}" width="116" height="38" rx="9" fill="#F4E6D0"/><circle cx="28" cy="{43+i*46}" r="11" fill="#E07A3F"/><rect x="46" y="{36+i*46}" width="50" height="6" rx="3" fill="#8A3B12"/><rect x="46" y="{46+i*46}" width="32" height="6" rx="3" fill="#C9B79F"/><text x="122" y="{47+i*46}" text-anchor="end" font-size="9" font-family="Montserrat,sans-serif" font-weight="700" fill="#8A3B12">{p}</text>' for i, p in enumerate(['12 €', '18 €', '9 €', '6 €']))
        return W(L('Ilustracija: sajt restorana sa menijem na telefonu', 'Illustration: restaurant website with menu on phone')) + base + browser(30, 64, 430, 280, inner, 'restoran.me') + phone(420, 100, ph, 140, 260) + '</svg>'
    if kind == 'hotel':
        inner = f'<rect width="430" height="170" fill="url(#sea)"/><rect x="0" y="120" width="430" height="50" fill="#0B3B7A" opacity=".5"/><rect x="250" y="60" width="140" height="80" rx="8" fill="#F4F7FA"/><rect x="262" y="96" width="116" height="28" rx="6" fill="#C9D4DF"/><rect x="262" y="84" width="40" height="14" rx="5" fill="#fff"/><rect x="306" y="84" width="40" height="14" rx="5" fill="#fff"/><rect x="24" y="40" width="170" height="18" rx="5" fill="#fff"/><rect x="24" y="66" width="120" height="18" rx="5" fill="#fff"/>' + f'<g transform="translate(20 186)"><rect width="390" height="56" rx="12" fill="#fff" stroke="#E3E9EF"/><text x="16" y="24" font-size="10" fill="#5B7083" font-family="Inter,sans-serif">{L("Dolazak", "Check-in")}</text><text x="16" y="42" font-size="13" font-weight="700" fill="#0B1E33" font-family="Montserrat,sans-serif">12.07.</text><text x="120" y="24" font-size="10" fill="#5B7083" font-family="Inter,sans-serif">{L("Odlazak", "Check-out")}</text><text x="120" y="42" font-size="13" font-weight="700" fill="#0B1E33" font-family="Montserrat,sans-serif">19.07.</text><text x="220" y="24" font-size="10" fill="#5B7083" font-family="Inter,sans-serif">{L("Gosti", "Guests")}</text><text x="220" y="42" font-size="13" font-weight="700" fill="#0B1E33" font-family="Montserrat,sans-serif">2</text><rect x="276" y="12" width="102" height="32" rx="10" fill="#FF5A1F"/><text x="327" y="33" text-anchor="middle" font-size="11" font-weight="700" fill="#fff" font-family="Montserrat,sans-serif">{L("Pošalji upit", "Enquire")}</text></g>'
        return W(L('Ilustracija: sajt za apartmane sa upitom za rezervaciju', 'Illustration: apartment website with booking enquiry')) + base + browser(60, 70, 430, 290, inner, 'vila-boka.me') + '</svg>'
    if kind == 'tourism':
        dots = '<path d="M60 160 C120 60, 220 200, 300 100 S 400 60, 380 160" fill="none" stroke="#FF5A1F" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#FF5A1F" stroke="#fff" stroke-width="3"/>' for x, y in [(60, 160), (300, 100), (380, 160)])
        inner = f'<rect width="430" height="200" fill="#BFE3EE"/><path d="M0 120 Q80 60 150 110 T 300 80 T 430 120 V200 H0Z" fill="#7FB77E"/><path d="M0 150 Q120 120 220 160 T 430 150 V200 H0Z" fill="#5E9C5C"/>{dots}' + ''.join(f'<g transform="translate({20+i*136} 214)"><rect width="122" height="40" rx="10" fill="#fff" stroke="#E3E9EF"/><rect x="10" y="10" width="20" height="20" rx="6" fill="{c}"/><rect x="38" y="12" width="60" height="6" rx="3" fill="#0B1E33"/><rect x="38" y="24" width="40" height="6" rx="3" fill="#C9D4DF"/></g>' for i, c in enumerate(['#0057FF', '#FF5A1F', '#2EC4B6']))
        return W(L('Ilustracija: sajt turističke agencije sa mapom izleta', 'Illustration: travel agency website with tour map')) + base + browser(60, 60, 430, 300, inner, 'izleti-boka.me') + '</svg>'
    if kind in ('qr', 'menu'):
        langs = ''.join(f'<rect x="{10+i*40}" y="4" width="34" height="18" rx="9" fill="{"#0B1E33" if i == 0 else "#E3E9EF"}"/><text x="{27+i*40}" y="17" text-anchor="middle" font-size="9" font-weight="700" font-family="Montserrat,sans-serif" fill="{"#fff" if i == 0 else "#0B1E33"}">{l}</text>' for i, l in enumerate(['ME', 'EN', 'RU']))
        items = ''.join(f'<rect x="10" y="{56+i*44}" width="116" height="36" rx="9" fill="#F4F7FA"/><circle cx="27" cy="{74+i*44}" r="10" fill="{c}"/><rect x="44" y="{66+i*44}" width="46" height="6" rx="3" fill="#0B1E33"/><rect x="44" y="{77+i*44}" width="30" height="5" rx="2.5" fill="#C9D4DF"/><text x="122" y="{78+i*44}" text-anchor="end" font-size="9" font-family="Montserrat,sans-serif" font-weight="700" fill="#0B1E33">{p}</text>' for i, (c, p) in enumerate([('#E07A3F', '14 €'), ('#7BAF4A', '9 €'), ('#C0392B', '16 €'), ('#FFB627', '5 €')]))
        ph = langs + f'<rect x="10" y="30" width="116" height="18" rx="6" fill="{"#FF5A1F" if kind == "menu" else "#0057FF"}"/><text x="68" y="43" text-anchor="middle" font-size="9" font-weight="700" fill="#fff" font-family="Montserrat,sans-serif">{L("Meni", "Menu")}</text>' + items
        tent = f'<g transform="translate(70 120)"><path d="M0 250 L40 0 H200 L240 250 Z" fill="#0B1E33" opacity=".35"/><rect x="20" y="10" width="200" height="250" rx="16" fill="{"#FF5A1F" if kind == "menu" else "#fff"}"/><text x="120" y="48" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="18" fill="{"#fff" if kind == "menu" else "#0B1E33"}">{L("Skeniraj za meni", "Scan for menu")}</text>{qr_block(55, 66, 130, fg="#0B1E33", bg="#fff", logo=(kind == "menu"))}<text x="120" y="232" text-anchor="middle" font-family="Inter,sans-serif" font-size="12" fill="{"#fff" if kind == "menu" else "#5B7083"}">ME · EN · RU</text></g>'
        return W(L('Ilustracija: QR kod na stolu i digitalni meni na telefonu', 'Illustration: table QR code and digital menu on a phone')) + base + '<rect x="0" y="370" width="600" height="70" fill="#2B333D"/>' + tent + phone(380, 70, ph, 150, 300) + '<path d="M318 210 q20 -30 50 -20" fill="none" stroke="#FFB627" stroke-width="3" stroke-dasharray="4 6" stroke-linecap="round"/></svg>'
    if kind == 'seo':
        res = ''.join(f'<g transform="translate(20 {66+i*58})"><rect width="390" height="50" rx="10" fill="{"#E8F1FF" if i == 1 else "#fff"}" stroke="{"#0057FF" if i == 1 else "#E3E9EF"}" stroke-width="{2 if i == 1 else 1}"/><rect x="14" y="10" width="{[150, 190, 130][i]}" height="9" rx="4" fill="{"#0057FF" if i == 1 else "#1A4FB5"}"/><rect x="14" y="26" width="{[260, 300, 220][i]}" height="6" rx="3" fill="#C9D4DF"/><rect x="14" y="36" width="{[200, 240, 160][i]}" height="6" rx="3" fill="#C9D4DF"/></g>' for i in range(3))
        inner = f'<rect x="20" y="16" width="390" height="34" rx="17" fill="#fff" stroke="#E3E9EF"/><circle cx="42" cy="33" r="7" fill="none" stroke="#5B7083" stroke-width="2"/><text x="58" y="38" font-size="12" fill="#0B1E33" font-family="Inter,sans-serif">{L("izrada sajtova Kotor", "web design Kotor")}</text>{res}'
        chart = '<g transform="translate(400 230)"><rect width="170" height="140" rx="16" fill="#232C36" stroke="#38434F"/>' + ''.join(f'<rect x="{20+i*28}" y="{120-h}" width="18" height="{h}" rx="4" fill="url(#sea)"/>' for i, h in enumerate([24, 36, 46, 64, 84])) + '<path d="M24 92 L52 80 L80 70 L108 50 L136 30" fill="none" stroke="#FFB627" stroke-width="3" stroke-linecap="round"/></g>'
        return W(L('Ilustracija: rezultati pretrage i rast posjeta', 'Illustration: search results and traffic growth')) + base + browser(30, 50, 430, 260, inner, 'google.me') + chart + '</svg>'
    if kind == 'logo':
        cards = ''.join(f'<g transform="translate({40+(i%3)*176} {50+(i//3)*176})"><rect width="160" height="160" rx="20" fill="{bg}"/>{m}</g>' for i, (bg, m) in enumerate([
          ('#0B1E33', '<circle cx="80" cy="80" r="40" fill="url(#sun)"/><path d="M50 98 q30 -24 60 0" fill="none" stroke="#0B1E33" stroke-width="8" stroke-linecap="round"/>'),
          ('#fff', '<path d="M50 112 L80 46 L110 112 Z" fill="#0057FF"/><path d="M68 112 L92 70 L116 112 Z" fill="#2EF2FF" opacity=".8"/>'),
          ('#FF5A1F', '<text x="80" y="104" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="64" fill="#fff">B</text>'),
          ('#232C36', '<rect x="46" y="46" width="68" height="68" rx="16" fill="none" stroke="#2EF2FF" stroke-width="8"/><circle cx="80" cy="80" r="12" fill="#FFB627"/>'),
          ('#FFE14D', '<path d="M40 100 q20 -40 40 0 t40 0" fill="none" stroke="#0B1E33" stroke-width="10" stroke-linecap="round"/>'),
          ('#fff', '<path d="M58 44 V112 H112 Z" fill="#0B1E33"/><path d="M52 52 V112 H30 Z" fill="#0B1E33" opacity=".7"/><path d="M28 118 H118 L110 128 H36 Z" fill="#FF5A1F"/>')]))
        return W(L('Ilustracija: primjeri logotipa i vizuelnog identiteta', 'Illustration: logo and visual identity examples')) + base + cards + '</svg>'
    if kind == 'photo':
        cam = '<g transform="translate(330 150)"><rect width="210" height="140" rx="22" fill="#0B1E33"/><rect x="24" y="-18" width="60" height="26" rx="8" fill="#0B1E33"/><circle cx="110" cy="72" r="50" fill="#232C36" stroke="#38434F" stroke-width="6"/><circle cx="110" cy="72" r="30" fill="url(#sea)"/><circle cx="98" cy="60" r="8" fill="#fff" opacity=".6"/><circle cx="182" cy="26" r="8" fill="#FF5A1F"/></g>'
        frames = '<g transform="translate(50 80) rotate(-6)"><rect width="230" height="170" rx="10" fill="#fff"/><rect x="10" y="10" width="210" height="130" rx="6" fill="#8A3B12"/><circle cx="115" cy="75" r="44" fill="#F4E6D0"/><circle cx="115" cy="75" r="28" fill="#E07A3F"/><circle cx="104" cy="66" r="6" fill="#7BAF4A"/></g><g transform="translate(90 230) rotate(4)"><rect width="200" height="140" rx="10" fill="#fff"/><rect x="10" y="10" width="180" height="100" rx="6" fill="url(#sky)"/><rect x="10" y="80" width="180" height="30" fill="url(#sea)"/></g>'
        play = '<g transform="translate(470 330)"><circle r="34" fill="#FF5A1F"/><path d="M-10 -16 L18 0 L-10 16Z" fill="#fff"/></g>'
        return W(L('Ilustracija: fotografisanje hrane i prostora i video montaža', 'Illustration: food and venue photography and video editing')) + base + frames + cam + play + '</svg>'
    return ''

# ───────────────────────── POMOĆNE FUNKCIJE ─────────────────────────
class Ctx:
    def __init__(self, path, lang): self.path, self.lang = path, lang
    def u(self, target):
        """Relativni link od trenutne stranice do ciljne putanje (radi na bilo kom hostingu)."""
        if target.startswith(('http', 'mailto:', 'tel:', 'viber:', '#')): return target
        anchor = ''
        if '#' in target: target, anchor = target.split('#', 1); anchor = '#' + anchor
        depth = self.path.count('/')
        rel = '../' * depth + target
        if PREVIEW and (target == '' or target.endswith('/')): rel += 'index.html'
        return (rel or './') + anchor

def channels(c, cls='', usl=''):
    t = T[c.lang]; du = f' data-usluga="{esc(usl)}"' if usl else ''
    return f'''<div class="chan {cls}">
  <a class="ch wa" data-ch="wa"{du} href="https://wa.me/{PHONE_DIGITS}" target="_blank" rel="noopener">{IC['wa']}<span><b>WhatsApp</b><small>{t['wa_sub']}</small></span></a>
  <a class="ch vb" data-ch="viber"{du} href="viber://chat?number=%2B{PHONE_DIGITS}">{IC['viber']}<span><b>Viber</b><small>{t['vb_sub']}</small></span></a>
  <a class="ch tl" href="tel:{PHONE}">{IC['tel']}<span><b>{t['call']}</b><small>{PHONE_NICE}</small></span></a>
  <a class="ch ml" data-ch="gmail"{du} href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={EMAIL}" target="_blank" rel="noopener">{IC['mail']}<span><b>{t['email']}</b><small>{EMAIL}</small></span></a>
</div>'''

def hours(c):
    t = T[c.lang]
    return f'''<div class="hours" data-hours>
  <div class="hh">{IC['clock']}<b>{t['hours']}</b><span class="st" data-status></span></div>
  <dl>
    <div data-d="1,2,3,4,5"><dt>{t['mf']}</dt><dd>9:00 – 16:00</dd></div>
    <div data-d="6"><dt>{t['sat']}</dt><dd>9:00 – 12:00</dd></div>
    <div data-d="0"><dt>{t['sun']}</dt><dd>{t['closed']} <small>{t['closed_note']}</small></dd></div>
  </dl>
</div>'''

def options(c, selected=''):
    t = T[c.lang]
    opts = [s[c.lang]['usluga'] for s in SERVICES]
    extra = ['Online prodavnica', 'Mobilna aplikacija', 'Održavanje sajta'] if c.lang == 'me' else ['Online shop', 'Mobile app', 'Website maintenance']
    seen, out = set(), []
    for o in opts + extra + [t['other_opt']]:
        if o in seen: continue
        seen.add(o); out.append(f'<option{" selected" if o == selected else ""}>{esc(o)}</option>')
    return ''.join(out)

def composer(c, budget=False, rows=3):
    t = T[c.lang]
    b = f'<label>{t["f_budget"]}<select name="budzet">{"".join(f"<option>{x}</option>" for x in t["budgets"])}</select></label>' if budget else ''
    need = f'<label>{t["f_need"]}<select name="usluga">{options(c)}</select></label>'
    row2 = f'<div class="f2">{need}{b}</div>' if budget else need
    return f'''<div class="mform" data-composer>
    <div class="f2"><label>{t['f_name']}<input name="ime" autocomplete="name" required></label><label><span>{t['f_phone']} <small>{t['f_opt']}</small></span><input name="telefon" type="tel" autocomplete="tel"></label></div>
    {row2}
    <label>{t['f_msg']}<textarea name="poruka" rows="{rows}" placeholder="{esc(t['f_ph'])}"></textarea></label>
  </div>'''

def modal(c):
    t = T[c.lang]
    return f'''<dialog id="ponuda" aria-labelledby="pTitle">
  <form method="dialog" class="mclose"><button aria-label="{t['close']}">✕</button></form>
  <h2 id="pTitle">{t['modal_title']}</h2>
  <p class="msub">{t['modal_sub']}</p>
  {composer(c)}
  <p class="mlab">{t['send_via']}</p>
  {channels(c, 'm')}
  <p class="mhint">{t['mail_hint']} <a href="#" data-ch="mailto">{t['mail_other']}</a></p>
  <div class="toast" data-toast role="status" aria-live="polite"></div>
</dialog>
<a class="fab" href="https://wa.me/{PHONE_DIGITS}" target="_blank" rel="noopener" aria-label="WhatsApp">{IC['wa']}</a>'''

def header(c, alt_path):
    t, b = T[c.lang], BASE[c.lang]
    cur = c.path
    def nl(key, label):
        p = b[key]; on = (cur == p) if key == 'home' else cur.startswith(p) and not (key == 'services' and cur.startswith(svc_path('qr', c.lang)))
        return f'<a href="{c.u(p)}"{" class=\"on\" aria-current=\"page\"" if on else ""}>{label}</a>'
    dd = ''.join(f'<a href="{c.u(svc_path(s["id"], c.lang))}"><span class="di" style="background:var(--g-{GRAD[s["id"]]})">{sicon(s["id"])}</span>{s[c.lang]["nav"]}</a>' for s in SERVICES)
    sv_on = cur.startswith(b['services']) and not cur.startswith(svc_path('qr', c.lang))
    qr_on = cur.startswith(svc_path('qr', c.lang))
    links = (f'<div class="dd"><a href="{c.u(b["services"])}"{" class=\"on\"" if sv_on else ""}>{t["services"]}</a><button class="ddb" type="button" aria-label="{t["services"]}" aria-expanded="false">{IC["chev"]}</button><div class="ddp">{dd}</div></div>'
             f'<a href="{c.u(svc_path("qr", c.lang))}"{" class=\"on\" aria-current=\"page\"" if qr_on else ""}>{t["qr"]}</a>'
             + nl('work', t['work']) + (nl('blog', t['blog']) if c.lang == 'me' else '') + nl('about', t['about']) + nl('contact', t['contact']))
    other = 'en' if c.lang == 'me' else 'me'
    return f'''<div class="promo"><a href="{c.u(b['services'] + '#jezici')}">{t['promo']}</a></div>
<header><nav class="nav" aria-label="{t['services']}">
  <a href="{c.u(b['home'])}" class="brand" aria-label="BokaLab {t['home']}"><img src="{c.u('assets/img/logo.svg')}" alt="BokaLab.me" width="176" height="52"></a>
  <div class="links">{links}</div>
  <a class="lang-sw" href="{c.u(alt_path)}" hreflang="{T[other]['hl']}" lang="{T[other]['hl']}" title="{t['other_label']}">{t['other']}</a>
  <button class="btn p" type="button" data-ponuda>{t['cta']}</button>
</nav></header>'''

def footer(c):
    t, b = T[c.lang], BASE[c.lang]
    pages = [('home', t['home']), ('services', t['services']), ('work', t['work'])] + ([('blog', t['blog'])] if c.lang == 'me' else []) + [('about', t['about']), ('contact', t['contact'])]
    return f'''<footer class="band"><div class="w">
  <div class="ft">
    <div><img src="{c.u('assets/img/logo-full.svg')}" alt="BokaLab.me Web Design Studio" width="126" height="98" loading="lazy" decoding="async"><p>{t['foot_about']}</p></div>
    <div><h2 class="fh">{t['foot_services']}</h2><ul>{''.join(f'<li><a href="{c.u(svc_path(s["id"], c.lang))}">{s[c.lang]["nav"]}</a></li>' for s in SERVICES)}</ul></div>
    <div><h2 class="fh">{t['foot_pages']}</h2><ul>{''.join(f'<li><a href="{c.u(b[k])}">{n}</a></li>' for k, n in pages)}</ul></div>
    <div><h2 class="fh">{t['contact']}</h2><ul>
      <li><a href="tel:{PHONE}">{PHONE_NICE}</a></li>
      <li><a href="https://wa.me/{PHONE_DIGITS}" target="_blank" rel="noopener">WhatsApp</a> · <a href="viber://chat?number=%2B{PHONE_DIGITS}">Viber</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{t['loc']}</li></ul>
      <h2 class="fh" style="margin-top:22px">{t['hours']}</h2><ul>{''.join(f'<li>{h}</li>' for h in t['foot_hours'])}</ul></div>
  </div>
  <div class="copy"><span>{t['copy']}</span><span>Kotor · Tivat · Herceg Novi · Budva · Bar · Podgorica</span></div>
</div></footer>'''

def crumbs_html(c, crumbs):
    t = T[c.lang]
    parts = [f'<a href="{c.u(BASE[c.lang]["home"])}">{t["home"]}</a>'] + [f'<a href="{c.u(p)}">{esc(n)}</a>' for n, p in crumbs[:-1]] + [f'<span aria-current="page">{esc(crumbs[-1][0])}</span>']
    return f'<nav class="crumbs" aria-label="{t["crumbs"]}">{" / ".join(parts)}</nav>'

def picture(c, img, alt, sizes='(max-width:700px) 100vw, 600px', lazy=True):
    p = lambda ext, w: c.u(f'assets/img/projekti/{img}-{w}.{ext}')
    return (f'<picture><source type="image/webp" srcset="{p("webp", 640)} 640w, {p("webp", 1200)} 1200w" sizes="{sizes}">'
            f'<img src="{p("jpg", 640)}" srcset="{p("jpg", 640)} 640w, {p("jpg", 1200)} 1200w" sizes="{sizes}" alt="{esc(alt)}" width="1200" height="750"{" loading=\"lazy\" decoding=\"async\"" if lazy else ""}></picture>')

def pcard(c, pid, big=False, hlevel='h3'):
    p, t = PROJ[pid], T[c.lang]; d = p[c.lang]
    st = f'<span class="badge on">{t["online"]}</span>' if p['live'] else f'<span class="badge wip">{t["wip"]}</span>'
    desc = f'<p class="pd">{d["desc"]}</p>' if big else ''
    alt = (f'Sajt {p["name"]}: {d["kind"]}' if c.lang == 'me' else f'{p["name"]} website: {d["kind"]}')
    return f'''<article class="proj{' big' if big else ''}">
  <a class="shot" href="{p['url']}" target="_blank" rel="noopener"><span class="bar" aria-hidden="true"><i></i><i></i><i></i><em>{p['host']}</em></span>{picture(c, p['img'], alt)}</a>
  <div class="pi"><div class="pt"><{hlevel}>{p['name']}</{hlevel}>{st}</div><small>{d['kind']}</small>{desc}
  <div class="tags">{''.join(f'<span>{x}</span>' for x in d['tags'])}</div>
  <a class="plink" href="{p['url']}" target="_blank" rel="noopener">{t['visit'] if p['live'] else t['preview']} <span class="sr">{p['name']}</span> {IC['arrow']}</a></div>
</article>'''

def svc_card(c, sid, h='h3'):
    s = SVC[sid][c.lang]
    return f'<a class="card svc-c" href="{c.u(svc_path(sid, c.lang))}"><span class="ic" style="background:var(--g-{GRAD[sid]})">{sicon(sid)}</span><{h}>{s["nav"]}</{h}><p>{s["lead"].split(". ")[0].rstrip(".")}.</p><span class="more">{T[c.lang]["read_more"]} {IC["arrow"]}</span></a>'

def faq_html(c, faq, title=None):
    return f'''<div class="faq">{''.join(f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faq))}</div>'''

def faq_ld(faq): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]}

def contact_band(c, usl=''):
    t = T[c.lang]
    return f'''<section class="band" id="ponuda-kanali"><div class="w cband">
  <div><h2>{t['contact_band_t']}</h2><p class="lead">{t['contact_band_p']}</p>{channels(c, '', usl)}</div>
  {hours(c)}
</div></section>'''

def steps(c):
    S = {'me': [('Razgovor', 'Javite nam se porukom ili pozivom. Upoznamo vaš biznis i ciljeve, a vi dobijate besplatnu ponudu sa cijenom i rokom.'), ('Dizajn', 'Pravimo izgled ključnih stranica ili menija i mijenjamo ga dok ne budete zadovoljni.'), ('Izrada', 'Programiramo brz sajt ili meni prilagođen telefonima, na crnogorskom i engleskom, sa SEO podešavanjima.'), ('Objava i održavanje', 'Postavljamo sve online i povezujemo domen i Google alate. Uz održavanje, izmjene sadržaja radimo u roku od 24h.')],
         'en': [('Talk', 'Message or call us. We learn about your business and goals and you get a free quote with price and timeline.'), ('Design', 'We design the key pages or menu and refine them until you are happy.'), ('Build', 'We build a fast, mobile-first site or menu in English and Montenegrin, with SEO set up.'), ('Launch and care', 'We publish everything and connect your domain and Google tools. With maintenance, content changes are done within 24h.')]}[c.lang]
    return '<ol class="steps">' + ''.join(f'<li class="step"><b aria-hidden="true">{i+1}</b><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(S)) + '</ol>'

def lang_band(c):
    L = ['Русский', 'Deutsch', 'Italiano', 'Français', 'Türkçe', 'Español', 'Polski', 'Українська']
    if c.lang == 'me':
        h, p, btn, rows = 'Sajt na više jezika: prvi dodatni jezik besplatno', 'Crnogorski i engleski su uvijek uključeni u cijenu sajta. Prvi dodatni jezik dodajemo besplatno, a svaki sljedeći po promotivnoj cijeni od 15 € (inače 20 €). Idealno za turizam, apartmane, restorane i firme koje rade sa strancima.', 'Zatraži višejezični sajt', [('ME', 'Crnogorski', 'Uključeno'), ('EN', 'Engleski', 'Uključeno')]
        x1, x2, more, offer = 'Prvi dodatni jezik', 'Svaki sljedeći jezik', 'i drugi', 'Akcija'
    else:
        h, p, btn, rows = 'Multilingual websites: first extra language free', 'English and Montenegrin are always included in the website price. We add the first extra language for free and each further one at a promotional €15 (normally €20). Ideal for tourism, apartments, restaurants and businesses serving international guests.', 'Request a multilingual site', [('EN', 'English', 'Included'), ('ME', 'Montenegrin', 'Included')]
        x1, x2, more, offer = 'First extra language', 'Each further language', 'and more', 'Offer'
    usl = 'Novi web sajt' if c.lang == 'me' else 'New website'
    return f'''<section class="band lang" id="jezici"><div class="w langg">
  <div><span class="pill">{offer}</span><h2>{h}</h2><p class="lead">{p}</p>
    <div class="row" style="margin-top:22px"><button class="btn p" type="button" data-ponuda data-usluga="{usl}">{btn}</button></div></div>
  <div class="lcard">{''.join(f'<div class="lrow inc"><span class="lg">{a}</span><span>{b}</span><b>{x}</b></div>' for a, b, x in rows)}
    <div class="lrow extra"><span class="lg plus">+1</span><span>{x1}</span><b><s>20 €</s> <em>0 €</em></b></div>
    <div class="lrow extra"><span class="lg plus">+</span><span>{x2}</span><b><s>20 €</s> <em>15 €</em></b></div>
    <div class="lchips">{''.join(f'<span lang="{lc}">{l}</span>' for l, lc in zip(L, ['ru', 'de', 'it', 'fr', 'tr', 'es', 'pl', 'uk']))}<span>{more}</span></div></div>
</div></section>'''

def scene(c):
    s = SCENE.replace('<g transform="translate(40 120)">', '<g transform="translate(40 120)" data-x>', 1)
    s = re.sub(r'<g transform="translate\(40 120\)" data-x>.*?</g>(?=\s*<g transform="translate\(950)',
      '<g transform="translate(40 120)"><rect width="250" height="150" rx="16" fill="#2B333D" stroke="#3A4552"/>'
      f'<text x="20" y="34" fill="#A9B7C6" font-family="Inter,sans-serif" font-size="14">{"Jezici sajta" if c.lang == "me" else "Site languages"}</text>'
      '<rect x="20" y="52" width="58" height="36" rx="10" fill="#0057FF"/><text x="49" y="76" text-anchor="middle" fill="#fff" font-family="Montserrat,sans-serif" font-weight="800" font-size="16">ME</text>'
      '<rect x="86" y="52" width="58" height="36" rx="10" fill="#0057FF"/><text x="115" y="76" text-anchor="middle" fill="#fff" font-family="Montserrat,sans-serif" font-weight="800" font-size="16">EN</text>'
      '<rect x="152" y="52" width="78" height="36" rx="10" fill="none" stroke="#FF5A1F" stroke-width="2" stroke-dasharray="5 4"/><text x="191" y="76" text-anchor="middle" fill="#FFB627" font-family="Montserrat,sans-serif" font-weight="800" font-size="16">+ RU</text>'
      f'<text x="20" y="124" fill="#A9B7C6" font-family="Inter,sans-serif" font-size="13">{"Prvi dodatni jezik gratis" if c.lang == "me" else "First extra language free"}</text></g>', s, flags=re.S)
    if c.lang == 'en': s = s.replace('Nova rezervacija', 'New booking').replace('Paleta brenda', 'Brand palette')
    # QR kartica umjesto palete: ističe QR menije
    s = re.sub(r'<g transform="translate\(1010 110\)">.*?</g>', f'<g transform="translate(1010 92)"><rect width="190" height="176" rx="16" fill="#2B333D" stroke="#3A4552"/>{qr_block(45, 18, 100)}<text x="95" y="150" text-anchor="middle" fill="#A9B7C6" font-family="Inter,sans-serif" font-size="13">{"QR meni" if c.lang == "me" else "QR menu"}</text></g>', s, flags=re.S)
    return s.replace('aria-hidden="true"', f'role="img" aria-label="{"Ilustracija: Boka Kotorska na ekranu računara, sa jedrilicom, jezicima sajta i QR menijem" if c.lang == "me" else "Illustration: the Bay of Kotor on a computer screen with a sailboat, site languages and a QR menu"}"', 1)

# ───────────────────────── SCHEMA.ORG ─────────────────────────
ORG_ID = SITE + '#organization'
AREAS = ['Kotor', 'Tivat', 'Herceg Novi', 'Budva', 'Bar', 'Ulcinj', 'Cetinje', 'Podgorica', 'Nikšić']
def org():
    return {"@type": "ProfessionalService", "@id": ORG_ID, "name": "BokaLab", "alternateName": "BokaLab.me",
      "description": "Kreativni digitalni studio iz Boke Kotorske: izrada web sajtova, web dizajn, QR meniji, SEO optimizacija i dizajn logotipa za firme u Crnoj Gori.",
      "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "android-chrome-512x512.png", "width": 512, "height": 512}, "image": SITE + "og-image.png",
      "telephone": PHONE, "email": EMAIL,
      "address": {"@type": "PostalAddress", "addressRegion": "Boka Kotorska", "addressCountry": "ME"},
      "areaServed": [{"@type": "Country", "name": "Crna Gora"}] + [{"@type": "City", "name": a} for a in AREAS],
      "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "12:00"}],
      "contactPoint": {"@type": "ContactPoint", "telephone": PHONE, "email": EMAIL, "contactType": "customer service", "availableLanguage": ["Serbian", "Montenegrin", "English"]},
      "knowsLanguage": ["sr", "en"],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Usluge", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['me']['nav'], "url": SITE + svc_path(s['id'], 'me')}} for s in SERVICES]}}

def graph(pg):
    url = SITE + pg['path']; lang = T[pg['lang']]
    items = [org(), {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "BokaLab", "inLanguage": ["sr-Latn-ME", "en"], "publisher": {"@id": ORG_ID}}]
    wp = {"@type": pg.get('wptype', 'WebPage'), "@id": url + "#webpage", "url": url, "name": pg['title'], "description": pg['desc'], "inLanguage": lang['html'],
          "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": ORG_ID}, "dateModified": pg.get('date', BUILD_DATE)}
    if pg.get('crumbs'):
        trail = [(T[pg['lang']]['home'], BASE[pg['lang']]['home'])] + pg['crumbs']
        items.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail)]})
        wp["breadcrumb"] = {"@id": url + "#breadcrumb"}
    items.append(wp)
    items += pg.get('ld', [])
    return {"@context": "https://schema.org", "@graph": items}

# ───────────────────────── LAYOUT ─────────────────────────
PAGES = []
def add(**pg): PAGES.append(pg)

def render(pg, alt_paths):
    c = Ctx(pg['path'], pg['lang']); t = T[pg['lang']]
    canon = SITE + pg['path']
    hl = ''
    if alt_paths:
        hl = ''.join(f'<link rel="alternate" hreflang="{T[l]["hl"]}" href="{SITE + p}">' for l, p in alt_paths.items())
        hl += f'<link rel="alternate" hreflang="x-default" href="{SITE + alt_paths.get("me", pg["path"])}">'
    other = 'en' if pg['lang'] == 'me' else 'me'
    switch_to = (alt_paths or {}).get(other, BASE[other]['home'])
    robots = 'noindex, follow' if pg.get('noindex') else 'index, follow, max-image-preview:large, max-snippet:-1'
    og_img = pg.get('og', SITE + 'og-image.png')
    ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA4_ID}",{{anonymize_ip:true}});</script>' if GA4_ID else '')
    gsc = f'<meta name="google-site-verification" content="{esc(GSC_VERIFICATION)}">' if GSC_VERIFICATION else ''
    ld = '' if pg.get('noindex') else f'<script type="application/ld+json">{json.dumps(graph(pg), ensure_ascii=False, separators=(",", ":"))}</script>'
    og_alts = ''.join(f'<meta property="og:locale:alternate" content="{T[l]["locale"]}">' for l in (alt_paths or {}) if l != pg['lang'])
    extra_head = pg.get('head', '')
    return f'''<!doctype html>
<html lang="{t['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(pg['title'])}</title>
<meta name="description" content="{esc(pg['desc'])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">{hl}
<link rel="preload" href="{c.u('assets/fonts/montserrat-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{c.u('assets/fonts/inter-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{c.u('assets/css/style.css')}?v={BUILD_DATE}">
<meta name="theme-color" content="#1B222B">
<meta name="geo.region" content="ME">
<meta name="geo.placename" content="Boka Kotorska">
<meta property="og:type" content="{pg.get('ogtype', 'website')}">
<meta property="og:site_name" content="BokaLab">
<meta property="og:locale" content="{t['locale']}">{og_alts}
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{esc(pg['title'])}">
<meta property="og:description" content="{esc(pg['desc'])}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="BokaLab.me">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{c.u('favicon.ico')}" sizes="48x48">
<link rel="icon" href="{c.u('favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{c.u('apple-touch-icon.png')}">
<link rel="manifest" href="{c.u('site.webmanifest')}">
{gsc}{extra_head}{ld}{ga}
</head>
<body>
<a class="skip" href="#sadrzaj">{t['skip']}</a>
{DEFS}
{header(c, switch_to)}
<main id="sadrzaj">
{pg['body'](c)}
</main>
{footer(c)}
{modal(c)}
<script src="{c.u('assets/js/main.js')}?v={BUILD_DATE}" defer></script>
</body>
</html>
'''

# ───────────────────────── STRANICE ─────────────────────────
def home_body(c):
    me = c.lang == 'me'; t = T[c.lang]
    h1 = 'Izrada sajtova i web dizajn u Crnoj Gori, <span class="gr">iz Boke Kotorske</span>' if me else 'Web design and development in Montenegro, <span class="gr">from the Bay of Kotor</span>'
    lead = ('BokaLab je kreativni digitalni studio. Pravimo brze, moderne web sajtove, QR menije za restorane, kafiće i hotele, i radimo SEO i brending za firme u Kotoru, Tivtu, Budvi, Herceg Novom, Podgorici i širom Crne Gore.' if me else
            'BokaLab is a creative digital studio. We build fast, modern websites, QR code menus for restaurants, cafes and hotels, and handle SEO and branding for businesses in Kotor, Tivat, Budva, Herceg Novi, Podgorica and across Montenegro.')
    quick = 'Ili odmah' if me else 'Or right now'
    trust = (['Crnogorski i engleski uključeni', 'Prilagođeno telefonima', 'SEO za Google od prvog dana', 'Podrška i nakon objave'] if me else ['English and Montenegrin included', 'Built for phones', 'SEO from day one', 'Support after launch'])
    s_h, s_p = ('Usluge', 'Sve što je potrebno da vaša firma izgleda profesionalno na internetu i da je klijenti pronađu na Google-u.') if me else ('Services', 'Everything your business needs to look professional online and be found on Google.')
    qr_h = 'QR meniji za restorane, kafiće i hotele' if me else 'QR code menus for restaurants, cafes and hotels'
    qr_p = ('Gost skenira QR kod na stolu i vidi vaš meni na telefonu, na svom jeziku, sa fotografijama i tačnim cijenama. Cijene mijenjate bez ponovnog štampanja, a meni i QR kod dizajniramo u stilu vašeg lokala.' if me else
            'Guests scan the code on the table and see your menu on their phone, in their language, with photos and current prices. You change prices without reprinting, and we design the menu and QR code in your venue\'s style.')
    qr_li = (['Restorani, konobe i beach barovi', 'Kafići i barovi, karta pića i ponuda dana', 'Hoteli: restoran, bar, bazen i room service', 'Više jezika, alergeni i fotografije jela', 'QR kod sa vašim logom, spreman za štampu'] if me else
             ['Restaurants, konobas and beach bars', 'Cafes and bars: drinks list and daily specials', 'Hotels: restaurant, bar, pool and room service', 'Multiple languages, allergens and food photos', 'QR code with your logo, print-ready'])
    w_h, w_p = ('Naši radovi', 'Sajtovi koje smo napravili za firme iz Boke i Crne Gore.') if me else ('Our work', 'Websites we have built for businesses in the Bay of Kotor and Montenegro.')
    p_h, p_p = ('Kako radimo', 'Jasni koraci, poznata cijena i rok koji se poštuje. Uvijek znate u kojoj je fazi vaš projekat.') if me else ('How we work', 'Clear steps, a known price and deadlines we keep. You always know where your project stands.')
    loc_h = 'Web dizajn za firme širom Crne Gore' if me else 'Web design for businesses across Montenegro'
    loc = (['Sjedište nam je u Boki Kotorskoj, pa najviše radimo sa firmama iz <b>Kotora, Tivta, Herceg Novog i Budve</b>, gdje dobro poznajemo turističku sezonu i potrebe gostiju. Za klijente iz <b>Podgorice, Bara, Ulcinja, Cetinja i Nikšića</b> sve radimo online, brzo i jednostavno.',
            f'Najčešće radimo za <b>turizam i ugostiteljstvo</b>: restorane, kafiće, hotele, apartmane, turističke agencije, rent-a-car i nautičke firme, ali i za male i srednje firme kojima treba profesionalan poslovni sajt. Pogledajte <a href="{c.u(svc_path("web", "me"))}">izradu web sajtova</a>, <a href="{c.u(svc_path("design", "me"))}">web dizajn</a> ili <a href="{c.u(svc_path("seo", "me"))}">SEO optimizaciju</a>.'] if me else
           ['We are based in the Bay of Kotor, so many of our clients are in <b>Kotor, Tivat, Herceg Novi and Budva</b>, where we know the tourist season and guest expectations well. For clients in <b>Podgorica, Bar, Ulcinj and abroad</b> we work fully online.',
            f'Most of our work is for <b>tourism and hospitality</b>: restaurants, cafes, hotels, apartments, travel agencies, rent-a-car and marine businesses, as well as small and medium-sized companies that need a professional website. See <a href="{c.u(svc_path("web", "en"))}">website development</a>, <a href="{c.u(svc_path("design", "en"))}">web design</a> or <a href="{c.u(svc_path("seo", "en"))}">SEO</a>.'])
    blog = ''
    if me:
        blog = f'''<section class="band alt"><div class="w"><div class="head"><h2>Iz bloga</h2><div><p class="lead">Savjeti o sajtovima, QR menijima i SEO-u za firme u Crnoj Gori.</p><a class="more" href="{c.u('blog/')}">Svi članci {IC['arrow']}</a></div></div>
        <div class="cards">{''.join(post_card(c, p) for p in POSTS[:3])}</div></div></section>'''
    return f'''<section class="band hero"><div class="w">
  <div class="htop">
    <h1>{h1}</h1>
    <div><p class="lead">{lead}</p>
      <div class="row" style="margin-top:22px"><button class="btn p" type="button" data-ponuda>{t['cta_long']}</button><a class="btn s" href="{c.u(BASE[c.lang]['work'])}">{w_h}</a></div>
      <p class="quick">{quick}: <a href="https://wa.me/{PHONE_DIGITS}" target="_blank" rel="noopener">WhatsApp</a> · <a href="viber://chat?number=%2B{PHONE_DIGITS}">Viber</a> · <a href="tel:{PHONE}">{PHONE_NICE}</a></p></div>
  </div>
  <div class="scene">{scene(c)}</div>
</div></section>
<section class="trust" aria-label="{'Prednosti' if me else 'Benefits'}"><ul class="w trustg">{''.join(f'<li>{IC["check"]}<span>{x}</span></li>' for x in trust)}</ul></section>
<section class="band alt"><div class="w">
  <div class="head"><h2>{s_h}</h2><div><p class="lead">{s_p}</p><a class="more" href="{c.u(BASE[c.lang]['services'])}">{'Sve usluge' if me else 'All services'} {IC['arrow']}</a></div></div>
  <div class="cards c4">{''.join(svc_card(c, s['id']) for s in SERVICES)}</div>
</div></section>
<section class="band qrband"><div class="w split">
  <div><span class="pill">{'Novo' if me else 'New'}</span><h2 style="margin-top:14px">{qr_h}</h2><p class="lead" style="margin-top:14px">{qr_p}</p>
    <ul class="ticks">{''.join(f'<li>{x}</li>' for x in qr_li)}</ul>
    <div class="row" style="margin-top:24px"><a class="btn p" href="{c.u(svc_path('qr', c.lang))}">{SVC['qr'][c.lang]['nav']}</a><a class="btn s" href="{c.u(svc_path('menu', c.lang))}">{SVC['menu'][c.lang]['nav']}</a></div></div>
  <div class="illw">{illus('qr', c.lang)}</div>
</div></section>
<section class="band"><div class="w">
  <div class="head"><h2>{w_h}</h2><div><p class="lead">{w_p}</p><a class="more" href="{c.u(BASE[c.lang]['work'])}">{'Detalji projekata' if me else 'Project details'} {IC['arrow']}</a></div></div>
  <div class="work">{''.join(pcard(c, p) for p in PROJ)}</div>
</div></section>
{lang_band(c)}
<section class="band"><div class="w"><div class="head"><h2>{p_h}</h2><p class="lead">{p_p}</p></div>{steps(c)}</div></section>
<section class="band alt"><div class="w seo"><h2>{loc_h}</h2><div class="seog">{''.join(f'<p>{x}</p>' for x in loc)}</div></div></section>
{blog}
{contact_band(c)}'''

def post_card(c, p):
    return f'<a class="card post-c" href="{c.u("blog/" + p["slug"] + "/")}"><span class="pmeta">{fmt_date(p["date"])} · {p["read"]} {T["me"]["min_read"]}</span><h3>{esc(p["h1"])}</h3><p>{esc(p["excerpt"])}</p><span class="more">Pročitaj {IC["arrow"]}</span></a>'

def fmt_date(d):
    y, m, dd = d.split('-'); return f'{int(dd)}. {int(m)}. {y}.'

def service_body(sid):
    def body(c):
        s = SVC[sid]; d = s[c.lang]; t = T[c.lang]; me = c.lang == 'me'
        ex = ''
        if s['examples']:
            ex = f'<section class="band"><div class="w"><h2 class="sh">{t["examples"]}</h2><div class="work{" one" if len(s["examples"]) == 1 else ""}">{"".join(pcard(c, p, len(s["examples"]) == 1) for p in s["examples"])}</div></div></section>'
        types = ''
        if d.get('qr_types'):
            types = f'<section class="band"><div class="w"><h2 class="sh">{"Za koga pravimo QR menije" if me else "Who our QR menus are for"}</h2><div class="cards c4">{"".join(f"<div class=card><h3>{h}</h3><p>{p}</p></div>" for h, p in d["qr_types"])}</div></div></section>'
        extra = ''
        if d.get('extra'):
            h, ps = d['extra']
            extra = f'<section class="band"><div class="w seo"><h2>{h}</h2><div class="seog">{"".join(f"<p>{p}</p>" for p in ps)}</div></div></section>'
        note = ''
        if d.get('note'):
            note = f'<div class="notebox"><b>{d["note"][0]}</b><p>{d["note"][1]}</p></div>'
        rel = ''.join(svc_card(c, r) for r in s['related'])
        crumbs = [(t['services'], BASE[c.lang]['services']), (d['nav'], svc_path(sid, c.lang))]
        return f'''<section class="band pghead svc-hero"><div class="w split">
  <div>{crumbs_html(c, crumbs)}<h1>{d['h1']}</h1><p class="lead" style="margin-top:16px">{d['lead']}</p>
    <div class="row" style="margin-top:24px"><button class="btn p" type="button" data-ponuda data-usluga="{esc(d['usluga'])}">{t['cta_long']}</button><a class="btn s wa-btn" data-ch="wa" data-usluga="{esc(d['usluga'])}" href="https://wa.me/{PHONE_DIGITS}" target="_blank" rel="noopener">{IC['wa']} WhatsApp</a></div></div>
  <div class="illw">{illus(s['illus'], c.lang)}</div>
</div></section>
<section class="band"><div class="w intro2">
  <div class="prose">{''.join(f'<p>{p}</p>' for p in d['intro'])}{note}</div>
  <aside class="card incl"><h2 class="h3">{t['includes']}</h2><ul class="ticks">{''.join(f'<li>{x}</li>' for x in d['includes'])}</ul></aside>
</div></section>
<section class="band alt"><div class="w"><h2 class="sh">{t['benefits']}</h2><div class="cards {'c3' if len(d['benefits']) % 3 == 0 else 'c4' if len(d['benefits']) == 4 else ''}">{''.join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in d['benefits'])}</div></div></section>
{types}{extra}{ex}
<section class="band alt"><div class="w"><h2 class="sh">{t['process']}</h2>{steps(c)}</div></section>
<section class="band"><div class="w faqg"><div><h2>{t['faq']}</h2><p class="lead" style="margin-top:14px">{'Imate drugo pitanje? Pišite nam na WhatsApp ili Viber.' if me else 'Another question? Message us on WhatsApp or Viber.'}</p></div>{faq_html(c, d['faq'])}</div></section>
<section class="band alt"><div class="w"><h2 class="sh">{t['related']}</h2><div class="cards c4">{rel}</div></div></section>
{contact_band(c, d['usluga'])}'''
    return body

def services_body(c):
    me = c.lang == 'me'; t = T[c.lang]
    if me:
        intro = ('Usluge: izrada sajtova, QR meniji, SEO i brending', 'Od web sajta i QR menija do SEO optimizacije, logoa i fotografisanja. Izaberite uslugu za detalje. Cijena se dogovara za svaki projekat, a ponuda je besplatna.')
        incl_h, incl = 'Uključeno u svaki sajt', ['Dizajn prilagođen vašem brendu', 'Prilagođavanje telefonima i tabletima', 'Crnogorski i engleski jezik', 'Kontakt, WhatsApp i Viber dugmad', 'Osnovna SEO optimizacija i sitemap', 'SSL sertifikat (https)', 'Povezivanje Google Search Console i Analytics']
        care_h, care_p = 'Godišnje održavanje i izmjene u roku od 24h', 'Uz godišnje održavanje ne morate brinuti o sajtu. Pošaljete nam šta želite da promijenite ili dodate, tekst, fotografiju, cijenu ili novu stavku u meniju, i to je urađeno u roku od 24 sata. Cijena održavanja zavisi od dizajna i zahtjevnosti sajta.'
        care = ['Izmjene i dopune sadržaja u roku od 24h', 'Ažuriranja i sigurnosne kopije', 'Praćenje rada sajta', 'Podrška preko WhatsApp-a, Vibera i emaila']
        panel_h, panel_p = 'Administratorski panel (posebno se naplaćuje)', 'Ako želite da sami mijenjate sadržaj, možemo napraviti administratorski panel za uređivanje tekstova, slika, cijena ili menija. To više nije običan sajt, pa se panel naplaćuje posebno, prema obimu.'
        more = [('shop', 'Online prodavnice', 'Prodaja 24 sata dnevno, sa kartičnim plaćanjem, pouzećem i praćenjem porudžbina.'), ('app', 'Mobilne aplikacije', 'Aplikacije za iOS i Android za rezervacije, lojalnost kupaca ili interne potrebe.'), ('care', 'Održavanje sajtova', 'Izmjene sadržaja u roku od 24h, ažuriranja i sigurnosne kopije, dok se vi bavite poslom.')]
        faq = [('Koliko košta izrada sajta?', 'Cijena se dogovara za svaki projekat i zavisi od broja stranica, funkcija i dizajna. Pišite nam i dobićete besplatnu ponudu sa tačnom cijenom i rokom, obično u roku od jednog radnog dana.'),
               ('Šta se naplaćuje posebno?', 'Administratorski panel za samostalno uređivanje, fotografisanje i video montaža, dodatne funkcije poput online plaćanja i godišnje održavanje. Prvi dodatni jezik je besplatan, a svaki sljedeći 15 € (promotivna cijena).'),
               ('Ko mijenja sadržaj nakon objave?', 'Izmjene su uključene u godišnje održavanje: pošaljete nam šta želite da promijenite ili dodate i to je urađeno u roku od 24 sata. Ako želite da sami uređujete sadržaj, pravimo administratorski panel uz posebnu naplatu.'),
               ('Da li pravite i QR menije bez sajta?', 'Da. QR meni je samostalna usluga za restorane, kafiće, barove i hotele, a može se povezati i sa sajtom.')]
        more_h = 'Još usluga'
    else:
        intro = ('Services: websites, QR menus, SEO and branding', 'From websites and QR menus to SEO, logos and photography. Pick a service for details. Prices are agreed per project and the quote is free.')
        incl_h, incl = 'Included in every website', ['Design tailored to your brand', 'Optimised for phones and tablets', 'English and Montenegrin', 'Contact, WhatsApp and Viber buttons', 'On-page SEO and sitemap', 'SSL certificate (https)', 'Google Search Console and Analytics setup']
        care_h, care_p = 'Annual maintenance and changes within 24h', 'With annual maintenance you never have to worry about your site. Send us what you want changed or added, a text, a photo, a price or a new menu item, and it is done within 24 hours. The maintenance price depends on the design and complexity of the site.'
        care = ['Content changes and additions within 24h', 'Updates and backups', 'Uptime monitoring', 'Support via WhatsApp, Viber and email']
        panel_h, panel_p = 'Admin panel (charged separately)', 'If you want to edit content yourself, we can build an admin panel for texts, images, prices or menus. That is no longer a simple website, so the panel is charged separately, depending on scope.'
        more = [('shop', 'Online shops', 'Sell around the clock with card payments, cash on delivery and order tracking.'), ('app', 'Mobile apps', 'iOS and Android apps for bookings, loyalty or internal use.'), ('care', 'Website maintenance', 'Content changes within 24h, updates and backups while you run your business.')]
        faq = [('How much does a website cost?', 'Prices are agreed per project and depend on the number of pages, features and design. Message us for a free quote with an exact price and timeline, usually within one working day.'),
               ('What is charged separately?', 'An admin panel for self-editing, photography and video editing, extra features such as online payments, and annual maintenance. The first extra language is free and each further one is €15 (promotional price).'),
               ('Who updates the content after launch?', 'Changes are included in annual maintenance: send us what you want changed or added and it is done within 24 hours. If you want to edit content yourself, we build an admin panel for an extra fee.'),
               ('Do you make QR menus without a website?', 'Yes. QR menus are a standalone service for restaurants, cafes, bars and hotels, and can also link to your website.')]
        more_h = 'More services'
    plans = [f'<div class="plan"><h3>{incl_h}</h3><ul class="ticks">{"".join(f"<li>{x}</li>" for x in incl)}</ul></div>',
             f'<div class="plan hi"><h3>{care_h}</h3><p class="who">{care_p}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in care)}</ul><button class="btn p" type="button" data-ponuda>{t["cta"]}</button></div>',
             f'<div class="plan"><h3>{panel_h}</h3><p class="who">{panel_p}</p></div>']
    plans_h = 'Šta dobijate i kako održavamo sajt' if me else 'What you get and how we maintain your site'
    plans_p = 'Bez cjenovnika napamet: cijenu dogovaramo prema vašim potrebama, a ponuda je besplatna i bez obaveze.' if me else 'No one-size price list: we agree the price based on your needs, and the quote is free and without obligation.'
    note = ''
    crumbs = [(t['services'], BASE[c.lang]['services'])]
    return f'''<section class="band pghead"><div class="w">{crumbs_html(c, crumbs)}<h1>{intro[0]}</h1><p class="lead">{intro[1]}</p></div></section>
<section class="band"><div class="w"><div class="cards c4">{''.join(svc_card(c, s['id'], 'h2') for s in SERVICES)}</div></div></section>
<section class="band alt" id="cijene"><div class="w"><div class="head"><h2>{plans_h}</h2><p class="lead">{plans_p}</p></div><div class="price">{''.join(plans)}</div></div></section>
{lang_band(c)}
<section class="band"><div class="w"><h2 class="sh">{more_h}</h2><div class="cards">{''.join(f'<div class="card"><span class="ic" style="background:var(--g-sea)">{sicon(k)}</span><h3>{h}</h3><p>{p}</p></div>' for k, h, p in more)}</div></div></section>
<section class="band alt"><div class="w faqg"><div><h2>{t['faq']}</h2></div>{faq_html(c, faq)}</div></section>
{contact_band(c)}''', faq

def work_body(c):
    me = c.lang == 'me'; t = T[c.lang]
    crumbs = [(t['work'], BASE[c.lang]['work'])]
    h1, lead = ('Naši radovi: sajtovi za firme u Crnoj Gori', 'Sajtovi za turizam, ugostiteljstvo i lokalne firme. Kliknite na projekat da otvorite sajt.') if me else ('Our work: websites for businesses in Montenegro', 'Websites for tourism, hospitality and local businesses. Click a project to open the site.')
    cta_h, cta_p = ('Želite ovakav sajt?', 'Recite nam čime se bavite i dobićete besplatan prijedlog i cijenu, obično u roku od jednog radnog dana.') if me else ('Want a site like this?', 'Tell us what you do and you will get a free proposal and price, usually within one working day.')
    return f'''<section class="band pghead"><div class="w">{crumbs_html(c, crumbs)}<h1>{h1}</h1><p class="lead">{lead}</p></div></section>
<section class="band"><div class="w"><div class="work big">{''.join(pcard(c, p, True, 'h2') for p in PROJ)}</div></div></section>
<section class="band"><div class="w"><div class="cta"><div><h2>{cta_h}</h2><p>{cta_p}</p></div><button class="btn p" type="button" data-ponuda>{t['cta']}</button></div></div></section>'''

def about_body(c):
    me = c.lang == 'me'; t = T[c.lang]
    crumbs = [(t['about'], BASE[c.lang]['about'])]
    if me:
        h1 = 'O nama: kreativni digitalni studio iz Boke Kotorske'
        ps = ['BokaLab je kreativni digitalni studio iz Boke Kotorske. Spajamo dobar dizajn i čist kod da bismo firmama u Crnoj Gori dali sajt, digitalni meni i brend kakve imaju velike kompanije.',
              'Radimo direktno sa vama, bez posrednika. Odgovaramo brzo, na WhatsApp-u, Viberu ili telefonom, i ostajemo tu i poslije objave, za izmjene, održavanje i nove ideje.',
              'Naziv dolazi od dvije stvari koje volimo: <b>Boka</b>, odakle smo, i <b>Lab</b>, mjesto gdje se eksperimentiše dok rješenje ne bude baš kako treba.']
        vals = [('Brzina', 'Sajt mora brzo da se učita i na mobilnom internetu. Spor sajt gubi posjetioce i lošije stoji na Google-u.'), ('Jasnoća', 'Posjetilac za nekoliko sekundi treba da shvati čime se bavite i da vas kontaktira jednim klikom.'), ('Iskrenost', 'Poznata cijena, jasni rokovi i sajt koji je vaš. Ne obećavamo prvo mjesto na Google-u, nego mjerljiv napredak.')]
        vh, th = 'Do čega nam je stalo', 'Tehnologije i alati'
    else:
        h1 = 'About us: a creative digital studio from the Bay of Kotor'
        ps = ['BokaLab is a creative digital studio from the Bay of Kotor. We combine good design and clean code to give businesses in Montenegro the kind of website, digital menu and brand that big companies have.',
              'You work with us directly, with no middlemen. We reply quickly on WhatsApp, Viber or by phone, and we stay with you after launch for changes, maintenance and new ideas.',
              'The name combines two things we love: <b>Boka</b>, where we are from, and <b>Lab</b>, a place to experiment until the solution is exactly right.']
        vals = [('Speed', 'A site must load fast, even on mobile data. Slow sites lose visitors and rank lower.'), ('Clarity', 'Visitors should understand what you do within seconds and reach you in one tap.'), ('Honesty', 'Known prices, clear deadlines and a site you own. We do not promise first place on Google, we deliver measurable progress.')]
        vh, th = 'What we care about', 'Technologies and tools'
    tech = ['HTML i CSS' if me else 'HTML & CSS', 'JavaScript', 'React', 'Next.js', 'WordPress', 'WooCommerce', 'Node.js', 'Figma', 'Google Analytics 4', 'Google Search Console', 'Schema.org']
    return f'''<section class="band pghead"><div class="w">{crumbs_html(c, crumbs)}<h1>{h1}</h1></div></section>
<section class="band" style="padding-top:28px"><div class="w split"><div class="prose">{''.join(f'<p>{p}</p>' for p in ps)}</div><div class="illw">{illus('design', c.lang)}</div></div></section>
<section class="band alt"><div class="w"><h2 class="sh">{vh}</h2><div class="cards">{''.join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in vals)}</div></div></section>
<section class="band"><div class="w"><h2 class="sh">{th}</h2><ul class="tech">{''.join(f'<li>{x}</li>' for x in tech)}</ul></div></section>
{contact_band(c)}'''

def contact_body(c):
    me = c.lang == 'me'; t = T[c.lang]
    crumbs = [(t['contact'], BASE[c.lang]['contact'])]
    h1, lead = ('Kontakt i besplatna ponuda', 'Pišite nam ili nas pozovite gdje vam je najlakše. Upite primamo svaki dan, a odgovaramo u radno vrijeme.') if me else ('Contact and free quote', 'Message or call us wherever suits you. We accept enquiries every day and reply during opening hours.')
    ch_h, ch_p = ('Pošaljite upit', 'Popunite polja i izaberite kanal. Poruka se otvara već napisana u WhatsApp-u, Viberu ili Gmail-u, samo je pošaljete.') if me else ('Send an enquiry', 'Fill in the fields and pick a channel. Your message opens ready in WhatsApp, Viber or Gmail, you just press send.')
    other = 'Drugi email' if me else 'Other email'
    return f'''<section class="band pghead"><div class="w">{crumbs_html(c, crumbs)}<h1>{h1}</h1><p class="lead">{lead}</p></div></section>
<section class="band" style="padding-top:28px"><div class="w">{channels(c, 'big')}</div></section>
<section class="band alt"><div class="w ct">
  <div class="card compose"><h2>{ch_h}</h2><p class="msub">{ch_p}</p>{composer(c, rows=5)}
    <div class="sendrow"><button class="btn wa" type="button" data-ch="wa">{IC['wa']} WhatsApp</button><button class="btn vb" type="button" data-ch="viber">{IC['viber']} Viber</button><button class="btn ml" type="button" data-ch="gmail">{IC['mail']} Gmail</button><button class="btn s" type="button" data-ch="mailto">{IC['mail']} {other}</button></div>
    <div class="toast" data-toast role="status" aria-live="polite"></div></div>
  <div class="side">{hours(c)}
    <div class="card info"><div class="ii">{IC['pin']}</div><div><small>{'Lokacija' if me else 'Location'}</small><b>{t['loc']}</b><p>{'Radimo sa klijentima iz cijele Crne Gore i regiona, uživo ili online.' if me else 'We work with clients across Montenegro and abroad, in person or online.'}</p></div></div>
    <div class="card info"><div class="ii">{IC['mail']}</div><div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div></div>
    <div class="card info"><div class="ii">{IC['tel']}</div><div><small>{'Telefon, WhatsApp, Viber' if me else 'Phone, WhatsApp, Viber'}</small><b><a href="tel:{PHONE}">{PHONE_NICE}</a></b></div></div>
  </div>
</div></section>'''

SVC_LINK = re.compile(r'\{(svc|page|post):([\w-]+)\|([^}]+)\}')
def link_tokens(c, s):
    pages = {'kontakt': 'kontakt/', 'usluge': 'usluge/', 'radovi': 'radovi/', 'blog': 'blog/', 'o-nama': 'o-nama/'}
    def rep(m):
        kind, key, text = m.groups()
        href = svc_path(key, 'me') if kind == 'svc' else pages[key] if kind == 'page' else 'blog/' + key + '/'
        return f'<a href="{c.u(href)}">{text}</a>'
    return SVC_LINK.sub(rep, s)

def post_body(p):
    def body(c):
        crumbs = [('Blog', 'blog/'), (p['h1'], 'blog/' + p['slug'] + '/')]
        others = [q for q in POSTS if q['slug'] != p['slug']][:3]
        return f'''<article>
<section class="band pghead"><div class="w narrow">{crumbs_html(c, crumbs)}<h1>{p['h1']}</h1><p class="pmeta">BokaLab · <time datetime="{p['date']}">{fmt_date(p['date'])}</time> · {p['read']} min čitanja</p></div></section>
<section class="band" style="padding-top:28px"><div class="w narrow prose post">{link_tokens(c, p['body'])}
<div class="cta" style="margin-top:40px"><div><h2>Treba vam pomoć?</h2><p>Pišite nam i dobićete besplatnu ponudu, obično u roku od jednog radnog dana.</p></div><button class="btn p" type="button" data-ponuda>Besplatna ponuda</button></div></div></section>
</article>
<section class="band alt"><div class="w"><h2 class="sh">Pročitajte i</h2><div class="cards">{''.join(post_card(c, q) for q in others)}</div></div></section>'''
    return body

def blog_index(c):
    crumbs = [('Blog', 'blog/')]
    return f'''<section class="band pghead"><div class="w">{crumbs_html(c, crumbs)}<h1>Blog: savjeti o sajtovima, QR menijima i SEO-u</h1><p class="lead">Praktični članci za vlasnike restorana, hotela, apartmana i firmi u Crnoj Gori.</p></div></section>
<section class="band"><div class="w"><div class="cards">{''.join(post_card(c, p).replace('<h3>', '<h2 class="h3">').replace('</h3>', '</h2>') for p in POSTS)}</div></div></section>
{contact_band(c)}'''

def nf_body(c):
    return f'''<section class="band pghead"><div class="w"><h1>Stranica nije pronađena</h1><p class="lead">Ova stranica ne postoji ili je premještena. / This page does not exist.</p>
<div class="row" style="margin-top:24px"><a class="btn p" href="/">Početna</a><a class="btn s" href="/usluge/">Usluge</a><a class="btn s" href="/kontakt/">Kontakt</a><a class="btn s" href="/en/">English</a></div></div></section><section class="band"></section>'''

# ── registracija stranica ──
for lang in ('me', 'en'):
    b, t = BASE[lang], T[lang]
    me = lang == 'me'
    add(key='home', lang=lang, path=b['home'], body=home_body, priority='1.0',
        title='Izrada sajtova i web dizajn Crna Gora | QR meniji | BokaLab' if me else 'Web Design & Website Development in Montenegro | BokaLab',
        desc='Izrada web sajtova, web dizajn, QR meniji za restorane i hotele, SEO i logo dizajn. Kreativni digitalni studio iz Boke Kotorske za firme u cijeloj Crnoj Gori.' if me else
             'Websites, web design, QR code menus for restaurants and hotels, SEO and logo design. A creative digital studio from the Bay of Kotor working across Montenegro.')
    sb, sfaq = services_body(Ctx(b['services'], lang))
    add(key='services', lang=lang, path=b['services'], body=lambda c: services_body(c)[0], priority='0.9', wptype='CollectionPage',
        crumbs=[(t['services'], b['services'])], ld=[faq_ld(sfaq)],
        title='Usluge: izrada sajtova, QR meniji i SEO | BokaLab' if me else 'Services: Websites, QR Menus & SEO in Montenegro | BokaLab',
        desc='Izrada sajtova, QR meniji za restorane i hotele, redizajn, SEO optimizacija, logo i fotografisanje. Crnogorski i engleski uključeni, cijena po dogovoru.' if me else
             'Websites, QR menus for restaurants and hotels, redesign, SEO, logo design and photography in Montenegro. English and Montenegrin included, prices on request.')
    for s in SERVICES:
        d = s[lang]; path = svc_path(s['id'], lang)
        service_ld = {"@type": "Service", "@id": SITE + path + "#service", "name": d['h1'], "serviceType": d['nav'], "description": d['desc'], "url": SITE + path,
                      "provider": {"@id": ORG_ID}, "areaServed": {"@type": "Country", "name": "Montenegro"}, "availableLanguage": ["sr", "en"]}
        add(key='svc-' + s['id'], lang=lang, path=path, body=service_body(s['id']), priority='0.9' if s['id'] in ('web', 'qr', 'design') else '0.8',
            crumbs=[(t['services'], b['services']), (d['nav'], path)], ld=[service_ld, faq_ld(d['faq'])], title=d['title'], desc=d['desc'], kw=d['kw'])
    add(key='work', lang=lang, path=b['work'], body=work_body, priority='0.7', wptype='CollectionPage', crumbs=[(t['work'], b['work'])],
        title='Radovi: urađeni sajtovi u Crnoj Gori | BokaLab' if me else 'Our Work: Websites Built in Montenegro | BokaLab',
        desc='Portfolio BokaLab studija: sajtovi za Autouvoz.me, Boka Seafood, Red Taxi Kotor i Dovero Group. Web dizajn za turizam, ugostiteljstvo i firme.' if me else
             'BokaLab portfolio: websites for Autouvoz.me, Boka Seafood, Red Taxi Kotor and Dovero Group. Web design for tourism, hospitality and local businesses.')
    add(key='about', lang=lang, path=b['about'], body=about_body, priority='0.5', wptype='AboutPage', crumbs=[(t['about'], b['about'])],
        title='O nama: kreativni digitalni studio iz Boke Kotorske | BokaLab' if me else 'About BokaLab: Creative Digital Studio, Bay of Kotor',
        desc='BokaLab je kreativni digitalni studio iz Boke Kotorske koji spaja dobar dizajn i čist kod. Web sajtovi, QR meniji, SEO i brending za firme u Crnoj Gori.' if me else
             'BokaLab is a creative digital studio from the Bay of Kotor combining good design and clean code: websites, QR menus, SEO and branding in Montenegro.')
    add(key='contact', lang=lang, path=b['contact'], body=contact_body, priority='0.7', wptype='ContactPage', crumbs=[(t['contact'], b['contact'])],
        title='Kontakt i besplatna ponuda za izradu sajta | BokaLab' if me else 'Contact & Free Website Quote | BokaLab Montenegro',
        desc=f'Zatražite besplatnu ponudu za sajt ili QR meni preko WhatsApp-a, Vibera, telefona {PHONE_NICE} ili emaila. Radno vrijeme: pon–pet 9–16, subota 9–12.' if me else
             f'Get a free quote for a website or QR menu via WhatsApp, Viber, phone {PHONE_NICE} or email. Hours: Mon–Fri 9am–4pm, Sat 9am–12pm.')
# blog (samo crnogorski)
add(key='blog', lang='me', path='blog/', body=blog_index, priority='0.6', wptype='CollectionPage', crumbs=[('Blog', 'blog/')],
    title='Blog o sajtovima, QR menijima i SEO-u | BokaLab', desc='Praktični savjeti o izradi sajtova, QR menijima, web dizajnu i SEO optimizaciji za restorane, hotele i firme u Crnoj Gori.')
for p in POSTS:
    path = 'blog/' + p['slug'] + '/'
    bp = {"@type": "BlogPosting", "@id": SITE + path + "#article", "headline": p['h1'], "description": p['desc'], "datePublished": p['date'], "dateModified": p['date'],
          "inLanguage": "sr-Latn-ME", "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": {"@id": SITE + path + "#webpage"}, "image": SITE + "og-image.png", "keywords": ', '.join(p['kw'])}
    add(key='post-' + p['slug'], lang='me', path=path, body=post_body(p), priority='0.6', ogtype='article', date=p['date'],
        crumbs=[('Blog', 'blog/'), (p['h1'], path)], ld=[bp], title=p['title'] + ' | BokaLab' if len(p['title']) < 50 else p['title'], desc=p['desc'], kw=p['kw'],
        head=f'<meta property="article:published_time" content="{p["date"]}">')

# ───────────────────────── IZLAZ ─────────────────────────
def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, 'static'), OUT)
    # spoji fontove i stilove u jedan CSS fajl
    css = open(os.path.join(OUT, 'assets/css/fonts.css')).read() + open(os.path.join(OUT, 'assets/css/style.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    open(os.path.join(OUT, 'assets/css/style.css'), 'w').write(css); os.remove(os.path.join(OUT, 'assets/css/fonts.css'))
    alts = {}
    for pg in PAGES: alts.setdefault(pg['key'], {})[pg['lang']] = pg['path']
    for pg in PAGES:
        a = alts[pg['key']] if len(alts[pg['key']]) > 1 else None
        target = os.path.join(OUT, pg['path'], 'index.html')
        os.makedirs(os.path.dirname(target), exist_ok=True)
        open(target, 'w').write(render(pg, a))
    if not PREVIEW:
        nf = dict(key='404', lang='me', path='', body=nf_body, title='Stranica nije pronađena | BokaLab', desc='Stranica nije pronađena.', noindex=True)
        html404 = render(nf, None)
        html404 = re.sub(r'(href|src)="(?!https?:|#|tel:|mailto:|viber:|/)(?:\./)?([^"]*)"', r'\1="/\2"', html404)
        open(os.path.join(OUT, '404.html'), 'w').write(html404)
    # sitemap sa hreflang alternativama
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for pg in PAGES:
        a = alts[pg['key']]
        sm.append(f'  <url><loc>{SITE + pg["path"]}</loc><lastmod>{pg.get("date", BUILD_DATE)}</lastmod><priority>{pg.get("priority", "0.5")}</priority>')
        if len(a) > 1:
            for l, p in a.items(): sm.append(f'    <xhtml:link rel="alternate" hreflang="{T[l]["hl"]}" href="{SITE + p}"/>')
            sm.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE + a["me"]}"/>')
        sm.append('  </url>')
    sm.append('</urlset>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    if CNAME: open(os.path.join(OUT, 'CNAME'), 'w').write(CNAME + '\n')
    # izvještaj o ključnim riječima po stranici (za SEO pregled)
    rows = ['| Stranica | Jezik | SEO naslov | Ciljne fraze |', '|---|---|---|---|']
    for pg in PAGES:
        rows.append(f'| /{pg["path"]} | {pg["lang"]} | {pg["title"]} ({len(pg["title"])}) | {", ".join(pg.get("kw", []))} |')
    open(os.path.join(ROOT, 'SEO-MAPA-STRANICA.md'), 'w').write('# Mapa stranica i ključnih riječi (generisano)\n\n' + '\n'.join(rows) + '\n')
    print(f'{len(PAGES)} stranica -> {OUT}')

if __name__ == '__main__':
    build()
