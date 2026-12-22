# check_outlook.py — the case (code/outlook.py): the engine untouched, every input as measured or stated, the stored
# results reproduced, and the case's findings as found. Restated 2026-12-22 for a case with no new response from
# governments, on an engine whose share prices answer the economy (decisions 24-28): I5, R2-R4, R7-R9, R11, L1-L4 and L7 to its
# values, their bounds set after seeing its run; R12, L8 and L9 are new.
#
# Run from outlook/:  python checks/check_outlook.py
# Exit status 0 only if every check passes.

from __future__ import annotations

import json
import os
import sys
from dataclasses import replace

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "code"))
import outlook as ol  # noqa: E402

gc = ol.gc
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


R = json.load(open(os.path.join(ROOT, "results", "outlook.json"), encoding="utf-8"))
cm, stored_regs = ol.stored()
regs = ol.regions()
C = ol.run(None, regs, cm)
case = R["case"]

print("The engine")
# E1: the case's input to the engine is off unless given: the stored central scenario, bit for bit
G = ol.load("global_crash.json")
dates = {r: None if d is None else d["years"] for r, d in G["preset_dates"]["modern rules"].items()}
n = gc.months(24)
a = gc.simulate(stored_regs, gc.dated(gc.MODERN, dates), gc.ai_shock(n), cm, n, waves=gc.CENTRAL_WAVES)
sh = gc.ai_shock(n)
sh.push = {}
b = gc.simulate(stored_regs, gc.dated(gc.MODERN, dates), sh, cm, n, waves=gc.CENTRAL_WAVES)
same = all(np.array_equal(a[r][k], b[r][k]) for r in gc.R for k in a[r])
key = "modern rules | bust + displacement | two waves, robotics in 2 years, care absorbs"
ref = G["scenarios"][key]["year4"]["US"]
got = gc.summary(a, stored_regs, 16)["US"]
check("E1 with no inflation input the engine is the stored one, bit for bit, and reproduces its stored central run",
      same and abs(got["unemployment_max"] - ref["unemployment_max"]) <= 0.011,
      f"US unemployment's year-4 high {got['unemployment_max']} (stored {ref['unemployment_max']})")
# E2: the input adds to core inflation and to nothing else directly: in the first step inflation is where it was last
# measured (the latest reading since the start where there is one, else the start's)
first = {r: float(C["out"][r]["pi"][1]) for r in ("US", "EA")}
last = {r: ol.SINCE.get(r, {}).get("core_inflation", (None, regs[r].pi0))[1] for r in first}
check("E2 where inflation is above target the run starts it where it was last measured (within 0.1 points: the boom adds a "
      "little from the first month)",
      all(abs(first[r] - last[r]) < 0.1 for r in first),
      ", ".join(f"{r} {first[r]:.2f} against {last[r]:.2f} measured" for r in first))
check("E3 where it starts at or below target there is no input", sorted(C["shock"].push) == ["EA", "US"],
      f"input for {sorted(C['shock'].push)}; core inflation at the start "
      + ", ".join(f"{r} {regs[r].pi0:.2f}" for r in ("FR", "SE", "CN")))

print("The inputs")
sn = ol.seen()
p = ol.us_pace("central", ol.N)
check("I1 the pace starts at the most the jobs data allow and doubles every two years, up to a point a year",
      abs(p[0] - sn["bound"]) < 1e-12 and abs(p[24] - 2 * sn["bound"]) < 1e-12 and p.max() == ol.CEILING
      and np.all(np.diff(p) >= 0), f"{p[0]:.3f} at the start, {p[24]:.3f} two years on, {p[48]:.3f} four years on; the "
      f"trend itself reads {sn['trend']:.2f}, the endpoints {sn['endpoints']:.2f}")
check("I2 the share of the displaced that leaves the workforce is the middle of its three bases",
      regs["US"].exit_share == sorted(sn["exit_share_by_base"].values())[1] and stored_regs["US"].exit_share == max(sn["exit_share_by_base"].values()),
      f"{regs['US'].exit_share} (the bases: {sorted(sn['exit_share_by_base'].values())}; the stored model used the highest)")
