# STATE — outlook (the case and the site's model; resume point for the next session)

**Project:** one coherent, current statement of what we think is happening as AI takes over paid work, with a model
run that puts numbers on it, for watch.wilsoniumite.com. `README.md` is the case; this file is how it was made and
what is open.
**Set:** 2026-11-13, from a clean slate, on her instruction: the thesis and the model rethought from what `paths/`
and seven weeks of the watcher's news had shown; one current case on the site, with no record there of earlier views.
**Stated again:** 2026-12-21, on her instruction to rethink argument, measures and model after five more weeks. The
seven points stand; the present is named a boom, the model starts from it, and inflation holds while it lasts
(decisions 14–17, Log 4).
**On the measured speed:** 2026-12-22, on her word ("adopt the 50%", "all the other fixes, go ahead"): US unemployment
follows output as fast as it has on seventy years of data, so the downturn's signal comes in November 2027 and not
September; the predictions' dates are set once, from the late end of the measured range; and five statements that did
not hold up are corrected (decisions 18–23, Log 5).
**With no new response:** 2026-12-22, later that day, on her word ("make the default case without the stimulus package …
there isn't an assumed government response in the model"): the case's run adds none, and each response is read beside it.
Public spending and money paid to people are switches of their own; a dividend from the rent of land, and from AI's income,
is new; shares answer the economy in the run (decisions 24–28, Log 6). The signal's month and the predictions' dates do not
move.
**Collaboration:** as the sibling threads. Checks gate absolutely (`checks/check_outlook.py`, 32/32). She left the
case to Claude; every choice below is hers to veto with a word.
**The wall:** public data only, as everywhere in this repository.

## Why a new thread

`paths/` holds the engine (the crash model), the dated vintage and the splits tracker, and they stay there. Its case
(`paths/code/case.py`, of 25 September, restated to 28 October; out of the tree since 22 December, at the commit `d9d7c69`)
and the long-run block on calibration (c) are records now. What the evidence did to them, in short:

- **The dated calls missed.** The case had US unemployment at 4.24% in October (4.1%), the Riksbank cutting (it
  raised on 4 November), the Nasdaq 20% below its high by 8 November on the dot-com path at dot-com size (8%). Of the
  16 predictions of 8 October, 11 had moved away from their thresholds by 13 November and 2 toward.
- **The regime had the opposite sign.** The model had rates falling from the start and spending failing with wages;
  the data have inflation near 3%, central banks raising rates and long yields at twenty-year highs. The long-run
  block has no build-out phase: in it investment falls from the start.
- **The pace was set by hand.** A point of the workforce a year; the jobs data allow at most 0.22, and the trend is
  not distinguishable from zero.
- **Calibration (c) overstates site rent** (0.11 of GDP against a measured 0.03–0.05; the paper's review of
  3 November), and with it the long-run numbers the site led with.

## Design decisions (veto window)

1. **Keep the engine, replace the case.** The engine reproduces nine downturns and the dot-com bust out of sample;
   what failed was what was fed to it. Nothing in its equations or fit is changed. *Alternative:* a new model from
   scratch; it would have no such record.
2. **One input added to the engine's code**, `Shock.push`: inflation in the pipeline at the start. Without it core
   inflation falls from 3.0% to 2.1% in the first month and the Fed cuts through 2027 (3.4% by mid-2027), which is
   the call that failed. With it the Fed peaks at 4.1% in early 2027. Applied only where core inflation starts above
   target (US, euro area outside France): below target the engine's debt-deflation term would read a mild undershoot
   as heavier debt for years (France, Sweden, China). *Alternative:* a hybrid path of announced rates; needs sources
   the vintage does not hold.
3. **The pace: from the bound seen, doubling every two years, capped at a point a year.** The start is measured
   (the upper bound, so it overstates today's pace if anything); the doubling time and the cap are stated, not
   measured, and are the case's largest assumption: by 2032 the share out of work runs 5.8% to 10.1% between "as
   seen" and "doubling every year". *Alternatives on the page:* none, as seen, doubling every year.
4. **The exit share at the middle of its three bases** (0.59), not the highest (0.94, which rests on one month).
5. **The bust at half the dot-com crash's size**, on its measured path from the day of the high. Five weeks in, the
   Nasdaq's fall was about a quarter to a half of 2000's at the same day count; the watcher's own assessments had
   named the half-size bust as most likely since 7 October. Stated, not measured. *Alternatives on the page:* any
   size from none to twice, any speed, a later day.
6. **Robots not within the run.** They can do most physical tasks and are cost-competitive on very few (Anthropic,
   30 September 2026). `paths/` had them two years out. *Alternatives on the page:* from now to three years out.
7. **Policy responds to the run it is in.** Each lever starts the month after the region's own unemployment has
   risen by the rules' trigger (two points under today's rules), found per run by `global_crash.trigger_dates`. In
   `paths/` the levers started on dates fixed in the central run whatever the bust, so a run with no bust was
   stimulated and a severe one waited. In the case this puts the US response in April 2029.
8. **The regional paces at the engine's ratios to the US** (0.5 euro area and France, 0.6 Sweden, 0.8 China):
   stated in `paths/`, kept, unmeasured.
9. **The case is stated for the United States.** The engine's numbers for France and Sweden are overstated (no
   exchange rates; the debt-deflation term on a mild undershoot) and are shown on the model's page with that limit.
