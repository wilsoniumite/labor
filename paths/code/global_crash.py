# global_crash.py — could an AI shock become a Great Depression, and a systemic one? Four economies — the US, the euro
# area, Sweden, China — with the euro area in two regions since 2026-10-27, France and the rest of the union (decision
# 70), each with the demand and household machinery of demand.py / households.py in reduced form, and the four
# amplifiers the single-country layers leave out:
#   1. recessions trigger adoption: a share of cyclical job loss becomes permanent each quarter (firms that cut in a
#      downturn automate rather than rehire — the "jobless recovery" pattern since the 1980s), on top of a slow
#      structural displacement drift;
#   2. banks: credit losses above normal deplete capital; lost capital widens credit spreads, which cut demand; without
#      deposit insurance, lost capital also runs the money stock down (1930-33); a backstop (lender of last resort,
#      recapitalisation) caps the spread and floors capital;
#   3. trade and a shared risk mood: exports follow partners' output (imports fall about twice as fast as output in a
#      slump); tariffs cut them; the size-weighted bank stress of the regions outside a region and its currency union
#      adds to its spreads (decision 91);
#   4. rules that change under pressure: the policy rule (a Taylor rule with a floor, or the 1930s' gold-standard
#      passivity), unemployment support, discretionary fiscal response or austerity, deposit insurance, tariffs, and
#      how firmly expectations are anchored.
# Plus debt deflation (fixed money debts against a price level falling below the one the debts were written for) and
# the relief floating-rate borrowers get when rates fall.
#
# Two waves (her call, 2026-09-24: robotics is a year or two out at least). By default every job is exposed from the
# start at average pay (the uniform case, as fitted). With the split (Waves), work is grouped by occupation
# (exposure.py, ILOSTAT): cognitive (ISCO 1-4) exposed now; physical (6-9) only once robotics arrives, after a lag;
# in-person services (5) in neither. The drift and the adoption in recessions act only on work that can be automated
# at the time: recessions cut physical work two to three times as fast as the whole (US 2007-10), so before robotics
# most of a recession's job loss is rehired rather than automated. The displaced carry their group's pay (cognitive
# work pays 1.1-1.2 times the average) and support capped near average pay; spending, bank losses and an income
# guarantee weigh each group's unemployed by that, normalised so a recession's usual mix weighs what the fit assumed.
#
# Care as the absorber (her calls, 2026-09-24: care as the absorber; "there must be a limit to how much care can
# absorb"). Under the split, the displaced can move into health and social work (exposure.care), within three limits:
#   the pace     care's own trend growth (2019-25, acyclical through 2008-10), and under the rules "expand into care"
#                a funded build-out of up to a point of employment a year (approximate: Sweden's municipal build-out
#                of care in the 1970s-80s); eroding and 1930s rules hire none of the displaced;
#   the gate     who moves: displaced women as fast as care can train and hire them, men at their measured propensity
#                to work in care against women's (a quarter of it); so the physical wave, mostly men, moves slowest;
#   the ceiling  care, trend and build-out together, never past the largest share any rich economy employs today
#                (Norway, 20.1% of employment; the US and Sweden stand at 15%).
# Care's trend jobs exist anyway: a displaced worker who takes one takes it from someone who would have entered work,
# so unemployment falls but spending does not (the displaced lose their support, the other person the job). A funded
# build-out adds jobs: its care purchases are output, its workers earn care pay (service and care workers', ISCO 5),
# its cost is net of the support it saves, and Okun's law applies to the rest of output.
#
# The participation margin (her call, 2026-09-25, after decoupling.py): in the US the displaced have been leaving the
# labour force rather than showing up as unemployed (94% of the prime-age fall in employment since its 2024 peak, against
# 12% in 2007-10). A region's exit share of structural displacement (the drift and adoption in recessions) goes out of the
# labour force; cyclical job loss stays unemployment, as measured in recessions. The exits lose the same income: spending,
# bank losses and an income guarantee count everyone not working; measured unemployment does not, nor the size of the
# dated cuts, which reads its rise (the fiscal triggers keyed to it, and the variant keying them to non-employment, went
# with decision 91). The US AI build-out is measured too (decoupling.py, on information
# processing equipment since 2026-10-26: net of computer imports 0.42 points of GDP below its 2015-22 trend, so the US
# capex leg is zero; the 1.5% assumed at first, then 0.3% on all equipment).
#
# The financing limit (her call, 2026-09-24, after financing.py: the ceiling is financing, not need). The build-out is
# paid for from one source, each with its own limit and its own drag on demand:
#   borrowing       no limit on quantity; a price: the region's long rate rises with the debt the build-out and an
#                   income guarantee add (measured: 15 bp per 10 points of net debt in the euro area, 30 when its banks
#                   are under stress; under 1 bp with a central bank of one's own), passed to private borrowers' spreads;
#   labour taxes    up to the highest take on labour income in the OECD (Austria, 27.9% of GDP), on a wage base that
#                   displacement shrinks; the workers taxed spend half of what they pay (approximate);
#   a levy on AI    a share of the pay the displaced lost, which now accrues to owners (the paper's shift from wages to
#   income          capital); owners spend as the representative household does, so the levy costs no demand here.
# What a source cannot cover is borrowed. Norway's share of employment becomes a marker, and a variant that keeps it.
#
# The dating (decision 43, adopted 2026-10-01): quarter_label(k) — index 0 is the state measured on data to September 2026,
# the end of 2026Q3 (START), so the first simulated quarter, index 1, the quarter of the bust's peak in ai_shock (its first
# losses there, share prices falling from the next quarter on the default dating), is 2026Q4, and index 9 is 2028Q4. One dating. Before 2026-10-01 the labels ran one quarter late (log 29's START = 2026Q4 at index 0, case.py's
# "quarter 1 = 2026Q4" since log 28); labels only: the dynamics never depended on them.
#
# Two additions for the October bust (her request, 2026-09-30; october.py, a record at the tag paths-pre-signfix since
# 2026-10-26), each off by default:
#   energy term  decision 27's condition (as amended 2026-10-01: dated Brent at least 1.25 times its three-year average on a
#                day a bust rule is active; off by default until then). An exogenous oil price by region (Shock.oil,
#                quarterly averages; Shock.oil_before, the quarter before index 0). The model's pi is core inflation (the
#                2007-10 fit targets core PCE); headline pi_h = pi + energy's share of spending x the pass-through of crude
#                to consumer energy prices, this quarter and the next (energy_inflation; measured in october.py at the tag). The higher
#                energy bill is a tax on consumers' other spending (Region.energy_income, approximate). Rules.react_to
#                ("core" | "headline": hands tied) is what the policy rule reacts to, the last quarter's reading
#                (annualised); "headline4" | "core4" read the average of the last four quarters instead (y/y-like; before
#                the start, index 0's reading, which is measured y/y). Rules.expect_from is what expectations adapt to.
#   spread0      Shock.spread0: a spread already present at the start (index 0), so it reaches spending in the first quarter.
#
# The monetary union and France's sovereign (her suggestion, 2026-10-26: France as its own region, "since that seems to
# be where some of the action is happening"; decision 70). The euro area outside France (EA) and France (FR) share one
# policy rate, set by the union's rule on its members' size-weighted expected inflation, inflation and gap (with one
# member the rule is the region's own, so nothing else moves). France's government has a spread over the union's
# benchmark (its ten-year over Germany's): at the start as measured, plus the price of the debt it adds (the euro area's
# measured slope, financing.py) and any premium the run sets; a share of its rise above its calm level reaches French
# private borrowers; French banks hold its debt, marked to the spread; and with a backstop, recapitalising the banks is
# public debt, so the banks' losses raise the spread (the doom loop, at the measured price of debt). The union's central
# bank can cap the spread (Rules.tpi: the ECB's Transmission Protection Instrument; off unless a run sets it).
#
# Each quarter, region r:
#   policy       i = max(floor, s i_1 + (1-s) [r* + pie + phi_pi (pi_1 - pi*) + phi_y y_1])   (modern; pi_1 headline if
#                react_to is "headline"; the four-quarter average of headline or core if "headline4" or "core4"; in a
#                union, on its members' size-weighted pie, pi_1 and y_1)
#   expectations pie = anchor pi* + (1 - anchor) pi_1   (pi_1 the past year's average with Common.expect_over: decision 87)
#   demand level D = wealth + capex + unemployed + rate relief + debt deflation + credit + money + trade + fiscal
#                    + income paid to people (a guarantee, a dividend from rent: decision 101)
#                    (+ the energy bill, when the energy term is on; + rate-sensitive spending, moving toward -a_f (i - pie
#                    - r*) at f_speed a quarter: decision 84; - the capacity oil idles, cap_oil x the energy bill: decision 86)
#   output gap   y = a1 y_1 - a_r (i - pie - r*) + D - a1 D_1   (r* the region's own when set: decision 88)
#   inflation    pi = pie + kappa (y + capacity idled) + tariff pass-through (core); headline pi_h = pi + the energy term
#                (= pi when off)
#   relief       to floating-rate borrowers, from the start's rate; with Common.reprice, from the rate their debt paid in
#                the year before the start, as it reprices (decision 85)
#   The extensions of 2026-10-27 (decisions 84-88, her call: "Extend the model first") are each off at their defaults,
#   which are the model before, bit for bit (T1, T5-T9).
#   unemployment u moves toward u* - okun y at a regional speed; u* ratchets up by eta x (u - u*) and the drift
#   shares       the fall given (Shock.equity); in a run forward what is left moves with output, share_answer per cent a
#                point (decision 99: the given fall is then the boom's unwinding alone)
#   banks        capital falls by losses above normal (a base rate plus unemployment, the gap, and shock add-ons); where
#                the state stands behind them a share `rebuild` of what is lost comes back each quarter (decision 98)
#   spreads      s = s0 + sigma x (capital lost) + global mood, capped under a backstop (France: + the pass-through
#                of its sovereign's spread above its calm level)
#
# VALIDATION FIRST: the same equations, with only the institutions and the shocks changed, must reproduce the crashes
# of the record, by month (code/episodes.py, the model's fit since 2026-10-28, decision 91): the US 1929-33, 1937-38,
# 1973-75, 1981-82, 1990-91 and 2008-10, Sweden 1990-93, the euro area 2011-13 and Japan 1991-95, the dot-com bust
# held out; each target at the frequency it is measured, policy dated as governments acted, measured shocks. Fifteen
# parameters fitted jointly by a global search (results/episodes.json): spread per unit of capital lost, the money
# channel of bank runs, the debt-deflation coefficient, the 1930s Phillips slope, Okun's slope in the US, Sweden, the
# euro area and Japan, the size of 1930's post-crash spending collapse, the rate transmission a_r (bounded to the
# literature's 0.03-0.15), rate-sensitive spending and its speed, oil's effect on capacity, the price shortfall at
# which debt deflation levels off (dd_sat, decision 92), and how fast banks rebuild lost capital (rebuild, decision 98). Before 2026-10-28 the fit
# was quarterly, on 1929-33 and 2007-10 only (run_1929, run_2007; Logs 41-46); those runs stay as the quarterly check
# of the monthly fit.
# Data (FRED): real GDP annual from 1929 (GDPCA), CPI from 1913 (CPIAUCNS), unemployment from 1948 (UNRATE), real GDP
# and CBO potential quarterly (GDPC1, GDPPOT), core PCE (PCEPILFE), policy rates (DFF, ECBDFR), euro-area HICP and
# unemployment, China CPI, BIS credit to households and to the private non-financial sector (Q..HAM770A, Q..PAM770A);
# France and the rest of the euro area from Eurostat, the BIS, the ECB and the Riksbank (vintage.py). 1933 unemployment 24.9% (Lebergott, the standard series; not on FRED). Region parameters not measured here are
# marked approximate in REGIONS.
#
# Run from paths/:  ../venv/Scripts/python.exe code/global_crash.py   (after code/episodes.py, which fits the model)
# Out: results/global_crash.json, figures/fig_global_crash.png, figures/fig_global_crash_validation.png,
#      figures/fig_global_crash_waves.png, figures/fig_global_crash_care.png, figures/fig_global_crash_financing.png

from __future__ import annotations

import functools
import json
import os
import sys
from dataclasses import dataclass, field, replace

import numpy as np
import pandas as pd
from scipy.optimize import differential_evolution

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), "pinning", "code"))
import lambda_compute2 as _lc  # noqa: E402

_lc.CACHE = os.path.join(ROOT, "cache")
DT = 1 / 12         # the model's step, years: a month since 2026-10-28 (decision 91; a quarter before, decision 80 made it a
                    # parameter): index 0 is the end of September 2026 (the start), index k the end of the k-th month after
Q = 0.25            # the step every per-step coefficient is stated and fitted for: a quarter (step_common and below)
R = ("US", "EA", "FR", "SE", "CN")     # EA: the euro area outside France since 2026-10-27 (decision 70)
# how fast US unemployment follows output: the share of the gap to the level output implies closed each quarter. Measured
# with this engine's own equation run by month on the measured output gap, 1949-2019 (us_speed.py): 0.49, 90% range
# 0.41-0.58. Before 2026-12-22 it was 0.9 in every US episode and at today's start (approximate, never measured)
US_SPEED = 0.5
# how far share prices follow the economy: per cent of US household equity (real) for each point output is below the
# start's, measured on 1961-2019 net of what shares do to output (share_answer.py): 3.6, standard error 1.3. The same in
# every region (stated: measured in the US only)
SHARE_ANSWER = 3.6
# what a tax on residential land could raise and who would pay it (land_rent.py): the rent of US residential land, % of
# GDP (Pinning the Wage's measure for 2025, the median of its four variants); and what those who own it spend of a krona
# less (the Fed's Distributional Financial Accounts: the bottom 90% hold 60% of household real estate). The same share
# of GDP in every region (stated: measured in the US only)
LAND_RENT = 3.4
MPC_LAND = 0.28
START = "2026Q3"    # index 0, the start: the regions as measured on data to the end of 2026Q3 (the dated vintage,
                    # cache/start/: monthly series to August or September, quarterly to 2026Q2); index 1, the first
                    # simulated quarter, is 2026Q4 (decision 43)


def quarter_label(k: int) -> str:
    """The calendar quarter of index k: index 0 is START, the quarter the start state is measured on, so index 1 — the
    first simulated quarter, the quarter of ai_shock's peak — is 2026Q4, and index 9 is 2028Q4."""
    return str(pd.Period(START, "Q") + int(k))


def quarter_mid(k):
    """The middle of index k's quarter, in years (for figures): 2026.625 for index 0 (2026Q3), 2026.875 for index 1."""
    p = pd.Period(START, "Q")
    return p.year + (p.quarter - 1) / 4 + 0.125 + np.asarray(k, float) / 4


def month_label(k: int) -> str:
    """The calendar month of step k at the model's monthly step: index 0 is September 2026 (the start's end), index 1
    October 2026."""
    return str(pd.Period(START, "Q").asfreq("M", "end") + int(k))


def months(quarters: int) -> int:
    """The steps at a month of a run of `quarters` quarterly indices (index 0 the start): 3 (quarters - 1) + 1."""
    return 3 * (quarters - 1) + 1


