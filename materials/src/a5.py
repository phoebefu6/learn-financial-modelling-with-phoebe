from pagelib import *

BC = "https://phoebefu6.github.io/learn-business-cases-roi-with-phoebe/"
SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'

DRV = ["Marketing", "CAC", "Cancel rate", "Price", "Cost per box", "Fee", "Fixed costs"]
ROWY = [81 + 22 * i for i in range(7)]

# the sensitivity table, map section 7: rows 4% to 8%, columns £20 to £28
PRICES = [20, 22, 24, 26, 28]
RATES = ["4%", "5%", "6%", "7%", "8%"]
LOW = [["-£33,889", "£98,050", "£169,830", "£215,580", "£247,149"],
       ["-£76,941", "£79,225", "£159,831", "£209,313", "£243,266"],
       ["-£118,302", "£55,656", "£147,969", "£202,245", "£238,223"],
       ["-£155,783", "£23,465", "£133,641", "£194,454", "£233,329"],
       ["-£189,818", "-£19,406", "£115,740", "£184,819", "£227,292"]]
CX = [150 + j * 132 for j in range(5)]
CY = [60 + i * 44 for i in range(5)]


def sens_cells():
    out = []
    for i in range(5):
        for j in range(5):
            v = LOW[i][j]
            f = "red" if v.startswith("-") else ("mint" if (i, j) == (2, 2) else "white")
            out.append(box(CX[j], CY[i], 120, 34, v, [], fill=f, center=True))
    return out


