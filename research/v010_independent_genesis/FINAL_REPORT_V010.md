# EMPIRE GENESIS – FINAL REPORT V010 „Independent Genesis XXL“

Stand: 2026-12-17 · Branch `claude/gifted-tesla-r0swg4` · Commit: siehe Kapitel 11

---
## 1. Executive Summary
**Entscheid: NO QUALIFIED BUSINESS FOUND – mit CONDITIONAL GO FOR MARKET VALIDATION für einen Kandidaten.**

Aus 236 Konzepten (+3 aus der Recherche entstandene) erfüllt **keines** die Qualifikationsschwelle. Diese lautet: belegter Kundenbedarf, belegte Zahlungsbereitschaft, nebenberufliche Machbarkeit, Score ≥ 70 und Evidenz ≥ 3/5. Der beste Kandidat erreicht 62/100 bei Evidenz 2/5. Es gibt null Kundengespräche. Fast alle Quellen sind nur Suchtreffer (E3); erst am Schluss konnten nach Netzwerkfreigabe die Kernrechtsgrundlagen (EU-MVO + Berichtigung, OR) im Volltext geprüft werden (E1, `raw/R_J`). Mehr Desk-Research ändert daran wenig. **Jetzt müssen echte Kunden befragt werden.**

Für die Marktvalidierung (nicht für eine Gründung) empfohlen:
1. **I054 – KI-gestützter ETIM/BMEcat-Produktdatenservice** für kleine Schweizer Elektro-/HLKS-Lieferanten. Es ist die revidierte Form von ChatGPTs Kandidat B „Industrial Data Systems“. *CONDITIONAL GO FOR MARKET VALIDATION.* Bedingungen: Arbeitsverträge geprüft, Test mit 0–500 CHF, GO erst ab ≥ 2 bezahlten Pilotaufträgen.
2. **I239 – Portal für digitale Betriebsanleitungen und Konformitätserklärungen nach EU-Maschinenverordnung 2023/1230** (ab 20.01.2027, Art. 10 Abs. 7/8 im Volltext geprüft). *FURTHER RESEARCH REQUIRED* (nur Interviews, nichts bauen). Die Pflicht ist optional, und „PDF auf der Website“ ist die wahrscheinlichste Alternative.
3. **I237 – Boutique-Liegenschaftsverwaltung**: *PIVOT REQUIRED*. Der bezahlte Markt ist belegt, die Arbeit aber nicht nebenberuflich leistbar, und Bewy besetzt das KI-Modell bereits. Wertvoll als **Lern- und Karrierepfad** zur Immobilienvision, nicht als erstes Unternehmen.

**Vergleich mit den bisherigen Favoriten:** Building Intelligence ist **schlechter** als I054 und I239 (schwacher Zahler, Plattformen besetzt, kaum wiederkehrend). Maintenance Intelligence ist **schlechter** (gesättigt, Kernschmerz bereits gelöst). Industrial Data Systems ist **besser** als A und C und in revidierter Form der Favorit für die Validierung.

**Zu den Zielen:** Kein Modell ersetzt im Basisszenario innert 5 Jahren nebenberuflich zwei Vollzeitlöhne. Gewinne von CHF 100k–250k pro Monat setzen Hunderte bis Tausende Kunden und 25–65 Mitarbeitende voraus (Skalierungstabelle). Das ist **kein realistisches Planungsziel**, sondern ein Extremszenario. Ein neunstelliges Vermögen ist nach dieser Analyse über das erste Unternehmen allein nicht plausibel. Plausibel ist es höchstens über Jahrzehnte, mehrere Unternehmen, Immobilien mit Fremdkapital und Glück. Diese Ehrlichkeit war Auftrag.

