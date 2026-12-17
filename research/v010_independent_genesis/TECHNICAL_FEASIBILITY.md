# TECHNICAL FEASIBILITY – V010

**Durchgeführte Experimente in V010: keine.** Ein sinnvoller Machbarkeitstest für den Favoriten (KI-Extraktion aus Datenblättern → ETIM-Merkmale) bräuchte ein Sprachmodell. Kostenpflichtige APIs sind verboten, und ein regelbasierter Test auf synthetischen Daten hätte, wie V009 gezeigt hat, wenig Aussagekraft. Die Ergebnisse von V008/V009 (97,28 % auf 147 synthetischen Dateien, 4/12 im Zusatztest) sind **nicht überprüft**, weil die Pakete nicht im Repository liegen.

## I054 – ETIM/BMEcat-Service
| Funktion | Zuverlässig automatisierbar? | Menschliche Kontrolle | Schadenspotenzial |
|---|---|---|---|
| Datenblatt-PDF → Text/Tabellen | weitgehend (PDF-Parser, OCR) | Stichproben | gering |
| Zuordnung ETIM-Klasse | gut mit LLM + Klassenliste, aber Grenzfälle | **ja, jede Klasse** | mittel (falsche Listung) |
| Merkmalswerte (z. B. Nennstrom, IP-Schutz, Masse) | mittel; Einheiten/Toleranzen fehleranfällig | **ja, jedes sicherheitsrelevante Merkmal** | **hoch** (falsche technische Angabe beim Händler) |
| BMEcat-Export / Validierung | deterministisch, sehr gut | Validator | gering |
| Versionsmigration ETIM 9→10 | teilweise (Mapping-Tabellen von ETIM) | ja | mittel |
**Kosten KI pro Kunde:** bei Batch-Verarbeitung einige CHF pro 100 Artikel (A; Stresstest ×3 ändert wenig). **Datenbedarf:** Hersteller-Datenblätter (vom Kunden geliefert), ETIM-Modell (kostenlos), Händler-Pflichtfelder. **Integration:** Excel/CSV, BMEcat-XML, Händlerportale. **Professionelle Entwickler nötig?** Nein für die Service-Phase, Claude Code + Python genügen. Für ein mandantenfähiges Self-Service-Produkt wären Sicherheit, Rechte und Tests nötig, mit Erfahrung oder externer Review.
**Kopierbarkeit:** hoch. ITEK verkauft bereits KI-ETIM. Der Vorsprung kann nur aus Branchenwissen CH, Händlerbeziehungen, Qualitätsprozess und gepflegten Kundendatenbeständen kommen.

## I239 – MVO-Portal
| Funktion | Machbarkeit | Bemerkung |
|---|---|---|
| Upload PDF/HTML, Versionierung je Maschine/Seriennummer | einfach | Standard-Webentwicklung |
| QR-Code-Generierung, permanente URLs | einfach | **Kern-Risiko: URL-Stabilität über 10+ Jahre** → eigene Domain des Kunden als Option |
| Integritätsnachweis (freiwilliges Qualitätsmerkmal, **keine** MVO-Pflicht laut Volltext R_J) | mittel | Hash/Signatur je Version, Audit-Log |
| Schutz gegen Verlust | mittel | Mehrfach-Backup CH/EU, Export, Escrow |
| Papier-auf-Verlangen-Prozess (1 Monat) | einfach | Formular + Druckdienstleister |
| Mehrsprachigkeit, KI-Übersetzung | mittel | menschliche Freigabe nötig (Sicherheitsinformationen!) |
**Hosting-Kosten:** gering (statische Dateien; A: < CHF 50/Mt für die ersten 100 Kunden). **Sicherheit:** Pentest vor Produktivbetrieb, ISO-27001-nahe Prozesse später. **Kopierbarkeit:** hoch technisch, aber die Vertrauens- und Kontinuitätsfrage ist die eigentliche Hürde, für uns wie für Kopierer.

## I237 – Verwaltung
Technisch nichts Neues: ERP (z. B. Fairwalter, ab CHF 29/Mt), E-Banking, KI für Korrespondenz und Nebenkosten-Plausibilisierung. Der Engpass ist nicht die Technik, sondern Präsenz und Vertrauen.

## Warum existiert das Unternehmen noch, wenn KI viel besser und billiger wird?
- **I054:** Die reine Klassifizierungsarbeit wird **sehr wahrscheinlich** stark entwertet (Händler oder Hersteller automatisieren selbst). Überleben nur als Datenverantwortungs- und Qualitätspartner mit Haftung, Pflege, Händlerintegration oder als Software. → zeitlich begrenzte Chance, Transformation einplanen.
- **I239:** Die Pflicht zur mindestens 10-jährigen Online-Verfügbarkeit (Art. 10 Abs. 7 lit. c MVO, E1) bleibt bestehen, wie gut KI auch wird. Der Wert liegt in Kontinuität und Compliance, nicht in Intelligenz. → robuster.
- **I237:** Gebäude brauchen auch in 20 Jahren eine verantwortliche Person. KI senkt die Kosten, drückt aber auch die Honorare.
