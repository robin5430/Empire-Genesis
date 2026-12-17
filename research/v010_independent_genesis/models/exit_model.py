"""Exit-Rechner: Welche Kennzahlen braucht ein Verkaufspreis X? Multiples aus R_F (E3), alles Szenario, keine Prognose."""
import os
B = os.path.join(os.path.dirname(__file__), "..")
PRICES = [500_000, 1_000_000, 5_000_000, 10_000_000, 25_000_000]
ARR_MULT = {"konservativ 1.5x ARR": 1.5, "Planung 2x ARR (R_F-Empfehlung)": 2.0, "gut 3x ARR (Aventis-Median <USD5m: 2.6–3.3x)": 3.0, "SaaS-Capital-Index bootstrapped 4.8x": 4.8}
EBITDA_MULT = {"KMU CH 4x": 4.0, "KMU CH 5.5x (KMU-Portal-Beispiel EBIT)": 5.5, "7x": 7.0}
TX_COST = 0.07; EARNOUT = 0.30
L = ["# Exit-Rechenmodell (aus models/exit_model.py)", "",
     f"Annahmen: Transaktionskosten {TX_COST:.0%} (Berater, Recht; A), Earn-out-Anteil {EARNOUT:.0%} (R_F: 20–40 % üblich), Schulden 0.", "",
     "## Benötigter wiederkehrender Jahresumsatz (ARR) je Zielpreis", "", "| Zielpreis CHF | " + " | ".join(ARR_MULT) + " |", "|---|" + "---|"*len(ARR_MULT)]
for p in PRICES: L.append(f"| {p:,.0f} | " + " | ".join(f"{p/m:,.0f}" for m in ARR_MULT.values()) + " |")
L += ["", "## Benötigtes EBITDA (nach marktgerechtem Geschäftsführerlohn!) je Zielpreis", "", "| Zielpreis CHF | " + " | ".join(EBITDA_MULT) + " |", "|---|" + "---|"*len(EBITDA_MULT)]
for p in PRICES: L.append(f"| {p:,.0f} | " + " | ".join(f"{p/m:,.0f}" for m in EBITDA_MULT.values()) + " |")
L += ["", "## Vom Kaufpreis zum Geld der Gründer (je Gründer bei 50/50, Share Deal GmbH/AG)", "",
      "| Kaufpreis | nach Transaktionskosten | davon bei Closing (70 %) | Earn-out (30 %, unsicher) | je Gründer bei Closing |", "|---|---|---|---|---|"]
for p in PRICES:
    net = p*(1-TX_COST); L.append(f"| {p:,.0f} | {net:,.0f} | {net*(1-EARNOUT):,.0f} | {net*EARNOUT:,.0f} | {net*(1-EARNOUT)/2:,.0f} |")
L += ["", "**Steuern:** Der Verkauf von Anteilen aus dem Privatvermögen ist in der Schweiz grundsätzlich als privater Kapitalgewinn steuerfrei. Es gibt aber Ausnahmen, etwa die indirekte Teilliquidation, die Transponierung oder den gewerbsmässigen Wertschriftenhandel. Diese Aussage beruht auf allgemeinem Wissen und ist **nicht verifiziert [NV]**, also vor jedem Verkauf mit einer Steuerberatung zu prüfen. Beim Verkauf einer **Einzelfirma oder einfachen Gesellschaft** ist der Liquidationsgewinn dagegen einkommens- und AHV-pflichtig. Das ist ein starkes Argument, vor einem Verkauf eine GmbH/AG zu haben.",
      "", "**Unternehmenswert ≠ Nettovermögen:** Ein Kaufpreis von 1 Mio. ergibt bei 50/50 nach Kosten und vor einem unsicheren Earn-out ca. CHF 325'000 je Gründer bei Closing."]
open(os.path.join(B, "models", "exit_tables.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L[:14]))
