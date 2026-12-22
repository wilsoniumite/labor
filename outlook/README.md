# outlook — the case, and the model behind watch.wilsoniumite.com

What we think is happening as AI takes over paid work, stated so that data can confirm or contradict it, with one run
of a model that puts numbers on it. Set on **13 November 2026** from a clean slate, and stated here on the data to
**22 December 2026**. `STATE.md` is the session entry point; this file is the case itself.

## The case in one paragraph

AI is making machine work cheap and everything it cannot produce dear. The race to build it has set off a boom in
investment and share prices. Output is growing at an ordinary pace, on hardly any more work: firms grow without hiring,
pay's share of income is falling by about two points a year, and the building has made capital, power and sites scarce,
kept inflation above three per cent and has central banks raising rates. The boom ends in a downturn about the size of
2001's, beginning in 2027, as lenders retreat from the build-out's weaker borrowers. The downturn is when the loss
of jobs shows, because the office jobs cut in it are not all refilled. After it, AI's pace picks up, and how far the
damage goes is decided by the public response.

## The seven points

Each is a claim the evidence can move. The numbers are the case's run (`results/outlook.json`); "counts against" is
what would make us drop the point.

**Now: the boom (2026–27)**

1. **AI can already do much office work, and its price is falling.** Measured capability on whole tasks keeps rising
   and the price of a given capability keeps falling. *Counts against:* a year without progress on benchmarks of whole
   tasks, or prices per task that stop falling.
2. **Firms grow without hiring. The loss of jobs is small and growing.** Over the year to the third quarter of 2026 US
   business output grew 2.6% on 0.2% more hours, and payrolls grew 0.5% in the year to November. Neither is unusual by
   itself: output has grown 3.0% in the median year since 1990, and the workforce has not grown since January, which
   holds hours down whatever firms do. On the US jobs data since the employment peak of September 2024, AI's net
   displacement is at most 0.23 points of the workforce a year (the trend itself is not distinguishable from zero).
   The case has it double every two years: 0.3 points a year by late 2027, 0.5 by late 2028, 0.9 by late 2030. People
   entering office work are hit first. *Counts against:* hours and jobs growing in step with output again, office jobs
   growing in line with other jobs, graduates' unemployment falling back against others'.
3. **Income is moving from pay to owners.** Labour's share of US business output fell 2.0 points over the year to the
   third quarter of 2026 and is the lowest since 1947, while output per hour grows faster than pay. It moves through
   pay first and through jobs later. *Counts against:* the share recovering outside a recession.
4. **The build-out makes money dear and keeps prices rising.** It costs more than its builders earn and is financed
   at long-term interest rates that are the highest in two decades, while grid connections, sites and permits ration
   what can be built. Core inflation was 3.3% over the year to October 2026 and rising, and the Federal Reserve
   raised its rate in December. In the run inflation stays where it is to the end of 2027 and the Federal Reserve
   raises its rate to 4.8% by the third quarter of 2027. *Counts against:* core inflation back near 2% during 2027
   with no rise in unemployment, long-term real interest rates falling back while the build-out speeds up, or its
   weaker borrowers funding themselves freely again.

**Next: the downturn (2027–29)**

5. **The boom ends as lenders retreat from AI's weaker borrowers: a downturn about the size of 2001's.** Share prices
   lose half as much as in the dot-com crash, on that crash's path from their high of 6 October 2026 (US households'
   shares 22% down at the bottom). US unemployment rises from 4.0% in November 2026 to 4.6% by the end of 2027 and
   6.1% in the spring of 2029; the Sahm rule triggers in November 2027; the four economies' output is 2.3% below
   capacity at worst. The Federal Reserve cuts from the end of 2027, to 3.8% by the end of 2028. The size is firmer than
   the timing: across the range measured for how fast US unemployment follows output, the Sahm rule triggers between
   October and December 2027 and the high stays between 6.1% and 6.2% (check R11). *Counts against:* no rise in
   unemployment by the end of 2027, or a fall in shares and credit that reverses with the build-out funded from its
   builders' own cash.
6. **The jobs cut in it do not all come back.** Firms automate part of what they cut. In the run the response
   arrives late (from May 2029 in the United States, once unemployment has risen two points) and brings
   unemployment back to 5.1% by late 2030, but the share of people out of work never returns to where it started.
   *Counts against:* office employment back at its level before the downturn within two years of its low.

**Later: cheap machine work (2029–32)**

