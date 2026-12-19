# Financial Modelling - course map (the one source for every number and fact)

Repo `learn-financial-modelling-with-phoebe`. Six sessions, 45 minutes each. Audience: analysts, finance staff
and founders who use spreadsheets. Case: **Cinderwell**, a constructed monthly plant-subscription business.
Every number below was computed by `materials/cinderwell.py` and `materials/sheet.py`; the page JavaScript
(`assets/model-live.js`) gives the same values (`materials/compare_model.py`, 0 differ), and Apple Numbers,
recalculating the starter workbooks, gives the same 733 formula cells (`materials/check_numbers_export.py`).
Facts from outside are in `materials/sources-raw.md`, all read 19 December 2026.

## 1. Shape

| # | File | Title | Level | Exercise mode | You leave with |
|---|---|---|---|---|---|
| 1 | a1-what-the-model-is-for.html | What the model is for, and the driver tree | 2 | none | a driver tree: decision, output, drivers you can observe |
| 2 | a2-a-layout-a-reader-can-follow.html | A layout a reader can follow | 2 | trace | a model plan: inputs, calculations, outputs apart; one formula per row; units in labels; one timeline |
| 3 | a3-revenue-from-cohorts.html | Revenue from cohorts | 3 | cohort | a cohort revenue build, and the monthly vs yearly cancellation trap |
| 4 | a4-unit-economics.html | Unit economics | 3 | units (main exercise) | contribution, CAC, payback, LTV, and why LTV is disputed |
| 5 | a5-scenarios-and-switches.html | Scenarios and switches | 3 | scenario | one scenario switch and a two-driver sensitivity table |
| 6 | a6-checks-and-the-model-review.html | Checks and the model review | 3 | review | integrity checks, and a review of a model with six planted mistakes |

Main exercise: **The Driver Model**. Starter: `starter/cinderwell-model.xlsx` (clean, live formulas),
`starter/cinderwell-review.xlsx` (six planted mistakes), `cinderwell-inputs.csv`, `cinderwell-base-months.csv`.

## 2. Seams (link once, never reteach) and not covered

- **Finance** (`learn-finance-with-phoebe`): the three statements, working capital, the balance sheet tie, levers on a funding gap. Link from a1 and a6.
- **Business Cases & ROI** (`learn-business-cases-roi-with-phoebe`): NPV, IRR, discounting, tornado charts, the option to wait. Link from a5.
- **Excel & Sheets** (`learn-excel-sheets-with-phoebe`): lookups, types, pivots; it already tells the Reinhart-Rogoff story and quotes Panko. Link from a2 or a6; do not retell Reinhart-Rogoff.
- **Pricing Analytics** (`learn-pricing-analytics-with-phoebe`): price elasticity and willingness to pay. Link from a4 if price is discussed.
- **Time-series Forecasting** (`learn-timeseries-forecasting-with-phoebe`): forecasting a driver from history. Link from a1 or a3.

Not covered: the balance sheet and three-statement integration (Finance), discounting and valuation (Business Cases),
tax, debt schedules, VBA/macros, Monte Carlo simulation, forecasting drivers from data.

## 3. Cinderwell, constructed

Monthly plant box. 24 months. Expected values (fractional subscribers are fine; pages round).

| Driver | Unit | Low | Base | High |
|---|---|---|---|---|
| Marketing spend | £ per month | 30,000 | 30,000 | 30,000 |
| Cost to win one subscriber (CAC) | £ per new subscriber | 75 | 60 | 50 |
| Monthly cancellation rate | share per month | 8% | 6% | 4.5% |
| Price per box | £ per month | 24 | 24 | 26 |
| Cost per box (plants, box, delivery) | £ per month | 14 | 13 | 12.50 |
| Payment fee | share of price | 3% | 3% | 3% |
| Fixed costs | £ per month | 18,000 | 18,000 | 18,000 |
| Cash at the start | £ | 400,000 | 400,000 | 400,000 |

