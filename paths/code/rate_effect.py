# rate_effect.py — how strongly interest rates act on US output, measured on the whole record and not only on crashes.
# The crash model's own rate channel is weak (a_r at its floor, a_f fitted at zero), and it misses the recession the Fed
# made in 1981-82. A stronger one that acts six quarters late repairs that and 1990-91 (the crash fit's loss falls from
# 407 to 318, at 1.95% of GDP per point: STATE Log 56), but every episode in that fit is a tightening that ended in a
# recession. This asks the same of 1965-2026, the tightenings that did not end in one included: the effect is about a
# quarter of that size. The lag stays open: 1981-82 and the whole record fit best with four quarters or fewer, 1990-91
# with six or more. The lag is what would move the case's month, so the model does without the channel, and the case
# states what it would do (outlook.py, rates_that_act_late).
#
#   y_t - a1 y_(t-1) = c + b (d_t - a1 d_(t-1)) + (w_t - w_(t-1)) + error
#
# y: real GDP over the CBO's potential; d: minus the real policy rate's distance above neutral, moved as the crash model
# moves rate-sensitive spending (a share SPEED of the way each quarter) on the rate some quarters earlier (LAGS); w: the
# wealth effect of household equity (3 in 100 a year, the model's); a1: the model's. The real rate is the Fed's rate less
# the model's expected inflation (0.9 on the 2% target, 0.1 on the past year's); neutral is Holston, Laubach and
# Williams'. Rates below neutral count as none. Errors allow for a year's overlap.
#
# Run from paths/:  ../venv/Scripts/python.exe code/rate_effect.py
# Out: results/rate_effect.json

from __future__ import annotations

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import episodes as ep  # noqa: E402
import global_crash as gc  # noqa: E402

LAGS, SPEED = (4, 6), 0.23                     # quarters; a share a quarter (as the crash fit has it with the channel)
A1, WEALTH_MPC = gc.Common().a1, gc.Common().wealth_mpc
CRASHES = (("1973Q4", "1976Q4"), ("1981Q3", "1983Q4"), ("1990Q3", "1992Q4"), ("2000Q2", "2003Q4"), ("2008Q1", "2010Q4"))
PANDEMIC = (("2020Q1", "2022Q1"),)
SAMPLES = (("1965-2019", "1965Q1", "2019Q4", ()), ("1965-2019, outside the crashes", "1965Q1", "2019Q4", CRASHES),
           ("1965-1984", "1965Q1", "1984Q4", ()), ("1985-2019", "1985Q1", "2019Q4", ()),
           ("1985-2007, outside the crashes", "1985Q1", "2007Q4", CRASHES),
           ("2010-2026, outside the pandemic", "2010Q1", "2026Q2", PANDEMIC))


def above_neutral() -> pd.Series:
    """How far the real policy rate stood above neutral, points, by month; zero below it."""
    rate, core = ep.monthly("FEDFUNDS"), ep.monthly("PCEPILFE")
    past = (core / core.shift(12) - 1) * 100
    neutral = ep.hlw()["US"]
    neutral.index = pd.PeriodIndex(neutral.index, freq="Q")
    neutral = pd.Series(neutral.reindex(rate.index.asfreq("Q")).ffill().values, index=rate.index)
    anchor = gc.MODERN.anchor
    return (rate - (anchor * gc.MODERN.pi_star + (1 - anchor) * past) - neutral).dropna().clip(lower=0.0)


def acting(gap: pd.Series, lag: int) -> pd.Series:
    """What those rates do to spending, % of GDP by month, at one per cent a point: `lag` quarters late, and by degrees."""
    late = -gap.shift(3 * lag).dropna()
    f = 1 - (1 - SPEED) ** (1 / 3)
    out = [float(late.iloc[0])]
    for v in late.iloc[1:]:
        out.append(out[-1] + f * (float(v) - out[-1]))
    return pd.Series(out, index=late.index)


def measured(lag: int) -> dict:
    y = (ep.quarterly("GDPC1") / ep.quarterly("GDPPOT") - 1) * 100
    d = acting(above_neutral(), lag)
    d = d.groupby(d.index.asfreq("Q")).mean()
    w = 100 * WEALTH_MPC * ep.quarterly("BOGZ1LM153064475Q", end=True) / 1000 / ep.quarterly("GDP")
    s = pd.DataFrame({"y": y - A1 * y.shift(1) - (w - w.shift(1)), "d": d - A1 * d.shift(1)}).dropna()
    res = {}
    for name, a, b, out in SAMPLES:
        x = s.loc[a:b]
        for p, q in out:
            x = x[(x.index < pd.Period(p, "Q")) | (x.index > pd.Period(q, "Q"))]
        Z = np.c_[np.ones(len(x)), x.d]
        inv = np.linalg.inv(Z.T @ Z)
        B = inv @ Z.T @ x.y.values
        e = Z * (x.y.values - Z @ B)[:, None]
        S = e.T @ e
        for j in range(1, 5):
            g = e[j:].T @ e[:-j]
            S += (1 - j / 5) * (g + g.T)
        res[name] = {"percent_of_gdp_per_point": round(float(B[1]), 2), "standard_error": round(float(np.sqrt((inv @ S @ inv)[1, 1])), 2),
                     "quarters": len(x)}
    return res


def main() -> None:
    res = {str(lag): measured(lag) for lag in LAGS}
    for lag, by in res.items():
        for k, v in by.items():
            print(f"{lag} quarters late | {k:36} {v}")
    json.dump({"equation": "y_t - a1 y_(t-1) = c + b (d_t - a1 d_(t-1)) + (w_t - w_(t-1)) + error", "speed_a_quarter": SPEED,
               "effect_by_quarters_late": res}, open(os.path.join(ROOT, "results", "rate_effect.json"), "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
