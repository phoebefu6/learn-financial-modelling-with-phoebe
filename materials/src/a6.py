from pagelib import *

F = "https://phoebefu6.github.io/learn-finance-with-phoebe/"
ES = "https://phoebefu6.github.io/learn-excel-sheets-with-phoebe/"
BC = "https://phoebefu6.github.io/learn-business-cases-roi-with-phoebe/"
SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'

CROWS = [("Contribution", "row 14"), ("Marketing", "row 16"), ("Fixed costs", "row 17"), ("Cash flow", "row 18")]

PAGE = dict(
 level=3, accent="model review", aud=["Analysts, finance staff and founders who use spreadsheets", "No code: the exercise runs in the page"],
 agenda=["Checks that can fail, what a review finds, a routine", "Review the planted copy"],
 desc="Build checks that can say FALSE, and learn what a review finds that checks cannot. Then review a copy of Cinderwell's model with six planted mistakes, every one of them hidden behind checks that all say TRUE.",
 sub="Session 5 ran three cases through one set of formulas, so one wrong formula is wrong in all three. This session adds checks that can catch some mistakes, and a review routine for the ones no check will catch.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Cinderwell, a constructed plant-subscription business</strong>; its numbers, its workbook and its stories are made up for teaching. The ICAEW Code, the JPMorgan task force report and the other sources quoted here are real, and were read on 19 December 2026. A <strong>check</strong> is a cell that compares two ways of getting the same number and says TRUE or FALSE. A <strong>review</strong> is a second person reading the model to find what is wrong before anyone relies on it.",
 win="You leave with Cinderwell's five checks and the question that tests each one, a review routine of four moves, your result on the planted copy, and a review note for a model of your own.",
 parts=[
  dict(covers="checks that can fail", h2="Checks that can fail", mins=5,
   lede="A check works out the same number by two routes and compares them. If they agree, it says TRUE. If a formula breaks one route, it says FALSE. A check is worth exactly as much as the mistakes that could make it FALSE.",
   fig=fig("a6a", 320, "Part of the Calculations sheet: rows 14, 16, 17 and 18, with the 24-month totals in column D. One route takes contribution minus marketing minus fixed costs; the other is the cash flow total, the sum of 24 monthly cash flows. Both arrows meet at Checks C5, which says TRUE when they agree. Five check lights then feed the master check in C10.", "two routes to one number meet in a check", [
     label(40, 24, "CALCULATIONS: TOTALS IN COLUMN D", "A"),
     *[label(40, 104 + i * 24, n, "S") for i, (n, r) in enumerate(CROWS)],
     *[label(130, 104 + i * 24, r, "S") for i, (n, r) in enumerate(CROWS)],
     cells(174, 64, 5, 4, 44, 24, {(0, 0): "soft", (1, 0): "soft", (2, 0): "soft", (3, 0): "soft"}),
     path("M196 60 L196 50 L560 50 L560 106", arrow=True),
     label(330, 42, "route 1: D14 - D16 - D17", "L"),
     path("M196 188 L196 214 L560 214 L560 168", arrow=True),
     label(330, 232, "route 2: D18, the sum of 24 cash flows", "L"),
     box(470, 110, 180, 54, "Checks C5", ["TRUE if they agree"], fill="mint"),
     arrow(654, 137, 698, 137),
     *[dot(716, 97 + i * 20, 7, "pri") for i in range(5)],
     label(716, 210, "C4 to C8", "S", "middle"),
     arrow(734, 137, 760, 137),
     box(764, 110, 90, 54, "C10", ["master"], fill="soft"),
     label(40, 268, "Ask of every check: what would make it FALSE?", "L"),
     label(40, 304, "Constructed Cinderwell workbook. Formulas as in the starter.", "N")]),
   cards=[("live", "Equality checks, and one master check", 3, "<p>The ICAEW Code asks modellers to \"Include an equality check for each set of values that are calculated separately but ought to be equal\". It adds: \"A master check tests whether any checks in the model are in breach and alerts the user if any are.\"</p><p>Cinderwell has five checks and a master. Three are equality checks: subscribers against a formula for the whole cohort stack, the cash-flow total against its parts, and month-24 cash against the start plus every cash flow. Two test that inputs make sense: the scenario switch is 1, 2 or 3, and the cancellation rate is between 0 and 1.</p>"),
     ("live", "The checks, as written", 3, code('''C4   =ABS(Calculations!AB9-Inputs!C6/Inputs!C7*(1-(1-Inputs!C8)^Calculations!AB3)/Inputs!C8)<0.001
C5   =ABS(Calculations!D18-(Calculations!D14-Calculations!D16-Calculations!D17))<0.01
C6   =ABS(Calculations!AB21-(Inputs!C13+Calculations!D18))<0.01
C7   =OR(Inputs!C4=1,Inputs!C4=2,Inputs!C4=3)
C8   =AND(Inputs!C8>0,Inputs!C8<1)
C10  =AND(C4:C8)''', "The Checks sheet of the starter workbook. ABS(...) < 0.01 allows for tiny rounding differences.") + "<p>Each equality check has a number from the model on one side and a separate route to it on the other. C10 is TRUE only if all five are TRUE.</p>"),
     ("self", "The test of a check: what makes it FALSE?", 2, "<p>Go through them. C4 turns FALSE if anyone types over a subscriber number in Calculations row 9. C5 turns FALSE if the cash-flow formula in row 18 stops matching contribution minus marketing minus fixed costs. C6 turns FALSE if a cash cell is typed over. C7 turns FALSE if someone types 4 into the switch. C8 turns FALSE if the rate is entered as 6 instead of 6%.</p><p>If you cannot name anything that would make a check FALSE, it is not a check. It is a cell that always says TRUE.</p>")],
   story="<strong>The check that went FALSE.</strong> The operations manager wanted month 5 to match the billing system, and typed a subscriber number over Calculations row 9. The master check on Cinderwell's Checks sheet turned FALSE at once. The finance analyst followed it to C4, the cohort check, and found the typed cell in minutes. The typed number was put back as a formula, and the difference went into a note on the Inputs sheet. This story is constructed."),
  dict(covers="what a review finds", h2="What a review finds that checks do not", mins=5,
   lede="A check compares two routes. If both routes use the same wrong idea, they agree, and the check says TRUE. Only a person reading the formula against what it was meant to do can find that kind of mistake.",
   fig=fig("a6b", 300, "Bars for an old rate and a new rate of similar length. Their average is a bar between them; their sum is a bar twice as long. Below, the change divided by the average gives a bar, and the change divided by the sum gives a bar half as long, marked red.", "divide by the sum instead of the average, and the answer halves", [
     label(40, 30, "THE SAME CHANGE, DIVIDED TWO WAYS", "A"),
     label(40, 63, "old rate", "S"), bar(190, 48, 200, 22, "soft"),
     label(40, 93, "new rate", "S"), bar(190, 78, 240, 22, "soft"),
     label(444, 93, "the change: new minus old", "S"),
     label(40, 133, "their average", "S"), bar(190, 118, 220, 22, "mint"),
     label(424, 133, "what the modeller intended", "S"),
     label(40, 163, "their sum", "S"), bar(190, 148, 440, 22, "red"),
     label(644, 163, "what the sheet used", "S"),
     line(30, 188, 850, 188, dash=True),
     label(40, 223, "change / average", "S"), bar(190, 208, 240, 22, "mint"),
     label(40, 253, "change / sum", "S"), bar(190, 238, 120, 22, "red"),
     label(324, 253, "half the size: volatility looks smaller", "R"),
     label(40, 288, "Drawn from the task force report, 16 January 2013, printed p.128. Bar lengths only illustrate.", "N")]),
   cards=[("live", "Copied by hand, divided by the wrong number", 3, "<p>In 2012 JPMorgan Chase had large losses in its Chief Investment Office (CIO). Its own management task force reported on 16 January 2013. A new value-at-risk model, a measure of how much the trades could lose, \"operated through a series of Excel spreadsheets\", completed \"by a process of copying and pasting data from one spreadsheet to another\" (printed p.124).</p><p>One step subtracted an old rate from a new one, then \"divided by their sum instead of their average, as the modeler had intended\" (printed p.128). The report says this \"likely\" muted volatility \"by a factor of two\", which lowered the measured risk.</p>"),
     ("live", "Why a check would agree with it", 3, "<p>Dividing by the sum is a formula that does what it says, every time. Two routes built on the same formula agree with each other. Only the comparison between the formula and the intention finds it: the modeller meant the average.</p><p>That is the first move of every review: read each formula against its label. If a row is called \"average\", its formula must divide by the count.</p>"),
     ("self", "How common are spreadsheet errors?", 2, f"<p>Studies differ. Ray Panko's review (1998, revised 2008) reports errors in 88% of 113 field-audited spreadsheets, with the caveat that several studies counted only major errors. <a href=\"{ES}\">Excel &amp; Sheets</a> covers that research and its limits.</p>")],
   story="<strong>The question nobody could answer.</strong> The JPMorgan report adds: \"It also remains unclear when this error was introduced in the calculation\" (printed p.129). Nobody had written down when the sheet was last reviewed, or what was checked. A review that leaves a dated note, saying what was read and what was changed, answers that question for the next person."),
  dict(covers="a review routine", h2="A review routine: four moves, in proportion to risk", mins=5,
   lede="A review is a set of moves done in the same order every time, so nothing depends on luck. Read, switch, trace, test the checks. How deep you go depends on what the model decides.",
   fig=fig("a6c", 330, "A person reads a spreadsheet and asks what would make a check FALSE. Arrows from the spreadsheet lead to four moves: read each formula against its label; switch the scenario and watch what moves; trace each total to its range; ask what makes each check FALSE.", "the same four moves, in the same order, every time", [
     speech(30, 40, 200, 56, "What would make this check FALSE?"),
     person(60, 120, "soft"),
     label(82, 208, "the reviewer", "S", "middle"),
     arrow(116, 152, 246, 152),
     cells(250, 60, 6, 7, 40, 22, {**{(r, 0): "tint" for r in range(7)}, **{(2, c): "soft" for c in range(1, 6)}, (4, 3): "mint"}),
     label(370, 256, "the model under review", "S", "middle"),
     arrow(494, 142, 588, 68), arrow(494, 146, 588, 126), arrow(494, 150, 588, 184), arrow(494, 154, 588, 242),
     box(592, 40, 258, 50, "1 Read each formula against its label", [], fill="white"),
     box(592, 100, 258, 50, "2 Switch the scenario; watch what moves", [], fill="white"),
     box(592, 160, 258, 50, "3 Trace each total to its range", [], fill="white"),
     box(592, 220, 258, 50, "4 Ask what makes each check FALSE", [], fill="mint"),
     label(40, 296, "A paper for the board gets all four moves on every sheet. A quick estimate gets move 1.", "S"),
     label(40, 320, "Constructed. The moves follow the ICAEW Code on checks and review.", "N")]),
   cards=[("live", "Four moves", 4, "<p><strong>1. Read each formula against its label.</strong> Click the cell and say the formula out loud. Does it do what the label says, in the unit the label gives? A bare number in a formula is a hard-coded number: a number typed into a formula, which will not move when the input does.</p><p><strong>2. Switch the scenario and watch.</strong> Change Inputs C4. Every driver whose low, base and high values differ should move in column C, and the outputs with it. A value that does not move is typed, not linked.</p><p><strong>3. Trace each total.</strong> Click it and read its range. Does it cover all 24 months, from column E to column AB?</p><p><strong>4. Test each check.</strong> Ask what would make it FALSE. If nothing could, it is hiding something, not checking it.</p>"),
     ("live", "Review in proportion to risk", 3, "<p>The ICAEW Code asks builders to \"implement a review and testing regime consistent with the risk presented.\" Cinderwell's model decides two years of marketing spend, so every sheet gets all four moves and a second reader. A quick sum for a team meeting needs far less.</p><p>The Code also says: \"Include in the model a worksheet dedicated to being a user guide.\" Cinderwell's guide is one sheet: the question, the scope, what C4 does, what each check tests, and the review notes with their dates.</p>"),
     ("self", "Checks in a three-statement model", 2, f"<p>Cinderwell's model covers operating cash only. A model with an income statement, a balance sheet and a cash-flow statement has one more check that every reviewer looks for first: the balance sheet must balance in every period. That check, and how the three statements connect, are taught in <a href=\"{F}\">Finance</a>.</p>")],
   story="<strong>The reviewer who switched first.</strong> The investor's analyst received Cinderwell's model and the base-case outputs. Before reading a single output, the investor's analyst set Inputs C4 to 1, then 3, and watched which cells moved. Then they read every check and asked what would make it FALSE. Their review note listed what was read, what was changed and the date. The founder kept the note on the user-guide sheet. This story is constructed.")],
 demo=dict(h2="Review the planted copy", lede="Review a copy of Cinderwell's model that has six planted mistakes and checks that all say TRUE. Flag what you find, compare with the clean model, open the same copy in a spreadsheet app, then write a review note for a model of your own.",
  fig=fig("a6d", 236, "Four steps: flag rows in the review copy, check the review and compare outputs, open the starter copy and test the checks, and write a review note.", "hunt, compare, test the checks, write it down", [
     cells(40, 36, 4, 5, 32, 18, {(1, 3): "mint", (3, 3): "mint"}), label(104, 156, "Flag the rows", "B", "middle"), label(104, 174, "10 min", "S", "middle"), arrow(184, 74, 228, 74),
     *[dot(258 + i * 22, 74, 8, "pri") for i in range(5)], label(302, 156, "Check and compare", "L", "middle"), label(302, 174, "4 min", "S", "middle"), arrow(380, 74, 424, 74),
     screen(436, 30, 140, 90, "white"), bar(450, 64, 60, 16, "soft"), bar(450, 88, 100, 16, "mint"), label(506, 156, "Test the checks", "L", "middle"), label(506, 174, "4 min", "S", "middle"), arrow(590, 74, 634, 74),
     doc(650, 30, 70, 88, "white", 4), person(744, 50, "soft"), label(730, 156, "Your review note", "L", "middle"), label(730, 174, "4 min", "S", "middle"),
     label(30, 222, "Five lights that all say TRUE prove only that nothing they compare disagrees.", "N")]),
  widget='    <div id="fmd-bench" data-mode="review"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Flag the rows.</strong> Ten minutes. In <em>The review copy</em> above, use the tabs <em>Inputs</em>, <em>Calculations</em>, <em>Outputs</em> and <em>Checks</em>. Click any cell to read its formula. Switch <em>Scenario (Inputs C4)</em> between <em>Low</em>, <em>Base</em> and <em>High</em>. When you think a row is wrong, press its row button to flag it. Use the four moves from Part 3.", "★ The routine, for this copy", """
1  Read: click one month cell on each row of
   Calculations. Does the formula match the
   label and the unit?
2  Switch: Low, Base, High. Which used value
   on Inputs does not move?
3  Trace: click each total on Outputs. Does
   its range end at month 24?
4  Checks: for each one, what would make it
   FALSE? Can anything?"""),
   ("<strong>Check and compare.</strong> Four minutes. Press <em>Check my review</em>. Then press <em>Show all six, and what each one changes</em>, and read the table comparing the clean model with the review copy. Switch between <em>Base</em> and <em>High</em> and watch the table.", "★ The six, after you have tried", """
1 Calculations 12  fee typed as 0.03
                   changes nothing today
2 Outputs 11       total stops at month 23
                   £2,221,667, not £2,376,367
3 Inputs 12 / Calculations 17  fixed costs
   per year used as monthly: lowest cash
   -£4,486,123 on its own
4 Inputs 9         price typed 24, no CHOOSE
                   high: LTV to CAC 4.79, not 5.65
5 Calculations 18  cash flow adds marketing
6 Checks 5         compares D18 with itself

Base case: 1, 4 and 6 change nothing a
reader sees. Mistake 6 hides mistake 5:
alone, 5 turns check C5 FALSE."""),
   ("<strong>Test the checks.</strong> Four minutes. Open <code>cinderwell-review.xlsx</code> from <a href=\"https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter\">the starter</a> in Excel, Google Sheets or Numbers. On Checks, read C5. Type the formula it should have, from Part 1, and watch C5 and C10. On paper: for each of the five checks, write one thing that would make it FALSE.", "★ What happens, after you have tried", """
Checks C5 was
  =ABS(Calculations!D18-Calculations!D18)<0.01
Type
  =ABS(Calculations!D18-(Calculations!D14
  -Calculations!D16-Calculations!D17))<0.01

C5 turns FALSE, and so does C10: the sign
flip in row 18 was there all along.
All six together, base case: lowest cash
-£3,046,123 in month 24, every check TRUE
until you fix C5."""),
   ("<strong>Your review note.</strong> Four minutes. For a model you use, write a review note: what the model decides, how deep the review went and why, what you read, what you switched, what each check would catch, and what you changed. Date it, and put it inside the workbook.", "★ Cinderwell's review note, as written", """
Model     Cinderwell, marketing plan, 24 months
Decides   2 years of marketing spend: full review
Read      every row of Calculations, Outputs C4-C12
Switched  C4 to 1, 2, 3: price did not move
Traced    every total, E to AB
Checks    C5 could never fail: rewritten
Changed   price, fee, fixed costs, revenue
          total, row 18 sign, check C5
Date      reviewer and date on the user guide""")],
  bad=("A review that only reads outputs", "Opened the Outputs sheet.\nNumbers look sensible for a growing business.\nChecks sheet: all TRUE.\nBase case only. Nothing switched, nothing traced.\nNo note left in the workbook.\n\nApproved?")),
 scripts=SCRIPTS,
 home_h2="After the course", home=["Add at least one equality check to a model you use: the same number worked out by two routes, compared with ABS(...) &lt; 0.01, plus a master check.", "For every check in that model, write one thing that would make it FALSE. Rewrite or delete any check where you cannot.", "Run the four moves on the model: read, switch, trace, test the checks. Keep the time short if the decision is small.", "Add a user-guide sheet: the question, the scope, the switch, what each check tests, and a dated review note."],
 quiz=[dict(q="Every check on a model's Checks sheet says TRUE. What does that tell you?", a=2, o=["The model has no mistakes", "The outputs are correct in the base case", "Only that the things the checks compare agree; mistakes they do not compare can remain", "The model was reviewed by a second person"], why="A check catches only what can make it FALSE. In the planted copy every check said TRUE with six mistakes in place, three of which changed nothing in the base case."),
  dict(q="Which question best tests whether a check is worth keeping?", a=0, o=["What change in the model would make it say FALSE?", "Does it use ABS and a small tolerance?", "Is it on its own sheet, coloured green?", "Does the master check include it?"], why="A check that nothing can make FALSE is decoration. Cinderwell's planted check compared a total with itself, and it hid the sign flip that the real check would have caught."),
  dict(q="Price on Inputs was typed as 24 instead of using CHOOSE. Why does the base case not show it?", a=3, o=["Typed values are ignored by the Outputs sheet", "The checks correct typed values automatically", "CHOOSE only matters in the low case", "The base price is £24 anyway; only switching to high, where price should be £26, shows it stuck"], why="Switching the scenario is how a reviewer finds an input that is not connected. In the high case LTV to CAC reads 4.79 instead of 5.65.")],
 sources=[(1, "An equality check for values calculated separately; a master check; review in proportion to risk; a user-guide worksheet", "ICAEW Financial Modelling Code, launched late 2018; the PDF served is the 2024 printing. Read 19 December 2026"), (1, "Spreadsheets completed by copying and pasting; divided by their sum instead of their average; likely muted volatility by a factor of two; unclear when introduced", "Report of JPMorgan Chase &amp; Co. Management Task Force Regarding 2012 CIO Losses, 16 January 2013, printed pp.124, 128, 129"), (1, "88% of 113 field-audited spreadsheets had errors, several studies counting only major errors", "Ray Panko, What We Know About Spreadsheet Errors, 1998, revised 2008"), (1, "The five checks, the six planted mistakes and what each changes", "Calculated from Cinderwell's workbook. A separate Python program, the page and the starter workbooks, recalculated in a spreadsheet app, give the same results"), (0, "Cinderwell, its workbook and its stories", "Constructed for teaching")],
 cheat=[("Check", "Two routes to one number, compared."), ("Master check", "AND of every check, in one cell."), ("Test a check", "What would make it FALSE?"), ("Read", "Each formula against its label."), ("Switch", "A value that does not move is typed."), ("Review note", "What, how deep, when: in the workbook.")],
 next=f"A model that passes its checks and a review is ready to inform a decision. The next question is whether the plan is worth doing at all: the value of cash that arrives over years, and the option to wait. That is <a href=\"{BC}\">Business Cases &amp; ROI</a>.")
