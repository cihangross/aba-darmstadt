# SEO und Backlink-Plan: ABA Schlüsseldienst Darmstadt

## Auf der Seite bereits umgesetzt
- Title, Meta-Description, Canonical und Open Graph (inkl. Bild `og.png`) auf jeder Seite
- Schema-Markup: Locksmith (Servicegebiet, 24/7), Service je Leistung, FAQPage, BlogPosting/Article, BreadcrumbList
- Sitemap und robots.txt, saubere Ordner-URLs mit Slash am Ende
- Interne Verlinkung: Startseite → Leistungen und Stadtteile, Leistungen → Ratgeber und Darmstadt-Themen
- Mobil-first, keine externen Skripte, schnelle Ladezeit
- Sicherheits-Header und Cache in `vercel.json`
- Die `schluesseldienst-darmstadt.vercel.app`-Adresse leitet per 301 (`vercel.json`) auf `https://www.darmstadt-schluesseldienst.com` weiter, damit sie nicht neben der echten Domain im Index landet

## Einmalig nach dem Livegang
1. Domain in `config.json` eintragen, `python3 build.py` ausführen, pushen
2. Google Search Console: Domain bestätigen, `sitemap.xml` einreichen
3. Bing Webmaster Tools: dasselbe (importiert aus Search Console)
4. Anruf-Tracking: eigene Rufnummer oder Tracking-Parameter für Darmstadt, damit der Erfolg messbar ist
5. Impressum und Datenschutz vervollständigen (Pflicht, und Vertrauenssignal)

## Backlink-Plan (nur legitime Quellen)
**Sofort (1 bis 2 Tage)**
- **Karlsruher Hauptseite verlinkt auf Darmstadt:** Ein Link "Weitere Standorte" auf `schluessel-aba.de` ist der stärkste und sauberste erste Backlink, weil dieselbe Firma dahintersteht. Bitte als normalen Textlink, nicht nur als Logo.
- Branchenverzeichnisse mit identischen Firmendaten (Name, Adresse Karlstraße 47 Darmstadt, Telefon): Gelbe Seiten, Das Örtliche, 11880, GoLocal, Yelp, Cylex
- Google-Unternehmensprofil für den Darmstädter Standort (Karlstraße 47), nur wenn der Standort real betrieben wird. Details: PORTALE-UND-OUTREACH.md

**Kurzfristig (Wochen)**
- IHK und Handwerkskammer-Mitgliedseintrag, falls vorhanden
- Hersteller- und Händlerseiten (zum Beispiel ABUS, Winkhaus), die Fachbetriebe verlinken
- Kooperation mit Hausverwaltungen und Maklern in Darmstadt: Eine Partnerseite auf deren Seite mit Link
- Lokale Sponsoring-Links: Sportverein, Stadtteilfest, Vereinsseite

**Dauerhaft**
- Echte Kundenbewertungen auf Google, mit Hinweis auf den Einsatzort
- Pressemitteilung oder Gastbeitrag zu Einbruchschutz in lokalen Medien
- Hilfreiche Ratgeber-Artikel, die andere gern verlinken (Checklisten, Kostenübersichten)

## Was wir bewusst nicht machen
- Gekaufte Links, Linknetzwerke und massenhafte Verzeichniseinträge: Google straft das ab
- Erfundene Darmstadt-Adressen oder Fake-Bewertungen: Verstoß gegen Googles Regeln und deutsches Wettbewerbsrecht
- Gleiche Texte auf mehreren Domains: Duplicate Content schwächt das Ranking

## Ankertexte
Mischen: Markenname ("ABA Schlüsseldienst"), URL, "Schlüsseldienst Darmstadt", "Türöffnung Darmstadt", "hier". Nicht überall denselben Keyword-Anker.

## Backlink-Plan nach Seitentyp (Stand Dezember 2026)

Wichtig: Nur echte, redaktionell vertretbare Links aufbauen. Gekaufte Linkpakete und Linkfarmen gefährden das Ranking und sind ein Risiko für die Domain.

### Zielseiten und Ankertexte (variieren, nie 100 % identisch)
| Zielseite | Marken-Anker | Themen-Anker | Nackte URL |
|---|---|---|---|
| Startseite | ABA Schlüsseldienst Darmstadt | Schlüsseldienst Darmstadt | Domain |
| /tueroeffnung/ | Türöffnung bei ABA | Türöffnung Darmstadt | URL |
| /schluesselnotdienst-24h/ | ABA Notdienst | Schlüsselnotdienst Darmstadt 24h | URL |
| /einbruchschutz/ | ABA Beratung | Einbruchschutz Darmstadt | URL |
| Stadtteil-/Ortsseiten | ABA in {Ort} | Schlüsseldienst {Ort} | URL |
| Ratgeber-Artikel | Ratgeber von ABA | Titel des Artikels | URL |

Faustregel: ca. 40 % Marke und nackte URL, ca. 40 % Themen-Anker mit Ort, ca. 20 % beschreibend ("hier", "mehr dazu").

### Quellen, die sich lohnen (nach Priorität)
1. **Eigene Kanäle der GmbH:** www.schluessel-aba.de (Standortseite Darmstadt verlinken), Google-Unternehmensprofil, Facebook, Instagram, LinkedIn, Xing. Alle mit identischen Firmendaten (NAP: Name, Adresse, Telefon).
2. **Branchenverzeichnisse mit geprüftem Eintrag:** Das Örtliche, Gelbe Seiten, 11880, Yelp, Apple Karten, Bing Places, Hotfrog, Cylex. Immer dieselbe Schreibweise von Firmenname, Adresse und Telefonnummer.
3. **Lokale Partner:** Hausverwaltungen, Handwerksbetriebe, Versicherungsmakler, Autohäuser und Praxen in Darmstadt, die auf eine Partnerseite verlinken können (Gegenleistung: Empfehlung auf der eigenen Seite).
4. **Lokale Medien und Vereine:** Stadtteilportale, Vereine mit Sponsorenseite, Darmstadt-Foren, IHK/Handwerkskammer-Mitgliederverzeichnis, Innungen.
5. **Inhalte mit Linkwert:** Gastbeiträge zu Einbruchschutz, Checkliste "Ausgesperrt? Das tun Sie jetzt" als PDF zum Verlinken, Hinweise der Polizeilichen Beratungsstelle als Quelle zitieren und selbst verlinken.
6. **Kundenbewertungen:** Echte Bewertungen auf Google einholen (nach jedem Einsatz freundlich bitten). Keine gekauften oder erfundenen Bewertungen.

### Interne Verlinkung (umgesetzt)
- Jede Leistungsseite verlinkt auf alle Stadtteile und Orte mit Anker "Leistung + Ort".
- Jede Orts- und Stadtteilseite verlinkt auf alle Leistungen mit Anker "Leistung in Ort" und auf drei passende Ratgeber.
- Orte verlinken untereinander (Weitere Orte in der Nähe).