push = R["inputs"]["inflation_in_the_pipeline"]
check("I3 the excess fades at each region's measured pace", 1.5 < push["US"]["half_life_years"] < 2.0 and 0.8 < push["EA"]["half_life_years"] < 1.1,
      f"half-lives: US {push['US']['half_life_years']} years ({push['US']['measured']['peak']} to {push['US']['measured']['low']}), "
      f"euro area outside France {push['EA']['half_life_years']}")
check("I4 the bust is dated from the day of this year's high", abs(ol.delay_of(ol.PEAK) - (-0.7118412046543463)) < 1e-12
      and ol.delay_of("2026-12-10") == 0 and ol.delay_of("2026-10-06", "ramp") == 0,
      f"ai_shock's delay {ol.delay_of(ol.PEAK):.3f} quarters for {ol.PEAK}; 0 for 10 December 2026")
# I5: the case adds no response; one that is added starts the month after the region's unemployment has risen by the
# trigger, in the run itself
S_ = ol.run({"policy": "stimulus"}, regs, cm)
bare = gc.simulate(S_["regions"], gc.dated(gc.MODERN, {r: None for r in gc.R}), S_["shock"], cm, S_["n"], waves=S_["waves"])
k_first = min(k for r in gc.R for k in range(1, S_["n"]) if bare[r]["u"][k - 1] - regs[r].u0 >= ol.TODAY["trigger"])
d_first = min(d for d in S_["dates"].values() if d is not None)
check("I5 the case has no new response from governments; a response that is added starts, in each economy, the month after "
      "unemployment there has risen one and a half points in the run",
      all(d is None for d in C["dates"].values()) and ol.TODAY["trigger"] == 1.5
      and not any(C["out"][r]["deficit_extra"].any() for r in gc.R)
      and abs(d_first - (k_first - 1) * ol.DT) < 1e-12,
      "a stimulus from " + ", ".join(f"{r} {v}" for r, v in ol.readings(S_)["policy_lever_from"].items()))

# I7: the boom is what carries the run through the unemployment measured since the start, and nothing else is fitted
flat = ol.run(None, regs, cm, boom=False)
since = ol.SINCE["US"]["unemployment"]
got_u = {m: float(C["out"]["US"]["u"][ol.month_index(m)]) for m in since}
flat_u = {m: float(flat["out"]["US"]["u"][ol.month_index(m)]) for m in since}
m_last = max(since)
fit = ol.fit_boom("US", regs, cm)
check("I7 the boom carries the run through US unemployment as measured since the start; without it the run misses",
      abs(fit - ol.BOOM["US"]) < 0.005 and abs(got_u[m_last] - since[m_last]) < 0.02
      and all(abs(got_u[m] - since[m]) <= 0.1 for m in since) and flat_u[m_last] - since[m_last] > 0.15
      and not flat["shock"].demand and sorted(C["shock"].demand) == ["US"] and float(C["shock"].demand["US"][0]) == 0.0
      and abs(float(C["shock"].demand["US"][ol.month_index(m_last) + 12]) - ol.BOOM["US"] / 2) < 1e-12,
      f"{ol.BOOM['US']}% of GDP (fitted {fit:.4f}); the run " + ", ".join(f"{got_u[m]:.2f}% in {m} (measured {since[m]}%)" for m in sorted(since))
      + "; without the boom " + ", ".join(f"{flat_u[m]:.2f}%" for m in sorted(since)) + "; half of it left a year after the last reading")
# I8: the Fed's rate as it stood after its rise of December 2026, which nothing was fitted to. It says the case starts in
# the right place; it says nothing for the boom, which the run comes as close without
m_rate, set_rate = ol.SINCE["US"]["policy_rate"]
run_rate, flat_rate = (float(x["out"]["US"]["i"][ol.month_index(m_rate)]) for x in (C, flat))
check("I8 the run's Fed rate at the end of 2026 is within 0.2 points of the rate as set, with the boom and without it: the "
      "rate is no test of the boom",
      abs(run_rate - set_rate) < 0.2 and abs(flat_rate - set_rate) < 0.2,
      f"{run_rate:.2f}% in the run and {flat_rate:.2f}% without the boom, against {set_rate}% after the rise of 9 December 2026")

