# Checks for "The wire joins towns, the newspaper shakes them" in ../index.html. Made-up towns, nothing of the game is run.
#
# Fear in 64 towns. Each month every town forgets a little (ten years), listens to others for a share `a` of what it feels, and
# lives through something of its own. f' = (1-fades) [ (1-a) f + a W f ] + own. Every row of W adds up to one: attention is one whole.
# No chance is drawn: spreads come from the equation for the covariance itself.
import numpy as np
from scipy.linalg import solve_discrete_lyapunov

side = 8; n = side * side; fades = 1 - np.exp(-1 / 120)
xy = np.array([(i, j) for i in range(side) for j in range(side)]); d = np.abs(xy[:, None] - xy[None]).sum(2)
row = lambda W: W / W.sum(1, keepdims=True)
near = row((d == 1) * 1.0)                              # 1750: the next towns
wire = row(1.0 - np.eye(n))                             # everybody hears everybody alike
paper = lambda q: (1 - q) * near + q * np.eye(n)[27][None].repeat(n, 0)       # and a share q of attention goes to one town's paper


def look(W, a, shared=0.0):
    A = (1 - fades) * ((1 - a) * np.eye(n) + a * W)
    Q = (1 - shared) * np.eye(n) + shared                # what is lived through: each its own, or in part the same everywhere
    C = solve_discrete_lyapunov(A, Q); alone = 1 / (1 - (1 - fades) ** 2)
    sd = np.sqrt(np.diag(C)); cor = (C / np.outer(sd, sd))[~np.eye(n, dtype=bool)].mean()
    mean = np.sqrt(C.mean()); lam, V = np.linalg.eig(W.T); pi = np.real(V[:, np.argmin(abs(lam - 1))]); pi /= pi.sum()
    own = np.linalg.eigvals(W); slow = int((np.abs((1 - a) + a * own) > 1 - fades).sum())     # moods that hearing wears down more slowly than time does
    return sd.mean() / np.sqrt(alone), cor, mean / np.sqrt(alone / n), n * (pi ** 2).sum(), slow, max(abs(np.linalg.eigvals(A)))


print("everything beside a country where nobody hears anybody (1.00)")
for shared in (0.0, .1):
    print(f"of what is lived through {int(100 * shared)} in 100 is the same everywhere")
    for a in (.01, .05):
        for name, W in (("nobody", np.eye(n)), ("next towns", near), ("wire: all alike", wire), ("paper takes 1 in 10", paper(.1)), ("paper takes 3 in 10", paper(.3)), ("paper takes 9 in 10", paper(.9))):
            s, c, m, h, slow, top = look(W, a, shared)
            assert abs(top - (1 - fades)) < 1e-6         # a mean cannot grow, whoever hears whom
            print(f"   listens {a:.2f} a month, {name:20s}: a town's mood swings {s:.2f}, towns go together {c:5.2f}, the whole region's mood swings {m:.2f}, weight of the most heard {h:5.1f}, moods of their own {slow}")

# A sum in place of a mean: each hears 4 others and adds what they fear.
for add in (.001, .002, .003, .01):
    A = (1 - fades) * (np.eye(n) + add * (d == 1)); top = max(abs(np.linalg.eigvals(A)))
    print(f"a sum: adds {add} of each neighbour's fear a month: a fright grows {top:.4f} times a month, {'dies out' if top < 1 else 'never ends'}")
# On a ring all towns are alike, so the mean mood obeys its own equation and the wire cannot touch it.