def to_quarters(x, dt: float = DT) -> np.ndarray:
    """A path by step read as quarterly indices: index 0 the start's value, quarter j its months' average (at a quarter's
    step, the path itself). The quarterly readings (summary, the case's numbers) are these averages, as quarterly data
    are measured."""
    x = np.asarray(x, float)
    if dt == Q:
        return x
    L = quarter_steps(dt)
    nq = (len(x) - 1) // L + 1
    return np.array([x[0]] + [float(np.mean(x[(j - 1) * L + 1: j * L + 1])) for j in range(1, nq)])


def quarterly_out(out: dict, dt: float = DT) -> dict:
    """Every region's every series as quarterly indices (to_quarters)."""
    return {r: {k: to_quarters(v, dt) for k, v in o.items()} for r, o in out.items()}


def fred(sid: str) -> pd.Series:
    s = _lc.pull_fred(sid)
    if s is None:
        raise SystemExit(f"FRED {sid}: not available")
    return s


# ------------------------------------------------------------------ the pieces
@dataclass(frozen=True)
class Region:
    name: str
    size: float                 # share of the four economies' GDP (market exchange rates, approximate)
    u0: float                   # unemployment at the start, %
    i0: float                   # policy rate at the start, %
    pi0: float                  # inflation at the start, % a year
    floor: float                # the lowest policy rate the central bank will set, %
    okun: float                 # unemployment points per point of output gap
    speed: float                # share of the gap between unemployment and its target closed each quarter
    replacement: float          # share of a lost wage public support replaces
    hh_debt: float              # household debt, % of GDP (BIS)
    priv_debt: float            # private non-financial debt, % of GDP (BIS)
    floating: float             # share of household debt repricing with policy within a year
    equity_wealth: float        # household equity and fund holdings, x GDP (approximate)
    ai_capex: float             # AI build-out investment, % of GDP (approximate)
    bank_capital: float         # bank equity, % of GDP (approximate)
    loans: float                # bank loans to the private sector, % of GDP (approximate)
    exports: float              # exports, share of GDP (approximate)
    trade: dict                 # export shares by destination (US, EA, SE, CN, RoW; approximate)
    stimulus: float             # discretionary fiscal response from its preset's date, % of GDP a year (approximate)
    spread_cap: float           # the most a backstop lets credit spreads widen, points
    eta: float                  # share of cyclical unemployment turning structural each quarter (AI available)
    drift: float                # structural displacement, points of unemployment a year (the paper's slow channel)
    # the two-wave split (exposure.py); unused in the uniform case
    groups: dict = field(default_factory=lambda: {"cognitive": 1 / 3, "in_person": 1 / 3, "physical": 1 / 3})   # employment shares
    premium: dict = field(default_factory=lambda: {"cognitive": 1.0, "in_person": 1.0, "physical": 1.0})       # pay against the average
    benefit_cap: float = 99.0   # pay (x the average) above which unemployment support stops rising (approximate)
    # care as the absorber (exposure.care): share of employment, its pace of growth, and who can move into it
    care_share: float = 0.0     # health and social work, % of employment
    care_trend: float = 0.0     # its growth, points of employment a year (2019-25), acyclical in an ordinary recession
    gate: dict = field(default_factory=lambda: {"cognitive": 1.0, "in_person": 1.0, "physical": 1.0})   # relative entry into care
    # financing (financing.py): taxes on labour income today, % of GDP; the price of added debt, bp per 10 points
    labour_tax: float = 0.0
    debt_slope: float = 0.0
    debt_slope_crisis: float = 0.0
    exit_share: float = 0.0     # share of structural displacement that leaves the labour force (decoupling.py; US measured)
    # the energy term (used only when Shock.oil carries the region): energy's share of consumer spending, the
    # pass-through of crude to consumer energy prices (this quarter, the next; measured), household consumption's share of
    # GDP, spending lost per unit of a higher energy bill (approximate), and headline inflation at the start (None: pi0)
    energy_weight: float = 0.0
    energy_pass: tuple = (0.0, 0.0)
    consumption_share: float = 0.0
    energy_income: float = 0.0
    pi_h0: float | None = None
    # a currency union and a sovereign of its own (decision 70; France): the union whose central bank sets the rate; the
    # government's spread over the union's benchmark at the start and in calm years (points), its debt (% of GDP), its
    # banks' holdings of it (% of GDP), the share of the spread's rise passed to private borrowers, and the capital the
    # banks lose per point of it per unit of holdings (duration times the share held at market value)
    union: str = ""
    sov0: float = 0.0
    sov_calm: float = 0.0
    sov_debt: float = 0.0
    sov_banks: float = 0.0
    sov_pass: float = 0.0
    sov_mtm: float = 0.0
    # the policy rate's average over the year before the start: the rate floating-rate debt was paying, which relief is
    # measured from when Common.reprice is on (decision 85; with it off, from the start's rate); None: the start's rate
    i_norm: float | None = None
    # the region's neutral real rate, % (decision 88: an episode's is its era's); None: the model's (Common.r_star)
    r_star: float | None = None


@dataclass(frozen=True)
class Common:
    a1: float = 0.94            # the gap's own persistence a quarter (Laubach-Williams, approximate)
    a_r: float = 0.10           # gap per point of real-rate gap a quarter (Laubach-Williams, approximate)
    r_star: float = 0.75        # neutral real rate, %
    phi_pi: float = 1.5
    phi_y: float = 0.5
    smooth: float = 0.7
    mpc_u: float = 0.8          # spending per krona of lost income, the unemployed
    mpc_rep: float = 0.05
    mpc_b: float = 0.5          # borrowers' spending per krona of debt service relieved
    labour_share: float = 0.6
    wealth_mpc: float = 0.03    # spending per krona of equity wealth, a year
    trade_elasticity: float = 2.0
    tariff_net: float = 0.3     # share of a tariff's export loss not offset by switching to home goods (approximate)
    a_s: float = 1.0            # demand level per point of credit spread (Gilchrist-Zakrajsek range 1-2)
    loss_base: float = 0.4      # normal credit losses, % of loans a year
    loss_u: float = 0.35        # extra losses per point of unemployment above the start, % of loans a year
    loss_y: float = 0.10        # extra losses per point of negative gap
    global_mood: float = 1.0    # spread points per unit of size-weighted capital lost outside the region and its union
    kappa: float = 0.15         # modern Phillips slope, % a year per point of gap (Swedish measure 0.13; US similar)
    # fitted on the crashes by month (code/episodes.py; the model runs on results/global_crash.json's common, the fit)
    sigma: float = 6.0          # spread points per unit of bank capital lost
    money: float = 8.0          # demand level per unit of capital lost when deposits are uninsured (bank runs)
    debt_deflation: float = 0.15   # demand level per unit of (expected / actual price level - 1) x private debt
    kappa_1930: float = 0.5     # the 1930s Phillips slope (flexible prices and wages)
    # each group's employment change in a recession over all employment's (US 2007-10, exposure.py)
    beta: dict = field(default_factory=lambda: {"cognitive": 0.58, "in_person": 0.27, "physical": 2.34})
    # care as the absorber
    care_ceiling: float = 20.1  # the most care any rich economy employs today, % of employment (Norway 2025, exposure.care)
    care_hire: float = 0.25     # share of the displaced willing to enter care (the gate) trained and hired a quarter: about a
                                # year on average for entry-level care (approximate; 0.10 and 0.50 tested in the checks)
    care_labour_cost: float = 0.75   # pay's share of what care costs (approximate)
    # financing the build-out
    tax_max: float = 27.9       # the highest take on labour income in the OECD, % of GDP (Austria 2024, financing.py)
    mpc_taxed: float = 0.5      # workers' spending per krona of extra tax (approximate; as supporters' in households.py)
    ai_levy: float = 0.5        # share of the displaced's former pay, now owners' income, levied (approximate; a dial)
    stress_crisis: float = 0.2  # bank capital lost above which the crisis price of debt applies
    # the model extended for the monthly refit (decisions 84-87, her call of 2026-10-27), each off at its default, which
    # is the model before
    a_f: float = 0.0            # rate-sensitive spending (housebuilding, durables, investment): demand level per point of
                                # real-rate gap at its long-run level (decision 84; fitted)
    f_speed: float = 0.35       # the share of the way to that level it goes a quarter (fitted)
    rebuild: float = 0.0        # the share of the bank capital lost that banks earn or raise back a quarter where the state
                                # stands behind them (Rules.backstop: decision 98; fitted); 0: it never comes back
    share_answer: float = 0.0   # % of what household equity is worth for each point output is below the start's, in a run
                                # whose shares answer the economy (Shock.shares_answer: decision 99; SHARE_ANSWER, measured)
    land_rent: float = 0.0      # the rent of residential land, % of GDP a year (LAND_RENT, measured): what a dividend pays out
    mpc_all: float = 0.4        # spending per krona of a payment to everyone (approximate; as a check's in households.py)
    mpc_land: float = 0.28      # spending per krona less in the hands of those who own the land (MPC_LAND, measured)
    fill_speed: float = 0.5     # the share of what output is short that a programme sized to the shortfall adds a quarter
                                # (Rules.fiscal "fill"; stated)
    reprice: float = 0.0        # years over which floating-rate debt reprices: relief follows the policy rate's average over
                                # them, from the rate debts paid before the start (decision 85); 0: at once, from the start's
    cap_oil: float = 0.0        # capacity lost per point of GDP that consumers' energy bill rises (decision 86; fitted)
    cap_speed: float = 0.25     # the share of the way to that loss capacity goes a quarter (approximate: idled over a year)
    expect_over: float = 0.0    # years of past inflation that expectations adapt to (decision 87; 0: the last step's)
    dd_sat: float | None = None # the price shortfall at which debt deflation levels off (decision 92; fitted): the drag
                                # reads dd_sat (1 - exp(-shortfall / dd_sat)) in place of the shortfall, the same at a
                                # small shortfall, at most dd_sat; None: linear (the model before 2026-10-28)


@dataclass(frozen=True)
class Waves:
    """Which work AI can take, and when. split=False is the uniform case: every job exposed from the start."""
    split: bool = False
    robot_lag: float = 2.0      # years until robotics can take physical work
    robot_ramp: float = 1.0     # years over which it arrives in full
    absorb: bool = False        # care takes in the displaced (under the split; how much is the rules' care setting)


UNIFORM = Waves()
GROUPS = ("cognitive", "in_person", "physical")


@dataclass(frozen=True)
class Rules:
    """Institutions — what changes between the 1930s and now, and what pressure could change again."""
    name: str = "modern"
    policy: str = "taylor"      # "taylor" (with the floor) | "gold" (passive; no reflation: cut only slowly, and never
                                # below what the rule would set, decision 100) | "path" (the rate as set: Shock.rate, an
                                # episode's measured policy rate; decision 83)
    gold_hike: tuple = ()       # (quarter, points) raises to defend the parity
    anchor: float = 0.9         # weight of the target in expected inflation
    pi_star: float = 2.0
    insured: bool = True        # deposit insurance: no money channel from bank runs
    backstop: bool = True       # lender of last resort, recapitalisation: spreads capped, capital floored
    capital_floor: float = 0.6  # share of capital a recapitalisation restores to, under a backstop
    support: bool = True        # unemployment support at the region's replacement rate
    support_level: float = 1.0  # ... times this (1: today's benefits; the replacement rate never above 1). The model
                                # charges ordinary benefits to no budget, so a higher level costs nothing in it
    fiscal: str = "stimulus"    # public spending: "stimulus" | "none" | "austerity" | "fill" (decision 101: raised and
                                # lowered with what output is short of capacity)
    income: str = "none"        # money paid to people, beside it (decision 101): "none" | "guarantee" (part of the pay the
                                # displaced lost) | "dividend" (rent a tax captures, in equal shares to everyone, for good)
    dividend_base: str = "land"     # the rent a dividend is paid from: "land" (Common.land_rent) | "rent" (that, and the
                                # part of the pay AI displaced that a levy can reach: source_room's "ai levy")
    capture: float = 1.0        # the share of that rent the tax captures
    guarantee: float = 0.9      # under "guarantee": the share of lost labour income the state replaces, with no time limit
    guarantee_finance: str = "borrowing"   # how the guarantee is paid for: "borrowing" | "labour taxes" | "ai levy" (as
                                # care_finance: the same sources, shared with a care build-out on the same one, which
                                # draws first; what the source cannot cover is borrowed)
    trigger: float = 2.0        # the rise in unemployment (points) at which the preset's dates are set (trigger_dates,
                                # decision 91); the model itself has no triggers
    fiscal_quarters: int = 8
    tariff: float = 0.0         # points of tariff everyone raises on everyone
    tariff_q: int = 2           # quarter the tariffs arrive
    kappa_1930s: bool = False
    # care: "trend" (keeps hiring at its pace, as through 2008-10 — the jobs exist anyway, so the displaced take them
    # from people who would have entered work), "cut" (no hiring from the displaced; austerity is in fiscal), "expand"
    # (the state funds new care jobs on top, at up to care_pace points of employment a year, from care_at, until care
    # reaches the ceiling)
    care: str = "trend"
    care_pace: float = 1.0      # approximate: Sweden's municipal build-out of care in the 1970s-80s ran near a point a year
    care_finance: str = "borrowing"   # "borrowing" | "labour taxes" | "ai levy"
    care_cap: float | None = None     # the region's own ceiling for care, % of employment (None: the common ceiling);
                                      # a financing limit reached before Norway's share (care capping out)
    react_to: str = "core"            # what the policy rule reacts to: "core" (the model's pi) | "headline" (hands tied);
                                      # "headline4" | "core4": the average of the last four quarters (y/y-like)
    expect_from: str = "core"         # what expectations adapt to: "core" | "headline" (second-round effects)
    tpi: float | None = None          # the union's central bank caps a member's sovereign spread this many points above
                                      # its start (the ECB's Transmission Protection Instrument); None: not activated
    # dated policy (decisions 81 and 91): when a discretionary lever starts, years after index 0's end; None: never (the
    # triggers went with the monthly refit). From the date the stimulus runs fiscal_quarters and tapers over a year, the
    # guarantee and the cuts run on, the cuts growing with unemployment's rise, and the care build-out hires; the step
    # the date falls in counts the part of it after the date. A preset's dates by region: preset_dates(), stored in
    # results/global_crash.json; dated()
    fiscal_at: float | None = None
    care_at: float | None = None
    tariff_at: float | None = None


MODERN = Rules()
THIRTIES = Rules(name="1930s", policy="gold", anchor=0.2, pi_star=0.0, insured=False, backstop=False, support=False,
                 fiscal="austerity", tariff=15.0, tariff_q=3, kappa_1930s=True, care="cut")
ERODED = Rules(name="rules erode under pressure", anchor=0.6, backstop=False, fiscal="austerity", tariff=20.0, tariff_q=3, care="cut")
EXPANDED = Rules(name="rules expand under pressure", fiscal="none", income="guarantee", trigger=1.5)   # an income guarantee: the deficits branch
CARE = Rules(name="rules expand into care", care="expand", trigger=1.5)                # today's rules plus a funded care build-out
CARE_TAX = replace(CARE, name="care financed by labour taxes", care_finance="labour taxes")
CARE_LEVY = replace(CARE, name="care financed by a levy on AI income", care_finance="ai levy")


