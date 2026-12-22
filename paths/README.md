# paths — the dynamic model, built for risk

Paths over time for the paper's mechanism: how wages, rents, prices, policy rates and the yield
curve move as automation proceeds, at speeds set by three clocks — **technology** (how fast
automation moves wages, jobs and rents), **recognition** (how fast markets price it) and
**institutions** (how fast central banks, taxes and transfers respond). The aim is scenarios
coherent enough to stress a bank's balance sheet: rate paths, not single shocks.

Built from scratch (not on `../dynamics/`, whose engine is real-side only, at a fixed world rate,
on the configurations before the interior revision). **Public data only**: FRED, Statistics Sweden,
the Riksbank, the ECB. Any application to a particular bank's book happens elsewhere, and nothing
from it is reproduced here.

**Start with `STATE.md`.**

## Layout

| Path | What it is |
|---|---|
| `code/curve.py` | The curve layer: policy rate, cycle target, destination, speed, term premium, basis; closed-form zero and forward curves; the modes; the policy rule; the supervisory (SOT) shapes for comparison. |
| `code/regimes.py` | Expectations as a mixture of regimes: static and arrival weights; recognition (the market's probability of a new world rising) and resolution (the jump when uncertainty ends). |
| `code/sovereign.py` | The anchor-failure state: a government curve as the common curve plus a sovereign spread (average expected loss plus convenience); fiscal regimes via `regimes.py`. |
| `code/se_1990s.py` | Sweden 1990–95 from the Riksbank's public API: the 1992 defence, the float, the 1994 fiscal crash, speed against today. |
| `code/macro.py` | The macro block: the paper's Appendix B (SSRN version) along a technology clock, calibrated to public targets, with bridges to the curve layer (nominal, fiscal, neutral rate, policy, premia); produced capital at Appendix A.4's user cost, so rates feed back into automation. |
| `code/macro_scenarios.py` | Deep automation at three speeds, run through to curves; with capital split out (b), who is paid, what a sustained rate shock does, and the loop between rates and automation. |
| `code/chains.py` | The machine chain in the data: BEA's input-output tables 1997–2023 traced to the full-chain labour share of a machine's cost by machine type and import basis, its cost split with Fixed Assets depreciation, the service-flow conversion, and the chain's hours per hour a machine replaces, by income (OEWS); the measurements calibration (c) reads (`results/chains.json`). |
| `code/calibration_c.py` | Calibration (c) of the macro block: the same economy recalibrated to the machine chain as measured (`chains.py`) and BEA's depreciation, every root, beside (a) and (b) under deep automation, with the rate feedback and the sensitivity to the chain's fixed-rent share; its central economy is what the downstream modules take (`macro.central()`). |
| `code/recognition.py` | The recognition clock as a mixture: two worlds, Bayesian learning from noisy labour-share data (plus narrative shocks), the market curve as the probability-weighted mix, a common policy rate; and the market's speed — capacity growing with trust in AI, a shared model error, digestion. |
| `code/recognition_scenarios.py` | When the market wakes up, what the curve does, the jump still waiting, and a false dawn. |
| `code/speed_scenarios.py` | Markets at machine speed: capacity (recognition earlier), digestion (news gaps; the front waits for policy meetings), and a shared error that fools an unaware market. |
| `code/digestion_history.py` | Has digestion speed changed before? Variance ratios of US Treasury yield changes 1962–2026 by era, and the partial-digestion fit behind the speed ladder. |
| `code/regime_digestion.py` | How slowly are regime judgements digested? Coibion–Gorodnichenko tests on survey (SPF) and market (Gürkaynak–Sack–Wright, net of Kim–Wright) forecasts, the long-run anchors, and the model's catch-up when AI is adopted. |
| `code/bank.py` | A stylised bank on the paths (illustrative balance sheet, not any bank's): deposits that migrate and catch up, mortgage margins that lag, reserves, a securities ladder, house prices as capitalised site rent, wage-earning borrowers, commercial property. |
| `code/bank_scenarios.py` | The bank on four paths — status quo, a pure tightening, and the paper's world in two branches (deficits dominate / owners' saving dominates), whose policy rates both fall at the central reading of the refit (Logs 46, 54) — the deficits branch's 10Y only for a time, back above its start by year 15 as the term premium rises with debt — and, in the deficits branch, rise once little of the investment fall counts as excess saving (decision 93: the pass-through readout): where NII comes from, houses against wages, borrowers, commercial property, NII less credit losses. |
| `code/floor_margins.py` | What Swedish banks did at the floor and on the way up: mortgage margins below zero, deposit rates floored at zero, deposit pass-through up against down, the 2022-23 margin squeeze (Statistics Sweden, Riksbank). |
| `code/deposits_wages.py` | Do Swedish household deposits follow wages? Deposit growth against wage and income growth, deposits against saving, the wage share and the cost of holding them; the share of non-wage income households receive (Statistics Sweden, Riksbank). |
| `code/demand.py` | A demand gap for the macro block: output, unemployment and inflation when the central bank learns the neutral rate with a lag or meets the floor; Okun and Phillips slopes measured on Swedish data (Statistics Sweden). |
| `code/households.py` | Who carries the people who leave work — the state (today's Swedish support on Sweden's rules: the a-kassa on the wage of the year before exit, topped up to and then replaced by a price-indexed floor; decision 94) or family and friends (a lean state, networks with finite capacity), their savings — and borrowers' debt service on fixed money debts, fed into the demand layer; emergency checks; rigid money wages. Swedish household debt, fixation and margins from Statistics Sweden; the benefit rules' sources (riksdagen, IAF, Regeringen, Socialstyrelsen, Statistics Sweden, Eurostat) in its `benefit_evidence`. |
| `code/global_crash.py` | Could an AI bust become a Great Depression, worldwide? Four economies (US, euro area, Sweden, China; the euro area as France and the rest of the union since 2026-10-27, on one ECB rate, France with its government's spread over Germany's, its banks' holdings of it and the doom loop at the measured price of debt, and a dial for the ECB's TPI) with recessions triggering adoption, bank capital and spreads, trade, debt deflation, and rules that change, each preset's levers dated (the months its triggers fired in its central run, stored); run by month since 2026-10-28, on the parameters `episodes.py` fits (FRED, BIS). Optionally two waves: cognitive work exposed now, physical work once robotics arrives (`exposure.py`), and care as the absorber within its pace, who moves into it, and what pays for it (taxes on labour, borrowing at the measured price of debt, or a levy on AI income); a participation margin (the displaced leaving the labour force, measured for the US) and the US build-out measured (`decoupling.py`). |
| `code/episodes.py` | The crash model's fit (the model's since 2026-10-28): ten crashes by month, each target at the frequency it is measured — US 1929-33 (its bank runs on the money stock's measured fall), 1937-38, 1973-75, 1981-82, 1990-91 and 2008-10, Sweden 1990-93, the euro area 2011-13 and Japan 1991-95 fitted jointly, the dot-com bust held out — with each era's rules and policy dated to what governments did (`results/episodes.json`, which `global_crash.py` reads; FRED, the OECD, the Riksbank, Eurostat). |
| `code/us_speed.py` | How fast US unemployment follows output, measured: the crash model's own unemployment equation run by month on the measured output gap over 1949-2019, with its range (`results/us_speed.json`: 0.49 of the distance a quarter, 90% range 0.41-0.58). `global_crash.US_SPEED` is that value rounded, in every US episode and at today's start (FRED). |
| `code/share_answer.py` | How far share prices follow the economy, measured: per cent of US household equity for each point of output, 1961-2019, net of what shares do to output (`results/share_answer.json`: 3.6, standard error 1.3), and the 2000-02 fall split with it into the unwinding and the economy's answer. `global_crash.SHARE_ANSWER` is that value; runs forward use it (FRED). |
| `code/land_rent.py` | What a tax on residential land could raise in the United States and who would pay it: the rent by Pinning the Wage's four measures (`results/land_rent.json`: 3.4% of GDP in 2025, about $260 a month a person), and each wealth group's share of the real estate. `global_crash.LAND_RENT` and `MPC_LAND` (the paper's data; the Fed's Distributional Financial Accounts, `cache/dfa/`). |
| `code/dotcom_parts.py` | What the dot-com recession was made of and how much of it policy took off: the crash model on everything measured, by part (`results/dotcom_parts.json`). |
| `code/rate_effect.py` | How strongly interest rates act on US output, late and by degrees, on 1965-2026 and not only on crashes (`results/rate_effect.json`). The crash model does without the channel, since its lag is not settled (decision 102); the case states what it would do (`../outlook`). |
| `code/exposure.py` | Who is exposed to which wave: employment by occupation group (cognitive ISCO 1-4, in-person 5, physical 6-9) in the four regions, each group's pay against the average, and how each moved in the 2008-10 recession; for care as the absorber, its share, pace, the ceiling (the largest share any rich economy employs) and who moves into it (ILOSTAT). |
| `code/baumol.py` | Where the jobs are going: net job growth by sector and sex (US payrolls monthly, labour force surveys for the US, Sweden and five euro-area countries, China), care in recessions, Baumol's premise in US prices and spending, what care pays and who pays for it (BLS, BEA via FRED; ILOSTAT). |
| `code/financing.py` | Is the most care a society employs set by need or by financing? Care's share of jobs across OECD economies against public long-term care and health spending, income and age; Norway's fund transfers against its public health and care bill; long-term borrowing rates against net public debt; taxes on labour income by region (OECD health accounts, Economic Outlook and Revenue Statistics, ILOSTAT, World Bank, Statistics Norway). |
| `code/decoupling.py` | Output rising while work does not: US output against hours, labour's share against its history since 1947, GDPNow and its track record, manufacturing output by industry against jobs, the AI build-out net of computer imports, and where the displaced go (unemployment or out of the labour force) (FRED: BLS, BEA, Federal Reserve, Atlanta Fed). |
| `code/pace.py` | The pace of displacement against what has been seen: US prime-age non-employment, exits and unemployment since the 2024 employment peak (endpoints and trends), how robust the exit share is, and the multiple of the paper's pace the data allow (an upper bound on AI's). |
| `code/vintage.py`, `cache/start/` | The start, as a dated vintage: the series the crash model's start (index 0) is measured on, frozen with a manifest of each one's source, last observation and hash (FRED, the watcher's FRED copies, BEA's NIPA file, Eurostat, the ECB, the BIS, Statistics Sweden and the Riksbank; France's start and the rest of the euro area's since 2026-10-27), and the 2000-02 bust's history files (`--history`, `cache/HISTORY_SOURCES.json`). |
| `SPLITS.md`, `code/splits.py` | The splits tracker: twelve US measures that only make sense split into a machine/owner side and a human/wage side, each with the paper's call and a named rival's, judged on one statistic (the change over the latest year against its 1990-2019 normal range) only on data published after the protocol is fixed (the tag `paths-splits-freeze` and `results/splits_baseline.json`; until then a starting point, not judged), with a combined verdict once a year at a look that is tagged (`paths-splits-look-<year>`); the 2,047-cut payroll dispersion benchmark; a watch list reported and never judged (FRED: BLS, BEA, Federal Reserve Z.1, Indeed, Nasdaq, NBER; Statistics Sweden sector accounts). Writes `results/splits.json` for the website. |
| `code/export_paths.py` | The paths as a plain table for anyone to put their own book on: per scenario and quarter, the policy rate, zero rates 3M-10Y, the real wage bill, for a credit book the real wage, employment, the real site rent and site price, and the price level, and for a deposit book real income and the labour share (`results/paths_for_banks.csv`); apply the changes to your own curve. |
| `code/reverse.py` | Reverse stress testing, part 1: the model's dials (technology path, bridges, capital premium, learning) over broad stated ranges; the run; rank correlations; the most plausible draw reaching a threshold. |
| `code/reverse_envelope.py` | 4,000 Latin-hypercube draws: the envelope of curve and macro outcomes, what drives them, the most plausible routes to a ±100 bp 10Y move. |
| `checks/check_curve.py`, `checks/check_regimes.py`, `checks/check_sovereign.py`, `checks/check_macro.py`, `checks/check_recognition.py`, `checks/check_reverse.py`, `checks/check_speed.py`, `checks/check_regime_digestion.py`, `checks/check_bank.py`, `checks/check_floor_margins.py`, `checks/check_deposits_wages.py`, `checks/check_demand.py`, `checks/check_households.py`, `checks/check_global_crash.py`, `checks/check_exposure.py`, `checks/check_financing.py`, `checks/check_decoupling.py`, `checks/check_chains.py`, `checks/check_calibration_c.py`, `checks/check_macro_scenarios.py`, `checks/check_pace.py`, `checks/check_splits.py` | The batteries: sympy identities, the code against the algebra, the regime mixtures, the sovereign spread, the macro block (gated on the paper's published Appendix B figures), recognition, the reverse stress machinery, speed, the digestion estimators and the forward-rate test, the stylised bank; the machine chain in the data, calibration (c) and deep automation on it, and the pace. They gate everything. The October bust (`code/october.py`, `checks/check_october.py`) is a record at the tag `paths-pre-signfix`; the case of 25 September to 28 October (`code/case.py`, `checks/check_case.py`, `results/case.json`), which `../outlook` replaced on 13 November, a record at the commit `d9d7c69`. |
| `results/`, `figures/` | Outputs of `code/`. |
| `cache/` | The data vintages behind every number: FRED (pulled by `pinning/code/lambda_compute2.pull_fred`); under `cache/riksbank/`, the Riksbank's SWEA API; under `cache/fed/`, a trimmed vintage of the Fed Board's Gürkaynak–Sack–Wright curve; under `cache/spf/`, the Philadelphia Fed's survey files; under `cache/scb/`, Statistics Sweden's interest-rate tables; under `cache/ilo/`, ILOSTAT's employment and earnings by occupation and industry; under `cache/oecd/`, the OECD's health accounts and Economic Outlook; under `cache/worldbank/`, World Bank indicators; under `cache/splits/`, the splits tracker's own FRED vintages (refreshed each quarter, with FRED's title, download date and hash per series); under `cache/ssb_no/`, Statistics Norway's tables; under `cache/fiscal/`, Eurostat's government accounts (gov_10a_main B9, D41PAY, D4REC; gov_10dd_edpt1 GD: the fiscal start, `macro_scenarios.fiscal_start_evidence`, refetched only with `--refresh-fiscal`); under `cache/eurostat/`, Eurostat's national accounts. |

