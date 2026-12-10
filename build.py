#!/usr/bin/env python3
"""Statischer Seitengenerator: ABA Schlüsseldienst - Einsatzgebiet Darmstadt.
Aufruf: python3 build.py  ->  schreibt alles nach ./public
Alle Firmendaten stehen in config.json."""
import json, os, shutil, html, datetime, re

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
from service_long import L as SLONG
from seo_meta import SVC_META, KW, place_meta, seo_title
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
    ("Was kostet eine Türöffnung?", "Den Preis nennen wir vorab am Telefon als Festpreis. Die Anfahrtskosten betragen 19,- €, Zahlung ist auch per PayPal möglich. Der Preis richtet sich nach Art der Tür, Uhrzeit und Aufwand. Änderungen gibt es nur mit Ihrer ausdrücklichen Zustimmung."),
    ("Sind Sie rund um die Uhr erreichbar?", "Ja, unser Notdienst ist 24 Stunden an 365 Tagen im Jahr erreichbar."),
    ("Beschädigen Sie beim Öffnen die Tür?", "Wir öffnen zunächst immer zerstörungsfrei. Ist das technisch nicht möglich, besprechen wir die Alternativen mit Ihnen, bevor wir weiterarbeiten."),
    ("Wo finde ich Sie in Darmstadt?", "Unser Standort in Darmstadt ist die Karlstraße 47, 64283 Darmstadt. Die meisten Einsätze laufen mobil bei Ihnen vor Ort. Wenn Sie vorbeikommen möchten, vereinbaren Sie bitte vorher telefonisch einen Termin."),
]

from posts import POSTS
from posts2 import POSTS2
from posts3 import POSTS3
from posts4 import POSTS4
from more import MORE
POSTS = POSTS + POSTS2 + POSTS3 + POSTS4
from topics import TOPICS
import landing as LD
from landings_a import LA
from landings_b import LB
LANDS = [dict(slug=LD.SLUG, svc="tueroeffnung", crumb="Tür zugefallen", title=LD.TITLE, desc=LD.DESC, h1=LD.H1, lead=LD.LEAD, sections=LD.SECTIONS, faq=LD.FAQ)] + LA + LB
from landings_c import X as _LX, X2 as _LX2, X3 as _LX3
for _d in LA + LB:
    if _d["slug"] in _LX:
        _d["sections"] = _d["sections"][:-1] + _LX[_d["slug"]] + _d["sections"][-1:]
    if _d["slug"] in _LX3:
        _d["sections"] = _d["sections"][:-1] + [_LX3[_d["slug"]]] + _d["sections"][-1:]
    if _d["slug"] in _LX2:
        _d["sections"] = _d["sections"][:-1] + [_LX2[_d["slug"]]] + _d["sections"][-1:]
LAND_BY_PATH = {f"/{d['slug']}/": d for d in LANDS}
from deepen import DEEPEN
from towns_a import T as _TA
from towns_b import T as _TB
from towns_c import C as TOWNS_C
from towns_d import D as TOWNS_D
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

import hashlib, re as _re
_css = open(os.path.join(ROOT, 'assets', 'style.css'), encoding='utf-8').read()
_css = _re.sub(r"/\*.*?\*/", "", _css, flags=_re.S)
_css = _re.sub(r"\s+", " ", _css)
_css = _re.sub(r"\s*([{};,>])\s*", r"\1", _css)
CSS_MIN = _css.replace(";}", "}").strip()
CSSV = hashlib.md5(CSS_MIN.encode()).hexdigest()[:8]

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
<link rel="stylesheet" href="/style.css?v={CSSV}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{extra_schema}{crumbs(path)}
</head><body>"""

def header():
    nav = "".join(f'<a href="/{x[0]}/">{E(x[1].split(" und ")[0])}</a>' for x in SERVICES[:4])
    return f"""<header class="top"><div class="wrap bar">
<a class="logo" href="/"><img class="logo-img" src="/logo-92.png" width="46" height="46" alt="ABA Schlüsseldienst Logo"><span class="logo-t">{E(CFG['brand'])}<small>Darmstadt</small></span></a>
<nav class="dnav">{nav}<a href="/einsatzgebiet/">Einsatzgebiet</a><a href="/kontakt/">Kontakt</a></nav>
<a class="btn sm" href="tel:{TEL}">{ICON_PHONE}<span>Anrufen</span></a></div></header>"""

def footer():
    dist = "".join(f'<li><a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a></li>' for d in DISTRICTS)
    towns = "".join(f"<li>{tlink(n)}</li>" for n in AREAS_ALL)
    return f"""<footer><div class="wrap fgrid">
