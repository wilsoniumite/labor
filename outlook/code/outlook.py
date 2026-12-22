# outlook.py — the case: what we think is happening and where it leads, as one run of the crash engine and the runs
# around it. Written 2026-11-13 from a clean slate and restated 2026-12-21 and 22 (STATE.md): the engine is
# paths/code/global_crash.py as fitted on nine past downturns by month (since 2026-12-22 with US unemployment following
# output at the speed measured, paths decision 97); everything the case adds is an input to it, each measured or stated:
#   the start      the five economies as measured on the dated vintage (paths/cache/start, to September 2026: index 0);
#   the boom       the engine starts every economy at rest, and the United States was not: its unemployment fell from
#                  4.2% to 4.0% in the two months after the start. The boom is the demand above the engine's start that
#                  carries the run through those readings (Shock.demand; BOOM, fitted by fit_boom), fading with a
#                  half-life of a year (stated). It is read as the spending that the build-out and high share prices
#                  bring (decision 22 says how far that reading goes); output itself grows at an ordinary pace, 2.6% over
#                  the year to 2026Q3 against a median of 3.0% since 1990. The other economies get none: the case is
#                  stated for the United States;
#   inflation      where core inflation is above target it stays there while the boom lasts: the excess over what the
#                  engine's expectations give, at its latest reading (SINCE) or the start's, holds to the end of 2027
#                  (stated) and then fades at the pace each region's own excess fell from its peak to its low after it
#                  (Shock.push; "holds"). Where it is below target the engine's expectations bring it back at once, as
#                  before: the engine reads any shortfall of prices from their targeted path as a heavier real debt,
#                  which a short undershoot is not;
#   the pace       AI's net displacement of jobs starts at the most the US jobs data allow (paths/results/pace.json:
#                  the trend in prime-age non-employment since the 2024 employment peak plus two standard errors, all
#                  of it attributed to AI) and doubles every two years, up to a point of the workforce a year (stated);
#                  the other economies at the engine's ratios to the US (stated);
#   who leaves     the US share of the displaced that leaves the workforce: the middle of the three bases it has been
#                  measured from (pace.json), in place of the highest;
#   the bust       half the dot-com bust (stated), on that bust's measured path, dated from the day of this year's high
#                  in share prices (6 October 2026). In shares it is the unwinding alone: the rest of their fall answers
#                  the economy in the run itself (paths decision 99);
#   robots         not within the run (stated: they can do most physical tasks and are cost-competitive on very few);
#   policy         today's rules and no new response: central banks follow their rule, benefits are paid at today's level,
#                  failing banks are rescued, and governments add nothing. Whatever a run adds starts in each economy the
#                  month after its own unemployment has risen by the trigger in that run (global_crash.trigger_dates):
#                  governments respond to what happens in the run, not on dates fixed in another.
# A run is named by its settings. Policy is a set of switches (SWITCHES), each with a level where it has one: the central
# bank's rule, how firmly inflation is expected to return to target, bank rescues and deposit insurance, unemployment
# benefits and their level; what governments spend once unemployment has risen by a trigger (a stimulus, spending sized
# to what output is short, or cuts); what they pay people beside it (an income guarantee, or a dividend from the rent of
# land, or of land and AI's income); tariffs (their level, by whom, from when), care (as usual, cut, or built out) and
# how a guarantee or a build-out is paid for (borrowing, a tax on wages, a levy on AI's income). BUNDLES are the
# responses the runs are named by; the engine's own presets are reproduced exactly (PRESET_OF, check L1). Inflation is a
# setting too (INFLATIONS): holding while the boom lasts and then fading as measured (the case), fading from now, staying
# where it is, or a second wave (stated).
# The runs around the case change one setting at a time; the page's settings (the watcher's web/model_export.py) are
# the same ones.
#
# Run from outlook/:  python code/outlook.py
# Out: results/outlook.json

from __future__ import annotations

import datetime as dt
import json
import math
import os
import statistics
import sys
from dataclasses import replace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PATHS = os.path.join(os.path.dirname(ROOT), "paths")
sys.path.insert(0, os.path.join(PATHS, "code"))
import global_crash as gc  # noqa: E402
import vintage  # noqa: E402

SET = "2026-12-22"                     # the day the case was set (first on 2026-11-13; restated on the data since)
DT = gc.DT                             # the engine's step: a month
N = gc.months(24)                      # 70 steps: index 0 the start (the end of September 2026) .. 69 (the end of June 2032)
LATEST = 13                            # the last quarter a bust may peak in (2029Q4), as an index
# the months a run's average share out of work is read over: the downturn and what follows it, the same in every run. A
# reading on one date misleads between policies: a two-year stimulus has run out by mid-2032, a guarantee has not
AVERAGE = ("2028-01", "2032-06")
SE_BAR = 0.6                           # Sweden's unemployment signal: the watcher's rule for it, points (the US's is 0.5)
PEAK, PEAK_2000 = "2026-10-06", "2000-03-10"     # this year's high in the Nasdaq and the S&P 500; the Nasdaq's in 2000
DAYS_Q = 365.25 / 4
TARGET = 2.0                           # the inflation target the excess is measured against, % (every region's pi_star)
CEILING = 1.0                          # the most the pace reaches, points of the US workforce a year (stated)
# the pace's options: (key, years in which it doubles; None: it does not grow)
PACES = (("none", None), ("seen", None), ("central", 2.0), ("fast", 1.0))
# core inflation by region on the vintage (the engine's pi is core): the series its excess's fading is measured on
CORE = {"US": "PCEPILFE", "EA": "00XEFDEZ19M086NEST", "FR": "FR_HICP_CORE", "SE": "00XEFDSEM086NEST"}
ADOPTIONS = {"1": 1.0, "2": 2.0, "3": 3.0}
ROBOTS = {"0": 0.0, "1": 1.0, "2": 2.0, "3": 3.0, "never": 99.0}
# what has been measured since the start (index 0, the end of September 2026), on the data published by SET: the
# months of US unemployment the boom is fitted to, and the latest twelve-month rate of core inflation
SINCE = {"US": {"unemployment": {"2026-10": 4.1, "2026-11": 4.0},      # BLS, 6 November and 4 December 2026
                "core_inflation": ("2026-10", 3.26),                    # BEA, 25 November 2026: PCE less food and energy
                # the Fed's effective rate after its rise of 9 December 2026: no input. The run is read against it (I8),
                # which tests the case's start and not the boom: without the boom it comes as close
                "policy_rate": ("2026-12", 4.14)}}
