#!/usr/bin/env python3
"""The Cinderwell workbook, defined once.

WORKBOOK  the clean model: Inputs, Calculations, Outputs, Checks (real Excel formulas)
PLANTED   the same workbook with six planted mistakes (session 6)
evaluate(wb, overrides)  a small formula evaluator for exactly the functions used here
write_xlsx(...)          the starter workbooks (openpyxl)

python3 materials/sheet.py   writes starter/*.xlsx and *.csv, checks the sheet against cinderwell.run()
"""
import copy, csv, json, math, os, re, sys

H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
ROOT = os.path.dirname(H)
import cinderwell as CW

M = CW.MONTHS
FIRST = 5                                    # column E is month 1


def col(n):
    s = ""
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def coln(s):
    n = 0
    for ch in s: n = n * 26 + ord(ch) - 64
    return n


MCOLS = [col(FIRST + i) for i in range(M)]   # E .. AB
LAST = MCOLS[-1]

# ---------------------------------------------------------------- the workbook
# each sheet: {"rows": {row: (label, unit, kind)}, "cells": {addr: value or "=formula"}}
# kind: input | calc | output | check | head  (drives the colour key, in the page and in the xlsx)

DRIVERS = [  # row, key, label, unit, format
    (6, "spend", "Marketing spend", "£ per month", "money"),
    (7, "cac", "Cost to win one subscriber (CAC)", "£ per new subscriber", "money2"),
    (8, "churn", "Monthly cancellation rate", "share of subscribers per month", "pct"),
    (9, "price", "Price per box", "£ per subscriber per month", "money2"),
    (10, "cost", "Cost per box: plants, box, delivery", "£ per subscriber per month", "money2"),
    (11, "fee", "Payment fee", "share of price", "pct"),
    (12, "fixed", "Fixed costs", "£ per month", "money"),
    (13, "cash0", "Cash at the start", "£", "money"),
]
BAR_ROWS = [(16, "ltv_cac", "LTV to CAC, at least", "times", "x"), (17, "payback", "Months to earn back CAC, at most", "months", "num1"),
            (18, "cash_floor", "Lowest cash, at least", "£", "money")]