@dataclass
class Shock:
    """Exogenous paths, per region: equity decline (share), AI capex decline (share), extra credit losses (% of loans
    a year), each as a function of the quarter."""
    equity: dict = field(default_factory=dict)
    capex: dict = field(default_factory=dict)
    losses: dict = field(default_factory=dict)
    demand: dict = field(default_factory=dict)       # other exogenous demand level, % of GDP
    drift: dict = field(default_factory=dict)        # the displacement pace by quarter, points of the labour force a year,
                                                     # in place of the region's constant drift (a pace that rises)
    spread: dict = field(default_factory=dict)       # an exogenous premium on borrowing by quarter, points, passed to private
                                                     # borrowers (deficit and sovereign worry)
    spread0: dict = field(default_factory=dict)      # a spread already present at the start (index 0), points
    oil: dict = field(default_factory=dict)          # the energy term: the oil price by quarter, quarterly averages in the
                                                     # region's currency, index 0 = the start's quarter
    oil_before: dict = field(default_factory=dict)   # the quarter before index 0 (for crude's change into it)
    rate: dict = field(default_factory=dict)         # the policy rate as set, by step, % (Rules.policy "path": decision 83)
    runs: dict = field(default_factory=dict)         # the bank runs' measured path by step, where one exists (decision 92:
                                                     # 1929-33, the money stock's fall over its largest), in place of the
                                                     # model's stress in the money channel; 1 = all capital lost
    push: dict = field(default_factory=dict)         # inflation already in the pipeline at the start, by step, points a
                                                     # year, added to core inflation (outlook/code/outlook.py: each region's
                                                     # measured core inflation above or below what the model's expectations
                                                     # give at the start, fading at its measured pace); none: the model before
    shares_answer: bool = False                      # share prices also answer the run's own output (Common.share_answer),
                                                     # on top of `equity`, which then holds the unwinding alone (decision
                                                     # 99). Off where `equity` is a measured fall, which holds both


def ramp(total: float, start: int, quarters: int, n: int, hold: bool = True) -> np.ndarray:
    x = np.zeros(n)
    for k in range(n):
        f = min(max((k - start + 1) / quarters, 0.0), 1.0)
        x[k] = total * f if (hold or k < start + quarters) else 0.0
    return x


def pulse(total_pct_loans: float, start: int, quarters: int, n: int, dt: float = DT) -> np.ndarray:
    """`quarters` steps of dt from `start` (the name kept from the quarterly model)."""
    x = np.zeros(n)
    x[start:start + quarters] = total_pct_loans / (quarters * dt)       # % of loans a year while it lasts
    return x


def energy_inflation(oil, before: float, w, passthrough: tuple, dt: float = DT) -> np.ndarray:
    """Headline minus core from crude oil, points a year, by quarter: energy's share of spending w times the pass-through of
    crude's change (quarterly averages, annualised log %) to consumer energy prices, this quarter (b0) and the next (b1).
    oil[j] is quarter j's price and `before` the quarter before index 0; w a number, or one per quarter (the share when the
    change comes). Index 0 carries the change into it only (its own lag lies before the data). At a step of dt the
    change is annualised over dt and the next quarter's pass-through comes a quarter of steps later."""
    g = (400 if dt == Q else 100 / dt) * np.diff(np.log(np.concatenate([[float(before)], np.asarray(oil, float)])))
    w = np.broadcast_to(np.asarray(w, float), g.shape)
    b0, b1 = passthrough
    e = b0 * w * g
    L = quarter_steps(dt)
    e[L:] += b1 * w[:-L] * g[:-L]
    return e


def energy_paths(oil, before: float, g: Region, n: int, dt: float = DT) -> tuple:
    """The energy term for region g: headline minus core (points a year) and the rise in consumers' energy bill since the
    start, % of GDP (consumption's share of GDP x energy's share of spending x consumer energy prices' log change)."""
    e = energy_inflation(np.asarray(oil, float)[:n], before, g.energy_weight, g.energy_pass, dt)
    bill = np.zeros(n)
    bill[1:] = g.consumption_share * np.cumsum(e[1:]) * dt
    return e, bill


# ------------------------------------------------------------------ the step (decision 80)
# The per-step coefficients are stated and fitted for a quarter. At another step each is carried over so that it does
# over a quarter what it did: a share per quarter (a gap closed, jobs turned structural, the willing hired, the gold
# standard's drift, the anchor's weight) compounds; a persistence (the gap's, the rate's smoothing) is taken to the power
# of the step; the rate transmission keeps its long-run effect on the gap and the Phillips slope its long-run effect on
# inflation, given the anchor. What the model counts in quarters (a stimulus's two years, the year it tapers over, the
# four quarters a rule can average, the quarter tariffs or a gold defence arrive in) is counted in steps. At a quarter
# every coefficient is returned untouched, so the quarterly model is the one fitted. A different step is a refit with
# these equations, not a rewrite. The anchor's compounding and the Phillips slope's carrying over belong to expectations
# on the last step's inflation; on a year's window (Common.expect_over, decision 87) the quarter's anchor and slope hold
# at any step, and simulate uses them (T10).
def per_step(share_q: float, dt: float) -> float:
    """A share per quarter as the same pace over a step of dt years: 1 - (1 - s)^(dt / Q)."""
    return share_q if dt == Q else 1 - (1 - share_q) ** (dt / Q)


def persist(a_q: float, dt: float) -> float:
    """A persistence per quarter over a step of dt years: a^(dt / Q)."""
    return a_q if dt == Q else a_q ** (dt / Q)


def quarter_steps(dt: float) -> int:
    """Steps in a quarter (1 at a quarter, 3 at a month)."""
    return 1 if dt == Q else int(round(Q / dt))


def year_steps(dt: float) -> int:
    return 4 if dt == Q else int(round(1 / dt))


def step_index(k_q: int, dt: float) -> int:
    """The step at which a quarter index begins to act: quarter k_q runs from (k_q - 1) quarters after index 0's end."""
    return k_q if dt == Q else (k_q - 1) * quarter_steps(dt) + 1


def step_common(cm: Common, dt: float) -> Common:
    if dt == Q:
        return cm
    a1 = persist(cm.a1, dt)
    return replace(cm, a1=a1, a_r=cm.a_r * (1 - a1) / (1 - cm.a1), smooth=persist(cm.smooth, dt),
                   care_hire=per_step(cm.care_hire, dt), f_speed=per_step(cm.f_speed, dt),
                   cap_speed=per_step(cm.cap_speed, dt),
                   rebuild=per_step(cm.rebuild, dt), fill_speed=per_step(cm.fill_speed, dt))


def step_region(g: Region, dt: float) -> Region:
    return g if dt == Q else replace(g, speed=per_step(g.speed, dt), eta=per_step(g.eta, dt))


def step_rules(rl: Rules, dt: float) -> Rules:
    if dt == Q:
        return rl
    return replace(rl, anchor=per_step(rl.anchor, dt), tariff_q=step_index(rl.tariff_q, dt),
                   gold_hike=tuple((step_index(q, dt), pts) for q, pts in rl.gold_hike),
                   fiscal_quarters=rl.fiscal_quarters * quarter_steps(dt))


def phillips_step(kappa: float, anchor_q: float, dt: float) -> float:
    """The Phillips slope at a step of dt: kappa x anchor_step / anchor, so that a gap held moves inflation as far in
    the long run (dt / Q when expectations are fully adaptive)."""
    if dt == Q:
        return kappa
    return kappa * (per_step(anchor_q, dt) / anchor_q if anchor_q > 0 else dt / Q)


def after(at: float | None, k: int, dt: float) -> float:
    """The share of step k (from (k - 1) dt to k dt after index 0's end) that lies after the date `at`, years."""
    return min(max((k * dt - at) / dt, 0.0), 1.0)


# ------------------------------------------------------------------ the simulation
def support_rate(g: Region, rl: Rules) -> float:
    """The share of a lost wage public support replaces under the rules: the region's replacement rate at the rules'
    level, never above 1; none without support."""
    if not rl.support:
        return 0.0
    return g.replacement if rl.support_level == 1.0 else min(g.replacement * rl.support_level, 1.0)


def wave_weights(g: Region, rl: Rules, cm: Common, waves: Waves) -> dict | None:
    """Under the split: a recession's usual job-loss mix by group, and each group's weight per point of unemployment
    for spending (lost net pay), bank losses (debt, taken proportional to pay) and an income guarantee (pay) — relative
    to that mix, so a recession's usual unemployment weighs what the fit assumed. None in the uniform case."""
    if not waves.split:
        return None
    rep = support_rate(g, rl)
    z = sum(g.groups[q] * cm.beta[q] for q in GROUPS)
    mix = {q: g.groups[q] * cm.beta[q] / z for q in GROUPS}
    rep_q = {q: rep * min(1.0, g.benefit_cap / g.premium[q]) for q in GROUPS}
    net = {q: g.premium[q] * (1 - rep_q[q]) for q in GROUPS}
    net_mix = sum(mix[q] * net[q] for q in GROUPS)
    pay_mix = sum(mix[q] * g.premium[q] for q in GROUPS)
    w_care = g.premium["in_person"]          # what the displaced earn in care: service and care workers' pay (ISCO 5)
    if net_mix > 0:
        per = lambda x: x / net_mix * (1 - rep)  # noqa: E731
    else:                                    # support replaces every wage in full (a level that reaches the whole wage
        per = lambda x: x / pay_mix          # under a cap that binds no group): the weights' limit as it nears that
    return {"mix": mix, "rep": rep_q, "spend": {q: per(net[q]) for q in GROUPS},
            "pay": {q: g.premium[q] / pay_mix for q in GROUPS}, "w_care": w_care,
            # in care's existing jobs: the displaced's pay gap plus the care pay of the person who would have been
            # hired instead, and who stays out of work — their whole previous pay, with no support
            "spend_trend": {q: per(g.premium[q]) for q in GROUPS},
            # in newly funded care jobs: the pay gap only
            "spend_care": {q: per(max(g.premium[q] - w_care, 0.0)) for q in GROUPS},
            "pay_care": {q: max(g.premium[q] - w_care, 0.0) / pay_mix for q in GROUPS}}


ABSORBED = (("cognitive", "s_cog", "at_cog", "ax_cog"), ("physical", "s_phys", "at_phys", "ax_phys"))


def robots(k: int, waves: Waves, dt: float = DT) -> float:
    """The share of physical work robotics can take at step k (1 in the uniform case)."""
    if not waves.split:
        return 1.0
    t = k * dt
    if waves.robot_ramp <= 0:
        return float(t >= waves.robot_lag)
    return min(max((t - waves.robot_lag) / waves.robot_ramp, 0.0), 1.0)


def displaced(o: dict, j: int, g: Region, w: dict) -> dict:
    """Points of unemployment above the start at quarter j, by group: the structural additions by wave, plus the
    cyclical part in a recession's usual mix."""
    struct = {"cognitive": o["s_cog"][j], "in_person": 0.0, "physical": o["s_phys"][j]}
    cy = o["u"][j] - o["u_star"][j]
    if cy >= 0:
        return {q: struct[q] + w["mix"][q] * cy for q in GROUPS}
    st = sum(struct.values())
    f = max(o["u"][j] - g.u0 + o["out"][j], 0.0) / st if st > 1e-12 else 0.0
    return {q: struct[q] * f for q in GROUPS}


def source_room(o: dict, j: int, g: Region, cm: Common, source: str) -> float:
    """What a source of finance can pay for at quarter j, % of GDP a year (unlimited when borrowing)."""
    if source == "labour taxes":
        # the highest take on a wage base the displaced have left (pay-weighted), less what labour already pays
        return cm.tax_max * (1 - o["pay_weighted"][j] / 100) - g.labour_tax
    if source == "ai levy":
        lost = sum((o[s][j] + o[at][j] + o[ax][j]) * g.premium[q] for q, s, at, ax in ABSORBED)
        return cm.ai_levy * cm.labour_share * lost
    return float("inf")


def financing_room(o: dict, j: int, g: Region, rl: Rules, cm: Common) -> float:
    """What the build-out's source can pay for at quarter j, % of GDP a year (unlimited when borrowing)."""
    return source_room(o, j, g, cm, rl.care_finance)


