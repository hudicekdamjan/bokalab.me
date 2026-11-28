# SEO izvještaj: BokaLab.me

Datum: 28. 11. 2026.

Ovaj izvještaj opisuje šta je urađeno u projektu, koje stranice ciljaju koje pretrage, šta je provjereno i šta je još potrebno da uradite vi, za šta je potreban pristup vašim nalozima.

> **Važno:** niko ne može garantovati prvo mjesto na Google-u. Sajt je sada tehnički ispravan, brz, koristan i jasno strukturiran, a to je osnova za dugoročan organski rast. Rezultati se obično vide postepeno, kroz nekoliko nedjelja do nekoliko mjeseci.

---

## 1. Šta je promijenjeno

### Arhitektura i URL struktura
- Sajt je prebačen sa 5 ravnih `.html` fajlova na **čist, hijerarhijski URL raspored** sa folderima (bez `.html` u adresi):
  - `/usluge/izrada-qr-menija/`, `/usluge/web-dizajn-crna-gora/` …
  - `/en/services/qr-code-menus/` …
  - `/blog/koliko-kosta-izrada-web-sajta-u-crnoj-gori/` …
- Uveden je **generator** (`build.py`). Sve stranice dijele iste šablone, pa su naslovi, meta podaci, schema i hreflang uvijek dosljedni. **Sitemap se generiše automatski** iz liste stranica, pa svaka nova stranica ili članak automatski ulazi u sitemap.
- Ukupno ima **40 indeksabilnih stranica** (24 na crnogorskom i 16 na engleskom), plus 404 stranicu.

### Nove stranice
**11 servisnih (landing) stranica na oba jezika.** Svaka ima originalan tekst, ilustraciju, listu „šta je uključeno“, prednosti, primjere radova, proces, FAQ, povezane usluge i kontakt sa unaprijed izabranom uslugom:

| # | Crnogorski | Engleski |
|---|---|---|
| 1 | /usluge/izrada-web-sajtova/ | /en/services/website-development/ |
| 2 | /usluge/web-dizajn-crna-gora/ | /en/services/web-design-montenegro/ |
| 3 | /usluge/redizajn-web-sajtova/ | /en/services/website-redesign/ |
| 4 | /usluge/izrada-sajtova-za-restorane/ | /en/services/restaurant-websites/ |
| 5 | /usluge/izrada-sajtova-za-hotele-i-apartmane/ | /en/services/hotel-apartment-websites/ |
| 6 | /usluge/izrada-sajtova-za-turisticke-agencije/ | /en/services/travel-agency-websites/ |
| 7 | /usluge/izrada-qr-menija/ (restorani, kafići, hoteli, beach barovi) | /en/services/qr-code-menus/ |
| 8 | /usluge/personalizovani-digitalni-meniji/ | /en/services/digital-menus/ |
| 9 | /usluge/seo-optimizacija/ (uključuje lokalni SEO) | /en/services/seo-montenegro/ |
| 10 | /usluge/dizajn-logotipa/ | /en/services/logo-design-branding/ |
| 11 | /usluge/fotografisanje-i-video-za-sajt/ (*posebno se naplaćuje*) | /en/services/photo-video-production/ |

**Blog** (`/blog/`) sa 7 originalnih članaka na crnogorskom:
1. Koliko košta izrada web sajta u Crnoj Gori? (bez konkretnih cijena, po vašem zahtjevu)
2. Zašto je profesionalni sajt važan za vaš restoran?
3. Kako QR meni može unaprijediti poslovanje restorana i kafića?
4. Zašto vašem hotelu ili apartmanima treba moderan web sajt?
5. Kako poboljšati poziciju firme na Google-u
6. Šta je SEO optimizacija i zašto je važna?
7. Kako izabrati pravi web dizajn za svoju firmu?

Engleska verzija sadrži sve glavne i servisne stranice. Blog je samo na crnogorskom, jer cilja domaće pretrage. Za blog nema hreflang oznaka, jer ne postoje engleski parnjaci, a lažno uparivanje bi bilo greška.