The bar a plan must clear (Cinderwell's own, set by its constructed board): LTV to CAC at least 3; CAC earned back
within 6 months; cash never below £0 in 24 months. The 3 follows Skok; the 6 months sits inside Skok's
best-in-class "5-7 months" and is stricter than his 12-month warning (see section 9).

Model: new subscribers = spend / CAC = **500 a month** (base; **400** low, **600** high). Subscribers at end of month t = start x (1 - cancel) + new.
Revenue = subscribers x price. Contribution = revenue - fee - box costs. Cash flow = contribution - marketing - fixed.

**Base case**
- Contribution per subscriber per month: 24 x (1 - 3%) - 13 = **£10.28**
- Months to earn back CAC: 60 / 10.28 = **5.8**
- LTV = contribution / monthly cancellation = 10.28 / 0.06 = **£171.33**; LTV to CAC = **2.86** (fails the bar of 3)
- Subscribers: month 12 **4,367**; month 24 **6,446**; the stack levels off at 500 / 0.06 = **8,333**
- Revenue: month 1 **£12,000**; month 24 **£154,700**; 24-month total **£2,376,367**
- Cash: lowest **£147,969 in month 13**; **£265,877** at month 24; 24-month cash flow total **-£134,123**
- Verdict: does not clear the bar (LTV to CAC 2.86 below 3; payback and cash pass)
- Cash turns: marketing + fixed = £48,000 a month; / £10.28 = **4,669 subscribers** needed. Subscribers: **4,605** in month 13,
  **4,829** in month 14. Cash flow is first positive in **month 14** (-£658 in month 13, +£1,642 in month 14), so cash is lowest in month 13.
- Expected subscriber life: 1 / 0.06 = **16.7 months**.
- Payback with cancellations: a group of new subscribers, 6% leaving each month, has earned **£53.14** per starting subscriber after
  6 months and **£60.23** after 7: about **7.0 months** to earn back £60, not 5.8.
- Marketing £45,000, rest base: LTV to CAC still **2.86**; lowest cash **£126,155 in month 10**; **£414,816** at month 24.

**Scenarios**

| | Low | Base | High |
|---|---|---|---|
| Contribution per subscriber | £9.28 | £10.28 | £12.72 (12.719) |
| Payback, months | 8.1 | 5.8 | 3.9 |
| LTV | £116.00 | £171.33 | £282.67 |
| LTV to CAC | 1.55 | 2.86 | 5.65 |
| Lowest cash | -£99,869 (month 24) | £147,969 (month 13) | £259,507 (month 7) |
| Cash at month 24 | -£99,869 | £265,877 | £911,170 |
| Revenue over 24 months | | £2,376,367 | £3,399,561 |
| Clears the bar | No | No | Yes |

## 4. The exercise grid (session 4)

Price £20/£24/£28; cancellations 4%/6%/8%; CAC £50/£60/£75; marketing £20k/£30k/£45k; cost per box £11/£13.
162 combinations; **72 clear the bar**.

From base, changing ONE driver: price £28 clears; cancellations 4% clears; CAC £50 clears; cost £11 clears;
**marketing spend never clears** (spend changes how many subscribers, not what each one is worth: LTV to CAC stays 2.86).
LTV to CAC after each single change: price £28 **3.93**; cancellations 4% **4.28**; CAC £50 **3.43**; cost £11 **3.41**.

Other computed facts:
- Price £20, rest base: contribution £6.40, payback 9.4, LTV to CAC 1.78; cash lowest **-£118,302 in month 24** (still falling).
- Price £22, rest base: LTV to CAC 2.32, payback 7.2, lowest cash £55,656 (month 18).
- Price £28, cancellations 8%, rest base: LTV to CAC 2.95, fails. At 8% cancellations with base CAC and cost, **0 of the 3 prices** clear.
- CAC £75, rest base: payback **7.3** months.

## 5. The five answers (session 4)

1. Base LTV to CAC: **2.86**
2. The driver that can never clear the bar on its own: **marketing spend**
3. At £20 a box: cash is lowest in **month 24** (-£118,302)
4. At 8% cancellations: **0** prices clear
5. CAC £75: payback **7.3** months

## 6. The cancellation trap (session 3)

Data: 50% of subscribers cancel within a year.
- Divide by 12: 4.17% a month. That keeps (1 - 0.0417)^12 = **60%** after a year, not 50%.
- Convert: 1 - (1 - 0.5)^(1/12) = **5.61%** a month keeps exactly **50%**.
- Effect on Cinderwell (other drivers base): month-24 subscribers **7,679** (divide) vs **6,681** (convert);
  24-month revenue **£2,673,166** vs **£2,434,636**: overstated by **£238,530 (9.8%)**.
- Skok's example: 2% a month is "about 22%" a year, not 24% (1 - 0.98^12 = 21.5%).
- One month's cohort of 500 at 6%: 500 x 0.94^23 = **120** left in month 24; 0.94^12 = **48%** left after 12 months.

## 7. Sensitivity table (session 5): lowest cash in 24 months, rest at base

| cancel \ price | £20 | £22 | £24 | £26 | £28 |
|---|---|---|---|---|---|
| 4% | -£33,889 | £98,050 | £169,830 | £215,580 | £247,149 |
| 5% | -£76,941 | £79,225 | £159,831 | £209,313 | £243,266 |
| 6% | -£118,302 | £55,656 | **£147,969** | £202,245 | £238,223 |
| 7% | -£155,783 | £23,465 | £133,641 | £194,454 | £233,329 |
| 8% | -£189,818 | -£19,406 | £115,740 | £184,819 | £227,292 |

## 8. The workbook (sessions 2 and 6)

Four sheets: Inputs, Calculations, Outputs, Checks. 28 input cells (blue), 367 formulas. Calculations: 13 lines,
each one formula copied across 24 monthly columns (E to AB), with a 24-month total in column D. Inputs column C
uses `=CHOOSE($C$4, low, base, high)`, so one cell (C4) switches the scenario. Checks: subscribers match the
cohort formula; cash-flow total = contribution - marketing - fixed; month-24 cash = start + all cash flows;
scenario is 1, 2 or 3; cancellation rate between 0 and 1; a master check (AND of all five).

Session 2 demo: typing £12,000 over Calculations E11 (month-1 revenue). In the base case nothing looks different.
Switch to high and the formula would give £15,600; the typed cell stays £12,000, and the 24-month revenue reads
£3,395,961 instead of £3,399,561.

**Six planted mistakes** (`cinderwell-review.xlsx`, session 6):

| # | Where | Mistake | Base case | High case |
|---|---|---|---|---|
| 1 | Calculations row 12 | fee typed as 0.03 in the formula | no change | no change (fee is 3% in every case) |
| 2 | Outputs row 11 | revenue total stops at month 23 | £2,221,667 instead of £2,376,367 | £3,167,708 instead of £3,399,561 |
| 3 | Inputs row 12 / Calculations row 17 | fixed costs entered per year (216,000), used as monthly | lowest cash -£4,486,123 | -£3,840,830 |
| 4 | Inputs row 9 | price typed 24, not CHOOSE | no change | LTV to CAC 4.79 instead of 5.65; revenue £3,138,056 |
| 5 | Calculations row 18 | cash flow adds marketing | the cash-flow check turns FALSE | same |
| 6 | Checks row 5 | that check compares the total with itself | always TRUE | always TRUE |

Alone, mistake 5 is caught by check 5. In the full review copy, restoring the real check 5 turns C5 FALSE, and the master check C10 with it. With mistake 6 in place, every check says TRUE.
All six together, base: lowest cash -£3,046,123 (month 24), every check TRUE, verdict No.
High: revenue £2,924,038 (clean £3,399,561), LTV to CAC 4.79 (5.65), lowest cash -£2,654,490 (£259,507), verdict No (Yes).
Three of the six (1, 4, 6) change nothing a reader sees in the base case.

## 9. Sources and contested items (detail and quotes: materials/sources-raw.md)

- FAST Standard 02c (July 2019, CC BY 4.0): Foundation / Workings / Presentation / Control sheets; 3.02-01 formulas must be consistent; 3.04-01 no embedded constants (universal ones like 12 allowed); 3.05-04 units designator on every line; 1.01-03 one time ruler.
- ICAEW Financial Modelling Code (launched late 2018; PDF served is the 2024 printing): segregate inputs, calculations, outputs; inputs distinguished by fill colour; strictly consistent formulas; hardcoding defined; units labels; equality checks and a master check; user guide inside the workbook.
- SSRB standards (2003; last version 7.2; no longer maintained) and Corality SMART: rule wording not verified, name only.
- EuSpRIG (founded 1999): TransAlta 2003, US$24 million, "cut-and-paste error"; Canopy Growth 2019 refiling.
- JPMorgan Task Force report, 16 January 2013: copy-and-paste between spreadsheets (printed p.124); divided by their sum instead of their average (printed p.128); "likely" muted volatility by a factor of two; unclear when introduced.
- Skok, SaaS Metrics 2.0 (2013): LTV to CAC "higher than 3"; best recover CAC in 5-7 months; beyond 12 months anemic; "only guidelines"; cohort definition; 2% monthly "about 22%" a year.
- Gurley, Above the Crowd, 4 September 2012: LTV formula's simplicity and certainty make it dangerous; inputs are interdependent.
- a16z "16 Startup Metrics" (2015): retention by cohort, month 1 = 100%.
- CFI (Vipond, April 2020): scenario vs sensitivity definitions; ICAEW: an engine to pass scenarios and sensitivities through.
- Panko (1998, revised 2008): 88% of 113 field-audited spreadsheets had errors, several studies counted only major errors; cell error rate about 2% in a simple lab task. Excel & Sheets already uses Panko; here, one line at most.

Contested (teach both sides, never resolve):
1. **LTV**: Skok uses LTV to CAC above 3 as a health guide; Gurley says the formula's inputs move together and its certainty is false.
2. **CAC payback**: Skok gives 5-7 months for the best and 12 months as the warning line. Quote both.
3. **Range names**: FAST says do not use Excel names; ICAEW says use clear range names where appropriate.
4. **Inputs on dashboards**: ICAEW allows them if clearly marked; FAST keeps inputs apart from presentation.
5. **Vocabulary**: FAST's Foundation / Workings / Presentation / Control vs ICAEW's inputs / calculations / outputs.
6. **Churn conversion**: compounding is the arithmetic fix; a 2026 HackerNoon piece argues even that can overstate a cohort's annual churn in a growing base. No professional-body source read.
7. **Spreadsheet error rates**: figures differ by paper (24% of 367 in older audits; 88% of 113 since 1995, major errors only in several studies).

## 10. Added from the session writers (computed with cinderwell.py and sheet.py)

- Month-1 revenue, E11: low £9,600 (400 x £24); high £15,600 (600 x £26).
- With £12,000 typed over E11, every check still says TRUE in all three cases: checks only catch what they compare.
- One cohort at 6%: 500, 470, 442, 415 (100%, 94%, 88%). Stack months 1-4: 500, 970, 1,412, 1,827. Month 13: 262 leave (6% of 4,367).
  "48% after 12 months" counts 12 months after joining (month 13); "120 in month 24" counts 23 months.
- Chips: 4% gives 7,807 at month 24, £2,702,975 over 24 months, 61% left after 12 months, levels off at 12,500.
  8% gives 5,405, £2,108,183, 37%, 6,250.
- Trap: 95.83% vs 94.39% kept each month. 30% a year is about 2.93% a month.
- Typing 5.61% (rounded) into Inputs F8 gives 6,683 and £2,435,030; typing =1-(1-50%)^(1/12) gives the exact 6,681 and £2,434,636.