## 2. Tatsächlicher Forschungsumfang
| Punkt | Tatsächlich |
|---|---|
| Dauer | eine Cloud-Session am 2026-12-17, **nicht 48 h** |
| Ideen | 236 in R1 (Evidenz A), +3 aus Recherche (I237–I239) |
| Recherche | 9 Stränge (8 parallele Recherche-Agenten + eigene Suchen), ca. 250 Websuchen |
| Quellen | 428 in `SOURCES.csv`: 425 E3 (nur Suchtreffer, Seitenabrufe scheiterten an der Netzwerk-Allowlist) + **3 E1 Volltexte** (MVO, MVO-Berichtigung, OR) nach Freigabe einer eigenen Umgebung. Dabei **eine Sekundärquellen-Behauptung widerlegt** (kein „Manipulationsschutz“ in Art. 10 Abs. 7 MVO) |
| Modelle | Python-Monatsmodell, 15 Kandidaten × (5 Szenarien + 9 Stresstests + 3 Zeitbudgets), Bruchpunktanalyse, 100-Punkte-Scoring mit 6 Gewichtungsvarianten + 5'000 Monte-Carlo-Gewichtungen, Exit-Rechner. Tests 6/6 bestanden |
| Technische Experimente | **keine** (begründet in TECHNICAL_FEASIBILITY) |
| V008/V009 | **nicht im Repository → nicht überprüft**, nur berichtete Vorgeschichte |
| Kundenkontakte | keine (verboten) |
| Ausgaben | CHF 0 |

## 3. Methode & Funnel
R1 236 → R2 50 (+2 Benchmarks; 72 harte Ausschlüsse, 112 unter Cutoff) → R3 25 (30 eliminiert, meist Sättigung) → R4 15 (10 ohne Evidenz → Beobachtungsliste) → R5 10 (+Benchmark) → R6 5 → R7 3 → R8 Entscheid. Jede Eliminierung mit Begründung in `ELIMINATION_LOG.csv` (236 Einträge).
Ranglisten: `TOP_50.md`, `TOP_25.md`, `TOP_15.md`, `TOP_10.md`, `TOP_5.md`, `TOP_3.md`.

**Bewertungssystem:** Gewichtung wie im Auftrag vorgeschlagen (Bedarf 15, Zahlung 10, Gewinn 10, Nebenberuf 10, Kapital 10, Skalierung 10, Moat 10, Akquise 10, Exit 10, Zukunft 5), unverändert übernommen. Unbekannte Werte höchstens 2/5. Evidenzqualität separat 0–5.

| Rang | ID | Kandidat | Score Basis | Gleichgew. | Cash-first | Exit-first | ohne Nebenberuf | Evidenz |
|---|---|---|---|---|---|---|---|---|
| 1 | I239 | MVO-Portal digitale Betriebsanleitungen | 62 | 64 | 61 | 63 | 52 | 2 |
| 1 | I054 | ETIM/BMEcat-Produktdatenservice | 62 | 62 | 65 | 60 | 54 | 2 |
| 3 | I141 | Jobportal Gebäudetechnik | 60 | 60 | 64 | 57 | 50 | 2 |
| 4 | I023 | Obsolete-Automationsteile-Handel | 59 | 58 | 63 | 61 | 53 | 2 |
| 5 | I237 | Boutique-Liegenschaftsverwaltung | 58 | 58 | 60 | 60 | **56** | **3** |
| 6 | I204 | Ersatzteilkatalog-Service | 58 | 58 | 61 | 56 | 50 | 2 |
| 7 | I049 | Maintenance Intelligence (C) | 55 | 56 | 55 | 55 | 47 | 2 |
| 13 | I040 | Building Intelligence (A) | 47 | 48 | 51 | 42 | 39 | 2 |
**Sensitivität:** Bei 5'000 zufälligen Gewichtungen (±50 %) liegt I239 in 49 %, I054 in 41 %, I023 in 5 % und I237 in 4 % der Fälle auf Platz 1. Building Intelligence nie. Der Abstand der Spitze ist klein, das Feld insgesamt schwach.

