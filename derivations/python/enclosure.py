"""Enclose two infinite-domain radial energies by the variance inequality.

The search for trial states has no bearing on the proof. Once rounded,
each candidate is an explicit rational sum of exponentials. Exact integrals
over the whole half-line give its norm, energy and second spectral moment.
"""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import mpmath as mp
import sympy as sp

mp.mp.dps = 65
coefficients = [F(25, 8), F(25, 4)]
rates = [F(314644, 10000), F(314645, 10000)]


# Verify the differential expressions by equating the potential terms
# after expanding the products of a derivative and its formal adjoint.
x, p, m, beta, rate = sp.symbols("x p m beta rate", positive=True)
a = 1 - 1 / x
b = sp.Rational(1, 2) - 2 / x
assert sp.expand(a**2 - a.diff(x) - 1 + 2 / x) == 0
assert sp.expand(a**2 + a.diff(x) - b**2 + b.diff(x) - sp.Rational(3, 4)) == 0
u = x * sp.exp(-x)
assert sp.expand(u.diff(x) + a * u) == 0
v = x * sp.exp(-p * x)
hv = -v.diff(x, 2) + 2 * (beta * sp.exp(-rate * x) - 1) * v / x
assert (
    sp.simplify(
        hv * sp.exp(p * x) + p**2 * x - 2 * (p - 1) - 2 * beta * sp.exp(-rate * x)
    )
    == 0
)
g = sp.asinh(1 / m) - 1 / sp.sqrt(1 + m**2)
f = sp.sqrt(1 + m**2) - m**2 * sp.asinh(1 / m)
assert sp.simplify(f.diff(m) + 2 * m * g) == 0
assert sp.simplify(g.diff(m) + 1 / (m * (1 + m**2) ** sp.Rational(3, 2))) == 0


def root_interval(x):
    scale = 10**15
    low = isqrt(x.numerator * scale**2 // x.denominator)
    return F(low, scale), F(low + 1, scale)


def log_interval(x):
    # log(x)=2 atanh((x-1)/(x+1)). Dominate the positive tail by
    # replacing each denominator by the first omitted denominator.
    t = (x - 1) / (x + 1)
    assert 0 < t < 1
    lower = 2 * sum(t**k / k for k in range(1, 82, 2))
    return lower, lower + 2 * t**83 / (83 * (1 - t * t))


def atan_interval(n):
    low = sum(F((-1) ** j, (2 * j + 1) * n ** (2 * j + 1)) for j in range(14))
    return low, low + F(1, 29 * n**29)


# The tangent addition formula gives pi/4=4 atan(1/5)-atan(1/239).
# The argument lies between zero and pi/2, and its tangent is one.
t = F(1, 5)
for _ in range(2):
    t = 2 * t / (1 - t * t)
assert (t - F(1, 239)) / (1 + t / 239) == 1
p, q = atan_interval(5)
r, s = atan_interval(239)
pi0, pi1 = 16 * p - 4 * s, 16 * q - 4 * r
m0, m1 = F(36560439, 10**8), F(36560440, 10**8)


def brackets(m):
    l, h = root_interval(1 + m * m)
    lo = log_interval((1 + l) / m)[0]
    hi = log_interval((1 + h) / m)[1]
    return l - m * m * hi, h - m * m * lo, lo - 1 / l, hi - 1 / h


assert brackets(m0)[0] > F(5, 6) > brackets(m1)[1]
# The stationary primitive and asinh(1/m)-1/sqrt(1+m^2) are decreasing.
assert rates[0] ** 2 < 1250 * brackets(m1)[2]
assert rates[1] ** 2 > 1250 * brackets(m0)[3]
scale0, scale1 = 40 * m0 / pi1**2, 40 * m1 / pi0**2


def trial(beta):
    # Search near the Coulomb energy by a least-squares solve. Round
    # exponents to 1/10000 and coefficients to 1/10^12 before testing.
    n = 20
    t = [
        int(mp.nint(8700 * (mp.mpf(15500) / 87) ** (mp.mpf(j) / (n - 1))))
        for j in range(n)
    ]
    a = [mp.mpf(x) / 10000 for x in t]
    v = mp.mpf(2 * beta.numerator) / beta.denominator
    lam = mp.mpf("31.46445")

    def gram(i, j):
        x, y = a[i], a[j]
        k = x + y
        u, w = 1 - x * x, 1 - y * y
        b, c = 2 * (x - 1), 2 * (y - 1)
        return (
            2 * u * w / k**3
            + (u * c + w * b) / k**2
            + b * c / k
            + v * (u + w) / (k + lam) ** 2
            + v * (b + c) / (k + lam)
            + v * v / (k + 2 * lam)
        )

    matrix = mp.matrix([[gram(i, j) for j in range(n)] for i in range(n)])
    coeff = mp.lu_solve(matrix, mp.matrix([2 / (x + a[0]) ** 3 for x in a]))
    return [
        (j, int(mp.nint(c * 10**12 / max(map(abs, coeff)))))
        for j, c in zip(t, coeff, strict=True)
    ]


trials = {b: trial(b) for b in coefficients}
Path("build/trial.txt").write_text(
    "".join(f"{a} {c}\n" for b in coefficients for a, c in trials[b])
)


def verify(beta, rate):
    # For the reduced radial function x exp(-a x), multiplying by H
    # gives [-a^2 x + 2(a-1) + 2 beta exp(-rate x)] exp(-a x).
    rows = [(F(a, 10000), F(c, 10**12)) for a, c in trials[beta]]
    norm = mean = second = F(0)
    v = 2 * beta
    for a, c in rows:
        for b, d in rows:
            k = a + b
            norm += c * d * 2 / k**3
            mean += c * d * (2 * a * b / k**3 - 2 / k**2 + v / (k + rate) ** 2)
            p, r = -a * a, 2 * (a - 1)
            q, s = -b * b, 2 * (b - 1)
            second += (
                c
                * d
                * (
                    2 * p * q / k**3
                    + (p * s + r * q) / k**2
                    + r * s / k
                    + v * (p + q) / (k + rate) ** 2
                    + v * (r + s) / (k + rate)
                    + v * v / (k + 2 * rate)
                )
            )
    energy = mean / norm
    variance = second / norm - energy**2
    assert norm > 0 and variance > 0 and energy < F(-1, 4)
    return energy, variance, energy - variance / (F(-1, 4) - energy)


lines = []
bounds = []
for b in coefficients:
    endpoints = []
    for rate in rates:
        result = verify(b, rate)
        endpoints.append(result)
        lines.append(" ".join(format(float(x), ".16g") for x in (b, rate, *result)))
    # Increasing the decay rate weakens the positive short-range term.
    lower = endpoints[1][2] * scale1
    upper = endpoints[0][0] * scale0
    assert lower < upper < 0
    places = 10**7
    bounds.append((lower * places // 1, -((-upper * places) // 1)))
Path("build/enclosure-python.txt").write_text("\n".join(lines) + "\n")
Path("build/intervals.txt").write_text("".join(f"{lo} {hi}\n" for lo, hi in bounds))
print("ENCLOSURE Integer bounds on energy multiplied by 10^12 in cutoff units", bounds)
