# RED TEAM REPORT – V010

Ziel: jede positive Hypothese der Top 5 und der drei Altkandidaten aktiv widerlegen.

## I054 – ETIM/BMEcat-Produktdatenservice
| Positive Hypothese | Gegenargument | Status |
|---|---|---|
| „Lieferanten müssen ETIM+BMEcat liefern, also zahlen sie dafür“ | Viele Lieferanten liefern bereits (Dimplex, ABB, Barthelme laden Dateien hoch). Die Grossen machen es intern. Händler bieten eventuell eigene Datenservices. | **teilweise widerlegt:** Zahlungsbereitschaft nur bei kleinen Lieferanten ohne Datenteam, Anzahl unbekannt |
| „KI macht uns 5× effizienter“ | Das gilt für alle: ITEK hat bereits einen KI-ETIM-Service. Der Preis pro Artikel wird fallen. | **bestätigt als Risiko** |
| „Wiederkehrend durch Pflege“ | Pflegebedarf entsteht nur bei Sortimentsänderungen und neuen ETIM-Versionen. Viele Kunden kaufen einmalig. | **offen:** Retainer-Quote ist die wichtigste Validierungsgrösse |
| „Automatiker-Wissen ist ein Vorteil“ | Für Elektro- und Automationsprodukte ja, für Sanitär und HLK kaum | bestätigt (eingeschränkt) |
| „Exit möglich“ | Reiner Service mit 3–4× EBITDA und hoher Gründerabhängigkeit | **schwach** |
| Ökonomie | Wirtschaftlicher Bruchpunkt bei −11 % Preis (STRESS_TESTS) | **knapp** |

## I239 – MVO-Portal
| Positive Hypothese | Gegenargument | Status |
|---|---|---|
| „Neue Pflicht ab 2027“ | Die digitale Anleitung ist **erlaubt, nicht Pflicht**. Papier bleibt zulässig. | **widerlegt als Zwang**; bleibt eine Option mit Kostenersparnis |
| „Hersteller brauchen ein Portal“ | Laut Volltext (R_J) verlangt Art. 10 Abs. 7 nur Zugangshinweis, druck-/speicherbares Format, ≥10 J. online und Papier auf Verlangen, **keinen Manipulationsschutz**. Ein PDF auf der eigenen Website genügt also, wenn die 10 Jahre organisiert sind. | **grösster Killer, durch E1 verstärkt** |
| „Nur Anleitungen“ | Art. 10 Abs. 8: auch digitale EU-Konformitätserklärungen ≥10 J. online → grösserer Pflichtumfang | leicht positiv |
| „Lock-in 10 Jahre = tiefer Churn“ | Gilt nur, wenn Kunden einem Startup die 10-Jahres-Pflicht anvertrauen. Ohne Escrow/Export kauft niemand. | offen |
| „Enterprise-Anbieter ignorieren KMU“ | Quanos und Co. könnten jederzeit einen KMU-Tarif lancieren | Risiko |
| „Schweiz als Startmarkt“ | Der Schweizer Markt ist für ein CHF-99-Abo zu klein (MARKET_SIZE). Die Schweizer MaschV-Revision ist noch offen. | **bestätigt als Problem** → DACH nötig |
| Ökonomie | robust (wirtschaftlicher Bruchpunkt bei −42 % Preis); Engpass ist allein die Kundenzahl | positiv, aber unbelegt |

## I237 – Boutique-Liegenschaftsverwaltung
| Positive Hypothese | Gegenargument | Status |
|---|---|---|
| „Bezahlter Markt mit hohen Honoraren“ | belegt (4–5 % Mietertrag) | **bestätigt** |
| „Nebenberuflich machbar mit KI“ | Wohnungsabnahmen, Schäden und Handwerker fallen werktags an | **widerlegt** |
| „Kleine STWEG finden keine Verwaltung“ | nur für Deutschland belegt, nicht für die Schweiz | unbelegt |
| „Lücke für KI-Verwaltung“ | Bewy (ZH, KI-first, Venture Kick 04/2026) existiert bereits | **widerlegt als Lücke** |
| „Mandate sind verkäufliche Assets“ | jederzeit kündbar (Art. 404 OR) | **geschwächt** |
| Ökonomie | im Basisfall wirtschaftlich negativ (Gewinn nach Gründerzeit M60 −1'387/Mt) | **negativ** |

## I141 Jobportal / I023 Teilehandel (ausgeschieden in R7)
- I141: Ohne kritische Masse an Inseraten keine Bewerber und umgekehrt. jobs.ch und Indeed dominieren. Der Fachkräftemangel-Index fiel 2025 um 22 %. Ein Gewinnziel von 20k ist bei CHF 25 ARPA nicht erreichbar.
- I023: Lagerkapital wächst mit dem Umsatz (bricht die 5k-Grenze). Fälschungshaftung, Siemens/Rockwell warnen. Line-down-Notfälle verlangen Reaktion am Tag. Radwell (CVC) skaliert global.

## Altkandidaten
- **Building Intelligence (A):** Der Zahler ist schwach, weil die Dokumentation laut suissetec im Installateurpreis enthalten ist. CADMEC setzt den Standard, ShareDoc ist Pflichtplattform. Im Modell gibt es keinen relevanten wiederkehrenden Umsatz. Der wirtschaftliche Bruchpunkt liegt erst bei Preis ×2,5. → **widerlegt als Fundament**. Restchance: „Compliance-Übersetzer“ für GU/Planer.
- **Industrial Data Systems (B):** **besser als A**, in revidierter Form als I054 Favorit für die Validierung.
- **Maintenance Intelligence (C):** gut finanzierte CMMS. Die NIV-Erinnerung läuft über den Netzbetreiber, WP haben keine Wartungspflicht. → **widerlegt als Lücke**.

## Gesamturteil Red Team
Keine positive Kernhypothese eines Kandidaten ist durch Kundenevidenz bestätigt. Die einzigen **belegten** Marktfakten sind:
- Für Produktdaten wird bezahlt (I054).
- Die MVO erlaubt ab 20.01.2027 digitale Anleitungen mit 10-Jahres-Pflicht (I239).
- Für Verwaltung wird gut bezahlt, aber nicht nebenberuflich leistbar (I237).
Der Rest ist Hypothese.
