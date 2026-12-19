#!/usr/bin/env python3
"""Write index.html for learn-financial-modelling-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("🌳", G, "Start from the decision, name the outputs and the bar they must clear, then break them into drivers you can observe.", ["The question", "Outputs and bar", "Driver tree"], None),
 "a2": ("🧱", G, "A layout a stranger can follow: inputs in one place, one formula per row, a unit on every line, one timeline.", ["Inputs apart", "One formula a row", "Units"], None),
 "a3": ("🍰", Y, "Revenue built from monthly cohorts, and the trap of turning a yearly cancellation rate into a monthly one.", ["Cohorts", "The layer cake", "Monthly vs yearly"], None),
 "a4": ("🪴", Y, "Contribution, CAC, payback and LTV, and why LTV is argued about. Drive the model to clear the bar.", ["Contribution", "CAC and payback", "LTV"], "the main exercise"),
 "a5": ("🎚️", O, "One switch for low, base and high cases, and a table that moves two drivers at once.", ["Scenarios", "One switch", "Sensitivity"], None),
 "a6": ("🔍", O, "Checks that can fail, and a review of a workbook with six planted mistakes that every check misses.", ["Checks", "Six mistakes", "Review"], "final review"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), []
SHORT = {"a1": "Driver tree", "a2": "Layout", "a3": "Cohorts", "a4": "Unit economics", "a5": "Scenarios", "a6": "Review"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"Session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "Financial\nModelling", "centerColor": "#064236", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    paths = "\n".join([
        path("🌱 New to modelling", [(f"S{i}", L[f"a{i}"]) for i in range(1, 7)], "in order, one or two a week"),
        path("📈 I run a subscription business", [("S1", L["a1"]), ("S3", L["a3"]), ("S4", L["a4"]), ("S5", L["a5"])], "drivers, cohorts, unit economics, scenarios"),
        path("🧮 I review other people's models", [("S2", L["a2"]), ("S5", L["a5"]), ("S6", L["a6"])], "layout, switches, checks and review"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Build a driver-based financial model a reader can audit: the driver tree, a clear layout, revenue from cohorts, unit economics, scenarios, and checks. Six hands-on sessions with a live model and a starter workbook.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Financial Modelling with Phoebe">
<meta property="og:description" content="Build a driver-based financial model a reader can audit: the driver tree, a clear layout, revenue from cohorts, unit economics, scenarios, and checks. Six hands-on sessions with a live model and a starter workbook.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-financial-modelling-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-financial-modelling-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Financial Modelling with Phoebe">
<meta name="twitter:description" content="Build a driver-based financial model a reader can audit: the driver tree, a clear layout, revenue from cohorts, unit economics, scenarios, and checks. Six hands-on sessions with a live model and a starter workbook.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-financial-modelling-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Financial Modelling with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Business</div>
    <h1>Financial <span class="accent">Modelling</span></h1>
    <p class="sub">For analysts, finance staff and founders who use spreadsheets. Most models that go wrong were started without a question, typed numbers where formulas belong, and were never checked. Build one that is right and that a stranger can audit: the driver tree, a clear layout, revenue from cohorts, unit economics, scenarios and checks. Every session drives the same live model, and the starter is a real workbook.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="5">5</b><span>live model exercises</span></div>
      <div class="stat"><b data-count="6">6</b><span>planted mistakes to find</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🧾</h2>
      <p class="plede">Each session ends with one page for your own data. The worked example is a plant-subscription business with eight drivers and 24 months.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>building</span>
      <span><i style="background:#FB923C"></i>checked and explained</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Bring a model you already use, or use Cinderwell's.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The business is made up, and the modelling standards, the guides and the cases are real. Here is which is which.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Cinderwell, its drivers, its bar and its 24 months</td><td>Constructed for teaching, and labelled on the pages</td></tr>
      <tr><td>The starter: two workbooks and two CSV files</td><td>Yours to keep and change. The model workbook has live formulas; the review workbook has six planted mistakes. They open in Excel, Google Sheets or Numbers. <a href="https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter">Read the starter</a></td></tr>
      <tr><td>Results of the exercises</td><td>Calculated in your browser from the drivers, and matched by a separate Python program and by a spreadsheet app recalculating the starter workbook. They show how a model behaves, not how any real business will</td></tr>
      <tr><td>The FAST Standard, the ICAEW Financial Modelling Code, the guides, reports and quotes</td><td>Read at the original source on 19 December 2026</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">All six sessions at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-financial-modelling-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Next: <a href="https://phoebefu6.github.io/learn-business-cases-roi-with-phoebe/">Business Cases &amp; ROI ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
