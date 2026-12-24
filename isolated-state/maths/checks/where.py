# What a machine is for, and what it saves: the grid of ../index.html. Made-up numbers, one place, nothing of the game is run.
#
# Five trades: bread, shelter, goods, luxuries, machines. A unit of each takes work a and ground b; a machine-hour is rented at u times
# what a machine costs. The work of a trade is a line of tasks x from easy to hard for a machine, which needs c(lo + (1-lo) x^n) hours
# for what a hand does in one. The cheaper of the two does each. Everybody needs some bread and shelter and lays out the rest by
# shares; owners of land and machines lay out more of theirs on luxuries. All work, at one wage, which is 1.
# Four kinds of machine for each trade:
#   takes   better at the tasks hands still do          speeds  better at the tasks machines do already
#   helps   hands get through more in an hour           ground  the same out of less ground
# Each is made so good that at the old prices it saves one hundredth of all that is made. Then all prices are found again.
import numpy as np, sys, json
from scipy.optimize import brentq
from concurrent.futures import ProcessPoolExecutor
trades = ("bread", "shelter", "goods", "luxuries", "machines"); kinds = ("takes", "speeds", "helps", "ground"); M = 4; MUCH = .01
one5 = np.ones(5)

def draw(seed):
    r = np.random.default_rng(seed); q = lambda a, b: float(np.exp(r.uniform(np.log(a), np.log(b))))
    dl, rho = q(.05, .2), q(.03, .12)
    return dict(a=np.array([q(.3, 1), q(.3, 1), q(.5, 1.5), q(.5, 1.5), q(1, 4)]), b=np.array([q(.5, 2), q(.3, 1.5), q(.05, .4), q(.05, .6), q(.1, 1.5)]),
                lo=r.uniform(.02, .2, 5), n=np.exp(r.uniform(0, np.log(6), 5)), c=np.exp(r.uniform(np.log(2), np.log(20), 5)), dl=dl, rho=rho, T=q(.3, 1.5), O=.05,
                need=np.array([q(.01, .15), q(.01, .1), 0, 0]), poor=np.array([.15, .35, .4, .1]), rich=np.array([.05, .25, .2, .5]),
                edge=one5 * 0, left=one5, right=one5)            # below `edge` machines are `left` times as good as they were, above it `right` times

def work(c, pm):
    """For each trade: the share of tasks with machines, machine-hours in a unit of work, and what that costs in wages."""
    reach = lambda t: np.clip((t / (c['c'] * pm) - c['lo']) / (1 - c['lo']), 0, 1) ** (1 / c['n'])
    I = lambda x: c['c'] * (c['lo'] * x + (1 - c['lo']) * x ** (c['n'] + 1) / (c['n'] + 1)); e = c['edge']
    A, B = np.minimum(reach(c['left']), e), np.maximum(reach(c['right']), e)
    t = A + B - e; use = I(A) / c['left'] + (I(B) - I(e)) / c['right']; return t, use, 1 - t + use * pm

def at(c, r):
    u = c['dl'] + c['rho']; top = u * (c['a'][M] + c['b'][M] * r)
    pm = brentq(lambda p: p - u * (c['a'][M] * work(c, p)[2][M] + c['b'][M] * r), 1e-12, top * 1.01, xtol=1e-15, rtol=1e-14)
    t, use, om = work(c, pm); p = c['a'][:4] * om[:4] + c['b'][:4] * r; bare = c['need'] @ p
    # Buying of owners hangs on interest, and interest on the machines that make what is bought: a straight line.
    base = c['need'] * (1 + c['O']) + c['poor'] * (1 - bare) / p + c['rich'] * (r * c['T'] - c['O'] * bare) / p; more = c['rich'] * c['rho'] * pm / u / p
    k = c['a'][:4] * use[:4]; mach = (k @ base) / (1 - c['dl'] * c['a'][M] * use[M] - k @ more); Y = base + more * mach
    out = np.append(Y, c['dl'] * mach); hands = out * c['a'] * (1 - t); land = out * c['b']
    return dict(r=r, pm=pm, p=p, Y=Y, mach=mach, t=t, hands=hands, land=land, bare=bare, u=u, all=p @ Y, own=r * c['T'] + c['rho'] * mach * pm / u)