## Running

### Before the first run on a fresh clone

- **BEA's files.** `code/chains.py` and `checks/check_chains.py` read BEA's input-output tables, Fixed Assets, GDP-by-industry and NIPA files from the gitignored `../progress_and_prosperity/lambda/data/cache/`. Fetch them once with `../venv/Scripts/python.exe code/chains.py --pull` (the two I-O zips, `AllTablesIO.zip` and `AllTablesSUP.zip`, are the same files the lambda thread's `../progress_and_prosperity/lambda/code/pull_family_a.py` fetches, from the same URLs into the same cache). `code/calibration_c.py` fetches its own three (Fixed Assets section 1, the NIPA flat file and its series register) into that cache on first use. Both need `requests`, `truststore` and `openpyxl`. A cached file is never refreshed; `results/chains.json` records each file's sha256, so a later BEA release would show.
- **Windows: long paths.** Some files under `../pinning/` have long names; a clone at a deep path fails at checkout unless long paths are on (`git clone -c core.longpaths=true ...`, or `git config --global core.longpaths true`).
- **`code/episodes.py` refits.** The crash model's fit to the crashes by month (since 2026-10-28; `global_crash.py`'s own quarterly fit is retired) runs scipy's `differential_evolution`, whose last bits depend on the scipy version (the stored `results/episodes.json` was written under scipy 1.18.1 on 2026-12-22). Regenerating `results/episodes.json` means regenerating `results/global_crash.json`, `pace.json` and `dotcom_parts.json` after it, in that order (see `STATE.md`), and then `../outlook/results/outlook.json` with its `BOOM` refitted (`outlook.fit_boom`; its check I7).
- **A new vintage.** The order is `code/vintage.py --refresh` (it writes `cache/start/` only once every series is in), then `code/decoupling.py`, `code/global_crash.py`, `code/pace.py`, `code/land_rent.py`, `code/share_answer.py`, then every battery; commit them together, before the prints the case is scored on (`STATE.md`, Next 11).