### Sadržaj po vašim uputstvima
- **Na sajtu nema cijena**, sve je „po dogovoru“, uz besplatnu ponudu. Uklonjeni su paketi od 450/900/1.600 €, uklonjeno je polje za budžet iz forme i uklonjeno je `priceRange` iz schema podataka.
- **Jezici:** crnogorski i engleski su uključeni, **prvi dodatni jezik je besplatan, a svaki sljedeći košta 15 €** (promotivna cijena, inače 20 €). To piše u traci na vrhu, u sekciji o jezicima i u FAQ.
- **Izmjene sadržaja:** uključene su u godišnje održavanje, **u roku od 24h** od vaše poruke. **Administratorski panel** za samostalno uređivanje se **naplaćuje posebno**. Cijena održavanja zavisi od dizajna i zahtjevnosti sajta.
- **QR meniji za restorane, kafiće i hotele** su istaknuti u glavnom meniju, na početnoj (posebna sekcija) i na dvije posebne stranice. U ilustracijama je pravi QR kod koji vodi na stranicu QR menija.
- **Fotografisanje i video montaža** (prilagođeni sajtu ili personalizovanom meniju) imaju posebnu stranicu sa jasnom napomenom da se naplaćuju posebno.
- Ispravke dizajna: Viber ikonica je ispravljena, a plava linija na desnoj ivici dugmeta „Pozovite“ je uklonjena (gradijent je zadržan).

---

## 2. Ključne riječi po stranicama

Kompletna tabela je u `SEO-MAPA-STRANICA.md`, koja se generiše pri svakom buildu. Ukratko:

| Namjera pretrage | Fraze | Stranica |
|---|---|---|
| Brend i opšta | izrada sajtova Crna Gora, web dizajn Crna Gora, BokaLab | `/` |
| Komercijalna | izrada web sajtova, izrada web stranica, izrada poslovnih sajtova | `/usluge/izrada-web-sajtova/` |
| Komercijalna i lokalna | web dizajn Crna Gora, web dizajn Boka Kotorska, izrada sajtova Kotor/Budva/Podgorica | `/usluge/web-dizajn-crna-gora/` |
| Komercijalna | redizajn sajtova, redizajn web sajta | `/usluge/redizajn-web-sajtova/` |
| Vertikala | izrada sajta za restoran, sajt za kafić | `/usluge/izrada-sajtova-za-restorane/` |
| Vertikala | izrada sajta za hotel, izrada sajta za apartmane | `/usluge/izrada-sajtova-za-hotele-i-apartmane/` |
| Vertikala | izrada sajta za turističku agenciju, rent-a-car, transfere | `/usluge/izrada-sajtova-za-turisticke-agencije/` |
| Komercijalna | izrada QR menija, QR meni za restorane/kafiće/hotele | `/usluge/izrada-qr-menija/` |
| Komercijalna | digitalni meni za restoran, personalizovani QR kod | `/usluge/personalizovani-digitalni-meniji/` |
| Komercijalna | SEO optimizacija Crna Gora, lokalni SEO Crna Gora | `/usluge/seo-optimizacija/` |
| Komercijalna | dizajn logotipa Crna Gora, vizuelni identitet | `/usluge/dizajn-logotipa/` |
| Dodatna usluga | fotografisanje hrane za meni, fotografisanje apartmana | `/usluge/fotografisanje-i-video-za-sajt/` |
| Informativna | koliko košta sajt, šta je SEO, QR meni prednosti … | `/blog/…` |
| EN | web design Montenegro, website development Montenegro, QR code menu Montenegro, SEO Montenegro, restaurant website design Montenegro | `/en/…` |

Engleske fraze nisu doslovni prevod, nego prate kako stranci zaista pretražuju (npr. „web design Montenegro“, „QR code menu“, „hotel website design“).

**Zašto nema posebnih stranica po gradovima** (Kotor, Budva, Podgorica…): bez stvarne lokalne razlike u ponudi takve stranice bi bile gotovo iste, što Google smatra „doorway“ stranicama. Gradovi su prirodno pomenuti u sadržaju: na početnoj, na stranici „Web dizajn Crna Gora“ (sekcija „Gdje radimo“), u schema `areaServed` i u blogu. Ako kasnije budete imali projekte i klijente u određenom gradu, posebna gradska stranica sa tim primjerima ima smisla.