<div><h3>{E(CFG['brand'])} – Darmstadt</h3>
<p><a class="fl" href="tel:{TEL}">{ICON_PHONE}<span>{E(PHONE)}</span></a><br><a class="fl" href="mailto:{E(CFG['email'])}">{ICON_MAIL}<span>{E(CFG['email'])}</span></a></p>
<p class="small">Standort Darmstadt:<br>{E(CFG['dar_address'])}<br>Mobiler Einsatz im ganzen Raum Darmstadt</p>
<p class="small">Hauptsitz: <a href="{CFG['hq_url']}">{E(CFG['company'])}</a>, {E(CFG['hq_city'])}</p></div>
<div><h3>Einzugsgebiete</h3><ul class="cols2"><li><a href="/einsatzgebiet/">Darmstadt</a></li>{dist}{towns}</ul></div>
<div><h3>Rechtliches</h3><ul><li><a href="/ratgeber/">Blog</a></li><li><a href="/seitenuebersicht/">Seitenübersicht</a></li><li><a href="/impressum/">Impressum</a></li><li><a href="/datenschutz/">Datenschutz</a></li></ul></div>
</div>
<div class="wrap fbottom"><p>© {datetime.date.today().year} {E(CFG['brand'])} Darmstadt · Alle Rechte vorbehalten.</p><p class="made">Made by <a href="https://marketing.loyalst.de" target="_blank" rel="noopener">LOYALST</a></p></div></footer>
<a class="fab" href="tel:{TEL}" aria-label="Jetzt anrufen">{ICON_PHONE}</a>
<noscript><style>.fab{{opacity:1!important;pointer-events:auto!important;transform:none!important}}</style></noscript>
<script>(function(){{var f=document.querySelector(".fab");if(!f)return;function u(){{f.classList.toggle("show",window.scrollY>420)}}u();window.addEventListener("scroll",u,{{passive:true}})}})()</script>
</body></html>"""

def locksmith_schema():
    d = {"@context": "https://schema.org", "@type": "Locksmith", "name": CFG["brand"] + " Darmstadt",
         "@id": DOMAIN + "/#business", "legalName": CFG["company"], "foundingDate": "1995",
         "url": DOMAIN + "/", "logo": DOMAIN + "/logo.png", "image": DOMAIN + "/og.png", "telephone": TEL, "email": CFG["email"],
         "slogan": "Festpreis vorab, zerstörungsfrei, 24h Notdienst",
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Leistungen Schlüsseldienst Darmstadt", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": x[1], "url": DOMAIN + "/" + x[0] + "/"}} for x in SERVICES]},
         "address": {"@type": "PostalAddress", "streetAddress": CFG["dar_street"], "postalCode": CFG["dar_zip"],
                     "addressLocality": CFG["dar_city"], "addressRegion": "Hessen", "addressCountry": "DE"},
         "areaServed": [{"@type": "City", "name": "Darmstadt"}] + [{"@type": "City", "name": n} for n in AREAS_ALL],
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
              "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
              "opens": "00:00", "closes": "23:59"}],
         "parentOrganization": {"@type": "Organization", "name": CFG["company"], "url": CFG["hq_url"],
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
NAMES.update({f"/{d['slug']}/": d["crumb"] for d in LANDS})
NAMES.update({"/einsatzgebiet/": "Einsatzgebiet", "/ratgeber/": "Ratgeber", "/kontakt/": "Kontakt"})
SVC_NAME = {x[0]: x[1] for x in SERVICES}

def crumbs(path):
    items = [("Start", DOMAIN + "/")]
    if path in NAMES:
        if path.startswith("/schluesseldienst-"):
            items.append(("Einsatzgebiet", DOMAIN + "/einsatzgebiet/"))
        elif path.startswith("/ratgeber/") and path != "/ratgeber/":
            items.append(("Ratgeber", DOMAIN + "/ratgeber/"))
        elif path in LAND_BY_PATH:
            _sv = LAND_BY_PATH[path]["svc"]
            items.append((SVC_NAME[_sv], DOMAIN + f"/{_sv}/"))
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

def _ti(p):
    return f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
TRUST_ITEMS = [
    (_ti('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/>'), "Zerstörungsfrei", "Beschädigungsfreie bzw. zerstörungsfreie Türöffnung"),
    (_ti('<path d="M18 7a7 7 0 1 0 0 10"/><path d="M4 10h10M4 14h10"/>'), "Top Preis-Leistung", "Seriöse Preise, PayPal-Zahlung möglich"),
    (_ti('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2M9 2h6"/>'), "In 20 Min. vor Ort", "Schnelle Hilfe innerhalb 20 min"),
    (_ti('<path d="M5 17h14M3 11l2-5h14l2 5v6H3z"/><circle cx="7.5" cy="17" r="1.5"/><circle cx="16.5" cy="17" r="1.5"/>'), "Anfahrt 19,-&nbsp;€", "Transparente Anfahrtskosten"),
    (_ti('<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>'), "Seit 1995", "Familienbetrieb mit Erfahrung"),
    (_ti('<path d="M3 21h18M5 21V9l7-5 7 5v12M9 21v-6h6v6"/>'), "Polizei &amp; Behörden", "Wir arbeiten auch für die Polizei &amp; Behörden"),
]
TRUST = "".join(f'<div class="tcard"><span class="ti">{ic}</span><b>{t}</b><small>{d}</small></div>' for ic, t, d in TRUST_ITEMS)

# ---------- Startseite ----------
svc_cards = "".join(f'<a class="card" href="/{x[0]}/"><h3>{E(x[1])}</h3><p>{E(x[2])}</p><span class="more">Mehr erfahren →</span></a>' for x in SERVICES)
MAIL = f'mailto:{CFG["email"]}?subject=Anfrage%20Schl%C3%BCsseldienst%20Darmstadt'
REVIEWS = [
    ("Sehr guter und zuverlässiger Schlüsseldienst! Der Service war schnell, freundlich und professionell. Mir wurde unkompliziert geholfen und alles wurde sauber und ordentlich erledigt. Besonders die freundliche Art und die schnelle Hilfe haben mich überzeugt. Ich kann den Schlüsseldienst definitiv weiterempfehlen und würde ihn jederzeit wieder kontaktieren! 👍🏼", "Ismail K."),
    ("Schneller Service, freundlicher Mitarbeiter und faire Preise. Problem wurde zügig gelöst. Empfehlenswert!", "Markus B."),
    ("Absolute Empfehlung! Der Service war super zuverlässig und extrem schnell vor Ort. Auch das Preis-Leistungs-Verhältnis stimmt hier einfach absolut. Gerne wieder! ☺️", "Sylvia G."),
]
REV_HTML = "".join(f'<figure class="rev"><div class="rh"><span class="rq" aria-hidden="true">“</span><span class="stars" role="img" aria-label="5 von 5 Sternen">★★★★★</span></div><blockquote>{E(t)}</blockquote><figcaption>{E(n)}</figcaption></figure>' for t, n in REVIEWS)

home = head("Schlüsseldienst Darmstadt 24h Notdienst | Festpreis | ABA",
            "Schlüsseldienst Darmstadt: 24h Notdienst, Türöffnung ohne Schaden, Schlosswechsel, Autoöffnung. Festpreis vorab, Anfahrt 19,- €. Familienbetrieb seit 1995.",
            "/", '<link rel="preload" as="image" type="image/webp" imagesrcset="/hero-480.webp 480w, /hero-720.webp 720w" imagesizes="(max-width:700px) calc(100vw - 80px), 480px" fetchpriority="high">' + locksmith_schema() + faq_schema(FAQ)) + header() + f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="pill">{ICON_PIN}<span>Darmstadt · Südhessen · Notdienst</span></p>
<h1>Schlüsseldienst <span class="acc">Darmstadt</span></h1>
<p class="sub">24/7 Türöffnung zum Festpreis</p>
<p class="lead">Ausgesperrt in Darmstadt oder Umgebung? Wir öffnen Ihre Tür <strong>zerstörungsfrei</strong>, wo immer es geht, und nennen den <strong>Festpreis vorab</strong> am Telefon. Tag und Nacht erreichbar.</p>
<p class="ctas">{tel_btn("btn big")}<a class="btn big ghost" href="{MAIL}">{ICON_MAIL}<span>Anfrage senden</span></a></p>
<p class="small"><a href="/tuer-zugefallen-darmstadt/">Tür zugefallen? Hier gibt es Soforthilfe</a></p>
</div>
<div class="vis"><div class="art photo"><picture><source type="image/webp" srcset="/hero-480.webp 480w, /hero-720.webp 720w" sizes="(max-width:700px) calc(100vw - 80px), 480px"><img src="/hero-team.jpg" alt="ABA Schlüsseldienst Mitarbeiter im Lager" width="720" height="1080" fetchpriority="high" decoding="async"></picture></div>
<div class="stats"><div class="stat"><b>24/7</b><span>Notdienst</span></div><div class="stat"><b>Festpreis</b><span>vorab am Telefon</span></div><div class="stat"><b>Schonend</b><span>möglichst ohne Schaden</span></div></div></div>
</div></section>
<div class="trust"><div class="wrap tgrid">{TRUST}</div></div></div></div>
<section class="s"><div class="wrap"><p class="eyebrow">Leistungen</p><h2>Hilfe rund um Tür und Schloss in Darmstadt</h2><div class="cards">{svc_cards}</div></div></section>
<section class="s alt"><div class="wrap"><p class="eyebrow">Ablauf</p><h2>So läuft ein Einsatz ab</h2>
<ol class="steps"><li><b>Anrufen:</b> Schildern Sie kurz die Lage und nennen Sie Ihren Standort.</li>
<li><b>Festpreis hören:</b> Sie erfahren Preis und Anfahrtszeit, bevor Sie zusagen.</li>
<li><b>Öffnung:</b> Wir öffnen möglichst ohne Schaden an Tür und Schloss.</li>
<li><b>Rechnung:</b> Sie bezahlen den vereinbarten Preis und erhalten eine ordentliche Rechnung.</li></ol></div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Einsatzgebiet</p><h2>Mobil in Darmstadt &amp; Umgebung</h2>
<p class="muted">Schlüsseldienst in allen Darmstädter Stadtteilen und im Umland: {E(", ".join(NEARBY))}. Unser Notdienst ist rund um die Uhr erreichbar. Die Anfahrtszeit nennen wir Ihnen am Telefon.</p>
<div class="panel"><h3>{ICON_PIN}<span>Darmstadt</span></h3>
<p class="chips">{"".join(f'<a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS)}</p>
<p class="chips">{"".join(tlink(n) for n in NEARBY)}</p>
<p class="muted">Alle Orte im Überblick: <a href="/einsatzgebiet/">Einsatzgebiet</a></p></div></div></section>
<section class="s alt"><div class="wrap"><p class="eyebrow">Bewertungen</p><h2>Das sagen unsere Kunden</h2><div class="revs">{REV_HTML}</div></div></section>
<section class="s"><div class="wrap who"><p class="eyebrow">Transparenz</p><h2>Wer wir sind</h2>
<div class="who-t"><p class="muted">Sie finden uns in Darmstadt in der {E(CFG['dar_address'])}. Wir sind ein Familienbetrieb seit 1995 und gehören zur <a href="{CFG['hq_url']}">{E(CFG['company'])}</a> mit Hauptsitz in {E(CFG['hq_city'])}. Wir arbeiten auch für die Polizei und Behörden. Die meisten Einsätze fahren wir mobil zu Ihnen. Wie und wann wir bei Ihnen sind, erfahren Sie am Telefon, bevor Sie den Auftrag erteilen. Wenn Sie vorbeikommen möchten, bitten wir um eine kurze Terminabsprache.</p></div><div class="vis who-v"><div class="art photo"><picture><source type="image/webp" srcset="/team-640.webp 640w, /team-1000.webp 1000w" sizes="(max-width:900px) calc(100vw - 80px), 480px"><img src="/team.jpg" alt="Das Team von ABA Schlüsseldienst" width="1000" height="655" loading="lazy" decoding="async"></picture></div></div></div></section>
<section class="s alt"><div class="wrap"><p class="eyebrow">FAQ</p><h2>Häufige Fragen</h2>{faq_html(FAQ)}
<div class="cta"><h3>Ausgesperrt? Jetzt Festpreis erfragen.</h3><p class="muted">Wir sind rund um die Uhr für Sie da.</p><p>{tel_btn("btn big")}</p></div></div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Soforthilfe</p><h2>Häufige Notfälle in Darmstadt</h2><p class="plinks">{"".join(f'<a href="/{q["slug"]}/">{E(q["crumb"])}</a>' for q in LANDS)}</p></div></section>
""" + footer()
add("/", home, "1.0")