print("The results")
again = ol.build()
check("R1 the stored results are the code's", json.dumps(again, sort_keys=True) == json.dumps(R, sort_keys=True))
u = case["us_unemployment"]
now_u = since[m_last]                       # the latest reading: the rises are counted from it
check("R2 with no new response US unemployment rises about half a point by the end of 2027, two by the end of 2028 and three "
      "and a half by the end of 2029, and goes on rising, more slowly; the Sahm rule triggers in the last quarter of 2027",
      0.4 <= u["2027Q4"] - now_u <= 0.8 and 1.5 <= u["2028Q4"] - now_u <= 2.1 and 3.2 <= u["2029Q4"] - now_u <= 3.8
      and u["2029Q4"] < u["2030Q4"] < u["2032Q2"] < u["2029Q4"] + 2
      and "2027-10" <= case["us_sahm_rule_month"] <= "2027-12",
      f"from {now_u}% in {m_last}: {u['2027Q4']}% in 2027Q4, {u['2028Q4']}% in 2028Q4, {u['2029Q4']}% in 2029Q4, {u['2032Q2']}% in "
      f"2032Q2; the Sahm rule in {case['us_sahm_rule_month']}")
i = case["us_policy_rate"]
check("R3 the Fed raises to about 4.8% by the third quarter of 2027, has cut by a point by the end of 2028 and by four by the "
      "end of 2030",
      4.6 <= case["us_policy_rate_high"][1] <= 5.0 and "2027Q2" <= case["us_policy_rate_high"][0] <= "2027Q3"
      and i["2028Q4"] < case["us_policy_rate_high"][1] - 0.9 and i["2030Q4"] < 1.0,
      f"a high of {case['us_policy_rate_high'][1]}% in {case['us_policy_rate_high'][0]} from {regs['US'].i0}% at the start, {i['2028Q4']}% in 2028Q4, "
      f"{i['2030Q4']}% in 2030Q4; "
      f"without the boom a high of {R['without_the_boom']['us_policy_rate_high'][1]}%; without the inflation input "
      f"{R['without_the_inflation_input']['us_policy_rate']['2027Q2']}% in 2027Q2")
o = case["us_out_of_work"]
check("R4 the share out of work is still rising at the end", case["still_rising_at_the_end"] and o["2032Q2"] > o["2028Q4"] + 1.5,
      f"{o['2028Q4']}% in 2028Q4, {o['2032Q2']}% in 2032Q2 ({case['us_left_the_workforce_2032Q2']} points of it out of the workforce)")
ar = R["around"]
by_pace = [ar[k]["us_out_of_work_2032Q2"] for k in ("no AI job losses", "the pace stays as seen")] + [o["2032Q2"], ar["the pace doubles every year"]["us_out_of_work_2032Q2"]]
by_bust = [ar["funding holds"]["us_out_of_work_2032Q2"], o["2032Q2"], ar["a dot-com-sized bust"]["us_out_of_work_2032Q2"], ar["a severe bust"]["us_out_of_work_2032Q2"]]
check("R5 by 2032 the share out of work rises with the pace and with the bust's size", by_pace == sorted(by_pace) and by_bust == sorted(by_bust),
      f"by pace (none, as seen, the case, doubling yearly) {by_pace}; by bust (none, the case, dot-com, severe) {by_bust}")
check("R6 by 2032 the pace matters more than the bust's size",
      by_pace[-1] - by_pace[1] > by_bust[2] - by_bust[0]
      and abs(ar["a dot-com-sized bust"]["us_out_of_work_2028Q4"] - ar["funding holds"]["us_out_of_work_2028Q4"]) <
      abs(o["2028Q4"] - ar["funding holds"]["us_out_of_work_2028Q4"]) + 1.5, f"spread by pace {by_pace[-1] - by_pace[1]:.2f} points, by bust {by_bust[2] - by_bust[0]:.2f}")
