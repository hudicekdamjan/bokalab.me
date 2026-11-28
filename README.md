# BokaLab.me: web sajt

Statički sajt studija BokaLab.me (HTML, CSS, JavaScript). Nema build koraka ni zavisnosti, pa ga je dovoljno postaviti na hosting.

## Struktura

```
index.html        Početna
usluge.html       Usluge i paketi
radovi.html       Portfolio sa filterom
o-nama.html       O nama
kontakt.html      Kontakt forma, email i WhatsApp
404.html          Stranica "nije pronađeno"
assets/css/       Stilovi
assets/js/        Skripte (usluge, radovi, kontakt forma)
assets/img/       Logo
favicon.*, apple-touch-icon.png, android-chrome-*.png, site.webmanifest, og-image.png
robots.txt, sitemap.xml
render.yaml       Podešavanje za Render
.nojekyll         Za GitHub Pages
```

## Kontakt podešavanja

Sve je na vrhu sekcije "PODEŠAVANJA KONTAKTA" u `assets/js/main.js`:

- `EMAIL`: adresa na koju stižu upiti sa forme (trenutno `bokalab.me@gmail.com`).
  Forma šalje poruke preko besplatnog servisa FormSubmit.co. **Prvi put** kad neko pošalje formu,
  na tu adresu stiže mejl od FormSubmit-a sa dugmetom **Activate**. Kliknite na njega jednom
  i od tada sve poruke stižu normalno. Pošaljite sami jednu probnu poruku čim sajt bude online.
- `WHATSAPP`: broj u međunarodnom formatu, samo cifre (npr. `38267123456`).
  Dok je prazan, WhatsApp dugme i kontakt su sakriveni. Kad ga upišete, svuda se pojavljuju.

## Pokretanje lokalno

Otvorite `index.html` duplim klikom. Za rad identičan serveru:

```bash
python3 -m http.server 8000
```

pa otvorite http://localhost:8000

## Objava na GitHub Pages

1. Napravite novi repozitorijum na github.com (npr. `bokalab-sajt`).
2. Uploadujte sve fajlove iz ovog foldera (Add file → Upload files) ili preko git-a:
   ```bash
   git remote add origin https://github.com/KORISNIK/bokalab-sajt.git
   git push -u origin main
   ```
3. Settings → Pages → Source: **Deploy from a branch**, Branch: **main**, folder **/ (root)** → Save.
4. Za minut-dva sajt je na `https://KORISNIK.github.io/bokalab-sajt/`.

**Svoj domen (bokalab.me):** Settings → Pages → Custom domain → `bokalab.me`, pa kod registrara domena
dodajte DNS zapise koje GitHub prikaže (A zapisi za `@` i CNAME `www` → `KORISNIK.github.io`).
Uključite **Enforce HTTPS** kad postane dostupno.

## Objava na Render

1. Prvo stavite projekat na GitHub (korak 1–2 iznad).
2. Na render.com: **New → Blueprint**, izaberite repozitorijum. Render pročita `render.yaml` i napravi statički sajt.
   (Ili: **New → Static Site**, Build Command ostavite prazno, Publish Directory: `.`)
3. Sajt je na `https://bokalab-sajt.onrender.com`. Svaki push na GitHub automatski ažurira sajt.
4. Svoj domen: Settings → Custom Domains → dodajte `bokalab.me` i podesite DNS kako Render kaže.

## Prije objave

- Projekti u sekciji "Radovi" i cijene paketa su primjeri: zamijenite ih pravim u `assets/js/main.js` (niz `proj`) i `usluge.html`.
- Ako domen nije `bokalab.me`, promijenite adresu u `sitemap.xml`, `robots.txt` i `<link rel="canonical">` / `og:image` u HTML fajlovima.
