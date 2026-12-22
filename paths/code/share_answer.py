# share_answer.py — how far share prices follow the economy, measured. A crash in shares has two parts: the unwinding of
# the boom, which comes whatever the economy does, and shares answering the weaker economy that follows. The second part
# is one the government and the central bank can reach. global_crash.SHARE_ANSWER is its size: per cent of US household
# equity (real) for each point output falls short of capacity.
#
#   e_t - e_(t-4) = a + b (y_(t+2) - y_(t-2)) + error
#
# e: 100 x the log of household equity (Fed Z.1, BOGZ1LM153064475Q, end of quarter) over core consumer prices (PCEPILFE);
# y: real GDP over the CBO's potential (GDPC1, GDPPOT), two quarters on, since shares move ahead of output. Shares also
# move output: a year's change in them moves spending by WEALTH_MPC (the crash model's own 3 in 100 a year) times their
# size against GDP. Read by ordinary least squares, b holds both directions. Here output's change less that effect stands
# in for output's change (an instrumental variable), so b holds only what the economy does to shares. The error of b
# allows for overlapping years (Newey-West, eight quarters).
#
# Run from paths/:  ../venv/Scripts/python.exe code/share_answer.py
# Out: results/share_answer.json (global_crash.SHARE_ANSWER is its main reading, rounded)

from __future__ import annotations

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import global_crash as gc  # noqa: E402

WEALTH_MPC = gc.Common().wealth_mpc
LAGS = 8
# (name, first quarter, last quarter, quarters a change is taken over, quarters output is read ahead)
READINGS = (("1961-2019", "1961Q1", "2019Q4", 4, 2), ("1961-2019, over two years", "1961Q1", "2019Q4", 8, 2),
            ("1961-1994", "1961Q1", "1994Q4", 4, 2), ("1995-2019", "1995Q1", "2019Q4", 4, 2),
            ("1961-2019, output in the same quarter", "1961Q1", "2019Q4", 4, 0))


def quarterly(sid: str) -> pd.Series:
    s = gc.fred(sid)
    return s.groupby(s.index.to_period("Q")).mean()


def data() -> pd.DataFrame:
    equity, gdp = quarterly("BOGZ1LM153064475Q") / 1000, quarterly("GDP")
    return pd.DataFrame({"e": 100 * np.log(equity / quarterly("PCEPILFE")), "size": equity / gdp,
                         "y": (quarterly("GDPC1") / quarterly("GDPPOT") - 1) * 100}).dropna()


def reading(d: pd.DataFrame, first: str, last: str, over: int, ahead: int) -> dict:
    de = d.e - d.e.shift(over)
    dy = (d.y - d.y.shift(over)).shift(-ahead)
    z = dy - WEALTH_MPC * d["size"].shift(over) * de          # output's change less what the shares' own change did to it
    s = pd.DataFrame({"de": de, "dy": dy, "z": z}).loc[first:last].dropna()
    X, Z = np.c_[np.ones(len(s)), s.dy], np.c_[np.ones(len(s)), s.z]
    A = np.linalg.inv(Z.T @ X)
    b = A @ Z.T @ s.de.values
    zu = Z * (s.de.values - X @ b)[:, None]
    S = zu.T @ zu
    for j in range(1, LAGS + 1):
        g = zu[j:].T @ zu[:-j]
        S += (1 - j / (LAGS + 1)) * (g + g.T)
    ols = np.linalg.lstsq(X, s.de.values, rcond=None)[0]
    return {"percent_per_point": round(float(b[1]), 2), "standard_error": round(float(np.sqrt((A @ S @ A.T)[1, 1])), 2),
            "ordinary_least_squares": round(float(ols[1]), 2), "quarters": len(s)}


def main() -> None:
    d = data()
    out = {name: reading(d, *how) for name, *how in READINGS}
    for name, x in out.items():
        print(f"{name:40} {x}")
    b = gc.bust_2000()["measured"]
    k = int(np.argmax(b["equity_fall"]))
    parts = {"shares_fell": round(float(b["equity_fall"][k]), 3),
             "with_output_unchanged_they_would_have_fallen": round(float(b["equity_unwinding"][k]), 3), "quarters_after_the_peak": k}
    print("2000-02 at the trough:", parts)
    json.dump({"equation": "e_t - e_(t-4) = a + b (y_(t+2) - y_(t-2)), output's change instrumented by itself less the "
                           "wealth effect of the shares' own change", "used": gc.SHARE_ANSWER, "wealth_effect_a_year": WEALTH_MPC,
               "readings": out, "the_fall_of_2000_02_at_its_trough": parts},
              open(os.path.join(ROOT, "results", "share_answer.json"), "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