w, e = ar["the worse case"], ar["spending cuts and tariffs"]
check("R7 the case is a deep recession, its worst at its end; with spending cuts, tariffs and no bank rescues it is a "
      "depression, output more than a fifth below capacity and a quarter of the US workforce out of work, and with a "
      "dot-com-sized bust as well a worse one",
      case["verdict"] == "deep" and e["verdict"] == w["verdict"] == "depression"
      and e["four_output_worst"][1] <= -20 and 22 < e["us_out_of_work_2032Q2"] < 27 and w["us_out_of_work_2032Q2"] > e["us_out_of_work_2032Q2"] + 2
      and case["four_output_worst_month"][0] == R["inputs"]["ends"],
      f"the case: {case['four_output_worst_month'][1]}% in its last month ({case['verdict']}); cuts and tariffs: {e['verdict']} "
      f"({e['us_out_of_work_2032Q2']}% out of work, output {e['four_output_worst'][1]}%); with a dot-com-sized bust: {w['verdict']} "
      f"({w['us_out_of_work_2032Q2']}%, {w['four_output_worst'][1]}%)")
none = ol.readings(ol.run({"size": 0.0, "pace": "none"}, regs, cm))
check("R8 the engine does not return to where it started on its own: with no bust and no AI job losses the Fed still raises "
      "against inflation, the boom still fades, and unemployment ends about a point higher",
      0.7 < none["us_unemployment"]["2032Q2"] - 4.2 < 1.3,
      f"US {none['us_unemployment']['2032Q2']}% in 2032Q2 from 4.2% (France {none['regions']['FR']['out_of_work']['2032Q2']}%, Sweden "
      f"{none['regions']['SE']['out_of_work']['2032Q2']}%): a limit, stated")

oow = ol.quarters(C["out"]["US"]["u"]) + ol.quarters(C["out"]["US"]["out"])
st_oow = ol.quarters(S_["out"]["US"]["u"]) + ol.quarters(S_["out"]["US"]["out"])
check("R9 the share out of work never comes back to where it started, with a two-year stimulus or without: at its lowest after "
      "the stimulus begins it is still above the start's",
      oow[ol.q_of("2029Q4"):].min() > oow[0] + 3 and st_oow[ol.q_of("2029Q2"):].min() > st_oow[0] + 0.5,
      f"from the end of 2029 at least {oow[ol.q_of('2029Q4'):].min():.2f}%, with a stimulus from 2029Q2 at least "
      f"{st_oow[ol.q_of('2029Q2'):].min():.2f}%, against {oow[0]:.2f}% at the start")

# R11: what the measured speed leaves open: the downturn's size hardly moves across its range, its timing does
sp = R["how_fast_unemployment_follows_output"]
fast, slow = sp["at"]["the fast end"], sp["at"]["the slow end"]
late29 = [x["us_unemployment"]["2029Q4"] for x in (fast, case, slow)]
check("R11 across the range measured for how fast US unemployment follows output the downturn is nearly as large, and begins "
      "within the last quarter of 2027",
      sp["share_of_the_distance_a_quarter"] == gc.US_SPEED == regs["US"].speed and slow["speed"] < gc.US_SPEED < fast["speed"]
      and max(late29) - min(late29) < 0.6
      and "2027-10" <= fast["us_sahm_rule_month"] < case["us_sahm_rule_month"] < slow["us_sahm_rule_month"] <= "2027-12",
      f"unemployment at the end of 2029 {late29}% (fast end, the case, slow end); the Sahm rule in {fast['us_sahm_rule_month']}, "
      f"{case['us_sahm_rule_month']} and {slow['us_sahm_rule_month']}; unemployment at the end of 2027 {fast['us_unemployment']['2027Q4']}, "
      f"{u['2027Q4']} and {slow['us_unemployment']['2027Q4']}%")
