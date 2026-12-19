from pagelib import *

PR = "https://phoebefu6.github.io/learn-pricing-analytics-with-phoebe/"
SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'


def blocks(x, y, n, w, h=22, full=None, fill="soft"):
    """n blocks of width w; the last one cut to `full` share of its width"""
    out = []
    for i in range(n):
        ww = w if (full is None or i < n - 1) else max(4, round(w * full))
        out.append(bar(x + i * (w + 3), y, ww, h, fill))
    return out


PAGE = dict(
 level=3, accent="Unit economics", aud=["Analysts, finance staff and founders who use spreadsheets", "No code: the exercise runs in the page"],
 agenda=["Contribution, CAC and payback, LTV and its critics", "the Driver Model"],
 desc="What one subscriber leaves each month, what it cost to win them, how long it takes to earn that back, and what they are worth over their life. Then drive Cinderwell's model to find which single change clears the bar, and which never can.",
 sub="Session 3 built revenue from cohorts. Now the question becomes per subscriber: what does one leave each month, what did it cost to win them, and are they worth it? Four numbers answer it, and one of them is argued about by people who know the field well.",
 intro_h2="Where this session sits",
 intro="The example is still <strong>Cinderwell, a constructed plant-subscription business</strong>. Its base case: £24 a box, a 3% payment fee, £13 for the plants, box and delivery, £60 to win each new subscriber, and 6% of subscribers cancelling each month. <strong>Contribution</strong> is what a subscriber leaves after the costs that come with them. <strong>CAC</strong>, customer acquisition cost, is what it costs to win one. <strong>LTV</strong>, lifetime value, is the contribution a subscriber leaves over their whole time as a customer.",
 win="You leave with the four numbers for Cinderwell's base case, five answers you found by driving the model, and a one-line note on what LTV can and cannot tell you.",
 parts=[
  dict(covers="contribution", h2="What one subscriber leaves each month", mins=5,
   lede="Start with one box. Take away every cost that comes with it: the payment fee and the box itself. What is left is the contribution. Fixed costs are not in it, because they do not change with one more subscriber.",
   fig=fig("a4a", 280, "A bar for one 24 pound box split into three parts: payment fee 72 pence, box cost 13 pounds, and 10 pounds 28 left. Below, fixed costs of 18,000 pounds a month sit apart, covered by the whole stack of subscribers.", "one box, split", [
     label(40, 34, "ONE BOX, £24", "A"),
     box(40, 46, 26, 54, "", [], fill="tint"),
     box(70, 46, 420, 54, "Box cost £13.00", ["plants, box, delivery"], fill="mint"),
     box(494, 46, 330, 54, "Left: £10.28", ["the contribution"], fill="soft"),
     label(40, 122, "payment fee £0.72 (3% of £24)", "S"),
     arrow(659, 106, 659, 150),
     box(560, 156, 260, 66, "x 4,669 subscribers", ["covers £48,000 a month of", "marketing and fixed costs"], fill="white"),
     brick(40, 164, 160, 54, "tint"),
     label(220, 186, "Fixed costs, £18,000 a month:", "L"),
     label(220, 204, "rent and payroll, not per box", "S"),
     label(40, 268, "Constructed Cinderwell base case. £24 x (1 - 3%) - £13 = £10.28.", "N")]),
   cards=[("live", "Contribution, not revenue", 3, "<p>Revenue per subscriber is £24, but £13.72 of it leaves again with the box and the fee. The <strong>£10.28</strong> left is what pays for marketing, rent and payroll. Every unit-economics number below is built on contribution. Built on revenue, payback would look more than twice as fast.</p>" + code('''Outputs!C4   =Inputs!C9*(1-Inputs!C11)-Inputs!C10
             price  x (1 - fee)    - cost per box''', "The formula in the starter workbook, with the inputs it reads.")),
     ("live", "When the cash turns", 3, "<p>Marketing and fixed costs together are £48,000 a month. At £10.28 each, Cinderwell needs <strong>4,669 subscribers</strong> to cover them. It has 4,605 in month 13 and 4,829 in month 14. So cash flow turns positive in month 14, and the cash balance is at its lowest in month 13: £147,969. The model in session 3 gives the same month, from the cohorts.</p>"),
     ("self", "Which costs are variable", 2, "<p>A cost belongs in contribution if one more subscriber brings it. The box and the payment fee do. Customer support might, partly. Rent does not. When in doubt, ask what happens to the cost if Cinderwell had 1,000 more subscribers next month. Price itself is a driver here; how customers respond to a price change is the subject of <a href=\"" + PR + "\">Pricing Analytics</a>.</p>")],
   story="<strong>The margin that was revenue.</strong> Cinderwell's first investor pack showed payback in 2.5 months: £60 divided by £24. The investor's analyst redid it on contribution, £60 divided by £10.28, and got 5.8. Nothing in the business had changed. The first number had left out the box."),
  dict(covers="CAC and payback", h2="What it cost to win them, and how long to earn it back", mins=5,
   lede="CAC is all the marketing in a period divided by the new subscribers it brought. Payback is CAC divided by the monthly contribution: the months until one subscriber has paid back what it cost to win them.",
   fig=fig("a4b", 280, "A dashed bar for the 60 pound CAC. Below it, blocks of 10 pounds 28, one per month: five full blocks and most of a sixth reach the end of the dashed bar, 5.8 months. A second row, drawn to the same scale, shows that with 6 percent leaving each month the blocks shrink, and seven of them are needed.", "months of contribution until CAC is covered", [
     label(40, 34, "CAC: £30,000 / 500 NEW = £60", "A"),
     box(40, 46, 600, 30, "", [], fill="white", dash=True),
     label(652, 66, "£60", "B"),
     *[bar(40 + round(i * 102.8), 92, round(min(102.8, 600 - i * 102.8)), 24, "soft") for i in range(6)],
     label(652, 109, "5.8 months", "L"),
     label(40, 140, "If the subscriber stays every month: £60 / £10.28 = 5.8", "S"),
     *[bar(40 + round(sum(102.8 * 0.94 ** j for j in range(i))), 166, round(102.8 * 0.94 ** i), 24, "mint") for i in range(7)],
     label(700, 183, "about 7.0", "L"),
     label(40, 214, "With 6% leaving each month, a group of new subscribers", "S"),
     label(40, 230, "has earned £53 each after 6 months and £60 after 7.", "S"),
     label(40, 268, "Constructed Cinderwell base case.", "N")]),
   cards=[("live", "CAC: all of it, divided by the new", 3, "<p>Divide <em>all</em> the marketing spend by <em>all</em> the new subscribers in the same period: £30,000 / 500 = <strong>£60</strong>. Leaving out the agency fee, or counting subscribers who came by word of mouth as if marketing bought them, makes CAC look smaller than it is. Whichever way you count, write it next to the number, and use the same way every month.</p>"),
     ("live", "Payback, and the guide people quote", 3, "<p>£60 / £10.28 = <strong>5.8 months</strong>. David Skok's widely used guide to subscription metrics says \"many of the best SaaS businesses are able to recover their CAC in 5-7 months\". The same guide calls profitability \"anemic\" if it takes beyond 12 months. Both lines are in the guide, and it adds that these are \"only guidelines\". Cinderwell's board chose 6 months as its bar: inside the best range, and well inside 12.</p>"),
     ("self", "Simple payback assumes nobody leaves", 2, "<p>5.8 months is the time for one subscriber who stays. In a real group, 6% leave each month, so the group earns less each month than it did the month before. Per starting subscriber, it has earned £53.14 after 6 months and £60.23 after 7: <strong>about 7.0 months</strong>, not 5.8. Both are correct answers to different questions. Say which one you show.</p>")],
   story="<strong>A guide, not a law.</strong> Skok wrote his metrics guide in 2013 for software companies, where a customer usually costs almost nothing to serve. Cinderwell ships a physical box every month, so each subscriber brings a real cost. Using his numbers as a bar is a choice the board made, and the model writes it down on the Inputs sheet, where anyone can change it."),
  dict(covers="LTV, and its critics", h2="Lifetime value, and why it is argued about", mins=5,
   lede="If 6% of subscribers leave each month, the average subscriber stays 1 / 0.06 = 16.7 months. Multiply by what they leave each month and you have lifetime value: £10.28 / 0.06 = £171.33. Divide by CAC and you have the ratio people quote: 2.86.",
   fig=fig("a4c", 300, "Bars for one subscriber's expected contribution each month, shrinking by 6 percent a month over 40 months. A label says the bars add up to 171 pounds 33. Beside it, a balance compares LTV of 171 pounds 33 with three times CAC, 180 pounds: the CAC side sits lower.", "the shrinking bars add up to LTV", [
     label(40, 34, "EXPECTED CONTRIBUTION, MONTH BY MONTH", "A"),
     *[bar(40 + i * 12, 170 - round(110 * 0.94 ** i), 9, round(110 * 0.94 ** i), "soft") for i in range(40)],
     line(40, 172, 520, 172),
     label(40, 192, "month 1", "S"), label(520, 192, "month 40", "S", "end"),
     label(160, 80, "these add up to", "S"), label(160, 98, "£10.28 / 0.06 = £171.33", "L"),
     line(690, 90, 690, 220), path("M610 86 L770 108"),
     box(570, 96, 100, 54, "LTV", ["£171.33"], fill="soft"),
     box(720, 118, 120, 54, "3 x CAC", ["£180"], fill="mint"),
     label(690, 246, "LTV to CAC: 171.33 / 60 = 2.86", "R", "middle"),
     label(40, 288, "Constructed Cinderwell base case. The bar asks for at least 3; the base case falls short.", "N")]),
   cards=[("live", "LTV in one line", 3, "<p>Simple LTV is contribution per month divided by the monthly cancellation rate. Both must be monthly. Cinderwell's base case: <strong>£171.33</strong>, and LTV to CAC is 171.33 / 60 = <strong>2.86</strong>.</p>" + code('''Outputs!C6   =C4/Inputs!C8     LTV: contribution / cancel rate
Outputs!C7   =C6/Inputs!C7     LTV to CAC''')),
     ("live", "Two views of the same ratio", 4, "<p><strong>The guide.</strong> Skok writes that \"The best SaaS businesses have a LTV to CAC ratio that is higher than 3\". Many boards, Cinderwell's included, use 3 as a bar.</p><p><strong>The warning.</strong> Bill Gurley, an investor at Benchmark, wrote in 2012 that the formula's danger is \"its simplicity and certainty\", and that its inputs \"are interdependent not independent\". Spend more on marketing and CAC usually rises; raise the price and cancellations may rise too. A model that holds each driver still can overstate what a change is worth.</p><p>Both can be true. Use the ratio as a check on the drivers, and test how it moves when they move together: session 5 does that.</p>"),
     ("self", "What 16.7 months assumes", 2, "<p>Dividing by 6% assumes that rate holds for ever. The bars in the figure run on long after Cinderwell's 24 months of history. If later cancellations are higher than early ones, LTV is too big; if loyal subscribers stay for years, it is too small. Cohort data, session 3, is the only way to know which.</p>")],
   story="<strong>The fix that is not one.</strong> Cinderwell's base case fails the bar on one number: LTV to CAC is 2.86, not 3. The marketing manager proposed spending £45,000 a month instead of £30,000. More subscribers, more revenue, more cash by month 24: £414,816 instead of £265,877. LTV to CAC stayed at 2.86. Spending more buys more of the same subscriber; it does not change what each one is worth.")],
 demo=dict(h2="The Driver Model", lede="Answer five questions by driving the model: pick a value for each driver and read the outputs. Then read the same formulas in the starter workbook, find every single change that clears the bar, and test a partner.",
  fig=fig("a4d", 236, "Four steps: answer five questions with the model, read the Outputs sheet in the workbook, find the single changes that clear the bar, and ask a partner.", "drive it, read it, fix it, test it", [
     screen(40, 36, 130, 84, "white"), *blocks(54, 64, 4, 22, 16, None, "soft"), bar(54, 90, 70, 16, "mint"),
     label(105, 156, "Five questions", "B", "middle"), label(105, 174, "9 min", "S", "middle"), arrow(186, 78, 226, 78),
     cells(238, 40, 3, 4, 30, 18, {(1, 1): "soft", (2, 1): "soft"}), label(283, 156, "Read the formulas", "L", "middle"), label(283, 174, "5 min", "S", "middle"), arrow(340, 78, 380, 78),
     dial(400, 38, "mint"), label(435, 156, "One change", "L", "middle"), label(435, 174, "5 min", "S", "middle"), arrow(494, 78, 534, 78),
     person(560, 44, "soft"), speech(616, 30, 210, 40, "Why not just spend more?"), label(670, 156, "Test a partner", "L", "middle"), label(670, 174, "3 min", "S", "middle"),
     label(30, 222, "Unit economics ask whether each customer is worth winning, before asking how many.", "N")]),
  widget='    <div id="fmd-bench" data-mode="units"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show the base case.</p></noscript>\n',
  steps=[("<strong>Five questions.</strong> Nine minutes. Use only the model above: pick a value in each row, read the outputs and the cash line, and use <em>Back to base</em> between questions. Then check your answers.", "★ The answers, after you have tried", """
1  2.86 (171.33 / 60)
2  Marketing spend. It changes how many
   subscribers, never what each is worth
3  Month 24: at £20 a box, cash is still
   falling at the end (-£118,302)
4  None of the three. At 8%, even £28 gives
   LTV to CAC of 2.95
5  7.3 months (£75 / £10.28)"""),
   ("<strong>Read the formulas.</strong> Five minutes. Open <code>cinderwell-model.xlsx</code> from <a href=\"https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter\">the starter</a> in Excel, Google Sheets or Numbers, and go to the Outputs sheet. Click C4 to C7 and read each formula. On paper: write the four formulas from memory, then check them.", "★ The Outputs sheet", """
C4  contribution  =Inputs!C9*(1-Inputs!C11)-Inputs!C10
C5  payback       =Inputs!C7/C4
C6  LTV           =C4/Inputs!C8
C7  LTV to CAC    =C6/Inputs!C7

Base case: £10.28, 5.8, £171.33, 2.86x.
Every number comes from an Inputs cell;
no number is typed into a formula."""),
   ("<strong>One change.</strong> Five minutes. From the base case, change one driver at a time. Which single changes clear the bar? For each, write who would have to make it happen.", "★ Every single change that clears it", """
Price £28            LTV to CAC 3.93
Cancellations 4%     LTV to CAC 4.28
CAC £50              LTV to CAC 3.43
Cost per box £11     LTV to CAC 3.41
Marketing, any       never: stays 2.86

Of all 162 combinations in the model,
72 clear the bar."""),
   ("<strong>Test a partner.</strong> Three minutes. Ask your partner why Cinderwell should not simply spend more on marketing. If they answer without mentioning what each subscriber is worth, show them the second question.",)],
  bad=("Unit economics that flatter", "LTV = price x 1 / cancel rate.\nCAC leaves out the agency fee.\nPayback uses revenue, not contribution.\nThe 6% is the best month, not the average.\n\nLTV to CAC: well above 3. Approved?")),
 scripts=SCRIPTS,
 home_h2="Before session 5", home=["Work out contribution per customer for a business you know. List which costs you counted as variable, and why.", "Work out its CAC two ways: paid marketing only, and all marketing and sales cost. Write both next to each other.", "Compute simple payback and LTV. Then write one reason each might be too high and one reason each might be too low.", "Find a driver in your model that would probably move if another one did, the way CAC rises when spend rises. Session 5 tests drivers moving together."],
 quiz=[dict(q="Cinderwell's box sells for £24, with a 3% fee and £13 of costs per box. What is the contribution per subscriber per month?", a=1, o=["£24.00", "£10.28", "£11.00", "£6.00, after fixed costs per subscriber"], why="Contribution takes away the costs that come with each box: £24 x (1 - 3%) - £13 = £10.28. Fixed costs are not per subscriber."),
  dict(q="Raising marketing from £30,000 to £45,000 a month leaves LTV to CAC at 2.86. Why?", a=3, o=["The model has a bug in its marketing row", "Higher spend always lowers CAC", "LTV to CAC only uses fixed costs", "Spend changes how many subscribers are won, not what each costs to win or leaves each month"], why="With CAC held at £60, more spend buys more of the same subscriber. Only price, costs, cancellations or CAC change the ratio."),
  dict(q="Which statement about LTV is fair to both Skok and Gurley?", a=0, o=["LTV to CAC is a useful guide, but its inputs move together, so test it with drivers changed at once", "LTV is wrong and should never be used", "Any LTV to CAC above 3 proves a business is healthy", "LTV is only valid for software companies"], why="Skok offers above 3 as a guideline; Gurley warns that the inputs are interdependent and the formula looks more certain than it is. Use it, and test it.")],
 sources=[(1, "Recover CAC in 5-7 months for the best; anemic beyond 12; LTV to CAC higher than 3; only guidelines", "David Skok, SaaS Metrics 2.0, For Entrepreneurs, 2013. Read 19 December 2026"), (1, "LTV's danger is its simplicity and certainty; its inputs are interdependent", "Bill Gurley, The Dangerous Seduction of the Lifetime Value (LTV) Formula, Above the Crowd, 4 September 2012"), (1, "Every number in the exercise and the five answers", "Calculated in the page from Cinderwell's drivers. A separate Python program and the starter workbook, recalculated in a spreadsheet app, give the same results"), (0, "Cinderwell, its bar and its stories", "Constructed for teaching")],
 cheat=[("Contribution", "Price less fee less box cost."), ("CAC", "All marketing / all new subscribers."), ("Payback", "CAC / contribution, in months."), ("LTV", "Contribution / monthly cancel rate."), ("LTV to CAC", "A guide: Skok says above 3."), ("Spend", "Buys more subscribers, not better ones.")],
 next="Every answer today held the other drivers still. Session 5 moves them together: one switch for low, base and high cases, and a table that moves two drivers at once.")