10. **No long-run block.** The site no longer shows fifteen-year paths of income shares; the paper's limiting
    results are stated as such.
11. **The response as switches** (her call of 13 November: policies turned on and off one by one, each with its
    level; the care presets had confused). Sixteen switches; the engine's presets are bundles of them and stay as
    places to start from. A run is named by the bundle its switches are nearest to, so one response has one name
    whichever bundle it was reached from. *Left out:* a tax on land or rents (the engine has no rents to tax).
12. **Two rules added to the engine** for it, off at their defaults: the level of benefits and how a guarantee is
    paid for. A guarantee paid for by a tax on wages leaves more out of work than no guarantee (8.7% against 8.6%):
    the tax costs the spending of those still in work. A levy on the income AI moves to owners costs none in the
    engine, because its owners are taken to spend as the average household does; that is an assumption and flatters
    the levy.
13. **Inflation as a setting, and stagflation as the named risk.** Her question: why not stagflation as in the
    1980s. The case keeps inflation fading (pay not chasing prices, a demand-led downturn, relative-price scarcity,
    anchored expectations) and states it as an assumption with what would show otherwise. The second wave is stated,
    not measured, and is put in every economy (a wave in the US and the euro area alone is milder elsewhere and
    harder on the dollar bloc: 10.7% and 13.5% out of work in the two expectation runs, against 10.2% and 12.3%).
    The engine counts no cost of inflation itself: with rates held through the wave it shows fewer out of work. That
    is a blind spot, said on the site wherever the runs are quoted.

14. **The present is a boom, and the engine now starts from it** (21 December). The run of 13 November had US
    unemployment rising from its first month (4.25% for 2026Q4); it fell to 4.1% and 4.0%, with output up 2.6% on a
    year on 0.2% more hours, core inflation rising to 3.26% and the Fed raising twice. The engine starts every economy
    at rest and has no build-out phase, so it could not have this. Input added, through `Shock.demand`, which the
    engine already had: US demand above the start by the level that puts the run's unemployment at the latest reading
    (0.45% of GDP, `fit_boom`; kept as a constant, refitted by check I7), fading with a half-life of a year (stated;
    half a year or two years move the Sahm month by a month at most). *Not fitted to:* the Fed's rate (the run then
    has 4.24% at the end of 2026 against 4.14% as set: check I8) or inflation. *Alternatives weighed:* a higher
    neutral rate at the market's pricing (the ten-year real yield less the term premium, about 1.9%, against HLW's
    1.0%): it lifts the Fed's path and leaves unemployment's untouched, because the fitted rate channel is weak
    (a_r 0.03); a refreshed vintage: needs the December data (Next 5). *Limit:* part of the fall in unemployment is a
    workforce that is not growing, which the engine reads as demand.
