# BokaLab.me: web sajt

Statički, višejezični sajt (crnogorski i engleski) kreativnog digitalnog studija BokaLab. Sajt pravi mali Python generator: bez frameworka i bez zavisnosti, samo standardna Python biblioteka.

## Struktura

```
build.py              generator: šabloni, SEO, schema.org, sitemap, hreflang
content/services.py   11 servisnih stranica (ME + EN): tekstovi, FAQ, ključne riječi
content/blog.py       blog članci (ME)
content/scene.py      ilustracija na početnoj
content/qr_matrix.txt pravi QR kod za ilustracije (vodi na stranicu QR menija)
static/               fajlovi koji se kopiraju 1:1 (CSS, JS, fontovi, slike, favicon, manifest)
tools/seo_audit.py    automatska SEO provjera izgrađenog sajta
public/               GOTOV SAJT (generiše se, ovo se objavljuje)
render.yaml           podešavanje za Render
.github/workflows/    automatska objava na GitHub Pages
SEO-IZVJESTAJ.md      šta je urađeno i šta je još potrebno da uradite vi
SEO-MAPA-STRANICA.md  svaka stranica sa naslovom i ciljnim frazama (generiše se)
```

## Rad sa sajtom

```bash
python3 build.py
```

Ovo generiše cijeli sajt u `public/`, zajedno sa `sitemap.xml`, `robots.txt` i `404.html`.

```bash
python3 tools/seo_audit.py
```

Ovo provjerava naslove, opise, H1, linkove, hreflang, JSON-LD i sitemap.

```bash
python3 build.py --preview
```

Ovo pravi verziju za pregled bez servera u `preview/`: otvorite `preview/index.html` duplim klikom.

Lokalni server, za pregled identičan produkciji:

```bash
cd public && python3 -m http.server 8000
```

Zatim otvorite http://localhost:8000

### Najčešće izmjene

- **Telefon, email, Google Analytics, Search Console:** na vrhu `build.py` (PODEŠAVANJA). Radno vrijeme i broj za WhatsApp/Viber su i na vrhu `static/assets/js/main.js`.
- **Tekst usluge:** `content/services.py`.
- **Novi blog članak:** dodajte novi zapis u `content/blog.py`, pa pokrenite `python3 build.py`. Stranica, link u blogu i sitemap se prave automatski.
- **Nova usluga:** dodajte zapis u `content/services.py` (oba jezika), pa ponovo pokrenite build. Usluga se automatski pojavljuje u meniju, podnožju, sitemapu i ima hreflang.

Nakon svake izmjene pokrenite `python3 build.py` i `python3 tools/seo_audit.py`, pa commit-ujte i `public/`.

## Objava

### GitHub Pages (preporučeno)
1. Stavite repozitorijum na GitHub.
2. **Settings → Pages → Source: GitHub Actions.**
3. Svaki push na `main` pokreće `.github/workflows/pages.yml`. Workflow gradi sajt, pokreće SEO provjeru i objavljuje `public/`.
4. Domen: Settings → Pages → Custom domain → `bokalab.me`, pa kod registrara domena dodajte DNS zapise koje GitHub navede (A zapisi za `@` i CNAME `www`). Uključite **Enforce HTTPS**.

### Render
1. Na render.com: **New → Blueprint**, izaberite repozitorijum. `render.yaml` podešava statički sajt (build `python3 build.py`, objavljuje `public/`).
2. Settings → Custom Domains → `bokalab.me` i `www.bokalab.me`, pa podesite DNS kako Render navede. Render automatski preusmjerava http na https i www na glavni domen.

Koristite **jedan** hosting za domen bokalab.me. Ako su oba aktivna, drugi će imati samo podadresu (npr. `*.onrender.com`).
