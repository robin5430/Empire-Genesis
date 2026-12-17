# RESEARCH PROTOCOL – EMPIRE GENESIS V010 "Independent Genesis XXL"

Start: 2026-12-17 (Session-Datum laut Umgebung)
Ausführende Instanz: Claude Code (Cloud-Session, isolierter Container)

## 1. Tatsächliche Ausführungsumgebung (ehrlich dokumentiert)

| Punkt | Status |
|---|---|
| Repository | `robin5430/Empire-Genesis` (eigenständig, enthält vor V010 nur `README.md`; KEIN ALPHA-GENESIS-Code) |
| Branch | `claude/gifted-tesla-r0swg4` – vom Session-System zwingend vorgegeben. Der im Auftrag vorgeschlagene Branch `claude/v010-independent-genesis-xxl` wurde **nicht** verwendet, weil die Umgebung Pushes nur auf den vorgegebenen Branch erlaubt. |
| V001–V009-Pakete | **Nicht vorhanden** im Repository. Alle Angaben zu V001–V009 (inkl. 97,28 % Prototyp-Ergebnis) sind daher **berichtete Vorgeschichte, nicht selbst überprüft**. |
| Internet | Direkter HTTP-Zugriff aus dem Container (curl) ist durch einen Proxy auf Paket-/Code-Hosts beschränkt (z. B. bfs.admin.ch, planradar.com → 403). Recherche erfolgt über das Websuche-Werkzeug und Web-Fetch-Subagenten. Wo eine Seite nicht abrufbar war, wird das in der Quelle vermerkt. |
| Kosten | 0 CHF. Keine kostenpflichtigen APIs, keine Registrierungen, keine Kontaktaufnahmen. |
| Zeit | Die Kampagne lief in **einer** Session, nicht 48 h. Siehe PROGRESS.md für den tatsächlichen Umfang. |

## 2. Evidenzklassen (in allen Dateien verwendet)

- **E1 – Primärquelle geprüft**: offizielle Stelle / Gesetzestext / Anbieter-Website, Inhalt abgerufen.
- **E2 – Sekundärquelle geprüft**: Fachmedien, Verbände, Studien, Inhalt abgerufen.
- **E3 – Suchergebnis/Snippet**: Quelle gefunden, Inhalt nicht vollständig abgerufen.
- **A – Annahme**: eigene Schätzung, explizit begründet, NICHT gemessen.
- **U – Unbekannt**: keine belastbare Information; wird im Scoring NICHT positiv bewertet.

## 3. Funnel

R1 Discovery (Ideenliste, Wissensbasiert, Kennzeichnung A) → R2 Screening (harte Ausschlusskriterien, Kurzscore) → R3 Market Screening (Websuche zu Konkurrenz/Markt) → R4 Financial (Python-Modelle) → R5 Architecture → R6 Red Team → R7 Deep Dive → R8 Entscheidung.

Die Discovery-Liste (R1) ist **Ideengenerierung aus Fachwissen**, nicht Marktforschung. Erst ab R3 fliessen recherchierte Quellen ein.

## 4. Regeln

- Keine erfundenen Zahlen. Jede Marktzahl trägt eine Quelle (SOURCES.csv, ID `S###`) oder ist als Annahme `A` markiert.
- Potenzielle Kunden = öffentlich auffindbare Firmen der Zielgruppe. Sie sind **keine** Interessenten.
- Scores sind subjektive Bewertungen, keine Erfolgswahrscheinlichkeiten.
- Rechtliche Hinweise sind allgemeine Information, keine Rechts- oder Steuerberatung.
