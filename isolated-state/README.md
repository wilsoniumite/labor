# The Isolated State: machines, land and the wage

What does a better machine do to pay? It depends on what the machine saves, far more than on what it is for. And it depends on whether any land is still free.

[![A grid of twenty machines, coloured by what each does to an hour's pay when all land is taken: machines that take over what hands still do are red, those that save ground are green](grid.png)](https://htmlpreview.github.io/?https://github.com/wilsoniumite/labor/blob/main/isolated-state/maths/index.html)

*Twenty machines that all save the same amount, in one made-up country whose land is all taken. The number is the change in what an hour's pay buys, in 100. With some land still free, every one of them that saves anything raises pay.*

**Early work, and nobody has checked it yet.** The numbers are made up, and the models are small. It is not part of the paper in [`pinning/`](../pinning/README.md), though it grew out of it.

## Where it comes from

[Isolated State](https://github.com/wilsoniumite/isostate) is a game about why things are where they are. It was built partly to make the ideas of *Pinning the Wage to Scarcity and Technology* something one can walk around in. This goes the other way: it writes the game down as maths and looks at what falls out. The first paper turns out to be what is left when the map and the calendar are taken away.

It may become a paper of its own: the design of the game as the intuition, the maths as the formalization, propositions as the outcomes, and then measurement.

## What is here

| | |
|---|---|
| [`maths/index.html`](maths/index.html) | The page to begin with. The grid can be clicked: [open it here](https://htmlpreview.github.io/?https://github.com/wilsoniumite/labor/blob/main/isolated-state/maths/index.html), or download it and open it in a browser |
| [`PROPOSITIONS.md`](PROPOSITIONS.md) | Every claim, its proof in short, what is weak about it, and what to try first to break it |
| [`maths/checks/`](maths/checks) | The small models. Python with numpy and scipy, each under a minute |
| [`STATE.md`](STATE.md) | Where it stands, and how to go on |

```
cd isolated-state/maths/checks
python where.py 7000            the grid, in random countries
python page_data.py             does the page draw what the model says?
python ledger.py                one price system, and what breaks it
python frontier.py              the first paper's economy on von Thünen's plain
python frontier_sweep.py        the same in 160 random countries
python founders.py              rivals, mistakes and the poorest end
python hearing.py               the wire and the newspaper
python carried.py               skill, hunger, patience, the best of many plans
```

## The name

Johann Heinrich von Thünen's *Der isolierte Staat* came out in 1826. The title is to be *Progress and Prosperity: Lessons from the Isolated State*. It takes his name for it, two hundred years on, and answers Henry George's *Progress and Poverty* (1879). A book for everyone is planned under the same title.

George had already seen that machines which save labor raise rent and not wages [once all land is taken](https://www.econlib.org/library/YPDBooks/George/grgPP.html?chapter_num=23), and Ricardo in 1817 that saving land and saving labour [are two different things](https://www.gutenberg.org/cache/epub/33310/pg33310-images.html). What is tried here is to put both into one sum with the wage, for every trade, and to see how much each counts.

## If something is wrong with it

That is the most useful thing you could tell us. Open an issue. So is "somebody showed this in 1971".

Drafted by Claude (Anthropic) with Stella Wilson, December 2026.
