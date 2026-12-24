# Checks for the lines "Choose" and "Rent", for "Good news is quick", "The middle is always the root" and the table of two lines in ../index.html. Made-up numbers, nothing of the game is run.
# 1. The price system of making, carrying and keeping has one fixed point, reached from anywhere, and each round closes
#    at least the share of hours and ground in the thing that has least of them.
# 2. A cost bends where a machine takes over and does not jump. It jumps when an idea arrives.
# 3. With goods that come out together, prices depend on what people want even at constant returns.
# 4. The only mean of a floor and a ceiling that does not care which side is the money is the root of their product.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(1)


def country(n_goods=12, n_towns=6, ways=3):
    """Random recipes (each with some hours and ground of its own) and random carriage between towns."""
    A = rng.random((n_goods, ways, n_goods)) * (rng.random((n_goods, ways, n_goods)) < .3)
    A *= .75 / np.maximum(A.sum(2, keepdims=True), 1e-9) * rng.random((n_goods, ways, 1))
    hours, ground = rng.uniform(.05, 1, (n_goods, ways)), rng.uniform(.0, .5, (n_goods, ways))
    xy = rng.random((n_towns, 2)); d = np.linalg.norm(xy[:, None] - xy[None], axis=2)
    weight = rng.uniform(.02, .6, n_goods)
    return A, hours, ground, d, weight


def T(p, w, r, c, wait=1.1, heard=False):
    """One round: every town takes the cheapest of making it by any way and fetching it from another town.
    heard=False: a town tells others only what a thing costs to make there. heard=True: it tells what it reckons with
    itself, which may be what it has heard from a third."""
    A, hours, ground, d, weight = c
    make = (np.einsum('gkj,xj->xgk', A, p) + w[:, None, None] * hours + r[:, None, None] * ground).min(2) * wait
    # Carriage is hours at the wage of the place the load comes from. Nobody fetches from himself.
    # The cheapest way there may lead through a town whose carters are cheap.
    km = d * w[:, None]
    for k in range(len(km)): km = np.minimum(km, km[:, k:k + 1] + km[k:k + 1])
    way = (km + np.where(np.eye(len(d)) > 0, 1e9, 0))[:, :, None] * weight
    fetch = ((p if heard else make)[:, None, :] + way).min(0)
    return np.minimum(make, fetch)


def fixed(w, r, c, start, heard=False):
    p = start
    for n in range(100000):
        q = T(p, w, r, c, heard=heard)
        if np.abs(q - p).max() < 1e-13: return q, n
        p = q
    raise RuntimeError


c = country(); w = rng.uniform(.8, 1.3, 6); r = rng.uniform(.1, 2, 6)
starts = [np.zeros((6, 12)), np.full((6, 12), 1e3), np.exp(rng.normal(0, 3, (6, 12)))]
sols = [fixed(w, r, c, s) for s in starts]
spread = max(np.abs(sols[0][0] - s[0]).max() for s in sols)
print(f"1. one price system from three starts: largest difference {spread:.1e}, rounds {[s[1] for s in sols]}")
assert spread < 1e-9
star = sols[0][0]
eps = (T(np.zeros_like(star), w, r, c) / star).min()
# The bound holds for the whole step, so it is checked with towns that tell what a thing costs to make.
p = star * 3; worst = 0
for _ in range(12):
    q = T(p, w, r, c); a, b = (p / star).max() - 1, (q / star).max() - 1
    if a > 1e-9: worst = max(worst, b / a)
    p = q
print(f"   least share of hours and ground {eps:.3f}: every round must leave at most {1-eps:.3f} of an error; it left at most {worst:.3f}")
assert worst <= 1 - eps + 1e-9
# Concave and of degree one in wages and rents.
for _ in range(200):
    w2, r2 = rng.uniform(.3, 3, 6), rng.uniform(.0, 3, 6); t = rng.random()
    mid = fixed(t * w + (1 - t) * w2, t * r + (1 - t) * r2, c, star)[0]
    assert (mid >= t * star + (1 - t) * fixed(w2, r2, c, star)[0] - 1e-9).all()