7. **After it, AI's pace picks up, and the response decides how far it goes.** In the run the share of the US
   workforce out of work is 8.3% by mid-2032 and still rising (7.1% unemployed, 1.2% out of the workforce), and the
   Federal Reserve's rate is 2%. If the pace stayed as slow as it has been: 5.5%. If it doubled every year: 9.9%. With
   spending cuts, tariffs and no bank rescues: 16.4%, with output 15% below capacity; with a dot-com-sized bust as
   well, 19.5% and 19% below, close to a depression. Policies are compared on the average from 2028 to mid-2032, since
   on one date the ranking turns on whether a two-year stimulus is still running: 6.1% out of work in the run, 7.6%
   with no response, 11.0% with cuts and tariffs, 5.7% with more care jobs. An income guarantee in the stimulus's place
   leaves 6.8%, more than the stimulus and fewer than doing nothing: it supports spending less at first and does not run
   out, so by mid-2032 the two are level (check L7). *Counts against:* a pace still at today's bound in 2029.

## Markets, and what the case says of them

The case makes two dated claims about market prices and no others: share prices on the dot-com crash's own path at
half its size (the Nasdaq 20% below its high by June 2027), and the order in which a retreat from the build-out's
financing would travel (the watcher's capital chain). The path is a claim about size and pace, not about days. Over the
53 trading days to 18 December 2026 the Nasdaq was typically three points away from it and at most nine, and it ended
9.8% below its high against 16.7% on the path, which is 10–12% below from January to early April 2027. A rally or a
sell-off of a few weeks is a reading against that path. It does not restate the case.

## What the case does not claim

- **A date for the long run.** The paper's limiting results (wages pinned by replacement cost, rents taking the
  income) are where the mechanism points, not a path with years on it. Calibration (c) of `paths/`, which put years
  on it, overstates site rent by a factor of two to four (`pinning/STATE.md`, 3 November 2026) and is not used here.
- **Numbers for Europe.** The engine has no exchange rates and reads any shortfall of prices from their targeted
  path as heavier debt, so it overstates the damage where inflation runs a little under target (France, Sweden). The
  run's numbers for them are on the model's page with that limit; the case is stated for the United States.
- **That the engine returns to where it started.** With no bust and no AI job losses US unemployment still drifts
  from 4.2% to 4.9% by 2032 (check R8): a small early gap is never fully closed. Readings far out lean on the
  assumed pace and on this.
- **A return of the 1970s.** The case has inflation and unemployment high together for a few months only: core
  inflation stays above 3% to January 2028 while unemployment rises from mid-2027, and it fades from there, to 2.8% by
  mid-2028 and 2.5% by the end of that year. It holds that inflation fades because pay is not chasing prices (labour's
  share is falling), the downturn comes from lost spending, scarce power and sites move some prices against others,
  and expected inflation has stayed near target. It is an assumption, and the main way the damage could go further
  than the case has it. If core inflation faded from now, 7.9% of the US workforce is out of work by mid-2032 (the
  case: 8.3%); if it never faded, 8.7%. With a second wave of three points through 2028 the Federal Reserve's rate
  reaches 7.8% and 9.9% are out of work; with expectations half following inflation, 11.4% and 10.8%; with
  expectations following it as in the 1970s, 22% and 13.8% (check R10). *What would show it:* core inflation still
  above 3% in mid-2028 while unemployment rises; inflation expected five to ten years ahead leaving 1.5–3%; real pay
  per hour outgrowing output per hour. The engine counts no harm from inflation itself, only from the policy rate's
  answer to it: these runs price the fight against a second wave, not the cost of letting one run (with rates held
  through the same wave the engine shows fewer out of work, which is its blind spot, not a finding).

## The model

`code/outlook.py` runs the crash engine of `paths/code/global_crash.py` — five economies by month, fitted on nine
past downturns and checked on the dot-com bust it was not fitted on — unchanged, and adds only inputs, each measured
or stated:

