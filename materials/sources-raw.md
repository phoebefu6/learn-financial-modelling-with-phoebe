# Sources (raw) - learn-financial-modelling-with-phoebe

Research pass, all items read on 2026-12-19. Every quote below was copied from the text of the page or PDF
as fetched that day (PDFs extracted to text with PyMuPDF; HTML stripped to text and grepped). Nothing is
quoted from memory. Where a source could not be read it says COULD NOT VERIFY and why.
Punctuation note: curly quotes/apostrophes and en dashes in the originals are written here as straight
ASCII quotes and hyphens; the words themselves are unchanged.

Page references: "PDF p." = page index of the PDF file; "printed p." = number printed on the page.

---

## 1. The FAST Standard

- **URL (standard PDF):** https://fast-standard.org/wp-content/uploads/2019/10/FAST-Standard-02c-July-2019.pdf
- **URL (home / standard page):** https://www.fast-standard.org/ and https://fast-standard.org/the-fast-standard
- **Date read:** 2026-12-19
- **What FAST stands for:** "rules founded on the acronym FAST: flexible, appropriate, structured, and transparent." (PDF p.5, "The FAST Philosophy"). The home page header says "Flexible, Appropriate, Structured & Transparent".
- **Current version and date:** the document cover reads "Version/ FAST Standard 02c July 2019" (PDF p.1); every page footer reads "FAST Standard 02c July 2019". Neither the home page nor the-fast-standard page states a version number in text; the only download offered is the 02c July 2019 file. No 02d or later version found. Licence: Creative Commons Attribution 4.0 (PDF p.2).
- **Quotes (rule wording):**
  - Separation of inputs / calculations / outputs (FAST's own vocabulary is Foundation / Workings / Presentation / Control, not "inputs, calculations, outputs"):
    - Rule: "FAST 1.01-01 Group or separate worksheets by type: Foundation, Workings, Presentation, and Control" (Appendix C, PDF p.64)
    - Body: "Foundation, including sheets for inputs, timing flags, indexation factors: the model's chassis or main underpinnings." (PDF p.15)
    - Also: "FAST 1.02-02 Do not attempt to optimise calculation layout and user interface / presentation on the same worksheet" (PDF p.64)
    - Also: "FAST 1.01-07 Calculate only once" - body: "A given calculation should appear only once in a model." (PDF p.17)
  - One formula consistent across a row:
    - Rule: "FAST 3.02-01 Formulas must be consistent" / "FAST-3.02-01.1 except when marked as temporary code" (PDF p.67)
    - Body: "Series calculations must be constructed from consistent formulas along the axis of presentation." and "This is one of only a few universally accepted principles of good modelling." (PDF p.35)
  - No hard-coded numbers in formulas:
    - Rule: "FAST 3.04-01 Do not write formulas with embedded constants" with exceptions "except when constants are universal" and "except when constants are deliberately embedded to avoid their manipulation" (PDF p.68)
    - Body: "Embedding commercial information, for example an inflation rate, is never a good idea, as both clarity of model assumptions and active parameterisation are lost." (PDF p.40)
    - Body: "Embedding a 24 (for 24 hours per day), 12 (12 months a year), 1000 (dollars in $ 000s) is permissible, even sensible." (PDF p.40)
  - Units / labels:
    - "FAST 3.05-01 Provide a label for all line items"; "FAST 3.05-03 All line items must have a unique label"; "FAST 3.05-04 Include a units designator on all line items" (PDF p.69)
    - Body: "Label everything with a units designator; a missing unit is something that needs attention." (PDF p.43)
    - "FAST 3.05-13 Unit designators must be consistently applied throughout the model" (PDF p.69)
  - Timeline:
    - "FAST 1.01-03 Maintain a consistent time ruler throughout the model" / "except when multiple time resolutions are required" (PDF p.64)
    - Body: "each worksheet in the model should have an identical time axis." (PDF p.17)
    - "FAST 2.01-07 Present information horizontally" and "FAST 3.07-01 Use timing flags" (PDF p.65, p.69)
- **Summary:** An open (CC BY 4.0) rulebook, version 02c July 2019, that splits a model into Foundation/Workings/Presentation/Control sheets, demands row-consistent formulas, bans embedded commercial constants, and requires labels, units and one time ruler.

---

## 2. ICAEW Financial Modelling Code

- **URL (PDF):** https://www.icaew.com/-/media/corporate/files/technical/technology/excel-community/financial-modelling-code.ashx
- **URL (landing page):** https://www.icaew.com/technical/technology/excel-community/improve-your-financial-modelling-practice
- **URL (launch date source):** https://www.icaew.com/technical/technology/excel-community/webinars-excel/2019-and-pre/financial-modelling-code
- **Date read:** 2026-12-19
- **Edition / year:** The PDF currently served is marked "© ICAEW 2024" and "08/24" on the back page (i.e. August 2024 printing). The 2019 webinar page says: "Late 2018, ICAEW launched the Financial Modelling Code, a high-level guide to the goals and methods of good financial models." No document calling itself a "2nd edition" of the Code was found; the "Second Edition" ICAEW title is the separate Corporate Finance Faculty "Best Practice Guideline: Financial Modelling", which the Code says "conforms to this Code" (PDF p.4).
- **Character:** "The Code is not intended to be a tick-box compliance tool; rather it is a framework for anyone looking to set an organisational standard" (PDF p.4, printed p.2). Built from "seven organisations' modelling standards or methodologies" (same page).
- **Quotes by theme (printed page numbers):**
  - Structure: "Logic should also flow consistently from inputs to calculations to outputs." (p.4)
  - Structure: "Segregate inputs (assumptions), calculations and outputs (results), either by using separate worksheets, or demarcated sections on the same worksheet." (p.4)
  - Structure / timeline: "Display time periods horizontally." (p.4); "Include only one timeline on each worksheet." (p.9)
  - Inputs: "Create a unique location for each input value, and structure all calculations that need the value to refer to that single input location" (p.6)
  - Inputs: "Distinguish input cells from other cell types using a defined cell fill colour and/or a cell border, not just a defined font colour." (p.5)
  - Calculations (consistency): "Make formulas strictly consistent across formula blocks, so the formula can be copied and pasted across the block." (p.8)
  - Calculations (hardcoding): definition "Fixed values embedded into a formula, such as a tax rate entered as 20% within a formula." and "hardcoding should never be used for values that could foreseeably change during the life of the model" (p.17)
  - Units: "Label each value or set of values with the unit that applies to them." (p.11)
  - Outputs: "Include one or more dashboards summarising important outputs that answer the questions the model was built for." (p.4)
  - Checks: "Include an equality check for each set of values that are calculated separately but ought to be equal" (p.14); "A master check tests whether any checks in the model are in breach and alerts the user if any are." (p.15)
  - Review: "implement a review and testing regime consistent with the risk presented." (p.14)
  - Documentation: "Include in the model a worksheet dedicated to being a user guide." and "Don't store documentation in a separate file or email that may become separated from the model itself." (p.6)
- **Summary:** ICAEW's principles-based Code (launched late 2018; PDF now served is the 2024 printing) says separate inputs, calculations and outputs, keep formulas consistent, avoid hardcoding, label units, build checks plus a master check, and keep the user guide inside the workbook.

---

## 3. Other model standards

### 3a. SMART (Corality)
- **URL:** http://web.archive.org/web/20191023021335/http://www.corality.com/smart (Wayback snapshot of 23 Oct 2019; the live corality.com page was not reached)
- **Date read:** 2026-12-19
- **Quotes:**
  - "Hard coding. Circular references. Black box formulae. External links. Poor referencing. They're everyone's worst nightmare."
  - "Successful scenario analysis depends on the underlying model having: full flexibility in all key drivers, robust timing architecture and transparent calculation blocks."
- **Summary:** Corality's marketing page (2019 archive) presents SMART as a house modelling methodology for consistent, transparent, scenario-ready models. The page does NOT spell out what the letters S-M-A-R-T stand for, and the full SMART guideline document was not read (only an unofficial Scribd copy turned up) - treat rule wording as COULD NOT VERIFY.

### 3b. Spreadsheet Standards Review Board (SSRB) - Best Practice Spreadsheet Modeling Standards
- **URL:** http://web.archive.org/web/20260316144713/https://ssrb.org/ (Wayback snapshot of 16 Mar 2026)
- **Date read:** 2026-12-19
- **Quotes:**
  - "The Spreadsheet Standards Review Board ('SSRB') was established in 2003 to provide a medium through which a generally-applicable, comprehensive set of Best Practice Spreadsheet Modeling Standards ('Standards') could be publicly maintained."
  - "These Standards are no longer actively maintained" (banner note; same page says "the last version of the Standards being Version 7.2.")
- **Summary:** SSRB (run pro bono by BPM and Modano) published the Best Practice Spreadsheet Modeling Standards, last version 7.2; the site now says they are no longer maintained. The standards text itself was not read - individual rule wording COULD NOT VERIFY.

---

## 4. EuSpRIG

- **URLs:** https://eusprig.org/ ; https://eusprig.org/about/constitution-history/ ; https://eusprig.org/about/about-eusprig/ ; https://eusprig.org/research-info/horror-stories/
- **Date read:** 2026-12-19
- **Stated purpose (quotes):**
  - "The constitutional purpose of EuSpRIG is to promote a free exchange of information on the risks inherent in the use of electronic spreadsheet programs" (Constitution & History page)
  - Home page: "the World's premier site for information, action, conferences and dialogue on Spreadsheet Risk Management"
  - Founding: "EuSpRIG was founded in March 1999 as a collaboration between spreadsheet researchers at the University of Greenwich, the Cardiff Metropolitan University and HM Customs & Excise."
- **Horror story with a figure (as EuSpRIG reports it):** Identifier NS10, Organization: TransAlta, Release Date: Jun-03, Discrepancies: $24 million.
  - "TransAlta Corp. said on Tuesday it will take a $24 million charge to earnings after a bidding snafu"
  - CEO quote as reproduced by EuSpRIG: "It was literally a cut-and-paste error in an Excel spreadsheet that we did not detect" (Steve Snyder)
- **Alternative with a recent date:** POB1901, Canopy Growth, Release Date 21/02/2019, Discrepancy CA$48M - "refiled its third-quarter management discussion and analysis, or MD&A, on Thursday due to a spreadsheet formula error."
- **Summary:** A voluntary non-profit group (founded 1999) that collects spreadsheet-risk research and a public list of real spreadsheet failures; TransAlta's 2003 cut-and-paste error cost a reported US$24 million.

---

## 5. JPMorgan "London Whale" Task Force report

- **Title:** Report of JPMorgan Chase & Co. Management Task Force Regarding 2012 CIO Losses, dated January 16, 2013 (cover page).
- **URL read:** http://web.archive.org/web/20131209020424id_/http://files.shareholder.com/downloads/ONE/2261602328x0x628656/4cb574a0-0bf5-4728-9582-625e4519b5ab/Task_Force_Report.pdf (Wayback copy of JPMorgan's original investor-relations PDF; the original files.shareholder.com link returns 403 and the jpmorganchase.com path tried returned 404)
- **Date read:** 2026-12-19
- **Quotes:**
  - Copy-paste (printed p.124, PDF p.127): "the model operated through a series of Excel spreadsheets, which had to be completed manually, by a process of copying and pasting data from one spreadsheet to another."
  - Sum vs average (printed p.128, PDF p.131): "Specifically, after subtracting the old rate from the new rate, the spreadsheet divided by their sum instead of their average, as the modeler had intended."
  - Effect (printed p.128, PDF p.131): "This error likely had the effect of muting volatility by a factor of two and of lowering the VaR,"
  - Caveat (printed p.129, PDF p.132): "It also remains unclear when this error was introduced in the calculation."
- **Summary:** JPMorgan's own task force found the CIO's new VaR model ran on manually copy-pasted Excel sheets and divided by a sum instead of an average, likely halving measured volatility and understating VaR.

---

## 6. Unit economics

### 6a. David Skok, "SaaS Metrics 2.0 - A Guide to Measuring and Improving what Matters", For Entrepreneurs
- **URL:** https://www.forentrepreneurs.com/saas-metrics-2/ (live page returned 403 to curl; read via WebFetch and via Wayback copy http://web.archive.org/web/20261205150623id_/https://www.forentrepreneurs.com/saas-metrics-2/)
- **Who / when:** David Skok; page metadata datePublished 2013-01-16 (page text mentions later updates).
- **Date read:** 2026-12-19
- **Quotes:**
  - CAC definition: "CAC - the Cost to Acquire a typical Customer"
  - LTV:CAC: "The best SaaS businesses have a LTV to CAC ratio that is higher than 3, sometimes as high as 7 or 8."
  - Months to recover CAC: "many of the best SaaS businesses are able to recover their CAC in 5-7 months."
  - "It shows how the profitability is anemic if the time to recover CAC extends beyond 12 months."
  - "I should stress that these are only guidelines, there are always situations where it makes sense to break them."
- **Note:** The compact phrasing "LTV > 3 x CAC" / "Months to recover CAC < 12" was not found in the page text (it is likely inside a graphic); quote the sentences above instead.
- **Summary:** Skok's widely used SaaS guide sets two rules of thumb: LTV above 3x CAC and CAC payback inside 12 months (best-in-class 5-7).

### 6b. Bill Gurley, "The Dangerous Seduction of the Lifetime Value (LTV) Formula", Above the Crowd
- **URL:** https://abovethecrowd.com/2012/09/04/the-dangerous-seduction-of-the-lifetime-value-ltv-formula/
- **Who / when:** Bill Gurley (Benchmark), dated September 4, 2012 on the page.
- **Date read:** 2026-12-19
- **Quotes:**
  - "But like any model, its proper use is entirely dependent on the assumptions used in that model."
  - "The fundamental reason that it is so amazingly dangerous and seductive is its simplicity and certainty."
  - "the variables of the LTV formula are interdependent not independent, and are an overly simplified abstraction of reality."
  - Formula note: "Avg. Cust. Lifetime, n (This is the inverse of the churn, n=1/[annual churn])"
- **Summary:** Gurley argues LTV is a useful tactical marketing tool but dangerous as strategy, because its inputs (price, churn, acquisition cost) move together and its output looks falsely certain.

---

## 7. Churn conversion (monthly vs annual)

- **Primary reputable source found (implicit, not a formula statement):** Skok, SaaS Metrics 2.0 (URL and date as 6a).
  - Quote: "At 2% monthly churn, you are losing about 22% of your revenue every year."
  - Note: 2% x 12 = 24%; 1 - 0.98^12 = 21.5%, so Skok's "about 22%" is the compounded figure, but he does not state the formula.
- **Explicit statement found:** Malek Damiri, "Monthly churn times 12 is not annual churn", HackerNoon, datePublished 2026-11-27.
  - **URL:** https://hackernoon.com/monthly-churn-times-12-is-not-annual-churn
  - **Date read:** 2026-12-19
  - Quotes: "That's 0.98 to the 12th power, or 78.5%. Annual churn is 21.5%, not 24%." ; "So: compound, don't multiply. But that's the small error."
  - Also: "the customers who churn in a typical month are not the customers you had at the start of the year." (in its simulation, compounding still overstated cohort annual churn by six points)
  - Caveat: HackerNoon is a contributor platform, not a peer-reviewed or professional-body source.
- **Tried and not usable:** Wall Street Prep churn page (HTTP 403, COULD NOT VERIFY); Stripe "Monthly churn 101" (read; does not give the conversion).
- **Summary:** No professional-body or textbook statement was read; Skok's numbers imply compounding, and a 2026 HackerNoon piece states annual = 1 - (1 - monthly)^12 explicitly and warns even that can overstate churn in a growing base.

---

## 8. Cohort analysis for subscription revenue

### 8a. Skok, SaaS Metrics 2.0 (URL/date as 6a)
- Quote: "A cohort is simply a fancy word for a group of customers."
- Quote: "we use cohort analysis to observe what happens to the group of customers that joined in a particular month."
- Summary: A cohort is the customers who joined in one month; tracking each cohort shows whether churn is front-loaded and when it stabilises.

### 8b. a16z, "16 Startup Metrics"
- **URL:** https://a16z.com/16-startup-metrics/
- **Who / when:** Jeff Jordan, Anu Hariharan, Frank Chen, and Preethi Kasireddy; posted August 21, 2015.
- **Date read:** 2026-12-19
- **Quotes:** "Retention by cohort Month 1 = 100% of installed base Latest Month = % of original installed base that are still transacting"
- Also: "Gross churn : MRR lost in a given month/MRR at the beginning of the month."
- **Summary:** a16z defines a retention curve as each cohort indexed to 100% in month 1, then the share still paying in later months.

---

## 9. Scenario vs sensitivity analysis (Corporate Finance Institute)

- **Scenario URL:** https://corporatefinanceinstitute.com/resources/financial-modeling/scenario-analysis/ (Tim Vipond, published April 6, 2020)
- **Sensitivity URL:** https://corporatefinanceinstitute.com/resources/financial-modeling/what-is-sensitivity-analysis/ (Tim Vipond, published April 7, 2020)
- **Date read:** 2026-12-19
- **Quotes:**
  - Scenario: "Scenario analysis is a process of examining and evaluating possible events or scenarios that could take place in the future and predicting the various feasible results or possible outcomes."
  - Sensitivity: "Sensitivity Analysis is a tool used in financial modeling to analyze how the different values of a set of independent variables affect a specific dependent variable"
  - Distinction: "It is important not to confuse Financial Sensitivity Analysis with Financial Scenario Analysis."
  - Scenario detail: "Scenario Analysis is usually done to analyze situations involving major economic shocks, such as a global market shift or a major change in the nature of the business."
- **Supporting (ICAEW Code, item 2, printed p.3):** "The aim of the builder should be to provide 'an engine' through which alternative scenarios and sensitivities can be passed."
- **Summary:** Sensitivity flexes one or a few drivers to see how an output moves; a scenario changes a coherent set of assumptions together to describe one possible future.

---

## 10. Ray Panko, "What We Know About Spreadsheet Errors"

- **URL read:** https://web.archive.org/web/20100127092428/http://panko.shidler.hawaii.edu/SSR/Mypapers/whatknow.htm (Wayback snapshot of 27 Jan 2010; original University of Hawaii URL no longer resolves)
- **Citation as shown on the page:** "Published in the Journal of End User Computing's Special issue on Scaling Up End User Development Volume 10, No 2. Spring 1998, pp. 15-21 Revised May 2008."
- **Date read:** 2026-12-19
- **Quotes (with caveats as written):**
  - "Since 1995, when field audits began to use good (although usually not excellent) methodologies, 88% of the 113 spreadsheets audited in 7 studies that reported the number of spreadsheets audited have contained errors"
  - Caveat immediately after: "Furthermore, several of these studies only reported major errors."
  - Lab tasks: "about 40% of all spreadsheets contained errors, and the CER was about 2%." (for the very simple "Wall task")
  - CER definition: "This is the number of errors divided by the combined number of numerical and formula cells."
- **Related earlier paper also read:** Panko, "Spreadsheet Errors: What We Know. What We Think We Can Do", EuSpRIG 2000 proceedings, https://arxiv.org/pdf/0802.3457 - "The field audits found errors in 24% of the 367 spreadsheets audited, and most older audits used audit techniques not likely to catch a majority of errors." (PDF p.2)
- **Summary:** Panko's review (1998, revised 2008) finds every study that looked found errors: 88% of 113 field-audited spreadsheets since 1995 had errors, and cell error rates run around 1-5%.

---

## Contested or inconsistent between sources

1. **Hardcoded constants.** FAST bans embedded constants but explicitly allows universal ones (24, 12, 1000). ICAEW agrees on low-risk values, but also lists "Don't hardcode constants into formulas" as a discouraged practice and warns against moving obvious fixed values into inputs. Same spirit, different line.
2. **Excel names.** FAST: "FAST 3.03-08 Do not use Excel Names" (with exceptions). ICAEW contents list "Use clear range names where appropriate." Direct disagreement.
3. **Inputs on output sheets.** ICAEW allows key inputs on dashboards "if the input is very clearly identified." FAST treats inputs as Foundation and keeps presentation separate, while admitting the "dual role of inputs" is a design choice.
4. **Vocabulary.** FAST splits sheets into Foundation / Workings / Presentation / Control; ICAEW says inputs / calculations / outputs. Map them, don't treat them as the same words.
5. **ICAEW edition.** No "2nd edition" of the Code exists in what was read; it launched late 2018 and the PDF now served is a 2024 printing. The "Second Edition" title belongs to the separate Corporate Finance Faculty guideline.
6. **FAST version.** File and cover say 02c July 2019; the site's news list shows "New version of the FAST Standard issued" dated 6 Jul 16; no text on the site names a current version. 02c is the latest file offered.
7. **LTV.** Skok treats LTV:CAC > 3 as a health guideline; Gurley (2012) warns the formula's inputs are interdependent and its certainty is false. Gurley also defines lifetime as 1/annual churn, which is very sensitive to the churn input.
8. **CAC payback.** Skok gives both "beyond 12 months" as anemic and "5-7 months" as best-in-class; quote both, not one.
9. **Churn conversion.** Multiplying monthly churn by 12 overstates annual churn; compounding is the textbook fix, but HackerNoon (2026) shows compounding can still overstate churn of a start-of-year cohort in a growing business. No professional-body source was read for this item.
10. **Panko figures differ by paper and population.** 2000 paper: 24% of 367 field-audited spreadsheets (older audits) and at least 86% in recent audits; 2008 revision: 88% of 113 since 1995; lab CER about 2%; consultants' estimates 20-40%. Popular citations of "88% of spreadsheets have errors" drop the "113 spreadsheets / major errors only" caveat. Journal name also varies: the page says "Journal of End User Computing"; other citations say "Journal of Organizational and End User Computing".
11. **EuSpRIG name.** Its own pages use "European Spreadsheet Risk Interest Group" (site footer) and "European Spreadsheet Productivity & Risks Interest Group" (About page); the brief's "Risks Interest Group" is a third variant. Pick one and cite the page.
12. **JPMorgan page numbers.** EuSpRIG says "See pages 131-132"; those are PDF page indexes. The printed page numbers are 128-129 (and 124 for the copy-paste passage).
