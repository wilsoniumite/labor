# Checks for skill, one purse for a group, interest and the best of many plans in ../index.html. Made-up numbers.
import numpy as np
from scipy.stats import norm
from scipy.special import erf
rng = np.random.default_rng(3)

# 1. Skill. A works of 50 hands. Each hand learns towards the best there is; some leave each week and new ones bring what they know.
# Followed hand by hand, and as one number of the works that takes the mean of whoever comes in place of whoever goes.
def works(learn, weeks=520, n=20000, leaves=.01):
    s = rng.beta(2, 3, n); one = s.mean()
    for _ in range(weeks):
        s = s + learn(s); one = one + learn(one)
        go = rng.random(n) < leaves; new = rng.beta(2, 3, go.sum())
        one += go.mean() * ((new.mean() if go.any() else 0) - (s[go].mean() if go.any() else 0)); s[go] = new
    return s.mean(), one
for name, f in (("a share of what is lacking (the game's rule)", lambda s: .02 * (1 - s)), ("by practice first slowly, then fast (an S)", lambda s: .08 * s * (1 - s)), ("quick at first (root)", lambda s: .02 * (1 - s) ** 3)):
    a, b = works(f); print(f"1. skill grows by {name:45s}: hand by hand {a:.4f}, as one number {b:.4f}, apart by {100 * (b - a):+.2f} in 100")

# 2. Hunger. A group with one purse of m times its bread, against the same coin spread among its families (bell of the logarithm, width v).
short = lambda m, v: norm.cdf(-(np.log(m) - v * v / 2) / v) - m * norm.cdf(-(np.log(m) + v * v / 2) / v)       # mean of (1 - purse)+: a put
people = lambda m, v: norm.cdf(-(np.log(m) - v * v / 2) / v)
for v in (.3, .5):
    for m in (.8, 1.0, 1.2, 1.5, 2.0):
        z = m * np.exp(rng.normal(0, v, 2_000_000) - v * v / 2); assert abs(np.maximum(1 - z, 0).mean() - short(m, v)) < 1e-3
        print(f"2. purse for {m:.1f} of the bread, families unlike by {v}: one purse lacks {100 * max(1 - m, 0):4.1f} in 100 of the bread and {'all' if m < 1 else 'none'} go short; in truth {100 * short(m, v):4.1f} is lacking and {100 * people(m, v):4.1f} in 100 people go short")

# 3. Patience. Dynasties that ask different interest for waiting. Whoever asks p a year uses up p of his coin a year and gets i on it.
# Interest is what the last pound of coin earns: 0.3 of all that is made, over coin, less wear; made = coin^0.3. Three hundred years.
def interest(inherits, spread, saves=True, years=300, n=4000, gen=30, seed=0):
    r = np.random.default_rng(seed); bell = r.normal(0, 1, n); mid = np.log(.10) - spread ** 2 / 2
    W = np.ones(n); rate = lambda K: .3 * K ** -.7 - .04; K0 = (.14 / .3) ** (-1 / .7); W *= K0 / n; out = []
    dies = r.integers(0, gen, n)
    for y in range(years + 1):
        i = rate(W.sum()); p = np.exp(mid + spread * bell)
        if y % 50 == 0: out.append((y, i, (p * W).sum() / W.sum()))
        W = W * np.exp(i - p) if saves else W * np.exp(i - .10)
        heir = dies == y % gen
        bell[heir] = inherits * bell[heir] + np.sqrt(1 - inherits ** 2) * r.normal(0, 1, heir.sum())
    return out
print("3. interest in 100, every fifty years from 1750. It begins at 10")
for h in (0, .3, .5, .7, .9, 1.0):
    print(f"   heirs take after their parents by {h:.1f}: " + ", ".join(f"{100 * np.mean([interest(h, .3, seed=s)[j][1] for s in range(5)]):.1f}" for j in range(7)))
# The rule for it: what the coin asks falls each year by how unlike the coins' owners are (their variance).
n = 200000; b = rng.normal(0, 1, n); p = np.exp(np.log(.1) - .045 + .3 * b); W = np.ones(n); ask = []
for y in range(11): ask.append((p * W).sum() / W.sum()); W *= np.exp(-p)
print(f"   the first year it falls by {1e4 * (ask[0] - ask[1]):.2f} in ten thousand; the variance of patience is {1e4 * p.var():.2f}")

# 4. The best of many plans. True worth and error both bells; the plan that looks best is taken. How much it disappoints on the mean.
def curse(k, err, real, n=200000):
    t = rng.normal(0, real, (n, k)); g = t + rng.normal(0, err, (n, k)); j = g.argmax(1); a = np.arange(n); return (g[a, j] - t[a, j]).mean()
def said(k, err, real):
    x = np.linspace(-8, 8, 40001); m = (x * k * norm.pdf(x) * norm.cdf(x) ** (k - 1)).sum() * (x[1] - x[0]); return err ** 2 / np.hypot(err, real) * m
print("4. a founder without any bias, whose reckonings are off by 15 in 100, picks the best of k plans that differ by 10 in 100")
for k in (1, 2, 5, 12, 30, 100): print(f"   k = {k:3d}: what he founds brings {100 * curse(k, .15, .10):5.1f} in 100 less than he thought ({100 * said(k, .15, .10):5.1f} by the formula)")
