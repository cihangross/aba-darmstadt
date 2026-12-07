# ABA Schlüsseldienst Darmstadt (statische Seite)

- Firmendaten, Domain, Telefon: `config.json`
- Seiten neu erzeugen: `python3 build.py` (schreibt nach `public/`)
- Deployment: Push auf `main`, Vercel veröffentlicht den Ordner `public/` (Weiterleitungen und Header in `vercel.json`)
- Live-Domain: `https://www.darmstadt-schluesseldienst.com` (`config.json`, Feld `domain`); die Vercel-Adresse leitet per 301 dorthin

## Erledigt
- [x] Domain in `config.json` gesetzt, Canonical, Sitemap und robots.txt zeigen auf die Domain
- [x] Google-Search-Console-Bestätigungsdatei wird von `build.py` mit erzeugt (sonst löscht der Build sie)

## Offen
- [ ] Search Console: robots.txt neu laden lassen, `sitemap.xml` einreichen, Startseite zur Indexierung einreichen
- [ ] Impressum (Vertretung, Handelsregister, USt-IdNr.) und Datenschutz vom Kunden freigeben lassen
- [ ] Darmstädter Telefonnummer und Adresse (Karlstraße 47) mit dem Kunden bestätigen
- [ ] Google-Unternehmensprofil, Verzeichnisse und Backlink von `schluessel-aba.de`: siehe `SEO-UND-BACKLINKS.md` und `PORTALE-UND-OUTREACH.md`
