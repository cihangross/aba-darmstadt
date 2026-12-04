# Eindeutige Titel und Beschreibungen je Unterseite (Leistung x Ort), plus Ankertexte für die interne Verlinkung.
SVC_META = {
 "tueroeffnung": ("Türöffnung Darmstadt ohne Schaden | Festpreis | ABA",
  "Tür zugefallen oder abgeschlossen? Türöffnung in Darmstadt zerstörungsfrei, Festpreis vorab am Telefon, Anfahrt 19,- €. Familienbetrieb seit 1995."),
 "schlosswechsel": ("Schlosswechsel & Zylindertausch Darmstadt | ABA",
  "Schlosswechsel und Zylindertausch in Darmstadt: Einbruchschutz-Zylinder, schnelle Montage vor Ort, Festpreis vorab. Anfahrt 19,- €, Familienbetrieb seit 1995."),
 "autoschluessel-notoeffnung": ("Autoöffnung Darmstadt | Auto-Notöffnung 24h | ABA",
  "Schlüssel im Auto eingeschlossen? Autoöffnung in Darmstadt ohne Lackschaden, Ersatzschlüssel nach Rücksprache. Festpreis am Telefon, Anfahrt 19,- €, 24h."),
 "tresoroeffnung": ("Tresoröffnung Darmstadt | Tresor öffnen lassen | ABA",
  "Tresor öffnen lassen in Darmstadt: Wir prüfen zuerst die zerstörungsfreie Öffnung. Beratung zum Tresorkauf, Festpreis vorab, Familienbetrieb seit 1995."),
 "einbruchschutz": ("Einbruchschutz Darmstadt | Sicherheitstechnik | ABA",
  "Einbruchschutz in Darmstadt: Zusatzschloss, Panzerriegel, Zylinder mit Zieh- und Bohrschutz. Unverbindliche Beratung vom Familienbetrieb seit 1995."),
 "schliessanlagen": ("Schließanlagen Darmstadt | Planung & Einbau | ABA",
  "Schließanlagen in Darmstadt für Hausverwaltungen, Praxen und Firmen: Planung, Einbau und Erweiterung mit klarer Schlüsselhierarchie. Unverbindlich anfragen."),
 "schluesselnotdienst-24h": ("Schlüsselnotdienst Darmstadt 24h | Festpreis | ABA",
  "Schlüsselnotdienst Darmstadt: 24 Stunden an 365 Tagen erreichbar, auch nachts und am Wochenende. Festpreis vorab, Anfahrt 19,- €, meist in 20 Minuten da."),
 "abgebrochener-schluessel": ("Abgebrochener Schlüssel Darmstadt | Schlüssel entfernen",
  "Schlüssel abgebrochen? Wir entfernen den Rest aus dem Zylinder und öffnen die Tür in Darmstadt, möglichst ohne Schaden. Festpreis vorab, Anfahrt 19,- €."),
 "schluessel-nachmachen": ("Schlüssel nachmachen Darmstadt | Zweitschlüssel | ABA",
  "Schlüssel nachmachen in Darmstadt: Zweitschlüssel und Ersatzschlüssel präzise gefertigt. Beratung, Festpreis vorab, Familienbetrieb seit 1995. Jetzt anfragen."),
}
KW = {  # Kurzform für Ankertexte und Beschreibungen
 "tueroeffnung": "Türöffnung", "schlosswechsel": "Schlosswechsel", "autoschluessel-notoeffnung": "Autoöffnung",
 "tresoroeffnung": "Tresoröffnung", "einbruchschutz": "Einbruchschutz", "schliessanlagen": "Schließanlagen",
 "schluesselnotdienst-24h": "Schlüsselnotdienst", "abgebrochener-schluessel": "Schlüssel entfernen", "schluessel-nachmachen": "Schlüssel nachmachen",
}
_K = list(KW.values())
_T = [
 "Schlüsseldienst {n}: {a} und {b} vom Familienbetrieb seit 1995. Festpreis vorab, Anfahrt 19,- €, Notdienst 24h. Jetzt anrufen.",
 "Ausgesperrt in {n}? {a} ohne Schaden, Festpreis am Telefon, Anfahrt 19,- €. Auch {b}. Familienbetrieb seit 1995, rund um die Uhr.",
 "{n}: Schlüsseldienst mit Festpreis vorab. {a}, {b} und mehr. Mobil aus Darmstadt, 24 Stunden erreichbar, Anfahrt 19,- €.",
 "Notdienst {n}: {a} zerstörungsfrei, {b} fachgerecht. Preis vorab am Telefon, Anfahrt 19,- €. ABA Schlüsseldienst, seit 1995.",
 "Schlüsseldienst {n} gesucht? {a}, {b} und Notöffnung. Seriös mit Festpreis, auch nachts und am Wochenende. Anfahrt 19,- €.",
 "Schnelle Hilfe in {n}: {a}, {b} und Schlüsselnotdienst. Familienbetrieb seit 1995, Festpreis vorab, in der Regel in 20 Minuten da.",
 "{a} in {n} vom Profi: zerstörungsfrei, transparent, mit Festpreis am Telefon. Dazu {b}. Anfahrt 19,- €, Notdienst rund um die Uhr.",
 "Ihr Schlüsseldienst für {n}: {a}, {b}, Notöffnung. Wir arbeiten auch für Polizei und Behörden. Festpreis vorab, Anfahrt 19,- €.",
]
_TT = [
 "Schlüsseldienst {n} | {a} & Notdienst 24h",
 "{a} {n} | Schlüsseldienst ABA 24h",
 "Schlüsselnotdienst {n} | {a} Festpreis",
 "Schlüsseldienst {n} | {a}, Festpreis vorab",
 "{n}: Schlüsseldienst & {a} | ABA",
 "Notdienst {n} | {a} ohne Schaden",
]
def place_meta(name, idx, hook=""):
    """Eindeutige (title, desc) je Ort; Leistungspaar und Vorlage rotieren mit dem Index."""
    a = _K[idx % len(_K)]; b = _K[(idx * 3 + 4) % len(_K)]
    if b == a: b = _K[(idx + 5) % len(_K)]
    d = ""
    for k in range(len(_T)):
        c = _T[(idx + k) % len(_T)].format(n=name, a=a, b=b)
        if 120 <= len(c) <= 158: d = c; break
    if not d:
        d = _T[idx % len(_T)].format(n=name, a=a, b=b)
        while len(d) > 158 and ". " in d: d = d.rsplit(". ", 1)[0] + "."
    if len(d) < 120: d += " Seriös und transparent, ohne versteckte Kosten."
    if hook and len(d) + len(hook) + 1 <= 158: d = f"{d} {hook}"
    t = _TT[idx % len(_TT)].format(n=name, a=a)
    if a == "Schlüsselnotdienst" and "Notdienst" in t.replace("Schlüsselnotdienst", ""): t = f"Schlüsselnotdienst {name} | Festpreis vorab"
    if len(t) > 62: t = f"Schlüsseldienst {name} | Notdienst 24h"
    return t, d

