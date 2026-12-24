# The paper's economy on von Thünen's plain, for "Free land is what holds the wage up" in ../index.html. Made-up numbers.
#
# One town in the middle of a round plain with a border at D. A basket is g units of goods and h of corn. Corn grows anywhere:
# one unit a piece of ground, l hours' work, and k hours of carting for each unit of distance. A machine takes f units of work and
# b of corn (its timber, charcoal and horse feed: whatever of it has to grow), lasts 1/delta years and has to earn rho.
# All work, in town, field, cart and machine shop, is one mixture of tasks x in [0,1]. A hand does one unit of any task in an hour;
# a machine-hour does 1/(eta*gamma(x)) of it, with gamma rising. eta falls as machines get better.
# N people work one hour each. Prices are the paper's ledger: everything is hours, ground and waiting.
#
# Two states. Free land: the furthest field in use lies at e < D and pays no rent. Full: e = D and the furthest field pays R > 0.
import numpy as np
from scipy.optimize import brentq
g, h, l, k, f, b, delta, rho, N = 1.0, .5, .45, .35, 2.0, 1.0, .08, .10, 1.0
G = lambda x: .05 + .95 * x ** 3                        # relative productivity of hands at task x, as in the paper's schedule
J = lambda x: .05 * x + .95 * x ** 4 / 4
u = rho + delta
work = lambda x: (1 - x) + J(x) / G(x)                  # what a unit of work costs, in wages
wall = 1 - 1e-9


def hands_and_corn(x, e, eta):
    """Quantities when the margin is x and fields reach to e: baskets, and work left over (nought when hands are all used)."""
    W = N / (1 - x)                                     # all work done
    M = W * eta * J(x)                                  # machines in use
    corn = np.pi * e * e
    Y = (corn - b * delta * M) / h
    return Y, W - g * Y - f * delta * M - corn * l - k * 2 * np.pi * e ** 3 / 3


def margin(e, eta):
    """The marginal task where land is free at e: a machine-hour costs what the hour it replaces does."""
    z = lambda x: eta * u * (f + b * (l + k * e)) * (G(x) * (1 - x) + J(x)) - 1
    if z(0) >= 0: return 0.0                            # no machine pays anywhere
    if z(1) <= 0: return wall                           # machines would do everything
    return brentq(z, 0, 1)


def solve(eta, D):
    # Free land: find the edge at which hands are all used.
    left = lambda e: hands_and_corn(margin(e, eta), e, eta)[1]
    top = min(D, 60.0)
    if left(top) < 0:                                   # work runs out before the border does
        e = brentq(left, 1e-6, top); x = margin(e, eta); R = 0.0
    elif D > 60: return None                            # endless plain: machines go on for ever
    else:
        e = D                                           # full: the margin follows from the quantities, the rent from the price
        lo = margin(D, eta) if margin(D, eta) < wall else 1 - 1e-7
        q = lambda x: hands_and_corn(x, D, eta)[1]
        # Work left over at the margin of free land: hands are drawn to fewer tasks until all fits.
        xs = np.linspace(0, lo, 4001); v = q(xs); s = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]
        if len(s) == 0: return None
        x = brentq(q, xs[s[0]], xs[s[0] + 1])
        pm = 1 / (eta * G(x)); pc = (pm / u - f * work(x)) / b; R = pc - work(x) * (l + k * D)
    Y = hands_and_corn(x, e, eta)[0]
    pc = work(x) * (l + k * e) + R; basket = g * work(x) + h * pc; pm = u * (f * work(x) + b * pc)
    M = N / (1 - x) * eta * J(x)
    # The paper's Lambda: the hours, waiting counted in, embodied in the machine-hours that replace one hour (its equation 5).
    A = f + b * (l + k * e); hours = u * A * (1 - x) / (1 - u * A * eta * J(x)); Lam = eta * G(x) * hours if x > 0 else float("nan")
    if x > 0: assert abs(R * u * b / (1 - u * A * eta * J(x)) * eta * G(x) - (1 - Lam)) < 1e-6       # equation 5 with r = R
    rent = np.pi * e * e * R + work(x) * k * np.pi * e ** 3 / 3        # nearer fields save the carting
    interest = rho * M * pm / u
    # Everything that is made is somebody's income.
    assert abs(Y * basket - N - rent - interest) < 1e-6 * Y * basket, (Y * basket, N + rent + interest)
    if x > 0: assert abs(eta * G(x) * pm - 1) < 1e-6
    return dict(Lam=Lam, eta=eta, x=x, e=e, R=R, wage=1 / basket, corn=1 / pc, goods=1 / (g * work(x)), heads=Y / N, labour=N / (Y * basket), rent=rent / (Y * basket), interest=interest / (Y * basket))


def path(D, n=121, least=.01, most=300.):
    """What becomes of a country with this border as machines get better, from `least` to `most` times."""
    ms = np.geomspace(least, most, n)
    return [(m, solve(1 / m, D)) for m in ms]


def tell(D):
    ok = [(m, s) for m, s in path(D) if s]
    full = next((m for m, s in ok if s['R'] > 1e-9), None)
    first = next((m for m, s in ok if s['x'] > 0), None)
    best = max(ok, key=lambda a: a[1]['wage'])
    out = [f"border at {D}: solved {len(ok)} of 121. Machines pay from {first:.3g} on; the last free land is taken at " + (f"{full:.3g}" if full else "no point") + f"; an hour buys most at {best[0]:.3g}, {best[1]['wage']:.3f} baskets against {ok[0][1]['wage']:.3f} at first"]
    for a in (.01, .03, .06, .1, .15, .2, .3, .5, 1, 3, 10, 100):
        m, s = min(ok, key=lambda o: abs(np.log(o[0] / a)))
        if abs(np.log(m / a)) > .1: continue
        out.append(f"   {m:7.3f}: tasks by machine {s['x']:.3f}, edge {s['e']:.3f}, rent there {s['R']:8.3f}, Lambda {s['Lam']:.3f} | an hour buys {s['wage']:.3f} baskets, {s['goods']:.2f} goods, {s['corn']:.3f} corn | made a head {s['heads']:.3f} | labour {s['labour']:.2f} rent {s['rent']:.2f} interest {s['interest']:.2f}")
    return "\n".join(out)


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        for t in ex.map(tell, (.4, .55, .8, 1.2)): print(t)