# the boom: demand above the engine's start, % of GDP, from the first month after it. The level is fitted (fit_boom:
# the run's US unemployment in the latest measured month is its reading) and kept as a constant so that every machine
# runs the same number (check I7 refits it); it holds over the measured months and then fades with a half-life of
# BOOM_HALF_LIFE years (stated)
BOOM = {"US": 0.69}
BOOM_HALF_LIFE = 1.0
# inflation's options: holding where it is to the end of 2027 (HOLD years after the start, stated: while the boom
# lasts) and then fading as each region's own excess has faded (measured): the case; fading from now; staying where
# it is; a second wave on top of the case's path, in every economy (stated: WAVE)
INFLATIONS = ("holds", "fades", "stays", "wave")
HOLD = 1.25
# the second wave, stated: points of extra core inflation a year, building over a year from the start of 2027, held
# through 2028 and gone by the start of 2030 (years after index 0's end)
WAVE = {"points": 3.0, "from": 0.25, "full": 1.25, "until": 2.25, "gone": 3.25}
# policy, switch by switch: (key, its options; or (lowest, highest) where it is a level)
SWITCHES = (
    ("rates", ("rule", "hold", "gold")),          # central banks set rates by their rule; hold them where they are;
                                                  # or cut only slowly, as under the gold standard (no reflation)
    ("expect", ("anchored", "slipping", "loose")),    # how firmly inflation is expected to return to target (loose: as
                                                  # in 1929-33, prices and wages falling freely with it)
    ("insured", ("on", "off")),                   # deposit insurance
    ("rescues", ("on", "off")),                   # failing banks rescued
    ("benefits", (0.0, 1.5)),                     # unemployment benefits, times today's (0: none)
    ("spending", ("none", "stimulus", "fill", "cuts")),    # public spending once unemployment has risen by the trigger:
                                                  # nothing new, a two-year stimulus, as much as output is short, cuts
    ("income", ("none", "guarantee", "dividend")),    # money paid to people from then on: nothing new, part of lost
                                                  # pay, or an equal share of rent to everyone
    ("share", (0.5, 1.0)),                        # the share of lost pay an income guarantee replaces
    ("base", ("land", "rent")),                   # the rent a dividend shares: land's; or land's and AI's income
    ("capture", (0.25, 1.0)),                     # the share of that rent the tax captures
    ("trigger", (0.5, 4.0)),                      # the rise in unemployment, points, at which all of them start
    ("tariff", (0.0, 30.0)),                      # tariffs, points
    ("tariff_by", ("all", "us")),                 # raised by everyone on everyone, or by the US and on the US in return
    ("tariff_from", ("2027", "2028", "2029")),    # from April of the year
    ("care", ("trend", "cut", "expand")),         # care hires as usual, stops hiring, or is built out by the state
    ("paid", ("borrowing", "wages", "levy")),     # how a guarantee or a build-out is paid for
)
TODAY = {"rates": "rule", "expect": "anchored", "insured": "on", "rescues": "on", "benefits": 1.0,
         "spending": "none", "income": "none", "share": 0.9, "base": "land", "capture": 1.0, "trigger": 1.5, "tariff": 0.0,
         "tariff_by": "all", "tariff_from": "2027", "care": "trend", "paid": "borrowing"}
# the responses runs are named by: what each sets differently from today's policies
BUNDLES = {
    "today": {},
    "stimulus": {"spending": "stimulus"},
    "fill": {"spending": "fill"},
    "guarantee": {"income": "guarantee"},
    "dividend": {"income": "dividend"},
    "care": {"care": "expand"},
    "erode": {"expect": "slipping", "rescues": "off", "spending": "cuts", "tariff": 20.0, "care": "cut"},
    "1930s": {"rates": "gold", "expect": "loose", "insured": "off", "rescues": "off", "benefits": 0.0,
              "spending": "cuts", "tariff": 20.0, "care": "cut"},
}
# the engine's own presets (global_crash.PRESETS) as switches
PRESET_OF = (
    ("modern rules", {"policy": "stimulus", "trigger": 2.0}),
    ("rules expand under pressure", {"policy": "guarantee"}),
    ("rules expand into care", {"policy": "care", "spending": "stimulus"}),
    ("care financed by labour taxes", {"policy": "care", "spending": "stimulus", "paid": "wages"}),
    ("care financed by a levy on AI income", {"policy": "care", "spending": "stimulus", "paid": "levy"}),
    ("rules erode under pressure", {"policy": "erode", "trigger": 2.0}),
    ("the 1930s' rules", {"policy": "1930s", "trigger": 2.0}),
)
ANCHORS = {"anchored": 0.9, "slipping": 0.6, "loose": 0.2}
FISCAL = {"none": "none", "stimulus": "stimulus", "fill": "fill", "cuts": "austerity"}
FINANCE = {"borrowing": "borrowing", "wages": "labour taxes", "levy": "ai levy"}
TARIFF_QUARTER = {"2027": 3, "2028": 7, "2029": 11}     # the quarter its tariffs arrive: the second of the year
CENTRAL = {"policy": "today", "size": 0.5, "speed": 1.0, "shape": "2000", "start": PEAK, "pace": "central",
           "adoption": "1", "robots": "never", "inflation": "holds", **TODAY}
