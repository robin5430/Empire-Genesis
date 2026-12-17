"""Finales 100-Punkte-Scoring (R4-R8) + Sensitivität. Scores 0-5 sind SUBJEKTIVE Bewertungen auf Basis
der Recherche (E3) – keine Erfolgswahrscheinlichkeiten. Unbekannt (U) wird mit max. 2 bewertet."""
import csv, os, itertools
OUT = os.path.join(os.path.dirname(__file__), "..")
CRIT = ["bedarf","zahlung","gewinn","nebenberuf","kapital","skalierung","moat","akquise","exit","zukunft"]
W_BASE = dict(bedarf=15,zahlung=10,gewinn=10,nebenberuf=10,kapital=10,skalierung=10,moat=10,akquise=10,exit=10,zukunft=5)
# id: (scores..., evidenz 0-5, Kurzbegründung)
S = {
"I237":(4,4,4,1,4,3,2,1,2,4, 3,"Red Team R_H: Honorare 4-5 % Mietertrag bzw. CHF 350-500/Einheit+Grundgebühr belegt; ABER Arbeit werktags, Mandate jederzeit kündbar (Art. 404 OR), Bewy (ZH, KI-first, Venture Kick 04/2026) besetzt exakt das Modell, keine Referenzen"),
"I239":(2,2,3,5,4,4,3,2,3,4, 2,"Neue Pflicht ab 20.01.2027 aber digitale Anleitung optional; PDF auf Website kann genügen; Enterprise-Konkurrenz"),
"I054":(3,3,3,4,5,3,2,3,2,3, 2,"Händler verlangen ETIM+BMEcat; bezahlter Servicemarkt (ITEK) belegt; Remote-Batcharbeit; geringe Barriere"),
"I040":(2,2,2,4,5,2,1,2,1,3, 2,"Schmerz liegt beim Bauherrn, Leistung im Installateurpreis enthalten; CADMEC/ShareDoc besetzen Plattform"),
"I049":(2,2,3,4,4,4,1,2,3,3, 2,"Gut finanzierte CMMS (MaintainX, Limble), NIV-Erinnerung durch Netzbetreiber, ERP-Module"),
"I020":(4,3,2,2,3,2,2,2,1,3, 2,"Echter Fristtreiber 2027, aber Gründer ohne Sicherheits-Qualifikation; Haftung; Pilz/TÜV/Suva"),
"I238":(3,3,2,2,5,2,2,3,1,2, 2,"S7-300-Abkündigung 01.10.2025 real; vor-Ort-Arbeit in Betrieben; zeitlich begrenzte Welle"),
"I023":(4,4,3,3,2,3,2,3,2,3, 2,"Bezahlter Markt (Radwell/CVC), Gründerfit; Lagerkapital, Fälschungs-/Gewährleistungsrisiko"),
"I058":(3,2,2,5,5,2,1,3,1,3, 2,"DIY-Tools ab CHF 29 (Mietpult), Service regional, saisonal"),
"I070":(3,1,1,4,5,2,1,2,3,3, 2,"CHF 27-78/Einheit/Jahr, Netzbetreiber bündeln günstig; Regeln ändern jährlich"),
"I141":(3,3,2,5,5,3,2,2,2,3, 2,"Inserate CHF 250-420, kein Spezialportal gefunden; Henne-Ei vs jobs.ch; Mangelindex fiel 2025"),
"I217":(2,2,1,5,5,1,1,3,1,2, 1,"Kleiner CH-Markt, offizielle Vorlagen gratis"),
"I204":(3,3,2,4,5,3,2,2,2,3, 2,"Bedarf plausibel, SaaS-Tools ab 50 EUR/Mt existieren; Vertrieb an KMU-Maschinenbauer schwer"),
"I060":(2,2,1,4,5,2,2,2,1,3, 1,"Unrecherchiert (U); Verwaltungen/Bewerter bieten es an"),
"I200":(2,2,2,4,4,3,3,1,2,4, 1,"Unrecherchiert (U); Datenzugang zu GLT schwierig"),
}
def total(sc, W):
    return round(sum(sc[i]/5*W[c] for i,c in enumerate(CRIT)), 1)
def ranking(W):
    return sorted(S, key=lambda k: -total(S[k], W))
VARIANTS = {
 "Basis (Auftrag)": W_BASE,
 "Gleichgewichtet": {c:10 for c in CRIT},
 "Cash-first (Bedarf/Zahlung/Nebenberuf hoch)": dict(W_BASE, bedarf=20, zahlung=15, nebenberuf=15, skalierung=5, exit=5, zukunft=5, moat=5),
 "Exit-first (Skalierung/Moat/Exit hoch)": dict(W_BASE, skalierung=15, moat=15, exit=15, nebenberuf=5, kapital=5),
 "Ohne Nebenberuf-Kriterium": dict(W_BASE, nebenberuf=0),
 "Evidenz-gewichtet (Score x Evidenz/5)": None,
}
rows=[]
for k,v in S.items():
    r=dict(id=k, evidence=v[10], rationale=v[11], **{c:v[i] for i,c in enumerate(CRIT)})
    for name,W in VARIANTS.items():
        r[name] = round(total(v,W_BASE)*v[10]/5,1) if W is None else total(v,W)
    rows.append(r)
rows.sort(key=lambda r:-r["Basis (Auftrag)"])
with open(os.path.join(OUT,"FINAL_SCORECARD.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("Rang je Gewichtung:")
for name,W in VARIANTS.items():
    order = sorted(rows, key=lambda r:-r[name])
    print(f"{name:45}", " > ".join(f'{r["id"]}({r[name]})' for r in order[:6]))
# Robustheit: Zufällige Gewichtungen +-50 %
import random; random.seed(42); wins={}
for _ in range(5000):
    W={c:W_BASE[c]*random.uniform(0.5,1.5) for c in CRIT}
    top=ranking(W)[0]; wins[top]=wins.get(top,0)+1
print("Monte-Carlo Platz 1 (5000 Gewichtungen ±50 %):", sorted(wins.items(), key=lambda x:-x[1]))