def build():
    wb = {}
    # Inputs
    rows, cells, fmt = {}, {}, {}
    cells["B1"] = "Cinderwell model: Inputs"
    cells["B2"] = "Blue cells are inputs. Change only blue cells. Column C is what the model uses."
    for a, v in zip("BCDEFG", ["Driver", "Used by the model", "Unit", "Low", "Base", "High"]): cells[f"{a}3"] = v
    rows[4] = ("Scenario: 1 low, 2 base, 3 high", "number", "input"); cells["B4"] = rows[4][0]; cells["C4"] = 2; cells["D4"] = "number"; fmt["C4"] = "int"
    for r, k, lab, unit, f in DRIVERS:
        rows[r] = (lab, unit, "calc")
        cells[f"B{r}"], cells[f"D{r}"] = lab, unit
        cells[f"C{r}"] = f"=CHOOSE($C$4,E{r},F{r},G{r})"
        for c, sc in zip("EFG", ["low", "base", "high"]):
            cells[f"{c}{r}"] = CW.SCENARIOS[sc][k]; fmt[f"{c}{r}"] = f
        fmt[f"C{r}"] = f
    cells["B15"] = "The bar a plan must clear"
    bar = dict(ltv_cac=CW.BAR["ltv_cac"], payback=CW.BAR["payback"], cash_floor=0)
    for r, k, lab, unit, f in BAR_ROWS:
        rows[r] = (lab, unit, "input"); cells[f"B{r}"], cells[f"C{r}"], cells[f"D{r}"] = lab, bar[k], unit; fmt[f"C{r}"] = f
    wb["Inputs"] = dict(rows=rows, cells=cells, fmt=fmt, inputs={"C4", *[f"{c}{r}" for r, *_ in DRIVERS for c in "EFG"], "C16", "C17", "C18"})

    # Calculations: one formula per row, copied across 24 months
    rows, cells, fmt = {}, {}, {}
    cells["B1"] = "Cinderwell model: Calculations (24 months, one formula per row)"
    cells["B3"], cells["C3"], cells["D3"] = "Line", "Unit", "24-month total"
    I = "Inputs!"
    lines = [  # row, label, unit, formula with {c} this column, {p} previous column, total?, format
        (3, "Month", "number", None, False, "int"),
        (5, "New subscribers", "people", f"={I}$C$6/{I}$C$7", True, "num1"),
        (6, "Subscribers at start of month", "people", "=IF({c}$3=1,0,{p}9)", False, "num1"),
        (7, "Cancellations", "people", f"={{c}}6*{I}$C$8", True, "num1"),
        (9, "Subscribers at end of month", "people", "={c}6-{c}7+{c}5", False, "num1"),
        (11, "Revenue", "£", f"={{c}}9*{I}$C$9", True, "money"),
        (12, "Payment fees", "£", f"={{c}}11*{I}$C$11", True, "money"),
        (13, "Box costs", "£", f"={{c}}9*{I}$C$10", True, "money"),
        (14, "Contribution", "£", "={c}11-{c}12-{c}13", True, "money"),
        (16, "Marketing spend", "£", f"={I}$C$6", True, "money"),
        (17, "Fixed costs", "£", f"={I}$C$12", True, "money"),
        (18, "Cash flow", "£", "={c}14-{c}16-{c}17", True, "money"),
        (20, "Cash at start of month", "£", f"=IF({{c}}$3=1,{I}$C$13,{{p}}21)", False, "money"),
        (21, "Cash at end of month", "£", "={c}20+{c}18", False, "money"),
    ]
    for r, lab, unit, f, tot, ff in lines:
        rows[r] = (lab, unit, "head" if r == 3 else "calc"); cells[f"B{r}"], cells[f"C{r}"] = lab, unit
        for i, c in enumerate(MCOLS):
            if r == 3:
                cells[f"{c}3"] = 1 if i == 0 else f"={col(FIRST + i - 1)}3+1"
            else:
                cells[f"{c}{r}"] = f.format(c=c, p=col(FIRST + i - 1))
            fmt[f"{c}{r}"] = ff
        if tot:
            cells[f"D{r}"] = f"=SUM({MCOLS[0]}{r}:{LAST}{r})"; fmt[f"D{r}"] = ff
    wb["Calculations"] = dict(rows=rows, cells=cells, fmt=fmt, inputs=set())

    # Outputs
    rows, cells, fmt = {}, {}, {}
    cells["B1"] = "Cinderwell model: Outputs"
    cells["B3"], cells["C3"], cells["D3"] = "Output", "Value", "Unit"
    C = "Calculations!"
    outs = [
        (4, "Contribution per subscriber per month", f"={I}C9*(1-{I}C11)-{I}C10", "£", "money2"),
        (5, "Months to earn back CAC (payback)", f"={I}C7/C4", "months", "num1"),
        (6, "Lifetime value (LTV)", f"=C4/{I}C8", "£", "money2"),
        (7, "LTV to CAC", f"=C6/{I}C7", "times", "x"),
        (8, "Lowest cash in 24 months", f"=MIN({C}{MCOLS[0]}21:{LAST}21)", "£", "money"),
        (9, "Month of lowest cash", f"=MATCH(C8,{C}{MCOLS[0]}21:{LAST}21,0)", "month", "int"),
        (10, "Cash at month 24", f"={C}{LAST}21", "£", "money"),
        (11, "Revenue over 24 months", f"={C}D11", "£", "money"),
        (12, "Clears the bar?", f"=IF(AND(C7>={I}C16,C5<={I}C17,C8>={I}C18),\"Yes\",\"No\")", "", "text"),
    ]
    for r, lab, f, unit, ff in outs:
        rows[r] = (lab, unit, "output"); cells[f"B{r}"], cells[f"C{r}"], cells[f"D{r}"] = lab, f, unit; fmt[f"C{r}"] = ff
    wb["Outputs"] = dict(rows=rows, cells=cells, fmt=fmt, inputs=set())

    # Checks
    rows, cells, fmt = {}, {}, {}
    cells["B1"] = "Cinderwell model: Checks (every one should say TRUE)"
    cells["B3"], cells["C3"] = "Check", "Passes?"
    chk = [
        (4, "Subscribers at month 24 match the cohort formula",
         f"=ABS({C}{LAST}9-{I}C6/{I}C7*(1-(1-{I}C8)^{C}{LAST}3)/{I}C8)<0.001"),
        (5, "Cash flow total = contribution - marketing - fixed",
         f"=ABS({C}D18-({C}D14-{C}D16-{C}D17))<0.01"),
        (6, "Cash at month 24 = cash at start + all cash flows",
         f"=ABS({C}{LAST}21-({I}C13+{C}D18))<0.01"),
        (7, "Scenario switch is 1, 2 or 3", f"=OR({I}C4=1,{I}C4=2,{I}C4=3)"),
        (8, "Cancellation rate is between 0 and 1", f"=AND({I}C8>0,{I}C8<1)"),
        (10, "All checks pass", "=AND(C4:C8)"),
    ]
    for r, lab, f in chk:
        rows[r] = (lab, "", "check"); cells[f"B{r}"], cells[f"C{r}"] = lab, f; fmt[f"C{r}"] = "bool"
    wb["Checks"] = dict(rows=rows, cells=cells, fmt=fmt, inputs=set())
    return wb


