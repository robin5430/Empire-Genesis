# LEGAL RISKS – V010

> **Allgemeine Information, keine Rechts- oder Steuerberatung.** Kein Gesetzestext konnte vollständig gelesen werden (fedlex/kmu.admin/estv blockiert). Grundlage: `raw/R_E_legal_ch.md` (60 Quellen, E3), Kennzeichnung [V] = per Quelle belegt, [NV] = nicht verifiziert.

## Sofort-Pflichten vor jedem Schritt (beide Gründer)
1. **Eigenen Arbeitsvertrag lesen** auf: Nebenbeschäftigungsklausel, Konkurrenzverbot, IP-/Erfindungsklausel. Art. 321a Abs. 3 OR [E1]: keine entgeltliche Arbeit für Dritte, soweit sie die Treuepflicht verletzt, insbesondere den Arbeitgeber konkurrenziert. Abs. 1 (allgemeine Treuepflicht) kann auch unentgeltliche oder eigene Konkurrenztätigkeit erfassen [V]. Abs. 4: Geschäftsgeheimnisse nie verwerten [E1]. Erfindungen und Software, die in Erfüllung der Arbeitspflicht entstehen, gehören dem Arbeitgeber (Art. 332 Abs. 1 OR [E1]; Software: Art. 17 URG [V]). Per schriftlicher Abrede auch Gelegenheitserfindungen (Art. 332 Abs. 2) [E1].
2. **Keine Arbeitszeit, Geräte, Daten, Kunden oder Lieferanten des Arbeitgebers verwenden.** Für I054/I238/I023 besonders heikel, wenn der Arbeitgeber in der Automationsbranche tätig ist. Kunden oder Lieferanten des Arbeitgebers sind tabu.
3. Arbeitszeit über alle Tätigkeiten: Höchstarbeits- und Ruhezeiten gelten über alle Arbeitgeber hinweg (SECO). Bei Selbständigkeit greift das ArG nicht direkt, die Erholungsfähigkeit aber schon [V/NV].

## Rechtsform
| Form | Haftung | Kapital | Eignung |
|---|---|---|---|
| Einfache Gesellschaft (entsteht automatisch bei Zusammenarbeit ohne Vertrag) | **solidarisch** gegenüber Dritten, „unter Vorbehalt anderer Vereinbarung“ (Art. 544 Abs. 3 OR) [E1, Volltext R_J] | 0 | nur mit schriftlichem Gesellschaftsvertrag; für Markttest akzeptabel |
| Einzelfirma (ein Gründer, anderer beteiligt via Vertrag) | unbeschränkt | 0 | HR-Pflicht ab CHF 100'000 Umsatz (Art. 36 HRegV) [V] |
| GmbH | beschränkt | CHF 20'000 + ~2–5k Gründung [V/E3] | **erst nach validiertem Umsatz**; vor Exit zwingend (Steuern, Übertragbarkeit) |
| AG | beschränkt | CHF 100'000 (50k einbezahlt) [NV] | später/Holding |

## Sozialversicherung & Steuern
- AHV Selbständige 2026: voller Satz 10 % ab CHF 60'500, sinkende Skala 5,371–9,321 %, Mindestbeitrag CHF 530 [V, E3]. Nebenerwerb bis CHF 2'300 nur auf Verlangen (eine Quelle nennt 2'500 → prüfen).
- Anerkennung als Selbständigerwerbende durch die Ausgleichskasse nötig (Auftraggeber-Vielfalt, eigenes Risiko) [V].
- MWST-Pflicht ab CHF 100'000 Umsatz (weltweit) [V]; freiwillige Unterstellung möglich.
- Gewinnsteuer GmbH: ca. 11,7–20,5 % je nach Kanton [V, E3]. Teilbesteuerung von Dividenden ab 10 % Beteiligung [V].

## Kandidatenspezifische Risiken
| Kandidat | Haupt-Rechtsrisiko | Mitigation |
|---|---|---|
| I054 ETIM-Service | Haftung für falsche Produktdaten (z. B. falsche technische Werte → Fehlbestellungen) | Freigabe durch den Kunden, Haftung auf Auftragswert begrenzen (Ausschluss für grobe Fahrlässigkeit ist nichtig, Art. 100 OR) [V], kein Inhalt ohne Quelle; Auftragsbearbeitung revDSG falls Personendaten (selten) |
| I239 MVO-Portal | 10-J-Verfügbarkeit ist Pflicht des **Herstellers**, wir sind Erfüllungsgehilfe → vertragliche SLA-Haftung; Insolvenzrisiko des Startups | Datenexport/Escrow, statische Fallback-Kopie beim Kunden, klare SLA-Grenzen; Hosting CH/EU; Unterauftragsbearbeiter offenlegen (Art. 9 DSG) [V] |
| I237 Verwaltung | Fremdgelder (Mieten, Depots Art. 257e OR [NV], Erneuerungsfonds), Haftung aus Auftrag, Interessenkonflikte mit eigenen Immobilienkäufen; **Tessin: Bewilligung LFid + CHF 500k Haftpflicht + CHF 100k Kaution** [E3] | Treuhandkonten, Berufshaftpflicht, nur Kantone ohne Bewilligungspflicht |
| I023 Teilehandel | Fälschungen, Gewährleistung, Produkthaftung [NV] | nur geprüfte Quellen, klare AGB |
| ZEV/Elektro | Installationsarbeiten brauchen ESTI-Bewilligung (Art. 6 NIV) [V]; Automatiker EFZ ≠ Installationsbewilligung (nicht verifiziert) | keine Installationsarbeiten, nur Software/Administration |

## Direktmarketing
Massenwerbung per E-Mail ohne Einwilligung ist unlauter (UWG 3 Abs. 1 lit. o) [V]. Anrufe trotz Sterneintrag sind verboten (lit. u) [V]. Individuelle B2B-Einzelanfragen sind rechtlich unklar [NV]. In Deutschland ist eine B2B-Kaltmail ohne mutmassliche Einwilligung unzulässig (§ 7 UWG) [V]. **Regel für die Gründer:** nur individuell recherchierte Einzelkontakte, Telefon nur ohne Sterneintrag, keine gekauften Listen, keine automatischen Sequenzen.

## Urheberrecht & KI
Rein KI-generierte Inhalte sind nicht geschützt (FAQ Bund) [V]. Die Schweiz kennt kein Sui-generis-Datenbankrecht. Übernahme fremder Datenbanken kann aber unlauter sein (UWG 5 lit. c, BGE 131 III 384) [V]. → **Produktdaten aus Hersteller-Datenblättern nur im Kundenauftrag aufbereiten, keine fremden Kataloge kopieren.**