# the runs around the case, one change each (the last two change two): (key, what changes)
AROUND = (
    ("funding holds", {"size": 0.0}),
    ("a dot-com-sized bust", {"size": 1.0}),
    ("a severe bust", {"size": 1.5}),
    ("no AI job losses", {"pace": "none"}),
    ("the pace stays as seen", {"pace": "seen"}),
    ("the pace doubles every year", {"pace": "fast"}),
    ("firms automate twice the jobs they cut", {"adoption": "2"}),
    ("robots from late 2029", {"robots": "3"}),
    ("a stimulus", {"policy": "stimulus"}),
    ("spending sized to the shortfall", {"policy": "fill"}),
    ("an income guarantee", {"policy": "guarantee"}),
    ("a land dividend", {"policy": "dividend"}),
    ("a dividend from land and AI's income", {"policy": "dividend", "base": "rent"}),
    ("more care jobs", {"policy": "care"}),
    ("spending cuts and tariffs", {"policy": "erode"}),
    ("the better case", {"size": 0.0, "pace": "seen"}),
    ("the worse case", {"size": 1.0, "policy": "erode"}),
    ("inflation fades from now", {"inflation": "fades"}),
    ("inflation stays where it is", {"inflation": "stays"}),
    ("a second wave of inflation", {"inflation": "wave"}),
    ("a second wave, expectations slipping", {"inflation": "wave", "expect": "slipping"}),
    ("a second wave, expectations loose", {"inflation": "wave", "expect": "loose"}),
)
# one switch at a time on the case, for the record of what each does (results' "switches")
ONE_SWITCH = (
    ("central banks hold their rates", {"rates": "hold"}),
    ("central banks slow to cut", {"rates": "gold"}),
    ("expectations slipping", {"expect": "slipping"}),
    ("expectations loose", {"expect": "loose"}),
    ("no deposit insurance", {"insured": "off"}),
    ("no bank rescues", {"rescues": "off"}),
    ("no unemployment benefits", {"benefits": 0.0}),
    ("benefits half as high again", {"benefits": 1.5}),
    ("a stimulus", {"spending": "stimulus"}),
    ("a stimulus after half a point", {"spending": "stimulus", "trigger": 0.5}),
    ("spending sized to the shortfall", {"spending": "fill"}),
    ("spending sized to the shortfall, after half a point", {"spending": "fill", "trigger": 0.5}),
    ("spending cuts", {"spending": "cuts"}),
    ("an income guarantee, borrowed", {"income": "guarantee"}),
    ("an income guarantee, taxed on wages", {"income": "guarantee", "paid": "wages"}),
    ("an income guarantee, a levy on AI's income", {"income": "guarantee", "paid": "levy"}),
    ("an income guarantee and a stimulus", {"income": "guarantee", "spending": "stimulus"}),
    ("a dividend from land", {"income": "dividend"}),
    ("a dividend from half of land's rent", {"income": "dividend", "capture": 0.5}),
    ("a dividend from land and AI's income", {"income": "dividend", "base": "rent"}),
    ("a dividend from land and AI's income, and a stimulus", {"income": "dividend", "base": "rent", "spending": "stimulus"}),
    ("tariffs of 20 points by everyone", {"tariff": 20.0}),
    ("tariffs of 20 points by the US", {"tariff": 20.0, "tariff_by": "us"}),
    ("care stops hiring", {"care": "cut"}),
    ("care built out, borrowed", {"care": "expand"}),
    ("care built out, taxed on wages", {"care": "expand", "paid": "wages"}),
    ("care built out, a levy on AI's income", {"care": "expand", "paid": "levy"}),
)


def load(name: str) -> dict:
    return json.load(open(os.path.join(PATHS, "results", name), encoding="utf-8"))


# ------------------------------------------------------------------ the inputs, measured
def stored() -> tuple:
    """The engine as fitted and its start as measured (paths/results/global_crash.json): the common, the regions."""
    j = load("global_crash.json")
    return gc.Common(**j["common"]), {r: gc.Region(**j["regions"][r]) for r in gc.R}


def seen() -> dict:
    """What the US jobs data allow (paths/results/pace.json, measured from the employment peak of September 2024): the
    pace on the trend, its upper bound (two standard errors above) and the endpoints' reading, in points of the
    workforce a year, all of the change attributed to AI; and the share of the displaced that left the workforce, on
    each of the three bases it is measured from."""
    p = load("pace.json")
    m, unit = p["paces"]["multiples_of_the_papers"], p["paces"]["us_drift_papers_pts_a_year"]
    bases = {k: v["exit_share"] for k, v in p["observed"]["endpoints_from"].items()}
    return {"window": p["observed"]["window"], "trend": m["trend"] * unit, "bound": m["trend + 2 s.e."] * unit,
            "endpoints": m["endpoint"] * unit, "exit_share_by_base": bases,
            "exit_share": statistics.median(bases.values())}


def regions() -> dict:
    """The regions the case runs on: as stored, the US share of the displaced that leaves the workforce at the middle
    of its three measured bases."""
    _, regs = stored()
    return {**regs, "US": replace(regs["US"], exit_share=seen()["exit_share"])}


def us_pace(option: str, n: int) -> np.ndarray:
    """The US pace by step, points of the workforce a year: none; as seen (flat at the bound); or from the bound,
    doubling every so many years, up to the ceiling."""
    years = dict(PACES)[option]
    if option == "none":
        return np.zeros(n)
    start = seen()["bound"]
    if years is None:
        return np.full(n, start)
    return np.minimum(CEILING, start * 2.0 ** (np.arange(n) * DT / years))


def pace_paths(option: str, n: int, regs: dict | None = None) -> dict:
    """Every region's pace by step: the US path at the engine's ratio of the region's stored pace to the US's."""
    regs = regs or regions()
    us = us_pace(option, n)
    return {r: regs[r].drift / regs["US"].drift * us for r in gc.R}


def fading(sid: str) -> dict:
    """How fast a region's core inflation above target has faded: from the highest twelve-month rate the vintage holds
    to the lowest after it, the half-life of the excess over the target (least squares on its logarithm, the months
    the excess is above 0.2)."""
    s = vintage.read(sid).dropna()
    y = ((s / s.shift(12) - 1) * 100).dropna()
    peak = y.idxmax()
    after = y[peak:]
    low = after.idxmin()
    ex = (after[:low] - TARGET)
    ex = ex[ex > 0.2]
    t = np.array([(d - peak).days / 365.25 for d in ex.index])
    slope = float(np.polyfit(t, np.log(ex.values), 1)[0])
    return {"series": sid, "peak": [f"{peak:%Y-%m}", round(float(y[peak]), 2)], "low": [f"{low:%Y-%m}", round(float(y[low]), 2)],
            "half_life_years": math.log(2) / -slope}


def wave(n: int) -> np.ndarray:
    """The second wave by step (WAVE): building, held, fading; points of core inflation a year."""
    t = np.arange(n) * DT
    return WAVE["points"] * (np.clip((t - WAVE["from"]) / (WAVE["full"] - WAVE["from"]), 0, 1)
                             * np.clip((WAVE["gone"] - t) / (WAVE["gone"] - WAVE["until"]), 0, 1))


def push_paths(regs: dict, n: int, cm=None, option: str = "holds") -> tuple[dict, dict]:
    """The inflation input by region and step (Shock.push), and how each was measured: core inflation, at its latest
    reading since the start (SINCE) or the start's, above what the engine's expectations give (the anchor's weight on
    the target, the rest on the past year's inflation). "holds": that excess to HOLD years after the start, then fading
    at the region's measured half-life (the case); "fades": fading from the start; "stays": staying there; none where
    core inflation is at or below what the expectations give. "wave": the case's path, and a second wave on top of it
    in every economy."""
    cm = cm or stored()[0]
    paths, info = {}, {}
    anchor = gc.MODERN.anchor
    t = np.arange(n) * DT
    for r, g in regs.items():
        month, core = SINCE.get(r, {}).get("core_inflation", (gc.month_label(0), g.pi0))
        excess = core - (anchor * TARGET + (1 - anchor) * core)
        if r not in CORE or excess <= 0:
            info[r] = {"core_inflation_at_the_start": round(g.pi0, 2), "excess": 0.0}
            continue
        f = fading(CORE[r])
        if option == "stays":
            paths[r] = np.full(n, excess)
        elif option == "fades":
            paths[r] = excess * 0.5 ** (t / f["half_life_years"])
        else:
            paths[r] = excess * 0.5 ** (np.maximum(t - HOLD, 0.0) / f["half_life_years"])
        # the stored reading rounded: its last digits differ between machines, and the results are kept bit for bit
        info[r] = {"core_inflation_at_the_start": round(g.pi0, 2), "core_inflation_latest": [month, round(core, 2)],
                   "excess": round(excess, 3), "half_life_years": round(f["half_life_years"], 2),
                   "measured": {**f, "half_life_years": round(f["half_life_years"], 9)}}
    if option == "wave":
        paths = {r: paths.get(r, 0.0) + wave(n) for r in regs}
    return paths, info