## 4. Finanzielle Übersicht der Top 3 (Basisszenario C, 20 h/Woche; alles Annahmen)
| Kennzahl | I054 ETIM-Service | I239 MVO-Portal | I237 Verwaltung |
|---|---|---|---|
| Startkapital (A) | ~CHF 1'000 | ~CHF 2'000 | ~CHF 1'500 (+ Ausbildung CHF 5'900–6'400 empfohlen) |
| Fixkosten/Mt (A) | ~200 | ~300 | ~350 |
| Kundenwert (Modell: Marge/Churn + Setup) | ~CHF 14'500 | ~CHF 11'900 | ~CHF 67'000 |
| Kunden für 10k / 50k / 100k MRR | 40 / 200 / 400 | 102 / 506 / 1'011 | 18 / 87 / 174 Gebäude |
| Umsatz/Mt M36 · M60 | 7'884 · 16'873 | 6'781 · 19'495 | 7'326 · 19'460 |
| Überschuss vor Gründerlöhnen/Mt M60 | 6'423 | 11'879 | 3'809 |
| Wirtschaftl. Gewinn M60 (nach CHF 60/h) | 1'227 | 6'683 | −1'387 |
| Szenario D (Erfolg) Überschuss M60 | 16'541 | 30'230 | 4'922 |
| Szenario E (aussergewöhnlich) Überschuss M60 | 75'613 | 116'785 | 41'473 |
| Szenario A (Scheitern), kum. 60 Mt | −13'000 + Zeit | −20'000 + Zeit | −22'500 + Zeit |
| Profit 20k/Mt braucht | ~361 Kd / ~7 FTE | ~791 Kd / ~6 FTE | ~231 Geb. / ~12 FTE |
| Profit 100k/Mt braucht | ~1'441 Kd / ~26 FTE | ~2'901 Kd / ~18 FTE | ~811 Geb. / ~37 FTE |
| Skalierungskapital | gering (Personal aus Cashflow) | gering bis mittel (DACH-Vertrieb) | hoch (Übernahmen von Verwaltungen) |
| Hypothetischer Exit bei CHF 1 Mio. | ~CHF 250k EBITDA nötig | ~CHF 500k ARR nötig | nicht belegbar |
Quellen: `FINANCIAL_MODELS.csv`, `models/scaling_requirements.csv`, `STRESS_TESTS.md`, `EXIT_ANALYSIS.md`.