### The batteries

From this folder, with the repository's venv:

```
../venv/Scripts/python.exe checks/check_curve.py
../venv/Scripts/python.exe checks/check_regimes.py
../venv/Scripts/python.exe checks/check_sovereign.py
../venv/Scripts/python.exe checks/check_macro.py
../venv/Scripts/python.exe checks/check_recognition.py
../venv/Scripts/python.exe checks/check_reverse.py
../venv/Scripts/python.exe checks/check_speed.py
../venv/Scripts/python.exe checks/check_regime_digestion.py
../venv/Scripts/python.exe checks/check_bank.py
../venv/Scripts/python.exe checks/check_floor_margins.py
../venv/Scripts/python.exe checks/check_deposits_wages.py
../venv/Scripts/python.exe checks/check_demand.py
../venv/Scripts/python.exe checks/check_households.py
../venv/Scripts/python.exe checks/check_global_crash.py
../venv/Scripts/python.exe checks/check_exposure.py
../venv/Scripts/python.exe checks/check_financing.py
../venv/Scripts/python.exe checks/check_decoupling.py
../venv/Scripts/python.exe checks/check_chains.py
../venv/Scripts/python.exe checks/check_calibration_c.py
../venv/Scripts/python.exe checks/check_macro_scenarios.py
../venv/Scripts/python.exe checks/check_pace.py
../venv/Scripts/python.exe code/splits.py            # add --refresh for a new vintage; --refresh --look on 15 November
../venv/Scripts/python.exe checks/check_splits.py
```
