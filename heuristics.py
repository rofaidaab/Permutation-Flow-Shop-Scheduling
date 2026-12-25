import math
import random

from utils import cmax


def meilleure_insertion(seq, j, p):

    return min(
        (
            seq[:k] + [j] + seq[k:]
            for k in range(len(seq) + 1)
        ),
        key=lambda s: cmax(s, p)
    )


def neh(p):

    seq = []

    jobs = sorted(
        range(len(p)),
        key=lambda j: -sum(p[j])
    )

    for j in jobs:
        seq = meilleure_insertion(seq, j, p)

    return seq


def recuit(p, iters=20000, T0=20.0,
           alpha=0.9995, seed=0):

    r = random.Random(seed)

    # Initial solution
    s = neh(p)
    c = cmax(s, p)

    # Best solution
    best = s[:]
    cb = c

    # Initial temperature
    T = T0

    for _ in range(iters):

        # Generate a neighboring solution
        t = s[:]

        j = t.pop(r.randrange(len(t)))

        t.insert(r.randrange(len(t) + 1), j)

        # Evaluate the neighboring solution
        ct = cmax(t, p)

        # Acceptance criterion
        if ct <= c or r.random() < math.exp((c - ct) / T):

            s = t
            c = ct

            # Update the best solution
            if c < cb:
                best = s[:]
                cb = c

        # Cooling
        T = max(T * alpha, 0.5)

    return best