## 5. Vollständige Unternehmenskonzepte (Top 3)
| # | Element | I054 „DataReady“ (Arbeitstitel) | I239 „ManualVault“ (Arbeitstitel) | I237 „Kleinverwaltung“ (Pivot-Fall) |
|---|---|---|---|---|
| 1 | Name | DataReady – Produktdaten für den CH-Grosshandel | ManualVault – MVO-konforme digitale Betriebsanleitungen | – |
| 2 | Vision | Datenpartner kleiner Hersteller im DACH-Elektro-/HLKS-Handel, später Daten-Qualitätssoftware | Standard-Infrastruktur für Pflichtdokumente von KMU-Maschinenbauern in DACH | regionale, digitale Verwaltung kleiner MFH/STWEG |
| 3 | Kundenproblem | Händler verlangen ETIM+BMEcat, kleinen Lieferanten fehlen Know-how und Zeit | 10-J-Online-Verfügbarkeit von Anleitung **und** digitaler Konformitätserklärung (Art. 10 Abs. 7/8 MVO, E1), Papier auf Verlangen innert 1 Monat, Versionierung je Seriennummer | Eigentümer wollen Verwaltung ohne hohe Kosten |
| 4 | Erstes Produkt | Datenaudit (gratis) → Festpreis-Klassifizierung → Pflege-Retainer | Interview-Prototyp (Klick-Dummy) → Pilot mit 1 Kunden nach Freigabe | Back-Office-Service für bestehende Verwaltungen (Pivot) |
| 5 | Zielkunde | CH-Lieferanten/Importeure 5–100 MA, 50–5'000 Artikel, ohne PIM-Team | Sondermaschinenbauer 10–150 MA mit EU-Export | kleine Verwaltungen (Pivot) |
| 6 | Wettbewerb | ITEK, automa.net, interne Teams, Händler-Services, PIM-Agenturen | Quanos, Docufy, Eckelmann, GDS, Procomp, PDF-Website | Bewy, regionale Verwaltungen, Fairwalter |
| 7 | Differenzierung | CH-Fokus, Elektrotechnik-Verständnis, Händler-Pflichtfelder CH, Festpreise, schnelle Lieferung | KMU-Preis, Self-Service, Escrow/Export-Garantie, CH/EU-Hosting | Abend-Back-Office |
| 8 | Preis (Test) | CHF 6–12/Artikel bzw. Pauschale 2'500 + CHF 150–250/Mt Pflege | CHF 99/Mt bis 50 Maschinen + CHF 500 Setup | per Auftrag |
| 9 | Vertrieb | Einzelanfragen + Audit, Händler-Partnerschaft, LinkedIn/SEO | Inhalte zur MVO, CE-Berater-Partner, SEO DACH | Netzwerk |
| 10 | Architektur | Python-Pipeline: PDF-Parsing → LLM-Vorschlag → menschliche Prüfung → BMEcat-Validator | Web-App, Objekt-Storage CH/EU, Hash-Signatur, Audit-Log, QR-Dienst | Standard-ERP |
| 11 | KI-Einsatz | Extraktion, Klassenvorschlag, Plausibilisierung; Mensch gibt frei | Übersetzung (mit Freigabe), Metadaten | Korrespondenz, Belegprüfung |
| 12 | Fähigkeiten | ETIM/BMEcat, Elektrotechnik, Python, Datenqualität, B2B-Gespräche | Web-Sicherheit, Hosting-Betrieb, MVO-Wissen, Verträge/SLA | Mietrecht, Buchhaltung, Ausbildung |
| 13 | Startkosten | ~CHF 1'000 (Domain, Mail, Versicherung später) | ~CHF 2'000 (inkl. Rechtsprüfung SLA) | ~CHF 1'500 + Ausbildung |
| 14 | Monatskosten | ~CHF 200 | ~CHF 300 | ~CHF 350 |
| 15 | Arbeitsaufwand | 30 h Onboarding, 2 h/Kd/Mt (A) | 4 h Onboarding, 0,3 h/Kd/Mt (A) | 6 h/Gebäude/Mt (A) |
| 16 | Wirtschaftlichkeit | siehe Kap. 4 | siehe Kap. 4 | siehe Kap. 4 |
| 17 | Negativszenarien | Bruch bei −11 % Preis (wirtsch.), KI-Preisverfall | Bruch bei −42 % Preis; Killer: „PDF genügt“ | im Basisfall negativ |
| 18 | Kundenbindung | Pflege-Retainer, ETIM-Versionsupdates, Händleränderungen | 10-J-Pflicht, gedruckte QR-Codes | Mandatsbeziehung |
| 19 | Skalierung | Prozess + Werkzeuge → Teilzeitkräfte → Self-Service-Tool | Self-Service-SaaS, DACH | nur mit Personal/Übernahmen |
| 20 | Produktentwicklung | Datenqualitäts-Checker als SaaS für Lieferanten/Händler | Integration CAD/ERP, Ersatzteilkataloge (I204), Konformitätserklärungen | – |
| 21 | Mitarbeiterbedarf | ab ~25 Kunden 0,5–1 FTE | ab ~400 Kunden 0,5 FTE Support | ab ~20 Gebäuden 1 FTE |
| 22 | International | DE/AT gleicher ETIM-Standard, Konkurrenz stärker | EU-weit gleiche Verordnung → natürlicher Markt | nein |
| 23 | Moat | schwach: Know-how, Beziehungen, Datenbestände | mittel: Wechselkosten, Vertrauen, Compliance-Nachweise | mittel: lokale Beziehungen |
| 24 | Exit | Service 3–4× EBITDA, Käufer Datenservices/PIM | SaaS 1,5–3× ARR, Käufer Volaris-Typ/CDP-Anbieter | Mandatsverkauf, weicher Wert |
| 25 | Abbruchkriterien | 0 bezahlte Piloten nach 30 Anfragen; > 12 h/100 Artikel; Preis < CHF 4/Artikel | ≥ 15/20 sagen „PDF genügt“; 0 LoI | – |

## 6. 30-/90-/365-Tage-Pläne (Meilensteine sind Szenarien, keine Versprechen)
### I054
- **30 Tage:** Vorbedingungen (Verträge), Zielkunden zählen, ETIM-10-Modell und BMEcat-Spezifikation studieren, Audit-Vorlage und Leitfaden, 30 Einzelanfragen, 8+ Gespräche, 3–5 Gratis-Audits. **Ausgaben ≤ CHF 100.**
- **90 Tage (nur bei GO):** 2–4 bezahlte Piloten zu Festpreis, Zeit je 100 Artikel messen, Prozess dokumentieren, Werkzeug-Skripte (kein Produkt), schriftliche Gesellschaftervereinbarung, Haftpflicht prüfen, erste Händler-Partnerschaft sondieren.
- **365 Tage (Szenario):** 8–15 Kunden, davon ≥ 50 % mit Pflegevertrag; Überschuss CHF 2–4k/Mt; Entscheid Einzelfirma → GmbH; Prüfung Self-Service-Datenchecker.
### I239
- **30 Tage:** MVO-Text (Art./Anhang zu Betriebsanleitungen) im Original lesen, CH-MaschV-Stand prüfen, 20 Interviews vorbereiten und durchführen, Klick-Dummy ohne Code.
- **90 Tage (nur bei GO):** 3 LoI mit Preis → Freigabe zur Entwicklung eines Minimalprodukts einholen; Rechtsprüfung SLA/Escrow; Sicherheitskonzept.
- **365 Tage (Szenario):** 20–40 zahlende Kunden, DACH-SEO, Partner-CE-Berater.
### I237
- **30 Tage:** 5 Gespräche mit Bewirtschaftern zur Back-Office-Pivot-Hypothese.
- **90 Tage:** Entscheid, ob einer der Gründer mittelfristig beruflich in die Bewirtschaftung wechselt (Lernpfad zur Immobilienvision).
- **365 Tage:** ggf. SVIT-Sachbearbeiterkurs; keine eigenen Mandate ohne Ausbildung, Referenzen und Erreichbarkeit.

