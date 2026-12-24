# Labor, machines, and what remains

Working repository for **Pinning the Wage to Scarcity and Technology** (Johan Båge and Stella Wilson) and the work around it.

- **The paper:** [SSRN 7226858](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7226858), under review. Its source, figures, code, checks and Lean formalization are in [`pinning/`](pinning/README.md).
- **In plain language:** [Why Are We Still Working This Hard?](https://wilsoniumite.com/2026/11/11/why-are-we-still-working-this-hard/)
- **Made with** Claude (Anthropic) and ChatGPT (OpenAI), under the authors' direction.

## The idea

The paper's central equation runs from a labor theory of value at one end to a land theory of value at the other. That makes it one account of why wages rose with productivity for two centuries, and of what would make them stop.

While machines are made mostly by people, every price resolves into hours, and the gains from better machines arrive as wages. If machines come to be made mostly by machines, prices resolve into land and the other things that cannot be produced. The gains then arrive as rent and as the return on capital, and AI is the candidate for that move.

The two worlds are one equation with one term moving: the labor it takes to replace an hour of labor. Its main ingredient, labor's share of the full cost of machinery, has fallen in the United States from about 0.68 in 1982 to 0.55 in 2023 ([data note](progress_and_prosperity/lambda/companion_note.md)).

## The model in four lines

The paper's model is a small economy that fits in four lines. Appendix B of the paper sets it out in full, and [`pinning/code/appendix_b.py`](pinning/code/appendix_b.py) solves it.

**Who is in it**

- **$`N`$ people.** Each supplies one hour of work a period, or none. Working costs a person $`\chi`$ in utility, and $`\chi`$ differs across people with distribution $`F`$. A person works when the baskets the wage adds are worth that cost: $`\log(1 + w/P_s) \ge \chi`$.
- **One owner household.** It does not work. It owns the land and the machines, and it gives every person one basket whether or not they work.
- **Competitive firms.** One final good takes one unit of each task $`x`$ between 0 and 1. Each task goes to a person or a machine, whichever is cheaper.
- **Machines.** A machine supplies one machine-hour a period and wears out at rate $`\delta`$. Building one takes $`a`$ machine-hours, $`\lambda`$ human hours and $`b`$ units of land. Its owner requires the return $`\rho`$.
- **Land.** A fixed flow $`T`$ of land services a period. It is the one input that cannot be produced.
- **Baskets.** All consumption is in baskets of one unit of the good and $`h`$ units of land.

**The four lines**

```math
\begin{aligned}
\text{ledger}\quad & p = w\,\tilde{\lambda} + r\,\tilde{b} \\
\text{wage}\quad & \gamma(x^*)\,p_m \;=\; w \;=\; (e^{\chi^*}-1)\,P_s \\
\text{clearing}\quad & T\,L_s(x^*)\,/\,B_s(x^*) \;=\; N\,F(\chi^*) \\
\text{claims}\quad & y_i = w\,n_i + \textstyle\sum_k h_{ik}\,\pi_k
\end{aligned}
```

- **Ledger.** Every price is the hours and the land embodied along its whole chain of production, valued at the wage and the rent.
- **Wage.** On the left is the cost of the machine-hours that tie with one human hour at the marginal task. On the right is what the marginal person must be paid to work.
- **Clearing.** The land supports $`T/B_s`$ baskets, and making them takes $`T L_s/B_s`$ hours. That equals the hours people offer.
- **Claims.** Who receives the wages, the rent and the interest. Here the owner household receives all the rent and interest and pays for everyone's basket.

**Every term**

| Symbol | Meaning |
|---|---|
| $`w,\ r,\ \rho`$ | The wage per hour, the rent per unit of land, and the return required on machines |
| $`p`$ | The price of anything produced. Two prices matter here: a machine-hour, $`p_m`$, and a basket, $`P_s`$. A subscript $`m`$ always means a machine-hour, and $`s`$ a basket |
| $`\tilde{\lambda},\ \tilde{b}`$ | The human hours and the land embodied in one unit, along its whole chain, with interest on the machines in the chain included. Without tildes, $`\lambda`$ and $`b`$ are the direct amounts in building one machine |
| $`\gamma(x)`$ | The machine-hours needed to do what one human hour does at task $`x`$. Tasks are ordered so that $`\gamma`$ rises with $`x`$ |
| $`x^*`$ | The marginal task. Machines do the tasks below it and people the tasks above |
| $`\chi^*`$ | The work cost of the marginal worker. People with lower costs work |
| $`F`$ | The distribution of work costs, so $`F(\chi^*)`$ is the share of people who work |
| $`N,\ T`$ | The number of people, and the land services available each period |
| $`L_s,\ B_s`$ | The human hours and the land one basket takes each period, counting the upkeep of the machines that make it |
| $`y_i,\ n_i`$ | Household $`i`$'s income, and its hours worked (0 or 1) |
| $`h_{ik},\ \pi_k`$ | Household $`i`$'s share of claim $`k`$, and the income paid on it: rent $`rT`$ on land, interest $`\rho K`$ on machines worth $`K`$ |

With a positive return, a basket costs more than $`w L_s + r B_s`$ by the interest on the machines behind it. At $`\rho = 0`$ the two coincide.

```mermaid
flowchart BT
    L["One ledger:<br/>every price is the hours and scarce inputs in its chain"]
    R["Replacement:<br/>the machine-hours that tie with one human hour"]
    O["Outside option:<br/>what it takes for the marginal person to work"]
    W(["The wage"])
    L -- machine rental --> R
    L -- basket cost --> O
    R -- caps --> W
    O -- floors --> W
    W -. a cost in every chain .-> L
```

The margin condition is Acemoglu and Restrepo's, and the price system is Leontief's and Sraffa's. Joining them prices the machine instead of assuming its rental, so the wage feeds back into the cost of its own replacement. Solving the left half of the wage line on the ledger gives the paper's equation (5), the wage relative to rent.

```math
\frac{w}{r} = \frac{\gamma(x^*)\,\tilde{b}_m}{1-\gamma(x^*)\,\tilde{\lambda}_m}
```

The denominator is that feedback: the wage is part of the cost of its own replacement.

The worker's outside option is priced on the same ledger, as the cost of a living basket. Solving the right half the same way gives the mirror of equation (5), with $`m = e^{\chi^*}-1`$ baskets in place of $`\gamma`$ machine-hours.

```math
\frac{w}{r} = \frac{m\,\tilde{b}_s}{1-m\,\tilde{\lambda}_s}
```

The mirror follows in two lines from the paper's equation (9) and the ledger. The paper does not print it.

## Two regimes, one equation

Equation (5) has two regimes. Write $`\Lambda`$ for the human hours, interest included, embodied in the machine-hours that replace one hour. It is the labor it takes to replace an hour of labor.

```math
\Lambda = \gamma(x^*)\,\tilde{\lambda}_m, \qquad \frac{w}{r} = \frac{\gamma(x^*)\,\tilde{b}_m}{1-\Lambda}
```

- **$`\Lambda`$ near one.** Machines are made of labor and waiting. Prices are dated labor, and the wage in goods rises with technology. A task where $`\Lambda`$ would exceed one cannot be automated at any wage.
- **$`\Lambda`$ near zero.** Machines are made by machines. Prices are dated land, and the wage is the land embodied in its replacement.

The switch comes when even the hardest human hour can be replaced by machines embodying less than an hour of labor. After it, technology alone caps the wage relative to rent. Before it, nothing does.

Our reading is that the record so far lies in the first regime. In the calibrated economy behind the essay, the switch is about a 35-fold machine improvement away, and it needs human advantage to be bounded, which is not established.

Past the switch, income goes to whoever owns the machines and the land. In the United States the richest tenth of households holds 67 percent of those claims. How the income divides between machines and land depends on the return on capital, which the model takes as given. What closes the return is an open question.

## What is new, and what is open

- **The real wage is a vector.** What an hour buys of a good is capped by the scarce input the good embodies. So wages can rise against reproducible goods, as Caselli and Manning show, while falling against housing. The same U.S. wage, deflated by durables and by shelter, diverged by a factor of 4.8 over 1964–2024.
- **The classical wage is a special case.** Set the hour equal to one basket and the formula returns a subsistence wage in Ricardo's sense. Malthus made the hour a produced thing from the supply side. The machine does it from the demand side.

Two cautions. How far the hour's purchasing power falls depends on how readily households substitute away from land, which we have only begun to measure. And the tests of the mechanism so far are inconclusive: what holds up is the accounting.

## What has been measured

| Measurement | Result | Where |
|---|---|---|
| The same U.S. hourly wage, deflated by durables and by shelter | Diverged by a factor of 4.8 over 1964–2024 | Paper, Section 9; [`pinning/`](pinning/README.md) |
| Site rent set against a subsistence bundle for every person | Covers 0.30 of it in 2025 (range 0.15–0.59); about 0.05 in the 1950s | Paper, Section 9; [`pinning/`](pinning/README.md) |
| Labor's full-chain share of machinery output | United States 0.68 (1982) to 0.55 (2023); world about 0.56 to 0.48 (1995–2022) | [`progress_and_prosperity/lambda/`](progress_and_prosperity/lambda/companion_note.md) |
| Claims on capital and land, by tenth of U.S. households, 2023 | The richest tenth holds 67 percent | [`provisioning/`](provisioning/STATE.md) |
| The participation mechanism, pre-registered, 31 European countries | Inconclusive | [`participation/`](participation/STATE.md) |

![The same U.S. hourly wage deflated by the consumer prices of durables, food, energy and shelter, 1950 = 100](pinning/paper/figures/fig_deflator_fork.png)

*The paper's Figure 5: U.S. average hourly earnings of production and nonsupervisory workers, deflated by four consumer price indexes.*

## What is in this repository

[`pinning/`](pinning/README.md) holds the paper and nothing else. Every other folder is a self-contained thread whose `STATE.md` says where it stands, what is open, and what was decided when.

| Folder | What it holds |
|---|---|
| [`pinning/`](pinning/README.md) | The paper: the LaTeX source and its eight figures, the scripts and vendored data behind every figure and every number in the text, the computer-algebra and numerical checks, the Lean 4 formalization, and the reproduction archive behind Appendix F. |
| [`outlook/`](outlook/README.md) | The current case (what we think is happening as AI takes over paid work, in seven points) and the model run behind watch.wilsoniumite.com, set 2026-11-13 from a clean slate: the crash engine of `paths/` with the case's inputs, each measured or stated. |
| [`provisioning/`](provisioning/STATE.md) | *What Pays for Consumption* (draft, `paper/draft.pdf`): what consumption is made of against what pays for it, who holds which claim, and a program for the United States. Also the essay linked above (`essay/`), its figures, the calibrated economy it uses, and notes on Tim Worstall's rebuttal. |
| [`paths/`](paths/README.md) | The dynamic model built for risk: the mechanism as paths over time at speeds set by three clocks (technology, recognition, institutions); the yield curve and its checks; the world crash model on a dated vintage. Public data only. |
| [`participation/`](participation/STATE.md) | Participation in the model's terms (sex, age, retirement, schooling, youth): a pre-registered test of the outside option's floor kink on a European country panel, with an explore/confirm country split. Run once on 2026-10-08: inconclusive. |
| [`progress_and_prosperity/`](progress_and_prosperity/PLAN.md) | The book program (`PLAN.md`: phases, chapter map, papers P1 to P5), the lambda series (is the labor content of machine production falling?), and data notes. |
| [`isolated-state/`](isolated-state/README.md) | *The Isolated State* (early, unchecked): the game [Isolated State](https://github.com/wilsoniumite/isostate) written down as maths. What a better machine does to pay, by what it is for and what it saves, with land free and with land full. The seed of a possible second paper. |
| [`dynamics/`](dynamics/README.md) | The dynamic extension, for a later paper: capital as time (waiting and build lags), a transition engine and its checks. |
| [`capability/`](capability/README.md) | Capability, education, experience: the talent/practice split, the machine mirror, task anatomy, the education race; the MORG premium-race data. |
| [`companion/`](companion/README.md) | The empirical schedule: the OEWS task panel, the wage-to-machine-cost grid, the revealed-adoption envelope, the right tail. |
| [`three-drivers/`](three-drivers/README.md), [`austax/`](austax/STATE.md) | Blog support, napkin-grade: data for a blog post, and Australian data for an Austaxpolicy article on the paper. |
| [`tools/`](tools/README.md) | Editing utilities shared across threads: word-level diff reports, reading views, HTML-to-PDF rendering. |

Several threads live on their own branches and have not been merged into `main`. Read a file from one with `git show origin/<branch>:<path>`, or switch branch on GitHub.

| Thread | Branch | What it holds |
|---|---|---|
| `stagnation/` | `claude/blissful-einstein-yphcqo` | *Understanding the Great Stagnation* (draft): measured output per hour as an equilibrium outcome, with predictions written down before the data were pulled. |
| `us-record/` | `claude/focused-bardeen-aciw2z` | The paper's model run through the U.S. record, 1950–2025, with hold-out tests. |
| `walls/`, `eras/` | `ccr-aad7391a-cfn1eu` | The upper end of the task schedule: the tasks machines cannot take at any wage, where automation lands, and rough sizes through history. |
| `consumption/` | `claude/nice-johnson-v2zp7f` | Blog support: the consumption machinery behind an earlier post, and a land-value-tax dividend run through it. |
| `landtax/` | `claude/friendly-ritchie-2ewxw8` | A teaching history of land taxation, by era. |
| paper rewrite | `claude/elegant-bardeen-7q0oxs` | A restructured draft of the paper (`pinning/paper/main_rewrite.tex`) and the option documents behind it. |

## Reproducing the paper

Python 3.12 or newer, with the packages in [`requirements.txt`](requirements.txt).

```
python -m venv venv
venv/Scripts/python.exe -m pip install -r requirements.txt   # Windows; use venv/bin/python elsewhere

cd pinning
../venv/Scripts/python.exe checks/check_pinning.py       # 51 checks: the recursion, the closure, the comparative statics
../venv/Scripts/python.exe checks/check_fan.py           # the fork's displays and its data anchors
../venv/Scripts/python.exe checks/check_cost_system.py   # 22 checks: network prices, income accounting, the purchasing-power bounds
../venv/Scripts/python.exe checks/check_interior.py      # 112 checks, about 90 seconds: Appendix B's equilibrium and every number quoted from it
../venv/Scripts/python.exe code/appendix_b.py            # prints Appendix B's and Figure 3's numbers
```

These four batteries ran green on 2026-11-27 with the versions in `requirements.txt`. [`pinning/README.md`](pinning/README.md) maps every figure and every reported number to the script and data behind it, and lists the remaining checks, the submission builds and the Lean build (Lean 4.33.0 with mathlib).

All data are public and come from primary sources: BEA, BLS, the Federal Reserve, FRED, Eurostat and the OECD. Pulls are cached beside the code that reads them, and a script stops if a source cannot be validated.

## How the work is done

- **Public data only**, from primary sources.
- **Every reported number is computed by a script in this repository**, and a check has to pass before a result enters a paper.
- **Judgment calls run as grids.** Where a classification can be argued, every defensible choice is run and the result is reported as a median with its range.
- **Each thread keeps a `STATE.md`**: where it stands, what is open, and a dated log of decisions.
- **AI assistance.** The theory and its central claims are the authors'. Claude and ChatGPT drafted parts of the formalization, proofs, code, figures and prose under the authors' direction. The authors reviewed the work and take responsibility for it; the paper carries the full declaration.

## Citing

```bibtex
@unpublished{bage_wilson_2026_pinning,
  author = {B{\aa}ge, Johan and Wilson, Stella},
  title  = {Pinning the Wage to Scarcity and Technology: Replacement, Exit, and the Rents of Non-Produced Inputs in a Task Economy},
  year   = {2026},
  note   = {SSRN working paper 7226858},
  url    = {https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7226858}
}
```

## Questions and corrections

Open an issue. If you can see what is wrong with the argument, that is the most useful thing you could tell us. The authors' addresses are on the paper's first page.

## History

On 2026-12-01 two finished or parked threads left `main`: `three-taxes/` (the fiscal architecture as labor's share falls, absorbed into `provisioning/`) and `long-record/` (*One Schedule, Seven Centuries*, parked before any data was pulled). Both are in history at commit 95f9a94: `git show 95f9a94:three-taxes/STATE.md`.

The repository was restructured on 2026-09-04 for submission. Until then it held the long draft *The Link*, the revision thread (now `dynamics/`) and `effort-accounting/` (now `pinning/effort/`). `git log --follow` traces every kept file across the moves, and the branch `lean-formalization` shows the August layout. Paths quoted in state files before that date refer to the old layout. Older notes cite a tag `pre-cleanup-2026-09-04`; it is not on GitHub.