def solve(c, first=False):
    o = at(c, 0.0)
    if o['mach'] > 0 and o['land'].sum() <= c['T']: s = o                                # some land lies free and pays nothing
    else:
        f = lambda r: at(c, r)['hands'].sum() - 1; rs = np.geomspace(1e-4, 1e3, 70); v = np.array([f(r) for r in rs])
        i = np.flatnonzero((v[:-1] < 0) != (v[1:] < 0))
        if len(i) != 1: raise ValueError
        s = at(c, brentq(f, rs[i[0]], rs[i[0] + 1], xtol=1e-14, rtol=1e-13)); assert abs(s['land'].sum() / c['T'] - 1) < 1e-6
    if s['mach'] <= 0 or s['bare'] >= 1 or s['own'] < c['O'] * s['bare']: raise ValueError
    # To begin with, hands and machines both work in every trade.
    if first and (s['bare'] > .8 or (s['t'] < .05).any() or (s['t'] > .95).any()): raise ValueError
    return s

def better(c, o, i, kind, t):
    d = dict(c)
    def put(k, v): d[k] = d[k].astype(float).copy(); d[k][i] = v
    if kind == "takes": put('edge', o['t'][i]); put('right', t)
    if kind == "speeds": put('edge', o['t'][i]); put('left', t)
    if kind == "helps": put('a', c['a'][i] / t); put('c', c['c'][i] * t)                 # machines get through as much as before
    if kind == "ground": put('b', c['b'][i] / t)
    return d

def saves(c, d, o):
    """At the old wage, rent and price of a machine-hour, as a part of all that is made."""
    much = np.append(o['Y'], o['mach'] * o['u'])
    return (much * (c['a'] * work(c, o['pm'])[2] - d['a'] * work(d, o['pm'])[2] + (c['b'] - d['b']) * o['r'])).sum() / o['all']

def machine(c, o, i, kind, much=MUCH):
    f = lambda t: saves(c, better(c, o, i, kind, t), o) - much
    if not f(1e5) > 0: return None
    return better(c, o, i, kind, brentq(f, 1, 1e5, rtol=1e-13))

def told(c, o, d, s):
    """In hundredths: what an hour's pay buys more, by its two channels, and what owners' income buys more."""
    basket = c['need'] + c['poor'] * (1 - o['bare']) / o['p']; same = at(d, o['r'])['p']
    def lives(w, inc, inc0): return ((inc - s['bare']) / np.prod(s['p'] ** c[w]) * np.prod(o['p'] ** c[w]) + o['bare']) / inc0 - 1
    pay = lives('poor', 1, 1); direct = basket @ (o['p'] - same)
    return 100 * np.array([pay, direct, pay - direct, lives('rich', s['own'] / c['O'], o['own'] / c['O'])])

def grid(c, much=MUCH):
    o = solve(c, True); out = np.full((5, 4, 4), np.nan)
    for i in range(5):
        for k, kind in enumerate(kinds):
            d = machine(c, o, i, kind, much)
            if d is None: continue
            try: out[i, k] = told(c, o, d, solve(d))
            except (ValueError, AssertionError): pass
    return o, out

def full(seed):
    try: o, g = grid(draw(seed)); return (seed, o['r'], g)
    except (ValueError, AssertionError, ZeroDivisionError): return None

def free(seed):
    """The same country with half as much land again as it would use if land cost nothing."""
    c = draw(seed)
    try: c['T'] = 1.5 * at(c, 0.0)['land'].sum(); o, g = grid(c); return (seed, o['r'], g)
    except (ValueError, AssertionError, ZeroDivisionError): return None

def stats(X):
    """For each machine: the middle, one tenth and nine tenths of what pay buys more, and in how many of 100 countries it buys less."""
    v = [[X[:, i, k, 0][~np.isnan(X[:, i, k, 0])] for k in range(4)] for i in range(5)]
    return [[None if len(a) < 20 else [round(float(z), 2) for z in (np.median(a), np.quantile(a, .1), np.quantile(a, .9), 100 * (a < -.005).mean())] + [len(a)] for a in row] for row in v]