---

## 3. Tehnički SEO

| Stavka | Stanje |
|---|---|
| Naslovi (title) | Jedinstveni na svih 40 stranica, 30–65 znakova |
| Meta opisi | Jedinstveni, 120–165 znakova |
| H1 | Tačno jedan na svakoj stranici, bez preskakanja nivoa naslova |
| Canonical | Na svakoj stranici, apsolutni URL na samu sebe |
| hreflang | `sr`, `en` i `x-default`, recipročno, i u HTML-u i u sitemapu |
| `<html lang>` | `sr-Latn-ME` i `en` |
| Open Graph i Twitter | Na svim stranicama (naslov, opis, slika 1200×630, locale) |
| robots.txt | Dozvoljava sve, sa linkom na sitemap |
| sitemap.xml | 40 URL-ova, `lastmod`, prioritet i hreflang alternative; generiše se automatski |
| 404 | Prilagođena stranica sa `noindex` i linkovima ka glavnim stranicama |
| Breadcrumbs | Vidljivi na podstranicama, plus `BreadcrumbList` schema |
| Interni linkovi | Meni sa svim uslugama, povezane usluge na svakoj usluzi, linkovi iz bloga ka uslugama, podnožje sa svim uslugama. Automatska provjera: 0 pokvarenih linkova |
| Slike | WebP sa JPG rezervom, dvije veličine (`srcset`), `width`/`height` (nema pomjeranja sadržaja), `loading="lazy"`, opisni ALT i nazivi fajlova (npr. `boka-seafood-sajt-restorana-1200.webp`) |
| Fontovi | Lokalno (bez Google Fonts zahtjeva), samo latin i latin-ext (č, ć, š, ž, đ), `font-display: swap` i `preload` |
| CSS i JS | Jedan minifikovan CSS fajl; JS sa `defer`; bez biblioteka |
| JavaScript | Sav sadržaj je u HTML-u (JS samo za kontakt i radno vrijeme), pa ga Google čita bez renderovanja |
| Pristupačnost | Link „Preskoči na sadržaj“, `aria` oznake, kontrast po WCAG AA, fokus stilovi, dugmad dovoljno velika za prst |
| Redirekcije | `render.yaml`: 301 sa starih `.html` adresa na nove. HTTPS i www preusmjerenje rade Render i GitHub Pages |

### Strukturirani podaci (JSON-LD, `@graph`)
- **ProfessionalService** (podtip LocalBusiness/Organization): naziv, telefon, email, radno vrijeme, `areaServed` (Crna Gora + 9 gradova), jezici, katalog usluga. **Adresa sadrži samo region (Boka Kotorska) i državu.** Nijesmo izmislili ulicu ni grad. Ako imate tačnu adresu, upišite je u `build.py` → `org()`.
- **WebSite**, **WebPage** (CollectionPage, AboutPage i ContactPage gdje odgovara), **BreadcrumbList**.
- **Service** na svakoj servisnoj stranici.
- **BlogPosting** na svakom članku.
- **FAQPage** samo tamo gdje su pitanja vidljiva na stranici. Napomena: Google od 2023. prikazuje FAQ rich rezultate uglavnom samo državnim i zdravstvenim sajtovima. Oznaka je ispravna i ne škodi, ali ne očekujte FAQ prikaz u rezultatima.
- **Bez ocjena i recenzija** (nema `AggregateRating`), jer nema stvarnih recenzija na sajtu.

---

## 4. Rezultati testova

### Automatska SEO provjera (`tools/seo_audit.py`)
- 41 HTML stranica, 40 u sitemapu.
- **0 grešaka.** Jedino upozorenje je kratak opis 404 stranice, što je namjerno (stranica nije za indeksiranje).
- Provjereno: title, description, H1, redoslijed naslova, ALT i dimenzije slika, svi interni linkovi i resursi, canonical, recipročnost hreflang-a, JSON-LD (parsiranje i obavezni tipovi), da su FAQ pitanja vidljiva, da nema lažnih ocjena, duplikati naslova i opisa, sitemap i robots.txt.

### Lighthouse (lokalni server)
**Desktop** (nakon svih ispravki):

