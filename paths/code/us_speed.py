# us_speed.py — how fast US unemployment follows output, measured. The crash model moves unemployment toward the level
# output implies, u* - okun x y, closing a share `speed` of the distance each quarter (global_crash.py). For the United
# States that share was 0.9, approximate and never measured, in every US episode and at today's start; the model's other
# regions have 0.3 to 0.4. Here the same equation is run on its own, month by month, on the measured output gap over
# 1949-2019 (no crash model, no episode chosen, the pandemic left out), and the share, the slope and a constant are the
# ones at which it follows measured unemployment most closely (least squares on the whole path, not one step ahead).
#
#   u_t = u_(t-1) + s_m x (u*_t + c - okun x y_t - u_(t-1)),   s_m = 1 - (1 - speed)^(1/3)
#
# y: real GDP over the CBO's potential (GDPC1, GDPPOT); u*: the CBO's noncyclical rate (NROU); u: UNRATE. A quarter's
# value sits at its middle month, straight lines between. The range is a block bootstrap of the errors (five-year blocks).
#
# Run from paths/:  ../venv/Scripts/python.exe code/us_speed.py
# Out: results/us_speed.json (global_crash.US_SPEED is its full-sample value, rounded)

from __future__ import annotations

import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.signal import lfilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import global_crash as gc  # noqa: E402

SAMPLES = (("1949-02", "2019-12"), ("1949-02", "1984-12"), ("1985-01", "2019-12"), ("1985-01", "2007-12"))
BOUNDS = ([0.02, 0.1, -2.0], [0.99, 1.5, 2.0])       # speed, okun, the constant
OLD = 0.9                                            # the setting until 2026-12-22


def by_month(sid_or_series) -> pd.Series:
    """A quarterly series by month: each quarter's value at its middle month, straight lines between."""
    s = gc.fred(sid_or_series) if isinstance(sid_or_series, str) else sid_or_series
    m = np.array([p.ordinal for p in (s.index.to_period("Q").asfreq("M", "s") + 1)])
    idx = np.arange(m[0], m[-1] + 1)
    return pd.Series(np.interp(idx, m, s.values), index=pd.PeriodIndex.from_ordinals(idx, freq="M"))


def data() -> pd.DataFrame:
    u = gc.fred("UNRATE")
    u.index = u.index.to_period("M")
    gap = (gc.fred("GDPC1") / gc.fred("GDPPOT") - 1).dropna() * 100
    return pd.DataFrame({"u": u, "y": by_month(gap), "ustar": by_month("NROU")}).dropna()


def path(p, d: pd.DataFrame) -> np.ndarray:
    """Unemployment by the model's equation on the measured gap, from the sample's first reading."""
    speed, okun, c = p
    s = 1 - (1 - speed) ** (1 / 3)
    target = (d.ustar + c - okun * d.y).values
    u0 = float(d.u.iloc[0])
    return np.r_[u0, lfilter([s], [1, -(1 - s)], target[1:], zi=[(1 - s) * u0])[0]]


def fit(d: pd.DataFrame, u=None, x0=(0.5, 0.6, 0.0), speed: float | None = None):
    u = d.u.values if u is None else u
    if speed is not None:                             # the slope and the constant at a given speed
        r = least_squares(lambda z: path((speed, *z), d) - u, x0[1:], bounds=(BOUNDS[0][1:], BOUNDS[1][1:]))
        return np.r_[speed, r.x], float(np.sqrt(np.mean(r.fun ** 2)))
    r = least_squares(lambda p: path(p, d) - u, x0, bounds=BOUNDS)
    return r.x, float(np.sqrt(np.mean(r.fun ** 2)))


def speed_range(d: pd.DataFrame, x: np.ndarray, n: int = 400, block: int = 60, seed: int = 7) -> list:
    """The speed's 90% range: refits on the fitted path plus its own errors redrawn in blocks."""
    rng, fitted = np.random.default_rng(seed), path(x, d)
    e = d.u.values - fitted
    draws = []
    for _ in range(n):
        starts = rng.integers(0, len(e) - block, size=len(e) // block + 1)
        draws.append(fit(d, fitted + np.concatenate([e[i:i + block] for i in starts])[:len(e)], x)[0][0])
    return [round(float(q), 2) for q in np.quantile(draws, [0.05, 0.95])]


def main() -> None:
    all_, out = data(), {}
    for a, b in SAMPLES:
        d = all_[a:b]
        x, rms = fit(d)
        out[f"{a} to {b}"] = {"speed": round(float(x[0]), 2), "range_90": speed_range(d, x), "okun": round(float(x[1]), 2),
                              "rms": round(rms, 3), f"rms_at_{OLD}": round(fit(d, speed=OLD)[1], 3), "months": len(d)}
        print(f"{a} to {b}: {out[f'{a} to {b}']}")
    json.dump({"equation": "u_t = u_(t-1) + s_m (u*_t + c - okun y_t - u_(t-1)), s_m = 1 - (1 - speed)^(1/3)",
               "used": gc.US_SPEED, "before": OLD, "samples": out},
              open(os.path.join(ROOT, "results", "us_speed.json"), "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
