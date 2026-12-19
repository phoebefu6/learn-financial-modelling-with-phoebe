from pagelib import *

TS = "https://phoebefu6.github.io/learn-timeseries-forecasting-with-phoebe/"
SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'
STARTER = '<a href="https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter">the starter</a>'
RED, GREEN, GREY = "#991B1B", "#065F46", "#46605A"


# ---- a3a: one cohort, 24 bars
def cohort_bars():
    out = []
    for k in range(24):
        h = round(170 * 0.94 ** k)
        out.append(bar(60 + k * 32, 230 - h, 26, h, "mint" if k in (12, 23) else "soft"))
    return out


# ---- a3b: the layer cake
def cx(t):
    return round(60 + t * 520 / 23, 1)


def cy(v):
    return round(250 - v * 200 / 9000, 1)


def cake():
    out, base = [], [0.0] * 24
    for s in range(24):
        up, lo = [], []
        for t in range(s, 24):
            h = 500 * 0.94 ** (t - s)
            lo.append((cx(t), cy(base[t])))
            base[t] += h
            up.append((cx(t), cy(base[t])))
        fill = "mint" if s == 0 else ("soft" if s % 2 else "tint")
        if len(up) == 1:
            x, (y1, y0) = up[0][0], (up[0][1], lo[0][1])
            d = f"M{x-3} {y0} L{x+3} {y0} L{x+3} {y1} L{x-3} {y1} Z"
        else:
            pts = up + lo[::-1]
            d = "M" + " L".join(f"{a} {b}" for a, b in pts) + " Z"
        out.append(path(d, fill=fill, color=GREY, w=0.7))
    return out


# ---- a3c: retention lines
def curve(rate, color):
    pts = [(round(60 + k * 380 / 12, 1), round(240 - 180 * (1 - rate) ** k, 1)) for k in range(13)]
    return path("M" + " L".join(f"{a} {b}" for a, b in pts), color=color, w=2.6)


