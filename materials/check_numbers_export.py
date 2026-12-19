#!/usr/bin/env python3
"""Compare a spreadsheet app's own recalculation with materials/sheet.py's evaluator.

Open starter/cinderwell-model.xlsx and cinderwell-review.xlsx in Numbers (or any app),
export each as CSV into one folder as model.csv/ and review.csv/ (Numbers writes one file per sheet), then:
    python3 materials/check_numbers_export.py <folder>
Values are compared at the precision the app displays them.
"""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import sheet as SH

def parse(s):
    s = s.strip()
    if s in ("TRUE", "FALSE"): return s == "TRUE"
    t = s.replace("£", "").replace(",", "").replace("x", "")
    neg = t.startswith("(") or t.startswith("-")
    t = t.strip("()-")
    pct = t.endswith("%"); t = t.rstrip("%")
    try: v = float(t)
    except ValueError: return s
    v = -v if neg else v
    return v / 100 if pct else v

def compare(folder, wb, name):
    ev = SH.evaluate(wb); n = bad = 0
    for sheet in wb:
        rows = list(csv.reader(open(os.path.join(folder, f"{name}.csv", f"{sheet}-Table 1.csv"), encoding="utf-8-sig")))
        for addr, v in wb[sheet]["cells"].items():
            if not (isinstance(v, str) and v.startswith("=")): continue
            m = re.match(r"([A-Z]+)(\d+)", addr); r, c = int(m.group(2)) - 1, SH.coln(m.group(1)) - 1
            got = parse(rows[r][c]) if r < len(rows) and c < len(rows[r]) else None
            want = ev[(sheet, addr)]; n += 1
            if isinstance(want, bool) or isinstance(want, str): same = got == want
            else:
                shown = rows[r][c]; dec = len(shown.split(".")[1].rstrip("%x)")) if "." in shown else 0
                tol = 0.51 * 10 ** -dec * (0.01 if shown.endswith("%") else 1)   # half a unit of what the app displays
                same = isinstance(got, float) and abs(got - want) <= tol
            if not same:
                bad += 1
                if bad <= 8: print(f"  {name} {sheet}!{addr}: app {rows[r][c] if got is not None else None!r}, evaluator {want!r}")
    print(f"{name}: {n} formula cells, {bad} differ")
    return bad

if __name__ == "__main__":
    d = sys.argv[1]
    sys.exit(1 if compare(d, SH.WORKBOOK, "model") + compare(d, SH.PLANTED, "review") else 0)
