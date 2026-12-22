# land_rent.py — what a tax on residential land could raise in the United States, and who would pay it. Two readings:
#
# 1. The rent. Pinning the Wage measures the rent of residential land in four ways (pinning/code/feasibility_kappa.py):
#    the value of owner-occupied land (homes' market value less their structures' cost, Fed Z.1) at the ten-year Treasury
#    yield and at that plus 1.5 points, and 30% or 50% of what is spent on housing. This takes the paper's own functions
#    and data, the last full year, the median of the four over GDP (global_crash.LAND_RENT) and what it would come to
#    for each person.
# 2. Who holds the land. The Fed's Distributional Financial Accounts give each wealth group's share of household real
#    estate. A payment to everyone is spent at MPC_ALL a krona (approximate: a check's in households.py); the richest
#    tenth spend as the model's owners do (MPC_OWNERS), which leaves the rest of the households at the rate that gives
#    the average. The tax takes from each group by what it holds, so the spending lost per krona taken is
#    global_crash.MPC_LAND.
#
# Run from paths/:  ../venv/Scripts/python.exe code/land_rent.py
# Out: results/land_rent.json

from __future__ import annotations

import csv
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import global_crash as gc  # noqa: E402

PINNING = os.path.join(os.path.dirname(ROOT), "pinning", "cache")
DFA = os.path.join(ROOT, "cache", "dfa", "dfa-networth-shares.csv")
DFA_URL = "https://www.federalreserve.gov/releases/z1/dataviz/download/zips/dfa.zip"
MPC_ALL, MPC_OWNERS = gc.Common().mpc_all, gc.Common().mpc_rep
RICHEST_TENTH = ("TopPt1", "RemainingTop1", "Next9")


def rents() -> dict:
    """The paper's four variants of the yearly rent in the last year they all cover, billions of dollars."""
    import feasibility_kappa as fk
    import lambda_compute2 as lc
    here, lc.CACHE = lc.CACHE, PINNING                    # the paper's own data
    try:
        data, _ = fk.fetch_all()
    finally:
        lc.CACHE = here
    land = fk.land_series(data, "z1_hh")
    year = int(min(land.index.max(), data["pce_housing"].index.max(), data["gs10"].index.max(), data["pop"].index.max()))
    y10 = float(data["gs10"].loc[year])
    v = {"owner-occupied land at the ten-year yield": float(land.loc[year]) * y10 / 100,
         "owner-occupied land at the yield plus 1.5 points": float(land.loc[year]) * (y10 + 1.5) / 100,
         "30% of spending on housing": float(data["pce_housing"].loc[year]) * 0.3,
         "50% of spending on housing": float(data["pce_housing"].loc[year]) * 0.5}
    return {"year": year, "variants": v, "median": statistics.median(v.values()), "people_thousands": float(data["pop"].loc[year]),
            "land_value": float(land.loc[year])}


def holdings() -> dict:
    """The richest tenth's share of household real estate and of corporate equities, the latest quarter of the DFA."""
    rows = list(csv.DictReader(open(DFA, encoding="utf-8")))
    last = rows[-1]["Date"]
    q = {r["Category"]: r for r in rows if r["Date"] == last}
    part = lambda col: sum(float(q[c][col]) for c in RICHEST_TENTH) / sum(float(r[col]) for r in q.values())  # noqa: E731
    return {"quarter": last.replace(":", " "), "real_estate": part("Real estate"),
            "equities": part("Corporate equities and mutual fund shares")}


def main() -> None:
    r, h = rents(), holdings()
    gdp = gc.fred("GDP")
    g = float(gdp[gdp.index.year == r["year"]].mean())
    share = 100 * r["median"] / g
    rest = (MPC_ALL - 0.1 * MPC_OWNERS) / 0.9
    mpc = h["real_estate"] * MPC_OWNERS + (1 - h["real_estate"]) * rest
    person = r["median"] * 1e9 / (r["people_thousands"] * 1e3)
    out = {"year": r["year"], "rent_billions": {k: round(v) for k, v in r["variants"].items()}, "median_billions": round(r["median"]),
           "gdp_billions": round(g), "percent_of_gdp": round(share, 2),
           "range_percent_of_gdp": [round(100 * f(r["variants"].values()) / g, 2) for f in (min, max)],
           "dollars_a_person_a_year": round(person), "dollars_a_person_a_month": round(person / 12),
           "owner_occupied_land_value_percent_of_gdp": round(100 * r["land_value"] / g),
           "held_by_the_richest_tenth": {"quarter": h["quarter"], "real_estate": round(h["real_estate"], 3), "equities": round(h["equities"], 3)},
           "spending_per_krona": {"everyone_alike": MPC_ALL, "the_richest_tenth": MPC_OWNERS, "the_rest": round(rest, 3),
                                  "those_who_own_the_land": round(mpc, 3)},
           "used": {"LAND_RENT": gc.LAND_RENT, "MPC_LAND": gc.MPC_LAND}, "source_of_the_holdings": DFA_URL}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(ROOT, "results", "land_rent.json"), "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