def simulate(regions: dict, rules: dict, shock: Shock, cm: Common = Common(), n: int = 24, active=None,
             waves: Waves = UNIFORM, dt: float = DT) -> dict:
    """regions: {code: Region}; rules: {code: Rules}; active: regions simulated (others held at zero gap); dt: the step,
    years (the shock's paths are by step; the coefficients are a quarter's, carried over by step_common and the rest)."""
    active = active or list(regions)
    names = list(regions)
    Y = year_steps(dt)
    anchor_q = {r: rules[r].anchor for r in names}             # the quarter's anchor, for the Phillips slope
    cm = step_common(cm, dt)
    regions = {r: step_region(g, dt) for r, g in regions.items()}
    rules = {r: step_rules(rl, dt) for r, rl in rules.items()}
    drift_gold = per_step(0.25, dt)
    out = {r: {k: np.zeros(n) for k in ("y", "u", "u_star", "pi", "P", "Pexp", "i", "k", "s", "D", "stress", "stim",
                                        "d_wealth", "d_capex", "d_unemp", "d_relief", "d_debt", "d_credit", "d_money",
                                        "d_trade", "d_fiscal", "d_income", "loss", "deficit_extra", "s_cog", "s_phys", "pay_weighted",
                                        "at_cog", "at_phys", "ax_cog", "ax_phys", "d_care", "care_cost", "care",
                                        "debt_extra", "premium", "d_fin", "room", "out",
                                        "pi_h", "e_pi", "e_bill", "d_energy", "sov", "d_rate", "cap", "eq", "dividend")} for r in names}
    W = {r: wave_weights(regions[r], rules[r], cm, waves) for r in names}
    for r in names:
        g, rl = regions[r], rules[r]
        o = out[r]
        o["u"][0] = o["u_star"][0] = g.u0
        o["pi"][0] = g.pi0
        o["pi_h"][0] = g.pi0
        o["P"][0] = o["Pexp"][0] = 1.0
        o["i"][0] = g.i0
        o["k"][0] = g.bank_capital
        o["s"][0] = 0.0
        o["care"][0] = g.care_share
        if r in shock.spread0:                      # a spread already present at the start
            o["s"][0] = shock.spread0[r]
        o["sov"][0] = g.sov0
        if g.sov_debt > 0:                          # its sovereign's spread above its calm level, passed to borrowers
            o["s"][0] += g.sov_pass * (g.sov0 - g.sov_calm)
        if r in shock.oil:                          # the energy term: headline minus core, and the energy bill
            o["e_pi"][:], o["e_bill"][:] = energy_paths(shock.oil[r], shock.oil_before[r], g, n, dt)
            if g.pi_h0 is not None:
                o["pi_h"][0] = g.pi_h0

    def partner(r, q):
        """Whether q is another member of region r's currency union."""
        return bool(regions[r].union) and q != r and q in regions and regions[q].union == regions[r].union

    def inside(r):
        """The share of region r's exports that go to the other members of its union (no tariffs inside it)."""
        return sum(v for q, v in regions[r].trade.items() if partner(r, q))

    L_exp = max(int(round(cm.expect_over / dt)), 1)

    def neutral(r):
        return cm.r_star if regions[r].r_star is None else regions[r].r_star

    def expected(r, k):
        rl = rules[r]
        src = out[r]["pi_h"] if rl.expect_from == "headline" else out[r]["pi"]
        if cm.expect_over > 0:                      # the average of the past expect_over years; before the start, index 0's.
            # The quarter's anchor at any step: on a window of fixed length the equation is a level equation in an
            # annualised rate, its memory the window (counted in steps), so the anchor needs no carrying over; the
            # per-step anchor (decision 80) belongs to the last step's form only, and on the window made a month's
            # expectations several times as persistent as a quarter's (found 2026-10-27, decision 87)
            a = anchor_q[r]
            return a * rl.pi_star + (1 - a) * (sum(src[max(j, 0)] for j in range(k - L_exp, k)) / L_exp)
        return rl.anchor * rl.pi_star + (1 - rl.anchor) * src[k - 1]

    def seen(r, k):
        """The inflation the policy rule reacts to (core, the model's pi; headline when the rules say hands are tied)."""
        rl, o = rules[r], out[r]
        if rl.react_to in ("headline4", "core4"):   # a year's average; before the start, index 0's (y/y)
            src = o["pi_h"] if rl.react_to == "headline4" else o["pi"]
            return sum(src[max(j, 0)] for j in range(k - Y, k)) / Y
        return (o["pi_h"] if rl.react_to == "headline" else o["pi"])[k - 1]

    for k in range(1, n):
        rate = {}                                   # a currency union: one rate on its members' size-weighted readings
        for u in {regions[r].union for r in names if regions[r].union}:
            m = [r for r in names if regions[r].union == u and r in active and rules[r].policy == "taylor"]
            wt = sum(regions[r].size for r in m)
            if not m or wt <= 0:
                continue
            lead = rules[u] if u in m else rules[m[0]]
            avg = lambda f: sum(regions[q].size * f(q) for q in m) / wt  # noqa: E731
            rs = cm.r_star if all(regions[q].r_star is None for q in m) else avg(neutral)
            target = (rs + avg(lambda q: expected(q, k)) + cm.phi_pi * (avg(lambda q: seen(q, k)) - lead.pi_star)
                      + cm.phi_y * avg(lambda q: out[q]["y"][k - 1]))
            rate[u] = max(min(regions[q].floor for q in m), cm.smooth * out[m[0]]["i"][k - 1] + (1 - cm.smooth) * target)
        for r in names:
            g, rl, o = regions[r], rules[r], out[r]
            if r not in active:
                o["u"][k], o["u_star"][k], o["pi"][k], o["i"][k], o["k"][k] = g.u0, g.u0, g.pi0, g.i0, g.bank_capital
                o["pi_h"][k] = g.pi0
                o["care"][k] = g.care_share
                o["P"][k] = o["P"][k - 1] * (1 + g.pi0 / 100 * dt)
                o["Pexp"][k] = o["P"][k]
                continue
            pis = rl.pi_star
            pie = expected(r, k)
            # policy (on core inflation, the model's pi; on headline when the rules say hands are tied; a union's rate)
            if rl.policy == "taylor":
                if g.union in rate:
                    i = rate[g.union]
                else:
                    target = neutral(r) + pie + cm.phi_pi * (seen(r, k) - pis) + cm.phi_y * o["y"][k - 1]
                    i = max(g.floor, cm.smooth * o["i"][k - 1] + (1 - cm.smooth) * target)
            elif rl.policy == "path":               # the rate as the central bank set it (an episode's measured rate)
                i = float(shock.rate[r][k])
            else:                                   # gold: rates drift down only as far as the market takes them; no reflation
                i = max(0.0, o["i"][k - 1] - drift_gold * max(o["i"][k - 1] - 1.0, 0.0))
                # and never below the rule's rate: a passive central bank is not the easier one while prices rise
                target = neutral(r) + pie + cm.phi_pi * (seen(r, k) - pis) + cm.phi_y * o["y"][k - 1]
                i = max(i, cm.smooth * o["i"][k - 1] + (1 - cm.smooth) * target)
                for (q, pts) in rl.gold_hike:
                    if k == q:
                        i += pts
            o["i"][k] = i
            rgap = i - pie - neutral(r)
            # demand levels (% of GDP)
            eq = shock.equity.get(r, np.zeros(n))[k]
            if shock.shares_answer:                 # what is left answers the economy, on last step's output
                eq = 1 - (1 - eq) * np.exp(cm.share_answer / 100 * o["y"][k - 1])
            o["eq"][k] = eq
            cx = shock.capex.get(r, np.zeros(n))[k]
            d_wealth = -cm.wealth_mpc * g.equity_wealth * eq * 100
            d_capex = -g.ai_capex * cx
            rep = support_rate(g, rl)
            if W[r] is None:
                d_unemp = -(cm.mpc_u - cm.mpc_rep) * cm.labour_share * max(o["u"][k - 1] - g.u0 + o["out"][k - 1], 0.0) * (1 - rep)
                owed = max(o["u"][k - 1] - g.u0 + o["out"][k - 1], 0.0) * max(rl.guarantee - rep, 0.0)
            else:
                du = displaced(o, k - 1, g, W[r])
                lost = sum(du[q] * W[r]["spend"][q] for q in GROUPS)
                lost += sum(o[at][k - 1] * W[r]["spend_trend"][q] + o[ax][k - 1] * W[r]["spend_care"][q] for q, _, at, ax in ABSORBED)
                d_unemp = -(cm.mpc_u - cm.mpc_rep) * cm.labour_share * lost
                owed = sum(du[q] * W[r]["pay"][q] * max(rl.guarantee - W[r]["rep"][q], 0.0) for q in GROUPS)
            # a funded care build-out buys care: its pay and other costs are output (its jobs are counted directly below)
            built = o["ax_cog"][k - 1] + o["ax_phys"][k - 1]
            d_care = cm.labour_share * W[r]["w_care"] * built / cm.care_labour_cost if W[r] is not None else 0.0
            if W[r] is not None:
                o["care_cost"][k] = cm.labour_share * (W[r]["w_care"] * built / cm.care_labour_cost
                                                       - sum(o[ax][k - 1] * g.premium[q] * W[r]["rep"][q] for q, _, _, ax in ABSORBED))
            # how the build-out is paid for: what a source cannot cover is borrowed
            cost = max(o["care_cost"][k], 0.0)
            room = financing_room(o, k - 1, g, rl, cm) if W[r] is not None else float("inf")
            covered = min(cost, max(room, 0.0))
            o["room"][k] = room
            d_fin = -(cm.mpc_taxed - cm.mpc_rep) * covered if rl.care_finance == "labour taxes" else 0.0
            o["d_fin"][k] = d_fin
            # relief to floating-rate borrowers: the rate their debt pays (repricing over cm.reprice years: the policy
            # rate's average over them, the months before the start at i_norm) against the rate it paid before the start
            norm = g.i0 if g.i_norm is None or cm.reprice <= 0 else g.i_norm          # off: from the start's rate
            paid = i
            if cm.reprice > 0:
                L = max(int(round(cm.reprice / dt)), 1)
                paid = (sum(o["i"][j] for j in range(max(1, k - L + 1), k + 1)) + max(L - k, 0) * norm) / L
            d_relief = (cm.mpc_b - cm.mpc_rep) * g.floating * g.hh_debt / 100 * (norm - paid)
            if cm.dd_sat is None:
                d_debt = -cm.debt_deflation * g.priv_debt / 100 * max(o["Pexp"][k - 1] / o["P"][k - 1] - 1, 0.0) * 100
            else:                                   # levelling off (decision 92): the same slope at a small shortfall
                short = max(o["Pexp"][k - 1] / o["P"][k - 1] - 1, 0.0)
                d_debt = -cm.debt_deflation * g.priv_debt / 100 * cm.dd_sat * (1 - np.exp(-short / cm.dd_sat)) * 100
            d_credit = -cm.a_s * o["s"][k - 1]
            # bank runs (deposits uninsured): spending lost with the money stock, by the capital lost, or where measured
            # by the runs' own path (Shock.runs: 1929-33's money stock, decision 92)
            d_money = 0.0 if rl.insured else -cm.money * (shock.runs[r][k - 1] if r in shock.runs else o["stress"][k - 1])
            partners = {q: out[q]["y"][k - 1] for q in names}
            # the rest of the world's gap: the size-weighted gap of the regions outside the region and its currency
            # union (its own left out: with it, a region's own slump came back to it as its partners', decision 91; its
            # union partners too, whose trade is in spill, so the union's halves nest the one union, E2)
            wo = sum(regions[q].size for q in names if q != r and not partner(r, q))
            partners["RoW"] = (sum(regions[q].size * partners[q] for q in names if q != r and not partner(r, q)) / wo
                               if wo > 0 else 0.0)
            if rl.tariff_at is None:
                tariff = rl.tariff if k >= rl.tariff_q else 0.0
                tariff_up = tariff if k == rl.tariff_q else 0.0             # the step it arrives in
            else:                                   # dated: from the day, the step counting the part after it
                tariff = rl.tariff * after(rl.tariff_at, k, dt)
                tariff_up = tariff - rl.tariff * after(rl.tariff_at, k - 1, dt)
            # a tariff point cuts exports about a point (short-run trade elasticity ~1); imports fall too, so only part
            # of it (tariff_net, uncertainty and broken supply chains) is lost to demand rather than switched home.
            # Exports inside a union pay none (the EU's single market: decision 70); rl.tariff is on the rest. And a
            # union partner's slump reaches a member only as far as it differs from the member's own: each part keeps
            # the whole's own dynamics, which held the union's internal trade (so a shock to all of it moves it as the
            # one region did, E2), while a shock to one part spills over to the other
            spill = sum(g.trade[q] * (partners[q] - o["y"][k - 1] if partner(r, q) else partners[q]) for q in g.trade)
            d_trade = g.exports * (cm.trade_elasticity * spill - cm.tariff_net * tariff * (1 - inside(r)))
            unemp_up = o["u"][k - 1] - g.u0
            d_fiscal = d_income = 0.0
            if rl.fiscal_at is not None:            # dated: from the day on, the step counting the part after it
                f = after(rl.fiscal_at, k, dt)
                if rl.fiscal == "stimulus":         # full for the programme from the day, tapered over a year
                    since = (k - 1) * dt - rl.fiscal_at
                    years = rl.fiscal_quarters * dt
                    d_fiscal = 0.8 * g.stimulus * f * min(max(years + 1.0 - since, 0.0), 1.0)
                elif rl.fiscal == "fill":           # raised by part of what output is short, lowered when it is over
                    d_fiscal = max(o["d_fiscal"][k - 1] - cm.fill_speed * f * o["y"][k - 1], 0.0)
                elif rl.fiscal == "austerity":
                    d_fiscal = -0.8 * min(0.5 * max(unemp_up, 0.0) / 5, 2.0) * f
                spent = d_fiscal / 0.8              # on borrowed money, or saved: of a krona of it 0.8 is demand
                if rl.income == "guarantee":
                    d_income = (cm.mpc_u - cm.mpc_rep) * cm.labour_share * owed * f
                    due = cm.labour_share * owed * f
                    if rl.guarantee_finance != "borrowing":
                        # its source pays what it can, after a care build-out on the same source; the rest is borrowed.
                        # Taxes on labour cost the spending of those who pay them, as for care; a levy on AI's income
                        # costs none (its owners spend as the representative household does)
                        left = source_room(o, k - 1, g, cm, rl.guarantee_finance)
                        if rl.care_finance == rl.guarantee_finance:
                            left -= covered
                        paid_for = min(due, max(left, 0.0))
                        if rl.guarantee_finance == "labour taxes":
                            d_fin -= (cm.mpc_taxed - cm.mpc_rep) * paid_for
                            o["d_fin"][k] = d_fin
                        due -= paid_for
                    spent += due
                elif rl.income == "dividend":       # rent, moved from those who own it to everyone alike: nothing borrowed
                    land = rl.capture * cm.land_rent * f
                    ai = 0.0
                    if rl.dividend_base == "rent":
                        left = source_room(o, k - 1, g, cm, "ai levy")
                        if rl.care_finance == "ai levy":        # a care build-out on the same levy draws first
                            left -= covered
                        ai = rl.capture * max(left, 0.0) * f
                    o["dividend"][k] = land + ai
                    d_income = (cm.mpc_all - cm.mpc_land) * land + (cm.mpc_all - cm.mpc_rep) * ai
                o["deficit_extra"][k] = spent
            d_other = shock.demand.get(r, np.zeros(n))[k]
            D = d_wealth + d_capex + d_unemp + d_relief + d_debt + d_credit + d_money + d_trade + d_fiscal + d_income + d_other + d_care + d_fin
            if r in shock.oil:                      # the energy bill: a tax on consumers' other spending
                o["d_energy"][k] = -g.energy_income * o["e_bill"][k]
                D += o["d_energy"][k]
            if cm.a_f > 0:                          # rate-sensitive spending, toward its level at this real rate
                o["d_rate"][k] = o["d_rate"][k - 1] + cm.f_speed * (-cm.a_f * rgap - o["d_rate"][k - 1])
                D += o["d_rate"][k]
            capacity = r in shock.oil and cm.cap_oil > 0
            if capacity:                            # oil idles capacity: output lost that does not lower inflation
                o["cap"][k] = o["cap"][k - 1] + cm.cap_speed * (cm.cap_oil * o["e_bill"][k] - o["cap"][k - 1])
                D -= o["cap"][k]
            for key, v in (("d_wealth", d_wealth), ("d_capex", d_capex), ("d_unemp", d_unemp), ("d_relief", d_relief),
                           ("d_debt", d_debt), ("d_credit", d_credit), ("d_money", d_money), ("d_trade", d_trade), ("d_fiscal", d_fiscal),
                           ("d_income", d_income),
                           ("d_care", d_care)):
                o[key][k] = v
            o["D"][k] = D
            y = cm.a1 * o["y"][k - 1] - cm.a_r * rgap + D - cm.a1 * o["D"][k - 1]
            y = max(y, -60.0)
            o["y"][k] = y
            k0 = cm.kappa_1930 if rl.kappa_1930s else cm.kappa
            kap = k0 if cm.expect_over > 0 else phillips_step(k0, anchor_q[r], dt)   # the slope as the anchor: decision 87
            # inflation answers the gap against capacity: the measured gap plus the capacity oil has idled
            pi = pie + kap * (y + o["cap"][k] if capacity else y) + (0.03 * tariff_up) / dt
            if r in shock.push:                     # the inflation in the pipeline at the start (Shock.push)
                pi += float(shock.push[r][k])
            o["pi"][k] = pi
            o["pi_h"][k] = pi + o["e_pi"][k] if r in shock.oil else pi
            o["P"][k] = o["P"][k - 1] * (1 + pi / 100 * dt)
            o["Pexp"][k] = o["Pexp"][k - 1] * (1 + pis / 100 * dt)
            # unemployment: the drift and adoption in recessions act only on work that can be automated at the time
            ap = robots(k, waves, dt)
            if W[r] is None:
                m_drift = m_eta = 1.0
            else:
                sh, mix = g.groups, W[r]["mix"]
                m_drift = (sh["cognitive"] + sh["physical"] * ap) / (sh["cognitive"] + sh["physical"])
                m_eta = (mix["cognitive"] + mix["physical"] * ap) / (mix["cognitive"] + mix["physical"])
            add_eta = g.eta * m_eta * max(o["u"][k - 1] - o["u_star"][k - 1], 0.0)
            add_drift = (shock.drift[r][k] if r in shock.drift else g.drift) * m_drift * dt
            # structural displacement: the exit share leaves the labour force, the rest stays unemployed
            x = g.exit_share
            add = min(add_eta + add_drift, max(45.0 - o["u_star"][k - 1] - o["out"][k - 1], 0.0))    # structural non-employment <= 45
            o["u_star"][k] = o["u_star"][k - 1] + (1 - x) * add
            o["out"][k] = o["out"][k - 1] + x * add
            o["s_cog"][k], o["s_phys"][k] = o["s_cog"][k - 1], o["s_phys"][k - 1]
            if W[r] is not None and add_eta + add_drift > 0:
                inc = o["u_star"][k] - o["u_star"][k - 1] + o["out"][k] - o["out"][k - 1]     # after the cap
                p_eta = mix["physical"] * ap / (mix["cognitive"] + mix["physical"] * ap)
                p_drift = sh["physical"] * ap / (sh["cognitive"] + sh["physical"] * ap)
                dp = inc * (add_eta * p_eta + add_drift * p_drift) / (add_eta + add_drift)
                o["s_cog"][k] += inc - dp
                o["s_phys"][k] += dp
            # care takes in the displaced: at its trend pace (jobs that exist anyway) unless the rules cut it, plus a
            # funded build-out under "expand"; limited by the pace, by who moves (the gate), and by the ceiling
            for _, _, at, ax in ABSORBED:
                o[at][k], o[ax][k] = o[at][k - 1], o[ax][k - 1]
            # care's level (% of employment): its trend and any build-out, together never past the ceiling
            ceiling = cm.care_ceiling if rl.care_cap is None else rl.care_cap
            grow = 0.0 if rl.care == "cut" else min(g.care_trend * dt, max(ceiling - o["care"][k - 1], 0.0))
            o["care"][k] = o["care"][k - 1] + grow
            if W[r] is not None and waves.absorb and rl.care != "cut":
                weight = {q: o[s][k] * g.gate[q] for q, s, _, _ in ABSORBED}
                pool = sum(weight.values())
                potential = cm.care_hire * pool
                a_t = max(min(grow, potential), 0.0)   # a care sector that is shrinking (France, 2019-25) takes in nobody
                a_x = 0.0
                hire = 0.0 if rl.care_at is None else after(rl.care_at, k, dt)
                if rl.care == "expand" and hire > 0:
                    built = o["ax_cog"][k - 1] + o["ax_phys"][k - 1]
                    per_point = cm.labour_share * (W[r]["w_care"] / cm.care_labour_cost
                                                   - sum(weight[q] / pool * g.premium[q] * W[r]["rep"][q] for q, _, _, _ in ABSORBED)) if pool > 0 else 1.0
                    afford = financing_room(o, k - 1, g, rl, cm) / per_point - built if per_point > 0 else float("inf")
                    a_x = max(min(rl.care_pace * dt * hire, potential - a_t, ceiling - o["care"][k], afford), 0.0)
                o["care"][k] += a_x
                if pool > 0:
                    for q, s, at, ax in ABSORBED:
                        f = weight[q] / pool
                        o[s][k] -= (a_t + a_x) * f
                        o[at][k] += a_t * f
                        o[ax][k] += a_x * f
                    o["u_star"][k] -= (1 - x) * (a_t + a_x)
                    o["out"][k] -= x * (a_t + a_x)
            # Okun's law for the rest of output: the build-out's own jobs are counted directly
            target = max(o["u_star"][k] - g.okun * (y - d_care), 1.5)
            o["u"][k] = min(o["u"][k - 1] + g.speed * (target - o["u"][k - 1]), 50.0 - o["out"][k])
            if W[r] is None:
                debt_up = max(o["u"][k] - g.u0 + o["out"][k], 0.0)
            else:
                du = displaced(o, k, g, W[r])
                debt_up = sum(du[q] * W[r]["pay"][q] for q in GROUPS)     # debts taken proportional to pay
                debt_up += sum((o[at][k] + o[ax][k]) * W[r]["pay_care"][q] for q, _, at, ax in ABSORBED)
            o["pay_weighted"][k] = debt_up
            # banks
            loss = cm.loss_base + cm.loss_u * debt_up + cm.loss_y * max(-y, 0.0) + shock.losses.get(r, np.zeros(n))[k]
            o["loss"][k] = loss
            kk = o["k"][k - 1] - (loss - cm.loss_base) * g.loans / 100 * dt
            if rl.backstop:                         # with the state behind them banks earn and raise capital back
                kk += cm.rebuild * max(g.bank_capital - o["k"][k - 1], 0.0)
            if g.sov_debt > 0 and k >= 2:           # the banks' holdings of their sovereign, marked to its spread
                kk -= g.sov_banks * g.sov_mtm * (o["sov"][k - 1] - o["sov"][k - 2]) / 100
            recap = 0.0
            if rl.backstop:
                recap = max(rl.capital_floor * g.bank_capital - kk, 0.0)
                kk = max(kk, rl.capital_floor * g.bank_capital)
            o["k"][k] = max(kk, 0.0)
            o["stress"][k] = max(0.0, 1.0 - o["k"][k] / g.bank_capital)
            # the shared risk mood: the size-weighted bank stress of the regions outside the region and its union (its
            # own left out: it is in sigma, fitted with the mood off, decision 91; its union partners' too, as for trade)
            mood = cm.global_mood * sum(regions[q].size * out[q]["stress"][k - 1] for q in names
                                        if q != r and not partner(r, q))
            s = cm.sigma * o["stress"][k] + mood
            if rl.backstop:
                s = min(s, g.spread_cap)
            # the price of the debt a guarantee and a borrowed build-out add, passed to private borrowers
            cost = max(o["care_cost"][k], 0.0)
            borrowed = o["deficit_extra"][k] + (cost if rl.care_finance == "borrowing" else max(cost - max(o["room"][k], 0.0), 0.0))
            # with its sovereign modelled, recapitalising the banks is public debt (the doom loop's bank-to-state leg)
            o["debt_extra"][k] = o["debt_extra"][k - 1] + borrowed * dt + (recap if g.sov_debt > 0 else 0.0)
            slope = g.debt_slope_crisis if o["stress"][k] > cm.stress_crisis else g.debt_slope
            o["premium"][k] = slope / 100 * o["debt_extra"][k] / 10
            if g.sov_debt > 0:                      # the sovereign's spread: at the start, plus the price of the debt added
                sov = g.sov0 + o["premium"][k] + (shock.spread[r][k] if r in shock.spread else 0.0)
                if rl.tpi is not None:              # the union's central bank caps it (the ECB's TPI)
                    sov = min(sov, g.sov0 + rl.tpi)
                o["sov"][k] = sov
                s += g.sov_pass * (sov - g.sov_calm)
            else:
                s += o["premium"][k]
                if r in shock.spread:
                    s += shock.spread[r][k]
            o["s"][k] = s
            o["stim"][k] = d_fiscal
    return out