def slong_html(secs):
    out = ""
    for h, parts in secs:
        out += f"<h2>{E(h)}</h2>"
        for p in parts:
            if isinstance(p, list):
                out += '<ul class="ticks">' + "".join(f"<li>{E(i)}</li>" for i in p) + "</ul>"
            else:
                out += f"<p>{E(p)}</p>"
    return out

# ---------- Leistungsseiten ----------
for slug, name, short, paras, bullets in SERVICES:
    ex = EXTRA.get(slug, {})
    related = [p for p in POSTS if p["svc"] == slug]
    rel = ""
    if related:
        rel = "<h2>Mehr zum Thema</h2><ul>" + "".join(f'<li><a href="/ratgeber/{p["slug"]}/">{E(p["title"])}</a></li>' for p in related) + "</ul>"
    _ll = [q for q in LANDS if q["svc"] == slug]
    if _ll:
        rel = "<h2>Soforthilfe in Darmstadt</h2><ul>" + "".join(f'<li><a href="/{q["slug"]}/">{E(q["h1"])}</a></li>' for q in _ll) + "</ul>" + rel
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
    title, sdesc = SVC_META[slug]
    kw = KW[slug]
    place_links = "".join(f'<a href="/schluesseldienst-{d[0]}/">{E(kw)} {E(d[1])}</a>' for d in DISTRICTS) + "".join(f'<a href="/schluesseldienst-{TOWN_SLUG[n]}/">{E(kw)} {E(n)}</a>' for n in AREAS_ALL)
    body = head(title, sdesc, f"/{slug}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › {E(name)}</nav>
<h1>{E(name)} in <span class="acc">Darmstadt</span> – Festpreis vorab</h1><p class="lead">{E(short)}</p><p>{tel_btn("btn big")}</p>
{"".join(f"<p>{E(p)}</p>" for p in paras)}
<h2>Das gehört dazu</h2><ul class="ticks">{"".join(f"<li>{E(b)}</li>" for b in bullets)}</ul>
{when}{dar}
{slong_html(SLONG.get(slug, []))}
<div class="cta-box"><b>Jetzt Klarheit statt Warten</b><p>Ein Anruf genügt: Sie erfahren Preis und Ankunftszeit, bevor wir losfahren. Anfahrt 19,-&nbsp;€, zerstörungsfrei wo möglich.</p>{tel_btn("btn big")}</div>
<h2>So läuft es ab</h2><ol class="steps"><li>Sie rufen an und schildern die Lage.</li><li>Sie erfahren den Festpreis und die Anfahrtszeit.</li><li>Wir erledigen die Arbeit möglichst ohne Schaden.</li><li>Sie erhalten eine ordentliche Rechnung.</li></ol>
{faq_block}
<h2>{E(name)} in Ihrem Stadtteil und Ihrer Gemeinde</h2><p>{E(name)} bieten wir in ganz Darmstadt und im Umland an. Wählen Sie Ihren Ort und sehen Sie, wie wir dort helfen:</p><p class="plinks">{place_links}</p>
{rel}<h2>Weitere Leistungen</h2><ul>{others}</ul></main>""" + footer()
    add(f"/{slug}/", body, "0.9")

# ---------- Ortsseiten ----------
from districts_content import D as DC
from districts_extra import X as DX
for slug, name, area, intro in DISTRICTS:
    c = DC[slug]
    didx = [d_[0] for d_ in DISTRICTS].index(slug)
    title, desc = place_meta(name + " Darmstadt" if name != "Darmstadt-Mitte" else name, didx)
    svc = "".join(f'<li><a href="/{s_[0]}/">{E(KW[s_[0]])} in {E(name)}</a></li>' for s_ in SERVICES)
    svc = "".join(f'<li><a href="/{q["slug"]}/">{E(q["crumb"])} in {E(name)}</a></li>' for q in LANDS) + svc
    ratg = "".join(f'<li><a href="/ratgeber/{p_["slug"]}/">{E(p_["title"])}</a></li>' for p_ in POSTS[didx % 10::10][:1] + POSTS[(didx + 3) % len(POSTS)::7][:2])
    others = "".join(f'<a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS if d[0] != slug)
    secs = "".join(f"<h2>{E(h)}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps) for h, ps in c["sections"])
    dx = DX[slug]
    dfaq = list(c["faq"]) + [dx["faq"]]
    svc_schema = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "serviceType": "Schlüsselnotdienst", "name": f"Schlüsseldienst {name}", "provider": {"@type": "Locksmith", "name": CFG["company"], "telephone": CFG["phone_tel"]}, "areaServed": {"@type": "Place", "name": f"{name}, Darmstadt"}}, ensure_ascii=False) + '</script>'
    schema = locksmith_schema() + svc_schema + faq_schema(dfaq)
    dfacts = f'<li><b>Lage:</b> {E(dx["lage"])}</li><li><b>Anbindung:</b> {E(dx["anb"])}</li><li><b>Wohnstruktur:</b> {E(dx["wohn"])}</li><li><b>Notdienst:</b> 24 Stunden an 365 Tagen, Festpreis vorab am Telefon</li>'
    body = head(title, desc, f"/schluesseldienst-{slug}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/einsatzgebiet/">Einsatzgebiet</a> › {E(name)}</nav>
<h1>Schlüsseldienst <span class="acc">{E(name)}</span> – Notdienst 24h</h1><p class="lead">{E(c["lead"])}</p><p>{tel_btn("btn big")}</p>
{"".join(f"<p>{E(p)}</p>" for p in c["intro"])}
{secs}
<h2>Schlüsseldienst {E(name)}: Orts&shy;daten</h2><ul>{dfacts}</ul>
<h2>Was in {E(name)} typisch ist</h2>{"".join(f"<p>{E(p)}</p>" for p in dx["p"])}
<h2>So läuft Ihr Einsatz in {E(name)}</h2>
<ol class="steps"><li>Sie rufen an und sagen, wo Sie sind und welche Tür betroffen ist.</li><li>Wir nennen Ihnen den Festpreis und die Anfahrtszeit. Sie entscheiden in Ruhe.</li><li>Wir prüfen kurz Ihre Berechtigung und öffnen möglichst ohne Schaden.</li><li>Sie erhalten eine ordentliche Rechnung und bezahlen erst nach erledigter Arbeit.</li></ol>
<h2>Ihre Sicherheit steht im Vordergrund</h2>
<p>Seriös erkennen Sie uns daran, dass wir den Preis vorher nennen, uns Ihre Berechtigung zeigen lassen und Änderungen nur mit Ihrer ausdrücklichen Zustimmung vornehmen. Unseren Standort in Darmstadt finden Sie in der {E(CFG["dar_address"])}. Hintergründe lesen Sie im Ratgeber <a href="/ratgeber/schluesseldienst-kosten-darmstadt-abzocke-erkennen/">Kosten und Abzocke erkennen</a>.</p>
<h2>Leistungen in {E(name)}</h2><ul>{svc}</ul>
<h2>Ratgeber für {E(name)}</h2><ul>{ratg}</ul>
<h2>Häufige Fragen zu {E(name)}</h2>{faq_html(dfaq)}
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
    tc = TOWNS_C[slug]
    faqs.insert(0, tc["faq"])
    faqs.append((f"Welche Postleitzahl hat {name} und welche Orte gehören dazu?", f"{name} hat die Postleitzahl {tc['plz']} und liegt im Landkreis {tc['kreis']}. " + (f"Zum Einsatzgebiet gehören: {tc['teile']}." if tc["teile"] else "Die Gemeinde besteht aus einem einzigen Ort.")))
    title, desc = place_meta(name, idx + len(DISTRICTS))
    near = [AREAS_ALL[(idx + k) % len(AREAS_ALL)] for k in range(1, 9)]
    svc = "".join(f'<li><a href="/{s_[0]}/">{E(KW[s_[0]])} in {E(name)}</a></li>' for s_ in SERVICES)
    svc = "".join(f'<li><a href="/{q["slug"]}/">{E(q["crumb"])} in {E(name)}</a></li>' for q in LANDS) + svc
    ratg = "".join(f'<li><a href="/ratgeber/{p_["slug"]}/">{E(p_["title"])}</a></li>' for p_ in [POSTS[(idx * 3 + k) % len(POSTS)] for k in range(3)])
    svc_schema = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "serviceType": "Schlüsselnotdienst", "name": f"Schlüsseldienst {name}", "provider": {"@type": "Locksmith", "name": CFG["company"], "telephone": CFG["phone_tel"]}, "areaServed": {"@type": "City", "name": name}}, ensure_ascii=False) + '</script>'
    schema = locksmith_schema() + svc_schema + faq_schema(faqs)
    facts = f'<li><b>Postleitzahl:</b> {E(tc["plz"])}</li><li><b>Landkreis:</b> {E(tc["kreis"])}</li>' + (f'<li><b>Ortsteile und Stadtteile:</b> {E(tc["teile"])}</li>' if tc["teile"] else '<li><b>Ortsteile:</b> keine, die Gemeinde besteht aus einem Ort</li>') + f'<li><b>Anbindung:</b> {E(tc["anb"])}</li><li><b>Notdienst:</b> 24 Stunden an 365 Tagen, Festpreis vorab am Telefon</li>'
    body = head(title, desc, f"/schluesseldienst-{slug}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/einsatzgebiet/">Einsatzgebiet</a> › {E(name)}</nav>
<h1>Schlüsseldienst <span class="acc">{E(name)}</span> – Notdienst 24h</h1><p class="lead">{E(lead)}</p><p>{tel_btn("btn big")}</p>
{"".join(f"<p>{E(p)}</p>" for p in paras)}
<h2>Schlüsseldienst {E(name)}: Orts&shy;daten und Einsatzgebiet</h2><ul>{facts}</ul>
<h2>Was in {E(name)} typisch ist</h2>{"".join(f"<p>{E(p)}</p>" for p in tc["p"])}
<h2>Einbruchschutz und Alltag in {E(name)}</h2>{"".join(f"<p>{E(p)}</p>" for p in TOWNS_D[slug])}
<h2>So läuft Ihr Einsatz in {E(name)}</h2>
<ol class="steps"><li>Sie rufen an und sagen, wo Sie sind und welche Tür betroffen ist.</li><li>Wir nennen Ihnen den Festpreis und eine ehrliche Anfahrtszeit. Sie entscheiden in Ruhe.</li><li>Wir prüfen kurz Ihre Berechtigung und öffnen möglichst ohne Schaden.</li><li>Sie erhalten eine ordentliche Rechnung und bezahlen erst nach erledigter Arbeit.</li></ol>
<h2>Seriös und transparent</h2>
<p>Wir kommen mobil aus Darmstadt (Standort: {E(CFG["dar_address"])}) zu Ihnen nach {E(name)}. Woran Sie einen fairen Schlüsseldienst erkennen, lesen Sie im Ratgeber <a href="/ratgeber/schluesseldienst-kosten-darmstadt-abzocke-erkennen/">Kosten und Abzocke erkennen</a>. Alle Einsätze in Darmstadt selbst finden Sie unter <a href="/einsatzgebiet/">Einsatzgebiet</a>.</p>
<h2>Leistungen in {E(name)}</h2><ul>{svc}</ul>
<h2>Ratgeber für {E(name)}</h2><ul>{ratg}</ul>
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
<p>Nicht dabei? Rufen Sie uns an, wir klären am Telefon, ob und wann wir bei Ihnen sein können.</p><p>{tel_btn("btn big")}</p></main>""" + footer()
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
body = head("Ratgeber Schlüsseldienst Darmstadt | Tipps & Einbruchschutz",
            "Ratgeber vom Schlüsseldienst für Darmstadt: Tipps zu Türöffnung, Schlosswechsel, Einbruchschutz, Autoschlüssel, Kosten und was die Polizei empfiehlt.", "/ratgeber/", locksmith_schema()) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › Ratgeber</nav>
<h1>Ratgeber Schlüsseldienst <span class="acc">Darmstadt</span></h1><p class="lead">Praktische Tipps für Darmstadt und Umgebung.</p><ul class="posts">{items}</ul></main>""" + footer()
add("/ratgeber/", body, "0.8")

for p in POSTS:
    svc = next(x for x in SERVICES if x[0] == p["svc"])
    others = [q for q in POSTS if q["slug"] != p["slug"]]
    more = "".join(f'<li><a href="/ratgeber/{q["slug"]}/">{E(q["title"])}</a></li>' for q in others[:6])
    dist = "".join(f'<a href="/schluesseldienst-{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS)
    schema = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
        "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "de",
        "about": {"@type": "City", "name": "Darmstadt"},
        "author": {"@type": "Organization", "name": CFG["company"]},
        "publisher": {"@type": "Organization", "name": CFG["company"]},
        "mainEntityOfPage": f"{DOMAIN}/ratgeber/{p['slug']}/"}, ensure_ascii=False) + "</script>"
    body = head(seo_title(p["title"]), fit_desc(p["desc"]), f"/ratgeber/{p['slug']}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/ratgeber/">Ratgeber</a></nav>
<h1>{E(p["title"])}</h1>{render_body(p["body"])}{render_body(DEEPEN.get(p["slug"], []))}{render_body(MORE.get(p["slug"], []))}
<div class="cta"><b>Brauchen Sie Hilfe in Darmstadt?</b><br>{"".join(f'<a href="/{q["slug"]}/">{E(q["crumb"])}</a> · ' for q in [q for q in LANDS if q["svc"] == p["svc"]][:3])}Mehr zu <a href="/{svc[0]}/">{E(svc[1])}</a> in Darmstadt. Festpreis vorab am Telefon.<br><br>{tel_btn("btn")}</div>
<h2>Einsatzorte in Darmstadt</h2><p class="chips">{dist}</p>
<h2>Weitere Artikel</h2><ul>{more}</ul></main>""" + footer()
    add(f"/ratgeber/{p['slug']}/", body, "0.7")


# ---------- Landingpages (Suchanfragen mit Handlungsabsicht) ----------
def _ld_page(d):
    secs = ""
    for h, ps in d["sections"]:
        secs += f"<h2>{E(h)}</h2>"
        for p in ps:
            secs += ("<ul>" + "".join(f"<li>{E(x)}</li>" for x in p) + "</ul>") if isinstance(p, list) else f"<p>{E(p)}</p>"
    dist = "".join(f'<a href="/schluesseldienst-{x[0]}/">{E(d["crumb"])} {E(x[1])}</a>' for x in DISTRICTS)
    svc = next(x for x in SERVICES if x[0] == d["svc"])
    sib = [q for q in LANDS if q["slug"] != d["slug"]]
    sib = [q for q in sib if q["svc"] == d["svc"]] + [q for q in sib if q["svc"] != d["svc"]]
    rg = [p for p in POSTS if p["svc"] == d["svc"]][:2]
    more = f'<li><a href="/{svc[0]}/">{E(svc[1])} in Darmstadt</a></li>'
    more += "".join(f'<li><a href="/{q["slug"]}/">{E(q["h1"])}</a></li>' for q in sib[:3])
    more += "".join(f'<li><a href="/ratgeber/{p["slug"]}/">{E(p["title"])}</a></li>' for p in rg)
    more += '<li><a href="/ratgeber/schluesseldienst-kosten-darmstadt-abzocke-erkennen/">Schlüsseldienst-Kosten: Abzocke erkennen</a></li>'
    svc_schema = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": d["h1"], "serviceType": svc[1],
        "description": d["desc"], "areaServed": {"@type": "City", "name": "Darmstadt"},
        "provider": {"@type": "Locksmith", "name": CFG["brand"], "telephone": TEL, "url": DOMAIN + "/"}}, ensure_ascii=False) + "</script>"
    schema = locksmith_schema() + svc_schema + faq_schema(d["faq"])
    return head(d["title"], d["desc"], f"/{d['slug']}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/{svc[0]}/">{E(svc[1])}</a> › {E(d["crumb"])}</nav>
<h1>{E(d["h1"])}</h1><p class="lead">{E(d["lead"])}</p><p>{tel_btn("btn big")}</p>
{secs}
<div class="cta-box"><b>Jetzt anrufen, Festpreis hören</b><p>Sie erfahren Preis und Ankunftszeit, bevor wir losfahren. Anfahrt 19,-&nbsp;€, 24 Stunden erreichbar.</p>{tel_btn("btn big")}</div>
<h2>Häufige Fragen</h2>{faq_html(d["faq"])}
<h2>{E(d["crumb"])} in Ihrem Stadtteil</h2><p>Wir sind in ganz Darmstadt mobil im Einsatz. Wählen Sie Ihren Stadtteil:</p><p class="plinks">{dist}</p>
<h2>Mehr zum Thema</h2><ul>{more}</ul></main>""" + footer()
for _d in LANDS:
    add(f"/{_d['slug']}/", _ld_page(_d), "0.95" if _d["slug"] == LD.SLUG else "0.9")

# ---------- Darmstadt-Themenseiten (nur von Leistungsseiten und untereinander verlinkt) ----------
for t in TOPICS:
    svc = next(x for x in SERVICES if x[0] == t["svc"])
    more = "".join(f'<li><a href="/darmstadt/{q["slug"]}/">{E(q["title"])}</a></li>' for q in TOPICS if q["slug"] != t["slug"])
    schema = locksmith_schema() + '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": t["title"], "description": t["desc"],
        "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "de", "about": {"@type": "City", "name": "Darmstadt"},
        "author": {"@type": "Organization", "name": CFG["company"]}, "publisher": {"@type": "Organization", "name": CFG["company"]},
        "mainEntityOfPage": f"{DOMAIN}/darmstadt/{t['slug']}/"}, ensure_ascii=False) + "</script>"
    body = head(seo_title(t["title"]), fit_desc(t["desc"]), f"/darmstadt/{t['slug']}/", schema) + header() + f"""
<main class="wrap article"><nav class="crumb"><a href="/">Start</a> › <a href="/{svc[0]}/">{E(svc[1])}</a></nav>
<h1>{E(t["title"])}</h1>{render_body(t["body"])}{render_body(DEEPEN.get(t["slug"], []))}
<div class="cta"><b>Hilfe in Darmstadt?</b><br>Mehr zu <a href="/{svc[0]}/">{E(svc[1])}</a>. Festpreis vorab am Telefon.<br><br>{tel_btn("btn")}</div>
<h2>Das könnte Sie auch interessieren</h2><ul>{more}</ul></main>""" + footer()
    add(f"/darmstadt/{t['slug']}/", body, "0.7")

# ---------- Impressum / Datenschutz ----------
IMP = f"""
<main class="wrap article"><h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>
<p>ABA Schlüssel u. Sicherheitstechnik Güler GmbH<br>Kelterstr. 1<br>76227 Karlsruhe</p>
<p>Standort Darmstadt:<br>{E(CFG['dar_street'])}, {E(CFG['dar_zip'])} {E(CFG['dar_city'])}</p>
<h2>Vertreten durch</h2>
<p>Selim Güler, Geschäftsführer</p>
<h2>Kontakt</h2>
<p>Telefon: +49 170 8174301<br>E-Mail: info@schluessel-aba.de<br>Web: www.schluessel-aba.de</p>
<h2>Registereintrag</h2>
<p>Eintragung im Handelsregister<br>Registergericht: Mannheim<br>Registernummer: HRB 730581</p>
<h2>Umsatzsteuer-ID</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz:<br>DE 318375213</p>
<h2>Wirtschafts-ID</h2>
<p>34410/00164</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Selim Güler<br>ABA Schlüssel u. Sicherheitstechnik Güler GmbH<br>Kelterstr. 1, 76227 Karlsruhe</p>
<h2>Streitschlichtung</h2>
<p>Wir sind nicht verpflichtet und nicht bereit, an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Haftung für Inhalte</h2>
<p>Als Diensteanbieter sind wir gemäß § 7 Abs. 1 DDG für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 DDG sind wir als Diensteanbieter jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen.</p>
<h2>Haftung für Links</h2>
<p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich.</p>
<h2>Urheberrecht</h2>
<p>Die durch die Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechtes bedürfen der schriftlichen Zustimmung des jeweiligen Autors bzw. Erstellers.</p></main>"""
body = head("Impressum", "Impressum", "/impressum/", noindex=True) + header() + IMP + footer()
add("/impressum/", body, index=False)

from datenschutz_content import DS as _DSC
def _ds_html():
    out = '<main class="wrap article"><h1>Datenschutzerklärung</h1>'
    for h, parts in _DSC:
        out += f"<h2>{E(h)}</h2>"
        for p in parts:
            if isinstance(p, tuple):
                out += f"<h3>{E(p[1])}</h3>"
            elif isinstance(p, list):
                out += "<ul>" + "".join(f"<li>{E(i)}</li>" for i in p) + "</ul>"
            elif p == "@VERANTWORTLICHER":
                out += (f"<p>{E(CFG['company'])}<br>{E(CFG['hq_street'])}<br>{E(CFG['hq_zip'])} {E(CFG['hq_city'])}<br>Deutschland<br>"
                        f"Tel.: {E(PHONE)}<br>E-Mail: {E(CFG['email'])}</p>"
                        f"<p>Standort Darmstadt: {E(CFG['dar_address'])}</p>")
            else:
                out += f"<p>{E(p)}</p>"
    return out + "</main>"
DS = _ds_html()
body = head("Datenschutzerklärung", "Datenschutzerklärung", "/datenschutz/", noindex=True) + header() + DS + footer()
add("/datenschutz/", body, index=False)



# ---------- Seitenübersicht (HTML-Sitemap) ----------
def _h1(path):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", pages[path], re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else path
def _grp(title, paths):
    return f"<h2>{E(title)}</h2><ul>" + "".join(f'<li><a href="{p}">{_h1(p)}</a></li>' for p in paths) + "</ul>"
_idx = [p for p, _ in sitemap]
_svc = [f"/{x[0]}/" for x in SERVICES]
_lnd = [f"/{q['slug']}/" for q in LANDS]
_ort = [p for p in _idx if p.startswith("/schluesseldienst-")]
_rat = [p for p in _idx if p.startswith("/ratgeber/") and p != "/ratgeber/"]
_top = [p for p in _idx if p.startswith("/darmstadt/")]
_map = (_grp("Leistungen", _svc) + _grp("Soforthilfe", _lnd) + _grp("Einsatzgebiete", ["/einsatzgebiet/"] + _ort)
        + _grp("Ratgeber", ["/ratgeber/"] + _rat) + (_grp("Darmstadt", _top) if _top else "") + _grp("Kontakt", ["/kontakt/"]))
add("/seitenuebersicht/", head("Seitenübersicht | ABA Schlüsseldienst Darmstadt", "Alle Seiten im Überblick: Leistungen, Soforthilfe, Einsatzgebiete in Darmstadt und Umgebung sowie alle Ratgeber-Artikel des ABA Schlüsseldienstes.", "/seitenuebersicht/") + header() +
    f'<main class="wrap article"><h1>Seitenübersicht</h1><p class="lead">Alle Seiten des ABA Schlüsseldienstes für Darmstadt auf einen Blick.</p>{_map}</main>' + footer(), "0.4")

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

open(os.path.join(OUT, "style.css"), "w", encoding="utf-8").write(CSS_MIN)
for _f in ("logo.png", "favicon.ico", "favicon-32.png", "favicon-192.png", "apple-touch-icon.png"):
    shutil.copy(os.path.join(ROOT, "assets", _f), os.path.join(OUT, _f))
shutil.copy(os.path.join(ROOT, "assets", "og.png"), os.path.join(OUT, "og.png"))
open(os.path.join(OUT, "abaindexnow7f3k29x1q8.txt"), "w").write("abaindexnow7f3k29x1q8")
# Google Search Console: Bestaetigungsdatei (URL-Praefix-Property)
open(os.path.join(OUT, "googlef5d02153b86b20cd.html"), "w").write("google-site-verification: googlef5d02153b86b20cd.html")
shutil.copy(os.path.join(ROOT, "assets", "hero-team.jpg"), os.path.join(OUT, "hero-team.jpg"))
shutil.copy(os.path.join(ROOT, "assets", "team.jpg"), os.path.join(OUT, "team.jpg"))
for _f in ("hero-480.webp", "hero-720.webp", "team-640.webp", "team-1000.webp", "logo-92.png"):
    shutil.copy(os.path.join(ROOT, "assets", _f), os.path.join(OUT, _f))
_llms = f"""# ABA Schlüsseldienst Darmstadt

> Schlüsselnotdienst und Sicherheitstechnik für Darmstadt und Umgebung (ABA Schlüssel- & Sicherheitstechnik Güler GmbH). 24 Stunden erreichbar. Festpreis vorab am Telefon, Anfahrt in Darmstadt 19,- Euro. Telefon: {TEL}.

## Leistungen
""" + "".join(f"- [{x[1]}]({DOMAIN}/{x[0]}/)\n" for x in SERVICES) + """
## Soforthilfe
""" + "".join(f"- [{q['h1']}]({DOMAIN}/{q['slug']}/)\n" for q in LANDS) + f"""
## Weitere Informationen
- [Einsatzgebiete]({DOMAIN}/einsatzgebiet/)
- [Ratgeber]({DOMAIN}/ratgeber/)
- [Kontakt]({DOMAIN}/kontakt/)
- [Seitenübersicht]({DOMAIN}/seitenuebersicht/)
"""
open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(_llms)
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p, pr in sitemap:
    sm += f"<url><loc>{DOMAIN}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm + "</urlset>\n")
print(f"{len(pages)} Seiten, {len(sitemap)} in der Sitemap -> {OUT}")
