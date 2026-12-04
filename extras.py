# Zusätzliche Leistungsseiten und Ausbau-Inhalte (when / darmstadt / faq je Slug)
NEW_SERVICES = [
    ("schluesselnotdienst-24h", "Schlüsselnotdienst 24h", "Rund um die Uhr erreichbar: nachts, am Wochenende und an Feiertagen im Raum Darmstadt.",
     ["Ausgesperrt wird man selten zu Bürozeiten. Unser Notdienst ist deshalb 24 Stunden an 365 Tagen erreichbar, auch nachts, am Wochenende und an Feiertagen.",
      "Am Telefon klären wir kurz Ihre Lage und nennen Ihnen den Festpreis inklusive Anfahrt und möglicher Zuschläge. Erst wenn Sie zusagen, kommen wir los.",
      "Wir kommen mobil zu Ihnen. Unser Standort in Darmstadt ist die Karlstraße 47, 64283 Darmstadt. Die Anfahrtszeit nennen wir Ihnen ehrlich vorab."],
     ["Nachts und am Wochenende erreichbar", "Festpreis vorab", "Schonende Öffnung", "Rechnung nach dem Einsatz"]),
    ("abgebrochener-schluessel", "Abgebrochener Schlüssel im Schloss", "Schlüssel abgebrochen und Rest steckt im Zylinder? Wir entfernen ihn und öffnen die Tür.",
     ["Ein abgebrochener Schlüssel steckt oft noch teilweise im Zylinder und blockiert ihn. Versuchen Sie nicht, ihn mit Zange oder Draht herauszuziehen, sonst schieben Sie ihn tiefer hinein.",
      "Wir entfernen den Schlüsselrest mit Spezialwerkzeug. Danach prüfen wir, ob der Zylinder weiter funktioniert, und öffnen die Tür. Ist der Zylinder beschädigt, besprechen wir den Tausch vorab mit Ihnen."],
     ["Schlüsselrest entfernen", "Tür öffnen", "Zylinder prüfen und bei Bedarf tauschen", "Ersatzschlüssel anfertigen"]),
    ("schluessel-nachmachen", "Schlüssel nachmachen und anfertigen", "Zweitschlüssel, Ersatzschlüssel und Nachbestellung für Haus, Wohnung und Schließanlage.",
     ["Ein Zweitschlüssel an einem sicheren Ort erspart viel Ärger. Wir fertigen Schlüssel für gängige Zylinder an.",
      "Schlüssel von Schließanlagen und Sicherheitsschlüssel mit Kartennummer dürfen nur mit Berechtigung nachgefertigt werden. Dafür brauchen wir die Sicherungskarte oder die Freigabe der Hausverwaltung."],
     ["Zweitschlüssel", "Ersatz bei Verlust", "Sicherheitsschlüssel mit Berechtigung", "Schlüssel für Schließanlagen nach Freigabe"]),
]