| Stranica | Performanse | Pristupačnost | Najbolje prakse | SEO |
|---|---|---|---|---|
| Početna | 100 | 100 | 100 | 100 |
| QR meniji | 100 | 100 | 100 | 100 |
| Blog članak | 100 | 100 | 100 | 100 |
| EN početna | 100 | 100 | 100 | 100 |

**Mobilni** (simulirana spora 4G mreža i sporiji procesor):

| Stranica | Performanse | Pristupačnost | Najbolje prakse | SEO |
|---|---|---|---|---|
| Početna | 93 | 100 | 100 | 100 |
| Kontakt | 95 | 100 | 100 | 100 |
| QR meniji | 94 | 96 → ispravljeno* | 100 | 100 |
| Blog članak | 95 | 100 | 100 | 100 |
| EN početna | 98 | 97 → ispravljeno* | 100 | 100 |

\* Jedini problem pristupačnosti je bio kontrast teksta na Viber dugmetu. Ispravljen je, a ponovljena mjerenja početne i kontakta (mobilni) i svih stranica na desktopu daju 100.

CLS = 0 na svim stranicama, TBT ≈ 0 ms. Preostali „problemi“ performansi u testu (kompresija teksta, keširanje) potiču od lokalnog test servera. GitHub Pages i Render automatski šalju kompresovane fajlove, pa će produkcijski rezultat biti isti ili bolji. Provjerite nakon objave na https://pagespeed.web.dev.

### Mobilni prikaz
Testirano na veličini iPhone 13: nema horizontalnog skrolovanja ni na jednoj stranici, meni se skroluje horizontalno, a dugmad i forme su prilagođeni.

---

## 5. Konverzije (upiti)
- Dugme **„Besplatna ponuda“** je u zaglavlju svake stranice. Otvara prozor u kojem posjetilac izabere uslugu (na servisnim stranicama je već izabrana) i pošalje upit preko **WhatsApp-a, Vibera, poziva ili emaila** (Gmail ili druga aplikacija), sa već napisanom porukom.
- Na svakoj servisnoj stranici je dugme **WhatsApp** pored glavnog CTA, i sekcija sa kanalima na dnu, u kojoj poruka već sadrži naziv usluge.
- Plutajuće WhatsApp dugme je na svim stranicama.
- Radno vrijeme se prikazuje uz automatski status „Otvoreno sada“ ili „Sada zatvoreno“ po crnogorskom vremenu.
- Povjerenje: pravi portfolio (4 projekta sa screenshotovima i statusom Online ili U izradi), jasan proces rada i iskreni odgovori u FAQ. Bez izmišljenih recenzija i brojki.

---

## 6. Šta treba da uradite vi

### A. Google Search Console (obavezno, odmah po objavi)
1. Otvorite https://search.google.com/search-console i dodajte property tipa **Domain**: `bokalab.me`.
2. Verifikacija: Google daje **TXT zapis**. Dodajte ga u DNS kod registrara domena. Ovo je najbolji način, jer pokriva http, https i www.
   - Alternativa: izaberite „URL prefix“ i metodu **HTML tag**, pa kopirajte vrijednost `content="…"` u `build.py` → `GSC_VERIFICATION = '…'`, pokrenite `python3 build.py` i objavite.
3. **Sitemaps** → dodajte `sitemap.xml`.
4. **URL Inspection** → upišite početnu stranicu i `/usluge/izrada-qr-menija/`, pa kliknite **Request indexing**.
5. Nakon 1–2 nedjelje pogledajte **Performance** (za koje pretrage se pojavljujete) i **Pages** (da li su sve stranice indeksirane).

### B. Google Analytics 4
1. Na https://analytics.google.com napravite property „BokaLab“ i Web stream za `https://bokalab.me`.
2. Kopirajte **Measurement ID** (`G-XXXXXXXXXX`) u `build.py` → `GA4_ID = 'G-…'`, pa pokrenite build i objavite.
3. Napomena o privatnosti: ako želite strogo poštovanje pravila o kolačićima, dodajte obavještenje ili baner za pristanak prije uključivanja GA4. To mogu da dodam po potrebi.
4. Preporuka: u GA4 označite kao **Key event** klikove na WhatsApp, Viber, poziv i email. Za to je potrebno da se doda praćenje događaja, što mogu da uradim kad dobijete ID.

