# Agent brief - every session page of learn-financial-modelling-with-phoebe

Internal. Never link from a page. REPO = ~/Documents/Claude_Work/github_repo/learn-financial-modelling-with-phoebe

You write CONTENT ONLY, as Python: one file per session, `REPO/materials/src/<code>.py`, defining `PAGE`.
`pagelib.py` adds all boilerplate. If your target file exists, do not overwrite it: report and stop.
Touch no other file. Never commit or push.

Build with: `cd REPO && python3 materials/build.py <code>`. It refuses to write a page that breaks a rule and says why.
Fix and rerun until it prints "wrote". Then LOOK at your figures:
`cd ~/Documents/claude_work/course-estate-audit && node shot-page.js learn-financial-modelling-with-phoebe/courses/<file>.html /private/tmp/claude-504/fmdp-<code>`
and Read `/private/tmp/claude-504/fmdp-<code>-figs.png`. Fix overlaps, arrows crossing words, empty-looking or lopsided layouts.

## Read first
1. `REPO/materials/src/a1.py` and `a4.py`: copy the PAGE shape, depth and voice exactly. Match their length.
2. `REPO/materials/pagelib.py`: figure functions (box, label, arrow, path, line, dot, bar, net, person, screen, phone, doc, bell,
   dial, socket, door, brick, stack, cells, speech, fig, table, code). `cells(...)` draws a spreadsheet grid. `code(src, note)`
   returns a short monospace block for a card: use it for spreadsheet formulas. Read the docstrings for sizes.
3. `REPO/materials/official-course-map.md`: all case numbers (sections 3 to 8), the seams (section 2), sources and the
   contested list (section 9). Quotes ONLY from `REPO/materials/sources-raw.md`, word for word, with the year. Keep quotes short.
4. `REPO/assets/model-live.js` for your session's exercise mode (open a built page to try it), and the starter workbooks
   in `REPO/starter/` (formulas are listed in `REPO/materials/sheet.py`; cite cells exactly as they are there).

## Content rules
- Use ONLY numbers from the map. New small constructed details are fine when clearly part of the Cinderwell story and
  consistent with it; say "constructed" at first use on the page (in `intro`) and in each Cinderwell story. If you need a
  number the map does not have, compute it with `materials/cinderwell.py` or `materials/sheet.py` (import them) and list it
  in your reply so it can be added to the map; never estimate. Never
  invent a statistic, study, survey or real-company fact. Quote sources only with the map's words, in double quotes.
  Where the map says contested or an opinion, show both sides.
- Three parts. Each: covers, h2, mins 5, lede, fig, 2 to 3 cards (about 2 live and 1 self-study), story. At least one story
  per page uses a verified source from section 4 that fits; the others may be constructed Cinderwell stories.
- The build-along (`demo`) is 22 minutes, four timed steps, hands-on with the learner's OWN model or the starter workbook; filled
  Cinderwell example in the prompt boxes; one `bad` example. The output is the document in the title.
- Quiz: 3 questions testing judgement, not memory; 4 plausible options of similar length; vary `a` (0-based); `why` teaches.
- Where a sibling course owns a subject, link it once with its absolute URL and do not reteach it. Link other sessions by
  file name from `pagelib.S` only where useful.
- Every session should build on the previous one's document and hand over to the next (`next`).

## Voice (strict)
Plain, warm English for a busy analyst, finance person or founder who uses spreadsheets and whose first language may not be English. Short sentences, common words. One idea per
sentence. Explain any term in the same sentence. Use the same word for the same thing. Say "the founder", "the finance analyst" (builds the model), "the marketing manager", "the operations manager",
"the board", "the investor's analyst"; never name people; use they.
Avoid: leverage, robust, seamless, unlock value, landscape, synergy, stakeholders (say who), "it's not X, it's Y" patterns,
catchy fragments, rhetorical questions in series, lists of three for rhythm, idioms.
Never: em dash or en dash (hyphen only), "this course", draw, bet, cross marks, multiplication sign (write "times" or "by"),
any real employer or client of the author, salary or career promises, "built with".

## Figures (four per page: a, b, c in parts, d in the build-along; id = code + letter, e.g. "a4a")
- Draw the MECHANISM, and at least two figures per page must be led by drawn objects (a spreadsheet grid with the right cells shaded, a formula traced by arrows between cells, a stack of monthly cohorts, a dial for a scenario switch, a person reading a sheet, a check light that is stuck on), arranged so the picture
  explains the point before the words do. Real charts where there are numbers. Do not make four rows of boxes.
- Vary the composition inside the page: e.g. one scene, one chart, one map or table, one flow.
- Canvas 880 wide, margins 30. Drawn objects carry no text: put a `label` beside or below. Nothing may overlap; no line or
  arrow may cross text. Arrows start and end 4px away from shapes. Minimum 12px between neighbouring objects.
- Pale aqua (fill="mint") marks the ONE thing the figure is about. Red only for a wrong way or a failure. `fill="pri"` gives white text.
- Text fit is enforced: the builder raises when words do not fit. Shorten words before growing boxes.
- `aria` describes the data and the point. `caption` states the takeaway in lower case.

Return only: each file path with one line of coverage, plus any contradiction you found in the map. No code in the reply.

## Extra rules here
- Cinderwell and all its numbers are constructed. The FAST Standard, the ICAEW Code, Skok, Gurley, EuSpRIG, the JPMorgan
  task force report, CFI and the other sources are real and were read 19 December 2026. Say so once on each page.
- Explain each term at first use in plain words: driver (an input someone can observe or decide), output, input cell,
  formula, hard-coded number (a number typed into a formula), timeline (the row of months), cohort (the subscribers who
  joined in one month), cancellation rate (share of subscribers who leave in a month), contribution, CAC, payback, LTV,
  scenario (several drivers moved together to describe one possible future), sensitivity (one or two drivers moved, the
  rest held still), check (a cell that compares two ways of getting the same number and says TRUE or FALSE).
- Spreadsheet formulas ARE welcome through `code(...)` inside a card: at most two per part, under 12 lines, written
  exactly as in the starter workbook (sheet.py), cell references included. Excel, Google Sheets and Numbers all read them.
- Link the starter once in the build-along: `<a href="https://github.com/phoebefu6/learn-financial-modelling-with-phoebe/tree/main/starter">the starter</a>`
  and name the workbook. There is always a way on paper.
- Exercise modes: trace (a2), cohort (a3), units (a4), scenario (a5), review (a6). `widget='    <div id="fmd-bench" data-mode="MODE"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n'`
  and `scripts=SCRIPTS` with SCRIPTS exactly as in a4.py (two script tags). a1 has no widget.
- Never give away an exercise answer before the learner has tried: put it in the prompt box labelled "after you have tried".
- Contested items (map section 9): show both sides, say who said what and when, never settle them.
- Do not retell Reinhart-Rogoff or quote Panko at length: Excel & Sheets owns them; one line and a link at most.
- Currency is pounds (£). Percentages as "6%". Write "times" or "x" in formulas, never the multiplication sign.
- "Session" wording: "session 3", never "module" or "track". Quote marks inside a Python string that is not triple-quoted: escape them.
