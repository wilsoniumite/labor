# STATE — provisioning (P2; resume point for the next session)

**Project:** P2, renamed and re-centred on 2026-11-10: *What pays for consumption* (working title). What consumption is
made of against what pays for it; who holds which claim; what a shift of payments between labour, capital and land does
to each household; and what it would take to change the holdings. The governing document is the draft, `paper/draft.md`; read it
first. `SKETCH.md` (v1, the plan the draft was built from) was retired on 2026-12-01 (last at 4f30c39); its open
decisions and its verify ledger are under "Open decisions" below. The companion is P1 (`../pinning/`), which says which way factor payments move.
**Authors:** Stella Wilson; Johan Båge probably; Luna possibly (her words, 2026-11-10).
**Collaboration:** same contract as the sibling threads: working format, sequencing and drafting delegated to Claude;
checks gate absolutely; direct critique over validation; her voice pass re-voices any prose that enters a paper. Code
in plain functions, notebook-cell style.
**Register for prose** (her instruction, 2026-11-10): "please don't be too poetic or terse, nor patronising. A paper
that most smart people would read." Full sentences, terms defined once, no aphorisms, no clipped notes.
**And after reading the first draft** (2026-11-10): "making it more standalone, timeless. People haven't read our
previous 19 point error, or our other paper. They might have heard of the other papers, so referencing them is good
for authority, but you can't rely on someone having read them. And the paper needs to be a fraction more weighty given
the subject matter. Still not poetic or patronising, but a kind of quiet confidence, and the worry of someone who is
usually calm and collected." So the paper describes its own model and data, cites the other paper as a source and
never as a prerequisite, and does not mention the earlier reading of the nineteen points.
**The wall:** this repository is public. Public data only.
**State as of:** 2026-11-10, seventh unit. Assemblies 1 and 2 (first cut) built and gated; sketch v1; the draft in
`paper/` revised to stand alone and given a program for the United States (Section 9), every number in it tied to the
tables by `checks/check_draft.py`; and an essay for general readers in `essay/` ("Why Are We Still Working This
Hard?", the third version: about 5,200 words and eight figures, built on one thread and ending on what there is to
hope for), in her voice, every number in it tied to the tables by `checks/check_essay.py`. Since then (to
2026-12-01): she published the essay on 2026-11-11 with her own edits; Tim Worstall published a rebuttal on
2026-11-20, answered point by point in finding 18, with `code/paygap_split.py` for the pay gap.

## For her, first

**P1's Section 9 needs restating; the Economic Modelling package went on 2026-11-03 without it, so it is now for the
revision round.** `../pinning/paper/main.tex` says
"consumption remains substantially more labor-financed than production is labor-intensive ... a gap of about nineteen
percentage points" (Section 9, Figure 7, Appendix F). The gap is a difference of definitions. BEA's production account
counts machines' wear as capital's and sets taxes on production and imports beside the factors; the financing account
is in incomes, which are net of wear. With wear traced back into the labour, capital and land that rebuild the machines,
and taxes and imports set aside, labour makes 0.658 of what consumption buys in 2023 and finances 0.658 of it, and over
2004–2023 the two differ by 0.000 on average (between −0.025 and +0.020). `checks/check_one_basis.py` Q4 and Q6 hold
the numbers. Nothing in `../pinning/` was changed. What the two accounts do show is worth saying there: built from
different data, they agree. The October rewrite (*What Machines Cannot Make*) does not carry the claim; `main.tex`,
the version in the Economic Modelling package, does.

**The draft no longer mentions the earlier reading, or the words "nineteen points"** (her call after the first draft:
the paper stands alone; and her question on the revision, which had kept one sentence of it in the introduction).
Section 3.3 reconciles the Bureau's 0.472 with 0.658 step by step and says no more than that; Figure 1's note reads
"wear, taxes and imports". The correction to `main.tex` is still hers to make there.

**Read the agreement for what it is.** Income and product are two sides of one ledger, so the two accounts should
agree once they are on one basis, up to what is saved, taxed or traded. The finding is that the earlier comparison was
not on one basis, and that the financing account's central case sits where the production side says it should. The
draft says so in Section 3.3. It is a correction and a cross-check more than a discovery.

**The essay is published, and `essay/essay.md` is now her published text** (wilsoniumite.com, 2026-11-11, aligned
on 2026-12-01; the drafting note is gone). Two places differ on purpose: the note on how it was made says "Claude"
where her post names the model's version, and the sources keep their italics. Her text carries one error that
Next 0a lists: the sixteen hours are credited to the BEA input-output tables. Three places where the essay says more
than the paper does are under finding 14.

**Worstall's rebuttal moves five things in the essay** (finding 18, Next 0a). One is a plain error in the published
opening that is not in `essay/essay.md`: it credits the sixteen hours to the BEA input-output tables; they come from
the BLS output-per-hour series. The others: say "paid work" and add the housework literature; give the pay range and
say about two-fifths of the eighteen hours is prices and benefits; add land as a fourth caution; link the second
paper, where the account he says is missing is kept.

## Her calls, 2026-11-10

1. **P2 is this paper** ("P2 renamed, I think"). `../progress_and_prosperity/PLAN.md` carries the new entry.
2. **three-taxes is absorbed** ("Three taxes probably won't get revived by me so you can absorb it if you want").
3. **Capital is in** ("Yes, I realise now we need to tackle capital").
4. **The distortion conjecture is conditional** ("Sure on distortion"): a section only if the participation test
   supports it.