def month_index(label: str) -> int:
    """The engine's step for a month named '2026-11' (index 0: the start's month)."""
    y0, m0 = (int(x) for x in gc.month_label(0).split("-"))
    y, m = (int(x) for x in label.split("-"))
    return (y - y0) * 12 + m - m0


def boom_paths(n: int, level: dict | None = None) -> dict:
    """The boom by region and step (Shock.demand), % of GDP: nothing at the start, the level over the months measured
    since it, then fading with a half-life of BOOM_HALF_LIFE years."""
    out = {}
    for r, d0 in (BOOM if level is None else level).items():
        last = max(month_index(m) for m in SINCE[r]["unemployment"])
        k = np.arange(n)
        out[r] = np.where(k >= 1, d0 * 0.5 ** (np.maximum(k - last, 0) * DT / BOOM_HALF_LIFE), 0.0)
    return out


def fit_boom(r: str = "US", regs: dict | None = None, cm=None, extra: dict | None = None) -> float:
    """The level of the boom at which the case's run has region r's unemployment, in the latest month measured since
    the start, at its reading (bisection; the run's unemployment falls as the level rises)."""
    month, reading = max(SINCE[r]["unemployment"].items())
    k = month_index(month)
    lo, hi = 0.0, 5.0
    for _ in range(40):
        mid = (lo + hi) / 2
        u = run(None, regs, cm, boom={**BOOM, r: mid}, extra=extra)["out"][r]["u"][k]
        lo, hi = (mid, hi) if u > reading else (lo, mid)
    return (lo + hi) / 2


# ------------------------------------------------------------------ the bust's dating, by the day
def _day(s: str) -> dt.date:
    return dt.date.fromisoformat(str(s))