# R12: what the model does without: interest rates that act late (paths decision 102)
lt = R["if_interest_rates_act_late"]
check("R12 if interest rates also acted late, at the size measured on 1965-2019 (paths/code/rate_effect.py), the cuts of 2024-25 "
      "would still be working through: the signal would come two to four months later and fewer would be out of work. The "
      "case does without it, since the lag is not settled, and says so",
      [x["quarters_late"] for x in lt] == [4, 6]
      and all(2 <= ol.month_index(x["us_sahm_rule_month"]) - ol.month_index(case["us_sahm_rule_month"]) <= 4 for x in lt)
      and all(case["us_out_of_work_average"] - 1.2 < x["us_out_of_work_average"] < case["us_out_of_work_average"] - 0.4 for x in lt),
      "; ".join(f"{x['quarters_late']} quarters late: the Sahm rule in {x['us_sahm_rule_month']}, {x['us_out_of_work_average']}% out of "
                f"work on average (the case {case['us_out_of_work_average']}%)" for x in lt))

print("The switches and the inflation setting")
# L1: the engine's own presets are switches too, reproduced exactly (their names apart)
off = []
for name, pick in ol.PRESET_OF:
    preset, rules = gc.PRESETS[name], ol.rules_of(ol.settings_of(pick), regs)
    if any(replace(rl, name=preset.name) != preset for rl in rules.values()):
        off.append(name)
check("L1 each of the engine's presets is a set of switches, rule for rule", not off and {n for n, _ in ol.PRESET_OF} == set(gc.PRESETS),
      f"{len(ol.PRESET_OF)} presets" + (f"; not reproduced: {off}" if off else ""))
# L2: one run has one naming: a switch that does not apply is put back, and switches that make a bundle name it
same = [ol.settings_of({"share": 0.6}) == ol.settings_of(), ol.settings_of({"base": "rent", "capture": 0.5}) == ol.settings_of(),
        ol.settings_of({"trigger": 3.0, "paid": "levy"}) == ol.settings_of(),
        ol.settings_of({"tariff_by": "us", "tariff_from": "2029"}) == ol.settings_of(),
        ol.settings_of({"income": "guarantee"}) == ol.settings_of({"policy": "guarantee"}),
        ol.settings_of({"policy": "erode", "expect": "anchored", "rescues": "on", "spending": "none", "tariff": 0.0,
                        "care": "trend"}) == ol.settings_of(),
        ol.settings_of({"policy": "erode", "tariff": 10.0})["policy"] == "erode",
        ol.settings_of({"policy": "dividend", "base": "rent"})["policy"] == "dividend"]
refused = 0
for bad_pick in ({"benefits": 2.0}, {"tariff": -1.0}, {"expect": "firm"}, {"policy": "care-tax"}, {"inflation": "falls"},
                 {"weather": "fine"}):
    try:
        ol.settings_of(bad_pick)
    except ValueError:
        refused += 1
check("L2 one run has one naming, and a setting or value the model does not have is refused", all(same) and refused == 6,
      f"{sum(same)} of {len(same)} namings settle alike; {refused} of 6 refused")
# L3: what each switch does, on the case: the share of the US workforce out of work on average over 2028 to mid-2032 (on
# one date the ranking turns on whether a two-year stimulus is still running)
sw = {k: v["us_out_of_work_average"] for k, v in R["switches"].items()}
avg, mid = case["us_out_of_work_average"], case["us_out_of_work"]["2032Q2"]
worse = ["central banks hold their rates", "central banks slow to cut", "expectations slipping", "expectations loose",
         "no deposit insurance", "no bank rescues", "no unemployment benefits", "spending cuts",
         "tariffs of 20 points by everyone", "tariffs of 20 points by the US", "care stops hiring"]
better = [k for k in sw if k not in worse]
check("L3 each switch moves the outcome the way it should, and each moves it: fewer out of work on average with more "
      "support, more with less",
      all(sw[k] > avg + 0.1 for k in worse) and all(sw[k] < avg - 0.1 for k in better)
      and sw["tariffs of 20 points by the US"] < sw["tariffs of 20 points by everyone"]
      and sw["central banks slow to cut"] < sw["central banks hold their rates"] and sw["expectations slipping"] < sw["expectations loose"],
      f"the case {avg}%; worse: {min(sw[k] for k in worse)}-{max(sw[k] for k in worse)}%; better: "
      f"{min(sw[k] for k in better)}-{max(sw[k] for k in better)}%")