def summary(out: dict, regions: dict, horizon_q: int | None = None, dt: float = DT) -> dict:
    """A run's outcomes as quarterly readings (to_quarters: the quarter's average of its months at a month's step), over
    the first `horizon_q` quarterly indices (all: None); the "_quarter" fields count quarterly indices."""
    out = quarterly_out(out, dt)
    res = {}
    for r, o in out.items():
        n = len(o["y"]) if horizon_q is None else horizon_q
        res[r] = {"gap_min": round(float(o["y"][:n].min()), 2), "gap_min_quarter": int(np.argmin(o["y"][:n])),
                  "unemployment_max": round(float(o["u"][:n].max()), 2), "structural_unemployment_end": round(float(o["u_star"][n - 1]), 2),
                  "inflation_min": round(float(o["pi"][:n].min()), 2), "inflation_max": round(float(o["pi"][:n].max()), 2),
                  "price_level_end": round(float(o["P"][n - 1]), 3), "bank_capital_lost_max": round(float(o["stress"][:n].max()), 3),
                  "spread_max": round(float(o["s"][:n].max()), 2), "quarters_at_floor": int(sum(o["i"][:n] <= regions[r].floor + 1e-9)),
                  "policy_min": round(float(o["i"][:n].min()), 2), "no_bottom": bool(o["y"][:n].min() <= -59.99),
                  "guarantee_cost_max_pct_gdp": round(float(o["deficit_extra"][:n].max()), 2),
                  "unemployment_max_quarter": int(np.argmax(o["u"][:n])),
                  "unemployment_year2": round(float(o["u"][min(8, n - 1)]), 2),
                  "displaced_cognitive_end": round(float(o["s_cog"][n - 1]), 2), "displaced_physical_end": round(float(o["s_phys"][n - 1]), 2),
                  "pay_weighted_rise_max": round(float(o["pay_weighted"][:n].max()), 2),
                  "absorbed_into_existing_care_jobs_end": round(float(o["at_cog"][n - 1] + o["at_phys"][n - 1]), 2),
                  "absorbed_into_new_care_jobs_end": round(float(o["ax_cog"][n - 1] + o["ax_phys"][n - 1]), 2),
                  "absorbed_physical_share_end": round(float((o["at_phys"][n - 1] + o["ax_phys"][n - 1])
                                                             / max(o["at_cog"][n - 1] + o["at_phys"][n - 1] + o["ax_cog"][n - 1] + o["ax_phys"][n - 1], 1e-12)), 3),
                  "care_share_end": round(float(o["care"][n - 1]), 2),
                  "care_cost_max_pct_gdp": round(float(o["care_cost"][:n].max()), 2),
                  "debt_added_end_pct_gdp": round(float(o["debt_extra"][n - 1]), 2),
                  "out_of_labour_force_end": round(float(o["out"][n - 1]), 2),
                  "not_working_rise_max": round(float((o["u"][:n] - regions[r].u0 + o["out"][:n]).max()), 2),
                  "debt_premium_max_bp": round(float(100 * o["premium"][:n].max()), 1),
                  "financing_room_start_pct_gdp": None if not np.isfinite(o["room"][1]) else round(float(o["room"][1]), 2),
                  "financing_room_end_pct_gdp": None if not np.isfinite(o["room"][n - 1]) else round(float(o["room"][n - 1]), 2),
                  "sovereign_spread_max": round(float(o["sov"][:n].max()), 2)}
    w = {r: regions[r].size for r in out}
    tot = sum(w.values())
    nn = len(out["US"]["y"]) if horizon_q is None else horizon_q
    res["four_weighted_gap_min"] = round(float(min(sum(w[r] * out[r]["y"][k] for r in out) / tot for k in range(nn))), 2)
    return res


# ------------------------------------------------------------------ the regions today (2026) and the US of 1929 / 2007
def yoy(s: pd.Series, periods: int) -> float:
    return float((s.iloc[-1] / s.iloc[-1 - periods] - 1) * 100)