WORKBOOK = build()

# ---------------------------------------------------------------- six planted mistakes (session 6)
PLANTS = [  # id, sheet, row, short name, what is wrong, how to find it
    ("hardcode", "Calculations", 12, "A number typed into a formula",
     "Payment fees multiply revenue by 0.03 typed into the formula, not by the input cell. Today the answer is right; change the fee on Inputs and this row ignores it.",
     "Click a cell and read its formula: a bare number where an input reference belongs."),
    ("short", "Outputs", 11, "A total that stops one month short",
     "Revenue over 24 months adds month 1 to month 23 only.",
     "Read the range: it ends one column before the last month."),
    ("units", "Calculations", 17, "A yearly figure used as monthly",
     "Fixed costs on Inputs are now entered per year (216,000), and this row takes them as the monthly cost, twelve times too much.",
     "Compare the unit in the label on Inputs with the unit this row needs."),
    ("switch", "Inputs", 9, "A scenario switch that is not connected",
     "Price in column C is a typed 24, not CHOOSE. Switch to the high case and every other driver moves, but price stays at 24.",
     "Change the scenario and watch which used value does not move."),
    ("sign", "Calculations", 18, "A sign flipped",
     "Cash flow adds marketing spend instead of taking it away.",
     "Read the formula against its label: contribution minus marketing minus fixed."),
    ("deadcheck", "Checks", 5, "A check that can never fail",
     "The cash-flow check compares the total with itself, so it is TRUE whatever the sheet says. It is the check that would have caught the sign flip.",
     "Ask of every check: what would make it FALSE? If nothing can, it is not a check."),
]


def build_planted():
    wb = copy.deepcopy(WORKBOOK)
    ca, inp, out, ck = wb["Calculations"]["cells"], wb["Inputs"]["cells"], wb["Outputs"]["cells"], wb["Checks"]["cells"]
    for c in MCOLS:
        ca[f"{c}12"] = f"={c}11*0.03"
        ca[f"{c}18"] = f"={c}14+{c}16-{c}17"
    out["C11"] = f"=SUM(Calculations!{MCOLS[0]}11:{MCOLS[-2]}11)"
    inp["D12"] = "£ per year"
    for c, sc in zip("EFG", ["low", "base", "high"]): inp[f"{c}12"] = CW.SCENARIOS[sc]["fixed"] * 12
    wb["Inputs"]["rows"][12] = ("Fixed costs", "£ per year", "calc")
    inp["C9"] = 24
    ck["C5"] = "=ABS(Calculations!D18-Calculations!D18)<0.01"
    return wb


PLANTED = build_planted()

# ---------------------------------------------------------------- evaluator
TOK = re.compile(r'\s*(?:(?P<num>\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)|(?P<str>"[^"]*")|(?P<fn>[A-Z]+)\(|'
                 r'(?P<ref>(?:[A-Za-z]+!)?\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)|(?P<op><=|>=|<>|[-+*/^(),=<>]))')
