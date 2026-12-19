// The Driver Model: the Cinderwell exercise for every session that has one.
// Part 1 (MODEL) is pure and runs in node: materials/compare_model.py checks it against cinderwell.py and sheet.py.
// Part 2 draws the exercise. Modes (data-mode on #fmd-bench): trace, cohort, units, scenario, review.
(function (root) {
  "use strict";
  var C = root.CINDERWELL;
  if (!C) return;

  // ------------------------------------------------------------------ model
  function clone(o) { var r = {}; for (var k in o) r[k] = o[k]; return r; }
  function withD(o) { var d = clone(C.base); for (var k in o) d[k] = o[k]; return d; }

  function run(d, months) {
    months = months || C.months;
    var nw = d.spend / d.cac, unit = d.price * (1 - d.fee) - d.cost, c = d.cash0;
    var active = [], revenue = [], cash = [];
    for (var t = 0; t < months; t++) {
      var a = 0;
      for (var s = 0; s <= t; s++) a += nw * Math.pow(1 - d.churn, t - s);
      active.push(a); revenue.push(a * d.price);
      c = c + a * unit - d.spend - d.fixed; cash.push(c);
    }
    return { "new": nw, active: active, revenue: revenue, cash: cash, unit: unit };
  }
  function units(d) {
    var unit = d.price * (1 - d.fee) - d.cost, ltv = unit / d.churn;
    return { unit: unit, payback: unit > 0 ? d.cac / unit : Infinity, ltv: ltv, ltv_cac: ltv / d.cac };
  }
  function verdict(d) {
    var u = units(d), r = run(d), low = Math.min.apply(null, r.cash);
    var ok = u.ltv_cac >= C.bar.ltv_cac - 1e-9 && u.payback <= C.bar.payback + 1e-9 && low >= 0;
    return { ok: ok, low: low, low_month: r.cash.indexOf(low) + 1, end: r.cash[r.cash.length - 1], unit: u.unit, payback: u.payback, ltv: u.ltv, ltv_cac: u.ltv_cac };
  }
  function grid() {
    var keys = Object.keys(C.grid), out = [];
    (function rec(i, cur) {
      if (i === keys.length) { var v = verdict(withD(cur)); out.push({ d: clone(cur), ok: v.ok, low: v.low }); return; }
      C.grid[keys[i]].forEach(function (x) { cur[keys[i]] = x; rec(i + 1, cur); });
    })(0, {});
    return out;
  }
  function singleFixes() {
    var out = {};
    Object.keys(C.grid).forEach(function (k) {
      out[k] = C.grid[k].filter(function (v) { var o = {}; o[k] = v; return verdict(withD(o)).ok; });
    });
    return out;
  }
  function churnTrap(annual) {
    var wrong = annual / 12, right = 1 - Math.pow(1 - annual, 1 / 12);
    var rw = run(withD({ churn: wrong })), rr = run(withD({ churn: right }));
    function sum(a) { return a.reduce(function (s, x) { return s + x; }, 0); }
    return { annual: annual, wrong: wrong, right: right, rev_wrong: sum(rw.revenue), rev_right: sum(rr.revenue),
      active_wrong: rw.active[rw.active.length - 1], active_right: rr.active[rr.active.length - 1],
      kept_wrong: Math.pow(1 - wrong, 12), kept_right: Math.pow(1 - right, 12) };
  }
  function sensitivity() {
    var prices = [20, 22, 24, 26, 28], churns = [0.04, 0.05, 0.06, 0.07, 0.08];
    return { prices: prices, churns: churns, low: churns.map(function (c) {
      return prices.map(function (p) { return Math.min.apply(null, run(withD({ price: p, churn: c })).cash); }); }) };
  }
  function answers() {
    var p20 = verdict(withD({ price: 20 })), fixes = singleFixes();
    return {
      base_ltv_cac: Math.round(units(C.base).ltv_cac * 100) / 100,
      cannot_fix: Object.keys(fixes).filter(function (k) { return !fixes[k].length; }),
      price20_low_month: p20.low_month, price20_low: Math.round(p20.low),
      churn8_prices_pass: C.grid.price.filter(function (p) { return verdict(withD({ churn: 0.08, price: p })).ok; }).length,
      cac75_payback: Math.round(units(withD({ cac: 75 })).payback * 10) / 10
    };
  }

  // ------------------------------------------------------------------ the sheet evaluator (same grammar as sheet.py)
  function col(n) { var s = ""; while (n) { var r = (n - 1) % 26; s = String.fromCharCode(65 + r) + s; n = Math.floor((n - 1) / 26); } return s; }
  function coln(s) { var n = 0; for (var i = 0; i < s.length; i++) n = n * 26 + s.charCodeAt(i) - 64; return n; }
  var TOK = /\s*(?:(\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)|("[^"]*")|([A-Z]+)\(|((?:[A-Za-z]+!)?\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)|(<=|>=|<>|[-+*\/^(),=<>]))/y;
  var REF = /^(?:([A-Za-z]+)!)?\$?([A-Z]{1,3})\$?(\d+)(?::\$?([A-Z]{1,3})\$?(\d+))?$/;
  function tokens(f) {
    var out = [], i = 0; f = f.trim();
    while (i < f.length) {
      TOK.lastIndex = i; var m = TOK.exec(f);
      if (!m || TOK.lastIndex === i) throw new Error("cannot read formula at " + f.slice(i));
      var k = m[1] !== undefined ? "num" : m[2] !== undefined ? "str" : m[3] !== undefined ? "fn" : m[4] !== undefined ? "ref" : "op";
      out.push([k, m[1] || m[2] || m[3] || m[4] || m[5]]); i = TOK.lastIndex;
    }
    return out;
  }
  function parse(f) {
    var t = tokens(f.slice(1)), pos = 0;
    function peek() { return t[pos] ? t[pos][1] : null; }
    function take(v) { var k = t[pos++]; if (v !== undefined && (!k || k[1] !== v)) throw new Error("expected " + v + " in " + f); return k; }
    function compare() { var a = add(); if (["=", "<", ">", "<=", ">=", "<>"].indexOf(peek()) >= 0 && t[pos][0] === "op") { var op = take()[1]; return ["cmp", op, a, add()]; } return a; }
    function add() { var a = mul(); while ((peek() === "+" || peek() === "-") && t[pos][0] === "op") { var op = take()[1]; a = ["bin", op, a, mul()]; } return a; }
    function mul() { var a = pw(); while ((peek() === "*" || peek() === "/") && t[pos][0] === "op") { var op = take()[1]; a = ["bin", op, a, pw()]; } return a; }
    function pw() { var a = unary(); while (peek() === "^") { take(); a = ["bin", "^", a, unary()]; } return a; }
    function unary() { if (peek() === "-" && t[pos][0] === "op") { take(); return ["neg", unary()]; } return prim(); }
    function prim() {
      var k = take(), v = k[1];
      if (k[0] === "num") return ["num", parseFloat(v)];
      if (k[0] === "str") return ["str", v.slice(1, -1)];
      if (k[0] === "ref") return ["ref", v];
      if (k[0] === "fn") {
        var args = [];
        if (peek() !== ")") { args.push(compare()); while (peek() === ",") { take(); args.push(compare()); } }
        take(")"); return ["fn", v, args];
      }
      if (v === "(") { var e = compare(); take(")"); return e; }
      throw new Error("unexpected " + v + " in " + f);
    }
    var e = compare();
    if (pos !== t.length) throw new Error("trailing text in " + f);
    return e;
  }
  var ASTS = {};
  function isF(v) { return typeof v === "string" && v.charAt(0) === "="; }
  // returns a function get("Sheet", "A1") with a cache; overrides: {"Sheet!A1": value}
  function evaluator(wb, overrides) {
    overrides = overrides || {};
    var cache = {}, BUSY = {};
    function cell(sheet, addr) {
      var key = sheet + "!" + addr;
      if (key in cache) { if (cache[key] === BUSY) throw new Error("circular reference at " + key); return cache[key]; }
      cache[key] = BUSY;
      var v = key in overrides ? overrides[key] : (wb[sheet].cells[addr] === undefined ? null : wb[sheet].cells[addr]);
      if (isF(v)) { if (!ASTS[v]) ASTS[v] = parse(v); v = ev(ASTS[v], sheet); }
      cache[key] = v; return v;
    }
    function rng(sheet, ref) {
      var m = REF.exec(ref), sh = m[1] || sheet;
      if (!m[4]) return cell(sh, m[2] + m[3]);
      var out = [];
      for (var r = +m[3]; r <= +m[5]; r++) for (var c = coln(m[2]); c <= coln(m[4]); c++) out.push(cell(sh, col(c) + r));
      return out;
    }
    function num(x) {
      if (x === null || x === undefined) return 0;
      if (typeof x === "boolean") return x ? 1 : 0;
      if (typeof x === "number") return x;
      throw new Error("text " + x + " used as a number");
    }
    function flat(args, sheet) { var out = []; args.forEach(function (a) { var v = ev(a, sheet); out = out.concat(Array.isArray(v) ? v : [v]); }); return out; }
    function ev(n, sheet) {
      var k = n[0];
      if (k === "num" || k === "str") return n[1];
      if (k === "ref") return rng(sheet, n[1]);
      if (k === "neg") return -num(ev(n[1], sheet));
      if (k === "bin") {
        var a = num(ev(n[2], sheet)), b = num(ev(n[3], sheet));
        return n[1] === "+" ? a + b : n[1] === "-" ? a - b : n[1] === "*" ? a * b : n[1] === "/" ? (b ? a / b : NaN) : Math.pow(a, b);
      }
      if (k === "cmp") {
        var x = ev(n[2], sheet), y = ev(n[3], sheet);
        if (typeof x !== "string") x = num(x); if (typeof y !== "string") y = num(y);
        return n[1] === "=" ? x === y : n[1] === "<>" ? x !== y : n[1] === "<" ? x < y : n[1] === ">" ? x > y : n[1] === "<=" ? x <= y : x >= y;
      }
      var f = n[1], args = n[2];
      if (f === "SUM" || f === "MIN" || f === "MAX") {
        var xs = flat(args, sheet).filter(function (q) { return typeof q === "number"; });
        return f === "SUM" ? xs.reduce(function (s, q) { return s + q; }, 0) : (f === "MIN" ? Math.min.apply(null, xs) : Math.max.apply(null, xs));
      }
      if (f === "ABS") return Math.abs(num(ev(args[0], sheet)));
      if (f === "IF") return ev(args[0], sheet) ? ev(args[1], sheet) : (args.length > 2 ? ev(args[2], sheet) : false);
      if (f === "AND") return flat(args, sheet).every(Boolean);
      if (f === "OR") return flat(args, sheet).some(Boolean);
      if (f === "CHOOSE") return ev(args[Math.round(num(ev(args[0], sheet)))], sheet);
      if (f === "MATCH") {
        var v = num(ev(args[0], sheet)), list = ev(args[1], sheet);
        for (var i = 0; i < list.length; i++) if (num(list[i]) === v) return i + 1;
        return NaN;
      }
      throw new Error("function " + f + " not supported");
    }
    return cell;
  }
  // every cell a formula reads, ranges expanded, as "Sheet!A1"
  function refsOf(formula, sheet) {
    var out = [], re = /((?:[A-Za-z]+!)?\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)/g, m, body = formula.replace(/"[^"]*"/g, "");
    while ((m = re.exec(body))) {
      if (/[A-Z]\($/.test(body.slice(0, m.index + 1))) continue;
      var r = REF.exec(m[1]); if (!r) continue;
      var sh = r[1] || sheet;
      if (!r[4]) { out.push(sh + "!" + r[2] + r[3]); continue; }
      for (var y = +r[3]; y <= +r[5]; y++) for (var c = coln(r[2]); c <= coln(r[4]); c++) out.push(sh + "!" + col(c) + y);
    }
    return out;
  }
  function r1c1(formula, addr) {
    var m = /([A-Z]+)(\d+)/.exec(addr), c0 = coln(m[1]), r0 = +m[2];
    return formula.replace(/([A-Za-z]+!)?(\$?)([A-Z]{1,3})(\$?)(\d+)/g, function (_, sh, cd, c, rd, r) {
      return (sh || "") + (rd ? "R" + r : "R[" + (+r - r0) + "]") + (cd ? "C" + coln(c) : "C[" + (coln(c) - c0) + "]");
    });
  }

  var MODEL = { run: run, units: units, verdict: verdict, grid: grid, singleFixes: singleFixes, churnTrap: churnTrap,
    sensitivity: sensitivity, answers: answers, evaluator: evaluator, refsOf: refsOf, r1c1: r1c1, withD: withD, col: col, coln: coln };
  root.MODEL = MODEL;
  if (typeof document === "undefined") return;

  // ------------------------------------------------------------------ drawing helpers
  var NS = "http://www.w3.org/2000/svg";
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function sv(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function widthOf(host) { return Math.max(300, Math.round(host.getBoundingClientRect().width || 760)); }
  function gb(n, d) { return n.toLocaleString("en-GB", { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function money(v, d) { return (v < 0 ? "-" : "") + "£" + gb(Math.abs(v), d); }
  function k(v) { return Math.abs(v) < 500 ? "£0" : (v < 0 ? "-" : "") + "£" + gb(Math.abs(v) / 1000) + "k"; }
  function pct(v, d) { return gb(v * 100, d === undefined ? 1 : d) + "%"; }
  function fmtCell(v, f) {
    if (v === null || v === undefined || v === "") return "";
    if (typeof v === "boolean") return v ? "TRUE" : "FALSE";
    if (typeof v === "string") return v;
    if (isNaN(v)) return "#ERROR";
    if (f === "money") return money(v);
    if (f === "money2") return money(v, 2);
    if (f === "pct") return pct(v);
    if (f === "num1") return gb(v, 1);
    if (f === "int") return gb(v);
    if (f === "x") return gb(v, 2) + "x";
    return gb(v, 2);
  }
  var PALE = "#DBEEFB", SKY = "#0B5785", EM = "#065F46", SOFT = "#D1EDE4", RED = "#991B1B", FAINT = "#BFD9D1", MUTED = "#46605A";

  function chipRow(label, opts, cur, onPick) {
    var row = el("div", "fmd-row"); row.setAttribute("role", "group"); row.setAttribute("aria-label", label);
    row.appendChild(el("span", "fmd-rlabel", label));
    var btns = opts.map(function (o) {
      var b = el("button", "fmd-chip", o.label); b.type = "button"; b.setAttribute("data-k", o.k);
      b.addEventListener("click", function () { onPick(o.v); set(o.v); });
      row.appendChild(b); return b;
    });
    function set(v) { btns.forEach(function (b, i) { var on = opts[i].v === v; b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); }); }
    set(cur); row.set = set; return row;
  }
  function metric(box, label, value, unit, over) {
    var m = el("div", "fmd-metric" + (over ? " is-over" : ""));
    m.appendChild(el("span", "fmd-mlabel", label)); m.appendChild(el("span", "fmd-mvalue", value)); m.appendChild(el("span", "fmd-munit", unit));
    box.appendChild(m);
  }
  // a line chart of monthly values: series [{vals, color, width, dash}], zero line, month axis
  function lineChart(host, series, label, opt) {
    opt = opt || {};
    var W = widthOf(host), H = W < 500 ? 200 : 220, m = { t: 12, r: 12, b: 26, l: W < 500 ? 52 : 62 };
    var all = []; series.forEach(function (s) { all = all.concat(s.vals); });
    var lo = Math.min(0, Math.min.apply(null, all)), hi = Math.max(0, Math.max.apply(null, all));
    if (opt.lo !== undefined) lo = Math.min(lo, opt.lo); if (opt.hi !== undefined) hi = Math.max(hi, opt.hi);
    var n = series[0].vals.length;
    function x(i) { return m.l + (W - m.l - m.r) * i / (n - 1); }
    function y(v) { return m.t + (H - m.t - m.b) * (hi - v) / ((hi - lo) || 1); }
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "fmd-svg", role: "img", "aria-label": label });
    var ax = sv("g", { "class": "fmd-axis" }, svg);
    sv("line", { x1: m.l, x2: W - m.r, y1: y(0), y2: y(0), stroke: MUTED, "stroke-width": 1 }, ax);
    [hi, 0, lo].filter(function (v, i, a) { return a.indexOf(v) === i; }).forEach(function (v) {
      if (v !== 0 && Math.abs(y(v) - y(0)) < 14) return;
      var t = sv("text", { x: m.l - 6, y: y(v) + 4, "text-anchor": "end" }, ax); t.textContent = opt.fmt ? opt.fmt(v) : k(v);
    });
    [1, 6, 12, 18, 24].filter(function (mo) { return mo <= n; }).forEach(function (mo) {
      var t = sv("text", { x: x(mo - 1), y: H - 8, "text-anchor": mo === 1 ? "start" : mo === n ? "end" : "middle" }, ax); t.textContent = "m" + mo;
    });
    series.forEach(function (s) {
      var d = s.vals.map(function (v, i) { return (i ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1); }).join(" ");
      sv("path", { d: d, fill: "none", stroke: s.color, "stroke-width": s.width || 2.4, "stroke-dasharray": s.dash || "", "stroke-linejoin": "round" }, svg);
      if (s.mark) {
        var lo2 = Math.min.apply(null, s.vals), i2 = s.vals.indexOf(lo2);
        sv("circle", { cx: x(i2), cy: y(lo2), r: 5, fill: lo2 < 0 ? RED : s.color, stroke: "#fff", "stroke-width": 1.5 }, svg);
      }
    });
    host.appendChild(svg);
    return svg;
  }
  function legend(host, items) {
    var p = el("p", "fmd-legend");
    items.forEach(function (it) { var s = el("span"); var i = el("i"); i.style.background = it[0]; s.appendChild(i); s.appendChild(document.createTextNode(it[1])); p.appendChild(s); });
    host.appendChild(p);
  }
  function live(host) { var l = el("p", "fmd-live"); l.setAttribute("aria-live", "polite"); host.appendChild(l); return l; }
  function panel(host, title, intro) {
    var p = el("div", "fmd-panel"); p.appendChild(el("h4", "", title)); if (intro) p.appendChild(el("p", "fmd-intro", intro)); host.appendChild(p); return p;
  }
  var DLABEL = { price: "Price per box", churn: "Monthly cancellations", cac: "Cost to win one", spend: "Marketing a month", cost: "Cost per box" };
  function dfmt(key, v) { return key === "churn" ? pct(v, 0) : key === "spend" ? "£" + v / 1000 + "k" : "£" + v; }
  function unitMetrics(box, d) {
    var v = verdict(d), u = v;
    box.innerHTML = "";
    metric(box, "Contribution per subscriber", money(u.unit, 2), "a month: price less payment fee and box cost", u.unit <= 0);
    metric(box, "Months to earn back CAC", isFinite(u.payback) ? gb(u.payback, 1) : "never", "bar: at most " + C.bar.payback, !(u.payback <= C.bar.payback + 1e-9));
    metric(box, "Lifetime value (LTV)", money(u.ltv, 2), "contribution / monthly cancellation rate", false);
    metric(box, "LTV to CAC", gb(u.ltv_cac, 2) + "x", "bar: at least " + C.bar.ltv_cac, u.ltv_cac < C.bar.ltv_cac - 1e-9);
    metric(box, "Lowest cash in 24 months", money(v.low), "in month " + v.low_month + "; bar: never below £0", v.low < 0);
    return v;
  }
  function verdictText(v) {
    if (v.ok) return "Clears the bar: LTV to CAC " + gb(v.ltv_cac, 2) + ", payback " + gb(v.payback, 1) + " months, cash never below £0.";
    var why = [];
    if (v.ltv_cac < C.bar.ltv_cac - 1e-9) why.push("LTV to CAC is " + gb(v.ltv_cac, 2) + ", below " + C.bar.ltv_cac);
    if (!(v.payback <= C.bar.payback + 1e-9)) why.push("payback takes " + (isFinite(v.payback) ? gb(v.payback, 1) + " months" : "forever") + ", more than " + C.bar.payback);
    if (v.low < 0) why.push("cash falls to " + money(v.low) + " in month " + v.low_month);
    return "Does not clear the bar: " + why.join("; ") + ".";
  }
  function setVerdict(box, v) { box.className = "fmd-verdict " + (v.ok ? "is-good" : "is-bad"); box.textContent = verdictText(v); }

  // ------------------------------------------------------------------ mode: units (session 4, the main exercise)
  function mountUnits(host) {
    var d = clone(C.base);
    var p = panel(host, "The Driver Model", "Five drivers, one per row. Pick a value and every output below is recomputed from the cohorts, month by month. The bar: LTV to CAC at least " + C.bar.ltv_cac + ", CAC earned back within " + C.bar.payback + " months, and cash never below £0 in 24 months.");
    var rows = {};
    Object.keys(C.grid).forEach(function (key) {
      rows[key] = chipRow(DLABEL[key], C.grid[key].map(function (v) { return { label: dfmt(key, v) + (v === C.base[key] ? " (base)" : ""), v: v, k: key + ":" + v }; }), d[key], function (v) { d[key] = v; update(); });
      p.appendChild(rows[key]);
    });
    var reset = el("button", "fmd-chip", "Back to base"); reset.type = "button"; reset.setAttribute("data-k", "reset");
    reset.addEventListener("click", function () { d = clone(C.base); Object.keys(rows).forEach(function (key) { rows[key].set(d[key]); }); update(); });
    var rr = el("div", "fmd-row"); rr.appendChild(reset); p.appendChild(rr);
    var vbox = el("p", "fmd-verdict"); p.appendChild(vbox);
    var mbox = el("div", "fmd-metrics"); p.appendChild(mbox);
    p.appendChild(el("p", "fmd-rlabel", "One box, and how long one subscriber takes to pay back"));
    var box = el("div", "fmd-chart"); p.appendChild(box);
    var boxNote = el("p", "fmd-detail"); p.appendChild(boxNote);
    p.appendChild(el("p", "fmd-rlabel", "Cash, month by month"));
    var chart = el("div", "fmd-chart"); p.appendChild(chart);
    legend(p, [[EM, "your choice"], [FAINT, "the base case"]]);
    var say = live(p);

    function drawBox() {
      box.innerHTML = "";
      var W = widthOf(box), H = 116, L = 8, R = W - 8, u = units(d);
      var scale = (R - L) / Math.max(d.price, d.cac);
      var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "fmd-svg", role: "img",
        "aria-label": "One box at " + money(d.price, 2) + ": fee " + money(d.price * d.fee, 2) + ", box cost " + money(d.cost, 2) + ", contribution " + money(u.unit, 2) + ". CAC of " + money(d.cac) + " takes " + gb(u.payback, 1) + " months of contribution." }, box);
      var x = L, parts = [[d.price * d.fee, "#BFD9D1"], [d.cost, PALE], [Math.max(0, u.unit), SOFT]];
      parts.forEach(function (q) { sv("rect", { x: x, y: 8, width: Math.max(0, q[0] * scale), height: 30, rx: 5, fill: q[1], stroke: EM, "stroke-width": 1.2 }, svg); x += q[0] * scale; });
      sv("rect", { x: L, y: 62, width: d.cac * scale, height: 14, rx: 4, fill: "#fff", stroke: SKY, "stroke-width": 1.6, "stroke-dasharray": "5 4" }, svg);
      var n = Math.ceil(u.payback), w = u.unit * scale;
      for (var i = 0; i < Math.min(n, 30); i++) sv("rect", { x: L + i * w, y: 84, width: Math.max(1, Math.min(w, d.cac * scale - i * w + w) - 2), height: 22, rx: 4, fill: i < u.payback - 1e-9 ? SOFT : "#fff", stroke: EM, "stroke-width": 1.1 }, svg);
      boxNote.textContent = "Top: one " + money(d.price) + " box splits into the payment fee, the box cost and what is left, " + money(u.unit, 2) + ". Dashed: the " + money(d.cac) + " it cost to win the subscriber. Below: months of what is left, " + (isFinite(u.payback) ? gb(u.payback, 1) + " of them to cover it." : "never enough to cover it.");
    }
    function update() {
      var v = unitMetrics(mbox, d); setVerdict(vbox, v); drawBox();
      chart.innerHTML = "";
      lineChart(chart, [{ vals: run(C.base).cash, color: FAINT, width: 2, dash: "5 4" }, { vals: run(d).cash, color: EM, width: 2.6, mark: true }],
        "Cash over 24 months: lowest " + money(v.low) + " in month " + v.low_month + ", " + money(v.end) + " at month 24.");
      say.textContent = Object.keys(C.grid).map(function (key) { return DLABEL[key] + " " + dfmt(key, d[key]); }).join(", ") + ". " + verdictText(v);
    }
    update();
    questions(host);
  }

  function questions(host) {
    var A = answers();
    var Q = [
      ["In the base case, what is LTV to CAC?", ["1.78", "2.32", gb(A.base_ltv_cac, 2), "3.43"], gb(A.base_ltv_cac, 2)],
      ["Changed on its own from the base case, which driver can never clear the bar?", ["Price per box", "Monthly cancellations", "Cost to win one", "Marketing a month", "Cost per box"], DLABEL[A.cannot_fix[0]]],
      ["At £20 a box, everything else at base: in which month is cash lowest?", ["Month 6", "Month 13", "Month 18", "Month " + A.price20_low_month], "Month " + A.price20_low_month],
      ["At 8% monthly cancellations, with base CAC and cost: how many of the three prices clear the bar?", ["0", "1", "2", "3"], String(A.churn8_prices_pass)],
      ["With CAC at £75: how many months to earn it back?", ["5.8", "6.0", gb(A.cac75_payback, 1), "9.4"], gb(A.cac75_payback, 1)]
    ];
    var p = panel(host, "Five questions", "Answer from the model above, by choosing drivers. Then check.");
    var sels = Q.map(function (q, i) {
      var r = el("div", "fmd-qrow"), lab = el("label", "fmd-q", (i + 1) + ". " + q[0]), s = el("select", "fmd-select");
      s.id = "fmd-q" + (i + 1); lab.htmlFor = s.id; s.setAttribute("data-k", "q" + (i + 1));
      s.appendChild(el("option", "", "Choose")); s.options[0].value = "";
      q[1].forEach(function (o) { var op = el("option", "", o); op.value = o; s.appendChild(op); });
      r.appendChild(lab); r.appendChild(s); p.appendChild(r); return s;
    });
    var go = el("button", "fmd-chip fmd-go", "Check my answers"); go.type = "button"; go.setAttribute("data-k", "check"); p.appendChild(go);
    var res = live(p);
    go.addEventListener("click", function () {
      var wrong = [];
      sels.forEach(function (s, i) { if (s.value !== Q[i][2]) wrong.push(i + 1); });
      res.textContent = wrong.length ? (5 - wrong.length) + " of 5 right. Not yet: question" + (wrong.length > 1 ? "s " : " ") + wrong.join(", ") + ". Use the model again." : "5 of 5 right. Every answer came from the model, not from a guess.";
    });
  }

  // ------------------------------------------------------------------ mode: cohort (session 3)
  function mountCohort(host) {
    var trap = churnTrap(0.5), st = { churn: C.base.churn, which: "plain" };
    var p = panel(host, "The layer cake", "Every month Cinderwell wins " + gb(C.base.spend / C.base.cac) + " new subscribers. Each band is one month's sign-ups, shrinking by the cancellation rate every month after. The total is the stack.");
    var row = chipRow("Monthly cancellations", [0.04, 0.06, 0.08].map(function (c) { return { label: pct(c, 0), v: c, k: "churn:" + c }; }), st.churn, function (c) { st.churn = c; st.which = "plain"; trapRow.set(null); update(); });
    p.appendChild(row);
    var trapRow = chipRow("50% cancel within a year", [{ label: "Divide by 12: " + pct(trap.wrong) + " a month", v: "wrong", k: "trap:wrong" }, { label: "Convert: " + pct(trap.right) + " a month", v: "right", k: "trap:right" }], null,
      function (w) { st.which = w; st.churn = trap[w]; row.set(null); update(); });
    p.appendChild(trapRow);
    var vbox = el("p", "fmd-verdict"); p.appendChild(vbox);
    var mbox = el("div", "fmd-metrics"); p.appendChild(mbox);
    var chart = el("div", "fmd-chart"); p.appendChild(chart);
    var det = el("p", "fmd-detail"); p.appendChild(det);
    var say = live(p);
    var top = run(withD({ churn: 0.04 })).active[C.months - 1];
    function update() {
      var d = withD({ churn: st.churn }), r = run(d), n = r["new"], M = C.months;
      mbox.innerHTML = "";
      metric(mbox, "Subscribers at month 24", gb(r.active[M - 1]), "every band added up", false);
      metric(mbox, "Revenue over 24 months", money(r.revenue.reduce(function (s, x) { return s + x; }, 0)), "subscribers x " + money(d.price) + " each month", false);
      metric(mbox, "Still there after 12 months", pct(Math.pow(1 - st.churn, 12), 0), "of one month's sign-ups", false);
      metric(mbox, "Where the stack levels off", gb(n / st.churn), "new each month / cancellation rate", false);
      if (st.which === "plain") { vbox.className = "fmd-verdict is-ok"; vbox.textContent = "At " + pct(st.churn, 0) + " a month, " + pct(Math.pow(1 - st.churn, 12), 0) + " of a month's sign-ups are still there a year later."; }
      else if (st.which === "wrong") { vbox.className = "fmd-verdict is-bad"; vbox.textContent = "Dividing by 12 keeps " + pct(trap.kept_wrong, 0) + " of each month's sign-ups after a year, not the 50% the data says. Revenue over 24 months is overstated by " + money(trap.rev_wrong - trap.rev_right) + " (" + pct(trap.rev_wrong / trap.rev_right - 1) + ")."; }
      else { vbox.className = "fmd-verdict is-good"; vbox.textContent = "1 - (1 - 50%)^(1/12) = " + pct(trap.right, 2) + " a month keeps exactly " + pct(trap.kept_right, 0) + " after twelve months."; }
      chart.innerHTML = "";
      var W = widthOf(chart), H = W < 500 ? 210 : 240, m = { t: 12, r: 12, b: 26, l: W < 500 ? 46 : 56 };
      function x(i) { return m.l + (W - m.l - m.r) * i / (M - 1); }
      function y(v) { return m.t + (H - m.t - m.b) * (1 - v / top); }
      var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "fmd-svg", role: "img", "aria-label": "24 monthly cohorts stacked: " + gb(r.active[M - 1]) + " subscribers at month 24, levelling off towards " + gb(n / st.churn) + "." }, chart);
      var base = new Array(M).fill(0);
      for (var s = 0; s < M; s++) {
        var upper = [], lower = [];
        for (var t = s; t < M; t++) { var h = n * Math.pow(1 - st.churn, t - s); lower.push([x(t), y(base[t])]); base[t] += h; upper.push([x(t), y(base[t])]); }
        var pts = upper.concat(lower.reverse()), dd;
        if (pts.length === 2) dd = "M" + (x(s) - 2) + " " + pts[1][1] + " L" + (x(s) + 2) + " " + pts[1][1] + " L" + (x(s) + 2) + " " + pts[0][1] + " L" + (x(s) - 2) + " " + pts[0][1] + " Z";
        else dd = "M" + pts.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join(" L") + " Z";
        sv("path", { d: dd, fill: s % 2 ? SOFT : PALE, stroke: EM, "stroke-width": 0.6, "stroke-opacity": 0.6 }, svg);
      }
      var ax = sv("g", { "class": "fmd-axis" }, svg);
      sv("line", { x1: m.l, x2: W - m.r, y1: y(0), y2: y(0), stroke: MUTED }, ax);
      [[0, "0"], [top, gb(Math.round(top / 1000) * 1000)]].forEach(function (q) { var t = sv("text", { x: m.l - 6, y: y(q[0]) + 4, "text-anchor": "end" }, ax); t.textContent = q[1]; });
      [1, 6, 12, 18, 24].forEach(function (mo) { var t = sv("text", { x: x(mo - 1), y: H - 8, "text-anchor": mo === 1 ? "start" : mo === M ? "end" : "middle" }, ax); t.textContent = "m" + mo; });
      var lvl = n / st.churn;
      if (lvl <= top * 1.02) sv("line", { x1: m.l, x2: W - m.r, y1: y(lvl), y2: y(lvl), stroke: SKY, "stroke-width": 1.4, "stroke-dasharray": "6 5" }, svg);
      det.textContent = "Bottom band: month 1's " + gb(n) + " sign-ups, " + gb(n * Math.pow(1 - st.churn, M - 1)) + " of them left by month 24. Dashed line: the level the stack heads for, " + gb(lvl) + (lvl > top * 1.02 ? " (above this chart)." : ".");
      say.textContent = pct(st.churn, 1) + " a month: " + gb(r.active[M - 1]) + " subscribers at month 24.";
    }
    update();
  }

  // ------------------------------------------------------------------ mode: scenario (session 5)
  function mountScenario(host) {
    var st = { sc: "base", d: clone(C.scenarios.base) };
    var p = panel(host, "One switch, three cases", "Low, base and high each move several drivers together, the way a real downturn or a good year would. The switch picks one; the model does not change.");
    var row = chipRow("Scenario", ["low", "base", "high"].map(function (s) { return { label: s.charAt(0).toUpperCase() + s.slice(1), v: s, k: "sc:" + s }; }), st.sc, function (s) { st.sc = s; st.d = clone(C.scenarios[s]); update(); });
    p.appendChild(row);
    var drv = el("p", "fmd-detail"); p.appendChild(drv);
    var vbox = el("p", "fmd-verdict"); p.appendChild(vbox);
    var mbox = el("div", "fmd-metrics"); p.appendChild(mbox);
    var chart = el("div", "fmd-chart"); p.appendChild(chart);
    legend(p, [[RED, "low"], [EM, "base"], [SKY, "high"]]);
    var say = live(p);

    var q = panel(host, "Two drivers at a time", "Lowest cash in 24 months, with every other driver at base. Each cell is a full run of the model. Pick a cell to load it above.");
    var S = sensitivity(), g = el("div", "fmd-sens"); g.setAttribute("role", "grid"); g.setAttribute("aria-label", "Lowest cash by price (columns) and monthly cancellation rate (rows)");
    g.appendChild(el("span", "fmd-sh", "cancel \\ price"));
    S.prices.forEach(function (pr) { g.appendChild(el("span", "fmd-sh", "£" + pr)); });
    var cells = [];
    S.churns.forEach(function (c, i) {
      g.appendChild(el("span", "fmd-sh", pct(c, 0)));
      S.prices.forEach(function (pr, j) {
        var v = S.low[i][j], b = el("button", "fmd-scell" + (v < 0 ? " is-bad" : "") + (pr === C.base.price && c === C.base.churn ? " is-base" : ""), k(v));
        b.type = "button"; b.setAttribute("data-k", "cell:" + pr + ":" + c); b.setAttribute("aria-label", "price £" + pr + ", " + pct(c, 0) + " cancellations: lowest cash " + money(v));
        b.addEventListener("click", function () { st.sc = "custom"; st.d = withD({ price: pr, churn: c }); row.set(null); update(); });
        g.appendChild(b); cells.push(b);
      });
    });
    q.appendChild(g);
    q.appendChild(el("p", "fmd-note", "Outlined: the base case. Red: cash goes below £0 at some point in the 24 months. A table like this moves two drivers and holds the rest still; a scenario moves several at once."));

    function update() {
      var v = unitMetrics(mbox, st.d); setVerdict(vbox, v);
      drv.textContent = (st.sc === "custom" ? "Your cell: " : st.sc.charAt(0).toUpperCase() + st.sc.slice(1) + ": ") + Object.keys(DLABEL).map(function (key) { return DLABEL[key] + " " + dfmt(key, st.d[key]); }).join(", ") + ".";
      chart.innerHTML = "";
      var ser = ["low", "base", "high"].map(function (s) { return { vals: run(C.scenarios[s]).cash, color: s === "low" ? RED : s === "base" ? EM : SKY, width: s === st.sc ? 3 : 1.4, dash: s === st.sc ? "" : "5 4", mark: s === st.sc }; });
      if (st.sc === "custom") ser.push({ vals: run(st.d).cash, color: "#0F2A24", width: 3, mark: true });
      lineChart(chart, ser, "Cash over 24 months for the low, base and high cases" + (st.sc === "custom" ? " and your cell" : "") + ". Selected: lowest " + money(v.low) + " in month " + v.low_month + ".");
      say.textContent = drv.textContent + " " + verdictText(v);
    }
    update();
  }

  // ------------------------------------------------------------------ the sheet viewer: trace (session 2) and review (session 6)
  var COLS = { Inputs: ["C", "F", "E", "G", "D"], Calculations: ["D"].concat(C.sheet.mcols), Outputs: ["C", "D"], Checks: ["C"] };
  function deps(wb) {
    var out = {};
    Object.keys(wb).forEach(function (sh) {
      Object.keys(wb[sh].cells).forEach(function (a) {
        var v = wb[sh].cells[a]; if (!isF(v)) return;
        refsOf(v, sh).forEach(function (r) { (out[r] = out[r] || []).push(sh + "!" + a); });
      });
    });
    return out;
  }
  function mountSheet(host, review) {
    var wb = review ? C.sheet.planted : C.sheet.clean, DEP = deps(wb);
    var st = { tab: "Calculations", sel: review ? null : "Calculations!E11", sc: 2, typed: false, flags: {}, checked: false };
    var p = panel(host, review ? "The review copy" : "Trace the model", review
      ? "This copy of the Cinderwell workbook has six planted mistakes. Every check on the Checks sheet still says TRUE. Click any cell to read its formula. Flag a row with its row button when you think it is wrong, then check your review."
      : "The Cinderwell workbook, live. Click any cell to read its formula: the cells it uses turn blue, the cells that use it turn green. Switch the scenario and watch which cells move.");
    var tabs = chipRow("Sheet", ["Inputs", "Calculations", "Outputs", "Checks"].map(function (t) { return { label: t, v: t, k: "tab:" + t }; }), st.tab, function (t) { st.tab = t; draw(); });
    p.appendChild(tabs);
    var scr = chipRow("Scenario (Inputs C4)", [1, 2, 3].map(function (s) { return { label: ["Low", "Base", "High"][s - 1], v: s, k: "sc:" + s }; }), st.sc, function (s) { st.sc = s; draw(); });
    p.appendChild(scr);
    var tools = el("div", "fmd-row");
    if (!review) {
      var ty = el("button", "fmd-chip", "Type £12,000 over Calculations E11"); ty.type = "button"; ty.setAttribute("data-k", "typeover"); ty.setAttribute("aria-pressed", "false");
      ty.addEventListener("click", function () { st.typed = !st.typed; ty.classList.toggle("is-on", st.typed); ty.setAttribute("aria-pressed", st.typed ? "true" : "false"); ty.textContent = st.typed ? "Put the formula back in E11" : "Type £12,000 over Calculations E11"; draw(); });
      tools.appendChild(ty); p.appendChild(tools);
    }
    var key = el("p", "fmd-legend");
    [[PALE, "input, typed by a person"], ["#fff", "formula"], [SOFT, "output"]].forEach(function (it) { var s = el("span"); var i = el("i"); i.style.background = it[0]; i.style.border = "1px solid " + FAINT; s.appendChild(i); s.appendChild(document.createTextNode(it[1])); key.appendChild(s); });
    p.appendChild(key);
    var grid = el("div", "fmd-sheet"); p.appendChild(grid);
    var bar = el("div", "fmd-fbar"); bar.setAttribute("aria-live", "polite"); p.appendChild(bar);
    var cons = el("p", "fmd-detail"); p.appendChild(cons);
    var out = review ? panel(host, "Check your review", "") : null, res, reveal, cmp;

    function overrides() {
      var o = { "Inputs!C4": st.sc };
      if (st.typed) o["Calculations!E11"] = 12000;
      return o;
    }
    function draw() {
      var get = evaluator(wb, overrides()), sh = wb[st.tab], W = widthOf(grid);
      var labW = W < 520 ? 132 : 250, cw = W < 520 ? 74 : 92, n = Math.max(1, Math.min(COLS[st.tab].length, Math.floor((W - labW - 8) / cw)));
      var cols = COLS[st.tab].slice(0, n);
      if (st.tab === "Inputs" && n < 5) cols = ["C", "E", "F", "G"].slice(0, n);
      var selPre = {}, selDep = {};
      if (st.sel) {
        var sv0 = cellAt(st.sel);
        if (isF(sv0)) refsOf(sv0, st.sel.split("!")[0]).forEach(function (r) { selPre[r] = 1; });
        (DEP[st.sel] || []).forEach(function (r) { selDep[r] = 1; });
      }
      grid.innerHTML = "";
      grid.style.gridTemplateColumns = labW + "px repeat(" + cols.length + ", minmax(0, 1fr))";
      var head = cols.map(function (c) {
        var h = sh.cells[c + "3"]; var v = isF(h) ? get(st.tab, c + "3") : h;
        if (st.tab === "Calculations" && c !== "D") v = "Month " + v;
        return v || c;
      });
      grid.appendChild(el("span", "fmd-gh", review ? "Row (flag it)" : "Row"));
      head.forEach(function (h, i) { var s = el("span", "fmd-gh", h); s.title = "column " + cols[i]; grid.appendChild(s); });
      Object.keys(sh.rows).map(Number).sort(function (a, b) { return a - b; }).forEach(function (r) {
        var info = sh.rows[r]; if (info[2] === "head") return;
        var fk = st.tab + ":" + r, lab;
        if (review) {
          lab = el("button", "fmd-rowlab fmd-flag" + (st.flags[fk] ? " is-on" : ""), "");
          lab.type = "button"; lab.setAttribute("data-k", "flag:" + fk); lab.setAttribute("aria-pressed", st.flags[fk] ? "true" : "false");
          lab.setAttribute("aria-label", "Flag row " + r + ", " + info[0] + (st.flags[fk] ? ", flagged" : ""));
          lab.addEventListener("click", function () { st.flags[fk] = !st.flags[fk]; if (!st.flags[fk]) delete st.flags[fk]; draw(); });
        } else lab = el("span", "fmd-rowlab");
        var b = el("b", "", r + "  " + info[0]); lab.appendChild(b);
        if (review) lab.appendChild(el("span", "fmd-flagtag", st.flags[fk] ? "Flagged" : "Flag"));
        if (info[1]) lab.appendChild(el("small", "", info[1]));
        grid.appendChild(lab);
        cols.forEach(function (c) {
          var a = c + r, key = st.tab + "!" + a, raw = cellAt(key), v = get(st.tab, a);
          var kind = (sh.inputs.indexOf(a) >= 0 || (st.typed && key === "Calculations!E11")) ? "is-input" : info[2] === "output" ? "is-output" : info[2] === "check" ? "is-check" : "";
          var btn = el("button", "fmd-cell " + kind + (selPre[key] ? " is-pre" : "") + (selDep[key] ? " is-dep" : "") + (st.sel === key ? " is-sel" : "") + (v === false ? " is-false" : ""), fmtCell(v, sh.fmt[a]));
          btn.type = "button"; btn.setAttribute("data-k", "cell:" + key);
          btn.setAttribute("aria-label", info[0] + ", " + head[cols.indexOf(c)] + ": " + fmtCell(v, sh.fmt[a]) + (isF(raw) ? ", formula " + raw : raw === null || raw === undefined ? "" : ", typed value"));
          btn.addEventListener("click", function () { st.sel = key; draw(); });
          grid.appendChild(btn);
        });
      });
      formulaBar(get);
      if (review && st.checked) score();
    }
    function cellAt(key) {
      var s = key.split("!");
      if (st.typed && key === "Calculations!E11") return 12000;
      var v = wb[s[0]].cells[s[1]]; return v === undefined ? null : v;
    }
    function goBtn(r) {
      var b = el("button", "fmd-ref", r.replace("!", " ")); b.type = "button"; b.setAttribute("data-k", "go:" + r);
      b.addEventListener("click", function () { st.sel = r; st.tab = r.split("!")[0]; tabs.set(st.tab); draw(); });
      return b;
    }
    function formulaBar(get) {
      bar.innerHTML = ""; cons.textContent = "";
      if (!st.sel) { bar.appendChild(el("span", "fmd-fnote", "Click any cell to read it.")); return; }
      var s = st.sel.split("!"), raw = cellAt(st.sel), v = get(s[0], s[1]), f = wb[s[0]].fmt[s[1]];
      var top = el("p", "fmd-fline"); top.appendChild(el("b", "", s[0] + " " + s[1]));
      top.appendChild(el("code", "", isF(raw) ? raw : (raw === null ? "(empty)" : String(raw))));
      top.appendChild(el("span", "", "= " + fmtCell(v, f)));
      bar.appendChild(top);
      var pre = isF(raw) ? refsOf(raw, s[0]) : [], dep = DEP[st.sel] || [];
      var uniq = function (a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); };
      pre = uniq(pre); dep = uniq(dep);
      var l1 = el("p", "fmd-fnote"); l1.appendChild(document.createTextNode(isF(raw) ? (pre.length > 6 ? "Uses " + pre.length + " cells, from " : "Uses: ") : "Typed in, uses nothing. "));
      (pre.length > 6 ? [pre[0], pre[pre.length - 1]] : pre).forEach(function (r) { l1.appendChild(goBtn(r)); });
      bar.appendChild(l1);
      var l2 = el("p", "fmd-fnote"); l2.appendChild(document.createTextNode(dep.length ? "Used by " + dep.length + (dep.length === 1 ? " cell: " : " cells, for example: ") : "Nothing uses this cell."));
      dep.slice(0, 4).forEach(function (r) { l2.appendChild(goBtn(r)); });
      bar.appendChild(l2);
      if (s[0] === "Calculations" && /^[A-Z]+\d+$/.test(s[1])) {
        var row = s[1].replace(/^[A-Z]+/, ""), forms = {};
        C.sheet.mcols.forEach(function (c) { var rv = cellAt("Calculations!" + c + row); var key2 = isF(rv) ? r1c1(rv, c + row) : "typed " + rv; (forms[key2] = forms[key2] || []).push(c); });
        var kinds = Object.keys(forms);
        cons.textContent = kinds.length === 1 ? "Row " + row + ": one formula, copied across all " + C.months + " months." :
          "Row " + row + ": " + kinds.length + " different contents across " + C.months + " months. " + kinds.map(function (q) { return forms[q].length + (forms[q].length > 1 ? " cells hold " : " cell holds ") + (q.indexOf("typed") === 0 ? "a typed number" : "a formula"); }).join(", ") + ".";
        cons.className = "fmd-detail" + (kinds.length > 1 ? " is-bad" : "");
      } else cons.className = "fmd-detail";
    }
    function score() {
      var P = C.sheet.plants, found = P.filter(function (q) { return st.flags[q.sheet + ":" + q.row]; });
      var extra = Object.keys(st.flags).filter(function (f) { return !P.some(function (q) { return q.sheet + ":" + q.row === f; }); });
      res.textContent = "Found " + found.length + " of " + P.length + "." + (extra.length ? " Flagged but not planted: " + extra.map(function (f) { return f.replace(":", " row "); }).join(", ") + "." : "") +
        (found.length === P.length ? " All six. Now compare the outputs below." : " Keep tracing: read each formula against its label.");
      reveal.hidden = false;
    }
    if (review) {
      var go = el("button", "fmd-chip fmd-go", "Check my review"); go.type = "button"; go.setAttribute("data-k", "check"); out.appendChild(go);
      res = live(out);
      reveal = el("div", "fmd-plants"); reveal.hidden = true; out.appendChild(reveal);
      var showAll = el("button", "fmd-chip", "Show all six, and what each one changes"); showAll.type = "button"; showAll.setAttribute("data-k", "reveal");
      reveal.appendChild(showAll);
      var list = el("div", "fmd-plist"); list.hidden = true; reveal.appendChild(list);
      showAll.addEventListener("click", function () { list.hidden = false; showAll.hidden = true; fillList(); });
      go.addEventListener("click", function () { st.checked = true; score(); });
      cmp = el("div", "fmd-cmp"); out.appendChild(cmp);
    }
    function fillList() {
      list.innerHTML = "";
      C.sheet.plants.forEach(function (q, i) {
        var d = el("div", "fmd-arow " + (st.flags[q.sheet + ":" + q.row] ? "is-pass" : "is-fail"));
        d.appendChild(el("span", "fmd-apill", st.flags[q.sheet + ":" + q.row] ? "Found" : "Missed"));
        d.appendChild(el("span", "fmd-aname", (i + 1) + ". " + q.name + " (" + q.sheet + " row " + q.row + ")"));
        d.appendChild(el("span", "fmd-anote", q.what + " " + q.how));
        list.appendChild(d);
      });
      compare();
    }
    function compare() {
      cmp.innerHTML = "";
      var gc = evaluator(C.sheet.clean, { "Inputs!C4": st.sc }), gp = evaluator(C.sheet.planted, { "Inputs!C4": st.sc });
      var rows = [["Revenue over 24 months", "Outputs", "C11", "money"], ["LTV to CAC", "Outputs", "C7", "x"], ["Lowest cash in 24 months", "Outputs", "C8", "money"], ["Clears the bar?", "Outputs", "C12", "text"], ["All checks pass", "Checks", "C10", "bool"]];
      var t = el("table", "fmd-table"), th = el("tr"); ["Output, " + ["low", "base", "high"][st.sc - 1] + " case", "Clean model", "Review copy"].forEach(function (h) { th.appendChild(el("th", "", h)); }); t.appendChild(th);
      rows.forEach(function (r) { var tr = el("tr"); tr.appendChild(el("td", "", r[0])); tr.appendChild(el("td", "", fmtCell(gc(r[1], r[2]), r[3]))); tr.appendChild(el("td", "", fmtCell(gp(r[1], r[2]), r[3]))); t.appendChild(tr); });
      var wrap = el("div", "fmd-tablewrap"); wrap.appendChild(t); cmp.appendChild(wrap);
      cmp.appendChild(el("p", "fmd-note", "Both copies report every check as TRUE. Only the review copy is wrong."));
    }
    draw();
    if (review) scr.addEventListener("click", function () { if (!list.hidden) compare(); });
  }

  // ------------------------------------------------------------------ mount
  function mount() {
    var host = document.getElementById("fmd-bench"); if (!host) return;
    var mode = host.getAttribute("data-mode") || "units";
    if (mode === "cohort") mountCohort(host);
    else if (mode === "scenario") mountScenario(host);
    else if (mode === "trace") mountSheet(host, false);
    else if (mode === "review") mountSheet(host, true);
    else mountUnits(host);
    host.appendChild(el("p", "fmd-attr", "Cinderwell is constructed for teaching. Every number here is computed in your browser from its drivers; a separate Python program, and the starter workbook in a spreadsheet app, give the same results."));
  }
  var lastW = 0;
  function start() {
    var host = document.getElementById("fmd-bench"); if (!host) return;
    lastW = host.getBoundingClientRect().width; mount();
    root.addEventListener("resize", function () {
      var w = host.getBoundingClientRect().width;
      if (Math.abs(w - lastW) > 60) { lastW = w; host.innerHTML = ""; mount(); }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})(typeof window !== "undefined" ? window : globalThis);
