# Checks for "History is kept by rivals and mistakes" in ../index.html. Made-up works, nothing of the game is run.
#
# n works that could be founded. Each earns base + what the works that stand add to it - its waiting. What one adds to another is
# at least nought where they feed each other (coal, ore, iron, a railway), and may be below it where they are rivals.
# A careful founder builds what pays today. A works that does not pay closes.
import numpy as np
from scipy.stats import norm
from concurrent.futures import ProcessPoolExecutor


def region(seed, n=16, rivals=0.0):
    r = np.random.default_rng(seed)
    G = r.exponential(1, (n, n)) * (r.random((n, n)) < .22); np.fill_diagonal(G, 0)
    if rivals: G -= r.exponential(1.5, (n, n)) * (r.random((n, n)) < rivals) * (1 - np.eye(n))
    return r.normal(-.6, .7, n), G


def grow(base, G, r, start, moves=1500):
    """Founders and closings, one at a time in an order of chance, until nobody moves. One line of `start` for each order."""
    S = start.copy()
    for _ in range(moves):
        want = base + S @ G.T > 0; off = want != S; on = off.any(1)
        if not on.any(): break
        who = (r.random(S.shape) * off).argmax(1); S[on, who[on]] ^= True
    rests = ~((base + S @ G.T > 0) != S).any(1)
    return S, rests


def ends(a):
    seed, rivals = a; base, G = region(seed, rivals=rivals); r = np.random.default_rng(seed + 10 ** 6); n = len(base)
    S, rests = grow(base, G, r, np.zeros((200, n), bool)); top, ok = grow(base, G, r, np.ones((1, n), bool))
    return len({s.tobytes() for s in S[rests]}), int((~rests).sum()), (S[0].sum(), top[0].sum()) if rests[0] and ok[0] else None


def years_until(sigma, gap, lasts, looks, n=4000, most=2000):
    """Two works that pay only together, each short by `gap` alone and well off with the other. `looks` founders look at each once a
    year, each wrong by sigma in the logarithm; one that loses closes after `lasts` years on the mean. n countries at once."""
    r = np.random.default_rng(1)
    p = 0.0 if sigma == 0 else 1 - (1 - norm.sf(gap / sigma)) ** looks       # that somebody errs far enough this year
    s = np.zeros((n, 2), bool); when = np.full(n, most)
    for y in range(1, most + 1):
        found = r.random((n, 2)) < np.where(s[:, ::-1], 1.0, p)
        close = s & ~s[:, ::-1] & (r.random((n, 2)) < 1 / lasts)
        s = (s & ~close) | (~s & found); now = s.all(1) & (when == most); when[now] = y
        if (when < most).all(): break
    return when


if __name__ == "__main__":
    with ProcessPoolExecutor(12) as ex:
        for rivals in (0.0, .1, .3):
            out = list(ex.map(ends, [(i, rivals) for i in range(300)], chunksize=10))
            many = np.array([o[0] for o in out]); both = [o[2] for o in out if o[2]]
            print(f"{'only works that feed each other' if not rivals else f'{int(100*rivals)} in 100 pairs rivals':34s}: 300 regions, each begun 200 times in another order. More than one end in {(many > 1).sum()}, at most {many.max()} ends; never come to rest in {sum(o[1] > 0 for o in out)}."
                  + (f" Begun with everything built, {sum(b[1] > b[0] for b in both)} keep more than careful founders reach: {np.mean([b[1] for b in both]):.1f} works of 16 against {np.mean([b[0] for b in both]):.1f}" if not rivals else ""))
    print("two works that pay only together, each short by 0.26 in logarithms alone (3 tenths), 10 founders look at each a year, a works that loses lasts 5 years:")
    for sigma in (0, .05, .1, .15, .2, .3):
        y = years_until(sigma, .26, 5, 10)
        print(f"   errors of {int(100*sigma):2d} in 100: {'never' if np.median(y) >= 2000 else f'{np.median(y):.0f} years on the middle, nine in ten within {np.quantile(y, .9):.0f}'}")
    print("   a chain of which one step is short by twice as much, errors of 15 in 100: " + f"{np.median(years_until(.15, .52, 5, 10)):.0f} years or more; two steps of half the gap: {np.median(years_until(.15, .13, 5, 10)):.0f}")