def regions_today() -> dict:
    """The regions at the start (index 0, 2026Q3), measured on the dated vintage in cache/start/ (vintage.py; its manifest
    names each source) where a public series exists: unemployment, the policy rate and core inflation (the model's pi
    is core: the 2007-10 fit targets core PCE) for the US, the euro area and Sweden, and US household equity over GDP (Fed
    Z.1); household and private debt from BIS (FRED; the BIS itself for France and the rest of the euro area); France
    and the rest of the union split from the euro area by difference (decision 70). Approximate and stated: sizes, Okun
    slopes and speeds, the other regions' equity wealth and build-out, bank capital and loans, trade, China's start."""
    import vintage
    end = pd.Period(START, "Q").end_time                   # index 0 is measured on data to the end of its quarter
    at = lambda sid: vintage.read(sid).loc[:end]  # noqa: E731
    v = lambda sid: float(at(sid).iloc[-1])  # noqa: E731
    cn_cpi = fred("CHNCPIALLMINMEI")
    last = lambda sid: float(fred(sid).iloc[-1])  # noqa: E731
    se = json.load(open(os.path.join(ROOT, "results", "households.json"), encoding="utf-8"))["sweden_start"]
    sw_cyc = json.load(open(os.path.join(ROOT, "results", "demand.json"), encoding="utf-8"))["sweden_cycle"]
    z1, gdp = at("BOGZ1LM153064475Q"), at("GDP")
    q = min(z1.index[-1], gdp.index[-1])
    us_equity = float(z1[q] / 1000 / gdp[q])                    # Z.1 levels in millions, GDP in billions (annual rate)
    # France and the rest of the euro area (decision 70): Eurostat's unemployment, the rest of the union by difference
    # (August, the last month both have); France's core HICP, the rest's by France's weight in the euro area's HICP
    # (approximate: the headline basket's weight, applied to the euro area-19 core); the BIS's credit, the rest by GDP
    # weights; the two sizes the euro area's quarter of the four economies split by GDP (2025)
    fu, eu, fn, en = (at(x) for x in ("FR_UNEMPLOYMENT", "EA21_UNEMPLOYMENT", "FR_UNEMPLOYED", "EA21_UNEMPLOYED"))
    mq = min(x.index[-1] for x in (fu, eu, fn, en))
    rest_u = float((en[mq] - fn[mq]) / (en[mq] / eu[mq] - fn[mq] / fu[mq]))
    gfr, gea = at("FR_GDP_MEUR"), at("EA21_GDP_MEUR")
    y_ = min(gfr.index[-1], gea.index[-1])
    share_fr = float(gfr[y_] / gea[y_])
    w_fr = v("FR_HICP_WEIGHT") / 1000
    fr_pi = vintage.yoy(at("FR_HICP_CORE"))
    rest_pi = (vintage.yoy(at("00XEFDEZ19M086NEST")) - w_fr * fr_pi) / (1 - w_fr)
    rest = lambda xm, fr: (v(xm) - share_fr * v(fr)) / (1 - share_fr)  # noqa: E731
    sov = (at("FRGVB10Y") - at("DEGVB10Y")).dropna()                      # France's ten-year over Germany's, daily
    fr_banks = 100 * v("FR_MFI_GOV_SECURITIES") / float(gfr[y_])
    us = Region("US", 0.44, v("UNRATE"), v("DFF"), vintage.yoy(at("PCEPILFE")), 0.0, 0.6, US_SPEED, 0.35, last("QUSHAM770A"),
                last("QUSPAM770A"), 0.10, us_equity, 1.5, 8.0, 45.0, 0.11,
                {"EA": 0.155, "FR": 0.025, "CN": 0.07, "SE": 0.005, "RoW": 0.745}, 2.5, 3.0, 0.05, 1.0)
    # the rest of the union: its exports now include those to France (about 4% of its GDP: approximate)
    ea = Region("EA", round(0.25 * (1 - share_fr), 4), rest_u, v("ECBDFR"), rest_pi, -0.5, 0.4, 0.35,
                0.60, rest("XM_BIS_HH", "FR_BIS_HH"), rest("XM_BIS_PNF", "FR_BIS_PNF"), 0.40, 0.6, 0.3, 10.0, 90.0, 0.246,
                {"US": 0.168, "FR": 0.16, "CN": 0.067, "SE": 0.034, "RoW": 0.571}, 1.5, 3.0, 0.03, 0.5, union="EA")
    # France (approximate and stated: mortgages almost all fixed, so a small floating share; the big banks' CET1 about
    # EUR 0.4tn, loans to households and firms about GDP; exports a third of GDP, about half of them to the rest of the
    # union; a smaller discretionary response under the EU's excessive deficit procedure; half of its sovereign's spread
    # rise passed on to private borrowers; the banks' holdings about seven years' duration, 40% of them at market value)
    fr = Region("FR", round(0.25 * share_fr, 4), float(fu[mq]), v("ECBDFR"), fr_pi, -0.5, 0.4, 0.35, 0.65, v("FR_BIS_HH"),
                v("FR_BIS_PNF"), 0.05, 0.6, 0.3, 13.0, 100.0, 0.32, {"US": 0.08, "EA": 0.47, "SE": 0.01, "CN": 0.04, "RoW": 0.40},
                1.0, 3.0, 0.03, 0.5, union="EA", sov0=float(sov.iloc[-1]),
                sov_calm=float(sov.loc["2025-07-01":"2026-06-30"].mean()), sov_debt=v("FR_GOV_DEBT"), sov_banks=fr_banks,
                sov_pass=0.5, sov_mtm=7 * 0.4)
    sw = Region("SE", 0.01, v("SEUNRATE"), v("SECBREPOEFF"), vintage.yoy(at("00XEFDSEM086NEST")), -0.5, 0.4, 0.4, 0.65,
                last("QSEHAM770A"), last("QSEPAM770A"), se["floating_share"], 1.4, 0.4, 15.0, 130.0, 0.50,
                {"US": 0.09, "EA": 0.355, "FR": 0.045, "CN": 0.04, "RoW": 0.47}, 2.0, 3.0, 0.03, 0.6)
    cn = Region("CN", 0.30, 5.2, 1.4, yoy(cn_cpi, 12), 0.0, 0.25, 0.3, 0.15, last("QCNHAM770A"), last("QCNPAM770A"),
                0.8, 0.3, 1.0, 20.0, 180.0, 0.19, {"US": 0.15, "EA": 0.13, "FR": 0.02, "SE": 0.005, "RoW": 0.695}, 3.0, 1.5, 0.04, 0.8)
    # the two-wave split: occupations and pay measured (exposure.py); where support stops rising, approximate — the US
    # (half of pay up to state maxima, near 0.9 of average pay), the euro area (Germany's ceiling near 1.8, France's
    # far higher, Italy's and Spain's below average: about 1.5 weighted), Sweden (the unemployment fund's cap sits near
    # 0.85 of average pay, but most white-collar workers carry union income insurance above it for the first months:
    # 1.5), China (support too thin for a cap to matter). Since France is its own region (decision 70): France 3.0 (its
    # cap sits far above average pay), the rest of the union 1.3
    fin = json.load(open(os.path.join(ROOT, "results", "financing.json"), encoding="utf-8"))
    tax = {r: v["labour_taxes_pct_gdp"] for r, v in fin["labour_taxes"]["regions"].items()}
    sl = fin["borrowing"]["slopes"]
    own = sl["own central bank 2010-24"]["long_rate"]["bp_per_10_points_net_debt"]       # China: taken as own central bank
    euro = (sl["euro area 2010-24"]["long_rate"]["bp_per_10_points_net_debt"], sl["euro area crisis 2010-13"]["long_rate"]["bp_per_10_points_net_debt"])
    slope = {"US": (own, own), "SE": (own, own), "CN": (own, own), "EA": euro, "FR": euro}
    # the US build-out and where its displaced go, measured (decoupling.py); the other regions' approximate, as stated
    dec = json.load(open(os.path.join(ROOT, "results", "decoupling.json"), encoding="utf-8"))
    us_capex = max(dec["ai_build_out"]["net_above_2015_22_trend_pts"], 0.0)
    us_exit = min(max(dec["where_the_displaced_go"]["prime_age_25_54"]["since_the_employment_peak"]["exit_share"], 0.0), 1.0)
    us = replace(us, ai_capex=us_capex, exit_share=us_exit)
    exj = json.load(open(os.path.join(ROOT, "results", "exposure.json"), encoding="utf-8"))
    ex, cr = exj["regions"], exj["care"]["regions"]
    caps = {"US": 0.9, "EA": 1.3, "FR": 3.0, "SE": 1.5, "CN": 1.0}
    regs = {r: replace(g, groups=ex[r]["share"], premium=ex[r]["premium"], benefit_cap=caps[r], care_share=cr[r]["care_share_pct"],
                       care_trend=cr[r]["care_trend_pts_a_year"], gate=cr[r]["gate"], labour_tax=tax[r],
                       debt_slope=slope[r][0], debt_slope_crisis=slope[r][1])
            for r, g in (("US", us), ("EA", ea), ("FR", fr), ("SE", sw), ("CN", cn))}
    # relief's norm (decision 85): each central bank's rate averaged over the year to the start (the vintage, daily);
    # China's stated start has none. The neutral rate (decisions 88 and 91): HLW's latest estimate (2026Q2) for the US
    # and the euro area, France with it (one rate); Sweden the euro area's (no estimate for Sweden, as for 1990); China
    # the model's (none)
    import episodes as ep
    yr = lambda sid: float(at(sid).loc[end - pd.DateOffset(years=1):end].mean())  # noqa: E731
    h = ep.hlw().loc[:pd.Period(START, "Q")].iloc[-1]
    norms = {"US": yr("DFF"), "EA": yr("ECBDFR"), "FR": yr("ECBDFR"), "SE": yr("SECBREPOEFF")}
    stars = {"US": float(h["US"]), "EA": float(h["EA"]), "FR": float(h["EA"]), "SE": float(h["EA"])}
    regs = {r: replace(g, i_norm=norms.get(r), r_star=stars.get(r)) for r, g in regs.items()}
    return {**regs, "_notes": {"SE_okun_measured_on_growth_changes": sw_cyc["okun"], "SE_start": se,
                               "neutral_rate_HLW_quarter": str(h.name)}}


def us_1929(cm_okun: float) -> Region:
    return Region("US", 1.0, 3.2, 5.0, 0.0, 0.0, cm_okun, US_SPEED, 0.0, 70.0, 150.0, 0.2, 0.8, 0.0, 12.0, 60.0, 0.05,
                  {"EA": 0.3, "CN": 0.0, "SE": 0.0, "RoW": 0.7}, 0.0, 99.0, 0.0, 0.0)


def us_2007(cm_okun: float) -> Region:
    return Region("US", 1.0, 4.8, 4.25, 2.2, 0.125, cm_okun, US_SPEED, 0.35, 98.0, 170.0, 0.25, 1.4, 0.0, 10.0, 65.0, 0.11,
                  {"EA": 0.2, "CN": 0.05, "SE": 0.005, "RoW": 0.745}, 2.5, 3.0, 0.0, 0.0)


def passive(r: str) -> Region:
    return Region(r, 0.0, 5.0, 2.0, 2.0, 0.0, 0.4, 0.5, 0.5, 50, 100, 0.3, 0.5, 0.0, 10, 80, 0.1, {"US": 1.0}, 0, 3, 0, 0)


LEBERGOTT = {1929: 3.2, 1930: 8.7, 1931: 15.9, 1932: 23.6, 1933: 24.9}     # US unemployment, % (the standard series)


def years_after_q(q0: str, day: str) -> float:
    """Years from the end of quarter `q0` (a quarterly run's index 0) to the day `day`: a lever's date."""
    return (pd.Timestamp(day) - pd.Period(q0, "Q").end_time.normalize()).days / 365.25


def _quarterly_episode(regs: dict, rules: dict, sh: Shock, cm: Common, n: int) -> dict:
    """A quarterly run of a US episode as code/episodes.py runs the monthly ones: the US's own trade and exports off (its
    partners are passive and its exports measured, so its own slump would come back to it as theirs, and a tariff's
    export loss would count twice) and the shared mood off (its bank stress would count twice), at a quarter's step
    (decision 91: until 2026-10-28 the quarterly fit ran with both on)."""
    regs = {**regs, "US": replace(regs["US"], trade={}, exports=0.0)}
    return simulate(regs, rules, sh, replace(cm, global_mood=0.0), n, active=["US"], dt=Q)["US"]


def run_1929(cm: Common, okun: float, impulse: float = 0.0) -> dict:
    """1929Q3-1933Q4 by quarter (index 0 the end of 1929Q3), the quarterly check of the monthly fit (the fit's own episode
    is episodes.e1929, by month on the NBER's Dow-Jones index): the 1930s' rules dated as in the episode (Smoot-Hawley 17
    June 1930, the gold defence in 1931Q4, the Revenue Act 6 June 1932); the Dow as first stylised (-40% by Nov 1929,
    -86% by mid-1932); 1930's spending collapse; exports measured, on the calendar (before 2026-10-28 read a quarter
    early); Smoot-Hawley's switch from imports to home goods (its export loss is in the measured exports)."""
    n = 18
    us = us_1929(okun)
    regs = {"US": us, "EA": passive("EA"), "SE": passive("SE"), "CN": passive("CN")}
    rl = replace(THIRTIES, gold_hike=((9, 2.0),), tariff_at=years_after_q("1929Q3", "1930-06-17"),
                 fiscal_at=years_after_q("1929Q3", "1932-06-06"))
    conf = np.array([-impulse * max(0.0, 1 - max(k - 2, 0) / 8) if k >= 1 else 0.0 for k in range(n)])
    e, g = fred("EXPGSCA"), fred("GDPCA")
    ex = {d.year: float((e[d] - e.iloc[0]) / g.iloc[0] * 100) for d in e.index if d.year <= 1934}
    tq = 1929.75 + np.arange(n) * Q
    exq = np.interp(tq, [y + 0.5 for y in sorted(ex)], [ex[y] for y in sorted(ex)])
    switch = (1 - Common().tariff_net) * rl.tariff * us.exports * np.array(
        [after(rl.tariff_at, k, Q) if k >= 1 else 0.0 for k in range(n)])
    sh = Shock(equity={"US": np.minimum(ramp(0.40, 1, 1, n) + ramp(0.45, 3, 10, n), 0.86)},
               demand={"US": conf + exq + switch})
    return _quarterly_episode(regs, {r: rl for r in regs}, sh, cm, n)


def demand_2007(n: int = 13) -> dict:
    """run_2007's exogenous demand levels, % of GDP, each with the sign of its own measured change (a fall is a drag):
    housing wealth -30% (x1.5 GDP, 0.05 a krona a year) staying down; the housebuilding collapse, measured as residential
    investment's share of GDP from 2007Q4 on (FRED PRFI / GDP); the rest of the world's slump, measured as US real exports
    against 2007Q4, % of 2007Q4 GDP (FRED EXPGSC1 / GDPC1). check_global_crash S1 tests the signs."""
    house = -0.05 * 1.5 * ramp(0.30, 1, 6, n) * 100
    res = fred("PRFI") / fred("GDP").reindex(fred("PRFI").index) * 100
    res = res.loc["2007-10-01":].values[:n]
    build = res - res[0]           # entered as -(res - res[0]), a stimulus, until 2026-10-26 (STATE Log 40-41)
    ex = ((fred("EXPGSC1") - fred("EXPGSC1").loc["2007-10-01"]) / fred("GDPC1").loc["2007-10-01"] * 100).loc["2007-10-01":].values[:n]
    return {"housing wealth": house, "housebuilding": build, "exports": ex}


def run_2007(cm: Common, okun: float, drop: tuple = ()) -> dict:
    """2007Q4-2010Q4 by quarter (index 0 the end of 2007Q4), the quarterly check of the monthly fit: today's rules, the
    stimulus dated at the Recovery Act (17 February 2009), the era's neutral rate and the year-before funds rate (as the
    episode), equity -50% by 2009Q1 and back to -20% by 2010Q2 (stylised), mortgage losses 3.5% of loans over two years.
    `drop`: demand_2007 components left out (check_global_crash S2)."""
    import episodes as ep
    n = 13
    us = replace(us_2007(okun), i_norm=ep.year_before(ep.monthly("FEDFUNDS"), "2007-12"), r_star=ep.r_star("US", "2007-12"))
    regs = {"US": us, "EA": passive("EA"), "SE": passive("SE"), "CN": passive("CN")}
    rl = replace(MODERN, fiscal_at=years_after_q("2007Q4", "2009-02-17"))
    eq = np.interp(np.arange(n), [0, 5, 10, 12], [0.0, 0.5, 0.2, 0.2])
    dem = sum(v for k, v in demand_2007(n).items() if k not in drop)
    sh = Shock(equity={"US": eq}, losses={"US": pulse(3.5, 2, 8, n, Q)}, demand={"US": dem})
    return _quarterly_episode(regs, {r: rl for r in regs}, sh, cm, n)


def _q(sid: str) -> pd.Series:
    """A FRED series as quarterly averages, indexed by quarter."""
    s = fred(sid)
    return s.groupby(s.index.to_period("Q")).mean()


def run_2000(cm: Common, okun: float) -> dict:
    """2000Q1-2003Q4 by quarter (index 0 the end of 2000Q1), the quarterly check of the held-out dot-com bust: today's
    rules, the stimulus dated at the 2001 tax cut (7 June 2001), the era's neutral rate and the year-before funds rate;
    US household equity (Fed Z.1) as the fall from 2000Q1; equipment investment's share of GDP and real exports against
    2000Q1 as demand levels. Start values measured (FRED): unemployment, the funds rate, core PCE inflation, household
    debt (CMDEBT) and private non-financial debt (BIS QUSPAM770A), equity wealth and exports over GDP."""
    import episodes as ep
    n, q0 = 16, pd.Period("2000Q1", "Q")
    gdp, z1 = _q("GDP"), _q("BOGZ1LM153064475Q")
    core = _q("PCEPILFE")
    hh = _q("CMDEBT")[q0] / 1000                            # Z.1 levels are in millions; GDP in billions
    us = Region("US", 1.0, float(_q("UNRATE")[q0]), float(_q("DFF")[q0]), float((core[q0] / core[q0 - 4] - 1) * 100), 0.0, okun,
                US_SPEED, 0.35, float(hh / gdp[q0] * 100), float(_q("QUSPAM770A")[q0]),
                0.25, float(z1[q0] / 1000 / gdp[q0]), 0.0, 10.0, 65.0, float(_q("EXPGSC1")[q0] / _q("GDPC1")[q0]),
                {"EA": 0.2, "CN": 0.02, "SE": 0.005, "RoW": 0.775}, 2.5, 3.0, 0.0, 0.0,
                i_norm=ep.year_before(ep.monthly("DFF"), "2000-03"), r_star=ep.r_star("US", "2000-03"))
    regs = {"US": us, "EA": passive("EA"), "SE": passive("SE"), "CN": passive("CN")}
    rl = replace(MODERN, fiscal_at=years_after_q("2000Q1", "2001-06-07"))
    qs = [q0 + k for k in range(n)]
    eq = np.maximum(1 - np.array([z1[q] for q in qs]) / z1[q0], 0.0)
    eqp = _q("Y033RC1Q027SBEA") / gdp * 100
    x, g = _q("EXPGSC1"), _q("GDPC1")
    dem = np.array([eqp[q] - eqp[q0] for q in qs]) + np.array([(x[q] - x[q0]) / g[q0] * 100 for q in qs])
    return _quarterly_episode(regs, {r: rl for r in regs}, Shock(equity={"US": eq}, demand={"US": dem}), cm, n)


