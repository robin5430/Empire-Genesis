"""Generisches Monatsmodell (60 Monate) für Top-Kandidaten. Alle Parameter sind Annahmen (A),
ausser sie verweisen in FINANCIAL_ASSUMPTIONS.md auf eine Quelle. Keine Prognose – Szenariorechnung."""
from dataclasses import dataclass, replace, asdict
import math

@dataclass
class P:
    name: str
    setup_fee: float          # CHF einmalig je Neukunde
    mrr: float                # CHF/Monat je Kunde (ARPA)
    new_per_month_y1: float   # Neukunden/Monat im Jahr 1 (Mittel)
    growth_new: float         # jährliches Wachstum der Neukundenrate (Faktor)
    churn_m: float            # monatliche Abwanderung
    onboard_h: float          # Gründerstunden je Neukunde (Setup, Datenaufnahme)
    support_h: float          # Stunden/Kunde/Monat (Betrieb, Support, Abrechnung)
    sales_h: float            # Vertriebsstunden je gewonnenem Kunden
    var_cost: float           # CHF/Kunde/Monat (Hosting, API, Zahlungsgebühren)
    fixed_m: float            # CHF/Monat fix (Software, Versicherung, Buchhaltung)
    one_off: float            # CHF Startkosten
    cac_cash: float           # CHF bar je Neukunde (Werbung, Events, Provision)
    bad_debt: float = 0.01    # Anteil Zahlungsausfall
    founder_h_week: float = 20  # gemeinsames Zeitbudget
    wage_h: float = 60.0      # marktgerechter Gründerlohn/Stunde (Opportunitätskosten, A)
    hire_cost_m: float = 9000 # Vollkosten 1 FTE/Monat (A, CH-Lohn ~ 85-95k + Sozialabgaben)
    fte_h_m: float = 150      # produktive Stunden je FTE/Monat
    tax: float = 0.15         # effektiver Gewinnsteuersatz GmbH (A, kantonsabhängig 12-21 %)
    months: int = 60

def run(p: P):
    cust = 0.0; out = []; cum = -p.one_off; be = None; payback = None
    for m in range(1, p.months+1):
        yr = (m-1)//12
        new = p.new_per_month_y1 * (p.growth_new ** yr)
        churned = cust * p.churn_m
        cust = cust + new - churned
        rev = new*p.setup_fee + cust*p.mrr
        rev_net = rev*(1-p.bad_debt)
        var = cust*p.var_cost + new*p.cac_cash
        hours = new*(p.onboard_h+p.sales_h) + cust*p.support_h
        cap = p.founder_h_week*4.33
        excess = max(0.0, hours-cap)
        ftes = math.ceil(excess/(p.fte_h_m*0.5))*0.5 if excess > 0 else 0  # Teilzeit in 50-%-Schritten
        staff = ftes*p.hire_cost_m
        founder_hours_used = min(hours, cap)
        op_before_founder = rev_net - var - p.fixed_m - staff          # Überschuss vor Gründerlöhnen
        econ = op_before_founder - founder_hours_used*p.wage_h          # wirtschaftlicher Gewinn
        tax = max(0.0, op_before_founder)*p.tax                         # vereinfachend: Gründer ohne Lohn
        after_tax = op_before_founder - tax
        cum += after_tax
        if be is None and op_before_founder > 0 and m > 1: be = m
        if payback is None and cum >= 0: payback = m
        out.append(dict(month=m, customers=round(cust,1), new=round(new,2), revenue=round(rev,0), surplus_before_founder=round(op_before_founder,0),
                        economic_profit=round(econ,0), after_tax=round(after_tax,0), cum_cash=round(cum,0), hours_needed=round(hours,0), ftes=ftes))
    return out, be, payback