| input | value | from |
|---|---|---|
| the start | the economies in September 2026 | the dated vintage, `paths/cache/start` |
| how fast US unemployment follows output | half of the distance each quarter | measured on 1949–2019 (`paths/results/us_speed.json`: 0.49, 90% range 0.41–0.58; paths decision 97) |
| the boom | US demand 0.77% of GDP above the engine's start, fading by half each year. Read as the spending the build-out and high share prices bring; net of imported computers, US investment in computing, software and power is 0.4 points of GDP below its 2015–22 trend, so most of it would have to be spending out of share wealth and on data-centre buildings, which that measure leaves out | fitted: the level at which the run's US unemployment is the 4.0% measured in November 2026 (it then reads 4.08% in October against 4.1%); the half-life is stated |
| inflation above target | stays where it was last measured (US core 3.26% in October 2026) to the end of 2027, then fades with a half-life of 1.8 years (US), 1.0 (euro area) | each region's own core inflation, peak to low, on the vintage; how long it holds is stated |
| the pace now | 0.230 points of the US workforce a year | `paths/results/pace.json`: the trend since the 2024 employment peak plus two standard errors |
| how it grows | doubles every two years, up to a point a year | stated |
| who leaves the workforce | 59% of the displaced (US) | the middle of the three bases it is measured from |
| the bust | half the dot-com bust, on its measured path, from 6 October 2026 | stated size; measured path and date |
| robots | not within the run | stated |
| policy | today's rules; each lever starts once unemployment there has risen by its trigger in the run | the engine's rules |

The boom uses an input the engine already had (`Shock.demand`, an exogenous level of demand). Without it the run has
unemployment at 4.22% in November 2026 and rising (check I7). It rests on two months of one survey and nothing else: the
Federal Reserve's rate, which nothing was fitted to, is 4.29% in the run at the end of 2026 and 4.17% without the boom,
against the 4.14% it stood at after the rise of 9 December, so the rate is no evidence for it (check I8).

Three additions to the engine's code, each off at its default (check E1 and the engine's own 86 checks: without
them the engine is the stored one, bit for bit): `Shock.push`, an inflation input; `Rules.support_level`, the level
of unemployment benefits against today's; `Rules.guarantee_finance`, how an income guarantee is paid for (borrowing,
a tax on wages or a levy on the income AI moves to owners: the sources a care build-out already had, shared with it).

### The response, policy by policy

A run's response is set switch by switch (`SWITCHES`, `TODAY`); the engine's presets are bundles of them (`BUNDLES`,
reproduced rule for rule: check L1), and a run is named by the bundle its switches are nearest to (`nearest`), so one
response has one name. A switch that does nothing in a run (a guarantee's share without a guarantee) is put back to
today's (`settle`).

| switch | options or range | today |
|---|---|---|
| `rates` | `rule` (Taylor), `hold` (where they stood at the start), `gold` (no reflation) | rule |
| `expect` | `anchored` (0.9 on the target), `slipping` (0.6), `loose` (0.2, the 1930s' and the 1970s') | anchored |
| `prices` | `sticky`, `free` (1929–33's slope) | sticky |
| `insured`, `rescues` | `on`, `off` | on |
| `benefits` | 0–1.5 times today's replacement rate | 1 |
| `response` | `none`, `stimulus`, `guarantee`, `cuts`, from a rise of `trigger` (0.5–4 points); a guarantee replaces `share` (0.5–1) of lost pay | stimulus, 2 points |
| `tariff` | 0–30 points, raised `tariff_by` `all` or `us` (the US, and on its exports in return), `tariff_from` April 2027, 2028 or 2029 | 0 |
| `care` | `trend`, `cut`, `expand` at `care_pace` (0.5–2 points of employment a year) | trend |
| `paid` | how a guarantee or a build-out is paid for: `borrowing`, `wages`, `levy` (which takes `levy`, 0.25–1, of the pay AI displaced) | borrowing |

One switch at a time on the case (US share out of work, average from 2028 to mid-2032; the case 6.1%): central banks
hold their rates 6.1%; expectations slipping 6.5%; no deposit insurance 7.3%; no benefits 6.7%, half as high again 5.9%;
no response 7.6%; spending cuts 7.9%; a response after one point 5.9%; an income guarantee in the stimulus's place,
borrowed 6.9%, by a levy 6.9%, by a tax on wages 7.3% (those still in work spend less; checks L4 and L7); tariffs of 20
points by everyone 7.5%, by the US 7.0%; care stops hiring 6.5%; care built out 5.8%, by a tax on wages 5.8%. Benefits
and the stimulus are charged to no budget in the engine; a land or rent tax is not in it.

### Inflation

`inflation` is a setting: `holds` (the case: each region's excess where it was last measured to the end of 2027, then
fading at its measured half-life), `fades` (fading from now), `stays` (the excess does not fade), `wave` (stated: on
the case's path, three points more core inflation a year in every economy, building through 2027, held through 2028,
gone by 2030).

```
python code/outlook.py            # writes results/outlook.json (under a minute)
python checks/check_outlook.py    # 29 checks: the engine untouched, the inputs as measured, the findings as found
```

The watcher (`wilsoniumite/watch`) exports this model to the website, runs the same engine in the page, and holds
the dated predictions that test the seven points.
