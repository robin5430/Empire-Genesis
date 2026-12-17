import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from dataclasses import replace
from finmodel import summary
from candidates import C
B = os.path.join(os.path.dirname(__file__), "..")
rows = list(csv.DictReader(open(os.path.join(B, "FINANCIAL_MODELS.csv"))))
IDS = ["I054", "I239", "I237", "I040", "I049", "I023", "I141"]
def breakpoint(p, field, lo=0.05, hi=3.0, up_is_bad=False, metric="cum_after_tax_60"):
    """Faktor, ab dem die Kennzahl (Default: kum. Cash 60 Mt) < 0 wird."""
    f = lambda x: summary(replace(p, **{field: getattr(p, field)*x}))[metric]
    a, b = (lo, hi)
    if up_is_bad:
        if f(b) >= 0: return f">{b}x"
        for _ in range(40):
            m = (a+b)/2; a, b = (m, b) if f(m) >= 0 else (a, m)
        return f"{a:.2f}x"
    if f(a) >= 0: return f"<{a}x"
    for _ in range(40):
        m = (a+b)/2; a, b = (a, m) if f(m) >= 0 else (m, b)
    return f"{b:.2f}x"
L = ["# STRESS TESTS & NEGATIVSZENARIEN – V010", "",
     "Quelle: `models/finmodel.py`, `models/candidates.py`, Ergebnisse vollständig in `FINANCIAL_MODELS.csv`. **Alle Zahlen sind Szenariorechnungen auf Annahmen (A), keine Prognosen.**",
     "Kennzahlen: *Überschuss* = Monatsüberschuss vor Gründerlöhnen; *wirtsch. Gewinn* = nach Gründerzeit à CHF 60/h; *kum.* = kumulierter Cashflow nach Steuern über 60 Monate inkl. Startkosten.", "",
     "**Modell-Eigenheit:** Übersteigt der Zeitbedarf das Gründerbudget, stellt das Modell Personal ein (50-%-Schritte à CHF 9'000/FTE/Mt). In der Realität würde stattdessen das Wachstum gebremst. Negative Werte in Zeitstress-Fällen bedeuten deshalb: **Das Modell ist arbeitsintensiv und trägt kein Personal.**", ""]
for i in IDS:
    L += [f"## {i} – {C[i].name}", "", "| Fall | Payback-Monat | Kunden M36 | Umsatz/Mt M36 | Überschuss/Mt M36 | Überschuss/Mt M60 | wirtsch. Gewinn M60 | FTE M60 | kum. 60 Mt |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["id"] == i:
            L.append(f"| {r['block']}: {r['case']} | {r['payback_month'] or 'nie'} | {r['m36_cust']} | {float(r['m36_rev']):,.0f} | {float(r['m36_surplus']):,.0f} | {float(r['m60_surplus']):,.0f} | {float(r['m60_econ']):,.0f} | {r['m60_ftes']} | {float(r['cum_after_tax_60']):,.0f} |")
    p = C[i]
    L += ["", "**Bruchpunkte (ab wann kumulierter Cash nach 60 Monaten negativ wird):**",
          f"- Preisfaktor: {breakpoint(p,'mrr')} des Basispreises (wiederkehrend; Einmalgebühr unverändert)",
          f"- Neukundenrate: {breakpoint(p,'new_per_month_y1')} der Basisannahme",
          f"- Betreuungsstunden je Kunde: {breakpoint(p,'support_h', lo=0.5, hi=10, up_is_bad=True)} der Basisannahme",
          f"- Akquisekosten bar: {breakpoint(p,'cac_cash', lo=1, hi=50, up_is_bad=True)} der Basisannahme",
          "", "**Wirtschaftlicher Bruchpunkt (strenger): ab wann der wirtschaftliche Gewinn in Monat 60 nach Gründerzeit à CHF 60/h negativ wird**, d. h. die Gründer verdienen weniger als im Angestelltenjob:",
          f"- Preisfaktor: {breakpoint(p,'mrr', lo=0.05, hi=3, metric='m60_econ')} · Neukundenrate: {breakpoint(p,'new_per_month_y1', lo=0.05, hi=5, metric='m60_econ')} · Betreuungsstunden: {breakpoint(p,'support_h', lo=0.2, hi=10, up_is_bad=True, metric='m60_econ')}",
          "", "*Lesehilfe: Kumulierter Cash wird selten negativ, weil die Gründerarbeit im Cash nicht als Kosten erscheint. Der eigentliche Verlust im Scheiternsfall ist die Zeit (bis zu ~5'000 h über 5 Jahre bei 20 h/Woche).*", ""]
L += ["## Qualitative Stresstests (nicht modellierbar)", "",
      "| Risiko | I054 ETIM-Service | I239 MVO-Portal | I237 Verwaltung |", "|---|---|---|---|",
      "| Verlust grösster Kunde | hoch: früh 1–3 Projektkunden = >50 % Umsatz | mittel: viele kleine Abos | mittel: 1 Mandat = 5–10 % |",
      "| Neue Konkurrenz | ITEK & Co. haben bereits KI-ETIM | Enterprise-CDPs könnten KMU-Tarif lancieren | Bewy (ZH) existiert bereits |",
      "| Preisverfall durch KI | **sehr hoch**: Kernleistung wird automatisierbar | mittel: Hosting/Compliance bleibt | mittel: Druck auf Honorare |",
      "| API-Kosten ×3 | gering (Batch, wenige CHF/Projekt) | gering | gering |",
      "| Regulatorik | ETIM-Versionen → Folgeaufträge (positiv) | CH-MaschV-Revision offen; digitale BA nur optional | Mietrecht/Haftung, Ticino-Bewilligung |",
      "| Plattformabhängigkeit | ETIM-Standard, Händlerportale | Hosting-Anbieter, 10-J-Pflicht = Kontinuitätsrisiko | Banken, ERP-Software |",
      "| Wirtschaftskrise | Hersteller sparen an Daten | Maschinenbau zyklisch | robust (Mieten laufen) |",
      "| Ausfall eines Gründers | Kapazität halbiert, Projekte verspätet | Abo-Betrieb läuft weiter | **kritisch**: Mandanten erwarten Erreichbarkeit |", ""]
open(os.path.join(B, "STRESS_TESTS.md"), "w").write("\n".join(L) + "\n")
print("written")
