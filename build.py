#!/usr/bin/env python3
"""Statischer Seitengenerator: ABA Schlüsseldienst - Einsatzgebiet Darmstadt.
Aufruf: python3 build.py  ->  schreibt alles nach ./public
Alle Firmendaten stehen in config.json."""
import json, os, shutil, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
E = html.escape
DOMAIN = CFG["domain"].rstrip("/")
PHONE, TEL = CFG["phone_display"], CFG["phone_tel"]
TODAY = datetime.date.today().isoformat()
def _svg(inner, cls="ic", vb="0 0 24 24"):
    return f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true">{inner}</svg>'
ICON_KEY = _svg('<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>')
ICON_PHONE = _svg('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>')
ICON_MAIL = _svg('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>')
ICON_PIN = _svg('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>')
ICON_KEY_BIG = _svg('<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>', "keybig")

SERVICES = [
    ("tueroeffnung", "Türöffnung", "Tür zugefallen oder abgeschlossen? Wir öffnen schonend und möglichst ohne Schaden am Schloss.",
     ["Bei einer nur zugefallenen Tür (Falle eingerastet, Schloss nicht abgeschlossen) lässt sich die Tür meist ohne jede Beschädigung öffnen. Das geht schnell und ist die günstigste Variante.",
      "Ist die Tür abgeschlossen oder der Schlüssel abgebrochen, gehen wir ebenfalls zuerst zerstörungsfrei vor. Nur wenn es technisch nicht anders geht, tauschen wir den Zylinder, und das sagen wir Ihnen vorher.",
      "Wichtig: Wir nennen den Preis vorab am Telefon. Wenn sich vor Ort etwas ändern würde, passiert nichts ohne Ihre ausdrückliche Zustimmung."],
     ["Zugefallene Tür", "Abgeschlossene Tür", "Abgebrochener oder verlorener Schlüssel", "Wohnungs-, Haus- und Kellertüren"]),
    ("schlosswechsel", "Schlosswechsel und Zylindertausch", "Schlüssel verloren oder Mieterwechsel? Wir tauschen Schlösser und Zylinder zügig und sauber.",
     ["Nach einem Schlüsselverlust, einem Einbruch oder einem Mieterwechsel ist ein neuer Schließzylinder die sicherste Lösung. Alte Schlüssel verlieren damit ihre Funktion.",
      "Wir bauen Zylinder bekannter Hersteller ein und beraten Sie, welche Sicherheitsstufe zu Ihrer Tür passt: von der Standardlösung bis zum Zylinder mit Bohr- und Ziehschutz.",
      "Der Austausch dauert in der Regel nur wenige Minuten. Passende Zylinder haben wir meist direkt im Einsatzfahrzeug."],
     ["Zylindertausch", "Neues Schloss nach Schlüsselverlust", "Zylinder mit Ziehschutz", "Zusätzliche Schlüssel nachfertigen"]),
    ("autoschluessel-notoeffnung", "Autoöffnung und Autoschlüssel", "Schlüssel im Auto eingeschlossen oder verloren? Notöffnung und Ersatzschlüssel für Ihr Fahrzeug.",
     ["Wenn der Schlüssel im Auto liegt oder verloren ist, öffnen wir viele Fahrzeuge mit Spezialwerkzeug, ohne Lack oder Dichtungen zu beschädigen.",
      "Auch Ersatz- und Zweitschlüssel können wir für zahlreiche Modelle anfertigen. Ob das bei Ihrem Fahrzeug möglich ist, klären wir kurz am Telefon (Marke, Modell, Baujahr).",
      "Halten Sie bei Ihrem Anruf Fahrzeugtyp und Standort bereit."],
     ["Notöffnung bei eingeschlossenem Schlüssel", "Ersatzschlüssel", "Zweitschlüssel anfertigen", "Diverse Marken"]),
    ("tresoroeffnung", "Tresoröffnung", "Tresor lässt sich nicht mehr öffnen? Wir öffnen möglichst zerstörungsfrei.",
     ["Ob Zahlenkombination vergessen, Schlüssel verloren oder Mechanik defekt: Wir prüfen zuerst, ob sich der Tresor zerstörungsfrei öffnen lässt.",
      "Außerdem beraten wir zum Kauf eines passenden Tresors für Wohnung, Büro oder Praxis."],
     ["Tresoröffnung", "Beratung zum Tresorkauf", "Möbel- und Wandtresore"]),
    ("einbruchschutz", "Einbruchschutz und Sicherheitstechnik", "Zusatzschlösser, Panzerriegel und Zylinderschutz: Beratung für mehr Sicherheit an Ihrer Tür.",
     ["Viele Einbrüche scheitern an einer gut gesicherten Tür. Schon ein Zusatzschloss, ein Panzerriegel oder ein Zylinderschutz erhöhen den Widerstand deutlich.",
      "Wir schauen uns Ihre Tür an und empfehlen sinnvolle Maßnahmen für Ihr Budget. Die Beratung ist unverbindlich."],
     ["Zusatzschloss", "Panzerriegel", "Zylinderschutz", "Türspion und Türsperrbügel"]),
    ("schliessanlagen", "Schließanlagen", "Ein Schlüssel für mehrere Türen: Planung, Einbau und Erweiterung von Schließanlagen.",
     ["Für Hausverwaltungen, Praxen und Firmen planen wir Schließanlagen mit klarer Schlüsselhierarchie. So lassen sich Berechtigungen sauber steuern.",
      "Auch Erweiterungen und der Austausch einzelner Zylinder sind möglich."],
     ["Neuplanung", "Erweiterung", "Zylindertausch in Anlagen"]),
]

from extras import NEW_SERVICES, EXTRA
SERVICES += NEW_SERVICES

