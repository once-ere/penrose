"""Finite-density paired doublet. All inputs use cutoff units.

verify(n) uses midpoint quadrature. The optional screened closure is a
separate model with prescribed screening, not a propagator calculation.
"""

import math

import numpy as np

mass = 0.3656043945143
mu = 0.60
g = 3.155906
pi = math.pi
kf = math.sqrt(mu**2 - mass**2)
screen = mu * kf / (2 * pi**2)
w2 = mass**2 * (math.asinh(1 / mass) - 1 / math.hypot(mass, 1)) / (2 * pi**2)


def average(m2):
    return math.log1p(4 * kf * kf / m2) / (4 * kf * kf)


def effective(d):
    p = 2 * 0.539903 * d * d
    return (
        3
        + (
            0.25 * average(screen)
            - average(w2 + p)
            - 0.09 * average(0.36 * (screen + p))
        )
        / 8
    )


def verify(n):
    k = (np.arange(n) + 0.5) / n
    weights = k * k / (2 * pi * pi * n)
    eps = np.hypot(k, mass)

    def solve(e, interaction):
        # d is half the quasiparticle gap. Ensure opposite signs first.
        def residual(d):
            a, b = (np.hypot(x, 2 * d) for x in (e - mu, e + mu))
            return 4 * weights @ (1 / a + 1 / b) - 1 / interaction(d)

        lo, hi = 0.001, 0.2
        assert residual(lo) > 0 > residual(hi)
        for _ in range(52):
            d = (lo + hi) / 2
            if residual(d) > 0:
                lo = d
            else:
                hi = d
        return (lo + hi) / 2

    d = solve(eps, lambda _: g)
    relaxed = solve(k, lambda _: g)
    fit = solve(eps, effective)
    # Evaluate the amplitude and phase response at omega=2d.
    x = eps - mu
    y = -eps - mu
    a, b = np.hypot(x, 2 * d), np.hypot(y, 2 * d)
    la, lb = (1 / (4 * u * (u * u - d * d)) for u in (a, b))
    slope = 5 / 6 - 2 * pi * pi * (weights @ ((x / a - y / b) / eps))
    chi = 8 * d * d * (weights @ (a**-3 + b**-3))
    # Velocity matrix elements and the subtracted phase twist.
    mix = (1 - (4 * d * d + x * y) / (a * b)) / 2
    zs = weights @ ((1 - k * k / (3 * eps**2)) * (0.5 / eps - mix / (a + b))) / d**2
    # Replace four massless transverse polarizations by four massive ones.
    vac = 2 * weights @ (np.hypot(k, math.sqrt(w2)) - k)
    return [
        n,
        d,
        relaxed,
        slope,
        fit,
        effective(fit),
        zs,
        chi,
        weights @ (la + lb),
        weights @ (x * la + y * lb),
        vac,
    ]


if __name__ == "__main__":
    for n in [4096, 16384]:
        print(*verify(n))