def picture(seed):
    """Everything the page draws of one country, with its land all taken and with some of it free."""
    out = []
    for lies_free in (False, True):
        c = draw(seed)
        if lies_free: c['T'] = 1.5 * at(c, 0.0)['land'].sum()
        o = solve(c, True); n = lambda a, k=5: [round(float(x), k) for x in np.atleast_1d(a)]
        look = lambda s: dict(pm=round(float(s['pm']), 6), t=n(s['t']), hands=n(s['hands']), land=n(s['land'] / c['T']), r=round(float(s['r']), 5))
        cells = []
        for i in range(5):
            row = []
            for kind in kinds:
                d = machine(c, o, i, kind)
                if d is None: row.append(None); continue
                s = solve(d); row.append(dict(look(s), told=n(told(c, o, d, s), 3), left=round(float(d['left'][i]), 5), right=round(float(d['right'][i]), 5), edge=round(float(d['edge'][i]), 5), help=round(float(d['c'][i] / c['c'][i]), 5)))
            cells.append(row)
        out.append(dict(before=look(o), cells=cells))
    return dict(lo=n(c['lo']), n=n(c['n']), c=n(c['c']), states=out)

if __name__ == "__main__":
    many = 7000 if len(sys.argv) < 2 else int(sys.argv[1])
    with ProcessPoolExecutor(14) as ex:
        a, b = ex.map(full, range(many), chunksize=25), ex.map(free, range(many // 5), chunksize=25)
        F = [g for g in a if g and g[1] > 0]; W = [g for g in b if g]
    G, H = np.array([g[2] for g in F]), np.array([g[2] for g in W]); whole = ~np.isnan(G[:, :, :, 0]).any((1, 2)); A, B = stats(G), stats(H)
    print(f"land all taken: {len(F)} countries, in {whole.sum()} all twenty machines can be had. Some land free: {len(W)} countries")
    for name, S in (("land all taken", A), ("some land free", B)):
        print(f"{name}: change of what an hour's pay buys, in 100")
        for i in range(5): print(f"   {trades[i]:9s}" + " | ".join("  saves nothing" + " " * 30 if z is None else f"{kinds[k]:6s} {z[0]:+5.1f} ({z[1]:+.1f} to {z[2]:+.1f}) less in {z[3]:3.0f}, n {z[4]:3d}" for k, z in enumerate(S[i])))
    for k in range(4): o = G[:, :, k, 3]; o = o[~np.isnan(o)]; print(f"   {kinds[k]:6s}: owners' income buys {np.median(o):+.1f} on the middle and less in {100 * (o < 0).mean():.0f} of 100")
    low = G[:, :4, 3, 0]; print(f"   less ground in anything but machines: the least that pay ever gained is {low[~np.isnan(low)].min():.2f}")
    P = G[whole][:, :, :, 0]; part = lambda ax: 100 * np.mean(P.mean(ax).var(1) / P.reshape(len(P), -1).var(1)); print(f"   of how far the twenty differ in what they do to pay, the column explains {part(1):.0f} and the row {part(2):.0f} of 100, on the mean of {len(P)} countries")
    med = np.nanmedian(G[:, :, :, 0], 0); off = sorted((float(np.abs((g[2][:, :, 0] - med) / (1 + np.abs(med))).sum()), g[0]) for g, w in zip(F, whole) if w)
    for d, seed in off[:6]:
        try: p = picture(seed)
        except (ValueError, AssertionError): print(seed, "cannot be drawn with free land"); continue
        print(f"{seed}: off by {d:.1f}, machines do " + " ".join(f"{t:.2f}" for t in p['states'][0]['before']['t']) + ", hands " + " ".join(f"{t:.2f}" for t in p['states'][0]['before']['hands']) + ", ground " + " ".join(f"{t:.2f}" for t in p['states'][0]['before']['land']))
        for row in p['states'][0]['cells']: print("      " + "  ".join(f"{x['told'][0]:+5.1f}" for x in row))
    json.dump(dict(full=A, free=B, n=[len(F), len(W)]), open(sys.argv[2], 'w')) if len(sys.argv) > 2 else None