PAGE = dict(
 level=3, accent="cohorts", aud=["Analysts, finance staff and founders who use spreadsheets", "No code: the exercise runs in the page"],
 agenda=["A cohort, the layer cake, and the monthly vs yearly trap", "Build the layer cake"],
 desc="Build a subscription business's revenue from cohorts: the subscribers who joined in each month, each group shrinking by the cancellation rate. Stack them and you have the subscriber line. Then avoid the most common mistake in turning a yearly cancellation figure into a monthly one.",
 sub="Session 2 laid out a workbook a stranger can follow. This session builds its most important line: how many subscribers Cinderwell has each month. The answer is a stack of groups, one for each month's sign-ups, and it explains why growth slows even when marketing does not.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Cinderwell, a constructed plant-subscription business</strong>; the business, its numbers and its stories are made up for teaching. David Skok's guide, the a16z metrics list and the HackerNoon article are real, and were read on 19 December 2026. A <strong>cohort</strong> is the subscribers who joined in one month. The <strong>cancellation rate</strong> is the share of subscribers who leave in a month: 6% in Cinderwell's base case. Cinderwell wins 500 new subscribers a month: £30,000 of marketing divided by a CAC, the cost to win one subscriber, of £60.",
 win="You leave with a cohort build of Cinderwell's subscriber line, written by hand for four months and read in the workbook for 24, its revenue, and a one-line rule for turning a yearly cancellation figure into a monthly rate.",
 parts=[
  dict(covers="a cohort and its curve", h2="A cohort, and how it shrinks", mins=5,
   lede="Take the 500 people who joined Cinderwell in month 1. Every month after, 6% of those still there cancel. The group gets smaller each month, but by a smaller number each time, because 6% of a smaller group is fewer people.",
   fig=fig("a3a", 300, "Twenty-four bars for one cohort of 500 subscribers, each bar 6 percent shorter than the one before. The bar 12 months after joining is shaded at 48 percent of the start; the bar for month 24 is shaded at 120 subscribers.", "one month's sign-ups, shrinking by 6% a month", [
     label(40, 30, "ONE COHORT: THE 500 WHO JOINED IN MONTH 1", "A"),
     label(60, 52, "500 = 100%", "S"),
     *cohort_bars(),
     line(52, 232, 832, 232),
     line(458, 106, 458, 142),
     label(458, 98, "12 months later: 48% left", "L", "middle"),
     label(824, 178, "month 24: 120 left", "L", "end"),
     label(60, 250, "month 1", "S"), label(458, 250, "month 13", "S", "middle"), label(824, 250, "month 24", "S", "end"),
     label(40, 288, "Constructed Cinderwell base case. People left = 500 x 0.94 for every month since joining.", "N")]),
   cards=[("live", "What a cohort is", 3, "<p>Skok's widely used guide to subscription metrics puts it simply: \"A cohort is simply a fancy word for a group of customers.\" He uses cohort analysis \"to observe what happens to the group of customers that joined in a particular month.\"</p><p>Cinderwell's month 1 cohort starts at 500. One month later 6% have left, so 470 remain. Then 442, then 415. After 12 months, 0.94 multiplied by itself 12 times, <strong>48%</strong> are still there. By month 24, <strong>120</strong> of the 500 remain.</p>"),
     ("live", "Retention by cohort: start every curve at 100%", 3, "<p>a16z's list of 16 startup metrics (2015) describes retention by cohort as \"Month 1 = 100% of installed base\", and each later month as the share of the original group still paying. Starting every cohort at 100% lets you compare a month that won 300 subscribers with a month that won 700.</p><p>Cinderwell's curve is 100%, 94%, 88%, and so on. With real billing data, each cohort has its own curve, and you can see whether newer cohorts stay longer than older ones.</p>"),
     ("self", "One rate for every month is an assumption", 2, "<p>Cinderwell's model uses the same 6% in a subscriber's first month and in their twentieth. Real cohorts can behave differently: some businesses lose more people in the first months, and those who stay may then stay longer. Skok uses cohorts to see whether cancellations are heavier at the start and when they settle. If your data shows that, one flat rate will be wrong at both ends. Write the assumption next to the input, on the Inputs sheet, so a reader can see it.</p>")],
   story="<strong>The cohort that looked like a leak.</strong> Cinderwell's operations manager saw 120 of month 1's 500 left at month 24 and called it a leak: three in four gone. The finance analyst redrew it as a curve from 100%. It fell by the same 6% every month, exactly what the plan assumed. The shape was as planned. The board's real question was whether 6% itself could come down. This story is constructed."),
  dict(covers="the layer cake", h2="The layer cake: every cohort, stacked", mins=5,
   lede="Put month 2's cohort on top of month 1's, month 3's on top of that, and so on. The height of the stack in any month is the number of subscribers. Each month adds a new layer of 500 at the top while every layer below shrinks by 6%.",
   fig=fig("a3b", 312, "Twenty-four cohorts stacked as bands. The bottom band, month 1's 500, is shaded. The stack reaches 4,367 subscribers at month 12 and 6,446 at month 24, and a dashed line shows the level it heads for, 8,333. Beside the chart, three boxes: the one-line formula, that it equals the cohorts added up, and the revenue it gives.", "each month adds a layer; the stack levels off at new / cancel", [
     label(40, 30, "24 MONTHLY COHORTS, STACKED", "A"),
     *cake(),
     line(60, cy(8333), 580, cy(8333), dash=True),
     label(60, 56, "levels off towards 500 / 6% = 8,333", "S"),
     line(56, 252, 584, 252),
     dot(cx(11), cy(4367), 4, "pri"), dot(cx(23), cy(6446), 4, "pri"),
     label(60, 270, "month 1", "S"), label(cx(11), 270, "month 12: 4,367", "L", "middle"), label(580, 270, "month 24: 6,446", "L", "end"),
     box(620, 50, 230, 58, "One formula a month", ["end = start x (1 - 6%) + 500"]),
     box(620, 124, 230, 58, "The same as the layers", ["every cohort still there, added up"], fill="mint"),
     box(620, 198, 230, 72, "Revenue", ["subscribers x £24: £12,000 in", "month 1, £154,700 in month 24"]),
     label(40, 300, "Constructed Cinderwell base case. Shaded band: month 1's 500. Every later band is a later month's 500.", "N")]),
   cards=[("live", "Two ways to the same number", 3, "<p>The Calculations sheet does not keep 24 separate cohorts. It keeps one line: subscribers at the end of the month = subscribers at the start x (1 - cancellation rate) + new subscribers. Because every layer shrinks by the same 6%, that one line is exactly the layers added up.</p>" + code('''E5   =Inputs!$C$6/Inputs!$C$7     new subscribers, people
E6   =IF(E$3=1,0,D9)              start of month, people
E7   =E6*Inputs!$C$8              cancellations, people
E9   =E6-E7+E5                    end of month, people''', "E9 = start - start x 6% + new = start x (1 - 6%) + new. The same formulas run across all 24 months, as in session 2.")),
     ("live", "Where the line goes, and the revenue on it", 3, "<p>The stack reaches <strong>4,367</strong> subscribers in month 12 and <strong>6,446</strong> in month 24. It levels off at 500 / 0.06 = <strong>8,333</strong>. At that size, 6% of the stack is 500 people a month, as many as join, so the stack stops growing.</p><p>Revenue is subscribers x £24 (row 11, =E9*Inputs!$C$9): <strong>£12,000</strong> in month 1, <strong>£154,700</strong> in month 24, and <strong>£2,376,367</strong> over the 24 months. Revenue grows because the stack grows; no growth rate is typed in anywhere.</p>"),
     ("self", "A check that compares the two ways", 2, "<p>The Checks sheet uses the layers to test the line. Adding up 24 layers of 500 that each shrink by 6% has a short formula: 500 x (1 - 0.94<sup>24</sup>) / 0.06, which is 6,446. Check 1 compares that with the month-24 cell on the Calculations sheet.</p>" + code('''Checks!C4  =ABS(Calculations!AB9-Inputs!C6/Inputs!C7
            *(1-(1-Inputs!C8)^Calculations!AB3)/Inputs!C8)<0.001''', "One formula in the workbook, shown here on two lines. It says TRUE while the subscriber line is built correctly. Session 6 shows how a check can be broken."))],
   story="<strong>Why growth slows.</strong> Cinderwell's board asked why the subscriber line rises more slowly each month although marketing stays at £30,000. The finance analyst pointed at the layer cake. Every month still adds 500. But in month 13, 6% of the 4,367 already there is 262 people leaving, and the bigger the stack, the more leave. Near 8,333, the leavers match the joiners. This story is constructed."),
  dict(covers="the monthly vs yearly trap", h2="The monthly and yearly trap", mins=5,
   lede="Cancellation data often arrives as a yearly figure: half of our subscribers cancel within a year. The model needs a monthly rate. Dividing by 12 looks right and is wrong, because each month's cancellations come from a smaller group than the month before.",
   fig=fig("a3c", 302, "Left: two curves for the share of one cohort still there over 12 months. The divide-by-12 rate of 4.17 percent a month ends at 60 percent kept; the converted rate of 5.61 percent ends at 50 percent, matching the data. Right: 24-month revenue of 2,673,166 pounds with the divided rate against 2,434,636 pounds with the converted rate, overstated by 238,530 pounds or 9.8 percent.", "dividing a yearly rate by 12 keeps too many subscribers", [
     label(40, 30, "SHARE OF ONE COHORT STILL THERE", "A"),
     line(60, 150, 440, 150, dash=True, color="#BFD9D1"),
     curve(0.5 / 12, RED), curve(1 - 0.5 ** (1 / 12), GREEN),
     line(56, 242, 444, 242),
     label(50, 64, "100%", "S", "end"), label(50, 154, "50%", "S", "end"), label(50, 246, "0%", "S", "end"),
     label(60, 260, "joined", "S"), label(250, 260, "6 months", "S", "middle"), label(440, 260, "12 months", "S", "end"),
     label(452, 134, "divide by 12: 60% kept", "R"),
     label(452, 156, "convert: 50% kept", "L"),
     label(640, 30, "REVENUE OVER 24 MONTHS", "A"),
     label(640, 54, "divide by 12, 4.17%: £2,673,166", "S"),
     bar(640, 62, 200, 24, "red"),
     label(640, 114, "convert, 5.61%: £2,434,636", "S"),
     bar(640, 122, 182, 24, "mint"),
     label(640, 176, "overstated by £238,530 (9.8%)", "R"),
     label(640, 200, "subscribers at month 24:", "S"),
     label(640, 216, "7,679 against 6,681", "S"),
     label(40, 290, "Constructed. 50% of subscribers cancel within a year; every other driver at Cinderwell's base.", "N")]),
   cards=[("live", "Dividing by 12 keeps too many", 3, "<p>Suppose 50% of subscribers cancel within a year. Divide by 12 and you get 4.17% a month. Keep 95.83% twelve times over and <strong>60%</strong> are still there after a year, not 50%. The rate is too low.</p><p>Convert instead: the monthly rate is 1 - (1 - 50%) to the power 1/12, which is <strong>5.61%</strong> a month. Keep 94.39% twelve times over and exactly <strong>50%</strong> remain. In a spreadsheet, the 1/12 is a universal constant, which FAST allows in a formula; the 50% is a driver and belongs in an input cell.</p>"),
     ("live", "What the trap does to Cinderwell", 3, "<p>Run Cinderwell with each rate, every other driver at base. With 4.17%, the model shows <strong>7,679</strong> subscribers at month 24 and <strong>£2,673,166</strong> of revenue over 24 months. With 5.61%, it shows <strong>6,681</strong> and <strong>£2,434,636</strong>. The divided rate overstates revenue by <strong>£238,530, or 9.8%</strong>, from one line of arithmetic.</p><p>The same trap works the other way: multiplying a monthly rate by 12 to report a yearly one overstates how many leave.</p>"),
     ("self", "A second view: compounding can still overstate", 3, f"<p><strong>The usual rule.</strong> Compounding, as above, is the standard arithmetic fix, and it is what Cinderwell's model uses.</p><p><strong>A second view.</strong> A 2026 article by Malek Damiri on HackerNoon, a platform where contributors publish their own posts, agrees: \"compound, don't multiply.\" It then adds: \"But that's the small error.\" Its point is that in a growing business \"the customers who churn in a typical month are not the customers you had at the start of the year.\" In its own simulation, even the compounded figure overstated the yearly churn of a start-of-year cohort. Churn is another word for cancellations. It is one contributor's argument, and no professional body's view was found. When you have real cohort data, measure each cohort's yearly loss directly.</p><p>If you need to predict next year's cancellation rate from past months, that is a forecasting job: see <a href=\"{TS}\">Time-series Forecasting</a>.</p>")],
   story="<strong>About 22%, not 24%.</strong> In his guide to subscription metrics, Skok writes: \"At 2% monthly churn, you are losing about 22% of your revenue every year.\" Two percent times 12 would be 24%. His \"about 22%\" is the compounded figure: 1 - 0.98<sup>12</sup> = 21.5%. He does not show the formula, but his number follows it, and the difference between 22% and 24% is the same trap at a smaller rate.")],
 demo=dict(h2="Build the layer cake", lede="Use the layer cake below to see what each cancellation rate does, then spring the yearly trap on purpose. Then find the same lines in the starter workbook, and build four months of cohorts by hand.",
  fig=fig("a3d", 236, "Four steps: try three cancellation rates, try the two ways of converting a yearly figure, read the cohort lines in the starter workbook, and build four months of cohorts on paper.", "try it, trap it, read it, build it by hand", [
     dial(40, 34, "mint"), bar(122, 46, 50, 14, "soft"), bar(122, 68, 36, 14, "soft"), bar(122, 90, 22, 14, "soft"),
     label(105, 156, "Three rates", "L", "middle"), label(105, 174, "6 min", "S", "middle"), arrow(190, 74, 230, 74),
     bar(244, 40, 120, 18, "red"), bar(244, 70, 104, 18, "mint"),
     label(304, 156, "The yearly trap", "L", "middle"), label(304, 174, "5 min", "S", "middle"), arrow(380, 74, 420, 74),
     cells(432, 36, 5, 4, 30, 18, {(3, c): "mint" for c in range(5)}),
     label(507, 156, "Read the workbook", "L", "middle"), label(507, 174, "6 min", "S", "middle"), arrow(598, 74, 638, 74),
     doc(652, 30, 64, 88, "white", 4), person(740, 44, "soft"),
     label(720, 156, "Four months by hand", "L", "middle"), label(720, 174, "5 min", "S", "middle"),
     label(30, 222, "Subscribers are a stack of groups; the monthly rate decides how fast each group shrinks.", "N")]),
  widget='    <div id="fmd-bench" data-mode="cohort"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Three rates.</strong> Six minutes. In the exercise above, press <em>4%</em>, <em>6%</em> and <em>8%</em> in turn. For each, write down the four numbers it shows: subscribers at month 24, revenue over 24 months, still there after 12 months, and where the stack levels off. Then say in one line why the level moves more than the month-24 number.", "★ The three rates, after you have tried", """
          month 24   revenue      after 12   levels
4%        7,807      £2,702,975   61%        12,500
6%        6,446      £2,376,367   48%         8,333
8%        5,405      £2,108,183   37%         6,250

The level is 500 / rate, reached only after
many years. In 24 months the stack is still
climbing, so month 24 moves less than the
level does."""),
   ("<strong>The yearly trap.</strong> Five minutes. Now the data says 50% cancel within a year. Press <em>Divide by 12: 4.2% a month</em> and read the message. Then press <em>Convert: 5.6% a month</em>. Write down how much the first one overstates 24-month revenue, and why.", "★ The trap, after you have tried", """
Divide by 12   4.17% a month keeps 60% after
               a year, not 50%
               month 24: 7,679 subscribers
               revenue £2,673,166
Convert        1 - (1 - 50%)^(1/12) = 5.61%
               keeps exactly 50%
               month 24: 6,681, revenue £2,434,636
Overstated     £238,530, or 9.8%"""),
   (f"<strong>Read the workbook.</strong> Six minutes. Open <code>cinderwell-model.xlsx</code> from {STARTER} in Excel, Google Sheets or Numbers. On the Calculations sheet, read rows 5 to 11 for months 1, 12 and 24. Find Checks C4. Then type =1-(1-50%)^(1/12) in Inputs F8, the base cancellation rate, read AB9 and D11, and type 6% back. On paper: skip to step 4.", "★ What the workbook shows, after you have tried", """
Row 9, end of month   E 500   P 4,367   AB 6,446
Row 11, revenue       E £12,000   AB £154,700
D11, 24-month total   £2,376,367
Checks C4             TRUE: row 9 matches the
                      cohort formula

With 5.61% in F8      AB9 6,681  (typing 5.61%
                      itself gives 6,683)
                      D11 £2,434,636
                      Checks C4 still TRUE"""),
   ("<strong>Four months by hand.</strong> Five minutes. Draw a table: one row for each month's cohort, one column for each calendar month. Fill in months 1 to 4 for Cinderwell, 500 joining each month at 6%, and add each column. Then do the same for a subscription you know, with its own numbers.", "★ Cinderwell's first four months", """
                   month 1   2     3       4
joined in month 1  500       470   442     415
joined in month 2            500   470     442
joined in month 3                  500     470
joined in month 4                          500
subscribers        500       970   1,412   1,827

Each column is the stack; each row is a
cohort. Workbook row 9 gives the same totals.""")],
  bad=("A cohort build that flatters", "50% cancel within a year, so 4.2% a month.\nOne flat rate, with no note of where it came from.\nNo check against the cohort formula.\n\nSubscribers at month 24: 7,679.\nRevenue over 24 months: £2,673,166. Approved?")),
 scripts=SCRIPTS,
 home_h2="Before session 4", home=["For a subscription you know, write down how its cancellation figure is reported: per month, per year, or per cohort.", "If it is yearly, convert it to a monthly rate with 1 - (1 - yearly)^(1/12), and write next to it what dividing by 12 would have given.", "Build four months of the layer cake for it by hand, as in step 4, and work out where its stack would level off: new each month / monthly rate.", "Write one sentence on whether one flat rate is fair for that business, or whether early months lose more. Session 4 turns the rate into lifetime value."],
 quiz=[dict(q="Billing data says 30% of subscribers cancel within a year. Which monthly rate belongs in the model?", a=1, o=["2.5%, because 30% divided by 12 is 2.5%", "About 2.9%, from 1 - (1 - 30%) to the power 1/12", "30%, entered in the model as a yearly rate", "3.0%, rounded up from 2.5% to be safe"], why="Dividing by 12 keeps too many subscribers, because each month's cancellations come from a smaller group. Converting gives the monthly rate that leaves exactly 70% after a year."),
  dict(q="Marketing and the 6% rate stay the same. Why does Cinderwell's subscriber line flatten out?", a=3, o=["Marketing loses its effect after the first year", "The model caps subscribers at a fixed number", "Later cohorts are smaller than earlier ones", "6% of a bigger stack is more people, until leavers equal the 500 joiners"], why="Every month still adds 500. As the stack grows, 6% of it is a bigger number, and near 500 / 0.06 = 8,333 the leavers match the joiners."),
  dict(q="Which statement is fair to both the compounding rule and the HackerNoon piece?", a=0, o=["Compounding fixes dividing by 12; one 2026 contributor argues it can still overstate a cohort's yearly churn", "Compounding is wrong, so divide by 12 instead", "The HackerNoon piece is a professional standard that replaces compounding", "Both say a yearly rate can go straight into a monthly model"], why="Compounding is the standard arithmetic fix. The HackerNoon article, a contributor post, adds a second view about growing businesses. Use compounding, and measure cohorts directly when you have the data.")],
 sources=[(1, "A cohort is a group of customers; cohorts that joined in a particular month; 2% monthly is about 22% a year", "David Skok, SaaS Metrics 2.0, For Entrepreneurs, 2013. Read 19 December 2026"), (1, "Retention by cohort: month 1 = 100% of installed base", "a16z, 16 Startup Metrics, 21 August 2015. Read 19 December 2026"), (1, "Compound, don't multiply; compounding can still overstate a cohort's yearly churn in a growing base", "Malek Damiri, Monthly churn times 12 is not annual churn, HackerNoon, 27 November 2026, a contributor platform. Read 19 December 2026"), (1, "Every number in the exercise, the trap and the workbook", "Calculated in the page from Cinderwell's drivers. A separate Python program and the starter workbook, recalculated in a spreadsheet app, give the same results"), (0, "Cinderwell and its stories", "Constructed for teaching")],
 cheat=[("Cohort", "The subscribers who joined in one month."), ("Retention curve", "Each cohort starts at 100%."), ("One line", "End = start x (1 - rate) + new."), ("Levels off", "New / monthly rate: 8,333."), ("Yearly to monthly", "1 - (1 - yearly)^(1/12)."), ("Never", "Divide a yearly rate by 12.")],
 next="The subscriber line and its revenue are built. Session 4 asks what each subscriber is worth: what one leaves each month, what it cost to win them, how long to earn that back, and the lifetime value that the 6% rate decides.")