## 7. Vergleich mit Building Intelligence
| Kandidat | Urteil | Begründung |
|---|---|---|
| I054 ETIM-Service | **Besser** | belegter bezahlter Dienstleistungsmarkt; Zahler ist der datenpflichtige Lieferant; wiederkehrende Pflege möglich; remote; Score 62 vs. 47 |
| I239 MVO-Portal | **Besser** (unter Vorbehalt) | regulatorischer Anker, Abo-Modell, EU-Skalierung, robuste Stückökonomie; Nachfrage aber unbelegt |
| I237 Verwaltung | **Nicht ausreichend vergleichbar** | anderes Modell; bezahlter Markt belegt, aber nicht nebenberuflich |
| Maintenance Intelligence | **Schlechter** | gesättigt, Kernschmerz gelöst |
| Industrial Data Systems (Original) | **Besser** | identisch mit I054 in breiterer Form |
**Pilotpreis 490 CHF/40 Dokumente:** nicht sinnvoll begründbar (kein belegter Budgettopf, kopierbar, keine Wiederkehr). **Millionenunternehmen aus diesem Einstieg:** nach Recherche unwahrscheinlich.

## 8. Langfristige Empire-Genesis-Strategie
1. **Erstes Unternehmen = Cash- und Lernmaschine, nicht Lebenswerk.** Ein Dienstleistungsgeschäft mit Softwarehebel (I054) kann realistisch CHF 5–15k/Mt Überschuss erreichen. Für mehr braucht es Personal oder Software.
2. **Jobs reduzieren** erst nach 6 Monaten Überschuss > Lohnausfall + 6 Monatskosten Reserve; zuerst ein Gründer auf 60–80 %.
3. **Immobilien:** Mit CHF 2–4k/Mt Sparleistung ist nach typischen Belehnungsregeln (Eigenmittel ~20–25 % bei Renditeobjekten; A, nicht verifiziert) ein erstes kleines MFH erst mit **mehreren hunderttausend CHF Eigenkapital** realistisch. Der Unternehmensgewinn ist dafür der Hebel. Parallel lohnt sich Fachwissen (I237 als Lernpfad, Ausbildung), um später Projekte mit erfahrenen Partnern zu machen.
4. **Übernahmen:** Dun & Bradstreet zählt ~90'667 KMU mit möglicherweise ungelöster Nachfolge (03/2025, E3). Das ist ein Käufermarkt. Für Übernahmen braucht es aber Kapital oder Verkäuferdarlehen und Führungserfahrung → realistisch nach 3–7 Jahren.
5. **Verkaufen vs. behalten:** In der Regel behalten, solange das Geschäft ohne tägliche Gründer läuft. Verkaufen, wenn KI-Entwertung droht (I054!) oder Kapital für eine bessere Investition nötig ist (EXIT_ANALYSIS).
6. **Holding:** erst sinnvoll ab ausschüttbaren Gewinnen und mehreren Beteiligungen. Vorher kostet sie nur.
7. **Keine Diversifikation**, bevor das erste Geschäft stabil ist.