# L4: how a guarantee is paid for: a tax on wages costs the spending of those who pay it; a levy on AI's income costs
# none and borrows less than borrowing all of it
g_b, g_w, g_l = (ol.run({"income": "guarantee", "paid": k}, regs, cm) for k in ("borrowing", "wages", "levy"))
debt = [float(x["out"]["US"]["debt_extra"][-1]) for x in (g_b, g_w, g_l)]
fin = float(np.min(g_w["out"]["US"]["d_fin"]))
check("L4 a guarantee paid for by a tax on wages or a levy borrows less; the tax costs demand, the levy none: what the levy "
      "changes is public debt, which it more than halves",
      debt[1] < debt[0] and debt[2] < debt[0] / 2 and fin < 0 and float(np.min(g_l["out"]["US"]["d_fin"])) == 0.0
      and sw["an income guarantee, taxed on wages"] > sw["an income guarantee, borrowed"],
      f"US debt added by the end, % of GDP: borrowed {debt[0]:.2f}, wage tax {debt[1]:.2f}, levy {debt[2]:.2f}; the tax's "
      f"drag on spending at most {fin:.2f}% of GDP")
# L5: benefits at their level: the replacement rate scales and is never above 1
lv = {b: gc.support_rate(regs["US"], ol.rules_of(ol.settings_of({"benefits": b}), regs)["US"]) for b in (0.0, 0.5, 1.0, 1.5)}
# ... and where a level replaces the whole wage of every group (Sweden's at four times, under its cap), the weights
# are their limit: no spending lost with a job, and finite
full = gc.wave_weights(regs["SE"], replace(gc.MODERN, support_level=4.0), cm, gc.Waves(split=True, absorb=True))
near = gc.wave_weights(regs["SE"], replace(gc.MODERN, support_level=(1 - 1e-9) / regs["SE"].replacement), cm,
                       gc.Waves(split=True, absorb=True))
check("L5 the benefits' level scales the replacement rate", lv[0.0] == 0.0 and lv[1.0] == regs["US"].replacement
      and abs(lv[0.5] - 0.5 * lv[1.0]) < 1e-12 and lv[1.5] == min(1.5 * lv[1.0], 1.0)
      and all(v == 0.0 for v in full["spend"].values())
      and all(abs(full[k][q] - near[k][q]) < 1e-6 for k in ("spend", "spend_trend", "spend_care") for q in gc.GROUPS),
      f"US replacement rate {lv[1.0]:.2f} today; {lv[0.5]:.2f} at half, {lv[1.5]:.2f} at one and a half times; with the "
      f"whole wage replaced the weights are their limit (Sweden, in care's existing jobs: "
      f"{full['spend_trend']['cognitive']:.3f} against {near['spend_trend']['cognitive']:.3f} a hair short of it)")
# L6: tariffs by the US alone: its own in full, the others' by their sales to it
tu = ol.rules_of(ol.settings_of({"tariff": 20.0, "tariff_by": "us"}), regs)
check("L6 tariffs raised by the US fall on the others by what they sell to it", tu["US"].tariff == 20.0
      and all(0 < tu[r].tariff < 20.0 for r in ("EA", "FR", "SE", "CN")),
      ", ".join(f"{r} {tu[r].tariff}" for r in gc.R))
# L7: a stimulus, an income guarantee, and the two together
X = R["switches"]
gu, st7, bo7 = X["an income guarantee, borrowed"], X["a stimulus"], X["an income guarantee and a stimulus"]
check("L7 an income guarantee is a smaller push than a stimulus and does not run out: on average over 2028 to mid-2032 more are "
      "out of work than with a stimulus and fewer than with neither; by mid-2032, with the two-year stimulus over, fewer than "
      "with the stimulus. The two together leave fewer than either, for more debt",
      sw["a stimulus"] + 0.5 < sw["an income guarantee, borrowed"] < avg - 0.5
      and gu["us_out_of_work_2032Q2"] < st7["us_out_of_work_2032Q2"] < mid
      and sw["an income guarantee and a stimulus"] < min(sw["a stimulus"], sw["an income guarantee, borrowed"])
      and bo7["us_out_of_work_2032Q2"] < gu["us_out_of_work_2032Q2"]
      and gu["us_public_debt_added"] < st7["us_public_debt_added"] < bo7["us_public_debt_added"],
      f"out of work on average: neither {avg}%, the stimulus {sw['a stimulus']}%, the guarantee {sw['an income guarantee, borrowed']}%, both "
      f"{sw['an income guarantee and a stimulus']}%; in 2032Q2 {mid}, {st7['us_out_of_work_2032Q2']}, {gu['us_out_of_work_2032Q2']} and "
      f"{bo7['us_out_of_work_2032Q2']}%; US public debt added {st7['us_public_debt_added']}, {gu['us_public_debt_added']} and {bo7['us_public_debt_added']}% of GDP")
