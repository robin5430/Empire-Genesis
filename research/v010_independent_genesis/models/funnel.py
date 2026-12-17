"""R3–R8 Funnel: Behalten/Eliminieren mit Begründung. Schreibt TOP_25..TOP_3 und ergänzt ELIMINATION_LOG.csv."""
import csv, os
B = os.path.join(os.path.dirname(__file__), "..")
db = {r["id"]: r for r in csv.DictReader(open(os.path.join(B, "MASTER_IDEA_DATABASE.csv")))}
NEW = {"I237": "Boutique-Liegenschaftsverwaltung kleine MFH/STWEG (in R3 aus Recherche R_C ergänzt)",
       "I238": "S7-300-Obsoleszenz-Audit + Beschaffungsdesk (in R3 aus R_D ergänzt, inkl. I173)",
       "I239": "MVO-Portal digitale Betriebsanleitungen, 10-Jahres-Hosting (in R3 aus R_I ergänzt)"}
name = lambda i: NEW.get(i) or db[i]["name"]
R3_ELIM = {
 "I071":"PV-Monitoring gesättigt: Wechselrichterportale gratis, Solar Manager CHF 44–72/J (R_G)",
 "I197":"E-Laden-Abrechnung gesättigt: CHF 5–9.90/Ladepunkt/Mt (Swisscharge, ewz) (R_G)",
 "I167":"SPS-Versionierung: octoplant (Hg), Copia, Siemens VCI, CODESYS/Beckhoff Git (R_G)",
 "I208":"WP-Servicemanagement: keine Wartungspflicht (FWS), FSM-Software gesättigt (R_G)",
 "I050":"NIV-Fristen: Netzbetreiber erinnert bereits 6 Mt vorher + Mahnungen (R_B)",
 "I057":"STWEG-Software CHF 9–39/Mt mehrfach vorhanden (R_C)",
 "I207":"Wartungsverträge sind Standardfunktion jeder FSM-Software (R_G)",
 "I013":"simap-KI: ≥8 Dienste CHF 0–290/Mt, simap selbst gratis Suchabos (R_D)",
 "I092":"wie I013 (R_D)",
 "I043":"Baugesuchdaten ab CHF 4.90/Mt, rechtlich unklare Weiterverwendung (R_D)",
 "I059":"Vermietersoftware: Mietpult, Valtis, Fairwalter (R_C)",
 "I220":"Kleinvermieter-Community: HEV besetzt das Feld (A, nicht recherchiert) – keine Differenzierung",
 "I235":"in I237 aufgegangen",
 "I004":"Rapport-Apps: FSM gesättigt €20–135/User (R_G)",
 "I075":"WP-Leads gesättigt (renovero, Ofri, Houzy, comparis), WP-Absatz 2024 −30 % (R_D)",
 "I185":"Wie ZEV: tiefe Preise, Netzbetreiber-Bündel (R_C)",
 "I202":"Unrecherchiert (U), EPLAN-Ökosystem dominiert (A) – kein positiver Score ohne Evidenz",
 "I203":"wie I202",
 "I228":"Henne-Ei-Marktplatz ohne Pflichtnachfrage (WP keine Wartungspflicht) (R_G)",
 "I052":"Herstellerportale (A, U) – kein Differenzierungsgrund gefunden",
 "I169":"U; Hersteller integrieren KI-Assistenten (A) – hohes Kopierrisiko",
 "I074":"U; Hardware-/Herstellerabhängigkeit, dyn. Tarife in CH erst im Aufbau (A)",
 "I085":"U; geringer Gründerfit",
 "I108":"Henne-Ei-Marktplatz, U",
 "I027":"U, generisches CMMS-Teilfeature (R_B-Analogie)",
 "I028":"U, Enterprise-Compliance-Software existiert (A)",
 "I234":"U, Hardware-Support-Aufwand",
 "I216":"mit I215 zusammengelegt",
 "I205":"mit I054 zusammengelegt (Produkt-Layer desselben Angebots)",
 "I173":"mit I238 zusammengelegt",
}
R3_KEEP = ["I237","I239","I054","I040","I049","I020","I238","I023","I058","I070","I141","I217","I204","I060","I200",
           "I123","I155","I010","I215","I006","I211","I226","I186","I127","I055"]
R4_ELIM = {i:"Evidenz U (unrecherchiert, kein Konkurrenz-/Preisbefund). Gemäss Regel 'Unbekannt nicht positiv' nicht finanziell modelliert → Beobachtungsliste" for i in ["I123","I155","I010","I215","I006","I211","I226","I186","I127","I055"]}
R5_ELIM = {"I070":"Score 50: CHF 27–78/Einheit/Jahr; 20k-Gewinnziel im Modell nicht erreichbar",
           "I020":"Score 49: Gründer ohne Sicherheitsqualifikation, Haftung, Projektgeschäft ohne Wiederkehr; Inhalte fliessen als Tool in I239",
           "I060":"Score 47, Evidenz 1",
           "I217":"Score 46, Kleinstmarkt, offizielle Vorlagen gratis"}