15. **Inflation holds while the boom lasts** (21 December). The case's central option is now `holds`: the excess
    where it was last measured (US core 3.26% in October 2026, SINCE), to the end of 2027 (stated), then fading at
    the measured half-life. `fades` (from now), `stays` and `wave` (on the case's path) are the alternatives. The
    Fed's high in the run is 4.65% in 2027Q3; its own median for the end of 2027 was 4.6% in December.
16. **The rises are counted from the latest reading.** Unemployment is stated from 4.0% in November 2026: a point by
    the end of 2027 (5.0%), two by early 2029 (6.0%). The Sahm rule moves from July to September 2027.
17. **The dated claims about markets are two, and the case says so.** The Nasdaq on the dot-com path at half size
    (on day 70 it was 16.3% below its high against 16.4% on the path), and the order of a retreat from the
    build-out's financing. Three restatements in three months each followed a market move; the README now says what
    a move does and does not test. (→ Decision 23 for the match on day 70.)

18. **US unemployment follows output at the speed measured** (22 December; paths decision 97, where the measurement and
    the alternatives are). It was 0.9 of the distance a quarter, never measured; it is 0.5. The case then has the Sahm
    rule in November 2027 [September], 4.6% unemployed at the end of 2027 [5.0], a first high of 6.1% in 2029Q2 [6.0,
    2029Q1] and 8.3% out of work in mid-2032 [8.8]. The boom is refitted with it, 0.77% of GDP [0.45]: the slower
    unemployment answers, the more demand it takes to hold it at 4.0%. *What is firm and what is not:* across the
    measured range (0.41–0.58) the signal moves from October to December 2027 and the high stays at 6.1–6.2% (check
    R11), so the size of the downturn is stated more firmly than its month.
19. **The predictions' dates are set once** (22 December). The dates that follow the run's signal month are counted from
    the slow end of that range, December 2027, by the lags already measured, and later runs of the model do not move
    them. The case's own month stays on the site as what the run does. *Reason:* the dates had been set on 13 November
    and again on 21 December and would have moved a third time; a date that moves with every fit is never scored, and
    each fit has moved it later or earlier for reasons that say nothing about the claim. *Alternative:* the case's own
    month (then any refit reopens ten dates); a new prediction beside the old one (two views on the site).
20. **Policies are compared on the average from 2028 to mid-2032** (22 December; `AVERAGE`). On one date the order turns
    on whether a stimulus is still running: in mid-2032 the guarantee looked better than today's rules (8.0% against
    8.8%) because the two-year stimulus had just ended, while it had left more out of work in every year from 2029 to
    2031. In the engine a guarantee takes the stimulus's place (`response`): a smaller push that does not run out. On
    the average it leaves 6.8–6.9% out of work against 6.1% in the case and 7.6% with no response, and by mid-2032 it is
    level with the case (check L7). The level in mid-2032 is still stated for the case and for the paces.
21. **The case itself has inflation and unemployment high together for some months** (22 December). Core inflation is
    above 3% to January 2028 in the run and unemployment rises from mid-2027, so "core still above 3% at the end of 2028
    while unemployment rises" was a late test of the claim that the two do not last together, and the text said nothing
    of the months in which they do. Stated now, and the test brought forward to mid-2028, where the run has 2.8%.
22. **"Boom" names the investment and share prices, not output** (22 December). Business output grew 2.6% in the year to
    2026Q3 against a median year of 3.0% since 1990 (37% of quarters were slower), and the workforce has not grown since
    January, which holds hours down whatever firms do. The boom input is read as the spending that the build-out and
    high share prices bring. That is a reading: net of imported computers, US investment in computing, software and power
    is 0.4 points of GDP below its 2015–22 trend, so most of it would have to be spending out of share wealth and on
    data-centre buildings, which that measure leaves out. It is fitted to two months of one survey; the Federal
    Reserve's rate is no evidence for it, since the run without the boom has 4.17% at the end of 2026 and the run with it
    4.29%, against 4.14% as set (check I8 restated as no test).
23. **The Nasdaq's path is a claim about size and pace** (22 December). That it stood within a tenth of a point of the
    path on day 70 was chance: over the 53 trading days to 18 December the two were typically 3.2 points apart and at
    most 8.7, within a point on 16 of them, and on 18 December it was 9.8% below its high against 16.7% on the path. The
    README states the whole record in place of the one day.

24. **The case adds no new response from governments** (22 December; her call). Benefits pay out as they do, central banks
    follow the rule, the state stands behind banks, care hires at its pace; no stimulus, no cuts, no new tariffs. It had a
    two-year stimulus from a rise of two points. The case then reads 5.8% unemployed at the end of 2028 and 7.5% at the end
    of 2029, 10.5% out of work in mid-2032 and 8.0% on average from 2028, a deep recession; with the stimulus 5.8% on
    average. Nothing before the end of 2028 moves, so neither do the signal's month and the predictions' dates.
    *Said wherever the run's later years are quoted:* it is a starting point and not a forecast that nothing will be done;
    a stimulus is likely, and is the first response shown beside it. *Alternative:* the likely response in the case, as
    before.
