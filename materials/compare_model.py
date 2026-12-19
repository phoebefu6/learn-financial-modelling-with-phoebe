#!/usr/bin/env python3
"""Check the page's JavaScript (assets/model-live.js) against cinderwell.py and sheet.py.

python3 materials/compare_model.py           every check; exit 1 if anything differs
python3 materials/compare_model.py --plant   runs the same checks with the JS fee changed; must fail
"""
import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
ROOT = os.path.dirname(H)
import cinderwell as CW, sheet as SH

JS = r'''
globalThis.window = globalThis;
eval(require("fs").readFileSync(process.env.DATA, "utf8"));
let src = require("fs").readFileSync(process.env.LIVE, "utf8");
if (process.env.PLANT) src = src.replace("d.price * (1 - d.fee) - d.cost, c = d.cash0", "d.price * (1 - d.fee * 1.01) - d.cost, c = d.cash0");
eval(src);
const M = MODEL, C = CINDERWELL, out = {};
out.answers = M.answers();
out.fixes = M.singleFixes();
out.trap = M.churnTrap(0.5);
out.sens = M.sensitivity();
out.grid = M.grid().map(g => [g.d, g.ok, g.low]);
out.scen = {}; for (const s in C.scenarios) out.scen[s] = M.verdict(C.scenarios[s]);
out.sheet = {};
for (const wbn of ["clean", "planted"]) for (const sc of [1, 2, 3]) {
  const get = M.evaluator(C.sheet[wbn], {"Inputs!C4": sc}), vals = {};
  for (const sh in C.sheet[wbn]) for (const a in C.sheet[wbn][sh].cells) { const v = get(sh, a); vals[sh + "!" + a] = (typeof v === "number" && isNaN(v)) ? "NaN" : v; }
  out.sheet[wbn + sc] = vals;
}
out.r1c1 = M.r1c1("=IF(F$3=1,Inputs!$C$13,E21)", "F20");
out.refs = M.refsOf("=MIN(Calculations!E21:G21)+C4", "Outputs");
process.stdout.write(JSON.stringify(out));
'''

def close(a, b):
    if isinstance(a, bool) or isinstance(b, bool) or isinstance(a, str) or isinstance(b, str) or a is None or b is None: return a == b
    return abs(a - b) <= 1e-6 * max(1, abs(b))

def main(plant=False):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f: f.write(JS); path = f.name
    env = dict(os.environ, DATA=f"{ROOT}/assets/model-data.js", LIVE=f"{ROOT}/assets/model-live.js", **({"PLANT": "1"} if plant else {}))
    js = json.loads(subprocess.run(["node", path], capture_output=True, text=True, env=env, check=True).stdout); os.unlink(path)
    bad = []
    if js["answers"] != CW.answers(): bad.append(("answers", js["answers"], CW.answers()))
    if js["fixes"] != CW.single_fixes(): bad.append(("fixes", js["fixes"], CW.single_fixes()))
    t = CW.churn_trap()
    bad += [("trap " + k, js["trap"][k], t[k]) for k in t if not close(js["trap"][k], t[k])]
    s = CW.sensitivity()
    bad += [("sens", a, b) for ra, rb in zip(js["sens"]["low"], s["low"]) for a, b in zip(ra, rb) if not close(a, b)]
    g = CW.grid(); n_grid = len(g)
    for (d, ok, low), p in zip(js["grid"], g):
        if ok != p["ok"] or not close(low, p["low"]) or any(d[k] != p[k] for k in d): bad.append(("grid", d, p))
    for sc, d in CW.SCENARIOS.items():
        v = CW.verdict(d)
        bad += [(f"scenario {sc} {k}", js["scen"][sc][k], v[k]) for k in v if not close(js["scen"][sc][k], v[k])]
    n_cells = 0
    for wbn, wb in (("clean", SH.WORKBOOK), ("planted", SH.PLANTED)):
        for sc in (1, 2, 3):
            pv = SH.evaluate(wb, {("Inputs", "C4"): sc})
            for (sh, a), v in pv.items():
                n_cells += 1
                if not close(js["sheet"][wbn + str(sc)][f"{sh}!{a}"], v): bad.append((f"{wbn}{sc} {sh}!{a}", js["sheet"][wbn + str(sc)][f"{sh}!{a}"], v))
    if js["r1c1"] != SH.r1c1("=IF(F$3=1,Inputs!$C$13,E21)", "F20"): bad.append(("r1c1", js["r1c1"], SH.r1c1("=IF(F$3=1,Inputs!$C$13,E21)", "F20")))
    if js["refs"] != ["Calculations!E21", "Calculations!F21", "Calculations!G21", "Outputs!C4"]: bad.append(("refs", js["refs"], None))
    print(f"answers, single fixes, churn trap, 25 sensitivity cells, {n_grid} grid runs, 3 scenarios, {n_cells} sheet cells (2 workbooks x 3 scenarios): {len(bad)} differ")
    for b in bad[:8]: print("  ", b)
    return not bad

if __name__ == "__main__":
    plant = "--plant" in sys.argv
    ok = main(plant)
    sys.exit(0 if ok else 1)