### C. Google Business Profile (najvažnije za lokalni SEO)
1. Na https://business.google.com napravite ili preuzmite profil **„BokaLab“**.
2. Kategorija: **Web Designer** (glavna). Dodatne: *Website designer*, *Graphic designer*, *Marketing agency*, *Internet marketing service*.
3. Tip: **uslužna firma bez adrese za klijente** (service-area business), ako nemate kancelariju u koju klijenti dolaze. Za oblast usluge navedite Kotor, Tivat, Herceg Novi, Budvu, Bar, Podgoricu…
4. Unesite **iste podatke kao na sajtu**: naziv „BokaLab“, telefon +382 69 848 832, sajt https://bokalab.me, radno vrijeme (pon–pet 9–16, sub 9–12, ned zatvoreno).
5. Dodajte usluge (iste nazive kao na sajtu), opis, logo, naslovnu sliku i screenshotove radova.
6. Zamolite zadovoljne klijente (Autouvoz.me, Boka Seafood…) da ostave **pravu recenziju** i odgovarajte na svaku.
7. Redovno objavljujte postove: nove radove i primjere QR menija.

### D. Dosljedni podaci na drugim mjestima (NAP)
Isti naziv, telefon i sajt na: Facebook, Instagram, LinkedIn, lokalni imenici (npr. poslovni imenici Crne Gore) i u potpisu emaila. Linkovi sa sajtova vaših klijenata („Izrada: BokaLab“ u podnožju) su prirodni i vrijedni backlinkovi. Dogovorite ih sa klijentima.

### E. Provjere nakon objave
- **PageSpeed Insights:** https://pagespeed.web.dev, za početnu i jednu servisnu stranicu.
- **Rich Results Test:** https://search.google.com/test/rich-results, za početnu, `/usluge/izrada-qr-menija/` i jedan blog članak. Očekuje se: Organization/LocalBusiness, Breadcrumbs i Article (FAQ se možda neće prikazati, vidi gore).
- **Schema validator:** https://validator.schema.org

### F. Potvrdite ili dopunite
- **Tačna lokacija:** ako imate adresu ili grad sjedišta, upišite ih u schema (`build.py` → `org()` → `address`) i u Google Business profil.
- **Društvene mreže:** pošaljite linkove (Instagram, Facebook). Dodaću ih u podnožje i u schema `sameAs`.
- **Godišnje održavanje i panel:** na sajtu stoji da cijena zavisi od dizajna i zahtjevnosti, bez iznosa, kako ste tražili.
- **Napomena o cijeni:** napisali ste „cijene sajta se kreću do 100 eura“. Pošto ne želite cijene na sajtu, ovaj podatak nije objavljen nigdje.

---

## 7. Preostala ograničenja i preporuke za dalje
- **Blog je samo na crnogorskom.** Za engleske pretrage (strani vlasnici apartmana, restorana) korisno bi bilo 2–3 članka na engleskom, npr. *„How much does a website cost in Montenegro“* i *„QR menus for restaurants in Montenegro“*.
- **Primjeri QR menija:** kada napravite prve QR menije, dodajte ih u portfolio (sa dozvolom klijenta). To je najjači signal povjerenja za tu uslugu.
- **Recenzije:** stvarne recenzije na Google profilu imaju veliki uticaj na lokalne rezultate.
- **Redovan sadržaj:** jedan kvalitetan članak mjesečno je dovoljan. Teme: sezonske (priprema sajta za sezonu), studije slučaja vaših projekata, vodiči za Google Business profil.
- **Red Taxi i Dovero** su na `onrender.com` adresama sa oznakom „U izradi“. Kada dobiju svoje domene, ažurirajte linkove u `build.py` → `PROJ`.
- **GitHub Pages ne podržava server-side 301 preusmjerenja.** Ako sajt bude na GitHub Pages, stari `.html` linkovi (iz prethodne verzije koja nije bila javno objavljena) neće biti preusmjereni. Na Render-u jesu.