EXTRA = {
 "tueroeffnung": dict(
  when=["Die Tür ist zugefallen und der Schlüssel liegt in der Wohnung.", "Der Schlüssel ist verloren oder abgebrochen.", "Das Schloss klemmt und der Schlüssel dreht nicht mehr.", "Die Tür ist abgeschlossen und niemand mit Zweitschlüssel ist erreichbar."],
  darmstadt="In Darmstadt öffnen wir Wohnungstüren, Haustüren, Kellertüren und Garagentüren, vom Altbau in Bessungen bis zum Neubau in Kranichstein. Bei älteren Türen geht es oft ohne Schaden, bei Sicherheitszylindern entscheidet die Bauart.",
  faq=[("Wie läuft eine Türöffnung ab?", "Sie schildern am Telefon die Lage, wir nennen den Festpreis. Vor Ort prüfen wir die Tür und öffnen möglichst zerstörungsfrei."),
       ("Muss das Schloss getauscht werden?", "Nicht automatisch. Bei einer zugefallenen Tür meist nicht. Ist ein Tausch nötig, sagen wir es Ihnen vorher."),
       ("Was muss ich bereithalten?", "Ihren Standort, einen Ausweis oder Nachweis, dass die Wohnung Ihnen gehört oder Sie dort wohnen, und die Info, ob die Tür nur zugefallen oder abgeschlossen ist.")]),
 "schlosswechsel": dict(
  when=["Ein Schlüssel ist verloren oder gestohlen worden.", "Sie sind neu eingezogen oder ein Mieter ist ausgezogen.", "Nach einem Einbruchversuch.", "Der Zylinder klemmt oder ist verschlissen."],
  darmstadt="In Darmstadt wechseln viele Menschen wegen Studium und Beruf die Wohnung. Ein neuer Zylinder beim Einzug stellt sicher, dass niemand außer Ihnen einen passenden Schlüssel hat. Bei Mietwohnungen stimmen Sie den Tausch kurz mit dem Vermieter ab.",
  faq=[("Wie lange dauert ein Zylindertausch?", "In der Regel nur wenige Minuten, sobald die Länge ausgemessen ist."),
       ("Welcher Zylinder ist der richtige?", "Das hängt von Tür und Sicherheitsbedarf ab. Wir beraten Sie vor Ort und empfehlen Zylinder mit Bohr- und Ziehschutz."),
       ("Wer zahlt den Tausch bei Mietwohnungen?", "Das hängt vom Einzelfall und vom Mietvertrag ab. Klären Sie das mit dem Vermieter. Wir stellen Ihnen eine ordentliche Rechnung aus.")]),
 "autoschluessel-notoeffnung": dict(
  when=["Der Schlüssel liegt im abgeschlossenen Auto.", "Der Autoschlüssel ist verloren.", "Die Batterie der Funkfernbedienung ist leer und das Auto lässt sich nicht öffnen.", "Sie brauchen einen Zweit- oder Ersatzschlüssel."],
  darmstadt="In Darmstadt beginnen viele Einsätze in der Innenstadt, in Parkhäusern oder auf Pendlerparkplätzen. Nennen Sie am Telefon den genauen Standort, zum Beispiel Parkhaus und Ebene, damit wir Sie schneller finden.",
  faq=[("Wird mein Auto beim Öffnen beschädigt?", "Wir arbeiten mit Spezialwerkzeug und möglichst ohne Schäden an Lack und Dichtungen."),
       ("Können Sie jeden Autoschlüssel ersetzen?", "Das hängt von Marke, Modell und Schlüsselart ab. Am Telefon klären wir kurz, ob es vor Ort möglich ist."),
       ("Was brauche ich dafür?", "Fahrzeugmarke, Modell, Baujahr und einen Nachweis, dass das Fahrzeug Ihnen gehört.")]),
 "tresoroeffnung": dict(
  when=["Die Zahlenkombination ist vergessen.", "Der Schlüssel ist verloren.", "Die Mechanik oder Elektronik klemmt.", "Sie haben einen Tresor übernommen und kennen die Öffnung nicht."],
  darmstadt="Wir beraten in Darmstadt Privatpersonen ebenso wie Praxen und Büros zu Tresoren, Schutzklassen und der passenden Platzierung.",
  faq=[("Lässt sich ein Tresor zerstörungsfrei öffnen?", "Oft ja, es hängt von Tresor und Schloss ab. Wir prüfen das vorab im Gespräch."),
       ("Worauf achte ich beim Tresorkauf?", "Auf Schutzklasse, Feuerschutz und Verankerung. Ein verankerter Tresor ist deutlich sicherer als ein loser.")]),
 "einbruchschutz": dict(
  when=["Sie sind neu eingezogen und möchten die Tür sichern.", "Es gab einen Einbruch in der Nachbarschaft.", "Sie haben wertvolle Dinge zu Hause.", "Sie möchten die Tür nachrüsten, ohne sie auszutauschen."],
  darmstadt="In Darmstädter Altbauvierteln wie Bessungen oder Martinsviertel sind Türen und Rahmen oft älter. Wir prüfen, ob Tür und Zarge eine Nachrüstung tragen, denn jede Sicherung ist nur so stark wie ihre Befestigung.",
  faq=[("Was bringt ein Zusatzschloss?", "Es sichert die Tür an einer zweiten Stelle und erhöht den Widerstand gegen Aufhebeln deutlich."),
       ("Darf ich in der Mietwohnung nachrüsten?", "Sprechen Sie das vorher mit dem Vermieter ab. Oft gibt es rückbaubare Lösungen."),
       ("Ist die Beratung kostenlos?", "Die Beratung ist unverbindlich. Ein genaues Angebot nennen wir nach Sichtung der Tür.")]),
 "schliessanlagen": dict(
  when=["Mehrfamilienhaus mit vielen Türen und Schlüsseln.", "Praxis oder Büro mit unterschiedlichen Berechtigungen.", "Bestehende Anlage soll erweitert werden.", "Schlüsselverlust in einer Anlage."],
  darmstadt="Für Hausverwaltungen und Gewerbe im Raum Darmstadt planen und erweitern wir Schließanlagen und beraten zu Schlüsselverwaltung und Dokumentation.",
  faq=[("Was ist eine Schließanlage?", "Ein System, bei dem ein Schlüssel mehrere Türen öffnet, aber nur die berechtigten."),
       ("Kann ich eine Anlage später erweitern?", "In der Regel ja, wenn sie sauber dokumentiert ist.")]),
 "schluesselnotdienst-24h": dict(
  when=["Nachts ausgesperrt.", "Wochenende oder Feiertag und niemand mit Zweitschlüssel erreichbar.", "Schlüssel verloren und Sie kommen nicht in die Wohnung.", "Zugefallene Tür mit Kindern oder Haustieren in der Wohnung."],
  darmstadt="Wir sind im gesamten Darmstädter Stadtgebiet und im Umland im Einsatz. Die Anfahrtszeit nennen wir Ihnen am Telefon, abhängig von Tageszeit und Auslastung.",
  faq=[("Gibt es Zuschläge nachts oder am Wochenende?", "Das kann sein. Wir nennen Ihnen den Gesamtpreis vorab, damit Sie keine Überraschung erleben."),
       ("Wie schnell sind Sie da?", "Das hängt von Ihrem Standort und der Auslastung ab. Die Anfahrtszeit nennen wir ehrlich am Telefon."),
       ("Wo finde ich Sie in Darmstadt?", "In der Karlstraße 47, 64283 Darmstadt. Die meisten Einsätze fahren wir mobil zu Ihnen. Für einen Besuch bitte vorher telefonisch einen Termin vereinbaren.")]),
 "abgebrochener-schluessel": dict(
  when=["Der Schlüssel ist beim Drehen abgebrochen.", "Ein Teil des Schlüssels steckt noch im Zylinder.", "Der Schlüssel hat sich verbogen und lässt sich nicht mehr drehen.", "Sie haben schon versucht, den Rest herauszuziehen."],
  darmstadt="In Darmstadt entfernen wir abgebrochene Schlüssel an Wohnungs-, Haus- und Kellertüren, auch in Mehrfamilienhäusern.",
  faq=[("Kann der Zylinder erhalten bleiben?", "Oft ja, wenn der Schlüsselrest sauber entfernt wird. Ist der Zylinder beschädigt, besprechen wir den Tausch."),
       ("Was sollte ich nicht tun?", "Nicht mit Zange oder Draht stochern, das schiebt den Rest tiefer hinein.")]),
 "schluessel-nachmachen": dict(
  when=["Sie möchten einen Zweitschlüssel für Familie oder Mieter.", "Ein Schlüssel ist verloren.", "Der Schlüssel ist abgenutzt.", "Sie brauchen Schlüssel für ein Büro oder eine Praxis."],
  darmstadt="Für Privatkunden und Gewerbe in Darmstadt fertigen wir Schlüssel an, bei Sicherheitsschlüsseln gegen Nachweis der Berechtigung.",
  faq=[("Kann jeder Schlüssel nachgemacht werden?", "Sicherheitsschlüssel und Schlüssel von Schließanlagen nur mit Berechtigung."),
       ("Was brauche ich dafür?", "Den vorhandenen Schlüssel und bei Sicherheitsschlüsseln die Sicherungskarte oder Freigabe.")]),
}