25. **Two switches for a response, one trigger, and three controls gone** (22 December; hers in substance: a dividend from
    rent, "money into the economy at the right rate"; the form Claude's). `spending`: none, a stimulus, spending sized each
    quarter to the shortfall (`fill`), cuts. `income`: none, a guarantee, a dividend (paths decision 101). They add up,
    which the one `response` switch could not do. Both start from a rise of one and a half points (US stimulus bills
    came at about half a point in 2001 and 2008 and nearly four in 2009). *Gone:* prices as a switch of their own (inert at the fitted
    slopes; now part of expectations "loose"), the build-out's pace (who can move into care binds first), the levy's rate (inert).
26. **The levy is left as it is, and said to be about who pays.** She asked why it hardly moves the model. It works and is
    inert on jobs by construction: it takes from people who would have spent a twentieth of it, and what it replaces,
    borrowing, costs the United States almost nothing in the engine. It moves public debt (2.2% of GDP by mid-2032 against
    4.6% for the same guarantee borrowed), which no reading showed; `us_public_debt_added` is one now. Decision 12's
    comparison (a guarantee paid for by a wage tax worse than none) does not hold on this case: 7.4% on average against
    8.0% with none.
27. **The bust given to the run is the boom's own unwinding, and shares answer the economy from there** (22 December; paths
    decision 99). Half of the 37% that the dot-com boom's unwinding took from US households' shares, so 19%; the run's own
    economy takes them to 29% at the lowest, 19% with a stimulus, which holds them up. *Limit:* AI's gains to owners are
    taken as already in today's prices.
28. **What would move the start is stated beside the case and not put into it** (22 December; paths decision 102;
    `rates_that_act_late`). Were rates to act a year or more late at the size measured on 1965–2019, the boom refitted with
    it, the Sahm rule would trigger in January (six quarters late) or March 2028 (four) and 7.4% or 7.2% be out of work on
    average, against November 2027 and 8.0%: the cuts of 2024–25 would still be at work. The lag is not settled and the
    effect cannot be told from zero on 1985–2007 outside the crashes. The predictions' dates are counted from December 2027
    (decision 19) and stay: a signal that has not come by their dates counts against the case whatever the reason.

## Where things stand

- `code/outlook.py`: the inputs (`seen`, `us_pace`, `push_paths`, `delay_of`), a run by its settings (`run`), its
  readings and paths, the runs around the case (`AROUND`), `results/outlook.json`.