REF = re.compile(r'(?:([A-Za-z]+)!)?\$?([A-Z]{1,3})\$?(\d+)(?::\$?([A-Z]{1,3})\$?(\d+))?')


def tokens(f):
    out, i = [], 0
    f = f.strip()
    while i < len(f):
        m = TOK.match(f, i)
        if not m or m.end() == i: raise ValueError(f"cannot read formula at {f[i:]!r}")
        k = m.lastgroup; out.append((k, m.group(k))); i = m.end()
    return out


def parse(f):
    t = tokens(f[1:]); pos = [0]
    def peek(): return t[pos[0]] if pos[0] < len(t) else (None, None)
    def take(v=None):
        k = t[pos[0]]; pos[0] += 1
        if v is not None and k[1] != v: raise ValueError(f"expected {v} in {f}")
        return k
    def compare():
        a = add()
        if peek()[1] in ("=", "<", ">", "<=", ">=", "<>"): op = take()[1]; return ("cmp", op, a, add())
        return a
    def add():
        a = mul()
        while peek()[1] in ("+", "-"): op = take()[1]; a = ("bin", op, a, mul())
        return a
    def mul():
        a = pw()
        while peek()[1] in ("*", "/"): op = take()[1]; a = ("bin", op, a, pw())
        return a
    def pw():
        a = unary()
        while peek()[1] == "^": take(); a = ("bin", "^", a, unary())
        return a
    def unary():
        if peek()[1] == "-": take(); return ("neg", unary())
        return prim()
    def prim():
        k, v = take()
        if k == "num": return ("num", float(v))
        if k == "str": return ("str", v[1:-1])
        if k == "ref": return ("ref", v)
        if k == "fn":
            args = []
            if peek()[1] != ")":
                args.append(compare())
                while peek()[1] == ",": take(); args.append(compare())
            take(")"); return ("fn", v, args)
        if v == "(":
            e = compare(); take(")"); return e
        raise ValueError(f"unexpected {v} in {f}")
    e = compare()
    if pos[0] != len(t): raise ValueError(f"trailing text in {f}")
    return e