def quarter_end(d: dt.date) -> dt.date:
    m = 3 * ((d.month - 1) // 3 + 1)
    return (dt.date(d.year + 1, 1, 1) if m == 12 else dt.date(d.year, m + 1, 1)) - dt.timedelta(days=1)


def to_end(d: dt.date) -> int:
    return (quarter_end(d) - d).days


def quarter_index(d: dt.date) -> int:
    """The engine's index of the quarter `d` falls in: 0 for the start's quarter (2026Q3), 1 for 2026Q4."""
    return d.year * 4 + (d.month - 1) // 3 - (int(gc.START[:4]) * 4 + int(gc.START[-1]) - 1)


def delay_of(day: str, shape: str = "2000") -> float:
    """gc.ai_shock's delay for a bust whose share prices peak on `day`. On the measured path the first quarter ends 21
    days after the peak (10 March 2000 to the end of 2000Q1), so the delay is the peak's quarter (index 1 + delay) less
    how much later in its quarter the peak comes than 10 March 2000 did in its own. The straight-line fall starts with
    the peak's quarter."""
    d = _day(day)
    q = quarter_index(d)
    if shape == "ramp":
        return q - 1
    return q - 1 - (to_end(d) - to_end(_day(PEAK_2000))) / DAYS_Q


def length(delay: float) -> int:
    """A run's steps: N, and as many more as the bust peaks later than the first simulated quarter."""
    return N + max(0, math.ceil(delay * gc.quarter_steps(DT)))


# ------------------------------------------------------------------ a run
def settle(s: dict) -> dict:
    """A run's settings with what does not apply put back to its default, so that one run has one naming: without a
    fall in shares its speed, shape and day; without a guarantee its share; without a dividend what it is paid from; with
    nothing that waits for the trigger the trigger; without tariffs who raises them and when; with neither a guarantee
    nor a care build-out how they are paid for."""
    if s["size"] == 0:
        s.update(speed=1.0, shape="2000", start=PEAK)
    if s["income"] != "guarantee":
        s["share"] = TODAY["share"]
    if s["income"] != "dividend":
        s.update(base=TODAY["base"], capture=TODAY["capture"])
    if s["spending"] == s["income"] == "none" and s["care"] != "expand":
        s["trigger"] = TODAY["trigger"]
    if s["tariff"] == 0:
        s.update(tariff_by=TODAY["tariff_by"], tariff_from=TODAY["tariff_from"])
    if s["care"] != "expand" and s["income"] != "guarantee":
        s["paid"] = TODAY["paid"]
    return s


def bundle(name: str) -> dict:
    """A bundle's switches in full."""
    return {**TODAY, **BUNDLES[name]}


def nearest(s: dict) -> str:
    """The bundle a run's switches are nearest to: the one with the fewest switches to change, the first of them in
    BUNDLES' order. One response has one name, whichever bundle it was reached from."""
    return min(BUNDLES, key=lambda name: sum(s[k] != v for k, v in settle(dict(s, **bundle(name))).items() if k in TODAY))


def settings_of(pick: dict | None = None) -> dict:
    """A run's settings: the case's, with `pick`'s changes. `policy` names a bundle of switches (BUNDLES) to start
    from; a switch named beside it changes that one. The settings name the bundle the switches are nearest to
    (nearest): the one they make, if they make one."""
    pick = dict(pick or {})
    base = pick.pop("policy", CENTRAL["policy"])
    bad = [k for k in pick if k not in CENTRAL]
    if bad or base not in BUNDLES:
        raise ValueError(f"no such run: {pick}")
    s = {**CENTRAL, **bundle(base), **pick}
    for k, options in SWITCHES:
        if isinstance(options[0], str):
            if s[k] not in options:
                raise ValueError(f"{k}: no option {s[k]!r}")
        else:
            s[k] = float(s[k])
            if not options[0] <= s[k] <= options[1]:
                raise ValueError(f"{k} {s[k]} outside {options[0]}-{options[1]}")
    if s["pace"] not in dict(PACES) or s["adoption"] not in ADOPTIONS or s["robots"] not in ROBOTS \
            or s["shape"] not in ("2000", "ramp") or s["inflation"] not in INFLATIONS:
        raise ValueError(f"no such run: {pick}")
    settle(s)
    s["policy"] = nearest(s)
    return s


def inside(regs: dict, r: str) -> float:
    """The share of region r's exports that go to the other members of its currency union (no tariffs inside it)."""
    g = regs[r]
    return sum(v for q, v in g.trade.items() if g.union and q != r and q in regs and regs[q].union == g.union)


def rules_of(s: dict, regs: dict) -> dict:
    """The engine's rules by region for a run's switches (their levers undated). Tariffs raised by the US alone: the
    US's on what each other economy sells to it, as a tariff on what that economy sells outside its union (the engine's
    tariffs spare trade inside one), and the same on the US's own exports in return."""
    build, pays = s["care"] == "expand", s["income"] == "guarantee"
    rl = replace(gc.MODERN, name=s["policy"], policy={"rule": "taylor", "hold": "path", "gold": "gold"}[s["rates"]],
                 anchor=ANCHORS[s["expect"]], kappa_1930s=s["expect"] == "loose", insured=s["insured"] == "on",
                 backstop=s["rescues"] == "on", support=s["benefits"] > 0,
                 support_level=s["benefits"] if s["benefits"] > 0 else 1.0, fiscal=FISCAL[s["spending"]],
                 income=s["income"], guarantee=s["share"], guarantee_finance=FINANCE[s["paid"]] if pays else "borrowing",
                 dividend_base=s["base"], capture=s["capture"], trigger=s["trigger"], tariff=s["tariff"],
                 tariff_q=TARIFF_QUARTER[s["tariff_from"]] if s["tariff"] > 0 else gc.MODERN.tariff_q,
                 care=s["care"], care_finance=FINANCE[s["paid"]] if build else "borrowing")
    if s["tariff"] == 0 or s["tariff_by"] == "all":
        return {r: rl for r in regs}
    return {r: rl if r == "US" else
            replace(rl, tariff=round(s["tariff"] * regs[r].trade.get("US", 0.0) / (1 - inside(regs, r)), 2)) for r in regs}


def run(pick: dict | None = None, regs: dict | None = None, cm=None, push: bool = True, boom=True, extra: dict | None = None) -> dict:
    """One run of the engine by its settings: {settings, regions, rules (with their levers' dates), dates, shock, out,
    n}. The levers start the month after the region's own unemployment has risen by the rules' trigger in this run.
    push=False: without the inflation input; boom=False: without the boom, or a dict of levels in BOOM's place; extra:
    more demand by region and step, % of GDP."""
    s = settings_of(pick)
    cm = cm or stored()[0]
    regs = regs or regions()
    rg = {r: replace(g, eta=g.eta * ADOPTIONS[s["adoption"]]) for r, g in regs.items()}
    delay = delay_of(s["start"], s["shape"])
    n = length(delay)
    shock = gc.ai_shock(n, s["size"], s["speed"], delay=delay, shape=s["shape"], dt=DT) if s["size"] > 0 \
        else gc.Shock(shares_answer=True)       # with no bust shares still answer the economy
    shock.drift = pace_paths(s["pace"], n, rg)
    if push:
        shock.push = push_paths(rg, n, cm, s["inflation"])[0]
    if boom:
        shock.demand = boom_paths(n, None if boom is True else boom)
    for r, x in (extra or {}).items():
        shock.demand[r] = shock.demand.get(r, 0.0) + np.asarray(x[:n])
    if s["rates"] == "hold":                    # the rate as set: where each central bank's stood at the start
        shock.rate = {r: np.full(n, g.i0) for r, g in rg.items()}
    waves = gc.Waves(split=True, robot_lag=ROBOTS[s["robots"]], absorb=True)
    rl = rules_of(s, rg)
    dates = gc.trigger_dates(rg, rl, shock, cm, n, DT, waves=waves)
    rules = gc.dated(rl, dates)
    out = gc.simulate(rg, rules, shock, cm, n, waves=waves, dt=DT)
    return {"settings": s, "regions": rg, "rules": rules, "dates": dates, "shock": shock, "out": out, "n": n, "waves": waves}


# ------------------------------------------------------------------ reading a run
def q_of(label: str) -> int:
    """The quarterly index of a quarter named '2028Q4'."""
    return int(label[:4]) * 4 + int(label[-1]) - 1 - (int(gc.START[:4]) * 4 + int(gc.START[-1]) - 1)


def quarters(x) -> np.ndarray:
    return gc.to_quarters(np.asarray(x, float), DT)


def four(rg: dict, out: dict) -> np.ndarray:
    """The four economies' output against capacity together, size-weighted, by step."""
    tot = sum(rg[r].size for r in gc.R)
    return sum(rg[r].size * np.asarray(out[r]["y"]) for r in gc.R) / tot


def verdict(out_min: float, us_peak: float, us_u0: float) -> str:
    """The run's outcome in a word (the page's reading, web/model_export.verdict): on the four economies' output at its
    worst and the US share out of work at its highest, over the run's months. It reads the whole run, so a run that
    ends at its worst is named by its end, not by its downturn."""
    if out_min <= -20:
        return "depression"
    if us_peak >= 15:
        return "labour-held" if out_min > -10 else "labour"
    if out_min <= -4:
        return "deep"
    if out_min <= -2 or us_peak >= us_u0 + 2:
        return "recession"
    return "slowdown"


def rises(u_run: np.ndarray, sid: str = "UNRATE") -> dict:
    """By month of the run: how far the unemployment rate's three-month average is above its lowest in the twelve months
    before, on the measured rate to the start and the run's after it."""
    hist = vintage.read(sid).dropna()
    hist = hist[:f"{gc.month_label(0)}-28"]
    u = np.concatenate([hist.values[-15:], np.asarray(u_run, float)[1:]])
    avg = np.convolve(u, np.ones(3) / 3, mode="valid")           # avg[j] ends at u[j + 2]: the run's step j + 2 - 14
    return {gc.month_label(j + 2 - 14): float(avg[j] - avg[j - 12:j].min()) for j in range(13, len(avg))}


def sahm_month(u_run: np.ndarray, sid: str = "UNRATE", bar: float = 0.5) -> str | None:
    """The first month that rise is half a point or more (the Sahm rule; for Sweden SE_BAR)."""
    return next((m for m, v in rises(u_run, sid).items() if v >= bar), None)


def largest_rise(u_run: np.ndarray, sid: str = "UNRATE") -> list:
    """The month and size of the largest such rise in the downturn (to the end of 2029)."""
    x = {m: v for m, v in rises(u_run, sid).items() if m < "2030"}
    top = max(x, key=x.get)
    return [top, round(x[top], 2)]


def readings(r: dict) -> dict:
    """The numbers the case is stated in, each a quarter's average of the run's months unless a month is named."""
    rg, out = r["regions"], r["out"]
    us = out["US"]
    u, left, i, pi, y = (quarters(us[k]) for k in ("u", "out", "i", "pi", "y"))
    oow, f = u + left, quarters(four(rg, out))
    at = lambda x, q: round(float(x[q_of(q)]), 2)  # noqa: E731
    # the first rise in unemployment: its high before the first quarter it has fallen half a point below a high
    hi = 0
    for k in range(1, len(u)):
        if u[k] > u[hi]:
            hi = k
        elif u[hi] - u[k] >= 0.5:
            break
    lo = hi + int(np.argmin(u[hi:]))
    k_rate = int(np.argmax(i))
    lever = {reg: None if d is None else gc.month_label(int(round(d / DT)) + 1) for reg, d in r["dates"].items()}
    f_m, oow_m = four(rg, out), np.asarray(us["u"]) + np.asarray(us["out"])
    a, b = (month_index(m) for m in AVERAGE)
    res = {
        "us_unemployment": {q: at(u, q) for q in ("2026Q4", "2027Q2", "2027Q4", "2028Q4", "2029Q4", "2030Q4", "2032Q2")},
        "us_out_of_work": {q: at(oow, q) for q in ("2026Q4", "2027Q4", "2028Q4", "2029Q4", "2030Q4", "2032Q2")},
        "us_left_the_workforce_2032Q2": at(left, "2032Q2"),
        "us_unemployment_first_high": [gc.quarter_label(hi), round(float(u[hi]), 2)],
        "us_unemployment_low_after": [gc.quarter_label(lo), round(float(u[lo]), 2)],
        "us_out_of_work_highest": [gc.quarter_label(int(np.argmax(oow))), round(float(oow.max()), 2)],
        "us_out_of_work_average": round(float(oow_m[a:b + 1].mean()), 2),
        "still_rising_at_the_end": bool(oow[-1] > oow[-2]),
        "us_sahm_rule_month": sahm_month(us["u"]),
        "us_unemployment_largest_rise": largest_rise(us["u"]),
        "se_signal_month": sahm_month(out["SE"]["u"], "SEUNRATE", SE_BAR),
        "se_unemployment_largest_rise": largest_rise(out["SE"]["u"], "SEUNRATE"),
        "us_policy_rate": {q: at(i, q) for q in ("2026Q4", "2027Q2", "2027Q4", "2028Q4", "2030Q4", "2032Q2")},
        "us_policy_rate_high": [gc.quarter_label(k_rate), round(float(i[k_rate]), 2)],
        "us_policy_rate_low": [gc.quarter_label(int(np.argmin(i))), round(float(i.min()), 2)],
        "us_inflation": {q: at(pi, q) for q in ("2027Q4", "2028Q4", "2032Q2")},
        "us_output_worst": [gc.quarter_label(int(np.argmin(y))), round(float(y.min()), 2)],
        "four_output_worst": [gc.quarter_label(int(np.argmin(f))), round(float(f.min()), 2)],
        "us_output": {q: at(y, q) for q in ("2027Q4", "2028Q4", "2029Q4", "2030Q4", "2032Q2")},
        "four_output": {q: at(f, q) for q in ("2027Q4", "2028Q4", "2029Q4", "2030Q4", "2032Q2")},
        # the downturn's own low in output: the four economies' worst quarter up to the first high in US unemployment
        "four_output_worst_in_the_downturn": [gc.quarter_label(int(np.argmin(f[:hi + 1]))), round(float(f[:hi + 1].min()), 2)],
        # shares: the most US households' lose, and the part of it that is the unwinding (the rest answers the economy)
        "us_household_equity_fall_most_pct": round(float(np.max(us["eq"])) * 100, 1),
        "us_household_equity_unwinding_most_pct": round(float(np.max(r["shock"].equity["US"])) * 100, 1) if r["shock"].equity else 0.0,
        # what the response has added to US public debt by the end, % of GDP, and what a dividend pays out a year
        "us_public_debt_added": round(float(us["debt_extra"][-1]), 1),
        "us_dividend_percent_of_gdp": {q: at(quarters(us["dividend"]), q) for q in ("2029Q4", "2032Q2")},
        "us_pace_summed_to_the_end": round(float(np.sum(r["shock"].drift["US"][1:]) * DT), 2),
        "policy_lever_from": lever,
        "regions": {},
    }
    for reg in gc.R:
        o = out[reg]
        ru, ro = quarters(o["u"]), quarters(o["u"]) + quarters(o["out"])
        res["regions"][reg] = {"out_of_work": {q: at(ro, q) for q in ("2027Q4", "2028Q4", "2030Q4", "2032Q2")},
                               "unemployment_highest": round(float(ru.max()), 2),
                               "output_worst": round(float(quarters(o["y"]).min()), 2),
                               "policy_rate": {q: at(quarters(o["i"]), q) for q in ("2027Q2", "2027Q4", "2028Q4")},
                               "bank_capital_lost_most_pct": round(float(np.max(o["stress"])) * 100)}
    # the outcome in a word, as the site's page reads a run (web/model_export.summarise): on the extremes over the
    # run's months, each to one decimal, so that the page and this file name the same run alike
    k_f = int(np.argmin(f_m))
    res["four_output_worst_month"] = [gc.month_label(k_f), round(float(f_m[k_f]), 1)]
    res["verdict"] = verdict(round(float(f_m[k_f]), 1), round(float(oow_m.max()), 1), float(us["u"][0]))
    return res


def paths(r: dict) -> dict:
    """The run's paths by quarter, for charts: every region's unemployment, share out of work, output, inflation and
    policy rate; the four economies' output."""
    out = r["out"]
    rd = lambda x: [round(float(v), 2) for v in quarters(x)]  # noqa: E731
    reg = {g: {"unemployment": rd(out[g]["u"]), "out_of_work": rd(np.asarray(out[g]["u"]) + np.asarray(out[g]["out"])),
               "output": rd(out[g]["y"]), "inflation": rd(out[g]["pi"]), "rate": rd(out[g]["i"])} for g in gc.R}
    n_q = len(reg["US"]["output"])
    return {"quarters": [gc.quarter_label(k) for k in range(n_q)], "regions": reg, "four_output": rd(four(r["regions"], out))}


def short(x: dict) -> dict:
    """A run's readings for a table of the runs around the case."""
    return {"us_unemployment_2028Q4": x["us_unemployment"]["2028Q4"], "us_out_of_work_2028Q4": x["us_out_of_work"]["2028Q4"],
            "us_out_of_work_2032Q2": x["us_out_of_work"]["2032Q2"], "us_out_of_work_highest": x["us_out_of_work_highest"],
            "us_out_of_work_average": x["us_out_of_work_average"], "us_public_debt_added": x["us_public_debt_added"],
            "us_household_equity_fall_most_pct": x["us_household_equity_fall_most_pct"],
            "still_rising_at_the_end": x["still_rising_at_the_end"], "us_policy_rate_low": x["us_policy_rate_low"],
            "four_output_worst": x["four_output_worst"], "us_sahm_rule_month": x["us_sahm_rule_month"],
            "us_lever_from": x["policy_lever_from"]["US"], "verdict": x["verdict"],
            "us_policy_rate_high": x["us_policy_rate_high"], "us_policy_rate_2028Q4": x["us_policy_rate"]["2028Q4"],
            "us_inflation_2028Q4": x["us_inflation"]["2028Q4"], "us_unemployment_first_high": x["us_unemployment_first_high"],
            "out_of_work_2032Q2": {g: v["out_of_work"]["2032Q2"] for g, v in x["regions"].items()}}


# ------------------------------------------------------------------ the case
def inputs() -> dict:
    """Every input the case adds to the engine, as measured or stated."""
    cm, regs = stored()[0], regions()
    sn = seen()
    _, push = push_paths(regs, N, cm)
    b = gc.bust_2000()["measured"]
    years = [0, 1, 2, 3, 4, 5]
    pace = {}
    for key, doubling in PACES:
        p = us_pace(key, N + 3 * (LATEST - 1))
        pace[key] = {"doubles_every_years": doubling,
                     "us_points_a_year": {gc.month_label(12 * y): round(float(p[12 * y]), 3) for y in years},
                     "reaches_the_ceiling": next((gc.month_label(k) for k, v in enumerate(p) if v >= CEILING), None)}
    return {
        "set": SET, "start": gc.START, "steps": N, "ends": gc.month_label(N - 1),
        "pace": {"seen": sn, "ceiling_points_a_year": CEILING, "options": pace,
                 "ratio_to_the_us": {r: round(regs[r].drift / regs["US"].drift, 2) for r in gc.R}},
        "inflation_in_the_pipeline": push,
        "since_the_start": SINCE,
        "boom": {"percent_of_gdp": BOOM, "half_life_years": BOOM_HALF_LIFE, "stated": "the half-life",
                 "fitted_to": {r: max(v["unemployment"].items()) for r, v in SINCE.items() if r in BOOM}},
        "bust": {"peak": PEAK, "peak_2000": PEAK_2000, "size": CENTRAL["size"],
                 "us_household_equity_fall_at_the_trough_dot_com": round(float(b["equity_fall"].max()), 3),
                 "of_it_the_unwinding": round(float(b["equity_unwinding"].max()), 3),
                 "delay_quarters": delay_of(PEAK)},
        "inflation_options": {"holds": {"until_years_after_the_start": HOLD, "then": "fades as each region's own excess "
                                        "has faded (measured)", "stated": "how long it holds"},
                              "fades": "from the start, as each region's own excess has faded (measured)",
                              "stays": "the excess stays",
                              "wave": {**WAVE, "on": "the case's path, in every economy", "stated": True}},
        "average_over": list(AVERAGE), "robots": CENTRAL["robots"], "policy": CENTRAL["policy"],
        "switches": {"today": TODAY, "bundles": BUNDLES, "options": {k: list(v) for k, v in SWITCHES}},
        "trigger_points": TODAY["trigger"], "shares_answer_percent_per_point": gc.SHARE_ANSWER,
        "land_rent_percent_of_gdp": gc.LAND_RENT,
        "vintage": vintage.manifest().get("written") if hasattr(vintage, "manifest") else None,
    }


def rates_that_act_late(lag: int, size: float, regs: dict, cm) -> dict:
    """The case if US interest rates also acted `lag` quarters late, `size` % of GDP for each point the real rate stood
    above neutral (paths/code/rate_effect.py: measured on 1965-2019; the model does without it, since its lag is not
    settled). Spending is measured from where the rates before the start had left it, so what they still have to do is in
    the run, the cuts of 2024-25 first, and the run's own rates follow. The boom is fitted again. The effect goes in as
    demand, found by repeating the run until it stands still."""
    import episodes as ep
    import rate_effect as re_
    g, f = regs["US"], 1 - (1 - re_.SPEED) ** (1 / 3)
    before = re_.above_neutral().loc[:gc.month_label(0)].tolist()
    extra = {"US": np.zeros(N + 60)}
    for _ in range(12):
        b = {"US": fit_boom("US", regs, cm, extra)}
        r = run(None, regs, cm, boom=b, extra=extra)
        o, k_max = r["out"]["US"], r["n"]
        past = lambda k: float(np.mean([o["pi"][max(j, 0)] for j in range(k - 12, k)]))  # noqa: E731,B023
        a = gc.MODERN.anchor
        ahead = [max(float(o["i"][k]) - (a * TARGET + (1 - a) * past(k)) - g.r_star, 0.0) for k in range(1, k_max)]
        gap = np.array(before + ahead)
        late = np.r_[np.full(3 * lag, gap[0]), gap[:-3 * lag]] * -size
        level = [late[0]]
        for v in late[1:]:
            level.append(level[-1] + f * (v - level[-1]))
        new = np.zeros(N + 60)
        new[:k_max] = np.array(level[len(before) - 1:]) - level[len(before) - 1]
        moved = float(np.max(np.abs(new - extra["US"])))
        extra = {"US": new}
        if moved < 0.005:
            break
    x = readings(r)
    return {"quarters_late": lag, "percent_of_gdp_per_point": size, "boom": round(b["US"], 2), "us_sahm_rule_month": x["us_sahm_rule_month"],
            "us_unemployment": x["us_unemployment"], "us_out_of_work_average": x["us_out_of_work_average"],
            "us_out_of_work_2032Q2": x["us_out_of_work"]["2032Q2"], "se_signal_month": x["se_signal_month"],
            "added_demand": {q: round(float(quarters(extra["US"][:k_max])[q_of(q)]), 2) for q in ("2027Q2", "2027Q4", "2028Q4", "2030Q4")}}


def build() -> dict:
    cm, regs = stored()[0], regions()
    c = run(None, regs, cm)
    res = {"inputs": inputs(), "settings": c["settings"], "case": readings(c), "paths": paths(c), "around": {}}
    for key, pick in AROUND:
        x = run(pick, regs, cm)
        res["around"][key] = {"changes": pick, **short(readings(x))}
    # the range the pace alone gives, and the bust's size alone (none to dot-com), on the case's other settings: the
    # share of the US workforce out of work in 2032Q2 (a reading on one date soon after a lever starts would mislead:
    # the sharper the downturn, the earlier the response)
    a = res["around"]
    mid = res["case"]["us_out_of_work"]["2032Q2"]
    res["ranges"] = {
        "us_out_of_work_2032Q2_by_pace": [a["the pace stays as seen"]["us_out_of_work_2032Q2"], mid,
                                          a["the pace doubles every year"]["us_out_of_work_2032Q2"]],
        "us_out_of_work_2032Q2_by_bust": [a["funding holds"]["us_out_of_work_2032Q2"], mid,
                                          a["a dot-com-sized bust"]["us_out_of_work_2032Q2"]],
    }
    # one switch at a time, on the case
    res["switches"] = {}
    for key, pick in ONE_SWITCH:
        x = readings(run(pick, regs, cm))
        res["switches"][key] = {"changes": pick, "us_unemployment_2028Q4": x["us_unemployment"]["2028Q4"],
                                "us_out_of_work_2032Q2": x["us_out_of_work"]["2032Q2"],
                                "us_out_of_work_average": x["us_out_of_work_average"],
                                "us_public_debt_added": x["us_public_debt_added"],
                                "us_household_equity_fall_most_pct": x["us_household_equity_fall_most_pct"],
                                "us_dividend_percent_of_gdp": x["us_dividend_percent_of_gdp"],
                                "us_policy_rate_2028Q4": x["us_policy_rate"]["2028Q4"],
                                "four_output_worst": x["four_output_worst"], "us_lever_from": x["policy_lever_from"]["US"],
                                "verdict": x["verdict"]}
    # the case at both ends of the range measured for how fast US unemployment follows output (paths/results/us_speed.json),
    # the boom refitted at each (to two decimals, as BOOM): how firm the downturn's timing is, and the slow end's months,
    # which the watcher's predictions are dated from
    ends = load("us_speed.json")["samples"]["1949-02 to 2019-12"]["range_90"]
    res["how_fast_unemployment_follows_output"] = {"share_of_the_distance_a_quarter": gc.US_SPEED, "range_90": ends, "at": {}}
    for name, speed in (("the fast end", ends[1]), ("the slow end", ends[0])):
        rs = {**regs, "US": replace(regs["US"], speed=speed)}
        level = round(fit_boom("US", rs, cm), 2)
        x = readings(run(None, rs, cm, boom={"US": level}))
        res["how_fast_unemployment_follows_output"]["at"][name] = {
            "speed": speed, "boom": level, "us_sahm_rule_month": x["us_sahm_rule_month"], "se_signal_month": x["se_signal_month"],
            "us_unemployment": x["us_unemployment"], "us_unemployment_first_high": x["us_unemployment_first_high"],
            "us_out_of_work_2032Q2": x["us_out_of_work"]["2032Q2"], "us_out_of_work_average": x["us_out_of_work_average"]}
    # the case if interest rates also acted late, at the size measured on 1965-2019, for both lags the record allows
    by_lag = load("rate_effect.json")["effect_by_quarters_late"]
    res["if_interest_rates_act_late"] = [rates_that_act_late(int(k), v["1965-2019"]["percent_of_gdp_per_point"], regs, cm)
                                         for k, v in by_lag.items()]
    # the engine as stored, with none of the case's inflation input, on the case's other settings: what the input does;
    # and the same without the boom
    bare = readings(run(None, regs, cm, push=False))
    res["without_the_inflation_input"] = {"us_policy_rate": bare["us_policy_rate"], "us_inflation": bare["us_inflation"],
                                          "us_unemployment": bare["us_unemployment"]}
    flat = run(None, regs, cm, boom=False)
    rf = readings(flat)
    res["without_the_boom"] = {"us_unemployment": rf["us_unemployment"], "us_policy_rate": rf["us_policy_rate"],
                               "us_policy_rate_high": rf["us_policy_rate_high"], "us_sahm_rule_month": rf["us_sahm_rule_month"],
                               "us_policy_rate_2026_12": round(float(flat["out"]["US"]["i"][month_index("2026-12")]), 2),
                               "us_unemployment_since_the_start": {m: round(float(flat["out"]["US"]["u"][month_index(m)]), 2)
                                                                   for m in SINCE["US"]["unemployment"]}}
    res["case"]["us_unemployment_since_the_start"] = {m: round(float(c["out"]["US"]["u"][month_index(m)]), 2)
                                                      for m in SINCE["US"]["unemployment"]}
    k_rate = month_index("2026-12")
    res["case"]["us_policy_rate_2026_12"] = round(float(c["out"]["US"]["i"][k_rate]), 2)
    res["case"]["us_core_inflation_2026_10"] = round(float(c["out"]["US"]["pi"][month_index("2026-10")]), 2)
    return res


def main():
    res = build()
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "outlook.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    c = res["case"]
    print("the case:", res["settings"])
    print("  US unemployment", c["us_unemployment"], "| first high", c["us_unemployment_first_high"], "| Sahm", c["us_sahm_rule_month"])
    print("  US out of work", c["us_out_of_work"], "| highest", c["us_out_of_work_highest"], "rising" if c["still_rising_at_the_end"] else "")
    print("  US policy rate", c["us_policy_rate"], "| high", c["us_policy_rate_high"], "| low", c["us_policy_rate_low"])
    print("  US inflation", c["us_inflation"], "| output worst: US", c["us_output_worst"], "four", c["four_output_worst"], "|", c["verdict"])
    print("  levers from", c["policy_lever_from"], "| out of work on average", c["us_out_of_work_average"])
    for k, v in res["how_fast_unemployment_follows_output"]["at"].items():
        print(f"  {k} of the measured range ({v['speed']}): boom {v['boom']}, the Sahm rule {v['us_sahm_rule_month']}, Sweden "
              f"{v['se_signal_month']}, unemployment {v['us_unemployment']['2027Q4']} in 2027Q4, first high {v['us_unemployment_first_high']}")
    for k, v in res["around"].items():
        print(f"  {k:40} u 2028Q4 {v['us_unemployment_2028Q4']:5.2f}  out of work 2028Q4 {v['us_out_of_work_2028Q4']:5.2f}  "
              f"2032Q2 {v['us_out_of_work_2032Q2']:5.2f}  average {v['us_out_of_work_average']:5.2f}  four {v['four_output_worst'][1]:6.2f}  {v['verdict']}  "
              f"Fed high {v['us_policy_rate_high'][1]:5.2f} core 2028Q4 {v['us_inflation_2028Q4']:5.2f}")
    for k, v in res["switches"].items():
        print(f"  one switch: {k:44} u 2028Q4 {v['us_unemployment_2028Q4']:5.2f}  out of work 2032Q2 "
              f"{v['us_out_of_work_2032Q2']:5.2f}  average {v['us_out_of_work_average']:5.2f}  four {v['four_output_worst'][1]:6.2f}  debt {v['us_public_debt_added']:5.1f}  shares -{v['us_household_equity_fall_most_pct']:.0f}%  lever {v['us_lever_from']}  {v['verdict']}")


if __name__ == "__main__":
    main()


