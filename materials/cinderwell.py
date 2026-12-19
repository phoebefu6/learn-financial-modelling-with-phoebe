#!/usr/bin/env python3
"""Cinderwell: the constructed plant-subscription model behind every exercise.

python3 materials/cinderwell.py          writes assets/model-data.js, prints the key numbers
python3 materials/cinderwell.py --json   prints only the key numbers, as JSON (used by compare_model.py)

No randomness. Expected values throughout (a subscriber count may be fractional; pages round for display).
Independent of assets/model-live.js; compare_model.py checks that both agree.
"""
import itertools, json, os, sys

H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
MONTHS = 24

BASE = dict(spend=30000, cac=60, churn=0.06, price=24, cost=13, fee=0.03, fixed=18000, cash0=400000)
SCENARIOS = {
    "low":  dict(BASE, cac=75, churn=0.08, cost=14),
    "base": dict(BASE),
    "high": dict(BASE, cac=50, churn=0.045, price=26, cost=12.5),
}
# the exercise grid: one choice per driver
GRID = {
    "price": [20, 24, 28],
    "churn": [0.04, 0.06, 0.08],
    "cac":   [50, 60, 75],
    "spend": [20000, 30000, 45000],
    "cost":  [11, 13],
}
BAR = dict(ltv_cac=3.0, payback=6.0)   # and cash never below zero in 24 months


def run(d, months=MONTHS):
    """month-by-month operating model built from cohorts. Returns lists indexed 0..months-1."""
    new = d["spend"] / d["cac"]
    active, revenue, contrib, cash, cohorts = [], [], [], [], []
    c = d["cash0"]
    unit = d["price"] * (1 - d["fee"]) - d["cost"]          # contribution per subscriber per month
    for t in range(months):
        # every cohort that signed up in month s <= t still has new * (1-churn)^(t-s) subscribers
        a = sum(new * (1 - d["churn"]) ** (t - s) for s in range(t + 1))
        active.append(a)
        revenue.append(a * d["price"])
        contrib.append(a * unit)
        c = c + a * unit - d["spend"] - d["fixed"]
        cash.append(c)
    return dict(new=new, active=active, revenue=revenue, contrib=contrib, cash=cash, unit=unit)


def units(d):
    unit = d["price"] * (1 - d["fee"]) - d["cost"]
    ltv = unit / d["churn"]
    return dict(unit=unit, payback=d["cac"] / unit if unit > 0 else float("inf"),
                ltv=ltv, ltv_cac=ltv / d["cac"])


def verdict(d):
    u, r = units(d), run(d)
    low = min(r["cash"])
    ok = u["ltv_cac"] >= BAR["ltv_cac"] - 1e-9 and u["payback"] <= BAR["payback"] + 1e-9 and low >= 0
    return dict(ok=ok, low=low, low_month=r["cash"].index(low) + 1, end=r["cash"][-1], **u)


def grid():
    keys = list(GRID)
    out = []
    for combo in itertools.product(*(GRID[k] for k in keys)):
        d = dict(BASE, **dict(zip(keys, combo)))
        v = verdict(d)
        out.append(dict(zip(keys, combo), **{k: v[k] for k in ("ok", "low", "ltv_cac", "payback")}))
    return out


def churn_trap(annual=0.5):
    """an annual cancellation rate divided by 12, against the right monthly rate"""
    wrong = annual / 12
    right = 1 - (1 - annual) ** (1 / 12)
    rw = run(dict(BASE, churn=wrong)); rr = run(dict(BASE, churn=right))
    return dict(annual=annual, wrong=wrong, right=right,
                rev_wrong=sum(rw["revenue"]), rev_right=sum(rr["revenue"]),
                active_wrong=rw["active"][-1], active_right=rr["active"][-1],
                kept_wrong=(1 - wrong) ** 12, kept_right=(1 - right) ** 12)


def sensitivity():
    """lowest cash in 24 months, price by monthly cancellation rate, everything else at base"""
    prices, churns = [20, 22, 24, 26, 28], [0.04, 0.05, 0.06, 0.07, 0.08]
    return dict(prices=prices, churns=churns,
                low=[[min(run(dict(BASE, price=p, churn=c))["cash"]) for p in prices] for c in churns])


def key_numbers():
    r = run(BASE)
    g = grid()
    return dict(
        base=dict(units(BASE), new=r["new"], active_m12=r["active"][11], active_m24=r["active"][23],
                  revenue_m1=r["revenue"][0], revenue_m24=r["revenue"][23], revenue_total=sum(r["revenue"]),
                  low=min(r["cash"]), low_month=r["cash"].index(min(r["cash"])) + 1, end=r["cash"][-1],
                  steady=r["new"] / BASE["churn"]),
        scenarios={k: dict(verdict(v)) for k, v in SCENARIOS.items()},
        grid_size=len(g), grid_pass=sum(x["ok"] for x in g),
        grid_pass_list=[{k: x[k] for k in GRID} for x in g if x["ok"]],
        trap=churn_trap(), sens=sensitivity(),
    )


def single_fixes():
    """from the base case, which single grid change clears the bar"""
    return {k: [v for v in vals if verdict(dict(BASE, **{k: v}))["ok"]] for k, vals in GRID.items()}


def answers():
    """the five questions in the unit-economics exercise (session 4)"""
    p20 = verdict(dict(BASE, price=20))
    fixes = single_fixes()
    return dict(
        base_ltv_cac=round(units(BASE)["ltv_cac"], 2),
        cannot_fix=[k for k, v in fixes.items() if not v],
        price20_low_month=p20["low_month"], price20_low=round(p20["low"]),
        churn8_prices_pass=sum(verdict(dict(BASE, churn=0.08, price=p))["ok"] for p in GRID["price"]),
        cac75_payback=round(units(dict(BASE, cac=75))["payback"], 1),
    )


def write():
    import sheet
    data = dict(months=MONTHS, base=BASE, scenarios=SCENARIOS, grid=GRID, bar=BAR,
                expect=dict(key_numbers(), answers=answers(), fixes=single_fixes()), sheet=sheet.export())
    with open(f"{ROOT}/assets/model-data.js", "w") as f:
        f.write("// Cinderwell, constructed for teaching. Written by materials/cinderwell.py; do not edit.\n")
        f.write("window.CINDERWELL = " + json.dumps(data, separators=(",", ":")) + ";\n")


if __name__ == "__main__":
    k = key_numbers()
    if "--json" in sys.argv:
        print(json.dumps(k)); sys.exit()
    write()
    print(json.dumps({x: k[x] for x in k if x != "grid_pass_list"}, indent=1, default=lambda v: round(v, 4)))
    print("answers", answers()); print("single fixes", single_fixes())
