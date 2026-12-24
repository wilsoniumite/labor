# What is claimed, how sure it is, and how to break it

Written by Claude on 24 December 2026 and **checked by nobody else yet**. Proofs are in short. Symbols are those of the first paper: w the wage, r the rent, ρ the return on waiting, γ relative human productivity at the marginal task, tildes for whole chains.

| Mark | Meaning |
|---|---|
| **proved** | a short proof is given here; somebody else should read it |
| **model** | holds in a small model with made-up numbers, tried over random countries |
| **guess** | sounds right |

## The setting

A *ware* is a good at a place on a day. A *way* k turns wares into a ware, with hours h, ground g and a time τ. The price of ware v is

    p(v) = T(p)(v) = min over ways k known there of [ Σ a(k,u) p(u) + w h(k) + r g(k) ] · exp(ρ τ(k))

Making, carrying and keeping are all ways. The first paper is this with one place and one day.

## A. Core: machines, land and the wage

**A1. One price system (proved).** If some positive price list covers its costs, and every way takes at least a share ε > 0 of its cost directly in hours or ground, then T has one positive fixed point p*, reached from anywhere, and each round leaves at most 1 − ε of the error.
*Proof.* T is monotone, and concave as a least of straight lines. Existence: T repeated from 0 rises and stays under the list that covers its costs. Let T(0) ≥ ε p*. If p ≥ λp* with λ ≤ 1, then T(p) ≥ T(λp*) ≥ λp* + (1−λ)T(0) ≥ (λ + (1−λ)ε)p*. If p ≤ μp* with μ ≥ 1, concavity between 0 and μp* gives T(μp*) ≤ μp* − (μ−1)T(0) ≤ (μ − (μ−1)ε)p*. ∎ (`ledger.py`: the bound is met exactly.)
*Weak:* one product a way. With joint products prices depend on demand, and the ledger does not come apart without a gap. Samuelson's nonsubstitution theorem is the known relative.

**A2. Two channels and no third (proved for small changes).** For somebody who lives by an hour's pay, d ln(pay) = Σ s(i) c(i) − θ · d ln(r/w). s is the share of good i in the basket, c how much cheaper the change makes i at the old wage and rent through the whole chain, and θ = r B/P the ground in the basket.
*Proof.* P is of degree one in (w, r) at given ρ and technology, with P = wL + rB at the chosen ways. Changes of choice have no effect of first order, since costs are least. So d ln P = −Σ s c + (wL/P) d ln w + θ d ln r, and wL/P = 1 − θ. ∎ (`where.py`: earlier runs missed by 0.1 in 100 of the saving when the saving was 2 in 10,000.)
*Weak:* one wage; whoever also owns something has a third term, his claims.

**A3. While land is free no better machine lowers pay (proved, one place).** If the ground in use pays no rent before and after, P/w is the fixed point of T at r = 0. It hangs on technology and ρ alone. A better or a further way makes T smaller or leaves it, so P/w falls or stays.
On a map the edge can move outwards, and longer carting takes a part back. In 160 random countries that was never more than 6 in 100 below hands alone (`frontier_sweep.py`, model).

**A4. Free land is Λ = 1 (proved).** The paper's equation 5 turned round is 1 − Λ = γ b̃ₘ r/w. With r = 0 at the last field, Λ = 1. A homestead is the "feasible human method" with no non-produced input of Proposition 4.
*To be careful with:* it does not follow that Λ falls quickly once land is taken. That hangs on how much ground is in machines. England's land was long full while wages rose.