PAGE = dict(
 level=3, accent="switches", aud=["Analysts, finance staff and founders who use spreadsheets", "No code: the exercise runs in the page"],
 agenda=["Scenario or sensitivity, one switch, two drivers at a time", "One switch, three cases"],
 desc="Move several drivers together to describe one possible future, or move one or two and hold the rest still. Build one switch that runs Cinderwell's low, base and high cases through the same model, then read a table that moves price and cancellations at once.",
 sub="Session 4 held every other driver still while one moved. Real drivers do not wait their turn: a bad year raises the cost of winning subscribers and the share who leave at the same time. This session tests drivers together, with one switch and one table.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Cinderwell, a constructed plant-subscription business</strong>; its numbers and stories are made up for teaching. The standards and articles quoted here are real, and were read on 19 December 2026. A <strong>scenario</strong> moves several drivers together to describe one possible future. A <strong>sensitivity</strong> moves one or two drivers and holds the rest still. A <strong>switch</strong> is one input cell that picks which scenario the whole model uses.",
 win="You leave with Cinderwell's low, base and high cases and what each says, a way to read a two-driver table from its edge, and a low, base and high column set for a model of your own.",
 parts=[
  dict(covers="scenario or sensitivity", h2="Scenario or sensitivity: two different questions", mins=5,
   lede="A sensitivity asks: what if only this changes? A scenario asks: what if this kind of year happens? The first moves one or two drivers and holds the rest. The second moves several drivers together, because in that year they would move together.",
   fig=fig("a5a", 300, "Left: Cinderwell's seven drivers in a grid with low, base and high columns. In the low column, CAC, cancel rate and cost per box are shaded; in the high column, price is shaded too. A dial beside it picks one column. Right: the same drivers in one column, with only price and cancel rate shaded and the other five held at base.", "a scenario moves several drivers at once; a sensitivity moves one or two", [
     label(40, 24, "SCENARIO: SEVERAL DRIVERS MOVE TOGETHER", "A"),
     label(157, 42, "Low", "S", "middle"), label(211, 42, "Base", "S", "middle"), label(265, 42, "High", "S", "middle"),
     *[label(40, y + 4, n, "S") for n, y in zip(DRV, ROWY)],
     cells(130, 48, 3, 7, 54, 22, {**{(r, 1): "soft" for r in range(7)}, (1, 0): "mint", (2, 0): "mint", (4, 0): "mint", (1, 2): "mint", (2, 2): "mint", (3, 2): "mint", (4, 2): "mint"}),
     arrow(318, 115, 298, 115),
     dial(326, 80, "white"),
     label(361, 172, "one switch", "S", "middle"), label(361, 188, "picks a column", "S", "middle"),
     line(440, 40, 440, 230, dash=True),
     label(470, 24, "SENSITIVITY: ONE OR TWO MOVE", "A"),
     label(590, 42, "Test", "S", "middle"),
     *[label(470, y + 4, n, "S") for n, y in zip(DRV, ROWY)],
     cells(550, 48, 1, 7, 80, 22, {(0, 0): "soft", (1, 0): "soft", (2, 0): "mint", (3, 0): "mint", (4, 0): "soft", (5, 0): "soft", (6, 0): "soft"}),
     label(644, 118, "moved: cancel rate", "S"), label(644, 140, "and price", "S"),
     label(644, 196, "the other five", "S"), label(644, 212, "held at base", "S"),
     label(40, 254, "Low moves CAC, cancel rate and cost; high moves price as well.", "S"),
     label(470, 254, "Each answer says: if only this changed.", "S"),
     label(40, 288, "Constructed Cinderwell drivers. Shaded pale blue: the drivers that move.", "N")]),
   cards=[("live", "Two words, two jobs", 3, "<p>The Corporate Finance Institute (CFI), a training provider, defines both in two articles by Tim Vipond, April 2020. Scenario analysis is \"examining and evaluating possible events or scenarios that could take place in the future\". Sensitivity analysis shows \"how the different values of a set of independent variables affect a specific dependent variable\": one output, a few inputs. CFI adds: \"It is important not to confuse Financial Sensitivity Analysis with Financial Scenario Analysis.\"</p><p>A sensitivity tells you which driver the answer leans on. A scenario tells you what happens to the business in one kind of year.</p>"),
     ("live", "Cinderwell's three cases", 3, table(["Driver", "Low", "Base", "High"], [["Cost to win one subscriber (CAC)", "£75", "£60", "£50"], ["Monthly cancellation rate", "8%", "6%", "4.5%"], ["Price per box", "£24", "£24", "£26"], ["Cost per box", "£14", "£13", "£12.50"], ["Marketing, fee, fixed costs, cash at the start", "same", "same", "same"]]) + "<p>Each case tells one story. Low: ads cost more, more subscribers leave, and the supplier raises prices. High: word of mouth lowers CAC, subscribers stay longer, and the brand can charge £26. The marketing spend stays at £30,000 a month in all three, so CAC alone sets how many subscribers it wins: 400 a month in the low case, 600 in the high.</p>"),
     ("self", "Why test drivers together", 2, "<p>Session 4 quoted Bill Gurley, an investor at Benchmark, writing in 2012 that the inputs of the LTV formula \"are interdependent not independent\". A scenario takes that seriously: when ad prices rise, the subscribers they win are often the ones who leave sooner.</p><p>The numbers show the gap. Raise CAC to £75 alone and payback is 7.3 months. In the low case, where box cost and cancellations move too, it is 8.1. Raise cancellations to 8% alone and the lowest cash in 24 months is still £115,740. In the low case it is -£99,869.</p>")],
   story="<strong>The standard asks for an engine.</strong> The ICAEW Financial Modelling Code, from the professional body for chartered accountants in England and Wales, says: \"The aim of the builder should be to provide 'an engine' through which alternative scenarios and sensitivities can be passed.\" The model stays the same; only the inputs change. Part 2 builds that engine for Cinderwell with one cell."),
  dict(covers="one switch", h2="One switch, one model, three cases", mins=5,
   lede="Put the low, base and high values side by side on the Inputs sheet. Add one cell that says which case to use. Every formula in the model reads the chosen column, so the same formulas run all three cases.",
   fig=fig("a5b", 330, "Left: the Inputs sheet as a grid with columns C to G. Cell C4 is shaded: it holds 2. Column F, the base values, is shaded, and a curved arrow carries it into column C, the values the model uses. Right: a bar chart of the lowest cash in 24 months for each case: low minus 99,869 pounds in month 24, base 147,969 pounds in month 13, high 259,507 pounds in month 7.", "one cell picks the column; the same model gives three answers", [
     label(40, 24, "INPUTS SHEET", "A"),
     *[label(65 + i * 50, 44, c, "S", "middle") for i, c in enumerate("CDEFG")],
     label(32, 84, "4", "S", "end"), label(32, 155, "6-13", "S", "end"),
     cells(40, 50, 5, 9, 50, 20, {(0, 0): "mint", **{(r, 3): "soft" for r in range(1, 9)}, **{(r, 0): "tint" for r in range(1, 9)}}),
     path("M215 256 C215 284 65 284 65 260", arrow=True),
     label(40, 300, "=CHOOSE($C$4,E6,F6,G6)", "L"),
     label(40, 316, "C4 = 2, so column C takes F, the base", "S"),
     label(334, 132, "C4 = 1, 2, 3", "S", "middle"),
     arrow(302, 144, 366, 144),
     label(390, 24, "LOWEST CASH IN 24 MONTHS", "A"),
     line(380, 190, 740, 190),
     label(750, 194, "£0", "S"),
     bar(400, 190, 80, 46, "red"),
     bar(520, 122, 80, 68, "soft"),
     bar(640, 70, 80, 120, "soft"),
     label(440, 256, "-£99,869", "R", "middle"),
     label(560, 114, "£147,969", "L", "middle"),
     label(680, 62, "£259,507", "L", "middle"),
     label(440, 282, "Low, month 24", "S", "middle"),
     label(560, 282, "Base, month 13", "S", "middle"),
     label(680, 282, "High, month 7", "S", "middle"),
     label(390, 316, "Constructed Cinderwell. Bar heights to scale.", "N")]),
   cards=[("live", "One cell picks the case", 3, "<p>In the starter workbook, Inputs C4 holds 1, 2 or 3. Columns E, F and G hold the low, base and high value of each driver. Column C, the values the model uses, picks one of them:</p>" + code('''Inputs!C4    2                          1 low, 2 base, 3 high
Inputs!C6    =CHOOSE($C$4,E6,F6,G6)     marketing spend
Inputs!C7    =CHOOSE($C$4,E7,F7,G7)     CAC
Inputs!C8    =CHOOSE($C$4,E8,F8,G8)     cancellation rate
Inputs!C9    =CHOOSE($C$4,E9,F9,G9)     price per box
Inputs!C13   =CHOOSE($C$4,E13,F13,G13)  cash at the start''', "The same formula runs down rows 6 to 13. The $ keeps C4 fixed when it is copied.") + "<p>Calculations, Outputs and Checks read only column C. None of them knows there are three cases.</p>"),
     ("live", "What the switch shows", 3, table(["Output", "Low", "Base", "High"], [["Contribution per subscriber", "£9.28", "£10.28", "£12.72"], ["Payback, months", "8.1", "5.8", "3.9"], ["LTV to CAC", "1.55", "2.86", "5.65"], ["Lowest cash", "-£99,869", "£147,969", "£259,507"], ["Cash at month 24", "-£99,869", "£265,877", "£911,170"], ["Clears the bar", "No", "No", "Yes"]]) + "<p>The low case fails on every count: LTV to CAC below 3, payback over 6 months, and cash below £0, still falling in month 24. The high case clears all three. The base case sits between them and fails on one.</p>"),
     ("self", "Should the switch sit on the dashboard?", 2, "<p>Many readers want the switch next to the outputs. The two main standards differ here. The ICAEW Code allows key inputs on a dashboard \"if the input is very clearly identified.\" The FAST Standard, a free rulebook for model layout (version 02c, July 2019), keeps inputs on their own sheets: its rule 1.01-01 says \"Group or separate worksheets by type: Foundation, Workings, Presentation, and Control\". Cinderwell keeps C4 on Inputs, coloured blue like every input. Either way, a reader must be able to see which case the outputs show.</p>")],
   story="<strong>Three copies.</strong> Cinderwell's first plan had three files: low, base and high, each a copy of the whole model. The finance analyst found the payment fee typed wrong and fixed it in the base file. The low and high files kept the old mistake. At the board meeting the three cases disagreed for a reason nobody could see. One model with one switch means a fix lands once and every case uses it. This story is constructed."),
  dict(covers="two drivers at a time", h2="Two drivers at a time: a table with an edge", mins=5,
   lede="A two-driver table runs the model once for every pair of values and writes one output in each cell. Here, the output is the lowest cash in 24 months; the drivers are price and the monthly cancellation rate. Every other driver stays at base.",
   fig=fig("a5c", 330, "A five by five table of the lowest cash in 24 months. Columns are price 20, 22, 24, 26 and 28 pounds; rows are cancellation rates 4 to 8 percent. The whole 20 pound column is negative, and so is 22 pounds at 8 percent. A dashed line traces the edge between negative and positive cells. The base cell, 24 pounds at 6 percent, holds 147,969 pounds.", "read the table from the edge where cash turns negative", [
     label(40, 20, "LOWEST CASH IN 24 MONTHS, OTHER DRIVERS AT BASE", "A"),
     *[label(CX[j] + 60, 50, f"£{p}", "L", "middle") for j, p in enumerate(PRICES)],
     *[label(132, CY[i] + 21, r, "L", "end") for i, r in enumerate(RATES)],
     label(40, 150, "Cancel", "S"), label(40, 166, "rate a", "S"), label(40, 182, "month", "S"),
     *sens_cells(),
     path("M276 56 L276 231 L408 231 L408 278", dash=True, color="#991B1B"),
     label(150, 300, "Red: cash falls below £0. Dashed: the edge. Pale blue: the base case.", "S"),
     label(40, 322, "Constructed Cinderwell. Price across, cancellations down; each cell is one full run.", "N")]),
   cards=[("live", "Read it from the edge", 3, "<p>Do not read 25 numbers. Find the edge where the answer changes from yes to no, and read along it. At £20 a box, cash falls below £0 at every cancellation rate. At £22, it stays above £0 until cancellations reach 8%, where it falls to -£19,406. From £24 up, every cell stays positive.</p><p>So the edge says: price matters most below £24, and cancellations decide the answer only near the edge. That tells the founder which number to watch.</p>"),
     ("live", "What the table does not test", 3, "<p>This table tests one output: cash. The base cell shows £147,969, comfortably positive, yet the base case fails the bar, because LTV to CAC is 2.86. A positive cell is not a yes.</p><p>It also holds CAC and box cost still. If a lower price brought in subscribers who leave sooner, the real case would move down the table and across it at once. That is what the scenarios in Part 2 are for.</p>"),
     ("self", "Ranking drivers, and the value that flips a decision", 2, f"<p>Two further tools sit next to these. A tornado chart ranks many drivers by how far each one moves an answer. A switching value is the value of one driver at which a decision changes from yes to no. Both are taught in <a href=\"{BC}\">Business Cases &amp; ROI</a>. In the table above, the edge is a rough switching value for cash: between £20 and £22 at most cancellation rates.</p>")],
   story="<strong>The price cut.</strong> The marketing manager proposed £22 a box to win more subscribers. At 6% cancellations, the table says cash bottoms at £55,656: tight, but above £0. The founder read along the edge: if cancellations reached 8%, the same price takes cash to -£19,406. The decision became a question about cancellations, and the founder asked what evidence the marketing manager had about them. This story is constructed.")],
 demo=dict(h2="One switch, three cases", lede="Run the three cases with the switch, read the two-driver table from its edge, try the switch in the starter workbook, then build a low, base and high column set for a model of your own.",
  fig=fig("a5d", 236, "Four steps: run the three cases with the switch, read the table from its edge, change Inputs C4 in the workbook, and write the low, base and high columns for your own model.", "switch, edge, workbook, your own", [
     dial(70, 38, "mint"), label(105, 156, "Three cases", "B", "middle"), label(105, 174, "6 min", "S", "middle"), arrow(160, 74, 204, 74),
     cells(216, 36, 5, 4, 26, 18, {(0, 0): "red", (1, 0): "red", (2, 0): "red", (3, 0): "red", (3, 1): "red", (2, 2): "mint"}), label(281, 156, "Read the edge", "L", "middle"), label(281, 174, "5 min", "S", "middle"), arrow(358, 74, 402, 74),
     cells(414, 36, 4, 4, 30, 18, {(0, 0): "mint", (1, 2): "soft", (2, 2): "soft", (3, 2): "soft"}), label(474, 156, "Inputs C4", "L", "middle"), label(474, 174, "5 min", "S", "middle"), arrow(546, 74, 590, 74),
     doc(604, 30, 70, 88, "white", 4), person(700, 50, "soft"), label(720, 156, "Your own cases", "L", "middle"), label(720, 174, "6 min", "S", "middle"),
     label(30, 222, "One model, one switch: a fix lands once and every case uses it.", "N")]),
  widget='    <div id="fmd-bench" data-mode="scenario"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Three cases.</strong> Six minutes. In <em>One switch, three cases</em> above, pick <em>Low</em>, <em>Base</em> and <em>High</em> in turn. For each, write down LTV to CAC, the months to earn back CAC, the lowest cash and its month, and whether the case clears the bar. Then say which single output fails first in the low case.", "★ The three cases, after you have tried", """
          Low        Base       High
LTV/CAC   1.55       2.86       5.65
Payback   8.1        5.8        3.9 months
Lowest    -£99,869   £147,969   £259,507
 month    24         13         7
Clears    No         No         Yes

Low fails on all three counts. Base fails
on LTV to CAC only. High clears all three."""),
   ("<strong>Read the edge.</strong> Five minutes. In <em>Two drivers at a time</em>, click cells to load them above. Find the edge where the lowest cash turns negative. Then click the base cell, £24 at 6%, and read the verdict line: does a positive cell mean yes?", "★ The edge, after you have tried", """
£20  negative at every rate (-£33,889 at 4%
     to -£189,818 at 8%)
£22  negative only at 8% (-£19,406)
£24  and above: positive in every cell

Base cell: £147,969, but the verdict is
No. LTV to CAC is 2.86, below 3. The table
tests cash only."""),
   ("<strong>The switch in the workbook.</strong> Five minutes. Open <code>cinderwell-model.xlsx</code> from <a href=\"https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter\">the starter</a> in Excel, Google Sheets or Numbers. On Inputs, change C4 from 2 to 1, then to 3. Watch Outputs C8 and C12, and Checks C10. On paper: write the low and high value of four drivers, and work out contribution per subscriber for each case by hand.", "★ What moves, after you have tried", """
C4   Outputs C8    Outputs C12   Checks C10
1    -£99,869      No            TRUE
2    £147,969      No            TRUE
3    £259,507      Yes           TRUE

Contribution by hand:
low   £24 x (1 - 3%) - £14    = £9.28
high  £26 x (1 - 3%) - £12.50 = £12.72"""),
   ("<strong>Your own cases.</strong> Six minutes. For a model you use, pick three or four drivers that would move together in a bad year. Write one line saying what that year looks like, then the low, base and high value of each driver, with its source. Add a switch cell, and CHOOSE in the column the model reads.", "★ Cinderwell's low case, as written", """
Story   Ad prices rise after a rival launches;
        newer subscribers leave sooner; the
        supplier raises prices.
CAC            £60  ->  £75   last quarter's
                              worst month
Cancel rate    6%   ->  8%    worst month in
                              billing history
Cost per box   £13  ->  £14   supplier quote
Switch  Inputs C4: 1 low, 2 base, 3 high""")],
  bad=("Scenarios that are not scenarios", "Cinderwell_low.xlsx, Cinderwell_base_v3.xlsx,\nCinderwell_high_FINAL.xlsx: three copies.\nLow case: cancellations 8%, nothing else.\nHigh case: every driver at its best value.\nNo line saying what year each one describes.\n\nWhich file has the fee fix?")),
 scripts=SCRIPTS,
 home_h2="Before session 6", home=["Write a low and a high case for a model you use. Give each a one-line story of the year it describes, and say which drivers move together in it.", "Replace any copied scenario files with one switch cell and CHOOSE, so every case runs through the same formulas.", "Build a five by five table of one output against two drivers. Mark the edge where the answer changes, and write one sentence about what it tells the person who decides.", "List what your table does not test: the outputs it leaves out and the drivers it holds still."],
 quiz=[dict(q="The board asks: what happens if cancellations rise to 8%, everything else as planned? What has it asked for?", a=1, o=["A scenario, because the answer describes a possible future", "A sensitivity: one driver moves and the rest are held still", "A check, because it compares two numbers", "A low case, because 8% is Cinderwell's low value"], why="One driver moves and the rest stay at base: that is a sensitivity. A low case moves CAC and box cost as well, and gives a much worse answer: -£99,869 instead of £115,740."),
  dict(q="Why does Cinderwell use one switch cell instead of three copies of the model?", a=0, o=["A fix made once reaches every case, because all three run through the same formulas", "CHOOSE calculates faster than three separate files", "Three copies would break the FAST rule on units", "One switch makes the low case look less bad"], why="Copies drift. A fix lands in one and not the others, and the cases disagree for reasons nobody can see. One model with a switch keeps them the same."),
  dict(q="In the two-driver table, £24 at 6% shows lowest cash of £147,969. What can you conclude?", a=3, o=["The base case clears the bar", "Price no longer matters at 6%", "Cancellations above 6% would make cash negative", "Cash passes at base, but the table says nothing about LTV to CAC, which fails at 2.86"], why="The table tests one output. The base case passes on cash and payback but fails on LTV to CAC. Cash stays positive at £24 even at 8%: £115,740.")],
 sources=[(1, "Scenario and sensitivity analysis, and the line on not confusing them", "Tim Vipond, Corporate Finance Institute, Scenario Analysis (6 April 2020) and What is Sensitivity Analysis? (7 April 2020). Read 19 December 2026"), (1, "A model as an engine for scenarios and sensitivities; key inputs on dashboards if very clearly identified", "ICAEW Financial Modelling Code, launched late 2018; the PDF served is the 2024 printing"), (1, "Separate worksheets by type: Foundation, Workings, Presentation, Control", "FAST Standard 02c, July 2019, rule 1.01-01"), (1, "LTV's inputs are interdependent", "Bill Gurley, Above the Crowd, 4 September 2012"), (1, "The three cases, the switch and the two-driver table", "Calculated from Cinderwell's drivers. A separate Python program, the page and the starter workbook, recalculated in a spreadsheet app, give the same results"), (0, "Cinderwell, its cases and its stories", "Constructed for teaching")],
 cheat=[("Sensitivity", "One or two drivers move; the rest hold."), ("Scenario", "Several move together: one possible year."), ("One switch", "Inputs C4 picks low, base or high."), ("CHOOSE", "=CHOOSE($C$4,E6,F6,G6) in column C."), ("Read the edge", "Where yes turns to no."), ("One output", "A table tests only what it shows.")],
 next="Every case today ran through the same formulas, so one wrong formula is wrong in all three. Session 6 adds checks that can fail, and reviews a copy of Cinderwell's model with six planted mistakes.")