5. **Authors and register** ("Johan will probably be on it. Luna might be too. Keep going, I want to see where you
   take this"), with the register above.
6. **The paper recommends a mix, for the United States** ("yeah, lets put the mix into the paper, puts some action
   behind it"; "USA"). This replaces the earlier stance that instruments appear only where they size a base.
7. **Weave it in; more pictures; what the United States does now** ("Yeah, weaving it in is good, and having more
   tables and figures is good. Right now, section nine reads like a blob of numbers in prose. I want more pictures,
   and i want to know what the US does now and how those should be changed").
8. **Her storyline for the moral claim** ("Current wealth holders justify that wealth because standard thinking
   attributes that wealth to work, intelligence, and giving back to society. The idea that money represents value,
   and therefore what you contribute to society. I think that framing is fine, so long as it is true, and [this] is
   what we have to do to make it most true"), with her questions: is it fair, does it fall apart if machines do nine
   tenths of the work, is half and half the better rule, and can an arbitrary number be escaped. Section 10 is the
   draft answer; she has not yet accepted it.
9. **One more piece, a long one, for her readers** ("head to my blog, wilsoniumite.com, and read all my posts that have
   anything to do with economics. I know many of them have errors, but I think taken together, along with your work
   here and in the repo, they begin to paint a rather complete picture of something substantial ... Take my voice, and
   the voice of your paper here, with all the weight that is justified by all the information we've collected, plus
   maybe a bit more for a strong, educated guess backed by my intuition and yours ... Write so that my average reader
   would understand. no jargen, references explained in place to add authority. Visualizations. Spark curiosity, ask
   the key questions and then answer them as best you can. Timeless, standalone, the reader should not have to know my
   writing, or yours, or any econ papers. Just a smart reader").
10. **The missing piece is time** (sent while the essay was being finished, with her paper *The Unpriced Value of
   Time*, June 2026): "Even if machines don't get much better, perhaps we are still working more than we need to?
   Meaning, the economy can't accurately measure the price and value of leisure?" The essay's section "Are we already
   working more than we need to?" was the first answer.
11. **Time is not a section** ("No, I don't think it is just it's own section necessarily. Let's pause, take a step
   back, think about the big picture, and rewrite from a blank slate"). Claude proposed the frame: a wage is a price
   and a ticket (and a place); the ticket spoils the price, which is the cost in time already paid; the price shrinks
   the ticket, which is the cost in share that may be coming; one repair, a second ticket made of ownership.
12. **Theory and feel may carry the time half** ("I agree it's hard to measure, but easy to feel. This is a situation
   we may need to lean on theory and vibes a fraction more than measurement. But I leave it all up to you"). The
   rewrite does that in one place, "Why can't we take it as time?", and says there that it is doing it.
13. **What the reader should leave with** ("A feeling like they understand the truth, whatever that is, and maybe some
   hope. To do that by the way, they need to also want to read it, and finish reading it"). The third version is the
   answer: half the length, one thread to follow (where the twenty-four hours went), and a last section on the grounds
   for hope that the evidence supports.

## Claude's calls, in her veto window

- **The folder is `provisioning/`**, after the old P2's provisioning identity. A placeholder; rename freely.
- **three-taxes stays where it is.** Only its `STATE.md` header changed. (Retired from `main` on 2026-12-01; in history at 95f9a94. Its GDP file moved to `data/GDPA.csv`.)
- **The spine is positive, with one benchmark** (a household matched to its basket), up to Section 8. Section 9 then
  recommends, on her call 6.
- **What the program contains** (Section 9; every size from `code/program.py`). A holding in common of about a fifth,
  paid as an equal dividend: the corporate income tax put on a cash-flow base at its present 21 percent, a tax on the
  growth of land rent, charges on the commons, and purchases for the remainder. Funded saving out of wages for the
  four tenths above the median, whom no holding in common can match. Contributions on wages replaced step by step by a
  tax on consumption. No further tax on the return to capital, and no universal income beyond the dividend.
- **"Matched" in Section 9 is the share identity's sense**: a group's share of the claims on capital and land equals
  its share of labor income. Transfers and baskets are left out of that arithmetic, and the section says the sizes
  are for the average basket.
- **Section 10 is a draft of the authors' position on fairness**, written to her storyline and hers and Johan's to
  change. Judgments made on their behalf there: that the standard of contribution is "a reasonable standard"; that a
  tax on the growth of rent is "a fair division" between people who bought land in good faith and the public; that
  inherited capital is left aside; that a second premise is needed (no one left without means) and that the dividend
  is how the program meets it. What it adds to her storyline: pay measures what would be lost if the person stopped,
  so a worker's contribution falls when a machine learns the job; and the share held in common is an outcome of the
  standard, about half in the model's limit, with two numbers still chosen (the public's stake, and what is enough).
- **How Section 9 was made less of a blob.** Table 4 sets what the United States does now beside what the program
  would change; four figures carry the sizes (where each group stands, what a holding in common would pay, the years
  of saving, what is taxed now); the prose keeps the argument and few numbers. The statute citations moved to
  Appendix B.
- **What in Section 9 is argued and not computed.** That a tax on all spending at one rate is neutral in the model
  economy and paid in proportion to income (it follows from hours being fixed and the required return unchanged; the
  shares themselves are held). That a stake taken through a cash-flow tax pays out less while capital grows.
- **The paper no longer opens on a gap.** After assembly 1 it opens on the three accounts agreeing, and its subject is
  who holds the claims (`SKETCH.md` at 4f30c39, "What changed from v0").
- **Corporate income that is not paid out is counted as the households'**, in proportion to dividends. Without it every
  decile looks more dependent on labour than it is (check W2 shows both).
- **P1 is not touched.**
- **The companion economy is the rewrite's** (*What Machines Cannot Make*, October 2026, the PDF she uploaded; its
  source is not in this repository). `code/paper_path.py` re-derives it from the printed equations and parameters.
- **The draft is Markdown** (`paper/draft.md`), with a script that renders it to HTML and PDF for reading. No TeX is
  installed in the cloud session; pandoc turns the same file into LaTeX when she wants it in Overleaf. Its two
  displayed formulas are written so that pandoc can set them in the text's font (no math font is installed either).
- **The draft has no footnotes.** What is provisional is said in the text where it is used, and in a status note at
  the top.
- **The draft's names for the groups** are the poorer half, the next four tenths and the richest tenth. The code and
  the stored tables keep "bottom half" and "top tenth".
- **Coverage is quoted from the rewrite** (0.33, range 0.18 to 0.59, its Section 10.1), not from the September version
  (0.30, 0.15 to 0.59), because the rewrite is the companion the draft cites.
- **Two citations were added to the sketch's list** once Crossref confirmed them: Sinai and Souleles 2005 (owning as a
  hedge against rent) and Freeman 2015.
- **The paper is in American spelling** (labor, center, gray), as *What Machines Cannot Make* is. The figures follow.
  The code, the stored tables and these notes keep their spelling.
- **How the paper stands alone.** The model economy is described in Section 6.1 and stated in Appendix A, with its
  parameters, targets and path; Båge and Wilson (2026) is cited for the derivations. The data and methods are in
  Appendix B. The second account is described where it is used (Section 3.3) and is no longer called "the financing
  account". The reference list follows the October paper's style, without DOIs or notes; what is unconfirmed is in the
  drafting note at the top of the draft and under "Open decisions" below.
- **Where the weight is.** The introduction says why the position is worth examining before anyone knows whether it
  will matter; Section 8.3 calls the rising price of ownership in years of wages "the most troubling result in the
  paper"; the conclusion ends on settling ownership "while it is still cheap to settle". Nothing else was raised in
  pitch. If it reads as too much or too little, those three places are the dial.

- **The essay's shape (third version).** One thread: what forty hours made in 1973 takes sixteen hours to make now,
  so twenty-four were freed; eighteen never reached ordinary paychecks (the price shrinking the ticket) and six reached
  them and were taken as more things (the ticket spoiling the price). Then the model as both carried to the limit, the
  repair (a second ticket, which has to be ownership), what it would take, fairness in three paragraphs, what it will
  not fix, and four grounds for hope: making enough is nearly solved, most of the repair can still be done as a trade,
  every piece exists somewhere, and the same machines give two worlds that differ only in who holds the tickets. The
  sorting of claims and the sources come after the ending, for the careful. Cut from the second version (and in the
  repository's history at e8dce73): the second count of the dollar, the model's rules as a list, the table of what the
  United States does now, the detail of the land tax's transition, the comparison with a basic income, and six figures.
  The first version is at a45365a.
- **Where the essay corrects the blog.** The economy does not seize up for want of customers (the owners are the
  customers); the long-run income is mostly the return on machines and only then the rent of land, so a land tax is not
  most of the answer; a tax on what machines earn lands on wages; a benefit paid from today's taxes is, for 68 cents in
  the dollar, wage earners paying each other; and of the gap between output per hour and ordinary pay since 1973, a
  fifth is income moving from pay to ownership and two-fifths is pay spreading out among workers.
- **How the time half is handled.** Her paper's argument in words that hold whether need is a constraint or sits
  inside preferences (finding 16); one paragraph that asks the reader to consult their own experience, labelled as not
  being evidence; then three pieces of evidence of a harder kind (where free time did arrive, Alaska, the experiment),
  with the experiment read as a caution as well as support; and her third proposition kept, that the gain is real and
  cannot be had for nothing, answered later by a floor paid from what is held in common.

## What exists

| File | What it is | Gate |
|---|---|---|
| `code/one_basis.py` → `data/one_basis.csv`, `data/one_basis_vintage.json`, `data/nipa_corporate.csv` | What consumption is made of, 1997–2023, with machines' wear traced back into the claims that rebuild them; shelter and the rest apart | `checks/check_one_basis.py`, 18 green. Needs the BEA files in the gitignored cache (`python3 code/one_basis.py --pull`). The engine reproduces the λ thread's series to 1e-16 and `chains.json`'s investment bundle to 1e-16 |
| `code/exposure.py` → `data/exposure_deciles.csv`, `data/exposure_groups.csv` | Each income decile's income against what consumption is made of, 2004–2023; who holds which claim; shares of income at other labour shares and common shares; the 2004–2023 shift-share | `checks/check_exposure.py`, 16 green. Reads only files in the repository |
| `code/paper_path.py` | The rewrite's calibrated economy, re-derived; who is paid along the path, what the claims cost, who bears a tax on interest | `checks/check_paper_path.py`, 25 green |
| `code/rent_base.py` | The site-rent base a person against income, a poverty-line bundle and GDP, 1947–2024 | `checks/check_rent_base.py`, 5 green |
| `code/wage_shortfall.py` | Where the production wage fell short of its 1950–73 pace | **Not gated here.** It reads the backward model's panel, on `claude/focused-bardeen-aciw2z` (at 457e38b) |
| `code/paygap_split.py` | The essay's eighteen hours divided four ways, 1973–2024: owners 20%, pay spreading 38%, consumer against output prices 17%, the rest (benefits, measures that do not line up) 25%; and ordinary pay after four price indexes (×1.03 to ×1.35) | **Not gated here**, as `wage_shortfall.py`: it reads the backward model's panel. The prices leg uses the GDP deflator in place of the business-sector deflator, which could not be fetched |
| `code/one_basis_tables.py` | The stored tables read without the BEA files (what is made; the financing panel; the Bureau's published grouping) | used by the figures, the decile account and the draft's check |
| `code/nipa_fiscal.py` → `data/nipa_fiscal.csv`, `data/nipa_fiscal_vintage.json` | What the United States taxes and pays out, by kind, 2000–2024 (BEA Tables 3.1, 3.5 and 3.12) | needs NipaDataA.txt in the cache to rebuild; the stored table is what everything reads, and `check_program.py` Q9c ties its vintage to the one-basis account's |
| `code/program.py` | The sizes behind Sections 9 and 10: how far each group is from a matched position, with and without a fifth in common; what a common fifth pays; the years of saving that close the gap; taxes on corporate income and the growth of site rent as claims the public could hold; taxes and benefits by kind; who is paid for what along the model's path under the program | `checks/check_program.py`, 18 green. Reads only files in the repository |
| `code/figures.py` → `paper/figures/` | The draft's eleven figures | drawn from the stored tables; colours validated with the dataviz skill's script |
| `code/essay_figures.py` → `essay/figures/` | The essay's eight figures, each carrying its finding as a title; `fig_band` is a sketch with no data | drawn from the stored tables and the scripts above; `fig_pay` and the split of the freed hours in `fig_hours` need the backward model's panel as an argument |
| `essay/essay.md`, `essay/build.py` → `essay/essay.html`, `essay/essay.pdf` | "Why Are We Still Working This Hard?": the essay for general readers (her published text, aligned 2026-12-01; then a sorting of its claims and a list of sources; 15 pages, eight figures) and its reading copies | `checks/check_essay.py`, 69 green: the same test as the draft's, on the essay, and it holds each quotation and outside fact as it was read at its source. With the backward model's panel as an argument it holds the figures for ordinary pay too (78 green). Her edits removed one gauge (B8) |
| `paper/draft.md`, `paper/build.py` → `paper/draft.html`, `paper/draft.pdf` | The draft (about 15,000 words, 33 pages, five tables, eleven figures, two appendices) and its reading copies. Needs pandoc and Node's playwright | `checks/check_draft.py`, 173 green: each sentence or table row that prints a number is rebuilt from the tables and must be in the draft, and numbers given in words sit inside stated bands. It also holds Appendix A's parameters, targets and path against `code/paper_path.py`. With the backward model's panel as an argument it holds Section 5's wage accounting too (177 green) |

Run from this folder: `python3 checks/check_one_basis.py`, `python3 checks/check_exposure.py`,
`python3 checks/check_paper_path.py`, `python3 checks/check_rent_base.py`, `python3 checks/check_program.py`,
`python3 checks/check_draft.py`, `python3 checks/check_essay.py` (numpy, pandas; the first also scipy and openpyxl
through `../paths/code/chains.py`). All seven were green on 2026-11-10: 18, 16, 25, 5, 18, 173 and 70. To rebuild the
reading copies: `python3 code/figures.py`, then `python3 paper/build.py`; and `python3 code/essay_figures.py [panel]`,
then `python3 essay/build.py`.

**Not held on this branch**, and said so in the draft: Section 5's wage accounting (`code/wage_shortfall.py`, the
backward model's panel) and Section 7.4's land-tax figures (`consumption/lvt/NOTES_us.md` on the `consumption`
branch). Both were read against their sources on 2026-11-10 and match. The essay uses the same two sets of figures and
its check lists them in the same way.

**Read at the source for the essay, 2026-11-10** (pages not stored; `checks/check_essay.py` section Q holds what the
essay prints): Keynes's essay; Paine's *Agrarian Justice* (en.wikisource.org) and George's *Progress and Poverty*
(Project Gutenberg 55308); 29 U.S.C. 207 (law.cornell.edu); the Nobel citations for 1973 and 2024; the abstracts of
Acemoglu and Restrepo (2018, 2022), Caselli and Manning, Korinek and Suh, Jones and Marinescu, and Vivalt and others
(Crossref, nber.org); the Alaska dividend table (pfd.alaska.gov) and fund value (apfc.org); Norges Bank Investment
Management's "About the fund"; the Swedish Pensions Agency's "National public pension". **Refused or failed:**
fred.stlouisfed.org (the hours-worked series; the essay uses no hours series and cites the statute instead) and
ato.gov.au (Australia's compulsory saving rate; left out).

**Read at the source for the reply to Worstall, 2026-11-20** (pages not stored): his post
(timworstall.substack.com, "Problems With Wilson's Blog And 'Why We're All Working This Hard'", and the Piketty and
Zucman chart in it); the essay as published (wilsoniumite.com, 2026-11-11); the NBER abstracts of Aguiar and Hurst
(w12082), Ramey and Francis (w12264), Ramey (w13985), Nordhaus (w10433, w21547); the full text of Nordhaus's
singularity paper (the version he links); Larson, "New Estimates of Value of Land of the United States" (BEA
WP2015-3); the Brookings summary of Rognlie (2015). **Refused or failed:** fred.stlouisfed.org (no answer; the
business-sector deflator, compensation per hour, wages and salaries apart from benefits), download.bls.gov and
bls.gov (403), api.bls.gov (daily limit). Nothing was substituted except as `code/paygap_split.py` says.

**Data fetched this session** (all from apps.bea.gov, into the gitignored cache
`../progress_and_prosperity/lambda/data/cache/`): the two input-output zips, ValueAdded.xlsx, GrossOutput.xlsx, Fixed
Assets sections 2 and 3, NipaDataA.txt and SeriesRegister.txt. Six of the seven files `chains.json` records are
byte-identical to its vintage; NipaDataA.txt is newer (4 November 2026). Nothing was substituted.

## What the seven units found

1. **Three accounts agree** (B1). Labour makes 0.658 of what consumption buys, finances 0.658 of it, and is 0.666 of
   households' income once corporate income that is not paid out is counted. The first two differ by a point on average
   over twenty years. P1's nineteen points are wear (+0.079), taxes and imports (+0.128) and the engine (−0.021).
2. **Who holds the claims** (B3). The bottom nine tenths are long labour by about a tenth of income; the top tenth is
   short by 0.14 and holds 0.67 of the claims on capital and land (0.62 in 2004). Everyone together is exposed by
   +0.008.
3. **The shift so far is small, and most of it is not between claims** (B3, B4). 2004–2023: the top tenth gained 4.2
   points of market income, 1.4 from payments moving between claims and 2.8 from holding more of each. The next four
   tenths lost 4.1. The bottom half's share barely moved.
4. **Shelter is where a wage earner is most exposed** (B2). Labour is 0.23 of the factor cost of shelter and 0.74 of
   the rest; a household on wages alone that spends 30–40% on shelter is exposed by 0.42–0.47.
5. **A common share of about a seventh holds the bottom half** (B6) at any labour share; nothing short of 0.86 holds
   the next four tenths.
6. **A tax on the return to capital is paid by wages** (B6): at 20%, revenue 6.3% of income, wages −6.1, real income
   −6.5%. A cash-flow tax or a purchase moves the same share with nothing else changed.
7. **The window** (B6): the claims on interest and rent cost 6.7 years of the wage bill today and 48 at t = 1.
8. **The floor is cheaper than it was** (B5, B6): 9–18% of GDP in 2024, 18–35% in 1975, 27–52% in 1955.
9. **The stagnation is mostly not a land story** (B4): shelter's price is 8% of the wage's shortfall and labour's share
   16%; slower output per hour is 42% and dispersion inside labour 30%.
10. **Corrections the draft's own check and reading pass forced.** Labour pays for 8 points more of spending from
    current income than it makes (7 on average), not 7. Taxing only the growth of rent does not avoid a fall in the
    price of land: the price falls by the share of value that growth accounts for (40% at 2 and 5 percent), against
    85%. Net surplus is not "several times" the cost of a floor: the floor is 14 to 27 cents of the consumer's dollar
    and net surplus 30.5. The financing account's bounds are 12 points below its centre and 14 above on average.

Also from the session, belonging to other threads and not landed here: a no-change benchmark for the backward model's
out-of-sample splits (the main case 5.2 against 4.6 from 1995, 12.7 with the utility held after 1990; 6.7 against 13.6
from 1985); in the stored main case land's share of a machine's cost is 0.33 in 1950 and 4e-8 in 2024, and labour's
lost share of income since 1970 goes to interest (5.1 of 6.4 points), not land (0.3). Those are `us-record`'s to keep
or drop.

11. **What making the paper stand alone turned up.** The second account has three parts, and the paper now gives them:
    labor income pays for 65.8% of consumption in 2023, other current income for 23.6%, savings or borrowing for 10.6%.
    The four tenths above the median lose the most points under a larger shift (11.0 against 4.6), but in proportion to
    its own share the poorer half loses slightly more (32% against 28%); the draft says both. Baxter and Jermann's
    finding is about the returns to human and physical capital, not labor and capital income, and the draft now says
    what their abstract says. On the model's path income is 32 times as large at t = 1 and the real wage 9 times, so
    the path is about the division of a gain, and the draft says so.

12. **The size of the task, and how the program divides it** (Section 9). For every dollar of labor income the poorer
    half has 24 cents from capital and land, the next four tenths 27, the richest tenth 96; a matched group would have
    51. The poorer nine tenths hold about half the claims that would match them, and 31.7% of all the claims would
    have to pass to them: 9.4 points to the poorer half, 22.3 to the next four tenths. A fifth in common leaves the
    poorer half 1.0 point short and the next four tenths 19.2. The corporate income tax (8% of the income of capital
    and land) and the growth of site rent (5 to 8% after 25 years at 2%) come to 13 to 16%, about a seventh, which is
    what keeps the poorer half's share whole. A common fifth pays $4,493 a person a year, 29 to 58% of a poverty-line
    bundle. Saving 5% of wages closes the upper middle's gap in 34 years at a 5% return (17 at 10%); with labor paid
    what it is paid at t = 1, in 76.

13. **What the United States does now, and where the standard of contribution leads** (Sections 9 and 10). Of all taxes
    and contributions in 2023 ($7,147bn): personal taxes 40%, contributions on wages 25%, sales and other taxes 17%,
    property taxes 10% ($697bn), taxes on corporate income 9% ($608bn). Social benefits $4,144bn, none paid to
    everyone; a common fifth ($1,515bn) would pay out more than Social Security ($1,357bn). In the model economy under
    the program, what is held in common (the public's fifth of the return to capital, and the rent of land above what
    it paid at the start) is 6% of income at the start, 40% at t = 1 and 48% at t = 2, while work goes from 60% to 17%
    to under 1%. So "half and half" is where the program arrives, not a number put in. And the exposures cancel
    (+0.10, +0.115, −0.14; everyone +0.008), so before a shift matching is an exchange; after it, a transfer.

14. **Three things the essay says that the paper does not, and probably should.** (a) Paying the profits tax out as a
    dividend means replacing 608 billion dollars a year of general revenue; Section 9.2 calls that revenue "within the
    public's reach" and does not say it is already spent. (b) Past t = 1 the real wage levels off at about ten times
    its starting value while income grows another fifty-seven-fold; at t = 1 an hour's pay buys 14 times the goods and
    rents a twelfth of the land. (c) With a required return of 5 percent in place of 10, rent takes more than interest
    at t = 1 (0.46 against 0.38) and labour's share is nearly the same (0.16 against 0.17), so how the owners' income
    divides between machines and land depends on the return, and labour's share hardly does.
15. **One source has moved.** The summary of Vivalt and others (NBER 32719, revised August 2026; QJE 2026) now reports
    a 4.2 point fall in participation, one to two hours a week, and other income lower by about 1,900 dollars a year.
    The blog's June post quotes the 2024 version (2.0 points, 1.3 hours). The essay uses what the page says now: about
    a sixth of the transfer was taken as time, most of the freed time went to leisure, and job quality did not improve.
16. **The paper on time, as it bears on this one.** Its third proposition and fifth remark are this paper's program
    from another side: the gain from letting people refuse is real, is a transfer unless the base that pays for the
    floor is widely owned, and "the efficiency case for dispersed ownership" follows. One caution for a referee: the
    wedge comes from putting subsistence outside preferences as a hard constraint. With need inside preferences
    (Stone–Geary), the wage equals the person's own money value of an hour and the result becomes the familiar one
    that money measures the time of the poor cheaply. The essay's wording is true under either. And the experiment
    in finding 15 does not look like a corner: at a corner the whole transfer would be taken as time.

17. **Three numbers for time, two of them held here.** From series stored in `../paths/cache/` (OPHNFB, HOANBS) and
    population: output per hour in nonfarm business in 2024 is 2.51 times 1973's, so forty hours of 1973's output take
    15.9 hours; hours worked in nonfarm business for each head of population are 10 percent higher in 2024 than in
    1973 (11 percent higher than in 1950). With the backward model's panel: ordinary pay over prices other than shelter
    is 1.19 times 1973's, so forty hours' pay then takes 33.7 hours now; and of the gap between the two since 1973
    (0.75 in logs), pay spreading out is 38 percent, the fall in labour's share 20 percent, and 42 percent is left
    over. This is a different division from Section 5 of the draft, which measures the shortfall against the pace of
    1950 to 1973; the essay uses only this one.

18. **Worstall's rebuttal, point by point** (2026-11-20; read 2026-11-20). *Hours, his best point:* the essay's
    "none of it as time" holds for paid work only. Aguiar and Hurst find leisure up 6–8 hours a week for men and 4–8
    for women, 1965–2003, women's from less housework; Ramey finds women's housework down about 18 hours over the
    century and men's up 13, per head slightly up, and Ramey and Francis find leisure per head "approximately the same
    now as it was in 1900". His 60-to-15 hours is British and unsourced. *Pay, partly right:* not the 1994 error he
    names (the essay uses business-sector output and already gives owners only a fifth); Krugman's argument rests on a
    stable labour share, which held to about 2000 (BLS index 112 in 1973 and 2000) and not since (97 in 2024). But the
    headline compares pay without benefits at consumer prices with output at output prices: `code/paygap_split.py`
    gives owners 20%, spreading 38%, prices 17%, the rest 25%, so his objection covers about two-fifths of the
    eighteen hours, and ordinary pay since 1973 is ×1.03 on the all-items CPI, ×1.19 on the essay's index, ×1.32 on
    the PCE index. *Land, the argument that matters:* his farmland history is right and neither paper mentions it;
    against him, his own chart shows housing rising as farmland vanished, Larson puts farmland at 47% of US land area
    and 8% of its value (developed land 6% and 51%), Rognlie finds the only long-run rise in the net capital share is
    housing, and site rent here rose from 3.5–5.8% of disposable income in 1975 to 4.3–7.1% in 2024. The wage's
    ceiling, "a twelfth of the land" and most of the "about half" in common rest on land staying scarce; the essay
    should say so. *Nordhaus:* the 200% a year is in the paper, in a model with no land, and he concludes the
    singularity "is not near". *Wrong:* the four-way split, depreciation and foreign profits (the paper's Table 1
    separates pay, wear, net surplus, taxes and imports, traces wear back, bounds the self-employed at 0.621–0.687, and
    the input-output tables count US production only; the essay links P1, not this paper); "the govt's putting up
    nothing" under full expensing (it forgoes a fifth of the cost the day the machine is bought); and poverty measured
    before transfers (the essay's floor is the cost of paying everyone the line, so how the poor are counted does not
    enter; his 2% child-poverty figure is unsourced and was not checked).

## Open decisions (moved from `SKETCH.md` sections 10 and 11 on 2026-12-01)

Numbered as they were in the sketch; 3 and 4 were decided on 2026-11-10 (the paper recommends a program; the United
States), and 7 on 2026-12-01 (`three-taxes/` retired from `main`, its record in history).

1. **P1's Section 9.** It reads the two accounts as a nineteen-point gap between financing and production. On one basis
   there is none. The paragraph, Figure 7's caption and Appendix F's last sentence need restating before the Economic
   Modelling package goes, and Johan should see why. *Update 2026-12-01:* the package went on 2026-11-03 with the
   reading still in (`../pinning/paper/main.tex`, "Financing versus production"); it is now an item for the revision
   round, or for the referees to find.
2. Title.
5. The yardstick in B4: 1950–73 is a choice, and the shares move with it.
6. When Appendices D and F leave P1.
8. **The moral claim** (opened 2026-11-10 with her storyline; `STATE.md` call 8). The draft's Section 10 takes the
   standard of contribution, as she proposed, and reports where it leads in the model: what is held in common goes
   from 6% of income to 48% as work becomes scarce. Hers and Johan's to accept or change: the two premises (what no
   one made is held in common; no one left without means), the judgment that taxing only the growth of rent is a
   fair division, and the public's stake of a fifth.

**The verify ledger, status 2026-11-10.** Bibliographic details confirmed for every reference in the draft, against Crossref, RePEc or
Open Library, or taken from the reference list of *What Machines Cannot Make*; the one exception is the title of
Brown's chapter in the Hansen volume. Keynes's two forecasts (four to eight times; a fifteen-hour week) were read
against the essay's text. What the draft attributes to these was read against their abstracts: Caselli and Manning
2019, Korinek and Suh 2024, Sachs and Kotlikoff 2012, Freeman 2015, Moll, Rachel and Restrepo 2022, Piketty, Saez and
Zucman 2018, Sinai and Souleles 2005, Straub and Werning 2020 (which also states the Chamley-Judd result), and Baxter
and Jermann 1997. What it attributes to these follows *What Machines Cannot Make*: Zeira 1998, Acemoglu and Restrepo
2018, Korinek and Stiglitz 2019, Cummins and Violante 2002, Rognlie 2015, Barkai 2020, Hall and Jorgenson 1967,
Orshansky 1963. Still from memory: Brown 1948, Meade 1964 and 1978, Auerbach and Kotlikoff 1987, Musgrave 1959, Paine
1797, George 1879. Listed above and not used in the draft: the dual approach to growth accounting, Borusyak and
Jaravel, Diamond and Geanakoplos, the Meidner plan, Australia's funds.

## Next

0. **Her read of the draft and of the open decisions below**, P1's Section 9 first; and her read of the essay, which is
   hers to re-voice. If finding 14(a) is right, Section 9.2 of the draft needs one sentence.
0a. **The essay after Worstall** (finding 18), hers to accept: (1) in the published opening, the sixteen hours are
   from BLS output per hour, not the BEA input-output tables; (2) "paid work", with the housework finding; (3) the
   range of ordinary pay by price index, and the two-fifths of the eighteen hours that is prices and benefits;
   (4) land as a fourth caution; (5) link this paper. The published text differs from `essay/essay.md` in her own
   edits too; the repository copy was brought into line with it on 2026-12-01, so the error in (1) is now in it as
   well. If (3) goes in, `paygap_split.py`'s
   numbers need a check, which means the panel on this branch or the business-sector deflator fetched.
1. **Baskets by decile and tenure** (assembly 2's second half): the consumer expenditure machinery is on the
   `consumption` branch. Until then B3 gives every decile the average basket, and the paper says so.
2. **The rest of the verify pass** on section 10's ledger. Done on 2026-11-10: every reference's details against
   Crossref, RePEc or Open Library, except the title of Brown's chapter; Keynes's two forecasts against the essay's
   text; and what the draft attributes to nine papers against their abstracts ("Open decisions" below has the list).
   Not done: what it attributes to Brown, Meade (twice), Auerbach and Kotlikoff, Musgrave, Paine and George, which
   needs the books. For Section 9, the rates of the corporate income tax (21%) and of the tax for old-age, survivors
   and disability insurance (6.2% on each side) were read in the US Code at law.cornell.edu. Two statements were not
   confirmed, because ssa.gov, taxpolicycenter.org, congress.gov, oecd.org, cbo.gov, gao.gov and jct.gov all refused
   the session's requests (HTTP 403): that there is no broad federal tax on consumption, and that Social Security
   pays current pensions out of current contributions. Three more in Table 4 are from general knowledge: that
   property taxes fall on land and buildings together, that interest, dividends and gains are taxed as personal
   income, and that no social benefit is paid to everyone. The draft's drafting note lists all five.
3. **Capital in the record** (assembly 4): net surplus split into the normal return and the rest; funded pensions as
   claims; pension systems as cases.
4. **The long run of B1** (assembly 6): the production account before 1997 on one basis.
5. When `us-record` and `consumption` are on the same branch as this folder: gate `wage_shortfall.py`.

## Cross-thread map

- **P1** (`../pinning/`): the cost system, the direction of the risk, the threshold. Untouched; see "For her, first".
- **three-taxes**: absorbed; retired from `main` on 2026-12-01. The block ledger T1–T12, the design memo and their checks are in history at 95f9a94 (`git show 95f9a94:three-taxes/STATE.md`).
- **PLAN** (`../progress_and_prosperity/PLAN.md`): P2's entry rewritten on 2026-11-10 (before assembly 1; its sentence
  about the nineteen points says they shrink, which they did, to nothing).
- **λ thread and paths** (`../progress_and_prosperity/lambda/`, `../paths/code/chains.py`): the input-output engine and
  the depreciation ratios B1 runs on.
- **Branches not merged into this one:** `us-record` (`claude/focused-bardeen-aciw2z`), `consumption`
  (`claude/nice-johnson-v2zp7f`), `landtax` (`claude/friendly-ritchie-2ewxw8`), the Lucas-style rewrite of P1
  (`claude/elegant-bardeen-7q0oxs`). The root `README.md` is edited on each, so expect one small conflict there.
- **participation** (`../participation/`): B8's test.

## Log

1. **2026-11-10 — founded.** From her question on the rewrite and the backward model. The session read the rewrite in
   full, the `us-record` thread through its Log 27, three-taxes, the plan, and the `consumption` thread's state; put
   the Great Stagnation reading against the record; and ended on her statement of the paper and her four calls.
   Written: `SKETCH.md` v0, three scripts, two batteries; `PLAN.md`'s P2 entry; the root README's rows; three-taxes'
   header.
2. **2026-11-10 — assemblies 1 and 2, sketch v1, a first draft** (her "keep going"). BEA's files fetched (see above).
   `code/one_basis.py` runs the λ thread's engine on the consumption bundle and three investment bundles and closes the
   replacement of wear with three linear equations; the first run showed the two accounts meeting, and the sketch was
   rewritten around that. `code/exposure.py` reads BEA's distribution of personal income by decile, already in the
   repository as the financing account's input. Both gated. Then the draft (`paper/`), in the register she asked for.
   Not done, deliberately: nothing in `../pinning/` or in three-taxes' contents changed; no citation verified; no
   baskets by decile or tenure.
3. **2026-11-10 — the draft made checkable, read through and corrected** (the same "keep going"). `paper/build.py`
   renders the Markdown to HTML and PDF. `checks/check_draft.py` rebuilds every sentence and table row that prints a
   number from the tables; writing it and reading the render turned up the four corrections in finding 10. The wage
   accounting was re-run on a copy of the backward model's panel and the land-tax figures read against the
   `consumption` branch's notes; both match and both stay marked as not held here. Crossref was reachable, so the
   journal articles' details were checked and two citations added. The figures were relabelled in the draft's words.
   Footnotes were folded into the text. Coverage is quoted from the rewrite. Not done: baskets by tenure; the claims
   attributed to sources; anything in `../pinning/`.
4. **2026-11-10 — the draft revised to stand alone, and a little graver** (her two notes on the first draft, quoted
   under the register above). Rewritten: the abstract, the introduction, Sections 3.3 and 3.4, Section 6 (now with the
   model economy described), 8.3, 9 and the conclusion; Appendices A and B are new; the earlier reading of the nineteen
   points and every reliance on the other paper are gone. American spelling throughout, figures relabelled.
   `checks/check_draft.py` rewritten to match (127 green, 131 with the panel) and extended to Appendix A. The reference
   details were completed from RePEc and Open Library, and nine attributions read against abstracts. Not done: baskets
   by tenure; the attributions that need the books; anything in `../pinning/`.
5. **2026-11-10 — a program for the United States** (her call 6). `code/program.py` and `checks/check_program.py`
   (15 green) size it from tables already held; the draft gains Section 9 with a table and a figure, and the abstract,
   the introduction, Section 8.5, the conclusion and Appendix B follow; the old Sections 9 and 10 are now 10 and 11.
   `checks/check_draft.py` holds the new sentences (158 green, 162 with the panel). Before that, the same day: the
   words "nineteen points" taken out of the introduction, Section 3.3 and Figure 1, after her question. Not done:
   baskets by tenure; a tax on consumption computed in the model; anything in `../pinning/`.
6. **2026-11-10 — Section 9 in tables and pictures, what the United States does now, and a section on fairness** (her
   calls 7 and 8). `code/nipa_fiscal.py` takes taxes and benefits by kind from the BEA file into `data/nipa_fiscal.csv`.
   Section 9 now opens on Table 4 (now, and under the program) and carries four figures; six sentences of consequence
   were woven into Sections 4.2, 5, 6.3, 7.4, 8.2 and 8.3. Section 10, new, separates efficiency from fairness
   (Table 5), sets out the standard of contribution, and shows where it leads when work becomes scarce (Figure 11).
   The old Sections 10 and 11 are now 11 and 12. Checks: program 18, draft 173 (177 with the panel). Not done:
   baskets by tenure; a tax on consumption computed in the model; her acceptance of Section 10.
7. **2026-11-10 — an essay for her readers** (her calls 9 and 10). Read: all 44 posts on wilsoniumite.com through its
   public API, the 22 on economics in full (about 35,000 words), and her paper on the value of time. Written:
   `essay/essay.md`, `code/essay_figures.py` (sixteen figures), `checks/check_essay.py`, `essay/build.py`. The essay
   uses the draft's numbers and adds what finding 14 lists; every quotation and outside fact was read at its source
   (the list is under "What exists"), and two requests were refused and their facts left out. The section on time was
   added after her second message. Checks: essay 123 (130 with the panel); the other six unchanged. Not done: baskets
   by tenure; an hours-worked series; anything in `../pinning/` or in the draft.
8. **2026-11-10 — the essay rewritten from a blank page** (her calls 11 and 12). New title, new spine (the wage as a
   price, a ticket and a place), new opening (finding 17), the program cut to a table and a page. `code/essay_figures.py`
   loses four figures and gains two (`fig_hours`, `fig_pay`); `checks/check_essay.py` rewritten for the new text (111
   green, 119 with the panel). The other six batteries unchanged. Not done: an hours series by worker (only hours for
   each head of population, from what is stored); anything in `../pinning/` or in the draft.
9. **2026-11-10 — the essay cut to what a reader will finish** (her call 13). Third version: about 5,200 words where
   the second had 9,700, eight figures where it had fourteen, the opening figure redrawn as one forty-hour bar divided
   into sixteen, eighteen and six, and a closing section on hope. The land-tax figures that were not held are no longer
   quoted. `checks/check_essay.py` rewritten again (70 green, 79 with the panel). Not done: anything in the draft or in
   `../pinning/`.
10. **2026-11-11 to 2026-12-01 — after the essay.** Sent her the nineteen figures as a zip (no change here). Read
   Tim Worstall's rebuttal (2026-11-20) and the sources under it; answered it in chat; recorded as finding 18 and Next
   0a. `code/paygap_split.py` added, ungated. Not done: any change to the essay, the draft or `../pinning/`.
11. **2026-12-01 — merged into `main`, and tidied** (her calls: merge, then clean). The branch merged at 4f30c39
   (README the only conflict). Then: `essay/essay.md` aligned to her published text and the drafting note dropped
   (`check_essay.py`: B8 retired, the statute passage in her wording; 69 green, 78 with the panel); `SKETCH.md` retired,
   its open decisions and verify ledger moved here; P1's Section 9 note updated for the submission.
   Also on `main` that day: `three-taxes/` and `long-record/` retired (history at 95f9a94; the GDP file provisioning
   reads moved to `data/GDPA.csv`, same vintage); two O*NET archives stored twice in `companion/cache/` removed. Not
   done: deleting branches (the session's git proxy refuses it, HTTP 403); dropping re-downloadable caches (the
   companion's download scripts send a personal address as their contact, so a re-fetch would send it again).
