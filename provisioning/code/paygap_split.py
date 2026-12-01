# paygap_split.py — the essay's eighteen hours, divided four ways: how the 1973-2024 gap between output per hour and
# ordinary pay splits into owners, pay spreading out, prices, and the rest. Written for the reply to Tim Worstall's
# rebuttal (2026-11-20; see STATE.md, finding 18).
#
#   owners     the nonfarm business labour share falling (PRS85006173)
#   spreading  average pay pulling away from production pay (the backward model's pay_gap)
#   prices     consumer prices other than shelter rising faster than the price of all output (GDP deflator, GDPA/GDPCA,
#              standing in for the business-sector deflator, which could not be fetched: FRED gave no answer, BLS 403)
#   rest       benefits, and what the measures do not line up on
# Pro-rata accounting in logs, not incidence. Also prints ordinary pay after four price indexes, and the hours.
#
# NOT GATED on this branch, for the same reason as wage_shortfall.py: the wage legs and the pay gap come from the backward
# model's panel (us-record/data/panel.csv, branch claude/focused-bardeen-aciw2z), which is not on this branch.
# Run from provisioning/:  python3 code/paygap_split.py PATH/TO/us-record/data/panel.csv

import os
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def annual(rel):
    d = pd.read_csv(os.path.join(ROOT, rel), parse_dates=["observation_date"])
    d["year"] = d["observation_date"].dt.year
    g = d.groupby("year")[d.columns[1]].agg(["mean", "count"])
    return g[g["count"] == g["count"].max()]["mean"]                  # complete years only


def split(panel, a=1973, b=2024):
    def r(s):
        return float(s[b] / s[a])

    oph, share = annual("paths/cache/OPHNFB.csv"), annual("paths/cache/PRS85006173.csv")
    cpi, pce = annual("paths/cache/CPIAUCNS.csv"), annual("paths/cache/PCEPI.csv")
    gdpp = annual("paths/cache/GDPA.csv") / annual("paths/cache/GDPCA.csv")
    prod, pay = r(oph), r(panel["wage_exshelter"])
    nominal = r(panel["real_wage_cpi"]) * r(cpi)                    # ordinary pay in dollars
    p_exsh = nominal / pay                                          # the CPI less shelter, implied
    gap = np.log(prod) - np.log(pay)
    parts = {"owners": -np.log(r(share)), "spreading": np.log(r(panel["pay_gap"])),
             "prices": np.log(p_exsh / r(gdpp))}
    parts["rest"] = gap - sum(parts.values())
    pay_by = {"CPI less shelter": pay, "CPI all items": nominal / r(cpi), "PCE index": nominal / r(pce),
              "GDP index": nominal / r(gdpp)}
    return dict(prod=prod, gap=gap, parts=parts, pay_by=pay_by, share=r(share))


if __name__ == "__main__":
    s = split(pd.read_csv(sys.argv[1]).set_index("year"))
    print(f"output per hour x{s['prod']:.3f}; 40 hours of 1973's output take {40 / s['prod']:.1f} hours in 2024")
    print(f"gap in logs {s['gap']:.3f}")
    for k, v in s["parts"].items():
        print(f"  {k:10s} {v:6.3f}  {v / s['gap']:5.1%}")
    print("ordinary pay 2024/1973 after prices, and hours to buy what 40 bought in 1973:")
    for k, v in s["pay_by"].items():
        print(f"  {k:18s} x{v:.3f}  {40 / v:5.1f} hours")
