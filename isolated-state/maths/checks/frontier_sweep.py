# Does the wage always turn where the last free land is taken? The country of frontier.py with everything drawn at random, and with
# people who can take goods in place of corn (elasticity s) and corn-savers in the machine shop left out. Made-up numbers.
import numpy as np, sys
from scipy.optimize import brentq
from concurrent.futures import ProcessPoolExecutor

def country(seed, s):
    r = np.random.default_rng(seed); q = lambda a, b: float(np.exp(r.uniform(np.log(a), np.log(b))))
    lo, bend = q(.005, .3), q(1, 8)
    return dict(g=1.0, h=q(.1, 2), l=q(.1, 1.5), k=q(.05, 2), f=q(.3, 6), b=q(.05, 4), d=q(.03, .3), rho=q(.02, .15), lo=lo, bend=bend, s=s)

def solver(c, D):
    g, h, l, k, f, b, d, rho, lo, n, s = (c[a] for a in ('g', 'h', 'l', 'k', 'f', 'b', 'd', 'rho', 'lo', 'bend', 's')); u = rho + d
    G = lambda x: lo + (1 - lo) * x ** n
    J = lambda x: lo * x + (1 - lo) * x ** (n + 1) / (n + 1)
    om = lambda x: (1 - x) + J(x) / G(x)
    def basket(pg, pc):
        """Cheapest way to one unit of living: quantities g and h where goods and corn cost the same, moved by elasticity s."""
        if s == 0: return g, h
        P = lambda: (g * pg ** (1 - s) + h * pc ** (1 - s)) if s != 1 else None
        if s == 1:
            a = g / (g + h); price = (pg / a) ** a * (pc / (1 - a)) ** (1 - a); return a * price / pg, (1 - a) * price / pc
        price = P() ** (1 / (1 - s)); return g * (price / pg) ** s, h * (price / pc) ** s
    def left(x, e, m, R):
        W = 1 / (1 - x); M = W * J(x) / m; corn = np.pi * e * e; w = om(x); pc = w * (l + k * e) + R
        a, z = basket(w, pc); Y = (corn - b * d * M) / z
        return W - a * Y - f * d * M - corn * l - k * 2 * np.pi * e ** 3 / 3, Y, 1 / (a * w + z * pc)
    def margin(e, m):
        z = lambda x: u * (f + b * (l + k * e)) * (G(x) * (1 - x) + J(x)) / m - 1
        return 0.0 if z(0) >= 0 else 1 - 1e-9 if z(1) <= 0 else brentq(z, 0, 1)
    def solve(m):
        o = lambda e: left(margin(e, m), e, m, 0.0)[0]
        if o(D) < 0:
            e = brentq(o, 1e-7, D); x = margin(e, m); return 0.0, x, left(x, e, m, 0.0)[1:], e
        xs = np.linspace(0, min(margin(D, m), 1 - 1e-7), 6001)
        rent = lambda x: (m / G(x) / u - f * om(x)) / b - om(x) * (l + k * D)
        v = left(xs, D, m, np.maximum(rent(xs), 0))[0]; at = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]
        if len(at) == 0: return None
        x = brentq(lambda x: left(x, D, m, max(rent(x), 0.0))[0], xs[at[0]], xs[at[0] + 1])
        return rent(x), x, left(x, D, m, rent(x))[1:], D
    return solve

def one(a):
    seed, s = a; c = country(seed, s)
    start = solver(c, 50.0)(1e-6)                                   # hands alone on an open plain
    if start is None: return None
    D = start[3] * float(np.exp(np.random.default_rng(seed + 9999).uniform(np.log(1.05), np.log(3)))); f = solver(c, D)
    ms = np.geomspace(1e-3, 1e3, 91); r = [f(m) for m in ms]
    if any(x is None for x in r): return 'x'
    R = np.array([x[0] for x in r]); w = np.array([x[2][1] for x in r]); Y = np.array([x[2][0] for x in r]); used = np.array([x[1] for x in r]) > 0
    full = R > 1e-9
    if not full.any() or not used.any(): return 'never'
    up = np.diff(np.log(w)); open_ = ~full[1:]; shut = full[:-1]
    dip = 1 - (w / np.maximum.accumulate(w))[~full].min() if (~full).any() else 0
    least = w[~full].min() / w[0] if (~full).any() else 1
    return dict(s=s, dip=dip, least=least, atfull=w[full.argmax()] / w[0], open_down=(up[open_] < -1e-7).any(), shut_up=(up[shut] > 1e-7).mean() if shut.any() else 0, end=w[-1] / w.max(), peak=abs(int(w.argmax()) - int(full.argmax())) <= 1, last=w[-1] / w[0], more=Y[-1] / Y[0], slope=np.log(w[-1] / w[-9]) / np.log(ms[-1] / ms[-9]))

if __name__ == "__main__":
    n = 160
    with ProcessPoolExecutor(12) as ex: out = list(ex.map(one, [(i, s) for s in (0, .5, 1, 1.5, 3) for i in range(n)], chunksize=4))
    for j, s in enumerate((0, .5, 1, 1.5, 3)):
        a = out[j * n:(j + 1) * n]; ok = [x for x in a if isinstance(x, dict)]
        med = lambda k: np.median([x[k] for x in ok]); far = lambda k, q: np.quantile([x[k] for x in ok], q)
        print(f"goods for corn {s}: {len(ok)} countries whose land fills ({len(a) - len(ok)} others)\n"
              f"   while land is free: fell by more than 1 in 100 in {sum(x['dip'] > .01 for x in ok)}, at worst by {100 * max(x['dip'] for x in ok):.0f} in 100; least against hands alone {min(x['least'] for x in ok):.2f}. When it is full: {med('atfull'):.2f} times hands alone on the middle, from {far('atfull', .1):.2f} to {far('atfull', .9):.2f}\n"
              f"   once it is full: highest at that moment in {sum(x['peak'] for x in ok)}; with the best machines an hour buys {med('last'):.2g} of what hands alone earned, less in {sum(x['last'] < 1 for x in ok)}; ten times better machines then change it {10 ** med('slope'):.2f} times; made a head {med('more'):.3g} times")