DISTRICTS = [
    ("darmstadt-mitte", "Darmstadt-Mitte", "Innenstadt, Martinsviertel, Johannesviertel, Woogsviertel", "Im dicht bebauten Zentrum mit vielen Altbauten sind Haustüren und Wohnungstüren oft ältere Modelle. Hier hilft zerstörungsfreies Öffnen besonders."),
    ("eberstadt", "Eberstadt", "Eberstadt, Mühltal-Nähe, Richtung Odenwald", "Im Süden von Darmstadt gibt es viele Ein- und Mehrfamilienhäuser. Auch Garagen-, Keller- und Nebentüren sind oft Teil des Einsatzes."),
    ("arheilgen", "Arheilgen", "Arheilgen, Kranichstein-Nähe, Richtung Weiterstadt", "Im Norden Darmstadts wohnen viele Familien in Reihen- und Einfamilienhäusern. Wir helfen bei Haus-, Garagen- und Kellertüren."),
    ("bessungen", "Bessungen", "Alt-Bessungen, Prinz-Emil-Garten, Heimstättensiedlung", "In Bessungen finden sich viele Altbau-Wohnungen und Villen, bei denen schonendes Arbeiten an Türen und Zylindern wichtig ist."),
    ("wixhausen", "Wixhausen", "Wixhausen und Umgebung", "Der nördliche Stadtteil ist von Ein- und Zweifamilienhäusern geprägt. Wir sind für Notöffnungen und Schlosswechsel erreichbar."),
    ("kranichstein", "Kranichstein", "Kranichstein, Jagdschloss-Umgebung, Nordost", "Im Nordosten helfen wir bei Wohnungstüren in Mehrfamilienhäusern ebenso wie bei Haustüren in Einfamilienhaus-Gebieten."),
]

NEARBY = ["Griesheim", "Weiterstadt", "Pfungstadt", "Roßdorf", "Mühltal", "Seeheim-Jugenheim", "Ober-Ramstadt", "Messel"]
AREAS_ALL = NEARBY + ["Bickenbach", "Alsbach-Hähnlein", "Modautal", "Erzhausen", "Egelsbach", "Langen", "Büttelborn", "Groß-Gerau", "Riedstadt", "Gernsheim", "Dieburg", "Groß-Zimmern", "Reinheim", "Babenhausen", "Mörfelden-Walldorf", "Rüsselsheim", "Zwingenberg", "Bensheim", "Heppenheim"]

FAQ = [
    ("Wie schnell können Sie in Darmstadt sein?", "Die Anfahrtszeit hängt von Ihrem Standort und der aktuellen Auslastung ab. Wir nennen Ihnen am Telefon eine verbindliche Zeit, bevor Sie sich entscheiden."),
    ("Was kostet eine Türöffnung?", "Den Preis nennen wir vorab am Telefon als Festpreis. Er richtet sich nach Art der Tür, Uhrzeit und Aufwand. Änderungen gibt es nur mit Ihrer ausdrücklichen Zustimmung."),
    ("Sind Sie rund um die Uhr erreichbar?", "Ja, unser Notdienst ist 24 Stunden an 365 Tagen im Jahr erreichbar."),
    ("Beschädigen Sie beim Öffnen die Tür?", "Wir öffnen zunächst immer zerstörungsfrei. Ist das technisch nicht möglich, besprechen wir die Alternativen mit Ihnen, bevor wir weiterarbeiten."),
    ("Wo finde ich Sie in Darmstadt?", "Unser Standort in Darmstadt ist die Karlstraße 47, 64283 Darmstadt. Die meisten Einsätze laufen mobil bei Ihnen vor Ort. Wenn Sie vorbeikommen möchten, vereinbaren Sie bitte vorher telefonisch einen Termin."),
]

from posts import POSTS
from topics import TOPICS
from deepen import DEEPEN
from towns_a import T as _TA
from towns_b import T as _TB
TOWNS = {**_TA, **_TB}
TOWN_SLUG = {v[0]: k for k, v in TOWNS.items()}
assert all(n in TOWN_SLUG for n in AREAS_ALL), [n for n in AREAS_ALL if n not in TOWN_SLUG]
def tlink(n):
    return f'<a href="/schluesseldienst-{TOWN_SLUG[n]}/">{E(n)}</a>'

def fit_desc(d):
    for suf in (" Praxistipps vom Schlüsseldienst in Darmstadt.", " Festpreis vorab, Notdienst 24h."):
        if len(d) < 128 and len(d + suf) <= 158:
            d += suf
    return d

def tel_btn(cls="btn"):
    return f'<a class="{cls}" href="tel:{TEL}">{ICON_PHONE}<span>{E(PHONE)}</span></a>'

def head(title, desc, path, extra_schema="", noindex=False):
    url = DOMAIN + path
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{robots}
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website"><meta property="og:image" content="{DOMAIN}/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b3d6b"><meta property="og:url" content="{url}"><meta property="og:locale" content="de_DE">
<link rel="stylesheet" href="/style.css">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{extra_schema}{crumbs(path)}
</head><body>"""

def header():
    nav = "".join(f'<a href="/{x[0]}/">{E(x[1].split(" und ")[0])}</a>' for x in SERVICES[:4])
    return f"""<header class="top"><div class="wrap bar">
<a class="logo" href="/"><img class="logo-img" src="/logo.png" width="46" height="46" alt="ABA Schlüsseldienst Logo"><span class="logo-t">{E(CFG['brand'])}<small>Darmstadt</small></span></a>
<nav class="dnav">{nav}<a href="/einsatzgebiet/">Einsatzgebiet</a><a href="/kontakt/">Kontakt</a></nav>
<a class="btn sm" href="tel:{TEL}">{ICON_PHONE}<span>Anrufen</span></a></div></header>"""

def footer():
    dist = "".join(f'<li><a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a></li>' for d in DISTRICTS)
    towns = "".join(f"<li>{tlink(n)}</li>" for n in AREAS_ALL)
    return f"""<footer><div class="wrap fgrid">