## 9. Unabhängiger Audit (eigene Resultate)
1. **Recherchiert oder spekuliert?** Beides. Es gab ~250 echte Websuchen und 428 Quellen, fast nur Snippets (E3). Die Volltextprüfung der MVO hat eine verbreitete Sekundärbehauptung widerlegt. Das zeigt, wie fehleranfällig E3 ist. Alle Ideenscores in R1/R2 und alle Finanzparameter sind Annahmen.
2. **Belastbar:** regulatorische Eckdaten (MVO 20.01.2027 und Pflichten digitaler Anleitungen, NIV-Fristen, LEG ab 2026), Konkurrenzexistenz und publizierte Preise (ZEV, STWEG-Software, E-Laden, CMMS), Verwaltungshonorare. Jeweils E3, also mit Gegenprüfung.
3. **Unbestätigt:** Anzahl Zielkunden, Zahlungsbereitschaft, Neukundenraten, Stunden je Kunde, Churn. Das sind die wichtigsten Modelltreiber.
4. **Auswahlbias:** Der Gründerfit hat technische Themen bevorzugt. I237–I239 wurden erst während der Recherche ergänzt (R1-Liste unvollständig). Die Scores für die Top 3 stammen vom selben Bewerter, der die Ideen generiert hat.
5. **Zu früh ausgeschlossen?** Möglicherweise: Übernahme eines kleinen Betriebs (Kapitalgrund, aber Verkäuferdarlehen nicht geprüft), Rental Arbitrage (Kapital), Hauswartung mit Subunternehmern (Zeitgrund). Ausserdem die 10 unrecherchierten R4-Kandidaten (Beobachtungsliste).
6. **Gewinnziele zu optimistisch?** Die Modelle sind eher optimistisch bei Neukundenraten (0 Belege) und eher konservativ bei Kosten.
7. **Vertriebsaufwand unterschätzt?** Wahrscheinlich ja. Junge, unbekannte Gründer ohne Referenzen brauchen vermutlich mehr als 15 h je Kunde.
8. **Supportaufwand unterschätzt?** Für I054 möglich (Korrekturschleifen), für I239 eher nicht.
9. **Nebenberuflich umsetzbar?** I054 und I239 ja, I237 nein.
10. **Was würde den Entscheid widerlegen?** Wenn die Interviews zeigen, dass kleine Lieferanten Daten gratis von Händlern aufbereitet bekommen oder nur < CHF 3/Artikel zahlen; wenn „PDF genügt“ dominiert.
11. **Total-Zerstörer:** KI-Automatisierung durch Händler/Hersteller (I054); Vertrauensbruch durch Datenverlust (I239); Arbeitgeberkonflikt (alle).
12. **Einfachere Alternative?** Ja, und sie ist nicht trivial: **Lohn steigern** (Weiterbildung HF/FH in Automation), konsequent sparen und investieren. Das ist risikoärmer, aber ohne Unternehmerwert. Ein Markttest mit 0–500 CHF schliesst das nicht aus.
13. **Weiteres Research oder Kunden?** **Kunden.** Weiteres Desk-Research hat einen stark sinkenden Grenznutzen.
14. **Würde ich selbst investieren?** Zeit für einen 30-Tage-Test von I054: ja. Kapital über CHF 500: nein, nicht vor bezahlten Piloten.
15. **Ist eine Empfehlung gerechtfertigt?** Für eine Gründung **nein**. Für einen günstigen, klar begrenzten Validierungstest **ja**.

## 10. Entscheidung
| Kandidat | Kategorie |
|---|---|
| Gesamtergebnis (qualifiziertes Unternehmen) | **NO QUALIFIED BUSINESS FOUND** |
| I054 ETIM/BMEcat-Produktdatenservice | **CONDITIONAL GO FOR MARKET VALIDATION** |
| I239 MVO-Portal | **FURTHER RESEARCH REQUIRED** (Interviews, kein Bau) |
| I237 Boutique-Liegenschaftsverwaltung | **PIVOT REQUIRED** |
| Building Intelligence | **NO GO** als Fundament |
| Maintenance Intelligence | **NO GO** |
Eine Freigabe zur Marktvalidierung ist **keine** Freigabe zur Unternehmensgründung, Produktentwicklung oder zum produktiven Softwarebetrieb.

## 11. Artefakte, Branch, Commit
Alle Dateien in `research/v010_independent_genesis/` (siehe README.md). Reproduktion: `bash models/run_all.sh`. Branch: `claude/gifted-tesla-r0swg4` (die Umgebung erlaubte nur diesen Branch). Commit-ID: siehe `git log` bzw. PROGRESS.md.