# L8: spending sized to the shortfall, and what it cannot reach: the jobs AI has taken
f_ = ol.run({"spending": "fill"}, regs, cm)
fu = f_["out"]["US"]
fill8 = X["spending sized to the shortfall"]
taken = float(fu["u_star"][-1] + fu["out"][-1]) - regs["US"].u0
check("L8 spending sized to what output is short holds the four economies' output within two per cent of capacity and leaves six "
      "per cent of the US workforce out of work in mid-2032, where the case has over ten: what is left above the start is the "
      "jobs AI has taken, which spending does not bring back. It costs about two per cent of GDP a year, all borrowed; begun "
      "after half a point it costs little more and spares most of the downturn",
      fill8["four_output_worst"][1] > -2 and 5.7 < fill8["us_out_of_work_2032Q2"] < 6.3 and mid - fill8["us_out_of_work_2032Q2"] > 4
      and abs(fill8["us_out_of_work_2032Q2"] - regs["US"].u0 - taken) < 0.3
      and 1.5 < float(np.mean(fu["deficit_extra"][ol.month_index("2029-06"):])) < 2.8 and 8 < fill8["us_public_debt_added"] < 9.5
      and X["spending sized to the shortfall, after half a point"]["four_output_worst"][1] > -1,
      f"output at worst {fill8['four_output_worst'][1]}%; out of work in 2032Q2 {fill8['us_out_of_work_2032Q2']}% against {mid}%; jobs taken "
      f"{taken:.1f} points; {float(np.mean(fu['deficit_extra'][ol.month_index('2029-06'):])):.1f}% of US GDP a year from mid-2029, "
      f"{fill8['us_public_debt_added']}% in all")
# L9: a dividend from rent, and what shares do
dv = {k: X[k] for k in ("a dividend from half of land's rent", "a dividend from land", "a dividend from land and AI's income")}
check("L9 a dividend from rent borrows nothing and leaves fewer out of work the more rent it shares, but fewer than a stimulus "
      "does while that lasts: it moves money, most of it between people who would spend it. With AI's income in it the "
      "dividend grows as jobs go. Every response that supports output also holds shares up: they fall 29% in the case, 19 of "
      "it given and the rest the economy's doing",
      all(v["us_public_debt_added"] == 0 for v in dv.values())
      and [v["us_out_of_work_average"] for v in dv.values()] == sorted((v["us_out_of_work_average"] for v in dv.values()), reverse=True)
      and avg > dv["a dividend from half of land's rent"]["us_out_of_work_average"] and dv["a dividend from land and AI's income"]["us_out_of_work_average"] > sw["a stimulus"]
      and dv["a dividend from land"]["us_dividend_percent_of_gdp"]["2032Q2"] == gc.LAND_RENT
      and dv["a dividend from land and AI's income"]["us_dividend_percent_of_gdp"]["2032Q2"] > dv["a dividend from land and AI's income"]["us_dividend_percent_of_gdp"]["2029Q4"] + 0.3
      and round(case["us_household_equity_unwinding_most_pct"]) == 19 and round(case["us_household_equity_fall_most_pct"]) == 29
      and max(X["a stimulus"]["us_household_equity_fall_most_pct"], fill8["us_household_equity_fall_most_pct"]) < 23,
      f"out of work on average {[v['us_out_of_work_average'] for v in dv.values()]}% (the case {avg}%); paid out in 2032Q2, % of GDP: "
      f"{[v['us_dividend_percent_of_gdp']['2032Q2'] for v in dv.values()]}; shares down {case['us_household_equity_fall_most_pct']}% in the case, "
      f"{X['a stimulus']['us_household_equity_fall_most_pct']}% with a stimulus, {fill8['us_household_equity_fall_most_pct']}% with spending sized to the shortfall")