print("   prices are concave in wages and rents: 200 random mixtures, none against")
# Prices of joined towns lie within the carriage.
km = c[3] * w[:, None]
for k in range(len(km)): km = np.minimum(km, km[:, k:k + 1] + km[k:k + 1])
gap = star[None, :, :] - star[:, None, :] - km[:, :, None] * c[4]
assert gap.max() < 1e-9
print(f"   no price is more than the carriage above that of another town: largest excess {gap.max():.1e}")

# A cheap maker closes. How many rounds until every town reckons with the truth again (to one in a hundred), by whether towns
# pass on what they have heard, and by how good the roads are?
print("   ghosts: one town makes a thing for 1, then its works burns down and everybody else needs 3")
for road in (.2, .05, .01):
    line = np.abs(np.arange(6)[:, None] - np.arange(6)[None]) * 1.0
    def rounds(before, after, heard):
        def step(p, own):
            q = (p if heard else own)[:, None] + line * road + np.eye(6) * 1e9
            return np.minimum(own, q.min(0))
        p = before
        for _ in range(100000): p = step(p, before)
        end = after
        for _ in range(100000):
            new = step(end, after)
            if np.array_equal(new, end): break
            end = new
        truth = np.minimum(after, (after[:, None] + line * road).min(0))
        for n in range(1, 100000):
            p = step(p, after)
            if np.abs(p / truth - 1).max() < .01: return n
    cheap, dear = np.array([1, 3, 3, 3, 3, 3.]), np.full(6, 3.)
    print(f"      carriage {road:.2f} a town: rounds until the loss is known {rounds(cheap, dear, True):4d} where hearsay is passed on, {rounds(cheap, dear, False)} where only what is made is told;"
          f" until a new cheap maker is known {rounds(dear, cheap, True)}")

# 2. Shovel against barrow, 4 hours a cubic metre by hand, 0.67 hours and a shovel's share by machine.
wage = np.linspace(.5, 1.5, 100001); hand, shovel = 4 * wage, .67 * wage + 3.33 * 1.0
cost = np.minimum(hand, shovel); hours = np.where(hand <= shovel, 4, .67)
print(f"2. at the wage where the shovel takes over the cost moves by {np.abs(np.diff(cost)).max():.1e} in one small step and the hours by {np.abs(np.diff(hours)).max():.2f}")

# 3. One run of a still: 1 of lamp oil and 1 of petrol for 1 hour. Prices are the duals of least hours for a wanted bundle.
print("3. joint goods: least hours that give (lamp oil, petrol), and what one more of each costs")
for want in ((3, 1), (1, 3)):
    res = linprog([1], A_ub=[[-1], [-1]], b_ub=[-want[0], -want[1]], method='highs')
    print(f"   wanted {want}: an hour's worth of lamp oil {-res.ineqlin.marginals[0]:.0f}, of petrol {-res.ineqlin.marginals[1]:.0f}")

# 4. Means that are symmetric and scale with the unit: which survive swapping "pounds a loaf" for "loaves a pound"?
a, b = rng.uniform(.1, 10, (2, 1000))
means = {'arithmetic': lambda a, b: (a + b) / 2, 'harmonic': lambda a, b: 2 * a * b / (a + b), 'logarithmic': lambda a, b: (a - b) / np.log(a / b),
         'root mean square': lambda a, b: np.sqrt((a * a + b * b) / 2), 'geometric': lambda a, b: np.sqrt(a * b)}
print("4. " + ", ".join(f"{k} {np.abs(m(1/a, 1/b) * m(a, b) - 1).max():.1e}" for k, m in means.items()))
# Von Thünen: whoever saves y above the bare living a, at the return (p-w)/(q w) of a new farm that takes q years of labour, earns most at w = root of a p.
for a, p, q in ((1, 1.7, 3), (1, 3, 5), (2, 9, 1.5)):
    w = np.linspace(a, p, 2000001); income = (w - a) * (p - w) / (q * w); best = w[income.argmax()]
    rho = (np.sqrt(p / a) - 1) / q
    print(f"   living {a}, product {p}, {q} years to make a farm: best wage {best:.4f}, root {np.sqrt(a*p):.4f}; the return is then {100*(p-best)/(q*best):.2f} in 100, and {100*rho:.2f} by the formula")
    assert abs(best - np.sqrt(a * p)) < 1e-4