def summary(p: P):
    out, be, payback = run(p)
    y = lambda m: out[m-1]
    min_cash = min(r["cum_cash"] for r in out)
    return dict(name=p.name, breakeven_month=be, payback_month=payback, min_cum_cash=min_cash,
        m12_cust=y(12)["customers"], m12_rev=y(12)["revenue"], m12_surplus=y(12)["surplus_before_founder"], m12_hours=y(12)["hours_needed"],
        m36_cust=y(36)["customers"], m36_rev=y(36)["revenue"], m36_surplus=y(36)["surplus_before_founder"], m36_econ=y(36)["economic_profit"], m36_ftes=y(36)["ftes"],
        m60_cust=y(60)["customers"], m60_rev=y(60)["revenue"], m60_surplus=y(60)["surplus_before_founder"], m60_econ=y(60)["economic_profit"], m60_ftes=y(60)["ftes"],
        cum_after_tax_60=y(60)["cum_cash"])

def scenarios(base: P):
    """A-E gemäss Auftrag. Faktoren sind Annahmen."""
    return {
        "A_Scheitern": replace(base, new_per_month_y1=0.0, growth_new=1.0),
        "B_Schwach": replace(base, new_per_month_y1=base.new_per_month_y1*0.35, mrr=base.mrr*0.8, setup_fee=base.setup_fee*0.8, support_h=base.support_h*1.5, churn_m=base.churn_m*1.5),
        "C_Basis": base,
        "D_Erfolg": replace(base, new_per_month_y1=base.new_per_month_y1*1.8, growth_new=base.growth_new*1.15, churn_m=base.churn_m*0.7),
        "E_Aussergewoehnlich": replace(base, new_per_month_y1=base.new_per_month_y1*3.0, growth_new=base.growth_new*1.4, churn_m=base.churn_m*0.5, mrr=base.mrr*1.2),
    }

def stress(base: P):
    return {
        "Basis": base,
        "Entwicklung+50%": replace(base, one_off=base.one_off*1.5, onboard_h=base.onboard_h*1.5),
        "Zeitaufwand+50%": replace(base, onboard_h=base.onboard_h*1.5, support_h=base.support_h*1.5, sales_h=base.sales_h*1.5),
        "Preis-30%": replace(base, mrr=base.mrr*0.7, setup_fee=base.setup_fee*0.7),
        "CAC x2": replace(base, cac_cash=max(base.cac_cash*2, 200), sales_h=base.sales_h*2),
        "Churn x2": replace(base, churn_m=base.churn_m*2),
        "API/Hosting x3": replace(base, var_cost=base.var_cost*3),
        "Gruenderausfall (10h/Woche)": replace(base, founder_h_week=10),
        "Kombi: Preis-30% & CAC x2 & Zeit+50%": replace(base, mrr=base.mrr*0.7, setup_fee=base.setup_fee*0.7, cac_cash=max(base.cac_cash*2,200), sales_h=base.sales_h*3, onboard_h=base.onboard_h*1.5, support_h=base.support_h*1.5),
    }

def customers_for(target_mrr, p: P):
    return math.ceil(target_mrr / p.mrr)

def profit_requirements(p: P, target_profit):
    """Kunden, damit Überschuss vor Gründerlöhnen = Ziel, inkl. Personal für Support (stationär, ohne Akquise)."""
    per_cust = p.mrr*(1-p.bad_debt) - p.var_cost - p.support_h/p.fte_h_m*p.hire_cost_m
    if per_cust <= 0: return None
    # Overhead-Annahme: ab 100 Kunden 1 Vertrieb + 1 Entwicklung FTE je 500 Kunden
    for n in range(1, 2_000_000, 10):
        overhead = p.fixed_m + (math.ceil(n/500)*2*p.hire_cost_m if n >= 100 else 0)
        if n*per_cust - overhead >= target_profit:
            staff = math.ceil(n*p.support_h/p.fte_h_m) + (math.ceil(n/500)*2 if n >= 100 else 0)
            return dict(customers=n, staff_fte=staff)
    return None