def evaluate(wb, overrides=None):
    """returns {(sheet, addr): value} for every cell that holds a value or formula"""
    overrides = overrides or {}
    cache, ast = {}, {}

    def cell(sheet, addr):
        key = (sheet, addr)
        if key in cache:
            if cache[key] is _BUSY: raise ValueError(f"circular reference at {sheet}!{addr}")
            return cache[key]
        cache[key] = _BUSY
        v = overrides.get(key, wb[sheet]["cells"].get(addr))
        if isinstance(v, str) and v.startswith("="):
            if key not in ast: ast[key] = parse(v)
            v = ev(ast[key], sheet)
        cache[key] = v
        return v

    def rng(sheet, ref):
        m = REF.fullmatch(ref.replace("$", "")) or REF.fullmatch(ref)
        sh, c1, r1, c2, r2 = m.groups(); sh = sh or sheet
        if not c2: return cell(sh, f"{c1}{r1}")
        return [cell(sh, f"{col(c)}{r}") for r in range(int(r1), int(r2) + 1) for c in range(coln(c1), coln(c2) + 1)]

    def num(x):
        if x is None: return 0.0
        if isinstance(x, bool): return 1.0 if x else 0.0
        if isinstance(x, (int, float)): return float(x)
        raise ValueError(f"text {x!r} used as a number")

    def flat(args, sheet):
        out = []
        for a in args:
            v = ev(a, sheet)
            out.extend(v if isinstance(v, list) else [v])
        return out

    def ev(n, sheet):
        k = n[0]
        if k == "num": return n[1]
        if k == "str": return n[1]
        if k == "ref": return rng(sheet, n[1])
        if k == "neg": return -num(ev(n[1], sheet))
        if k == "bin":
            a, b = num(ev(n[2], sheet)), num(ev(n[3], sheet))
            op = n[1]
            if op == "+": return a + b
            if op == "-": return a - b
            if op == "*": return a * b
            if op == "/": return a / b if b else math.nan
            return a ** b
        if k == "cmp":
            a, b = ev(n[2], sheet), ev(n[3], sheet)
            if not isinstance(a, str): a = num(a)
            if not isinstance(b, str): b = num(b)
            return {"=": a == b, "<>": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[n[1]]
        f, args = n[1], n[2]
        if f in ("SUM", "MIN", "MAX"):
            xs = [num(x) for x in flat(args, sheet) if isinstance(x, (int, float)) and not isinstance(x, bool)]
            return sum(xs) if f == "SUM" else (min(xs) if f == "MIN" else max(xs))
        if f == "ABS": return abs(num(ev(args[0], sheet)))
        if f == "IF": return ev(args[1], sheet) if ev(args[0], sheet) else (ev(args[2], sheet) if len(args) > 2 else False)
        if f == "AND": return all(bool(x) for x in flat(args, sheet))
        if f == "OR": return any(bool(x) for x in flat(args, sheet))
        if f == "CHOOSE": return ev(args[int(num(ev(args[0], sheet)))], sheet)
        if f == "MATCH":
            v, xs = num(ev(args[0], sheet)), ev(args[1], sheet)
            return float(next(i + 1 for i, x in enumerate(xs) if num(x) == v))
        raise ValueError(f"function {f} not supported")

    return {(s, a): cell(s, a) for s in wb for a in wb[s]["cells"]}


_BUSY = object()

# ---------------------------------------------------------------- the xlsx starter
FMT = dict(money='£#,##0;[Red]-£#,##0', money2='£#,##0.00', pct='0.0%', num1='#,##0.0', int='0', x='0.00"x"', bool='General', text='General')


def write_xlsx(wb, path, note):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    blue_font, blue_fill = Font(color="0B5785", bold=True), PatternFill("solid", fgColor="DBEEFB")
    out_fill, chk_fill, head = PatternFill("solid", fgColor="D1EDE4"), PatternFill("solid", fgColor="F2FAF7"), Font(bold=True, color="064236")
    x = Workbook(); x.remove(x.active)
    for name, sh in wb.items():
        ws = x.create_sheet(name)
        for addr, v in sh["cells"].items():
            ws[addr] = v
            f = sh["fmt"].get(addr)
            if f: ws[addr].number_format = FMT[f]
            if addr in sh["inputs"]: ws[addr].font, ws[addr].fill = blue_font, blue_fill
        ws["B1"].font = Font(bold=True, size=13, color="065F46")
        for c in ws[3]: c.font = head
        for r, (lab, unit, kind) in sh["rows"].items():
            if kind in ("output", "check"):
                ws[f"C{r}"].fill = out_fill if kind == "output" else chk_fill
        ws.column_dimensions["A"].width = 2
        ws.column_dimensions["B"].width = 46
        ws.column_dimensions["C"].width = 30 if name == "Calculations" else 18
        ws.column_dimensions["D"].width = 30 if name in ("Inputs", "Outputs") else 16
        for i in range(5, 29): ws.column_dimensions[get_column_letter(i)].width = 12
        if name == "Calculations": ws.freeze_panes = "E4"
    ws = x["Inputs"]; ws["B20"] = note; ws["B20"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("B20:G23")
    x.save(path)


def r1c1(formula, addr):
    """a formula written relative to its own cell, so a row's formulas can be compared"""
    m = re.match(r"([A-Z]+)(\d+)", addr); c0, r0 = coln(m.group(1)), int(m.group(2))
    def one(mm):
        sh, cd, c, rd, r = mm.group(1) or "", mm.group(2), mm.group(3), mm.group(4), mm.group(5)
        cc = f"C{coln(c)}" if cd else f"C[{coln(c) - c0}]"
        rr = f"R{r}" if rd else f"R[{int(r) - r0}]"
        return sh + rr + cc
    return re.sub(r"([A-Za-z]+!)?(\$?)([A-Z]{1,3})(\$?)(\d+)", one, formula)


def main():
    import cinderwell
    ok = True
    for sc, d in CW.SCENARIOS.items():
        sel = {"low": 1, "base": 2, "high": 3}[sc]
        v = evaluate(WORKBOOK, {("Inputs", "C4"): sel})
        r, u, vd = CW.run(d), CW.units(d), CW.verdict(d)
        pairs = [(v[("Calculations", f"{c}9")], r["active"][i]) for i, c in enumerate(MCOLS)]
        pairs += [(v[("Calculations", f"{c}21")], r["cash"][i]) for i, c in enumerate(MCOLS)]
        pairs += [(v[("Calculations", f"{c}11")], r["revenue"][i]) for i, c in enumerate(MCOLS)]
        pairs += [(v[("Outputs", "C4")], u["unit"]), (v[("Outputs", "C5")], u["payback"]), (v[("Outputs", "C6")], u["ltv"]),
                  (v[("Outputs", "C7")], u["ltv_cac"]), (v[("Outputs", "C8")], vd["low"]), (v[("Outputs", "C9")], vd["low_month"]),
                  (v[("Outputs", "C10")], vd["end"]), (v[("Outputs", "C11")], sum(r["revenue"]))]
        bad = [p for p in pairs if abs(p[0] - p[1]) > 1e-6 * max(1, abs(p[1]))]
        verdict_ok = (v[("Outputs", "C12")] == "Yes") == vd["ok"]
        checks = [v[("Checks", f"C{k}")] for k in (4, 5, 6, 7, 8, 10)]
        print(f"{sc:5} sheet vs model: {len(pairs)} values, {len(bad)} differ; verdict agrees {verdict_ok}; checks {checks}")
        ok &= not bad and verdict_ok and all(checks)
    # consistency: every month cell in a row has the same relative formula
    ca = WORKBOOK["Calculations"]["cells"]
    for r in WORKBOOK["Calculations"]["rows"]:
        if r == 3: continue
        forms = {r1c1(ca[f"{c}{r}"], f"{c}{r}") for c in MCOLS}
        if len(forms) != 1: print("row", r, "is not one formula:", forms); ok = False
    # the planted workbook: each mistake, alone, and what it changes
    pv = evaluate(PLANTED)
    print("planted: all checks say", pv[("Checks", "C10")], "| verdict", pv[("Outputs", "C12")], "| lowest cash", round(pv[("Outputs", "C8")]))
    os.makedirs(f"{ROOT}/starter", exist_ok=True)
    write_xlsx(WORKBOOK, f"{ROOT}/starter/cinderwell-model.xlsx",
               "Cinderwell is constructed for teaching. Change the scenario in C4, or any blue cell, and the other sheets follow. Every check on the Checks sheet should say TRUE.")
    write_xlsx(PLANTED, f"{ROOT}/starter/cinderwell-review.xlsx",
               "Cinderwell is constructed for teaching. This copy has six planted mistakes. Find them before you trust a single output.")
    v = evaluate(WORKBOOK)
    rows = WORKBOOK["Calculations"]["rows"]
    with open(f"{ROOT}/starter/cinderwell-base-months.csv", "w", newline="") as f:
        w = csv.writer(f); keep = [r for r in rows if r != 3]
        w.writerow(["month"] + [rows[r][0] for r in keep])
        for i, c in enumerate(MCOLS):
            w.writerow([i + 1] + [round(v[("Calculations", f"{c}{r}")], 2) for r in keep])
    with open(f"{ROOT}/starter/cinderwell-inputs.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["driver", "unit", "low", "base", "high"])
        for r, k, lab, unit, _ in DRIVERS:
            w.writerow([lab, unit] + [CW.SCENARIOS[s][k] for s in ("low", "base", "high")])
    print("wrote starter/cinderwell-model.xlsx, cinderwell-review.xlsx, two csv files")
    return ok


def export():
    """what the page needs: both workbooks, without the xlsx formats"""
    def slim(wb):
        return {s: dict(cells=wb[s]["cells"], rows={str(k): v for k, v in wb[s]["rows"].items()},
                        fmt=wb[s]["fmt"], inputs=sorted(wb[s]["inputs"])) for s in wb}
    return dict(clean=slim(WORKBOOK), planted=slim(PLANTED), mcols=MCOLS,
                plants=[dict(zip(("id", "sheet", "row", "name", "what", "how"), p)) for p in PLANTS])


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