<div><h3>{E(CFG['brand'])} – Darmstadt</h3>
<p><a class="fl" href="tel:{TEL}">{ICON_PHONE}<span>{E(PHONE)}</span></a><br><a class="fl" href="mailto:{E(CFG['email'])}">{ICON_MAIL}<span>{E(CFG['email'])}</span></a></p>
<p class="small">Standort Darmstadt:<br>{E(CFG['dar_address'])}<br>Mobiler Einsatz im ganzen Raum Darmstadt</p></div>
<div><h3>Einzugsgebiete</h3><ul class="cols2"><li><a href="/einsatzgebiet/">Darmstadt</a></li>{dist}{towns}</ul></div>
<div><h3>Rechtliches</h3><ul><li><a href="/ratgeber/">Blog</a></li><li><a href="/impressum/">Impressum</a></li><li><a href="/datenschutz/">Datenschutz</a></li><li><a href="/agb/">AGB</a></li></ul></div>
</div>
<div class="wrap partners"><h3>Unsere Zulieferer</h3><div class="plogos">{"".join(f'<span><img src="/partner/{k}.png" alt="{n}" height="40"></span>' for k, n in [("abus","ABUS"),("dom","DOM Sicherheitstechnik"),("wilka","WILKA Schließtechnik"),("winkhaus","Winkhaus"),("ikon","ZI IKON"),("bks","BKS"),("evva","EVVA")])}</div></div>
<div class="wrap fbottom"><p>© {datetime.date.today().year} {E(CFG['brand'])} Darmstadt · Alle Rechte vorbehalten.</p><p>Partner: Marketing Agentur</p></div></footer>
<a class="fab" href="tel:{TEL}" aria-label="Jetzt anrufen">{ICON_PHONE}</a>
<noscript><style>.fab{{opacity:1!important;pointer-events:auto!important;transform:none!important}}</style></noscript>
<script>(function(){{var f=document.querySelector(".fab");if(!f)return;function u(){{f.classList.toggle("show",window.scrollY>420)}}u();window.addEventListener("scroll",u,{{passive:true}})}})()</script>
</body></html>"""

def locksmith_schema():
    d = {"@context": "https://schema.org", "@type": "Locksmith", "name": CFG["brand"] + " Darmstadt",
         "url": DOMAIN + "/", "logo": DOMAIN + "/logo.png", "image": DOMAIN + "/og.png", "telephone": TEL, "email": CFG["email"],
         "address": {"@type": "PostalAddress", "streetAddress": CFG["dar_street"], "postalCode": CFG["dar_zip"],
                     "addressLocality": CFG["dar_city"], "addressRegion": "Hessen", "addressCountry": "DE"},
         "areaServed": [{"@type": "City", "name": "Darmstadt"}] + [{"@type": "City", "name": n} for n in AREAS_ALL],
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
              "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
              "opens": "00:00", "closes": "23:59"}],
         "parentOrganization": {"@type": "Organization", "name": CFG["company"],
              "address": {"@type": "PostalAddress", "streetAddress": CFG["hq_street"], "postalCode": CFG["hq_zip"],
                          "addressLocality": CFG["hq_city"], "addressCountry": "DE"}}}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"

def faq_schema(items):
    d = {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"

def faq_html(items):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in items)

NAMES = {f"/{x[0]}/": x[1] for x in SERVICES}
NAMES.update({f"/schluesseldienst-{d[0]}/": d[1] for d in DISTRICTS})
NAMES.update({f"/schluesseldienst-{k}/": v[0] for k, v in TOWNS.items()})
NAMES.update({f"/ratgeber/{p['slug']}/": p["title"] for p in POSTS})
NAMES.update({f"/darmstadt/{t['slug']}/": t["title"] for t in TOPICS})
NAMES.update({"/einsatzgebiet/": "Einsatzgebiet", "/ratgeber/": "Ratgeber", "/kontakt/": "Kontakt"})
SVC_NAME = {x[0]: x[1] for x in SERVICES}

def crumbs(path):
    items = [("Start", DOMAIN + "/")]
    if path in NAMES:
        if path.startswith("/schluesseldienst-"):
            items.append(("Einsatzgebiet", DOMAIN + "/einsatzgebiet/"))
        elif path.startswith("/ratgeber/") and path != "/ratgeber/":
            items.append(("Ratgeber", DOMAIN + "/ratgeber/"))
        elif path.startswith("/darmstadt/"):
            t = next(t for t in TOPICS if f"/darmstadt/{t['slug']}/" == path)
            items.append((SVC_NAME[t["svc"]], DOMAIN + f"/{t['svc']}/"))
        items.append((NAMES[path], DOMAIN + path))
    if len(items) < 2:
        return ""
    d = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + "</script>"

pages = {}  # path -> html
sitemap = []

def add(path, html_text, prio="0.7", index=True):
    pages[path] = html_text
    if index:
        sitemap.append((path, prio))

# ---------- Startseite (Landingpage-Ablauf nach Vorlage) ----------
def _ic(p):
    return f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
IC_LOCK = _ic('<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>')
IC_SHIELD = _ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/>')
IC_CAR = _ic('<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>')
IC_SPARK = _ic('<path d="m12 3 1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 3v4M17 5h4"/>')
IC_CLOCK = _ic('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>')
IC_EURO = _ic('<path d="M18 7a7 7 0 1 0 0 10"/><path d="M4 10h10M4 14h10"/>')
IC_DOC = _ic('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>')
IC_PIN2 = _ic('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>')
IC_OK = _ic('<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>')
IC_USER = _ic('<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>')
IC_KEY = _ic('<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>')

MAIL = f'mailto:{CFG["email"]}?subject=Anfrage%20Schl%C3%BCsseldienst%20Darmstadt'
LP_SVC = [("tueroeffnung", IC_KEY, "Türöffnung Darmstadt", "Schnelle, zerstörungsfreie Öffnung Ihrer Wohnungs- oder Haustür, möglichst ohne Beschädigung."),
          ("schlosswechsel", IC_LOCK, "Schlossaustausch Darmstadt", "Neue Zylinder und Sicherheitsschlösser, fachmännisch in Darmstadt montiert."),
          ("einbruchschutz", IC_SHIELD, "Einbruchschutz Darmstadt", "Sicherheitsbeschläge, Querriegel und Schließanlagen für Ihr Zuhause in Darmstadt."),
          ("autoschluessel-notoeffnung", IC_CAR, "Schlüsselnotdienst Darmstadt", "Schlüssel verloren oder im Auto eingeschlossen? Wir helfen schnell weiter.")]
lp_cards = "".join(f'<a class="lp-card" href="/{sl}/"><span class="lp-ic">{ic}</span><h3>{E(t)}</h3><p>{E(d)}</p></a>' for sl, ic, t, d in LP_SVC)
LP_STEPS = [("Anrufen", f"Sie rufen uns unter {PHONE} an. Wir nennen Ihnen sofort den Festpreis."),
            ("Anfahrt", "Sie erfahren am Telefon, wann wir bei Ihnen in Darmstadt sind, bevor Sie zusagen."),
            ("Öffnen", "Zerstörungsfreie Türöffnung mit professionellem Werkzeug, wo immer es technisch geht."),
            ("Bezahlen", "Transparente Abrechnung zum vereinbarten Preis. Sie erhalten eine ordentliche Rechnung.")]
lp_steps = "".join(f'<div class="lp-step"><span class="n">{i+1:02d}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div>' for i, (t, d) in enumerate(LP_STEPS))
LP_WHY = [(IC_SPARK, "Zerstörungsfreie Türöffnung", "Wir gehen zuerst schonend vor, damit Tür und Schloss möglichst unversehrt bleiben."),
          (IC_CLOCK, "Anfahrtszeit ehrlich genannt", "Wie lange wir nach Darmstadt brauchen, sagen wir Ihnen am Telefon, nicht erst vor der Tür."),
          (IC_EURO, "Festpreis vorab", "Transparente Preise und faire Abrechnung, auch nachts und am Wochenende."),
          (IC_DOC, "Ordentliche Rechnung", "Sie erhalten eine nachvollziehbare Rechnung. Zahlungsarten klären wir vorab am Telefon."),
          (IC_PIN2, "Standort in Darmstadt", f"Sie finden uns in der {CFG['dar_address']}. Einsätze fahren wir mobil.")]
lp_why = "".join(f'<div class="lp-why"><h3><span class="lp-i">{ic}</span>{E(t)}</h3><p>{E(d)}</p></div>' for ic, t, d in LP_WHY)
lp_checks = "".join(f'<li>{IC_OK}<span>{E(t)}</span></li>' for t in ["Kostenlose Beratung am Telefon", "Anfahrtskosten nennen wir vorab im Gesamtpreis", "Beschädigungsfreie Türöffnung, wo immer möglich", "Mögliche Zuschläge nennen wir vor dem Einsatz", "Rechnung nach erledigter Arbeit"])
LP_PRINC = [("Erst Preis, dann Einsatz", "Sie hören den Festpreis am Telefon und entscheiden dann in Ruhe, ob wir kommen."),
            ("Berechtigung prüfen", "Wir öffnen nur, wenn Sie berechtigt sind. Das schützt Sie und Ihre Nachbarn."),
            ("Nichts ohne Ihre Zustimmung", "Ändert sich vor Ort etwas, entscheiden Sie. Wir arbeiten nicht auf Verdacht weiter.")]
lp_princ = "".join(f'<div class="lp-q"><span class="lp-stars">{IC_OK}</span><p>{E(d)}</p><b>{E(t)}</b></div>' for t, d in LP_PRINC)
LP_FAQ = [FAQ[0], FAQ[1], ("Wird die Tür beschädigt?", "Wir öffnen zuerst zerstörungsfrei. Nur wenn das technisch nicht möglich ist, besprechen wir Alternativen mit Ihnen, bevor etwas beschädigt wird."),
          ("Welche Zahlungsmöglichkeiten gibt es?", "Die möglichen Zahlungsarten klären wir vorab am Telefon. Sie erhalten nach dem Einsatz eine ordentliche Rechnung."),
          ("Sind Sie auch im Umland von Darmstadt tätig?", f"Ja, wir sind mobil in ganz Darmstadt und im Umland unterwegs, zum Beispiel in {', '.join(NEARBY[:5])} und weiteren Orten. Alle Orte finden Sie unter Einsatzgebiet.")]
lp_faq = "".join(f'<details{" open" if i==0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(LP_FAQ))
home = head("Schlüsseldienst Darmstadt 24h Notdienst | Festpreis am Telefon | ABA",
            "Schlüsseldienst für Darmstadt und Umgebung: 24h Notdienst, Türöffnung ohne Schaden, Festpreis vorab am Telefon. Jetzt anrufen.",
            "/", locksmith_schema() + faq_schema(LP_FAQ)) + header() + f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="pill">{ICON_PIN}<span>Darmstadt · {E(CFG['dar_zip'])} · Südhessen</span></p>
<h1>Schlüsseldienst <span class="acc">Darmstadt</span></h1>
<p class="sub">24/7 Türöffnung zum Festpreis</p>
<p class="lead">Ausgesperrt in Darmstadt oder den umliegenden Orten? Wir öffnen Ihre Tür <strong>zerstörungsfrei</strong> und zum <strong>Festpreis vorab</strong>. Tag und Nacht, die Anfahrtszeit nennen wir Ihnen am Telefon.</p>
<p class="ctas">{tel_btn("btn big")}<a class="btn big ghost" href="{MAIL}">{ICON_MAIL}<span>Anfrage senden</span></a></p>
</div>
<div class="vis"><div class="art">{ICON_KEY_BIG}</div>
<div class="stats"><div class="stat"><b>24/7</b><span>Notdienst</span></div><div class="stat"><b>Festpreis</b><span>vorab am Telefon</span></div><div class="stat"><b>Schonend</b><span>möglichst ohne Schaden</span></div></div></div>
</div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Leistungen in Darmstadt</p><h2>Ihr Schlüsseldienst: kompetent &amp; fair</h2>
<p><a class="lp-more" href="/kontakt/">Beratung anfordern →</a></p><div class="lp-cards">{lp_cards}</div></div></section>
<section class="s alt"><div class="wrap"><p class="eyebrow">So einfach geht's</p><h2>In 4 Schritten zur offenen Tür</h2><div class="lp-steps">{lp_steps}</div></div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Warum wir</p><h2>Ihr Schlüsseldienst in Darmstadt</h2>
<p class="muted">Ehrliche Arbeit, faire Preise und Verlässlichkeit, wenn es darauf ankommt.</p><div class="lp-whys">{lp_why}</div></div></section>
<section class="s alt"><div class="wrap"><p class="eyebrow">Festpreis</p><h2>Faire Preise. Keine bösen Überraschungen.</h2>
<p class="muted">Wir nennen Ihnen den Endpreis bereits am Telefon: ehrlich, transparent und ohne versteckte Kosten.</p>
<ul class="lp-checks">{lp_checks}</ul>
<div class="lp-garantie"><p class="eyebrow">Festpreis vorab</p><h3>Endpreis schon am Telefon</h3>
<p class="muted">Sie hören den Preis inklusive Anfahrt nach Darmstadt, bevor Sie zusagen. Mögliche Zuschläge, zum Beispiel nachts, nennen wir im Gesamtpreis.</p>
<ul class="lp-checks small">{"".join(f"<li>{IC_OK}<span>{E(t)}</span></li>" for t in ["Preis vorab, kein Kleingedrucktes", "Zerstörungsfreie Türöffnung", "Ordentliche Rechnung"])}</ul>
<p>{tel_btn("btn big")}</p></div></div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Unser Versprechen</p><h2>Darauf können Sie sich verlassen</h2><div class="lp-qs">{lp_princ}</div></div></section>
<section class="s alt"><div class="wrap"><p class="eyebrow">FAQ</p><h2>Häufige Fragen</h2>{lp_faq}</div></section>
<section class="s" id="kontakt"><div class="wrap"><p class="eyebrow">Kontakt</p><h2>Sofort-Hilfe rund um die Uhr</h2>
<p class="muted">Im Notfall am schnellsten: einfach anrufen. Für unverbindliche Anfragen nutzen Sie gern das Formular oder schreiben Sie uns eine E-Mail.</p>
<div class="lp-contact"><a class="lp-ct" href="tel:{TEL}"><span class="lp-ic on">{ICON_PHONE}</span><span><small>24/7 Notruf</small><b>{E(PHONE)}</b></span></a>
<a class="lp-ct" href="mailto:{E(CFG['email'])}"><span class="lp-ic">{ICON_MAIL}</span><span><small>E-Mail</small><b>{E(CFG['email'])}</b></span></a>
<div class="lp-ct"><span class="lp-ic">{ICON_PIN}</span><span><small>Einsatzgebiet</small><b>Darmstadt &amp; Umgebung</b></span></div></div>
<form class="lp-form" id="lpf" action="mailto:{E(CFG['email'])}" method="post" enctype="text/plain"><h3>Anfrage senden</h3>
<label>Name<input name="Name" autocomplete="name" required></label>
<label>Telefon<input name="Telefon" type="tel" autocomplete="tel" required></label>
<label>Ihre Nachricht<textarea name="Nachricht" rows="4" placeholder="Wo sind Sie und was ist passiert?"></textarea></label>
<button class="btn big" type="submit">{ICON_MAIL}<span>Anfrage senden</span></button>
<p class="small muted">Bei Notfällen bitte direkt anrufen. Die Anfrage öffnet Ihr E-Mail-Programm.</p></form></div></section>
<script>(function(){{var f=document.getElementById("lpf");if(!f)return;f.addEventListener("submit",function(e){{e.preventDefault();var d=new FormData(f);var b="Name: "+d.get("Name")+"\\nTelefon: "+d.get("Telefon")+"\\n\\n"+d.get("Nachricht");location.href="mailto:{CFG['email']}?subject="+encodeURIComponent("Anfrage Schlüsseldienst Darmstadt")+"&body="+encodeURIComponent(b)}})}})()</script>
""" + footer()
add("/", home, "1.0")

