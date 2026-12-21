# STATE — outlook (the case and the site's model; resume point for the next session)

**Project:** one coherent, current statement of what we think is happening as AI takes over paid work, with a model
run that puts numbers on it, for watch.wilsoniumite.com. `README.md` is the case; this file is how it was made and
what is open.
**Set:** 2026-11-13, from a clean slate, on her instruction: the thesis and the model rethought from what `paths/`
and seven weeks of the watcher's news had shown; one current case on the site, with no record there of earlier views.
**Stated again:** 2026-12-21, on her instruction to rethink argument, measures and model after five more weeks. The
seven points stand; the present is named a boom, the model starts from it, and inflation holds while it lasts
(decisions 14–17, Log 4).
**Collaboration:** as the sibling threads. Checks gate absolutely (`checks/check_outlook.py`, 27/27). She left the
case to Claude; every choice below is hers to veto with a word.
**The wall:** public data only, as everywhere in this repository.

## Why a new thread

`paths/` holds the engine (the crash model), the dated vintage and the splits tracker, and they stay there. Its case
(`paths/code/case.py`, of 25 September, restated to 28 October) and the long-run block on calibration (c) are records
now. What the evidence did to them, in short:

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
    a move does and does not test.

## Where things stand

- `code/outlook.py`: the inputs (`seen`, `us_pace`, `push_paths`, `delay_of`), a run by its settings (`run`), its
  readings and paths, the runs around the case (`AROUND`), `results/outlook.json`.
- `code/outlook.py` also holds the response's switches and bundles (`SWITCHES`, `TODAY`, `BUNDLES`, `settle`,
  `nearest`, `rules_of`), inflation's options (`INFLATIONS`, `WAVE`, `push_paths`), and one switch at a time on the
  case (`ONE_SWITCH`, the results' "switches").
- `checks/check_outlook.py`: 27/27. E1–E3 the engine and its inputs; I1–I8 the inputs (I6 inflation's options, I7
  the boom against the unemployment measured since the start, I8 the Fed's rate, which nothing was fitted to);
  R1–R10 the results (R8 records the engine's upward drift with no shock at all; R10 the runs with inflation that
  does not fade); L1–L6 the switches (L1 each preset is a bundle rule for rule; L4 how a guarantee is paid for; L5
  the benefits' level, and the weights' limit where the whole wage is replaced).
- `paths/code/global_crash.py`: `Shock.push`, `Rules.support_level`, `Rules.guarantee_finance` (with `support_rate`,
  `source_room`), and `wave_weights` given its limit where support replaces every wage in full (it divided by zero
  there; found by the site's export on 13 November). `paths/checks/check_global_crash.py` 85/85 after each.
- The case's run (21 December): US unemployment 4.02% in 2026Q4, 5.03% in 2027Q4, a first high of 5.98% in 2029Q1,
  4.87% in 2030Q3, 7.64% in 2032Q2; out of work 8.78% in 2032Q2, rising; the Fed's rate 4.10% in 2026Q4, a high of
  4.65% in 2027Q3, 3.59% in 2028Q4, 1.74% in 2032Q2; the Sahm rule in September 2027; the four economies' output
  −2.08% at worst in the downturn (2029Q1) and −4.3% in the run's last month. (13 November: 5.23%, 6.2%, 4.74%,
  7.42%; 8.56%; 4.13% in 2027Q1, 2.68%, 1.75%; July 2027; −2.33%, −4.1%.) A run's outcome in a word is read as the site's page reads it, on the run's months: the
  downturn is a recession, the run as a whole a deep one (it ends at its worst).
- **The first quarter, scored so far** (the run of 13 November against the data to 21 December): unemployment 4.25%
  for 2026Q4 against 4.1% and 4.0% in October and November (missed, and in the wrong direction); the Fed's rate 4.02%
  on the quarter's average against about 3.9% (close), but its high of 4.13% in 2027Q1 was reached in December 2026
  with more signalled (missed); core inflation fading from 3.0% against 3.26% and rising (missed); the Nasdaq on its
  path (held: 16.3% below its high on day 70 against 16.4%). Labour's share fell 2.0 points in a year, twice the pace
  the prediction on it assumed.
- The watcher and the site (`wilsoniumite/watch`, branch `claude/data-draws-and-rethink` until merged; this
  repository's branch is `claude/outlook-2026-12-21`) are on the case as stated on 21 December: the export carries
  the boom (`engine.json` "boom") and inflation's four options, and the page's engine is held to the Python on 225
  runs. Eleven of the sixteen predictions stand as set on 13 November; five whose dates follow the run's signal
  month were set again (`docs/predictions-2026-12-21.md` there).
- As first built (13 November; `claude/eloquent-gates-emehst`, merged), the watcher and the site were put on this
  case: the export and the page's engine with the pace, inflation's options, the response's switches and per-run
  levers (checked against the Python on 224 runs, to 1e-9, and on 6,505 namings of a run); the seven points; sixteen
  predictions derived from the run
  (`docs/predictions-2026-11-13.md` there); the charter and the lens. The site builds from `main` of both
  repositories, so both branches are merged together.

## Next

1. **Merge and go live**: this branch and the watcher's into their `main`s (the watcher's `deploy/hal/README.md`
   has the steps and the log lines to expect). The first sweep after it writes the first assessment of this case.
2. **A measured doubling time for the pace.** Candidates: the share of firms using AI in production (Census BTOS),
   announced job cuts attributed to AI, entrants' hiring. Until then it is the case's largest stated assumption.
3. **The build-out as a model block:** investment demand, external funding and the long-term real rate, so that
   point 4 is computed and not only observed. The engine has no long rate.
4. **A floating exchange rate** for Sweden and the euro area, and the debt-deflation term on unexpected rather than
   below-target inflation: the two reasons the engine's European numbers are overstated. Both change the fit.
5. **Refresh the vintage** after the December data (the start at 2026Q4), which makes the boom's fit to two months
   of unemployment unnecessary or re-measures it on a quarter, and score 2026Q4 in full (the run of 21 December:
   unemployment 4.02%, the Fed's rate 4.10% on the quarter's average). It needs FRED's API key: FRED closed its
   keyless download to scripts in December 2026 (the watcher's `README.md`).
7. **A workforce that is not growing.** US unemployment fell half a point in a year in which payrolls grew 0.5%. The
   engine has no labour supply: its unemployment is slack against a fixed workforce. Until it has one, the site
   reads employment, hours and hiring beside the unemployment rate, and the boom input carries the difference.
6. **A cost of inflation in the engine** (real incomes, or a credibility term), so that holding rates through a wave
   is not free; and **a tax on land or rents** as a source of finance, once the engine carries rents (item 3).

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
