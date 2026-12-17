"""Plausibilitätstests des Finanzmodells (python3 -m pytest oder python3 test_finmodel.py)."""
from dataclasses import replace
from finmodel import P, run, summary, customers_for, profit_requirements
base = P("t", setup_fee=100, mrr=100, new_per_month_y1=1, growth_new=1.0, churn_m=0.0, onboard_h=0, support_h=0,
         sales_h=0, var_cost=0, fixed_m=0, one_off=0, cac_cash=0, bad_debt=0, tax=0, months=12)
def test_linear_growth():
    out, _, _ = run(base)
    assert out[11]["customers"] == 12 and out[11]["revenue"] == 12*100 + 100
def test_zero_customers_zero_revenue():
    out, be, pb = run(replace(base, new_per_month_y1=0, one_off=500))
    assert all(r["revenue"] == 0 for r in out) and be is None and pb is None and out[-1]["cum_cash"] == -500
def test_churn_reduces():
    a = run(replace(base, churn_m=0.1))[0][-1]["customers"]; assert a < 12
def test_hiring_kicks_in():
    out, _, _ = run(replace(base, support_h=100, founder_h_week=10))
    assert out[-1]["ftes"] > 0
def test_customers_for():
    assert customers_for(10_000, base) == 100
def test_profit_req():
    r = profit_requirements(replace(base, mrr=1000, support_h=1), 20_000); assert r and r["customers"] >= 20
if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"): v(); print("ok", k)