# ------------------------------------------------------------------ the presets' dates (decisions 81 and 91)
# The page's and the stored scenarios' rule sets, by name. Each preset's discretionary levers start on dates by region:
# the months its triggers fired in its central run (trigger_dates), set by main at the stored fit and kept in
# results/global_crash.json ("preset_dates"); every run of a preset then has its levers on those dates, whatever the bust
PRESETS = {"modern rules": MODERN, "rules expand under pressure": EXPANDED, "rules expand into care": CARE,
           "care financed by labour taxes": CARE_TAX, "care financed by a levy on AI income": CARE_LEVY,
           "rules erode under pressure": ERODED, "the 1930s' rules": replace(THIRTIES, tariff=20.0, pi_star=2.0)}
CENTRAL_WAVES = Waves(split=True, robot_lag=2.0, absorb=True)     # the page's central run: robotics two years out


def dated(rules, dates: dict) -> dict:
    """Rules by region with their discretionary levers on the dates `dates` ({region: years after index 0's end or
    None}): the fiscal response (stimulus, guarantee or cuts) and a care build-out. `rules`: one Rules for every region,
    or {region: Rules}."""
    rl = rules if isinstance(rules, dict) else {r: rules for r in dates}
    return {r: replace(rl[r], fiscal_at=None if rl[r].fiscal == rl[r].income == "none" else d,
                       care_at=d if rl[r].care == "expand" else None) for r, d in dates.items()}


def trigger_dates(regions: dict, rules, shock: Shock, cm: Common, n: int, dt: float = DT,
                  waves: Waves = CENTRAL_WAVES, active=None) -> dict:
    """When the rules' discretionary levers start, by region (decision 91; `rules` one Rules or {region: Rules}): the first
    step at which the region's unemployment has risen its rules' `trigger` points above its start, as the triggered model before 2026-10-28 started them,
    found in the order the regions reach it, each pass run with the dates already found (so the earlier responses'
    spillovers count): years after index 0's end, as Rules.fiscal_at and care_at read them (the step's whole length on,
    as a trigger fired). None where a region does not reach it in the run. Used to set the presets' dates and the
    case's; the model itself has no triggers."""
    rl = rules if isinstance(rules, dict) else {r: rules for r in regions}
    dates = {r: None for r in regions}
    while True:
        o = simulate(regions, dated(rl, dates), shock, cm, n, waves=waves, dt=dt, active=active)
        first = {}
        for r in (active or regions):
            if dates[r] is not None or (rl[r].fiscal == rl[r].income == "none" and rl[r].care != "expand"):
                continue
            ks = [k for k in range(1, n) if o[r]["u"][k - 1] - regions[r].u0 >= rl[r].trigger]
            if ks:
                first[r] = ks[0]
        if not first:
            return dates
        k0 = min(first.values())
        for r, k in first.items():
            if k == k0:
                dates[r] = (k0 - 1) * dt


def preset_dates(cm: Common, regions: dict, n: int | None = None, dt: float = DT) -> dict:
    """Every preset's dates at its central run: the dot-com-sized bust on its measured path from the central day (delay
    0), drift and adoption as stored, robotics two years out, care absorbing (the page's default settings), at the
    model's step, to 2032Q2."""
    n = months(24) if n is None else n
    return {name: trigger_dates(regions, rl, ai_shock(n, dt=dt), cm, n, dt) for name, rl in PRESETS.items()}


# ------------------------------------------------------------------ the AI crash
# the bust's sizes: the fall in household equity at the trough as first built (the US 0.40; since 2026-10-26 the US
# follows its measured 2000-02 fall, -44.7%, and the other regions keep these ratios to it: approximate, stated); the
# share of the above-trend build-out lost as first built (since 2026-10-26 the measured share, 76% at most); losses on
# AI-related lending, % of loans in all (assumed, not measured: the 2000-02 C&I charge-off excess came to 3.8% of C&I
# loans, and the model's own loss rule already produces most of a recession's bank losses: run_2000 made 2.05% of loans
# at the quarterly fit, about 1.8% at the monthly one)
BUST_EQUITY = {"US": 0.40, "EA": 0.25, "FR": 0.25, "SE": 0.30, "CN": 0.25}
BUST_CAPEX = 0.6
BUST_LOSSES = {"US": 1.5, "EA": 0.5, "FR": 0.5, "SE": 0.5, "CN": 1.0}
Q0_2000 = pd.Period("2000Q1", "Q")                                # the quarter of the 2000 equity peak (10 Mar 2000)
WINDOW_2000 = 24                                                  # 2000Q1-2005Q4: household equity back to its peak


@functools.lru_cache(maxsize=1)
def bust_2000() -> dict:
    """The legs of the 2000-02 bust, measured, by quarters k from the quarter of the equity peak (k = 0 = 2000Q1),
    k = 0 .. 23 (to 2005Q4; after it 2007's bust would enter the window), each normalised so that its largest value in
    the window is 1, the measured levels beside them (ai_shock runs on those; 2026-10-26, STATE Logs 42-44):
      equity  US household corporate equities, directly and indirectly held (Fed Z.1, BOGZ1LM153064475Q, end of quarter):
              the fall from 2000Q1, floored at zero (a fall from the peak; no rise above it); trough at k = 10 (2002Q3),
              -44.7%; back at the peak by 2005Q4;
      capex   the build-out as decoupling.py measures it (information processing equipment, software, power and
              communication structures, less imports of computers; BEA) over GDP, above its 1990-94 linear trend: the
              share of 2000Q1's excess lost (negative while it still grows: growing for three quarters, above the peak
              quarter's level for four; 76% lost at most, nineteen quarters after the peak);
      losses  the C&I loan charge-off rate above its 1997-99 mean (the Fed Board's release, all banks, SA; FRED
              CORBLACBS), as weights summing to one; peak at k = 10.
    The measured levels are returned beside the shapes (check_global_crash B1 recomputes them from the cache), and with
    them the fall as it would have been with output holding its 2000Q1 level against capacity (GDPC1, GDPPOT), at
    SHARE_ANSWER per cent for each point (decision 99): the unwinding, which is what a run of ai_shock takes as given."""
    qs = [Q0_2000 + k for k in range(WINDOW_2000)]
    qd = lambda sid, end=False: (lambda s: s.groupby(s.index.to_period("Q")).last() if end  # noqa: E731
                                 else s.groupby(s.index.to_period("Q")).mean())(fred(sid))
    z = qd("BOGZ1LM153064475Q", True)
    eq = np.array([max(0.0, 1 - float(z[q] / z[Q0_2000])) for q in qs])
    out_gap = (qd("GDPC1") / qd("GDPPOT") - 1) * 100
    answer = np.array([SHARE_ANSWER / 100 * float(out_gap[q] - out_gap[Q0_2000]) for q in qs])       # below zero in a slump
    gdp = qd("GDP")
    net = sum(sign * qd(sid) / gdp * 100 for sid, sign in (("Y034RC1Q027SBEA", 1), ("B985RC1Q027SBEA", 1),
                                                          ("W003RC1Q027SBEA", 1), ("B852RC1Q027SBEA", -1))).dropna()
    yr = net.groupby(net.index.year).mean().loc[1990:1994]
    slope, icpt = np.polyfit(yr.index.values.astype(float), yr.values, 1)
    gap = np.array([float(net[q] - (slope * (q.year + (q.quarter - 1) / 4 + 0.125) + icpt)) for q in qs])
    cx = 1 - gap / gap[0]
    ci = qd("CORBLACBS")
    base = float(ci[(ci.index >= pd.Period("1997Q1", "Q")) & (ci.index <= pd.Period("1999Q4", "Q"))].mean())
    ex = np.array([max(0.0, float(ci[q]) - base) for q in qs])
    return {"equity": eq / eq.max(), "capex": cx / cx.max(), "losses": ex / ex.sum(),
            "measured": {"equity_fall": eq, "equity_unwinding": 1 - (1 - eq) / np.exp(answer), "capex_share_lost": cx, "chargeoff_excess": ex, "capex_excess_2000Q1": float(gap[0]),
                         "chargeoff_base_1997_99": base}}


def _on(arr: np.ndarray, onset: float, n: int, speed: float, after: float) -> np.ndarray:
    """A measured level path from index `onset` (k = 0 there; it may be fractional, for a peak inside a quarter), time
    running `speed` times as fast, linearly between quarters; before the onset 0, after the window `after`."""
    k = (np.arange(n) - onset) * speed
    out = np.interp(k, np.arange(len(arr)), arr, left=0.0, right=after)
    return np.where(k < 0, 0.0, out)


def _spread(w: np.ndarray, onset: float, n: int, speed: float) -> np.ndarray:
    """Weights summing to one (each measured quarter's flow), spread over steps from `onset` at `speed` (measured
    quarters a step) through their cumulative path, so that the total is kept whatever the onset and the speed (exactly
    the weights at an integer onset and speed 1 at a quarter's step). Step i takes the flow between the level paths'
    readings at steps i - 1 and i (_on reads measured quarter (i - onset) x speed at step i, the flow of quarter m running
    from m - 1 to m), so the flows keep to the level paths' clock at any step and speed (before 2026-10-28, at a month,
    two months late, and at a speed other than one off the levels' clock: found by review, decision 91)."""
    cum = np.concatenate([[0.0], np.cumsum(w)])
    c = lambda x: np.interp(x, np.arange(len(cum)), cum, left=0.0, right=float(cum[-1]))  # noqa: E731
    i = np.arange(n)
    return c((i - onset) * speed + 1) - c((i - 1 - onset) * speed + 1)


def ai_shock(n: int, scale: float = 1.0, speed: float = 1.0, delay: float = 0, shape: str = "2000",
             dt: float = DT) -> Shock:
    """A dot-com-sized bust of the AI build-out, from the quarter of the peak (index 1 + delay; `delay` may be
    fractional): US household equity on the unwinding part of its measured 2000-02 fall (-37% at the trough, ten quarters
    after the peak, then recovering; bust_2000), the other regions at the first build's ratios to the US, and on top of
    it, in every region, shares answering the run's own output (Shock.shares_answer, decision 99: in 2000-02 the rest of
    the 45% lost); the build-out losing its
    measured share of the excess above trend (still growing for three quarters, 76% lost at most); losses on AI-related
    lending (private credit and its bank lenders) of BUST_LOSSES, assumed, spread on the measured path of 2000-02's bank
    losses. All times `scale`; `speed` runs the path faster. Since 2026-10-26 (STATE Logs 42-44). shape="ramp": the bust
    as first built (2026-09-24 to 2026-10-26): equity (US -40%, of which the unwinding's share is given: -33%) and the build-out (60%) down in a straight line over
    4 / speed quarters from 1 + delay and held there for good, the losses spread evenly over 8 / speed quarters from
    2 + delay. The delay and the path are in quarters at every step: at a step of dt the paths are by step, the measured
    one read at each step's end (index 1 + delay quarters is the end of the peak's quarter), the ramp's quarters counted
    in steps (decision 80)."""
    eq, ls = BUST_EQUITY, BUST_LOSSES
    m = bust_2000()["measured"]
    if shape == "ramp":
        given = float(m["equity_unwinding"].max() / m["equity_fall"].max())     # the part that is the unwinding
        qf, ql = max(1, round(4 / speed)), max(2, round(8 / speed))
        L = quarter_steps(dt)
        s0, s1 = step_index(1 + delay, dt), step_index(2 + delay, dt)
        return Shock(shares_answer=True, equity={r: ramp(scale * v * given, s0, qf * L, n) for r, v in eq.items()},
                     capex={r: ramp(scale * 0.6 * 100, s0, qf * L, n) / 100 for r in eq},
                     losses={r: pulse(scale * v, s1, ql * L, n, dt) for r, v in ls.items()})
    onset = 1 + delay if dt == Q else (1 + delay) * Q / dt                  # in steps
    sp = speed if dt == Q else speed * dt / Q                               # measured quarters a step
    e = _on(m["equity_unwinding"], onset, n, sp, 0.0)                       # US household equity's unwinding, measured
    c = _on(m["capex_share_lost"], onset, n, sp, float(m["capex_share_lost"][-1]))
    w = _spread(bust_2000()["losses"], onset, n, sp)
    return Shock(shares_answer=True, equity={r: scale * (v / eq["US"]) * e for r, v in eq.items()},
                 capex={r: scale * c for r in eq},
                 losses={r: scale * v * w / dt for r, v in ls.items()})


def scenarios(cm: Common, regions: dict, dates: dict, dt: float = DT) -> dict:
    """Three dials: the rules; displacement (the bust alone, or the bust with the paper's slow structural drift); and
    how much of each recession's job loss becomes permanent (as usual, or three times that). At the model's step, to
    2032Q2 (24 quarterly indices; at a month 70 steps); each preset's levers on its dates (`dates`, preset_dates)."""
    n = months(24) if dt != Q else 24
    runs = {}
    regs = {r: regions[r] for r in R}
    D = lambda name, rl=None: dated(PRESETS[name] if rl is None else rl, dates[name])  # noqa: E731

    def sim(rg, rules, shock, cm_, n_, waves=UNIFORM):          # the scenarios' runs, at the step
        return simulate(rg, rules, shock, cm_, n_, waves=waves, dt=dt)

    def ai_shock_(n_):
        return ai_shock(n_, dt=dt)
    rules_set = (("modern rules", PRESETS["modern rules"]), ("rules erode under pressure", PRESETS["rules erode under pressure"]),
                 ("rules expand under pressure", PRESETS["rules expand under pressure"]),
                 ("the 1930s' rules", PRESETS["the 1930s' rules"]))
    dials = (("bust only", 0.0, 1.0), ("bust + displacement", 1.0, 1.0), ("bust + displacement, recessions trigger adoption x3", 1.0, 3.0))
    waves = [("", UNIFORM)] + [(f"two waves, robotics in {lag} years", Waves(split=True, robot_lag=float(lag))) for lag in (1, 2, 3)]
    for rules_name, rl in rules_set:
        for dial, drift_mult, eta_mult in dials:
            rg = {r: replace(g, eta=g.eta * eta_mult, drift=g.drift * drift_mult) for r, g in regs.items()}
            for wl, wv in waves:
                runs[(rules_name, dial, wl)] = sim(rg, D(rules_name), ai_shock_(n), cm, n, waves=wv)
    # displacement without a bust (where the US is): the paper's drift and adoption as usual, no AI crash; the presets'
    # levers on their dates (set in the bust's central run: governments act on the dates whatever the shock)
    for rules_name in ("modern rules", "rules expand under pressure"):
        runs[(rules_name, "displacement without a bust", "")] = sim(regs, D(rules_name), Shock(shares_answer=True), cm, n)
    # care as the absorber: robotics two years out; how much care takes in is the rules' care setting (today's and the
    # guarantee's: its trend pace; eroding and 1930s rules: none; "expand into care": a funded build-out on top)
    absorb = Waves(split=True, robot_lag=2.0, absorb=True)
    wl = "two waves, robotics in 2 years, care absorbs"
    for dial, drift_mult, eta_mult in dials[1:]:
        rg = {r: replace(g, eta=g.eta * eta_mult, drift=g.drift * drift_mult) for r, g in regs.items()}
        for rules_name in ("modern rules", "rules erode under pressure", "rules expand under pressure", "rules expand into care"):
            runs[(rules_name, dial, wl)] = sim(rg, D(rules_name), ai_shock_(n), cm, n, waves=absorb)
        fast = D("rules expand into care", replace(CARE, care_pace=3.0))
        runs[("rules expand into care", dial, "two waves, robotics in 2 years, care absorbs, three points a year, no ceiling")] = \
            sim(rg, fast, ai_shock_(n), replace(cm, care_ceiling=100.0), n, waves=absorb)
        open_gate = {r: replace(g, gate={q: 1.0 for q in GROUPS}) for r, g in rg.items()}
        runs[("rules expand into care", dial, "two waves, robotics in 2 years, care absorbs, men enter care as women do")] = \
            sim(open_gate, D("rules expand into care"), ai_shock_(n), cm, n, waves=absorb)
        runs[("rules expand into care", dial, "two waves, robotics in 2 years, care absorbs, three points a year")] = \
            sim(rg, fast, ai_shock_(n), cm, n, waves=absorb)
        # the financing limit in place of the ceiling: what pays for the build-out
        for name, rl in (("rules expand into care", CARE), ("care financed by labour taxes", CARE_TAX),
                         ("care financed by a levy on AI income", CARE_LEVY)):
            rn = "care financed by borrowing" if rl is CARE else rl.name
            for pace, tag in ((1.0, ""), (3.0, ", three points a year")):
                runs[(rn, dial, "two waves, robotics in 2 years, care absorbs, financing limit" + tag)] = \
                    sim(rg, D(name, replace(rl, care_pace=pace)), ai_shock_(n), replace(cm, care_ceiling=100.0), n, waves=absorb)
    return runs