# I6: the inflation options
n_ = ol.N
holds, fades, stays, wv = (ol.push_paths(regs, n_, cm, k)[0] for k in ol.INFLATIONS)
k_hold = int(round(ol.HOLD / ol.DT))                    # the step at which the case's excess starts to fade: the end of 2027
half = int(round(push["US"]["half_life_years"] / ol.DT))
check("I6 inflation's options: the case holds the excess to the end of 2027 and then fades it at its measured pace; "
      "fading starts at once; staying never fades; the second wave adds three points in every economy through 2028 and "
      "is gone by 2030",
      ol.CENTRAL["inflation"] == "holds" and gc.month_label(k_hold) == "2027-12"
      and all(np.allclose(holds[r][:k_hold + 1], stays[r][0]) and np.allclose(stays[r], stays[r][0])
              and abs(float(fades[r][0]) - float(stays[r][0])) < 1e-12 and fades[r][12] < holds[r][12] for r in holds)
      and abs(float(holds["US"][k_hold + half]) / float(holds["US"][0]) - 0.5) < 0.02
      and sorted(wv) == sorted(gc.R) and abs(float(wv["SE"][24]) - ol.WAVE["points"]) < 1e-9 and float(wv["SE"][40]) == 0.0
      and abs(float(wv["US"][24] - holds["US"][24]) - ol.WAVE["points"]) < 1e-9,
      f"US excess {float(holds['US'][0]):.2f} (core inflation {ol.SINCE['US']['core_inflation'][1]}% in {ol.SINCE['US']['core_inflation'][0]}), "
      f"held to {gc.month_label(k_hold)}, half of it by {gc.month_label(k_hold + half)}; the wave {float(wv['SE'][12]):.2f} points at the end of "
      f"September 2027, {float(wv['SE'][24]):.2f} a year later")
# R10: stagflation is in the model only when expectations come loose
ar_ = R["around"]
st_, w0, w1, w2 = (ar_[k] for k in ("inflation stays where it is", "a second wave of inflation",
                                    "a second wave, expectations slipping", "a second wave, expectations loose"))
fd_ = ar_["inflation fades from now"]
check("R10 inflation that fades from now or stays costs little either way; a second wave with expectations loose sends "
      "the Fed's rate past 15% and leaves more out of work than any pace does",
      abs(st_["us_out_of_work_2032Q2"] - mid) < 1.0 and abs(fd_["us_out_of_work_2032Q2"] - mid) < 1.0
      and st_["us_policy_rate_high"][1] < 5
      and w0["us_policy_rate_high"][1] < w1["us_policy_rate_high"][1] < w2["us_policy_rate_high"][1]
      and w2["us_policy_rate_high"][1] > 15 and w2["us_out_of_work_2032Q2"] > ar_["the pace doubles every year"]["us_out_of_work_2032Q2"],
      f"out of work in 2032Q2: fades from now {fd_['us_out_of_work_2032Q2']}%, stays {st_['us_out_of_work_2032Q2']}%, wave {w0['us_out_of_work_2032Q2']}%, slipping "
      f"{w1['us_out_of_work_2032Q2']}%, loose {w2['us_out_of_work_2032Q2']}% (the case {mid}%); the Fed's high "
      f"{st_['us_policy_rate_high'][1]}, {w0['us_policy_rate_high'][1]}, {w1['us_policy_rate_high'][1]}, "
      f"{w2['us_policy_rate_high'][1]}%")

bad = [n_ for n_, ok, _ in RESULTS if not ok]
print(f"\n{len(RESULTS) - len(bad)}/{len(RESULTS)} checks pass")
sys.exit(1 if bad else 0)