_OVR = {
 "Einbruchschutz: Was die Polizei empfiehlt und was Sie in Darmstadt tun können": "Einbruchschutz: Das empfiehlt die Polizei | Darmstadt",
 "Wann wird eingebrochen? Zahlen, Tageszeiten und was daraus für Sie folgt": "Wann wird eingebrochen? Zahlen & Tageszeiten | ABA",
 "Fenster und Terrassentür sichern: Wo Einbrecher am häufigsten einsteigen": "Fenster & Terrassentür sichern gegen Einbruch | ABA",
 "Einbruchschutz fördern lassen: KfW, Polizei und was Sie beachten müssen": "Einbruchschutz Förderung: KfW & Polizei | Darmstadt",
 "Smart Lock und Smart Home: Wie viel Einbruchschutz steckt wirklich drin?": "Smart Lock & Smart Home: Einbruchschutz im Check",
 "Aufmerksame Nachbarschaft: So schützen Sie sich gemeinsam vor Einbrüchen": "Aufmerksame Nachbarschaft gegen Einbruch | ABA",
 "Mieter und Einbruchschutz: Was Sie selbst tun dürfen und was nicht": "Mieter & Einbruchschutz: Das ist erlaubt | ABA",
}
def seo_title(t):
    if t in _OVR: return _OVR[t]
    return t + " | ABA" if len(t) + 6 <= 62 else t
