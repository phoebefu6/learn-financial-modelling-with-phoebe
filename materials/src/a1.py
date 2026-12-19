from pagelib import *

F = "https://phoebefu6.github.io/learn-finance-with-phoebe/"
BC = "https://phoebefu6.github.io/learn-business-cases-roi-with-phoebe/"
TS = "https://phoebefu6.github.io/learn-timeseries-forecasting-with-phoebe/"


def node(x, y, w, head, sub, fill="white"):
    return box(x, y, w, 46, head, [sub] if sub else [], fill=fill)


PAGE = dict(
 level=2, accent="driver tree", aud=["Analysts, finance staff and founders who use spreadsheets", "No code: a pen and paper is enough"],
 agenda=["The decision, the driver tree, and how much detail", "Cinderwell's driver tree"],
 desc="Start a financial model from the decision it serves, not from a blank spreadsheet. Name the outputs that answer it and the bar they must clear, then break each output into drivers you can observe or decide.",
 sub="A financial model is a machine for answering one question. A spreadsheet started without one has no way to tell whether it is right. This session starts with the question, names the numbers that answer it, and breaks those numbers into drivers: the inputs someone can observe, look up or decide.",
 intro_h2="Where the course starts",
 intro="The example in every session is <strong>Cinderwell, a constructed plant-subscription business</strong>: a box of plants every month, cancel any time. Cinderwell and every number about it are made up for teaching. The modelling standards and the quotes are real, and were read on 19 December 2026. A <strong>driver</strong> is an input to the model that someone can observe or decide, such as the price of a box. An <strong>output</strong> is a number the model calculates to answer the question, such as the lowest cash balance in the next two years.",
 win="You leave with a one-sentence question, the outputs that answer it and the bar they must clear, and a driver tree for Cinderwell that ends in eight drivers, each with a unit and a place its number comes from.",
 parts=[
  dict(covers="the decision a model serves", h2="Start from the decision, not the spreadsheet", mins=5,
   lede="Before any cell is typed, write the question the model must answer, who will decide, and by when. Then name the few outputs that answer it, and the bar each must clear. Everything in the model exists to move those outputs. Anything that does not is decoration.",
   fig=fig("a1a", 300, "The founder asks whether Cinderwell can spend 30,000 pounds a month on marketing for two years. An arrow leads to the question written on a page, then to three output boxes: lowest cash, LTV to CAC and months to earn back CAC, each with its bar.", "question first, then the outputs that answer it", [
     person(36, 92, "soft"),
     speech(96, 30, 250, 72, "Can we spend £30,000 a month on marketing for two years, and is each subscriber worth it?"),
     arrow(356, 150, 396, 150),
     doc(408, 104, 78, 98, "mint", 5),
     label(447, 226, "the question,", "S", "middle"), label(447, 242, "in one sentence", "S", "middle"),
     arrow(498, 150, 546, 82), arrow(498, 150, 546, 150), arrow(498, 150, 546, 218),
     box(556, 56, 290, 52, "Lowest cash in 24 months", ["bar: never below £0"], fill="soft"),
     box(556, 124, 290, 52, "LTV to CAC", ["bar: at least 3"], fill="soft"),
     box(556, 192, 290, 52, "Months to earn back CAC", ["bar: at most 6"], fill="soft"),
     label(40, 288, "Constructed. Three outputs answer the founder's two-part question; the bar says what yes looks like.", "N")]),
   cards=[("live", "The question in one sentence", 3, "<p>A useful question names a decision, a time span and a person who decides. \"Model the business\" is not a question. \"Can Cinderwell spend £30,000 a month on marketing for the next 24 months without its cash falling below zero, and does each subscriber earn back what it cost to win?\" is one. It already tells you the time span (24 months), the outputs (cash, and the return on each subscriber) and what yes looks like.</p><p>Write it at the top of the model, where every reader sees it first.</p>"),
     ("live", "Outputs, and the bar they must clear", 3, "<p>Name the outputs before the inputs. Cinderwell's founder needs three: the lowest cash balance in 24 months, <strong>LTV to CAC</strong> (what a subscriber is worth over their life, divided by what it cost to win them) and the months it takes to earn that cost back. Session 4 builds all three.</p><p>Then write the bar each must clear. Cinderwell's board set its own: cash never below £0, LTV to CAC at least 3, and the cost of winning a subscriber earned back within 6 months. Without a bar, any answer can be argued to be fine.</p>"),
     ("self", "Say what the model leaves out", 2, f"<p>A model that answers one question well is better than one that answers every question badly. Cinderwell's model covers its operating cash for 24 months. It has no balance sheet, no tax and no discounting. Those belong to other models: the three statements wired together are in <a href=\"{F}\">Finance</a>, and the value of money over time is in <a href=\"{BC}\">Business Cases &amp; ROI</a>. Write the scope in a line under the question, so nobody reads more into the model than it holds.</p>")],
   story="<strong>The standard says the same.</strong> The ICAEW Financial Modelling Code, from the professional body for chartered accountants in England and Wales, asks for dashboards \"summarising important outputs that answer the questions the model was built for\". The model has questions, and the outputs answer them. The Code calls itself a framework, not a tick-box compliance tool."),
  dict(covers="drivers", h2="The driver tree: from output to things you can observe", mins=5,
   lede="Take each output and ask what it is made of. Keep asking until every branch ends in a number someone can observe, look up or decide. Those ends are the drivers. Everything between them and the output is arithmetic.",
   fig=fig("a1b", 380, "A tree. Lowest cash at the top comes from cash flow, which is contribution minus marketing minus fixed costs. Contribution comes from subscribers and what each one leaves. Subscribers come from new subscribers, marketing divided by CAC, and the cancellation rate. Each subscriber leaves price less payment fee less box cost. Eight leaves are shaded as drivers.", "branch until you reach a driver", [
     node(330, 20, 220, "Lowest cash, 24 months", "the output", "soft"),
     arrow(440, 66, 440, 88),
     node(330, 90, 220, "Cash flow, each month", ""),
     line(440, 136, 440, 150), line(150, 150, 770, 150),
     arrow(150, 150, 150, 168), arrow(560, 150, 560, 168), arrow(770, 150, 770, 168),
     node(40, 170, 220, "Contribution", "subscribers x left per box"),
     node(450, 170, 220, "less Marketing spend", "£ per month", "mint"),
     node(690, 170, 160, "less Fixed costs", "£ per month", "mint"),
     line(150, 216, 150, 232), line(70, 232, 360, 232),
     arrow(70, 232, 70, 250), arrow(360, 232, 360, 250),
     node(20, 252, 230, "Subscribers", "new less cancellations"),
     node(270, 252, 200, "Left per box", "price, fee, box cost"),
     line(135, 298, 135, 310), line(40, 310, 190, 310),
     arrow(40, 310, 40, 322), arrow(190, 310, 190, 322),
     box(10, 324, 120, 44, "New", ["marketing / CAC"], fill="mint"),
     box(140, 324, 120, 44, "Cancel rate", ["share a month"], fill="mint"),
     arrow(370, 298, 370, 322),
     box(280, 324, 196, 44, "Price, fee, cost/box", ["three drivers"], fill="mint"),
     label(500, 300, "Shaded: drivers. Eight in all,", "S"),
     label(500, 318, "counting the cash at the start", "S"),
     label(500, 336, "and the CAC inside New.", "S"),
     label(500, 362, "Constructed. Cinderwell's tree.", "N")]),
   cards=[("live", "Branch until you can name a source", 3, "<p>A branch is finished when you can say where its number comes from. \"Subscribers\" is not finished: it is made of new subscribers and cancellations. \"Monthly cancellation rate\" is finished: the billing system records who cancelled each month. If you cannot name a source or an owner, keep branching, or mark the number as an assumption and say whose.</p>"),
     ("live", "Cinderwell's eight drivers", 4, table(["Driver", "Unit", "Base", "Where the number comes from"], [["Marketing spend", "£ per month", "30,000", "the founder's decision"], ["Cost to win one subscriber (CAC)", "£ per new subscriber", "60", "last quarter's ad spend / new subscribers"], ["Monthly cancellation rate", "share per month", "6%", "billing history"], ["Price per box", "£ per month", "24", "the founder's decision"], ["Cost per box", "£ per box", "13", "supplier and courier quotes"], ["Payment fee", "share of price", "3%", "the payment provider's contract"], ["Fixed costs", "£ per month", "18,000", "payroll and rent"], ["Cash at the start", "£", "400,000", "the bank balance"]]) + "<p>Two are decisions, five are observed or contracted, one is a balance. Each has a unit. Session 2 puts each in exactly one cell.</p>"),
     ("self", "Growth is an output, not a driver", 2, f"<p>A common first model types \"revenue grows 8% a month\". That number has no source anyone can check, and it does not move when marketing is cut. In a driver model, growth comes out: 500 new subscribers a month, less 6% cancelling, gives a revenue line that rises fast and then levels off. If a driver itself must be predicted from history, such as next season's cancellations, that is a forecasting job: see <a href=\"{TS}\">Time-series Forecasting</a>.</p>")],
   story="<strong>The line that did not move.</strong> Cinderwell's founder kept a first plan with \"revenue +8% a month\" typed in. When the board asked what happens if marketing is cut to £20,000, the plan gave the same revenue as before. Nothing in it connected marketing to subscribers. The driver tree made the link: marketing / CAC = new subscribers a month."),
  dict(covers="how much detail", h2="As much detail as the decision needs, and no more", mins=5,
   lede="Every extra driver is a number someone must find, defend and keep up to date. Add detail where the decision is sensitive, and stop where it is not. Cinderwell's decision is about marketing and cash, so one average cost per box is enough; forty plant varieties are not.",
   fig=fig("a1c", 300, "Left: a crowded spreadsheet with many shaded input cells, labelled 40 varieties times 12 channels. Right: a small spreadsheet with eight shaded input cells, labelled eight drivers.", "detail where the decision is", [
     label(40, 34, "TOO MUCH: EVERY DETAIL A DRIVER", "A"),
     cells(40, 48, 12, 9, 28, 18, {(r, c): ("mint" if (r * 7 + c * 3) % 4 == 0 else "white") for r in range(9) for c in range(12)}),
     label(40, 250, "40 plant varieties, 12 ad channels:", "S"),
     label(40, 266, "hundreds of inputs nobody keeps current", "S"),
     line(430, 40, 430, 270, dash=True),
     label(470, 34, "ENOUGH: EIGHT DRIVERS", "A"),
     cells(470, 48, 3, 8, 90, 20, {(r, 1): "mint" for r in range(8)}),
     label(470, 250, "one average cost per box, one CAC:", "S"),
     label(470, 266, "each with an owner and a source", "S"),
     label(40, 290, "Constructed. The right size depends on the question, not on how much data exists.", "N")]),
   cards=[("live", "Detail where the answer is sensitive", 3, "<p>Split a driver only when the split could change the decision. If Cinderwell were choosing between two ad channels, CAC per channel would matter. For \"how much can we spend in total\", one CAC is enough. Session 5 shows how to find which drivers move the answer most; start simple and add detail there.</p>"),
     ("live", "Constants are not drivers", 2, "<p>Twelve months in a year, or 100 to turn a share into a percentage, never change and need no input cell. The FAST Standard, a free rulebook for model layout, bans numbers typed into formulas but makes an exception for universal ones. It says embedding \"12 (12 months a year)\" is \"permissible, even sensible\". A tax rate or a fee is different: it can change, so it is a driver.</p>"),
     ("self", "Write the tree before you open the spreadsheet", 2, "<p>A tree on paper takes ten minutes and shows the whole model at once. In a spreadsheet the same structure is spread over hundreds of cells, and missing links are invisible. Keep the drawing: it becomes the first page of the model's user guide.</p>")],
   story="<strong>Forty varieties.</strong> Cinderwell's operations manager offered a cost for each of 40 plant varieties. For the marketing question, the model needed one number: the average cost of a box, £13. The variety detail stayed in the operations sheet, where it is kept up to date, and the model took its average.")],
 demo=dict(h2="Cinderwell's driver tree", lede="Write the question, draw the tree down to drivers, trace one number through it by hand, then draw a tree for a decision of your own.",
  fig=fig("a1d", 236, "Four steps: write the question, draw the tree, trace one number with a calculator, and draw your own tree.", "question, tree, trace, yours", [
     doc(60, 30, 70, 88, "mint", 4), label(95, 156, "Question", "B", "middle"), label(95, 174, "3 min", "S", "middle"), arrow(150, 74, 196, 74),
     *net({"a": (270, 38, "soft"), "b": (230, 80, "white"), "c": (310, 80, "white"), "d": (210, 118, "mint"), "e": (250, 118, "mint"), "f": (330, 118, "mint")}, [("a", "b"), ("a", "c"), ("b", "d"), ("b", "e"), ("c", "f")]),
     label(270, 156, "Draw the tree", "L", "middle"), label(270, 174, "8 min", "S", "middle"), arrow(360, 74, 406, 74),
     cells(420, 36, 3, 3, 30, 18, {(1, 1): "mint"}), label(465, 156, "Trace one number", "L", "middle"), label(465, 174, "5 min", "S", "middle"), arrow(530, 74, 576, 74),
     person(600, 40, "soft"), speech(660, 26, 190, 40, "What is my question?"), label(700, 156, "Your own tree", "L", "middle"), label(700, 174, "6 min", "S", "middle"),
     label(30, 222, "A model is finished on paper before it is started in a spreadsheet.", "N")]),
  steps=[("<strong>Write the question.</strong> Three minutes. One sentence: the decision, the time span, who decides. Under it, the outputs that answer it and the bar each must clear.", "★ Cinderwell's question", """
Question  Can Cinderwell spend £30,000 a month on
          marketing for 24 months without cash
          falling below £0, and does each
          subscriber earn back what it cost to win?
Decides   the founder, with the board
Outputs   lowest cash in 24 months   bar: >= £0
          LTV to CAC                 bar: >= 3
          months to earn back CAC    bar: <= 6
Scope     operating cash only: no tax, no
          balance sheet, no discounting"""),
   ("<strong>Draw the tree.</strong> Eight minutes. Start from lowest cash. Branch until every end is a driver with a unit and a source. Shade the drivers.", "★ Cinderwell's tree, written out", """
Lowest cash in 24 months
 = cash at the start + each month's cash flow
   cash flow = contribution - marketing - fixed
     contribution = subscribers x left per box
       subscribers = last month's x (1 - cancel)
                     + new
         new = marketing / CAC
       left per box = price x (1 - fee) - cost
Drivers (8): marketing, CAC, cancel rate, price,
cost per box, fee, fixed costs, cash at start"""),
   ("<strong>Trace one number.</strong> Five minutes, with a calculator. Using the base drivers from the table in Part 2, work out new subscribers a month, and what one subscriber leaves each month after the fee and the box.", "★ The two numbers", """
New subscribers a month
  £30,000 / £60 = 500

Left per subscriber per month
  £24 x (1 - 3%) - £13
  = £23.28 - £13 = £10.28

Session 4 turns these two into payback
and lifetime value."""),
   ("<strong>Your own tree.</strong> Six minutes. Pick a decision at work that a spreadsheet is meant to answer. Write its question in one sentence and draw its tree to the drivers. Mark any end where you cannot name a source: that is the first thing to find out.",)],
  bad=("A model that starts in the spreadsheet", "Revenue grows 8% a month.\nCosts are 60% of revenue.\nMarketing is a line on its own.\nNo question at the top.\n\nWhat happens to subscribers if marketing is cut?")),
 home_h2="Before session 2", home=["Write the one-sentence question, outputs and bar for one model you use or build at work.", "Draw its driver tree to the drivers. Give each driver a unit and a source.", "Count the drivers. Mark the ones whose split could change the decision, and the ones that could be merged.", "Find one number in that model that is typed in but is really an output, like a growth rate. Write what drivers it should come from."],
 quiz=[dict(q="Which is the best opening line for a model?", a=2, o=["Cinderwell financial model, version 3", "Revenue, costs and cash for the next five years", "Can we spend £30,000 a month on marketing for 24 months without cash falling below £0?", "All figures in pounds"], why="A question names the decision, the time span and what yes looks like. The others describe the spreadsheet, not what it is for."),
  dict(q="When is a branch of the driver tree finished?", a=0, o=["When you can name where its number comes from, or who decides it", "When it has at least three sub-branches", "When it matches a line in last year's accounts", "When it is expressed as a growth rate"], why="A driver is something someone can observe, look up or decide. If you cannot name a source or an owner, keep branching or mark it as an assumption."),
  dict(q="Cinderwell's plan types \"revenue +8% a month\". What is wrong with that?", a=3, o=["8% is too high for a subscription business", "Revenue should be typed in as a yearly figure", "Growth rates must be entered as decimals", "Growth is an output: it should come from marketing, CAC and cancellations, so it moves when they do"], why="A typed growth rate has no source and ignores the drivers. Built from new subscribers and cancellations, revenue changes when marketing or CAC change.")],
 sources=[(1, "Dashboards summarising outputs that answer the model's questions; a framework, not tick-box compliance", "ICAEW Financial Modelling Code, launched late 2018; the PDF served is the 2024 printing. Read 19 December 2026"), (1, "No embedded constants, except universal ones such as 12 months a year", "FAST Standard 02c, July 2019, rule 3.04-01 and its notes"), (1, "The question, the outputs, the bar and the driver tree", "The professional norm, shown on Cinderwell"), (0, "Cinderwell, its numbers, its bar and its stories", "Constructed for teaching")],
 cheat=[("Question first", "Decision, time span, who decides."), ("Outputs next", "The few numbers that answer it."), ("Then the bar", "What yes looks like, written down."), ("Branch to drivers", "Each with a unit and a source."), ("Growth is an output", "Never type it in."), ("Detail only where", "the decision is sensitive to it.")],
 next="The tree is on paper. Session 2 puts it in a spreadsheet a stranger can follow: inputs in one place, one formula per row, a unit on every line and one timeline.")
