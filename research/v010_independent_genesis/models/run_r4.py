import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from finmodel import summary, scenarios, stress, customers_for, profit_requirements
from candidates import C
OUT = os.path.join(os.path.dirname(__file__), "..")
rows = []
for cid, p in C.items():
    for sname, sp in scenarios(p).items():
        s = summary(sp); s.update(id=cid, block="Szenario", case=sname); rows.append(s)
    for tname, tp in stress(p).items():
        s = summary(tp); s.update(id=cid, block="Stresstest", case=tname); rows.append(s)
    from dataclasses import replace as _r
    for h in (10, 20, 30):
        s = summary(_r(p, founder_h_week=h)); s.update(id=cid, block="Zeitbudget", case=f"{h}h/Woche"); rows.append(s)
keys = ["id","name","block","case","breakeven_month","payback_month","min_cum_cash","m12_cust","m12_rev","m12_surplus","m12_hours","m36_cust","m36_rev","m36_surplus","m36_econ","m36_ftes","m60_cust","m60_rev","m60_surplus","m60_econ","m60_ftes","cum_after_tax_60"]
with open(os.path.join(OUT,"FINANCIAL_MODELS.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=keys); w.writeheader(); [w.writerow({k:r[k] for k in keys}) for r in rows]
# Skalierungstabelle
sc=[]
for cid,p in C.items():
    d=dict(id=cid,name=p.name,arpa_mrr=p.mrr)
    for t in [10_000,50_000,100_000,500_000,1_000_000]: d[f"cust_for_{t//1000}k_MRR"]=customers_for(t,p)
    for t in [20_000,50_000,100_000,250_000]:
        r=profit_requirements(p,t); d[f"profit_{t//1000}k"]= f"{r['customers']} Kd / {r['staff_fte']} FTE" if r else "nicht erreichbar"
    sc.append(d)
with open(os.path.join(OUT,"models","scaling_requirements.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(sc[0].keys())); w.writeheader(); w.writerows(sc)
# Kurzausgabe Basis
for r in rows:
    if r["case"] in ("C_Basis","10h/Woche","30h/Woche","Kombi: Preis-30% & CAC x2 & Zeit+50%"):
        print(f'{r["id"]:5} {r["case"][:12]:12} BE={r["breakeven_month"]} PB={r["payback_month"]} m36 cust={r["m36_cust"]} rev={r["m36_rev"]} surplus={r["m36_surplus"]} econ={r["m36_econ"]} fte={r["m36_ftes"]} | m60 rev={r["m60_rev"]} surplus={r["m60_surplus"]} fte={r["m60_ftes"]} cum={r["cum_after_tax_60"]}')
