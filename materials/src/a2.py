from pagelib import *

XS = "https://phoebefu6.github.io/learn-excel-sheets-with-phoebe/"
SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'
STARTER = '<a href="https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter">the starter</a>'
RED = "#991B1B"


def tall(v):
    """month-1 revenue bar height, 150px for £16,000"""
    return round(v * 150 / 16000)


def group(x, formula, typed, name):
    out = [bar(x, 220 - tall(formula), 38, tall(formula), "soft"), bar(x + 44, 220 - tall(typed), 38, tall(typed), "red"),
           label(x + 19, 214 - tall(formula), f"£{formula:,}", "S", "middle"), label(x + 63, 214 - tall(typed), f"£{typed:,}", "S", "middle"),
           label(x + 41, 240, name, "L", "middle")]
    return out


PAGE = dict(
 level=2, accent="reader can follow", aud=["Analysts, finance staff and founders who use spreadsheets", "No code: the exercise runs in the page"],
 agenda=["Inputs in one place, one formula per row, no typed numbers", "Trace the model"],
 desc="Lay out a financial model so a stranger can follow it: every driver in one coloured input cell, one formula per row on one timeline, no numbers typed into formulas, and a unit on every line. Then trace Cinderwell's workbook cell by cell.",
 sub="Session 1 ended with a driver tree on paper. This session puts it into a spreadsheet that someone else can read, check and change without asking you. Two professional standards agree on most of the rules, and disagree on a few. Both sides are shown.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Cinderwell, a constructed plant-subscription business</strong>; the business, its workbook and its stories are made up for teaching. The FAST Standard, the ICAEW Financial Modelling Code and EuSpRIG are real, and were read on 19 December 2026. Five words carry the session. An <strong>input cell</strong> holds a number a person types, such as the price. A <strong>formula</strong> calculates a number from other cells. A <strong>hard-coded number</strong> is a number typed into a formula, such as =E11*0.03. The <strong>timeline</strong> is the row of months that every calculation shares. A <strong>check</strong> is a cell that compares two ways of getting the same number and says TRUE or FALSE.",
 win="You leave with a model plan for a spreadsheet of your own: which sheets, every input with its unit and source, one timeline, one formula per calculation line, and the checks. You also leave having traced Cinderwell's revenue back to its inputs, and having seen what one typed number does.",
 parts=[
  dict(covers="inputs in one place", h2="Every driver in one cell, all on one sheet", mins=5,
   lede="Session 1's tree ended in eight drivers. Each one gets exactly one input cell, on one sheet, in one colour. Every formula that needs the number points to that cell. Change it once, and the whole model follows.",
   fig=fig("a2a", 318, "Left: the Inputs sheet as a grid. The low, base and high columns E, F and G are shaded as input cells, and so is the scenario cell C4; column C, used by the model, is white because it holds formulas. A dial beside the grid points at C4. Right: four sheets in order, Inputs, Calculations, Outputs, with Checks apart, each with its ICAEW and FAST names.", "one sheet of inputs, one colour for every input cell", [
     label(40, 28, "THE INPUTS SHEET", "A"),
     cells(40, 40, 6, 9, 52, 20, {**{(0, 1): "mint"}, **{(r, c): "mint" for r in range(1, 9) for c in (3, 4, 5)}}),
     label(118, 258, "C: used by the model", "S", "middle"),
     label(274, 258, "E, F, G: low, base, high", "S", "middle"),
     label(40, 278, "B: the driver. D: its unit. Rows 6 to 13: eight drivers.", "S"),
     dial(390, 44, "white"),
     arrow(398, 70, 356, 70),
     label(425, 140, "C4, the switch", "L", "middle"),
     label(425, 156, "1 low, 2 base, 3 high", "S", "middle"),
     label(540, 28, "FOUR SHEETS, TWO VOCABULARIES", "A"),
     box(540, 40, 300, 46, "Inputs", ["ICAEW: inputs. FAST: Foundation"], fill="mint"),
     arrow(690, 90, 690, 100),
     box(540, 104, 300, 46, "Calculations", ["ICAEW: calculations. FAST: Workings"]),
     arrow(690, 154, 690, 164),
     box(540, 168, 300, 46, "Outputs", ["ICAEW: outputs. FAST: Presentation"]),
     box(540, 232, 300, 46, "Checks", ["FAST: Control. ICAEW: checks"], dash=True),
     label(40, 306, "Constructed Cinderwell workbook. Shaded: typed by a person, 28 input cells in all.", "N")]),
   cards=[("live", "One cell for each driver, in one colour", 3, "<p>The ICAEW Financial Modelling Code, from the professional body for chartered accountants in England and Wales, asks you to \"Create a unique location for each input value\". If the price is typed in two places, one day someone changes only one of them.</p><p>Then make input cells easy to see. The Code says to distinguish them \"using a defined cell fill colour\", and not only a font colour. In Cinderwell's workbook every input cell is pale blue: 28 of them, all on the Inputs sheet. Any cell that is not blue holds a formula. A reader knows at a glance which numbers a person chose.</p>"),
     ("live", "Low, base and high, side by side", 3, "<p>Each driver has a row on the Inputs sheet. Columns E, F and G hold three typed values: low, base and high. Each column is a <strong>scenario</strong>: several drivers moved together to describe one possible future. Column C holds what the model uses. It is a formula that picks one of the three, so the model reads only column C.</p>" + code('''Inputs!C4   2                        scenario: 1 low, 2 base, 3 high
Inputs!C8   =CHOOSE($C$4,E8,F8,G8)   cancellation rate the model uses
Inputs!E8   8%     F8   6%     G8   4.5%     typed, blue''', "Change C4 to 3 and every driver in column C moves to its high value at once. Session 5 builds on this switch.")),
     ("self", "Two vocabularies, and one open argument", 3, table(["ICAEW Code", "FAST Standard", "In Cinderwell"], [["inputs", "Foundation", "Inputs sheet"], ["calculations", "Workings", "Calculations sheet"], ["outputs", "Presentation", "Outputs sheet"], ["checks", "Control", "Checks sheet"]]) + "<p>The FAST Standard (version 02c, July 2019, free to use) groups sheets as \"Foundation, Workings, Presentation, and Control\". The ICAEW Code says \"Segregate inputs (assumptions), calculations and outputs (results)\". The ideas match closely, but the words differ: Foundation also covers timing flags, not only inputs. Use one set of words in your own model and say which.</p><p><strong>Range names</strong> are a real disagreement. A range name is a word, such as Price, that stands for a cell. FAST says \"Do not use Excel Names\", with some exceptions. The ICAEW Code says \"Use clear range names where appropriate.\" Cinderwell's workbook uses plain cell references, which follows FAST. Either choice is defensible; write your rule down so everyone in the team uses the same one.</p>")],
   story="<strong>The price in three places.</strong> Cinderwell's first spreadsheet had £24 typed into the revenue row, into the LTV cell and into the investor summary. When the founder tested £26, the finance analyst changed the revenue row only. Revenue went up and LTV did not move, and the two pages of the pack disagreed. The rebuilt model has one price cell, Inputs C9, and every formula points at it. This story is constructed."),
  dict(covers="one formula per row, one timeline", h2="One formula per row, on one timeline", mins=5,
   lede="The timeline is the row of months that every calculation shares. Cinderwell's runs across columns E to AB, month 1 to month 24, with the month numbers in row 3. Each line on the Calculations sheet is one formula, written once in column E and copied across. A reader who understands one cell understands the whole row.",
   fig=fig("a2b", 326, "A grid of the Calculations sheet. Columns D for the 24-month total, then E to H for months 1 to 4, then AB for month 24. Rows: month, new subscribers, start of month, cancellations, end of month. The start-of-month row is shaded. Arrows run from each month's end-of-month cell to the next month's start-of-month cell.", "the end of one month is the start of the next, by one formula", [
     label(40, 46, "column", "S"), label(40, 62, "month, from row 3", "S"),
     *[label(270 + 80 * i, 46, t, "L", "middle") for i, t in enumerate(["D", "E", "F", "G", "H", "...", "AB"])],
     *[label(270 + 80 * i, 62, t, "S", "middle") for i, t in enumerate(["total", "1", "2", "3", "4", "...", "24"])],
     cells(230, 70, 7, 5, 80, 30, {**{(0, c): "tint" for c in range(1, 7)}, (1, 0): "soft", (3, 0): "soft", **{(2, c): "mint" for c in range(1, 7)}}),
     label(40, 119, "3  Month", "L"), label(176, 119, "number", "S"),
     label(40, 149, "5  New subscribers", "L"), label(176, 149, "people", "S"),
     label(40, 179, "6  Start of month", "L"), label(176, 179, "people", "S"),
     label(40, 209, "7  Cancellations", "L"), label(176, 209, "people", "S"),
     label(40, 239, "9  End of month", "L"), label(176, 239, "people", "S"),
     arrow(362, 226, 420, 184), arrow(442, 226, 500, 184), arrow(522, 226, 580, 184),
     label(230, 278, "E6   =IF(E$3=1,0,D9)", "L"), label(420, 278, "month 1 starts at 0", "S"),
     label(230, 296, "F6   =IF(F$3=1,0,E9)", "L"), label(420, 296, "month 2 on: last month's end", "S"),
     label(40, 318, "Constructed Cinderwell workbook. Shaded row: one formula in all 24 months, first month included.", "N")]),
   cards=[("live", "The same formula all the way across", 3, "<p>The FAST Standard's rule 3.02-01 is short: \"Formulas must be consistent\". It calls this \"one of only a few universally accepted principles of good modelling.\" The ICAEW Code agrees: \"Make formulas strictly consistent across formula blocks, so the formula can be copied and pasted across the block.\"</p><p>Cinderwell's Calculations sheet has 13 lines. Each is one formula, copied across 24 monthly columns, with a 24-month total in column D. To check a line, a reader reads one cell, not 24.</p>"),
     ("live", "The first month needs no special formula", 3, "<p>Month 1 has no previous month, so it is tempting to type 0 there and start the formula in month 2. Then the row holds two kinds of cell. The trick is to ask the timeline: if this is month 1, start at 0; if not, take last month's end.</p>" + code('''E3   1          F3   =E3+1         the timeline, row 3
E5   =Inputs!$C$6/Inputs!$C$7     new subscribers, people
E6   =IF(E$3=1,0,D9)              start of month, people
E7   =E6*Inputs!$C$8              cancellations, people
E9   =E6-E7+E5                    end of month, people''', "The $ in E$3 keeps row 3 when the formula is copied: in F6 it becomes =IF(F$3=1,0,E9). The $C$6 keeps the input cell fixed.")),
     ("self", "The money lines, and one time ruler", 2, "<p>The money lines follow the same pattern. Every one reads the subscriber line or an input cell, never a typed number.</p>" + code('''E11  =E9*Inputs!$C$9           revenue, £
E12  =E11*Inputs!$C$11         payment fees, £
E13  =E9*Inputs!$C$10          box costs, £
E14  =E11-E12-E13              contribution, £
E16  =Inputs!$C$6              marketing spend, £
E17  =Inputs!$C$12             fixed costs, £
E18  =E14-E16-E17              cash flow, £
E20  =IF(E$3=1,Inputs!$C$13,D21)   cash at start of month, £
E21  =E20+E18                  cash at end of month, £''') + "<p>FAST rule 1.01-03 says \"Maintain a consistent time ruler throughout the model\": \"each worksheet in the model should have an identical time axis.\" The ICAEW Code says \"Display time periods horizontally.\" If one sheet ran in months and another in quarters, every link between them would need a conversion, and each conversion is a place to go wrong.</p>")],
   story="<strong>The month that was different.</strong> In Cinderwell's first version, month 1 of new subscribers was typed as 500, and months 2 to 24 used the formula. When the board asked about a CAC of £50, the formula months showed 600 new subscribers and month 1 still showed 500. Nobody noticed for a week, because the first column looked like the others. This story is constructed."),
  dict(covers="no typed numbers, a unit on every line", h2="No numbers typed into formulas, and a unit on every line", mins=5,
   lede="A hard-coded number gives the right answer today and the wrong one on the day the number changes, with no sign that anything is wrong. The same goes for a number typed over a formula. A unit on every line, such as £ per month or people, tells the reader what each number means.",
   fig=fig("a2c", 304, "Left: a bar chart of month-1 revenue in Calculations E11 for the low, base and high cases. The formula gives 9,600, 12,000 and 15,600 pounds; the typed 12,000 stays at 12,000 in every case, so it is only right in the base case. Right: row 11 in the high case, with the first cell shown as wrong, and six check lights on the Checks sheet that all still say TRUE.", "a typed number is right in one case and silent in the others", [
     label(40, 30, "MONTH-1 REVENUE IN CALCULATIONS E11, £", "A"),
     *group(60, 9600, 12000, "Low"), *group(180, 12000, 12000, "Base"), *group(300, 15600, 12000, "High"),
     line(50, 222, 420, 222),
     bar(60, 258, 16, 12, "soft"), label(82, 268, "the formula", "S"),
     bar(180, 258, 16, 12, "red"), label(202, 268, "£12,000 typed over it", "S"),
     label(470, 30, "ROW 11, REVENUE, IN THE HIGH CASE", "A"),
     cells(470, 44, 8, 1, 46, 24, {(0, 0): "red"}),
     label(470, 112, "E11 holds a typed £12,000; the formula gives £15,600", "S"),
     label(470, 130, "row check: 1 typed number, 23 formulas", "R"),
     label(470, 170, "Checks sheet: all six still say TRUE", "L"),
     *[dot(480 + 24 * i, 190, 7, "pri") for i in range(6)],
     label(470, 222, "No check compares row 11 with its own formula,", "S"),
     label(470, 238, "so only a row check or a reader finds it.", "S"),
     label(40, 296, "Constructed. High case, 24-month revenue: £3,395,961 with the typed cell, £3,399,561 by formula.", "N")]),
   cards=[("live", "What counts as hard-coded", 3, "<p>The ICAEW Code defines hardcoding as \"Fixed values embedded into a formula\", and says it \"should never be used for values that could foreseeably change during the life of the model\". FAST rule 3.04-01 says \"Do not write formulas with embedded constants\", except when they are universal, such as 12 months in a year.</p><p>Cinderwell's payment fees are =E11*Inputs!$C$11, not =E11*0.03. Both give the same answer today. Only the first follows the fee when the payment provider changes it. A number typed over a formula is the same mistake in a different form: the cell looks like its neighbours and has stopped calculating. The exercise below shows it.</p>"),
     ("live", "A unit on every line", 3, "<p>FAST rule 3.05-04 says \"Include a units designator on all line items\", and adds that \"a missing unit is something that needs attention.\" The ICAEW Code says \"Label each value or set of values with the unit that applies to them.\"</p><p>Cinderwell's Inputs sheet has a unit column: £ per month, £ per new subscriber, share of subscribers per month. The Calculations sheet has one in column C: people or £. Units catch a common mistake before it happens. Is 18,000 of fixed costs a month or a year? The label says £ per month. Session 6 shows what goes wrong when a yearly number is used as a monthly one.</p>"),
     ("self", "Spreadsheet hygiene beyond the model", 2, f"<p>The rules in this session are about the layout of a financial model. Wider spreadsheet skills, such as lookups, data types, and the research on how often spreadsheets contain errors, are in <a href=\"{XS}\">Excel &amp; Sheets</a>. One habit from there matters here: when a number looks wrong, click the cell and read the formula before you trust the number. Session 6 turns that habit into a review.</p>")],
   story="<strong>A cut-and-paste error.</strong> EuSpRIG, a group founded in 1999 that collects research and real cases of spreadsheet risk, lists TransAlta in June 2003. The company took a US$24 million charge to earnings after a bidding mistake. Its chief executive called it \"literally a cut-and-paste error in an Excel spreadsheet\", one the company \"did not detect\". A layout where each row holds one formula, and every number has one home, gives a pasted value fewer places to hide.")],
 demo=dict(h2="Trace the model", lede="Use the live Cinderwell workbook below. Trace one number back to its inputs, break one cell on purpose and watch who notices, then find the same things in the starter workbook. Finish with a model plan for a spreadsheet of your own.",
  fig=fig("a2d", 236, "Four steps: trace E11 back to its inputs, type a number over it and switch the scenario, find the same layout in the starter workbook, and write a model plan of your own.", "trace it, break it, find it, plan your own", [
     cells(40, 40, 4, 3, 30, 18, {(1, 1): "mint", (0, 3): "soft"}), arrow(104, 78, 128, 62),
     label(100, 156, "Trace E11", "L", "middle"), label(100, 174, "6 min", "S", "middle"), arrow(174, 78, 214, 78),
     cells(226, 40, 4, 3, 30, 18, {(1, 0): "red"}), dial(354, 40, "white"),
     label(300, 156, "Type over it", "L", "middle"), label(300, 174, "6 min", "S", "middle"), arrow(436, 78, 476, 78),
     screen(488, 30, 130, 84, "white"), bar(502, 62, 40, 14, "mint"), bar(548, 62, 56, 14, "soft"), bar(502, 84, 102, 14, "tint"),
     label(553, 156, "Find it in the starter", "L", "middle"), label(553, 174, "5 min", "S", "middle"), arrow(632, 78, 664, 78),
     doc(676, 34, 64, 84, "mint", 4), person(760, 50, "soft"),
     label(764, 156, "Your model plan", "L", "middle"), label(764, 174, "5 min", "S", "middle"),
     label(30, 222, "A layout is good when a stranger can trace any number back to the cell a person typed.", "N")]),
  widget='    <div id="fmd-bench" data-mode="trace"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Trace E11.</strong> Six minutes. In the exercise above, the Calculations tab is open and E11, revenue in month 1, is selected. Read its formula in the bar under the grid. Click the cells it uses, one by one, until you reach blue input cells on the Inputs tab. Write the chain on paper. Then press <em>High</em> in the scenario row and note which cells on your chain move.", "★ The chain, after you have tried", """
Calculations E11  =E9*Inputs!$C$9        £12,000
  E9   =E6-E7+E5    end of month 1       500
    E5 =Inputs!$C$6/Inputs!$C$7          500
    E6 =IF(E$3=1,0,D9)  month 1: 0       0
  Inputs C9  =CHOOSE($C$4,E9,F9,G9)      £24
    C4 = 2, so it takes F9, typed £24
    C6 / C7: £30,000 / £60

High: C7 becomes £50 and C9 £26, so
E5 = 600 and E11 = 600 x £26 = £15,600"""),
   ("<strong>Type over it.</strong> Six minutes. Go back to <em>Base</em>. Press <em>Type £12,000 over Calculations E11</em> and look for any change. Then press <em>High</em>. Read E11, the line under the formula bar, and the 24-month total in column D. Open the <em>Checks</em> tab. Then press <em>Put the formula back in E11</em>.", "★ What you should have seen, after you have tried", """
Base   nothing changes: the formula gives
       £12,000 too, so the typed cell hides
High   E11 stays £12,000; the formula would
       give £15,600
       Row 11: 1 typed number, 23 formulas
       24-month revenue £3,395,961,
       not £3,399,561
Checks all still TRUE: none of them
       compares row 11 with its formula.
       Only the row check, or a reader
       clicking the cell, finds it."""),
   (f"<strong>Find it in the starter.</strong> Five minutes. Open <code>cinderwell-model.xlsx</code> from {STARTER} in Excel, Google Sheets or Numbers. Find the switch, the input colour, the unit columns and the checks. On paper: sketch the four sheets and mark where each driver lives.", "★ Where they are, after you have tried", """
Inputs C4      the scenario switch: 1, 2 or 3
Inputs C6:C13  =CHOOSE($C$4,E..,F..,G..)
Inputs E:G     low, base, high: blue fill
Inputs D       the unit of each driver
Calculations   row 3 months 1 to 24, E to AB;
               column C the unit; D the total
Checks C4:C8   five checks; C10 =AND(C4:C8)
               is the master check: one cell
               that says TRUE only if all do"""),
   ("<strong>Your model plan.</strong> Five minutes. Take the driver tree you drew in session 1 for your own decision. Write a one-page plan before you open a spreadsheet: the sheets, each input with its unit and source, the timeline, each calculation line with its unit, the outputs and at least two checks. Compare it with Cinderwell's.", "★ Cinderwell's model plan", """
Sheets    Inputs, Calculations, Outputs, Checks
Inputs    8 drivers x low, base, high, blue;
          C4 picks the case; unit on each
Timeline  months 1 to 24, columns E to AB,
          month numbers in row 3, every sheet
Lines     13, one formula each, copied across:
          new, start, cancel, end (people);
          revenue ... cash at end (£)
Outputs   contribution, payback, LTV, LTV to
          CAC, lowest cash, verdict
Checks    cohort formula, cash-flow total,
          cash tie, switch 1 to 3, rate 0 to 1""")],
  bad=("A layout nobody can follow", "Revenue: =E9*24, the price typed in.\nMonth 1 typed as 500; a formula from month 2.\nThe price also typed in the summary.\nFixed costs 18,000: a month or a year?\nMonths on one sheet, quarters on another.\n\nWhich number do you change to test £26?")),
 scripts=SCRIPTS,
 home_h2="Before session 3", home=["Open a spreadsheet you use at work. Count the input cells, and mark the ones that are not coloured or are typed in more than one place.", "Pick one calculation row. Check whether every month holds the same formula, including the first. If not, rewrite it with the first-month trick.", "Search the formulas for typed numbers. For each one, decide whether it is universal, like 12, or could change, like a fee. Move the second kind to the inputs.", "Add a unit to every line that lacks one. Session 3 builds the subscriber line, and it needs people, not just numbers."],
 quiz=[dict(q="A colleague writes Cinderwell's payment fees as =E11*0.03. Today the answer is right. What is the best response?", a=2, o=["Leave it, because the answer is right today", "Add a cell comment that explains the 0.03", "Move 3% to an input cell and point the formula at it", "Colour the formula cell blue so readers notice it"], why="The fee could change during the model's life, so both standards say it belongs in an input cell. A comment does not make the formula follow a new fee, and blue would wrongly mark a formula as an input."),
  dict(q="Someone typed £12,000 over Calculations E11. In the high case every check on the Checks sheet still says TRUE. What does that show?", a=0, o=["A check only catches what it compares, and none compares row 11 with its formula", "The typed number must be right, because the checks pass", "The Checks sheet is broken and should be deleted", "Typed numbers only matter in the base case"], why="Checks test specific equalities. A row-consistency test, or a reader clicking the cell, finds a typed number; a TRUE on the Checks sheet does not prove there is none."),
  dict(q="Your team is deciding whether to use range names such as Price. What is a fair reading of the two standards?", a=3, o=["Both standards require range names in every model", "Both standards ban range names in every model", "Only ICAEW has a view on range names, so follow it", "They disagree, so choose one rule and write it down"], why="FAST says do not use Excel names, with some exceptions; the ICAEW Code says use clear range names where appropriate. Either is defensible. What matters is one written rule that the whole team follows.")],
 sources=[(1, "Unique location for each input; fill colour for input cells; segregate inputs, calculations, outputs; strictly consistent formulas; hardcoding defined; units labels; range names where appropriate", "ICAEW Financial Modelling Code, launched late 2018; the PDF served is the 2024 printing. Read 19 December 2026"), (1, "Foundation, Workings, Presentation, Control; 3.02-01 consistent formulas; 3.04-01 no embedded constants; 3.05-04 units designator; 1.01-03 one time ruler; 3.03-08 no Excel names", "FAST Standard 02c, July 2019, CC BY 4.0. Read 19 December 2026"), (1, "TransAlta, June 2003, US$24 million, a cut-and-paste error", "EuSpRIG horror stories list, item NS10. Read 19 December 2026"), (1, "Every cell, formula and number in the exercise", "The starter workbook, cinderwell-model.xlsx, recalculated in the page; the same formulas in Excel, Google Sheets and Numbers"), (0, "Cinderwell, its workbook and its stories", "Constructed for teaching")],
 cheat=[("One home per input", "Each driver in one cell."), ("Fill colour", "Every input cell, one colour."), ("One formula per row", "Written once, copied across."), ("First month", "=IF(E$3=1,0,D9), no special cell."), ("No typed numbers", "Only universal ones, like 12."), ("Units", "On every line, inputs and calculations.")],
 next="The layout is in place. Session 3 builds the most important line in it, subscribers, from cohorts: the people who joined in each month, stacked up, and the trap in turning a yearly cancellation rate into a monthly one.")