- `code/outlook.py` also holds the response's switches and bundles (`SWITCHES`, `TODAY`, `BUNDLES`, `PRESET_OF`, `settle`,
  `nearest`, `rules_of`), inflation's options (`INFLATIONS`, `WAVE`, `push_paths`), one switch at a time on the case
  (`ONE_SWITCH`, the results' "switches"), and the case with rates that act late (`rates_that_act_late`).
- `checks/check_outlook.py`: 32/32. E1–E3 the engine and its inputs; I1–I8 the inputs (I5 no response in the case, and when
  an added one starts; I6 inflation's options; I7 the boom against the unemployment measured since the start; I8 the Fed's
  rate, which nothing was fitted to and which does not tell a run with the boom from one without); R1–R12 the results (R8
  the engine's upward drift with no shock at all; R10 inflation that does not fade; R11 the timing across the measured range
  of how fast unemployment follows output; R12 rates that act late); L1–L9 the switches (L1 the engine's presets rule for
  rule; L4 how a guarantee is paid for; L5 the benefits' level; L7 a stimulus, a guarantee and both; L8 spending sized to the
  shortfall and the jobs it cannot reach; L9 the dividend, and what shares do).
- `paths/code/global_crash.py`: `Shock.push`, `Rules.support_level`, `Rules.guarantee_finance` (with `support_rate`,
  `source_room`), `US_SPEED`, and since the evening of 22 December `Common.rebuild`, `SHARE_ANSWER`, `Rules.income`
  (paths decisions 98–101). `paths/checks/check_global_crash.py` 95/95.
- The case's run (22 December): US unemployment 4.01% in 2026Q4, 4.58% in 2027Q4, 5.81% in 2028Q4, 7.50% in 2029Q4,
  8.00% in 2030Q4, 9.02% in 2032Q2; out of work 10.54% in 2032Q2, rising, and 8.01% on average from 2028; the Fed's rate
  4.13% in 2026Q4, a high of 4.80% in 2027Q3, 3.69% in 2028Q4, 0.83% in 2030Q4, zero by 2032; core inflation 3.11% in
  2027Q4, 2.52% in 2028Q4, 1.37% in 2032Q2; the Sahm rule in November 2027; the four economies' output −2.0% in 2028Q4,
  −3.7% in 2029Q4 and −5.4% in the run's last month; US households' shares 29% down at the lowest. With a stimulus: a high of
  5.69% in 2028Q4, 4.37% in 2030Q4, 7.67% in 2032Q2; 5.79% and 8.80% out of work. (As first stated on 22 December, with a
  stimulus from two points and the engine before decisions 98–101: 4.57% in 2027Q4, a high of 6.11% in 2029Q2, 7.11%; 6.13%
  and 8.29% out of work. 21 December: 5.03% in 2027Q4, 5.98% in 2029Q1, 7.64%; 8.78%. 13 November: 5.23%, 6.2%, 7.42%;
  8.56%.) A run's outcome in a word is read as the site's page reads it, on the run's months.
- **The first quarter, scored so far** (the run of 13 November against the data to 21 December): unemployment 4.25%
  for 2026Q4 against 4.1% and 4.0% in October and November (missed, and in the wrong direction); the Fed's rate 4.02%
  on the quarter's average against about 3.9% (close), but its high of 4.13% in 2027Q1 was reached in December 2026
  with more signalled (missed); core inflation fading from 3.0% against 3.26% and rising (missed); the Nasdaq
  about its path (held in size, not by the day: decision 23). Labour's share fell 2.0 points in a year, twice the pace
  the prediction on it assumed.
- The watcher and the site (`wilsoniumite/watch`) are on the case as stated on 22 December with no new response: the export
  carries the switches, the split of the bust, the dividend and the debt a response adds, and the page's engine is held to
  the Python. Six of the sixteen predictions stand as set on 13 November; the ten whose dates follow the signal were set on
  22 December and stay (decision 19; `docs/predictions-2026-12-22.md` there). The site builds from `main` of both
  repositories; this one is merged first.

## Next

1. **When interest rates act** (decision 28). The one open question found that would move the downturn's start: a measured
   lag, on more countries or on the Fed's own surprises and not on US recessions alone, would settle whether the engine
   should carry it.
2. **A measured doubling time for the pace.** Candidates: the share of firms using AI in production (Census BTOS),
   announced job cuts attributed to AI, entrants' hiring. Until then it is the case's largest stated assumption.
3. **The build-out as a model block:** investment demand, external funding and the long-term real rate, so that
   point 4 is computed and not only observed. The engine has no long rate.
4. **A floating exchange rate** for Sweden and the euro area, and the debt-deflation term on unexpected rather than
   below-target inflation: the two reasons the engine's European numbers are overstated. Both change the fit.
5. **Refresh the vintage** after the December data (the start at 2026Q4), which makes the boom's fit to two months
   of unemployment unnecessary or re-measures it on a quarter, and score 2026Q4 in full (the run of 22 December:
   unemployment 4.01%, the Fed's rate 4.13% on the quarter's average). It does not move the predictions' dates
   (decision 19). It needs FRED's API key: FRED closed its
   keyless download to scripts in December 2026 (the watcher's `README.md`).
6. **A cost of inflation in the engine** (real incomes, or a credibility term), so that holding rates through a wave
   is not free.
7. **A workforce that is not growing.** US unemployment fell half a point in a year in which payrolls grew 0.5%. The
   engine has no labour supply: its unemployment is slack against a fixed workforce. Until it has one, the site
   reads employment, hours and hiring beside the unemployment rate, and the boom input carries the difference.
8. **What a tax on rent does to the price of land,** and through mortgages to the banks: the dividend leaves it out, and it
   is the largest thing it leaves out.

## Log

1. **2026-11-13 — the case set.** Her instruction (paraphrased): rewrite the thesis and the model from a clean
   slate; she has no fixed picture of the case and leaves it to Claude; one coherent current prediction on the site,
   without notes on what changed. Read first: `paths/STATE.md` and its record of the misses (Logs 40–44), the paper as
   polished 2–4 November and its review's finding on calibration (c), and the watcher's log of 24 September to
   13 November (327 flagged items, 13 assessments, the 16 predictions' readings). Built: `Shock.push`, this thread,
   the case's run and the runs around it. Decisions 1–10 above.
2. **2026-11-13 — the watcher and the site moved to the case.** In `wilsoniumite/watch`: the model export and the
   page's JavaScript engine on this module (`Shock.push`, the pace's paths, levers dated per run); the register's
   points and sixteen new predictions (US unemployment's signal by September 2027 from this run; the Nasdaq 20%
   below its high by 30 June 2027 on 2000's daily path at half size; the other downturn signals by their longest
   lag behind the unemployment signal in past downturns); the judge's charter and lens; every page of the site.
   Here: the run's outcome word read on months, as the page reads it (the case sits on the line: the four
   economies' output is 3.99% below capacity on the last quarter's average, 4.1% in the last month), and R7
   restated to what is found.
3. **2026-11-13 — the response as switches, inflation as a setting.** Her question: why the case expects no
   stagflation as in the 1980s; and her request: policies such as taxes, benefits and tariffs turned on and off one
   by one, each with its level, in place of the care presets. Answered with runs (decision 13) and built (decisions
   11–12): the two engine rules, the switches and bundles, `nearest`, inflation's three options, `ONE_SWITCH`, checks
   L1–L6, I6, R10. In `wilsoniumite/watch` the model page sets each policy on its own and the page's engine is held
   to the Python on every switch; "If inflation does not fade" is a section of the site's view. Found on the way:
   the engine divided by zero where benefits replace every wage in full (fixed to its limit; unreachable from the
   page's range, 1.5 times today's, at which France and Sweden replace 97.5%).
4. **2026-12-21 — the case stated again: the boom.** Her instruction (paraphrased): the market has moved again and
   some data draws are failing; rethink the argument, the measures, the model and the site. Read first: the run of
   13 November against the data since (above, "The first quarter"), the watcher's log of 13 November to 21 December
   (189 flagged items, 9 assessments), and the Nasdaq against the path the case gave it. Found: the points held and
   the market's moves were on the case's path; what missed was the start (a boom, not rest), inflation (rising, not
   fading) and the Fed's path with them. Built: the boom (`BOOM`, `boom_paths`, `fit_boom`), `SINCE`, inflation's
   `holds`, checks I7, I8 and the restated E2, R2, R3, R7, I6, R10; `results/outlook.json`; this file and the README.
   In `wilsoniumite/watch`: the export and the page's engine with the boom; the pages, the lens and the charter on
   the restated points 2 and 4 and the boom's name for the present; two charts (output against hours; inflation with
   the Fed's rate); five predictions set again; FRED through its API with a key, and fetchers that stop at a closed
   door. Decisions 14–17.
5. **2026-12-22 — the speed measured, the dates set once, and five statements corrected.** Her words: "adopt the 50%, but
   no exception, we want one view", "all the other fixes, go ahead"; the review they answer was Claude's, of the case as
   merged on 21 December. In `paths/`: how fast US unemployment follows output, measured, and the fit made again on it
   (its decision 97, Log 55). Here: the boom refitted (0.77% of GDP), the run and everything around it made again,
   `AVERAGE`, `sahm_month`, `largest_rise` and `how_fast_unemployment_follows_output` in the results, checks R11 and L7
   new, E2, I8, R2, R3 and L3 restated; the README on the new numbers. Corrected: the income guarantee (decision 20),
   inflation beside rising unemployment (21), what "boom" names and what it rests on (22), the Nasdaq on day 70 (23), and
   runs compared on unemployment at the end of 2028, a single date on which the assessment's worst case read better than
   its likely one, because its stimulus had come sooner (20: compared on the average now). In `wilsoniumite/watch`: ten
   predictions' dates counted from December 2027, set once (19); the export's texts, the claims the build holds the
   pages to, the pages, the lens and the charter. Decisions 18–23.
6. **2026-12-22 — no new response in the case, and every control looked at.** Her words: "make the default case without the
   stimulus package"; "check like the levy on the AI tax profit thing? Because it doesn't seem to move the model much"; "a
   land value tax that funds … a UBI that scales with the return on land"; shares "a bit more endogenous"; "take a zoomed out
   view of the current model and all the different options". In `paths/`: the engine's audit, four changes to it, the fit
   made again and one channel found and left out (its decisions 98–102, Log 56). Here: the case with no response; `spending`
   and `income` as two switches; `fill` and `dividend`; three inert controls out; the boom refitted (0.69% of GDP); public
   debt, shares and the dividend among the readings; `rates_that_act_late`; checks I5, R2–R4, R7–R9, R11, L1–L4 and L7
   restated, R12, L8 and L9 new; the README on the new numbers, with the responses in a table. Decisions 24–28.
