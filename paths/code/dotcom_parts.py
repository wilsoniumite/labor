# dotcom_parts.py — what the dot-com recession was made of, and how much of it policy took off. The crash model runs the
# United States from March 2000 to December 2003 on everything measured: the fall in share prices, split into the
# unwinding and what answered the economy (share_answer.py); equipment investment, exports and housebuilding against GDP;
# the government's own stance (the OECD's underlying primary balance, which eased by five points of GDP: it includes
# the capital-gains tax lost with share prices, so it overstates what was done on purpose); and the Fed's rate as set.
# Each part's share of the rise in unemployment is its average effect over every order the parts can be added in (the
# Shapley value), so the parts sum to the whole. The Fed's part is its rate as set against its rate staying at March
# 2000's 5.85%.
#
# The episode the fit holds out (episodes.e2000) is another run: it has the Fed's rule and a stimulus of the size today's
# rules give, since it tests how the model does with the rules it runs forward on.
#
# Run from paths/:  ../venv/Scripts/python.exe code/dotcom_parts.py   (after episodes.py)
# Out: results/dotcom_parts.json

from __future__ import annotations

import itertools
import json
import math
import os
import sys
from dataclasses import replace

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import episodes as ep  # noqa: E402
import global_crash as gc  # noqa: E402

START, N = "2000-03", 45
UNWINDING, EQUIPMENT, EXPORTS, ANSWER = ("shares unwinding", "equipment investment", "exports", "shares answering the economy")
HOUSING, FISCAL, FED = "housebuilding", "the government's stance", "the Fed's cuts"
PARTS = (UNWINDING, EQUIPMENT, EXPORTS, ANSWER, HOUSING, FISCAL, FED)
READ = ("2002-01", "2003-12")                 # the months unemployment is averaged over: the recession's worst two years


def inputs() -> dict:
    q0 = pd.Period(START, "M").asfreq("Q")
    level = lambda s: ep.at_mid_quarter((s - s[q0]).loc[q0:], START, N + 1)  # noqa: E731
    gdp, real = ep.quarterly("GDP"), ep.quarterly("GDPC1")
    fell = ep.e2000(0.7).shock.equity["US"]
    gap = (real / ep.quarterly("GDPPOT") - 1) * 100
    ff = ep.monthly("FEDFUNDS")
    p0 = pd.Period(START, "M")
    return {"fell": fell, "unwinding": 1 - (1 - fell) / np.exp(gc.SHARE_ANSWER / 100 * level(gap)),
            EQUIPMENT: level(ep.quarterly("Y033RC1Q027SBEA") / gdp * 100), EXPORTS: level(ep.quarterly("EXPGSC1") / float(real[q0]) * 100),
            HOUSING: level(ep.quarterly("PRFI") / gdp * 100), FISCAL: ep.fiscal_impulse("USA", START, N),
            "rate": np.array([float(ff[p0 + k]) for k in range(N + 1)])}


def run(parts, x: dict, cm, us) -> np.ndarray:
    """US unemployment by month with only `parts` of what happened."""
    fall = np.zeros(N + 1)
    if UNWINDING in parts:
        fall = x["fell"] if ANSWER in parts else x["unwinding"]
    elif ANSWER in parts:
        fall = 1 - (1 - x["fell"]) / (1 - x["unwinding"])
    demand = sum((x[k] for k in (EQUIPMENT, EXPORTS, HOUSING, FISCAL) if k in parts), np.zeros(N + 1))
    rate = x["rate"] if FED in parts else np.full(N + 1, x["rate"][0])
    regs = {"US": us, **{r: gc.passive(r) for r in ("EA", "SE", "CN")}}
    rl = replace(gc.MODERN, fiscal="none", policy="path")
    return gc.simulate(regs, {r: rl for r in regs}, gc.Shock(equity={"US": fall}, demand={"US": demand}, rate={"US": rate}),
                       replace(cm, global_mood=0.0), N + 1, active=["US"], dt=gc.DT)["US"]["u"]


def main() -> None:
    x, cm = inputs(), ep.stored_common()
    base = ep.e2000(0.7)
    us = replace(base.regions["US"], okun=ep.fitted()["fitted"]["okun_us"], trade={}, exports=0.0)
    p0 = pd.Period(START, "M")
    months = [k for k in range(N + 1) if READ[0] <= str(p0 + k) <= READ[1]]
    u = {}
    for n in range(len(PARTS) + 1):
        for c in itertools.combinations(PARTS, n):
            u[frozenset(c)] = run(c, x, cm, us)
    mean = lambda s: float(np.mean(u[frozenset(s)][months]))  # noqa: E731
    share = {}
    for a in PARTS:
        rest, total = [b for b in PARTS if b != a], 0.0
        for n in range(len(rest) + 1):
            w = math.factorial(n) * math.factorial(len(rest) - n) / math.factorial(len(PARTS))
            total += w * sum(mean(c + (a,)) - mean(c) for c in itertools.combinations(rest, n))
        share[a] = round(total, 2)
    real = ep.monthly("UNRATE")
    actual = [float(real[p0 + k]) for k in range(N + 1)]
    policy = {FISCAL, FED}
    high = lambda s: round(float(u[frozenset(s)].max()), 1)  # noqa: E731
    out = {"months_read": list(READ), "unemployment_in_march_2000": actual[0],
           "measured": {"average": round(float(np.mean([actual[k] for k in months])), 2), "high": max(actual)},
           "model": {"average": round(mean(PARTS), 2), "high": high(PARTS)},
           "with_no_parts": round(mean(()), 2),
           "points_of_unemployment_by_part": share,
           "model_without": {"the fiscal easing": {"average": round(mean(set(PARTS) - {FISCAL}), 2), "high": high(set(PARTS) - {FISCAL})},
                             "the Fed's cuts": {"average": round(mean(set(PARTS) - {FED}), 2), "high": high(set(PARTS) - {FED})},
                             "either": {"average": round(mean(set(PARTS) - policy), 2), "high": high(set(PARTS) - policy)},
                             "the fall in exports": {"average": round(mean(set(PARTS) - {EXPORTS}), 2), "high": high(set(PARTS) - {EXPORTS})}},
           "inputs_at_their_most": {"shares_fell": round(float(x["fell"].max()), 3), "of_it_the_unwinding": round(float(x["unwinding"].max()), 3),
                                    "equipment_percent_of_gdp": round(float(x[EQUIPMENT].min()), 2),
                                    "exports_percent_of_gdp": round(float(x[EXPORTS].min()), 2),
                                    "housebuilding_percent_of_gdp": round(float(x[HOUSING][-1]), 2),
                                    "fiscal_easing_percent_of_gdp": round(float(x[FISCAL][-1]) / 0.8, 1),
                                    "fed_rate": [round(float(x["rate"][0]), 2), round(float(x["rate"].min()), 2)]}}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(ROOT, "results", "dotcom_parts.json"), "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