def okun_fitted(fp: dict) -> dict:
    """The regions' Okun slopes from the fit (results/episodes.json): the US's; Sweden's; the euro area's, for the rest of
    the union and France (its 2011-13 episode is the whole area); China keeps its stated slope (no episode)."""
    th = fp["fitted"]
    return {"US": th["okun_us"], "SE": th["okun_se"], "EA": th["okun_ea"], "FR": th["okun_ea"]}


def stored_model() -> tuple:
    """The model as fitted, at today's start: (common, regions with the fitted Okun slopes, the fit's record)."""
    import episodes as ep
    fp = ep.fitted()
    regions = regions_today()
    notes = regions.pop("_notes")
    ok = okun_fitted(fp)
    return ep.stored_common(fp), {r: replace(g, okun=ok.get(r, g.okun)) for r, g in regions.items()}, fp, notes


def main():
    cm, regions, fp, notes = stored_model()
    dates = preset_dates(cm, regions)
    runs = scenarios(cm, regions, dates)
    val = {k: v for k, v in fp.items() if k != "episodes"}
    val["episodes"] = {nm: {"fitted": e["fitted"], "loss": e["loss"], "rms": {t: x["rms"] for t, x in e["targets"].items()}}
                       for nm, e in fp["episodes"].items()}
    out = {"step": "month", "validation": val, "common": cm.__dict__,
           "regions": {r: {k: v for k, v in g.__dict__.items()} for r, g in regions.items()}, "notes": notes,
           "preset_dates": {name: {r: (None if d is None else {"years": d, "from": month_label(round(d / DT) + 1)})
                                   for r, d in ds.items()} for name, ds in dates.items()},
           "scenarios": {}}
    for (rn, an, wl), o in runs.items():
        out["scenarios"][f"{rn} | {an}" + (f" | {wl}" if wl else "")] = {"year4": summary(o, regions, 16), "year6": summary(o, regions)}
    json.dump(out, open(os.path.join(ROOT, "results", "global_crash.json"), "w", encoding="utf-8"), indent=1, default=str)
    print(json.dumps({k: v for k, v in out["validation"].items() if k != "episodes"}, indent=1))
    print(json.dumps(out["preset_dates"], indent=1))
    for k, v in out["scenarios"].items():
        print(k)
        for h in ("year4", "year6"):
            x6 = v[h]
            for r in R:
                x = x6[r]
                print(f"   {h} {r}: gap min {x['gap_min']} (q{x['gap_min_quarter']})  u max {x['unemployment_max']} (q{x['unemployment_max_quarter']}; yr2 {x['unemployment_year2']}; "
                      f"u* end {x['structural_unemployment_end']} = cog {x['displaced_cognitive_end']} + phys {x['displaced_physical_end']})  "
                      f"infl {x['inflation_min']}..{x['inflation_max']}  capital lost {x['bank_capital_lost_max']}  guarantee {x['guarantee_cost_max_pct_gdp']}  "
                      f"care absorbed {x['absorbed_into_existing_care_jobs_end']}+{x['absorbed_into_new_care_jobs_end']} (physical {x['absorbed_physical_share_end']}), "
                      f"care {x['care_share_end']}%, cost {x['care_cost_max_pct_gdp']}  {'NO BOTTOM' if x['no_bottom'] else ''}")
            print(f"   {h} four-weighted gap min", x6["four_weighted_gap_min"])
    figures(fp, runs, regions)


def figures(val, runs, regions):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["axes.titlesize"] = 10
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6), layout="constrained")
    fig.get_layout_engine().set(rect=(0, 0.04, 1, 0.96))
    when = lambda p: (pd.Period(p).year + (pd.Period(p).month - 0.5) / 12 if len(p) == 7 else  # noqa: E731
                      pd.Period(p).year + (pd.Period(p).quarter - 0.5) / 4 if "Q" in p else int(p) + 0.5)
    e29 = val["episodes"]["1929-33"]["targets"]
    for key, lab, c, sc in (("output", "output (1929 = 100, on a 2% trend)", "C0", 100), ("unemployment", "unemployment, %", "C2", 1),
                            ("prices", "consumer prices (Sep 1929 = 100)", "C1", 100)):
        t = e29[key]
        x = [when(p) for p in t["periods"]]
        ax[0].plot(x, [sc * v for v in t["model"]], color=c, lw=1.8, label=f"{lab}, model")
        ax[0].scatter(x[::max(1, len(x) // 12)], [sc * v for v in t["data"]][::max(1, len(x) // 12)], color=c, zorder=5, s=18)
    ax[0].set_title("US 1929-33 with the 1930s' rules, by month: model (lines) and data (dots)"); ax[0].legend(fontsize=8)
    e07 = val["episodes"]["2008-10"]["targets"]
    for key, lab, c in (("output gap", "output gap change (quarterly)", "C0"), ("unemployment", "unemployment, % (monthly)", "C1"),
                        ("core inflation", "core inflation, twelve-month % (monthly)", "C2")):
        t = e07[key]
        x = [when(p) for p in t["periods"]]
        ax[1].plot(x, t["model"], color=c, lw=1.8, label=f"{lab}, model")
        ax[1].scatter(x, t["data"], color=c, s=10, zorder=5)
    ax[1].set_title("US 2008-10 with today's rules, by month: model (lines) and data (dots)"); ax[1].legend(fontsize=8)
    fig.text(0.01, 0.005, "FRED (GDPCA, CPIAUCNS, GDPC1, GDPPOT, UNRATE, PCEPILFE); 1930-33 unemployment: Lebergott. One parameter set for "
             "every episode (code/episodes.py; all nine fitted episodes and the held-out one in figures/fig_episodes.png).", fontsize=7.5)
    fig.savefig(os.path.join(ROOT, "figures", "fig_global_crash_validation.png"), dpi=130)
    fig, ax = plt.subplots(2, len(R), figsize=(5 * len(R), 8.6), layout="constrained")
    fig.get_layout_engine().set(rect=(0, 0.03, 1, 0.97))
    cases = [("modern rules", "bust only", "-"), ("modern rules", "bust + displacement", "--"),
             ("rules expand under pressure", "bust + displacement", ":"), ("rules erode under pressure", "bust + displacement", "-.")]
    for j, r in enumerate(R):
        for (rn, an, st) in cases:
            o = runs[(rn, an, "")][r]
            t = np.arange(len(o["y"])) * DT
            ax[0, j].plot(t, o["y"], ls=st, label=f"{rn}, {an}")
            ax[1, j].plot(t, o["u"], ls=st, label=f"{rn}, {an}")
        ax[0, j].set_title(f"{r}: output against capacity, %"); ax[1, j].set_title(f"{r}: unemployment, %")
        ax[0, j].axhline(0, color="grey", lw=0.8)
    ax[0, 0].legend(fontsize=7)
    for a in ax.flat:
        a.set_xlabel("years from the bust")
    fig.text(0.01, 0.005, "global_crash.py, by month: a dot-com-shaped bust of the AI build-out in five regions (the euro area as France and the rest) linked by trade and a shared risk mood; fitted on nine crashes (code/episodes.py).", fontsize=7.5)
    fig.savefig(os.path.join(ROOT, "figures", "fig_global_crash.png"), dpi=120)
    # the two waves: today's rules, displacement and recessions triggering adoption (the labour-depression row)
    fig, ax = plt.subplots(2, len(R), figsize=(5 * len(R), 8.6), layout="constrained")
    fig.get_layout_engine().set(rect=(0, 0.03, 1, 0.97))
    rn, an = "modern rules", "bust + displacement, recessions trigger adoption x3"
    cases = [("", "every job exposed from the start", "k", "-")] + [(f"two waves, robotics in {L} years", f"two waves, robotics in {L} years", c, s)
                                                                  for L, c, s in ((1, "C0", "--"), (2, "C1", "-"), (3, "C2", ":"))]
    for j, r in enumerate(R):
        for wl, lab, c, st in cases:
            o = runs[(rn, an, wl)][r]
            t = np.arange(len(o["y"])) * DT
            ax[0, j].plot(t, o["u"], color=c, ls=st, label=lab)
            ax[1, j].plot(t, o["y"], color=c, ls=st, label=lab)
        ax[0, j].set_title(f"{r}: unemployment, %"); ax[1, j].set_title(f"{r}: output against capacity, %")
        ax[1, j].axhline(0, color="grey", lw=0.8)
    ax[0, 0].legend(fontsize=7.5)
    for a in ax.flat:
        a.set_xlabel("years from the bust")
    fig.text(0.01, 0.005, "global_crash.py, today's rules, the bust with displacement and recessions triggering adoption (x3). Two waves: cognitive work "
             "(ISCO 1-4) exposed now, physical work (6-9) once robotics arrives; in-person services (5) in neither. Occupations and pay: ILOSTAT (exposure.py).", fontsize=7.5)
    fig.savefig(os.path.join(ROOT, "figures", "fig_global_crash_waves.png"), dpi=120)
    # care as the absorber: the same row, robotics two years out
    fig, ax = plt.subplots(2, len(R), figsize=(5 * len(R), 8.6), layout="constrained")
    fig.get_layout_engine().set(rect=(0, 0.03, 1, 0.97))
    an = "bust + displacement, recessions trigger adoption x3"
    w2 = "two waves, robotics in 2 years"
    cases = [("modern rules", w2, "no absorber", "k", "-"),
             ("modern rules", w2 + ", care absorbs", "care at its trend pace (jobs that exist anyway)", "C0", "--"),
             ("rules expand into care", w2 + ", care absorbs", "a funded care build-out, a point a year, to the ceiling", "C3", "-"),
             ("rules expand into care", w2 + ", care absorbs, three points a year, no ceiling", "three points a year, no ceiling", "C3", ":"),
             ("rules expand under pressure", w2 + ", care absorbs", "an income guarantee (care at its trend pace)", "C2", "-.")]
    for j, r in enumerate(R):
        for rn, wl, lab, c, st in cases:
            o = runs[(rn, an, wl)][r]
            t = np.arange(len(o["y"])) * DT
            ax[0, j].plot(t, o["u"], color=c, ls=st, label=lab)
            ax[1, j].plot(t, o["care"], color=c, ls=st, label=lab)
        ax[1, j].axhline(Common().care_ceiling, color="grey", lw=0.8, ls="--")
        ax[0, j].set_title(f"{r}: unemployment, %"); ax[1, j].set_title(f"{r}: health and social work, % of employment (ceiling dashed)")
    ax[0, 0].legend(fontsize=7.5)
    for a in ax.flat:
        a.set_xlabel("years from the bust")
    fig.text(0.01, 0.005, "global_crash.py, the bust with displacement and recessions triggering adoption (x3), robotics two years out. Care takes in the displaced "
             "within its pace, the gate (men enter care at a quarter of women's rate) and the ceiling (Norway's 20.1% of employment). ILOSTAT (exposure.py).", fontsize=7.5)
    fig.savefig(os.path.join(ROOT, "figures", "fig_global_crash_care.png"), dpi=120)
    # the financing limit: the same row, a build-out of up to three points a year, no ceiling, three sources
    fig, ax = plt.subplots(3, len(R), figsize=(5 * len(R), 11.5), layout="constrained")
    fig.get_layout_engine().set(rect=(0, 0.025, 1, 0.975))
    wl = "two waves, robotics in 2 years, care absorbs, financing limit, three points a year"
    cases = [("modern rules", "two waves, robotics in 2 years, care absorbs", "no build-out (care at its trend)", "k", "-"),
             ("care financed by borrowing", wl, "financed by borrowing", "C0", "-"),
             ("care financed by labour taxes", wl, "financed by taxes on labour income", "C3", "--"),
             ("care financed by a levy on AI income", wl, "financed by a levy on AI income", "C2", ":")]
    for j, r in enumerate(R):
        for rn, wl_, lab, c, st in cases:
            o = runs[(rn, an, wl_)][r]
            t = np.arange(len(o["y"])) * DT
            ax[0, j].plot(t, o["u"], color=c, ls=st, label=lab)
            ax[1, j].plot(t, o["care"], color=c, ls=st, label=lab)
            if rn != "modern rules" and rn != "care financed by borrowing":
                ax[2, j].plot(t[1:], o["room"][1:], color=c, ls=st, label=f"room: {lab.split('by ')[-1]}")
            ax[2, j].plot(t[1:], o["care_cost"][1:], color=c, ls=st, lw=0.8, alpha=0.6) if rn != "modern rules" else None
        ax[1, j].axhline(Common().care_ceiling, color="grey", lw=0.8, ls="--")
        ax[2, j].axhline(0, color="grey", lw=0.8)
        ax[0, j].set_title(f"{r}: unemployment, %"); ax[1, j].set_title(f"{r}: care, % of employment (Norway dashed)")
        ax[2, j].set_title(f"{r}: room (thick) and cost (thin), % of GDP")
    ax[0, 0].legend(fontsize=7.5); ax[2, 0].legend(fontsize=7.5)
    for a in ax.flat:
        a.set_xlabel("years from the bust")
    fig.text(0.01, 0.005, "global_crash.py, the bust with displacement and recessions triggering adoption (x3), robotics two years out; a care build-out of up "
             "to three points a year with no ceiling, limited by what pays for it. Taxes on labour up to Austria's take on a shrinking wage base; a levy on half "
             "the pay the displaced lost; borrowing at the measured price of debt (financing.py).", fontsize=7.5)
    fig.savefig(os.path.join(ROOT, "figures", "fig_global_crash_financing.png"), dpi=120)


if __name__ == "__main__":
    main()
