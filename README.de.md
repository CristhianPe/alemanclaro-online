<p align="center">
  <img src="alemanclaro-web/assets/alemanclaro-banner.jpg" alt="alemanclaro.online — Klares Deutsch A1–B1" width="100%" />
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>Deutsch</strong> · <a href="README.es.md">Español</a>
</p>

# <img src="alemanclaro-web/assets/icon-mark.png" alt="alemanclaro.online Symbol" width="32" align="center" /> alemanclaro.online

Eine kostenlose, direkte Webplattform ohne Registrierung zum Deutschlernen von Grund auf (**Niveau A1 bis B1**), speziell für Spanischsprachige entwickelt.

**Live-Website:** https://alemanclaro.online

---

## Über dieses Projekt

Dies ist ein persönliches Selbstlernprojekt mit einem doppelten Ziel:

1. **Deutsch klar und praxisnah lernen** — genau die Themen strukturiert aufbereiten, die Spanischsprachigen am meisten Schwierigkeiten bereiten (*der / die / das*, trennbare Verben, *Akkusativ* und *Dativ*, Konjugationen sowie falsche Freunde), kompakt und ohne unnötigen Ballast.
2. **Moderne Webentwicklung lernen und teilen** — Aufbau einer schnellen, barrierearmen Web-Architektur ohne schwere Frameworks, offen für andere Lernende und Entwickler, die den Code studieren, Beispiele prüfen oder Verbesserungen beisteuern möchten.

Ob du selbst lernst, erste Webprojekte umsetzt oder als Muttersprachler bzw. Deutschlehrer Beispielsätze verfeinern möchtest — deine Ideen, Issues und Pull Requests sind herzlich willkommen.

---

## Was die Plattform aktuell bietet

- **Durchgängiges Farbsystem:** Artikel konsequent nach Genus markiert (`der` blau, `die` rot, `das` grün) sowie klare Kennzeichnung der Fälle (`Akkusativ` blau, `Dativ` rot).
- **Modular aufgeteiltes Lernwörterbuch (16.725 Einträge):** bedarfsgerechtes Laden über JSON-Dateien nach Anfangsbuchstaben plus globalem Suchindex (`alemanclaro-web/data/`), inklusive 809 Stufen-Einträgen (A1–C1) und 377 Verben mit vollständiger Konjugation in *Präsens*, *Präteritum* und *Perfekt*.
- **Häufige Verwechslungen (*A vs. B*):** visuelle Mindmaps für Verbgruppen, die im Spanischen oft gleich übersetzt werden (*wissen / kennen / können*, *legen / liegen / stellen / stehen*, *kommen / ankommen / bekommen*, *wohnen / leben / mieten / vermieten*).
- **Verbpräfixe:** anschauliche Übersicht, wie trennbare und untrennbare Vorsilben (`an-`, `auf-`, `aus-`, `ein-`, `mit-`, `um-`, `be-`, `ver-`) die Bedeutung des Stammverbs verändern.
- **Interaktive Lernkarten (Flashcards):** schnelles Üben mit deutscher Sprachausgabe (`de-DE`), Selbsttest-Modus und lokal gespeicherter Wiederholungsliste (`localStorage`) ohne Benutzerkonto.
- **Redaktioneller Hell- / Dunkelmodus:** gut lesbare Typografie (`Newsreader` + `Inter`) und responsives Design für Mobilgeräte und Desktop.

---

## Projektstruktur

```text
alemanclaro-online/
├── alemanclaro-web/          # Statische Website, bereit für Cloudflare Pages
│   ├── index.html            # Hauptstruktur und Metadaten
│   ├── styles.css            # Redaktionelles Design, Dark Mode & Responsive Layout
│   ├── app.js                # Logik für Wörterbuch, Flashcards, Audio & Filter
│   ├── favicon.ico           # Browser-Icon in mehreren Auflösungen
│   ├── _headers              # HTTP-Sicherheits- und Cache-Header für Cloudflare Pages
│   ├── robots.txt            # Basisregeln für Suchmaschinen-Crawler
│   ├── assets/               # Markenidentität (OG-Banner, Icon & PNG-Favicons)
│   └── data/                 # 33 JSON-Dateien (Buchstaben-Shards, Essentials & Suchindex)
├── scripts/                  # Python-Skripte zum Erzeugen & Anreichern der JSON-Daten
│   ├── build_dictionary_shards.py
│   ├── vocab_a2.py
│   ├── vocab_part2.py
│   ├── vocab_enrichments.py
│   └── vocab_verbs_b1.py
├── CONTRIBUTING.md           # Leitfaden für Beiträge
├── README.md                 # Englische Version
├── README.es.md              # Spanische Version
└── LICENSE                   # MIT-Lizenz
```

---

## Lokal testen

Es sind weder Node-Abhängigkeiten noch ein Build-Schritt nötig. Du kannst den Ordner `alemanclaro-web` direkt mit einem beliebigen statischen HTTP-Server starten:

```bash
python -m http.server 8765 -d alemanclaro-web
```

Anschließend `http://localhost:8765` im Browser öffnen.

---

## Wie du helfen kannst

- **Deutsch / Didaktik:** unnatürliche Beispielsätze melden, bessere Alltagssätze für A1–B1 vorschlagen oder hilfreiche Hinweise für Spanischsprachige in Deutschland ergänzen.
- **Frontend / UX:** Barrierefreiheit, mobile Darstellung oder neue Übungsformate verbessern.
- **Ideen & Fehler:** Eröffne ein *Issue* und beschreibe kurz, was du getestet hast und was wir verbessern können.

Eine Schritt-für-Schritt-Anleitung für Beiträge findest du in [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Lizenz

Veröffentlicht unter der [MIT-Lizenz](LICENSE). Der Code darf frei studiert, genutzt und mit entsprechender Quellenangabe angepasst werden.