# ---------- Leistungsseiten ----------
for slug, name, short, paras, bullets in SERVICES:
    ex = EXTRA.get(slug, {})
    related = [p for p in POSTS if p["svc"] == slug]
    rel = ""
    if related:
        rel = "<h2>Mehr zum Thema</h2><ul>" + "".join(f'<li><a href="/ratgeber/{p["slug"]}/">{E(p["title"])}</a></li>' for p in related) + "</ul>"
    tl = [t for t in TOPICS if t["svc"] == slug]
    if tl:
        rel += "<h2>Darmstadt: weitere Hilfe</h2><ul>" + "".join(f'<li><a href="/darmstadt/{t["slug"]}/">{E(t["title"])}</a></li>' for t in tl) + "</ul>"
    others = "".join(f'<li><a href="/{s[0]}/">{E(s[1])}</a></li>' for s in SERVICES if s[0] != slug)
    when = ("<h2>Wann Sie uns brauchen</h2><ul class=\"ticks\">" + "".join(f"<li>{E(w)}</li>" for w in ex.get("when", [])) + "</ul>") if ex.get("when") else ""
    dar = f"<h2>{E(name)} in Darmstadt</h2><p>{E(ex['darmstadt'])}</p>" if ex.get("darmstadt") else ""
    faqs = ex.get("faq", [])
    faq_block = f"<h2>Häufige Fragen</h2>{faq_html(faqs)}" if faqs else ""
    svc_schema = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": f"{name} in Darmstadt", "serviceType": name,
        "description": short, "areaServed": {"@type": "City", "name": "Darmstadt"},
        "provider": {"@type": "Locksmith", "name": CFG["brand"], "telephone": TEL, "url": DOMAIN + "/"}}, ensure_ascii=False) + "</script>"
    schema = locksmith_schema() + svc_schema + (faq_schema(faqs) if faqs else "")
    title = f"{name} Darmstadt | ABA Schlüsseldienst 24h"
    body = head(title, f"{name} in Darmstadt und Umgebung: {short}", f"/{slug}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › {E(name)}</nav>
<h1>{E(name)} in <span class="acc">Darmstadt</span></h1><p class="lead">{E(short)}</p><p>{tel_btn("btn big")}</p>
{"".join(f"<p>{E(p)}</p>" for p in paras)}
<h2>Das gehört dazu</h2><ul class="ticks">{"".join(f"<li>{E(b)}</li>" for b in bullets)}</ul>
{when}{dar}
<h2>So läuft es ab</h2><ol class="steps"><li>Sie rufen an und schildern die Lage.</li><li>Sie erfahren den Festpreis und die Anfahrtszeit.</li><li>Wir erledigen die Arbeit möglichst ohne Schaden.</li><li>Sie erhalten eine ordentliche Rechnung.</li></ol>
{faq_block}
<h2>Einsatzorte</h2><p>{E(name)} bieten wir in ganz Darmstadt an, unter anderem in {E(", ".join(d[1] for d in DISTRICTS))} sowie in {E(", ".join(NEARBY[:4]))} und weiteren Orten.</p>
{rel}<h2>Weitere Leistungen</h2><ul>{others}</ul></main>""" + footer()
    add(f"/{slug}/", body, "0.9")

# ---------- Ortsseiten ----------
from districts_content import D as DC
for slug, name, area, intro in DISTRICTS:
    c = DC[slug]
    title = f"Schlüsseldienst {name} | Notdienst 24h | ABA Darmstadt"
    desc = f"Schlüsseldienst {name} in Darmstadt: Notdienst 24h, Türöffnung ohne Schaden, Schlosswechsel. Festpreis vorab am Telefon. Standort Karlstraße 47."
    svc = "".join(f'<li><a href="/{s_[0]}/">{E(s_[1])}</a></li>' for s_ in SERVICES)
    others = "".join(f'<a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS if d[0] != slug)
    secs = "".join(f"<h2>{E(h)}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps) for h, ps in c["sections"])
    schema = locksmith_schema() + faq_schema(c["faq"])
    body = head(title, desc, f"/schluesseldienst-{slug}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/einsatzgebiet/">Einsatzgebiet</a> › {E(name)}</nav>
<h1>Schlüsseldienst <span class="acc">{E(name)}</span></h1><p class="lead">{E(c["lead"])}</p><p>{tel_btn("btn big")}</p>
{"".join(f"<p>{E(p)}</p>" for p in c["intro"])}
{secs}
<h2>So läuft Ihr Einsatz in {E(name)}</h2>
<ol class="steps"><li>Sie rufen an und sagen, wo Sie sind und welche Tür betroffen ist.</li><li>Wir nennen Ihnen den Festpreis und die Anfahrtszeit. Sie entscheiden in Ruhe.</li><li>Wir prüfen kurz Ihre Berechtigung und öffnen möglichst ohne Schaden.</li><li>Sie erhalten eine ordentliche Rechnung und bezahlen erst nach erledigter Arbeit.</li></ol>
<h2>Ihre Sicherheit steht im Vordergrund</h2>
<p>Seriös erkennen Sie uns daran, dass wir den Preis vorher nennen, uns Ihre Berechtigung zeigen lassen und Änderungen nur mit Ihrer ausdrücklichen Zustimmung vornehmen. Unseren Standort in Darmstadt finden Sie in der {E(CFG["dar_address"])}. Hintergründe lesen Sie im Ratgeber <a href="/ratgeber/schluesseldienst-kosten-darmstadt-abzocke-erkennen/">Kosten und Abzocke erkennen</a>.</p>
<h2>Leistungen in {E(name)}</h2><ul>{svc}</ul>
<h2>Häufige Fragen zu {E(name)}</h2>{faq_html(c["faq"])}
<div class="cta"><h3>Jetzt in {E(name)} Hilfe holen</h3><p class="muted">Festpreis vorab, 24 Stunden erreichbar.</p><p>{tel_btn("btn big")}</p></div>
<h2>Weitere Stadtteile</h2><p class="chips">{others}</p></main>""" + footer()
    add(f"/schluesseldienst-{slug}/", body, "0.8")

# ---------- Einzugsgebiet-Orte ----------
for idx, n in enumerate(AREAS_ALL):
    slug = TOWN_SLUG[n]
    name, lead, paras = TOWNS[slug]
    faqs = [(f"Wie schnell sind Sie in {name}?", f"Die Anfahrtszeit hängt von Ihrem Standort und der Auslastung ab. Wir nennen Ihnen am Telefon eine ehrliche Zeit für {name}, bevor Sie sich entscheiden."),
            (f"Was kostet ein Schlüsseldienst in {name}?", "Den Preis nennen wir vorab als Festpreis. Er richtet sich nach Tür, Uhrzeit, Entfernung und Aufwand. Änderungen gibt es nur mit Ihrer ausdrücklichen Zustimmung."),
            (f"Sind Sie in {name} auch nachts und am Wochenende erreichbar?", "Ja, unser Notdienst ist 24 Stunden an 365 Tagen erreichbar. Mögliche Zuschläge nennen wir Ihnen vorab im Gesamtpreis.")]
    title = f"Schlüsseldienst {name} | Notdienst 24h | ABA Darmstadt"
    desc = fit_desc(lead)
    near = [AREAS_ALL[(idx + k) % len(AREAS_ALL)] for k in range(1, 9)]
    svc = "".join(f'<li><a href="/{s_[0]}/">{E(s_[1])}</a></li>' for s_ in SERVICES)
    schema = locksmith_schema() + faq_schema(faqs)
    body = head(title, desc, f"/schluesseldienst-{slug}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/einsatzgebiet/">Einsatzgebiet</a> › {E(name)}</nav>
<h1>Schlüsseldienst <span class="acc">{E(name)}</span></h1><p class="lead">{E(lead)}</p><p>{tel_btn("btn big")}</p>
{"".join(f"<p>{E(p)}</p>" for p in paras)}
<h2>So läuft Ihr Einsatz in {E(name)}</h2>
<ol class="steps"><li>Sie rufen an und sagen, wo Sie sind und welche Tür betroffen ist.</li><li>Wir nennen Ihnen den Festpreis und eine ehrliche Anfahrtszeit. Sie entscheiden in Ruhe.</li><li>Wir prüfen kurz Ihre Berechtigung und öffnen möglichst ohne Schaden.</li><li>Sie erhalten eine ordentliche Rechnung und bezahlen erst nach erledigter Arbeit.</li></ol>
<h2>Seriös und transparent</h2>
<p>Wir kommen mobil aus Darmstadt (Standort: {E(CFG["dar_address"])}) zu Ihnen nach {E(name)}. Woran Sie einen fairen Schlüsseldienst erkennen, lesen Sie im Ratgeber <a href="/ratgeber/schluesseldienst-kosten-darmstadt-abzocke-erkennen/">Kosten und Abzocke erkennen</a>. Alle Einsätze in Darmstadt selbst finden Sie unter <a href="/einsatzgebiet/">Einsatzgebiet</a>.</p>
<h2>Leistungen in {E(name)}</h2><ul>{svc}</ul>
<h2>Häufige Fragen zu {E(name)}</h2>{faq_html(faqs)}
<div class="cta"><h3>Jetzt in {E(name)} Hilfe holen</h3><p class="muted">Festpreis vorab, 24 Stunden erreichbar.</p><p>{tel_btn("btn big")}</p></div>
<h2>Weitere Orte in der Nähe</h2><p class="chips">{"".join(tlink(x) for x in near)}</p></main>""" + footer()
    add(f"/schluesseldienst-{slug}/", body, "0.7")

# ---------- Einsatzgebiet ----------
body = head("Einsatzgebiet Darmstadt und Umgebung | ABA Schlüsseldienst", "Einsatzgebiet des Schlüsseldienstes Darmstadt: alle Stadtteile und über 25 Orte im Umland. Notdienst 24h, Festpreis vorab am Telefon, Standort Karlstraße 47.", "/einsatzgebiet/", locksmith_schema()) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › Einsatzgebiet</nav>
<h1>Einsatzgebiet: <span class="acc">Darmstadt</span> und Umgebung</h1>
<p class="lead">Wir sind mobil in ganz Darmstadt und im Umland im Einsatz.</p>
<h2>Stadtteile</h2><p class="chips">{"".join(f'<a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS)}</p>
<h2>Umland</h2><p class="chips">{"".join(tlink(n) for n in AREAS_ALL)}</p>
<p>Nicht dabei? Rufen Sie uns an, wir klären am Telefon, ob und wann wir bei Ihnen sein können: {tel_btn("btn")}</p></main>""" + footer()
add("/einsatzgebiet/", body, "0.8")

# ---------- Kontakt ----------
body = head("Kontakt | ABA Schlüsseldienst Darmstadt Notdienst", "Kontakt zu ABA Schlüsseldienst Darmstadt: Notdienst 24/7, Festpreis vorab am Telefon, Standort Karlstraße 47, 64283 Darmstadt.", "/kontakt/", locksmith_schema()) + header() + f"""
<main class="wrap article"><h1>Kontakt</h1>
<p class="lead">Im Notfall bitte anrufen. Wir sind 24 Stunden an 365 Tagen erreichbar.</p><p>{tel_btn("btn big")}</p>
<p>E-Mail: <a href="mailto:{E(CFG['email'])}">{E(CFG['email'])}</a></p>
<p><b>Standort Darmstadt</b><br>{E(CFG['company'])}<br>{E(CFG['dar_street'])}<br>{E(CFG['dar_zip'])} {E(CFG['dar_city'])}</p>
<p>Unternehmenssitz: {E(CFG['hq_address'])}</p>
<p>Die meisten Einsätze fahren wir mobil zu Ihnen im ganzen Raum Darmstadt. Für einen Besuch vor Ort bitten wir um eine kurze Terminabsprache per Telefon.</p></main>""" + footer()
add("/kontakt/", body, "0.6")

# ---------- Ratgeber (im Hauptmenue, auf Startseite, im Footer) ----------
def render_body(parts):
    out = ""
    for p in parts:
        if isinstance(p, tuple):
            out += f"<h2>{E(p[1])}</h2>"
        elif isinstance(p, list):
            out += "<ul>" + "".join(f"<li>{E(i)}</li>" for i in p) + "</ul>"
        else:
            out += f"<p>{E(p)}</p>"
    return out

items = "".join(f'<li><a href="/ratgeber/{p["slug"]}/"><b>{E(p["title"])}</b></a><br>{E(p["desc"])}</li>' for p in POSTS)
body = head("Ratgeber Schlüsseldienst Darmstadt: Tipps zu Türöffnung & Einbruchschutz",
            "Ratgeber für Darmstadt: Tipps zu Türöffnung, Schlosswechsel, Einbruchschutz, Autoschlüssel und Kosten.", "/ratgeber/", locksmith_schema()) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › Ratgeber</nav>
<h1>Ratgeber Schlüsseldienst <span class="acc">Darmstadt</span></h1><p class="lead">Praktische Tipps für Darmstadt und Umgebung.</p><ul class="posts">{items}</ul></main>""" + footer()
add("/ratgeber/", body, "0.8")

for p in POSTS:
    svc = next(x for x in SERVICES if x[0] == p["svc"])
    others = [q for q in POSTS if q["slug"] != p["slug"]]
    more = "".join(f'<li><a href="/ratgeber/{q["slug"]}/">{E(q["title"])}</a></li>' for q in others[:4])
    dist = "".join(f'<a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS)
    schema = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
        "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "de",
        "about": {"@type": "City", "name": "Darmstadt"},
        "author": {"@type": "Organization", "name": CFG["company"]},
        "publisher": {"@type": "Organization", "name": CFG["company"]},
        "mainEntityOfPage": f"{DOMAIN}/ratgeber/{p['slug']}/"}, ensure_ascii=False) + "</script>"
    body = head(p["title"] + " | ABA Ratgeber", fit_desc(p["desc"]), f"/ratgeber/{p['slug']}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/ratgeber/">Ratgeber</a></nav>
<h1>{E(p["title"])}</h1>{render_body(p["body"])}{render_body(DEEPEN.get(p["slug"], []))}
<div class="cta"><b>Brauchen Sie Hilfe in Darmstadt?</b><br>Mehr zu <a href="/{svc[0]}/">{E(svc[1])}</a> in Darmstadt. Festpreis vorab am Telefon.<br><br>{tel_btn("btn")}</div>
<h2>Einsatzorte in Darmstadt</h2><p class="chips">{dist}</p>
<h2>Weitere Artikel</h2><ul>{more}</ul></main>""" + footer()
    add(f"/ratgeber/{p['slug']}/", body, "0.7")

# ---------- Darmstadt-Themenseiten (nur von Leistungsseiten und untereinander verlinkt) ----------
for t in TOPICS:
    svc = next(x for x in SERVICES if x[0] == t["svc"])
    more = "".join(f'<li><a href="/darmstadt/{q["slug"]}/">{E(q["title"])}</a></li>' for q in TOPICS if q["slug"] != t["slug"])
    schema = locksmith_schema() + '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": t["title"], "description": t["desc"],
        "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "de", "about": {"@type": "City", "name": "Darmstadt"},
        "author": {"@type": "Organization", "name": CFG["company"]}, "publisher": {"@type": "Organization", "name": CFG["company"]},
        "mainEntityOfPage": f"{DOMAIN}/darmstadt/{t['slug']}/"}, ensure_ascii=False) + "</script>"
    body = head(t["title"] + " | ABA Darmstadt", fit_desc(t["desc"]), f"/darmstadt/{t['slug']}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/{svc[0]}/">{E(svc[1])}</a></nav>
<h1>{E(t["title"])}</h1>{render_body(t["body"])}{render_body(DEEPEN.get(t["slug"], []))}
<div class="cta"><b>Hilfe in Darmstadt?</b><br>Mehr zu <a href="/{svc[0]}/">{E(svc[1])}</a>. Festpreis vorab am Telefon.<br><br>{tel_btn("btn")}</div>
<h2>Das könnte Sie auch interessieren</h2><ul>{more}</ul></main>""" + footer()
    add(f"/darmstadt/{t['slug']}/", body, "0.7")

# ---------- Impressum / Datenschutz ----------
body = head("Impressum", "Impressum", "/impressum/", noindex=True) + header() + f"""
<main class="wrap article"><h1>Impressum</h1>
<p>{E(CFG['company'])}<br>Sitz der Gesellschaft: {E(CFG['hq_street'])}, {E(CFG['hq_zip'])} {E(CFG['hq_city'])}</p>
<p>Standort Darmstadt:<br>{E(CFG['dar_street'])}, {E(CFG['dar_zip'])} {E(CFG['dar_city'])}</p>
<p>Telefon: {E(PHONE)}<br>E-Mail: {E(CFG['email'])}</p>
<p>Vertretungsberechtigt, Handelsregister, USt-IdNr.: <b>[TODO: aus dem Impressum der Hauptseite übernehmen]</b></p></main>""" + footer()
add("/impressum/", body, index=False)
body = head("Datenschutzerklärung", "Datenschutzerklärung", "/datenschutz/", noindex=True) + header() + """
<main class="wrap article"><h1>Datenschutzerklärung</h1>
<p><b>[TODO: Datenschutzerklärung der Hauptseite übernehmen und anpassen. Diese Seite setzt keine Cookies und lädt keine externen Dienste.]</b></p></main>""" + footer()
add("/datenschutz/", body, index=False)

body = head("Allgemeine Geschäftsbedingungen", "AGB", "/agb/", noindex=True) + header() + """
<main class="wrap article"><h1>AGB</h1>
<p><b>[TODO: AGB der Hauptseite übernehmen und anpassen.]</b></p></main>""" + footer()
add("/agb/", body, index=False)

# ---------- 404 ----------
add("/404.html", head("Seite nicht gefunden", "Seite nicht gefunden", "/404.html", noindex=True) + header() +
    '<main class="wrap article"><h1>Seite nicht gefunden</h1><p><a href="/">Zur Startseite</a></p></main>' + footer(), index=False)

# ---------- Schreiben ----------
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
for path, content in pages.items():
    if path.endswith(".html"):
        fp = os.path.join(OUT, path.lstrip("/"))
    else:
        fp = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)

shutil.copy(os.path.join(ROOT, "assets", "style.css"), os.path.join(OUT, "style.css"))
for _f in ("logo.png", "favicon.ico", "favicon-32.png", "favicon-192.png", "apple-touch-icon.png"):
    shutil.copy(os.path.join(ROOT, "assets", _f), os.path.join(OUT, _f))
shutil.copytree(os.path.join(ROOT, "assets", "partner"), os.path.join(OUT, "partner"), dirs_exist_ok=True)
shutil.copy(os.path.join(ROOT, "assets", "og.png"), os.path.join(OUT, "og.png"))
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p, pr in sitemap:
    sm += f"<url><loc>{DOMAIN}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm + "</urlset>\n")
print(f"{len(pages)} Seiten, {len(sitemap)} in der Sitemap -> {OUT}")
