"""R2 Initial Screening – reproduzierbar. Alle Inputs = Annahmen (A), siehe ideas.py."""
import csv, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ideas import I
OUT = os.path.join(os.path.dirname(__file__), "..")

def capscore(c):
    return 5 if c <= 500 else 4 if c <= 3000 else 3 if c <= 5000 else 1 if c <= 20000 else 0

W = dict(need=4, side=3, rec=2, scale=2, fit=2, moat=2, cap=2)  # max 17*5 = 85
def r2(row):
    sec, name, cust, model, cap, side, rec, scale, fit, moat, need, excl = row
    raw = need*W["need"] + side*W["side"] + rec*W["rec"] + scale*W["scale"] + fit*W["fit"] + moat*W["moat"] + capscore(cap)*W["cap"]
    return round(raw / 85 * 100, 1)

rows = []
for i, r in enumerate(I, 1):
    rows.append(dict(id=f"I{i:03d}", sector=r[0], name=r[1], customer=r[2], model=r[3], min_capital_chf=r[4],
        sidejob=r[5], recurring=r[6], scalability=r[7], founder_fit=r[8], moat=r[9], demand_prior=r[10],
        exclusion=r[11], r2_score=r2(r), evidence="A"))
# Sekundäre Regel: Nebenberuf <=1 oder Bedarf <=1 => Ausschluss (DEM/TIME)
for x in rows:
    if not x["exclusion"]:
        if x["sidejob"] <= 1: x["exclusion"] = "TIME"
        elif x["demand_prior"] <= 1: x["exclusion"] = "DEM"
alive = sorted([x for x in rows if not x["exclusion"]], key=lambda x: -x["r2_score"])
BENCH = ["I040","I054"]  # Pflichtvergleich V005-V007 (Building Intelligence, Industrial Data) – erzwungen aufgenommen
top50 = {x["id"] for x in alive[:50]} | set(BENCH)
for x in rows:
    x["r2_status"] = "EXCLUDED" if x["exclusion"] else ("TOP50_BENCHMARK" if x["id"] in BENCH else "TOP50" if x["id"] in top50 else "BELOW_CUTOFF")
with open(os.path.join(OUT, "MASTER_IDEA_DATABASE.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
reasons = {"CAP":">5'000 CHF Pflichtkapital","TIME":"Nicht neben 2 Vollzeitjobs machbar (Präsenz/Pikett während Arbeitszeit)",
 "LIC":"Bewilligung/Qualifikation fehlt","LIAB":"Unbeherrschbare Haftung","HYPE":"Kurzfristiger Hype, keine Differenzierung",
 "DEP":"Dauerhaft gründerabhängig (Stundenverkauf), kein Unternehmenswert","DEM":"Keine plausible zahlende Nachfrage","LEGAL":"Rechtlich heikel"}
with open(os.path.join(OUT, "ELIMINATION_LOG.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id","name","round","reason_code","reason","r2_score"])
    for x in rows:
        if x["exclusion"]: w.writerow([x["id"], x["name"], "R2", x["exclusion"], reasons[x["exclusion"]], x["r2_score"]])
    for x in alive[50:]:
        if x["id"] in BENCH: continue
        w.writerow([x["id"], x["name"], "R2", "CUTOFF", f"Score {x['r2_score']} unter Top-50-Schwelle {alive[49]['r2_score']}", x["r2_score"]])
print("total", len(rows), "excluded", sum(1 for x in rows if x["exclusion"]), "alive", len(alive), "cutoff", alive[49]["r2_score"])
for x in alive[:50]: print(x["id"], x["r2_score"], x["name"])