R6_ELIM = {"I204":"Score 58: als Erweiterungsmodul von I054/I239 (gleicher Kundentyp) statt eigenständig",
           "I049":"Benchmark C – Score 55: gut finanzierte CMMS, NIV-Erinnerung durch Netzbetreiber, Moat 1",
           "I058":"Score 54: DIY ab CHF 29/J, 20k-Gewinnziel nicht erreichbar",
           "I200":"Score 52, Evidenz 1: GLT-Datenzugang ungelöst",
           "I238":"Score 51: Vor-Ort-Arbeit werktags, zeitlich begrenzte Migrationswelle",
           "I040":"Benchmark A – Score 47: schwacher Zahler, Plattformen besetzt (CADMEC/ShareDoc), Profitziele im Modell nicht erreichbar"}
R7_ELIM = {"I141":"Red Team: jobs.ch/Indeed-Dominanz, Netzwerkeffekt erst ab kritischer Masse, Fachkräftemangel-Index 2025 −22 %, 20k-Gewinnziel bei CHF 25 ARPA nicht erreichbar",
           "I023":"Red Team: Lagerkapital > Budget bei Skalierung, Fälschungs-/Gewährleistungshaftung (Siemens/Rockwell-Warnungen), Line-down-Notfälle verlangen Tagesreaktion; Radwell (CVC) skaliert"}
TOP10 = ["I239","I054","I141","I023","I237","I204","I049","I058","I200","I238"]
TOP5 = ["I239","I054","I141","I023","I237"]
TOP3 = ["I054","I239","I237"]
def write(fn, title, ids, note):
    sc = {r["id"]: r for r in csv.DictReader(open(os.path.join(B, "FINAL_SCORECARD.csv")))}
    L = [f"# {title}", "", note, "", "| # | ID | Konzept | Score Basis (0–100) | Evidenz (0–5) |", "|---|---|---|---|---|"]
    for n, i in enumerate(ids, 1):
        s = sc.get(i); L.append(f"| {n} | {i} | {name(i)} | {s['Basis (Auftrag)'] if s else '– (R3, nicht final gescort)'} | {s['evidence'] if s else 'siehe Recherche'} |")
    open(os.path.join(B, fn), "w").write("\n".join(L) + "\n")
write("TOP_25.md","TOP 25 – Ergebnis Runde 3 (Market Screening)", R3_KEEP,
 "Grundlage: Recherche-Stränge R_A–R_I (E3). Nischen mit gesättigtem Markt und ohne Differenzierungsgrund wurden eliminiert (siehe ELIMINATION_LOG, Runde R3). Neu aufgenommen: I237, I238, I239 (aus der Recherche entstanden, nicht aus der R1-Liste – offen dokumentiert). I040 (Building Intelligence) bleibt als Pflicht-Benchmark.")
write("TOP_15.md","TOP 15 – Ergebnis Runde 4 (Financial Screening)", R3_KEEP[:15],
 "Für alle 15 wurden Monatsmodelle über 60 Monate mit Szenarien A–E, 9 Stresstests und 3 Zeitbudgets gerechnet (`models/`, `FINANCIAL_MODELS.csv`). 10 Kandidaten ohne jegliche Recherche-Evidenz wurden auf die Beobachtungsliste gesetzt.")
write("TOP_10.md","TOP 10 – Ergebnis Runde 5 (Business Architecture)", TOP10 + ["I040"],
 "Rangfolge nach dem 100-Punkte-Score (FINAL_SCORECARD.csv). I040 ist als Benchmark angehängt (Rang 13 von 15).")
write("TOP_5.md","TOP 5 – Ergebnis Runde 6 (Red Team, Eingang)", TOP5, "Red-Team-Befunde: RED_TEAM_REPORT.md.")
write("TOP_3.md","TOP 3 – Ergebnis Runde 7 (Deep Dive)", TOP3,
 "**Abweichung von der reinen Score-Reihenfolge (begründet):** I141 und I023 schieden im Red Team aus (siehe Log). I237 bleibt trotz Score 58 in den Top 3: Es hat die beste Evidenz (3/5, Rang 1 im evidenzgewichteten Score) und die direkteste Verbindung zur Immobilienvision. Gleichzeitig ist es der Kandidat, der die Nebenberuf-Bedingung am klarsten verletzt. Er wird als **Vergleichs- und Pivot-Fall** vertieft, nicht als Favorit. Vollkonzepte: FINAL_REPORT_V010.md, Kapitel 5.")
with open(os.path.join(B, "ELIMINATION_LOG.csv"), "a", newline="") as f:
    w = csv.writer(f)
    for rnd, d in (("R3", R3_ELIM), ("R4", R4_ELIM), ("R5", R5_ELIM), ("R6", R6_ELIM), ("R7", R7_ELIM)):
        for i, why in d.items(): w.writerow([i, name(i), rnd, "EVIDENCE", why, ""])
print("ok", len(R3_KEEP), len(R3_ELIM))