**Who said A3 and A4 first.** Henry George, *Progress and Poverty* (1879). His law of wages: they depend on what labor can obtain "at the highest point of natural productiveness open to it without the payment of rent" ([Book III, chapter VI](https://www.econlib.org/library/YPDBooks/George/grgPP.html?chapter_num=18)). And of machines, once land is "entirely appropriated": "the ultimate effect of labor-saving machinery or improvements is to increase rent without increasing wages or interest" ([Book IV, chapter III](https://www.econlib.org/library/YPDBooks/George/grgPP.html?chapter_num=23)). So the switch between free and full land is his. What A4 adds is that it is Λ = 1 in the first paper's equation.

**Who said the heart of A5 first.** David Ricardo, *Principles* (1817), [chapter II](https://www.gutenberg.org/cache/epub/33310/pg33310-images.html): "improvements in agriculture are of two kinds: those which increase the productive powers of the land, and those which enable us to obtain its produce with less labour." His example of the first is better manure, and it lowers rent. These are the last and the first column of the grid, for bread. George's chapter does not take up the first kind.

**What may be left as new:** both in one sum with the wage; the same for all trades and for machines that make machines; the difference between taking a task over and doing a machine's old task better; and how much each counts. None of this has been looked for in later writers yet.

**A5. What it saves counts for more than what it is for (model).** Twenty machines, five trades by four kinds, each saving 1 in 100 of all that is made, all land taken, 480 random countries. Middle change of what an hour buys, in 100:

| | takes over what hands do | does machines' work better | helps hands do more | saves ground |
|---|---|---|---|---|
| Bread | −3.4 | −0.3 | −0.7 | +3.7 |
| Shelter | −5.9 | −0.7 | −0.9 | +2.8 |
| Ordinary goods | −7.4 | +1.3 | +1.2 | +4.8 |
| Luxuries | −9.8 | +0.4 | +0.3 | +3.8 |
| Making machines | −6.6 | −2.9 | −3.9 | −1.6 |

The column explains 80 and the row 12 of 100 of the differences (62 countries in which all twenty can be had). With some land free every one of them that saves anything raises pay, in all 133 countries.
*Weak, and the first things to try:* the ranges the countries are drawn from are Claude's; only 480 of 7,000 draws had hands and machines at work in every trade; each cell stands on another subset of them; people's shares of spending are fixed; one wage; hours fixed; nobody without work; ρ fixed; nothing new is invented. "Takes over" needs very much better machines for the same saving, because at the edge the saving is small. Is one saving of equal size the fair comparison?

**A6. How it ends hangs on what can stand in for land (model).** With land full and machines better at everything without end, an hour's pay goes to nothing where goods replace what grows badly (elasticity below 1), falls slowly at 1, and settles above it. The first paper's Appendix C has the same threshold.

## B. Around it: news, stores, patience, founders

**B1. Hearing (proved).** If everybody's fear is a fading mean of what he hears, no fright grows, whoever hears whom. The mean mood weighted by the left eigenvector π of W moves by itself, so its swing goes with Σπ². Where all hear all alike it is as small as where nobody hears anybody; only attention on a few makes it larger. *Weak:* straight lines; real panic feeds on empty shelves, which this leaves out.

**B2. Communities without a definition (proved as a count, guess as a meaning).** They are the patterns of mood that hearing wears down more slowly than forgetting does: eigenvalues of (1−a)I + aW above the rate at which things fade.

**B3. Careful founders reach the poorest end (proved).** Where works only help each other, each step from nothing stays under every resting point, so any order ends at the least one. Rivals or mistakes are needed for two histories to part. Known relatives: Tarski, Topkis, Milgrom and Roberts, and the big push.

**B4. The best-looking plan disappoints (proved, known as the optimiser's curse).** By σ²/√(σ²+s²) times the mean of the largest of k bells, with σ the error and s how far plans really differ.

**B5. Interest falls by selection (proved for the rule, model for the size).** If whoever asks ρ(i) uses up ρ(i) of his coin a year, the mean patience weighted by coin falls each year by its variance. From 10 to 4 in 300 years if heirs are like their parents, and to 9 if they draw anew. Known relatives: Ramsey, Becker 1980, Stefanski and Trew 2024 (abstract read only).

**B6. Fear and trade store by one sum (proved).** Both keep one more unit while (times a year it runs short) × exp(−store/D) × (worth then ÷ price now − 1) exceeds the cost of keeping. So stores go with D, how long a shortage lasts.

**B7. What may flow up (proved).** A mean can stand for all when the rule of change is a straight line. Skill in the game is; hunger is not, and what one purse hides has the formula of a put option.

**B8. The middle is the root (proved).** A middle of floor a and ceiling b that treats both alike, scales with the unit and does not care which side is the money has M(a,b)·M(1/a,1/b) = 1 and M(1/a,1/b) = M(a,b)/(ab), so M = √(ab). Von Thünen's natural wage √(ap) has this form.

**B9. A dead price lingers (proved for the rule).** Where towns pass on heard prices, the loss of a cheap source is learnt at one cart fare a round, so the better the roads the longer it takes. A new cheap source is learnt at once.

## What to do before believing any of it

1. Read A2 and A3 with a hostile eye. Everything about machines stands on them.
2. Rebuild A5 from scratch without looking at `where.py`, by somebody else or another model.
3. Let people replace one good by another in A5, let hours answer to pay, and give each trade its own wage. The last may matter most.
4. Put real numbers in: cost shares and land shares by trade from input-output tables, which [`progress_and_prosperity/`](../progress_and_prosperity/PLAN.md) has for the United States.
5. Look for who said it first. From memory and not looked up: Hayami and Ruttan on saving land against saving labour; Acemoglu and Restrepo on so-so automation; Caselli and Manning, whose world without scarce inputs may be A3; Habakkuk and Domar on free land; Wrigley on coal in place of woodland; Olmstead and Rhode on tractors and the horses' feed; Samuelson on Thünen. Ricardo and George have been looked up and stand under A4; Ricardo's chapter on machinery has not.

## Measuring: first thoughts (guess)

- Old machines sorted into the four columns, with wages and rents before and after: threshing machines, power looms, tractors, fertiliser, lifts.
- Countries or decades in which land was still being taken up against those in which it was full, and what the same machine did to pay in each.
- The two sides of the tractor: hands let go, and ground no longer needed for horses.
