"""Finite sums for the sharp-cutoff doublet model. All energies in cutoff units.

Use an algebraic midpoint sum with n intervals for the radial momentum.
There is no time stepping. Bisection brackets positive stationary points.
"""

import math

import numpy as np

NAMES = [
    "M",
    "V",
    "kF",
    "mW",
    "Delta",
    "gap",
    "Omega",
    "Zt",
    "speed",
    "mN",
    "mPair",
    "alpha",
    "E_Coulomb",
    "cAll",
    "cutDark",
    "cutAll",
    "twiceGap",
    "screen",
    "combined",
    "angular",
    "binding8",
    "binding12",
    "binding16",
    "weaker16",
]


def solve(f):
    lo, hi = 0.0, 1.0
    if f(0.001) <= 0 or f(hi) >= 0:
        raise ValueError("Missing sign change")
    for _ in range(52):
        x = (lo + hi) / 2
        if f(x) > 0:
            lo = x
        else:
            hi = x
    return (lo + hi) / 2


def binding(size, ratio, mass):
    # Reduce the overlap to the identity before diagonalizing the Hamiltonian.
    exps = np.geomspace(1, 250, size)
    sums = exps[:, None] + exps
    overlap = 2 / sums**3
    h = np.outer(exps, exps) * overlap - 2 / sums**2 + 2 * ratio / (sums + mass) ** 2
    inverse = np.linalg.inv(np.linalg.cholesky(overlap))
    return np.linalg.eigvalsh(inverse @ h @ inverse.T)[0]


def verify(n):
    k = (np.arange(n) + 0.5) / n
    weight = k**2 / (2 * math.pi**2 * n)
    # Evaluate the mass and vector-response integrals directly.
    g = 0.6 * math.pi**2
    m = solve(lambda x: 4 * np.sum(weight / np.hypot(k, x)) - 1 / (2 * g))
    eps = np.hypot(k, m)
    v = m * m / (4 * g) - 4 * np.dot(weight, eps - k)
    mw = m * math.sqrt(np.sum(weight / eps**3))

    def branches(d):
        return [np.hypot(eps + s * 0.6, 2 * d) for s in (-1, 1)]

    coupling = 3.155906
    d = solve(lambda x: 4 * sum(np.sum(weight / a) for a in branches(x)) - 1 / coupling)
    lower, upper = branches(d)
    omega = d * d / coupling - 2 * np.dot(
        weight, lower + upper - abs(eps - 0.6) - eps - 0.6
    )
    zt = np.dot(weight, lower**-3 + upper**-3)
    # Use the quoted spatial coefficient as an input, not a prediction.
    zs = 0.539903
    alpha = (0.25 - 0.3**2) / (4 * math.pi)
    all_sectors = v - 62 / (16 * math.pi**2)
    kf = math.sqrt(0.36 - m * m)
    screen = math.sqrt(0.6 * kf / (2 * math.pi**2))
    combined = math.hypot(mw, d * math.sqrt(2 * zs))

    def average(mass):
        return math.log1p((2 * kf / mass) ** 2) / (4 * kf * kf)

    exchange = (
        average(screen) / 4
        - average(combined)
        - 0.09 * average(0.6 * d * math.sqrt(2 * zs))
    )
    scale = m * alpha**2 / 4
    return [
        m,
        v,
        math.sqrt(0.36 - m * m),
        mw,
        d,
        2 * d,
        omega,
        zt,
        math.sqrt(zs / zt),
        0.6 * d * math.sqrt(2 * zs),
        d * math.sqrt(2 * zs),
        alpha,
        -m * alpha**2 / 4,
        all_sectors,
        2.2404 / abs(v) ** 0.25,
        2.2404 / abs(all_sectors) ** 0.25,
        4 * d,
        screen,
        combined,
        exchange,
        *[
            scale * binding(size, beta, 2 * mw / (m * alpha))
            for size, beta in [(8, 6.25), (12, 6.25), (16, 6.25), (16, 3.125)]
        ],
    ]


if __name__ == "__main__":
    for n in (16384, 65536):
        print(n, *verify(n))
